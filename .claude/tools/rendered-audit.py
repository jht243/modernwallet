#!/usr/bin/env python3
"""Evidence-bound rendered-page release checks. Human review remains independent."""
import argparse
import concurrent.futures
import datetime as dt
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import urllib.request
from urllib.parse import urlsplit, quote

CHECKS = {'wholePageCoherence', 'sourceSupport', 'testingAndAttribution', 'datesAndSchema', 'linksAndIndexability', 'renderedLayout', 'scopeAndExclusions'}
REQUIRED = CHECKS - {'testingAndAttribution', 'scopeAndExclusions'}
def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()
def read(path): return json.loads(Path(path).read_text())
def save(path, value):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n')
def require(condition, message):
    if not condition: raise ValueError(message)
def now(): return dt.datetime.now(dt.timezone.utc).isoformat()
def clean(text): return re.sub(r'\s+', ' ', text).strip()

# First-party regions whose content is a rolling feed of OTHER published pages
# (it changes whenever a new item publishes, independent of the reviewed page).
# A route opts in explicitly via manifest `volatileRenderRegions`; the manifest
# is bound to the independent review. Only a <section data-render-volatile=NAME>
# root is recognised, its content may use only plain card markup, and every link
# must match the region's pattern. The removed text/links stay in the snapshot
# under `volatileRegions` (outside the fingerprint) and in the archived HTML.
VOLATILE_RENDER_REGIONS = {
    'latest-briefings': re.compile(r'/briefing(?:/[A-Za-z0-9][A-Za-z0-9._-]*)?/?'),
}
VOLATILE_REGION_TAGS = {'section','header','div','h2','h3','p','a','span','strong','em','b','i','br'}
# Visible text may sit only inside a region link (a card or footer link) or in
# the region's own <header> heading line. Excluded text is still screened for
# forbiddenText and for testing, affiliate and byline labels.
VOLATILE_REGION_TEXT_CHECKS = [
    ('testing label', r'\btested\s+(?:and|&)\s+reviewed\s+by\b|\btested\s+guidance\b|\(\s*tested\s+\d{4}\s*\)|\bhands-on\s+tested\b'),
    ('affiliate disclosure', r'\baffiliate\s+(?:link|disclosure|commission|partner)s?\b|\bwe\s+(?:may\s+)?earn\s+(?:a\s+)?commissions?\b|\bsponsored\b'),
    ('byline', r'\b(?:written|reported|edited)\s+by\b|\bauthor\s*:'),
]

def content_review_policy():
    root=Path(__file__).resolve().parents[2]
    if not (root/'.claude/content-review-policy.json').is_file(): return None
    import importlib.util
    spec=importlib.util.spec_from_file_location('portable_content_review_policy',Path(__file__).with_name('content-review-policy.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def instruction_understanding():
    root=Path(__file__).resolve().parents[2]
    path=Path(__file__).with_name('instruction-understanding.py')
    if not (root/'.claude/workflow-policy.local.json').is_file() or not path.is_file(): return None
    import importlib.util
    spec=importlib.util.spec_from_file_location('rendered_instruction_understanding',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def content_correction_scope():
    root=Path(__file__).resolve().parents[2]
    path=Path(__file__).with_name('content-correction-scope.py')
    if not (root/'.claude/content-review-policy.json').is_file() or not path.is_file(): return None
    import importlib.util
    spec=importlib.util.spec_from_file_location('rendered_correction_scope',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

class Page(HTMLParser):
    def __init__(self, volatile_ads=None, normalize_class_whitespace=False, volatile_regions=()):
        super().__init__(convert_charrefs=True)
        self.normalize_class_whitespace=normalize_class_whitespace
        self.volatile_regions=frozenset(volatile_regions or ()); self.region_stack=[]; self.region=None; self.excluded_regions=[]
        self.volatile_ads=volatile_ads; self.ad_stack=[]; self.fixed_ad_root=False; self.fixed_ad_children=0; self.confiant_root=False; self.vendor_body=False; self.closed_body=False; self.closed_html=False
        self.stack=[]; self.text=[]; self.date_text=[]; self.headings=[]; self.links=[]; self.meta={}; self.schemas=[]; self.json=[]; self.is_json=False; self.title=[]; self.canonical=''; self.article=0; self.article_text=[]; self.structure=[]
    def handle_starttag(self, tag, attrs):
        a={k:v or "" for k,v in attrs}
        # Explicit route opt-in is bound to independent full-page review. Class
        # tokens use HTML ASCII whitespace; preserve token order and duplicates.
        # The original bytes remain archived in htmlSha256.
        if self.normalize_class_whitespace and 'class' in a:
            a['class']=re.sub(r'[\t\n\f\r ]+', ' ', a['class']).strip(' ')
        # Hydration may add an empty style attribute; retain every actual CSS value.
        if 'style' in a and not a['style'].strip(): del a['style']
        void=tag in {'meta','link','img','input','br','hr','source','wbr','area','base','embed','param','track','col'}
        if not self.ad_stack and (self.region_stack or (self.volatile_regions and a.get('data-render-volatile') in self.volatile_regions)):
            self.volatile_region_start(tag,a,void); return
        classes=set(a.get('class','').split()); ident=a.get('id','')
        if tag=='body':self.vendor_body='mv-loaded' in classes
        displays=[part.split(':',1)[1].strip().lower() for part in a.get('style','').split(';') if ':' in part and part.split(':',1)[0].strip().lower()=='display']
        unambiguously_hidden=displays==['none']
        fixed_root=tag=='div' and ident=='fixed_container_bottom' and self.stack==['html','body'] and self.vendor_body
        confi_root=tag=='div' and ident=='confiant_tag_holder' and self.stack==['html','body'] and self.vendor_body and unambiguously_hidden
        frame=urlsplit(a.get('src','')) if tag=='iframe' else None
        known_hidden_tracker=bool(frame is not None and self.vendor_body and unambiguously_hidden and (
            (frame.hostname,frame.path) in {
                ('feed.pghub.io','/tag'),('ads.pubmatic.com','/AdServer/js/user_sync.html'),
                ('eus.rubiconproject.com','/usync.html'),('elb.the-ozone-project.com','/static/load-cookie.html'),
                ('onetag-sys.com','/usync/'),('mediavine-d.openx.net','/w/1.0/pd'),
                ('eb2.3lift.com','/sync'),('csync.smilewanted.com',''),('csync.smilewanted.com','/')} or
            (re.fullmatch(r'[0-9a-f]{32}\.safeframe\.googlesyndication\.com',frame.hostname or '') and
             frame.path=='/safeframe/1-0-45/html/container.html') or
            (a.get('name')=='cnftComm' and not a.get('src') and self.stack==['html','body'])))
        # Explicit manifest opt-in is hash-bound to independent review. Full HTML
        # remains archived; only known third-party rotating ad UI is normalized.
        ad=self.volatile_ads=='mediavine' and (
            (tag=='div' and ident=='mv-first-video' and 'mv-video-target' in classes) or
            (tag=='div' and re.fullmatch(r'(?:content(?:_\d+)?_btf|adhesion_(?:desktop|mobile)|universalPlayer)(?:_wrapper)?',ident) and bool(classes & {'adunit','adunitwrapper','adhesion_wrapper'})) or
            (tag=='div' and 'mv-ad-box' in classes and re.fullmatch(r'content(?:_\d+)?_btf',a.get('data-slotid',''))) or fixed_root or confi_root or
            (tag in {'div','iframe'} and ident.startswith('google_ads_iframe_')) or
            (tag=='iframe' and re.fullmatch(r'goog_\d+',ident)) or
            (tag=='iframe' and (a.get('width')=='0' and a.get('height')=='0' or 'display:none' in a.get('style','').replace(' ','') or all(v in a.get('style','').replace(' ','') for v in ['width:0px','height:0px'])) and
             ((a.get('src')=='about:blank' and a.get('name')=='__pb_locator__' and self.vendor_body) or urlsplit(a.get('src','')).hostname in {'i.liadm.com','exchange.mediavine.com','exchange.pubnation.com','exchange.journeymv.com','cm.g.doubleclick.net'} or
              known_hidden_tracker)))
        if self.ad_stack or ad:
            protected=' '.join(str(a.get(k,'')) for k in ['id','class','aria-label','data-testid']).lower()
            require(tag not in {'main','article','h1'} and not (tag=='script' and a.get('type')=='application/ld+json') and
                    not any(token in protected for token in ['reader-survey','readersurvey','reader survey','affiliate','tested','testing','byline']),
                    'Protected editorial content inside a volatile ad region')
            if self.confiant_root and len(self.ad_stack)==1:
                require(tag=='script' or (tag=='iframe' and ad),'Unverified child in Confiant tracking holder')
            if not self.ad_stack and confi_root:self.confiant_root=True
            if self.fixed_ad_root and len(self.ad_stack)==1:
                require(ad and not fixed_root,'Unverified child in fixed third-party ad container')
                self.fixed_ad_children+=1
            if not self.ad_stack and fixed_root:self.fixed_ad_root=True;self.fixed_ad_children=0
            if not void:self.ad_stack.append(tag)
            return
        if self.volatile_ads=='mediavine' and tag=='body' and 'class' in a:
            transient={'mv-loaded','mv-device-desktop','mv-device-mobile','mv-device-tablet','highImpact_adhesion','mediavine-video__has-sticky'}
            a['class']=' '.join(c for c in a['class'].split() if c not in transient)
            if not a['class']:del a['class']
        if tag in {'div','p','header','footer','article','main','section','li','aside','br','h1','h2','h3'}: self.date_text.append('\n')
        if tag not in {'script','style','noscript','meta','link','head','title'} and not any(t in self.stack for t in ['head','script','style','noscript']):
            keep = {k:v for k,v in a.items() if k in {'rel','target','class','hidden','min','max','step','placeholder','for','pattern','required','multiple','src','srcset','alt','type','value','checked','selected','disabled','aria-label','aria-hidden','role','colspan','rowspan','style','action','method','href','d','viewbox','points','cx','cy','r','x','y','width','height','fill','stroke','transform'}}
            self.structure.append([tag,keep])
        if tag not in {'meta','link','img','input','br','hr','source','wbr','area','base','embed','param','track','col'}: self.stack.append(tag)
        if tag in {'article','main'}: self.article+=1
        # Next's internal head-node counter changes with runtime script loading.
        # All SEO metadata, including similarly named properties, remains bound.
        if tag=='meta' and (a.get('name') or a.get('property')) and a.get('name')!='next-head-count': self.meta[a.get('name') or a.get('property')]=a.get('content','')
        if tag=='link' and 'canonical' in a.get('rel','').split(): self.canonical=a.get('href','')
        if tag=='a' and a.get('href'): self.links.append(a['href'])
        if tag=='script' and a.get('type')=='application/ld+json': self.is_json=True; self.json=[]
    def volatile_region_start(self, tag, a, void):
        if not self.region_stack:
            require(tag=='section' and 'body' in self.stack and not any(t in self.stack for t in ['head','script','style','noscript']),
                    'Volatile render region root must be a <section> in the page body')
            require(a['data-render-volatile'] not in {r['name'] for r in self.excluded_regions},
                    'Duplicate volatile render region on one route: '+a['data-render-volatile'])
            self.region={'name':a['data-render-volatile'],'text':[],'links':[]}
        protected=' '.join(str(a.get(k,'')) for k in ['id','class','aria-label','data-testid']).lower()
        require(tag in VOLATILE_REGION_TAGS and not any(token in protected for token in ['reader-survey','readersurvey','reader survey','affiliate','tested','testing','byline']),
                'Protected or unsupported content inside a volatile render region: <'+tag+'>')
        if tag=='a':
            href=a.get('href','')
            require(VOLATILE_RENDER_REGIONS[self.region['name']].fullmatch(href) is not None,
                    'Link outside the allowed pattern inside volatile render region '+self.region['name']+': '+href)
            self.region['links'].append(href)
        if not void: self.region_stack.append(tag)
    def handle_endtag(self, tag):
        if tag in {'meta','link','img','input','br','hr','source','wbr','area','base','embed','param','track','col'}:return
        if self.region_stack:
            require(tag in self.region_stack,'Unterminated volatile render region')
            self.region_stack=self.region_stack[:len(self.region_stack)-1-self.region_stack[::-1].index(tag)]
            if not self.region_stack:
                self.excluded_regions.append({'name':self.region['name'],'text':clean(' '.join(self.region['text'])),'links':self.region['links']})
                self.region=None
            return
        if self.ad_stack:
            require(tag in self.ad_stack,'Unterminated volatile ad region')
            self.ad_stack=self.ad_stack[:len(self.ad_stack)-1-self.ad_stack[::-1].index(tag)]
            if not self.ad_stack:self.confiant_root=False
            if not self.ad_stack and self.fixed_ad_root:
                require(self.fixed_ad_children>0,'Unverified fixed third-party ad container')
                self.fixed_ad_root=False
            return
        if tag=='body' and 'body' in self.stack:self.closed_body=True
        if tag=='html' and 'html' in self.stack:self.closed_html=True
        if tag=='script' and self.is_json:
            try: self.schemas.append(json.loads(''.join(self.json)))
            except json.JSONDecodeError: self.schemas.append({'INVALID_JSON': ''.join(self.json)})
            self.is_json=False
        if tag in self.stack:
            self.stack=self.stack[:len(self.stack)-1-self.stack[::-1].index(tag)]
    def handle_data(self, data):
        if self.region_stack:
            stack=self.region_stack
            require(not data.strip() or 'a' in stack or (len(stack)>=3 and stack[1]=='header' and set(stack[2:])<={'h2','span','strong','em'}),
                    'Visible text outside a link or heading inside volatile render region '+self.region['name'])
            self.region['text'].append(data); return
        if self.ad_stack:
            require(not ((self.fixed_ad_root or self.confiant_root) and len(self.ad_stack)==1 and data.strip()),'Unexpected text in fixed third-party ad container')
            return
        if self.is_json: self.json.append(data)
        if 'title' in self.stack: self.title.append(data)
        if not any(t in self.stack for t in ['head','script','style','noscript']):
            self.text.append(data)
            self.date_text.append(data)
            if any(t in self.stack for t in ['main','article']): self.article_text.append(data)
            if 'h1' in self.stack: self.headings.append(data)

def normalize(value, base, canonical):
    if isinstance(value,str):
        value=value.replace(base.rstrip('/'),canonical.rstrip('/'))
        return re.sub(re.escape(quote(base.rstrip('/'),safe=''))+r'(?=$|%2[fF]|%3[fF]|%23|&)',lambda _:quote(canonical.rstrip('/'),safe=''),value)
    if isinstance(value,list): return [normalize(v,base,canonical) for v in value]
    if isinstance(value,dict): return {k:normalize(v,base,canonical) for k,v in value.items()}
    return value

def objects(value):
    if isinstance(value,dict):
        yield value
        for v in value.values(): yield from objects(v)
    elif isinstance(value,list):
        for v in value: yield from objects(v)

def parse(html, route, base, canonical, status=200):
    require(re.search(r'</body\s*>',html,re.I) and re.search(r'</html\s*>\s*$',html,re.I),'Incomplete full-page capture; recapture without truncation')
    p=Page(route.get('volatileThirdPartyAds'), route.get('normalizeClassTokenWhitespace') is True, route.get('volatileRenderRegions')); p.feed(html); require(not p.ad_stack,'Unterminated volatile ad region'); require(not p.region_stack,'Unterminated volatile render region'); require(p.closed_body and p.closed_html,'Incomplete full-page capture; document closures were not parsed')
    semantic=normalize({'text':clean(' '.join(p.text)), 'h1':clean(' '.join(p.headings)), 'title':clean(''.join(p.title)), 'canonical':p.canonical,'meta':p.meta,'links':p.links,'schema':p.schemas,'structure':p.structure},base,canonical)
    failures=[]
    def test(ok, reason):
        if not ok: failures.append(reason)
    test(status==200, f'HTTP {status}')
    test(p.article>0 and len(clean(' '.join(p.article_text)))>200 and bool(semantic['h1']), 'Missing complete article/main content or H1; app shells cannot pass')
    canonical_path = route.get('canonicalPath', route['path'])
    test(semantic['canonical'].rstrip('/') == (canonical.rstrip('/')+canonical_path).rstrip('/'), 'Canonical mismatch')
    for name in ['robots','googlebot','bingbot']:
        directives=re.split(r'[,\s]+',p.meta.get(name,'').lower())
        test(not {'noindex','none'} & set(directives), 'Page blocks indexing: '+name)
    test(bool(p.schemas), 'Missing structured data')
    dates=[]
    for obj in objects(p.schemas):
        test('INVALID_JSON' not in obj,'Invalid JSON-LD')
        published=obj.get('datePublished'); modified=obj.get('dateModified')
        for label,value in [('datePublished',published),('dateModified',modified)]:
            if value:
                try: dt.datetime.fromisoformat(str(value).replace('Z','+00:00'))
                except ValueError: test(False,'Invalid '+label)
        types=obj.get('@type',[]); types=[types] if isinstance(types,str) else types
        identity=normalize(obj.get('url') or obj.get('@id') or '',base,canonical).split('#')[0]
        primary=bool(set(types)&{'Article','TechArticle','BlogPosting','NewsArticle','WebPage','FAQPage'}) and (not identity or identity.rstrip('/') in {(canonical.rstrip('/')+route['path']).rstrip('/'),(canonical.rstrip('/')+canonical_path).rstrip('/')})
        if modified and primary: dates.append(str(modified)[:10])
        if published and modified: test(str(modified)[:10]>=str(published)[:10], 'dateModified precedes datePublished')
    expected=route.get('expectedUpdatedDate')
    if expected:
        test(bool(dates) and all(d==expected for d in dates),'Structured-data updated date mismatch')
        date=dt.date.fromisoformat(expected)
        variants=[expected,date.strftime('%b %-d, %Y'),date.strftime('%B %-d, %Y')]
        # Labels begin a visible text block or follow a byline separator. A
        # historical sentence such as 'the model was updated on August 13'
        # is not the article's update date.
        labels=re.findall(r'(?:^|[\n·|])\s*(?:last\s+)?updated\s*(?:on\s+)?[:·-]?\s*(\d{4}-\d{2}-\d{2}|[A-Za-z]+\s+\d{1,2},?\s+\d{4})',''.join(p.date_text),re.I)
        if not labels:
            # Ordinary Shaving School pages label the same modification date
            # "Last reviewed". Keep a distinct review date separate when an
            # explicit Updated label exists, and require a metadata boundary.
            labels=re.findall(r'(?:^|[\n·|])\s*last\s+reviewed\s*(?:on\s+)?[:·-]?\s*(\d{4}-\d{2}-\d{2}|[A-Za-z]+\s+\d{1,2},?\s+\d{4})',''.join(p.date_text),re.I)
        parsed=[]
        for value in labels:
            for fmt in ['%Y-%m-%d','%b %d %Y','%B %d %Y']:
                try: parsed.append(str(dt.datetime.strptime(value.replace(',',''),fmt).date())); break
                except ValueError: pass
        test(bool(parsed) and len(parsed)==len(labels) and all(v==expected for v in parsed),'Visible updated date missing or inconsistent')
    for phrase in route.get('requiredText',[]): test(phrase in semantic['text'],f'Missing required text: {phrase}')
    for phrase in route.get('forbiddenText',[]): test(phrase.casefold() not in semantic['text'].casefold(),f'Forbidden text: {phrase}')
    for region in p.excluded_regions:
        for phrase in route.get('forbiddenText',[]): test(phrase.casefold() not in region['text'].casefold(),f"Forbidden text in volatile region {region['name']}: {phrase}")
        for label,pattern in VOLATILE_REGION_TEXT_CHECKS: test(not re.search(pattern,region['text'],re.I),f"Unreviewed {label} in volatile region {region['name']}")
    result={'path':route['path'],'status':status,'fingerprint':digest(semantic),'semantic':semantic,'failures':failures,'htmlSha256':hashlib.sha256(html.encode()).hexdigest()}
    # Opt-in routes keep the excluded rolling-feed content visible for review.
    if route.get('volatileRenderRegions'): result['volatileRegions']=p.excluded_regions
    return result

def validate_manifest(manifest):
    require(manifest.get('author') and manifest.get('canonicalBase','').startswith('https://'),'Manifest needs author and HTTPS canonicalBase')
    routes=manifest.get('routes',[])
    require(routes,'Manifest must enumerate affected routes')
    paths=[r['path'] for r in routes]
    require(len(paths)==len(set(paths)), 'Duplicate route')
    require(all(p.startswith('/') and '..' not in p and '?' not in p and '#' not in p for p in paths),'Unsafe route path')
    for r in routes:
        require(r.get('volatileThirdPartyAds') in (None,'mediavine'),'Unsupported volatile third-party region')
        require('normalizeClassTokenWhitespace' not in r or isinstance(r['normalizeClassTokenWhitespace'],bool),'Class token whitespace opt-in must be boolean')
        if 'volatileRenderRegions' in r:
            names=r['volatileRenderRegions']
            require(isinstance(names,list) and names and all(isinstance(n,str) and n in VOLATILE_RENDER_REGIONS for n in names) and len(names)==len(set(names)),
                    'Unsupported volatile render region; known: '+', '.join(sorted(VOLATILE_RENDER_REGIONS)))
        if 'canonicalPath' in r:
            p=r['canonicalPath']
            require(p in paths and p.startswith('/') and not p.startswith('//') and '..' not in p and '?' not in p and '#' not in p,'Canonical target must be an audited same-site route')
            target=next(t for t in routes if t['path']==p)
            require(target.get('canonicalPath',p)==p,'Canonical target must be self-canonical; chains and cycles are invalid')

def capture(manifest, base, out, dom_dir=None, comparison_only=False, cache_bust=False):
    validate_manifest(manifest)
    require(not Path(out).exists() and not Path(out).with_suffix('').exists(),'Capture output is immutable. Use a new versioned output path; never overwrite a reserved snapshot or its HTML.')
    if dom_dir:
        missing=[r['path'] for r in manifest['routes'] if not (Path(dom_dir)/r['path'].lstrip('/')/'index.html').is_file()]
        require(not missing,'--dom-dir is existing hydrated DOM input, not an output directory. Save every route first; omit it for complete server-rendered HTTP HTML. Missing routes: '+', '.join(missing))
    preview=None
    is_local=urlsplit(base).hostname in ('127.0.0.1','localhost')
    if manifest.get('workflowKind')=='mindmap-pass' and is_local:
        import importlib.util
        root=Path(__file__).resolve().parents[2];helper=root/'.claude/tools/preview-session.py'
        package=read(root/'package.json') if (root/'package.json').is_file() else {}
        dependencies={**package.get('dependencies',{}),**package.get('devDependencies',{})}
        is_wsgi=(not (root/'package.json').is_file() and not (root/'dist/index.html').is_file() and (root/'server.py').is_file())
        if 'next' in dependencies or 'astro' in dependencies or is_wsgi:
            require(helper.is_file(),'Restore the checked-in preview-session.py before loopback preview capture')
            spec=importlib.util.spec_from_file_location('actual_preview',helper);preview_module=importlib.util.module_from_spec(spec);spec.loader.exec_module(preview_module)
            try:preview=preview_module.verify(root,base)
            except (ValueError,OSError) as error:raise ValueError('Start the actual current-build loopback preview with preview-session.py start --run-id ACTUAL_RUN_ID before capture: '+str(error))
    folder=Path(out).with_suffix(''); folder.mkdir(parents=True,exist_ok=True)
    headers={'User-Agent':'RenderedPageAudit/1.0'}
    if not is_local:
        headers.update({'Cache-Control':'no-cache, max-age=0','Pragma':'no-cache'})
    cb_token=str(int(time.time()*1000)) if (cache_bust and not is_local) else None
    def one(route):
        url=base.rstrip('/')+route['path']
        req_url=(f"{url}{'&' if '?' in url else '?'}_ra_cb={cb_token}") if cb_token else url
        req=urllib.request.Request(req_url,headers=headers)
        with urllib.request.urlopen(req,timeout=90) as response:
            status=response.status; html=response.read().decode('utf-8')
            if cb_token:
                got=urlsplit(response.geturl()); want=urlsplit(url)
                require(got.scheme==want.scheme and got.netloc==want.netloc and got.path.rstrip('/')==want.path.rstrip('/'),f'{url}: unexpected redirect to {response.geturl()}')
            else:
                require(response.geturl().rstrip('/')==url.rstrip('/'),f'{url}: unexpected redirect to {response.geturl()}')
            require(not {'noindex','none'} & set(re.split(r'[,\s:]+',response.headers.get('X-Robots-Tag','').lower())),f'{url}: X-Robots-Tag noindex')
        if dom_dir: html=(Path(dom_dir)/route['path'].lstrip('/')/'index.html').read_text()
        result=parse(html,route,base,manifest['canonicalBase'],status)
        filename=hashlib.sha256(route['path'].encode()).hexdigest()[:20]
        (folder/(filename+'.html')).write_text(html)
        (folder/(filename+'.txt')).write_text(result['semantic']['text'])
        result['htmlFile']=str(folder/(filename+'.html')); result['textFile']=str(folder/(filename+'.txt')); result['textSha256']=hashlib.sha256(result['semantic']['text'].encode()).hexdigest()
        for field in ('htmlFile','textFile'):
            path=Path(result[field])
            if path.is_absolute() and path.is_relative_to(Path.cwd()):
                result[field]=str(path.relative_to(Path.cwd()))
        return result
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool: results=list(pool.map(one,manifest['routes']))
    payload={'capturedAt':now(),'baseUrl':base,'domDir':dom_dir,'manifest':manifest,'routes':results}
    if preview:payload['previewProvenance']=preview
    if not comparison_only: attach_review_evidence(payload,folder)
    if not comparison_only and 'correctionBoundary' not in payload and (Path(__file__).with_name('review-archive.py')).is_file():
        archive_path=Path(__file__).with_name('review-archive.py')
        import importlib.util
        spec=importlib.util.spec_from_file_location('render_source_archive',archive_path);archive=importlib.util.module_from_spec(spec);spec.loader.exec_module(archive)
        root=Path(__file__).resolve().parents[2]
        if manifest.get('workflowKind')=='mindmap-pass' or archive.search_job(root):
            payload['reviewSourceArchive']=archive.snapshot_sources(root,folder)

    payload['snapshotSha256']=digest(payload); save(out,payload)
    return payload


def attach_review_evidence(payload,folder):
    manifest=payload['manifest']
    review_policy=content_review_policy()
    if review_policy is not None and manifest.get('workflowKind')=='mindmap-pass':
        root=Path(__file__).resolve().parents[2]
        payload['contentReviewPolicy']={'version':review_policy.VERSION,'sha256':review_policy.policy_hash(root)}
        correction=content_correction_scope()
        if correction is not None:
            payload['correctionBoundary']=correction.boundary(root,folder/'correction-boundary.json',manifest)


def _read_captured_blob(name, expected):
    raw_path=Path(name)
    root=Path(__file__).resolve().parents[2]
    candidates=[raw_path] if raw_path.is_absolute() else [raw_path, root/raw_path]
    if isinstance(expected,str) and len(expected)==64:
        candidates.append(root/'reports/content-review-evidence'/(expected+raw_path.suffix))
    seen=set()
    for candidate in candidates:
        resolved=candidate.resolve()
        if resolved in seen or not candidate.is_file():
            continue
        seen.add(resolved)
        data=candidate.read_bytes()
        if hashlib.sha256(data).hexdigest()==expected:
            return data
    for candidate in candidates:
        if candidate.is_file():
            return candidate.read_bytes()
    return (raw_path if raw_path.is_absolute() else root/raw_path).read_bytes()


def valid_snapshot(s):
    unsigned={k:v for k,v in s.items() if k!='snapshotSha256'}
    require(digest(unsigned)==s['snapshotSha256'],'Snapshot evidence changed')
    validate_manifest(s['manifest'])
    expected={r['path'] for r in s['manifest']['routes']}
    require(len(s['routes'])==len(expected) and {r['path'] for r in s['routes']}==expected,'Snapshot route coverage mismatch')
    for r in s['routes']:
        require(not r['failures'],r['path']+': '+str(r['failures']))
        require(digest(r['semantic'])==r['fingerprint'],'Semantic fingerprint mismatch')
        if r.get('htmlFile'):
            require(hashlib.sha256(_read_captured_blob(r['htmlFile'],r['htmlSha256'])).hexdigest()==r['htmlSha256'],'Captured HTML changed')
        if r.get('textFile'):
            require(hashlib.sha256(_read_captured_blob(r['textFile'],r['textSha256'])).hexdigest()==r['textSha256'],'Captured readable text changed')

def testing_attribution_check(semantic, checks, allow_fail=False):
    text = semantic.get('text', '')
    claimed = re.search(r'\btested\s+(?:and|&)\s+reviewed\s+by\b|\btested\s+guidance\b', text, re.I)
    allowed = ('PASS', 'FAIL') if allow_fail else ('PASS',)
    require(not claimed or checks.get('testingAndAttribution', {}).get('status') in allowed,
            'Visible testing attribution cannot be NA: verify actual local permission, evidence and identity, or remove the unsupported inherited label')


def review_check(s, review):
    valid_snapshot(s)
    require(review.get('reviewer') and review['reviewer']!=s['manifest']['author'],'Independent reviewer required')
    require(review.get('snapshotSha256')==s['snapshotSha256'],'Review is for a different snapshot')
    rows=review.get('routes',[]); by_path={r['path']:r for r in rows}
    require(len(rows)==len(by_path)==len(s['routes']) and set(by_path)=={r['path'] for r in s['routes']},'Review must cover every route exactly once')
    root = Path(__file__).resolve().parents[2]
    policy = content_review_policy()
    released = set()
    pages_by_path = {r['path']: r for r in s['routes']}
    if any(row.get('verdict')=='FAIL' for row in rows) and policy and policy.capped_release(root,s):
        require(s.get('contentReviewPolicy') and policy.check_rendered(root,s,review,force=True),
                'Release requires a recorded final independent audit')
        validate_lb = getattr(policy, 'validate_liability_block', lambda _row, _page: False)
        released = {
            row['path'] for row in rows
            if row.get('verdict')=='FAIL' and not validate_lb(row, pages_by_path[row['path']])
        }
    for r in s['routes']:
        if r['path'] in released:
            require(by_path[r['path']].get('fingerprint')==r['fingerprint'],'Final candidate changed')
            continue
        rr=by_path[r['path']]
        require(rr.get('fingerprint')==r['fingerprint'] and rr.get('verdict')=='PASS',r['path']+': unapproved render')
        checks=rr.get('checks',{})
        testing_attribution_check(r.get('semantic',{}),checks)
        require(set(checks)==CHECKS,r['path']+': missing audit checks')
        for key,check in checks.items():
            require(check.get('status') in (['PASS'] if key in REQUIRED else ['PASS','NA']),r['path']+': failed '+key)
            require(isinstance(check.get('evidence'),str) and len(check['evidence'].strip())>=20,r['path']+': missing evidence for '+key)
    # Portable Mindmap budgets are separate from native client/upsell contracts.
    correction=content_correction_scope()
    if correction is not None: correction.validate(Path(__file__).resolve().parents[2],s,review)
    review_policy=content_review_policy()
    if review_policy is not None:
        review_policy.check_rendered(Path(__file__).resolve().parents[2],s,review)
    # Explicit local opt-in; every configured site must pass its policy.
    root = Path(__file__).resolve().parents[2]
    if (root / '.claude/workflow-policy.local.json').is_file() and (
        read(root / '.claude/workflow-policy.local.json').get('site') != 'layer3labs'
        or urlsplit(s['manifest']['canonicalBase']).hostname in ['layer3labs.io', 'www.layer3labs.io']
    ):
        import importlib.util
        spec = importlib.util.spec_from_file_location('rendered_local_policy', Path(__file__).with_name('workflow-local.py'))
        module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        # One source-bound private publisher may carry completed applications
        # between its review workstation and subsequently leased hosted worker.
        transport = root / 'scripts/publisher_failover/verbatim_review.py'
        if review.get('jobId') == 'in_1UYyTgGWYDLBQAioMNhIWU8J' and transport.is_file():
            loader = importlib.util.spec_from_file_location('verbatim_portable_review',transport)
            portable = importlib.util.module_from_spec(loader); loader.loader.exec_module(portable)
            if portable.applies(root,s,review):
                portable.verify(root,s,review,module)
                return
        understanding=instruction_understanding()
        if understanding is not None and review_policy and s.get('contentReviewPolicy'):
            sources,_=review_policy.authorities(root,s,review)
            originals={review_policy.digest(value[1]):value[1] for value in sources.values()}
            if originals and all(review_policy.saved_applications(root,original) for original in originals.values()):
                # The original repo commit and both actor bundles must authenticate
                # before their historical access confirmations can be replayed.
                require(review_policy.check_rendered(root,s,review,local_module=module),'Missing signed original review and instruction bindings')
                for original in originals.values():
                    understanding.review_check(root,original,archived=True)
                return
        if understanding is not None: understanding.review_check(root,review)
        if review_policy is not None and review_policy.check_rendered(root,s,review,local_module=module): return
        if s.get('manifest', {}).get('workflowKind') == 'client-service-correction' and review_policy is not None:
            spec = importlib.util.spec_from_file_location('native_service_release_compat', root / '.claude/tools/native-service-release-compat.py')
            compatibility = importlib.util.module_from_spec(spec); spec.loader.exec_module(compatibility)
            if compatibility.apply(root, s, review, module, review_policy): return
        module.rendered_review(root, s, review)

def _normalize_schema_iso_dates(value):
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            if k in ('datePublished', 'dateModified', 'article:published_time', 'article:modified_time', 'og:updated_time') and isinstance(v, str):
                out[k] = re.sub(r'^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2})\.\d+(Z|[+-]\d{2}:\d{2})?$', lambda m: m.group(1) + (m.group(2) or ''), v)
            else:
                out[k] = _normalize_schema_iso_dates(v)
        return out
    if isinstance(value, list):
        return [_normalize_schema_iso_dates(x) for x in value]
    return value


def publication_semantic(semantic):
    semantic = dict(semantic)
    if isinstance(semantic.get('text'), str):
        semantic['text'] = re.sub(r'(\bAdvisories checked\s+|[Cc]hecked against all three feeds on\s+)(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},\s+\d{4}', r'\1<FEED_CHECK_DATE>', semantic['text'])
        semantic['text'] = re.sub(r'(\bReviewed\s+)(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},\s+\d{4}(\s+Share\s+On\b)', r'\1<REVIEW_CHECK_DATE>\2', semantic['text'])
    # Next font loader hashes vary with build paths. Keep exact archived HTML,
    # signed fingerprints and all editorial/visibility attributes unchanged;
    # compare only these known generated identifiers on document roots.
    result={**semantic}
    structure=[]
    for tag,attributes in semantic.get('structure',[]):
        attributes=dict(attributes)
        if tag in ('html','body') and 'class' in attributes:
            attributes['class']=' '.join(re.sub(r'^(__variable_|__className_)[0-9a-f]{6}$',r'\1BUILD',token) for token in attributes['class'].split())
        structure.append([tag,attributes])
    if 'structure' in semantic:result['structure']=structure
    if 'schema' in result:result['schema']=_normalize_schema_iso_dates(result['schema'])
    if 'meta' in result:result['meta']=_normalize_schema_iso_dates(result['meta'])
    return result


RELATED_CARDS_CLASS = re.compile(
    r'^(?:[A-Za-z0-9]+_)?related(?:-(?:links|resources|articles|guides|posts|reading|comparisons|tools))?(?:__[A-Za-z0-9_-]{3,12})?$',
    re.I,
)
RELATED_CARDS_TAGS = {
    'div','section','aside','nav','header','ul','ol','li','h2','h3','h4',
    'p','a','span','strong','em','b','i','small','time','button',
    'svg','path','polyline','line','circle','br',
}
RELATED_CARDS_TOGGLE_RE = re.compile(r'^(?:(?:see|show|view)\s+\d+\s+more|show\s+(?:more|less))$', re.I)


class _RelatedCardsStrippingPage(Page):
    def __init__(self, base, canonical, volatile_ads=None, normalize_class_whitespace=False, volatile_regions=()):
        super().__init__(volatile_ads, normalize_class_whitespace, volatile_regions)
        self._base = base
        self._canonical = canonical
        self.related_stack = []
        self.related_current = None
        self.stripped_related = []

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        void = tag in {'meta','link','img','input','br','hr','source','wbr','area','base','embed','param','track','col'}
        if not self.ad_stack and not self.region_stack:
            classes = a.get('class', '').split()
            is_related_root = (
                not self.related_stack
                and tag in {'div', 'section', 'aside', 'nav'}
                and 'body' in self.stack
                and not any(t in self.stack for t in ['head', 'script', 'style', 'noscript'])
                and any(RELATED_CARDS_CLASS.fullmatch(tok) for tok in classes)
            )
            if self.related_stack or is_related_root:
                if is_related_root:
                    self.related_current = {'text': [], 'links': []}
                protected = ' '.join(str(a.get(k, '')) for k in ['id', 'class', 'aria-label', 'data-testid']).lower()
                require(
                    tag in RELATED_CARDS_TAGS
                    and not any(tok in protected for tok in ['reader-survey','readersurvey','reader survey','affiliate','tested','testing','byline']),
                    'Protected or unsupported content inside related-cards container: <' + tag + '>',
                )
                if tag == 'a':
                    href = normalize(a.get('href', ''), self._base, self._canonical)
                    canon_prefix = self._canonical.rstrip('/') + '/'
                    require(
                        bool(href) and (
                            (href.startswith('/') and not href.startswith('//') and '..' not in href)
                            or (href.startswith(canon_prefix) and '..' not in href[len(canon_prefix):])
                        ),
                        'Non-internal link inside related-cards container: ' + href,
                    )
                    self.related_current['links'].append(href)
                if not void:
                    self.related_stack.append(tag)
                return
        super().handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag in {'meta','link','img','input','br','hr','source','wbr','area','base','embed','param','track','col'}:
            return
        if self.related_stack:
            require(tag in self.related_stack, 'Unterminated related-cards container')
            self.related_stack = self.related_stack[:len(self.related_stack) - 1 - self.related_stack[::-1].index(tag)]
            if not self.related_stack:
                self.stripped_related.append({
                    'text': clean(' '.join(self.related_current['text'])),
                    'links': self.related_current['links'],
                })
                self.related_current = None
            return
        super().handle_endtag(tag)

    def handle_data(self, data):
        if self.related_stack:
            text_clean = clean(data)
            if text_clean:
                in_link = 'a' in self.related_stack
                in_heading = ('h2' in self.related_stack or 'h3' in self.related_stack) and set(self.related_stack[1:]) <= {'header','div','h2','h3','span','strong','em'}
                in_toggle = 'button' in self.related_stack and RELATED_CARDS_TOGGLE_RE.fullmatch(text_clean) is not None
                require(in_link or in_heading or in_toggle, 'Visible text outside link or heading inside related-cards container')
            self.related_current['text'].append(data)
            return
        super().handle_data(data)


def _parse_stripping_related_cards(html, route, base, canonical):
    require(re.search(r'</body\s*>', html, re.I) and re.search(r'</html\s*>\s*$', html, re.I), 'Incomplete full-page capture')
    p = _RelatedCardsStrippingPage(
        base, canonical,
        route.get('volatileThirdPartyAds'),
        route.get('normalizeClassTokenWhitespace') is True,
        route.get('volatileRenderRegions') or list(VOLATILE_RENDER_REGIONS.keys()),
    )
    p.feed(html)
    require(not p.ad_stack and not p.region_stack and not p.related_stack and p.closed_body and p.closed_html, 'Incomplete related-cards parse')
    semantic = normalize({
        'text': clean(' '.join(p.text)),
        'h1': clean(' '.join(p.headings)),
        'title': clean(''.join(p.title)),
        'canonical': p.canonical,
        'meta': p.meta,
        'links': p.links,
        'schema': p.schemas,
        'structure': p.structure,
    }, base, canonical)
    return semantic, p.stripped_related + p.excluded_regions


def _matches_ignoring_related_cards(approved, live, path):
    m_route = next((r for r in approved['manifest']['routes'] if r['path'] == path), None)
    a_row = next((r for r in approved['routes'] if r['path'] == path), None)
    b_row = next((r for r in live['routes'] if r['path'] == path), None)
    if not m_route or not a_row or not b_row:
        return False
    if not (a_row.get('htmlFile') and a_row.get('htmlSha256') and b_row.get('htmlFile') and b_row.get('htmlSha256')):
        return False
    try:
        a_html = _read_captured_blob(a_row['htmlFile'], a_row['htmlSha256']).decode('utf-8')
        b_html = _read_captured_blob(b_row['htmlFile'], b_row['htmlSha256']).decode('utf-8')
        explore_re = re.compile(r'(<section[^>]*>\s*<h2[^>]*>\s*Explore This Topic\s*</h2>.*?)(</section>)', re.S | re.I)
        li_re = re.compile(r'\s*<li\b[^>]*>.*?</li>', re.S | re.I)
        extra_b = []
        ma = explore_re.search(a_html)
        mb = explore_re.search(b_html)
        if ma and mb:
            a_lis = set(li_re.findall(ma.group(1)))
            def _strip_added_li(m_li):
                item = m_li.group(0)
                if item in a_lis:
                    return item
                links = re.findall(r'href=["\']([^"\']+)["\']', item, re.I)
                if not links or any(not (l.startswith('/') and not l.startswith('//') and '..' not in l) for l in links):
                    return item
                extra_b.append({'text': clean(re.sub(r'<[^>]+>', ' ', item)), 'links': links})
                return ''
            new_b_sec = li_re.sub(_strip_added_li, mb.group(1)) + mb.group(2)
            b_html = b_html[:mb.start()] + new_b_sec + b_html[mb.end():]
        rel_reading_re = re.compile(r'(<section[^>]*>\s*<h2[^>]*>\s*Related Reading\s*</h2>.*?)(</section>)', re.S | re.I)
        ra = rel_reading_re.search(a_html)
        rb = rel_reading_re.search(b_html)
        if ra and rb:
            a_items = li_re.findall(ra.group(1))
            b_items = li_re.findall(rb.group(1))
            a_set = set(a_items)
            b_set = set(b_items)
            def _is_safe_related_li(item):
                if re.search(r'\b(?:reader-?survey|affiliate|tested|testing|byline)\b', item, re.I):
                    return None
                tags = re.findall(r'<\s*/?\s*([a-z0-9]+)\b', item, re.I)
                if any(t.lower() not in {'li', 'a', 'p', 'span', 'strong', 'em', 'b', 'i', 'small', 'time', 'br'} for t in tags):
                    return None
                links = re.findall(r'href=["\']([^"\']+)["\']', item, re.I)
                if not links or any(not (l.startswith('/') and not l.startswith('//') and '..' not in l) for l in links):
                    return None
                return {'text': clean(re.sub(r'<[^>]+>', ' ', item)), 'links': links}
            a_stripped = []
            def _filter_a_li(m_li):
                item = m_li.group(0)
                if item in b_set:
                    return item
                entry = _is_safe_related_li(item)
                if entry is None:
                    return item
                a_stripped.append(entry)
                return ''
            def _filter_b_li(m_li):
                item = m_li.group(0)
                if item in a_set:
                    return item
                entry = _is_safe_related_li(item)
                if entry is None:
                    return item
                extra_b.append(entry)
                return ''
            new_a_rel = li_re.sub(_filter_a_li, ra.group(1)) + ra.group(2)
            new_b_rel = li_re.sub(_filter_b_li, rb.group(1)) + rb.group(2)
            if a_stripped or len(extra_b) > 0:
                a_html = a_html[:ra.start()] + new_a_rel + a_html[ra.end():]
                b_html = b_html[:rb.start()] + new_b_rel + b_html[rb.end():]
        read_next_re = re.compile(
            r'(<section[^>]*>\s*<div[^>]*>\s*<h2[^>]*>\s*Read next\s*</h2>\s*<div class=["\']cards["\']>\s*)(.*?)(\s*</div>)',
            re.S | re.I,
        )
        card_re = re.compile(r'<article class=["\']card["\'][^>]*>.*?</article>', re.S | re.I)
        rna = read_next_re.search(a_html)
        rnb = read_next_re.search(b_html)
        if rna and rnb:
            a_cards = card_re.findall(rna.group(2))
            b_cards = card_re.findall(rnb.group(2))
            if (
                a_cards
                and sorted(a_cards) == sorted(b_cards)
                and not card_re.sub('', rna.group(2)).strip()
                and not card_re.sub('', rnb.group(2)).strip()
            ):
                card_entries = []
                valid_cards = True
                for item in b_cards:
                    links = re.findall(r'href=["\']([^"\']+)["\']', item, re.I)
                    if not links or any(not (l.startswith('/') and not l.startswith('//') and '..' not in l) for l in links):
                        valid_cards = False
                        break
                    card_entries.append({'text': clean(re.sub(r'<[^>]+>', ' ', item)), 'links': links})
                if valid_cards:
                    extra_b.extend(card_entries)
                    b_html = b_html[:rnb.start(2)] + ''.join(a_cards) + b_html[rnb.end(2):]
        # Owner decision 2026-12-07: the site-wide <footer> link map (e.g. "top
        # guides per hub") is navigation that changes whenever any page publishes,
        # independent of the reviewed page. Differing footer <li> items that are a
        # plain internal link are ignored on both sides; every other footer byte
        # (and the whole page body) stays in the fingerprint, and added live items
        # are still screened below for forbiddenText / testing / affiliate labels.
        footer_re = re.compile(r'<footer\b[^>]*>.*?</footer>', re.S | re.I)
        fa = footer_re.search(a_html)
        fb = footer_re.search(b_html)
        a_footer_stripped = []
        if fa and fb and fa.group(0) != fb.group(0):
            fa_items = set(li_re.findall(fa.group(0)))
            fb_items = set(li_re.findall(fb.group(0)))
            def _safe_footer_li(item):
                tags = re.findall(r'<\s*/?\s*([a-z0-9]+)\b', item, re.I)
                if any(t.lower() not in {'li', 'a', 'span', 'strong', 'em', 'b', 'i', 'small'} for t in tags):
                    return None
                links = re.findall(r'href=["\']([^"\']+)["\']', item, re.I)
                if len(links) != 1 or not (links[0].startswith('/') and not links[0].startswith('//') and '..' not in links[0]):
                    return None
                return {'text': clean(re.sub(r'<[^>]+>', ' ', item)), 'links': links}
            def _footer_filter(keep, sink):
                def _f(m_li):
                    item = m_li.group(0)
                    if item in keep:
                        return item
                    entry = _safe_footer_li(item)
                    if entry is None:
                        return item
                    sink.append(entry)
                    return ''
                return _f
            new_fa = li_re.sub(_footer_filter(fb_items, a_footer_stripped), fa.group(0))
            footer_extra_b = []
            new_fb = li_re.sub(_footer_filter(fa_items, footer_extra_b), fb.group(0))
            a_html = a_html[:fa.start()] + new_fa + a_html[fa.end():]
            fb2 = footer_re.search(b_html)
            b_html = b_html[:fb2.start()] + new_fb + b_html[fb2.end():]
            extra_b.extend(footer_extra_b)
        a_sem, a_rel = _parse_stripping_related_cards(a_html, m_route, approved['baseUrl'], approved['manifest']['canonicalBase'])
        b_sem, b_rel = _parse_stripping_related_cards(b_html, m_route, live['baseUrl'], live['manifest']['canonicalBase'])
        a_rel.extend(a_footer_stripped)
        b_rel.extend(extra_b)
    except (OSError, UnicodeDecodeError, ValueError):
        return False
    if not a_rel and not b_rel:
        return False
    for region in b_rel:
        for phrase in m_route.get('forbiddenText', []):
            if phrase.casefold() in region['text'].casefold():
                return False
        for _, pattern in VOLATILE_REGION_TEXT_CHECKS:
            if re.search(pattern, region['text'], re.I):
                return False
    return digest(publication_semantic(a_sem)) == digest(publication_semantic(b_sem))


# ---------------------------------------------------------------------------
# Reviewed shared-template drift (owner fix, 2026-12-02).
# A shared layout commit from ANOTHER job can land on the default branch after
# a page's independent approval and before its deployment. The page copy is
# unchanged but its live fingerprint differs, and a capped page has no audit
# round left to re-approve it. This narrow path accepts such a difference only
# when ALL of the following hold, without consuming a content-review round:
#   * the SAME independent reviewer (never the manifest author) signs a
#     `template-drift-acceptance-v1` artifact bound to the approved snapshot,
#     the exact review and each route's approved/live semantic digests;
#   * every named commit is a real template/style-only commit (allowlisted
#     paths), is an ancestor of the deployed commit, is not the publication
#     commit, shares no files with it, and was committed after approval capture;
#   * mechanically, title, H1, canonical, metadata, links and JSON-LD are
#     identical, the visible word multiset is identical (copy may only move),
#     and the live render hides nothing new.
# Content, data, schema, link or route-logic changes can never pass here.
# ---------------------------------------------------------------------------
TEMPLATE_DRIFT_KIND = 'template-drift-acceptance-v1'
TEMPLATE_DRIFT_PATHS = (
    re.compile(r'^src/components/.+\.(?:tsx|jsx|ts|js|scss|css)$'),
    re.compile(r'^src/layouts/.+\.(?:tsx|jsx|ts|js|scss|css)$'),
    re.compile(r'^src/styles/.+\.(?:scss|css)$'),
    re.compile(r'^(?!data/|src/data/|src/utils/|src/pages/|src/lib/|public/|content/).+\.(?:scss|css)$'),
)
TEMPLATE_DRIFT_IDENTICAL = ('title', 'h1', 'canonical', 'meta', 'links', 'schema')
_HIDING_CLASS = re.compile(r'^(?:hidden|sr-only|visually-hidden|invisible|d-none)$', re.I)
_HIDING_STYLE = re.compile(r'display\s*:\s*none|visibility\s*:\s*hidden', re.I)


def _git(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True, timeout=60)


def _git_commit_files(root, sha):
    out = _git(root, 'diff-tree', '--no-commit-id', '--name-only', '-r', '--root', sha)
    require(out.returncode == 0, f'Template commit {sha} is not available in this repository')
    return [line for line in out.stdout.splitlines() if line.strip()]


def _git_is_ancestor(root, ancestor, descendant):
    return _git(root, 'merge-base', '--is-ancestor', ancestor, descendant).returncode == 0


def _git_commit_time(root, sha):
    out = _git(root, 'show', '-s', '--format=%cI', sha)
    require(out.returncode == 0 and out.stdout.strip(), f'Cannot read commit time for {sha}')
    return dt.datetime.fromisoformat(out.stdout.strip().replace('Z', '+00:00'))


def _hidden_count(structure):
    n = 0
    for _tag, attributes in structure or []:
        attributes = attributes or {}
        if 'hidden' in attributes or str(attributes.get('aria-hidden', '')).lower() == 'true':
            n += 1
        elif any(_HIDING_CLASS.fullmatch(tok) for tok in str(attributes.get('class', '')).split()):
            n += 1
        elif _HIDING_STYLE.search(str(attributes.get('style', ''))):
            n += 1
    return n


def template_drift_invariants(approved_semantic, live_semantic):
    """Mechanical copy-preservation checks. Returns a list of failures (empty = holds)."""
    from collections import Counter
    a = publication_semantic(approved_semantic)
    b = publication_semantic(live_semantic)
    failures = [f'{key} changed' for key in TEMPLATE_DRIFT_IDENTICAL if digest(a.get(key)) != digest(b.get(key))]
    if Counter(str(a.get('text', '')).split()) != Counter(str(b.get('text', '')).split()):
        failures.append('visible words changed (only reordering is allowed)')
    if _hidden_count(b.get('structure')) > _hidden_count(a.get('structure')):
        failures.append('live render hides elements the approved render did not')
    return failures


def _verify_template_commits(root, commits, deployed_commit, approved_captured_at):
    require(isinstance(commits, list) and commits, 'Template drift needs at least one templateCommits entry')
    require(re.fullmatch('[0-9a-f]{40}', str(deployed_commit or '')) is not None,
            'Template drift needs the full deployed publication commit')
    captured = dt.datetime.fromisoformat(str(approved_captured_at).replace('Z', '+00:00'))
    publication_files = set(_git_commit_files(root, deployed_commit))
    for sha in commits:
        require(re.fullmatch('[0-9a-f]{40}', str(sha)) is not None, f'Template commit must be a full SHA: {sha}')
        require(sha != deployed_commit, 'The publication commit itself cannot be accepted as template drift')
        files = _git_commit_files(root, sha)
        require(files, f'Template commit {sha} changes no files')
        bad = [f for f in files if not any(p.fullmatch(f) for p in TEMPLATE_DRIFT_PATHS)]
        require(not bad, f'Template commit {sha} touches non-template files: {bad}')
        overlap = sorted(publication_files & set(files))
        require(not overlap, f'Template commit {sha} shares files with the publication commit: {overlap}')
        require(_git_is_ancestor(root, sha, deployed_commit),
                f'Template commit {sha} is not contained in deployed commit {deployed_commit}')
        require(_git_commit_time(root, sha) > captured,
                f'Template commit {sha} predates the approved capture; the approved render should already include it')


def template_drift_skeleton(approved, live, review, template_commits, deployed_commit, root=None):
    """Mechanical facts for the independent reviewer. Never fills a verdict or evidence."""
    root = Path(root or Path(__file__).resolve().parents[2]).resolve()
    review_check(approved, review); valid_snapshot(live)
    require(approved['manifest'] == live['manifest'], 'Live manifest differs from approved scope')
    _verify_template_commits(root, template_commits, deployed_commit, approved['capturedAt'])
    live_rows = {r['path']: r for r in live['routes']}
    routes = []
    for row in approved['routes']:
        live_row = live_rows.get(row['path'])
        require(live_row is not None, f"Live capture lacks {row['path']}")
        a_digest = digest(publication_semantic(row['semantic']))
        b_digest = digest(publication_semantic(live_row['semantic']))
        if a_digest == b_digest:
            continue
        failures = template_drift_invariants(row['semantic'], live_row['semantic'])
        require(not failures, f"{row['path']} is not a template-only difference: {failures}")
        routes.append({'path': row['path'], 'approvedSemanticDigest': a_digest, 'liveSemanticDigest': b_digest,
                       'verdict': '', 'evidence': ''})
    require(routes, 'No route differs; template drift acceptance is unnecessary')
    return {'kind': TEMPLATE_DRIFT_KIND, 'reviewer': '', 'approvedSnapshotSha256': approved['snapshotSha256'],
            'reviewSha256': digest(review), 'templateCommits': list(template_commits),
            'deployedCommit': deployed_commit, 'routes': routes}


def verify_template_drift(approved, live, review, acceptance, paths, deployed_commit, root=None):
    """Return the paths accepted as reviewed template-only drift, or raise."""
    root = Path(root or Path(__file__).resolve().parents[2]).resolve()
    require(acceptance.get('kind') == TEMPLATE_DRIFT_KIND, 'Unknown template drift acceptance kind')
    reviewer = acceptance.get('reviewer')
    require(reviewer and reviewer == review.get('reviewer'),
            'Template drift must be accepted by the same independent reviewer who approved the page')
    require(reviewer != approved['manifest'].get('author'), 'The page author cannot accept template drift')
    require(acceptance.get('approvedSnapshotSha256') == approved['snapshotSha256'],
            'Template drift acceptance is bound to a different approved snapshot')
    require(acceptance.get('reviewSha256') == digest(review), 'Template drift acceptance is bound to a different review')
    require(acceptance.get('deployedCommit') in (None, deployed_commit),
            'Template drift acceptance names a different deployed commit')
    _verify_template_commits(root, acceptance.get('templateCommits'), deployed_commit, approved['capturedAt'])
    accepted_rows = {r.get('path'): r for r in acceptance.get('routes') or []}
    a_rows = {r['path']: r for r in approved['routes']}
    b_rows = {r['path']: r for r in live['routes']}
    accepted = []
    for path in paths:
        row = accepted_rows.get(path)
        if row is None or path not in a_rows or path not in b_rows:
            continue
        require(row.get('verdict') == 'ACCEPT', f'{path}: template drift verdict must be ACCEPT')
        require(len(str(row.get('evidence') or '').strip()) >= 40, f'{path}: template drift evidence must be >=40 characters')
        require(row.get('approvedSemanticDigest') == digest(publication_semantic(a_rows[path]['semantic'])),
                f'{path}: acceptance does not match the approved render')
        require(row.get('liveSemanticDigest') == digest(publication_semantic(b_rows[path]['semantic'])),
                f'{path}: live render differs from the accepted live render')
        failures = template_drift_invariants(a_rows[path]['semantic'], b_rows[path]['semantic'])
        require(not failures, f'{path}: not a template-only difference: {failures}')
        accepted.append(path)
    return accepted


def _format_semantic_mismatch(mismatched, a_sem, b_sem):
    details = []
    for path in mismatched:
        sa, sb = a_sem.get(path, {}), b_sem.get(path, {})
        diff_keys = [k for k in sorted(set(sa) | set(sb)) if digest(sa.get(k)) != digest(sb.get(k))]
        details.append(f"{path}: {','.join(diff_keys) or 'missing'}")
    return 'Rendered content differs: ' + str(mismatched) + (' [' + '; '.join(details) + ']' if details else '')


def compare(approved, live, review, require_live=True, template_drift=None, deployed_commit=None, root=None):
    """Raise unless live matches approval. Returns paths accepted as reviewed template drift."""
    review_check(approved,review); valid_snapshot(live)
    if require_live:
        require(urlsplit(live['baseUrl']).scheme=='https' and live['baseUrl'].rstrip('/')==live['manifest']['canonicalBase'].rstrip('/'),'Live verification requires canonical production origin')
    require(approved['manifest']==live['manifest'],'Live manifest differs from approved scope')
    a_sem={r['path']:publication_semantic(r['semantic']) for r in approved['routes']}
    b_sem={r['path']:publication_semantic(r['semantic']) for r in live['routes']}
    a={p:digest(sem) for p,sem in a_sem.items()}; b={p:digest(sem) for p,sem in b_sem.items()}
    mismatched=[p for p in sorted(set(a)|set(b)) if a.get(p)!=b.get(p)]
    if mismatched:
        mismatched=[p for p in mismatched if not _matches_ignoring_related_cards(approved,live,p)]
    accepted=[]
    if mismatched and template_drift:
        accepted=verify_template_drift(approved,live,review,template_drift,mismatched,deployed_commit,root)
        mismatched=[p for p in mismatched if p not in accepted]
    require(not mismatched,_format_semantic_mismatch(mismatched,a_sem,b_sem))
    return accepted

def record(s, approved, review, commit, host, ledger, template_drift=None):
    require(re.fullmatch('[0-9a-f]{40}',commit) is not None and host.get('commit')==commit and host.get('status')=='live' and host.get('evidenceUrl') and host.get('verifiedAt'),'Verified host deployment evidence required')
    drift_paths=compare(approved,s,review,template_drift=template_drift,deployed_commit=commit)
    drift_record={'acceptanceSha256':digest(template_drift),'templateCommits':template_drift.get('templateCommits'),'reviewer':template_drift.get('reviewer')} if drift_paths else None
    if (review.get('jobId','').startswith('competitor-') and
            urlsplit(s['manifest']['canonicalBase']).hostname in ('layer3labs.io','www.layer3labs.io')):
        from importlib.util import module_from_spec,spec_from_file_location
        spec=spec_from_file_location('competitor_release_checks',Path(__file__).with_name('competitor-release-checks.py'))
        checks=module_from_spec(spec);spec.loader.exec_module(checks)
        output=Path(ledger).parent/'competitor-monitor'/'release-checks'/(s['snapshotSha256']+'.json')
        result=checks.verify(s,output)
        print('Release checks:',str(output),{k:sum(x['result']==k for x in result['links'].values()) for k in ('reachable','broken','unconfirmed')},
              'declared exclusion matches:',sum(len(row['matches']) for row in result['renderedExclusions'].values()))
    path=Path(ledger); prior=[json.loads(l) for l in path.read_text().splitlines() if l.strip()] if path.exists() else []
    output=[]
    for route in s['manifest']['routes']:
        if not route.get('growthFile'): continue
        growth_path=Path(route['growthFile']); require(not growth_path.is_absolute() and '..' not in growth_path.parts,'Growth file must be repository-relative')
        growth=read(growth_path)
        contribution=route.get('contributionId',route['growthFile'])
        previous=next((p for p in prior if p.get('path')==route['path'] and p.get('contributionId')==contribution and p.get('firstVerifiedLiveAt')),None)
        first=growth.get('firstVerifiedLiveAt') or (previous['firstVerifiedLiveAt'] if previous else s['capturedAt'])
        require(dt.datetime.fromisoformat(first.replace('Z','+00:00'))<=dt.datetime.fromisoformat(s['capturedAt'].replace('Z','+00:00')),'First live timestamp is in the future')
        day=dt.datetime.fromisoformat(first.replace('Z','+00:00')).date()+dt.timedelta(days=1)
        baseline=growth.get('baseline')
        if not isinstance(baseline,dict) or not baseline.get('status'):
            baseline={'status':'unavailable','reason':'No verified pre-change GSC extract in the run evidence; retry historical date-filtered extraction during the existing measurement routine.','priorSpecification':baseline}
        entry={'path':route['path'],'contributionId':contribution,'growthFile':route['growthFile'],'evidenceFile':route.get('evidenceFile'),'commit':commit,'status':'live-verified','firstVerifiedLiveAt':first,'verifiedAt':s['capturedAt'],'snapshotSha256':s['snapshotSha256'],'deployment':host,'baseline':baseline,'windows':{'days1to28':{'start':str(day),'end':str(day+dt.timedelta(days=27))},'days29to56':{'start':str(day+dt.timedelta(days=28)),'end':str(day+dt.timedelta(days=55))}}}
        if drift_record and route['path'] in drift_paths: entry['templateDrift']=drift_record
        growth.update(entry); save(growth_path,growth)
        if not any(p.get('path')==entry['path'] and p.get('contributionId')==contribution and p.get('snapshotSha256')==entry['snapshotSha256'] for p in prior): output.append(entry)
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('a') as f:
        for entry in output: f.write(json.dumps(entry,sort_keys=True)+'\n')
    review_policy=content_review_policy()
    if review_policy is not None: review_policy.mark_published(Path(__file__).resolve().parents[2],approved,review,commit,host)
    return len(output)

def inspect_pack(s, selected_routes=()):
    """Mechanical route summary and risk classification in one turn; never a verdict."""
    valid_snapshot(s)
    root = Path(__file__).resolve().parents[2]
    policy = content_review_policy()
    wanted = {r.rstrip('/') or '/' for r in selected_routes} if selected_routes else None
    spec_by_path = {r['path']: r for r in s['manifest']['routes']}
    origin_host = (urlsplit(s['manifest']['canonicalBase']).hostname or '').lower().removeprefix('www.')
    items = []
    for r in s['routes']:
        norm_path = r['path'].rstrip('/') or '/'
        if wanted is not None and norm_path not in wanted:
            continue
        sem = r.get('semantic', {})
        spec = spec_by_path.get(r['path'], {})
        links = sem.get('links', [])
        internal, external = [], []
        for href in links:
            u = urlsplit(href)
            host = (u.hostname or '').lower().removeprefix('www.')
            if not u.scheme or host == origin_host:
                internal.append(href)
            elif u.scheme in ('http', 'https'):
                external.append(href)
        schema_types = []
        schema_dates = []
        def walk_schema(node):
            if isinstance(node, dict):
                if '@type' in node:
                    schema_types.append(node['@type'])
                for dk in ('datePublished', 'dateModified'):
                    if dk in node:
                        schema_dates.append({dk: node[dk]})
                for child in node.values():
                    walk_schema(child)
            elif isinstance(node, list):
                for child in node:
                    walk_schema(child)
        walk_schema(sem.get('schema') if 'schema' in sem else sem.get('schemas', []))
        article_text = (sem.get('articleText') or sem.get('text') or '').strip()
        article_words = len(article_text.split())
        claimed_testing = bool(re.search(r'\btested\s+(?:and|&)\s+reviewed\s+by\b|\btested\s+guidance\b', sem.get('text', ''), re.I))
        entry = {
            'path': r['path'],
            'fingerprint': r['fingerprint'],
            'htmlFile': r.get('htmlFile'),
            'textFile': r.get('textFile'),
            'title': sem.get('title'),
            'h1': sem.get('h1'),
            'headings': sem.get('headings', []),
            'canonical': sem.get('canonical'),
            'meta': sem.get('meta', {}),
            'schemaTypes': schema_types,
            'schemaDates': schema_dates,
            'visibleDates': sem.get('dates', []),
            'articleWordCount': article_words,
            'articleTextPreview': article_text[:12000],
            'internalLinkCount': len(internal),
            'sampleInternalLinks': internal[:25],
            'externalLinkCount': len(external),
            'sampleExternalLinks': external[:25],
            'testingAttributionClaimed': claimed_testing,
        }
        if policy is not None:
            ctext = policy.claim_text(sem)
            prof = policy.profile(root, sem, spec.get('claimCategories', []), spec.get('reviewProfile'))
            entry['riskClassification'] = {
                'provisionalProfile': prof,
                'maximumRounds': (policy.audit_limit(policy.policy(root), prof) if hasattr(policy, 'audit_limit') else policy.LIMITS[prof]),
                'textSha256': policy.sha(ctext.encode()),
                'riskPassages': policy.flags(ctext),
                'requiredFactualChecks': policy.FACTS[prof],
            }
        items.append(entry)
    return {
        'snapshotSha256': s['snapshotSha256'],
        'canonicalBase': s['manifest']['canonicalBase'],
        'author': s['manifest']['author'],
        'routeCount': len(items),
        'routes': items,
        'scope': 'Mechanical surface and provisional risk scan only; read full rendered pages and raw sources for independent judgment.',
    }


_CANONICAL_PROBE_FILES = (
    'src/layouts/index.tsx',
    'src/layouts/Layout.astro',
    'src/layouts/BaseLayout.astro',
    'app/layout.tsx',
    'src/app/layout.tsx',
    'pages/_app.tsx',
    'src/pages/_app.tsx',
    'templates/_base.html.j2',
    'templates/base.html',
    'src/components/Layout.tsx',
    'src/components/SEO.astro',
    'src/components/BaseHead.astro',
    'src/lib/seo.ts',
    'src/lib/site.ts',
    'src/lib/jsonld.ts',
    'src/lib/testedPage.ts',
    'src/config.ts',
    'src/site.config.ts',
    'astro.config.mjs',
    'astro.config.ts',
    'next.config.js',
    'next.config.mjs',
    'server.py',
    'public/sitemap.xml',
    'public/sitemap-main.xml',
)


def _strip_code_comments(sample, suffix):
    if suffix in ('.xml', '.html', '.json'):
        return re.sub(r'<!--.*?-->', ' ', sample, flags=re.S)
    if suffix == '.py':
        return re.sub(r'(?m)^\s*#.*$', '', sample)
    return re.sub(
        r'''("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`)|/\*.*?\*/|//[^\n]*''',
        lambda m: m.group(1) if m.group(1) is not None else ' ',
        sample,
        flags=re.S,
    )


def detect_trailing_slash_mode(root):
    """Detect framework trailing-slash policy ('always', 'never', or None)."""
    root = Path(root).resolve()
    for rel in ('astro.config.mjs', 'astro.config.ts', 'next.config.js', 'next.config.mjs'):
        probe = root / rel
        if not probe.is_file():
            continue
        try:
            cleaned = _strip_code_comments(probe.read_text(errors='ignore')[:65536], probe.suffix)
        except OSError:
            continue
        m = re.search(r'\btrailingSlash\s*:\s*(?:[\'"](always|never|ignore)[\'"]|\b(true|false)\b)', cleaned)
        if m:
            if m.group(1) in ('always', 'never'):
                return m.group(1)
            if m.group(2) == 'true':
                return 'always'
            if m.group(2) == 'false':
                return 'never'
    return None


def normalize_site_route(root, route):
    """Normalize a route path to match the repository's trailingSlash configuration."""
    r = str(route or '').strip()
    if not r.startswith('/') or r == '/':
        return r
    last_seg = r.rstrip('/').rsplit('/', 1)[-1]
    if '.' in last_seg:
        return r
    mode = detect_trailing_slash_mode(root)
    if mode == 'always':
        return r.rstrip('/') + '/'
    if mode == 'never':
        return r.rstrip('/') or '/'
    return r


def detect_rendered_canonical_base(root):
    """Resolve the exact HTTPS canonical origin emitted by this repository's rendered HTML."""
    root = Path(root).resolve()
    allowed_hosts = []
    local_base = None
    local_cfg = root / '.claude/workflow-policy.local.json'
    if local_cfg.is_file():
        lc = read(local_cfg)
        if isinstance(lc.get('canonicalBase'), str) and lc['canonicalBase'].startswith('https://'):
            local_base = lc['canonicalBase'].rstrip('/')
            h = (urlsplit(local_base).hostname or '').lower()
            if h:
                allowed_hosts.append(h)
    crp_cfg_path = root / '.claude/content-review-policy.json'
    if crp_cfg_path.is_file():
        cc = read(crp_cfg_path)
        for h in (cc.get('canonicalHosts') or []):
            if isinstance(h, str) and h.strip():
                allowed_hosts.append(h.strip().lower())
    known_apexes = {h.removeprefix('www.') for h in allowed_hosts if h}
    if known_apexes:
        explicit_re = re.compile(
            r'\b(?:site|SITE_URL|SITE_ORIGIN|CANONICAL_BASE|canonicalBase)\s*[:=]\s*[\'"]https://([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})(?=[/"\'\s<>`$)]|$)'
        )
        url_re = re.compile(r'https://([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})(?=[/"\'\s<>`$)]|$)')
        cleaned_samples = []
        for rel in _CANONICAL_PROBE_FILES:
            probe = root / rel
            if not probe.is_file():
                continue
            try:
                raw_sample = probe.read_text(errors='ignore')[:65536]
            except OSError:
                continue
            cleaned = _strip_code_comments(raw_sample, probe.suffix)
            cleaned_samples.append(cleaned)
            for m in explicit_re.finditer(cleaned):
                cand = m.group(1).lower()
                if cand in allowed_hosts or cand.removeprefix('www.') in known_apexes:
                    return 'https://' + cand
        for cleaned in cleaned_samples:
            for m in url_re.finditer(cleaned):
                cand = m.group(1).lower()
                if cand in allowed_hosts or cand.removeprefix('www.') in known_apexes:
                    return 'https://' + cand
    if local_base:
        return local_base
    if allowed_hosts:
        non_www = [h for h in allowed_hosts if not h.startswith('www.')]
        return 'https://' + (non_www[0] if non_www else allowed_hosts[0])
    return None


def _journal_base_candidates(root, canonical_base, rev, r_item, policy):
    """Return ordered deduplicated HTTPS canonical bases to inspect a route's review journal."""
    bases = []
    rb = r_item.get('reviewBudget') if isinstance(r_item, dict) else None
    if isinstance(rb, dict) and isinstance(rb.get('path'), str) and rb['path'].strip():
        try:
            adm_path = Path(rb['path'].strip())
            if not adm_path.is_absolute():
                adm_path = (root / adm_path).resolve()
            if adm_path.is_file():
                adm = read(adm_path)
                adm_base = str(((adm.get('identity') or {}).get('canonicalBase')) or '').strip().rstrip('/')
                if adm_base.startswith('https://'):
                    bases.append(adm_base)
        except Exception:
            pass
    for raw in (canonical_base, (rev or {}).get('canonicalBase')):
        b = str(raw or '').strip().rstrip('/')
        if b.startswith('https://'):
            bases.append(b)
    if policy is not None and (root / '.claude/content-review-policy.json').is_file():
        try:
            for h in (policy.policy(root).get('canonicalHosts') or []):
                if isinstance(h, str) and h.strip():
                    bases.append('https://' + h.strip().lower().rstrip('/'))
        except Exception:
            pass
    for b in list(bases):
        host = (urlsplit(b).hostname or '').lower()
        if host.startswith('www.'):
            bases.append('https://' + host.removeprefix('www.'))
        elif host:
            bases.append('https://www.' + host)
    return list(dict.fromkeys(bases))


def _filter_rework_routes(root, routes_list, only_rework_from, canonical_base):
    if not only_rework_from:
        return routes_list
    rev_path = Path(only_rework_from)
    if not rev_path.is_absolute():
        rev_path = (root / rev_path).resolve()
    rev = read(rev_path)
    policy = content_review_policy()
    rework_norms = set()
    for r_item in (rev.get('routes') or []):
        if not isinstance(r_item, dict) or r_item.get('verdict') != 'FAIL':
            continue
        r_raw = str(r_item.get('path') or '').strip()
        if not r_raw.startswith('/'):
            continue
        r_norm = r_raw.rstrip('/') or '/'
        exhausted = False
        if policy is not None:
            for cand_base in _journal_base_candidates(root, canonical_base, rev, r_item, policy):
                try:
                    with policy.Journal(root, cand_base, r_norm) as journal:
                        cyc = journal.cycle
                    if cyc is not None:
                        last_r = policy.last_authoritative_round(cyc)
                        max_r = cyc.get('maximumRounds', policy.audit_limit(policy.policy(root), cyc['profile'], cyc.get('lastRiskAssessment')))
                        used_r = last_r.get('number', len(cyc.get('rounds', [])))
                        if last_r.get('status') == 'complete' and used_r >= max_r:
                            exhausted = True
                            break
                except Exception:
                    continue
        if not exhausted:
            rework_norms.add(r_norm)
    filtered = [r for r in routes_list if (r.rstrip('/') or '/') in rework_norms]
    require(bool(filtered), 'No rework-eligible FAIL routes (roundsRemaining > 0) found in ' + str(only_rework_from))
    return filtered


def _enforce_write_scope(root, approval_manifest_path, prior_review=None):
    gates_path = Path(__file__).with_name('mindmap-gates.py')
    if not gates_path.is_file():
        return
    import importlib.util
    spec = importlib.util.spec_from_file_location('rendered_scope_guard', gates_path)
    gates = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gates)
    if hasattr(gates, 'check_write_scope'):
        rel_man = str(Path(approval_manifest_path).resolve().relative_to(root.resolve())) if Path(approval_manifest_path).resolve().is_relative_to(root.resolve()) else str(approval_manifest_path)
        rel_rev = None
        if prior_review:
            pr = Path(prior_review).resolve()
            rel_rev = str(pr.relative_to(root.resolve())) if pr.is_relative_to(root.resolve()) else str(prior_review)
        res = gates.check_write_scope(root, rel_man, prior_review=rel_rev, fix=False)
        require(res.get('status') == 'PASS', 'Out-of-scope write modifications detected before capture: ' + json.dumps(res.get('violations') or []))


def init_manifest(approval_manifest_path, author, out_path, root=None, explicit_routes=(),
                  claim_categories=('ordinary',), canonical_base=None, volatile_ads=None, volatile_regions=(),
                  only_rework_from=None):
    """Generate a validated capture-manifest.json directly from approval-manifest.json in 1 command."""
    root = Path(root or Path(__file__).resolve().parents[2]).resolve()
    require(not Path(out_path).exists(), 'Capture manifest output already exists; choose a new path: ' + str(out_path))
    require(isinstance(author, str) and author.strip(), 'Provide a non-empty --author identity')
    plan = read(approval_manifest_path)

    resolved_base = canonical_base or detect_rendered_canonical_base(root)
    require(bool(resolved_base) and resolved_base.startswith('https://'),
            'Cannot resolve HTTPS canonicalBase; pass --canonical-base explicitly')

    if explicit_routes:
        routes_list = [r.strip() for r in explicit_routes if r and r.strip()]
    else:
        routes_list = []
        for act in plan.get('actions', []):
            if not isinstance(act, dict) or act.get('bucket') == 'consolidation advisory':
                continue
            target = str(act.get('target') or '').strip()
            if target.startswith('/'):
                clean_route = target.split('#', 1)[0].split('?', 1)[0]
                if clean_route:
                    routes_list.append(clean_route)
        for brief in plan.get('newPageBriefs', []):
            if isinstance(brief, dict):
                target = str(brief.get('target') or '').strip()
                if target.startswith('/'):
                    routes_list.append(target.split('#', 1)[0].split('?', 1)[0])
                links = brief.get('links')
                if isinstance(links, dict):
                    for l_item in (links.get('inbound') or []):
                        if isinstance(l_item, dict):
                            src = str(l_item.get('source') or '').strip()
                            if src.startswith('/'):
                                clean_src = src.split('#', 1)[0].split('?', 1)[0]
                                if clean_src:
                                    routes_list.append(clean_src)
                inbound = brief.get('inboundLinks')
                if isinstance(inbound, dict):
                    for l_item in (inbound.get('placements') or []):
                        if isinstance(l_item, dict):
                            src = str(l_item.get('source') or '').strip()
                            if src.startswith('/'):
                                clean_src = src.split('#', 1)[0].split('?', 1)[0]
                                if clean_src:
                                    routes_list.append(clean_src)
        routes_list = [normalize_site_route(root, r) for r in routes_list]
    if only_rework_from:
        routes_list = _filter_rework_routes(root, routes_list, only_rework_from, resolved_base.rstrip('/'))
    deduped = list(dict.fromkeys(routes_list))
    require(bool(deduped), 'No route paths starting with "/" found in approval-manifest.json; pass --route /actual-route')

    cats = list(claim_categories) if claim_categories else ['ordinary']
    eff_volatile_regions = list(volatile_regions) if volatile_regions else (
        ['latest-briefings'] if 'banthebots.org' in resolved_base.lower() else []
    )
    route_objs = []
    for rp in deduped:
        entry = {'path': rp, 'claimCategories': cats}
        if volatile_ads:
            entry['volatileThirdPartyAds'] = volatile_ads
        if eff_volatile_regions:
            entry['volatileRenderRegions'] = list(dict.fromkeys(eff_volatile_regions))
        route_objs.append(entry)

    manifest = {
        'workflowKind': 'mindmap-pass',
        'author': author.strip(),
        'canonicalBase': resolved_base.rstrip('/'),
        'routes': route_objs,
    }
    if isinstance(plan.get('jobId'), str) and plan['jobId'].strip():
        manifest['jobId'] = plan['jobId'].strip()
    validate_manifest(manifest)
    save(str(out_path), manifest)
    return manifest


def capture_local(manifest_path, run_id, out, dom_dir=None, build=False, root=None,
                  auto_manifest=None, author=None, explicit_routes=(), claim_categories=('ordinary',),
                  only_rework_from=None, skip_scope_check=False):
    """One-shot build (optional) + owned loopback preview + complete capture + stop."""
    import importlib.util
    root = Path(root or Path(__file__).resolve().parents[2]).resolve()
    if auto_manifest and not skip_scope_check:
        _enforce_write_scope(root, auto_manifest, prior_review=only_rework_from)
    if auto_manifest and not Path(manifest_path).exists():
        require(bool(author), 'Pass --author <WRITER_ACTOR> when using --auto-manifest')
        init_manifest(
            auto_manifest, author, manifest_path, root=root,
            explicit_routes=explicit_routes, claim_categories=claim_categories,
            only_rework_from=only_rework_from,
        )
    manifest = read(manifest_path)
    validate_manifest(manifest)
    require(not Path(out).exists() and not Path(out).with_suffix('').exists(),
            'Capture output is immutable. Use a new versioned output path; never overwrite a reserved snapshot or its HTML.')
    if dom_dir:
        missing = [r['path'] for r in manifest['routes'] if not (Path(dom_dir) / r['path'].lstrip('/') / 'index.html').is_file()]
        require(not missing, '--dom-dir is existing hydrated DOM input, not an output directory. Save every route first; omit it for complete server-rendered HTTP HTML. Missing routes: ' + ', '.join(missing))
    preview_path = Path(__file__).with_name('preview-session.py')
    require(preview_path.is_file(), 'Missing preview-session.py helper')
    spec = importlib.util.spec_from_file_location('owned_preview_session', preview_path)
    preview_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(preview_mod)
    env = preview_mod._node20_env() if hasattr(preview_mod, '_node20_env') else dict(os.environ)
    kind = preview_mod.framework(root)
    if kind not in ('wsgi', 'static-root'):
        marker = root / ('.next/BUILD_ID' if kind == 'next' else 'dist/index.html')
        if (build or not marker.is_file()) and (root / 'package.json').is_file():
            if not (root / 'node_modules').is_dir():
                install_cmd = ['npm', 'ci', '--prefer-offline', '--no-audit', '--no-fund'] if (root / 'package-lock.json').is_file() else ['npm', 'install', '--prefer-offline', '--no-audit', '--no-fund']
                inst = subprocess.run(install_cmd, cwd=str(root), env=env, capture_output=True, text=True)
                require(inst.returncode == 0, 'Dependency install failed before capture: ' + (inst.stderr or inst.stdout)[-800:])
            done = subprocess.run(['npm', 'run', 'build'], cwd=str(root), env=env, capture_output=True, text=True)
            require(done.returncode == 0, 'Production build failed before capture: ' + (done.stderr or done.stdout)[-800:])
    first_route = manifest['routes'][0]['path'] if manifest.get('routes') else '/'
    meta = preview_mod.start(root, run_id, first_route)
    try:
        prev_cwd = Path.cwd()
        os.chdir(str(root))
        try:
            snap = capture(manifest, meta['baseUrl'], out, dom_dir)
            valid_snapshot(snap)
        finally:
            os.chdir(str(prev_cwd))
    finally:
        preview_mod.stop(root, meta)
    return snap


def _cdn_retry_delays():
    raw = os.environ.get('RENDERED_AUDIT_CDN_RETRY_DELAYS', '15,30,45').strip()
    if not raw:
        return []
    out = []
    for part in raw.split(','):
        try:
            val = float(part.strip())
            if val >= 0:
                out.append(val)
        except ValueError:
            continue
    return out[:5]


def record_pairs(handoff_path, base_url, out_dir, commit, deployment_evidence_path, ledger_path, root=None, template_drift_paths=()):
    """Capture live, compare, and record deployment across single-pair OR multi-pair (reviewPairs) handoffs in 1 command."""
    root = Path(root or Path(__file__).resolve().parents[2]).resolve()
    h = read(handoff_path)
    host = read(deployment_evidence_path)
    drift_by_snapshot = {}
    for drift_path in template_drift_paths or ():
        drift = read(drift_path)
        drift_by_snapshot[drift.get('approvedSnapshotSha256')] = drift
    out_base = Path(out_dir)
    out_base.mkdir(parents=True, exist_ok=True)
    raw_pairs = h.get('reviewPairs') or [{'snapshot': h['snapshot'], 'review': h['review']}]
    total = 0
    results = []
    target_base = base_url or h['canonicalBase']
    can_cdn_retry = (
        host.get('status') == 'live'
        and urlsplit(target_base).scheme == 'https'
        and urlsplit(target_base).hostname not in ('127.0.0.1', 'localhost')
    )
    failed_pairs = []
    for idx, pair in enumerate(raw_pairs, 1):
        s_ref = pair['snapshot']
        r_ref = pair['review']
        s_path = (root / s_ref['path']).resolve() if isinstance(s_ref, dict) else Path(s_ref).resolve()
        r_path = (root / r_ref['path']).resolve() if isinstance(r_ref, dict) else Path(r_ref).resolve()
        approved = read(s_path)
        rev = read(r_path)
        drift = drift_by_snapshot.get(approved.get('snapshotSha256'))
        live_out = out_base / f'live-snapshot-pair-{idx}.json'
        if live_out.exists() or live_out.with_suffix('').exists():
            live_out = out_base / f'live-snapshot-pair-{idx}-{int(dt.datetime.now().timestamp())}.json'
        live_snap = capture(approved['manifest'], target_base, str(live_out), approved.get('domDir'))
        valid_snapshot(live_snap)
        n = None
        pair_err = None
        try:
            n = record(live_snap, approved, rev, commit, host, ledger_path, *([drift] if drift else []))
        except ValueError as err:
            if not (can_cdn_retry and str(err).startswith('Rendered content differs:')):
                pair_err = err
            else:
                last_err = err
                for attempt, delay in enumerate(_cdn_retry_delays(), 1):
                    print(f'rendered-audit: CDN edge cache lag suspected after verified deploy ({err}); retrying with cache-bust in {delay}s (attempt {attempt})...', file=sys.stderr)
                    if delay > 0:
                        time.sleep(delay)
                    retry_out = out_base / f'live-snapshot-pair-{idx}-retry-{attempt}-{int(time.time()*1000)}.json'
                    live_snap = capture(approved['manifest'], target_base, str(retry_out), approved.get('domDir'), cache_bust=True)
                    valid_snapshot(live_snap)
                    try:
                        n = record(live_snap, approved, rev, commit, host, ledger_path, *([drift] if drift else []))
                        live_out = retry_out
                        break
                    except ValueError as retry_err:
                        if not str(retry_err).startswith('Rendered content differs:'):
                            last_err = retry_err
                            break
                        last_err = retry_err
                if n is None:
                    pair_err = last_err
        if pair_err is not None:
            failed_pairs.append(f"pair-{idx} ({[r['path'] for r in approved.get('routes', [])]}): {pair_err}")
            continue
        total += n
        results.append({
            'pairIndex': idx,
            'routes': [r['path'] for r in approved['routes']],
            'liveSnapshot': str(live_out),
            'recorded': n,
        })
    if failed_pairs:
        raise ValueError(
            f"Recorded {len(results)}/{len(raw_pairs)} pair(s) ({total} route(s)); {len(failed_pairs)} pair(s) failed: "
            + '; '.join(failed_pairs)
        )
    return {'status': 'PASS', 'pairsVerified': len(results), 'recordsAppended': total, 'pairs': results}


def main(argv=None):
    parser=argparse.ArgumentParser(); sub=parser.add_subparsers(dest='command',required=True)
    p=sub.add_parser('init-manifest'); p.add_argument('--approval-manifest',required=True); p.add_argument('--author',required=True); p.add_argument('--out',required=True); p.add_argument('--route',action='append',default=[]); p.add_argument('--claim-category',action='append',default=[]); p.add_argument('--canonical-base'); p.add_argument('--volatile-ads'); p.add_argument('--volatile-region',action='append',default=[],help='Opt every route into a known first-party rolling-feed region, e.g. latest-briefings'); p.add_argument('--only-rework-from',help='Prior review JSON path to emit ONLY rework-eligible FAIL routes')
    p=sub.add_parser('capture'); p.add_argument('--manifest',required=True); p.add_argument('--base-url',required=True); p.add_argument('--out',required=True); p.add_argument('--dom-dir',help='Existing hydrated DOM input by route; not an output directory. Omit for complete server-rendered HTTP HTML.'); p.add_argument('--cache-bust',action='store_true',help='Append cache-busting query token on non-local HTTPS fetches')
    p=sub.add_parser('capture-local'); p.add_argument('--manifest',required=True); p.add_argument('--run-id',required=True); p.add_argument('--out',required=True); p.add_argument('--dom-dir'); p.add_argument('--build',action='store_true'); p.add_argument('--auto-manifest',help='Optional approval-manifest.json to auto-generate --manifest'); p.add_argument('--author',help='Writer actor identity when using --auto-manifest'); p.add_argument('--route',action='append',default=[]); p.add_argument('--claim-category',action='append',default=[]); p.add_argument('--only-rework-from',help='Prior review JSON path to capture ONLY rework-eligible FAIL routes'); p.add_argument('--skip-scope-check',action='store_true')
    p=sub.add_parser('inspect-pack'); p.add_argument('--snapshot',required=True); p.add_argument('--route',action='append',default=[]); p.add_argument('--out')
    p=sub.add_parser('check'); p.add_argument('--snapshot',required=True); p.add_argument('--review',required=True); p.add_argument('--recapture',action='store_true'); p.add_argument('--base-url')
    p=sub.add_parser('compare'); p.add_argument('--approved',required=True); p.add_argument('--live',required=True); p.add_argument('--review',required=True); p.add_argument('--template-drift',help='Independent reviewer template-drift-acceptance-v1 JSON'); p.add_argument('--commit',help='Deployed publication commit (required with --template-drift)')
    p=sub.add_parser('template-drift-prepare',help='Emit mechanical facts for a reviewer-signed shared-template drift acceptance; never fills a verdict')
    for name in ['approved','live','review','commit','out']: p.add_argument('--'+name,required=True)
    p.add_argument('--template-commit',action='append',required=True)
    p=sub.add_parser('record-deployment')
    for name in ['snapshot','approved','review','commit','deployment-evidence','ledger']: p.add_argument('--'+name,required=True)
    p.add_argument('--template-drift')
    p=sub.add_parser('record-pairs')
    for name in ['handoff','out-dir','commit','deployment-evidence','ledger']: p.add_argument('--'+name,required=True)
    p.add_argument('--base-url'); p.add_argument('--template-drift',action='append',default=[])
    a=parser.parse_args(argv)
    if a.command=='init-manifest':
        m=init_manifest(a.approval_manifest,a.author,a.out,explicit_routes=a.route,claim_categories=a.claim_category or ['ordinary'],canonical_base=a.canonical_base,volatile_ads=a.volatile_ads,volatile_regions=a.volatile_region,only_rework_from=a.only_rework_from)
        print(json.dumps({'status':'manifest-initialized','out':a.out,'routes':[r['path'] for r in m['routes']],'canonicalBase':m['canonicalBase']}))
    elif a.command=='capture':
        s=capture(read(a.manifest),a.base_url,a.out,a.dom_dir,cache_bust=a.cache_bust); valid_snapshot(s); print(f"Captured {len(s['routes'])} complete routes")
    elif a.command=='capture-local':
        s=capture_local(a.manifest,a.run_id,a.out,a.dom_dir,a.build,auto_manifest=a.auto_manifest,author=a.author,explicit_routes=a.route,claim_categories=a.claim_category or ['ordinary'],only_rework_from=a.only_rework_from,skip_scope_check=a.skip_scope_check)
        print(json.dumps({'status':'captured','routes':len(s['routes']),'snapshot':a.out,'snapshotSha256':s['snapshotSha256']}))
    elif a.command=='inspect-pack':
        pack=inspect_pack(read(a.snapshot),a.route)
        if a.out: save(a.out,pack)
        print(json.dumps(pack,indent=2,ensure_ascii=False))
    elif a.command=='check':
        s=read(a.snapshot); review=read(a.review); review_check(s,review)
        recap_out=None
        if a.recapture:
            snap_base=Path(a.snapshot)
            cand=snap_base.with_suffix('.recapture.json')
            n=2
            while cand.exists() or cand.with_suffix('').exists():
                cand=snap_base.with_suffix(f'.recapture-v{n}.json')
                n+=1
            recap_out=str(cand)
            target_base=a.base_url or s['baseUrl']
            try:
                fresh=capture(s['manifest'],target_base,recap_out,s.get('domDir'))
            except (ValueError,OSError):
                if a.base_url or urlsplit(target_base).hostname not in ('127.0.0.1','localhost'):
                    raise
                import tempfile
                with tempfile.NamedTemporaryFile(mode='w',suffix='-manifest.json',delete=False) as mf:
                    json.dump(s['manifest'],mf);mf_path=mf.name
                try:
                    fresh=capture_local(mf_path,'recapture-check',recap_out,s.get('domDir'),build=False)
                finally:
                    Path(mf_path).unlink(missing_ok=True)
            compare(s,fresh,review,require_live=False)
        archive_path=Path(__file__).with_name('review-archive.py')
        if archive_path.is_file():
            import importlib.util, inspect
            spec=importlib.util.spec_from_file_location('release_proof',archive_path);archive=importlib.util.module_from_spec(spec);spec.loader.exec_module(archive)
            kwargs={'fresh':a.recapture}
            if recap_out and 'recapture_path' in inspect.signature(archive.save_checked_pair).parameters:
                kwargs['recapture_path']=Path(recap_out)
            archive.save_checked_pair(Path(__file__).resolve().parents[2],Path(a.snapshot),Path(a.review),**kwargs)
        print('Rendered review evidence verified')
    elif a.command=='compare':
        require(not a.template_drift or a.commit,'--template-drift requires --commit')
        accepted=compare(read(a.approved),read(a.live),read(a.review),template_drift=read(a.template_drift) if a.template_drift else None,deployed_commit=a.commit)
        print('Live render matches approved render'+(' (reviewed template drift accepted: '+str(accepted)+')' if accepted else ''))
    elif a.command=='template-drift-prepare':
        out=Path(a.out); require(not out.exists(),'Refusing to overwrite '+a.out)
        skeleton=template_drift_skeleton(read(a.approved),read(a.live),read(a.review),a.template_commit,a.commit)
        save(out,skeleton); print(json.dumps({'status':'skeleton-written','out':a.out,'routes':[r['path'] for r in skeleton['routes']],'next':'The independent reviewer sets reviewer, each verdict=ACCEPT and >=40-char evidence after inspecting the live difference.'}))
    elif a.command=='record-pairs':
        print(json.dumps(record_pairs(a.handoff,a.base_url,a.out_dir,a.commit,a.deployment_evidence,a.ledger,template_drift_paths=a.template_drift),indent=2))
    else: print('Deployment records:',record(read(a.snapshot),read(a.approved),read(a.review),a.commit,read(a.deployment_evidence),a.ledger,read(a.template_drift) if a.template_drift else None))

def _load_local_extension():
    """Load optional repo-local adapter (rendered-audit.local.py) without circular re-entry."""
    if __name__=='shared_rendered_audit':
        return
    local=Path(__file__).with_name('rendered-audit.local.py')
    if not local.is_file():
        return
    import importlib.util
    ns=globals()
    class _ModuleProxy:
        def __getattr__(self,k): return ns[k]
        def __setattr__(self,k,v): ns[k]=v
    spec=importlib.util.spec_from_file_location('rendered_audit_local',local)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    if hasattr(mod,'configure'):
        mod.configure(sys.modules.get(__name__) or _ModuleProxy())

_load_local_extension()

if __name__=='__main__':
    try: main()
    except (ValueError,KeyError,OSError) as e: print('BLOCKED:',e,file=sys.stderr); sys.exit(1)
