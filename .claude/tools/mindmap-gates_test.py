"""Synthetic protocol fixtures: never production approval or evidence receipts."""
import copy
import ast
import importlib.util
import json
import shutil
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('gates', Path(__file__).with_name('mindmap-gates.py'))
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)


class Gates(unittest.TestCase):
    def tool_qa_replay_fixture(self):
        original = {'performedAt': '2026-11-18T18:34:04.733Z',
                    'energy': {'kwh': 27, 'cost': 5.4},
                    'credits': {'base': 20, 'pro': 25}, 'parser': {'accepted': 2}}
        replay = {**copy.deepcopy(original), 'performedAt': '2026-11-18T21:13:23.906Z'}
        return original, replay

    def tool_qa_normalization(self, original, replay):
        return {'kind': 'tool-usage-qa-timestamp-v1', 'fields': ['performedAt'],
                'writerOutputDigest': g.digest(original), 'reviewerOutputDigest': g.digest(replay),
                'normalizedResultsSha256': g.digest({k: v for k, v in original.items() if k != 'performedAt'}),
                'evidence': 'Actual independent executions retain their raw wall clocks; every numerical and parser result is compared unchanged.'}

    def test_replay_clock_difference_stays_strict_without_explicit_proof(self):
        original, replay = self.tool_qa_replay_fixture()
        with self.assertRaisesRegex(ValueError, 'Replayed results differ'):
            g.check_calculation_replay(original, replay)

    def test_replay_clock_only_normalization_keeps_both_real_outputs(self):
        original, replay = self.tool_qa_replay_fixture()
        before = copy.deepcopy((original, replay))
        g.check_calculation_replay(original, replay, self.tool_qa_normalization(original, replay))
        self.assertEqual((original, replay), before)
        self.assertNotEqual(g.digest(original), g.digest(replay))

    def test_replay_normalization_cannot_hide_changed_numbers_or_parser_results(self):
        original, replay = self.tool_qa_replay_fixture()
        for section in ['energy', 'credits', 'parser']:
            with self.subTest(section=section):
                changed = copy.deepcopy(replay)
                changed[section]['unexpected'] = 999
                with self.assertRaisesRegex(ValueError, 'beyond execution metadata'):
                    g.check_calculation_replay(original, changed,
                                               self.tool_qa_normalization(original, changed))

    def test_replay_normalization_rejects_other_fields_and_other_schemas(self):
        original, replay = self.tool_qa_replay_fixture()
        proof = self.tool_qa_normalization(original, replay)
        proof['fields'].append('energy')
        with self.assertRaisesRegex(ValueError, 'Only explicit'):
            g.check_calculation_replay(original, replay, proof)
        original['asOf'] = replay['asOf'] = 'a decision-relevant date'
        with self.assertRaisesRegex(ValueError, 'exact tool-QA result schema'):
            g.check_calculation_replay(original, replay, self.tool_qa_normalization(original, replay))

    def test_replay_normalization_binds_raw_and_normalized_hashes(self):
        original, replay = self.tool_qa_replay_fixture()
        for field in ['writerOutputDigest', 'reviewerOutputDigest', 'normalizedResultsSha256']:
            with self.subTest(field=field):
                proof = self.tool_qa_normalization(original, replay)
                proof[field] = 'forged'
                with self.assertRaises(ValueError):
                    g.check_calculation_replay(original, replay, proof)

    def test_replay_normalization_cannot_copy_or_invent_the_execution_clock(self):
        original, replay = self.tool_qa_replay_fixture()
        for value in [original['performedAt'], '2026-11-18T18:00:00Z', '2026-11-18T21:13:23']:
            with self.subTest(value=value):
                changed = {**replay, 'performedAt': value}
                with self.assertRaises(ValueError):
                    g.check_calculation_replay(original, changed,
                                               self.tool_qa_normalization(original, changed))

    def native_service_fixture(self):
        import hashlib
        url = 'https://fixture.invalid/guides/fixture'
        source = '1a00000000001234'
        service_id = 'service-' + source + '-' + hashlib.sha256(url.encode()).hexdigest()[:10]
        row = {'id': service_id, 'kind': 'customerEdit', 'serviceSla': True,
               'sourcePaymentId': 'verified-original-order', 'sourceMessageId': source,
               'requestedAt': '2026-01-02T12:00:00Z', 'dueAt': '2026-01-03T12:00:00Z',
               'threadId': '1a00000000005678', 'vendorEmail': 'buyer@fixture.invalid',
               'requestText': 'Please correct the published price.',
               'requestItems': [{'text': 'correct the published price', 'required': True}],
               'pageUrl': url, 'serviceOwner': 'partner.M', 'status': 'queued'}
        order = {'id': row['sourcePaymentId'], 'company': 'Fixture', 'liveAt': '2026-01-01T12:00:00Z',
                 'pages': [url], 'clientEmail': {'status': 'sent', 'to': row['vendorEmail'], 'threadId': row['threadId']}}
        queue_src = Path(__file__).resolve().parents[2] / 'scripts/paid_placements/service_queue.py'
        if not queue_src.is_file():
            raise unittest.SkipTest('Layer3 paid_placements queue is not installed in this repository')
        directory = self.root / 'scripts/paid_placements'; directory.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(queue_src, directory / 'service_queue.py')
        (directory / 'fix-queue.json').write_text(json.dumps([row]))
        (directory / 'ledger.json').write_text(json.dumps({'fulfilled': [order], 'queued': []}))
        snapshot = {'manifest': {'workflowKind': 'client-service-correction',
                                'nativeServiceId': service_id, 'jobId': 'service:' + service_id},
                    'routes': [{'path': '/guides/fixture'}]}
        return row, snapshot, {'routes': [{'path': '/guides/fixture', 'verdict': 'PASS'}]}

    def test_delivered_customer_edit_keeps_its_native_service_contract(self):
        row, snapshot, rendered = self.native_service_fixture()
        self.assertTrue(g.native_customer_service_analysis(self.root, snapshot, rendered))
        saved = json.loads((self.root / 'scripts/paid_placements/fix-queue.json').read_text())[0]
        self.assertEqual(saved, row)  # Pure validation preserves deadline and queue state.

    def test_service_label_cannot_exempt_new_pages_or_unknown_orders(self):
        row, snapshot, rendered = self.native_service_fixture()
        snapshot['routes'].append({'path': '/guides/new-page'})
        with self.assertRaisesRegex(ValueError, 'exact existing route'):
            g.native_customer_service_analysis(self.root, snapshot, rendered)
        snapshot['routes'].pop()
        (self.root / 'scripts/paid_placements/ledger.json').write_text('{"fulfilled":[],"queued":[]}')
        with self.assertRaisesRegex(ValueError, 'delivered canonical order'):
            g.native_customer_service_analysis(self.root, snapshot, rendered)

    def test_service_contract_preserves_recipient_holds_and_actual_pass(self):
        row, snapshot, rendered = self.native_service_fixture()
        rendered['routes'][0]['verdict'] = 'FAIL'
        with self.assertRaisesRegex(ValueError, 'actual PASS'):
            g.native_customer_service_analysis(self.root, snapshot, rendered)
        rendered['routes'][0]['verdict'] = 'PASS'
        path = self.root / 'scripts/paid_placements/fix-queue.json'
        row['vendorEmail'] = 'another-customer@fixture.invalid'; path.write_text(json.dumps([row]))
        with self.assertRaisesRegex(ValueError, 'actual delivered customer'):
            g.native_customer_service_analysis(self.root, snapshot, rendered)
        row['vendorEmail'] = 'buyer@fixture.invalid'; row['customerApprovalRequired'] = True; path.write_text(json.dumps([row]))
        with self.assertRaisesRegex(ValueError, 'protected dependency'):
            g.native_customer_service_analysis(self.root, snapshot, rendered)

    def test_ordinary_mindmap_action_retains_editorial_budget(self):
        self.assertFalse(g.native_customer_service_analysis(self.root, {'manifest': {'workflowKind': 'mindmap-pass'}}, {}))

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for rel, text in {'.claude/commands/_experience.md': 'Fixture publisher; no clinical testing.',
                          '.claude/commands/_approved-cases.json': '{"records":[]}',
                          'readiness.md': 'Synthetic readiness fixture', 'source.txt': 'Synthetic inspected source',
                          'request.txt': 'Synthetic request: explain which fixture cost applies.',
                          'calc.py': 'print({"cost": 2})', 'inputs.json': '{"n":2}',
                          'output.json': '{"cost":2}', 'replay.json': '{"cost":2}'}.items():
            p = self.root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
        (self.root / '.claude/tools').mkdir(parents=True, exist_ok=True)
        shutil.copyfile(Path(__file__).with_name('rendered-audit.py'), self.root / '.claude/tools/rendered-audit.py')
        self.ref = lambda rel: {'path': rel, 'sha256': g.file_sha(self.root / rel)}
        self.row = {k: 'Fixture ' + k for k in g.COLUMNS}
        self.row.update(id='A1', bucket='create new content', target='/guides/fixture', reader_question='Which fixture cost applies?', format='article', best_medium='text', resolved_deliverable='text',
                        presentation={'medium': 'text', 'placement': 'Answer section', 'reason': 'One fixed fixture result resolves the question',
                                      'readerInputs': [], 'interaction': {'decision': 'not-useful', 'reason': 'Only one fixed source fact'},
                                      'animation': {'decision': 'not-useful', 'reason': 'No changing process to explain'}})
        self.brief = {k: 'Researched fixture ' + k for k in g.BRIEFS}
        self.brief.update(actionId='A1', target=self.row['target'], identity={'title': 'Fixture', 'pageType': 'guide', 'format': 'article', 'medium': 'text'},
                          outline=[{'heading': 'Answer', 'purpose': 'Resolve the fixture reader question'}], evidenceFiles=[self.ref('source.txt')],
                          readerAndAnswer={'question': self.row['reader_question'], 'answer': self.row['answer'], 'placement': self.row['answer_placement']},
                          inboundLinks={'required': 1, 'placements': [self.link('/existing', self.row['target'])]},
                          outboundLinks={'placements': [self.link(self.row['target'], '/existing')]})
        self.plan = {'schemaVersion': 1, 'author': 'fixture-worker', 'date': '2026-10-29', 'source': 'Synthetic test fixture', 'interpretedBrief': 'Validate the fixture reader decision', 'chartPath': 'chart.md', 'actions': [self.row], 'newPageBriefs': [self.brief],
                     'preparation': {'status': 'PASS', 'readiness': self.ref('readiness.md')}, 'evidenceFiles': [self.ref('source.txt')],
                     'executionPlan': [{'phase': n, 'action': f'Perform fixture phase {n}'} for n in range(1, 10)],
                     'emergingClusters': ['Fixture demand cluster'], 'exclusions': ['No clinical conclusions'],
                     'publicationScope': {'commit': True, 'push': True, 'liveVerification': True, 'indexNow': True}}
        self.plan['request'] = {'source': self.ref('request.txt'), 'goal': 'Explain the fixture cost',
                                'requirements': [{'id': 'R1', 'description': 'Answer the actual cost question',
                                                  'acceptance': 'Reader can identify the applicable cost', 'actionIds': ['A1']}]}
        (self.root / 'chart.md').write_text(g.render(self.plan))
        selection = g.cases(self.root, self.row['reader_question'], 'fixture.invalid')
        (self.root / 'cases.json').write_text(json.dumps(selection))
        self.packet = {'gateSchemaVersion': 1, 'author': 'fixture-worker', 'route': self.row['target'],
                       'readerQuestion': 'Which fixture cost applies?', 'decisionGap': 'Costs depend on volume', 'finding': 'Fixture cost2',
                       'conditions': 'Fixture n2', 'whatWouldChange': 'Different volume', 'basis': 'calculated',
                       'caseSelection': self.ref('cases.json'), 'caseDecisions': 'No relevant fixture cases', 'sourceArtifacts': [self.ref('source.txt')],
                       'method': 'Multiply fixture n', 'units': 'USD', 'limitations': 'Synthetic scenario', 'counterexample': 'Zero volume costs zero',
                       'execution': {'command': ['python3', 'calc.py'], 'code': self.ref('calc.py'), 'inputs': [self.ref('inputs.json')], 'output': self.ref('output.json')}}
        self.packet['presentation'] = copy.deepcopy(self.row['presentation'])
        self.bind_plan()

    def bind_plan(self):
        (self.root / 'plan.json').write_text(json.dumps(self.plan))
        (self.root / 'review.json').write_text(json.dumps(self.review()))
        (self.root / 'chart.md').write_text(g.render(self.plan))
        self.packet['approvedPlan'] = {'manifest': self.ref('plan.json'), 'review': self.ref('review.json'), 'actionId': 'A1'}

    def link(self, source, target):
        return {'source': source, 'target': target, 'section': 'Relevant fixture section', 'anchor': 'Fixture answer',
                'purpose': 'Resolve related question', 'inspection': self.ref('source.txt')}

    def review(self):
        return {'reviewer': 'fixture-independent', 'verdict': 'PASS', 'manifestSha256': g.digest(self.plan),
                'readinessSha256': g.file_sha(self.root / 'readiness.md'), 'evidence': 'Synthetic reviewer fixture, not a real approval',
                'requestCoverage': [{'requirementId': r['id'], 'status': 'PASS', 'evidence': 'Synthetic request coverage fixture'}
                                    for r in self.plan['request']['requirements']]}

    def audit(self):
        spec = importlib.util.spec_from_file_location('fixture_renderer', self.root / '.claude/tools/rendered-audit.py')
        renderer = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(renderer)
        route = {'path': self.row['target']}
        base = 'https://fixture.invalid'
        html = '<html><head><title>Fixture</title><link rel="canonical" href="https://fixture.invalid/guides/fixture"><script type="application/ld+json">{"@type":"WebPage","url":"https://fixture.invalid/guides/fixture"}</script></head><body><main><h1>Fixture</h1>' + ('Synthetic internal unit-test paragraph. ' * 12) + '</main></body></html>'
        result = renderer.parse(html, route, base, base)
        self.assertFalse(result['failures'])
        (self.root / 'render.html').write_text(html)
        result['htmlFile'] = str((self.root / 'render.html').resolve())
        snapshot = {'manifest': {'author': 'fixture-worker', 'canonicalBase': base, 'routes': [route]}, 'routes': [result]}
        snapshot['snapshotSha256'] = g.digest(snapshot)
        rendered = {'reviewer': 'fixture-independent', 'snapshotSha256': snapshot['snapshotSha256'],
                    'routes': [{'path': self.row['target'], 'verdict': 'PASS', 'fingerprint': result['fingerprint'],
                                'checks': {k: {'status': 'PASS', 'evidence': 'Synthetic internal test observation for ' + k} for k in renderer.CHECKS}}]}
        for name, obj in [('snapshot.json', snapshot), ('rendered-review.json', rendered)]:
            (self.root / name).write_text(json.dumps(obj))
        result = {'reviewer': 'fixture-independent', 'verdict': 'PASS', 'packetSha256': g.digest(self.packet),
                  'replaySha256': g.digest({'cost': 2}), 'renderedSnapshot': self.ref('snapshot.json'), 'renderedReview': self.ref('rendered-review.json')}
        for key in ['usefulness', 'sourceAndAssumptions', 'conditionsAndCounterexample', 'renderedConsistency', 'localExclusions']:
            result[key] = {'status': 'PASS', 'evidence': 'Synthetic fixture observation for ' + key}
        result['requestCoverage'] = self.review()['requestCoverage']
        for key in ['presentationReview', 'caseUseReview']:
            result[key] = {'status': 'PASS', 'evidence': 'Synthetic fixture judgment for ' + key}
        return result

    def test_full_plan_renders_complete_briefs_one_summary_and_all_phases(self):
        g.chart(self.root, self.plan, self.review())
        text = g.render(self.plan)
        self.assertEqual(text.count('| Preparation check |'), 1)
        for title in g.BRIEFS.values():
            self.assertIn('**' + title + '**', text)
        self.assertIn('9. Perform fixture phase 9', text)

    def test_missing_briefs_regression(self):
        self.plan['newPageBriefs'] = []
        with self.assertRaisesRegex(ValueError, 'Every new-page'):
            g.chart(self.root, self.plan, self.review())

    def test_every_required_brief_field_is_enforced(self):
        for key in g.BRIEFS:
            with self.subTest(key=key):
                plan = copy.deepcopy(self.plan)
                del plan['newPageBriefs'][0][key]
                review = self.review()
                review['manifestSha256'] = g.digest(plan)
                with self.assertRaises(ValueError):
                    g.chart(self.root, plan, review)

    def test_link_inspection_and_coverage(self):
        self.brief['inboundLinks']['required'] = 3
        with self.assertRaisesRegex(ValueError, 'coverage'):
            g.chart(self.root, self.plan, self.review())

    def test_stale_sources_or_readiness_block(self):
        for file in ['source.txt', 'readiness.md']:
            with self.subTest(file=file):
                p = self.root / file
                original = p.read_text()
                review = self.review()
                p.write_text(original + ' changed')
                with self.assertRaisesRegex(ValueError, 'Changed artifact'):
                    g.chart(self.root, self.plan, review)
                p.write_text(original)

    def test_self_review_and_changed_manifest_block(self):
        r = self.review()
        r['reviewer'] = self.plan['author']
        with self.assertRaises(ValueError):
            g.chart(self.root, self.plan, r)
        r = self.review()
        self.brief['takeaway'] = 'Changed conclusion'
        with self.assertRaisesRegex(ValueError, 'different artifact'):
            g.chart(self.root, self.plan, r)

    def test_pending_preparation_blocks_chart(self):
        self.plan['preparation']['status'] = 'PENDING'
        with self.assertRaisesRegex(ValueError, 'Preparation incomplete'):
            g.chart(self.root, self.plan, self.review())

    def test_publication_and_brief_target_consistency(self):
        self.plan['publicationScope']['push'] = False
        with self.assertRaisesRegex(ValueError, 'IndexNow'):
            g.chart(self.root, self.plan, self.review())

    def test_non_quantitative_drone_branch_needs_no_made_up_math(self):
        self.packet.update(basis='reported', whyNoQuantitativeAnalysis='Combat drone cost and operational performance are not public; no defensible estimate resolves this question.', reasoning='Compare only published dimensions and identify the limits of the available sources.')
        del self.packet['execution']
        del self.packet['counterexample']
        g.analysis(self.root, self.packet)

    def test_missing_quantitative_execution_or_case_retrieval_blocks_writer(self):
        del self.packet['execution']
        with self.assertRaises(ValueError):
            g.generation(self.root, self.plan, self.review(), self.packet, 'fixture')

    def test_irrelevant_but_reproducible_calculation_fails_audit(self):
        review = self.audit()
        review['usefulness']['status'] = 'FAIL'
        with self.assertRaisesRegex(ValueError, 'usefulness'):
            g.audit_analysis(self.root, self.packet, review, 'replay.json')

    def test_changed_replayed_numbers_fail(self):
        review = self.audit()
        (self.root / 'replay.json').write_text('{"cost":3}')
        with self.assertRaisesRegex(ValueError, 'Replayed results differ'):
            g.audit_analysis(self.root, self.packet, review, 'replay.json')

    def test_nested_nonfinite_or_exponent_overflow_results_are_rejected(self):
        for text in ['{"cost":1e999}', '{"runs":[{"cost":-1e999}]}', '{"cost":NaN}', '{"cost":Infinity}']:
            with self.subTest(text=text):
                (self.root / 'invalid.json').write_text(text)
                with self.assertRaisesRegex(ValueError, 'Non-finite JSON'):
                    g.read(self.root / 'invalid.json')

    def test_successful_replay_is_bound_to_final_render(self):
        g.audit_analysis(self.root, self.packet, self.audit(), 'replay.json')
        review = self.audit()
        review['renderedSnapshot']['sha256'] = 'bad'
        with self.assertRaisesRegex(ValueError, 'Changed artifact'):
            g.audit_analysis(self.root, self.packet, review, 'replay.json')

    def test_case_permissions_remain_local_and_stale_retrieval_blocks(self):
        (self.root / '.claude/commands/_experience.md').write_text('Changed local permission')
        with self.assertRaisesRegex(ValueError, 'permission changed'):
            g.analysis(self.root, self.packet)

    def test_unrelated_target_and_no_addition_cannot_generate(self):
        self.packet['route'] = '/other'
        with self.assertRaisesRegex(ValueError, 'approved action|outside approved'):
            g.generation(self.root, self.plan, self.review(), self.packet, 'other')
        self.packet['route'] = self.row['target']
        self.packet.update(basis='no-addition', whyNoQuantitativeAnalysis='The existing answer is sufficient', reasoning='Preserve the sufficient page')
        self.packet.update(whyNoAddition='Existing answer already resolves the decision', existingAnswer=self.ref('source.txt'))
        with self.assertRaisesRegex(ValueError, 'terminal'):
            g.generation(self.root, self.plan, self.review(), self.packet, 'fixture')

    def test_measured_human_runs_do_not_require_identical_api_reexecution(self):
        self.packet.update(basis='measured', runs=[{'testedAt': '2026-10-29', 'scope': 'Synthetic fixture product task', 'artifact': self.ref('source.txt')}])
        del self.packet['execution']
        g.audit_analysis(self.root, self.packet, self.audit(), None)

    def test_artifact_cannot_escape_repository(self):
        with self.assertRaises(ValueError):
            g.local(self.root, '/etc/hosts')

    def test_metadata_and_link_rows_keep_legacy_na_fields(self):
        for bucket in ['update existing metadata', 'add internal links', 'consolidation advisory']:
            row = {k: 'n/a' for k in g.COLUMNS}
            row.update(id='M1', problem='Fixture metadata framing', solution='Update existing head only', bucket=bucket, target='src/data/pages.ts#existing')
            plan = copy.deepcopy(self.plan)
            plan['actions'].append(row)
            review = self.review()
            review['manifestSha256'] = g.digest(plan)
            g.chart(self.root, plan, review)

    def test_malformed_parenthetical_and_fused_route_targets_fail_at_chart_structure(self):
        for bad_target in [
            '/best-cigar-gifts/ (content/best-cigar-gifts.md)',
            '/a/ and /b/',
            '/a/, /b/',
        ]:
            plan = copy.deepcopy(self.plan)
            plan['actions'][0]['target'] = bad_target
            plan['newPageBriefs'][0]['target'] = bad_target
            with self.assertRaisesRegex(ValueError, 'exact local route targets'):
                g.chart_structure(self.root, plan)

        link_bad = {k: 'n/a' for k in g.COLUMNS}
        link_bad.update(
            id='A2',
            problem='Add inbound links',
            solution='Link from both sources',
            bucket='add internal links',
            target='/best-place-to-buy-cigars-online/ (content/best-place-to-buy-cigars-online.md) and /cigar-gifts-for-dad/ (content/cigar-gifts-for-dad.md)',
        )
        plan_link = copy.deepcopy(self.plan)
        plan_link['actions'].append(link_bad)
        with self.assertRaisesRegex(ValueError, 'single exact local route'):
            g.chart_structure(self.root, plan_link)

        plan_valid_hash = copy.deepcopy(self.plan)
        link_good = copy.deepcopy(link_bad)
        link_good['target'] = '/best-place-to-buy-cigars-online/#buying-single-cigars'
        plan_valid_hash['actions'].append(link_good)
        g.chart_structure(self.root, plan_valid_hash)

    def test_body_rows_require_presentation_and_keep_actual_intent(self):
        body = copy.deepcopy(self.row)
        body.update(id='B1', bucket='update existing body text', target='/existing', format='n/a', best_medium='n/a', resolved_deliverable='n/a')
        self.plan['actions'].append(body)
        self.plan['request']['requirements'][0]['actionIds'].append('B1')
        with self.assertRaisesRegex(ValueError, 'Unfinished'):
            g.chart(self.root, self.plan, self.review())
        body.update(format='article', best_medium='text', resolved_deliverable='text')
        g.chart(self.root, self.plan, self.review())
        body['reader_question'] = 'n/a'
        with self.assertRaises(ValueError):
            g.chart(self.root, self.plan, self.review())

    def test_format_and_question_mismatch_block_before_generation(self):
        for key, value in [('format', 'interactive tool'), ('medium', 'video')]:
            with self.subTest(key=key):
                old = self.brief['identity'][key]
                self.brief['identity'][key] = value
                with self.assertRaises(ValueError):
                    g.chart(self.root, self.plan, self.review())
                self.brief['identity'][key] = old
        self.packet['readerQuestion'] = 'A completely different intent'
        (self.root / 'cases.json').write_text(json.dumps(g.cases(self.root, self.packet['readerQuestion'], 'fixture.invalid')))
        self.packet['caseSelection'] = self.ref('cases.json')
        with self.assertRaisesRegex(ValueError, 'approved intent'):
            g.generation(self.root, self.plan, self.review(), self.packet, 'fixture')

    def test_fabricated_case_receipt_with_only_hashes_is_rejected(self):
        (self.root / 'cases.json').write_text(json.dumps({'bankSha256': g.file_sha(self.root / '.claude/commands/_approved-cases.json'),
                                                       'experienceSha256': g.file_sha(self.root / '.claude/commands/_experience.md')}))
        self.packet['caseSelection'] = self.ref('cases.json')
        with self.assertRaises(ValueError):
            g.analysis(self.root, self.packet)

    def test_no_addition_uses_existing_decision_without_new_render(self):
        self.packet = {'gateSchemaVersion': 1, 'author': 'fixture-worker', 'route': '/guides/fixture', 'readerQuestion': self.row['reader_question'],
                       'basis': 'no-addition', 'whyNoAddition': 'The current supported answer is sufficient', 'existingAnswer': self.ref('source.txt')}
        review = {'reviewer': 'fixture-independent', 'verdict': 'PASS', 'packetSha256': g.digest(self.packet),
                  'noAddition': {'status': 'PASS', 'evidence': 'Synthetic unchanged-answer decision'}}
        g.audit_analysis(self.root, self.packet, review, None)

    def test_skeletal_rendered_receipt_and_changed_html_cannot_pass(self):
        review = self.audit()
        (self.root / 'snapshot.json').write_text('{"snapshotSha256":"fixture-snapshot"}')
        review['renderedSnapshot'] = self.ref('snapshot.json')
        with self.assertRaises(ValueError):
            g.audit_analysis(self.root, self.packet, review, 'replay.json')
        review = self.audit()
        with (self.root / 'render.html').open('a') as f:
            f.write('changed')
        with self.assertRaisesRegex(ValueError, 'HTML changed'):
            g.audit_analysis(self.root, self.packet, review, 'replay.json')

    def test_incomplete_rendered_checks_cannot_pass(self):
        review = self.audit()
        rendered = json.loads((self.root / 'rendered-review.json').read_text())
        rendered['routes'][0]['checks'].pop('wholePageCoherence')
        (self.root / 'rendered-review.json').write_text(json.dumps(rendered))
        review['renderedReview'] = self.ref('rendered-review.json')
        with self.assertRaisesRegex(ValueError, 'missing audit checks'):
            g.audit_analysis(self.root, self.packet, review, 'replay.json')

    def test_legacy_column_positions_and_cluster_heading_are_preserved(self):
        text = g.render(self.plan)
        self.assertIn('mindmap_pass_date: 2026-10-29', text)
        self.assertIn('## Emerging search patterns (clusters)', text)
        self.assertEqual(g.COLUMNS[9:12], ['reader_question', 'answer', 'answer_placement'])

    def test_shortened_actual_chart_blocks_writer(self):
        (self.root / 'chart.md').write_text('Shortened table without complete briefs')
        with self.assertRaisesRegex(ValueError, 'Actual saved chart'):
            g.generation(self.root, self.plan, self.review(), self.packet, 'fixture')

    def test_original_output_cannot_stand_in_for_independent_replay(self):
        with self.assertRaisesRegex(ValueError, 'distinct independently'):
            g.audit_analysis(self.root, self.packet, self.audit(), 'output.json')
        (self.root / 'alias.json').symlink_to(self.root / 'output.json')
        with self.assertRaisesRegex(ValueError, 'distinct independently'):
            g.audit_analysis(self.root, self.packet, self.audit(), 'alias.json')

    def test_malformed_execution_command_is_not_a_saved_run(self):
        for command in ['python3 calc.py', True, 1, [], [None]]:
            self.packet['execution']['command'] = command
            with self.assertRaisesRegex(ValueError, 'executable/arguments array'):
                g.analysis(self.root, self.packet)

    def test_actual_generator_accepts_gate_options_on_every_writer_command(self):
        generator = Path(__file__).resolve().parents[2] / 'scripts/lib/content_gen.py'
        if not generator.exists():
            self.skipTest('No content generator installed in this fixture checkout')
        tree = ast.parse(generator.read_text())
        commands = {n.args[0].value for n in ast.walk(tree) if isinstance(n, ast.Call)
                    and isinstance(n.func, ast.Attribute) and n.func.attr == 'add_parser'
                    and n.args and isinstance(n.args[0], ast.Constant)} & {'write', 'section', 'fix'}
        self.assertTrue({'write', 'section'} <= commands)
        for command in sorted(commands):
            with self.subTest(command=command):
                result = subprocess.run([sys.executable, str(generator), command, '--help'],
                                        cwd=self.root, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                for option in ('--mindmap-manifest', '--mindmap-review', '--analysis-packet'):
                    self.assertIn(option, result.stdout)


    def test_actual_generator_blocks_mindmap_before_any_writer_call(self):
        generator = Path(__file__).resolve().parents[2] / 'scripts/lib/content_gen.py'
        if not generator.exists():
            self.skipTest('No content generator installed in this fixture checkout')
        result = subprocess.run([sys.executable, str(generator), 'write', '--system', 'missing', '--prompt',
                                 'reports/mindmap-pass/synthetic-fixture/prompt.md', '--out', 'unused', '--slug', 'fixture'],
                                cwd=self.root, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Mindmap writing blocked', result.stderr)

    def test_original_request_cannot_disappear_from_plan_or_reviews(self):
        review = self.review()
        review['requestCoverage'] = []
        with self.assertRaisesRegex(ValueError, 'every original request'):
            g.chart(self.root, self.plan, review)
        review = self.audit()
        review['requestCoverage'][0]['status'] = 'FAIL'
        with self.assertRaisesRegex(ValueError, 'not fulfilled'):
            g.audit_analysis(self.root, self.packet, review, 'replay.json')
        del self.plan['request']
        with self.assertRaisesRegex(ValueError, 'Artifact needs'):
            g.chart(self.root, self.plan, {})

    def test_original_request_artifact_and_action_coverage_are_checked(self):
        self.plan['request']['requirements'][0]['actionIds'] = ['missing']
        with self.assertRaisesRegex(ValueError, 'matching substantive'):
            g.chart(self.root, self.plan, self.review())
        self.plan['request']['requirements'][0]['actionIds'] = ['A1']
        (self.root / 'request.txt').write_text('Changed request')
        with self.assertRaisesRegex(ValueError, 'Changed artifact'):
            g.chart(self.root, self.plan, self.review())

    def test_embedded_interactive_tool_has_same_route_and_actual_artifact(self):
        self.row.update(bucket='update existing body text', format='article + embedded calculator',
                        best_medium='interactive tool + text', resolved_deliverable='interactive tool + text')
        self.row['presentation'].update(medium='interactive tool + text', readerInputs=['Fixture volume'],
                                       interaction={'decision': 'build', 'reason': 'Reader volume changes the answer'})
        self.plan['newPageBriefs'] = []
        self.packet['presentation'] = copy.deepcopy(self.row['presentation'])
        self.bind_plan()
        with self.assertRaisesRegex(ValueError, 'actual implementation'):
            g.generation(self.root, self.plan, self.review(), self.packet, 'fixture', section=True)
        self.packet['presentationArtifacts'] = [self.ref('calc.py')]
        g.generation(self.root, self.plan, self.review(), self.packet, 'fixture', section=True)
        self.assertEqual(self.packet['route'], '/guides/fixture')

    def test_presentation_cannot_silently_downgrade_after_review(self):
        self.packet['presentation']['reason'] = 'A different decision after approval'
        with self.assertRaisesRegex(ValueError, 'Presentation changed'):
            g.analysis(self.root, self.packet)
        self.packet['presentation'] = copy.deepcopy(self.row['presentation'])
        review = self.audit()
        del review['presentationReview']
        with self.assertRaisesRegex(ValueError, 'presentationReview'):
            g.audit_analysis(self.root, self.packet, review, 'replay.json')

    def test_justified_static_and_no_animation_remain_valid(self):
        g.generation(self.root, self.plan, self.review(), self.packet, 'fixture')
        self.row['presentation']['interaction']['reason'] = 'N/A'
        with self.assertRaisesRegex(ValueError, 'Unfinished'):
            g.chart(self.root, self.plan, self.review())

    def layer3_catalog(self):
        record = {'id': 'client-fixture', 'publicDescription': 'An anonymous services firm',
                  'relationship': 'Client projects', 'topic': 'Client intake', 'workSummary': 'Client intake workflow',
                  'possibleUses': 'Describe documented implementation', 'evidenceStatus': 'Synthetic fixture record',
                  'limits': 'No measured savings', 'outcomeLeads': [], 'privateTestimonialRecords': 0,
                  'verification': 'Inspect supporting records'}
        noise = dict(record, id='unrelated-fixture', publicDescription='A gardening project', topic='Gardening',
                     workSummary='PAA completions only', possibleUses='Garden design')
        for name, data in [('_layer3-experience-catalog.json', {'schemaVersion': 1, 'publisher': 'layer3labs.io', 'records': [record, noise]})]:
            (self.root / '.claude/commands' / name).write_text(json.dumps(data))
        (self.root / '.claude/commands/_layer3-evidence-sources.md').write_text('Synthetic anonymity policy')

    def test_case_search_annotations_do_not_change_candidates(self):
        self.layer3_catalog()
        question = 'How does client intake work?'
        a = g.cases(self.root, question, 'layer3labs.io')
        b = g.cases(self.root, question + ' [verb-only — no PAA, no completions]', 'layer3labs.io')
        self.assertEqual(a['candidates'], b['candidates'])
        self.assertEqual(b['searchQuery'], question)
        self.assertEqual([r['record']['id'] for r in b['candidates']], ['client-fixture'])
        self.assertEqual(g.clean_reader_question('Access [for editors]'), 'Access [for editors]')

    def test_context_search_finds_workflow_without_claiming_vendor_experience(self):
        self.layer3_catalog()
        direct = g.cases(self.root, 'ToolZ pricing', 'layer3labs.io')
        expanded = g.cases(self.root, 'ToolZ pricing', 'layer3labs.io', ['Customer onboarding'])
        self.assertEqual(direct['candidates'], [])
        self.assertEqual([c['record']['id'] for c in expanded['candidates']], ['client-fixture'])
        self.assertEqual(expanded['candidates'][0]['matchSources']['question'], [])
        self.assertIn('No measured savings', expanded['candidates'][0]['record']['limits'])

    def test_case_context_and_claim_support_are_bound(self):
        self.layer3_catalog()
        self.packet['caseSearchContext'] = ['Customer onboarding']
        selection = g.cases(self.root, self.packet['readerQuestion'], 'layer3labs.io', self.packet['caseSearchContext'])
        (self.root / 'cases.json').write_text(json.dumps(selection))
        self.packet.update(caseSelection=self.ref('cases.json'), caseUses=[])
        g.analysis(self.root, self.packet)
        self.packet['caseUses'] = [{'recordId': 'client-fixture', 'use': 'context',
                                   'publicDescription': 'An anonymous services firm', 'claim': 'Client intake context',
                                   'limits': 'No ToolZ use or savings claimed', 'sourceArtifacts': [self.ref('source.txt')]}]
        g.analysis(self.root, self.packet)
        self.packet['caseUses'][0]['sourceArtifacts'] = []
        with self.assertRaisesRegex(ValueError, 'supporting records'):
            g.analysis(self.root, self.packet)
        self.packet['caseUses'] = []
        self.packet['caseSearchContext'] = ['Unrelated gardening']
        with self.assertRaisesRegex(ValueError, 'Case receipt'):
            g.analysis(self.root, self.packet)

    def test_preparation_cannot_hash_the_execution_packet_that_hashes_it(self):
        (self.root / 'packet.json').write_text(json.dumps(self.packet))
        self.plan['evidenceFiles'].append(self.ref('packet.json'))
        with self.assertRaisesRegex(ValueError, 'circular plan binding'):
            g.chart(self.root, self.plan, self.review())

    def test_unbound_no_addition_decision_can_be_preparation_evidence(self):
        packet = {'gateSchemaVersion': 1, 'basis': 'no-addition', 'route': '/guides/other',
                  'whyNoAddition': 'Existing answer is sufficient'}
        (self.root / 'unchanged.json').write_text(json.dumps(packet))
        self.plan['evidenceFiles'].append(self.ref('unchanged.json'))
        g.chart(self.root, self.plan, self.review())

    def test_request_and_presentation_cannot_use_boolean_checkmarks_as_prose(self):
        mutations = [(self.plan['request'], 'goal'),
                     (self.plan['request']['requirements'][0], 'acceptance'),
                     (self.row['presentation'], 'reason'),
                     (self.row['presentation']['interaction'], 'reason')]
        for obj, key in mutations:
            old = obj[key]
            obj[key] = True
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, 'readable text'):
                g.chart(self.root, self.plan, self.review())
            obj[key] = old
        review = self.audit()
        review['presentationReview']['evidence'] = True
        with self.assertRaisesRegex(ValueError, 'readable text'):
            g.audit_analysis(self.root, self.packet, review, 'replay.json')

    def test_fast_scope_chart_renders_and_blocks_writing_until_full_mode(self):
        fast_plan = copy.deepcopy(self.plan)
        fast_plan['preparationMode'] = 'fast-scope'
        del fast_plan['newPageBriefs']
        fast_plan['scopeBriefs'] = [{
            'actionId': 'A1',
            'target': '/guides/fixture',
            'identity': {
                'title': 'Fixture guide',
                'pageType': 'guide',
                'format': self.row['format'],
                'medium': self.row['resolved_deliverable'],
            },
            'readerAndAnswer': {
                'question': self.row['reader_question'],
                'answer': self.row['answer'],
                'placement': self.row['answer_placement'],
            },
            'keywordEvidence': 'Exact phrase validated with SERP read',
            'whyNewPage': 'coverage_lookup checked; no existing page matches intent',
            'outline': [{'heading': 'Opening answer', 'purpose': 'Deliver the direct answer in H2 #1'}],
            'takeaway': 'Ordinary non-tested format; cost threshold takeaway',
            'evidenceFiles': [self.ref('source.txt')],
        }]
        (self.root / 'manifest.json').write_text(json.dumps(fast_plan))
        fast_rev = {
            'reviewer': 'chart-reviewer-1',
            'verdict': 'PASS',
            'manifestSha256': g.digest(fast_plan),
            'readinessSha256': g.file_sha(self.root / 'readiness.md'),
            'evidence': 'Reviewed scope chart and primary sources',
            'requestCoverage': [{'requirementId': 'R1', 'status': 'PASS', 'evidence': 'Covered by A1'}],
        }
        (self.root / 'chart-review.json').write_text(json.dumps(fast_rev))
        g.chart(self.root, fast_plan, fast_rev)
        rendered = g.render(fast_plan)
        self.assertIn('preparation_mode: fast-scope', rendered)
        self.assertIn('## Scope briefs (fast-scope', rendered)
        (self.root / 'chart.md').write_text(rendered)
        g.saved_chart(self.root, fast_plan)
        # Phase 3 analysis and writer generation MUST stay blocked until expanded to preparationMode="full"
        fast_packet = copy.deepcopy(self.packet)
        fast_packet['approvedPlan'] = {'manifest': self.ref('manifest.json'), 'review': self.ref('chart-review.json'), 'actionId': 'A1'}
        with self.assertRaisesRegex(ValueError, 'Fast-scope chart requires post-approval full brief'):
            g.analysis(self.root, fast_packet)
        with self.assertRaisesRegex(ValueError, 'Fast-scope chart requires post-approval full brief'):
            g.generation(self.root, fast_plan, fast_rev, fast_packet, 'fixture')

    def test_model_launch_lean_set_enforces_small_3_page_cap_and_rejects_alternatives(self):
        (self.root / 'docs').mkdir(exist_ok=True)
        (self.root / 'docs/model-launch-page-family.md').write_text('# Lean Launch Set\n')
        small_plan = copy.deepcopy(self.plan)
        small_plan['modelLaunch'] = {'level': 'small', 'modelSlug': 'gemini-4-hydrogen'}
        targets = [
            '/guides/gemini-4-hydrogen-explained',
            '/guides/gemini-4-hydrogen-pricing',
            '/comparisons/gemini-4-hydrogen-vs-gemini-3-8-flash',
        ]
        small_plan['actions'] = []
        small_plan['newPageBriefs'] = []
        for idx, target in enumerate(targets, 1):
            aid = f'A{idx}'
            row = copy.deepcopy(self.row)
            row.update(id=aid, target=target)
            small_plan['actions'].append(row)
            brief = copy.deepcopy(self.plan['newPageBriefs'][0])
            brief.update(
                actionId=aid,
                target=target,
                inboundLinks={'required': 1, 'placements': [self.link('/existing', target)]},
                outboundLinks={'placements': [self.link(target, '/existing')]},
            )
            small_plan['newPageBriefs'].append(brief)
        small_plan['request']['requirements'][0]['actionIds'] = ['A1', 'A2', 'A3']
        rev = self.review()
        rev['manifestSha256'] = g.digest(small_plan)
        g.chart(self.root, small_plan, rev)
        # Adding a 4th page (e.g. how-to-use) on a small launch is rejected
        extra_target = '/guides/how-to-use-gemini-4-hydrogen'
        extra_row = copy.deepcopy(self.row)
        extra_row.update(id='A4', target=extra_target)
        extra_brief = copy.deepcopy(self.plan['newPageBriefs'][0])
        extra_brief.update(
            actionId='A4',
            target=extra_target,
            inboundLinks={'required': 1, 'placements': [self.link('/existing', extra_target)]},
            outboundLinks={'placements': [self.link(extra_target, '/existing')]},
        )
        small_plan['actions'].append(extra_row)
        small_plan['newPageBriefs'].append(extra_brief)
        small_plan['request']['requirements'][0]['actionIds'].append('A4')
        rev['manifestSha256'] = g.digest(small_plan)
        with self.assertRaisesRegex(ValueError, 'caps small/sub-tier model launches'):
            g.chart(self.root, small_plan, rev)
        # -alternatives is rejected even on mid/frontier launches
        alt_target = '/comparisons/gemini-4-hydrogen-alternatives'
        small_plan['modelLaunch']['level'] = 'mid'
        small_plan['actions'][-1]['target'] = alt_target
        small_plan['newPageBriefs'][-1].update(
            target=alt_target,
            inboundLinks={'required': 1, 'placements': [self.link('/existing', alt_target)]},
            outboundLinks={'placements': [self.link(alt_target, '/existing')]},
        )
        rev['manifestSha256'] = g.digest(small_plan)
        with self.assertRaisesRegex(ValueError, 'forbids -alternatives'):
            g.chart(self.root, small_plan, rev)

    def test_init_skeleton_scope_manifest_phase0_approval_and_evidence_batch_fail_closed_until_filled(self):
        # 1. scope-manifest skeleton initializes cleanly and fails closed while TODOs remain
        res_m = g.init_skeleton(
            self.root, 'scope-manifest', out='skel/manifest.json', author='builder-1',
            job_id='job-skel-1', chart_path='reports/skel-chart.md', request_file='request.txt',
            readiness_file='readiness.md', mode='fast-scope',
        )
        self.assertEqual(res_m['status'], 'skeleton-initialized')
        skel_plan = g.read(self.root / 'skel/manifest.json')
        self.assertEqual(skel_plan['request']['source']['sha256'], g.file_sha(self.root / 'request.txt'))
        with self.assertRaisesRegex(ValueError, 'Unfinished or unexplained'):
            g.chart(self.root, skel_plan, {'reviewer': 'rev-1', 'verdict': 'PASS', 'manifestSha256': g.digest(skel_plan)})

        # 2. phase0-approval records exact hashes on a passing chart review
        (self.root / 'valid-manifest.json').write_text(json.dumps(self.plan))
        (self.root / 'valid-review.json').write_text(json.dumps(self.review()))
        res_p0 = g.init_skeleton(
            self.root, 'phase0-approval', out='skel/phase0-approval.json',
            manifest_path='valid-manifest.json', review_path='valid-review.json',
        )
        self.assertEqual(res_p0['status'], 'phase0-approval-recorded')
        p0_obj = g.read(self.root / 'skel/phase0-approval.json')
        self.assertEqual(p0_obj['approvedManifest']['canonicalJsonSha256'], g.digest(self.plan))

        # 3. evidence-batch retrieves cases.json and writes pre-bound evidence.json that fails closed until TODOs are filled
        res_ev = g.init_skeleton(
            self.root, 'evidence-batch', out_dir='skel/evidence',
            manifest_path='valid-manifest.json', review_path='valid-review.json',
            author='writer-1', publisher='example.com', basis='reported',
        )
        self.assertEqual(res_ev['count'], 1)
        ev_file = self.root / res_ev['items'][0]['evidence']
        ev_pkt = g.read(ev_file)
        self.assertEqual(ev_pkt['approvedPlan']['manifest']['sha256'], g.file_sha(self.root / 'valid-manifest.json'))
        with self.assertRaisesRegex(ValueError, 'Unfinished or unexplained'):
            g.analysis(self.root, ev_pkt)
        for k in ('decisionGap', 'finding', 'conditions', 'whatWouldChange', 'caseDecisions', 'whyNoQuantitativeAnalysis', 'reasoning'):
            ev_pkt[k] = f'Substantive verified prose for {k} grounded in source.txt.'
        g.analysis(self.root, ev_pkt)

    def test_compatible_text_medium_format_link_requirements_seal_draft_and_rebind_mechanical(self):
        # Reproduce exact trecklist-web / DroneZ pre-Phase-0 mechanical scenarios:
        # CR-9 ("text + comparison table" vs "text"), CR-10 (REQ-3 mapped to link-only A3/A4),
        # CR-11 ("comparison table/database" vs "comparison table/database - searchers want to choose..."),
        # plus Round-2 ("2 of 2") reviewer guardrails carried into writing via rebind_mechanical.
        plan = copy.deepcopy(self.plan)
        plan['preparationMode'] = 'fast-scope'
        plan.pop('newPageBriefs', None)
        plan['actions'][0]['format'] = 'comparison table/database - searchers want to choose between several flasks'
        plan['actions'][0]['resolved_deliverable'] = 'text'
        plan['actions'][0]['presentation']['medium'] = 'text + comparison table'
        link_row = {
            'id': 'A3', 'problem': 'Existing mug page has no link to travel thermos.',
            'solution': 'Add contextual inbound link in related gear section.',
            'bucket': 'add internal links', 'target': '/gear/travel-coffee-mug',
            'format': 'N/A', 'best_medium': 'N/A', 'resolved_deliverable': 'N/A',
            'serp_verdict': 'N/A', 'serp_evidence': 'N/A',
            'reader_question': 'N/A', 'answer': 'N/A', 'answer_placement': 'N/A',
        }
        plan['actions'].append(link_row)
        plan['request']['requirements'].append({
            'id': 'REQ-3',
            'description': 'Inbound internal links from existing travel mug coverage.',
            'acceptance': 'Contextual inbound link added without bumping updatedDate.',
            'actionIds': ['A3'],
        })
        plan['scopeBriefs'] = [{
            'actionId': 'A1',
            'target': plan['actions'][0]['target'],
            'identity': {
                'title': 'Best Travel Thermos: Heat Retention Compared',
                'pageType': 'comparison',
                'format': 'comparison table/database',
                'medium': 'text + comparison table',
            },
            'readerAndAnswer': {
                'question': plan['actions'][0]['reader_question'],
                'answer': plan['actions'][0]['answer'],
                'placement': plan['actions'][0]['answer_placement'],
            },
            'keywordEvidence': 'coffee thermos 6,600/mo (SEMrush US, checked 2026-11-15).',
            'whyNewPage': 'Existing mug page targets 12-16 oz commuter lids, not 24-40 oz insulated flasks.',
            'outline': [{'heading': 'Heat-Retention Comparison Table', 'purpose': 'Compare brand-stated hours and weights.'}],
            'takeaway': 'Thermos Stainless King 40 oz leads published 24-hour hot retention at $39.99.',
            'evidenceFiles': [{'path': 'source.txt', 'sha256': '0' * 64}],
        }]
        manifest_path = self.root / 'thermos-manifest.json'
        manifest_path.write_text(json.dumps(plan, indent=2))

        # 1. seal-draft refreshes stale SHA-256s and validates structure BEFORE chart-review!
        sealed = g.seal_draft(self.root, 'thermos-manifest.json', out='draft-thermos.md')
        self.assertEqual(sealed['status'], 'PASS')
        self.assertTrue((self.root / 'draft-thermos.md').is_file())

        # Genuine interactive vs static mismatch STILL fails closed
        bad_plan = g.read(manifest_path)
        bad_plan['actions'][0]['presentation']['medium'] = 'interactive calculator'
        bad_plan['actions'][0]['presentation']['interaction']['decision'] = 'build'
        bad_plan['actions'][0]['presentation']['readerInputs'] = ['Oz capacity']
        with self.assertRaisesRegex(ValueError, 'Action/presentation medium differs'):
            g.chart_structure(self.root, bad_plan)

        # 2. init-skeleton --kind chart-review creates pre-hashed skeleton with REQ-1 & REQ-3
        skel_rev = g.init_skeleton(
            self.root, 'chart-review', out='thermos-review.json',
            manifest_path='thermos-manifest.json', author='reviewer-1',
        )
        self.assertEqual(skel_rev['status'], 'chart-review-skeleton-initialized')

        # 3. Simulate Round-2 ("second and final allowed round (2 of 2)") FAIL with mechanical CR-9
        # and non-liability writer guardrails CR-5..CR-8 -> rebind_mechanical resolves & renders chart!
        r2_rev = g.read(self.root / 'thermos-review.json')
        r2_rev.update({
            'verdict': 'FAIL',
            'manifestSha256': 'f' * 64,
            'evidence': 'Second and final allowed round (2 of 2): content judged PASS-quality; CR-9 mechanical field mismatch plus writer limits CR-5..CR-6.',
            'requestCoverage': [
                {'requirementId': 'REQ-1', 'status': 'PASS', 'evidence': 'A1 satisfies core travel thermos comparison intent with primary brand specs.'},
                {'requirementId': 'REQ-3', 'status': 'PASS', 'evidence': 'A3 wires contextual inbound link from travel-coffee-mug without date bump.'},
            ],
            'findings': [
                {'id': 'CR-9', 'severity': 'mechanical', 'status': 'open', 'summary': 'presentation.medium says text + comparison table while resolved_deliverable says text.'},
                {'id': 'CR-5', 'severity': 'medium', 'status': 'open', 'summary': 'Stanley saved page says a full day; writer must cite a full day unless 24h listing is saved.'},
            ],
            'resolvedFindingIds': ['CR-1', 'CR-2', 'CR-3', 'CR-4'],
        })
        (self.root / 'thermos-review.json').write_text(json.dumps(r2_rev, indent=2))
        rebound = g.rebind_mechanical(
            self.root, 'thermos-manifest.json', 'thermos-review.json', out=plan['chartPath'],
        )
        self.assertEqual(rebound['status'], 'PASS')
        self.assertIn('CR-9', rebound['resolvedMechanicalIds'])
        self.assertEqual(rebound['carriedGuardrails'], 1)
        rendered_md = (self.root / plan['chartPath']).read_text()
        self.assertIn('## Reviewer guardrails carried into writing', rendered_md)
        self.assertIn('CR-5', rendered_md)
        g.chart(self.root, g.read(manifest_path), g.read(self.root / 'thermos-review.json'))
        g.saved_chart(self.root, g.read(manifest_path))

    def test_append_only_ledger_prefix_accepted_while_mutation_rejected(self):
        ledger = self.root / 'reports/trend-pass/ledger.md'
        ledger.parent.mkdir(parents=True, exist_ok=True)
        initial = '| 2026-11-13 | wegovy-pill-side-effects | HELD | chart-review PASS |\n'
        ledger.write_text(initial)
        plan = copy.deepcopy(self.plan)
        plan['evidenceFiles'].append(self.ref('reports/trend-pass/ledger.md'))
        (self.root / 'chart.md').write_text(g.render(plan))
        rev = {
            'verdict': 'PASS',
            'reviewer': 'independent-reviewer',
            'manifestSha256': g.digest(plan),
            'readinessSha256': g.file_sha(self.root / 'readiness.md'),
            'evidence': 'Verified all chart rows and primary evidence.',
            'requestCoverage': [{'requirementId': 'R1', 'status': 'PASS', 'evidence': 'Covered by A1.'}],
        }
        g.chart(self.root, plan, rev)

        # Appending later daily run rows to reports/trend-pass/ledger.md keeps historical prefix valid
        ledger.write_text(initial + '| 2026-11-14 | run note | N/A | appended daily row |\n')
        g.chart(self.root, plan, rev)

        # Editing historical prefix bytes inside ledger.md STILL fails closed
        ledger.write_text(initial.replace('HELD', 'KEPT') + '| 2026-11-14 | run note | N/A | appended daily row |\n')
        with self.assertRaisesRegex(ValueError, 'Changed artifact: reports/trend-pass/ledger.md'):
            g.chart(self.root, plan, rev)

        # Appending to non-ledger source evidence STILL fails closed
        ledger.write_text(initial + '| 2026-11-14 | run note | N/A | appended daily row |\n')
        orig_src = (self.root / 'source.txt').read_text()
        (self.root / 'source.txt').write_text(orig_src + '\nAppended unauthorized line\n')
        with self.assertRaisesRegex(ValueError, 'Changed artifact: source.txt'):
            g.chart(self.root, plan, rev)

    def test_inbound_link_inspection_accepts_committed_pre_edit_blob_sha(self):
        (self.root / 'existing.md').write_text('# Existing Guide\nPre-edit body text.\n')
        self.brief['inboundLinks']['placements'] = [{
            'source': '/existing',
            'target': self.row['target'],
            'section': 'Relevant fixture section',
            'anchor': 'Fixture answer',
            'purpose': 'Resolve related question',
            'inspection': self.ref('existing.md'),
        }]
        self.bind_plan()
        subprocess.run(['git', 'init', '-q'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'user.email', 'test@example.com'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'user.name', 'Test'], cwd=self.root, check=True)
        subprocess.run(['git', 'add', 'existing.md'], cwd=self.root, check=True)
        subprocess.run(['git', 'commit', '-qm', 'pre-edit existing page'], cwd=self.root, check=True)

        plan = copy.deepcopy(self.plan)
        rev = self.review()
        # Simulate Phase 6 editing existing.md to insert the approved inbound link
        (self.root / 'existing.md').write_text((self.root / 'existing.md').read_text() + '\nSee [New Guide](/guides/fixture).\n')
        g.chart(self.root, plan, rev)
        g.generation(self.root, plan, rev, self.packet, 'fixture')

    def test_prepare_write_packets_and_precheck_drafts_fixes_pipe_tables(self):
        run_dir = self.root / 'reports/mindmap-pass/run-packets'
        (run_dir / 'research/sources').mkdir(parents=True)
        (run_dir / 'research/sources/vendor-spec.txt').write_text(
            'URL: https://vendor.example/specs\nCheckedAt: 2026-11-15T12:00:00Z\n\nBattery lasts 18 hours under continuous load.\n'
        )
        manifest_path = run_dir / 'approval-manifest.json'
        manifest = copy.deepcopy(self.plan)
        manifest['actions'][0]['target'] = '/guides/vendor-battery-test'
        manifest['newPageBriefs'][0]['target'] = '/guides/vendor-battery-test'
        manifest['newPageBriefs'][0]['sources'] = [{'url': 'https://vendor.example/specs', 'title': 'Vendor Specs'}]
        manifest_path.write_text(json.dumps(manifest, indent=2))
        rev_path = run_dir / 'chart-review.json'
        rev_obj = self.review()
        rev_obj['findings'] = [{'id': 'CR-5', 'status': 'open', 'severity': 'medium', 'summary': 'Cite 18 hours only from saved spec sheet.'}]
        rev_path.write_text(json.dumps(rev_obj, indent=2))

        ev_dir = run_dir / 'evidence/vendor-battery-test'
        ev_dir.mkdir(parents=True)
        (ev_dir / 'evidence.json').write_text(json.dumps(self.packet, indent=2))

        res = g.prepare_write_packets(
            self.root,
            manifest_path=str(manifest_path.relative_to(self.root)),
            out_dir=str((run_dir / 'prompts').relative_to(self.root)),
            evidence_dir=str((run_dir / 'evidence').relative_to(self.root)),
            review_path=str(rev_path.relative_to(self.root)),
        )
        self.assertEqual(res['status'], 'PASS')
        self.assertEqual(res['count'], 1)
        sys_md = (run_dir / 'prompts/system.md').read_text()
        prompt_md = (run_dir / 'prompts/vendor-battery-test.prompt.md').read_text()
        urls_txt = (run_dir / 'prompts/vendor-battery-test.allowed-urls.txt').read_text()
        self.assertIn('structured `table` fields', sys_md)
        self.assertIn('CR-5', prompt_md)
        self.assertIn('Battery lasts 18 hours', prompt_md)
        self.assertIn('https://vendor.example/specs', urls_txt)

        drafts_dir = run_dir / 'drafts'
        drafts_dir.mkdir(parents=True)
        body_words = ' '.join(['Verified battery runtime analysis from primary spec sheet with measured discharge curve.'] * 95)
        draft_path = drafts_dir / 'vendor-battery-test.json'
        draft_path.write_text(json.dumps({
            'slug': 'vendor-battery-test',
            'title': 'Vendor Battery Runtime Guide',
            'sections': [{
                'heading': 'Runtime Comparison',
                'paragraphs': [
                    body_words + ' Source: https://vendor.example/specs and https://rogue.example/unverified',
                    '| Model | Runtime |\n| --- | --- |\n| Pro 1 | 18 hours |\n| Lite 2 | 12 hours |',
                ],
            }],
        }, indent=2))

        # Missing .meta.json + rogue URL + raw pipe table fails precheck
        bad = g.precheck_drafts(
            self.root,
            manifest_path=str(manifest_path.relative_to(self.root)),
            drafts_dir=str(drafts_dir.relative_to(self.root)),
            prompts_dir=str((run_dir / 'prompts').relative_to(self.root)),
            fix_pipe_tables=False,
        )
        self.assertEqual(bad['status'], 'FAIL')
        issue_kinds = {item['kind'] for item in bad['issues']}
        self.assertIn('missing-meta-json', issue_kinds)
        self.assertIn('pipe-table-in-paragraphs', issue_kinds)
        self.assertIn('unverified-external-url', issue_kinds)

        # Add .meta.json, remove rogue URL, and enable --fix-pipe-tables -> converts to structured table & PASSes!
        (drafts_dir / 'vendor-battery-test.json.meta.json').write_text(json.dumps({
            'provider': 'anthropic',
            'model': 'claude-opus-4-7',
        }))
        draft_obj = json.loads(draft_path.read_text())
        draft_obj['sections'][0]['paragraphs'][0] = body_words + ' Source: https://vendor.example/specs'
        draft_path.write_text(json.dumps(draft_obj, indent=2))

        fixed = g.precheck_drafts(
            self.root,
            manifest_path=str(manifest_path.relative_to(self.root)),
            drafts_dir=str(drafts_dir.relative_to(self.root)),
            prompts_dir=str((run_dir / 'prompts').relative_to(self.root)),
            fix_pipe_tables=True,
        )
        self.assertEqual(fixed['status'], 'PASS')
        repaired_obj = json.loads(draft_path.read_text())
        self.assertIn('table', repaired_obj['sections'][0])
        self.assertEqual(repaired_obj['sections'][0]['table']['headers'], ['Model', 'Runtime'])
        self.assertEqual(len(repaired_obj['sections'][0]['table']['rows']), 2)

    def test_check_write_scope_catches_unapproved_standalone_and_monolithic_edits_and_reverts(self):
        repo = self.root / 'scope-repo'
        (repo / 'src/content/guides').mkdir(parents=True)
        (repo / 'data').mkdir(parents=True)
        (repo / 'src/content/guides/approved-slug.md').write_text('# Approved\nInitial.\n')
        (repo / 'src/content/guides/stray-slug.md').write_text('# Stray\nInitial.\n')
        (repo / 'data/pages.json').write_text(json.dumps({
            '/guides/approved-slug': {'title': 'Approved', 'body': 'v1'},
            '/guides/other-locked': {'title': 'Locked', 'body': 'v1'},
        }, indent=2))
        subprocess.run(['git', 'init', '-q'], cwd=repo, check=True)
        subprocess.run(['git', 'config', 'user.email', 'test@example.com'], cwd=repo, check=True)
        subprocess.run(['git', 'config', 'user.name', 'Test'], cwd=repo, check=True)
        subprocess.run(['git', 'add', '.'], cwd=repo, check=True)
        subprocess.run(['git', 'commit', '-qm', 'init'], cwd=repo, check=True)

        manifest_path = repo / 'reports/run/approval-manifest.json'
        manifest_path.parent.mkdir(parents=True)
        manifest_path.write_text(json.dumps({
            'jobId': 'scope-job-1',
            'actions': [{'id': 'A1', 'bucket': 'create new content', 'target': '/guides/approved-slug'}],
        }))

        # Modify approved + stray standalone + unapproved key in monolithic JSON
        (repo / 'src/content/guides/approved-slug.md').write_text('# Approved\nUpdated.\n')
        (repo / 'src/content/guides/stray-slug.md').write_text('# Stray\nUnapproved edit!\n')
        (repo / 'data/pages.json').write_text(json.dumps({
            '/guides/approved-slug': {'title': 'Approved', 'body': 'v2'},
            '/guides/other-locked': {'title': 'Locked', 'body': 'UNAPPROVED_V2'},
        }, indent=2))

        chk_bad = g.check_write_scope(repo, manifest_path='reports/run/approval-manifest.json', fix=False)
        self.assertEqual(chk_bad['status'], 'FAIL')
        viol_paths = [v['file'] for v in chk_bad['violations']]
        self.assertIn('src/content/guides/stray-slug.md', viol_paths)
        self.assertIn('data/pages.json', viol_paths)

        # Fix monolithic JSON back to approved-only, and let check_write_scope(fix=True) revert stray standalone file
        (repo / 'data/pages.json').write_text(json.dumps({
            '/guides/approved-slug': {'title': 'Approved', 'body': 'v2'},
            '/guides/other-locked': {'title': 'Locked', 'body': 'v1'},
        }, indent=2))
        chk_fixed = g.check_write_scope(repo, manifest_path='reports/run/approval-manifest.json', fix=True)
        self.assertEqual(chk_fixed['status'], 'PASS')
        self.assertIn('src/content/guides/stray-slug.md', chk_fixed['reverted'])
        self.assertEqual((repo / 'src/content/guides/stray-slug.md').read_text(), '# Stray\nInitial.\n')

    def test_plan_batches_disjoint_sub_batching_for_large_manifests(self):
        small_path = self.root / 'small-manifest.json'
        small_path.write_text(json.dumps({
            'jobId': 'job-small',
            'actions': [
                {'id': 'A1', 'bucket': 'create new content', 'target': '/guides/p1'},
                {'id': 'A2', 'bucket': 'create new content', 'target': '/guides/p2'},
            ],
            'newPageBriefs': [{'target': '/guides/p1', 'inboundLinks': {'placements': [{'source': '/guides/hub'}]}}],
        }))
        small = g.plan_batches(self.root, manifest_path='small-manifest.json')
        self.assertFalse(small['subBatchingRecommended'])
        self.assertEqual(small['batchCount'], 1)
        self.assertTrue(small['disjointPartition'])

        large_path = self.root / 'large-manifest.json'
        large_path.write_text(json.dumps({
            'jobId': 'job-large',
            'actions': [
                {'id': f'A{i}', 'bucket': 'create new content', 'target': f'/guides/new-{i}'}
                for i in range(1, 6)
            ],
            'newPageBriefs': [
                {'target': '/guides/new-1', 'inboundLinks': {'placements': [{'source': '/guides/hub-a'}, {'source': '/guides/hub-b'}]}},
                {'target': '/guides/new-4', 'inboundLinks': {'placements': [{'source': '/guides/hub-a'}]}},
            ],
        }))
        large = g.plan_batches(self.root, manifest_path='large-manifest.json', max_new_pages=3)
        self.assertTrue(large['subBatchingRecommended'])
        self.assertTrue(large['disjointPartition'])
        self.assertGreaterEqual(large['batchCount'], 2)
        seen = []
        for b in large['batches']:
            seen.extend(b['routes'])
        self.assertEqual(len(seen), len(set(seen)))
        self.assertEqual(set(seen), {'/guides/new-1', '/guides/new-2', '/guides/new-3', '/guides/new-4', '/guides/new-5', '/guides/hub-a', '/guides/hub-b'})

        enr_path = self.root / 'enrichment-manifest.json'
        enr_path.write_text(json.dumps({
            'jobId': 'job-enrich-5',
            'actions': [
                {'id': f'E{i}', 'bucket': 'add section to existing page', 'target': f'/guides/existing-{i}'}
                for i in range(1, 6)
            ],
        }))
        enr = g.plan_batches(self.root, manifest_path='enrichment-manifest.json', max_new_pages=3)
        self.assertTrue(enr['subBatchingRecommended'])
        self.assertEqual(enr['batchCount'], 2)
        self.assertEqual(enr['totalNewPages'], 0)
        self.assertEqual(enr['totalEnrichments'], 5)
        self.assertEqual([len(b['routes']) for b in enr['batches']], [3, 2])
        self.assertEqual([b['actionIds'] for b in enr['batches']], [['E1', 'E2', 'E3'], ['E4', 'E5']])

    def test_prune_failed_routes_quarantines_only_failed_page_and_preserves_valid_chart_for_survivors(self):
        shutil.copyfile(Path(__file__).with_name('quarantine.py'), self.root / '.claude/tools/quarantine.py')
        subprocess.run(['git', 'init', '-q'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'user.email', 'test@example.com'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'user.name', 'Test'], cwd=self.root, check=True)
        (self.root / 'src/content/guides').mkdir(parents=True, exist_ok=True)
        (self.root / 'public').mkdir(parents=True, exist_ok=True)
        (self.root / 'src/content/guides/existing.md').write_text('# Existing\n')
        (self.root / 'public/sitemap.xml').write_text('<urlset>\n  <url><loc>https://fixture.invalid/existing</loc></url>\n</urlset>\n')
        subprocess.run(['git', 'add', '.'], cwd=self.root, check=True)
        subprocess.run(['git', 'commit', '-qm', 'init'], cwd=self.root, check=True)

        # Build a 2-page manifest (A1=/guides/fixture PASS, A2=/guides/bad-page FAIL, L2=inbound link for A2)
        row2 = copy.deepcopy(self.row)
        row2.update(id='A2', target='/guides/bad-page', reader_question='Which bad option fails?')
        brief2 = copy.deepcopy(self.brief)
        brief2.update(
            actionId='A2',
            target='/guides/bad-page',
            readerAndAnswer={'question': row2['reader_question'], 'answer': row2['answer'], 'placement': row2['answer_placement']},
            inboundLinks={'required': 1, 'placements': [self.link('/existing', '/guides/bad-page')]},
            outboundLinks={'placements': [self.link('/guides/bad-page', '/existing')]},
        )
        link_row = {k: 'n/a' for k in g.COLUMNS}
        link_row.update(id='L2', problem='Add inbound link to /guides/bad-page', solution='Link from /existing to /guides/bad-page', bucket='add internal links', target='/existing')

        self.plan['actions'].extend([row2, link_row])
        self.plan['newPageBriefs'].append(brief2)
        self.plan['request']['requirements'].append({
            'id': 'R2',
            'description': 'Cover bad-page comparison',
            'acceptance': 'Reader sees bad-page breakdown',
            'actionIds': ['A2', 'L2'],
        })
        self.bind_plan()
        g.chart(self.root, self.plan, self.review())

        # Simulate drafted files for both A1 (surviving) and A2 (failed)
        (self.root / 'src/content/guides/fixture.md').write_text('# Passing Page\n')
        (self.root / 'src/content/guides/bad-page.md').write_text('# Failing Page\n')
        (self.root / 'public/sitemap.xml').write_text(
            '<urlset>\n'
            '  <url><loc>https://fixture.invalid/existing</loc></url>\n'
            '  <url><loc>https://fixture.invalid/guides/fixture</loc></url>\n'
            '  <url><loc>https://fixture.invalid/guides/bad-page</loc></url>\n'
            '</urlset>\n'
        )
        snap = {
            'manifest': {'author': 'fixture-worker', 'canonicalBase': 'https://fixture.invalid', 'routes': [{'path': '/guides/fixture'}, {'path': '/guides/bad-page'}]},
            'routes': [{'path': '/guides/fixture', 'fingerprint': 'fp1'}, {'path': '/guides/bad-page', 'fingerprint': 'fp2'}],
        }
        snap['snapshotSha256'] = g.digest(snap)
        r_rev = {
            'reviewer': 'fixture-independent',
            'snapshotSha256': snap['snapshotSha256'],
            'routes': [
                {'path': '/guides/fixture', 'verdict': 'PASS', 'fingerprint': 'fp1'},
                {'path': '/guides/bad-page', 'verdict': 'FAIL', 'fingerprint': 'fp2'},
            ],
        }
        (self.root / 'multi-snap.json').write_text(json.dumps(snap))
        (self.root / 'multi-rev.json').write_text(json.dumps(r_rev))

        pruned = g.prune_failed_routes(
            self.root,
            manifest_path='plan.json',
            review_path='review.json',
            failed_routes=['/guides/bad-page'],
            reason='Final audit hard blocker on /guides/bad-page',
            skill='comparison-content-auto',
            snapshot_path='multi-snap.json',
            audit_review_path='multi-rev.json',
        )
        self.assertEqual(pruned['status'], 'PASS')
        self.assertEqual(pruned['prunedRoutes'], ['/guides/bad-page'])
        self.assertEqual(pruned['survivingSubstantiveRoutes'], ['/guides/fixture'])
        self.assertFalse((self.root / 'src/content/guides/bad-page.md').exists())
        self.assertTrue((self.root / 'src/content/guides/fixture.md').exists())
        self.assertNotIn('bad-page', (self.root / 'public/sitemap.xml').read_text())
        self.assertIn('/guides/fixture', (self.root / 'public/sitemap.xml').read_text())

        # Pruned manifest + review + chart still pass full validate-chart!
        saved_plan = g.read(self.root / 'plan.json')
        saved_rev = g.read(self.root / 'review.json')
        g.chart(self.root, saved_plan, saved_rev)
        g.saved_chart(self.root, saved_plan)

        # Projected snapshot + review contain ONLY the passing page
        proj_snap = g.read(self.root / pruned['projectedAuditPair']['snapshot'])
        proj_rev = g.read(self.root / pruned['projectedAuditPair']['review'])
        self.assertEqual([r['path'] for r in proj_snap['routes']], ['/guides/fixture'])
        self.assertEqual([r['path'] for r in proj_rev['routes']], ['/guides/fixture'])

        # And quarantine ticket was recorded ONLY for bad-page
        q_spec = importlib.util.spec_from_file_location('qm', self.root / '.claude/tools/quarantine.py')
        qm = importlib.util.module_from_spec(q_spec)
        q_spec.loader.exec_module(qm)
        self.assertTrue(qm.is_quarantined(self.root, 'comparison-content-auto', item_id='bad-page', route='/guides/bad-page'))
        self.assertFalse(qm.is_quarantined(self.root, 'comparison-content-auto', item_id='fixture', route='/guides/fixture'))

    def duplicate_chart_prune_fixture(self):
        shutil.copyfile(Path(__file__).with_name('quarantine.py'), self.root / '.claude/tools/quarantine.py')
        row = copy.deepcopy(self.row)
        row.update(id='A2', target='/guides/duplicate')
        brief = copy.deepcopy(self.brief)
        brief.update(actionId='A2', target=row['target'],
                     inboundLinks={'required': 1, 'placements': [self.link('/existing', row['target'])]},
                     outboundLinks={'placements': [self.link(row['target'], '/existing')]})
        self.plan['actions'].append(row)
        self.plan['newPageBriefs'].append(brief)
        self.plan['request']['requirements'][0]['actionIds'].append('A2')
        self.bind_plan()
        review = self.review()
        review.update(verdict='FAIL', round=1, findings=[
            {'id': 'DUP-A2', 'severity': 'duplicate-collision', 'status': 'open',
             'actionId': 'A2', 'target': row['target'], 'evidence': 'Synthetic duplicate already has an existing answer.'},
            {'id': 'FAQ-A1', 'severity': 'substantive', 'status': 'open',
             'issue': 'The surviving outline lacks researched FAQs.',
             'evidence': 'Synthetic outline inspection found no FAQ questions.',
             'requiredChange': 'Use the saved reader questions to plan the surviving page FAQs.'},
        ])
        (self.root / 'review.json').write_text(json.dumps(review))
        return review

    def test_first_fail_chart_prunes_only_duplicate_and_preserves_fail_and_guardrails(self):
        review = self.duplicate_chart_prune_fixture()
        original = (self.root / 'review.json').read_bytes()
        receipt = g.prune_failed_routes(self.root, 'plan.json', 'review.json', ['/guides/duplicate'],
                                        'Synthetic duplicate removed before writing; surviving scope remains independently reviewed.')
        plan, derived = g.read(self.root / 'plan.json'), g.read(self.root / 'review.json')
        self.assertEqual(receipt['prunedActionIds'], ['A2'])
        self.assertEqual(derived['verdict'], 'FAIL')
        self.assertEqual(derived['round'], 1)
        self.assertEqual(derived['findings'][0]['resolutionKind'], 'route-pruned')
        self.assertEqual(derived['findings'][1]['status'], 'open')
        self.assertIn(review['findings'][1]['requiredChange'], '\n'.join(plan['reviewerGuardrails']))
        self.assertEqual((self.root / derived['prunedReviewSource']['path']).read_bytes(), original)
        g.chart(self.root, plan, derived)
        g.rebind_mechanical(self.root, 'plan.json', 'review.json')
        self.assertEqual(g.read(self.root / 'review.json')['verdict'], 'FAIL')

    def test_duplicate_chart_prune_rejects_other_duplicate_liability_and_stale_review_without_mutation(self):
        review = self.duplicate_chart_prune_fixture()
        for kind in ('surviving-duplicate', 'liability', 'stale'):
            with self.subTest(kind=kind):
                changed = copy.deepcopy(review)
                if kind == 'surviving-duplicate':
                    changed['findings'][0].update(actionId='A1', target='/guides/fixture')
                elif kind == 'liability':
                    changed['liabilityBlock'] = True
                else:
                    changed['manifestSha256'] = '0' * 64
                (self.root / 'review.json').write_text(json.dumps(changed))
                before = {name: (self.root / name).read_bytes() for name in ('plan.json', 'review.json')}
                with self.assertRaises(ValueError):
                    g.prune_failed_routes(self.root, 'plan.json', 'review.json', ['/guides/duplicate'],
                                          'Synthetic rejected prune must retain all original input bytes and safety checks.')
                self.assertEqual(before, {name: (self.root / name).read_bytes() for name in before})

    def test_prune_failed_routes_handles_empty_outbound_and_pruned_link_hub_and_src_data_json(self):
        """Reproduces drones_and_defense partial-batch edge case:
        - A1 (/guides/fixture) links outbound ONLY to pruned sibling A2 (/guides/bad-page) AND outbound to existing hub (/existing) whose link-edit row L1 is ALSO pruned.
        - A1's inbound link comes from /existing (L1), which is pruned in --failed-route.
        - src/data/people.json contains both fixture and bad-page entries.
        - prune-failed-routes must NOT strip /existing from A1's outboundLinks when /existing is an existing page,
          AND must still pass chart validation even when outboundLinks.placements or inboundLinks.placements becomes [].
        """
        tools_dir = self.root / '.claude/tools'
        tools_dir.mkdir(parents=True, exist_ok=True)
        src_q = Path(__file__).with_name('quarantine.py')
        if src_q.is_file():
            (tools_dir / 'quarantine.py').write_bytes(src_q.read_bytes())

        subprocess.run(['git', 'init', '-q'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'user.email', 'test@example.com'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'user.name', 'Test'], cwd=self.root, check=True)
        (self.root / 'src/data').mkdir(parents=True, exist_ok=True)
        (self.root / 'src/data/people.json').write_text(json.dumps([{'slug': 'founder-zero', 'name': 'Zero'}]) + '\n')
        subprocess.run(['git', 'add', '.'], cwd=self.root, check=True)
        subprocess.run(['git', 'commit', '-qm', 'init'], cwd=self.root, check=True)

        # A1's ONLY outbound placement points to pruned net-new A2 (/guides/bad-page) -> becomes [] after prune!
        # A1's ONLY inbound placement comes from /existing (link-edit row L1), which is ALSO passed to --failed-route -> becomes [] after prune!
        self.brief['inboundLinks'] = {'required': 1, 'placements': [self.link('/existing', '/guides/fixture')]}
        self.brief['outboundLinks'] = {'placements': [self.link('/guides/fixture', '/guides/bad-page')]}

        row2 = copy.deepcopy(self.row)
        row2.update(id='A2', target='/guides/bad-page', reader_question='Who is bad-page?')
        brief2 = copy.deepcopy(self.brief)
        brief2.update(
            actionId='A2',
            target='/guides/bad-page',
            readerAndAnswer={'question': row2['reader_question'], 'answer': row2['answer'], 'placement': row2['answer_placement']},
            inboundLinks={'required': 1, 'placements': [self.link('/existing', '/guides/bad-page')]},
            outboundLinks={'placements': [self.link('/guides/bad-page', '/existing')]},
        )
        link_row = {k: 'n/a' for k in g.COLUMNS}
        link_row.update(id='L1', problem='Add inbound links on /existing', solution='Link from /existing to /guides/fixture and /guides/bad-page', bucket='add internal links', target='/existing')

        self.plan['actions'].extend([row2, link_row])
        self.plan['newPageBriefs'].append(brief2)
        self.plan['request']['requirements'][0]['actionIds'] = ['A1', 'A2', 'L1']
        self.bind_plan()
        g.chart(self.root, self.plan, self.review())

        # Simulate edits to src/data/people.json for both fixture (PASS) and bad-page (FAIL)
        (self.root / 'src/data/people.json').write_text(json.dumps([
            {'slug': 'founder-zero', 'name': 'Zero'},
            {'slug': 'fixture', 'route': '/guides/fixture', 'name': 'Pass Person'},
            {'slug': 'bad-page', 'route': '/guides/bad-page', 'name': 'Fail Person'},
        ], indent=2) + '\n')

        pruned = g.prune_failed_routes(
            self.root,
            manifest_path='plan.json',
            review_path='review.json',
            failed_routes=['/guides/bad-page', '/existing'],
            reason='Lowery failed depth check and /existing bound to older canonical job',
            skill='trend-pass-auto',
        )
        self.assertEqual(pruned['status'], 'PASS')
        self.assertEqual(pruned['survivingSubstantiveRoutes'], ['/guides/fixture'])
        saved_plan = g.read(self.root / 'plan.json')
        saved_rev = g.read(self.root / 'review.json')
        g.chart(self.root, saved_plan, saved_rev)
        g.saved_chart(self.root, saved_plan)

        # Verify src/data/people.json kept founder-zero + fixture, and dropped bad-page
        people_after = json.loads((self.root / 'src/data/people.json').read_text())
        self.assertEqual([p['slug'] for p in people_after], ['founder-zero', 'fixture'])

    def test_prune_failed_routes_reverts_dict_pages_and_top_level_dicts(self):
        tools_dir = self.root / '.claude/tools'
        tools_dir.mkdir(parents=True, exist_ok=True)
        src_q = Path(__file__).with_name('quarantine.py')
        if src_q.is_file():
            (tools_dir / 'quarantine.py').write_bytes(src_q.read_bytes())

        subprocess.run(['git', 'init', '-q'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'user.email', 'test@example.com'], cwd=self.root, check=True)
        subprocess.run(['git', 'config', 'user.name', 'Test'], cwd=self.root, check=True)
        (self.root / 'data').mkdir(parents=True, exist_ok=True)
        (self.root / 'public').mkdir(parents=True, exist_ok=True)
        (self.root / 'data/books-ledger.json').write_text(json.dumps({'pages': {'existing': {'hub': 'guides'}}}) + '\n')
        (self.root / 'data/related.json').write_text(json.dumps({'existing': ['a']}) + '\n')
        (self.root / 'public/sitemap-guides.xml').write_text('<urlset><url><loc>https://fixture.invalid/guides/existing</loc></url></urlset>\n')
        subprocess.run(['git', 'add', '.'], cwd=self.root, check=True)
        subprocess.run(['git', 'commit', '-qm', 'init'], cwd=self.root, check=True)

        row2 = copy.deepcopy(self.row)
        row2.update(id='A2', target='/guides/bad-page', reader_question='Who is bad-page?')
        brief2 = copy.deepcopy(self.brief)
        brief2.update(
            actionId='A2',
            target='/guides/bad-page',
            readerAndAnswer={'question': row2['reader_question'], 'answer': row2['answer'], 'placement': row2['answer_placement']},
            inboundLinks={'required': 1, 'placements': [self.link('/existing', '/guides/bad-page')]},
            outboundLinks={'placements': [self.link('/guides/bad-page', '/existing')]},
        )
        self.plan['actions'].append(row2)
        self.plan['newPageBriefs'].append(brief2)
        self.plan['request']['requirements'][0]['actionIds'] = ['A1', 'A2']
        self.bind_plan()
        g.chart(self.root, self.plan, self.review())

        (self.root / 'data/books-ledger.json').write_text(json.dumps({'pages': {
            'existing': {'hub': 'guides'},
            'fixture': {'hub': 'guides'},
            'bad-page': {'hub': 'guides'},
        }}, indent=2) + '\n')
        (self.root / 'data/related.json').write_text(json.dumps({
            'existing': ['a'],
            'fixture': ['existing'],
            'bad-page': ['existing'],
        }, indent=2) + '\n')
        (self.root / 'public/sitemap-guides.xml').write_text(
            '<urlset>\n'
            '  <url><loc>https://fixture.invalid/guides/existing</loc></url>\n'
            '  <url><loc>https://fixture.invalid/guides/fixture</loc></url>\n'
            '  <url><loc>https://fixture.invalid/guides/bad-page</loc></url>\n'
            '</urlset>\n'
        )

        pruned = g.prune_failed_routes(
            self.root,
            manifest_path='plan.json',
            review_path='review.json',
            failed_routes=['/guides/bad-page'],
            reason='Final audit blocker on /guides/bad-page',
            skill='competitor-monitor-auto',
        )
        self.assertEqual(pruned['status'], 'PASS')
        books_after = json.loads((self.root / 'data/books-ledger.json').read_text())
        self.assertEqual(sorted(books_after['pages'].keys()), ['existing', 'fixture'])
        related_after = json.loads((self.root / 'data/related.json').read_text())
        self.assertEqual(sorted(related_after.keys()), ['existing', 'fixture'])
        sm_after = (self.root / 'public/sitemap-guides.xml').read_text()
        self.assertIn('/guides/fixture', sm_after)
        self.assertNotIn('/guides/bad-page', sm_after)

    def test_rebind_mechanical_carry_round1_guardrails_preserves_findings_and_blocks_duplicates(self):
        self.bind_plan()
        # 1. Duplicate-collision finding in Round 1 must still be blocked
        dup_rev = self.review()
        dup_rev['verdict'] = 'FAIL'
        dup_rev['round'] = 1
        dup_rev['findings'] = [{'id': 'F1', 'severity': 'duplicate-collision', 'status': 'open', 'fix': 'Already covered by /existing'}]
        (self.root / 'review.json').write_text(json.dumps(dup_rev))
        with self.assertRaisesRegex(ValueError, 'duplicate-collision'):
            g.rebind_mechanical(self.root, 'plan.json', 'review.json', carry_round1_guardrails=True)

        # 2. Non-liability, non-duplicate Round-1 finding (including "substantive", requestCoverage FAIL, and negated prose like "No duplicate-collision" / "no liabilityBlock") carries into reviewerGuardrails by default and passes chart validation
        r1_rev = self.review()
        r1_rev['verdict'] = 'FAIL'
        r1_rev['round'] = 1
        r1_rev['requestCoverage'] = [{'requirementId': 'R1', 'status': 'FAIL', 'evidence': 'A1 scope needs to cover FAQ schema cells as well as the main table.'}]
        r1_rev['findings'] = [
            {'id': 'F2', 'severity': 'substantive', 'status': 'open', 'fix': 'Clarify the 30-day roaming fair-use cap in Section 2'},
            {'id': 'CR9-DUP', 'severity': 'medium', 'status': 'open', 'finding': 'No duplicate-collision ruling; proceeds as a new page and no liabilityBlock arises.'},
        ]
        (self.root / 'review.json').write_text(json.dumps(r1_rev))
        res = g.rebind_mechanical(self.root, 'plan.json', 'review.json')
        self.assertEqual(res['status'], 'PASS')
        self.assertEqual(res['carriedGuardrails'], 3)
        saved_plan = g.read(self.root / 'plan.json')
        saved_rev = g.read(self.root / 'review.json')
        self.assertIn('Clarify the 30-day roaming fair-use cap', saved_plan['reviewerGuardrails'][0])
        self.assertEqual(saved_rev['requestCoverage'][0]['status'], 'PASS')
        self.assertEqual(saved_rev['requestCoverage'][0]['priorStatus'], 'FAIL')
        g.chart(self.root, saved_plan, saved_rev)
        g.saved_chart(self.root, saved_plan)

    def test_rebind_mechanical_syncs_sibling_chart_decision_review(self):
        self.bind_plan()
        r1_rev = self.review()
        r1_rev['verdict'] = 'FAIL'
        r1_rev['round'] = 1
        r1_rev['findings'] = [
            {'id': 'CR-F1', 'severity': 'substantive', 'status': 'open', 'fix': 'Tighten wording guardrail in Section 2'},
        ]
        (self.root / 'review.json').write_text(json.dumps(r1_rev))
        dr_path = self.root / 'chart-decision-review.json'
        dr_path.write_text(json.dumps({
            'author': g.read(self.root / 'plan.json')['author'],
            'reviewer': r1_rev['reviewer'],
            'verdict': 'FAIL',
            'chartSha256': '0' * 64,
            'intakeSha256': '1' * 64,
            'pendingDecisions': [],
            'decisionsSha256': '2' * 64,
        }, indent=2))
        res = g.rebind_mechanical(self.root, 'plan.json', 'review.json', carry_round1_guardrails=True)
        self.assertEqual(res['status'], 'PASS')
        self.assertEqual(res['syncedDecisionReviews'], ['chart-decision-review.json'])
        synced_dr = g.read(dr_path)
        self.assertEqual(synced_dr['verdict'], 'PASS')
        self.assertEqual(synced_dr['priorVerdictRetained'], 'FAIL')
        self.assertEqual(synced_dr['chartSha256'], g.file_sha(self.root / 'chart.md'))

    def test_rebind_mechanical_blocks_zero_action_manifest_when_round1_review_fails(self):
        self.bind_plan()
        zero_plan = g.read(self.root / 'plan.json')
        zero_plan['actions'] = []
        zero_plan['newPageBriefs'] = []
        zero_plan['request'] = {'source': zero_plan['request']['source'], 'goal': 'No addition', 'requirements': []}
        g.refresh_manifest_hashes(self.root, zero_plan)
        (self.root / 'plan.json').write_text(json.dumps(zero_plan, indent=2) + '\n')

        fail_rev = self.review()
        fail_rev['verdict'] = 'FAIL'
        fail_rev['round'] = 1
        fail_rev['requestCoverage'] = []
        fail_rev['findings'] = [
            {'id': 'CR-1', 'severity': 'substantive', 'status': 'open', 'fix': 'Enrich /guides/existing instead of dropping C0001'},
        ]
        (self.root / 'review.json').write_text(json.dumps(fail_rev))
        with self.assertRaisesRegex(ValueError, 'zero actionable routes'):
            g.rebind_mechanical(self.root, 'plan.json', 'review.json', carry_round1_guardrails=True)

        pass_rev = dict(fail_rev, verdict='PASS', findings=[])
        (self.root / 'review.json').write_text(json.dumps(pass_rev))
        res_ok = g.rebind_mechanical(self.root, 'plan.json', 'review.json', render_chart_flag=False, carry_round1_guardrails=True)
        self.assertEqual(res_ok['status'], 'PASS')

    def test_precheck_drafts_scans_all_split_data_ts_files_without_false_positives_and_catches_broken_slugs(self):
        self.bind_plan()
        # Add split data/*.ts files (like guides-fable-5-2.ts and comparisons-alternatives-20261113.ts)
        (self.root / 'data').mkdir(parents=True, exist_ok=True)
        (self.root / 'data/guides-fable-5-2.ts').write_text('export const g = [{ slug: "claude-fable-5-2-explained" }];\n')
        (self.root / 'data/comparisons-alternatives-20261113.ts').write_text('export const c = [{ slug: "cursor-alternatives" }];\n')
        (self.root / 'data/guides-quoted.ts').write_text('export const q = [{ "slug": "hubspot-aeo-review" }, { \'slug\': \'quoted-single-guide\' }, { relatedSlug: "not-a-route" }];\n')
        (self.root / 'public').mkdir(parents=True, exist_ok=True)
        (self.root / 'public/search-index.json').write_text(json.dumps([{'url': '/guides/indexed-only-guide'}]))

        drafts = self.root / 'drafts'
        drafts.mkdir(parents=True, exist_ok=True)
        filler = 'In our internal modeling of 10-page PDF runs at $20/mo vs $100/mo, ' + ' '.join(['substantive'] * 950)
        good_draft = {
            'sections': [{
                'heading': 'Overview',
                'paragraphs': [
                    filler + ' See [Fable](/guides/claude-fable-5-2-explained), [Alts](/comparisons/cursor-alternatives), [HubSpot](/guides/hubspot-aeo-review), [Quoted](/guides/quoted-single-guide), and [Indexed](/guides/indexed-only-guide).'
                ],
                'table': {
                    'headers': ['Scenario', 'Monthly Cost'],
                    'rows': [['Light (10 runs)', '$20'], ['Heavy (100 runs)', '$100']],
                },
            }]
        }
        (drafts / 'fixture.json').write_text(json.dumps(good_draft))
        (drafts / 'fixture.meta.json').write_text(json.dumps({'provider': 'anthropic', 'model': 'claude-opus-4-7'}))

        res_ok = g.precheck_drafts(self.root, 'plan.json', 'drafts')
        self.assertEqual(res_ok['status'], 'PASS', res_ok)

        # Now add a genuinely broken internal link and confirm it IS caught
        bad_draft = {
            'sections': [{
                'heading': 'Overview',
                'paragraphs': [filler + ' See [Missing](/guides/nonexistent-phantom-slug) and [Non-route](/guides/not-a-route).'],
            }]
        }
        (drafts / 'fixture.json').write_text(json.dumps(bad_draft))
        res_bad = g.precheck_drafts(self.root, 'plan.json', 'drafts')
        self.assertEqual(res_bad['status'], 'FAIL')
        self.assertTrue(any(i['kind'] == 'broken-internal-link' and 'nonexistent-phantom-slug' in i['detail'] for i in res_bad['issues']))
        self.assertTrue(any(i['kind'] == 'broken-internal-link' and 'not-a-route' in i['detail'] for i in res_bad['issues']))

        # Also verify prepare_write_packets emits basis-specific reported guidance + first-mention link contract
        ev_dir = self.root / 'evidence/fixture'
        ev_dir.mkdir(parents=True, exist_ok=True)
        (ev_dir / 'evidence.json').write_text(json.dumps({'route': '/guides/fixture', 'basis': 'reported'}))
        pkt_res = g.prepare_write_packets(self.root, 'plan.json', 'prompts', evidence_dir='evidence')
        self.assertEqual(pkt_res['status'], 'PASS')
        sys_txt = (self.root / 'prompts/system.md').read_text()
        prompt_txt = (self.root / 'prompts/fixture.prompt.md').read_text()
        self.assertIn('Hyperlink the VERY FIRST mention', sys_txt)
        self.assertIn('Basis is `"reported"`', prompt_txt)
        self.assertIn('NEVER claim hands-on product execution', prompt_txt)



    def test_prewrite_check_blocks_locked_review_slot_before_writer_spend(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run(['git', 'init', '-q'], cwd=repo, check=True)
            tools = repo / '.claude/tools'
            tools.mkdir(parents=True, exist_ok=True)
            (repo / '.claude/content-review-policy.json').write_bytes((Path(__file__).resolve().parents[1] / 'content-review-policy.json').read_bytes())
            for fn in ('content-review-policy.py', 'content-review-durable.py'):
                src_f = Path(__file__).with_name(fn)
                if src_f.is_file():
                    (tools / fn).write_bytes(src_f.read_bytes())
            import importlib.util
            sp = importlib.util.spec_from_file_location('_t_pol', tools / 'content-review-policy.py')
            pol = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(pol)
            base = 'https://www.layer3labs.io'
            j = pol.Journal(repo, base, '/guides/locked-route/')
            j.path.parent.mkdir(parents=True, exist_ok=True)
            j.path.write_text(json.dumps({
                'kind': 'reserved',
                'cycleId': 'cyc-sg-1',
                'jobId': 'search-gap-stuck-job',
                'round': 1,
                'ceiling': 2,
                'profile': 'standard',
                'admission': {'path': 'missing.json', 'sha256': 'b' * 64},
            }) + '\n')
            m_file = repo / 'reports/run/approval-manifest.json'
            m_file.parent.mkdir(parents=True, exist_ok=True)
            plan = {'canonicalBase': base, 'jobId': 'search-gap-new-job'}
            with self.assertRaises(ValueError) as ctx:
                g._prewrite_check_review_slots_and_archive(repo, m_file, plan, ['/guides/locked-route/'])
            self.assertIn('Pre-write blocker detected BEFORE content_gen.py ran', str(ctx.exception))
            self.assertIn('/guides/locked-route/', str(ctx.exception))

    def test_write_scope_allows_ia_json_and_parent_hub_while_blocking_rogue_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run(['git', 'init', '-q'], cwd=repo, check=True)
            subprocess.run(['git', 'config', 'user.email', 'test@example.com'], cwd=repo, check=True)
            subprocess.run(['git', 'config', 'user.name', 'Test'], cwd=repo, check=True)
            for rel, body in (
                ('content/guides/ia.json', json.dumps({'hubs': [{'slug': 'bryce-canyon'}], 'pages': [{'hub': 'bryce-canyon', 'slug': 'bryce-canyon-shuttle'}]})),
                ('content/guides/hubs/bryce-canyon.json', json.dumps({'slug': 'bryce-canyon', 'spokes': ['bryce-canyon-shuttle']})),
                ('content/guides/pages/rogue-page.json', json.dumps({'slug': 'rogue-page'})),
                ('sitemap.xml', '<urlset></urlset>\n'),
                ('search-index.json', '[]\n'),
            ):
                p = repo / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(body)
            subprocess.run(['git', 'add', '.'], cwd=repo, check=True)
            subprocess.run(['git', 'commit', '-q', '-m', 'init'], cwd=repo, check=True)

            manifest = {
                'actions': [
                    {'id': 'A1', 'bucket': 'create new content', 'target': '/guides/bryce-canyon/bryce-canyon-visitor-center/'},
                ],
                'newPageBriefs': [],
            }
            (repo / 'reports/run').mkdir(parents=True, exist_ok=True)
            (repo / 'reports/run/approval-manifest.json').write_text(json.dumps(manifest))

            # Approved edits: new guide page + ia.json + parent hub JSON + sitemap.xml + search-index.json
            (repo / 'content/guides/pages/bryce-canyon-visitor-center.json').write_text('{"slug":"bryce-canyon-visitor-center"}\n')
            (repo / 'content/guides/ia.json').write_text(json.dumps({
                'hubs': [{'slug': 'bryce-canyon'}],
                'pages': [
                    {'hub': 'bryce-canyon', 'slug': 'bryce-canyon-shuttle'},
                    {'hub': 'bryce-canyon', 'slug': 'bryce-canyon-visitor-center'},
                ],
            }))
            (repo / 'content/guides/hubs/bryce-canyon.json').write_text(json.dumps({
                'slug': 'bryce-canyon',
                'spokes': ['bryce-canyon-shuttle', 'bryce-canyon-visitor-center'],
            }))
            (repo / 'sitemap.xml').write_text('<urlset><url><loc>https://example.com/guides/bryce-canyon/bryce-canyon-visitor-center/</loc></url></urlset>\n')
            (repo / 'search-index.json').write_text('[{"u":"/guides/bryce-canyon/bryce-canyon-visitor-center/"}]\n')

            res_ok = g.check_write_scope(repo, 'reports/run/approval-manifest.json')
            self.assertEqual(res_ok['status'], 'PASS', res_ok)

            # Rogue standalone content page modification must still be caught
            (repo / 'content/guides/pages/rogue-page.json').write_text('{"slug":"rogue-page","tampered":true}\n')
            res_bad = g.check_write_scope(repo, 'reports/run/approval-manifest.json')
            self.assertEqual(res_bad['status'], 'FAIL')
            self.assertEqual([v['file'] for v in res_bad['violations']], ['content/guides/pages/rogue-page.json'])

    def test_prepare_write_packets_and_precheck_enforce_publishers_take_and_flag_tagline_boilerplate(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            for rel, body in (
                ('.claude/commands/_experience.md', 'B2B AI implementation publisher.'),
                ('.claude/commands/_approved-cases.json', '{"records":[]}'),
                ('src/utils/reviewerNotes.ts', 'export const REVIEWER_NOTES: Record<string, any> = {}\n'),
                ('reports/run/research/sources/doc.txt', 'URL: https://vendor.example/pricing\nPro costs $20/mo.\n'),
            ):
                p = repo / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(body)
            tools = repo / '.claude/tools'
            tools.mkdir(parents=True, exist_ok=True)
            for fn in ('mindmap-tracks.py', 'rendered-audit.py'):
                src_f = Path(__file__).with_name(fn)
                if src_f.is_file():
                    (tools / fn).write_bytes(src_f.read_bytes())

            manifest = {
                'schemaVersion': 1,
                'jobId': 'test-xtrends-1',
                'source': 'x-trends-mindmap-auto',
                'actions': [
                    {'id': 'A1', 'bucket': 'create new content', 'target': '/guides/tool-explained', 'solution': 'Explain Tool'},
                    {'id': 'A2', 'bucket': 'create new content', 'target': '/people/jane-founder', 'solution': 'Profile Jane'},
                ],
                'newPageBriefs': [
                    {
                        'actionId': 'A1',
                        'target': '/guides/tool-explained',
                        'identity': {'title': 'Tool Explained', 'pageType': 'guide'},
                        'readerAndAnswer': {'question': 'What does Tool cost?', 'answer': '$20/mo', 'placement': 'Section 1'},
                        'sources': [{'url': 'https://vendor.example/pricing', 'title': 'Pricing'}],
                    },
                    {
                        'actionId': 'A2',
                        'target': '/people/jane-founder',
                        'identity': {'title': 'Jane Founder', 'pageType': 'guide'},
                        'readerAndAnswer': {'question': 'Who is Jane?', 'answer': 'Founder', 'placement': 'Section 1'},
                        'sources': [{'url': 'https://vendor.example/pricing', 'title': 'Bio'}],
                    },
                ],
            }
            (repo / 'reports/run/approval-manifest.json').write_text(json.dumps(manifest))

            # Even without .claude/reviewer-voice-profile.json, prepare_write_packets emits Reviewer Note + register-reviewer-note when store exists
            pkt = g.prepare_write_packets(repo, 'reports/run/approval-manifest.json', 'reports/run/prompts')
            self.assertEqual(pkt['status'], 'PASS')
            prompt_txt = (repo / 'reports/run/prompts/tool-explained.prompt.md').read_text()
            self.assertIn('Generate Fresh Page-Specific Reviewer Note', prompt_txt)
            self.assertIn('register-reviewer-note --route "/guides/tool-explained"', prompt_txt)

            # Draft with ONLY generic tagline + missing reviewerNote is flagged on Round 1 (even without mindmapTrack), while /people/ bio stays exempt
            drafts = repo / 'reports/run/drafts'
            drafts.mkdir(parents=True, exist_ok=True)
            tagline_words = (
                'At Layer3Labs, we build custom artificial intelligence (AI) agents for small businesses. '
                'In our review of the primary documentation, we read the official pricing pages carefully. '
                + ('Plain factual sentence from vendor documentation. ' * 150)
            )
            for slug_name in ('tool-explained', 'jane-founder'):
                (drafts / f'{slug_name}.json').write_text(json.dumps({
                    'slug': slug_name,
                    'sections': [{'heading': 'Overview', 'paragraphs': [tagline_words]}],
                }))
                (drafts / f'{slug_name}.meta.json').write_text(json.dumps({'provider': 'anthropic', 'model': 'claude-opus-4-7'}))

            r1 = g.precheck_drafts(repo, 'reports/run/approval-manifest.json', 'reports/run/drafts', prompts_dir='reports/run/prompts')
            self.assertEqual(r1['status'], 'FAIL')
            by_slug_kinds = [(i['slug'], i['kind']) for i in r1['issues']]
            self.assertIn(('tool-explained', 'missing-substantive-internal-proof'), by_slug_kinds)
            self.assertIn(('tool-explained', 'tagline-only-proof'), by_slug_kinds)
            self.assertIn(('tool-explained', 'boilerplate-doc-review-filler'), by_slug_kinds)
            self.assertIn(('tool-explained', 'missing-reviewer-note'), by_slug_kinds)
            self.assertFalse(any(s == 'jane-founder' for s, _ in by_slug_kinds))

            # Round 2 honors Zero-Block (does not stall auto-publish)
            r2 = g.precheck_drafts(repo, 'reports/run/approval-manifest.json', 'reports/run/drafts', prompts_dir='reports/run/prompts')
            self.assertEqual(r2['status'], 'PASS')

    def test_news_radar_guides_enforce_hard_para1_hook_and_walk_away_counterexample(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / '.claude/commands').mkdir(parents=True)
            (repo / 'src/utils').mkdir(parents=True)
            (repo / 'src/utils/reviewerNotes.ts').write_text(
                'export const REVIEWER_NOTES = {\n'
                '  "/guides/molmo-3-explained": { label: "Publisher\'s Take", note: "Wait for independent replications and a published weights license before committing engineering hours." }\n'
                '};\n'
            )
            (repo / 'reports/news-radar/build-1/prompts').mkdir(parents=True)
            (repo / 'reports/news-radar/build-1/drafts').mkdir(parents=True)
            manifest = {
                'schemaVersion': 1,
                'jobId': 'news-radar-2026-12-04-test',
                'source': 'reports/news-radar/build-1/request-brief.txt',
                'chartPath': 'reports/mindmap-pass/2026-12-04-news-test.md',
                'actions': [
                    {'id': 'A1', 'bucket': 'create new content', 'target': '/guides/molmo-3-explained', 'solution': 'Explain Molmo 3'},
                    {'id': 'A2', 'bucket': 'create new content', 'target': '/companies/who-is-teddy-ort', 'solution': 'Profile Teddy Ort'},
                ],
                'newPageBriefs': [
                    {
                        'actionId': 'A1',
                        'target': '/guides/molmo-3-explained',
                        'identity': {'title': 'Molmo 3 Explained', 'pageType': 'guide'},
                        'readerAndAnswer': {'question': 'What is Molmo 3?', 'answer': 'Open 4B/8B 3D VLM', 'placement': 'Section 1'},
                        'sources': [{'url': 'https://allenai.org/blog/molmo3', 'title': 'Ai2 Blog'}],
                    },
                    {
                        'actionId': 'A2',
                        'target': '/companies/who-is-teddy-ort',
                        'identity': {'title': 'Who Is Teddy Ort?', 'pageType': 'guide'},
                        'readerAndAnswer': {'question': 'Who is Teddy Ort?', 'answer': 'Symbotic CTO', 'placement': 'Section 1'},
                        'sources': [{'url': 'https://symbotic.example/leadership', 'title': 'Symbotic'}],
                    },
                ],
            }
            (repo / 'reports/news-radar/build-1/approval-manifest.json').write_text(json.dumps(manifest))
            pkt = g.prepare_write_packets(repo, 'reports/news-radar/build-1/approval-manifest.json', 'reports/news-radar/build-1/prompts')
            self.assertEqual(pkt['status'], 'PASS')
            molmo_prompt = (repo / 'reports/news-radar/build-1/prompts/molmo-3-explained.prompt.md').read_text()
            self.assertIn('Hard Precheck Gate for News Radar & Launch Guides', molmo_prompt)
            bio_prompt = (repo / 'reports/news-radar/build-1/prompts/who-is-teddy-ort.prompt.md').read_text()
            self.assertNotIn('Hard Precheck Gate for News Radar & Launch Guides', bio_prompt)

            # Even if .precheck-round1.done already exists, missing P1 numeric unit or walk-away counterexample hard-fails News Radar guide
            (repo / 'reports/news-radar/build-1/prompts/molmo-3-explained.precheck-round1.done').write_text('round1-coached\n')
            filler = ' '.join(['verified'] * 950)
            (repo / 'reports/news-radar/build-1/drafts/molmo-3-explained.json').write_text(json.dumps({
                'slug': 'molmo-3-explained',
                'introText': ['Molmo 3 is an open vision-language model scoring 83.0 vs 62.0 on Depth-Eval in vendor benchmarks.'],
                'sections': [{
                    'heading': 'Benchmark Deltas',
                    'content': ['In our internal calculation across 12 rows, Molmo 3 leads on depth. ' + filler],
                    'table': {'headers': ['Benchmark', 'Delta'], 'rows': [['Depth-Eval', '+21.0']]},
                }],
            }))
            (repo / 'reports/news-radar/build-1/drafts/molmo-3-explained.json.meta.json').write_text(json.dumps({'provider': 'google', 'model': 'gemini-3.8-flash'}))
            (repo / 'reports/news-radar/build-1/drafts/who-is-teddy-ort.json').write_text(json.dumps({
                'slug': 'who-is-teddy-ort',
                'introText': ['Teddy Ort was appointed Chief Technology Officer of Symbotic in December 2026.'],
                'sections': [{'heading': 'Career', 'content': [filler]}],
            }))
            (repo / 'reports/news-radar/build-1/drafts/who-is-teddy-ort.json.meta.json').write_text(json.dumps({'provider': 'google', 'model': 'gemini-3.8-flash'}))

            bad = g.precheck_drafts(
                repo,
                'reports/news-radar/build-1/approval-manifest.json',
                'reports/news-radar/build-1/drafts',
                prompts_dir='reports/news-radar/build-1/prompts',
            )
            self.assertEqual(bad['status'], 'FAIL')
            by_slug_kinds = [(i['slug'], i['kind']) for i in bad['issues']]
            self.assertIn(('molmo-3-explained', 'missing-para1-numeric-hook'), by_slug_kinds)
            self.assertIn(('molmo-3-explained', 'missing-counterexample'), by_slug_kinds)
            self.assertFalse(any(s == 'who-is-teddy-ort' for s, _ in by_slug_kinds))

            # Add P1 unit hook + explicit top-half walk-away counterexample -> PASS!
            (repo / 'reports/news-radar/build-1/drafts/molmo-3-explained.json').write_text(json.dumps({
                'slug': 'molmo-3-explained',
                'introText': ['Molmo 3 is released in 4B and 8B parameter sizes and scores 76.0% vs 58.3% on Distance-Eval.'],
                'sections': [{
                    'heading': 'Benchmark Deltas',
                    'content': [
                        'In our internal calculation across 12 rows, Molmo 3 leads on depth. '
                        'When to walk away (counterexample): Skip Molmo 3 if your pipeline requires dense 2D mask segmentation where SAM 3 wins by 8.2 mIoU. '
                        + filler
                    ],
                    'table': {'headers': ['Benchmark', 'Delta'], 'rows': [['Depth-Eval', '+21.0']]},
                }],
            }))
            good = g.precheck_drafts(
                repo,
                'reports/news-radar/build-1/approval-manifest.json',
                'reports/news-radar/build-1/drafts',
                prompts_dir='reports/news-radar/build-1/prompts',
            )
            self.assertEqual(good['status'], 'PASS', good)

    def test_unified_round1_five_signal_precheck_optout_ban_and_body_edit_backfill(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / 'the_bot_scout'
            (repo / '.claude/commands').mkdir(parents=True)
            (repo / 'src/data').mkdir(parents=True)
            (repo / 'src/pages/tools').mkdir(parents=True)
            (repo / 'src/data/reviewer-notes.ts').write_text('export const REVIEWER_NOTES: Record<string, any> = {};\n')
            (repo / 'src/pages/tools/robot-roi-calculator.tsx').write_text('export default function Page() { const title = "Robot ROI Calculator"; return null; }\n')
            (repo / 'reports/run/prompts').mkdir(parents=True)
            (repo / 'reports/run/drafts').mkdir(parents=True)

            manifest = {
                'schemaVersion': 1,
                'jobId': 'autocomplete-2026-12-05',
                'source': 'reports/mindmap-pass/2026-12-05-autocomplete-brief.md',
                'chartPath': 'reports/mindmap-pass/2026-12-05-autocomplete.md',
                'actions': [
                    {'id': 'A1', 'bucket': 'create new content', 'target': '/companies/minimal-robotics', 'solution': 'Evaluate Minimal Robotics robot ROI'},
                    {'id': 'B1', 'bucket': 'update existing body text', 'target': '/guides/warehouse-robot-safety', 'solution': 'Refresh warehouse robot safety guide'},
                ],
                'newPageBriefs': [
                    {
                        'actionId': 'A1',
                        'target': '/companies/minimal-robotics',
                        'identity': {'title': 'Minimal Robotics Robot ROI & Deployment', 'pageType': 'guide'},
                        'readerAndAnswer': {'question': 'Is Minimal Robotics ready for warehouse deployment?', 'answer': 'Pilot stage', 'placement': 'Section 1'},
                        'sources': [{'url': 'https://minimal.example/specs', 'title': 'Specs'}],
                    },
                ],
            }
            (repo / 'reports/run/approval-manifest.json').write_text(json.dumps(manifest))

            pkt = g.prepare_write_packets(repo, 'reports/run/approval-manifest.json', 'reports/run/prompts')
            self.assertEqual(pkt['status'], 'PASS')
            comp_prompt = (repo / 'reports/run/prompts/minimal-robotics.prompt.md').read_text()
            body_prompt = (repo / 'reports/run/prompts/warehouse-robot-safety.prompt.md').read_text()
            self.assertIn('Mandatory `/companies/*` Buyer & Deployment Scenario Block', comp_prompt)
            self.assertIn('Mandatory 5-Signal Internal Proof Precheck Contract', comp_prompt)
            self.assertIn('Phase 3b / Body-Edit Legacy 5-Signal Backfill Requirement', body_prompt)
            self.assertIn('currently LACKS a registered Publisher\'s Take', body_prompt)

            filler = ' '.join(['factual'] * 950)
            # Round 1: buried proof (>45% offset), statute/year-only P1, forbidden opt-out excuse, missing counterexample, missing calculator link, missing reviewer note
            (repo / 'reports/run/drafts/minimal-robotics.json').write_text(json.dumps({
                'slug': 'minimal-robotics',
                'introText': ['Minimal Robotics filed under 10 U.S.C. 2890 in 2026 for industrial pilot deployments.'],
                'sections': [
                    {'heading': 'Background', 'content': [filler]},
                    {'heading': 'History', 'content': ['This page records dated, sourced facts about one entity and no price exists. ' + filler]},
                    {
                        'heading': 'Late Scenario Note',
                        'content': ['In our internal procurement modeling, we modeled three buyer scenarios briefly.'],
                    },
                ],
            }))
            (repo / 'reports/run/drafts/minimal-robotics.json.meta.json').write_text(json.dumps({'provider': 'anthropic', 'model': 'claude-opus-4-7'}))

            r1 = g.precheck_drafts(
                repo,
                'reports/run/approval-manifest.json',
                'reports/run/drafts',
                prompts_dir='reports/run/prompts',
            )
            self.assertEqual(r1['status'], 'FAIL')
            r1_kinds = {i['kind'] for i in r1['issues'] if i['slug'] == 'minimal-robotics'}
            self.assertIn('forbidden-proof-optout', r1_kinds)
            self.assertIn('proof-buried-below-top-half', r1_kinds)
            self.assertIn('company-profile-scenario-depth', r1_kinds)
            self.assertIn('missing-counterexample', r1_kinds)
            self.assertIn('missing-para1-numeric-hook', r1_kinds)
            self.assertIn('missed-matching-calculator', r1_kinds)
            self.assertIn('missing-reviewer-note', r1_kinds)

            # Reset round-1 marker and supply all 5 signals cleanly -> Round 1 PASSes immediately!
            (repo / 'reports/run/prompts/minimal-robotics.precheck-round1.done').unlink()
            scenario_prose = (
                'In our internal procurement and deployment modeling across three buyer scenarios, we evaluated payload capacity, '
                'dock integration lead times, and spare-parts SLAs using published Minimal Robotics pilot specifications and our '
                '[Robot ROI Calculator](/tools/robot-roi-calculator). '
                'Scenario 1 covers single-shift 2-dock light fulfillment; Scenario 2 covers 2-shift 8-dock regional distribution; '
                'Scenario 3 covers 24/7 high-throughput cold-chain automation. '
                'When to walk away (counterexample): Walk away if your facility requires guaranteed 4-hour on-site field service '
                'or fixed turnkey unit pricing today, where established off-the-shelf AMR vendors remain the safer fit. '
                + ('Verified specification detail from primary pilot datasheet. ' * 20)
            )
            (repo / 'reports/run/drafts/minimal-robotics.json').write_text(json.dumps({
                'slug': 'minimal-robotics',
                'introText': ['Minimal Robotics targets 25 kg payload warehouse picking across 2-shift pilot deployments.'],
                'sections': [
                    {
                        'heading': 'Deployment Readiness Across Three Buyer Scenarios',
                        'content': [scenario_prose],
                        'table': {
                            'headers': ['Buyer Scenario', 'Shift Load', 'Fit Verdict'],
                            'rows': [
                                ['Scenario 1: Light Pilot', '1 shift / 25 kg', 'Viable pilot candidate'],
                                ['Scenario 2: Regional Hub', '2 shifts / 8 docks', 'Conditional on spare-parts SLA'],
                                ['Scenario 3: 24/7 Cold Chain', '3 shifts continuous', 'Skip until turnkey SLA ships'],
                            ],
                        },
                    },
                    {'heading': 'Architecture Overview', 'content': [filler]},
                ],
                'reviewerNote': {
                    'label': "Publisher's Take",
                    'note': 'Early robotics pilots rarely fail on demo pick speed, they stall when spare-parts lead times halt a live dock. Walk away if your warehouse cannot absorb multi-day downtime without an on-site technician SLA.',
                },
            }))
            r1_clean = g.precheck_drafts(
                repo,
                'reports/run/approval-manifest.json',
                'reports/run/drafts',
                prompts_dir='reports/run/prompts',
            )
            self.assertEqual(r1_clean['status'], 'PASS', r1_clean)
            self.assertIn('/companies/minimal-robotics', (repo / 'src/data/reviewer-notes.ts').read_text())

            # Medical site (`medicalfrontier`) NEVER requires or registers editorial voice quotes even if inline reviewerNote appears
            med = Path(tmp) / 'medicalfrontier'
            (med / '.claude/commands').mkdir(parents=True)
            (med / 'src/data').mkdir(parents=True)
            (med / 'src/data/reviewer-notes.ts').write_text('export const REVIEWER_NOTES: Record<string, any> = {};\n')
            (med / 'reports/run/prompts').mkdir(parents=True)
            (med / 'reports/run/drafts').mkdir(parents=True)
            (med / 'reports/run/approval-manifest.json').write_text(json.dumps({
                'schemaVersion': 1,
                'jobId': 'med-alt-1',
                'source': 'alternatives-daily',
                'actions': [{'id': 'A1', 'bucket': 'create new content', 'target': '/alternatives/ro-alternatives', 'solution': 'Ro Alternatives'}],
                'newPageBriefs': [{'actionId': 'A1', 'target': '/alternatives/ro-alternatives', 'identity': {'title': 'Ro Alternatives'}, 'readerAndAnswer': {'question': 'What instead of Ro?', 'answer': 'Compare telehealth tiers', 'placement': 'Section 1'}}],
            }))
            (med / 'reports/run/drafts/ro-alternatives.json').write_text(json.dumps({
                'slug': 'ro-alternatives',
                'introText': ['Telehealth membership fees range from $49/month to $145/month before medication costs.'],
                'sections': [{
                    'heading': 'Three-Scenario Membership Cost Model',
                    'content': [scenario_prose + ' ' + filler],
                    'table': {'headers': ['Scenario', 'Monthly Cost'], 'rows': [['3-month', '$145/mo'], ['12-month', '$99/mo']]},
                }],
                'reviewerNote': {'label': "Publisher's Take", 'note': 'Should never be written to medical store even if present in JSON.'},
            }))
            (med / 'reports/run/drafts/ro-alternatives.json.meta.json').write_text(json.dumps({'provider': 'anthropic', 'model': 'claude-opus-4-7'}))
            med_res = g.precheck_drafts(med, 'reports/run/approval-manifest.json', 'reports/run/drafts', prompts_dir='reports/run/prompts')
            self.assertEqual(med_res['status'], 'PASS', med_res)
            self.assertEqual((med / 'src/data/reviewer-notes.ts').read_text(), 'export const REVIEWER_NOTES: Record<string, any> = {};\n')

    def test_precheck_drafts_enforces_body_refresh_5_signals_on_legacy_pages_with_round2_zero_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / 'humidor-atlas'
            (repo / '.claude/commands').mkdir(parents=True)
            (repo / 'src/data').mkdir(parents=True)
            (repo / 'src/content/brands').mkdir(parents=True)
            (repo / 'lib').mkdir(parents=True)
            (repo / 'src/pages/calculators').mkdir(parents=True)
            (repo / 'reports/run/prompts').mkdir(parents=True)
            (repo / 'reports/run/drafts').mkdir(parents=True)
            (repo / 'src/data/reviewer-notes.ts').write_text('export const REVIEWER_NOTES: Record<string, any> = {};\n')
            (repo / 'src/pages/calculators/cigar-humidor-calculator.astro').write_text(
                '---\nconst title = "Cigar Humidor Size & Wrapper Humidity Calculator";\n---\n<main>Calculator</main>\n'
            )

            # 1) Legacy Markdown brand page (`my-father.md`) updated with a plain section but still missing all 5 signals
            (repo / 'src/content/brands/my-father.md').write_text(
                '---\ntitle: "My Father Cigars Brand Guide"\nslug: "my-father"\n---\n\n'
                'My Father Cigars was founded in Miami in 2008 by Jose Pepin Garcia and operates factories in Esteli.\n\n'
                '## Blend Lineup\n\n'
                + ('The Flor de las Antillas and Le Bijou lines use Nicaraguan binder and filler tobaccos. ' * 40)
            )
            # 2) Legacy TypeScript guide entry (`lib/guide-content.ts`) + exempt biography + exempt calculator route
            (repo / 'lib/guide-content.ts').write_text(
                "export const GUIDES = [\n"
                "  {\n"
                "    slug: 'humidor-wrapper-storage',\n"
                "    h1: 'Humidor Wrapper Storage Guide',\n"
                "    introText: ['Proper cigar storage keeps wrappers supple in 2026 across wooden desktop boxes.'],\n"
                "    sections: [\n"
                "      { id: 'overview', heading: 'Storage Basics', content: ['Spanish cedar linings help buffer ambient swings over time.'] }\n"
                "    ]\n"
                "  }\n"
                "];\n"
            )
            (repo / 'src/content/brands/who-is-jose-pepin-garcia.md').write_text(
                '---\ntitle: "Who Is Jose Pepin Garcia?"\n---\n\nJose Pepin Garcia is a master blender born in Cuba in 1950.\n'
            )

            manifest = {
                'schemaVersion': 1,
                'jobId': 'search-gap-2026-12-05',
                'source': 'search-gap-content-auto',
                'chartPath': 'reports/mindmap-pass/2026-12-05-sg.md',
                'actions': [
                    {'id': 'B1', 'bucket': 'update existing body text', 'target': '/brands/my-father', 'solution': 'Add cigar humidor wrapper aging section'},
                    {'id': 'B2', 'bucket': 'update existing body text', 'target': '/guides/humidor-wrapper-storage', 'solution': 'Refresh humidor wrapper storage section'},
                    {'id': 'B3', 'bucket': 'update existing body text', 'target': '/people/who-is-jose-pepin-garcia', 'solution': 'Update career timeline'},
                    {'id': 'B4', 'bucket': 'update existing body text', 'target': '/calculators/cigar-humidor-calculator', 'solution': 'Clarify Boveda pack note'},
                ],
            }
            (repo / 'reports/run/approval-manifest.json').write_text(json.dumps(manifest))

            r1 = g.precheck_drafts(
                repo,
                'reports/run/approval-manifest.json',
                'reports/run/drafts',
                prompts_dir='reports/run/prompts',
            )
            self.assertEqual(r1['status'], 'FAIL')
            mf_kinds = {i['kind'] for i in r1['issues'] if i['slug'] == 'my-father'}
            self.assertEqual(mf_kinds, {
                'body-refresh-missing-substantive-proof',
                'body-refresh-missing-counterexample',
                'body-refresh-missing-para1-numeric-hook',
                'body-refresh-missed-matching-calculator',
                'body-refresh-missing-reviewer-note',
            })
            ts_kinds = {i['kind'] for i in r1['issues'] if i['slug'] == 'humidor-wrapper-storage'}
            self.assertIn('body-refresh-missing-substantive-proof', ts_kinds)
            self.assertIn('body-refresh-missing-para1-numeric-hook', ts_kinds)
            # Biography and calculator routes are exempt from body-refresh 5-signal failure
            self.assertFalse(any(i['slug'] in ('who-is-jose-pepin-garcia', 'cigar-humidor-calculator') for i in r1['issues']))

            # Round 2 honors Zero-Block once .precheck-round1.done exists
            r2 = g.precheck_drafts(
                repo,
                'reports/run/approval-manifest.json',
                'reports/run/drafts',
                prompts_dir='reports/run/prompts',
            )
            self.assertEqual(r2['status'], 'PASS')
            self.assertTrue(any(a.get('round2ZeroBlockPass') and a.get('slug') == 'my-father' for a in r2['informationGainAdvisory']))

            # Reset marker on my-father, additively backfill all 5 signals + register Publisher's Take -> Round 1 PASS!
            (repo / 'reports/run/prompts/my-father.precheck-round1.done').unlink()
            (repo / 'src/content/brands/my-father.md').write_text(
                '---\ntitle: "My Father Cigars Brand Guide"\nslug: "my-father"\n---\n\n'
                'My Father Cigars blends full-bodied Nicaraguan vitolas aged at 65% RH across 6 core factory lines.\n\n'
                '## Humidor Aging & Wrapper Selection Across Three Storage Scenarios\n\n'
                'In our internal specification modeling across three scenarios, we compared wrapper oil retention, '
                'resting windows, and ring-gauge airflow using published factory blend specs and our '
                '[Cigar Humidor Calculator](/calculators/cigar-humidor-calculator). '
                'Scenario 1 covers 25-count desktop cedar travel storage at 65% RH for Corojo wrappers; '
                'Scenario 2 covers 100-count cabinet resting over 90 days for Oscuro Le Bijou vitolas; '
                'Scenario 3 covers multi-box long-term aging above 180 days at 63% RH. '
                'When to walk away (counterexample): Walk away if you prefer mild Connecticut-shade morning cigars or store sticks above 72% RH '
                'without two-way humidity packs, where dense Oscuro ligero blends tunnel and lose draw balance. '
                + ('Verified factory vitola specification and ring-gauge detail from primary catalog. ' * 24) + '\n\n'
                '| Scenario | Target RH & Rest | Best My Father Line |\n'
                '| --- | --- | --- |\n'
                '| Scenario 1: Desktop Ready | 65% RH / 14 days | Flor de las Antillas Toro |\n'
                '| Scenario 2: Cabinet Rest | 65% RH / 90 days | Le Bijou 1922 Torpedo |\n'
                '| Scenario 3: Long Aging | 63% RH / 180+ days | The Judge Grand Robusto |\n'
            )
            (repo / 'src/data/reviewer-notes.ts').write_text(
                'export const REVIEWER_NOTES: Record<string, any> = {\n'
                '  "/brands/my-father/": {\n'
                '    label: "Publisher\'s Take",\n'
                '    reviewedDate: "December 5, 2026",\n'
                '    note: "Heavy Oscuro wrappers punish over-humidified desktop boxes with plugged draws after month one. Skip Le Bijou boxes unless you hold steady 65% RH and rest sticks two weeks before lighting."\n'
                '  }\n'
                '};\n'
            )
            r1_backfilled = g.precheck_drafts(
                repo,
                'reports/run/approval-manifest.json',
                'reports/run/drafts',
                prompts_dir='reports/run/prompts',
                routes=['/brands/my-father'],
            )
            self.assertEqual(r1_backfilled['status'], 'PASS', r1_backfilled)

    def test_validate_analysis_rejects_non_exempt_reported_optouts_and_allows_exempt_routes(self):
        # Switch self.plan off 'Synthetic test fixture' to a real routine source so Round-1 enforcement runs
        self.plan['source'] = 'search-gap-content-auto'
        self.row['target'] = '/vehicles/most-powerful-rockets-compared'
        self.brief['target'] = self.row['target']
        self.brief['inboundLinks']['placements'][0]['target'] = self.row['target']
        self.brief['outboundLinks']['placements'][0]['source'] = self.row['target']
        self.packet['route'] = self.row['target']
        self.bind_plan()

        # 1) Non-exempt route with basis='reported' and NASA/no-price opt-out excuse fails Round 1
        bad_pkt = copy.deepcopy(self.packet)
        bad_pkt.pop('execution', None)
        bad_pkt.pop('counterexample', None)
        bad_pkt.update(
            basis='reported',
            whyNoQuantitativeAnalysis='NASA documentation answers directly and no price exists for government launch vehicles.',
            reasoning='Summarized published thrust figures from agency fact sheets.',
        )
        pkt_path = self.root / 'evidence/most-powerful-rockets-compared/evidence.json'
        pkt_path.parent.mkdir(parents=True, exist_ok=True)
        pkt_path.write_text(json.dumps(bad_pkt))

        with self.assertRaisesRegex(ValueError, 'cannot opt out of 5-Signal internal proof'):
            g.validate_analysis(self.root, bad_pkt, packet_path=pkt_path)
        marker = pkt_path.parent / '.analysis-round1-most-powerful-rockets-compared.done'
        self.assertTrue(marker.is_file())

        # Round 2 honors zero-block once marker exists
        g.validate_analysis(self.root, bad_pkt, packet_path=pkt_path)

        # 2) Remove marker and supply concrete 3-scenario payload/orbit trade-off comparison + counterexample -> Round 1 PASS!
        marker.unlink()
        good_rep = copy.deepcopy(bad_pkt)
        good_rep.update(
            whyNoQuantitativeAnalysis='Commercial per-launch contract prices vary by government mission; evaluated published LEO/TLI mass-to-orbit specs across three mission scenarios.',
            finding='Across three payload scenarios (Scenario 1: 25t LEO constellation deployment, Scenario 2: 45t lunar TLI cargo, Scenario 3: 100t+ super-heavy orbital refuel architecture), Starship leads raw LEO mass while Falcon Heavy holds flight-proven high-energy C3 Insertion.',
            reasoning='Compared verified FAA/NASA payload planner mass thresholds across three orbital scenarios without inventing unpublished contract prices.',
            counterexample='Walk away if your mission requires flight-certified Category 3 high-energy C3 insertion before orbital refueling is demonstrated; select Falcon Heavy or Vulcan Centaur instead.',
        )
        g.validate_analysis(self.root, good_rep, packet_path=pkt_path)

        # 3) Public-figure biography route (`/people/*`) passes Round 1 with simple `basis: "reported"` without forcing 3 scenarios
        self.row['target'] = '/people/gwynne-shotwell'
        self.brief['target'] = self.row['target']
        self.brief['inboundLinks']['placements'][0]['target'] = self.row['target']
        self.brief['outboundLinks']['placements'][0]['source'] = self.row['target']
        self.bind_plan()
        bio_pkt = copy.deepcopy(bad_pkt)
        bio_pkt['route'] = '/people/gwynne-shotwell'
        bio_pkt['approvedPlan'] = {'manifest': self.ref('plan.json'), 'review': self.ref('review.json'), 'actionId': 'A1'}
        bio_pkt['whyNoQuantitativeAnalysis'] = 'Biographical career profile relies strictly on verified institutional appointments.'
        g.validate_analysis(self.root, bio_pkt)

        # 4) Regulated medical site (`medicalfrontier.org` in content-review-policy.json) also passes Round 1 with `basis: "reported"`
        (self.root / '.claude').mkdir(parents=True, exist_ok=True)
        (self.root / '.claude/content-review-policy.json').write_text(json.dumps({'canonicalHosts': ['medicalfrontier.org']}))
        shutil.copyfile(Path(__file__).with_name('mindmap-tracks.py'), self.root / '.claude/tools/mindmap-tracks.py')
        self.row['target'] = '/guides/phase-2-ketamine-protocol-overview'
        self.brief['target'] = self.row['target']
        self.brief['inboundLinks']['placements'][0]['target'] = self.row['target']
        self.brief['outboundLinks']['placements'][0]['source'] = self.row['target']
        self.bind_plan()
        med_pkt = copy.deepcopy(bad_pkt)
        med_pkt['route'] = '/guides/phase-2-ketamine-protocol-overview'
        med_pkt['approvedPlan'] = {'manifest': self.ref('plan.json'), 'review': self.ref('review.json'), 'actionId': 'A1'}
        med_pkt['whyNoQuantitativeAnalysis'] = 'Regulated clinical trial summary excludes synthetic commercial scenario modeling.'
        g.validate_analysis(self.root, med_pkt)

    def test_rebind_mechanical_is_non_mutating_noop_when_pass_review_already_bound(self):
        self.bind_plan()
        rev_doc = json.loads((self.root / 'review.json').read_text())
        rev_doc['verdict'] = 'PASS'
        rev_doc['findings'] = [
            {'id': 'F1', 'severity': 'minor', 'status': 'open', 'issue': 'Advisory phrasing note for writer'},
        ]
        (self.root / 'review.json').write_text(json.dumps(rev_doc, indent=2) + '\n')

        orig_plan_bytes = (self.root / 'plan.json').read_bytes()
        orig_rev_bytes = (self.root / 'review.json').read_bytes()
        orig_sha = rev_doc['manifestSha256']

        res = g.rebind_mechanical(
            self.root,
            'plan.json',
            'review.json',
            out=self.plan['chartPath'],
            carry_round1_guardrails=True,
        )
        self.assertEqual(res['status'], 'PASS')
        self.assertTrue(res.get('noopAlreadyBound'))
        self.assertEqual(res['manifestSha256'], orig_sha)
        # Manifest and review bytes MUST remain 100% untouched so any stored validate-chart binding never conflicts!
        self.assertEqual((self.root / 'plan.json').read_bytes(), orig_plan_bytes)
        self.assertEqual((self.root / 'review.json').read_bytes(), orig_rev_bytes)
        self.assertTrue((self.root / 'review.guardrails.json').is_file())

    def test_company_summary_hook_and_check_internal_proof(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / 'drones_and_defense'
            (repo / '.claude/tools').mkdir(parents=True)
            (repo / 'src/data').mkdir(parents=True)
            (repo / 'reports/run/prompts').mkdir(parents=True)
            (repo / 'reports/run/drafts').mkdir(parents=True)
            shutil.copy2(
                Path(__file__).with_name('internal-proof-monitor.py'),
                repo / '.claude/tools/internal-proof-monitor.py',
            )
            (repo / 'src/data/reviewer-notes.ts').write_text(
                'export const REVIEWER_NOTES: Record<string, any> = {\n'
                '  "/companies/aerovironment-avav/": {\n'
                '    label: "Publisher\'s Take",\n'
                '    note: "Single-quarter backlog conversion depends on production timing rather than headline IDIQ ceilings. Walk away from any per-quarter extrapolations if Switchblade deliveries shift into the second half."\n'
                '  }\n'
                '};\n'
            )
            lead_body = (
                '<p>In our internal calculation across three guidance scenarios (Scenario 1 Low $2,175 million, '
                'Scenario 2 Midpoint $2,225 million, Scenario 3 High $2,275 million), 53% of $1,969.6 million funded '
                'backlog covers 87.4% of midpoint second-half revenue. '
                + ('Verified SEC Form 10-Q backlog conversion math and segment disclosures. ' * 24)
                + '</p><table><thead><tr><th>Scenario</th><th>FY27</th></tr></thead>'
                '<tbody><tr><td>Low</td><td>$2,175 million</td></tr><tr><td>Midpoint</td><td>$2,225 million</td></tr><tr><td>High</td><td>$2,275 million</td></tr></tbody></table>'
                '<p>Walk away if second-half deliveries are back-weighted into Q4.</p>'
            )
            # 1. company.summary lacking numeric hook MUST fail Round 1 even when leadSections[0] has numbers
            (repo / 'src/data/companies.ts').write_text(
                'export const COMPANIES = [\n'
                '  {\n'
                '    slug: "aerovironment-avav",\n'
                '    metaTitle: "AeroVironment (AVAV)",\n'
                '    summary: "AeroVironment is a pure-play tactical unmanned aircraft and loitering munition prime.",\n'
                f'    leadSections: [{{ heading: "Guidance", body: {json.dumps(lead_body)} }}],\n'
                '  }\n'
                '];\n'
            )
            manifest = {
                'schemaVersion': 1,
                'jobId': 'xtrends-avav-test',
                'source': 'x-trends-mindmap-auto',
                'chartPath': 'reports/mindmap-pass/avav.md',
                'actions': [{'id': 'B1', 'bucket': 'update existing body text', 'target': '/companies/aerovironment-avav', 'solution': 'Update AVAV Q2'}],
            }
            (repo / 'reports/run/approval-manifest.json').write_text(json.dumps(manifest))

            r1_bad = g.precheck_drafts(repo, 'reports/run/approval-manifest.json', 'reports/run/drafts', prompts_dir='reports/run/prompts')
            self.assertEqual(r1_bad['status'], 'FAIL')
            bad_kinds = {i['kind'] for i in r1_bad['issues']}
            self.assertIn('body-refresh-missing-para1-numeric-hook', bad_kinds)
            self.assertNotIn('body-refresh-missing-counterexample', bad_kinds)

            chk_bad = g.check_internal_proof(repo, routes=['/companies/aerovironment-avav'], strict=True)
            self.assertEqual(chk_bad['status'], 'FAIL')
            self.assertIn('missing Paragraph 1 numeric hook', chk_bad['results'][0]['qualityFlags'])

            # 2. Add concrete numeric hook to company.summary -> both precheck_drafts and check_internal_proof PASS (>=90)!
            (repo / 'reports/run/prompts/aerovironment-avav.precheck-round1.done').unlink()
            (repo / 'src/data/companies.ts').write_text(
                'export const COMPANIES = [\n'
                '  {\n'
                '    slug: "aerovironment-avav",\n'
                '    metaTitle: "AeroVironment (AVAV)",\n'
                '    summary: "AeroVironment reported $549.5 million in Q2 revenue (+16% YoY) and $1,969.6 million in funded backlog.",\n'
                f'    leadSections: [{{ heading: "Guidance", body: {json.dumps(lead_body)} }}],\n'
                '  }\n'
                '];\n'
            )
            r1_good = g.precheck_drafts(repo, 'reports/run/approval-manifest.json', 'reports/run/drafts', prompts_dir='reports/run/prompts')
            self.assertEqual(r1_good['status'], 'PASS', r1_good)
            chk_good = g.check_internal_proof(repo, routes=['/companies/aerovironment-avav'], strict=True)
            self.assertEqual(chk_good['status'], 'PASS', chk_good)
            self.assertGreaterEqual(chk_good['results'][0]['qualityScorePct'], 90)

    def test_locate_existing_route_target_prefers_full_alternatives_over_registry_stub(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            (repo / 'data').mkdir(parents=True, exist_ok=True)
            (repo / 'src/data').mkdir(parents=True, exist_ok=True)
            (repo / 'data/alternatives-pages.json').write_text(json.dumps({
                'pages': [{'route': '/alternatives/mercury/', 'vendorHost': 'mercury.com', 'officialHosts': ['mercury.com']}]
            }))
            (repo / 'data/alternatives-map.json').write_text(json.dumps({
                'pages': [{'route': '/alternatives/mercury/', 'vendorHost': 'mercury.com'}]
            }))
            (repo / 'src/data/alternatives.json').write_text(json.dumps({
                'pages': [{
                    'route': '/alternatives/mercury/',
                    'slug': 'mercury',
                    'intro': ['Mercury alternatives overview.'],
                    'sections': [{'heading': 'Top options', 'body': 'Detailed comparison prose.'}],
                    'verdict': 'Choose based on wires and treasury yield.',
                }]
            }))
            rel, item, _ = g._locate_existing_route_target(repo, '/alternatives/mercury/')
            self.assertEqual(rel, 'src/data/alternatives.json')
            self.assertIn('sections', item)

    def test_prewrite_check_autoclose_settled_prior_search_gap_cycle_without_ephemeral_admissions(self):
        import hashlib
        import shutil
        import importlib.util
        repo_root = Path(__file__).resolve().parents[2]
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp).resolve()
            subprocess.run(['git', 'init', '-q'], cwd=repo, check=True)
            subprocess.run(['git', 'config', 'user.email', 'test@example.com'], cwd=repo, check=True)
            subprocess.run(['git', 'config', 'user.name', 'Test'], cwd=repo, check=True)
            shutil.copytree(repo_root / '.claude', repo / '.claude')
            jdir = repo / 'reports/content-review-journals'
            jdir.mkdir(parents=True, exist_ok=True)
            keys = (
                '393ba078e525c24f38bbce2ac8f4426644f26302f2577c85deed375740d9cf9c',
                '5d0d2d35f0784b30923b2ad8767d966e0938ae3d43e16a0c70b3d81f24359908',
            )
            blobs = (
                '5b88a7c123edd3baee3e5cd7a0af8869cc54aee8d943be0e57a13f4248c1147f/review.json',
                'af82bb01bd2cd72b04fb75cbfd7328b39e58807a0bcc85ed5262fa60b7f7995d/review-r2.json',
            )
            sp = importlib.util.spec_from_file_location('_t_pol2', repo / '.claude/tools/content-review-policy.py')
            pol = importlib.util.module_from_spec(sp); sp.loader.exec_module(pol)
            import re as _re
            ref_blobs = list(blobs)
            if all((repo_root / f'reports/content-review-journals/{k}.jsonl').is_file() for k in keys):
                for k in keys:
                    jtxt = (repo_root / f'reports/content-review-journals/{k}.jsonl').read_text(errors='ignore')
                    for bm in _re.findall(r'reports/content-review-journals/blobs/([^"\s]+)', jtxt):
                        if bm not in ref_blobs:
                            ref_blobs.append(bm)
            if all((repo_root / f'reports/content-review-journals/{k}.jsonl').is_file() for k in keys) and all((repo_root / f'reports/content-review-journals/blobs/{b}').is_file() for b in ref_blobs):
                for k in keys:
                    (jdir / f'{k}.jsonl').write_bytes((repo_root / f'reports/content-review-journals/{k}.jsonl').read_bytes())
                for b in ref_blobs:
                    dst_b = jdir / 'blobs' / b
                    dst_b.parent.mkdir(parents=True, exist_ok=True)
                    dst_b.write_bytes((repo_root / f'reports/content-review-journals/blobs/{b}').read_bytes())
            else:
                (repo / '.claude/content-review-policy.json').write_text(json.dumps({
                    'version': 'risk-review-budget-2026-11-08.1',
                    'siteId': 'jht243/layer3labs',
                    'defaultProfile': 'standard',
                    'minimumProfile': 'standard',
                    'roundLimits': {'light': 1, 'standard': 2, 'high': 3},
                }))
                for idx, (rt, final_verdict) in enumerate([
                    ('/advertise', 'PASS'),
                    ('/comparisons/deepseek-v4-flash-vs-pro', 'FAIL'),
                ], 1):
                    r1_obj = {'verdict': 'FAIL'}
                    r2_obj = {'verdict': final_verdict}
                    r_bytes = json.dumps(r1_obj).encode()
                    r2_bytes = json.dumps(r2_obj).encode()
                    r1_sha = hashlib.sha256(r_bytes).hexdigest()
                    r2_sha = hashlib.sha256(r2_bytes).hexdigest()
                    b1 = jdir / 'blobs' / r1_sha / 'review.json'
                    b2 = jdir / 'blobs' / r2_sha / 'review-r2.json'
                    b1.parent.mkdir(parents=True, exist_ok=True)
                    b2.parent.mkdir(parents=True, exist_ok=True)
                    b1.write_bytes(r_bytes)
                    b2.write_bytes(r2_bytes)
                    with pol.Journal(repo, 'https://www.layer3labs.io', rt) as j:
                        j.append('begin', {'cycleId': f'cyc-{idx}', 'jobId': 'search-gap-4cf5f1a7', 'profile': 'high'})
                        adm1 = {'path': f'reports/search-gap/run/audit/admissions/admission-{idx}.json', 'sha256': 'a' * 64}
                        adm2 = {'path': f'reports/search-gap/run/audit/admissions-r2/admission-{idx}.json', 'sha256': 'b' * 64}
                        j.append('reserve', {'number': 1, 'admission': adm1, 'fingerprint': f'fp1-{idx}', 'reviewer': 'audit-worker-sg1'})
                        j.append('record', {'number': 1, 'admission': adm1, 'maximumRounds': 2, 'profile': 'standard', 'report': {'path': str(b1.relative_to(repo)), 'sha256': r1_sha}, 'reportObjectSha256': pol.digest(r1_obj), 'verdict': 'FAIL'})
                        j.append('reserve', {'number': 2, 'admission': adm2, 'fingerprint': f'fp2-{idx}', 'reviewer': 'audit-worker-sg1'})
                        j.append('record', {'number': 2, 'admission': adm2, 'maximumRounds': 2, 'profile': 'standard', 'report': {'path': str(b2.relative_to(repo)), 'sha256': r2_sha}, 'reportObjectSha256': pol.digest(r2_obj), 'verdict': final_verdict})
            subprocess.run(['git', 'add', '.'], cwd=repo, check=True)
            subprocess.run(['git', 'commit', '-q', '-m', 'init'], cwd=repo, check=True)

            m_file = repo / 'reports/run/approval-manifest.json'
            m_file.parent.mkdir(parents=True, exist_ok=True)
            plan = {'canonicalBase': 'https://www.layer3labs.io', 'jobId': 'search-gap-newjob999'}
            g._prewrite_check_review_slots_and_archive(repo, m_file, plan, ['/advertise', '/comparisons/deepseek-v4-flash-vs-pro'])

            for rt in ('/advertise', '/comparisons/deepseek-v4-flash-vs-pro'):
                with pol.Journal(repo, 'https://www.layer3labs.io', rt) as j:
                    self.assertEqual(j.cycle['status'], 'published')

    def test_plan_batches_keeps_four_crosslinked_new_pages_together_and_separates_enrichments(self):
        cross_path = self.root / 'crosslinked-launch-manifest.json'
        cross_path.write_text(json.dumps({
            'jobId': 'job-skydive-launch',
            'actions': [
                {'id': 'N1', 'bucket': 'create new content', 'target': '/guides/skydive-explained'},
                {'id': 'N2', 'bucket': 'create new content', 'target': '/guides/skydive-pricing'},
                {'id': 'N3', 'bucket': 'create new content', 'target': '/comparisons/skydive-vs-operator'},
                {'id': 'N4', 'bucket': 'create new content', 'target': '/guides/skydive-benchmarks'},
                {'id': 'E1', 'bucket': 'update existing body text', 'target': '/guides/openai-agents'},
                {'id': 'E2', 'bucket': 'update existing body text', 'target': '/guides/chatgpt-pro'},
            ],
            'newPageBriefs': [
                {
                    'target': '/guides/skydive-explained',
                    'outboundLinks': {'placements': [
                        {'target': '/guides/skydive-pricing'},
                        {'target': '/comparisons/skydive-vs-operator'},
                        {'target': '/guides/skydive-benchmarks'},
                    ]},
                    'inboundLinks': {'placements': [{'source': '/guides/hub-agents'}]},
                },
            ],
        }))
        planned = g.plan_batches(self.root, manifest_path='crosslinked-launch-manifest.json', max_new_pages=3)
        self.assertTrue(planned['subBatchingRecommended'])
        self.assertTrue(planned['disjointPartition'])
        self.assertEqual(len(planned['batches']), 2)
        self.assertEqual(
            planned['batches'][0]['newPageRoutes'],
            ['/guides/skydive-explained', '/guides/skydive-pricing', '/comparisons/skydive-vs-operator', '/guides/skydive-benchmarks'],
        )
        self.assertEqual(planned['batches'][0]['existingRoutes'], [])
        self.assertNotIn('deferredCrossBatchNewTargets', planned['batches'][0])
        self.assertEqual(planned['batches'][1]['newPageRoutes'], [])
        self.assertEqual(planned['batches'][1]['existingRoutes'], ['/guides/openai-agents', '/guides/chatgpt-pro', '/guides/hub-agents'])

    def test_link_only_five_signal_precheck_fails_fast_until_promoted_or_compliant(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / 'owned_site'
            (repo / '.claude/tools').mkdir(parents=True)
            (repo / 'src/content/guides').mkdir(parents=True)
            shutil.copy2(
                Path(__file__).with_name('internal-proof-monitor.py'),
                repo / '.claude/tools/internal-proof-monitor.py',
            )
            (repo / 'src/content/guides/legacy-thin.md').write_text(
                '---\ntitle: "Legacy Guide"\ndescription: "Short stub"\n---\n\n'
                'This is an old unmodeled article with no Paragraph 1 number, no 3-scenario table, and no counterexample.\n'
            )
            plan_bad = {
                'jobId': 'job-link-5sig',
                'source': 'news-radar-mindmap-auto',
                'actions': [
                    {'id': 'A1', 'bucket': 'create new content', 'target': '/guides/new-agent'},
                    {'id': 'L1', 'bucket': 'add internal links', 'target': '/guides/legacy-thin'},
                ],
                'newPageBriefs': [
                    {'target': '/guides/new-agent', 'inboundLinks': {'placements': [{'source': '/guides/legacy-thin'}]}},
                ],
            }
            with self.assertRaisesRegex(ValueError, 'Link-only existing route.*lack mandatory 5-Signal compliance'):
                g._verify_link_only_targets_five_signal_compliant(repo, plan_bad)

            # Promoting /guides/legacy-thin to `update existing body text` authorizes WRITE to backfill all 5 signals
            plan_promoted = copy.deepcopy(plan_bad)
            plan_promoted['actions'][1]['bucket'] = 'update existing body text'
            g._verify_link_only_targets_five_signal_compliant(repo, plan_promoted)

    def test_prewrite_check_autoclose_single_branch_durable_and_stale_non_search_gap(self):
        import hashlib
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp).resolve()
            remote = tmp_path / 'remote.git'
            seed = tmp_path / 'seed'
            checkout = tmp_path / 'cloud'
            subprocess.run(['git', 'init', '--bare', '-q', str(remote)], check=True)
            subprocess.run(['git', 'clone', '-q', str(remote), str(seed)], check=True)
            subprocess.run(['git', 'config', 'user.email', 't@example.com'], cwd=seed, check=True)
            subprocess.run(['git', 'config', 'user.name', 'T'], cwd=seed, check=True)
            subprocess.run(['git', 'checkout', '-b', 'main'], cwd=seed, check=True)
            tools = seed / '.claude/tools'
            tools.mkdir(parents=True, exist_ok=True)
            (seed / '.claude/content-review-policy.json').write_bytes(
                (Path(__file__).resolve().parents[1] / 'content-review-policy.json').read_bytes()
            )
            for fn in ('content-review-policy.py', 'content-review-durable.py', 'workflow-control-store.py'):
                src_f = Path(__file__).with_name(fn)
                if src_f.is_file():
                    (tools / fn).write_bytes(src_f.read_bytes())

            import importlib.util
            sp = importlib.util.spec_from_file_location('_t_pol_sb', tools / 'content-review-policy.py')
            pol = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(pol)
            sd = importlib.util.spec_from_file_location('_t_dur_sb', tools / 'content-review-durable.py')
            dur = importlib.util.module_from_spec(sd)
            sd.loader.exec_module(dur)
            sw = importlib.util.spec_from_file_location('_t_wcs_sb', tools / 'workflow-control-store.py')
            wcs = importlib.util.module_from_spec(sw)
            sw.loader.exec_module(wcs)

            base = 'https://www.layer3labs.io'
            jdir = seed / 'reports/content-review-journals'
            r_fail = {'verdict': 'FAIL'}
            r_bytes = json.dumps(r_fail).encode()
            r_sha = hashlib.sha256(r_bytes).hexdigest()
            b1 = jdir / 'blobs' / r_sha / 'review.json'
            b1.parent.mkdir(parents=True, exist_ok=True)
            b1.write_bytes(r_bytes)
            r_ref = {'path': str(b1.relative_to(seed)), 'sha256': r_sha}

            # Stale non-search-gap 1/2 FAIL committed in HEAD
            with pol.Journal(seed, base, '/cities/san-jose-costa-rica') as j_head:
                j_head.append('begin', {'cycleId': 'cyc-head-old', 'jobId': 'autocomplete-2026-11-18-safetotravel', 'profile': 'high'})
                adm_h = {'path': 'a', 'sha256': 'a' * 64}
                j_head.append('reserve', {'number': 1, 'reviewer': 'r', 'fingerprint': 'fp-h', 'admission': adm_h})
                j_head.append('record', {'number': 1, 'admission': adm_h, 'maximumRounds': 2, 'profile': 'high', 'report': r_ref, 'reportObjectSha256': pol.digest(r_fail), 'verdict': 'FAIL'})
            # Unfinished search-gap 1/2 FAIL committed in HEAD must STILL block
            with pol.Journal(seed, base, '/guides/still-locked') as j_blk:
                j_blk.append('begin', {'cycleId': 'cyc-sg-open', 'jobId': 'search-gap-open-old', 'profile': 'high'})
                adm_b = {'path': 'a', 'sha256': 'b' * 64}
                j_blk.append('reserve', {'number': 1, 'reviewer': 'r', 'fingerprint': 'fp-b', 'admission': adm_b})
                j_blk.append('record', {'number': 1, 'admission': adm_b, 'maximumRounds': 2, 'profile': 'high', 'report': r_ref, 'reportObjectSha256': pol.digest(r_fail), 'verdict': 'FAIL'})

            subprocess.run(['git', 'add', '.'], cwd=seed, check=True)
            subprocess.run(['git', 'commit', '-q', '-m', 'main-base'], cwd=seed, check=True)
            subprocess.run(['git', 'push', '-q', '-u', 'origin', 'main'], cwd=seed, check=True)

            # Create durable-only exhausted journal in origin/automation/content-review-journals (not in main HEAD!)
            with pol.Journal(seed, base, '/guides/chatgpt-plus-free-trial') as j_dur:
                j_dur.append('begin', {'cycleId': 'cyc-dur-exh', 'jobId': 'namedrop-sitewide-positioning-20261121', 'profile': 'standard'})
                adm_d1 = {'path': 'a', 'sha256': 'c' * 64}
                adm_d2 = {'path': 'a', 'sha256': 'd' * 64}
                j_dur.append('reserve', {'number': 1, 'reviewer': 'r', 'fingerprint': 'fp-d1', 'admission': adm_d1})
                j_dur.append('record', {'number': 1, 'admission': adm_d1, 'maximumRounds': 2, 'profile': 'standard', 'report': r_ref, 'reportObjectSha256': pol.digest(r_fail), 'verdict': 'FAIL'})
                j_dur.append('reserve', {'number': 2, 'reviewer': 'r', 'fingerprint': 'fp-d2', 'admission': adm_d2})
                j_dur.append('record', {'number': 2, 'admission': adm_d2, 'maximumRounds': 2, 'profile': 'standard', 'report': r_ref, 'reportObjectSha256': pol.digest(r_fail), 'verdict': 'FAIL'})
            rel_dur = str(j_dur.path.relative_to(seed))
            raw_dur = j_dur.path.read_bytes()
            sha_dur = wcs.sha(raw_dur)
            store = wcs.Store(seed, ref=dur.REF)
            store.mutate(
                lambda st: st.update({
                    'version': 1,
                    'job': {'artifacts': {}},
                    'reviewJournals': {j_dur.key: {'identity': j_dur.identity, 'head': sha_dur, 'artifacts': {rel_dur: sha_dur}}},
                }),
                artifacts=[rel_dur],
            )

            # Simulate --single-branch cloud checkout (no refs/heads or refs/remotes/origin/automation/content-review-journals!)
            subprocess.run(['git', 'clone', '-q', '--single-branch', '--branch', 'main', str(remote), str(checkout)], check=True)
            m_file = checkout / 'reports/run/approval-manifest.json'
            m_file.parent.mkdir(parents=True, exist_ok=True)
            plan = {'canonicalBase': base, 'jobId': 'search-gap-newrun'}
            g._prewrite_check_review_slots_and_archive(checkout, m_file, plan, ['/guides/chatgpt-plus-free-trial', '/cities/san-jose-costa-rica'])

            sp_c = importlib.util.spec_from_file_location('_t_pol_chk', checkout / '.claude/tools/content-review-policy.py')
            pol_c = importlib.util.module_from_spec(sp_c)
            sp_c.loader.exec_module(pol_c)
            for rt in ('/guides/chatgpt-plus-free-trial', '/cities/san-jose-costa-rica'):
                with pol_c.Journal(checkout, base, rt) as j_chk:
                    self.assertEqual(j_chk.cycle['status'], 'published')

            with self.assertRaises(ValueError):
                g._prewrite_check_review_slots_and_archive(checkout, m_file, plan, ['/guides/still-locked'])

            # Regression guard: unclosed prior cycle without a matching job_id raises cleanly via _safe_cycle_jobs.
            with pol.Journal(checkout, base, '/guides/unclosed-prior-slot') as j_missing:
                j_missing.append('begin', {'cycleId': 'c_miss', 'jobId': 'old-open-job', 'profile': 'standard'})
            with self.assertRaisesRegex(ValueError, 'canonical review slot locked'):
                g._prewrite_check_review_slots_and_archive(checkout, m_file, plan, ['/guides/unclosed-prior-slot'])


if __name__ == '__main__':
    unittest.main()
