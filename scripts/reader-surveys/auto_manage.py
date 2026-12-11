#!/usr/bin/env python3
"""Universal Fleet Reader Survey Lifecycle Manager (stdlib Python, zero external deps).

Runs identically across all 32 approved Growth Sites (Astro, Next.js, and Python/Jinja):
  1. Syncs newly closed real surveys for this site from central Supabase `public.reader_survey_state`
     into `data/research/reader-surveys.json` (while Mindmap Pass across ALL 33 fleet sites reads
     closed snapshots directly from Supabase at 0-second delay, including cross-fleet overlap).
  2. Pulls real 28-day GA4 traffic (when a GA4 property is configured) and discovers eligible
     editorial articles from local content + live sitemap, scaling poll response closing targets
     dynamically by traffic:
       - 25 responses : smaller/newer sites (< 5,000 monthly visitors or no GA4 yet) or < 150 monthly page visitors
       - 50 responses : 150–399 monthly page visitors (or fresh trend launch on 15,000+ monthly visitor site)
       - 75 responses : 400–999 monthly page visitors
       - 150 responses: 1,000+ monthly page visitors on 5,000+ visitor sites
  3. Rotates closed polls to a fresh v2 question angle first, then creates tailored 1-question / 4-option
     reader polls for top traffic pages and recent trends, saves them to `data/reader-surveys-auto.json`,
     and seeds `public.reader_survey_state` in central Supabase.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import html as html_lib
import json
import os
from pathlib import Path
import re
import ssl
import subprocess
import tempfile
import urllib.error
import urllib.parse
import urllib.request

PARTICIPANT_PRIVACY = (
    'No name or email is requested. Each browser can submit one response, though this cannot verify unique people. '
    'We store coded browser and connection identifiers to help limit repeat votes.'
)

FLEET_SITES: dict[str, dict] = {
    'americanpivot': {'domain': 'americanpivot.org', 'base': 'https://americanpivot.org', 'name': 'American Pivot', 'ga4': None, 'vertical': 'industrial-policy'},
    'banthebots': {'domain': 'banthebots.org', 'base': 'https://www.banthebots.org', 'name': 'Ban The Bots', 'ga4': '538554652', 'vertical': 'ai-impact'},
    'chalkbox': {'domain': 'chalkbox.org', 'base': 'https://www.chalkbox.org', 'name': 'Chalkbox', 'ga4': '550698303', 'vertical': 'education'},
    'colombia-concierge': {'domain': 'colombiadesk.com', 'base': 'https://www.colombiadesk.com', 'name': 'Colombia Desk', 'ga4': None, 'vertical': 'latam-expat'},
    'cuban_insights': {'domain': 'cubaninsights.com', 'base': 'https://cubaninsights.com', 'name': 'Cuban Insights', 'ga4': '534941545', 'vertical': 'travel-policy'},
    'diy-repair-guide': {'domain': 'diyrepairguide.com', 'base': 'https://diyrepairguide.com', 'name': 'DIY Repair Guide', 'ga4': None, 'vertical': 'diy-repair'},
    'drones_and_defense': {'domain': 'droneanddefense.com', 'base': 'https://www.droneanddefense.com', 'name': 'Drone & Defense', 'ga4': None, 'vertical': 'defense'},
    'earnbycreating': {'domain': 'earnbycreating.com', 'base': 'https://www.earnbycreating.com', 'name': 'Earn by Creating', 'ga4': None, 'vertical': 'creators'},
    'humidor-atlas': {'domain': 'humidorist.com', 'base': 'https://humidorist.com', 'name': 'Humidorist', 'ga4': '543337686', 'vertical': 'cigars'},
    'jet-and-beyond': {'domain': 'jetandbeyond.com', 'base': 'https://www.jetandbeyond.com', 'name': 'Jet & Beyond', 'ga4': '550279879', 'vertical': 'aviation'},
    'medicalfrontier': {'domain': 'medicalfrontier.org', 'base': 'https://www.medicalfrontier.org', 'name': 'Medical Frontier', 'ga4': '550794261', 'vertical': 'medical-research'},
    'metabolic_journal': {'domain': 'themetabolicjournal.com', 'base': 'https://themetabolicjournal.com', 'name': 'The Metabolic Journal', 'ga4': '536117327', 'vertical': 'medical-research'},
    'modernwallet': {'domain': 'themodernwallet.com', 'base': 'https://www.themodernwallet.com', 'name': 'The Modern Wallet', 'ga4': '543459487', 'vertical': 'personal-finance'},
    'newparentpicks': {'domain': 'newparentpicks.com', 'base': 'https://newparentpicks.com', 'name': 'New Parent Picks', 'ga4': '553026277', 'vertical': 'parenting'},
    'next-court': {'domain': 'wildcardsport.com', 'base': 'https://wildcardsport.com', 'name': 'Wildcard Sport', 'ga4': None, 'vertical': 'sports'},
    'orbitalintel': {'domain': 'orbitalintel.org', 'base': 'https://www.orbitalintel.org', 'name': 'OrbitalIntel', 'ga4': '551907745', 'vertical': 'space'},
    'partygamekit': {'domain': 'partygamekit.com', 'base': 'https://partygamekit.com', 'name': 'PartyGameKit', 'ga4': '553939633', 'vertical': 'party-games'},
    'pipeflare-site': {'domain': 'pipeflare.io', 'base': 'https://www.pipeflare.io', 'name': 'PipeFlare', 'ga4': '543685696', 'vertical': 'crypto-finance'},
    'prayer-site': {'domain': 'findaprayer.com', 'base': 'https://findaprayer.com', 'name': 'Find A Prayer', 'ga4': '543453779', 'vertical': 'prayer'},
    'psych_report': {'domain': 'mindmedicinelaw.com', 'base': 'https://mindmedicinelaw.com', 'name': 'Mind Medicine Law', 'ga4': '534927347', 'vertical': 'policy-legal'},
    'readnext': {'domain': 'readnextguide.com', 'base': 'https://www.readnextguide.com', 'name': 'ReadNext', 'ga4': '557076207', 'vertical': 'books'},
    'relateguide': {'domain': 'loveanswers.org', 'base': 'https://www.loveanswers.org', 'name': 'Love Answers', 'ga4': None, 'vertical': 'relationships'},
    'safe-to-go': {'domain': 'safetotravel.org', 'base': 'https://safetotravel.org', 'name': 'Safe to Travel', 'ga4': None, 'vertical': 'travel-safety'},
    'shavingschool': {'domain': 'shavingschool.com', 'base': 'https://www.shavingschool.com', 'name': 'Shaving School', 'ga4': '551147103', 'vertical': 'grooming'},
    'the_bot_scout': {'domain': 'thebotscout.com', 'base': 'https://www.thebotscout.com', 'name': 'The Bot Scout', 'ga4': '547663777', 'vertical': 'robotics-ai'},
    'thehoaguide': {'domain': 'thehoaguide.com', 'base': 'https://www.thehoaguide.com', 'name': 'The HOA Guide', 'ga4': '546135465', 'vertical': 'hoa'},
    'theindoorreport': {'domain': 'theindoorreport.com', 'base': 'https://theindoorreport.com', 'name': 'The Indoor Report', 'ga4': '553896268', 'vertical': 'indoor-air'},
    'trecklist-web': {'domain': 'trecklist.com', 'base': 'https://trecklist.com', 'name': 'TreckList', 'ga4': '542551598', 'vertical': 'packing-gear'},
    'undertheload': {'domain': 'undertheload.com', 'base': 'https://undertheload.com', 'name': 'Under The Load', 'ga4': '553885776', 'vertical': 'fitness-rucking'},
    'ven_biz_network': {'domain': 'caracasresearch.com', 'base': 'https://caracasresearch.com', 'name': 'Caracas Research', 'ga4': '534877554', 'vertical': 'policy-legal'},
    'vet_tools': {'domain': 'rankandpay.org', 'base': 'https://www.rankandpay.org', 'name': 'RankAndPay', 'ga4': '538713602', 'vertical': 'military-pay'},
    'weaponization_fund': {'domain': 'lawfareclaims.org', 'base': 'https://www.lawfareclaims.org', 'name': 'Lawfare Claims', 'ga4': '538719896', 'vertical': 'policy-legal'},
}

EXCLUDED_ROUTE_RE = re.compile(
    r'^/(?:$|404|about|contact|privacy|terms|advertise|sponsor|disclosure|methodology|editorial|authors?|corrections|sources|'
    r'search|login|signup|sitemap|apply(?:/|$)|convert/|free-crypto/|tools|calculators|roi|board-toolkit|people/|.*who-is-|alternatives/|.*-alternatives(?:/|$)|'
    r'(?:blog|guides|explainers|reviews|news|comparisons|categories|category|tags?)/?$)',
    re.I,
)
TOOL_SLUG_RE = re.compile(
    r'(?:^|-)(?:calculator|matcher|planner|estimator|checker|builder|tracker|generator|toolkit|converter|picker|finder|sizer|simulator|timer|scoreboard|meter)(?:$|/)',
    re.I,
)


def normalize_route(route: str) -> str:
    raw = str(route or '').split('?')[0].split('#')[0].strip()
    if not raw or not raw.startswith('/'):
        return ''
    if raw == '/':
        return '/'
    return raw.rstrip('/')


def canonical_json_obj(val):
    if isinstance(val, list):
        return [canonical_json_obj(x) for x in val]
    if isinstance(val, dict):
        return {k: canonical_json_obj(val[k]) for k in sorted(val.keys()) if val[k] is not None}
    return val


def sha256_canonical(val) -> str:
    payload = json.dumps(canonical_json_obj(val), separators=(',', ':'), ensure_ascii=False)
    return hashlib.sha256(payload.encode('utf-8')).hexdigest()


def verify_result(result: dict) -> bool:
    if not isinstance(result, dict) or result.get('dataset') != 'research':
        return False
    snap = result.get('snapshotSha256')
    if not isinstance(snap, str):
        return False
    record = {k: v for k, v in result.items() if k != 'snapshotSha256'}
    if sha256_canonical(record) != snap:
        return False
    usable = result.get('usableResponses')
    counts = result.get('counts')
    if not isinstance(usable, int) or usable <= 0 or not isinstance(counts, dict):
        return False
    vals = list(counts.values())
    return all(isinstance(v, int) and v >= 0 for v in vals) and sum(vals) == usable


def choose_target_for_traffic(page_28d_users: int | None, site_28d_users: int | None = None) -> int:
    if page_28d_users is not None:
        if page_28d_users >= 1000 and (site_28d_users is None or site_28d_users >= 5000):
            return 150
        if page_28d_users >= 400:
            return 75
        if page_28d_users >= 150:
            return 50
        return 25
    if site_28d_users is not None and site_28d_users >= 15000:
        return 50
    return 25


def load_env_credentials(repo_root: Path) -> tuple[str, str]:
    url = (os.environ.get('SUPABASE_URL') or '').strip()
    key = (os.environ.get('SUPABASE_SERVICE_ROLE_KEY') or '').strip()
    if url and key:
        return url, key
    for cand in (repo_root / '.env.local', repo_root / '.env', Path.home() / '.claude/secrets.env'):
        if not cand.is_file():
            continue
        for raw in cand.read_text(errors='ignore').splitlines():
            ln = raw.strip()
            if ln.startswith('export '):
                ln = ln[7:].strip()
            if not ln or ln.startswith('#') or '=' not in ln:
                continue
            k, v = ln.split('=', 1)
            k = k.strip()
            v = v.strip().strip('\'"')
            if k == 'SUPABASE_URL' and not url:
                url = v
            elif k == 'SUPABASE_SERVICE_ROLE_KEY' and not key:
                key = v
        if url and key:
            return url, key
    return url, key


def resolve_site_info(repo_root: Path, explicit_slug: str = '') -> dict:
    rname = explicit_slug or re.sub(r'-(?:wt|worktree|fix|survey).*$', '', repo_root.name)
    if rname in FLEET_SITES:
        info = dict(FLEET_SITES[rname])
        info['repo'] = rname
    else:
        crp = repo_root / '.claude/content-review-policy.json'
        dom = rname
        if crp.is_file():
            try:
                hosts = json.loads(crp.read_text(errors='ignore')).get('canonicalHosts') or []
                if hosts:
                    dom = str(hosts[0]).lower().removeprefix('www.')
            except Exception:
                pass
        by_dom = {v['domain']: (k, v) for k, v in FLEET_SITES.items()}
        if dom in by_dom:
            k, v = by_dom[dom]
            info = dict(v)
            info['repo'] = k
        else:
            info = {'repo': rname, 'domain': dom, 'base': f'https://{dom}', 'name': rname, 'ga4': None, 'vertical': 'general'}

    ga4_cfg = repo_root / '.claude/ga4-property.json'
    if ga4_cfg.is_file():
        try:
            pid = (json.loads(ga4_cfg.read_text(errors='ignore')).get('propertyId') or '').strip()
            if pid:
                info['ga4'] = pid
        except Exception:
            pass
    if os.environ.get('GA4_PROPERTY_ID'):
        info['ga4'] = os.environ['GA4_PROPERTY_ID'].strip()
    return info


def ssl_ctx():
    return ssl.create_default_context(cafile='/etc/ssl/cert.pem') if Path('/etc/ssl/cert.pem').is_file() else ssl.create_default_context()


def fetch_ga4_28d(property_id: str | None, limit: int = 50) -> tuple[dict[str, tuple[int, int]], int | None]:
    """Return ({clean_route: (active_users, rank)}, site_28d_users) via stdlib + openssl RS256."""
    if not property_id:
        return {}, None
    sa = None
    if os.environ.get('GOOGLE_REPORTING_SA_JSON'):
        try:
            sa = json.loads(os.environ['GOOGLE_REPORTING_SA_JSON'])
        except Exception:
            sa = None
    if not sa:
        for fp in (
            os.environ.get('GOOGLE_REPORTING_SA_FILE'),
            str(Path.home() / '.claude/secrets/gsc-service-account.json'),
        ):
            if fp and Path(fp).is_file():
                try:
                    sa = json.loads(Path(fp).read_text(errors='ignore'))
                    break
                except Exception:
                    pass
    if not sa or not sa.get('client_email') or not sa.get('private_key'):
        return {}, None

    try:
        now = int(dt.datetime.now(dt.timezone.utc).timestamp())
        b64u = lambda b: base64.urlsafe_b64encode(b).rstrip(b'=').decode('ascii')
        hdr = b64u(json.dumps({'alg': 'RS256', 'typ': 'JWT'}, separators=(',', ':')).encode())
        clm = b64u(json.dumps({
            'iss': sa['client_email'],
            'scope': 'https://www.googleapis.com/auth/analytics.readonly',
            'aud': 'https://oauth2.googleapis.com/token',
            'iat': now - 30,
            'exp': now + 3300,
        }, separators=(',', ':')).encode())
        signing_input = f'{hdr}.{clm}'.encode('ascii')
        with tempfile.NamedTemporaryFile('w', suffix='.pem', delete=False) as kf:
            kf.write(sa['private_key'])
            key_path = kf.name
        try:
            sig = subprocess.check_output(['openssl', 'dgst', '-sha256', '-sign', key_path], input=signing_input)
        finally:
            Path(key_path).unlink(missing_ok=True)
        assertion = f"{hdr}.{clm}.{b64u(sig)}"

        tok_req = urllib.request.Request(
            'https://oauth2.googleapis.com/token',
            data=urllib.parse.urlencode({
                'grant_type': 'urn:ietf:params:oauth:grant-type:jwt-bearer',
                'assertion': assertion,
            }).encode(),
            headers={'Content-Type': 'application/x-www-form-urlencoded'},
        )
        with urllib.request.urlopen(tok_req, timeout=12, context=ssl_ctx()) as tr:
            access_token = json.loads(tr.read().decode()).get('access_token')
        if not access_token:
            return {}, None

        rep_req = urllib.request.Request(
            f'https://analyticsdata.googleapis.com/v1beta/properties/{property_id}:runReport',
            data=json.dumps({
                'dateRanges': [{'startDate': '28daysAgo', 'endDate': 'today'}],
                'dimensions': [{'name': 'pagePath'}],
                'metrics': [{'name': 'activeUsers'}],
                'metricAggregations': ['TOTAL'],
                'orderBys': [{'metric': {'metricName': 'activeUsers'}, 'desc': True}],
                'limit': limit,
            }).encode(),
            headers={'Authorization': f'Bearer {access_token}', 'Content-Type': 'application/json'},
        )
        with urllib.request.urlopen(rep_req, timeout=15, context=ssl_ctx()) as rr:
            rep = json.loads(rr.read().decode())

        pages: dict[str, tuple[int, int]] = {}
        rank = 0
        sum_users = 0
        for row in (rep.get('rows') or []):
            raw_p = ((row.get('dimensionValues') or [{}])[0].get('value') or '').split('?')[0].strip()
            clean_p = normalize_route(raw_p)
            users = int(((row.get('metricValues') or [{}])[0].get('value') or '0') or 0)
            if not clean_p or users <= 0 or clean_p in pages:
                continue
            rank += 1
            sum_users += users
            pages[clean_p] = (users, rank)
        agg = int((((rep.get('totals') or [{}])[0].get('metricValues') or [{}])[0].get('value') or '0') or 0)
        site_users = agg if agg > 0 else (sum_users if sum_users > 0 else 0)
        return pages, site_users
    except Exception:
        return {}, None


def is_eligible_article_route(route: str) -> bool:
    clean = normalize_route(route)
    if not clean or clean == '/' or len(clean) < 5:
        return False
    if EXCLUDED_ROUTE_RE.search(clean) or TOOL_SLUG_RE.search(clean):
        return False
    return True


def _parse_md_frontmatter(text: str) -> dict[str, str]:
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n', text, re.S)
    if not m:
        return {}
    out: dict[str, str] = {}
    for ln in m.group(1).splitlines():
        if ':' not in ln:
            continue
        k, v = ln.split(':', 1)
        k = k.strip()
        v = v.strip().strip('\'"')
        if k and v and not v.startswith(('[', '{')):
            out[k] = v
    return out


def discover_site_articles(repo_root: Path, site_base: str, allow_network: bool = True) -> dict[str, dict]:
    """Discover real editorial articles across Astro, Next.js, and Python/Jinja repos."""
    articles: dict[str, dict] = {}

    def _add(route: str, title: str, pub_date: str = '') -> None:
        clean = normalize_route(route)
        if not is_eligible_article_route(clean) or not title:
            return
        clean_title = html_lib.unescape(re.sub(r'<[^>]+>', '', title)).strip()
        clean_title = re.sub(r'\s+', ' ', clean_title)
        if len(clean_title) < 6 or clean_title.lower().startswith(('404', 'page not found')):
            return
        slug = clean.strip('/').split('/')[-1]
        if clean not in articles:
            articles[clean] = {'route': clean, 'slug': slug, 'h1': clean_title, 'date': pub_date[:10] if pub_date else ''}

    # 1. Local Markdown / MDX collections
    for base_dir in (repo_root / 'src/content', repo_root / 'content', repo_root / 'posts'):
        if not base_dir.is_dir():
            continue
        for fp in sorted(base_dir.rglob('*')):
            if not fp.is_file() or fp.suffix not in ('.md', '.mdx') or fp.stem.startswith('_'):
                continue
            rel = fp.relative_to(base_dir)
            parts = list(rel.parts)
            parts[-1] = fp.stem
            if parts[-1] == 'index':
                parts = parts[:-1]
            if not parts:
                continue
            fm = _parse_md_frontmatter(fp.read_text(errors='ignore')[:3000])
            if str(fm.get('draft', '')).lower() == 'true':
                continue
            rt = fm.get('permalink') or fm.get('url') or fm.get('route') or ('/' + '/'.join(parts))
            # Astro collection folder `blog` or `posts` sometimes maps to root or `/<collection>/<slug>`
            title = fm.get('h1') or fm.get('title') or ''
            dt_str = fm.get('updatedDate') or fm.get('pubDate') or fm.get('publishedDate') or fm.get('date') or ''
            _add(rt, title, dt_str)

    # 2. Local JSON content files under data/ or src/data/
    for data_dir in (repo_root / 'data', repo_root / 'src/data'):
        if not data_dir.is_dir():
            continue
        for fp in sorted(data_dir.rglob('*.json')):
            if 'reader-surveys' in fp.name or 'entity-links' in fp.name or fp.stat().st_size > 2_000_000:
                continue
            try:
                doc = json.loads(fp.read_text(errors='ignore'))
            except Exception:
                continue
            items = doc if isinstance(doc, list) else ([doc] if isinstance(doc, dict) else [])
            for it in items:
                if not isinstance(it, dict):
                    continue
                rt = it.get('route') or it.get('path') or it.get('url') or ''
                if not rt and it.get('slug') and fp.parent.name not in ('data', 'src'):
                    rt = f"/{fp.parent.name}/{it['slug']}"
                title = it.get('h1') or it.get('title') or it.get('metaTitle') or ''
                dt_str = str(it.get('updatedDate') or it.get('publishedDate') or it.get('date') or '')
                _add(str(rt), str(title), dt_str)

    # 3. Live sitemap / homepage verification so dynamic Next.js / Flask / custom-routed Astro pages have verified live URLs
    if allow_network and site_base:
        live_urls: list[str] = []
        for sm in ('/sitemap.xml', '/sitemap-0.xml', '/sitemap-index.xml'):
            try:
                req = urllib.request.Request(site_base.rstrip('/') + sm, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=10, context=ssl_ctx()) as r:
                    xml_txt = r.read().decode('utf-8', errors='ignore')
                locs = re.findall(r'<loc>\s*(https?://[^<\s]+)\s*</loc>', xml_txt)
                subs = [u for u in locs if u.endswith('.xml')]
                pages = [u for u in locs if not u.endswith('.xml')]
                for sub in subs[:2]:
                    try:
                        sr = urllib.request.Request(sub, headers={'User-Agent': 'Mozilla/5.0'})
                        with urllib.request.urlopen(sr, timeout=10, context=ssl_ctx()) as r2:
                            pages.extend(re.findall(r'<loc>\s*(https?://[^<\s]+)\s*</loc>', r2.read().decode('utf-8', errors='ignore')))
                    except Exception:
                        pass
                if pages:
                    live_urls.extend(pages)
                    break
            except Exception:
                pass

        if not live_urls:
            try:
                req = urllib.request.Request(site_base.rstrip('/') + '/', headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=10, context=ssl_ctx()) as r:
                    home_html = r.read().decode('utf-8', errors='ignore')
                for href in re.findall(r'href="(/[^"#?]+)"', home_html):
                    live_urls.append(site_base.rstrip('/') + href)
            except Exception:
                pass

        if live_urls:
            live_paths = []
            for u in live_urls:
                p = normalize_route(re.sub(r'^https?://[^/]+', '', u) or '/')
                if is_eligible_article_route(p):
                    live_paths.append(p)
            live_set = set(live_paths)
            # Filter local articles to verified live paths when sitemap exists
            if live_set:
                verified_local = {k: v for k, v in articles.items() if k in live_set}
                if verified_local:
                    articles = verified_local
                else:
                    articles = {}
            # Hydrate top live paths if we need more article titles
            if len(articles) < 8:
                preferred = sorted(
                    dict.fromkeys(live_paths),
                    key=lambda p: (
                        0 if len(p.strip('/').split('/')) >= 2 else 1,
                        0 if any(seg in p for seg in ('/guides/', '/explainers/', '/blog/', '/planning/', '/assessment/', '/countries/', '/gear/', '/launch/', '/reviews/', '/prayers/', '/air/', '/diagnose/')) else 1,
                    ),
                )
                for p in preferred[:40]:
                    if p in articles and len(articles) >= 8:
                        break
                    try:
                        req = urllib.request.Request(site_base.rstrip('/') + p, headers={'User-Agent': 'Mozilla/5.0'})
                        with urllib.request.urlopen(req, timeout=10, context=ssl_ctx()) as resp:
                            if resp.status != 200:
                                continue
                            html = resp.read().decode('utf-8', errors='ignore')
                        if 'data-tool=' in html:
                            continue
                        h1_m = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.I | re.S)
                        if not h1_m:
                            continue
                        _add(p, h1_m.group(1), dt.date.today().isoformat())
                        if len(articles) >= 8:
                            break
                    except Exception:
                        continue

    return articles


def clean_subject(h1: str, slug: str) -> str:
    raw = re.sub(r'\s*\((?:Tested\s*)?202\d[^)]*\)', '', h1 or slug, flags=re.I)
    raw = re.split(r'\s*[:|—–?]\s*', raw)[0].strip()
    raw = re.sub(r'^(?:How\s+to\s+(?:Use|Fix|Get|Choose|Build|Plan|Run)|The\s+|A\s+|Best\s+|Top\s+|\d+\s+Best\s+)', '', raw, flags=re.I)
    raw = re.sub(r'\s+(?:Explained|Guide|Review|Checklist|Template\s+You\s+Can.*|in\s+202\d)$', '', raw, flags=re.I).strip()
    words = raw.split()
    if len(words) > 6:
        raw = ' '.join(words[:6])
    raw = re.sub(r'\s+(?:and|or|for|with|in|on|to|of|by|at|the|a|an)$', '', raw, flags=re.I).strip()
    return raw or slug.replace('-', ' ')


def vertical_templates(vertical: str, subject: str, h1: str) -> list[dict]:
    low = f'{vertical} {h1}'.lower()
    if vertical == 'education':
        return [
            {
                'suffix': 'prep-time',
                'question': f'When preparing {subject} for class, what takes the most time?',
                'resultsDescription': f'What educators report spending the most prep time on for {subject}.',
                'voteInstruction': 'Vote only if you teach or prepare classroom materials. Pick your biggest time sink. Otherwise, choose “Just show results”.',
                'limitNote': 'Responses reflect voluntary educator self-reports on this page, not all teachers.',
                'options': [
                    {'id': 'differentiation', 'label': 'Adapting for different grade or reading levels', 'icon': 'switch'},
                    {'id': 'grading-criteria', 'label': 'Writing clear expectations and grading criteria', 'icon': 'key'},
                    {'id': 'examples', 'label': 'Creating student-ready examples and handouts', 'icon': 'chat'},
                    {'id': 'standards', 'label': 'Aligning with curriculum standards and pacing', 'icon': 'clock'},
                ],
            },
            {
                'suffix': 'classroom-format',
                'question': f'How do you usually share {subject} with students?',
                'resultsDescription': f'The primary delivery format educators report using for {subject}.',
                'voteInstruction': 'Vote only if you use materials like this in a real classroom or tutoring setting. Otherwise, choose “Just show results”.',
                'limitNote': 'Delivery preferences are opt-in reader self-reports.',
                'options': [
                    {'id': 'printed', 'label': 'Printed paper handouts in class', 'icon': 'chat'},
                    {'id': 'google-lms', 'label': 'Google Classroom, Canvas, or school LMS', 'icon': 'switch'},
                    {'id': 'projected', 'label': 'Projected on the board for whole-class review', 'icon': 'clock'},
                    {'id': 'both', 'label': 'Both print and digital copies', 'icon': 'refresh'},
                ],
            },
        ]
    if vertical in ('travel-safety', 'latam-expat', 'travel-policy'):
        return [
            {
                'suffix': 'trip-stage',
                'question': f'Where are you in your trip planning as you research {subject}?',
                'resultsDescription': f'How readers researching {subject} describe their current travel stage.',
                'voteInstruction': 'Pick the stage that best matches your current trip plans. Otherwise, choose “Just show results”.',
                'limitNote': 'Responses describe voluntary traveler self-reports on this guide, not official travel volume or safety risk.',
                'options': [
                    {'id': 'booked', 'label': 'Flights or accommodations already booked', 'icon': 'key'},
                    {'id': 'comparing', 'label': 'Comparing destinations or neighborhoods before booking', 'icon': 'switch'},
                    {'id': 'on-ground', 'label': 'Currently traveling or living in the region', 'icon': 'chat'},
                    {'id': 'early-research', 'label': 'Early research for a future trip', 'icon': 'clock'},
                ],
            },
            {
                'suffix': 'top-concern',
                'question': f'What practical factor matters most in your decision around {subject}?',
                'resultsDescription': f'The top practical priority travelers report weighing for {subject}.',
                'voteInstruction': 'Vote if you are planning or taking a trip connected to this guide. Pick your top priority. Otherwise, choose “Just show results”.',
                'limitNote': 'Priorities reflect reader self-reports and do not replace official government advisories.',
                'options': [
                    {'id': 'neighborhood-safety', 'label': 'Neighborhood-by-neighborhood safety and transit', 'icon': 'key'},
                    {'id': 'entry-rules', 'label': 'Entry rules, documents, and border requirements', 'icon': 'chat'},
                    {'id': 'payments-connectivity', 'label': 'Cards, cash, SIMs, and day-to-day logistics', 'icon': 'switch'},
                    {'id': 'total-budget', 'label': 'Lodging quality and total trip budget', 'icon': 'clock'},
                ],
            },
        ]
    if vertical == 'cigars':
        return [
            {
                'suffix': 'cigar-priority',
                'question': f'What matters most to you when choosing {subject}?',
                'resultsDescription': f'What cigar readers report prioritizing when selecting {subject}.',
                'voteInstruction': 'Vote if you smoke, collect, or are shopping for these cigars. Pick your top priority. Otherwise, choose “Just show results”.',
                'limitNote': 'Reader preferences are voluntary adult self-reports on this review.',
                'options': [
                    {'id': 'draw-burn', 'label': 'Consistent construction, draw, and even burn', 'icon': 'key'},
                    {'id': 'wrapper-flavor', 'label': 'Wrapper leaf and flavor profile balance', 'icon': 'chat'},
                    {'id': 'stick-value', 'label': 'Per-stick value vs. special-occasion releases', 'icon': 'clock'},
                    {'id': 'humidor-aging', 'label': 'How well they rest and age in a home humidor', 'icon': 'refresh'},
                ],
            },
            {
                'suffix': 'humidor-frequency',
                'question': f'How do you usually buy {subject}?',
                'resultsDescription': f'How participating cigar readers typically purchase {subject}.',
                'voteInstruction': 'Pick the buying habit closest to yours. Otherwise, choose “Just show results”.',
                'limitNote': 'Voluntary reader self-reports on this guide.',
                'options': [
                    {'id': 'singles-fivepack', 'label': 'Singles or 5-packs to sample different vitolas', 'icon': 'switch'},
                    {'id': 'full-box', 'label': 'Full boxes to stock and age in my humidor', 'icon': 'key'},
                    {'id': 'brick-mortar', 'label': 'Local cigar lounge or brick-and-mortar shop', 'icon': 'chat'},
                    {'id': 'comparing-first', 'label': 'Researching before trying my first stick', 'icon': 'clock'},
                ],
            },
        ]
    if vertical == 'aviation':
        return [
            {
                'suffix': 'charter-priority',
                'question': f'What matters most to you when comparing {subject}?',
                'resultsDescription': f'The top factor private-aviation readers report weighing for {subject}.',
                'voteInstruction': 'Pick the factor most important to your flight or charter research. Otherwise, choose “Just show results”.',
                'limitNote': 'Voluntary reader research priorities; always verify Part 135 operator certificates directly.',
                'options': [
                    {'id': 'pricing-transparency', 'label': 'Transparent all-in hourly quotes and fee structure', 'icon': 'key'},
                    {'id': 'safety-vetting', 'label': 'ARGUS / Wyvern safety vetting and operator track record', 'icon': 'chat'},
                    {'id': 'availability', 'label': 'Peak-day aircraft availability and mechanical recovery', 'icon': 'clock'},
                    {'id': 'program-flexibility', 'label': 'On-demand charter vs. jet card commitment terms', 'icon': 'switch'},
                ],
            },
            {
                'suffix': 'flight-mission',
                'question': f'What type of trip brings you to research {subject}?',
                'resultsDescription': f'The trip profile readers report planning when researching {subject}.',
                'voteInstruction': 'Choose the mission profile closest to what you are comparing. Otherwise, choose “Just show results”.',
                'limitNote': 'Voluntary anonymous reader context only.',
                'options': [
                    {'id': 'occasional-charter', 'label': '1–3 ad-hoc trips per year (on-demand charter)', 'icon': 'chat'},
                    {'id': 'frequent-flyer', 'label': '10–25+ hours per year (comparing jet cards or brokers)', 'icon': 'switch'},
                    {'id': 'corporate-travel', 'label': 'Executive, corporate, or family travel logistics', 'icon': 'key'},
                    {'id': 'benchmarking', 'label': 'Benchmarking market rates and aircraft categories', 'icon': 'clock'},
                ],
            },
        ]
    if vertical == 'robotics-ai':
        return [
            {
                'suffix': 'robot-priority',
                'question': f'Which aspect of {subject} matters most for your home or shortlist?',
                'resultsDescription': f'What readers comparing {subject} report caring about most.',
                'voteInstruction': 'Pick the factor that carries the most weight in your comparison. Otherwise, choose “Just show results”.',
                'limitNote': 'Voluntary reader priorities on this guide, not controlled lab testing.',
                'options': [
                    {'id': 'cleaning-nav', 'label': 'Real-world cleaning, mopping, and obstacle avoidance', 'icon': 'key'},
                    {'id': 'price-upkeep', 'label': 'Street price, dock value, and consumable upkeep', 'icon': 'clock'},
                    {'id': 'home-fit', 'label': 'Thresholds, low-furniture clearance, and pet hair', 'icon': 'switch'},
                    {'id': 'brand-comparison', 'label': 'How it stacks up against rival flagship models', 'icon': 'chat'},
                ],
            },
            {
                'suffix': 'robot-stage',
                'question': f'Where are you in your decision on {subject}?',
                'resultsDescription': f'Where readers stand when researching {subject}.',
                'voteInstruction': 'Choose the option closest to your buying stage. Otherwise, choose “Just show results”.',
                'limitNote': 'Responses reflect opt-in reader self-selection.',
                'options': [
                    {'id': 'upgrading-bot', 'label': 'Upgrading from an older robot vacuum or mop', 'icon': 'refresh'},
                    {'id': 'first-bot', 'label': 'Shopping for my first automated cleaner', 'icon': 'chat'},
                    {'id': 'comparing-two', 'label': 'Narrowing down between two specific models', 'icon': 'switch'},
                    {'id': 'tracking-release', 'label': 'Tracking regional pricing and release availability', 'icon': 'clock'},
                ],
            },
        ]
    if vertical in ('packing-gear', 'fitness-rucking', 'grooming', 'parenting', 'indoor-air'):
        return [
            {
                'suffix': 'buying-factor',
                'question': f'What matters most to you when choosing or setting up {subject}?',
                'resultsDescription': f'The main decision factor readers report prioritizing for {subject}.',
                'voteInstruction': f'Vote only if you own, use, or are actively shopping for {subject}. Pick your top priority. Otherwise, choose “Just show results”.',
                'limitNote': 'Reader priorities are opt-in self-reports, not controlled product testing.',
                'options': [
                    {'id': 'durability', 'label': 'Build quality and long-term durability', 'icon': 'key'},
                    {'id': 'price-value', 'label': 'Upfront price and ongoing running cost', 'icon': 'clock'},
                    {'id': 'comfort-size', 'label': 'Size, weight, or everyday ease of use', 'icon': 'switch'},
                    {'id': 'proven-specs', 'label': 'Verified specs and real-world performance', 'icon': 'chat'},
                ],
            },
            {
                'suffix': 'current-setup',
                'question': f'Where are you right now with {subject}?',
                'resultsDescription': f'How readers on this guide describe their current experience with {subject}.',
                'voteInstruction': 'Choose the option closest to your current situation. Otherwise, choose “Just show results”.',
                'limitNote': 'Responses reflect voluntary reader self-selection on this article.',
                'options': [
                    {'id': 'upgrading', 'label': 'Replacing or upgrading an existing setup', 'icon': 'refresh'},
                    {'id': 'first-time', 'label': 'Buying or trying one for the first time', 'icon': 'chat'},
                    {'id': 'troubleshooting', 'label': 'Dialing in or troubleshooting what I already own', 'icon': 'key'},
                    {'id': 'comparing', 'label': 'Comparing options before deciding', 'icon': 'switch'},
                ],
            },
        ]
    if vertical == 'diy-repair':
        return [
            {
                'suffix': 'repair-stage',
                'question': f'Where are you right now with troubleshooting {subject}?',
                'resultsDescription': f'Where homeowners and DIY readers stand when checking {subject}.',
                'voteInstruction': 'Vote only if you are dealing with this issue right now or fixed it recently. Otherwise, choose “Just show results”.',
                'limitNote': 'Reader reports are descriptive only; always follow local electrical/plumbing codes and shut off power/water first.',
                'options': [
                    {'id': 'diagnosing', 'label': 'Diagnosing the cause before buying parts', 'icon': 'key'},
                    {'id': 'mid-repair', 'label': 'Already opened it up and testing a fix', 'icon': 'refresh'},
                    {'id': 'pro-quote', 'label': 'Deciding whether to DIY or call a licensed pro', 'icon': 'switch'},
                    {'id': 'resolved', 'label': 'Fixed it after checking the wiring or part', 'icon': 'chat'},
                ],
            },
            {
                'suffix': 'diy-hurdle',
                'question': f'What slowed you down most while working on {subject}?',
                'resultsDescription': f'The main sticking point DIY readers report on {subject}.',
                'voteInstruction': 'Pick the biggest hurdle you hit on this repair. Otherwise, choose “Just show results”.',
                'limitNote': 'Self-reported troubleshooting hurdles do not establish root-cause frequency across homes.',
                'options': [
                    {'id': 'identifying-part', 'label': 'Identifying the exact configuration or part', 'icon': 'key'},
                    {'id': 'tools-test', 'label': 'Testing safely with the right meter or tool', 'icon': 'clock'},
                    {'id': 'old-work', 'label': 'Older or non-standard previous installation', 'icon': 'pause'},
                    {'id': 'quick-fix', 'label': 'No major hurdle — straightforward once checked', 'icon': 'chat'},
                ],
            },
        ]
    if vertical in ('hoa', 'personal-finance', 'military-pay', 'crypto-finance', 'creators', 'industrial-policy'):
        return [
            {
                'suffix': 'decision-goal',
                'question': f'What brought you to check the numbers or rules on {subject} today?',
                'resultsDescription': f'Why readers report reviewing {subject} right now.',
                'voteInstruction': 'Pick the situation that best describes why you are checking this guide. Otherwise, choose “Just show results”.',
                'limitNote': 'Responses capture voluntary reader research context and are not financial, tax, or legal advice.',
                'options': [
                    {'id': 'active-decision', 'label': 'Making a near-term budget, filing, or allocation choice', 'icon': 'key'},
                    {'id': 'verifying-rules', 'label': 'Double-checking current rules, caps, or eligibility', 'icon': 'chat'},
                    {'id': 'comparing-options', 'label': 'Comparing two options side by side', 'icon': 'switch'},
                    {'id': 'planning-ahead', 'label': 'Planning ahead for the next 6–12 months', 'icon': 'clock'},
                ],
            },
            {
                'suffix': 'biggest-question',
                'question': f'Which part of {subject} is hardest to pin down cleanly?',
                'resultsDescription': f'The detail readers find hardest to verify around {subject}.',
                'voteInstruction': 'Vote if this topic applies to your own finances, organization, or work. Otherwise, choose “Just show results”.',
                'limitNote': 'Voluntary reader self-reports on this article only.',
                'options': [
                    {'id': 'hidden-costs', 'label': 'All-in fees, taxes, or hidden edge-case costs', 'icon': 'key'},
                    {'id': 'rule-exceptions', 'label': 'State, tier, or eligibility exceptions', 'icon': 'switch'},
                    {'id': 'timing', 'label': 'Deadlines, lockups, or payback timeline', 'icon': 'clock'},
                    {'id': 'benchmark', 'label': 'Knowing what a realistic baseline looks like', 'icon': 'dots'},
                ],
            },
        ]
    if vertical == 'medical-research':
        return [
            {
                'suffix': 'clinical-focus',
                'question': f'What information is most useful to you when reading about {subject}?',
                'resultsDescription': f'What readers say they look for first in evidence coverage of {subject}.',
                'voteInstruction': 'Pick the detail most useful to your health research today. Otherwise, choose “Just show results”.',
                'limitNote': 'Editorial reader-interest poll only. Does not collect personal health information and is not medical advice.',
                'options': [
                    {'id': 'clinical-trials', 'label': 'Published clinical study outcomes and biomarker data', 'icon': 'key'},
                    {'id': 'fda-guidelines', 'label': 'FDA approval status, diagnostic criteria, and costs', 'icon': 'switch'},
                    {'id': 'doctor-questions', 'label': 'Specific lab or treatment questions to ask a physician', 'icon': 'chat'},
                    {'id': 'plain-summary', 'label': 'Clear plain-English summary of what the evidence shows', 'icon': 'clock'},
                ],
            },
            {
                'suffix': 'reader-role',
                'question': f'In what context are you reading our evidence review on {subject}?',
                'resultsDescription': f'How readers describe their research context on {subject}.',
                'voteInstruction': 'Choose the option that best matches your reading context. Otherwise, choose “Just show results”.',
                'limitNote': 'Voluntary anonymous reader context only.',
                'options': [
                    {'id': 'personal-learning', 'label': 'Personal or family background reading', 'icon': 'chat'},
                    {'id': 'preparing-visit', 'label': 'Preparing questions ahead of a doctor appointment', 'icon': 'clock'},
                    {'id': 'fact-checking', 'label': 'Fact-checking claims seen online or in the news', 'icon': 'refresh'},
                    {'id': 'clinical-pro', 'label': 'Healthcare, research, or industry tracking', 'icon': 'key'},
                ],
            },
        ]
    if vertical == 'policy-legal':
        return [
            {
                'suffix': 'research-focus',
                'question': f'What information is most useful to you when reading about {subject}?',
                'resultsDescription': f'What readers say they look for first in coverage of {subject}.',
                'voteInstruction': 'Pick the coverage detail most useful to your research today. Otherwise, choose “Just show results”.',
                'limitNote': 'Editorial reader-interest poll only. Does not collect personal health or legal records and is not clinical or legal advice.',
                'options': [
                    {'id': 'primary-evidence', 'label': 'Primary study results, filings, or statutory text', 'icon': 'key'},
                    {'id': 'status-rules', 'label': 'Current regulatory or jurisdictional status', 'icon': 'switch'},
                    {'id': 'questions-to-ask', 'label': 'Verification questions to ask a qualified professional', 'icon': 'chat'},
                    {'id': 'plain-summary', 'label': 'Clear plain-English summary of key takeaways', 'icon': 'clock'},
                ],
            },
            {
                'suffix': 'reader-role',
                'question': f'In what context are you reading our analysis of {subject}?',
                'resultsDescription': f'How readers describe their research context on {subject}.',
                'voteInstruction': 'Choose the option that best matches your reading context. Otherwise, choose “Just show results”.',
                'limitNote': 'Voluntary anonymous reader context only.',
                'options': [
                    {'id': 'general-learning', 'label': 'General personal research and background reading', 'icon': 'chat'},
                    {'id': 'professional', 'label': 'Professional, academic, or industry tracking', 'icon': 'key'},
                    {'id': 'comparing-sources', 'label': 'Cross-checking claims seen in news or social media', 'icon': 'refresh'},
                    {'id': 'preparing-questions', 'label': 'Preparing questions before a formal consultation', 'icon': 'clock'},
                ],
            },
        ]
    if vertical == 'prayer':
        return [
            {
                'suffix': 'prayer-moment',
                'question': 'How are you using this prayer today?',
                'resultsDescription': 'How readers share they are using this prayer in their day.',
                'voteInstruction': 'Share how you are reading today if you would like, or choose “Just show results”.',
                'limitNote': 'Voluntary anonymous reader reflection poll; no personal information is collected.',
                'options': [
                    {'id': 'personal-quiet', 'label': 'Personal quiet time or daily reflection', 'icon': 'chat'},
                    {'id': 'loved-one', 'label': 'Praying for a family member or friend', 'icon': 'key'},
                    {'id': 'card-message', 'label': 'Sharing encouragement in a card or message', 'icon': 'switch'},
                    {'id': 'group-service', 'label': 'Small group, church, or family gathering', 'icon': 'clock'},
                ],
            },
            {
                'suffix': 'prayer-length',
                'question': 'Which prayer format helps you most when you visit this page?',
                'resultsDescription': 'The prayer format readers say helps them most.',
                'voteInstruction': 'Choose the format you find most helpful, or choose “Just show results”.',
                'limitNote': 'Voluntary reader preference poll.',
                'options': [
                    {'id': 'short-memorize', 'label': 'A short prayer I can hold in mind all day', 'icon': 'clock'},
                    {'id': 'full-scripture', 'label': 'A fuller prayer paired with Scripture verses', 'icon': 'chat'},
                    {'id': 'situational', 'label': 'Words tailored to a specific life moment', 'icon': 'key'},
                    {'id': 'printable', 'label': 'Something easy to copy or share with someone', 'icon': 'switch'},
                ],
            },
        ]
    if vertical in ('books', 'party-games', 'relationships', 'sports'):
        return [
            {
                'suffix': 'reader-goal',
                'question': f'What are you hoping to decide from this guide on {subject}?',
                'resultsDescription': f'What readers report looking to decide from {subject}.',
                'voteInstruction': 'Pick the option closest to what brought you to this page today. Otherwise, choose “Just show results”.',
                'limitNote': 'Voluntary reader poll collected on this article.',
                'options': [
                    {'id': 'next-pick', 'label': 'Picking the right option to try next', 'icon': 'chat'},
                    {'id': 'group-fit', 'label': 'Checking what works best for my specific situation', 'icon': 'switch'},
                    {'id': 'quick-rules', 'label': 'Getting clear rules, steps, or examples fast', 'icon': 'clock'},
                    {'id': 'comparing', 'label': 'Comparing a few contenders before committing', 'icon': 'key'},
                ],
            },
            {
                'suffix': 'experience-level',
                'question': f'How familiar were you with {subject} before reading today?',
                'resultsDescription': f'Reader familiarity levels reported on {subject}.',
                'voteInstruction': 'Choose one answer to see how other readers responded, or choose “Just show results”.',
                'limitNote': 'Opt-in reader self-reports.',
                'options': [
                    {'id': 'brand-new', 'label': 'Brand new — learning the basics today', 'icon': 'chat'},
                    {'id': 'some-exp', 'label': 'Tried it once or twice and want sharper tips', 'icon': 'refresh'},
                    {'id': 'regular', 'label': 'Regular — looking for fresh ideas or edge cases', 'icon': 'key'},
                    {'id': 'sharing', 'label': 'Checking to share or organize with others', 'icon': 'switch'},
                ],
            },
        ]
    # space, aviation, defense, robotics-ai, ai-impact, general
    return [
        {
            'suffix': 'key-angle',
            'question': f'Which aspect of {subject} are you tracking most closely?',
            'resultsDescription': f'The primary angle readers report tracking on {subject}.',
            'voteInstruction': 'Pick the angle most relevant to why you are reading this analysis. Otherwise, choose “Just show results”.',
            'limitNote': 'Responses reflect voluntary reader interest on this article, not industry-wide consensus.',
            'options': [
                {'id': 'specs-capability', 'label': 'Real-world specs, performance, and technical limits', 'icon': 'key'},
                {'id': 'cost-economics', 'label': 'Unit economics, contract value, or pricing', 'icon': 'clock'},
                {'id': 'timeline-rollout', 'label': 'Deployment timeline and operational readiness', 'icon': 'switch'},
                {'id': 'competitive-shift', 'label': 'How it shifts the broader competitive landscape', 'icon': 'chat'},
            ],
        },
        {
            'suffix': 'reader-context',
            'question': f'What best describes why you are researching {subject}?',
            'resultsDescription': f'How readers describe their interest in {subject}.',
            'voteInstruction': 'Pick the option that best matches your reading context. Otherwise, choose “Just show results”.',
            'limitNote': 'Opt-in voluntary reader self-reports.',
            'options': [
                {'id': 'hands-on-eval', 'label': 'Evaluating tools, hardware, or vendors for real use', 'icon': 'key'},
                {'id': 'industry-watch', 'label': 'Tracking sector launches and technical milestones', 'icon': 'chat'},
                {'id': 'fact-check', 'label': 'Verifying primary numbers behind a recent headline', 'icon': 'refresh'},
                {'id': 'background', 'label': 'Building background knowledge on the topic', 'icon': 'clock'},
            ],
        },
    ]


def extract_topic_tags(site_info: dict, route: str, h1: str) -> list[str]:
    stop = {'the', 'and', 'for', 'with', 'how', 'what', 'when', 'why', 'who', 'best', 'top', 'guide', 'explained', 'review', '2025', '2026', '2027', 'you', 'can', 'are'}
    toks = [w for w in re.split(r'[^a-z0-9]+', f"{route} {h1}".lower()) if len(w) >= 3 and w not in stop]
    out: list[str] = []
    for t in [site_info.get('vertical') or '', *toks]:
        if t and t not in out:
            out.append(t)
        if len(out) >= 5:
            break
    return out or ['reader-poll']


def compile_campaign(
    site_info: dict,
    article: dict,
    target: int,
    next_version: int,
    prior_questions: list[str],
    existing_ids: set[str],
    year_month: str = '',
) -> dict:
    ym = year_month or dt.date.today().strftime('%Y-%m')
    subject = clean_subject(article['h1'], article['slug'])
    templates = vertical_templates(site_info.get('vertical') or 'general', subject, article['h1'])
    norm_prior = {q.strip().lower() for q in prior_questions}
    chosen = templates[(next_version - 1) % len(templates)]
    if chosen['question'].strip().lower() in norm_prior:
        for alt in templates:
            if alt['question'].strip().lower() not in norm_prior:
                chosen = alt
                break

    site_prefix = re.sub(r'[^a-z0-9]+', '-', site_info['repo'].lower()).strip('-')[:18]
    slug_tok = re.sub(r'[^a-z0-9-]+', '-', article['slug'].lower()).strip('-')[:32].rstrip('-') or 'article'
    ver = next_version
    cid = f"{site_prefix}-{slug_tok}-{chosen['suffix']}-{ym}-v{ver}"
    while cid in existing_ids:
        ver += 1
        cid = f"{site_prefix}-{slug_tok}-{chosen['suffix']}-{ym}-v{ver}"

    route = normalize_route(article['route'])
    p1 = f"Readers opt into this poll at {route}. {chosen['voteInstruction']} Viewing results without voting never submits a response."
    p2 = f"Voting closes automatically after {target} eligible responses. This voluntary sample does not represent all readers or users. {chosen['limitNote']}"
    method_paragraphs = [p1, p2, PARTICIPANT_PRIVACY]

    return {
        'id': cid,
        'version': ver,
        'sourceRoute': route,
        'topicTags': extract_topic_tags(site_info, route, article['h1']),
        'candidateRoutes': [route],
        'title': chosen['question'],
        'question': chosen['question'],
        'resultsDescription': chosen['resultsDescription'],
        'voteInstruction': chosen['voteInstruction'],
        'methodParagraphs': method_paragraphs,
        'eligibilityQuestion': '',
        'qualifiers': [{'id': 'participant', 'label': 'This poll applies to me', 'eligible': True}],
        'options': chosen['options'],
        'target': target,
        'methodology': ' '.join(method_paragraphs),
    }


def fetch_supabase_states(supa_url: str, supa_key: str) -> list[dict]:
    if not supa_url or not supa_key:
        return []
    states: list[dict] = []
    offset = 0
    while True:
        req = urllib.request.Request(
            f"{supa_url.rstrip('/')}/rest/v1/reader_survey_state?select=id,revision,state&order=id&limit=100&offset={offset}",
            headers={'apikey': supa_key, 'Authorization': f'Bearer {supa_key}', 'Accept': 'application/json'},
        )
        with urllib.request.urlopen(req, timeout=15, context=ssl_ctx()) as resp:
            rows = json.loads(resp.read().decode('utf-8', errors='ignore'))
        if not isinstance(rows, list):
            break
        for row in rows:
            if isinstance(row, dict) and isinstance(row.get('state'), dict):
                states.append(row['state'])
        if len(rows) < 100:
            break
        offset += 100
    return states


def seed_supabase_campaigns(supa_url: str, supa_key: str, site_info: dict, campaigns: list[dict]) -> list[str]:
    if not supa_url or not supa_key or not campaigns:
        return []
    seeded: list[str] = []
    now_iso = dt.datetime.now(dt.timezone.utc).isoformat().replace('+00:00', 'Z')
    for c in campaigns:
        st = {
            'dataset': 'research',
            'siteDomain': site_info['domain'],
            'siteName': site_info['name'],
            'campaignId': c['id'],
            'definitionSha256': sha256_canonical(c),
            'campaignDefinition': c,
            'revision': 0,
            'openedAt': now_iso,
            'closedAt': None,
            'responses': [],
            'log': [],
            'enrichmentQueue': [],
            'rateLimits': {},
        }
        req = urllib.request.Request(
            f"{supa_url.rstrip('/')}/rest/v1/reader_survey_state?on_conflict=id",
            data=json.dumps({'id': c['id'], 'revision': 0, 'state': st}).encode('utf-8'),
            method='POST',
            headers={
                'apikey': supa_key,
                'Authorization': f'Bearer {supa_key}',
                'Content-Type': 'application/json',
                'Prefer': 'resolution=ignore-duplicates,return=representation',
            },
        )
        with urllib.request.urlopen(req, timeout=15, context=ssl_ctx()) as resp:
            rows = json.loads(resp.read().decode('utf-8', errors='ignore') or '[]')
            if isinstance(rows, list) and rows:
                seeded.append(c['id'])
    return seeded


def sync_closed_for_site(repo_root: Path, site_domain: str, all_states: list[dict], dry_run: bool = False) -> dict:
    reg_path = repo_root / 'data/research/reader-surveys.json'
    existing = {'schemaVersion': 1, 'results': []}
    if reg_path.is_file():
        try:
            existing = json.loads(reg_path.read_text(errors='ignore'))
        except Exception:
            pass
    by_id: dict[str, dict] = {
        str(e['result']['id']): e
        for e in (existing.get('results') or [])
        if isinstance(e, dict) and isinstance(e.get('result'), dict) and verify_result(e['result'])
    }
    newly_added: list[str] = []
    for st in all_states:
        if st.get('dataset') != 'research' or not st.get('closedAt'):
            continue
        cid = str(st.get('campaignId') or '')
        if not cid or cid.lower().startswith('reader-survey-qa-'):
            continue
        st_dom = str(st.get('siteDomain') or 'layer3labs.io').lower().removeprefix('www.')
        if st_dom != site_domain:
            continue
        resp_hash = sha256_canonical(st.get('responses') or [])
        for res in (st.get('log') or []):
            if not isinstance(res, dict) or res.get('campaignId') != cid:
                continue
            if not verify_result(res) or res.get('responsesSha256') != resp_hash:
                continue
            rid = str(res['id'])
            if rid in by_id:
                continue
            routes = list(dict.fromkeys([
                normalize_route(r)
                for r in [res.get('sourceRoute'), *(res.get('candidateRoutes') or [])]
                if normalize_route(r)
            ]))
            if not routes:
                continue
            rationales = {
                rt: f"Voluntary reader poll on {site_domain}{rt} (n={res['usableResponses']}, {res['openedAt'][:10]} to {res['closedAt'][:10]}). Descriptive self-report reuse only."
                for rt in routes
            }
            by_id[rid] = {
                'result': res,
                'approval': {
                    'resultId': rid,
                    'snapshotSha256': res['snapshotSha256'],
                    'status': 'pass',
                    'reviewer': 'auto-closure-integrity-gate',
                    'createdBy': 'reader-survey-collector',
                    'reviewedAt': res['closedAt'],
                    'approvedRoutes': routes,
                    'routeRationales': rationales,
                    'artifact': f"auto-closed:{rid}:{res['snapshotSha256'][:12]}",
                },
            }
            newly_added.append(rid)

    if (newly_added or not reg_path.is_file()) and not dry_run:
        reg_path.parent.mkdir(parents=True, exist_ok=True)
        reg_path.write_text(json.dumps({'schemaVersion': 1, 'results': list(by_id.values())}, indent=2, ensure_ascii=False) + '\n')

    return {'totalClosedApproved': len(by_id), 'newlyAdded': newly_added}


def run_for_repo(
    repo_root: Path,
    max_new: int = 2,
    dry_run: bool = False,
    explicit_route: str = '',
    allow_network: bool = True,
) -> dict:
    repo_root = repo_root.resolve()
    site_info = resolve_site_info(repo_root)
    supa_url, supa_key = load_env_credentials(repo_root)
    all_states = fetch_supabase_states(supa_url, supa_key) if (allow_network and supa_url and supa_key) else []

    sync_res = sync_closed_for_site(repo_root, site_info['domain'], all_states, dry_run=dry_run)

    auto_path = repo_root / 'data/reader-surveys-auto.json'
    current_auto: list[dict] = []
    if auto_path.is_file():
        try:
            current_auto = json.loads(auto_path.read_text(errors='ignore'))
        except Exception:
            current_auto = []

    site_states_by_id = {
        str(st.get('campaignId')): st
        for st in all_states
        if str(st.get('siteDomain') or 'layer3labs.io').lower().removeprefix('www.') == site_info['domain']
    }
    existing_ids = {str(c.get('id')) for c in current_auto if isinstance(c, dict)} | {
        str(st.get('campaignId')) for st in all_states if st.get('campaignId')
    }

    ga4_pages, site_28d_users = fetch_ga4_28d(site_info.get('ga4')) if allow_network else ({}, None)
    articles = discover_site_articles(repo_root, site_info['base'], allow_network=allow_network)

    if explicit_route:
        clean_exp = normalize_route(explicit_route)
        if clean_exp not in articles:
            articles[clean_exp] = {'route': clean_exp, 'slug': clean_exp.strip('/').split('/')[-1], 'h1': clean_exp.strip('/').split('/')[-1].replace('-', ' ').title(), 'date': dt.date.today().isoformat()}

    def _route_status(rt: str) -> tuple[bool, str, int, list[str]]:
        defs = [c for c in current_auto if normalize_route(c.get('sourceRoute') or '') == rt]
        if not defs:
            return True, 'unpolled', 1, []
        for d in defs:
            st = site_states_by_id.get(str(d.get('id')))
            if not st or not st.get('closedAt'):
                return False, 'open-collecting', len(defs) + 1, [str(x.get('question') or '') for x in defs]
        return True, 'rotation', len(defs) + 1, [str(x.get('question') or '') for x in defs]

    candidates: list[tuple[str, dict, int | None, int, list[str]]] = []
    seen: set[str] = set()

    if explicit_route:
        rt = normalize_route(explicit_route)
        ok, kind, ver, priors = _route_status(rt)
        if ok and rt in articles:
            p_users = ga4_pages.get(rt, (None, None))[0]
            candidates.append((kind, articles[rt], p_users, ver, priors))
            seen.add(rt)

    # 1. Closed-poll rotations first
    for d in current_auto:
        rt = normalize_route(d.get('sourceRoute') or '')
        if not rt or rt in seen or rt not in articles:
            continue
        ok, kind, ver, priors = _route_status(rt)
        if ok and kind == 'rotation':
            p_users = ga4_pages.get(rt, (None, None))[0]
            candidates.append(('rotation', articles[rt], p_users, ver, priors))
            seen.add(rt)

    # 2. GA4 Top Pages
    for rt, (users, _rk) in sorted(ga4_pages.items(), key=lambda kv: kv[1][1]):
        if rt in seen or rt not in articles:
            continue
        ok, kind, ver, priors = _route_status(rt)
        if ok:
            candidates.append(('top-page', articles[rt], users, ver, priors))
            seen.add(rt)

    # 3. Fresh Trends / Recently Published Editorial Articles
    for rt, art in sorted(articles.items(), key=lambda kv: (kv[1].get('date') or '', len(kv[0])), reverse=True):
        if rt in seen:
            continue
        ok, kind, ver, priors = _route_status(rt)
        if ok:
            p_users = ga4_pages.get(rt, (None, None))[0]
            candidates.append(('trend', art, p_users, ver, priors))
            seen.add(rt)

    chosen = candidates[:max(0, max_new)]
    created: list[dict] = []
    compiled_list: list[dict] = []
    for source_kind, art, p_users, ver, priors in chosen:
        target = choose_target_for_traffic(p_users, site_28d_users)
        camp = compile_campaign(site_info, art, target, ver, priors, existing_ids)
        existing_ids.add(camp['id'])
        compiled_list.append(camp)
        created.append({
            'id': camp['id'],
            'sourceRoute': camp['sourceRoute'],
            'sourceKind': source_kind,
            'ga4Page28dUsers': p_users,
            'target': camp['target'],
            'question': camp['question'],
        })

    seeded_ids: list[str] = []
    if compiled_list and not dry_run:
        auto_path.parent.mkdir(parents=True, exist_ok=True)
        auto_path.write_text(json.dumps([*current_auto, *compiled_list], indent=2, ensure_ascii=False) + '\n')
        if allow_network and supa_url and supa_key:
            seeded_ids = seed_supabase_campaigns(supa_url, supa_key, site_info, compiled_list)

    return {
        'repo': site_info['repo'],
        'domain': site_info['domain'],
        'site28dUsers': site_28d_users,
        'dryRun': dry_run,
        'syncSummary': sync_res,
        'created': created,
        'seededIds': seeded_ids,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description='Universal Fleet Reader Survey Auto-Manager')
    ap.add_argument('--repo-root', default='.', help='Target repository root path')
    ap.add_argument('--max-new', type=int, default=2, help='Maximum new/rotated polls to create')
    ap.add_argument('--route', default='', help='Optional explicit article route to prioritize')
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    res = run_for_repo(Path(args.repo_root), max_new=args.max_new, dry_run=args.dry_run, explicit_route=args.route)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
