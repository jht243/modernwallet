#!/usr/bin/env python3
"""Measurement revert (a WORSE verdict at 14d+): put ONE page back as it was before its treatment.

Through the site's backend — `git revert` cannot undo a database write (rankandpay) and would also
undo other crons' later edits in shared data files. Commits as `REVERT <path>` and updates nothing
else; the caller marks the ledger row `status: reverted`.

Usage: scripts/rank_drop/revert_page.py --path /guides/x --sha <first treatment commit> --date <D>
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from siteconf import ROOT, backend  # noqa: E402


def _norm_route(url_or_path: str) -> str:
    p = re.sub(r"^https?://[^/]+", "", str(url_or_path or "").strip())
    p = p.split("#", 1)[0].split("?", 1)[0].strip()
    return ("/" + p.strip("/")) if p.strip("/") else "/"


def has_paid_protection(root: Path, page_path: str, native_src: str = "", files: list[str] | None = None) -> str | None:
    """Return a human-readable reason if `page_path` carries a paid placement or active sponsorship.

    Protects contracted customer links/rows from ever being wiped out by a wholesale rank-drop
    measurement revert (`revert_page.py`) or L5 whole-page rewrite (`diagnose.py`).
    """
    norm = _norm_route(page_path)
    slug = norm.rsplit("/", 1)[-1]
    if native_src and re.search(r"""["']?hasContractedPromotion["']?\s*:\s*true\b""", native_src):
        return "hasContractedPromotion=true on page entry"

    ledger_path = root / "scripts/paid_placements/ledger.json"
    if ledger_path.is_file():
        try:
            ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
            for bucket in ("fulfilled", "queued"):
                for row in ledger.get(bucket, []) or []:
                    company = row.get("company") or row.get("id") or "customer"
                    for pg in row.get("pages") or []:
                        u = pg if isinstance(pg, str) else (pg.get("url") or "")
                        if _norm_route(u) == norm:
                            return f"paid ledger ({company})"
                    for lc in row.get("linkContracts") or []:
                        if _norm_route(lc.get("pageUrl") or "") == norm:
                            return f"paid linkContract ({company})"
        except Exception:
            pass

    sponsors_path = root / "data/category-sponsors.json"
    if sponsors_path.is_file():
        try:
            sp = json.loads(sponsors_path.read_text(encoding="utf-8"))
            for row in sp.get("sponsors", []) if isinstance(sp, dict) else (sp if isinstance(sp, list) else []):
                if row.get("active") is False:
                    continue
                for u in row.get("pages") or []:
                    if _norm_route(u) == norm:
                        return f"active category sponsor ({row.get('company') or row.get('id')})"
        except Exception:
            pass

    pp_json = root / "data/paid-placements.json"
    if pp_json.is_file() and slug:
        try:
            raw_pp = pp_json.read_text(encoding="utf-8")
            if f'"{slug}"' in raw_pp or f'"{norm}"' in raw_pp:
                return "data/paid-placements.json entry"
        except Exception:
            pass

    if files and slug:
        try:
            log_out = subprocess.run(
                ["git", "log", "-n", "20", "--grep=Paid placement:\\|Category sponsor:\\|Row fix:", "--format=%H %s", "--", *files],
                cwd=root, capture_output=True, text=True, timeout=15,
            ).stdout.strip()
            if log_out:
                for line in log_out.splitlines():
                    csha, _, csubj = line.partition(" ")
                    if slug in csubj.lower():
                        return f"paid commit ({csha[:8]} {csubj})"
        except Exception:
            pass

    return None


def _engine() -> str:
    from siteconf import engine
    return engine()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--path", required=True)
    ap.add_argument("--sha", required=True, help="the FIRST treatment commit; the page returns to its parent")
    ap.add_argument("--date", required=True)
    ap.add_argument("--reason", default="Measurement verdict WORSE", help="why, for the commit body")
    a = ap.parse_args(argv)
    B = backend()
    if subprocess.run(["git", "cat-file", "-e", f"{a.sha}^"], cwd=ROOT, capture_output=True).returncode != 0:
        subprocess.run(["git", "fetch", "-q", "--shallow-since=90.days.ago", "origin", "HEAD"], cwd=ROOT, capture_output=True)
        if subprocess.run(["git", "cat-file", "-e", f"{a.sha}^"], cwd=ROOT, capture_output=True).returncode != 0:
            subprocess.run(["git", "fetch", "-q", "--unshallow", "origin"], cwd=ROOT, capture_output=True)
    page = B.locate(a.path)
    if not page:
        print(f"FAIL page {a.path} not found by backend", file=sys.stderr)
        return 1
    paid_reason = has_paid_protection(ROOT, page.path, page.native or "", page.files)
    if paid_reason:
        print(f"SKIP {a.path}: protected paid/sponsored placement ({paid_reason}); never wholesale-revert")
        return 0
    res = B.restore(page, f"{a.sha}^", a.date)
    if not res.ok:
        print(f"FAIL {res.msg}", file=sys.stderr)
        return 1
    subprocess.run(["git", "add", *res.files], cwd=ROOT)
    subprocess.run(["git", "commit", "-q", "-m", f"{_engine()} {a.date}: REVERT {a.path}\n\n"
                    f"{a.reason}; restored to before {a.sha}."], cwd=ROOT)
    print(f"OK reverted {a.path} ({res.msg})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
