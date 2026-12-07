# Approved Page Assignment: `/compare/home-equity-loan-vs-cash-out-refinance/` (`home-equity-loan-vs-cash-out-refinance`)
- **Action ID:** `A10` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** Home Equity Loan vs Cash-Out Refinance: Which Costs Less?
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** Which is better, a home equity loan or a cash-out refinance? [PAA 4/6 on-topic; ac corroborated]
- **Working Answer (Col 11):** A home equity loan adds a second payment and leaves your first mortgage rate alone; a cash-out refinance replaces the first mortgage, so it wins only when the new rate is close to or below your current rate. Shape: verdict with break-even.
- **Answer Placement (Col 12):** section 1: opening answer to the reader question

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1/3 comparison: 'home equity loan vs cash out refinance' 1300/mo KD 47 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present.
- **Keyword Evidence:** "Primary 'home equity loan vs cash out refinance' volume 1300/mo, KD 47; provider SEMRUSH (volume and KD), US database, checked 2026-12-07; Google Autocomplete corroborated live; file reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json."
- **Why New Page / Angle:** coverage_lookup (saved in research/coverage-lookup.txt) and slug scan of src/data found no dedicated page for this pairing at /compare/home-equity-loan-vs-cash-out-refinance/; existing pages cover it in passing or are neighboring decisions (see inbound links). Recent commits name no page for this topic. Duplicate decision: KEEP, net-new.
- **Intent-Based Our Takeaway:** "Keep a low existing rate and borrow a second loan; refinance when current rate is above market. Interest deductibility requires funds used to buy, build or substantially improve the home (IRS Pub 936)."

## Eligible Internal & Testing Evidence Pool for Page Type `head-to-head-comparison` (Unranked — Choose Best Option or Combine Multiple)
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
  - Operations Manager, Uber (2015): relaunched UberFamily, cut operational costs 50% and grew driver utilization 30% via SQL/A-B testing
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/home-equity-loan-vs-cash-out-refinance/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/auto-loan/interest-calculator",
    "title": "Auto Loan Interest Calculator: See What Your Car Loan Really Costs",
    "placementInstruction": "Link and call out `/auto-loan/interest-calculator` (Auto Loan Interest Calculator: See What Your Car Loan Really Costs) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/probate/cost-vs-trust-calculator",
    "title": "Probate vs Living Trust: What It Actually Costs to Skip Probate",
    "placementInstruction": "Link and call out `/probate/cost-vs-trust-calculator` (Probate vs Living Trust: What It Actually Costs to Skip Probate) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/elder-care/long-term-care-cost-calculator",
    "title": "Long-Term Care Cost Calculator: What It Costs and Who Pays",
    "placementInstruction": "Link and call out `/elder-care/long-term-care-cost-calculator` (Long-Term Care Cost Calculator: What It Costs and Who Pays) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "app-is_it_safe_travel",
    "publicDescription": "Is It Safe To Travel?",
    "relationship": "Owned apps",
    "topic": "Travel advisories",
    "workSummary": "Destination-safety tool using government advisory information.",
    "possibleUses": "Reusable implementation experience in app interfaces, tool integration and the specific calculation or workflow.",
    "limits": "Local files establish a project, not current app-store approval, distribution or measured user outcomes. Inspect the current implementation before using claims from old prototype READMEs.",
    "suggestedFraming": "Natural compliant framing: \"Building and operating Is It Safe To Travel? (travel advisories), we ran into the same tradeoff...\"",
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
1. **Quick Answer** — Answer the reader question with the P1 number and unit
2. **Home Equity Loan vs Cash-Out Refinance Side by Side** — Structured comparison table of the decisive dimensions
3. **Three Scenarios Compared** — 180-240 word modeled 3-scenario block, top half, with table
4. **When to Walk Away** — Explicit walk-away counterexample and what would change our answer
5. **Our Takeaway** — Intent-based conclusion naming who it fits
6. **FAQ** — Remaining on-topic PAA questions verbatim

## Approved Internal Outbound Links
- {"source": "/compare/home-equity-loan-vs-cash-out-refinance/", "target": "/guides/heloc-calculator-explained/", "section": "Payment math", "anchor": "HELOC calculator guide", "purpose": "Matched calculator guide", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}
- {"source": "/compare/home-equity-loan-vs-cash-out-refinance/", "target": "/compare/home-equity-loan-vs-personal-loan/", "section": "Alternatives", "anchor": "home equity loan vs personal loan", "purpose": "Alternative", "inspection": {"path": "src/data/comparisons.ts", "sha256": "a3cd9fbb46167d5f98988e388604876421debc8c6fd9f12193ffb4fc9bffe85b"}}

## Reviewer Guardrails (Must Respect)
- F1 (medium): Source these from the FTC/CFPB pages (save to research/sources/ with URL and retrieval date) or omit; keep bank cashier's check fees as 'bank-specific'.
- F2 (medium): WRITE must save a deterministic script plus output beside the run, list inputs/assumptions on-page, mark rates and prices as illustrative assumptions (basis modeled), and compute every published figure from it. No TESTED label, no 'we tested' wording.
- F3 (medium): Add the named calculator links in WRITE; keep inbound links (2 per route) as inspected.
- F4 (medium): Use the Pub 560 self-employed calculation (effective rate 20 percent of net earnings after half of SE tax) only if Pub 560 is saved as a source; otherwise state 'up to 25 percent of eligible compensation, lower for owners' without a derived figure and omit the dollar cap. Quote Roth phase-outs from irs-2026-retirement-limits.txt.
- F5 (medium): Replace with a hook computed from the saved script (e.g. total interest and monthly payment for $50,000 under each path, stated term and rate assumptions), labelled illustrative. Do not state a breakeven rate unless the script derives it.
- F6 (low): No change this run. Carry into the next comparison cycle as an enrichment of /compare/1099-vs-w2/ (add classification section) rather than a new route; do not re-propose the slug as a new page.
- F7 (low): Record as deferred (not permanently dropped) in the comparison cache; retry sourcing next cycle. #11 growth-vs-value (KD46, thin sources) and #7 (exact duplicate) are sound drops.
- F1
- F2
- F3
- F4
- F5
- F6
- F7

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "writer-1",
  "route": "/compare/home-equity-loan-vs-cash-out-refinance/",
  "readerQuestion": "Which is better, a home equity loan or a cash-out refinance? [PAA 4/6 on-topic; ac corroborated]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/approval-manifest.json",
      "sha256": "3a10f09ffc6122c85cb218f9cd59014766585e759a294aacb7e99d086342de5e"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/chart-review.json",
      "sha256": "0bf4bd233ae7cbda9ee57380874cb79524b6d0f577a929384c5acdec55d56925"
    },
    "actionId": "A10"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer in section 1, table and 3-scenario model above the 40% mark",
    "reason": "Reader needs a decision between two defined options; a finite scenario table decides it faster than a widget",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Three scenarios with fixed assumptions; HELOC calculator guide linked"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no changing sequence to explain"
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers see a monthly payment but not the total interest, the remaining balance or the break-even refinance rate for borrowing $50,000 against a low-rate first mortgage.",
  "finding": "With a $200,000 first mortgage at 3.5% and 25 years left (illustrative), borrowing $50,000 as a 10-year home equity loan at 8.5% costs $124,765.56 of interest over 25 years and leaves $0 owed, with payments of $1,621.18 for 10 years and $1,001.25 after. A $250,000 cash-out refinance at 6.5% over 30 years costs $304,811.42 plus $5,000 of closing costs and leaves $80,760.41 owed; at 4.5% it costs $197,959.70 plus $5,000 and leaves $67,945.72 owed, though the payment falls to $1,266.71. Under these assumptions the refinance rate would have to fall to about 2.89% to break even on interest plus closing costs.",
  "conditions": "All rates, the 2% closing cost and the 25-year remaining term are illustrative assumptions, not offers; horizon equals the existing mortgage's remaining term; interest paid through the horizon; refinance paths still owe principal at year 25.",
  "whatWouldChange": "A first mortgage rate near or above the new refinance rate, a different remaining term, or a lower second-loan rate would change the pick.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/home-equity-loan-vs-cash-out-refinance/cases.json",
    "sha256": "b3e0b50e992fc33f8a1a97ce7611a50a0e96d464e5760abdea9b179ea9648247"
  },
  "caseDecisions": "Retrieved cases.json candidates reviewed: none has honest topical overlap with this consumer-finance question; no client or operator record is used or claimed.",
  "sourceArtifacts": [
    {
      "path": "reports/comparison-content-creator/2026-12-07-brief.md",
      "sha256": "95f25450fa2611e4790776a8ff1a0b7f34fa2fea0f8b8558fa1b34c864e61428"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/coverage-lookup.txt",
      "sha256": "99d35d89b2a3114aa17ddcb90c72d8765afb5c66b0663aa9d8dc0a787521d8d6"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json",
      "sha256": "47a40fd1ad2defc1deb9ea9f60cd9b81c345750ac089526eacb91836addfc9e0"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-p936.txt",
      "sha256": "9ad5a76879146bed21099429ad70a0aeb1f74a26126a2c30b08d6edffc7607f6"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/serp/10.json",
      "sha256": "64815f1808508fafe290e5de9067499ae2829873899a448b8a260928dac4d117"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-using-home-equity-guide.txt",
      "sha256": "1b6fdc8848710a8bb54ecb12267c0ebccd7e2690d4f944f85405b7e8f1ca17ed"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-similar-to-heloc.txt",
      "sha256": "8e54c0b192cbc3bace062ed2a5db6e77b70a174e7128d94244e9a440b6f1830c"
    }
  ],
  "method": "Level-payment amortization; interest paid over 300 months; break-even refinance rate found by bisection on interest plus closing costs.",
  "units": "USD; percent; months",
  "limitations": "Excludes taxes, insurance, points, prepayments, variable rates, HELOCs and the value of the lower refinance payment.",
  "counterexample": "At a 4.5% refinance the payment drops by $354.47 a month, but you pay $72,194.14 more interest plus $5,000 of closing costs than the 8.5% home equity loan path and still owe $67,945.72 after 25 years.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-comparison-run/evidence/home-equity-loan-vs-cash-out-refinance/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/home-equity-loan-vs-cash-out-refinance/model.py",
      "sha256": "03075677746735895e696ad1e5c69d53a3946f41201c4ece23c72cc8c947743b"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-p936.txt",
        "sha256": "9ad5a76879146bed21099429ad70a0aeb1f74a26126a2c30b08d6edffc7607f6"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-using-home-equity-guide.txt",
        "sha256": "1b6fdc8848710a8bb54ecb12267c0ebccd7e2690d4f944f85405b7e8f1ca17ed"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-similar-to-heloc.txt",
        "sha256": "8e54c0b192cbc3bace062ed2a5db6e77b70a174e7128d94244e9a440b6f1830c"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/home-equity-loan-vs-cash-out-refinance/output.json",
      "sha256": "ee99489d3b87a019e2326e5be832c047928a2de408384d9dd117272f8606e9ae"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Excludes taxes, insurance, points, prepayments, variable rates, HELOCs and the value of the lower refinance payment.",
    "publicMethod": "In our internal analysis, we modeled three scenarios from the cited sources using a saved deterministic script; inputs and assumptions are listed beside the table.",
    "placement": "Top-half section Three Scenarios Compared, repeated in Our Takeaway"
  },
  "takeaway": "Keep a low existing rate and borrow a second loan; refinance when current rate is above market. Interest deductibility requires funds used to buy, build or substantially improve the home (IRS Pub 936).",
  "exclusions": "No TESTED label or testing claim; finance topics excluded from section G; no individualized advice.",
  "unknowns": "Current market rates, personal eligibility.",
  "selectedMedium": "text + comparison table"
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "assumptions": {
    "existing_balance_usd": 200000.0,
    "existing_rate_pct": 3.5,
    "existing_remaining_term_years": 25,
    "cash_needed_usd": 50000.0,
    "hel_rate_pct": 8.5,
    "hel_term_years": 10,
    "refi_term_years": 30,
    "refi_closing_cost_pct": 2.0,
    "comparison_horizon_years": 25,
    "note": "All rates and fees are illustrative assumptions, not offers. Horizon equals the existing mortgage's remaining term. Interest is interest paid through the horizon; balance left is principal still owed."
  },
  "path_a_home_equity_loan": {
    "first_mortgage_payment_usd": 1001.25,
    "home_equity_loan_payment_usd": 619.93,
    "total_monthly_payment_usd": 1621.18,
    "payment_after_hel_payoff_usd": 1001.25,
    "interest_paid_over_horizon_usd": 124765.56,
    "balance_left_at_horizon_usd": 0.0,
    "closing_costs_usd": 0
  },
  "path_b_cash_out_refi_6_5": {
    "new_loan_usd": 250000.0,
    "rate_pct": 6.5,
    "monthly_payment_usd": 1580.17,
    "interest_paid_over_horizon_usd": 304811.42,
    "balance_left_at_horizon_usd": 80760.41,
    "closing_costs_usd": 5000.0,
    "interest_plus_closing_costs_usd": 309811.42
  },
  "path_c_cash_out_refi_4_5": {
    "new_loan_usd": 250000.0,
    "rate_pct": 4.5,
    "monthly_payment_usd": 1266.71,
    "interest_paid_over_horizon_usd": 197959.7,
    "balance_left_at_horizon_usd": 67945.72,
    "closing_costs_usd": 5000.0,
    "interest_plus_closing_costs_usd": 202959.7
  },
  "breakeven_refi_rate_pct": 2.89,
  "hook": {
    "interest_a_usd": 124765.56,
    "interest_b_usd": 304811.42,
    "interest_c_usd": 197959.7
  },
  "balance_comparison_note": "Path A leaves less principal owed at year 25 because the first mortgage is paid off on schedule; refi paths still owe principal on the 30-year loan at year 25."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/comparison-content-creator/2026-12-07-brief.md`
```
Source: comparison candidate miner for https://www.themodernwallet.com. Each item is an X-vs-Y, alternatives, successor-vs-predecessor or objective roundup candidate mined from entities this site already covers, and already checked against the site's pages: NEW = no page covers it; PARTIAL = an existing page covers it in passing (enrich that page, never a duplicate). Comparison rows use the `comparison table/database` format; roundups are objective and the business is never a ranked option (`.claude/commands/_roundup-blend.md` §3).
Unattended run: save the chart to `reports/mindmap-pass/2026-12-07-comparison.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.
Topic-selection priority: relevant organic-click growth; commercial value only breaks close ties.

Candidates (format=versus, segment=general):
1. NEW | APR vs APY | kw "apr vs apy" | slug apr-vs-apy
2. NEW | Tax credit vs tax deduction | kw "tax credit vs tax deduction" | slug tax-credit-vs-tax-deduction
3. PARTIAL | Marginal vs effective tax rate | kw "marginal vs effective tax rate" | slug marginal-vs-effective-tax-rate (covered in passing in guides.ts)
4. NEW | RSU vs stock options | kw "rsu vs stock options" | slug rsu-vs-stock-options
5. NEW | ISO vs NSO stock options | kw "iso vs nso" | slug iso-vs-nso-stock-options
6. NEW | Cashier's check vs money order | kw "cashier's check vs money order" | slug cashiers-check-vs-money-order
7. PARTIAL | Debt settlement vs bankruptcy | kw "debt settlement vs bankruptcy" | slug debt-settlement-vs-bankruptcy (passing in guides.ts, comparisons.ts)
8. NEW | Credit freeze vs fraud alert | kw "credit freeze vs fraud alert" | slug credit-freeze-vs-fraud-alert
9. PARTIAL | Mortgage pre-qualification vs pre-approval | kw "prequalification vs preapproval" | slug prequalification-vs-preapproval (guides.ts only)
10. NEW | Employee vs independent contractor | kw "employee vs independent contractor" | slug employee-vs-independent-contractor
11. NEW | Growth vs value investing | kw "growth vs value stocks" | slug growth-vs-value-stocks
12. NEW | ACH transfer vs wire transfer | kw "ach vs wire transfer" | slug ach-vs-wire-transfer
13. NEW | SEP IRA vs Roth IRA | kw "sep ira vs roth ira" | slug sep-ira-vs-roth-ira
14. NEW | Home equity loan vs cash-out refinance | kw "home equity loan vs cash out refinance" | slug home-equity-loan-vs-cash-out-refinance
15. NEW | Cosigner vs co-borrower | kw "cosigner vs co-borrower" | slug cosigner-vs-co-borrower
16. PARTIAL | Simple vs compound interest | kw "simple vs compound interest" | slug simple-vs-compound-interest (spokes-auto.ts passing)
Dropped/cached and DUPLICATE candidates excluded (see reports/comparison-content-creator/cache.json).

```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/coverage-lookup.txt`
```
coverage_lookup: 16 candidate(s) vs 951 repo pages / 982 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1479 past-chart lines

### /compare/apr-vs-apy/  — row - · create new content
keyword: apr vs apy
reader question (new page intent): What is the difference between APR and APY
lookup terms: apr apy   format cues: vs

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /apr-calculator  [in sitemap · (sitemap only) · title fetched live · topic match 0.5 on apr]
    title: APR Calculator: Find the True Cost of a Loan With Fees
    desc:  Calculate the true APR on a loan with fees. A $10,000 loan at 6% with a $300 fee has an 8.06% APR. Solve for the rate from a monthly payment.
- /guides/payday-loan-calculator-explained  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: Payday Loan Calculator Math for the True APR and Fees
    desc:  Calculate the true APR on a payday loan. See how a $15 fee becomes a 391% APR, how rollovers compound borrowing costs, and compare cheaper alternatives.
- /guides/axos-bank-review  [in sitemap · src/data/guides.ts · topic match 0.5 on apy]
    title: Axos Bank Review 2026: High APYs and No Monthly Fees
    desc:  Our Axos Bank review breaks down the Summit Savings APY, Axos Checking fees, FDIC insurance limits, and who should bank somewhere with a branch instead.
- /guides/good-apr-for-credit-card  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: What Counts as a Good APR for a Credit Card in 2026?
    desc:  What's a good APR for a credit card? See the current average APR, how issuers set your rate, the different APR types, and how to qualify for a lower one.
- /investing/high-yield-savings-calculator  [in sitemap · src/data/spokes-investing.ts · topic match 0.5 on apy]
    title: High Yield Savings (HYSA) Calculator: APY Earnings
    desc:  Use this high yield savings calculator to see how much your money earns over time at a given APY, with monthly deposits and compounding.
- /guides/credit-score-for-0-apr-credit-card  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: What Credit Score Do You Need for a 0% APR Card?
    desc:  0% intro APR cards generally need good-to-excellent credit, but income matters too. See the score range to expect and the deferred-interest trap to avoid.
- /guides/0-percent-apr-car-loan-explained  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: When 0% APR Isn't the Best Car Loan Deal
    desc:  How 0% APR car financing works, why it usually requires top-tier credit, and the worked math on when a cash rebate beats it instead.
- /guides/is-splash-financial-a-good-personal-loan-lender  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: Is Splash Financial a Good Personal Loan Lender? APR & Fees
    desc:  Splash Financial personal loans explained: the real 8.99%-35.99% APR range, the 0%-15% origination fee, the 680 credit score guideline, and cheaper picks.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-23-xtrends.md [table] | Lens 1 direct intent + news-driven (brief bullet 2). Autocomplete (estimate, NOT measured): 'credit card interest cap trump', 'credit card interest cap when does it start' (31 completions). lookup: EXACT SLUG /credit-c
- 2026-11-25-autocomplete.md [table] | lens 1/2: 'debt payoff calculator' cluste
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "apr vs apy",
   "volume": 4400,
   "volume_low": 4400,
   "volume_high": 4400,
   "kd": "28",
   "cpc": "2.53",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "tax credit vs tax deduction",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "47",
   "cpc": "0.68",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 6,
    "corroborates": true
   }
  },
  {
   "keyword": "marginal vs effective tax rate",
   "volume": 1900,
   "volume_low": 1900,
   "volume_high": 1900,
   "kd": "31",
   "cpc": "0.43",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "rsu vs stock options",
   "volume": 1600,
   "volume_low": 1600,
   "volume_high": 1600,
   "kd": "8",
   "cpc": "0.16",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "iso vs nso",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "10",
   "cpc": "0.51",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "cashier's check vs money order",
   "volume": 8100,
   "volume_low": 8100,
   "volume_high": 8100,
   "kd": "36",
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
   "keyword": "credit freeze vs fraud alert",
   "volume": 480,
   "volume_low": 480,
   "volume_high": 480,
   "kd": "31",
   "cpc": "2.86",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "prequalification vs preapproval",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "58",
   "cpc": "2.92",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "growth vs value stocks",
   "volume": 1000,
   "volume_low": 1000,
   "volume_high": 1000,
   "kd": "46",
   "cpc": "0.76",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "ach vs wire transfer",
   "volume": 4400,
   "volume_low": 4400,
   "volume_high": 4400,
   "kd": "27",
   "cpc": "4.48",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "sep ira vs roth ira",
   "volume": 1000,
   "volume_low": 1000,
   "volume_high": 1000,
   "kd": "10",
   "cpc": "1.86",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "home equity loan vs cash out refinance",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "47",
   "cpc": "7.61",
   "source": "semrush",
   "confidence": "high",
   "
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-p936.txt`
```
URL: https://www.irs.gov/publications/p936
Final: 200 https://www.irs.gov/publications/p936
Retrieved: 2026-12-07T08:08:53.024702Z

 
 Publication 936 (2025), Home Mortgage Interest Deduction | Internal Revenue Service 
 Skip to main content
 Official websites use .gov 
 A .gov website belongs to an official government organization in the United States. 
 Secure .gov websites use HTTPS 
 A lock 
 ( )
 or https:// means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.
 Search IRS tasks, forms, and answers
 Suggestions
 English
 Español 中文 (简体) 中文 (繁體) 한국어 Русский Tiếng Việt Kreyòl ayisyen 
 File 
 Overview INFORMATION FOR… Individuals Business and self-employed Charities and nonprofits International filers Retirement Governments and tax-exempt bonds Indian Tribal Governments FILING FOR INDIVIDUALS How to file When to file Where to file Update your information POPULAR Tax record (transcript) Apply for an Employer ID Number (EIN) Amend return Identity Protection PIN (IP PIN) 
 Pay 
 Overview PAY BY Bank Account (Direct Pay) Payment Plan (Installment Agreement) Electronic Federal Tax Payment System (EFTPS) POPULAR Your Online Account Tax Withholding Estimator Estimated Taxes Penalties 
 Refunds 
 Overview About refunds Direct deposit Reduced refunds Where’s my amended return? 
 Credits & Deductions 
 Overview INFORMATION FOR... Individuals Businesses & Self-Employed POPULAR Earned Income Credit (EITC) Child Tax Credit Clean Energy and Vehicle Credits Standard Deduction Retirement Plans 
 Forms 
 Overview POPULAR FORMS & INSTRUCTIONS Form 1040 Form 1040 Instructions Form W-9 Form 4506-T Form W-4 Form 941 Form W-2 Form 9465 POPULAR FOR TAX PROS Form 1040-X Form 2848 Form W-7 Circular 230 
 Report Fraud 
 Overview Tax fraud and scams Identity theft Fake IRS email or message Tax return preparer misconduct Help for tax professionals 
 Search 
 Include Historical Content 
 - Any - No 
 Include Historical Content 
 - Any - No 
 Search 
 Publication 936 - Introductory Material 
 Reminders 
 Introduction 
 Comments and suggestions. 
 Getting answers to your tax questions. 
 Getting tax forms, instructions, and publications. 
 Ordering tax forms, instructions, and publications. 
 Useful Items - You may want to see: 
 Publication 936 - Main Contents 
 Part I. Home Mortgage Interest 
 Fully deductible interest. 
 Secured Debt 
 Debt not secured by home. 
 Wraparound mortgage. 
 Choice to treat the debt as not secured by your home. 
 Cooperative apartment owner. 
 Qualified Home 
 Main home. 
 Second home. 
 Second home not rented out. 
 Second home rented out. 
 More than one second home. 
 Divided use of your home. 
 Renting out part of home. 
 Office in home. 
 Home under construction. 
 Home destroyed. 
 Time-sharing arrangements. 
 Rental of time-share. 
 Married taxpayers. 
 Separate returns. 
 Special Situations 
 Late payment charge on mortgage payment. 
 Mortgage prepayment penalty. 
 Sale of home. 
 Prepaid interest. 
 Mortgage interest credit. 
 Ministers' and military housing allowance. 
 Mortgage assistance payments under section 235 of the National Housing Act. 
 No other effect on taxes. 
 Homeowner Assistance Fund. 
 Divorced or separated individuals. 
 Redeemable ground rents. 
 Nonredeemable ground rents. 
 Reverse mortgages. 
 Rental payments. 
 Mortgage proceeds invested in tax-exempt securities. 
 Refunds of interest. 
 SBA disaster home loans. 
 Points 
 General Rule 
 Dedu
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/serp/10.json`
```
{
 "keyword": "home equity loan vs cash out refinance",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [],
 "featured_snippet": null,
 "top10_domains": [
  "www.banks.com",
  "www.truehold.com",
  "skydanequity.com",
  "point.com",
  "www.mutualmortgage.com",
  "www.lanternrates.com",
  "www.mortgage.com",
  "www.matchfinancial.com",
  "myperfectmortgage.com"
 ],
 "major_domains": [],
 "forum_domains": [],
 "serp_feature_mix": {
  "ai_overview": 1,
  "organic": 9,
  "people_also_ask": 1
 },
 "paa": [
  "What is a cash-out refinance mortgage loan?",
  "How much a month is a $100,000 home equity loan?",
  "Can a construction loan be refinanced?",
  "Which is better, refinance or equity?",
  "What does Dave Ramsey say about cash-out refinance?",
  "How is a $50,000 home equity loan different from a $50,000 home equity line of credit?"
 ],
 "related_searches": [],
 "recommended_shape": "standard article/guide is viable",
 "evidence": "AI Overview present",
 "se_results_count": 90
}

```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-using-home-equity-guide.txt`
```
URL: https://files.consumerfinance.gov/f/documents/cfpb_jith-using-home-equity-guide.pdf
Final: pdf https://files.consumerfinance.gov/f/documents/cfpb_jith-using-home-equity-guide.pdf
Retrieved: 2026-12-07T09:56:57.221988+00:00

OLDER AMERICANS HOUSING GUIDE



Using home equity to
meet financial needs




         Consumer Financial
         Protection Bureau
Using your home equity to
meet your financial needs

Having financial security as you age is important.
Owning a home is most people’s greatest asset
and can be a resource for you and your family.
This guide describes how you might be able to
use your home equity should the need arise—
and also the potential risks involved.


     Your home equity is equal to the value of your home minus the total
    amount of existing mortgages on your property.

      How much home equity do you have?
       The amount your property The total of all mortgages
           is currently worth        on the property                          Your home equity


             $                                  $                               $




    This guide provides general consumer information. It is not legal advice or regulatory guidance. For
    information on how to obtain legal help, please see the “Where to go for help” section of this guide.
    This guide also includes links or references to third-party resources or content. The Bureau does not
    endorse the third-party or guarantee the accuracy of this third-party information. There may be other
    resources that also serve your needs.




3    USING HOME EQUITY TO MEET FINANCIAL NEEDS
Using your home equity:
benefits and risks
By taking out a loan that uses your property as collateral, you
might be able to convert your equity into money that you can use
to provide additional monthly funds for living expenses, pay for
repairs to your home, fund home improvements (including those
that may help you stay in your home as you age), pay for caregiving
expenses, or for other purposes.

While using your home equity can have benefits, keep in mind
that by doing so you are taking out a loan that must be repaid.
Because you use your home as collateral for this loan, if you fail
to make payments or meet other loan requirements, you could
be at risk of losing your home through foreclosure. Other things
to consider:

§ Be careful about borrowing more money than you need,
  because you are responsible for paying the money back plus
  interest and fees.

§ Taking out a new loan could affect your credit score, since it is
  another debt that you owe.

§ Loans generally have upfront costs you must pay, which reduce
  the amount of equity you can use.

§ Watch out for scams. Avoid any companies that ask for big
  fees up-front or that make unrealistic promises. Also beware
  of home repair scams where contractors approach you (often
  knocking on your door) about taking out a loan to pay for
  repairs. It’s important to shop around.




                                  USING HOME EQUITY TO MEET FINANCIAL NEEDS   4
Ways to convert home equity into money
In this section you’ll see general descriptions of four types of loans you
might be able to use to access the equity in your home.

              Who is            How can you         Do you make monthly          What happens to
              generally         receive the         payments?                    your loan balance
              eligible to       money?                                           over time?
              apply for
              this loan?

Cash-out      A homeowner       All at once when    Yes. You have a new          Your loan balance
refinance     who has           you take out        mortgage that includes       decreases as you
              equity in         the loan.           the amount borrowed          make monthly
              their home                            (and fees) from the cash     payments.
              and who has                           out refinance, which
              an existing                           includes the money
              mortgage.                             used to pay off your
                                                    previous mortgage.

Home          A homeowner       All at once when    Yes. This is a separate      Your loan balance
equity loan   who has           you take out        loan from your               decreases as you
              equity in their   the loan.           mortgage, so y
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-similar-to-heloc.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/what-other-types-of-loans-are-similar-to-a-heloc-en-253/
Final: 200 https://www.consumerfinance.gov/ask-cfpb/what-other-types-of-loans-are-similar-to-a-heloc-en-253/
Retrieved: 2026-12-07T09:56:56.736078+00:00

What other types of loans are similar to a HELOC? | Consumer Financial Protection Bureau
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
Mortgages
last reviewed: JUN 27, 2024
What other types of loans are similar to a HELOC?
Depending on your financial situation and needs, you may be able to get other loan products that cost less or involve less risk than a Home Equity Line of Credit (HELOC).
A
HELOC is a line of credit
that allows you to borrow against the equity of your home, but if you’re considering this as an option, be aware that it comes with some risks and
fees
.
There might be a number of other lines of credit or lending options, however, that can be less risky or costly:
Second mortgage or home equity loan:
Like a HELOC, a
home equity loan
lets you borrower against the equity in your home. You typically borrow all the money up front and then repay it in regular monthly payments. Repayment is often required when you sell your home.
Cash-out refinance:
With a cash out refinance, you replace your existing mortgage with a bigger mortgage and take the difference in cash. Often, you have to pay closing costs. Carefully consider the interest rate, especially if it is higher than the interest rate on your current mortgage. Depending on the terms a cash out refinance may be more or less expensive than a HELOC.
Personal line of credit:
A
personal line of credit
lets you borrow based on your credit, instead of using your home as collateral. Credit limits may be lower and interest rates may be higher than HELOCs or other options that use your home as collateral.
Credit card:
Credit cards
let you borrow up to your credit limit. Some credit card promotions allow you to pay a lower interest rate for certain number of months. But regular credit card interest rates are typically higher than for options that use your home as collateral.
Download our booklet to help you understand how HELOCs work, as well as how to shop around and watch out for pitfalls
If you want more guidance, a U.S. Department of Housing and Urban Development (HUD)-approved housing counseling agency can help you identify and evaluate the available alternatives. To find an approved agency, visit
HUD’s website
or call
(800) 569-4287
.
Don't see what you're looking for?
Browse related questions
If I can’t pay my mortgage loan, what are my options?
I talked to someone who promised I could stay in my home if I paid him or her to help me. Is that true?
What is a home equity line of credit (HELOC)?
Learn more about
mortgages
Search for your question
Search
Searches are limited to 75
characters.
Page last modified
Ju
```


## WRITER ADDENDUM (batch-4, authoritative)

STRUCTURE (mandatory, in this order, as `sections` entries; keep `verdict` as the 'Our Takeaway' field): (1) Quick Answer: direct answer first sentence, then 2 short paragraphs. (2) 'Three Scenarios Compared' IMMEDIATELY after Quick Answer: 180 to 240 words of prose (excluding the table) starting 'In our internal analysis, we modeled three scenarios using [linked sources] and saved the script and output (see our [methodology page](/methodology/))', then list EVERY input and assumption behind the numbers, then a GFM pipe table, then a short paragraph reading the table, then 'When to walk away (counterexample): ...' WITH dollar figures from output.json, all in that same section. (3) Side-by-side detail sections and a 'Who This Comparison Is Not For' section with at least 3 sentences. (4) 'What Would Change Our Answer' section with a DIFFERENT flip condition than the counterexample. (5) FAQ answered ONLY from the facts below, each leading with the direct answer. Prose MUST total 1,700+ words (floor 1,500). Expand every acronym on first use (Annual Percentage Rate (APR), home equity line of credit (HELOC), Consumer Financial Protection Bureau (CFPB), Internal Revenue Service (IRS)) and link every first-mentioned primary source as a markdown link. Title 50 to 60 characters. `verdict` = 'Our Takeaway': 2 to 3 sentences naming it as internal modeling and ending on ONE concrete next action sentence containing the page keyword. No 'Bottom Line' or Conclusion section. FORBIDDEN: 'ask your bank' or 'check with your bank' answers in cells or FAQs (write 'Varies by lender (not published)' only for truly unpublished facts), 'we have no sourced', 'generally better' or 'always' without the condition stated, meta-narration ('this guide covers', 'this breakdown'), filler openers, double punctuation, em-dashes, semicolons, the word 'honest', invented current market rates. Second person 'you'. No client mentions. Ignore the irrelevant merchant-margin JSON and client records above. The Publisher's Take (reviewerNote) is exactly 2 sentences, cites modeled figures with their condition, and names a concrete friction point or who should walk away; no rule stated without its condition.

CLOSED NUMBERS (output.json; EVERY rate, fee and term is an illustrative assumption, never an offer or current market rate; say so beside the table). Existing first mortgage: $200,000 balance at 3.5% with 25 years left (payment $1,001.25). Need $50,000. Path A: keep the first mortgage and add a $50,000 home equity loan at 8.5% for 10 years (payment $619.93, total monthly $1,621.18 for 10 years, then $1,001.25); interest paid over 25 years $124,765.56; balance left at year 25 $0; closing costs not modeled (0). Path B: cash-out refinance to $250,000 at 6.5% for 30 years (payment $1,580.17); interest paid over 25 years $304,811.42; closing costs 2% = $5,000; balance still owed at year 25 $80,760.41. Path C: same refinance at 4.5% (payment $1,266.71); interest over 25 years $197,959.70; closing $5,000; balance still owed $67,945.72. Break-even refinance rate on interest plus closing costs over 25 years: about 2.89%. Counterexample: at 4.5% the monthly payment falls by $354.47 versus Path A's $1,621.18 total, but you pay $73,194.14 more interest over 25 years (197,959.70 minus 124,765.56) plus $5,000 of closing costs, and still owe $67,945.72. P1 hook (from script output): On a $200,000 mortgage at an assumed 3.5% with 25 years left, borrowing $50,000 as a home equity loan costs $124,765.56 of interest over 25 years, versus $304,811.42 for a cash-out refinance at an assumed 6.5%.
SOURCE FACTS (only these): [CFPB, Using home equity to meet financial needs](https://files.consumerfinance.gov/f/documents/cfpb_jith-using-home-equity-guide.pdf): a cash-out refinance means taking a larger mortgage against your home, using some to pay off your current mortgage and taking the rest in cash; it may extend the time to pay off the mortgage and your payment may increase since you replace the current mortgage with a larger loan; your new rate and terms change; cash-out refinances are usually paid back over 30 years, so payments may be smaller than a 15-year term but you pay for longer and the balance falls more slowly; a home equity loan is a new mortgage using your home as collateral, a second mortgage with a second, separate monthly payment if you have a mortgage; it usually has a fixed rate so payments do not change; home equity loans are usually repaid over a shorter period than 30-year mortgages and cash-out refinances, so payments are probably larger than for a longer loan; HELOCs are open-ended with a draw period, usually ten years, and often adjustable rates; because your home is collateral, if you fail to make payments you could be at risk of losing your home through foreclosure; be careful borrowing more than you need; a new loan could affect your credit score; loans generally have upfront costs that reduce the equity you can use; watch for scams with big upfront fees. [CFPB, What other types of loans are similar to a HELOC?](https://www.consumerfinance.gov/ask-cfpb/what-other-types-of-loans-are-similar-to-a-heloc-en-253/): a second mortgage or home equity loan lets you borrow against equity, you borrow all the money up front and repay in regular monthly payments, repayment is often required when you sell your home; with a cash-out refinance you replace your mortgage with a bigger one and take the difference in cash, often you pay closing costs, consider the interest rate carefully especially if higher than your current mortgage rate, and it may be more or less expensive than a HELOC; a HUD-approved housing counseling agency can help. [IRS Publication 936](https://www.irs.gov/publications/p936): interest on home equity loans and lines of credit is deductible only if the borrowed funds are used to buy, build or substantially improve the home that secures the loan; you must itemize on Schedule A; you can deduct home mortgage interest on the first $750,000 ($375,000 if married filing separately) of indebtedness, with higher limits for debt incurred before December 16, 2017. No other tax facts.
LINKS (markdown, in body): [home equity loan calculator](/home-equity-loan-calculator/) and [refinance calculator](/mortgage/refinance-calculator/) near the table; [HELOC calculator guide](/guides/heloc-calculator-explained/); [home equity loan vs personal loan](/compare/home-equity-loan-vs-personal-loan/); [HELOC vs home equity loan](/compare/heloc-vs-home-equity-loan/); [cash-out refinance vs HELOC](/compare/cash-out-refinance-vs-heloc/). calculatorLinks: the home equity loan calculator and the refinance calculator. relatedComparisons: ["heloc-vs-home-equity-loan","cash-out-refinance-vs-heloc"].
FAQ (6, sentence case): What is a cash-out refinance mortgage loan?; How much a month is a $100,000 home equity loan? (do not invent a payment: give the modeled $50,000 payment of $619.93 at the assumed 8.5% for 10 years and explain the payment depends on rate and term; you may state the formula); Which is better, refinance or equity? (conditional with break-even); Is home equity loan interest tax deductible? (Pub 936 only); What are the risks of borrowing against your home? (CFPB only); How is a home equity loan different from a HELOC? (CFPB facts). Skip construction loan and Dave Ramsey questions.
