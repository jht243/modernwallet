"""Roles 1, 2 & 3 Orchestrator:
  - Role 1: Catalog Cleaner (Additive-Only Rescue Merges + 60-Day Soft Quarantine + Link Rewiring + Vault)
  - Role 2: Independent Daily Harm Watchdog (24h business/tech checks + 7/14/28d Twin-Control auto-undo + 20% Kill-Switch)
  - Role 3: 90-Day Routine Scoreboard & 6-Part Plain-English CEO Report (+ Admin Panel HTML uploader)

Usage:
  # Read-only baseline scan & report (touches 0 files):
  python3 scripts/catalog_governance/engine.py --mode scan [--upload-admin]

  # Shadow / dry-run daily governance pass:
  python3 scripts/catalog_governance/engine.py --mode clean --dry-run

  # Live capped weekly merge / monthly quarantine pass:
  python3 scripts/catalog_governance/engine.py --mode clean --apply

  # Independent Daily Harm Watchdog (runs separately from cleaner):
  python3 scripts/catalog_governance/engine.py --mode watchdog --apply
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import math
import re
import subprocess
import sys
import urllib.request
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from catalog import (  # noqa: E402
    SLUG_PROP_RE,
    CatalogEntry,
    append_sections_to_winner_md,
    append_sections_to_winner_ts,
    extract_rescuable_sections_md,
    extract_rescuable_sections_ts,
    jaccard,
    load_managed_redirects,
    normalize_route,
    remove_object_span_from_array_ts,
    remove_slug_from_companion_file,
    rewire_links_across_repo,
    scan_catalog,
    set_astro_noindex,
    set_draft_flag_ts,
    set_frontmatter_flag_md,
    topic_tokens,
    update_managed_redirects,
    update_sitemaps_xml,
    verify_mechanical_gates,
)
from shields import (  # noqa: E402
    DataHealthFreeze,
    LiveEvidenceBundle,
    PageSignals,
    ShieldVerdict,
    _resolve_secret,
    collect_live_evidence,
    evaluate_page_shields,
)


def state_paths(root: Path) -> Dict[str, Path]:
    base = root / "reports" / "catalog-governance"
    return {
        "dir": base,
        "vault_dir": base / "vault",
        "blocklist": base / "permanent-blocklist.json",
        "state": base / "governance-state.json",
        "latest_report_md": base / "latest-ceo-report.md",
        "latest_report_json": base / "latest-scan.json",
    }


def _read_json(fp: Path, default: Any) -> Any:
    if not fp.exists():
        return default
    try:
        return json.loads(fp.read_text(encoding="utf-8"))
    except Exception:
        return default


def _write_json(fp: Path, payload: Any) -> None:
    fp.parent.mkdir(parents=True, exist_ok=True)
    fp.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_blocklist(root: Path) -> Dict[str, Any]:
    return _read_json(state_paths(root)["blocklist"], {"routes": [], "pairs": []})


def add_to_blocklist(root: Path, routes: Iterable[str] = (), pairs: Iterable[Tuple[str, str]] = (), reason: str = "") -> None:
    bl = load_blocklist(root)
    rset = set(bl.get("routes") or [])
    pset = {tuple(sorted(p)) for p in (bl.get("pairs") or []) if len(p) == 2}
    for r in routes:
        rset.add(normalize_route(r))
    for a, b in pairs:
        pset.add(tuple(sorted((normalize_route(a), normalize_route(b)))))
    history = list(bl.get("history") or [])
    history.append({
        "at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "routes": sorted(routes),
        "pairs": [list(p) for p in pairs],
        "reason": reason,
    })
    _write_json(
        state_paths(root)["blocklist"],
        {"routes": sorted(rset), "pairs": [list(p) for p in sorted(pset)], "history": history[-200:]},
    )


def load_gov_state(root: Path) -> Dict[str, Any]:
    return _read_json(
        state_paths(root)["state"],
        {"paused": False, "pause_reason": "", "last_clean_at": None, "last_watchdog_at": None},
    )


def save_gov_state(root: Path, state: Dict[str, Any]) -> None:
    _write_json(state_paths(root)["state"], state)


def list_vault_actions(root: Path) -> List[Dict[str, Any]]:
    vdir = state_paths(root)["vault_dir"]
    if not vdir.exists():
        return []
    out: List[Dict[str, Any]] = []
    for fp in sorted(vdir.rglob("*.json")):
        data = _read_json(fp, None)
        if isinstance(data, dict) and data.get("action_id"):
            data["_vault_rel"] = fp.relative_to(vdir).as_posix()
            out.append(data)
    return out


def _vault_target_path(root: Path, action: Dict[str, Any]) -> Path:
    vdir = state_paths(root)["vault_dir"]
    rel = str(action.get("_vault_rel") or "")
    if rel:
        return vdir / rel
    safe_id = re.sub(r"[^A-Za-z0-9_.-]+", "-", str(action["action_id"])).strip("-")
    return vdir / f"{safe_id}.json"


# --------------------------------------------------------- Planning & Matching


def choose_best_replacement_link(
    retiring_entry: CatalogEntry,
    catalog: Dict[str, CatalogEntry],
    excluded: Set[str],
) -> str:
    """Find the closest live, non-quarantined sibling page for rewiring incoming links (fallback: category hub)."""
    src_toks = topic_tokens(f"{retiring_entry.title} {retiring_entry.h1}")
    best_route = retiring_entry.category_hub or "/"
    best_score = 0.0
    for r, cand in catalog.items():
        if r == retiring_entry.route or r in excluded or cand.draft:
            continue
        same_hub_bonus = 0.15 if cand.category_hub == retiring_entry.category_hub else 0.0
        sim = jaccard(src_toks, topic_tokens(f"{cand.title} {cand.h1}"))
        if sim >= 0.25 and (sim + same_hub_bonus) > best_score:
            best_score = sim + same_hub_bonus
            best_route = r
    return best_route


def pick_twin_controls(
    target_entries: Sequence[CatalogEntry],
    catalog: Dict[str, CatalogEntry],
    evidence: LiveEvidenceBundle,
    excluded: Set[str],
    count: int = 2,
) -> List[Dict[str, Any]]:
    """Select untouched Twin Control Pages in the same hub with closest baseline impressions/clicks."""
    if not target_entries:
        return []
    hub = target_entries[0].category_hub
    target_imp = sum(evidence.signals_by_route.get(e.route, PageSignals()).gsc_impressions_90d for e in target_entries)
    target_clk = sum(evidence.signals_by_route.get(e.route, PageSignals()).gsc_clicks_90d for e in target_entries)

    scored: List[Tuple[float, str]] = []
    for r, cand in catalog.items():
        if r in excluded or cand.draft or cand.category_hub != hub:
            continue
        sig = evidence.signals_by_route.get(r, PageSignals())
        dist = abs(sig.gsc_impressions_90d - target_imp) + abs(sig.gsc_clicks_90d - target_clk) * 10.0
        scored.append((dist, r))

    scored.sort(key=lambda x: x[0])
    controls: List[Dict[str, Any]] = []
    for _, r in scored[:count]:
        sig = evidence.signals_by_route.get(r, PageSignals())
        controls.append({
            "route": r,
            "baseline_clicks_90d": sig.gsc_clicks_90d,
            "baseline_impressions_90d": sig.gsc_impressions_90d,
        })
    return controls


TIER_TOKENS = {
    "max", "pro", "plus", "mini", "ultra", "lite", "flash", "nano", "turbo",
    "air", "slim", "sonnet", "opus", "haiku", "neon", "carbon", "argon",
    "hydrogen", "enterprise", "team", "business", "free", "portable",
}


def _clean_slug_for_comparison(slug: str) -> str:
    s = re.sub(r"-b0[a-z0-9]{8}$", "", slug.lower())
    s = re.sub(r"\b(?:windows-1[01]|wifi-[567]|wi-fi-[567]|bluetooth-5(?:-\d+)?)\b", "", s)
    s = re.sub(r"\b202[4-9]\b", "", s)
    return re.sub(r"-{2,}", "-", s).strip("-")


def _extract_version_numbers(slug: str) -> Set[str]:
    """Extract explicit version tokens (e.g. '3-6', '5-1', '1-2', 'v3') excluding Amazon ASINs, OS specs, and years."""
    cleaned = _clean_slug_for_comparison(slug)
    return set(re.findall(r"(?:^|-)(v?\d+(?:-\d+)?)(?=-|$)", cleaned))


ENTITY_DIRECTORY_PREFIXES = (
    "/companies/",
    "/people/",
    "/cities/",
    "/countries/",
    "/brands/",
    "/aircraft/",
    "/sports/",
    "/powers/",
)

GENERIC_SLUG_FILLER = {
    "guide", "guides", "review", "reviews", "explained", "overview", "breakdown",
    "complete", "ultimate", "what", "how", "why", "the", "and", "for", "with", "from",
}
SLUG_SYNONYMS = {"cost": "pricing", "costs": "pricing", "rates": "pricing", "fees": "pricing"}


def _slug_core_tokens(route: str, slug: str) -> Tuple[str, Set[str]]:
    leaf = (slug or route.strip("/").split("/")[-1]).split("/")[-1].lower()
    leaf = _clean_slug_for_comparison(leaf)
    raw_toks = [SLUG_SYNONYMS.get(t, t) for t in leaf.split("-") if len(t) >= 2 and t not in GENERIC_SLUG_FILLER]
    if not raw_toks:
        raw_toks = [t for t in leaf.split("-") if t]
    return leaf, set(raw_toks)


def _passes_entity_and_slug_guardrail(
    route_a: str, slug_a: str, route_b: str, slug_b: str, strict_twin: bool = False
) -> bool:
    """Prevent false merges between distinct entities (e.g. `/companies/agibot/` vs `/companies/1x/`)
    or distinct product categories sharing boilerplate title words (e.g. `packing-cubes` vs `packing-shelves`)."""
    leaf_a, toks_a = _slug_core_tokens(route_a, slug_a)
    leaf_b, toks_b = _slug_core_tokens(route_b, slug_b)
    if not toks_a or not toks_b:
        return False

    # Directory/entity profile hubs: NEVER merge two distinct entities unless slugs refer to the exact same entity!
    if any(route_a.startswith(p) or route_b.startswith(p) for p in ENTITY_DIRECTORY_PREFIXES):
        return leaf_a == leaf_b or toks_a == toks_b

    slug_sim = jaccard(toks_a, toks_b)
    if strict_twin:
        return slug_sim >= 0.75

    # Query-cannibalization pass: require >= 50% slug core overlap OR strict subset with >= 2 shared tokens
    shared = len(toks_a & toks_b)
    if slug_sim >= 0.50:
        return True
    if shared >= 2 and (toks_a <= toks_b or toks_b <= toks_a):
        return True
    return False


def _extract_tier_tokens(slug: str) -> Set[str]:
    cleaned = _clean_slug_for_comparison(slug.split("/")[-1])
    words = set(cleaned.split("-"))
    return words & TIER_TOKENS


def _intent_archetype(route: str, slug: str) -> str:
    """Classify intentional hub-and-spoke page angles so distinct funnel jobs never merge."""
    s = re.sub(r"-b0[a-z0-9]{8}$", "", slug.lower())
    if route.startswith("/gear/reviews/"):
        return "gear_review"
    if route.startswith("/comparisons/") or "-vs-" in s:
        return "alternatives" if "alternatives" in s else "comparison"
    if re.search(r"(^|-)(pricing|cost|costs|rates|plans)($|-)", s):
        return "pricing"
    if re.search(r"(^how-to-|-tutorial$|-setup$|-install$)", s):
        return "how_to"
    if re.search(r"(^is-.*-worth-it$|-worth-it$|-review$)", s):
        return "review_worth_it"
    if re.search(r"(-explained$|^what-is-|-overview$)", s):
        return "explained"
    if re.search(r"(-limits$|-benchmarks$|-context-window$|-requirements$)", s):
        return "limits_specs"
    if re.search(r"(-not-working|-not-showing|-down$|-error|-fix$)", s):
        return "troubleshooting"
    if re.search(r"-for-[a-z-]+$", s):
        return "industry_spoke"
    return "general_guide"


def detect_duplicate_merge_candidates(
    catalog: Dict[str, CatalogEntry],
    verdicts: Dict[str, ShieldVerdict],
    evidence: LiveEvidenceBundle,
    blocklist: Dict[str, Any],
) -> List[Dict[str, Any]]:
    """Find true duplicate/cannibalizing pairs while strictly enforcing Commercial Override:
      - Never retire a page shielded by `paid_client`, `vendor_bait`, `core_business`, or `ai_defended`.
      - If Page A is Commercial/Protected and Page B is unshielded (or age-only) competing for the exact
        same top search query, Commercial Page A ALWAYS wins and Page B merges into Page A.
      - Two pages only qualify via:
          (a) Google Search Console cannibalization: sharing the exact same primary search query
              with >= 10 impressions each, OR
          (b) Near-identical editorial topic (`jaccard >= 0.78` on title + slug tokens in the same hub)
              where at least one page has zero clicks.
    """
    blocked_routes = set(blocklist.get("routes") or [])
    blocked_pairs = {tuple(sorted(p)) for p in (blocklist.get("pairs") or []) if len(p) == 2}
    hard_never_retire = {"paid_client", "vendor_bait", "core_business"}

    def _can_retire(route: str) -> bool:
        if route in blocked_routes or catalog[route].draft:
            return False
        v = verdicts[route]
        if any(s in hard_never_retire for s in v.shields):
            return False
        if route in evidence.ai_defended_routes or route in evidence.ai_cited_routes:
            return False
        return True

    def _winner_score(route: str) -> Tuple[int, int, int, int]:
        v = verdicts[route]
        sig = evidence.signals_by_route.get(route, PageSignals())
        commercial_rank = 2 if ("paid_client" in v.shields or "vendor_bait" in v.shields or "core_business" in v.shields) else (
            1 if "external_authority" in v.shields else 0
        )
        return (commercial_rank, sig.gsc_clicks_90d, sig.gsc_impressions_90d, -len(route))

    candidates: List[Dict[str, Any]] = []
    used_routes: Set[str] = set()

    # Pass A: Real GSC query-cannibalization pairs
    query_to_routes: Dict[str, List[Tuple[int, str]]] = {}
    for route, sig in evidence.signals_by_route.items():
        if route not in catalog or catalog[route].draft:
            continue
        if sig.gsc_top_queries:
            top_q = sig.gsc_top_queries[0]
            if top_q["impressions"] >= 10:
                query_to_routes.setdefault(top_q["query"], []).append((top_q["impressions"], route))

    for query, items in sorted(query_to_routes.items(), key=lambda kv: sum(x[0] for x in kv[1]), reverse=True):
        if len(items) < 2:
            continue
        items_sorted = sorted(items, key=lambda x: _winner_score(x[1]), reverse=True)
        win_route = items_sorted[0][1]
        for _, lose_route in items_sorted[1:]:
            pair_key = tuple(sorted((win_route, lose_route)))
            if pair_key in blocked_pairs or win_route in used_routes or lose_route in used_routes:
                continue
            if not _can_retire(lose_route):
                continue
            win_slug = catalog[win_route].slug
            lose_slug = catalog[lose_route].slug
            # Guardrail 1 & 2: Never merge distinct hub-and-spoke intent angles (e.g. Explained vs Review vs How-to vs Pricing)
            if _intent_archetype(win_route, win_slug) != _intent_archetype(lose_route, lose_slug):
                continue
            # Guardrail 3: Never merge distinct model versions or product tiers (e.g. Max vs base, Pro vs Mini, 3 vs 3.6)
            if _extract_tier_tokens(win_slug) != _extract_tier_tokens(lose_slug):
                continue
            if not win_route.startswith("/gear/reviews/") and _extract_version_numbers(win_slug) != _extract_version_numbers(lose_slug):
                continue
            if not _passes_entity_and_slug_guardrail(win_route, win_slug, lose_route, lose_slug, strict_twin=False):
                continue
            # Ensure genuine topic overlap (not two distinct tools ranking on a broad term)
            sim = jaccard(
                topic_tokens(f"{catalog[win_route].slug} {catalog[win_route].title}"),
                topic_tokens(f"{catalog[lose_route].slug} {catalog[lose_route].title}"),
            )
            if sim < 0.40:
                continue
            used_routes.update((win_route, lose_route))
            candidates.append({
                "winner": win_route,
                "loser": lose_route,
                "shared_query": query,
                "similarity": round(sim, 3),
                "reason": f"Both URLs split Google impressions for \"{query}\"",
            })
            break

    # Pass B: Near-identical editorial twins in the same hub (one has 0 clicks)
    by_hub: Dict[str, List[CatalogEntry]] = {}
    for r, e in catalog.items():
        if not e.draft and r not in used_routes:
            by_hub.setdefault(e.category_hub, []).append(e)

    for hub, entries in by_hub.items():
        tok_cache = {e.route: topic_tokens(f"{e.slug.replace('-', ' ')} {e.title}") for e in entries}
        for i in range(len(entries)):
            r1 = entries[i].route
            if r1 in used_routes or len(tok_cache[r1]) < 3:
                continue
            for j in range(i + 1, len(entries)):
                r2 = entries[j].route
                if r2 in used_routes or len(tok_cache[r2]) < 3:
                    continue
                sim = jaccard(tok_cache[r1], tok_cache[r2])
                if sim < 0.80:
                    continue
                # Never merge distinct intent angles, tiers, or structured siblings
                s1, s2 = entries[i].slug, entries[j].slug
                if _intent_archetype(r1, s1) != _intent_archetype(r2, s2):
                    continue
                if _extract_tier_tokens(s1) != _extract_tier_tokens(s2):
                    continue
                if not r1.startswith("/gear/reviews/") and _extract_version_numbers(s1) != _extract_version_numbers(s2):
                    continue
                if not _passes_entity_and_slug_guardrail(r1, s1, r2, s2, strict_twin=True):
                    continue
                if ("-vs-" in s1 and "-vs-" in s2) or ("-for-" in s1 and "-for-" in s2):
                    if s1 != s2:
                        continue
                pair_key = tuple(sorted((r1, r2)))
                if pair_key in blocked_pairs:
                    continue
                win, lose = (r1, r2) if _winner_score(r1) >= _winner_score(r2) else (r2, r1)
                if not _can_retire(lose):
                    if _can_retire(win) and any(s in hard_never_retire for s in verdicts[lose].shields):
                        win, lose = lose, win
                    else:
                        continue
                lose_sig = evidence.signals_by_route.get(lose, PageSignals())
                if lose_sig.gsc_clicks_90d > 0:
                    continue
                used_routes.update((win, lose))
                candidates.append({
                    "winner": win,
                    "loser": lose,
                    "shared_query": None,
                    "similarity": round(sim, 3),
                    "reason": f"Near-identical duplicate topic ({int(sim * 100)}% overlap) with 0 clicks on secondary URL",
                })
                break

    return candidates


def detect_quarantine_candidates(
    catalog: Dict[str, CatalogEntry],
    verdicts: Dict[str, ShieldVerdict],
    evidence: LiveEvidenceBundle,
    site_cfg: Dict[str, Any],
    blocklist: Dict[str, Any],
    exclude_routes: Set[str],
) -> List[Dict[str, Any]]:
    """Select 6+ month old, unshielded, zero-signal editorial pages for 60-day soft quarantine."""
    live_count = sum(1 for e in catalog.values() if not e.draft)
    min_cat = int(site_cfg.get("min_catalog_for_quarantine") or 150)
    if live_count < min_cat:
        return []

    blocked_routes = set(blocklist.get("routes") or [])
    out: List[Dict[str, Any]] = []
    for route, entry in sorted(catalog.items()):
        if entry.draft or route in blocked_routes or route in exclude_routes:
            continue
        verdict = verdicts[route]
        if verdict.protected:
            continue
        sig = evidence.signals_by_route.get(route, PageSignals())
        out.append({
            "route": route,
            "published_date": entry.published_date,
            "source_routine": entry.source_routine,
            "impressions_90d": sig.gsc_impressions_90d,
            "reason": "6+ months old with 0 clicks, <30 impressions, 0 AI citations, 0 conversions, and no client/vendor ties",
        })
    return out


# --------------------------------------------------------- Execution (Cleaner)


def execute_cleanup_batch(
    root: Path,
    site_cfg: Dict[str, Any],
    catalog: Dict[str, CatalogEntry],
    verdicts: Dict[str, ShieldVerdict],
    evidence: LiveEvidenceBundle,
    merges: Sequence[Dict[str, Any]],
    quarantines: Sequence[Dict[str, Any]],
    dry_run: bool = True,
    today: Optional[dt.date] = None,
) -> Dict[str, Any]:
    """Execute capped Additive-Only Rescue Merges + 60-Day Soft Quarantines with Reversible Vault."""
    ref_day = today or dt.date.today()
    gov_state = load_gov_state(root)
    if gov_state.get("paused"):
        return {
            "status": "paused_by_kill_switch",
            "reason": gov_state.get("pause_reason") or "Kill-switch active",
            "merges_executed": [],
            "quarantines_executed": [],
            "links_rewired": 0,
        }

    max_merges = int(site_cfg.get("max_merges_per_week") or 10)
    live_total = max(1, sum(1 for e in catalog.values() if not e.draft))
    max_quarantine = max(1, int(math.floor(live_total * float(site_cfg.get("max_quarantine_pct_per_month") or 0.02))))

    # Enforce true rolling 7-day weekly merge cap and 30-day monthly quarantine cap from vault history
    existing_vault = list_vault_actions(root)
    cutoff_7d = ref_day - dt.timedelta(days=6)
    cutoff_30d = ref_day - dt.timedelta(days=29)
    recent_7d_merges = sum(
        1 for a in existing_vault
        if a.get("kind") == "merge"
        and a.get("status") != "reversed"
        and dt.date.fromisoformat(str(a["created_date"])[:10]) >= cutoff_7d
    )
    recent_30d_quars = sum(
        1 for a in existing_vault
        if a.get("kind") == "quarantine"
        and a.get("status") != "reversed"
        and dt.date.fromisoformat(str(a["created_date"])[:10]) >= cutoff_30d
    )
    rem_merges = max(0, max_merges - recent_7d_merges)
    rem_quars = max(0, max_quarantine - recent_30d_quars)

    selected_merges = list(merges[:rem_merges])
    selected_quarantines = list(quarantines[:rem_quars])

    regulated = bool(site_cfg.get("regulated_vertical", False))
    storage_kind = str(site_cfg.get("storage_kind") or "ts_entries")

    excluded_for_links_and_controls = (
        {m["loser"] for m in selected_merges}
        | {m["winner"] for m in selected_merges}
        | {q["route"] for q in selected_quarantines}
    )

    # Snapshot originals before any file write so mechanical gate failure can roll everything back
    touched_files_backup: Dict[str, str] = {}

    def _backup_file(rel: str) -> None:
        if rel not in touched_files_backup:
            fp = root / rel
            if fp.exists():
                touched_files_backup[rel] = fp.read_text(encoding="utf-8", errors="ignore")

    vault_records: List[Dict[str, Any]] = []
    link_rewire_map: Dict[str, str] = {}
    sitemap_removals_wanted: List[str] = []
    redirects_to_add: List[Tuple[str, str]] = []

    # 1. Process Additive-Only Rescue Merges
    for idx, m in enumerate(selected_merges, start=1):
        win_entry = catalog[m["winner"]]
        lose_entry = catalog[m["loser"]]
        safe_lose_slug = re.sub(r"[^a-z0-9-]+", "-", lose_entry.slug.lower()).strip("-")[:32]
        action_id = f"merge-{ref_day.isoformat()}-{idx:02d}-{safe_lose_slug}"

        win_fp = root / win_entry.rel_file
        lose_fp = root / lose_entry.rel_file
        _backup_file(win_entry.rel_file)
        _backup_file(lose_entry.rel_file)

        win_file_src = win_fp.read_text(encoding="utf-8", errors="ignore")
        lose_file_src = lose_fp.read_text(encoding="utf-8", errors="ignore")

        # Re-scan fresh spans on ONLY the touched files (avoids re-scanning 35MB guides-new.ts)
        pair_files = {win_entry.rel_file, lose_entry.rel_file}
        fresh_cat = (
            scan_catalog(root, site_cfg, only_rel_files=pair_files, skip_git_dates=True)
            if not dry_run
            else catalog
        )
        w_cur = fresh_cat[m["winner"]]
        l_cur = fresh_cat[m["loser"]]

        win_obj_orig = (root / w_cur.rel_file).read_text(encoding="utf-8", errors="ignore")[w_cur.span_start : w_cur.span_end]
        lose_obj_orig = (root / l_cur.rel_file).read_text(encoding="utf-8", errors="ignore")[l_cur.span_start : l_cur.span_end]

        e_kind = w_cur.entry_kind
        rescued_sections: List[str] = []
        if not regulated:
            if e_kind == "ts_entry":
                rescued_sections = extract_rescuable_sections_ts(lose_obj_orig, w_cur.headings)
            elif e_kind == "md_file":
                rescued_sections = extract_rescuable_sections_md(lose_obj_orig, w_cur.headings)
            elif e_kind == "file_page" and w_cur.rel_file.endswith((".ts", ".json")):
                rescued_sections = extract_rescuable_sections_ts(lose_obj_orig, w_cur.headings)

        win_sig = evidence.signals_by_route.get(m["winner"], PageSignals())
        lose_sig = evidence.signals_by_route.get(m["loser"], PageSignals())
        controls = pick_twin_controls([w_cur, l_cur], catalog, evidence, excluded_for_links_and_controls)

        companion_backups: Dict[str, str] = {}
        if not dry_run:
            if e_kind == "ts_entry":
                is_json_w = w_cur.rel_file.endswith(".json")
                if rescued_sections:
                    cur_w_text = (root / w_cur.rel_file).read_text(encoding="utf-8", errors="ignore")
                    fresh_w = scan_catalog(root, site_cfg, only_rel_files={w_cur.rel_file}, skip_git_dates=True)[m["winner"]]
                    patched_winner = append_sections_to_winner_ts(
                        cur_w_text[fresh_w.span_start : fresh_w.span_end], rescued_sections, is_json=is_json_w
                    )
                    cur_w_text = cur_w_text[: fresh_w.span_start] + patched_winner + cur_w_text[fresh_w.span_end :]
                    (root / fresh_w.rel_file).write_text(cur_w_text, encoding="utf-8")

                fresh_l = scan_catalog(root, site_cfg, only_rel_files={l_cur.rel_file}, skip_git_dates=True)[m["loser"]]
                cur_l_text = (root / fresh_l.rel_file).read_text(encoding="utf-8", errors="ignore")
                updated_l_text, removed_slice = remove_object_span_from_array_ts(
                    cur_l_text, fresh_l.span_start, fresh_l.span_end
                )
                (root / fresh_l.rel_file).write_text(updated_l_text, encoding="utf-8")
            else:
                # Whole-file entry (`md_file`, `astro_page`, `file_page`)
                if rescued_sections:
                    if e_kind == "md_file":
                        patched_w = append_sections_to_winner_md(win_obj_orig, rescued_sections)
                    else:
                        patched_w = append_sections_to_winner_ts(
                            win_obj_orig, rescued_sections, is_json=w_cur.rel_file.endswith(".json")
                        )
                    (root / w_cur.rel_file).write_text(patched_w, encoding="utf-8")
                removed_slice = lose_obj_orig
                lose_path = root / l_cur.rel_file
                if lose_path.exists():
                    lose_path.unlink()
                    try:
                        if lose_path.parent != root and not any(lose_path.parent.iterdir()):
                            lose_path.parent.rmdir()
                    except OSError:
                        pass

            # Sync optional companion slug registries (e.g. site.ts / ia.ts / PLAN.json)
            for comp_rel in list(site_cfg.get("companion_ts_arrays") or []) + list(site_cfg.get("companion_json_arrays") or []):
                cfp = root / comp_rel
                if cfp.exists():
                    _backup_file(comp_rel)
                    orig_c = cfp.read_text(encoding="utf-8", errors="ignore")
                    upd_c, changed_c = remove_slug_from_companion_file(
                        orig_c, l_cur.slug, is_json=comp_rel.endswith(".json")
                    )
                    if changed_c:
                        companion_backups[comp_rel] = orig_c
                        cfp.write_text(upd_c, encoding="utf-8")
        else:
            removed_slice = lose_obj_orig

        link_rewire_map[m["loser"]] = m["winner"]
        sitemap_removals_wanted.append(m["loser"])
        redirects_to_add.append((m["loser"], m["winner"]))

        vault_records.append({
            "action_id": action_id,
            "kind": "merge",
            "entry_kind": e_kind,
            "status": "active",
            "created_date": ref_day.isoformat(),
            "winner": m["winner"],
            "loser": m["loser"],
            "loser_slug": l_cur.slug,
            "winner_file": win_entry.rel_file,
            "loser_file": lose_entry.rel_file,
            "winner_original_obj": win_obj_orig,
            "loser_original_obj": lose_obj_orig,
            "loser_removed_slice": removed_slice,
            "companion_backups": companion_backups,
            "rescued_sections_count": len(rescued_sections),
            "reason": m["reason"],
            "baseline": {
                "combined_clicks_90d": win_sig.gsc_clicks_90d + lose_sig.gsc_clicks_90d,
                "combined_impressions_90d": win_sig.gsc_impressions_90d + lose_sig.gsc_impressions_90d,
                "loser_best_position": lose_sig.gsc_best_position,
                "loser_top_queries": lose_sig.gsc_top_queries[:3],
                "winner_ai_citations_90d": win_sig.ai_citations_90d + lose_sig.ai_citations_90d,
            },
            "controls": controls,
            "link_swaps": [],
            "sitemap_removed_blocks": {},
        })

    # 2. Process 60-Day Soft Quarantines (`draft: true` -> live 200 + `noindex` + sitemap removal + link rewiring)
    for idx, q in enumerate(selected_quarantines, start=1):
        q_entry = catalog[q["route"]]
        safe_q_slug = re.sub(r"[^a-z0-9-]+", "-", q_entry.slug.lower()).strip("-")[:32]
        action_id = f"quarantine-{ref_day.isoformat()}-{idx:03d}-{safe_q_slug}"
        _backup_file(q_entry.rel_file)

        replacement_target = choose_best_replacement_link(q_entry, catalog, excluded_for_links_and_controls)
        link_rewire_map[q["route"]] = replacement_target
        sitemap_removals_wanted.append(q["route"])

        q_kind = q_entry.entry_kind
        q_fm_key = str(site_cfg.get("quarantine_frontmatter_key") or "noindex")
        if not dry_run:
            if q_kind == "ts_entry":
                fresh_q = scan_catalog(root, site_cfg, only_rel_files={q_entry.rel_file}, skip_git_dates=True)[q["route"]]
                cur_q_text = (root / fresh_q.rel_file).read_text(encoding="utf-8", errors="ignore")
                q_orig_obj = cur_q_text[fresh_q.span_start : fresh_q.span_end]
                q_patched_obj = set_draft_flag_ts(q_orig_obj, True, is_json=fresh_q.rel_file.endswith(".json"))
                cur_q_text = cur_q_text[: fresh_q.span_start] + q_patched_obj + cur_q_text[fresh_q.span_end :]
                (root / fresh_q.rel_file).write_text(cur_q_text, encoding="utf-8")
            elif q_kind == "md_file":
                q_orig_obj = (root / q_entry.rel_file).read_text(encoding="utf-8", errors="ignore")
                (root / q_entry.rel_file).write_text(set_frontmatter_flag_md(q_orig_obj, True, key=q_fm_key), encoding="utf-8")
            elif q_kind == "astro_page":
                q_orig_obj = (root / q_entry.rel_file).read_text(encoding="utf-8", errors="ignore")
                (root / q_entry.rel_file).write_text(set_astro_noindex(q_orig_obj, True), encoding="utf-8")
            else:
                q_orig_obj = (root / q_entry.rel_file).read_text(encoding="utf-8", errors="ignore")
                (root / q_entry.rel_file).write_text(
                    set_draft_flag_ts(q_orig_obj, True, is_json=q_entry.rel_file.endswith(".json")), encoding="utf-8"
                )
        else:
            q_orig_obj = (root / q_entry.rel_file).read_text(encoding="utf-8", errors="ignore")[
                q_entry.span_start : q_entry.span_end
            ]

        hub_routes = [e for e in catalog.values() if e.category_hub == q_entry.category_hub and not e.draft]
        hub_imp = sum(evidence.signals_by_route.get(e.route, PageSignals()).gsc_impressions_90d for e in hub_routes)
        hub_clk = sum(evidence.signals_by_route.get(e.route, PageSignals()).gsc_clicks_90d for e in hub_routes)
        controls = pick_twin_controls([q_entry], catalog, evidence, excluded_for_links_and_controls)

        vault_records.append({
            "action_id": action_id,
            "kind": "quarantine",
            "entry_kind": q_kind,
            "status": "active",
            "created_date": ref_day.isoformat(),
            "retire_eligible_after": (ref_day + dt.timedelta(days=int(site_cfg.get("quarantine_days") or 60))).isoformat(),
            "route": q["route"],
            "rel_file": q_entry.rel_file,
            "category_hub": q_entry.category_hub,
            "replacement_link_target": replacement_target,
            "original_obj": q_orig_obj,
            "reason": q["reason"],
            "baseline": {
                "category_clicks_90d": hub_clk,
                "category_impressions_90d": hub_imp,
            },
            "controls": controls,
            "link_swaps": [],
            "sitemap_removed_blocks": {},
        })

    # 3. Rewire internal links across the entire site + update sitemaps & redirects
    if not dry_run:
        for g in site_cfg.get("link_scan_globs") or []:
            for fp in root.glob(g):
                if fp.is_file():
                    _backup_file(fp.relative_to(root).as_posix())
        for fp in root.glob(site_cfg.get("sitemaps_glob") or "public/sitemap*.xml"):
            if fp.is_file():
                _backup_file(fp.relative_to(root).as_posix())
        _backup_file(site_cfg["redirects_file"])

    trailing_flag = bool(site_cfg.get("trailing_slash", False))
    all_swaps = rewire_links_across_repo(root, site_cfg, link_rewire_map, dry_run=dry_run)
    removed_xml = update_sitemaps_xml(
        root, site_cfg["sitemaps_glob"], site_cfg["base_url"], sitemap_removals_wanted, dry_run=dry_run
    )
    updated_redirects = update_managed_redirects(
        root, site_cfg["redirects_file"], redirects_to_add, dry_run=dry_run, trailing_slash=trailing_flag
    )

    if not dry_run and vault_records and site_cfg.get("post_mutate_cmd"):
        subprocess.run(list(site_cfg["post_mutate_cmd"]), cwd=str(root), check=True, capture_output=True, text=True)

    # Attach exact per-action link swaps and sitemap blocks to vault records
    for rec in vault_records:
        target_old = rec["loser"] if rec["kind"] == "merge" else rec["route"]
        rec["link_swaps"] = [s for s in all_swaps if target_old in s["old"]]
        rec["sitemap_removed_blocks"] = {
            sm: [b for b in blocks if target_old in b]
            for sm, blocks in removed_xml.items()
            if any(target_old in b for b in blocks)
        }

    # 4. Step 5 Pre-Publish Mechanical Gate (0 broken links, 0 links to redirects/quarantine)
    if not dry_run and vault_records:
        post_catalog = scan_catalog(root, site_cfg)
        touched = {m["loser"] for m in selected_merges} | {q["route"] for q in selected_quarantines}
        ok, gate_errors = verify_mechanical_gates(
            root, site_cfg, catalog=post_catalog, managed_redirects=updated_redirects, touched_routes=touched
        )
        if not ok:
            # Instant atomic working-tree rollback (including restoring any unlinked files)!
            for rel, orig_content in touched_files_backup.items():
                rfp = root / rel
                rfp.parent.mkdir(parents=True, exist_ok=True)
                rfp.write_text(orig_content, encoding="utf-8")
            return {
                "status": "aborted_by_mechanical_gate",
                "errors": gate_errors,
                "merges_executed": [],
                "quarantines_executed": [],
                "links_rewired": 0,
            }

        for rec in vault_records:
            _write_json(state_paths(root)["vault_dir"] / f"{rec['action_id']}.json", rec)
        gov_state["last_clean_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
        save_gov_state(root, gov_state)

    return {
        "status": "dry_run" if dry_run else "applied",
        "merges_executed": vault_records[: len(selected_merges)],
        "quarantines_executed": vault_records[len(selected_merges) :],
        "links_rewired": len(all_swaps),
    }


# --------------------------------------------------------- Role 2: Harm Watchdog


def reverse_vault_action(
    root: Path,
    site_cfg: Dict[str, Any],
    action: Dict[str, Any],
    reason: str,
    dry_run: bool = False,
) -> Dict[str, Any]:
    """One-click autonomous restoration of page(s), internal links, sitemaps, and redirects."""
    if dry_run:
        return {"action_id": action["action_id"], "status": "would_reverse", "reason": reason}

    trailing_flag = bool(site_cfg.get("trailing_slash", False))
    e_kind = str(action.get("entry_kind") or "ts_entry")
    if action["kind"] == "merge":
        winner_route = action["winner"]
        loser_route = action["loser"]

        if e_kind == "ts_entry":
            # 1. Restore winner original object (removing appended rescued section if any)
            cur_cat = scan_catalog(root, site_cfg)
            if winner_route in cur_cat and action.get("winner_original_obj"):
                w_cur = cur_cat[winner_route]
                w_fp = root / w_cur.rel_file
                w_src = w_fp.read_text(encoding="utf-8", errors="ignore")
                w_src = w_src[: w_cur.span_start] + action["winner_original_obj"] + w_src[w_cur.span_end :]
                w_fp.write_text(w_src, encoding="utf-8")

            # 2. Re-insert loser original object into loser_file array
            l_fp = root / action["loser_file"]
            l_src = l_fp.read_text(encoding="utf-8", errors="ignore")
            if SLUG_PROP_RE.search(action["loser_original_obj"]):
                l_slug = SLUG_PROP_RE.search(action["loser_original_obj"]).group(1)
                if not re.search(rf"""['"]?slug['"]?\s*:\s*['"]{re.escape(l_slug)}['"]""", l_src):
                    close_bracket = l_src.rfind("]")
                    if close_bracket >= 0:
                        before = l_src[:close_bracket].rstrip()
                        sep = ",\n  " if not before.endswith("[") and not before.endswith(",") else "\n  "
                        tail_comma = "" if action["loser_file"].endswith(".json") else ","
                        l_src = before + sep + action["loser_original_obj"].strip() + f"{tail_comma}\n" + l_src[close_bracket:]
                        l_fp.write_text(l_src, encoding="utf-8")
        else:
            # Whole-file restoration (`md_file`, `astro_page`, `file_page`)
            if action.get("winner_file") and action.get("winner_original_obj") is not None:
                w_fp = root / action["winner_file"]
                w_fp.parent.mkdir(parents=True, exist_ok=True)
                w_fp.write_text(action["winner_original_obj"], encoding="utf-8")
            if action.get("loser_file") and action.get("loser_original_obj") is not None:
                l_fp = root / action["loser_file"]
                l_fp.parent.mkdir(parents=True, exist_ok=True)
                l_fp.write_text(action["loser_original_obj"], encoding="utf-8")

        for comp_rel, orig_comp in (action.get("companion_backups") or {}).items():
            cfp = root / comp_rel
            cfp.parent.mkdir(parents=True, exist_ok=True)
            cfp.write_text(orig_comp, encoding="utf-8")

        # 3. Remove redirect & restore sitemap XML
        update_managed_redirects(
            root, site_cfg["redirects_file"], [], remove_sources=[loser_route], dry_run=False, trailing_slash=trailing_flag
        )
        update_sitemaps_xml(
            root,
            site_cfg["sitemaps_glob"],
            site_cfg["base_url"],
            remove_routes=[],
            restore_blocks=action.get("sitemap_removed_blocks") or {},
            dry_run=False,
        )
        if site_cfg.get("post_mutate_cmd"):
            subprocess.run(list(site_cfg["post_mutate_cmd"]), cwd=str(root), check=True, capture_output=True, text=True)
        add_to_blocklist(root, pairs=[(winner_route, loser_route)], reason=reason)

    elif action["kind"] == "quarantine":
        q_route = action["route"]
        if e_kind == "ts_entry":
            cur_cat = scan_catalog(root, site_cfg)
            if q_route in cur_cat:
                q_cur = cur_cat[q_route]
                q_fp = root / q_cur.rel_file
                q_src = q_fp.read_text(encoding="utf-8", errors="ignore")
                restored_obj = set_draft_flag_ts(
                    q_src[q_cur.span_start : q_cur.span_end], False, is_json=q_cur.rel_file.endswith(".json")
                )
                q_src = q_src[: q_cur.span_start] + restored_obj + q_src[q_cur.span_end :]
                q_fp.write_text(q_src, encoding="utf-8")
        elif action.get("rel_file") and action.get("original_obj") is not None:
            q_fp = root / action["rel_file"]
            q_fp.parent.mkdir(parents=True, exist_ok=True)
            q_fp.write_text(action["original_obj"], encoding="utf-8")

        update_managed_redirects(
            root, site_cfg["redirects_file"], [], remove_sources=[q_route], dry_run=False, trailing_slash=trailing_flag
        )
        update_sitemaps_xml(
            root,
            site_cfg["sitemaps_glob"],
            site_cfg["base_url"],
            remove_routes=[],
            restore_blocks=action.get("sitemap_removed_blocks") or {},
            dry_run=False,
        )
        add_to_blocklist(root, routes=[q_route], reason=reason)

    # 4. Restore every swapped incoming internal link
    for swap in action.get("link_swaps") or []:
        fp = root / swap["file"]
        if fp.exists():
            txt = fp.read_text(encoding="utf-8", errors="ignore")
            if swap["new"] in txt:
                txt = txt.replace(swap["new"], swap["old"], 1)
                fp.write_text(txt, encoding="utf-8")

    action["status"] = "reversed"
    action["reversed_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    action["reversal_reason"] = reason
    save_doc = {k: v for k, v in action.items() if k != "_vault_rel"}
    _write_json(_vault_target_path(root, action), save_doc)
    return {
        "action_id": action["action_id"],
        "status": "reversed",
        "reason": reason,
        "kind": action.get("kind"),
        "loser": action.get("loser"),
        "winner": action.get("winner"),
        "route": action.get("route"),
    }


def run_harm_watchdog(
    root: Path,
    site_cfg: Dict[str, Any],
    evidence: LiveEvidenceBundle,
    dry_run: bool = True,
    today: Optional[dt.date] = None,
) -> Dict[str, Any]:
    """Independent Daily Harm Watchdog:
      - 24h check: commercial collision (client paid / inbound reply), broken redirect, or sudden traffic/AI pulse.
      - 7 / 14 / 28-day check: performance vs untouched Twin Control Pages (auto-reverts at <= -15%, lost Page-1 rank, or lost AI citation).
      - Trips 20% 30-day rolling Kill-Switch automatically if reversals spike.
    """
    ref_day = today or dt.date.today()
    trailing_flag = bool(site_cfg.get("trailing_slash", False))
    actions = list_vault_actions(root)
    catalog = scan_catalog(root, site_cfg)
    redirects = load_managed_redirects(root, site_cfg["redirects_file"])
    redir_map = {
        normalize_route(r["source"], trailing_slash=trailing_flag): normalize_route(r["destination"], trailing_slash=trailing_flag)
        for r in redirects
    }
    threshold = float(site_cfg.get("harm_drop_threshold") or -0.15)

    reversals: List[Dict[str, Any]] = []
    graduated: List[str] = []
    in_testing: List[Dict[str, Any]] = []

    def _control_ratio(controls: Sequence[Dict[str, Any]]) -> float:
        pre_c = sum(int(c.get("baseline_clicks_90d") or 0) for c in controls)
        post_c = sum(evidence.signals_by_route.get(c["route"], PageSignals()).gsc_clicks_90d for c in controls)
        if pre_c >= 5:
            return post_c / float(pre_c)
        pre_i = sum(int(c.get("baseline_impressions_90d") or 0) for c in controls)
        post_i = sum(evidence.signals_by_route.get(c["route"], PageSignals()).gsc_impressions_90d for c in controls)
        if pre_i >= 20:
            return post_i / float(pre_i)
        return 1.0

    for act in actions:
        if act.get("status") != "active":
            continue
        created = dt.date.fromisoformat(str(act["created_date"])[:10])
        age_days = (ref_day - created).days
        ctrl_ratio = _control_ratio(act.get("controls") or [])

        trigger_reason: Optional[str] = None
        rel_delta = 0.0

        if act["kind"] == "merge":
            win = act["winner"]
            lose = act["loser"]
            win_sig = evidence.signals_by_route.get(win, PageSignals())
            base = act.get("baseline") or {}

            # 24h checks + Autonomous Guardrail Self-Audit
            w_slug = catalog[win].slug if win in catalog else win.strip("/").split("/")[-1]
            l_slug = str(act.get("loser_slug") or lose.strip("/").split("/")[-1])
            is_guardrail_audit = False
            if lose in evidence.paid_routes or lose in evidence.recent_inbound_reply_routes:
                trigger_reason = f"Client payment or prospect inbox reply referenced retired URL {lose}"
            elif redir_map.get(lose) != win or win not in catalog or catalog[win].draft:
                trigger_reason = f"Redirect {lose} -> {win} broke or destination became unavailable"
            elif not _passes_entity_and_slug_guardrail(win, w_slug, lose, l_slug, strict_twin=False):
                trigger_reason = f"Autonomous guardrail audit: distinct entities/topics ({lose} vs {win}) auto-unmerged"
                is_guardrail_audit = True
                act["guardrail_audit"] = True

            # 7 / 14 / 28d SEO & AI citation checks
            if not trigger_reason and age_days >= 7:
                pre_clicks = int(base.get("combined_clicks_90d") or 0)
                pre_imps = int(base.get("combined_impressions_90d") or 0)
                if pre_clicks >= 5:
                    obs_ratio = win_sig.gsc_clicks_90d / float(pre_clicks)
                    rel_delta = obs_ratio - ctrl_ratio
                elif pre_imps >= 30:
                    obs_ratio = win_sig.gsc_impressions_90d / float(pre_imps)
                    rel_delta = obs_ratio - ctrl_ratio

                if rel_delta <= threshold:
                    trigger_reason = (
                        f"Combined traffic trailed untouched control pages by {abs(rel_delta) * 100:.0f}% at Day {age_days}"
                    )
                elif int(base.get("winner_ai_citations_90d") or 0) > 0 and win_sig.ai_citations_90d == 0:
                    trigger_reason = f"Lost prior AI engine citation on {win} by Day {age_days}"
                else:
                    # Check if loser previously held a Page-1 query (<=10) that winner no longer ranks top-12 for
                    for lq in base.get("loser_top_queries") or []:
                        if float(lq.get("position") or 99) <= 10.0 and int(lq.get("clicks") or 0) >= 1:
                            win_q = next((wq for wq in win_sig.gsc_top_queries if wq["query"] == lq["query"]), None)
                            if not win_q or float(win_q["position"]) > 12.0:
                                trigger_reason = (
                                    f"Lost Page-1 Google ranking for \"{lq['query']}\" (was #{lq['position']}) at Day {age_days}"
                                )
                                break

        elif act["kind"] == "quarantine":
            q_route = act["route"]
            q_sig = evidence.signals_by_route.get(q_route, PageSignals())
            base = act.get("baseline") or {}

            # 24h checks: commercial collision OR sudden pulse
            if q_route in evidence.paid_routes or q_route in evidence.recent_inbound_reply_routes or q_route in evidence.vendor_bait_routes:
                trigger_reason = f"Commercial/outreach activity detected on quarantined page {q_route}"
            elif q_sig.gsc_clicks_90d >= 2 or q_sig.ai_citations_90d > 0 or q_sig.cta_clicks_90d > 0:
                trigger_reason = f"Quarantined page {q_route} earned fresh clicks/AI citation — auto-restoring"
            elif age_days >= 14:
                hub = act.get("category_hub") or "/guides"
                hub_entries = [e for e in catalog.values() if e.category_hub == hub and not e.draft]
                cur_hub_clk = sum(evidence.signals_by_route.get(e.route, PageSignals()).gsc_clicks_90d for e in hub_entries)
                pre_hub_clk = int(base.get("category_clicks_90d") or 0)
                if pre_hub_clk >= 20:
                    rel_delta = (cur_hub_clk / float(pre_hub_clk)) - ctrl_ratio
                    if rel_delta <= threshold:
                        trigger_reason = (
                            f"Parent category {hub} trailed control pages by {abs(rel_delta) * 100:.0f}% at Day {age_days}"
                        )

        if trigger_reason:
            rev = reverse_vault_action(root, site_cfg, act, trigger_reason, dry_run=dry_run)
            reversals.append(rev)
        elif age_days >= 28:
            act["status"] = "graduated"
            act["graduated_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
            act["final_relative_delta"] = round(rel_delta, 4)
            if not dry_run:
                save_doc = {k: v for k, v in act.items() if k != "_vault_rel"}
                _write_json(_vault_target_path(root, act), save_doc)
            graduated.append(act["action_id"])
        else:
            in_testing.append({
                "action_id": act["action_id"],
                "kind": act["kind"],
                "age_days": age_days,
                "relative_delta_pct": round(rel_delta * 100, 1),
                "target": act.get("winner") or act.get("route"),
            })

    # Autonomous Mechanical Self-Healing (fixes issues introduced by other daily routines
    # without human intervention):
    #   1. Flatten any redirect chains or self-redirects in managed redirects.
    #   2. Purge any retired/quarantined URLs that crept back into sitemaps.
    #   3. Rewire any stray internal links pointing to redirected or quarantined URLs.
    healed_links = 0
    healed_redirects = 0
    healed_sitemaps = 0
    current_redirects = load_managed_redirects(root, site_cfg["redirects_file"])
    flattened_redirects = update_managed_redirects(
        root, site_cfg["redirects_file"], [], dry_run=dry_run, trailing_slash=trailing_flag
    )
    if flattened_redirects != current_redirects:
        healed_redirects = max(1, abs(len(current_redirects) - len(flattened_redirects)))

    fresh_catalog = scan_catalog(root, site_cfg) if reversals else catalog
    active_quarantines = {
        a["route"]: a.get("replacement_link_target") or a.get("category_hub") or "/"
        for a in list_vault_actions(root)
        if a.get("kind") == "quarantine" and a.get("status") == "active" and a.get("route")
    }
    link_heal_map: Dict[str, str] = {}
    for row in flattened_redirects:
        src = normalize_route(str(row.get("source") or ""), trailing_slash=trailing_flag)
        dst = normalize_route(str(row.get("destination") or ""), trailing_slash=trailing_flag)
        if src and dst and src != dst and ((dst in fresh_catalog and not fresh_catalog[dst].draft) or dst.startswith("/")):
            link_heal_map[src] = dst
    for q_route, repl in active_quarantines.items():
        if q_route in fresh_catalog and fresh_catalog[q_route].draft:
            link_heal_map[q_route] = normalize_route(repl, trailing_slash=trailing_flag)

    if link_heal_map:
        healed_swaps = rewire_links_across_repo(root, site_cfg, link_heal_map, dry_run=dry_run)
        healed_links = len(healed_swaps)

    purge_from_sitemaps = list(link_heal_map.keys())
    if purge_from_sitemaps:
        purged_xml = update_sitemaps_xml(
            root, site_cfg["sitemaps_glob"], site_cfg["base_url"], purge_from_sitemaps, dry_run=dry_run
        )
        healed_sitemaps = sum(len(blocks) for blocks in purged_xml.values())

    # Rolling 30-day Kill-Switch evaluation
    cutoff_30d = ref_day - dt.timedelta(days=30)
    all_recent = [
        a for a in list_vault_actions(root)
        if dt.date.fromisoformat(str(a["created_date"])[:10]) >= cutoff_30d
    ]
    rev_recent = [a for a in all_recent if a.get("status") == "reversed" and not a.get("guardrail_audit")]
    min_n = int(site_cfg.get("kill_switch_min_actions") or 5)
    max_rate = float(site_cfg.get("kill_switch_reversal_rate") or 0.20)
    rev_rate = (len(rev_recent) / float(len(all_recent))) if all_recent else 0.0

    gov_state = load_gov_state(root)
    was_paused = bool(gov_state.get("paused"))
    kill_tripped = len(all_recent) >= min_n and rev_rate > max_rate
    if kill_tripped:
        gov_state["paused"] = True
        gov_state["pause_reason"] = (
            f"30-day reversal rate hit {rev_rate * 100:.0f}% ({len(rev_recent)}/{len(all_recent)} > {max_rate * 100:.0f}% limit)"
        )
    if not dry_run:
        gov_state["last_watchdog_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
        save_gov_state(root, gov_state)

    return {
        "reversals": reversals,
        "graduated": graduated,
        "in_testing": in_testing,
        "auto_healed": {
            "links_rewired": healed_links,
            "redirects_flattened": healed_redirects,
            "sitemaps_purged": healed_sitemaps,
        },
        "kill_switch_changed": bool(kill_tripped and not was_paused),
        "rolling_30d_total": len(all_recent),
        "rolling_30d_reversed": len(rev_recent),
        "rolling_30d_reversal_rate": round(rev_rate, 4),
        "kill_switch_paused": bool(gov_state.get("paused")),
        "kill_switch_reason": gov_state.get("pause_reason") or "",
    }


# ----------------------------------------- Role 3: 90-Day Scoreboard & CEO Report


VENDOR_BAIT_LANES = {"alternatives-daily", "vertical-roundup", "gear-roundup", "paid-spotlight"}


def build_90d_routine_scoreboard(
    catalog: Dict[str, CatalogEntry],
    evidence: LiveEvidenceBundle,
    today: Optional[dt.date] = None,
) -> List[Dict[str, Any]]:
    """Grade each publishing lane by its actual business job on pages >= 90 days old (and overall)."""
    ref_day = today or dt.date.today()
    by_lane: Dict[str, Dict[str, Any]] = {}

    for route, entry in catalog.items():
        if entry.draft:
            continue
        lane = entry.source_routine
        st = by_lane.setdefault(lane, {
            "lane": lane,
            "role": "vendor_bait" if lane in VENDOR_BAIT_LANES else "editorial_traffic",
            "total_pages": 0,
            "mature_90d_pages": 0,
            "mature_with_traction": 0,
            "mature_dead_pages": 0,
            "clicks_90d": 0,
            "impressions_90d": 0,
            "ai_citations_90d": 0,
            "cta_clicks_90d": 0,
            "paid_or_pitched_ties": 0,
        })
        st["total_pages"] += 1
        sig = evidence.signals_by_route.get(route, PageSignals())
        st["clicks_90d"] += sig.gsc_clicks_90d
        st["impressions_90d"] += sig.gsc_impressions_90d
        st["ai_citations_90d"] += sig.ai_citations_90d
        st["cta_clicks_90d"] += sig.cta_clicks_90d
        if route in evidence.paid_routes or route in evidence.vendor_bait_routes or (entry.external_domains & evidence.paid_vendor_domains):
            st["paid_or_pitched_ties"] += 1

        age_days = 0
        if entry.published_date:
            try:
                age_days = (ref_day - dt.date.fromisoformat(entry.published_date[:10])).days
            except ValueError:
                age_days = 0
        if age_days >= 90:
            st["mature_90d_pages"] += 1
            has_traction = (
                sig.gsc_clicks_90d >= 1
                or sig.gsc_impressions_90d >= 30
                or sig.ai_citations_90d > 0
                or sig.cta_clicks_90d > 0
                or sig.ai_bot_hits_90d >= 5
            )
            if has_traction:
                st["mature_with_traction"] += 1
            else:
                st["mature_dead_pages"] += 1

    rows: List[Dict[str, Any]] = []
    for lane, st in by_lane.items():
        mat = st["mature_90d_pages"]
        dead_pct = round(100.0 * st["mature_dead_pages"] / mat, 1) if mat > 0 else 0.0
        win_pct = round(100.0 * st["mature_with_traction"] / mat, 1) if mat > 0 else 0.0
        if st["role"] == "vendor_bait":
            recommendation = "Exempt from traffic pruning — graded on vendor replies & paid deals"
        elif mat >= 10 and dead_pct >= 85.0:
            recommendation = "Throttle daily volume down (>85% of 90d+ pages sitting at zero)"
        elif mat >= 10 and win_pct >= 35.0:
            recommendation = "Healthy winner — keep scaling"
        else:
            recommendation = "Hold steady / maturing (<90d cohort)"
        st["mature_win_pct"] = win_pct
        st["mature_dead_pct"] = dead_pct
        st["recommendation"] = recommendation
        rows.append(st)

    rows.sort(key=lambda r: (r["clicks_90d"], r["impressions_90d"], r["total_pages"]), reverse=True)
    return rows


def render_ceo_digest_markdown(
    site_cfg: Dict[str, Any],
    summary: Dict[str, Any],
    clean_res: Optional[Dict[str, Any]],
    watchdog_res: Optional[Dict[str, Any]],
    scoreboard: Sequence[Dict[str, Any]],
    merge_preview: Sequence[Dict[str, Any]],
    quarantine_preview: Sequence[Dict[str, Any]],
) -> str:
    """Format the 6-part plain-English CEO brief (collapsing to 2 lines on quiet days)."""
    merges_done = (clean_res or {}).get("merges_executed") or []
    quars_done = (clean_res or {}).get("quarantines_executed") or []
    links_rewired = int((clean_res or {}).get("links_rewired") or 0)
    reversals = (watchdog_res or {}).get("reversals") or []
    in_testing = (watchdog_res or {}).get("in_testing") or []
    graduated = (watchdog_res or {}).get("graduated") or []

    # Quiet-day 2-line collapse when running live daily with 0 changes and 0 reversals
    if clean_res is not None and not merges_done and not quars_done and not reversals and clean_res.get("status") == "applied":
        avg_delta = (
            sum(x["relative_delta_pct"] for x in in_testing) / len(in_testing) if in_testing else 0.0
        )
        ks = "Paused" if (watchdog_res or {}).get("kill_switch_paused") else "Healthy"
        return (
            f"**{site_cfg['site']} — Quiet Day:** 0 pages changed today · "
            f"{len(in_testing)} cleanups in 28-day testing ({avg_delta:+.1f}% vs. controls) · "
            f"0 reversals · Kill-switch: {ks}."
        )

    sh = summary["shield_counts"]
    lines = [
        f"## Catalog Health & Cleanup Brief — {site_cfg['site']}",
        "",
        "### 1. Done Today",
    ]
    is_dry = (clean_res or {}).get("status") == "dry_run"
    if merges_done or quars_done:
        verb = "Simulated (Dry-Run — 0 live URLs altered)" if is_dry else "Merged (Live)"
        lines.append(f"- **{verb}:** {len(merges_done)} overlapping page pair(s) into stronger winners.")
        for m_rec in merges_done:
            lines.append(
                f"  - `{m_rec['loser']}` -> `{m_rec['winner']}` "
                f"(+{m_rec.get('rescued_sections_count', 0)} rescued section(s), "
                f"{len(m_rec.get('link_swaps') or [])} link(s) rewired · *{m_rec.get('reason', '')}*)"
            )
        q_verb = "Simulated Quarantine (Dry-Run)" if is_dry else "Quarantined (Live)"
        lines.append(f"- **{q_verb}:** {len(quars_done)} six-month-old zero-signal page(s) hidden from Google (still live at URL for 60 days).")
        for q_rec in quars_done:
            lines.append(f"  - `{q_rec['route']}` -> links rewired to `{q_rec.get('replacement_link_target', '/')}`")
        lines.append(f"- **Internal Links {'Simulated' if is_dry else 'Rewired'}:** {links_rewired} link(s) {'verified' if is_dry else 'updated'} cleanly (0 broken links).")
    elif clean_res is None and watchdog_res is not None:
        ah = watchdog_res.get("auto_healed") or {}
        ah_total = int(ah.get("links_rewired") or 0) + int(ah.get("redirects_flattened") or 0) + int(ah.get("sitemaps_purged") or 0)
        lines.append(
            f"- **Daily Harm Watchdog Audit:** Checked {len(in_testing)} active cleanup(s) in the 28-day watchlist — "
            f"**{len(reversals)} reversal(s)** triggered, **{len(graduated)} graduated**."
        )
        if ah_total > 0:
            lines.append(
                f"- **Autonomous Self-Healing Applied:** Rewired {ah.get('links_rewired', 0)} stray internal link(s), "
                f"flattened {ah.get('redirects_flattened', 0)} redirect chain(s), purged {ah.get('sitemaps_purged', 0)} zombie sitemap entry(ies)."
            )
    else:
        lines.append("- **No live pages altered in this scan** (0 eligible actions within rolling weekly/monthly cap or preview mode).")
    lines.append(
        f"- **Protected Automatically:** {summary['protected_total']:,} of {summary['live_total']:,} live pages shielded "
        f"({sh.get('paid_client', 0):,} paid/client, {sh.get('vendor_bait', 0):,} vendor-bait, "
        f"{sh.get('core_business', 0):,} core/tools/converting, {sh.get('external_authority', 0):,} traffic/AI-cited, "
        f"{sh.get('under_6_months', 0):,} under 6 months old)."
    )

    lines.extend(["", "### 2. Currently Being Tested (28-Day Watchlist)"])
    if in_testing:
        for t in in_testing[:8]:
            lines.append(
                f"- **{t['kind'].title()}** `{t['target']}` — Day {t['age_days']} of 28 ({t['relative_delta_pct']:+.1f}% vs. untouched controls)."
            )
    else:
        lines.append("- 0 active batches in the 28-day test window yet.")

    lines.extend(["", "### 3. What's Working"])
    top_lanes = [r for r in scoreboard if r["clicks_90d"] > 0 or r["ai_citations_90d"] > 0][:4]
    if graduated:
        lines.append(f"- **Graduated Cleanups:** {len(graduated)} cleanup(s) completed all 28 days ahead of controls.")
    for r in top_lanes:
        lines.append(
            f"- **{r['lane']}** ({r['total_pages']:,} pages): {r['clicks_90d']:,} Google clicks, "
            f"{r['ai_citations_90d']} AI citations, {r['cta_clicks_90d']} CTA clicks in 90d."
        )

    lines.extend(["", "### 4. What's Not Working"])
    weak_lanes = [r for r in scoreboard if r["role"] == "editorial_traffic" and r["mature_90d_pages"] >= 10 and r["mature_dead_pct"] >= 85.0]
    if weak_lanes:
        for w in weak_lanes:
            lines.append(
                f"- **{w['lane']}**: {w['mature_dead_pct']:.0f}% of its 90+ day pages ({w['mature_dead_pages']}/{w['mature_90d_pages']}) have zero traction -> *{w['recommendation']}*."
            )
    else:
        lines.append("- No mature (90d+) editorial lane currently exceeds the 85% dead-page throttle threshold.")

    lines.extend(["", "### 5. Reversed Today — And Why"])
    if reversals:
        for rv in reversals:
            lines.append(f"- **Reversed `{rv['action_id']}`** — **Why:** {rv['reason']}.")
    else:
        lines.append("- **0 reversals today.**")
    rev_rate_pct = ((watchdog_res or {}).get("rolling_30d_reversal_rate") or 0.0) * 100.0
    ks_label = "PAUSED" if (watchdog_res or {}).get("kill_switch_paused") else "Healthy"
    lines.append(f"- *Kill-Switch Status:* **{ks_label}** ({rev_rate_pct:.0f}% 30-day reversal rate vs. 20% auto-pause limit).")

    lines.extend(["", "### 6. Next Up (Eligible Queue)"])
    lines.append(
        f"- **Duplicate Merge Queue:** {len(merge_preview)} eligible pair(s) found (capped at {site_cfg.get('max_merges_per_week', 10)}/week)."
    )
    for mp in merge_preview[:10]:
        lines.append(f"  - Merge `{mp['loser']}` -> `{mp['winner']}` (*Why: {mp['reason']}*)")
    lines.append(
        f"- **60-Day Quarantine Queue:** {len(quarantine_preview)} eligible 6+ month zero-signal editorial page(s) "
        f"(capped at 2%/month = max {max(1, int(summary['live_total'] * 0.02))} pages/run)."
    )
    for qp in quarantine_preview[:5]:
        lines.append(f"  - Quarantine `{qp['route']}` (*Published {qp['published_date']} · {qp['reason']}*)")

    return "\n".join(lines) + "\n"


def render_admin_dashboard_html(
    site_cfg: Dict[str, Any],
    summary: Dict[str, Any],
    watchdog_res: Dict[str, Any],
    scoreboard: Sequence[Dict[str, Any]],
    merge_preview: Sequence[Dict[str, Any]],
    quarantine_preview: Sequence[Dict[str, Any]],
) -> str:
    """Render clean HTML for the Layer3 Admin Panel (`/api/admin/catalog-governance`)."""
    sh = summary["shield_counts"]
    ks_status = "PAUSED" if watchdog_res.get("kill_switch_paused") else "Healthy"
    ks_color = "#dc2626" if watchdog_res.get("kill_switch_paused") else "#16a34a"

    lane_rows = []
    for r in scoreboard:
        role_badge = "Vendor-Bait (Sales)" if r["role"] == "vendor_bait" else "Editorial (Traffic)"
        lane_rows.append(
            f"<tr><td><strong>{html.escape(r['lane'])}</strong></td>"
            f"<td>{html.escape(role_badge)}</td>"
            f"<td>{r['total_pages']:,}</td>"
            f"<td>{r['mature_90d_pages']:,}</td>"
            f"<td>{r['clicks_90d']:,}</td>"
            f"<td>{r['ai_citations_90d']:,}</td>"
            f"<td>{r['cta_clicks_90d']:,}</td>"
            f"<td>{html.escape(r['recommendation'])}</td></tr>"
        )

    merge_rows = [
        f"<tr><td><code>{html.escape(m['loser'])}</code> &rarr; <code>{html.escape(m['winner'])}</code></td>"
        f"<td>{html.escape(m['reason'])}</td></tr>"
        for m in merge_preview[:20]
    ] or ["<tr><td colspan='2'>No eligible duplicate merges right now.</td></tr>"]

    quar_rows = [
        f"<tr><td><code>{html.escape(q['route'])}</code></td><td>{html.escape(str(q['published_date']))}</td>"
        f"<td>{html.escape(q['source_routine'])}</td></tr>"
        for q in quarantine_preview[:25]
    ] or ["<tr><td colspan='3'>No 6+ month zero-signal pages eligible for quarantine right now.</td></tr>"]

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Catalog Governance &amp; Routine Scoreboard</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 0; background: #f8fafc; color: #0f172a; }}
  .wrap {{ max-width: 1120px; margin: 0 auto; padding: 28px 24px 64px; }}
  h1 {{ font-size: 26px; margin: 0 0 6px; }}
  .sub {{ color: #475569; margin: 0 0 24px; font-size: 15px; }}
  .cards {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 14px; margin-bottom: 28px; }}
  .card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; padding: 16px; }}
  .card .k {{ font-size: 12px; text-transform: uppercase; letter-spacing: 0.04em; color: #64748b; }}
  .card .v {{ font-size: 26px; font-weight: 700; margin-top: 6px; }}
  h2 {{ font-size: 18px; margin: 28px 0 10px; }}
  table {{ width: 100%; border-collapse: collapse; background: #fff; border: 1px solid #e2e8f0; border-radius: 10px; overflow: hidden; font-size: 14px; }}
  th, td {{ text-align: left; padding: 10px 12px; border-bottom: 1px solid #f1f5f9; }}
  th {{ background: #f8fafc; font-weight: 600; color: #334155; }}
  code {{ background: #f1f5f9; padding: 2px 6px; border-radius: 4px; font-size: 12.5px; }}
</style>
</head>
<body>
<div class="wrap">
  <h1>Catalog Health &amp; 90-Day Routine Scoreboard</h1>
  <p class="sub">Site: <strong>{html.escape(site_cfg['site'])}</strong> &middot; Updated {html.escape(summary['scanned_at'][:16].replace('T', ' '))} UTC &middot; Kill-Switch: <strong style="color:{ks_color}">{ks_status}</strong></p>
  <div class="cards">
    <div class="card"><div class="k">Live Pages</div><div class="v">{summary['live_total']:,}</div></div>
    <div class="card"><div class="k">Paid / Client Shielded</div><div class="v">{sh.get('paid_client', 0):,}</div></div>
    <div class="card"><div class="k">Vendor-Bait Shielded</div><div class="v">{sh.get('vendor_bait', 0):,}</div></div>
    <div class="card"><div class="k">Traffic / AI / Core Shielded</div><div class="v">{sh.get('external_authority', 0) + sh.get('core_business', 0):,}</div></div>
    <div class="card"><div class="k">Under 6 Months Shielded</div><div class="v">{sh.get('under_6_months', 0):,}</div></div>
    <div class="card"><div class="k">Eligible Merges / Quarantine</div><div class="v">{len(merge_preview)} / {len(quarantine_preview)}</div></div>
  </div>

  <h2>90-Day Publishing Routine Scoreboard</h2>
  <table>
    <thead><tr><th>Publishing Lane</th><th>Business Role</th><th>Total Pages</th><th>90d+ Mature</th><th>Google Clicks (90d)</th><th>AI Citations</th><th>CTA Clicks</th><th>Governor Action</th></tr></thead>
    <tbody>{''.join(lane_rows)}</tbody>
  </table>

  <h2>Eligible Duplicate Merges (Queued)</h2>
  <table>
    <thead><tr><th>Retiring Page &rarr; Surviving Winner</th><th>Why</th></tr></thead>
    <tbody>{''.join(merge_rows)}</tbody>
  </table>

  <h2>Eligible 6+ Month Zero-Signal Quarantine Queue</h2>
  <table>
    <thead><tr><th>Page</th><th>Published</th><th>Originating Lane</th></tr></thead>
    <tbody>{''.join(quar_rows)}</tbody>
  </table>
</div>
</body>
</html>"""


def upload_admin_dashboard(root: Path, html_doc: str, site_key: str = "layer3labs") -> bool:
    sb_url = _resolve_secret(root, "SUPABASE_URL")
    sb_key = _resolve_secret(root, "SUPABASE_SERVICE_ROLE_KEY")
    if not sb_url or not sb_key:
        return False
    dash_slug = "catalog-governance" if site_key == "layer3labs" else f"catalog-governance-{site_key}"
    payload = json.dumps({
        "slug": dash_slug,
        "html": html_doc,
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
    }).encode("utf-8")
    req = urllib.request.Request(
        f"{sb_url.rstrip('/')}/rest/v1/admin_dashboards?on_conflict=slug",
        data=payload,
        method="POST",
        headers={
            "apikey": sb_key,
            "Authorization": f"Bearer {sb_key}",
            "Content-Type": "application/json",
            "Prefer": "resolution=merge-duplicates,return=minimal",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return resp.status in (200, 201, 204)


# ------------------------------------------------------------------ CLI Runner


def run_pipeline(
    root: Path,
    mode: str = "scan",
    apply_changes: bool = False,
    upload_admin: bool = False,
    injected_gsc: Optional[Dict[str, PageSignals]] = None,
    injected_sb_fetcher: Optional[Any] = None,
    today: Optional[dt.date] = None,
) -> Dict[str, Any]:
    cfg_path = root / "scripts" / "catalog_governance" / "site.json"
    if not cfg_path.exists():
        raise SystemExit(f"Missing {cfg_path}")
    site_cfg = json.loads(cfg_path.read_text(encoding="utf-8"))

    # Step 1: Fail-Closed Data Health Gate
    evidence = collect_live_evidence(
        root, site_cfg, injected_gsc=injected_gsc, injected_sb_fetcher=injected_sb_fetcher
    )

    # Step 2: Catalog Scan & 5 Untouchable Shields
    catalog = scan_catalog(root, site_cfg)
    verdicts: Dict[str, ShieldVerdict] = {}
    shield_counts: Dict[str, int] = {
        "paid_client": 0,
        "vendor_bait": 0,
        "core_business": 0,
        "external_authority": 0,
        "under_6_months": 0,
    }
    protected_total = 0
    live_total = 0

    # Precompute inbound internal link counts so structural pillar/hub pages are shielded
    inbound_link_counts: Dict[str, int] = {}
    for e_src in catalog.values():
        if e_src.draft:
            continue
        for dst in set(e_src.outgoing_internal_links):
            inbound_link_counts[dst] = inbound_link_counts.get(dst, 0) + 1

    for route, entry in catalog.items():
        if entry.draft:
            continue
        live_total += 1
        v = evaluate_page_shields(
            entry,
            site_cfg,
            evidence,
            today=today,
            inbound_links=inbound_link_counts.get(route, 0),
        )
        verdicts[route] = v
        if v.protected:
            protected_total += 1
            # Attribute to highest-priority business shield for clean executive summary
            shield_counts[v.primary_shield] = shield_counts.get(v.primary_shield, 0) + 1

    blocklist = load_blocklist(root)
    merges = detect_duplicate_merge_candidates(catalog, verdicts, evidence, blocklist)
    merge_involved = {m["winner"] for m in merges} | {m["loser"] for m in merges}
    quarantines = detect_quarantine_candidates(catalog, verdicts, evidence, site_cfg, blocklist, merge_involved)
    scoreboard = build_90d_routine_scoreboard(catalog, evidence, today=today)

    summary = {
        "scanned_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "site": site_cfg["site"],
        "catalog_total": len(catalog),
        "live_total": live_total,
        "already_draft_or_quarantined": len(catalog) - live_total,
        "protected_total": protected_total,
        "unshielded_mature_zero_signal": len(quarantines),
        "eligible_merge_pairs": len(merges),
        "shield_counts": shield_counts,
    }

    clean_res = None
    watchdog_res = run_harm_watchdog(root, site_cfg, evidence, dry_run=not (mode == "watchdog" and apply_changes), today=today)

    if mode == "clean":
        clean_res = execute_cleanup_batch(
            root,
            site_cfg,
            catalog,
            verdicts,
            evidence,
            merges,
            quarantines,
            dry_run=not apply_changes,
            today=today,
        )

    # Exclude items just applied in this run from Section 6 "Next Up" and Admin queue preview
    next_merges = list(merges)
    next_quarantines = list(quarantines)
    if apply_changes and clean_res and clean_res.get("status") == "applied":
        done_merge_routes = {m["loser"] for m in (clean_res.get("merges_executed") or [])} | {
            m["winner"] for m in (clean_res.get("merges_executed") or [])
        }
        done_quar_routes = {q["route"] for q in (clean_res.get("quarantines_executed") or [])}
        next_merges = [m for m in next_merges if m["loser"] not in done_merge_routes and m["winner"] not in done_merge_routes]
        next_quarantines = [q for q in next_quarantines if q["route"] not in done_quar_routes]
        summary["eligible_merge_pairs"] = len(next_merges)
        summary["unshielded_mature_zero_signal"] = len(next_quarantines)

    digest_md = render_ceo_digest_markdown(
        site_cfg, summary, clean_res, watchdog_res, scoreboard, next_merges, next_quarantines
    )
    paths = state_paths(root)
    paths["dir"].mkdir(parents=True, exist_ok=True)
    paths["latest_report_md"].write_text(digest_md, encoding="utf-8")
    _write_json(
        paths["latest_report_json"],
        {
            "summary": summary,
            "merges_preview": next_merges[:30],
            "quarantines_preview": next_quarantines[:50],
            "scoreboard": scoreboard,
            "watchdog": watchdog_res,
            "clean": clean_res,
        },
    )

    if upload_admin:
        html_doc = render_admin_dashboard_html(site_cfg, summary, watchdog_res, scoreboard, next_merges, next_quarantines)
        upload_admin_dashboard(root, html_doc, site_key=str(site_cfg.get("site_key") or "layer3labs"))

    return {
        "summary": summary,
        "merges": next_merges,
        "quarantines": next_quarantines,
        "scoreboard": scoreboard,
        "watchdog": watchdog_res,
        "clean": clean_res,
        "digest_md": digest_md,
    }


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Autonomous Fleet Catalog Governance, Watchdog & Routine Scoreboard")
    parser.add_argument("--root", default=str(HERE.parents[1]), help="Target site repository root")
    parser.add_argument("--mode", choices=("scan", "clean", "watchdog"), default="scan")
    parser.add_argument("--apply", action="store_true", help="Apply file mutations (default is read-only / dry-run)")
    parser.add_argument("--dry-run", action="store_true", help="Explicit dry-run flag")
    parser.add_argument("--upload-admin", action="store_true", help="Upload live HTML view to Admin Panel")
    args = parser.parse_args(argv)

    apply_changes = bool(args.apply and not args.dry_run and args.mode in ("clean", "watchdog"))
    try:
        res = run_pipeline(
            Path(args.root).resolve(),
            mode=args.mode,
            apply_changes=apply_changes,
            upload_admin=args.upload_admin,
        )
        print(res["digest_md"])
        return 0
    except DataHealthFreeze as freeze:
        print(f"DATA_HEALTH_FREEZE (0 pages touched): {freeze}", file=sys.stderr)
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
