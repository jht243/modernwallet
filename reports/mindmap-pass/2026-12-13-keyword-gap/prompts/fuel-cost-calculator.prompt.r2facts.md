# Approved Page Assignment: `/budget/fuel-cost-calculator` (`fuel-cost-calculator`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** Fuel Cost Calculator: Monthly and Yearly Gas Expense
- **Page Type / Format / Medium:** calculator | calculator | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** How do I calculate my monthly fuel expense? [PAA 6/6 on-topic: how to calculate trip/monthly fuel cost, MPG; ac not run]
- **Working Answer (Col 11):** Monthly fuel cost = (miles per month / miles per gallon) x price per gallon; shape: figure with a worked example.
- **Answer Placement (Col 12):** section 1: "Monthly Fuel Cost Formula and Worked Example"

## Demand & Differentiation Context
- **Problem / Gap:** Adjacent-demand cluster #160 'petrol expense calculator' (22,200/mo, KD 58, 1 competitor, tier adjacent); lookup: no match (no fuel-cost page in repo, sitemap or past charts). Budget and mileage calculators exist but none prices a month of fuel.
- **Keyword Evidence:** "Primary 'petrol expense calculator' 22,200/mo, KD 58, 1 competitor, source brief SEMRUSH gap engine 2026-12-13; supporting terms to carry in copy: gas expense calculator, fuel cost calculator, monthly fuel expense (no volume claimed for these; not in brief)."
- **Why New Page / Angle:** No existing home (coverage-lookup: none in repo, sitemap or past charts). /mileage-reimbursement-calculator prices IRS reimbursement, not the driver's own fuel spend; /budget hub has no fuel line tool. No prior commits touch the topic.
- **Intent-Based Our Takeaway:** "If your monthly miles and mpg are known, fuel cost is miles divided by mpg times your local price; for a long commute at low mpg the annual figure can exceed other budget lines, and for EVs this tool does not apply."

## Eligible Internal & Testing Evidence Pool for Page Type `pricing-or-roi-analysis` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`proprietary_reader_survey` (Completed First-Party & Sister-Site Reader Survey / Poll Data):** Use when an approved completed reader survey from this site or an overlapping sister portfolio site provides real respondent aggregates (N >= 25) relevant to this route.
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs/timelines where multi-scenario break-even or deployment math clarifies the choice.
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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/budget/fuel-cost-calculator" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/budget",
    "title": "Budget",
    "placementInstruction": "Link and call out `/budget` (Budget) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/budget/monthly-budget-calculator",
    "title": "Monthly Budget Calculator",
    "placementInstruction": "Link and call out `/budget/monthly-budget-calculator` (Monthly Budget Calculator) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-047",
    "publicDescription": "A CRM consultancy building its own AI writing system",
    "relationship": "Client projects",
    "topic": "CRM & branded AI writing",
    "workSummary": "A writing system using the business’s existing articles to produce drafts in its own style, with a local search-quality checker.",
    "possibleUses": "Using a business’s past articles to draft in its own style, with repeatable content checks.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A CRM consultancy building its own AI writing system, we saw this exact workflow bottleneck around crm & branded ai writing...\" or \"As we saw working with A CRM consultancy building its own AI writing system, a tool like this fits best when...\"",
    "outcomeLeads": []
  },
  {
    "id": "example-049",
    "publicDescription": "An investor-rights law firm producing legal alerts",
    "relationship": "Client projects",
    "topic": "Legal publishing",
    "workSummary": "An investor-alert writing prototype using the firm’s existing articles, a style guide and a saved example draft.",
    "possibleUses": "News-to-alert drafting in a lawyer’s own voice and grounding new writing in an existing corpus.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with an investor-rights law firm producing legal alerts, we saw this exact workflow bottleneck around legal publishing...\" or \"As we saw working with an investor-rights law firm producing legal alerts, a tool like this fits best when...\"",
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

## Mandatory 5-Signal Internal Proof Precheck Contract (Enforced on Round-1 `precheck-drafts`)
1. **Paragraph-1 Concrete Numeric Hook WITH Unit (`P1_CONCRETE_NUMBER_RE`):** `introText[0]` (and BOTH `summary` <= 160 chars AND the opening `<p>` of `body_html` when splicing `data/explainers/<slug>.json`) MUST include at least one concrete verified number + unit (`$`, `%`, `days`, `months`, `years`, `hours`, `GB`, `tok/s`, `4B/8B parameter`, etc.; bare statute citations like `10 U.S.C. 2890`, bare unitless scores, and calendar years `19xx`/`20xx` do NOT count).
2. **Top-Half (`<= 45%` offset, `< 40%` target) `>= 160` Word (`180–240` target; `>= 180` on `/companies/*`) 3-Scenario Comparison Model:** Place a 3-scenario internal cost, workload, specification, procurement, or travel-advisory model + structured `table` in Section 1, 2, or 3 grounded 100% in verified primary `SOURCE` facts (zero fabricated hands-on tests).
3. **Explicit Walk-Away Counterexample (`COUNTEREXAMPLE_RE`):** Include `"When to walk away (counterexample): Walk away if..."` / `"Skip <option> if/when..."` / `"when not to use"` / `"what would change our answer"` inside the top-half scenario breakdown.
4. **Matched Site Calculator Link & Wired *Publisher's Take*:** Link any matched site calculator prominently near the scenario table, and on non-medical sites include + register a fresh 2-sentence (`>= 18` words) *Publisher's Take* (`register-reviewer-note`).
5. **Forbidden Loopholes & Excuses:** NEVER emit standalone generic company/doc-reading taglines (`tagline-only-proof`) and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, `"nothing to calculate"`, or `"records dated, sourced facts about one entity"` on guides, explainers, `/companies/*` profiles, or `/countries/*` safety guides.

## Approved Section Outline
1. **Monthly Fuel Cost Formula and Worked Example** — Answer first: miles / mpg x price, with a worked month at stated inputs.
2. **Fuel Cost Calculator** — Tool: distance, mpg, price per gallon, trips per month; trip, month and year totals.
3. **Three Commutes Compared** — Modeled table of three scenarios (short, average, long commute) at stated mpg and price, plus when the answer flips.
4. **What Raises Your Real Fuel Bill** — Driving conditions, tire pressure, price variation; link to fueleconomy-style guidance only if sourced.
5. **FAQs** — The remaining on-topic PAA questions verbatim.

## Approved Internal Outbound Links
- {"source": "/budget/fuel-cost-calculator", "target": "/mileage-reimbursement-calculator", "section": "What Raises Your Real Fuel Bill", "anchor": "mileage reimbursement calculator", "purpose": "Work drivers compare fuel spend to reimbursement", "inspection": {"path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md", "sha256": "525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6"}}
- {"source": "/budget/fuel-cost-calculator", "target": "/guides/how-to-make-a-budget", "section": "FAQs", "anchor": "how to make a budget", "purpose": "Next step after the number", "inspection": {"path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md", "sha256": "525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6"}}

## Reviewer Guardrails (Must Respect)
- F1
- F2
- F3
- F4
- F5

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"calculated"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write",
  "route": "/budget/fuel-cost-calculator",
  "readerQuestion": "How do I calculate my monthly fuel expense? [PAA 6/6 on-topic: how to calculate trip/monthly fuel cost, MPG; ac not run]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/approval-manifest.json",
      "sha256": "a1b94ade46011b022089c473ffa89aa7d9b4e84af38cd104bdb5ca1970c3bd92"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/chart-review.json",
      "sha256": "8ee92e0860606b1f49b5db9efbcc765f32f6914acf3bb30617b3665c8784da25"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Tool at top, formula and worked example directly beneath",
    "reason": "Result changes with each reader's miles, mpg and price",
    "readerInputs": [
      "Miles per week or month",
      "miles per gallon",
      "price per gallon",
      "trips per month"
    ],
    "interaction": {
      "decision": "build",
      "reason": "Three reader inputs change the answer and no static table covers every car and commute."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static result cards answer faster; no changing sequence to explain."
    }
  },
  "basis": "calculated",
  "decisionGap": "A reader typing 'petrol expense calculator' cannot tell from generic summaries what one month and one year of fuel costs for their own miles, mpg and price. Existing site tools price IRS mileage reimbursement or business deductions, not the driver's own fuel spend.",
  "finding": "Fuel cost = (miles per trip x trips per month / miles per gallon) x price per gallon. At the labeled example inputs (30 miles a trip, 22 trips, 28 mpg, $3.50 a gallon) that is 660 miles, 23.57 gallons, $82.50 a month and $990 a year, 12 cents a mile. Across 10, 30 and 80 mile round trips at the same mpg and price the month runs $27.50, $82.50 and $220.00, so distance drives the bill far more than a 50 cent change in price.",
  "conditions": "Holds for gasoline vehicles whose real mpg matches the number entered. Inputs are reader-entered; example defaults are not market claims. Real mpg varies with speed, load, weather and tire pressure.",
  "whatWouldChange": "A lower real mpg or a higher local price raises the figure (80 mile commute: $308.00 a month at 20 mpg versus $154.00 at 40 mpg). For a plug-in hybrid or electric vehicle the miles run on electricity, so this tool no longer applies to those miles.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-13-keyword-gap/evidence/fuel-cost-calculator/cases.json",
    "sha256": "ab8152ace0d219752fb0c67b030b55d58e1bd70c1ccd077604b040b08f0f64a0"
  },
  "caseDecisions": "cases.json returned no candidate for this reader question. No client or fleet record bears on how to compute fuel cost, so none is used and no client claim appears on the page.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/brief.md",
      "sha256": "bac852b883a3c7ee58792edcae0db7cd8c362d01711d018c21707eae82616426"
    },
    {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/coverage-lookup.txt",
      "sha256": "836dbdbae4001a58e86ee7fe215de1e8f2bb4d892e6661393812f1f8a0bc7a54"
    },
    {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/cluster-dispositions.json",
      "sha256": "0acccd3abee18588e639ab13968b598f44a5f2c9016f54a3a8143ad181718791"
    },
    {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/serp-petrol-expense-calculator.json",
      "sha256": "255531c050ef7ab510d170e311b6047442b33923a77c1514a034a53fd2caa74f"
    },
    {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/serp-mortgage-calculator-texas.json",
      "sha256": "2584209ef49a74040849a58d382fb8ede2800441ade9c3e864ab48096eebf406"
    },
    {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md",
      "sha256": "525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6"
    },
    {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/sources/tax-foundation-property-taxes-by-state.txt",
      "sha256": "fd72a670b249d5ec3fd371f6be57433d537eec028b0abf406c7eb96755083921"
    },
    {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/sources/cfpb-escrow.txt",
      "sha256": "604af3bf4195fe7ddeb55802bba37b65535a7d86d92e9a1bd751d19c1e3825b3"
    },
    {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/sources/eia-gasoline-prices.txt",
      "sha256": "eafc3c45656718376d74d5d537a36e7242f6736cedd74b11ff6879fbfa30e6a6"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "src/lib/fuel-cost.ts",
      "sha256": "dd0ec9f82957f17b2ec3cff4b3a8839e86d6a6c1955fc5bcc3da7a1e86473c3d"
    },
    {
      "path": "src/components/FuelCostCalculator.tsx",
      "sha256": "25d67634b4e3a239a0778cb2d9e8f66dd12b2ff3a855d5df8e0b2ddeac4c28e7"
    }
  ],
  "method": "Miles per month divided by miles per gallon gives gallons; gallons times the price per gallon gives monthly cost; times 12 gives the year. The same formula is implemented in src/lib/fuel-cost.ts (the live tool) and replayed in model.py with three commute scenarios and a sensitivity grid.",
  "units": "USD per trip, USD per month, USD per year, gallons, miles",
  "limitations": "Does not model electric or plug-in hybrid miles, idling, cold-start losses, tolls, parking, maintenance or depreciation. Price per gallon and mpg are reader inputs; the EIA weekly price page was saved as context only and no price is asserted as current.",
  "counterexample": "Walk away from this tool for an electric vehicle or the electric miles of a plug-in hybrid: miles divided by mpg overstates fuel cost because those miles use no gasoline. For a hybrid, enter its real combined mpg, not the engine-only rating.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-13-keyword-gap/evidence/fuel-cost-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/evidence/fuel-cost-calculator/model.py",
      "sha256": "9b23ef8d4012066dc24a4761eaf2b34fc09d9319ab7dd800a82c238127f11be5"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-13-keyword-gap/brief.md",
        "sha256": "bac852b883a3c7ee58792edcae0db7cd8c362d01711d018c21707eae82616426"
      },
      {
        "path": "reports/mindmap-pass/2026-12-13-keyword-gap/research/sources/eia-gasoline-prices.txt",
        "sha256": "eafc3c45656718376d74d5d537a36e7242f6736cedd74b11ff6879fbfa30e6a6"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-13-keyword-gap/evidence/fuel-cost-calculator/output.json",
      "sha256": "9c0c827388aca10e4edff0a6744fca8a96f12bd4ed9071c1eec8e01f48ebb90c"
    }
  },
  "caseUses": [],
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Arithmetic on reader inputs with labeled example defaults; not a measurement of any vehicle, not a market price claim, no product testing.",
    "publicMethod": "In our internal cost analysis, we modeled three commutes (10, 30 and 80 miles round trip, 22 trips a month, 28 mpg, $3.50 a gallon) with the same formula the calculator uses. Assuming those inputs, the month costs $27.50, $82.50 and $220.00. The formula and the example numbers are on the page, so you can rerun them with your own.",
    "placement": "Top half: section 1 worked example, then the three-commute table"
  },
  "takeaway": {
    "conclusion": "Monthly fuel cost is miles divided by mpg times your local price; the answer is most sensitive to round-trip distance and real mpg.",
    "appliesTo": "Gasoline drivers budgeting a commute or regular trips",
    "basis": "calculated",
    "supportingRecordIds": [],
    "conditionThatChangesIt": "Electric or plug-in hybrid miles, or an mpg far from the figure entered"
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "units": "USD per trip, per month, per year; gallons; miles",
  "assumptions": {
    "mpg": 28,
    "pricePerGallon": 3.5,
    "tripsPerMonth": 22,
    "tankGallons": 13,
    "note": "Reader-adjustable examples. The EIA weekly price page was saved as context only; no price here is asserted as a current market price."
  },
  "default": {
    "milesPerTrip": 30,
    "tripsPerMonth": 22,
    "mpg": 28,
    "pricePerGallon": 3.5,
    "gallonsPerTrip": 1.07,
    "costPerTrip": 3.75,
    "milesPerMonth": 660,
    "gallonsPerMonth": 23.57,
    "monthly": 82.5,
    "annual": 990.0,
    "costPerMile": 0.12,
    "fillUpsPerMonth": 1.81
  },
  "scenarios": {
    "short commute (10 miles round trip)": {
      "milesPerTrip": 10,
      "tripsPerMonth": 22,
      "mpg": 28,
      "pricePerGallon": 3.5,
      "gallonsPerTrip": 0.36,
      "costPerTrip": 1.25,
      "milesPerMonth": 220,
      "gallonsPerMonth": 7.86,
      "monthly": 27.5,
      "annual": 330.0,
      "costPerMile": 0.12,
      "fillUpsPerMonth": null
    },
    "average commute (30 miles round trip)": {
      "milesPerTrip": 30,
      "tripsPerMonth": 22,
      "mpg": 28,
      "pricePerGallon": 3.5,
      "gallonsPerTrip": 1.07,
      "costPerTrip": 3.75,
      "milesPerMonth": 660,
      "gallonsPerMonth": 23.57,
      "monthly": 82.5,
      "annual": 990.0,
      "costPerMile": 0.12,
      "fillUpsPerMonth": null
    },
    "long commute (80 miles round trip)": {
      "milesPerTrip": 80,
      "tripsPerMonth": 22,
      "mpg": 28,
      "pricePerGallon": 3.5,
      "gallonsPerTrip": 2.86,
      "costPerTrip": 10.0,
      "milesPerMonth": 1760,
      "gallonsPerMonth": 62.86,
      "monthly": 220.0,
      "annual": 2640.0,
      "costPerMile": 0.12,
      "fillUpsPerMonth": null
    }
  },
  "sensitivity": {
    "long commute at 20 mpg": {
      "milesPerTrip": 80,
      "tripsPerMonth": 22,
      "mpg": 20,
      "pricePerGallon": 3.5,
      "gallonsPerTrip": 4.0,
      "costPerTrip": 14.0,
      "milesPerMonth": 1760,
      "gallonsPerMonth": 88.0,
      "monthly": 308.0,
      "annual": 3696.0,
      "costPerMile": 0.17,
      "fillUpsPerMonth": null
    },
    "long commute at 40 mpg": {
      "milesPerTrip": 80,
      "tripsPerMonth": 22,
      "mpg": 40,
      "pricePerGallon": 3.5,
      "gallonsPerTrip": 2.0,
      "costPerTrip": 7.0,
      "milesPerMonth": 1760,
      "gallonsPerMonth": 44.0,
      "monthly": 154.0,
      "annual": 1848.0,
      "costPerMile": 0.09,
      "fillUpsPerMonth": null
    },
    "long commute at $3.00": {
      "milesPerTrip": 80,
      "tripsPerMonth": 22,
      "mpg": 28,
      "pricePerGallon": 3.0,
      "gallonsPerTrip": 2.86,
      "costPerTrip": 8.57,
      "milesPerMonth": 1760,
      "gallonsPerMonth": 62.86,
      "monthly": 188.57,
      "annual": 2262.86,
      "costPerMile": 0.11,
      "fillUpsPerMonth": null
    },
    "long commute at $4.50": {
      "milesPerTrip": 80,
      "tripsPerMonth": 22,
      "mpg": 28,
      "pricePerGallon": 4.5,
      "gallonsPerTrip": 2.86,
      "costPerTrip": 12.86,
      "milesPerMonth": 1760,
      "gallonsPerMonth": 62.86,
      "monthly": 282.86,
      "annual": 3394.29,
      "costPerMile": 0.16,
      "fillUpsPerMonth": null
    }
  },
  "counterexample": "For a plug-in hybrid or an electric vehicle the miles run on electricity, so miles divided by mpg overstates fuel cost; skip this tool for those miles."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-13-keyword-gap/brief.md`
```
Source: weekly competitor keyword-gap pull for https://www.themodernwallet.com (competitors: calculator.net, bankrate.com, nerdwallet.com, smartasset.com, investopedia.com, mortgagecalculator.org, ramseysolutions.com, fidelity.com, themodestwallet.com). Every cluster row preserves 100% of discovered keywords (`Primary Keyword` + all `Supporting Variants`) with measured volume/KD from the gap engine — use those figures, do not re-pull them, and never drop `adjacent` or supporting variants (carry every member keyword of an approved cluster into the page's supporting keywords). Evaluate dispositions at the SERP-intent cluster level rather than repeating duplicate prose per spelling inflection.
Unattended run: save the chart to `reports/mindmap-pass/2026-12-13-keyword-gap.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.

# Clustered Competitor Keyword Gap — themodernwallet.com

- **Competitors (9):** calculator.net, bankrate.com, nerdwallet.com, smartasset.com, investopedia.com, mortgagecalculator.org, ramseysolutions.com, fidelity.com, themodestwallet.com
- **Total raw gap keywords preserved (0 cut):** 461 across **400** SERP-intent clusters

| # | Primary Keyword | Intent | Tier | Combined Vol (Primary) | Min KD | Comps | Supporting Variants (include ALL on target page & inventory) | Pre-Matched Existing Route(s) |
|---:|---|---|---|---:|---:|---:|---|---|
| 1 | credit cards | general | adjacent | 2919000 (1830000) | 66.0 | 3 | best credit cards (823000); credit card (165000); best credit cards 2026 (60500); best credit cards 2025 (40500) | `business-credit-card-with-ein-only` (src/data/guides-business.ts); `does-closing-a-credit-card-hurt-your-credit-score` (src/data/guides.ts) |
| 2 | social security | general | adjacent | 4090000 (4090000) | 90.0 | 2 | — | `2027-ssdi-cola` (src/data/guides.ts); `social-security-changes-2027` (src/data/guides.ts) |
| 3 | term life insurance | general | adjacent | 1500000 (1500000) | 70.0 | 3 | — | `whole-life-vs-term-life-insurance` (src/data/comparisons.ts); `term-life-vs-universal-life-insurance` (src/data/comparisons.ts) |
| 4 | how to budget | general | core | 1000000 (550000) | 59.0 | 3 | budget (450000) | `how-to-make-a-budget` (src/data/guides.ts); `how-to-budget-with-irregular-income` (src/data/guides.ts) |
| 5 | credit karma | general | adjacent | 3350000 (3350000) | 85.0 | 1 | — | none (new-page candidate) |
| 6 | best insurance | general | adjacent | 1000000 (550000) | 53.0 | 2 | insurance (450000) | `how-much-life-insurance-do-i-need` (src/data/guides.ts); `borrowing-against-life-insurance` (src/data/guides.ts) |
| 7 | whole life insurance | general | adjacent | 1220000 (1220000) | 67.0 | 2 | — | `whole-life-vs-term-life-insurance` (src/data/comparisons.ts); `whole-life-vs-universal-life-insurance` (src/data/comparisons.ts) |
| 8 | disability insurance | general | adjacent | 1220000 (1220000) | 70.0 | 2 | — | `short-term-vs-long-term-disability-insurance` (src/data/comparisons.ts) |
| 9 | estate planning lawyer | general | adjacent | 823000 (823000) | 24.0 | 1 | — | `first-time-estate-planning` (src/data/guides.ts); `advanced-estate-planning-strategies` (src/data/guides.ts) |
| 10 | fidelity aarp 401k warning | general | core | 1220000 (1220000) | 39.0 | 1 | — | none (new-page candidate) |
| 11 | refinance rates | general | core | 1220000 (1220000) | 84.0 | 2 | — | `best-student-loan-
```
### `reports/mindmap-pass/2026-12-13-keyword-gap/research/coverage-lookup.txt`
```
coverage_lookup: 404 candidate(s) vs 985 repo pages / 1019 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1575 past-chart lines

### /budget/fuel-cost-calculator  — row - · create new content
keyword: petrol expense calculator
reader question (new page intent): How much will fuel cost me per month?
lookup terms: fuel petrol expense   format cues: calculator pricing

Possible existing homes: none found in the repo page data, the search index or the sitemaps.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms: none
Commits naming the topic: none
Same run overlap: row - /petrol-expense-calculator (0.67)

### /mortgage/piti-calculator  — row - · create new content
keyword: mortgage calculator with taxes and insurance; escrow
reader question (new page intent): What is in my monthly mortgage payment?
lookup terms: piti mortgage taxe insurance escrow   format cues: calculator

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /mortgage/piti-calculator  [EXACT SLUG · in sitemap · src/data/spokes-mortgage.ts · topic match 0.4 on piti mortgage · same format: calculator]
    title: PITI Mortgage Calculator: All-In Monthly Payment
    desc:  Calculate your full PITI mortgage payment — principal, interest, property taxes, homeowner's insurance, and PMI — to see what you truly owe each month.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-25-autocomplete.md [table] | lens 1/2: 'mortgage calculator <state> / with taxes and insurance / property tax / escrow' 90 completions across ~45 states. Source: estimate (autocomplete) NOT measured. lookup: /mortgage/piti-calculator generic; no s
- 2026-11-25-autocomplete.md [exclusions] - mortgage DSCR/USDA/jumbo/land/mobile-home variants: single completions, covered by PITI/commercial pages or insufficient evidence; no new page.
- 2026-12-06-keyword-gap.md [table] | Direct-intent calculator gap (lookup: /compare/usda-loan-vs-fha-loan is a comparison (reader goal: choose between loans), not a payment tool). Cluster evidence: Primary: calculate usda mortgage 3,600 (KD 53); usda home
- 2026-12-06-keyword-gap.md [exclusions] - Dropped: celebrity net worth (off-mission, living-person biography), insurance product heads (off-mission per brief; none has a decision-tool fit), retailer/issuer credit-card brand queries, credit karma/rocket mortgag
- 2026-12-06-keyword-gap.md [exclusions] - Already served: fidelity aarp 401k warning (early 401k withdrawal cost; /retirement/401k-early-withdrawal-calculator/ and guides), us inflation calculator (/inflation-calculator/), salary/paycheck/tax-bracket tools liv
- 2026-12-09-tool-usage.md [table] | Seed self-employment-tax (68 people, 72 uses, 223 views; persona 33-year-old freelance UX designer, $95,000 profit; walked with no friction). After the set-aside number she asks what she can deduct. lookup: /guides/hom
Commits naming the topic: none
Same run overlap: row - /mortgage-calculator-with-taxes-and-insurance (0.6); row - /home-mortgage-calculator-including-taxes-and-insurance (0.6); row - /figure-mortgage-payments-with-taxes-and-insurance (0.6)

### /investing/compound-interest-calculator  — row - · create new content
keyword: daily compound interest calculator
reader question (new page intent): How much does daily compounding earn?
lookup terms: compound interest d
```
### `reports/mindmap-pass/2026-12-13-keyword-gap/research/cluster-dispositions.json`
```
[
{
"cluster": 1,
"primary": "credit cards",
"intent": "general",
"tier": "adjacent",
"volume": "2919000 (1830000)",
"kd": "66.0",
"supportingVariants": "best credit cards (823000); credit card (165000); best credit cards 2026 (60500); best credit cards 2025 (40500)",
"disposition": "exclude",
"home": "-",
"reason": "Credit-card/credit-monitoring product or retailer-card navigational head term; no calculator or primary-source angle, high KD, affiliate product intent already covered by /guides/best-cash-back-credit-cards and best-travel-credit-cards where relevant."
},
{
"cluster": 2,
"primary": "social security",
"intent": "general",
"tier": "adjacent",
"volume": "4090000 (4090000)",
"kd": "90.0",
"supportingVariants": "\u2014",
"disposition": "covered",
"home": "existing retirement/benefit routes per coverage-lookup",
"reason": "Existing guides/calculators serve the reader goal (see coverage-lookup.txt); limits/years are covered by already-published 2026/2027 pages; no new page."
},
{
"cluster": 3,
"primary": "term life insurance",
"intent": "general",
"tier": "adjacent",
"volume": "1500000 (1500000)",
"kd": "70.0",
"supportingVariants": "\u2014",
"disposition": "covered",
"home": "/calculators/life-insurance-needs + /compare/whole-life-vs-term-life-insurance",
"reason": "Existing life-insurance needs calculator and term/whole-life comparisons serve the intent; head-term KD too high to justify new page without quotes feed."
},
{
"cluster": 4,
"primary": "how to budget",
"intent": "general",
"tier": "core",
"volume": "1000000 (550000)",
"kd": "59.0",
"supportingVariants": "budget (450000)",
"disposition": "covered",
"home": "/budget, /net-worth, /calculators/debt-payoff-calculator, /inflation-calculator, advisor guides",
"reason": "Existing hubs/guides cover the intent; no new page."
},
{
"cluster": 5,
"primary": "credit karma",
"intent": "general",
"tier": "adjacent",
"volume": "3350000 (3350000)",
"kd": "85.0",
"supportingVariants": "\u2014",
"disposition": "exclude",
"home": "-",
"reason": "Credit-card/credit-monitoring product or retailer-card navigational head term; no calculator or primary-source angle, high KD, affiliate product intent already covered by /guides/best-cash-back-credit-cards and best-travel-credit-cards where relevant."
},
{
"cluster": 6,
"primary": "best insurance",
"intent": "general",
"tier": "adjacent",
"volume": "1000000 (550000)",
"kd": "53.0",
"supportingVariants": "insurance (450000)",
"disposition": "exclude",
"home": "-",
"reason": "Insurance quote/shopping head term (P&C, health, renters, travel, business): needs live carrier quotes the site cannot supply without invented figures; no calculator fit."
},
{
"cluster": 7,
"primary": "whole life insurance",
"intent": "general",
"tier": "adjacent",
"volume": "1220000 (1220000)",
"kd": "67.0",
"supportingVariants": "\u2014",
"disposition": "covered",
"home": "/calculators/life-insurance-needs + /compare/whole-life-vs-term-life-insurance",
"reason": "Existing life-insurance needs calculator and term/whole-life comparisons serve the intent; head-term KD too high to justify new page without quotes feed."
},
{
"cluster": 8,
"primary": "disability insurance",
"intent": "general",
"tier": "adjacent",
"volume": "1220000 (1220000)",
"kd": "70.0",
"supportingVariants": "\u2014",
"disposition": "covered",
"home": "/calculators/life-insurance-needs + /compare/whole-life-vs-term-life-insurance",
"reason": "Existing life-insurance needs calculator and term/whole-life compa
```
### `reports/mindmap-pass/2026-12-13-keyword-gap/research/serp-petrol-expense-calculator.json`
```
{
 "keyword": "petrol expense calculator",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [],
 "featured_snippet": null,
 "top10_domains": [
  "engineswork.com",
  "tools.funnylewis.com",
  "www.mrcalculator.net",
  "fuelcostcalc.com",
  "tools.bayloas.com",
  "calculatormatrix.com",
  "deeptools.io",
  "exacto.aces-hq.com",
  "carcalculator.org"
 ],
 "major_domains": [],
 "forum_domains": [],
 "serp_feature_mix": {
  "ai_overview": 1,
  "organic": 9,
  "people_also_ask": 1
 },
 "paa": [
  "How to calculate petrol expense?",
  "How do you calculate fuel expenses?",
  "How can I calculate my monthly petrol cost?",
  "How to calculate petrol costs for a trip?",
  "How much gas for a 200 mile trip?",
  "How to calculate petrol for a trip?"
 ],
 "related_searches": [],
 "recommended_shape": "standard article/guide is viable",
 "evidence": "AI Overview present",
 "se_results_count": 61
}

```
### `reports/mindmap-pass/2026-12-13-keyword-gap/research/serp-mortgage-calculator-texas.json`
```
{
 "keyword": "mortgage calculator texas",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [],
 "featured_snippet": null,
 "top10_domains": [
  "www.bankrate.com",
  "www.sofi.com",
  "finance.yahoo.com",
  "www.nytimes.com",
  "rodriguezgrouptx.com",
  "centraltx.benchmark.us",
  "www.mortgagerefinance.com",
  "www.lonestarmortgageoftexas.com"
 ],
 "major_domains": [
  "www.nytimes.com"
 ],
 "forum_domains": [],
 "serp_feature_mix": {
  "ai_overview": 1,
  "organic": 9,
  "related_searches": 1
 },
 "paa": [],
 "related_searches": [
  "Simple mortgage calculator texas",
  "5 year balloon mortgage calculator",
  "5 year balloon mortgage rates today",
  "10 year balloon mortgage calculator",
  "Bankrate loan calculator",
  "Usa mortgage calculator",
  "Bankrate mortgage refinance calculator",
  "Bankrate mortgage calculator 25 year"
 ],
 "recommended_shape": "standard article/guide is viable",
 "evidence": "1/10 major platforms (www.nytimes.com); AI Overview present",
 "se_results_count": 62
}

```
### `reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md`
```
# Link inspections (BUILD, 2026-12-13) - source files read from disk
- /budget hub (src/data/calculators.ts id "budget"): hub howItWorks section; no heading list; room for one sentence linking a spoke. Destination /budget/fuel-cost-calculator (new).
- /mileage-reimbursement-calculator (src/data/calculators.ts): howItWorks section on per-mile reimbursement; fuel cost per mile is adjacent. Link sentence fits howItWorks.
- /guides/how-to-make-a-budget (src/data/guides.ts): sections "Fixed Costs, Flexible Costs and Pay-Yourself-First Timing" and "Which Calculator Fits the Way You Make a Budget" list calculators; fuel is a variable cost.
- /mortgage/piti-calculator (src/data/spokes-mortgage.ts): howItWorks links /guides/property-tax-by-state-mortgage-payment and /property-tax-calculator; relatedSlugs [affordability-calculator, amortization-schedule, interest-only-calculator].
- /guides/property-tax-by-state-mortgage-payment (src/data/guides.ts): sections "Property Tax Added to a $400,000 Mortgage by State", "What Else Goes Into Escrow" (links PITI calculator); source Tax Foundation 2024 ACS Table 2 (state rates match saved capture).
- /mortgage/affordability-calculator and /property-tax-calculator: existing live destinations (coverage-lookup.txt).

```
### `reports/mindmap-pass/2026-12-13-keyword-gap/research/sources/tax-foundation-property-taxes-by-state.txt`
```
URL: https://taxfoundation.org/data/all/state/property-taxes-by-state-county/
Retrieved: 2026-12-13T08:12:06.934152+00:00

Property Taxes by State and County, 2026 | Tax Foundation Maps Skip to content Start typing to search... See previous versions of this post Property Taxes by State and County, 2026 March 16, 2026 March 17, 2026 9 min read By: Janelle Fritts Print Table of Contents See Related Resources Property taxes are the primary tool for financing local governments. In fiscal year 2023, property taxes comprised 28.9 percent of total state and local tax collections in the United States , more than any other source of tax revenue, despite being levied almost exclusively at the local (not state) level. Local governments rely heavily on property taxes to fund schools, roads, police departments, fire and emergency medical services, and other services associated with residency and property ownership. Property taxes accounted for 70.0 percent of local tax collections in fiscal year 2023. Some states with high property taxes, like New Hampshire and Texas , rely heavily on them in lieu of other major tax categories. This often involves greater devolution of authority to local governments, which are responsible for more government services than they are in states with greater reliance on state-level revenues like income or sales taxes. Other states, like New Jersey and Illinois , impose high property taxes alongside high rates in the other major tax categories. While no taxpayers in high-tax jurisdictions will be celebrating their yearly payments, property taxes are largely rooted in the benefit principle of taxation: the people paying the property tax A property tax is primarily levied on immovable property like land and buildings, as well as on tangible personal property that is movable, like vehicles and equipment. Property taxes are the single largest source of state and local revenue in the U.S. and help fund schools, roads, police, and other services. bills are most often the ones benefiting from the services (e.g., K-12 education, local surface roads, police and fire service, and parks). As Joan Youngman argues, a well-designed property tax , despite being the target of frequent political attacks, can be considered a good tax since it is usually transparent, simple, and stable, satisfying most of the principles of sound tax policy. Property taxes also tend to be more economically efficient than alternative sources of tax revenue. Although several states have recently discussed property tax repeal, the tax’s efficiency means that attempts to eliminate it and replace it with other sources of revenue are less conducive to economic growth than keeping the tax in place. Because property taxes are almost invariably levied locally, and millages (rates) are not directly comparable with each other across states, providing a useful state-level comparison can be difficult. In an effort to present a multifaceted view, we feature two maps focused on the property tax. The first looks at median property tax bills and effective property tax rates in each county in the United States, and the second compares effective tax rates across states. How do your county and state compare? 2026 Data 2025 2024 2023 2022 2021 2020 2019 2017 Expand or Collapse Table Table 1. Property Taxes by County Median Property Taxes Paid by County, 2024 (5-year estimate) State County Median Housing Value, 2024 ($) Median Property Taxes Paid, 2024 ($)(5-Year Estimate) Effect
```
### `reports/mindmap-pass/2026-12-13-keyword-gap/research/sources/cfpb-escrow.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/
Retrieved: 2026-12-13T08:07:58.506148Z

What is an escrow or impound account? | Consumer Financial Protection Bureau Skip to main content last reviewed: NOV 09, 2026 What is an escrow or impound account? An escrow account, sometimes called an impound account depending on where you live, is set up by your mortgage lender to pay certain property-related expenses. The money that goes into the account comes from a portion of your monthly mortgage payment. An escrow account helps you pay these expenses because you send money through your lender or servicer, every month, instead of having to pay a big bill once or twice a year. Many lenders require that you pay your taxes and insurance using escrow, so they can make sure that the bill gets paid. Your mortgage servicer will manage the escrow account and pay these bills on your behalf. Sometimes, escrow accounts may also be required by law. Your property taxes and insurance premiums can change from year to year. Your escrow payment—and with it, your total monthly payment will change accordingly. Tip: If your loan doesn’t include an escrow account, you will have to plan to pay these large expenses yourself. Be sure you budget for these extra costs and stay current on your taxes and insurance payments. If you fail to pay your property taxes, your state or local government may impose fines and penalties or place a tax lien on your home. You could also face foreclosure. In addition, if you fail to pay your taxes or insurance, your lender may: Add the amounts to your loan balance Add an escrow account to your loan Purchase new homeowners insurance for you and bill you for it. This lender-purchased insurance, known as force-placed insurance , is usually more expensive than homeowners insurance you pay on your own and generally protects only the lender's interest in the property . Even if your lender does not require an escrow account, consider requesting one voluntarily. An escrow account makes it easier to budget for your large property-related bills by paying small amounts with each mortgage payment. That way you don’t have to scramble to pay a large property tax bill or insurance premium when it comes due. Don't see what you're looking for? Browse related questions Why did my monthly mortgage payment go up or change? What's the difference between a mortgage lender and a mortgage servicer? What is homeowner's insurance? Why is homeowner's insurance required? Learn more about mortgages Search for your question Search Searches are limited to 75 characters. Page last modified Nov. 13, 2026 @ 10:27 AM EST About us The Consumer Financial Protection Bureau is a 21st century agency that implements and enforces Federal consumer financial law and ensures that markets for consumer financial products are transparent, fair, and competitive. Learn how the CFPB can help you The content on this page provides general consumer information. It is not legal advice or regulatory guidance. The CFPB updates this information periodically. This information may include links or references to third-party resources or content. We do not endorse the third-party or guarantee the accuracy of this third-party information. There may be other resources that also serve your needs.

```
### `reports/mindmap-pass/2026-12-13-keyword-gap/research/sources/eia-gasoline-prices.txt`
```
URL: https://www.eia.gov/petroleum/gasdiesel/
Retrieved: 2026-12-13T08:08:03.697220Z

Gasoline and Diesel Fuel Update - U.S. Energy Information Administration (EIA) Petroleum & Other Liquids Skip to page content Overview Browse Data Summary Prices Crude reserves and production Refining and processing Imports/exports Movements Stocks Consumption/sales Search by Tag Major Topics Find by Most popular Consumption/demand Exports/imports Forecasts/projections Inventories/stocks Prices Production/supply Refining Reserves All reports Alphabetical Recurring Tag Cloud Glossary FAQS Gasoline and Diesel Fuel Update Home Gasoline and Diesel Fuel Update Gasoline Release Date: December 8, 2026 Next Release Date: December 15, 2026 Diesel Fuel Release Date: December 8, 2026 Next Release Date: December 15, 2026 U.S. Regular Gasoline Prices*(dollars per gallon) full history XLS Change from 11/23/26 11/30/26 12/07/26 2 year ago year ago week ago U.S. 3.642 3.505 3.464 0.456 0.524 -0.041 East Coast (PADD1) 3.582 3.449 3.425 0.426 0.533 -0.024 New England (PADD1A) 3.778 3.633 3.511 0.521 0.567 -0.122 Central Atlantic (PADD1B) 3.950 3.814 3.704 0.588 0.669 -0.110 Lower Atlantic (PADD1C) 3.305 3.177 3.232 0.307 0.443 0.055 Midwest (PADD2) 3.380 3.187 3.166 0.358 0.446 -0.021 Gulf Coast (PADD3) 3.125 3.065 3.003 0.400 0.510 -0.062 Rocky Mountain (PADD4) 3.502 3.362 3.260 0.474 0.616 -0.102 West Coast (PADD5) 4.805 4.693 4.614 0.787 0.658 -0.079 West Coast less California 4.272 4.131 4.037 0.553 0.429 -0.094 See less See more States Change from 11/23/26 11/30/26 12/07/26 2 year ago year ago week ago California 5.274 5.187 5.132 0.991 0.859 -0.055 Colorado 3.275 3.135 3.104 0.372 0.785 -0.031 Florida 3.391 3.281 3.358 0.270 0.501 0.077 Massachusetts 3.724 3.585 3.449 0.466 0.507 -0.136 Minnesota 3.423 3.252 3.181 0.329 0.323 -0.071 New York 3.972 3.795 3.677 0.590 0.661 -0.118 Ohio 3.032 2.764 2.824 0.033 0.169 0.060 Texas 3.033 3.007 2.948 0.388 0.493 -0.059 Washington 4.603 4.466 4.281 0.456 0.301 -0.185 Cities Boston 3.741 3.614 3.493 0.510 0.560 -0.121 Chicago 3.953 3.712 3.692 0.473 0.597 -0.020 Cleveland 3.124 2.834 2.886 0.043 0.165 0.052 Denver 3.117 2.968 2.986 0.316 0.735 0.018 Houston 3.112 3.035 2.969 0.419 0.554 -0.066 Los Angeles 5.208 5.124 5.085 0.986 0.805 -0.039 Miami 3.463 3.386 3.397 0.298 0.493 0.011 New York City 3.847 3.678 3.573 0.635 0.655 -0.105 San Francisco 5.264 5.228 5.162 1.004 0.923 -0.066 Seattle 4.768 4.651 4.526 0.468 0.264 -0.125 U.S. On-Highway Diesel Fuel Prices*(dollars per gallon) full history XLS Change from 11/23/26 11/30/26 12/07/26 2 year ago year ago week ago U.S. 5.695 5.474 5.286 1.828 1.621 -0.188 East Coast (PADD1) 5.619 5.449 5.327 1.792 1.598 -0.122 New England (PADD1A) 6.064 5.868 5.774 2.019 1.734 -0.094 Central Atlantic (PADD1B) 6.146 5.945 5.831 2.081 1.883 -0.114 Lower Atlantic (PADD1C) 5.378 5.223 5.094 1.662 1.477 -0.129 Midwest (PADD2) 5.671 5.388 5.161 1.736 1.526 -0.227 Gulf Coast (PADD3) 5.294 5.104 4.943 1.813 1.616 -0.161 Rocky Mountain (PADD4) 5.772 5.528 5.247 1.918 1.749 -0.281 West Coast (PADD5) 6.709 6.501 6.258 2.139 1.888 -0.243 West Coast less California 6.079 5.910 5.666 1.984 1.722 -0.244 California 7.436 7.184 6.942 2.319 2.080 -0.242 *prices include all taxes Download image What we pay for in a gallon of: Regular Gasoline September 2026 Retail price: $4.36/gallon Diesel September 2026 Retail price: $6.29/gallon Taxes Distribution & Marketing Refining Crude Oil 12% 11% 25% 52% 10% 10% 44% 
```


# PAGE-SPECIFIC WRITER INSTRUCTIONS FOR `fuel-cost-calculator` (these override anything above that conflicts)

## What this page is
A SPOKE page under the Budget hub with a live calculator rendered ABOVE the prose (the calculator is already built; do not describe building it). Operator register, page type `calculator`, depth: write about 1,300 to 1,700 words of reader-facing prose with zero filler. Reader question and its answer go first.

## Client records: DO NOT USE
Ignore the "Matched First-Party Client, Owned-App & Operator Experience Records" block above. No client, practice or fleet observation belongs on this page (no case applies). Do not invent any experience.

## The tool as built (describe exactly this)
Inputs: miles per trip (round trip for a commute), trips per month, miles per gallon, price per gallon, fuel tank size in gallons (optional). Outputs: cost per trip, cost per month, cost per year, cost per mile, fill-ups per month. Starting values are labeled examples: 30 miles a trip, 22 trips a month, 28 mpg, $3.50 a gallon, 13 gallon tank. They are examples, not market claims. The tool does not apply to electric vehicles.

## CLOSED FACT LIST (anything not on this list, you do not know)
Formula: gallons = miles / mpg. Cost = gallons x price per gallon. Monthly cost = (miles per month / mpg) x price. Annual cost = monthly cost x 12. Cost per mile = price / mpg.
Worked example (labeled example inputs): 30 miles a trip x 22 trips = 660 miles a month. 660 / 28 mpg = 23.57 gallons. 23.57 x $3.50 = $82.50 a month, $990 a year, $3.75 a trip (1.07 gallons a trip), 12 cents a mile. With a 13 gallon tank that is 1.81 fill-ups a month.
Three commutes at 28 mpg, $3.50 a gallon, 22 trips a month (the executed model): short = 10 miles round trip, 220 miles, 7.86 gallons, $27.50 a month, $330 a year, $1.25 a trip. Average = 30 miles round trip, 660 miles, 23.57 gallons, $82.50 a month, $990 a year, $3.75 a trip. Long = 80 miles round trip, 1,760 miles, 62.86 gallons, $220.00 a month, $2,640 a year, $10.00 a trip.
Sensitivity on the long commute: at 20 mpg $308.00 a month ($3,696 a year); at 40 mpg $154.00 a month ($1,848 a year); at $3.00 a gallon $188.57 a month ($2,262.86 a year); at $4.50 a gallon $282.86 a month ($3,394.29 a year). So going from 28 to 20 mpg adds $88.00 a month, and a $1.00 swing in price near $3.50 moves the month by about $62.86 on 80-mile trips.
How to work out your own mpg (arithmetic, no outside source): fill the tank, note the odometer, drive, fill again. Miles driven since the last fill divided by gallons added is your mpg. Do this over two or three fill-ups and average them.
EIA reference (U.S. Energy Information Administration weekly Gasoline and Diesel Fuel Update, release date December 8, 2026, https://www.eia.gov/petroleum/gasdiesel/): U.S. regular gasoline averaged $3.464 a gallon on 12/07/26. By region on that date: Gulf Coast $3.003, Midwest $3.166, Rocky Mountain $3.260, Central Atlantic $3.704, West Coast $4.614. These are reference points only, not a price the reader will pay. Link the EIA page where you cite them and tell the reader to use the price on their own receipt. The next EIA release date shown on the page is December 15, 2026.
Do not state any fact about driving behavior, tire pressure, speed, air conditioning or Google Maps with a number or a source; you may say in plain words that real mpg moves with speed, load, weather and tire pressure and that the trip computer or fill-up math shows the reader's real figure.

## REQUIRED STRUCTURE (map to the guide schema; the page builder maps these to the spoke template)
- `introText`: 2 paragraphs. Sentence 1 answers the reader question outright with the formula AND the worked number ($82.50 a month for 660 miles at 28 mpg and $3.50 a gallon, labeled as an example). Natural mention of "fuel cost calculator" and "petrol expense calculator" (the same thing, quoted in gallons and dollars) in the first paragraph. Operator voice, "you". One-sentence tee-up after the answer only if it fits (`teeup-exempt:` allowed). Include "At ModernWallet, we..." ONLY if you make a company claim; otherwise skip.
- Section 1 heading EXACTLY: "Monthly Fuel Cost Formula and Worked Example" (answer placement). Formula, worked example with all steps, labeled as example inputs.
- Section 2 heading EXACTLY: "Three Commutes Compared". Attribution at the first finding: "In our internal cost analysis, we modeled three commutes ... Assuming 22 trips a month, 28 mpg and $3.50 a gallon..." Then the structured `table` (headers: Commute, Miles per month, Gallons, Cost per month, Cost per year; one row each for short, average, long) and a 180 to 240 word 3-scenario model write-up, and an explicit walk-away counterexample paragraph beginning "When to walk away (counterexample):" covering electric and plug-in hybrid miles (skip this tool for those miles) and the point that the answer flips when real mpg or price differs from the entered numbers. This section must sit in the top half of the page (it is section 2). Link the matched site calculators prominently here: [Budget calculators](/budget/), [Monthly Budget Calculator](/budget/monthly-budget-calculator/).
- Section 3 heading: "What Raises Your Real Fuel Bill". Use the sensitivity numbers (mpg and price), the EIA regional reference points with the EIA link, and how to measure your own mpg. Link [mileage reimbursement calculator](/mileage-reimbursement-calculator/) (work drivers compare fuel spend to reimbursement) once. Bullets allowed (use `bullets`).
- Section 4 heading: "How Fuel Cost Fits in a Budget". Fuel is a variable cost; divide the annual figure by 12; link [how to make a budget](/guides/how-to-make-a-budget/) once. Do not invent budget percentages.
- `takeaway` (heading "Our Takeaway"): answer, evidence basis ("our internal cost modeling"), and the condition that flips it: electric and plug-in hybrid miles, or an mpg or price far from what was entered. End the page body with a concrete next action using the primary keyword phrase "fuel cost calculator".
- `faqItems`: 5 to 6 questions, sentence case, each answer leads with the direct answer: "How do I calculate my monthly fuel expense?", "How do I calculate trip fuel cost?", "How do I work out my mpg?", "How many times will I fill my tank each month?", "What is a petrol expense calculator?", "Does this fuel cost calculator work for an electric car?". (Skip the Google Maps question: not in our sources.) One FAQ answer links [how to make a budget](/guides/how-to-make-a-budget/).
- `reviewerNote` required (Publisher's Take, 2 sentences, at least 18 words, zero em-dashes, name a concrete friction point such as using sticker mpg instead of real mpg).
- Allowed external URLs ONLY those in the allowed-urls file. Allowed internal routes: /budget/, /budget/monthly-budget-calculator/, /budget/fuel-cost-calculator/, /mileage-reimbursement-calculator/, /guides/how-to-make-a-budget/, /budget/zero-based-budget-calculator/.
- `inlineCta.buttonHref` is not used on this site (the page builder ignores it): set it to "/budget/". ctaTitle/ctaText/ctaButton: short, subject specific.
- Never write pricing disclaimers, "not financial advice" at the top; one short bottom note in `sourceNote` is fine.

# ADDED FACTS (round 2): cost per mile 3.50/28 = 12.5 cents; at 20 mpg 17.5 cents; at 40 mpg 8.75 cents; at $3.00 11 cents (10.7); at $4.50 16 cents (16.1). 80-mile commute: 28 to 20 MPG adds $88.00 a month; a $1.00 price rise adds $62.86 a month. EIA U.S. regional range on 12/07/26: $3.003 Gulf Coast to $4.614 West Coast (difference $1.611).
