# Approved Page Assignment: `/compare/iso-vs-nso-stock-options/` (`iso-vs-nso-stock-options`)
- **Action ID:** `A5` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** ISO vs NSO Stock Options: Tax Treatment Compared
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the difference between ISO and NSO stock options? [PAA 4/6 on-topic; ac corroborated]
- **Working Answer (Col 11):** ISOs get no regular tax at exercise (but possible AMT) and capital gains if holding periods are met; NSOs create ordinary wage income on the spread at exercise. Shape: pick with boundary.
- **Answer Placement (Col 12):** section 1: opening answer to the reader question

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1/3 comparison: 'iso vs nso' 1300/mo KD 10 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present.
- **Keyword Evidence:** "Primary 'iso vs nso' volume 1300/mo, KD 10; provider SEMRUSH (volume and KD), US database, checked 2026-12-07; Google Autocomplete corroborated live; file reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json."
- **Why New Page / Angle:** coverage_lookup (saved in research/coverage-lookup.txt) and slug scan of src/data found no dedicated page for this pairing at /compare/iso-vs-nso-stock-options/; existing pages cover it in passing or are neighboring decisions (see inbound links). Recent commits name no page for this topic. Duplicate decision: KEEP, net-new.
- **Intent-Based Our Takeaway:** "ISOs reward patience and cost AMT risk; NSOs are simpler but taxed sooner; seek a CPA before exercising a large grant."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/iso-vs-nso-stock-options/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/real-estate/capital-gains-calculator",
    "title": "Rental Property Capital Gains Calculator",
    "placementInstruction": "Link and call out `/real-estate/capital-gains-calculator` (Rental Property Capital Gains Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/real-estate/rental-income-tax-calculator",
    "title": "Rental Income Tax Calculator",
    "placementInstruction": "Link and call out `/real-estate/rental-income-tax-calculator` (Rental Income Tax Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/self-employment-tax/1099-tax-calculator",
    "title": "1099 Tax Calculator: Self-Employment and Income Tax",
    "placementInstruction": "Link and call out `/self-employment-tax/1099-tax-calculator` (1099 Tax Calculator: Self-Employment and Income Tax) prominently near your top-half scenario table so readers can test their own numbers."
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

## Mandatory 5-Signal Internal Proof Precheck Contract (Enforced on Round-1 `precheck-drafts`)
1. **Paragraph-1 Concrete Numeric Hook WITH Unit (`P1_CONCRETE_NUMBER_RE`):** `introText[0]` (and BOTH `summary` <= 160 chars AND the opening `<p>` of `body_html` when splicing `data/explainers/<slug>.json`) MUST include at least one concrete verified number + unit (`$`, `%`, `days`, `months`, `years`, `hours`, `GB`, `tok/s`, `4B/8B parameter`, etc.; bare statute citations like `10 U.S.C. 2890`, bare unitless scores, and calendar years `19xx`/`20xx` do NOT count).
2. **Top-Half (`<= 45%` offset, `< 40%` target) `>= 160` Word (`180–240` target; `>= 180` on `/companies/*`) 3-Scenario Comparison Model:** Place a 3-scenario internal cost, workload, specification, procurement, or travel-advisory model + structured `table` in Section 1, 2, or 3 grounded 100% in verified primary `SOURCE` facts (zero fabricated hands-on tests).
3. **Explicit Walk-Away Counterexample (`COUNTEREXAMPLE_RE`):** Include `"When to walk away (counterexample): Walk away if..."` / `"Skip <option> if/when..."` / `"when not to use"` / `"what would change our answer"` inside the top-half scenario breakdown.
4. **Matched Site Calculator Link & Wired *Publisher's Take*:** Link any matched site calculator prominently near the scenario table, and on non-medical sites include + register a fresh 2-sentence (`>= 18` words) *Publisher's Take* (`register-reviewer-note`).
5. **Forbidden Loopholes & Excuses:** NEVER emit standalone generic company/doc-reading taglines (`tagline-only-proof`) and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, `"nothing to calculate"`, or `"records dated, sourced facts about one entity"` on guides, explainers, `/companies/*` profiles, or `/countries/*` safety guides.

## Approved Section Outline
1. **Quick Answer** — Answer the reader question with the P1 number and unit
2. **ISO vs NSO Stock Options Side by Side** — Structured comparison table of the decisive dimensions
3. **Three Scenarios Compared** — 180-240 word modeled 3-scenario block, top half, with table
4. **When to Walk Away** — Explicit walk-away counterexample and what would change our answer
5. **Our Takeaway** — Intent-based conclusion naming who it fits
6. **FAQ** — Remaining on-topic PAA questions verbatim

## Approved Internal Outbound Links
- {"source": "/compare/iso-vs-nso-stock-options/", "target": "/stock-capital-gains-tax-calculator/", "section": "Sale step", "anchor": "stock capital gains tax calculator", "purpose": "Matched calculator", "inspection": {"path": "src/data/calculators.ts", "sha256": "9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a"}}
- {"source": "/compare/iso-vs-nso-stock-options/", "target": "/guides/2026-tax-brackets/", "section": "Bracket cost", "anchor": "2026 tax brackets", "purpose": "Bracket cost of exercise", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}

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
  "route": "/compare/iso-vs-nso-stock-options/",
  "readerQuestion": "What is the difference between ISO and NSO stock options? [PAA 4/6 on-topic; ac corroborated]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/approval-manifest.json",
      "sha256": "3a10f09ffc6122c85cb218f9cd59014766585e759a294aacb7e99d086342de5e"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/chart-review.json",
      "sha256": "0bf4bd233ae7cbda9ee57380874cb79524b6d0f577a929384c5acdec55d56925"
    },
    "actionId": "A5"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer in section 1, table and 3-scenario model above the 40% mark",
    "reason": "Reader needs a decision between two defined options; a finite scenario table decides it faster than a widget",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Finite tax-treatment cases fit a table"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no changing sequence to explain"
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers cannot see how much ordinary income the same $30,000 spread creates under each option type or how the holding period and AMT change the result.",
  "finding": "Exercising 1,000 options at a $10 strike when shares trade at $40 creates a $30,000 spread. An NSO makes that $30,000 wage income at exercise ($6,600 of ordinary tax at 22%, $7,200 at 24%). An ISO creates no regular income at exercise but a $30,000 alternative minimum tax adjustment, and a qualifying sale makes the whole gain capital gain. A disqualifying ISO sale turns the same $30,000 into wages.",
  "conditions": "Illustrative strike, exercise price $40 and sale at $55; ordinary rates 22% and 24% shown for comparison only; federal only; capital gains tax and AMT tax not computed; holding period is the later of 1 year after transfer to you or 2 years after grant (IRS Pub. 525).",
  "whatWouldChange": "Selling in the exercise year removes the AMT adjustment; a sale before the holding period ends turns ISO spread into wages; a stock price below the exercise-date value changes the ordinary income amount.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/iso-vs-nso-stock-options/cases.json",
    "sha256": "04e7091850b21fd704dd93d1b0cbd7bfdeaba93f3f8c3552ee3f72a6a4e4c372"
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
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-stock-options.txt",
      "sha256": "026bec040182e8b76eac60153b0abdc34e4997ce2be9215140f0eeffbed2b0cb"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-p525.txt",
      "sha256": "a5d714e3df0bd96683c345d2a87f35ab58fd0f6dc3f8a11e6c366afc8e4107cf"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/serp/5.json",
      "sha256": "8085b52b1d4a83add2aa9681cdf344720658c3e12c987c95f0fb71d7f352f377"
    }
  ],
  "method": "Spread = (FMV at exercise - strike) x units; NSO wages = spread; ISO qualifying sale = no ordinary income, capital gain on (sale - strike); ISO disqualifying sale = spread as ordinary income, remainder capital gain.",
  "units": "USD; shares; percent",
  "limitations": "Does not compute AMT or capital gains tax; ignores the $100,000 ISO limit, state tax and employer plan terms.",
  "counterexample": "Selling ISO shares before the holding period ends turns the $30,000 spread into wages, taxed the same as an NSO.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-comparison-run/evidence/iso-vs-nso-stock-options/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/iso-vs-nso-stock-options/model.py",
      "sha256": "c5bffa1da2640d97e5da143b4b1e050dccc35aca5c28dad3fed570dac9fc1bb3"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-stock-options.txt",
        "sha256": "026bec040182e8b76eac60153b0abdc34e4997ce2be9215140f0eeffbed2b0cb"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-p525.txt",
        "sha256": "a5d714e3df0bd96683c345d2a87f35ab58fd0f6dc3f8a11e6c366afc8e4107cf"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/iso-vs-nso-stock-options/output.json",
      "sha256": "a0ba41bd9b7ae6f35adf88ef3ff78530b32ea7fae8b770c27a1a3dfc8e899691"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Does not compute AMT or capital gains tax; ignores the $100,000 ISO limit, state tax and employer plan terms.",
    "publicMethod": "In our internal analysis, we modeled three scenarios from the cited sources using a saved deterministic script; inputs and assumptions are listed beside the table.",
    "placement": "Top-half section Three Scenarios Compared, repeated in Our Takeaway"
  },
  "takeaway": "ISOs reward patience and cost AMT risk; NSOs are simpler but taxed sooner; seek a CPA before exercising a large grant.",
  "exclusions": "No TESTED label or testing claim; finance topics excluded from section G; no individualized advice.",
  "unknowns": "Employer plan terms, future prices, bank fees.",
  "selectedMedium": "text + comparison table"
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "assumptions": {
    "units": 1000,
    "strike_usd": 10.0,
    "fmv_at_exercise_usd": 40.0,
    "later_sale_price_usd": 55.0,
    "ordinary_rates_pct": [
      22,
      24
    ],
    "note": "Illustrative. Ordinary income taxed at 22% or 24% for comparison only; capital gains tax not computed; AMT adjustment shown but AMT tax not computed; federal only."
  },
  "spread_at_exercise_usd": 30000.0,
  "scenario_nso_exercise_then_sell": {
    "wage_income_at_exercise_usd": 30000.0,
    "ordinary_tax_on_that_income": {
      "at_22pct_usd": 6600.0,
      "at_24pct_usd": 7200.0
    },
    "later_capital_gain_usd": 15000.0,
    "basis_after_wages_usd": 40.0
  },
  "scenario_iso_qualifying_sale": {
    "regular_tax_income_at_exercise_usd": 0,
    "ordinary_income_usd": 0,
    "capital_gain_usd": 45000.0,
    "ordinary_tax": {
      "at_22pct_usd": 0.0,
      "at_24pct_usd": 0.0
    },
    "amt_adjustment_at_exercise_usd": 30000.0,
    "holding_rule": "sell after the later of 1 year from transfer to you or 2 years from grant"
  },
  "scenario_iso_disqualifying_sale": {
    "ordinary_income_usd": 30000.0,
    "ordinary_tax_on_that_income": {
      "at_22pct_usd": 6600.0,
      "at_24pct_usd": 7200.0
    },
    "capital_gain_usd": 15000.0
  },
  "ordinary_income_avoided_by_qualifying_iso_usd": 30000.0,
  "ordinary_tax_avoided_by_qualifying_iso": {
    "at_22pct_usd": 6600.0,
    "at_24pct_usd": 7200.0
  }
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
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-stock-options.txt`
```
URL: https://www.irs.gov/taxtopics/tc427
Final: 200 https://www.irs.gov/taxtopics/tc427
Retrieved: 2026-12-07T08:07:10.617437Z

 
 Topic no. 427, Stock options | Internal Revenue Service 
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
 Topic no. 427, Stock options 
 English Español 中文 (繁體) 한국어 Русский Tiếng Việt 
 More In Help
 Interactive Tax Assistant 
 Tools 
 Report fraud 
 Tax scams 
 Identity theft 
 Notices and letters 
 Appeals 
 Frequently asked questions 
 Accessibility 
 Contact your local IRS office 
 Contact an international IRS office 
 Tax topics 
 If you receive an option to buy stock as payment for your services, you may have income when you receive the option, when you exercise the option, or when you dispose of the option or stock received when you exercise the option. There are two types of stock options: Options granted under an employee stock purchase plan or an incentive stock option (ISO) plan are statutory stock options . Stock options that are granted neither under an employee stock purchase plan nor an ISO plan are nonstatutory stock options . Refer to Publication 525, Taxable and Nontaxable Income for assistance in determining whether you've been granted a statutory or a nonstatutory stock option. Statutory stock options If your employer grants you a statutory stock option, you generally don't include any amount in your gross income when you receive or exercise the option. However, you may be subject to alternative minimum tax in the year you exercise an ISO. For more information, refer to the Instructions for Form 6251 . You have taxable income or deductible loss when you sell the stock you bought by exercising the option. You generally treat this amount as a capital gain or loss. However, i
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-p525.txt`
```
URL: https://www.irs.gov/publications/p525
Final: 200 https://www.irs.gov/publications/p525
Retrieved: 2026-12-07T08:07:29.394902Z

 
 Publication 525 (2025), Taxable and Nontaxable Income | Internal Revenue Service 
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
 Publication 525 - Introductory Material 
 Future Developments 
 What’s New 
 Reminders 
 Introduction 
 Constructively received income. 
 Assignment of income. 
 Advance payments. 
 Comments and suggestions. 
 Getting answers to your tax questions. 
 Getting tax forms, instructions, and publications. 
 Ordering tax forms, instructions, and publications. 
 Useful Items - You may want to see: 
 Publication 525 - Main Contents 
 Employee Compensation 
 Fair market value (FMV). 
 Childcare providers. 
 Babysitting. 
 Self-employment tax. 
 Bankruptcy. 
 Miscellaneous Compensation 
 Advance commissions and other earnings. 
 Allowances and reimbursements. 
 Back pay awards. 
 Bonuses and awards. 
 Employee achievement award. 
 Differential wage payments. 
 Government cost-of-living allowances. 
 Nonqualified deferred compensation plans. 
 Nonqualified deferred compensation plans of nonqualified entities. 
 Note received for services. 
 Severance pay. 
 Severance payments are subject to social security and Medicare taxes, income tax withholding, and FUTA tax. 
 Accrued leave payment. 
 Outplacement services. 
 Sick pay. 
 Social security and Medicare taxes paid by employer. 
 Stock appreciation rights. 
 Digital assets. 
 Fringe Benefits 
 Recipient of fringe benefit. 
 Provider of benefit. 
 Accounting period. 
 Form W-2. 
 Accident or Health Plan 
 Long-term care coverage. 
 Archer MSA contributions. 
 Health flexible spending arrangement (health FSA). 
 Health rei
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/serp/5.json`
```
{
 "keyword": "iso vs nso",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [],
 "featured_snippet": null,
 "top10_domains": [
  "franklinmadisonadvisors.com",
  "www.instagram.com",
  "www.wiztax.com",
  "westaway.com",
  "mystartuplawyer.com",
  "archerim.com",
  "www.mezzi.com"
 ],
 "major_domains": [],
 "forum_domains": [],
 "serp_feature_mix": {
  "ai_overview": 1,
  "discussions_and_forums": 1,
  "images": 1,
  "organic": 7,
  "people_also_ask": 1
 },
 "paa": [
  "Are ISO and NSO the same?",
  "What is an ISO grant?",
  "Are stock options taxed as ordinary income?",
  "Is ISO different from ESPP?",
  "Are NSO or ISO better?",
  "How to convert ISO to NSO?"
 ],
 "related_searches": [],
 "recommended_shape": "standard article/guide is viable",
 "evidence": "AI Overview present",
 "se_results_count": 95
}

```


## WRITER ADDENDUM (batch-2, authoritative)

STRUCTURE (mandatory, in this order, as `sections` entries; keep verdict as the 'Our Takeaway' field): (1) Quick Answer: direct answer first sentence, then 2 short paragraphs. (2) 'Three Scenarios Compared' placed IMMEDIATELY after Quick Answer: 180 to 240 words of prose (excluding the table) that start with 'In our internal analysis, we modeled three scenarios using [linked sources] and saved the script and output', list EVERY input and assumption used by the numbers, link [methodology page](/methodology/) right after 'saved the script', then a GFM pipe table of the three scenarios, then one 'When to walk away (counterexample): ...' paragraph inside the same section. (3) Side-by-side detail sections and a 'Who This Comparison Is Not For' section. (4) 'What Would Change Our Answer' section with a DIFFERENT flip condition than the counterexample. (5) FAQ answered ONLY from the facts below. Total prose MUST reach 1,700+ words (floor 1,500) of real substance, no padding. Expand every acronym on first use (Internal Revenue Service (IRS), alternative minimum tax (AMT), restricted stock unit (RSU), incentive stock option (ISO), nonqualified stock option (NSO), United States Postal Service (USPS), Consumer Financial Protection Bureau (CFPB), fair market value (FMV)) and link every first-mentioned primary source as a markdown link. Title 50 to 60 characters. The `verdict` field is 'Our Takeaway': 2-3 sentences naming it as internal modeling, ending on ONE concrete next action sentence containing the page keyword; do not add any other conclusion or 'Bottom Line' section. Do NOT write phrases like 'we have no sourced' anywhere. Use second person 'you'. No em-dashes, no semicolons. Ignore the irrelevant merchant-margin JSON and any client records; no client mention. The Publisher's Take (reviewerNote) must be exactly 2 sentences that cite modeled figures from output.json. Plain text FAQ answers lead with the direct answer.

CLOSED NUMBERS (output.json, 1,000 options, $10 strike, FMV $40 at exercise, later sale $55, ordinary rates 22% and 24% for comparison only, federal only): spread at exercise $30,000. NSO: $30,000 wage income at exercise, ordinary tax $6,600 at 22% or $7,200 at 24%; later gain from $40 to $55 is $15,000 capital gain; basis $40 per share after wages. ISO qualifying sale at $55: no ordinary income, $45,000 capital gain, AMT adjustment of $30,000 at exercise (AMT tax not computed). ISO disqualifying sale at $55: $30,000 ordinary income (tax $6,600 at 22%, $7,200 at 24%) plus $15,000 capital gain. Ordinary income avoided by a qualifying ISO sale: $30,000, worth $6,600 to $7,200 at those rates. P1 hook: Exercising 1,000 options at a $10 strike when shares trade at $40 creates a $30,000 spread, which is wages for an NSO and an AMT item for an ISO.
SOURCE FACTS (only these): [IRS Topic no. 427, Stock options](https://www.irs.gov/taxtopics/tc427): statutory options are ISO plans and employee stock purchase plans; generally no income at grant or exercise, but possible AMT in the year you exercise an ISO; taxable income or loss when you sell, generally capital gain or loss, but ordinary income if you do not meet holding period requirements; you receive Form 3921 after exercising an ISO; nonstatutory options without readily determinable fair market value: no taxable event at grant, and at exercise you include the stock's FMV less the amount paid. [IRS Publication 525](https://www.irs.gov/publications/p525): you must be an employee at all times from grant until 3 months before exercise (1 year if disabled for an ISO), and the option must be nontransferable except at death, or it is nonstatutory; AMT: treat ISO stock as if no special treatment applied, adjustment on Form 6251 line 2i equal to FMV minus option price once transferable or no longer subject to forfeiture, no adjustment if you dispose of the stock in the exercise year; holding period requirement: do not sell until the later of 1 year after the stock was transferred to you or 2 years after grant; if not satisfied, gain is ordinary income up to the amount FMV at exercise exceeded the option price, any excess is capital gain, a loss is a capital loss; example 7: ISO at $9, exercised at $14, rights transferable at $16 gives $700 adjustment on 100 shares. No other tax facts. Do not state a $100,000 ISO limit.
LINKS (markdown, in body): [stock capital gains tax calculator](/stock-capital-gains-tax-calculator/); [2026 tax brackets](/guides/2026-tax-brackets/); [ordinary income vs capital gains tax](/compare/ordinary-income-vs-capital-gains-tax/); [concentrated stock position risk](/guides/concentrated-stock-position-risk/); [RSU vs stock options](/compare/rsu-vs-stock-options/). calculatorLinks: the stock capital gains calculator. relatedComparisons: ["rsu-vs-stock-options","ordinary-income-vs-capital-gains-tax"].
FAQ (6, sentence case): Are ISO and NSO the same?; What is an ISO grant? (statutory option per Pub 525 employment and nontransferable rules); Are stock options taxed as ordinary income? (NSO at exercise yes; ISO only if holding period missed); Is ISO different from ESPP? (both statutory options per IRS; ESPP details limited to what Pub 525 headings state: option granted at a discount and holding period rules, do not invent discount percentages); Are NSO or ISO better? (direct answer with the $30,000 comparison and who it is not for); How to convert ISO to NSO? (an option that fails the employment or nontransferability tests is nonstatutory under Pub 525; do not describe a conversion procedure, tell reader to ask their plan administrator and tax professional).
