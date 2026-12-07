import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import subprocess

spec = importlib.util.spec_from_file_location('preflight', Path(__file__).with_name('workflow-preflight.py'))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name); self.run = self.root / 'run'
        for name in m.BASE + ['_keyword-demand-ladder.md', '_remediation-ladder.md', 'phase.md']:
            p = self.root / '.claude/commands' / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text('rules ' * 2000)
        self.instruction = ['.claude/commands/phase.md']
    def prepare(self):
        with patch.object(m.subprocess, 'run') as run:
            value = m.prepare(self.root, 'build', self.instruction, self.run)
            self.assertTrue(run.call_args.kwargs['check'])
            return value
    def deliver(self):
        for _ in m.load(self.run)['parts']:
            with contextlib.redirect_stdout(io.StringIO()): m.emit(self.root, self.run)
    def test_partial_read_fails(self):
        self.prepare()
        with contextlib.redirect_stdout(io.StringIO()): m.emit(self.root, self.run)
        with self.assertRaisesRegex(ValueError, 'Incomplete'): m.validate(self.root, self.run)
    def test_complete_read_reconstructs_every_file(self):
        manifest = self.prepare(); self.deliver(); m.validate(self.root, self.run)
        for rel in manifest['files']:
            actual = ''.join((self.run / p['path']).read_text().split('\n\n', 1)[1] for p in manifest['parts'] if (self.run / p['path']).read_text().startswith(rel + ' —'))
            self.assertEqual(actual, (self.root / rel).read_text())
    def test_cannot_skip_chunks(self):
        self.prepare()
        with self.assertRaisesRegex(ValueError, 'sequentially'): m.emit(self.root, self.run, 2)
    def test_changed_rules_fail(self):
        self.prepare(); self.deliver(); (self.root / self.instruction[0]).write_text('new')
        with self.assertRaisesRegex(ValueError, 'Instructions changed'): m.validate(self.root, self.run)
    def test_new_local_override_fails(self):
        self.prepare(); self.deliver(); (self.root / '.claude/commands/_testing-labels.local.md').write_text('excluded')
        with self.assertRaisesRegex(ValueError, 'file set changed'): m.validate(self.root, self.run)
    def test_tampered_chunk_fails(self):
        self.prepare(); (self.run / 'part-001.txt').write_text('cut')
        with self.assertRaisesRegex(ValueError, 'chunk changed'): m.emit(self.root, self.run)
    def test_failure_cannot_be_hidden_by_tail(self):
        with patch.object(m.subprocess, 'run', side_effect=subprocess.CalledProcessError(17, ['bash'])):
            with self.assertRaises(subprocess.CalledProcessError): m.prepare(self.root, 'build', self.instruction, self.run)
        self.assertFalse(self.run.exists())
    def test_missing_contract_fails(self):
        (self.root / '.claude/commands/_testing-labels.md').unlink()
        with self.assertRaises(FileNotFoundError): self.prepare()
        self.assertFalse(self.run.exists())
    def test_receipt_cannot_move_between_repos(self):
        self.prepare()
        with self.assertRaisesRegex(ValueError, 'another repository'): m.validate(self.root / 'other', self.run)
    def test_optional_local_rule_is_included(self):
        (self.root / '.claude/commands/_testing-labels.local.md').write_text('excluded')
        self.assertIn('.claude/commands/_testing-labels.local.md', self.prepare()['files'])
    def test_cannot_overwrite_existing_run(self):
        self.prepare()
        with self.assertRaises(FileExistsError): self.prepare()
    def test_same_actor_reuses_unchanged_rules_but_reads_new_phase(self):
        self.prepare(); self.deliver()
        next_file = self.root / '.claude/commands/next.md'; next_file.write_text('next phase rules')
        target = self.root / 'next'
        with patch.object(m.subprocess, 'run'):
            bundle = m.prepare(self.root, 'write', ['.claude/commands/next.md'], target, reuse=self.run)
        self.assertEqual(len(bundle['parts']), 1)
        self.assertIn('.claude/commands/_testing-labels.md', bundle['reused'])
        with self.assertRaisesRegex(ValueError, 'Incomplete'): m.validate(self.root, target)
        with contextlib.redirect_stdout(io.StringIO()): m.emit(self.root, target)
        m.validate(self.root, target)
    def test_independent_reviewer_cannot_reuse_writer_bundle(self):
        self.prepare(); self.deliver()
        with patch.object(m.subprocess, 'run'):
            with self.assertRaisesRegex(ValueError, 'another actor'):
                m.prepare(self.root, 'audit', self.instruction, self.root / 'review', reuse=self.run, actor='reviewer')
    def test_cannot_reuse_partial_delivery(self):
        self.prepare()
        with patch.object(m.subprocess, 'run'):
            with self.assertRaisesRegex(ValueError, 'Incomplete'):
                m.prepare(self.root, 'write', self.instruction, self.root / 'next', reuse=self.run)
    def test_changed_rules_cannot_reuse_old_receipt(self):
        self.prepare(); self.deliver()
        (self.root / '.claude/commands/_testing-labels.md').write_text('new exclusions')
        with patch.object(m.subprocess, 'run'):
            with self.assertRaisesRegex(ValueError, 'Instructions changed'):
                m.prepare(self.root, 'write', self.instruction, self.root / 'next', reuse=self.run)
    def test_broken_output_does_not_mark_delivery(self):
        self.prepare()
        with patch('builtins.print', side_effect=BrokenPipeError):
            with self.assertRaises(BrokenPipeError): m.emit(self.root, self.run)
        self.assertEqual(m.load(self.run)['delivered'], [])
    def test_mindmap_write_and_audit_preserve_personalized_evidence_and_testing_contracts(self):
        mm_brief = self.root / '.claude/commands/mindmap-pass/phase-build-brief.md'
        mm_brief.parent.mkdir(parents=True, exist_ok=True)
        mm_brief.write_text('mindmap brief')
        p3 = self.root / '.claude/commands/mindmap-pass/phase-3-new-content.md'
        p4 = self.root / '.claude/commands/mindmap-pass/phase-4-audit.md'
        p3.write_text('phase 3'); p4.write_text('phase 4')
        (self.root / '.claude/commands/_layer3-evidence-sources.md').write_text('layer3 evidence')
        (self.root / '.claude/commands/_decision-evidence.local.md').write_text('local evidence')
        write_files = m.sources(self.root, 'write', ['.claude/commands/mindmap-pass/phase-3-new-content.md'])
        audit_files = m.sources(self.root, 'audit', ['.claude/commands/mindmap-pass/phase-4-audit.md'])
        for required in (
            '.claude/commands/_decision-evidence.md',
            '.claude/commands/_mindmap-execution.md',
            '.claude/commands/_testing-labels.md',
            '.claude/commands/_experience.md',
            '.claude/commands/_layer3-evidence-sources.md',
            '.claude/commands/_decision-evidence.local.md',
        ):
            self.assertIn(required, write_files)
            self.assertIn(required, audit_files)

    def test_auto_discover_reuse_dir_does_not_cross_sibling_runs(self):
        old_pf = self.root / 'reports/search-gap/run-old/preflight-audit'
        old_pf.mkdir(parents=True)
        (old_pf / 'manifest.json').write_text(json.dumps({
            'phase': 'audit', 'actor': 'auditor-1', 'runId': 'run-old',
            'contextId': 'ctx-1', 'contextEpoch': '1',
            'parts': ['p1'], 'delivered': [1],
        }))
        with patch.object(m, 'load', side_effect=lambda d: json.loads((d / 'manifest.json').read_text())), \
             patch.object(m, 'validate'):
            cand, _ = m._auto_discover_reuse_dir(
                self.root, self.root / 'reports/search-gap/run-new/preflight-audit',
                'audit', 'auditor-1', run_id='run-new', context_id=None, context_epoch=None,
            )
            self.assertIsNone(cand)
            same_run, _ = m._auto_discover_reuse_dir(
                self.root, self.root / 'reports/search-gap/run-old/preflight-audit-r2',
                'audit', 'auditor-1', run_id='run-old', context_id='ctx-1', context_epoch='1',
            )
            self.assertEqual(same_run, old_pf.resolve())
            diff_actor, _ = m._auto_discover_reuse_dir(
                self.root, self.root / 'reports/search-gap/run-old/preflight-audit-2',
                'audit', 'auditor-2', run_id='run-old', context_id='ctx-2', context_epoch='1',
            )
            self.assertIsNone(diff_actor)

    def test_independent_chart_reviewer_cannot_auto_reuse_build_bundle_on_same_run(self):
        build_pf = self.root / 'reports/search-gap/run-1/preflight-build'
        with patch.object(m.subprocess, 'run'):
            bm = m.prepare(
                self.root, 'build', self.instruction, build_pf,
                actor='mindmap-build-1', run_id='run-1', context_id='ctx-build', context_epoch='1',
            )
        for _ in bm['parts']:
            with contextlib.redirect_stdout(io.StringIO()):
                m.emit(self.root, build_pf)
        m.validate(self.root, build_pf)
        rev_pf = self.root / 'reports/search-gap/run-1/preflight-chart-review'
        with patch.object(m.subprocess, 'run'):
            rm = m.prepare(
                self.root, 'build', self.instruction, rev_pf,
                actor='chart-reviewer-1', run_id='run-1', context_id='ctx-review', context_epoch='1',
            )
        self.assertIsNone(rm['reuse'])
        self.assertEqual(rm['reused'], [])
        self.assertEqual(rm['actor'], 'chart-reviewer-1')

if __name__ == '__main__': unittest.main()
