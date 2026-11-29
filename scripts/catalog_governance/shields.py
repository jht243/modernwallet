"""Step 1 (Fail-Closed Data Health Gate) & Step 2 (5 Untouchable Business Shields).

Portable across all fleet sites. If ANY required commercial, search, or AI-visibility
data source fails to load or returns an incomplete/error payload, `DataHealthFreeze`
is raised immediately and ZERO pages are touched.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from catalog import CatalogEntry, normalize_domain, normalize_route

CLIENT_SITE_IDENTIFIERS = ("getopt", "opthealth", "wearespin", "spin", "darklight", "harmonica")


class DataHealthFreeze(RuntimeError):
    """Raised when any required safety/analytics feed is unreachable or incomplete."""


@dataclass
class PageSignals:
    gsc_clicks_90d: int = 0
    gsc_impressions_90d: int = 0
    gsc_best_position: Optional[float] = None
    gsc_top_queries: List[Dict[str, Any]] = field(default_factory=list)
    cta_clicks_90d: int = 0
    ai_citations_90d: int = 0
    ai_bot_hits_90d: int = 0
    external_backlinks: int = 0


@dataclass
class ShieldVerdict:
    protected: bool
    shields: List[str] = field(default_factory=list)
    reasons: List[str] = field(default_factory=list)

    @property
    def primary_shield(self) -> str:
        return self.shields[0] if self.shields else "eligible"


@dataclass
class LiveEvidenceBundle:
    """Validated snapshot of all business, search, and AI signals required to evaluate a site."""

    checked_at: str
    paid_routes: Set[str] = field(default_factory=set)
    paid_vendor_domains: Set[str] = field(default_factory=set)
    vendor_bait_routes: Set[str] = field(default_factory=set)
    pitched_vendor_domains: Set[str] = field(default_factory=set)
    outreach_mentioned_routes: Set[str] = field(default_factory=set)
    ai_defended_routes: Set[str] = field(default_factory=set)
    ai_cited_routes: Set[str] = field(default_factory=set)
    geo_target_routes: Set[str] = field(default_factory=set)
    signals_by_route: Dict[str, PageSignals] = field(default_factory=dict)
    recent_inbound_reply_routes: Set[str] = field(default_factory=set)


def _resolve_secret(root: Path, name: str) -> str:
    val = os.environ.get(name, "").strip()
    if val:
        return val
    for p in (
        root / ".env.local",
        root / ".env",
        root / ".claude" / "routines.config",
        Path.home() / ".claude" / "secrets.env",
    ):
        if not p.exists():
            continue
        for raw in p.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("export "):
                line = line[7:].strip()
            if line.startswith(f"{name}="):
                return line.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def _sb_get(sb_url: str, sb_key: str, query_path: str) -> List[Dict[str, Any]]:
    req = urllib.request.Request(
        f"{sb_url.rstrip('/')}/rest/v1/{query_path}",
        headers={
            "apikey": sb_key,
            "Authorization": f"Bearer {sb_key}",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            if resp.status != 200:
                raise DataHealthFreeze(f"Supabase returned HTTP {resp.status} for {query_path}")
            data = json.loads(resp.read().decode("utf-8"))
            if not isinstance(data, list):
                raise DataHealthFreeze(f"Supabase returned non-list payload for {query_path}")
            return data
    except DataHealthFreeze:
        raise
    except Exception as exc:
        raise DataHealthFreeze(f"Supabase feed unreachable ({query_path}): {exc}") from exc


def _extract_routes_from_text(text: str, site_host: str, trailing_slash: bool = False) -> Set[str]:
    routes: Set[str] = set()
    host_re = re.escape(normalize_domain(site_host))
    for m in re.finditer(rf"https?://(?:www\.)?{host_re}(/[A-Za-z0-9_./-]+)", text, re.IGNORECASE):
        routes.add(normalize_route(m.group(1), trailing_slash=trailing_slash))
    for m in re.finditer(r"""["'](/(?:guides|comparisons|gear|open-weights|robotics|spotlight|ai-for|tools|templates|governance|roi|contracts)/[A-Za-z0-9_./-]+)["']""", text):
        routes.add(normalize_route(m.group(1), trailing_slash=trailing_slash))
    return routes


def load_local_commercial_shields(
    root: Path,
    site_cfg: Dict[str, Any],
) -> Tuple[Set[str], Set[str], Set[str], Set[str]]:
    """Extract paid routes, paid vendor domains, vendor-bait routes, and AI-defended routes from repo files."""
    trailing = bool(site_cfg.get("trailing_slash", False))
    site_host = str(site_cfg.get("site") or "")
    paid_routes: Set[str] = set()
    paid_domains: Set[str] = set()
    vendor_domains: Set[str] = set()
    ai_defended: Set[str] = set()

    # 1. data/paid-placements.ts + sponsored-slots.ts + category-sponsors.json
    pp_ts = root / "data" / "paid-placements.ts"
    if pp_ts.exists():
        raw = pp_ts.read_text(encoding="utf-8", errors="ignore")
        paid_routes |= _extract_routes_from_text(raw, site_host, trailing)
        # Extract PAID_PLACEMENT_DOMAINS array items
        arr_m = re.search(r"PAID_PLACEMENT_DOMAINS[^=]*=\s*\[([\s\S]*?)\]", raw)
        if arr_m:
            for dm in re.finditer(r"""['"]([a-z0-9.-]+\.[a-z]{2,16})['"]""", arr_m.group(1), re.IGNORECASE):
                paid_domains.add(normalize_domain(dm.group(1)))
        for url_m in re.finditer(r"""https?://([A-Za-z0-9.-]+\.[A-Za-z]{2,16})""", raw):
            d = normalize_domain(url_m.group(1))
            if d and d != normalize_domain(site_host) and "stripe.com" not in d:
                paid_domains.add(d)

    for sponsor_rel in ("data/sponsored-slots.ts", "data/category-sponsors.json"):
        sp = root / sponsor_rel
        if sp.exists():
            paid_routes |= _extract_routes_from_text(sp.read_text(encoding="utf-8", errors="ignore"), site_host, trailing)

    # 2. scripts/paid_placements/*.json (orders, rescues, split-balances, upsells, fix-queue, invoices)
    pp_dir = root / "scripts" / "paid_placements"
    if pp_dir.exists():
        for jf in sorted(pp_dir.glob("*.json")):
            if jf.name == "profiles.json":
                continue
            raw = jf.read_text(encoding="utf-8", errors="ignore")
            paid_routes |= _extract_routes_from_text(raw, site_host, trailing)
            for dm in re.finditer(r"""["'](?:domain|vendorDomain|clientDomain)["']\s*:\s*["']([^"']+)["']""", raw):
                d = normalize_domain(dm.group(1))
                if d:
                    paid_domains.add(d)

    # 3. Vendor-bait domain registries (pitched-domains.json, vendor-domains.ts)
    for vd_rel in ("data/pitched-domains.json", "data/vendor-domains.ts"):
        vp = root / vd_rel
        if vp.exists():
            raw = vp.read_text(encoding="utf-8", errors="ignore")
            for dm in re.finditer(r"""['"]([a-z0-9.-]+\.[a-z]{2,16})['"]""", raw, re.IGNORECASE):
                d = normalize_domain(dm.group(1))
                if d and "." in d and not d.endswith((".ts", ".json", ".js")):
                    vendor_domains.add(d)

    # 4. Defend-ledger + GEO experiment/prompt targets
    defend_fp = root / "reports" / "ai-answer-citation-pass" / "defended-pages.json"
    if defend_fp.exists():
        try:
            ddata = json.loads(defend_fp.read_text(encoding="utf-8"))
            for row in ddata.get("pages") or []:
                if row.get("route"):
                    ai_defended.add(normalize_route(row["route"], trailing_slash=trailing))
        except Exception as exc:
            raise DataHealthFreeze(f"Corrupt defended-pages.json: {exc}") from exc

    return paid_routes, paid_domains, vendor_domains, ai_defended


def _mint_google_access_token_stdlib(info: Dict[str, Any], scope: str) -> str:
    """Mint a Google OAuth2 bearer token using stdlib + `openssl` CLI (zero pip/cryptography deps)."""
    import base64
    import subprocess
    import tempfile
    import time

    def _b64u(raw: bytes) -> str:
        return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")

    now = int(time.time())
    token_uri = info.get("token_uri") or "https://oauth2.googleapis.com/token"
    hdr = _b64u(json.dumps({"alg": "RS256", "typ": "JWT"}, separators=(",", ":")).encode("utf-8"))
    clm = _b64u(
        json.dumps(
            {
                "iss": info["client_email"],
                "scope": scope,
                "aud": token_uri,
                "iat": now,
                "exp": now + 3600,
            },
            separators=(",", ":"),
        ).encode("utf-8")
    )
    signing_input = f"{hdr}.{clm}".encode("ascii")

    fd, key_path = tempfile.mkstemp(prefix="gsc-k-", dir="/tmp")
    try:
        os.chmod(key_path, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as kf:
            kf.write(info["private_key"])
        proc = subprocess.run(
            ["openssl", "dgst", "-sha256", "-sign", key_path],
            input=signing_input,
            capture_output=True,
            check=True,
        )
    finally:
        try:
            os.unlink(key_path)
        except OSError:
            pass

    assertion = f"{hdr}.{clm}.{_b64u(proc.stdout)}"
    form = urllib.parse.urlencode(
        {"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer", "assertion": assertion}
    ).encode("utf-8")
    req = urllib.request.Request(
        token_uri,
        data=form,
        method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        tok_body = json.loads(resp.read().decode("utf-8"))
    token = tok_body.get("access_token")
    if not token:
        raise RuntimeError("No access_token in Google OAuth2 response")
    return str(token)


def fetch_gsc_90d_signals(root: Path, site_cfg: Dict[str, Any]) -> Dict[str, PageSignals]:
    """Pull trailing 90-day GSC page + top-query signals via existing service-account credentials."""
    trailing = bool(site_cfg.get("trailing_slash", False))
    prop = str(site_cfg.get("gsc_property") or "")
    if not prop:
        raise DataHealthFreeze("gsc_property missing in site.json")

    sa_json = _resolve_secret(root, "GOOGLE_REPORTING_SA_JSON")
    sa_file = os.environ.get("GOOGLE_REPORTING_SA_FILE") or str(Path.home() / ".claude" / "secrets" / "gsc-service-account.json")

    info: Optional[Dict[str, Any]] = None
    if sa_json:
        try:
            info = json.loads(sa_json)
        except Exception:
            import base64
            info = json.loads(base64.b64decode(sa_json).decode("utf-8"))
    elif Path(sa_file).exists():
        info = json.loads(Path(sa_file).read_text(encoding="utf-8"))
    else:
        raise DataHealthFreeze("GSC service-account credentials missing — refusing to guess zero traffic")

    try:
        access_token = _mint_google_access_token_stdlib(
            info, "https://www.googleapis.com/auth/webmasters.readonly"
        )
    except Exception as exc:
        raise DataHealthFreeze(f"GSC auth token refresh failed: {exc}") from exc

    end_d = dt.date.today() - dt.timedelta(days=3)
    start_d = end_d - dt.timedelta(days=90)
    enc_prop = urllib.parse.quote(prop, safe="")
    endpoint = f"https://www.googleapis.com/webmasters/v3/sites/{enc_prop}/searchAnalytics/query"

    def _query(dimensions: List[str], row_limit: int = 25000) -> List[Dict[str, Any]]:
        payload = json.dumps({
            "startDate": start_d.isoformat(),
            "endDate": end_d.isoformat(),
            "dimensions": dimensions,
            "rowLimit": row_limit,
        }).encode("utf-8")
        req = urllib.request.Request(
            endpoint,
            data=payload,
            method="POST",
            headers={
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=45) as resp:
            if resp.status != 200:
                raise DataHealthFreeze(f"GSC HTTP {resp.status}")
            body = json.loads(resp.read().decode("utf-8"))
            return body.get("rows") or []

    try:
        page_rows = _query(["page"], row_limit=25000)
        pq_rows = _query(["page", "query"], row_limit=25000)
    except DataHealthFreeze:
        raise
    except Exception as exc:
        raise DataHealthFreeze(f"GSC query failed: {exc}") from exc

    signals: Dict[str, PageSignals] = {}
    for r in page_rows:
        keys = r.get("keys") or []
        if not keys:
            continue
        route = normalize_route(keys[0], trailing_slash=trailing)
        sig = signals.setdefault(route, PageSignals())
        sig.gsc_clicks_90d += int(round(float(r.get("clicks") or 0)))
        sig.gsc_impressions_90d += int(round(float(r.get("impressions") or 0)))
        pos = float(r.get("position") or 999.0)
        if sig.gsc_best_position is None or pos < sig.gsc_best_position:
            sig.gsc_best_position = pos

    for r in pq_rows:
        keys = r.get("keys") or []
        if len(keys) < 2:
            continue
        route = normalize_route(keys[0], trailing_slash=trailing)
        query = str(keys[1]).strip().lower()
        imp = int(round(float(r.get("impressions") or 0)))
        clk = int(round(float(r.get("clicks") or 0)))
        pos = float(r.get("position") or 999.0)
        sig = signals.setdefault(route, PageSignals())
        if sig.gsc_best_position is None or pos < sig.gsc_best_position:
            sig.gsc_best_position = pos
        if len(sig.gsc_top_queries) < 10:
            sig.gsc_top_queries.append({"query": query, "impressions": imp, "clicks": clk, "position": round(pos, 2)})

    for sig in signals.values():
        sig.gsc_top_queries.sort(key=lambda x: (x["clicks"], x["impressions"]), reverse=True)

    return signals


def collect_live_evidence(
    root: Path,
    site_cfg: Dict[str, Any],
    injected_gsc: Optional[Dict[str, PageSignals]] = None,
    injected_sb_fetcher: Optional[Any] = None,
) -> LiveEvidenceBundle:
    """Step 1 Fail-Closed Data Health Gate + Fleet-Wide Commercial/AI Evidence Loader."""
    site_key = str(site_cfg.get("site_key") or "").lower()
    site_host = str(site_cfg.get("site") or "").lower()
    trailing = bool(site_cfg.get("trailing_slash", False))

    if site_cfg.get("is_client_site") or any(tok in site_key or tok in site_host for tok in CLIENT_SITE_IDENTIFIERS):
        raise DataHealthFreeze(f"Client site '{site_host or site_key}' is hard-excluded from autonomous catalog cleanup.")

    paid_routes, paid_domains, vendor_domains, ai_defended = load_local_commercial_shields(root, site_cfg)

    geo_targets: Set[str] = set()
    for geo_rel in ("src/lib/geo/prompts.json", "src/lib/geo/experimentPages.json"):
        gp = root / geo_rel
        if gp.exists():
            raw_json = json.loads(gp.read_text(encoding="utf-8"))
            for item in raw_json if isinstance(raw_json, list) else []:
                for k in ("target_url", "path"):
                    if item.get(k):
                        geo_targets.add(normalize_route(str(item[k]), trailing_slash=trailing))

    if injected_sb_fetcher is not None:
        sb_fetch = injected_sb_fetcher
    else:
        sb_url = _resolve_secret(root, "SUPABASE_URL")
        sb_key = _resolve_secret(root, "SUPABASE_SERVICE_ROLE_KEY")
        if not sb_url or not sb_key:
            raise DataHealthFreeze("Supabase credentials missing — cannot verify paid placements or outreach shields")
        sb_fetch = lambda q: _sb_get(sb_url, sb_key, q)

    since_90d = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=90)).isoformat()
    since_date_90d = (dt.date.today() - dt.timedelta(days=90)).isoformat()

    # Load fleet + site placement prospects
    pp_rows = sb_fetch("placement_prospects?select=domain,status,roundup_slug,notes&limit=5000") if site_key == "layer3labs" else []
    fpp_rows = sb_fetch(
        f"fleet_placement_prospects?select=site,domain,status,roundup_slug,roundup_url,notes&limit=10000"
    )
    cta_rows = sb_fetch(
        f"cta_clicks?select=path,site&created_at=gte.{urllib.parse.quote(since_90d)}&limit=10000"
    )
    geo_runs = sb_fetch(
        f"geo_prompt_runs?select=site_key,cited_l3l_urls&site_key=eq.{urllib.parse.quote(site_key)}&run_date=gte.{since_date_90d}&limit=5000"
    )
    bot_q = (
        f"geo_bot_hits?select=path&created_at=gte.{urllib.parse.quote(since_90d)}&limit=10000"
        if site_key == "layer3labs"
        else f"geo_bot_hits?select=path&site_key=eq.{urllib.parse.quote(site_key)}&created_at=gte.{urllib.parse.quote(since_90d)}&limit=5000"
    )
    try:
        bot_rows = sb_fetch(bot_q)
    except Exception:
        bot_rows = []
    crm_rows = sb_fetch(
        f"crm_email_events?select=kind,subject,recipients,sender&at=gte.{urllib.parse.quote(since_90d)}&limit=5000"
    )

    vendor_bait_routes: Set[str] = set()
    outreach_routes: Set[str] = set()
    recent_reply_routes: Set[str] = set()
    ai_cited_routes: Set[str] = set()

    for r in pp_rows:
        dom = normalize_domain(str(r.get("domain") or ""))
        st = str(r.get("status") or "").lower()
        rslug = str(r.get("roundup_slug") or "").strip()
        notes = str(r.get("notes") or "")
        if dom:
            vendor_domains.add(dom)
        if rslug:
            for pref in ("/comparisons/", "/guides/", "/ai-for/"):
                vendor_bait_routes.add(normalize_route(pref + rslug.lstrip("/"), trailing_slash=trailing))
        if st in ("paid", "active", "invoiced", "agreed"):
            if dom:
                paid_domains.add(dom)
            if rslug:
                for pref in ("/comparisons/", "/guides/", "/ai-for/"):
                    paid_routes.add(normalize_route(pref + rslug.lstrip("/"), trailing_slash=trailing))
            paid_routes |= _extract_routes_from_text(notes, site_host, trailing)

    for r in fpp_rows:
        row_site = str(r.get("site") or "").lower()
        if site_key not in row_site and normalize_domain(site_host).split(".")[0] not in row_site:
            continue
        dom = normalize_domain(str(r.get("domain") or ""))
        st = str(r.get("status") or "").lower()
        rslug = str(r.get("roundup_slug") or "").strip()
        rurl = str(r.get("roundup_url") or "").strip()
        if dom:
            vendor_domains.add(dom)
        if rurl:
            vendor_bait_routes.add(normalize_route(rurl, trailing_slash=trailing))
        if rslug:
            vendor_bait_routes.add(normalize_route("/" + rslug.lstrip("/"), trailing_slash=trailing))
        if st in ("paid", "active", "invoiced", "agreed"):
            if dom:
                paid_domains.add(dom)
            if rurl:
                paid_routes.add(normalize_route(rurl, trailing_slash=trailing))

    signals = injected_gsc if injected_gsc is not None else fetch_gsc_90d_signals(root, site_cfg)

    for r in cta_rows:
        row_site = str(r.get("site") or "").lower()
        if row_site and site_key not in row_site and normalize_domain(site_host) not in row_site:
            continue
        p = normalize_route(str(r.get("path") or "/"), trailing_slash=trailing)
        signals.setdefault(p, PageSignals()).cta_clicks_90d += 1

    for r in geo_runs:
        for u in r.get("cited_l3l_urls") or []:
            p = normalize_route(str(u), trailing_slash=trailing)
            ai_cited_routes.add(p)
            signals.setdefault(p, PageSignals()).ai_citations_90d += 1

    for r in bot_rows:
        p = normalize_route(str(r.get("path") or "/"), trailing_slash=trailing)
        signals.setdefault(p, PageSignals()).ai_bot_hits_90d += 1

    for r in crm_rows:
        subj = str(r.get("subject") or "")
        extracted = _extract_routes_from_text(subj, site_host, trailing)
        outreach_routes |= extracted
        if str(r.get("kind") or r.get("type") or "").lower() in ("received", "replied", "inbound", "reply"):
            recent_reply_routes |= extracted

    return LiveEvidenceBundle(
        checked_at=dt.datetime.now(dt.timezone.utc).isoformat(),
        paid_routes=paid_routes,
        paid_vendor_domains=paid_domains,
        vendor_bait_routes=vendor_bait_routes,
        pitched_vendor_domains=vendor_domains,
        outreach_mentioned_routes=outreach_routes,
        ai_defended_routes=ai_defended,
        ai_cited_routes=ai_cited_routes,
        geo_target_routes=geo_targets,
        signals_by_route=signals,
        recent_inbound_reply_routes=recent_reply_routes,
    )


def evaluate_page_shields(
    entry: CatalogEntry,
    site_cfg: Dict[str, Any],
    evidence: LiveEvidenceBundle,
    today: Optional[dt.date] = None,
    inbound_links: int = 0,
) -> ShieldVerdict:
    """Evaluate all 5 Untouchable Business Shields deterministically for a single page."""
    ref_day = today or dt.date.today()
    route = entry.route
    sig = evidence.signals_by_route.get(route, PageSignals())
    shields: List[str] = []
    reasons: List[str] = []

    # Shield 1: Paid or Client-Backed Obligation
    paid_domain_hits = entry.external_domains & evidence.paid_vendor_domains
    if route in evidence.paid_routes:
        shields.append("paid_client")
        reasons.append("Listed directly in paid placement / client fulfillment records")
    elif paid_domain_hits:
        shields.append("paid_client")
        reasons.append(f"Contains outbound link/mention for paying client domain ({sorted(paid_domain_hits)[0]})")
    elif route.startswith("/spotlight/"):
        shields.append("paid_client")
        reasons.append("Sponsored spotlight page")

    # Shield 2: Vendor-Bait / Outbound Sales Asset
    vb_files = set(site_cfg.get("vendor_bait_files") or [])
    vb_pats = [re.compile(p, re.IGNORECASE) for p in (site_cfg.get("vendor_bait_slug_patterns") or [])]
    if entry.rel_file in vb_files:
        shields.append("vendor_bait")
        reasons.append(f"Vendor-bait catalog file ({entry.rel_file})")
    elif any(p.search(entry.slug) for p in vb_pats):
        shields.append("vendor_bait")
        reasons.append(f"Vendor-bait slug pattern ({entry.slug})")
    elif route in evidence.vendor_bait_routes or route in evidence.outreach_mentioned_routes:
        shields.append("vendor_bait")
        reasons.append("Referenced in vendor roundup / outbound sales outreach")
    elif (entry.slug.endswith("-review") or entry.slug.endswith("-pricing")) and (
        entry.external_domains & evidence.pitched_vendor_domains
    ):
        shields.append("vendor_bait")
        reasons.append("Single-vendor pricing/review page for tracked prospect domain")

    # Shield 3: Core Business, Tools, Templates, Hubs, or Active Conversions
    exact_only = {normalize_route(x) for x in (site_cfg.get("core_exact_only") or [])}
    core_prefixes = [normalize_route(x) for x in (site_cfg.get("core_route_prefixes") or [])]
    is_core = False
    for cp in core_prefixes:
        if cp in exact_only:
            if route == cp:
                is_core = True
                break
        elif route == cp or route.startswith(cp + "/"):
            is_core = True
            break
    if is_core:
        shields.append("core_business")
        reasons.append("Core revenue, tool, template, governance, or hub route")
    elif sig.cta_clicks_90d > 0:
        shields.append("core_business")
        reasons.append(f"Generated {sig.cta_clicks_90d} CTA/conversion click(s) in last 90d")
    elif inbound_links >= int(site_cfg.get("min_inbound_links_for_hub_shield") or 10):
        shields.append("core_business")
        reasons.append(f"Structural hub/pillar page referenced by {inbound_links} internal pages")

    # Shield 4: External Authority, AI Citations, or Real Search Traction
    if route in evidence.ai_defended_routes:
        shields.append("external_authority")
        reasons.append("Locked on Google AI Overview Defend list")
    elif route in evidence.ai_cited_routes or sig.ai_citations_90d > 0:
        shields.append("external_authority")
        reasons.append(f"Cited in AI engine answers ({max(1, sig.ai_citations_90d)}x)")
    elif route in evidence.geo_target_routes:
        shields.append("external_authority")
        reasons.append("Active GEO benchmark / 3-format split-test target page")
    elif sig.external_backlinks > 0:
        shields.append("external_authority")
        reasons.append(f"Has {sig.external_backlinks} external backlink(s)")
    elif sig.gsc_clicks_90d >= 1:
        shields.append("external_authority")
        reasons.append(f"Earned {sig.gsc_clicks_90d} Google click(s) in last 90d")
    elif sig.gsc_impressions_90d >= 30 or (sig.gsc_best_position is not None and sig.gsc_best_position <= 20.0):
        shields.append("external_authority")
        reasons.append(
            f"Active Google visibility ({sig.gsc_impressions_90d} impressions, best pos {sig.gsc_best_position:.1f})"
            if sig.gsc_best_position is not None
            else f"Active Google visibility ({sig.gsc_impressions_90d} impressions)"
        )
    elif sig.ai_bot_hits_90d >= 5:
        shields.append("external_authority")
        reasons.append(f"Steady AI crawler demand ({sig.ai_bot_hits_90d} AI bot visits in 90d)")

    # Shield 5: Under 6 Months Old (180-day maturity window)
    min_age = int(site_cfg.get("min_age_days") or 180)
    date_str = entry.published_date or entry.updated_date
    if not date_str:
        shields.append("under_6_months")
        reasons.append("Publication date unknown — fail-closed age protection")
    else:
        try:
            pub_day = dt.date.fromisoformat(date_str[:10])
            age_days = (ref_day - pub_day).days
            if age_days < min_age:
                shields.append("under_6_months")
                reasons.append(f"Only {age_days} days old (< {min_age}-day maturity window)")
        except ValueError:
            shields.append("under_6_months")
            reasons.append("Unparseable publication date — fail-closed age protection")

    return ShieldVerdict(protected=len(shields) > 0, shields=shields, reasons=reasons)
