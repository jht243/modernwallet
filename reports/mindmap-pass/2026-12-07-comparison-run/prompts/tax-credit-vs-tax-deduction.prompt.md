# Approved Page Assignment: `/compare/tax-credit-vs-tax-deduction/` (`tax-credit-vs-tax-deduction`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** Tax Credit vs Tax Deduction: Which Saves More?
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the difference between a tax credit and a tax deduction, and which saves more? [PAA 3/6 definition + 3/6 amount; ac corroborated]
- **Working Answer (Col 11):** A credit cuts tax dollar for dollar; a deduction cuts taxable income, so it saves only your marginal rate times the amount. A $1,000 credit saves $1,000; a $1,000 deduction saves $120 at 12%, $220 at 22%, $240 at 24%. Shape: figure.
- **Answer Placement (Col 12):** section 1: opening answer to the reader question

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1/3 comparison: 'tax credit vs tax deduction' 1300/mo KD 47 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present.
- **Keyword Evidence:** "Primary 'tax credit vs tax deduction' volume 1300/mo, KD 47; provider SEMRUSH (volume and KD), US database, checked 2026-12-07; Google Autocomplete corroborated live; file reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json."
- **Why New Page / Angle:** coverage_lookup (saved in research/coverage-lookup.txt) and slug scan of src/data found no dedicated page for this pairing at /compare/tax-credit-vs-tax-deduction/; existing pages cover it in passing or are neighboring decisions (see inbound links). Recent commits name no page for this topic. Duplicate decision: KEEP, net-new.
- **Intent-Based Our Takeaway:** "A credit beats a deduction of equal size in every bracket below 100%, but credits are capped by eligibility, phase-outs and refundability, so compare the dollars saved, not the headline amount."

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
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Former U.S. Army Captain (Military Intelligence, 35D, 2009-2020): Horn of Africa political/economic/threat intelligence; trained 50+ Ugandan and 20+ Tanzanian military officers for Somalia and DRC deployments
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/tax-credit-vs-tax-deduction/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/freelance-rate/1099-vs-w2-calculator",
    "title": "1099 vs W-2: What Contract Rate Matches a Salary?",
    "placementInstruction": "Link and call out `/freelance-rate/1099-vs-w2-calculator` (1099 vs W-2: What Contract Rate Matches a Salary?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/real-estate/rental-income-tax-calculator",
    "title": "Rental Income Tax Calculator",
    "placementInstruction": "Link and call out `/real-estate/rental-income-tax-calculator` (Rental Income Tax Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/retirement/retirement-income-calculator",
    "title": "Retirement Income Calculator: How Long Will Your Savings Last?",
    "placementInstruction": "Link and call out `/retirement/retirement-income-calculator` (Retirement Income Calculator: How Long Will Your Savings Last?) prominently near your top-half scenario table so readers can test their own numbers."
  }
]
```

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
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
1. **Quick Answer** — Answer the reader question with the P1 number and unit
2. **Tax Credit vs Tax Deduction Side by Side** — Structured comparison table of the decisive dimensions
3. **Three Scenarios Compared** — 180-240 word modeled 3-scenario block, top half, with table
4. **When to Walk Away** — Explicit walk-away counterexample and what would change our answer
5. **Our Takeaway** — Intent-based conclusion naming who it fits
6. **FAQ** — Remaining on-topic PAA questions verbatim

## Approved Internal Outbound Links
- {"source": "/compare/tax-credit-vs-tax-deduction/", "target": "/guides/child-tax-credit-explained/", "section": "Credit example", "anchor": "2026 Child Tax Credit", "purpose": "Concrete credit example", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}
- {"source": "/compare/tax-credit-vs-tax-deduction/", "target": "/charitable-donation-tax-deduction-calculator/", "section": "Deduction example", "anchor": "charitable donation tax deduction calculator", "purpose": "Matched calculator", "inspection": {"path": "src/data/calculators.ts", "sha256": "9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a"}}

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
  "route": "/compare/tax-credit-vs-tax-deduction/",
  "readerQuestion": "What is the difference between a tax credit and a tax deduction, and which saves more? [PAA 3/6 definition + 3/6 amount; ac corroborated]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/approval-manifest.json",
      "sha256": "3a10f09ffc6122c85cb218f9cd59014766585e759a294aacb7e99d086342de5e"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/chart-review.json",
      "sha256": "0bf4bd233ae7cbda9ee57380874cb79524b6d0f577a929384c5acdec55d56925"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer in section 1, table and 3-scenario model above the 40% mark",
    "reason": "Reader needs a decision between two defined options; a finite scenario table decides it faster than a widget",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Finite bracket cases answered by a table; calculators for each deduction already exist"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no changing sequence to explain"
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers know both lower taxes but cannot tell how many dollars each saves for their bracket, or when a credit or deduction is worth nothing.",
  "finding": "A $1,000 credit cuts the tax bill by $1,000; a $1,000 deduction cuts it by the marginal rate times $1,000: $120 at 12%, $220 at 22%, $240 at 24% (2026 single filer). A nonrefundable credit is capped at tax owed, so a $1,000 credit against $400 of tax saves $400 unless the credit is refundable.",
  "conditions": "2026 single-filer brackets from Rev. Proc. 2025-32; federal income tax only; the deduction must reduce taxable income (itemized or above-the-line) and the credit must be one the reader qualifies for.",
  "whatWouldChange": "A larger credit phase-out, a refundable feature, or a deduction that is above-the-line versus itemized changes the dollars saved; at a 100% marginal rate deduction and credit would tie, which no bracket reaches.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/tax-credit-vs-tax-deduction/cases.json",
    "sha256": "6f741a65fcfa78fb6f85fd152b428cceaec03da9cf999b3c093f740fb6b1832f"
  },
  "caseDecisions": "Retrieved cases.json candidates reviewed: none has honest topical overlap with this consumer-finance rate/tax definition question (matches were incidental words); no client or operator record is used, and none is claimed.",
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
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-credits-deductions.txt",
      "sha256": "e262195a119d274e5520425278e719780e80c94dc252571432e4c03439e56fe8"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-2026-adjustments.txt",
      "sha256": "03429b448bd119358e986bc69a3b635a3db762b3f460af16f094c0f495554995"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-brackets.txt",
      "sha256": "887098308b432029aa0db88eaec8ad7f588151c66468afb696cf495548411167"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/serp/2.json",
      "sha256": "8c6b868e9f3a34bc2707426a54bc87b2e070e48c7d7c2a16ebb1316dc61e5615"
    }
  ],
  "method": "Federal tax computed from 2026 single brackets before and after a $1,000 reduction in taxable income; credit modeled as dollar-for-dollar reduction of tax, floored at zero when nonrefundable.",
  "units": "USD of federal income tax",
  "limitations": "Ignores phase-outs, state tax, AMT, FICA, filing status other than single, and credits with their own eligibility tests.",
  "counterexample": "With itemized deductions of $12,000 and a $16,100 standard deduction (2026 single), an extra $1,000 itemized deduction still saves $0 because the standard deduction wins; a $1,000 credit still saves $1,000 if you qualify.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-comparison-run/evidence/tax-credit-vs-tax-deduction/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/tax-credit-vs-tax-deduction/model.py",
      "sha256": "d341a60b9606003b8afcbe7b6faf369c38713b977e31c79f41ea71a952bb4b85"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-credits-deductions.txt",
        "sha256": "e262195a119d274e5520425278e719780e80c94dc252571432e4c03439e56fe8"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-2026-adjustments.txt",
        "sha256": "03429b448bd119358e986bc69a3b635a3db762b3f460af16f094c0f495554995"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-brackets.txt",
        "sha256": "887098308b432029aa0db88eaec8ad7f588151c66468afb696cf495548411167"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/tax-credit-vs-tax-deduction/output.json",
      "sha256": "adb31e9dc3f9cb4566fae7c34839081e523c66d4a183201363b9efb7e574af0c"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Ignores phase-outs, state tax, AMT, FICA, filing status other than single, and credits with their own eligibility tests.",
    "publicMethod": "In our internal analysis, we modeled three scenarios from the cited government sources using a saved deterministic script; inputs and assumptions are listed beside the table.",
    "placement": "Top-half section Three Scenarios Compared, with attribution repeated in Our Takeaway"
  },
  "takeaway": "A credit beats a deduction of equal size in every bracket below 100%, but credits are capped by eligibility, phase-outs and refundability, so compare the dollars saved, not the headline amount.",
  "exclusions": "No TESTED label or product-testing claim; finance topics are excluded from section G; no individualized advice.",
  "unknowns": "Future rate or bracket changes; reader's personal eligibility.",
  "selectedMedium": "text + comparison table"
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "assumptions": {
    "filer": "single",
    "tax_year": 2026,
    "amount_usd": 1000,
    "deduction_treated_as_reducing_taxable_income_when_itemized_or_above_the_line": true
  },
  "scenarios": {
    "12pct_bracket": {
      "taxable_income_before_usd": 31000,
      "tax_before_usd": 3472.0,
      "saved_by_1000_deduction_usd": 120.0,
      "saved_by_1000_credit_usd": 1000,
      "credit_minus_deduction_usd": 880.0
    },
    "22pct_bracket": {
      "taxable_income_before_usd": 81000,
      "tax_before_usd": 12532.0,
      "saved_by_1000_deduction_usd": 220.0,
      "saved_by_1000_credit_usd": 1000,
      "credit_minus_deduction_usd": 780.0
    },
    "24pct_bracket": {
      "taxable_income_before_usd": 151000,
      "tax_before_usd": 28838.0,
      "saved_by_1000_deduction_usd": 240.0,
      "saved_by_1000_credit_usd": 1000,
      "credit_minus_deduction_usd": 760.0
    }
  },
  "nonrefundable_cap": {
    "tax_owed_usd": 400,
    "credit_usd": 1000,
    "saved_if_nonrefundable_usd": 400,
    "saved_if_fully_refundable_usd": 1000
  },
  "standard_deduction_counterexample": {
    "standard_deduction_single_2026_usd": 16100,
    "itemized_total_usd": 12000,
    "extra_charity_usd": 1000,
    "itemized_after_extra_usd": 13000,
    "benefit_of_itemizing_usd": 0,
    "note": "itemized total stays below standard deduction, so a $1,000 itemized deduction saves $0"
  },
  "breakeven_rate_for_equal_savings_pct": 100.0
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
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-credits-deductions.txt`
```
URL: https://www.irs.gov/credits-deductions/individuals
Final: 200 https://www.irs.gov/credits-and-deductions-for-individuals
Retrieved: 2026-12-07T08:07:10.791647Z

 
 Credits and deductions for individuals | Internal Revenue Service 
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
 Credits and deductions for individuals 
 English Español 中文 (简体) 中文 (繁體) 한국어 Русский Tiếng Việt Kreyòl ayisyen 
 More In Credits & Deductions
 Family, dependents and students 
 Clean energy and vehicle credits and deductions 
 Individuals credits and deductions 
 Business credits and deductions 
 Body 
 In this series: How to file your taxes: step by step Check if you need to file Gather your documents Get credits and deductions File your return Get your refund Pay taxes on time Be ready to file taxes next year How they work You can claim credits and deductions when you file your tax return to lower your tax. Make sure you get all the credits and deductions you qualify for. If you have qualified dependents , you may be eligible for certain credits and deductions. Claim credits A credit is an amount you subtract from the tax you owe. This can lower your tax payment or increase your refund. Some credits are refundable — they can give you money back even if you don't owe any tax. To claim credits, answer questions in your tax filing software. If you file a paper return, you’ll need to complete a form and attach it. Here are credits you can claim: If you earn under a certain income level See if you qualify for the Earned Income Tax Credit . This is a refundable credit, so you can get back more than you pay in taxes. If you qualify, you can claim it even if you don’t normally file taxes or aren’t required to file. If you’re a parent or caretaker 
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-2026-adjustments.txt`
```
URL: https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill
Final: 200 https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill
Retrieved: 2026-12-07T08:11:00.784718Z

 
 IRS releases tax inflation adjustments for tax year 2026, including amendments from the One, Big, Beautiful Bill | Internal Revenue Service 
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
 IRS releases tax inflation adjustments for tax year 2026, including amendments from the One, Big, Beautiful Bill 
 Notice: Historical Content 
 This is an archival or historical document and may not reflect current law, policies or procedures. 
 More In News
 Working Families Tax Cuts 
 News releases 
 News releases for frequently asked questions 
 Tax relief in disaster situations 
 Topics in the news 
 Fact sheets 
 IRS statements and announcements 
 IRS Tax Tips 
 IRS guidance 
 Media center 
 Tax articles to share 
 Posters to share 
 IR-2025-103, Oct. 9, 2025 
 WASHINGTON — The Internal Revenue Service today announced the tax year 2026 annual inflation adjustments for more than 60 tax provisions, including the tax rate schedules and other tax changes. Revenue Procedure 2025-32 PDF provides details about these annual adjustments. 
 Notable changes under the One, Big, Beautiful Bill 
 The tax year 2026 adjustments described below generally apply to tax returns filed in 2027. The tax items for tax year 2026 of greatest interest to most taxpayers include the following dollar amounts: 
 Standard Deduction. For tax year 2026, the standard deduction increases to $32,200 for married couples filing jointly. 
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-brackets.txt`
```
URL: https://www.irs.gov/filing/federal-income-tax-rates-and-brackets
Final: 200 https://www.irs.gov/filing/federal-income-tax-rates-and-brackets
Retrieved: 2026-12-07T08:07:29.361510Z

 
 Federal income tax rates and brackets | Internal Revenue Service 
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
 Federal income tax rates and brackets 
 English Español 中文 (简体) 中文 (繁體) 한국어 Русский Tiếng Việt Kreyòl ayisyen 
 More In File
 Individuals 
 Who should file 
 Steps to file your taxes 
 File your tax return 
 Get an extension 
 Amend return 
 Your information 
 Life events 
 Students 
 Employees 
 Parents 
 Military 
 Seniors and retirees 
 Businesses and self-employed 
 Charities and nonprofits 
 International taxpayers 
 Governmental liaisons 
 Federal, state and local governments 
 Indian tribal governments 
 Tax exempt bonds 
 Taxpayer identification numbers (TIN) 
 You pay tax as a percentage of your income in layers called tax brackets. As your income goes up, the tax rate on the next layer of income is higher. When your income jumps to a higher tax bracket, you don't pay the higher rate on your entire income. You pay the higher rate only on the part that's in the new tax bracket. 2025 tax rates for a single taxpayer For a single taxpayer, the rates are: Tax rate on taxable income from . . . up to . . . 10% $0 $11,925 12% $11,926 $48,475 22% $48,476 $103,350 24% $103,351 $197,300 32% $197,301 $250,525 35% $250,526 $626,350 37% $626,351 And up 2025 tax rates for other filers Find the current tax rates for other filing statuses. Married filing jointly or qualifying surviving spouse Tax rate on taxable income from . . . up to . . . 10% $0 $23,850 12% $23,851 $96,950 22% $96,951 $206,700 24% $206,701 $394,600 32% $394,601
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/serp/2.json`
```
{
 "keyword": "tax credit vs tax deduction",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [
  "www.irs.gov",
  "taxpolicycenter.org",
  "www.nerdwallet.com",
  "www.fidelity.com",
  "www.hrblock.com",
  "blog.turbotax.intuit.com"
 ],
 "featured_snippet": null,
 "top10_domains": [
  "trybeem.com",
  "molentax-com-669875.hostingersite.com",
  "www.harness.co",
  "www.facebook.com",
  "www.consumertaxreviews.org",
  "marcus.com"
 ],
 "major_domains": [],
 "forum_domains": [
  "www.facebook.com"
 ],
 "serp_feature_mix": {
  "ai_overview": 1,
  "discussions_and_forums": 1,
  "images": 1,
  "organic": 6,
  "people_also_ask": 1,
  "video": 1
 },
 "paa": [
  "How does the new $6000 tax deduction work?",
  "What does a $4,000 tax deduction mean?",
  "What are the tax credits and deductions for individuals in 2026?",
  "What are all the different types of tax credits available?",
  "What is the difference between a tax credit and a tax deduction?",
  "What is the most overlooked tax deduction?"
 ],
 "related_searches": [],
 "recommended_shape": "text page with a how-to / step structure \u2014 video results present",
 "evidence": "AI Overview present, cites www.irs.gov, taxpolicycenter.org, www.nerdwallet.com, www.fidelity.com",
 "se_results_count": 99
}

```


## WRITER ADDENDUM (batch-1, authoritative; overrides any irrelevant block above)
IGNORE the "Pre-Computed Practical Workload" merchant-margin JSON, off-topic calculator suggestions and any client/operator records above. No client experience is used. Do not mention clients.
CLOSED NUMBERS (output.json; 2026 single-filer brackets from IRS Rev. Proc. 2025-32 Table 3; federal income tax only): taxable income before the $1,000 reduction $31,000 (12% bracket): tax $3,472, a $1,000 deduction saves $120, a $1,000 credit saves $1,000 (credit beats deduction by $880); $81,000 (22%): tax $12,532, deduction saves $220, credit $1,000 (by $780); $151,000 (24%): tax $28,838, deduction saves $240, credit $1,000 (by $760). Nonrefundable cap: owe $400, $1,000 credit saves $400 unless refundable ($1,000). Standard-deduction counterexample: 2026 single standard deduction $16,100 (IRS); itemized $12,000 + extra $1,000 charity = $13,000, still below $16,100, so the extra $1,000 itemized deduction saves $0. Bracket rates 10% to $12,400, 12% to $50,400, 22% to $105,700, 24% to $201,775 (single). No bracket reaches 100%, so a credit of the same size always saves at least as much as a deduction for someone who qualifies and owes enough tax.
SOURCE FACTS (only these): IRS ('Credits and deductions for individuals'): you can claim credits and deductions when you file to lower your tax; a credit is an amount you subtract from the tax you owe; it can lower your payment or increase your refund; some credits are refundable and can give you money back even if you owe no tax. 2026 standard deduction $16,100 single, $32,200 married filing jointly (IRS 2026 inflation adjustments). 2026 adoption credit max $17,670, refundable portion $5,120. Link first mentions: [IRS credits and deductions](https://www.irs.gov/credits-and-deductions-for-individuals), [IRS 2026 inflation adjustments](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill), [Rev. Proc. 2025-32 tables](https://www.irs.gov/irb/2025-45_IRB). Do not state the Child Tax Credit amount (not in the fact list); you may mention it by name only.
REQUIRED LINKS in body markdown: [2026 Child Tax Credit](/guides/child-tax-credit-explained/) in the credit example; [charitable donation tax deduction calculator](/charitable-donation-tax-deduction-calculator/) in the deduction example; [tax bracket calculator](/tax-bracket-calculator/) near the table; also in calculatorLinks. Link [standard vs itemized deduction](/compare/standard-vs-itemized-deduction/) in the walk-away section. Attribution in the Three Scenarios section: "In our internal analysis, we modeled three scenarios using [IRS sources] and saved the script and output." Our Takeaway must say it is our internal modeling, not a test. P1 hook: a $1,000 tax credit lowers your bill by $1,000; a $1,000 deduction lowers it by $120 in the 12% bracket. FAQ (sentence case, six on-topic PAA): How does the new $6000 tax deduction work? (only say we have no sourced detail here beyond the 2026 standard deduction figures; do not invent the $6,000 senior deduction rules); What does a $4,000 tax deduction mean? (compute from the table: saves 12%/22%/24% of $4,000 = $480/$880/$960, simple multiplication); What are the tax credits and deductions for individuals in 2026? (point to IRS page and 2026 standard deduction and adoption credit figures only); What are all the different types of tax credits available? (refundable vs nonrefundable, IRS page; no invented list); What is the difference between a tax credit and a tax deduction?; What is the most overlooked tax deduction? (say we cannot source a ranking; point to IRS page and our [tax deductions checklist](/guides/tax-deductions-checklist/)). No TESTED/howWeTested. No individualized advice.
