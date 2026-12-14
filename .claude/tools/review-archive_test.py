"""Storage/guard regression only; the fixture does not supply any editorial approval."""
import hashlib,importlib.util,json,os,shutil,subprocess,tempfile
from pathlib import Path
from unittest.mock import patch
original=Path.cwd()
def git(p,*a):return subprocess.check_output(['git','-C',str(p),*a],stderr=subprocess.PIPE)
def module(root):
 f=root/'.claude/tools/review-archive.py';spec=importlib.util.spec_from_file_location('evidence',f);x=importlib.util.module_from_spec(spec);spec.loader.exec_module(x);return x
with tempfile.TemporaryDirectory() as parent:
 home=Path(parent).resolve();remote=home/'remote.git';git(home,'init','-q','--bare','--initial-branch=main',str(remote))
 work=home/'first';git(home,'clone','-q',str(remote),str(work));git(work,'config','user.name','fixture');git(work,'config','user.email','fixture@invalid.test')
 t=work/'.claude/tools';t.mkdir(parents=True)
 for f in ['review-archive.py','content-review-durable.py','workflow-control-store.py']:
  shutil.copyfile(original/'.claude/tools'/f,t/f)
 (work/'.claude/content-review-policy.json').write_text('{}')
 (work/'src').mkdir();(work/'src/page.ts').write_text('original base');git(work,'add','.');git(work,'commit','-qm','base');git(work,'push','-q','origin','HEAD:main')
 base=git(work,'rev-parse','HEAD').decode().strip()
 src=work/'src/page.ts';src.write_text('reviewed article');css=work/'src/style.css';css.write_text('reviewed style')
 changes={'src/page.ts','src/style.css'}
 env={'CLAUDE_CODE_REMOTE_SESSION_ID':'fixture-real-git','CLAUDE_CODE_SESSION_ID':'fixture-real-git'}
 with patch.dict(os.environ,env):
  os.chdir(work);m=module(work)
  marker=m.marker(work,'search-gap-recovery/leases/');marker.parent.mkdir(parents=True);marker.write_text(json.dumps({'site':'fixture.test','run':'original-search','owner':'original-owner'}))
  rd=work/'reports';rd.mkdir();html=rd/'original.html';html.write_text('<main>reviewed fixture</main>');note=rd/'original.txt';note.write_text('original recorded finding')
  h=lambda file:hashlib.sha256(file.read_bytes()).hexdigest()
  snapshot=rd/'snapshot.json'
  snapshot.write_text(json.dumps({'manifest':{'canonicalBase':'https://fixture.test','workflowKind':'mindmap-pass','jobId':'article-job','reviewDependencies':[{'path':'reports/original.txt','sha256':h(note)}]},'baseUrl':'http://localhost:4455','reviewSourceArchive':m.snapshot_sources(work,rd),'routes':[{'path':'/fixture/','htmlFile':'reports/original.html','htmlSha256':h(html)}]}))
  review=rd/'review.json';review.write_text(json.dumps({'fixture':True,'history':[{'path':'reports/original.txt','sha256':h(note)}]}))
  try:m.require_search_archive(work,changes)
  except ValueError:pass
  else:raise AssertionError('Allowed publication before an archive')
  original_html=html.read_bytes();expected_src=src.read_bytes();expected_css=css.read_bytes();index=m.save_checked_pair(work,snapshot,review)
  assert index and len(index)==64
  git(work,'add','src');git(work,'commit','-qm','candidate kept off production')
  m.require_search_archive(work,changes)
  css.write_text('different unaudited style');git(work,'add','src/style.css');git(work,'commit','-qm','unreviewed edit')
  try:m.require_search_archive(work,changes)
  except ValueError as e:assert 'exact changed source' in str(e)
  else:raise AssertionError('Changed candidate accepted')
  # The source branch and reports were never pushed. Remove the original worker entirely.
  os.chdir(home);shutil.rmtree(work);fresh=home/'fresh';git(home,'clone','-q',str(remote),str(fresh));os.chdir(fresh)
  m=module(fresh);m.restore_package(fresh,'original-search');rec=fresh/'.git/review-recovery'/index
  assert (rec/'sources/src/page.ts').read_bytes()==expected_src and (rec/'sources/src/style.css').read_bytes()==expected_css
  assert (rec/'reports/original.html').read_bytes()==original_html and (rec/'reports/original.txt').is_file()
  assert json.loads((rec/'index.json').read_bytes())['baseCommit']==base
  # A fresh worker with a different lease owner can publish only the exact retained source.
  lease=m.marker(fresh,'search-gap-recovery/leases/');lease.parent.mkdir(parents=True,exist_ok=True)
  lease.write_text(json.dumps({'site':'fixture.test','run':'original-search','owner':'replacement-owner'}))
  for name in changes:shutil.copyfile(rec/'sources'/name,fresh/name)
  git(fresh,'config','user.name','fixture');git(fresh,'config','user.email','fixture@invalid.test')
  git(fresh,'add','src');git(fresh,'commit','-qm','restored original reviewed source')
  m.require_search_archive(fresh,changes)
  lease.write_text(json.dumps({'site':'different.test','run':'original-search','owner':'replacement-owner'}))
  try:m.require_search_archive(fresh,changes)
  except ValueError:pass
  else:raise AssertionError('Different site borrowed the original release')
  # An archive whose remote storage no longer contains the object must fail.
  try:m.verified_objects(fresh,base,[hashlib.sha256(original_html).hexdigest()])
  except ValueError as e:assert 'missing' in str(e)
  else:raise AssertionError('Missing remote evidence accepted')
  # Repaired pending slots carry invalidatedReferences in the journal; save_checked_pair
  # must propagate those invalidated references into persist() so a composed review does
  # not fail trying to walk an unavailable dependency inside the superseded snapshot.
  shutil.copyfile(original/'.claude/tools/content-review-policy.py',fresh/'.claude/tools/content-review-policy.py')
  (fresh/'.claude/content-review-policy.json').write_text(json.dumps({'version':'risk-review-budget-2026-11-08.1','siteId':'fixture','defaultProfile':'standard','minimumProfile':'standard','roundLimits':{'light':1,'standard':2,'high':3},'legacyInventory':{'path':'.claude/legacy.json','sha256':'0'*64},'scope':'test'}))
  (fresh/'.claude/legacy.json').write_text('{"version":"risk-review-budget-2026-11-08.1","pairs":[],"histories":[]}')
  rdir=fresh/'reports';rdir.mkdir(exist_ok=True)
  old_snap=rdir/'old-snap.json';old_snap.write_text(json.dumps({'manifest':{'reviewDependencies':[{'path':'reports/missing-draft.json','sha256':'a'*64}]}}))
  old_sha=hashlib.sha256(old_snap.read_bytes()).hexdigest()
  m.durable(fresh).cache(fresh,'reports/old-snap.json',old_sha,old_snap.read_bytes())
  old_snap.unlink()
  adm=rdir/'adm.json';adm.write_text(json.dumps({'identity':{'canonicalBase':'https://fixture.test','route':'/repaired'},'repairOf':{'path':'reports/old-snap.json','sha256':old_sha}}))
  adm_sha=hashlib.sha256(adm.read_bytes()).hexdigest()
  spec_p=importlib.util.spec_from_file_location('pol',fresh/'.claude/tools/content-review-policy.py');pol=importlib.util.module_from_spec(spec_p);spec_p.loader.exec_module(pol)
  j=pol.Journal(fresh,'https://fixture.test','/repaired')
  j.path.parent.mkdir(parents=True,exist_ok=True)
  j.path.write_text(
   json.dumps({'kind':'begin','identity':j.identity,'data':{}})+'\n'+
   json.dumps({'kind':'repair-pending','identity':j.identity,'data':{'invalidatedReferences':[{'path':'reports/old-snap.json','sha256':old_sha}]}})+'\n'
  )
  html2=rdir/'repaired.html';html2.write_text('<main>repaired</main>')
  snap2=rdir/'snap2.json';snap2.write_text(json.dumps({'manifest':{'canonicalBase':'https://fixture.test','workflowKind':'mindmap-pass','jobId':'repaired-job'},'baseUrl':'http://localhost:4455','reviewSourceArchive':m.snapshot_sources(fresh,rdir),'routes':[{'path':'/repaired','htmlFile':'reports/repaired.html','htmlSha256':hashlib.sha256(html2.read_bytes()).hexdigest()}]}))
  rev2=rdir/'rev2.json';rev2.write_text(json.dumps({'routes':[{'path':'/repaired','reviewBudget':{'path':'reports/adm.json','sha256':adm_sha}}]}))
  lease.write_text(json.dumps({'site':'fixture.test','run':'repaired-search','owner':'replacement-owner'}))
  idx2=m.save_checked_pair(fresh,snap2,rev2)
  assert idx2 and len(idx2)==64
  recap_v2=rdir/'snap2.recapture-v2.json'
  snap2_doc=json.loads(snap2.read_bytes())
  recap_v2_snap={'manifest':{'canonicalBase':'https://fixture.test','workflowKind':'mindmap-pass','jobId':'repaired-job'},'baseUrl':'http://localhost:4455','reviewSourceArchive':snap2_doc['reviewSourceArchive'],'routes':snap2_doc['routes']}
  recap_v2.write_text(json.dumps(recap_v2_snap))
  snap2_no_arch={'manifest':{'canonicalBase':'https://fixture.test','workflowKind':'mindmap-pass','jobId':'repaired-job'},'baseUrl':'http://localhost:4455','routes':snap2_doc['routes']}
  snap2_plain=rdir/'snap2-plain.json';snap2_plain.write_text(json.dumps(snap2_no_arch))
  idx3=m.save_checked_pair(fresh,snap2_plain,rev2,fresh=True,recapture_path=recap_v2)
  assert idx3 and len(idx3)==64
  # Regression: stale refs/remotes/origin/HEAD must not override newer refs/remotes/origin/main.
  adv=home/'advance';git(home,'clone','-q',str(remote),str(adv));git(adv,'config','user.name','fixture');git(adv,'config','user.email','fixture@invalid.test')
  (adv/'src/other.ts').write_text('earlier main change');git(adv,'add','src/other.ts');git(adv,'commit','-qm','main moved');git(adv,'push','-q','origin','HEAD:main')
  newer_main=git(adv,'rev-parse','HEAD').decode().strip()
  clean=home/'clean_branch';git(home,'clone','-q',str(remote),str(clean));git(clean,'config','user.name','fixture');git(clean,'config','user.email','fixture@invalid.test')
  git(clean,'update-ref','--no-deref','refs/remotes/origin/HEAD',base)
  (clean/'src/page.ts').write_text('post-main edit');git(clean,'add','src/page.ts');git(clean,'commit','-qm','branch edit')
  resolved_base,resolved_paths=m.changed_sources(clean)
  assert resolved_base==newer_main,(resolved_base,newer_main)
  assert 'src/page.ts' in resolved_paths and 'src/other.ts' not in resolved_paths,resolved_paths
  # Regression: concurrent origin/main append to search-index.json and reviewer-notes.ts
  # cleanly merged via final-reviewed-source passes require_search_archive without held-route false block.
  conc=home/'concurrent';git(home,'clone','-q',str(remote),str(conc));git(conc,'config','user.name','fixture');git(conc,'config','user.email','fixture@invalid.test')
  (conc/'public').mkdir(exist_ok=True)
  (conc/'public/search-index.json').write_text('[{"t":"One","u":"/a/one","c":"Hub","k":"one","w":0}]')
  (conc/'src/data').mkdir(parents=True,exist_ok=True)
  (conc/'src/data/reviewer-notes.ts').write_text('export const REVIEWER_NOTES = {\n  "/a/one/": {\n    label: "Take",\n    note: "One",\n  },\n};\n\nexport function getReviewerNote(p: string) { return REVIEWER_NOTES[p]; }\n')
  (conc/'src/utils').mkdir(parents=True,exist_ok=True)
  (conc/'src/utils/reviewerNotes.ts').write_text('export const REVIEWER_NOTES = {\n  "/a/one/": {\n    label: "Take",\n    note: "One",\n  },\n\n};\n')
  (conc/'src/reviewer_notes.py').write_text('REVIEWER_NOTES: dict[str, dict[str, str]] = {\n    "/a/one/": {\n        "label": "Take",\n        "note": "One",\n    },\n}\n\n\ndef get_reviewer_note(p: str):\n    return REVIEWER_NOTES.get(p)\n')
  git(conc,'add','.');git(conc,'commit','-qm','concurrent base');git(conc,'push','-q','origin','HEAD:main')
  c_base=git(conc,'rev-parse','HEAD').decode().strip()
  c_feat=home/'conc_feat';git(home,'clone','-q',str(remote),str(c_feat));git(c_feat,'config','user.name','fixture');git(c_feat,'config','user.email','fixture@invalid.test')
  with patch.dict(os.environ,env):
   os.chdir(conc)
   (conc/'public/search-index.json').write_text('[{"t":"One","u":"/a/one","c":"Hub","k":"one","w":0},{"t":"Main","u":"/a/main","c":"Hub","k":"main","w":0}]')
   (conc/'src/data/reviewer-notes.ts').write_text('export const REVIEWER_NOTES = {\n  "/a/one/": {\n    label: "Take",\n    note: "One",\n  },\n  "/a/main/": {\n    label: "Take",\n    note: "Main",\n  },\n};\n\nexport function getReviewerNote(p: string) { return REVIEWER_NOTES[p]; }\n')
   (conc/'src/utils/reviewerNotes.ts').write_text('export const REVIEWER_NOTES = {\n  "/a/one/": {\n    label: "Take",\n    note: "One",\n  },\n  "/a/main/": {\n    label: "Take",\n    note: "Main",\n  },\n\n};\n')
   (conc/'src/reviewer_notes.py').write_text('REVIEWER_NOTES: dict[str, dict[str, str]] = {\n    "/a/one/": {\n        "label": "Take",\n        "note": "One",\n    },\n    "/a/main/": {\n        "label": "Take",\n        "note": "Main",\n    },\n}\n\n\ndef get_reviewer_note(p: str):\n    return REVIEWER_NOTES.get(p)\n')
   git(conc,'add','.');git(conc,'commit','-qm','concurrent main append');git(conc,'push','-q','origin','HEAD:main')
   os.chdir(c_feat);m=module(c_feat)
   lease=m.marker(c_feat,'search-gap-recovery/leases/');lease.parent.mkdir(parents=True,exist_ok=True)
   lease.write_text(json.dumps({'site':'fixture.test','run':'conc-search','owner':'conc-owner'}))
   (c_feat/'public/search-index.json').write_text('[{"t":"One","u":"/a/one","c":"Hub","k":"one","w":0},{"t":"Feat","u":"/a/feat","c":"Hub","k":"feat","w":0}]')
   (c_feat/'src/data/reviewer-notes.ts').write_text('export const REVIEWER_NOTES = {\n  "/a/one/": {\n    label: "Take",\n    note: "One",\n  },\n  "/a/feat/": {\n    label: "Take",\n    note: "Feat",\n  },\n};\n\nexport function getReviewerNote(p: string) { return REVIEWER_NOTES[p]; }\n')
   (c_feat/'src/utils/reviewerNotes.ts').write_text('export const REVIEWER_NOTES = {\n  "/a/one/": {\n    label: "Take",\n    note: "One",\n  },\n  "/a/feat/": {\n    label: "Take",\n    note: "Feat",\n  },\n\n};\n')
   (c_feat/'src/reviewer_notes.py').write_text('REVIEWER_NOTES: dict[str, dict[str, str]] = {\n    "/a/one/": {\n        "label": "Take",\n        "note": "One",\n    },\n    "/a/feat/": {\n        "label": "Take",\n        "note": "Feat",\n    },\n}\n\n\ndef get_reviewer_note(p: str):\n    return REVIEWER_NOTES.get(p)\n')
   crd=c_feat/'reports';crd.mkdir(exist_ok=True);chtml=crd/'c.html';chtml.write_text('<main>conc reviewed</main>');cnote=crd/'c.txt';cnote.write_text('conc finding')
   csnap=crd/'snap.json';csnap.write_text(json.dumps({'manifest':{'canonicalBase':'https://fixture.test','workflowKind':'mindmap-pass','jobId':'conc-job','reviewDependencies':[{'path':'reports/c.txt','sha256':h(cnote)}]},'baseUrl':'http://localhost:4455','reviewSourceArchive':m.snapshot_sources(c_feat,crd),'routes':[{'path':'/a/feat','htmlFile':'reports/c.html','htmlSha256':h(chtml)}]}))
   crev=crd/'rev.json';crev.write_text(json.dumps({'fixture':True,'history':[{'path':'reports/c.txt','sha256':h(cnote)}]}))
   m.save_checked_pair(c_feat,csnap,crev)
   git(c_feat,'add','public','src');git(c_feat,'commit','-qm','feat audited commit')
   git(c_feat,'fetch','-q','origin','main')
   import importlib.util as _iu
   frs_spec=_iu.spec_from_file_location('frs',c_feat/'.claude/tools/final-reviewed-source.py')
   # Copy final-reviewed-source.py into c_feat for prepare()
   shutil.copyfile(original/'.claude/tools/final-reviewed-source.py',c_feat/'.claude/tools/final-reviewed-source.py')
   frs=_iu.module_from_spec(frs_spec);frs_spec.loader.exec_module(frs)
   m_idx=frs._three_way_integrate_reviewed(c_feat,'public/search-index.json',(c_feat/'public/search-index.json').read_bytes(),c_base)
   m_rn=frs._three_way_integrate_reviewed(c_feat,'src/data/reviewer-notes.ts',(c_feat/'src/data/reviewer-notes.ts').read_bytes(),c_base)
   m_rn_utils=frs._three_way_integrate_reviewed(c_feat,'src/utils/reviewerNotes.ts',(c_feat/'src/utils/reviewerNotes.ts').read_bytes(),c_base)
   m_rn_py=frs._three_way_integrate_reviewed(c_feat,'src/reviewer_notes.py',(c_feat/'src/reviewer_notes.py').read_bytes(),c_base)
   assert m_idx is not None and m_rn is not None and m_rn_utils is not None and m_rn_py is not None
   (c_feat/'public/search-index.json').write_bytes(m_idx)
   (c_feat/'src/data/reviewer-notes.ts').write_bytes(m_rn)
   # Simulate deploy-run-to-main.sh preserving blank line before closing brace.
   (c_feat/'src/utils/reviewerNotes.ts').write_text(m_rn_utils.decode().replace('\n};\n','\n\n};\n'))
   (c_feat/'src/reviewer_notes.py').write_bytes(m_rn_py)
   git(c_feat,'add','public','src');git(c_feat,'commit','-qm','integrated concurrent main')
   m.require_search_archive(c_feat,{'public/search-index.json','src/data/reviewer-notes.ts','src/utils/reviewerNotes.ts','src/reviewer_notes.py'})
   py_base='REVIEWER_NOTES: dict[str, dict[str, str]] = {\n    "/a/one/": {\n        "label": "Take",\n        "note": "One",\n    },\n}\n'
   py_rev='REVIEWER_NOTES: dict[str, dict[str, str]] = {\n    "/a/one/": {\n        "label": "Take",\n        "note": "One",\n    },\n    "/a/feat/": {\n        "label": "Take",\n        "note": "Feat",\n    },\n    "/a/held/": {\n        "label": "Take",\n        "note": "Held",\n    },\n}\n'
   py_cur='REVIEWER_NOTES: dict[str, dict[str, str]] = {\n    "/a/one/": {\n        "label": "Take",\n        "note": "One",\n    },\n    "/a/feat/": {\n        "label": "Take",\n        "note": "Feat",\n    },\n}\n'
   assert m._verified_route_subset(c_feat,'src/reviewer_notes.py',py_cur.encode(),py_rev.encode(),None,held_routes=('/a/held',),pub_route_set={'/a/feat'},base_bytes_override=py_base.encode())
   assert not m._verified_route_subset(c_feat,'src/reviewer_notes.py',py_rev.encode(),py_rev.encode(),None,held_routes=('/a/held',),pub_route_set={'/a/feat'},base_bytes_override=py_base.encode())
  os.chdir(original)
