# Approved Page Assignment: `/apr-calculator/` (`apr-calculator`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** APR Calculator: Find the True Cost of a Loan
- **Page Type / Format / Medium:** calculator | calculator - searchers want to enter loan terms and fees and get the APR (and the implied rate from a payment) | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** How do I calculate the APR of a loan that has fees? [PAA unread - no DataForSEO key; ac 67 question completions, what-is/how pattern: what is apr in loan calculator, how is apr calculated]
- **Working Answer (Col 11):** APR is the rate that makes the present value of every scheduled payment equal the net amount financed (loan minus prepaid finance charges), per Regulation Z Appendix J; $10,000 at 6% for 36 months with a $300 fee has a $304.22 payment and an APR of about 8.06%. Shape: figure.
- **Answer Placement (Col 12):** section 1: "APR Calculator" (tool with opening answer above it)

## Demand & Differentiation Context
- **Problem / Gap:** Direct-intent calculator gap (lookup: /compare/factor-rate-vs-interest-rate (reader goal: converting MCA factor rates to APR for business financing; different reader, no general loan APR tool)). Cluster evidence: Primary: apr calculator 27,100 (KD 57); interest rate calculator 27,100 (KD 57); head term apr 74,000 (KD 92, informational). SEMRUSH/DataForSEO gap-engine intake cached 2026-11-15 (21d old), not re-pulled.
- **Keyword Evidence:** "Primary: apr calculator 27,100 (KD 57); interest rate calculator 27,100 (KD 57); head term apr 74,000 (KD 92, informational). SEMRUSH/DataForSEO gap-engine intake cached 2026-11-15 (21d old), not re-pulled. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/)."
- **Why New Page / Angle:** lookup: /compare/factor-rate-vs-interest-rate (reader goal: converting MCA factor rates to APR for business financing; different reader, no general loan APR tool). No page titled or targeting apr calculator in 941 repo pages. Existing /loan-payment-calculator/ and /credit-card-interest-calculator/ compute payments, not APR with fees. Commits: no prior commit touches /apr-calculator.
- **Intent-Based Our Takeaway:** "For comparing loan offers, APR (not note rate) is the like-for-like number when terms match; when terms differ or you will repay early, compare total cost over your holding period instead. APR does not include non-finance charges. Would change if fees are refundable or the loan is open-end."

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
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/apr-calculator/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/freelance-rate/day-rate-calculator",
    "title": "Day Rate Calculator: What to Charge Per Day",
    "placementInstruction": "Link and call out `/freelance-rate/day-rate-calculator` (Day Rate Calculator: What to Charge Per Day) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/interest-calculator",
    "title": "Auto Loan Interest Calculator: See What Your Car Loan Really Costs",
    "placementInstruction": "Link and call out `/auto-loan/interest-calculator` (Auto Loan Interest Calculator: See What Your Car Loan Really Costs) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/estate-planning/prenup-cost-calculator",
    "title": "Prenup Cost Calculator: Attorney Fees by State",
    "placementInstruction": "Link and call out `/estate-planning/prenup-cost-calculator` (Prenup Cost Calculator: Attorney Fees by State) prominently near your top-half scenario table so readers can test their own numbers."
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
1. **APR Calculator** — Tool: amount, note rate or payment, term, prepaid fees; returns APR, payment, total finance charge
2. **How APR Is Calculated** — Actuarial method from Reg Z Appendix J in plain steps with the $10,000 worked example
3. **APR vs Interest Rate** — Why fees raise APR and when APR comparisons mislead (different terms, points)
4. **Solve for the Interest Rate From a Payment** — Second mode: enter payment, find implied rate (answers "interest rate calculator")
5. **FAQs** — PAA/autocomplete questions: is APR the same as interest rate, does APR include taxes, what is a good APR (no invented benchmarks)

## Approved Internal Outbound Links
- {"source": "/apr-calculator/", "target": "/loan-payment-calculator/", "section": "Next step after APR", "anchor": "loan payment calculator", "purpose": "Reader continues to the related existing page", "inspection": {"path": "src/data/calculators.ts", "sha256": "8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979"}}
- {"source": "/apr-calculator/", "target": "/compare/factor-rate-vs-interest-rate/", "section": "Factor rate to APR", "anchor": "factor rate vs interest rate", "purpose": "Reader continues to the related existing page", "inspection": {"path": "src/data/comparisons-business.ts", "sha256": "72a67818d4eedee559ac0cced1dbfee01f90c6607337121ba95c71422e470c81"}}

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
  "author": "mindmap-write-b1",
  "route": "/apr-calculator/",
  "readerQuestion": "How do I calculate the APR of a loan that has fees? [PAA unread - no DataForSEO key; ac 67 question completions, what-is/how pattern: what is apr in loan calculator, how is apr calculated]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/approval-manifest.json",
      "sha256": "cc9842849aa1d0ce7328848db9814002943ceae33a5c4faa1daf5234ad28d5f7"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/chart-review.json",
      "sha256": "17e15adb46828564bb43d903ab72d846625bdfe37417129cdf8ad44ff1155c3d"
    },
    "actionId": "A1"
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
      "reason": "Fees, term and rate each change APR; a static table cannot cover a reader own loan"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static result cards answer faster; no sequence needs motion."
    }
  },
  "basis": "calculated",
  "decisionGap": "A reader holding a loan offer with fees cannot see on this site how fees turn a 6% note rate into a higher APR, or how the APR changes if the loan is repaid early or has a different term.",
  "finding": "On $10,000 at a 6% note rate over 36 months the payment is $304.22. Prepaid fees of $0, $300 and $600 give an APR of 6.00%, 8.06% and 10.21%. With the $300 fee, repaying after 12 payments raises the effective yearly cost to 9.67%. A 60-month loan with the same $300 fee shows a lower APR (7.27%) than the 36-month loan (8.06%) yet costs $1,899.68 in total finance charges against $1,251.90.",
  "conditions": "Equal monthly payments, first payment one month after funding, fixed rate, fees deducted from the cash received, no odd first period, no rounding tolerance. APR is a disclosure measure over the full term. Lender's disclosed APR controls.",
  "whatWouldChange": "Refundable fees, an adjustable rate, an open-end line of credit, odd first periods or add-on products would change the APR. Comparing loans with different terms or planned payoff dates changes which loan is cheaper in dollars.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/apr-calculator/cases.json",
    "sha256": "580f7c176856bf8c3c4470c73c8449dec2c863e814a5053c8c8600bf98c5dcf0"
  },
  "caseDecisions": "Retrieved records in cases.json were reviewed. None is a client observation about this calculation or a tested outcome, so no named or anonymized client case is used in the page; the editorial 'we' is limited to the internal calculation described in provenance.",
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
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/ecfr-1026-app-j.txt",
      "sha256": "bba0ee368e6690f2e94112c1ec2dd58b1aca76771c913968884072a6ba261a74"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfpb-apr-vs-rate.txt",
      "sha256": "c8c767d3da377fae73e106153f7002ed307d355bde98e229875fae8253f9e80e"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "src/components/AprCalculator.tsx",
      "sha256": "428d67ba3970094711ce501fc35079a987907c1c23f79ff74e9fca6db1156adc"
    },
    {
      "path": "src/lib/apr.ts",
      "sha256": "a78993ca5dd0e13086fc07743c3d993d86bde929d18e1ec33ee2832ad989d7cc"
    },
    {
      "path": "scripts/test-apr.mjs",
      "sha256": "7779795b7059c2a74cb34dc25ed1cb7f03717e571af34b0ed87eaaa76826b13f"
    }
  ],
  "method": "Python model (model.py, independent of the TypeScript engine) solves 12 x i for the monthly rate i where amount financed equals the present value of the level payments (Regulation Z Appendix J, actuarial method). A second solve discounts h payments plus the remaining note balance for the effective rate if repaid early. The TypeScript engine is checked against these figures in scripts/test-apr.mjs.",
  "units": "percent per year; US dollars; months",
  "limitations": "Does not model odd first periods, daily-accrual loans, adjustable rates, points paid out of pocket versus rolled into the loan, taxes, insurance or lender-specific rounding. The repaid-early rate is our own sensitivity measure and is not a disclosed APR.",
  "counterexample": "Two offers with the same $300 fee and 6% rate: the 36-month loan has an 8.06% APR and $1,251.90 finance charge, the 60-month loan has a 7.27% APR but $1,899.68 finance charge. The lower APR is the more expensive loan, so APR alone is the wrong comparison when terms differ or when you will repay early.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/apr-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/apr-calculator/model.py",
      "sha256": "56846c4085cfc732cad8724be53604120d3e0b3a67012c28bdc425b08f25210f"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/brief.md",
        "sha256": "013adf3fd252856e3da6e036a4685814cb42767592c0be250284beafa09a0ee4"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/ecfr-1026-app-j.txt",
        "sha256": "bba0ee368e6690f2e94112c1ec2dd58b1aca76771c913968884072a6ba261a74"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfpb-apr-vs-rate.txt",
        "sha256": "c8c767d3da377fae73e106153f7002ed307d355bde98e229875fae8253f9e80e"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/apr-calculator/output.json",
      "sha256": "494005742049c5431570df57cf07555c543caad80688e58977c941249a8a4e77"
    }
  },
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Calculated from Regulation Z rules and our own formula runs on stated scenario inputs; no product, lender or client test is claimed.",
    "publicMethod": "In our internal calculation we modeled three fee scenarios on a $10,000, 36-month, 6% loan using the actuarial method in Regulation Z Appendix J, then reran the loan as if repaid after 12 months. Readers can reproduce any row in the calculator above by entering the same amount, rate, term and fees.",
    "placement": "Top half, in the opening answer section directly under the calculator, then repeated in Our Takeaway"
  },
  "takeaway": "For comparing loan offers, APR (not note rate) is the like-for-like number when terms match; when terms differ or you will repay early, compare total cost over your holding period instead. APR does not include non-finance charges. Would change if fees are refundable or the loan is open-end."
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "method": "APR = 12 x monthly rate i solving amountFinanced = sum P/(1+i)^t over n level payments (12 CFR 1026 App J (b)(1), (b)(8)); effective-rate-if-repaid-early is our own sensitivity measure, not an APR.",
  "units": "percent per year; US dollars",
  "scenarios": [
    {
      "amount": 10000,
      "noteRatePct": 6,
      "termMonths": 36,
      "fees": 0,
      "payment": 304.22,
      "amountFinanced": 10000,
      "aprPct": 6.0,
      "aprMinusRatePts": 0.0,
      "totalInterest": 951.9,
      "financeCharge": 951.9
    },
    {
      "amount": 10000,
      "noteRatePct": 6,
      "termMonths": 36,
      "fees": 300,
      "payment": 304.22,
      "amountFinanced": 9700,
      "aprPct": 8.0573,
      "aprMinusRatePts": 2.0573,
      "totalInterest": 951.9,
      "financeCharge": 1251.9
    },
    {
      "amount": 10000,
      "noteRatePct": 6,
      "termMonths": 36,
      "fees": 600,
      "payment": 304.22,
      "amountFinanced": 9400,
      "aprPct": 10.2055,
      "aprMinusRatePts": 4.2055,
      "totalInterest": 951.9,
      "financeCharge": 1551.9
    }
  ],
  "earlyRepayCounterexample": [
    {
      "amount": 10000,
      "noteRatePct": 6,
      "termMonths": 36,
      "fees": 300,
      "payment": 304.22,
      "amountFinanced": 9700,
      "aprPct": 8.0573,
      "aprMinusRatePts": 2.0573,
      "totalInterest": 951.9,
      "financeCharge": 1251.9,
      "holdMonths": 12,
      "payoffBalance": 6864.06,
      "effectiveRateIfRepaidPct": 9.6725
    },
    {
      "amount": 10000,
      "noteRatePct": 6,
      "termMonths": 36,
      "fees": 300,
      "payment": 304.22,
      "amountFinanced": 9700,
      "aprPct": 8.0573,
      "aprMinusRatePts": 2.0573,
      "totalInterest": 951.9,
      "financeCharge": 1251.9,
      "holdMonths": 24,
      "payoffBalance": 3534.7,
      "effectiveRateIfRepaidPct": 8.3151
    }
  ],
  "termMismatch": [
    {
      "amount": 10000,
      "noteRatePct": 6,
      "termMonths": 36,
      "fees": 300,
      "payment": 304.22,
      "amountFinanced": 9700,
      "aprPct": 8.0573,
      "aprMinusRatePts": 2.0573,
      "totalInterest": 951.9,
      "financeCharge": 1251.9
    },
    {
      "amount": 10000,
      "noteRatePct": 6,
      "termMonths": 60,
      "fees": 300,
      "payment": 193.33,
      "amountFinanced": 9700,
      "aprPct": 7.274,
      "aprMinusRatePts": 1.274,
      "totalInterest": 1599.68,
      "financeCharge": 1899.68
    }
  ]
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
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/ecfr-1026-app-j.txt`
```
URL: https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?part=1026&appendix=Appendix%20J%20to%20Part%201026
RETRIEVED_UTC: 2026-12-06T08:08:14Z

 Appendix J to Part 1026—Annual Percentage Rate Computations for Closed-End Credit Transactions (a) Introduction ( 1 ) Section 1026.22(a) of Regulation Z provides that the annual percentage rate for other than open-end credit transactions shall be determined in accordance with either the actuarial method or the United States Rule method. This appendix contains an explanation of the actuarial method as well as equations, instructions and examples of how this method applies to single advance and multiple advance transactions. ( 2 ) Under the actuarial method, at the end of each unit-period (or fractional unit-period) the unpaid balance of the amount financed is increased by the finance charge earned during that period and is decreased by the total payment (if any) made at the end of that period. The determination of unit-periods and fractional unit-periods shall be consistent with the definitions and rules in paragraphs (b)(3) , (4) and (5) of this section and the general equation in paragraph (b)(8) of this section. ( 3 ) In contrast, under the United States Rule method, at the end of each payment period, the unpaid balance of the amount financed is increased by the finance charge earned during that payment period and is decreased by the payment made at the end of that payment period. If the payment is less than the finance charge earned, the adjustment of the unpaid balance of the amount financed is postponed until the end of the next payment period. If at that time the sum of the two payments is still less than the total earned finance charge for the two payment periods, the adjustment of the unpaid balance of the amount financed is postponed still another payment period, and so forth. (b) Instructions and Equations for the Actuarial Method (1) General Rule The annual percentage rate shall be the nominal annual percentage rate determined by multiplying the unit-period rate by the number of unit-periods in a year. (2) Term of the Transaction The term of the transaction begins on the date of its consummation, except that if the finance charge or any portion of it is earned beginning on a later date, the term begins on the later date. The term ends on the date the last payment is due, except that if an advance is scheduled after that date, the term ends on the later date. For computation purposes, the length of the term shall be equal to the time interval between any point in time on the beginning date to the same point in time on the ending date. (3) Definitions of Time Intervals ( i ) A period is the interval of time between advances or between payments and includes the interval of time between the date the finance charge begins to be earned and the date of the first advance thereafter or the date of the first payment thereafter, as applicable. ( ii ) A common period is any period that occurs more than once in a transaction. ( iii ) A standard interval of time is a day, week, semimonth, month, or a multiple of a week or a month up to, but not exceeding, 1 year. ( iv ) All months shall be considered equal. Full months shall be measured from any point in time on a given date of a given month to the same point in time on the same date of another month. If a series of payments (or advances) is scheduled for the last day of each month, months shall be measured from the last day of
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfpb-apr-vs-rate.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-mortgage-interest-rate-and-an-apr-en-135/
RETRIEVED_UTC: 2026-12-06

 What is the difference between a mortgage interest rate and an APR? | Consumer Financial Protection Bureau Skip to main content last reviewed: AUG 28, 2026 What is the difference between a mortgage interest rate and an APR? An annual percentage rate (APR) reflects the mortgage interest rate plus other charges. There are many costs associated with taking out a mortgage. These include: The interest rate Points Fees Other charges What is a mortgage interest rate? The interest rate is the cost you will pay each year to borrow the money, expressed as a percentage rate. It does not reflect fees or any other charges you may have to pay for the loan. What is a mortgage APR? An annual percentage rate (APR) is a broader measure of the cost of borrowing money than the interest rate. The APR reflects the interest rate, any points, mortgage broker fees, and other charges that you pay to get the loan. For that reason, your APR is usually higher than your interest rate. If you have applied for a mortgage and received a Loan Estimate from one or more lenders, you can find the interest rate on page 1 under “Loan Terms,” and the APR on page 3 under “Comparisons.” Tip: Take care when comparing loan options to be sure you understand any differences between the terms being offered: Take care when comparing the APRs of adjustable-rate mortgage loans. For adjustable rate mortgage loans, the APR does not reflect the maximum interest rate of the loan. Be careful when comparing the APRs of fixed-rate loans with the APRs of adjustable-rate loans, or when comparing the APRs of different adjustable-rate loans. Be careful about comparing the APR of a closed-end loan, which includes fees, to the APR of a home equity line of credit, which doesn’t. Don’t look at the APR alone in determining what loan makes the most sense for your circumstances. Look at this explainer for an example of how interest rates and APRs differ for adjustable rate loans. Don't see what you're looking for? Browse related questions How do I find the best loan available when I'm shopping for a home mortgage loan? How does a mortgage loan officer or broker get paid? What is the difference between a fixed-rate and adjustable-rate mortgage (ARM) loan? Learn more about mortgages Search for your question Search S
```


---
# WRITER ADDENDUM FOR THIS PAGE (binding; overrides any conflicting default above)
- **Register:** operator. Sentence 1 of `introText[0]` is the direct answer with a number and unit. Speak as "you". Use the site name "The Modern Wallet" only where the first company "we" claim appears ("At The Modern Wallet, we ...") and only if it reads naturally; otherwise stay with the editorial "we" for the internal calculation described below.
- **Medium and page type:** `medium: interactive tool + text → interactive tool`, `page type: explainer/spoke (calculator page)`. The calculator is rendered by the template directly under the intro. Do NOT describe a different tool than the one specified below. Write for a reader who can already see the calculator.
- **Output mapping:** produce the `guide` JSON. `introText` = 2 short paragraphs (the answer with the number hook, then one sentence about what the reader can do in the calculator). Section 1 holds the original-analysis block: 180 to 240 words, a structured `table` of 3 scenarios, and an explicit walk-away counterexample sentence starting "Walk away from this result if". `takeaway.paragraphs` is the **Our Takeaway** (answer, evidence basis, material exception, next step). Add a `reviewerNote` of `{"label":"Publisher's Take","note":"<two sentences, 18+ words, no em-dashes>"}`.
- **Attribution:** the original work is internal calculation only. Use the visible attribution given in `evidence.json` `provenance.publicMethod` (adapt the wording naturally). Never write "we tested", "in our testing", "tested", "reviewed by a professional" or any client/customer claim. Do not use case records for this page.
- **Headings:** Title Case. Zero em-dashes. No Conclusion or Summary heading. FAQ questions in sentence case. Define every acronym on first use.
- **No stale dates:** do not write "December 2025" or any year not in the closed facts. Never use "now", "still" or "new" to imply a change.
- **Closing line:** the last sentence of `takeaway.paragraphs` is a concrete next action that carries the primary keyword.
- **Links:** the first mention of any organisation or rule is a markdown link, using only URLs from the allowed list. Internal links only to the routes named below.
- **Primary keyword:** apr calculator. **Title:** `APR Calculator: Find the True Cost of a Loan` (use for metaTitle, 50 to 60 characters). H1: `APR Calculator`.
- **Tool as built (describe exactly this):** a select "What do you know?" (I know the interest rate / I know the monthly payment), Loan amount (on the note), Interest rate or Monthly payment, Term in months, Prepaid fees and points, and Months you expect to keep the loan. Outputs: APR, monthly payment, amount financed, total finance charge, interest rate, and, when the months kept is shorter than the term, an effective yearly cost labelled "our own comparison figure, not a disclosed APR". Default inputs: $10,000, 6%, 36 months, $300 fees, 36 months kept (APR 8.06%).
- **CLOSED FACTS (every number you may use):** $10,000 loan, 6% note rate, 36 months: payment $304.22; total interest $951.90. Fees $0 / $300 / $600 give amount financed $10,000 / $9,700 / $9,400, APR 6.00% / 8.06% / 10.21% (gap 0 / 2.06 / 4.21 percentage points), finance charge $951.90 / $1,251.90 / $1,551.90. With $300 fees repaid after 12 payments: payoff balance $6,864.06, effective yearly cost 9.67%; after 24 payments: payoff balance $3,534.70, 8.32%. The same $300 fee on a 60-month loan at 6%: payment $193.33, APR 7.27%, total interest $1,599.68, finance charge $1,899.68, versus the 36-month loan's $1,251.90. Regulation Z Appendix J (b)(1): the APR is the nominal annual rate found by multiplying the unit-period rate by the number of unit-periods in a year; for monthly payments there are 12 unit-periods; at each unit-period the unpaid balance of the amount financed grows by the finance charge earned and falls by the payment (actuarial method); all months are treated as equal. CFPB (mortgage explainer, last reviewed Aug 28, 2026): the APR reflects the interest rate, any points, mortgage broker fees and other charges you pay to get the loan, so it is usually higher than the interest rate; on a Loan Estimate the interest rate is on page 1 under Loan Terms and the APR on page 3 under Comparisons; the APR of an adjustable-rate loan does not reflect the maximum rate; do not compare a closed-end loan APR (which includes fees) with a home equity line of credit APR (which does not); do not look at the APR alone. Anything not on this list you do not know. Do not state any "good APR" benchmark, average rate, rounding tolerance, or what is or is not a finance charge beyond the CFPB wording above.
- **Source links allowed:** Regulation Z Appendix J https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?part=1026&appendix=Appendix%20J%20to%20Part%201026 ; CFPB https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-mortgage-interest-rate-and-an-apr-en-135/ .
- **Internal links (real routes only):** /loan-payment-calculator/ (anchor "loan payment calculator"), /compare/factor-rate-vs-interest-rate/ (anchor "factor rate vs interest rate"), /credit-card-interest-calculator/, /auto-loan/interest-calculator. Use /loan-payment-calculator/ as the matched site calculator link near the scenario table. IGNORE the pre-matched /freelance-rate/ and /estate-planning/ calculators above: they are unrelated.
- **Section plan:** 1 "APR Calculator" (answer + 3-scenario fee table $0/$300/$600 + walk-away: APR across different terms or early payoff misleads, using the 60-month and 12-month numbers), 2 "How APR Is Calculated" (Reg Z steps in plain words + the $10,000 worked example), 3 "APR vs Interest Rate" (fees raise APR; compare only like terms; CFPB points), 4 "Solve for the Interest Rate From a Payment" (second mode; use the $304.22 payment on $10,000 over 36 months that implies 6%; no other invented numbers), 5 "Who This Is Not For" and "What Would Change Our Answer" (refundable fees, adjustable rate, open-end credit), then FAQs (6 to 8: is APR the same as interest rate, how is APR calculated with fees, does a longer term lower APR, how do I find the rate from a payment, why is my lender's APR different, where is the APR on a Loan Estimate). Do not pad to reach the word floor.
- **Guardrails carried:** no invented rates or benchmarks; fees are treated only as prepaid deductions; say the lender's disclosed APR controls.
