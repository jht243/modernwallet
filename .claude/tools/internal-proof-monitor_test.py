#!/usr/bin/env python3
"""Unit tests for internal-proof-monitor.py 5-signal quality scoring, guardrails, and carryover."""
import base64
import importlib.util
import json
from pathlib import Path
import subprocess
import unittest
from unittest import mock

MOD_PATH = Path(__file__).with_name("internal-proof-monitor.py")
spec = importlib.util.spec_from_file_location("ipm_mod", MOD_PATH)
ipm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ipm)


class InternalProofMonitorTest(unittest.TestCase):
    def setUp(self):
        ipm._REPO_FILE_CACHE.clear()
        ipm._REPO_RN_CACHE.clear()

    def test_guardrail_1_never_touches_excluded_client_repos(self):
        repos = [r for r, _ in ipm._discover_fleet_repos()]
        self.assertEqual(len(repos), 35)
        for excluded in (
            "barrycosta/git-darklight",
            "GetOPTHealth/opt-health",
            "HarmonicaAya/harmonica-ayahuasca-preview",
            "jht243/Spin",
        ):
            self.assertNotIn(excluded, repos)
            self.assertEqual(ipm._scan_repo_window((excluded, "main"), "2026-11-25T00:00:00Z"), [])

    def test_excludes_non_article_ia_and_nav_data_files(self):
        for non_article in (
            "data/ia.json",
            "src/data/ia.json",
            "data/related.json",
            "data/related-overrides.json",
            "data/navigation.json",
            "data/nav.ts",
            "data/categories.json",
            "data/tested-methods.json",
            "data/alternatives-pages.json",
            "data/va-conditions-seed.json",
            "src/data/preview-seed.json",
            "data/seed.json",
            "data/destinations.json",
        ):
            self.assertIsNone(ipm.CONTENT_PATH_RE.match(non_article), f"should exclude {non_article}")

        for real_article_store in (
            "src/data/air.json",
            "src/data/humidity.json",
            "data/alternatives/vanguard.json",
            "src/content/guides/clickpay-alternatives.md",
            "src/content/people/jared-isaacman.md",
        ):
            self.assertIsNotNone(ipm.CONTENT_PATH_RE.match(real_article_store), f"should match {real_article_store}")

    def test_signal_1_closes_generic_tagline_loophole(self):
        boilerplate_only = (
            "# What Is Agentic Commerce?\n\n"
            "Agentic commerce allows AI shopping assistants to browse catalogs and place orders. "
            "At Layer3Labs, we build and run AI systems inside other people's businesses. "
            "In our review of the primary program documents, checked November 25, 2026, we compared "
            "merchant fees and terms across OpenAI and Google documentation. We read the documentation "
            "carefully and found that Google's checkout fee is not published on the pages we reviewed."
        )
        has_proof, types, had_tagline = ipm._has_substantive_internal_proof(boilerplate_only)
        self.assertFalse(has_proof)
        self.assertEqual(types, [])
        self.assertTrue(had_tagline)

        ev = {
            "route": "/guides/what-is-agentic-commerce",
            "routine": "mindmap-pass",
            "usedInternalProof": True,
            "proofTypesUsed": ["client_and_operator_experience"],
            "legitimateExemption": False,
        }
        with mock.patch.object(ipm, "_get_repo_reviewer_notes", return_value=(True, {})):
            scored = ipm.evaluate_page_quality(ev, "jht243/layer3labs", page_text=boilerplate_only)
        self.assertFalse(scored["usedInternalProof"])
        self.assertEqual(scored["qualityTier"], "empty")
        self.assertIn("tagline-only proof", scored["qualityFlags"])

    def test_signal_2_3_4_5_strong_vs_thin_grading(self):
        # Strong page: P1 numeric hook, top-half 150w+ 3-scenario modeling table, counterexample,
        # wired strong Publisher's Take with post-month-1 friction & walk-away, and matching calculator callout
        strong_text = (
            "# Compound Interest Formula in Excel and Google Sheets\n\n"
            "Entering `=10000*(1+0.05/12)^(12*10)` in Excel or Google Sheets grows a $10,000 balance at 5% "
            "annual interest compounded monthly to $16,470.09 over 10 years, outperforming annual compounding "
            "by $181.14. Run your own deposit schedule instantly in our [compound interest calculator](/investing/compound-interest-calculator/).\n\n"
            "## Worked Cost & Compounding Scenario Breakdown\n\n"
            "In our internal modeling across three standardized 10-year compounding scenarios on a $10,000 balance "
            "at a 5% nominal rate, we compared annual, monthly, and daily frequency schedules alongside a $200 "
            "monthly contribution plan to isolate where compounding frequency and contribution timing shift final wealth. "
            "Across our 10-year verification loop, shifting from annual to monthly compounding adds $181.14 on a static "
            "$10,000 principal, whereas adding $200 per month lifts the ending balance to $47,526.64. We verified every "
            "cell output against both the closed-form algebraic power formula and the `=FV(rate, nper, pmt, pv, type)` "
            "function across 120 monthly rows so your spreadsheet matches bank statements to the cent.\n\n"
            "| Scenario | Compounding | Monthly Contribution | 10-Year Ending Balance | Gain vs Annual |\n"
            "| --- | --- | --- | --- | --- |\n"
            "| Scenario 1: Static Principal | Annual (1x/yr) | $0 | $16,288.95 | Baseline |\n"
            "| Scenario 2: Static Principal | Monthly (12x/yr) | $0 | $16,470.09 | +$181.14 |\n"
            "| Scenario 3: Active Saver | Monthly (12x/yr) | $200 | $47,526.64 | +$31,237.69 |\n\n"
            "## What Would Change Our Answer (Counterexample)\n\n"
            "This recommendation flips if you model irregular cash flows with variable contribution dates: "
            "the standard `=FV()` function breaks down when deposits arrive on non-uniform dates, where you "
            "should walk away from `=FV()` and use `=XNPV()` or an explicit row-by-row schedule instead.\n"
        )
        strong_notes = {
            "/guides/compound-interest-formula-excel-google-sheets": (
                "Spreadsheet models fail in month two when users forget to divide the annual rate by 12 inside FV(), "
                "inflating projected wealth tenfold. Walk away from a single-cell FV formula if your contributions vary "
                "by month, and use an explicit row schedule before committing retirement cash."
            )
        }
        ev_strong = {
            "route": "/guides/compound-interest-formula-excel-google-sheets",
            "routine": "mindmap-pass",
            "usedInternalProof": True,
            "legitimateExemption": False,
        }
        with mock.patch.object(ipm, "_get_repo_reviewer_notes", return_value=(True, strong_notes)):
            scored_strong = ipm.evaluate_page_quality(ev_strong, "jht243/modernwallet", page_text=strong_text)
        self.assertEqual(scored_strong["qualityTier"], "strong")
        self.assertEqual(scored_strong["qualityFlags"], [])
        self.assertGreaterEqual(scored_strong["qualitySignals"]["qualityScorePct"], 90)

        # Thin page: proof buried in bottom 25%, shallow <150w analysis, no multi-scenario table,
        # unwired backend reviewerNote, and missed matching calculator
        filler_intro = (
            "# How to Track Space Debris\n\n"
            "Space debris tracking relies on optical telescopes and phased-array radar installations operated by "
            "government agencies around the globe.\n\n"
        )
        filler_middle = ("## Background on Orbital Catalogs\n\n" + ("Radar networks monitor orbital shells continuously. " * 45) + "\n\n") * 3
        buried_short_proof = (
            "## Operator Takeaway\n\n"
            '{"reviewerNote": {"label": "Publisher\'s Take", "note": "Unwired backend note."}}\n'
            "In our internal scenario modeling of catalog screening, scaling from 1 satellite to 24 satellites "
            "multiplies daily conjunction triage 24-fold, which is the break-even threshold for API automation."
        )
        thin_text = filler_intro + filler_middle + buried_short_proof
        ev_thin = {
            "route": "/technology/how-to-track-space-debris",
            "routine": "podcast-pain-pass",
            "usedInternalProof": True,
            "legitimateExemption": False,
        }
        with mock.patch.object(ipm, "_get_repo_reviewer_notes", return_value=(True, {})):
            scored_thin = ipm.evaluate_page_quality(ev_thin, "jht243/orbitalintel", page_text=thin_text)
        self.assertEqual(scored_thin["qualityTier"], "thin")
        self.assertIn("shallow original analysis (<150w)", scored_thin["qualityFlags"])
        self.assertIn("missing multi-scenario breakdown", scored_thin["qualityFlags"])
        self.assertIn("missing Paragraph 1 numeric hook", scored_thin["qualityFlags"])
        self.assertIn("proof buried in bottom 25%", scored_thin["qualityFlags"])
        self.assertIn("Publisher's Take unwired in backend data", scored_thin["qualityFlags"])
        self.assertIn("missed matching calculator", scored_thin["qualityFlags"])

    def test_signal_1_survey_sample_size_threshold_and_generic_publishers_take(self):
        small_survey = "In our reader survey (N=12 respondents), most users preferred annual billing."
        has_p_small, _, _ = ipm._has_substantive_internal_proof(small_survey)
        self.assertFalse(has_p_small)

        valid_survey = "In our reader survey (N=42 respondents), 68% hit credit caps within two weeks."
        has_p_valid, types_valid, _ = ipm._has_substantive_internal_proof(valid_survey)
        self.assertTrue(has_p_valid)
        self.assertIn("proprietary_reader_survey_or_tool_data", types_valid)

        weak_notes = {
            "/guides/wix-ai-website-builder": (
                "Wix's AI builder is easiest to judge by what Wix itself states: free to start, "
                "with a Premium plan for a custom domain and payments. Check the plan amounts for your location before you build."
            )
        }
        ev_weak_note = {
            "route": "/guides/wix-ai-website-builder",
            "routine": "mindmap-pass",
            "usedInternalProof": True,
            "legitimateExemption": False,
        }
        with mock.patch.object(ipm, "_get_repo_reviewer_notes", return_value=(True, weak_notes)):
            scored = ipm.evaluate_page_quality(ev_weak_note, "jht243/layer3labs", page_text=valid_survey)
        self.assertIn("generic Publisher's Take", scored["qualityFlags"])
        self.assertEqual(scored["qualitySignals"]["signal4_publishersTake"]["status"], "generic")

    def test_same_day_followup_edit_carries_over_initial_proof_and_biography_exempt(self):
        commits = [
            {
                "sha": "3ed8a078821a4db5907b46ec8ae3accc6abd8e77",
                "commit": {
                    "message": "Publish ClickPay alternatives page (audit findings fixed)",
                    "committer": {"date": "2026-11-25T15:20:50Z"},
                },
            },
            {
                "sha": "4bcb67792896998f563e0d71fbceecfe4149e73e",
                "commit": {
                    "message": "WIP alternatives 2026-11-25: ClickPay draft",
                    "committer": {"date": "2026-11-25T15:19:08Z"},
                },
            },
            {
                "sha": "ff9563b1e551020a426bcbe8946b459db23d0e8a",
                "commit": {
                    "message": "People radar: 1 updated",
                    "committer": {"date": "2026-11-25T13:11:58Z"},
                },
            },
        ]

        details = {
            "4bcb67792896998f563e0d71fbceecfe4149e73e": {
                "files": [{
                    "filename": "src/content/guides/clickpay-alternatives.md",
                    "status": "added",
                    "patch": "+" + ("PayHOA vs Buildium Worked Cost Example. Break-even: 1,644 transfers. " * 6),
                }],
            },
            "3ed8a078821a4db5907b46ec8ae3accc6abd8e77": {
                "files": [{
                    "filename": "src/content/guides/clickpay-alternatives.md",
                    "status": "modified",
                    "patch": "+" + ("Minor audit wording adjustment around Buildium starting prices without touching table. " * 5),
                }],
            },
            "ff9563b1e551020a426bcbe8946b459db23d0e8a": {
                "files": [{
                    "filename": "src/content/people/jared-isaacman.md",
                    "status": "modified",
                    "patch": "+" + ("Jared Isaacman attended a NASA ceremony at Johnson Space Center in August 2026. " * 5),
                }],
            },
        }

        def fake_run(cmd, capture_output=True, text=True):
            target = cmd[2]
            if "mindmap-gates.py" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout="abc123\n", stderr="")
            if "internal-proof-log.jsonl" in target:
                return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="404")
            if "/commits?" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(commits), stderr="")
            for sha, payload in details.items():
                if target.endswith(f"/commits/{sha}"):
                    return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(payload), stderr="")
            if "contents/src/content/guides/clickpay-alternatives.md" in target:
                raw = base64.b64encode(b"## Worked Cost Example\nBreak-even: 1,644 transfers.").decode()
                return subprocess.CompletedProcess(cmd, 0, stdout=raw, stderr="")
            return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="not found")

        with mock.patch.object(ipm.subprocess, "run", side_effect=fake_run):
            events = ipm._scan_repo_window(("jht243/thehoaguide", "main"), "2026-11-25T10:00:00Z")

        by_route = {e["route"]: e for e in events}
        self.assertIn("/clickpay-alternatives", by_route)
        self.assertTrue(by_route["/clickpay-alternatives"]["usedInternalProof"])
        self.assertIn(by_route["/clickpay-alternatives"]["qualityTier"], ("strong", "thin"))
        self.assertIn("/jared-isaacman", by_route)
        self.assertTrue(by_route["/jared-isaacman"]["legitimateExemption"])
        self.assertEqual(by_route["/jared-isaacman"]["qualityTier"], "exempt")
        actionable = [e for e in events if not e["usedInternalProof"] and not e["legitimateExemption"]]
        self.assertEqual(actionable, [])

    def test_resolves_flask_static_pages_module_on_metabolic_journal(self):
        def fake_get_file(full_repo, rel_path, ref="main"):
            if rel_path == "scripts/generate_seo_pages.py":
                return "from scripts.vr1128_best_creatine_supplements import PAGE as CR_PAGE\n"
            if rel_path == "scripts/vr1128_best_creatine_supplements.py":
                return (
                    "PAGE = {'path': '/compare/best-creatine-supplements', "
                    "'introText': '<p>Naked Nutrition lists at $0.22 per 5 g serving.</p>', "
                    "'sections': [{'heading': 'Cost Model', 'content': '<p>In our internal price calculation across 3 supplement scenarios, break-even is where daily 5 g intake crosses 90 days.</p>'}]}"
                )
            return ""

        with mock.patch.object(ipm, "_local_scratch_root", return_value=None), mock.patch.object(
            ipm, "_get_cached_repo_file", side_effect=fake_get_file
        ):
            ev = {"route": "/compare/best-creatine-supplements", "routine": "vendor-roundup", "legitimateExemption": False}
            scored = ipm.evaluate_page_quality(ev, "jht243/metabolic_journal")
        self.assertTrue(scored["usedInternalProof"])
        self.assertIn("internal_cost_or_spec_modeling", scored["proofTypesUsed"])

    def test_skips_feat_geo_commits_and_resolves_full_ts_slug_on_modified_file(self):
        commits = [
            {
                "sha": "aaaa111111111111111111111111111111111111",
                "commit": {
                    "message": "feat(geo): add structured A/B comparison table on existing guide",
                    "committer": {"date": "2026-12-01T12:00:00Z"},
                },
            },
            {
                "sha": "bbbb222222222222222222222222222222222222",
                "commit": {
                    "message": "x-trends: polish existing comparison slug",
                    "committer": {"date": "2026-12-01T11:00:00Z"},
                },
            },
        ]
        full_ts = (
            'export const items = [\n'
            '  {\n'
            '    "slug": "agency-link-services",\n'
            '    "metaTitle": "Agency Link Services Compared",\n'
            '    "introText": ["Published wholesale link rates start at $41 per DR30+ placement across 6 options."],\n'
            '    "sections": [{\n'
            '      "id": "cost-model",\n'
            '      "heading": "Worked Cost Model",\n'
            '      "content": ["'
            + (
                "In our internal cost modeling across three scenarios (5, 20, and 50 links/mo), "
                "monthly spend scales from $205 to $2,050 on $41 placements vs $1,995 to $19,950 on $399 DR70+ placements. "
                "Break-even counterexample: walk away from per-link fulfillment above $7,980/mo when in-house digital PR wins. "
                * 3
            )
            + '"],\n'
            '      "table": {"headers": ["Tier", "5/mo", "20/mo", "50/mo"], "rows": [["Stan ($41)", "$205", "$820", "$2,050"], ["Outreach ($399)", "$1,995", "$7,980", "$19,950"]]}\n'
            '    }]\n'
            '  }\n'
            '];\n'
        )
        details = {
            "bbbb222222222222222222222222222222222222": {
                "files": [{
                    "filename": "data/comparisons-new.ts",
                    "status": "modified",
                    "patch": (
                        '+  "slug": "agency-link-services",\n'
                        '+  "subtitle": "' + ("Updated subtitle wording only without repeating the body scenario table. " * 5) + '",\n'
                    ),
                }],
            },
        }
        rn_raw = (
            'export const REVIEWER_NOTES = {\n'
            '  "/comparisons/agency-link-services": {\n'
            '    label: "Publisher\'s Take",\n'
            '    note: "Wholesale link margins vanish after month one when rush fees and conditional replacement rules force manual client report rewrites. Walk away from per-link vendors once steady volume justifies an in-house outreach lead."\n'
            '  }\n'
            '}\n'
        )

        def fake_run(cmd, capture_output=True, text=True):
            target = cmd[2]
            if "mindmap-gates.py" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout="abc123\n", stderr="")
            if "internal-proof-log.jsonl" in target:
                return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="404")
            if "/commits?" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(commits), stderr="")
            for sha, payload in details.items():
                if target.endswith(f"/commits/{sha}"):
                    return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(payload), stderr="")
            if "contents/data/comparisons-new.ts" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=base64.b64encode(full_ts.encode()).decode(), stderr="")
            if "contents/src/utils/reviewerNotes.ts" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=base64.b64encode(rn_raw.encode()).decode(), stderr="")
            return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="not found")

        with mock.patch.object(ipm, "_local_scratch_root", return_value=None), mock.patch.object(
            ipm.subprocess, "run", side_effect=fake_run
        ):
            events = ipm._scan_repo_window(("jht243/layer3labs", "main"), "2026-12-01T00:00:00Z")

        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["route"], "/comparisons/agency-link-services")
        self.assertTrue(events[0]["usedInternalProof"])
        self.assertEqual(events[0]["qualityTier"], "strong")
        self.assertGreaterEqual(events[0]["qualitySignals"]["qualityScorePct"], 90)

    def test_canonical_repo_normalizes_underscores_hyphens_and_domains(self):
        self.assertEqual(ipm._canonical_repo_for_name("colombia_concierge"), "jht243/colombia-concierge")
        self.assertEqual(ipm._canonical_repo_for_name("jht243/colombia_concierge"), "jht243/colombia-concierge")
        self.assertEqual(ipm._canonical_repo_for_name("the-bot-scout"), "jht243/the_bot_scout")
        self.assertEqual(ipm._canonical_repo_for_name("jht243/metabolic-journal"), "jht243/metabolic_journal")
        self.assertEqual(ipm._canonical_repo_for_name("drones_and_defense_fix_20261130"), "jht243/drones_and_defense")
        self.assertEqual(ipm._canonical_repo_for_name("colombia_concierge-backfill-20261201"), "jht243/colombia-concierge")
        self.assertEqual(ipm._canonical_repo_for_name("colombia-concierge-mindmap-schools"), "jht243/colombia-concierge")
        self.assertEqual(ipm._canonical_repo_for_name("thehoaguide-wt"), "jht243/thehoaguide")
        self.assertEqual(ipm._canonical_repo_for_name("modernwallet-wt"), "jht243/modernwallet")
        self.assertEqual(ipm._canonical_repo_for_name("orbitalintel-wt"), "jht243/orbitalintel")
        self.assertEqual(ipm._canonical_repo_for_name("banthebots-wt"), "jht243/banthebots")
        self.assertEqual(ipm._canonical_repo_for_name("layer3-starlink-business"), "jht243/layer3labs")
        self.assertEqual(ipm._canonical_repo_for_name("metabolic_health"), "jht243/metabolic_journal")
        self.assertEqual(ipm._canonical_repo_for_name("colombiadesk.com"), "jht243/colombia-concierge")
        self.assertEqual(ipm._canonical_repo_for_name("https://www.themodernwallet.com"), "jht243/modernwallet")
        self.assertEqual(ipm._canonical_repo_for_name("jht243/Spin"), "EXCLUDED")
        self.assertEqual(ipm._canonical_repo_for_name("opt-health-wt"), "EXCLUDED")

    def test_who_is_guide_and_explainer_routes_are_biography_exempt(self):
        for route in ("/guides/who-is-david-ha", "/explainers/who-is-david-ha/", "/authors/jane-doe", "/founders/alex-roe"):
            self.assertIsNotNone(ipm.BIOGRAPHY_PATH_RE.search(route))
            ev = {
                "route": route,
                "routine": "mindmap-pass",
                "usedInternalProof": False,
                "legitimateExemption": False,
            }
            scored = ipm.evaluate_page_quality(
                ev,
                "jht243/layer3labs",
                page_text="# Who Is David Ha?\n\nDavid Ha is the co-founder and CEO of Sakana AI, founded in July 2023 in Tokyo.",
            )
            self.assertTrue(scored["legitimateExemption"])
            self.assertEqual(scored["qualityTier"], "exempt")
            self.assertEqual(scored["qualityFlags"], [])

    def test_companies_who_is_teddy_ort_is_exempt_while_company_profiles_stay_non_exempt(self):
        self.assertIsNotNone(ipm.BIOGRAPHY_PATH_RE.search("/companies/who-is-teddy-ort"))
        self.assertIsNotNone(ipm.BIOGRAPHY_PATH_RE.search("/companies/who-is-teddy-ort/"))
        self.assertIsNone(ipm.BIOGRAPHY_PATH_RE.search("/companies/minimal"))
        self.assertIsNone(ipm.BIOGRAPHY_PATH_RE.search("/companies/base-operations"))

        rn_map = {
            "/companies/who-is-teddy-ort": (
                "Executive appointments signal technical priorities long before product roadmaps change. "
                "Wait for Symbotic's next quarterly filing before assuming leadership shifts alter warehouse deployment timelines."
            ),
            "/companies/minimal": (
                "Autonomous delivery pilots stall on municipal sidewalk permits long before hardware battery limits matter. "
                "Skip unpriced pilot waitlists unless your fleet operates inside a private campus."
            ),
        }
        ev_bio = {
            "route": "/companies/who-is-teddy-ort",
            "routine": "reports/mindmap-pass/2026-12-04-news-1403-brief.md",
            "pageCategory": "how-to-or-workflow-guide",
            "usedInternalProof": False,
            "legitimateExemption": False,
            "whyNotUsed": "Short biography of reported facts; no numeric question.",
        }
        with mock.patch.object(ipm, "_get_repo_reviewer_notes", return_value=(True, rn_map)):
            scored_bio = ipm.evaluate_page_quality(
                ev_bio,
                "jht243/the_bot_scout",
                page_text="# Who Is Teddy Ort?\n\nSymbotic named Teddy Ort Chief Technology Officer in December 2026.",
            )
        self.assertTrue(scored_bio["legitimateExemption"])
        self.assertEqual(scored_bio["qualityTier"], "exempt")
        self.assertEqual(scored_bio["qualityFlags"], [])

        for comp_route, comp_why in (
            ("/companies/minimal", "Finite published facts with no adjustable input; no defensible model exists for undisclosed price or performance."),
            ("/companies/base-operations", None),
        ):
            ev_comp = {
                "route": comp_route,
                "routine": "reports/mindmap-pass/2026-12-04-news-1403-brief.md",
                "pageCategory": "how-to-or-workflow-guide",
                "usedInternalProof": False,
                "legitimateExemption": False,
                "whyNotUsed": comp_why,
            }
            with mock.patch.object(ipm, "_get_repo_reviewer_notes", return_value=(True, rn_map)):
                scored_comp = ipm.evaluate_page_quality(
                    ev_comp,
                    "jht243/the_bot_scout",
                    page_text="# Company Profile\n\nMinimal announced an autonomous delivery vehicle for urban routes.",
                )
            self.assertFalse(scored_comp["legitimateExemption"], f"{comp_route} must stay non-exempt")
            self.assertEqual(scored_comp["qualityTier"], "empty")
            self.assertIn("no internal proof", scored_comp["qualityFlags"])

    def test_pure_statutory_and_agency_address_explainers_are_exempt(self):
        cases = (
            ("jht243/vet_tools", "/explainers/tricare-for-life-claims-address"),
            ("jht243/vet_tools", "/explainers/tricare-for-life-dental-vision-hearing-aids"),
            ("jht243/thehoaguide", "/hoa-rules-rights/hoa-super-priority-lien-states"),
            ("jht243/thehoaguide", "/hoa-rules-rights/do-hoa-liens-expire"),
            ("jht243/orbitalintel", "/technology/orbital-debris-mitigation-standard-practices-explained"),
        )
        for repo, route in cases:
            self.assertIsNotNone(ipm.LEGAL_POLICY_EXPLAINER_RE.search(route), f"should match {route}")
            ev = {
                "route": route,
                "routine": "mindmap-pass",
                "usedInternalProof": False,
                "legitimateExemption": False,
            }
            scored = ipm.evaluate_page_quality(
                ev,
                repo,
                page_text="# Statutory Overview\n\nOfficial statutory rules and filing addresses.",
            )
            self.assertTrue(scored["legitimateExemption"], f"should exempt {route}")
            self.assertEqual(scored["qualityTier"], "exempt")
            self.assertEqual(scored["qualityFlags"], [])

    def test_skips_presentation_only_commits_and_unmerged_draft_checked_logs(self):
        self.assertTrue(any(p in "make crowded tables readable across 29 guides (presentation only)" for p in ipm.SKIP_MSG_PATTERNS))

    def test_toolpage_section_fragment_maps_to_real_parent_route_not_fake_url(self):
        frag_json = json.dumps({
            "slug": "local-ai-hardware-calculator-named-models",
            "findings": {
                "heading": "Memory for Popular Models at 8,192 Tokens",
                "content": ["At 8,192 tokens, Llama 3.3 70B at 4-bit needs 35.4 GB."],
            },
        }, indent=2)
        parent_tsx = (
            'import named from "../../../data/toolPages/local-ai-hardware-calculator-named-models.json"\n'
            'export default function Page() {\n'
            '  return (\n'
            '    <div>\n'
            '      <section><p>At an 8,192-token context with a 16-bit cache, Gemma 4 26B-A4B at 4-bit requires 12.4 GB while Llama 3.3 70B at 4-bit requires 35.4 GB.</p></section>\n'
            '      <section>{named.findings.heading}</section>\n'
            '    </div>\n'
            '  )\n'
            '}\n'
        )
        commits = [{
            "sha": "543ba114fc4b23ffa8f9f16ffcfa3a6d92b7dfb5",
            "commit": {
                "message": "Mindmap: memory/RAM needed to run local LLMs",
                "committer": {"date": "2026-12-02T19:55:26Z"},
            },
        }]
        details = {
            "543ba114fc4b23ffa8f9f16ffcfa3a6d92b7dfb5": {
                "files": [
                    {
                        "filename": "data/toolPages/local-ai-hardware-calculator-named-models.json",
                        "status": "added",
                        "patch": "\n".join("+" + ln for ln in (frag_json + "\n" + ("// padding\n" * 20)).splitlines()),
                    },
                    {
                        "filename": "src/pages/tools/local-ai-hardware-calculator.tsx",
                        "status": "modified",
                        "patch": '+import named from "../../../data/toolPages/local-ai-hardware-calculator-named-models.json"\n',
                    },
                ],
            },
        }

        def fake_run(cmd, capture_output=True, text=True):
            target = cmd[2]
            if "mindmap-gates.py" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout="abc123\n", stderr="")
            if "internal-proof-log.jsonl" in target:
                return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="404")
            if "/commits?" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(commits), stderr="")
            if target.endswith("/commits/543ba114fc4b23ffa8f9f16ffcfa3a6d92b7dfb5"):
                return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(details["543ba114fc4b23ffa8f9f16ffcfa3a6d92b7dfb5"]), stderr="")
            if "contents/data/toolPages/local-ai-hardware-calculator-named-models.json" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=base64.b64encode(frag_json.encode()).decode(), stderr="")
            if "contents/src/pages/tools/local-ai-hardware-calculator.tsx" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=base64.b64encode(parent_tsx.encode()).decode(), stderr="")
            if "contents/src/utils/reviewerNotes.ts" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=base64.b64encode(b"export const REVIEWER_NOTES = {}").decode(), stderr="")
            return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="not found")

        with mock.patch.object(ipm, "_local_scratch_root", return_value=None), mock.patch.object(
            ipm.subprocess, "run", side_effect=fake_run
        ):
            events = ipm._scan_repo_window(("jht243/layer3labs", "main"), "2026-12-02T00:00:00Z")
            # Orphan section fragment with no parent page anywhere is dropped cleanly instead of emitting a fake URL
            orphan = ipm._resolve_toolpage_route(
                "jht243/layer3labs",
                "data/toolPages/nonexistent-widget-sections.json",
                "nonexistent-widget-sections",
                '{"slug": "nonexistent-widget-sections", "sections": []}',
                commit_files=[],
            )

        routes = [e["route"] for e in events]
        self.assertNotIn("/tools/local-ai-hardware-calculator-named-models", routes)
        self.assertIn("/tools/local-ai-hardware-calculator", routes)
        self.assertIsNone(orphan)

    def test_skips_unpublished_draft_checked_or_held_logs_while_keeping_existing_routes(self):
        held_draft_rec = {
            "timestamp": "2026-12-03T15:42:06Z",
            "site": "themetabolicjournal.com",
            "repo": "metabolic_journal",
            "routine": "alternatives-daily",
            "route": "/compare/healthify-alternatives",
            "pageCategory": "alternatives-evaluation",
            "usedInternalProof": True,
            "proofTypesUsed": ["internal_cost_or_spec_modeling"],
            "legitimateExemption": False,
            "publishedStatus": "draft-checked",
        }
        explicit_held_rec = {
            "timestamp": "2026-12-03T15:43:00Z",
            "site": "themetabolicjournal.com",
            "repo": "metabolic_journal",
            "routine": "alternatives-daily",
            "route": "/compare/held-vendor-alternatives",
            "pageCategory": "alternatives-evaluation",
            "usedInternalProof": True,
            "proofTypesUsed": ["internal_cost_or_spec_modeling"],
            "legitimateExemption": False,
            "publishedStatus": "held",
        }
        live_draft_checked_rec = {
            "timestamp": "2026-12-03T15:44:48Z",
            "site": "themetabolicjournal.com",
            "repo": "metabolic_journal",
            "routine": "alternatives-daily",
            "route": "/compare/defy-medical-alternatives",
            "pageCategory": "regulated-medical-or-psychedelic",
            "usedInternalProof": True,
            "proofTypesUsed": ["internal_cost_or_spec_modeling"],
            "legitimateExemption": True,
            "publishedStatus": "draft-checked",
        }
        raw_log_lines = "\n".join(
            json.dumps(r) for r in (held_draft_rec, explicit_held_rec, live_draft_checked_rec)
        ) + "\n"
        live_page_json = json.dumps({
            "slug": "defy-medical-alternatives",
            "metaTitle": "Defy Medical Alternatives",
            "intro": "Defy Medical consultations start at $250 while monthly TRT memberships start at $99/month.",
            "sections": [{
                "heading": "Worked Cost Model",
                "content": "In our internal cost modeling across 3 clinical scenarios, 12-month spend ranges from $1,548 to $2,688.",
            }],
        })
        commits = [{
            "sha": "ddfd8ab2962113d601e1461f24bed51e2865d62a",
            "commit": {
                "message": "Add Defy Medical alternatives page (Healthify held)",
                "committer": {"date": "2026-12-03T15:52:19Z"},
            },
        }]
        commit_detail = {
            "files": [
                {
                    "filename": "reports/internal-proof-log.jsonl",
                    "status": "modified",
                    "patch": "\n".join("+" + ln for ln in raw_log_lines.strip().splitlines()),
                },
                {
                    "filename": "data/alternatives/defy-medical-alternatives.json",
                    "status": "added",
                    "patch": "+" + live_page_json,
                },
            ],
        }

        def fake_run(cmd, capture_output=True, text=True):
            target = cmd[2]
            if "mindmap-gates.py" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout="abc123\n", stderr="")
            if "contents/reports/internal-proof-log.jsonl" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=base64.b64encode(raw_log_lines.encode()).decode(), stderr="")
            if "/commits?" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(commits), stderr="")
            if target.endswith("/commits/ddfd8ab2962113d601e1461f24bed51e2865d62a"):
                return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(commit_detail), stderr="")
            if "contents/data/alternatives/defy-medical-alternatives.json" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=base64.b64encode(live_page_json.encode()).decode(), stderr="")
            return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="404")

        with mock.patch.object(ipm, "_local_scratch_root", return_value=None), mock.patch.object(
            ipm.subprocess, "run", side_effect=fake_run
        ):
            self.assertEqual(
                ipm._fetch_route_text_for_quality("jht243/metabolic_journal", "/compare/healthify-alternatives", ref="main"),
                "",
            )
            self.assertNotEqual(
                ipm._fetch_route_text_for_quality("jht243/metabolic_journal", "/compare/defy-medical-alternatives", ref="main"),
                "",
            )
            events = ipm._scan_repo_window(("jht243/metabolic_journal", "main"), "2026-12-03T02:00:00Z")

        routes = [e["route"] for e in events]
        self.assertNotIn("/compare/healthify-alternatives", routes)
        self.assertNotIn("/compare/held-vendor-alternatives", routes)
        self.assertEqual(routes, ["/compare/defy-medical-alternatives"])

    def test_skips_batch_summary_root_and_reviewed_ready_not_live_proof_log_records(self):
        batch_summary_rec = {
            "ts": "2026-12-04T18:02:10.362455+00:00",
            "routine": "mindmap-pass",
            "jobId": "baaja-1065a93179e74a5aa1958df3a2af0b8e-pipeflare-site",
            "scope": "PipeFlare5BAAJAexplainers+4navigationroutes",
            "basis": "reported primary sources; no product-testing claim",
            "publicationStatus": "reviewed-ready-not-live",
        }
        bare_root_rec = {
            "timestamp": "2026-12-04T18:03:00Z",
            "site": "pipeflare.io",
            "repo": "pipeflare-site",
            "routine": "mindmap-pass",
            "route": "/",
            "publishedStatus": "published",
        }
        not_live_camel_rec = {
            "timestamp": "2026-12-04T18:04:00Z",
            "site": "pipeflare.io",
            "repo": "pipeflare-site",
            "routine": "mindmap-pass",
            "route": "/learn/unmerged-baaja-draft",
            "publicationStatus": "reviewed-ready-not-live",
        }
        live_alt_rec = {
            "timestamp": "2026-12-04T16:09:14Z",
            "site": "pipeflare.io",
            "repo": "pipeflare-site",
            "routine": "alternatives-daily",
            "route": "/compare/stealthex-alternatives",
            "pageCategory": "alternatives-evaluation",
            "usedInternalProof": True,
            "proofTypesUsed": ["internal_cost_or_spec_modeling"],
            "legitimateExemption": False,
            "publishedStatus": "published",
        }
        raw_log_lines = "\n".join(
            json.dumps(r) for r in (live_alt_rec, batch_summary_rec, bare_root_rec, not_live_camel_rec)
        ) + "\n"
        live_alt_json = json.dumps({
            "slug": "stealthex-alternatives",
            "metaTitle": "StealthEX Alternatives",
            "intro": "StealthEX instant swaps carry floating spreads from 0.4% to 1.8% on a $1,000 BTC trade.",
            "sections": [{
                "heading": "Worked Cost Model",
                "content": "In our internal cost modeling across 3 swap scenarios ($250, $1,000, $10,000), break-even flips above $2,500.",
            }],
        })
        commits = [{
            "sha": "9704d6268d000000000000000000000000000000",
            "commit": {
                "message": "Mindmap pass: 5 BAAJA mining explainers and 4 link passes",
                "committer": {"date": "2026-12-04T18:02:15Z"},
            },
        }]
        commit_detail = {
            "files": [{
                "filename": "reports/internal-proof-log.jsonl",
                "status": "modified",
                "patch": "\n".join("+" + json.dumps(r) for r in (batch_summary_rec, bare_root_rec, not_live_camel_rec)),
            }],
        }

        def fake_run(cmd, capture_output=True, text=True):
            target = cmd[2]
            if "mindmap-gates.py" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout="abc123\n", stderr="")
            if "contents/reports/internal-proof-log.jsonl" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=base64.b64encode(raw_log_lines.encode()).decode(), stderr="")
            if "/commits?" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(commits), stderr="")
            if target.endswith("/commits/9704d6268d000000000000000000000000000000"):
                return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(commit_detail), stderr="")
            if "contents/data/alternatives/stealthex-alternatives.json" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=base64.b64encode(live_alt_json.encode()).decode(), stderr="")
            if "contents/lib/reviewer-notes.ts" in target:
                return subprocess.CompletedProcess(cmd, 0, stdout=base64.b64encode(b"export const REVIEWER_NOTES = {}").decode(), stderr="")
            return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="404")

        with mock.patch.object(ipm, "_local_scratch_root", return_value=None), mock.patch.object(
            ipm.subprocess, "run", side_effect=fake_run
        ):
            events = ipm._scan_repo_window(("jht243/pipeflare-site", "main"), "2026-12-04T08:00:00Z")

        urls = [e["url"] for e in events]
        routes = [e["route"] for e in events]
        self.assertNotIn("https://pipeflare.io/", urls)
        self.assertNotIn("/", routes)
        self.assertNotIn("", routes)
        self.assertNotIn("/learn/unmerged-baaja-draft", routes)
        self.assertEqual(routes, ["/compare/stealthex-alternatives"])

    def test_transient_git_lock_retries_once_and_sync_errors_do_not_crash_run_monitor(self):
        attempts = {"fetch": 0}

        def fake_git_lock_then_ok(cmd, **kwargs):
            if "fetch" in cmd:
                attempts["fetch"] += 1
                if attempts["fetch"] == 1:
                    return subprocess.CompletedProcess(
                        cmd,
                        128,
                        stdout="",
                        stderr="fatal: Unable to create '/tmp/repo/.git/index.lock': File exists.",
                    )
                return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")
            return subprocess.CompletedProcess(cmd, 0, stdout="", stderr="")

        with mock.patch.object(ipm.subprocess, "run", side_effect=fake_git_lock_then_ok), mock.patch.object(
            ipm.time, "sleep"
        ) as sleep_mock:
            res = ipm._run_git_cmd(["git", "-C", "/tmp/repo", "fetch", "origin", "main", "--quiet"], timeout=45, retry_delay=1.0)
        self.assertEqual(res.returncode, 0)
        self.assertEqual(attempts["fetch"], 2)
        sleep_mock.assert_called_once_with(1.0)

        # Persistent ref-lock and TimeoutExpired in local sync must record warnings gracefully without crashing run_monitor
        import tempfile
        with tempfile.TemporaryDirectory() as tmpdir:
            pf_dir = Path(tmpdir) / "pipeflare-site"
            l3_dir = Path(tmpdir) / "layer3labs"
            (pf_dir / ".git").mkdir(parents=True)
            (l3_dir / ".git").mkdir(parents=True)

            def fake_failing_git(cmd, **kwargs):
                if "config" in cmd:
                    return subprocess.CompletedProcess(cmd, 0, stdout="false\n", stderr="")
                if str(pf_dir) in cmd:
                    raise subprocess.TimeoutExpired(cmd=cmd, timeout=45)
                return subprocess.CompletedProcess(cmd, 1, stdout="", stderr="error: cannot lock ref 'refs/remotes/origin/main'")

            with mock.patch.object(
                ipm, "_discover_fleet_repos", return_value=[("jht243/pipeflare-site", "main"), ("jht243/layer3labs", "main")]
            ), mock.patch.object(
                ipm, "_local_scratch_root", side_effect=lambda r: pf_dir if "pipeflare" in r else l3_dir
            ), mock.patch.object(
                ipm.subprocess, "run", side_effect=fake_failing_git
            ), mock.patch.object(
                ipm.time, "sleep"
            ) as sleep_mock_ref, mock.patch.object(
                ipm, "_scan_repo_window", return_value=[]
            ), mock.patch.object(
                Path, "is_file", return_value=False
            ):
                report = ipm.run_monitor(hours=1.0, sync_local=True)

        sleep_mock_ref.assert_called_once_with(1.0)
        self.assertEqual(report["localCheckoutsSynced"], 0)
        self.assertEqual(len(report["localSyncWarnings"]), 2)
        self.assertTrue(any("cannot lock ref" in w for w in report["localSyncWarnings"]))
        self.assertTrue(any("git fetch failed (rc=124)" in w for w in report["localSyncWarnings"]))

    def test_extract_reviewer_notes_map_indexes_leaf_slug_without_overwriting_explicit_leaf(self):
        raw_ts = (
            "export const REVIEWER_NOTES = {\n"
            "  '/gift-exchange/dirty-santa-rules/': {\n"
            "    label: \"Publisher's Take\",\n"
            "    reviewedDate: 'December 5, 2026',\n"
            "    note: \"A 3-steal limit runs smoothly for 12 to 18 guests, but by turn 20 in an office party people forget which gift is frozen unless one host tracks steals live. Walk away from a single White Elephant circle above 25 people and split into two rooms.\",\n"
            "  },\n"
            "  '/buying/certificado-de-tradicion-y-libertad/': {\n"
            "    label: \"Editor's Note\",\n"
            "    reviewedDate: 'December 5, 2026',\n"
            "    note: \"Buyers lose Earnest Money deposits when they read an outdated CTL screenshot instead of pulling a fresh SNR PIN on signing morning. Walk away from any closing where an uncancelled embargo or hipoteca still appears on the live folio.\",\n"
            "  },\n"
            "  '/guides/shared-leaf/': {\n"
            "    label: \"Publisher's Take\",\n"
            "    note: \"Hub-route note that must never overwrite an explicit bare leaf entry declared later in the same map.\",\n"
            "  },\n"
            "  '/shared-leaf/': {\n"
            "    label: \"Publisher's Take\",\n"
            "    note: \"Explicit bare leaf note wins over multi-segment fallback via setdefault regardless of declaration order.\",\n"
            "  },\n"
            "};\n"
        )
        rn_map = ipm._extract_reviewer_notes_map(raw_ts)
        self.assertIn("/gift-exchange/dirty-santa-rules", rn_map)
        self.assertEqual(rn_map["/dirty-santa-rules"], rn_map["/gift-exchange/dirty-santa-rules"])
        self.assertIn("/buying/certificado-de-tradicion-y-libertad", rn_map)
        self.assertEqual(rn_map["/certificado-de-tradicion-y-libertad"], rn_map["/buying/certificado-de-tradicion-y-libertad"])
        self.assertIn("Explicit bare leaf note wins", rn_map["/shared-leaf"])

        dirty_santa_md = (
            "---\n"
            "title: Dirty Santa Rules\n"
            "---\n\n"
            "A 15-person Dirty Santa gift exchange takes 35 to 45 minutes under a 3-steal freeze rule with a $25 gift cap.\n\n"
            "## Worked Pacing & Steal Scenario Model\n\n"
            "In our internal scenario modeling across three standardized party sizes (10, 18, and 30 players), we calculated "
            "turn duration, steal cascades, and total game clock under 3-steal freeze vs uncapped progressive steal rules so hosts "
            "can pick the format that finishes before guests lose focus. Across 18 players at 90 seconds per unwrapped turn plus "
            "35 seconds per steal chain, a 3-steal cap bounds worst-case runtime to 48 minutes, whereas uncapped steals push a "
            "30-person circle past 105 minutes with repeated deadlocks on the top two gifts.\n\n"
            "| Scenario | Group Size | Steal Cap | Expected Runtime | Host Rule |\n"
            "| --- | --- | --- | --- | --- |\n"
            "| Scenario 1: Small Circle | 10 players | 3 steals | 24 min | Standard circle |\n"
            "| Scenario 2: Office Party | 18 players | 3 steals | 45 min | Enforce 60s timer |\n"
            "| Scenario 3: Large Crowd | 30 players | 2 steals | 72 min | Split into 2 rooms |\n\n"
            "## When to Walk Away (Counterexample)\n\n"
            "Walk away from a single Dirty Santa circle if your group exceeds 25 players or includes young kids who get upset "
            "when gifts are stolen; switch to two parallel 12-person circles or a wish-list Secret Santa draw instead.\n"
        )
        ev = {
            "route": "/dirty-santa-rules",
            "routine": "geo-autopilot",
            "usedInternalProof": True,
            "legitimateExemption": False,
        }
        with mock.patch.object(ipm, "_get_cached_repo_file", return_value=raw_ts):
            scored = ipm.evaluate_page_quality(ev, "jht243/partygamekit", page_text=dirty_santa_md)
        self.assertEqual(scored["qualityTier"], "strong")
        self.assertEqual(scored["qualitySignals"]["qualityScorePct"], 100)
        self.assertEqual(scored["qualityFlags"], [])

    def test_grading_standard_is_never_eased(self):
        """Owner rule 2026-12-09: never make grading easier. Improve the page, not the standard."""
        for txt in (
            "| Riddle | Answer |\n| --- | --- |\n| Reindeer | 8 years |\n| Elf | 12 months |\n",
            "We ran three scenarios on a balance.",
            "In our internal holiday party planning comparison, snacks won.",
            "The break-even rate is unknown.",
        ):
            self.assertFalse(ipm._has_substantive_internal_proof(txt)[0], txt)
        self.assertIsNone(ipm.COUNTEREXAMPLE_RE.search("Walk away from the per-quarter read if deliveries slip."))

    def test_resolves_directory_index_tsx_and_calculator_never_masks_signal1(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "src/pages/governance").mkdir(parents=True)
            (repo / "src/utils").mkdir(parents=True)
            (repo / "src/utils/reviewerNotes.ts").write_text(
                'export const REVIEWER_NOTES = {\n'
                '  "/governance": {\n'
                '    label: "Publisher\'s Take",\n'
                '    note: "Teams under 50 seats waste budget buying $42,000 enterprise suites before mapping shadow AI on corporate cards. Walk away from enterprise suites unless regulated client RFPs demand third-party attestation."\n'
                '  }\n'
                '};\n'
            )
            (repo / "src/pages/governance/index.tsx").write_text(
                "export default function GovernanceHub() {\n"
                "  return (\n"
                "    <main>\n"
                "      <p>63% of breached firms lacked AI governance, adding $670,000 in average shadow AI breach costs across 50 seats.</p>\n"
                "      <p>In our internal cost modeling, we modeled three scenarios across 25, 150, and 1,000 seats using published $15/1M and $42,000 rates. "
                + ("Modeled governance baseline detail covering vendor DPA gates and Purview meters. " * 22)
                + "</p>\n"
                "      <table><thead><tr><th>Stage</th><th>Cost</th></tr></thead>"
                "<tbody><tr><td>25 seats</td><td>$0</td></tr><tr><td>150 seats</td><td>$4,040.98</td></tr><tr><td>1,000 seats</td><td>$52,273.20</td></tr></tbody></table>\n"
                "      <p>Walk away if your team has under 50 seats and zero regulated data.</p>\n"
                "    </main>\n"
                "  );\n"
                "}\n"
            )
            resolved = ipm._resolve_page_text("jht243/layer3labs", "/governance", repo_root=repo)
            self.assertIn("63% of breached firms", resolved)
            ev = {"route": "/governance", "routine": "mindmap-pass", "usedInternalProof": False, "legitimateExemption": False}
            scored = ipm.evaluate_page_quality(ev, "jht243/layer3labs", repo_root=repo)
            self.assertEqual(scored["qualityTier"], "strong", scored)
            self.assertEqual(scored["qualitySignals"]["qualityScorePct"], 100, scored)
            self.assertEqual(scored["qualityFlags"], [])

        # Markdown page that meets the original wording standard
        dol_md = (
            "# DOL 401(k) Rule\n\n"
            "Alternatives inside target-date funds add 0.05 to 0.15 percentage points on a 5% to 15% sleeve.\n\n"
            "## Cost of Added Alternatives\n\n"
            "In our internal cost modeling, we modeled three scenarios on a $100,000 balance over 30 years. "
            "The break-even sleeve outperformance is 1.0 percentage point per year across all three scenarios. "
            + ("Calculated fee drag over 30 years at 7% gross return. " * 22)
            + "\n\n| Scenario | Sleeve | Extra Cost |\n| --- | ---: | ---: |\n| Scenario A | 5% | $50 |\n| Scenario B | 10% | $100 |\n| Scenario C | 15% | $150 |\n\n"
            "Walk away if your employer keeps an index-only lineup.\n"
        )
        has_p, p_types, _ = ipm._has_substantive_internal_proof(dol_md)
        self.assertTrue(has_p)
        self.assertIn("internal_cost_or_spec_modeling", p_types)
        self.assertTrue(ipm.COUNTEREXAMPLE_RE.search(dol_md))

        # Empty text with only interactive_tool_or_calculator logged must NOT pass Signal 1 fallback
        masked_ev = {
            "route": "/guides/missing-file",
            "routine": "mindmap-pass",
            "usedInternalProof": True,
            "proofTypesUsed": ["interactive_tool_or_calculator"],
            "legitimateExemption": False,
        }
        with mock.patch.object(ipm, "_resolve_page_text", return_value=""), mock.patch.object(ipm, "_get_repo_reviewer_notes", return_value=(True, {})):
            res_masked = ipm.evaluate_page_quality(masked_ev, "jht243/modernwallet")
        self.assertFalse(res_masked["usedInternalProof"])
        self.assertEqual(res_masked["qualityTier"], "empty")

    def _scan_one_commit(self, repo, files, file_texts):
        def fake_run(cmd, **kwargs):
            url = cmd[2] if len(cmd) > 2 else ""
            out = ""
            if "mindmap-gates.py" in url:
                out = "abc123"
            elif "/commits/" in url:
                out = json.dumps({"files": files})
            elif "/commits" in url:
                out = json.dumps([{
                    "sha": "a" * 40,
                    "commit": {"message": "Publish guides", "committer": {"date": "2026-12-15T09:00:00Z"}},
                }])
            return subprocess.CompletedProcess(cmd, 0 if out else 1, stdout=out, stderr="")

        graded = {}

        def fake_grade(ev, full_repo, page_text="", ref="main", **kwargs):
            graded[ev.get("route")] = page_text
            return dict(ev)

        with mock.patch.object(ipm, "_local_scratch_root", return_value=None), mock.patch.object(
            ipm, "_fetch_file_text_at_ref", return_value=""
        ), mock.patch.object(
            ipm, "_get_cached_repo_file", side_effect=lambda r, f, ref="main": file_texts.get(f, "")
        ), mock.patch.object(ipm.subprocess, "run", side_effect=fake_run), mock.patch.object(
            ipm, "evaluate_page_quality", side_effect=fake_grade
        ):
            ipm._scan_repo_window((repo, "main"), "2026-12-15T00:00:00Z")
        return graded

    def test_folder_index_pages_are_graded_under_their_own_routes(self):
        self.assertEqual(ipm._slug_for_content_file("content/compare/index.md"), "compare")
        self.assertEqual(ipm._slug_for_content_file("src/content/guides/foo/index.mdx"), "guides/foo")
        self.assertEqual(ipm._slug_for_content_file("src/content/guides/foo.md"), "foo")
        texts = {
            "content/compare/index.md": "Compare hub body.",
            "content/padel/index.md": "Padel page body.",
        }
        files = [
            {"filename": f, "status": "modified", "patch": "+" + ("plain added wording " * 20)} for f in texts
        ]
        graded = self._scan_one_commit("jht243/next-court", files, texts)
        self.assertEqual(graded, {"/compare": "Compare hub body.", "/padel": "Padel page body."})

    def test_planning_list_entry_is_graded_on_the_published_page(self):
        plan = json.dumps([{"hub": "trips", "slug": "real-guide", "title": "Real guide " * 30}], indent=1)
        files = [{
            "filename": "data/page-plan.json",
            "status": "modified",
            "patch": "\n".join("+" + ln for ln in plan.splitlines()),
        }]
        page = "src/content/guides/real-guide.md"
        graded = self._scan_one_commit(
            "jht243/colombia-concierge", files, {"data/page-plan.json": plan, page: "Published page body."}
        )
        self.assertEqual(graded, {"/real-guide": "Published page body."})
        # A listed page whose published text cannot be found is still graded, never dropped.
        graded = self._scan_one_commit("jht243/colombia-concierge", files, {"data/page-plan.json": plan})
        self.assertEqual(graded, {"/real-guide": plan})

    def test_orbitalintel_launch_constellation_guard_and_nested_ts_data_resolution(self):
        # 1. Commercial rocket /launch/ contract mentioning bare "constellation" must not demand consumer
        #    /tools/satellite-service-matcher, while /satellites/* still requires it and /launch/ payload still requires rideshare calculator.
        launch_txt = "Amazon signed a 70-launch contract on Relativity Terran R for its low-Earth-orbit constellation."
        passed_launch, tools_launch, _ = ipm._check_matching_calculator(
            "jht243/orbitalintel", "/launch/amazon-leo-terran-r-launch-contract", launch_txt
        )
        # Grading must not get easier: a bare "constellation" still demands the matcher on /launch/ (reword the page instead).
        self.assertFalse(passed_launch)
        self.assertIn("/tools/satellite-service-matcher", tools_launch)

        sat_txt = "TeraWave is a planned broadband satellite constellation targeting enterprise and consumer terminals."
        passed_sat, tools_sat, _ = ipm._check_matching_calculator(
            "jht243/orbitalintel", "/satellites/terawave-explained", sat_txt
        )
        self.assertFalse(passed_sat)
        self.assertIn("/tools/satellite-service-matcher", tools_sat)

        payload_txt = "Terran R carries 23,500 kg reusable payload mass to low Earth orbit for constellation deployment."
        passed_pay, tools_pay, _ = ipm._check_matching_calculator(
            "jht243/orbitalintel", "/launch/terran-r-explained", payload_txt
        )
        self.assertFalse(passed_pay)
        self.assertIn("/tools/rideshare-payload-fit-calculator", tools_pay)

        # 2. Nested TypeScript article modules under src/data/autocomplete-pass/ must resolve and match CONTENT_PATH_RE.
        self.assertTrue(
            ipm.CONTENT_PATH_RE.match("src/data/autocomplete-pass/service-robots__robotaxi-service-explained.ts")
        )
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / "src/data/autocomplete-pass").mkdir(parents=True)
            nested_file = repo / "src/data/autocomplete-pass/service-robots__robotaxi-service-explained.ts"
            nested_file.write_text(
                'const article = {\n'
                '  slug: "service-robots/robotaxi-service-explained",\n'
                '  seoTitle: "Robotaxi Service Explained",\n'
                '  summary: "Waymo runs 200,000+ weekly paid rides and Miami Cybercab launched at a $5 fare across 200+ cars.",\n'
                '  sections: [\n'
                '    {\n'
                '      heading: "Three Rider Scenarios",\n'
                '      body: ["We calculated fare and wait-time tradeoffs across three rider profiles using published $5 launch and 60% to 75% driver-pay figures. '
                + ("Published geofence and fleet-supply breakdown covering Miami, Phoenix, and San Francisco rideshare parity. " * 22)
                + 'When traditional rideshare is still the better fit: multi-stop airport or highway commutes outside the geofence."],\n'
                '      table: { columns: ["Profile", "Cost"], rows: [["Scenario 1", "$5"], ["Scenario 2", "15% lower"], ["Scenario 3", "20% higher"]] }\n'
                '    }\n'
                '  ]\n'
                '};\n'
                'export default article;\n'
            )
            (repo / "src/data/reviewer-notes.ts").write_text(
                'export const REVIEWER_NOTES = {\n'
                '  "/service-robots/robotaxi-service-explained/": {\n'
                '    label: "Publisher\'s Take",\n'
                '    note: "Promo launch fares draw riders in, but geofence borders still strand anyone heading to the airport or outer suburbs. Stick with human rideshare whenever your route crosses highway boundaries."\n'
                '  }\n'
                '};\n'
            )
            resolved = ipm._resolve_page_text(
                "jht243/the_bot_scout", "/service-robots/robotaxi-service-explained", repo_root=repo
            )
            self.assertIn("200,000+ weekly paid rides", resolved)
            ev = {
                "route": "/service-robots/robotaxi-service-explained",
                "routine": "x-trends-mindmap-auto",
                "usedInternalProof": True,
                "legitimateExemption": False,
            }
            scored = ipm.evaluate_page_quality(ev, "jht243/the_bot_scout", repo_root=repo)
            self.assertEqual(scored["qualityTier"], "strong", scored)
            self.assertEqual(scored["qualitySignals"]["qualityScorePct"], 100, scored)
            self.assertEqual(scored["qualityFlags"], [])

    def test_markdown_interface_model_and_scenario_table_recognized(self):
        mosa_md = (
            "---\n"
            'title: "Modular Open Systems Approach (MOSA) Explained"\n'
            'introText:\n'
            '  - "In our 24-part interface model, replacing one part touches 23 custom interfaces vs 1 standard (23x)."\n'
            "---\n\n"
            "## Modeled Interface Count\n\n"
            "In our internal interface-count model, we compared three architectures across component counts.\n\n"
            "| Scenario | Components (n) | Custom | Standard |\n"
            "|---|---|---|---|\n"
            "| **Scenario A** | 6 | 15 | 6 |\n"
            "| **Scenario B** | 12 | 66 | 12 |\n"
            "| **Scenario C** | 24 | 276 | 24 |\n\n"
            + ("Statutory interface verification and data rights tradeoff analysis. " * 22)
            + "\n\nWhen to walk away (counterexample): Skip when n = 3 components.\n"
        )
        notes = {
            "/defense/mosa-explained": (
                "Federal statute asks for MOSA to the maximum extent practicable, so always verify data rights before accepting open-architecture claims."
            )
        }
        ev = {"route": "/defense/mosa-explained", "routine": "podcast-pain-pass", "usedInternalProof": False, "legitimateExemption": False}
        with mock.patch.object(ipm, "_get_repo_reviewer_notes", return_value=(True, notes)):
            scored = ipm.evaluate_page_quality(ev, "jht243/orbitalintel", page_text=mosa_md)
        self.assertTrue(scored["usedInternalProof"], scored)
        self.assertEqual(scored["qualityTier"], "strong", scored)
        self.assertLess(scored["qualitySignals"]["signal3_aboveTheFold"]["firstProofOffsetPct"], 40.0)
        self.assertEqual(scored["qualityFlags"], [])

        # Plain Markdown spec table without internal modeling or scenarios must STILL fail Signal 1
        plain_md = (
            "# Plain Reference\n\n"
            "| Spec | Value |\n|---|---|\n| Limit | 10 |\n| Max | 20 |\n"
        )
        has_p, _, _ = ipm._has_substantive_internal_proof(plain_md)
        self.assertFalse(has_p)


if __name__ == "__main__":
    unittest.main()
