# Approved Page Assignment: `/compare/marginal-vs-effective-tax-rate/` (`marginal-vs-effective-tax-rate`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** Marginal vs Effective Tax Rate: What Each Means
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the difference between marginal and effective tax rate? [PAA 3/6 on-topic definition/how-to-calculate; 3/6 off-topic property tax and billionaires]
- **Working Answer (Col 11):** Marginal is the rate on your next dollar; effective is total tax divided by total income. A single filer with $100,000 taxable income is in the 22% bracket but owes about 16.7% overall. Shape: figure.
- **Answer Placement (Col 12):** section 1: opening answer to the reader question

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1/3 comparison: 'marginal vs effective tax rate' 1900/mo KD 31 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present.
- **Keyword Evidence:** "Primary 'marginal vs effective tax rate' volume 1900/mo, KD 31; provider SEMRUSH (volume and KD), US database, checked 2026-12-07; Google Autocomplete corroborated live; file reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json."
- **Why New Page / Angle:** coverage_lookup (saved in research/coverage-lookup.txt) and slug scan of src/data found no dedicated page for this pairing at /compare/marginal-vs-effective-tax-rate/; existing pages cover it in passing or are neighboring decisions (see inbound links). Recent commits name no page for this topic. Duplicate decision: KEEP, net-new.
- **Intent-Based Our Takeaway:** "Use the marginal rate for decisions about the next dollar (raises, deductions, Roth conversions) and the effective rate to describe your overall burden; moving into a higher bracket never taxes income already earned below the threshold."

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
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/marginal-vs-effective-tax-rate/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/tax-resolution/back-taxes-impact-calculator",
    "title": "Back Taxes Impact Calculator: What Happens to Your Life",
    "placementInstruction": "Link and call out `/tax-resolution/back-taxes-impact-calculator` (Back Taxes Impact Calculator: What Happens to Your Life) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "group-smb-founders",
    "publicDescription": "Over 50 small business founders and operators across medical, legal, finance, hospitality, real estate, retail, and tech",
    "relationship": "Unnamed client groups",
    "topic": "Small business founder finance, investing, cash-flow tradeoffs, bandwidth & career-stage patterns",
    "workSummary": "Owner-supplied experience (2026-11-25): direct operational, automation, and advisory work with over 50 small business founders and operators across independent doctor's offices, law firms, finance and lending firms, hospitality, construction/HOA boards, wellness/retail, multi-business executives, and tech/gaming companies.",
    "possibleUses": "Wide-and-deep personal-finance, investing, dividend stocks vs S&P 500 index fund, ETF, tax-drag, retirement, cash-flow, and tool-selection commentary comparing how different business types (such as time-poor high-bracket doctors and lawyers vs. seasonal/lumpy-cash-flow owners vs. multi-business executives) and career/age stages (accumulation-phase founders vs. exit-minded or near-retiree owners) weigh simplicity, cash yield, concentration risk, and total return.",
    "limits": "Keep all clients and founders strictly anonymous (never invent client names, fake survey percentages, or unstated portfolio returns). Frame patterns as qualitative operator observations paired with transparent educational math, never individualized investment, tax, or legal advice.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with over 50 small business founders and operators across medical, legal, finance, hospitality, real estate, retail, and tech, we saw this exact workflow bottleneck around small business founder finance, investing, cash-flow tradeoffs, bandwidth & career-stage patterns...\" or \"As we saw working with over 50 small business founders and operators across medical, legal, finance, hospitality, real estate, retail, and tech, a tool like this fits best when...\"",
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
2. **Marginal vs Effective Tax Rate Side by Side** — Structured comparison table of the decisive dimensions
3. **Three Scenarios Compared** — 180-240 word modeled 3-scenario block, top half, with table
4. **When to Walk Away** — Explicit walk-away counterexample and what would change our answer
5. **Our Takeaway** — Intent-based conclusion naming who it fits
6. **FAQ** — Remaining on-topic PAA questions verbatim

## Approved Internal Outbound Links
- {"source": "/compare/marginal-vs-effective-tax-rate/", "target": "/guides/2026-tax-brackets/", "section": "Worked example", "anchor": "2026 tax brackets", "purpose": "Source thresholds", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}
- {"source": "/compare/marginal-vs-effective-tax-rate/", "target": "/compare/standard-vs-itemized-deduction/", "section": "Taxable income", "anchor": "standard vs itemized deduction", "purpose": "Taxable income depends on the deduction choice", "inspection": {"path": "src/data/comparisons.ts", "sha256": "a3cd9fbb46167d5f98988e388604876421debc8c6fd9f12193ffb4fc9bffe85b"}}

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
  "route": "/compare/marginal-vs-effective-tax-rate/",
  "readerQuestion": "What is the difference between marginal and effective tax rate? [PAA 3/6 on-topic definition/how-to-calculate; 3/6 off-topic property tax and billionaires]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/approval-manifest.json",
      "sha256": "3a10f09ffc6122c85cb218f9cd59014766585e759a294aacb7e99d086342de5e"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/chart-review.json",
      "sha256": "0bf4bd233ae7cbda9ee57380874cb79524b6d0f577a929384c5acdec55d56925"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer in section 1, table and 3-scenario model above the 40% mark",
    "reason": "Reader needs a decision between two defined options; a finite scenario table decides it faster than a widget",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Three fixed income cases answer it; a full tax calculator exists elsewhere on the site"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no changing sequence to explain"
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers hear '22% bracket' and assume 22% of everything is taxed; they cannot tell what their whole-bill rate is or what a raise costs.",
  "finding": "Marginal rate is the rate on the next dollar; effective rate is total tax divided by income. A single filer with $100,000 of 2026 taxable income is in the 22% bracket but owes $16,712, an effective 16.71%. At $40,000 the rates are 12% and 11.38%; at $250,000 they are 32% and 22.58%. Crossing a bracket line raises tax by only the higher rate on the dollars above it ($0.24 on the first extra dollar over $105,700).",
  "conditions": "2026 single-filer ordinary-income brackets (Rev. Proc. 2025-32); taxable income only; excludes FICA, state tax, credits and capital gains.",
  "whatWouldChange": "Using a different filing status, taxable-income definition, or adding credits and other taxes changes both rates; the marginal rate also differs for capital gains.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/marginal-vs-effective-tax-rate/cases.json",
    "sha256": "9946b44606e602205c5e4f7f15447311b28cd47839a86b25ea7f78e97114d10a"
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
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-2026-adjustments.txt",
      "sha256": "03429b448bd119358e986bc69a3b635a3db762b3f460af16f094c0f495554995"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-rp-2025-32.txt",
      "sha256": "d85230336240f6f0a63b8c5edaaead21ca0dc8220ad5c20ca3c4a8abf6c497ca"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-brackets.txt",
      "sha256": "887098308b432029aa0db88eaec8ad7f588151c66468afb696cf495548411167"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/serp/3.json",
      "sha256": "a308a2ad226bbc4e11b12969a0ae022f6dff1cf1995f8067f84eab4285d7c535"
    }
  ],
  "method": "Tax computed by summing each bracket layer from the 2026 single table; effective = tax / taxable income; marginal = rate of the bracket containing the last dollar; tax on next $1,000 from the same function.",
  "units": "USD of federal income tax; percent of taxable income",
  "limitations": "Federal ordinary income tax on taxable income only; not a return preparer calculation.",
  "counterexample": "Estimating the whole bill as 22% of $100,000 gives $22,000, which overstates actual tax of $16,712 by $5,288; conversely, using the 16.71% effective rate to price a $1,000 raise understates the actual $220 tax.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-comparison-run/evidence/marginal-vs-effective-tax-rate/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/marginal-vs-effective-tax-rate/model.py",
      "sha256": "6bfc7c1135cdd22eecd0950288dbd3ab3d8325c622a3b925ca0fc2458cb14eae"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-2026-adjustments.txt",
        "sha256": "03429b448bd119358e986bc69a3b635a3db762b3f460af16f094c0f495554995"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-rp-2025-32.txt",
        "sha256": "d85230336240f6f0a63b8c5edaaead21ca0dc8220ad5c20ca3c4a8abf6c497ca"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-brackets.txt",
        "sha256": "887098308b432029aa0db88eaec8ad7f588151c66468afb696cf495548411167"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/marginal-vs-effective-tax-rate/output.json",
      "sha256": "1f74ff2ce592a19dd312fe5edf06de1b1d99712c922c3e3d3a88e2b0e5dd7604"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Federal ordinary income tax on taxable income only; not a return preparer calculation.",
    "publicMethod": "In our internal analysis, we modeled three scenarios from the cited government sources using a saved deterministic script; inputs and assumptions are listed beside the table.",
    "placement": "Top-half section Three Scenarios Compared, with attribution repeated in Our Takeaway"
  },
  "takeaway": "Use the marginal rate for decisions about the next dollar (raises, deductions, Roth conversions) and the effective rate to describe your overall burden; moving into a higher bracket never taxes income already earned below the threshold.",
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
    "scope": "federal ordinary income tax on taxable income only; excludes FICA, state tax, credits, capital gains"
  },
  "scenarios": {
    "40000": {
      "tax_usd": 4552.0,
      "effective_pct": 11.38,
      "marginal_pct": 12.0,
      "tax_on_next_1000_usd": 120.0
    },
    "100000": {
      "tax_usd": 16712.0,
      "effective_pct": 16.71,
      "marginal_pct": 22.0,
      "tax_on_next_1000_usd": 220.0
    },
    "250000": {
      "tax_usd": 56456.0,
      "effective_pct": 22.58,
      "marginal_pct": 32.0,
      "tax_on_next_1000_usd": 320.0
    }
  },
  "threshold_check": {
    "tax_at_105700_usd": 17966.0,
    "tax_at_105701_usd": 17966.24,
    "increase_usd": 0.24
  },
  "counterexample": {
    "naive_22pct_times_100000_usd": 22000.0,
    "actual_tax_usd": 16712.0,
    "overstatement_usd": 5288.0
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
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-rp-2025-32.txt`
```
URL: https://www.irs.gov/irb/2025-45_IRB
Final: 200 https://www.irs.gov/irb/2025-45_IRB
Retrieved: 2026-12-07T08:11:22.363504Z

 
 Internal Revenue Bulletin: 2025-45 | Internal Revenue Service 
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
 HIGHLIGHTS OF THIS ISSUE 
 ADMINISTRATIVE 
 EXCISE TAX 
 INCOME TAX 
 The IRS Mission 
 Introduction 
 Part I 
 Rev. Rul. 2025-21 
 Part III 
 Notice 2025-57 
 Sections 4375 & 4376 — Insured and Self-Insured Health Plans Adjusted Applicable Dollar Amount for Fee Imposed by Sections 4375 and 4376 
 Notice 2025–61 
 Rev. Proc. 2025-32 
 Definition of Terms 
 Abbreviations 
 Numerical Finding List1 
 Numerical Finding List 
 Finding List of Current Actions on Previously Published Items1 
 How to get the Internal Revenue Bulletin 
 INTERNAL REVENUE BULLETIN 
 We Welcome Comments About the Internal Revenue Bulletin 
 Internal Revenue Bulletin: 2025-45 
 November 3, 2025 
 HIGHLIGHTS OF THIS ISSUE 
 These synopses are intended only as aids to the reader in identifying the subject matter covered. They may not be relied upon as authoritative interpretations. 
 ADMINISTRATIVE 
 Notice 2025-57, page 692. 
 This notice provides transitional guidance with respect to returns relating to certain interest on specified passenger vehicle loans received in a trade or business from an individual required to be filed under section 6050AA. Section 70203 of Public Law 119-21, commonly known as the One, Big, Beautiful Bill Act, added new section 6050AA to the Code, imposing information reporting obligations on recipients of applicable passenger vehicle loan interest received in a trade or business from individuals. The notice provides that recipients of such interest may satisfy the reporting obligations 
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
### `reports/mindmap-pass/2026-12-07-comparison-run/research/serp/3.json`
```
{
 "keyword": "marginal vs effective tax rate",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [
  "www.jacksonhewitt.com",
  "www.raisin.com",
  "www.fidelity.com",
  "global.morningstar.com",
  "taxpolicycenter.org",
  "turbotax.intuit.com"
 ],
 "featured_snippet": null,
 "top10_domains": [
  "www.morningstar.com",
  "adviceonly.com",
  "advorahq.com",
  "www.arete-wa.com",
  "www.mavencostseg.com",
  "www.bluechippartners.com"
 ],
 "major_domains": [],
 "forum_domains": [],
 "serp_feature_mix": {
  "ai_overview": 1,
  "organic": 9,
  "people_also_ask": 1
 },
 "paa": [
  "Which of the following best defines a marginal tax rate?",
  "What is the difference between property tax rate and effective property tax rate?",
  "How do I calculate my effective marginal tax rate?",
  "What is the marginal tax rate on $100,000?",
  "How do you avoid the 22% tax bracket?",
  "Which billionaires paid no federal taxes?"
 ],
 "related_searches": [],
 "recommended_shape": "standard article/guide is viable",
 "evidence": "AI Overview present, cites www.jacksonhewitt.com, www.raisin.com, www.fidelity.com, global.morningstar.com",
 "se_results_count": 66
}

```


## WRITER ADDENDUM (batch-1, authoritative; overrides any irrelevant block above)
IGNORE the "Pre-Computed Practical Workload" merchant-margin JSON, off-topic calculator suggestions and any client/operator records above. No client experience is used. Do not mention clients.
CLOSED NUMBERS (output.json; 2026 single-filer brackets, IRS Rev. Proc. 2025-32 Table 3; federal ordinary income tax on taxable income only, excludes FICA, state tax, credits, capital gains): $40,000 taxable income: tax $4,552, effective 11.38%, marginal 12%, tax on next $1,000 = $120. $100,000: tax $16,712, effective 16.71%, marginal 22%, next $1,000 = $220. $250,000: tax $56,456, effective 22.58%, marginal 32%, next $1,000 = $320. Threshold check: tax at $105,700 is $17,966.00; at $105,701 it is $17,966.24, so the first dollar over the 24% line adds only $0.24. Counterexample: 22% x $100,000 = $22,000 overstates the actual $16,712 by $5,288; using the 16.71% effective rate to price a $1,000 raise understates the real $220. Brackets: 10% to $12,400; 12% to $50,400; 22% to $105,700; 24% to $201,775; 32% to $256,225; 35% to $640,600; 37% above (single). Layer arithmetic at $100,000: $1,240 + $4,560 + $10,912 = $16,712.
SOURCE FACTS (only these): IRS 'Federal income tax rates and brackets': you pay tax as a percentage of income in layers called tax brackets; as income goes up the rate on the next layer is higher; when income jumps to a higher bracket you pay the higher rate only on the part that falls in that bracket. 2026 single standard deduction $16,100 (IRS 2026 adjustments). Link first mentions: [IRS tax rates and brackets](https://www.irs.gov/filing/federal-income-tax-rates-and-brackets), [Rev. Proc. 2025-32 tables](https://www.irs.gov/irb/2025-45_IRB), [IRS 2026 inflation adjustments](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill).
REQUIRED LINKS in body markdown: [2026 tax brackets](/guides/2026-tax-brackets/) in the worked example; [standard vs itemized deduction](/compare/standard-vs-itemized-deduction/) where taxable income is defined; [tax bracket calculator](/tax-bracket-calculator/) near the scenario table; also in calculatorLinks. Attribution in the Three Scenarios section: "In our internal analysis, we modeled three scenarios using [IRS sources] and saved the script and output." Our Takeaway must say it is our internal modeling, not a test. P1 hook: a single filer with $100,000 of 2026 taxable income is in the 22% bracket but pays $16,712, an effective rate of 16.71%. FAQ (sentence case, on-topic PAA only): Which of the following best defines a marginal tax rate?; How do I calculate my effective marginal tax rate? (explain the two separate steps); What is the marginal tax rate on $100,000? (22% single 2026 taxable income; state filing-status assumption); How do you avoid the 22% tax bracket? (no tricks: reduce taxable income legitimately, e.g. deductions, only at the stated assumptions; do not give individualized advice). Skip the property-tax and billionaire questions (off-topic). No TESTED/howWeTested. No individualized advice.
