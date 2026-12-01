# Approved Page Assignment: `/alternatives/interactive-brokers/` (`interactive-brokers`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Interactive Brokers Alternatives 2026: Commissions Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What brokerages can I use instead of Interactive Brokers, and what do they charge? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Charles Schwab, Fidelity, Webull, Firstrade and tastytrade are five Interactive Brokers alternatives. Interactive Brokers lists $0 for US stocks and ETFs on IBKR Lite and $0.65 per options contract on IBKR Pro Fixed, while Webull and Firstrade list $0 commissions on options and Schwab lists $0.65 per contract.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "interactive brokers alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"interactive brokers alternatives\" checked 2026-12-01."
- **Why New Page / Angle:** No existing Layer3Labs route covers /alternatives/interactive-brokers/; verified deduplication against data/comparisons*.ts and sitemap.
- **Intent-Based Our Takeaway:** "Charles Schwab, Fidelity, Webull, Firstrade and tastytrade are five Interactive Brokers alternatives. Interactive Brokers lists $0 for US stocks and ETFs on IBKR Lite and $0.65 per options contract on IBKR Pro Fixed, while Webull and Firstrade list $0 commissions on options and Schwab lists $0.65 per contract."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/interactive-brokers/" --note "<fresh 2-sentence quote>"`.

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

## Pre-Computed Practical Workload & Human-Unit Translations (Verified Closed-World Math — Use Where Helpful)
Translate abstract vendor speeds, caps, credits, or billing cycles into concrete human work units (such as 10-page PDFs, 30-minute meetings, and 8-hour workdays saved) using these exact pre-computed figures and stating the reference assumption transparently (never claim hands-on product execution unless `basis == "measured"`):
```json
[
  {
    "kind": "merchant_order_margin_scenarios",
    "assumptions": "Published 1.5% transaction/channel fee + $0.00 fixed per-order fee modeled across $45, $120, and $250 AOV at 25% vs. 55% gross product margin.",
    "scenarios": [
      {
        "orderValueUsd": 45.0,
        "feeUsd": 0.67,
        "netMarginAfterFeeAt25PctGrossUsd": 10.58,
        "shareOf25PctGrossMarginConsumedPct": 6.0,
        "netMarginAfterFeeAt55PctGrossUsd": 24.08
      },
      {
        "orderValueUsd": 120.0,
        "feeUsd": 1.8,
        "netMarginAfterFeeAt25PctGrossUsd": 28.2,
        "shareOf25PctGrossMarginConsumedPct": 6.0,
        "netMarginAfterFeeAt55PctGrossUsd": 64.2
      },
      {
        "orderValueUsd": 250.0,
        "feeUsd": 3.75,
        "netMarginAfterFeeAt25PctGrossUsd": 58.75,
        "shareOf25PctGrossMarginConsumedPct": 6.0,
        "netMarginAfterFeeAt55PctGrossUsd": 133.75
      }
    ]
  }
]
```

## Approved Section Outline
1. **Best Interactive Brokers Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Charles Schwab: Pricing, Caps, and Tradeoffs vs. Interactive Brokers** — Verified Charles Schwab tiers, hard limits, ideal fit, and where Interactive Brokers still wins
3. **Webull: Pricing, Caps, and Tradeoffs vs. Interactive Brokers** — Verified Webull tiers, hard limits, ideal fit, and where Interactive Brokers still wins
4. **Firstrade: Pricing, Caps, and Tradeoffs vs. Interactive Brokers** — Verified Firstrade tiers, hard limits, ideal fit, and where Interactive Brokers still wins
5. **Fidelity: Pricing, Caps, and Tradeoffs vs. Interactive Brokers** — Verified Fidelity tiers, hard limits, ideal fit, and where Interactive Brokers still wins
6. **tastytrade: Pricing, Caps, and Tradeoffs vs. Interactive Brokers** — Verified tastytrade tiers, hard limits, ideal fit, and where Interactive Brokers still wins
7. **How to Choose a Interactive Brokers Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When Interactive Brokers Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/interactive-brokers/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader Layer3Labs pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/interactive-brokers/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader Layer3Labs pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/interactive-brokers/",
  "readerQuestion": "What brokerages can I use instead of Interactive Brokers, and what do they charge? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/approval-manifest.json",
      "sha256": "db4ebea34b83c2bb453dc5f7baeb2dba953080f23ae8ba7ccb53e2d87ed97b3d"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/chart-review.json",
      "sha256": "041325e3623f77130fe2c32094bf73b9cb6e4c533b0a6bc4dfb139337d0eff05"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Interactive Brokers options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Interactive Brokers, Charles Schwab, Webull.",
  "finding": "Charles Schwab, Fidelity, Webull, Firstrade and tastytrade are five Interactive Brokers alternatives. Interactive Brokers lists $0 for US stocks and ETFs on IBKR Lite and $0.65 per options contract on IBKR Pro Fixed, while Webull and Firstrade list $0 commissions on options and Schwab lists $0.65 per contract.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-01.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Interactive Brokers, Charles Schwab, Webull shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "IBKR Pro Fixed charges $0.005 a share with a $1.00 minimum per order, so a 100-share order costs $1.00 and a 1,000-share order costs $5.00, while Schwab, Fidelity, Webull and Firstrade list $0 online stock commissions. The gap reverses only on volume: IBKR Pro Tiered lists $0.15 to $0.65 per options contract as monthly volume rises, but the page we read does not publish the volume breakpoints, so the lower rate cannot be assumed. Exchange, clearing and regulatory fees apply on IBKR Pro Tiered and are not in the commission.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/interactive-brokers/cases.json",
    "sha256": "63bfa126aa0519ad0d9974f006cb158c843595d01c5623511bad4c63d39d83f8"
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
      "scope": "Verified public self-serve pricing across 4 of 6 compared options on 2026-12-01.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/interactive-brokers/public-comparison-plan.json",
        "sha256": "b0e8c2b8d9b14d9571cae3f4e0de741df445076c96bf994c0037ecbb73723091"
      },
      "coveredItems": [
        "Interactive Brokers",
        "Charles Schwab",
        "Webull",
        "Firstrade"
      ],
      "excludedItems": {
        "Fidelity": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "tastytrade": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Interactive Brokers",
          "url": "https://www.interactivebrokers.com/en/pricing/commissions-home.php",
          "checkedAt": "2026-12-01T16:44:30Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/interactive-brokers-benchmark-vendors.json",
            "sha256": "29d8aa062d799e944f0feddd8877fd7f2ffcd9fe7e72417c5b3dd81506e069fd"
          },
          "extractedFacts": "Interactive Brokers (IBKR Pro Fixed): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Charles Schwab",
          "url": "https://www.schwab.com/pricing",
          "checkedAt": "2026-12-01T16:44:30Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/interactive-brokers-benchmark-vendors.json",
            "sha256": "29d8aa062d799e944f0feddd8877fd7f2ffcd9fe7e72417c5b3dd81506e069fd"
          },
          "extractedFacts": "Charles Schwab (Online equity and options): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Webull",
          "url": "https://www.webull.com/pricing",
          "checkedAt": "2026-12-01T16:44:30Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/interactive-brokers-benchmark-vendors.json",
            "sha256": "29d8aa062d799e944f0feddd8877fd7f2ffcd9fe7e72417c5b3dd81506e069fd"
          },
          "extractedFacts": "Webull (Webull self-directed): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Firstrade",
          "url": "https://www.firstrade.com/content/en-us/trading/pricing",
          "checkedAt": "2026-12-01T16:44:30Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/interactive-brokers-benchmark-vendors.json",
            "sha256": "29d8aa062d799e944f0feddd8877fd7f2ffcd9fe7e72417c5b3dd81506e069fd"
          },
          "extractedFacts": "Firstrade (Firstrade): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/interactive-brokers-benchmark-vendors.json",
      "sha256": "29d8aa062d799e944f0feddd8877fd7f2ffcd9fe7e72417c5b3dd81506e069fd"
    },
    {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/interactive-brokers/benchmark-inputs.json",
      "sha256": "e6cb1e1d7796d13a18452f70acd6e9678bde3d9bc94e2d5969a4d7e2e0c1493b"
    },
    {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/interactive-brokers/public-comparison-plan.json",
      "sha256": "b0e8c2b8d9b14d9571cae3f4e0de741df445076c96bf994c0037ecbb73723091"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-01/mindmap/evidence/interactive-brokers/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/interactive-brokers/model.py",
      "sha256": "7d36bbcde157569532f35e86acb022b01cacb9786c5fbe67348f985288b6fc08"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/interactive-brokers/benchmark-inputs.json",
        "sha256": "e6cb1e1d7796d13a18452f70acd6e9678bde3d9bc94e2d5969a4d7e2e0c1493b"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/interactive-brokers/output.json",
      "sha256": "2200bf5b8a2dba2c546ca5888df7da4c21741c8d16e5060d233212d174db6522"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Interactive Brokers",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Webull"
  ],
  "scenarios": [
    {
      "scenario": "Occasional: 10 options contracts a month",
      "lowestCostVendor": "Webull",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Interactive Brokers": {
          "monthlyUsd": 6.5,
          "annualUsd": 78.0,
          "plan": "IBKR Pro Fixed",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Charles Schwab": {
          "monthlyUsd": 6.5,
          "annualUsd": 78.0,
          "plan": "Online equity and options",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Webull": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Webull self-directed",
          "savingsVsSubjectMonthlyUsd": 6.5,
          "savingsVsSubjectAnnualUsd": 78.0
        },
        "Firstrade": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Firstrade",
          "savingsVsSubjectMonthlyUsd": 6.5,
          "savingsVsSubjectAnnualUsd": 78.0
        }
      }
    },
    {
      "scenario": "Active: 100 options contracts a month",
      "lowestCostVendor": "Webull",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Interactive Brokers": {
          "monthlyUsd": 65.0,
          "annualUsd": 780.0,
          "plan": "IBKR Pro Fixed",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Charles Schwab": {
          "monthlyUsd": 65.0,
          "annualUsd": 780.0,
          "plan": "Online equity and options",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Webull": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Webull self-directed",
          "savingsVsSubjectMonthlyUsd": 65.0,
          "savingsVsSubjectAnnualUsd": 780.0
        },
        "Firstrade": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Firstrade",
          "savingsVsSubjectMonthlyUsd": 65.0,
          "savingsVsSubjectAnnualUsd": 780.0
        }
      }
    },
    {
      "scenario": "Heavy: 1,000 options contracts a month",
      "lowestCostVendor": "Webull",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Interactive Brokers": {
          "monthlyUsd": 650.0,
          "annualUsd": 7800.0,
          "plan": "IBKR Pro Fixed",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Charles Schwab": {
          "monthlyUsd": 650.0,
          "annualUsd": 7800.0,
          "plan": "Online equity and options",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Webull": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Webull self-directed",
          "savingsVsSubjectMonthlyUsd": 650.0,
          "savingsVsSubjectAnnualUsd": 7800.0
        },
        "Firstrade": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Firstrade",
          "savingsVsSubjectMonthlyUsd": 650.0,
          "savingsVsSubjectAnnualUsd": 7800.0
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "Interactive Brokers",
      "Charles Schwab",
      "Webull",
      "Firstrade",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "Occasional: 10 options contracts a month",
        "$6.50/mo",
        "$6.50/mo",
        "$0.00/mo",
        "$0.00/mo",
        "Webull ($0.00/mo)"
      ],
      [
        "Active: 100 options contracts a month",
        "$65.00/mo",
        "$65.00/mo",
        "$0.00/mo",
        "$0.00/mo",
        "Webull ($0.00/mo)"
      ],
      [
        "Heavy: 1,000 options contracts a month",
        "$650.00/mo",
        "$650.00/mo",
        "$0.00/mo",
        "$0.00/mo",
        "Webull ($0.00/mo)"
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
### `reports/alternatives-daily/2026-12-01/mindmap/research/sources/interactive-brokers-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-01T16:44:30Z",
  "route": "/alternatives/interactive-brokers/",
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
      "notes": "$0 stocks and ETFs; stock and ETF options $1 per contract to open ($10 maximum per leg) and $0 to close; futures from $0.75 per contract",
      "limits": "",
      "sourceUrl": "https://tastytrade.com/pricing/",
      "modeled": false
    }
  ],
  "scenarios": [
    {
      "name": "Occasional: 10 options contracts a month",
      "seats": 1,
      "monthlyVolume": 10
    },
    {
      "name": "Active: 100 options contracts a month",
      "seats": 1,
      "monthlyVolume": 100
    },
    {
      "name": "Heavy: 1,000 options contracts a month",
      "seats": 1,
      "monthlyVolume": 1000
    }
  ]
}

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


# WRITING CONSTRAINTS FOR THIS PAGE (apply on top of everything above)
- This page lists brokerage commissions and account fees only. It gives no investment advice. Never write "superior", "best", "better choice", "remains the better fit for investors", or any recommendation of a brokerage for a person's goals. Write "fits people who trade X" only about fee structure, and put every fit statement in terms of published fees.
- Use only facts in the SOURCE facts. Do not claim execution quality, platform features, global-market access beyond the sentence "Interactive Brokers lists commissions for global markets" if present in facts, "infrastructure", or anything about volume thresholds. IBKR Pro Tiered volume breakpoints are NOT published on the page read: say so.
- Webull and Firstrade tie at $0 in the model: never name one the lowest-cost pick; say "Webull and Firstrade tie at $0.00".
- Webull's $0 applies to US-listed stock, ETF and options commissions; $0.50 per contract applies on certain index options.
- tastytrade: $1 per contract to open, $10 maximum per leg, $0 to close. A round trip of N contracts on IBKR Pro Fixed at $0.65 per contract each way is $1.30 per contract (assume each side is charged the per-contract commission); only state this if clearly labeled as an assumption. At 15 contracts per leg tastytrade's open cost hits $10 while IBKR Pro Fixed opening costs $9.75; at 16 contracts it is $10.40 vs $10.00.
- "Who This Is Not For": name people whose fee exposure this page does not cover (stock-only traders who pay $0 everywhere, people comparing margin rates or cash interest, futures or bond traders, people who need execution or platform comparisons), and say what to read instead on this site ([Fidelity alternatives](/alternatives/fidelity/), [Charles Schwab alternatives](/alternatives/charles-schwab/)). Give 3 to 4 sentences, not 2.
- "What Would Change Our Answer": 4 concrete bullets (Webull or Firstrade adding a contract fee, Schwab changing $0.65, Interactive Brokers publishing IBKR Pro Tiered breakpoints, Fidelity's contract fee being read from its PDF schedule).
- Every alternatives section needs a worked cost example from the model (10, 100 or 1,000 contracts) or the stock-order arithmetic ($1.00 on a 100-share IBKR Pro Fixed order, $5.00 on 1,000 shares). The intro must not contain unsourced generalities such as "can accumulate quickly for domestic traders".
- Do not invent any account-fee fact. Interactive Brokers: IBKR Lite lists no minimums per order and no inactivity fees; do not state inactivity fees for IBKR Pro.
