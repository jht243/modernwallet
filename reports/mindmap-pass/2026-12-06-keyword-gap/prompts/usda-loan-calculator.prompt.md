# Approved Page Assignment: `/mortgage/usda-loan-calculator/` (`usda-loan-calculator`)
- **Action ID:** `A6` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** USDA Loan Calculator: Payment With Guarantee Fees
- **Page Type / Format / Medium:** calculator | calculator - payment depends on price, rate, term and USDA fees | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What would my monthly payment be on a USDA home loan? [PAA unread - no DataForSEO key; ac 38 question completions, how/what pattern: how usda loan calculator works, how much usda loan do i qualify for calculator]
- **Working Answer (Col 11):** A USDA guaranteed loan charges a 1.00% upfront guarantee fee (financeable) and a 0.35% annual fee for FY 2027 per USDA bulletin; on a $250,000 loan the upfront fee is $2,500 and the annual fee is about $73 a month, added to principal, interest, taxes and insurance. Shape: figure.
- **Answer Placement (Col 12):** section 1: "USDA Loan Calculator" (tool with opening answer above it)

## Demand & Differentiation Context
- **Problem / Gap:** Direct-intent calculator gap (lookup: /compare/usda-loan-vs-fha-loan is a comparison (reader goal: choose between loans), not a payment tool). Cluster evidence: Primary: calculate usda mortgage 3,600 (KD 53); usda home loan calculator 1,600 (KD 50). Intake cached 2026-11-15.
- **Keyword Evidence:** "Primary: calculate usda mortgage 3,600 (KD 53); usda home loan calculator 1,600 (KD 50). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/)."
- **Why New Page / Angle:** lookup: /compare/usda-loan-vs-fha-loan is a comparison (reader goal: choose between loans), not a payment tool. Mortgage hub has FHA and VA calculators but no USDA. No commits touch the route.
- **Intent-Based Our Takeaway:** "Compare the USDA payment with FHA and conventional using the same price; USDA wins when low mortgage-insurance cost and eligibility fit, and loses when location or income limits exclude you. Fees can change each fiscal year."

## Eligible Internal & Testing Evidence Pool for Page Type `how-to-or-workflow-guide` (Unranked — Choose Best Option or Combine Multiple)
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
  - Former U.S. Army Captain (Military Intelligence, 35D, 2009-2020): Horn of Africa political/economic/threat intelligence; trained 50+ Ugandan and 20+ Tanzanian military officers for Somalia and DRC deployments
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/mortgage/usda-loan-calculator/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/freelance-rate/day-rate-calculator",
    "title": "Day Rate Calculator: What to Charge Per Day",
    "placementInstruction": "Link and call out `/freelance-rate/day-rate-calculator` (Day Rate Calculator: What to Charge Per Day) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/mortgage/home-affordability-calculator",
    "title": "Home Affordability Calculator: How Much House Can I Afford?",
    "placementInstruction": "Link and call out `/mortgage/home-affordability-calculator` (Home Affordability Calculator: How Much House Can I Afford?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/tax-resolution/back-taxes-impact-calculator",
    "title": "Back Taxes Impact Calculator: What Happens to Your Life",
    "placementInstruction": "Link and call out `/tax-resolution/back-taxes-impact-calculator` (Back Taxes Impact Calculator: What Happens to Your Life) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-057",
    "publicDescription": "A gaming platform with a recorded history of 60,000 daily players",
    "relationship": "Client projects",
    "topic": "Gaming operations",
    "workSummary": "Existing records describe a gaming platform supporting 60,000 daily players and seven custom games. This is a historical figure, not a current operating claim.",
    "possibleUses": "Game-platform operation, player onboarding, rewards and engagement.",
    "limits": "Approved description and exact quotes only. Do not add new measurements, dates, performance results or a current operating scale.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A gaming platform with a recorded history of 60,000 daily players, we saw this exact workflow bottleneck around gaming operations...\" or \"As we saw working with A gaming platform with a recorded history of 60,000 daily players, a tool like this fits best when...\"",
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
1. **USDA Loan Calculator** — Tool: price, down payment, rate, term, tax, insurance; shows financed fee and annual fee
2. **USDA Guarantee Fees** — FY 2027 fees from the USDA bulletin and how annual fee is computed
3. **Who Qualifies** — Eligibility basics from USDA (cite; no invented income limits)
4. **USDA vs FHA vs Conventional** — Link to existing comparison
5. **FAQs** — PAA

## Approved Internal Outbound Links
- {"source": "/mortgage/usda-loan-calculator/", "target": "/mortgage/fha-calculator/", "section": "Compare payments", "anchor": "FHA loan calculator", "purpose": "Reader continues to the related existing page", "inspection": {"path": "src/data/spokes-mortgage.ts", "sha256": "428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4"}}
- {"source": "/mortgage/usda-loan-calculator/", "target": "/mortgage/va-loan-calculator/", "section": "Zero down options", "anchor": "VA loan calculator", "purpose": "Reader continues to the related existing page", "inspection": {"path": "src/data/spokes-mortgage.ts", "sha256": "428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4"}}

## Reviewer Guardrails (Must Respect)
- F1
- F2
- F3
- F4
- F5
- F6
- F7

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"calculated"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write-b2",
  "route": "/mortgage/usda-loan-calculator/",
  "readerQuestion": "What would my monthly payment be on a USDA home loan? [PAA unread - no DataForSEO key; ac 38 question completions, how/what pattern: how usda loan calculator works, how much usda loan do i qualify for calculator]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/approval-manifest.json",
      "sha256": "cc9842849aa1d0ce7328848db9814002943ceae33a5c4faa1daf5234ad28d5f7"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/chart-review.json",
      "sha256": "17e15adb46828564bb43d903ab72d846625bdfe37417129cdf8ad44ff1155c3d"
    },
    "actionId": "A6"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Page top, directly under the opening answer",
    "reason": "The reader's own inputs change the answer.",
    "readerInputs": [
      "See tool inputs in brief"
    ],
    "interaction": {
      "decision": "build",
      "reason": "Price, rate and down payment change the payment and fee dollar amounts"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static result cards answer faster; no sequence needs motion."
    }
  },
  "basis": "calculated",
  "decisionGap": "Readers cannot see on this site how the USDA guarantee fees change a monthly payment, or that the annual fee shrinks with the scheduled balance.",
  "finding": "For a $250,000 loan at an illustrative 6.5% over 30 years with $3,000 a year of property tax and $1,200 of insurance, the payment before USDA fees is $1,580.17 of principal and interest. With the fiscal year 2027 fees (1.00% upfront, 0.35% annual), the upfront fee is $2,500 and the first-year annual fee is $72.55 a month on our scheduled-balance approximation (about $72.92 using the flat starting balance), falling to $54.01 in year 15. The first-year payment is $2,002.72 and the last-year payment is $1,933.09. If a lender adds the upfront fee to the loan, the loan is $252,500 and the first-year payment is $2,019.24. At the 0.5% statutory ceiling the first-year annual fee is $103.64 a month.",
  "conditions": "Fixed rate, level principal-and-interest payment, fees as entered, annual fee on the average of the 12 monthly scheduled balances in each loan year (our approximation of the average annual scheduled unpaid principal balance in 7 CFR 3555.107(h)), reader-entered taxes and insurance. Fees are for fiscal year 2027 (October 1, 2026 to September 30, 2027) and can change.",
  "whatWouldChange": "A new fiscal-year fee, a lender that structures or finances the fee differently, an actual USDA handbook method that differs from our approximation, or ineligibility for the program under USDA's location and income rules.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/usda-loan-calculator/cases.json",
    "sha256": "42a3f938e3d0cdab40e72dc454ade1762aedc901cc0b1ee52f48c0581029082b"
  },
  "caseDecisions": "Retrieved records in cases.json were reviewed. None is a client observation about this calculation or a tested outcome, so no named or anonymized client case is used; the editorial 'we' is limited to the internal calculation described in provenance.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/brief.md",
      "sha256": "013adf3fd252856e3da6e036a4685814cb42767592c0be250284beafa09a0ee4"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/coverage-lookup.txt",
      "sha256": "2a21cbc47acfb325baea71356cb4e1a53533a17342e3dc4554cf14fc767d273f"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/cluster-dispositions.json",
      "sha256": "d3d3c9fec0525cfe7b74fc8632a965fa644720f3816bdf0c39d47a1e6b0bc082"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/serp.json",
      "sha256": "27faeef906646abd31d6bc60f959788bee6773d632f0593ce2f6a6f80759648b"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/usda-bulletin2.txt",
      "sha256": "f02c63e83537119978cba38fc1a4f76f5572635d8aaa145d2a8fa4dfc4cc3e1e"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/usda-bulletin.txt",
      "sha256": "de2f77b8ccad3b33ad4111b585f0069ba51a0ddd7fcfc09cb0c83e4e9b932d9e"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfr-7-3555-107.txt",
      "sha256": "dc48d175e32d72f0f0edb2ee5640164f6b279c081f5b5401818a9648d3dab6db"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "src/components/UsdaLoanCalculator.tsx",
      "sha256": "18bc347c4f081d363805ce9496ea1f5473ea4eaaab25b76defad9acef08121d9"
    },
    {
      "path": "src/lib/usda-loan.ts",
      "sha256": "a9c410e7ba06942b2d1e6bd019a7dead92df45beb6eeb5a4ca5632ef8dc0ffdc"
    },
    {
      "path": "scripts/test-usda-loan.mjs",
      "sha256": "31ef0725051fd822a7e68c2b973533c46473003b144374b279918728de2e8257"
    }
  ],
  "method": "Python model (model.py, independent of the TypeScript engine) amortizes the loan monthly, averages the 12 scheduled balances in each loan year, multiplies by the annual fee rate and divides by 12. scripts/test-usda-loan.mjs checks the TypeScript engine against it.",
  "units": "US dollars per month; percent",
  "limitations": "USDA's handbook method for the annual fee base was not captured, so the fee is labeled approximate. The bulletin does not say the upfront fee can be financed, so adding it to the loan is a reader scenario only. No income limits, eligibility areas or lender requirements are modeled. The 6.5% rate, taxes and insurance are illustrative inputs, not market data.",
  "counterexample": "Walk away from the USDA payment if the property or your household income is outside USDA's eligibility rules, because the loan is then unavailable regardless of the lower payment; an FHA or conventional quote is the comparison to run.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/usda-loan-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/usda-loan-calculator/model.py",
      "sha256": "59ec3a929bb139cda8219fb22dfdfef1c80e09793f1d45c2f19fe1617e989543"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/brief.md",
        "sha256": "013adf3fd252856e3da6e036a4685814cb42767592c0be250284beafa09a0ee4"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/usda-bulletin2.txt",
        "sha256": "f02c63e83537119978cba38fc1a4f76f5572635d8aaa145d2a8fa4dfc4cc3e1e"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfr-7-3555-107.txt",
        "sha256": "dc48d175e32d72f0f0edb2ee5640164f6b279c081f5b5401818a9648d3dab6db"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/usda-loan-calculator/output.json",
      "sha256": "f550ca362fbf4498566d5d8adc6322255ec5ed8006bf83c495dd32b06e0ffedf"
    }
  },
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Calculated from USDA's fiscal year 2027 fee bulletin and 7 CFR 3555.107; no lender, client or product test is claimed.",
    "publicMethod": "In our internal calculation we modeled three USDA fee scenarios on a $250,000 loan using the fiscal year 2027 fees and 7 CFR 3555.107, with the annual fee charged on the scheduled balance each year. Readers can reproduce each row by entering the same price, rate, term and fees in the calculator above.",
    "placement": "Top half, in the opening answer section, then repeated in Our Takeaway"
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "method": "P&I by standard amortization; annual fee = annual fee % x mean of the 12 monthly scheduled balances in the loan year, charged 1/12 monthly. Rate 6.5% and tax/insurance are illustrative reader-style inputs, not market data.",
  "units": "US dollars per month; percent",
  "scenarios": [
    {
      "price": 250000,
      "down": 0,
      "ratePct": 6.5,
      "termYears": 30,
      "upfrontPct": 1.0,
      "annualPct": 0.35,
      "upfrontAddedToLoan": false,
      "baseLoan": 250000,
      "upfrontFee": 2500.0,
      "loanAmount": 250000,
      "principalAndInterest": 1580.17,
      "year1AvgBalance": 248734.26,
      "year1AnnualFee": 870.57,
      "year1MonthlyFee": 72.55,
      "year15MonthlyFee": 54.01,
      "lastYearMonthlyFee": 2.92,
      "year1Payment": 2002.72,
      "lastYearPayment": 1933.09,
      "totalAnnualFees": 17169.45,
      "monthlyTaxIns": 350.0
    },
    {
      "price": 250000,
      "down": 0,
      "ratePct": 6.5,
      "termYears": 30,
      "upfrontPct": 1.0,
      "annualPct": 0.35,
      "upfrontAddedToLoan": true,
      "baseLoan": 250000,
      "upfrontFee": 2500.0,
      "loanAmount": 252500.0,
      "principalAndInterest": 1595.97,
      "year1AvgBalance": 251221.6,
      "year1AnnualFee": 879.28,
      "year1MonthlyFee": 73.27,
      "year15MonthlyFee": 54.55,
      "lastYearMonthlyFee": 2.95,
      "year1Payment": 2019.24,
      "lastYearPayment": 1948.92,
      "totalAnnualFees": 17341.14,
      "monthlyTaxIns": 350.0
    },
    {
      "price": 250000,
      "down": 0,
      "ratePct": 6.5,
      "termYears": 30,
      "upfrontPct": 1.0,
      "annualPct": 0.5,
      "upfrontAddedToLoan": false,
      "baseLoan": 250000,
      "upfrontFee": 2500.0,
      "loanAmount": 250000,
      "principalAndInterest": 1580.17,
      "year1AvgBalance": 248734.26,
      "year1AnnualFee": 1243.67,
      "year1MonthlyFee": 103.64,
      "year15MonthlyFee": 77.16,
      "lastYearMonthlyFee": 4.17,
      "year1Payment": 2033.81,
      "lastYearPayment": 1934.34,
      "totalAnnualFees": 24527.79,
      "monthlyTaxIns": 350.0
    }
  ],
  "firstYearFlatApproximation": 72.92,
  "note": "Flat 0.35% of the starting $250,000 balance is $72.92 a month, the first-year approximation; the scheduled-balance method lowers it each year."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-06-keyword-gap/brief.md`
```
> Source: weekly competitor keyword-gap pull for https://www.themodernwallet.com (competitors: calculator.net, bankrate.com, nerdwallet.com, smartasset.com, investopedia.com, mortgagecalculator.org, ramseysolutions.com, fidelity.com, themodestwallet.com). Every cluster row preserves 100% of discovered keywords (`Primary Keyword` + all `Supporting Variants`) with measured volume/KD from the gap engine — use those figures, do not re-pull them, and never drop `adjacent` or supporting variants (carry every member keyword of an approved cluster into the page's supporting keywords). Evaluate dispositions at the SERP-intent cluster level rather than repeating duplicate prose per spelling inflection.
> Unattended run: save the chart to `reports/mindmap-pass/2026-12-06-keyword-gap.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.
>
> Site notes: heavily calculator-led; where a gap keyword is best served by a CALCULATOR, build the tool. YMYL finance guardrail: never invent rates/limits/thresholds; cite official sources; no individualized advice. Data cached (21d old, DFS/SEMRUSH cache); keyword-gap.json at reports/seo-research/keyword-gap.json. Prior keyword-gap run: 2026-11-15 (dedup against it and recent commits). Exclude brand/navigational competitor-product queries (e.g. credit karma, rocket mortgage, zillow/nerdwallet/bankrate-branded calculators) unless a credible independent page exists; insurance-product head terms are off-mission unless a calculator/decision tool fits.

# Clustered Competitor Keyword Gap — themodernwallet.com

- **Competitors (9):** calculator.net, bankrate.com, nerdwallet.com, smartasset.com, investopedia.com, mortgagecalculator.org, ramseysolutions.com, fidelity.com, themodestwallet.com
- **Total raw gap keywords preserved (0 cut):** 473 across **411** SERP-intent clusters

| # | Primary Keyword | Intent | Tier | Combined Vol (Primary) | Min KD | Comps | Supporting Variants (include ALL on target page & inventory) | Pre-Matched Existing Route(s) |
|---:|---|---|---|---:|---:|---:|---|---|
| 1 | credit cards | general | adjacent | 2919000 (1830000) | 66.0 | 3 | best credit cards (823000); credit card (165000); best credit cards 2026 (60500); best credit cards 2025 (40500) | `business-credit-card-with-ein-only` (src/data/guides-business.ts); `does-closing-a-credit-card-hurt-your-credit-score` (src/data/guides.ts) |
| 2 | social security | general | adjacent | 4090000 (4090000) | 90.0 | 2 | — | `2027-ssdi-cola` (src/data/guides.ts); `social-security-changes-2027` (src/data/guides.ts) |
| 3 | term life insurance | general | adjacent | 1500000 (1500000) | 70.0 | 3 | — | `whole-life-vs-term-life-insurance` (src/data/comparisons.ts); `term-life-vs-universal-life-insurance` (src/data/comparisons.ts) |
| 4 | how to budget | general | core | 1000000 (550000) | 59.0 | 3 | budget (450000) | `how-to-make-a-budget` (src/data/guides.ts); `how-to-budget-with-irregular-income` (src/data/guides.ts) |
| 5 | credit karma | general | adjacent | 3350000 (3350000) | 85.0 | 1 | — | none (new-page candidate) |
| 6 | best insurance | general | adjacent | 1000000 (550000) | 53.0 | 2 | insurance (450000) | `how-much-life-insurance-do-i-need` (src/data/guides.ts); `borrowing-against-life-insurance` (src/data/guides.ts) |
| 7 | whole life insurance | general | adjacent | 1220000 (1220000) | 67.0 | 2 | — | `whole-life-vs-term-life-insurance` (
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/coverage-lookup.txt`
```
coverage_lookup: 12 candidate(s) vs 941 repo pages / 967 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1454 past-chart lines

### /apr-calculator/  — row - · create new content
keyword: apr calculator; interest rate calculator
reader question (new page intent): How do I calculate the APR of a loan with fees?
lookup terms: apr interest rate   format cues: calculator

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /compare/factor-rate-vs-interest-rate  [in sitemap · src/data/comparisons-business.ts · topic match 0.67 on interest rate]
    title: Factor Rate vs Interest Rate: Key Differences
    desc:  Factor rate vs interest rate: a 1.40 factor on $100,000 is a fixed $40,000 fee (~95% APR). See why a factor rate never shrinks and APR does.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-23-trend-lane-c.md [table] | [coverage / top-10] Lane B: 'rule of 78 calculator' (0 clicks, 3 impr, pos 64.33) is UNCOVERED. Lens 1 direct intent; Lens 2 cluster 'Rule of 78 loan interest': rule of 78 1,000/mo; what is the rule of 78 210; rule of 
- 2026-11-23-xtrends.md [table] | Lens 1 direct intent + news-driven (brief bullet 2). Autocomplete (estimate, NOT measured): 'credit card interest cap trump', 'credit card interest cap when does it start' (31 completions). lookup: EXACT SLUG /credit-c
- 2026-11-25-autocomplete.md [table] | lens 1/2: 'debt payoff calculator' cluster, 181 completions + 65 template/planner variants (avalanche, snowball, multiple loans/cards, extra payments, biweekly, lump sum, how long, payoff date). Source: estimate (autoc
- 2026-11-25-autocomplete.md [table] | lens 1/2: 'compound interest calculator excel / google sheets / formula / spreadsheet / template' 28 completions. Source: estimate (autocomplete) NOT measured. lookup: /investing/compound-interest-calculator/ is a web 
- 2026-11-25-autocomplete.md [table] | lens 1/2: 'mortgage calculator <state> / with taxes and insurance / property tax / escrow' 90 completions across ~45 states. Source: estimate (autocomplete) NOT measured. lookup: /mortgage/piti-calculator generic; no s
- 2026-12-03-xtrends.md [table] | News-driven plus evergreen: a More Perfect Union exposé (Dec 2) on rent-splitting apps went viral; NCLC's 2026 comments report Flex charges a $5.99 subscription, a 0.5% processing fee on all rent and a 3% split fee on 
Commits naming the topic: none
Same run overlap: none

### /sales-tax-calculator/  — row - · create new content
keyword: sales tax calculator
reader question (new page intent): How do I add or back out sales tax from a price?
lookup terms: sale tax   format cues: calculator pricing

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /compare/sales-tax-vs-use-tax  [in sitemap · src/data/comparisons.ts · topic match 1.0 on sale tax]
    title: Sales Tax vs. Use Tax: What's the Difference?
    desc:  Sales tax vs. use tax explained: who collects each, when use tax applies to online purchases, and how to report it on your state return.
- /guides/sales-tax-holidays-guide  [in sitemap · src/data/guides.ts · topic match 1.0 on sale tax]
    title: Sales Tax Holidays: Do They Actually Save You Money?
    desc:  How state sales tax holidays work, what typically qualifies, the real math on savings, and how to find 
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/cluster-dispositions.json`
```
[
{
"n": 1,
"primary": "credit cards",
"intent": "general",
"vol": 2919000,
"kd": 66.0,
"variants": [
"best credit cards",
"credit card",
"best credit cards 2026",
"best credit cards 2025"
],
"pre": "`business-credit-card-with-ein-only` (src/data/guides-business.ts); `does-closing-a-credit-card-hurt-your-credit-score` (src/data/guides.ts)",
"disposition": "DROP-BRAND",
"reason": "retailer/issuer credit card brand navigational query (login/apply intent)"
},
{
"n": 2,
"primary": "social security",
"intent": "general",
"vol": 4090000,
"kd": 90.0,
"variants": [],
"pre": "`2027-ssdi-cola` (src/data/guides.ts); `social-security-changes-2027` (src/data/guides.ts)",
"disposition": "DEFERRED-OR-UNWINNABLE",
"reason": "head term unwinnable (KD>=50 with institutional SERPs) or needs vendor/rate/statistics data not retrievable this run (personal-loan and HYSA roundups need verified APRs; gold IRA, BLS average salary and Fed DFA tables not fetched); reconsider with GSC evidence"
},
{
"n": 3,
"primary": "term life insurance",
"intent": "general",
"vol": 1500000,
"kd": 70.0,
"variants": [],
"pre": "`whole-life-vs-term-life-insurance` (src/data/comparisons.ts); `term-life-vs-universal-life-insurance` (src/data/comparisons.ts)",
"disposition": "COVERED-PARTIAL",
"reason": "/life-insurance-needs/ and life vs term comparisons serve the decision intent; head term unwinnable (KD>=67, insurer-dominated)"
},
{
"n": 4,
"primary": "how to budget",
"intent": "general",
"vol": 1000000,
"kd": 59.0,
"variants": [
"budget"
],
"pre": "`how-to-make-a-budget` (src/data/guides.ts); `how-to-budget-with-irregular-income` (src/data/guides.ts)",
"disposition": "COVERED-PARTIAL",
"reason": "existing guide/spoke/comparison is the topical home (see pre-match and slug check); head/informational term not a calculator gap; no-addition (metadata/links are GSC-gated Phase 2 work)"
},
{
"n": 5,
"primary": "credit karma",
"intent": "general",
"vol": 3350000,
"kd": 85.0,
"variants": [],
"pre": "none (new-page candidate)",
"disposition": "DROP-OFFMISSION",
"reason": "brand navigational, foreign-jurisdiction, or off-mission service/head term with no calculator fit"
},
{
"n": 6,
"primary": "best insurance",
"intent": "general",
"vol": 1000000,
"kd": 53.0,
"variants": [
"insurance"
],
"pre": "`how-much-life-insurance-do-i-need` (src/data/guides.ts); `borrowing-against-life-insurance` (src/data/guides.ts)",
"disposition": "DROP-OFFMISSION",
"reason": "insurance product head/quote term: off-mission per brief unless a decision tool fits; none identified"
},
{
"n": 7,
"primary": "whole life insurance",
"intent": "general",
"vol": 1220000,
"kd": 67.0,
"variants": [],
"pre": "`whole-life-vs-term-life-insurance` (src/data/comparisons.ts); `whole-life-vs-universal-life-insurance` (src/data/comparisons.ts)",
"disposition": "COVERED-PARTIAL",
"reason": "/life-insurance-needs/ and life vs term comparisons serve the decision intent; head term unwinnable (KD>=67, insurer-dominated)"
},
{
"n": 8,
"primary": "disability insurance",
"intent": "general",
"vol": 1220000,
"kd": 70.0,
"variants": [],
"pre": "`short-term-vs-long-term-disability-insurance` (src/data/comparisons.ts)",
"disposition": "COVERED-PARTIAL",
"reason": "/life-insurance-needs/ and life vs term comparisons serve the decision intent; head term unwinnable (KD>=67, insurer-dominated)"
},
{
"n": 9,
"primary": "estate planning lawyer",
"intent": "general",
"vol": 823000,
"kd": 24.0,
"variants": [],
"pre": "`first-time-estate-planning` (src/da
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/serp.json`
```
{
 "rows": [
  {
   "keyword": "apr calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "sales tax calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "social security payment schedule",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "full retirement age",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "tax filing deadline",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "usda loan calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "compare mortgage offers",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "home equity loan calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "dave ramsey investment calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "50 year mortgage calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "create a budget spreadsheet",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "property tax calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  }
 ],
 "cost": "DataForSEO: 0 calls, $0.00000 of $2.00 budget"
}
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/usda-bulletin2.txt`
```
URL: https://content.govdelivery.com/accounts/USDARD/bulletins/42b1054
RETRIEVED_UTC: 2026-12-06T08:08:14Z

 Fiscal Year 2027 Conditional Commitment Notice Fiscal Year 2027 Conditional Commitment Notice USDA Rural Development sent this bulletin at 09/16/2026 03:59 PM EDT Having trouble viewing this email? View it as a Web page . SFH Guaranteed Origination September 16, 2026 Fiscal Year 2027 Conditional Commitment Notice With Fiscal Year (FY) 2027 approaching, please take a few minutes to review the Single-Family Housing Guaranteed Loan Program (SFHGLP) Conditional Commitment process. FY 2027 begins October 1, 2026, and ends at the close of business on September 30, 2027. Fee Structures: For FY 2027, an upfront guarantee fee of 1.00 percent and an annual fee of .35 percent apply to both purchase and refinance transactions. Issuance of Conditional Commitments: At the beginning of each fiscal year, the guaranteed loan program lacks available funds for a short period of time – approximately one week. USDA anticipates this brief lapse in funding to continue for FY 2027. During this temporary lapse in funding, Rural Development - Rural Housing Service (RHS) will issue Conditional Commitments (Form RD 3555-18/18E) “subject to the availability of commitment authority” for purchase and refinance transactions. The application processing workflow is as follows: Rural Development will continue to accept complete guaranteed loan applications for purchase and refinance loan transactions from approved lenders. Rural Development will process, approve, and issue Conditional Commitments for eligible applications “subject to the availability of commitment authority”. Lenders may close loans as scheduled. When funds become available, Rural Development will obligate loans which originally received a Conditional Commitment subject to the availability of funding and will issue new Conditional Commitments. Once loans are obligated, the Agency will process lenders’ requests for Loan Note Guarantee after verifying the loan closing and confirming the lender has satisfied all Conditional Commitment requirements. Lenders assume all loss-default risk for the loan until Rural Development obligates the loan and issues the Loan Note Guarantee. Thank you for your participation in the USDA Single Family Housing Guaranteed Program. We look forward to serving you in FY 2027! Please direct questions regarding this announcement to sfhgld.program@usda.gov or (833) 314-0168. Help Resources Rural Development Help Desk: For GUS system, outage or functionality assistance Email: RD.HD@USDA.GOV Important Links : SFHGLP Webpage: https://www.rd.usda.gov/programs-services/single-family-housing-guaranteed-loan-program USDA LINC Training and Resource Library: https://www.rd.usda.gov/programs-services/lenders/usda-linc-training-resource-library Procedure Notices: https://www.rd.usda.gov/resources/directives/procedures-notices Questions? Contact Us STAY CONNECTED: USDA is an equal opportunity provider, employer, and lender. SUBSCRIBER SERVICES: Manage Preferences | Help | Unsubscribe This electronic message contains information generated by the USDA solely for the intended recipients. Any unauthorized interception of this message or the use or disclosure of the information it contains may violate the law and subject the violator to civil or criminal penalties. If you believe you have received this message in error, please notify the sender and delete the email immediately. Powered by Priv
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/usda-bulletin.txt`
```
URL: https://content.govdelivery.com/accounts/USDARD/bulletins/3f192a6
RETRIEVED_UTC: 2026-12-06T08:08:14Z

 Fiscal Year 2026 Conditional Commitment Notice Fiscal Year 2026 Conditional Commitment Notice USDA Rural Development sent this bulletin at 09/08/2025 09:01 AM EDT Having trouble viewing this email? View it as a Web page . SFH Guaranteed Origination September 8, 2025 Fiscal Year 2026 Conditional Commitment Notice With the start of Fiscal Year 2026 (FY) soon approaching, please take a few minutes to review the Single-Family Housing Guaranteed Loan Program (SFHGLP) Conditional Commitment process. We hope you find this information helpful. FY 2026 will begin October 1, 2025 and ends at the close of business September 30, 2026. Fee Structures: An upfront guarantee fee of 1.00 percent and an annual fee of .35 percent will apply to both purchase and refinance transactions for FY 2026. Issuance of Conditional Commitments: At the beginning of each fiscal year, funding for the guaranteed loan program is not available for a short period of time – approximately one week. USDA anticipates this brief lapse in funding to continue for FY 2026. During the temporary lapse in funding, Rural Development - Rural Housing Service (RHS) will issue Conditional Commitments (Form RD 3555-18/18E) “subject to the availability of commitment authority” for purchase and refinance transactions. The issued Conditional Commitment will include the following: "Funds are not presently available for this Conditional Commitment. The Rural Development-Rural Housing Service (RHS) obligation under this Conditional Commitment is contingent upon the availability of an appropriation from which payment for contract purposes can be made. No legal liability on the part of RHS for any payment on this Conditional Commitment may arise until funds are made available to RHS for this Conditional Commitment and until the Lender receives notice of such availability, to be confirmed in writing by RHS. More specifically, this Conditional Commitment is subject to RHS receiving sufficient funds (in the Program Funds Control System for the Single Family Housing Guaranteed Loan Program for the Type of Assistance and State of application submission) to fund this and all prior eligible outstanding applications in their entirety in the time and date order received. When such funds become available, RHS will notify the lender, and the guarantee process will continue subject to all applicable Agency regulations and conditions set forth in this Conditional Commitment. RHS will not reserve loan funds for applications in process during this timeframe. Lenders may close the loan as scheduled. The lender will assume all risk of loss for the loan until RHS obligates funds and the Loan Note Guarantee is subsequently issued. When the lender requests the Loan Note Guarantee, the lender must certify to the Agency, using the process provided in this commitment, that there have been no adverse changes to the borrower's financial condition since the date the Conditional Commitment was issued by the Agency. The lender will submit the appropriate guarantee fee at the time they request the Loan Note Guarantee. The loan will be subject to an annual fee of 0.35 percent over the average scheduled unpaid principal balance of the loan. The Agency will not be able to issue the Loan Note Guarantee until these conditions are met and funding is obligated." The application processing workflow is as follows: Rural Developm
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfr-7-3555-107.txt`
```
URL: https://www.law.cornell.edu/cfr/text/7/3555.107
RETRIEVED_UTC: 2026-12-06

§ 3555.107 Application for and issuance of the loan guarantee." /> 7 CFR § 3555.107 - Application for and issuance of the loan guarantee. | Electronic Code of Federal Regulations (e-CFR) | US Law | LII / Legal Information Institute Please help us improve our site! × No thank you Skip to main content Cornell Law School Search Cornell Toggle navigation Please help us improve our site! Support Us! Search About LII Who We Are What We Do Who Pays For This Contact Us Get the law Constitution Supreme Court U.S. Code CFR Federal Rules Federal Rules of Appellate Procedure Federal Rules of Civil Procedure Federal Rules of Criminal Procedure Federal Rules of Evidence Federal Rules of Bankruptcy Procedure U.C.C. Law by jurisdiction State law Uniform laws Federal law World law Lawyer directory Legal encyclopedia Business law Constitutional law Criminal law Family law Employment law Money and Finances More... Help out Give Sponsor Advertise Create Promote Join Lawyer Directory LII Electronic Code of Federal Regulations (e-CFR) Title 7—Agriculture Subtitle B—Regulations of the Department of Agriculture CHAPTER XXXV—RURAL HOUSING SERVICE, DEPARTMENT OF AGRICULTURE PART 3555—GUARANTEED RURAL HOUSING PROGRAM Subpart C—Loan Requirements § 3555.107 Application for and issuance of the loan guarantee. 7 CFR § 3555.107 - Application for and issuance of the loan guarantee. CFR prev | next § 3555.107 Application for and issuance of the loan guarantee. (a) Processing of applications. Except as provided in this section, Rural Development will process loan guarantee applications in the order that completed applications are received. Application forms and instruction procedures are available at any Rural Development office. (1) If analysis of the utilization of funds during the fiscal year indicates that, at the rate of current utilization, funds may not be sufficient to sustain that level of activity for the remainder of the fiscal year, the Agency may determine a shortage of funds exists. (2) When there is a shortage of funds, the Agency will limit SFHGLP loans to first-time homebuyers or veterans. First-time homebuyers and veterans will be served in the order their applications are received. (b) Automated underwriting. Approved lenders are required to process SFHGLP loans using Rural Development 's automated systems. The automated underwriting system is a tool to help evaluate credit risk but does not substitute or replace the careful judgment of experienced underwriters and shall not be the exclusive determination on extending credit. The lender must apply for and receive approval from Rural Development to utilize the automated underwriting system. Rural Development reserves the right to terminate the lender 's use of the automated underwriting system. (1) Lenders are responsible for ensuring all data is true and accurately represented in the automated underwriting system. (2) Full documentation and verification, in accordance with Subparts C, D and E of this part, will be retained in the lender 's permanent loan file and must confirm the applicant's eligibility, creditworthiness, repayment ability, eligible loan purpose, sufficient collateral, and all other regulatory requirements. (3) The use of Rural Development 's automated underwriting system subjects the lender to indemnification requirements in accordance with § 3555.108 . (4) If a loan receives an “Accept” underwriting recommendation, the lender is generally permitted to submit minimal documentation including the appraisal, flood hazard determination and fully executed request for guarantee, unless the lender is instructed to provide other documentation. (5) Loan requests that receive a “Refer” or “Refer with Caution” underwriting recommendation require further review and manual underwriting by the lender to determine whether the applicant meets SFHGLP eligibility requirements. (6) Lenders will validate findings based on the output report of the automated underwriting system. (7) The final submission of the last scoring event must be retained in the lender 's permanent loan file. (c) Manual underwriting. Loans requiring manual underwriting (manually underwritten loans) are described in paragraphs (c)(1) and (2) of this section. For manually underwritten loans, full documentation, and verification in accordance with subparts C, D, and E of this part will be submitted to Rural Development when requesting a 
```


---
# WRITER ADDENDUM FOR THIS PAGE (binding; overrides any conflicting default above)
- **Register:** operator. Sentence 1 of `introText[0]` is the direct answer with a number and unit. Speak as "you". Stay with the editorial "we" for the internal calculation described below.
- **Medium and page type:** as in the assignment above. Write for a reader who can already see the calculator (calculator pages: the tool renders directly under the intro, so say "below" for it, never "above" in the intro).
- **Output mapping:** produce the `guide` JSON. `introText` = 2 short paragraphs (the answer with the number hook, then one sentence on what the reader can do next). Section 1 holds the original-analysis block: 180 to 240 words, a structured `table` of 3 scenarios, and an explicit walk-away counterexample sentence starting "Walk away from this result if". `takeaway.paragraphs` is the **Our Takeaway** (answer, evidence basis, material exception with the direction it moves the answer, next step). Add a `reviewerNote` of `{"label":"Publisher's Take","note":"<two sentences, 18+ words, no em-dashes>"}`.
- **Attribution:** the original work is internal calculation only. Use the visible attribution in `evidence.json` `provenance.publicMethod`, adapted naturally. Never write "we tested", "tested", "reviewed by a professional" or any client claim. Do not use case records.
- **Style (these failed an audit on sibling pages, avoid them):** Title Case headings; zero em-dashes; no Conclusion or Summary heading; FAQ questions in sentence case; define each acronym on first use; NEVER write steps or checks as "First, ... Second, ... Third, ... Finally, ..." paragraphs (use `bullets` with `orderedList: true` instead); never use "actually", "Furthermore", "significant", "critical", "utilize", "compound" (for adding rates), "advises"; no "still", "now", "new" implying change; link the FIRST mention of every organisation and rule (Social Security Administration, Internal Revenue Service, USDA, Regulation names) with a markdown link from the allowed list; every caveat or limitation must say which direction it moves the answer or where to go next (no dead ends); label any figure that is our own measure as "our own comparison measure, not an official figure".
- **No stale dates:** only use dates and years that appear in the closed facts.
- **Closing line:** the last sentence of `takeaway.paragraphs` is a concrete next action that carries the primary keyword.
- **Links:** only URLs from the allowed list; internal links only to the routes named below.
- **Primary keyword:** usda loan calculator. **metaTitle (50 to 60 chars):** `USDA Loan Calculator: Payment With Guarantee Fees`. H1: `USDA Loan Calculator`.
- **Tool as built:** Home price, Down payment, Interest rate, Term in years, Upfront guarantee fee (default 1.00%), Annual fee (default 0.35%), Property tax per year, Insurance per year, and a checkbox "Scenario: my lender adds the upfront fee to the loan". Outputs: monthly payment for the first year, principal and interest, the annual fee for the first year (monthly), upfront fee, loan amount, payment in the last year, total annual fees over the loan, and a note if a fee is above the federal cap. Default inputs: $250,000, $0 down, 6.5%, 30 years, $3,000 tax, $1,200 insurance (all placeholders; 6.5% is illustrative, not a market rate).
- **CLOSED FACTS (every number you may use):** USDA Rural Development bulletin of September 16, 2026: for fiscal year (FY) 2027 (October 1, 2026 to September 30, 2027), an upfront guarantee fee of 1.00 percent and an annual fee of .35 percent apply to both purchase and refinance transactions. 7 CFR 3555.107(g): the lender must pay a nonrefundable upfront guarantee fee, the cost of which may be passed on to the borrower; it will not exceed 3.5 percent of the principal obligation; the current fee is available at any Rural Development office and may change periodically. 7 CFR 3555.107(h): the Agency may impose an annual fee of the lender not to exceed 0.5 percent of the average annual scheduled unpaid principal balance of the loan for the life of the loan; it applies to purchase and refinance transactions and may be passed on to the borrower by the lender. The bulletin does NOT say the upfront fee can be financed: never write that it is financeable; the checkbox is a scenario only. Our calculated scenarios on a $250,000 loan at 6.5% over 30 years with $3,000 annual tax and $1,200 insurance (annual fee charged on the average of the 12 scheduled monthly balances in each loan year, our approximation of the CFR's average annual scheduled unpaid principal balance, charged one twelfth monthly): principal and interest $1,580.17; upfront fee 1.00% = $2,500; first-year annual fee $72.55 a month (flat 0.35% of the starting $250,000 would be $72.92 a month; label this a first-year approximation); year 15 fee $54.01 a month; last year $2.92 a month; total annual fees over the loan $17,169.45; first-year payment $2,002.72; last-year payment $1,933.09; taxes and insurance $350.00 a month. If the lender adds the $2,500 upfront fee to the loan: loan $252,500, principal and interest $1,595.97, first-year fee $73.27, first-year payment $2,019.24, last-year payment $1,948.92. With the annual fee at the 0.5% federal ceiling instead of 0.35%: first-year fee $103.64 a month, first-year payment $2,033.81, last-year payment $1,934.34. Eligibility: USDA sets eligibility rules (property location and household income); you do not have the numbers: write NO income limits, NO county or area rules, NO credit-score or down-payment claims other than that this calculator allows $0 down because it is a calculator input; send the reader to https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans and a USDA-approved lender for eligibility. Anything not on this list you do not know.
- **Source links allowed:** https://content.govdelivery.com/accounts/USDARD/bulletins/42b1054 ; https://www.law.cornell.edu/cfr/text/7/3555.107 ; https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans .
- **Internal links (real routes only):** /mortgage/fha-calculator/ (anchor "FHA loan calculator"), /mortgage/va-loan-calculator/ (anchor "VA loan calculator"), /compare/usda-loan-vs-fha-loan/ (anchor "USDA loan vs FHA loan"), /mortgage/piti-calculator/. Use /mortgage/fha-calculator/ as the matched calculator link near the scenario table. IGNORE unrelated pre-matched calculators above.
- **Section plan:** 1 "USDA Loan Calculator" (answer + 3-scenario table: fees paid at closing, upfront fee added to the loan, annual fee at the 0.5% ceiling; walk-away: if the property or your income is outside USDA eligibility), 2 "USDA Guarantee Fees" (FY 2027 fees, the two CFR caps, annual fee on the declining scheduled balance so it falls each year, first-year approximation labeled), 3 "Who Qualifies" (eligibility basics only as above, link USDA, no numbers), 4 "USDA vs FHA vs Conventional" (compare using the same price in the linked calculators; link the comparison), 5 "Who This Is Not For" and "What Would Change Our Answer" (fees can change each fiscal year), then FAQs (6 to 8: how is the USDA monthly payment calculated, what are the USDA fees for FY 2027, does the annual fee go down, is there a down payment, how much house can I afford, can the upfront fee be rolled into the loan (answer only that the bulletin and CFR say the cost may be passed to the borrower and that the lender decides how it is collected; ask the lender)).
- **Guardrails carried (F1):** annual fee on the declining scheduled balance, first-year figure labeled approximate; cite 7 CFR 3555.107; no "financeable" claim without a source; no invented income limits.
