# Approved Page Assignment: `/alternatives/rippling/` (`rippling`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Rippling Alternatives 2026: Payroll and HR Prices Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Rippling for payroll and HR? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Gusto, OnPay, Justworks, Deel, ADP and Paychex are Rippling alternatives. Rippling publishes no price and builds a quote from your headcount, while Gusto Simple costs $49 a month plus $6 per person, which is $199 a month for 25 people, and Justworks Payroll costs $50 plus $8 per employee, or $250.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "rippling alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"rippling alternatives\" checked 2026-12-07."
- **Why New Page / Angle:** No existing site route covers /alternatives/rippling/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "Gusto, OnPay, Justworks, Deel, ADP and Paychex are Rippling alternatives. Rippling publishes no price and builds a quote from your headcount, while Gusto Simple costs $49 a month plus $6 per person, which is $199 a month for 25 people, and Justworks Payroll costs $50 plus $8 per employee, or $250."

## Eligible Internal & Testing Evidence Pool for Page Type `alternatives-evaluation` (Unranked — Choose Best Option or Combine Multiple)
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
  - Operations Manager, Uber (2015): relaunched UberFamily, cut operational costs 50% and grew driver utilization 30% via SQL/A-B testing
  - Former U.S. Army Captain (Military Intelligence, 35D, 2009-2020): Horn of Africa political/economic/threat intelligence; trained 50+ Ugandan and 20+ Tanzanian military officers for Somalia and DRC deployments
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/rippling/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/auto-loan/interest-calculator",
    "title": "Auto Loan Interest Calculator: See What Your Car Loan Really Costs",
    "placementInstruction": "Link and call out `/auto-loan/interest-calculator` (Auto Loan Interest Calculator: See What Your Car Loan Really Costs) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/car-affordability-calculator",
    "title": "Car Affordability Calculator: How Much Car Can I Afford?",
    "placementInstruction": "Link and call out `/auto-loan/car-affordability-calculator` (Car Affordability Calculator: How Much Car Can I Afford?) prominently near your top-half scenario table so readers can test their own numbers."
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

## Pre-Computed Practical Workload & Human-Unit Translations (Verified Closed-World Math — Use Where Helpful)
Translate abstract vendor speeds, caps, credits, or billing cycles into concrete human work units (such as 10-page PDFs, 30-minute meetings, and 8-hour workdays saved) using these exact pre-computed figures and stating the reference assumption transparently (never claim hands-on product execution unless `basis == "measured"`):
```json
[
  {
    "kind": "three_year_promo_vs_renewal_tco",
    "assumptions": "12-month introductory rate followed by 24 months at published standard renewal rate (36-month TCO horizon).",
    "introMonthlyUsd": 6.0,
    "renewalMonthlyUsd": 180.0,
    "year1TotalUsd": 72.0,
    "years2And3RenewalTotalUsd": 4320.0,
    "thirtySixMonthTotalTcoUsd": 4392.0,
    "renewalStepUpDollarDeltaOver36MonthsUsd": 4176.0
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
1. **Best Rippling Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Gusto: Pricing, Caps, and Tradeoffs vs. Rippling** — Verified Gusto tiers, hard limits, ideal fit, and where Rippling still wins
3. **OnPay: Pricing, Caps, and Tradeoffs vs. Rippling** — Verified OnPay tiers, hard limits, ideal fit, and where Rippling still wins
4. **Justworks: Pricing, Caps, and Tradeoffs vs. Rippling** — Verified Justworks tiers, hard limits, ideal fit, and where Rippling still wins
5. **Deel: Pricing, Caps, and Tradeoffs vs. Rippling** — Verified Deel tiers, hard limits, ideal fit, and where Rippling still wins
6. **ADP: Pricing, Caps, and Tradeoffs vs. Rippling** — Verified ADP tiers, hard limits, ideal fit, and where Rippling still wins
7. **Paychex: Pricing, Caps, and Tradeoffs vs. Rippling** — Verified Paychex tiers, hard limits, ideal fit, and where Rippling still wins
8. **How to Choose a Rippling Alternative** — Concrete buyer decision criteria and hidden overage traps
9. **When Rippling Is Still the Better Fit** — Explicit counterexample and retention scenarios
10. **Who This Is Not For** — Clear scope boundaries
11. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/rippling/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/rippling/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/rippling/",
  "readerQuestion": "What can I use instead of Rippling for payroll and HR? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/approval-manifest.json",
      "sha256": "1fe21c64263874c9342c733a88ff4bb18e965f53fe8332176ed7d7e945a99e66"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/chart-review.json",
      "sha256": "7fd5f898ceb22f7bd17d9689aef1c01575e4e3a418fe940b6c263ffe8165da64"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Rippling options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Rippling, Gusto, OnPay.",
  "finding": "Gusto, OnPay, Justworks, Deel, ADP and Paychex are Rippling alternatives. Rippling publishes no price and builds a quote from your headcount, while Gusto Simple costs $49 a month plus $6 per person, which is $199 a month for 25 people, and Justworks Payroll costs $50 plus $8 per employee, or $250.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-07.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Rippling, Gusto, OnPay shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "A published price is not automatically lower than a quote: Gusto Simple covers basic payroll in one state, its multi-state Plus plan is $80 plus $12 per person ($380 for 25 people), Justworks PEO Basic is $79 per employee ($1,975 for 25), and Rippling's quote is the only way to see what its bundle costs for your headcount.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/rippling/cases.json",
    "sha256": "4aab5f7c4ab84025ea6d813486983da10a5f988328988e6450f33c46e4af01cf"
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
      "scope": "Verified public self-serve pricing across 3 of 7 compared options on 2026-12-07.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/rippling/public-comparison-plan.json",
        "sha256": "4b73b97d071935c6c8901962a743215c35dd1cfde5045a384eae706dc09fcc7e"
      },
      "coveredItems": [
        "Gusto",
        "OnPay",
        "Justworks"
      ],
      "excludedItems": {
        "Rippling": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Deel": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "ADP": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Paychex": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Gusto",
          "url": "https://gusto.com/product/pricing",
          "checkedAt": "2026-12-07T16:52:51Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-07/mindmap/research/sources/rippling-benchmark-vendors.json",
            "sha256": "1e76a63621a7d7a0b0cf2173b730559ac754685d82f7b28384494b28b8ca3907"
          },
          "extractedFacts": "Gusto (Simple): base=$49/mo, perSeat=$6/mo, includedVolume=0.0001."
        },
        {
          "item": "OnPay",
          "url": "https://onpay.com/pricing",
          "checkedAt": "2026-12-07T16:52:51Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-07/mindmap/research/sources/rippling-benchmark-vendors.json",
            "sha256": "1e76a63621a7d7a0b0cf2173b730559ac754685d82f7b28384494b28b8ca3907"
          },
          "extractedFacts": "OnPay (Payroll Essentials): base=$49/mo, perSeat=$6/mo, includedVolume=0.0001."
        },
        {
          "item": "Justworks",
          "url": "https://www.justworks.com/pricing",
          "checkedAt": "2026-12-07T16:52:51Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-07/mindmap/research/sources/rippling-benchmark-vendors.json",
            "sha256": "1e76a63621a7d7a0b0cf2173b730559ac754685d82f7b28384494b28b8ca3907"
          },
          "extractedFacts": "Justworks (Payroll): base=$50/mo, perSeat=$8/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/research/sources/rippling-benchmark-vendors.json",
      "sha256": "1e76a63621a7d7a0b0cf2173b730559ac754685d82f7b28384494b28b8ca3907"
    },
    {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/rippling/benchmark-inputs.json",
      "sha256": "3f75c122d3ecf9226f8ee84404d3d7421fc9bd9f2df921a41d6434db3758ae7a"
    },
    {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/rippling/public-comparison-plan.json",
      "sha256": "4b73b97d071935c6c8901962a743215c35dd1cfde5045a384eae706dc09fcc7e"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-07/mindmap/evidence/rippling/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/rippling/model.py",
      "sha256": "f241480fdb7a532ec6134a5b349b28a223da957ce929a0c80eb37719478d0324"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/rippling/benchmark-inputs.json",
        "sha256": "3f75c122d3ecf9226f8ee84404d3d7421fc9bd9f2df921a41d6434db3758ae7a"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/rippling/output.json",
      "sha256": "b1653e555f31be4e159a3486046028e5527879b9592c9fff9f630b30a6ff9ef4"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Rippling",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Gusto"
  ],
  "scenarios": [
    {
      "scenario": "5 employees",
      "lowestCostVendor": "Gusto",
      "lowestMonthlyUsd": 79.0,
      "quotes": {
        "Gusto": {
          "monthlyUsd": 79.0,
          "annualUsd": 948.0,
          "plan": "Simple"
        },
        "OnPay": {
          "monthlyUsd": 79.0,
          "annualUsd": 948.0,
          "plan": "Payroll Essentials"
        },
        "Justworks": {
          "monthlyUsd": 90.0,
          "annualUsd": 1080.0,
          "plan": "Payroll"
        }
      }
    },
    {
      "scenario": "25 employees",
      "lowestCostVendor": "Gusto",
      "lowestMonthlyUsd": 199.0,
      "quotes": {
        "Gusto": {
          "monthlyUsd": 199.0,
          "annualUsd": 2388.0,
          "plan": "Simple"
        },
        "OnPay": {
          "monthlyUsd": 199.0,
          "annualUsd": 2388.0,
          "plan": "Payroll Essentials"
        },
        "Justworks": {
          "monthlyUsd": 250.0,
          "annualUsd": 3000.0,
          "plan": "Payroll"
        }
      }
    },
    {
      "scenario": "75 employees",
      "lowestCostVendor": "Gusto",
      "lowestMonthlyUsd": 499.0,
      "quotes": {
        "Gusto": {
          "monthlyUsd": 499.0,
          "annualUsd": 5988.0,
          "plan": "Simple"
        },
        "OnPay": {
          "monthlyUsd": 499.0,
          "annualUsd": 5988.0,
          "plan": "Payroll Essentials"
        },
        "Justworks": {
          "monthlyUsd": 650.0,
          "annualUsd": 7800.0,
          "plan": "Payroll"
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "Gusto",
      "OnPay",
      "Justworks",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "5 employees",
        "$79.00/mo",
        "$79.00/mo",
        "$90.00/mo",
        "Gusto ($79.00/mo)"
      ],
      [
        "25 employees",
        "$199.00/mo",
        "$199.00/mo",
        "$250.00/mo",
        "Gusto ($199.00/mo)"
      ],
      [
        "75 employees",
        "$499.00/mo",
        "$499.00/mo",
        "$650.00/mo",
        "Gusto ($499.00/mo)"
      ]
    ]
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-07/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-07

1. Target `/alternatives/melio/` — Melio Alternatives 2026: Fees and Plans Compared: What can I use instead of Melio to pay business bills? [verb-only — no PAA, no completions]
2. Target `/alternatives/axos-bank/` — Axos Bank Alternatives 2026: Rates and Fees Compared: What can I use instead of Axos Bank for checking and savings? [verb-only — no PAA, no completions]
3. Target `/alternatives/rippling/` — Rippling Alternatives 2026: Payroll and HR Prices Compared: What can I use instead of Rippling for payroll and HR? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-07/mindmap/research/sources/rippling-vendors.json`
```
{
  "retrievedAt": "2026-12-07T00:00:00Z",
  "subject": "Rippling",
  "officialUrl": "https://www.rippling.com/",
  "vendors": [
    {
      "name": "Rippling",
      "planName": "Quote-based",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "teams that want payroll, HR and IT priced as one quote",
      "notes": "Quote-based; no public price; the product list on its site covers HRIS, HR services, benefits administration, payroll, global payroll, global HRIS, IT and device management, and its pricing page example is payroll and benefits for 150 employees priced as one quote; its pricing page asks for work email, company name, headcount and headquarters country to produce a custom per-employee quote across the products you pick",
      "limits": "",
      "sourceUrl": "https://www.rippling.com/pricing",
      "modeled": false
    },
    {
      "name": "Gusto",
      "planName": "Simple",
      "baseMonthlyUsd": 49,
      "perSeatMonthlyUsd": 6,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "small teams that want published per-person payroll prices",
      "notes": "Simple $49/month plus $6/month per person (basic payroll in one state, unlimited payrolls, tax filings); Plus $80/month plus $12 per person (multi-state payroll, time tracking, next day pay); Premium $180/month plus $22 per person; no contracts, free account setup; Plus pricing at 5, 25 and 75 people: $140, $380, $980 a month",
      "limits": "",
      "sourceUrl": "https://gusto.com/product/pricing",
      "modeled": true
    },
    {
      "name": "OnPay",
      "planName": "Payroll Essentials",
      "baseMonthlyUsd": 49,
      "perSeatMonthlyUsd": 6,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "small teams that want one flat base plus a per-worker fee",
      "notes": "Payroll Essentials $49 base plus $6 per worker per month; HR add-on $15 base plus $2 per worker; HR plus Time Tracking $21 base plus $4 per worker; Time Tracking $15 base plus $4 per worker",
      "limits": "",
      "sourceUrl": "https://onpay.com/pricing",
      "modeled": true
    },
    {
      "name": "Justworks",
      "planName": "Payroll",
      "baseMonthlyUsd": 50,
      "perSeatMonthlyUsd": 8,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "teams that want payroll with the option to move to a PEO later",
      "notes": "Payroll $8 per employee per month plus a $50 monthly base fee; PEO Basic $79 per employee per month with no base fee; PEO Plus $124 per employee per month; EOR $599 per employee per month; $39 per paid contractor; PEO Basic at 5, 25 and 75 employees: $395, $1,975, $5,925; Payroll plan at 5, 25 and 75 employees: $90, $250, $650",
      "limits": "",
      "sourceUrl": "https://www.justworks.com/pricing",
      "modeled": true
    },
    {
      "name": "Deel",
      "planName": "Global payroll and PEO",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "teams hiring contractors or employees in other countries",
      "notes": "Contractors from $49 per contractor per month; contractor of record from $325; US PEO from $125 per employee per month; EOR from $599 per employee pe
```
### `reports/alternatives-daily/2026-12-07/mindmap/research/sources/rippling-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-07T16:52:51Z",
  "route": "/alternatives/rippling/",
  "subject": "Rippling",
  "officialUrl": "https://www.rippling.com/",
  "vendors": [
    {
      "name": "Rippling",
      "planName": "Quote-based",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "teams that want payroll, HR and IT priced as one quote",
      "notes": "Quote-based; no public price; the product list on its site covers HRIS, HR services, benefits administration, payroll, global payroll, global HRIS, IT and device management, and its pricing page example is payroll and benefits for 150 employees priced as one quote; its pricing page asks for work email, company name, headcount and headquarters country to produce a custom per-employee quote across the products you pick",
      "limits": "",
      "sourceUrl": "https://www.rippling.com/pricing",
      "modeled": false
    },
    {
      "name": "Gusto",
      "planName": "Simple",
      "baseMonthlyUsd": 49,
      "perSeatMonthlyUsd": 6,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "small teams that want published per-person payroll prices",
      "notes": "Simple $49/month plus $6/month per person (basic payroll in one state, unlimited payrolls, tax filings); Plus $80/month plus $12 per person (multi-state payroll, time tracking, next day pay); Premium $180/month plus $22 per person; no contracts, free account setup; Plus pricing at 5, 25 and 75 people: $140, $380, $980 a month",
      "limits": "",
      "sourceUrl": "https://gusto.com/product/pricing",
      "modeled": true
    },
    {
      "name": "OnPay",
      "planName": "Payroll Essentials",
      "baseMonthlyUsd": 49,
      "perSeatMonthlyUsd": 6,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "small teams that want one flat base plus a per-worker fee",
      "notes": "Payroll Essentials $49 base plus $6 per worker per month; HR add-on $15 base plus $2 per worker; HR plus Time Tracking $21 base plus $4 per worker; Time Tracking $15 base plus $4 per worker",
      "limits": "",
      "sourceUrl": "https://onpay.com/pricing",
      "modeled": true
    },
    {
      "name": "Justworks",
      "planName": "Payroll",
      "baseMonthlyUsd": 50,
      "perSeatMonthlyUsd": 8,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "teams that want payroll with the option to move to a PEO later",
      "notes": "Payroll $8 per employee per month plus a $50 monthly base fee; PEO Basic $79 per employee per month with no base fee; PEO Plus $124 per employee per month; EOR $599 per employee per month; $39 per paid contractor; PEO Basic at 5, 25 and 75 employees: $395, $1,975, $5,925; Payroll plan at 5, 25 and 75 employees: $90, $250, $650",
      "limits": "",
      "sourceUrl": "https://www.justworks.com/pricing",
      "modeled": true
    },
    {
      "name": "Deel",
      "planName": "Global payroll and PEO",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "teams hiring contractors or employees in other countries",
      "notes": "Contractors from $49 per contractor per month; contractor of record from $325; US PEO from $125 per employee per month; EOR from $599 per employee per month; all starting-at prices",
      "limits": "",
      "sourceUrl": "https://www.deel.com/pricing/",
      "modeled": false
    },
    {
      "name": "ADP",
      "planName": "Payroll for 1-49 employees",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "owners who want a large provider and a salesperson-built quote",
      "notes": "Quote-based; no public price; the site offers Get Pricing and says pricing is specific to your business; payroll services for 1-49 employees and for 50-1000+ employees, with payroll taxes calculated and filed on the customer's behalf; promotion offers up to 6 months free payroll for switching by December 24 with terms",
      "limits": "",
      "sourceUrl": "https://www.adp.com/what-we-offer/payroll.aspx",
      "modeled": false
    },
    {
      "name": "Paychex",
      "planName": "Paychex Flex",
```
