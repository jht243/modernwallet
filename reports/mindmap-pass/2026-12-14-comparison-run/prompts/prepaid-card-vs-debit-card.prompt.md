# Approved Page Assignment: `/compare/prepaid-card-vs-debit-card` (`prepaid-card-vs-debit-card`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** Prepaid Card vs Debit Card: Protections, Fees and Limits
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the difference between a prepaid card and a debit card? [PAA 3/6 on-topic (is a debit card a prepaid card, pros and cons of prepaid, safest prepaid); 3/6 off-topic: overdraft banks, limits; ac 1/1]
- **Working Answer (Col 11):** A debit card draws on your own bank checking account; a prepaid card draws on a stored balance at a card provider. Both carry Regulation E protection ($50 liability with prompt notice), but a prepaid card gets it only after the provider verifies your identity, and deposit insurance depends on the card. Shape: pick with its boundary.
- **Answer Placement (Col 12):** section 1: "Prepaid Card vs Debit Card at a Glance"

## Demand & Differentiation Context
- **Problem / Gap:** lookup: only /compare/credit-card-vs-debit-card and /guides/money-market-account-debit-card; no prepaid-vs-debit page. prepaid card vs debit card 260/mo KD36, prepaid vs debit card 140 KD43 (semrush us, 2026-12-14).
- **Keyword Evidence:** "Primary prepaid card vs debit card (260/mo, KD36); supporting prepaid vs debit card (140, KD43). SEMRUSH us, 2026-12-14, measured."
- **Why New Page / Angle:** Closest existing: /compare/credit-card-vs-debit-card (credit vs debit), /guides/money-market-account-debit-card (MMA debit access). Neither addresses stored-value prepaid accounts. No commits name the topic. Independent duplicate review is the chart reviewer's.
- **Intent-Based Our Takeaway:** "Answer: pick a debit card on a bank checking account for everyday spending and the strongest default protection; pick a prepaid card for budgeting, teens or no bank account, after confirming verification and deposit insurance. Changes if the prepaid provider has not completed verification (limits may not apply) or the card is not insured."

## Eligible Internal & Testing Evidence Pool for Page Type `head-to-head-comparison` (Unranked — Choose Best Option or Combine Multiple)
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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/prepaid-card-vs-debit-card" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/estate-planning/prenup-cost-calculator",
    "title": "Prenup Cost Calculator: Attorney Fees by State",
    "placementInstruction": "Link and call out `/estate-planning/prenup-cost-calculator` (Prenup Cost Calculator: Attorney Fees by State) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/early-payoff-calculator",
    "title": "Pay Off Car Loan Early Calculator",
    "placementInstruction": "Link and call out `/auto-loan/early-payoff-calculator` (Pay Off Car Loan Early Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/interest-calculator",
    "title": "Auto Loan Interest Calculator: See What Your Car Loan Really Costs",
    "placementInstruction": "Link and call out `/auto-loan/interest-calculator` (Auto Loan Interest Calculator: See What Your Car Loan Really Costs) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "product-slimbooks",
    "publicDescription": "SlimBooks",
    "relationship": "Owned apps",
    "topic": "Bookkeeping",
    "workSummary": "A local bookkeeping application using bank/card integrations and AI categorization for profit-and-loss and Schedule C summaries.",
    "possibleUses": "Account selection, transaction categorization and separating business from personal records.",
    "limits": "Project files establish implementation experience; do not infer customers, adoption or performance. Private personal records and underlying case files remain excluded.",
    "suggestedFraming": "Natural compliant framing: \"Building and operating SlimBooks (bookkeeping), we ran into the same tradeoff...\"",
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
1. **Prepaid Card vs Debit Card at a Glance** — Opening answer with P1 hook: $50 liability with prompt notice, up to $500 if late; prepaid only after identity verification
2. **What Happens After Fraud: Three Scenarios** — 180-240 word 3-scenario model and table: verified prepaid reported within two business days, unverified prepaid, debit card reported late; walk-away counterexample
3. **Where the Money Sits and Who Insures It** — Bank checking account (FDIC up to $250,000 per CFPB) vs prepaid pass-through that depends on the card
4. **Fees, Credit Reporting and Overdraft Compared** — Prepaid fees per CFPB guidance, no overdraft by default; no invented fee amounts
5. **Who Should Pick Which** — Takeaway by reader situation
6. **Prepaid Card vs Debit Card FAQs** — On-topic PAA: is debit a prepaid card, pros and cons of prepaid, safest prepaid

## Approved Internal Outbound Links
- {"source": "/compare/prepaid-card-vs-debit-card", "target": "/compare/credit-card-vs-debit-card", "section": "Who Should Pick Which", "anchor": "credit card vs debit card", "purpose": "Third card type", "inspection": {"path": "src/data/comparisons.ts", "sha256": "8528b1d9a3a499beb2e8cd849854202d30bca46258d63567c4ab7d27a877a90f"}}
- {"source": "/compare/prepaid-card-vs-debit-card", "target": "/guides/money-market-account-debit-card", "section": "Where the Money Sits and Who Insures It", "anchor": "money market accounts with debit cards", "purpose": "Bank-held funds alternative", "inspection": {"path": "src/data/guides.ts", "sha256": "ac316bc188fc8c67bb65eadf9fc0a6c26ab380b516566766e431db14c0724c82"}}

## Reviewer Guardrails (Must Respect)
- CR1-F1: A1 opening hook cites 'five to ten points on average' (myfico-manage-inquiries) but myfico-credit-checks-inquiries says one inquiry takes 'less than five points' for most people; the sources differ.
- CR1-F2: A1 and A3 evidence basis is 'modeled' but no executed calc packet exists yet (only A2 has calc.py and calc-output.json).
- CR1-F3: A2 headline answer lists $3,313 vs $1,500 for the 250k case but omits that the 3.8% NIIT ($380) applies to both treatments and that figures assume single filer, taxable income equals MAGI, federal only.
- CR1-F4: A3 must state Reg E liability tiers and prepaid verification condition exactly: $50 within two business days, up to $500 after, unlimited after 60 days, and prepaid limits apply only after verification (1005.18(e)(3)) with the 120-day alternative; fee amounts must not be invented.
- CR1-F5: candidateDispositions entries carry no per-entry intake sha; the frozen intake sha is held in request.source only.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write-1",
  "route": "/compare/prepaid-card-vs-debit-card",
  "readerQuestion": "What is the difference between a prepaid card and a debit card? [PAA 3/6 on-topic (is a debit card a prepaid card, pros and cons of prepaid, safest prepaid); 3/6 off-topic: overdraft banks, limits; ac 1/1]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/approval-manifest.json",
      "sha256": "01911f1f2287c94975e2ab9d88c0186365942aa551695e8dd7d2265ee45f01d4"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/chart-review.json",
      "sha256": "7303b8ba184fecf1d5982ade4a95742764b6ce38860d5599b2dee679bf9204f1"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Top-half scenario table after the opening answer",
    "reason": "Finite attributes (money location, liability, insurance, fees, overdraft) read best as a comparison table plus three reader scenarios.",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Rules are fixed; fee levels vary by card and are not invented."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Finite scenarios read faster as a static table; motion adds nothing."
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers assume prepaid and debit cards carry identical fraud protection. Regulation E 1005.18(e)(3) lets a provider skip the liability limits until it verifies the account.",
  "finding": "One stolen-card case with $1,000 taken ($400 inside two business days, $600 after): a verified prepaid card reported inside two business days limits liability to $50; a debit card reported on business day 5 limits it to $500; an unverified prepaid card has no federal cap required, so the full $1,000 is the ceiling unless the provider terms are better. Reg E tiers: $50 within two business days, up to $500 after, unlimited for transfers after 60 days on an unreported statement. Prepaid providers may instead apply the limits to transfers reported within 120 days.",
  "conditions": "Federal rule only. Assumes the institution can show later transfers would not have occurred with timely notice, not a payroll or government benefit card, no voluntary zero-liability policy modeled, no fee amounts modeled. Deposit insurance depends on the card and registration; bank checking accounts are insured up to $250,000 per CFPB.",
  "whatWouldChange": "A prepaid provider that verifies identity before issuing the card, a provider policy that exceeds the federal limits, a payroll or government benefit card, or a change to Regulation E.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-14-comparison-run/evidence/prepaid-card-vs-debit-card/cases.json",
    "sha256": "927ce13e91524ee2aaab848a9baff03a1df20fb5cae8a6817bcc02b8bf9b1ef4"
  },
  "caseDecisions": "Retrieved records (example-067, fleet-jet, product-slimbooks) are operations/business records unrelated to card liability; none used. No client claim is made.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-prepaid-cards.txt",
      "sha256": "8e0a112fa1b9351e6ca932996ee94decda167ad38a61675202840f6df20b48e5"
    },
    {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-prepaid-know-your-rights.txt",
      "sha256": "3536b50fc25b662917d072f580905639c0c316411f70ceeb17ddf5577d1503ea"
    },
    {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-prepaid-rule.txt",
      "sha256": "b0e8ee520429dd4616b5d009523c0df734b07e6ae41931aacb6cdda980444115"
    },
    {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-reg-e-1005-6-liability.txt",
      "sha256": "6e127293bca79684429728376fff26b4e24240fdd153fbfd7793e5270ca5c82e"
    },
    {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-reg-e-1005-18-prepaid.txt",
      "sha256": "d94cd33dbef26f02ad4b033156ab3dd5ca0d5230a581c5d3282deca78e6b3d83"
    },
    {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/coverage-lookup.txt",
      "sha256": "2da5fa033fe5278add5b0ca5e1587eefc28a2c71f82162b4f7943119e3c158d8"
    },
    {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/keyword-volumes.json",
      "sha256": "3f227d9ef57e1058f3fd59cb5bcd3f0ed6829f734f8a35d1d1bba8725430530e"
    },
    {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/serp.json",
      "sha256": "d2a95271fa3c26a9fc20facf282eac04f13a3877dd8cb16dcff655ff0e035b24"
    },
    {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/evidence/prepaid-card-vs-debit-card/calc.py",
      "sha256": "70220a3d042282f42b5e978645947faedc3511f40ff8401eabbafd2b6fa1bd94"
    },
    {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/evidence/prepaid-card-vs-debit-card/calc-output.json",
      "sha256": "e632a9fa2cbedb30f7f95eb256ed2c9eec7fa7153d014914f93160f871efb793"
    }
  ],
  "method": "Python script (calc.py) applies the 1005.6(b) tiers to one case and treats unverified prepaid accounts under 1005.18(e)(3)(i) as not required to apply the limits.",
  "units": "USD, federal rule only",
  "limitations": "Does not model provider-specific voluntary protections, state law, fees, overdraft, or whether a given prepaid program verifies at purchase.",
  "counterexample": "An unverified prepaid account may lack the federal liability limit, so a reader holding a large balance on one should skip it or complete verification first.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-14-comparison-run/evidence/prepaid-card-vs-debit-card/calc.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/evidence/prepaid-card-vs-debit-card/calc.py",
      "sha256": "70220a3d042282f42b5e978645947faedc3511f40ff8401eabbafd2b6fa1bd94"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-prepaid-cards.txt",
        "sha256": "8e0a112fa1b9351e6ca932996ee94decda167ad38a61675202840f6df20b48e5"
      },
      {
        "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-prepaid-know-your-rights.txt",
        "sha256": "3536b50fc25b662917d072f580905639c0c316411f70ceeb17ddf5577d1503ea"
      },
      {
        "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-prepaid-rule.txt",
        "sha256": "b0e8ee520429dd4616b5d009523c0df734b07e6ae41931aacb6cdda980444115"
      },
      {
        "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-reg-e-1005-6-liability.txt",
        "sha256": "6e127293bca79684429728376fff26b4e24240fdd153fbfd7793e5270ca5c82e"
      },
      {
        "path": "reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-reg-e-1005-18-prepaid.txt",
        "sha256": "d94cd33dbef26f02ad4b033156ab3dd5ca0d5230a581c5d3282deca78e6b3d83"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-14-comparison-run/evidence/prepaid-card-vs-debit-card/calc-output.json",
      "sha256": "e632a9fa2cbedb30f7f95eb256ed2c9eec7fa7153d014914f93160f871efb793"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [
      "calc.py",
      "calc-output.json",
      "cfpb-reg-e-1005-6-liability.txt",
      "cfpb-reg-e-1005-18-prepaid.txt",
      "cfpb-prepaid-know-your-rights.txt"
    ],
    "scopeAndLimits": "Illustrative federal-rule liability scenarios; not legal advice and not product testing.",
    "publicMethod": "In our internal scenario analysis, we applied the Regulation E liability tiers to one stolen-card case (inputs and rules beside the table).",
    "placement": "Top-half scenario section and Our Takeaway"
  },
  "caseUses": []
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "units": "USD, federal rule only",
  "scenarios": [
    {
      "scenario": "Verified prepaid card, reported within two business days",
      "unauthorizedTotal": 1000,
      "maxLiability": 50,
      "basis": "1005.6(b)(1) via verified account"
    },
    {
      "scenario": "Debit card on a checking account, reported on business day 5",
      "unauthorizedTotal": 1000,
      "maxLiability": 500,
      "basis": "1005.6(b)(2)"
    },
    {
      "scenario": "Unverified prepaid card, reported within two business days",
      "unauthorizedTotal": 1000,
      "maxLiability": 1000,
      "basis": "1005.18(e)(3)(i): federal limits not required; provider terms decide; full amount shown as ceiling"
    }
  ],
  "assumptions": [
    "thief takes $400 inside two business days and $600 after, before notice",
    "financial institution can show later transfers would not have occurred with timely notice",
    "no payroll or government benefit card",
    "no provider voluntary zero-liability policy modeled"
  ],
  "counterexample": "An unverified prepaid account may carry no federal liability cap, so a reader holding a large balance on one should skip it or verify first."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-prepaid-cards.txt`
```
SOURCE URL: https://www.consumerfinance.gov/consumer-tools/prepaid-cards/
FINAL URL: https://www.consumerfinance.gov/consumer-tools/prepaid-cards/
HTTP: 200
RETRIEVED (UTC): 2026-12-14T08:05:09Z
---VERBATIM PAGE TEXT---
Prepaid cards and other prepaid accounts | Consumer Financial Protection Bureau
 Skip to main content
 An official website of the
 United States government
 (855) 411-2372
 Submit a Complaint
 Search
 Search
 Close
 Search
 Open the main menu
 Close the main menu
 Submit a Complaint
 Consumer Education
 Back
 Resources for Yourself
 Resources for Helping Others
 Consumer Advisories
 Money Topics
 Auto Loans
 Bank Accounts & Services
 Credit Cards
 Credit Reports & Scores
 Debt Collection
 Fraud & Scams
 Money Topics
 Money Transfers
 Mortgages
 Payday Loans
 Prepaid Cards
 Private Student Loans
 Reverse Mortgages
 Additional Resources
 Submit a Complaint
 Plain Writing
 Browse Ask CFPB
 Rules & Policy
 Back
 Rules & Policy Overview
 Final Rules
 Interactive Regulations
 Rules Under Development
 Notices and Opportunities to Comment
 Regulatory Agenda
 Competition and Innovation
 Advisory Committees
 Enforcement
 Back
 Enforcement Overview
 Payments to Harmed Consumers
 2025 Enforcement Lookback
 Enforcement Actions
 Investigatory Authority
 Life Cycle of an Enforcement Action
 Enforcement Principles
 Supervision and Enforcement Priorities
 Supervision
 Back
 Supervision Overview
 Compliance overview
 Compliance resources
 Guidance
 Registration & Submission Programs
 Consumer Complaint Program
 Data & Research
 Back
 Data & Research Overview
 Reports
 Research Hub
 Consumer Complaint Database
 Mortgage Database (HMDA)
 Small Business Lending Database
 Public Data Inventory
 Consumer Credit Trends
 Mortgage Performance Trends
 Financial Well-Being Survey
 Credit Card Surveys & Agreements
 Prepaid Account Agreements
 National Age-Friendly Banking Survey
 Featured
 Help advance financial well-being
 About Us
 Back
 About Us
 Recent Updates
 Careers
 Advisory Committees
 Newsroom
 Contact Us
 Events
 (855) 411-2372
Prepaid cards and other prepaid accounts
If you are considering getting a prepaid card or account, we have information that can help you choose the right one for you and better understand your rights.   
Get started
Basics
Choose the right card for your situation
Not all prepaid cards are the same. Each card has its own set of terms and fees.
Read more
Understand card fees
Most prepaid cards charge fees to do things like maintain your account, make purchases or withdraw money. There are other fees as well. 
Read more
 Explore basics
Key terms
 Additional card fee
 ATM balance inquiry fee
 Bill payment fee
 Card cancellation fee
 Card replacement fee
 Card-to-card transfer fee
 Cash reload fee
 Closed-loop
 Decline fee
 Foreign transaction fee
 Explore key terms
Understand your situation
Common issues
How do I add money to my prepaid card?
How do I check my prepaid card balance?
If my prepaid card expires, do I lose my money?
 Explore common issues
Know your rights
Did you know that you can get your money back if your card or funds are lost or stolen? And did you know that your employer cannot force you to use a payroll card to receive your wages?
 Learn about your rights and how to exercise them
 Explore your rights
Take action
How-to guides
How to shop for a prepaid card
How to check your prepaid card balance
What to do if your government benefit card is lost or stolen
 Explore how-to guides
Page last modified Sep
```
### `reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-prepaid-know-your-rights.txt`
```
SOURCE URL: https://www.consumerfinance.gov/consumer-tools/prepaid-cards/know-your-rights/
FINAL URL: https://www.consumerfinance.gov/consumer-tools/prepaid-cards/know-your-rights/
HTTP: 200
RETRIEVED (UTC): 2026-12-14T08:05:57Z
---VERBATIM PAGE TEXT---
Know Your Rights | Consumer Financial Protection Bureau
 Skip to main content
 An official website of the
 United States government
 (855) 411-2372
 Submit a Complaint
 Search
 Search
 Close
 Search
 Open the main menu
 Close the main menu
 Submit a Complaint
 Consumer Education
 Back
 Resources for Yourself
 Resources for Helping Others
 Consumer Advisories
 Money Topics
 Auto Loans
 Bank Accounts & Services
 Credit Cards
 Credit Reports & Scores
 Debt Collection
 Fraud & Scams
 Money Topics
 Money Transfers
 Mortgages
 Payday Loans
 Prepaid Cards
 Private Student Loans
 Reverse Mortgages
 Additional Resources
 Submit a Complaint
 Plain Writing
 Browse Ask CFPB
 Rules & Policy
 Back
 Rules & Policy Overview
 Final Rules
 Interactive Regulations
 Rules Under Development
 Notices and Opportunities to Comment
 Regulatory Agenda
 Competition and Innovation
 Advisory Committees
 Enforcement
 Back
 Enforcement Overview
 Payments to Harmed Consumers
 2025 Enforcement Lookback
 Enforcement Actions
 Investigatory Authority
 Life Cycle of an Enforcement Action
 Enforcement Principles
 Supervision and Enforcement Priorities
 Supervision
 Back
 Supervision Overview
 Compliance overview
 Compliance resources
 Guidance
 Registration & Submission Programs
 Consumer Complaint Program
 Data & Research
 Back
 Data & Research Overview
 Reports
 Research Hub
 Consumer Complaint Database
 Mortgage Database (HMDA)
 Small Business Lending Database
 Public Data Inventory
 Consumer Credit Trends
 Mortgage Performance Trends
 Financial Well-Being Survey
 Credit Card Surveys & Agreements
 Prepaid Account Agreements
 National Age-Friendly Banking Survey
 Featured
 Help advance financial well-being
 About Us
 Back
 About Us
 Recent Updates
 Careers
 Advisory Committees
 Newsroom
 Contact Us
 Events
 (855) 411-2372
 / 
 Prepaid cards and other prepaid accounts
 Navigate this section
 Know Your Rights
 Choose the Right Card for Your Situation
Know your rights
You have certain rights under the law or under the terms of your cardholder agreement. It’s important to know your rights and how to exercise them.
Do you know your rights?
If an employer wants to pay your wages on a payroll card, do you have a choice?
If your card is lost or stolen, can you get a refund for unauthorized charges?
If the bank issuing your prepaid card goes out of business, what happens to your money?
You have the right:
To choose how you get paid
Your employer may offer to pay you on a prepaid card they choose, called a payroll card. Your employer can’t require you to receive your wages on a payroll card. The employer must also offer you at least one other way to get paid – for example, a paper check or direct deposit to an account of your choice, such as a bank account or your own prepaid card. Some states allow your employer to require that you be paid electronically, but you always have the right to choose the account where the money is sent.
What is a payroll card?
Read more about your rights with a payroll card
To choose how you receive some government benefits
Depending on the kind of benefit you receive, you may have a choice of how you receive your government benefits. For some types of government benefits, you may have a choice between r
```
### `reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-prepaid-rule.txt`
```
SOURCE URL: https://www.consumerfinance.gov/rules-policy/final-rules/prepaid-accounts-under-electronic-fund-transfer-act-regulation-e-and-truth-lending-act-regulation-z/
FINAL URL: https://www.consumerfinance.gov/rules-policy/final-rules/prepaid-accounts-under-electronic-fund-transfer-act-regulation-e-and-truth-lending-act-regulation-z/
HTTP: 200
RETRIEVED (UTC): 2026-12-14T08:05:09Z
---VERBATIM PAGE TEXT---
Prepaid Accounts under the Electronic Fund Transfer Act (Regulation E) and the Truth In Lending Act (Regulation Z) | Consumer Financial Protection Bureau
 Skip to main content
 An official website of the
 United States government
 (855) 411-2372
 Submit a Complaint
 Search
 Search
 Close
 Search
 Open the main menu
 Close the main menu
 Submit a Complaint
 Consumer Education
 Back
 Resources for Yourself
 Resources for Helping Others
 Consumer Advisories
 Money Topics
 Auto Loans
 Bank Accounts & Services
 Credit Cards
 Credit Reports & Scores
 Debt Collection
 Fraud & Scams
 Money Topics
 Money Transfers
 Mortgages
 Payday Loans
 Prepaid Cards
 Private Student Loans
 Reverse Mortgages
 Additional Resources
 Submit a Complaint
 Plain Writing
 Browse Ask CFPB
 Rules & Policy
 Back
 Rules & Policy Overview
 Final Rules
 Interactive Regulations
 Rules Under Development
 Notices and Opportunities to Comment
 Regulatory Agenda
 Competition and Innovation
 Advisory Committees
 Enforcement
 Back
 Enforcement Overview
 Payments to Harmed Consumers
 2025 Enforcement Lookback
 Enforcement Actions
 Investigatory Authority
 Life Cycle of an Enforcement Action
 Enforcement Principles
 Supervision and Enforcement Priorities
 Supervision
 Back
 Supervision Overview
 Compliance overview
 Compliance resources
 Guidance
 Registration & Submission Programs
 Consumer Complaint Program
 Data & Research
 Back
 Data & Research Overview
 Reports
 Research Hub
 Consumer Complaint Database
 Mortgage Database (HMDA)
 Small Business Lending Database
 Public Data Inventory
 Consumer Credit Trends
 Mortgage Performance Trends
 Financial Well-Being Survey
 Credit Card Surveys & Agreements
 Prepaid Account Agreements
 National Age-Friendly Banking Survey
 Featured
 Help advance financial well-being
 About Us
 Back
 About Us
 Recent Updates
 Careers
 Advisory Committees
 Newsroom
 Contact Us
 Events
 (855) 411-2372
 / 
 Final Rules
 Category:
 Final rule
Prepaid Accounts under the Electronic Fund Transfer Act (Regulation E) and the Truth In Lending Act (Regulation Z)
The Bureau of Consumer Financial Protection (Bureau) issued this final rule to create comprehensive consumer protections for prepaid accounts under Regulation E, which implements the Electronic Fund Transfer Act (EFTA); Regulation Z, which implements the Truth in Lending Act; and the official interpretations to those regulations. The final rule modifies general Regulation E requirements to create tailored provisions governing disclosures, limited liability and error resolution, and periodic statements, and adds new requirements regarding the posting of account agreements. Additionally, the final rule regulates overdraft credit features that may be offered in conjunction with prepaid accounts. Subject to certain exceptions, such credit features will be covered under Regulation Z where the credit feature is offered by the prepaid account issuer, its affiliate, or its business partner and credit can be accessed in the course of a transaction conducted with a prepaid card.
On April 20, 2017, the Bureau iss
```
### `reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-reg-e-1005-6-liability.txt`
```
SOURCE URL: https://www.consumerfinance.gov/rules-policy/regulations/1005/6/
FINAL URL: https://www.consumerfinance.gov/rules-policy/regulations/1005/6/
HTTP: 200
RETRIEVED (UTC): 2026-12-14T08:05:58Z
---VERBATIM PAGE TEXT---
§ 1005.6 Liability of consumer for unauthorized transfers. | Consumer Financial Protection Bureau
 Skip to main content
 An official website of the
 United States government
 (855) 411-2372
 Submit a Complaint
 Search
 Search
 Close
 Search
 Open the main menu
 Close the main menu
 Submit a Complaint
 Consumer Education
 Back
 Resources for Yourself
 Resources for Helping Others
 Consumer Advisories
 Money Topics
 Auto Loans
 Bank Accounts & Services
 Credit Cards
 Credit Reports & Scores
 Debt Collection
 Fraud & Scams
 Money Topics
 Money Transfers
 Mortgages
 Payday Loans
 Prepaid Cards
 Private Student Loans
 Reverse Mortgages
 Additional Resources
 Submit a Complaint
 Plain Writing
 Browse Ask CFPB
 Rules & Policy
 Back
 Rules & Policy Overview
 Final Rules
 Interactive Regulations
 Rules Under Development
 Notices and Opportunities to Comment
 Regulatory Agenda
 Competition and Innovation
 Advisory Committees
 Enforcement
 Back
 Enforcement Overview
 Payments to Harmed Consumers
 2025 Enforcement Lookback
 Enforcement Actions
 Investigatory Authority
 Life Cycle of an Enforcement Action
 Enforcement Principles
 Supervision and Enforcement Priorities
 Supervision
 Back
 Supervision Overview
 Compliance overview
 Compliance resources
 Guidance
 Registration & Submission Programs
 Consumer Complaint Program
 Data & Research
 Back
 Data & Research Overview
 Reports
 Research Hub
 Consumer Complaint Database
 Mortgage Database (HMDA)
 Small Business Lending Database
 Public Data Inventory
 Consumer Credit Trends
 Mortgage Performance Trends
 Financial Well-Being Survey
 Credit Card Surveys & Agreements
 Prepaid Account Agreements
 National Age-Friendly Banking Survey
 Featured
 Help advance financial well-being
 About Us
 Back
 About Us
 Recent Updates
 Careers
 Advisory Committees
 Newsroom
 Contact Us
 Events
 (855) 411-2372
 / 
 Interactive Bureau Regulations
 / 
 12 CFR Part 1005 (Regulation E)
 Table of Contents
 Subpart A - General § 1005.1–§ 1005.20
 § 1005.1 Authority and purpose.
 § 1005.2 Definitions.
 § 1005.3 Coverage.
 § 1005.4 General disclosure requirements; jointly offered services.
 § 1005.5 Issuance of access devices.
 § 1005.6 Liability of consumer for unauthorized transfers.
 § 1005.7 Initial disclosures.
 § 1005.8 Change in terms notice; error resolution notice.
 § 1005.9 Receipts at electronic terminals; periodic statements.
 § 1005.10 Preauthorized transfers.
 § 1005.11 Procedures for resolving errors.
 § 1005.12 Relation to other laws.
 § 1005.13 Administrative enforcement; record retention.
 § 1005.14 Electronic fund transfer service provider not holding consumer's account.
 § 1005.15 Electronic fund transfer of government benefits.
 § 1005.16 Disclosures at automated teller machines.
 § 1005.17 Requirements for overdraft services.
 § 1005.18 Requirements for financial institutions offering prepaid accounts.
 § 1005.19 Internet posting of prepaid account agreements.
 § 1005.20 Requirements for gift cards and gift certificates.
 Subpart B - Requirements for Remittance Transfers § 1005.30–§ 1005.36
 § 1005.30 Remittance transfer definitions.
 § 1005.31 Disclosures.
 § 1005.32 Estimates.
 § 1005.33 Procedures for resolving errors.
 § 1005.34 Procedures for cancellation and refund of remittanc
```
### `reports/mindmap-pass/2026-12-14-comparison-run/research/sources/cfpb-reg-e-1005-18-prepaid.txt`
```
SOURCE URL: https://www.consumerfinance.gov/rules-policy/regulations/1005/18/
FINAL URL: https://www.consumerfinance.gov/rules-policy/regulations/1005/18/
HTTP: 200
RETRIEVED (UTC): 2026-12-14T08:05:57Z
---VERBATIM PAGE TEXT---
§ 1005.18 Requirements for financial institutions offering prepaid accounts. | Consumer Financial Protection Bureau
 Skip to main content
 An official website of the
 United States government
 (855) 411-2372
 Submit a Complaint
 Search
 Search
 Close
 Search
 Open the main menu
 Close the main menu
 Submit a Complaint
 Consumer Education
 Back
 Resources for Yourself
 Resources for Helping Others
 Consumer Advisories
 Money Topics
 Auto Loans
 Bank Accounts & Services
 Credit Cards
 Credit Reports & Scores
 Debt Collection
 Fraud & Scams
 Money Topics
 Money Transfers
 Mortgages
 Payday Loans
 Prepaid Cards
 Private Student Loans
 Reverse Mortgages
 Additional Resources
 Submit a Complaint
 Plain Writing
 Browse Ask CFPB
 Rules & Policy
 Back
 Rules & Policy Overview
 Final Rules
 Interactive Regulations
 Rules Under Development
 Notices and Opportunities to Comment
 Regulatory Agenda
 Competition and Innovation
 Advisory Committees
 Enforcement
 Back
 Enforcement Overview
 Payments to Harmed Consumers
 2025 Enforcement Lookback
 Enforcement Actions
 Investigatory Authority
 Life Cycle of an Enforcement Action
 Enforcement Principles
 Supervision and Enforcement Priorities
 Supervision
 Back
 Supervision Overview
 Compliance overview
 Compliance resources
 Guidance
 Registration & Submission Programs
 Consumer Complaint Program
 Data & Research
 Back
 Data & Research Overview
 Reports
 Research Hub
 Consumer Complaint Database
 Mortgage Database (HMDA)
 Small Business Lending Database
 Public Data Inventory
 Consumer Credit Trends
 Mortgage Performance Trends
 Financial Well-Being Survey
 Credit Card Surveys & Agreements
 Prepaid Account Agreements
 National Age-Friendly Banking Survey
 Featured
 Help advance financial well-being
 About Us
 Back
 About Us
 Recent Updates
 Careers
 Advisory Committees
 Newsroom
 Contact Us
 Events
 (855) 411-2372
 / 
 Interactive Bureau Regulations
 / 
 12 CFR Part 1005 (Regulation E)
 Table of Contents
 Subpart A - General § 1005.1–§ 1005.20
 § 1005.1 Authority and purpose.
 § 1005.2 Definitions.
 § 1005.3 Coverage.
 § 1005.4 General disclosure requirements; jointly offered services.
 § 1005.5 Issuance of access devices.
 § 1005.6 Liability of consumer for unauthorized transfers.
 § 1005.7 Initial disclosures.
 § 1005.8 Change in terms notice; error resolution notice.
 § 1005.9 Receipts at electronic terminals; periodic statements.
 § 1005.10 Preauthorized transfers.
 § 1005.11 Procedures for resolving errors.
 § 1005.12 Relation to other laws.
 § 1005.13 Administrative enforcement; record retention.
 § 1005.14 Electronic fund transfer service provider not holding consumer's account.
 § 1005.15 Electronic fund transfer of government benefits.
 § 1005.16 Disclosures at automated teller machines.
 § 1005.17 Requirements for overdraft services.
 § 1005.18 Requirements for financial institutions offering prepaid accounts.
 § 1005.19 Internet posting of prepaid account agreements.
 § 1005.20 Requirements for gift cards and gift certificates.
 Subpart B - Requirements for Remittance Transfers § 1005.30–§ 1005.36
 § 1005.30 Remittance transfer definitions.
 § 1005.31 Disclosures.
 § 1005.32 Estimates.
 § 1005.33 Procedures for resolving errors.
 § 1005.34 Procedures for cancellation and
```
### `reports/mindmap-pass/2026-12-14-comparison-run/research/coverage-lookup.txt`
```
coverage_lookup: 10 candidate(s) vs 991 repo pages / 1044 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1583 past-chart lines

### /comparisons/fixed-rate-vs-adjustable-rate-mortgage  — row - · create new content
keyword: fixed rate vs arm
reader question (new page intent): Should I choose a fixed-rate or adjustable-rate mortgage?
lookup terms: fixed rate adjustable mortgage arm   format cues: vs

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /compare/fixed-vs-arm-mortgage  [PARENT PAGE · in sitemap · src/data/comparisons.ts · topic match 0.8 on fixed rate mortgage arm · same format: vs]
    title: Fixed vs ARM Mortgage: Which Rate Will Save You More?
    desc:  Fixed vs ARM mortgage compared: rate stability, initial rates, long-term cost, and which loan type saves more for your situation.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-12-07-comparison.md [table] | Lens 1/3 comparison: 'home equity loan vs cash out refinance' 1300/mo KD 47 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview presen
- 2026-12-09-autocomplete.md [exclusions] - Covered by existing pages (407 completions): /paycheck-calculator/ + /salary-calculator/ (take-home, deductions, filing status, 401k, hourly/weekly conversions), /tax-bracket-calculator/ + /guides/2026-tax-brackets/ + 
- 2026-12-09-tool-usage.md [table] | interest-per-day (54 people, 57 uses, 115 views; 62 days tracked). Persona 2026-12-09, homeowner at $250,000 and 6.75%: per-day $46.23 is right, but the screen then shows 'Effective annual yield (APY) 6.982%' and 'What
- 2026-12-10-xtrends.md [table] | lookup: /guides/fed-rate-hike-savings-investments/ - reader wants the effect of the Fed hike on borrowing and saving costs (same reader goal; exact existing home). Guide updated Dec 6 is pre-decision: still says Fed 'e
- 2026-12-13-keyword-gap.md [table] | Direct-intent calculator clusters 'mortgage calculator <state>' across 19 states (22 clusters, about 85,000 combined monthly searches in the brief, KD 17-79; Texas 9,900, Florida 12,100, California 6,600, Ohio 6,600). 
- 2026-12-13-keyword-gap.md [exclusions] - Deferred, not dropped: state income tax calculators (CA, NY, NJ, FL, TX, IL, MI, WA, NYC) until official 2026 state sources are captured; live rates (mortgage, HELOC, HYSA) need a licensed feed; insurance and credit-ca
Commits naming the topic: none
Same run overlap: none

### /comparisons/lease-vs-buy-a-car  — row - · create new content
keyword: lease vs buy car
reader question (new page intent): Is it cheaper to lease or buy a car?
lookup terms: lease buy car   format cues: vs

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /guides/how-to-buy-a-car  [PARENT PAGE · in sitemap · src/data/guides.ts · topic match 0.67 on buy car]
    title: How to Buy a Car: A Step-by-Step Car Buying Guide
    desc:  Learn how to buy a car the smart way. This car buying guide walks you through budget, financing, interest, payoff, and the traps to avoid.
- /compare/new-car-vs-used-car  [in sitemap · src/data/comparisons.ts · topic match 0.67 on buy car · same format: vs]
    title: New Car vs Used Car: How to Decide Which to Buy in 2026
    desc:  New car vs used car compar
```
### `reports/mindmap-pass/2026-12-14-comparison-run/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "fixed rate vs arm",
   "volume": 480,
   "volume_low": 480,
   "volume_high": 480,
   "kd": "39",
   "cpc": "1.39",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "lease vs buy car",
   "volume": 6600,
   "volume_low": 6600,
   "volume_high": 6600,
   "kd": "38",
   "cpc": "1.18",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "fico vs vantagescore",
   "volume": 320,
   "volume_low": 320,
   "volume_high": 320,
   "kd": "37",
   "cpc": "1.48",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "hard vs soft inquiry",
   "volume": 140,
   "volume_low": 140,
   "volume_high": 140,
   "kd": "30",
   "cpc": "0.27",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "rent vs buy",
   "volume": 3600,
   "volume_low": 3600,
   "volume_high": 3600,
   "kd": "23",
   "cpc": "1.44",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "short term vs long term capital gains",
   "volume": 5400,
   "volume_low": 5400,
   "volume_high": 5400,
   "kd": "70",
   "cpc": "1.12",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "fiduciary vs broker",
   "volume": 110,
   "volume_low": 110,
   "volume_high": 110,
   "kd": "10",
   "cpc": "6.95",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 9,
    "corroborates": true
   }
  },
  {
   "keyword": "cash back vs travel rewards",
   "volume": 110,
   "volume_low": 110,
   "volume_high": 110,
   "kd": "41",
   "cpc": "3.58",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 7,
    "corroborates": true
   }
  },
  {
   "keyword": "prepaid card vs debit card",
   "volume": 260,
   "volume_low": 260,
   "volume_high": 260,
   "kd": "36",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 5,
    "corroborates": true
   }
  },
  {
   "keyword": "wire transfer vs check",
   "volume": 50,
   "volume_low": 50,
   "volume_high": 50,
   "kd": "27",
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
   "keyword": "hard inquiry vs soft inquiry",
   "volume": 390,
   "volume_low": 390,
   "volume_high": 390,
   "kd": "31",
   "cpc": "0.51",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 5,
    "corroborates": true
   }
  },
  {
   "keyword": "hard pull vs soft pull",
   "volume": 390,
   "volume_low": 390,
   "volume_high": 390,
   "kd": "19",
   "cpc": "0.57",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "com
```
### `reports/mindmap-pass/2026-12-14-comparison-run/research/serp.json`
```
{
 "rows": [
  {
   "keyword": "hard inquiry vs soft inquiry",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "thecreditpros.com",
    "ibusinesslender.com",
    "www.answers.com",
    "www.moneylend.net",
    "symplelending.medium.com",
    "www.primecreditadvisors.com",
    "www.advantageccs.org",
    "www.badcredit.org"
   ],
   "major_domains": [],
   "forum_domains": [
    "symplelending.medium.com"
   ],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 8,
    "people_also_ask": 1,
    "video": 1
   },
   "paa": [
    "What do hard inquiries mean on a credit report?",
    "What credit score do you need to get a $30,000 loan?",
    "How rare is an 830 credit score?",
    "Is 3 hard inquiries in 2 months bad?",
    "How bad is a 650 credit score?",
    "Does your credit score go up when hard inquiries fall off?"
   ],
   "related_searches": [],
   "recommended_shape": "text page with a how-to / step structure \u2014 video results present",
   "evidence": "AI Overview present",
   "se_results_count": 86
  },
  {
   "keyword": "short term vs long term capital gains",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "www.gdblaw.com",
    "www.justanswer.com",
    "www.thestreet.com"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9,
    "people_also_ask": 1
   },
   "paa": [
    "Do you pay more tax on short-term or long-term gains?",
    "What are examples of capital assets?",
    "What is the 6 year rule for capital gains tax?",
    "How much capital gains tax will I pay on $100,000?",
    "How much capital gains do you have to pay on $300,000?",
    "How do I avoid capital gains taxes?"
   ],
   "related_searches": [],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present",
   "se_results_count": 58
  },
  {
   "keyword": "prepaid card vs debit card",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "joingerald.com",
    "www.facebook.com",
    "weststeincard.com",
    "www.yeahhub.com",
    "askthemoneycoach.com",
    "www.facebook.com",
    "www.getdebit.com"
   ],
   "major_domains": [],
   "forum_domains": [
    "www.facebook.com",
    "www.facebook.com"
   ],
   "serp_feature_mix": {
    "ai_overview": 1,
    "discussions_and_forums": 1,
    "images": 1,
    "organic": 7,
    "people_also_ask": 1
   },
   "paa": [
    "Is a debit card also called a prepaid card?",
    "What's the most I can put on a prepaid debit card?",
    "What are the pros and cons of a prepaid card?",
    "Which prepaid cards offer overdraft protection?",
    "What is the safest prepaid card?",
    "What banks let you overdraft immediately?"
   ],
   "related_searches": [],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present",
   "se_results_count": 72
  },
  {
   "keyword": "fiduciary vs broker",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "elgin.bairdwealth.com",
    "www.halber
```


# EDITORIAL OVERRIDES FOR THIS PAGE (WRITE worker, 2026-12-14). These override any conflicting block above.
- IGNORE the "Matched Live Site Calculators" block unless this page's block below names a calculator: the matched list is off-topic for this page. Do not link any calculator not named below. Do NOT use the "Matched First-Party Client" records: none apply, so make NO client, operator, survey or "over 50 founders" claim on this page.
- Evidence basis is modeled/calculated/reported. Attribute original work only as "In our internal scenario analysis, we ..." (what we did, what we found, inputs beside the table). NEVER write "tested", "we tested", "in our testing", "Tested 2026", howWeTested, or a TESTED title/meta. No VantageScore figures.
- Heading rules: Title Case H2/H3, no Conclusion or Summary heading; the closing recommendation sits under a heading named "Our Takeaway" (verdictHeading) and the page ends on a concrete next action sentence. FAQ questions in sentence case, on-topic PAA verbatim where given.
- The top-half 3-scenario section (180 to 240 words) must be placed as one of the first three sections, sit beside its structured table, restate the inputs and assumptions, and contain the explicit "Walk away if ..." counterexample sentence. Introduction paragraph 1 must carry a concrete number with unit and answer the reader question in sentence 1.
- Do not state any figure that is not on the CLOSED FACT LIST below or in the evidence packet. Anything not on that list, you do not know.
- Internal links allowed (markdown links only): the approved outbound links listed above plus /compare/credit-card-vs-debit-card/, /guides/what-is-a-good-credit-score/, /compare/fico-score-vs-vantagescore/, /guides/money-market-account-debit-card/, /guides/tax-loss-harvesting/, /compare/ordinary-income-vs-capital-gains-tax/, /stock-capital-gains-tax-calculator/ where relevant to this page. First mention of every outside organisation is a markdown link to its official URL from the allowed list.
- relatedComparisons must be real existing slugs only: fico-score-vs-vantagescore, credit-card-vs-debit-card, ordinary-income-vs-capital-gains-tax (use those that fit).

## PAGE-SPECIFIC GUARDRAILS (A3, chart-review CR1)
- No matched calculator exists for this page: do not link any calculator.
- Regulation E tiers must be exact (CR1-F4): liability up to $50 if you notify within two business days after learning of the loss or theft (lesser of $50 or the unauthorized transfers before notice); up to $500 if you notify later; unlimited for transfers after 60 days on an unreported periodic statement (transfers that occur after the 60 days and before notice that the institution shows would not have occurred with timely notice).
- Prepaid (CR1-F4): federal liability limits and error resolution are required for a prepaid account (not payroll or government benefit) only after the provider has completed identity verification (12 CFR 1005.18(e)(3)); they need not apply to transfers before verification; once verified the provider must apply them; a provider may alternatively limit liability for transfers reported within 120 days of the transfer (1005.18(e)(1)(ii)). State both. Do NOT invent any fee amount, overdraft figure or credit-reporting claim.
- Deposit insurance: say "depends on the card and registration" for prepaid; bank accounts are insured up to $250,000 per CFPB. Do not say prepaid is uninsured or insured as a rule.
- Scenario model amounts ($400 inside two business days, $600 after, $1,000 total) are illustrative inputs from our model, not real incidents.

## CLOSED FACT LIST (A3) - anything not here you do not know
1. CFPB prepaid know-your-rights (https://www.consumerfinance.gov/consumer-tools/prepaid-cards/know-your-rights/): with a prepaid card you have successfully registered, you generally cannot be held responsible for unauthorized charges or other errors if you report them immediately; the provider is generally required to credit the disputed amount while investigating if the investigation takes longer than 10 business days; for bank accounts the FDIC guarantees up to $250,000 per individual bank account if the bank fails (credit unions: NCUA); a prepaid card may also have FDIC or NCUA insurance, check the cardholder agreement; the CFPB prepaid rule requires the provider to disclose before purchase whether the money is eligible for this insurance; an employer cannot require a payroll card and must offer another way to be paid.
2. CFPB prepaid hub (https://www.consumerfinance.gov/consumer-tools/prepaid-cards/): not all prepaid cards are the same; each has its own terms and fees; most charge fees to maintain the account, make purchases or withdraw money; you can get money back if a card or funds are lost or stolen. Do not state any fee amount.
3. Regulation E 12 CFR 1005.6 (https://www.consumerfinance.gov/rules-policy/regulations/1005/6/): three liability tiers $50, $500, unlimited as stated in the guardrails; the $50 example: card lost Monday, learned Wednesday, notify by midnight Friday.
4. Regulation E 12 CFR 1005.18 (https://www.consumerfinance.gov/rules-policy/regulations/1005/18/): 1005.18(e)(3)(i) a financial institution is not required to comply with the liability limits and error resolution requirements for a prepaid account (other than payroll card or government benefit accounts) for which it has not successfully completed identity verification, provided it disclosed the risks of not registering; (iii) after successful verification it must limit liability and resolve errors for later transfers; verification may use full name, address, date of birth and Social Security or other government ID number; required short-form statements include "Register your card for FDIC insurance eligibility and other protections" and "Not FDIC insured. Register your card for other protections" and "Treat this card like cash. Not FDIC insured" depending on the program; 1005.18(e)(1)(ii) allows limiting liability for transfers reported within 120 days; modified error resolution allows investigating notices within 120 days of posting; unverified accounts need not provide a written transaction history.
5. CFPB prepaid rule page (https://www.consumerfinance.gov/rules-policy/final-rules/prepaid-accounts-under-electronic-fund-transfer-act-regulation-e-and-truth-lending-act-regulation-z/): the rule created consumer protections for prepaid accounts under Regulation E including disclosures, limited liability and error resolution, and regulates overdraft credit features offered with prepaid accounts under Regulation Z (effective April 1, 2019 after extensions).
6. Our scenario model (calc-output.json, calc.py): $1,000 taken ($400 inside two business days, $600 after, before notice). Verified prepaid card reported inside two business days: maximum liability $50. Debit card on a checking account reported on business day 5: $500. Unverified prepaid card reported inside two business days: no federal cap required, $1,000 shown as the ceiling unless provider terms are better.
7. Debit card definition for the opening: a debit card draws on your own bank checking account; a prepaid card draws on a stored balance held at a card provider (CFPB prepaid pages). Overdraft: say only that the CFPB prepaid rule regulates overdraft credit features offered with prepaid accounts; make no fee or default claim beyond the fact list.
8. Allowed internal routes: /compare/credit-card-vs-debit-card/ (anchor "credit card vs debit card"), /guides/money-market-account-debit-card/ (anchor "money market accounts with debit cards").
