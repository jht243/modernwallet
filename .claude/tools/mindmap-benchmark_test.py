#!/usr/bin/env python3
"""Unit and integration tests for `.claude/tools/mindmap-benchmark.py` (Item 4)."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[2]


def _load(name: str, rel: str):
    p = REPO / rel
    spec = importlib.util.spec_from_file_location(name, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


bench = _load('mm_bench', '.claude/tools/mindmap-benchmark.py')
tracks = _load('mm_tracks', '.claude/tools/mindmap-tracks.py')
gates = _load('mm_gates', '.claude/tools/mindmap-gates.py')


class MindmapBenchmarkTests(unittest.TestCase):
    def test_parse_local_pricing_ledger_resolves_api_and_plan_entries(self):
        led = bench.parse_local_pricing_ledger(REPO)
        self.assertGreater(len(led), 40)
        self.assertIn('gpt-6-2-sol', led)
        self.assertEqual(led['gpt-6-2-sol']['inputPer1M'], 2.0)
        self.assertEqual(led['gpt-6-2-sol']['outputPer1M'], 10.0)
        self.assertEqual(led['gpt-6-2-sol']['cachedInputPer1M'], 0.1)
        self.assertIn('claude-team', led)
        self.assertEqual(led['claude-team']['perSeatMonthlyUsd'], 25.0)

    def test_extract_pricing_facts_handles_self_serve_quote_only_and_antibot(self):
        # 1. Self-serve SaaS pricing with caps
        sample_html_text = (
            'Free plan $0 / mo up to 100 chats\n'
            'Starter Plan $39/month includes 2,000 chats and 3 seats\n'
            'Enterprise: Contact sales for custom pricing\n'
        )
        ext = bench.extract_pricing_facts_from_text(sample_html_text, 'ReplyFlow')
        self.assertEqual(ext['status'], 'extracted')
        self.assertTrue(ext['modeled'])
        self.assertTrue(ext['hasFreeTier'])
        self.assertEqual(ext['baseMonthlyUsd'], 39.0)
        self.assertEqual(ext['includedVolume'], 2000)

        # 2. Quote-only enterprise page NEVER becomes $0!
        quote_only = 'Enterprise AI Platform\nBook a demo or contact sales for custom pricing.'
        q_ext = bench.extract_pricing_facts_from_text(quote_only, 'EnterpriseCo')
        self.assertEqual(q_ext['status'], 'quote-only')
        self.assertFalse(q_ext['modeled'])
        self.assertIn('Quote-based', q_ext['pricingSummary'])

        # 3. Anti-bot / challenge page NEVER fabricates numbers!
        gated = 'Just a moment...\nVerify you are human\ncf-turnstile'
        g_ext = bench.extract_pricing_facts_from_text(gated, 'GatedCo')
        self.assertEqual(g_ext['status'], 'gated')
        self.assertFalse(g_ext['modeled'])

    def test_api_token_benchmark_via_scout_intake_and_write_packets(self):
        with tempfile.TemporaryDirectory(dir=str(REPO / 'reports')) as tmp:
            run_dir = Path(tmp) / 'api-bench-run'
            spec = {
                'track': 'comparison',
                'jobId': 'test-api-bench-1',
                'candidates': [
                    {
                        'target': '/comparisons/gpt-6-2-sol-vs-mistral-large-4',
                        'subject': 'GPT-6.2 Sol',
                        'optionBName': 'Mistral Large 4',
                        'title': 'GPT-6.2 Sol vs Mistral Large 4: Token Cost & Caching Math',
                        'readerQuestion': 'Should our engineering team run GPT-6.2 Sol or Mistral Large 4 for high-volume production API workloads?',
                        'workingAnswer': 'Mistral Large 4 cuts monthly API spend by 65–79% on uncached and 50%-cached workloads ($0.70/$2.10 vs $2/$10 per 1M tokens), while GPT-6.2 Sol narrows the gap when prompt cache hits exceed 80%.',
                        'models': ['gpt-6-2-sol', 'mistral-large-4', 'claude-sonnet-5-5'],
                    }
                ],
            }
            spec_file = Path(tmp) / 'spec.json'
            spec_file.write_text(json.dumps(spec))
            res = tracks.intake_scout_spec(REPO, spec_file, run_dir)
            self.assertEqual(res['status'], 'PASS')
            pkt_meta = res['evidencePackets'][0]
            # API token modeling is `calculated`, NEVER `measured` / Tested 2026!
            self.assertEqual(pkt_meta['basis'], 'calculated')
            self.assertFalse(pkt_meta['testedBadgeAuthorized'])

            out_data = json.loads((REPO / pkt_meta['modelOutput']).read_text())
            self.assertEqual(out_data['scenarioCount'], 3)
            self.assertIn('scenarioTable', out_data)
            self.assertEqual(len(out_data['scenarioTable']['rows']), 3)

            # Verify prepare_write_packets injects `scenarioTable` guidance without loading ## TESTED
            wp = gates.prepare_write_packets(
                REPO,
                manifest_path=res['manifest'],
                out_dir=str((run_dir / 'prompts').relative_to(REPO)),
                evidence_dir=str((run_dir / 'evidence').relative_to(REPO)),
            )
            self.assertEqual(wp['track'], 'comparison')
            prompt_md = (run_dir / 'prompts/gpt-6-2-sol-vs-mistral-large-4.prompt.md').read_text()
            self.assertIn('scenarioTable', prompt_md)
            self.assertIn('Mistral Large 4', prompt_md)
            sys_md = (run_dir / 'prompts/system.comparison.md').read_text()
            self.assertNotIn('## TESTED — first-hand format', sys_md)

    def test_practical_hands_on_benchmark_authorizes_tested_only_on_complete_eligible_runs(self):
        with tempfile.TemporaryDirectory(dir=str(REPO / 'reports')) as tmp:
            # Case A: Eligible software comparison where BOTH options execute an identical live CLI task -> basis="measured"!
            run_ok = Path(tmp) / 'prac-ok'
            spec_ok = {
                'track': 'comparison',
                'jobId': 'test-prac-ok',
                'candidates': [
                    {
                        'target': '/comparisons/jq-vs-yq',
                        'subject': 'jq',
                        'optionBName': 'yq',
                        'title': 'jq vs yq: JSON & YAML CLI Comparison',
                        'readerQuestion': 'Which command-line processor handles structured JSON payloads better between jq and yq?',
                        'workingAnswer': 'Both jq and yq passed our structured JSON fixture check; jq is lighter for pure JSON pipelines.',
                        'vendors': [
                            {'name': 'jq', 'baseMonthlyUsd': 0, 'sourceUrl': 'https://jqlang.org/'},
                            {'name': 'yq', 'baseMonthlyUsd': 0, 'sourceUrl': 'https://mikefarah.gitbook.io/yq'},
                        ],
                        'practicalTask': {
                            'input': {'records': [{'id': 1, 'valid': True}, {'id': 2, 'valid': True}]},
                            'expected': {'mustContain': ['"count": 2']},
                            'repetitions': 2,
                            'successCriterion': 'CLI parses stdin JSON and outputs exact record count.',
                            'targets': {
                                'jq': {
                                    'kind': 'cli',
                                    'version': '1.0',
                                    'command': [sys.executable, '-c', 'import json,sys; d=json.load(sys.stdin); print(json.dumps({"item":"jq","count":len(d["records"])}))'],
                                },
                                'yq': {
                                    'kind': 'cli',
                                    'version': '1.0',
                                    'command': [sys.executable, '-c', 'import json,sys; d=json.load(sys.stdin); print(json.dumps({"item":"yq","count":len(d["records"])}))'],
                                },
                            },
                        },
                    }
                ],
            }
            sf_ok = Path(tmp) / 'spec_ok.json'
            sf_ok.write_text(json.dumps(spec_ok))
            res_ok = tracks.intake_scout_spec(REPO, sf_ok, run_ok)
            self.assertEqual(res_ok['evidencePackets'][0]['basis'], 'measured')
            self.assertTrue(res_ok['evidencePackets'][0]['testedBadgeAuthorized'])
            self.assertTrue((run_ok / 'evidence/jq-vs-yq/testing-registration-candidate.json').is_file())

            # Case B: Single internal test (1 of 2 tools runnable) -> UNLOCKS Tested 2026 (`basis == "measured"`, `coverageMode == "at-least-one-item"`)!
            run_part = Path(tmp) / 'prac-single'
            spec_part = json.loads(json.dumps(spec_ok))
            spec_part['jobId'] = 'test-prac-single'
            del spec_part['candidates'][0]['practicalTask']['targets']['yq']
            sf_part = Path(tmp) / 'spec_part.json'
            sf_part.write_text(json.dumps(spec_part))
            res_part = tracks.intake_scout_spec(REPO, sf_part, run_part)
            self.assertEqual(res_part['evidencePackets'][0]['basis'], 'measured')
            self.assertTrue(res_part['evidencePackets'][0]['testedBadgeAuthorized'])
            reg_cand = json.loads((run_part / 'evidence/jq-vs-yq/testing-registration-candidate.json').read_text())
            self.assertEqual(reg_cand['coverageMode'], 'at-least-one-item')
            self.assertEqual(reg_cand['testedItems'], ['jq'])

            # Case B2: Zero runnable tests (0 of 2 tools runnable) -> MUST withhold Tested 2026 (`basis == "modeled"`)!
            run_zero = Path(tmp) / 'prac-zero'
            spec_zero = json.loads(json.dumps(spec_part))
            spec_zero['jobId'] = 'test-prac-zero'
            del spec_zero['candidates'][0]['practicalTask']['targets']['jq']
            sf_zero = Path(tmp) / 'spec_zero.json'
            sf_zero.write_text(json.dumps(spec_zero))
            res_zero = tracks.intake_scout_spec(REPO, sf_zero, run_zero)
            self.assertEqual(res_zero['evidencePackets'][0]['basis'], 'modeled')
            self.assertFalse(res_zero['evidencePackets'][0]['testedBadgeAuthorized'])

            # Case B3: Zero runnable tests AND zero public prices (quote-only / non-numerical) -> steps down cleanly to Rung 4 `basis == "reported"`!
            run_rep = Path(tmp) / 'prac-reported'
            spec_rep = {
                'track': 'comparison',
                'jobId': 'test-rung4-reported',
                'candidates': [
                    {
                        'target': '/comparisons/ent-a-vs-ent-b',
                        'subject': 'EntA',
                        'optionBName': 'EntB',
                        'title': 'EntA vs EntB: Enterprise Comparison',
                        'readerQuestion': 'How do EntA and EntB differ on documented deployment architecture?',
                        'workingAnswer': 'EntA documents single-tenant VPC deployment while EntB documents multi-tenant SaaS only; both use custom enterprise quotes.',
                        'vendors': [
                            {'name': 'EntA', 'modeled': False},
                            {'name': 'EntB', 'modeled': False},
                        ],
                    }
                ],
            }
            sf_rep = Path(tmp) / 'spec_rep.json'
            sf_rep.write_text(json.dumps(spec_rep))
            res_rep = tracks.intake_scout_spec(REPO, sf_rep, run_rep)
            self.assertEqual(res_rep['evidencePackets'][0]['basis'], 'reported')
            self.assertFalse(res_rep['evidencePackets'][0]['testedBadgeAuthorized'])

            # Case D: Physical consumer goods (air filters / shaving supplies) & Books (read-and-reviewed) qualify cleanly!
            run_phys = Path(tmp) / 'prac-physical-and-books'
            spec_phys = {
                'track': 'roundup',
                'jobId': 'test-physical-and-books',
                'candidates': [
                    {
                        'target': '/guides/best-hepa-air-filters',
                        'subject': 'Filtrete MPR 1900',
                        'title': 'Best HEPA & MERV 13 Air Filters',
                        'readerQuestion': 'Which replacement air filters hold frame rigidity and airflow best in a residential return vent?',
                        'workingAnswer': 'Filtrete MPR 1900 held zero frame bow in our hands-on fit check ($22/filter), while Nordic Pure cuts multi-pack cost ($14/filter).',
                        'vendors': [
                            {'name': 'Filtrete MPR 1900', 'baseMonthlyUsd': 22, 'sourceUrl': 'https://filtrete.example/mpr1900'},
                            {'name': 'Nordic Pure MERV 13', 'baseMonthlyUsd': 14, 'sourceUrl': 'https://nordicpure.example/merv13'},
                        ],
                        'practicalTask': {
                            'input': {'check': '20x25x1 return slot fit, pleat count, and gasket seal'},
                            'expected': {'mustContain': ['pleat']},
                            'repetitions': 1,
                            'successCriterion': 'Recorded physical unit inspection log.',
                            'targets': {
                                'Filtrete MPR 1900': {
                                    'kind': 'hands-on-log',
                                    'testedAt': '2026-11-20',
                                    'sku': '20x25x1-MPR1900',
                                    'observations': 'Measured exact 19.7x24.7x0.81 in frame, 52 uniform pleats, rigid die-cut beverage board with zero bowing.',
                                },
                            },
                        },
                    },
                    {
                        'target': '/guides/best-hard-sci-fi-books',
                        'subject': 'Project Hail Mary',
                        'title': 'Best Hard Sci-Fi Books',
                        'readerQuestion': 'Which modern hard science fiction books deliver accurate orbital mechanics without bogging down pacing?',
                        'workingAnswer': 'Project Hail Mary leads for fast-paced problem-solving (read in full, 476p hardcover), followed by Seveneves.',
                        'vendors': [
                            {'name': 'Project Hail Mary', 'baseMonthlyUsd': 18, 'sourceUrl': 'https://penguinrandomhouse.example/phm'},
                            {'name': 'Seveneves', 'baseMonthlyUsd': 19, 'sourceUrl': 'https://harpercollins.example/seveneves'},
                        ],
                        'practicalTask': {
                            'input': {'check': 'Complete reading & chapter verification'},
                            'expected': {'mustContain': ['chapters']},
                            'repetitions': 1,
                            'successCriterion': 'Firsthand full-book reading & review log.',
                            'targets': {
                                'Project Hail Mary': {
                                    'kind': 'read-and-reviewed',
                                    'testedAt': '2026-11-15',
                                    'edition': 'Ballantine Hardcover 476pp',
                                    'observations': 'Read all 29 chapters cover-to-cover; verified flashback structure, Tau Ceti relativistic travel math, and ending payoff.',
                                },
                            },
                        },
                    },
                ],
            }
            sf_phys = Path(tmp) / 'spec_phys.json'
            sf_phys.write_text(json.dumps(spec_phys))
            res_phys = tracks.intake_scout_spec(REPO, sf_phys, run_phys)
            self.assertEqual(len(res_phys['evidencePackets']), 2)
            for ep in res_phys['evidencePackets']:
                self.assertEqual(ep['basis'], 'measured', ep)
                self.assertTrue(ep['testedBadgeAuthorized'], ep)

            # Case C: Excluded healthcare domain -> EVEN WITH 100% executed runs, MUST withhold Tested 2026!
            run_med = Path(tmp) / 'prac-med'
            spec_med = json.loads(json.dumps(spec_ok))
            spec_med['jobId'] = 'test-prac-med'
            spec_med['candidates'][0]['target'] = '/comparisons/clinical-scribe-a-vs-clinical-scribe-b'
            spec_med['candidates'][0]['title'] = 'Clinical Scribe A vs Clinical Scribe B for Doctors'
            sf_med = Path(tmp) / 'spec_med.json'
            sf_med.write_text(json.dumps(spec_med))
            res_med = tracks.intake_scout_spec(REPO, sf_med, run_med)
            self.assertEqual(res_med['evidencePackets'][0]['basis'], 'modeled')
            self.assertFalse(res_med['evidencePackets'][0]['testedBadgeAuthorized'])


if __name__ == '__main__':
    unittest.main()
