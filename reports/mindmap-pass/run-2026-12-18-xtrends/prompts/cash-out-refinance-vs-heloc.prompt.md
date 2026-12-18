# Approved Page Assignment: `/compare/cash-out-refinance-vs-heloc/` (`cash-out-refinance-vs-heloc`)
- **Action ID:** `A2` (update existing body text)
- **Active Mindmap Track:** `comparison`
- **Title:** Add 'Rate Trap Math at 7.15%' section to the comparison with a calculated 3-scenario table (refi vs keep+HELOC vs keep+home equity loan), the 7.08% break-even walk-away, and links to /mortgage/refinance-calculator/.
- **Page Type / Format / Medium:** guide | article section + table | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** [verb-only — no PAA, no completions] Should I borrow against home equity if I hold a sub-4% mortgage?
- **Working Answer (Col 11):** No in most cases: at Freddie Mac's 7.15% (Dec 17, 2026) a cash-out refi on a $250,000 balance at 3% plus $50,000 cash costs $2,026 a month vs about $1,588 keeping the loan and adding a 7.5% HELOC; refi only wins if your existing rate is above about 7.08% before closing costs.
- **Answer Placement (Col 12):** section 2: directly after 'The Rate Trap' heading, i.e. before 'Costs, Rates, and Payments Compared'

## Demand & Differentiation Context
- **Problem / Gap:** lookup: /compare/cash-out-refinance-vs-heloc - reader goal: choose refi or HELOC; page has a rate-trap section with a generic 3% example but no current rate and no break-even. Siblings /compare/heloc-vs-home-equity-loan and /compare/home-equity-loan-vs-cash-out-refinance exist (linked). Scout bullet 3, trend.
- **Keyword Evidence:** "unread: fresh-trend rule, existing exact-slug page is the home"
- **Why New Page / Angle:** Add 'Rate Trap Math at 7.15%' section to the comparison with a calculated 3-scenario table (refi vs keep+HELOC vs keep+home equity loan), the 7.08% break-even walk-away, and links to /mortgage/refinance-calculator/.
- **Intent-Based Our Takeaway:** ""

## Eligible Internal & Testing Evidence Pool for Page Type `head-to-head-comparison` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`proprietary_reader_survey` (Completed First-Party & Sister-Site Reader Survey / Poll Data):** Use when an approved completed reader survey from this site or an overlapping sister portfolio site provides real respondent aggregates (N >= 25) relevant to this route.
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs/timelines where multi-scenario break-even or deployment math clarifies the choice.
- **`interactive_tool_or_calculator` (Interactive Calculator / Decision Widget):** Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.

## Phase 3b / Body-Edit Legacy 5-Signal Backfill Requirement (Mandatory on Non-Exempt Existing Pages)
- Because this row refreshes/enriches an existing non-exempt page (`body` edit in `search-gap`, `autocomplete`, `page-1-2`, or `mindmap-pass`), inspect the existing live page before splicing: if the existing page currently lacks ANY of the 5 quality signals — (1) a Paragraph-1 concrete numeric hook WITH unit (`P1_CONCRETE_NUMBER_RE`), (2) a top-half (`<= 40%` offset) `180–240w` (`>= 160w`) 3-scenario internal cost/workload/spec/advisory comparison model + structured `table`, (3) an explicit `walk away if` / `skip ... when` counterexample, (4) a contextual link to any matched site calculator, or (5) a wired 2-sentence (`>= 18` words) *Publisher's Take* in the site's reviewer-notes store on non-medical sites (`/compare/cash-out-refinance-vs-heloc/` currently LACKS a registered Publisher's Take — you MUST register one via `mindmap-tracks.py register-reviewer-note` in this edit!) — you **MUST additively backfill every missing 5-Signal element in this same edit** while preserving the existing `<title>`, `<h1>`, `slug`, and existing verified copy (and bumping `updatedDate` / `dateModified`).

## Generate Fresh Page-Specific Reviewer Note (Required — Jonathan Teplitsky)
- **Label:** `Publisher's Take` · **Angle:** Harvard Business School MBA, Amazon/Uber Operating Leader & Licensed Florida Real Estate Agent (#3440355)
- **Jonathan's Calm Executive Voice (CRITICAL):** Write 2 to 3 short, clean sentences (10–22 words per sentence; ~22–55 words total) in plain executive business English explaining ONE clear high-level takeaway and why the owner or buyer actually cares. NEVER cram multiple pricing tiers into a run-on sentence, and NEVER use robotic AI Mad-Libs ("The friction after month one is...", "The biggest trap...", "walk away", "on paper", "blow past your base seat").
- **Verified Background Context (reference ONLY when genuinely natural; never paste stiff boilerplate, never invent anecdotes, and never cite Dapper Labs):**
  - Harvard Business School MBA (2014-2016); B.A. Defense Language Institute Foreign Language Center (2013-2014)
  - Founder & CEO, Layer3Labs (2020-2025): led 15 developers building AI/Web3 tools, marketplaces, and 17 games; grew B2C platform to 1.5M+ users with $0 marketing spend; advised Bowlero, NBCU, Jane Goodall Institute
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Operations Manager, Uber (2015): relaunched UberFamily, cut operational costs 50% and grew driver utilization 30% via SQL/A-B testing
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write 2 to 3 short, clean sentences (10-22 words per sentence; roughly 22-55 words total) in calm, direct executive business English, as a founder advising another business owner or buyer across a table.
  - Focus on ONE clear high-level takeaway and explain why the owner or buyer actually cares (e.g., customer-facing output quality, impacting the entire organization, paying more across 3 or 4 subscriptions, losing search rankings, or surprise post-closing assessments). Do NOT cram multiple pricing tiers or technical table specs into a run-on sentence.
  - Use plain conditionals and natural transitions ('If your organization has more than...', 'If you're looking to...', 'However,...') with natural contractions (don't, it's, you're, can't).
  - NEVER use try-hard copywriter slang or AI Mad-Libs formulas: never write 'The friction after month one is...', 'After month one, the trap...', 'The biggest trap in...', 'Don't let a sticker price fool you', 'walk away', 'blow past your base seat', 'eat the whole group's allowance', or 'on paper'.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' constructions, academic phrasing ('Mathematical modeling shows...', 'cannot be discounted for individuals seeking'), or banned AI buzzwords (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - Only use 'we' when speaking naturally about real work your team runs (e.g., 'Getting off WordPress is one of the first sprints we complete with new clients.'). Never paste stiff boilerplate ('Based on our work optimizing operations across over 7...'), never invent anecdotes, never cite Dapper Labs, and never copy a sample quote verbatim.
- **Real Examples Written by Jonathan (Match This Calm, Direct Cadence — NEVER copy verbatim):**
  - "Wrike makes you buy seats in blocks of five, and if your organization has more than 15 users, you're pushed into a much more expensive plan. If you have a smaller team with basic task tracking, a simple per-seat tool like ClickUp or Trello makes much more financial sense."
  - "If you're buying a Mac mini to run local AI models, avoid the base memory configuration. Apple's memory can't be upgraded later, so you'll run out of capacity fast once you run larger models alongside everyday work."
  - "Most business owners only compare Stripe's base swipe rate and overlook international card fees and chargeback costs. If a big share of your customers are overseas, run the numbers on those extra fees before switching processors."
  - "Paying off your highest-interest debt first saves the most money, but may not have the biggest motivational impact. Knocking out a couple of smaller balances early gives people the momentum they need to actually stick with the plan."
  - "Resort-style pools and clubhouses look great on a tour, but aging equipment often leads to surprise special assessments after closing. Always review the reserve study and operating budget upfront before committing to a purchase."
  - "Skedda is built and priced for large corporate offices managing dozens of rooms, not an HOA booking a clubhouse and two pickleball courts. Most associations can handle amenity reservations for free inside their existing HOA portal."
- **Publish Registration (prefer dedicated voice call):** Run `python3 .claude/tools/mindmap-tracks.py generate-reviewer-note --route "/compare/cash-out-refinance-vs-heloc/" --title "cash-out-refinance-vs-heloc" --register` (or include `"reviewerNote": {"label": "Publisher's Take", "note": "<2-3 short calm executive sentences>"}` and run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/cash-out-refinance-vs-heloc/" --note "<fresh 2-3 sentence quote>"`).

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/mortgage",
    "title": "Mortgage",
    "placementInstruction": "Link and call out `/mortgage` (Mortgage) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/interest-calculator",
    "title": "Auto Loan Interest Calculator: See What Your Car Loan Really Costs",
    "placementInstruction": "Link and call out `/auto-loan/interest-calculator` (Auto Loan Interest Calculator: See What Your Car Loan Really Costs) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/freelance-rate/1099-vs-w2-calculator",
    "title": "1099 vs W-2: What Contract Rate Matches a Salary?",
    "placementInstruction": "Link and call out `/freelance-rate/1099-vs-w2-calculator` (1099 vs W-2: What Contract Rate Matches a Salary?) prominently near your top-half scenario table so readers can test their own numbers."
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
    "kind": "merchant_order_margin_scenarios",
    "assumptions": "Published 3.0% transaction/channel fee + $0.00 fixed per-order fee modeled across $45, $120, and $250 AOV at 25% vs. 55% gross product margin.",
    "scenarios": [
      {
        "orderValueUsd": 45.0,
        "feeUsd": 1.35,
        "netMarginAfterFeeAt25PctGrossUsd": 9.9,
        "shareOf25PctGrossMarginConsumedPct": 12.0,
        "netMarginAfterFeeAt55PctGrossUsd": 23.4
      },
      {
        "orderValueUsd": 120.0,
        "feeUsd": 3.6,
        "netMarginAfterFeeAt25PctGrossUsd": 26.4,
        "shareOf25PctGrossMarginConsumedPct": 12.0,
        "netMarginAfterFeeAt55PctGrossUsd": 62.4
      },
      {
        "orderValueUsd": 250.0,
        "feeUsd": 7.5,
        "netMarginAfterFeeAt25PctGrossUsd": 55.0,
        "shareOf25PctGrossMarginConsumedPct": 12.0,
        "netMarginAfterFeeAt55PctGrossUsd": 130.0
      }
    ]
  }
]
```

## Reviewer Guardrails (Must Respect)
- F1: A3 rests on a search-summary of ED text because studentaid.gov (503, re-confirmed by reviewer) and ed.gov were unreachable.
- F2: A2 break-even 7.08% is a year-one interest comparison that ignores the $9,000 closing cost and term differences; PMMS excludes cash-out pricing; HELOC rate is variable.
- F3: A1 must not duplicate claim steps already on sibling /guides/elon-musk-spacex-share-for-kids/ and must not overstate sources.
- F4: Reader-question evidence tags say 'no PAA, no completions' although the free autocomplete question sweep was not run (serp reads recorded unread).
- F5: Existing /credit-card-interest-calculator/ page does not mention Trump's January 2026 call for a one-year 10% cap or current S.381 status.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"calculated"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-writer-1",
  "route": "/compare/cash-out-refinance-vs-heloc/",
  "readerQuestion": "[verb-only — no PAA, no completions] Should I borrow against home equity if I hold a sub-4% mortgage?",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/approval-manifest.json",
      "sha256": "b00f850db10dbbe3ab060b9d09a0d32dff713213eb738011333684dfeb4c6f74"
    },
    "review": {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/chart-review.json",
      "sha256": "530967d1881666707e23766719c6e12b59ed70f0905fd4cb54da700df54dbf8d"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Section 2 insertion with scenario table",
    "reason": "The decision depends on the reader's existing rate; a finite 3-scenario table plus the break-even threshold answers it and the refinance calculator handles custom inputs",
    "readerInputs": [
      "Existing balance",
      "Existing rate",
      "Cash needed"
    ],
    "interaction": {
      "decision": "not-useful",
      "reason": "Existing /mortgage/refinance-calculator/ is the interactive path; table is sufficient on-page"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster without decorative motion"
    }
  },
  "basis": "calculated",
  "decisionGap": "The page says a HELOC \"almost always\" wins for low-rate holders but gives no current rate, no payment comparison and no threshold where a refinance would win.",
  "finding": "On $250,000 owed at 3% (25 years left) with $50,000 cash wanted, a 7.15% 30-year cash-out refinance on $300,000 costs $2,026.22 a month; keeping the loan ($1,185.53) and adding a 7.5% HELOC repaid over 20 years totals $1,588.33; adding a 8.1% 15-year home equity loan totals $1,666.25. Year-one interest is $10,200 higher with the refinance. Year-one interest break-even existing rate is about 7.08%, before $9,000 closing costs (3% assumption).",
  "conditions": "7.15% is the Freddie Mac PMMS survey average for Dec 17, 2026, built on purchase applications, not a cash-out quote. HELOC 7.5% and home equity loan 8.1% are our assumptions. HELOC rates float. Closing cost 3% of new loan is an assumption within the page's 2% to 5% range. Break-even compares year-one interest only.",
  "whatWouldChange": "An existing rate near or above about 7.08%, a cash-out quote lower than 7.15%, a HELOC rate well above 7.5% (or rising), or a need to retire higher-rate debt in the same refinance.",
  "caseSelection": {
    "path": "reports/mindmap-pass/run-2026-12-18-xtrends/evidence/cash-out-refinance-vs-heloc/cases.json",
    "sha256": "da356078c7244ef7bfb58d6ae04a823f9ea1f09b5ecee3150169ff485d656f67"
  },
  "caseDecisions": "Retrieved cases.json records (gaming platform, medical practice and business-operator examples) have no honest overlap with this reader question; none used, no client mention forced.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/brief.txt",
      "sha256": "489a73d6826dad1e5efb526423d42323c900a1781a29a34cd1f0486ba727689c"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/research/coverage-lookup.txt",
      "sha256": "4bd43a16dda11a6d78b5069039402de878f44c583634aca279b050f1909b09c3"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/spacex-prnewswire-lockup-waiver.txt",
      "sha256": "f750cd4b087b283cee72bba32cec84e5e5facd7c7464811aa743780bc7ee83f9"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/cnbc-trump-accounts-spacex-shares.txt",
      "sha256": "f3131b3e6950dae695d7ce552caef21acebb7a4cf7c5c51fa825fa9604531fbf"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/freddiemac-pmms-2026-12-17.txt",
      "sha256": "97b941822382b6ca98210079986522b10d0bcfaf3630d8eb4a6649004a599eff"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/sub4-and-home-equity-rates-search.txt",
      "sha256": "5bc31fd47784a59a64b5ee3da3eeaa3cef71b922d3d8c7f205e62c28ea379144"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/save-ed-studentaid-search.txt",
      "sha256": "de16307a5448f65d6a67dbfb12562fd93a2d96d9a299163c319576589796c4e8"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/credit-card-cap-search.txt",
      "sha256": "982b9be7b343225288cf92fd3c4dc8d9c9444cf9bd981e1c1c1b2e223325f7c0"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/evidence/cash-out-refinance-vs-heloc/model.py",
      "sha256": "f78634d9d429c6869a7b02432e81ef4b26d76e34872f1b914de8df936114f7dc"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/evidence/cash-out-refinance-vs-heloc/model-output.json",
      "sha256": "eb3eed4277b056f0407246b4b05f4ad2b175e6396e7727642aefb0c55f2365ac"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/evidence/student-loan-save/model-output.json",
      "sha256": "9fc66115fdaffdc3b051078f45abf9ff1556fe06c443f28d1f19d0927cfa1ccf"
    },
    {
      "path": "reports/x-trends/2026-12-18.md",
      "sha256": "489a73d6826dad1e5efb526423d42323c900a1781a29a34cd1f0486ba727689c"
    },
    {
      "path": "src/data/guides.ts",
      "sha256": "9a5aaa7b18b8d053b0b68a98244129b835eaecf1e9040df77716faf11cb982ab"
    },
    {
      "path": "src/data/comparisons.ts",
      "sha256": "b427babff9bb27222c0c670403652a2266da4c80718409bcc9fddca01508ac34"
    },
    {
      "path": "src/data/spokes-mortgage.ts",
      "sha256": "395f858e09ab3bc9955c3dde7400c18bfbc6d580201793bd09d2d3a40ab39834"
    },
    {
      "path": "src/data/calculators.ts",
      "sha256": "d4778c706fb86330b47c07ca827d88f4e9c2ea5a0f62353e707f56769f3143ea"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/refetch-2026-12-18-write.txt",
      "sha256": "c8da7e8eaafe9e309b9c12df9b0e0259a77c58ce28615d5525e2d318a707527e"
    }
  ],
  "method": "Standard amortization payment formula and year-one interest comparison with explicit inputs (model.py, replayed to model-output.json).",
  "units": "USD per month; USD; percent; calendar dates",
  "limitations": "Year-one interest only; ignores taxes, PMI, points, rate changes after closing, term differences beyond those stated, HELOC interest-only draw period.",
  "counterexample": "Refinance wins on year-one interest only if the existing rate is about 7.08% or higher, or if you would use the refinance to replace other debt costing more than the blended rate.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/run-2026-12-18-xtrends/evidence/cash-out-refinance-vs-heloc/model.py",
      "reports/mindmap-pass/run-2026-12-18-xtrends/evidence/cash-out-refinance-vs-heloc/output.json"
    ],
    "code": {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/evidence/cash-out-refinance-vs-heloc/model.py",
      "sha256": "f78634d9d429c6869a7b02432e81ef4b26d76e34872f1b914de8df936114f7dc"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/run-2026-12-18-xtrends/brief.txt",
        "sha256": "489a73d6826dad1e5efb526423d42323c900a1781a29a34cd1f0486ba727689c"
      },
      {
        "path": "reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/refetch-2026-12-18-write.txt",
        "sha256": "c8da7e8eaafe9e309b9c12df9b0e0259a77c58ce28615d5525e2d318a707527e"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/run-2026-12-18-xtrends/evidence/cash-out-refinance-vs-heloc/output.json",
      "sha256": "eb3eed4277b056f0407246b4b05f4ad2b175e6396e7727642aefb0c55f2365ac"
    }
  },
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Year-one interest only; ignores taxes, PMI, points, rate changes after closing, term differences beyond those stated, HELOC interest-only draw period.",
    "publicMethod": "Method and inputs stated beside the table on the page",
    "placement": "Top half, in the new section"
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "A_refi_payment": 2026.22,
  "A_refi_closing_cost": 9000.0,
  "existing_payment": 1185.53,
  "B_heloc_payment_amortized": 402.8,
  "B_total_monthly": 1588.33,
  "C_hel_payment": 480.72,
  "C_total_monthly": 1666.25,
  "year1_interest_only": {
    "A_refi": 21450,
    "B_keep+heloc": 11250,
    "C_keep+hel": 11550
  },
  "year1_interest_gap_A_minus_B": 10200,
  "breakeven_existing_rate_pct": 7.08,
  "inputs": {
    "existing_balance": 250000,
    "existing_rate": 0.03,
    "existing_years_left": 25,
    "cash_needed": 50000,
    "refi_rate": 0.0715,
    "refi_term_years": 30,
    "refi_closing_pct": 0.03,
    "heloc_rate": 0.075,
    "heloc_repay_years": 20,
    "hel_rate": 0.081,
    "hel_term_years": 15
  },
  "note": "Freddie Mac PMMS 7.15% (Dec 17 2026) is a survey average that excludes cash-out pricing and fees; HELOC 7.5% and HE loan 8.1% are assumed scenario inputs near Bankrate/Curinos mid-2026 averages and must be re-checked."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/spacex-prnewswire-lockup-waiver.txt`
```
URL: https://www.prnewswire.com/news-releases/spacex-announces-lock-up-waiver-for-elon-musks-contribution-of-class-a-shares-to-trump-accounts-302970153.html
Retrieved: 2026-12-18T16:51:25Z (WebFetch; tool returns a model-paraphrased extract, not verbatim page text; WRITE/AUDIT must re-fetch for exact quotes)
Announced Dec 16, 2026 by Space Exploration Technologies Corp, Starbase TX. Lock-up release agent Goldman Sachs & Co. LLC (IPO of 555,555,555 Class A shares). Goldman waives a condition of Elon Musk's lock-up so he can contribute Class A shares directly or indirectly to benefit eligible children; waiver limited to that purpose. 'one share for the benefit of each eligible child born on or before December 31, 2026' for whom a Trump Account has been claimed. Musk committed to fund one share for each eligible account claimed on or before Dec 31, 2028. Waiver effective Dec 18, 2026. No dollar figures stated; no holding-period rules in release.

```
### `reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/cnbc-trump-accounts-spacex-shares.txt`
```
URL: https://www.cnbc.com/2026/12/17/trump-accounts-spacex-shares.html
Retrieved: 2026-12-18T16:51:25Z (WebFetch extract, paraphrased)
Each active Trump Account gets one Class A share; Musk said he would match. Musk wrote Treasury will 'most likely distribute the shares on Tuesday' (Tuesday after Dec 17 = Dec 22; article does not name date). Shares must be held until earlier of five years or Dec 31 of year child turns 17. Parents/guardians download Trump Accounts app, verify identity and relationship, accept terms; shares deposited automatically into active accounts. Unclear whether shares come from Musk, SpaceX or both. Gwynne Shotwell and husband donated 2M+ shares to children 11-17 in ZIPs with median family income <= $57,000. Article states no dollar value (scout's ~$294 combined figure NOT verified).

```
### `reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/freddiemac-pmms-2026-12-17.txt`
```
URL: https://www.freddiemac.com/pmms
Retrieved: 2026-12-18T16:51:25Z (WebFetch extract)
As of Dec 17, 2026: 30-yr FRM 7.15% (prior week 7.23%, year ago 6.21%); 15-yr FRM 6.55% (prior week 6.51%, year ago 5.47%). The freddiemac.gcs-web.com release URL returned 403.

```
### `reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/sub4-and-home-equity-rates-search.txt`
```
URL: web search results (Realtor.com analysis via search summary; Bankrate; Experian/Curinos)
Retrieved: 2026-12-18T16:51:25Z (WebSearch summary only; NOT primary page capture)
Realtor.com analysis: 49.1% of outstanding mortgages below 4% in Q2 (year unconfirmed). Bankrate June 24 survey: HELOC $30k avg 7.47%, 5-yr home equity loan 8.09%. Experian/Curinos HELOC avg 7.49% June 2026. No Dec 2026 HELOC/HE-loan averages found; scout's 7.66% / 8.2-8.67% UNVERIFIED -> plan uses assumed scenario inputs 7.5% / 8.1% labeled as assumptions.

```
### `reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/save-ed-studentaid-search.txt`
```
URL: https://studentaid.gov/articles/save/ ; https://www.ed.gov/about/news/press-release/us-department-of-education-announces-next-steps-borrowers-enrolled-unlawful-save-plan
Retrieved: 2026-12-18T16:51:25Z (studentaid.gov returned 503 x3, ed.gov 403; content from WebSearch result summary quoting ED text only)
Court order ended SAVE March 2026; settlement bars new enrollments, moves all SAVE borrowers into legal repayment plans. Servicers began notices July 1, 2026; borrowers get 90 days from notice to choose; deadlines vary by servicer. Borrowers who do not select are placed in Standard or new Tiered Standard plan by disbursement dates. Borrowers can act any time at studentaid.gov 'Enroll in a repayment plan'. ~7.5M on SAVE per one report. UNVERIFIED/OPEN: Tiered Standard terms, Dec 2026 status, MarketWatch Dec 17 warning. WRITE must re-fetch studentaid.gov before any plan-term claim.

```
### `reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/credit-card-cap-search.txt`
```
URL: web search (NPR Jan 12 2026, PBS, Hawley.senate.gov, Cato Nov 30 2026)
Retrieved: 2026-12-18T16:51:25Z (WebSearch summary)
Trump Jan 2026 called for one-year 10% cap; Sanders-Hawley bill (S.381) would cap at 10% for five years per AP; hasn't advanced. Warren: meaningless without legislation. No Dec 2026 Senate Banking action found. Scout claim 'incoming Senate Banking Chair Warren' and '137-159 million cardholders' NOT verified. Existing page /credit-card-interest-calculator/ already has '10% APR Cap Scenario' section (CRS IF12861, S.381 status 'not confirmed here') plus FAQs.

```
### `reports/mindmap-pass/run-2026-12-18-xtrends/research/sources/refetch-2026-12-18-write.txt`
```
WRITE-stage re-fetch, 2026-12-18 (UTC). WebFetch returns model extracts with quoted fragments; quotes below are the fragments returned.

[PR Newswire, SpaceX release Dec 16 2026] https://www.prnewswire.com/news-releases/spacex-announces-lock-up-waiver-for-elon-musks-contribution-of-class-a-shares-to-trump-accounts-302970153.html
- Goldman Sachs & Co. LLC, lock-up release agent, "is waiving a condition of Elon Musk's lock-up agreement solely to permit him to contribute" shares "directly or indirectly".
- Shares "needed to provide one share for the benefit of each eligible child"; eligible child "born on or before December 31, 2026, for whom a Trump Account has been claimed".
- "Mr. Musk has committed to fund one share for each eligible account claimed on or before December 31, 2028."
- "The waiver will take effect on December 18, 2026."
- Holding period: not stated. Dollar value: not stated. Total share count: not stated.

[CNBC Dec 17 2026] https://www.cnbc.com/2026/12/17/trump-accounts-spacex-shares.html
- SpaceX "would give one share of stock to all active Trump accounts," and Musk would match that donation.
- "Shares must be held until the earlier of five years or Dec. 31 of the year the child turns 17."
- Musk on X: "Looks like @USTreasury will most likely distribute the shares on Tuesday." (earlier Dec 15 post: "Hoping to start distributing @SpaceX shares to kids in America this week.")
- Per Treasury: "parents or guardians must download the Trump Accounts app, verify their identity and relationship to the child"; must accept account terms.
- No dollar value for SpaceX shares. Eligible U.S. citizens born 2025-2028 can receive a one-time $1,000 Treasury deposit.

[Freddie Mac PMMS, week of Dec 17 2026] https://www.freddiemac.com/pmms
- 30-year fixed 7.15%; 15-year fixed 6.55%. Page states it collects "the mortgage rate of all purchase applications based on PMMS criteria"; does not mention refinance or cash-out loans.

[studentaid.gov / ed.gov] https://studentaid.gov/announcements-events/save-court-actions (301 to /announcements-events/idr-court-actions; client-rendered app, WebFetch 503, curl returns JS shell only) and ed.gov press release (403). STILL UNREACHABLE at WRITE. F1 fallback applies: A3 states only July 1 notices, 90 days from own servicer notice, default Standard or Tiered Standard by disbursement date, change at studentaid.gov, attributed as ED/servicer-reported guidance. No Tiered Standard terms, no 'sharply higher', no 7.5M, no 30-day rule, no December status.

```
