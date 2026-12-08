"""Portable catalog scanner, surgical page mutator, link rewirer, and mechanical gate.

Supports fleet storage layouts configured in `scripts/catalog_governance/site.json`:
  - `ts_entries`: TypeScript object-literal arrays (Layer3Labs, ModernWallet, Drones & Defense,
    Bot Scout, Chalkbox, PipeFlare, Trecklist, DIY Repair Guide, Prayer Site)
  - `md_frontmatter`: Markdown / Astro content collections (`src/content/**/*.md*`)
  - `json_entries`: JSON array/map catalogs

Every mutation records exact reversible snapshots so the Harm Watchdog can restore
pages, sitemaps, redirects, and incoming internal links byte-for-byte.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

SLUG_PROP_RE = re.compile(r"""(?<![A-Za-z0-9_])["']?slug["']?\s*:\s*["']([^"']+)["']""")
ROUTE_PROP_RE = re.compile(r"""(?<![A-Za-z0-9_])["']?(?:route|path)["']?\s*:\s*["'](/[^"']*)["']""")
HUB_PROP_RE = re.compile(r"""(?<![A-Za-z0-9_])["']?(?:hub|category|categorySlug)["']?\s*:\s*["']([^"']+)["']""")
DRAFT_PROP_RE = re.compile(r"""(?<![A-Za-z0-9_])["']?(?:draft|noindex)["']?\s*:\s*(true|false)\b""")
PUB_DATE_RE = re.compile(r"""(?<![A-Za-z0-9_])["']?(?:publishedDate|datePublished|createdAt|pubDate)["']?\s*:\s*["'](\d{4}-\d{2}-\d{2})""")
UPD_DATE_RE = re.compile(r"""(?<![A-Za-z0-9_])["']?(?:updatedDate|updated|dateModified|lastUpdated|updatedAt)["']?\s*:\s*["'](\d{4}-\d{2}-\d{2})""")
TITLE_PROP_RE = re.compile(r"""(?<![A-Za-z0-9_])["']?(?:metaTitle|seoTitle|title|question)["']?\s*:\s*(["'`])((?:\\.|(?!\1).)*)\1""")
H1_PROP_RE = re.compile(r"""(?<![A-Za-z0-9_])["']?h1["']?\s*:\s*(["'`])((?:\\.|(?!\1).)*)\1""")
HEADING_PROP_RE = re.compile(r"""(?<![A-Za-z0-9_])["']?(?:heading|h2)["']?\s*:\s*(["'`])((?:\\.|(?!\1).)*)\1""")

INTERNAL_HREF_PROP_RE = re.compile(r"""(["']?href["']?\s*:\s*["'])(/[A-Za-z0-9_./-]+)(["'])""")
INTERNAL_JSX_HREF_RE = re.compile(r"""(\bhref=["'])(/[A-Za-z0-9_./-]+)(["'])""")
INTERNAL_MD_LINK_RE = re.compile(r"""(\[[^\]\r\n"'`]{1,160}\]\()(/[A-Za-z0-9_./-]+)((?:#[^)\s]*)?\))""")
EXTERNAL_URL_RE = re.compile(r"""https?://([A-Za-z0-9.-]+\.[A-Za-z]{2,16})(?=[/"'\s<>)\]]|$)""")

STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "what", "when", "where", "which",
    "how", "why", "who", "are", "was", "were", "will", "can", "your", "you", "our", "into",
    "about", "guide", "explained", "overview", "2025", "2026", "2027", "does", "use", "using",
}


def normalize_route(raw: str, trailing_slash: bool = False) -> str:
    path = (raw or "").strip()
    if not path:
        return "/"
    if "://" in path:
        idx = path.find("://")
        slash = path.find("/", idx + 3)
        path = path[slash:] if slash >= 0 else "/"
    path = path.split("#", 1)[0].split("?", 1)[0].strip()
    if not path.startswith("/"):
        path = "/" + path
    if len(path) > 1:
        path = path.rstrip("/")
        if trailing_slash:
            path = path + "/"
    return path


def normalize_domain(raw: str) -> str:
    host = (raw or "").strip().lower()
    if "://" in host:
        host = host.split("://", 1)[1]
    host = host.split("/", 1)[0].split(":", 1)[0]
    if host.startswith("www."):
        host = host[4:]
    return host


def topic_tokens(text: str) -> Set[str]:
    words = re.findall(r"[a-z0-9]+", (text or "").lower())
    return {w for w in words if len(w) >= 3 and w not in STOPWORDS}


def jaccard(a: Set[str], b: Set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / float(len(a | b))


@dataclass
class CatalogEntry:
    route: str
    slug: str
    rel_file: str
    category_hub: str
    title: str
    h1: str
    published_date: Optional[str]
    updated_date: Optional[str]
    draft: bool
    headings: List[str] = field(default_factory=list)
    outgoing_internal_links: Set[str] = field(default_factory=set)
    external_domains: Set[str] = field(default_factory=set)
    span_start: int = 0
    span_end: int = 0
    source_routine: str = "editorial"
    entry_kind: str = "ts_entry"


def _object_spans_for_positions(src: str, positions: Sequence[int]) -> Dict[int, Tuple[int, int]]:
    """Single-pass string/comment-aware brace matcher returning innermost {..} around each pos."""
    want = sorted(set(positions))
    if not want:
        return {}
    out: Dict[int, Tuple[int, int]] = {}
    stack: List[int] = []
    pending: List[Tuple[int, int]] = []
    i, n, k = 0, len(src), 0
    quote: Optional[str] = None

    while i < n:
        while k < len(want) and want[k] <= i:
            if stack:
                pending.append((len(stack), want[k]))
            k += 1
        c = src[i]
        if quote:
            if c == "\\":
                i += 2
                continue
            if c == quote:
                quote = None
        elif c in ("'", '"', "`"):
            quote = c
        elif c == "/" and i + 1 < n and src[i + 1] == "/":
            nl = src.find("\n", i + 2)
            i = n if nl < 0 else nl
            continue
        elif c == "/" and i + 1 < n and src[i + 1] == "*":
            end_c = src.find("*/", i + 2)
            i = n if end_c < 0 else end_c + 2
            continue
        elif c == "{":
            stack.append(i)
        elif c == "}" and stack:
            start = stack.pop()
            depth = len(stack) + 1
            still: List[Tuple[int, int]] = []
            for d, p in pending:
                if d == depth:
                    out[p] = (start, i + 1)
                else:
                    still.append((d, p))
            pending = still
        i += 1
    return out


def _infer_routine_from_entry(rel_file: str, slug: str, title: str) -> str:
    low_file = rel_file.lower()
    low_slug = slug.lower()
    if "alternatives" in low_file or "-alternatives" in low_slug:
        return "alternatives-daily"
    if "gear-deep-dives" in low_file:
        return "amazon-gear-radar"
    if "gear-roundups" in low_file:
        return "gear-roundup"
    if "robotics" in low_file:
        return "robotics-radar"
    if "open-weights" in low_file:
        return "open-weights"
    if "verticals.ts" in low_file:
        return "vertical-roundup"
    if "governance.ts" in low_file:
        return "governance"
    if "templates.ts" in low_file or "downloads" in low_file:
        return "downloadable-asset"
    if "spotlight" in low_file:
        return "paid-spotlight"
    if low_slug.startswith("who-is-"):
        return "model-radar-people"
    if re.search(r"-for-(law-firms|healthcare|medical-practices|dental-practices|accounting|real-estate|insurance|banking|construction|property-management|recruiting|mortgage-brokers|financial-advisors)$", low_slug):
        return "radar-industry-spoke"
    if "-vs-" in low_slug:
        return "comparison-content"
    if low_slug.startswith("best-"):
        return "vertical-roundup"
    if low_slug.endswith("-explained") or low_slug.endswith("-pricing"):
        return "model-or-law-radar"
    return "mindmap-or-trend"


def extract_internal_links(blob: str, trailing_slash: bool = False) -> Set[str]:
    links: Set[str] = set()
    for pat in (INTERNAL_HREF_PROP_RE, INTERNAL_JSX_HREF_RE, INTERNAL_MD_LINK_RE):
        for m in pat.finditer(blob):
            raw = m.group(2)
            if raw.startswith(("/api/", "/_next/", "/images/", "/assets/", "/downloads/")):
                continue
            if re.search(r"\.(png|jpg|jpeg|svg|webp|pdf|xml|json|ico|css|js)$", raw, re.IGNORECASE):
                continue
            links.add(normalize_route(raw, trailing_slash=trailing_slash))
    return links


def extract_external_domains(blob: str, own_domain: str) -> Set[str]:
    own = normalize_domain(own_domain)
    out: Set[str] = set()
    for m in EXTERNAL_URL_RE.finditer(blob):
        d = normalize_domain(m.group(1))
        if d and d != own and not d.endswith("." + own):
            out.add(d)
    return out


def load_git_first_dates(root: Path, paths: Sequence[str]) -> Dict[str, str]:
    """Best-effort file creation date fallback via git log --diff-filter=A."""
    out: Dict[str, str] = {}
    if not (root / ".git").exists():
        return out
    for rel in paths:
        try:
            proc = subprocess.run(
                ["git", "log", "--diff-filter=A", "--follow", "--format=%cs", "-1", "--", rel],
                cwd=str(root),
                capture_output=True,
                text=True,
                timeout=5,
            )
            val = (proc.stdout or "").strip().splitlines()
            if val and re.match(r"^\d{4}-\d{2}-\d{2}$", val[-1].strip()):
                out[rel] = val[-1].strip()
        except Exception:
            continue
    return out


def _parse_frontmatter(raw: str) -> Tuple[Dict[str, str], str]:
    """Lightweight stdlib YAML top-level scalar extractor (`--- ... ---`)."""
    if not raw.startswith("---"):
        return {}, raw
    end = raw.find("\n---", 3)
    if end < 0:
        return {}, raw
    fm_block = raw[3:end]
    body_start = raw.find("\n", end + 4)
    body = raw[body_start + 1 :] if body_start >= 0 else ""
    props: Dict[str, str] = {}
    for line in fm_block.splitlines():
        if not line or line[0] in (" ", "\t", "#", "-"):
            continue
        m = re.match(r"^([A-Za-z0-9_]+)\s*:\s*(.*)$", line)
        if m:
            val = m.group(2).strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in ('"', "'"):
                val = val[1:-1]
            props[m.group(1)] = val
    return props, body


def scan_catalog(
    root: Path,
    site_cfg: Dict[str, Any],
    only_rel_files: Optional[Set[str]] = None,
    skip_git_dates: bool = False,
) -> Dict[str, CatalogEntry]:
    """Scan configured content files into a canonical route -> CatalogEntry map."""
    trailing = bool(site_cfg.get("trailing_slash", False))
    own_domain = str(site_cfg.get("site") or "")
    default_kind = str(site_cfg.get("storage_kind") or "ts_entries")
    if default_kind == "md_frontmatter":
        default_kind = "md_files"
    core_exact = {normalize_route(p, trailing_slash=trailing) for p in site_cfg.get("core_exact_only") or []}
    core_prefs = {normalize_route(p, trailing_slash=trailing) for p in site_cfg.get("core_route_prefixes") or []}
    entries: Dict[str, CatalogEntry] = {}

    # Collect all candidate files across all specs first so git date lookup runs once
    spec_files: List[Tuple[Dict[str, Any], str, Path, str]] = []
    seen_spec_file: Set[Tuple[str, Path]] = set()
    for spec in site_cfg.get("data_files") or []:
        kind = str(spec.get("kind") or default_kind)
        if kind == "md_frontmatter":
            kind = "md_files"
        for fp in sorted(root.glob(spec["glob"])):
            if not fp.is_file():
                continue
            if kind == "ts_entries" and fp.name in ("types.ts", "index.ts", "site.ts", "ia.ts"):
                continue
            if kind == "astro_pages" and (fp.name == "404.astro" or "[" in fp.as_posix()):
                continue
            rel = fp.relative_to(root).as_posix()
            if only_rel_files is not None and rel not in only_rel_files:
                continue
            key = (kind, fp)
            if key in seen_spec_file:
                continue
            seen_spec_file.add(key)
            spec_files.append((spec, kind, fp, rel))

    file_dates = (
        {}
        if skip_git_dates
        else load_git_first_dates(root, sorted({rel for _, _, _, rel in spec_files}))
    )

    for spec, kind, fp, rel in spec_files:
        prefix = normalize_route(spec.get("route_prefix") or "/", trailing_slash=False)
        hub_default = normalize_route(spec.get("category_hub") or prefix, trailing_slash=trailing)
        route_mode = str(spec.get("route_mode") or "prefix_slug")
        base_dir = str(spec.get("base_dir") or "").strip("/")
        fallback_date = file_dates.get(rel)
        raw = fp.read_text(encoding="utf-8", errors="ignore")

        if kind == "md_files":
            fm, body = _parse_frontmatter(raw)
            slug = (fm.get("slug") or fp.stem).strip()
            if route_mode == "frontmatter_hub_slug":
                fm_hub = (fm.get("hub") or fm.get("category") or prefix.strip("/") or "guides").strip("/")
                route = normalize_route(f"/{fm_hub}/{fp.stem}", trailing_slash=trailing)
                entry_hub = normalize_route(f"/{fm_hub}", trailing_slash=trailing)
            elif route_mode == "frontmatter_path":
                fm_path = (fm.get("path") or fm.get("route") or f"{prefix.rstrip('/')}/{slug}").strip()
                route = normalize_route(fm_path, trailing_slash=trailing)
                first_seg = [s for s in route.split("/") if s]
                entry_hub = normalize_route(f"/{first_seg[0]}" if len(first_seg) >= 2 else "/", trailing_slash=trailing)
            elif route_mode == "rel_subpath":
                sub = rel[len(base_dir) :].lstrip("/") if base_dir and rel.startswith(base_dir) else rel
                sub_no_ext = re.sub(r"\.(mdx?|markdown)$", "", sub, flags=re.IGNORECASE)
                if sub_no_ext.endswith("/index"):
                    sub_no_ext = sub_no_ext[: -len("/index")]
                route = normalize_route(f"/{sub_no_ext}", trailing_slash=trailing)
                segs = [s for s in sub_no_ext.split("/") if s]
                entry_hub = normalize_route(f"/{segs[0]}" if len(segs) >= 2 else hub_default, trailing_slash=trailing)
            else:
                route = normalize_route(f"{prefix.rstrip('/')}/{slug}", trailing_slash=trailing)
                entry_hub = hub_default

            title = (fm.get("metaTitle") or fm.get("seoTitle") or fm.get("title") or slug).strip()
            h1_m = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
            h1 = (fm.get("h1") or (h1_m.group(1).strip() if h1_m else title)).strip()
            pub_raw = fm.get("pubDate") or fm.get("publishedDate") or fm.get("date") or ""
            upd_raw = fm.get("updatedDate") or fm.get("updated") or ""
            pub_m = re.match(r"(\d{4}-\d{2}-\d{2})", pub_raw)
            upd_m = re.match(r"(\d{4}-\d{2}-\d{2})", upd_raw)
            pub_date = pub_m.group(1) if pub_m else (upd_m.group(1) if upd_m else fallback_date)
            upd_date = upd_m.group(1) if upd_m else pub_date
            is_draft = str(fm.get("draft") or "").lower() == "true" or str(fm.get("noindex") or "").lower() == "true"
            headings = [m.group(1).strip() for m in re.finditer(r"^##\s+(.+)$", body, re.MULTILINE)]
            entries[route] = CatalogEntry(
                route=route,
                slug=slug,
                rel_file=rel,
                category_hub=entry_hub,
                title=title,
                h1=h1,
                published_date=pub_date,
                updated_date=upd_date,
                draft=is_draft,
                headings=headings,
                outgoing_internal_links=extract_internal_links(raw, trailing_slash=trailing),
                external_domains=extract_external_domains(raw, own_domain),
                span_start=0,
                span_end=len(raw),
                source_routine=_infer_routine_from_entry(rel, slug, title),
                entry_kind="md_file",
            )

        elif kind == "astro_pages":
            bdir = base_dir or "src/pages"
            sub = rel[len(bdir) :].lstrip("/") if rel.startswith(bdir) else rel
            if sub == "index.astro" or (sub.endswith("/index.astro") and sub.count("/") <= 1):
                continue
            sub_no_ext = re.sub(r"(/index)?\.astro$", "", sub)
            route = normalize_route(f"/{sub_no_ext}", trailing_slash=trailing)
            if route in core_exact or (route in core_prefs and sub_no_ext.count("/") == 0):
                continue
            segs = [s for s in sub_no_ext.split("/") if s]
            slug = segs[-1] if segs else fp.stem
            entry_hub = normalize_route(f"/{segs[0]}" if len(segs) >= 2 else "/", trailing_slash=trailing)
            t_m = re.search(r"""\btitle\s*=\s*(["'])((?:\\.|(?!\1).)*)\1""", raw)
            h1_m = re.search(r"<h1[^>]*>([^<]+)</h1>", raw, re.IGNORECASE)
            title = t_m.group(2).strip() if t_m else slug
            h1 = h1_m.group(1).strip() if h1_m else title
            d_m = re.search(r"""datePublished["']?\s*:\s*["'](\d{4}-\d{2}-\d{2})""", raw)
            u_m = re.search(r"""dateModified["']?\s*:\s*["'](\d{4}-\d{2}-\d{2})""", raw)
            pub_date = d_m.group(1) if d_m else fallback_date
            upd_date = u_m.group(1) if u_m else pub_date
            is_draft = bool(re.search(r"\bnoindex\s*=\s*\{\s*true\s*\}", raw) or re.search(r'\bnoindex\s*=\s*["\']true["\']', raw))
            headings = [re.sub(r"<[^>]+>", "", hm.group(1)).strip() for hm in re.finditer(r"<h2[^>]*>([\s\S]*?)</h2>", raw, re.IGNORECASE)]
            entries[route] = CatalogEntry(
                route=route,
                slug=slug,
                rel_file=rel,
                category_hub=entry_hub,
                title=title,
                h1=h1,
                published_date=pub_date,
                updated_date=upd_date,
                draft=is_draft,
                headings=[h for h in headings if h],
                outgoing_internal_links=extract_internal_links(raw, trailing_slash=trailing),
                external_domains=extract_external_domains(raw, own_domain),
                span_start=0,
                span_end=len(raw),
                source_routine=_infer_routine_from_entry(rel, slug, title),
                entry_kind="astro_page",
            )

        elif kind in ("ts_page_files", "json_files"):
            bdir = base_dir or ("src/content" if kind == "ts_page_files" else "data")
            sub = rel[len(bdir) :].lstrip("/") if rel.startswith(bdir) else rel
            sub_no_ext = re.sub(r"\.(ts|json)$", "", sub)
            slug = fp.stem
            if route_mode == "prefix_slug":
                route = normalize_route(f"{prefix.rstrip('/')}/{slug}", trailing_slash=trailing)
                entry_hub = hub_default
            elif route_mode == "prop_slug":
                sm = SLUG_PROP_RE.search(raw)
                s_val = sm.group(1).strip() if sm else sub_no_ext
                route = normalize_route(f"{prefix.rstrip('/')}/{s_val.lstrip('/')}", trailing_slash=trailing)
                slug = s_val.split("/")[-1] or fp.stem
                entry_hub = hub_default
            else:
                route = normalize_route(f"/{sub_no_ext}", trailing_slash=trailing)
                segs = [s for s in sub_no_ext.split("/") if s]
                entry_hub = normalize_route(f"/{segs[0]}" if len(segs) >= 2 else hub_default, trailing_slash=trailing)
            t_m = TITLE_PROP_RE.search(raw)
            deck_m = re.search(r"""["']?(?:deck|description)["']?\s*:\s*(["'])((?:\\.|(?!\1).)*)\1""", raw)
            h_m = H1_PROP_RE.search(raw)
            title = t_m.group(2) if t_m else (h_m.group(2) if h_m else (deck_m.group(2)[:90] if deck_m else slug))
            h1 = h_m.group(2) if h_m else title
            pub_m = PUB_DATE_RE.search(raw)
            upd_m = UPD_DATE_RE.search(raw)
            dr_m = DRAFT_PROP_RE.search(raw)
            pub_date = pub_m.group(1) if pub_m else (upd_m.group(1) if upd_m else fallback_date)
            upd_date = upd_m.group(1) if upd_m else pub_date
            headings = [hm.group(2) for hm in HEADING_PROP_RE.finditer(raw)]
            entries[route] = CatalogEntry(
                route=route,
                slug=slug,
                rel_file=rel,
                category_hub=entry_hub,
                title=title,
                h1=h1,
                published_date=pub_date,
                updated_date=upd_date,
                draft=bool(dr_m and dr_m.group(1) == "true"),
                headings=headings,
                outgoing_internal_links=extract_internal_links(raw, trailing_slash=trailing),
                external_domains=extract_external_domains(raw, own_domain),
                span_start=0,
                span_end=len(raw),
                source_routine=_infer_routine_from_entry(rel, slug, title),
                entry_kind="file_page",
            )

        else:
            # Default: ts_entries (also supports json_entries arrays!)
            slug_hits = list(SLUG_PROP_RE.finditer(raw))
            if not slug_hits:
                continue
            spans = _object_spans_for_positions(raw, [m.start() for m in slug_hits])
            for m in slug_hits:
                span = spans.get(m.start())
                if not span:
                    continue
                s_idx, e_idx = span
                obj = raw[s_idx:e_idx]
                if not TITLE_PROP_RE.search(obj) and not H1_PROP_RE.search(obj):
                    continue
                slug = m.group(1).strip()
                if not slug:
                    continue
                entry_hub = hub_default
                if route_mode == "prop_route":
                    rm = ROUTE_PROP_RE.search(obj)
                    route = normalize_route(rm.group(1) if rm else f"{prefix.rstrip('/')}/{slug}", trailing_slash=trailing)
                elif route_mode == "prop_hub_slug":
                    hm = HUB_PROP_RE.search(obj)
                    h_val = hm.group(1).strip("/") if hm else prefix.strip("/")
                    s_clean = slug.strip("/")
                    if h_val and s_clean.startswith(h_val + "/"):
                        route = normalize_route(f"/{s_clean}", trailing_slash=trailing)
                    else:
                        route = normalize_route(f"/{h_val}/{s_clean}" if h_val else f"/{s_clean}", trailing_slash=trailing)
                    if h_val:
                        entry_hub = normalize_route(f"/{h_val}", trailing_slash=trailing)
                else:
                    p_clean = prefix.strip("/")
                    s_clean = slug.strip("/")
                    if p_clean and s_clean.startswith(p_clean + "/"):
                        route = normalize_route(f"/{s_clean}", trailing_slash=trailing)
                    else:
                        route = normalize_route(f"{prefix.rstrip('/')}/{s_clean}", trailing_slash=trailing)

                t_m = TITLE_PROP_RE.search(obj)
                h_m = H1_PROP_RE.search(obj)
                title = t_m.group(2) if t_m else (h_m.group(2) if h_m else slug)
                h1 = h_m.group(2) if h_m else title
                pub_m = PUB_DATE_RE.search(obj)
                upd_m = UPD_DATE_RE.search(obj)
                dr_m = DRAFT_PROP_RE.search(obj)
                headings = [hm.group(2) for hm in HEADING_PROP_RE.finditer(obj)]
                pub_date = pub_m.group(1) if pub_m else (upd_m.group(1) if upd_m else fallback_date)
                upd_date = upd_m.group(1) if upd_m else pub_date

                existing = entries.get(route)
                if existing and (existing.span_end - existing.span_start) >= (e_idx - s_idx):
                    continue

                entries[route] = CatalogEntry(
                    route=route,
                    slug=slug,
                    rel_file=rel,
                    category_hub=entry_hub,
                    title=title,
                    h1=h1,
                    published_date=pub_date,
                    updated_date=upd_date,
                    draft=bool(dr_m and dr_m.group(1) == "true"),
                    headings=headings,
                    outgoing_internal_links=extract_internal_links(obj, trailing_slash=trailing),
                    external_domains=extract_external_domains(obj, own_domain),
                    span_start=s_idx,
                    span_end=e_idx,
                    source_routine=_infer_routine_from_entry(rel, slug, title),
                    entry_kind="ts_entry",
                )

    return entries


def extract_rescuable_sections_ts(loser_obj_src: str, winner_headings: Sequence[str]) -> List[str]:
    """Extract distinct raw section object literals from loser_obj_src that do not overlap winner_headings.

    Additive-only rule: we never edit winner prose; we only append at most 2 distinct section blocks
    (preferring sections that carry structured tables, bullets, or non-overlapping subtopics).
    """
    sec_key = re.search(r"""(?<![A-Za-z0-9_])["']?sections["']?\s*:\s*\[""", loser_obj_src)
    if not sec_key:
        return []
    arr_open = loser_obj_src.find("[", sec_key.start())
    if arr_open < 0:
        return []

    # Find matching ] for sections array
    depth, quote, i, n = 0, None, arr_open, len(loser_obj_src)
    arr_close = -1
    top_objects: List[Tuple[int, int]] = []
    obj_start = -1
    while i < n:
        c = loser_obj_src[i]
        if quote:
            if c == "\\":
                i += 2
                continue
            if c == quote:
                quote = None
        elif c in ("'", '"', "`"):
            quote = c
        elif c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                arr_close = i
                break
        elif c == "{" and depth == 1:
            obj_start = i
            # Walk object
            odepth, oquote, j = 0, None, i
            while j < n:
                oc = loser_obj_src[j]
                if oquote:
                    if oc == "\\":
                        j += 2
                        continue
                    if oc == oquote:
                        oquote = None
                elif oc in ("'", '"', "`"):
                    oquote = oc
                elif oc == "{":
                    odepth += 1
                elif oc == "}":
                    odepth -= 1
                    if odepth == 0:
                        top_objects.append((obj_start, j + 1))
                        i = j
                        break
                j += 1
        i += 1

    if arr_close < 0 or not top_objects:
        return []

    win_tok_sets = [topic_tokens(h) for h in winner_headings if h]
    candidates: List[Tuple[int, str]] = []
    for s, e in top_objects:
        sec_src = loser_obj_src[s:e]
        hm = HEADING_PROP_RE.search(sec_src)
        if not hm:
            continue
        heading = hm.group(2)
        htoks = topic_tokens(heading)
        if not htoks:
            continue
        if any(jaccard(htoks, wt) >= 0.35 for wt in win_tok_sets if wt):
            continue
        # Score higher if section includes structured table or bullets
        bonus = 2 if ("table:" in sec_src or '"table"' in sec_src) else (1 if "bullets" in sec_src else 0)
        # Namespace section id to prevent duplicate id collision on winner page
        sec_patched = re.sub(
            r"""(["']?id["']?\s*:\s*["'])([^"']+)(["'])""",
            r"\1rescued-\2\3",
            sec_src,
            count=1,
        )
        candidates.append((bonus, sec_patched))

    candidates.sort(key=lambda item: item[0], reverse=True)
    return [c[1] for c in candidates[:2]]


def append_sections_to_winner_ts(winner_obj_src: str, raw_sections: Sequence[str], is_json: bool = False) -> str:
    """Append raw section object literals to the end of winner's `sections: [...]` array without altering existing text."""
    if not raw_sections:
        return winner_obj_src
    sec_key = re.search(r"""(?<![A-Za-z0-9_])["']?sections["']?\s*:\s*\[""", winner_obj_src)
    if not sec_key:
        return winner_obj_src
    arr_open = winner_obj_src.find("[", sec_key.start())
    if arr_open < 0:
        return winner_obj_src

    depth, quote, i, n = 0, None, arr_open, len(winner_obj_src)
    arr_close = -1
    while i < n:
        c = winner_obj_src[i]
        if quote:
            if c == "\\":
                i += 2
                continue
            if c == quote:
                quote = None
        elif c in ("'", '"', "`"):
            quote = c
        elif c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                arr_close = i
                break
        i += 1

    if arr_close < 0:
        return winner_obj_src

    before = winner_obj_src[:arr_close].rstrip()
    needs_comma = not before.endswith("[") and not before.endswith(",")
    sep = ",\n      " if needs_comma else "\n      "
    tail = "\n    " if is_json else ",\n    "
    addition = sep + ",\n      ".join(raw_sections) + tail
    return before + addition + winner_obj_src[arr_close:]


def set_draft_flag_ts(obj_src: str, draft: bool, is_json: bool = False) -> str:
    """Set or clear `draft: true` on a TS/JSON object literal without changing any content fields."""
    m = DRAFT_PROP_RE.search(obj_src)
    key_str = '"draft": true' if is_json else "draft: true"
    if draft:
        if m:
            return obj_src[: m.start(1)] + "true" + obj_src[m.end(1) :]
        sm = SLUG_PROP_RE.search(obj_src)
        if not sm:
            return obj_src
        line_end = obj_src.find("\n", sm.end())
        if line_end < 0:
            return obj_src
        line_start = obj_src.rfind("\n", 0, sm.start()) + 1
        indent_m = re.match(r"[ \t]*", obj_src[line_start:])
        indent = indent_m.group(0) if indent_m else "    "
        comma = "" if obj_src[sm.end() : line_end].strip().startswith(",") else ","
        if comma:
            return obj_src[: sm.end()] + "," + obj_src[sm.end() : line_end + 1] + f"{indent}{key_str},\n" + obj_src[line_end + 1 :]
        return obj_src[: line_end + 1] + f"{indent}{key_str},\n" + obj_src[line_end + 1 :]
    else:
        if not m:
            return obj_src
        line_start = obj_src.rfind("\n", 0, m.start())
        line_end = obj_src.find("\n", m.end())
        if line_start >= 0 and line_end >= 0:
            line = obj_src[line_start + 1 : line_end]
            if re.match(r"^\s*['\"]?(?:draft|noindex)['\"]?\s*:\s*(?:true|false)\s*,?\s*$", line):
                return obj_src[: line_start + 1] + obj_src[line_end + 1 :]
        return obj_src[: m.start(1)] + "false" + obj_src[m.end(1) :]


def extract_rescuable_sections_md(loser_md: str, winner_headings: Sequence[str]) -> List[str]:
    """Extract up to 2 non-overlapping `## Heading` sections from a Markdown article."""
    _, body = _parse_frontmatter(loser_md)
    if not body.strip():
        return []
    parts = re.split(r"(?=^##\s+)", body, flags=re.MULTILINE)
    win_tok_sets = [topic_tokens(h) for h in winner_headings if h]
    candidates: List[Tuple[int, str]] = []
    for block in parts:
        b = block.strip()
        if not b.startswith("## "):
            continue
        first_nl = b.find("\n")
        if first_nl < 0:
            continue
        heading = b[3:first_nl].strip()
        body_rest = b[first_nl + 1 :].strip()
        if len(body_rest) < 60:
            continue
        htoks = topic_tokens(heading)
        if not htoks or any(jaccard(htoks, wt) >= 0.35 for wt in win_tok_sets if wt):
            continue
        bonus = 2 if "| ---" in body_rest or "|---" in body_rest else (1 if "\n- " in b or "\n* " in b else 0)
        candidates.append((bonus, b))
    candidates.sort(key=lambda item: item[0], reverse=True)
    return [c[1] for c in candidates[:2]]


def append_sections_to_winner_md(winner_md: str, sections: Sequence[str]) -> str:
    if not sections:
        return winner_md
    return winner_md.rstrip() + "\n\n" + "\n\n".join(s.strip() for s in sections) + "\n"


def set_frontmatter_flag_md(md_src: str, flag_val: bool, key: str = "noindex") -> str:
    """Set or clear `noindex: true` (or `draft: true`) inside YAML frontmatter."""
    if not md_src.startswith("---"):
        return md_src
    end = md_src.find("\n---", 3)
    if end < 0:
        return md_src
    fm = md_src[3:end]
    rest = md_src[end:]
    pat = re.compile(rf"^({re.escape(key)}\s*:\s*)(?:true|false)\s*$", re.MULTILINE)
    if flag_val:
        if pat.search(fm):
            fm_new = pat.sub(r"\g<1>true", fm, count=1)
        else:
            fm_new = fm.rstrip() + f"\n{key}: true"
        return "---" + fm_new + rest
    else:
        fm_new = re.sub(rf"\n?^{re.escape(key)}\s*:\s*(?:true|false)\s*$", "", fm, flags=re.MULTILINE)
        return "---" + fm_new + rest


def set_astro_noindex(astro_src: str, flag_val: bool) -> str:
    """Add or remove `noindex={true}` on `<BaseLayout` or `<Base` in an `.astro` page."""
    if flag_val:
        if re.search(r"\bnoindex\s*=\s*\{\s*true\s*\}", astro_src):
            return astro_src
        return re.sub(r"(<(?:BaseLayout|Base|ArticleLayout)\b)", r"\1 noindex={true}", astro_src, count=1)
    return re.sub(r"\s+\bnoindex\s*=\s*\{\s*(?:true|false)\s*\}", "", astro_src)


def remove_slug_from_companion_file(file_src: str, slug: str, is_json: bool = False) -> Tuple[str, bool]:
    """Remove any object literal whose `slug` equals `slug` from a companion TS/JSON registry."""
    if is_json:
        try:
            data = json.loads(file_src)
            if isinstance(data, list):
                filtered = [x for x in data if not (isinstance(x, dict) and str(x.get("slug") or "").strip("/") == slug.strip("/"))]
                if len(filtered) != len(data):
                    return json.dumps(filtered, indent=2) + "\n", True
            elif isinstance(data, dict):
                changed = False
                for k, v in list(data.items()):
                    if isinstance(v, list):
                        fv = [x for x in v if not (isinstance(x, dict) and str(x.get("slug") or "").strip("/") == slug.strip("/"))]
                        if len(fv) != len(v):
                            data[k] = fv
                            changed = True
                if changed:
                    return json.dumps(data, indent=2) + "\n", True
        except Exception:
            return file_src, False
        return file_src, False

    hits = [m for m in SLUG_PROP_RE.finditer(file_src) if m.group(1).strip("/") == slug.strip("/")]
    if not hits:
        return file_src, False
    spans = _object_spans_for_positions(file_src, [m.start() for m in hits])
    cur = file_src
    changed = False
    for m in reversed(hits):
        sp = spans.get(m.start())
        if sp:
            cur, _ = remove_object_span_from_array_ts(cur, sp[0], sp[1])
            changed = True
    return cur, changed


def _outermost_ts_entry_spans(file_src: str) -> List[Tuple[int, int]]:
    """Return sorted outermost `{...}` spans of TS/JSON catalog entries in `file_src`."""
    slug_hits = list(SLUG_PROP_RE.finditer(file_src))
    if not slug_hits:
        return []
    spans = _object_spans_for_positions(file_src, [m.start() for m in slug_hits])
    raw_spans: List[Tuple[int, int]] = []
    for m in slug_hits:
        sp = spans.get(m.start())
        if not sp:
            continue
        obj = file_src[sp[0] : sp[1]]
        if not TITLE_PROP_RE.search(obj) and not H1_PROP_RE.search(obj):
            continue
        raw_spans.append(sp)
    unique_spans = sorted(set(raw_spans), key=lambda se: (se[0], -se[1]))
    outer: List[Tuple[int, int]] = []
    for s, e in unique_spans:
        if any(os <= s and e <= oe for os, oe in outer):
            continue
        outer.append((s, e))
    return sorted(outer, key=lambda se: se[1])


def _matching_close_bracket(src: str, open_idx: int) -> int:
    """Find matching `]` for `[` at `open_idx`, ignoring strings and comments."""
    depth, quote, i, n = 0, None, open_idx, len(src)
    while i < n:
        c = src[i]
        if quote:
            if c == "\\":
                i += 2
                continue
            if c == quote:
                quote = None
        elif c in ("'", '"', "`"):
            quote = c
        elif c == "/" and i + 1 < n and src[i + 1] == "/":
            nl = src.find("\n", i + 2)
            i = n if nl < 0 else nl
            continue
        elif c == "/" and i + 1 < n and src[i + 1] == "*":
            end_c = src.find("*/", i + 2)
            i = n if end_c < 0 else end_c + 2
            continue
        elif c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return -1


def insert_ts_entry_obj(file_src: str, obj_src: str, is_json: bool = False) -> str:
    """Re-insert an entry object literal into a TS (`_entries.push(...)` or array) or JSON catalog file."""
    clean_obj = obj_src.strip()
    outer = _outermost_ts_entry_spans(file_src)
    if outer:
        last_s, last_e = outer[-1]
        if not is_json:
            push_before = re.search(r"(?:^|\n)[ \t]*([A-Za-z_$][\w$]*)\.push\(\s*\Z", file_src[:last_s])
            push_after = re.match(r"\s*(?:,\s*)?\)\s*;?", file_src[last_e:])
            if push_before and push_after:
                push_var = push_before.group(1)
                insert_pos = last_e + push_after.end()
                return file_src[:insert_pos] + f"\n\n{push_var}.push({clean_obj});" + file_src[insert_pos:]

        m_comma = re.match(r"[ \t]*,", file_src[last_e:])
        if is_json:
            after_start = last_e + m_comma.end() if m_comma else last_e
            return file_src[:last_e] + ",\n  " + clean_obj + file_src[after_start:]
        if m_comma:
            insert_pos = last_e + m_comma.end()
            return file_src[:insert_pos] + "\n  " + clean_obj + "," + file_src[insert_pos:]
        return file_src[:last_e] + ",\n  " + clean_obj + "," + file_src[last_e:]

    if not is_json:
        for m_exp in re.finditer(
            r"^[ \t]*export\s+const\s+[A-Za-z_$][\w$]*(?:\s*:\s*[^=\n]+)?=\s*([A-Za-z_$][\w$]*)\b",
            file_src,
            re.MULTILINE,
        ):
            push_var = m_exp.group(1)
            if re.search(rf"\b{re.escape(push_var)}\s*(?::[^=\n]+)?=\s*\[\s*\]", file_src[: m_exp.start()]):
                return file_src[: m_exp.start()] + f"{push_var}.push({clean_obj});\n\n" + file_src[m_exp.start() :]
        m_decl = re.search(
            r"^[ \t]*(?:export\s+)?(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*(?::[^=\n]+)?=\s*\[\s*\][ \t]*;?[ \t]*\r?\n?",
            file_src,
            re.MULTILINE,
        )
        if m_decl:
            push_var = m_decl.group(1)
            return file_src[: m_decl.end()] + f"\n{push_var}.push({clean_obj});\n" + file_src[m_decl.end() :]
        m_arr = re.search(
            r"(?:export\s+)?(?:const|let|var)\s+[A-Za-z_$][\w$]*(?:\s*:[^=\n]+)?=\s*\[",
            file_src,
        )
        if m_arr:
            open_idx = file_src.find("[", m_arr.start())
            close_idx = _matching_close_bracket(file_src, open_idx)
            if close_idx >= 0:
                before = file_src[:close_idx].rstrip()
                sep = ",\n  " if not before.endswith("[") and not before.endswith(",") else "\n  "
                return before + sep + clean_obj + ",\n" + file_src[close_idx:]

    close_bracket = file_src.rfind("]")
    if close_bracket >= 0:
        before = file_src[:close_bracket].rstrip()
        sep = ",\n  " if not before.endswith("[") and not before.endswith(",") else "\n  "
        tail_comma = "" if is_json else ","
        return before + sep + clean_obj + f"{tail_comma}\n" + file_src[close_bracket:]
    return file_src


def remove_object_span_from_array_ts(file_src: str, span_start: int, span_end: int) -> Tuple[str, str]:
    """Remove an object literal `[span_start:span_end]` (or its enclosing `.push({...});` call) cleanly.

    Returns `(updated_file_src, exact_removed_slice)`.
    """
    push_before = re.search(r"(?:^|\n)([ \t]*[A-Za-z_$][\w$]*\.push\(\s*)\Z", file_src[:span_start])
    push_after = re.match(r"\s*(?:,\s*)?\)\s*;?[ \t]*\r?\n?", file_src[span_end:])
    if push_before and push_after:
        stmt_start = push_before.start(1)
        stmt_end = span_end + push_after.end()
        if stmt_start > 0 and file_src[stmt_start - 1] == "\n" and file_src[stmt_end : stmt_end + 1] == "\n":
            stmt_start -= 1
        return file_src[:stmt_start] + file_src[stmt_end:], file_src[stmt_start:stmt_end]

    end = span_end
    m = re.match(r"[ \t]*,[ \t]*\r?\n?", file_src[end:])
    if m:
        end += m.end()
        return file_src[:span_start] + file_src[end:], file_src[span_start:end]
    lm = re.search(r",[ \t\r\n]*$", file_src[:span_start])
    start = lm.start() if lm else span_start
    return file_src[:start] + file_src[end:], file_src[start:end]


def rewire_links_across_repo(
    root: Path,
    site_cfg: Dict[str, Any],
    link_map: Dict[str, str],
    exclude_routes_files: Optional[Set[str]] = None,
    dry_run: bool = True,
) -> List[Dict[str, Any]]:
    """Rewrite every internal link matching `old_route -> new_route` across configured files.

    Returns exact swap records `[{file, old, new, count}]` so Watchdog can reverse them cleanly.
    """
    if not link_map:
        return []
    trailing = bool(site_cfg.get("trailing_slash", False))
    norm_map = {
        normalize_route(k, trailing_slash=trailing): normalize_route(v, trailing_slash=trailing)
        for k, v in link_map.items()
        if normalize_route(k, trailing_slash=trailing) != normalize_route(v, trailing_slash=trailing)
    }
    if not norm_map:
        return []

    swaps: List[Dict[str, Any]] = []
    seen_files: Set[Path] = set()
    for g in site_cfg.get("link_scan_globs") or ["data/*.ts"]:
        for fp in sorted(root.glob(g)):
            if not fp.is_file() or fp in seen_files:
                continue
            seen_files.add(fp)
            rel = fp.relative_to(root).as_posix()
            if exclude_routes_files and rel in exclude_routes_files:
                continue
            orig = fp.read_text(encoding="utf-8", errors="ignore")
            if not any(old_r in orig for old_r in norm_map):
                continue
            updated = orig

            for pat in (INTERNAL_HREF_PROP_RE, INTERNAL_JSX_HREF_RE, INTERNAL_MD_LINK_RE):
                def _repl(m: re.Match[str]) -> str:
                    target = normalize_route(m.group(2), trailing_slash=trailing)
                    replacement = norm_map.get(target)
                    if not replacement:
                        return m.group(0)
                    old_full = m.group(0)
                    new_full = f"{m.group(1)}{replacement}{m.group(3)}"
                    swaps.append({"file": rel, "old": old_full, "new": new_full})
                    return new_full

                updated = pat.sub(_repl, updated)

            if updated != orig and not dry_run:
                fp.write_text(updated, encoding="utf-8")

    return swaps


def update_sitemaps_xml(
    root: Path,
    sitemaps_glob: str,
    base_url: str,
    remove_routes: Iterable[str],
    restore_blocks: Optional[Dict[str, List[str]]] = None,
    dry_run: bool = True,
) -> Dict[str, List[str]]:
    """Remove `<url>...</url>` blocks for `remove_routes` (recording exact XML blocks per sitemap)
    and optionally re-insert `restore_blocks` before `</urlset>`.
    """
    base = base_url.rstrip("/")
    want_urls = {f"{base}{normalize_route(r)}" for r in remove_routes}
    want_urls |= {u + "/" for u in list(want_urls)}
    removed: Dict[str, List[str]] = {}

    url_block_re = re.compile(r"\s*<url>\s*<loc>([^<]+)</loc>[\s\S]*?</url>", re.IGNORECASE)

    for fp in sorted(root.glob(sitemaps_glob)):
        if not fp.is_file() or fp.name == "sitemap.xml":
            continue
        rel = fp.relative_to(root).as_posix()
        orig = fp.read_text(encoding="utf-8", errors="ignore")
        updated = orig

        if want_urls:
            def _check_block(m: re.Match[str]) -> str:
                loc = m.group(1).strip()
                if loc in want_urls or loc.rstrip("/") in want_urls:
                    removed.setdefault(rel, []).append(m.group(0))
                    return ""
                return m.group(0)

            updated = url_block_re.sub(_check_block, updated)

        if restore_blocks and rel in restore_blocks:
            for block in restore_blocks[rel]:
                if block.strip() and block.strip() not in updated:
                    close_idx = updated.rfind("</urlset>")
                    if close_idx >= 0:
                        updated = updated[:close_idx].rstrip() + "\n" + block.strip() + "\n</urlset>\n"

        if updated != orig and not dry_run:
            fp.write_text(updated, encoding="utf-8")

    return removed


def load_managed_redirects(root: Path, redirects_rel: str) -> List[Dict[str, Any]]:
    fp = root / redirects_rel
    if not fp.exists():
        return []
    try:
        data = json.loads(fp.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []


def update_managed_redirects(
    root: Path,
    redirects_rel: str,
    add_redirects: Sequence[Tuple[str, str]],
    remove_sources: Iterable[str] = (),
    dry_run: bool = True,
    trailing_slash: bool = False,
) -> List[Dict[str, Any]]:
    """Maintain a loop-free, chain-flattened redirect table in `redirects_rel`."""
    current = load_managed_redirects(root, redirects_rel)
    rm_set = {normalize_route(s, trailing_slash=trailing_slash) for s in remove_sources}
    table: Dict[str, str] = {}
    for row in current:
        s = normalize_route(str(row.get("source") or ""), trailing_slash=trailing_slash)
        d = normalize_route(str(row.get("destination") or ""), trailing_slash=trailing_slash)
        if s and d and s != d and s not in rm_set:
            table[s] = d

    for src, dst in add_redirects:
        s = normalize_route(src, trailing_slash=trailing_slash)
        d = normalize_route(dst, trailing_slash=trailing_slash)
        if s and d and s != d:
            table[s] = d

    # Flatten chains (A -> B -> C becomes A -> C) and drop any self/loop
    flattened: Dict[str, str] = {}
    for s, d in list(table.items()):
        seen = {s}
        cur = d
        loop = False
        while cur in table:
            if cur in seen:
                loop = True
                break
            seen.add(cur)
            cur = table[cur]
        if not loop and cur != s:
            flattened[s] = cur

    out = [
        {"source": s, "destination": flattened[s], "permanent": True}
        for s in sorted(flattened.keys())
    ]
    if not dry_run:
        fp = root / redirects_rel
        fp.parent.mkdir(parents=True, exist_ok=True)
        fp.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    return out


def _resolve_render_service_id(root: Path, site_cfg: Dict[str, Any]) -> str:
    explicit = str(site_cfg.get("render_static_service_id") or "").strip()
    if explicit:
        return explicit
    pin = root / ".claude" / "scripts" / "render-service-id"
    if pin.exists():
        val = pin.read_text(encoding="utf-8", errors="ignore").strip()
        if val.startswith("srv-"):
            return val
    return ""


def _resolve_render_api_key(explicit: Optional[str] = None) -> str:
    if explicit and explicit.strip():
        return explicit.strip()
    env_val = (os.environ.get("RENDER_API_KEY") or "").strip()
    if env_val:
        return env_val
    sec = Path.home() / ".claude" / "secrets.env"
    if sec.exists():
        for line in sec.read_text(encoding="utf-8", errors="ignore").splitlines():
            s = line.strip()
            if s.startswith("RENDER_API_KEY="):
                return s.split("=", 1)[1].strip().strip("'\"")
    return ""


def _redirect_location_matches(loc: str, expected_dest: str) -> bool:
    """Return True when an HTTP Location header targets expected_dest (ignoring edge query params)."""
    from urllib.parse import urlsplit

    raw_loc = (loc or "").strip()
    raw_dst = (expected_dest or "").strip()
    if not raw_loc or not raw_dst:
        return False
    loc_parts = urlsplit(raw_loc)
    dst_parts = urlsplit(raw_dst)
    if dst_parts.netloc and loc_parts.netloc and loc_parts.netloc.lower() != dst_parts.netloc.lower():
        return False
    loc_path = (loc_parts.path or "").rstrip("/") or "/"
    dst_path = (dst_parts.path or "").rstrip("/") or "/"
    return loc_path == dst_path


def verify_live_redirects(
    base_url: str,
    managed_redirects: Sequence[Dict[str, Any]],
    limit: int = 30,
) -> Dict[str, Any]:
    """Probe live edge HTTP 301/308 redirects without following redirects."""
    import time
    import urllib.error
    import urllib.request

    class _NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None

    opener = urllib.request.build_opener(_NoRedirect)
    base = base_url.rstrip("/")
    sample = list(managed_redirects[:limit])
    verified = 0
    failures: List[str] = []
    ts = int(time.time())

    for row in sample:
        src = normalize_route(str(row.get("source") or ""))
        dst = normalize_route(str(row.get("destination") or ""))
        if not src or not dst:
            continue
        url = f"{base}{src}?v={ts}"
        ok = False
        last_status = "err"
        for attempt in range(2):
            try:
                req = urllib.request.Request(
                    url, method="HEAD", headers={"User-Agent": "Layer3CatalogGov/1.0"}
                )
                with opener.open(req, timeout=15) as resp:
                    last_status = f"HTTP {resp.status}"
            except urllib.error.HTTPError as e:
                loc = e.headers.get("Location") or ""
                last_status = f"HTTP {e.code}->{loc}"
                if e.code in (301, 308) and _redirect_location_matches(loc, dst):
                    ok = True
                    break
            except Exception as e:
                last_status = str(e)[:80]
            if attempt == 0:
                time.sleep(1.5)
        if ok:
            verified += 1
        else:
            failures.append(f"{src} ({last_status})")

    return {"checked": len(sample), "verified_301": verified, "failures": failures}


def sync_render_static_redirects(
    root: Path,
    site_cfg: Dict[str, Any],
    managed_redirects: Sequence[Dict[str, Any]],
    removed_sources: Iterable[str] = (),
    api_key: Optional[str] = None,
    dry_run: bool = False,
    verify_live: bool = True,
    http_caller: Optional[Any] = None,
) -> Dict[str, Any]:
    """Idempotently sync managed 301 redirects onto a Render Static Site at priority 0.

    - Ensures every entry in `managed_redirects` exists as a Render `redirect` rule
      above all wildcard `:slug` rewrite rules (`priority: 0`).
    - Deletes any stale Render `redirect` rule in `removed_sources` (for Watchdog rollbacks).
    - Portable across all fleet repos via `.claude/scripts/render-service-id` or `site.json`.
    """
    import urllib.parse
    import urllib.request

    svc_id = _resolve_render_service_id(root, site_cfg)
    if not svc_id:
        return {"status": "skipped", "reason": "no_render_static_service_id"}
    token = _resolve_render_api_key(api_key)
    if not token and http_caller is None:
        return {"status": "skipped", "reason": "no_render_api_key", "service_id": svc_id}

    def _call(method: str, path: str, payload: Optional[Dict[str, Any]] = None) -> Tuple[int, Any]:
        if http_caller is not None:
            return http_caller(method, path, payload)
        import urllib.error
        url = f"https://api.render.com/v1{path}"
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        hdrs = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
        if data is not None:
            hdrs["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, method=method, headers=hdrs)
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                raw = resp.read().decode("utf-8", errors="ignore").strip()
                return resp.status, (json.loads(raw) if raw else {})
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="ignore")[:300]
            raise RuntimeError(f"Render API {method} {path} HTTP {exc.code}: {err_body}") from exc

    # Mode A: Scalable wildcard rewrite mode (bypasses Render's 200-redirect-rule cap forever
    # by routing content hubs through `/api/geo-serve`, which serves unlimited 301s from JSON).
    sync_mode = str(site_cfg.get("redirect_sync_mode") or "direct_redirect")
    geo_endpoint = str(site_cfg.get("geo_serve_endpoint") or "").rstrip("/")
    rewrite_patterns = list(site_cfg.get("geo_serve_rewrite_patterns") or [])
    if sync_mode == "geo_serve_rewrite" and geo_endpoint:
        # Autonomously derive wildcard `/:slug` patterns for any new content section in managed_redirects
        seen_pats = set(rewrite_patterns)
        for row in managed_redirects:
            src = normalize_route(str(row.get("source") or ""))
            parts = [p for p in src.split("/") if p]
            if len(parts) >= 2:
                derived = "/" + "/".join(parts[:-1]) + "/:slug"
                if derived not in seen_pats:
                    seen_pats.add(derived)
                    rewrite_patterns.append(derived)
    if sync_mode == "geo_serve_rewrite" and geo_endpoint and rewrite_patterns:
        existing_rewrites: Dict[str, Dict[str, Any]] = {}
        _, batch = _call("GET", f"/services/{svc_id}/routes?type=rewrite&limit=100", None)
        if isinstance(batch, list):
            for item in batch:
                rt = item.get("route") if isinstance(item, dict) and "route" in item else item
                if isinstance(rt, dict) and rt.get("source"):
                    existing_rewrites[str(rt["source"])] = rt

        def _probe_geo_serve_301(src_path: str, dst_path: str) -> bool:
            if http_caller is not None:
                return True
            import urllib.error
            class _NoRedir(urllib.request.HTTPRedirectHandler):
                def redirect_request(self, req, fp, code, msg, headers, newurl):
                    return None
            op = urllib.request.build_opener(_NoRedir)
            probe_url = f"{geo_endpoint}?path={urllib.parse.quote(src_path, safe='/')}"
            try:
                req = urllib.request.Request(
                    probe_url, method="HEAD", headers={"User-Agent": "Layer3CatalogGov/1.0"}
                )
                with op.open(req, timeout=15):
                    return False
            except urllib.error.HTTPError as exc:
                loc = exc.headers.get("Location") or ""
                return exc.code in (301, 308) and _redirect_location_matches(loc, dst_path)
            except Exception:
                return False

        def _free_redundant_redirect_slots(slots_needed: int) -> int:
            """Free slots when Render is at its 200-rule limit by retiring ONLY individual
            `type=redirect` rules that are already covered by an active `geo-serve` wildcard
            rewrite AND verified to return the exact same HTTP 301 from `geo-serve`."""
            covered_files = list(site_cfg.get("geo_serve_static_redirect_files") or [])
            if not covered_files:
                for rel in (site_cfg.get("redirects_file") or "", "data/legacy-static-redirects.json"):
                    if rel:
                        covered_files.append(rel)
            covered_map: Dict[str, str] = {}
            for rel in covered_files:
                for row in load_managed_redirects(root, rel):
                    s = normalize_route(str(row.get("source") or ""))
                    d_raw = str(row.get("destination") or "").strip()
                    d = d_raw if d_raw.startswith("http") else normalize_route(d_raw)
                    if s and d:
                        covered_map[s] = d

            active_prefixes: List[str] = []
            for rw_src, rw_obj in existing_rewrites.items():
                if rw_src.endswith("/:slug") and str(rw_obj.get("destination") or "").startswith(geo_endpoint):
                    active_prefixes.append(rw_src[: -len(":slug")])

            if not covered_map or not active_prefixes:
                return 0

            _, redir_batch = _call("GET", f"/services/{svc_id}/routes?type=redirect&limit=100", None)
            freed = 0
            if isinstance(redir_batch, list):
                for item in redir_batch:
                    if freed >= slots_needed:
                        break
                    rt = item.get("route") if isinstance(item, dict) and "route" in item else item
                    if not isinstance(rt, dict) or not rt.get("id"):
                        continue
                    src = str(rt.get("source") or "")
                    dst_raw = str(rt.get("destination") or "").strip()
                    if "*" in src or ":" in src:
                        continue
                    norm_src = normalize_route(src)
                    norm_dst = dst_raw if dst_raw.startswith("http") else normalize_route(dst_raw)
                    if not any(norm_src.startswith(pref) for pref in active_prefixes):
                        continue
                    if covered_map.get(norm_src) != norm_dst:
                        continue
                    if not _probe_geo_serve_301(norm_src, norm_dst):
                        continue
                    if not dry_run:
                        _call("DELETE", f"/services/{svc_id}/routes/{rt['id']}", None)
                    freed += 1
            return freed

        missing_patterns: List[Tuple[str, str]] = []
        already_ok = 0
        for pat in rewrite_patterns:
            want_dest = f"{geo_endpoint}?path={pat}"
            cur = existing_rewrites.get(pat)
            if cur and str(cur.get("destination") or "") == want_dest:
                already_ok += 1
            else:
                missing_patterns.append((pat, want_dest))

        created = 0
        deleted = 0
        freed_once = False
        for idx, (pat, want_dest) in enumerate(missing_patterns):
            if dry_run:
                created += 1
                continue
            try:
                _call(
                    "POST",
                    f"/services/{svc_id}/routes",
                    {"type": "rewrite", "source": pat, "destination": want_dest},
                )
                created += 1
            except RuntimeError as exc:
                msg = str(exc).lower()
                if ("maximum limit" in msg or "limit of 200" in msg) and not freed_once:
                    freed_once = True
                    remaining = len(missing_patterns) - idx
                    freed = _free_redundant_redirect_slots(remaining + 2)
                    deleted += freed
                    if freed > 0:
                        _call(
                            "POST",
                            f"/services/{svc_id}/routes",
                            {"type": "rewrite", "source": pat, "destination": want_dest},
                        )
                        created += 1
                        continue
                raise

        out_rw: Dict[str, Any] = {
            "status": "dry_run" if dry_run else "synced",
            "mode": "geo_serve_rewrite",
            "service_id": svc_id,
            "created": created,
            "updated": 0,
            "deleted": deleted,
            "already_ok": already_ok,
        }
        if verify_live and not dry_run and http_caller is None and managed_redirects:
            out_rw["live_check"] = verify_live_redirects(str(site_cfg.get("base_url") or ""), managed_redirects)
        return out_rw

    # 1. Fetch existing routes (handle cursor safely with seen_ids guard)
    existing_routes: List[Dict[str, Any]] = []
    seen_ids: Set[str] = set()
    cursor = ""
    for _ in range(25):
        qs = "?limit=100" + (f"&cursor={urllib.parse.quote(cursor)}" if cursor else "")
        _, batch = _call("GET", f"/services/{svc_id}/routes{qs}", None)
        if not isinstance(batch, list) or not batch:
            break
        added_this_page = 0
        for item in batch:
            rt = item.get("route") if isinstance(item, dict) and "route" in item else item
            if not isinstance(rt, dict):
                continue
            rid = str(rt.get("id") or "")
            if rid and rid in seen_ids:
                continue
            if rid:
                seen_ids.add(rid)
            existing_routes.append(rt)
            added_this_page += 1
        if len(batch) < 100 or added_this_page == 0:
            break
        last_item = batch[-1]
        cursor = str(last_item.get("cursor") or "") if isinstance(last_item, dict) else ""
        if not cursor:
            break

    min_rewrite_prio = min(
        (int(r.get("priority", 999999)) for r in existing_routes if r.get("type") == "rewrite"),
        default=999999,
    )
    by_source: Dict[str, List[Dict[str, Any]]] = {}
    for r in existing_routes:
        if r.get("type") == "redirect" and r.get("source"):
            by_source.setdefault(normalize_route(str(r["source"])), []).append(r)

    created = 0
    updated = 0
    deleted = 0
    already_ok = 0

    # 2. Remove reversed redirects (Watchdog rollback)
    rm_set = {normalize_route(s) for s in removed_sources if s}
    for src in sorted(rm_set):
        for r in by_source.get(src, []):
            if not dry_run and r.get("id"):
                _call("DELETE", f"/services/{svc_id}/routes/{r['id']}", None)
            deleted += 1

    # 3. Ensure every managed redirect exists above wildcard rewrites (priority=0)
    for row in managed_redirects:
        src = normalize_route(str(row.get("source") or ""))
        dst = normalize_route(str(row.get("destination") or ""))
        if not src or not dst or src == dst or src in rm_set:
            continue
        matches = by_source.get(src, [])
        good = [
            m for m in matches
            if normalize_route(str(m.get("destination") or "")) == dst
            and int(m.get("priority", 999999)) < min_rewrite_prio
        ]
        if good and len(matches) == 1:
            already_ok += 1
            continue
        # Remove mismatched / mis-prioritized / duplicate rules for this source
        for m in matches:
            if not dry_run and m.get("id"):
                _call("DELETE", f"/services/{svc_id}/routes/{m['id']}", None)
        if not dry_run:
            _call(
                "POST",
                f"/services/{svc_id}/routes",
                {"type": "redirect", "source": src, "destination": dst, "priority": 0},
            )
        if matches:
            updated += 1
        else:
            created += 1

    out: Dict[str, Any] = {
        "status": "dry_run" if dry_run else "synced",
        "service_id": svc_id,
        "created": created,
        "updated": updated,
        "deleted": deleted,
        "already_ok": already_ok,
        "min_rewrite_priority": min_rewrite_prio,
    }
    if verify_live and not dry_run and http_caller is None and managed_redirects:
        if created > 0 or updated > 0:
            import time
            time.sleep(6.0)
        out["live_check"] = verify_live_redirects(str(site_cfg.get("base_url") or ""), managed_redirects)
    return out


def known_static_routes(root: Path, site_cfg: Dict[str, Any]) -> Set[str]:
    """Collect valid static Next.js / Astro page routes outside dynamic `[slug]` catalogs."""
    trailing = bool(site_cfg.get("trailing_slash", False))
    routes: Set[str] = {normalize_route(p, trailing_slash=trailing) for p in site_cfg.get("core_route_prefixes") or []}
    pages_dir = root / "src" / "pages"
    if pages_dir.exists():
        for ext in ("*.tsx", "*.astro"):
            for fp in pages_dir.rglob(ext):
                rel = fp.relative_to(pages_dir).as_posix()
                if rel.startswith(("api/", "_")) or "[" in rel or fp.name.startswith("404."):
                    continue
                route = "/" + re.sub(r"(^|/)index\.(tsx|astro)$", "", rel)
                route = re.sub(r"\.(tsx|astro)$", "", route)
                routes.add(normalize_route(route or "/", trailing_slash=trailing))
    app_dir = root / "app"
    if app_dir.exists():
        for fp in app_dir.rglob("page.tsx"):
            rel = fp.parent.relative_to(app_dir).as_posix()
            if rel.startswith(("api", "_")) or "[" in rel:
                continue
            route = "/" if rel == "." else f"/{rel}"
            routes.add(normalize_route(route, trailing_slash=trailing))
    return routes


def verify_mechanical_gates(
    root: Path,
    site_cfg: Dict[str, Any],
    catalog: Optional[Dict[str, CatalogEntry]] = None,
    managed_redirects: Optional[Sequence[Dict[str, Any]]] = None,
    touched_routes: Optional[Set[str]] = None,
) -> Tuple[bool, List[str]]:
    """Step 5 Mechanical Gate (zero editorial policing):
      1. Zero redirect loops or multi-hop chains in managed redirects.
      2. Every redirect destination resolves to a live, non-quarantined page.
      3. Zero live indexed pages contain internal links pointing to a quarantined (`draft: true`)
         or newly-redirected URL (or broken touched route).
    """
    trailing = bool(site_cfg.get("trailing_slash", False))
    entries = catalog if catalog is not None else scan_catalog(root, site_cfg)
    redirects = list(managed_redirects if managed_redirects is not None else load_managed_redirects(root, site_cfg["redirects_file"]))
    static_ok = known_static_routes(root, site_cfg)
    errors: List[str] = []

    redir_map = {
        normalize_route(r["source"], trailing_slash=trailing): normalize_route(r["destination"], trailing_slash=trailing)
        for r in redirects
        if r.get("source") and r.get("destination")
    }
    quarantined = {r for r, e in entries.items() if e.draft}
    live_routes = ({r for r, e in entries.items() if not e.draft} | static_ok) - set(redir_map.keys())

    # 1 & 2: Redirect integrity
    for src, dst in redir_map.items():
        if src == dst:
            errors.append(f"Self-redirect detected: {src} -> {dst}")
        if dst in redir_map:
            errors.append(f"Redirect chain detected: {src} -> {dst} -> {redir_map[dst]}")
        if dst in quarantined:
            errors.append(f"Redirect points to quarantined page: {src} -> {dst}")
        if dst not in live_routes:
            errors.append(f"Redirect destination does not resolve to a live page: {src} -> {dst}")

    # 3: Outgoing links from live indexed pages
    check_targets = set(redir_map.keys()) | (touched_routes or set())
    for route, entry in entries.items():
        if entry.draft or route in redir_map:
            continue
        for target in entry.outgoing_internal_links:
            if target in redir_map:
                errors.append(f"Live page {route} still links to redirected URL {target}")
            elif target in quarantined and (touched_routes is None or target in touched_routes):
                errors.append(f"Live page {route} links to quarantined page {target}")
            elif touched_routes and target in touched_routes and target not in live_routes:
                errors.append(f"Live page {route} has broken link to retired route {target}")

    return len(errors) == 0, errors
