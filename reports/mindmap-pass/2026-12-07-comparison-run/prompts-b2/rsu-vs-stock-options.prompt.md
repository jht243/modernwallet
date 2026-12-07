# Approved Page Assignment: `/compare/rsu-vs-stock-options/` (`rsu-vs-stock-options`)
- **Action ID:** `A4` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** RSU vs Stock Options: How Each Is Taxed and Valued
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** Is it better to take RSUs or stock options? [PAA 4/6 on-topic taxation and which-is-better; ac corroborated]
- **Working Answer (Col 11):** RSUs always have value at vest and are taxed as wages then; options need a price above the strike to be worth anything and are taxed at exercise (NSO) or at sale (ISO, with AMT risk). Shape: pick with boundary.
- **Answer Placement (Col 12):** section 1: opening answer to the reader question

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1/3 comparison: 'rsu vs stock options' 1600/mo KD 8 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present.
- **Keyword Evidence:** "Primary 'rsu vs stock options' volume 1600/mo, KD 8; provider SEMRUSH (volume and KD), US database, checked 2026-12-07; Google Autocomplete corroborated live; file reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json."
- **Why New Page / Angle:** coverage_lookup (saved in research/coverage-lookup.txt) and slug scan of src/data found no dedicated page for this pairing at /compare/rsu-vs-stock-options/; existing pages cover it in passing or are neighboring decisions (see inbound links). Recent commits name no page for this topic. Duplicate decision: KEEP, net-new.
- **Intent-Based Our Takeaway:** "RSUs suit readers who want certain value and simple taxation; options suit those who accept risk for upside and can fund the exercise cost and tax; this is general education, not individualized tax advice."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/rsu-vs-stock-options/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/probate/cost-vs-trust-calculator",
    "title": "Probate vs Living Trust: What It Actually Costs to Skip Probate",
    "placementInstruction": "Link and call out `/probate/cost-vs-trust-calculator` (Probate vs Living Trust: What It Actually Costs to Skip Probate) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/retirement/early-retirement-calculator",
    "title": "Early Retirement Calculator: Are You Ready to Retire Early?",
    "placementInstruction": "Link and call out `/retirement/early-retirement-calculator` (Early Retirement Calculator: Are You Ready to Retire Early?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/elder-care/special-needs-trust-calculator",
    "title": "Special Needs Trust Calculator: First-Party vs Third-Party vs Pooled",
    "placementInstruction": "Link and call out `/elder-care/special-needs-trust-calculator` (Special Needs Trust Calculator: First-Party vs Third-Party vs Pooled) prominently near your top-half scenario table so readers can test their own numbers."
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
2. **RSU vs Stock Options Side by Side** — Structured comparison table of the decisive dimensions
3. **Three Scenarios Compared** — 180-240 word modeled 3-scenario block, top half, with table
4. **When to Walk Away** — Explicit walk-away counterexample and what would change our answer
5. **Our Takeaway** — Intent-based conclusion naming who it fits
6. **FAQ** — Remaining on-topic PAA questions verbatim

## Approved Internal Outbound Links
- {"source": "/compare/rsu-vs-stock-options/", "target": "/stock-capital-gains-tax-calculator/", "section": "After vest", "anchor": "stock capital gains tax calculator", "purpose": "Matched calculator", "inspection": {"path": "src/data/calculators.ts", "sha256": "9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a"}}
- {"source": "/compare/rsu-vs-stock-options/", "target": "/guides/2026-tax-brackets/", "section": "Withholding", "anchor": "2026 tax brackets", "purpose": "Vest income stacks on wages", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}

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
  "route": "/compare/rsu-vs-stock-options/",
  "readerQuestion": "Is it better to take RSUs or stock options? [PAA 4/6 on-topic taxation and which-is-better; ac corroborated]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/approval-manifest.json",
      "sha256": "3a10f09ffc6122c85cb218f9cd59014766585e759a294aacb7e99d086342de5e"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/chart-review.json",
      "sha256": "0bf4bd233ae7cbda9ee57380874cb79524b6d0f577a929384c5acdec55d56925"
    },
    "actionId": "A4"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer in section 1, table and 3-scenario model above the 40% mark",
    "reason": "Reader needs a decision between two defined options; a finite scenario table decides it faster than a widget",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Three scenarios answer the decision; the capital gains calculator is linked for the sale step"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no changing sequence to explain"
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers comparing grants cannot tell what equal unit counts of RSUs and options are each worth at different share prices, or how many extra options offset RSU certainty.",
  "finding": "Per 1,000 units with a $40 option strike: at $30 a share RSUs are worth $30,000 at vest and options are worth $0; at $50 RSUs are $50,000 and the option spread is $10,000; at $100 RSUs are $100,000 and the spread is $60,000. RSU income is taxed as wages at vest; NSO income is taxed as wages on the spread at exercise. At equal unit counts an RSU is always worth more than an option; an option grant needs 5.00 times as many units at $50, or 1.67 times at $100, to match.",
  "conditions": "Illustrative strike $40 and 22% ordinary rate; federal income tax only; RSUs treated under the IRS restricted-property rule; options exercised at the stated price with cash on hand; no AMT, FICA, state tax or withholding.",
  "whatWouldChange": "A grant with several times more options than RSUs, a steep share-price rise, or an ISO with a qualifying sale (no ordinary income) would change the pick.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/rsu-vs-stock-options/cases.json",
    "sha256": "f31aecd91d0cc4cf6d047ab9ba16e63f2cf8df9e233e672d5c8a82a66811e67b"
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
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/serp/4.json",
      "sha256": "b7c762877210dd65ad51def7e114c628d0b792caab15d0aabf9c668c6a212144"
    }
  ],
  "method": "RSU value = units x price at vest; option spread = max(0, price - strike) x units; tax = ordinary rate x wage income; break-even multiple = price / (price - strike).",
  "units": "USD; shares; percent",
  "limitations": "Equal-unit comparison; ignores vesting schedules, forfeiture, withholding, post-vest price moves, ISO tax treatment and employer plan terms.",
  "counterexample": "At $50 a share, 1,000 RSUs are worth $50,000 but 1,000 options with a $40 strike are worth $10,000 spread, so options only win if the grant has at least 5 times as many units.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-comparison-run/evidence/rsu-vs-stock-options/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/rsu-vs-stock-options/model.py",
      "sha256": "4c52de3b2798d63f4f77c2d879ac9620abf12b74c72986f2dc7bd2fbc3ed3a12"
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
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/rsu-vs-stock-options/output.json",
      "sha256": "fe3ebc4b60caa71995286e1387170bdb24446f40265039b6d14e9add01685ee5"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Equal-unit comparison; ignores vesting schedules, forfeiture, withholding, post-vest price moves, ISO tax treatment and employer plan terms.",
    "publicMethod": "In our internal analysis, we modeled three scenarios from the cited sources using a saved deterministic script; inputs and assumptions are listed beside the table.",
    "placement": "Top-half section Three Scenarios Compared, repeated in Our Takeaway"
  },
  "takeaway": "RSUs suit readers who want certain value and simple taxation; options suit those who accept risk for upside and can fund the exercise cost and tax; this is general education, not individualized tax advice.",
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
    "strike_usd": 40.0,
    "ordinary_rate_pct": 22,
    "note": "Illustrative. RSU and NSO income taxed as wages at vest/exercise; federal income tax only; no withholding, FICA, state tax or AMT; options exercised when shares are valued at the stated price."
  },
  "scenarios": {
    "price_30": {
      "share_price_usd": 30.0,
      "rsu_value_at_vest_usd": 30000.0,
      "rsu_wage_income_usd": 30000.0,
      "rsu_tax_at_22pct_usd": 6600.0,
      "rsu_after_tax_value_usd": 23400.0,
      "option_spread_usd": 0.0,
      "option_cash_to_exercise_usd": 40000.0,
      "nso_wage_income_at_exercise_usd": 0.0,
      "nso_tax_at_22pct_usd": 0.0,
      "nso_after_tax_gain_usd": 0.0
    },
    "price_50": {
      "share_price_usd": 50.0,
      "rsu_value_at_vest_usd": 50000.0,
      "rsu_wage_income_usd": 50000.0,
      "rsu_tax_at_22pct_usd": 11000.0,
      "rsu_after_tax_value_usd": 39000.0,
      "option_spread_usd": 10000.0,
      "option_cash_to_exercise_usd": 40000.0,
      "nso_wage_income_at_exercise_usd": 10000.0,
      "nso_tax_at_22pct_usd": 2200.0,
      "nso_after_tax_gain_usd": 7800.0
    },
    "price_100": {
      "share_price_usd": 100.0,
      "rsu_value_at_vest_usd": 100000.0,
      "rsu_wage_income_usd": 100000.0,
      "rsu_tax_at_22pct_usd": 22000.0,
      "rsu_after_tax_value_usd": 78000.0,
      "option_spread_usd": 60000.0,
      "option_cash_to_exercise_usd": 40000.0,
      "nso_wage_income_at_exercise_usd": 60000.0,
      "nso_tax_at_22pct_usd": 13200.0,
      "nso_after_tax_gain_usd": 46800.0
    }
  },
  "breakeven_option_multiple": {
    "price_50": 5.0,
    "price_100": 1.67
  },
  "breakeven_note": "Options match RSU value at equal tax rate only when the grant has price/(price-strike) times as many units as the RSU grant.",
  "hook": {
    "rsu_value_at_50_usd": 50000.0,
    "option_spread_at_50_usd": 10000.0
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
### `reports/mindmap-pass/2026-12-07-comparison-run/research/serp/4.json`
```
{
 "keyword": "rsu vs stock options",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [
  "www.reddit.com",
  "www.jpmorgan.com",
  "carta.com",
  "www.nerdwallet.com",
  "wise.com",
  "ficarious.com",
  "www.empower.com"
 ],
 "featured_snippet": null,
 "top10_domains": [
  "www.taxfyle.com",
  "www.pleasantstreetwealth.com",
  "www.levelupfinancialplanning.com",
  "finance.yahoo.com"
 ],
 "major_domains": [],
 "forum_domains": [],
 "serp_feature_mix": {
  "ai_overview": 1,
  "images": 1,
  "organic": 8,
  "people_also_ask": 1
 },
 "paa": [
  "How are stock options taxed?",
  "Which is better, ESOP or RSU?",
  "What is the $100,000 rule for stock options?",
  "Do I get taxed twice on RSUs?",
  "Is it better to take RSU or stock options?",
  "Is it better to sell RSU immediately?"
 ],
 "related_searches": [],
 "recommended_shape": "standard article/guide is viable",
 "evidence": "AI Overview present, cites www.reddit.com, www.jpmorgan.com, carta.com, www.nerdwallet.com",
 "se_results_count": 75
}

```


## WRITER ADDENDUM (batch-2, authoritative)

STRUCTURE (mandatory, in this order, as `sections` entries; keep verdict as the 'Our Takeaway' field): (1) Quick Answer: direct answer first sentence, then 2 short paragraphs. (2) 'Three Scenarios Compared' placed IMMEDIATELY after Quick Answer: 180 to 240 words of prose (excluding the table) that start with 'In our internal analysis, we modeled three scenarios using [linked sources] and saved the script and output', list EVERY input and assumption used by the numbers, link [methodology page](/methodology/) right after 'saved the script', then a GFM pipe table of the three scenarios, then one 'When to walk away (counterexample): ...' paragraph inside the same section. (3) Side-by-side detail sections and a 'Who This Comparison Is Not For' section. (4) 'What Would Change Our Answer' section with a DIFFERENT flip condition than the counterexample. (5) FAQ answered ONLY from the facts below. Total prose MUST reach 1,700+ words (floor 1,500) of real substance, no padding. Expand every acronym on first use (Internal Revenue Service (IRS), alternative minimum tax (AMT), restricted stock unit (RSU), incentive stock option (ISO), nonqualified stock option (NSO), United States Postal Service (USPS), Consumer Financial Protection Bureau (CFPB), fair market value (FMV)) and link every first-mentioned primary source as a markdown link. Title 50 to 60 characters. The `verdict` field is 'Our Takeaway': 2-3 sentences naming it as internal modeling, ending on ONE concrete next action sentence containing the page keyword; do not add any other conclusion or 'Bottom Line' section. Do NOT write phrases like 'we have no sourced' anywhere. Use second person 'you'. No em-dashes, no semicolons. Ignore the irrelevant merchant-margin JSON and any client records; no client mention. The Publisher's Take (reviewerNote) must be exactly 2 sentences that cite modeled figures from output.json. Plain text FAQ answers lead with the direct answer.

CLOSED NUMBERS (output.json, per 1,000 units, $40 option strike, 22% illustrative ordinary rate, federal income tax only): price $30: RSU value $30,000, wages $30,000, tax $6,600, after tax $23,400; option spread $0, cash needed to exercise $40,000, NSO tax $0. Price $50: RSU $50,000, tax $11,000, after tax $39,000; option spread $10,000, NSO tax $2,200, after-tax gain $7,800. Price $100: RSU $100,000, tax $22,000, after tax $78,000; spread $60,000, NSO tax $13,200, after-tax gain $46,800. Break-even grant multiple (options needed per RSU at equal tax rate) = price/(price - strike): 5.00x at $50, 1.67x at $100. P1 hook: At $50 per share, 1,000 RSUs are worth $50,000 at vest, while 1,000 options with a $40 strike are worth $10,000 before tax.
SOURCE FACTS (only these): [IRS Publication 525](https://www.irs.gov/publications/p525): if you receive property for services that is nontransferable or subject to a substantial risk of forfeiture, you do not include its value in income until it becomes substantially vested, then include its FMV minus any amount you paid (Example 12: 100 shares bought at $10, FMV $200 at vest, $19,000 income); RSUs generally follow this restricted-property rule, so confirm with your plan documents. Nonstatutory stock option without readily determinable fair market value: no income at grant, and at exercise you include the difference between FMV and the amount you pay when the stock is substantially vested. Statutory options (ISOs, employee stock purchase plans): no income at grant or exercise, possible AMT in the exercise year (IRS [Topic no. 427, Stock options](https://www.irs.gov/taxtopics/tc427)); sale gain is generally capital gain if holding periods are met, otherwise ordinary income. After you exercise an ISO you should receive Form 3921. Holding period: later of 1 year after the stock was transferred to you or 2 years after the option was granted. No other tax facts.
LINKS (markdown, in body): [stock capital gains tax calculator](/stock-capital-gains-tax-calculator/) near the table; [2026 tax brackets](/guides/2026-tax-brackets/); [concentrated stock position risk](/guides/concentrated-stock-position-risk/) where discussing holding too much employer stock; [ordinary income vs capital gains tax](/compare/ordinary-income-vs-capital-gains-tax/); [ISO vs NSO stock options](/compare/iso-vs-nso-stock-options/). calculatorLinks: the stock capital gains calculator. relatedComparisons: ["iso-vs-nso-stock-options","ordinary-income-vs-capital-gains-tax"].
FAQ (6, sentence case): How are stock options taxed? (NSO vs ISO per sources); Which is better, ESOP or RSU? (say employee stock ownership plans (ESOPs) are a different benefit not modeled here; compare RSU vs options only; no invented ESOP facts); Do I get taxed twice on RSUs? (wages at vest, then capital gain or loss on any later change in price, basis is the value included; state as general mechanism consistent with Pub 525 'amount included becomes basis' only if stated: say gain or loss after vest is measured from the value you included, per modeled approach); Is it better to take RSUs or stock options? (direct answer with break-even multiples); Is it better to sell RSUs immediately? (selling at vest at $50 keeps $39,000 after the 22% illustrative tax and removes price risk; holding adds risk; link concentrated stock risk guide); What is the difference between an RSU and a stock option? Skip the $100,000 ISO rule question.
