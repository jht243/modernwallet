# Approved Page Assignment: `/compare/short-term-vs-long-term-disability-insurance` (`short-term-vs-long-term-disability-insurance`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** Short-Term vs Long-Term Disability Insurance: How They Differ
- **Page Type / Format / Medium:** comparison | comparison table/database - head-to-head comparison with finite rows, no sourced inputs for a calculator | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the difference between short-term and long-term disability insurance?
- **Working Answer (Col 11):** Pick: short-term disability bridges the first weeks to months of an off-work illness or injury (BLS: typically 6 to 12 months), while long-term disability takes over after a waiting period and can pay for years (NAIC: often begins about six months after onset); most people who have only one should check whether the long-term plan exists, because gap coverage is the usual problem. Shape: two-tier comparison with boundary.
- **Answer Placement (Col 12):** Section 1: Short-Term vs Long-Term Disability at a Glance

## Demand & Differentiation Context
- **Problem / Gap:** No page answers 'short term vs long term disability' (1,300/mo KD 30, semrush, 2026-11-30); Only an unrelated military disability pay tax guide and benefits pages; coverage lookup returned no matching page.
- **Keyword Evidence:** "Primary 'short term vs long term disability': 1,300/mo KD 30 (SEMRUSH us, measured, checked 2026-11-30; high confidence). Raw: research/keyword-volumes.json. Provider: volume=semrush, kd=semrush."
- **Why New Page / Angle:** Only an unrelated military disability pay tax guide and benefits pages; coverage lookup returned no matching page. Checked git history for the slug and topic: no prior commits touch /compare/short-term-vs-long-term-disability-insurance. Net-new page needed for the head-to-head intent.
- **Intent-Based Our Takeaway:** "Pick: short-term disability bridges the first weeks to months of an off-work illness or injury (BLS: typically 6 to 12 months), while long-term disability takes over after a waiting period and can pay for years (NAIC: often begins about six months after onset); most people who have only one should check whether the long-term plan exists, because gap coverage is the usual problem. What would change it: a different state rule, lender or plan terms; consult a qualified professional."

## Eligible Internal & Testing Evidence Pool for Page Type `regulated-legal-or-financial` (Unranked — Choose Best Option or Combine Multiple)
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
  - Former U.S. Army Captain (Military Intelligence, 35D, 2009-2020): Horn of Africa political/economic/threat intelligence; trained 50+ Ugandan and 20+ Tanzanian military officers for Somalia and DRC deployments
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/short-term-vs-long-term-disability-insurance" --note "<fresh 2-sentence quote>"`.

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
    "id": "example-035",
    "publicDescription": "A merchant-cash-advance investment business",
    "relationship": "Client projects",
    "topic": "Finance operations",
    "workSummary": "Accounting engine for merchant-cash-advance data: uploads, validation, journal entries and QuickBooks export. Signed project agreements and sign-off folders are present.",
    "possibleUses": "Keeping accounting calculations predictable; converting different vendors’ files into consistent QuickBooks entries, with checks and a record of each step.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A merchant-cash-advance investment business, we saw this exact workflow bottleneck around finance operations...\" or \"As we saw working with A merchant-cash-advance investment business, a tool like this fits best when...\"",
    "outcomeLeads": []
  },
  {
    "id": "group-smb-founders",
    "publicDescription": "Over 50 small business founders and operators across medical, legal, finance, hospitality, real estate, retail, and tech",
    "relationship": "Unnamed client groups",
    "topic": "Small business founder finance, investing, cash-flow tradeoffs, bandwidth & career-stage patterns",
    "workSummary": "Owner-supplied experience (2026-11-25): direct operational, automation, and advisory work with over 50 small business founders and operators across independent doctor's offices, law firms, finance and lending firms, hospitality, construction/HOA boards, wellness/retail, multi-business executives, and tech/gaming companies.",
    "possibleUses": "Wide-and-deep personal-finance, investing, dividend stocks vs S&P 500 index fund, ETF, tax-drag, retirement, cash-flow, and tool-selection commentary comparing how different business types (such as time-poor high-bracket doctors and lawyers vs. seasonal/lumpy-cash-flow owners vs. multi-business executives) and career/age stages (accumulation-phase founders vs. exit-minded or near-retiree owners) weigh simplicity, cash yield, concentration risk, and total return.",
    "limits": "Keep all clients and founders strictly anonymous (never invent client names, fake survey percentages, or unstated portfolio returns). Frame patterns as qualitative operator observations paired with transparent educational math, never individualized investment, tax, or legal advice.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with over 50 small business founders and operators across medical, legal, finance, hospitality, real estate, retail, and tech, we saw this exact workflow bottleneck around small business founder finance, investing, cash-flow tradeoffs, bandwidth & career-stage patterns...\" or \"As we saw working with over 50 small business founders and operators across medical, legal, finance, hospitality, real estate, retail, and tech, a tool like this fits best when...\"",
    "outcomeLeads": []
  }
]
```

## Approved Section Outline
1. **Short-Term vs Long-Term Disability at a Glance** — Opening answer
2. **How long each pays and when it starts** — BLS and NAIC durations, waiting period
3. **How much it pays and who has access** — About 60% replacement typical per NAIC; BLS access shares
4. **Policy terms to compare** — Definition of disability, benefit period, renewability, tax treatment
5. **Social Security and other income interactions** — SSA one-year duration standard cited via NAIC summary
6. **FAQ** — PAA questions

## Approved Internal Outbound Links
- {"source": "/compare/short-term-vs-long-term-disability-insurance", "target": "/guides/first-time-estate-planning", "section": "Protect your income and your family", "anchor": "estate planning basics", "purpose": "Reader navigation to the direct answer", "inspection": {"path": "src/data/guides.ts", "sha256": "0aed1c56fcabbee36966f9fda2e9d1e17e7df230b670b6779faeb6abda6ba9d7"}}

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
  "route": "/compare/short-term-vs-long-term-disability-insurance",
  "readerQuestion": "What is the difference between short-term and long-term disability insurance?",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/approval-manifest.json",
      "sha256": "e7edadb51e16bb9b2a38146bc4f2813783a9a27d6a2aaa35bf9a935f4e704e4b"
    },
    "review": {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/chart-review.json",
      "sha256": "dd54986bd36aeeb95655c28858ea4d9d253578b6fee85907a3b685f18eec2216"
    },
    "actionId": "A2"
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
  "decisionGap": "Readers cannot tell how long each coverage pays, when long-term coverage starts, and whether a gap exists, because commonly cited ranges differ by source.",
  "finding": "Two federal-adjacent consumer sources, captured only as summaries, describe short-term disability as the shorter bridge (BLS summary: typically up to 6 to 12 months of pay per disability; NAIC summary: typically three to six months of partial salary) and long-term disability as starting after a waiting period (NAIC summary: generally about six months after disability) and lasting years, sometimes to retirement age. The ranges differ, so the page presents them as varying by plan and attributes each to its source.",
  "conditions": "Plan terms control duration, waiting period, definition of disability and benefit amount; both sources are summary captures, not verbatim, so figures are hedged and attributed; not every worker has either plan.",
  "whatWouldChange": "Verbatim BLS or NAIC text with different figures, a specific employer or insurer policy, or Social Security disability eligibility rules for the reader's case.",
  "caseSelection": {
    "path": "reports/mindmap-pass/runs/2026-11-30-comparison/evidence-b1/short-term-vs-long-term-disability-insurance/cases.json",
    "sha256": "1c68291b0c08eee2c2419276b82680cc752ca42eb5a834e82493f6f1ee150a6b"
  },
  "caseDecisions": "cases.json candidates list is empty; no client or experience record applied.",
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
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/bls-ted-disability-summary.txt",
      "sha256": "e80c5ac9b19f908e37b188f7cc3f22bf38dc075b1fde2009c9c467a8fe92942e"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/naic-disability-summary.txt",
      "sha256": "0499b10af1a7cb1eed9407aefa2613b2a16ff399bae301fdeef573e9e73633bd"
    }
  ],
  "whyNoQuantitativeAnalysis": "Primary-source descriptive facts answer the difference; the captures contain no sourced inputs for a calculation and the 60% replacement figure is not verified, so no modeling is performed.",
  "reasoning": "bls-ted-disability-summary.txt and naic-disability-summary.txt are summary-only captures (flagged not verbatim). The page may state only what they say, attributed and hedged, present the 6-12 vs 3-6 month conflict as varying, omit access percentages and the 60% replacement, and tell readers to check plan documents and a licensed professional."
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
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/bls-ted-disability-summary.txt`
```
URL: https://www.bls.gov/opub/ted/2020/short-term-and-long-term-disability-insurance-for-civilian-workers-in-2020.htm
Retrieved: 2026-11-30T08:30:00Z
CAPTURE TYPE: summary only, not verbatim; scraper blocked. WRITE/AUDIT must re-verify or hedge.

BLS Economics Daily 2020-12-31 (WebFetch summary, NOT verbatim; origin blocks scraper HTTP 403). Benefits for non-work-related illness/injury. Short-term plans pay per disability, typically 6 to 12 months. Long-term plans pay monthly benefits for employees unable to work for an extended time, after a waiting period or once other benefits end. March 2020 access: 40% of civilian workers short-term, 35% long-term. Short-term access 19% lowest wage quartile to 55% highest; long-term 9% to 59%. About 15% contributed to short-term plans, 6% to long-term. Source: BLS NCS Benefits.

```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/naic-disability-summary.txt`
```
URL: https://content.naic.org/article/consumer-insight-simplifying-complications-disability-insurance
Retrieved: 2026-11-30T08:30:00Z
CAPTURE TYPE: summary only, not verbatim; scraper blocked. WRITE/AUDIT must re-verify or hedge.

NAIC 'Simplifying the Complications of Disability Insurance' May 2019 (WebFetch summary, NOT verbatim; origin blocks scraper). Short-term typically replaces part of salary for three to six months. Long-term generally starts six months after disability, can last years, sometimes until retirement age. Typical benefit about 60% of pre-disability income. Terms to compare: definition of disability, partial disability, conditions covered, residual benefits, benefit amount, waiting period, benefit length, inflation protection, waiver of premium, renewability, tax treatment. Social Security disability requires condition expected to last at least one year or be terminal, plus earnings requirements; processing can take months.

```

## Row Constraints From Run Owner (Binding, Data Only)
- Basis is reported/primary-source only. No testing claims, no "In our internal testing", no (Tested YYYY), no tested byline or method. No client, operator or medical-practice experience record applies to this topic: do not use the Matched First-Party records or the Practical Workload block (not applicable).
- Cite or state only text present in the captured source excerpts below. No credit-score point figures, rate numbers, percentages, dollar amounts, durations or statistics that are not quoted in those captures. No ranked business option; The Modern Wallet is never an option in the table.
- High-risk legal/financial topic: say state law varies, this is general information not legal or financial advice, and point readers to a HUD-approved housing counselor and/or a licensed attorney where the page's topic involves foreclosure or legal duties. State "What would change it" in the takeaway.
- Keep the reviewerNote to topic-relevant, non-legal-advice practical opinion with no invented anecdotes.
- A2 specific: the BLS and NAIC captures are SUMMARIES, not verbatim. Attribute every duration to its source with hedging ("according to a BLS summary", "NAIC consumer guidance describes"), present the BLS 6 to 12 month and NAIC three to six month short-term ranges as differing by source and plan, or say "weeks to about a year". Do NOT state access percentages, the roughly 60% income replacement, or Social Security durations as fact; at most mention that Social Security disability has separate rules and to check ssa.gov (no URL beyond the allowed list; omit link). Tell readers to check their own plan documents, HR benefits office and a licensed insurance professional.
