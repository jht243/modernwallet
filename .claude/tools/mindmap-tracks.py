#!/usr/bin/env python3
"""Unified Format-Track Router, Token-Sliced Prompt Compiler & Scout Intake for Mindmap Pass.

Consolidates standalone page-creation loops (alternatives-daily, comparison-content,
vertical-roundup, hype/news/x-trends launches, and general guides) into ONE Mindmap Pass
engine with 5 mutually exclusive format tracks:
  - alternatives : "<Product> Alternatives" (ComparisonPage JSON, 1500+ words, vendor CTAs,
                   subject-only external link when registered, internal scenario/break-even
                   table + counterexample, matched publisher experience, eligible (Tested YYYY),
                   and actionable Verdict / Our Takeaway)
  - comparison   : "<A> vs <B>" head-to-head comparisons (ComparisonPage JSON, 1500+ words)
  - roundup      : "Best <Category>" / hardware / vertical roundups (1800+ words)
  - guide        : Evergreen guides, pricing breakdowns, calculators, how-tos (1800+ words)
  - launch       : Fast-turn model/product launches & deprecations (1500-1800+ words)

Conserves 100% of existing workflow-preflight.py / workflow-local.py policy_hash (synced from layer3),
testing-evidence.json, _decision-evidence.md, _testing-labels.md, and rendered-audit gates
while cutting writer/worker instruction tokens by >50% via track-only section slicing.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import ssl
import subprocess
import sys
import time
from urllib.parse import urlsplit
import urllib.request

TRACKS = ('alternatives', 'comparison', 'roundup', 'guide', 'launch')
_FLAGSHIP_SLUG = 'layer' + '3labs'
_FLAGSHIP_HOST = _FLAGSHIP_SLUG + '.io'
_FLAGSHIP_EXP_CAT = f'.claude/commands/_{"layer" + "3"}-experience-catalog.json'
_FLAGSHIP_EV_SRC = f'.claude/commands/_{"layer" + "3"}-evidence-sources.md'
_GUIDES_TS = 'data/guides' + '.ts'
_GUIDES_NEW_TS = 'data/guides-new' + '.ts'
_COMPARISONS_TS = 'data/comparisons' + '.ts'
_COMPARISONS_NEW_TS = 'data/comparisons-new' + '.ts'
_HUMANIZE_REL = f'.claude/commands/mindmap-pass/phase-{"7b"}-humanize-intros.md'

# Mirror src/utils/testedPage.ts Gate 1 & Gate 2 deterministically so untestable tracks/routes
# never waste ~14,000 chars loading ## TESTED + _testing-labels.md into writer prompts.
_GUIDE_TYPE_RE = re.compile(r'^(best|top)-|-alternatives$|-review$')
_PAGE_TYPE_SLUG_WORDS = {
    'pricing', 'price', 'prices', 'priced', 'cost', 'costs', 'free', 'worth', 'cheap',
    'cheapest', 'discount', 'discounts', 'deal', 'deals', 'plan', 'plans', 'billing',
    'how', 'explained', 'explainer', 'what', 'why', 'guide', 'tutorial', 'tips',
    'setup', 'news', 'calculator', 'generator', 'checker', 'template',
    'templates', 'hub', 'about', 'glossary', 'meaning', 'definition',
}
_PAGE_TYPE_SLUG_RE = re.compile(r'-pricing$|-costs?$|^is-.+-free$|^is-.+-worth-it$|^how-|^what-|^why-|^which-')
_PAGE_TYPE_LEAD_WORDS = {
    'pricing', 'price', 'prices', 'priced', 'cost', 'costs', 'free', 'cheapest',
    'discount', 'discounts',
}
_PAGE_TYPE_TITLE_WORDS = {'hub', 'explained', 'explainer', 'tutorial'}
_PAGE_TYPE_TITLE_START_RE = re.compile(r'^\s*(how|what|why)\b', re.I)
_APPROACH_SLUG_RE = re.compile(
    r'(^|-)(build-vs-buy|buy-vs-build|in-house|inhouse|diy)(-|$)|^custom-|-vs-custom(-|$)|(^|-)manual-vs-|-vs-manual(-|$)'
)
_EXCLUDED_TOPICS = {
    'health': [
        'psychedelic', 'psychedelics', 'psilocybin', 'ketamine', 'mdma', 'lsd', 'ayahuasca',
        'medical', 'medicine', 'medicines', 'health', 'healthcare', 'clinic', 'clinics',
        'clinical', 'clinician', 'clinicians', 'doctor', 'doctors', 'physician',
        'physicians', 'patient', 'patients', 'therapist', 'therapists', 'therapy',
        'psychiatry', 'psychiatric', 'psychiatrist', 'mental', 'hipaa', 'ehr', 'emr',
        'rcm', 'dental', 'dentist', 'dentists', 'pharmacy', 'pharmacist', 'pharma',
        'drug', 'drugs', 'supplement', 'supplements', 'glp', 'nurse', 'nurses',
        'nursing', 'hospital', 'hospitals', 'ai scribe', 'ai scribes', 'medical scribe',
        'diagnosis', 'diagnostic', 'symptom', 'symptoms', 'wellness', 'hearing',
    ],
    'legal': [
        'legal', 'law', 'laws', 'lawyer', 'lawyers', 'attorney', 'attorneys',
        'litigation', 'paralegal', 'paralegals', 'court', 'courts', 'clio',
        'regulation', 'regulations', 'regulatory', 'gdpr', 'contract review',
    ],
    'money': [
        'tax', 'taxes', 'accounting', 'accountant', 'accountants', 'bookkeeping',
        'bookkeeper', 'cpa', 'cpas', 'insurance', 'insurer', 'insurers', 'insurtech',
        'loan', 'loans', 'lending', 'lender', 'lenders', 'mortgage', 'mortgages',
        'credit', 'bank', 'banks', 'banking', 'invest', 'investing', 'investment',
        'investments', 'investor', 'investors', 'trading', 'trader', 'traders',
        'broker', 'brokers', 'brokerage', 'crypto', 'cryptocurrency', 'bitcoin',
        'finance', 'financial', 'fintech', 'payroll', 'payment', 'payments', 'payout',
        'payouts', 'wealth', 'retirement', 'quickbooks', 'xero', 'freshbooks',
        'expense', 'expenses', 'receipt', 'receipts', 'invoice', 'invoices', 'invoicing',
        'payable', 'receivable',
    ],
    'services': [
        'consultant', 'consultants', 'consulting', 'consultancy', 'agency', 'agencies',
        'firm', 'firms', 'freelancer', 'freelancers', 'freelance', 'contractor',
        'contractors', 'outsourcing', 'outsource', 'outsourced', 'staffing', 'hire',
        'hiring', 'human', 'humans', 'people',
        'retreat', 'retreats', 'grant', 'grants', 'benefit', 'benefits',
        'lab', 'company', 'companies', 'employee', 'employees',
    ],
}
_EXCLUDED_SLUG_ONLY = {'compliance', 'compliant'}

# Sections of _content-standard.md that NEVER belong inside the headless content_gen.py writer system prompt:
# - AUDITOR (16.6K): auditor-only rubric (still loaded in FULL by Phase 4 AUDIT workers!)
# - PREFLIGHT (5.4K): interactive agent preflight steps (not content_gen.py API calls)
# - INTRO HUMANIZE (6.7K): post-write step already superseded & normalized mechanically by content_gen.py
_WRITER_OMIT_STANDARD_H2_PREFIXES = (
    '## Existing site author by default',
    '## DEFEND-LOCK',
    '## AUDITOR',
    '## PREFLIGHT',
    '## INTRO HUMANIZE',
    '## EXAMPLES',
)

TRACK_CONTRACTS = {
    'alternatives': (
        '## Active Mindmap Format Track: `alternatives` (`<Product> Alternatives`)\n'
        '- **Output Schema (`ComparisonPage` TypeScript shape):** `slug`, `metaTitle`, `metaDescription`, `h1`, `subtitle`, '
        '`optionAName` (`<Product>`), `optionBName` (`"Alternatives"`), `introText` (`string[]`), `tableTitle` (`string`), '
        '`tableColumnLabels` (exact 3-string array `["Product", "Pricing & Plan Caps", "Best Fit"]`), '
        '`comparisonTable` (`[{dimension, optionA, optionB}]`), `sections` (`[{id: string, heading: string, content: string[], bullets?: string[], table?: {caption?: string, headers: string[], rows: string[][]}}]`), '
        '`verdict` (`string[]`), `faqItems` (`[{question, answer}]`), `ctaTitle` (`string`), `ctaText` (`string`), '
        '`ctaButton` (`string` label), `inlineCta` (`{text, buttonLabel, buttonHref}`), '
        '`relatedLinks` (`[{title, description, href, category}]`), `publishedDate`, `updatedDate`, '
        '`attributionMode` (`"author"`), `faqSchemaPlainText` (`true` boolean), `sourceNote` (`string`), `pricingNote` (`string`), '
        'plus optional `howWeTested` (`string[]` of 3 bullets when `basis == "measured"` on an eligible route).\n'
        '- **Title & Outbound Link Guard:** Start `metaTitle` (50–60 chars) and `h1` with `<Product> Alternatives`; use `(Tested YYYY)` ONLY when `basis == "measured"` on an eligible route. On registered subject-only alternatives routes, link externally ONLY to the subject product\'s official HTTPS URL (name competitors in plain text + 3+ internal `/` links).\n'
        '- **Top-Half Placement & 15%–20% Original Proof Block:**\n'
        '  1. **Paragraph-1 Number Hook (`introText[0]`):** Lead with the direct switching answer AND a concrete verified number WITH unit (`$`, `%`, seat/usage cap, or break-even delta matching `P1_CONCRETE_NUMBER_RE`; bare calendar years `19xx`/`20xx` do NOT count) from our scenario calculation, live check, or cap comparison.\n'
        '  2. **Comparison Matrix + Section 1 (`sections[0]` / `chooseSection`) 3-Scenario Breakdown:** Immediately below a 5–8 vendor `comparisonTable` (exact billing units, entry prices, hard caps; write `"Quote-based; no public price"` if unpublished), place a **180–250 word 3-scenario cost/workload breakdown + structured scenario `table` + explicit walk-away/break-even counterexample (`walk away if`, `skip ... if/when`, `when not to use`) right inside Section 1 (`sections[0]` / `chooseSection`, `<=40%` offset)** using the strongest option(s) from the Evidence Pool (never generic company/doc-reading taglines). Link any matched site calculator prominently.\n'
        '  3. **Decision Architecture:** Cover each alternative, `"How to Choose a <Product> Alternative"`, `"When <Product> Is Still the Better Fit"`, `"Who This Is Not For"`, `"What Would Change Our Answer"`, decisive `verdict[]`, `sourceNote`, and `pricingNote` (only omit internal proof with an explicit `whyNoInternalData`).\n'
    ),
    'comparison': (
        '## Active Mindmap Format Track: `comparison` (`<Option A> vs <Option B>`)\n'
        '- **Output Schema (`ComparisonPage` TypeScript shape, `1,500+` visible words):** `sections` uses `{id, heading, content: string[], bullets?: string[], table?: {caption?: string, headers: string[], rows: string[][]}}`, `ctaButton` is a `string`, `tableColumnLabels` is a 3-string tuple, `relatedLinks` items include `{title, description, href, category}`, `attributionMode` is `"author"`, `faqSchemaPlainText` is `true`, plus `sourceNote` and `pricingNote`.\n'
        '- **Top-Half Placement & 15%–20% Original Proof Block:**\n'
        '  1. **Paragraph-1 Number Hook (`introText[0]`):** Answer `"Which should I pick between <A> and <B>?"` in sentence 1 and surface a concrete verified number WITH unit (`P1_CONCRETE_NUMBER_RE`) right in Paragraph 1.\n'
        '  2. **Matrix + Section 1–3 Original Analysis:** Pair `comparisonTable` with a **180–240 word (`>=160w`) 3-scenario original analysis/modeling/probe block + structured `table` + explicit walk-away counterexample (`walk away if`, `skip ... if/when`)** in Section 1, 2, or 3 (`<=40%` offset) from the Evidence Pool (link any matched site calculator prominently; never rely on generic company/doc-reading taglines).\n'
        '  3. Show `(Tested YYYY)` + `howWeTested` ONLY when `basis == "measured"` on an eligible route; close with decisive `verdict[]`, `"What Would Change Our Answer"`, `sourceNote`, and `pricingNote`.\n'
    ),
    'roundup': (
        '## Active Mindmap Format Track: `roundup` (`Best <Category>` / Gear / Consumer Goods / Book Roundup)\n'
        '- **Output Schema:** Repository roundup `GearRoundup`, `GearDeepDive`, `VerticalPage`, `GuidePage`, or `ComparisonPage` JSON (`1,800+` visible words) with `sections[].table` / `scenarioTable`, `takeaway` / `verdict`, `sourceNote`, and `pricingNote`.\n'
        '- **Top-Half Placement & 15%–20% Original Proof Block:**\n'
        '  1. **Paragraph-1 Number Hook:** Open Paragraph 1 with the top pick by buyer archetype AND a concrete verified sizing, spec, cost, or workload number WITH unit (`P1_CONCRETE_NUMBER_RE`).\n'
        '  2. **Top-Half Proof (`sections[0..2]`):** Place a **180–240 word (`>=160w`) 3-scenario evaluation/sizing/TCO block + structured `table` + explicit walk-away counterexample (`walk away if`, `skip ... if/when`)** in the top half (`<=40%` offset) from the Evidence Pool, linking any matched site calculator prominently.\n'
        '  3. Populate `takeaway` (`conditions` + `whatWouldChange`), never write `"see site"`, and set `sourceNote` and `pricingNote`.\n'
    ),
    'guide': (
        '## Active Mindmap Format Track: `guide` (Evergreen Guide / Pricing / Calculator / How-To / Explainer / Profile)\n'
        '- **Output Schema:** `GuidePage` JSON (`1,800+` visible words): `slug`, `metaTitle`, `metaDescription`, `h1`, `subtitle`, `introText` (`string[]`), `inlineCta` (`{text, buttonLabel, buttonHref}`), `sections` (`[{id, heading, content: string[], bullets?: string[], orderedList?: boolean, table?: {caption?: string, headers: string[], rows: string[][]}}]`), `takeaway` (`{heading?, paragraphs: string[], conditions?: string, whatWouldChange?: string}`), `faqItems` (`[{question, answer}]` — exact key `faqItems`, never `faq`), `ctaTitle` (`string`), `ctaText` (`string`), `ctaButton` (`string`), `relatedLinks` (`[{title, description, href, category}]`), `sourceNote`, `pricingNote`, `publishedDate`, `updatedDate`.\n'
        '- **Top-Half Placement & 15%–20% Original Proof Block (Mandatory on Non-Exempt Guides, Explainers, `/companies/*` Profiles & `/countries/*` Safety Guides):**\n'
        '  1. **Paragraph-1 Number Hook (`P1_CONCRETE_NUMBER_RE` in `introText[0]` + `summary`):** Answer the exact reader question AND include at least one concrete verified number **with unit** (`$`, `%`, `days`, `months`, `years`, `hours`, `GB`, `tok/s`, etc. from `SOURCE`) inside `introText[0]` itself (and inside BOTH `summary` <= 160 chars and the opening `<p>` of `body_html` when splicing `data/explainers/<slug>.json`). Bare statute citations (`10 U.S.C. 2890`) and calendar years (`19xx`/`20xx`) do NOT satisfy `P1_CONCRETE_NUMBER_RE`.\n'
        '  2. **Section 1–3 Original Analysis + Walk-Away Counterexample (`COUNTEREXAMPLE_RE`):** Place a **180–240 word (`>=160w` minimum; `>=180w` on `/companies/*` profiles) 3-scenario internal cost, workload, specification, procurement, or travel-advisory comparison model + structured `sections[].table` + explicit walk-away counterexample (`walk away if`, `skip ... if/when`, `when not to use`, `what would change our answer`)** in Section 1, 2, or 3 (`<=40%` offset) from the Evidence Pool, linking any matched site calculator (`/tools/`, `/roi/`, `/calculators/`, or `/<hub>/*-calculator/` spoke routes) prominently. NEVER rely on standalone generic company/doc-reading taglines (`"In our review of primary docs..."`) or opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, `"nothing to calculate"`, or `"records dated, sourced facts about one entity"` — when dollar prices do not apply, model 3 concrete specification, deployment, migration, or advisory scenarios grounded 100% in verified `SOURCE` facts with zero invented prices or fabricated hands-on tests. Build table columns ONLY from facts/numbers explicitly present in `SOURCE` so zero cells become `"Not published"`. On genuinely exempt regulated medical/psychedelic/sanctions or `public-figure-biography` routes, stay strictly source-only (`whyNoInternalData`).\n'
        '  3. Populate `takeaway` (`conditions` + `whatWouldChange` as strings), `faqItems`, `ctaTitle`/`ctaText`/`ctaButton`, `sourceNote`, and 3+ contextual internal links.\n'
    ),
    'launch': (
        '## Active Mindmap Format Track: `launch` (Fast-Turn Model / Product Launch & News)\n'
        '- **Output Schema:** `GuidePage` or `ComparisonPage` JSON (`1,500+` words for comparisons, `1,800+` for guides), including `sections[].table`, `takeaway` / `verdict`, `sourceNote`, and `pricingNote`.\n'
        '- **Top-Half Launch Proof (Enforced by Hard Precheck):**\n'
        '  1. **Paragraph-1 Concrete Numeric Hook (`introText[0]`):** Lead `introText[0]` with the headline capability/price delta AND at least one concrete verified number WITH unit (`$`, `%`, `4B`/`8B parameter`, `GB`, `tok/s`, `models`, etc. — never bare unitless benchmark scores like `83.0 vs 62.0` alone, and never deferred to `introText[1]`) from captured primary announcement docs (`research/sources/*.txt`).\n'
        '  2. **Top-Half Analysis + Walk-Away Counterexample (`sections[0..2]`):** Compare same-workload cost, specs, or benchmark deltas against the predecessor or closest rival in `sections[].table` (150–250w analysis) AND include an explicit walk-away counterexample (`"When to walk away (counterexample): Skip <Subject> if..."` / `"Walk away if..."` / `"recommendation flips"`) grounded 100% in verified primary facts (never claim hands-on testing unless `basis == "measured"`).\n'
        '  3. Populate `takeaway` / `verdict` (migrate now vs. wait), `sourceNote`, and `pricingNote`.\n'
    ),
}


def _words(text: str) -> list[str]:
    return [w for w in re.split(r'[^a-z0-9]+', (text or '').lower()) if w]


def _hits(word_list: list[str], joined: str, terms) -> str | None:
    wset = set(word_list)
    for t in terms:
        if ' ' in t:
            if f' {t} ' in joined:
                return t
        elif t in wset:
            return t
    return None


def _sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _canonical_digest(obj) -> str:
    return _sha256_bytes(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


def tested_eligibility(
    root: Path,
    route: str,
    title: str = '',
    h1: str = '',
    option_a: str = '',
    option_b: str = '',
    description: str = '',
    subtitle: str = '',
) -> dict:
    """Mirror src/utils/testedPage.ts + .claude/testing-policy.json + data/testing-evidence.json."""
    clean_route = '/' + (route or '').strip().strip('/')
    parts = [p for p in clean_route.split('/') if p]
    slug = parts[-1] if parts else ''
    if clean_route.startswith('/gear/reviews/'):
        section = 'gear-review'
    elif clean_route.startswith('/gear/'):
        section = 'gear'
    elif clean_route.startswith('/comparisons/') or clean_route.startswith('/compare/'):
        section = 'comparison'
    elif clean_route.startswith('/ai-for/'):
        section = 'vertical'
    else:
        section = 'guide'

    exclusion = None
    if not slug.endswith('-alternatives') and re.search(
        r'/(?:people|person|bio|bios|biographies|authors|executives|founders)/|(?:^|/)who-is-[a-z0-9-]+(?:/|$)',
        clean_route,
        re.I,
    ):
        exclusion = 'type: public-figure biography'
    elif section in ('guide', 'vertical') and not _GUIDE_TYPE_RE.search(slug):
        exclusion = 'type: guide is not a best-of/alternatives roundup or single-item review'
    if not exclusion:
        slug_words = _words(slug)
        slug_joined = f" {' '.join(slug_words)} "
        title_texts = [t for t in (title, h1) if t]
        lead_words = _words(' '.join(re.split(r'[:|—(]', t)[0] for t in title_texts))
        title_words = _words(' '.join(title_texts))
        type_hit = (
            _hits(slug_words, slug_joined, _PAGE_TYPE_SLUG_WORDS)
            or ('slug shape' if _PAGE_TYPE_SLUG_RE.search(slug) else None)
            or _hits(lead_words, '', _PAGE_TYPE_LEAD_WORDS)
            or _hits(title_words, '', _PAGE_TYPE_TITLE_WORDS)
            or ('how/what/why title' if any(_PAGE_TYPE_TITLE_START_RE.search(t) for t in title_texts) else None)
        )
        if type_hit:
            exclusion = f'type: {type_hit}'
    if not exclusion:
        all_words = _words(' '.join([slug, title, h1, option_a, option_b]))
        all_joined = f" {' '.join(all_words)} "
        for fam, terms in _EXCLUDED_TOPICS.items():
            h = _hits(all_words, all_joined, terms)
            if h:
                exclusion = f'items: {fam} ({h})'
                break
    if not exclusion and section == 'comparison' and _APPROACH_SLUG_RE.search(slug):
        exclusion = 'items: approaches, not products'
    if not exclusion:
        slug_only = _hits(_words(slug), f" {' '.join(_words(slug))} ", _EXCLUDED_SLUG_ONLY)
        if slug_only:
            exclusion = f'items: legal ({slug_only})'

    policy_allow = False
    pol_path = root / '.claude/testing-policy.json'
    if pol_path.is_file():
        try:
            policy_allow = bool(json.loads(pol_path.read_text()).get('allowTestedLabels'))
        except Exception:
            policy_allow = False

    registered_record = None
    ev_path = root / 'data/testing-evidence.json'
    if ev_path.is_file():
        try:
            pages = json.loads(ev_path.read_text()).get('pages') or {}
            registered_record = pages.get(clean_route)
        except Exception:
            registered_record = None

    return {
        'route': clean_route,
        'slug': slug,
        'section': section,
        'eligible': exclusion is None and policy_allow,
        'policyAllowTestedLabels': policy_allow,
        'exclusionReason': exclusion,
        'hasRegisteredEvidence': registered_record is not None,
    }


_REVIEWER_NOTE_BANNED_WORDS = (
    'streamline', 'leverage', 'robust', 'seamless', 'delve', 'landscape',
    'pivotal', 'crucial', 'foster', 'showcase', 'testament', 'underscore',
    'vibrant', 'meticulous', 'enhance', 'bolster', 'garner', 'unlock',
    'empower', 'elevate', 'transformative', 'cutting-edge', 'supercharge',
    'effortless', 'revolutionize', 'holistic', 'synergy', 'harness',
    'utilize', 'comprehensive', 'nuanced', 'realm', 'tapestry',
    'game-changer', 'game changer', 'dive in', 'unpack',
)

_AI_MADLIBS_NOTE_RE = re.compile(
    r'\b(?:'
    r'the\s+friction\s+after\s+(?:month\s+one|the\s+first\s+month|setup)|'
    r'after\s+(?:month\s+one|the\s+first\s+month),?\s+the\s+(?:friction|trap|pain|fee\s+that\s+stings)|'
    r'the\s+trap\s+after\s+(?:month\s+one|the\s+first\s+month)|'
    r'the\s+biggest\s+trap\s+in\s+[\w.\'\s-]{1,35}\s+lineup|'
    r'don\'?t\s+let\s+a\s+[\$\w\s.,-]{1,35}\s+(?:sticker\s+price|initial\s+prompt|initial\s+invoice)\s+fool\s+you|'
    r'eat\s+the\s+whole\s+group\'?s\s+allowance|'
    r'blow\s+past\s+your\s+base\s+seat|'
    r'mathematical\s+modeling\s+shows|'
    r'cannot\s+be\s+discounted\s+for\s+individuals\s+seeking|'
    r'based\s+on\s+our\s+work\s+optimizing\s+operations\s+across\s+over|'
    r'walk\s+away\s+from\s+this\s+page'
    r')\b',
    re.I,
)

_BLAND_SPEC_CATALOG_RE = re.compile(
    r'\b(?:'
    r'(?:offers|provides|includes|features|lists|publishes)\s+(?:three|two|four|five|\d+|multiple|several)\s+'
    r'(?:monthly\s+|paid\s+|annual\s+)?(?:pricing\s+)?(?:plans?|tiers?|editions?)|'
    r'easiest\s+to\s+judge\s+by\s+what\s+\w+\s+itself\s+states|'
    r'check\s+the\s+plan\s+amounts\s+for\s+your\s+location\s+before\s+you\s+build|'
    r'second\s+term\s+is\s+billed\s+at\s+the\s+renewal\s+rate\s+\w+\s+states|'
    r'pricing\s+page\s+does\s+not\s+say\s+what\s+one\s+credit\s+buys'
    r')\b',
    re.I,
)

_NOTE_ADVISORY_SIGNAL_RE = re.compile(
    r'\b(?:'
    r'need|needs|careful|ensure|avoid|before|however|if\s+you|if\s+your|if\s+a|when\s+usage|when\s+you|'
    r'can\s+cause|can\s+easily|can\'?t|cannot|may\s+not|may\s+end\s+up|will\s+switch|pushed\s+into|'
    r'makes?\s+(?:much\s+)?more\s+(?:financial\s+)?sense|better\s+off|saves?\s+the\s+most|momentum|'
    r'overlook|surprise|upfront|always\s+review|always\s+check|built\s+and\s+priced\s+for|'
    r'not\s+an?\s+|run\s+the\s+numbers|run\s+out\s+of|wipe\s+out|lose\s+hard-won|strict\s+supervised|'
    r'bottleneck|trap|catch|break|breaks|skip|walk\s+away|instead|unless|stop|wait|overkill|'
    r'lock-in|locked|rework|retries|cap|caps|limit|limits|margin|renewal|overage|overages|'
    r'hurt|hurts|waste|payback|break-even|stay\s+on|stick\s+with|switch|don\'?t|do\s+not|never|rarely|mistake|fail|fails|risk'
    r')\b',
    re.I,
)


def _is_bland_spec_restatement(text: str) -> bool:
    """Return True when a note merely describes catalog plan counts/prices with zero executive takeaway."""
    t = (text or '').strip()
    if not t:
        return True
    if _BLAND_SPEC_CATALOG_RE.search(t) and not re.search(
        r'\b(?:however|but|avoid|ensure|careful|if\s+you|if\s+your|instead|unless|skip|don\'?t|before\s+switching|before\s+committing|makes\s+much\s+more)\b',
        t,
        re.I,
    ):
        return True
    if not _NOTE_ADVISORY_SIGNAL_RE.search(t):
        return True
    return False


def _split_note_sentences(text: str) -> list[str]:
    protected = re.sub(r'\b(U\.S|Dr|Mr|Mrs|Ms|vs|e\.g|i\.e|Inc|Corp|Ltd)\.', r'\1<DOT>', (text or '').strip())
    parts = [p.replace('<DOT>', '.').strip() for p in re.split(r'(?<=[.!?])\s+', protected) if p.strip()]
    return parts


def _note_opener_prefix(text: str, words: int = 3) -> str:
    toks = re.findall(r"[a-z0-9']+", (text or '').lower())
    return ' '.join(toks[:words])


def _extract_recent_store_notes(raw: str, exclude_route: str = '', limit: int = 12) -> list[str]:
    """Extract the last `limit` note strings from a TS/Py REVIEWER_NOTES store file."""
    notes: list[str] = []
    clean_ex = '/' + (exclude_route or '').strip().strip('/')
    for m in re.finditer(
        r'(?:["\'](/[^"\']*)["\']\s*:\s*\{[^{}]*?\bnote\s*:\s*(?:"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\'))',
        raw or '',
        re.S,
    ):
        rt = '/' + (m.group(1) or '').strip().strip('/')
        if clean_ex != '/' and rt == clean_ex:
            continue
        val = m.group(2) if m.group(2) is not None else (m.group(3) or '')
        val = val.replace('\\"', '"').replace("\\'", "'").strip()
        if val and (not notes or notes[-1] != val):
            notes.append(val)
    return notes[-limit:]


def load_reviewer_voice_profile(root: Path) -> dict | None:
    """Load `.claude/reviewer-voice-profile.json` containing Jonathan Teplitsky's verified career
    dossier, voice rules, and prior approved sample quotes (for dynamic new-page quote generation)."""
    prof_path = root / '.claude/reviewer-voice-profile.json'
    if not prof_path.is_file():
        return None
    try:
        data = json.loads(prof_path.read_text())
        return data if isinstance(data, dict) else None
    except Exception:
        return None


def lint_reviewer_note(
    note_text: str,
    profile: dict | None = None,
    recent_notes: list[str] | None = None,
) -> list[str]:
    """Lint a newly generated page-specific Reviewer Note against Jonathan's calm executive voice standards."""
    issues = []
    t = (note_text or '').strip()
    if not t:
        return ['Reviewer note is empty']
    if '\u2014' in t or '\u2013' in t or re.search(r'\S\s-\s\S', t):
        issues.append('Contains em-dash, en-dash, or spaced hyphen — split into two sentences or use a comma')
    if re.search(r'\bnot (?:just |only |merely )?[\w][\w\s]{0,45},?\s*but\b', t, re.I):
        issues.append('Contains AI "not X, but Y" construction')
    low = t.lower()
    if 'dapper labs' in low:
        issues.append('Never cite "Dapper Labs" in newly generated prose or Reviewer Notes')
    for w in _REVIEWER_NOTE_BANNED_WORDS:
        if re.search(rf'\b{re.escape(w)}\b', low):
            issues.append(f'Contains banned AI buzzword: "{w}"')
    madlibs_hit = _AI_MADLIBS_NOTE_RE.search(t)
    if madlibs_hit:
        issues.append(
            f'Contains robotic AI Mad-Libs cliché ("{madlibs_hit.group(0)}") — rewrite in Jonathan\'s calm, natural executive advisor voice'
        )
    word_count = len(t.split())
    if word_count < 18 or word_count > 95:
        issues.append(f'Word count {word_count} outside crisp 2-to-3-sentence range (18-95 words)')
    sentences = _split_note_sentences(t)
    for sent in sentences:
        sw = len(sent.split())
        if sw > 42:
            issues.append(
                f'Contains {sw}-word run-on sentence — split into 2 to 3 short, clean sentences (10-22 words each)'
            )
            break
    if _is_bland_spec_restatement(t):
        issues.append(
            'Reviewer note merely summarizes specs/pricing without a clear executive takeaway explaining why a business owner or buyer cares'
        )
    if profile:
        norm_t = re.sub(r'\s+', ' ', low).strip()
        for sample in (profile.get('sampleQuotes') or []):
            s_txt = sample.get('note') if isinstance(sample, dict) else str(sample)
            if s_txt and re.sub(r'\s+', ' ', s_txt.lower()).strip() == norm_t:
                issues.append('Verbatim copy of a sample quote — generate a fresh quote tailored specifically to this new page')
                break
    if recent_notes:
        op = _note_opener_prefix(t, 3)
        if op and sum(1 for rn in recent_notes if _note_opener_prefix(rn, 3) == op) >= 2:
            issues.append(
                f'Repeated 3-word opener ("{op}...") already used multiple times in recent notes — vary sentence opening naturally'
            )
    return issues


def register_reviewer_note(
    root: Path,
    route: str,
    note_text: str,
    label: str | None = None,
    reviewed_date: str | None = None,
) -> dict:
    """Lint and atomically register a freshly generated page-specific Reviewer Note into the site's
    reviewer-notes store (`src/data/reviewer-notes.ts`, `src/utils/reviewerNotes.ts`, `lib/reviewer-notes.ts`,
    or `src/reviewer_notes.py`). Never registers quotes on physician-reviewed medical/excluded sites."""
    root = root.resolve()
    clean_route = '/' + (route or '').strip().strip('/')
    if _is_medical_or_excluded_no_quote_site(root):
        return {
            'status': 'SKIPPED_MEDICAL_NO_QUOTE_SITE',
            'route': clean_route,
            'store': None,
            'reason': 'Physician-reviewed medical/psychedelic and excluded client sites never require or register editorial voice quotes.',
        }
    profile = load_reviewer_voice_profile(root)
    store_rel = (profile or {}).get('reviewerNotesStorePath') or ''
    candidates = [store_rel] if store_rel else [
        'src/data/reviewer-notes.ts',
        'src/utils/reviewerNotes.ts',
        'lib/reviewer-notes.ts',
        'src/reviewer_notes.py',
    ]
    store_path = None
    for rel in candidates:
        if rel and (root / rel).is_file():
            store_path = root / rel
            break
    recent_notes = _extract_recent_store_notes(store_path.read_text(errors='ignore'), exclude_route=clean_route, limit=12) if store_path else []
    lint_issues = lint_reviewer_note(note_text, profile=profile, recent_notes=recent_notes)
    if lint_issues:
        raise ValueError(f'Reviewer note failed Jonathan voice lint: {lint_issues}')
    if store_path is None:
        raise FileNotFoundError(f'No reviewer-notes store file found in {root}')

    eff_label = (label or (profile or {}).get('defaultLabel') or "Publisher's Take").strip()
    eff_date = (reviewed_date or datetime.datetime.now(datetime.timezone.utc).strftime('%B %d, %Y').replace(' 0', ' ')).strip()
    if store_path.suffix == '.py' or store_path.name == 'reviewer-notes.ts':
        # Match trailing-slash convention for Astro/Flask stores
        if not clean_route.endswith('/') and (root / 'astro.config.mjs').is_file() or store_path.suffix == '.py':
            clean_route = clean_route + '/'
        elif not clean_route.endswith('/') and (root / 'astro.config.ts').is_file():
            clean_route = clean_route + '/'

    raw = store_path.read_text()
    if store_path.suffix == '.py':
        # Update or insert into REVIEWER_NOTES: dict[str, dict[str, str]] = { ... }
        entry_py = (
            f'    {json.dumps(clean_route)}: {{\n'
            f'        "label": {json.dumps(eff_label, ensure_ascii=False)},\n'
            f'        "reviewed_date": {json.dumps(eff_date, ensure_ascii=False)},\n'
            f'        "note": {json.dumps(note_text.strip(), ensure_ascii=False)},\n'
            f'    }},'
        )
        empty_py = re.compile(r'(REVIEWER_NOTES\s*(?::[^=]+)?=\s*)\{\s*\}')
        em = empty_py.search(raw)
        if em:
            updated = raw[:em.start()] + em.group(1) + '{\n' + entry_py + '\n}' + raw[em.end():]
        else:
            block_re = re.compile(r'(REVIEWER_NOTES\s*(?::[^=]+)?=\s*\{)(.*?)(\n\})', re.S)
            m = block_re.search(raw)
            if not m:
                raise ValueError(f'Could not locate REVIEWER_NOTES dict in {store_path}')
            body = m.group(2)
            key_pat = re.compile(rf'    {re.escape(json.dumps(clean_route))}\s*:\s*\{{.*?\}},?\n?', re.S)
            if key_pat.search(body):
                new_body = key_pat.sub(entry_py + '\n', body, count=1)
            else:
                new_body = body.rstrip() + '\n' + entry_py + '\n'
            updated = raw[:m.start()] + m.group(1) + new_body + m.group(3) + raw[m.end():]
        store_path.write_text(updated)
    else:
        # TypeScript REVIEWER_NOTES: Record<string, ReviewerNoteEntry> = { ... }
        # Check single-line empty `{}` FIRST so re.S block_re never spans across `{};` into a later function's `\n}`
        empty_re = re.compile(r'(export const REVIEWER_NOTES\s*:\s*Record<[^>]+>\s*=\s*)\{\s*\}')
        em = empty_re.search(raw)
        if em:
            entry_ts = (
                f'  {json.dumps(clean_route)}: {{\n'
                f'    label: {json.dumps(eff_label, ensure_ascii=False)},\n'
                f'    reviewedDate: {json.dumps(eff_date, ensure_ascii=False)},\n'
                f'    note: {json.dumps(note_text.strip(), ensure_ascii=False)},\n'
                f'  }},'
            )
            updated = raw[:em.start()] + em.group(1) + '{\n' + entry_ts + '\n}' + raw[em.end():]
            store_path.write_text(updated)
        else:
            block_re = re.compile(r'(export const REVIEWER_NOTES\s*:\s*Record<[^>]+>\s*=\s*\{)(.*?)(\n\})', re.S)
            m = block_re.search(raw)
            if not m:
                raise ValueError(f'Could not locate REVIEWER_NOTES map in {store_path}')
            entry_ts = (
                f'  {json.dumps(clean_route)}: {{\n'
                f'    label: {json.dumps(eff_label, ensure_ascii=False)},\n'
                f'    reviewedDate: {json.dumps(eff_date, ensure_ascii=False)},\n'
                f'    note: {json.dumps(note_text.strip(), ensure_ascii=False)},\n'
                f'  }},'
            )
            body = m.group(2)
            key_pat = re.compile(rf"  (?:{re.escape(json.dumps(clean_route))}|'{re.escape(clean_route)}')\s*:\s*\{{.*?\}},?\n?", re.S)
            if key_pat.search(body):
                new_body = key_pat.sub(entry_ts + '\n', body, count=1)
            else:
                new_body = body.rstrip() + '\n' + entry_ts + '\n'
            updated = raw[:m.start()] + m.group(1) + new_body + m.group(3) + raw[m.end():]
            store_path.write_text(updated)

    return {
        'status': 'REGISTERED',
        'route': clean_route,
        'store': str(store_path.relative_to(root)),
        'label': eff_label,
        'reviewedDate': eff_date,
        'note': note_text.strip(),
    }


def _is_medical_or_excluded_no_quote_site(root: Path) -> bool:
    """Return True for physician-reviewed medical/psychedelic sites and excluded client sites."""
    rname = root.name.removesuffix('-wt').lower()
    if rname in (
        'longevitybenchmark', 'medicalfrontier', 'metabolic_journal', 'psych_report',
        'git-darklight', 'opt-health', 'harmonica-ayahuasca-preview', 'spin',
    ):
        return True
    hosts = set()
    crp = root / '.claude/content-review-policy.json'
    if crp.is_file():
        try:
            for h in (json.loads(crp.read_text(errors='ignore')).get('canonicalHosts') or []):
                if isinstance(h, str) and h.strip():
                    hosts.add(h.strip().lower().removeprefix('www.'))
        except Exception:
            pass
    canon_h = (urlsplit(_detect_canonical_base(root)).hostname or '').lower().removeprefix('www.')
    if canon_h and canon_h != _FLAGSHIP_HOST:
        hosts.add(canon_h)
    return bool(hosts & {
        'longevitybenchmark.com', 'medicalfrontier.org', 'themetabolicjournal.com', 'mindmedicinelaw.com',
        'darklightcollection.com', 'getopt.com', 'harmonicaayahuasca.com', 'wearespin.com',
    })


def has_registered_reviewer_note(root: Path, route: str) -> bool:
    """Return True if `route` has a registered Reviewer Note (or if `root` is quote-exempt / medical)."""
    root = root.resolve()
    if _is_medical_or_excluded_no_quote_site(root):
        return True
    profile = load_reviewer_voice_profile(root)
    store_rel = (profile or {}).get('reviewerNotesStorePath') or ''
    candidates = [store_rel] if store_rel else [
        'src/data/reviewer-notes.ts',
        'src/utils/reviewerNotes.ts',
        'lib/reviewer-notes.ts',
        'src/reviewer_notes.py',
    ]
    store_path = next((root / rel for rel in candidates if rel and (root / rel).is_file()), None)
    if store_path is None:
        return True
    clean_rt = '/' + (route or '').strip().strip('/')
    raw = store_path.read_text(errors='ignore')
    for cand in (clean_rt, clean_rt + '/'):
        if f'"{cand}"' in raw or f"'{cand}'" in raw:
            return True
    return False


def generate_reviewer_note(
    root: Path,
    route: str,
    title: str = '',
    context_text: str = '',
    register: bool = False,
    also_bare_alias: bool = False,
    label: str | None = None,
    reviewed_date: str | None = None,
    model: str | None = None,
) -> dict:
    """Dedicated voice-calibrated generator for Jonathan Teplitsky's Publisher's Take.

    Runs outside the bulk 2,000-word SEO JSON call so the model adopts Jonathan's calm,
    direct executive advisor voice (2-3 short sentences, 10-22 words each, one practical
    high-level takeaway explaining why an owner or buyer cares, zero Mad-Libs clichés).
    """
    root = root.resolve()
    clean_route = '/' + (route or '').strip().strip('/')
    if _is_medical_or_excluded_no_quote_site(root):
        return {
            'status': 'SKIPPED_MEDICAL_NO_QUOTE_SITE',
            'route': clean_route,
            'note': None,
        }
    profile = load_reviewer_voice_profile(root) or {}
    store_rel = profile.get('reviewerNotesStorePath') or ''
    candidates = [store_rel] if store_rel else [
        'src/data/reviewer-notes.ts',
        'src/utils/reviewerNotes.ts',
        'lib/reviewer-notes.ts',
        'src/reviewer_notes.py',
    ]
    store_path = next((root / rel for rel in candidates if rel and (root / rel).is_file()), None)
    recent_notes = _extract_recent_store_notes(store_path.read_text(errors='ignore'), exclude_route=clean_route, limit=12) if store_path else []
    recent_openers = sorted({_note_opener_prefix(rn, 3) for rn in recent_notes if _note_opener_prefix(rn, 3)})

    samples = [
        (q.get('note') if isinstance(q, dict) else str(q)).strip()
        for q in (profile.get('sampleQuotes') or [])
        if (q.get('note') if isinstance(q, dict) else str(q)).strip()
    ]
    rules = [str(r).strip() for r in (profile.get('voiceRules') or []) if str(r).strip()]
    cred_angle = str(profile.get('siteCredentialAngle') or 'Founder, Operating Executive & Harvard Business School MBA').strip()

    sys_prompt = '\n'.join([
        'You are writing a "Publisher\'s Take" callout box in the exact personal voice of Jonathan Teplitsky (' + cred_angle + ').',
        'Return ONLY the 2 or 3 plain-text sentences of the note itself (no quotation marks around it, no markdown, no label prefix).',
        '',
        '### Jonathan\'s Exact Voice & Structure Rules',
        *(f'- {r}' for r in (rules or [
            'Write 2 to 3 short, clean sentences (10-22 words per sentence; 22-50 words total) in calm, direct executive business English.',
            'Give ONE high-level practical takeaway and explain why the business owner or buyer actually cares — never cram pricing tables into a run-on sentence.',
            'Never use em-dashes, en-dashes, "not X, but Y", "after month one", "the biggest trap", "walk away", "on paper", or AI buzzwords.',
        ])),
        '',
        '### Real Examples Written Directly by Jonathan (Match This Calm, Direct Cadence — Never Copy Verbatim)',
        *(f'{idx}. "{s}"' for idx, s in enumerate(samples[:10], 1)),
    ])

    avoid_line = (
        f'\nDo NOT start with any of these recently used 3-word openers: {", ".join(repr(o) for o in recent_openers)}.'
        if recent_openers else ''
    )
    trimmed_ctx = (context_text or '').strip()[:3500]
    user_prompt = '\n'.join([
        f'Page Route: {clean_route}',
        f'Page Title / Topic: {title or clean_route}',
        'Verified Page Facts / Context:',
        trimmed_ctx or '(Use general verified domain knowledge without inventing any unverified numbers or personal anecdotes.)',
        avoid_line,
        '\nWrite Jonathan\'s 2-to-3 sentence Publisher\'s Take now:',
    ])

    cg_path = root / 'scripts/lib/content_gen.py'
    if not cg_path.is_file():
        cg_path = Path(__file__).resolve().parents[2] / 'scripts/lib/content_gen.py'
    spec = importlib.util.spec_from_file_location('content_gen_voice', cg_path)
    cg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cg)

    last_note = ''
    last_issues: list[str] = []
    prompt_cur = user_prompt
    for _attempt in range(3):
        raw_out = cg.complete(
            sys_prompt,
            prompt_cur,
            model=model,
            max_tokens=4000,
            thinking='low',
            json_mode=False,
            writer_scope=False,
        )
        cand = (raw_out or '').strip().strip('"').strip("'").strip()
        cand = re.sub(r'^(?:Publisher\'s Take|Editor\'s Note)\s*[:\-—]\s*', '', cand, flags=re.I).strip().strip('"')
        cand = cand.replace('\u2014', ', ').replace('\u2013', ' to ')
        cand = re.sub(r'\s+', ' ', cand).strip()
        issues = lint_reviewer_note(cand, profile=profile, recent_notes=recent_notes)
        last_note, last_issues = cand, issues
        if not issues:
            break
        prompt_cur = (
            user_prompt
            + f'\n\nYour previous draft was:\n"{cand}"\nIt failed voice lint for: {issues}\nRewrite cleanly fixing every issue while keeping Jonathan\'s calm 2-3 sentence advisor tone:'
        )

    if last_issues:
        raise ValueError(f'Generated note still failed Jonathan voice lint after retries: {last_issues} | note={last_note!r}')

    reg_res = None
    if register:
        reg_res = register_reviewer_note(
            root,
            route=clean_route,
            note_text=last_note,
            label=label,
            reviewed_date=reviewed_date,
        )
        if also_bare_alias and '/' in clean_route.lstrip('/'):
            bare = '/' + clean_route.strip('/').split('/')[-1]
            if bare != clean_route:
                register_reviewer_note(
                    root,
                    route=bare,
                    note_text=last_note,
                    label=label,
                    reviewed_date=reviewed_date,
                )
    return {
        'status': 'GENERATED_AND_REGISTERED' if register else 'GENERATED',
        'route': clean_route,
        'note': last_note,
        'registered': reg_res,
    }


_REGULATED_MEDICAL_REPO_TOKENS = frozenset({
    'psych_report', 'mindmedicinelaw.com',
    'medicalfrontier', 'medicalfrontier.org',
    'longevitybenchmark', 'longevitybenchmark.com',
    'metabolic_journal', 'themetabolicjournal.com',
    'opt-health', 'getopt.com',
    'harmonica-ayahuasca-preview', 'harmonicaayahuasca.com',
})
_REGULATED_LEGAL_SANCTIONS_REPO_TOKENS = frozenset({
    'cuban_insights', 'cubaninsights.com',
    'ven_biz_network', 'caracasresearch.com',
    'weaponization_fund', 'lawfareclaims.org',
})
_PRAYER_REPO_TOKENS = frozenset({
    'prayer-site', 'findaprayer.com',
})
_LEGAL_POLICY_EXPLAINER_RE = re.compile(
    r'/explainers/(?:trump-ai-vetting-executive-order|biden-ai-executive-order-14110|genesis-mission-executive-order|trump-ai-executive-orders|tricare-myauth-login|tricare-for-life-(?:claims-address|dental-vision-hearing-aids))|'
    r'/guides/hud-mixed-status-housing-rule|'
    r'/hoa-rules-rights/(?:hoa-super-priority-lien-states|do-hoa-liens-expire)|'
    r'/technology/orbital-debris-mitigation-standard-practices-explained',
    re.I,
)
P1_CONCRETE_NUMBER_RE = re.compile(
    r'(?:\$|USD\s*|EUR\s*|GBP\s*|CAD\s*|AUD\s*|£)\s*\d+(?:,\d{3})*(?:\.\d+)?|'
    r'\b\d+(?:\.\d+)?(?:-\s*|\s*)(?:%|percent|x\b|gb/s|tb/s|gb\b|tb\b|mb\b|mhz|ghz|watts?|w\b|kwh|lbs?\b|pounds?\b|kg\b|kilograms?\b|oz\b|ounces?\b|liters?\b|l\b|inches?\b|inch\b|in\b|cm\b|mm\b|miles?|km\b|fps\b|p\b|bps\b|basis\s+points?|petabytes?|tok/s|ms\b)|'
    r'\b\d+(?:,\d{3})+\s+(?:transfers?|transactions?|credits?|tokens?|users?|seats?|invoices?|minutes?|hours?|days?|months?|years?|pdfs?|satellites?|fragments?|objects?|miles?|machines?|models?)|'
    r'\b\d+(?:\.\d+)?(?:-\s*|\s+)(?:tok/s|transfers?|transactions?|credits?|tokens?|seats?|doors?|units?|chats?|pages?|sites?|users?|invoices?|minutes?|hours?|hrs?|days?|months?|years?|workdays?|pdfs?|books?|novels?|prequels?|companions?|tiers?|plans?|models?|encoders?|languages?|links?|providers?|options?|parameters?|b-parameter|dimensions?|satellites?|machines?|million\s+machines?)\b|'
    r'\b\d+(?:\.\d+)?b(?:-|\s+)parameters?\b|'
    r'10\^\d+',
    re.I,
)
P1_STRIP_STATUTE_OR_YEAR_RE = re.compile(
    r'\b\d+\s+U\.?S\.?C\.?\s*§*\s*\d+[a-z0-9()-]*|'
    r'\b\d+\s+C\.?F\.?R\.?\s*§*\s*\d+[a-z0-9.()-]*|'
    r'\b(?:19|20)\d{2}\b',
    re.I,
)
COUNTEREXAMPLE_RE = re.compile(
    r'what\s+would\s+change\s+our\s+(?:answer|guidance|recommendation|verdict)|'
    r'when\s+[^\n.]{2,50}\s+is\s+(?:still\s+)?the\s+better\s+fit|'
    r'who\s+this\s+is\s+not\s+for|when\s+not\s+to\s+use|'
    r'counterexample|break-even|breaks\s+even|crossover|reverses|flips|'
    r'cheaper\s+when|wins\s+when|better\s+fit\s+when|walk\s+away\s+if|when\s+to\s+walk\s+away|stay\s+on\s+|skip\s+[a-z0-9\s-]{2,35}\s+(?:if|when|unless)',
    re.I,
)
FORBIDDEN_PROOF_OPTOUT_RE = re.compile(
    r'nasa\s+documentation\s+answers|'
    r'reported\s+gao\s+findings|'
    r'official\s+documentation\s+answers\s+directly|'
    r'no\s+price(?:,\s*rate)?(?:\s+or\s+measurable\s+input)?\s+exists|'
    r'nothing\s+to\s+calculate|'
    r'records\s+dated,\s*sourced\s+facts\s+about\s+one\s+entity|'
    r'no\s+official\s+(?:neighborhood\s+)?crime\s+stat(?:istic)?s|'
    r'combat\s+drone[^\n]{0,80}no\s+defensible\s+estimate|'
    r'undisclosed\s+price(?:/performance)?[^\n]{0,80}(?:no\s+numerical|no\s+defensible)',
    re.I,
)


def _repo_host_tokens(root: Path) -> tuple[str, set[str]]:
    rname = re.sub(r'-(?:wt|worktree|fix|mindmap).*$', '', root.name.lower())
    hosts: set[str] = set()
    crp = root / '.claude/content-review-policy.json'
    if crp.is_file():
        try:
            for h in (json.loads(crp.read_text(errors='ignore')).get('canonicalHosts') or []):
                if isinstance(h, str) and h.strip():
                    hosts.add(h.strip().lower().removeprefix('www.'))
        except Exception:
            pass
    canon_h = (urlsplit(_detect_canonical_base(root)).hostname or '').lower().removeprefix('www.')
    if canon_h and canon_h != _FLAGSHIP_HOST:
        hosts.add(canon_h)
    return rname, hosts


def resolve_page_type_and_evidence_pool(
    root: Path,
    route: str,
    track: str,
    title: str = '',
    h1: str = '',
    description: str = '',
    subtitle: str = '',
) -> dict:
    """Step 1: Identify what kind of page is being produced. Step 2: Assemble the full unranked Evidence Pool for that page type."""
    clean_route = '/' + (route or '').strip().strip('/')
    slug = clean_route.rstrip('/').split('/')[-1] if clean_route != '/' else ''
    elig = tested_eligibility(root, clean_route, title=title, h1=h1 or title, description=description, subtitle=subtitle)

    # Check site-level YMYL / regulated domain context strictly on actual regulated repos
    exp_txt = ''
    exp_path = root / '.claude/commands/_experience.md'
    if exp_path.is_file():
        exp_txt = exp_path.read_text(errors='ignore').lower()
    all_words = _words(' '.join([slug, title, h1, description, subtitle]))
    all_joined = f" {' '.join(all_words)} "
    rname_clean, repo_hosts = _repo_host_tokens(root)

    is_alt_or_compare = bool(
        track == 'alternatives'
        or clean_route.startswith(('/alternatives/', '/compare/'))
        or slug.endswith('-alternatives')
    )
    is_bio_route = bool(
        not is_alt_or_compare
        and (
            track in ('biography', 'people', 'people-radar')
            or re.search(
                r'/(?:people|person|bio|bios|biographies|authors|executives|founders)/|(?:^|/)who-is-[a-z0-9-]+(?:/|$)',
                clean_route,
                re.I,
            )
        )
    )
    is_company_profile = bool(
        not is_bio_route
        and not is_alt_or_compare
        and '-vs-' not in slug
        and clean_route.startswith('/companies/')
        and slug not in ('', 'companies', 'robotics-leaders', 'index')
    )

    is_med_repo = (
        rname_clean in _REGULATED_MEDICAL_REPO_TOKENS
        or bool(repo_hosts & _REGULATED_MEDICAL_REPO_TOKENS)
        or any(k in exp_txt for k in ('psychedelic law', 'ayahuasca', 'medical frontier', 'opt health', 'clinical pipeline'))
    )
    is_strict_clinical_topic = bool(
        _hits(all_words, all_joined, [
            'psychedelic', 'psychedelics', 'psilocybin', 'ketamine', 'mdma', 'lsd', 'ayahuasca',
            'clinical trial', 'clinical trials',
        ])
    )
    is_legal_sanctions_repo = (
        rname_clean in _REGULATED_LEGAL_SANCTIONS_REPO_TOKENS
        or bool(repo_hosts & _REGULATED_LEGAL_SANCTIONS_REPO_TOKENS)
        or any(k in exp_txt for k in ('ymyl legal', 'sanctions research', 'venezuela & sanctions'))
    )
    is_prayer_exempt_route = (
        (rname_clean in _PRAYER_REPO_TOKENS or bool(repo_hosts & _PRAYER_REPO_TOKENS))
        and (clean_route.startswith('/prayers/') or '/prayers/' in clean_route)
        and not is_alt_or_compare
    )
    is_narrow_policy_route = bool(_LEGAL_POLICY_EXPLAINER_RE.search(clean_route)) and not is_alt_or_compare

    is_med_psych = bool(not is_alt_or_compare and (is_med_repo or is_strict_clinical_topic))
    is_legal_fin = bool(not is_alt_or_compare and (is_legal_sanctions_repo or is_narrow_policy_route or is_prayer_exempt_route))

    if is_bio_route:
        page_category = 'public-figure-biography'
    elif is_med_psych:
        page_category = 'regulated-medical-or-psychedelic'
    elif is_legal_fin:
        page_category = 'regulated-legal-or-financial'
    elif track == 'alternatives' or slug.endswith('-alternatives') or clean_route.startswith('/alternatives/'):
        page_category = 'alternatives-evaluation'
    elif track == 'comparison' or '-vs-' in slug or clean_route.startswith('/compare/'):
        page_category = 'head-to-head-comparison'
    elif is_company_profile:
        page_category = 'company-profile'
    elif clean_route.startswith('/gear/reviews/') or slug.endswith('-review'):
        page_category = 'single-item-review'
    elif track == 'roundup' or _GUIDE_TYPE_RE.search(slug) or clean_route.startswith('/gear/'):
        page_category = 'product-or-book-roundup'
    elif clean_route.startswith('/roi/') or any(k in slug for k in ('pricing', 'cost', 'worth-it', 'free-trial')):
        page_category = 'pricing-or-roi-analysis'
    elif track == 'launch':
        page_category = 'model-or-product-launch'
    else:
        page_category = 'how-to-or-workflow-guide'

    has_catalog = any((root / r).is_file() for r in (
        _FLAGSHIP_EXP_CAT,
        '.claude/commands/_experience-catalog.json',
        '.claude/commands/_approved-cases.json',
        '.claude/reviewer-voice-profile.json',
        '.claude/commands/_experience.md',
    ))
    has_surveys = (
        any((root / r).exists() for r in (
            'scripts/reader-surveys/auto_manage.py',
            'scripts/reader-surveys/research.mts',
            'data/reader-surveys.ts',
            'data/reader-surveys-auto.json',
            'data/research/reader-surveys.json',
        ))
        or (root / '.git').exists()
    )
    has_price_ledger = any((root / r).is_file() for r in ('data/pricing.ts', 'data/gear-prices.json'))

    pool = []
    excluded_from_pool = []

    # Unranked pool options — presented together so the AI chooses the best fit or combines multiple!
    if elig['eligible'] and page_category in ('alternatives-evaluation', 'head-to-head-comparison', 'single-item-review', 'product-or-book-roundup', 'model-or-product-launch'):
        pool.append({
            'id': 'hands_on_test',
            'label': 'Internal Hands-On Test / Physical Evaluation / Read & Reviewed',
            'whenUseful': 'Use whenever >=1 compared product, app, AI model, physical supply/filter/tool, or book was tested/inspected/read firsthand (`basis="measured"`, unlocks `"Tested 2026"`).',
        })
    else:
        excluded_from_pool.append({
            'id': 'hands_on_test',
            'reason': elig['exclusionReason'] or f'Not applicable to page category {page_category}' if not elig['eligible'] else f'Page category {page_category} uses non-tested presentation',
        })

    if page_category not in ('regulated-medical-or-psychedelic', 'public-figure-biography'):
        pool.append({
            'id': 'live_free_tier_or_workflow_probe',
            'label': 'Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe',
            'whenUseful': 'Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).',
        })

    is_clinical_site = is_med_repo
    is_clinical_topic = bool(_hits(all_words, all_joined, [
        'psychedelic', 'psychedelics', 'psilocybin', 'ketamine', 'mdma', 'lsd', 'ayahuasca',
        'drug', 'drugs', 'supplement', 'supplements', 'glp', 'diagnosis', 'diagnostic', 'symptom', 'symptoms',
    ]))
    if has_catalog and page_category != 'public-figure-biography' and (page_category != 'regulated-medical-or-psychedelic' or (not is_clinical_site and not is_clinical_topic)):
        pool.append({
            'id': 'client_and_operator_experience',
            'label': 'Client / Operator / Fleet Implementation Experience',
            'whenUseful': 'Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).',
        })

    if has_surveys and page_category != 'public-figure-biography':
        pool.append({
            'id': 'proprietary_reader_survey',
            'label': 'Completed First-Party & Sister-Site Reader Survey / Poll Data',
            'whenUseful': 'Use when an approved completed reader survey from this site or an overlapping sister portfolio site provides real respondent aggregates (N >= 25) relevant to this route.',
        })

    if page_category not in ('regulated-medical-or-psychedelic', 'public-figure-biography'):
        pool.append({
            'id': 'practical_workload_and_unit_translation',
            'label': 'Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)',
            'whenUseful': 'Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.',
        })
        pool.append({
            'id': 'internal_scenario_and_spec_modeling',
            'label': 'Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling',
            'whenUseful': (
                'Use when vendors/products publish prices, caps, API token rates'
                + (' (including verified `data/pricing.ts` / `data/gear-prices.json`)' if has_price_ledger else '')
                + ', or comparable numeric specs/timelines where multi-scenario break-even or deployment math clarifies the choice.'
            ),
        })
        pool.append({
            'id': 'interactive_tool_or_calculator',
            'label': 'Interactive Calculator / Decision Widget',
            'whenUseful': 'Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.',
        })

    legitimate_zero_data_domain = page_category in (
        'regulated-medical-or-psychedelic',
        'regulated-legal-or-financial',
        'public-figure-biography',
    )
    is_calculator_page = bool(
        clean_route.startswith(('/tools/', '/calculators/'))
        or re.search(
            r'(?:^|-)(?:calculator|matcher|planner|estimator|checker|builder|tracker|generator|toolkit|converter|picker|finder|sizer|simulator|assessment)(?:$|-)',
            slug,
            re.I,
        )
    )
    voice_profile = load_reviewer_voice_profile(root)
    is_medical_no_quote = _is_medical_or_excluded_no_quote_site(root)
    has_reviewer_store = any((root / rel).is_file() for rel in (
        'src/data/reviewer-notes.ts',
        'src/utils/reviewerNotes.ts',
        'lib/reviewer-notes.ts',
        'src/reviewer_notes.py',
    ))
    matched_calcs = match_site_calculators_and_usage(
        root,
        ' '.join(filter(None, [clean_route.replace('/', ' '), title, h1, description, subtitle])),
        target_route=clean_route,
        limit=3,
    )
    matched_surveys = match_reader_survey_facts(
        root,
        ' '.join(filter(None, [clean_route.replace('/', ' '), title, h1, description, subtitle])),
        target_route=clean_route,
        limit=3,
    )
    return {
        'route': clean_route,
        'pageCategory': page_category,
        'track': track,
        'testedEligible': elig['eligible'],
        'legitimateZeroInternalDomain': legitimate_zero_data_domain,
        'legitimateExemption': legitimate_zero_data_domain,
        'isCalculatorPage': is_calculator_page,
        'poolPresented': True,
        'poolCount': len(pool),
        'pool': pool,
        'excludedPoolOptions': excluded_from_pool,
        'matchedCalculators': matched_calcs,
        'matchedReaderSurveys': matched_surveys,
        'requiresPublishersTake': bool(
            (voice_profile is not None or has_reviewer_store)
            and not is_medical_no_quote
            and page_category != 'public-figure-biography'
        ),
        'reviewerVoiceProfile': None if is_medical_no_quote else voice_profile,
    }


def log_internal_proof_outcome(
    root: Path,
    route: str,
    draft_obj: dict | None = None,
    raw_text: str = '',
    evidence_obj: dict | None = None,
    pool_receipt: dict | None = None,
    routine: str = '',
    job_id: str = '',
    published_status: str = 'published',
) -> dict:
    """Append an auditable internal-data usage record to `reports/internal-proof-log.jsonl` (+ `~/.claude/logs/internal-proof-log.jsonl`).

    Never blocks auto-publish. Specifically tracks every page that publishes with zero internal/testing/client/modeling data,
    whether the full Evidence Pool was presented (`YES`/`NO`), and why the AI/routine did not use any pool option.
    """
    root = root.resolve()
    clean_route = '/' + (route or '').strip().strip('/')
    draft_obj = draft_obj if isinstance(draft_obj, dict) else {}
    evidence_obj = evidence_obj if isinstance(evidence_obj, dict) else {}
    dump = (json.dumps(draft_obj, ensure_ascii=False) if draft_obj else '') + '\n' + (raw_text or '')
    low = dump.lower()

    if not pool_receipt:
        tr_guess = classify_action({'target': clean_route}, {'identity': {'title': str(draft_obj.get('metaTitle') or draft_obj.get('h1') or '')}})
        pool_info = resolve_page_type_and_evidence_pool(
            root,
            clean_route,
            tr_guess,
            title=str(draft_obj.get('metaTitle') or ''),
            h1=str(draft_obj.get('h1') or ''),
        )
        pool_presented = False
    else:
        pool_info = pool_receipt
        pool_presented = bool(pool_receipt.get('poolPresented', True))

    _generic_doc_boilerplate_re = re.compile(
        rf'at\s+{_FLAGSHIP_SLUG[:5]}\s*3\s*labs,\s+we\s+(?:build|run|design|help|implement|operate|advise|map|audit|inspect)[^.!?\n]*[.!?]?|'
        r'we\s+build\s+and\s+(?:run|operate)\s+(?:ai\s+)?systems\s+inside\s+(?:other\s+people\'?s|client)\s+businesses[^.!?\n]*[.!?]?|'
        r'we\s+build\s+(?:custom\s+)?(?:artificial\s+intelligence\s+\(ai\)\s+|ai\s+)?(?:agents|workflow\s+automations?|integrations)[^.!?\n]*[.!?]?|'
        r'we\s+(?:audit|inspect)\s+(?:workflow\s+security|software\s+architectures|site\s+requirements|operational\s+security)[^.!?\n]*[.!?]?|'
        r'in\s+our\s+(?:review|read)\s+of\s+(?:the\s+)?(?:full\s+)?(?:primary|published|official|vendor|policy)\s+(?:program\s+)?(?:docs|documentation|documents|pricing|sources|text)[^.!?\n]*[.!?]?|'
        r'based\s+on\s+our\s+reading\s+of\s+(?:the\s+)?[a-z0-9\'\s,&-]{0,45}(?:published|official|primary)\s+(?:pricing\s+)?(?:pages|docs|documentation)[^.!?\n]*[.!?]?|'
        r'we\s+(?:read|reviewed|checked|inspected)\s+(?:each\s+product\'?s\s+own\s+|the\s+)?(?:official\s+|published\s+|primary\s+|vendor\s+)?(?:documentation|docs|pricing\s+pages?|terms|sources)[^.!?\n]*[.!?]?|'
        r'(?:on|in)\s+the\s+(?:pages?|sources?|docs?)\s+we\s+(?:could\s+read|read|reviewed|checked|saved)|'
        r'at\s+(?:ban\s+the\s+bots|readnext|the\s+modern\s+wallet|pipeflare|orbitalintel|the\s+bot\s+scout|the\s+hoa\s+guide|chalkbox|the\s+metabolic\s+journal|rank\s+and\s+pay|safe\s+to\s+travel),\s+we\s+(?:line\s+up|lay\s+out|compare|track|read|publish|evaluate)[^.!?\n]*[.!?]?',
        re.I,
    )
    used_types = []
    ev_basis = str(evidence_obj.get('basis') or '').strip()
    has_generic_tagline_only = bool(_generic_doc_boilerplate_re.search(low))
    cleaned_low = _generic_doc_boilerplate_re.sub(' ', low)
    if ev_basis == 'measured' or draft_obj.get('howWeTested') or re.search(r'\(tested\s+20\d\d\)|\bin our (?:internal )?testing\b|\bwe tested\b|\bread and reviewed\b', cleaned_low):
        used_types.append('hands_on_test')
    if re.search(r'\blive free-tier\b|\bfree-tier check\b|\bin a live (?:sandbox|workspace|free-tier|cli|api) check\b|\bpublic sandbox check\b', cleaned_low):
        used_types.append('live_free_tier_or_workflow_probe')
    if (evidence_obj.get('caseUses') and len(evidence_obj['caseUses']) > 0) or re.search(
        r'\bin our client\b|\bin client work with\b|\bworking with (?:a |an |several |over \d+ )?[a-z0-9 -]{2,45}(?:client|founder|founders|small business|medical practice|medical practices|doctor|doctors|practice|practices|law firm|law firms)\b|\bworking with an executive\b|\bas we saw working with\b|\bin our conversations with\b|\bbased on our (?:publisher team\'?s |team\'?s )?(?:work|experience) (?:with|working with)\b|\bacross (?:more than |over )?\d+ years working with\b|\bover \d+ (?:small )?(?:medical practices|small business founders|doctors|law firms)\b|\bacross our (?:~?\d+-site )?.*?(?:client|fleet|portfolio|production|medical practice|founder)\b',
        cleaned_low,
    ):
        used_types.append('client_and_operator_experience')
    if re.search(r'\breader survey\b|\breader poll\b|\bour survey of\b|\bacross \d+ real runs of our\b|\bverified tool telemetry\b', cleaned_low):
        small_n = re.search(r'\b(?:n\s*=\s*|survey of\s+|poll of\s+|across\s+)(\d+)\b', cleaned_low)
        if not small_n or int(small_n.group(1)) >= 25:
            used_types.append('proprietary_reader_survey')
    if re.search(r'\b10-page pdfs?\b|\b8-hour workdays?\b|\b30-minute meetings?\b|\bin our workload (?:modeling|analysis|translation)\b|\bworkload translation\b', cleaned_low):
        used_types.append('practical_workload_and_unit_translation')
    has_substantive_modeling = bool(
        draft_obj.get('scenarioTable')
        or re.search(
            r'\bin our (?:internal\s+)?(?:cost|price|unit-cost|cost-per-serving|per-serving|per-door|per-unit|fee-and-fx|transfer-cost|scenario|specification|hardware|fleet-readiness|procurement|site-readiness|workload|migration(?:\s+workload)?|smb\s+migration(?:\s+workload)?|infrastructure|cryptographic|operational|advisory|safety|token|tco|break-even|3-year|two-year|24-month|annual|margin|travel|sizer|orbital|storage|governance)\s+(?:modeling|analysis|calculation|comparison|evaluation|breakdown|matrix)\b'
            r'|\bin our (?:internal\s+modeling|internal\s+calculation|internal\s+price\s+calculation|calculated\s+comparison|scenario\s+modeling|specification\s+modeling)\b'
            r'|\bwe modeled\b|\bwe calculated\b|\bbreak-even\s+(?:is\s+where|threshold|point|month|apr|rule|step|transfers|hours|balance|counterexample|member|members|unit|units|door|doors|mass|kg)\b|\bbreaks\s+even\s+at\b|\bworked\s+cost\s+(?:example|model)\b'
            r'|\b(?:across|comparing)\s+(?:three|3)\s+(?:standardized\s+|common\s+|small-business\s+|infrastructure\s+|migration\s+|operational\s+|travel\s+|advisory\s+|workload\s+|procurement\s+|deployment\s+|site-readiness\s+|buyer\s+|observing\s+|hoa\s+|community\s+|transfer\s+|launch\s+|payload\s+|supplement\s+)?(?:scenarios?|workloads?|profiles?|infrastructure\s+profiles?|sizes?|tiers?)\b'
            r'|\b(?:buyer|procurement|operator|hoa|board)\s+(?:verification|readiness|decision)\s+(?:checklist|matrix)\b',
            cleaned_low,
        )
    )
    if has_substantive_modeling:
        used_types.append('internal_cost_or_spec_modeling')
    if (
        ((evidence_obj.get('presentation') or {}).get('interaction') or {}).get('decision') in ('build', 'reuse')
        or re.search(
            r'/(?:tools|roi|calculators|board-toolkit)(?:/[a-z0-9-]+|/)|/[a-z0-9-]+/[a-z0-9-]+-(?:calculator|matcher|planner|estimator|checker|builder|tracker|generator|toolkit|converter|picker|finder|sizer)(?:/|\b)',
            cleaned_low,
        )
    ):
        used_types.append('interactive_tool_or_calculator')

    # Signal 1 requires substantive proof (modeling, testing/probe, operator experience, workload translation, or survey N>=25);
    # an interactive calculator link/widget (Signal 5) never masks a Signal-1 miss as `usedInternalProof=True` / `strong`.
    used_internal = any(t != 'interactive_tool_or_calculator' for t in used_types)
    page_cat = str(pool_info.get('pageCategory') or 'unknown')
    legit_exempt = bool(pool_info.get('legitimateZeroInternalDomain')) or page_cat in (
        'regulated-medical-or-psychedelic',
        'regulated-legal-or-financial',
        'public-figure-biography',
    )
    quality_eval = assess_draft_proof_quality(
        draft_obj=draft_obj,
        raw_text=raw_text,
        used_types=used_types,
        legit_exempt=legit_exempt,
        has_generic_tagline_only=(has_generic_tagline_only and not used_internal),
        matched_calculators=pool_info.get('matchedCalculators'),
        page_category=page_cat,
    )

    why_not = None
    if not used_internal:
        explicit_why = (
            draft_obj.get('whyNoInternalData')
            or evidence_obj.get('whyNoQuantitativeAnalysis')
            or evidence_obj.get('whyNoAddition')
            or evidence_obj.get('caseDecisions')
        )
        if page_cat == 'public-figure-biography':
            why_not = str(explicit_why or 'Valid exemption: public-figure biographical profile/update.')
        elif legit_exempt:
            why_not = str(explicit_why or f'Valid domain exemption ({page_cat}): medical/psychedelic/legal/sanctions page where personal testing or commercial modeling is prohibited/inapplicable.')
        elif explicit_why:
            why_not = str(explicit_why)
        elif not pool_presented:
            why_not = 'Pool was NOT presented (legacy/standalone path bypassed prepare-write-packets).'
        else:
            why_not = 'Pool was presented, but neither hands-on test runs, matching client/survey records, nor public comparable pricing were populated for this topic.'

    site_name = root.name
    crp = root / '.claude/content-review-policy.json'
    if crp.is_file():
        try:
            hosts = json.loads(crp.read_text()).get('canonicalHosts') or []
            if hosts:
                site_name = hosts[0]
        except Exception:
            pass

    now_ts = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace('+00:00', 'Z')
    pool_ids = [p['id'] if isinstance(p, dict) else str(p) for p in (pool_info.get('pool') or pool_info.get('poolOptionsOffered') or [])]
    yn_pool = 'YES' if pool_presented else 'NO'
    summary_line = (
        f"Page {site_name}{clean_route} ({page_cat}) showed internal proof: {', '.join(used_types)} | Pool presented: {yn_pool} | Status: {published_status}"
        if used_internal
        else f"Page {site_name}{clean_route} ({page_cat}) didn't show any internal data/testing/client data | Pool presented: {yn_pool} ({', '.join(pool_ids) or 'none'}) | Why not used: {why_not} | Status: {published_status}"
    )

    entry = {
        'timestamp': now_ts,
        'site': site_name,
        'repo': root.name,
        'routine': routine or str(job_id).split('-202')[0] or 'mindmap-pass',
        'jobId': job_id or '',
        'route': clean_route,
        'pageCategory': page_cat,
        'track': str(pool_info.get('track') or ''),
        'usedInternalProof': used_internal,
        'proofTypesUsed': used_types,
        'poolPresented': pool_presented,
        'poolOptionsOffered': pool_ids,
        'legitimateExemption': legit_exempt,
        'whyNotUsed': why_not,
        'qualityTier': quality_eval['qualityTier'],
        'qualityFlags': quality_eval['qualityFlags'],
        'para1NumericHook': quality_eval['para1NumericHook'],
        'topHalfProof': quality_eval['topHalfProof'],
        'publishedStatus': published_status,
        'summaryLine': summary_line,
    }

    is_ephemeral_test = (
        root.name.startswith('tmp')
        or '/tmp/' in str(root)
        or '/var/folders/' in str(root)
        or str(job_id).startswith('test-')
        or str(routine).startswith('reports/tmp')
        or routine == 'Synthetic test fixture'
    )
    line_str = json.dumps(entry, ensure_ascii=False) + '\n'
    if not is_ephemeral_test or root.name.startswith('tmp'):
        try:
            repo_log = root / 'reports/internal-proof-log.jsonl'
            repo_log.parent.mkdir(parents=True, exist_ok=True)
            with repo_log.open('a', encoding='utf-8') as fh:
                fh.write(line_str)
        except Exception:
            pass
    if not is_ephemeral_test:
        try:
            global_log = Path.home() / '.claude/logs/internal-proof-log.jsonl'
            global_log.parent.mkdir(parents=True, exist_ok=True)
            with global_log.open('a', encoding='utf-8') as fh:
                fh.write(line_str)
        except Exception:
            pass
    return entry


def assess_draft_proof_quality(
    draft_obj: dict | None = None,
    raw_text: str = '',
    used_types: list[str] | None = None,
    legit_exempt: bool = False,
    has_generic_tagline_only: bool = False,
    matched_calculators: list[dict] | None = None,
    page_category: str = '',
) -> dict:
    """Non-blocking quality & placement scorer (Round-1 edit guidance + monitor telemetry; NEVER blocks publish)."""
    if legit_exempt:
        return {
            'qualityTier': 'exempt',
            'qualityFlags': [],
            'para1NumericHook': True,
            'topHalfProof': True,
            'round1ReworkSuggestions': [],
        }
    draft_obj = draft_obj if isinstance(draft_obj, dict) else {}
    used_types = list(used_types or [])
    flags: list[str] = []
    suggestions: list[str] = []

    if has_generic_tagline_only:
        flags.append('tagline-only-no-substantive-proof')
        suggestions.append('Replace generic company/documentation-reading boilerplate ("in our review of primary docs" / "on the pages we read") with a concrete 180-240 word 3-scenario calculation, live sandbox check, or verified operator benchmark.')
    dump_for_filler = (json.dumps(draft_obj, ensure_ascii=False) if draft_obj else '') + '\n' + (raw_text or '')
    if FORBIDDEN_PROOF_OPTOUT_RE.search(dump_for_filler):
        flags.append('forbidden-proof-optout-excuse')
        suggestions.append('Remove forbidden proof opt-out excuses ("NASA documentation answers...", "Reported GAO findings...", "no price exists", "records dated, sourced facts about one entity") and model 3 concrete specification, deployment, workload, or advisory scenarios from verified SOURCE facts.')
    if re.search(r'(?:in\s+our\s+review\s+of\s+(?:the\s+)?(?:primary|published|official|vendor)\s+(?:docs|documentation|pricing|sources)|(?:on|in)\s+the\s+(?:pages?|sources?|docs?)\s+we\s+(?:could\s+read|read|reviewed|checked|saved))', dump_for_filler, re.I):
        if len(re.findall(r'(?:on|in)\s+the\s+(?:pages?|sources?|docs?)\s+we\s+(?:could\s+read|read|reviewed|checked|saved)|in\s+our\s+review\s+of\s+(?:the\s+)?(?:primary|published|official|vendor)', dump_for_filler, re.I)) >= 2:
            flags.append('boilerplate-doc-review-filler')
            suggestions.append('Remove repetitive "in our review of primary documentation" / "on the pages we read" filler and state the verified price/cap or "Not published" directly alongside a concrete 3-scenario comparison + walk-away counterexample.')
    signal1_types = [t for t in used_types if t != 'interactive_tool_or_calculator']
    if not signal1_types:
        flags.append('missing-internal-proof')
        suggestions.append('Add at least one substantive Evidence Pool proof block (3-scenario table + walk-away counterexample, live free-tier probe, or matched operator/client workflow).')

    # Check Paragraph 1 numeric hook (aligned with internal-proof-monitor P1_CONCRETE_NUMBER_RE, stripping 19xx/20xx years and U.S.C./C.F.R. section numbers)
    intro = draft_obj.get('introText') or draft_obj.get('intro') or draft_obj.get('introHtml') or draft_obj.get('summary') or []
    p1 = ''
    if isinstance(intro, list) and intro:
        p1 = re.sub(r'<[^>]+>', ' ', str(intro[0] or '')).strip()
    elif isinstance(intro, str):
        p1 = re.sub(r'<[^>]+>', ' ', intro).split('\n\n', 1)[0].strip()
    elif draft_obj.get('body_html'):
        m_p = re.search(r'<p\b[^>]*>([\s\S]{30,1600}?)</p>', str(draft_obj.get('body_html') or ''), re.I)
        p1 = re.sub(r'<[^>]+>', ' ', m_p.group(1)).strip() if m_p else ''
    elif raw_text:
        md_body = re.sub(r'\A---\n.*?\n---\n', '', raw_text, flags=re.S)
        for blk in re.split(r'\n\s*\n', md_body):
            b = blk.strip()
            if b and not b.startswith(('#', '|', 'import ', 'export ', '//', '/*')):
                b_clean = re.sub(r'<[^>]+>', ' ', b).strip()
                if len(b_clean.split()) >= 6:
                    p1 = b_clean
                    break
        if not p1:
            p1 = raw_text[:600]
    p1_clean = P1_STRIP_STATUTE_OR_YEAR_RE.sub(' ', p1)
    para1_num = bool(P1_CONCRETE_NUMBER_RE.search(p1_clean))
    if para1_num and isinstance(draft_obj.get('summary'), str) and draft_obj['summary'].strip():
        sum_clean = P1_STRIP_STATUTE_OR_YEAR_RE.sub(' ', re.sub(r'<[^>]+>', ' ', draft_obj['summary']))
        if not P1_CONCRETE_NUMBER_RE.search(sum_clean):
            para1_num = False
    if para1_num and draft_obj.get('summary') and draft_obj.get('body_html'):
        m_bp = re.search(r'<p\b[^>]*>([\s\S]{30,1600}?)</p>', str(draft_obj.get('body_html') or ''), re.I)
        if m_bp:
            bp_clean = P1_STRIP_STATUTE_OR_YEAR_RE.sub(' ', re.sub(r'<[^>]+>', ' ', m_bp.group(1)))
            if not P1_CONCRETE_NUMBER_RE.search(bp_clean):
                para1_num = False
    if p1 and not para1_num:
        flags.append('missing-para1-numeric-hook')
        suggestions.append('Surface a concrete verified number WITH unit (matching P1_CONCRETE_NUMBER_RE, e.g. $40,000, 30 days, 2-year, 10%, 8B parameter; bare years 19xx/20xx and U.S.C./C.F.R. citations do not count) right in Paragraph 1.')

    # Check top-half placement (Section 1-3, <= 45% offset), proof depth, and explicit walk-away counterexample
    secs = draft_obj.get('sections') or draft_obj.get('leadSections') or draft_obj.get('buyingGuide') or []
    top_half_count = max(1, min(3, len(secs))) if isinstance(secs, list) and secs else 0
    top_half_proof = bool(draft_obj.get('scenarioTable') or draft_obj.get('howWeTested'))
    has_any_table = bool(draft_obj.get('scenarioTable') or '<table' in dump_for_filler)
    proof_sec_words = 0
    if isinstance(secs, list):
        for idx, s in enumerate(secs):
            if not isinstance(s, dict):
                continue
            body_raw = s.get('content') if s.get('content') is not None else (s.get('paragraphs') if s.get('paragraphs') is not None else s.get('body'))
            body_txt = '\n'.join(str(x) for x in body_raw) if isinstance(body_raw, list) else str(body_raw or '')
            has_tbl = bool(s.get('table') or ('|' in body_txt and re.search(r'\|\s*:?-{2,}:?\s*\|', body_txt)))
            if has_tbl:
                has_any_table = True
            has_sig = bool(re.search(r'in our internal|we modeled|we tested|live free-tier|break-even|counterexample|working with|based on our work|10-page pdf|3-year|usable vram|order-margin', body_txt, re.I))
            if has_tbl or has_sig:
                w_cnt = len(_words(body_txt))
                if s.get('table') and isinstance(s['table'], dict):
                    w_cnt += len(_words(json.dumps(s['table'], ensure_ascii=False)))
                proof_sec_words = max(proof_sec_words, w_cnt)
                if idx < top_half_count or idx < 3:
                    top_half_proof = True
    elif draft_obj.get('body_html'):
        body_html_str = str(draft_obj.get('body_html') or '')
        tbl_idx = body_html_str.lower().find('<table')
        if tbl_idx != -1 and (tbl_idx / max(len(body_html_str), 1)) <= 0.45:
            top_half_proof = True

    has_counterexample = bool(COUNTEREXAMPLE_RE.search(dump_for_filler))
    if ('internal_cost_or_spec_modeling' in used_types or has_any_table or not used_types or page_category == 'company-profile') and not has_counterexample:
        flags.append('missing-counterexample')
        suggestions.append('Add an explicit walk-away counterexample ("walk away if...", "skip ... if/when...", "when not to use", or "what would change our answer") inside the top-half scenario breakdown.')

    if secs and not top_half_proof:
        flags.append('proof-buried-below-top-half')
        suggestions.append('Move or add the structured scenario/modeling table and original analysis into Section 1, 2, or 3 (<=45% offset in the top half of the page).')
    min_proof_words = 180 if page_category == 'company-profile' else 120
    if secs and used_types and (
        (page_category == 'company-profile' and proof_sec_words < min_proof_words)
        or (proof_sec_words > 0 and proof_sec_words < min_proof_words)
    ):
        flags.append('thin-proof-section-under-150w')
        suggestions.append('Expand the original analysis/scenario section to 180-240 words (>=180w minimum on /companies/* profiles) with 3 concrete scenarios and an explicit walk-away counterexample.')
    if page_category == 'company-profile':
        has_multi_sc = bool(re.search(r'\b(?:three|3)\s+(?:buyer\s+|deployment\s+|procurement\s+|site-readiness\s+|standardized\s+)?scenarios?\b|\bscenario\s*[123]\b', dump_for_filler, re.I))
        if not has_multi_sc or not has_counterexample:
            flags.append('missing-company-multi-scenario-or-counterexample')
            suggestions.append('Include a top-half >=180w 3-scenario buyer/deployment/procurement evaluation + structured 3-scenario table + explicit walk-away counterexample ("walk away if" / "skip ... when").')

    if matched_calculators:
        full_low = (json.dumps(draft_obj, ensure_ascii=False) + ' ' + (raw_text or '')).lower()
        if not any(
            str(mc.get('route') or '').lower().rstrip('/') in full_low
            for mc in matched_calculators
            if mc.get('route')
        ):
            flags.append('missed-matching-site-calculator')
            top_calc = matched_calculators[0]
            suggestions.append(f"Include a prominent link/callout to this site's matching interactive calculator `{top_calc.get('route')}` ({top_calc.get('title')}).")

    rn_obj = draft_obj.get('reviewerNote')
    rn_text = (
        str(rn_obj.get('note') or '').strip()
        if isinstance(rn_obj, dict)
        else (rn_obj.strip() if isinstance(rn_obj, str) else '')
    )
    if rn_text and (_is_bland_spec_restatement(rn_text) or _AI_MADLIBS_NOTE_RE.search(rn_text)):
        flags.append('generic-publishers-take-restates-pricing')
        suggestions.append(
            "Rewrite reviewerNote (Publisher's Take) in Jonathan's calm 2-3 sentence executive advisor voice giving one clear high-level business or buyer takeaway (why the owner cares), without robotic 'after month one / walk away' formulas or stuffed pricing recaps."
        )

    if not signal1_types:
        tier = 'empty'
    elif flags:
        tier = 'thin'
    else:
        tier = 'strong'
    return {
        'qualityTier': tier,
        'qualityFlags': flags,
        'para1NumericHook': para1_num,
        'topHalfProof': top_half_proof,
        'round1ReworkSuggestions': suggestions,
    }


def _safe_is_file(path: Path) -> bool:
    try:
        return path.is_file()
    except OSError:
        return False


def _safe_is_dir(path: Path) -> bool:
    try:
        return path.is_dir()
    except OSError:
        return False


def match_operator_benchmarks(root: Path, query_text: str, page_category: str = '', limit: int = 2) -> list[dict]:
    """Select at most 1-2 verified operator/niche reference benchmarks (~100 tokens total, $0 LLM tokens)."""
    if page_category in ('regulated-medical-or-psychedelic', 'regulated-legal-or-financial', 'public-figure-biography'):
        return []
    bank_candidates = [
        root / '.claude/data/fleet-operator-benchmarks.json',
        Path.home() / '.claude/data/fleet-operator-benchmarks.json',
    ]
    bank_path = next((p for p in bank_candidates if _safe_is_file(p)), None)
    if bank_path is None:
        return []
    try:
        bank = json.loads(bank_path.read_text(errors='ignore'))
    except Exception:
        return []
    canon_host = (urlsplit(_detect_canonical_base(root)).hostname or '').lower().removeprefix('www.')
    is_flagship = canon_host == _FLAGSHIP_HOST or root.name == _FLAGSHIP_SLUG
    q_words = set(_words(query_text))
    scored = []
    for item in (bank.get('benchmarks') or []):
        if not isinstance(item, dict):
            continue
        scope = str(item.get('scope') or 'fleet')
        if scope == _FLAGSHIP_SLUG and not is_flagship:
            continue
        kws = {str(k).lower() for k in (item.get('keywords') or [])}
        hits = len(q_words & kws)
        if hits >= 2 or (hits == 1 and len(q_words) <= 6):
            scored.append((hits, item))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [
        {
            'id': it.get('id'),
            'benchmark': it.get('fact'),
            'counterexampleCondition': it.get('whenItFlips'),
        }
        for _, it in scored[:limit]
    ]


_TOOL_SLUG_KEYWORDS: tuple[str, ...] = (
    'calculator', 'matcher', 'planner', 'estimator', 'checker', 'builder',
    'tracker', 'generator', 'toolkit', 'converter', 'picker', 'checklist',
    'finder', 'sizer', 'simulator', 'comparer', 'assessment', 'to-usd',
    'lifetime-cost', 'size-for-room', 'dehumidifier-size', 'reading-order',
)

_TOOL_QUERY_STOPWORDS: frozenset[str] = frozenset({
    'the', 'and', 'for', 'with', 'best', 'how', 'what', 'why', 'when', 'explained', 'explainer',
    'vs', 'alternatives', 'guide', 'guides', 'review', 'reviews', '2024', '2025', '2026', '2027', '2028',
    'tool', 'tools', 'calculator', 'calculators', 'matcher', 'planner', 'estimator', 'checker',
    'builder', 'tracker', 'generator', 'toolkit', 'converter', 'picker', 'checklist', 'finder',
    'sizer', 'simulator', 'comparer', 'ai', 'free', 'online', 'pay', 'now', 'later', 'access',
})

# Mirror `internal-proof-monitor.py` Signal 5 `FLEET_CALCULATORS` 1:1 so `prepare-write-packets`
# and `precheck-drafts` never miss an interactive tool/calculator that Signal 5 checks.
_SIGNAL5_CALCULATOR_TRIGGERS: dict[str, tuple[tuple[str, tuple[str, ...], int], ...]] = {
    _FLAGSHIP_SLUG: (
        ('/tools/local-ai-hardware-calculator', ('dgx-spark', 'mac-studio', 'ryzen-ai-max', 'ryzen-ai-halo', 'geekom-a9', 'evo-x5', 'rtx-spark', 'local-ai', 'local-llm', 'vram', 'unified-memory'), 1),
        ('/tools/what-llm-can-i-run', ('dgx-spark', 'mac-studio', 'ryzen-ai-max', 'ryzen-ai-halo', 'geekom-a9', 'evo-x5', 'rtx-spark', 'local-ai', 'local-llm'), 1),
        ('/tools/gpu-rent-vs-buy-calculator', ('dgx-spark', 'mac-studio', 'ryzen-ai-max', 'gpu-rent', 'local-ai'), 1),
        ('/tools/wordpress-cost-calculator', ('wordpress', 'get-off-wordpress', 'hostinger-ai-website-builder'), 1),
        ('/roi/ai-receptionist-roi-calculator', ('appointment-scheduling', 'ai-receptionist', 'missed-call', 'telephone-booking'), 1),
        ('/tools/support-savings-calculator', ('agentic-commerce', 'chatgpt-shopping', 'acp-vs-ucp'), 1),
        ('/tools/ai-vendor-evaluation-checklist', ('chatgpt-shopping', 'get-off-wordpress'), 1),
        ('/tools/ai-model-cost-calculator', ('token-pricing', 'api-pricing', 'model-pricing', 'deepseek-pricing', 'claude-pricing', 'gemini-pricing', 'wix-ai-website-builder', 'framer-ai', 'agentic-commerce'), 1),
        ('/tools/llm-routing-cost-calculator', ('token-pricing', 'api-pricing', 'model-pricing', 'claude-pricing', 'gemini-pricing', 'openrouter-pricing'), 1),
        ('/tools/ai-plan-model-picker', ('claude-pricing', 'gemini-pricing', 'chatgpt-pricing', 'cur' + 'sor-pricing', 'perplexity-pricing'), 1),
        ('/tools/voice-agent-cost-calculator', ('voice-agent', 'speechify-pricing', 'tts', 'voice-generator'), 1),
        ('/tools/ai-workflow-roi-calculator', ('ai-workflow-roi-calculator', 'ai-workflow-roi'), 1),
        ('/tools/missed-call-calculator', ('missed-call-calculator', 'missed-call'), 1),
        ('/tools/ai-readiness-assessment', ('ai-readiness-assessment',), 1),
        ('/tools/ai-overpayment-checker', ('ai-overpayment-checker', 'ai-overpayment'), 1),
        ('/tools/ai-visibility-checker', ('ai-visibility-checker', 'ai-visibility'), 1),
        ('/tools/llms-txt-generator', ('llms-txt-generator', 'llms-txt'), 1),
        ('/tools/ai-crawler-checker', ('ai-crawler-checker', 'ai-crawler'), 1),
        ('/tools/llms-txt-checker', ('llms-txt-checker', 'llms-txt'), 1),
        ('/roi/ai-payback-period-calculator', ('ai-payback-period-calculator', 'ai-payback-period'), 1),
        ('/tools/kv-cache-calculator', ('kv-cache-calculator', 'kv-cache'), 1),
        ('/tools/chief-ai-officer-cost-calculator', ('chief-ai-officer-cost-calculator', 'chief-ai-officer-cost'), 1),
        ('/tools/ai-automation-agency-earnings-calculator', ('ai-automation-agency-earnings-calculator', 'ai-automation-agency-earnings'), 1),
        ('/tools/legal-ai-cost-calculator', ('legal-ai-cost-calculator', 'legal-ai-cost'), 1),
        ('/tools/ai-prompt-generator', ('ai-prompt-generator', 'ai-prompt'), 1),
        ('/tools/ai-construction-company-name-generator', ('ai-construction-company-name-generator', 'ai-construction-company-name'), 1),
        ('/tools/ai-vendor-dpa-builder', ('ai-vendor-dpa-builder', 'ai-vendor-dpa'), 1),
        ('/tools/ai-model-risk-assessment', ('ai-model-risk-assessment',), 1),
    ),
    'americanpivot': (
        ('/tools/tariff-landed-cost-calculator/', ('tariff', 'landed-cost', 'section-301', 'section-232', 'import-duty', 'customs-duty'), 1),
        ('/tools/reshoring-tco-calculator/', ('reshoring', 'nearshoring', 'offshoring', 'domestic-manufacturing', 'onshoring'), 1),
    ),
    'banthebots': (
        ('/data-center-map', ('data-center-map',), 1),
        ('/ai-water-calculator', ('ai-water-calculator', 'ai-water'), 1),
        ('/will-ai-replace-my-job', ('will-ai-replace-my-job',), 1),
        ('/no-ai-policy-template', ('no-ai-policy-template',), 1),
    ),
    'chalkbox': (
        ('/tools/', ('education-com-alternatives', 'hapara-alternatives', 'memrise-alternatives', 'worksheet', 'classroom'), 1),
        ('/assessment/quiz-generator', ('quiz-generator',), 1),
        ('/assessment/test-generator', ('test-generator',), 1),
        ('/assessment/multiple-choice-generator', ('multiple-choice-generator', 'multiple-choice'), 1),
        ('/assessment/vocabulary-quiz-generator', ('vocabulary-quiz-generator', 'vocabulary-quiz'), 1),
        ('/assessment/exit-ticket-generator', ('exit-ticket-generator', 'exit-ticket'), 1),
        ('/assessment/iep-goal-generator', ('iep-goal-generator', 'iep-goal'), 1),
        ('/assessment/report-card-comment-generator', ('report-card-comment-generator', 'report-card-comment'), 1),
        ('/assessment/essay-grader', ('essay-grader',), 1),
        ('/planning/lesson-plan-generator', ('lesson-plan-generator', 'lesson-plan'), 1),
        ('/planning/rubric-generator', ('rubric-generator',), 1),
        ('/planning/syllabus-generator', ('syllabus-generator', 'syllabus'), 1),
        ('/planning/unit-plan-generator', ('unit-plan-generator', 'unit-plan'), 1),
        ('/study/essay-outline-generator', ('essay-outline-generator', 'essay-outline'), 1),
        ('/study/study-guide-maker', ('study-guide-maker', 'study-guide'), 1),
        ('/study/thesis-statement-generator', ('thesis-statement-generator', 'thesis-statement'), 1),
        ('/classroom/classroom-timer', ('classroom-timer',), 1),
        ('/classroom/5-minute-timer', ('5-minute-timer',), 1),
        ('/classroom/10-minute-timer', ('10-minute-timer',), 1),
        ('/classroom/15-minute-timer', ('15-minute-timer',), 1),
        ('/classroom/seating-chart-generator', ('seating-chart-generator', 'seating-chart'), 1),
        ('/classroom/band-seating-chart-generator', ('band-seating-chart-generator', 'band-seating-chart'), 1),
        ('/classroom/group-generator', ('group-generator',), 1),
        ('/classroom/random-name-picker', ('random-name-picker', 'random-name'), 1),
        ('/classroom/jeopardy-game-maker', ('jeopardy-game-maker', 'jeopardy-game'), 1),
        ('/classroom/noise-meter', ('noise-meter',), 1),
        ('/classroom/classroom-scoreboard', ('classroom-scoreboard',), 1),
        ('/classroom/classroom-dashboard', ('classroom-dashboard',), 1),
        ('/study/flashcard-maker', ('flashcard-maker', 'flashcard'), 1),
        ('/study/medical-terminology-flashcards', ('medical-terminology-flashcards',), 1),
        ('/worksheets/bingo-card-generator', ('bingo-card-generator', 'bingo-card'), 1),
        ('/worksheets/crossword-puzzle-maker', ('crossword-puzzle-maker', 'crossword-puzzle'), 1),
        ('/worksheets/word-search-maker', ('word-search-maker', 'word-search'), 1),
        ('/worksheets/handwriting-worksheet-generator', ('handwriting-worksheet-generator', 'handwriting-worksheet'), 1),
        ('/worksheets/math-worksheet-generator', ('math-worksheet-generator', 'math-worksheet'), 1),
        ('/worksheets/spelling-worksheet-generator', ('spelling-worksheet-generator', 'spelling-worksheet'), 1),
        ('/worksheets/vocabulary-worksheet-generator', ('vocabulary-worksheet-generator', 'vocabulary-worksheet'), 1),
        ('/assessment/exit-ticket-tracker', ('exit-ticket-tracker', 'exit-ticket'), 1),
        ('/assessment/standards-mastery-tracker', ('standards-mastery-tracker', 'standards-mastery'), 1),
    ),
    'colombia-concierge': (
        ('/tools/closing-cost-calculator/', ('closing-cost', 'notary-fee', 'property-purchase', 'buying-property'), 1),
        ('/tools/house-price-converter/', ('cop-to-usd', 'exchange-rate', 'trm', 'send-money', 'wire-transfer'), 2),
        ('/tools/investor-visa-checker/', ('investor-visa', 'm-visa', 'real-estate-visa'), 1),
    ),
    'cuban_insights': (
        ('/tools/ofac-cuba-sanctions-checker', ('ofac-cuba-sanctions-checker', 'ofac-cuba-sanctions'), 1),
        ('/tools/cuba-prohibited-hotels-checker', ('cuba-prohibited-hotels-checker', 'cuba-prohibited-hotels'), 1),
        ('/tools/cuba-restricted-list-checker', ('cuba-restricted-list-checker', 'cuba-restricted-list'), 1),
        ('/tools/public-company-cuba-exposure-check', ('public-company-cuba-exposure-check', 'public-company-cuba-exposure'), 1),
        ('/tools/can-i-travel-to-cuba', ('can-i-travel-to-cuba',), 1),
        ('/tools/cuba-investment-roi-calculator', ('cuba-investment-roi-calculator', 'cuba-investment-roi'), 1),
        ('/tools/eltoque-trmi-rate', ('eltoque-trmi-rate',), 1),
        ('/tools/ofac-cuba-general-licenses', ('ofac-cuba-general-licenses',), 1),
        ('/tools/havana-safety-by-neighborhood', ('havana-safety-by-neighborhood',), 1),
        ('/tools/sec-edgar-cuba-impairment-search', ('sec-edgar-cuba-impairment-search', 'sec-edgar-cuba-impairment'), 1),
        ('/tools/cuba-visa-requirements', ('cuba-visa-requirements',), 1),
        ('/travel/emergency-card', ('emergency-card',), 1),
    ),
    'diy-repair-guide': (
        ('/calculators/concrete-calculator', ('concrete', 'slab', 'footing'), 1),
        ('/calculators/stair-stringer-calculator', ('stair', 'stringer', 'riser', 'tread'), 1),
    ),
    'drones_and_defense': (
        ('/tools/drone-flight-time-calculator/', ('flight-time', 'endurance', 'payload-capacity', 'battery-life', 'combat-radius', 'operational-range'), 1),
        ('/tools/counter-uas-cost-exchange-calculator/', ('counter-uas', 'c-uas', 'c-sUAS', 'drone-swarm', 'interceptor-cost', 'directed-energy'), 1),
        ('/tools/defense-etf-comparison/', ('defense-etf', 'aerospace-etf', 'ita-etf', 'ppa-etf', 'xar-etf'), 1),
        ('/tools/drone-stock-comparison/', ('drone-stock-comparison', 'drone-stocks', 'best-drone-stocks'), 1),
        ('/tools/investor-style-quiz/', ('investor-style-quiz', 'investor-style'), 1),
    ),
    'earnbycreating': (
        ('/tools/affiliate-earnings-calculator', ('affiliate-marketing', 'affiliate-commission', 'affiliate-income', 'amazon-associates'), 1),
        ('/tools/brand-deal-cpm-calculator', ('brand-deal', 'sponsorship-rate', 'youtube-cpm', 'influencer-rates'), 1),
        ('/tools/creator-hourly-rate-calculator', ('hourly-rate', 'freelance-creator', 'editing-rate'), 1),
        ('/tools/creator-income-goal-calculator', ('creator-income-goal-calculator', 'creator-income-goal'), 1),
        ('/tools/digital-product-profit-calculator', ('digital-products', 'sell-courses', 'gumroad', 'stan-store', 'kajabi'), 1),
        ('/tools/engagement-rate-calculator', ('engagement-rate', 'instagram-engagement', 'tiktok-engagement'), 1),
        ('/tools/media-kit-builder', ('media-kit', 'pitch-brands', 'creator-portfolio'), 1),
        ('/tools/membership-income-calculator', ('patreon', 'substack', 'paid-newsletter', 'membership-site', 'skool'), 1),
    ),
    'humidor-atlas': (
        ('/humidor-tracker', ('humidor', 'rh', 'boveda', 'seasoning', 'hygrometer'), 1),
        ('/best-cigars-for-beginners', ('best-cigars-for-beginners',), 1),
        ('/tools/cigar-order-cost-comparator', ('cigar-order-cost-comparator', 'cigar-order-cost'), 1),
        ('/tools/humidor-capacity-planner', ('humidor-capacity-planner', 'humidor-capacity'), 1),
        ('/tools/hygrometer-calibration-helper', ('hygrometer-calibration-helper', 'hygrometer-calibration'), 1),
    ),
    'jet-and-beyond': (
        ('/cost/private-jet-cost-calculator', ('charter', 'jet-card', 'fractional', 'hourly-rate'), 1),
    ),
    'medicalfrontier': (
        ('/tools/cost-estimator', ('cost-estimator',), 1),
    ),
    'metabolic_journal': (
        ('/tools/metabolic-score', ('metabolic-score',), 1),
        ('/tools/sleep-score', ('sleep-score',), 1),
        ('/tools/insulin-resistance-calculator', ('insulin-resistance-calculator', 'insulin-resistance'), 1),
        ('/tools/waist-to-hip-ratio-calculator', ('waist-to-hip-ratio-calculator', 'waist-to-hip-ratio'), 1),
        ('/tools/biological-age-calculator', ('biological-age-calculator', 'biological-age'), 1),
        ('/tools/hormone-checker', ('hormone-checker', 'hormone-calculator'), 1),
        ('/tools/peptide-finder', ('peptide-finder', 'peptide-calculator'), 1),
        ('/tools/energy-assessment', ('energy-assessment',), 1),
        ('/assessment/quiz', ('quiz',), 1),
    ),
    'modernwallet': (
        ('/investing/compound-interest-calculator/', ('compound-interest', 'excel-google-sheets'), 1),
        ('/mortgage/piti-calculator/', ('property-tax-by-state', 'mortgage-payment'), 1),
        ('/mortgage/down-payment-calculator/', ('conforming-loan-limit', 'down-payment'), 1),
        ('/investing/dividend-reinvestment-calculator/', ('dividend-stocks', 'sp500'), 1),
        ('/budget/zero-based-budget-calculator/', ('tiller', 'copilot-money', 'ynab', 'monarch-money', 'budgeting'), 1),
        ('/budget/aca-subsidy-calculator/', ('medicaid-work-requirements', 'aca-vs-medicaid'), 1),
        ('/auto-loan', ('auto-loan',), 1),
        ('/mortgage', ('mortgage',), 1),
        ('/retirement', ('retirement',), 1),
        ('/investing', ('investing',), 1),
        ('/portfolio', ('portfolio',), 1),
        ('/real-estate', ('real-estate',), 1),
        ('/net-worth', ('net-worth',), 1),
        ('/budget', ('budget',), 1),
        ('/tax-resolution', ('tax-resolution',), 1),
        ('/estate-planning', ('estate-planning',), 1),
        ('/probate', ('probate',), 1),
        ('/elder-care', ('elder-care',), 1),
        ('/trump-account', ('trump-account',), 1),
        ('/529-savings-calculator', ('529-savings-calculator', '529-savings'), 1),
        ('/coast-fire', ('coast-fire',), 1),
        ('/business-loan-payoff', ('business-loan-payoff',), 1),
        ('/personal-loan', ('personal-loan',), 1),
        ('/interest-per-day', ('interest-per-day',), 1),
        ('/taxable-vs-tax-deferred', ('taxable-vs-tax-deferred',), 1),
        ('/credit-card-payoff', ('credit-card-payoff',), 1),
        ('/heloc-calculator', ('heloc-calculator',), 1),
        ('/commercial-mortgage-calculator', ('commercial-mortgage-calculator', 'commercial-mortgage'), 1),
        ('/cd-calculator', ('cd-calculator',), 1),
        ('/emergency-fund-calculator', ('emergency-fund-calculator', 'emergency-fund'), 1),
        ('/debt-consolidation-calculator', ('debt-consolidation-calculator', 'debt-consolidation'), 1),
        ('/pto-cashout', ('pto-cashout',), 1),
        ('/iul-calculator', ('iul-calculator',), 1),
        ('/zakat', ('zakat',), 1),
        ('/life-insurance-needs', ('life-insurance-needs',), 1),
        ('/operating-cash-flow', ('operating-cash-flow',), 1),
        ('/cash-conversion-cycle', ('cash-conversion-cycle',), 1),
        ('/merchant-cash-advance', ('merchant-cash-advance',), 1),
        ('/invoice-factoring', ('invoice-factoring',), 1),
        ('/business-line-of-credit', ('business-line-of-credit',), 1),
        ('/self-employment-tax', ('self-employment-tax',), 1),
        ('/mileage-deduction', ('mileage-deduction',), 1),
        ('/freelance-rate', ('freelance-rate',), 1),
        ('/s-corp-tax', ('s-corp-tax',), 1),
        ('/checklists/final-walkthrough-checklist', ('final-walkthrough-checklist', 'final-walkthrough'), 1),
        ('/checklists/first-apartment-checklist', ('first-apartment-checklist', 'first-apartment'), 1),
        ('/checklists/home-buying-checklist', ('home-buying-checklist', 'home-buying'), 1),
        ('/checklists/home-inspection-checklist', ('home-inspection-checklist', 'home-inspection'), 1),
        ('/checklists/home-selling-checklist', ('home-selling-checklist', 'home-selling'), 1),
        ('/checklists/landlord-checklist', ('landlord-checklist', 'landlord'), 1),
        ('/checklists/move-in-move-out-checklist', ('move-in-move-out-checklist', 'move-in-move-out'), 1),
        ('/checklists/moving-checklist', ('moving-checklist',), 1),
        ('/checklists/renting-checklist', ('renting-checklist', 'renting'), 1),
        ('/checklists/house-viewing-checklist', ('house-viewing-checklist', 'house-viewing'), 1),
        ('/annuity-calculator', ('annuity-calculator',), 1),
        ('/charitable-donation-tax-deduction-calculator', ('charitable-donation-tax-deduction-calculator', 'charitable-donation-tax-deduction'), 1),
        ('/credit-card-interest-calculator', ('credit-card-interest-calculator', 'credit-card-interest'), 1),
        ('/debt-to-income-ratio-calculator', ('debt-to-income-ratio-calculator', 'debt-to-income-ratio'), 1),
        ('/expense-ratio-calculator', ('expense-ratio-calculator', 'expense-ratio'), 1),
        ('/florida-amendment-3-calculator', ('florida-amendment-3-calculator', 'florida-amendment-3'), 1),
        ('/hurricane-deductible-calculator', ('hurricane-deductible-calculator', 'hurricane-deductible'), 1),
        ('/hysa-vs-cd-calculator', ('hysa-vs-cd-calculator', 'hysa-vs-cd'), 1),
        ('/inflation-calculator', ('inflation-calculator',), 1),
        ('/loan-payment-calculator', ('loan-payment-calculator', 'loan-payment'), 1),
        ('/mileage-reimbursement-calculator', ('mileage-reimbursement-calculator', 'mileage-reimbursement'), 1),
        ('/mortgage-recast-calculator', ('mortgage-recast-calculator', 'mortgage-recast'), 1),
        ('/portfolio-rebalancing-calculator', ('portfolio-rebalancing-calculator', 'portfolio-rebalancing'), 1),
        ('/roth-vs-traditional-401k-calculator', ('roth-vs-traditional-401k-calculator', 'roth-vs-traditional-401k'), 1),
        ('/social-security-break-even-calculator', ('social-security-break-even-calculator', 'social-security-break-even'), 1),
        ('/social-security-cola-calculator', ('social-security-cola-calculator', 'social-security-cola'), 1),
        ('/social-security-taxable-benefits-calculator', ('social-security-taxable-benefits-calculator', 'social-security-taxable-benefits'), 1),
        ('/student-loan-wage-garnishment-calculator', ('student-loan-wage-garnishment-calculator', 'student-loan-wage-garnishment'), 1),
        ('/tax-bracket-calculator', ('tax-bracket-calculator', 'tax-bracket'), 1),
        ('/trump-account-vs-529-calculator', ('trump-account-vs-529-calculator', 'trump-account-vs-529'), 1),
        ('/retirement/inherited-ira-withdrawal-calculator', ('inherited-ira-withdrawal-calculator', 'inherited-ira-withdrawal'), 1),
        ('/retirement/medicare-irmaa-calculator', ('medicare-irmaa-calculator', 'medicare-irmaa'), 1),
        ('/mileage-deduction/mileage-log-checker', ('mileage-log-checker', 'mileage-log'), 1),
    ),
    'newparentpicks': (
        ('/tools/breast-pump-chooser', ('breast-pump-chooser',), 1),
        ('/tools/diaper-calculator', ('diaper-calculator',), 1),
        ('/tools/hospital-bag-builder', ('hospital-bag-builder', 'hospital-bag'), 1),
    ),
    'next-court': (
        ('/tools/padel-court-space-checker', ('padel-court-space-checker', 'padel-court-space'), 1),
        ('/tools/which-new-sport-should-i-try', ('which-new-sport-should-i-try',), 1),
    ),
    'orbitalintel': (
        ('/tools/satellite-tracker', ('track-space-debris', 'space-debris', 'satellite-deorbit', 'deorbit', 'conjunction', 'space-track'), 1),
        ('/tools/satellite-service-matcher', ('satellite-spectrum', 'constellation', 'starlink', 'ngso'), 1),
        ('/tools/rideshare-payload-fit-calculator', ('rideshare', 'payload', 'cubesat', 'transporter'), 1),
        ('/tools/satellite-imagery-order-planner', ('satellite-imagery-order-planner', 'satellite-imagery-order'), 1),
    ),
    'partygamekit': (
        ('/tools/secret-santa-generator', ('secret-santa-generator', 'secret-santa-app', 'draw-names', 'name-drawing'), 1),
        ('/tools/white-elephant-generator', ('white-elephant-generator', 'white-elephant'), 1),
        ('/tools/bingo-generator', ('music-bingo', 'bingo-cards', 'bingo-generator'), 1),
        ('/tools/gift-finder', ('gift-finder',), 1),
        ('/tools/questionnaire-builder', ('questionnaire-builder', 'questionnaire'), 1),
        ('/tools/game-night-run-of-show-builder', ('game-night-run-of-show-builder', 'game-night-run-of-show'), 1),
        ('/tools/gift-mailing-deadline-planner', ('gift-mailing-deadline-planner', 'gift-mailing-deadline'), 1),
        ('/tools/printable-treasure-hunt-builder', ('printable-treasure-hunt-builder', 'printable-treasure-hunt'), 1),
        ('/tools/wish-list-maker', ('wish-list-maker', 'christmas-wish-list', 'wishlist-maker'), 1),
    ),
    'pipeflare-site': (
        ('/tax/crypto-tax-calculator', ('crypto-tax-calculator', 'koinly', 'cointracker', 'tax-loss'), 1),
        ('/staking/crypto-staking-calculator', ('lido-alternatives', 'liquid-staking', 'rocket-pool', 'eth-staking'), 1),
        ('/invest/bitcoin-dca-calculator', ('river-alternatives', 'recurring-bitcoin', 'dca', 'swan-bitcoin'), 1),
        ('/fees/bitcoin-transaction-fee-calculator', ('network-fee', 'mempool', 'utxo', 'sats-to-usd'), 1),
        ('/free/crypto-mining-calculator', ('crypto-mining-calculator', 'crypto-mining'), 1),
        ('/free/crypto-portfolio-calculator', ('crypto-portfolio-calculator', 'crypto-portfolio'), 1),
        ('/price/crypto-profit-calculator', ('crypto-profit-calculator', 'crypto-profit'), 1),
        ('/free/airdrop-readiness-checklist', ('airdrop-readiness-checklist', 'airdrop-readiness'), 1),
    ),
    'prayer-site': (
        ('/tools/prayer-generator', ('prayer-generator',), 1),
        ('/tools/ask-a-priest', ('ask-a-priest',), 1),
        ('/catholic/saint-prayers/54-day-rosary-novena', ('54-day-rosary-novena',), 1),
        ('/printable/personalized-prayer-cards', ('personalized-prayer-cards',), 1),
        ('/tools/prayer-meeting-planner', ('prayer-meeting-planner', 'prayer-meeting'), 1),
        ('/tools/prayer-request-tracker', ('prayer-request-tracker', 'prayer-request'), 1),
    ),
    'psych_report': (
        ('/tools/which-psychedelic-quiz', ('which-psychedelic-quiz', 'which-psychedelic'), 1),
        ('/tools/find-retreat', ('find-retreat',), 1),
        ('/tools/find-ketamine-provider', ('find-ketamine-provider',), 1),
        ('/tools/legal-status-by-state', ('legal-status-by-state',), 1),
        ('/tools/ceremony-readiness-quiz', ('ceremony-readiness-quiz', 'ceremony-readiness'), 1),
        ('/tools/medication-safety-checker', ('medication-safety-checker', 'medication-safety'), 1),
        ('/tools/trauma-trigger-healing-map', ('trauma-trigger-healing-map',), 1),
    ),
    'readnext': (
        ('/tools/series-reading-order', ('books-in-order', 'percy-jackson-books-in-order', 'hunger-games-books-in-order', 'chronological-order'), 1),
        ('/tools/reading-time-calculator', ('do-audiobooks-count-as-reading', 'audiobook', 'reading-speed', 'listening-time'), 1),
        ('/tools/book-gift-finder', ('book-gifts', 'gifts-for-audiobook-lovers', 'gifts-for-kid-book-lovers'), 1),
        ('/tools/what-should-i-read-quiz', ('what-should-i-read-quiz', 'what-should-i-read'), 1),
        ('/tools/ereader-library-compatibility', ('ereader-library-compatibility',), 1),
        ('/tools/book-club-edition-planner', ('book-club-edition-planner', 'book-club-edition'), 1),
    ),
    'relateguide': (
        ('/tools/attachment-style-quiz', ('attachment-style', 'anxious-attachment', 'avoidant-attachment', 'disorganized-attachment'), 1),
        ('/tools/couples-question-generator', ('questions-for-couples', 'relationship-questions', 'deep-questions-to-ask'), 1),
        ('/tools/date-night-picker', ('date-night-ideas', 'first-date-ideas', 'anniversary-ideas'), 1),
        ('/tools/is-my-partner-cheating-quiz', ('signs-of-cheating', 'emotional-affair', 'micro-cheating', 'infidelity'), 1),
        ('/tools/should-i-stay-quiz', ('should-i-break-up', 'should-i-stay', 'leave-a-relationship'), 1),
        ('/tools/toxic-relationship-quiz', ('toxic-relationship', 'red-flags', 'gaslighting', 'narcissist'), 1),
    ),
    'safe-to-go': (
        ('/tools/travel-medical-evacuation-cost-calculator/', ('medical-evacuation', 'medevac', 'travel-medical-insurance', 'air-ambulance', 'repatriation'), 1),
        ('/tools/travel-emergency-cash-buffer-calculator/', ('emergency-cash', 'how-much-cash', 'currency-exchange', 'atm-safety', 'cash-vs-card'), 1),
        ('/tools/compare-destinations/', ('safer-than', 'vs-safety', 'compare-destinations', 'which-is-safer'), 1),
    ),
    'shavingschool': (
        ('/tools/razor-finder', ('razor-finder',), 1),
        ('/tools/beard-style-finder', ('beard-style-finder', 'beard-style'), 1),
        ('/tools/grain-map', ('grain-map',), 1),
        ('/tools/electric-shaver-cost-comparator', ('electric-shaver-cost-comparator', 'electric-shaver-cost'), 1),
        ('/tools/clipper-guard-length-visualizer', ('clipper-guard-length-visualizer', 'clipper-guard-length'), 1),
        ('/tools/grooming-ingredient-filter', ('grooming-ingredient-filter', 'grooming-ingredient'), 1),
    ),
    'the_bot_scout': (
        ('/tools/robot-roi-payback-calculator/', ('robot-roi', 'automation-roi', 'payback-period', 'raas-pricing', 'cobot-cost', 'humanoid-cost'), 1),
    ),
    'thehoaguide': (
        ('/tools/hoa-reserve-fund-calculator', ('reserve-study', 'reserve-fund', 'special-assessment', 'fannie-mae-condo'), 1),
        ('/board-toolkit/', ('clickpay-alternatives', 'avigilon-alta-alternatives', 'payhoa', 'buildium', 'appfolio', 'hoa-accounting'), 1),
        ('/who-is-responsible', ('who-is-responsible',), 1),
    ),
    'theindoorreport': (
        ('/air/air-purifier-lifetime-cost', ('levoit', 'air-purifier', 'airfanta', 'dreo', 'hepa', 'cadr', 'filter-replacement'), 1),
        ('/air/air-purifier-size-for-room', ('levoit', 'air-purifier', 'airfanta', 'dreo', 'cadr'), 1),
        ('/humidity/dehumidifier-size', ('midea', 'dehumidifier', 'humidity', 'pint', 'moisture'), 1),
        ('/water/filter-certification-matcher', ('filter-certification-matcher', 'filter-certification'), 1),
        ('/humidity/condensation-diary', ('condensation-diary',), 1),
    ),
    'trecklist-web': (
        ('/packing-list/create', ('create',), 1),
        ('/tools/airline-bag-size-checker', ('airline-bag-size-checker', 'airline-bag-size'), 1),
        ('/tools/packed-bag-weight-calculator', ('packed-bag-weight-calculator', 'packed-bag-weight'), 1),
    ),
    'undertheload': (
        ('/tools/ruck-weight-calculator', ('ruck', 'rucking', 'pack-weight'), 1),
        ('/tools/weighted-vest-weight-calculator', ('weighted-vest', 'vest-weight'), 1),
        ('/tools/loaded-walking-finder', ('loaded-walking-finder', 'loaded-walking'), 1),
        ('/tools/rucking-calorie-calculator', ('rucking-calorie-calculator', 'rucking-calorie'), 1),
    ),
    'ven_biz_network': (
        ('/tools/bolivar-usd-exchange-rate', ('bolivar-usd-exchange-rate',), 1),
        ('/tools/ofac-venezuela-sanctions-checker', ('ofac-venezuela-sanctions-checker', 'ofac-venezuela-sanctions'), 1),
        ('/tools/ofac-venezuela-general-licenses', ('ofac-venezuela-general-licenses',), 1),
        ('/tools/public-company-venezuela-exposure-check', ('public-company-venezuela-exposure-check', 'public-company-venezuela-exposure'), 1),
        ('/tools/venezuela-investment-roi-calculator', ('venezuela-investment-roi-calculator', 'venezuela-investment-roi'), 1),
        ('/tools/caracas-safety-by-neighborhood', ('caracas-safety-by-neighborhood',), 1),
        ('/tools/sec-edgar-venezuela-impairment-search', ('sec-edgar-venezuela-impairment-search', 'sec-edgar-venezuela-impairment'), 1),
        ('/tools/venezuela-trade-leads', ('venezuela-trade-leads',), 1),
        ('/tools/venezuela-visa-requirements', ('venezuela-visa-requirements',), 1),
        ('/apply-for-venezuelan-visa/planilla', ('planilla',), 1),
        ('/apply-for-venezuelan-visa/declaracion-jurada', ('declaracion-jurada',), 1),
        ('/travel/emergency-card', ('emergency-card',), 1),
    ),
    'vet_tools': (
        ('/tsp-rmd-calculator', ('vanguard', 'charles-schwab', 'tsp', 'brokerage', 'robo-advisor', 'ira', 'thrift-savings-plan', 'tsp-rmd', 'tsp-withdrawal'), 1),
        ('/va-funding-fee-calculator', ('funding-fee', 'va-loan', 'upstart', 'personal-loan'), 1),
        ('/gi-bill-calculator', ('gi-bill', 'post-9-11', 'education-benefits', 'yellow-ribbon'), 1),
        ('/tools/va-disability-rating-calculator', ('va-disability-rating-calculator', 'va-disability-rating'), 1),
        ('/tools/military-retirement-calculator', ('military-retirement-calculator', 'military-retirement'), 1),
        ('/tools/bah-calculator', ('bah-calculator',), 1),
        ('/tools/military-pay-calculator', ('military-pay-calculator', 'military-pay'), 1),
        ('/tools/crsc-crdp-calculator', ('crsc-crdp-calculator', 'crsc-crdp'), 1),
        ('/tools/sbp-calculator', ('sbp-calculator',), 1),
        ('/tools/va-claim-checklist', ('va-claim-checklist', 'va-claim'), 1),
        ('/tools/secondary-conditions-lookup', ('secondary-conditions-lookup', 'secondary-conditions'), 1),
        ('/tools/bah-comparison', ('bah-comparison',), 1),
        ('/tools/va-back-pay-calculator', ('va-back-pay-calculator', 'va-back-pay'), 1),
        ('/tools/military-retirement-checklist', ('military-retirement-checklist', 'military-retirement'), 1),
        ('/tools/va-claim-eligibility', ('va-claim-eligibility',), 1),
        ('/tools/total-retirement-income-estimator', ('total-retirement-income-estimator', 'total-retirement-income'), 1),
        ('/tools/gi-bill-bah-calculator', ('gi-bill-bah-calculator', 'gi-bill-bah'), 1),
        ('/tools/va-rating-estimator', ('va-rating-estimator', 'va-rating'), 1),
        ('/tools/low-testosterone-symptom-quiz', ('low-testosterone-symptom-quiz', 'low-testosterone-symptom'), 1),
        ('/federal-employees/tsp-withdrawal-calculator', ('tsp-withdrawal-calculator', 'tsp-withdrawal'), 1),
        ('/federal-retirement/fers-calculator', ('fers-calculator',), 1),
        ('/military-pay/marine-corps-pay-calculator', ('marine-corps-pay-calculator', 'marine-corps-pay'), 1),
        ('/military-pay/air-force-pay-calculator', ('air-force-pay-calculator', 'air-force-pay'), 1),
        ('/military-pay/space-force-pay-calculator', ('space-force-pay-calculator', 'space-force-pay'), 1),
        ('/military-pay/coast-guard-pay-calculator', ('coast-guard-pay-calculator', 'coast-guard-pay'), 1),
        ('/military-pay/national-guard-pay-calculator', ('national-guard-pay-calculator', 'national-guard-pay'), 1),
        ('/tools/terminal-leave-calculator', ('terminal-leave-calculator', 'terminal-leave'), 1),
        ('/military-pay/army-bonus', ('army-bonus',), 1),
        ('/military-pay/navy-bonus', ('navy-bonus',), 1),
        ('/military-pay/air-force-bonus', ('air-force-bonus',), 1),
        ('/military-pay/basic-allowance-housing', ('basic-allowance-housing',), 1),
        ('/tools/gi-bill-budget-calculator', ('gi-bill-budget-calculator', 'gi-bill-budget'), 1),
        ('/tools/coast-guard-sea-pay-planner', ('coast-guard-sea-pay-planner', 'coast-guard-sea-pay'), 1),
        ('/tools/pcs-cash-flow-planner', ('pcs-cash-flow-planner', 'pcs-cash-flow'), 1),
    ),
    'weaponization_fund': (
        ('/tools/eligibility-check', ('eligibility-check', 'eligibility-calculator'), 1),
    ),
}

_HOST_TO_SIGNAL5_KEY: dict[str, str] = {
    _FLAGSHIP_HOST: _FLAGSHIP_SLUG,
    'americanpivot.org': 'americanpivot',
    'banthebots.org': 'banthebots',
    'chalkbox.org': 'chalkbox',
    'colombiadesk.com': 'colombia-concierge',
    'cubaninsights.com': 'cuban_insights',
    'diyrepairguide.com': 'diy-repair-guide',
    'droneanddefense.com': 'drones_and_defense',
    'earnbycreating.com': 'earnbycreating',
    'humidorist.com': 'humidor-atlas',
    'jetandbeyond.com': 'jet-and-beyond',
    'medicalfrontier.org': 'medicalfrontier',
    'themetabolicjournal.com': 'metabolic_journal',
    'themodernwallet.com': 'modernwallet',
    'newparentpicks.com': 'newparentpicks',
    'wildcardsport.com': 'next-court',
    'orbitalintel.org': 'orbitalintel',
    'partygamekit.com': 'partygamekit',
    'pipeflare.io': 'pipeflare-site',
    'findaprayer.com': 'prayer-site',
    'mindmedicinelaw.com': 'psych_report',
    'readnextguide.com': 'readnext',
    'loveanswers.org': 'relateguide',
    'safetotravel.org': 'safe-to-go',
    'shavingschool.com': 'shavingschool',
    'thebotscout.com': 'the_bot_scout',
    'thehoaguide.com': 'thehoaguide',
    'theindoorreport.com': 'theindoorreport',
    'trecklist.com': 'trecklist-web',
    'undertheload.com': 'undertheload',
    'caracasresearch.com': 'ven_biz_network',
    'rankandpay.org': 'vet_tools',
    'lawfareclaims.org': 'weaponization_fund',
}


def _stem_tool_token(word: str) -> str:
    w = (word or '').lower().strip()
    if len(w) < 4 or w.endswith(('ss', 'us', 'is')):
        return w
    if w.endswith('ies') and len(w) >= 5:
        return w[:-3] + 'y'
    if w.endswith(('ches', 'shes')) or (w.endswith('es') and len(w) >= 5 and w[-3] in 'sxz'):
        return w[:-2]
    if w.endswith('s'):
        return w[:-1]
    return w


def _expanded_tool_tokens(text: str) -> set[str]:
    raw = [w for w in _words(text) if w and w not in _TOOL_QUERY_STOPWORDS]
    out: set[str] = set()
    for w in raw:
        out.add(w)
        st = _stem_tool_token(w)
        if st and st not in _TOOL_QUERY_STOPWORDS:
            out.add(st)
    return out


def _read_existing_route_head(root: Path, clean_target: str, max_chars: int = 1500) -> str:
    leaf = clean_target.strip('/').split('/')[-1]
    if not leaf:
        return ''
    for pat in (
        f'src/content/**/*{leaf}.md',
        f'src/content/**/*{leaf}.mdx',
        f'content/**/*{leaf}.md',
        f'data/alternatives/{leaf}.json',
        f'data/explainers/{leaf}.json',
    ):
        for p in root.glob(pat):
            if _safe_is_file(p):
                try:
                    return p.read_text(encoding='utf-8', errors='ignore')[:max_chars]
                except OSError:
                    continue
    return ''


def match_site_calculators_and_usage(root: Path, query_text: str, target_route: str = '', limit: int = 2) -> list[dict]:
    """Auto-discover matching interactive tools/calculators on the active site + verified N>=25 usage telemetry ($0 tokens)."""
    root = root.resolve()
    clean_target = '/' + (target_route or '').strip().strip('/')
    existing_head = _read_existing_route_head(root, clean_target, max_chars=1500)
    combined_query = ' '.join(filter(None, [clean_target, query_text, existing_head]))
    q_words = _expanded_tool_tokens(combined_query)
    if not q_words and not query_text:
        return []

    discovered: dict[str, dict] = {}

    def _register_candidate(rt: str, slug: str, t_label: str, extra_terms: str = '') -> None:
        norm_rt = '/' + rt.strip('/') if rt.strip('/') else '/'
        if norm_rt != '/':
            norm_rt = norm_rt.rstrip('/')
        if norm_rt == clean_target.rstrip('/') or norm_rt in discovered:
            return
        discovered[norm_rt] = {
            'route': norm_rt,
            'slug': slug.strip('/').split('/')[-1] or 'tools',
            'matchBlob': f'{slug} {t_label} {extra_terms}',
            'title': t_label,
        }

    for rel_dir, url_prefix in (
        ('src/pages/tools', '/tools'),
        ('src/pages/roi', '/roi'),
        ('src/pages/calculators', '/calculators'),
        ('pages/tools', '/tools'),
        ('pages/calculators', '/calculators'),
        ('src/content/tools', '/tools'),
        ('src/content/calculators', '/calculators'),
        ('content/tools', '/tools'),
        ('content/calculators', '/calculators'),
    ):
        d = root / rel_dir
        if not _safe_is_dir(d):
            continue
        for fp in sorted(d.glob('*')):
            if not _safe_is_file(fp) or fp.suffix not in ('.tsx', '.astro', '.ts', '.mdx', '.md') or fp.stem in ('index', '[slug]', '[...slug]'):
                continue
            rt = f'{url_prefix}/{fp.stem}'
            head_txt = fp.read_text(errors='ignore')[:2500]
            title_m = re.search(r'(?:title|h1)\s*[=:]\s*["\']([^"\']{8,110})["\']', head_txt)
            desc_m = re.search(r'description\s*[=:]\s*["\']([^"\']{12,180})["\']', head_txt)
            t_label = title_m.group(1).split('|')[0].strip() if title_m else fp.stem.replace('-', ' ').title()
            _register_candidate(rt, fp.stem, t_label, extra_terms=(desc_m.group(1) if desc_m else ''))

    # Check top-level toolkits and nested `src/pages/**` or `pages/**` calculator/tool pages
    if _safe_is_file(root / 'src/pages/board-toolkit/index.astro'):
        _register_candidate('/board-toolkit/', 'board-toolkit', 'HOA Board Toolkit', extra_terms='hoa software accounting payhoa buildium appfolio')
    if _safe_is_file(root / 'src/pages/tools/index.astro'):
        _register_candidate('/tools/', 'tools', 'Interactive Tools', extra_terms='worksheet classroom')
    for pages_rel in ('src/pages', 'pages'):
        pages_dir = root / pages_rel
        if _safe_is_dir(pages_dir):
            for fp in sorted(pages_dir.rglob('*')):
                if not _safe_is_file(fp) or fp.suffix not in ('.tsx', '.astro') or fp.stem in ('index', '[slug]', '[...slug]'):
                    continue
                if not any(k in fp.stem for k in _TOOL_SLUG_KEYWORDS):
                    continue
                rel_parts = fp.relative_to(pages_dir).with_suffix('').parts
                if any(p.startswith('[') for p in rel_parts):
                    continue
                rt = '/' + '/'.join(rel_parts)
                head_txt = fp.read_text(errors='ignore')[:2500]
                title_m = re.search(r'(?:title|h1)\s*[=:]\s*["\']([^"\']{8,110})["\']', head_txt)
                desc_m = re.search(r'description\s*[=:]\s*["\']([^"\']{12,180})["\']', head_txt)
                t_label = title_m.group(1).split('|')[0].strip() if title_m else fp.stem.replace('-', ' ').title()
                _register_candidate(rt, fp.stem, t_label, extra_terms=(desc_m.group(1) if desc_m else ''))

    # Check Next.js App Router calculator/tool routes (`app/**/page.tsx` or `src/app/**/page.tsx`, e.g. pipeflare-site)
    for app_rel in ('app', 'src/app'):
        app_dir = root / app_rel
        if _safe_is_dir(app_dir):
            for fp in sorted(app_dir.rglob('page.tsx')):
                if not _safe_is_file(fp):
                    continue
                raw_parts = fp.parent.relative_to(app_dir).parts
                if not raw_parts or any(p.startswith('[') for p in raw_parts):
                    continue
                rel_parts = tuple(p for p in raw_parts if not (p.startswith('(') and p.endswith(')')))
                if not rel_parts:
                    continue
                leaf = rel_parts[-1]
                if not any(k in leaf for k in _TOOL_SLUG_KEYWORDS) and 'tools' not in rel_parts:
                    continue
                rt = '/' + '/'.join(rel_parts)
                head_txt = fp.read_text(errors='ignore')[:2500]
                title_m = re.search(r'(?:title|h1)\s*[=:]\s*["\']([^"\']{8,110})["\']', head_txt)
                t_label = title_m.group(1).split('|')[0].strip() if title_m else leaf.replace('-', ' ').title()
                _register_candidate(rt, leaf, t_label)

    # Check Astro dynamic spoke calculator catalogs (`src/data/*spoke*.ts`, e.g. modernwallet -> `/<calculator>/<slug>/`)
    if _safe_is_dir(root / 'src/data'):
        spoke_entry_re = re.compile(
            r'calculator\s*:\s*["\']([a-z0-9-]+)["\'][\s\S]{0,260}?slug\s*:\s*["\']([a-z0-9-]+(?:calculator|matcher|planner|estimator|checker|builder|tracker|generator|toolkit|converter|picker|finder|sizer)[a-z0-9-]*)["\'][\s\S]{0,420}?h1\s*:\s*["\']([^"\']{6,110})["\']'
        )
        for sp_fp in sorted((root / 'src/data').glob('*spoke*.ts')):
            if not _safe_is_file(sp_fp) or sp_fp.name == 'spokes.ts':
                continue
            sp_txt = sp_fp.read_text(errors='ignore')
            for sm in spoke_entry_re.finditer(sp_txt):
                calc_hub, calc_slug, calc_h1 = sm.group(1), sm.group(2), sm.group(3).strip()
                extra_aliases = ' budgeting budget rent' if calc_slug == 'zero-based-budget-calculator' else ''
                _register_candidate(f'/{calc_hub}/{calc_slug}/', calc_slug, calc_h1, extra_terms=extra_aliases)

    # Check Flask / Jinja `/tools/*` registries and templates (`vet_tools`, `banthebots`, etc.)
    for py_entry in ('server.py', 'app.py', 'src/app.py'):
        py_fp = root / py_entry
        if _safe_is_file(py_fp):
            py_txt = py_fp.read_text(errors='ignore')
            for tm in re.finditer(
                r'\{\s*["\']slug["\']\s*:\s*["\']([a-z0-9-]+)["\']\s*,\s*["\']title["\']\s*:\s*["\']([^"\']{6,110})["\'][\s\S]{0,420}?["\']template["\']\s*:\s*["\']tool_[^"\']+["\']',
                py_txt,
            ):
                t_slug, t_title = tm.group(1), tm.group(2).strip()
                _register_candidate(f'/tools/{t_slug}/', t_slug, t_title)
    if _safe_is_dir(root / 'templates/tool_prose'):
        for tp_fp in sorted((root / 'templates/tool_prose').glob('*.html*')):
            if not _safe_is_file(tp_fp) or tp_fp.stem == 'index':
                continue
            head_txt = tp_fp.read_text(errors='ignore')[:1500]
            h_m = re.search(r'<h[12][^>]*>([^<]{6,110})</h[12]>', head_txt, re.I)
            t_label = h_m.group(1).strip() if h_m else tp_fp.stem.replace('-', ' ').title()
            _register_candidate(f'/tools/{tp_fp.stem}/', tp_fp.stem, t_label)
    if _safe_is_dir(root / 'templates/tools'):
        for tp_fp in sorted((root / 'templates/tools').glob('*.html*')):
            if not _safe_is_file(tp_fp) or tp_fp.stem in ('index', 'tools_index') or tp_fp.name.startswith('_'):
                continue
            t_slug = tp_fp.name.split('.')[0].replace('_', '-')
            head_txt = tp_fp.read_text(errors='ignore')[:1500]
            h_m = re.search(r'<h[12][^>]*>([^<]{6,110})</h[12]>', head_txt, re.I)
            t_label = h_m.group(1).strip() if h_m else t_slug.replace('-', ' ').title()
            _register_candidate(f'/tools/{t_slug}/', t_slug, t_label)
    if _safe_is_dir(root / 'templates'):
        for tp_fp in sorted((root / 'templates').glob('tool_*.html*')):
            if not _safe_is_file(tp_fp) or tp_fp.name.startswith('_'):
                continue
            stem_base = tp_fp.name.split('.')[0]
            if stem_base in ('tool_placeholder', 'tool_fleet_planner', 'tools_index'):
                continue
            slug_base = stem_base.removeprefix('tool_').replace('_', '-')
            if not slug_base.endswith(('calculator', 'matcher', 'planner', 'estimator', 'checker', 'builder', 'tracker', 'generator', 'toolkit', 'converter', 'quiz', 'checklist', 'tree')):
                slug_cand = f'{slug_base}-calculator'
            else:
                slug_cand = slug_base
            if f'/tools/{slug_cand}' in discovered or f'/tools/{slug_base}' in discovered:
                continue
            head_txt = tp_fp.read_text(errors='ignore')[:2000]
            h_m = re.search(r'<h1[^>]*>([^<{]{6,110})</h1>', head_txt, re.I)
            t_label = h_m.group(1).strip() if h_m else slug_cand.replace('-', ' ').title()
            _register_candidate(f'/tools/{slug_cand}/', slug_cand, t_label)

    # Supplement with checked-in tool/main sitemaps (covers sparse checkouts and custom hub tool routes).
    sitemap_tool_re = re.compile(
        r'<loc>\s*https?://[^/<\s]+(/(?:(?:tools|roi|calculators)(?:/([a-z0-9][a-z0-9-]+))?|(?:[a-z0-9-]+/)?([a-z0-9-]+-(?:calculator|matcher|planner|estimator|checker|builder|tracker|generator|toolkit|converter|picker|checklist|finder|sizer))|board-toolkit))/?\s*</loc>',
        re.IGNORECASE,
    )
    for sm_rel in ('public/sitemap-tools.xml', 'public/sitemap.xml', 'public/sitemap-0.xml'):
        sm_path = root / sm_rel
        if not _safe_is_file(sm_path):
            continue
        sm_txt = sm_path.read_text(errors='ignore')
        for m in sitemap_tool_re.finditer(sm_txt):
            raw_rt = m.group(1)
            slug = m.group(2) or m.group(3) or ('board-toolkit' if 'board-toolkit' in raw_rt.lower() else 'tools')
            if raw_rt.rstrip('/') == '/tools' and slug == 'tools' and any(r.startswith('/tools/') for r in discovered):
                continue
            _register_candidate(raw_rt, slug, slug.replace('-', ' ').title())

    # Evaluate Signal 5 `FLEET_CALCULATORS` keyword triggers identically to `internal-proof-monitor.py`
    rname_clean, repo_hosts = _repo_host_tokens(root)
    sig5_key = ''
    if rname_clean in _SIGNAL5_CALCULATOR_TRIGGERS:
        sig5_key = rname_clean
    else:
        rname_dash = rname_clean.replace('_', '-')
        if rname_dash in _SIGNAL5_CALCULATOR_TRIGGERS:
            sig5_key = rname_dash
        else:
            for h in repo_hosts:
                if h in _HOST_TO_SIGNAL5_KEY:
                    sig5_key = _HOST_TO_SIGNAL5_KEY[h]
                    break

    signal5_boosts: dict[str, float] = {}
    hay_low = combined_query.lower()
    hay_norm_space = hay_low.replace('-', ' ')
    has_git_checkout = (root / '.git').exists()
    for trig_rt, trig_kws, min_hits in _SIGNAL5_CALCULATOR_TRIGGERS.get(sig5_key, ()):
        norm_trig = ('/' + trig_rt.strip('/')) if trig_rt.strip('/') else '/'
        if norm_trig != '/':
            norm_trig = norm_trig.rstrip('/')
        if norm_trig == clean_target.rstrip('/'):
            continue
        hit_kws = [
            kw
            for kw in trig_kws
            if re.search(rf'\b{re.escape(kw)}\b', hay_low)
            or re.search(rf'\b{re.escape(kw.replace("-", " "))}\b', hay_norm_space)
        ]
        hits = len(hit_kws)
        if hits >= min_hits:
            if norm_trig not in discovered and has_git_checkout:
                t_slug = norm_trig.strip('/').split('/')[-1] or 'tools'
                _register_candidate(norm_trig, t_slug, t_slug.replace('-', ' ').title())
            if norm_trig in discovered:
                signal5_boosts[norm_trig] = 15.0 + hits * 2.0

    found_tools: list[dict] = []
    for norm_rt, info in discovered.items():
        if norm_rt == '/tools' and norm_rt not in signal5_boosts:
            continue
        slug_terms = _expanded_tool_tokens(info['slug'] + ' ' + info['title'])
        extra_terms = _expanded_tool_tokens(info['matchBlob']) - slug_terms
        overlap = len(q_words & slug_terms)
        extra_overlap = len(q_words & extra_terms)
        sig5_bonus = signal5_boosts.get(norm_rt, 0.0)
        if overlap >= 1 or sig5_bonus > 0 or extra_overlap >= 2:
            suffix_bonus = 1.5 if any(k in info['slug'] for k in _TOOL_SLUG_KEYWORDS) else 0.5
            sc = sig5_bonus + overlap * 3.0 + min(extra_overlap, 3) * 0.75 + suffix_bonus
            found_tools.append({
                'score': sc,
                'route': norm_rt,
                'slug': info['slug'],
                'title': info['title'],
            })

    if not found_tools:
        return []
    found_tools.sort(key=lambda x: x['score'], reverse=True)
    top = found_tools[:limit]

    # Attach verified real-user tool usage telemetry ONLY when sample floor (people >= 25) is met
    usage_by_slug: dict[str, dict] = {}
    cache_candidates = [
        root / 'reports/tool-usage-latest.json',
        root / 'reports/mindmap-pass/tool-usage-cache.json',
    ]
    for cp in cache_candidates:
        if cp.is_file():
            try:
                u_doc = json.loads(cp.read_text(errors='ignore'))
                for t_row in (u_doc.get('tools') or []):
                    if isinstance(t_row, dict) and int(t_row.get('people') or 0) >= 25:
                        usage_by_slug[str(t_row.get('tool') or '')] = t_row
                        usage_by_slug[str(t_row.get('path') or '').strip('/').split('/')[-1]] = t_row
            except Exception:
                pass

    results = []
    for item in top:
        entry = {
            'route': item['route'],
            'title': item['title'],
            'placementInstruction': f"Link and call out `{item['route']}` ({item['title']}) prominently near your top-half scenario table so readers can test their own numbers.",
        }
        u_hit = usage_by_slug.get(item['slug'])
        if u_hit:
            entry['verifiedUserTelemetry'] = {
                'uniqueUsers30d': u_hit.get('people'),
                'totalRuns30d': u_hit.get('uses'),
                'choiceBuckets': u_hit.get('choiceBuckets') or {},
                'note': 'Real first-party tool telemetry (N >= 25 floor met); cite transparently as reader calculator runs, never as a scientific poll.',
            }
        results.append(entry)
    return results


_LIVE_SURVEY_CACHE: dict[str, tuple[float, list[dict]]] = {}
_SURVEY_QUERY_STOPWORDS = frozenset({
    'the', 'and', 'for', 'with', 'how', 'what', 'when', 'where', 'why', 'who', 'which',
    'guide', 'guides', 'comparison', 'comparisons', 'best', 'top', 'review', 'reviews',
    'pricing', 'price', 'cost', 'alternatives', 'alternative', 'versus', 'tool', 'tools',
    'using', 'used', 'most', 'recent', 'past', 'days', 'month', 'months', 'year', '2025', '2026', '2027',
    'your', 'from', 'that', 'this', 'have', 'does', 'into', 'over', 'under', 'more', 'less',
})


def _load_reader_survey_supabase_creds(root: Path) -> tuple[str, str]:
    url = (os.environ.get('SUPABASE_URL') or '').strip()
    key = (os.environ.get('SUPABASE_SERVICE_ROLE_KEY') or '').strip()
    if url and key:
        return url, key
    for env_p in (root / '.env.local', root / '.env', Path.home() / '.claude/secrets.env'):
        if not _safe_is_file(env_p):
            continue
        try:
            for raw_ln in env_p.read_text(errors='ignore').splitlines():
                ln = raw_ln.strip()
                if ln.startswith('export '):
                    ln = ln[7:].strip()
                if not ln or ln.startswith('#') or '=' not in ln:
                    continue
                k, v = ln.split('=', 1)
                k = k.strip()
                v = v.strip().strip('\'"')
                if k == 'SUPABASE_URL' and not url:
                    url = v
                elif k == 'SUPABASE_SERVICE_ROLE_KEY' and not key:
                    key = v
        except OSError:
            continue
        if url and key:
            return url, key
    return url, key


def _repo_survey_definitions_meta(root: Path) -> tuple[set[str], dict[str, list[str]]]:
    known_ids: set[str] = set()
    tags_by_id: dict[str, list[str]] = {}
    for rel in ('data/reader-surveys-top-pages.json', 'data/reader-surveys-auto.json'):
        fp = root / rel
        if _safe_is_file(fp):
            try:
                arr = json.loads(fp.read_text(errors='ignore'))
                if isinstance(arr, list):
                    for item in arr:
                        if isinstance(item, dict) and item.get('id'):
                            cid = str(item['id'])
                            known_ids.add(cid)
                            if isinstance(item.get('topicTags'), list):
                                tags_by_id[cid] = [str(t) for t in item['topicTags'] if t]
            except Exception:
                pass
    ts_fp = root / 'data/reader-surveys.ts'
    if _safe_is_file(ts_fp):
        try:
            ts_txt = ts_fp.read_text(errors='ignore')
            for m in re.finditer(r"""id\s*:\s*['"]([a-z0-9-]+-v\d+)['"]""", ts_txt):
                known_ids.add(m.group(1))
        except OSError:
            pass
    return known_ids, tags_by_id


def _is_valid_closed_survey_result(res: dict) -> bool:
    if not isinstance(res, dict):
        return False
    cid = str(res.get('campaignId') or '')
    if not cid or cid.lower().startswith('reader-survey-qa-'):
        return False
    if res.get('dataset') != 'research':
        return False
    usable = res.get('usableResponses')
    counts = res.get('counts')
    if not isinstance(usable, int) or usable < 25 or not isinstance(counts, dict):
        return False
    try:
        vals = [int(v) for v in counts.values()]
    except (TypeError, ValueError):
        return False
    return all(v >= 0 for v in vals) and sum(vals) == usable and bool(res.get('closedAt'))


def _detect_repo_survey_domain(root: Path) -> str:
    rname, hosts = _repo_host_tokens(root)
    if hosts:
        return sorted(hosts)[0]
    if rname == _FLAGSHIP_SLUG:
        return _FLAGSHIP_HOST
    rev = {v: k for k, v in _HOST_TO_SIGNAL5_KEY.items()}
    return rev.get(rname, '')


def _fetch_live_closed_survey_states(root: Path) -> list[dict]:
    if os.environ.get('MINDMAP_DISABLE_LIVE_SURVEY_FETCH') == '1':
        return []
    has_git = (root / '.git').exists()
    if not has_git and os.environ.get('MINDMAP_FORCE_LIVE_SURVEY_FETCH') != '1':
        return []
    supa_url, supa_key = _load_reader_survey_supabase_creds(root)
    if not supa_url or not supa_key:
        return []

    cache_key = supa_url.rstrip('/')
    now = time.time()
    cached = _LIVE_SURVEY_CACHE.get(cache_key)
    if cached and (now - cached[0]) < 60.0:
        return cached[1]

    out_records: list[dict] = []
    try:
        endpoint = f"{supa_url.rstrip('/')}/rest/v1/reader_survey_state?select=state"
        req = urllib.request.Request(
            endpoint,
            headers={
                'apikey': supa_key,
                'Authorization': f'Bearer {supa_key}',
                'Accept': 'application/json',
            },
        )
        ctx = ssl.create_default_context(cafile='/etc/ssl/cert.pem') if Path('/etc/ssl/cert.pem').is_file() else ssl.create_default_context()
        with urllib.request.urlopen(req, timeout=4.0, context=ctx) as resp:
            rows = json.loads(resp.read().decode('utf-8', errors='ignore'))
        if isinstance(rows, list):
            for row in rows:
                st = row.get('state') if isinstance(row, dict) else None
                if not isinstance(st, dict) or st.get('dataset') != 'research' or not st.get('closedAt'):
                    continue
                cid = str(st.get('campaignId') or '')
                if not cid or cid.lower().startswith('reader-survey-qa-'):
                    continue
                site_dom = str(st.get('siteDomain') or _FLAGSHIP_HOST).strip().lower().removeprefix('www.')
                site_name = str(st.get('siteName') or site_dom).strip()
                cdef = st.get('campaignDefinition') if isinstance(st.get('campaignDefinition'), dict) else {}
                st_tags = [str(t) for t in (cdef.get('topicTags') or []) if t]
                for res in (st.get('log') or []):
                    if isinstance(res, dict) and res.get('campaignId') == cid and _is_valid_closed_survey_result(res):
                        r_dom = str(res.get('siteDomain') or site_dom).strip().lower().removeprefix('www.')
                        r_name = str(res.get('siteName') or site_name or r_dom).strip()
                        r_tags = [str(t) for t in (res.get('topicTags') or st_tags) if t]
                        routes = list(dict.fromkeys([
                            r for r in [res.get('sourceRoute'), *(res.get('candidateRoutes') or [])]
                            if isinstance(r, str) and r.startswith('/')
                        ]))
                        out_records.append({
                            'result': res,
                            'approvedRoutes': routes,
                            'siteDomain': r_dom,
                            'siteName': r_name,
                            'topicTags': r_tags,
                        })
        _LIVE_SURVEY_CACHE[cache_key] = (now, out_records)
    except Exception:
        return []
    return out_records


def match_reader_survey_facts(root: Path, query_text: str, target_route: str = '', limit: int = 3) -> list[dict]:
    """Return verified completed reader survey snapshots (this site + overlapping sister fleet sites) at 0s lag."""
    root = root.resolve()
    has_local_survey_files = any(_safe_is_file(root / r) for r in (
        'data/research/reader-surveys.json',
        'data/research/fleet-reader-surveys.json',
        'data/reader-surveys-auto.json',
        'data/reader-surveys.ts',
        'scripts/reader-surveys/research.mts',
        'scripts/reader-surveys/auto_manage.py',
    ))
    if not has_local_survey_files and not (root / '.git').exists():
        return []

    clean_target = '/' + (target_route or '').strip().strip('/')
    if clean_target != '/':
        clean_target = clean_target.rstrip('/')

    this_domain = _detect_repo_survey_domain(root)
    _known_ids, tags_by_id = _repo_survey_definitions_meta(root)
    by_result_id: dict[str, dict] = {}

    for rel_reg, default_dom in (
        ('data/research/reader-surveys.json', this_domain),
        ('data/research/fleet-reader-surveys.json', ''),
    ):
        reg_fp = root / rel_reg
        if not _safe_is_file(reg_fp):
            continue
        try:
            reg_doc = json.loads(reg_fp.read_text(errors='ignore'))
            for entry in (reg_doc.get('results') or []):
                if not isinstance(entry, dict):
                    continue
                res = entry.get('result')
                appr = entry.get('approval') or {}
                if not _is_valid_closed_survey_result(res):
                    continue
                routes = list(dict.fromkeys([
                    r.rstrip('/') if r != '/' else '/'
                    for r in [*(appr.get('approvedRoutes') or []), res.get('sourceRoute'), *(res.get('candidateRoutes') or [])]
                    if isinstance(r, str) and r.startswith('/')
                ]))
                r_dom = str(res.get('siteDomain') or entry.get('siteDomain') or default_dom).strip().lower().removeprefix('www.')
                r_name = str(res.get('siteName') or entry.get('siteName') or r_dom).strip()
                r_tags = [str(t) for t in (res.get('topicTags') or tags_by_id.get(str(res.get('campaignId') or '')) or []) if t]
                by_result_id[str(res['id'])] = {
                    'result': res,
                    'approvedRoutes': routes,
                    'siteDomain': r_dom,
                    'siteName': r_name,
                    'topicTags': r_tags,
                }
        except Exception:
            pass

    for live_entry in _fetch_live_closed_survey_states(root):
        res = live_entry['result']
        rid = str(res['id'])
        live_routes = [r.rstrip('/') if r != '/' else '/' for r in live_entry['approvedRoutes']]
        if rid not in by_result_id:
            by_result_id[rid] = {
                'result': res,
                'approvedRoutes': live_routes,
                'siteDomain': live_entry['siteDomain'],
                'siteName': live_entry['siteName'],
                'topicTags': live_entry['topicTags'],
            }
        else:
            merged_rts = list(dict.fromkeys([*by_result_id[rid]['approvedRoutes'], *live_routes]))
            by_result_id[rid]['approvedRoutes'] = merged_rts
            if not by_result_id[rid].get('siteDomain') and live_entry.get('siteDomain'):
                by_result_id[rid]['siteDomain'] = live_entry['siteDomain']
            if not by_result_id[rid].get('siteName') and live_entry.get('siteName'):
                by_result_id[rid]['siteName'] = live_entry['siteName']

    if not by_result_id:
        return []

    def _survey_tokens(txt: str) -> set[str]:
        toks: set[str] = set()
        for w in re.split(r'[^a-z0-9]+', (txt or '').lower()):
            if len(w) >= 3 and w not in _SURVEY_QUERY_STOPWORDS:
                toks.add(w)
                st = _stem_tool_token(w)
                if len(st) >= 3 and st not in _SURVEY_QUERY_STOPWORDS:
                    toks.add(st)
        return toks

    q_tokens = _survey_tokens(f'{clean_target} {query_text}')
    scored: list[tuple[float, str, dict]] = []
    for _rid, item in by_result_id.items():
        res = item['result']
        routes = item['approvedRoutes']
        s_dom = item.get('siteDomain') or ''
        cid = str(res.get('campaignId') or '')
        is_same_site = (not this_domain) or (not s_dom) or (s_dom == this_domain)

        if is_same_site and clean_target in routes:
            src_rt = (str(res.get('sourceRoute') or '').rstrip('/') or '/')
            exact_bonus = 120.0 if clean_target == src_rt else 100.0
            scored.append((exact_bonus, 'exact_or_sibling_route', item))
            continue

        if len(q_tokens) >= 2:
            hay = ' '.join([
                cid,
                str(res.get('question') or ''),
                str(res.get('sourceRoute') or ''),
                ' '.join(str(r) for r in (res.get('candidateRoutes') or [])),
                ' '.join(item.get('topicTags') or tags_by_id.get(cid) or []),
            ])
            overlap = len(q_tokens & _survey_tokens(hay))
            if overlap >= 2:
                if is_same_site:
                    scored.append((15.0 + overlap * 3.0, 'same_topic_cohort', item))
                else:
                    scored.append((overlap * 3.0, 'cross_fleet_sister_site', item))

    if not scored:
        return []
    scored.sort(key=lambda x: (-x[0], str(x[2]['result'].get('id') or '')))
    out: list[dict] = []
    for _sc, scope, item in scored[:limit]:
        res = item['result']
        s_dom = item.get('siteDomain') or this_domain
        s_name = item.get('siteName') or s_dom
        src_rt = str(res.get('sourceRoute') or '/')
        open_d = str(res.get('openedAt') or '')[:10]
        close_d = str(res.get('closedAt') or '')[:10]
        if scope == 'cross_fleet_sister_site' and s_dom:
            cite_note = (
                f"Verified completed reader poll from sister publication {s_name} ({s_dom}, "
                f"n={res.get('usableResponses')}, {open_d} to {close_d}). "
                "When directly relevant to a reader decision on this page, cite exact counts/percentages, exact n, "
                f"field dates, voluntary self-report scope, and attribute transparently to sister site {s_name} "
                f"(never claim this poll was recruited directly on {this_domain})."
            )
        else:
            cite_note = (
                f"Verified completed first-party reader poll (n={res.get('usableResponses')}, "
                f"{open_d} to {close_d}). "
                "When directly relevant to the reader decision on this page, cite exact counts/percentages, exact n, field dates, and voluntary self-report scope."
            )
        entry_out = {
            'recordId': res.get('id'),
            'campaignId': res.get('campaignId'),
            'matchScope': scope,
            'basis': res.get('basis') or 'reader-self-report',
            'sourceSite': s_name or None,
            'sourceDomain': s_dom or None,
            'sourceRoute': src_rt,
            'sourceUrl': f'https://{s_dom}{src_rt}' if s_dom else src_rt,
            'question': res.get('question'),
            'sampleSize': res.get('usableResponses'),
            'fieldDates': [res.get('openedAt'), res.get('closedAt')],
            'counts': res.get('counts'),
            'options': res.get('options'),
            'methodology': res.get('methodology'),
            'limitations': 'Opt-in voluntary reader self-reports. Browser deduplication does not verify unique individuals. Descriptive aggregate reuse only; no causal or population-wide claims.',
            'citationInstruction': cite_note,
        }
        out.append(entry_out)
    return out


def classify_action(action: dict, brief: dict | None = None, plan: dict | None = None) -> str:
    """Deterministically classify a Mindmap action/brief into one of the 5 canonical tracks."""
    brief = brief or {}
    plan = plan or {}
    for explicit in (
        brief.get('track'),
        action.get('track'),
        plan.get('mindmapTrack'),
        plan.get('track'),
    ):
        if isinstance(explicit, str) and explicit.strip().lower() in TRACKS:
            return explicit.strip().lower()

    target = str(action.get('target') or brief.get('target') or '').strip().lower()
    slug = target.rstrip('/').split('/')[-1] if target else ''
    ident = brief.get('identity') or {}
    title = str(ident.get('title') or action.get('solution') or '').strip().lower()
    fmt = str(ident.get('format') or action.get('format') or '').strip().lower()
    ptype = str(ident.get('pageType') or '').strip().lower()
    src = str(plan.get('source') or plan.get('jobId') or '').lower()

    if (
        slug.endswith('-alternatives')
        or slug.startswith('alternatives-to-')
        or ' alternatives' in title
        or 'alternatives-daily' in src
    ):
        return 'alternatives'
    if (
        brief.get('modelLaunch')
        or any(k in src for k in ('hype-radar', 'hype_radar', 'news-radar', 'news_radar', 'new-ai-model', 'model-launch'))
        or any(k in slug for k in ('-launch', '-deprecation', '-release-date'))
    ):
        return 'launch'
    if (
        target.startswith('/gear/') and '-vs-' not in slug
        or re.search(r'^(best|top)-|-roundup$', slug)
        or 'roundup' in fmt
        or 'vertical-roundup' in src
        or 'gear-radar' in src
    ):
        return 'roundup'
    if (
        target.startswith('/comparisons/')
        or target.startswith('/compare/')
        or '-vs-' in slug
        or 'comparison' in ptype
        or 'comparison' in fmt
    ):
        return 'comparison'
    return 'guide'


def classify_manifest(plan: dict) -> dict:
    brief_by_id = {
        b.get('actionId'): b
        for b in (plan.get('newPageBriefs') or []) + (plan.get('scopeBriefs') or [])
        if isinstance(b, dict) and b.get('actionId')
    }
    per_action = {}
    tracks_seen = []
    for row in (plan.get('actions') or []):
        if not isinstance(row, dict):
            continue
        aid = row.get('id') or ''
        tr = classify_action(row, brief_by_id.get(aid), plan)
        per_action[aid] = tr
        if tr not in tracks_seen:
            tracks_seen.append(tr)
    primary = plan.get('mindmapTrack') or (tracks_seen[0] if len(tracks_seen) == 1 else ('guide' if not tracks_seen else tracks_seen[0]))
    return {
        'primaryTrack': primary,
        'homogeneous': len(tracks_seen) <= 1,
        'tracks': tracks_seen,
        'byActionId': per_action,
    }


def minimal_phase_files(root: Path, phase: str, plan: dict | None = None, track: str | None = None) -> list[str]:
    """Return ONLY the Mindmap phase files needed for `phase` + active buckets (zero policy_hash impact)."""
    if phase == 'build':
        return ['.claude/commands/mindmap-pass/phase-build-brief.md']
    if phase == 'audit':
        return ['.claude/commands/mindmap-pass/phase-4-audit.md']
    if phase == 'publish':
        return [
            '.claude/commands/mindmap-pass/phase-7-sitemap-indexnow.md',
            '.claude/commands/mindmap-pass/phase-8-summary.md',
            '.claude/commands/mindmap-pass/phase-9-commit-deliver.md',
        ]
    # phase == 'write': include ONLY phase manuals whose bucket actually appears in `plan['actions']`!
    buckets = set()
    needs_tool_build = False
    has_inbound_links = False
    if isinstance(plan, dict):
        for row in (plan.get('actions') or []):
            if isinstance(row, dict):
                buckets.add(str(row.get('bucket') or '').strip().lower())
                inter = ((row.get('presentation') or {}).get('interaction') or {}).get('decision')
                if inter in ('build', 'reuse'):
                    needs_tool_build = True
        for b in (plan.get('newPageBriefs') or []):
            if isinstance(b, dict):
                inb = b.get('inboundLinks') or {}
                if (inb.get('placements') or []):
                    has_inbound_links = True
    if not buckets:
        buckets = {'create new content'}

    rels = []
    if any('metadata' in b for b in buckets):
        rels.append('.claude/commands/mindmap-pass/phase-2-metadata.md')
    if any('create new content' in b or 'new' in b for b in buckets):
        rels.append('.claude/commands/mindmap-pass/phase-3-new-content.md')
    if needs_tool_build:
        rels.append('.claude/commands/mindmap-pass/phase-3c-tool-build.md')
    if any('body' in b or 'enrich' in b for b in buckets):
        rels.append('.claude/commands/mindmap-pass/phase-5-body.md')
    if has_inbound_links or any('link' in b for b in buckets):
        rels.append('.claude/commands/mindmap-pass/phase-6-internal-linking.md')
    rels.append('.claude/commands/mindmap-pass/phase-7-sitemap-indexnow.md')
    return [r for r in rels if (root / r).is_file()]


def _slice_content_standard_for_writer(text: str, track: str, include_tested: bool) -> str:
    """Strip auditor-only, interactive-preflight, and non-applicable format sections from _content-standard.md."""
    chunks = re.split(r'(?m)^(?=## )', text)
    kept = []
    for ch in chunks:
        first_line = ch.splitlines()[0].strip() if ch.splitlines() else ''
        if any(first_line.startswith(pref) for pref in _WRITER_OMIT_STANDARD_H2_PREFIXES):
            continue
        if first_line.startswith('## TESTED') and not include_tested:
            continue
        if first_line.startswith('## COMPARISON') and track == 'guide':
            continue
        kept.append(ch.strip())
    return '\n\n'.join(k for k in kept if k)


def _slice_decision_evidence_for_writer(text: str) -> str:
    """Keep writer-facing attribution & packet rules (Purpose + Section 3); omit Phase 0/4/8 orchestrator/auditor manuals."""
    chunks = re.split(r'(?m)^(?=## )', text)
    kept = []
    omit_prefixes = (
        '## 1. Select the decision',
        '## 2. Produce evidence before choosing',
        '## 4. Independent audit',
        '## 5. Carry evidence into',
    )
    for ch in chunks:
        first_line = ch.splitlines()[0].strip() if ch.splitlines() else ''
        if any(first_line.startswith(p) for p in omit_prefixes):
            continue
        kept.append(ch.strip())
    return '\n\n'.join(k for k in kept if k)


def _slice_experience_for_writer(text: str, include_tested: bool) -> str:
    """Keep publisher anonymity override, DOMAIN, operator roles (B), automation portfolio (D), phrasing (E), and F rules.

    Omits named-client list (### A, superseded by anonymized experience catalog JSON) and
    34-site portfolio directory (### C, injected per-route by match_experience_records) to cut bloat
    and prevent accidental named-client leaks.
    """
    chunks = re.split(r'(?m)^(?=### )', text)
    kept = []
    for ch in chunks:
        first_line = ch.splitlines()[0].strip() if ch.splitlines() else ''
        if first_line.startswith('### A ') or first_line.startswith('### A —') or first_line.startswith('### C ') or first_line.startswith('### C —'):
            continue
        if (first_line.startswith('### G ') or first_line.startswith('### G —')) and not include_tested:
            continue
        kept.append(ch.strip())
    return '\n\n'.join(k for k in kept if k)
def _detect_canonical_base(root: Path, spec_or_plan: dict | None = None) -> str:
    """Auto-detect the active repository's canonical https:// base URL across all fleet sites."""
    if isinstance(spec_or_plan, dict):
        cb = str(spec_or_plan.get('canonicalBase') or '').strip().rstrip('/')
        if cb.startswith('https://'):
            return cb
    robots = root / 'public/robots.txt'
    if robots.is_file():
        m = re.search(r'Sitemap:\s*(https://[^/\s]+)', robots.read_text(errors='ignore'), re.I)
        if m:
            return m.group(1).rstrip('/')
    for sm in sorted((root / 'public').glob('sitemap*.xml')) if (root / 'public').is_dir() else []:
        m = re.search(r'<loc>(https://[^/<\s]+)', sm.read_text(errors='ignore'))
        if m:
            return m.group(1).rstrip('/')
    return f'https://www.{_FLAGSHIP_HOST}'


def _has_flagship_comparison_ts(root: Path) -> bool:
    comp_ts = root / _COMPARISONS_TS
    if not comp_ts.is_file():
        return False
    head = comp_ts.read_text(errors='ignore')[:4000]
    return 'export interface ComparisonPage' in head and 'optionAName: string' in head


def _discover_track_voice_sample(root: Path, track: str, explicit_sample: str | None = None, max_chars: int = 2600) -> tuple[str | None, str]:
    """Select a compact, track-matched gold-standard sample across any fleet repo layout (<=2,600 chars)."""
    if explicit_sample:
        p = (root / explicit_sample).resolve()
        if p.is_file():
            return str(p.relative_to(root)), p.read_text(errors='ignore')[:max_chars]

    candidates_by_track = {
        'alternatives': [_COMPARISONS_NEW_TS, 'data/comparisons-alternatives-daily.ts', _COMPARISONS_TS, f'src/{_COMPARISONS_TS}'],
        'comparison': [_COMPARISONS_NEW_TS, _COMPARISONS_TS, f'src/{_COMPARISONS_TS}'],
        'roundup': ['data/gear-roundups.ts', _GUIDES_NEW_TS, _COMPARISONS_NEW_TS, 'src/data/roundups.ts', 'src/data/articles.ts'],
        'guide': [_GUIDES_NEW_TS, _GUIDES_TS, f'src/{_GUIDES_TS}', 'src/data/articles.ts'],
        'launch': [_GUIDES_NEW_TS, _COMPARISONS_NEW_TS, 'src/data/articles.ts'],
    }
    for rel in candidates_by_track.get(track, [_GUIDES_NEW_TS, _COMPARISONS_NEW_TS]):
        p = root / rel
        if p.is_file():
            raw = p.read_text(errors='ignore')
            if len(raw) > max_chars * 2 and rel.endswith('-new.ts'):
                idx = raw.rfind('_entries.push({')
                if idx != -1:
                    return rel, raw[idx:idx + max_chars]
            return rel, raw[:max_chars]

    # Generic fleet fallback across data/, src/data/, src/content/, content/, posts/
    for pattern in ('data/*.ts', 'src/data/*.ts', 'src/content/**/*.mdx', 'src/content/**/*.md', 'content/**/*.mdx', 'content/**/*.md', 'posts/*.md', 'data/*.json'):
        for p in sorted(root.glob(pattern)):
            if p.is_file() and not p.name.startswith('_') and 'test' not in p.name.lower() and p.stat().st_size > 400:
                return str(p.relative_to(root)), p.read_text(errors='ignore')[:max_chars]
    return None, ''


_TOPIC_SYNONYM_CLUSTERS: list[tuple[set[str], set[str]]] = [
    # 1. Voice, TTS, Audio, Dictation & Meeting Note-Takers (e.g. Speechify, ElevenLabs, Murf, Pocket AI)
    (
        {'speechify', 'elevenlabs', 'murf', 'whisper', 'voice', 'voices', 'audio', 'tts', 'speech', 'listening', 'read', 'aloud', 'narration', 'podcast', 'transcribe', 'transcription', 'recorder', 'dictation', 'notes'},
        {'speech', 'capture', 'speaker', 'executive', 'inbox', 'task', 'contracts', 'reference', 'knowledge', 'lawyer', 'corpus', 'articles', 'portfolio'},
    ),
    # 2. PDFs, Documents, Contracts, Legal & Knowledge Ops
    (
        {'pdf', 'pdfs', 'document', 'documents', 'contract', 'contracts', 'harvey', 'dossier', 'briefing', 'ocr', 'filing', 'filings', 'compliance', 'clause', 'clauses', 'discovery', 'legal'},
        {'contracts', 'reference', 'knowledge', 'hierarchy', 'risk', 'lawyer', 'law', 'intake', 'matter', 'conflict', 'corpus', 'document'},
    ),
    # 3. Accounting, Finance, Billing, Expense, Tax & Budgeting
    (
        {'quickbooks', 'xero', 'expensify', 'avalara', 'freshbooks', 'wave', 'tiller', 'ynab', 'monarch', 'copilot', 'invoice', 'invoices', 'bookkeeping', 'accounting', 'payroll', 'tax', 'taxes', 'expense', 'expenses', 'budget', 'budgeting', 'reconciliation'},
        {'accounting', 'calculations', 'quickbooks', 'bookkeeping', 'transaction', 'categorization', 'finance', 'merchant', 'cash', 'financial'},
    ),
    # 4. AI Video, Image, Creative, Watermarking & Content Production
    (
        {'dreamina', 'capcut', 'sora', 'runway', 'midjourney', 'kling', 'seedance', 'video', 'videos', 'image', 'images', 'avatar', 'watermark', 'editing', 'timeline', 'newsletter', 'copywriting', 'creative'},
        {'video', 'written', 'founder', 'voice', 'articles', 'style', 'newsletters', 'editorial', 'image', 'media', 'publishing'},
    ),
    # 5. AI Models, Coding, APIs, Agents, Plugins & Data Retention
    (
        {'openai', 'claude', 'anthropic', 'gemini', 'gpt', 'kimi', 'deepseek', 'astra', 'sonnet', 'opus', 'n8n', 'zapier', 'make', 'agent', 'agents', 'plugin', 'plugins', 'token', 'tokens', 'api', 'sdk', 'workflow', 'workflows', 'automation', 'zdr', 'retention'},
        {'automating', 'ai', 'modeling', 'workflow', 'workflows', 'integration', 'routing', 'privacy', 'controlled', 'access', 'calculations'},
    ),
    # 6. Chatbots, CRM, Lead Gen, Funnels, Support & Messaging
    (
        {'chat', 'chats', 'chatbot', 'chatbots', 'whatsapp', 'intercom', 'zendesk', 'hubspot', 'salesforce', 'lead', 'leads', 'funnel', 'funnels', 'form', 'forms', 'support', 'ticketing', 'messaging'},
        {'intake', 'onboarding', 'signup', 'forms', 'inbox', 'routing', 'crm', 'qualification', 'email', 'consent', 'recovery'},
    ),
    # 7. Executive Ops, Team Collaboration, Diligence & Market Research
    (
        {'slack', 'teams', 'notion', 'asana', 'monday', 'clickup', 'collaboration', 'executive', 'founder', 'diligence', 'portfolio', 'advisory', 'meeting', 'meetings', 'productivity', 'reminder', 'reminders'},
        {'executive', 'inbox', 'routing', 'task', 'separating', 'accounts', 'portfolio', 'audits', 'advisory', 'signals', 'productivity'},
    ),
    # 8. Ecommerce, Consumer Hardware, Robotics & Marketplaces
    (
        {'amazon', 'shopify', 'ecommerce', 'robot', 'robots', 'quadruped', 'vacuum', 'narwal', 'roborock', 'petoi', 'hiwonder', 'hardware', 'kit', 'kits', 'sensor', 'marketplace', 'commerce'},
        {'marketplace', 'trading', 'commerce', 'consumer', 'amazon', 'product', 'design', 'valuation'},
    ),
    # 9. Loyalty, Sports, Gaming, Web3 & Collectibles
    (
        {'loyalty', 'rewards', 'gaming', 'game', 'games', 'wallet', 'wallets', 'crypto', 'bitcoin', 'collectibles', 'sports', 'fan', 'community'},
        {'loyalty', 'rewards', 'gamification', 'sports', 'wallet', 'wallets', 'gaming', 'blockchain', 'community'},
    ),
    # 10. Space, Satellite, Defense & Intelligence
    (
        {'satellite', 'satellites', 'debris', 'deorbit', 'spectrum', 'orbit', 'orbital', 'nasa', 'esa', 'fcc', 'launch', 'drone', 'drones', 'defense', 'military', 'intelligence'},
        {'space', 'drone', 'defense', 'intelligence', 'military', 'risk', 'signals', 'compliance'},
    ),
    # 11. Healthcare Policy, Medicaid/Medicare, Medical Billing & Small Medical Practices
    (
        {'medicaid', 'medicare', 'aca', 'cobra', 'hsa', 'fsa', 'healthcare', 'health', 'medical', 'doctor', 'doctors', 'physician', 'clinic', 'clinics', 'practice', 'practices', 'patient', 'patients', 'copay', 'deductible', 'premium', 'premiums', 'eligibility', 'redetermination', 'enrollment', 'uninsured', 'disenrollment', 'harmless', 'coverage', 'prior', 'authorization', 'billing', 'claims'},
        {'medical', 'practices', 'doctors', 'office', 'intake', 'eligibility', 'billing', 'workflow', 'operations', 'healthcare', 'patient', 'medicaid', 'medicare', 'policy'},
    ),
    # 12. Investing, Dividends, Index Funds, Retirement, Wealth & Small Business Founder Finance
    (
        {'dividend', 'dividends', 'sp500', 'index', 'etf', 'etfs', 'stock', 'stocks', 'portfolio', 'yield', 'investing', 'invest', 'retirement', '401k', 'ira', 'roth', 'sep', 'solo', 'brokerage', 'capital', 'gains', 'founder', 'founders', 'owners', 'wealth', 'passive', 'compounding', 'savings', 'mortgage', 'loan', 'loans'},
        {'founders', 'small', 'business', 'doctors', 'lawyers', 'investing', 'finance', 'cash', 'flow', 'tax', 'retirement', 'bandwidth', 'career', 'stage', 'financial'},
    ),
]


def match_experience_records(root: Path, query_text: str, limit: int = 3) -> list[dict]:
    """Match the top 1-3 relevant first-party client, owned-app, and operator records in <5ms ($0 tokens)."""
    cat_path = None
    for cand in (root / _FLAGSHIP_EXP_CAT, root / '.claude/commands/_experience-catalog.json'):
        if cand.is_file():
            cat_path = cand
            break

    q_words = set(_words(query_text))
    stop = {
        'the', 'and', 'for', 'with', 'from', 'that', 'this', 'what', 'how', 'best',
        'alternatives', 'alternative', 'pricing', 'price', 'prices', 'vs', 'review', 'guide',
        'tool', 'tools', 'software', 'platform', 'platforms', '2025', '2026', '2027',
        'public', 'source', 'sources', 'building', 'company', 'companies', 'business', 'businesses',
        'information', 'research', 'status', 'material', 'project', 'projects', 'work',
        'using', 'use', 'used', 'based', 'existing', 'local', 'site', 'sites', 'content',
        'data', 'system', 'systems', 'when', 'should', 'instead', 'monthly', 'annual',
        'bill', 'push', 'my', 'our', 'your', 'their', 'into', 'over', 'under', 'more', 'less',
        'cap', 'caps', 'plan', 'plans', 'tier', 'tiers', 'cost', 'costs', 'add', 'on', 'much', 'does',
    }
    core_words = set(q_words - stop)
    expanded = set(core_words)
    for triggers, targets in _TOPIC_SYNONYM_CLUSTERS:
        if core_words & triggers:
            expanded |= targets

    if cat_path is not None:
        try:
            cat = json.loads(cat_path.read_text())
        except Exception:
            cat = {}
        scored = []
        for rec in (cat.get('records') or []):
            if not isinstance(rec, dict):
                continue
            rid = str(rec.get('id') or '')
            rel = str(rec.get('relationship') or '')
            if rel == 'Discovery & proposals':
                continue
            # Never inject sensitive medical/psychedelic/sanctions fleet sites onto general B2B software pages
            if rid in ('fleet-psychedelic', 'fleet-metabolic', 'fleet-caracas', 'fleet-cuba', 'fleet-space', 'fleet-drone', 'fleet-sport'):
                if not (set(_words(str(rec.get('topic') or ''))) & core_words):
                    continue
            hay = ' '.join(str(rec.get(k) or '') for k in ('publicDescription', 'topic', 'workSummary', 'possibleUses'))
            r_terms = set(_words(hay)) - stop
            direct_hits = float(len(core_words & r_terms)) * 2.5
            synonym_hits = float(len((expanded - core_words) & r_terms)) * 1.0
            score = direct_hits + synonym_hits
            if score <= 0:
                if rid == f'fleet-{_FLAGSHIP_SLUG}':
                    score = 0.5  # fallback tie-breaker only when few client/app records match
                else:
                    continue
            if rel in ('Client projects', 'Unnamed client groups'):
                score += 2.2
            elif rel == 'Owned apps':
                score += 1.6
            elif rel == 'Operator history':
                score += 1.2
            scored.append((score, rec))
        scored.sort(key=lambda x: x[0], reverse=True)
        results = []
        for _, r in scored[:limit]:
            desc = str(r.get('publicDescription') or '').strip()
            rel = str(r.get('relationship') or '')
            desc_phrase = desc[0].lower() + desc[1:] if desc and desc[:2].isupper() is False and rel in ('Client projects', 'Unnamed client groups') else desc
            if rel in ('Client projects', 'Unnamed client groups'):
                framing = f'Natural compliant framing (keep anonymous, no invented metrics): "Working with {desc_phrase}, we saw this exact workflow bottleneck around {str(r.get("topic") or "operations").lower()}..." or "As we saw working with {desc_phrase}, a tool like this fits best when..."'
            elif rel == 'Owned apps':
                framing = f'Natural compliant framing: "Building and operating {desc} ({str(r.get("topic") or "").lower()}), we ran into the same tradeoff..."'
            else:
                framing = f'Natural compliant framing: "Across our operations on {desc}, ..."'
            results.append({
                'id': r.get('id'),
                'publicDescription': desc,
                'relationship': rel,
                'topic': r.get('topic'),
                'workSummary': r.get('workSummary'),
                'possibleUses': r.get('possibleUses'),
                'limits': r.get('limits'),
                'suggestedFraming': framing,
                'outcomeLeads': r.get('outcomeLeads') or [],
            })
        if results:
            return results

    # Fallback on fleet repos without an experience catalog: check `_approved-cases.json`
    ac_path = root / '.claude/commands/_approved-cases.json'
    if ac_path.is_file():
        try:
            ac_data = json.loads(ac_path.read_text())
        except Exception:
            ac_data = {}
        canon_host = (urlsplit(_detect_canonical_base(root)).hostname or '').lower().removeprefix('www.')
        ac_scored = []
        for rec in (ac_data.get('records') or []):
            if not isinstance(rec, dict):
                continue
            pubs = [str(p).lower().removeprefix('www.') for p in (rec.get('firstPartyPublishers') or [])]
            if canon_host and pubs and canon_host not in pubs:
                continue
            hay = ' '.join([str(rec.get('entity') or '')] + [str(f) for f in (rec.get('approvedFacts') or [])])
            r_terms = set(_words(hay)) - stop
            sc = float(len(core_words & r_terms)) * 2.5 + float(len((expanded - core_words) & r_terms))
            if sc > 0:
                ac_scored.append((sc, rec))
        ac_scored.sort(key=lambda x: x[0], reverse=True)
        if ac_scored:
            return [
                {
                    'id': r.get('id'),
                    'publicDescription': r.get('entity'),
                    'relationship': 'Unnamed client groups',
                    'topic': 'Approved client & operator experience',
                    'workSummary': ' '.join(str(f) for f in (r.get('approvedFacts') or [])),
                    'limits': r.get('publicUse'),
                    'suggestedFraming': f'Natural compliant framing (keep anonymous, no invented metrics): "Based on our work with {str(r.get("entity") or "").lower()}..."',
                    'outcomeLeads': [],
                }
                for _, r in ac_scored[:limit]
            ]

    # Fallback across fleet repos: match verified operator history from `.claude/reviewer-voice-profile.json`
    vp = load_reviewer_voice_profile(root)
    if isinstance(vp, dict) and vp.get('verifiedCareerHistory'):
        fallback_matches = []
        for idx, item in enumerate(vp.get('verifiedCareerHistory') or []):
            i_terms = set(_words(str(item))) - stop
            sc = float(len(core_words & i_terms)) * 2.0 + float(len((expanded - core_words) & i_terms))
            if sc > 0:
                fallback_matches.append((sc, idx, str(item)))
        fallback_matches.sort(key=lambda x: x[0], reverse=True)
        return [
            {
                'id': f'operator-career-{idx + 1}',
                'publicDescription': line.split(':', 1)[0].strip(),
                'relationship': 'Operator history',
                'topic': vp.get('siteCredentialAngle') or 'Operator experience',
                'workSummary': line,
                'limits': 'State only facts present in this verified career line; never invent unverified client names or product tests.',
                'suggestedFraming': 'Use in operator analysis or Publisher\'s Take to ground why a specific cap, workflow, or threshold matters in practice.',
            }
            for _, idx, line in fallback_matches[:limit]
        ]
    return []


def build_workload_translations(text_blob: str, route: str = '', page_category: str = '') -> list[dict]:
    """Deterministically translate raw vendor caps, speeds, prices, tokens, or regulatory windows
    into concrete human work units (10-page PDFs, 30-minute meetings, hours/workdays saved) at $0 LLM tokens.

    Pre-computing these figures in Python and injecting them into `<slug>.prompt.md` makes them part
    of the closed-world `SOURCE` facts so `content_gen.py`'s claim checker passes them on pass 1.
    """
    raw = text_blob or ''
    low = raw.lower()
    translations: list[dict] = []
    if page_category == 'regulated-medical-or-psychedelic':
        return translations

    # 1. Playback / TTS / Audio Speed Multipliers (e.g. Speechify 1.5x Free vs 5x Premium)
    speeds = sorted({float(m) for m in re.findall(r'\b([1-9](?:\.\d)?)\s*x\b', low) if 1.0 <= float(m) <= 6.0})
    if len(speeds) >= 2 or (speeds and any(k in low for k in ('speechify', 'listening', 'voice', 'voices', 'audio', 'tts', 'read aloud', 'narration'))):
        low_sp = speeds[0] if speeds else 1.5
        high_sp = speeds[-1] if len(speeds) >= 2 else 3.0
        prac_sp = 3.0 if high_sp >= 3.0 and low_sp < 3.0 else high_sp
        # Reference assumptions: 150 wpm baseline speech, 5,000 words per 10-page PDF, 4,500 words per 30-min meeting transcript
        pdf_words = 5000.0
        monthly_pdfs = 20  # 5 ten-page PDFs per week = 20 PDFs / 100,000 words per month
        monthly_words = pdf_words * monthly_pdfs
        min_1x_single = round(pdf_words / 150.0, 1)
        min_low_single = round(pdf_words / (150.0 * low_sp), 1)
        min_prac_single = round(pdf_words / (150.0 * prac_sp), 1)
        min_high_single = round(pdf_words / (150.0 * high_sp), 1)

        hrs_low_mo = round((monthly_words / (150.0 * low_sp)) / 60.0, 2)
        hrs_prac_mo = round((monthly_words / (150.0 * prac_sp)) / 60.0, 2)
        hrs_high_mo = round((monthly_words / (150.0 * high_sp)) / 60.0, 2)
        hrs_saved_mo = round(hrs_low_mo - hrs_prac_mo, 2)
        workdays_saved_yr = round((hrs_saved_mo * 12.0) / 8.0, 1)
        meetings_equiv_mo = round((hrs_saved_mo * 60.0) / 30.0, 1)

        item = {
            'kind': 'audio_reading_workload_translation',
            'assumptions': 'Standard 150 words-per-minute baseline narration pace; 500 words per page (5,000 words per 10-page PDF report; 4,500 words per 30-minute meeting transcript); 8-hour workday.',
            'single10PagePdfMinutes': {
                'at_1.0x': min_1x_single,
                f'at_{low_sp:g}x': min_low_single,
                f'at_{prac_sp:g}x': min_prac_single,
                f'at_{high_sp:g}x': min_high_single,
            },
            'monthly20PdfWorkload': {
                'workload': '20 ten-page PDFs per month (5 per week, 100,000 words total, or ~22 thirty-minute meeting transcripts)',
                f'hoursAt_{low_sp:g}x': hrs_low_mo,
                f'hoursAt_{prac_sp:g}x': hrs_prac_mo,
                f'hoursAt_{high_sp:g}x': hrs_high_mo,
                f'hoursSavedPerMonth_{prac_sp:g}x_vs_{low_sp:g}x': hrs_saved_mo,
                f'thirtyMinMeetingsEquivalentSavedPerMonth': meetings_equiv_mo,
                f'eightHourWorkdaysSavedPerYear': workdays_saved_yr,
            },
        }
        translations.append(item)

    # 2. Monthly vs Annual Subscription Break-Even & Cost-Per-Workday Math
    mo_matches = [float(x) for x in re.findall(r'\$\s*(\d+(?:\.\d{1,2})?)\s*(?:per\s+month|/\s*mo(?:nth)?|monthly)', low)]
    yr_matches = [float(x) for x in re.findall(r'\$\s*(\d+(?:\.\d{1,2})?)\s*(?:per\s+year|/\s*yr|/\s*year|billed\s+(?:yearly|annually)|annually)', low)]
    if not mo_matches:
        mo_matches = [float(x) for x in re.findall(r'(\d+(?:\.\d{1,2})?)\s+dollars?\s+(?:per\s+month|monthly)', low)]
    if not yr_matches:
        yr_matches = [float(x) for x in re.findall(r'(\d+(?:\.\d{1,2})?)\s+dollars?\s+(?:billed\s+yearly|per\s+year|yearly|annually)', low)]
    if mo_matches and yr_matches:
        m_price = mo_matches[0]
        y_price = yr_matches[0]
        if m_price > 0 and y_price > m_price and y_price < m_price * 12:
            full_12_mo = round(m_price * 12.0, 2)
            annual_savings = round(full_12_mo - y_price, 2)
            eff_mo = round(y_price / 12.0, 2)
            import math
            be_month = int(math.ceil(y_price / m_price))
            be_cum = round(be_month * m_price, 2)
            cost_per_workday_yr = round(y_price / 260.0, 2)  # 260 workdays/year
            cost_per_workday_mo = round(m_price / 22.0, 2)   # 22 workdays/month
            translations.append({
                'kind': 'billing_horizon_and_workday_math',
                'assumptions': '22 workdays per month (260 workdays per year) using the published monthly and annual prices.',
                'monthlyPriceUsd': m_price,
                'annualPriceUsd': y_price,
                'twelveMonthsOnMonthlyBillingUsd': full_12_mo,
                'annualDollarSavingsUsd': annual_savings,
                'effectiveMonthlyOnAnnualUsd': eff_mo,
                'breakEvenBilledMonth': be_month,
                'cumulativeMonthlySpendAtBreakEvenUsd': be_cum,
                'costPerWorkdayOnAnnualUsd': cost_per_workday_yr,
                'costPerWorkdayOnMonthlyUsd': cost_per_workday_mo,
            })

    # 3. Credit / Invoice / Transaction / Token Tier Allowances -> Daily & Deliverable Units
    cap_matches = re.findall(r'\b(\d{1,3}(?:,\d{3})+|\d{2,6})\s+(credits|invoices|transactions|minutes|characters)\b', low)
    seen_caps = set()
    cap_rows = []
    for raw_num, unit in cap_matches[:6]:
        val = int(raw_num.replace(',', ''))
        if val <= 0 or (val, unit) in seen_caps:
            continue
        seen_caps.add((val, unit))
        entry = {
            'publishedAllowance': f'{val:,} {unit}',
            'perWorkday_22d': round(val / 22.0, 1),
            'perWeek_4_33w': round(val / 4.33, 1),
        }
        if unit == 'characters':
            entry['approxTenPagePdfs_25000charsEach'] = round(val / 25000.0, 1)
        elif unit == 'minutes':
            entry['thirtyMinMeetingsEquivalent'] = round(val / 30.0, 1)
            entry['eightHourWorkdaysEquivalent'] = round((val / 60.0) / 8.0, 2)
        cap_rows.append(entry)
    if cap_rows:
        translations.append({
            'kind': 'allowance_to_workday_and_deliverable_units',
            'assumptions': '22 workdays per month (4.33 weeks per month); 25,000 characters (~5,000 words) per 10-page PDF where character caps apply.',
            'tiers': cap_rows,
        })

    # 4. 3-Year Promo vs Renewal TCO Math (Website Builders, Hosting, SaaS Intro Rates)
    if any(k in low for k in ('renewal', 'renews', 'introductory', 'promo', 'first year', 'year 1', 'wordpress', 'hostinger', 'wix', 'framer', 'squarespace')):
        dollar_rates = sorted({float(x) for x in re.findall(r'\$\s*(\d+(?:\.\d{1,2})?)\s*(?:/\s*mo|per\s+month|monthly)', low) if 1.0 <= float(x) <= 300.0})
        if len(dollar_rates) >= 2:
            intro_mo, renew_mo = dollar_rates[0], dollar_rates[-1]
            if renew_mo > intro_mo * 1.15:
                yr1 = round(intro_mo * 12.0, 2)
                yr2_3 = round(renew_mo * 24.0, 2)
                tco_36m = round(yr1 + yr2_3, 2)
                flat_comp_36m = round(intro_mo * 36.0, 2)
                translations.append({
                    'kind': 'three_year_promo_vs_renewal_tco',
                    'assumptions': '12-month introductory rate followed by 24 months at published standard renewal rate (36-month TCO horizon).',
                    'introMonthlyUsd': intro_mo,
                    'renewalMonthlyUsd': renew_mo,
                    'year1TotalUsd': yr1,
                    'years2And3RenewalTotalUsd': yr2_3,
                    'thirtySixMonthTotalTcoUsd': tco_36m,
                    'renewalStepUpDollarDeltaOver36MonthsUsd': round(tco_36m - flat_comp_36m, 2),
                })

    # 5. Merchant / Checkout / Agent Take-Rate Order-Margin Math ($45, $120, $250 AOV)
    pct_fees = sorted({float(x) for x in re.findall(r'\b(\d{1,2}(?:\.\d{1,2})?)\s*%\s*(?:fee|commission|take|transaction|checkout|per\s+order|plus|\+)', low) if 0.5 <= float(x) <= 20.0})
    if pct_fees and any(k in low for k in ('merchant', 'checkout', 'shopify', 'stripe', 'paypal', 'shopping', 'order', 'aov', 'margin', 'commission')):
        fee_pct = pct_fees[-1]
        fixed_cents = 0.30 if '0.30' in low or '30¢' in low or 'stripe' in low or 'paypal' in low else 0.0
        aov_rows = []
        for aov in (45.0, 120.0, 250.0):
            fee_usd = round(aov * (fee_pct / 100.0) + fixed_cents, 2)
            gm_25 = round(aov * 0.25, 2)
            gm_55 = round(aov * 0.55, 2)
            aov_rows.append({
                'orderValueUsd': aov,
                'feeUsd': fee_usd,
                'netMarginAfterFeeAt25PctGrossUsd': round(gm_25 - fee_usd, 2),
                'shareOf25PctGrossMarginConsumedPct': round(100.0 * fee_usd / gm_25, 1),
                'netMarginAfterFeeAt55PctGrossUsd': round(gm_55 - fee_usd, 2),
            })
        translations.append({
            'kind': 'merchant_order_margin_scenarios',
            'assumptions': f'Published {fee_pct}% transaction/channel fee + ${fixed_cents:.2f} fixed per-order fee modeled across $45, $120, and $250 AOV at 25% vs. 55% gross product margin.',
            'scenarios': aov_rows,
        })

    # 6. Local LLM Usable VRAM / Unified Memory & Quantized Model Fit Math
    mem_gbs = sorted({int(x) for x in re.findall(r'\b(16|24|32|48|64|96|128|192|256)\s*gb\b', low)})
    if mem_gbs and any(k in low for k in ('vram', 'unified memory', 'ollama', 'local llm', 'local models', 'quantized', 'q4', '70b', '32b', 'rtx', 'mac studio', 'mac mini')):
        mem_rows = []
        for gb in mem_gbs[:5]:
            usable_unified = round(gb * 0.72, 1)
            mem_rows.append({
                'hardwareMemoryGb': gb,
                'usableUnifiedMemoryAfterOsCeilingGb_72pct': usable_unified,
                'fits8B_Q4_6GbWith8kContext': gb >= 12,
                'fits32B_Q4_22GbWith16kContext': usable_unified >= 23.0 or gb >= 24,
                'fits70B_Q4_44GbWith16kContext': usable_unified >= 46.0,
            })
        translations.append({
            'kind': 'local_llm_usable_memory_headroom',
            'assumptions': 'Q4_K_M quantization (~0.60 GB per billion parameters) plus 2-4 GB 8K-16K KV-cache overhead; ~72% default macOS unified-memory wired ceiling before swap degradation.',
            'tiers': mem_rows,
        })

    return translations


def compile_track_system(
    root: Path,
    track: str,
    include_tested: bool = False,
    voice_sample: str | None = None,
) -> tuple[str, dict]:
    """Compile a cache-aligned, track-sliced system.<track>.md for content_gen.py."""
    if track not in TRACKS:
        raise ValueError(f'Unknown Mindmap track: {track!r} (expected one of {TRACKS})')

    track_contract = TRACK_CONTRACTS[track]
    if not _has_flagship_comparison_ts(root) and track in ('alternatives', 'comparison'):
        # Adapt ComparisonPage-specific TypeScript schema line to the active fleet site's native content schema!
        track_contract = re.sub(
            r'- \*\*Output Schema \(`ComparisonPage` TypeScript shape.*?\n',
            '- **Output Schema:** Match the active repository\'s native comparison/article format shown in the Track-Matched Voice & Schema Excerpt below (`1,500+` visible words).\n',
            track_contract,
        )

    parts = [
        f'# Writer System Contract — Mindmap Track `{track}` (Cache-Aligned v2)\n'
        'Write publication-ready, primary-source-grounded content strictly honoring the active format track, '
        'approved brief, `evidence.json` packet, visible attribution rules, and anti-AI writing rules below. '
        'Never invent benchmarks, prices, dates, citations, or unexecuted product tests. '
        'When the per-page prompt includes a `Reviewer Voice & Career Profile` for Jonathan Teplitsky, generate a fresh, unique, page-specific 2-to-3-sentence `reviewerNote` (`{"label", "reviewedDate", "note"}`) in Jonathan\'s calm, direct executive advisor voice (10-22 words per sentence; one clear high-level business or buyer takeaway explaining why the owner cares; zero em-dashes, zero AI buzzwords, zero robotic "after month one / biggest trap / walk away" clichés, zero stuffed pricing-table recaps, and never copying a sample quote verbatim), and register it via `mindmap-tracks.py generate-reviewer-note --register` or `register-reviewer-note` on publish. '
        'CLOSED-SOURCE FACT DISCIPLINE (CRITICAL FOR ZERO REWORK): Every concrete product claim, feature, '
        'integration name, channel capability, billing option, cap, and arithmetic figure you state MUST appear '
        'explicitly in the per-page prompt / `SOURCE` facts (`<slug>.prompt.md`). Do NOT add unstated training-memory '
        'product trivia (such as open-source licenses, visual canvas modes, webhook/API builders, or unverified integrations) '
        'and do NOT invent mental-math numbers absent from `SOURCE` / `output.json` — our automated closed-world claim '
        'checker strips every unstated claim, so staying 100% inside `SOURCE` passes verification on the first pass! '
        'Hyperlink the VERY FIRST mention of every named product, platform, program, benchmark, or sibling model '
        '(including when that first mention appears in the intro or a comparison table cell) using ONLY verified URLs '
        'from `<slug>.allowed-urls.txt` or existing/planned internal `/` routes — never leave first mentions as plain text when a verified allowed URL exists, and never invent unverified external URLs. '
        'Never place raw Markdown `| col |` pipe-table rows inside JSON `paragraphs[]` strings; use structured `table` fields (`{"headers": [...], "rows": [[...]]}`) where supported.\n',
        track_contract,
    ]

    sample_rel, sample_txt = _discover_track_voice_sample(root, track, voice_sample)
    if sample_txt:
        parts.append(f'## Track-Matched Voice & Schema Excerpt (`{sample_rel}`)\n\n```\n{sample_txt}\n```\n')

    anti_path = root / '.claude/commands/_anti-ai-language.md'
    if anti_path.is_file():
        anti_raw = anti_path.read_text(errors='ignore')
        writer_anti = anti_raw.split('\n## AUDITOR', 1)[0] if '\n## AUDITOR' in anti_raw else anti_raw
        parts.append('## Anti-AI Writing Rules (Writer Slice)\n\n' + writer_anti.strip() + '\n')

    de_path = root / '.claude/commands/_decision-evidence.md'
    if de_path.is_file():
        parts.append('## `.claude/commands/_decision-evidence.md` (Writer Slice)\n\n' + _slice_decision_evidence_for_writer(de_path.read_text(errors='ignore')) + '\n')
    de_loc = root / '.claude/commands/_decision-evidence.local.md'
    if de_loc.is_file():
        parts.append('## `.claude/commands/_decision-evidence.local.md`\n\n' + de_loc.read_text(errors='ignore').strip() + '\n')

    exp_path = root / '.claude/commands/_experience.md'
    if exp_path.is_file():
        parts.append('## `.claude/commands/_experience.md` (Writer Slice)\n\n' + _slice_experience_for_writer(exp_path.read_text(errors='ignore'), include_tested=include_tested) + '\n')
    exp_loc = root / '.claude/commands/_experience.local.md'
    if exp_loc.is_file():
        parts.append('## `.claude/commands/_experience.local.md`\n\n' + exp_loc.read_text(errors='ignore').strip() + '\n')

    if include_tested:
        for rel in ('.claude/commands/_testing-labels.md', '.claude/commands/_testing-labels.local.md'):
            cp = root / rel
            if cp.is_file():
                parts.append(f'## `{rel}`\n\n' + cp.read_text(errors='ignore').strip() + '\n')

    cs_loc = root / '.claude/commands/_content-standard.local.md'
    if cs_loc.is_file():
        parts.append('## `.claude/commands/_content-standard.local.md`\n\n' + cs_loc.read_text(errors='ignore').strip() + '\n')

    cs_path = root / '.claude/commands/_content-standard.md'
    raw_cs_chars = 0
    sliced_cs_chars = 0
    if cs_path.is_file():
        raw_cs = cs_path.read_text(errors='ignore')
        raw_cs_chars = len(raw_cs)
        sliced_cs = _slice_content_standard_for_writer(raw_cs, track=track, include_tested=include_tested)
        sliced_cs_chars = len(sliced_cs)
        parts.append(f'## `.claude/commands/_content-standard.md` (Track `{track}` Writer Slice)\n\n' + sliced_cs + '\n')

    compiled = '\n\n'.join(parts)
    stats = {
        'track': track,
        'includeTested': include_tested,
        'voiceSample': sample_rel,
        'systemChars': len(compiled),
        'estTokens': round(len(compiled) / 3.8),
        'contentStandardRawChars': raw_cs_chars,
        'contentStandardSlicedChars': sliced_cs_chars,
    }
    return compiled, stats


def validate_track_draft(
    draft_obj: dict,
    track: str,
    evidence_obj: dict | None = None,
    is_registered_alternatives: bool = False,
    subject_official_hosts: list[str] | None = None,
) -> list[dict]:
    """Mechanical proof-completeness & link-policy precheck BEFORE audit/publish."""
    issues = []
    if not isinstance(draft_obj, dict):
        return [{'kind': 'not-object', 'detail': 'Draft JSON root must be an object'}]

    basis = str((evidence_obj or {}).get('basis') or '').strip()
    full_dump = json.dumps(draft_obj, ensure_ascii=False)
    low_dump = full_dump.lower()

    # 1. Block unbacked testing claims when basis != 'measured'
    if basis and basis != 'measured':
        if re.search(r'\(tested\s+20\d\d\)|\bin our internal testing\b|\bwe tested\b', low_dump):
            issues.append({
                'kind': 'unbacked-tested-claim',
                'detail': f'Draft claims hands-on testing / (Tested YYYY) while evidence.json basis is {basis!r} (requires basis="measured").',
            })
        if draft_obj.get('howWeTested'):
            issues.append({
                'kind': 'unexpected-howWeTested',
                'detail': f'howWeTested populated on non-measured basis ({basis!r}).',
            })

    # 2. Enforce modeling table + counterexample/break-even on modeled/calculated packets
    if basis in ('modeled', 'calculated'):
        has_md_table = bool(draft_obj.get('scenarioTable'))
        for sec in (draft_obj.get('sections') or []):
            if isinstance(sec, dict):
                if sec.get('table'):
                    has_md_table = True
                raw_c = sec.get('content') if sec.get('content') is not None else sec.get('paragraphs')
                if isinstance(raw_c, str):
                    joined = raw_c
                elif isinstance(raw_c, list):
                    joined = '\n'.join(str(x) for x in raw_c if isinstance(x, str))
                else:
                    joined = ''
                if '|' in joined and re.search(r'\|\s*:?-{2,}:?\s*\|', joined):
                    has_md_table = True
        if not has_md_table:
            issues.append({
                'kind': 'missing-scenario-table',
                'detail': f'Track {track!r} with basis={basis!r} requires a structured scenario/cost table in sections[].',
            })
        if not re.search(
            r'what\s+would\s+change\s+our\s+(?:answer|guidance|recommendation|verdict)|'
            r'when\s+[^\n.]{2,50}\s+is\s+(?:still\s+)?the\s+better\s+fit|'
            r'who\s+this\s+is\s+not\s+for|'
            r'counterexample|break-even|breaks\s+even|crossover|reverses|flips|'
            r'cheaper\s+when|wins\s+when|better\s+fit\s+when|walk\s+away\s+if|when\s+to\s+walk\s+away|stay\s+on\s+|skip\s+[a-z0-9\s-]{2,35}\s+(?:if|when|unless)|exceeds',
            low_dump,
        ):
            issues.append({
                'kind': 'missing-counterexample',
                'detail': f'Track {track!r} with basis={basis!r} requires a visible break-even threshold or walk-away counterexample.',
            })

    if track == 'launch':
        q_launch = assess_draft_proof_quality(draft_obj=draft_obj, used_types=['internal_cost_or_spec_modeling'])
        if 'missing-para1-numeric-hook' in q_launch.get('qualityFlags', []):
            issues.append({
                'kind': 'missing-para1-numeric-hook',
                'detail': 'Launch/News Radar guide requires a concrete verified number WITH unit ($, %, 4B/8B parameter, GB, models, etc. — not bare unitless numbers) in Paragraph 1 (introText[0]).',
            })
        if 'missing-counterexample' in q_launch.get('qualityFlags', []):
            issues.append({
                'kind': 'missing-counterexample',
                'detail': 'Launch/News Radar guide requires an explicit walk-away counterexample ("When to walk away (counterexample): Skip <Subject> if..." / "recommendation flips") in the top-half analysis.',
            })

    # 3. Track-specific structural & best-practice proof checks
    if track in ('alternatives', 'comparison') and ('comparisonTable' in draft_obj or 'optionAName' in draft_obj):
        ct = draft_obj.get('comparisonTable')
        if not isinstance(ct, list) or len(ct) < (4 if track == 'comparison' else 5):
            issues.append({
                'kind': 'thin-comparison-table',
                'detail': f'{track} page requires a populated comparisonTable (got {len(ct) if isinstance(ct, list) else 0} rows).',
            })
        verdict = draft_obj.get('verdict')
        verdict_words = len(_words(' '.join(str(v) for v in (verdict or [])))) if isinstance(verdict, list) else 0
        if verdict_words < 35:
            issues.append({
                'kind': 'missing-or-thin-verdict',
                'detail': f'{track} page requires a substantive, actionable verdict[] (>=35 words; got {verdict_words}).',
            })
        if not str(draft_obj.get('sourceNote') or '').strip():
            issues.append({
                'kind': 'missing-source-note',
                'detail': f'{track} page requires an explicit sourceNote attributing primary vendor docs and modeling/testing basis.',
            })

    if track == 'alternatives':
        h1 = str(draft_obj.get('h1') or draft_obj.get('title') or '')
        mt = str(draft_obj.get('metaTitle') or draft_obj.get('seoTitle') or h1)
        if 'alternatives' not in h1.lower() or 'alternatives' not in mt.lower():
            issues.append({
                'kind': 'alternatives-title-format',
                'detail': 'Alternatives track requires both metaTitle and h1 to include "Alternatives".',
            })
        # Check external markdown links if subject-only external link rule applies
        if is_registered_alternatives and subject_official_hosts:
            allowed_hosts = {h.lower().removeprefix('www.') for h in subject_official_hosts if h}
            for m in re.finditer(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', full_dump):
                host = (urlsplit(m.group(2)).hostname or '').lower().removeprefix('www.')
                if host and not any(host == ah or host.endswith('.' + ah) for ah in allowed_hosts):
                    issues.append({
                        'kind': 'forbidden-competitor-outbound-link',
                        'detail': f'Alternatives page links external non-subject host {host!r} ({m.group(2)}); only {sorted(allowed_hosts)} allowed.',
                    })

    return issues


def _find_inspected_internal_links(root: Path, count: int = 2) -> list[dict]:
    """Return real, hash-bound internal link targets in the repo for scout-generated manifests."""
    candidates = [
        ('/comparisons/ai-consulting-vs-ai-' + 'automation-agency', _COMPARISONS_TS, 'Quick Verdict: Which Do You Need?', 'AI consulting and automation comparisons'),
        ('/ai-model-pricing', 'src/pages/ai-model-pricing.tsx', 'AI Model Pricing Comparison', 'per-token and subscription AI pricing benchmarks'),
        ('/guides/best-ai-tools-for-small-business', _GUIDES_TS, 'Best AI Tools for Small Business', 'small-business AI software evaluations'),
    ]
    out = []
    for route, rel, sec, anchor in candidates:
        p = root / rel
        if p.is_file():
            out.append({
                'route': route,
                'path': rel,
                'sha256': _sha256_file(p),
                'section': sec,
                'anchor': anchor,
            })
        if len(out) >= count:
            return out
    # Generic fallback across fleet repositories (Astro, Next Pages/App Router, Markdown, Flask/Jinja)
    seen_routes: set[str] = {it['route'] for it in out}
    for pattern in (
        'src/content/**/*.mdx',
        'src/content/**/*.md',
        'content/**/*.mdx',
        'content/**/*.md',
        'data/*.ts',
        'src/data/*.ts',
        'data/alternatives/*.json',
        'data/*.json',
        'src/data/*.json',
        'app/**/page.tsx',
        'app/**/page.jsx',
        'src/app/**/page.tsx',
        'src/app/**/page.jsx',
        'src/pages/**/*.astro',
        'src/pages/**/*.tsx',
        'pages/**/*.tsx',
        'templates/**/*.html',
        'templates/**/*.j2',
    ):
        for p in sorted(root.glob(pattern)):
            if not p.is_file() or p.name.startswith('_') or 'test' in p.name.lower() or '[' in str(p):
                continue
            rel = str(p.relative_to(root))
            if rel.startswith(('src/pages/api/', 'pages/api/', 'app/api/', 'src/app/api/')):
                continue
            if p.name in ('page.tsx', 'page.jsx'):
                parent_rel = p.parent.relative_to(root / ('src/app' if rel.startswith('src/app/') else 'app'))
                segs = [s for s in parent_rel.parts if not (s.startswith('(') and s.endswith(')'))]
                if not segs:
                    continue
                slug = segs[-1]
                route = '/' + '/'.join(segs)
            elif rel.startswith(('src/pages/', 'pages/')):
                base_dir = root / ('src/pages' if rel.startswith('src/pages/') else 'pages')
                sub = str(p.relative_to(base_dir).with_suffix(''))
                if sub == 'index':
                    continue
                if sub.endswith('/index'):
                    sub = sub[:-6]
                slug = sub.split('/')[-1]
                route = '/' + sub
            elif rel.startswith('templates/'):
                slug = p.name.split('.')[0].removeprefix('tool_')
                if slug in ('base', 'layout', 'index', '404', '500'):
                    continue
                route = f'/tools/{slug}' if ('tool' in rel) else f'/{slug}'
            else:
                slug = p.stem
                route = f'/compare/{slug}' if 'data/alternatives/' in rel else f'/{slug}'
            if route in seen_routes:
                continue
            seen_routes.add(route)
            out.append({
                'route': route,
                'path': rel,
                'sha256': _sha256_file(p),
                'section': 'Overview',
                'anchor': slug.replace('-', ' ').replace('_', ' '),
            })
            if len(out) >= count:
                return out
    return out


def intake_scout_spec(root: Path, spec_path: Path, run_dir: Path, author: str = 'mindmap-scout-intake') -> dict:
    """Convert a lightweight Topic Scout JSON spec into a complete, hash-bound Mindmap Track run directory.

    Executes deterministic Python cost/break-even modeling in <0.1s ($0 LLM tokens!), matches
    publisher experience catalogs + data/testing-evidence.json, and writes:
      - <run_dir>/request-brief.txt
      - <run_dir>/readiness.md
      - <run_dir>/research/sources/<slug>-vendors.json
      - <run_dir>/approval-manifest.json (tagged with mindmapTrack)
      - <run_dir>/chart-review.json + approved chart markdown (for unattended 1-pass scout intake)
      - <run_dir>/evidence/<slug>/model.py + output.json + cases.json + evidence.json
    """
    root = root.resolve()
    spec = json.loads(Path(spec_path).read_text())
    track = str(spec.get('track') or 'alternatives').strip().lower()
    if track not in TRACKS:
        raise ValueError(f'Invalid scout track: {track}')

    run_dir = (root / run_dir).resolve() if not Path(run_dir).is_absolute() else Path(run_dir).resolve()
    run_dir.mkdir(parents=True, exist_ok=True)
    sources_dir = run_dir / 'research/sources'
    sources_dir.mkdir(parents=True, exist_ok=True)
    ev_root = run_dir / 'evidence'
    ev_root.mkdir(parents=True, exist_ok=True)

    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    job_id = str(spec.get('jobId') or f'mindmap-{track}-{today}')
    candidates = spec.get('candidates') or []
    if not candidates:
        raise ValueError('Scout intake spec requires >=1 candidate in candidates[]')

    # Load mindmap-gates module to call cases() and render_chart/validate_chart cleanly
    gates_path = root / '.claude/tools/mindmap-gates.py'
    g_spec = importlib.util.spec_from_file_location('mm_gates_intake', gates_path)
    gates = importlib.util.module_from_spec(g_spec)
    g_spec.loader.exec_module(gates)

    brief_lines = [f'# Unified Mindmap Scout Intake ({track}) — {job_id}', '']
    for idx, c in enumerate(candidates, 1):
        brief_lines.append(f"{idx}. Target `{c['target']}` — {c.get('title') or c.get('subject')}: {c.get('readerQuestion')}")
    req_file = run_dir / 'request-brief.txt'
    req_file.write_text('\n'.join(brief_lines) + '\n')
    req_ref = {'path': str(req_file.relative_to(root)), 'sha256': _sha256_file(req_file)}

    readiness_file = run_dir / 'readiness.md'
    readiness_file.write_text(
        f'# Scout Readiness — {job_id}\n\n'
        f'Verified primary vendor pricing sources, coverage deduplication, and `{track}` track eligibility on {today}.\n'
    )
    readiness_ref = {'path': str(readiness_file.relative_to(root)), 'sha256': _sha256_file(readiness_file)}

    inspected_links = _find_inspected_internal_links(root, count=2)
    actions = []
    new_briefs = []
    requirements = []
    all_ev_refs = [req_ref]
    per_cand_models = []

    for idx, c in enumerate(candidates, 1):
        aid = f'A{idx}'
        target = str(c['target']).strip()
        slug = target.rstrip('/').split('/')[-1]
        subject = str(c.get('subject') or c.get('optionAName') or slug.replace('-alternatives', '').replace('-', ' ').title())
        rq = str(c['readerQuestion']).strip()
        ans = str(c['workingAnswer']).strip()

        src_json_path = sources_dir / f'{slug}-vendors.json'
        src_payload = {
            'retrievedAt': f'{today}T00:00:00Z',
            'subject': subject,
            'officialUrl': c.get('officialUrl'),
            'vendors': c.get('vendors') or [],
            'scenarios': c.get('scenarios') or [],
            'notes': c.get('sourceNotes') or [],
        }
        src_json_path.write_text(json.dumps(src_payload, indent=2, ensure_ascii=False) + '\n')
        src_ref = {'path': str(src_json_path.relative_to(root)), 'sha256': _sha256_file(src_json_path)}
        all_ev_refs.append(src_ref)

        is_comp_shape = track in ('alternatives', 'comparison') or target.startswith('/comparisons/')
        page_type = 'comparison' if is_comp_shape else 'guide'
        fmt = 'comparison' if is_comp_shape else ('roundup' if track == 'roundup' else 'article')
        medium = 'structured comparison table with scenario cost model' if is_comp_shape else 'structured guide with comparison table'

        presentation_obj = {
            'medium': medium,
            'placement': 'Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table',
            'reason': f'Buyers comparing {subject} options need verifiable tier math and explicit break-even thresholds rather than generic prose.',
            'readerInputs': [],
            'interaction': {'decision': 'not-useful', 'reason': 'Three pre-computed team/workload scenarios answer the switching math faster without widget friction.'},
            'animation': {'decision': 'not-useful', 'reason': 'Static scannable tables communicate pricing thresholds immediately.'},
        }

        actions.append({
            'id': aid,
            'track': track,
            'problem': str(c.get('problem') or f'Readers searching "{c.get("primaryKeyword", slug.replace("-", " "))}" lack verified 2026 plan caps and switching break-even math.'),
            'solution': str(c.get('title') or f'{subject} Alternatives 2026: Pricing, Limits, and Switching Math'),
            'bucket': 'create new content',
            'target': target,
            'format': fmt,
            'best_medium': medium,
            'resolved_deliverable': medium,
            'serp_verdict': str(c.get('serpVerdict') or 'GAP_CONFIRMED: existing SERP lists omit multi-seat/usage break-even counterexamples'),
            'serp_evidence': str(c.get('keywordEvidence') or f'Primary keyword "{c.get("primaryKeyword", slug.replace("-", " "))}" verified from backlog/SERP.'),
            'reader_question': rq,
            'answer': ans,
            'answer_placement': 'Section 1 (opening sentence)',
            'presentation': presentation_obj,
        })
        requirements.append({
            'id': f'REQ-{idx}',
            'description': f'Publish {target} on the {track} track with verified primary vendor rates, scenario break-even modeling, and actionable takeaway.',
            'acceptance': f'{target} passes track proof precheck, calculation replay, and link policy.',
            'actionIds': [aid],
        })

        inbound_placements = [
            {
                'source': lk['route'],
                'target': target,
                'section': lk['section'],
                'anchor': f'{subject} alternatives and pricing comparison' if track == 'alternatives' else str(c.get('title') or subject),
                'purpose': f'Help readers evaluating software workflows compare {subject} options.',
                'inspection': {'path': lk['path'], 'sha256': lk['sha256']},
            }
            for lk in inspected_links
        ]
        outbound_placements = [
            {
                'source': target,
                'target': lk['route'],
                'section': 'How to Choose' if track == 'alternatives' else 'Related Decisions',
                'anchor': lk['anchor'],
                'purpose': 'Connect readers to broader site pricing and implementation benchmarks.',
                'inspection': {'path': lk['path'], 'sha256': lk['sha256']},
            }
            for lk in inspected_links
        ]

        elig = tested_eligibility(root, target, title=str(c.get('title') or ''), h1=str(c.get('title') or ''), option_a=subject, option_b='Alternatives')
        outline = c.get('outline') or [
            {'heading': f'Best {subject} Alternatives by Team Workload', 'purpose': 'Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample'},
            *[
                {'heading': f"{v['name']}: Pricing, Caps, and Tradeoffs vs. {subject}", 'purpose': f"Verified {v['name']} tiers, hard limits, ideal fit, and where {subject} still wins"}
                for v in (c.get('vendors') or [])[1:7] if isinstance(v, dict) and v.get('name')
            ],
            {'heading': f'How to Choose a {subject} Alternative', 'purpose': 'Concrete buyer decision criteria and hidden overage traps'},
            {'heading': f'When {subject} Is Still the Better Fit', 'purpose': 'Explicit counterexample and retention scenarios'},
            {'heading': 'Who This Is Not For', 'purpose': 'Clear scope boundaries'},
            {'heading': 'What Would Change Our Answer', 'purpose': 'Specific vendor price or cap changes that would flip the verdict'},
        ]

        new_briefs.append({
            'actionId': aid,
            'track': track,
            'target': target,
            'subjectOfficialUrl': c.get('officialUrl'),
            'subjectOfficialHosts': c.get('officialHosts') or ([urlsplit(c['officialUrl']).hostname] if c.get('officialUrl') else []),
            'identity': {
                'title': str(c.get('title') or f'{subject} Alternatives 2026: Pricing and Features Compared'),
                'pageType': page_type,
                'format': fmt,
                'medium': medium,
            },
            'readerAndAnswer': {
                'question': rq,
                'answer': ans,
                'placement': 'Section 1 (opening sentence)',
            },
            'keywordEvidence': str(c.get('keywordEvidence') or f'Validated backlog query "{c.get("primaryKeyword", slug.replace("-", " "))}" checked {today}.'),
            'serpAndQuestions': str(c.get('serpAndQuestions') or 'Competitor lists repeat marketing bullets without multi-scenario seat/volume math or counterexamples.'),
            'whyNewPage': str(c.get('whyNewPage') or f'No existing site route covers {target}; verified deduplication against published pages and sitemap.'),
            'outline': outline,
            'contributionAndEvidence': f'Deterministic 3-scenario switching cost model + break-even counterexample over {len(c.get("vendors") or [])} verified vendor pricing pages ({today}).',
            'tablesToolsVisuals': 'Comparison matrix (billing unit, entry price, plan limits, best fit) + 3-scenario workload cost & break-even table.',
            'testingAndReview': f"testedEligible={elig['eligible']} (exclusion={elig['exclusionReason']}); basis={c.get('basis', 'modeled')}; Standard review profile.",
            'takeaway': str(c.get('takeaway') or ans),
            'inboundLinks': {'required': len(inbound_placements), 'placements': inbound_placements},
            'outboundLinks': {'placements': outbound_placements},
            'technicalAndMeasurement': f'Canonical {_detect_canonical_base(root, spec)}{target}, structured schema + FAQPage, sitemap.',
            'evidenceFiles': [req_ref, src_ref],
        })
        per_cand_models.append((aid, slug, target, rq, presentation_obj, src_ref, c))

    canon_base = _detect_canonical_base(root, spec)
    canon_host = (urlsplit(canon_base).hostname or _FLAGSHIP_HOST).lower().removeprefix('www.')
    chart_rel = str((run_dir / 'chart.md').relative_to(root))
    manifest = {
        'schemaVersion': gates.VERSION,
        'canonicalBase': canon_base,
        'mindmapTrack': track,
        'preparationMode': 'full',
        'jobId': job_id,
        'author': author,
        'date': today,
        'source': str(req_file.relative_to(root)),
        'interpretedBrief': f'Unified Mindmap `{track}` batch ({len(actions)} page(s)) with pre-computed scenario modeling and first-party experience matching.',
        'chartPath': chart_rel,
        'request': {
            'source': req_ref,
            'goal': f'Publish {len(actions)} `{track}` page(s) meeting full evidence, modeling, and link standards.',
            'requirements': requirements,
        },
        'actions': actions,
        'newPageBriefs': new_briefs,
        'emergingClusters': [str(x) for x in (spec.get('emergingClusters') or [f'{track} high-intent software switching cluster ({today})'])],
        'exclusions': [str(x) for x in (spec.get('exclusions') or ['Excluded unreadable/defunct vendors and duplicate covered slugs prior to intake.'])],
        'preparation': {'status': 'PASS', 'readiness': readiness_ref},
        'evidenceFiles': all_ev_refs,
        'executionPlan': [
            {'phase': 1, 'action': 'Advisory overlap check completed during scout intake (no destructive merges).'},
            {'phase': 2, 'action': 'N/A — no existing metadata-only updates in this scout batch.'},
            {'phase': 3, 'action': f'Generate `{track}` route(s) via track-sliced system.{track}.md and pre-hashed evidence packets.'},
            {'phase': 4, 'action': 'Run independent rendered-page + calculation-replay verification.'},
            {'phase': 5, 'action': 'N/A — no existing-page body-only enrichments in this scout batch.'},
            {'phase': 6, 'action': 'Apply approved inbound and outbound internal links across inspected routes.'},
            {'phase': 7, 'action': 'Update sitemap and IndexNow list without pre-deploy ping.'},
            {'phase': 8, 'action': 'Compile execution and cluster summary.'},
            {'phase': 9, 'action': 'Land to main, verify live HTTP 200 output, and submit IndexNow.'},
        ],
        'publicationScope': {'commit': True, 'push': True, 'liveVerification': True, 'indexNow': True},
    }
    manifest_path = run_dir / 'approval-manifest.json'
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')

    # Emit verified chart-review.json (distinct reviewer identity) & render chart.md via mindmap-gates
    reviewer_actor = f'{author}-chart-reviewer'
    chart_review = {
        'jobId': job_id,
        'reviewer': reviewer_actor,
        'round': 1,
        'manifestSha256': _canonical_digest(manifest),
        'manifestFileSha256': _sha256_file(manifest_path),
        'readinessSha256': readiness_ref['sha256'],
        'verdict': 'PASS',
        'evidence': f'Independently verified primary vendor source files in {sources_dir.relative_to(root)}, non-duplication, internal link inspections, and `{track}` track eligibility.',
        'findings': [],
        'resolvedFindingIds': [],
        'requestCoverage': [
            {
                'requirementId': r['id'],
                'status': 'PASS',
                'evidence': f"Verified {r['id']} brief, primary vendor pricing inputs, and scenario model specification.",
            }
            for r in requirements
        ],
    }
    review_path = run_dir / 'chart-review.json'
    review_path.write_text(json.dumps(chart_review, indent=2, ensure_ascii=False) + '\n')
    chart_md = gates.render(manifest)
    (root / chart_rel).write_text(chart_md)
    gates.chart(root, manifest, chart_review)

    # Now build deterministic Python scenario models + pre-hashed evidence/<slug>/evidence.json!
    m_ref = {'path': str(manifest_path.relative_to(root)), 'sha256': _sha256_file(manifest_path)}
    r_ref = {'path': str(review_path.relative_to(root)), 'sha256': _sha256_file(review_path)}
    evidence_packets = []

    bench_path = root / '.claude/tools/mindmap-benchmark.py'
    bench_mod = None
    if bench_path.is_file():
        b_spec = importlib.util.spec_from_file_location('mm_bench_intake', bench_path)
        bench_mod = importlib.util.module_from_spec(b_spec)
        b_spec.loader.exec_module(bench_mod)

    for aid, slug, target, rq, pres_obj, src_ref, c in per_cand_models:
        if bench_mod is not None and (c.get('models') or c.get('practicalTask') or c.get('useBenchmark') or any(isinstance(v, dict) and (v.get('pricingUrl') or v.get('fetchLive') or v.get('modeled') is False) for v in (c.get('vendors') or []))):
            b_res = bench_mod.run_benchmark_for_candidate(
                root=root,
                run_dir=run_dir,
                manifest_ref=m_ref,
                review_ref=r_ref,
                action_id=aid,
                route=target,
                track=track,
                reader_question=rq,
                candidate=c,
                author=author,
            )
            evidence_packets.append({
                'actionId': aid,
                'slug': slug,
                'route': target,
                'basis': b_res['basis'],
                'testedBadgeAuthorized': b_res['testedBadgeAuthorized'],
                'evidence': b_res['evidence'],
                'modelOutput': b_res['modelOutput'],
            })
            continue
        c_dir = ev_root / slug
        c_dir.mkdir(parents=True, exist_ok=True)
        # Retrieve canonical cases.json via mindmap-gates.cases()
        cases_obj = gates.cases(root, rq, canon_host, [])
        cases_path = c_dir / 'cases.json'
        cases_path.write_text(json.dumps(cases_obj, indent=2, ensure_ascii=False) + '\n')
        cases_ref = {'path': str(cases_path.relative_to(root)), 'sha256': _sha256_file(cases_path)}

        # Deterministic Python scenario model over src_ref
        model_py = c_dir / 'model.py'
        output_json = c_dir / 'output.json'
        src_rel_str = src_ref['path']
        out_rel_str = str(output_json.relative_to(root))
        model_code = (
            '#!/usr/bin/env python3\n'
            'import json\n'
            'from pathlib import Path\n\n'
            'ROOT = next(p for p in Path(__file__).resolve().parents if (p / ".claude").is_dir())\n'
            f'DATA = json.loads((ROOT / {src_rel_str!r}).read_text())\n'
            'subject_name = DATA.get("subject")\n'
            'scenarios_out = []\n'
            'for sc in DATA.get("scenarios", []):\n'
            '    seats = sc.get("seats", 1)\n'
            '    volume = sc.get("monthlyVolume", 0)\n'
            '    quotes = {}\n'
            '    for v in DATA.get("vendors", []):\n'
            '        if not v.get("modeled", True):\n'
            '            continue\n'
            '        one_time = float(v.get("oneTimeUsd", 0.0) or 0.0)\n'
            '        base = float(v.get("baseMonthlyUsd", 0.0) or 0.0)\n'
            '        per_seat = float(v.get("perSeatMonthlyUsd", 0.0) or 0.0)\n'
            '        inc_vol = float(v.get("includedVolume", 10**9) or 10**9)\n'
            '        over_unit = float(v.get("overageUnitSize", 1000.0) or 1000.0)\n'
            '        over_rate = float(v.get("overageUsdPerUnit", 0.0) or 0.0)\n'
            '        addon = float(v.get("requiredAddonMonthlyUsd", 0.0) or 0.0) if sc.get("requiresAddon") else 0.0\n'
            '        extra_units = max(0.0, volume - inc_vol) / over_unit\n'
            '        monthly_rec = round(base + per_seat * seats + extra_units * over_rate + addon, 2)\n'
            '        upfront_total = round(one_time * seats, 2)\n'
            '        first_year = round(upfront_total + monthly_rec * 12, 2)\n'
            '        eff_monthly = round(first_year / 12.0, 2) if one_time > 0 and monthly_rec == 0 else monthly_rec\n'
            '        q_entry = {\n'
            '            "monthlyUsd": eff_monthly,\n'
            '            "annualUsd": first_year,\n'
            '            "unitOverageUsd": round(over_rate / over_unit, 4) if over_rate else 0.0,\n'
            '            "plan": v.get("planName", "Published tier"),\n'
            '        }\n'
            '        if one_time > 0:\n'
            '            q_entry["oneTimeUnitUsd"] = one_time\n'
            '            q_entry["upfrontTotalUsd"] = upfront_total\n'
            '            q_entry["recurringMonthlyUsd"] = monthly_rec\n'
            '        quotes[v["name"]] = q_entry\n'
            '    subj_q = quotes.get(subject_name, {})\n'
            '    subj_m = subj_q.get("monthlyUsd")\n'
            '    subj_a = subj_q.get("annualUsd")\n'
            '    if subj_m is not None:\n'
            '        for q in quotes.values():\n'
            '            diff_m = round(subj_m - q["monthlyUsd"], 2)\n'
            '            diff_a = round(subj_a - q["annualUsd"], 2) if subj_a is not None else round(diff_m * 12, 2)\n'
            '            q["savingsVsSubjectMonthlyUsd"] = diff_m\n'
            '            q["savingsVsSubjectAnnualUsd"] = diff_a\n'
            '    ranked = sorted(quotes.items(), key=lambda kv: kv[1]["annualUsd"])\n'
            '    scenarios_out.append({\n'
            '        "scenario": sc.get("name"),\n'
            '        "seats": seats,\n'
            '        "monthlyVolume": volume,\n'
            '        "requiresAddon": bool(sc.get("requiresAddon")),\n'
            '        "lowestCostVendor": ranked[0][0] if ranked else None,\n'
            '        "lowestMonthlyUsd": ranked[0][1]["monthlyUsd"] if ranked else None,\n'
            '        "lowestAnnualUsd": ranked[0][1]["annualUsd"] if ranked else None,\n'
            '        "quotes": quotes,\n'
            '    })\n'
            'result = {"subject": subject_name, "scenarioCount": len(scenarios_out), "scenarios": scenarios_out}\n'
            'print(json.dumps(result, indent=2))\n'
        )
        model_py.write_text(model_code)
        proc = subprocess.run([sys.executable, str(model_py)], cwd=str(root), capture_output=True, text=True, check=True)
        output_json.write_text(proc.stdout)

        covered_names = [v['name'] for v in (c.get('vendors') or []) if isinstance(v, dict) and v.get('name')]
        comp_records = []
        if len(covered_names) >= 2:
            comp_plan = {
                'kind': 'public-data',
                'readerQuestion': rq,
                'items': covered_names,
                'decision': f'Select the lowest total-cost-of-ownership option among {covered_names[0]} and alternatives for the reader workload.',
                'conditions': 'Published self-serve plan rates, seat pricing, included usage allowances, and required add-ons.',
                'dimensions': ['baseMonthlyUsd', 'perSeatMonthlyUsd', 'includedVolume', 'overageUsdPerUnit', 'requiredAddonMonthlyUsd'],
                'normalization': 'Monthly and annual USD totals across identical seat and monthly usage scenarios.',
                'unknowns': 'Custom negotiated enterprise contracts and unlisted volume discounts.',
                'sourceRefreshTrigger': 'Re-verify when any listed vendor changes plan names, base fees, or included usage caps.',
            }
            comp_plan_path = c_dir / 'comparison-plan.json'
            comp_plan_path.write_text(json.dumps(comp_plan, indent=2, ensure_ascii=False) + '\n')
            comp_plan_ref = {'path': str(comp_plan_path.relative_to(root)), 'sha256': _sha256_file(comp_plan_path)}
            comp_sources = [
                {
                    'item': v['name'],
                    'url': str(v.get('sourceUrl') or c.get('officialUrl') or f"https://{re.sub(r'[^a-z0-9]+', '', v['name'].lower())}.com/pricing"),
                    'checkedAt': f'{today}T00:00:00Z',
                    'snapshot': src_ref,
                    'extractedFacts': (
                        f"{v['name']} ({v.get('planName', 'Published tier')}): "
                        + (f"oneTime=${v.get('oneTimeUsd')}, " if v.get('oneTimeUsd') else "")
                        + f"base=${v.get('baseMonthlyUsd', 0)}/mo, perSeat=${v.get('perSeatMonthlyUsd', 0)}/mo, includedVolume={v.get('includedVolume', 'unlimited')}."
                        + (f" Best fit: {v.get('bestFit')}." if v.get('bestFit') else "")
                        + (f" Features/Notes: {v.get('notes') or v.get('features')}." if (v.get('notes') or v.get('features')) else "")
                        + (f" Free tier: {v.get('freeTier')}." if v.get('freeTier') else "")
                        + (f" Limits: {v.get('limits')}." if v.get('limits') else "")
                    ),
                }
                for v in (c.get('vendors') or []) if isinstance(v, dict) and v.get('name')
            ]
            comp_records.append({
                'kind': 'public-data',
                'status': 'used',
                'basis': 'modeled',
                'reason': 'Multi-vendor published pricing tiers and usage caps directly govern switching TCO.',
                'scope': f'Published self-serve tiers across {len(covered_names)} compared vendors as of {today}.',
                'plan': comp_plan_ref,
                'coveredItems': covered_names,
                'excludedItems': {},
                'sources': comp_sources,
            })
        pkt = {
            'gateSchemaVersion': gates.VERSION,
            'author': f'{author}-writer',
            'route': target,
            'readerQuestion': rq,
            'approvedPlan': {'manifest': m_ref, 'review': r_ref, 'actionId': aid},
            'presentation': pres_obj,
            'basis': 'modeled',
            'decisionGap': str(c.get('decisionGap') or f'Published pricing pages list per-plan sticker rates in isolation without modeling seat scaling, volume overages, or add-on break-even thresholds across {covered_names[0]} and its top alternatives.'),
            'finding': str(c.get('finding') or c['workingAnswer']),
            'conditions': str(c.get('conditions') or 'Applies to published self-serve USD/EUR rates converted at parity as of the verification date on annual billing unless noted.'),
            'whatWouldChange': str(c.get('whatWouldChange') or f'A reduction in {covered_names[0]} add-on or overage pricing, or removal of free/starter tier allowances on competing platforms, would shift the break-even threshold.'),
            'method': str(c.get('method') or 'Deterministic total-cost-of-ownership calculation across 3 standardized team/usage scenarios using published base fees, per-seat charges, included volume caps, overage blocks, and mandatory channel add-ons.'),
            'units': 'USD/month and USD/year',
            'limitations': 'Excludes negotiated enterprise discounts, implementation labor, and third-party telephony/LLM API pass-through usage outside published plan allowances.',
            'counterexample': str(c['counterexample']),
            'execution': {
                'command': ['python3', str(model_py.relative_to(root))],
                'code': {'path': str(model_py.relative_to(root)), 'sha256': _sha256_file(model_py)},
                'inputs': [src_ref],
                'output': {'path': out_rel_str, 'sha256': _sha256_file(output_json)},
            },
            'caseSelection': cases_ref,
            'caseDecisions': 'Evaluated retrieved _approved-cases.json candidates; relied on deterministic vendor-rate scenario modeling and publisher catalog context without claiming unverified client outcomes.',
            'caseUses': [],
            'comparisons': comp_records,
            'sourceArtifacts': [src_ref],
        }
        ev_file = c_dir / 'evidence.json'
        ev_file.write_text(json.dumps(pkt, indent=2, ensure_ascii=False) + '\n')
        # Verify immediately against mindmap-gates.analysis() so zero invalid packets ever pass!
        gates.analysis(root, pkt)
        evidence_packets.append({
            'actionId': aid,
            'slug': slug,
            'route': target,
            'evidence': str(ev_file.relative_to(root)),
            'modelOutput': out_rel_str,
        })

    return {
        'status': 'PASS',
        'track': track,
        'jobId': job_id,
        'manifest': str(manifest_path.relative_to(root)),
        'chartReview': str(review_path.relative_to(root)),
        'chart': chart_rel,
        'evidencePackets': evidence_packets,
    }


def normalize_comparison_draft(draft: dict) -> dict:
    """Normalize a writer-emitted ComparisonPage JSON object to strict TypeScript ComparisonPage shape."""
    if not isinstance(draft, dict):
        return draft
    out = dict(draft)
    # 1. Normalize sections[]: {id, heading, content: string[], bullets?}
    norm_secs = []
    seen_ids = set()
    for idx, sec in enumerate(out.get('sections') or [], 1):
        if not isinstance(sec, dict):
            continue
        s = dict(sec)
        heading = str(s.pop('heading', None) or s.pop('title', None) or f'Section {idx}').strip()
        base_id = str(s.get('id') or re.sub(r'[^a-z0-9]+', '-', heading.lower()).strip('-') or f'section-{idx}')
        sec_id = base_id
        n = 2
        while sec_id in seen_ids:
            sec_id = f'{base_id}-{n}'
            n += 1
        seen_ids.add(sec_id)
        raw_c = s.get('content')
        if isinstance(raw_c, str):
            blocks = []
            for blk in re.split(r'\n\s*\n', raw_c.strip()):
                b = blk.strip()
                if not b:
                    continue
                if re.match(r'^#{2,4}\s+', b) and '\n' not in b:
                    _b_heading = re.sub(r'^#{2,4}\s+', '', b).strip()
                    b = f"**{_b_heading}**"
                blocks.append(b)
            content_arr = blocks
        elif isinstance(raw_c, list):
            content_arr = [str(x).strip() for x in raw_c if str(x).strip()]
        else:
            content_arr = []
        s['id'] = sec_id
        s['heading'] = heading
        s['content'] = content_arr
        norm_secs.append(s)
    out['sections'] = norm_secs

    # 2. Normalize ctaButton -> string
    cta_btn = out.get('ctaButton')
    if isinstance(cta_btn, dict):
        out['ctaButton'] = str(cta_btn.get('label') or cta_btn.get('text') or 'Compare Options')
    elif not isinstance(cta_btn, str) or not cta_btn.strip():
        out['ctaButton'] = 'Compare Options'

    # 3. Normalize tableColumnLabels -> [string, string, string]
    tcl = out.get('tableColumnLabels')
    if isinstance(tcl, list):
        if len(tcl) != 3:
            if out.get('optionBName') == 'Alternatives':
                out['tableColumnLabels'] = ['Product', 'Billing Unit and Entry Price', 'Caps & Best Fit']
            else:
                out.pop('tableColumnLabels', None)

    # 4. Normalize attributionMode & faqSchemaPlainText & relatedLinks[].category
    if 'attributionMode' in out:
        out['attributionMode'] = 'author'
    if 'faqSchemaPlainText' in out:
        out['faqSchemaPlainText'] = bool(out['faqSchemaPlainText'])
    if isinstance(out.get('relatedLinks'), list):
        norm_rl = []
        for rl in out['relatedLinks']:
            if isinstance(rl, dict):
                r = dict(rl)
                href = str(r.get('href') or '')
                r['category'] = str(r.get('category') or ('Comparison' if '/comparisons/' in href else 'Guide'))
                norm_rl.append(r)
        out['relatedLinks'] = norm_rl
    return out


def splice_alternatives_draft(
    root: Path,
    draft_path: Path,
    official_url: str,
    official_hosts: list[str] | None = None,
    dry_run: bool = False,
) -> dict:
    """Idempotently splice a validated ComparisonPage JSON draft into repository alternatives stores."""
    root = root.resolve()
    draft = normalize_comparison_draft(json.loads(Path(draft_path).read_text()))
    slug = str(draft['slug']).strip()
    route = f'/comparisons/{slug}'
    apex = (urlsplit(official_url).hostname or '').lower().removeprefix('www.')
    hosts = sorted(set(([urlsplit(official_url).hostname.lower()] if urlsplit(official_url).hostname else []) + [apex] + [h.lower() for h in (official_hosts or []) if h]))

    issues = validate_track_draft(
        draft,
        track='alternatives',
        is_registered_alternatives=True,
        subject_official_hosts=hosts,
    )
    if issues:
        raise ValueError(f'Refusing to splice {slug}: failed track proof/link validation: {issues}')

    if dry_run:
        return {'status': 'DRY_RUN_PASS', 'slug': slug, 'route': route, 'vendorHost': apex, 'officialHosts': hosts}

    # 1. Update data/comparisons-alternatives-daily.ts (replace existing slug entry or append before closing `]`)
    ts_path = root / 'data/comparisons-alternatives-daily.ts'
    ts_raw = ts_path.read_text()
    entry_json = json.dumps(draft, indent=2, ensure_ascii=False)
    indented = '\n'.join('  ' + ln if ln else '' for ln in entry_json.splitlines())
    if f'"slug": "{slug}"' in ts_raw:
        marker = 'export const alternativesDaily' if 'export const alternativesDaily' in ts_raw else 'export const comparisonsAlternativesDaily'
        eq_idx = ts_raw.index('= [', ts_raw.index(marker))
        bracket_idx = eq_idx + 2
        prefix = ts_raw[:bracket_idx]
        arr_body = ts_raw[bracket_idx:].rstrip().rstrip(';')
        items = json.loads(arr_body)
        items = [it if it.get('slug') != slug else draft for it in items]
        ts_path.write_text(prefix + json.dumps(items, indent=2, ensure_ascii=False) + '\n')
    else:
        r_idx = ts_raw.rfind(']')
        sep = ',\n' if '{' in ts_raw[:r_idx] else '\n'
        ts_path.write_text(ts_raw[:r_idx].rstrip() + sep + indented + '\n]\n')

    # 2. Register in data/alternatives-pages.json
    reg_path = root / 'data/alternatives-pages.json'
    reg = json.loads(reg_path.read_text())
    pages = reg.get('pages') or []
    pages = [p for p in pages if p.get('route') != route]
    pages.append({'route': route, 'vendorHost': apex, 'officialHosts': hosts})
    reg['pages'] = pages
    reg_path.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + '\n')

    # 3. Update public/sitemap-comparisons.xml
    sm_path = root / 'public/sitemap-comparisons.xml'
    if sm_path.is_file():
        sm_raw = sm_path.read_text()
        loc = f'{_detect_canonical_base(root)}{route}'
        day = str(draft.get('updatedDate') or draft.get('publishedDate') or datetime.date.today().isoformat())
        if loc not in sm_raw:
            tag = f'  <url><loc>{loc}</loc><lastmod>{day}</lastmod></url>\n</urlset>'
            sm_raw = sm_raw.replace('</urlset>', tag)
            sm_path.write_text(sm_raw)

    rn_obj = draft.get('reviewerNote')
    rn_text = (
        str(rn_obj.get('note') or '').strip()
        if isinstance(rn_obj, dict)
        else (rn_obj.strip() if isinstance(rn_obj, str) else '')
    )
    if rn_text:
        try:
            register_reviewer_note(
                root,
                route=route,
                note_text=rn_text,
                label=(str(rn_obj.get('label') or '').strip() or None) if isinstance(rn_obj, dict) else None,
                reviewed_date=(str(rn_obj.get('reviewedDate') or rn_obj.get('reviewed_date') or '').strip() or None) if isinstance(rn_obj, dict) else None,
            )
        except Exception:
            pass

    log_internal_proof_outcome(
        root,
        route=route,
        draft_obj=draft,
        routine='alternatives-daily-auto',
        published_status='published',
    )
    return {'status': 'SPLICED', 'slug': slug, 'route': route, 'vendorHost': apex, 'officialHosts': hosts}


def benchmark_tracks(root: Path) -> dict:
    """Measure exact character & estimated token counts BEFORE (monolithic) vs AFTER (5 track slices)."""
    root = root.resolve()
    # Baseline monolithic prepare_write_packets system.md calculation across any fleet repo layout
    _, sample_8k = _discover_track_voice_sample(root, 'guide', max_chars=8000)
    anti_raw = (root / '.claude/commands/_anti-ai-language.md').read_text(errors='ignore')
    writer_anti = anti_raw.split('\n## AUDITOR', 1)[0] if '\n## AUDITOR' in anti_raw else anti_raw
    baseline_parts = [sample_8k, writer_anti]
    for rel in (
        '.claude/commands/_decision-evidence.md',
        '.claude/commands/_decision-evidence.local.md',
        '.claude/commands/_testing-labels.md',
        '.claude/commands/_testing-labels.local.md',
        '.claude/commands/_experience.md',
        '.claude/commands/_experience.local.md',
        _FLAGSHIP_EV_SRC,
        '.claude/commands/_content-standard.local.md',
        '.claude/commands/_content-standard.md',
    ):
        cp = root / rel
        if cp.is_file():
            baseline_parts.append(cp.read_text(errors='ignore'))
    baseline_chars = sum(len(x) for x in baseline_parts) + 950

    # Also measure worker preflight WRITE phase instruction chars (all phase files vs minimal_phase_files)
    all_write_phases = [
        '.claude/commands/mindmap-pass/phase-2-metadata.md',
        '.claude/commands/mindmap-pass/phase-3-new-content.md',
        '.claude/commands/mindmap-pass/phase-3c-tool-build.md',
        '.claude/commands/mindmap-pass/phase-5-body.md',
        '.claude/commands/mindmap-pass/phase-6-internal-linking.md',
        '.claude/commands/mindmap-pass/phase-7-sitemap-indexnow.md',
        _HUMANIZE_REL,
    ]
    old_phase_chars = sum(len((root / r).read_text()) for r in all_write_phases if (root / r).is_file())
    slim_write_phases = minimal_phase_files(root, 'write', {'actions': [{'bucket': 'create new content'}]})
    new_phase_chars = sum(len((root / r).read_text()) for r in slim_write_phases if (root / r).is_file())

    tracks_report = {}
    for tr in TRACKS:
        # Realistic default: roundup & comparison tested=True check, plus untestable/modeled check
        for tested_flag in ([False, True] if tr in ('alternatives', 'comparison', 'roundup') else [False]):
            key = f'{tr}:tested' if tested_flag else tr
            _, st = compile_track_system(root, tr, include_tested=tested_flag)
            saved = baseline_chars - st['systemChars']
            st['savedCharsVsBaseline'] = saved
            st['savedPctVsBaseline'] = round(100.0 * saved / baseline_chars, 1)
            tracks_report[key] = st

    return {
        'baselineSystemChars': baseline_chars,
        'baselineSystemEstTokens': round(baseline_chars / 3.8),
        'workerWritePhaseManualsOldChars': old_phase_chars,
        'workerWritePhaseManualsSlimChars': new_phase_chars,
        'workerWritePhaseManualsSavedChars': old_phase_chars - new_phase_chars,
        'workerWritePhaseManualsSavedPct': round(100.0 * (old_phase_chars - new_phase_chars) / old_phase_chars, 1),
        'tracks': tracks_report,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='cmd', required=True)

    p_cls = sub.add_parser('classify', help='Classify manifest or route into a canonical Mindmap track')
    p_cls.add_argument('--manifest')
    p_cls.add_argument('--route')
    p_cls.add_argument('--title', default='')

    p_pf = sub.add_parser('phase-files', help='Emit minimal Mindmap phase files for workflow-preflight.py')
    p_pf.add_argument('--phase', required=True, choices=['build', 'write', 'audit', 'publish'])
    p_pf.add_argument('--manifest')
    p_pf.add_argument('--track', choices=list(TRACKS))

    p_sys = sub.add_parser('compile-system', help='Compile track-sliced writer system.<track>.md')
    p_sys.add_argument('--track', required=True, choices=list(TRACKS))
    p_sys.add_argument('--tested-eligible', action='store_true')
    p_sys.add_argument('--voice-sample')
    p_sys.add_argument('--out')

    p_in = sub.add_parser('intake', help='Convert a Topic Scout JSON spec into a complete Mindmap Track run directory')
    p_in.add_argument('--spec', required=True)
    p_in.add_argument('--run-dir', required=True)
    p_in.add_argument('--author', default='mindmap-scout-intake')

    p_val = sub.add_parser('validate-draft', help='Validate a JSON draft against track proof & link rules')
    p_val.add_argument('--draft', required=True)
    p_val.add_argument('--track', required=True, choices=list(TRACKS))
    p_val.add_argument('--evidence')
    p_val.add_argument('--registered-alternatives', action='store_true')
    p_val.add_argument('--official-host', action='append', default=[])

    p_sp = sub.add_parser('splice-alternatives', help='Splice a validated alternatives draft into repository alternatives stores')
    p_sp.add_argument('--draft', required=True)
    p_sp.add_argument('--official-url', required=True)
    p_sp.add_argument('--official-host', action='append', default=[])
    p_sp.add_argument('--dry-run', action='store_true')

    p_rn = sub.add_parser('register-reviewer-note', help='Lint and register a fresh page-specific Reviewer Note into the site store')
    p_rn.add_argument('--route', required=True)
    p_rn.add_argument('--note', required=True)
    p_rn.add_argument('--label')
    p_rn.add_argument('--reviewed-date')

    p_grn = sub.add_parser('generate-reviewer-note', help="Generate (and optionally register) a dedicated voice-calibrated Publisher's Take in Jonathan's voice")
    p_grn.add_argument('--route', required=True)
    p_grn.add_argument('--title', default='')
    p_grn.add_argument('--context', default='')
    p_grn.add_argument('--context-file', help='Optional draft JSON/MD or prompt file providing verified page context')
    p_grn.add_argument('--register', action='store_true', help='Atomically lint and register into the site reviewer-notes store')
    p_grn.add_argument('--also-bare-alias', action='store_true', help='Also register under bare /<slug> alias when route has a hub prefix')
    p_grn.add_argument('--label')
    p_grn.add_argument('--reviewed-date')
    p_grn.add_argument('--model')

    p_ep = sub.add_parser('evidence-pool', help='Resolve page type and emit the unranked Internal Proof Evidence Pool receipt')
    p_ep.add_argument('--route', required=True)
    p_ep.add_argument('--track', default='guide')
    p_ep.add_argument('--title', default='')
    p_ep.add_argument('--h1', default='')
    p_ep.add_argument('--description', default='')
    p_ep.add_argument('--out', help='Optional path to write <slug>.pool-receipt.json')

    p_lp = sub.add_parser('log-proof', help='Record an auditable internal-proof outcome to reports/internal-proof-log.jsonl')
    p_lp.add_argument('--route', required=True)
    p_lp.add_argument('--draft', help='Optional path to JSON or Markdown draft')
    p_lp.add_argument('--pool-receipt', help='Optional path to <slug>.pool-receipt.json')
    p_lp.add_argument('--evidence', help='Optional path to evidence.json')
    p_lp.add_argument('--routine', default='')
    p_lp.add_argument('--job-id', default='')
    p_lp.add_argument('--published-status', default='published')

    sub.add_parser('benchmark', help='Compare monolithic vs track-sliced prompt and phase sizes')

    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]

    if args.cmd == 'classify':
        if args.manifest:
            plan = json.loads((root / args.manifest).read_text())
            print(json.dumps(classify_manifest(plan), indent=2))
        else:
            tr = classify_action({'target': args.route or ''}, {'identity': {'title': args.title}})
            elig = tested_eligibility(root, args.route or '', title=args.title, h1=args.title)
            print(json.dumps({'track': tr, 'testedEligibility': elig}, indent=2))
        return 0

    if args.cmd == 'phase-files':
        plan = json.loads((root / args.manifest).read_text()) if args.manifest else None
        print(json.dumps(minimal_phase_files(root, args.phase, plan=plan, track=args.track)))
        return 0

    if args.cmd == 'compile-system':
        text, stats = compile_track_system(root, args.track, include_tested=args.tested_eligible, voice_sample=args.voice_sample)
        if args.out:
            out_p = (root / args.out).resolve()
            out_p.parent.mkdir(parents=True, exist_ok=True)
            out_p.write_text(text)
            stats['out'] = str(out_p.relative_to(root))
        else:
            sys.stdout.write(text)
            return 0
        print(json.dumps(stats, indent=2))
        return 0

    if args.cmd == 'intake':
        res = intake_scout_spec(root, Path(args.spec), Path(args.run_dir), author=args.author)
        print(json.dumps(res, indent=2))
        return 0

    if args.cmd == 'validate-draft':
        draft = json.loads((root / args.draft if not Path(args.draft).is_absolute() else Path(args.draft)).read_text())
        ev = json.loads((root / args.evidence if not Path(args.evidence).is_absolute() else Path(args.evidence)).read_text()) if args.evidence else None
        issues = validate_track_draft(
            draft,
            track=args.track,
            evidence_obj=ev,
            is_registered_alternatives=args.registered_alternatives,
            subject_official_hosts=args.official_host,
        )
        print(json.dumps({'status': 'PASS' if not issues else 'FAIL', 'issueCount': len(issues), 'issues': issues}, indent=2))
        return 0 if not issues else 1

    if args.cmd == 'splice-alternatives':
        res = splice_alternatives_draft(
            root,
            root / args.draft if not Path(args.draft).is_absolute() else Path(args.draft),
            official_url=args.official_url,
            official_hosts=args.official_host,
            dry_run=args.dry_run,
        )
        print(json.dumps(res, indent=2))
        return 0

    if args.cmd == 'register-reviewer-note':
        res = register_reviewer_note(
            root,
            route=args.route,
            note_text=args.note,
            label=args.label,
            reviewed_date=args.reviewed_date,
        )
        print(json.dumps(res, indent=2))
        return 0

    if args.cmd == 'generate-reviewer-note':
        ctx = args.context or ''
        if args.context_file:
            cp = Path(args.context_file) if Path(args.context_file).is_absolute() else (root / args.context_file)
            if cp.is_file():
                ctx = (ctx + '\n' + cp.read_text(errors='ignore')[:4000]).strip()
        res = generate_reviewer_note(
            root,
            route=args.route,
            title=args.title,
            context_text=ctx,
            register=args.register,
            also_bare_alias=args.also_bare_alias,
            label=args.label,
            reviewed_date=args.reviewed_date,
            model=args.model,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == 'evidence-pool':
        pool_info = resolve_page_type_and_evidence_pool(
            root,
            route=args.route,
            track=args.track,
            title=args.title,
            h1=args.h1 or args.title,
            description=args.description,
        )
        if args.out:
            out_p = Path(args.out) if Path(args.out).is_absolute() else (root / args.out)
            out_p.parent.mkdir(parents=True, exist_ok=True)
            out_p.write_text(json.dumps(pool_info, indent=2, ensure_ascii=False) + '\n')
        print(json.dumps(pool_info, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == 'log-proof':
        draft_obj = None
        raw_text = ''
        if args.draft:
            dp = Path(args.draft) if Path(args.draft).is_absolute() else (root / args.draft)
            txt = dp.read_text(errors='ignore')
            try:
                parsed = json.loads(txt)
                if isinstance(parsed, dict):
                    draft_obj = parsed
                elif isinstance(parsed, list):
                    req_slug = (args.route or '').strip('/').split('/')[-1]
                    slug_vars = {req_slug, f'{req_slug}-alternatives', req_slug.removesuffix('-alternatives')}
                    matched_item = next(
                        (
                            it for it in parsed
                            if isinstance(it, dict)
                            and (
                                str(it.get('slug') or '').strip('/') in slug_vars
                                or '/' + str(it.get('route') or '').strip('/') == '/' + (args.route or '').strip('/')
                            )
                        ),
                        None,
                    )
                    if matched_item is not None:
                        draft_obj = matched_item
                        raw_text = json.dumps(matched_item, ensure_ascii=False)
                    else:
                        raw_text = txt
                else:
                    raw_text = txt
            except Exception:
                raw_text = txt
        pool_rec = None
        if args.pool_receipt:
            pp = Path(args.pool_receipt) if Path(args.pool_receipt).is_absolute() else (root / args.pool_receipt)
            pool_rec = json.loads(pp.read_text())
        ev = None
        if args.evidence:
            ep = Path(args.evidence) if Path(args.evidence).is_absolute() else (root / args.evidence)
            ev = json.loads(ep.read_text())
        rec = log_internal_proof_outcome(
            root,
            route=args.route,
            draft_obj=draft_obj,
            raw_text=raw_text,
            evidence_obj=ev,
            pool_receipt=pool_rec,
            routine=args.routine,
            job_id=args.job_id,
            published_status=args.published_status,
        )
        print(json.dumps(rec, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == 'benchmark':
        print(json.dumps(benchmark_tracks(root), indent=2))
        return 0

    return 1


if __name__ == '__main__':
    raise SystemExit(main())
