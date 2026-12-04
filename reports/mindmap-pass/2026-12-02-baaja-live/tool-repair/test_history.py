import sys
sys.dont_write_bytecode=True
import importlib.util,json,unittest,copy
from pathlib import Path
from unittest.mock import patch
spec=importlib.util.spec_from_file_location('repair',Path(__file__).with_name('content-review-policy.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
ROOT=Path('/tmp/baaja-live-other/modernwallet').resolve()
RUN=ROOT/'reports/mindmap-pass/2026-12-02-baaja-live'
H=json.loads((RUN/'handoff-audit-v3.json').read_text())
S=json.loads((RUN/'snapshot-v3.json').read_text())
def bound(name):
 return next({'path':x['path'],'sha256':x['sha256']} for x in H['candidates']+H['sources'] if Path(x.get('originPath',x['path'])).name==name)
def row():
 return {'path':'/guides/baaja-battery-payback/','historicalSourceHistory':{'articleId':'32','handoff':m.reference(ROOT,RUN/'handoff-audit-v3.json'),'currentSource':bound('32-baaja-battery-payback.md'),'reviews':[bound('review-round1.json'),bound('cross-review-home-energy.json')],'mappingEvidence':'The retained article 32 is the exact Markdown source converted into the battery payback route. Initial and expanded independent reports retain their original hashes, findings and source-only verdicts.'}}
class HistoryTests(unittest.TestCase):
 def test_real_reports_count_without_rendered_verdict(self):
  result=m.source_history(ROOT,S,row());self.assertEqual(result['rounds'],2);self.assertEqual(len(result['references']),4)
 def test_absent_history_is_zero(self):self.assertEqual(m.source_history(ROOT,S,{}),{'rounds':0,'references':[]})
 def test_wrong_article_rejected(self):
  r=row();r['historicalSourceHistory']['articleId']='52'
  with self.assertRaisesRegex(ValueError,'identity changed'):m.source_history(ROOT,S,r)
 def test_wrong_route_rejected(self):
  r=row();r['path']='/fake/'
  with self.assertRaisesRegex(ValueError,'same canonical job'):m.source_history(ROOT,S,r)
 def test_wrong_job_rejected(self):
  s=copy.deepcopy(S);s['manifest']['jobId']='different'
  with self.assertRaisesRegex(ValueError,'same canonical job'):m.source_history(ROOT,s,row())
 def test_duplicate_reports_rejected(self):
  r=row();r['historicalSourceHistory']['reviews']=[bound('review-round1.json')]*2
  with self.assertRaisesRegex(ValueError,'cannot consume budget twice'):m.source_history(ROOT,S,r)
 def test_reserialized_duplicate_rejected(self):
  original=json.loads(m.artifact(ROOT,bound('review-round1.json')).read_text());real=m.read
  with patch.object(m,'read',side_effect=lambda p: original if Path(p).name=='cross-review-home-energy.json' else real(p)):
   with self.assertRaisesRegex(ValueError,'cannot consume budget twice'):m.source_history(ROOT,S,row())
 def test_changed_hash_rejected(self):
  r=row();r['historicalSourceHistory']['reviews'][0]['sha256']='0'*64
  with self.assertRaisesRegex(ValueError,'retained in the canonical handoff'):m.source_history(ROOT,S,r)
 def test_independence_required(self):
  s=copy.deepcopy(S);s['manifest']['author']='/root/review_articles'
  with self.assertRaisesRegex(ValueError,'independent'):m.source_history(ROOT,s,row())
 def test_no_body_read_cannot_count(self):
  real=m.read
  def changed(p):
   v=real(p)
   if Path(p).name=='review-round1.json':
    v=copy.deepcopy(v);next(x for x in v['articles'] if x['id']=='32')['body_read']=False
   return v
  with patch.object(m,'read',side_effect=changed):
   with self.assertRaisesRegex(ValueError,'real source review'):m.source_history(ROOT,S,row())
 def test_effective_count_keeps_native_number(self):
  item={'number':1,'sourceHistoryRounds':2,'status':'complete','verdict':'FAIL'}
  self.assertEqual(m.effective_round(item),3);self.assertEqual(item['number'],1)
  self.assertTrue(m.exhausted({'rounds':[item],'maximumRounds':3,'profile':'high'}))
 def test_liability_still_blocks(self):
  item={'number':1,'sourceHistoryRounds':2,'status':'complete','verdict':'FAIL','liabilityBlock':True}
  self.assertFalse(m.exhausted({'rounds':[item],'maximumRounds':3,'profile':'high'}))
  self.assertEqual(m._route_disposition('FAIL',True,True,3,3),'blocked-liability')
 def test_disabled_release_preserved(self):self.assertEqual(m._route_disposition('FAIL',False,False,3,3),'blocked-audit-limit')
 def test_actual_cap_releases(self):self.assertEqual(m._route_disposition('FAIL',False,True,3,3),'publish-at-audit-limit')
if __name__=='__main__':unittest.main()
