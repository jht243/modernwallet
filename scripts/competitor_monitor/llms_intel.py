#!/usr/bin/env python3
"""
Competitor /llms.txt & /llms-full.txt Intelligence + Persistent Queue Engine.

Companion to scripts/competitor_monitor/scraper.py. Pure Python stdlib,
zero LLM spend, portable across every fleet repo and competitors.json schema.

Queue & Fingerprint Lifecycle (in reports/competitor-monitor/llms-ledger.json):
  - Every on-niche page discovered in a competitor's /llms.txt gets a per-URL
    record in `competitors[host]["pages"][url]`.
  - New URLs (or previously `done` URLs whose /llms.txt pitch, section, or
    /llms-full.txt excerpt fingerprint changed!) enter `status = "pending"`.
  - Off-niche URLs (matching niche.exclude or missing niche.include when a
    niche filter is configured) are recorded as `skipped-off-niche`.
  - Each `scan` run emits up to `--cap N` (default 20) `pending` candidates
    (prioritizing comparisons and curated top-10 items first), while keeping
    ALL remaining `pending` items safely queued in `llms-ledger.json` for the
    next run so nothing is ever lost.
  - `record --dispositions <json>` marks the processed batch items `done` with
    their `processed_fingerprint` (so unchanged items are skipped next time,
    while any future /llms.txt or /llms-full.txt edit automatically flips them
    back to `pending`), leaving unprocessed `pending` queue items untouched.
  - `--force-all` (test mode) temporarily bypasses the unchanged-fingerprint
    skip so a full batch can be pulled on demand.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import ssl
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
ROSTER_FILE = HERE / "competitors.json"
LEDGER_FILE = ROOT / "reports" / "competitor-monitor" / "llms-ledger.json"

UA = "Mozilla/5.0 (compatible; FleetCompetitorLlmsMonitor/1.0)"
TIMEOUT = 8
MAX_WORKERS = 16
MAX_LLMS_BYTES = 400_000
MAX_FULL_BYTES = 300_000

TOOL_RE = re.compile(r"\b(calculator|calculate|tool|assessment|quiz|configurator|estimator|simulator|checker|generator)\b", re.I)
COMP_RE = re.compile(
    r"(?:\b(?:vs|versus|compare|comparison|alternative|alternatives|compared)\b|-vs-)",
    re.I,
)
NON_ARTICLE_RE = re.compile(
    r"(?i)(?:/(?:tag|tags|category|categories|author|authors|page|cart|checkout|account|login|register|wp-json|wp-content|wp-admin|feed|rss|privacy-policy|terms-of-service|terms|cookie-policy|contact|contact-us|careers|jobs|about|about-us|portfolio|case-studies|testimonials|reviews|sitemap|our-focus|team|leadership|press|newsroom)(?:/|$))"
)


def canonical_url(url: str) -> str:
    if not url:
        return ""
    u = url.strip().split("#", 1)[0].split("?", 1)[0]
    p = urllib.parse.urlsplit(u)
    if not p.netloc:
        return u.rstrip("/")
    return urllib.parse.urlunsplit(((p.scheme or "https").lower(), p.netloc.lower(), p.path.rstrip("/"), "", ""))


def is_utility_url(url: str) -> bool:
    p = urllib.parse.urlsplit(url)
    path = (p.path or "").rstrip("/")
    if not path or path == "/":
        return True
    return bool(NON_ARTICLE_RE.search(path))


def classify_kind(url: str, title: str, desc: str = "") -> str:
    blob = f"{url} {title} {desc}"
    if TOOL_RE.search(blob):
        return "tool"
    if COMP_RE.search(blob):
        return "comparison"
    return "page"


def load_roster_and_niche() -> tuple[list[dict], re.Pattern | None, re.Pattern | None]:
    if not ROSTER_FILE.is_file():
        return [], None, None
    data = json.loads(ROSTER_FILE.read_text(encoding="utf-8", errors="replace"))
    raw = data if isinstance(data, list) else (
        data.get("competitors") or data.get("sites") or data.get("roster") or []
    )
    inc_re = exc_re = None
    if isinstance(data, dict) and isinstance(data.get("niche"), dict):
        niche = data["niche"]
        if niche.get("include"):
            inc_re = re.compile(r"(?i)\b(" + "|".join(re.escape(t) for t in niche["include"]) + r")\b")
        if niche.get("exclude"):
            exc_re = re.compile(r"(?i)\b(" + "|".join(re.escape(t) for t in niche["exclude"]) + r")\b")

    out = []
    seen = set()
    for c in raw:
        if isinstance(c, dict) and (c.get("disabled") or c.get("enabled") is False):
            continue
        if isinstance(c, str):
            name, u = c, c
        elif isinstance(c, dict):
            name = c.get("name") or c.get("label") or c.get("id") or ""
            u = (
                c.get("domain") or c.get("url") or c.get("base_url")
                or c.get("baseUrl") or c.get("homepage") or c.get("site")
                or c.get("host") or ""
            )
        else:
            continue
        u = str(u).strip().lower()
        if not u:
            continue
        if not u.startswith("http"):
            u = "https://" + u
        host = urllib.parse.urlsplit(u).netloc.lower()
        if host and host not in seen:
            seen.add(host)
            out.append({"name": name or host, "host": host})
    return out, inc_re, exc_re


def check_relevance(url: str, title: str, desc: str, section: str, inc_re, exc_re) -> tuple[bool, list[str]]:
    url_path = urllib.parse.urlsplit(url).path.replace("-", " ").replace("/", " ")
    blob = f"{url_path} {title} {desc} {section}"
    if exc_re and exc_re.search(blob):
        return False, []
    if inc_re:
        hits = sorted({m.group(0).lower() for m in inc_re.finditer(blob)})
        return bool(hits), hits
    return True, []


def is_real_llms(body: str, content_type: str) -> bool:
    s = body.strip()
    if len(s) < 30:
        return False
    low = s[:600].lower()
    if any(tag in low for tag in ("<!doctype html", "<html", "<head", "<body")):
        return False
    if "text/html" in (content_type or "").lower() and "<" in low[:200] and ">" in low[:200]:
        return False
    return True


def detect_generator(text: str) -> str:
    head = text[:500].lower()
    if "yoast seo" in head:
        return "yoast-auto"
    if "rank math" in head:
        return "rankmath-auto"
    if "all in one seo" in head or "aioseo" in head:
        return "aioseo-auto"
    if "# agent instructions" in head:
        return "shopify-agent-template"
    if "generated by" in head:
        return "auto-generated"
    return "curated"


def sha256_text(text: str) -> str:
    return "sha256:" + hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()


def parse_llms(text: str, host: str) -> dict:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    h1 = next((ln.lstrip("# ").strip() for ln in lines if ln.startswith("# ")), lines[0][:120] if lines else "")
    summary = next((ln.lstrip("> ").strip() for ln in lines if ln.startswith("> ")), "")
    sections = []
    current_section = ""
    links = []
    comparisons = []
    seen_urls = set()

    for ln in lines:
        if ln.startswith("## "):
            current_section = ln.lstrip("# ").strip()
            if len(sections) < 15:
                sections.append(current_section)
            continue
        m = re.search(r"\[([^\]]{2,180})\]\((https?://[^\s\)]+|[^\s\)]+\.md)\)(?:\s*[:\-–—]\s*(.*))?", ln)
        if m:
            title = m.group(1).strip()
            raw_url = m.group(2).strip()
            if not raw_url.startswith("http"):
                raw_url = f"https://{raw_url.lstrip('/')}" if "." in raw_url.split("/")[0] else f"https://{host}/{raw_url.lstrip('/')}"
            cu = canonical_url(raw_url)
            if not cu or cu in seen_urls:
                continue
            seen_urls.add(cu)
            desc = (m.group(3) or "").strip()[:260]
            rec = {
                "rank": len(links) + 1,
                "section": current_section,
                "title": title,
                "url": cu,
                "desc": desc,
            }
            links.append(rec)
            if COMP_RE.search(f"{title} {raw_url} {desc}"):
                comparisons.append(rec)

    return {
        "hash": sha256_text(text),
        "bytes": len(text),
        "generator": detect_generator(text),
        "h1": h1[:140],
        "summary": summary[:300],
        "sections": sections,
        "link_count": len(links),
        "links": links[:400],
        "comparisons": comparisons[:100],
    }


def parse_llms_full(text: str) -> dict:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    headings = [ln.lstrip("# ").strip()[:120] for ln in lines if ln.startswith(("# ", "## "))][:25]
    return {
        "hash": sha256_text(text),
        "bytes": len(text),
        "headings": headings,
    }


def fetch_text(url: str, max_bytes: int, ctx) -> tuple[str | None, str]:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as resp:
            if resp.status != 200:
                return None, ""
            ct = resp.headers.get("Content-Type", "")
            raw = resp.read(max_bytes).decode("utf-8", errors="replace")
            if is_real_llms(raw, ct):
                return raw, ct
    except Exception:
        pass
    return None, ""


def probe_competitor(comp: dict, our_terms: list[str]) -> dict:
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    host = comp["host"]
    llms_raw, _ = fetch_text(f"https://{host}/llms.txt", MAX_LLMS_BYTES, ctx)
    full_raw, _ = fetch_text(f"https://{host}/llms-full.txt", MAX_FULL_BYTES, ctx)

    llms_parsed = parse_llms(llms_raw, host) if llms_raw else None
    full_parsed = parse_llms_full(full_raw) if full_raw else None

    brand_mentions = []
    if our_terms and (llms_raw or full_raw):
        combined = (llms_raw or "") + "\n" + (full_raw or "")
        for term in our_terms:
            if term and re.search(rf"\b{re.escape(term)}\b", combined, re.I):
                brand_mentions.append(term)

    return {
        "name": comp["name"],
        "host": host,
        "llms": llms_parsed,
        "llms_full": full_parsed,
        "brand_mentions": sorted(set(brand_mentions)),
        "_full_raw": full_raw or "",
    }


def load_ledger() -> dict:
    if LEDGER_FILE.is_file():
        try:
            return json.loads(LEDGER_FILE.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            pass
    return {"version": 2, "competitors": {}}


def save_ledger(ledger: dict) -> None:
    ledger["version"] = 2
    LEDGER_FILE.parent.mkdir(parents=True, exist_ok=True)
    LEDGER_FILE.write_text(json.dumps(ledger, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def extract_full_excerpt(full_raw: str, url: str, title: str) -> str:
    if not full_raw:
        return ""
    slug = urllib.parse.urlsplit(url).path.strip("/").split("/")[-1] if url else ""
    for needle in (url, slug, title[:50] if title else ""):
        if not needle or len(needle) < 5:
            continue
        idx = full_raw.lower().find(needle.lower())
        if idx != -1:
            start = max(0, idx - 120)
            snippet = " ".join(full_raw[start:idx + 720].split())
            return snippet[:650]
    return ""


def compute_item_fingerprint(link: dict, excerpt: str) -> str:
    payload = f"{link.get('title','')}|{link.get('desc','')}|{link.get('section','')}|{excerpt}"
    return sha256_text(payload)


def enrich_candidates_file(cand_path: Path, scan_by_host: dict[str, dict]) -> int:
    if not cand_path.is_file():
        return 0
    try:
        payload = json.loads(cand_path.read_text(encoding="utf-8"))
    except Exception:
        return 0
    cands = payload.get("candidates")
    if not isinstance(cands, list):
        return 0
    enriched = 0
    for c in cands:
        u = canonical_url(c.get("url", ""))
        host = urllib.parse.urlsplit(u).netloc.lower()
        info = scan_by_host.get(host) or scan_by_host.get(host.removeprefix("www."))
        if not info or not info.get("llms"):
            continue
        llms = info["llms"]
        link_match = next((x for x in llms["links"] if x["url"] == u), None)
        if link_match:
            c["in_llms_txt"] = True
            c["llms_generator"] = llms["generator"]
            c["llms_rank"] = link_match["rank"]
            c["llms_section"] = link_match["section"]
            if link_match.get("desc"):
                c["llms_pitch"] = link_match["desc"]
            excerpt = extract_full_excerpt(info.get("_full_raw", ""), u, c.get("title", ""))
            if excerpt:
                c["llms_full_excerpt"] = excerpt
            enriched += 1
    if enriched:
        cand_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return enriched


def build_markdown(report: dict) -> str:
    lines = [
        f"## AI Positioning Shifts (`llms.txt`) — {report['generated']}",
        "",
        (
            f"Scanned **{report['competitors_scanned']}** competitors: "
            f"**{report['with_llms_txt']}** publish `/llms.txt` "
            f"(**{report['curated_llms_txt']}** curated) and "
            f"**{report['with_llms_full_txt']}** publish `/llms-full.txt`. "
            f"Selected **{report['selected_count']}** candidate(s) this run; "
            f"**{report['queued_remaining_count']}** remain queued in `llms-ledger.json` for next run."
        ),
        "",
    ]
    if report["brand_alerts"]:
        lines.append("### Brand Mention Alerts")
        for a in report["brand_alerts"]:
            lines.append(f"- **{a['name']}** (`{a['host']}`) mentions `{', '.join(a['terms'])}` in its AI positioning files.")
        lines.append("")
    if report["shifts"]:
        lines.append("### Detected Positioning Moves")
        for s in report["shifts"][:25]:
            lines.append(f"- **{s['name']}** (`{s['host']}`): {s['summary']}")
            for u in s.get("new_comparisons", [])[:4]:
                lines.append(f"  - New comparison pushed to AI: {u['title']} ({u['url']})")
            for u in s.get("top10_promoted", [])[:3]:
                lines.append(f"  - Promoted into top 10 (#{u['rank']}): {u['title']} ({u['url']})")
    else:
        lines.append("- No new `/llms.txt` structural shifts since last check.")
    return "\n".join(lines) + "\n"


def cmd_scan(args) -> int:
    today = args.today or date.today().isoformat()
    cap = args.cap
    roster, inc_re, exc_re = load_roster_and_niche()
    if not roster:
        print("llms_intel: no enabled competitors in competitors.json")
        return 0

    our_terms = []
    if args.our_domain:
        d = args.our_domain.strip().lower().removeprefix("https://").removeprefix("http://").strip("/")
        our_terms.extend([d, d.removeprefix("www.")])
        stem = d.removeprefix("www.").split(".")[0]
        if len(stem) >= 4:
            our_terms.append(stem)

    ledger = load_ledger()
    prev_comps = ledger.setdefault("competitors", {})

    results = []
    with ThreadPoolExecutor(max_workers=min(MAX_WORKERS, max(1, len(roster)))) as ex:
        futs = [ex.submit(probe_competitor, c, our_terms) for c in roster]
        for fut in as_completed(futs):
            results.append(fut.result())
    results.sort(key=lambda r: r["host"])

    shifts = []
    brand_alerts = []
    scan_by_host = {}
    all_pending = []

    for r in results:
        host = r["host"]
        scan_by_host[host] = r
        scan_by_host[host.removeprefix("www.")] = r
        llms = r["llms"]
        full = r["llms_full"]

        if r["brand_mentions"]:
            brand_alerts.append({"name": r["name"], "host": host, "terms": r["brand_mentions"]})

        prev = prev_comps.get(host) or {}
        pages_ledger = prev.get("pages") if isinstance(prev.get("pages"), dict) else {}
        cur_comps_by_url = {x["url"]: x for x in (llms["comparisons"] if llms else [])}

        # Detect competitor-level shifts
        if prev:
            events = []
            new_comps = []
            top10_promoted = []
            if llms and not prev.get("has_llms"):
                events.append(f"launched `/llms.txt` ({llms['generator']}, {llms['link_count']} links)")
            if full and not prev.get("has_full"):
                events.append(f"launched `/llms-full.txt` ({max(1, full['bytes']//1024)} KB)")
            elif full and prev.get("full_hash") and full["hash"] != prev.get("full_hash"):
                events.append("updated claims/content in `/llms-full.txt`")
            if llms and prev.get("has_llms"):
                prev_comp_urls = set(prev.get("comparison_urls", []))
                for u, rec in cur_comps_by_url.items():
                    if u not in prev_comp_urls:
                        new_comps.append({"title": rec["title"], "url": u, "rank": rec["rank"]})
                if new_comps:
                    events.append(f"added {len(new_comps)} new `vs`/comparison target(s) in `/llms.txt`")
                if llms["generator"] == "curated":
                    prev_top10 = set(prev.get("top10_urls", []))
                    for rec in llms["links"][:10]:
                        if rec["url"] not in prev_top10:
                            top10_promoted.append({"title": rec["title"], "url": rec["url"], "rank": rec["rank"]})
                    if top10_promoted:
                        events.append(f"promoted {len(top10_promoted)} page(s) into top 10 of curated `/llms.txt`")
            if events:
                shifts.append({
                    "name": r["name"],
                    "host": host,
                    "generator": llms["generator"] if llms else "none",
                    "summary": "; ".join(events),
                    "new_comparisons": new_comps[:20],
                    "top10_promoted": top10_promoted[:10],
                })

        # Update per-URL persistent queue from live /llms.txt
        if llms:
            for link in llms["links"]:
                u = link["url"]
                if is_utility_url(u):
                    continue
                excerpt = extract_full_excerpt(r.get("_full_raw", ""), u, link["title"])
                fp = compute_item_fingerprint(link, excerpt)
                kind = classify_kind(u, link["title"], link["desc"])
                on_niche, hits = check_relevance(u, link["title"], link["desc"], link["section"], inc_re, exc_re)
                existing = pages_ledger.get(u)

                if not on_niche:
                    pages_ledger[u] = {
                        "title": link["title"],
                        "kind": kind,
                        "rank": link["rank"],
                        "section": link["section"],
                        "fingerprint": fp,
                        "status": "skipped-off-niche",
                        "last_seen": today,
                    }
                    continue

                # Determine whether item should be queued as 'pending':
                # - Never seen before -> pending
                # - Already 'pending' -> stays pending
                # - Previously 'done', AND (--force-all OR fingerprint changed!) -> flips back to pending!
                prev_status = existing.get("status") if isinstance(existing, dict) else None
                prev_proc_fp = existing.get("processed_fingerprint", "") if isinstance(existing, dict) else ""
                reason = "new-in-llms"
                if args.force_all:
                    status = "pending"
                    reason = "forced-full-scan" if prev_status == "done" else "new-in-llms"
                elif prev_status == "pending" or existing is None:
                    status = "pending"
                    reason = existing.get("change_reason", "new-in-llms") if isinstance(existing, dict) else "new-in-llms"
                elif prev_status == "done" and fp != prev_proc_fp:
                    status = "pending"
                    reason = "llms-claims-updated"
                else:
                    status = "done"
                    reason = "unchanged"

                rec_entry = {
                    **(existing if isinstance(existing, dict) else {}),
                    "title": link["title"],
                    "desc": link["desc"],
                    "section": link["section"],
                    "rank": link["rank"],
                    "kind": kind,
                    "generator": llms["generator"],
                    "fingerprint": fp,
                    "llms_full_excerpt": excerpt,
                    "relevance_hits": hits,
                    "status": status,
                    "change_reason": reason,
                    "first_seen": (existing or {}).get("first_seen", today) if isinstance(existing, dict) else today,
                    "last_seen": today,
                }
                pages_ledger[u] = rec_entry

        # Collect all currently pending items across this competitor (including queued carry-overs)
        for u, pg in pages_ledger.items():
            if pg.get("status") == "pending":
                all_pending.append({
                    "competitor": host,
                    "competitor_name": r["name"],
                    "url": u,
                    "title": pg.get("title", ""),
                    "kind": pg.get("kind", "page"),
                    "change": pg.get("change_reason", "new-in-llms"),
                    "llms_generator": pg.get("generator", "curated"),
                    "llms_rank": pg.get("rank", 999),
                    "llms_section": pg.get("section", ""),
                    "llms_pitch": pg.get("desc", ""),
                    "llms_full_excerpt": pg.get("llms_full_excerpt", ""),
                    "fingerprint": pg.get("fingerprint", ""),
                    "relevance_hits": pg.get("relevance_hits", []),
                })

        prev_comps[host] = {
            "name": r["name"],
            "last_checked": today,
            "has_llms": bool(llms),
            "llms_hash": llms["hash"] if llms else "",
            "llms_generator": llms["generator"] if llms else "",
            "llms_link_count": llms["link_count"] if llms else 0,
            "top10_urls": [x["url"] for x in (llms["links"][:10] if llms else [])],
            "comparison_urls": sorted(cur_comps_by_url),
            "has_full": bool(full),
            "full_hash": full["hash"] if full else "",
            "full_bytes": full["bytes"] if full else 0,
            "pages": pages_ledger,
        }

    # Priority sort:
    # 1) Comparisons & tools first
    # 2) Curated /llms.txt before auto-generated Yoast/RankMath
    # 3) Higher /llms.txt rank (top of file = highest competitor priority)
    def sort_key(item: dict):
        kind_prio = 0 if item["kind"] == "comparison" else (1 if item["kind"] == "tool" else 2)
        cur_prio = 0 if item["llms_generator"] == "curated" else 1
        has_full = 0 if item.get("llms_full_excerpt") else 1
        return (kind_prio, cur_prio, has_full, item["llms_rank"], item["competitor"], item["url"])

    all_pending.sort(key=sort_key)
    selected = all_pending[:cap] if cap and cap > 0 else all_pending
    overflow = all_pending[len(selected):]

    enriched_candidates = 0
    if args.enrich_candidates and not args.dry_run:
        enriched_candidates = enrich_candidates_file(Path(args.enrich_candidates), scan_by_host)

    report = {
        "generated": today,
        "cap": cap,
        "force_all": bool(args.force_all),
        "competitors_scanned": len(results),
        "with_llms_txt": sum(1 for r in results if r["llms"]),
        "curated_llms_txt": sum(1 for r in results if r["llms"] and r["llms"]["generator"] == "curated"),
        "with_llms_full_txt": sum(1 for r in results if r["llms_full"]),
        "total_pending_in_queue": len(all_pending),
        "selected_count": len(selected),
        "queued_remaining_count": len(overflow),
        "enriched_candidates": enriched_candidates,
        "brand_alerts": brand_alerts,
        "shifts": shifts,
        "selected_candidates": selected,
        "queued_for_next_run_preview": [
            {"competitor": x["competitor_name"], "kind": x["kind"], "rank": x["llms_rank"], "title": x["title"], "url": x["url"]}
            for x in overflow[:50]
        ],
    }
    md = build_markdown(report)

    print(
        f"llms_intel: scanned={report['competitors_scanned']} "
        f"llms_txt={report['with_llms_txt']} (curated={report['curated_llms_txt']}) "
        f"llms_full={report['with_llms_full_txt']} | "
        f"queue_total={len(all_pending)} selected={len(selected)} "
        f"queued_for_next_run={len(overflow)}"
    )

    if args.dry_run:
        return 0

    save_ledger(ledger)
    out_json = Path(args.out) if args.out else (LEDGER_FILE.parent / f"llms-shifts-{today}.json")
    out_md = Path(args.out_md) if args.out_md else out_json.with_suffix(".md")
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    out_md.write_text(md, encoding="utf-8")
    print(f"llms_intel: wrote {out_json} and {out_md} (ledger updated: {LEDGER_FILE.relative_to(ROOT)})")
    return 0


def cmd_record(args) -> int:
    today = args.today or date.today().isoformat()
    raw = json.loads(Path(args.dispositions).read_text(encoding="utf-8"))
    dispo_map = raw.get("dispositions", raw)
    ledger = load_ledger()
    recorded = 0
    remaining_pending = 0
    for comp in ledger.get("competitors", {}).values():
        pages = comp.get("pages", {})
        for u, pg in pages.items():
            if u in dispo_map:
                d = dispo_map[u] if isinstance(dispo_map[u], dict) else {"disposition": str(dispo_map[u])}
                pg["status"] = "done"
                pg["disposition"] = d.get("disposition", "skipped-low-value")
                pg["our_url"] = d.get("our_url", "")
                pg["reason"] = d.get("reason", "")
                pg["acted_date"] = today
                pg["processed_fingerprint"] = pg.get("fingerprint", "")
                recorded += 1
            elif pg.get("status") == "pending":
                remaining_pending += 1
    if not args.dry_run:
        save_ledger(ledger)
    print(f"llms_intel record: marked {recorded} item(s) done; {remaining_pending} item(s) remain queued as pending for next run.")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Competitor /llms.txt & /llms-full.txt queue monitor")
    sub = p.add_subparsers(dest="cmd", required=True)

    sc = sub.add_parser("scan", help="probe competitors, update persistent queue, and emit up to --cap items")
    sc.add_argument("--out", help="JSON report + selected candidates output path")
    sc.add_argument("--out-md", help="Markdown summary output path")
    sc.add_argument("--cap", type=int, default=20, help="Max pending items to emit this run (remainders stay pending in queue)")
    sc.add_argument("--force-all", action="store_true", help="Test flag: ignore prior processed fingerprints and queue all on-niche items")
    sc.add_argument("--enrich-candidates", help="Optional scraper.py candidates JSON to annotate")
    sc.add_argument("--our-domain", help="Our site domain to flag brand mentions")
    sc.add_argument("--today", help="Override YYYY-MM-DD date")
    sc.add_argument("--dry-run", action="store_true")
    sc.set_defaults(func=cmd_scan)

    rc = sub.add_parser("record", help="record Mindmap dispositions for processed batch, preserving remaining pending queue")
    rc.add_argument("--dispositions", required=True, help="JSON {url: {disposition, our_url, reason}}")
    rc.add_argument("--today", help="Override YYYY-MM-DD date")
    rc.add_argument("--dry-run", action="store_true")
    rc.set_defaults(func=cmd_record)

    args = p.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
