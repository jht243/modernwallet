# Approved Page Assignment: `/alternatives/prosper/` (`prosper`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Prosper Alternatives 2026: Rates and Fees Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Prosper for a personal loan? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Upgrade, Best Egg, Upstart, LendingClub, OneMain Financial and SoFi are Prosper alternatives. Prosper lists APRs of 8.99% to 35.99% with a 1% to 9.99% origination fee, so $10,000 loses $100 to $999 at funding, against 1.85% to 9.99% at Upgrade and 0.99% to 9.99% at Best Egg.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "prosper alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"prosper alternatives\" checked 2026-12-06."
- **Why New Page / Angle:** No existing site route covers /alternatives/prosper/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "Upgrade, Best Egg, Upstart, LendingClub, OneMain Financial and SoFi are Prosper alternatives. Prosper lists APRs of 8.99% to 35.99% with a 1% to 9.99% origination fee, so $10,000 loses $100 to $999 at funding, against 1.85% to 9.99% at Upgrade and 0.99% to 9.99% at Best Egg."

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
  - Founder & CEO, Layer3Labs (2020-2025): led 15 developers building AI/Web3 tools, marketplaces, and 17 games; grew B2C platform to 1.5M+ users with $0 marketing spend; advised Bowlero, NBCU, Jane Goodall Institute
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/prosper/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/auto-loan/car-affordability-calculator",
    "title": "Car Affordability Calculator: How Much Car Can I Afford?",
    "placementInstruction": "Link and call out `/auto-loan/car-affordability-calculator` (Car Affordability Calculator: How Much Car Can I Afford?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/estate-planning/prenup-cost-calculator",
    "title": "Prenup Cost Calculator: Attorney Fees by State",
    "placementInstruction": "Link and call out `/estate-planning/prenup-cost-calculator` (Prenup Cost Calculator: Attorney Fees by State) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/freelance-rate/day-rate-calculator",
    "title": "Day Rate Calculator: What to Charge Per Day",
    "placementInstruction": "Link and call out `/freelance-rate/day-rate-calculator` (Day Rate Calculator: What to Charge Per Day) prominently near your top-half scenario table so readers can test their own numbers."
  }
]
```

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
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
1. **Best Prosper Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Upgrade: Pricing, Caps, and Tradeoffs vs. Prosper** — Verified Upgrade tiers, hard limits, ideal fit, and where Prosper still wins
3. **Best Egg: Pricing, Caps, and Tradeoffs vs. Prosper** — Verified Best Egg tiers, hard limits, ideal fit, and where Prosper still wins
4. **Upstart: Pricing, Caps, and Tradeoffs vs. Prosper** — Verified Upstart tiers, hard limits, ideal fit, and where Prosper still wins
5. **LendingClub: Pricing, Caps, and Tradeoffs vs. Prosper** — Verified LendingClub tiers, hard limits, ideal fit, and where Prosper still wins
6. **OneMain Financial: Pricing, Caps, and Tradeoffs vs. Prosper** — Verified OneMain Financial tiers, hard limits, ideal fit, and where Prosper still wins
7. **SoFi: Pricing, Caps, and Tradeoffs vs. Prosper** — Verified SoFi tiers, hard limits, ideal fit, and where Prosper still wins
8. **How to Choose a Prosper Alternative** — Concrete buyer decision criteria and hidden overage traps
9. **When Prosper Is Still the Better Fit** — Explicit counterexample and retention scenarios
10. **Who This Is Not For** — Clear scope boundaries
11. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/prosper/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/prosper/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"reported"` (no executed multi-vendor benchmark script in `evidence.json`): NEVER claim hands-on product execution (`"In our internal testing"`, `"we tested"`, or `(Tested YYYY)`), NEVER emit a standalone generic company/doc-reading tagline without substantive internal proof (`tagline-only proof` = `empty`), and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"`. On every non-exempt guide, explainer, `/companies/*` profile, or `/countries/*` safety guide, include a Paragraph-1 concrete numeric hook WITH unit AND a top-half (`<= 40%` offset) 180-240w (`>= 160w`; `>= 180w` on `/companies/*`) 3-scenario cost, specification, procurement, migration/workload, or travel-advisory model + structured `table` + explicit walk-away counterexample grounded strictly in verified `SOURCE` facts (with zero invented prices or fabricated client engagements).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/prosper/",
  "readerQuestion": "What can I use instead of Prosper for a personal loan? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-06/mindmap/approval-manifest.json",
      "sha256": "7a614987281ff4c6df571354c9faf03043cb3d126c50c9a0a2ede4ead188ef03"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-06/mindmap/chart-review.json",
      "sha256": "9a164601616603a1098c89325d6b79bea69b3c7405fd629fcb61b1cbb4fb9b21"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Prosper options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Prosper, Upgrade, Best Egg.",
  "finding": "Upgrade, Best Egg, Upstart, LendingClub, OneMain Financial and SoFi are Prosper alternatives. Prosper lists APRs of 8.99% to 35.99% with a 1% to 9.99% origination fee, so $10,000 loses $100 to $999 at funding, against 1.85% to 9.99% at Upgrade and 0.99% to 9.99% at Best Egg.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-06.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Prosper, Upgrade, Best Egg shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "A lower fee percentage is not the whole price: on $10,000 the fee gap between Prosper's 1% floor and Upgrade's 1.85% floor is $85, but a 5-year term raises total interest far more than that, and the lowest published APRs go only to the strongest applicants.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-06/mindmap/evidence/prosper/cases.json",
    "sha256": "2c7e2216c8a511e672a075afb7d952764c66a2ef99ee2a49be32c71b8b253186"
  },
  "caseSearchContext": [],
  "caseDecisions": "Searched first-party catalog for relevant anonymous operator/client context; numerical rankings rely strictly on verified pricing/benchmark artifacts.",
  "caseUses": [],
  "comparisons": [],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-06/mindmap/research/sources/prosper-benchmark-vendors.json",
      "sha256": "de5bf88a250eb4f60e548ea5b482fcbc386f8aefc3bf5fe3990e6af33550467b"
    },
    {
      "path": "reports/alternatives-daily/2026-12-06/mindmap/evidence/prosper/benchmark-inputs.json",
      "sha256": "054ab6f3b5383883e52cdcc12a77d78164d9aaa1807bb6e66faa21a62decd598"
    }
  ],
  "whyNoQuantitativeAnalysis": "Fewer than two options publish comparable self-serve numerical pricing/rates; stepping down cleanly to Rung 4 primary-source capability scenario evaluation without fabricating unpriced dollar numbers.",
  "reasoning": "Compared documented primary-source capabilities, deployment tiers, and procurement trade-offs across three buyer scenarios (Scenario 1: pilot/small-team evaluation, Scenario 2: mid-market production deployment, Scenario 3: enterprise/regulated boundary) paired with an explicit walk-away counterexample grounded in verified vendor documentation."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-06/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-06

1. Target `/alternatives/prosper/` — Prosper Alternatives 2026: Rates and Fees Compared: What can I use instead of Prosper for a personal loan? [verb-only — no PAA, no completions]
2. Target `/alternatives/upgrade/` — Upgrade Alternatives 2026: Rates and Fees Compared: What can I use instead of Upgrade for a personal loan? [verb-only — no PAA, no completions]
3. Target `/alternatives/lendio/` — Lendio Alternatives 2026: Rates and Terms Compared: What can I use instead of Lendio for a small business loan? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-06/mindmap/research/sources/prosper-vendors.json`
```
{
  "retrievedAt": "2026-12-06T00:00:00Z",
  "subject": "Prosper",
  "officialUrl": "https://www.prosper.com/",
  "vendors": [
    {
      "name": "Prosper",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want a 2-to-6-year fixed-rate loan",
      "notes": "APRs 8.99%-35.99%; origination fee 1%-9.99% deducted from proceeds; terms 2-6 years; $2,000-$50,000; example: $10,000 over 3 years at 17.29% with an 8.99% fee is a 24.19% APR, $9,101 received, $357.97 a month",
      "limits": "",
      "sourceUrl": "https://www.prosper.com/personal-loans",
      "modeled": false
    },
    {
      "name": "Upgrade",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want terms up to 84 months",
      "notes": "APRs 7.74%-35.99%; origination fee 1.85%-9.99% deducted from proceeds; terms 24-84 months; up to $50,000; no prepayment fees",
      "limits": "",
      "sourceUrl": "https://www.upgrade.com/personal-loans/",
      "modeled": false
    },
    {
      "name": "Best Egg",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers comparing mid-size loans",
      "notes": "APRs 6.99%-35.99%; origination fee 0.99%-9.99% (at least 4.99% on terms of 4 years or longer); $2,000-$50,000; no prepayment fees",
      "limits": "",
      "sourceUrl": "https://www.bestegg.com/personal-loans/",
      "modeled": false
    },
    {
      "name": "Upstart",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want a large ceiling",
      "notes": "APRs 6.1%-35.99%; borrow $1,000-$75,000; 3 or 5 year terms; origination fee varies by state and loan; no prepayment fees",
      "limits": "",
      "sourceUrl": "https://www.upstart.com/personal-loans",
      "modeled": false
    },
    {
      "name": "LendingClub",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who also want banking",
      "notes": "APRs as low as 6.53% as published on its homepage; upper range not readable",
      "limits": "",
      "sourceUrl": "https://www.lendingclub.com/",
      "modeled": false
    },
    {
      "name": "OneMain Financial",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want fixed rates and 24-60 month terms",
      "notes": "fixed APRs 11.99%-35.99%; terms 24-60 months; origination fee flat $25-$500 or 1%-10%",
      "limits": "",
      "sourceUrl": "https://www.onemainfinancial.com/personal-loans",
      "modeled": false
    },
    {
      "name": "SoFi",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overag
```
### `reports/alternatives-daily/2026-12-06/mindmap/research/sources/prosper-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-06T16:40:57Z",
  "route": "/alternatives/prosper/",
  "subject": "Prosper",
  "officialUrl": "https://www.prosper.com/",
  "vendors": [
    {
      "name": "Prosper",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want a 2-to-6-year fixed-rate loan",
      "notes": "APRs 8.99%-35.99%; origination fee 1%-9.99% deducted from proceeds; terms 2-6 years; $2,000-$50,000; example: $10,000 over 3 years at 17.29% with an 8.99% fee is a 24.19% APR, $9,101 received, $357.97 a month",
      "limits": "",
      "sourceUrl": "https://www.prosper.com/personal-loans",
      "modeled": false
    },
    {
      "name": "Upgrade",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want terms up to 84 months",
      "notes": "APRs 7.74%-35.99%; origination fee 1.85%-9.99% deducted from proceeds; terms 24-84 months; up to $50,000; no prepayment fees",
      "limits": "",
      "sourceUrl": "https://www.upgrade.com/personal-loans/",
      "modeled": false
    },
    {
      "name": "Best Egg",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers comparing mid-size loans",
      "notes": "APRs 6.99%-35.99%; origination fee 0.99%-9.99% (at least 4.99% on terms of 4 years or longer); $2,000-$50,000; no prepayment fees",
      "limits": "",
      "sourceUrl": "https://www.bestegg.com/personal-loans/",
      "modeled": false
    },
    {
      "name": "Upstart",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want a large ceiling",
      "notes": "APRs 6.1%-35.99%; borrow $1,000-$75,000; 3 or 5 year terms; origination fee varies by state and loan; no prepayment fees",
      "limits": "",
      "sourceUrl": "https://www.upstart.com/personal-loans",
      "modeled": false
    },
    {
      "name": "LendingClub",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who also want banking",
      "notes": "APRs as low as 6.53% as published on its homepage; upper range not readable",
      "limits": "",
      "sourceUrl": "https://www.lendingclub.com/",
      "modeled": false
    },
    {
      "name": "OneMain Financial",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want fixed rates and 24-60 month terms",
      "notes": "fixed APRs 11.99%-35.99%; terms 24-60 months; origination fee flat $25-$500 or 1%-10%",
      "limits": "",
      "sourceUrl": "https://www.onemainfinancial.com/personal-loans",
      "modeled": false
    },
    {
      "name": "SoFi",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who qualify for rate discounts",
      "notes": "APR range not published on page; 0.25% autopay discount and 0.25% member discount available",
      "limits": "",
      "sourceUrl": "https://www.sofi.com/personal-loans/",
      "modeled": false
    }
  ],
  "scenarios": [
    {
      "name": "$5,000 loan",
      "seats": 1,
      "monthlyVolume": 5
    },
    {
      "name": "$10,000 loan",
      "seats": 1,
      "monthlyVolume": 10
    },
    {
      "name": "$25,000 loan",
      "seats": 1,
      "monthlyVolume": 25
    }
  ]
}

```
### `reports/alternatives-daily/2026-12-06/mindmap/research/sources/upgrade-vendors.json`
```
{
  "retrievedAt": "2026-12-06T00:00:00Z",
  "subject": "Upgrade",
  "officialUrl": "https://www.upgrade.com/",
  "vendors": [
    {
      "name": "Upgrade",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want terms up to 84 months",
      "notes": "APRs 7.74%-35.99%; origination fee 1.85%-9.99% deducted from proceeds; terms 24-84 months; up to $50,000; example: $10,000 over 36 months at 17.59% APR (13.94% rate, 5% fee) is $9,500 received, $341.48 a month, $12,293.46 total",
      "limits": "",
      "sourceUrl": "https://www.upgrade.com/personal-loans/",
      "modeled": false
    },
    {
      "name": "Prosper",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want a 2-to-6-year term",
      "notes": "APRs 8.99%-35.99%; origination fee 1%-9.99%; terms 2-6 years; $2,000-$50,000",
      "limits": "",
      "sourceUrl": "https://www.prosper.com/personal-loans",
      "modeled": false
    },
    {
      "name": "Best Egg",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers comparing mid-size loans",
      "notes": "APRs 6.99%-35.99%; origination fee 0.99%-9.99% (at least 4.99% on terms of 4 years or longer); $2,000-$50,000; no prepayment fees",
      "limits": "",
      "sourceUrl": "https://www.bestegg.com/personal-loans/",
      "modeled": false
    },
    {
      "name": "Upstart",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want a large ceiling",
      "notes": "APRs 6.1%-35.99%; borrow $1,000-$75,000; 3 or 5 year terms; origination fee varies by state and loan; no prepayment fees",
      "limits": "",
      "sourceUrl": "https://www.upstart.com/personal-loans",
      "modeled": false
    },
    {
      "name": "LendingClub",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who also want banking",
      "notes": "APRs as low as 6.53% as published on its homepage; upper range not readable",
      "limits": "",
      "sourceUrl": "https://www.lendingclub.com/",
      "modeled": false
    },
    {
      "name": "OneMain Financial",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want fixed rates and 24-60 month terms",
      "notes": "fixed APRs 11.99%-35.99%; terms 24-60 months; origination fee flat $25-$500 or 1%-10%",
      "limits": "",
      "sourceUrl": "https://www.onemainfinancial.com/personal-loans",
      "modeled": false
    },
    {
      "name": "SoFi",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borro
```
