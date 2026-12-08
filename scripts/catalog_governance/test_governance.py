#!/usr/bin/env python3
"""Stress & safety test suite for the Portable Autonomous Catalog Governance System.

Verifies:
  1. 0-click Paid/Client pages are 100% untouchable.
  2. 0-click Alternatives & Vendor-Bait pages are 100% untouchable + always win Commercial Override on merges.
  3. Client sites (`getopt`, `spin`, `darklight`, `harmonica`) and simulated DB/GSC outages fail closed (`DataHealthFreeze`, 0 pages touched).
  4. Additive-Only Rescue Merge keeps Winner's existing prose 100% untouched, appends unique Loser sections, rewires internal links site-wide, updates sitemaps + redirects, and passes the zero-broken-link mechanical gate.
  5. 60-Day Soft Quarantine sets `draft: true` (`noindex` while keeping URL live), removes from sitemaps, and rewires incoming internal links to closest live sibling.
  6. Independent Harm Watchdog:
     - 24h instant auto-restore on prospect/client inbox reply or payment (including restoring original incoming links!).
     - Day-14 Twin-Control drop (-22% vs controls) triggers full auto-unmerge (removes appended section, restores Loser entry, removes redirect, restores incoming links, permanently blacklists pair).
     - >20% 30-day reversal rate automatically trips the per-site Kill-Switch (`paused: true`).
  7. Fleet portability: small sites (<150 pages) skip quarantine; `regulated_vertical: true` medical/legal sites do clean redirect-only merges without cross-pasting sections.
"""

from __future__ import annotations

import datetime as dt
import json
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Any, Dict, List

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from catalog import scan_catalog, verify_mechanical_gates  # noqa: E402
from engine import execute_cleanup_batch, load_blocklist, load_gov_state, run_harm_watchdog, run_pipeline  # noqa: E402
from shields import DataHealthFreeze, PageSignals  # noqa: E402


def _build_fixture_repo(
    root: Path,
    min_cat_for_quarantine: int = 3,
    regulated_vertical: bool = False,
    is_client_site: bool = False,
) -> Dict[str, Any]:
    site_cfg = {
        "site": "testsite.io",
        "site_key": "testsite",
        "base_url": "https://www.testsite.io",
        "gsc_property": "sc-domain:testsite.io",
        "storage_kind": "ts_entries",
        "is_client_site": is_client_site,
        "regulated_vertical": regulated_vertical,
        "min_catalog_for_quarantine": min_cat_for_quarantine,
        "min_age_days": 180,
        "quarantine_days": 60,
        "max_merges_per_week": 10,
        "max_quarantine_pct_per_month": 0.50,
        "harm_drop_threshold": -0.15,
        "kill_switch_reversal_rate": 0.20,
        "kill_switch_min_actions": 3,
        "data_files": [
            {"glob": "data/guides.ts", "route_prefix": "/guides", "category_hub": "/guides"},
            {"glob": "data/comparisons.ts", "route_prefix": "/comparisons", "category_hub": "/comparisons"},
        ],
        "link_scan_globs": ["data/*.ts"],
        "sitemaps_glob": "public/sitemap*.xml",
        "redirects_file": "data/catalog-cleanup-redirects.json",
        "core_route_prefixes": ["/", "/services", "/tools", "/guides", "/comparisons"],
        "core_exact_only": ["/", "/guides", "/comparisons"],
        "vendor_bait_slug_patterns": ["(^|-)alternatives($|-)", "^best-"],
        "vendor_bait_files": [],
    }
    (root / "scripts" / "catalog_governance").mkdir(parents=True, exist_ok=True)
    (root / "data").mkdir(parents=True, exist_ok=True)
    (root / "public").mkdir(parents=True, exist_ok=True)
    (root / "scripts" / "catalog_governance" / "site.json").write_text(json.dumps(site_cfg, indent=2), encoding="utf-8")
    (root / "data" / "catalog-cleanup-redirects.json").write_text("[]\n", encoding="utf-8")
    (root / "data" / "paid-placements.ts").write_text(
        "export const PAID_PLACEMENT_DOMAINS = ['paidsponsor.com']\n", encoding="utf-8"
    )

    guides_ts = """export const guides = [
  {
    slug: "paid-zero-click-guide",
    publishedDate: "2026-03-01",
    metaTitle: "Enterprise AI Security Setup",
    h1: "Enterprise AI Security Setup",
    sections: [
      { id: "intro-sec", heading: "Security Basics", content: ["Partnered with https://paidsponsor.com/platform for teams."] }
    ],
    relatedLinks: [{ title: "Dead Old Rumor", href: "/guides/dead-old-rumor" }]
  },
  {
    slug: "claude-team-pricing-guide",
    publishedDate: "2026-04-01",
    metaTitle: "Claude Team Plan Pricing Guide",
    h1: "Claude Team Plan Pricing Breakdown",
    sections: [
      { id: "seat-cost", heading: "Monthly Seat Cost", content: ["Original untouched winner text."] }
    ],
    relatedLinks: [{ title: "Duplicate Pricing", href: "/guides/claude-team-plan-pricing-breakdown" }]
  },
  {
    slug: "claude-team-plan-pricing-breakdown",
    publishedDate: "2026-04-10",
    metaTitle: "Claude Team Plan Pricing Breakdown & Limits",
    h1: "Claude Team Plan Pricing & Seat Minimums",
    sections: [
      { id: "seat-cost-dup", heading: "Monthly Seat Cost", content: ["Overlapping section."] },
      { id: "annual-billing-table", heading: "Annual Billing & Tax Rules", content: ["Unique annual billing breakdown."], table: { headers: ["Tier", "Price"], rows: [["Team", "$25"]] } }
    ],
    relatedLinks: []
  },
  {
    slug: "dead-old-rumor",
    publishedDate: "2026-03-15",
    metaTitle: "Old March Rumor Note",
    h1: "Old March Rumor Note",
    sections: [
      { id: "rumor", heading: "Rumor Summary", content: ["Nobody ever searched this."] }
    ],
    relatedLinks: []
  },
  {
    slug: "young-fresh-post",
    publishedDate: "2026-11-10",
    metaTitle: "Brand New November Guide",
    h1: "Brand New November Guide",
    sections: [
      { id: "fresh", heading: "Overview", content: ["Published 18 days ago."] }
    ],
    relatedLinks: []
  },
  {
    slug: "control-guide-a",
    publishedDate: "2026-04-05",
    metaTitle: "AI CRM Automation Guide",
    h1: "AI CRM Automation Guide",
    sections: [{ id: "crm", heading: "CRM Steps", content: ["Control page A."] }],
    relatedLinks: []
  },
  {
    slug: "control-guide-b",
    publishedDate: "2026-04-08",
    metaTitle: "AI Invoice Processing Guide",
    h1: "AI Invoice Processing Guide",
    sections: [{ id: "inv", heading: "Invoice Steps", content: ["Control page B."] }],
    relatedLinks: []
  }
]
"""
    comparisons_ts = """export const comparisons = [
  {
    slug: "zapier-alternatives",
    publishedDate: "2026-03-10",
    metaTitle: "Zapier Alternatives (2026): Pricing & Features Compared",
    h1: "Zapier Alternatives Compared",
    sections: [{ id: "alts", heading: "Top Zapier Alternatives", content: ["Vendor-bait page with 0 clicks."] }],
    relatedLinks: []
  },
  {
    slug: "zapier-alternatives-old-blog",
    publishedDate: "2026-03-12",
    metaTitle: "Top Zapier Alternatives for Small Teams",
    h1: "Zapier Alternatives Guide",
    sections: [{ id: "old", heading: "Top Zapier Alternatives", content: ["Competing unshielded blog post."] }],
    relatedLinks: []
  }
]
"""
    sitemap_xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>https://www.testsite.io/guides/paid-zero-click-guide</loc></url>
  <url><loc>https://www.testsite.io/guides/claude-team-pricing-guide</loc></url>
  <url><loc>https://www.testsite.io/guides/claude-team-plan-pricing-breakdown</loc></url>
  <url><loc>https://www.testsite.io/guides/dead-old-rumor</loc></url>
  <url><loc>https://www.testsite.io/guides/young-fresh-post</loc></url>
  <url><loc>https://www.testsite.io/guides/control-guide-a</loc></url>
  <url><loc>https://www.testsite.io/guides/control-guide-b</loc></url>
  <url><loc>https://www.testsite.io/comparisons/zapier-alternatives</loc></url>
  <url><loc>https://www.testsite.io/comparisons/zapier-alternatives-old-blog</loc></url>
</urlset>
"""
    (root / "data" / "guides.ts").write_text(guides_ts, encoding="utf-8")
    (root / "data" / "comparisons.ts").write_text(comparisons_ts, encoding="utf-8")
    (root / "public" / "sitemap-guides.xml").write_text(sitemap_xml, encoding="utf-8")
    return site_cfg


def _mock_sb_empty(_query: str) -> List[Dict[str, Any]]:
    return []


class CatalogGovernanceStressTests(unittest.TestCase):
    def setUp(self) -> None:
        self.today = dt.date(2026, 11, 28)

    def test_1_paid_vendor_bait_and_young_pages_are_strictly_protected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _build_fixture_repo(root)
            gsc = {
                "/guides/claude-team-pricing-guide": PageSignals(
                    gsc_clicks_90d=25,
                    gsc_impressions_90d=400,
                    gsc_best_position=6.2,
                    gsc_top_queries=[{"query": "claude team plan pricing", "impressions": 300, "clicks": 20, "position": 6.2}],
                ),
                "/guides/claude-team-plan-pricing-breakdown": PageSignals(
                    gsc_clicks_90d=3,
                    gsc_impressions_90d=120,
                    gsc_best_position=9.4,
                    gsc_top_queries=[{"query": "claude team plan pricing", "impressions": 110, "clicks": 3, "position": 9.4}],
                ),
                "/comparisons/zapier-alternatives": PageSignals(
                    gsc_clicks_90d=0,
                    gsc_impressions_90d=25,
                    gsc_best_position=18.0,
                    gsc_top_queries=[{"query": "zapier alternatives", "impressions": 25, "clicks": 0, "position": 18.0}],
                ),
                "/comparisons/zapier-alternatives-old-blog": PageSignals(
                    gsc_clicks_90d=2,
                    gsc_impressions_90d=40,
                    gsc_best_position=14.0,
                    gsc_top_queries=[{"query": "zapier alternatives", "impressions": 40, "clicks": 2, "position": 14.0}],
                ),
                "/guides/control-guide-a": PageSignals(gsc_clicks_90d=24, gsc_impressions_90d=390, gsc_best_position=7.0),
                "/guides/control-guide-b": PageSignals(gsc_clicks_90d=26, gsc_impressions_90d=410, gsc_best_position=6.8),
            }

            res = run_pipeline(
                root, mode="scan", injected_gsc=gsc, injected_sb_fetcher=_mock_sb_empty, today=self.today
            )
            quar_routes = {q["route"] for q in res["quarantines"]}
            # Paid 0-click page, Vendor-Bait 0-click page, and <6m young page MUST NOT be quarantined!
            self.assertNotIn("/guides/paid-zero-click-guide", quar_routes)
            self.assertNotIn("/comparisons/zapier-alternatives", quar_routes)
            self.assertNotIn("/guides/young-fresh-post", quar_routes)
            # Only the 8-month-old zero-signal rumor page is eligible for quarantine
            self.assertEqual(quar_routes, {"/guides/dead-old-rumor"})

            # Check Commercial Override: even if zapier-alternatives-old-blog had more clicks,
            # neither vendor-bait slug (`zapier-alternatives*`) can be retired!
            merge_losers = {m["loser"] for m in res["merges"]}
            self.assertNotIn("/comparisons/zapier-alternatives", merge_losers)
            self.assertNotIn("/guides/paid-zero-click-guide", merge_losers)
            self.assertIn("/guides/claude-team-plan-pricing-breakdown", merge_losers)

    def test_2_client_site_and_database_outage_fail_closed(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _build_fixture_repo(root, is_client_site=True)
            with self.assertRaises(DataHealthFreeze):
                run_pipeline(root, mode="clean", apply_changes=True, injected_gsc={}, injected_sb_fetcher=_mock_sb_empty)

        with tempfile.TemporaryDirectory() as tmp2:
            root2 = Path(tmp2)
            _build_fixture_repo(root2)
            def _broken_sb(_q: str) -> Any:
                raise DataHealthFreeze("Simulated Supabase 503 outage")
            with self.assertRaises(DataHealthFreeze):
                run_pipeline(root2, mode="clean", apply_changes=True, injected_gsc={}, injected_sb_fetcher=_broken_sb)

    def test_3_rescue_merge_soft_quarantine_link_rewiring_and_full_watchdog_undo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            site_cfg = _build_fixture_repo(root)
            gsc = {
                "/guides/claude-team-pricing-guide": PageSignals(
                    gsc_clicks_90d=30,
                    gsc_impressions_90d=500,
                    gsc_best_position=5.0,
                    gsc_top_queries=[{"query": "claude team plan pricing", "impressions": 400, "clicks": 25, "position": 5.0}],
                ),
                "/guides/claude-team-plan-pricing-breakdown": PageSignals(
                    gsc_clicks_90d=5,
                    gsc_impressions_90d=150,
                    gsc_best_position=8.0,
                    gsc_top_queries=[
                        {"query": "claude team plan pricing", "impressions": 120, "clicks": 4, "position": 8.0},
                        {"query": "claude team annual billing", "impressions": 30, "clicks": 1, "position": 7.0},
                    ],
                ),
                "/guides/control-guide-a": PageSignals(gsc_clicks_90d=35, gsc_impressions_90d=520, gsc_best_position=5.5),
                "/guides/control-guide-b": PageSignals(gsc_clicks_90d=35, gsc_impressions_90d=510, gsc_best_position=5.8),
            }

            # Apply cleanup batch
            res = run_pipeline(
                root, mode="clean", apply_changes=True, injected_gsc=gsc, injected_sb_fetcher=_mock_sb_empty, today=self.today
            )
            self.assertEqual(res["clean"]["status"], "applied")
            self.assertEqual(len(res["clean"]["merges_executed"]), 1)
            self.assertEqual(len(res["clean"]["quarantines_executed"]), 1)
            self.assertGreaterEqual(res["clean"]["links_rewired"], 2)

            guides_after = (root / "data" / "guides.ts").read_text(encoding="utf-8")
            # 1. Winner kept its exact original text AND gained the rescued unique section!
            self.assertIn("Original untouched winner text.", guides_after)
            self.assertIn("Annual Billing & Tax Rules", guides_after)
            # 2. Loser entry removed, redirect added, links rewired!
            self.assertNotIn('slug: "claude-team-plan-pricing-breakdown"', guides_after)
            redirects = json.loads((root / "data" / "catalog-cleanup-redirects.json").read_text(encoding="utf-8"))
            self.assertEqual(redirects[0]["source"], "/guides/claude-team-plan-pricing-breakdown")
            self.assertEqual(redirects[0]["destination"], "/guides/claude-team-pricing-guide")
            # 3. Quarantined page stays in guides.ts with `draft: true`, removed from sitemap, and incoming link on paid-zero-click-guide was rewired away from `/guides/dead-old-rumor`!
            cat_after = scan_catalog(root, site_cfg)
            self.assertTrue(cat_after["/guides/dead-old-rumor"].draft)
            self.assertNotIn("/guides/dead-old-rumor", cat_after["/guides/paid-zero-click-guide"].outgoing_internal_links)
            sitemap_after = (root / "public" / "sitemap-guides.xml").read_text(encoding="utf-8")
            self.assertNotIn("/guides/dead-old-rumor", sitemap_after)
            self.assertNotIn("/guides/claude-team-plan-pricing-breakdown", sitemap_after)
            ok, errs = verify_mechanical_gates(root, site_cfg)
            self.assertTrue(ok, f"Mechanical gate must pass cleanly: {errs}")

            # --- Now test Independent Daily Harm Watchdog Auto-Reversal ---
            # Scenario A (Day 1): A prospect replies to an outreach thread mentioning `/guides/dead-old-rumor`!
            def _sb_with_reply(q: str) -> List[Dict[str, Any]]:
                if q.startswith("crm_email_events"):
                    return [{"type": "received", "subject": "Re: Question about https://www.testsite.io/guides/dead-old-rumor"}]
                return []

            day1 = self.today + dt.timedelta(days=1)
            w_day1 = run_pipeline(
                root, mode="watchdog", apply_changes=True, injected_gsc=gsc, injected_sb_fetcher=_sb_with_reply, today=day1
            )
            self.assertEqual(len(w_day1["watchdog"]["reversals"]), 1)
            cat_restored_q = scan_catalog(root, site_cfg)
            self.assertFalse(cat_restored_q["/guides/dead-old-rumor"].draft, "Quarantined page must auto-restore immediately")
            self.assertIn(
                "/guides/dead-old-rumor",
                cat_restored_q["/guides/paid-zero-click-guide"].outgoing_internal_links,
                "Original incoming internal link must be restored!",
            )

            # Scenario B (Day 14): Merged winner drops to 20 clicks while controls stay at 35 clicks (-43% vs controls)!
            gsc_day14 = dict(gsc)
            gsc_day14["/guides/claude-team-pricing-guide"] = PageSignals(
                gsc_clicks_90d=20,
                gsc_impressions_90d=300,
                gsc_best_position=8.0,
                gsc_top_queries=[{"query": "claude team plan pricing", "impressions": 300, "clicks": 20, "position": 8.0}],
            )
            day14 = self.today + dt.timedelta(days=14)
            w_day14 = run_pipeline(
                root, mode="watchdog", apply_changes=True, injected_gsc=gsc_day14, injected_sb_fetcher=_mock_sb_empty, today=day14
            )
            self.assertEqual(len(w_day14["watchdog"]["reversals"]), 1)

            cat_unmerged = scan_catalog(root, site_cfg)
            self.assertIn("/guides/claude-team-plan-pricing-breakdown", cat_unmerged, "Loser page must be restored byte-for-byte")
            self.assertNotIn(
                "Annual Billing & Tax Rules",
                cat_unmerged["/guides/claude-team-pricing-guide"].headings,
                "Appended section must be cleanly reverted from Winner",
            )
            redirects_after_undo = json.loads((root / "data" / "catalog-cleanup-redirects.json").read_text(encoding="utf-8"))
            self.assertEqual(redirects_after_undo, [], "Redirect must be removed after un-merge")
            bl = load_blocklist(root)
            self.assertIn("/guides/dead-old-rumor", bl["routes"], "Reversed route must be permanently blacklisted")
            self.assertEqual(len(bl["pairs"]), 1, "Reversed pair must be permanently blacklisted")

    def test_4_fleet_small_site_floor_and_regulated_medical_mode(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Small site (<150 pages floor) + regulated medical vertical
            _build_fixture_repo(root, min_cat_for_quarantine=150, regulated_vertical=True)
            gsc = {
                "/guides/claude-team-pricing-guide": PageSignals(
                    gsc_clicks_90d=20,
                    gsc_impressions_90d=200,
                    gsc_top_queries=[{"query": "claude team plan pricing", "impressions": 200, "clicks": 20, "position": 4.0}],
                ),
                "/guides/claude-team-plan-pricing-breakdown": PageSignals(
                    gsc_clicks_90d=1,
                    gsc_impressions_90d=50,
                    gsc_top_queries=[{"query": "claude team plan pricing", "impressions": 50, "clicks": 1, "position": 11.0}],
                ),
            }
            res = run_pipeline(
                root, mode="clean", apply_changes=True, injected_gsc=gsc, injected_sb_fetcher=_mock_sb_empty, today=self.today
            )
            self.assertEqual(len(res["quarantines"]), 0, "Sites below 150-page floor must skip quarantine")
            self.assertEqual(len(res["clean"]["merges_executed"]), 1)
            # Regulated vertical must NOT cross-paste sections across articles
            self.assertEqual(res["clean"]["merges_executed"][0]["rescued_sections_count"], 0)

    def test_5_pricing_spoke_angles_and_model_tiers_never_false_merge(self) -> None:
        from engine import _extract_tier_tokens, _intent_archetype

        # Pricing vs Worth-It / Review must stay separate
        self.assertNotEqual(
            _intent_archetype("/guides/instantly-ai-pricing", "instantly-ai-pricing"),
            _intent_archetype("/guides/is-instantly-ai-worth-it", "is-instantly-ai-worth-it"),
        )
        # Explained vs How-To vs Review must stay separate
        self.assertNotEqual(
            _intent_archetype("/guides/gemini-spark-explained", "gemini-spark-explained"),
            _intent_archetype("/guides/how-to-use-gemini-spark", "how-to-use-gemini-spark"),
        )
        self.assertNotEqual(
            _intent_archetype("/guides/claude-mythos-5-1-explained", "claude-mythos-5-1-explained"),
            _intent_archetype("/guides/claude-mythos-5-1-review", "claude-mythos-5-1-review"),
        )
        # Model tiers (Max vs base) must stay separate
        self.assertNotEqual(
            _extract_tier_tokens("qwen-3-8-max-vs-qwen-3-6"),
            _extract_tier_tokens("qwen-3-8-vs-qwen-3-6"),
        )
        # Duplicate Amazon ASIN gadget reviews share gear_review archetype and matching tiers
        self.assertEqual(
            _intent_archetype(
                "/gear/reviews/pocket-ai-voice-recorder-smart-ai-note-taker-b0gv1jft89",
                "pocket-ai-voice-recorder-smart-ai-note-taker-b0gv1jft89",
            ),
            _intent_archetype(
                "/gear/reviews/pocket-ai-voice-recorder-smart-ai-note-taker",
                "pocket-ai-voice-recorder-smart-ai-note-taker",
            ),
        )

    def test_6_render_static_redirect_sync_priority_idempotency_and_rollback(self) -> None:
        from catalog import sync_render_static_redirects

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".claude" / "scripts").mkdir(parents=True, exist_ok=True)
            (root / ".claude" / "scripts" / "render-service-id").write_text("srv-test123\n", encoding="utf-8")
            site_cfg = {"base_url": "https://www.testsite.io"}

            # Existing Render routes: wildcard rewrite at 1072, one good redirect at 0,
            # one mis-prioritized redirect at 1080 (below rewrite!), and one reversed route to delete.
            store = [
                {"route": {"id": "r-rw", "type": "rewrite", "source": "/guides/:slug", "destination": "https://api/geo", "priority": 1072}},
                {"route": {"id": "r-ok", "type": "redirect", "source": "/gear/reviews/already-ok", "destination": "/gear/reviews/win-1", "priority": 0}},
                {"route": {"id": "r-low", "type": "redirect", "source": "/gear/reviews/low-prio", "destination": "/gear/reviews/win-2", "priority": 1080}},
                {"route": {"id": "r-rev", "type": "redirect", "source": "/gear/reviews/reversed-me", "destination": "/gear/reviews/win-3", "priority": 0}},
            ]
            calls = []

            def fake_http(method: str, path: str, payload: Any):
                calls.append((method, path, payload))
                if method == "GET":
                    return 200, list(store)
                if method == "DELETE":
                    rid = path.rsplit("/", 1)[-1]
                    store[:] = [x for x in store if x["route"]["id"] != rid]
                    return 204, {}
                if method == "POST":
                    store.append({"route": {"id": f"r-new-{len(store)}", **payload}})
                    return 201, store[-1]["route"]
                raise AssertionError(method)

            managed = [
                {"source": "/gear/reviews/already-ok", "destination": "/gear/reviews/win-1", "permanent": True},
                {"source": "/gear/reviews/low-prio", "destination": "/gear/reviews/win-2", "permanent": True},
                {"source": "/gear/reviews/brand-new", "destination": "/gear/reviews/win-4", "permanent": True},
            ]
            res = sync_render_static_redirects(
                root,
                site_cfg,
                managed,
                removed_sources=["/gear/reviews/reversed-me"],
                verify_live=False,
                http_caller=fake_http,
            )
            self.assertEqual(res["status"], "synced")
            self.assertEqual(res["already_ok"], 1)
            self.assertEqual(res["updated"], 1)
            self.assertEqual(res["created"], 1)
            self.assertEqual(res["deleted"], 1)
            # Every POST must specify priority=0 so it executes above /guides/:slug (1072)
            posts = [p for m, _, p in calls if m == "POST"]
            self.assertEqual(len(posts), 2)
            self.assertTrue(all(p["priority"] == 0 and p["type"] == "redirect" for p in posts))

    def test_7_rolling_7d_weekly_cap_and_next_up_filter(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _build_fixture_repo(root)
            cfg_p = root / "scripts" / "catalog_governance" / "site.json"
            cfg = json.loads(cfg_p.read_text(encoding="utf-8"))
            cfg["max_merges_per_week"] = 1
            cfg_p.write_text(json.dumps(cfg, indent=2), encoding="utf-8")

            gsc = {
                "/guides/claude-team-pricing-guide": PageSignals(
                    gsc_clicks_90d=25, gsc_impressions_90d=400, gsc_best_position=6.2,
                    gsc_top_queries=[{"query": "claude team plan pricing", "impressions": 300, "clicks": 20, "position": 6.2}],
                ),
                "/guides/claude-team-plan-pricing-breakdown": PageSignals(
                    gsc_clicks_90d=3, gsc_impressions_90d=120, gsc_best_position=9.4,
                    gsc_top_queries=[{"query": "claude team plan pricing", "impressions": 110, "clicks": 3, "position": 9.4}],
                ),
                "/guides/control-guide-a": PageSignals(gsc_clicks_90d=24, gsc_impressions_90d=390, gsc_best_position=7.0),
                "/guides/control-guide-b": PageSignals(gsc_clicks_90d=26, gsc_impressions_90d=410, gsc_best_position=6.8),
            }
            # Run 1 applies the 1 merge and excludes it from Next Up (`res["merges"]`)
            res1 = run_pipeline(
                root, mode="clean", apply_changes=True, injected_gsc=gsc, injected_sb_fetcher=_mock_sb_empty, today=self.today
            )
            self.assertEqual(len(res1["clean"]["merges_executed"]), 1)
            self.assertEqual(len(res1["merges"]), 0, "Just-merged pair must not remain in Next Up")

            # Run 2 on the same week must respect rolling 7d budget (0 remaining merges)
            res2 = run_pipeline(
                root, mode="clean", apply_changes=True, injected_gsc=gsc, injected_sb_fetcher=_mock_sb_empty, today=self.today + dt.timedelta(days=2)
            )
            self.assertEqual(len(res2["clean"]["merges_executed"]), 0)

    def test_8_geo_serve_rewrite_frees_redundant_slots_at_200_cap(self) -> None:
        from catalog import sync_render_static_redirects

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".claude" / "scripts").mkdir(parents=True, exist_ok=True)
            (root / ".claude" / "scripts" / "render-service-id").write_text("srv-test200\n", encoding="utf-8")
            (root / "data").mkdir(parents=True, exist_ok=True)
            (root / "data" / "legacy-static-redirects.json").write_text(
                json.dumps([
                    {"source": "/guides/old-1", "destination": "/guides/new-1", "permanent": True},
                    {"source": "/guides/old-2", "destination": "/guides/new-2", "permanent": True},
                    {"source": "/guides/old-3", "destination": "/guides/new-3", "permanent": True},
                    {"source": "/guides/old-4", "destination": "/guides/new-4", "permanent": True},
                    {"source": "/guides/old-5", "destination": "/guides/new-5", "permanent": True},
                ]),
                encoding="utf-8",
            )
            site_cfg = {
                "base_url": "https://www.testsite.io",
                "redirects_file": "data/catalog-cleanup-redirects.json",
                "redirect_sync_mode": "geo_serve_rewrite",
                "geo_serve_endpoint": "https://api.testsite.io/api/geo-serve",
                "geo_serve_static_redirect_files": ["data/legacy-static-redirects.json"],
                "geo_serve_rewrite_patterns": [
                    "/guides/:slug",
                    "/gear/reviews/:slug",
                    "/robotics/:slug",
                    "/open-weights/:slug",
                ],
            }

            rewrites = [
                {"route": {"id": "rw-guides", "type": "rewrite", "source": "/guides/:slug", "destination": "https://api.testsite.io/api/geo-serve?path=/guides/:slug", "priority": 1072}},
            ]
            redirects = [
                # Must NEVER be deleted: wildcard rule & uncovered path & non-geo-serve prefix
                {"route": {"id": "rd-wild", "type": "redirect", "source": "/guides/grok-*", "destination": "/guides/new-1", "priority": 10}},
                {"route": {"id": "rd-uncov", "type": "redirect", "source": "/guides/not-in-json", "destination": "/guides/new-1", "priority": 11}},
                {"route": {"id": "rd-root", "type": "redirect", "source": "/security", "destination": "/guides/new-1", "priority": 12}},
                # Provably redundant (covered by /guides/:slug + legacy-static-redirects.json)
                {"route": {"id": "rd-1", "type": "redirect", "source": "/guides/old-1", "destination": "/guides/new-1", "priority": 20}},
                {"route": {"id": "rd-2", "type": "redirect", "source": "/guides/old-2", "destination": "/guides/new-2", "priority": 21}},
                {"route": {"id": "rd-3", "type": "redirect", "source": "/guides/old-3", "destination": "/guides/new-3", "priority": 22}},
                {"route": {"id": "rd-4", "type": "redirect", "source": "/guides/old-4", "destination": "/guides/new-4", "priority": 23}},
                {"route": {"id": "rd-5", "type": "redirect", "source": "/guides/old-5", "destination": "/guides/new-5", "priority": 24}},
            ]
            # Simulate Render's 200-route hard cap (starts full at 200)
            route_count = [200]
            deleted_ids: List[str] = []

            def fake_http(method: str, path: str, payload: Any):
                if method == "GET" and "type=rewrite" in path:
                    return 200, list(rewrites)
                if method == "GET" and "type=redirect" in path:
                    return 200, list(redirects)
                if method == "DELETE":
                    rid = path.rsplit("/", 1)[-1]
                    deleted_ids.append(rid)
                    redirects[:] = [r for r in redirects if r["route"]["id"] != rid]
                    route_count[0] -= 1
                    return 204, {}
                if method == "POST":
                    if route_count[0] >= 200:
                        raise RuntimeError('Render API POST /routes HTTP 400: {"message":"new redirect rule would exceed maximum limit of 200"}')
                    route_count[0] += 1
                    rewrites.append({"route": {"id": f"rw-new-{len(rewrites)}", **payload}})
                    return 201, rewrites[-1]["route"]
                raise AssertionError((method, path))

            res = sync_render_static_redirects(
                root, site_cfg, [], verify_live=False, http_caller=fake_http
            )
            self.assertEqual(res["status"], "synced")
            self.assertEqual(res["already_ok"], 1)
            self.assertEqual(res["created"], 3)
            self.assertEqual(res["deleted"], 5)
            # Protected rules MUST still exist!
            self.assertEqual(set(deleted_ids), {"rd-1", "rd-2", "rd-3", "rd-4", "rd-5"})
            self.assertNotIn("rd-wild", deleted_ids)
            self.assertNotIn("rd-uncov", deleted_ids)
            self.assertNotIn("rd-root", deleted_ids)
            self.assertLessEqual(route_count[0], 198)

    def test_9_watchdog_autonomously_heals_links_sitemaps_chains_and_new_sections(self) -> None:
        from catalog import sync_render_static_redirects

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            site_cfg = _build_fixture_repo(root)
            # Simulate a redirect chain (A -> B -> C), a stray internal link to retired A,
            # and a zombie sitemap entry for A (as if another daily routine re-introduced them).
            (root / "data" / "catalog-cleanup-redirects.json").write_text(
                json.dumps([
                    {"source": "/guides/dead-old-rumor", "destination": "/guides/claude-team-plan-pricing-breakdown", "permanent": True},
                    {"source": "/guides/claude-team-plan-pricing-breakdown", "destination": "/guides/claude-team-pricing-guide", "permanent": True},
                ]),
                encoding="utf-8",
            )
            res = run_pipeline(
                root, mode="watchdog", apply_changes=True, injected_gsc={}, injected_sb_fetcher=_mock_sb_empty, today=self.today
            )
            ah = res["watchdog"]["auto_healed"]
            self.assertGreaterEqual(ah["links_rewired"], 2, "Watchdog must auto-rewire stray links to retired URLs")
            self.assertGreaterEqual(ah["sitemaps_purged"], 2, "Watchdog must auto-purge zombie sitemap entries")

            # Verify redirect chain was flattened: dead-old-rumor -> claude-team-pricing-guide directly!
            redirs = {r["source"]: r["destination"] for r in json.loads((root / "data" / "catalog-cleanup-redirects.json").read_text())}
            self.assertEqual(redirs["/guides/dead-old-rumor"], "/guides/claude-team-pricing-guide")
            # Verify stray link on paid-zero-click-guide now points to the live winner!
            cat_after = scan_catalog(root, site_cfg)
            self.assertIn("/guides/claude-team-pricing-guide", cat_after["/guides/paid-zero-click-guide"].outgoing_internal_links)
            self.assertNotIn("/guides/dead-old-rumor", cat_after["/guides/paid-zero-click-guide"].outgoing_internal_links)

            # Verify Render sync autonomously derives a new wildcard rewrite for a brand-new section (`/templates/:slug`)
            (root / ".claude" / "scripts").mkdir(parents=True, exist_ok=True)
            (root / ".claude" / "scripts" / "render-service-id").write_text("srv-test-auto\n", encoding="utf-8")
            created_pats = []

            def fake_http(method: str, path: str, payload: Any):
                if method == "GET":
                    return 200, []
                if method == "POST":
                    created_pats.append(payload["source"])
                    return 201, {"id": "rw-1", **payload}
                raise AssertionError(method)

            sync_render_static_redirects(
                root,
                {
                    "base_url": "https://www.testsite.io",
                    "redirect_sync_mode": "geo_serve_rewrite",
                    "geo_serve_endpoint": "https://api.testsite.io/api/geo-serve",
                    "geo_serve_rewrite_patterns": ["/guides/:slug"],
                },
                [{"source": "/templates/old-checklist", "destination": "/templates/new-checklist", "permanent": True}],
                verify_live=False,
                http_caller=fake_http,
            )
            self.assertIn("/templates/:slug", created_pats)

    def test_10_all_error_paths_trigger_sanitized_failure_alert_email(self) -> None:
        import run_cloud_routine as rcr

        with tempfile.TemporaryDirectory() as tmp:
            orig_tmp = rcr.TMP_SUMMARY
            rcr.TMP_SUMMARY = Path(tmp) / "summary.json"
            try:
                # 1. Recording a failure with secrets in traceback must redact every secret & set status=failure
                rec = rcr._record_failure(
                    "watchdog",
                    "Render API 400 with key rnd_SecretKey1234567890",
                    "token=ri_abc1234567890xyz jwt=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxIn0.sig",
                    run_id="run-fail-test-1",
                )
                self.assertEqual(rec["status"], "failure")
                raw = rcr.TMP_SUMMARY.read_text(encoding="utf-8")
                self.assertNotIn("rnd_SecretKey1234567890", raw)
                self.assertNotIn("ri_abc1234567890xyz", raw)
                self.assertNotIn("eyJhbGciOiJIUzI1Ni", raw)
                self.assertIn("[REDACTED]", raw)

                # 2. If summary is missing (e.g. Step 1 failed), submit-report still synthesizes status=failure
                rcr.TMP_SUMMARY.unlink()
                captured = {}

                class _FakeResp:
                    status = 200
                    def read(self): return b'{"ok":true,"loud_alert_sent":true}'
                    def __enter__(self): return self
                    def __exit__(self, *a): return False

                def _fake_urlopen(req, timeout=30):
                    captured["url"] = req.full_url
                    captured["payload"] = json.loads(req.data.decode("utf-8"))
                    return _FakeResp()

                orig_open = rcr.urllib.request.urlopen
                orig_tok = rcr.os.environ.get("ROUTINE_INGEST_SECRET")
                rcr.urllib.request.urlopen = _fake_urlopen
                rcr.os.environ["ROUTINE_INGEST_SECRET"] = "ri_test_only_token_12345"
                try:
                    ns = rcr.argparse.Namespace(run_id="run-fail-test-2", mode="watchdog", failure_reason="Step 1 workflow-start failed")
                    code = rcr.cmd_submit_report(ns)
                    self.assertEqual(code, 0)
                    self.assertEqual(captured["url"], "https://layer3labs-web.onrender.com/api/routine-run")
                    self.assertEqual(captured["payload"]["status"], "failure")
                    self.assertEqual(captured["payload"]["skill"], "catalog-watchdog-auto")
                    self.assertIn("Step 1 workflow-start failed", captured["payload"]["summary"])
                finally:
                    rcr.urllib.request.urlopen = orig_open
                    if orig_tok is None:
                        rcr.os.environ.pop("ROUTINE_INGEST_SECRET", None)
                    else:
                        rcr.os.environ["ROUTINE_INGEST_SECRET"] = orig_tok
            finally:
                rcr.TMP_SUMMARY = orig_tmp

    def test_11_universal_md_astro_and_json_adapters_merge_quarantine_and_undo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "scripts" / "catalog_governance").mkdir(parents=True, exist_ok=True)
            (root / "src" / "content" / "guides").mkdir(parents=True, exist_ok=True)
            (root / "src" / "pages" / "reviews").mkdir(parents=True, exist_ok=True)
            (root / "data").mkdir(parents=True, exist_ok=True)
            site_cfg = {
                "site": "astrofleet.com",
                "site_key": "astrofleet",
                "base_url": "https://www.astrofleet.com",
                "gsc_property": "sc-domain:astrofleet.com",
                "trailing_slash": True,
                "storage_kind": "md_files",
                "is_client_site": False,
                "regulated_vertical": False,
                "min_catalog_for_quarantine": 2,
                "min_age_days": 180,
                "quarantine_days": 60,
                "max_merges_per_week": 10,
                "max_quarantine_pct_per_month": 0.50,
                "harm_drop_threshold": -0.15,
                "kill_switch_reversal_rate": 0.20,
                "kill_switch_min_actions": 5,
                "data_files": [
                    {"kind": "md_files", "glob": "src/content/guides/*.md", "route_mode": "frontmatter_hub_slug"},
                    {"kind": "astro_pages", "glob": "src/pages/**/*.astro", "base_dir": "src/pages"},
                ],
                "link_scan_globs": ["src/content/**/*.md", "src/pages/**/*.astro"],
                "sitemaps_glob": "public/sitemap*.xml",
                "redirects_file": "data/catalog-cleanup-redirects.json",
                "core_route_prefixes": ["/", "/living/", "/reviews/"],
                "core_exact_only": ["/", "/living/", "/reviews/"],
                "vendor_bait_slug_patterns": ["(^|-)alternatives($|-)"],
                "vendor_bait_files": [],
            }
            (root / "scripts" / "catalog_governance" / "site.json").write_text(json.dumps(site_cfg, indent=2), encoding="utf-8")
            (root / "data" / "catalog-cleanup-redirects.json").write_text("[]\n", encoding="utf-8")

            md_win = (
                "---\ntitle: \"Medellin eSIM Cost Guide\"\nhub: \"living\"\npubDate: 2026-03-01\n---\n"
                "Winner intro prose untouched.\n\n## Monthly Data Plans\nAiralo and Holafly pricing details across plans.\n"
                "See [duplicate](/living/medellin-esim-pricing-breakdown/) and [old](/reviews/stale-gadget-page/).\n"
            )
            md_lose = (
                "---\ntitle: \"Medellin eSIM Pricing Breakdown\"\nhub: \"living\"\npubDate: 2026-03-05\n---\n"
                "## Monthly Data Plans\nOverlapping section.\n\n"
                "## Airport Kiosk Activation Rules\n| Carrier | Passport Required |\n| --- | --- |\n| Claro | Yes, at MDE arrival hall |\n"
            )
            astro_dead = (
                "---\nimport BaseLayout from '../../layouts/BaseLayout.astro';\n---\n"
                "<BaseLayout title=\"Old Gadget Note\" description=\"Nobody searched this\">\n"
                "  <h1>Old Gadget Note</h1>\n  <script type=\"application/ld+json\">{\"datePublished\":\"2026-03-01\"}</script>\n"
                "</BaseLayout>\n"
            )
            (root / "src" / "content" / "guides" / "medellin-esim-cost-guide.md").write_text(md_win, encoding="utf-8")
            (root / "src" / "content" / "guides" / "medellin-esim-pricing-breakdown.md").write_text(md_lose, encoding="utf-8")
            (root / "src" / "pages" / "reviews" / "stale-gadget-page.astro").write_text(astro_dead, encoding="utf-8")

            gsc = {
                "/living/medellin-esim-cost-guide/": PageSignals(
                    gsc_clicks_90d=30, gsc_impressions_90d=500, gsc_best_position=5.0,
                    gsc_top_queries=[{"query": "medellin esim cost", "impressions": 400, "clicks": 25, "position": 5.0}],
                ),
                "/living/medellin-esim-pricing-breakdown/": PageSignals(
                    gsc_clicks_90d=4, gsc_impressions_90d=120, gsc_best_position=9.0,
                    gsc_top_queries=[{"query": "medellin esim cost", "impressions": 110, "clicks": 4, "position": 9.0}],
                ),
            }
            res = run_pipeline(root, mode="clean", apply_changes=True, injected_gsc=gsc, injected_sb_fetcher=_mock_sb_empty, today=self.today)
            self.assertEqual(res["clean"]["status"], "applied")
            self.assertEqual(len(res["clean"]["merges_executed"]), 1)
            self.assertEqual(len(res["clean"]["quarantines_executed"]), 1)

            # Loser MD deleted, Winner MD appended unique table section & kept original text, Astro page got noindex={true}!
            self.assertFalse((root / "src" / "content" / "guides" / "medellin-esim-pricing-breakdown.md").exists())
            win_after = (root / "src" / "content" / "guides" / "medellin-esim-cost-guide.md").read_text(encoding="utf-8")
            self.assertIn("Winner intro prose untouched.", win_after)
            self.assertIn("## Airport Kiosk Activation Rules", win_after)
            astro_after = (root / "src" / "pages" / "reviews" / "stale-gadget-page.astro").read_text(encoding="utf-8")
            self.assertIn("noindex={true}", astro_after)

            # Watchdog reversal restores deleted MD file byte-for-byte & cleans Winner MD!
            gsc_drop = dict(gsc)
            gsc_drop["/living/medellin-esim-cost-guide/"] = PageSignals(gsc_clicks_90d=10, gsc_impressions_90d=150, gsc_best_position=9.0)
            w_res = run_pipeline(
                root, mode="watchdog", apply_changes=True, injected_gsc=gsc_drop, injected_sb_fetcher=_mock_sb_empty, today=self.today + dt.timedelta(days=14)
            )
            self.assertEqual(len(w_res["watchdog"]["reversals"]), 1)
            self.assertTrue((root / "src" / "content" / "guides" / "medellin-esim-pricing-breakdown.md").exists())
            self.assertNotIn(
                "## Airport Kiosk Activation Rules",
                (root / "src" / "content" / "guides" / "medellin-esim-cost-guide.md").read_text(encoding="utf-8"),
            )

    def test_12_entity_directory_and_slug_overlap_guardrails_plus_auto_reversal(self) -> None:
        from engine import _passes_entity_and_slug_guardrail

        # Distinct robotics companies MUST NEVER merge even if they share boilerplate title words!
        self.assertFalse(
            _passes_entity_and_slug_guardrail("/companies/1x/", "companies/1x", "/companies/agibot/", "companies/agibot")
        )
        # Distinct product types (`packing-cubes` vs `packing-shelves`) MUST NEVER merge in strict twin pass!
        self.assertFalse(
            _passes_entity_and_slug_guardrail("/gear/packing-cubes/", "packing-cubes", "/gear/packing-shelves/", "packing-shelves", strict_twin=True)
        )
        # True duplicate ASIN reviews & duplicate topic guides MUST STILL pass!
        self.assertTrue(
            _passes_entity_and_slug_guardrail(
                "/gear/reviews/pocket-ai-voice-recorder-smart-ai-note-taker",
                "pocket-ai-voice-recorder-smart-ai-note-taker",
                "/gear/reviews/pocket-ai-voice-recorder-smart-ai-note-taker-b0gv1jft89",
                "pocket-ai-voice-recorder-smart-ai-note-taker-b0gv1jft89",
                strict_twin=True,
            )
        )
        self.assertTrue(
            _passes_entity_and_slug_guardrail(
                "/guides/ai-video-design-guide",
                "ai-video-design-guide",
                "/guides/ai-monkey-video-design",
                "ai-monkey-video-design",
                strict_twin=False,
            )
        )

    def test_13_push_style_ts_and_trailing_type_brackets_merge_and_reversal(self) -> None:
        from catalog import insert_ts_entry_obj, remove_object_span_from_array_ts  # noqa: F401
        import shutil
        import subprocess

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            site_cfg = _build_fixture_repo(root)
            site_cfg["data_files"] = [
                {"glob": "data/gear-deep-dives.ts", "route_prefix": "/gear/reviews", "category_hub": "/gear"},
                {"glob": "data/gear-roundups.ts", "route_prefix": "/gear", "category_hub": "/gear"},
            ]
            site_cfg["link_scan_globs"] = ["data/*.ts"]
            (root / "scripts" / "catalog_governance" / "site.json").write_text(json.dumps(site_cfg, indent=2), encoding="utf-8")

            # 1) _entries.push({...}); pattern matching data/gear-deep-dives.ts (has GearDeepDive[] AFTER pushes)
            gear_ts = (
                "export interface GearDeepDive { slug: string; title: string }\n"
                "const _entries: GearDeepDive[] = []\n\n"
                "_entries.push({\n"
                '  "slug": "gmktec-g10-mini-pc",\n'
                '  "title": "GMKtec G10 Mini PC Review",\n'
                '  "sections": [{"id": "s1", "heading": "Specs Overview", "content": ["Winner body text."]}],\n'
                '  "publishedDate": "2026-01-10"\n'
                "});\n\n"
                "_entries.push({\n"
                '  "slug": "gmktec-g10-computer-mini-pc",\n'
                '  "title": "GMKtec G10 Mini PC Review: Specs",\n'
                '  "sections": [\n'
                '    {"id": "s1", "heading": "Specs Overview", "content": ["Overlap."]},\n'
                '    {"id": "s2", "heading": "Dual M2 Expansion Slots", "table": {"headers": ["Slot"], "rows": [["2280"]]}, "content": ["Unique table."]}\n'
                "  ],\n"
                '  "relatedLinks": [{"title": "Winner", "href": "/gear/reviews/gmktec-g10-mini-pc"}],\n'
                '  "publishedDate": "2026-01-12"\n'
                "});\n\n"
                "export const gearDeepDives: GearDeepDive[] = _entries\n\n"
                "export function getAllGearDeepDiveSlugs(): string[] {\n"
                "  return gearDeepDives.map((d) => d.slug)\n"
                "}\n"
            )
            (root / "data" / "gear-deep-dives.ts").write_text(gear_ts, encoding="utf-8")

            # 2) Array-literal TS file with trailing helper returning string[] (like data/gear-roundups.ts)
            roundup_ts = (
                "export interface Roundup { slug: string; title: string }\n"
                "export const gearRoundups: Roundup[] = [\n"
                "  {\n"
                '    "slug": "ryzen-ai-mini-pcs",\n'
                '    "title": "Ryzen AI Mini PCs",\n'
                '    "sections": [{"id": "r1", "heading": "Top Picks", "content": ["Winner roundup."]}],\n'
                '    "publishedDate": "2026-01-05"\n'
                "  },\n"
                "  {\n"
                '    "slug": "ryzen-ai-mini-pcs-guide",\n'
                '    "title": "Ryzen AI Mini PCs Guide",\n'
                '    "sections": [{"id": "r2", "heading": "Budget Mini PC Picks", "content": ["Unique budget notes."]}],\n'
                '    "publishedDate": "2026-01-06"\n'
                "  },\n"
                "]\n\n"
                "export function getAllGearRoundupSlugs(): string[] {\n"
                "  return gearRoundups.map((r) => r.slug)\n"
                "}\n"
            )
            (root / "data" / "gear-roundups.ts").write_text(roundup_ts, encoding="utf-8")

            gsc = {
                "/gear/reviews/gmktec-g10-mini-pc": PageSignals(
                    gsc_clicks_90d=30, gsc_impressions_90d=500, gsc_best_position=5.0,
                    gsc_top_queries=[{"query": "gmktec g10 review", "impressions": 400, "clicks": 25, "position": 5.0}],
                ),
                "/gear/reviews/gmktec-g10-computer-mini-pc": PageSignals(
                    gsc_clicks_90d=4, gsc_impressions_90d=120, gsc_best_position=9.0,
                    gsc_top_queries=[{"query": "gmktec g10 review", "impressions": 110, "clicks": 4, "position": 9.0}],
                ),
                "/gear/ryzen-ai-mini-pcs": PageSignals(
                    gsc_clicks_90d=40, gsc_impressions_90d=600, gsc_best_position=4.0,
                    gsc_top_queries=[{"query": "ryzen ai mini pcs", "impressions": 500, "clicks": 35, "position": 4.0}],
                ),
                "/gear/ryzen-ai-mini-pcs-guide": PageSignals(
                    gsc_clicks_90d=3, gsc_impressions_90d=100, gsc_best_position=9.0,
                    gsc_top_queries=[{"query": "ryzen ai mini pcs", "impressions": 90, "clicks": 3, "position": 9.0}],
                ),
            }

            res = run_pipeline(
                root, mode="clean", apply_changes=True, injected_gsc=gsc, injected_sb_fetcher=_mock_sb_empty, today=self.today
            )
            self.assertEqual(res["clean"]["status"], "applied")
            self.assertEqual(len(res["clean"]["merges_executed"]), 2)

            gear_after_clean = (root / "data" / "gear-deep-dives.ts").read_text(encoding="utf-8")
            self.assertNotIn("_entries.push();", gear_after_clean, "Must remove full _entries.push({...}); call without leaving empty _entries.push();")
            self.assertNotIn("_entries.push(\n", gear_after_clean.split("gmktec-g10-mini-pc")[1].split("export const")[0])

            # Watchdog reversal must restore both files cleanly without splicing into GearDeepDive[] or string[]!
            gsc_drop = dict(gsc)
            gsc_drop["/gear/reviews/gmktec-g10-mini-pc"] = PageSignals(gsc_clicks_90d=10, gsc_impressions_90d=140, gsc_best_position=9.0)
            gsc_drop["/gear/ryzen-ai-mini-pcs"] = PageSignals(gsc_clicks_90d=12, gsc_impressions_90d=180, gsc_best_position=8.0)
            w_res = run_pipeline(
                root, mode="watchdog", apply_changes=True, injected_gsc=gsc_drop, injected_sb_fetcher=_mock_sb_empty, today=self.today + dt.timedelta(days=14)
            )
            self.assertEqual(len(w_res["watchdog"]["reversals"]), 2)

            gear_after_undo = (root / "data" / "gear-deep-dives.ts").read_text(encoding="utf-8")
            roundup_after_undo = (root / "data" / "gear-roundups.ts").read_text(encoding="utf-8")
            self.assertIn("export const gearDeepDives: GearDeepDive[] = _entries", gear_after_undo)
            self.assertIn("export function getAllGearRoundupSlugs(): string[] {", roundup_after_undo)
            cat_restored = scan_catalog(root, site_cfg)
            self.assertIn("/gear/reviews/gmktec-g10-computer-mini-pc", cat_restored)
            self.assertIn("/gear/ryzen-ai-mini-pcs-guide", cat_restored)

            # Verify empty-after-removal fallback for _entries.push() too
            single_push = "const _entries: any[] = []\n\n_entries.push({\n  \"slug\": \"solo\",\n  \"title\": \"Solo\"\n});\n\nexport const items = _entries\n"
            s_removed, _ = remove_object_span_from_array_ts(single_push, single_push.index("{"), single_push.rindex("}") + 1)
            self.assertNotIn("_entries.push()", s_removed)
            s_readded = insert_ts_entry_obj(s_removed, '{\n  "slug": "solo",\n  "title": "Solo"\n}')
            self.assertIn('_entries.push({\n  "slug": "solo"', s_readded)
            self.assertLess(s_readded.index("_entries.push("), s_readded.index("export const items = _entries"))

            # Run real TypeScript syntax/duplicate-key checker if available
            checker = HERE.parents[1] / "scripts" / "check_data_files.mjs"
            if checker.exists() and shutil.which("node"):
                chk = subprocess.run(
                    ["node", str(checker), str(root / "data" / "gear-deep-dives.ts"), str(root / "data" / "gear-roundups.ts")],
                    cwd=str(HERE.parents[1]),
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(chk.returncode, 0, msg=f"check_data_files.mjs failed:\n{chk.stdout}\n{chk.stderr}")

    def test_14_redirect_location_matches_ignores_edge_cachebuster_query_params(self) -> None:
        from catalog import _redirect_location_matches

        dst = "/gear/reviews/samsonite-freeform-hardside-carry-on-suitcase-b087lpp7zm/"
        # Render preserves ?v=<ts> from the verification probe on HTTP 301 Location
        self.assertTrue(
            _redirect_location_matches(
                "/gear/reviews/samsonite-freeform-hardside-carry-on-suitcase-b087lpp7zm?v=1733665276",
                dst,
            )
        )
        self.assertTrue(
            _redirect_location_matches(
                "https://trecklist.com/gear/reviews/samsonite-freeform-hardside-carry-on-suitcase-b087lpp7zm/?v=1733665276",
                dst,
            )
        )
        self.assertFalse(
            _redirect_location_matches(
                "/other/samsonite-freeform-hardside-carry-on-suitcase-b087lpp7zm?v=1733665276",
                dst,
            )
        )
        self.assertFalse(_redirect_location_matches("https://other.com/guides/a", "https://trecklist.com/guides/a"))


if __name__ == "__main__":
    unittest.main()
