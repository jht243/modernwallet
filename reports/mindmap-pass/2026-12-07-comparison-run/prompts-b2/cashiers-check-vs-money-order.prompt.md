# Approved Page Assignment: `/compare/cashiers-check-vs-money-order/` (`cashiers-check-vs-money-order`)
- **Action ID:** `A6` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** Cashier's Check vs Money Order: Limits, Fees and Safety
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** Is it better to get a cashier's check or a money order? [PAA 4/6 on-topic; ac corroborated]
- **Working Answer (Col 11):** Money orders are for small payments (USPS caps domestic at $1,000, fee $2.65-$3.75 per order); cashier's checks are bank-issued with no such cap and get faster availability under Regulation CC. Shape: pick with boundary.
- **Answer Placement (Col 12):** section 1: opening answer to the reader question

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1/3 comparison: 'cashier's check vs money order' 8100/mo KD 36 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present.
- **Keyword Evidence:** "Primary 'cashier's check vs money order' volume 8100/mo, KD 36; provider SEMRUSH (volume and KD), US database, checked 2026-12-07; Google Autocomplete corroborated live; file reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json."
- **Why New Page / Angle:** coverage_lookup (saved in research/coverage-lookup.txt) and slug scan of src/data found no dedicated page for this pairing at /compare/cashiers-check-vs-money-order/; existing pages cover it in passing or are neighboring decisions (see inbound links). Recent commits name no page for this topic. Duplicate decision: KEEP, net-new.
- **Intent-Based Our Takeaway:** "Use a money order for sub-$1,000 payments to a known payee and a cashier's check for larger sums; verify the check with the issuing bank before releasing goods."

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
  - Former U.S. Army Captain (Military Intelligence, 35D, 2009-2020): Horn of Africa political/economic/threat intelligence; trained 50+ Ugandan and 20+ Tanzanian military officers for Somalia and DRC deployments
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/cashiers-check-vs-money-order/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/estate-planning/prenup-cost-calculator",
    "title": "Prenup Cost Calculator: Attorney Fees by State",
    "placementInstruction": "Link and call out `/estate-planning/prenup-cost-calculator` (Prenup Cost Calculator: Attorney Fees by State) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/freelance-rate/day-rate-calculator",
    "title": "Day Rate Calculator: What to Charge Per Day",
    "placementInstruction": "Link and call out `/freelance-rate/day-rate-calculator` (Day Rate Calculator: What to Charge Per Day) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "app-is_it_safe_travel",
    "publicDescription": "Is It Safe To Travel?",
    "relationship": "Owned apps",
    "topic": "Travel advisories",
    "workSummary": "Destination-safety tool using government advisory information.",
    "possibleUses": "Reusable implementation experience in app interfaces, tool integration and the specific calculation or workflow.",
    "limits": "Local files establish a project, not current app-store approval, distribution or measured user outcomes. Inspect the current implementation before using claims from old prototype READMEs.",
    "suggestedFraming": "Natural compliant framing: \"Building and operating Is It Safe To Travel? (travel advisories), we ran into the same tradeoff...\"",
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
2. **Cashier's Check vs Money Order Side by Side** — Structured comparison table of the decisive dimensions
3. **Three Scenarios Compared** — 180-240 word modeled 3-scenario block, top half, with table
4. **When to Walk Away** — Explicit walk-away counterexample and what would change our answer
5. **Our Takeaway** — Intent-based conclusion naming who it fits
6. **FAQ** — Remaining on-topic PAA questions verbatim

## Approved Internal Outbound Links
- {"source": "/compare/cashiers-check-vs-money-order/", "target": "/compare/ach-vs-wire-transfer/", "section": "Larger payments", "anchor": "ACH vs wire transfer", "purpose": "Sibling run page", "inspection": {"path": "src/data/comparisons.ts", "sha256": "a3cd9fbb46167d5f98988e388604876421debc8c6fd9f12193ffb4fc9bffe85b"}}
- {"source": "/compare/cashiers-check-vs-money-order/", "target": "/guides/what-happens-when-your-bank-fails/", "section": "Safety", "anchor": "bank failure guide", "purpose": "Related risk", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}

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
  "route": "/compare/cashiers-check-vs-money-order/",
  "readerQuestion": "Is it better to get a cashier's check or a money order? [PAA 4/6 on-topic; ac corroborated]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/approval-manifest.json",
      "sha256": "3a10f09ffc6122c85cb218f9cd59014766585e759a294aacb7e99d086342de5e"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/chart-review.json",
      "sha256": "0bf4bd233ae7cbda9ee57380874cb79524b6d0f577a929384c5acdec55d56925"
    },
    "actionId": "A6"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer in section 1, table and 3-scenario model above the 40% mark",
    "reason": "Reader needs a decision between two defined options; a finite scenario table decides it faster than a widget",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Fee and limit table suffices"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no changing sequence to explain"
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers do not know the dollar cap and fee of a postal money order or what happens when the payment exceeds it.",
  "finding": "A USPS money order is capped at $1,000 and costs $2.65 up to $500 and $3.75 from $500.01 to $1,000. A $400 payment costs $2.65, a $1,000 payment $3.75, and an $8,000 car down payment would need eight orders costing $30.00 in USPS fees. Under 12 CFR 229.10(c) both a USPS money order and a cashier's check deposited in person into the payee's account are generally available the next business day. Cashier's check fees and limits are bank-specific.",
  "conditions": "USPS fees from usps.com retrieved 2026-12-07; cashier's check fee and limit are not sourced and not modeled; deposit rules assume in-person deposit into an account held by the payee.",
  "whatWouldChange": "A bank cashier's check fee below $30.00 beats eight postal money orders for an $8,000 payment; an issuer that sets a lower cap or higher fee changes the pick.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/cashiers-check-vs-money-order/cases.json",
    "sha256": "b5bbbb926a2fcbd40783a3222e31a89997699775e302f6421d7360fb1e2cb7ee"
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
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/usps-money-orders.txt",
      "sha256": "f5d417b8c70c875c6bacb509ebaefb4a44407b28c1b958dccfc945531804d67d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/ecfr-229-10.txt",
      "sha256": "ebfe647b07278d522c13fcac6ce51ab42f87097460f69c25671d789a4a41a720"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/serp/6.json",
      "sha256": "72543d59601281ab71c63eaaa98152cc1d32706bbc1522604e64541024dbcf0a"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-ways-to-pay.txt",
      "sha256": "ff7126731d8a52fb144cedf0c6af59274700653ce5ada7f65d7d25eec26a0e8c"
    }
  ],
  "method": "USPS fee = tier fee for orders of $1,000 or less; orders needed = ceil(amount / 1000); total fees = orders x fee.",
  "units": "USD",
  "limitations": "Does not model bank fees, non-USPS money orders, availability exceptions or fraud rates.",
  "counterexample": "For an $8,000 payment a postal money order is impractical because each order is capped at $1,000, so a cashier's check wins if your bank's fee is under $30.00.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-comparison-run/evidence/cashiers-check-vs-money-order/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/cashiers-check-vs-money-order/model.py",
      "sha256": "2db4629241126302f11408302bdca894a1545466a5545c6a8580dfc9c183b0d2"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/usps-money-orders.txt",
        "sha256": "f5d417b8c70c875c6bacb509ebaefb4a44407b28c1b958dccfc945531804d67d"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/ecfr-229-10.txt",
        "sha256": "ebfe647b07278d522c13fcac6ce51ab42f87097460f69c25671d789a4a41a720"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-ways-to-pay.txt",
        "sha256": "ff7126731d8a52fb144cedf0c6af59274700653ce5ada7f65d7d25eec26a0e8c"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/cashiers-check-vs-money-order/output.json",
      "sha256": "0d50194600a78da70e402f1a12fea72b196c50e8875b0462143fdaf6d4924b6f"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Does not model bank fees, non-USPS money orders, availability exceptions or fraud rates.",
    "publicMethod": "In our internal analysis, we modeled three scenarios from the cited sources using a saved deterministic script; inputs and assumptions are listed beside the table.",
    "placement": "Top-half section Three Scenarios Compared, repeated in Our Takeaway"
  },
  "takeaway": "Use a money order for sub-$1,000 payments to a known payee and a cashier's check for larger sums; verify the check with the issuing bank before releasing goods.",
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
    "usps_cap_per_order_usd": 1000.0,
    "usps_fee_tiers_usd": {
      "0.01-500.00": 2.65,
      "500.01-1000.00": 3.75
    },
    "bank_cashiers_check_fee": "bank-specific, not sourced, not modeled",
    "note": "Fees from usps.com/shop/money-orders.htm retrieved 2026-12-07."
  },
  "scenarios": {
    "rent_deposit_400": {
      "amount_usd": 400.0,
      "single_usps_order_possible": true,
      "usps_orders_needed": 1,
      "usps_total_fees_usd": 2.65
    },
    "security_deposit_1000": {
      "amount_usd": 1000.0,
      "single_usps_order_possible": true,
      "usps_orders_needed": 1,
      "usps_total_fees_usd": 3.75
    },
    "car_down_payment_8000": {
      "amount_usd": 8000.0,
      "single_usps_order_possible": false,
      "usps_orders_needed": 8,
      "usps_total_fees_usd": 30.0
    }
  },
  "breakeven": {
    "car_down_payment_8000_usps_fees_usd": 30.0,
    "note": "A bank cashier's check fee under this total would be cheaper; bank fees are bank-specific."
  },
  "regulation_cc_availability": {
    "usps_money_order_in_person_payee_account": "next business day",
    "cashiers_check_in_person_payee_account": "next business day",
    "not_in_person": "second business day",
    "source": "12 CFR 229.10(c)(1)(ii),(v) and (c)(2)"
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
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/usps-money-orders.txt`
```
URL: https://www.usps.com/shop/money-orders.htm
Final: 200 https://www.usps.com/shop/money-orders.htm
Retrieved: 2026-12-07T08:07:30.083816Z

 
 Money Orders | USPS 
 Skip to Main Content 
 English Use arrow key to access related widget. 
 English 
 Español 
 Customer Service 
 My USPS 
 › 
 Skip to Main Content 
 Skip All Utility Navigation 
 Current language: 
 English
 English 
 Español 
 Chinese 
 Locations 
 Support 
 Informed Delivery 
 Register / Sign In 
 Skip all category navigation links 
 Enter Search term for Search USPS.com 
 Top Searches 
 PO BOXES 
 PASSPORTS 
 FREE BOXES 
 Alert: Some of our applications will be unavailable on November 12th between 9 and 10 PM ET for routine maintenance. 
 Alert: USPS.com is undergoing routine maintenance from 10 PM ET, Saturday, September 19 through 4 AM ET, Sunday, September 20, 2026. During this time, you may not be able to sign-in to your USPS.com account and payment transactions on some applications may be temporarily unavailable. The USPS API Platform may also be unavailable during this time. We apologize for any inconvenience. 
 Alert: We are currently experiencing technical issues and are working to resolve them. We apologize for the inconvenience. 
 Alert: USPS.com is undergoing routine maintenance from 11 PM ET, Saturday, July 11 through 3 AM ET, Sunday, July 12, 2026. During this time, payment transactions on some applications will be temporarily unavailable. We apologize for any inconvenience. 
 Alert: USPS.com is undergoing routine maintenance from 11 pm ET, Saturday, May 9th through 3 am ET, Sunday, May 10th, 2026. During this time, payment transactions on some applications will be temporarily unavailable. We apologize for any inconvenience. 
 Alert: Severe weather conditions across the U.S. may delay processing, transport and final delivery of your mail and packages. Read more › 
 Alert: USPS.com is undergoing routine maintenance from 10 PM ET, Saturday, January 24 through 4 AM ET, Sunday, January 25, 2026. During this time, you may not be able to sign-in to your USPS.com account and payment transactions on some applications may be temporarily unavailable. We apologize for any inconvenience. 
 Alert: Some of our applications will be unavailable on November 13th between 9 and 10 PM ET for routine maintenance. 
-->
 Sending Money Orders 
 When sending money by mail, use money orders as a safe alternative to cash and personal checks. U.S. Postal Service ® money orders are affordable, widely accepted, and never expire. Your money order receipt will help you track your payment and show proof of value in case the money order gets lost, stolen, or damaged. 
 You can buy or cash postal money orders at any Post Office ™ location . 
 Check Money Order Status 
 ALERT : Starting June 20, the Money Order Inquiry System will be temporarily unavailable as we upgrade to a new system. Read More › 
--> 
 How to Send Domestic Money Orders 
 Decide on the money order amount. You can send up to $1,000 in a single order anywhere in the United States. 
 Go to any Post Office location . 
 Take cash or a debit card. You cannot pay with a credit card. 
 Fill out the money order at the counter with a retail associate. 
 Pay the dollar value of the money order plus the issuing fee. 
 Keep your receipt to track the money order. 
 Money Order Standards and Guidelines (DMM 509.3) 
 Money Order Fees 
 Fees are based on the money order dollar amount. 
 Dollar Amount 
 Fee 
 $0.01 to $500.00 
 $2.65 
 $500
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/ecfr-229-10.txt`
```
URL: https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?part=229&section=229.10
Final: 200 https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?chapter=II&subchapter=A&part=229&subpart=B&section=229.10
Retrieved: 2026-12-07T08:09:16.936189Z

 
 § 229.10 Next-day availability. 
 ( a ) Cash deposits. 
 ( 1 ) A bank shall make funds deposited in an account by cash available for withdrawal not later than the business day after the banking day on which the cash is deposited, if the deposit is made in person to an employee of the depositary bank. 
 ( 2 ) A bank shall make funds deposited in an account by cash available for withdrawal not later than the second business day after the banking day on which the cash is deposited, if the deposit is not made in person to an employee of the depositary bank. 
 ( b ) Electronic payments — 
 ( 1 ) In general. A bank shall make funds received for deposit in an account by an electronic payment available for withdrawal not later than the business day after the banking day on which the bank received the electronic payment. 
 ( 2 ) When an electronic payment is received. An electronic payment is received when the bank receiving the payment has received both— 
 ( i ) Payment in actually and finally collected funds; and 
 ( ii ) Information on the account and amount to be credited. 
 A bank receives an electronic payment only to the extent that the bank has received payment in actually and finally collected funds. 
 ( c ) Certain check deposits — 
 ( 1 ) General rule. A depositary bank shall make funds deposited in an account by check available for withdrawal not later than the business day after the banking day on which the funds are deposited, in the case of— 
 ( i ) A check drawn on the Treasury of the United States and deposited in an account held by a payee of the check; 
 ( ii ) A U.S. Postal Service money order deposited— 
 ( A ) In an account held by a payee of the money order; and 
 ( B ) In person to an employee of the depositary bank. 
 ( iii ) A check drawn on a Federal Reserve Bank or Federal Home Loan Bank and deposited— 
 ( A ) In an account held by a payee of the check; and 
 ( B ) In person to an employee of the depositary bank; 
 ( iv ) A check drawn by a state or a unit of general local government and deposited— 
 ( A ) In an account held by a payee of the check; 
 ( B ) In a depositary bank located in the state that issued the check, or the same state as the unit of general local government that issued the check; 
 ( C ) In person to an employee of the depositary bank; and 
 ( D ) With a special deposit slip or deposit envelope, if such slip or envelope is required by the depositary bank under paragraph (c)(3) of this section. 
 ( v ) A cashier's, certified, or teller's check deposited— 
 ( A ) In an account held by a payee of the check; 
 ( B ) In person to an employee of the depositary bank; and 
 ( C ) With a special deposit slip or deposit envelope, if such slip or envelope is required by the depositary bank under paragraph (c)(3) of this section. 
 ( vi ) A check deposited in a branch of the depositary bank and drawn on the same or another branch of the same bank if both branches are located in the same state or the same check processing region; and, 
 ( vii ) The lesser of— 
 ( A ) $275, or 
 ( B ) The aggregate amount deposited on any one banking day to all accounts of the customer by check or checks not subject to next-day availability under par
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/serp/6.json`
```
{
 "keyword": "cashier's check vs money order",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [],
 "featured_snippet": null,
 "top10_domains": [
  "www.huntington.com",
  "www.chase.com",
  "www.pnc.com",
  "www.citizensbank.com",
  "gosunward.org",
  "www.barharbor.bank",
  "www.experian.com"
 ],
 "major_domains": [],
 "forum_domains": [],
 "serp_feature_mix": {
  "ai_overview": 1,
  "images": 1,
  "organic": 8,
  "people_also_ask": 1,
  "related_searches": 1
 },
 "paa": [
  "How do I get a cashier's check?",
  "What are the disadvantages of using a cashier's check?",
  "Does a cashier's check have your account number on it?",
  "Can a money order be used as a cashier's check?",
  "Is it better to get a cashier's check or money order?",
  "Can I deposit a cashier's check from someone that is $30,000?"
 ],
 "related_searches": [
  "Cashier's check vs money order vs certified check",
  "Which is more secure money order or cashier's check",
  "Cashier's check or money order where to get",
  "Cashier's check vs money order which is cheaper",
  "Cashier's check vs money order for rent",
  "Cashier's check vs certified check",
  "Cashier's check vs money order vs personal check",
  "Cashier's check vs money order for passport"
 ],
 "recommended_shape": "standard article/guide is viable",
 "evidence": "AI Overview present",
 "se_results_count": 141
}

```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-ways-to-pay.txt`
```
URL: https://files.consumerfinance.gov/f/documents/cfpb_ways-to-pay-your-bills_2022-08.pdf
Final: 200 same
Retrieved: 2026-12-07T08:54:10Z

A NEWCOMER’S GUIDE TO MANAGING MONEY


Ways to pay your bills
When you move to a new place,
it doesn’t take long for bills to
start coming.
You might pay some bills like rent, utilities, and
other payments each month. You might also have
one-time bills, like a security deposit when you rent
an apartment.
In many cases, you have one or more options you
can choose from to make bill payments.
The list below helps you understand different
bill payment options and their advantages and
disadvantages. Knowing how they work could help
you avoid some fees, including fees from late or
missed payments.

Check

 Definition                          Benefits                               Risks

 Checks are forms that you fill      § Convenient once you set up your     § If you pay bills by check
 out to pay for something from         bank or credit union account and      without enough money in
 a checking account at a bank          request a checkbook.                  your account, the bank might
 or credit union.                                                            charge you fees. You might
                                     § Can be mailed.                        also be charged a fee by the
 You write the amount and
                                     § Easy to prove payment if there is a   company you are trying to
 the name of the person or
                                       dispute.                              pay.
 company that you wish to pay
 on the check. The amount            § Money stays in the checking          § You have to remember to pay
 comes out of your checking            account until you write out the        a bill using a check each time
 account when the person or            check and the check is deposited.      it is due (not automated).
 company who receives the
 check deposits it or cashes it.     § Unlike cash, if a check is lost or   § You pay postage costs to mail
                                       stolen or someone forges your          the payment.
                                       signature, you have protection for   § You must mail your check
                                       the money in your account. But, it     before your bill is due to
                                       can be hard to stop a check if the     ensure it arrives by the due
                                       person who receives it deposits it     date.
                                       quickly.
                Consumer Financial
                Protection Bureau                        Learn more at consumerfinance.gov              1 of 4
Automatic or direct debit

 Definition                          Benefits                                  Risks

 You provide the merchant or         § Convenient, saves time, and free.       § If you pay bills by check
 service provider (for example,                                                  without enough money
 your cell phone provider or         § You may pay a lower interest              in your account, the bank
 utility company) with your            rate for loans if you make your           might charge you fees. You
 checking account information          payments via automatic debit.             might also be charged a
 and they take the funds from        § Makes it easy to pay for bills that       fee by the company you are
 your account each time the            are frequent and consistent.              trying to pay.
 bill is due (for example, every
 month).                             § Reduces chance of being late—           Warning: When you set up
                                       once you set it up, it is automatic.    automatic debits, you could
                                                                               accidentally spend more than
                                     § You have the right to end               you have. To stop automatic
                                       automatic payments.                     withdrawals, contact both the
                                                                               merchant and your bank.
                                     § Easy to prove payment if there is
                                       a dispute.

                                     § If the amount of the bill changes
                             
```


## WRITER ADDENDUM (batch-2, authoritative)

STRUCTURE (mandatory, in this order, as `sections` entries; keep verdict as the 'Our Takeaway' field): (1) Quick Answer: direct answer first sentence, then 2 short paragraphs. (2) 'Three Scenarios Compared' placed IMMEDIATELY after Quick Answer: 180 to 240 words of prose (excluding the table) that start with 'In our internal analysis, we modeled three scenarios using [linked sources] and saved the script and output', list EVERY input and assumption used by the numbers, link [methodology page](/methodology/) right after 'saved the script', then a GFM pipe table of the three scenarios, then one 'When to walk away (counterexample): ...' paragraph inside the same section. (3) Side-by-side detail sections and a 'Who This Comparison Is Not For' section. (4) 'What Would Change Our Answer' section with a DIFFERENT flip condition than the counterexample. (5) FAQ answered ONLY from the facts below. Total prose MUST reach 1,700+ words (floor 1,500) of real substance, no padding. Expand every acronym on first use (Internal Revenue Service (IRS), alternative minimum tax (AMT), restricted stock unit (RSU), incentive stock option (ISO), nonqualified stock option (NSO), United States Postal Service (USPS), Consumer Financial Protection Bureau (CFPB), fair market value (FMV)) and link every first-mentioned primary source as a markdown link. Title 50 to 60 characters. The `verdict` field is 'Our Takeaway': 2-3 sentences naming it as internal modeling, ending on ONE concrete next action sentence containing the page keyword; do not add any other conclusion or 'Bottom Line' section. Do NOT write phrases like 'we have no sourced' anywhere. Use second person 'you'. No em-dashes, no semicolons. Ignore the irrelevant merchant-margin JSON and any client records; no client mention. The Publisher's Take (reviewerNote) must be exactly 2 sentences that cite modeled figures from output.json. Plain text FAQ answers lead with the direct answer.

GUARDRAIL F1: make NO claims about cashier's check scams, fake-check statistics, fraud rates, or bank fees beyond what is listed here. For cashier's check fees and limits say 'set by your bank' and that the amount varies by bank. Never name a bank. The only fraud facts allowed are the USPS facts below.
CLOSED NUMBERS (output.json): USPS fee $2.65 for $0.01 to $500.00 and $3.75 for $500.01 to $1,000.00; maximum $1,000 per domestic order. $400 rent deposit: one order, $2.65. $1,000 security deposit: one order, $3.75. $8,000 car down payment: not possible in one USPS order, eight orders at $3.75 each would cost $30.00 in fees. Flip: a bank cashier's check fee under $30.00 beats eight postal money orders for the $8,000 payment. P1 hook: A USPS money order tops out at $1,000 and costs $2.65 up to $500 or $3.75 up to $1,000.
SOURCE FACTS (only these): [USPS money orders page](https://www.usps.com/shop/money-orders.htm): up to $1,000 in a single order anywhere in the United States; buy at any Post Office with cash or a debit card, not a credit card; keep your receipt to track the order; money orders never expire, do not accrue interest, are cashed for the exact amount; you can cash one free at a Post Office, and at most banks and some stores; the receipt shows proof of value if lost, stolen or damaged; fees $2.65 and $3.75 as above, Postal Military Money Orders $0.85; spotting a fake: domestic orders cannot exceed $1,000, words and numbers must match, easily visible watermarks may mean fraud; verify by scanning the QR code, visiting tools.usps.com/money-orders.htm or calling 1-866-459-7822; report suspected fraud to the U.S. Postal Inspection Service at 1-877-876-2455 or uspis.gov/report. [12 CFR 229.10](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?part=229&section=229.10) (Regulation CC): a bank must make funds from a USPS money order deposited in person into the payee's account, and from a cashier's, certified or teller's check deposited in person into the payee's account, available not later than the business day after the banking day of deposit; if not deposited in person it is the second business day; a bank may require a special deposit slip for a cashier's check; the saved rule text sets no dollar cap on that next-day rule. [CFPB Ways to pay your bills](https://files.consumerfinance.gov/f/documents/cfpb_ways-to-pay-your-bills_2022-08.pdf): a money order can be bought from a bank or credit union, a post office or a retail store; fees to buy and postage; no personal banking information appears on it; may be hard to prove payment without receipts; like cash, hard or impossible to recover if lost or stolen. A cashier's check is a check issued by a bank (name only that); do not invent its fee, cap or process. NOTE: both instruments get next-business-day availability on in-person deposit, so do NOT claim cashier's checks clear faster.
LINKS (markdown, in body): [bank failure guide](/guides/what-happens-when-your-bank-fails/) once. No calculator exists for this topic: calculatorLinks: []. relatedComparisons: [].
FAQ (6, sentence case): How do I get a cashier's check? (ask your bank, process and fee set by the bank, no other claims); What are the disadvantages of using a cashier's check? (fee and cap set by the bank, funds hard to recover claims only from CFPB money-order text: do not apply to cashier's checks; say it needs a trip to the bank during open hours is NOT sourced so omit; give only: fees vary, special deposit slip may be required for the recipient); Can a money order be used as a cashier's check? (different instruments, issuer, $1,000 cap); Is it better to get a cashier's check or a money order? (direct, with fees and cap); Can I deposit a cashier's check of $30,000? (12 CFR 229.10 next business day for in-person deposit into payee's account, no cap in the saved text, ask the bank about its own holds); Where can I cash a USPS money order? 
