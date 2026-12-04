from pathlib import Path
import re,json,yaml,hashlib,shutil
ROOT=Path('/tmp/baaja-live-other/modernwallet')
SRC=Path('/Users/jonathanteplitsky/Desktop/Github Projects/Business Dev/layer3/reports/mindmap-pass/2026-12-02-baaja-drafts')
RUN=ROOT/'reports/mindmap-pass/2026-12-02-baaja-live'
slugs={'31':'baaja-battery-program-payments','32':'baaja-battery-payback','52':'baaja-survivor-settlement-taxes','53':'baaja-punitive-damages-taxes'}
guides=[];records=[]
for id,slug in slugs.items():
 p=next((SRC/'articles').glob(id+'-*.md')); raw=p.read_text(); _,head,body=raw.split('---',2); meta=yaml.safe_load(head)
 shutil.copy2(p,RUN/p.name);shutil.copy2(p.with_suffix('.evidence.json'),RUN/p.with_suffix('.evidence.json').name)
 body=body.strip(); first,*rest=re.split(r'^## ',body,flags=re.M)
 h1, intro=first.split('\n',1); intro=intro.strip()
 # The native intro renderer is links-only. Remove emphasis markers, preserving every word/link.
 intro=intro.replace('**','')
 sections=[];faqs=[];source_map={}
 for part in rest:
  heading,_,content=part.partition('\n'); content=content.strip()
  if heading.lower().startswith(('frequently asked','questions about','faq')):
   for qpart in re.split(r'^### ',content,flags=re.M)[1:]:
    q,_,answer=qpart.partition('\n');faqs.append({'question':q.strip(),'answer':answer.strip()})
  elif heading.lower().strip() in ['sources','sources and further reading']:
   continue
  else: sections.append({'heading':heading.strip(),'body':content})
 # Some source drafts use a specific Questions heading: identify a FAQ-only H2 without losing prose.
 for s in sections[:]:
  if s['body'].startswith('### ') and '?' in s['body'].split('\n')[0]:
   for qpart in re.split(r'^### ',s['body'],flags=re.M)[1:]:
    q,_,answer=qpart.partition('\n');faqs.append({'question':q.strip(),'answer':answer.strip()})
   sections.remove(s)
 for label,url in re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)',body):
  if 'themodernwallet.com' not in url:source_map.setdefault(url,label)
 if not faqs:raise ValueError('No FAQs parsed '+id)
 g={'slug':slug,'title':meta.get('seo_title',meta['title']),'metaDescription':meta['description'],'h1':h1.removeprefix('# ').strip(),'cardBlurb':meta['description'],'introText':intro,'sections':sections,'tools':[],'faqs':faqs,'sources':[{'label':label,'url':url} for url,label in source_map.items()],'published':'2026-12-03','updated':'2026-12-03','publisherOnly':True}
 guides.append(g);records.append({'id':id,'route':'/guides/'+slug+'/','source':p.name,'source_sha256':hashlib.sha256(raw.encode()).hexdigest(),'transforms':['frontmatter to native Guide fields','H1 kept separately','FAQ sections to native FAQ records','intro emphasis markers removed for native links-only renderer; words and links unchanged'],'sections':len(sections),'faqs':len(faqs)})
(ROOT/'src/data/guides-baaja.ts').write_text('import type { Guide } from "./guides";\n\nexport const BAAJA_GUIDES: Guide[] = '+json.dumps(guides,ensure_ascii=False,indent=2)+';\n')
(RUN/'conversion.json').write_text(json.dumps(records,indent=2))
print(json.dumps(records,indent=2))
