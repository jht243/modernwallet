# Approved Page Assignment: `/alternatives/better-mortgage/` (`better-mortgage`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Better Mortgage Alternatives: Fees and Terms Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Better Mortgage for a home loan? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** SoFi, Chase, Navy Federal, Veterans United, loanDepot and U.S. Bank are Better Mortgage alternatives. Better publishes no standard origination fee or purchase rate (quote-based), while SoFi lists a $1,495 origination fee and a 3% minimum down payment for eligible first-time buyers, which is $12,000 on a $400,000 home, against $20,000 at SoFi's 5% minimum for other buyers.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "better mortgage alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"better mortgage alternatives\" checked 2026-12-08."
- **Why New Page / Angle:** No existing site route covers /alternatives/better-mortgage/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "SoFi, Chase, Navy Federal, Veterans United, loanDepot and U.S. Bank are Better Mortgage alternatives. Better publishes no standard origination fee or purchase rate (quote-based), while SoFi lists a $1,495 origination fee and a 3% minimum down payment for eligible first-time buyers, which is $12,000 on a $400,000 home, against $20,000 at SoFi's 5% minimum for other buyers."

## Eligible Internal & Testing Evidence Pool for Page Type `alternatives-evaluation` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs/timelines where multi-scenario break-even or deployment math clarifies the choice.
- **`interactive_tool_or_calculator` (Interactive Calculator / Decision Widget):** Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.

## Generate Fresh Page-Specific Reviewer Note (Required — Jonathan Teplitsky)
- **Label:** `Publisher's Take` · **Angle:** Harvard Business School MBA, Amazon/Uber Operating Leader & Licensed Florida Real Estate Agent (#3440355)
- **Verified Career Lines (use ONLY these facts; never invent anecdotes, never cite Dapper Labs, and never restate vendor sticker prices—name a post-month-1 friction point or, on news/claim-ledger pages, which unverified claim or missing price/spec readers should wait on before acting; numbers are optional):**
  - Harvard Business School MBA (2014-2016); B.A. Defense Language Institute Foreign Language Center (2013-2014)
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Intelligence Analyst, U.S. Department of Homeland Security (2011-2012): evidence-based conflict analysis supporting FBI/DHS agents, federal agencies, and U.S. courts
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/better-mortgage/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/mortgage/down-payment-calculator",
    "title": "Down Payment Calculator",
    "placementInstruction": "Link and call out `/mortgage/down-payment-calculator` (Down Payment Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/mortgage/home-affordability-calculator",
    "title": "Home Affordability Calculator: How Much House Can I Afford?",
    "placementInstruction": "Link and call out `/mortgage/home-affordability-calculator` (Home Affordability Calculator: How Much House Can I Afford?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/extra-payment-calculator",
    "title": "Auto Loan Extra Payment Calculator",
    "placementInstruction": "Link and call out `/auto-loan/extra-payment-calculator` (Auto Loan Extra Payment Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  }
]
```

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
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
  },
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
  }
]
```

## Mandatory 5-Signal Internal Proof Precheck Contract (Enforced on Round-1 `precheck-drafts`)
1. **Paragraph-1 Concrete Numeric Hook WITH Unit (`P1_CONCRETE_NUMBER_RE`):** `introText[0]` (and BOTH `summary` <= 160 chars AND the opening `<p>` of `body_html` when splicing `data/explainers/<slug>.json`) MUST include at least one concrete verified number + unit (`$`, `%`, `days`, `months`, `years`, `hours`, `GB`, `tok/s`, `4B/8B parameter`, etc.; bare statute citations like `10 U.S.C. 2890`, bare unitless scores, and calendar years `19xx`/`20xx` do NOT count).
2. **Top-Half (`<= 45%` offset, `< 40%` target) `>= 160` Word (`180–240` target; `>= 180` on `/companies/*`) 3-Scenario Comparison Model:** Place a 3-scenario internal cost, workload, specification, procurement, or travel-advisory model + structured `table` in Section 1, 2, or 3 grounded 100% in verified primary `SOURCE` facts (zero fabricated hands-on tests).
3. **Explicit Walk-Away Counterexample (`COUNTEREXAMPLE_RE`):** Include `"When to walk away (counterexample): Walk away if..."` / `"Skip <option> if/when..."` / `"when not to use"` / `"what would change our answer"` inside the top-half scenario breakdown.
4. **Matched Site Calculator Link & Wired *Publisher's Take*:** Link any matched site calculator prominently near the scenario table, and on non-medical sites include + register a fresh 2-sentence (`>= 18` words) *Publisher's Take* (`register-reviewer-note`).
5. **Forbidden Loopholes & Excuses:** NEVER emit standalone generic company/doc-reading taglines (`tagline-only-proof`) and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, `"nothing to calculate"`, or `"records dated, sourced facts about one entity"` on guides, explainers, `/companies/*` profiles, or `/countries/*` safety guides.

## Approved Section Outline
1. **Best Better Mortgage Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **SoFi: Pricing, Caps, and Tradeoffs vs. Better Mortgage** — Verified SoFi tiers, hard limits, ideal fit, and where Better Mortgage still wins
3. **Chase: Pricing, Caps, and Tradeoffs vs. Better Mortgage** — Verified Chase tiers, hard limits, ideal fit, and where Better Mortgage still wins
4. **Navy Federal: Pricing, Caps, and Tradeoffs vs. Better Mortgage** — Verified Navy Federal tiers, hard limits, ideal fit, and where Better Mortgage still wins
5. **Veterans United: Pricing, Caps, and Tradeoffs vs. Better Mortgage** — Verified Veterans United tiers, hard limits, ideal fit, and where Better Mortgage still wins
6. **loanDepot: Pricing, Caps, and Tradeoffs vs. Better Mortgage** — Verified loanDepot tiers, hard limits, ideal fit, and where Better Mortgage still wins
7. **U.S. Bank: Pricing, Caps, and Tradeoffs vs. Better Mortgage** — Verified U.S. Bank tiers, hard limits, ideal fit, and where Better Mortgage still wins
8. **How to Choose a Better Mortgage Alternative** — Concrete buyer decision criteria and hidden overage traps
9. **When Better Mortgage Is Still the Better Fit** — Explicit counterexample and retention scenarios
10. **Who This Is Not For** — Clear scope boundaries
11. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/better-mortgage/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/better-mortgage/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"reported"` (no executed multi-vendor benchmark script in `evidence.json`): NEVER claim hands-on product execution (`"In our internal testing"`, `"we tested"`, or `(Tested YYYY)`), NEVER emit a standalone generic company/doc-reading tagline without substantive internal proof (`tagline-only proof` = `empty`), and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"`. On every non-exempt guide, explainer, `/companies/*` profile, or `/countries/*` safety guide, include a Paragraph-1 concrete numeric hook WITH unit AND a top-half (`<= 40%` offset) 180-240w (`>= 160w`; `>= 180w` on `/companies/*`) 3-scenario cost, specification, procurement, migration/workload, or travel-advisory model + structured `table` + explicit walk-away counterexample grounded strictly in verified `SOURCE` facts (with zero invented prices or fabricated client engagements).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/better-mortgage/",
  "readerQuestion": "What can I use instead of Better Mortgage for a home loan? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/approval-manifest.json",
      "sha256": "02cc1910799d0757912ea1d5790d81d85512176bcfe7f245280de6cfc8717960"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/chart-review.json",
      "sha256": "745fea5059364857e3ad872437eceb34c610d6d6e515274d20a235c05d6b012f"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Better Mortgage options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Three pre-computed team/workload scenarios answer the switching math faster without widget friction."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static scannable tables communicate pricing thresholds immediately."
    }
  },
  "basis": "reported",
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Better Mortgage, SoFi, Chase.",
  "finding": "SoFi, Chase, Navy Federal, Veterans United, loanDepot and U.S. Bank are Better Mortgage alternatives. Better publishes no standard origination fee or purchase rate (quote-based), while SoFi lists a $1,495 origination fee and a 3% minimum down payment for eligible first-time buyers, which is $12,000 on a $400,000 home, against $20,000 at SoFi's 5% minimum for other buyers.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-08.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Better Mortgage, SoFi, Chase shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "Better is not out of the running on cost: its published fee terms are quote-based, so the comparison cannot be settled from list prices. SoFi's $1,495 origination fee ($995 after one $500 discount, $495 after two) is a published number Better does not match with one, 3% minimum down payments apply only to qualifying first-time buyers ($12,000 on $400,000), and the $0-down options at Navy Federal, Veterans United, loanDepot and U.S. Bank apply only to eligible service members and veterans.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/better-mortgage/cases.json",
    "sha256": "6b8b46c8dd34efb9fa1b543a45a6ce89c13ebdec3bccdeb8ecdbe16214f75d32"
  },
  "caseSearchContext": [],
  "caseDecisions": "Searched first-party catalog for relevant anonymous operator/client context; numerical rankings rely strictly on verified pricing/benchmark artifacts.",
  "caseUses": [],
  "comparisons": [],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/better-mortgage-benchmark-vendors.json",
      "sha256": "4058990fef16573439e66d963f50e9f9f8ede47c43cf0d981b44be60b1ca6ba6"
    },
    {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/better-mortgage/benchmark-inputs.json",
      "sha256": "06d3966211969e2ff5c1fc5d64b39c7dc6a2b65989af0421dc779f497822fc6e"
    }
  ],
  "whyNoQuantitativeAnalysis": "Fewer than two options publish comparable self-serve numerical pricing/rates; stepping down cleanly to Rung 4 primary-source capability scenario evaluation without fabricating unpriced dollar numbers.",
  "reasoning": "Compared documented primary-source capabilities, deployment tiers, and procurement trade-offs across three buyer scenarios (Scenario 1: pilot/small-team evaluation, Scenario 2: mid-market production deployment, Scenario 3: enterprise/regulated boundary) paired with an explicit walk-away counterexample grounded in verified vendor documentation."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-08/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-08

1. Target `/alternatives/better-mortgage/` — Better Mortgage Alternatives: Fees and Terms Compared: What can I use instead of Better Mortgage for a home loan? [verb-only — no PAA, no completions]
2. Target `/alternatives/firstrade/` — Firstrade Alternatives: Trading Fees Compared: What can I use instead of Firstrade for stock and options trading? [verb-only — no PAA, no completions]
3. Target `/alternatives/lili/` — Lili Alternatives: Business Banking Plans Compared: What can I use instead of Lili for small business banking? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-08/mindmap/research/sources/better-mortgage-vendors.json`
```
{
  "retrievedAt": "2026-12-08T00:00:00Z",
  "subject": "Better Mortgage",
  "officialUrl": "https://better.com/",
  "vendors": [
    {
      "name": "Better Mortgage",
      "planName": "Home purchase and home equity",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want to apply online and compare a personalized quote",
      "notes": "Mortgage rates and fees are quote-based with no public price; the static pages publish no origination fee or minimum purchase down payment. Home equity: HELOC and home equity loan from $50,000 to $500,000, minimum credit score 680, borrow up to 90% of home value, primary residence, second home or investment property; a HELOC requires drawing at least $50,000 or 75% of the credit limit, whichever is greater, at funding; published home equity loan example: $100,000 30-year fixed at 8.625% (8.705% APR) with 0.7 point ($730.10) paid at closing and a $777 monthly payment; HELOC not available in TX, home equity loan not available in MN; the rates page example: $350,000 30-year fixed at 6% is $2,098 a month and at 5.5% is $1,987 a month for principal and interest.",
      "limits": "",
      "sourceUrl": "https://better.com/home-equity",
      "modeled": false
    },
    {
      "name": "SoFi",
      "planName": "Conforming purchase loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "first-time buyers who want a published origination fee and a 3% down option",
      "notes": "Minimum 3% down payment for qualifying first-time homebuyers and 5% minimum for other borrowers on conforming loans; PMI required above 80% loan-to-value; FHA minimum down payment 3.5%; standard origination fee $1,495 with a one-time $500 member discount and a further $500 discount for SoFi Plus, direct deposit or $5,000 in qualifying deposits (no origination fee on VA loans or any home loan in Texas); minimum loan amount $75,000; average purchase close of 32 days as SoFi reports; down payment at 3% is $3,000 per $100,000 of price; cash down at 3%: $6,000 on a $200,000 home, $12,000 on $400,000, $18,000 on $600,000; at SoFi's 5% minimum for other borrowers: $10,000, $20,000, $30,000; at FHA 3.5%: $7,000, $14,000, $21,000",
      "limits": "",
      "sourceUrl": "https://www.sofi.com/home-loans/",
      "modeled": false
    },
    {
      "name": "Chase",
      "planName": "Home lending",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who already bank with Chase and want a branch option",
      "notes": "Down payments as low as 3%; FHA and VA loans offered; rate, points and APR depend on state, loan amount, loan type, occupancy, loan-to-value and credit score; down payment at 3% is $3,000 per $100,000 of price; cash down at 3%: $6,000 on a $200,000 home, $12,000 on $400,000, $18,000 on $600,000",
      "limits": "",
      "sourceUrl": "https://www.chase.com/personal/mortgage",
      "modeled": false
    },
    {
      "name": "Navy Federal",
      "planName": "VA and conventional mortgage",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "military member
```
### `reports/alternatives-daily/2026-12-08/mindmap/research/sources/better-mortgage-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-08T16:44:33Z",
  "route": "/alternatives/better-mortgage/",
  "subject": "Better Mortgage",
  "officialUrl": "https://better.com/",
  "vendors": [
    {
      "name": "Better Mortgage",
      "planName": "Home purchase and home equity",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want to apply online and compare a personalized quote",
      "notes": "Mortgage rates and fees are quote-based with no public price; the static pages publish no origination fee or minimum purchase down payment. Home equity: HELOC and home equity loan from $50,000 to $500,000, minimum credit score 680, borrow up to 90% of home value, primary residence, second home or investment property; a HELOC requires drawing at least $50,000 or 75% of the credit limit, whichever is greater, at funding; published home equity loan example: $100,000 30-year fixed at 8.625% (8.705% APR) with 0.7 point ($730.10) paid at closing and a $777 monthly payment; HELOC not available in TX, home equity loan not available in MN; the rates page example: $350,000 30-year fixed at 6% is $2,098 a month and at 5.5% is $1,987 a month for principal and interest.",
      "limits": "",
      "sourceUrl": "https://better.com/home-equity",
      "modeled": false
    },
    {
      "name": "SoFi",
      "planName": "Conforming purchase loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "first-time buyers who want a published origination fee and a 3% down option",
      "notes": "Minimum 3% down payment for qualifying first-time homebuyers and 5% minimum for other borrowers on conforming loans; PMI required above 80% loan-to-value; FHA minimum down payment 3.5%; standard origination fee $1,495 with a one-time $500 member discount and a further $500 discount for SoFi Plus, direct deposit or $5,000 in qualifying deposits (no origination fee on VA loans or any home loan in Texas); minimum loan amount $75,000; average purchase close of 32 days as SoFi reports; down payment at 3% is $3,000 per $100,000 of price; cash down at 3%: $6,000 on a $200,000 home, $12,000 on $400,000, $18,000 on $600,000; at SoFi's 5% minimum for other borrowers: $10,000, $20,000, $30,000; at FHA 3.5%: $7,000, $14,000, $21,000",
      "limits": "",
      "sourceUrl": "https://www.sofi.com/home-loans/",
      "modeled": false
    },
    {
      "name": "Chase",
      "planName": "Home lending",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who already bank with Chase and want a branch option",
      "notes": "Down payments as low as 3%; FHA and VA loans offered; rate, points and APR depend on state, loan amount, loan type, occupancy, loan-to-value and credit score; down payment at 3% is $3,000 per $100,000 of price; cash down at 3%: $6,000 on a $200,000 home, $12,000 on $400,000, $18,000 on $600,000",
      "limits": "",
      "sourceUrl": "https://www.chase.com/personal/mortgage",
      "modeled": false
    },
    {
      "name": "Navy Federal",
      "planName": "VA and conventional mortgage",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "military members, veterans and families who are credit union members",
      "notes": "Loan options with no down payment (VA); advertised VA rate as low as 6.000% with 6.665% APR and conventional fixed as low as 6.125% with 6.323% APR; the conventional advertised rate assumes a 15-year fixed, single-family primary residence, 720 FICO and 20% down up to the conforming limit; requires credit union membership; $0 down applies to the VA option for eligible borrowers; $0 down for eligible borrowers on $200,000, $400,000 and $600,000 homes",
      "limits": "",
      "sourceUrl": "https://www.navyfederal.org/loans-cards/mortgage.html",
      "modeled": false
    },
    {
      "name": "Veterans United",
      "planName": "VA home loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "eligible veterans and service members who want a VA-focused lend
```
### `reports/alternatives-daily/2026-12-08/mindmap/research/sources/firstrade-vendors.json`
```
{
  "retrievedAt": "2026-12-08T00:00:00Z",
  "subject": "Firstrade",
  "officialUrl": "https://www.firstrade.com/",
  "vendors": [
    {
      "name": "Firstrade",
      "planName": "Online trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "self-directed traders who want $0 stock and options contract fees",
      "notes": "$0 commission on online stocks, ETFs and options with $0 contract fees and $0 exercise and assignment fees; mutual funds free; no minimums and no inactivity fees; broker-assisted orders $19.95 for stocks and ETFs, options $19.95 plus $0.50 per contract; Primary market CDs $30; Treasuries and bonds on a net yield basis; short-term mutual fund redemption fee $19.95; SEC fee $20.60 per million dollars on sells as of April 6, 2026; Options Regulatory Fee $0.02 per contract (Apex Clearing); SIPC coverage up to $500,000 plus an additional policy up to $37.5 million; extended hours 7am to 8pm ET weekdays and overnight 8pm to 4am ET Sunday to Friday",
      "limits": "",
      "sourceUrl": "https://www.firstrade.com/content/en-us/pricing",
      "modeled": true
    },
    {
      "name": "Charles Schwab",
      "planName": "Schwab online trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "investors who want one firm for trading, banking and research",
      "notes": "$0 online stock trades and $0 base commission plus $0.65 per options contract; $0.65 per contract plus a $25 service charge for broker-assisted options; futures options $2.25 per contract",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/pricing",
      "modeled": true
    },
    {
      "name": "Fidelity",
      "planName": "Fidelity online trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "investors who want Fidelity funds and research with $0 stock trades",
      "notes": "$0 commissions for online U.S. stock and ETF trades; options $0 commission with a $0.65 per contract fee (buy-to-close orders of $0.65 or less are $0); Fidelity funds $0; no-transaction-fee non-Fidelity funds $0",
      "limits": "",
      "sourceUrl": "https://www.fidelity.com/trading/commissions-margin-rates",
      "modeled": true
    },
    {
      "name": "Merrill Edge",
      "planName": "Merrill Edge Self-Directed",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "investors who want Bank of America and Merrill account bundling",
      "notes": "Unlimited $0 online stock and ETF trades with no trade or balance minimums; unlimited $0 online option trades with $0.65 per contract fee",
      "limits": "",
      "sourceUrl": "https://www.merrilledge.com/pricing",
      "modeled": true
    },
    {
      "name": "Webull",
      "planName": "Webull trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "traders who want $0 commissions on U.S. stocks, ETFs and options on mobile",
      "notes": "$0 commission on stocks, ETFs and options listed on U.S. exchanges; $0.50 per co
```
