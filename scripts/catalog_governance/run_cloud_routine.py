#!/usr/bin/env python3
"""Zero-bloat cloud routine runner for Autonomous Catalog Governance & Watchdog.

Designed so the Claude cloud session executes in <=5 small Bash calls with:
  - ZERO large file reads into LLM context
  - ZERO subagent spawns
  - ZERO secret echoes to stdout/stderr or git working tree
  - Strict separation of (1) local execution, (2) explicit-path git staging + deploy, and
    (3) central `/api/routine-run` report submission per `automatic-owner-report-v1`.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import traceback
import urllib.request
from pathlib import Path
from typing import Any, Dict, List

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TMP_SUMMARY = Path("/tmp/catalog-governance-run-summary.json")
TMP_START_JSON = Path("/tmp/catalog-governance-start.json")

_SECRET_PATTERNS = (
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\beyJ[A-Za-z0-9_.-]{20,}\b"),
    re.compile(r"\brnd_[A-Za-z0-9]{10,}\b"),
    re.compile(r"\bri_[A-Za-z0-9_-]{10,}\b"),
    re.compile(r"\bre_[A-Za-z0-9_-]{10,}\b"),
)


def _redact_secrets(text: str) -> str:
    out = str(text or "")
    for pat in _SECRET_PATTERNS:
        out = pat.sub("[REDACTED]", out)
    return out


def _record_failure(
    mode: str,
    reason: str,
    details_extra: str = "",
    run_id: str = "",
    site_cfg: Dict[str, Any] | None = None,
) -> Dict[str, Any]:
    """Persist a sanitized `status=failure` summary so `submit-report` ALWAYS fires
    `/api/routine-run`'s immediate loud failure alert email (`loud_alert_sent: true`)."""
    cfg = site_cfg or json.loads((HERE / "site.json").read_text(encoding="utf-8"))
    existing = {}
    if TMP_SUMMARY.exists():
        try:
            existing = json.loads(TMP_SUMMARY.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    clean_reason = _redact_secrets(reason).strip()[:300]
    clean_extra = _redact_secrets(details_extra).strip()[:3000]
    resolved_mode = existing.get("mode") or mode or "clean"
    resolved_run_id = _detect_run_id(run_id or existing.get("run_id") or "")

    prev_md = str(existing.get("details_md") or "").strip()
    fail_block = f"## Routine Failure Alert\n\n- **Error:** {clean_reason}\n"
    if clean_extra:
        fail_block += f"\n```\n{clean_extra}\n```\n"
    combined_md = f"{fail_block}\n{prev_md}".strip() + "\n"

    payload: Dict[str, Any] = {
        **existing,
        "status": "failure",
        "did_mutate": bool(existing.get("did_mutate", False)),
        "site": existing.get("site") or cfg["site"],
        "project": existing.get("project") or cfg.get("site_key", "Layer3Labs"),
        "repo": existing.get("repo") or cfg.get("repo", "jht243/layer3labs"),
        "run_id": resolved_run_id,
        "mode": resolved_mode,
        "summary_line": f"ERROR: {clean_reason}",
        "details_md": combined_md,
    }
    TMP_SUMMARY.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload


def _detect_run_id(explicit: str = "") -> str:
    if explicit and explicit.strip():
        return explicit.strip()
    for start_path in (TMP_START_JSON, Path("/tmp/start.json")):
        if start_path.exists():
            try:
                raw = start_path.read_text(encoding="utf-8", errors="ignore")
                start_i = raw.find("{")
                if start_i >= 0:
                    doc = json.loads(raw[start_i:])
                    rid = str(doc.get("runId") or "").strip()
                    if rid:
                        return rid
            except Exception:
                pass
    try:
        br = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=str(ROOT), text=True
        ).strip()
        if br and br != "HEAD":
            return br
    except Exception:
        pass
    return "unassigned"


def cmd_execute(args: argparse.Namespace) -> int:
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    from engine import run_pipeline
    from shields import DataHealthFreeze

    site_cfg = json.loads((HERE / "site.json").read_text(encoding="utf-8"))
    apply_changes = bool(args.apply and not args.dry_run)

    run_id = _detect_run_id(args.run_id)
    try:
        res = run_pipeline(
            ROOT,
            mode=args.mode,
            apply_changes=apply_changes,
            upload_admin=bool(args.upload_admin),
        )
    except DataHealthFreeze as freeze:
        clean_freeze = _redact_secrets(str(freeze))
        payload = {
            "status": "failure",
            "did_mutate": False,
            "freeze": clean_freeze,
            "site": site_cfg["site"],
            "project": site_cfg.get("site_key", "Layer3Labs"),
            "repo": site_cfg.get("repo", ""),
            "run_id": run_id,
            "mode": args.mode,
            "changed_files": [],
            "affected_urls": [],
            "merges_done": [],
            "quarantines_done": [],
            "reversals_done": [],
            "summary_line": f"Data-health freeze (0 pages touched — alert): {clean_freeze}",
            "details_md": f"## Catalog Governance — Data-Health Freeze (Failure Alert)\n\n- **0 pages touched (failed closed safely).**\n- **Reason:** {clean_freeze}\n",
        }
        TMP_SUMMARY.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(f"STATUS=failure FREEZE={clean_freeze}")
        return 0
    except Exception as exc:
        _record_failure(args.mode, f"execute crashed: {exc}", traceback.format_exc(), run_id=run_id, site_cfg=site_cfg)
        print(f"STATUS=failure ERROR={_redact_secrets(str(exc))}", file=sys.stderr)
        return 1

    clean = res.get("clean") or {}
    if clean.get("status") == "aborted_by_mechanical_gate":
        errs = "; ".join(clean.get("errors") or [])[:500]
        _record_failure(
            args.mode,
            "Mechanical safety gate aborted cleanup batch (all edits rolled back)",
            errs,
            run_id=run_id,
            site_cfg=site_cfg,
        )
        print(f"STATUS=failure MECHANICAL_GATE={errs}", file=sys.stderr)
        return 2
    watchdog = res.get("watchdog") or {}
    merges_done = clean.get("merges_executed") or []
    quars_done = clean.get("quarantines_executed") or []
    reversals_done = watchdog.get("reversals") or []
    graduated_done = watchdog.get("graduated") or []
    auto_healed = watchdog.get("auto_healed") or {}
    healed_links = int(auto_healed.get("links_rewired") or 0)
    healed_redirects = int(auto_healed.get("redirects_flattened") or 0)
    healed_sitemaps = int(auto_healed.get("sitemaps_purged") or 0)
    self_heals_total = healed_links + healed_redirects + healed_sitemaps
    kill_switch_changed = bool(watchdog.get("kill_switch_changed"))
    merges_preview = res.get("merges") or []

    # Verify changed TS files parse cleanly via repo's zero-dep check_data_files.mjs
    git_diff = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    dirty_paths: List[str] = []
    for line in (git_diff.stdout or "").splitlines():
        if len(line) > 3:
            p = line[3:].strip().strip('"')
            if " -> " in p:
                p = p.split(" -> ", 1)[1]
            dirty_paths.append(p)

    allowed_dirty = [
        p for p in dirty_paths
        if p.startswith((
            "data/",
            "src/",
            "content/",
            "public/sitemap",
            "public/robots.txt",
            "reports/catalog-governance/",
            "reports/seo-research/raw/PLAN.json",
        ))
    ]
    site_dirty = [p for p in allowed_dirty if not p.startswith("reports/catalog-governance/")]
    ts_dirty = [p for p in site_dirty if p.startswith(("data/", "src/data/")) and p.endswith(".ts")]
    if apply_changes and ts_dirty and (ROOT / "scripts" / "check_data_files.mjs").exists():
        chk = subprocess.run(
            ["node", "scripts/check_data_files.mjs", *ts_dirty],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        if chk.returncode != 0:
            subprocess.run(["git", "checkout", "--", *allowed_dirty], cwd=str(ROOT), check=False)
            subprocess.run(["git", "clean", "-fd", "--", "reports/catalog-governance"], cwd=str(ROOT), check=False)
            err_detail = f"{chk.stdout}\n{chk.stderr}".strip()
            _record_failure(
                args.mode,
                "Data file validation (check_data_files.mjs) failed — edits rolled back",
                err_detail,
                run_id=run_id,
                site_cfg=site_cfg,
            )
            print(f"ERROR: check_data_files.mjs failed:\n{err_detail}", file=sys.stderr)
            return 2

    val_cmd = site_cfg.get("validation_cmd")
    if apply_changes and site_dirty and val_cmd:
        v_chk = subprocess.run(list(val_cmd), cwd=str(ROOT), capture_output=True, text=True)
        if v_chk.returncode != 0:
            subprocess.run(["git", "checkout", "--", *allowed_dirty], cwd=str(ROOT), check=False)
            subprocess.run(["git", "clean", "-fd", "--", "reports/catalog-governance"], cwd=str(ROOT), check=False)
            err_detail = f"{v_chk.stdout}\n{v_chk.stderr}".strip()
            _record_failure(
                args.mode,
                f"Site validation ({' '.join(val_cmd)}) failed — edits rolled back",
                err_detail,
                run_id=run_id,
                site_cfg=site_cfg,
            )
            print(f"ERROR: validation_cmd failed:\n{err_detail}", file=sys.stderr)
            return 2

    base_url = str(site_cfg["base_url"]).rstrip("/")
    affected_urls: List[str] = []
    for m in merges_done:
        affected_urls.append(f"{base_url}{m['winner']}")
    for rv in reversals_done:
        for k in ("winner", "loser", "route"):
            if isinstance(rv, dict) and rv.get(k):
                affected_urls.append(f"{base_url}{rv[k]}")

    did_mutate = bool(
        apply_changes
        and (
            merges_done
            or quars_done
            or reversals_done
            or graduated_done
            or self_heals_total > 0
            or kill_switch_changed
        )
    )
    if did_mutate:
        parts = []
        if merges_done or quars_done:
            parts.append(
                f"Merged {len(merges_done)} duplicate pairs, quarantined {len(quars_done)} dead pages, "
                f"rewired {clean.get('links_rewired', 0)} internal links"
            )
        if reversals_done:
            parts.append(f"auto-reversed {len(reversals_done)} harmful cleanup(s)")
        if self_heals_total > 0:
            parts.append(
                f"auto-healed {healed_links} link(s), {healed_redirects} redirect(s), {healed_sitemaps} sitemap entry(ies)"
            )
        if graduated_done:
            parts.append(f"graduated {len(graduated_done)} verified cleanup(s)")
        if kill_switch_changed:
            parts.append("auto-paused kill-switch")
        summary_line = "; ".join(parts) + "."
        run_status = "failure" if kill_switch_changed else "success"
    else:
        summary_line = (
            f"No live page edits ({len(merges_preview)} merge pairs queued, "
            f"{len(watchdog.get('in_testing') or [])} in 28d testing, {len(reversals_done)} reversals)."
        )
        run_status = "no-op"

    payload = {
        "status": run_status,
        "did_mutate": did_mutate,
        "site": site_cfg["site"],
        "project": site_cfg.get("site_key", "Layer3Labs"),
        "repo": site_cfg.get("repo", "jht243/layer3labs"),
        "run_id": run_id,
        "mode": args.mode,
        "changed_files": sorted(set(allowed_dirty)),
        "affected_urls": sorted(set(affected_urls)),
        "merges_done": [
            {
                "loser": m["loser"],
                "winner": m["winner"],
                "rescued": m.get("rescued_sections_count", 0),
                "links": len(m.get("link_swaps") or []),
            }
            for m in merges_done
        ],
        "merges_preview_top10": [{"loser": m["loser"], "winner": m["winner"]} for m in merges_preview[:10]],
        "quarantines_done": [q["route"] for q in quars_done],
        "reversals_done": reversals_done,
        "links_rewired": int(clean.get("links_rewired") or 0),
        "summary_line": summary_line,
        "details_md": res["digest_md"],
    }
    TMP_SUMMARY.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    # On dry-run / zero-mutation passes, keep the git worktree 100% clean so Claude
    # never spends extra turns inspecting or pushing untracked/modified preview files.
    if not did_mutate:
        import shutil
        gov_rep = ROOT / "reports" / "catalog-governance"
        if gov_rep.exists():
            tracked = subprocess.run(
                ["git", "ls-files", "--", "reports/catalog-governance"],
                cwd=str(ROOT),
                capture_output=True,
                text=True,
            )
            if not (tracked.stdout or "").strip():
                shutil.rmtree(gov_rep, ignore_errors=True)
            else:
                subprocess.run(["git", "checkout", "--", "reports/catalog-governance"], cwd=str(ROOT), check=False)
                subprocess.run(["git", "clean", "-fd", "--", "reports/catalog-governance"], cwd=str(ROOT), check=False)

    # Compact stdout receipt (<25 lines) so LLM token context stays tiny
    print(f"STATUS={run_status} DID_MUTATE={did_mutate} LINKS_REWIRED={payload['links_rewired']} QUARANTINES={len(quars_done)}")
    target_list = payload["merges_done"] if payload["merges_done"] else payload["merges_preview_top10"]
    label = "MERGED" if did_mutate else "DRY_RUN_MERGE"
    for i, item in enumerate(target_list, 1):
        extra = f" (links={item.get('links', 0)}, rescued={item.get('rescued', 0)})" if "rescued" in item else ""
        print(f"  {label} #{i}: {item['loser']} -> {item['winner']}{extra}")

    if (
        not did_mutate
        and run_status == "no-op"
        and getattr(args, "submit_if_noop", False)
        and (os.environ.get("ROUTINE_INGEST_SECRET") or "").strip()
    ):
        rep_rc = cmd_submit_report(
            argparse.Namespace(run_id=run_id, mode=args.mode, failure_reason="")
        )
        if rep_rc == 0:
            print("NOOP_COLLECTOR_SUBMITTED=True STOP_IMMEDIATELY=True")
    return 0


def cmd_commit_and_push(args: argparse.Namespace) -> int:
    if not TMP_SUMMARY.exists():
        print("ERROR: missing /tmp/catalog-governance-run-summary.json", file=sys.stderr)
        return 1
    summary = json.loads(TMP_SUMMARY.read_text(encoding="utf-8"))
    if not summary.get("did_mutate") or not summary.get("changed_files"):
        print("NO_MUTATIONS_TO_COMMIT")
        return 0

    paths = [p for p in summary["changed_files"] if (ROOT / p).exists() or True]
    subprocess.run(["git", "add", "--", *paths], cwd=str(ROOT), check=True)
    diff_cached = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=str(ROOT))
    if diff_cached.returncode == 0:
        print("NOTHING_STAGED")
        return 0

    has_site_files = any(p.startswith(("data/", "src/", "content/", "public/")) for p in paths)
    skip_tag = "" if has_site_files else " [skip-content]"
    msg = f"chore(catalog-governance): {summary['summary_line']}{skip_tag}"
    try:
        subprocess.run(["git", "commit", "-m", msg], cwd=str(ROOT), check=True, capture_output=True, text=True)
    except subprocess.CalledProcessError as exc:
        _record_failure(
            summary.get("mode", "clean"),
            f"git commit failed (exit {exc.returncode})",
            f"{exc.stdout}\n{exc.stderr}",
        )
        print(f"ERROR: git commit failed: {exc.stderr}", file=sys.stderr)
        return exc.returncode or 1

    push_res = subprocess.run(
        ["bash", ".claude/scripts/deploy-run-to-main.sh", "push"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
    )
    if push_res.returncode != 0:
        _record_failure(
            summary.get("mode", "clean"),
            f"deploy-run-to-main.sh push failed (exit {push_res.returncode})",
            f"{push_res.stdout}\n{push_res.stderr}",
        )
        print(push_res.stdout)
        print(push_res.stderr, file=sys.stderr)
        return push_res.returncode

    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True).strip()
    summary["commit_sha"] = sha
    summary["commit_url"] = f"https://github.com/{summary['repo']}/commit/{sha}"

    # Submit affected winner URLs to IndexNow if helper exists
    urls = summary.get("affected_urls") or []
    if urls and (ROOT / ".claude" / "scripts" / "indexnow-submit.py").exists():
        ix = subprocess.run(
            [sys.executable, ".claude/scripts/indexnow-submit.py", *urls],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        summary["indexnow"] = (ix.stdout or ix.stderr or "").strip()[:200]

    TMP_SUMMARY.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"DEPLOYED_SHA={sha[:9]} URLS_SUBMITTED={len(urls)}")
    return 0


def cmd_sync_redirects(args: argparse.Namespace) -> int:
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    from catalog import load_managed_redirects, sync_render_static_redirects

    site_cfg = json.loads((HERE / "site.json").read_text(encoding="utf-8"))
    managed = load_managed_redirects(ROOT, site_cfg["redirects_file"])
    summary = json.loads(TMP_SUMMARY.read_text(encoding="utf-8")) if TMP_SUMMARY.exists() else {}

    removed_sources: List[str] = []
    for rv in summary.get("reversals_done") or []:
        if isinstance(rv, dict) and rv.get("loser"):
            removed_sources.append(str(rv["loser"]))

    try:
        res = sync_render_static_redirects(
            ROOT,
            site_cfg,
            managed,
            removed_sources=removed_sources,
            dry_run=bool(args.dry_run),
            verify_live=not bool(args.no_verify),
        )
    except Exception as exc:
        _record_failure(
            summary.get("mode", "clean"),
            f"Render 301 redirect sync failed: {exc}",
            traceback.format_exc(),
            site_cfg=site_cfg,
        )
        print(f"RENDER_301_SYNC status=failure ERROR={_redact_secrets(str(exc))}", file=sys.stderr)
        return 1

    lc = res.get("live_check") or {}
    live_str = f"{lc.get('verified_301', 0)}/{lc.get('checked', 0)}" if lc else "n/a"

    # Sources newly merged in THIS run take ~10 min for Render's API server to rebuild;
    # any failure on previously-deployed redirects (or any watchdog run) is a real error!
    newly_merged_sources = {
        str(m.get("loser") or "").rstrip("/")
        for m in (summary.get("merges_done") or [])
        if isinstance(m, dict) and m.get("loser")
    }
    unexpected_live_failures = [
        f for f in (lc.get("failures") or [])
        if not any(f.startswith(src + " ") for src in newly_merged_sources)
    ]

    if summary:
        summary["render_redirects"] = res
        if res.get("status") == "synced":
            note = (
                f"\n- **Edge 301 Redirects (Render Static Site `{res.get('service_id')}`):** "
                f"{res.get('created', 0)} created, {res.get('updated', 0)} updated, "
                f"{res.get('deleted', 0)} deleted, {res.get('already_ok', 0)} already live · "
                f"Live 301 probe: **{live_str}**."
            )
            if "### 2. Currently Being Tested" in summary.get("details_md", ""):
                summary["details_md"] = summary["details_md"].replace(
                    "\n\n### 2. Currently Being Tested",
                    f"{note}\n\n### 2. Currently Being Tested",
                    1,
                )
            else:
                summary["details_md"] = summary.get("details_md", "") + note + "\n"
        TMP_SUMMARY.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(
        f"RENDER_301_SYNC status={res.get('status')} svc={res.get('service_id', 'none')} "
        f"created={res.get('created', 0)} updated={res.get('updated', 0)} "
        f"deleted={res.get('deleted', 0)} already_ok={res.get('already_ok', 0)} live_301={live_str}"
    )
    if res.get("status") == "skipped" and res.get("reason") == "no_render_api_key":
        _record_failure(
            summary.get("mode", "clean"),
            f"Render 301 redirect sync skipped: missing RENDER_API_KEY for service {res.get('service_id')}",
            site_cfg=site_cfg,
        )
        return 1
    if unexpected_live_failures:
        fail_str = ", ".join(unexpected_live_failures[:10])
        print("LIVE_301_FAILURES=" + fail_str, file=sys.stderr)
        _record_failure(
            summary.get("mode", "clean"),
            f"{len(unexpected_live_failures)} live 301 redirect(s) failed verification on {site_cfg['site']}",
            fail_str,
            site_cfg=site_cfg,
        )
        return 1
    return 0


def cmd_submit_report(args: argparse.Namespace) -> int:
    site_cfg = json.loads((HERE / "site.json").read_text(encoding="utf-8"))
    if args.failure_reason:
        summary = _record_failure(
            args.mode or "clean",
            args.failure_reason,
            run_id=args.run_id,
            site_cfg=site_cfg,
        )
    elif TMP_SUMMARY.exists():
        summary = json.loads(TMP_SUMMARY.read_text(encoding="utf-8"))
    else:
        summary = _record_failure(
            args.mode or "clean",
            "Routine reached report submission without an execution summary (an earlier step failed)",
            run_id=args.run_id,
            site_cfg=site_cfg,
        )

    token = (os.environ.get("ROUTINE_INGEST_SECRET") or "").strip()
    if not token:
        print("ERROR: ROUTINE_INGEST_SECRET missing", file=sys.stderr)
        return 1

    branch = subprocess.check_output(
        ["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=str(ROOT), text=True
    ).strip()
    skill = "catalog-watchdog-auto" if summary.get("mode") == "watchdog" else "catalog-governance-auto"
    skill_label = "Catalog Harm Watchdog" if skill == "catalog-watchdog-auto" else "Catalog Governance & Cleanup"

    resolved_run_id = _detect_run_id(args.run_id or summary.get("run_id") or "")
    details_md = _redact_secrets(f"Workflow Run ID: `{resolved_run_id}`\n\n" + summary["details_md"])
    details_html = (
        "<div style='font-family:Arial,sans-serif;font-size:14px;line-height:1.5'>"
        + "<br/>".join(html.escape(line) for line in details_md.splitlines())
        + "</div>"
    )

    body = json.dumps({
        "skill": skill,
        "skill_label": skill_label,
        "project": site_cfg.get("display_name") or ("Layer3Labs" if summary.get("site") == "layer3labs.io" else summary.get("project", "")),
        "site": site_cfg.get("base_url") or (f"https://www.{summary['site']}" if not str(summary["site"]).startswith("http") else summary["site"]),
        "repo": summary.get("repo", site_cfg.get("repo", "jht243/layer3labs")),
        "branch": branch,
        "status": summary.get("status", "no-op"),
        "summary": _redact_secrets(summary.get("summary_line", "")),
        "details_md": details_md,
        "details_html": details_html,
        "commit_sha": summary.get("commit_sha", ""),
        "commit_url": summary.get("commit_url", ""),
    }).encode("utf-8")

    last_err: Exception | None = None
    for attempt in range(2):
        req = urllib.request.Request(
            "https://layer3labs-web.onrender.com/api/routine-run",
            data=body,
            method="POST",
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": "Layer3Labs-CatalogGovernance/1.0",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read().decode("utf-8")
                print(f"REPORT_COLLECTOR_HTTP={resp.status} BODY={raw[:160]}")
                return 0
        except Exception as exc:
            last_err = exc
            if attempt == 0:
                import time
                time.sleep(2.0)
    print(f"REPORT_COLLECTOR_ERROR={_redact_secrets(str(last_err))}", file=sys.stderr)
    return 1


def main() -> int:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="sub", required=True)

    p_exec = sub.add_parser("execute")
    p_exec.add_argument("--mode", choices=("scan", "clean", "watchdog"), default="clean")
    p_exec.add_argument("--apply", action="store_true")
    p_exec.add_argument("--dry-run", action="store_true")
    p_exec.add_argument("--upload-admin", action="store_true")
    p_exec.add_argument("--submit-if-noop", action="store_true")
    p_exec.add_argument("--run-id", default="")

    sub.add_parser("commit-and-push")

    p_sync = sub.add_parser("sync-redirects")
    p_sync.add_argument("--dry-run", action="store_true")
    p_sync.add_argument("--no-verify", action="store_true")

    p_rep = sub.add_parser("submit-report")
    p_rep.add_argument("--run-id", default="")
    p_rep.add_argument("--mode", choices=("scan", "clean", "watchdog"), default="")
    p_rep.add_argument("--failure-reason", default="")

    args = p.parse_args()
    if args.sub == "execute":
        return cmd_execute(args)
    if args.sub == "commit-and-push":
        return cmd_commit_and_push(args)
    if args.sub == "sync-redirects":
        return cmd_sync_redirects(args)
    if args.sub == "submit-report":
        return cmd_submit_report(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
