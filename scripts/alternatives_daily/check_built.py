#!/usr/bin/env python3
"""Build gate for ModernWallet "<Product> Alternatives" pages (owner rules 2026-11-13). Stdlib only.

Checks the content file + registry, then (unless --data-only) the built HTML in dist/:
  data   src/data/alternatives.json  <->  data/alternatives-pages.json
         - every page has exactly one registry row and every row has a page
         - title and H1 start "<Product> Alternatives"; no "tested"/testing claim anywhere
         - subject row + 5-8 alternatives; 3-5 FAQs; meta description <= 160 chars
         - every external link in the content points at a registry officialHost
  dist   dist/alternatives/<slug>/index.html
         - <title>/<h1> rule, canonical on the www host
         - every external <a> host is an officialHost (footer, header and body)
         - no Mediavine ad script, no rel="sponsored", no entity auto-links
         - "Update your listing" directly under the table; "Want to be added to this
           alternatives page?" band at the end of the second section; the two never adjacent
         - FAQPage JSON-LD; sitemap entry; search-index entry; /compare/ hub card

Usage:
  python3 scripts/alternatives_daily/check_built.py                 # data + dist (run after npm run build)
  python3 scripts/alternatives_daily/check_built.py --data-only     # before building
Exit 0 = pass. Prints a JSON report.
"""
import argparse
import importlib.util
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[2]
SITE = 'https://www.themodernwallet.com'
INTERNAL = {'www.themodernwallet.com', 'themodernwallet.com'}
CONTENT = Path('src/data/alternatives.json')
REGISTRY = Path('data/alternatives-pages.json')
REVIEWER_NOTES_TS = Path('src/data/reviewer-notes.ts')
PROOF_LOG = Path('reports/internal-proof-log.jsonl')
PROOF_GATE_CUTOFF = '2026-12-05'
UPDATE_TEXT = 'Update your listing'
ADD_TEXT = 'Want to be added to this alternatives page?'
TESTED_RE = re.compile(r'\btest(ed|ing)\b|\bhands-on\b|\bwe tried\b', re.I)
MD_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)\s]+)\)')
SLUG_RE = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')

_GENERIC_TAGLINE_RE = re.compile(
    r"in\s+our\s+review\s+of\s+(?:the\s+)?(?:primary|published|official|vendor)\s+(?:program\s+)?(?:docs|documentation|documents|pricing|sources)[^.!?\n]*[.!?]?|"
    r"based\s+on\s+our\s+reading\s+(?:of\s+)?(?:the\s+)?[a-z0-9'\s,&-]{0,45}(?:published|official|primary)\s+(?:pricing\s+)?(?:pages|docs|documentation)[^.!?\n]*[.!?]?|"
    r"we\s+(?:read|reviewed|checked|inspected)\s+(?:the\s+)?(?:official\s+|published\s+|primary\s+|vendor\s+)?(?:documentation|docs|pricing\s+pages?|terms|sources)[^.!?\n]*[.!?]?|"
    r"(?:on|in)\s+the\s+(?:pages?|sources?|docs?)\s+we\s+(?:could\s+read|read|reviewed|checked|saved)|"
    r"at\s+the\s+modern\s+wallet,\s+we\s+(?:line\s+up|lay\s+out|compare|track|evaluate)[^.!?\n]*[.!?]?",
    re.I,
)
_SUBSTANTIVE_MATH_RE = re.compile(
    r"worked\s+cost\s+(?:example|model)|"
    r"in\s+our\s+(?:internal\s+)?(?:cost|price|unit-cost|fee|fee-and-fx|transfer-cost|apr|apy|balance|scenario|specification|procurement|workload|tco|break-even|two-year|24-month|3-year|annual)\s+(?:modeling|analysis|calculation|comparison|translation|breakdown|evaluation|matrix)|"
    r"in\s+our\s+(?:internal\s+modeling|internal\s+calculation|internal\s+price\s+calculation|calculated\s+comparison|scenario\s+modeling|specification\s+modeling)|"
    r"(?:across|comparing)\s+(?:three|3)\s+(?:standardized\s+|common\s+|representative\s+|verified\s+|account\s+|balance\s+|borrowing\s+|investor\s+|transfer\s+|buyer\s+)?(?:workloads?|scenarios?|profiles?|sizes?|tiers?|balances?)|"
    r"we\s+modeled\b|we\s+calculated\b|"
    r"break-even\s+(?:is\s+where|threshold|point|month|apr|apy|step|transfers|hours|balance|counterexample|member|members)|breaks\s+even\s+at",
    re.I,
)
_COUNTEREXAMPLE_RE = re.compile(
    r"what\s+would\s+change\s+our\s+(?:answer|guidance|recommendation|verdict)|"
    r"when\s+[^\n.]{2,50}\s+is\s+(?:still\s+)?the\s+better\s+fit|"
    r"who\s+this\s+is\s+not\s+for|"
    r"counterexample|break-even|breaks\s+even|crossover|reverses|flips|"
    r"cheaper\s+when|wins\s+when|better\s+fit\s+when|walk\s+away\s+if|stay\s+on\s+|skip\s+[a-z0-9\s-]{2,35}\s+(?:if|when|unless)",
    re.I,
)
_WALKAWAY_COUNTEREXAMPLE_RE = re.compile(
    r"walk[- ]away\s+counterexample|break-even\s+counterexample|counterexample\s*:|"
    r"\bskip\s+[a-z0-9\s-]{2,40}\s+(?:if|when|unless)\b|\bwalk\s+away\s+if\b|\bwalk\s+away\b|\bstay\s+on\b",
    re.I,
)
P1_CONCRETE_NUMBER_RE = re.compile(
    r"(?:\$|USD\s*|EUR\s*|GBP\s*|CAD\s*|AUD\s*|£)\s*\d+(?:,\d{3})*(?:\.\d+)?|"
    r"\b\d+(?:\.\d+)?(?:-\s*|\s*)(?:%|percent|x\b|bps\b|basis\s+points?)|"
    r"\b\d+(?:,\d{3})+\s+(?:transfers?|transactions?|credits?|users?|seats?|invoices?|accounts?|minutes?|hours?|days?|months?|years?)|"
    r"\b\d+(?:\.\d+)?(?:-\s*|\s+)(?:transfers?|transactions?|credits?|seats?|invoices?|accounts?|minutes?|hours?|days?|months?|years?|tiers?|plans?|options?)|"
    r"10\^\d+",
    re.I,
)
_SITE_CALCULATOR_TRIGGERS = (
    (('/budget/zero-based-budget-calculator/', '/budget/50-30-20-budget-calculator/', '/budget/monthly-budget-calculator/'), ('tiller', 'copilot-money', 'ynab', 'monarch-money', 'pocketguard', 'everydollar', 'budgeting'), 1),
    (('/investing/compound-interest-calculator/', '/investing/dividend-reinvestment-calculator/', '/calculators/'), ('compound-interest', 'dividend', 'wealthfront', 'betterment', 'acorns', 'm1-finance', 'robo-advisor'), 1),
    (('/mortgage/piti-calculator/', '/mortgage/down-payment-calculator/', '/heloc-calculator/'), ('mortgage', 'heloc', 'rocket-mortgage', 'better-mortgage'), 1),
    (('/self-employment-tax-calculator/', '/invoice-factoring-calculator/', '/calculators/'), ('quickbooks', 'freshbooks', 'wave-accounting', 'invoice-factoring'), 1),
)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs, self.rels, self.title, self.h1 = [], [], '', ''
        self._in = None
        self.canonical = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'a' and a.get('href'):
            self.hrefs.append(a['href'])
            self.rels.append((a.get('rel') or '').lower())
        if tag == 'link' and (a.get('rel') or '').lower() == 'canonical':
            self.canonical = a.get('href')
        if tag in ('title', 'h1'):
            self._in = tag

    def handle_endtag(self, tag):
        if tag == self._in:
            self._in = None

    def handle_data(self, data):
        if self._in == 'title':
            self.title += data
        elif self._in == 'h1':
            self.h1 += data


def texts(page):
    """Every reader-facing string in a content entry."""
    out = [page.get(k, '') for k in ('title', 'h1', 'metaDescription', 'intro', 'tableTitle', 'tableNote', 'verdict')]
    for row in page.get('rows', []):
        out += [row.get('product', ''), row.get('pricing', ''), row.get('bestFit', '')]
    for sec in [page.get('chooseSection') or {}, page.get('stillBetterFit') or {}] + list(page.get('alternatives', [])):
        out += [sec.get('heading', ''), sec.get('body', '')]
    for faq in page.get('faqs', []):
        out += [faq.get('question', ''), faq.get('answer', '')]
    return [t for t in out if t]


def check_data(pages, rows, errors, warnings):
    by_route = {}
    for r in rows:
        route = r.get('route', '')
        if route in by_route:
            errors.append(f'registry: duplicate route {route}')
        by_route[route] = r
        if not r.get('officialHosts'):
            errors.append(f'registry {route}: officialHosts is empty')
        if not r.get('vendorHost'):
            errors.append(f'registry {route}: vendorHost is empty')
    slugs = set()
    for p in pages:
        slug = p.get('slug', '')
        where = f'page {slug or "?"}'
        if not SLUG_RE.match(slug):
            errors.append(f'{where}: bad slug')
        if slug in slugs:
            errors.append(f'{where}: duplicate slug')
        slugs.add(slug)
        route = f'/alternatives/{slug}/'
        reg = by_route.get(route)
        if not reg:
            errors.append(f'{where}: no registry row for {route} (the page will not render)')
            continue
        hosts = {h.lower() for h in reg.get('officialHosts', [])}
        product = p.get('product', '').strip()
        prefix = f'{product} Alternatives'
        for key in ('title', 'h1'):
            if not p.get(key, '').startswith(prefix):
                errors.append(f'{where}: {key} must start "{prefix}"')
        if len(p.get('title', '')) > 60:
            warnings.append(f'{where}: title is {len(p["title"])} chars (site standard <= 60)')
        if not 50 <= len(p.get('metaDescription', '')) <= 160:
            errors.append(f'{where}: metaDescription must be 50-160 chars')
        official = urlsplit(p.get('officialUrl', ''))
        if official.scheme != 'https' or (official.hostname or '').lower() not in hosts:
            errors.append(f'{where}: officialUrl must be https on an officialHost')
        if official.hostname and reg.get('vendorHost') and not (official.hostname.lower() == reg['vendorHost'].lower()
                                                                or official.hostname.lower().endswith('.' + reg['vendorHost'].lower())):
            errors.append(f'{where}: officialUrl host does not match vendorHost {reg["vendorHost"]}')
        for key in ('published',) + (('updated',) if p.get('updated') else ()):
            if not DATE_RE.match(p.get(key, '')):
                errors.append(f'{where}: {key} must be yyyy-mm-dd')
        table = p.get('rows', [])
        if sum(1 for r in table if r.get('subject')) != 1:
            errors.append(f'{where}: exactly one table row must have "subject": true')
        if not 6 <= len(table) <= 9:
            errors.append(f'{where}: table needs the subject + 5-8 alternatives (has {len(table)} rows)')
        for r in table:
            if not all(r.get(k, '').strip() for k in ('product', 'pricing', 'bestFit')):
                errors.append(f'{where}: table row {r.get("product", "?")} has an empty cell')
        if not p.get('alternatives'):
            errors.append(f'{where}: one section per alternative is required')
        for key in ('intro', 'tableTitle', 'verdict'):
            if not p.get(key, '').strip():
                errors.append(f'{where}: {key} is empty')
        for key in ('chooseSection', 'stillBetterFit'):
            if not (p.get(key) or {}).get('body', '').strip():
                errors.append(f'{where}: {key}.body is empty')
        if not (p.get('chooseSection') or {}).get('heading', '').strip():
            errors.append(f'{where}: chooseSection.heading is empty')
        if not 3 <= len(p.get('faqs', [])) <= 5:
            errors.append(f'{where}: 3-5 FAQs required')
        for t in texts(p):
            if TESTED_RE.search(t):
                errors.append(f'{where}: testing claim/wording not allowed: {TESTED_RE.search(t).group(0)!r}')
            for _text, url in MD_LINK_RE.findall(t):
                if url.startswith('/') and not url.startswith('//'):
                    continue
                host = (urlsplit(url).hostname or '').lower()
                if urlsplit(url).scheme != 'https' or host not in hosts:
                    errors.append(f'{where}: external link {url} is not on an officialHost')
            if re.search(r'<a\s', t, re.I):
                errors.append(f'{where}: raw <a> tags are not allowed; use [text](url)')
        for rel in p.get('related', []) or []:
            if not str(rel.get('href', '')).startswith('/'):
                errors.append(f'{where}: related links must be internal')
    for route in by_route:
        m = re.fullmatch(r'/alternatives/([a-z0-9-]+)/', route)
        if not m:
            errors.append(f'registry: route {route} must be /alternatives/<slug>/')
        elif m.group(1) not in slugs:
            errors.append(f'registry: {route} has no content entry')
    check_proof_gates(pages, errors)
    return by_route


def _parse_reviewer_notes(path: Path) -> dict:
    if not path.is_file():
        return {}
    raw = path.read_text(encoding='utf-8')
    notes = {}
    str_lit_re = r'(?:"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\')'
    for m in re.finditer(rf'({str_lit_re})\s*:\s*\{{([^}}]+)\}}', raw, re.S):
        key_raw = m.group(1)[1:-1]
        if not key_raw.startswith('/'):
            continue
        rt = '/' + key_raw.strip('/')
        nm = re.search(rf'["\']?note["\']?\s*:\s*(?:\(\s*)?((?:{str_lit_re}\s*\+?\s*)+)', m.group(2), re.S)
        if nm:
            parts = [
                (dm.group(1) if dm.group(1) is not None else dm.group(2))
                for dm in re.finditer(r'"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\'', nm.group(1))
            ]
            notes[rt] = ''.join(parts).replace('\\"', '"').replace("\\'", "'").strip()
    return notes


def _load_mindmap_tracks():
    p = ROOT / '.claude' / 'tools' / 'mindmap-tracks.py'
    if not p.is_file():
        return None
    spec = importlib.util.spec_from_file_location('_mw_mm_tracks', p)
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _plain_words(text: str) -> int:
    clean = MD_LINK_RE.sub(r'\1', text or '')
    return len(re.findall(r"\b[A-Za-z0-9][A-Za-z0-9'-]*\b", clean))


def check_proof_gates(pages, errors):
    notes = _parse_reviewer_notes(REVIEWER_NOTES_TS)
    mm_tracks = _load_mindmap_tracks()
    published_proof = {}
    if PROOF_LOG.is_file():
        for ln in PROOF_LOG.read_text(encoding='utf-8', errors='ignore').splitlines():
            if not ln.strip():
                continue
            try:
                rec = json.loads(ln)
            except Exception:
                continue
            if str(rec.get('publishedStatus') or '').strip().lower() != 'published':
                continue
            rt = '/' + str(rec.get('route') or '').strip().strip('/')
            published_proof[rt] = rec

    for p in pages:
        eff_date = str(p.get('updated') or p.get('published') or '').strip()
        if eff_date < PROOF_GATE_CUTOFF:
            continue
        slug = p.get('slug', '')
        route = f'/alternatives/{slug}/'
        norm_rt = f'/alternatives/{slug}'
        raw_json = json.dumps(p, ensure_ascii=False)

        # 1. Wired 2-sentence Publisher's Take (>= 18 words) in src/data/reviewer-notes.ts
        note = notes.get(norm_rt) or notes.get(f'/{slug}') or ''
        note_words = len(note.split())
        note_sentences = len([s.strip() for s in re.split(r'[.!?]+(?:\s+|$)', note) if s.strip()])
        if not note or note_words < 18 or note_sentences < 2:
            errors.append(
                f'{route}: Publisher\'s Take in src/data/reviewer-notes.ts must be >= 2 sentences and >= 18 words '
                f'(found {note_sentences} sentence(s), {note_words} words)'
            )

        # 2. Proof-log receipt with poolPresented == True
        is_exempt = False
        if mm_tracks is not None:
            pool_info = mm_tracks.resolve_page_type_and_evidence_pool(
                ROOT,
                route=route,
                track='alternatives',
                title=p.get('title', ''),
                h1=p.get('h1', ''),
                description=p.get('metaDescription', ''),
            )
            is_exempt = bool(pool_info.get('legitimateZeroInternalDomain'))

        log_rec = published_proof.get(norm_rt)
        if not log_rec:
            errors.append(
                f'{route}: missing published receipt in reports/internal-proof-log.jsonl '
                '(run prepare-write-packets + mindmap-tracks.py log-proof)'
            )
        elif not log_rec.get('poolPresented'):
            errors.append(
                f'{route}: reports/internal-proof-log.jsonl has poolPresented=false '
                '(must run prepare-write-packets BEFORE drafting)'
            )

        if is_exempt:
            continue

        if log_rec and (not log_rec.get('usedInternalProof') or log_rec.get('qualityTier') == 'empty'):
            errors.append(f'{route}: non-exempt page logged with usedInternalProof=false or qualityTier=empty')

        # 3. Paragraph 1 numeric hook
        intro_blocks = [b.strip() for b in re.split(r'\n\s*\n', p.get('intro') or '') if b.strip()]
        p1 = MD_LINK_RE.sub(r'\1', intro_blocks[0] if intro_blocks else '')
        p1_clean = re.sub(r'\b202[4-8]\b', '', p1)
        if not P1_CONCRETE_NUMBER_RE.search(p1_clean):
            errors.append(f'{route}: first paragraph of intro lacks a concrete numeric hook with unit (P1_CONCRETE_NUMBER_RE)')

        # 4. Top-half (<= 45% offset) >= 160-word 3-scenario model + walk-away counterexample in chooseSection
        cleaned_raw = _GENERIC_TAGLINE_RE.sub(' ', raw_json)
        m_math = _SUBSTANTIVE_MATH_RE.search(cleaned_raw)
        if not m_math:
            errors.append(f'{route}: missing substantive internal fee/balance/APR modeling phrasing')
        else:
            offset_pct = (m_math.start() / max(len(cleaned_raw), 1)) * 100.0
            if offset_pct > 45.0:
                errors.append(f'{route}: internal proof offset is {offset_pct:.1f}% (>45%); place in chooseSection')

        cs = p.get('chooseSection') or {}
        cs_blob = f"{cs.get('heading', '')}\n{cs.get('body', '')}"
        cs_clean = _GENERIC_TAGLINE_RE.sub(' ', cs_blob)
        cs_words = _plain_words(cs_blob)
        pipe_rows = [ln for ln in (cs.get('body') or '').splitlines() if ln.strip().startswith('|') and not re.match(r'^\|\s*[-:]+', ln.strip())]
        scen_hits = len(re.findall(r'\bscenario\s*[123a-c]\b', cs_clean, re.I))
        if not _SUBSTANTIVE_MATH_RE.search(cs_clean) or cs_words < 160:
            errors.append(f'{route}: chooseSection must contain >= 160 words of internal scenario modeling (found {cs_words})')
        if not (len(pipe_rows) >= 4 or scen_hits >= 3):
            errors.append(f'{route}: chooseSection lacks a 3-scenario Markdown pipe table or Scenario 1/2/3 breakdown')
        if not (_WALKAWAY_COUNTEREXAMPLE_RE.search(cs_clean) and _COUNTEREXAMPLE_RE.search(cleaned_raw)):
            errors.append(f'{route}: chooseSection lacks an explicit walk-away counterexample (\'walk away if\' / \'skip ... when\')')

        # 5. Matching calculator internal link check (Signal 5)
        internal_hrefs = [url for _lbl, url in MD_LINK_RE.findall(raw_json) if url.startswith('/') and not url.startswith('//')]
        internal_hrefs.extend(str(r.get('href') or '') for r in (p.get('related') or []) if str(r.get('href') or '').startswith('/'))
        hay_head = (norm_rt + ' ' + raw_json[:1500]).lower()
        for route_prefixes, keywords, min_hits in _SITE_CALCULATOR_TRIGGERS:
            hits = sum(1 for kw in keywords if kw in hay_head)
            if hits >= min_hits and not any(any(rp in h for rp in route_prefixes) for h in internal_hrefs):
                errors.append(f'{route}: topic matches ModernWallet calculator trigger ({keywords[0]}) but lacks internal link to {route_prefixes[0]}')


def check_dist(pages, by_route, dist, errors):
    sitemap = ''.join(p.read_text() for p in dist.glob('sitemap-*.xml') if p.name != 'sitemap-index.xml')
    index_file = dist / 'search-index.json'
    search = {e.get('u') for e in json.loads(index_file.read_text())} if index_file.exists() else set()
    hub = (dist / 'compare' / 'index.html').read_text() if (dist / 'compare' / 'index.html').exists() else ''
    for p in pages:
        slug = p.get('slug', '')
        route = f'/alternatives/{slug}/'
        reg = by_route.get(route)
        if not reg:
            continue
        where = f'dist {route}'
        f = dist / 'alternatives' / slug / 'index.html'
        if not f.exists():
            errors.append(f'{where}: not built')
            continue
        html = f.read_text()
        doc = Page()
        doc.feed(html)
        prefix = f'{p["product"]} Alternatives'
        if not doc.title.strip().startswith(prefix):
            errors.append(f'{where}: <title> does not start "{prefix}"')
        if not doc.h1.strip().startswith(prefix):
            errors.append(f'{where}: <h1> does not start "{prefix}"')
        if doc.canonical != SITE + route:
            errors.append(f'{where}: canonical is {doc.canonical}, expected {SITE + route}')
        allowed = {h.lower() for h in reg['officialHosts']}
        for href in doc.hrefs:
            target = urlsplit(urljoin(SITE + route, href))
            if target.scheme not in ('http', 'https'):
                continue
            host = (target.hostname or '').lower()
            if host not in INTERNAL and host not in allowed:
                errors.append(f'{where}: external link to {host} ({href})')
        if any('sponsored' in r for r in doc.rels):
            errors.append(f'{where}: rel="sponsored" link present')
        if 'scriptwrapper.com' in html:
            errors.append(f'{where}: Mediavine ad script present')
        if 'data-entity-link' in html.replace('data-no-entity-link', ''):
            errors.append(f'{where}: entity auto-link present')
        i_table = html.find('</table>')
        i_update = html.find(UPDATE_TEXT)
        i_choose = html.find('id="choose"')
        i_add = html.find(ADD_TEXT)
        if min(i_table, i_update, i_choose, i_add) < 0:
            errors.append(f'{where}: table, "{UPDATE_TEXT}", second section or "{ADD_TEXT}" missing')
        else:
            between_table_update = html[i_table:i_update]
            if '<section' in between_table_update or '<h2' in between_table_update or '<p' in between_table_update.replace('<p class="alt-update"', ''):
                errors.append(f'{where}: "{UPDATE_TEXT}" is not directly under the table')
            if not i_update < i_choose < i_add:
                errors.append(f'{where}: CTA order wrong (update line, then second section, then add band)')
            gap = html[i_update:i_add]
            body = html[i_choose:i_add]
            if '<h2' not in gap or not re.search(r'<(p|ul)\b', body) or len(re.sub(r'<[^>]+>', '', body)) < 80:
                errors.append(f'{where}: the two vendor CTAs are adjacent')
            rest = html[i_add:]
            if rest.find('</section>') < 0 or ('<h2' in rest[:rest.find('</section>')]):
                errors.append(f'{where}: "{ADD_TEXT}" band is not at the end of the second section')
            for text, target in ((UPDATE_TEXT, '/update-listing/'), ('Contact us', '/sponsor/')):
                if not re.search(r'<a rel="nofollow" href="' + re.escape(target) + r'\?from=[^"]*"[^>]*>' + re.escape(text), html):
                    errors.append(f'{where}: "{text}" does not link {target}')
        if '"@type":"FAQPage"' not in html:
            errors.append(f'{where}: FAQPage JSON-LD missing')
        if f'<loc>{SITE}{route}</loc>' not in sitemap:
            errors.append(f'{where}: not in the sitemap')
        if route.rstrip('/') not in search:
            errors.append(f'{where}: not in public/search-index.json')
        if f'href="{route}"' not in hub:
            errors.append(f'{where}: no card on /compare/')
        if str(p.get('updated') or p.get('published') or '') >= PROOF_GATE_CUTOFF and 'class="reviewer-note"' not in html:
            errors.append(f'{where}: Publisher\'s Take (src/data/reviewer-notes.ts) did not render in built HTML')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--dist', default='dist')
    ap.add_argument('--data-only', action='store_true')
    args = ap.parse_args()
    errors, warnings = [], []
    pages = json.loads(CONTENT.read_text())
    rows = json.loads(REGISTRY.read_text()).get('pages', [])
    by_route = check_data(pages, rows, errors, warnings)
    if not args.data_only:
        dist = Path(args.dist)
        if not dist.is_dir():
            errors.append(f'{dist} not found: run npm run build first')
        else:
            check_dist(pages, by_route, dist, errors)
    report = {'pages': len(pages), 'registry': len(rows), 'errors': errors, 'warnings': warnings,
              'pass': not errors}
    print(json.dumps(report, indent=2))
    sys.exit(0 if not errors else 1)


if __name__ == '__main__':
    main()
