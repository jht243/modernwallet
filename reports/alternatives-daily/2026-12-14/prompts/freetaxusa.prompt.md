# Approved Page Assignment: `/alternatives/freetaxusa/` (`freetaxusa`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** FreeTaxUSA Alternatives 2026: Tax Software Prices Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of FreeTaxUSA? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** TurboTax, TaxAct, TaxSlayer, OLT and IRS Free File are FreeTaxUSA alternatives. FreeTaxUSA lists $0 federal and $15.99 per state.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "freetaxusa alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"freetaxusa alternatives\" checked 2026-12-14."
- **Why New Page / Angle:** No existing site route covers /alternatives/freetaxusa/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "TurboTax, TaxAct, TaxSlayer, OLT and IRS Free File are FreeTaxUSA alternatives. FreeTaxUSA lists $0 federal and $15.99 per state."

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
  - Intelligence Analyst, U.S. Department of Homeland Security (2011-2012): evidence-based conflict analysis supporting FBI/DHS agents, federal agencies, and U.S. courts
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/freetaxusa/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/estate-planning/estate-tax-calculator",
    "title": "Estate Tax Calculator: Federal + State Exposure for 2026",
    "placementInstruction": "Link and call out `/estate-planning/estate-tax-calculator` (Estate Tax Calculator: Federal + State Exposure for 2026) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/car-affordability-calculator",
    "title": "Car Affordability Calculator: How Much Car Can I Afford?",
    "placementInstruction": "Link and call out `/auto-loan/car-affordability-calculator` (Car Affordability Calculator: How Much Car Can I Afford?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/investing/how-much-can-i-withdraw-calculator",
    "title": "How Much Can I Withdraw in Retirement?",
    "placementInstruction": "Link and call out `/investing/how-much-can-i-withdraw-calculator` (How Much Can I Withdraw in Retirement?) prominently near your top-half scenario table so readers can test their own numbers."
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
1. **Best FreeTaxUSA Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **TurboTax: Pricing, Caps, and Tradeoffs vs. FreeTaxUSA** — Verified TurboTax tiers, hard limits, ideal fit, and where FreeTaxUSA still wins
3. **TaxAct: Pricing, Caps, and Tradeoffs vs. FreeTaxUSA** — Verified TaxAct tiers, hard limits, ideal fit, and where FreeTaxUSA still wins
4. **TaxSlayer: Pricing, Caps, and Tradeoffs vs. FreeTaxUSA** — Verified TaxSlayer tiers, hard limits, ideal fit, and where FreeTaxUSA still wins
5. **OLT: Pricing, Caps, and Tradeoffs vs. FreeTaxUSA** — Verified OLT tiers, hard limits, ideal fit, and where FreeTaxUSA still wins
6. **IRS Free File: Pricing, Caps, and Tradeoffs vs. FreeTaxUSA** — Verified IRS Free File tiers, hard limits, ideal fit, and where FreeTaxUSA still wins
7. **How to Choose a FreeTaxUSA Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When FreeTaxUSA Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/freetaxusa/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/freetaxusa/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "ec29dd233e518e633c48cfdd02fa0bf663ef12d81763c4c2b439cbca4fba6bc4"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/freetaxusa/",
  "readerQuestion": "What can I use instead of FreeTaxUSA? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/approval-manifest.json",
      "sha256": "33a3b834022b6088014c01c80e41880e94ad4d4871528de9e4ec8e1de96f6a53"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/chart-review.json",
      "sha256": "12b27995c940b23e270c4328ccd31d562ea46e12af62568594ca845c4dddf3c7"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing FreeTaxUSA options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across FreeTaxUSA, TurboTax, TaxAct.",
  "finding": "TurboTax, TaxAct, TaxSlayer, OLT and IRS Free File are FreeTaxUSA alternatives. FreeTaxUSA lists $0 federal and $15.99 per state.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-14.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among FreeTaxUSA, TurboTax, TaxAct shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "Walk away from FreeTaxUSA if your return qualifies for TaxSlayer Simply Free, which includes one state at $0.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/freetaxusa/cases.json",
    "sha256": "e946fad537ddf59e13a075b5c56ad1b5a2631cfecdadfc3fdc3cc96a804de50e"
  },
  "caseSearchContext": [],
  "caseDecisions": "Searched first-party catalog for relevant anonymous operator/client context; numerical rankings rely strictly on verified pricing/benchmark artifacts.",
  "caseUses": [],
  "comparisons": [
    {
      "kind": "public-data",
      "status": "used",
      "basis": "modeled",
      "reason": "Published pricing tiers, plan caps, and token rates directly determine total workload cost and break-even thresholds.",
      "scope": "Verified public self-serve pricing across 5 of 6 compared options on 2026-12-14.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/freetaxusa/public-comparison-plan.json",
        "sha256": "2555cb4db6cd78d155684479c1d747a5f17c7501504808636987e3faada7faaf"
      },
      "coveredItems": [
        "FreeTaxUSA",
        "TaxAct",
        "TaxSlayer",
        "OLT",
        "IRS Free File"
      ],
      "excludedItems": {
        "TurboTax": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "FreeTaxUSA",
          "url": "https://www.freetaxusa.com/pricing",
          "checkedAt": "2026-12-14T16:40:04Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/freetaxusa-benchmark-vendors.json",
            "sha256": "60d36abbd8f946f50730f4a7bfb13b8cc44483e26d976d67d2aedbd7b2a65497"
          },
          "extractedFacts": "FreeTaxUSA (FreeTaxUSA): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "TaxAct",
          "url": "https://www.taxact.com/",
          "checkedAt": "2026-12-14T16:40:04Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/freetaxusa-benchmark-vendors.json",
            "sha256": "60d36abbd8f946f50730f4a7bfb13b8cc44483e26d976d67d2aedbd7b2a65497"
          },
          "extractedFacts": "TaxAct (TaxAct Premier): base=$52.99/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "TaxSlayer",
          "url": "https://www.taxslayer.com/",
          "checkedAt": "2026-12-14T16:40:04Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/freetaxusa-benchmark-vendors.json",
            "sha256": "60d36abbd8f946f50730f4a7bfb13b8cc44483e26d976d67d2aedbd7b2a65497"
          },
          "extractedFacts": "TaxSlayer (TaxSlayer Premium): base=$39.99/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "OLT",
          "url": "https://www.olt.com/",
          "checkedAt": "2026-12-14T16:40:04Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/freetaxusa-benchmark-vendors.json",
            "sha256": "60d36abbd8f946f50730f4a7bfb13b8cc44483e26d976d67d2aedbd7b2a65497"
          },
          "extractedFacts": "OLT (OLT Free Edition): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "IRS Free File",
          "url": "https://www.irs.gov/filing/free-file-do-your-federal-taxes-for-free",
          "checkedAt": "2026-12-14T16:40:04Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/freetaxusa-benchmark-vendors.json",
            "sha256": "60d36abbd8f946f50730f4a7bfb13b8cc44483e26d976d67d2aedbd7b2a65497"
          },
          "extractedFacts": "IRS Free File (IRS Free File): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/freetaxusa-benchmark-vendors.json",
      "sha256": "60d36abbd8f946f50730f4a7bfb13b8cc44483e26d976d67d2aedbd7b2a65497"
    },
    {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/freetaxusa/benchmark-inputs.json",
      "sha256": "bcd6ce9af278e1351fc68ed68070f5b750c76852033aa635d777ef8e1378adda"
    },
    {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/freetaxusa/public-comparison-plan.json",
      "sha256": "2555cb4db6cd78d155684479c1d747a5f17c7501504808636987e3faada7faaf"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-14/mindmap/evidence/freetaxusa/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/freetaxusa/model.py",
      "sha256": "18cf8645284979555faeeae399623fbf1bae95f1afe6661e9683db4ad048539b"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/freetaxusa/benchmark-inputs.json",
        "sha256": "bcd6ce9af278e1351fc68ed68070f5b750c76852033aa635d777ef8e1378adda"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/freetaxusa/output.json",
      "sha256": "7d7151090cd8bbd0c037b4d4d2e5ae9079b637d9b54827918eccb907118afb6c"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "FreeTaxUSA",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "FreeTaxUSA"
  ],
  "scenarios": [
    {
      "scenario": "Simple W-2 return, 1 state",
      "lowestCostVendor": "FreeTaxUSA",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "FreeTaxUSA": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "FreeTaxUSA",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "TaxAct": {
          "monthlyUsd": 52.99,
          "annualUsd": 635.88,
          "plan": "TaxAct Premier",
          "savingsVsSubjectMonthlyUsd": -52.99,
          "savingsVsSubjectAnnualUsd": -635.88
        },
        "TaxSlayer": {
          "monthlyUsd": 39.99,
          "annualUsd": 479.88,
          "plan": "TaxSlayer Premium",
          "savingsVsSubjectMonthlyUsd": -39.99,
          "savingsVsSubjectAnnualUsd": -479.88
        },
        "OLT": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "OLT Free Edition",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "IRS Free File": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "IRS Free File",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        }
      }
    },
    {
      "scenario": "Home ownership, 1 state",
      "lowestCostVendor": "FreeTaxUSA",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "FreeTaxUSA": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "FreeTaxUSA",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "TaxAct": {
          "monthlyUsd": 52.99,
          "annualUsd": 635.88,
          "plan": "TaxAct Premier",
          "savingsVsSubjectMonthlyUsd": -52.99,
          "savingsVsSubjectAnnualUsd": -635.88
        },
        "TaxSlayer": {
          "monthlyUsd": 39.99,
          "annualUsd": 479.88,
          "plan": "TaxSlayer Premium",
          "savingsVsSubjectMonthlyUsd": -39.99,
          "savingsVsSubjectAnnualUsd": -479.88
        },
        "OLT": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "OLT Free Edition",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "IRS Free File": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "IRS Free File",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        }
      }
    },
    {
      "scenario": "Investments and rental, 1 state",
      "lowestCostVendor": "FreeTaxUSA",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "FreeTaxUSA": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "FreeTaxUSA",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "TaxAct": {
          "monthlyUsd": 52.99,
          "annualUsd": 635.88,
          "plan": "TaxAct Premier",
          "savingsVsSubjectMonthlyUsd": -52.99,
          "savingsVsSubjectAnnualUsd": -635.88
        },
        "TaxSlayer": {
          "monthlyUsd": 39.99,
          "annualUsd": 479.88,
          "plan": "TaxSlayer Premium",
          "savingsVsSubjectMonthlyUsd": -39.99,
          "savingsVsSubjectAnnualUsd": -479.88
        },
        "OLT": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "OLT Free Edition",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "IRS Free File": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "IRS Free File",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "FreeTaxUSA",
      "TaxAct",
      "TaxSlayer",
      "OLT",
      "IRS Free File",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "Simple W-2 return, 1 state",
        "$0.00/mo",
        "$52.99/mo",
        "$39.99/mo",
        "$0.00/mo",
        "$0.00/mo",
        "FreeTaxUSA ($0.00/mo)"
      ],
      [
        "Home ownership, 1 state",
        "$0.00/mo",
        "$52.99/mo",
        "$39.99/mo",
        "$0.00/mo",
        "$0.00/mo",
        "FreeTaxUSA ($0.00/mo)"
      ],
      [
        "Investments and rental, 1 state",
        "$0.00/mo",
        "$52.99/mo",
        "$39.99/mo",
        "$0.00/mo",
        "$0.00/mo",
        "FreeTaxUSA ($0.00/mo)"
      ]
    ]
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-14/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-14

1. Target `/alternatives/rho/` — Rho Alternatives 2026: Business Banking Fees Compared: What can I use instead of Rho for business banking? [verb-only — no PAA, no completions]
2. Target `/alternatives/optima-tax-relief/` — Optima Tax Relief Alternatives: Fees and Options Compared: What can I use instead of Optima Tax Relief? [verb-only — no PAA, no completions]
3. Target `/alternatives/freetaxusa/` — FreeTaxUSA Alternatives 2026: Tax Software Prices Compared: What can I use instead of FreeTaxUSA? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-14/mindmap/research/sources/freetaxusa-vendors.json`
```
{
  "retrievedAt": "2026-12-14T00:00:00Z",
  "subject": "FreeTaxUSA",
  "officialUrl": "https://www.freetaxusa.com/",
  "vendors": [
    {
      "name": "FreeTaxUSA",
      "planName": "FreeTaxUSA",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 15.99,
      "bestFit": "free federal at any complexity",
      "notes": "$0 federal; $15.99 per state",
      "limits": "",
      "sourceUrl": "https://www.freetaxusa.com/pricing",
      "modeled": true
    },
    {
      "name": "TurboTax",
      "planName": "TurboTax DIY",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "expert help available",
      "notes": "Free Edition $0; DIY $0 to $99",
      "limits": "",
      "sourceUrl": "https://turbotax.intuit.com/personal-taxes/online/",
      "modeled": false
    },
    {
      "name": "TaxAct",
      "planName": "TaxAct Premier",
      "baseMonthlyUsd": 52.99,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "tiered software",
      "notes": "Free $0; Deluxe $20.99; Premier $52.99; Self-Employed $79.99",
      "limits": "",
      "sourceUrl": "https://www.taxact.com/",
      "modeled": true
    },
    {
      "name": "TaxSlayer",
      "planName": "TaxSlayer Premium",
      "baseMonthlyUsd": 39.99,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "simple returns free",
      "notes": "Simply Free $0 incl state; Classic $19.99; Premium $39.99",
      "limits": "",
      "sourceUrl": "https://www.taxslayer.com/",
      "modeled": true
    },
    {
      "name": "OLT",
      "planName": "OLT Free Edition",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 9.95,
      "bestFit": "low state fee",
      "notes": "$0 federal; $9.95 state",
      "limits": "",
      "sourceUrl": "https://www.olt.com/",
      "modeled": true
    },
    {
      "name": "IRS Free File",
      "planName": "IRS Free File",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "AGI $95,000 or less",
      "notes": "$0 federal; closed until January 2027",
      "limits": "",
      "sourceUrl": "https://www.irs.gov/filing/free-file-do-your-federal-taxes-for-free",
      "modeled": true
    }
  ],
  "scenarios": [
    {
      "name": "Simple W-2 return, 1 state",
      "seats": 1,
      "monthlyVolume": 0
    },
    {
      "name": "Home ownership, 1 state",
      "seats": 1,
      "monthlyVolume": 0
    },
    {
      "name": "Investments and rental, 1 state",
      "seats": 1,
      "monthlyVolume": 0
    }
  ],
  "notes": []
}

```
### `reports/alternatives-daily/2026-12-14/mindmap/research/sources/freetaxusa-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-14T16:40:04Z",
  "route": "/alternatives/freetaxusa/",
  "subject": "FreeTaxUSA",
  "officialUrl": "https://www.freetaxusa.com/",
  "vendors": [
    {
      "name": "FreeTaxUSA",
      "planName": "FreeTaxUSA",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 15.99,
      "bestFit": "free federal at any complexity",
      "notes": "$0 federal; $15.99 per state",
      "limits": "",
      "sourceUrl": "https://www.freetaxusa.com/pricing",
      "modeled": true
    },
    {
      "name": "TurboTax",
      "planName": "TurboTax DIY",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "expert help available",
      "notes": "Free Edition $0; DIY $0 to $99",
      "limits": "",
      "sourceUrl": "https://turbotax.intuit.com/personal-taxes/online/",
      "modeled": false
    },
    {
      "name": "TaxAct",
      "planName": "TaxAct Premier",
      "baseMonthlyUsd": 52.99,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "tiered software",
      "notes": "Free $0; Deluxe $20.99; Premier $52.99; Self-Employed $79.99",
      "limits": "",
      "sourceUrl": "https://www.taxact.com/",
      "modeled": true
    },
    {
      "name": "TaxSlayer",
      "planName": "TaxSlayer Premium",
      "baseMonthlyUsd": 39.99,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "simple returns free",
      "notes": "Simply Free $0 incl state; Classic $19.99; Premium $39.99",
      "limits": "",
      "sourceUrl": "https://www.taxslayer.com/",
      "modeled": true
    },
    {
      "name": "OLT",
      "planName": "OLT Free Edition",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 9.95,
      "bestFit": "low state fee",
      "notes": "$0 federal; $9.95 state",
      "limits": "",
      "sourceUrl": "https://www.olt.com/",
      "modeled": true
    },
    {
      "name": "IRS Free File",
      "planName": "IRS Free File",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "AGI $95,000 or less",
      "notes": "$0 federal; closed until January 2027",
      "limits": "",
      "sourceUrl": "https://www.irs.gov/filing/free-file-do-your-federal-taxes-for-free",
      "modeled": true
    }
  ],
  "scenarios": [
    {
      "name": "Simple W-2 return, 1 state",
      "seats": 1,
      "monthlyVolume": 0
    },
    {
      "name": "Home ownership, 1 state",
      "seats": 1,
      "monthlyVolume": 0
    },
    {
      "name": "Investments and rental, 1 state",
      "seats": 1,
      "monthlyVolume": 0
    }
  ]
}

```
### `reports/alternatives-daily/2026-12-14/mindmap/research/sources/optima-tax-relief-vendors.json`
```
{
  "retrievedAt": "2026-12-14T00:00:00Z",
  "subject": "Optima Tax Relief",
  "officialUrl": "https://optimataxrelief.com/",
  "vendors": [
    {
      "name": "Optima Tax Relief",
      "planName": "Optima Tax Relief",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people wanting a firm to handle a case",
      "notes": "Quote-based; no public price",
      "limits": "",
      "sourceUrl": "https://optimataxrelief.com/",
      "modeled": false
    },
    {
      "name": "Tax Defense Network",
      "planName": "Tax Defense Network",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "free consultation",
      "notes": "Quote-based; no public price",
      "limits": "",
      "sourceUrl": "https://www.taxdefensenetwork.com/",
      "modeled": false
    },
    {
      "name": "Community Tax",
      "planName": "Community Tax",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "flat-fee investigation",
      "notes": "Quote-based; no public price",
      "limits": "",
      "sourceUrl": "https://www.communitytax.com/",
      "modeled": false
    },
    {
      "name": "Anthem Tax Services",
      "planName": "Anthem Tax Services",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "cost explained first",
      "notes": "Quote-based; no public price",
      "limits": "",
      "sourceUrl": "https://anthemtaxservices.com/",
      "modeled": false
    },
    {
      "name": "TaxRise",
      "planName": "TaxRise",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "online questionnaire",
      "notes": "Quote-based; no public price",
      "limits": "",
      "sourceUrl": "https://www.taxrise.com/",
      "modeled": false
    },
    {
      "name": "IRS payment plan",
      "planName": "IRS payment plan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "balances payable over time",
      "notes": "Setup $0 short-term; $29/$107 direct debit; $69/$178 other",
      "limits": "",
      "sourceUrl": "https://www.irs.gov/payments/payment-plans-installment-agreements",
      "modeled": true
    }
  ],
  "scenarios": [
    {
      "name": "Pay in 180 days or less",
      "seats": 1,
      "monthlyVolume": 0
    },
    {
      "name": "Long-term plan with direct debit",
      "seats": 1,
      "monthlyVolume": 0
    },
    {
      "name": "Long-term plan without direct debit",
      "seats": 1,
      "monthlyVolume": 0
    }
  ],
  "notes": []
}

```
