# Approved Page Assignment: `/compare/short-sale-vs-foreclosure` (`short-sale-vs-foreclosure`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** Short Sale vs Foreclosure: Which Costs You Less?
- **Page Type / Format / Medium:** comparison | comparison table/database - head-to-head comparison with finite rows, no sourced inputs for a calculator | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** Is a short sale better than foreclosure?
- **Working Answer (Col 11):** Pick: a short sale is usually the less damaging exit when you can find a buyer and your servicer approves, because you control the sale and can negotiate a deficiency waiver; foreclosure is the lender's process and can leave a judgment for the shortfall in some states. Boundary: a short sale needs lender approval of the price and any other lienholders, so it is not available on demand. Shape: pick with boundary.
- **Answer Placement (Col 12):** Section 1: Short Sale vs Foreclosure at a Glance

## Demand & Differentiation Context
- **Problem / Gap:** No page answers 'short sale vs foreclosure' (1,300/mo KD 35, semrush, 2026-11-30); /guides/can-i-retire-on-rental-income mentions short sale in passing only; no page on the choice. Coverage lookup returned no matching page.
- **Keyword Evidence:** "Primary 'short sale vs foreclosure': 1,300/mo KD 35 (SEMRUSH us, measured, checked 2026-11-30; high confidence). Raw: research/keyword-volumes.json. Provider: volume=semrush, kd=semrush."
- **Why New Page / Angle:** /guides/can-i-retire-on-rental-income mentions short sale in passing only; no page on the choice. Coverage lookup returned no matching page. Checked git history for the slug and topic: no prior commits touch /compare/short-sale-vs-foreclosure. Net-new page needed for the head-to-head intent.
- **Intent-Based Our Takeaway:** "Pick: a short sale is usually the less damaging exit when you can find a buyer and your servicer approves, because you control the sale and can negotiate a deficiency waiver; foreclosure is the lender's process and can leave a judgment for the shortfall in some states. Boundary: a short sale needs lender approval of the price and any other lienholders, so it is not available on demand. What would change it: a different state rule, lender or plan terms; consult a qualified professional."

## Eligible Internal & Testing Evidence Pool for Page Type `head-to-head-comparison` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs where multi-scenario break-even math clarifies the choice.
- **`interactive_tool_or_calculator` (Interactive Calculator / Decision Widget):** Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.

## Generate Fresh Page-Specific Reviewer Note (Required — Jonathan Teplitsky)
- **Label:** `Publisher's Take` · **Angle:** Harvard Business School MBA, Amazon/Uber Operating Leader & Licensed Florida Real Estate Agent (#3440355)
- **Verified Career Lines (use ONLY these facts; never invent anecdotes, never cite Dapper Labs, and never restate vendor sticker prices—name a post-month-1 friction point or, on news/claim-ledger pages, which unverified claim or missing price/spec readers should wait on before acting; numbers are optional):**
  - Harvard Business School MBA (2014-2016); B.A. Defense Language Institute Foreign Language Center (2013-2014)
  - Founder & CEO, Layer3Labs (2020-2025): led 15 developers building AI/Web3 tools, marketplaces, and 17 games; grew B2C platform to 1.5M+ users with $0 marketing spend; advised Bowlero, NBCU, Jane Goodall Institute
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Operations Manager, Uber (2015): relaunched UberFamily, cut operational costs 50% and grew driver utilization 30% via SQL/A-B testing
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/short-sale-vs-foreclosure" --note "<fresh 2-sentence quote>"`.

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
  {
    "id": "group-medical-practices",
    "publicDescription": "Over 7 small medical practices (independent doctor's offices, with over 10 years of experience working with doctors)",
    "relationship": "Unnamed client groups",
    "topic": "Medical practice operations, office optimization, patient intake, billing & healthcare policy impact",
    "workSummary": "Owner-supplied experience (2026-11-25): over 10 years working with doctors and over 7 small medical practices on internal office optimizations, front-desk and patient-intake workflows, eligibility and documentation bottlenecks, scheduling, billing coordination, and small-practice operations.",
    "possibleUses": "Operational, financial, and administrative commentary on how Medicaid/Medicare rules, work requirements, insurance verification, prior authorization, coverage churn, patient intake, and healthcare-finance policy changes affect small doctor's offices, staff workload, cash flow, and patients, plus practical preparation steps for both practices and patients.",
    "limits": "Keep all medical practices and doctors strictly anonymous (never invent clinic names, patient outcomes, or unstated dollar or percentage figures). Restrict commentary to operational, administrative, financial, and workflow impacts; never give clinical or medical advice or claim to have tested medical treatments, clinics, or drugs.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with over 7 small medical practices (independent doctor's offices, with over 10 years of experience working with doctors), we saw this exact workflow bottleneck around medical practice operations, office optimization, patient intake, billing & healthcare policy impact...\" or \"As we saw working with over 7 small medical practices (independent doctor's offices, with over 10 years of experience working with doctors), a tool like this fits best when...\"",
    "outcomeLeads": []
  },
  {
    "id": "example-057",
    "publicDescription": "A gaming platform with a recorded history of 60,000 daily players",
    "relationship": "Client projects",
    "topic": "Gaming operations",
    "workSummary": "Existing records describe a gaming platform supporting 60,000 daily players and seven custom games. This is a historical figure, not a current operating claim.",
    "possibleUses": "Game-platform operation, player onboarding, rewards and engagement.",
    "limits": "Approved description and exact quotes only. Do not add new measurements, dates, performance results or a current operating scale.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A gaming platform with a recorded history of 60,000 daily players, we saw this exact workflow bottleneck around gaming operations...\" or \"As we saw working with A gaming platform with a recorded history of 60,000 daily players, a tool like this fits best when...\"",
    "outcomeLeads": []
  },
  {
    "id": "example-063",
    "publicDescription": "A fractional-loan investment business",
    "relationship": "Client projects",
    "topic": "Financial services",
    "workSummary": "Approved record identifies a finance-sector engagement; detailed deliverables are not specified.",
    "possibleUses": "Finance-sector implementation experience, only at the supported level of detail.",
    "limits": "Approved description and exact quotes only. Do not add new measurements, dates, performance results or a current operating scale.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A fractional-loan investment business, we saw this exact workflow bottleneck around financial services...\" or \"As we saw working with A fractional-loan investment business, a tool like this fits best when...\"",
    "outcomeLeads": []
  }
]
```

## Pre-Computed Practical Workload & Human-Unit Translations (Verified Closed-World Math — Use Where Helpful)
Translate abstract vendor speeds, caps, credits, or billing cycles into concrete human work units (such as 10-page PDFs, 30-minute meetings, and 8-hour workdays saved) using these exact pre-computed figures and stating the reference assumption transparently (never claim hands-on product execution unless `basis == "measured"`):
```json
[
  {
    "kind": "allowance_to_workday_and_deliverable_units",
    "assumptions": "22 workdays per month (4.33 weeks per month); 25,000 characters (~5,000 words) per 10-page PDF where character caps apply.",
    "tiers": [
      {
        "publishedAllowance": "75 characters",
        "perWorkday_22d": 3.4,
        "perWeek_4_33w": 17.3,
        "approxTenPagePdfs_25000charsEach": 0.0
      }
    ]
  }
]
```

## Approved Section Outline
1. **Short Sale vs Foreclosure at a Glance** — Opening pick and boundary
2. **How each process works** — Who controls sale, lender approval, timeline per CFPB
3. **Deficiency and credit consequences** — Deficiency waiver, state variation, credit impact stated only as sourced
4. **Options to try first** — Loan modification, repayment plan, forbearance, HUD counselor
5. **Which one fits your situation** — Decision table by facts: buyer found, equity, state
6. **FAQ** — PAA questions

## Approved Internal Outbound Links
- {"source": "/compare/short-sale-vs-foreclosure", "target": "/mortgage/refinance-calculator", "section": "Before you give up the house", "anchor": "refinance calculator", "purpose": "Reader navigation to the direct answer", "inspection": {"path": "src/data/spokes-mortgage.ts", "sha256": "0b2f048792f0422d7361655780a2024e185b0c76780530e39ad431d36a0b455a"}}

## Reviewer Guardrails (Must Respect)
- CR1-A2-summary-only-sources (minor): WRITE must re-fetch BLS TED and NAIC pages verbatim or hedge every figure; AUDIT must reject any unhedged number from these summaries.
- CR1-A2-duration-conflict (minor): WRITE must attribute each range to its source or use a hedged 'weeks to about a year' statement; do not present one figure as universal; 60% replacement only if verified.
- CR1-A5-nia-summary-only (minor): WRITE must rely on verbatim MedlinePlus for definitions and re-fetch NIA or omit/hedge NIA-only claims; keep state-variation and not-medical-advice caveats; no treatment instructions.
- CR1-A6-2027-limit-uncaptured (minor): WRITE must fetch the FHFA 2027 announcement verbatim and save it before stating any 2027 dollar figure; otherwise link to the site guide without restating, and never present 2026 figures as 2027.
- CR1-HIGH-professional-caveats (minor): WRITE/AUDIT: state-law variation caveats, no credit-score point figures or rate numbers unless primary-sourced, HUD counselor/attorney referral, no Tested labels or testing claims, no ranked business option.
- CR1-source-capture-hygiene (minor): WRITE must cite only text actually present in the captures and retain exact quotes in evidence packets.
- CR1-A2-summary-only-sources: A2 BLS and NAIC captures are summary-only (not verbatim).
- CR1-A2-duration-conflict: A2: BLS summary says short-term typically 6 to 12 months while NAIC summary says three to six months; the chart answer states only the BLS range.
- CR1-A5-nia-summary-only: A5 NIA capture is summary-only.
- CR1-A6-2027-limit-uncaptured: A6 2027 conforming limit and high-cost cap are not captured from FHFA (only 2026 release on disk).
- CR1-HIGH-professional-caveats: HIGH-risk legal/financial pages (A1, A3, A4, A5, A6).
- CR1-source-capture-hygiene: LII executor capture is thin (897 bytes) and the CFPB key-terms capture is a 40KB multi-term page.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"reported"` (no executed multi-vendor benchmark script in `evidence.json`): NEVER claim hands-on product execution (`"In our internal testing"`, `"we tested"`, or `(Tested YYYY)`). You SHOULD still incorporate any genuinely relevant anonymized client/operator records (`Matched First-Party Client, Owned-App & Operator Experience Records` above) and any `Pre-Computed Practical Workload & Human-Unit Translations` above (stating their reference assumptions transparently, e.g. "Translating the published 1.5x Free cap against a 20-PDF monthly reading load at 150 words per minute...").
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write-b1",
  "route": "/compare/short-sale-vs-foreclosure",
  "readerQuestion": "Is a short sale better than foreclosure?",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/approval-manifest.json",
      "sha256": "e7edadb51e16bb9b2a38146bc4f2813783a9a27d6a2aaa35bf9a935f4e704e4b"
    },
    "review": {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/chart-review.json",
      "sha256": "dd54986bd36aeeb95655c28858ea4d9d253578b6fee85907a3b685f18eec2216"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer then side-by-side table",
    "reason": "Finite rows of sourced attributes answer a head-to-head question faster than a calculator or widget; no reader inputs are needed.",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "The decision turns on a handful of facts the reader already knows; a static table is sufficient."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static scannable layout answers faster without decorative motion"
    }
  },
  "basis": "reported",
  "decisionGap": "Readers see forum and realtor takes but no neutral, primary-sourced side-by-side of a short sale and foreclosure that says who controls the process, what approval is needed and where deficiency risk sits.",
  "finding": "Per CFPB, a short sale is a sale for less than the mortgage balance that needs servicer approval (and approval from other mortgage servicers) and, where state law allows deficiency suits, a written deficiency waiver should be requested; foreclosure is the lender taking back the property, can be judicial or non-judicial by state, and CFPB says short sale, deed-in-lieu and similar options are typically less expensive, take less time than foreclosure and can do less damage to credit. A short sale means leaving the home and is not available on demand.",
  "conditions": "Home worth less than the mortgage balance; a buyer is found; servicer and owner of the loan (and any other lienholders) approve; state deficiency rules vary; CFPB gives no credit-score point figures or foreclosure reporting durations in the captured pages.",
  "whatWouldChange": "A different state deficiency rule, servicer or investor decision, a written deficiency waiver or its absence, home value above the mortgage balance (then CFPB says selling is typically better), or a retention option such as modification or forbearance being approved.",
  "caseSelection": {
    "path": "reports/mindmap-pass/runs/2026-11-30-comparison/evidence-b1/short-sale-vs-foreclosure/cases.json",
    "sha256": "1dc30f33f492eb29faca5ce17f650d00672ea895ce47e5993764fcf299c5823c"
  },
  "caseDecisions": "cases.json candidates list is empty; no client or experience record applied, so no first-party experience claim is made.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/brief.txt",
      "sha256": "35d07064b9ea348e26ea635ec3655e4a2eb02fb7c3f9659cd2db6bb54348e3a7"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/coverage-lookup.txt",
      "sha256": "0a25ed79e34205cb7060b315d755ba962af951eb5d7521048dba96c9602dd44a"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/keyword-volumes.json",
      "sha256": "1c4dada2c11c304e76f773d340b3d20bdd083cce95367e5e8eb656a01266b8ea"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/keyword-notes.txt",
      "sha256": "ee9d6928881479bb712672c451e2418700ee4db8859b93ebc62d318c18380189"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/serp.json",
      "sha256": "54360ef27f08ff477f089cc75484582a853b03a5ac4c6516fcdedd4f2a9bd417"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-short-sale.txt",
      "sha256": "cba24dae69c8bf5d861d54731b5e173540176c76d8b909800d267ad10e829c04"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-avoid-foreclosure.txt",
      "sha256": "822a18893e2bf8fbc8bde4518c079ed5c53cea923090f144c7cce0431502e3f7"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-cant-pay-options.txt",
      "sha256": "8fa4a6a4a25fc221a40b349b6fce1800f6a302240345743eb6196de15711b64b"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-key-terms.txt",
      "sha256": "22edfe61d83b82e3cc27cfb075a2aad317c8620e873bd7325c2580aede1662db"
    }
  ],
  "whyNoQuantitativeAnalysis": "The question is answered by CFPB primary consumer-guidance statements about process and approvals; no sourced numeric inputs exist for a model, and inventing credit-score or cost figures would be unsupported.",
  "reasoning": "cfpb-short-sale.txt states the definition, leave-the-home consequence, state-dependent deficiency suits and waiver in writing; cfpb-avoid-foreclosure.txt states buyer search, approvals, loss mitigation application, that these options are typically less expensive, quicker and less damaging to credit than foreclosure, and that selling is typically better when equity exists; cfpb-key-terms foreclosure definition covers judicial vs non-judicial. Together they support the pick with boundary and the state-law and HUD counselor/attorney caveats."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/runs/2026-11-30-comparison/brief.txt`
```
Source: comparison candidate miner for https://www.themodernwallet.com. Each item is an X-vs-Y, alternatives, successor-vs-predecessor or objective roundup candidate mined from entities this site already covers, and already checked against the site's pages: NEW = no page covers it; PARTIAL = an existing page covers it in passing (enrich that page, never a duplicate). Comparison rows use the `comparison table/database` format; roundups are objective and the business is never a ranked option (`.claude/commands/_roundup-blend.md` §3).
Unattended run: save the chart to `reports/mindmap-pass/2026-11-30-comparison.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.
Topic-selection priority: relevant organic-click growth; commercial value only breaks close ties.

Candidates (format=versus, segment=general):
1. NEW | Jumbo loan vs conforming loan | kw "jumbo loan vs conforming loan" | slug jumbo-loan-vs-conforming-loan (jumbo loan covered in guides/spokes-mortgage only)
2. NEW | Executor vs trustee | kw "executor vs trustee" | slug executor-vs-trustee (executor in guides/spokes-estate-planning only)
3. NEW | Transfer-on-death deed vs living trust | kw "transfer on death deed vs living trust" | slug transfer-on-death-deed-vs-living-trust
4. NEW | Payable-on-death account vs joint account | kw "pod account vs joint account" | slug payable-on-death-vs-joint-account
5. NEW | Living will vs health care proxy (advance directive) | kw "living will vs health care proxy" | slug living-will-vs-health-care-proxy (PARTIAL: health care proxy in guides.ts only; living will in roundups/comparisons passing)
6. NEW | Short sale vs foreclosure | kw "short sale vs foreclosure" | slug short-sale-vs-foreclosure (PARTIAL: short sale in guides.ts)
7. NEW | Loan modification vs refinance | kw "loan modification vs refinance" | slug loan-modification-vs-refinance (PARTIAL: guides.ts)
8. NEW | Short-term vs long-term disability insurance | kw "short term vs long term disability" | slug short-term-vs-long-term-disability-insurance (PARTIAL: guides.ts)
9. NEW | Fixed indexed annuity vs immediate annuity | kw "fixed indexed annuity vs immediate annuity" | slug fixed-indexed-vs-immediate-annuity (PARTIAL: comparisons.ts passing)
10. NEW | Cash-back vs travel rewards credit card | kw "cash back vs travel rewards credit card" | slug cash-back-vs-travel-rewards-credit-card (PARTIAL: wave2/3 amex comparisons)
11. NEW | CD ladder vs bond ladder | kw "cd ladder vs bond ladder" | slug cd-ladder-vs-bond-ladder (PARTIAL: guides/comparisons passing)
12. NEW | HSA vs IRA | kw "hsa vs ira" | slug hsa-vs-ira
Dropped/cached and DUPLICATE candidates excluded (see reports/comparison-content-creator/cache.json).

```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/coverage-lookup.txt`
```
coverage_lookup: 12 candidate(s) vs 909 repo pages / 930 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1363 past-chart lines

### jumbo-loan-vs-conforming-loan  — row - · create new content
keyword: jumbo loan vs conforming loan
reader question (new page intent): difference jumbo conforming
lookup terms: jumbo loan conforming   format cues: vs

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /guides/conforming-loan-limit-2027  [in sitemap · src/data/guides.ts · topic match 1.0 on jumbo loan conforming]
    title: 2027 Conforming Loan Limit: $855,400 and the Jumbo Line
    desc:  See the 2027 conforming loan limit of $855,400, high-cost caps up to $1,283,100, maximum home prices by down payment, and when jumbo loan rules apply.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-10-11-trend-lane-c.md [table] | Lens 2 (adjacent to "best home loan", 880/mo KD 34, PAA "What is the best type of home mortgage loan?"). `types of mortgage loans` 8,100/mo KD 15 (measured), `best type of mortgage loan` 260, `best type of home loan` 2
- 2026-10-23-trend-lane-c.md [exclusions] - best mortgage lenders / best lenders for home loans: roundup/best-mortgage-lenders, trends.md row 8; jumbo / second-home / seniors / bad-credit lender roundups stay HELD (verified lender terms needed).
- 2026-11-25-xtrends.md [table] | lookup: no match; no loan-limit page on site (closest: /mortgage/home-affordability-calculator/, /mortgage/down-payment-calculator/, /guides/types-of-mortgage-loans/ - different intent). Demand inferred - fresh news tr
Commits naming the topic: none
Same run overlap: none

### executor-vs-trustee  — row - · create new content
keyword: executor vs trustee
reader question (new page intent): executor or trustee
lookup terms: executor trustee   format cues: vs

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /fee-calculator  [NOT IN SITEMAP (unreleased, or live but missing from the sitemap) · src/data/spokes-probate.ts · topic match 0.5 on executor]
    title: Probate Fee Calculator: Attorney + Executor + Court Costs
    desc:  Free probate fee calculator. See attorney fees (statutory in 9 states) plus executor commission and court costs by state, with living-trust savings.
- /compare/trump-account-trustees  [in sitemap · src/data/comparisons.ts · topic match 0.5 on trustee · same format: vs]
    title: Trump Account Trustees: Robinhood vs Fidelity, Vanguard
    desc:  Compare Trump Account trustees: Robinhood holds initial accounts, while Fidelity, Vanguard, and Schwab await Treasury rules. Check current rollover status.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-10-21-tool-usage.md [table] | 7 | Lens 1 (tool usage, social-security-cola-calculator — same persona). The Part B field says the 2027 premium "has not been announced" and leaves the persona nothing to type. Quote: "What's my 2027 premium? It says i
- 2026-11-04-tool-usage.md [table] | 12 | probate (2 people, 3 uses, 15 views; low-use lane; data_days 27). Walkthrough: intro says 'the calculator above' though it sits below; small-estate banner contradicts the big probate number; trust cost omits the $
- 2026-11-05-trend-lane-c.md [table] | 1 | Lens 2 / top-10 (living trust servi
```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "jumbo loan vs conforming loan",
   "volume": 210,
   "volume_low": 210,
   "volume_high": 210,
   "kd": "27",
   "cpc": "2.77",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 8,
    "corroborates": true
   }
  },
  {
   "keyword": "executor vs trustee",
   "volume": 590,
   "volume_low": 590,
   "volume_high": 590,
   "kd": "7",
   "cpc": "0.1",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 8,
    "corroborates": true
   }
  },
  {
   "keyword": "transfer on death deed vs living trust",
   "volume": 90,
   "volume_low": 90,
   "volume_high": 90,
   "kd": "0",
   "cpc": "0.31",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "living will vs health care proxy",
   "volume": 260,
   "volume_low": 260,
   "volume_high": 260,
   "kd": "9",
   "cpc": "0.42",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "short sale vs foreclosure",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "35",
   "cpc": "3.56",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "loan modification vs refinance",
   "volume": 390,
   "volume_low": 390,
   "volume_high": 390,
   "kd": "19",
   "cpc": "4.8",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 6,
    "corroborates": true
   }
  },
  {
   "keyword": "short term vs long term disability",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "30",
   "cpc": "0.48",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "cash back vs travel rewards credit card",
   "volume": 0,
   "volume_low": 0,
   "volume_high": 0,
   "kd": "0",
   "cpc": "7.16",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 7,
    "corroborates": true
   }
  },
  {
   "keyword": "cd ladder vs bond ladder",
   "volume": 90,
   "volume_low": 90,
   "volume_high": 90,
   "kd": "33",
   "cpc": "1.81",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 6,
    "corroborates": true
   }
  },
  {
   "keyword": "hsa vs ira",
   "volume": 140,
   "volume_low": 140,
   "volume_high": 140,
   "kd": "13",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "pod account vs joint account",
   "volume": 75,
   "volume_low": 75,
   "volume_high": 750,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix (est. 75-750/mo, NOT measured)",
   "autocomplete": {
    "completions": 0,
    "corroborates": false
   }
  },
  {
   "keyword": "fixed indexed annuity vs immediate annuity",
   "volume": 10,
   "volume_low": 10,
   "volu
```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/keyword-notes.txt`
```
[keyword_data] volume: using semrush (quality order semrush > dataforseo)
[keyword_data] semrush returned volume for 10/12 phrases
[keyword_data] kd: using semrush (quality order semrush > dataforseo)
[keyword_data] No tool volume for 2 phrases — autocomplete band (source=estimate, NOT measured)
[keyword_data] Autocomplete: 10/12 rows corroborated live

```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/serp.json`
```
[
 {
  "keyword": "short sale vs foreclosure",
  "verdict": "winnable",
  "forum_dominated": false,
  "ai_overview_present": true,
  "ai_overview_cited_domains": [
   "www.rocketmortgage.com",
   "www.reddit.com",
   "www.experian.com",
   "www.investopedia.com",
   "www.redfin.com",
   "www.nar.realtor",
   "www.youtube.com"
  ],
  "featured_snippet": null,
  "top10_domains": [
   "www.roguehomefinder.com",
   "www.propstream.com",
   "www.homewithholst.com",
   "www.facebook.com",
   "randymicklin.com",
   "ibuyer.com",
   "www.trianglehousebuyers.com",
   "www.thelexgrp.com",
   "www.homebuyersofpittsburgh.com"
  ],
  "major_domains": [],
  "forum_domains": [
   "www.facebook.com"
  ],
  "serp_feature_mix": {
   "ai_overview": 1,
   "organic": 9,
   "people_also_ask": 1
  },
  "paa": [
   "How long does a foreclosure stay on your credit?",
   "Does a short sale hurt your credit?",
   "Who pays closing costs in a short sale?",
   "Who loses money in a short sale?",
   "Is a short sale as bad as a foreclosure?",
   "How much should you offer on a short sale?"
  ],
  "related_searches": [],
  "recommended_shape": "standard article/guide is viable",
  "evidence": "AI Overview present, cites www.rocketmortgage.com, www.reddit.com, www.experian.com, www.investopedia.com",
  "se_results_count": 96
 },
 {
  "keyword": "short term vs long term disability",
  "verdict": "winnable",
  "forum_dominated": false,
  "ai_overview_present": true,
  "ai_overview_cited_domains": [
   "www.uschamber.com",
   "www.guardianlife.com",
   "www.newyorklife.com",
   "www.kantorlaw.net",
   "www.thehartford.com",
   "plus.hpso.com",
   "www.indeed.com",
   "www.mutualofomaha.com",
   "www.youtube.com"
  ],
  "featured_snippet": null,
  "top10_domains": [
   "www.zippia.com",
   "jgoldberglaw.ca",
   "ssdisabilityaccess.com",
   "www.instasureins.com",
   "www.jareaney.com",
   "mypip.org",
   "www.employmentlawhandbook.com",
   "www.mywelchinsurance.com"
  ],
  "major_domains": [],
  "forum_domains": [],
  "serp_feature_mix": {
   "ai_overview": 1,
   "images": 1,
   "organic": 8,
   "people_also_ask": 1
  },
  "paa": [
   "What medical conditions qualify for long-term disability?",
   "Should I take short-term disability?",
   "Is it better to use short-term disability or FMLA?",
   "How does long-term disability insurance work?",
   "How much disability will I get if I make $50,000 a year?",
   "What disqualifies you from long-term disability?"
  ],
  "related_searches": [],
  "recommended_shape": "standard article/guide is viable",
  "evidence": "AI Overview present, cites www.uschamber.com, www.guardianlife.com, www.newyorklife.com, www.kantorlaw.net",
  "se_results_count": 92
 },
 {
  "keyword": "executor vs trustee",
  "verdict": "winnable",
  "forum_dominated": false,
  "ai_overview_present": true,
  "ai_overview_cited_domains": [
   "www.fidelity.com",
   "www.experian.com",
   "www.jerseyelderlawyers.com",
   "vistaslawgroup.com",
   "www.evansdavis.com"
  ],
  "featured_snippet": null,
  "top10_domains": [
   "www.ashworthlaw.com",
   "knowledge.noblewills.com",
   "www.facebook.com",
   "carpenterlewis.com",
   "premierlawyer.com",
   "www.jacksonwhitelaw.com",
   "www.instagram.com",
   "www.nexuslegal.ca"
  ],
  "major_domains": [],
  "forum_domains": [
   "www.facebook.com"
  ],
  "serp_feature_mix": {
   "ai_overview": 1,
   "organic": 8,
   "people_also_ask": 1,
   "video": 1
  },
  "paa": [
   "Does the trustee get the money in a will?",
   "W
```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-short-sale.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/what-is-a-short-sale-en-290/
Retrieved: 2026-11-30T08:05:33.887726Z
HTTP: 200

What is a short sale? | Consumer Financial Protection Bureau
Skip to main content
last reviewed: FEB 02, 2024
What is a short sale?
A short sale, which is a type of loss mitigation, is a sale of your home for less than what you owe on your mortgage.
Tip
See our handout
for more information on how to avoid foreclosure.
A short sale is an alternative to foreclosure, but because it is a sale, you will have to leave your home.
If your lender or servicer agrees to a short sale, you may be able to sell your home to pay off your mortgage, even if the sale price or proceeds turn out to be less than the balance remaining on your mortgage.
If you live in a state in which you are responsible for any deficiency, which is the difference between the value of your property and the amount you still owe on your mortgage loan, you will want to ask your lender to waive the deficiency before you go through with a short sale. In some states, after a short sale, your lender could sue you to collect the amount of the deficiency. Getting a waiver of deficiency means that the lender waived the right to collect this amount. If the lender waives the deficiency, get the waiver in writing and keep it for your records.
If you choose this option, a U.S. Department of Housing and Urban Development (HUD)-approved housing counselor can help you plan your next steps. Borrowers who are seeking short sales should also ask about help with relocation expenses through other private programs sometimes called “cash-for-keys.”
For help in exploring your options use the CFPB's
"Find a Counselor"
tool to get a list of housing counseling agencies in your area that are approved by HUD. You can also call the
HOPE™ Hotline
, open 24 hours a day, 7 days a week, at (888) 995-HOPE (4673).
Don't see what you're looking for?
Browse related questions
How does foreclosure work?
What is a HUD-approved housing counseling agency, and how can they help me?
What's the difference between a mortgage lender and a mortgage servicer?
Learn more about
mortgages
Search for your question
Search
Searches are limited to 75
characters.
Page last modified
Feb. 12, 2024
@
02:42 PM EST
About us
The Consumer Financial Protection Bureau is a 21st century agency that implements and enforces Federal consumer financial law and ensures that markets for consumer financial products are transparent, fair, and competitive.
Learn how the CFPB can help you
The content on this page provides general consumer information. It is not legal advice or regulatory guidance. The CFPB updates this information periodically. This information may include links or references to third-party resources or content. We do not endorse the third-party or guarantee the accuracy of this third-party information. There may be other resources that also serve your needs.

```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-avoid-foreclosure.txt`
```
URL: https://www.consumerfinance.gov/housing/housing-insecurity/help-for-homeowners/avoid-foreclosure/
Retrieved: 2026-11-30T08:05:34.249327Z
HTTP: 200

Avoid foreclosure - coronavirus mortgage relief options | Consumer Financial Protection Bureau
Skip to main content
Avoid foreclosure
The most important thing you can do when you’re having trouble paying your mortgage is to take action. In most cases,
the worst thing you can do is nothing
. The fear of losing your home through foreclosure can feel overwhelming, but you might have more options than you realize.
Whether you’re worried about missing a mortgage payment, or you’re already behind, contact your mortgage servicer right away.
Also,
get in touch with a HUD-approved housing counseling agency
. They can help you at low or no cost to you.
Share & print
Options that can help you stay in your home
When you talk to your mortgage servicer, or a housing counselor, they might bring up the options below. Take a look at the descriptions and short explanations, to prepare for those conversations.
Refinance
Consider refinancing if interest rates for new mortgages are lower than the rate you have now or extending your loan term would lower your monthly payments, and if you haven’t missed any recent payments.
How it works:
You get a new mortgage to pay off your existing mortgage. You apply with a lender, qualify for the new loan, and pay the associated fees. The new lender may be able to lower your monthly payment by getting you a new interest rate, giving you a mortgage that takes longer to pay off, or both.
Should I refinance?
Modification
Consider contacting your servicer for a loan modification if you can no longer afford to make your regular mortgage payment.
How it works:
A modification changes the terms of your loan. All or some of your missed payments are added to the amount you owe. Your monthly payments could also be lower, but it could take longer to pay off your loan.
Find out more about mortgage loan modifications
Forbearance
Consider requesting forbearance from your servicer if you are having a temporary money setback like a job loss, illness, disability, or natural disaster.
How it works:
Your mortgage payments are paused or reduced for a limited time while you get back on your feet. Forbearance doesn’t mean your payments are forgiven or erased. You can talk with your servicer about how to pay back your missed payments—over time, or when you refinance or sell your home.
See how to request forbearance
Look ahead to ways for exiting forbearance in future
Options for leaving your home
Leaving your home can be a difficult decision. You might want to, or need to, move out.
But don’t just walk away
. You might have options that are better for your finances and your credit.
Sell your home
Consider selling your home if it is worth more than you owe on your mortgage. Selling your home is typically better for your money situation and your credit than letting it go into foreclosure, doing a short sale, or getting a deed-in-lieu of foreclosure.
How it works:
You sell your home, yourself or through a real estate agent. You use the money from the sale to pay off what you owe on your mortgage in full, pay the costs of selling, and keep any remaining funds. You don’t need approval from your mortgage servicer to sell your home, but it can help to notify them of your plans.
Find a housing counselor to talk about this option
Request approval for a short sale
Consider asking for approval on a short 
```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-cant-pay-options.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/if-i-cant-pay-my-mortgage-loan-what-are-my-options-en-268/
Retrieved: 2026-11-30T08:05:34.406387Z
HTTP: 200

If I can’t pay my mortgage loan, what are my options? | Consumer Financial Protection Bureau
Skip to main content
last reviewed: AUG 28, 2026
If I can’t pay my mortgage loan, what are my options?
If you can’t pay your mortgage or are worried about missing a mortgage payment, call your mortgage servicer right away. You should also contact a HUD-approved housing counseling agency to get free, expert assistance on avoiding foreclosure.
How to get options if I can't pay my mortgage loan
First, call your mortgage servicer
Find the telephone number for your mortgage servicer by looking on your monthly mortgage loan statement, in your mortgage loan coupon book from your lender, or on your mortgage servicer’s website. If you don’t know the name of your mortgage servicer, contact a HUD-approved housing counseling agency for help.
When you call your mortgage servicer, be prepared to explain:
Why you are unable to make your payment
Whether the problem is temporary or permanent
Details about your income, expenses and other assets like cash in the bank
If you are a servicemember and have received permanent change of station (PCS) orders (this is important to mention, because you could qualify for loss mitigation options because of your military move)
Fill out a mortgage assistance application, if your servicer gives you one
Many mortgage servicers have programs to help people avoid foreclosure. Your mortgage servicer assesses your application and considers the options that could be available to you. They tell you what loss mitigation options, if any, they can offer you.
Call a HUD-approved housing counseling agency
Through the
Department of Housing and Urban Development
(HUD), you can find an agency to help you. The counselor can:
Discuss your situation and whether you qualify for any programs or additional help
Help you understand the loss mitigation options your servicer offers and which options might work best for you
Guide you through the process of working with your servicer and any other programs and paperwork you may need
Help you at little or no cost with budgeting, credit card debt, or other money problems that may be making it hard to pay your mortgage
Look up a HUD-approved housing counseling agency in your area.
Or, call the
HOPE™ Hotline
, 24 hours a day, seven days a week, at (888) 995-HOPE (4673).
If you are facing imminent foreclosure or have been served with legal papers, you might also need to
consult an attorney
.
Tip
Use our
checklist
for more information on how to avoid foreclosure.
What options might be available?
Some options that your servicer might make available include:
Refinance
Get a
loan modification
Work out a
repayment plan
Get
forbearance
Short-sell
your home
Give your home back to your lender through a “
deed-in-lieu of foreclosure
”
Watch out for scams
A HUD-approved housing counseling agency can help you figure out which available options may work best for you. You don’t have to pay anyone to help you avoid foreclosure. The help you need is available at no cost to you from your servicer, or through a HUD-approved housing counseling agency.
Foreclosure scammers might tell you they’ll save your home from foreclosure, when they’re really just taking your money.
Watch for these scam warning signs:
You’re asked to pay upfront for help
The company guarantees it will g
```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-key-terms.txt`
```
URL: https://www.consumerfinance.gov/consumer-tools/mortgages/answers/key-terms/
Retrieved: 2026-11-30T08:05:34.797642Z
HTTP: 200

Mortgage answers | Consumer Financial Protection Bureau
Skip to main content
Mortgages key terms
5/1 Adjustable Rate Mortgage
A 5/1 adjustable rate mortgage (ARM) or 5-year ARM is a mortgage loan where “5” is the number of years your initial interest rate will stay fixed. The “1” represents how often your interest rate will adjust after the initial five-year period ends. The most common fixed periods are 3, 5, 7, and 10 years and “1,” is the most common adjustment period. It’s important to carefully read the contract and ask questions if you’re considering an ARM.
Learn more about how adjustable rates change
.
Ability-to-repay rule
The ability-to-repay rule is the reasonable and good faith determination most mortgage lenders are required to make that you are able to pay back the loan.
Read more
Adjustable Rate Mortgage (ARM)
An adjustable rate mortgage (ARM) is a type of loan for which the interest rate can change, usually in relation to an index interest rate. Your monthly payment will go up or down depending on the loan’s introductory period, rate caps, and the index interest rate. With an ARM, the interest rate and monthly payment may start out lower than for a fixed-rate mortgage, but both the interest rate and monthly payment can increase substantially.
Learn more about
how ARMs work and what to consider
.
Amortization
Amortization means paying off a loan with regular payments over time, so that the amount you owe decreases with each payment. Most home loans amortize, but some mortgage loans do not fully amortize, meaning that you would still owe money after making all of your payments.
Some home loans allow payments that cover only the amount of interest due, or an amount less than the interest due. If payments are less than the amount of interest due each month, the mortgage balance will grow rather than decrease.  This is called negative amortization. Other loan programs that do not amortize fully during the loan may require a large, lump sum “balloon” payment at the end of the loan term. Be sure you know what type of loan you are getting.
Learn more about the homebuying process
.
Amount financed
It means the amount of money you are borrowing from the lender, minus most of the upfront fees the lender is charging you.
Read more
Annual income
Annual income is a factor in a mortgage loan application and generally refers to your total earned, pre-tax income over a year. Annual income may include income from full-time or part-time work, self-employment, tips, commissions, overtime, bonuses, or other sources.  A lender will use information about your annual income and your existing monthly debts to determine if you have the ability to repay the loan.
Whether a lender will rely upon a specific income source or amount when considering you for a loan will often depend upon whether you can reasonably expect the income to continue.
Learn more about why your ability to repay is important to lenders
.
Annual Percentage Rate (APR)
An annual percentage rate (APR) is a broader measure of the cost of borrowing money than the interest rate. The APR reflects the interest rate, any points, mortgage broker fees, and other charges that you pay to get the loan. For that reason, your APR is usually higher than your interest rate.
Learn how to compare APRs
Appraisal fee
An appraisal fee is the cost of a home appraisal of a house you plan to buy or already own. Home appraisals provide an independent assessment of the value of the property. In most cases, the selection of the appraiser and any associated costs is up to your lender.
Learn more about the homebuying process
.
Automatic payment
Automatic payments allow you to set up recurring mortgage payments through your bank. Automatic payments can be a convenient way to make sure that you make your payments on time.
Balloon loan
For mortgages, a balloon loan means that the loan has a larger-than-usual, one-time payment, typically at the end of the loan term. This one-time payment is called a “balloon payment, and it is higher than your other payments, sometimes much higher. If you cannot pay the balloon amount, you might have to refinance, sell your home, or face foreclosure.
Find out why balloon loans might be risky
.
Bi-weekly payment
In a bi-weekly payment plan, the mortgage servicer is collecting half of your monthly payment every two weeks, resulting i
```

## Row Constraints From Run Owner (Binding, Data Only)
- Basis is reported/primary-source only. No testing claims, no "In our internal testing", no (Tested YYYY), no tested byline or method. No client, operator or medical-practice experience record applies to this topic: do not use the Matched First-Party records or the Practical Workload block (not applicable).
- Cite or state only text present in the captured source excerpts below. No credit-score point figures, rate numbers, percentages, dollar amounts, durations or statistics that are not quoted in those captures. No ranked business option; The Modern Wallet is never an option in the table.
- High-risk legal/financial topic: say state law varies, this is general information not legal or financial advice, and point readers to a HUD-approved housing counselor and/or a licensed attorney where the page's topic involves foreclosure or legal duties. State "What would change it" in the takeaway.
- Keep the reviewerNote to topic-relevant, non-legal-advice practical opinion with no invented anecdotes.
- A1 specific: CFPB captures give no credit-score points or how long foreclosure stays on a credit report; say those are not published in the cited pages and a HUD counselor or the reader's credit reports can answer. Deficiency suits and waivers are state-dependent. Keep "typically less expensive, take less time than foreclosure and can do less damage to credit" attributed to CFPB.
