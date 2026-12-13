#!/usr/bin/env python3
"""Unit tests for routine-fast-exit.py deterministic boundaries."""
import datetime as dt
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest


def load_fast_exit():
    path = Path(__file__).with_name('routine-fast-exit.py')
    spec = importlib.util.spec_from_file_location('fast_exit_mod', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class RoutineFastExitTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='layer3-fast-exit-')
        self.root = Path(self.tmp.name).resolve()
        tools_dir = self.root / '.claude/tools'
        tools_dir.mkdir(parents=True, exist_ok=True)
        shutil.copy2(Path(__file__).with_name('quarantine.py'), tools_dir / 'quarantine.py')
        shutil.copy2(Path(__file__).with_name('routine-fast-exit.py'), tools_dir / 'routine-fast-exit.py')
        self.mod = load_fast_exit()

    def tearDown(self):
        self.tmp.cleanup()

    def test_json_candidates_fast_exits_only_when_zero_and_preserves_mindmap_when_nonempty(self):
        pull = self.root / 'reports/news-radar/pull.json'
        pull.parent.mkdir(parents=True, exist_ok=True)
        pull.write_text(json.dumps({'candidates': []}))
        res0 = self.mod.check_json_candidates(self.root, skill='news-radar-mindmap-auto', site='https://example.com', input_path=pull)
        self.assertTrue(res0['fastExit'])

        pull.write_text(json.dumps({'candidates': [{'id': 'c1', 'title': 'New release'}]}))
        res1 = self.mod.check_json_candidates(self.root, skill='news-radar-mindmap-auto', site='https://example.com', input_path=pull)
        self.assertFalse(res1['fastExit'])
        self.assertEqual(res1['reason'], 'candidates_present_requires_mindmap_dedup')

        # Open durable intake blocks fast exit even if today's pull is empty
        pull.write_text(json.dumps({'candidates': []}))
        intake_dir = self.root / 'reports/news-radar/intakes'
        intake_dir.mkdir(parents=True, exist_ok=True)
        (intake_dir / ('a' * 64 + '.json')).write_text('{}')
        res_open = self.mod.check_json_candidates(
            self.root, skill='news-radar-mindmap-auto', site='https://example.com',
            input_path=pull, open_intake_dir=intake_dir,
        )
        self.assertFalse(res_open['fastExit'])

    def test_paid_publisher_fast_exits_on_quiet_hour_and_runs_when_order_queued(self):
        pp = self.root / 'scripts/paid_placements'
        pp.mkdir(parents=True, exist_ok=True)
        (self.root / '.git').mkdir(exist_ok=True)
        (pp / 'ledger.json').write_text(json.dumps({'queued': [{'id': 'pub1', 'liveAt': '2026-11-10T00:00:00Z', 'unpaidPublishFirst': True}]}))
        (pp / 'fix-queue.json').write_text(json.dumps({'rows': []}))
        (pp / 'upsell-queue.json').write_text(json.dumps({'rows': []}))
        quiet = self.mod.check_paid_publisher(self.root)
        self.assertTrue(quiet['fastExit'])

        (pp / 'ledger.json').write_text(json.dumps({'queued': [{'id': 'ord2', 'status': 'queued'}]}))
        active = self.mod.check_paid_publisher(self.root)
        self.assertFalse(active['fastExit'])
        self.assertEqual(active['orders'], ['ord2'])

        # Historical sent upsell hosted job record does not block fast-exit;
        # attached-repo & allowExisting Q2b upsells run on Claude Cloud primary first (Rule 1),
        # while only unattached external new-build upsells delegate to GitHub Actions backup.
        import os
        (pp / 'ledger.json').write_text(json.dumps({'queued': []}))
        (pp / 'upsell-queue.json').write_text(json.dumps({'rows': [
            {'id': 'sent_1', 'status': 'sent'},
            {'id': 'q_attached', 'status': 'queued', 'destinationSite': 'layer3labs.io'},
            {'id': 'q_held', 'status': 'queued', 'destinationSite': 'layer3labs.io', 'ownerHold': True},
        ]}))
        hosted_done = self.root / 'reports/mindmap-pass/2026-11-05-upsell-sent/hosted'
        hosted_done.mkdir(parents=True, exist_ok=True)
        (hosted_done / 'job-record.json').write_text(json.dumps({
            'jobId': 'upsell:sent_1',
            'orderIdentity': {'rowId': 'sent_1'},
            'completedSpecs': {'abc': True},
        }))
        prev_remote = os.environ.get('CLAUDE_CODE_REMOTE')
        try:
            os.environ['CLAUDE_CODE_REMOTE'] = 'true'
            # Cloud privacy-guard boundary (f3242cfd5): Q2b upsells delegate cleanly to publisher-failover
            # instead of booting an hourly cloud run only to skip Q2b.
            cloud_upsell = self.mod.check_paid_publisher(self.root)
            self.assertTrue(cloud_upsell['fastExit'])
            self.assertIn('delegated to GitHub Actions publisher-failover', cloud_upsell['summary'])

            (pp / 'upsell-queue.json').write_text(json.dumps({'rows': [
                {'id': 'q_ext_new', 'status': 'queued', 'destinationSite': 'pipeflare.io', 'allowExisting': False},
            ]}))
            cloud_quiet = self.mod.check_paid_publisher(self.root)
            self.assertTrue(cloud_quiet['fastExit'])
            self.assertIn('delegated to GitHub Actions publisher-failover', cloud_quiet['summary'])

            (pp / 'upsell-queue.json').write_text(json.dumps({'rows': []}))

            # Attached-repo orders (e.g. layer3labs.io) run directly in Claude Cloud as primary!
            (pp / 'ledger.json').write_text(json.dumps({'queued': [
                {'id': 'ord_l3', 'status': 'queued', 'pages': [{'url': 'https://www.layer3labs.io/guides/test'}]},
                {'id': 'ord_pf', 'status': 'queued', 'pages': [{'url': 'https://www.pipeflare.io/guides/test'}]},
            ]}))
            cloud_active = self.mod.check_paid_publisher(self.root)
            self.assertFalse(cloud_active['fastExit'])
            self.assertEqual(cloud_active['orders'], ['ord_l3'])

            # Unattached-only sister-site orders delegate cleanly to GitHub Actions backup
            (pp / 'ledger.json').write_text(json.dumps({'queued': [
                {'id': 'ord_pf', 'status': 'queued', 'pages': [{'url': 'https://www.pipeflare.io/guides/test'}]},
            ]}))
            cloud_unattached = self.mod.check_paid_publisher(self.root)
            self.assertTrue(cloud_unattached['fastExit'])
            self.assertIn('1 unattached external orders delegated to GitHub Actions publisher-failover', cloud_unattached['summary'])
        finally:
            if prev_remote is None:
                os.environ.pop('CLAUDE_CODE_REMOTE', None)
            else:
                os.environ['CLAUDE_CODE_REMOTE'] = prev_remote

    def test_ga4_cooldown_fast_exits_when_all_pages_recent_and_runs_when_eligible_or_deferred(self):
        today = dt.datetime.now(dt.timezone.utc).date().isoformat()
        pages = self.root / 'reports/ga4-top10.json'
        pages.parent.mkdir(parents=True, exist_ok=True)
        pages.write_text(json.dumps({'pages': [{'path': '/guides/a'}, {'path': '/guides/b'}]}))
        ledger = self.root / 'reports/trend-pass/ga4-page-audits.md'
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text(f'| /guides/a | audited | {today} |\n| /guides/b | audited | {today} |\n')

        cool = self.mod.check_ga4_cooldown(self.root, skill='ga4-top-pages-pass-auto', site='https://example.com', pages_json=pages, ledger_path=ledger)
        self.assertTrue(cool['fastExit'])

        ledger.write_text(f'| /guides/a | DEFERRED | {today} |\n| /guides/b | audited | {today} |\n')
        def_res = self.mod.check_ga4_cooldown(self.root, skill='ga4-top-pages-pass-auto', site='https://example.com', pages_json=pages, ledger_path=ledger)
        self.assertFalse(def_res['fastExit'])

        # Historical DEFERRED row drained by a newer row with 0 deferred + utility/sub-floor routes -> fastExit True
        old_day = (dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=10)).isoformat()
        pages.write_text(json.dumps({'pages': [
            {'path': '/', 'views': 220},
            {'path': '/privacy', 'views': 15},
            {'path': '/guides/a', 'views': 80},
            {'path': '/guides/b', 'views': 60},
            {'path': '/guides/tiny-noise', 'views': 2},
        ]}))
        ledger.write_text(
            f'| {old_day} | /guides/a | 80 | DEFERRED | 1 |\n'
            f'| {today} | /guides/a | 80 | enriched | 0 |\n'
            f'| {today} | /guides/b | 60 | audited | 0 |\n'
        )
        drained = self.mod.check_ga4_cooldown(self.root, skill='ga4-top-pages-pass-auto', site='https://example.com', pages_json=pages, ledger_path=ledger)
        self.assertTrue(drained['fastExit'])
        self.assertIn('/', drained['skippedUtility'])
        self.assertIn('/guides/tiny-noise', drained['skippedLowViews'])

    def test_page_quality_pull_enforces_50_session_floor_two_flags_quick_answer_and_3strike_cooldown(self):
        pages = self.root / 'reports/pq-pull.json'
        pages.parent.mkdir(parents=True, exist_ok=True)
        ledger = self.root / 'reports/page-quality-pass/treatments.md'
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text('')

        # Healthy / below-floor / QUICK_ANSWER_OK -> fastExit True
        pages.write_text(json.dumps({'pages': [
            {'path': '/guides/h1', 'sessions': 120, 'avg_eng_s': 60, 'engagement_rate': 0.70, 'bounce_rate': 0.30, 'scrolled_pct': 65},
            {'path': '/guides/h2', 'sessions': 110, 'avg_eng_s': 58, 'engagement_rate': 0.68, 'bounce_rate': 0.32, 'scrolled_pct': 62},
            {'path': '/guides/h3', 'sessions': 90, 'avg_eng_s': 62, 'engagement_rate': 0.72, 'bounce_rate': 0.28, 'scrolled_pct': 70},
            # Quick-answer page: low dwell (20s < 30s), low engagement_rate (0.20 < 0.34), BUT bounce <= median (0.25 <= 0.31) and scroll healthy (60%)
            {'path': '/guides/quick-def', 'sessions': 85, 'avg_eng_s': 20, 'engagement_rate': 0.20, 'bounce_rate': 0.25, 'scrolled_pct': 60},
            # Below 50-session floor even with terrible engagement
            {'path': '/guides/low-vol', 'sessions': 35, 'avg_eng_s': 5, 'engagement_rate': 0.10, 'bounce_rate': 0.90, 'scrolled_pct': 10},
        ]}))
        res_quiet = self.mod.check_page_quality_pull(self.root, site='https://example.com', pages_json=pages, ledger_path=ledger)
        self.assertTrue(res_quiet['fastExit'])

        # Add a genuinely weak >=50-session page (DWELL + BOUNCE) -> fastExit False
        doc = json.loads(pages.read_text())
        doc['pages'].append({'path': '/guides/weak-page', 'sessions': 75, 'avg_eng_s': 12, 'engagement_rate': 0.20, 'bounce_rate': 0.65, 'scrolled_pct': 20})
        pages.write_text(json.dumps(doc))
        res_active = self.mod.check_page_quality_pull(self.root, site='https://example.com', pages_json=pages, ledger_path=ledger)
        self.assertFalse(res_active['fastExit'])
        self.assertEqual([r['route'] for r in res_active['eligible']], ['/guides/weak-page'])

        # 3-strike repeat offender within 30 days -> skipped on 30-day cooldown -> fastExit True
        d25 = (dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=25)).isoformat()
        d18 = (dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=18)).isoformat()
        d12 = (dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=12)).isoformat()
        ledger.write_text(
            f'| {d25} | /guides/weak-page | rewrite |\n'
            f'| {d18} | /guides/weak-page | rewrite |\n'
            f'| {d12} | /guides/weak-page | rewrite |\n'
        )
        res_3strike = self.mod.check_page_quality_pull(self.root, site='https://example.com', pages_json=pages, ledger_path=ledger)
        self.assertTrue(res_3strike['fastExit'])

        # Real ga4_pull_24h.py schema uses {"top_pages": [{"page": "/...", ...}]} — must NOT false-fast-exit!
        ledger.write_text('')
        pages.write_text(json.dumps({
            'property_id': '12345',
            'data_date': '2026-11-16',
            'source': 'ga4',
            'top_pages': [
                {'page': '/', 'views': 250, 'sessions': 210, 'avg_eng_s': 45, 'engagement_rate': 0.55, 'bounce_rate': 0.45},
                {'page': '/guides/h1', 'views': 140, 'sessions': 120, 'avg_eng_s': 60, 'engagement_rate': 0.70, 'bounce_rate': 0.30, 'scrolled_pct': 0.65},
                {'page': '/guides/h2', 'views': 130, 'sessions': 110, 'avg_eng_s': 58, 'engagement_rate': 0.68, 'bounce_rate': 0.32, 'scrolled_pct': 0.62},
                {'page': '/guides/h3', 'views': 105, 'sessions': 90, 'avg_eng_s': 62, 'engagement_rate': 0.72, 'bounce_rate': 0.28, 'scrolled_pct': 0.70},
                {'page': '/companies/weak-target', 'views': 88, 'sessions': 73, 'avg_eng_s': 0.3, 'engagement_rate': 0.05, 'bounce_rate': 0.95, 'scrolled_pct': 0.04},
            ],
        }))
        res_real_schema = self.mod.check_page_quality_pull(self.root, site='https://example.com', pages_json=pages, ledger_path=ledger)
        self.assertFalse(res_real_schema['fastExit'])
        self.assertEqual([r['route'] for r in res_real_schema['eligible']], ['/companies/weak-target'])

        res_ga4_real_schema = self.mod.check_ga4_cooldown(
            self.root, skill='ga4-top-pages-pass-auto', site='https://example.com', pages_json=pages, ledger_path=ledger
        )
        self.assertFalse(res_ga4_real_schema['fastExit'])
        self.assertIn('/companies/weak-target', res_ga4_real_schema['eligibleRoutes'])

    def test_trend_research_pack_never_skips_when_wide_view_has_findings(self):
        rmd = self.root / 'reports/trend-pass/2026-11-15.research.md'
        rmd.parent.mkdir(parents=True, exist_ok=True)
        empty_pack = (
            '## Tier-0 breaking events (last 72h)\n- None this run\n\n'
            '## Trend gap findings\nVerdict: No clear trend\n- None this run\n\n'
            '## Query check — uncovered top-20 queries\nVerdict: All top-20 queries already covered\n- None this run\n\n'
            '## Rising & spillover uncovered queries (wide view)\n- None this run\n\n'
            '## Sideways formula / pattern expansion candidates (wide view)\n- None this run\n'
        )
        rmd.write_text(empty_pack)
        res0 = self.mod.check_trend_research_pack(self.root, research_md=rmd, site='https://example.com')
        self.assertTrue(res0['fastExit'])

        # Trend=0, Top20=0, BUT Wide View rising/spillover found 1 item -> MUST NOT fast-exit!
        rmd.write_text(empty_pack.replace(
            '## Rising & spillover uncovered queries (wide view)\n- None this run',
            '## Rising & spillover uncovered queries (wide view)\n- `claude code remote routines` — +240% WoW, 0 dedicated guide',
        ))
        res_wide1 = self.mod.check_trend_research_pack(self.root, research_md=rmd, site='https://example.com')
        self.assertFalse(res_wide1['fastExit'])
        self.assertEqual(res_wide1['counts']['wideViewRisingSpillover'], 1)

        # Trend=0, Top20=0, BUT Wide View sideways formula found 1 item -> MUST NOT fast-exit!
        rmd.write_text(empty_pack.replace(
            '## Sideways formula / pattern expansion candidates (wide view)\n- None this run',
            '## Sideways formula / pattern expansion candidates (wide view)\n- `[tool] vs [tool] for agencies` — 3 winners, 2 unbuilt siblings',
        ))
        res_wide2 = self.mod.check_trend_research_pack(self.root, research_md=rmd, site='https://example.com')
        self.assertFalse(res_wide2['fastExit'])
        self.assertEqual(res_wide2['counts']['wideViewSidewaysFormulas'], 1)

    def test_comparison_prefilter_removes_duplicates_without_capping_survivors(self):
        pub = self.root / 'public'
        pub.mkdir(parents=True, exist_ok=True)
        (pub / 'sitemap.xml').write_text(
            '<urlset><url><loc>https://example.com/comparisons/alpha-vs-beta</loc></url>'
            '<url><loc>https://example.com/comparisons/best-crm-tools</loc></url></urlset>'
        )
        cache = self.root / 'reports/comparison-content-creator/cache.json'
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps({'versus_scored': {'old-vs-dead': {'status': 'dropped', 'reason': 'zero volume'}}}))

        q = self.mod._load_quarantine(self.root)
        q.record_ticket(self.root, skill='comparison-content-auto', item_id='quarantined-vs-tool', routes=['/comparisons/quarantined-vs-tool'], reason='audit fail')

        cands = self.root / 'reports/comparison-content-creator/2026-11-15-candidates.json'
        # Include 4 dup/rejected/quarantined + 15 brand-new valid candidates (verifies NO artificial cap!)
        raw_items = [
            {'slug': 'best-crm-tools', 'status': 'NEW'},
            {'slug': 'beta-vs-alpha', 'status': 'NEW'},  # symmetric B-vs-A of live alpha-vs-beta
            {'slug': 'old-vs-dead', 'status': 'NEW'},
            {'slug': 'quarantined-vs-tool', 'status': 'NEW'},
        ] + [{'slug': f'new-tool-{i}-vs-rival', 'status': 'NEW'} for i in range(15)]
        cands.write_text(json.dumps({'candidates': raw_items}))

        res = self.mod.check_comparison_prefilter(self.root, candidates_json=cands, site='https://example.com', cache_path=cache)
        self.assertFalse(res['fastExit'])
        self.assertEqual(res['survivingCount'], 15)
        self.assertEqual(res['dropped']['duplicate_live'], 1)
        self.assertEqual(res['dropped']['symmetric_versus_live'], 1)
        self.assertEqual(res['dropped']['cached_rejected'], 1)
        self.assertEqual(res['dropped']['quarantined'], 1)

        # When 0 survive -> fastExit True
        cands.write_text(json.dumps({'candidates': raw_items[:4]}))
        res_empty = self.mod.check_comparison_prefilter(self.root, candidates_json=cands, site='https://example.com', cache_path=cache)
        self.assertTrue(res_empty['fastExit'])

    def test_indexing_sweep_fast_exits_when_only_healthy_or_linked_uncrawled_and_runs_on_defect(self):
        pub = self.root / 'public'
        pub.mkdir(parents=True, exist_ok=True)
        (pub / 'sitemap.xml').write_text(
            '<urlset><url><loc>https://example.com/guides/a</loc></url>'
            '<url><loc>https://example.com/guides/new-linked</loc></url>'
            '<url><loc>https://example.com/guides/orphan</loc></url></urlset>'
        )
        src = self.root / 'src/pages'
        src.mkdir(parents=True, exist_ok=True)
        (src / 'hub1.tsx').write_text('<a href="/guides/new-linked">New</a>')
        (src / 'hub2.tsx').write_text('[New](/guides/new-linked)')

        insp = self.root / 'reports/indexing-pass/2026-11-15.inspection.json'
        insp.parent.mkdir(parents=True, exist_ok=True)
        insp.write_text(json.dumps({
            'inspected': {
                'https://example.com/guides/a': {'coverage_state': 'Submitted and indexed'},
                'https://example.com/guides/a?ref=1': {'coverage_state': 'Alternate page with proper canonical'},
                'https://example.com/guides/new-linked': {'coverage_state': 'Discovered - currently not indexed'},
            },
            'skipped_sitemaps': [],
        }))
        res_ok = self.mod.check_indexing_sweep(self.root, inspection_json=insp, site='https://example.com')
        self.assertTrue(res_ok['fastExit'])
        self.assertEqual(res_ok['awaitingCrawlLinked'], 1)

        # Unlinked orphan Discovered URL -> fastExit False so routine adds internal links!
        insp.write_text(json.dumps({
            'inspected': {
                'https://example.com/guides/orphan': {'coverage_state': 'Discovered - currently not indexed'},
            },
            'skipped_sitemaps': [],
        }))
        res_orphan = self.mod.check_indexing_sweep(self.root, inspection_json=insp, site='https://example.com')
        self.assertFalse(res_orphan['fastExit'])

    def test_two_strike_publisher_failure_quarantines_row_and_restores_quiet_fast_exit(self):
        pp = self.root / 'scripts/paid_placements'
        pp.mkdir(parents=True, exist_ok=True)
        (self.root / '.git').mkdir(exist_ok=True)
        (pp / 'ledger.json').write_text(json.dumps({'queued': []}))
        (pp / 'fix-queue.json').write_text(json.dumps({'rows': [{'id': 'stuck_fix_1', 'status': 'queued', 'pageUrl': 'https://www.layer3labs.io/comparisons/ai-crm'}]}))
        (pp / 'upsell-queue.json').write_text(json.dumps({'rows': []}))

        # Initially actionable
        self.assertFalse(self.mod.check_paid_publisher(self.root)['fastExit'])

        # Strike 1 -> recorded, NOT yet quarantined (1 retry permitted)
        s1 = self.mod.record_publisher_failure(self.root, kind='fix', item_id='stuck_fix_1', reason='old snippet mismatch')
        self.assertFalse(s1['quarantined'])
        self.assertEqual(s1['attempts'], 1)
        self.assertFalse(self.mod.check_paid_publisher(self.root)['fastExit'])

        # Strike 2 -> auto-quarantined -> quiet hours fast-exit in Turn 1!
        s2 = self.mod.record_publisher_failure(self.root, kind='fix', item_id='stuck_fix_1', reason='old snippet mismatch')
        self.assertTrue(s2['quarantined'])
        self.assertEqual(s2['attempts'], 2)
        self.assertTrue(self.mod.check_paid_publisher(self.root)['fastExit'])

    def test_fix_queue_check_locates_repo_source_line_across_markdown_formatting(self):
        fq_path = Path(__file__).resolve().parents[2] / 'scripts/paid_placements/fix_queue_check.py'
        if not fq_path.is_file():
            self.skipTest('scripts/paid_placements/fix_queue_check.py is central-repo only')
        spec = importlib.util.spec_from_file_location('fq_check', fq_path)
        fq = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(fq)

        (self.root / 'data').mkdir(parents=True, exist_ok=True)
        (self.root / 'data/comparisons-new.ts').write_text(
            'export const rows = [\n'
            '  { slug: "ai-video-ads", verdict: "Only **Creatify** and [Higgsfield](https://higgsfield.ai) insert the actual product object into the shot." }\n'
            '];\n'
        )
        hit = fq.locate_in_repo(
            'Only Creatify and Higgsfield insert the actual product object into the shot.',
            'https://www.layer3labs.io/comparisons/ai-video-ads',
            str(self.root),
        )
        self.assertIsNotNone(hit)
        self.assertEqual(hit['file'], 'data/comparisons-new.ts')
        self.assertEqual(hit['line'], 2)
        self.assertEqual(hit['similarity'], 1.0)



    def test_post_collector_alias_emits_stop_directive(self):
        pull = self.root / 'reports/search-gap/pull.json'
        pull.parent.mkdir(parents=True, exist_ok=True)
        pull.write_text(json.dumps({'candidates': []}))
        import io
        from contextlib import redirect_stdout
        from unittest.mock import patch

        buf = io.StringIO()
        with patch.object(self.mod, '_send_noop', return_value=True), redirect_stdout(buf):
            rc = self.mod.main([
                '--root', str(self.root),
                'json-candidates',
                '--skill', 'search-gap-content-auto',
                '--site', 'https://example.com',
                '--input', str(pull),
                '--post-collector',
            ])
        self.assertEqual(rc, 0)
        out = json.loads(buf.getvalue())
        self.assertTrue(out['fastExit'])
        self.assertTrue(out['collectorPosted'])
        self.assertIn('STOP_IMMEDIATELY', out['next'])

        # When collector secret was absent (_send_noop returns False), collectorPosted MUST be False!
        pull.write_text(json.dumps({'candidates': []}))
        buf2 = io.StringIO()
        with patch.object(self.mod, '_send_noop', return_value=False), redirect_stdout(buf2):
            rc2 = self.mod.main([
                '--root', str(self.root),
                'json-candidates',
                '--skill', 'search-gap-content-auto',
                '--site', 'https://example.com',
                '--input', str(pull),
                '--post-collector',
            ])
        self.assertEqual(rc2, 0)
        out2 = json.loads(buf2.getvalue())
        self.assertTrue(out2['fastExit'])
        self.assertFalse(out2['collectorPosted'])
        self.assertIn('FAST_EXIT_READY', out2['next'])

    def test_ga4_cooldown_filters_low_view_noise_on_low_traffic_sites_and_defaults_ledger(self):
        pages = self.root / 'reports/trend-pass/ga4_24h.json'
        pages.parent.mkdir(parents=True, exist_ok=True)
        # Total views = 11 (< 25), all routes have < 5 views -> must fastExit True!
        pages.write_text(json.dumps({
            'top_pages': [
                {'page': '/', 'views': 4},
                {'page': '/guides/a', 'views': 4},
                {'page': '/guides/b', 'views': 3},
            ],
        }))
        import io
        from contextlib import redirect_stdout
        buf = io.StringIO()
        with redirect_stdout(buf):
            # Omit --ledger to verify CLI default
            rc = self.mod.main([
                '--root', str(self.root),
                'ga4-cooldown',
                '--site', 'https://example.com',
                '--pages-json', str(pages),
            ])
        self.assertEqual(rc, 0)
        out = json.loads(buf.getvalue())
        self.assertTrue(out['fastExit'])
        self.assertEqual(out['skippedLowViews'], ['/guides/a', '/guides/b'])

    def test_indexing_sweep_counts_links_in_lib_and_large_multi_entry_data_ts(self):
        pub = self.root / 'public'
        pub.mkdir(parents=True, exist_ok=True)
        (pub / 'sitemap.xml').write_text(
            '<urlset><url><loc>https://example.com/guides/multi-linked</loc></url>'
            '<url><loc>https://example.com/guides/lib-linked</loc></url></urlset>'
        )
        data_dir = self.root / 'data'
        data_dir.mkdir(parents=True, exist_ok=True)
        # >25KB multi-entry data/*.ts file mentioning /guides/multi-linked in 2 distinct entries
        padding = '// ' + ('x' * 28000) + '\n'
        (data_dir / 'guides-new.ts').write_text(
            padding
            + 'export const g1 = { body: "See [Guide](/guides/multi-linked) for details." };\n'
            + 'export const g2 = { body: "Also check [Guide](/guides/multi-linked) next." };\n'
        )
        lib_dir = self.root / 'lib'
        lib_dir.mkdir(parents=True, exist_ok=True)
        (lib_dir / 'nav.ts').write_text(
            'export const nav1 = { path: "/guides/lib-linked" };\n'
        )
        src_dir = self.root / 'src/pages'
        src_dir.mkdir(parents=True, exist_ok=True)
        (src_dir / 'index.tsx').write_text('<a href="/guides/lib-linked">Lib</a>\n')

        insp = self.root / 'reports/indexing-pass/2026-11-17.inspection.json'
        insp.parent.mkdir(parents=True, exist_ok=True)
        insp.write_text(json.dumps({
            'inspected': {
                'https://example.com/guides/multi-linked': {'coverage_state': 'Discovered - currently not indexed'},
                'https://example.com/guides/lib-linked': {'coverage_state': 'Discovered - currently not indexed'},
            },
            'skipped_sitemaps': [],
        }))
        res = self.mod.check_indexing_sweep(self.root, inspection_json=insp, site='https://example.com')
        self.assertTrue(res['fastExit'])
        self.assertEqual(res['awaitingCrawlLinked'], 2)



    def test_page12_noop_fast_exits_and_cleans_untracked_when_empty(self):
        import subprocess
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run(['git', 'init', '-q'], cwd=repo, check=True)
            rep_dir = repo / 'reports/page-1-2-no-clicks'
            rep_dir.mkdir(parents=True, exist_ok=True)
            det = rep_dir / '2026-11-23.json'
            det_md = rep_dir / '2026-11-23.md'
            meas = rep_dir / '2026-11-23.measure.json'
            det.write_text(json.dumps({'status': 'OK', 'base_url': 'https://www.themodernwallet.com', 'generated_at': '2026-11-23T17:00:00Z', 'pages': []}))
            det_md.write_text('# Empty\n')
            meas.write_text(json.dumps({'status': 'OK', 'results': [{'page': '/x', 'verdict': 'LAGGING', 'final': False}]}))
            res = load_fast_exit().check_page12_noop(repo, detect_json=det, measure_json=meas, send_email=False)
            self.assertTrue(res['fastExit'])
            self.assertFalse(det.exists())
            self.assertFalse(det_md.exists())
            self.assertFalse(meas.exists())

    def test_page12_noop_continues_when_worse_final_revert_or_pages_exist(self):
        import subprocess
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            subprocess.run(['git', 'init', '-q'], cwd=repo, check=True)
            rep_dir = repo / 'reports/page-1-2-no-clicks'
            rep_dir.mkdir(parents=True, exist_ok=True)
            det = rep_dir / '2026-11-23.json'
            meas = rep_dir / '2026-11-23.measure.json'
            det.write_text(json.dumps({'status': 'OK', 'pages': []}))
            meas.write_text(json.dumps({'status': 'OK', 'results': [{'page': '/bad', 'verdict': 'WORSE', 'final': True}]}))
            res = load_fast_exit().check_page12_noop(repo, detect_json=det, measure_json=meas, send_email=False)
            self.assertFalse(res['fastExit'])
            self.assertEqual(res['worseRevertCount'], 1)
            self.assertTrue(det.exists())

    def test_x_trends_prefilter_and_triage_exit(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            email_p = tmp_dir / 'email.txt'
            clean_p = tmp_dir / 'clean.md'

            # 1. No unread threads -> fastExit True
            r0 = self.mod.check_x_trends_prefilter(self.root, site='shavingschool.com', no_new_threads=True)
            self.assertTrue(r0['fastExit'])
            self.assertEqual(r0['reason'], 'no_unread_scout_threads')

            # 2. Multi-site email where target site says "Nothing strong today" -> fastExit True
            sample_email = (
                '=== https://www.google.com/url?q=http://layer3labs.io&source=gmail ===\n'
                '- [RELEASE] New AI CLI — details. Sources: https://www.google.com/url?q=https://example.com/a&sa=D\n\n'
                '=== https://www.google.com/url?q=http://thebotscout.com/&source=gmail ===\n'
                'Nothing strong today\n'
            )
            email_p.write_text(sample_email)
            r_empty = self.mod.check_x_trends_prefilter(
                self.root, site='www.thebotscout.com', email_file=email_p, clean_out=clean_p
            )
            self.assertTrue(r_empty['fastExit'])
            self.assertEqual(r_empty['reason'], 'empty_or_nothing_strong')
            self.assertFalse(clean_p.exists())

            # 3. Missing site section altogether -> fastExit True
            email_p.write_text(sample_email)
            r_miss = self.mod.check_x_trends_prefilter(
                self.root, site='humidorist.com', email_file=email_p, clean_out=clean_p
            )
            self.assertTrue(r_miss['fastExit'])
            self.assertEqual(r_miss['reason'], 'missing_site_section')

            # 4. Target site has real bullet -> unwraps Gmail URLs and returns fastExit False
            email_p.write_text(sample_email)
            r_hit = self.mod.check_x_trends_prefilter(
                self.root, site='https://www.layer3labs.io', email_file=email_p, clean_out=clean_p
            )
            self.assertFalse(r_hit['fastExit'])
            self.assertEqual(r_hit['bulletCount'], 1)
            self.assertTrue(clean_p.exists())
            self.assertIn('https://example.com/a', clean_p.read_text())
            self.assertNotIn('google.com/url', clean_p.read_text())

            # 5. Step 2B triage drops all bullets -> cleans file and returns fastExit True
            r_tri = self.mod.check_x_trends_triage_exit(
                self.root,
                site='themodernwallet.com',
                dropped_count=3,
                reason='3 UK-only utility/benefit outage bullets off-scope for US audience',
                clean_file=clean_p,
            )
            self.assertTrue(r_tri['fastExit'])
            self.assertEqual(r_tri['droppedCount'], 3)
            self.assertFalse(clean_p.exists())

    def test_paid_publisher_retries_stalled_overdue_upsell_dispatch_after_90m(self):
        import hashlib, os
        from unittest.mock import patch
        pp = self.root / 'scripts/paid_placements'
        pp.mkdir(parents=True, exist_ok=True)
        (self.root / '.git').mkdir(exist_ok=True)
        (pp / 'ledger.json').write_text(json.dumps({'queued': [], 'fulfilled': []}))
        (pp / 'fix-queue.json').write_text(json.dumps({'rows': []}))
        now = dt.datetime.now(dt.timezone.utc)
        (pp / 'upsell-queue.json').write_text(json.dumps([
            {
                'id': 'u_overdue',
                'status': 'queued',
                'attempts': 0,
                'destinationSite': 'layer3labs.io',
                'sendAfter': (now - dt.timedelta(hours=10)).isoformat().replace('+00:00', 'Z'),
            }
        ]))
        state_file = self.root / '.git/routine-fast-exit-publisher.json'
        # Simulate a prior dispatch 2h ago that exited on coordinationWait without advancing attempts
        state_file.write_text(json.dumps({
            'standingSha256': hashlib.sha256(b'').hexdigest(),
            'lastUpsellDispatchAt': (now - dt.timedelta(minutes=120)).isoformat(),
        }))
        fake_home = self.root / 'fake_home'
        dispatcher = fake_home / '.layer3-ops/native_cloud_dispatch.py'
        dispatcher.parent.mkdir(parents=True, exist_ok=True)
        dispatcher.write_text('import sys; sys.exit(0)\n')
        prev_remote = os.environ.get('CLAUDE_CODE_REMOTE')
        try:
            os.environ['CLAUDE_CODE_REMOTE'] = 'true'
            with patch.object(Path, 'home', return_value=fake_home), patch('subprocess.run') as mock_run:
                mock_run.return_value.returncode = 0
                mock_run.return_value.stdout = 'Sponsor standing: no changes\n'
                res = self.mod.check_paid_publisher(self.root)
                self.assertTrue(res['fastExit'])
                dispatched_calls = [c for c in mock_run.call_args_list if 'dispatch-publisher' in str(c)]
                self.assertTrue(dispatched_calls, 'Expected overdue unattempted upsell to re-dispatch after >=90m stall')
        finally:
            if prev_remote is None:
                os.environ.pop('CLAUDE_CODE_REMOTE', None)
            else:
                os.environ['CLAUDE_CODE_REMOTE'] = prev_remote

    def test_trend_pull_precheck_strict_failsafe_and_precheck_json(self):
        data_dir = self.root / 'data'
        data_dir.mkdir(parents=True, exist_ok=True)
        (data_dir / 'guides.ts').write_text("export const g = [{ slug: 'white-elephant-rules', title: 'White Elephant Rules' }];\n")
        pull_p = self.root / 'reports/trend-pass/2026-12-06.pull.json'
        pull_p.parent.mkdir(parents=True, exist_ok=True)

        # 1. Empty GSC window -> fastExit True
        pull_p.write_text(json.dumps({'top_queries': [], 'top_pages': [], 'coverage_queries': []}))
        r_empty = self.mod.check_trend_pull_precheck(self.root, pull_json=pull_p, site='https://partygamekit.com')
        self.assertTrue(r_empty['fastExit'])
        self.assertEqual(r_empty['reason'], 'zero_gsc_activity')

        # 2. <3 top queries & <3 top pages, 100% exact-covered, 0 rising/modifier -> fastExit True
        pull_p.write_text(json.dumps({
            'top_queries': [{'query': 'white elephant rules', 'clicks': 4}],
            'top_pages': [{'page': '/white-elephant-rules', 'clicks': 4}],
            'coverage_queries': [{'query': 'white elephant rules', 'clicks': 4}, {'query': 'partygamekit', 'clicks': 2}],
            'rising_queries': [],
            'spillover_queries': [],
            'modifier_patterns': [],
        }))
        r_cov = self.mod.check_trend_pull_precheck(self.root, pull_json=pull_p, site='https://partygamekit.com')
        self.assertTrue(r_cov['fastExit'])
        self.assertEqual(r_cov['reason'], 'below_trend_bar_and_all_queries_exact_covered')

        # 3. 1 uncovered rising query -> MUST NOT fast-exit (writes .precheck.json)
        pull_p.write_text(json.dumps({
            'top_queries': [{'query': 'white elephant rules', 'clicks': 4}],
            'top_pages': [{'page': '/white-elephant-rules', 'clicks': 4}],
            'coverage_queries': [{'query': 'white elephant rules', 'clicks': 4}],
            'rising_queries': [{'query': 'secret santa generator for slack', 'clicks': 1, 'in_top20': False}],
            'spillover_queries': [],
            'modifier_patterns': [],
        }))
        r_rising = self.mod.check_trend_pull_precheck(self.root, pull_json=pull_p, site='https://partygamekit.com')
        self.assertFalse(r_rising['fastExit'])
        self.assertEqual(r_rising['candidateUncoveredWideCount'], 1)
        self.assertTrue(Path(r_rising['precheckFile']).is_file())

    def test_ai_citation_check_defend_cooldown_and_steal(self):
        rep = self.root / 'reports/ai-answer-citation-pass'
        rep.mkdir(parents=True, exist_ok=True)
        today_iso = dt.datetime.now(dt.timezone.utc).date().isoformat()
        recent_iso = (dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=3)).isoformat()
        (rep / 'defended-pages.json').write_text(json.dumps({
            'generated': '2026-11-20',
            'pages': [{'route': '/guides/our-winner', 'cited_domains': ['partygamekit.com'], 'cited_since': '2026-11-01', 'top_query': 'white elephant rules'}],
        }))
        (rep / 'ai-answer-citation-audits.md').write_text(
            f'| /guides/cooldown-steal | {recent_iso} | secret santa | STEAL | no | rival.com | rewrote intro | passed |\n'
        )
        serp_p = rep / 'test.serp.json'
        # Run 1: 1 DEFEND + 1 STEAL on 7d cooldown + 1 ABSENT -> fastExit True, preserves cited_since
        serp_p.write_text(json.dumps({
            'pages': {
                '/guides/our-winner': {
                    'query': 'white elephant rules',
                    'verdict': 'ok',
                    'ai_overview_present': True,
                    'ai_overview_cited_domains': ['www.partygamekit.com'],
                    'top10_domains': ['partygamekit.com'],
                },
                '/guides/cooldown-steal': {
                    'query': 'secret santa',
                    'verdict': 'ok',
                    'ai_overview_present': True,
                    'ai_overview_cited_domains': ['rival.com'],
                    'top10_domains': ['partygamekit.com', 'rival.com'],
                },
                '/guides/absent-topic': {
                    'query': 'christmas trivia',
                    'verdict': 'ok',
                    'ai_overview_present': True,
                    'ai_overview_cited_domains': ['other.com'],
                    'top10_domains': ['other.com'],
                },
            }
        }))
        r1 = self.mod.check_ai_citation(self.root, site='https://www.partygamekit.com', serp_json=serp_p)
        self.assertTrue(r1['fastExit'])
        self.assertEqual(r1['defendCount'], 1)
        self.assertEqual(r1['absentCount'], 1)
        self.assertFalse(r1['defendLedgerChanged'])

        # Run 2: add a fresh eligible STEAL page -> fastExit False + writes classified JSON
        sdoc = json.loads(serp_p.read_text())
        sdoc['pages']['/guides/fresh-steal'] = {
            'query': 'office party games',
            'verdict': 'ok',
            'ai_overview_present': True,
            'ai_overview_cited_domains': ['competitor.com'],
            'top10_domains': ['competitor.com', 'www.partygamekit.com'],
        }
        serp_p.write_text(json.dumps(sdoc))
        out_cls = rep / 'classified.json'
        r2 = self.mod.check_ai_citation(self.root, site='https://www.partygamekit.com', serp_json=serp_p, out_path=out_cls)
        self.assertFalse(r2['fastExit'])
        self.assertEqual(r2['eligibleStealCount'], 1)
        self.assertTrue(out_cls.is_file())
        def_doc = json.loads((rep / 'defended-pages.json').read_text())
        self.assertEqual(def_doc['pages'][0]['cited_since'], '2026-11-01')

    def test_question_gap_check_and_noop(self):
        content_dir = self.root / 'src/content/guides'
        content_dir.mkdir(parents=True, exist_ok=True)
        (content_dir / 'shaving-cream-guide.md').write_text('---\ntitle: Shaving Cream Guide\n---\nBody\n')
        defend_dir = self.root / 'reports/ai-answer-citation-pass'
        defend_dir.mkdir(parents=True, exist_ok=True)
        (defend_dir / 'defended-pages.json').write_text(json.dumps({
            'generated': '2026-12-05',
            'pages': [{'route': '/guides/shaving-cream-guide', 'cited_domains': ['shavingschool.com']}],
        }))
        gsc_p = self.root / 'reports/question-gap-pass/raw.json'
        gsc_p.parent.mkdir(parents=True, exist_ok=True)
        # Only utility + AIO-defended routes -> fastExit True!
        gsc_p.write_text(json.dumps({'top_pages': [
            {'page': 'https://shavingschool.com/', 'clicks': 50},
            {'page': 'https://shavingschool.com/guides/shaving-cream-guide', 'clicks': 30},
        ]}))
        r_def = self.mod.check_question_gap(self.root, site='https://shavingschool.com', pages_json=gsc_p)
        self.assertTrue(r_def['fastExit'])

        # Add an unlocked mapped content page -> fastExit False + writes pages.json; then noop fast-exits
        (content_dir / 'safety-razor-angles.md').write_text('---\ntitle: Safety Razor Angles\n---\nBody\n')
        gsc_p.write_text(json.dumps({'top_pages': [
            {'page': 'https://shavingschool.com/guides/safety-razor-angles', 'clicks': 22, 'impressions': 400},
        ]}))
        out_pages = self.root / 'reports/question-gap-pass/pages.json'
        r_sel = self.mod.check_question_gap(self.root, site='https://shavingschool.com', pages_json=gsc_p, out_path=out_pages)
        self.assertFalse(r_sel['fastExit'])
        self.assertEqual(r_sel['selectedCount'], 1)
        self.assertTrue(out_pages.is_file())

        r_noop = self.mod.check_question_gap_noop(self.root, site='https://shavingschool.com', pages_json=out_pages)
        self.assertTrue(r_noop['fastExit'])
        self.assertEqual(r_noop['analyzedCount'], 1)

        # Fresh cache.json (<30d, 0 pending actions) -> skips cached page & fast-exits on Turn 1!
        today_iso = dt.datetime.now(dt.timezone.utc).date().isoformat()
        (self.root / 'reports/question-gap-pass/cache.json').write_text(json.dumps({
            '/guides/safety-razor-angles/': {'analyzed_at': today_iso, 'questions_covered': []},
        }))
        r_cached = self.mod.check_question_gap(self.root, site='https://shavingschool.com', pages_json=gsc_p, cache_days=30)
        self.assertTrue(r_cached['fastExit'])

        # Non-Layer3 trend-research-pack WITHOUT Tier-0 heading must STILL fast-exit cleanly!
        rmd = self.root / 'reports/trend-pass/2026-12-06.research.md'
        rmd.parent.mkdir(parents=True, exist_ok=True)
        rmd.write_text(
            '# Trend-pass research pack — 2026-12-06\n\n'
            '## Trend (Lane A)\nVerdict: No clear trend\n- None this run\n\n'
            '## Query check (Lane B)\nVerdict: All top-20 queries already covered\n- None this run\n\n'
            '### Rising & spillover uncovered queries (additive)\n- None this run\n\n'
            '### Sideways formula / pattern expansion candidates (additive)\n- None this run\n'
        )
        r_no_t0 = self.mod.check_trend_research_pack(self.root, research_md=rmd, site='https://www.shavingschool.com')
        self.assertTrue(r_no_t0['fastExit'])

    def test_page_quality_affiliate_guard_only_flags_unmonetized_ai_models(self):
        (self.root / 'src/utils').mkdir(parents=True, exist_ok=True)
        (self.root / 'data/affiliate').mkdir(parents=True, exist_ok=True)
        (self.root / 'data/affiliate/catalog.ts').write_text('export const C = {};\n')
        (self.root / 'src/utils/affiliateInject.ts').write_text("export const AFFILIATE_INJECTIONS = { 'deepseek-v3-explained': {} };\n")
        pages = self.root / 'reports/pq-l3.json'
        pages.parent.mkdir(parents=True, exist_ok=True)
        ledger = self.root / 'reports/page-quality-pass/pq.md'
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_text('')

        # Non-model general/company/gear pages + covered model -> fastExit True
        pages.write_text(json.dumps({'top_pages': [
            {'page': '/gear/mac-studio-m4', 'sessions': 90, 'avg_eng_s': 65, 'engagement_rate': 0.72, 'bounce_rate': 0.25},
            {'page': '/companies/anthropic', 'sessions': 80, 'avg_eng_s': 60, 'engagement_rate': 0.70, 'bounce_rate': 0.28},
            {'page': '/ai-governance-policy-checklist', 'sessions': 70, 'avg_eng_s': 58, 'engagement_rate': 0.68, 'bounce_rate': 0.30},
            {'page': '/deepseek-v3-explained', 'sessions': 110, 'avg_eng_s': 62, 'engagement_rate': 0.71, 'bounce_rate': 0.27},
        ]}))
        r_ok = self.mod.check_page_quality_pull(self.root, site='https://www.layer3labs.io', pages_json=pages, ledger_path=ledger)
        self.assertTrue(r_ok['fastExit'])

        # Unmonetized AI model slug -> fastExit False!
        doc = json.loads(pages.read_text())
        doc['top_pages'].append({'page': '/qwen-4-explained', 'sessions': 60, 'avg_eng_s': 60, 'engagement_rate': 0.70, 'bounce_rate': 0.28})
        pages.write_text(json.dumps(doc))
        r_unmon = self.mod.check_page_quality_pull(self.root, site='https://www.layer3labs.io', pages_json=pages, ledger_path=ledger)
        self.assertFalse(r_unmon['fastExit'])
        self.assertIn('unverified_affiliate_coverage:/qwen-4-explained', r_unmon['reason'])

    def test_all_subcommands_accept_run_id_and_podcast_competitor_ga4_tool_cooldown(self):
        import io
        from contextlib import redirect_stdout
        from unittest.mock import patch

        # 1. paid-publisher accepts --run-id and --ingest-token on subparser
        (self.root / '.git').mkdir(exist_ok=True)
        pp = self.root / 'scripts/paid_placements'
        pp.mkdir(parents=True, exist_ok=True)
        (pp / 'ledger.json').write_text(json.dumps({'queued': []}))
        (pp / 'fix-queue.json').write_text(json.dumps({'rows': []}))
        (pp / 'upsell-queue.json').write_text(json.dumps({'rows': []}))
        buf = io.StringIO()
        with patch.object(self.mod, '_send_noop', return_value=True), redirect_stdout(buf):
            rc = self.mod.main([
                '--root', str(self.root),
                'paid-publisher',
                '--site', 'https://www.layer3labs.io',
                '--run-id', 'run_pub_01',
                '--ingest-token', 'tok_123',
                '--post-collector',
            ])
        self.assertEqual(rc, 0)
        self.assertTrue(json.loads(buf.getvalue())['fastExit'])

        # 2. ga4-cooldown treats /tools index as utility and gives 28d cooldown to /tools/<slug> with no-survivors
        ten_days_ago = (dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=10)).isoformat()
        ga4_led = self.root / 'reports/trend-pass/ga4-page-audits.md'
        ga4_led.parent.mkdir(parents=True, exist_ok=True)
        ga4_led.write_text(f'| {ten_days_ago} | `/tools/vram-calculator` | 150 | no-survivors | 0 |\n')
        ga4_pages = self.root / 'reports/trend-pass/ga4_top.json'
        ga4_pages.write_text(json.dumps({'top_pages': [
            {'page': '/tools', 'views': 200},
            {'page': '/tools/vram-calculator', 'views': 150},
        ]}))
        r_ga4 = self.mod.check_ga4_cooldown(
            self.root,
            skill='ga4-top-pages-pass-auto',
            site='https://example.com',
            pages_json=ga4_pages,
            ledger_path=ga4_led,
            cooldown_days=7,
        )
        self.assertTrue(r_ga4['fastExit'])

        # 3. podcast-noop fast-exits when 0 episodes & 0 deferred_rows, refuses when deferred_rows > 0
        pod_dir = self.root / 'reports/podcast-pain-pass/run-2026-12-09'
        pod_dir.mkdir(parents=True, exist_ok=True)
        (pod_dir / 'episodes.json').write_text(json.dumps({'episodes': []}))
        pod_led = self.root / 'reports/podcast-pain-pass/ledger.json'
        pod_led.write_text(json.dumps({'deferred_rows': []}))
        r_pod = self.mod.check_podcast_noop(self.root, site='https://example.com', run_dir=pod_dir, ledger_path=pod_led)
        self.assertTrue(r_pod['fastExit'])

        pod_led.write_text(json.dumps({'deferred_rows': [{'term': 'party game timer'}]}))
        r_pod_def = self.mod.check_podcast_noop(self.root, site='https://example.com', no_new_episodes=True, ledger_path=pod_led)
        self.assertFalse(r_pod_def['fastExit'])

        # 4. competitor-noop fast-exits ONLY when BOTH scraper and llms_intel have 0 items
        c_json = self.root / 'reports/competitor-monitor/candidates.json'
        l_json = self.root / 'reports/competitor-monitor/llms.json'
        c_json.parent.mkdir(parents=True, exist_ok=True)
        c_json.write_text(json.dumps({'candidates': []}))
        l_json.write_text(json.dumps({'selected': []}))
        self.assertTrue(self.mod.check_competitor_noop(self.root, site='https://example.com', candidates_json=c_json, llms_json=l_json)['fastExit'])

        l_json.write_text(json.dumps({'selected': [{'url': 'https://rival.io/new'}]}))
        self.assertFalse(self.mod.check_competitor_noop(self.root, site='https://example.com', candidates_json=c_json, llms_json=l_json)['fastExit'])

    def test_ai_citation_and_question_gap_pass_routines_config_gsc_property(self):
        from types import SimpleNamespace
        from unittest.mock import patch

        (self.root / '.claude').mkdir(exist_ok=True)
        (self.root / '.claude/routines.config').write_text(
            'PRODUCTION_URL="https://darklightcollection.com"\n'
            'GSC_PROPERTY="https://darklightcollection.com/"\n'
        )
        gsc_dir = self.root / '.claude/tools/gsc-search-analytics'
        gsc_dir.mkdir(parents=True, exist_ok=True)
        (gsc_dir / 'gsc_search_analytics.py').write_text('# stub\n')

        recorded_cmds = []
        def fake_run(cmd, cwd=None, input=None, capture_output=True, text=True):
            recorded_cmds.append(cmd)
            if '--check-creds' in cmd:
                return SimpleNamespace(returncode=0, stdout='{"ok":true}', stderr='')
            if '--json' in cmd:
                out_p = Path(cmd[cmd.index('--json') + 1])
                out_p.parent.mkdir(parents=True, exist_ok=True)
                out_p.write_text(json.dumps({'top_pages': [], 'pages': []}))
            return SimpleNamespace(returncode=0, stdout='', stderr='')

        with patch.object(self.mod.subprocess, 'run', side_effect=fake_run):
            r_aic = self.mod.check_ai_citation(self.root, site='https://darklightcollection.com')
            r_qg = self.mod.check_question_gap(self.root, site='https://darklightcollection.com')

        self.assertTrue(r_aic['fastExit'])
        self.assertTrue(r_qg['fastExit'])
        top_cmds = [c for c in recorded_cmds if '--top-pages' in c]
        self.assertEqual(len(top_cmds), 2)
        for cmd in top_cmds:
            idx = cmd.index('--site-url')
            self.assertEqual(cmd[idx + 1], 'https://darklightcollection.com/')


if __name__ == '__main__':
    unittest.main()
