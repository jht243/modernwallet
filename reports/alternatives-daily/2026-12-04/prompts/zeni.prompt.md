# Approved Page Assignment: `/alternatives/zeni/` (`zeni`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Zeni Alternatives 2026: Bookkeeping Prices Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Zeni for startup bookkeeping? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Pilot, Puzzle, Xero, Zoho Books and FreshBooks are five Zeni alternatives. Zeni lists AI bookkeeping from $549 a month ($494 billed annually), while Pilot lists Essentials at $99 a month, Puzzle lists software from $30 a month and Xero lists plans from $27 a month.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "zeni alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"zeni alternatives\" checked 2026-12-04."
- **Why New Page / Angle:** No existing Layer3Labs route covers /alternatives/zeni/; verified deduplication against data/comparisons*.ts and sitemap.
- **Intent-Based Our Takeaway:** "Pilot, Puzzle, Xero, Zoho Books and FreshBooks are five Zeni alternatives. Zeni lists AI bookkeeping from $549 a month ($494 billed annually), while Pilot lists Essentials at $99 a month, Puzzle lists software from $30 a month and Xero lists plans from $27 a month."

## Eligible Internal & Testing Evidence Pool for Page Type `regulated-legal-or-financial` (Unranked — Choose Best Option or Combine Multiple)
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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/zeni/" --note "<fresh 2-sentence quote>"`.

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
  },
  {
    "id": "product-slimbooks",
    "publicDescription": "SlimBooks",
    "relationship": "Owned apps",
    "topic": "Bookkeeping",
    "workSummary": "A local bookkeeping application using bank/card integrations and AI categorization for profit-and-loss and Schedule C summaries.",
    "possibleUses": "Account selection, transaction categorization and separating business from personal records.",
    "limits": "Project files establish implementation experience; do not infer customers, adoption or performance. Private personal records and underlying case files remain excluded.",
    "suggestedFraming": "Natural compliant framing: \"Building and operating SlimBooks (bookkeeping), we ran into the same tradeoff...\"",
    "outcomeLeads": []
  }
]
```

## Approved Section Outline
1. **Best Zeni Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Pilot: Pricing, Caps, and Tradeoffs vs. Zeni** — Verified Pilot tiers, hard limits, ideal fit, and where Zeni still wins
3. **Puzzle: Pricing, Caps, and Tradeoffs vs. Zeni** — Verified Puzzle tiers, hard limits, ideal fit, and where Zeni still wins
4. **Xero: Pricing, Caps, and Tradeoffs vs. Zeni** — Verified Xero tiers, hard limits, ideal fit, and where Zeni still wins
5. **Zoho Books: Pricing, Caps, and Tradeoffs vs. Zeni** — Verified Zoho Books tiers, hard limits, ideal fit, and where Zeni still wins
6. **FreshBooks: Pricing, Caps, and Tradeoffs vs. Zeni** — Verified FreshBooks tiers, hard limits, ideal fit, and where Zeni still wins
7. **How to Choose a Zeni Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When Zeni Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/zeni/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader Layer3Labs pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/zeni/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader Layer3Labs pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/zeni/",
  "readerQuestion": "What can I use instead of Zeni for startup bookkeeping? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/approval-manifest.json",
      "sha256": "c31390fd3876c01c6877dfcaa20c0b90b51a5238d102faca8d3a5f4970470bd5"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/chart-review.json",
      "sha256": "0c2c4766c1a4e71f07df90313ac256b0fbe87caad8f1ac05e448aea8e8be4954"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Zeni options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Published pricing pages list per-plan sticker rates in isolation without modeling seat scaling, volume overages, or add-on break-even thresholds across Zeni and its top alternatives.",
  "finding": "Pilot, Puzzle, Xero, Zoho Books and FreshBooks are five Zeni alternatives. Zeni lists AI bookkeeping from $549 a month ($494 billed annually), while Pilot lists Essentials at $99 a month, Puzzle lists software from $30 a month and Xero lists plans from $27 a month.",
  "conditions": "Applies to published self-serve USD/EUR rates converted at parity as of the verification date on annual billing unless noted.",
  "whatWouldChange": "A reduction in Zeni add-on or overage pricing, or removal of free/starter tier allowances on competing platforms, would shift the break-even threshold.",
  "method": "Deterministic total-cost-of-ownership calculation across 3 standardized team/usage scenarios using published base fees, per-seat charges, included volume caps, overage blocks, and mandatory channel add-ons.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes negotiated enterprise discounts, implementation labor, and third-party telephony/LLM API pass-through usage outside published plan allowances.",
  "counterexample": "Software at $30-$120 a month is not the same product as a $549 service. Zeni's price includes a dedicated finance team and AI bill payments, while Puzzle's $72 Core plan and Xero's $59 Growing plan are tools you operate yourself, and Puzzle's service layer starts at $171 a month for up to $10,000 of monthly expenses. A founder who needs closed books every month and will not touch the software should compare Zeni to Pilot and Puzzle's service plans, not to Xero's subscription.",
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-04/mindmap/evidence/zeni/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/zeni/model.py",
      "sha256": "d0cb9bf1854d48d8234dc5145c0af6e49bbf2b7e89f6ce8ee9d14b9aaba985e2"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/zeni-vendors.json",
        "sha256": "fc7c40850ac9fb0c29f86b912927f1a4bd02c3c5e8ebbacd48ba775532806c19"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/zeni/output.json",
      "sha256": "7b65166b8c2224b5180caac9597dec0dd836091f14e89f791d4aca9ad9e3e127"
    }
  },
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/zeni/cases.json",
    "sha256": "8463844e806d58e55ee28bbe53939dddfa375613c8f785df5f08ecc1dbd954b3"
  },
  "caseDecisions": "Evaluated retrieved _approved-cases.json candidates; relied on deterministic vendor-rate scenario modeling and Layer3 catalog context without claiming unverified client outcomes.",
  "caseUses": [],
  "comparisons": [
    {
      "kind": "public-data",
      "status": "used",
      "basis": "modeled",
      "reason": "Multi-vendor published pricing tiers and usage caps directly govern switching TCO.",
      "scope": "Published self-serve tiers across 6 compared vendors as of 2026-12-04.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/zeni/comparison-plan.json",
        "sha256": "c32de5fa31b49d7047f2f97a4f621f9eaa6039cc3968e26213b5224512354bc2"
      },
      "coveredItems": [
        "Zeni",
        "Pilot",
        "Puzzle",
        "Xero",
        "Zoho Books",
        "FreshBooks"
      ],
      "excludedItems": {},
      "sources": [
        {
          "item": "Zeni",
          "url": "https://www.zeni.ai/pricing",
          "checkedAt": "2026-12-04T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/zeni-vendors.json",
            "sha256": "fc7c40850ac9fb0c29f86b912927f1a4bd02c3c5e8ebbacd48ba775532806c19"
          },
          "extractedFacts": "Zeni (AI Bookkeeping Starter): base=$549/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: pre-revenue startups that want a dedicated finance team. Features/Notes: Starter from $549 a month ($494 billed annually); Growth from $799 ($719 annually); Enterprise custom; pricing based on complexity, monthly expenses and annual revenue; CFO Lite from $1,599 a month plus a $2,000 setup fee."
        },
        {
          "item": "Pilot",
          "url": "https://pilot.com/pricing",
          "checkedAt": "2026-12-04T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/zeni-vendors.json",
            "sha256": "fc7c40850ac9fb0c29f86b912927f1a4bd02c3c5e8ebbacd48ba775532806c19"
          },
          "extractedFacts": "Pilot (Essentials): base=$99/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: small businesses with up to $100,000 of monthly expenses. Features/Notes: Essentials $99 a month for up to $100,000 in monthly expenses; Core is quote-based with no public price; cash-basis bookkeeping with a year-end package for your tax preparer."
        },
        {
          "item": "Puzzle",
          "url": "https://www.puzzle.io/pricing",
          "checkedAt": "2026-12-04T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/zeni-vendors.json",
            "sha256": "fc7c40850ac9fb0c29f86b912927f1a4bd02c3c5e8ebbacd48ba775532806c19"
          },
          "extractedFacts": "Puzzle (Core): base=$72/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: founders who want AI-drafted books they review. Features/Notes: Starter $30 a month (1 seat); Core $72 a month (5 seats); Complete $120 a month; accounting service from $171 a month for up to $10,000 of monthly expenses."
        },
        {
          "item": "Xero",
          "url": "https://www.xero.com/us/pricing/",
          "checkedAt": "2026-12-04T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/zeni-vendors.json",
            "sha256": "fc7c40850ac9fb0c29f86b912927f1a4bd02c3c5e8ebbacd48ba775532806c19"
          },
          "extractedFacts": "Xero (Growing): base=$59/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: small businesses that want unlimited users. Features/Notes: Early $27 a month; Growing $59 a month; Established $97 a month; 80% off for the first 3 months advertised; no per-user license fees."
        },
        {
          "item": "Zoho Books",
          "url": "https://www.zoho.com/us/books/pricing/",
          "checkedAt": "2026-12-04T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/zeni-vendors.json",
            "sha256": "fc7c40850ac9fb0c29f86b912927f1a4bd02c3c5e8ebbacd48ba775532806c19"
          },
          "extractedFacts": "Zoho Books (Standard): base=$20/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: small businesses that want a free entry plan. Features/Notes: Free plan $0 (1 user plus 1 accountant); Standard $20 a month ($15 billed annually, 3 users); Professional $50 ($40 annually, 5 users); Premium $70 ($60 annually, 10 users)."
        },
        {
          "item": "FreshBooks",
          "url": "https://www.freshbooks.com/pricing",
          "checkedAt": "2026-12-04T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/zeni-vendors.json",
            "sha256": "fc7c40850ac9fb0c29f86b912927f1a4bd02c3c5e8ebbacd48ba775532806c19"
          },
          "extractedFacts": "FreshBooks (Plus): base=$43/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: freelancers whose cost should follow client count. Features/Notes: Lite $23 a month (up to 5 billable clients); Plus $43 a month (up to 50 clients); Premium $70 a month; team members $11 a month each."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/zeni-vendors.json",
      "sha256": "fc7c40850ac9fb0c29f86b912927f1a4bd02c3c5e8ebbacd48ba775532806c19"
    }
  ]
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "subject": "Zeni",
  "scenarioCount": 3,
  "scenarios": [
    {
      "scenario": "1 user, books closed by a service",
      "seats": 1,
      "monthlyVolume": 1,
      "requiresAddon": false,
      "lowestCostVendor": "Zoho Books",
      "lowestMonthlyUsd": 20.0,
      "lowestAnnualUsd": 240.0,
      "quotes": {
        "Zeni": {
          "monthlyUsd": 549.0,
          "annualUsd": 6588.0,
          "unitOverageUsd": 0.0,
          "plan": "AI Bookkeeping Starter",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Pilot": {
          "monthlyUsd": 99.0,
          "annualUsd": 1188.0,
          "unitOverageUsd": 0.0,
          "plan": "Essentials",
          "savingsVsSubjectMonthlyUsd": 450.0,
          "savingsVsSubjectAnnualUsd": 5400.0
        },
        "Puzzle": {
          "monthlyUsd": 72.0,
          "annualUsd": 864.0,
          "unitOverageUsd": 0.0,
          "plan": "Core",
          "savingsVsSubjectMonthlyUsd": 477.0,
          "savingsVsSubjectAnnualUsd": 5724.0
        },
        "Xero": {
          "monthlyUsd": 59.0,
          "annualUsd": 708.0,
          "unitOverageUsd": 0.0,
          "plan": "Growing",
          "savingsVsSubjectMonthlyUsd": 490.0,
          "savingsVsSubjectAnnualUsd": 5880.0
        },
        "Zoho Books": {
          "monthlyUsd": 20.0,
          "annualUsd": 240.0,
          "unitOverageUsd": 0.0,
          "plan": "Standard",
          "savingsVsSubjectMonthlyUsd": 529.0,
          "savingsVsSubjectAnnualUsd": 6348.0
        },
        "FreshBooks": {
          "monthlyUsd": 43.0,
          "annualUsd": 516.0,
          "unitOverageUsd": 0.0,
          "plan": "Plus",
          "savingsVsSubjectMonthlyUsd": 506.0,
          "savingsVsSubjectAnnualUsd": 6072.0
        }
      }
    },
    {
      "scenario": "5 users, books closed by a service",
      "seats": 5,
      "monthlyVolume": 1,
      "requiresAddon": false,
      "lowestCostVendor": "Zoho Books",
      "lowestMonthlyUsd": 20.0,
      "lowestAnnualUsd": 240.0,
      "quotes": {
        "Zeni": {
          "monthlyUsd": 549.0,
          "annualUsd": 6588.0,
          "unitOverageUsd": 0.0,
          "plan": "AI Bookkeeping Starter",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Pilot": {
          "monthlyUsd": 99.0,
          "annualUsd": 1188.0,
          "unitOverageUsd": 0.0,
          "plan": "Essentials",
          "savingsVsSubjectMonthlyUsd": 450.0,
          "savingsVsSubjectAnnualUsd": 5400.0
        },
        "Puzzle": {
          "monthlyUsd": 72.0,
          "annualUsd": 864.0,
          "unitOverageUsd": 0.0,
          "plan": "Core",
          "savingsVsSubjectMonthlyUsd": 477.0,
          "savingsVsSubjectAnnualUsd": 5724.0
        },
        "Xero": {
          "monthlyUsd": 59.0,
          "annualUsd": 708.0,
          "unitOverageUsd": 0.0,
          "plan": "Growing",
          "savingsVsSubjectMonthlyUsd": 490.0,
          "savingsVsSubjectAnnualUsd": 5880.0
        },
        "Zoho Books": {
          "monthlyUsd": 20.0,
          "annualUsd": 240.0,
          "unitOverageUsd": 0.0,
          "plan": "Standard",
          "savingsVsSubjectMonthlyUsd": 529.0,
          "savingsVsSubjectAnnualUsd": 6348.0
        },
        "FreshBooks": {
          "monthlyUsd": 43.0,
          "annualUsd": 516.0,
          "unitOverageUsd": 0.0,
          "plan": "Plus",
          "savingsVsSubjectMonthlyUsd": 506.0,
          "savingsVsSubjectAnnualUsd": 6072.0
        }
      }
    },
    {
      "scenario": "5 users, software only",
      "seats": 5,
      "monthlyVolume": 0,
      "requiresAddon": false,
      "lowestCostVendor": "Zoho Books",
      "lowestMonthlyUsd": 20.0,
      "lowestAnnualUsd": 240.0,
      "quotes": {
        "Zeni": {
          "monthlyUsd": 549.0,
          "annualUsd": 6588.0,
          "unitOverageUsd": 0.0,
          "plan": "AI Bookkeeping Starter",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Pilot": {
          "monthlyUsd": 99.0,
          "annualUsd": 1188.0,
          "unitOverageUsd": 0.0,
          "plan": "Essentials",
          "savingsVsSubjectMonthlyUsd": 450.0,
          "savingsVsSubjectAnnualUsd": 5400.0
        },
        "Puzzle": {
          "monthlyUsd": 72.0,
          "annualUsd": 864.0,
          "unitOverageUsd": 0.0,
          "plan": "Core",
          "savingsVsSubjectMonthlyUsd": 477.0,
          "savingsVsSubjectAnnualUsd": 5724.0
        },
        "Xero": {
          "monthlyUsd": 59.0,
          "annualUsd": 708.0,
          "unitOverageUsd": 0.0,
          "plan": "Growing",
          "savingsVsSubjectMonthlyUsd": 490.0,
          "savingsVsSubjectAnnualUsd": 5880.0
        },
        "Zoho Books": {
          "monthlyUsd": 20.0,
          "annualUsd": 240.0,
          "unitOverageUsd": 0.0,
          "plan": "Standard",
          "savingsVsSubjectMonthlyUsd": 529.0,
          "savingsVsSubjectAnnualUsd": 6348.0
        },
        "FreshBooks": {
          "monthlyUsd": 43.0,
          "annualUsd": 516.0,
          "unitOverageUsd": 0.0,
          "plan": "Plus",
          "savingsVsSubjectMonthlyUsd": 506.0,
          "savingsVsSubjectAnnualUsd": 6072.0
        }
      }
    }
  ]
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-04/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-04

1. Target `/alternatives/airwallex/` — Airwallex Alternatives 2026: Fees and Plans Compared: What can I use instead of Airwallex for international business payments? [verb-only — no PAA, no completions]
2. Target `/alternatives/avant/` — Avant Alternatives 2026: Loan Rates and Fees Compared: What can I use instead of Avant for a personal loan? [verb-only — no PAA, no completions]
3. Target `/alternatives/zeni/` — Zeni Alternatives 2026: Bookkeeping Prices Compared: What can I use instead of Zeni for startup bookkeeping? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-04/mindmap/research/sources/zeni-vendors.json`
```
{
  "retrievedAt": "2026-12-04T00:00:00Z",
  "subject": "Zeni",
  "officialUrl": "https://www.zeni.ai/",
  "vendors": [
    {
      "name": "Zeni",
      "planName": "AI Bookkeeping Starter",
      "baseMonthlyUsd": 549,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "pre-revenue startups that want a dedicated finance team",
      "notes": "Starter from $549 a month ($494 billed annually); Growth from $799 ($719 annually); Enterprise custom; pricing based on complexity, monthly expenses and annual revenue; CFO Lite from $1,599 a month plus a $2,000 setup fee",
      "limits": "",
      "sourceUrl": "https://www.zeni.ai/pricing",
      "modeled": true
    },
    {
      "name": "Pilot",
      "planName": "Essentials",
      "baseMonthlyUsd": 99,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "small businesses with up to $100,000 of monthly expenses",
      "notes": "Essentials $99 a month for up to $100,000 in monthly expenses; Core is quote-based with no public price; cash-basis bookkeeping with a year-end package for your tax preparer",
      "limits": "",
      "sourceUrl": "https://pilot.com/pricing",
      "modeled": true
    },
    {
      "name": "Puzzle",
      "planName": "Core",
      "baseMonthlyUsd": 72,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "founders who want AI-drafted books they review",
      "notes": "Starter $30 a month (1 seat); Core $72 a month (5 seats); Complete $120 a month; accounting service from $171 a month for up to $10,000 of monthly expenses",
      "limits": "",
      "sourceUrl": "https://www.puzzle.io/pricing",
      "modeled": true
    },
    {
      "name": "Xero",
      "planName": "Growing",
      "baseMonthlyUsd": 59,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "small businesses that want unlimited users",
      "notes": "Early $27 a month; Growing $59 a month; Established $97 a month; 80% off for the first 3 months advertised; no per-user license fees",
      "limits": "",
      "sourceUrl": "https://www.xero.com/us/pricing/",
      "modeled": true
    },
    {
      "name": "Zoho Books",
      "planName": "Standard",
      "baseMonthlyUsd": 20,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "small businesses that want a free entry plan",
      "notes": "Free plan $0 (1 user plus 1 accountant); Standard $20 a month ($15 billed annually, 3 users); Professional $50 ($40 annually, 5 users); Premium $70 ($60 annually, 10 users)",
      "limits": "",
      "sourceUrl": "https://www.zoho.com/us/books/pricing/",
      "modeled": true
    },
    {
      "name": "FreshBooks",
      "planName": "Plus",
      "baseMonthlyUsd": 43,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "freelancers whose cost should follow client count",
      "notes": "Lite $23 a month (up to 5 billable clients); Plus $43 a month (up to 50 clients); Premium $70 a month; team members $11 a month each",
      "limits": "",
      "sourceUrl": "https://www.freshbooks.com/pricing",
      "modeled":
```
