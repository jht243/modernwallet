"""Failure-injection tests. Local bare Git remotes; no model or live publication."""
import importlib.util
import json
import os
import io
from contextlib import redirect_stdout
from pathlib import Path
import subprocess
import shutil
import tempfile
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('control', Path(__file__).with_name('routine_control.py'))
c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)


class Controller(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name); self.remote = self.base / 'remote.git'; self.root = self.base / 'worker'
        self.shell('git', 'init', '--bare', '--initial-branch=main', str(self.remote))
        self.shell('git', 'clone', str(self.remote), str(self.root))
        self.shell('git', '-C', str(self.root), 'config', 'user.name', 'fixture')
        self.shell('git', '-C', str(self.root), 'config', 'user.email', 'fixture@example.test')
        self.put('scripts/competitor-control.json', json.dumps({'utc_days': [0,1,2,3,4,5,6], 'utc_hour': 0}))
        self.put('scripts/routine_control.py', Path(c.__file__).read_text())
        self.put('.claude/tools/workflow-start.sh', '#!/bin/sh\n# Test fixture only. Real startup has separate tests.\nexit 0\n')
        self.put('page.html', '<main>Original page</main>')
        self.commit('initial'); self.shell('git', '-C', str(self.root), 'push', 'origin', 'HEAD:main')
        self.store = c.Store(self.root)
        c.atomic(self.store.local, {'session': 'native-root', 'active': False})
        self.start = c.begin(self.store, 'fresh-run', True)

    def shell(self, *args):
        return subprocess.check_output(args, stderr=subprocess.PIPE).decode().strip()

    def put(self, rel, data):
        p = self.root / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(data); return p

    def commit(self, message):
        self.shell('git', '-C', str(self.root), 'add', '.')
        self.shell('git', '-C', str(self.root), 'commit', '-m', message)
        return self.shell('git', '-C', str(self.root), 'rev-parse', 'HEAD')

    def state(self):
        return self.store.read()[1]

    def draft(self):
        c.candidate(self.store, '/answer/', 'reports/draft.md', 'generate')
        self.put('reports/draft.md', 'Original sourced draft')
        c.complete_candidate(self.store, '/answer/', 'reports/draft.md')

    def verdict(self, verdict='FAIL'):
        def change(s):
            x = s['candidates']['/answer/']
            x['reviews'].append({'agent': 'independent', 'verdict': verdict, 'digest': x['digest']})
            x['state'] = 'reviewed' if verdict == 'PASS' else 'needs-correction'
        self.store.mutate(change)

    def event(self, name, **kw):
        return {'hook_event_name': name, 'session_id': 'native-root', **kw}

    def test_canonical_identity_survives_renaming_and_metadata_deletion(self):
        self.draft()
        (self.root / 'reports/draft.md').unlink()
        with self.assertRaisesRegex(c.ControlError, 'already exists'):
            c.candidate(self.store, 'answer', 'reports/different-name.md', 'generate')

    def test_writer_mentioning_future_audit_does_not_become_a_reviewer(self):
        c.hook(self.store, self.event('PreToolUse', tool_name='Agent', tool_use_id='author',
            tool_input={'description': 'Phase 3 writer', 'prompt': 'Write the sourced draft. Later an independent reviewer will audit it.'}))
        self.assertFalse(self.state()['job']['tools']['author']['review'])

    def test_real_fixer_rejects_exhausted_cap_before_model_call(self):
        self.draft(); self.put('reports/findings.txt', 'Actual remaining findings')
        def exhausted(s):
            x = s['candidates']['/answer/']; x['reworks'] = 2; x['state'] = 'held'
        self.store.mutate(exhausted)
        import types
        spec = importlib.util.spec_from_file_location('gen_fixture', Path(__file__).parent / 'lib/content_gen.py')
        gen = importlib.util.module_from_spec(spec); spec.loader.exec_module(gen)
        args = types.SimpleNamespace(draft=str(self.root/'reports/draft.md'), format='markdown', slug='answer', prompt='', facts='', findings=str(self.root/'reports/findings.txt'), mindmap_manifest='fixture', mindmap_review='fixture', analysis_packet='fixture')
        with patch.object(gen, '_repo_root', return_value=self.root), patch.object(gen, 'mindmap_gate'), patch.object(gen, '_checker_call') as provider:
            with self.assertRaisesRegex(RuntimeError, 'terminal'):
                gen.cmd_fix(args)
            provider.assert_not_called()

    def test_active_writer_cannot_bypass_preparation_by_moving_output_paths(self):
        spec=importlib.util.spec_from_file_location('gen_unscoped',Path(__file__).parent/'lib/content_gen.py')
        gen=importlib.util.module_from_spec(spec);spec.loader.exec_module(gen)
        self.put('reports/plain-prompt.md','A prompt outside the Mindmap directory')
        self.put('reports/plain-system.md','Write only sourced content')
        with patch.object(gen,'_repo_root',return_value=self.root), patch.object(gen,'CALLER',''), patch.object(gen,'generate') as provider:
            with self.assertRaisesRegex(RuntimeError,'Active competitor writing requires'):
                gen.main(['write','--system',str(self.root/'reports/plain-system.md'),'--prompt',str(self.root/'reports/plain-prompt.md'),'--out',str(self.root/'reports/plain-draft.json'),'--slug','outside-scope'])
            provider.assert_not_called()
        self.assertNotIn('/outside-scope/',self.state()['candidates'])

    def test_long_command_result_is_durable_and_is_not_executed_twice(self):
        marker = self.root / 'reports/once.txt'
        marker.parent.mkdir(exist_ok=True)
        command = ['python3', '-c', 'from pathlib import Path; p=Path("reports/once.txt"); p.write_text(p.read_text()+"x" if p.exists() else "x"); print("actual output")']
        with redirect_stdout(io.StringIO()):
            self.assertEqual(c.run_command(self.store, 'native-build-operation', command), 0)
            self.assertEqual(c.run_command(self.store, 'native-build-operation', command), 0)
        self.assertEqual(marker.read_text(), 'x')
        receipt = self.state()['job']['commands']['native-build-operation']
        self.assertEqual(receipt['exit_code'], 0)
        self.assertIn('actual output', receipt['output_tail'])

    def test_existing_push_hook_is_preserved(self):
        path = self.store.local.parent / 'hooks/pre-push'
        # Replace the test controller wrapper with an existing native hook.
        marker = self.base / 'previous-hook-input'
        path.write_text('#!/bin/sh\ncat > ' + str(marker) + '\n'); path.chmod(0o755)
        c.install_push_hook(self.store)
        self.store.mutate(lambda s: s.update(native_hook_checked=True))
        self.assertIn(c.REF, marker.read_text())

    def clock_config(self):
        self.put('scripts/competitor-control.json', json.dumps({'utc_days': [2,4,6], 'utc_hour': 2,
            'repo': 'fixture/repo', 'wake_issue': 7, 'start_after': '2026-11-05T04:00:00Z'}))

    def test_watchdog_stays_quiet_while_a_worker_has_a_lease(self):
        self.clock_config()
        with patch.object(c.urllib.request, 'urlopen') as api:
            self.assertEqual(c.wake(self.store, 'fixture-token')['action'], 'busy')
            api.assert_not_called()

    def test_watchdog_wakes_an_expired_job_and_throttles_repeated_events(self):
        self.clock_config(); self.store.mutate(lambda s: s['job'].update(lease_until=0))
        response = io.StringIO(json.dumps({'number': 7, 'title': 'competitor-control-wakeup-v1'})); response.status = 200
        with patch.object(c.urllib.request, 'urlopen', return_value=response) as api:
            self.assertEqual(c.wake(self.store, 'fixture-token')['action'], 'wake')
            self.assertEqual(c.wake(self.store, 'fixture-token')['action'], 'throttled')
            api.assert_called_once()

    def test_watchdog_does_not_backfill_preinstallation_harvests(self):
        self.clock_config(); self.store.mutate(lambda s: s.update(job=None))
        now = c.dt.datetime(2026,11,5,5,tzinfo=c.dt.timezone.utc).timestamp()
        with patch.object(c.urllib.request, 'urlopen') as api:
            self.assertEqual(c.wake(self.store, 'fixture-token', now)['action'], 'idle')
            api.assert_not_called()

    def test_watchdog_recovers_a_launch_that_died_before_begin(self):
        self.clock_config(); self.store.mutate(lambda s: s.update(job=None, slots=[]))
        now = c.dt.datetime(2026,11,7,5,tzinfo=c.dt.timezone.utc).timestamp()
        response = io.StringIO(json.dumps({'number': 7, 'title': 'competitor-control-wakeup-v1'})); response.status = 200
        with patch.object(c.urllib.request, 'urlopen', return_value=response):
            self.assertEqual(c.wake(self.store, 'fixture-token', now)['action'], 'wake')
        self.assertEqual(self.state()['requested_slot'], '2026-11-07:2')
        self.assertEqual(c.begin(self.store, 'recovered-startup', False)['action'], 'start')
        self.assertIn('2026-11-07:2', self.state()['slots'])

    def test_third_fix_is_rejected_before_any_provider_admission(self):
        self.draft()
        for n in range(2):
            self.verdict()
            c.candidate(self.store, 'answer', 'reports/draft.md', 'fix')
            self.put('reports/draft.md', 'Sourced targeted correction ' + str(n))
            c.complete_candidate(self.store, 'answer', 'reports/draft.md')
        self.verdict()
        with self.assertRaisesRegex(c.ControlError, 'budget exhausted'):
            c.candidate(self.store, 'answer', 'reports/draft.md', 'fix')
        self.assertEqual(self.state()['candidates']['/answer/']['reworks'], 2)

    def test_published_page_can_get_a_new_approved_expansion_without_erasing_history(self):
        self.draft(); self.verdict('PASS')
        def published(s):
            x=s['candidates']['/answer/']; x.update(state='published', reworks=2)
            s['job']['id']='next-approved-update'
        self.store.mutate(published)
        new=c.candidate(self.store, 'answer', 'reports/new-section.md', 'expand')
        self.assertEqual(new['version'], 2)
        self.assertEqual(new['reworks'], 0)
        self.assertEqual(new['history'][0]['reworks'], 2)
        self.assertEqual(new['history'][0]['state'], 'published')
        self.assertEqual(new['job_id'], 'next-approved-update')

    def test_held_candidate_cannot_reset_through_expansion(self):
        self.draft(); self.store.mutate(lambda s:s['candidates']['/answer/'].update(state='held',reworks=2))
        with self.assertRaisesRegex(c.ControlError, 'already exists'):
            c.candidate(self.store, 'answer', 'reports/new-name.md', 'expand')

    def test_distinct_unreviewed_sections_share_one_candidate_and_cannot_duplicate_output(self):
        self.draft()
        c.candidate(self.store, 'answer', 'reports/section-two.md', 'expand')
        self.put('reports/section-two.md','A distinct pre-approved section')
        c.complete_candidate(self.store,'answer','reports/section-two.md')
        x=self.state()['candidates']['/answer/']
        self.assertEqual(x['files'], ['reports/draft.md','reports/section-two.md'])
        self.assertEqual(x['reworks'],0)
        with self.assertRaisesRegex(c.ControlError,'already exists'):
            c.candidate(self.store,'answer','reports/section-two.md','expand')

    def test_old_published_temp_files_do_not_block_later_records_publication(self):
        self.draft(); self.verdict('PASS')
        def finished(s):
            s['candidates']['/answer/']['state']='published'; s['job']['id']='next-job'
        self.store.mutate(finished)
        (self.root/'reports/draft.md').unlink()
        base=self.shell('git','-C',str(self.root),'rev-parse','HEAD')
        self.put('reports/next-run.md','Actual later progress');head=self.commit('later records')
        c.release_check(self.store,f'HEAD {head} refs/heads/main {base}\n')

    def test_model_facing_state_does_not_dump_history_or_pending_source_maps(self):
        self.draft()
        state=self.state(); state['candidates']['/answer/']['history']=[{'large':'OLD_HISTORY_SENTINEL'*1000}]
        state['job']['tools']['native-task']={'status':'pending','before':{'huge':'SOURCE_MAP_SENTINEL'*1000},'agent':'real-native-id'}
        result=json.dumps(c.display(state))
        self.assertNotIn('OLD_HISTORY_SENTINEL',result)
        self.assertNotIn('SOURCE_MAP_SENTINEL',result)
        self.assertIn('real-native-id',result)
        self.assertIsNone(c.display({'version':1,'job':None,'candidates':{}})['job'])

    def test_stop_cannot_drop_an_unfinished_job_and_failure_releases_lease(self):
        self.assertEqual(c.hook(self.store, self.event('Stop', stop_hook_active=True)), {})
        result = c.hook(self.store, self.event('Stop', stop_hook_active=False))
        self.assertEqual(result['decision'], 'block')
        c.hook(self.store, self.event('StopFailure', error='API unavailable'))
        self.assertEqual(self.state()['job']['lease_until'], 0)

    def test_second_worker_cannot_steal_live_lease(self):
        c.atomic(self.store.local, {'session': 'another-native-root', 'active': False})
        result = c.begin(self.store, 'different-run', True)
        self.assertEqual(result['action'], 'busy')
        self.assertEqual(self.state()['job']['owner'], 'native-root')

    def test_expired_session_reuses_saved_artifacts_without_repaying(self):
        self.draft()
        c.candidate(self.store, '/uncertain/', 'reports/uncertain.md', 'generate')
        self.store.mutate(lambda s: s['job'].update(lease_until=0, next='EXACT CHECKPOINT: validate the preserved rendered review'))
        (self.root / 'reports/draft.md').unlink()
        c.atomic(self.store.local, {'session': 'replacement-root', 'active': False})
        result = c.begin(self.store, 'new-startup-run', False)
        self.assertEqual(result['action'], 'resume')
        self.assertEqual((self.root / 'reports/draft.md').read_text(), 'Original sourced draft')
        self.assertEqual(self.state()['job']['id'], 'fresh-run')
        self.assertIn('EXACT CHECKPOINT: validate the preserved rendered review', self.state()['job']['next'])
        self.assertEqual(self.state()['candidates']['/uncertain/']['state'], 'deferred')

    def test_mutations_have_compare_and_swap_under_concurrency(self):
        self.store.mutate(lambda s: s.update(counter=0))
        def increment(_):
            c.Store(self.root).mutate(lambda s: s.update(counter=s['counter'] + 1))
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(increment, range(3)))
        self.assertEqual(self.state()['counter'], 3)

    def reviewer(self):
        result = c.hook(self.store, self.event('PreToolUse', tool_name='Agent', tool_use_id='task-1',
            tool_input={'prompt': 'Independent Phase 4 audit', 'run_in_background': True}))
        self.assertFalse(result['hookSpecificOutput']['updatedInput']['run_in_background'])
        c.hook(self.store, self.event('SubagentStart', agent_id='native-reviewer', agent_type='general-purpose'))
        return self.state()['job']['tools']['task-1']

    def test_reviewers_have_enforced_content_read_only_and_receipt_provenance(self):
        self.draft(); task = self.reviewer()
        for tool, inp in [('Edit', {'file_path': str(self.root / 'page.html')}), ('Bash', {'command': 'python writer.py'})]:
            denied = c.hook(self.store, self.event('PreToolUse', agent_id='native-reviewer', tool_name=tool, tool_input=inp))
            self.assertEqual(denied['hookSpecificOutput']['permissionDecision'], 'deny')
        denied = c.hook(self.store, self.event('PreToolUse', tool_name='Write', tool_input={'file_path': str(self.root / task['receipt'])}))
        self.assertEqual(denied['hookSpecificOutput']['permissionDecision'], 'deny')
        x = self.state()['candidates']['/answer/']
        data = {'verdict': 'PASS', 'findings': [], 'candidates': [{'identity': '/answer/', 'path': x['path'], 'sha256': x['digest'], 'verdict': 'PASS'}]}
        self.put(task['receipt'], json.dumps(data))
        c.hook(self.store, self.event('PostToolUse', agent_id='native-reviewer', tool_name='Write', tool_input={'file_path': str(self.root / task['receipt'])}))
        c.hook(self.store, self.event('SubagentStop', agent_id='native-reviewer'))
        x = self.state()['candidates']['/answer/']
        self.assertEqual(x['state'], 'reviewed')
        self.assertEqual(x['reviews'][-1]['agent'], 'native-reviewer')

    def test_changed_content_invalidates_a_review(self):
        self.draft(); task = self.reviewer(); x = self.state()['candidates']['/answer/']
        self.put(task['receipt'], json.dumps({'verdict': 'PASS', 'findings': [], 'candidates': [
            {'identity': '/answer/', 'path': x['path'], 'sha256': x['digest'], 'verdict': 'PASS'}]}))
        c.hook(self.store, self.event('PostToolUse', agent_id='native-reviewer', tool_name='Write', tool_input={'file_path': str(self.root / task['receipt'])}))
        self.put('page.html', 'Reviewer edited content')
        c.hook(self.store, self.event('SubagentStop', agent_id='native-reviewer'))
        self.assertEqual(self.state()['candidates']['/answer/']['reviews'][-1]['verdict'], 'INVALID')
        self.assertEqual(self.state()['candidates']['/answer/']['state'], 'needs-independent-review')

    def test_a_new_review_cannot_release_a_candidate_already_held_at_the_limit(self):
        self.draft(); self.store.mutate(lambda s:s['candidates']['/answer/'].update(state='held',reworks=2))
        task=self.reviewer(); x=self.state()['candidates']['/answer/']
        self.put(task['receipt'],json.dumps({'verdict':'PASS','findings':[],'candidates':[{'identity':'/answer/','path':x['path'],'sha256':x['digest'],'verdict':'PASS'}]}))
        c.hook(self.store,self.event('PostToolUse',agent_id='native-reviewer',tool_name='Write',tool_input={'file_path':str(self.root/task['receipt'])}))
        c.hook(self.store,self.event('SubagentStop',agent_id='native-reviewer'))
        x=self.state()['candidates']['/answer/']
        self.assertEqual(x['state'],'held')
        self.assertFalse(x['reviews'][-1]['release_eligible'])
        self.assertEqual(x['reworks'],2)

    def test_missing_review_receipt_cannot_become_a_verdict(self):
        self.draft(); self.reviewer()
        with self.assertRaisesRegex(c.ControlError, 'actual structured review'):
            c.hook(self.store, self.event('SubagentStop', agent_id='native-reviewer'))
        self.assertEqual(self.state()['job']['tools']['task-1']['status'], 'pending')

    def test_paired_delivery_is_limited_to_the_native_reviewers_own_receipt(self):
        task=self.reviewer()
        command='python3 .claude/tools/workflow-delivery-serial.local.py --run-dir '+task['preflight_dir']+' --part 1'
        event=self.event('PreToolUse',agent_id='native-reviewer',tool_name='Bash',tool_input={'command':command})
        allowed=c.hook(self.store,event)['hookSpecificOutput']
        self.assertEqual(allowed['permissionDecision'],'allow')
        self.assertIn('workflow-delivery-serial.local.py',allowed['updatedInput']['command'])
        for bad in [command+'; touch page.html',command.replace(task['preflight_dir'],'reports/other'),command.replace('workflow-delivery-serial.local.py','other.py')]:
            event['tool_input']['command']=bad
            self.assertEqual(c.hook(self.store,event)['hookSpecificOutput']['permissionDecision'],'deny')

    def test_native_light_ceiling_holds_the_first_actual_fail(self):
        self.draft();task=self.reviewer();x=self.state()['candidates']['/answer/']
        self.put(task['receipt'],json.dumps({'verdict':'FAIL','findings':['Unresolved original finding'],'candidates':[{'identity':'/answer/','path':x['path'],'sha256':x['digest'],'verdict':'FAIL'}]}))
        c.hook(self.store,self.event('PostToolUse',agent_id='native-reviewer',tool_name='Write',tool_input={'file_path':str(self.root/task['receipt'])}))
        with patch.object(c,'native_review_ceiling',return_value=1):
            c.hook(self.store,self.event('SubagentStop',agent_id='native-reviewer'))
        result=self.state()['candidates']['/answer/']
        self.assertEqual(result['state'],'held');self.assertEqual(len(result['reviews']),1)
        with self.assertRaises(c.ControlError):c.candidate(self.store,'/answer/','reports/fix.md','fix')

    def test_layer3_native_limit_releases_only_the_reviewed_blob(self):
        source=Path(c.__file__).resolve().parents[1]/'.claude/tools/content-review-policy.py'
        self.put('.claude/tools/content-review-policy.py',source.read_text())
        self.put('.claude/content-review-policy.json',json.dumps({'version':'risk-review-budget-2026-11-08.1','siteId':'jht243/layer3labs','defaultProfile':'standard','minimumProfile':'standard','roundLimits':{'light':1,'standard':2,'high':3},'releaseAtAuditLimit':True}))
        self.draft()
        self.put('page.html','<main>Fixture with retained editorial finding</main>')
        c.main(['--root',str(self.root),'bind','--identity','answer','page.html'])
        self.verdict('FAIL')
        self.assertEqual(self.state()['candidates']['/answer/']['state'],'needs-correction')
        task=self.reviewer()
        current=self.state()['candidates']['/answer/']
        self.put(task['receipt'],json.dumps({'verdict':'FAIL','findings':['Retained finding'],'candidates':[{'identity':'/answer/','path':current['path'],'sha256':current['digest'],'verdict':'FAIL'}]}))
        c.hook(self.store,self.event('PostToolUse',agent_id='native-reviewer',tool_name='Write',tool_input={'file_path':str(self.root/task['receipt'])}))
        c.hook(self.store,self.event('SubagentStop',agent_id='native-reviewer'))
        candidate=self.state()['candidates']['/answer/']
        self.assertEqual(candidate['state'],'reviewed')
        self.assertEqual([v['verdict'] for v in candidate['reviews']],['FAIL','FAIL'])
        base=self.shell('git','-C',str(self.root),'rev-parse','HEAD')
        self.shell('git','-C',str(self.root),'add','page.html')
        self.shell('git','-C',str(self.root),'commit','-m','release fixture')
        head=self.shell('git','-C',str(self.root),'rev-parse','HEAD')
        c.release_check(self.store,f'HEAD {head} refs/heads/main {base}\n')
        self.put('page.html','changed after audit')
        with self.assertRaises(c.ControlError):
            c.release_check(self.store,f'HEAD {head} refs/heads/main {base}\n')

    def test_configured_fleet_site_obeys_same_native_capped_release(self):
        self.put('.claude/content-review-policy.json',json.dumps({'siteId':'jht243/another-site','canonicalHosts':['example.org','www.example.org'],'roundLimits':{'light':1,'standard':2,'high':3},'releaseAtAuditLimit':True}))
        with patch.object(c,'native_review_ceiling',return_value=2):
            self.assertTrue(c.native_release_eligible(self.store,{'reviews':[{'verdict':'FAIL'},{'verdict':'FAIL'}]}))
            self.assertTrue(c.native_release_eligible(self.store,{'reviews':[{'verdict':'FAIL'},{'verdict':'PASS'},{'verdict':'FAIL'}]}))
            self.assertFalse(c.native_release_eligible(self.store,{'reviews':[{'verdict':'FAIL'}]}))

    def test_open_handoff_pending_review_reopens_held_candidate_and_wakes_on_new_head(self):
        self.clock_config()
        self.draft()
        self.put('reports/competitor-monitor/run-2026-11-14-resume-held.md', 'Stale held summary')
        self.store.mutate(lambda s: (
            s['candidates']['/answer/'].update(
                state='held', reworks=2, job_id='old-job',
                path='reports/mindmap-pass/2026-11-10-competitor-abc/drafts/answer.json',
                disposition_evidence='reports/competitor-monitor/run-2026-11-14-resume-held.md',
            ),
            s['job'].update(status='held', lease_until=0, head_oid='0' * 40),
            s.update(slots=['2026-11-14:2'], clock={'day': '2026-11-14', 'attempts': 3, 'after': 9999999999.0}),
        ), ['reports/competitor-monitor/run-2026-11-14-resume-held.md'])
        (self.root / 'reports/competitor-monitor/run-2026-11-14-resume-held.md').unlink()
        fake_handoff = {
            'has_open': True,
            'pending_reviews': [{'route': '/explainers/answer', 'jobId': 'competitor-abc', 'round': 3}],
            'publication_gaps': [],
        }
        now = c.dt.datetime(2026, 11, 14, 21, tzinfo=c.dt.timezone.utc).timestamp()
        response = io.StringIO(json.dumps({'number': 7, 'title': 'competitor-control-wakeup-v1'})); response.status = 200
        with patch.object(c, '_open_handoff_state', return_value=fake_handoff), patch.object(c.urllib.request, 'urlopen', return_value=response) as api:
            self.assertEqual(c.wake(self.store, 'fixture-token', now)['action'], 'wake')
            self.assertEqual(c.wake(self.store, 'fixture-token', now)['action'], 'throttled')
            api.assert_called_once()
            res = c.begin(self.store, 'handoff-recovery-run', False)
            self.assertEqual(res['action'], 'start')
            self.assertIn('OPEN COMPETITOR INTAKE RECOVERY', res['next'])
            self.assertFalse((self.root / 'reports/competitor-monitor/run-2026-11-14-resume-held.md').exists())
            self.put('reports/competitor-monitor/new-hold.md', 'Attempted premature hold')
            with self.assertRaisesRegex(c.ControlError, 'unrecorded pending content-review-policy round'):
                c.main(['--root', str(self.root), 'disposition', '--identity', '/answer/', '--status', 'held', '--evidence', 'reports/competitor-monitor/new-hold.md'])
        cand = self.state()['candidates']['/answer/']
        self.assertEqual(cand['state'], 'needs-independent-review')
        self.assertNotIn('disposition_evidence', cand)
        self.assertEqual(cand['job_id'], 'handoff-recovery-run')
        self.assertEqual(cand['reworks'], 2)
        # Also verify handoff-audit-*.json is auto-sealed in `before` for reviewer_preflight --handoff
        self.put('reports/mindmap-pass/2026-11-10-competitor-abc/handoff-audit-r3.json', '{"jobId":"competitor-abc","routes":["/explainers/answer"]}')
        self.put('.claude/commands/fixture-audit.md', 'Fixture instruction')
        task = self.reviewer()
        cmd = 'python3 .claude/tools/workflow-preflight.py prepare --phase audit --instruction .claude/commands/fixture-audit.md --handoff reports/mindmap-pass/2026-11-10-competitor-abc/handoff-audit-r3.json --run-dir ' + task['preflight_dir']
        allowed = c.hook(self.store, self.event('PreToolUse', agent_id='native-reviewer', tool_name='Bash', tool_input={'command': cmd}))['hookSpecificOutput']
        self.assertEqual(allowed['permissionDecision'], 'allow')
        self.assertIn('--handoff reports/mindmap-pass/2026-11-10-competitor-abc/handoff-audit-r3.json', allowed['updatedInput']['command'])

    def test_standard_does_not_buy_a_second_fix_after_its_second_review(self):
        self.draft();self.verdict();self.verdict()
        with patch.object(c,'native_review_ceiling',return_value=2):
            with self.assertRaisesRegex(c.ControlError,'budget exhausted'):
                c.candidate(self.store,'/answer/','reports/fix.md','fix')
        self.assertEqual(self.state()['candidates']['/answer/']['reworks'],0)

    def test_native_policy_uses_actual_site_floor_and_escalates_claims(self):
        source=Path(c.__file__).resolve().parents[1]/'.claude/tools/content-review-policy.py'
        self.put('.claude/tools/content-review-policy.py',source.read_text())
        self.put('.claude/content-review-policy.json',json.dumps({'version':'risk-review-budget-2026-11-08.1','siteId':'fixture','defaultProfile':'light','minimumProfile':'light','roundLimits':{'light':1,'standard':2,'high':3}}))
        path=self.put('reports/private-draft.md','A fictional reading guide, with no consequential advice.')
        candidate={'path':str(path.relative_to(self.root)),'reviews':[],'reworks':0}
        self.assertEqual(c.native_review_ceiling(self.store,candidate),1)
        path.write_text('Medical advice: take this prescribed medication dosage to treat illness.')
        self.assertEqual(c.native_review_ceiling(self.store,candidate),3)
        path.write_text('A fictional reading guide again.')
        self.assertEqual(c.native_review_ceiling(self.store,candidate),3)

    def test_reviewer_internal_application_is_new_json_only(self):
        task=self.reviewer(); path=self.root/task['preflight_dir']/'application.json'
        event=self.event('PreToolUse',agent_id='native-reviewer',tool_name='Write',tool_input={'file_path':str(path)})
        self.assertNotEqual(c.hook(self.store,event).get('hookSpecificOutput',{}).get('permissionDecision'),'deny')
        self.put(str(path.relative_to(self.root)), '{}')
        self.assertEqual(c.hook(self.store,event)['hookSpecificOutput']['permissionDecision'],'deny')
        event['tool_input']['file_path']=str(self.root/'page.html')
        self.assertEqual(c.hook(self.store,event)['hookSpecificOutput']['permissionDecision'],'deny')

    def test_reviewer_can_run_only_the_canonical_preflight_in_its_own_directory(self):
        task=self.reviewer(); self.put('.claude/commands/fixture-audit.md','Fixture instruction')
        command='python3 .claude/tools/workflow-preflight.py prepare --phase audit --instruction .claude/commands/fixture-audit.md --run-dir '+task['preflight_dir']+' --actor guessed-actor --run-id guessed-run --cloud'
        event=self.event('PreToolUse',agent_id='native-reviewer',tool_name='Bash',tool_input={'command':command})
        result=c.hook(self.store,event)['hookSpecificOutput']
        self.assertEqual(result['permissionDecision'],'allow')
        self.assertIn('--actor native-reviewer',result['updatedInput']['command'])
        self.assertIn('--run-id fresh-run',result['updatedInput']['command'])
        for bad in [command+'; touch page.html',command.replace(task['preflight_dir'],'reports/other-input'),command.replace('workflow-preflight.py','other-helper.py')]:
            denied=c.hook(self.store,self.event('PreToolUse',agent_id='native-reviewer',tool_name='Bash',tool_input={'command':bad}))
            self.assertEqual(denied['hookSpecificOutput']['permissionDecision'],'deny')
        denied=c.hook(self.store,self.event('PreToolUse',agent_id='native-reviewer',tool_name='mcp__database__update',tool_input={}))
        self.assertEqual(denied['hookSpecificOutput']['permissionDecision'],'deny')

    def test_native_export_cannot_turn_a_read_path_into_a_write_permission(self):
        self.draft()
        c.hook(self.store,self.event('PreToolUse',tool_name='Agent',tool_use_id='export-task',tool_input={'description':'Independent Phase 4 reviewer','prompt':'Independent review\nREVIEW_RECEIPT: reports/audit-result.json\n\nRead reports/draft.md.'}))
        c.hook(self.store,self.event('SubagentStart',agent_id='native-reviewer'))
        task=self.state()['job']['tools']['export-task'];self.assertEqual(task['native_receipts'],['reports/audit-result.json'])
        x=self.state()['candidates']['/answer/']
        self.put(task['receipt'],json.dumps({'verdict':'PASS','findings':[],'candidates':[{'identity':'/answer/','path':x['path'],'sha256':x['digest'],'verdict':'PASS'}],'native_receipts':[{'path':'reports/draft.md','content':'Unauthorized replacement'}]}))
        c.hook(self.store,self.event('PostToolUse',agent_id='native-reviewer',tool_name='Write',tool_input={'file_path':str(self.root/task['receipt'])}))
        with self.assertRaisesRegex(c.ControlError,'not in the independent reviewer assignment'):
            c.hook(self.store,self.event('SubagentStop',agent_id='native-reviewer'))
        self.assertEqual((self.root/'reports/draft.md').read_text(),'Original sourced draft')
        self.assertEqual(self.state()['job']['tools']['export-task']['status'],'pending')

    def test_resumed_reviewer_uses_the_new_task_receipt(self):
        c.hook(self.store,self.event('PreToolUse',tool_name='Agent',tool_use_id='task-1',tool_input={'description':'Independent chart reviewer','prompt':'REVIEW_RECEIPT: reports/chart-review.json\n\nIndependent audit'}))
        c.hook(self.store,self.event('SubagentStart',agent_id='native-reviewer'))
        task=self.state()['job']['tools']['task-1']
        range_cmd='python3 .claude/tools/workflow-delivery-serial.local.py --run-dir '+str(self.root/task['preflight_dir'])+' --part 1 --through 3'
        range_res=c.hook(self.store,self.event('PreToolUse',agent_id='native-reviewer',tool_name='Bash',tool_input={'command':range_cmd}))['hookSpecificOutput']
        self.assertEqual(range_res['permissionDecision'],'allow')
        self.assertIn('--run-dir '+task['preflight_dir'],range_res['updatedInput']['command'])
        self.assertIn('--through 3',range_res['updatedInput']['command'])
        hb_res=c.hook(self.store,self.event('PreToolUse',agent_id='native-reviewer',tool_name='SubagentHandback',tool_input={}))
        self.assertNotEqual(hb_res.get('hookSpecificOutput',{}).get('permissionDecision'),'deny')
        self.put(task['receipt'],json.dumps({'verdict':'FAIL','findings':['CR1-F1'],'candidates':[],'native_receipts':[{'path':'reports/chart-review.json','content':{'verdict':'FAIL','findings':['CR1-F1']}}]}))
        c.hook(self.store,self.event('PostToolUse',agent_id='native-reviewer',tool_name='Write',tool_input={'file_path':str(self.root/task['receipt'])}))
        c.hook(self.store,self.event('SubagentStop',agent_id='native-reviewer'))
        c.hook(self.store,self.event('PreToolUse',tool_name='Agent',tool_use_id='task-2',tool_input={'description':'Continue','prompt':'Deliver receipt','resume':'native-reviewer'}))
        new=self.state()['job']['tools']['task-2']
        self.assertTrue(new['review'])
        self.assertEqual(new['agent'],'native-reviewer')
        self.assertEqual(new['native_receipts'],['reports/chart-review.json'])
        for target_receipt in (task['receipt'],new['receipt']):
            result=c.hook(self.store,self.event('PreToolUse',agent_id='native-reviewer',tool_name='Write',tool_input={'file_path':str(self.root/target_receipt)}))
            self.assertNotEqual(result.get('hookSpecificOutput',{}).get('permissionDecision'),'deny')
        self.put(new['receipt'],json.dumps({'verdict':'FAIL','findings':['CR1-F1'],'candidates':[],'native_receipts':[{'path':'reports/chart-review.json','content':'Full content identical to native_receipts[0].content in task-1.json'}]}))
        c.hook(self.store,self.event('PostToolUse',agent_id='native-reviewer',tool_name='Write',tool_input={'file_path':str(self.root/new['receipt'])}))
        c.hook(self.store,self.event('SubagentStop',agent_id='native-reviewer'))
        self.assertEqual(self.state()['job']['tools']['task-2']['status'],'complete')
        self.assertEqual(json.loads((self.root/'reports/chart-review.json').read_text())['verdict'],'FAIL')

    def test_report_inputs_are_sealed_during_review_and_declared_receipts_export(self):
        self.draft();self.put('reports/brief.json','{"fact":"original"}')
        c.hook(self.store,self.event('PreToolUse',tool_name='Agent',tool_use_id='inputs-task',tool_input={'description':'Independent reviewer','prompt':'Independent review\nREVIEW_RECEIPT: reports/audit-result.json\n\nRead reports/brief.json.'}))
        c.hook(self.store,self.event('SubagentStart',agent_id='native-reviewer'))
        task=self.state()['job']['tools']['inputs-task'];x=self.state()['candidates']['/answer/']
        receipt={'verdict':'PASS','findings':[],'candidates':[{'identity':'/answer/','path':x['path'],'sha256':x['digest'],'verdict':'PASS'}],'native_receipts':[{'path':'reports/audit-result.json','content':{'verdict':'PASS','kind':'fixture'}}]}
        self.put(task['receipt'],json.dumps(receipt));c.hook(self.store,self.event('PostToolUse',agent_id='native-reviewer',tool_name='Write',tool_input={'file_path':str(self.root/task['receipt'])}))
        self.put('reports/brief.json','{"fact":"changed after review started"}')
        c.hook(self.store,self.event('SubagentStop',agent_id='native-reviewer'))
        self.assertEqual(self.state()['candidates']['/answer/']['reviews'][-1]['verdict'],'INVALID')
        self.assertFalse((self.root/'reports/audit-result.json').exists())

    def test_unreviewed_publication_is_blocked_but_records_can_land(self):
        base = self.shell('git', '-C', str(self.root), 'rev-parse', 'HEAD')
        self.put('reports/progress.md', 'Actual checkpoint')
        head = self.commit('records only')
        c.release_check(self.store, f'HEAD {head} refs/heads/main {base}\n')
        self.put('page.html', 'Unreviewed source')
        head = self.commit('unsafe source')
        with self.assertRaisesRegex(c.ControlError, 'no exact independent reviewed binding'):
            c.release_check(self.store, f'HEAD {head} refs/heads/main {base}\n')

    def test_reviewed_source_can_publish_and_a_different_committed_blob_cannot(self):
        # A synthetic page in a disposable bare remote, not a live article or
        # a claim that an editorial/professional review was performed.
        self.draft(); self.put('page.html','<main>Exact reviewed fixture bytes</main>')
        c.main(['--root',str(self.root),'bind','--identity','answer','page.html'])
        self.verdict('PASS')
        approved=self.commit('reviewed fixture')
        self.shell('git','-C',str(self.root),'push','origin','HEAD:main')
        self.assertEqual(self.shell('git','--git-dir',str(self.remote),'rev-parse','main'),approved)
        self.put('page.html','<main>Unreviewed committed bytes</main>');tampered=self.commit('tampered fixture')
        self.put('page.html','<main>Exact reviewed fixture bytes</main>')
        with self.assertRaisesRegex(c.ControlError,'no exact independent reviewed binding'):
            c.release_check(self.store,f'HEAD {tampered} refs/heads/main {approved}\n')

    def test_no_secret_artifacts_are_persisted(self):
        self.put('reports/unsafe.md', 'sk-proj-' + 's' * 40)
        with self.assertRaisesRegex(c.ControlError, 'Sensitive'):
            self.store.mutate(lambda s: None, ['reports/unsafe.md'])

    def test_source_ref_is_really_refreshed(self):
        # The local tracking ref is deliberately stale before begin.
        old = self.shell('git', '-C', str(self.root), 'rev-parse', 'HEAD')
        self.put('reports/new-baseline.md', 'Published elsewhere')
        live = self.commit('main moved')
        self.shell('git', '-C', str(self.root), 'push', 'origin', 'HEAD:main')
        self.shell('git', '-C', str(self.root), 'update-ref', 'refs/remotes/origin/main', old)
        c.begin(self.store, 'same-run', False)
        self.assertEqual(self.shell('git', '-C', str(self.root), 'rev-parse', 'origin/main'), live)

    def test_startup_drains_a_large_worktree_inventory_without_sigpipe(self):
        # The freshness checker is a fixture here: this test isolates the shell
        # inventory plumbing, not source freshness or a production PASS receipt.
        self.put('.claude/tools/worktree-freshness.py', 'print("inventory-consumed")\n')
        bindir = self.base / 'bin'; bindir.mkdir()
        fake = bindir / 'git'
        fake.write_text('#!/usr/bin/env python3\nimport os,sys\n'
            'if "worktree" in sys.argv and "list" in sys.argv:\n'
            ' print("worktree " + ' + repr(str(self.root)) + ')\n'
            ' sys.stdout.write("worktree /fixture/" + ("x" * 250) + "\\n\\n")\n'
            ' for i in range(30000): print("worktree /fixture/" + str(i) + "x" * 250 + "\\n")\n'
            'else: os.execv(' + repr(shutil.which('git')) + ', ["git",*sys.argv[1:]])\n')
        fake.chmod(0o755)
        env = dict(os.environ, PATH=str(bindir) + os.pathsep + os.environ['PATH'])
        for key in ['CI', 'CLAUDE_CODE_REMOTE', 'RENDER_GIT_COMMIT']:
            env.pop(key, None)
        startup = Path(__file__).resolve().parents[1] / '.claude/tools/workflow-start.sh'
        result = subprocess.run(['bash', str(startup)], cwd=self.root, env=env, capture_output=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stderr.decode())
        self.assertIn(b'inventory-consumed', result.stdout)


    def test_reviewer_and_denied_dispatch_do_not_deadlock_subagent_start_or_stop(self):
        self.draft()
        # First dispatch is registered in PreToolUse, then denied before SubagentStart
        c.hook(self.store, self.event('PreToolUse', tool_name='Agent', tool_use_id='denied-1',
            tool_input={'description': 'Phase 3 writer', 'prompt': 'Write draft'}))
        # Second dispatch actually starts
        c.hook(self.store, self.event('PreToolUse', tool_name='Agent', tool_use_id='started-2',
            tool_input={'description': 'Independent Phase 4 reviewer', 'prompt': 'Independent review'}))
        c.hook(self.store, self.event('SubagentStart', agent_id='native-reviewer'))
        self.assertEqual(self.state()['job']['tools']['denied-1']['status'], 'interrupted')
        task = self.state()['job']['tools']['started-2']
        self.assertEqual(task['agent'], 'native-reviewer')
        x = self.state()['candidates']['/answer/']
        self.put(task['receipt'], json.dumps({'verdict': 'PASS', 'findings': [], 'candidates': [{'identity': '/answer/', 'path': x['path'], 'sha256': x['digest'], 'verdict': 'PASS'}]}))
        c.hook(self.store, self.event('PostToolUse', agent_id='native-reviewer', tool_name='Write', tool_input={'file_path': str(self.root / task['receipt'])}))
        c.hook(self.store, self.event('SubagentStop', agent_id='native-reviewer'))
        self.assertEqual(self.state()['job']['tools']['started-2']['status'], 'complete')
        self.assertEqual(self.state()['candidates']['/answer/']['state'], 'reviewed')


if __name__ == '__main__':
    unittest.main()
