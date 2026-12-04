import importlib.util,json,hashlib,tempfile,subprocess,shutil,copy,unittest
from pathlib import Path
from unittest.mock import patch
HERE=Path(__file__).parent
spec=importlib.util.spec_from_file_location('independent_history_policy',HERE/'content-review-policy.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
ACTUAL=Path('/tmp/baaja-live-other/modernwallet').resolve()
RUN=ACTUAL/'reports/mindmap-pass/2026-12-02-baaja-live'
review=json.loads((RUN/'audit/review.json').read_text())
handoff=json.loads((RUN/'handoff-audit-v3.json').read_text())
snapshot=json.loads((RUN/'snapshot-v3.json').read_text())
route='/guides/baaja-battery-payback/'
native=next(v for v in review['routes'] if v['path']==route)
admission=json.loads(m.artifact(ACTUAL,native['reviewBudget']).read_text())
def bound(name):
 return next({'path':x['path'],'sha256':x['sha256']} for x in handoff['candidates']+handoff['sources'] if Path(x.get('originPath',x['path'])).name==name)
def receipt():
 return {'schemaVersion':1,'reviewer':review['reviewer'],'snapshotSha256':snapshot['snapshotSha256'],'jobId':admission['jobId'],'review':m.reference(ACTUAL,RUN/'audit/review.json'),'routes':[{'path':route,'historicalSourceHistory':{'articleId':'32','handoff':m.reference(ACTUAL,RUN/'handoff-audit-v3.json'),'currentSource':bound('32-baaja-battery-payback.md'),'reviews':[bound('review-round1.json'),bound('cross-review-home-energy.json')],'mappingEvidence':'The actual retained article 32 Markdown source is converted into this exact native battery-payback route, retaining the independently reviewed source facts and the original source-review record identities and findings.'}}]}
def original_events():
 key=m.digest(admission['identity'])
 return [json.loads(line) for line in (ACTUAL/'reports/content-review-journals'/f'{key}.jsonl').read_text().splitlines() if line.strip()]
def cycle():
 es=original_events();c=copy.deepcopy(es[0]['data']);item={**es[1]['data'],**es[2]['data'],'status':'complete'}
 c.update(rounds=[item],maximumRounds=3,profile='high',status='needs-fix');return c
class IndependentReview(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory(prefix='baaja-independent-history-');self.root=Path(self.temp.name).resolve()
  subprocess.run(['git','init','-q',str(self.root)],check=True,capture_output=True)
  cfg=self.root/'.claude/content-review-policy.json';cfg.parent.mkdir(parents=True);shutil.copyfile(ACTUAL/'.claude/content-review-policy.json',cfg)
  self.real_artifact=m.artifact
  self.ref={'path':'reports/independent-history-receipt.json','sha256':'0'*64}
  self.save(receipt())
  self.guard=patch.object(m,'artifact',side_effect=self.resolve);self.guard.start()
 def tearDown(self):self.guard.stop();self.temp.cleanup()
 def save(self,value):
  p=self.root/self.ref['path'];p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(value));self.ref['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
 def resolve(self,root,ref):
  if ref==self.ref:return self.root/ref['path']
  return self.real_artifact(ACTUAL,ref)
 def test_actual_completed_report_and_normalized_route(self):
  self.assertEqual(m.validate_source_history_receipt(self.root,cycle(),route.rstrip('/'),self.ref),2)
 def test_full_append_only_journal_replay_preserves_native_report(self):
  es=original_events();j=m.Journal(self.root,admission['identity']['canonicalBase'],route)
  ev={'identity':j.identity,'kind':'reconcile-source-history','data':{'receipt':self.ref},'recordedAt':m.now(),'previous':es[-1]['eventSha256']};ev['eventSha256']=m.digest(ev)
  j.path.parent.mkdir(parents=True);j.path.write_bytes(b''.join(m.canonical(x)+b'\n' for x in es+[ev]))
  before=(RUN/'audit/review.json').read_bytes()
  with j as replay:
   item=m.last_authoritative_round(replay.cycle)
   self.assertEqual(item['number'],1);self.assertEqual(m.effective_round(item),3);self.assertEqual(item['verdict'],'FAIL');self.assertTrue(m.exhausted(replay.cycle));self.assertEqual(replay.cycle['sourceHistoryRounds'],2)
  self.assertEqual(before,(RUN/'audit/review.json').read_bytes())
 def test_above_cap_completed_history_rejected(self):
  c=cycle();c['rounds'][0]['number']=2
  with self.assertRaises(ValueError):m.validate_source_history_receipt(self.root,c,route,self.ref)
 def test_partial_selected_source_history_rejected(self):
  v=receipt();v['routes'][0]['historicalSourceHistory']['reviews'].pop();self.save(v)
  with self.assertRaises(ValueError):m.validate_source_history_receipt(self.root,cycle(),route,self.ref)
 def test_changed_actor_rejected(self):
  v=receipt();v['reviewer']='/root';self.save(v)
  with self.assertRaises(ValueError):m.validate_source_history_receipt(self.root,cycle(),route,self.ref)
 def test_changed_native_snapshot_rejected(self):
  v=receipt();v['snapshotSha256']='f'*64;self.save(v)
  with self.assertRaises(ValueError):m.validate_source_history_receipt(self.root,cycle(),route,self.ref)
 def test_liability_cannot_be_released_by_history(self):
  c=cycle();c['rounds'][0]['liabilityBlock']=True;c['rounds'][0]['sourceHistoryRounds']=2
  self.assertFalse(m.exhausted(c))
if __name__=='__main__':unittest.main(verbosity=2)
