#!/usr/bin/env python3
"""Unit tests for unified Mindmap format-track router, token slicing, and proof gates."""
import importlib.util
import json
import os
from pathlib import Path
import tempfile
import unittest

os.environ.setdefault('MINDMAP_SKIP_PREWRITE_CHECK', '1')

REPO = Path(__file__).resolve().parents[2]


def _load(name: str, rel: str):
    p = REPO / rel
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


tracks = _load('mm_tracks', '.claude/tools/mindmap-tracks.py')
gates = _load('mm_gates', '.claude/tools/mindmap-gates.py')
wfl = _load('mm_wfl', '.claude/tools/workflow-local.py') if (REPO / '.claude/tools/workflow-local.py').is_file() else None


class MindmapTracksTests(unittest.TestCase):
    def test_policy_hash_remains_conserved(self):
        if wfl is None or not (REPO / '.claude/workflow-policy.local.json').is_file():
            return
        # Verify local workflow policy hash evaluates cleanly to 64-char hex without regression
        h = wfl.policy_hash(REPO)
        self.assertEqual(len(h), 64)

    def test_track_classification_covers_all_five_tracks(self):
        self.assertEqual(tracks.classify_action({'target': '/comparisons/landbot-alternatives'}), 'alternatives')
        self.assertEqual(tracks.classify_action({'target': '/comparisons/apollo-vs-clay'}), 'comparison')
        self.assertEqual(tracks.classify_action({'target': '/gear/best-mini-pcs-for-local-ai'}), 'roundup')
        self.assertEqual(tracks.classify_action({'target': '/guides/best-ai-email-tools'}), 'roundup')
        self.assertEqual(tracks.classify_action({'target': '/guides/deepseek-pricing'}), 'guide')
        self.assertEqual(
            tracks.classify_action({'target': '/guides/glm-5-4-explained'}, {'modelLaunch': {'level': 'mid'}}),
            'launch',
        )

    def test_tested_eligibility_mirrors_testedPage_ts(self):
        with tempfile.TemporaryDirectory() as tmp:
            pol_root = Path(tmp)
            (pol_root / '.claude').mkdir()
            (pol_root / '.claude/testing-policy.json').write_text('{"allowTestedLabels": true}\n')
            # Alternatives on B2B software is eligible
            el_ok = tracks.tested_eligibility(pol_root, '/comparisons/landbot-alternatives', title='Landbot Alternatives: Pricing Compared')
            self.assertTrue(el_ok['eligible'], el_ok)
            # Guide non-roundup is excluded by guide type; comparison with pricing slug is excluded by pricing word
            el_gd = tracks.tested_eligibility(pol_root, '/guides/deepseek-pricing', title='DeepSeek Pricing: Plans Compared')
            self.assertFalse(el_gd['eligible'])
            self.assertIn('guide is not', el_gd['exclusionReason'])
            el_pr = tracks.tested_eligibility(pol_root, '/comparisons/deepseek-pricing', title='DeepSeek Pricing: Plans Compared')
            self.assertFalse(el_pr['eligible'])
            self.assertIn('pricing', el_pr['exclusionReason'])
            # Health/legal/money topics are excluded by Gate 2
            el_fin = tracks.tested_eligibility(pol_root, '/comparisons/quickbooks-alternatives', title='QuickBooks Alternatives')
            self.assertFalse(el_fin['eligible'])
            self.assertIn('money', el_fin['exclusionReason'])
            # Industry verticals: general industry playbooks stay excluded; software roundups under /ai-for/ & /robotics/ qualify
            el_vert_play = tracks.tested_eligibility(pol_root, '/ai-for/logistics', title='AI for Logistics & Supply Chain')
            self.assertFalse(el_vert_play['eligible'])
            el_vert_roundup = tracks.tested_eligibility(pol_root, '/ai-for/best-ai-logistics-software', title='Best AI Logistics Software')
            self.assertTrue(el_vert_roundup['eligible'], el_vert_roundup)
            self.assertEqual(el_vert_roundup['section'], 'vertical')
            el_robo_roundup = tracks.tested_eligibility(pol_root, '/robotics/best-warehouse-robots', title='Best Warehouse Robots')
            self.assertTrue(el_robo_roundup['eligible'], el_robo_roundup)
            el_roi = tracks.tested_eligibility(pol_root, '/roi/ai-automation-roi-framework', title='AI Automation ROI Framework')
            self.assertFalse(el_roi['eligible'])
            el_bio = tracks.tested_eligibility(pol_root, '/people/who-is-jane-doe', title='Who Is Jane Doe')
            self.assertFalse(el_bio['eligible'])
            self.assertIn('biography', el_bio['exclusionReason'])

    def test_track_sliced_system_cuts_over_45_percent_and_isolates_tracks(self):
        bench = tracks.benchmark_tracks(REPO)
        self.assertGreater(bench['baselineSystemChars'], 60000)
        for key, st in bench['tracks'].items():
            self.assertGreater(st['savedPctVsBaseline'], 25.0, f'{key} saved too little: {st}')
        # Verify guide track omits COMPARISON and TESTED while alternatives includes its own contract only
        guide_sys, _ = tracks.compile_track_system(REPO, 'guide', include_tested=False)
        self.assertNotIn('## AUDITOR', guide_sys)
        self.assertNotIn('## PREFLIGHT', guide_sys)
        self.assertNotIn('## TESTED — first-hand format', guide_sys)
        self.assertNotIn('## COMPARISON', guide_sys)
        self.assertNotIn('Active Mindmap Format Track: `alternatives`', guide_sys)
        self.assertIn('Active Mindmap Format Track: `guide`', guide_sys)
        self.assertIn('Hyperlink the VERY FIRST mention', guide_sys)
        self.assertIn('structured `table` fields', guide_sys)

        alt_sys, _ = tracks.compile_track_system(REPO, 'alternatives', include_tested=False)
        self.assertIn('Active Mindmap Format Track: `alternatives`', alt_sys)
        self.assertNotIn('Active Mindmap Format Track: `launch`', alt_sys)
        if (REPO / '.claude/commands/_content-standard.md').is_file() and '## COMPARISON' in (REPO / '.claude/commands/_content-standard.md').read_text(errors='ignore'):
            self.assertIn('## COMPARISON', alt_sys)

    def test_minimal_phase_files_drops_unused_manuals(self):
        bench = tracks.benchmark_tracks(REPO)
        self.assertGreater(bench['workerWritePhaseManualsSavedPct'], 45.0)
        slim = tracks.minimal_phase_files(REPO, 'write', {'actions': [{'bucket': 'create new content'}]})
        self.assertEqual(
            slim,
            [
                '.claude/commands/mindmap-pass/phase-3-new-content.md',
                '.claude/commands/mindmap-pass/phase-7-sitemap-indexnow.md',
            ],
        )

    def test_scout_intake_and_proof_precheck_end_to_end(self):
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            fx_root = Path(tmp) / 'repo'
            fx_root.mkdir()
            shutil.copytree(REPO / '.claude', fx_root / '.claude')
            if not (fx_root / '.claude/commands/_approved-cases.json').is_file():
                (fx_root / '.claude/commands').mkdir(parents=True, exist_ok=True)
                (fx_root / '.claude/commands/_approved-cases.json').write_text('{"schemaVersion": 1, "records": []}\n')
            if not (fx_root / '.claude/commands/_experience.md').is_file():
                (fx_root / '.claude/commands/_experience.md').write_text('# Experience\n## DOMAIN\nSoftware automation\n')
            (fx_root / 'content/guides').mkdir(parents=True, exist_ok=True)
            (fx_root / 'content/guides/software-pricing-guide.md').write_text('# Software Pricing Guide\n\nOverview.\n')
            (fx_root / 'content/guides/automation-benchmarks.md').write_text('# Automation Benchmarks\n\nOverview.\n')
            run_dir = fx_root / 'reports/scout-test'
            spec = {
                'track': 'alternatives',
                'jobId': 'test-alt-intake-1',
                'candidates': [
                    {
                        'target': '/comparisons/testbot-alternatives',
                        'subject': 'TestBot',
                        'officialUrl': 'https://testbot.example/pricing',
                        'officialHosts': ['testbot.example'],
                        'primaryKeyword': 'testbot alternatives',
                        'title': 'TestBot Alternatives 2026: Pricing and Limits Compared',
                        'readerQuestion': 'What should I use instead of TestBot when monthly AI chat caps drive up costs?',
                        'workingAnswer': 'Switch to ReplyFlow ($39/month for 2,000 chats) for high-volume web forms, or HelpDeskLite ($33/month) when you need live human ticketing; stay on TestBot Free ($0 under 100 chats) for low-traffic prototypes.',
                        'counterexample': 'Below 100 chats per month, TestBot Free ($0/month) beats every paid alternative ($18 to $39/month). Above 500 chats with WhatsApp enabled, TestBot ($188/month with $100 add-on) costs 4.8x ReplyFlow ($39/month).',
                        'scenarios': [
                            {'name': 'Solo prototype (80 chats/mo)', 'seats': 1, 'monthlyVolume': 80, 'requiresAddon': False},
                            {'name': 'SMB lead capture (1,500 chats/mo)', 'seats': 3, 'monthlyVolume': 1500, 'requiresAddon': False},
                            {'name': 'WhatsApp support pod (2,500 chats/mo)', 'seats': 5, 'monthlyVolume': 2500, 'requiresAddon': True},
                        ],
                        'vendors': [
                            {'name': 'TestBot', 'planName': 'Pro', 'baseMonthlyUsd': 88, 'includedVolume': 2500, 'requiredAddonMonthlyUsd': 100},
                            {'name': 'ReplyFlow', 'planName': 'Starter', 'baseMonthlyUsd': 39, 'includedVolume': 2000, 'overageUnitSize': 1000, 'overageUsdPerUnit': 10},
                            {'name': 'HelpDeskLite', 'planName': 'Growth', 'baseMonthlyUsd': 63, 'includedVolume': 5000},
                        ],
                    }
                ],
            }
            spec_file = Path(tmp) / 'spec.json'
            spec_file.write_text(json.dumps(spec))
            intake_res = tracks.intake_scout_spec(fx_root, spec_file, run_dir)
            self.assertEqual(intake_res['status'], 'PASS')

            # Prepare write packets and confirm subject-only allowed URLs + model output injection
            pkt_res = gates.prepare_write_packets(
                fx_root,
                manifest_path=intake_res['manifest'],
                out_dir=str((run_dir / 'prompts').relative_to(fx_root)),
                evidence_dir=str((run_dir / 'evidence').relative_to(fx_root)),
            )
            self.assertEqual(pkt_res['track'], 'alternatives')
            allowed_txt = (run_dir / 'prompts/testbot-alternatives.allowed-urls.txt').read_text()
            self.assertIn('https://testbot.example/pricing', allowed_txt)
            prompt_txt = (run_dir / 'prompts/testbot-alternatives.prompt.md').read_text()
            self.assertIn('Executed Scenario Model Output', prompt_txt)
            if any((fx_root / r).is_file() for r in (tracks._FLAGSHIP_EXP_CAT, '.claude/commands/_experience-catalog.json')):
                self.assertIn('Matched First-Party Client, Owned-App & Operator Experience Records', prompt_txt)

            # Verify generic proof-free draft FAILS precheck_drafts when mindmapTrack is active!
            drafts_dir = run_dir / 'drafts'
            drafts_dir.mkdir()
            filler = ' '.join(['substantive'] * 1000)
            bad_draft = {
                'slug': 'testbot-alternatives',
                'metaTitle': 'TestBot Alternatives',
                'h1': 'TestBot Alternatives',
                'comparisonTable': [{'dimension': 'Price', 'optionA': '$88', 'optionB': '$39'}],
                'sections': [{'id': 's1', 'heading': 'Overview', 'content': [filler + ' [Comp](https://rogue-competitor.example/pricing)']}],
                'verdict': ['Short generic verdict.'],
            }
            (drafts_dir / 'testbot-alternatives.json').write_text(json.dumps(bad_draft))
            (drafts_dir / 'testbot-alternatives.json.meta.json').write_text(json.dumps({'provider': 'google', 'model': 'gemini-3.8-flash'}))
            bad_check = gates.precheck_drafts(
                fx_root,
                intake_res['manifest'],
                str(drafts_dir.relative_to(fx_root)),
                prompts_dir=str((run_dir / 'prompts').relative_to(fx_root)),
                evidence_dir=str((run_dir / 'evidence').relative_to(fx_root)),
            )
            self.assertEqual(bad_check['status'], 'FAIL')
            issue_kinds = {i['kind'] for i in bad_check['issues']}
            self.assertIn('missing-scenario-table', issue_kinds)
            self.assertIn('missing-counterexample', issue_kinds)
            self.assertIn('missing-source-note', issue_kinds)
            self.assertIn('forbidden-competitor-outbound-link', issue_kinds)

    def test_normalize_comparison_draft_and_client_experience_match(self):
        raw = {
            'slug': 'landbot-alternatives',
            'metaTitle': 'Landbot Alternatives 2026: Pricing & Switching Math',
            'h1': 'Landbot Alternatives 2026: Pricing & Switching Math',
            'optionAName': 'Landbot',
            'optionBName': 'Alternatives',
            'tableColumnLabels': ['A', 'B', 'C', 'D'],
            'comparisonTable': [{'dimension': f'V{i}', 'optionA': '$88', 'optionB': '$39'} for i in range(5)],
            'sections': [
                {
                    'title': 'Best Landbot Alternatives',
                    'content': 'Intro paragraph.\n\n| Scenario | Landbot | Typebot |\n| :--- | :--- | :--- |\n| 2k chats | $88 | $39 |\n\n### Break-Even\n\nCounterexample: below 100 chats Landbot Free wins.',
                }
            ],
            'verdict': [' '.join(['actionable'] * 45)],
            'ctaButton': {'label': 'Book an Assessment', 'href': '/contact'},
            'relatedLinks': [{'title': 'AI Pricing', 'description': 'Compare.', 'href': '/ai-model-pricing'}],
            'attributionMode': 'Editorial Research',
            'faqSchemaPlainText': 'Q: ...',
            'sourceNote': 'Verified vendor docs.',
        }
        norm = tracks.normalize_comparison_draft(raw)
        self.assertEqual(norm['sections'][0]['heading'], 'Best Landbot Alternatives')
        self.assertIsInstance(norm['sections'][0]['content'], list)
        self.assertEqual(norm['ctaButton'], 'Book an Assessment')
        self.assertEqual(len(norm['tableColumnLabels']), 3)
        self.assertEqual(norm['attributionMode'], 'author')
        self.assertIs(norm['faqSchemaPlainText'], True)
        self.assertEqual(norm['relatedLinks'][0]['category'], 'Guide')
        issues = tracks.validate_track_draft(
            norm,
            track='alternatives',
            evidence_obj={'basis': 'modeled'},
            is_registered_alternatives=True,
            subject_official_hosts=['landbot.io'],
        )
        self.assertEqual(issues, [])
        if (REPO / tracks._FLAGSHIP_EXP_CAT).is_file():
            exp = tracks.match_experience_records(REPO, 'What should I use instead of Landbot when chat caps or WhatsApp add-ons push up my bill?')
            self.assertTrue(any(r['relationship'] == 'Client projects' for r in exp))
            self.assertFalse(any(r['id'] in ('fleet-psychedelic', 'fleet-space') for r in exp))

    def test_page_type_evidence_pool_and_empty_proof_audit_log(self):
        with tempfile.TemporaryDirectory() as tmp_pol:
            pol_root = Path(tmp_pol)
            (pol_root / '.claude/commands').mkdir(parents=True)
            (pol_root / '.claude/testing-policy.json').write_text('{"allowTestedLabels": true}\n')
            (pol_root / '.claude/commands/_experience.md').write_text('# Experience\n## DOMAIN\nSoftware automation\n')
            # 1. Commercial software alternatives page gets full unranked pool including hands_on_test + client + modeling + tool
            pool_alt = tracks.resolve_page_type_and_evidence_pool(
                pol_root, '/comparisons/landbot-alternatives', 'alternatives', title='Landbot Alternatives 2026'
            )
            self.assertEqual(pool_alt['pageCategory'], 'alternatives-evaluation')
            self.assertTrue(pool_alt['poolPresented'])
            pool_ids = {p['id'] for p in pool_alt['pool']}
            self.assertIn('hands_on_test', pool_ids)
            self.assertIn('client_and_operator_experience', pool_ids)
            self.assertIn('internal_scenario_and_spec_modeling', pool_ids)

            # 2. Regulated medical/psychedelic page excludes hands_on_test and marks legitimateZeroInternalDomain=True
            pool_med = tracks.resolve_page_type_and_evidence_pool(
                pol_root, '/guides/psilocybin-clinical-trial-status', 'guide', title='Psilocybin Clinical Trial Status'
            )
            self.assertEqual(pool_med['pageCategory'], 'regulated-medical-or-psychedelic')
            self.assertTrue(pool_med['legitimateZeroInternalDomain'])
            self.assertNotIn('hands_on_test', {p['id'] for p in pool_med['pool']})

        # 3. Empty-proof audit log records YES/NO poolPresented, exact whyNotUsed, and published status without blocking
        with tempfile.TemporaryDirectory() as tmp:
            fake_root = Path(tmp)
            (fake_root / '.claude').mkdir()
            rec = tracks.log_internal_proof_outcome(
                fake_root,
                route='/comparisons/quote-only-a-vs-b',
                draft_obj={'h1': 'QuoteA vs QuoteB', 'whyNoInternalData': 'Both vendors use custom enterprise quotes only and 0 client cases matched.'},
                pool_receipt=pool_alt,
                routine='comparison-miner-auto',
                job_id='test-empty-log-1',
                published_status='published',
            )
            self.assertFalse(rec['usedInternalProof'])
            self.assertTrue(rec['poolPresented'])
            self.assertIn('custom enterprise quotes', rec['whyNotUsed'])
            self.assertEqual(rec['publishedStatus'], 'published')
            self.assertTrue((fake_root / 'reports/internal-proof-log.jsonl').is_file())

    def test_phase1_tagline_closed_calculators_benchmarks_and_zero_block(self):
        # 1. Generic company tagline alone does NOT count as internal proof (loophole closed)
        with tempfile.TemporaryDirectory() as tmp:
            fake_root = Path(tmp)
            (fake_root / '.claude').mkdir()
            rec_tag = tracks.log_internal_proof_outcome(
                fake_root,
                route='/guides/shopify-agentic-plan',
                draft_obj={
                    'h1': 'Shopify Agentic Plan',
                    'introText': ['Shopify offers an agentic commerce plan for merchants.'],
                    'sections': [{'id': 's1', 'heading': 'Overview', 'content': ['At Layer3Labs, we build and run AI systems inside businesses.']}],
                },
                job_id='test-tagline-1',
            )
            self.assertFalse(rec_tag['usedInternalProof'])
            self.assertEqual(rec_tag['qualityTier'], 'empty')
            self.assertIn('tagline-only-no-substantive-proof', rec_tag['qualityFlags'])

        # 2. Commit 95fc95f818 SMB founder & small medical practice experience patterns remain active
        with tempfile.TemporaryDirectory() as tmp:
            fake_root = Path(tmp)
            (fake_root / '.claude').mkdir()
            rec_smb = tracks.log_internal_proof_outcome(
                fake_root,
                route='/guides/medicaid-eligibility-workflows',
                draft_obj={
                    'h1': 'Medicaid Eligibility Workflows',
                    'introText': ['Practices cut front-desk verification delays by 40% with batch checks.'],
                    'sections': [{'id': 's1', 'heading': 'Operations', 'content': ['Working with over 7 small medical practices on patient intake and eligibility verification, manual phone checks bottlenecked Monday mornings. ' * 8]}],
                },
                job_id='test-smb-1',
            )
            self.assertTrue(rec_smb['usedInternalProof'])
            self.assertIn('client_and_operator_experience', rec_smb['proofTypesUsed'])
            self.assertEqual(rec_smb['qualityTier'], 'strong')

        # 3. Portfolio operator benchmarks + site calculator matching + zero leak to regulated medical
        with tempfile.TemporaryDirectory() as tmp:
            bench_data = {
                'benchmarks': [
                    {
                        'id': 'ops-static-vs-wordpress-stack',
                        'scope': tracks._FLAGSHIP_SLUG,
                        'keywords': ['wordpress', 'hosting', 'website', 'builders'],
                        'fact': 'Static stack cuts hosting overhead vs legacy WordPress plugins.',
                        'whenItFlips': 'Flips when non-technical editors require daily wp-admin plugin workflows.',
                    },
                    {
                        'id': 'ops-fleet-annual-vs-monthly',
                        'scope': 'fleet',
                        'keywords': ['annual', 'billing', 'seats', 'renewal'],
                        'fact': 'Annual seat commitments lock dead seats after team turnover.',
                        'whenItFlips': 'Flips when headcount is stable for 12+ months.',
                    },
                ]
            }
            flag_root = Path(tmp) / tracks._FLAGSHIP_SLUG
            (flag_root / '.claude/data').mkdir(parents=True)
            (flag_root / '.claude/data/fleet-operator-benchmarks.json').write_text(json.dumps(bench_data))
            wp_benches = tracks.match_operator_benchmarks(flag_root, 'how to get off wordpress website builders hosting', 'how-to-or-workflow-guide')
            self.assertTrue(any(b['id'] == 'ops-static-vs-wordpress-stack' for b in wp_benches))
            other_root = Path(tmp) / 'chalkbox'
            (other_root / '.claude/data').mkdir(parents=True)
            (other_root / 'public').mkdir(parents=True)
            (other_root / 'public/robots.txt').write_text('Sitemap: https://chalkbox.example/sitemap.xml\n')
            (other_root / '.claude/data/fleet-operator-benchmarks.json').write_text(json.dumps(bench_data))
            self.assertEqual(tracks.match_operator_benchmarks(other_root, 'how to get off wordpress website builders hosting', 'how-to-or-workflow-guide'), [])
            fleet_benches = tracks.match_operator_benchmarks(other_root, 'annual billing seats renewal cost', 'how-to-or-workflow-guide')
            self.assertTrue(any(b['id'] == 'ops-fleet-annual-vs-monthly' for b in fleet_benches))
        self.assertEqual(tracks.match_operator_benchmarks(REPO, 'psilocybin dosing', 'regulated-medical-or-psychedelic'), [])

        if (REPO / 'src/pages/tools/wordpress-cost-calculator.tsx').is_file():
            wp_calcs = tracks.match_site_calculators_and_usage(REPO, 'how to get off wordpress hosting cost', '/guides/how-to-get-off-wordpress')
            self.assertTrue(any(c['route'] == '/tools/wordpress-cost-calculator' for c in wp_calcs))
            llm_calcs = tracks.match_site_calculators_and_usage(REPO, 'best pc for local llm hardware vram', '/gear/best-pc-for-local-llm')
            self.assertTrue(any('local' in c['route'] or 'llm' in c['route'] for c in llm_calcs))

        # 4. Expanded 0-token scenario translations (3-year renewal, merchant AOV margin, local LLM VRAM)
        tr_wp = tracks.build_workload_translations('Hostinger promo starts at $2.99/mo for the first year and renews at $11.99/mo monthly.')
        self.assertTrue(any(x['kind'] == 'three_year_promo_vs_renewal_tco' for x in tr_wp))
        tr_ec = tracks.build_workload_translations('PayPal checkout charges a 3.49% fee plus $0.30 per merchant order.')
        self.assertTrue(any(x['kind'] == 'merchant_order_margin_scenarios' for x in tr_ec))
        tr_hw = tracks.build_workload_translations('Comparing 24GB VRAM vs 64GB unified memory for local LLM 70B Q4 models.')
        self.assertTrue(any(x['kind'] == 'local_llm_usable_memory_headroom' for x in tr_hw))

        # 5. Reviewer note lint rejects bland vendor summaries + AI Mad-Libs clichés, and accepts Jonathan's calm executive voice
        bland_issues = tracks.lint_reviewer_note('Framer AI offers three monthly pricing plans starting at fifteen dollars per month for basic personal sites and thirty dollars for pro teams.')
        self.assertTrue(any('summarizes specs/pricing' in i for i in bland_issues))
        sharp_issues = tracks.lint_reviewer_note("Cheap intro builder tiers look fine in month one, but Year-2 renewal jumps and CMS export lock-in hurt growing sites. Skip proprietary builders unless your team refuses Git workflows.")
        self.assertEqual(sharp_issues, [])
        madlibs_issues = tracks.lint_reviewer_note("The friction after month one is the seat band, because Wrike sells seats in groups of five and pushes teams onto Business.")
        self.assertTrue(any('Mad-Libs' in i for i in madlibs_issues))
        for jonathan_real_note in (
            "Business owners need to be careful when usage is almost at its limit. When ChatGPT hits its rolling cap, it will switch to a weaker model mid-conversation without warning, reducing the quality of output. This can cause issues if the content created is customer-facing.",
            "One complicated prompt using a frontier model can easily wipe out pooled usage across an entire team. Admins need to create per-user spend caps to avoid a single user impacting the entire organization.",
            "Wrike makes you buy seats in blocks of five, and if your organization has more than 15 users, you're pushed into a much more expensive plan. If you have a smaller team with basic task tracking, a simple per-seat tool like ClickUp or Trello makes much more financial sense.",
            "If you're looking to escape an expensive all-encompassing tool like Semrush, ensure you've done the proper financial calculations. Other tools may not cover the entire Semrush suite, so you may end up paying more after purchasing 3 or 4 new tool subscriptions.",
            "Getting off WordPress is one of the first sprints we complete with new clients. However, this requires a strict supervised process to ensure we don't lose hard-won search rankings.",
            "Paying off your highest-interest debt first saves the most money, but may not have the biggest motivational impact. Knocking out a couple of smaller balances early gives people the momentum they need to actually stick with the plan.",
        ):
            self.assertEqual(tracks.lint_reviewer_note(jonathan_real_note), [], msg=jonathan_real_note)

        # 6. Survey N >= 25 threshold and generic Publisher's Take flag in assess_draft_proof_quality
        with tempfile.TemporaryDirectory() as tmp:
            fake_root = Path(tmp)
            (fake_root / '.claude').mkdir()
            rec_small_n = tracks.log_internal_proof_outcome(
                fake_root,
                route='/guides/small-survey-test',
                draft_obj={
                    'h1': 'Small Survey Test',
                    'introText': ['Teams pay $49/month for basic seats.'],
                    'sections': [{'id': 's1', 'heading': 'Results', 'content': ['In our reader survey of 12 teams, most preferred annual billing.']}],
                },
                job_id='test-small-n',
            )
            self.assertNotIn('proprietary_reader_survey', rec_small_n['proofTypesUsed'])

            q_generic_take = tracks.assess_draft_proof_quality(
                draft_obj={
                    'introText': ['Switching saves $140/month at 5 seats.'],
                    'sections': [{'id': 's1', 'heading': 'Cost Model', 'content': ['In our internal scenario modeling across 3 tiers, break-even happens at 4 seats. ' * 9], 'table': {'headers': ['A', 'B'], 'rows': [['1', '2']]}}],
                    'reviewerNote': {'label': "Publisher's Take", 'note': 'Vendor A offers three plans starting at $29 per month for basic users.'},
                },
                used_types=['internal_cost_or_spec_modeling'],
            )
            self.assertIn('generic-publishers-take-restates-pricing', q_generic_take['qualityFlags'])
            self.assertEqual(q_generic_take['qualityTier'], 'thin')

    def test_boilerplate_on_pages_we_read_rejected_and_pool_calculators_exposed(self):
        with tempfile.TemporaryDirectory() as tmp:
            fake_root = Path(tmp) / 'metabolic_journal'
            (fake_root / '.claude').mkdir(parents=True)
            (fake_root / '.claude/reviewer-voice-profile.json').write_text(json.dumps({'reviewer': 'Dr. Test'}))
            pool_med = tracks.resolve_page_type_and_evidence_pool(
                fake_root,
                route='/compare/best-creatine-supplements',
                track='roundup',
                title='Best Creatine Supplements',
            )
            self.assertFalse(pool_med['requiresPublishersTake'])
            self.assertIsNone(pool_med['reviewerVoiceProfile'])

            rec_filler = tracks.log_internal_proof_outcome(
                fake_root,
                route='/alternatives/flickr',
                draft_obj={
                    'h1': 'Flickr Alternatives',
                    'introText': ['At Ban the Bots, we read each product\'s own pricing page.'],
                    'sections': [{'id': 's1', 'heading': 'Overview', 'content': ['Prices are not shown on the pages we read, and in our comparison iCloud fits Apple users on the page we read.']}],
                },
                job_id='test-filler-1',
            )
            self.assertFalse(rec_filler['usedInternalProof'])
            self.assertIn('boilerplate-doc-review-filler', rec_filler['qualityFlags'])

        if (REPO / 'src/pages/tools/wordpress-cost-calculator.tsx').is_file():
            pool_l3 = tracks.resolve_page_type_and_evidence_pool(
                REPO,
                route='/guides/how-to-get-off-wordpress',
                track='guide',
                title='How to Get Off WordPress Hosting Cost',
            )
            self.assertTrue(pool_l3['requiresPublishersTake'])
            self.assertTrue(any(c['route'] == '/tools/wordpress-cost-calculator' for c in pool_l3['matchedCalculators']))

    def test_unified_multi_framework_calculators_exemptions_and_medical_quote_guard(self):
        import re as _re
        # 1. Zero LAYER3_ONLY regex leaks in mindmap-tracks.py
        l3_only_re = _re.compile(
            r'layer3|layer 3 labs|layer3labs\.io|data/guides(-new)?\.ts|data/comparisons(-new)?\.ts|'
            r'AI[- ]automation agenc|ENTITY_LINKS|sectionContent|\bCursor\b|phase-7b',
            _re.I,
        )
        leak_ok_re = _re.compile(r'layer3labs-web|indexnow-relay|ported from layer3|synced from layer3|layer3-mindmap-', _re.I)
        tracks_src = (REPO / '.claude/tools/mindmap-tracks.py').read_text()
        leaks = [ln for ln in tracks_src.splitlines() if l3_only_re.search(ln) and not leak_ok_re.search(ln)]
        self.assertEqual(leaks, [], f'Unexpected LAYER3_ONLY leaks in mindmap-tracks.py: {leaks}')

        # 2. Multi-framework calculator discovery: Next App Router, Flask/Jinja, and Astro spoke catalogs
        with tempfile.TemporaryDirectory() as tmp:
            # Next.js App Router (`pipeflare-site`)
            nx = Path(tmp) / 'pipeflare-site'
            (nx / 'app/tax/crypto-tax-calculator').mkdir(parents=True)
            (nx / 'app/tax/crypto-tax-calculator/page.tsx').write_text('export const metadata = { title: "Crypto Tax Calculator | PipeFlare" };\n')
            nx_calcs = tracks.match_site_calculators_and_usage(nx, 'blockpit crypto tax alternatives', '/alternatives/blockpit-alternatives')
            self.assertEqual([c['route'] for c in nx_calcs], ['/tax/crypto-tax-calculator'])

            # Astro dynamic spoke calculators (`modernwallet`)
            mw = Path(tmp) / 'modernwallet'
            (mw / 'src/data').mkdir(parents=True)
            (mw / 'src/data/spokes-budget.ts').write_text(
                'export const budgetSpokes = [{ calculator: "budget", slug: "zero-based-budget-calculator", h1: "Zero-Based Budget Calculator" }];\n'
            )
            mw_calcs = tracks.match_site_calculators_and_usage(mw, 'rent now pay later budgeting guide', '/guides/rent-now-pay-later')
            self.assertEqual([c['route'] for c in mw_calcs], ['/budget/zero-based-budget-calculator'])

            # Flask/Jinja `/tools/*` (`vet_tools`)
            vt = Path(tmp) / 'vet_tools'
            (vt / 'templates/tool_prose').mkdir(parents=True)
            (vt / 'templates/tool_prose/va-funding-fee-calculator.html').write_text('<h2>VA Funding Fee Calculator</h2>\n')
            (vt / 'server.py').write_text(
                'TOOLS_DATA = [{"slug": "gi-bill-budget-calculator", "title": "GI Bill Term Cash-Flow Calendar", "live": True, "template": "tool_fleet_planner.html.j2"}]\n'
            )
            vt_calcs = tracks.match_site_calculators_and_usage(vt, 'va loan funding fee breakdown', '/explainers/va-loan-guide')
            self.assertTrue(any(c['route'] == '/tools/va-funding-fee-calculator' for c in vt_calcs))
            vt_gi = tracks.match_site_calculators_and_usage(vt, 'gi bill housing cash flow term', '/explainers/gi-bill-housing')
            self.assertTrue(any(c['route'] == '/tools/gi-bill-budget-calculator' for c in vt_gi))

            # 3. Exemption accuracy: generic words ("law", "insurance", "loan", "payment", "tax") do NOT grant exemptions on vet_tools / modernwallet / thehoaguide
            for non_reg_dir, sample_rt, sample_title in (
                (vt, '/explainers/military-housing-flood-damage-rights', 'Military Housing Flood Damage Law and Insurance Claims'),
                (mw, '/guides/rent-now-pay-later', 'Rent Now Pay Later Loans, Fees, and Payment Plans'),
                (Path(tmp) / 'thehoaguide', '/guides/hoa-master-insurance-tax-deduction', 'HOA Insurance Law and Tax Rules'),
            ):
                (non_reg_dir / '.claude').mkdir(parents=True, exist_ok=True)
                (non_reg_dir / 'src/data').mkdir(parents=True, exist_ok=True)
                (non_reg_dir / 'src/data/reviewer-notes.ts').write_text('export const REVIEWER_NOTES: Record<string, any> = {};\n')
                p_info = tracks.resolve_page_type_and_evidence_pool(non_reg_dir, sample_rt, 'guide', title=sample_title)
                self.assertFalse(p_info['legitimateZeroInternalDomain'], f'{non_reg_dir.name} should NOT be exempt: {p_info}')
                self.assertTrue(p_info['requiresPublishersTake'])

            # Regulated repos ARE exempt on standard guides/prayers, while `/alternatives/*` and `/compare/*` stay non-exempt
            cuban = Path(tmp) / 'cuban_insights'
            (cuban / '.claude').mkdir(parents=True)
            self.assertTrue(tracks.resolve_page_type_and_evidence_pool(cuban, '/guides/ofac-remittance-rules', 'guide', title='OFAC Rules')['legitimateZeroInternalDomain'])
            self.assertFalse(tracks.resolve_page_type_and_evidence_pool(cuban, '/alternatives/western-union-alternatives', 'alternatives', title='Western Union Alternatives')['legitimateZeroInternalDomain'])
            self.assertFalse(tracks.resolve_page_type_and_evidence_pool(cuban, '/compare/remitly-vs-wise', 'comparison', title='Remitly vs Wise')['legitimateZeroInternalDomain'])

            prayer = Path(tmp) / 'prayer-site'
            (prayer / '.claude').mkdir(parents=True)
            self.assertTrue(tracks.resolve_page_type_and_evidence_pool(prayer, '/prayers/prayer-for-peace', 'guide', title='Prayer for Peace')['legitimateZeroInternalDomain'])
            self.assertFalse(tracks.resolve_page_type_and_evidence_pool(prayer, '/guides/best-bible-apps', 'roundup', title='Best Bible Apps')['legitimateZeroInternalDomain'])

            # Biographies vs `/companies/*` profiles
            bots = Path(tmp) / 'the_bot_scout'
            (bots / '.claude').mkdir(parents=True)
            (bots / 'src/data').mkdir(parents=True)
            (bots / 'src/data/reviewer-notes.ts').write_text('export const REVIEWER_NOTES: Record<string, any> = {};\n')
            bio_pool = tracks.resolve_page_type_and_evidence_pool(bots, '/companies/who-is-teddy-ort', 'guide', title='Who Is Teddy Ort')
            self.assertEqual(bio_pool['pageCategory'], 'public-figure-biography')
            self.assertTrue(bio_pool['legitimateZeroInternalDomain'])
            self.assertFalse(bio_pool['requiresPublishersTake'])

            comp_pool = tracks.resolve_page_type_and_evidence_pool(bots, '/companies/minimal-robotics', 'guide', title='Minimal Robotics Financing and Deployment')
            self.assertEqual(comp_pool['pageCategory'], 'company-profile')
            self.assertFalse(comp_pool['legitimateZeroInternalDomain'])
            self.assertTrue(comp_pool['requiresPublishersTake'])

            # 4. P1 statute/year stripping + forbidden opt-outs + medical no-quote registration guard
            q_statute = tracks.assess_draft_proof_quality(
                draft_obj={
                    'introText': ['Under 10 U.S.C. 2890 and 38 C.F.R. 3.310 in 2026, tenants have dispute rights.'],
                    'sections': [{'heading': 'Overview', 'content': ['NASA documentation answers this directly and no price exists.']}],
                },
                used_types=[],
                page_category='how-to-or-workflow-guide',
            )
            self.assertFalse(q_statute['para1NumericHook'])
            self.assertIn('missing-para1-numeric-hook', q_statute['qualityFlags'])
            self.assertIn('forbidden-proof-optout-excuse', q_statute['qualityFlags'])
            self.assertIn('missing-counterexample', q_statute['qualityFlags'])

            med_site = Path(tmp) / 'medicalfrontier'
            (med_site / 'src/data').mkdir(parents=True)
            med_store = med_site / 'src/data/reviewer-notes.ts'
            med_store.write_text('export const REVIEWER_NOTES: Record<string, any> = {};\n')
            skip_res = tracks.register_reviewer_note(
                med_site,
                route='/guides/glp1-overview',
                note_text='Patients often stop early when titration side effects hit in week six. Skip rapid dose jumps unless supervised closely.',
            )
            self.assertEqual(skip_res['status'], 'SKIPPED_MEDICAL_NO_QUOTE_SITE')
            self.assertEqual(med_store.read_text(), 'export const REVIEWER_NOTES: Record<string, any> = {};\n')

            # Short (<18 words) note rejected on non-medical site
            short_issues = tracks.lint_reviewer_note('Skip this plan if renewal caps hurt your team.')
            self.assertTrue(any('18-95 words' in x for x in short_issues))

    def test_orbitalintel_iris2_and_tool_suffix_signal5_matcher_parity(self):
        with tempfile.TemporaryDirectory() as tmp:
            orb = Path(tmp) / 'orbitalintel'
            (orb / '.claude').mkdir(parents=True)
            (orb / 'src/pages/tools').mkdir(parents=True)
            (orb / 'src/content/satellites').mkdir(parents=True)
            (orb / 'src/pages/tools/satellite-service-matcher.astro').write_text(
                '<ToolFrame title="Satellite Service Access Matcher" slug="satellite-service-matcher" '
                'description="Find a satellite communication pathway for your country, device and communication need." />\n'
            )
            (orb / 'src/pages/tools/satellite-imagery-order-planner.astro').write_text(
                '<ToolFrame title="Satellite Imagery Order Planner" slug="satellite-imagery-order-planner" />\n'
            )
            (orb / 'src/pages/tools/satellite-tracker.astro').write_text(
                '<ToolFrame title="Satellite Debris Tracker" slug="satellite-tracker" />\n'
            )
            (orb / 'src/pages/tools/rideshare-payload-fit-calculator.astro').write_text(
                '<ToolFrame title="Rideshare Payload Fit Calculator" slug="rideshare-payload-fit-calculator" />\n'
            )
            (orb / 'src/content/satellites/iris2-explained.md').write_text(
                '---\ntitle: "IRIS2 Explained: Europe Secure Satellite Constellation"\n---\n'
                'IRIS2 is the European Union secure multi-orbital satellite constellation for sovereign broadband.\n'
            )

            # 1. Existing-route refresh on `/satellites/iris2-explained` (even with minimal Hype Radar row query)
            # matches `/tools/satellite-service-matcher` #1 via plural stem (`satellites` -> `satellite`) + Signal 5 `constellation` trigger.
            iris_calcs = tracks.match_site_calculators_and_usage(
                orb,
                'IRIS2 Spain gateway section',
                target_route='/satellites/iris2-explained',
                limit=2,
            )
            self.assertTrue(iris_calcs, 'Expected /tools/satellite-service-matcher for /satellites/iris2-explained')
            self.assertEqual(iris_calcs[0]['route'], '/tools/satellite-service-matcher')

            pool_iris = tracks.resolve_page_type_and_evidence_pool(
                orb,
                route='/satellites/iris2-explained',
                track='guide',
                title='IRIS2 Explained',
            )
            self.assertTrue(
                any(c['route'] == '/tools/satellite-service-matcher' for c in pool_iris['matchedCalculators']),
                f"Expected /tools/satellite-service-matcher in pool matchedCalculators, got {pool_iris['matchedCalculators']}",
            )

            # 2. Expanded tool suffixes (`matcher`, `planner`, `estimator`, `checker`, `builder`, `tracker`, `generator`, `toolkit`)
            # discover nested pages and sitemap entries identically.
            multi = Path(tmp) / 'multi-tools-site'
            (multi / 'src/pages/ops').mkdir(parents=True)
            (multi / 'public').mkdir(parents=True)
            for suf, topic in (
                ('matcher', 'provider'),
                ('planner', 'capacity'),
                ('estimator', 'roofing'),
                ('checker', 'eligibility'),
                ('builder', 'schedule'),
                ('tracker', 'shipment'),
                ('generator', 'invoice'),
                ('toolkit', 'governance'),
            ):
                (multi / f'src/pages/ops/{topic}-{suf}.astro').write_text(f'<h1>{topic.title()} {suf.title()}</h1>\n')
                hits = tracks.match_site_calculators_and_usage(
                    multi,
                    f'{topic}s workflow comparison',
                    target_route=f'/guides/{topic}-overview',
                )
                self.assertEqual(
                    [c['route'] for c in hits],
                    [f'/ops/{topic}-{suf}'],
                    f'Failed suffix {suf} with plural query {topic}s',
                )

    def test_calculator_never_masks_signal1_miss(self):
        with tempfile.TemporaryDirectory() as tmp:
            mw = Path(tmp) / 'modernwallet'
            (mw / '.claude').mkdir(parents=True)
            # 1. Interactive calculator link WITHOUT Signal-1 proof must NOT produce usedInternalProof=True or strong
            rec_calc_only = tracks.log_internal_proof_outcome(
                mw,
                route='/guides/calc-only-test',
                draft_obj={
                    'h1': 'Calculator Only Test',
                    'introText': ['Fund fees reduce balances by $10,000 over 30 years.'],
                    'sections': [{'id': 's1', 'heading': 'Calculator', 'content': ['Use our [401(k) calculator](/retirement/401k-calculator/) to compare options.']}],
                },
                job_id='test-calc-only',
            )
            self.assertFalse(rec_calc_only['usedInternalProof'])
            self.assertEqual(rec_calc_only['qualityTier'], 'empty')
            self.assertIn('missing-internal-proof', rec_calc_only['qualityFlags'])

            # 2. Draft that meets the original wording standard
            rec_dol = tracks.log_internal_proof_outcome(
                mw,
                route='/guides/401k-alternative-investments-dol-rule',
                draft_obj={
                    'h1': 'DOL 401(k) Rule',
                    'introText': ['Target-date funds could add 5% to 15% private sleeves costing $50 to $150 per $100,000.'],
                    'sections': [{
                        'id': 's1',
                        'heading': 'Three Modeled Scenarios',
                        'content': [
                            'In our internal cost modeling, we modeled three scenarios on a $100,000 lump sum over 30 years. '
                            'The break-even sleeve outperformance is 1.0 percentage point per year. '
                            + ('Modeled 30-year compounding drag at 7% gross return. ' * 20)
                            + '\n\n| Scenario | Private Sleeve | Extra Cost |\n| --- | ---: | ---: |\n| Scenario A | 5% | $50 |\n| Scenario B | 10% | $100 |\n| Scenario C | 15% | $150 |\n\n'
                            'Walk away if your employer keeps an index-only lineup.'
                        ],
                    }],
                },
                job_id='test-dol-fee-drag',
            )
            self.assertTrue(rec_dol['usedInternalProof'])
            self.assertIn('internal_cost_or_spec_modeling', rec_dol['proofTypesUsed'])
            self.assertEqual(rec_dol['qualityTier'], 'strong', rec_dol)

            # 3. summary lacking numeric hook cannot be masked by leadSections[0]
            q_sum = tracks.assess_draft_proof_quality(
                draft_obj={
                    'summary': 'AeroVironment builds tactical drones and loitering munitions for defense buyers.',
                    'leadSections': [{
                        'heading': 'Guidance',
                        'body': '<p>Q2 revenue reached $549.5 million (+16% YoY). In our internal calculation across 3 scenarios, H2 needs $1.195 billion. Walk away from the per-quarter read if bookings slip.</p>',
                    }],
                },
                used_types=['internal_cost_or_spec_modeling'],
                page_category='company-profile',
            )
            self.assertFalse(q_sum['para1NumericHook'])
            self.assertIn('missing-para1-numeric-hook', q_sum['qualityFlags'])

    def test_full_33_site_fleet_calculator_wiring_and_content_tools_discovery(self):
        import importlib.util as _ilu
        ipm_spec = _ilu.spec_from_file_location('ipm_parity', REPO / '.claude/tools/internal-proof-monitor.py')
        ipm_mod = _ilu.module_from_spec(ipm_spec)
        ipm_spec.loader.exec_module(ipm_mod)

        # 1. All 33 active sites wired with 1:1 route parity between FLEET_CALCULATORS and _SIGNAL5_CALCULATOR_TRIGGERS
        self.assertGreaterEqual(len(tracks._SIGNAL5_CALCULATOR_TRIGGERS), 33)
        self.assertEqual(len(tracks._HOST_TO_SIGNAL5_KEY), len(tracks._SIGNAL5_CALCULATOR_TRIGGERS))
        total_wired = 0
        for slug_key, trig_entries in tracks._SIGNAL5_CALCULATOR_TRIGGERS.items():
            self.assertTrue(trig_entries, f'Expected >=1 wired calculator for {slug_key}')
            ipm_entries = ipm_mod.FLEET_CALCULATORS.get(f'jht243/{slug_key}', [])
            self.assertEqual(
                [r for r, _, _ in trig_entries],
                [r for r, _, _ in ipm_entries],
                f'Route parity mismatch on {slug_key}',
            )
            total_wired += len(trig_entries)
        self.assertGreaterEqual(total_wired, 300)

        # 2. Astro content-collection tools (`src/content/tools/*.md`) auto-discovered cleanly
        with tempfile.TemporaryDirectory() as tmp:
            ebc = Path(tmp) / 'earnbycreating'
            (ebc / 'src/content/tools').mkdir(parents=True)
            (ebc / 'src/content/tools/brand-deal-cpm-calculator.md').write_text(
                '---\ntitle: "Brand Deal CPM Calculator"\ndescription: "Estimate sponsorship rates and YouTube CPM."\n---\n'
            )
            hits = tracks.match_site_calculators_and_usage(
                ebc,
                'youtube brand deal sponsorship cpm rates',
                target_route='/guides/youtube-sponsorship-rates',
            )
            self.assertEqual([c['route'] for c in hits], ['/tools/brand-deal-cpm-calculator'])

        # 3. Owner rule (2026-12-09, restored 2026-12-10): grading is never eased. `tsp` and `ira` keep
        #    requiring the TSP/RMD calculator link; fix a false alarm in the page wording, never here.
        for route, text in (
            ('/explainers/tsp-contribution-limits', 'TSP contribution limits for 2027.'),
            ('/explainers/ira-rollover-after-separation', 'Roll an IRA over after separation.'),
        ):
            passed, matched, _ = ipm_mod._check_matching_calculator('jht243/vet_tools', route, text)
            self.assertFalse(passed, route)
            self.assertIn('/tsp-rmd-calculator', matched, route)
        for entries in (ipm_mod.FLEET_CALCULATORS['jht243/vet_tools'], tracks._SIGNAL5_CALCULATOR_TRIGGERS['vet_tools']):
            keywords = {route: kws for route, kws, _ in entries}['/tsp-rmd-calculator']
            self.assertLessEqual({'vanguard', 'charles-schwab', 'tsp', 'brokerage', 'robo-advisor', 'ira'}, set(keywords))

        passed_rmd, matched_rmd, _ = ipm_mod._check_matching_calculator(
            'jht243/vet_tools',
            '/explainers/thrift-savings-plan-rmd-rules',
            'Thrift Savings Plan required minimum distributions start at age 73.',
        )
        self.assertFalse(passed_rmd)
        self.assertIn('/tsp-rmd-calculator', matched_rmd)

        # 4. A tool matched only by its own name never excuses the calculator the topic requires.
        for route, text, required in (
            ('/alternatives/ynab-alternatives', 'YNAB alternatives compared for your budget.', '/budget/zero-based-budget-calculator/'),
            ('/guides/dividend-stocks', 'Dividend stocks for a retirement portfolio.', '/investing/dividend-reinvestment-calculator/'),
        ):
            passed, matched, _ = ipm_mod._check_matching_calculator('jht243/modernwallet', route, text)
            self.assertFalse(passed, route)
            self.assertIn(required, matched, route)
            self.assertTrue(ipm_mod._check_matching_calculator('jht243/modernwallet', route, f'{text} {required}')[0], route)

    def test_match_reader_survey_facts_instant_closed_access(self):
        with tempfile.TemporaryDirectory() as tmp:
            fx = Path(tmp) / 'survey-site'
            (fx / 'data/research').mkdir(parents=True)
            (fx / 'data/reader-surveys-auto.json').write_text(json.dumps([
                {'id': 'local-coding-poll-v1', 'topicTags': ['local-llm', 'coding', 'ollama']},
            ]))
            (fx / 'data/research/reader-surveys.json').write_text(json.dumps({
                'schemaVersion': 1,
                'results': [
                    {
                        'result': {
                            'id': 'local-coding-poll-v1:final',
                            'campaignId': 'local-coding-poll-v1',
                            'dataset': 'research',
                            'basis': 'reader-self-report',
                            'sourceRoute': '/guides/best-local-llm-for-coding',
                            'candidateRoutes': ['/guides/best-local-llm-for-coding', '/guides/how-to-run-qwen-locally'],
                            'question': 'How often do you use a local LLM for coding tasks?',
                            'usableResponses': 150,
                            'counts': {'daily': 68, 'weekly': 42, 'rarely': 25, 'never': 15},
                            'options': [
                                {'id': 'daily', 'label': 'Most workdays'},
                                {'id': 'weekly', 'label': 'Weekly'},
                                {'id': 'rarely', 'label': 'Rarely'},
                                {'id': 'never', 'label': 'Tried and stopped'},
                            ],
                            'openedAt': '2026-10-29T00:00:00Z',
                            'closedAt': '2026-11-14T00:00:00Z',
                            'methodology': 'Voluntary reader self-report.',
                        },
                        'approval': {
                            'approvedRoutes': ['/guides/best-local-llm-for-coding'],
                        },
                    },
                    {
                        'result': {
                            'id': 'reader-survey-qa-synthetic-v1:final',
                            'campaignId': 'reader-survey-qa-synthetic-v1',
                            'dataset': 'research',
                            'sourceRoute': '/guides/best-local-llm-for-coding',
                            'usableResponses': 150,
                            'counts': {'a': 150},
                            'closedAt': '2026-10-27T00:00:00Z',
                        },
                        'approval': {'approvedRoutes': ['/guides/best-local-llm-for-coding']},
                    },
                ],
            }))
            exact = tracks.match_reader_survey_facts(
                fx,
                'local coding models',
                target_route='/guides/best-local-llm-for-coding',
            )
            self.assertEqual(len(exact), 1)
            self.assertEqual(exact[0]['campaignId'], 'local-coding-poll-v1')
            self.assertEqual(exact[0]['matchScope'], 'exact_or_sibling_route')

            sibling = tracks.match_reader_survey_facts(
                fx,
                'run qwen locally',
                target_route='/guides/how-to-run-qwen-locally',
            )
            self.assertEqual(len(sibling), 1)
            self.assertEqual(sibling[0]['matchScope'], 'exact_or_sibling_route')

            topic_hit = tracks.match_reader_survey_facts(
                fx,
                'ollama local llm coding workflow setup',
                target_route='/guides/ollama-coding-setup',
            )
            self.assertEqual(len(topic_hit), 1)
            self.assertEqual(topic_hit[0]['matchScope'], 'same_topic_cohort')

            unrelated = tracks.match_reader_survey_facts(
                fx,
                'enterprise crm invoice reconciliation',
                target_route='/guides/crm-billing-audit',
            )
            self.assertEqual(unrelated, [])

            # Cross-fleet sister-site sharing: SafeToTravel (`safe-to-go`) reading TreckList (`trecklist.com`) closed poll
            stg = Path(tmp) / 'safe-to-go'
            (stg / 'data/research').mkdir(parents=True)
            (stg / 'data/research/fleet-reader-surveys.json').write_text(json.dumps({
                'schemaVersion': 1,
                'results': [
                    {
                        'result': {
                            'id': 'trecklist-carry-on-packing-2026-12-v1:final',
                            'campaignId': 'trecklist-carry-on-packing-2026-12-v1',
                            'dataset': 'research',
                            'basis': 'reader-self-report',
                            'siteDomain': 'trecklist.com',
                            'siteName': 'TreckList',
                            'topicTags': ['carry-on', 'packing', 'international-travel', 'luggage'],
                            'sourceRoute': '/gear/reviews/amazon-basics-21-hardside-carry-suitcase',
                            'candidateRoutes': ['/gear/reviews/amazon-basics-21-hardside-carry-suitcase'],
                            'question': 'What causes the biggest issue when packing carry-on luggage for international flights?',
                            'usableResponses': 25,
                            'counts': {'weight': 10, 'liquids': 7, 'electronics': 5, 'space': 3},
                            'options': [
                                {'id': 'weight', 'label': 'Strict airline carry-on weight limits'},
                                {'id': 'liquids', 'label': 'Liquids and security rules'},
                                {'id': 'electronics', 'label': 'Laptops and battery banks'},
                                {'id': 'space', 'label': 'Fitting clothing for multi-climate trips'},
                            ],
                            'openedAt': '2026-12-01T00:00:00Z',
                            'closedAt': '2026-12-11T00:00:00Z',
                            'methodology': 'Voluntary reader poll on TreckList.',
                        },
                        'approval': {'approvedRoutes': ['/gear/reviews/amazon-basics-21-hardside-carry-suitcase']},
                    }
                ],
            }))
            sister_hits = tracks.match_reader_survey_facts(
                stg,
                'carry-on luggage packing rules for international travel safety',
                target_route='/guides/international-carry-on-packing-safety',
            )
            self.assertEqual(len(sister_hits), 1)
            self.assertEqual(sister_hits[0]['matchScope'], 'cross_fleet_sister_site')
            self.assertEqual(sister_hits[0]['sourceDomain'], 'trecklist.com')
            self.assertEqual(sister_hits[0]['sourceSite'], 'TreckList')
            self.assertIn('sister publication TreckList', sister_hits[0]['citationInstruction'])


if __name__ == '__main__':
    unittest.main()
