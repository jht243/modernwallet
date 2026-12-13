import copy
import json
import tempfile
import importlib.util
import pathlib
import unittest
from unittest.mock import patch
spec=importlib.util.spec_from_file_location('audit',pathlib.Path(__file__).with_name('rendered-audit.py'))
a=importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
HTML='''<html><head><title>Model guide</title><link rel="canonical" href="https://example.com/guide"><meta name="robots" content="index,follow"><script type="application/ld+json">{"@type":"Article","datePublished":"2026-10-27","dateModified":"2026-10-27","url":"https://example.com/guide"}</script></head><body><main><h1>Model guide</h1><p>Updated Oct 27, 2026</p><p>'''+('Useful complete reader-facing content. '*12)+'''</p><a href="https://example.com/other">Related guide</a></main><script>build123</script></body></html>'''
class _UnconfiguredRootTestCase(unittest.TestCase):
 def setUp(self):
  super().setUp()
  # Core renderer fixtures have their own unconfigured root. Site-specific
  # policy integration is exercised separately by workflow-medical_test.py.
  root=tempfile.TemporaryDirectory();self.addCleanup(root.cleanup)
  patcher=patch.object(a,'__file__',str(pathlib.Path(root.name)/'.claude/tools/rendered-audit.py'))
  patcher.start();self.addCleanup(patcher.stop)
class Tests(_UnconfiguredRootTestCase):
 def snapshot(self,html=HTML,class_spaces=False):
  m={'author':'writer','canonicalBase':'https://example.com','routes':[{'path':'/guide','expectedUpdatedDate':'2026-10-27'}]}
  if class_spaces:m['routes'][0]['normalizeClassTokenWhitespace']=True
  r=a.parse(html,m['routes'][0],'http://localhost:3000',m['canonicalBase'])
  s={'manifest':m,'routes':[r],'baseUrl':'https://example.com','capturedAt':'2026-10-27T18:00:00+00:00'}; s['snapshotSha256']=a.digest(s); return s
 def review(self,s):
  return {'reviewer':'independent','snapshotSha256':s['snapshotSha256'],'routes':[{'path':'/guide','fingerprint':s['routes'][0]['fingerprint'],'verdict':'PASS','checks':{k:{'status':'PASS','evidence':'Fixture evidence for negative-path testing only.'} for k in a.CHECKS}}]}
 def test_live_compare_accepts_only_generated_document_font_hash_drift(self):
  approved=self.snapshot(HTML.replace('<html>','<html class="__variable_482ce5">'))
  live=self.snapshot(HTML.replace('<html>','<html class="__variable_eb41fe">'))
  a.compare(approved,live,self.review(approved))
  self.assertNotEqual(approved['routes'][0]['fingerprint'],live['routes'][0]['fingerprint'])
  changed=self.snapshot(HTML.replace('<html>','<html class="__variable_eb41fe hidden">'))
  with self.assertRaises(ValueError):a.compare(approved,changed,self.review(approved))

 def test_build_font_identifiers_preserve_copy_and_visibility_checks(self):
  original={'text':'Exact actual reader copy','structure':[['html',{'class':'__variable_482ce5 __variable_d8ebd1'}],['p',{'class':'visible'}]]}
  current=copy.deepcopy(original);current['structure'][0][1]['class']='__variable_eb41fe __variable_f367f3'
  self.assertEqual(a.publication_semantic(original),a.publication_semantic(current))
  current['text']='Changed claim'
  self.assertNotEqual(a.publication_semantic(original),a.publication_semantic(current))
  current=copy.deepcopy(original);current['structure'][1][1]['class']='hidden'
  self.assertNotEqual(a.publication_semantic(original),a.publication_semantic(current))
  current=copy.deepcopy(original);current['structure'][1][1]['class']='__variable_abcdef'
  self.assertNotEqual(a.publication_semantic(original),a.publication_semantic(current))

 def test_capture_never_overwrites_a_reserved_output_or_contacts_the_server(self):
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as tmp:
   out=pathlib.Path(tmp)/'reserved.json';out.write_text('original immutable bytes')
   with patch.object(a.urllib.request,'urlopen',side_effect=AssertionError('Must fail before network')):
    with self.assertRaisesRegex(ValueError,'immutable'):a.capture(self.snapshot()['manifest'],'http://localhost:1',str(out))
   self.assertEqual(out.read_text(),'original immutable bytes')
 def test_valid(self):
  s=self.snapshot(); a.review_check(s,self.review(s))
 def test_framework_counter_only_is_ignored(self):
  base=self.snapshot()['routes'][0]['fingerprint']
  for value in ['32','33']:
   self.assertEqual(base,self.snapshot(HTML.replace('</head>','<meta name="next-head-count" content="'+value+'"></head>'))['routes'][0]['fingerprint'])
  for meta in ['<meta name="description" content="Changed">','<meta property="og:title" content="Changed">','<meta property="next-head-count" content="32">']:
   self.assertNotEqual(base,self.snapshot(HTML.replace('</head>',meta+'</head>'))['routes'][0]['fingerprint'])
 def test_only_empty_style_is_ignored(self):
  base=HTML.replace('</main>','<input type="number" value="10"></main>')
  fp=self.snapshot(base)['routes'][0]['fingerprint']
  for style in ['', '   ']:
   self.assertEqual(fp,self.snapshot(base.replace('value="10"','value="10" style="'+style+'"'))['routes'][0]['fingerprint'])
  for change in ['value="11"','value="10" style="display:none"','value="10" style="width:100px"','value="10" disabled']:
   self.assertNotEqual(fp,self.snapshot(base.replace('value="10"',change))['routes'][0]['fingerprint'])
 def test_class_ascii_token_spacing_not_a_page_change(self):
  base=HTML.replace('<main>','<main class="article comparison">')
  before=self.snapshot(base,class_spaces=True); approved=self.review(before)
  for value in [' article comparison ', 'article\tcomparison', '\narticle\r\ncomparison\f']:
   with self.subTest(value=value):
    captured=self.snapshot(base.replace('class="article comparison"','class="'+value+'"'),class_spaces=True)
    a.compare(before,captured,approved)
    self.assertNotEqual(before['routes'][0]['htmlSha256'],captured['routes'][0]['htmlSha256'])
 def test_class_tokens_order_duplicates_and_non_html_whitespace_remain_bound(self):
  base=HTML.replace('<main>','<main class="article comparison">'); before=self.snapshot(base,class_spaces=True)
  for value in ['article', 'article comparison hidden', 'comparison article', 'article article comparison', 'article\u00a0comparison', 'article\vcomparison']:
   with self.subTest(value=value),self.assertRaisesRegex(ValueError,'Rendered content differs'):
    a.compare(before,self.snapshot(base.replace('class="article comparison"','class="'+value+'"'),class_spaces=True),self.review(before))
 def test_class_spacing_never_normalizes_other_attributes(self):
  base=HTML.replace('<main>','<main class="article comparison" aria-label="Reader guide" style="width: 100px">'); before=self.snapshot(base,class_spaces=True)
  for old,new in [('aria-label="Reader guide"','aria-label="Reader  guide"'),('style="width: 100px"','style="width:  100px"'),('class="article comparison"','')]:
   with self.subTest(new=new),self.assertRaisesRegex(ValueError,'Rendered content differs'):
    a.compare(before,self.snapshot(base.replace(old,new),class_spaces=True),self.review(before))
 def test_class_spacing_requires_explicit_boolean_opt_in(self):
  base=HTML.replace('<main>','<main class="article comparison">')
  self.assertNotEqual(self.snapshot(base)['routes'][0]['fingerprint'],self.snapshot(base.replace('article comparison','article comparison '))['routes'][0]['fingerprint'])
  for flag in ['true',1,None]:
   manifest=self.snapshot(base)['manifest'];manifest['routes'][0]['normalizeClassTokenWhitespace']=flag
   with self.subTest(flag=flag),self.assertRaisesRegex(ValueError,'must be boolean'):a.validate_manifest(manifest)
 def test_date_regression(self):
  s=self.snapshot(HTML.replace('"dateModified":"2026-10-27"','"dateModified":"2026-09-09"'))
  with self.assertRaises(ValueError): a.valid_snapshot(s)
 def test_injected_copy_invalidates_approval(self):
  s=self.snapshot(); live=self.snapshot(HTML.replace('</main>','<p>Unreviewed injected claim</p></main>'))
  with self.assertRaises(ValueError): a.compare(s,live,self.review(s))
 def test_shell(self):
  s=self.snapshot('<html><body><div id="app"></div></body></html>')
  with self.assertRaises(ValueError): a.valid_snapshot(s)
 def test_missing_route_or_check(self):
  s=self.snapshot(); review=self.review(s); del review['routes'][0]['checks']['sourceSupport']
  with self.assertRaises(ValueError): a.review_check(s,review)
  review=self.review(s); review['routes']=[]
  with self.assertRaises(ValueError): a.review_check(s,review)
 def test_independence(self):
  s=self.snapshot(); review=self.review(s); review['reviewer']='writer'
  with self.assertRaises(ValueError): a.review_check(s,review)
 def test_origins_build_ids_ignored_not_copy(self):
  s=self.snapshot(); other=self.snapshot(HTML.replace('https://example.com','http://localhost:3000').replace('build123','build456'))
  a.compare(s,other,self.review(s),require_live=False)
 def test_preview_is_not_live(self):
  s=self.snapshot(); live=copy.deepcopy(s); live['baseUrl']='http://localhost:3000'; del live['snapshotSha256']; live['snapshotSha256']=a.digest(live)
  with self.assertRaisesRegex(ValueError,'canonical production'): a.compare(s,live,self.review(s))
 def test_visible_date_not_publication(self):
  s=self.snapshot(HTML.replace('Updated Oct 27, 2026','Published Oct 27, 2026 Updated Sep 9, 2026'))
  with self.assertRaisesRegex(ValueError,'Visible updated'): a.valid_snapshot(s)
 def test_readable_date_variants_and_review_date(self):
  s=self.snapshot(HTML.replace('Updated Oct 27, 2026','Updated on October 27 2026 Last reviewed September 9, 2026')); a.valid_snapshot(s)
 def shaving_school_date_failures(self,label='Last reviewed November 11, 2026',modified='2026-11-11'):
  # Exact ordinary-publication Hero structure, with its date also in Article JSON-LD.
  hero='<p class="meta">By <a href="/about/">Shaving School</a> · '+label+' · 6 min read</p>'
  html=HTML.replace('<p>Updated Oct 27, 2026</p>',hero).replace('"dateModified":"2026-10-27"','"dateModified":"'+modified+'"')
  return a.parse(html,{'path':'/guide','expectedUpdatedDate':'2026-11-11'},'https://example.com','https://example.com')['failures']
 def test_shaving_school_last_reviewed_hero_matches_schema(self):
  self.assertEqual(self.shaving_school_date_failures(),[])
 def test_last_reviewed_date_must_match_expected(self):
  self.assertIn('Visible updated date missing or inconsistent',self.shaving_school_date_failures('Last reviewed November 10, 2026'))
 def test_last_reviewed_date_still_requires_matching_schema(self):
  self.assertIn('Structured-data updated date mismatch',self.shaving_school_date_failures(modified='2026-11-10'))
 def test_publication_or_missing_label_cannot_replace_last_reviewed(self):
  for label in ['November 11, 2026','Published November 11, 2026','First reviewed November 11, 2026']:
   with self.subTest(label=label):
    self.assertIn('Visible updated date missing or inconsistent',self.shaving_school_date_failures(label))
 def test_inline_historical_last_reviewed_is_not_metadata(self):
  self.assertIn('Visible updated date missing or inconsistent',self.shaving_school_date_failures('The product was last reviewed November 11, 2026'))
 def test_updated_label_remains_authoritative_when_review_date_also_exists(self):
  self.assertIn('Visible updated date missing or inconsistent',self.shaving_school_date_failures('Updated November 10, 2026 · Last reviewed November 11, 2026'))
 def test_robots_none(self):
  s=self.snapshot(HTML.replace('index,follow','none'))
  with self.assertRaisesRegex(ValueError,'blocks indexing'): a.valid_snapshot(s)
 def test_form_and_svg(self):
  for element in ['<input value="new">','<svg><path d="M1 2 L3 4"></path></svg>','<img src="new.png" alt="changed">']:
   s=self.snapshot(); live=self.snapshot(HTML.replace('</main>',element+'</main>'))
   with self.assertRaisesRegex(ValueError,'Rendered content differs'): a.compare(s,live,self.review(s))
 def test_nested_schema_date(self):
  s=self.snapshot(HTML.replace('"@type":"Article"','"isPartOf":{"@type":"WebSite","dateModified":"2026-01-01"},"@type":"Article"')); a.valid_snapshot(s)
 def test_tampered_snapshot(self):
  s=self.snapshot(); s['routes'][0]['semantic']['text']='changed'
  with self.assertRaises(ValueError): a.valid_snapshot(s)
 def test_date_and_source_cannot_be_na(self):
  s=self.snapshot(); review=self.review(s); review['routes'][0]['checks']['datesAndSchema']['status']='NA'
  with self.assertRaises(ValueError): a.review_check(s,review)
 def test_paid_link_relationship_changes_invalidate_review(self):
  s=self.snapshot(HTML.replace('href="https://example.com/other"','href="https://example.com/other" rel="sponsored nofollow" target="_blank"'))
  for change in ['rel="follow" target="_blank"','rel="sponsored nofollow" target="_self"']:
   live=self.snapshot(HTML.replace('href="https://example.com/other"','href="https://example.com/other" '+change))
   with self.assertRaisesRegex(ValueError,'Rendered content differs'): a.compare(s,live,self.review(s))
 def test_commit_evidence(self):
  s=self.snapshot()
  with self.assertRaises(ValueError): a.record(s,s,self.review(s),'a'*40,{'commit':'b'*40,'status':'live'},'/tmp/should-not-write-render-audit.jsonl')
 def test_historical_inline_date_is_not_article_date(self):
  s=self.snapshot(HTML.replace('</main>','<p>The model was <strong>updated on August 13, 2026</strong>.</p></main>')); a.valid_snapshot(s)
 def test_inline_source_policy_last_updated_is_not_article_date(self):
  s=self.snapshot(HTML.replace('</main>','<p>Its privacy policy, last updated August 26, 2026, permits account controls.</p></main>')); a.valid_snapshot(s)
 def test_standalone_last_updated_label_still_rejects_stale_date(self):
  s=self.snapshot(HTML.replace('Updated Oct 27, 2026','Last updated Oct 26, 2026'))
  with self.assertRaisesRegex(ValueError,'Visible updated'): a.valid_snapshot(s)
 def test_split_updated_label_keeps_date(self):
  s=self.snapshot(HTML.replace('Updated Oct 27, 2026','<span>Updated </span><time>Oct 27, 2026</time>')); a.valid_snapshot(s)
 def test_alias_requires_audited_self_canonical_target(self):
  m={'author':'writer','canonicalBase':'https://example.com','routes':[{'path':'/old','canonicalPath':'/guide'},{'path':'/guide'}]}; a.validate_manifest(m)
  r=a.parse(HTML,{'path':'/old','canonicalPath':'/guide','expectedUpdatedDate':'2026-10-27'},'https://example.com','https://example.com');self.assertEqual(r['failures'],[])
  m['routes'][1]['canonicalPath']='/old'
  with self.assertRaisesRegex(ValueError,'cycles'):a.validate_manifest(m)
  m['routes']=m['routes'][:1]
  with self.assertRaisesRegex(ValueError,'audited'):a.validate_manifest(m)
 def test_mixed_legacy_ledger_preserves_records_clock_and_dedup(self):
  with tempfile.TemporaryDirectory(dir=pathlib.Path.cwd()) as temp:
   folder=pathlib.Path(temp); growth=folder/'growth.json'; ledger=folder/'ledger.jsonl'; rel=str(growth.relative_to(pathlib.Path.cwd()))
   growth.write_text(json.dumps({'baseline':{'status':'available'}}))
   legacy={'originRoutine':'link-audit','url':'https://example.com/legacy','status':'reviewed'}
   old_same_path={'path':'/guide','originRoutine':'legacy-without-contribution','firstVerifiedLiveAt':'2026-10-01T01:00:00+00:00'}
   previous={'path':'/guide','contributionId':rel,'firstVerifiedLiveAt':'2026-10-26T19:00:00+00:00','snapshotSha256':'prior-render'}
   original=''.join(json.dumps(row)+'\n' for row in [legacy,old_same_path,previous]); ledger.write_text(original)
   s=self.snapshot(); s['manifest']['routes'][0]['growthFile']=rel; del s['snapshotSha256']; s['snapshotSha256']=a.digest(s)
   host={'commit':'a'*40,'status':'live','verifiedAt':s['capturedAt'],'evidenceUrl':'https://example.com/deployment-proof'}
   self.assertEqual(a.record(s,s,self.review(s),'a'*40,host,ledger),1)
   self.assertTrue(ledger.read_text().startswith(original)); rows=[json.loads(line) for line in ledger.read_text().splitlines()]
   self.assertEqual(rows[:3],[legacy,old_same_path,previous]); self.assertEqual(len(rows),4)
   self.assertEqual(rows[-1]['firstVerifiedLiveAt'],previous['firstVerifiedLiveAt']); self.assertEqual(rows[-1]['windows']['days1to28'],{'start':'2026-10-27','end':'2026-11-23'})
   saved=ledger.read_bytes(); self.assertEqual(a.record(s,s,self.review(s),'a'*40,host,ledger),0); self.assertEqual(ledger.read_bytes(),saved)
TPL_SHA='a'*40
PUB_SHA='b'*40
BYLINE='<p class="byline">By Research Desk</p>'
BASE_HTML=HTML.replace('<h1>Model guide</h1>','<h1>Model guide</h1>'+BYLINE+'<p class="sub">Subtitle line</p>')
MOVED_HTML=HTML.replace('<h1>Model guide</h1>','<h1>Model guide</h1><p class="sub">Subtitle line</p>'+BYLINE)
class TemplateDrift(_UnconfiguredRootTestCase):
 """Reviewed shared-template drift: copy may only move; content changes never pass."""
 def setUp(self):
  super().setUp()
  self.files={TPL_SHA:['src/components/seo/SeoHero/index.tsx','src/components/seo/SeoHero/SeoHero.module.scss'],PUB_SHA:['data/comparisons-new.ts']}
  for name,fn in [('_git_commit_files',lambda root,sha:self.files[sha]),('_git_is_ancestor',lambda root,x,y:True),
                  ('_git_commit_time',lambda root,sha:a.dt.datetime(2026,10,28,tzinfo=a.dt.timezone.utc))]:
   pt=patch.object(a,name,side_effect=fn);pt.start();self.addCleanup(pt.stop)
 snapshot=Tests.snapshot
 review=Tests.review
 def prepared(self,live_html=MOVED_HTML,reviewer='independent'):
  approved=self.snapshot(BASE_HTML);live=self.snapshot(live_html);rev=self.review(approved)
  acc=a.template_drift_skeleton(approved,live,rev,[TPL_SHA],PUB_SHA)
  acc['reviewer']=reviewer
  for row in acc['routes']:row.update(verdict='ACCEPT',evidence='Byline moved below subtitle by shared SeoHero commit; copy, links, schema identical.')
  return approved,live,rev,acc
 def test_reviewed_byline_move_is_accepted(self):
  approved,live,rev,acc=self.prepared()
  with self.assertRaisesRegex(ValueError,'Rendered content differs'):a.compare(approved,live,rev)
  self.assertEqual(a.compare(approved,live,rev,template_drift=acc,deployed_commit=PUB_SHA),['/guide'])
 def test_changed_copy_is_never_template_drift(self):
  approved=self.snapshot(BASE_HTML);live=self.snapshot(MOVED_HTML.replace('Subtitle line','Different claim'))
  with self.assertRaisesRegex(ValueError,'not a template-only difference'):a.template_drift_skeleton(approved,live,self.review(approved),[TPL_SHA],PUB_SHA)
  _,_,rev,acc=self.prepared()
  with self.assertRaisesRegex(ValueError,'live render differs from the accepted'):a.compare(approved,live,rev,template_drift=acc,deployed_commit=PUB_SHA)
 def test_changed_link_or_schema_is_rejected(self):
  approved=self.snapshot(BASE_HTML)
  for live_html in [MOVED_HTML.replace('https://example.com/other','https://example.com/elsewhere'),MOVED_HTML.replace('"@type":"Article"','"@type":"NewsArticle"')]:
   live=self.snapshot(live_html)
   with self.assertRaisesRegex(ValueError,'not a template-only difference'):a.template_drift_skeleton(approved,live,self.review(approved),[TPL_SHA],PUB_SHA)
 def test_newly_hidden_content_is_rejected(self):
  approved=self.snapshot(BASE_HTML);live=self.snapshot(MOVED_HTML.replace('<p class="sub">','<p class="sub hidden">'))
  with self.assertRaisesRegex(ValueError,'hides elements'):a.template_drift_skeleton(approved,live,self.review(approved),[TPL_SHA],PUB_SHA)
 def test_author_or_other_reviewer_cannot_accept(self):
  for who in ['writer','someone-else','']:
   approved,live,rev,acc=self.prepared(reviewer=who)
   with self.assertRaisesRegex(ValueError,'same independent reviewer|author'):a.compare(approved,live,rev,template_drift=acc,deployed_commit=PUB_SHA)
 def test_missing_verdict_or_evidence_is_rejected(self):
  approved,live,rev,acc=self.prepared();acc['routes'][0]['verdict']=''
  with self.assertRaisesRegex(ValueError,'ACCEPT'):a.compare(approved,live,rev,template_drift=acc,deployed_commit=PUB_SHA)
  approved,live,rev,acc=self.prepared();acc['routes'][0]['evidence']='ok'
  with self.assertRaisesRegex(ValueError,'40'):a.compare(approved,live,rev,template_drift=acc,deployed_commit=PUB_SHA)
 def test_publication_commit_or_content_files_cannot_be_template(self):
  approved,live,rev,acc=self.prepared()
  with self.assertRaisesRegex(ValueError,'publication commit itself'):a.template_drift_skeleton(approved,live,rev,[PUB_SHA],PUB_SHA)
  for files in [['data/guides-new.ts'],['src/utils/affiliate.ts'],['src/pages/guides/[slug].tsx'],['src/components/x.tsx','data/comparisons-new.ts']]:
   self.files[TPL_SHA]=files
   with self.assertRaisesRegex(ValueError,'non-template files|shares files'):a.compare(approved,live,rev,template_drift=acc,deployed_commit=PUB_SHA)
 def test_commit_must_be_deployed_and_after_approval(self):
  approved,live,rev,acc=self.prepared()
  with patch.object(a,'_git_is_ancestor',return_value=False):
   with self.assertRaisesRegex(ValueError,'not contained'):a.compare(approved,live,rev,template_drift=acc,deployed_commit=PUB_SHA)
  with patch.object(a,'_git_commit_time',return_value=a.dt.datetime(2026,10,1,tzinfo=a.dt.timezone.utc)):
   with self.assertRaisesRegex(ValueError,'predates'):a.compare(approved,live,rev,template_drift=acc,deployed_commit=PUB_SHA)
 def test_acceptance_bound_to_snapshot_and_review(self):
  approved,live,rev,acc=self.prepared()
  bad=copy.deepcopy(acc);bad['approvedSnapshotSha256']='0'*64
  with self.assertRaisesRegex(ValueError,'different approved snapshot'):a.compare(approved,live,rev,template_drift=bad,deployed_commit=PUB_SHA)
  bad=copy.deepcopy(acc);bad['reviewSha256']='0'*64
  with self.assertRaisesRegex(ValueError,'different review'):a.compare(approved,live,rev,template_drift=bad,deployed_commit=PUB_SHA)
 def test_skeleton_never_fills_verdict(self):
  approved=self.snapshot(BASE_HTML);live=self.snapshot(MOVED_HTML)
  sk=a.template_drift_skeleton(approved,live,self.review(approved),[TPL_SHA],PUB_SHA)
  self.assertEqual((sk['reviewer'],sk['routes'][0]['verdict'],sk['routes'][0]['evidence']),('','',''))
class Ads(_UnconfiguredRootTestCase):
 def setUp(self):
  super().setUp()
  self.route={'path':'/guide','volatileThirdPartyAds':'mediavine'}
  self.core='<html><head><title>Guide</title><link rel="canonical" href="https://example.com/guide"><script type="application/ld+json">{"@type":"Article","dateModified":"2026-10-28"}</script></head><body><main><h1>Guide</h1><p>'+('Reader-facing guidance. '*20)+'</p><section id="reader-survey"><button>Results</button><p>1 response</p></section><aside class="affiliate-card"><a href="/product">Affiliate product</a></aside>{ad}<p>Following article paragraph</p></main></body></html>'
  self.ad='<div id="content_2_btf_wrapper" class="adunitwrapper content_btf_wrapper"><div id="google_ads_iframe_123"><iframe id="goog_123"></iframe></div></div><div id="mv-first-video" class="mv-video-target"><p>Up next in 15s</p><a href="https://ads.example/one">Advertisement</a></div>'
 def parse(self,ad='',route=None,body=None):return a.parse((body or self.core).replace('{ad}',ad),route or self.route,'https://example.com','https://example.com')
 def test_rotating_ad_ui_only(self):
  self.assertEqual(self.parse()['fingerprint'],self.parse(self.ad)['fingerprint']);self.assertEqual(self.parse(self.ad)['fingerprint'],self.parse(self.ad.replace('15s','4s').replace('/one','/two'))['fingerprint'])
 def test_no_opt_in_no_exclusion(self):self.assertNotEqual(self.parse(route={'path':'/guide'})['fingerprint'],self.parse(self.ad,route={'path':'/guide'})['fingerprint'])
 def test_reader_content_remains_bound(self):
  for before,after in [('1 response','2 responses'),('Affiliate product','Untrue product claim'),('Following article paragraph','Changed answer'),('2026-10-28','2026-10-29'),('href="/product"','href="/other"')]:self.assertNotEqual(self.parse(self.ad)['fingerprint'],self.parse(self.ad,body=self.core.replace(before,after))['fingerprint'])
 def test_body_classes_only_known_transients(self):
  self.assertEqual(self.parse()['fingerprint'],self.parse(body=self.core.replace('<body>','<body class="mv-loaded mv-device-desktop">'))['fingerprint']);self.assertNotEqual(self.parse()['fingerprint'],self.parse(body=self.core.replace('<body>','<body class="hidden">'))['fingerprint'])
 def test_unknown_region_rejected(self):
  with self.assertRaises(ValueError):a.validate_manifest({'author':'a','canonicalBase':'https://example.com','routes':[{'path':'/guide','volatileThirdPartyAds':'reader-survey'}]})
 def test_full_html_hash_retained(self):self.assertNotEqual(self.parse()['htmlSha256'],self.parse(self.ad)['htmlSha256'])
 def test_generic_fixed_container_remains_bound(self):
  self.assertNotEqual(self.parse('<div id="fixed_container_bottom">Original CTA</div>')['fingerprint'],self.parse('<div id="fixed_container_bottom">Changed CTA</div>')['fingerprint'])
 def test_generic_ad_box_remains_bound(self):
  self.assertNotEqual(self.parse('<div class="mv-ad-box">Original CTA</div>')['fingerprint'],self.parse('<div class="mv-ad-box">Changed CTA</div>')['fingerprint'])
 def test_protected_content_nested_in_verified_ad_rejected(self):
  for protected in ['<main>Answer</main>','<article>Answer</article>','<h1>Answer</h1>','<section id="reader-survey">2 responses</section>','<aside class="affiliate-card">Product</aside>','<span class="tested-badge">TESTED</span>','<span class="byline">Author</span>','<script type="application/ld+json">{"dateModified":"2026-10-29"}</script>']:
   with self.subTest(protected=protected),self.assertRaises(ValueError):self.parse('<div class="mv-ad-box" data-slotid="content_btf">'+protected+'</div>')
 def test_unclosed_ad_rejected(self):
  with self.assertRaises(ValueError):self.parse('<div class="mv-ad-box" data-slotid="content_btf">Ad')
 def test_complete_capture_required_without_optin(self):
  for ending in ['[Truncated]','']:
   with self.assertRaisesRegex(ValueError,'Incomplete full-page'):a.parse(self.core.split('</main>')[0]+ending,{'path':'/guide'},'https://example.com','https://example.com')
 def test_unknown_hidden_blank_iframe_still_bound(self):
  self.assertNotEqual(self.parse()['fingerprint'],self.parse('<iframe src="about:blank" width="0" height="0"></iframe>')['fingerprint'])
 def test_fixed_container_requires_verified_children(self):
  core=self.core.replace('<body>','<body class="mv-loaded">').replace('</body>','<div id="fixed_container_bottom"><p>First-party CTA</p></div></body>')
  with self.assertRaisesRegex(ValueError,'Unverified child'):self.parse(body=core)
 def test_void_ad_tag_self_closing(self):self.assertEqual(self.parse()['fingerprint'],self.parse('<div class="mv-ad-box" data-slotid="content_btf"><img src="https://ads.example/ad.jpg"/></div>')['fingerprint'])
 def test_boolean_empty_attributes_without_optin(self):self.assertFalse(self.parse('<div class></div>',route={'path':'/guide'})['failures'])
 def test_fake_closures_in_unclosed_comment_or_script_rejected(self):
  for opener in ['<!--','<script>']:
   with self.assertRaisesRegex(ValueError,'Incomplete full-page'):self.parse(body=self.core.replace('</main></body></html>',opener+'</body></html>'))

 def test_observed_tracking_frames_require_hidden_exact_identity(self):
  html='<iframe width="0" height="0" style="display:none;" src="https://ads.pubmatic.com/AdServer/js/user_sync.html?random=one"></iframe>';body=self.core.replace('<body>','<body class="mv-loaded">')
  self.assertEqual(self.parse(body=body)['fingerprint'],self.parse(html,body=body)['fingerprint'])
  self.assertNotEqual(self.parse(body=body)['fingerprint'],self.parse(html.replace('width="0"','width="300"').replace('height="0"','height="250"').replace('display:none;','display:block;'),body=body)['fingerprint'])
  self.assertNotEqual(self.parse(body=body)['fingerprint'],self.parse(html.replace('/AdServer/js/user_sync.html','/editorial.html'),body=body)['fingerprint'])
  self.assertNotEqual(self.parse()['fingerprint'],self.parse(html)['fingerprint'])
 def test_tracking_frame_visible_style_overrides_remain_bound(self):
  body=self.core.replace('<body>','<body class="mv-loaded">')
  for style in ['display:block;width:640px;height:480px','display:none;display:block;width:640px;height:480px']:
   html='<iframe width="0" height="0" style="'+style+'" src="https://ads.pubmatic.com/AdServer/js/user_sync.html"></iframe>'
   self.assertNotEqual(self.parse(body=body)['fingerprint'],self.parse(html,body=body)['fingerprint'])
 def test_percent_encoded_preview_origin_normalized(self):
  one=self.core.replace('{ad}','<iframe src="https://app.grow.me/iframe-login?callback=http%3A%2F%2Flocalhost%3A3000%2Fguide"></iframe>');two=one.replace('http%3A%2F%2Flocalhost%3A3000','https%3A%2F%2Fexample.com')
  a1=a.parse(one,self.route,'http://localhost:3000','https://example.com');a2=a.parse(two,self.route,'https://example.com','https://example.com');self.assertEqual(a1['fingerprint'],a2['fingerprint'])
  self.assertNotEqual(a1['fingerprint'],a.parse(two.replace('%2Fguide','%2Fdifferent'),self.route,'https://example.com','https://example.com')['fingerprint'])
 def test_safeframe_hidden_exact_identity_only(self):
  body=self.core.replace('<body>','<body class="mv-loaded">');frame='<iframe src="https://'+('a'*32)+'.safeframe.googlesyndication.com/safeframe/1-0-45/html/container.html" style="display:none"></iframe>'
  self.assertEqual(self.parse(body=body)['fingerprint'],self.parse(frame,body=body)['fingerprint'])
  for changed in [frame.replace('display:none','display:block'),frame.replace('display:none','display:none;display:block'),frame.replace('/html/container.html','/editorial.html'),frame.replace('.googlesyndication.com','.example.com')]:self.assertNotEqual(self.parse(body=body)['fingerprint'],self.parse(changed,body=body)['fingerprint'])
 def test_confiant_holder_only_vendor_root_and_noneditorial_children(self):
  body=self.core.replace('<body>','<body class="mv-loaded">');empty=body.replace('</body>','<div id="confiant_tag_holder" style="display:none"><script>vendor code</script></div></body>');self.assertEqual(self.parse(body=body)['fingerprint'],self.parse(body=empty)['fingerprint'])
  for content in ['<p>CTA</p>','<section id="reader-survey">2 responses</section>','<script type="application/ld+json">{}</script>','Unverified text']:
   with self.assertRaises(ValueError):self.parse(body=empty.replace('<script>vendor code</script>',content))
  self.assertNotEqual(self.parse(body=body)['fingerprint'],self.parse('<div id="confiant_tag_holder" style="display:none"></div>',body=body)['fingerprint'])
 def test_confiant_frame_identity_and_hidden_body_root_required(self):
  body=self.core.replace('<body>','<body class="mv-loaded">');frame='<iframe name="cnftComm" style="display:none;width:0px;height:0px"></iframe>';atroot=body.replace('</body>',frame+'</body>');self.assertEqual(self.parse(body=body)['fingerprint'],self.parse(body=atroot)['fingerprint'])
  self.assertNotEqual(self.parse(body=body)['fingerprint'],self.parse(frame,body=body)['fingerprint'])
  for change in [atroot.replace('display:none','display:block'),atroot.replace('name="cnftComm"','name="generic"'),atroot.replace('name="cnftComm"','name="cnftComm" src="/first-party"')]:self.assertNotEqual(self.parse(body=body)['fingerprint'],self.parse(body=change)['fingerprint'])
 def test_confiant_unknown_frame_and_unclosed_holder_rejected(self):
  body=self.core.replace('<body>','<body class="mv-loaded">')
  for holder in ['<div id="confiant_tag_holder" style="display:none"><iframe src="/firstparty" style="display:none"></iframe></div>','<div id="confiant_tag_holder" style="display:none">']:
   with self.assertRaises(ValueError):self.parse(body=body.replace('</body>',holder+'</body>'))
 def test_encoded_origin_prefix_lookalike_not_normalized(self):
  self.assertNotEqual(a.normalize('http%3A%2F%2Flocalhost%3A3000.evil%2Fguide','http://localhost:3000','https://example.com'),'https%3A%2F%2Fexample.com.evil%2Fguide')
 def test_check_recapture_falls_back_to_capture_local_on_dead_loopback(self):
  import sys, tempfile
  from pathlib import Path
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as td:
   tdp=Path(td);snap_path=tdp/'snap.json';rev_path=tdp/'rev.json'
   route_res=self.parse()
   route_res['htmlFile']='';route_res['textFile']=''
   manifest={'canonicalBase':'https://example.com','author':'writer-1','routes':[self.route]}
   snap={'capturedAt':'2026-11-12T00:00:00Z','baseUrl':'http://127.0.0.1:48435','domDir':None,'manifest':manifest,'routes':[route_res]}
   snap['snapshotSha256']=a.digest(snap)
   checks={k:{'status':'PASS','evidence':'Verified synthetic fixture check passes cleanly.'} for k in a.CHECKS}
   rev={'reviewer':'auditor-1','snapshotSha256':snap['snapshotSha256'],'routes':[{'path':'/guide','fingerprint':route_res['fingerprint'],'verdict':'PASS','checks':checks}]}
   a.save(str(snap_path),snap);a.save(str(rev_path),rev)
   fresh=dict(snap,baseUrl='http://127.0.0.1:51234')
   fresh.pop('snapshotSha256',None);fresh['snapshotSha256']=a.digest(fresh)
   with patch.object(a,'capture',side_effect=ValueError('dead prior container port')), \
        patch.object(a,'capture_local',return_value=fresh) as cap_local, \
        patch.object(Path,'is_file',autospec=True,side_effect=lambda p: False if p.name=='review-archive.py' else p.exists()), \
        patch.object(sys,'argv',['rendered-audit.py','check','--snapshot',str(snap_path),'--review',str(rev_path),'--recapture']):
    a.main()
    self.assertEqual(cap_local.call_count,1)
 def test_check_recapture_versions_output_when_prior_recapture_exists(self):
  import json, sys, tempfile
  from pathlib import Path
  from unittest.mock import MagicMock, patch
  with tempfile.TemporaryDirectory() as td:
   tdp=Path(td);snap_path=tdp/'snap.json';rev_path=tdp/'rev.json'
   route_res=self.parse()
   route_res['htmlFile']='';route_res['textFile']=''
   manifest={'canonicalBase':'https://example.com','author':'writer-1','routes':[self.route]}
   snap={'capturedAt':'2026-11-12T00:00:00Z','baseUrl':'http://127.0.0.1:48435','domDir':None,'manifest':manifest,'routes':[route_res]}
   snap['snapshotSha256']=a.digest(snap)
   checks={k:{'status':'PASS','evidence':'Verified synthetic fixture check passes cleanly.'} for k in a.CHECKS}
   rev={'reviewer':'auditor-1','snapshotSha256':snap['snapshotSha256'],'routes':[{'path':'/guide','fingerprint':route_res['fingerprint'],'verdict':'PASS','checks':checks}]}
   a.save(str(snap_path),snap);a.save(str(rev_path),rev)
   prior_json=snap_path.with_suffix('.recapture.json');prior_json.write_text('{"immutable":true}')
   prior_dir=snap_path.with_suffix('.recapture');prior_dir.mkdir()
   (snap_path.with_suffix('.recapture-v2.json')).write_text('{"immutable":true}')
   fresh=dict(snap,baseUrl='http://127.0.0.1:51234')
   fresh.pop('snapshotSha256',None);fresh['snapshotSha256']=a.digest(fresh)
   from types import SimpleNamespace
   calls=[]
   def _save_checked_pair(root, snapshot_file, review_file, fresh=False, recapture_path=None):
    calls.append(recapture_path)
   archive_mod=SimpleNamespace(save_checked_pair=_save_checked_pair)
   captured_outs=[]
   def fake_capture(man, base, out, dom_dir=None):
    captured_outs.append(out)
    return fresh
   with patch.object(a,'capture',side_effect=fake_capture), \
        patch('importlib.util.spec_from_file_location') as spec_fn, \
        patch('importlib.util.module_from_spec',return_value=archive_mod), \
        patch.object(Path,'is_file',autospec=True,side_effect=lambda p: True if p.name=='review-archive.py' else p.exists()), \
        patch.object(sys,'argv',['rendered-audit.py','check','--snapshot',str(snap_path),'--review',str(rev_path),'--recapture']):
    spec_fn.return_value=MagicMock(loader=MagicMock())
    a.main()
   expected_v3=str(snap_path.with_suffix('.recapture-v3.json'))
   self.assertEqual(captured_outs,[expected_v3])
   self.assertEqual(json.loads(prior_json.read_text()),{'immutable':True})
   self.assertEqual(calls,[Path(expected_v3)])
 def test_valid_snapshot_resolves_repo_root_and_durable_evidence_cache(self):
  import hashlib, os, tempfile
  from pathlib import Path
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as td, tempfile.TemporaryDirectory() as other_cwd:
   fake_root=Path(td);fake_tool=fake_root/'.claude/tools/rendered-audit.py'
   fake_tool.parent.mkdir(parents=True);fake_tool.write_text('# stub')
   html_bytes=self.core.replace('{ad}','').encode()
   html_sha=hashlib.sha256(html_bytes).hexdigest()
   rel_html='reports/mindmap-pass/snap/guide.html'
   (fake_root/rel_html).parent.mkdir(parents=True);(fake_root/rel_html).write_bytes(html_bytes)
   route_res=self.parse()
   route_res['htmlFile']=rel_html;route_res['htmlSha256']=html_sha;route_res['textFile']=''
   snap={'capturedAt':'2026-11-12T00:00:00Z','baseUrl':'https://example.com','manifest':{'canonicalBase':'https://example.com','author':'writer-1','routes':[self.route]},'routes':[route_res]}
   snap['snapshotSha256']=a.digest(snap)
   prev=os.getcwd()
   try:
    os.chdir(other_cwd)
    with patch.object(a,'__file__',str(fake_tool)):
     a.valid_snapshot(snap)
     (fake_root/rel_html).write_bytes(b'overwritten by later round')
     with self.assertRaisesRegex(ValueError,'Captured HTML changed'):a.valid_snapshot(snap)
     ev=fake_root/'reports/content-review-evidence'/(html_sha+'.html')
     ev.parent.mkdir(parents=True);ev.write_bytes(html_bytes)
     a.valid_snapshot(snap)
   finally:
    os.chdir(prev)
class VolatileRenderRegions(_UnconfiguredRootTestCase):
 RAIL='<section class="cr-card-section" aria-label="Latest related briefings" data-render-volatile="latest-briefings"><header class="cr-card-header"><h2 class="cr-card-title">Latest related briefings</h2></header><div class="cr-card-grid"><a class="cr-card" href="/briefing/{slug}"><span class="cr-card-eyebrow">POLICY</span><h3 class="cr-card-headline">{title}</h3><div class="cr-card-meta-rows"><span><strong>Nov 13, 2026</strong></span><br></div><span class="cr-card-cta">Read analysis</span></a></div><p class="cr-card-footer"><a href="/briefing"><strong>Browse all daily briefings</strong></a></p></section>'
 def setUp(self):
  super().setUp()
  self.route={'path':'/guide','volatileRenderRegions':['latest-briefings']}
  self.core=HTML.replace('</main>','{rail}<p>Closing reviewed paragraph</p></main>')
 def rail(self,slug='ai-bill-20261113-1',title='AI bill advances'):return self.RAIL.replace('{slug}',slug).replace('{title}',title)
 def parse(self,rail='',route=None,core=None):return a.parse((core or self.core).replace('{rail}',rail),route or self.route,'http://localhost:3000','https://example.com')
 def snap(self,rail='',route=None):
  route=route or self.route;m={'author':'writer','canonicalBase':'https://example.com','routes':[dict(route)]}
  s={'manifest':m,'routes':[self.parse(rail,route)],'baseUrl':'https://example.com','capturedAt':'2026-11-13T18:00:00+00:00'};s['snapshotSha256']=a.digest(s);return s
 def test_rolling_rail_absent_or_rotated_matches_only_with_opt_in(self):
  fp=self.parse()['fingerprint']
  self.assertEqual(fp,self.parse(self.rail())['fingerprint'])
  self.assertEqual(fp,self.parse(self.rail('eu-act-20261114-2','EU act delayed'))['fingerprint'])
  self.assertEqual(self.parse(self.rail())['volatileRegions'],[{'name':'latest-briefings','text':'Latest related briefings POLICY AI bill advances Nov 13, 2026 Read analysis Browse all daily briefings','links':['/briefing/ai-bill-20261113-1','/briefing']}])
  plain={'path':'/guide'}
  self.assertNotEqual(self.parse(route=plain)['fingerprint'],self.parse(self.rail(),route=plain)['fingerprint'])
  self.assertNotIn('volatileRegions',self.parse(self.rail(),route=plain))
 def test_marker_attribute_alone_never_changes_existing_fingerprints(self):
  plain={'path':'/guide'};unmarked=self.rail().replace(' data-render-volatile="latest-briefings"','')
  self.assertEqual(self.parse(unmarked,route=plain)['fingerprint'],self.parse(self.rail(),route=plain)['fingerprint'])
  self.assertNotEqual(self.parse()['fingerprint'],self.parse(unmarked)['fingerprint'])
 def test_reviewed_content_outside_region_remains_bound(self):
  for before,after in [('Closing reviewed paragraph','Changed claim'),('Model guide</h1>','Other guide</h1>'),('https://example.com/other','https://example.com/changed')]:
   self.assertNotEqual(self.parse(self.rail())['fingerprint'],self.parse(self.rail(),core=self.core.replace(before,after))['fingerprint'])
 def test_live_compare_accepts_rail_drift_and_binds_opt_in_to_review(self):
  approved=self.snap();live=self.snap(self.rail())
  review={'reviewer':'independent','snapshotSha256':approved['snapshotSha256'],'routes':[{'path':'/guide','fingerprint':approved['routes'][0]['fingerprint'],'verdict':'PASS','checks':{k:{'status':'PASS','evidence':'Fixture evidence for negative-path testing only.'} for k in a.CHECKS}}]}
  a.compare(approved,live,review)
  with self.assertRaisesRegex(ValueError,'manifest differs'):a.compare(approved,self.snap(self.rail(),{'path':'/guide'}),review)
 def test_manifest_accepts_only_known_region_lists(self):
  base={'author':'a','canonicalBase':'https://example.com'}
  a.validate_manifest({**base,'routes':[{'path':'/guide','volatileRenderRegions':['latest-briefings']}]})
  for value in ['latest-briefings',[],['reader-survey'],['latest-briefings','latest-briefings'],[['latest-briefings']],None]:
   with self.subTest(value=value),self.assertRaisesRegex(ValueError,'volatile render region'):a.validate_manifest({**base,'routes':[{'path':'/guide','volatileRenderRegions':value}]})
 def test_unlisted_region_name_and_non_section_root_stay_bound_or_fail(self):
  other=self.rail().replace('"latest-briefings"','"sidebar"')
  self.assertNotEqual(self.parse()['fingerprint'],self.parse(other)['fingerprint'])
  with self.assertRaisesRegex(ValueError,'root must be a <section>'):self.parse(self.rail().replace('<section ','<div ',1).replace('</section>','</div>'))
 def test_protected_unsupported_or_foreign_link_content_rejected(self):
  for inner in ['<h1>Answer</h1>','<main>Answer</main>','<article>Answer</article>','<script type="application/ld+json">{"dateModified":"2026-11-14"}</script>','<img src="/x.png">','<iframe src="https://ads.example"></iframe>','<form action="/x"></form>','<span class="tested-badge">TESTED</span>','<span class="byline">Author</span>','<div class="affiliate-card">Deal</div>','<a href="https://partner.example/deal">Deal</a>','<a href="/explainers/other">Other</a>','<a href="/briefing/../admin">x</a>','<a>no link</a>']:
   with self.subTest(inner=inner),self.assertRaises(ValueError):self.parse(self.rail().replace('</section>',inner+'</section>'))
 def test_unterminated_region_rejected(self):
  # Following page text is swallowed into the open region; either guard blocks.
  with self.assertRaisesRegex(ValueError,'Unterminated volatile render region|Visible text outside a link'):self.parse(self.rail().replace('</section>',''))
  with self.assertRaisesRegex(ValueError,'Unterminated volatile render region'):a.parse(HTML.replace('</main>',self.rail().replace('</section>','')+'</main>'),self.route,'http://localhost:3000','https://example.com')
 def test_forbidden_and_label_text_inside_region_fails_capture(self):
  route={**self.route,'forbiddenText':['Grok']}
  self.assertEqual(self.parse(self.rail(),route)['failures'],[])
  self.assertIn('Forbidden text in volatile region latest-briefings: Grok',self.parse(self.rail(title='Grok 5 ships'),route)['failures'])
  for title,label in [('Tested and reviewed by our lab','testing label'),('Best VPN (Tested 2026)','testing label'),('Deals via affiliate links','affiliate disclosure'),('Sponsored: AI pick','affiliate disclosure'),('Written by Jane Doe','byline')]:
   with self.subTest(title=title):self.assertIn('Unreviewed '+label+' in volatile region latest-briefings',self.parse(self.rail(title=title))['failures'])
  self.assertEqual(self.parse(self.rail(title='Lawmakers tested AI rules in court'))['failures'],[])
 def test_one_region_per_name_per_route(self):
  with self.assertRaisesRegex(ValueError,'Duplicate volatile render region'):self.parse(self.rail()+self.rail('other-20261113-2'))
 def test_visible_text_only_in_links_or_region_heading(self):
  self.parse(self.rail().replace('</h2>','</h2><span class="cr-card-meta">Updated daily</span>'))
  for extra in ['<p class="cr-card-intro">Unreviewed claim</p>','<div>Loose text</div>','<span>Stray</span>','Bare text']:
   with self.subTest(extra=extra),self.assertRaisesRegex(ValueError,'Visible text outside a link'):self.parse(self.rail().replace('</header>','</header>'+extra))
  with self.assertRaisesRegex(ValueError,'Visible text outside a link'):self.parse(self.rail().replace('<h2 class="cr-card-title">','<h2 class="cr-card-title"><div>x</div>'))


class RelatedCardsLiveCompareTests(_UnconfiguredRootTestCase):
 APPROVED_REL = (
  '<div class="Pillar_pillar__related-wrap__qbcVo">'
  '<div class="RelatedResources_related__t0w8B">'
  '<h3 class="RelatedResources_related__title__eq30W">Related Resources</h3>'
  '<div class="RelatedResources_related__grid__Pt53_">'
  '<a class="RelatedResources_related__card__uJcZ0" href="/guides/email-tools">'
  '<span class="RelatedResources_related__card-category__WY8_n">Guide</span>'
  '<h4 class="RelatedResources_related__card-title__YuLza">Best Email Tools</h4>'
  '<p class="RelatedResources_related__card-desc__SsbMI">Reviewed comparison of email tools.</p>'
  '</a></div></div></div>'
 )
 LIVE_REL = (
  '<div class="Pillar_pillar__related-wrap__qbcVo">'
  '<div class="RelatedResources_related__t0w8B">'
  '<h3 class="RelatedResources_related__title__eq30W">Related Resources</h3>'
  '<div class="RelatedResources_related__grid__Pt53_">'
  '<a class="RelatedResources_related__card__uJcZ0" href="/guides/email-tools">'
  '<span class="RelatedResources_related__card-category__WY8_n">Guide</span>'
  '<h4 class="RelatedResources_related__card-title__YuLza">Best Email Tools</h4>'
  '<p class="RelatedResources_related__card-desc__SsbMI">Reviewed comparison of email tools.</p>'
  '</a>'
  '<a class="RelatedResources_related__card__uJcZ0 RelatedResources_related__card--hidden__x1" href="/guides/how-ai-email-automation-works">'
  '<span class="RelatedResources_related__card-category__WY8_n">Guide</span>'
  '<h4 class="RelatedResources_related__card-title__YuLza">How AI Email Automation Works</h4>'
  '<p class="RelatedResources_related__card-desc__SsbMI">Concurrent routine sibling card.</p>'
  '</a></div>'
  '<button class="RelatedResources_related__more-btn__z9" type="button">See 1 more</button>'
  '</div></div>'
 )

 def _build_snap(self, td, name, html_str, route=None):
  import hashlib
  from pathlib import Path
  route = route or {'path': '/guide', 'forbiddenText': ['BannedVendor']}
  res = a.parse(html_str, route, 'https://example.com', 'https://example.com')
  html_path = Path(td) / f'{name}.html'
  html_path.write_text(html_str)
  res['htmlFile'] = str(html_path)
  res['htmlSha256'] = hashlib.sha256(html_str.encode()).hexdigest()
  res['textFile'] = ''
  snap = {
   'capturedAt': '2026-11-13T19:00:00+00:00',
   'baseUrl': 'https://example.com',
   'manifest': {'author': 'writer', 'canonicalBase': 'https://example.com', 'routes': [dict(route)]},
   'routes': [res],
  }
  snap['snapshotSha256'] = a.digest(snap)
  return snap

 def test_related_cards_addition_passes_live_compare_while_preserving_audit_fingerprints(self):
  import tempfile
  with tempfile.TemporaryDirectory() as td:
   approved_html = HTML.replace('</main>', '</main>' + self.APPROVED_REL)
   live_html = HTML.replace('</main>', '</main>' + self.LIVE_REL)
   approved = self._build_snap(td, 'approved', approved_html)
   live = self._build_snap(td, 'live', live_html)
   # Audit fingerprints remain 100% distinct (parse() is completely unchanged!)
   self.assertNotEqual(approved['routes'][0]['fingerprint'], live['routes'][0]['fingerprint'])
   review = {
    'reviewer': 'independent-auditor',
    'snapshotSha256': approved['snapshotSha256'],
    'routes': [{
     'path': '/guide',
     'fingerprint': approved['routes'][0]['fingerprint'],
     'verdict': 'PASS',
     'checks': {k: {'status': 'PASS', 'evidence': 'Verified full-page audit evidence.'} for k in a.CHECKS},
    }],
   }
   # Live compare succeeds because 100% of main editorial content, metadata, H1, and schema match!
   a.compare(approved, live, review)

   # Any 1-word edit in <main>, <h1>, <title>, or external/forbidden/loose text inside RelatedResources MUST fail!
   edited_main = self._build_snap(td, 'live_edit_main', live_html.replace('Model guide</h1>', 'Altered guide</h1>'))
   with self.assertRaisesRegex(ValueError, 'Rendered content differs'):
    a.compare(approved, edited_main, review)

   ext_link_rel = self.LIVE_REL.replace('href="/guides/how-ai-email-automation-works"', 'href="https://affiliate.example/deal"')
   live_ext = self._build_snap(td, 'live_ext', HTML.replace('</main>', '</main>' + ext_link_rel))
   with self.assertRaisesRegex(ValueError, 'Rendered content differs'):
    a.compare(approved, live_ext, review)

   loose_prose_rel = self.LIVE_REL.replace('</h3>', '</h3><p>Unreviewed prose paragraph outside link</p>')
   live_loose = self._build_snap(td, 'live_loose', HTML.replace('</main>', '</main>' + loose_prose_rel))
   with self.assertRaisesRegex(ValueError, 'Rendered content differs'):
    a.compare(approved, live_loose, review)

   banned_rel = self.LIVE_REL.replace('Concurrent routine sibling card.', 'Includes BannedVendor pitch.')
   live_banned = self._build_snap(td, 'live_banned', HTML.replace('</main>', '</main>' + banned_rel))
   with self.assertRaisesRegex(ValueError, 'Forbidden text: BannedVendor|Rendered content differs'):
    a.compare(approved, live_banned, review)

   tested_claim_rel = self.LIVE_REL.replace('Concurrent routine sibling card.', 'Tested and reviewed by our lab.')
   live_tested_claim = self._build_snap(td, 'live_tested_claim', HTML.replace('</main>', '</main>' + tested_claim_rel))
   with self.assertRaisesRegex(ValueError, 'Rendered content differs'):
    a.compare(approved, live_tested_claim, review)

 def test_read_next_card_order_normalization_passes_live_compare_with_identical_multiset(self):
  import tempfile
  card_a = '<article class="card"> <h3><a class="card__link" href="/gear/best-car-seat-for-newborn/">Best Car Seat for Newborn Buyers</a></h3> <p>Pick an infant seat that fits the vehicle cabin.</p> </article>'
  card_b = '<article class="card"> <h3><a class="card__link" href="/gear/best-stroller/">The Best Stroller for Your Daily Routine</a></h3> <p>Match your walking paths and trunk space.</p> </article>'
  card_c = '<article class="card"> <h3><a class="card__link" href="/gear/best-travel-stroller/">The Best Travel Stroller for Family Trips</a></h3> <p>A compact folding buggy simplifies flights.</p> </article>'
  wrap = '<section class="section section--band"> <div class="wrap"> <h2 class="section__lead">Read next</h2> <div class="cards"> {cards} </div> <p class="section__tail"><a href="/gear/">All baby gear reviews</a></p> </div> </section>'
  with tempfile.TemporaryDirectory() as td:
   approved_html = HTML.replace('</main>', '</main>' + wrap.format(cards=card_a + card_c + card_b))
   live_html = HTML.replace('</main>', '</main>' + wrap.format(cards=card_a + card_b + card_c))
   approved = self._build_snap(td, 'rn_approved', approved_html)
   live = self._build_snap(td, 'rn_live', live_html)
   self.assertNotEqual(approved['routes'][0]['fingerprint'], live['routes'][0]['fingerprint'])
   review = {
    'reviewer': 'independent-auditor',
    'snapshotSha256': approved['snapshotSha256'],
    'routes': [{
     'path': '/guide',
     'fingerprint': approved['routes'][0]['fingerprint'],
     'verdict': 'PASS',
     'checks': {k: {'status': 'PASS', 'evidence': 'Verified full-page audit evidence.'} for k in a.CHECKS},
    }],
   }
   a.compare(approved, live, review)

   # Different card copy or external link inside Read next must fail
   diff_card = card_b.replace('trunk space.', 'changed copy.')
   live_diff = self._build_snap(td, 'rn_diff', HTML.replace('</main>', '</main>' + wrap.format(cards=card_a + diff_card + card_c)))
   with self.assertRaisesRegex(ValueError, 'Rendered content differs'):
    a.compare(approved, live_diff, review)

   ext_card_a = card_a.replace('href="/gear/best-car-seat-for-newborn/"', 'href="https://partner.example/seat"')
   approved_ext = self._build_snap(td, 'rn_app_ext', HTML.replace('</main>', '</main>' + wrap.format(cards=ext_card_a + card_c + card_b)))
   live_ext = self._build_snap(td, 'rn_live_ext', HTML.replace('</main>', '</main>' + wrap.format(cards=ext_card_a + card_b + card_c)))
   rev_ext = dict(review, snapshotSha256=approved_ext['snapshotSha256'], routes=[dict(review['routes'][0], fingerprint=approved_ext['routes'][0]['fingerprint'])])
   with self.assertRaisesRegex(ValueError, 'Rendered content differs'):
    a.compare(approved_ext, live_ext, rev_ext)

 def test_detect_rendered_canonical_base_prefers_actual_layout_origin_and_ignores_unrelated_urls(self):
  import json, tempfile
  from pathlib import Path
  with tempfile.TemporaryDirectory() as td:
   root = Path(td)
   (root / '.claude').mkdir()
   (root / '.claude/workflow-policy.local.json').write_text(json.dumps({'canonicalBase': 'https://layer3labs.io'}))
   (root / '.claude/content-review-policy.json').write_text(json.dumps({'canonicalHosts': ['layer3labs.io', 'www.layer3labs.io']}))
   (root / 'src/layouts').mkdir(parents=True)
   (root / 'src/layouts/index.tsx').write_text(
    "const THIRD_PARTY = 'https://schema.org';\nconst BASE_URL = 'https://www.layer3labs.io';\n"
   )
   (root / 'approval.json').write_text(json.dumps({
    'jobId': 'j-canon',
    'actions': [{'id': 'A1', 'bucket': 'create new content', 'target': '/guides/chatgpt-vbp'}],
   }))
   m = a.init_manifest(str(root / 'approval.json'), 'writer-1', str(root / 'capture-manifest.json'), root=root)
   self.assertEqual(m['canonicalBase'], 'https://www.layer3labs.io')

   # When another repo's footer links to layer3labs.io, known_apexes restricts detection to that repo's own domain
   root2 = Path(td) / 'humidor'
   (root2 / '.claude').mkdir(parents=True)
   (root2 / '.claude/content-review-policy.json').write_text(json.dumps({'canonicalHosts': ['humidorist.com', 'www.humidorist.com']}))
   (root2 / 'src/components').mkdir(parents=True)
   (root2 / 'src/components/Layout.tsx').write_text("const AGENCY = 'https://www.layer3labs.io';\n")
   (root2 / 'public').mkdir()
   (root2 / 'public/sitemap.xml').write_text('<url><loc>https://humidorist.com/guides/cedar</loc></url>')
   self.assertEqual(a.detect_rendered_canonical_base(root2), 'https://humidorist.com')

 def test_capture_local_rejects_existing_immutable_output_before_build(self):
  import json, tempfile
  from pathlib import Path
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as td:
   root = Path(td)
   m_path = root / 'capture-manifest.json'
   m_path.write_text(json.dumps({
    'workflowKind': 'mindmap-pass',
    'author': 'writer-1',
    'canonicalBase': 'https://example.com',
    'routes': [{'path': '/guide', 'claimCategories': ['ordinary']}],
   }))
   out_snap = root / 'snapshot-v1.json'
   out_snap.write_text('{}')
   with patch.object(a.subprocess, 'run') as mock_run:
    with self.assertRaisesRegex(ValueError, 'Capture output is immutable'):
     a.capture_local(str(m_path), 'run-imm-1', str(out_snap), build=True, root=root)
    mock_run.assert_not_called()

 def test_record_pairs_retries_with_cache_bust_on_cdn_lag_and_fails_closed(self):
  import json, os, tempfile
  from pathlib import Path
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as td:
   root = Path(td)
   approved = {'manifest': {'canonicalBase': 'https://example.com', 'routes': [{'path': '/guide'}]}, 'routes': [{'path': '/guide'}]}
   (root / 'approved.json').write_text(json.dumps(approved))
   (root / 'review.json').write_text(json.dumps({'routes': [{'path': '/guide', 'verdict': 'PASS'}]}))
   (root / 'handoff.json').write_text(json.dumps({'canonicalBase': 'https://example.com', 'snapshot': {'path': 'approved.json'}, 'review': {'path': 'review.json'}}))
   (root / 'host.json').write_text(json.dumps({'status': 'live', 'commit': 'a'*40, 'evidenceUrl': 'https://example.com/.well-known/d.json', 'verifiedAt': '2026-11-23T09:00:00Z'}))
   cap_calls = []
   def fake_capture(manifest, base, out, dom_dir=None, comparison_only=False, cache_bust=False):
    cap_calls.append(cache_bust)
    return {'manifest': manifest, 'baseUrl': base, 'routes': [{'path': '/guide'}]}
   rec_calls = [0]
   def fake_record(live, app, rev, commit, host, ledger):
    rec_calls[0] += 1
    if rec_calls[0] == 1:
     raise ValueError("Rendered content differs: ['/guide']")
    return 1
   with patch.dict(os.environ, {'RENDERED_AUDIT_CDN_RETRY_DELAYS': '0,0'}), \
        patch.object(a, 'capture', side_effect=fake_capture), \
        patch.object(a, 'valid_snapshot'), \
        patch.object(a, 'record', side_effect=fake_record):
    res = a.record_pairs(str(root / 'handoff.json'), 'https://example.com', str(root / 'live'), 'a'*40, str(root / 'host.json'), str(root / 'ledger.jsonl'), root=root)
   self.assertEqual(res['status'], 'PASS')
   self.assertEqual(cap_calls, [False, True])
   # Still fails closed if mismatch persists after all retries
   cap_calls.clear()
   with patch.dict(os.environ, {'RENDERED_AUDIT_CDN_RETRY_DELAYS': '0,0'}), \
        patch.object(a, 'capture', side_effect=fake_capture), \
        patch.object(a, 'valid_snapshot'), \
        patch.object(a, 'record', side_effect=ValueError("Rendered content differs: ['/guide']")):
    with self.assertRaisesRegex(ValueError, 'Rendered content differs'):
     a.record_pairs(str(root / 'handoff.json'), 'https://example.com', str(root / 'live2'), 'a'*40, str(root / 'host.json'), str(root / 'ledger.jsonl'), root=root)
   self.assertEqual(cap_calls, [False, True, True])

 def test_publication_semantic_normalizes_schema_subsecond_iso_dates(self):
  base = {
   'status': 200, 'canonical': 'https://example.com/guide', 'title': 'Guide', 'h1': 'Guide', 'text': 'Body text',
   'schema': [{
    '@type': 'Article',
    'datePublished': '2026-11-25T18:05:12.482Z',
    'dateModified': '2026-11-25T18:05:12.901Z',
    '@graph': [{'@type': 'WebPage', 'dateModified': '2026-11-25T18:05:12.123+00:00'}],
   }],
  }
  live = {
   **base,
   'schema': [{
    '@type': 'Article',
    'datePublished': '2026-11-25T18:05:12.111Z',
    'dateModified': '2026-11-25T18:05:13.901Z',
    '@graph': [{'@type': 'WebPage', 'dateModified': '2026-11-25T18:05:12+00:00'}],
   }],
  }
  norm_base = a.publication_semantic(base)
  norm_live = a.publication_semantic(live)
  self.assertEqual(norm_base['schema'][0]['datePublished'], norm_live['schema'][0]['datePublished'])
  self.assertEqual(norm_base['schema'][0]['@graph'][0]['dateModified'], norm_live['schema'][0]['@graph'][0]['dateModified'])
  self.assertNotEqual(norm_base['schema'][0]['dateModified'], norm_live['schema'][0]['dateModified'])

 def test_capture_cli_accepts_cache_bust_flag(self):
  import json, tempfile
  from pathlib import Path
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as td:
   root = Path(td)
   m_path = root / 'manifest.json'
   m_path.write_text(json.dumps({
    'workflowKind': 'mindmap-pass',
    'author': 'writer-1',
    'canonicalBase': 'https://example.com',
    'routes': [{'path': '/guide', 'claimCategories': ['ordinary']}],
   }))
   out_path = root / 'live.json'
   called = []
   def fake_capture(manifest, base, out, dom_dir=None, comparison_only=False, cache_bust=False):
    called.append((base, cache_bust))
    return {'manifest': manifest, 'baseUrl': base, 'routes': [{'path': '/guide'}]}
   with patch.object(a, 'capture', side_effect=fake_capture), patch.object(a, 'valid_snapshot'):
    a.main(['capture', '--manifest', str(m_path), '--base-url', 'https://example.com', '--out', str(out_path), '--cache-bust'])
   self.assertEqual(called, [('https://example.com', True)])

 def test_related_reading_inline_styled_card_swap_passes_compare(self):
  import tempfile
  card_a = '<li style="padding:8px;"><a href="/labs/lipid-panel">Lipid Panel</a><p>Normal adult values.</p></li>'
  card_b = '<li style="padding:8px;"><a href="/labs/calcium-score">Calcium Score</a><p>Coronary scan guide.</p></li>'
  card_c = '<li style="padding:8px;"><a href="/labs/ccta-scan">CCTA Scan</a><p>Coronary CT angiography.</p></li>'
  wrap = '<section style="margin:40px 0;"><h2>Related Reading</h2><p><a href="/lab-testing">Back</a></p><ul>{cards}</ul></section>'
  with tempfile.TemporaryDirectory() as td:
   approved = self._build_snap(td, 'rel_app', HTML.replace('</main>', '</main>' + wrap.format(cards=card_a + card_b)))
   live = self._build_snap(td, 'rel_live', HTML.replace('</main>', '</main>' + wrap.format(cards=card_a + card_c)))
   review = {
    'reviewer': 'independent-auditor',
    'snapshotSha256': approved['snapshotSha256'],
    'routes': [{
     'path': '/guide',
     'fingerprint': approved['routes'][0]['fingerprint'],
     'verdict': 'PASS',
     'checks': {k: {'status': 'PASS', 'evidence': 'Verified full-page audit evidence.'} for k in a.CHECKS},
    }],
   }
   a.compare(approved, live, review)
   ext_card = '<li style="padding:8px;"><a href="https://partner.example/ccta">CCTA Scan</a><p>Sponsor pitch.</p></li>'
   live_ext = self._build_snap(td, 'rel_ext', HTML.replace('</main>', '</main>' + wrap.format(cards=card_a + ext_card)))
   with self.assertRaisesRegex(ValueError, 'Rendered content differs'):
    a.compare(approved, live_ext, review)

 def test_site_footer_link_map_swap_passes_compare_but_body_change_still_fails(self):
  import tempfile
  foot = '<footer class="ft"><nav class="ft__map"><h2><a href="/how-to-read/">How to read</a></h2><ul>{items}<li><a class="ft__all" href="/how-to-read/">All &rarr;</a></li></ul></nav><p>Book links may earn us a commission.</p></footer>'
  li_a = '<li><a href="/how-to-read/kindle-unlimited-audiobooks/">Does Kindle Unlimited Have Audiobooks?</a></li>'
  li_b = '<li><a href="/how-to-read/deepstash-review/">Deepstash Review: Free vs Pro</a></li>'
  li_ext = '<li><a href="https://partner.example/x">Partner deal</a></li>'
  with tempfile.TemporaryDirectory() as td:
   approved = self._build_snap(td, 'ft_app', HTML.replace('</main>', '</main>' + foot.format(items=li_a)))
   live = self._build_snap(td, 'ft_live', HTML.replace('</main>', '</main>' + foot.format(items=li_b)))
   review = {
    'reviewer': 'independent-auditor',
    'snapshotSha256': approved['snapshotSha256'],
    'routes': [{
     'path': '/guide',
     'fingerprint': approved['routes'][0]['fingerprint'],
     'verdict': 'PASS',
     'checks': {k: {'status': 'PASS', 'evidence': 'Verified full-page audit evidence.'} for k in a.CHECKS},
    }],
   }
   a.compare(approved, live, review)
   live_ext = self._build_snap(td, 'ft_ext', HTML.replace('</main>', '</main>' + foot.format(items=li_ext)))
   with self.assertRaisesRegex(ValueError, 'Rendered content differs'):
    a.compare(approved, live_ext, review)
   live_text = self._build_snap(td, 'ft_txt', HTML.replace('</main>', '</main>' + foot.format(items=li_b).replace('earn us a commission', 'earn us money')))
   with self.assertRaisesRegex(ValueError, 'Rendered content differs'):
    a.compare(approved, live_text, review)

 def test_local_extension_hook_allows_site_specific_page_container(self):
  import importlib.util, shutil, tempfile
  from pathlib import Path
  with tempfile.TemporaryDirectory() as td:
   root = Path(td)
   tools = root / '.claude/tools'
   tools.mkdir(parents=True)
   shutil.copy2(Path(__file__).with_name('rendered-audit.py'), tools / 'rendered-audit.py')
   (tools / 'rendered-audit.local.py').write_text(
    'def configure(mod):\n'
    ' Base = mod.Page\n'
    ' class LocalPage(Base):\n'
    '  def __init__(self, *args, **kwargs):\n'
    '   super().__init__(*args, **kwargs)\n'
    '   self.local_depth = None\n'
    '  def handle_starttag(self, tag, attrs):\n'
    '   super().handle_starttag(tag, attrs)\n'
    '   if tag == "div" and dict(attrs).get("data-elementor-type") == "single-post":\n'
    '    self.local_depth = len(self.stack)\n'
    '    self.article += 1\n'
    '  def handle_data(self, data):\n'
    '   super().handle_data(data)\n'
    '   if self.local_depth is not None and len(self.stack) >= self.local_depth and not any(t in self.stack for t in ["head","script","style","noscript","main","article"]):\n'
    '    self.article_text.append(data)\n'
    '  def handle_endtag(self, tag):\n'
    '   super().handle_endtag(tag)\n'
    '   if self.local_depth is not None and len(self.stack) < self.local_depth:\n'
    '    self.local_depth = None\n'
    ' mod.Page = LocalPage\n'
   )
   spec = importlib.util.spec_from_file_location('rendered_audit_with_local', tools / 'rendered-audit.py')
   mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
   elementor_html = HTML.replace('<main>', '<div data-elementor-type="single-post">').replace('</main>', '</div>')
   res = mod.parse(elementor_html, {'path': '/guide'}, 'https://example.com', 'https://example.com')
   self.assertEqual(res['failures'], [])
   bad = mod.parse(elementor_html.replace('<h1>Model guide</h1>', ''), {'path': '/guide'}, 'https://example.com', 'https://example.com')
   self.assertIn('Missing complete article/main content or H1; app shells cannot pass', bad['failures'])

 def test_compare_reports_differing_semantic_fields(self):
  import tempfile
  with tempfile.TemporaryDirectory() as td:
   approved = self._build_snap(td, 'cmp_a', HTML)
   live = self._build_snap(td, 'cmp_b', HTML.replace('"dateModified":"2026-10-27"', '"dateModified":"2026-10-28"'))
   rev = {
    'reviewer': 'independent-reviewer',
    'snapshotSha256': approved['snapshotSha256'],
    'routes': [{
     'path': '/guide',
     'fingerprint': approved['routes'][0]['fingerprint'],
     'verdict': 'PASS',
     'checks': {k: {'status': 'PASS', 'evidence': 'Verified full-page audit evidence.'} for k in a.CHECKS},
    }],
   }
   with self.assertRaisesRegex(ValueError, r"Rendered content differs: \['/guide'\] \[/guide: schema\]"):
    a.compare(approved, live, rev)


 def test_filter_rework_routes_resolves_apex_and_admission_journal_alias(self):
  import hashlib, importlib.util, shutil, subprocess, tempfile
  from pathlib import Path
  with tempfile.TemporaryDirectory() as td:
   root = Path(td).resolve()
   subprocess.run(['git', 'init', '-q'], cwd=root, check=True)
   tools = root / '.claude/tools'
   tools.mkdir(parents=True)
   for fn in ('rendered-audit.py', 'content-review-policy.py'):
    shutil.copy2(Path(__file__).with_name(fn), tools / fn)
   pol_cfg = {
    'version': 'risk-review-budget-2026-11-08.1',
    'siteId': 'jht243/chalkbox',
    'defaultProfile': 'light',
    'minimumProfile': 'light',
    'roundLimits': {'light': 1, 'standard': 2, 'high': 3},
    'releaseAtAuditLimit': True,
    'canonicalHosts': ['chalkbox.org', 'www.chalkbox.org'],
   }
   (root / '.claude/content-review-policy.json').write_text(json.dumps(pol_cfg))
   spec_p = importlib.util.spec_from_file_location('crp_alias_test', tools / 'content-review-policy.py')
   pol = importlib.util.module_from_spec(spec_p); spec_p.loader.exec_module(pol)
   spec_r = importlib.util.spec_from_file_location('ra_alias_test', tools / 'rendered-audit.py')
   ra = importlib.util.module_from_spec(spec_r); spec_r.loader.exec_module(ra)
   adm_dir = root / 'reports/run/audit/admissions'
   adm_dir.mkdir(parents=True)
   adm_obj = {'identity': {'canonicalBase': 'https://chalkbox.org', 'route': '/guides/what-is-curipod'}}
   adm_path = adm_dir / 'admission-1.json'
   adm_path.write_text(json.dumps(adm_obj))
   rev_path = root / 'reports/run/audit/review.json'
   rev_obj = {
    'jobId': 'keyword-gap-2026-12-13',
    'routes': [{
     'path': '/guides/what-is-curipod/',
     'verdict': 'FAIL',
     'reviewProfile': 'light',
     'reviewBudget': {'path': 'reports/run/audit/admissions/admission-1.json', 'sha256': hashlib.sha256(adm_path.read_bytes()).hexdigest()},
    }],
   }
   rev_path.write_text(json.dumps(rev_obj))
   with pol.Journal(root, 'https://chalkbox.org', '/guides/what-is-curipod') as j:
    adm_ref = pol.freeze(root, adm_path, j.path.parent)
    rep_ref = pol.freeze(root, rev_path, j.path.parent)
    j.append('begin', {'cycleId': 'cyc-1', 'jobId': 'keyword-gap-2026-12-13', 'profile': 'high', 'maximumRounds': 2})
    j.append('reserve', {'number': 1, 'admission': adm_ref, 'fingerprint': 'fp1', 'reviewer': 'audit-keyword-gap'})
    j.append('record', {'number': 1, 'admission': adm_ref, 'report': rep_ref, 'reportObjectSha256': pol.digest(rev_obj), 'profile': 'light', 'maximumRounds': 1, 'verdict': 'FAIL', 'fingerprint': 'fp1'})
   with self.assertRaisesRegex(ValueError, r'No rework-eligible FAIL routes'):
    ra._filter_rework_routes(root, ['/guides/what-is-curipod/'], str(rev_path), 'https://www.chalkbox.org')


if __name__=='__main__': unittest.main()

