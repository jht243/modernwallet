#!/usr/bin/env python3
"""Regression tests for shared monolithic content files in final-reviewed-source.py."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


def load_module():
    path = Path(__file__).with_name('final-reviewed-source.py')
    spec = importlib.util.spec_from_file_location('final_reviewed_source', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class FinalReviewedSourceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='layer3-final-reviewed-')
        self.base_dir = Path(self.tmp.name).resolve()
        self.remote = self.base_dir / 'remote.git'
        self.root = self.base_dir / 'work'
        self.env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM='1')
        subprocess.run(['git', 'init', '--bare', '--initial-branch=main', str(self.remote)], env=self.env, check=True, capture_output=True)
        subprocess.run(['git', 'clone', str(self.remote), str(self.root)], env=self.env, check=True, capture_output=True)
        for k, v in [('user.name', 'Test'), ('user.email', 'test@example.invalid'), ('commit.gpgsign', 'false')]:
            subprocess.run(['git', '-C', str(self.root), 'config', k, v], env=self.env, check=True)
        self.write_json('.claude/content-review-policy.json', {
            'roundLimits': {'light': 1, 'standard': 2, 'high': 3},
            'releaseAtAuditLimit': True,
        })
        self.write_bytes('data/guides-new.ts', b'export const guides = { a: "v0", b: "v0" };\n')
        self.commit_all('initial')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        self.base = subprocess.check_output(['git', '-C', str(self.root), 'rev-parse', 'HEAD'], env=self.env, text=True).strip()
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qb', 'feature'], env=self.env, check=True)
        self.mod = load_module()

    def tearDown(self):
        self.tmp.cleanup()

    def write_bytes(self, rel, raw):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        return {'path': rel, 'sha256': sha(raw)}

    def write_json(self, rel, obj):
        raw = (json.dumps(obj, indent=2, sort_keys=True) + '\n').encode()
        return self.write_bytes(rel, raw)

    def commit_all(self, msg):
        subprocess.run(['git', '-C', str(self.root), 'add', '-A'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'commit', '-qm', msg], env=self.env, check=True)

    def make_snapshot(self, name, captured_at, source_bytes, route_texts, recovery_base=None):
        src_ref = self.write_bytes(f'reports/{name}/source-guides.ts', source_bytes)
        bnd_payload = {
            'files': {'data/guides-new.ts': {'sha256': src_ref['sha256'], 'artifact': src_ref}}
        }
        if recovery_base:
            bnd_payload['recoveryBaseCommit'] = recovery_base
        bnd_ref = self.write_json(f'reports/{name}/boundary.json', bnd_payload)
        manifest_routes = [
            {'path': r, 'correctionContentFiles': ['data/guides-new.ts']}
            for r in route_texts
        ]
        rendered_routes = []
        for r, txt in route_texts.items():
            sem = {'text': txt, 'h1': r}
            fp = sha(json.dumps(sem, sort_keys=True).encode())
            rendered_routes.append({
                'path': r,
                'fingerprint': fp,
                'textSha256': sha(txt.encode()),
                'semantic': sem,
            })
        return self.write_json(f'reports/{name}/snapshot.json', {
            'capturedAt': captured_at,
            'manifest': {
                'workflowKind': 'mindmap-pass',
                'canonicalBase': 'https://www.layer3labs.io',
                'routes': manifest_routes,
            },
            'correctionBoundary': bnd_ref,
            'routes': rendered_routes,
        })

    def add_journal(self, slug, route, verdict, number, snap_ref):
        admit_ref = self.write_json(f'reports/admit-{slug}-r{number}.json', {
            'identity': {'canonicalBase': 'https://www.layer3labs.io', 'route': route},
            'snapshot': snap_ref,
        })
        rep_ref = self.write_json(f'reports/report-{slug}-r{number}.json', {'routes': []})
        event = {
            'kind': 'record',
            'identity': {'canonicalBase': 'https://www.layer3labs.io', 'route': route},
            'data': {
                'verdict': verdict,
                'profile': 'standard',
                'number': number,
                'maximumRounds': 2,
                'admission': admit_ref,
                'report': rep_ref,
            },
        }
        self.write_bytes(f'reports/content-review-journals/{slug}.jsonl', (json.dumps(event) + '\n').encode())

    def test_sibling_round2_pass_on_shared_file_is_preserved_when_capped_fail_route_unchanged(self):
        v2_bytes = b'export const guides = { a: "v2-capped-fail", b: "v2-needs-fix" };\n'
        v3_bytes = b'export const guides = { a: "v2-capped-fail", b: "v3-fixed-pass" };\n'
        snap_v2 = self.make_snapshot('v2', '2026-11-10T20:00:00Z', v2_bytes, {
            '/guides/a': 'Guide A capped fail copy',
            '/guides/b': 'Guide B round 1 fail copy',
        })
        snap_v3 = self.make_snapshot('v3', '2026-11-10T21:00:00Z', v3_bytes, {
            '/guides/a': 'Guide A capped fail copy',
            '/guides/b': 'Guide B round 2 fixed pass copy',
        })
        self.add_journal('a', '/guides/a', 'FAIL', 2, snap_v2)
        self.add_journal('b', '/guides/b', 'PASS', 2, snap_v3)
        self.write_bytes('data/guides-new.ts', v3_bytes)
        self.commit_all('recorded v2 capped fail + v3 sibling pass')

        changed = self.mod.prepare(self.root, self.base, dry_run=True)
        self.assertEqual(changed, [])
        self.assertEqual((self.root / 'data/guides-new.ts').read_bytes(), v3_bytes)

    def test_unreviewed_edit_to_capped_fail_route_in_later_snapshot_is_reverted_to_reviewed_v2(self):
        v2_bytes = b'export const guides = { a: "v2-capped-fail", b: "v2-needs-fix" };\n'
        v3_tampered = b'export const guides = { a: "v3-sneaky-unreviewed-edit", b: "v3-fixed-pass" };\n'
        snap_v2 = self.make_snapshot('v2', '2026-11-10T20:00:00Z', v2_bytes, {
            '/guides/a': 'Guide A capped fail copy',
            '/guides/b': 'Guide B round 1 fail copy',
        })
        snap_v3 = self.make_snapshot('v3', '2026-11-10T21:00:00Z', v3_tampered, {
            '/guides/a': 'Guide A sneaky unreviewed round 3 edit',
            '/guides/b': 'Guide B round 2 fixed pass copy',
        })
        self.add_journal('a', '/guides/a', 'FAIL', 2, snap_v2)
        self.add_journal('b', '/guides/b', 'PASS', 2, snap_v3)
        self.write_bytes('data/guides-new.ts', v3_tampered)
        self.commit_all('tampered capped fail route')

        changed = self.mod.prepare(self.root, self.base, dry_run=True)
        self.assertEqual(changed, ['data/guides-new.ts'])

    def test_two_divergent_capped_fail_snapshots_still_conflict(self):
        s1_bytes = b'export const guides = { a: "a-final", b: "b-old" };\n'
        s2_bytes = b'export const guides = { a: "a-old", b: "b-final" };\n'
        snap_1 = self.make_snapshot('s1', '2026-11-10T20:00:00Z', s1_bytes, {
            '/guides/a': 'Guide A final',
            '/guides/b': 'Guide B old',
        })
        snap_2 = self.make_snapshot('s2', '2026-11-10T21:00:00Z', s2_bytes, {
            '/guides/a': 'Guide A old',
            '/guides/b': 'Guide B final',
        })
        self.add_journal('a', '/guides/a', 'FAIL', 2, snap_1)
        self.add_journal('b', '/guides/b', 'FAIL', 2, snap_2)
        self.write_bytes('data/guides-new.ts', s2_bytes)
        self.commit_all('divergent capped fails')

        with self.assertRaisesRegex(ValueError, 'Two final reviews refer to conflicting candidate versions'):
            self.mod.prepare(self.root, self.base, dry_run=True)

    def test_concurrent_origin_main_non_overlapping_edits_pass_after_rebase_and_conflict_fails_closed(self):
        # Multi-line shared monolithic file so non-overlapping hunks merge cleanly
        initial_multi = b'export const guides = [\n  "guide-a-v0",\n  "line-2",\n  "line-3",\n  "line-4",\n  "guide-z-v0",\n];\n'
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-q', 'main'], env=self.env, check=True)
        self.write_bytes('data/guides-new.ts', initial_multi)
        self.commit_all('multiline base')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        run_base = subprocess.check_output(['git', '-C', str(self.root), 'rev-parse', 'HEAD'], env=self.env, text=True).strip()

        # Concurrent routine advances origin/main at the bottom of guides-new.ts
        peer = self.base_dir / 'peer'
        subprocess.run(['git', 'clone', str(self.remote), str(peer)], env=self.env, check=True, capture_output=True)
        for k, v in [('user.name', 'Peer'), ('user.email', 'peer@example.invalid'), ('commit.gpgsign', 'false')]:
            subprocess.run(['git', '-C', str(peer), 'config', k, v], env=self.env, check=True)
        main_advanced = b'export const guides = [\n  "guide-a-v0",\n  "line-2",\n  "line-3",\n  "line-4",\n  "guide-z-v0",\n  "concurrent-main-guide",\n];\n'
        (peer / 'data/guides-new.ts').write_bytes(main_advanced)
        subprocess.run(['git', '-C', str(peer), 'add', '.'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(peer), 'commit', '-qm', 'concurrent main guide'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(peer), 'push', '-q', 'origin', 'main'], env=self.env, check=True)

        # Feature branch authors capped-FAIL Round-2 candidate at the top of guides-new.ts, then rebases onto origin/main
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qB', 'feature2', run_base], env=self.env, check=True)
        reviewed_v2 = b'export const guides = [\n  "guide-a-v2-capped-fail",\n  "line-2",\n  "line-3",\n  "line-4",\n  "guide-z-v0",\n];\n'
        snap_v2 = self.make_snapshot('v2-conc', '2026-11-13T18:00:00Z', reviewed_v2, {
            '/guides/a': 'Guide A capped fail copy',
        }, recovery_base=run_base)
        self.add_journal('a-conc', '/guides/a', 'FAIL', 2, snap_v2)
        self.write_bytes('data/guides-new.ts', reviewed_v2)
        self.commit_all('recorded capped fail before rebase')

        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'rebase', '-q', 'origin/main'], env=self.env, check=True)

        # 1) Cleanly rebased HEAD preserves exact reviewed hunk + concurrent main guide -> 0 changes, no error!
        changed = self.mod.prepare(self.root, run_base, dry_run=True)
        self.assertEqual(changed, [])
        self.assertIn(b'guide-a-v2-capped-fail', (self.root / 'data/guides-new.ts').read_bytes())
        self.assertIn(b'concurrent-main-guide', (self.root / 'data/guides-new.ts').read_bytes())

        # 2) Unreviewed post-audit edit on feature branch is stripped back to reviewed_v2 + concurrent main guide!
        tampered = (self.root / 'data/guides-new.ts').read_bytes().replace(b'guide-a-v2-capped-fail', b'guide-a-unreviewed-post-edit')
        self.write_bytes('data/guides-new.ts', tampered)
        self.commit_all('unreviewed post-audit tamper')
        changed2 = self.mod.prepare(self.root, run_base, dry_run=False)
        self.assertEqual(changed2, ['data/guides-new.ts'])
        restored = (self.root / 'data/guides-new.ts').read_bytes()
        self.assertIn(b'guide-a-v2-capped-fail', restored)
        self.assertIn(b'concurrent-main-guide', restored)
        self.assertNotIn(b'guide-a-unreviewed-post-edit', restored)

        # 3) True overlapping edit on origin/main touching the exact same reviewed line MUST fail closed!
        conflicting_main = main_advanced.replace(b'guide-a-v0', b'guide-a-conflicting-main-rewrite')
        (peer / 'data/guides-new.ts').write_bytes(conflicting_main)
        subprocess.run(['git', '-C', str(peer), 'add', '.'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(peer), 'commit', '-qm', 'conflicting main edit'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(peer), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        with self.assertRaisesRegex(ValueError, 'Reconcile concurrent edits to data/guides-new.ts'):
            self.mod.prepare(self.root, run_base, dry_run=True)

    def test_unchanged_restored_durable_journal_from_older_job_does_not_conflict_current_job(self):
        # Older job persisted its journal on refs/heads/automation/content-review-journals
        old_bytes = b'export const guides = { a: "old-abandoned-draft", b: "v0" };\n'
        snap_old = self.make_snapshot('old_job', '2026-11-11T10:00:00Z', old_bytes, {'/guides/a': 'Old abandoned copy'})
        admit_old = self.write_json('reports/admit-old-r1.json', {
            'identity': {'canonicalBase': 'https://www.layer3labs.io', 'route': '/guides/a'},
            'snapshot': snap_old,
        })
        rep_old = self.write_json('reports/report-old-r1.json', {'routes': []})
        old_journal_bytes = (
            json.dumps({'kind': 'begin', 'identity': {'canonicalBase': 'https://www.layer3labs.io', 'route': '/guides/a'}, 'data': {'jobId': 'job-old'}}) + '\n' +
            json.dumps({'kind': 'record', 'identity': {'canonicalBase': 'https://www.layer3labs.io', 'route': '/guides/a'}, 'data': {'verdict': 'FAIL', 'profile': 'standard', 'number': 2, 'maximumRounds': 2, 'admission': admit_old, 'report': rep_old}}) + '\n'
        ).encode()

        # Store old journal on automation/content-review-journals orphan ref (exact content-review-durable.py schema)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '--orphan', 'durable-tmp'], env=self.env, check=True, capture_output=True)
        subprocess.run(['git', '-C', str(self.root), 'rm', '-rf', '--quiet', '.'], env=self.env, check=True)
        old_sha = sha(old_journal_bytes)
        self.write_bytes(f'artifacts/{old_sha}', old_journal_bytes)
        self.write_json('state.json', {
            'reviewJournals': {
                'old-a': {
                    'head': old_sha,
                    'artifacts': {'reports/content-review-journals/old-a.jsonl': old_sha},
                }
            }
        })
        self.commit_all('durable old journal')
        subprocess.run(['git', '-C', str(self.root), 'update-ref', 'refs/heads/automation/content-review-journals', 'HEAD'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'feature'], env=self.env, check=True)

        # Now current run restores old-a.jsonl unchanged AND records fresh new-b.jsonl on the same shared file
        self.write_bytes('reports/content-review-journals/old-a.jsonl', old_journal_bytes)
        new_bytes = b'export const guides = { a: "v0", b: "new-job-reviewed-pass" };\n'
        snap_new = self.make_snapshot('new_job', '2026-11-14T12:00:00Z', new_bytes, {'/guides/b': 'New job pass copy'})
        admit_new = self.write_json('reports/admit-new-r1.json', {
            'identity': {'canonicalBase': 'https://www.layer3labs.io', 'route': '/guides/b'},
            'snapshot': snap_new,
        })
        rep_new = self.write_json('reports/report-new-r1.json', {'routes': []})
        new_journal_bytes = (
            json.dumps({'kind': 'begin', 'identity': {'canonicalBase': 'https://www.layer3labs.io', 'route': '/guides/b'}, 'data': {'jobId': 'job-new'}}) + '\n' +
            json.dumps({'kind': 'record', 'identity': {'canonicalBase': 'https://www.layer3labs.io', 'route': '/guides/b'}, 'data': {'verdict': 'PASS', 'profile': 'standard', 'number': 1, 'maximumRounds': 2, 'admission': admit_new, 'report': rep_new}}) + '\n'
        ).encode()
        self.write_bytes('reports/content-review-journals/new-b.jsonl', new_journal_bytes)
        self.write_bytes('data/guides-new.ts', new_bytes)
        self.commit_all('new job with restored unchanged durable journal')

        changed = self.mod.prepare(self.root, self.base, dry_run=True)
        self.assertEqual(changed, [])
        self.assertEqual((self.root / 'data/guides-new.ts').read_bytes(), new_bytes)

    def test_three_way_integrate_pages_generated_disjoint_append(self):
        base_ts = b'export const GENERATED_PAGES = [\n  {\n    "path": "/p1",\n    "title": "One"\n  }\n];\n'
        orig_ts = b'export const GENERATED_PAGES = [\n  {\n    "path": "/p1",\n    "title": "One"\n  },\n  {\n    "path": "/p2",\n    "title": "Main Added"\n  }\n];\n'
        exp_ts = b'export const GENERATED_PAGES = [\n  {\n    "path": "/p1",\n    "title": "One"\n  },\n  {\n    "path": "/p3",\n    "title": "Reviewed Added"\n  }\n];\n'
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('data/pages.generated.ts', base_ts)
        self.commit_all('base pages.generated.ts')
        mb = subprocess.check_output(['git', '-C', str(self.root), 'rev-parse', 'HEAD'], text=True).strip()
        self.write_bytes('data/pages.generated.ts', orig_ts)
        self.commit_all('main append pages.generated.ts')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'feature'], env=self.env, check=True)
        merged = self.mod._three_way_integrate_reviewed(self.root, 'data/pages.generated.ts', exp_ts, mb)
        self.assertIsNotNone(merged)
        text = merged.decode()
        self.assertIn('"/p2"', text)
        self.assertIn('"/p3"', text)

    def test_three_way_integrate_search_index_and_reviewer_notes_disjoint_append(self):
        base_idx = b'[{"t":"One","u":"/a/one","c":"Hub","k":"one","w":0}]'
        orig_idx = b'[{"t":"One","u":"/a/one","c":"Hub","k":"one","w":0},{"t":"Two","u":"/a/two","c":"Hub","k":"two","w":0}]'
        exp_idx = b'[{"t":"One","u":"/a/one","c":"Hub","k":"one","w":0},{"t":"Three","u":"/a/three","c":"Hub","k":"three","w":0}]'

        base_rn = (
            b'export const REVIEWER_NOTES: Record<string, ReviewerNoteEntry> = {\n'
            b'  "/a/one/": {\n'
            b'    label: "Take",\n'
            b'    note: "Base note.",\n'
            b'  },\n'
            b'};\n\n'
            b'export function getReviewerNote(p: string) { return REVIEWER_NOTES[p]; }\n'
        )
        orig_rn = (
            b'export const REVIEWER_NOTES: Record<string, ReviewerNoteEntry> = {\n'
            b'  "/a/one/": {\n'
            b'    label: "Take",\n'
            b'    note: "Base note.",\n'
            b'  },\n'
            b'  "/a/two/": {\n'
            b'    label: "Take",\n'
            b'    note: "Origin added.",\n'
            b'  },\n'
            b'};\n\n'
            b'export function getReviewerNote(p: string) { return REVIEWER_NOTES[p]; }\n'
        )
        exp_rn = (
            b'export const REVIEWER_NOTES: Record<string, ReviewerNoteEntry> = {\n'
            b'  "/a/one/": {\n'
            b'    label: "Take",\n'
            b'    note: "Base note.",\n'
            b'  },\n'
            b'  "/a/three/": {\n'
            b'    label: "Take",\n'
            b'    note: "Reviewed added.",\n'
            b'  },\n'
            b'};\n\n'
            b'export function getReviewerNote(p: string) { return REVIEWER_NOTES[p]; }\n'
        )

        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('public/search-index.json', base_idx)
        self.write_bytes('src/data/reviewer-notes.ts', base_rn)
        self.commit_all('base search-index and reviewer-notes')
        mb = subprocess.check_output(['git', '-C', str(self.root), 'rev-parse', 'HEAD'], text=True).strip()
        self.write_bytes('public/search-index.json', orig_idx)
        self.write_bytes('src/data/reviewer-notes.ts', orig_rn)
        self.commit_all('main append search-index and reviewer-notes')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'feature'], env=self.env, check=True)

        merged_idx = self.mod._three_way_integrate_reviewed(self.root, 'public/search-index.json', exp_idx, mb)
        self.assertIsNotNone(merged_idx)
        parsed_idx = json.loads(merged_idx.decode())
        self.assertEqual([r['u'] for r in parsed_idx], ['/a/one', '/a/two', '/a/three'])

        merged_rn = self.mod._three_way_integrate_reviewed(self.root, 'src/data/reviewer-notes.ts', exp_rn, mb)
        self.assertIsNotNone(merged_rn)
        rn_text = merged_rn.decode()
        self.assertIn('"/a/two/"', rn_text)
        self.assertIn('"/a/three/"', rn_text)
        self.assertIn('export function getReviewerNote', rn_text)

        # Conflicting edit to same key fails closed (None)
        conflict_exp_rn = exp_rn.replace(b'Base note.', b'Conflicting note.')
        conflict_orig_rn = orig_rn.replace(b'Base note.', b'Different origin edit.')
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('src/data/reviewer-notes.ts', conflict_orig_rn)
        self.commit_all('main conflict reviewer-notes')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'feature'], env=self.env, check=True)
        self.assertIsNone(self.mod._three_way_integrate_reviewed(self.root, 'src/data/reviewer-notes.ts', conflict_exp_rn, mb))

    def test_three_way_merge_python_page_registry_merges_disjoint_batches_and_rejects_overlap(self):
        base_py = (
            b'"""SEO pages."""\n'
            b'from __future__ import annotations\n'
            b'import importlib\n\n'
            b'PAGES = {}\n\n'
            b'def _register(path: str, title: str):\n'
            b'    PAGES[path] = title\n\n\n'
            b'# base batch\n'
            b'def _register_base_pages():\n'
            b'    _register("/guides/base", "Base")\n\n\n'
            b'_register_base_pages()\n'
        )
        orig_py = base_py + (
            b'\n\n# autocomplete batch\n'
            b'def _register_ac1209_pages():\n'
            b'    _register("/guides/ac-one", "AC One")\n\n\n'
            b'_register_ac1209_pages()\n'
        )
        exp_py = base_py + (
            b'\n\n# search-gap batch\n'
            b'def _register_sg1209_pages():\n'
            b'    _register("/guides/sg-two", "SG Two")\n\n\n'
            b'_register_sg1209_pages()\n'
        )
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('scripts/generate_seo_pages.py', base_py)
        self.commit_all('base generate_seo_pages')
        mb = subprocess.check_output(['git', '-C', str(self.root), 'rev-parse', 'HEAD'], text=True).strip()
        self.write_bytes('scripts/generate_seo_pages.py', orig_py)
        self.commit_all('main append ac1209')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'feature'], env=self.env, check=True)

        merged_py = self.mod._three_way_integrate_reviewed(self.root, 'scripts/generate_seo_pages.py', exp_py, mb)
        self.assertIsNotNone(merged_py)
        ns: dict = {}
        exec(merged_py.decode('utf-8'), ns)
        self.assertEqual(ns['PAGES'], {
            '/guides/base': 'Base',
            '/guides/ac-one': 'AC One',
            '/guides/sg-two': 'SG Two',
        })

        # Overlapping edit to the SAME function fails closed (returns None)
        conflict_exp = exp_py.replace(b'"Base"', b'"Feature Base"')
        conflict_orig = orig_py.replace(b'"Base"', b'"Origin Base"')
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('scripts/generate_seo_pages.py', conflict_orig)
        self.commit_all('main conflict generate_seo_pages')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'feature'], env=self.env, check=True)
        self.assertIsNone(self.mod._three_way_integrate_reviewed(self.root, 'scripts/generate_seo_pages.py', conflict_exp, mb))

    def test_three_way_integrate_python_registry_with_static_register_calls_and_legacy_dups(self):
        base_py = (
            b'from typing import Any\n'
            b'PAGES: dict[str, Any] = {}\n\n'
            b'def _register(path: str, title: str):\n'
            b'    PAGES[path] = title\n\n'
            b'def main():\n    pass\n\n'
            b'if __name__ == "__main__":\n    main()\n\n'
            b'def main():\n    pass\n\n'
            b'if __name__ == "__main__":\n    main()\n\n'
            b'_register(path="/labs/base", title="Base")\n'
            b'_register(path="/biomarkers/wbc-count", title="WBC Base")\n\n'
            b'def _register_kw1201_pages():\n    _register(path="/labs/k1", title="K1")\n\n'
            b'_register_kw1201_pages()\n'
        )
        orig_py = base_py + (
            b'\n\ndef _register_kw1215_pages():\n    _register(path="/labs/podcast", title="Podcast")\n\n'
            b'_register_kw1215_pages()\n'
        )
        exp_py = base_py.replace(b'title="WBC Base"', b'title="WBC 6.4"') + (
            b'\n\ndef _register_sg1215_pages():\n    _register(path="/labs/microalbumin", title="Micro")\n\n'
            b'_register_sg1215_pages()\n'
        )
        merged = self.mod._merge_python_page_registry(base_py, orig_py, exp_py)
        self.assertIsNotNone(merged)
        ns: dict = {}
        exec(merged.decode('utf-8'), ns)
        self.assertEqual(ns['PAGES'], {
            '/labs/base': 'Base',
            '/biomarkers/wbc-count': 'WBC 6.4',
            '/labs/k1': 'K1',
            '/labs/podcast': 'Podcast',
            '/labs/microalbumin': 'Micro',
        })
        orig_overlap = orig_py.replace(b'title="WBC Base"', b'title="WBC Main"')
        self.assertIsNone(self.mod._merge_python_page_registry(base_py, orig_overlap, exp_py))

    def test_three_way_integrate_reviewer_notes_utils_camel_case(self):
        base_ts = (
            b"export const REVIEWER_NOTES: Record<string, { label: string; note: string }> = {\n"
            b"  '/a/one/': {\n"
            b"    label: 'Take',\n"
            b"    note: 'One',\n"
            b"  },\n"
            b"\n};\n"
        )
        orig_ts = (
            b"export const REVIEWER_NOTES: Record<string, { label: string; note: string }> = {\n"
            b"  '/a/one/': {\n"
            b"    label: 'Take',\n"
            b"    note: 'One',\n"
            b"  },\n"
            b"  '/a/main/': {\n"
            b"    label: 'Take',\n"
            b"    note: 'Main',\n"
            b"  },\n"
            b"\n};\n"
        )
        exp_ts = (
            b"export const REVIEWER_NOTES: Record<string, { label: string; note: string }> = {\n"
            b"  '/a/one/': {\n"
            b"    label: 'Take',\n"
            b"    note: 'One',\n"
            b"  },\n"
            b"  '/a/feat/': {\n"
            b"    label: 'Take',\n"
            b"    note: 'Feat',\n"
            b"  },\n"
            b"\n};\n"
        )
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('src/utils/reviewerNotes.ts', base_ts)
        self.commit_all('base reviewerNotes.ts')
        mb = subprocess.check_output(['git', '-C', str(self.root), 'rev-parse', 'HEAD'], text=True).strip()
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-B', 'feature'], env=self.env, check=True)
        self.write_bytes('src/utils/reviewerNotes.ts', exp_ts)
        self.commit_all('feat reviewerNotes.ts')

        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('src/utils/reviewerNotes.ts', orig_ts)
        self.commit_all('main reviewerNotes.ts')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'feature'], env=self.env, check=True)

        merged = self.mod._three_way_integrate_reviewed(self.root, 'src/utils/reviewerNotes.ts', exp_ts, mb)
        self.assertIsNotNone(merged)
        merged_str = merged.decode('utf-8')
        self.assertIn("'/a/one/'", merged_str)
        self.assertIn("'/a/main/'", merged_str)
        self.assertIn("'/a/feat/'", merged_str)

        # MERGE_REVNOTES_PY preserves '\n\n}' before closing brace; semantic map equality accepts it.
        deploy_style = merged_str.replace("\n};\n", "\n\n};\n").encode('utf-8')
        self.assertTrue(self.mod._is_ts_record_map_path('src/utils/reviewerNotes.ts'))
        self.assertTrue(self.mod._ts_record_maps_equal(merged, deploy_style))

        # Conflicting edit to the same key still fails closed.
        conflict_exp = exp_ts.replace(b"note: 'One'", b"note: 'Feat One'")
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('src/utils/reviewerNotes.ts', orig_ts.replace(b"note: 'One'", b"note: 'Main One'"))
        self.commit_all('main conflict reviewerNotes.ts')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'feature'], env=self.env, check=True)
        self.assertIsNone(self.mod._three_way_integrate_reviewed(self.root, 'src/utils/reviewerNotes.ts', conflict_exp, mb))

    def test_three_way_integrate_python_reviewer_notes(self):
        import ast
        base_py = (
            '"""Reviewer notes."""\n'
            'from __future__ import annotations\n\n'
            'REVIEWER_NOTES: dict[str, dict[str, str]] = {\n'
            '    "/gi-bill/payment-schedule/": {\n'
            '        "label": "Publisher\'s Note",\n'
            '        "note": "Keep a cash buffer — first-term payments lag.",\n'
            '    },\n'
            '}\n\n\n'
            'def get_reviewer_note(path: str):\n'
            '    return REVIEWER_NOTES.get(path)\n'
        ).encode('utf-8')
        orig_py = (
            '"""Reviewer notes."""\n'
            'from __future__ import annotations\n\n'
            'REVIEWER_NOTES: dict[str, dict[str, str]] = {\n'
            '    "/gi-bill/payment-schedule/": {\n'
            '        "label": "Publisher\'s Note",\n'
            '        "note": "Keep a cash buffer — first-term payments lag.",\n'
            '    },\n'
            '    "/explainers/best-tsp-funds/": {\n'
            '        "label": "Publisher\'s Note",\n'
            '        "note": "Match allocation to your timeline.",\n'
            '    },\n'
            '}\n\n\n'
            'def get_reviewer_note(path: str):\n'
            '    return REVIEWER_NOTES.get(path)\n'
        ).encode('utf-8')
        exp_py = (
            '"""Reviewer notes."""\n'
            'from __future__ import annotations\n\n'
            'REVIEWER_NOTES: dict[str, dict[str, str]] = {\n'
            '    "/gi-bill/payment-schedule/": {\n'
            '        "label": "Publisher\'s Note",\n'
            '        "note": "Keep a cash buffer — first-term payments lag.",\n'
            '    },\n'
            '    "/explainers/fers-vs-tsp/": {\n'
            '        "label": "Publisher\'s Note",\n'
            '        "note": "Don’t pick survivor election on monthly pay alone.",\n'
            '    },\n'
            '}\n\n\n'
            'def get_reviewer_note(path: str):\n'
            '    return REVIEWER_NOTES.get(path)\n'
        ).encode('utf-8')
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('src/reviewer_notes.py', base_py)
        self.commit_all('base reviewer_notes.py')
        mb = subprocess.check_output(['git', '-C', str(self.root), 'rev-parse', 'HEAD'], text=True).strip()
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-B', 'feature'], env=self.env, check=True)
        self.write_bytes('src/reviewer_notes.py', exp_py)
        self.commit_all('feat reviewer_notes.py')

        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('src/reviewer_notes.py', orig_py)
        self.commit_all('main reviewer_notes.py')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'feature'], env=self.env, check=True)

        merged = self.mod._three_way_integrate_reviewed(self.root, 'src/reviewer_notes.py', exp_py, mb)
        self.assertIsNotNone(merged)
        merged_str = merged.decode('utf-8')
        ast.parse(merged_str)
        self.assertIn('"/gi-bill/payment-schedule/"', merged_str)
        self.assertIn('"/explainers/best-tsp-funds/"', merged_str)
        self.assertIn('"/explainers/fers-vs-tsp/"', merged_str)
        self.assertIn('def get_reviewer_note(path: str):', merged_str)
        self.assertTrue(self.mod._is_py_record_map_path('src/reviewer_notes.py'))
        blank_variant = merged_str.replace('\n}\n', '\n\n}\n').encode('utf-8')
        self.assertTrue(self.mod._record_maps_equal('src/reviewer_notes.py', merged, blank_variant))

        # Conflicting edit to the same Python key fails closed.
        conflict_exp = exp_py.replace(b'Keep a cash buffer', b'Feat cash buffer')
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'main'], env=self.env, check=True)
        self.write_bytes('src/reviewer_notes.py', orig_py.replace(b'Keep a cash buffer', b'Main cash buffer'))
        self.commit_all('main conflict reviewer_notes.py')
        subprocess.run(['git', '-C', str(self.root), 'push', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'fetch', '-q', 'origin', 'main'], env=self.env, check=True)
        subprocess.run(['git', '-C', str(self.root), 'checkout', '-qf', 'feature'], env=self.env, check=True)
        self.assertIsNone(self.mod._three_way_integrate_reviewed(self.root, 'src/reviewer_notes.py', conflict_exp, mb))


if __name__ == '__main__':
    unittest.main()
