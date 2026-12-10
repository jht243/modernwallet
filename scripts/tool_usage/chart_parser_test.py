import importlib.util
from pathlib import Path
import tempfile
import unittest

spec=importlib.util.spec_from_file_location('gate',Path(__file__).with_name('tool_usage_gate.py'))
gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate)
ACTION='''| problem | solution | bucket | target |
|---|---|---|---|
| lookup: no match | Create /example | create new content | /example |
'''
CHECKS='''## Instruction checks

| Instruction | Read | Followed | Evidence or next step |
|---|---|---|---|
| Duplicate check | ✅ Read | ✅ Verified | independent-review.md |
| Testing evidence and labels | ✅ Read | ◻ Pending | Phase 4 |

## Per-page checks

| Page | Duplicate check | Testing eligibility | Testing evidence and labels | Phase 4 | Evidence |
|---|---|---|---|---|---|
| /example | ✅ Verified | ✅ Verified — excluded explainer | ◻ Pending | ◻ Pending | review.md |
'''
class ChartParserTests(unittest.TestCase):
    def test_checklist_does_not_become_action_rows(self):
        _,rows=gate.chart_rows(ACTION+'\n'+CHECKS)
        self.assertEqual(len(rows),1);self.assertEqual(rows[0]['target'],'/example')
    def test_checklist_before_action_table_is_ignored(self):
        _,rows=gate.chart_rows(CHECKS+'\n## Actions\n\n'+ACTION)
        self.assertEqual(len(rows),1)
    def test_zero_action_chart_does_not_turn_checks_into_actions(self):
        self.assertEqual(gate.chart_rows(CHECKS),([],[]))
    def test_following_cluster_table_is_not_an_action(self):
        _,rows=gate.chart_rows(ACTION+'\n## Emerging clusters\n\n| Cluster | Lever | Target |\n|---|---|---|\n| example | create new content | /example |\n')
        self.assertEqual(len(rows),1)
    def test_final_gate_accepts_verified_manifest_and_preserves_legacy_pass(self):
        import ast, re
        tree=ast.parse(Path(gate.__file__).read_text())
        pattern=next(n.value for n in ast.walk(tree) if isinstance(n,ast.Constant) and isinstance(n.value,str) and 'duplicate check' in n.value and '(?:passed|' in n.value)
        self.assertIsNotNone(re.search(pattern,'| Duplicate check | 2 | ✅ Verified |',re.I))
        self.assertIsNotNone(re.search(pattern,'| Preparation check | ✅ Passed | readiness.md |',re.I))
        self.assertIsNone(re.search(pattern,'| Preparation check | ❌ Failed | readiness.md |',re.I))
        self.assertIsNotNone(re.search(pattern,'| Duplicate check | 2 | **passed** |',re.I))
        self.assertIsNone(re.search(pattern,'| Duplicate check | 2 | ◻ Pending |\nBuild passed',re.I))
    def test_numbered_existing_action_schema_still_parses(self):
        chart=ACTION.replace('| problem','| # | problem').replace('|---|','|---|---|',1).replace('| lookup:','| 1 | lookup:')
        _,rows=gate.chart_rows(chart+'\n'+CHECKS)
        self.assertEqual(rows[0]['#'],'1');self.assertEqual(rows[0]['bucket'],'create new content')
    def test_mindmap_gates_rendered_human_headers_normalize_to_chart_cols(self):
        rendered='''| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lookup: no match | Create /example | create new content | /example | tool | interactive | tool | tool | serp | how | yes | hero | A1 |
'''
        cells,rows=gate.chart_rows(rendered)
        for col in gate.CHART_COLS:
            self.assertIn(col,cells)
        self.assertEqual(rows[0]['target'],'/example')
        self.assertEqual(rows[0]['id'],'A1')

    def test_chart_gate_skips_ineligible_and_already_monetized_tools(self):
        import json, os, subprocess, sys
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            run=root/'reports/tool-usage-pass/2026-12-09'
            (run/'personas').mkdir(parents=True)
            (run/'PERSONA.ok').write_text('ok\n')
            (run/'picked.json').write_text(json.dumps([
                {'tool':'tps-calc','mindmapEligible':True},
                {'tool':'wlr-tool','mindmapEligible':False},
                {'tool':'fresh-tool','mindmapEligible':True},
            ]))
            for slug,note in [
                ('tps-calc','Already shipped'),
                ('wlr-tool','Deferred under 25-person floor'),
                ('fresh-tool','Needs picks'),
            ]:
                (run/'personas'/f'{slug}.md').write_text(
                    f'## Monetization\nVerdict: fit\n{note}\n1. Machine\n2. GPU\n3. Book\n'
                )
            (root/'.claude').mkdir()
            (root/'.claude/tool-usage.site.json').write_text(json.dumps({'amazon_tag':'test-20'}))
            (root/'src').mkdir()
            (root/'src/Tps.tsx').write_text('<div data-tool-picks="tps-calc"></div>\n')
            (root/'scripts/mindmap').mkdir(parents=True)
            (root/'scripts/mindmap/coverage_lookup.py').write_text('print("coverage_lookup: 0 candidate")\n')
            (root/'reports/mindmap-pass').mkdir(parents=True)
            chart=(root/'reports/mindmap-pass/2026-12-09-tool-usage.md')
            def write_chart(has_fresh_monetize):
                extra='| p | s | update existing body text | fresh-tool | tool monetize | interactive tool | interactive tool | w | s | q | a | s |\n' if has_fresh_monetize else ''
                chart.write_text(
                    '| problem | solution | bucket | target | format | best_medium | resolved_deliverable | serp_verdict | serp_evidence | reader_question | answer | answer_placement |\n'
                    '|---|---|---|---|---|---|---|---|---|---|---|---|\n'
                    '| tps-calc | s | update existing body text | tps-calc | tool fix | interactive tool | interactive tool | w | s | q | a | s |\n'
                    +extra+'\nWalked, no friction: fresh-tool\nExclusions: wlr-tool deferred under 25 people.\n'
                )
            write_chart(False)
            prev=os.getcwd()
            try:
                os.chdir(root)
                with patch.object(gate,'MARKER',root/'marker.json'):
                    gate.MARKER.write_text(json.dumps({'date':'2026-12-09','base_url':'https://example.com','run_dir':str(run)}))
                    with self.assertRaises(SystemExit):
                        gate.cmd_chart(None)
                    write_chart(True)
                    gate.cmd_chart(None)
            finally:
                os.chdir(prev)

if __name__=='__main__':unittest.main()
