# Approved Page Assignment: `/alternatives/everydollar/` (`everydollar`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** EveryDollar Alternatives: Budget App Prices Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of EveryDollar for budgeting? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** YNAB, Monarch, PocketGuard, Copilot and Tiller are EveryDollar alternatives. EveryDollar Premium lists $79.99 a year ($6.67 a month) after a 14-day trial, against $74.99 a year at PocketGuard, $99 at Tiller, $99.99 at Monarch Core, $109 at YNAB and $109 at Copilot.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "everydollar alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"everydollar alternatives\" checked 2026-12-13."
- **Why New Page / Angle:** No existing site route covers /alternatives/everydollar/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "YNAB, Monarch, PocketGuard, Copilot and Tiller are EveryDollar alternatives. EveryDollar Premium lists $79.99 a year ($6.67 a month) after a 14-day trial, against $74.99 a year at PocketGuard, $99 at Tiller, $99.99 at Monarch Core, $109 at YNAB and $109 at Copilot."

## Eligible Internal & Testing Evidence Pool for Page Type `alternatives-evaluation` (Unranked — Choose Best Option or Combine Multiple)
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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/everydollar/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/budget/zero-based-budget-calculator",
    "title": "Zero-Based Budget Calculator",
    "placementInstruction": "Link and call out `/budget/zero-based-budget-calculator` (Zero-Based Budget Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/budget",
    "title": "Budget",
    "placementInstruction": "Link and call out `/budget` (Budget) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/car-affordability-calculator",
    "title": "Car Affordability Calculator: How Much Car Can I Afford?",
    "placementInstruction": "Link and call out `/auto-loan/car-affordability-calculator` (Car Affordability Calculator: How Much Car Can I Afford?) prominently near your top-half scenario table so readers can test their own numbers."
  }
]
```

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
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
1. **Best EveryDollar Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **YNAB: Pricing, Caps, and Tradeoffs vs. EveryDollar** — Verified YNAB tiers, hard limits, ideal fit, and where EveryDollar still wins
3. **Monarch: Pricing, Caps, and Tradeoffs vs. EveryDollar** — Verified Monarch tiers, hard limits, ideal fit, and where EveryDollar still wins
4. **PocketGuard: Pricing, Caps, and Tradeoffs vs. EveryDollar** — Verified PocketGuard tiers, hard limits, ideal fit, and where EveryDollar still wins
5. **Copilot: Pricing, Caps, and Tradeoffs vs. EveryDollar** — Verified Copilot tiers, hard limits, ideal fit, and where EveryDollar still wins
6. **Tiller: Pricing, Caps, and Tradeoffs vs. EveryDollar** — Verified Tiller tiers, hard limits, ideal fit, and where EveryDollar still wins
7. **How to Choose a EveryDollar Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When EveryDollar Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/everydollar/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/everydollar/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "ec29dd233e518e633c48cfdd02fa0bf663ef12d81763c4c2b439cbca4fba6bc4"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/everydollar/",
  "readerQuestion": "What can I use instead of EveryDollar for budgeting? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-13/mindmap/approval-manifest.json",
      "sha256": "d2d0f2ce10a4350a0ef731d750151ab4df8699c6e1fb1c0dd50c07e0e84d78d0"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-13/mindmap/chart-review.json",
      "sha256": "744abf577deb26c396aee12bc3d6c0b80e127f205fcd4ab8f52650288647718e"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing EveryDollar options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Three pre-computed team/workload scenarios answer the switching math faster without widget friction."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static scannable tables communicate pricing thresholds immediately."
    }
  },
  "basis": "modeled",
  "decisionGap": "Published pricing pages list per-plan sticker rates in isolation without modeling seat scaling, volume overages, or add-on break-even thresholds across EveryDollar and its top alternatives.",
  "finding": "YNAB, Monarch, PocketGuard, Copilot and Tiller are EveryDollar alternatives. EveryDollar Premium lists $79.99 a year ($6.67 a month) after a 14-day trial, against $74.99 a year at PocketGuard, $99 at Tiller, $99.99 at Monarch Core, $109 at YNAB and $109 at Copilot.",
  "conditions": "Applies to published self-serve USD/EUR rates converted at parity as of the verification date on annual billing unless noted.",
  "whatWouldChange": "A reduction in EveryDollar add-on or overage pricing, or removal of free/starter tier allowances on competing platforms, would shift the break-even threshold.",
  "method": "Deterministic total-cost-of-ownership calculation across 3 standardized team/usage scenarios using published base fees, per-seat charges, included volume caps, overage blocks, and mandatory channel add-ons.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes negotiated enterprise discounts, implementation labor, and third-party telephony/LLM API pass-through usage outside published plan allowances.",
  "counterexample": "EveryDollar Premium is not the cheapest annual plan: PocketGuard lists $74.99 a year, though EveryDollar's $79.99 is only $5 more. Skip a switch if you are happy with EveryDollar's zero-based method, and skip it if you want its monthly billing at $17.99 to stay short, since YNAB lists $14.99 and Monarch Core $14.99 on a monthly plan.",
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-13/mindmap/evidence/everydollar/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-13/mindmap/evidence/everydollar/model.py",
      "sha256": "440d9f46bbf5da933725afb4358633316c8befa57e35eadf6974cac393e2eaa5"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-13/mindmap/research/sources/everydollar-vendors.json",
        "sha256": "b673ae679b075999ef0a6449013be317e7578ca24fab91523ab4483e17e1b450"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-13/mindmap/evidence/everydollar/output.json",
      "sha256": "08bd04ba8ef75321a8b4335ff4a45fd7a31c7f08ba7a6efe6546cbb4de169e01"
    }
  },
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-13/mindmap/evidence/everydollar/cases.json",
    "sha256": "783afeeffa9dc04de0b0f8baa5ecae56c39fcb6b7f53ed3855fec8c86dfd215d"
  },
  "caseDecisions": "Evaluated retrieved _approved-cases.json candidates; relied on deterministic vendor-rate scenario modeling and publisher catalog context without claiming unverified client outcomes.",
  "caseUses": [],
  "comparisons": [
    {
      "kind": "public-data",
      "status": "used",
      "basis": "modeled",
      "reason": "Multi-vendor published pricing tiers and usage caps directly govern switching TCO.",
      "scope": "Published self-serve tiers across 6 compared vendors as of 2026-12-13.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-13/mindmap/evidence/everydollar/comparison-plan.json",
        "sha256": "8356783d9eeb4cc3265778259eb2961b771d48e6b2b078fcab00bcf311cd2a90"
      },
      "coveredItems": [
        "EveryDollar",
        "YNAB",
        "Monarch",
        "PocketGuard",
        "Copilot",
        "Tiller"
      ],
      "excludedItems": {},
      "sources": [
        {
          "item": "EveryDollar",
          "url": "https://www.ramseysolutions.com/ramseyplus/everydollar",
          "checkedAt": "2026-12-13T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-13/mindmap/research/sources/everydollar-vendors.json",
            "sha256": "b673ae679b075999ef0a6449013be317e7578ca24fab91523ab4483e17e1b450"
          },
          "extractedFacts": "EveryDollar (EveryDollar Premium): base=$6.6658/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: people who want zero-based budgeting with a Ramsey-style plan. Features/Notes: Start for free; Premium $79.99 a year ($6.67 a month) or $17.99 a month after a 14-day free trial; $79.99 for 12 months, $159.98 for 24 and $239.97 for 36."
        },
        {
          "item": "YNAB",
          "url": "https://ynab.com/pricing",
          "checkedAt": "2026-12-13T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-13/mindmap/research/sources/everydollar-vendors.json",
            "sha256": "b673ae679b075999ef0a6449013be317e7578ca24fab91523ab4483e17e1b450"
          },
          "extractedFacts": "YNAB (YNAB annual): base=$9.0833/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: people who want a give-every-dollar-a-job method with a long trial. Features/Notes: $109 a year ($9.08 a month) or $14.99 a month; 34-day free trial; one subscription shares with up to six people; $109 for 12 months, $218 for 24 and $327 for 36."
        },
        {
          "item": "Monarch",
          "url": "https://www.monarchmoney.com/pricing",
          "checkedAt": "2026-12-13T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-13/mindmap/research/sources/everydollar-vendors.json",
            "sha256": "b673ae679b075999ef0a6449013be317e7578ca24fab91523ab4483e17e1b450"
          },
          "extractedFacts": "Monarch (Monarch Core): base=$8.3325/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: people who want a feature-rich, ad-free budgeting and net-worth app. Features/Notes: Core $99.99 a year or $14.99 a month; Plus $199.99 a year; first week free with a money-back guarantee; $99.99 for 12 months, $199.98 for 24 and $299.97 for 36."
        },
        {
          "item": "PocketGuard",
          "url": "https://pocketguard.com/pricing/",
          "checkedAt": "2026-12-13T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-13/mindmap/research/sources/everydollar-vendors.json",
            "sha256": "b673ae679b075999ef0a6449013be317e7578ca24fab91523ab4483e17e1b450"
          },
          "extractedFacts": "PocketGuard (PocketGuard Plus annual): base=$6.2492/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: people who want a low-cost app that shows what is safe to spend. Features/Notes: $74.99 a year ($6.25 a month), $12.99 a month or $149.99 lifetime; 7-day free trial; $74.99 for 12 months, $149.98 for 24 and $224.97 for 36."
        },
        {
          "item": "Copilot",
          "url": "https://www.copilot.money/pricing",
          "checkedAt": "2026-12-13T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-13/mindmap/research/sources/everydollar-vendors.json",
            "sha256": "b673ae679b075999ef0a6449013be317e7578ca24fab91523ab4483e17e1b450"
          },
          "extractedFacts": "Copilot (Copilot yearly): base=$9.0833/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: people on Apple devices who want one plan with no tiers. Features/Notes: $109 billed yearly, listed instead of $119, or $9 a month equivalent; iPhone, iPad, Mac and Web; $109 for 12 months, $218 for 24 and $327 for 36."
        },
        {
          "item": "Tiller",
          "url": "https://tiller.com/pricing",
          "checkedAt": "2026-12-13T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-13/mindmap/research/sources/everydollar-vendors.json",
            "sha256": "b673ae679b075999ef0a6449013be317e7578ca24fab91523ab4483e17e1b450"
          },
          "extractedFacts": "Tiller (Tiller): base=$8.25/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: people who want bank data feeding a spreadsheet they own. Features/Notes: $99 a year after a 30-day free trial; syncs accounts into Google Sheets or Excel; $99 for 12 months, $198 for 24 and $297 for 36."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-13/mindmap/research/sources/everydollar-vendors.json",
      "sha256": "b673ae679b075999ef0a6449013be317e7578ca24fab91523ab4483e17e1b450"
    }
  ]
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "subject": "EveryDollar",
  "scenarioCount": 3,
  "scenarios": [
    {
      "scenario": "12 months on the annual plan",
      "seats": 1,
      "monthlyVolume": 0,
      "requiresAddon": false,
      "lowestCostVendor": "PocketGuard",
      "lowestMonthlyUsd": 6.25,
      "lowestAnnualUsd": 75.0,
      "quotes": {
        "EveryDollar": {
          "monthlyUsd": 6.67,
          "annualUsd": 80.04,
          "unitOverageUsd": 0.0,
          "plan": "EveryDollar Premium",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "YNAB": {
          "monthlyUsd": 9.08,
          "annualUsd": 108.96,
          "unitOverageUsd": 0.0,
          "plan": "YNAB annual",
          "savingsVsSubjectMonthlyUsd": -2.41,
          "savingsVsSubjectAnnualUsd": -28.92
        },
        "Monarch": {
          "monthlyUsd": 8.33,
          "annualUsd": 99.96,
          "unitOverageUsd": 0.0,
          "plan": "Monarch Core",
          "savingsVsSubjectMonthlyUsd": -1.66,
          "savingsVsSubjectAnnualUsd": -19.92
        },
        "PocketGuard": {
          "monthlyUsd": 6.25,
          "annualUsd": 75.0,
          "unitOverageUsd": 0.0,
          "plan": "PocketGuard Plus annual",
          "savingsVsSubjectMonthlyUsd": 0.42,
          "savingsVsSubjectAnnualUsd": 5.04
        },
        "Copilot": {
          "monthlyUsd": 9.08,
          "annualUsd": 108.96,
          "unitOverageUsd": 0.0,
          "plan": "Copilot yearly",
          "savingsVsSubjectMonthlyUsd": -2.41,
          "savingsVsSubjectAnnualUsd": -28.92
        },
        "Tiller": {
          "monthlyUsd": 8.25,
          "annualUsd": 99.0,
          "unitOverageUsd": 0.0,
          "plan": "Tiller",
          "savingsVsSubjectMonthlyUsd": -1.58,
          "savingsVsSubjectAnnualUsd": -18.96
        }
      }
    },
    {
      "scenario": "24 months on the annual plan",
      "seats": 1,
      "monthlyVolume": 0,
      "requiresAddon": false,
      "lowestCostVendor": "PocketGuard",
      "lowestMonthlyUsd": 6.25,
      "lowestAnnualUsd": 75.0,
      "quotes": {
        "EveryDollar": {
          "monthlyUsd": 6.67,
          "annualUsd": 80.04,
          "unitOverageUsd": 0.0,
          "plan": "EveryDollar Premium",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "YNAB": {
          "monthlyUsd": 9.08,
          "annualUsd": 108.96,
          "unitOverageUsd": 0.0,
          "plan": "YNAB annual",
          "savingsVsSubjectMonthlyUsd": -2.41,
          "savingsVsSubjectAnnualUsd": -28.92
        },
        "Monarch": {
          "monthlyUsd": 8.33,
          "annualUsd": 99.96,
          "unitOverageUsd": 0.0,
          "plan": "Monarch Core",
          "savingsVsSubjectMonthlyUsd": -1.66,
          "savingsVsSubjectAnnualUsd": -19.92
        },
        "PocketGuard": {
          "monthlyUsd": 6.25,
          "annualUsd": 75.0,
          "unitOverageUsd": 0.0,
          "plan": "PocketGuard Plus annual",
          "savingsVsSubjectMonthlyUsd": 0.42,
          "savingsVsSubjectAnnualUsd": 5.04
        },
        "Copilot": {
          "monthlyUsd": 9.08,
          "annualUsd": 108.96,
          "unitOverageUsd": 0.0,
          "plan": "Copilot yearly",
          "savingsVsSubjectMonthlyUsd": -2.41,
          "savingsVsSubjectAnnualUsd": -28.92
        },
        "Tiller": {
          "monthlyUsd": 8.25,
          "annualUsd": 99.0,
          "unitOverageUsd": 0.0,
          "plan": "Tiller",
          "savingsVsSubjectMonthlyUsd": -1.58,
          "savingsVsSubjectAnnualUsd": -18.96
        }
      }
    },
    {
      "scenario": "36 months on the annual plan",
      "seats": 1,
      "monthlyVolume": 0,
      "requiresAddon": false,
      "lowestCostVendor": "PocketGuard",
      "lowestMonthlyUsd": 6.25,
      "lowestAnnualUsd": 75.0,
      "quotes": {
        "EveryDollar": {
          "monthlyUsd": 6.67,
          "annualUsd": 80.04,
          "unitOverageUsd": 0.0,
          "plan": "EveryDollar Premium",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "YNAB": {
          "monthlyUsd": 9.08,
          "annualUsd": 108.96,
          "unitOverageUsd": 0.0,
          "plan": "YNAB annual",
          "savingsVsSubjectMonthlyUsd": -2.41,
          "savingsVsSubjectAnnualUsd": -28.92
        },
        "Monarch": {
          "monthlyUsd": 8.33,
          "annualUsd": 99.96,
          "unitOverageUsd": 0.0,
          "plan": "Monarch Core",
          "savingsVsSubjectMonthlyUsd": -1.66,
          "savingsVsSubjectAnnualUsd": -19.92
        },
        "PocketGuard": {
          "monthlyUsd": 6.25,
          "annualUsd": 75.0,
          "unitOverageUsd": 0.0,
          "plan": "PocketGuard Plus annual",
          "savingsVsSubjectMonthlyUsd": 0.42,
          "savingsVsSubjectAnnualUsd": 5.04
        },
        "Copilot": {
          "monthlyUsd": 9.08,
          "annualUsd": 108.96,
          "unitOverageUsd": 0.0,
          "plan": "Copilot yearly",
          "savingsVsSubjectMonthlyUsd": -2.41,
          "savingsVsSubjectAnnualUsd": -28.92
        },
        "Tiller": {
          "monthlyUsd": 8.25,
          "annualUsd": 99.0,
          "unitOverageUsd": 0.0,
          "plan": "Tiller",
          "savingsVsSubjectMonthlyUsd": -1.58,
          "savingsVsSubjectAnnualUsd": -18.96
        }
      }
    }
  ]
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-13/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-13

1. Target `/alternatives/best-egg/` — Best Egg Alternatives: Loan Fees and APRs Compared: What can I use instead of Best Egg for a personal loan? [verb-only — no PAA, no completions]
2. Target `/alternatives/everydollar/` — EveryDollar Alternatives: Budget App Prices Compared: What can I use instead of EveryDollar for budgeting? [verb-only — no PAA, no completions]
3. Target `/alternatives/wells-fargo/` — Wells Fargo Alternatives: Checking Fees Compared: What can I use instead of Wells Fargo for a checking account? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-13/mindmap/research/sources/everydollar-vendors.json`
```
{
  "retrievedAt": "2026-12-13T00:00:00Z",
  "subject": "EveryDollar",
  "officialUrl": "https://www.ramseysolutions.com/ramseyplus/everydollar",
  "vendors": [
    {
      "name": "EveryDollar",
      "planName": "EveryDollar Premium",
      "baseMonthlyUsd": 6.6658,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want zero-based budgeting with a Ramsey-style plan",
      "notes": "Start for free; Premium $79.99 a year ($6.67 a month) or $17.99 a month after a 14-day free trial; $79.99 for 12 months, $159.98 for 24 and $239.97 for 36",
      "limits": "",
      "sourceUrl": "https://www.ramseysolutions.com/ramseyplus/everydollar",
      "modeled": true
    },
    {
      "name": "YNAB",
      "planName": "YNAB annual",
      "baseMonthlyUsd": 9.0833,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want a give-every-dollar-a-job method with a long trial",
      "notes": "$109 a year ($9.08 a month) or $14.99 a month; 34-day free trial; one subscription shares with up to six people; $109 for 12 months, $218 for 24 and $327 for 36",
      "limits": "",
      "sourceUrl": "https://ynab.com/pricing",
      "modeled": true
    },
    {
      "name": "Monarch",
      "planName": "Monarch Core",
      "baseMonthlyUsd": 8.3325,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want a feature-rich, ad-free budgeting and net-worth app",
      "notes": "Core $99.99 a year or $14.99 a month; Plus $199.99 a year; first week free with a money-back guarantee; $99.99 for 12 months, $199.98 for 24 and $299.97 for 36",
      "limits": "",
      "sourceUrl": "https://www.monarchmoney.com/pricing",
      "modeled": true
    },
    {
      "name": "PocketGuard",
      "planName": "PocketGuard Plus annual",
      "baseMonthlyUsd": 6.2492,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want a low-cost app that shows what is safe to spend",
      "notes": "$74.99 a year ($6.25 a month), $12.99 a month or $149.99 lifetime; 7-day free trial; $74.99 for 12 months, $149.98 for 24 and $224.97 for 36",
      "limits": "",
      "sourceUrl": "https://pocketguard.com/pricing/",
      "modeled": true
    },
    {
      "name": "Copilot",
      "planName": "Copilot yearly",
      "baseMonthlyUsd": 9.0833,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people on Apple devices who want one plan with no tiers",
      "notes": "$109 billed yearly, listed instead of $119, or $9 a month equivalent; iPhone, iPad, Mac and Web; $109 for 12 months, $218 for 24 and $327 for 36",
      "limits": "",
      "sourceUrl": "https://www.copilot.money/pricing",
      "modeled": true
    },
    {
      "name": "Tiller",
      "planName": "Tiller",
      "baseMonthlyUsd": 8.25,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want bank data feeding a spreadsheet they own",
      "notes": "$99 a year after a 30-day free trial; syncs accounts into Google Sheets or Excel; $99 for 12 months, $198 for 24 and $297
```
### `reports/alternatives-daily/2026-12-13/mindmap/research/sources/wells-fargo-vendors.json`
```
{
  "retrievedAt": "2026-12-13T00:00:00Z",
  "subject": "Wells Fargo",
  "officialUrl": "https://www.wellsfargo.com/checking/",
  "vendors": [
    {
      "name": "Wells Fargo",
      "planName": "Everyday Checking",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 15,
      "bestFit": "people who want a branch-based bank and can meet a fee waiver",
      "notes": "Everyday Checking $15 or $0 monthly service fee; waived with $1,500 minimum daily balance, $500 or more in qualifying electronic deposits, age 17 to 24, or $5,000 in combined balances; Clear Access Banking $5 or $0, Prime Checking $25 or $0, Premier Checking $35 or $0; $180 a year if the $15 fee is never waived",
      "limits": "",
      "sourceUrl": "https://www.wellsfargo.com/checking/everyday/",
      "modeled": true
    },
    {
      "name": "Capital One 360",
      "planName": "360 Checking",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want no fees, no minimums and a large fee-free ATM network",
      "notes": "No monthly fees, no minimum balance, no overdraft fees; 70,000+ fee-free Capital One, MoneyPass and Allpoint ATMs",
      "limits": "",
      "sourceUrl": "https://www.capitalone.com/bank/checking-accounts/online-checking-account/",
      "modeled": true
    },
    {
      "name": "Discover",
      "planName": "Discover Checking",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want no fees, no minimums and no overdraft fees",
      "notes": "No fees, no minimums and no overdraft fees stated on its online banking page",
      "limits": "",
      "sourceUrl": "https://www.discover.com/online-banking/",
      "modeled": true
    },
    {
      "name": "SoFi",
      "planName": "SoFi Checking and Savings",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want no account fees and a direct-deposit savings rate",
      "notes": "No account, service or maintenance fees on SoFi Checking and Savings; fees on outgoing wires, Instant Transfers and global remittance transfers; 55,000+ Allpoint ATMs; 3.30% APY on savings with eligible direct deposit as of 10/20/26",
      "limits": "",
      "sourceUrl": "https://www.sofi.com/banking/",
      "modeled": true
    },
    {
      "name": "Ally",
      "planName": "Ally Spending Account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want no monthly maintenance fees and ATM fee reimbursements",
      "notes": "No monthly maintenance fees or minimum opening deposit; free at Allpoint and MoneyPass ATMs plus reimbursements up to $10 per statement cycle at other ATMs",
      "limits": "",
      "sourceUrl": "https://www.ally.com/bank/",
      "modeled": true
    },
    {
      "name": "Chase",
      "planName": "Chase Total Checking",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 15,
      "bestFit": "people who want a large branch netw
```
