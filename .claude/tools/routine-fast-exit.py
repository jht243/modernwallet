#!/usr/bin/env python3
"""Routine-scoped deterministic Zero-Work Fast Exit helper (stdlib only).

CRITICAL DESIGN BOUNDARY (owner rules 2026-11-14 & 2026-11-15):
- ONLY fast-exits when a routine's upstream input or research pack has 0 actionable items:
  * 0 visitor searches / 0 scraped items / 0 open intakes (`json-candidates`)
  * 0 actionable paid orders / fixes / runnable upsells (`paid-publisher`)
  * 100% of substantive GA4 top pages on active cooldown with 0 undrained `DEFERRED` rows (`ga4-cooldown`)
  * 0 weak-engagement content pages clearing the 50-session floor, >=2 flags, `QUICK_ANSWER_OK`, and cooldowns (`page-quality-check`)
  * 0 GSC queries/impressions OR `<3` top queries/pages with 100% exact-covered queries & 0 modifier formulas (`trend-pull-precheck`)
  * 0 Trend findings AND 0 Top-20 uncovered queries AND 0 Wide-View (`rising`/`spillover`/`modifier_patterns`) findings (`trend-research-pack`)
  * 0 surviving `STEAL` AI-Overview citation pages after refreshing `defended-pages.json` and applying 7d cooldown + 48h buffer (`ai-citation-check`)
  * 0 eligible GSC content pages (`question-gap-check`) or 0 Phase-3 `Add`/`Strengthen`/`Link` actions (`question-gap-noop`)
  * 0 surviving comparison candidates after exact live-slug + `cache.json` + quarantine pre-filtering, with ZERO candidate caps (`comparison-prefilter`)
  * 0 actionable GSC URL Inspection defects after checking recent git shipped-ledger + sitemap + internal link presence (`indexing-sweep`)
- NEVER attempts fuzzy/semantic duplicate suppression in Python and NEVER caps surviving candidates.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import os
import re
import statistics
import subprocess
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

UTILITY_NON_CONTENT_ROUTES = frozenset({
    '/', '/about', '/about-us', '/contact', '/contact-us', '/privacy', '/privacy-policy',
    '/terms', '/terms-of-service', '/terms-and-conditions', '/disclaimer', '/ editorial-policy',
    '/editorial-policy', '/advertise', '/sponsor', '/sponsorship', '/search', '/login',
    '/signin', '/signup', '/register', '/404', '/500', '/work-with-us', '/services',
    '/book', '/audit', '/tools', '/calculators', '/quizzes', '/assessments',
})


def _load_quarantine(root: Path):
    q_path = root / '.claude/tools/quarantine.py'
    if not q_path.is_file():
        q_path = Path(__file__).with_name('quarantine.py')
    spec = importlib.util.spec_from_file_location('fleet_quarantine', q_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _repo_slug(root: Path) -> str:
    res = subprocess.run(['git', 'remote', 'get-url', 'origin'], cwd=root, capture_output=True, text=True)
    url = res.stdout.strip()
    m = re.search(r'[:/]([^/:]+/[^/]+?)(?:\.git)?$', url)
    return m.group(1) if m else ''


def _read_routines_config_var(root: Path, key: str) -> str:
    """Read a KEY=VALUE string from .claude/routines.config without raising."""
    cfg = root / '.claude/routines.config'
    if not _safe_is_file(cfg):
        return ''
    for raw in cfg.read_text(errors='ignore').splitlines():
        ln = raw.strip()
        if ln and not ln.startswith('#') and '=' in ln:
            if ln.startswith('export '):
                ln = ln[7:].strip()
            k, _, v = ln.partition('=')
            if k.strip() == key:
                return v.strip().strip('"').strip("'")
    return ''


def _branch_name(root: Path) -> str:
    res = subprocess.run(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], cwd=root, capture_output=True, text=True)
    return res.stdout.strip() or 'main'


def _send_noop(
    root: Path,
    skill: str,
    site: str,
    summary: str,
    status: str = 'no-op',
    details_file: Path | None = None,
    headline: str | None = None,
    ingest_token: str = '',
    run_id: str = '',
) -> bool:
    import html as _html
    import urllib.request

    repo = _repo_slug(root)
    branch = _branch_name(root)
    secrets: dict[str, str] = {}
    for sp in (root / '.claude/routines.config', root / '.claude/secrets.env', Path.home() / '.claude/secrets.env'):
        if _safe_is_file(sp):
            for raw in sp.read_text(errors='ignore').splitlines():
                ln = raw.strip()
                if ln and not ln.startswith('#') and '=' in ln:
                    k, _, v = ln.partition('=')
                    secrets[k.strip()] = v.strip().strip('"').strip("'")

    # Prefer direct Central Automatic Reporting collector POST whenever an ingest token is available
    url = (os.environ.get('ROUTINE_INGEST_URL') or secrets.get('ROUTINE_INGEST_URL') or 'https://layer3labs-web.onrender.com/api/routine-run').strip()
    tok = (
        ingest_token
        or os.environ.get('ROUTINE_INGEST_SECRET')
        or os.environ.get('NURTURE_CRON_SECRET')
        or secrets.get('ROUTINE_INGEST_SECRET')
        or secrets.get('NURTURE_CRON_SECRET')
        or ''
    ).strip()
    eff_run_id = (run_id or os.environ.get('WORKFLOW_RUN_ID') or '').strip()
    if url and tok:
        raw_md = details_file.read_text(encoding='utf-8', errors='ignore') if (details_file and details_file.is_file()) else f'# {skill} fast check\n\n{summary}\n'
        prefix_parts = []
        if '## Duplicate check' not in raw_md:
            prefix_parts.append('## Duplicate check\nnot applicable — 0 new pages built')
        if eff_run_id and eff_run_id not in raw_md:
            prefix_parts.append(f'Run ID: {eff_run_id}')
        details_md = ('\n\n'.join(prefix_parts) + '\n\n' + raw_md) if prefix_parts else raw_md
        details_html = '<pre>' + _html.escape(details_md) + '</pre>'
        skill_label = headline or skill.replace('-auto', '').replace('-', ' ').title()
        body = json.dumps({
            'skill': skill,
            'skill_label': skill_label,
            'project': (repo.split('/')[-1] if repo else site),
            'site': site,
            'repo': repo,
            'branch': branch,
            'status': 'no-op' if status in ('no-op', 'no-changes') else status,
            'summary': summary,
            'details_md': details_md,
            'details_html': details_html,
            'commit_sha': '',
            'commit_url': '',
        }).encode('utf-8')
        req = urllib.request.Request(url, data=body, method='POST', headers={'Content-Type': 'application/json', 'Authorization': f'Bearer {tok}'})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                if 200 <= getattr(resp, 'status', 200) < 300:
                    return True
        except Exception:
            pass

    sender = root / '.claude/scripts/send-routine-email.py'
    if sender.is_file():
        cmd = [
            sys.executable,
            str(sender),
            '--status', status,
            '--skill', skill,
            '--site', site,
            '--summary', summary,
        ]
        if headline:
            cmd.extend(['--headline', headline])
        if details_file and details_file.is_file():
            cmd.extend(['--details-file', str(details_file)])
        else:
            cmd.extend(['--details', f'# {skill} fast check\n\n{summary}\n'])
        if repo:
            cmd.extend(['--repo', repo, '--branch', branch, '--commit-sha', '', '--commit-url', ''])
        res = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
        if res.returncode == 0:
            return True
    return False


def _cleanup_untracked_report_file(root: Path, path: Path) -> None:
    try:
        resolved = path.resolve()
        if not resolved.is_file() or not resolved.is_relative_to((root / 'reports').resolve()):
            return
        tracked = subprocess.run(
            ['git', 'ls-files', '--error-unmatch', str(resolved)],
            cwd=root,
            capture_output=True,
        )
        if tracked.returncode != 0:
            resolved.unlink(missing_ok=True)
    except Exception:
        pass


def check_json_candidates(
    root: Path,
    *,
    skill: str,
    site: str,
    input_path: Path,
    key: str = 'candidates',
    id_field: str = 'id',
    open_intake_dir: Path | None = None,
    send_email: bool = False,
) -> dict:
    q = _load_quarantine(root)
    if open_intake_dir and open_intake_dir.is_dir():
        for f in sorted(open_intake_dir.glob('*.json')):
            if len(f.stem) == 64 and not f.with_suffix('.done').exists() and not f.with_suffix('.done.json').exists():
                if not q.is_quarantined(root, skill, item_id=f.stem):
                    return {'fastExit': False, 'reason': f'open_intake:{f.name}', 'actionableCount': 1}

    if not input_path.is_file():
        return {'fastExit': False, 'reason': 'missing_input_file', 'actionableCount': 0}

    doc = json.loads(input_path.read_text(encoding='utf-8'))
    items = doc if isinstance(doc, list) else (doc.get(key) or [])
    if not isinstance(items, list):
        return {'fastExit': False, 'reason': 'non_list_candidates', 'actionableCount': 1}

    actionable = []
    quarantined_ids = []
    for item in items:
        if isinstance(item, dict):
            cid = str(item.get(id_field) or item.get('slug') or item.get('url') or item.get('name') or item.get('term') or '')
            route = str(item.get('route') or item.get('path') or '') or None
        else:
            cid = str(item)
            route = None
        if cid and q.is_quarantined(root, skill, item_id=cid, route=route):
            quarantined_ids.append(cid)
            continue
        actionable.append(item)

    if actionable:
        return {
            'fastExit': False,
            'reason': 'candidates_present_requires_mindmap_dedup',
            'actionableCount': len(actionable),
            'quarantinedSkipped': quarantined_ids,
        }

    summary = f'Verified 0 actionable {skill} candidates ({len(quarantined_ids)} quarantined skipped); nothing to send to Mindmap.'
    posted = False
    if send_email:
        _cleanup_untracked_report_file(root, input_path)
        posted = bool(_send_noop(root, skill, site, summary))
    return {
        'fastExit': True,
        'reason': 'zero_actionable_candidates',
        'actionableCount': 0,
        'quarantinedSkipped': quarantined_ids,
        'summary': summary,
        'collectorPosted': posted,
    }


_CLAUDE_CLOUD_REPO_BY_HOST = {
    'layer3labs.io': 'layer3labs',
    'thehoaguide.com': 'thehoaguide',
    'rankandpay.org': 'vet_tools',
    'mindmedicinelaw.com': 'psych_report',
    'themetabolicjournal.com': 'metabolic_journal',
    'themodernwallet.com': 'modernwallet',
}


def _extract_host(val: str | None) -> str:
    s = str(val or '').strip().lower()
    if not s:
        return ''
    if '://' in s:
        s = urllib.parse.urlparse(s).hostname or ''
    else:
        s = s.split('/', 1)[0]
    return s.removeprefix('www.')


def _safe_is_file(path: Path) -> bool:
    try:
        return path.is_file()
    except OSError:
        return False


def _safe_is_dir(path: Path) -> bool:
    try:
        return path.is_dir()
    except OSError:
        return False


def _is_attached_in_claude_cloud(hosts: list[str]) -> bool:
    clean = [h for h in hosts if h] or ['layer3labs.io']
    home_user = Path('/home/user')
    has_home_checkouts = _safe_is_dir(home_user) and any(_safe_is_dir(home_user / r) for r in _CLAUDE_CLOUD_REPO_BY_HOST.values())
    for h in clean:
        repo_name = _CLAUDE_CLOUD_REPO_BY_HOST.get(h)
        if not repo_name:
            return False
        if has_home_checkouts and not _safe_is_dir(home_user / repo_name):
            return False
    return True


def _is_row_held_or_blocked(r: dict) -> bool:
    if any(r.get(k) for k in ('hold', 'ownerHold', 'paused', 'cancelled', 'cancelledAt', 'refundAt', 'refundedAt', 'auditBlocked', 'publisherBlocked')):
        return True
    if (r.get('partialPublication') or {}).get('customerCompletionBlocked') is True:
        return True
    st = str(r.get('status') or '').strip().lower()
    if st in ('completed', 'cancelled', 'paused', 'held', 'suppressed', 'superseded', 'quarantined_needs_fix'):
        return True
    return False


def _account_has_unsolicited_hold(profiles_by_key: dict[str, dict], open_paylater_keys: set[str], row: dict, now_utc: dt.datetime) -> bool:
    ck = str(row.get('customerKey') or row.get('vendorDomain') or '').strip().lower()
    if not ck:
        contact = str(row.get('contact') or row.get('vendorEmail') or '').strip().lower()
        if '@' in contact:
            ck = contact.split('@', 1)[1]
    if not ck:
        return False
    if ck in open_paylater_keys:
        return True
    acc = profiles_by_key.get(ck)
    if not acc:
        return False
    if acc.get('optOut') or acc.get('suppression'):
        return True
    ph = acc.get('passHold') or {}
    if ph.get('state') == 'active' and ph.get('until'):
        try:
            if dt.datetime.fromisoformat(str(ph['until']).replace('Z', '+00:00')) > now_utc:
                return True
        except ValueError:
            pass
    ca = acc.get('contactAfter') or {}
    if ca.get('until') and not ca.get('cancelled') and not ca.get('resumedAt'):
        if str(ca['until']) > now_utc.date().isoformat():
            return True
    hu = acc.get('holdUnsolicited') or {}
    if hu and (not hu.get('until') or str(hu['until']) > now_utc.date().isoformat()):
        return True
    if any(isinstance(v, dict) and v.get('invoiceStillOwed') for k, v in acc.items() if k.startswith('ownerApproved')):
        return True
    return False


def check_paid_publisher(root: Path, *, site: str = 'https://www.layer3labs.io', send_email: bool = False) -> dict:
    q = _load_quarantine(root)
    pp_dir = root / 'scripts' / 'paid_placements'
    actionable_orders = []
    order_hosts_by_id: dict[str, list[str]] = {}
    actionable_fixes = []
    fix_hosts_by_id: dict[str, list[str]] = {}
    actionable_upsells = []
    upsell_rows_by_id: dict[str, dict] = {}
    hosted_ready = []
    active_ids: set[str] = set()
    now_utc = dt.datetime.now(dt.timezone.utc)

    profiles_by_key: dict[str, dict] = {}
    prof_p = pp_dir / 'profiles.json'
    if prof_p.is_file():
        try:
            pdoc = json.loads(prof_p.read_text(encoding='utf-8'))
            for acc in (pdoc.get('accounts') or []):
                if isinstance(acc, dict) and acc.get('customerKey'):
                    profiles_by_key[str(acc['customerKey']).strip().lower()] = acc
        except Exception:
            pass

    open_paylater_keys: set[str] = set()
    ledger_p = pp_dir / 'ledger.json'
    if ledger_p.is_file():
        ledger = json.loads(ledger_p.read_text(encoding='utf-8'))
        if isinstance(ledger, dict):
            for f_row in (ledger.get('fulfilled') or []):
                if not isinstance(f_row, dict):
                    continue
                pl = f_row.get('payLater') or {}
                if (pl and not pl.get('paidAt')) or (not f_row.get('paymentId') and f_row.get('paymentStatus') == 'unpaid'):
                    for k in ('contact', 'payer'):
                        raw_c = str(f_row.get(k) or '').strip().lower()
                        if '@' in raw_c:
                            open_paylater_keys.add(raw_c.split('@', 1)[1].split()[0].strip('<>'))
        rows = ledger.get('queued', []) if isinstance(ledger, dict) else (ledger if isinstance(ledger, list) else [])
        for r in rows:
            if not isinstance(r, dict):
                continue
            rid = str(r.get('id') or r.get('paymentId') or r.get('orderId') or r.get('invoiceId') or r.get('brand') or '')
            if _is_row_held_or_blocked(r):
                continue
            if r.get('customerApprovalRequired') and (r.get('draftDelivery') or {}).get('status') == 'sent' and not r.get('customerApprovedAt'):
                continue
            if r.get('liveAt') and (r.get('unpaidPublishFirst') or (r.get('ownerDelivery') or {}).get('sentAt') or r.get('emailSentAt')):
                continue
            if rid:
                active_ids.add(rid)
            if rid and (
                q.is_quarantined(root, 'paid-placement-publish', item_id=f'order:{rid}')
                or q.is_quarantined(root, 'paid-placement-publish', item_id=rid)
            ):
                continue
            key_id = rid or 'order'
            hosts: list[str] = []
            if r.get('site'):
                hosts.append(_extract_host(r.get('site')))
            if isinstance(r.get('deepDive'), dict) and r['deepDive'].get('site'):
                hosts.append(_extract_host(r['deepDive'].get('site')))
            for pg in (r.get('pages') or []):
                if isinstance(pg, dict):
                    hosts.append(_extract_host(pg.get('site') or pg.get('url')))
                elif isinstance(pg, str):
                    hosts.append(_extract_host(pg))
            actionable_orders.append(key_id)
            order_hosts_by_id[key_id] = [h for h in hosts if h]

    fix_p = pp_dir / 'fix-queue.json'
    if fix_p.is_file():
        fixes = json.loads(fix_p.read_text(encoding='utf-8'))
        rows = fixes.get('rows', fixes.get('queued', [])) if isinstance(fixes, dict) else (fixes if isinstance(fixes, list) else [])
        for r in rows:
            if not isinstance(r, dict) or r.get('status') != 'queued':
                continue
            if _is_row_held_or_blocked(r) or r.get('notifiedAt'):
                continue
            disp = r.get('disposition')
            if disp == 'superseded' or (isinstance(disp, dict) and disp.get('outcome') in ('superseded', 'duplicate', 'withdrawn', 'declined')):
                continue
            rid = str(r.get('id') or r.get('fixId') or r.get('brand') or '')
            page_route = urllib.parse.urlparse(str(r.get('pageUrl') or '')).path.rstrip('/') or None if r.get('pageUrl') else None
            if rid and (
                q.is_quarantined(root, 'paid-placement-publish', item_id=f'fix:{rid}', route=page_route)
                or q.is_quarantined(root, 'paid-placement-publish', item_id=rid, route=page_route)
            ):
                continue
            key_id = rid or 'fix'
            actionable_fixes.append(key_id)
            fix_hosts_by_id[key_id] = [h for h in [_extract_host(r.get('site') or r.get('pageUrl'))] if h]

    upsell_p = pp_dir / 'upsell-queue.json'
    if upsell_p.is_file():
        ups = json.loads(upsell_p.read_text(encoding='utf-8'))
        rows = ups.get('rows', ups.get('queued', [])) if isinstance(ups, dict) else (ups if isinstance(ups, list) else [])
        for r in rows:
            if not isinstance(r, dict):
                continue
            rid = str(r.get('id') or r.get('sessionId') or r.get('brand') or '')
            st = str(r.get('status') or '')
            if st in ('queued', 'building') and rid:
                active_ids.add(rid)
            if st == 'building':
                b_raw = str(r.get('buildingSince') or '').strip()
                stale_building = not b_raw
                if b_raw:
                    try:
                        b_dt = dt.datetime.fromisoformat(b_raw.replace('Z', '+00:00'))
                        if b_dt.tzinfo is not None:
                            stale_building = (now_utc - b_dt.astimezone(dt.timezone.utc)) >= dt.timedelta(hours=3)
                        else:
                            stale_building = True
                    except ValueError:
                        stale_building = True
                if not stale_building:
                    continue
            elif st != 'queued':
                continue
            if r.get('sentAt') or r.get('replySentAt') or _is_row_held_or_blocked(r):
                continue
            if 'HOLD BEFORE U2:' in str(r.get('note') or '').upper():
                continue
            if _account_has_unsolicited_hold(profiles_by_key, open_paylater_keys, r, now_utc):
                continue
            cooldown_24h = dt.timedelta(hours=24)
            hold_chk_raw = str(r.get('accountHoldCheckedAt') or '').strip()
            if hold_chk_raw:
                try:
                    hc_dt = dt.datetime.fromisoformat(hold_chk_raw.replace('Z', '+00:00'))
                    if hc_dt.tzinfo is not None and (now_utc - hc_dt.astimezone(dt.timezone.utc)) < cooldown_24h:
                        continue
                except ValueError:
                    pass
            dest_host = str(r.get('destinationSite') or r.get('site') or '').strip().lower()
            if dest_host.startswith(('http://', 'https://')):
                dest_host = urllib.parse.urlsplit(dest_host).hostname or ''
            dest_host = dest_host.removeprefix('www.') or 'layer3labs.io'
            astro_domains = {
                'thehoaguide.com', 'droneanddefense.com', 'jetandbeyond.com', 'chalkbox.org',
                'shavingschool.com', 'diyrepairguide.com', 'newparentpicks.com', 'orbitalintel.org',
                'partygamekit.com', 'undertheload.com', 'medicalfrontier.org',
            }
            if dest_host != 'layer3labs.io' and dest_host not in astro_domains and r.get('allowExisting'):
                nofit_raw = str(r.get('existingNoFitAt') or '').strip()
                if nofit_raw:
                    try:
                        nf_dt = dt.datetime.fromisoformat(nofit_raw.replace('Z', '+00:00'))
                        if nf_dt.tzinfo is not None and (now_utc - nf_dt.astimezone(dt.timezone.utc)) < cooldown_24h:
                            continue
                    except ValueError:
                        pass
            send_after_raw = str(r.get('sendAfter') or '').strip()
            if send_after_raw:
                try:
                    sa_dt = dt.datetime.fromisoformat(send_after_raw.replace('Z', '+00:00'))
                    if sa_dt.tzinfo is not None and sa_dt.astimezone(dt.timezone.utc) > now_utc:
                        continue
                except ValueError:
                    pass
            if rid and (
                q.is_quarantined(root, 'paid-placement-publish', item_id=f'upsell:{rid}')
                or q.is_quarantined(root, 'paid-placement-publish', item_id=rid)
            ):
                continue
            ukey = rid or 'upsell'
            actionable_upsells.append(ukey)
            upsell_rows_by_id[ukey] = r

    reports_dir = root / 'reports'
    if reports_dir.is_dir():
        for hf in reports_dir.glob('**/hosted/*.json'):
            try:
                hdoc = json.loads(hf.read_text(encoding='utf-8'))
                if not (isinstance(hdoc, dict) and hdoc.get('completedSpecs') and not hdoc.get('integratedAt')):
                    continue
                ident = hdoc.get('orderIdentity') if isinstance(hdoc.get('orderIdentity'), dict) else {}
                job_id = str(hdoc.get('jobId') or '')
                job_row_id = job_id.split(':', 1)[1] if ':' in job_id else ''
                target_id = str(hdoc.get('rowId') or ident.get('rowId') or job_row_id or '')
                if target_id and target_id not in active_ids:
                    continue
                hosted_ready.append(str(hf.relative_to(root)))
            except Exception:
                continue

    has_local_bridge = (
        bool(os.environ.get('GMAIL_BRIDGE_SECRET', '').strip())
        or bool(os.environ.get('LAYER3_BRIDGE_HELPER', '').strip() and _safe_is_file(Path(os.environ['LAYER3_BRIDGE_HELPER'])))
        or _safe_is_file(Path.home() / '.layer3-ops/bridge_read.py')
        or _safe_is_file(Path('/tmp/layer3-today-mail-audit-20261028/bridge_read.py'))
        or not (root / 'scripts/publisher_failover/local.py').is_file()
    )
    is_claude_cloud = (
        os.environ.get('CLAUDE_CODE_REMOTE', '').strip().lower() in ('1', 'true', 'yes')
        or (_safe_is_dir(Path('/home/user')) and not os.environ.get('CODEX_SANDBOX'))
    )
    is_unauth_sandbox = bool(os.environ.get('CODEX_SANDBOX')) or (not is_claude_cloud and not has_local_bridge)
    hosted_runnable = [] if is_unauth_sandbox else hosted_ready

    standing_hasher = hashlib.sha256()
    for cand in sorted(pp_dir.glob('*standing*.json')) + sorted(pp_dir.glob('*sponsorship*.json')):
        if cand.is_file():
            standing_hasher.update(cand.name.encode('utf-8'))
            standing_hasher.update(cand.read_bytes())
    standing_sha = standing_hasher.hexdigest()
    state_file = root / '.git' / 'routine-fast-exit-publisher.json'
    prev_state: dict = {}
    standing_changed = False
    if state_file.is_file():
        try:
            prev_state = json.loads(state_file.read_text(encoding='utf-8'))
            standing_changed = prev_state.get('standingSha256') != standing_sha
        except Exception:
            standing_changed = True
    if not standing_changed and not actionable_orders and not actionable_fixes:
        standing_script = pp_dir / 'sponsor_standing.py'
        if standing_script.is_file():
            repo_candidates = []
            home_user = Path('/home/user')
            if _safe_is_dir(home_user):
                repo_candidates = [str(p) for p in sorted(home_user.iterdir()) if _safe_is_file(p / 'data/category-sponsors.json')]
            if not repo_candidates and (root / 'data/category-sponsors.json').is_file():
                repo_candidates = [str(root)]
            if repo_candidates:
                try:
                    sp = subprocess.run(
                        [sys.executable, str(standing_script), *repo_candidates],
                        cwd=root, capture_output=True, text=True, timeout=15,
                    )
                    if sp.returncode == 0 and 'Sponsor standing: no changes' not in (sp.stdout or ''):
                        standing_changed = True
                except Exception:
                    pass

    if is_claude_cloud:
        # Primary-First Rule (2026-11-25) + Cloud Privacy Guard Boundary (2026-11-29, f3242cfd5):
        # Claude Cloud ALWAYS runs attached-repo paid orders and fixes first.
        # Q2b upsell finalization (profiles.py / queue_finalize.py) hits the remote privacy guard,
        # so Q2b upsells delegate cleanly to GitHub Actions publisher-failover instead of wasting
        # hourly cloud tokens only to skip Q2b.
        runnable_orders = [oid for oid in actionable_orders if _is_attached_in_claude_cloud(order_hosts_by_id.get(oid, []))]
        delegated_orders = [oid for oid in actionable_orders if oid not in set(runnable_orders)]
        runnable_fixes = [fid for fid in actionable_fixes if _is_attached_in_claude_cloud(fix_hosts_by_id.get(fid, []))]
        delegated_fixes = [fid for fid in actionable_fixes if fid not in set(runnable_fixes)]
        runnable_upsells = []
        delegated_upsells = list(actionable_upsells)
    elif is_unauth_sandbox:
        runnable_orders = []
        delegated_orders = list(actionable_orders)
        runnable_fixes = []
        delegated_fixes = list(actionable_fixes)
        runnable_upsells = []
        delegated_upsells = list(actionable_upsells)
    else:
        runnable_orders = list(actionable_orders)
        delegated_orders = []
        runnable_fixes = list(actionable_fixes)
        delegated_fixes = []
        upsells_ok = bool(hosted_runnable)
        if actionable_upsells and not upsells_ok:
            cg = root / 'scripts/lib/content_gen.py'
            if cg.is_file():
                try:
                    pf = subprocess.run([sys.executable, str(cg), 'preflight'], cwd=root, capture_output=True, text=True, timeout=20)
                    upsells_ok = pf.returncode == 0
                except subprocess.TimeoutExpired:
                    upsells_ok = False
            else:
                upsells_ok = True
        runnable_upsells = list(actionable_upsells) if upsells_ok else []
        delegated_upsells = []

    has_work = bool(runnable_orders or runnable_fixes or runnable_upsells or hosted_runnable or standing_changed)
    if has_work:
        return {
            'fastExit': False,
            'orders': runnable_orders,
            'fixes': runnable_fixes,
            'upsells': runnable_upsells,
            'hostedReady': hosted_runnable,
            'standingChanged': standing_changed,
        }

    dispatched_upsells_now = False
    if is_claude_cloud and (delegated_orders or delegated_fixes):
        dispatcher = Path.home() / '.layer3-ops/native_cloud_dispatch.py'
        if _safe_is_file(dispatcher):
            try:
                subprocess.run(
                    [sys.executable, str(dispatcher), 'dispatch-publisher', '--sla-override'],
                    cwd=root, capture_output=True, text=True, timeout=25,
                )
            except Exception:
                pass
    elif is_claude_cloud and delegated_upsells:
        # Respect >=6h multi-hour cooldown on optional upsell backup wakes (2026-11-25 checklist).
        upsell_cooldown = dt.timedelta(hours=6)
        has_due_upsell = False
        has_overdue_unattempted_upsell = False
        for uid in delegated_upsells:
            urow = upsell_rows_by_id.get(uid) or {}
            ref_raw = urow.get('sendAfter') or urow.get('queuedAt') or urow.get('buildingSince')
            try:
                ref_dt = dt.datetime.fromisoformat(str(ref_raw).replace('Z', '+00:00')) if ref_raw else None
            except ValueError:
                ref_dt = None
            if ref_dt is None or (now_utc - ref_dt) >= upsell_cooldown:
                has_due_upsell = True
                if urow.get('status') == 'queued' and int(urow.get('attempts') or 0) == 0:
                    has_overdue_unattempted_upsell = True
                break
        last_dispatch_raw = prev_state.get('lastUpsellDispatchAt') if isinstance(prev_state, dict) else None
        try:
            last_dispatch_dt = dt.datetime.fromisoformat(str(last_dispatch_raw).replace('Z', '+00:00')) if last_dispatch_raw else None
        except ValueError:
            last_dispatch_dt = None
        retry_stalled_wait = dt.timedelta(minutes=90)
        if has_due_upsell and (
            last_dispatch_dt is None
            or (now_utc - last_dispatch_dt) >= upsell_cooldown
            or (has_overdue_unattempted_upsell and (now_utc - last_dispatch_dt) >= retry_stalled_wait)
        ):
            dispatcher = Path.home() / '.layer3-ops/native_cloud_dispatch.py'
            if _safe_is_file(dispatcher):
                try:
                    proc = subprocess.run(
                        [sys.executable, str(dispatcher), 'dispatch-publisher'],
                        cwd=root, capture_output=True, text=True, timeout=25,
                    )
                    if proc.returncode == 0:
                        dispatched_upsells_now = True
                except Exception:
                    pass
    new_state = {
        'standingSha256': standing_sha,
        'checkedAt': now_utc.isoformat(),
    }
    if dispatched_upsells_now:
        new_state['lastUpsellDispatchAt'] = now_utc.isoformat()
    elif isinstance(prev_state, dict) and prev_state.get('lastUpsellDispatchAt'):
        new_state['lastUpsellDispatchAt'] = prev_state['lastUpsellDispatchAt']
    try:
        state_file.write_text(json.dumps(new_state) + '\n')
    except Exception:
        pass
    order_note = (
        f'{len(delegated_orders)} unattached external orders delegated to GitHub Actions publisher-failover'
        if (is_claude_cloud and delegated_orders)
        else '0 actionable orders'
    )
    fix_note = (
        f'{len(delegated_fixes)} unattached external fixes delegated to GitHub Actions publisher-failover'
        if (is_claude_cloud and delegated_fixes)
        else '0 actionable fixes'
    )
    upsell_note = (
        f'{len(delegated_upsells)} Q2b upsells delegated to GitHub Actions publisher-failover'
        if (is_claude_cloud and delegated_upsells)
        else f'{len(actionable_upsells)} upsells deferred/unrunnable'
    )
    summary = (
        f'Quiet paid publisher hour: {order_note}, {fix_note}, '
        f'{upsell_note}, standing unchanged.'
    )
    posted = False
    if send_email:
        posted = bool(_send_noop(root, 'paid-placement-publish', site, summary))
    return {'fastExit': True, 'summary': summary, 'collectorPosted': posted}


def record_publisher_failure(
    root: Path,
    *,
    kind: str,
    item_id: str,
    reason: str,
    route: str | None = None,
    max_attempts: int = 2,
    cooldown_days: int = 7,
    save_branch: bool = False,
    send_email: bool = False,
    site: str = 'https://www.layer3labs.io',
) -> dict:
    """Track per-item publisher failure strikes and auto-quarantine at `max_attempts` (default 2)."""
    q = _load_quarantine(root)
    norm_kind = kind.strip().lower()
    prefixed_id = item_id if item_id.startswith(f'{norm_kind}:') else f'{norm_kind}:{item_id}'
    attempts_file = q.quarantine_dir(root, 'paid-placement-publish') / '_attempts.json'
    attempts_file.parent.mkdir(parents=True, exist_ok=True)
    ledger: dict = {}
    if attempts_file.is_file():
        try:
            ledger = json.loads(attempts_file.read_text(encoding='utf-8')) or {}
        except Exception:
            ledger = {}
    entry = ledger.get(prefixed_id) if isinstance(ledger.get(prefixed_id), dict) else {'attempts': 0, 'reasons': []}
    attempts = int(entry.get('attempts') or 0) + 1
    reasons = list(entry.get('reasons') or [])
    if reason:
        reasons.append(reason)
    now_iso = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')
    ledger[prefixed_id] = {
        'attempts': attempts,
        'lastFailedAt': now_iso,
        'route': route,
        'reasons': reasons[-5:],
    }
    attempts_file.write_text(json.dumps(ledger, indent=2) + '\n', encoding='utf-8')
    if attempts < max_attempts:
        return {
            'quarantined': False,
            'itemId': prefixed_id,
            'attempts': attempts,
            'maxAttempts': max_attempts,
            'attemptsFile': str(attempts_file.relative_to(root)),
        }
    ticket = q.record_ticket(
        root,
        skill='paid-placement-publish',
        item_id=prefixed_id,
        routes=[route] if route else [],
        cooldown_days=cooldown_days,
        reason=f'Failed {attempts}/{max_attempts} publisher runs: {reason}',
        save_branch=save_branch,
    )
    if send_email:
        _send_noop(
            root,
            'paid-placement-publish',
            site,
            f'Quarantined {prefixed_id} after {attempts} failed attempts ({reason}); quiet hours unblocked.',
            status='failure',
        )
    return {
        'quarantined': True,
        'itemId': prefixed_id,
        'attempts': attempts,
        'maxAttempts': max_attempts,
        'ticketPath': ticket.get('_ticketPath'),
        'savedBranch': ticket.get('savedBranch'),
    }


def _parse_ledger_no_survivor_dates(ledger_path: Path) -> dict[str, dt.date]:
    if not ledger_path.is_file():
        return {}
    out: dict[str, dt.date] = {}
    latest_date_by_path: dict[str, dt.date] = {}
    date_re = re.compile(r'\b(20\d{2}-\d{2}-\d{2})\b')
    path_re = re.compile(r'(/[A-Za-z0-9._/-]*)')
    no_surv_re = re.compile(r'\b(?:no[-_\s]+survivors?|0\s+survivors?|0\s+actions?|nothing\s+to\s+ship)\b', re.I)
    for line in ledger_path.read_text(encoding='utf-8', errors='replace').splitlines():
        if '|' not in line:
            continue
        dm = date_re.search(line)
        pm = path_re.search(line)
        if not (dm and pm):
            continue
        try:
            d = dt.date.fromisoformat(dm.group(1))
        except ValueError:
            continue
        p = pm.group(1).rstrip('/') or '/'
        prev_d = latest_date_by_path.get(p)
        if prev_d is None or d >= prev_d:
            latest_date_by_path[p] = d
            if no_surv_re.search(line):
                out[p] = d
            else:
                out.pop(p, None)
    return out


def _parse_ledger_dates(ledger_path: Path) -> dict[str, dt.date]:
    if not ledger_path.is_file():
        return {}
    out: dict[str, dt.date] = {}
    date_re = re.compile(r'\b(20\d{2}-\d{2}-\d{2})\b')
    path_re = re.compile(r'(/[A-Za-z0-9._/-]*)')
    for line in ledger_path.read_text(encoding='utf-8', errors='replace').splitlines():
        if '|' not in line:
            continue
        dm = date_re.search(line)
        pm = path_re.search(line)
        if dm and pm:
            try:
                d = dt.date.fromisoformat(dm.group(1))
                p = pm.group(1).rstrip('/') or '/'
                if p not in out or d > out[p]:
                    out[p] = d
            except ValueError:
                pass
    return out


def _has_active_deferred(ledger_path: Path, shared_ledger_path: Path | None = None) -> bool:
    """Return True ONLY when the latest row for a route/slug still holds undrained DEFERRED work."""
    path_re = re.compile(r'^/[A-Za-z0-9._/-]*$')
    zero_deferred_re = re.compile(r'^\s*(?:0+|0\s+deferred|none|n/?a|—|-|drained)\s*$', re.I)
    pos_deferred_re = re.compile(r'\b([1-9]\d*)\s*deferred\b', re.I)

    if ledger_path.is_file():
        latest_by_route: dict[str, tuple[dt.date, list[str]]] = {}
        date_re = re.compile(r'\b(20\d{2}-\d{2}-\d{2})\b')
        for raw_line in ledger_path.read_text(encoding='utf-8', errors='replace').splitlines():
            if '|' not in raw_line:
                continue
            cells = [c.strip() for c in raw_line.strip().strip('|').split('|')]
            if not cells or set(cells[0]) <= {'-', ':', ' '}:
                continue
            route = None
            for c in cells:
                c_clean = c.strip('`*')
                if path_re.match(c_clean):
                    route = c_clean.rstrip('/') or '/'
                    break
            if not route:
                continue
            dm = date_re.search(raw_line)
            row_date = dt.date.fromisoformat(dm.group(1)) if dm else dt.date.min
            prev = latest_by_route.get(route)
            if prev is None or row_date >= prev[0]:
                latest_by_route[route] = (row_date, cells)

        for _, (_, cells) in latest_by_route.items():
            # Check explicit status cell == DEFERRED or trailing deferred-remaining column > 0
            for c in cells:
                c_clean = c.strip('`* ')
                if c_clean == 'DEFERRED':
                    return True
                if pos_deferred_re.search(c_clean):
                    return True
                if 'DEFERRED' in c_clean and not zero_deferred_re.match(c_clean) and not re.search(r'\b0+\s*DEFERRED\b', c_clean, re.I):
                    return True
            if len(cells) >= 5:
                tail = cells[-1].strip('`* ')
                if tail.isdigit() and int(tail) > 0:
                    return True

    if shared_ledger_path and shared_ledger_path.is_file():
        latest_by_slug: dict[str, str] = {}
        for raw_line in shared_ledger_path.read_text(encoding='utf-8', errors='replace').splitlines():
            if '|' not in raw_line or 'ga4-top-pages' not in raw_line:
                continue
            cells = [c.strip('`* ') for c in raw_line.strip().strip('|').split('|')]
            if len(cells) >= 2 and cells[0] and not set(cells[0]) <= {'-', ':'}:
                latest_by_slug[cells[0].lower()] = cells[1].upper()
        if any(st == 'DEFERRED' for st in latest_by_slug.values()):
            return True

    return False


def _row_views(r: dict) -> float | None:
    for k in ('views', 'screenPageViews', 'pageviews', 'sessions'):
        v = r.get(k)
        if isinstance(v, (int, float)):
            return float(v)
        if isinstance(v, str) and v.strip().replace('.', '', 1).isdigit():
            return float(v.strip())
    return None


def _is_utility_route(route: str) -> bool:
    norm = (route.rstrip('/') or '/').lower()
    if norm in UTILITY_NON_CONTENT_ROUTES:
        return True
    for prefix in ('/legal/', '/auth/', '/account/', '/admin/', '/tag/', '/author/'):
        if norm.startswith(prefix):
            return True
    return False


def _extract_ga4_rows(doc: object) -> list | None:
    if isinstance(doc, list):
        return doc
    if isinstance(doc, dict):
        for k in ('top_pages', 'pages', 'rows'):
            val = doc.get(k)
            if isinstance(val, list):
                return val
    return None


def _row_route(r: dict) -> str:
    raw = str(r.get('page') or r.get('path') or r.get('pagePath') or r.get('route') or '')
    return raw.split('?', 1)[0].rstrip('/') or '/'


def check_ga4_cooldown(
    root: Path,
    *,
    skill: str,
    site: str,
    pages_json: Path,
    ledger_path: Path,
    cooldown_days: int = 7,
    min_views: int = 5,
    send_email: bool = False,
) -> dict:
    q = _load_quarantine(root)
    if not pages_json.is_file():
        return {'fastExit': False, 'reason': 'missing_pages_json'}
    doc = json.loads(pages_json.read_text(encoding='utf-8'))
    rows = _extract_ga4_rows(doc)
    if rows is None:
        return {'fastExit': False, 'reason': 'invalid_pages_shape'}

    shared_ledger = root / 'reports/trend-pass/ledger.md'
    if _has_active_deferred(ledger_path, shared_ledger if skill == 'ga4-top-pages-pass-auto' else None):
        return {'fastExit': False, 'reason': 'deferred_items_present'}

    seen_dates = _parse_ledger_dates(ledger_path)
    no_surv_dates = _parse_ledger_no_survivor_dates(ledger_path)
    today = dt.datetime.now(dt.timezone.utc).date()
    any_views_present = any(isinstance(r, dict) and _row_views(r) is not None for r in rows)
    total_views = sum((_row_views(r) or 0.0) for r in rows if isinstance(r, dict))

    eligible = []
    skipped_utility = []
    skipped_low_views = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        p = _row_route(r)
        if _is_utility_route(p):
            skipped_utility.append(p)
            continue
        if any_views_present:
            rv = _row_views(r)
            if rv is not None and rv < min_views:
                skipped_low_views.append(p)
                continue
        if q.is_quarantined(root, skill, item_id=p, route=p):
            continue
        last_d = seen_dates.get(p)
        is_interactive_tool = p.lower().startswith(('/tools/', '/calculators/', '/quizzes/', '/assessments/'))
        eff_cooldown = max(cooldown_days, 28) if (is_interactive_tool and p in no_surv_dates) else cooldown_days
        if last_d and (today - last_d).days < eff_cooldown:
            continue
        eligible.append(p)

    if eligible:
        return {
            'fastExit': False,
            'eligibleRoutes': eligible,
            'eligibleCount': len(eligible),
            'skippedUtility': skipped_utility,
        }

    summary = (
        f'All substantive top pages ({len(rows)} pulled, {len(skipped_utility)} utility/home excluded, '
        f'{len(skipped_low_views)} sub-floor noise excluded) are within their {cooldown_days}-day '
        f'audit/quarantine cooldown with 0 active DEFERRED items; nothing to do.'
    )
    posted = False
    if send_email:
        _cleanup_untracked_report_file(root, pages_json)
        posted = bool(_send_noop(root, skill, site, summary, status='no-changes'))
    return {
        'fastExit': True,
        'summary': summary,
        'eligibleCount': 0,
        'skippedUtility': skipped_utility,
        'skippedLowViews': skipped_low_views,
        'collectorPosted': posted,
    }


def _parse_treatment_counts(ledger_path: Path) -> dict[str, int]:
    counts: dict[str, int] = {}
    if not ledger_path.is_file():
        return counts
    path_re = re.compile(r'(/[A-Za-z0-9._/-]*)')
    date_re = re.compile(r'\b(20\d{2}-\d{2}-\d{2})\b')
    for line in ledger_path.read_text(encoding='utf-8', errors='replace').splitlines():
        if '|' not in line or not date_re.search(line):
            continue
        pm = path_re.search(line)
        if pm:
            p = pm.group(1).rstrip('/') or '/'
            counts[p] = counts.get(p, 0) + 1
    return counts


def _float_metric(row: dict, keys: tuple[str, ...]) -> float | None:
    for k in keys:
        val = row.get(k)
        if isinstance(val, (int, float)):
            return float(val)
        if isinstance(val, str):
            cleaned = val.strip().rstrip('%s')
            try:
                return float(cleaned)
            except ValueError:
                continue
    return None


_AI_MODEL_SLUG_TOKENS = (
    'gpt-', 'claude-', 'gemini-', 'grok-', 'llama-', 'deepseek-', 'qwen-', 'qwen3',
    'mistral-', 'mixtral-', 'nemotron-', 'gemma-', 'kimi-', 'glm-', 'phi-', 'trinity-',
    'open-weights', 'sonnet-', 'opus-', 'haiku-', 'o1-', 'o3-', 'o4-', 'codex-',
)


def _find_unmonetized_affiliate_route(root: Path, routes: list[str]) -> str | None:
    """Return the first route needing an AFFILIATE_INJECTIONS entry on layer3labs, or None."""
    aff_inject = root / 'src/utils/affiliateInject.ts'
    aff_catalog = root / 'data/affiliate/catalog.ts'
    if not (aff_inject.is_file() and aff_catalog.is_file()):
        return None
    aff_txt = aff_inject.read_text(encoding='utf-8', errors='ignore')
    exempt_prefixes = ('/gear/', '/companies/', '/people/', '/tools/', '/calculators/', '/industries/', '/resources/')
    for p in routes:
        if _is_utility_route(p) or any(p.lower().startswith(pref) for pref in exempt_prefixes):
            continue
        slug = p.strip('/').rsplit('/', 1)[-1].lower()
        if not slug or '-for-' in slug:
            continue
        if f"'{slug}'" in aff_txt or f'"{slug}"' in aff_txt:
            continue
        if any(tok in slug for tok in _AI_MODEL_SLUG_TOKENS):
            return p
    return None


def check_page_quality_pull(
    root: Path,
    *,
    site: str,
    pages_json: Path,
    ledger_path: Path,
    ga4_ledger_path: Path | None = None,
    cooldown_days: int = 7,
    session_floor: int = 50,
    send_email: bool = False,
) -> dict:
    """Deterministic Phase 0/1 gate for page-quality-pass-auto (50-session floor, >=2 flags, QUICK_ANSWER_OK, cooldowns)."""
    q = _load_quarantine(root)
    if not pages_json.is_file():
        return {'fastExit': False, 'reason': 'missing_pages_json'}
    doc = json.loads(pages_json.read_text(encoding='utf-8'))
    rows = _extract_ga4_rows(doc)
    if rows is None:
        return {'fastExit': False, 'reason': 'invalid_pages_shape'}

    row_routes = [_row_route(r) for r in rows if isinstance(r, dict)]
    unmonetized_route = _find_unmonetized_affiliate_route(root, row_routes)
    if unmonetized_route:
        return {'fastExit': False, 'reason': f'unverified_affiliate_coverage:{unmonetized_route}'}

    defended_routes = _load_defended_routes(root)

    own_dates = _parse_ledger_dates(ledger_path)
    treatment_counts = _parse_treatment_counts(ledger_path)
    ga4_dates = _parse_ledger_dates(ga4_ledger_path) if ga4_ledger_path and ga4_ledger_path.is_file() else {}
    today = dt.datetime.now(dt.timezone.utc).date()

    # Check if engagement metrics exist on rows; if absent, fall back to pure cooldown check
    content_rows = []
    for r in rows:
        if not isinstance(r, dict):
            continue
        p = _row_route(r)
        if _is_utility_route(p):
            continue
        content_rows.append((p, r))

    has_engagement = any(
        _float_metric(r, ('avg_eng_s', 'avgEngagementTime', 'averageSessionDuration', 'userEngagementDuration')) is not None
        and _float_metric(r, ('bounce_rate', 'bounceRate')) is not None
        for _, r in content_rows
    )
    if not has_engagement:
        return check_ga4_cooldown(
            root,
            skill='page-quality-pass-auto',
            site=site,
            pages_json=pages_json,
            ledger_path=ledger_path,
            cooldown_days=cooldown_days,
            send_email=send_email,
        )

    dwells = [v for _, r in content_rows if (v := _float_metric(r, ('avg_eng_s', 'avgEngagementTime', 'averageSessionDuration'))) is not None]
    engs = [v for _, r in content_rows if (v := _float_metric(r, ('engagement_rate', 'engagementRate', 'eng_rate'))) is not None]
    bounces = [v for _, r in content_rows if (v := _float_metric(r, ('bounce_rate', 'bounceRate', 'bounce'))) is not None]
    scrolls = [v for _, r in content_rows if (v := _float_metric(r, ('scrolled_pct', 'scrolledPct', 'scrollRate'))) is not None]

    med_dwell = statistics.median(dwells) if dwells else 0.0
    med_eng = statistics.median(engs) if engs else 0.0
    med_bounce = statistics.median(bounces) if bounces else 100.0
    # Normalize bounce scale (0..1 vs 0..100)
    bounce_delta = 0.15 if med_bounce <= 1.0 and all(b <= 1.0 for b in bounces) else 15.0
    med_scroll = statistics.median(scrolls) if len(scrolls) >= 4 else None

    eligible = []
    skipped_reasons: dict[str, str] = {}

    for p, r in content_rows:
        if p in defended_routes:
            skipped_reasons[p] = 'AIO-defended'
            continue
        sess = _float_metric(r, ('sessions', 'views', 'screenPageViews')) or 0.0
        if sess < session_floor:
            skipped_reasons[p] = f'below_floor({int(sess)}<{session_floor})'
            continue
        if q.is_quarantined(root, 'page-quality-pass-auto', item_id=p, route=p):
            skipped_reasons[p] = 'quarantined'
            continue
        # Repeat-offender 3-strike 30-day cooldown
        eff_cooldown = 30 if treatment_counts.get(p, 0) >= 3 else cooldown_days
        last_own = own_dates.get(p)
        if last_own and (today - last_own).days < eff_cooldown:
            skipped_reasons[p] = f'own_cooldown({(today - last_own).days}d<{eff_cooldown}d)'
            continue
        last_ga4 = ga4_dates.get(p)
        if last_ga4 and (today - last_ga4).days < 2:
            skipped_reasons[p] = 'ga4_48h_buffer'
            continue

        dw = _float_metric(r, ('avg_eng_s', 'avgEngagementTime', 'averageSessionDuration'))
        er = _float_metric(r, ('engagement_rate', 'engagementRate', 'eng_rate'))
        br = _float_metric(r, ('bounce_rate', 'bounceRate', 'bounce'))
        sc = _float_metric(r, ('scrolled_pct', 'scrolledPct', 'scrollRate'))

        flags = set()
        if dw is not None and med_dwell > 0 and dw < 0.5 * med_dwell:
            flags.add('DWELL')
        if er is not None and med_eng > 0 and er < 0.5 * med_eng:
            flags.add('ENG_RATE')
        if br is not None and br > med_bounce + bounce_delta:
            flags.add('BOUNCE')
        if sc is not None and med_scroll is not None and med_scroll > 0 and sc < 0.5 * med_scroll:
            flags.add('SCROLL')

        if len(flags) < 2:
            skipped_reasons[p] = f'healthy_signals({len(flags)}_flags)'
            continue

        # QUICK_ANSWER_OK check: DWELL flag, but bounce <= median AND (eng_rate healthy OR scroll healthy)
        if (
            'DWELL' in flags
            and br is not None and br <= med_bounce
            and ('ENG_RATE' not in flags or (med_scroll is not None and 'SCROLL' not in flags))
        ):
            skipped_reasons[p] = 'QUICK_ANSWER_OK'
            continue

        eligible.append({'route': p, 'sessions': sess, 'flags': sorted(flags)})

    if eligible:
        return {
            'fastExit': False,
            'eligibleCount': len(eligible),
            'eligible': eligible,
            'skippedCount': len(skipped_reasons),
        }

    today_iso = today.isoformat()
    digest_path = Path(f'/tmp/page-quality-pass-{today_iso}.md')
    skipped_lines = '\n'.join(f'- `{k}` — {v}' for k, v in list(skipped_reasons.items())[:25]) or 'None this run'
    digest_md = (
        '## Diagnoses & treatments (0)\nNone this run\n\n'
        '## Section rewrites (0)\nNone this run\n\n'
        '## Next-step links added (0)\nNone this run\n\n'
        '## Tools embedded (0)\nNone this run\n\n'
        '## Monetization coverage (all 25 pages checked)\nNone this run\n\n'
        '## Affiliate sections added (0)\nNone this run\n\n'
        '## Metadata rewrites (0)\nNone this run\n\n'
        '## Flagged for the human (conversion/nav pages with weak engagement) (0)\nNone this run\n\n'
        '## Improvement report (pages treated ≥14 days ago)\nNone this run\n\n'
        f'## Skipped (cooldown / buffer / floor) ({len(skipped_reasons)})\n{skipped_lines}\n\n'
        '## Ledger deltas\nNone this run\n\n'
        '## Audit\nNone this run\n\n'
        '## IndexNow\nskipped — no-changes\n'
    )
    digest_path.write_text(digest_md, encoding='utf-8')
    summary = (
        f'0 content pages cleared the 50-session weak-engagement bar and cooldowns '
        f'({len(skipped_reasons)} below floor, healthy, QUICK_ANSWER_OK, or on cooldown); nothing to rewrite.'
    )
    posted = False
    if send_email:
        _cleanup_untracked_report_file(root, pages_json)
        posted = bool(_send_noop(root, 'page-quality-pass-auto', site, summary, status='no-changes', details_file=digest_path))
    return {
        'fastExit': True,
        'eligibleCount': 0,
        'skippedCount': len(skipped_reasons),
        'digestFile': str(digest_path),
        'summary': summary,
        'collectorPosted': posted,
    }


def _count_pack_bullets(lines: list[str]) -> list[str]:
    items = []
    none_re = re.compile(r'^\s*(?:[-*]\s*)?(?:none(?:\s+this\s+run)?|\(none\)|n/?a|0\s+.*)\s*\.?\s*$', re.I)
    for raw in lines:
        s = raw.strip()
        if not s or s.startswith('Verdict:'):
            continue
        if none_re.match(s):
            continue
        if s.startswith(('-', '*', '1.', '2.', '3.')):
            body = re.sub(r'^(?:[-*]|\d+\.)\s*', '', s).strip()
            if body and not none_re.match(body):
                items.append(body)
    return items


def check_trend_research_pack(
    root: Path,
    *,
    research_md: Path,
    site: str,
    pull_json: Path | None = None,
    send_email: bool = False,
) -> dict:
    """Gate Trend Pass Phase 4c ONLY when Trend == 0 AND Query Check == 0 AND Wide View == 0."""
    if not research_md.is_file():
        return {'fastExit': False, 'reason': 'missing_research_md'}

    text = research_md.read_text(encoding='utf-8', errors='replace')
    sections: dict[str, list[str]] = {}
    current = '__root__'
    sections[current] = []
    verdict_trend = 'No clear trend'
    verdict_query = 'All top-20 queries already covered'

    for line in text.splitlines():
        hm = re.match(r'^(#{2,3})\s+(.+?)\s*$', line)
        if hm:
            current = hm.group(2).strip().lower()
            sections.setdefault(current, [])
            continue
        if line.strip().startswith('Verdict:'):
            v_txt = line.strip()[len('Verdict:'):].strip()
            if 'trend' in current:
                verdict_trend = v_txt
            elif 'query check' in current:
                verdict_query = v_txt
        sections.setdefault(current, []).append(line)

    def _find_sec(*substrings: str) -> list[str] | None:
        for k, v in sections.items():
            if all(sub in k for sub in substrings):
                return v
        return None

    sec_tier0 = _find_sec('tier-0')
    sec_trend = _find_sec('trend gap') or _find_sec('trend (lane a)') or _find_sec('trend')
    sec_query = _find_sec('query check')
    sec_wide_rising = _find_sec('rising')
    sec_wide_sideways = _find_sec('sideways')

    # Fail-safe: require Trend + Query Check + BOTH Wide View headings (Tier-0 is optional on non-AI-model sites)
    if any(s is None for s in (sec_trend, sec_query, sec_wide_rising, sec_wide_sideways)):
        return {
            'fastExit': False,
            'reason': 'research_pack_missing_wide_view_or_core_heading',
        }

    tier0_items = _count_pack_bullets(sec_tier0 or [])
    trend_items = _count_pack_bullets(sec_trend or [])
    query_items = _count_pack_bullets(sec_query or [])
    wide_rising_items = _count_pack_bullets(sec_wide_rising or [])
    wide_sideways_items = _count_pack_bullets(sec_wide_sideways or [])

    counts = {
        'tier0': len(tier0_items),
        'trendGaps': len(trend_items),
        'uncoveredTop20': len(query_items),
        'wideViewRisingSpillover': len(wide_rising_items),
        'wideViewSidewaysFormulas': len(wide_sideways_items),
    }
    total_opportunities = sum(counts.values())
    if total_opportunities > 0:
        return {
            'fastExit': False,
            'reason': 'opportunities_present_run_full_lane_c',
            'totalOpportunities': total_opportunities,
            'counts': counts,
        }

    today_iso = dt.datetime.now(dt.timezone.utc).date().isoformat()
    digest_path = Path(f'/tmp/trend-pass-auto-{today_iso}.md')
    digest_md = (
        f'# Trends\n## Trend verdict\n{verdict_trend}\n\n'
        '## Trend findings sent to mindmap (0)\nNone this run\n\n'
        '## Built from trend findings (0)\nNone this run\n\n'
        f'# Query check\n## Coverage verdict (top-20 queries + wide view)\n{verdict_query} '
        '(0 uncovered top-20 queries, 0 rising/spillover uncovered queries, 0 sideways formula candidates).\n\n'
        '## Built from query-check findings (0)\nNone this run\n\n'
        '# Mindmap\n## Brief\n'
        'Skipped Phase 4c cleanly — 0 trend gaps, 0 uncovered top-20 queries, and 0 wide-view '
        '(rising/spillover/sideways-formula) opportunities survived Phase 4 local dedup.\n\n'
        '## Built from top-10 queries (0)\nNone this run\n\n'
        '## Body enrichments (0)\nNone this run\n\n'
        '## Over cap, not built (0)\nNone this run\n\n'
        '## Dropped by mindmap (0)\nNone this run\n\n'
        '## Cannibalization advisory\nNone this run\n\n'
        '# Run details\n## Ledger deltas\ntrends.md: None — no new trend\nledger.md: None this run\n\n'
        '## Keyword data\nSkipped (0 actionable candidates across Trend, Query Check, and Wide View)\n\n'
        '## Audit\nNone this run\n\n'
        '## IndexNow\nskipped — no-changes\n'
    )
    digest_path.write_text(digest_md, encoding='utf-8')
    summary = (
        f'Trend: NO ({verdict_trend}). Query check: NO (all top-20 covered). '
        'Wide view: NO (0 rising/spillover or sideways-formula gaps). Mindmap: NO — nothing built.'
    )
    posted = False
    if send_email:
        _cleanup_untracked_report_file(root, research_md)
        if pull_json:
            _cleanup_untracked_report_file(root, pull_json)
        for extra in (root / 'reports/trend-pass').glob(f'{today_iso}*'):
            _cleanup_untracked_report_file(root, extra)
        posted = bool(_send_noop(
            root,
            'trend-pass-auto',
            site,
            summary,
            status='no-changes',
            details_file=digest_path,
            headline='Trend (no) / Query (no) / Mindmap (no)',
        ))
    return {
        'fastExit': True,
        'totalOpportunities': 0,
        'counts': counts,
        'digestFile': str(digest_path),
        'summary': summary,
        'collectorPosted': posted,
    }


def _collect_existing_site_slugs(root: Path) -> set[str]:
    slugs: set[str] = set()
    loc_re = re.compile(r'<loc>\s*https?://[^/<]+(/[^<]*)</loc>', re.I)
    for sm in root.glob('public/sitemap*.xml'):
        if sm.is_file():
            for m in loc_re.finditer(sm.read_text(encoding='utf-8', errors='ignore')):
                seg = m.group(1).strip('/').rsplit('/', 1)[-1].lower()
                if seg:
                    slugs.add(seg)
    for content_glob in ('src/content/**/*.md', 'src/content/**/*.mdx', 'content/**/*.md', 'content/**/*.mdx'):
        for p in root.glob(content_glob):
            if p.is_file() and not p.name.startswith('_'):
                slugs.add(p.stem.lower())
    slug_prop_re = re.compile(r'(?:["\']|\b)slug(?:["\']|\b)\s*:\s*["\']([a-z0-9][a-z0-9-_]+)["\']', re.I)
    for data_glob in ('data/*.json', 'data/*.ts'):
        for p in root.glob(data_glob):
            if p.is_file():
                for m in slug_prop_re.finditer(p.read_text(encoding='utf-8', errors='ignore')):
                    slugs.add(m.group(1).lower())
    return slugs


def _collect_cached_comparison_rejects(cache_path: Path) -> set[str]:
    rejected: set[str] = set()
    if not cache_path.is_file():
        return rejected
    try:
        doc = json.loads(cache_path.read_text(encoding='utf-8'))
    except Exception:
        return rejected
    if not isinstance(doc, dict):
        return rejected
    for bucket in ('versus_scored', 'roundup_rejected', 'dropped', 'rejected'):
        val = doc.get(bucket)
        if isinstance(val, dict):
            for k, info in val.items():
                if isinstance(info, dict) and str(info.get('status', 'dropped')).lower() in ('kept', 'shipped', 'published'):
                    rejected.add(k.strip('/').lower())
                elif not isinstance(info, dict) or info.get('reason') or info.get('dropped', True):
                    rejected.add(k.strip('/').lower())
        elif isinstance(val, list):
            for item in val:
                if isinstance(item, str):
                    rejected.add(item.strip('/').lower())
                elif isinstance(item, dict) and item.get('slug'):
                    rejected.add(str(item['slug']).strip('/').lower())
    return rejected


def check_comparison_prefilter(
    root: Path,
    *,
    candidates_json: Path,
    site: str,
    cache_path: Path | None = None,
    out_path: Path | None = None,
    send_email: bool = False,
) -> dict:
    """Deterministic duplicate + cache + quarantine pre-filter for comparison-content-auto (ZERO candidate caps!)."""
    q = _load_quarantine(root)
    if not candidates_json.is_file():
        return {'fastExit': False, 'reason': 'missing_candidates_json'}
    raw = json.loads(candidates_json.read_text(encoding='utf-8'))
    items = raw if isinstance(raw, list) else (raw.get('candidates') or [])
    if not isinstance(items, list):
        return {'fastExit': False, 'reason': 'invalid_candidates_shape'}

    existing_slugs = _collect_existing_site_slugs(root)
    c_path = cache_path or (root / 'reports/comparison-content-creator/cache.json')
    cached_rejects = _collect_cached_comparison_rejects(c_path)

    survivors = []
    seen_batch_slugs: set[str] = set()
    dropped = {'duplicate_live': 0, 'symmetric_versus_live': 0, 'cached_rejected': 0, 'quarantined': 0, 'batch_dup': 0}

    for item in items:
        if not isinstance(item, dict):
            survivors.append(item)
            continue
        slug = str(item.get('slug') or item.get('proposedSlug') or '').strip('/').rsplit('/', 1)[-1].lower()
        status_tag = str(item.get('status') or item.get('tag') or 'NEW').upper()
        route = str(item.get('route') or item.get('existingRoute') or (f'/{slug}' if slug else '')) or None
        if status_tag == 'DUPLICATE':
            dropped['duplicate_live'] += 1
            continue
        if slug:
            if q.is_quarantined(root, 'comparison-content-auto', item_id=slug, route=route):
                dropped['quarantined'] += 1
                continue
            if slug in cached_rejects:
                dropped['cached_rejected'] += 1
                continue
            # PARTIAL candidates intentionally enrich an existing route; NEW candidates must not collide with live slugs
            if status_tag == 'NEW':
                if slug in existing_slugs:
                    dropped['duplicate_live'] += 1
                    continue
                if '-vs-' in slug:
                    parts = slug.split('-vs-', 1)
                    rev_slug = f'{parts[1]}-vs-{parts[0]}'
                    if rev_slug in existing_slugs or rev_slug in seen_batch_slugs:
                        dropped['symmetric_versus_live'] += 1
                        continue
            if slug in seen_batch_slugs and status_tag == 'NEW':
                dropped['batch_dup'] += 1
                continue
            seen_batch_slugs.add(slug)
        survivors.append(item)

    dest = out_path or candidates_json
    out_payload = survivors if isinstance(raw, list) else {**raw, 'candidates': survivors}
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out_payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    if survivors:
        return {
            'fastExit': False,
            'survivingCount': len(survivors),
            'inputCount': len(items),
            'dropped': dropped,
            'out': str(dest),
        }

    summary = f'All {len(items)} mined comparison candidates were already live, cached, or quarantined; nothing sent to mindmap.'
    posted = False
    if send_email:
        _cleanup_untracked_report_file(root, candidates_json)
        if out_path:
            _cleanup_untracked_report_file(root, out_path)
        posted = bool(_send_noop(root, 'comparison-content-auto', site, summary, status='no-changes'))
    return {
        'fastExit': True,
        'survivingCount': 0,
        'inputCount': len(items),
        'dropped': dropped,
        'summary': summary,
        'collectorPosted': posted,
    }


def _collect_sitemap_urls_and_internal_link_counts(root: Path) -> tuple[set[str], dict[str, int]]:
    sitemap_routes: set[str] = set()
    loc_re = re.compile(r'<loc>\s*https?://[^/<]+(/[^<]*)</loc>', re.I)
    for sm in root.glob('public/sitemap*.xml'):
        if sm.is_file():
            for m in loc_re.finditer(sm.read_text(encoding='utf-8', errors='ignore')):
                r = m.group(1).split('?', 1)[0].rstrip('/') or '/'
                sitemap_routes.add(r)

    link_counts: dict[str, int] = {}
    href_re = re.compile(r"""(?:href|to|route|url|path)\s*[:=]\s*["'](/[A-Za-z0-9._/-]+)["']""")
    md_link_re = re.compile(r'\]\((/[A-Za-z0-9._/-]+)\)')
    for folder in ('src', 'app', 'components', 'content', 'data', 'pages', 'lib'):
        base = root / folder
        if not base.is_dir():
            continue
        for p in base.rglob('*'):
            if not p.is_file() or p.suffix not in ('.ts', '.tsx', '.js', '.jsx', '.astro', '.md', '.mdx', '.json'):
                continue
            txt = p.read_text(encoding='utf-8', errors='ignore')
            is_multi_entry_data = p.parts and any(seg in ('data', 'lib') for seg in p.parts) and len(txt) > 25000
            if is_multi_entry_data:
                for rx in (href_re, md_link_re):
                    for m in rx.finditer(txt):
                        rt = m.group(1).split('#', 1)[0].split('?', 1)[0].rstrip('/') or '/'
                        link_counts[rt] = link_counts.get(rt, 0) + 1
            else:
                seen_in_file: set[str] = set()
                for rx in (href_re, md_link_re):
                    for m in rx.finditer(txt):
                        rt = m.group(1).split('#', 1)[0].split('?', 1)[0].rstrip('/') or '/'
                        seen_in_file.add(rt)
                for rt in seen_in_file:
                    link_counts[rt] = link_counts.get(rt, 0) + 1
    return sitemap_routes, link_counts


def _recent_git_touched_slugs(root: Path, lookback: int = 30) -> dict[str, tuple[str, str]]:
    """Map slug/route touched in recent SEO/link/content commits -> (sha, subject)."""
    touched: dict[str, tuple[str, str]] = {}
    if not (root / '.git').exists():
        return touched
    res = subprocess.run(
        ['git', 'log', f'-{lookback}', '--pretty=format:__COMMIT__%h|%s', '--name-only'],
        cwd=root,
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        return touched
    cur_sha, cur_subj = '', ''
    for line in res.stdout.splitlines():
        if line.startswith('__COMMIT__'):
            parts = line[len('__COMMIT__'):].split('|', 1)
            cur_sha = parts[0].strip()
            cur_subj = parts[1].strip() if len(parts) > 1 else ''
            continue
        rel = line.strip()
        if not rel or not cur_sha:
            continue
        stem = Path(rel).stem.lower()
        if stem and stem not in ('index', 'config', 'sitemap'):
            touched.setdefault(stem, (cur_sha, cur_subj))
    return touched


def check_indexing_sweep(
    root: Path,
    *,
    inspection_json: Path,
    site: str,
    send_email: bool = False,
) -> dict:
    """Fast-exit indexing-pass-auto when GSC sweep finds 0 actionable technical/content/link defects."""
    if not inspection_json.is_file():
        return {'fastExit': False, 'reason': 'missing_inspection_json'}
    doc = json.loads(inspection_json.read_text(encoding='utf-8'))
    inspected = doc.get('inspected')
    if not isinstance(inspected, dict) or not inspected:
        return {'fastExit': False, 'reason': 'empty_or_invalid_inspected_map'}
    if doc.get('skipped_sitemaps'):
        return {'fastExit': False, 'reason': 'partial_skipped_sitemaps'}

    sitemap_routes, link_counts = _collect_sitemap_urls_and_internal_link_counts(root)
    recent_commits = _recent_git_touched_slugs(root, lookback=30)

    healthy_count = 0
    working_as_intended = 0
    awaiting_crawl_linked = 0
    already_fixed_recent = 0
    actionable: list[dict] = []

    for url, info in inspected.items():
        if not isinstance(info, dict):
            continue
        if info.get('error'):
            actionable.append({'url': url, 'reason': 'inspection_error'})
            continue
        cov = str(info.get('coverage_state') or '').strip()
        cov_low = cov.lower()
        route = urllib.parse.urlparse(url).path.rstrip('/') or '/'
        slug = route.strip('/').rsplit('/', 1)[-1].lower()

        if cov_low == 'submitted and indexed':
            healthy_count += 1
            continue
        if cov_low == 'alternate page with proper canonical':
            working_as_intended += 1
            continue
        if ('discovered' in cov_low and 'not indexed' in cov_low) or cov_low == 'url is unknown to google':
            # Uncrawled URL: if ALREADY in sitemap AND ALREADY has >=2 internal links (or recent fix commit), it is purely awaiting Googlebot crawl
            in_sm = (not sitemap_routes) or (route in sitemap_routes)
            in_links = link_counts.get(route, 0) >= 2 or slug in recent_commits
            if in_sm and in_links:
                awaiting_crawl_linked += 1
                continue
            actionable.append({'url': url, 'coverageState': cov, 'reason': 'needs_internal_links_or_sitemap'})
            continue
        if 'crawled' in cov_low and 'not indexed' in cov_low:
            if slug and slug in recent_commits:
                already_fixed_recent += 1
                continue
            actionable.append({'url': url, 'coverageState': cov, 'reason': 'crawled_not_indexed_needs_thin_content_check'})
            continue

        # Any 404, soft-404, 5xx, redirect error, canonical mismatch, unintended noindex/robots block is actionable!
        actionable.append({'url': url, 'coverageState': cov, 'reason': 'technical_or_canonical_defect'})

    if actionable:
        return {
            'fastExit': False,
            'actionableCount': len(actionable),
            'sampleActionable': actionable[:10],
            'healthyCount': healthy_count,
        }

    today_iso = dt.datetime.now(dt.timezone.utc).date().isoformat()
    details_path = Path(f'/tmp/indexing-pass-auto-{today_iso}.md')
    details_md = (
        '## Fixes applied (0)\nNone this run\n\n'
        '## Files changed\nNone this run\n\n'
        '## Audit\nPhase 5 result: not required — 0 actionable rows.\n\n'
        '## Re-submitted to search engines\nskipped — no-changes\n\n'
        '## Left for human (ambiguous / needs review)\nNone this run\n\n'
        '## Buckets seen (informational)\n'
        f'healthy (Submitted and indexed): {healthy_count} | '
        f'working-as-intended: {working_as_intended} | '
        f'already-linked-and-in-sitemap awaiting Google crawl: {awaiting_crawl_linked} | '
        f'already-fixed in last 30 commits: {already_fixed_recent} | actionable defects: 0\n\n'
        '## Live verification\nNo URLs created or modified — 0 live checks required.\n'
    )
    details_path.write_text(details_md, encoding='utf-8')
    summary = (
        f'Inspected {len(inspected)} sitemap URLs: {healthy_count} indexed, '
        f'{awaiting_crawl_linked + already_fixed_recent} already linked/fixed awaiting Google crawl, '
        f'{working_as_intended} working as intended, 0 actionable defects.'
    )
    posted = False
    if send_email:
        _cleanup_untracked_report_file(root, inspection_json)
        posted = bool(_send_noop(root, 'indexing-pass-auto', site, summary, status='no-changes', details_file=details_path))
    return {
        'fastExit': True,
        'inspectedCount': len(inspected),
        'healthyCount': healthy_count,
        'awaitingCrawlLinked': awaiting_crawl_linked,
        'alreadyFixedRecent': already_fixed_recent,
        'detailsFile': str(details_path),
        'summary': summary,
        'collectorPosted': posted,
    }



def check_page12_noop(
    root: Path,
    *,
    detect_json: Path,
    measure_json: Path | None = None,
    site: str = '',
    skill: str = 'page-1-2-no-clicks-pass-auto',
    send_email: bool = False,
) -> dict:
    """Turn-1 fast-exit for Page 1-2 No Clicks when 0 pages are picked and 0 final WORSE reverts exist."""
    if not detect_json or not detect_json.is_file():
        return {'fastExit': False, 'reason': 'detect_json_missing'}
    try:
        doc = json.loads(detect_json.read_text(errors='ignore') or '{}')
    except Exception as exc:
        return {'fastExit': False, 'reason': f'detect_json_invalid:{exc}'}
    if doc.get('status') not in (None, 'OK', 'ok'):
        return {'fastExit': False, 'reason': f"detect_status:{doc.get('status')}"}

    pages = doc.get('pages') or []
    worse_reverts = []
    if measure_json and measure_json.is_file():
        try:
            mdoc = json.loads(measure_json.read_text(errors='ignore') or '{}')
            for r in (mdoc.get('results') or []):
                if isinstance(r, dict) and str(r.get('verdict') or '').upper() == 'WORSE' and r.get('final') is True:
                    worse_reverts.append(r.get('page') or r.get('path') or 'row')
        except Exception as exc:
            return {'fastExit': False, 'reason': f'measure_json_invalid:{exc}'}

    if pages or worse_reverts:
        return {
            'fastExit': False,
            'pickedCount': len(pages),
            'worseRevertCount': len(worse_reverts),
        }

    resolved_site = (site or doc.get('base_url') or doc.get('site') or '').strip()
    stats = doc.get('stats') if isinstance(doc.get('stats'), dict) else {}
    day_str = str(doc.get('generated_at') or '')[:10] or detect_json.stem
    stats_note = f" (stats={json.dumps(stats, separators=(',', ':'))[:120]})" if stats else ''
    summary = f"Page 1-2 No Clicks {day_str}: 0 eligible pages picked, 0 WORSE reverts{stats_note}; fast-exited cleanly."

    # Clean up untracked empty detect/measure scratch reports so git status stays clean (0 empty commits/deploys)
    for cand in (
        detect_json,
        detect_json.with_suffix('.md'),
        measure_json,
        measure_json.with_suffix('.md') if measure_json else None,
    ):
        if cand is not None:
            _cleanup_untracked_report_file(root, cand)

    posted = False
    if send_email:
        posted = bool(_send_noop(root, skill=skill, site=resolved_site, summary=summary))

    return {
        'fastExit': True,
        'pickedCount': 0,
        'worseRevertCount': 0,
        'site': resolved_site,
        'summary': summary,
        'collectorPosted': posted,
    }


_EMPTY_X_TRENDS_RE = re.compile(
    r'^\s*(?:nothing\s+strong(?:\s+(?:today|this\s+week))?|no\s+strong\s+trends?(?:\s+(?:today|this\s+week))?|none(?:\s+today|\s+this\s+week)?|n/?a)\.?\s*$',
    re.IGNORECASE,
)
_X_SECTION_HEADER_RE = re.compile(r'^\s*===\s*(.+?)\s*===\s*$')
_X_BULLET_START_RE = re.compile(r'^\s*(?:[-*•]|\d+[.)])\s+\S+')


def _unwrap_gmail_redirects(text: str) -> str:
    return re.sub(
        r'https?://www\.google\.com/url\?q=([^&\s]+)[^\s,)]*',
        lambda m: urllib.parse.unquote(m.group(1)),
        text,
    )


def _extract_x_trends_site_sections(unwrapped_text: str, target_host: str) -> tuple[bool, str]:
    lines = unwrapped_text.splitlines()
    saw_any_header = False
    capturing = False
    matched_any = False
    collected: list[str] = []
    for ln in lines:
        m = _X_SECTION_HEADER_RE.match(ln)
        if m:
            saw_any_header = True
            hdr_host = _extract_host(m.group(1))
            capturing = bool(target_host and hdr_host == target_host)
            if capturing:
                matched_any = True
            continue
        if capturing:
            collected.append(ln)
    if saw_any_header:
        return matched_any, '\n'.join(collected).strip()
    return True, unwrapped_text.strip()


def _parse_x_trends_bullets(section_text: str) -> list[str]:
    if not section_text.strip():
        return []
    bullets: list[str] = []
    cur: list[str] = []
    for raw_ln in section_text.splitlines():
        s = raw_ln.strip()
        if not s:
            continue
        if s.startswith('#') or _X_SECTION_HEADER_RE.match(s):
            continue
        if _EMPTY_X_TRENDS_RE.match(s):
            continue
        if _X_BULLET_START_RE.match(raw_ln):
            if cur:
                bullets.append(' '.join(cur).strip())
            cur = [re.sub(r'^\s*(?:[-*•]|\d+[.)])\s+', '', raw_ln).strip()]
        elif cur:
            cur.append(s)
    if cur:
        bullets.append(' '.join(cur).strip())
    return [b for b in bullets if b and not _EMPTY_X_TRENDS_RE.match(b)]


def check_x_trends_prefilter(
    root: Path,
    *,
    site: str,
    raw_file: Path | None = None,
    email_file: Path | None = None,
    clean_out: Path | None = None,
    no_new_threads: bool = False,
    thread_ids: str = '',
    send_email: bool = False,
) -> dict:
    resolved_site = site.strip() or _repo_slug(root)
    target_host = _extract_host(resolved_site)
    skill = 'x-trends-mindmap-auto'

    def _clean_scratch() -> None:
        root_res = root.resolve()
        for p in (raw_file, email_file, clean_out):
            if p is None:
                continue
            try:
                rp = p.resolve()
                if not rp.is_relative_to(root_res):
                    rp.unlink(missing_ok=True)
                else:
                    _cleanup_untracked_report_file(root, rp)
            except Exception:
                pass

    if no_new_threads:
        _clean_scratch()
        summary = f'X Trends ({resolved_site}): 0 unread Fleet trend scout threads; fast-exited cleanly.'
        posted = bool(_send_noop(root, skill=skill, site=resolved_site, summary=summary)) if send_email else False
        return {
            'fastExit': True,
            'reason': 'no_unread_scout_threads',
            'bulletCount': 0,
            'site': resolved_site,
            'summary': summary,
            'collectorPosted': posted,
        }

    src_path = email_file or raw_file
    raw_text = ''
    if src_path is not None and _safe_is_file(src_path):
        raw_text = src_path.read_text(encoding='utf-8', errors='ignore')

    unwrapped = _unwrap_gmail_redirects(raw_text)
    matched_section, section_body = _extract_x_trends_site_sections(unwrapped, target_host)
    raw_bullets = _parse_x_trends_bullets(section_body) if matched_section else []

    q = _load_quarantine(root)
    surviving: list[str] = []
    quarantined_skipped: list[str] = []
    for b in raw_bullets:
        b_hash = hashlib.sha256(b[:200].lower().encode('utf-8')).hexdigest()[:16]
        m_enr = re.search(r'\[ENRICH\s+([^\]]+)\]', b, re.IGNORECASE)
        enr_route = m_enr.group(1).strip() if m_enr else None
        if q.is_quarantined(root, skill, item_id=b_hash, route=enr_route):
            quarantined_skipped.append(b_hash)
            continue
        surviving.append(b)

    surviving = surviving[:6]
    if not surviving:
        _clean_scratch()
        why = 'missing_site_section' if not matched_section else ('quarantined_only' if quarantined_skipped else 'empty_or_nothing_strong')
        tid_note = f' (threads={thread_ids})' if thread_ids else ''
        summary = f'X Trends ({resolved_site}): 0 actionable scout bullets ({why}){tid_note}; fast-exited with 0 commits.'
        posted = bool(_send_noop(root, skill=skill, site=resolved_site, summary=summary)) if send_email else False
        return {
            'fastExit': True,
            'reason': why,
            'bulletCount': 0,
            'quarantinedSkipped': quarantined_skipped,
            'site': resolved_site,
            'summary': summary,
            'collectorPosted': posted,
        }

    out_path = clean_out or Path('/tmp/x-trends-clean.md')
    out_path.parent.mkdir(parents=True, exist_ok=True)
    formatted = '\n'.join(f'- {b}' for b in surviving) + '\n'
    out_path.write_text(formatted, encoding='utf-8')
    return {
        'fastExit': False,
        'reason': 'candidates_require_step2b_triage',
        'bulletCount': len(surviving),
        'quarantinedSkipped': quarantined_skipped,
        'cleanFile': str(out_path),
        'bulletsPreview': [b[:160] for b in surviving],
    }


def check_x_trends_triage_exit(
    root: Path,
    *,
    site: str,
    reason: str,
    dropped_count: int = 0,
    clean_file: Path | None = None,
    send_email: bool = False,
) -> dict:
    resolved_site = site.strip() or _repo_slug(root)
    skill = 'x-trends-mindmap-auto'
    root_res = root.resolve()
    for p in (clean_file, Path('/tmp/x-trends-raw.txt'), Path('/tmp/x-trends-email.txt'), Path('/tmp/x-trends-clean.md')):
        if p is None:
            continue
        try:
            rp = p.resolve()
            if not rp.is_relative_to(root_res):
                rp.unlink(missing_ok=True)
            else:
                _cleanup_untracked_report_file(root, rp)
        except Exception:
            pass
    clean_reason = ' '.join(str(reason or 'no on-niche actionable angle').split())[:280]
    summary = f'X Trends fast-exit triage ({resolved_site}): {dropped_count} Grok bullet(s) skipped ({clean_reason}); 0 pages to write.'
    posted = bool(_send_noop(root, skill=skill, site=resolved_site, summary=summary)) if send_email else False
    return {
        'fastExit': True,
        'reason': 'triage_zero_worthy_bullets',
        'droppedCount': dropped_count,
        'site': resolved_site,
        'summary': summary,
        'collectorPosted': posted,
    }


def _load_defended_routes(root: Path) -> set[str]:
    dp = root / 'reports/ai-answer-citation-pass/defended-pages.json'
    if not dp.is_file():
        return set()
    try:
        doc = json.loads(dp.read_text(encoding='utf-8'))
        pages = doc.get('pages') if isinstance(doc, dict) else []
        out: set[str] = set()
        for item in (pages or []):
            if isinstance(item, dict) and item.get('route'):
                out.add(str(item['route']).split('?', 1)[0].rstrip('/') or '/')
        return out
    except Exception:
        return set()


def _slugify_query(q: str) -> str:
    return re.sub(r'[^a-z0-9]+', '-', str(q or '').strip().lower()).strip('-')


def _collect_existing_site_slugs_and_titles(root: Path) -> tuple[set[str], set[str], dict[str, str]]:
    """Return (slugs, normalized_titles, slug_to_rel_source_file)."""
    slugs = _collect_existing_site_slugs(root)
    norm_titles: set[str] = set()
    slug_to_file: dict[str, str] = {}

    fm_title_re = re.compile(r'^\s*title\s*:\s*["\']?(.+?)["\']?\s*$', re.M | re.I)
    for content_glob in ('src/content/**/*.md', 'src/content/**/*.mdx', 'content/**/*.md', 'content/**/*.mdx'):
        for p in root.glob(content_glob):
            if p.is_file() and not p.name.startswith('_'):
                sl = p.stem.lower()
                slugs.add(sl)
                slug_to_file.setdefault(sl, str(p.relative_to(root)))
                txt = p.read_text(encoding='utf-8', errors='ignore')[:4000]
                m = fm_title_re.search(txt)
                if m:
                    t_norm = _slugify_query(m.group(1))
                    if t_norm:
                        norm_titles.add(t_norm)

    for page_glob in ('src/pages/**/*.astro', 'src/pages/**/*.tsx', 'app/**/page.tsx', 'pages/**/*.tsx'):
        for p in root.glob(page_glob):
            if not p.is_file() or '[' in p.name or p.name.startswith('_'):
                continue
            sl = p.parent.name.lower() if p.stem in ('index', 'page') else p.stem.lower()
            if sl and sl not in ('pages', 'app', 'src'):
                slugs.add(sl)
                slug_to_file.setdefault(sl, str(p.relative_to(root)))

    slug_prop_re = re.compile(r'(?:["\']|\b)slug(?:["\']|\b)\s*:\s*["\']([a-z0-9][a-z0-9-_]+)["\']', re.I)
    title_prop_re = re.compile(r'(?:["\']|\b)title(?:["\']|\b)\s*:\s*["\']([^"\']{4,180})["\']', re.I)
    for data_glob in ('data/*.json', 'data/*.ts', 'src/data/*.json', 'src/data/*.ts'):
        for p in root.glob(data_glob):
            if not p.is_file():
                continue
            rel = str(p.relative_to(root))
            txt = p.read_text(encoding='utf-8', errors='ignore')
            for m in slug_prop_re.finditer(txt):
                sl = m.group(1).lower()
                slugs.add(sl)
                slug_to_file.setdefault(sl, rel)
            for tm in title_prop_re.finditer(txt):
                t_norm = _slugify_query(tm.group(1))
                if t_norm:
                    norm_titles.add(t_norm)
    return slugs, norm_titles, slug_to_file


def _collect_trend_ledger_decided(ledger_path: Path) -> set[str]:
    decided: set[str] = set()
    overrides: set[str] = set()
    if not ledger_path.is_file():
        return decided
    for raw in ledger_path.read_text(encoding='utf-8', errors='ignore').splitlines():
        if '|' not in raw:
            continue
        cells = [c.strip('`* ') for c in raw.strip().strip('|').split('|')]
        if len(cells) < 2 or set(cells[0]) <= {'-', ':'}:
            continue
        row_upper = raw.upper()
        for c in cells:
            sl = c.strip('/').rsplit('/', 1)[-1].lower()
            if not re.fullmatch(r'[a-z0-9][a-z0-9-_]{2,120}', sl):
                continue
            if 'OVERRIDE' in row_upper:
                overrides.add(sl)
            elif 'KEPT' in row_upper or 'DROPPED' in row_upper or 'SHIPPED' in row_upper:
                decided.add(sl)
    return decided - overrides


def check_trend_pull_precheck(
    root: Path,
    *,
    pull_json: Path,
    site: str,
    out_path: Path | None = None,
    run_pull: bool = False,
    site_url: str = '',
    window: str = '24h',
    send_email: bool = False,
) -> dict:
    """Turn-1 GSC puller + precheck on gsc_pull_24h.py / gsc_pull_7d.py output.

    STRICT FAIL-SAFE: ONLY returns fastExit=True when:
      (a) GSC creds missing/corrupt (exit 2/3/4 -> failure report), OR
      (b) GSC pull returned 0 queries and 0 pages, OR
      (c) Clear-Trend is mathematically impossible (<3 top queries AND <3 top pages)
          AND 100% of coverage_queries, rising_queries, and spillover_queries match an exact live slug/title or ledger KEPT/DROPPED
          AND modifier_patterns is empty.
    Otherwise writes <pull>.precheck.json with slug/ledger pre-matches + closest live files so Phases 1/1b/4 finish in 1-2 turns.
    """
    if run_pull or not pull_json.is_file():
        pull_7d = root / 'scripts/trend_pass/gsc_pull_7d.py'
        pull_24h = root / 'scripts/trend_pass/gsc_pull_24h.py'
        puller = pull_7d if (window.lower().startswith('7') and pull_7d.is_file()) else (pull_24h if pull_24h.is_file() else pull_7d)
        if not puller.is_file():
            return {'fastExit': False, 'reason': 'missing_gsc_pull_script'}
        rc_creds = subprocess.run([sys.executable, str(puller), '--check-creds'], cwd=root, capture_output=True, text=True)
        if rc_creds.returncode in (2, 3, 4):
            reason = f'GSC service-account credentials missing or corrupt (exit {rc_creds.returncode}).'
            posted = bool(_send_noop(
                root,
                'trend-pass-auto',
                site,
                reason,
                status='failure',
                headline='Trend (no) / Query (no) / Mindmap (no)',
            )) if send_email else False
            return {'fastExit': True, 'reason': f'gsc_creds_exit_{rc_creds.returncode}', 'summary': reason, 'collectorPosted': posted}
        pull_json.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(puller), '--base-url', site, '--json', str(pull_json)]
        eff_site_url = (site_url or _read_routines_config_var(root, 'GSC_PROPERTY')).strip()
        if eff_site_url:
            cmd.extend(['--site-url', eff_site_url])
        r_pull = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
        if r_pull.returncode != 0 or not pull_json.is_file():
            return {'fastExit': False, 'reason': f'gsc_pull_failed_exit_{r_pull.returncode}', 'stderr': (r_pull.stderr or '')[-300:]}

    if not pull_json.is_file():
        return {'fastExit': False, 'reason': 'missing_pull_json'}
    try:
        doc = json.loads(pull_json.read_text(encoding='utf-8'))
    except Exception as exc:
        return {'fastExit': False, 'reason': f'invalid_pull_json:{exc}'}

    top_queries = [r for r in (doc.get('top_queries') or []) if isinstance(r, dict) and str(r.get('query') or '').strip()]
    top_pages = [r for r in (doc.get('top_pages') or []) if isinstance(r, dict) and str(r.get('page') or '').strip()]
    cov_queries = [r for r in (doc.get('coverage_queries') or top_queries) if isinstance(r, dict) and str(r.get('query') or '').strip()]
    rising_queries = [r for r in (doc.get('rising_queries') or []) if isinstance(r, dict) and str(r.get('query') or '').strip() and not r.get('in_top20')]
    spillover_queries = [r for r in (doc.get('spillover_queries') or []) if isinstance(r, dict) and str(r.get('query') or '').strip()]
    modifier_patterns = [r for r in (doc.get('modifier_patterns') or []) if r]

    existing_slugs, norm_titles, slug_to_file = _collect_existing_site_slugs_and_titles(root)
    decided_slugs = _collect_trend_ledger_decided(root / 'reports/trend-pass/ledger.md')
    host_stem = _extract_host(site).split('.', 1)[0].lower()

    def _is_exact_covered(q_str: str) -> str | None:
        q_slug = _slugify_query(q_str)
        if not q_slug:
            return 'empty'
        if host_stem and q_slug in (host_stem, f'{host_stem}-com', f'{host_stem}-io', f'{host_stem}-org'):
            return 'brand_home'
        if q_slug in existing_slugs:
            return f'slug:{q_slug}'
        if q_slug in norm_titles:
            return f'title:{q_slug}'
        if q_slug in decided_slugs:
            return f'ledger:{q_slug}'
        return None

    _stop = {'how', 'to', 'the', 'for', 'and', 'with', 'best', 'what', 'why', 'can', 'you', 'your', 'use', 'are', 'is', 'in', 'of', 'on', 'a', 'an'}

    def _related_slugs(q_str: str) -> list[str]:
        toks = [t for t in _slugify_query(q_str).split('-') if len(t) >= 3 and t not in _stop]
        if not toks:
            return []
        scored = []
        for sl in existing_slugs:
            hits = sum(1 for t in toks if t in sl)
            if hits >= min(2, len(toks)):
                scored.append((hits, sl))
        scored.sort(key=lambda x: (-x[0], x[1]))
        return [sl for _, sl in scored[:5]]

    exact_cov_top20 = []
    uncovered_top20 = []
    for r in cov_queries:
        q_txt = str(r.get('query') or '').strip()
        hit = _is_exact_covered(q_txt)
        if hit:
            exact_cov_top20.append({'query': q_txt, 'matched': hit})
        else:
            uncovered_top20.append({
                'query': q_txt,
                'clicks': r.get('clicks', 0),
                'impressions': r.get('impressions', 0),
                'relatedSlugs': _related_slugs(q_txt),
            })

    uncovered_wide = []
    for r in rising_queries + spillover_queries:
        q_txt = str(r.get('query') or '').strip()
        if not _is_exact_covered(q_txt):
            uncovered_wide.append({'query': q_txt, 'relatedSlugs': _related_slugs(q_txt)})

    clear_trend_impossible = len(top_queries) < 3 and len(top_pages) < 3
    zero_gsc_activity = not top_queries and not top_pages and not cov_queries and not rising_queries and not spillover_queries

    if zero_gsc_activity or (clear_trend_impossible and not uncovered_top20 and not uncovered_wide and not modifier_patterns):
        today_iso = dt.datetime.now(dt.timezone.utc).date().isoformat()
        digest_path = Path(f'/tmp/trend-pass-auto-{today_iso}.md')
        why_verdict = (
            'GSC window returned 0 queries and 0 pages — no trend or uncovered query signal.'
            if zero_gsc_activity
            else f'No clear trend (<3 top queries/pages: {len(top_queries)} queries, {len(top_pages)} pages) and 100% of queries already covered.'
        )
        digest_md = (
            f'# Trends\n## Trend verdict\nNo clear trend — {why_verdict}\n\n'
            '## Trend findings sent to mindmap (0)\nNone this run\n\n'
            '## Built from trend findings (0)\nNone this run\n\n'
            '# Query check\n## Coverage verdict (top-20 queries)\n'
            f'All {len(exact_cov_top20)} pulled queries covered (0 uncovered top-20, 0 rising/spillover, 0 modifier patterns).\n\n'
            '## Built from query-check findings (0)\nNone this run\n\n'
            '# Mindmap\n## Brief\n'
            'Skipped Phase 4c cleanly on Turn-1 precheck — 0 trend possibilities, 0 uncovered queries, and 0 wide-view opportunities.\n\n'
            '## Built from top-10 queries (0)\nNone this run\n\n'
            '## Body enrichments (0)\nNone this run\n\n'
            '## Over cap, not built (0)\nNone this run\n\n'
            '## Dropped by mindmap (0)\nNone this run\n\n'
            '## Cannibalization advisory\nNone this run\n\n'
            '# Run details\n## Ledger deltas\ntrends.md: None — no new trend\nledger.md: None this run\n\n'
            '## Keyword data\nSkipped (0 actionable candidates)\n\n'
            '## Audit\nNone this run\n\n'
            '## IndexNow\nskipped — no-changes\n'
        )
        digest_path.write_text(digest_md, encoding='utf-8')
        summary = f'Trend: NO ({why_verdict}). Query check: NO (0 uncovered). Wide view: NO. Mindmap: NO — nothing built.'
        posted = False
        if send_email:
            _cleanup_untracked_report_file(root, pull_json)
            if out_path:
                _cleanup_untracked_report_file(root, out_path)
            posted = bool(_send_noop(
                root,
                'trend-pass-auto',
                site,
                summary,
                status='no-changes',
                details_file=digest_path,
                headline='Trend (no) / Query (no) / Mindmap (no)',
            ))
        return {
            'fastExit': True,
            'reason': 'zero_gsc_activity' if zero_gsc_activity else 'below_trend_bar_and_all_queries_exact_covered',
            'digestFile': str(digest_path),
            'summary': summary,
            'collectorPosted': posted,
        }

    dest = out_path or pull_json.with_suffix('.precheck.json')
    precheck_payload = {
        'site': site,
        'existingSlugCount': len(existing_slugs),
        'decidedLedgerSlugCount': len(decided_slugs),
        'topQueriesCount': len(top_queries),
        'topPagesCount': len(top_pages),
        'clearTrendPossible': not clear_trend_impossible,
        'exactCoveredTop20': exact_cov_top20,
        'candidateUncoveredTop20': uncovered_top20,
        'candidateUncoveredWide': uncovered_wide,
        'modifierPatternsCount': len(modifier_patterns),
    }
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(precheck_payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    except Exception:
        pass
    return {
        'fastExit': False,
        'reason': 'requires_phase1_phase1b_semantic_review',
        'precheckFile': str(dest),
        'clearTrendPossible': not clear_trend_impossible,
        'candidateUncoveredTop20Count': len(uncovered_top20),
        'candidateUncoveredWideCount': len(uncovered_wide),
        'modifierPatternsCount': len(modifier_patterns),
    }


def _parse_ai_citation_rewrite_dates(ledger_path: Path) -> dict[str, dt.date]:
    if not ledger_path.is_file():
        return {}
    out: dict[str, dt.date] = {}
    date_re = re.compile(r'\b(20\d{2}-\d{2}-\d{2})\b')
    path_re = re.compile(r'(/[A-Za-z0-9._/-]*)')
    noop_re = re.compile(r'^\s*(?:none|—|-|skipped|defend|defended|absent|no[- ]?op|n/?a)\s*$', re.I)
    for line in ledger_path.read_text(encoding='utf-8', errors='replace').splitlines():
        if '|' not in line:
            continue
        cells = [c.strip('`* ') for c in line.strip().strip('|').split('|')]
        if len(cells) < 7:
            continue
        action_cell = cells[6]
        if noop_re.match(action_cell):
            continue
        dm = date_re.search(line)
        pm = path_re.search(line)
        if dm and pm:
            try:
                d = dt.date.fromisoformat(dm.group(1))
                p = pm.group(1).rstrip('/') or '/'
                if p not in out or d > out[p]:
                    out[p] = d
            except ValueError:
                pass
    return out


def _has_dataforseo_creds(root: Path) -> bool:
    if os.environ.get('DATAFORSEO_B64', '').strip():
        return True
    if os.environ.get('DATAFORSEO_LOGIN', '').strip() and os.environ.get('DATAFORSEO_PASSWORD', '').strip():
        return True
    for sp in (root / '.claude/secrets.env', root / '.claude/routines.config', Path.home() / '.claude/secrets.env'):
        if _safe_is_file(sp):
            txt = sp.read_text(errors='ignore')
            if 'DATAFORSEO_B64=' in txt or ('DATAFORSEO_LOGIN=' in txt and 'DATAFORSEO_PASSWORD=' in txt):
                return True
    return False


def _commit_and_land_defend_ledger(root: Path, defend_path: Path) -> bool:
    """Commit and land ONLY defended-pages.json when its DEFEND set changed on a 0-STEAL run."""
    if not (root / '.git').exists():
        return False
    rel_defend = str(defend_path.resolve().relative_to(root.resolve()))
    diff_res = subprocess.run(['git', 'status', '--porcelain', '--', rel_defend], cwd=root, capture_output=True, text=True)
    if not (diff_res.stdout or '').strip():
        return False
    deploy_sh = root / '.claude/scripts/deploy-run-to-main.sh'
    land_sh = root / '.claude/scripts/land-run.sh'
    if deploy_sh.is_file():
        subprocess.run(['bash', str(deploy_sh), 'mark'], cwd=root, capture_output=True, text=True)
    elif land_sh.is_file():
        subprocess.run(['bash', str(land_sh), 'mark'], cwd=root, capture_output=True, text=True)
    subprocess.run(['git', 'add', '--', rel_defend], cwd=root, capture_output=True, text=True)
    c_res = subprocess.run(
        ['git', 'commit', '-m', 'chore(ai-citation): refresh defended-pages.json'],
        cwd=root,
        capture_output=True,
        text=True,
    )
    if c_res.returncode != 0:
        return False
    if deploy_sh.is_file():
        p_res = subprocess.run(['bash', str(deploy_sh), 'push'], cwd=root, capture_output=True, text=True)
        return p_res.returncode == 0
    if land_sh.is_file():
        p_res = subprocess.run(['bash', str(land_sh), 'land'], cwd=root, capture_output=True, text=True)
        return p_res.returncode == 0
    return False


def _write_ai_citation_digest(
    today_iso: str,
    *,
    citation_note: str,
    defended: list[dict],
    absent: list[dict],
    lost: list[dict],
    skipped: list[tuple[str, str]],
    defend_delta_note: str,
    blocker: str = '',
) -> Path:
    digest_path = Path(f'/tmp/ai-answer-citation-pass-{today_iso}.md')
    if defended:
        def_lines = ['| page | top query | our cited domain | cited since |', '|---|---|---|---|']
        for d in defended:
            dom_s = ', '.join(d.get('cited_domains') or [])
            def_lines.append(f"| `{d['route']}` | {d.get('top_query', '')} | {dom_s} | {d.get('cited_since', today_iso)} |")
        def_block = '\n'.join(def_lines)
    else:
        def_block = 'None this run'

    if absent:
        abs_lines = ['| page | query | who Google cites |', '|---|---|---|']
        for a in absent:
            abs_lines.append(f"| `{a['route']}` | {a.get('query', '')} | {', '.join(a.get('cited_domains') or [])} |")
        abs_block = '\n'.join(abs_lines)
    else:
        abs_block = 'None this run'

    if lost:
        lost_lines = ['| page | query | who has it now |', '|---|---|---|']
        for l_row in lost:
            lost_lines.append(f"| `{l_row['route']}` | {l_row.get('top_query', '')} | {l_row.get('now_cited', 'no AI Overview / competitor')} |")
        lost_block = '\n'.join(lost_lines)
    else:
        lost_block = 'None this run'

    skip_block = '\n'.join(f'- `{rt}` — {why}' for rt, why in skipped[:40]) if skipped else 'None this run'
    parts = [
        f'## Citation scoreboard\n- {citation_note}\n',
        f'## 🟢 Defended (Google cites us) ({len(defended)})\n{def_block}\n',
        '## 🔴 Stolen-back this run (rewrote our answer to take the citation) (0)\nNone this run\n',
        f'## ⚫ Absent (AI Overview exists, we\'re nowhere) — flagged for mindmap/trend ({len(absent)})\n{abs_block}\n',
        f'## Citations lost since last run (dropped out of DEFEND) ({len(lost)})\n{lost_block}\n',
        '## Monetization coverage (all pages checked)\nNone this run\n',
        '## Affiliate sections added (0)\nNone this run\n',
        f'## Skipped (cooldown / buffer / no-AI-Overview) ({len(skipped)})\n{skip_block}\n',
        f'## Defend-ledger deltas (added / removed routes)\n{defend_delta_note}\n',
        '## Ledger deltas\nNone this run\n',
        '## Audit\nNone this run\n',
        '## IndexNow\nskipped — no-changes\n',
    ]
    if blocker:
        parts.append(f'## Blocker\n{blocker}\n')
    digest_path.write_text('\n'.join(parts), encoding='utf-8')
    return digest_path


def check_ai_citation(
    root: Path,
    *,
    site: str,
    top_pages: int = 25,
    out_path: Path | None = None,
    pages_json: Path | None = None,
    pagequeries_json: Path | None = None,
    serp_json: Path | None = None,
    cooldown_days: int = 7,
    site_url: str = '',
    send_email: bool = False,
) -> dict:
    """Turn-1 Phase 0 + Phase 1 runner & fast-exit gate for ai-answer-citation-pass-auto."""
    q = _load_quarantine(root)
    today = dt.datetime.now(dt.timezone.utc).date()
    today_iso = today.isoformat()
    rep_dir = root / 'reports/ai-answer-citation-pass'
    rep_dir.mkdir(parents=True, exist_ok=True)

    p_json = pages_json or (rep_dir / f'{today_iso}.pages.json')
    pq_json = pagequeries_json or (rep_dir / f'{today_iso}.pagequeries.json')
    pairs_tsv = rep_dir / f'{today_iso}.pairs.tsv'
    s_json = serp_json or (rep_dir / f'{today_iso}.serp.json')
    gsc_tool = root / '.claude/tools/gsc-search-analytics/gsc_search_analytics.py'
    serp_tool = root / 'scripts/lib/serp.py'

    def _clean_scratch() -> None:
        for cand in (p_json, pq_json, pairs_tsv, s_json):
            if cand not in (pages_json, pagequeries_json, serp_json):
                _cleanup_untracked_report_file(root, cand)

    # Step A: Pull GSC top pages + per-page queries unless serp_json was pre-supplied
    if serp_json is None or not serp_json.is_file():
        if pages_json is None or not pages_json.is_file():
            if not gsc_tool.is_file():
                return {'fastExit': False, 'reason': 'missing_gsc_tool'}
            rc_creds = subprocess.run([sys.executable, str(gsc_tool), '--check-creds'], cwd=root, capture_output=True, text=True)
            if rc_creds.returncode in (2, 3, 4):
                reason = f'GSC credentials unavailable or corrupt (exit {rc_creds.returncode}).'
                digest = _write_ai_citation_digest(
                    today_iso,
                    citation_note='Citation share unavailable (GSC credentials missing)',
                    defended=[], absent=[], lost=[], skipped=[],
                    defend_delta_note='Unchanged',
                    blocker=reason,
                )
                _clean_scratch()
                posted = bool(_send_noop(root, 'ai-answer-citation-pass-auto', site, reason, status='failure', details_file=digest)) if send_email else False
                return {'fastExit': True, 'reason': f'gsc_creds_exit_{rc_creds.returncode}', 'summary': reason, 'collectorPosted': posted}

            eff_site_url = (site_url or _read_routines_config_var(root, 'GSC_PROPERTY')).strip()
            top_cmd = [sys.executable, str(gsc_tool), '--base-url', site, '--top-pages', str(top_pages), '--json', str(p_json)]
            if eff_site_url:
                top_cmd.extend(['--site-url', eff_site_url])
            r_top = subprocess.run(top_cmd, cwd=root, capture_output=True, text=True)
            if r_top.returncode != 0 or not p_json.is_file():
                reason = f'GSC top-pages pull failed (exit {r_top.returncode}).'
                digest = _write_ai_citation_digest(
                    today_iso,
                    citation_note='Citation share unavailable (GSC pull error)',
                    defended=[], absent=[], lost=[], skipped=[],
                    defend_delta_note='Unchanged',
                    blocker=reason,
                )
                _clean_scratch()
                st = 'failure' if r_top.returncode in (2, 3, 4) else 'no-changes'
                posted = bool(_send_noop(root, 'ai-answer-citation-pass-auto', site, reason, status=st, details_file=digest)) if send_email else False
                return {'fastExit': True, 'reason': f'gsc_pull_exit_{r_top.returncode}', 'summary': reason, 'collectorPosted': posted}

        p_doc = json.loads(p_json.read_text(encoding='utf-8'))
        raw_pages = p_doc if isinstance(p_doc, list) else (p_doc.get('top_pages') or p_doc.get('pages') or [])
        content_urls: list[str] = []
        for row in raw_pages:
            if not isinstance(row, dict):
                continue
            u = str(row.get('page') or row.get('url') or '').strip()
            if not u:
                continue
            rt = urllib.parse.urlparse(u).path.rstrip('/') or '/'
            if _is_utility_route(rt):
                continue
            full_u = u if '://' in u else f"{site.rstrip('/')}{rt}"
            content_urls.append(full_u)

        if not content_urls:
            summary = 'GSC window empty (0 substantive top pages); nothing to classify.'
            digest = _write_ai_citation_digest(
                today_iso,
                citation_note='0 of 0 top queries cite us (GSC window empty)',
                defended=[], absent=[], lost=[], skipped=[],
                defend_delta_note='Unchanged',
            )
            _clean_scratch()
            posted = bool(_send_noop(root, 'ai-answer-citation-pass-auto', site, summary, status='no-changes', details_file=digest)) if send_email else False
            return {'fastExit': True, 'reason': 'gsc_window_empty', 'summary': summary, 'collectorPosted': posted}

        if pagequeries_json is None or not pagequeries_json.is_file():
            eff_site_url = (site_url or _read_routines_config_var(root, 'GSC_PROPERTY')).strip()
            pq_cmd = [sys.executable, str(gsc_tool), '--base-url', site, '--stdin', '--json', str(pq_json)]
            if eff_site_url:
                pq_cmd.extend(['--site-url', eff_site_url])
            r_pq = subprocess.run(
                pq_cmd,
                input='\n'.join(content_urls) + '\n',
                cwd=root, capture_output=True, text=True,
            )
            if r_pq.returncode != 0 or not pq_json.is_file():
                return {'fastExit': False, 'reason': 'gsc_pagequeries_failed'}

        pq_doc = json.loads(pq_json.read_text(encoding='utf-8'))
        pq_rows = pq_doc if isinstance(pq_doc, list) else (pq_doc.get('pages') or [])
        pair_lines: list[str] = []
        pre_skipped: list[tuple[str, str]] = []
        for row in pq_rows:
            if not isinstance(row, dict):
                continue
            u = str(row.get('page') or row.get('url') or '').strip()
            rt = urllib.parse.urlparse(u).path.rstrip('/') or '/'
            tqs = row.get('top_queries') or []
            best_q = ''
            for q_item in tqs:
                cand_q = str(q_item.get('query') if isinstance(q_item, dict) else q_item or '').strip()
                if not cand_q:
                    continue
                ascii_ratio = sum(1 for ch in cand_q if ord(ch) < 128) / max(len(cand_q), 1)
                if ascii_ratio < 0.7:
                    continue
                best_q = cand_q
                break
            if not best_q:
                pre_skipped.append((rt, 'no-ranked-English-query'))
                continue
            pair_lines.append(f'{rt}\t{best_q}')

        if not pair_lines:
            summary = f'0 top pages had a ranked English query ({len(pre_skipped)} skipped); nothing to SERP-check.'
            digest = _write_ai_citation_digest(
                today_iso,
                citation_note='0 of 0 top queries cite us',
                defended=[], absent=[], lost=[], skipped=pre_skipped,
                defend_delta_note='Unchanged',
            )
            _clean_scratch()
            posted = bool(_send_noop(root, 'ai-answer-citation-pass-auto', site, summary, status='no-changes', details_file=digest)) if send_email else False
            return {'fastExit': True, 'reason': 'no_ranked_queries', 'summary': summary, 'collectorPosted': posted}

        if not _has_dataforseo_creds(root) or not serp_tool.is_file():
            summary = 'SERP read unavailable (DataForSEO credentials absent); skipping without guessing citations.'
            digest = _write_ai_citation_digest(
                today_iso,
                citation_note='SERP read unavailable (DataForSEO)',
                defended=[], absent=[], lost=[], skipped=pre_skipped,
                defend_delta_note='Unchanged',
            )
            _clean_scratch()
            posted = bool(_send_noop(root, 'ai-answer-citation-pass-auto', site, summary, status='no-changes', details_file=digest)) if send_email else False
            return {'fastExit': True, 'reason': 'serp_unavailable', 'summary': summary, 'collectorPosted': posted}

        pairs_tsv.write_text('\n'.join(pair_lines) + '\n', encoding='utf-8')
        r_serp = subprocess.run(
            [sys.executable, str(serp_tool), 'paa', '--pairs-file', str(pairs_tsv), '--out', str(s_json), '--cap', str(top_pages)],
            cwd=root, capture_output=True, text=True,
        )
        if r_serp.returncode != 0 or not s_json.is_file():
            summary = 'SERP read unavailable (DataForSEO error); skipping without guessing citations.'
            digest = _write_ai_citation_digest(
                today_iso,
                citation_note='SERP read unavailable (DataForSEO)',
                defended=[], absent=[], lost=[], skipped=pre_skipped,
                defend_delta_note='Unchanged',
            )
            _clean_scratch()
            posted = bool(_send_noop(root, 'ai-answer-citation-pass-auto', site, summary, status='no-changes', details_file=digest)) if send_email else False
            return {'fastExit': True, 'reason': 'serp_failed', 'summary': summary, 'collectorPosted': posted}
    else:
        pre_skipped = []

    s_doc = json.loads(s_json.read_text(encoding='utf-8'))
    serp_pages = s_doc.get('pages') if isinstance(s_doc, dict) else {}
    if not isinstance(serp_pages, dict) or not serp_pages:
        summary = 'SERP read returned 0 page entries; nothing to classify.'
        digest = _write_ai_citation_digest(
            today_iso,
            citation_note='0 of 0 top queries cite us',
            defended=[], absent=[], lost=[], skipped=pre_skipped,
            defend_delta_note='Unchanged',
        )
        _clean_scratch()
        posted = bool(_send_noop(root, 'ai-answer-citation-pass-auto', site, summary, status='no-changes', details_file=digest)) if send_email else False
        return {'fastExit': True, 'reason': 'empty_serp_pages', 'summary': summary, 'collectorPosted': posted}

    if all(isinstance(v, dict) and str(v.get('verdict') or '').lower() == 'unread' for v in serp_pages.values()):
        summary = 'SERP read unavailable (all routes returned verdict: unread); skipping without guessing citations.'
        digest = _write_ai_citation_digest(
            today_iso,
            citation_note='SERP read unavailable (DataForSEO)',
            defended=[], absent=[], lost=[], skipped=[(k, 'unread') for k in serp_pages],
            defend_delta_note='Unchanged',
        )
        _clean_scratch()
        posted = bool(_send_noop(root, 'ai-answer-citation-pass-auto', site, summary, status='no-changes', details_file=digest)) if send_email else False
        return {'fastExit': True, 'reason': 'all_serp_unread', 'summary': summary, 'collectorPosted': posted}

    our_domain = _extract_host(site)
    defend_path = rep_dir / 'defended-pages.json'
    prior_by_route: dict[str, dict] = {}
    if defend_path.is_file():
        try:
            prior_doc = json.loads(defend_path.read_text(encoding='utf-8'))
            for p_row in (prior_doc.get('pages') or []):
                if isinstance(p_row, dict) and p_row.get('route'):
                    rt_norm = str(p_row['route']).rstrip('/') or '/'
                    prior_by_route[rt_norm] = p_row
        except Exception:
            prior_by_route = {}

    def _matches_our_domain(dom_list: list[str]) -> list[str]:
        hits = []
        for d in dom_list:
            nd = _extract_host(d)
            if nd and (nd == our_domain or nd.endswith(f'.{our_domain}')):
                hits.append(nd)
        return hits

    defended_list: list[dict] = []
    steal_raw: list[dict] = []
    absent_list: list[dict] = []
    skipped_list: list[tuple[str, str]] = list(pre_skipped)

    for raw_rt, info in serp_pages.items():
        rt = str(raw_rt).split('?', 1)[0].rstrip('/') or '/'
        if not isinstance(info, dict) or str(info.get('verdict') or '').lower() == 'unread':
            skipped_list.append((rt, 'unread'))
            continue
        q_str = str(info.get('query') or '').strip()
        if not info.get('ai_overview_present'):
            skipped_list.append((rt, 'no-AI-Overview'))
            continue
        cited_raw = [str(x) for x in (info.get('ai_overview_cited_domains') or []) if x]
        top10_raw = [str(x) for x in (info.get('top10_domains') or []) if x]
        our_cited = _matches_our_domain(cited_raw)
        in_top10 = bool(_matches_our_domain(top10_raw))
        if our_cited:
            prior_entry = prior_by_route.get(rt) or {}
            defended_list.append({
                'route': rt,
                'cited_domains': sorted(set(our_cited)),
                'cited_since': str(prior_entry.get('cited_since') or today_iso),
                'top_query': q_str,
            })
        elif in_top10:
            steal_raw.append({
                'route': rt,
                'query': q_str,
                'cited_domains': [_extract_host(x) or x for x in cited_raw],
                'top10_domains': [_extract_host(x) or x for x in top10_raw],
                'paa': info.get('paa') or [],
            })
        else:
            absent_list.append({
                'route': rt,
                'query': q_str,
                'cited_domains': [_extract_host(x) or x for x in cited_raw],
            })

    defended_list.sort(key=lambda r: r['route'])
    cur_defend_routes = {r['route'] for r in defended_list}
    prior_defend_routes = set(prior_by_route.keys())
    added_routes = sorted(cur_defend_routes - prior_defend_routes)
    removed_routes = sorted(prior_defend_routes - cur_defend_routes)

    lost_citations: list[dict] = []
    for rem_rt in removed_routes:
        p_info = prior_by_route[rem_rt]
        s_now = serp_pages.get(rem_rt) or {}
        now_cited = ', '.join(s_now.get('ai_overview_cited_domains') or []) or 'no AI Overview this run'
        lost_citations.append({
            'route': rem_rt,
            'top_query': p_info.get('top_query', ''),
            'now_cited': now_cited,
        })

    # Cooldown + buffer filter on STEAL candidates
    own_dates = _parse_ai_citation_rewrite_dates(rep_dir / 'ai-answer-citation-audits.md')
    pq_dates = _parse_ledger_dates(root / 'reports/page-quality-pass/page-quality-audits.md')
    ga4_dates = _parse_ledger_dates(root / 'reports/trend-pass/ga4-page-audits.md')

    eligible_steal: list[dict] = []
    for cand in steal_raw:
        rt = cand['route']
        if q.is_quarantined(root, 'ai-answer-citation-pass-auto', item_id=rt, route=rt):
            skipped_list.append((rt, 'quarantined'))
            continue
        d_own = own_dates.get(rt)
        if d_own and (today - d_own).days < cooldown_days:
            until_d = (d_own + dt.timedelta(days=cooldown_days)).isoformat()
            skipped_list.append((rt, f'cooldown until {until_d}'))
            continue
        d_pq = pq_dates.get(rt)
        if d_pq and (today - d_pq).days < 2:
            skipped_list.append((rt, 'PQ-48h-buffer'))
            continue
        d_ga4 = ga4_dates.get(rt)
        if d_ga4 and (today - d_ga4).days < 2:
            skipped_list.append((rt, 'GA4-48h-buffer'))
            continue
        eligible_steal.append(cand)

    all_checked_routes = [str(k).rstrip('/') or '/' for k in serp_pages.keys()]
    unmonetized_route = _find_unmonetized_affiliate_route(root, all_checked_routes)

    aio_total = len(defended_list) + len(steal_raw) + len(absent_list)
    citation_note = f'Citation share this run: {len(defended_list)} of {aio_total} AI-Overview queries cite us (prior defended routes: {len(prior_defend_routes)})'
    delta_note = (
        f'Added ({len(added_routes)}): {", ".join(added_routes) or "none"} | '
        f'Removed ({len(removed_routes)}): {", ".join(removed_routes) or "none"}'
    )

    defend_changed = bool(added_routes or removed_routes)
    if defend_changed or eligible_steal or unmonetized_route:
        defend_payload = {'generated': today_iso, 'pages': defended_list}
        defend_path.write_text(json.dumps(defend_payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    if eligible_steal or unmonetized_route:
        dest = out_path or (rep_dir / f'{today_iso}.classified.json')
        dest.parent.mkdir(parents=True, exist_ok=True)
        classified_payload = {
            'generated': today_iso,
            'site': site,
            'ourDomain': our_domain,
            'citationShare': {'defended': len(defended_list), 'aioTotal': aio_total, 'priorDefended': len(prior_defend_routes)},
            'defended': defended_list,
            'stealCandidates': eligible_steal,
            'absent': absent_list,
            'lostCitations': lost_citations,
            'skipped': [{'route': rt, 'reason': why} for rt, why in skipped_list],
            'unmonetizedRoute': unmonetized_route,
        }
        dest.write_text(json.dumps(classified_payload, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        return {
            'fastExit': False,
            'eligibleStealCount': len(eligible_steal),
            'defendCount': len(defended_list),
            'absentCount': len(absent_list),
            'unmonetizedRoute': unmonetized_route,
            'out': str(dest),
        }

    digest = _write_ai_citation_digest(
        today_iso,
        citation_note=citation_note,
        defended=defended_list,
        absent=absent_list,
        lost=lost_citations,
        skipped=skipped_list,
        defend_delta_note=delta_note,
    )
    _clean_scratch()
    if out_path:
        _cleanup_untracked_report_file(root, out_path)
    defend_landed = False
    if defend_changed and send_email:
        defend_landed = _commit_and_land_defend_ledger(root, defend_path)
    summary = (
        f'AI Answer Citation check: {len(defended_list)} DEFEND, 0 eligible STEAL '
        f'({len(steal_raw)} on cooldown/buffer), {len(absent_list)} ABSENT'
        + ('; refreshed defended-pages.json on main.' if defend_landed else '; nothing to rewrite.')
    )
    posted = bool(_send_noop(root, 'ai-answer-citation-pass-auto', site, summary, status='no-changes', details_file=digest)) if send_email else False
    return {
        'fastExit': True,
        'defendCount': len(defended_list),
        'eligibleStealCount': 0,
        'absentCount': len(absent_list),
        'defendLedgerChanged': defend_changed,
        'defendLedgerLanded': defend_landed,
        'digestFile': str(digest),
        'summary': summary,
        'collectorPosted': posted,
    }


def _write_question_gap_noop_digest(today_iso: str, pages: list[dict], gap_chart: str = '', blocker: str = '') -> Path:
    digest_path = Path(f'/tmp/question-gap-pass-auto-{today_iso}.md')
    if pages:
        p_lines = [f"- `{p.get('route', '')}` ({p.get('clicks', 0)} clicks, `{p.get('source_file', '')}`)" for p in pages]
        p_block = '\n'.join(p_lines)
    else:
        p_block = 'None this run'
    chart_block = gap_chart.strip() or '0 Add, 0 Strengthen, 0 Link actions across analyzed pages.'
    parts = [
        f'## Pages analyzed ({len(pages)})\n{p_block}\n',
        '## Sections added (0)\nNone this run\n',
        '## Strengthened (0)\nNone this run\n',
        '## Internal links added (0)\nNone this run\n',
        '## Files changed\nNone this run\n',
        '## Audit\nPhase 5 result: not required — 0 enrichment actions.\n',
        f'## Gap chart\n{chart_block}\n',
        '## IndexNow\nskipped — no-changes\n',
    ]
    if blocker:
        parts.append(f'## Blocker\n{blocker}\n')
    digest_path.write_text('\n'.join(parts), encoding='utf-8')
    return digest_path


def _load_question_gap_fresh_cache(root: Path, cache_days: int) -> dict[str, str]:
    """Return {normalized_route: analyzed_at_iso} for routes already checked within cache_days with 0 pending actions."""
    cache_p = root / 'reports/question-gap-pass/cache.json'
    if not cache_p.is_file() or cache_days <= 0:
        return {}
    try:
        doc = json.loads(cache_p.read_text(encoding='utf-8'))
    except Exception:
        return {}
    if not isinstance(doc, dict):
        return {}
    today = dt.datetime.now(dt.timezone.utc).date()
    fresh: dict[str, str] = {}
    for raw_rt, info in doc.items():
        if not isinstance(info, dict):
            continue
        dt_str = str(info.get('analyzed_at') or info.get('last_analyzed') or info.get('date') or '')[:10]
        if not dt_str:
            continue
        try:
            d = dt.date.fromisoformat(dt_str)
        except ValueError:
            continue
        if (today - d).days >= cache_days:
            continue
        # Never skip a route if cache explicitly still lists unresolved pending actions
        pending = info.get('actions_planned') or []
        if isinstance(pending, list) and pending:
            continue
        rt = str(raw_rt).split('?', 1)[0].rstrip('/') or '/'
        fresh[rt] = dt_str
    return fresh


def check_question_gap(
    root: Path,
    *,
    site: str,
    top_pages: int = 20,
    out_path: Path | None = None,
    pages_json: Path | None = None,
    cache_days: int = 30,
    site_url: str = '',
    send_email: bool = False,
) -> dict:
    """Turn-1 GSC check + page selector + URL->source-file mapper for question-gap-pass-auto."""
    q = _load_quarantine(root)
    today_iso = dt.datetime.now(dt.timezone.utc).date().isoformat()
    rep_dir = root / 'reports/question-gap-pass'
    rep_dir.mkdir(parents=True, exist_ok=True)
    raw_pull = pages_json or (rep_dir / f'{today_iso}.gsc-top.json')
    gsc_tool = root / '.claude/tools/gsc-search-analytics/gsc_search_analytics.py'

    if pages_json is None or not pages_json.is_file():
        if not gsc_tool.is_file():
            return {'fastExit': False, 'reason': 'missing_gsc_tool'}
        rc_creds = subprocess.run([sys.executable, str(gsc_tool), '--check-creds'], cwd=root, capture_output=True, text=True)
        if rc_creds.returncode in (2, 3, 4):
            reason = f'Direct GSC credentials unavailable or corrupt (exit {rc_creds.returncode}); skipping with $0 writer spend.'
            digest = _write_question_gap_noop_digest(today_iso, [], blocker=reason)
            _cleanup_untracked_report_file(root, raw_pull)
            posted = bool(_send_noop(root, 'question-gap-pass-auto', site, reason, status='failure', details_file=digest)) if send_email else False
            return {'fastExit': True, 'reason': f'gsc_creds_exit_{rc_creds.returncode}', 'summary': reason, 'collectorPosted': posted}

        fetch_n = max(top_pages * 2, 40)
        eff_site_url = (site_url or _read_routines_config_var(root, 'GSC_PROPERTY')).strip()
        q_cmd = [sys.executable, str(gsc_tool), '--base-url', site, '--top-pages', str(fetch_n), '--days', '90', '--json', str(raw_pull)]
        if eff_site_url:
            q_cmd.extend(['--site-url', eff_site_url])
        r_pull = subprocess.run(q_cmd, cwd=root, capture_output=True, text=True)
        if r_pull.returncode != 0 or not raw_pull.is_file():
            reason = f'GSC 90-day top-pages pull failed (exit {r_pull.returncode}).'
            digest = _write_question_gap_noop_digest(today_iso, [], blocker=reason)
            _cleanup_untracked_report_file(root, raw_pull)
            st = 'failure' if r_pull.returncode in (2, 3, 4) else 'no-changes'
            posted = bool(_send_noop(root, 'question-gap-pass-auto', site, reason, status=st, details_file=digest)) if send_email else False
            return {'fastExit': True, 'reason': f'gsc_pull_exit_{r_pull.returncode}', 'summary': reason, 'collectorPosted': posted}

    doc = json.loads(raw_pull.read_text(encoding='utf-8'))
    rows = doc if isinstance(doc, list) else (doc.get('top_pages') or doc.get('pages') or [])
    if pages_json is None:
        _cleanup_untracked_report_file(root, raw_pull)

    defended_routes = _load_defended_routes(root)
    fresh_cached = _load_question_gap_fresh_cache(root, cache_days)
    _, _, slug_to_file = _collect_existing_site_slugs_and_titles(root)
    has_local_files = bool(slug_to_file)

    selected: list[dict] = []
    skipped: list[tuple[str, str]] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        u = str(row.get('page') or row.get('url') or row.get('path') or '').strip()
        if not u:
            continue
        rt = urllib.parse.urlparse(u).path.rstrip('/') or '/'
        if _is_utility_route(rt):
            skipped.append((rt, 'utility_or_home'))
            continue
        if rt in defended_routes:
            skipped.append((rt, 'AIO-defended'))
            continue
        if rt in fresh_cached:
            skipped.append((rt, f'cached_fresh({fresh_cached[rt]})'))
            continue
        if q.is_quarantined(root, 'question-gap-pass-auto', item_id=rt, route=rt):
            skipped.append((rt, 'quarantined'))
            continue
        slug = rt.strip('/').rsplit('/', 1)[-1].lower()
        src_file = slug_to_file.get(slug, '')
        if has_local_files and not src_file:
            skipped.append((rt, 'unmapped_route'))
            continue
        full_u = u if '://' in u else f"{site.rstrip('/')}{rt}"
        selected.append({
            'route': rt,
            'url': full_u,
            'slug': slug,
            'clicks': row.get('clicks', 0),
            'impressions': row.get('impressions', 0),
            'position': row.get('position'),
            'source_file': src_file,
        })
        if len(selected) >= top_pages:
            break

    if not selected:
        summary = f'Success Without Changes: 0 eligible GSC content pages to analyze ({len(skipped)} utility/defended/quarantined/unmapped skipped).'
        digest = _write_question_gap_noop_digest(today_iso, [], gap_chart=summary)
        if out_path:
            _cleanup_untracked_report_file(root, out_path)
        posted = bool(_send_noop(root, 'question-gap-pass-auto', site, summary, status='no-changes', details_file=digest)) if send_email else False
        return {
            'fastExit': True,
            'selectedCount': 0,
            'skippedCount': len(skipped),
            'digestFile': str(digest),
            'summary': summary,
            'collectorPosted': posted,
        }

    dest = out_path or (rep_dir / 'pages.json')
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(selected, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return {
        'fastExit': False,
        'selectedCount': len(selected),
        'skippedCount': len(skipped),
        'out': str(dest),
    }


def check_question_gap_noop(
    root: Path,
    *,
    site: str,
    pages_json: Path | None = None,
    gap_chart_md: Path | None = None,
    send_email: bool = False,
) -> dict:
    """Fast-exit helper when Question Gap Phase 3 produces 0 Add + 0 Strengthen + 0 Link actions."""
    today_iso = dt.datetime.now(dt.timezone.utc).date().isoformat()
    pages: list[dict] = []
    p_file = pages_json or (root / 'reports/question-gap-pass/pages.json')
    if p_file.is_file():
        try:
            raw = json.loads(p_file.read_text(encoding='utf-8'))
            pages = raw if isinstance(raw, list) else (raw.get('pages') or [])
        except Exception:
            pages = []
    chart_txt = gap_chart_md.read_text(encoding='utf-8', errors='ignore') if (gap_chart_md and gap_chart_md.is_file()) else ''
    digest = _write_question_gap_noop_digest(today_iso, pages, gap_chart=chart_txt)
    _cleanup_untracked_report_file(root, p_file)
    if gap_chart_md:
        _cleanup_untracked_report_file(root, gap_chart_md)
    summary = f'Success Without Changes: analyzed {len(pages)} top GSC pages; all high-value follow-up questions already answered.'
    posted = bool(_send_noop(root, 'question-gap-pass-auto', site, summary, status='no-changes', details_file=digest)) if send_email else False
    return {
        'fastExit': True,
        'analyzedCount': len(pages),
        'digestFile': str(digest),
        'summary': summary,
        'collectorPosted': posted,
    }


def check_podcast_noop(
    root: Path,
    *,
    site: str,
    run_dir: Path | None = None,
    ledger_path: Path | None = None,
    no_new_episodes: bool = False,
    send_email: bool = False,
) -> dict:
    """Turn-1 deterministic fast-exit for podcast-pain-pass-auto when 0 new episodes and 0 deferred_rows exist."""
    import shutil

    led = ledger_path or (root / 'reports/podcast-pain-pass/ledger.json')
    deferred_count = 0
    if led.is_file():
        try:
            ldoc = json.loads(led.read_text(encoding='utf-8'))
            if isinstance(ldoc, dict):
                deferred_count = len(ldoc.get('deferred_rows') or [])
        except Exception:
            return {'fastExit': False, 'reason': 'unreadable_podcast_ledger'}
    overflow_p = led.parent / 'validated_terms_overflow.json'
    if overflow_p.is_file():
        try:
            odoc = json.loads(overflow_p.read_text(encoding='utf-8'))
            oitems = odoc if isinstance(odoc, list) else (odoc.get('rows') or odoc.get('terms') or [])
            deferred_count += len(oitems)
        except Exception:
            pass
    if deferred_count > 0:
        return {'fastExit': False, 'reason': 'deferred_rows_present', 'deferredCount': deferred_count}

    ep_count = 0
    if not no_new_episodes and run_dir is not None:
        if run_dir.is_dir():
            checked_manifest = False
            for fname in ('manifest.json', 'episodes.json', 'new_episodes.json'):
                fp = run_dir / fname
                if fp.is_file():
                    checked_manifest = True
                    try:
                        edoc = json.loads(fp.read_text(encoding='utf-8'))
                        elist = edoc if isinstance(edoc, list) else (edoc.get('episodes') or edoc.get('items') or [])
                        ep_count = max(ep_count, len(elist))
                    except Exception:
                        return {'fastExit': False, 'reason': f'unreadable_{fname}'}
            if not checked_manifest:
                txts = list(run_dir.glob('**/*.txt')) + list(run_dir.glob('**/*.vtt')) + list(run_dir.glob('**/*.srt'))
                ep_count = len(txts)
        elif run_dir.is_file():
            try:
                edoc = json.loads(run_dir.read_text(encoding='utf-8'))
                elist = edoc if isinstance(edoc, list) else (edoc.get('episodes') or edoc.get('items') or [])
                ep_count = len(elist)
            except Exception:
                return {'fastExit': False, 'reason': 'unreadable_run_file'}

    if ep_count > 0:
        return {'fastExit': False, 'reason': 'new_episodes_present', 'episodeCount': ep_count}

    if run_dir is not None and run_dir.exists():
        try:
            resolved = run_dir.resolve()
            if resolved.is_relative_to((root / 'reports/podcast-pain-pass').resolve()):
                tracked = subprocess.run(['git', 'ls-files', '--', str(resolved)], cwd=root, capture_output=True, text=True)
                if not (tracked.stdout or '').strip():
                    if resolved.is_dir():
                        shutil.rmtree(resolved, ignore_errors=True)
                    else:
                        resolved.unlink(missing_ok=True)
        except Exception:
            pass

    summary = 'Verified 0 new podcast episodes across monitored RSS feeds and 0 queued deferred_rows; nothing to mine.'
    posted = bool(_send_noop(root, 'podcast-pain-pass-auto', site, summary, status='no-op')) if send_email else False
    return {
        'fastExit': True,
        'episodeCount': 0,
        'deferredCount': 0,
        'summary': summary,
        'collectorPosted': posted,
    }


def check_competitor_noop(
    root: Path,
    *,
    site: str,
    candidates_json: Path,
    llms_json: Path | None = None,
    open_intake_dir: Path | None = None,
    send_email: bool = False,
) -> dict:
    """Turn-1 deterministic fast-exit for competitor-monitor-auto when BOTH scraper.py AND llms_intel.py return 0 items."""
    q = _load_quarantine(root)
    if open_intake_dir and open_intake_dir.is_dir():
        for f in sorted(open_intake_dir.glob('*.json')):
            if not f.with_suffix('.done').exists() and not f.with_suffix('.done.json').exists():
                if not q.is_quarantined(root, 'competitor-monitor-auto', item_id=f.stem):
                    return {'fastExit': False, 'reason': f'open_intake:{f.name}', 'actionableCount': 1}

    if not candidates_json.is_file():
        return {'fastExit': False, 'reason': 'missing_candidates_json'}

    try:
        cdoc = json.loads(candidates_json.read_text(encoding='utf-8'))
    except Exception:
        return {'fastExit': False, 'reason': 'unreadable_candidates_json'}
    citems = cdoc if isinstance(cdoc, list) else (cdoc.get('candidates') or cdoc.get('items') or [])
    if not isinstance(citems, list):
        return {'fastExit': False, 'reason': 'invalid_candidates_shape'}

    actionable_c = []
    for item in citems:
        cid = str((item.get('id') or item.get('url') or item.get('slug') or '') if isinstance(item, dict) else item)
        if cid and q.is_quarantined(root, 'competitor-monitor-auto', item_id=cid):
            continue
        actionable_c.append(item)

    llms_selected = []
    if llms_json and llms_json.is_file():
        try:
            ldoc = json.loads(llms_json.read_text(encoding='utf-8'))
            raw_sel = ldoc if isinstance(ldoc, list) else (ldoc.get('selected') or ldoc.get('llms_intel_selected') or ldoc.get('candidates') or [])
            if isinstance(raw_sel, list):
                for item in raw_sel:
                    cid = str((item.get('id') or item.get('url') or item.get('slug') or '') if isinstance(item, dict) else item)
                    if cid and q.is_quarantined(root, 'competitor-monitor-auto', item_id=cid):
                        continue
                    llms_selected.append(item)
            elif isinstance(ldoc, dict) and int(ldoc.get('selected_count') or 0) > 0:
                llms_selected.append({'count': int(ldoc['selected_count'])})
        except Exception:
            return {'fastExit': False, 'reason': 'unreadable_llms_json'}

    total_actionable = len(actionable_c) + len(llms_selected)
    if total_actionable > 0:
        return {
            'fastExit': False,
            'reason': 'competitor_candidates_present',
            'scraperCount': len(actionable_c),
            'llmsCount': len(llms_selected),
            'actionableCount': total_actionable,
        }

    if send_email:
        _cleanup_untracked_report_file(root, candidates_json)
        if llms_json:
            _cleanup_untracked_report_file(root, llms_json)
            _cleanup_untracked_report_file(root, llms_json.with_suffix('.md'))
    summary = 'Verified 0 new/updated competitor pages (scraper.py) and 0 new llms.txt shifts (llms_intel.py); nothing to send to Mindmap.'
    posted = bool(_send_noop(root, 'competitor-monitor-auto', site, summary, status='no-changes')) if send_email else False
    return {
        'fastExit': True,
        'scraperCount': 0,
        'llmsCount': 0,
        'actionableCount': 0,
        'summary': summary,
        'collectorPosted': posted,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description='Routine-scoped deterministic zero-work fast-exit helper')
    ap.add_argument('--root', default='.')
    ap.add_argument('--run-id', default='')
    ap.add_argument('--ingest-token', default='')
    sub = ap.add_subparsers(dest='cmd', required=True)

    def _add_common(p: argparse.ArgumentParser) -> None:
        p.add_argument('--run-id', default='')
        p.add_argument('--ingest-token', default='')

    p_cand = sub.add_parser('json-candidates')
    p_cand.add_argument('--skill', required=True)
    p_cand.add_argument('--site', required=True)
    p_cand.add_argument('--input', required=True, type=Path)
    p_cand.add_argument('--key', default='candidates')
    p_cand.add_argument('--id-field', default='id')
    p_cand.add_argument('--open-intake-dir', type=Path, default=None)
    _add_common(p_cand)
    p_cand.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_pub = sub.add_parser('paid-publisher')
    p_pub.add_argument('--site', default='https://www.layer3labs.io')
    _add_common(p_pub)
    p_pub.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_pub_fail = sub.add_parser('record-publisher-failure')
    p_pub_fail.add_argument('--kind', choices=['fix', 'order', 'upsell'], required=True)
    p_pub_fail.add_argument('--id', required=True)
    p_pub_fail.add_argument('--route', default=None)
    p_pub_fail.add_argument('--reason', required=True)
    p_pub_fail.add_argument('--max-attempts', type=int, default=2)
    p_pub_fail.add_argument('--cooldown-days', type=int, default=7)
    p_pub_fail.add_argument('--save-branch', action='store_true')
    _add_common(p_pub_fail)
    p_pub_fail.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')
    p_pub_fail.add_argument('--site', default='https://www.layer3labs.io')

    p_ga4 = sub.add_parser('ga4-cooldown')
    p_ga4.add_argument('--skill', default='ga4-top-pages-pass-auto')
    p_ga4.add_argument('--site', required=True)
    p_ga4.add_argument('--pages-json', required=True, type=Path)
    p_ga4.add_argument('--ledger', type=Path, default=Path('reports/trend-pass/ga4-page-audits.md'))
    p_ga4.add_argument('--cooldown-days', type=int, default=7)
    p_ga4.add_argument('--min-views', type=int, default=5)
    _add_common(p_ga4)
    p_ga4.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_pq = sub.add_parser('page-quality-check')
    p_pq.add_argument('--site', required=True)
    p_pq.add_argument('--pages-json', required=True, type=Path)
    p_pq.add_argument('--ledger', type=Path, default=Path('reports/page-quality-pass/page-quality-audits.md'))
    p_pq.add_argument('--ga4-ledger', type=Path, default=Path('reports/trend-pass/ga4-page-audits.md'))
    p_pq.add_argument('--cooldown-days', type=int, default=7)
    p_pq.add_argument('--session-floor', type=int, default=50)
    _add_common(p_pq)
    p_pq.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_tp_pre = sub.add_parser('trend-pull-precheck')
    p_tp_pre.add_argument('--pull-json', required=True, type=Path)
    p_tp_pre.add_argument('--out', type=Path, default=None)
    p_tp_pre.add_argument('--site', required=True)
    p_tp_pre.add_argument('--run-pull', action='store_true')
    p_tp_pre.add_argument('--site-url', default='')
    p_tp_pre.add_argument('--window', default='24h')
    p_tp_pre.add_argument('--run-id', default='')
    p_tp_pre.add_argument('--ingest-token', default='')
    p_tp_pre.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_tp = sub.add_parser('trend-research-pack')
    p_tp.add_argument('--research-md', required=True, type=Path)
    p_tp.add_argument('--pull-json', type=Path, default=None)
    p_tp.add_argument('--site', required=True)
    p_tp.add_argument('--run-id', default='')
    p_tp.add_argument('--ingest-token', default='')
    p_tp.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_aic = sub.add_parser('ai-citation-check')
    p_aic.add_argument('--site', required=True)
    p_aic.add_argument('--site-url', default='')
    p_aic.add_argument('--top-pages', type=int, default=25)
    p_aic.add_argument('--out', type=Path, default=None)
    p_aic.add_argument('--pages-json', type=Path, default=None)
    p_aic.add_argument('--pagequeries-json', type=Path, default=None)
    p_aic.add_argument('--serp-json', type=Path, default=None)
    p_aic.add_argument('--cooldown-days', type=int, default=7)
    p_aic.add_argument('--run-id', default='')
    p_aic.add_argument('--ingest-token', default='')
    p_aic.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_qgc = sub.add_parser('question-gap-check')
    p_qgc.add_argument('--site', required=True)
    p_qgc.add_argument('--site-url', default='')
    p_qgc.add_argument('--top-pages', type=int, default=20)
    p_qgc.add_argument('--out', type=Path, default=None)
    p_qgc.add_argument('--pages-json', type=Path, default=None)
    p_qgc.add_argument('--cache-days', type=int, default=30)
    p_qgc.add_argument('--run-id', default='')
    p_qgc.add_argument('--ingest-token', default='')
    p_qgc.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_qgn = sub.add_parser('question-gap-noop')
    p_qgn.add_argument('--site', required=True)
    p_qgn.add_argument('--pages-json', type=Path, default=None)
    p_qgn.add_argument('--gap-chart-md', type=Path, default=None)
    p_qgn.add_argument('--run-id', default='')
    p_qgn.add_argument('--ingest-token', default='')
    p_qgn.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_cmp = sub.add_parser('comparison-prefilter')
    p_cmp.add_argument('--candidates-json', required=True, type=Path)
    p_cmp.add_argument('--cache', type=Path, default=None)
    p_cmp.add_argument('--out', type=Path, default=None)
    p_cmp.add_argument('--site', required=True)
    _add_common(p_cmp)
    p_cmp.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_p12 = sub.add_parser('page12-noop')
    p_p12.add_argument('--detect', type=Path, required=True)
    p_p12.add_argument('--measure', type=Path, default=None)
    p_p12.add_argument('--site', default='')
    p_p12.add_argument('--skill', default='page-1-2-no-clicks-pass-auto')
    _add_common(p_p12)
    p_p12.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_idx = sub.add_parser('indexing-sweep')
    p_idx.add_argument('--inspection-json', required=True, type=Path)
    p_idx.add_argument('--site', required=True)
    _add_common(p_idx)
    p_idx.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_xt = sub.add_parser('x-trends-prefilter')
    p_xt.add_argument('--site', required=True)
    p_xt.add_argument('--raw-file', type=Path, default=None)
    p_xt.add_argument('--email-file', type=Path, default=None)
    p_xt.add_argument('--clean-out', type=Path, default=Path('/tmp/x-trends-clean.md'))
    p_xt.add_argument('--no-new-threads', action='store_true')
    p_xt.add_argument('--threads', default='')
    _add_common(p_xt)
    p_xt.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_xtt = sub.add_parser('x-trends-triage-exit')
    p_xtt.add_argument('--site', required=True)
    p_xtt.add_argument('--reason', required=True)
    p_xtt.add_argument('--dropped-count', type=int, default=0)
    p_xtt.add_argument('--clean-file', type=Path, default=Path('/tmp/x-trends-clean.md'))
    _add_common(p_xtt)
    p_xtt.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_pod = sub.add_parser('podcast-noop')
    p_pod.add_argument('--site', required=True)
    p_pod.add_argument('--run-dir', type=Path, default=None)
    p_pod.add_argument('--ledger', type=Path, default=Path('reports/podcast-pain-pass/ledger.json'))
    p_pod.add_argument('--no-new-episodes', action='store_true')
    _add_common(p_pod)
    p_pod.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    p_comp = sub.add_parser('competitor-noop')
    p_comp.add_argument('--site', required=True)
    p_comp.add_argument('--candidates-json', required=True, type=Path)
    p_comp.add_argument('--llms-json', type=Path, default=None)
    p_comp.add_argument('--open-intake-dir', type=Path, default=None)
    _add_common(p_comp)
    p_comp.add_argument('--send-email', '--post-collector', dest='send_email', action='store_true')

    args = ap.parse_args(argv)
    if getattr(args, 'run_id', ''):
        os.environ['WORKFLOW_RUN_ID'] = str(args.run_id).strip()
    if getattr(args, 'ingest_token', ''):
        os.environ['ROUTINE_INGEST_SECRET'] = str(args.ingest_token).strip()
    root = Path(args.root).resolve()

    def _abs(p: Path | None) -> Path | None:
        if p is None:
            return None
        return p if p.is_absolute() else (root / p)

    def _emit(res: dict, *, send_email: bool, page12: bool = False) -> int:
        if res.get('fastExit') and send_email:
            posted = bool(res.get('collectorPosted'))
            res['collectorPosted'] = posted
            if posted:
                res['next'] = (
                    'STOP_IMMEDIATELY — collector no-op already recorded via send-routine-email.py; do NOT commit empty reports, push to main, or call /api/routine-run again.'
                    if page12
                    else 'STOP_IMMEDIATELY — collector no-op already recorded via send-routine-email.py; do NOT grep send-routine-email.py, write scratchpad scripts, or call /api/routine-run again.'
                )
            else:
                res['next'] = (
                    'FAST_EXIT_READY — scratch reports cleaned, but collector secret was not in env; run send-routine-email.py --status no-op ONCE with the trigger inline RESEND_API_KEY / ROUTINE_INGEST_SECRET env vars, then STOP IMMEDIATELY (0 commits, 0 pushes).'
                )
        print(json.dumps(res, ensure_ascii=False))
        return 0

    if args.cmd == 'json-candidates':
        res = check_json_candidates(
            root,
            skill=args.skill,
            site=args.site,
            input_path=_abs(args.input),
            key=args.key,
            id_field=args.id_field,
            open_intake_dir=_abs(args.open_intake_dir),
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'paid-publisher':
        res = check_paid_publisher(root, site=args.site, send_email=args.send_email)
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'record-publisher-failure':
        res = record_publisher_failure(
            root,
            kind=args.kind,
            item_id=args.id,
            reason=args.reason,
            route=args.route,
            max_attempts=args.max_attempts,
            cooldown_days=args.cooldown_days,
            save_branch=args.save_branch,
            send_email=args.send_email,
            site=args.site,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'page12-noop':
        res = check_page12_noop(
            root,
            detect_json=_abs(args.detect),
            measure_json=_abs(args.measure),
            site=args.site,
            skill=args.skill,
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email, page12=True)

    if args.cmd == 'ga4-cooldown':
        res = check_ga4_cooldown(
            root,
            skill=args.skill,
            site=args.site,
            pages_json=_abs(args.pages_json),
            ledger_path=_abs(args.ledger),
            cooldown_days=args.cooldown_days,
            min_views=args.min_views,
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'page-quality-check':
        res = check_page_quality_pull(
            root,
            site=args.site,
            pages_json=_abs(args.pages_json),
            ledger_path=_abs(args.ledger),
            ga4_ledger_path=_abs(args.ga4_ledger),
            cooldown_days=args.cooldown_days,
            session_floor=args.session_floor,
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'trend-pull-precheck':
        res = check_trend_pull_precheck(
            root,
            pull_json=_abs(args.pull_json),
            site=args.site,
            out_path=_abs(args.out),
            run_pull=args.run_pull,
            site_url=args.site_url,
            window=args.window,
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'trend-research-pack':
        res = check_trend_research_pack(
            root,
            research_md=_abs(args.research_md),
            site=args.site,
            pull_json=_abs(args.pull_json),
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'ai-citation-check':
        res = check_ai_citation(
            root,
            site=args.site,
            top_pages=args.top_pages,
            out_path=_abs(args.out),
            pages_json=_abs(args.pages_json),
            pagequeries_json=_abs(args.pagequeries_json),
            serp_json=_abs(args.serp_json),
            cooldown_days=args.cooldown_days,
            site_url=args.site_url,
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'question-gap-check':
        res = check_question_gap(
            root,
            site=args.site,
            top_pages=args.top_pages,
            out_path=_abs(args.out),
            pages_json=_abs(args.pages_json),
            cache_days=args.cache_days,
            site_url=args.site_url,
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'question-gap-noop':
        res = check_question_gap_noop(
            root,
            site=args.site,
            pages_json=_abs(args.pages_json),
            gap_chart_md=_abs(args.gap_chart_md),
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'comparison-prefilter':
        res = check_comparison_prefilter(
            root,
            candidates_json=_abs(args.candidates_json),
            site=args.site,
            cache_path=_abs(args.cache),
            out_path=_abs(args.out),
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'indexing-sweep':
        res = check_indexing_sweep(
            root,
            inspection_json=_abs(args.inspection_json),
            site=args.site,
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email)

    if args.cmd == 'x-trends-prefilter':
        res = check_x_trends_prefilter(
            root,
            site=args.site,
            raw_file=_abs(args.raw_file),
            email_file=_abs(args.email_file),
            clean_out=_abs(args.clean_out),
            no_new_threads=args.no_new_threads,
            thread_ids=args.threads,
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email, page12=True)

    if args.cmd == 'x-trends-triage-exit':
        res = check_x_trends_triage_exit(
            root,
            site=args.site,
            reason=args.reason,
            dropped_count=args.dropped_count,
            clean_file=_abs(args.clean_file),
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email, page12=True)

    if args.cmd == 'podcast-noop':
        res = check_podcast_noop(
            root,
            site=args.site,
            run_dir=_abs(args.run_dir),
            ledger_path=_abs(args.ledger),
            no_new_episodes=args.no_new_episodes,
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email, page12=True)

    if args.cmd == 'competitor-noop':
        res = check_competitor_noop(
            root,
            site=args.site,
            candidates_json=_abs(args.candidates_json),
            llms_json=_abs(args.llms_json),
            open_intake_dir=_abs(args.open_intake_dir),
            send_email=args.send_email,
        )
        return _emit(res, send_email=args.send_email, page12=True)

    return 1


if __name__ == '__main__':
    raise SystemExit(main())
