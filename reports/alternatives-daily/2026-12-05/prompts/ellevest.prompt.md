# Approved Page Assignment: `/alternatives/ellevest/` (`ellevest`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Ellevest Alternatives 2026: Advisory Fees Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Ellevest for investing and planning? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Betterment, Wealthfront, Schwab Intelligent Portfolios and Fidelity Go are Ellevest alternatives. Ellevest lists 0.35% to 1.25% for wealth management clients with $500,000 or more, against 0.25% at Betterment Digital and Wealthfront and $0 advisory fee at Schwab.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "ellevest alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"ellevest alternatives\" checked 2026-12-05."
- **Why New Page / Angle:** No existing site route covers /alternatives/ellevest/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "Betterment, Wealthfront, Schwab Intelligent Portfolios and Fidelity Go are Ellevest alternatives. Ellevest lists 0.35% to 1.25% for wealth management clients with $500,000 or more, against 0.25% at Betterment Digital and Wealthfront and $0 advisory fee at Schwab."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/ellevest/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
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
1. **Best Ellevest Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Betterment: Pricing, Caps, and Tradeoffs vs. Ellevest** — Verified Betterment tiers, hard limits, ideal fit, and where Ellevest still wins
3. **Wealthfront: Pricing, Caps, and Tradeoffs vs. Ellevest** — Verified Wealthfront tiers, hard limits, ideal fit, and where Ellevest still wins
4. **Fidelity Go: Pricing, Caps, and Tradeoffs vs. Ellevest** — Verified Fidelity Go tiers, hard limits, ideal fit, and where Ellevest still wins
5. **Schwab: Pricing, Caps, and Tradeoffs vs. Ellevest** — Verified Schwab tiers, hard limits, ideal fit, and where Ellevest still wins
6. **How to Choose a Ellevest Alternative** — Concrete buyer decision criteria and hidden overage traps
7. **When Ellevest Is Still the Better Fit** — Explicit counterexample and retention scenarios
8. **Who This Is Not For** — Clear scope boundaries
9. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/ellevest/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/ellevest/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/ellevest/",
  "readerQuestion": "What can I use instead of Ellevest for investing and planning? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-05/mindmap/approval-manifest.json",
      "sha256": "2b028c6406af97415de2e31b08f39af01a681b04d38f471d53ae7b8d9b315ca3"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-05/mindmap/chart-review.json",
      "sha256": "c0640eedd74969865bc3401c8bc5b59a04ff6caec47a3c7ef8c11f0a0e334378"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Ellevest options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Ellevest, Betterment, Wealthfront.",
  "finding": "Betterment, Wealthfront, Schwab Intelligent Portfolios and Fidelity Go are Ellevest alternatives. Ellevest lists 0.35% to 1.25% for wealth management clients with $500,000 or more, against 0.25% at Betterment Digital and Wealthfront and $0 advisory fee at Schwab.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-05.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Ellevest, Betterment, Wealthfront shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "A lower fee buys a different service: the 0.25% plans have no named advisor, Ellevest's 1.25% bracket on $500,000 is $6,250 a year against $1,250, and Schwab's $0 advisory fee still carries ETF expenses.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-05/mindmap/evidence/ellevest/cases.json",
    "sha256": "8eaa62027efc808baebf06a560a25eb38303b01bc6cdc3c1fe22845261b6a702"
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
      "scope": "Verified public self-serve pricing across 4 of 5 compared options on 2026-12-05.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-05/mindmap/evidence/ellevest/public-comparison-plan.json",
        "sha256": "835f0c40588367e07a79d0e120c03086adabd80a8e2bc83fd5077eac843f42e6"
      },
      "coveredItems": [
        "Betterment",
        "Wealthfront",
        "Fidelity Go",
        "Schwab"
      ],
      "excludedItems": {
        "Ellevest": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Betterment",
          "url": "https://www.betterment.com/pricing",
          "checkedAt": "2026-12-05T16:45:36Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-05/mindmap/research/sources/ellevest-benchmark-vendors.json",
            "sha256": "69a6edd1ac6cbbcb445a1e3170fc09d9306ed5b3b8167f1e5d47307839ffb85c"
          },
          "extractedFacts": "Betterment (Digital): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Wealthfront",
          "url": "https://www.wealthfront.com/pricing",
          "checkedAt": "2026-12-05T16:45:36Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-05/mindmap/research/sources/ellevest-benchmark-vendors.json",
            "sha256": "69a6edd1ac6cbbcb445a1e3170fc09d9306ed5b3b8167f1e5d47307839ffb85c"
          },
          "extractedFacts": "Wealthfront (Wealthfront Portfolio): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Fidelity Go",
          "url": "https://www.fidelity.com/managed-accounts/fidelity-go/overview",
          "checkedAt": "2026-12-05T16:45:36Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-05/mindmap/research/sources/ellevest-benchmark-vendors.json",
            "sha256": "69a6edd1ac6cbbcb445a1e3170fc09d9306ed5b3b8167f1e5d47307839ffb85c"
          },
          "extractedFacts": "Fidelity Go (Go): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Schwab",
          "url": "https://www.schwab.com/intelligent-portfolios",
          "checkedAt": "2026-12-05T16:45:36Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-05/mindmap/research/sources/ellevest-benchmark-vendors.json",
            "sha256": "69a6edd1ac6cbbcb445a1e3170fc09d9306ed5b3b8167f1e5d47307839ffb85c"
          },
          "extractedFacts": "Schwab (Intelligent Portfolios): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-05/mindmap/research/sources/ellevest-benchmark-vendors.json",
      "sha256": "69a6edd1ac6cbbcb445a1e3170fc09d9306ed5b3b8167f1e5d47307839ffb85c"
    },
    {
      "path": "reports/alternatives-daily/2026-12-05/mindmap/evidence/ellevest/benchmark-inputs.json",
      "sha256": "289a1e311071dc1e84d18d615e196c8fb0e31f15e182e642f823b436d902fe27"
    },
    {
      "path": "reports/alternatives-daily/2026-12-05/mindmap/evidence/ellevest/public-comparison-plan.json",
      "sha256": "835f0c40588367e07a79d0e120c03086adabd80a8e2bc83fd5077eac843f42e6"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-05/mindmap/evidence/ellevest/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-05/mindmap/evidence/ellevest/model.py",
      "sha256": "5e3894101e522d91f056c6ab976214d84bcd0572f7a6d25cfaeebe5450aa9aff"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-05/mindmap/evidence/ellevest/benchmark-inputs.json",
        "sha256": "289a1e311071dc1e84d18d615e196c8fb0e31f15e182e642f823b436d902fe27"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-05/mindmap/evidence/ellevest/output.json",
      "sha256": "3a1bc89311a8c520b5de6922522969eaadf8c38bb1b1c608575eefe884823e40"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Ellevest",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Schwab"
  ],
  "scenarios": [
    {
      "scenario": "$100,000 invested",
      "lowestCostVendor": "Schwab",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Betterment": {
          "monthlyUsd": 20.83,
          "annualUsd": 249.96,
          "plan": "Digital"
        },
        "Wealthfront": {
          "monthlyUsd": 20.83,
          "annualUsd": 249.96,
          "plan": "Wealthfront Portfolio"
        },
        "Fidelity Go": {
          "monthlyUsd": 29.17,
          "annualUsd": 350.04,
          "plan": "Go"
        },
        "Schwab": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Intelligent Portfolios"
        }
      }
    },
    {
      "scenario": "$500,000 invested",
      "lowestCostVendor": "Schwab",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Betterment": {
          "monthlyUsd": 104.15,
          "annualUsd": 1249.8,
          "plan": "Digital"
        },
        "Wealthfront": {
          "monthlyUsd": 104.15,
          "annualUsd": 1249.8,
          "plan": "Wealthfront Portfolio"
        },
        "Fidelity Go": {
          "monthlyUsd": 145.85,
          "annualUsd": 1750.2,
          "plan": "Go"
        },
        "Schwab": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Intelligent Portfolios"
        }
      }
    },
    {
      "scenario": "$750,000 invested",
      "lowestCostVendor": "Schwab",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Betterment": {
          "monthlyUsd": 156.22,
          "annualUsd": 1874.64,
          "plan": "Digital"
        },
        "Wealthfront": {
          "monthlyUsd": 156.22,
          "annualUsd": 1874.64,
          "plan": "Wealthfront Portfolio"
        },
        "Fidelity Go": {
          "monthlyUsd": 218.77,
          "annualUsd": 2625.24,
          "plan": "Go"
        },
        "Schwab": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Intelligent Portfolios"
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "Betterment",
      "Wealthfront",
      "Fidelity Go",
      "Schwab",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "$100,000 invested",
        "$20.83/mo",
        "$20.83/mo",
        "$29.17/mo",
        "$0.00/mo",
        "Schwab ($0.00/mo)"
      ],
      [
        "$500,000 invested",
        "$104.15/mo",
        "$104.15/mo",
        "$145.85/mo",
        "$0.00/mo",
        "Schwab ($0.00/mo)"
      ],
      [
        "$750,000 invested",
        "$156.22/mo",
        "$156.22/mo",
        "$218.77/mo",
        "$0.00/mo",
        "Schwab ($0.00/mo)"
      ]
    ]
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-05/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-05

1. Target `/alternatives/capital-one-360/` — Capital One 360 Alternatives 2026: Rates and Fees Compared: What can I use instead of Capital One 360 savings? [verb-only — no PAA, no completions]
2. Target `/alternatives/ellevest/` — Ellevest Alternatives 2026: Advisory Fees Compared: What can I use instead of Ellevest for investing and planning? [verb-only — no PAA, no completions]
3. Target `/alternatives/keeper-tax/` — Keeper Tax Alternatives 2026: Prices and Plans Compared: What can I use instead of Keeper Tax for freelancer taxes? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-05/mindmap/research/sources/ellevest-vendors.json`
```
{
  "retrievedAt": "2026-12-05T00:00:00Z",
  "subject": "Ellevest",
  "officialUrl": "https://www.ellevest.com/",
  "vendors": [
    {
      "name": "Ellevest",
      "planName": "Wealth management",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "households with $500,000 or more",
      "notes": "0.35%-1.25% by balance; $500,000 minimum; planning $4,800 a year",
      "limits": "",
      "sourceUrl": "https://www.ellevest.com/pricing",
      "modeled": false
    },
    {
      "name": "Betterment",
      "planName": "Digital",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.2083,
      "bestFit": "automated investing",
      "notes": "0.25% a year with $200 monthly deposits or $24,000",
      "limits": "",
      "sourceUrl": "https://www.betterment.com/pricing",
      "modeled": true
    },
    {
      "name": "Wealthfront",
      "planName": "Wealthfront Portfolio",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.2083,
      "bestFit": "software-managed investing",
      "notes": "0.25% a year",
      "limits": "",
      "sourceUrl": "https://www.wealthfront.com/pricing",
      "modeled": true
    },
    {
      "name": "Fidelity Go",
      "planName": "Go",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.2917,
      "bestFit": "Fidelity account holders",
      "notes": "0.35% from $25,000; $0 below",
      "limits": "",
      "sourceUrl": "https://www.fidelity.com/managed-accounts/fidelity-go/overview",
      "modeled": true
    },
    {
      "name": "Schwab",
      "planName": "Intelligent Portfolios",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "investors with $5,000",
      "notes": "no advisory fee; $5,000 minimum; ETF costs apply",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/intelligent-portfolios",
      "modeled": true
    }
  ],
  "scenarios": [
    {
      "name": "$100,000 invested",
      "seats": 1,
      "monthlyVolume": 100
    },
    {
      "name": "$500,000 invested",
      "seats": 1,
      "monthlyVolume": 500
    },
    {
      "name": "$750,000 invested",
      "seats": 1,
      "monthlyVolume": 750
    }
  ],
  "notes": []
}

```
### `reports/alternatives-daily/2026-12-05/mindmap/research/sources/ellevest-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-05T16:45:36Z",
  "route": "/alternatives/ellevest/",
  "subject": "Ellevest",
  "officialUrl": "https://www.ellevest.com/",
  "vendors": [
    {
      "name": "Ellevest",
      "planName": "Wealth management",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "households with $500,000 or more",
      "notes": "0.35%-1.25% by balance; $500,000 minimum; planning $4,800 a year",
      "limits": "",
      "sourceUrl": "https://www.ellevest.com/pricing",
      "modeled": false
    },
    {
      "name": "Betterment",
      "planName": "Digital",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.2083,
      "bestFit": "automated investing",
      "notes": "0.25% a year with $200 monthly deposits or $24,000",
      "limits": "",
      "sourceUrl": "https://www.betterment.com/pricing",
      "modeled": true
    },
    {
      "name": "Wealthfront",
      "planName": "Wealthfront Portfolio",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.2083,
      "bestFit": "software-managed investing",
      "notes": "0.25% a year",
      "limits": "",
      "sourceUrl": "https://www.wealthfront.com/pricing",
      "modeled": true
    },
    {
      "name": "Fidelity Go",
      "planName": "Go",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.2917,
      "bestFit": "Fidelity account holders",
      "notes": "0.35% from $25,000; $0 below",
      "limits": "",
      "sourceUrl": "https://www.fidelity.com/managed-accounts/fidelity-go/overview",
      "modeled": true
    },
    {
      "name": "Schwab",
      "planName": "Intelligent Portfolios",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "investors with $5,000",
      "notes": "no advisory fee; $5,000 minimum; ETF costs apply",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/intelligent-portfolios",
      "modeled": true
    }
  ],
  "scenarios": [
    {
      "name": "$100,000 invested",
      "seats": 1,
      "monthlyVolume": 100
    },
    {
      "name": "$500,000 invested",
      "seats": 1,
      "monthlyVolume": 500
    },
    {
      "name": "$750,000 invested",
      "seats": 1,
      "monthlyVolume": 750
    }
  ]
}

```
