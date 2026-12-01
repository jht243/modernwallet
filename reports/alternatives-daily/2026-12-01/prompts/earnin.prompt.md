# Approved Page Assignment: `/alternatives/earnin/` (`earnin`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** EarnIn Alternatives 2026: Advance Fees and Limits Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of EarnIn for a paycheck advance? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Dave, MoneyLion, Albert, Varo and Cash App are five EarnIn alternatives. EarnIn lists no mandatory fees or interest on standard transfers and an optional expedited transfer starting at $3.99, while Dave lists a fee of the greater of $5 or 5% plus up to $5 a month, and MoneyLion lists 7.5% for Turbo delivery.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "earnin alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"earnin alternatives\" checked 2026-12-01."
- **Why New Page / Angle:** No existing Layer3Labs route covers /alternatives/earnin/; verified deduplication against data/comparisons*.ts and sitemap.
- **Intent-Based Our Takeaway:** "Dave, MoneyLion, Albert, Varo and Cash App are five EarnIn alternatives. EarnIn lists no mandatory fees or interest on standard transfers and an optional expedited transfer starting at $3.99, while Dave lists a fee of the greater of $5 or 5% plus up to $5 a month, and MoneyLion lists 7.5% for Turbo delivery."

## Eligible Internal & Testing Evidence Pool for Page Type `alternatives-evaluation` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs where multi-scenario break-even math clarifies the choice.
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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/earnin/" --note "<fresh 2-sentence quote>"`.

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
    "kind": "merchant_order_margin_scenarios",
    "assumptions": "Published 5.0% transaction/channel fee + $0.00 fixed per-order fee modeled across $45, $120, and $250 AOV at 25% vs. 55% gross product margin.",
    "scenarios": [
      {
        "orderValueUsd": 45.0,
        "feeUsd": 2.25,
        "netMarginAfterFeeAt25PctGrossUsd": 9.0,
        "shareOf25PctGrossMarginConsumedPct": 20.0,
        "netMarginAfterFeeAt55PctGrossUsd": 22.5
      },
      {
        "orderValueUsd": 120.0,
        "feeUsd": 6.0,
        "netMarginAfterFeeAt25PctGrossUsd": 24.0,
        "shareOf25PctGrossMarginConsumedPct": 20.0,
        "netMarginAfterFeeAt55PctGrossUsd": 60.0
      },
      {
        "orderValueUsd": 250.0,
        "feeUsd": 12.5,
        "netMarginAfterFeeAt25PctGrossUsd": 50.0,
        "shareOf25PctGrossMarginConsumedPct": 20.0,
        "netMarginAfterFeeAt55PctGrossUsd": 125.0
      }
    ]
  }
]
```

## Approved Section Outline
1. **Best EarnIn Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Dave: Pricing, Caps, and Tradeoffs vs. EarnIn** — Verified Dave tiers, hard limits, ideal fit, and where EarnIn still wins
3. **MoneyLion: Pricing, Caps, and Tradeoffs vs. EarnIn** — Verified MoneyLion tiers, hard limits, ideal fit, and where EarnIn still wins
4. **Albert: Pricing, Caps, and Tradeoffs vs. EarnIn** — Verified Albert tiers, hard limits, ideal fit, and where EarnIn still wins
5. **Varo: Pricing, Caps, and Tradeoffs vs. EarnIn** — Verified Varo tiers, hard limits, ideal fit, and where EarnIn still wins
6. **Cash App: Pricing, Caps, and Tradeoffs vs. EarnIn** — Verified Cash App tiers, hard limits, ideal fit, and where EarnIn still wins
7. **How to Choose a EarnIn Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When EarnIn Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/earnin/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader Layer3Labs pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/earnin/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader Layer3Labs pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/earnin/",
  "readerQuestion": "What can I use instead of EarnIn for a paycheck advance? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/approval-manifest.json",
      "sha256": "db4ebea34b83c2bb453dc5f7baeb2dba953080f23ae8ba7ccb53e2d87ed97b3d"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/chart-review.json",
      "sha256": "041325e3623f77130fe2c32094bf73b9cb6e4c533b0a6bc4dfb139337d0eff05"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing EarnIn options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across EarnIn, Dave, MoneyLion.",
  "finding": "Dave, MoneyLion, Albert, Varo and Cash App are five EarnIn alternatives. EarnIn lists no mandatory fees or interest on standard transfers and an optional expedited transfer starting at $3.99, while Dave lists a fee of the greater of $5 or 5% plus up to $5 a month, and MoneyLion lists 7.5% for Turbo delivery.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-01.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among EarnIn, Dave, MoneyLion shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "EarnIn's $3.99 is a starting price, so it only wins while its expedited fee stays below MoneyLion's $7.50 on a $100 advance. Waiting changes the order: EarnIn and MoneyLion both list $0 for standard delivery, and Dave charges its $5 minimum overdraft fee plus the membership either way. Limits matter too. EarnIn's Cash Out is up to $200 a day and $1,000 a pay period, Dave and MoneyLion list up to $500, and Albert lists $25 to $1,000, so a person who needs $400 in one day cannot get it from EarnIn's daily cap.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/earnin/cases.json",
    "sha256": "2781dbed202b342f9b7963b4f4ad345ba194bb7c55d1f1939cd36976534f78c9"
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
      "scope": "Verified public self-serve pricing across 3 of 6 compared options on 2026-12-01.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/earnin/public-comparison-plan.json",
        "sha256": "8ceaa95dbcfcf04aa7314b61833a2f2d6825647213e1d24e11432a251e617274"
      },
      "coveredItems": [
        "EarnIn",
        "Dave",
        "MoneyLion"
      ],
      "excludedItems": {
        "Albert": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Varo": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Cash App": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "EarnIn",
          "url": "https://www.earnin.com/",
          "checkedAt": "2026-12-01T16:44:30Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/earnin-benchmark-vendors.json",
            "sha256": "fa7394fae3386be02cc4abc25ba0402f8c8726b3f5bb099b8659ed358cd55455"
          },
          "extractedFacts": "EarnIn (Cash Out expedited delivery): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Dave",
          "url": "https://dave.com/",
          "checkedAt": "2026-12-01T16:44:30Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/earnin-benchmark-vendors.json",
            "sha256": "fa7394fae3386be02cc4abc25ba0402f8c8726b3f5bb099b8659ed358cd55455"
          },
          "extractedFacts": "Dave (ExtraCash): base=$5/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "MoneyLion",
          "url": "https://www.moneylion.com/instacash/",
          "checkedAt": "2026-12-01T16:44:30Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/earnin-benchmark-vendors.json",
            "sha256": "fa7394fae3386be02cc4abc25ba0402f8c8726b3f5bb099b8659ed358cd55455"
          },
          "extractedFacts": "MoneyLion (Instacash Turbo delivery): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/earnin-benchmark-vendors.json",
      "sha256": "fa7394fae3386be02cc4abc25ba0402f8c8726b3f5bb099b8659ed358cd55455"
    },
    {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/earnin/benchmark-inputs.json",
      "sha256": "243498e9a674b096473af75fe710ac7807235a81dfdd7b5767f50d97096db303"
    },
    {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/earnin/public-comparison-plan.json",
      "sha256": "8ceaa95dbcfcf04aa7314b61833a2f2d6825647213e1d24e11432a251e617274"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-01/mindmap/evidence/earnin/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/earnin/model.py",
      "sha256": "1e23e2ef463a14a27ff2e259f0f04ac647eb8b4784ced47c8679c24682363622"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/earnin/benchmark-inputs.json",
        "sha256": "243498e9a674b096473af75fe710ac7807235a81dfdd7b5767f50d97096db303"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/earnin/output.json",
      "sha256": "931a0ade105cc1431e7c2461caa7fd572a8f031560a56023e09c93092725d5ec"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "EarnIn",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "EarnIn"
  ],
  "scenarios": [
    {
      "scenario": "Light: 1 expedited $100 advance a month",
      "lowestCostVendor": "EarnIn",
      "lowestMonthlyUsd": 3.99,
      "quotes": {
        "EarnIn": {
          "monthlyUsd": 3.99,
          "annualUsd": 47.88,
          "plan": "Cash Out expedited delivery",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Dave": {
          "monthlyUsd": 10.0,
          "annualUsd": 120.0,
          "plan": "ExtraCash",
          "savingsVsSubjectMonthlyUsd": -6.01,
          "savingsVsSubjectAnnualUsd": -72.12
        },
        "MoneyLion": {
          "monthlyUsd": 7.5,
          "annualUsd": 90.0,
          "plan": "Instacash Turbo delivery",
          "savingsVsSubjectMonthlyUsd": -3.51,
          "savingsVsSubjectAnnualUsd": -42.12
        }
      }
    },
    {
      "scenario": "Moderate: 2 expedited $100 advances a month",
      "lowestCostVendor": "EarnIn",
      "lowestMonthlyUsd": 7.98,
      "quotes": {
        "EarnIn": {
          "monthlyUsd": 7.98,
          "annualUsd": 95.76,
          "plan": "Cash Out expedited delivery",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Dave": {
          "monthlyUsd": 15.0,
          "annualUsd": 180.0,
          "plan": "ExtraCash",
          "savingsVsSubjectMonthlyUsd": -7.02,
          "savingsVsSubjectAnnualUsd": -84.24
        },
        "MoneyLion": {
          "monthlyUsd": 15.0,
          "annualUsd": 180.0,
          "plan": "Instacash Turbo delivery",
          "savingsVsSubjectMonthlyUsd": -7.02,
          "savingsVsSubjectAnnualUsd": -84.24
        }
      }
    },
    {
      "scenario": "Frequent: 4 expedited $100 advances a month",
      "lowestCostVendor": "EarnIn",
      "lowestMonthlyUsd": 15.96,
      "quotes": {
        "EarnIn": {
          "monthlyUsd": 15.96,
          "annualUsd": 191.52,
          "plan": "Cash Out expedited delivery",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Dave": {
          "monthlyUsd": 25.0,
          "annualUsd": 300.0,
          "plan": "ExtraCash",
          "savingsVsSubjectMonthlyUsd": -9.04,
          "savingsVsSubjectAnnualUsd": -108.48
        },
        "MoneyLion": {
          "monthlyUsd": 30.0,
          "annualUsd": 360.0,
          "plan": "Instacash Turbo delivery",
          "savingsVsSubjectMonthlyUsd": -14.04,
          "savingsVsSubjectAnnualUsd": -168.48
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "EarnIn",
      "Dave",
      "MoneyLion",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "Light: 1 expedited $100 advance a month",
        "$3.99/mo",
        "$10.00/mo",
        "$7.50/mo",
        "EarnIn ($3.99/mo)"
      ],
      [
        "Moderate: 2 expedited $100 advances a month",
        "$7.98/mo",
        "$15.00/mo",
        "$15.00/mo",
        "EarnIn ($7.98/mo)"
      ],
      [
        "Frequent: 4 expedited $100 advances a month",
        "$15.96/mo",
        "$25.00/mo",
        "$30.00/mo",
        "EarnIn ($15.96/mo)"
      ]
    ]
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-01/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-01

1. Target `/alternatives/zelle/` — Zelle Alternatives 2026: Fees and Transfer Limits Compared: What can I use instead of Zelle to send money to someone? [verb-only — no PAA, no completions]
2. Target `/alternatives/earnin/` — EarnIn Alternatives 2026: Advance Fees and Limits Compared: What can I use instead of EarnIn for a paycheck advance? [verb-only — no PAA, no completions]
3. Target `/alternatives/interactive-brokers/` — Interactive Brokers Alternatives 2026: Commissions Compared: What brokerages can I use instead of Interactive Brokers, and what do they charge? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-01/mindmap/research/sources/earnin-vendors.json`
```
{
  "retrievedAt": "2026-12-01T00:00:00Z",
  "subject": "EarnIn",
  "officialUrl": "https://www.earnin.com/",
  "vendors": [
    {
      "name": "EarnIn",
      "planName": "Cash Out expedited delivery",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 3.99,
      "bestFit": "people who want no required fee and a tip they can set to zero",
      "notes": "No mandatory fees or interest on standard transfers (1 to 3 business days); optional tips; expedited transfer starting at $3.99; Early Pay $2.99; Cash Out up to $200 a day and $1,000 a pay period; Live Pay up to $1,500 a pay period",
      "limits": "",
      "sourceUrl": "https://www.earnin.com/",
      "modeled": true
    },
    {
      "name": "Dave",
      "planName": "ExtraCash",
      "baseMonthlyUsd": 5,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 5,
      "bestFit": "smaller advances with a published monthly fee",
      "notes": "Up to $500; overdraft fee equal to the greater of $5 or 5%; up to $5 monthly membership fee; optional 1.5% fee for external debit card transfers; no interest or late fees",
      "limits": "",
      "sourceUrl": "https://dave.com/",
      "modeled": true
    },
    {
      "name": "MoneyLion",
      "planName": "Instacash Turbo delivery",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 7.5,
      "bestFit": "people who want free standard delivery and higher limits",
      "notes": "Up to $500, up to $1,000 with qualifying direct deposit; standard delivery $0; Turbo delivery 7.5% of the advance capped at $14.99 (9% to an external debit card); no monthly fee, no interest",
      "limits": "",
      "sourceUrl": "https://www.moneylion.com/instacash/",
      "modeled": true
    },
    {
      "name": "Albert",
      "planName": "Instant Advance",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want budgeting tools",
      "notes": "$25 to $1,000, subject to eligibility; no subscription required; no late fees or interest; subscription plans $19.99 to $39.99 a month for other features; delivery fee not read from the page",
      "limits": "",
      "sourceUrl": "https://albert.com/",
      "modeled": false
    },
    {
      "name": "Varo",
      "planName": "Cash Advance",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "Varo banking customers",
      "notes": "Initial limits $20 to $250, up to $1,000 over time; flat fee from $1.60 to $100 by amount; no interest",
      "limits": "",
      "sourceUrl": "https://www.varomoney.com/",
      "modeled": false
    },
    {
      "name": "Cash App",
      "planName": "Borrow",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "Cash App users",
      "notes": "Borrow up to $500 with no credit check; no monthly fees (homepage); borrow fee not read from an official page",
      "limits": "",
      "sourceUrl": "https://cash.app/",
      "modeled": false
    }
  ],
  "scenarios": [
    {
      "name": "Light
```
### `reports/alternatives-daily/2026-12-01/mindmap/research/sources/earnin-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-01T16:44:30Z",
  "route": "/alternatives/earnin/",
  "subject": "EarnIn",
  "officialUrl": "https://www.earnin.com/",
  "vendors": [
    {
      "name": "EarnIn",
      "planName": "Cash Out expedited delivery",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 3.99,
      "bestFit": "people who want no required fee and a tip they can set to zero",
      "notes": "No mandatory fees or interest on standard transfers (1 to 3 business days); optional tips; expedited transfer starting at $3.99; Early Pay $2.99; Cash Out up to $200 a day and $1,000 a pay period; Live Pay up to $1,500 a pay period",
      "limits": "",
      "sourceUrl": "https://www.earnin.com/",
      "modeled": true
    },
    {
      "name": "Dave",
      "planName": "ExtraCash",
      "baseMonthlyUsd": 5,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 5,
      "bestFit": "smaller advances with a published monthly fee",
      "notes": "Up to $500; overdraft fee equal to the greater of $5 or 5%; up to $5 monthly membership fee; optional 1.5% fee for external debit card transfers; no interest or late fees",
      "limits": "",
      "sourceUrl": "https://dave.com/",
      "modeled": true
    },
    {
      "name": "MoneyLion",
      "planName": "Instacash Turbo delivery",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 7.5,
      "bestFit": "people who want free standard delivery and higher limits",
      "notes": "Up to $500, up to $1,000 with qualifying direct deposit; standard delivery $0; Turbo delivery 7.5% of the advance capped at $14.99 (9% to an external debit card); no monthly fee, no interest",
      "limits": "",
      "sourceUrl": "https://www.moneylion.com/instacash/",
      "modeled": true
    },
    {
      "name": "Albert",
      "planName": "Instant Advance",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want budgeting tools",
      "notes": "$25 to $1,000, subject to eligibility; no subscription required; no late fees or interest; subscription plans $19.99 to $39.99 a month for other features; delivery fee not read from the page",
      "limits": "",
      "sourceUrl": "https://albert.com/",
      "modeled": false
    },
    {
      "name": "Varo",
      "planName": "Cash Advance",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "Varo banking customers",
      "notes": "Initial limits $20 to $250, up to $1,000 over time; flat fee from $1.60 to $100 by amount; no interest",
      "limits": "",
      "sourceUrl": "https://www.varomoney.com/",
      "modeled": false
    },
    {
      "name": "Cash App",
      "planName": "Borrow",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "Cash App users",
      "notes": "Borrow up to $500 with no credit check; no monthly fees (homepage); borrow fee not read from an official page",
      "limits": "",
      "sourceUrl": "https://cash.app/",
      "modeled": false
    }
  ],
  "scenarios": [
    {
      "name": "Light: 1 expedited $100 advance a month",
      "seats": 1,
      "monthlyVolume": 1
    },
    {
      "name": "Moderate: 2 expedited $100 advances a month",
      "seats": 1,
      "monthlyVolume": 2
    },
    {
      "name": "Frequent: 4 expedited $100 advances a month",
      "seats": 1,
      "monthlyVolume": 4
    }
  ]
}

```
### `reports/alternatives-daily/2026-12-01/mindmap/research/sources/interactive-brokers-vendors.json`
```
{
  "retrievedAt": "2026-12-01T00:00:00Z",
  "subject": "Interactive Brokers",
  "officialUrl": "https://www.interactivebrokers.com/",
  "vendors": [
    {
      "name": "Interactive Brokers",
      "planName": "IBKR Pro Fixed",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "people who trade options or global markets",
      "notes": "US stocks and ETFs $0 on IBKR Lite for US residents, no minimums, no inactivity fees; IBKR Pro Fixed $0.005 a share (minimum $1.00, maximum 1% of trade value); options $0.65 a contract on Fixed, $0.15 to $0.65 on Tiered; IBKR Pro Tiered $0.0005 to $0.0035 a share, minimum $0.35 an order",
      "limits": "",
      "sourceUrl": "https://www.interactivebrokers.com/en/pricing/commissions-home.php",
      "modeled": true
    },
    {
      "name": "Charles Schwab",
      "planName": "Online equity and options",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "one-account investors",
      "notes": "$0 online stock and ETF commissions; $0.65 per options contract; no account or trade minimums; $0 brokerage account opening fee and minimum",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/pricing",
      "modeled": true
    },
    {
      "name": "Webull",
      "planName": "Webull self-directed",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "options traders who want no contract fee",
      "notes": "$0 commissions on US-listed stocks, ETFs and options; $0.50 per contract fee on certain index options; $75 per outgoing stock transfer; no deposit minimums",
      "limits": "",
      "sourceUrl": "https://www.webull.com/pricing",
      "modeled": true
    },
    {
      "name": "Firstrade",
      "planName": "Firstrade",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "low-fee options trading",
      "notes": "$0 commission and $0 options contract fees; no minimums, no inactivity fees",
      "limits": "",
      "sourceUrl": "https://www.firstrade.com/content/en-us/trading/pricing",
      "modeled": true
    },
    {
      "name": "Fidelity",
      "planName": "Fidelity online trades",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "long-term accounts at one firm",
      "notes": "$0 online US stock, ETF and options commissions with option contract fees applying; $0 contract fee on buy-to-close orders of $0.65 or less; residual balance maintenance fee up to $5 a quarter below $100",
      "limits": "",
      "sourceUrl": "https://www.fidelity.com/trading/commissions-margin-rates",
      "modeled": false
    },
    {
      "name": "tastytrade",
      "planName": "tastytrade",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "options traders using capped commissions",
      "notes": "$0 stocks and ETFs; stock and ETF options $1 per contract to open ($10 maximum per leg) and $0 to close; futures from $0.75 per c
```
