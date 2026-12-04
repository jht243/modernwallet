# Approved Page Assignment: `/alternatives/avant/` (`avant`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Avant Alternatives 2026: Loan Rates and Fees Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Avant for a personal loan? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Upgrade, Prosper, Best Egg, Upstart and OneMain Financial are five Avant alternatives. Avant lists APRs of 9.95%-35.99% with an administration fee of up to 9.99% on loans of $2,000-$35,000, while Upgrade lists 7.74%-35.99% with a 1.85%-9.99% origination fee and Best Egg lists 6.99%-35.99% with a 0.99%-9.99% fee.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "avant alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"avant alternatives\" checked 2026-12-04."
- **Why New Page / Angle:** No existing Layer3Labs route covers /alternatives/avant/; verified deduplication against data/comparisons*.ts and sitemap.
- **Intent-Based Our Takeaway:** "Upgrade, Prosper, Best Egg, Upstart and OneMain Financial are five Avant alternatives. Avant lists APRs of 9.95%-35.99% with an administration fee of up to 9.99% on loans of $2,000-$35,000, while Upgrade lists 7.74%-35.99% with a 1.85%-9.99% origination fee and Best Egg lists 6.99%-35.99% with a 0.99%-9.99% fee."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/avant/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/auto-loan/car-affordability-calculator",
    "title": "Car Affordability Calculator: How Much Car Can I Afford?",
    "placementInstruction": "Link and call out `/auto-loan/car-affordability-calculator` (Car Affordability Calculator: How Much Car Can I Afford?) prominently near your top-half scenario table so readers can test their own numbers."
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
    "assumptions": "Published 9.99% transaction/channel fee + $0.30 fixed per-order fee modeled across $45, $120, and $250 AOV at 25% vs. 55% gross product margin.",
    "scenarios": [
      {
        "orderValueUsd": 45.0,
        "feeUsd": 4.8,
        "netMarginAfterFeeAt25PctGrossUsd": 6.45,
        "shareOf25PctGrossMarginConsumedPct": 42.7,
        "netMarginAfterFeeAt55PctGrossUsd": 19.95
      },
      {
        "orderValueUsd": 120.0,
        "feeUsd": 12.29,
        "netMarginAfterFeeAt25PctGrossUsd": 17.71,
        "shareOf25PctGrossMarginConsumedPct": 41.0,
        "netMarginAfterFeeAt55PctGrossUsd": 53.71
      },
      {
        "orderValueUsd": 250.0,
        "feeUsd": 25.28,
        "netMarginAfterFeeAt25PctGrossUsd": 37.22,
        "shareOf25PctGrossMarginConsumedPct": 40.4,
        "netMarginAfterFeeAt55PctGrossUsd": 112.22
      }
    ]
  }
]
```

## Approved Section Outline
1. **Best Avant Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Upgrade: Pricing, Caps, and Tradeoffs vs. Avant** — Verified Upgrade tiers, hard limits, ideal fit, and where Avant still wins
3. **Prosper: Pricing, Caps, and Tradeoffs vs. Avant** — Verified Prosper tiers, hard limits, ideal fit, and where Avant still wins
4. **Best Egg: Pricing, Caps, and Tradeoffs vs. Avant** — Verified Best Egg tiers, hard limits, ideal fit, and where Avant still wins
5. **Upstart: Pricing, Caps, and Tradeoffs vs. Avant** — Verified Upstart tiers, hard limits, ideal fit, and where Avant still wins
6. **OneMain Financial: Pricing, Caps, and Tradeoffs vs. Avant** — Verified OneMain Financial tiers, hard limits, ideal fit, and where Avant still wins
7. **How to Choose a Avant Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When Avant Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/avant/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader Layer3Labs pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/avant/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader Layer3Labs pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/avant/",
  "readerQuestion": "What can I use instead of Avant for a personal loan? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/approval-manifest.json",
      "sha256": "c31390fd3876c01c6877dfcaa20c0b90b51a5238d102faca8d3a5f4970470bd5"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/chart-review.json",
      "sha256": "0c2c4766c1a4e71f07df90313ac256b0fbe87caad8f1ac05e448aea8e8be4954"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Avant options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Avant, Upgrade, Prosper.",
  "finding": "Upgrade, Prosper, Best Egg, Upstart and OneMain Financial are five Avant alternatives. Avant lists APRs of 9.95%-35.99% with an administration fee of up to 9.99% on loans of $2,000-$35,000, while Upgrade lists 7.74%-35.99% with a 1.85%-9.99% origination fee and Best Egg lists 6.99%-35.99% with a 0.99%-9.99% fee.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-04.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Avant, Upgrade, Prosper shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "The top published fee is a ceiling, not a typical charge. At the 9.99% maximum a $10,000 loan carries $999 in fees at Avant, Upgrade, Best Egg and Prosper, but Upgrade's published minimum of 1.85% would be $185 and Best Egg's 0.99% would be $99. A borrower whose offer lands at the low end of one lender's range and the high end of another's can see a $900 difference on the same loan, so the offer, not the advertised range, decides the cost.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/avant/cases.json",
    "sha256": "dcedf7dbce6c691639c5361ddbc43febc18acf68533e6d31955d6d74df4b71b0"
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
      "scope": "Verified public self-serve pricing across 5 of 6 compared options on 2026-12-04.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/avant/public-comparison-plan.json",
        "sha256": "bf5b2987dda5774dbb918ff011b05d90832e7482887b988f454d3a95c4c4fe5b"
      },
      "coveredItems": [
        "Avant",
        "Upgrade",
        "Prosper",
        "Best Egg",
        "OneMain Financial"
      ],
      "excludedItems": {
        "Upstart": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Avant",
          "url": "https://www.avant.com/personal-loans",
          "checkedAt": "2026-12-04T16:44:32Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/avant-benchmark-vendors.json",
            "sha256": "c7b08dc8636ef2620c22fed9ea70d75abe78f0950ce8b4ba8beb4b1047fb0343"
          },
          "extractedFacts": "Avant (Personal loan): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Upgrade",
          "url": "https://www.upgrade.com/personal-loans/",
          "checkedAt": "2026-12-04T16:44:32Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/avant-benchmark-vendors.json",
            "sha256": "c7b08dc8636ef2620c22fed9ea70d75abe78f0950ce8b4ba8beb4b1047fb0343"
          },
          "extractedFacts": "Upgrade (Personal loan): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Prosper",
          "url": "https://www.prosper.com/personal-loans",
          "checkedAt": "2026-12-04T16:44:32Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/avant-benchmark-vendors.json",
            "sha256": "c7b08dc8636ef2620c22fed9ea70d75abe78f0950ce8b4ba8beb4b1047fb0343"
          },
          "extractedFacts": "Prosper (Personal loan): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Best Egg",
          "url": "https://www.bestegg.com/personal-loans/",
          "checkedAt": "2026-12-04T16:44:32Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/avant-benchmark-vendors.json",
            "sha256": "c7b08dc8636ef2620c22fed9ea70d75abe78f0950ce8b4ba8beb4b1047fb0343"
          },
          "extractedFacts": "Best Egg (Personal loan): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "OneMain Financial",
          "url": "https://www.onemainfinancial.com/personal-loans",
          "checkedAt": "2026-12-04T16:44:32Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/avant-benchmark-vendors.json",
            "sha256": "c7b08dc8636ef2620c22fed9ea70d75abe78f0950ce8b4ba8beb4b1047fb0343"
          },
          "extractedFacts": "OneMain Financial (Personal loan): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/research/sources/avant-benchmark-vendors.json",
      "sha256": "c7b08dc8636ef2620c22fed9ea70d75abe78f0950ce8b4ba8beb4b1047fb0343"
    },
    {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/avant/benchmark-inputs.json",
      "sha256": "11654e36cf153472d62d7f6c7a0e5098533f66f64fbf5113f7617ac1f9773bd4"
    },
    {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/avant/public-comparison-plan.json",
      "sha256": "bf5b2987dda5774dbb918ff011b05d90832e7482887b988f454d3a95c4c4fe5b"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-04/mindmap/evidence/avant/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/avant/model.py",
      "sha256": "b87c64fc0db2ac2243d93940c2baa6622bb520c9f08e5e9e3114e971cb395860"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/avant/benchmark-inputs.json",
        "sha256": "11654e36cf153472d62d7f6c7a0e5098533f66f64fbf5113f7617ac1f9773bd4"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-04/mindmap/evidence/avant/output.json",
      "sha256": "2b5a214dfaa159af6958b646d67e3f3d75136ea5fa78f8893565fadd6195bcee"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Avant",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Avant"
  ],
  "scenarios": [
    {
      "scenario": "$5,000 loan",
      "lowestCostVendor": "Avant",
      "lowestMonthlyUsd": 499.49,
      "quotes": {
        "Avant": {
          "monthlyUsd": 499.49,
          "annualUsd": 5993.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Upgrade": {
          "monthlyUsd": 499.49,
          "annualUsd": 5993.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Prosper": {
          "monthlyUsd": 499.49,
          "annualUsd": 5993.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Best Egg": {
          "monthlyUsd": 499.49,
          "annualUsd": 5993.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "OneMain Financial": {
          "monthlyUsd": 499.99,
          "annualUsd": 5999.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": -0.5,
          "savingsVsSubjectAnnualUsd": -6.0
        }
      }
    },
    {
      "scenario": "$10,000 loan",
      "lowestCostVendor": "Avant",
      "lowestMonthlyUsd": 998.99,
      "quotes": {
        "Avant": {
          "monthlyUsd": 998.99,
          "annualUsd": 11987.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Upgrade": {
          "monthlyUsd": 998.99,
          "annualUsd": 11987.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Prosper": {
          "monthlyUsd": 998.99,
          "annualUsd": 11987.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Best Egg": {
          "monthlyUsd": 998.99,
          "annualUsd": 11987.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "OneMain Financial": {
          "monthlyUsd": 999.99,
          "annualUsd": 11999.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": -1.0,
          "savingsVsSubjectAnnualUsd": -12.0
        }
      }
    },
    {
      "scenario": "$20,000 loan",
      "lowestCostVendor": "Avant",
      "lowestMonthlyUsd": 1997.99,
      "quotes": {
        "Avant": {
          "monthlyUsd": 1997.99,
          "annualUsd": 23975.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Upgrade": {
          "monthlyUsd": 1997.99,
          "annualUsd": 23975.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Prosper": {
          "monthlyUsd": 1997.99,
          "annualUsd": 23975.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Best Egg": {
          "monthlyUsd": 1997.99,
          "annualUsd": 23975.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "OneMain Financial": {
          "monthlyUsd": 1999.99,
          "annualUsd": 23999.88,
          "plan": "Personal loan",
          "savingsVsSubjectMonthlyUsd": -2.0,
          "savingsVsSubjectAnnualUsd": -24.0
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "Avant",
      "Upgrade",
      "Prosper",
      "Best Egg",
      "OneMain Financial",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "$5,000 loan",
        "$499.49/mo",
        "$499.49/mo",
        "$499.49/mo",
        "$499.49/mo",
        "$499.99/mo",
        "Avant ($499.49/mo)"
      ],
      [
        "$10,000 loan",
        "$998.99/mo",
        "$998.99/mo",
        "$998.99/mo",
        "$998.99/mo",
        "$999.99/mo",
        "Avant ($998.99/mo)"
      ],
      [
        "$20,000 loan",
        "$1,997.99/mo",
        "$1,997.99/mo",
        "$1,997.99/mo",
        "$1,997.99/mo",
        "$1,999.99/mo",
        "Avant ($1,997.99/mo)"
      ]
    ]
  }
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
### `reports/alternatives-daily/2026-12-04/mindmap/research/sources/avant-vendors.json`
```
{
  "retrievedAt": "2026-12-04T00:00:00Z",
  "subject": "Avant",
  "officialUrl": "https://www.avant.com/",
  "vendors": [
    {
      "name": "Avant",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 99.9,
      "bestFit": "borrowers who want a $2,000-$35,000 loan",
      "notes": "Loans $2,000-$35,000; APR 9.95%-35.99%; terms 24-60 months; administration fee up to 9.99% (modeled at the maximum)",
      "limits": "",
      "sourceUrl": "https://www.avant.com/personal-loans",
      "modeled": true
    },
    {
      "name": "Upgrade",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 99.9,
      "bestFit": "borrowers who want up to $50,000",
      "notes": "Loans up to $50,000; APR 7.74%-35.99%; origination fee 1.85%-9.99% deducted from proceeds (modeled at the maximum)",
      "limits": "",
      "sourceUrl": "https://www.upgrade.com/personal-loans/",
      "modeled": true
    },
    {
      "name": "Prosper",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 99.9,
      "bestFit": "borrowers who want $2,000-$50,000 with terms to six years",
      "notes": "Loans $2,000-$50,000; APR 8.99%-35.99%; terms two to six years; origination fee 1%-9.99% (modeled at the maximum)",
      "limits": "",
      "sourceUrl": "https://www.prosper.com/personal-loans",
      "modeled": true
    },
    {
      "name": "Best Egg",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 99.9,
      "bestFit": "borrowers who want $2,000-$50,000",
      "notes": "Loans $2,000-$50,000; APR 6.99%-35.99%; origination fee 0.99%-9.99% of the loan amount (modeled at the maximum)",
      "limits": "",
      "sourceUrl": "https://www.bestegg.com/personal-loans/",
      "modeled": true
    },
    {
      "name": "Upstart",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want $1,000-$75,000",
      "notes": "Loans $1,000-$75,000; APR 6.1%-35.99% on 5-year rates offered in September 2026; published example shows an 8.31% origination fee; no maximum fee published on the homepage",
      "limits": "",
      "sourceUrl": "https://www.upstart.com/",
      "modeled": false
    },
    {
      "name": "OneMain Financial",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 100,
      "bestFit": "borrowers who want a branch network and secured options",
      "notes": "Loans $1,500-$35,000; APR 11.99%-35.99%; terms 24-60 months; origination fee flat $25-$500 or 1%-10% of the loan (modeled at 10%)",
      "limits": "",
      "sourceUrl": "https://www.onemainfinancial.com/personal-loans",
      "modeled": true
    }
  ],
  "scenarios": [
    {
      "name": "$5,000 loan",
      "seats": 1,
      "monthlyVolume": 5
    },
    {
      "name": "$10,000 loan",
      "seats": 1,
      "monthlyVol
```
### `reports/alternatives-daily/2026-12-04/mindmap/research/sources/avant-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-04T16:44:32Z",
  "route": "/alternatives/avant/",
  "subject": "Avant",
  "officialUrl": "https://www.avant.com/",
  "vendors": [
    {
      "name": "Avant",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 99.9,
      "bestFit": "borrowers who want a $2,000-$35,000 loan",
      "notes": "Loans $2,000-$35,000; APR 9.95%-35.99%; terms 24-60 months; administration fee up to 9.99% (modeled at the maximum)",
      "limits": "",
      "sourceUrl": "https://www.avant.com/personal-loans",
      "modeled": true
    },
    {
      "name": "Upgrade",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 99.9,
      "bestFit": "borrowers who want up to $50,000",
      "notes": "Loans up to $50,000; APR 7.74%-35.99%; origination fee 1.85%-9.99% deducted from proceeds (modeled at the maximum)",
      "limits": "",
      "sourceUrl": "https://www.upgrade.com/personal-loans/",
      "modeled": true
    },
    {
      "name": "Prosper",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 99.9,
      "bestFit": "borrowers who want $2,000-$50,000 with terms to six years",
      "notes": "Loans $2,000-$50,000; APR 8.99%-35.99%; terms two to six years; origination fee 1%-9.99% (modeled at the maximum)",
      "limits": "",
      "sourceUrl": "https://www.prosper.com/personal-loans",
      "modeled": true
    },
    {
      "name": "Best Egg",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 99.9,
      "bestFit": "borrowers who want $2,000-$50,000",
      "notes": "Loans $2,000-$50,000; APR 6.99%-35.99%; origination fee 0.99%-9.99% of the loan amount (modeled at the maximum)",
      "limits": "",
      "sourceUrl": "https://www.bestegg.com/personal-loans/",
      "modeled": true
    },
    {
      "name": "Upstart",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want $1,000-$75,000",
      "notes": "Loans $1,000-$75,000; APR 6.1%-35.99% on 5-year rates offered in September 2026; published example shows an 8.31% origination fee; no maximum fee published on the homepage",
      "limits": "",
      "sourceUrl": "https://www.upstart.com/",
      "modeled": false
    },
    {
      "name": "OneMain Financial",
      "planName": "Personal loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 100,
      "bestFit": "borrowers who want a branch network and secured options",
      "notes": "Loans $1,500-$35,000; APR 11.99%-35.99%; terms 24-60 months; origination fee flat $25-$500 or 1%-10% of the loan (modeled at 10%)",
      "limits": "",
      "sourceUrl": "https://www.onemainfinancial.com/personal-loans",
      "modeled": true
    }
  ],
  "scenarios": [
    {
      "name": "$5,000 loan",
      "seats": 1,
      "monthlyVolume": 5
    },
    {
      "name": "$10,000 loan",
      "seats": 1,
      "monthlyVolume": 10
    },
    {
      "name": "$20,000 loan",
      "seats": 1,
      "monthlyVolume": 20
    }
  ]
}

```
### `reports/alternatives-daily/2026-12-04/mindmap/research/sources/airwallex-vendors.json`
```
{
  "retrievedAt": "2026-12-04T00:00:00Z",
  "subject": "Airwallex",
  "officialUrl": "https://www.airwallex.com/",
  "vendors": [
    {
      "name": "Airwallex",
      "planName": "Explore",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 5,
      "bestFit": "businesses that convert and hold many currencies",
      "notes": "Explore $0 per user per month, up to 10 free Spend users, then $12 per active Spend user up to 250; conversion 0.5% above interbank rates for major currencies, 1% for all others; free batch transfers to 120+ countries; Grow plan $12 per user plus a platform fee based on team size",
      "limits": "",
      "sourceUrl": "https://www.airwallex.com/us/pricing",
      "modeled": true
    },
    {
      "name": "Wise Business",
      "planName": "Wise Business",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 2.3,
      "bestFit": "teams that want no subscription and per-transfer pricing",
      "notes": "No subscriptions or monthly fees; registration free; conversion fees from 0.23% and vary by currency; USD domestic wire receipt fixed $6.11; Wise Multi-Currency Card $9 one-time",
      "limits": "",
      "sourceUrl": "https://wise.com/us/pricing/",
      "modeled": true
    },
    {
      "name": "Payoneer",
      "planName": "Payoneer account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 12,
      "bestFit": "marketplace sellers and freelancers paid from abroad",
      "notes": "Receive from another Payoneer customer free; local-currency receiving account free, non-local 1% (minimum $1); card payers up to 3.99% + $0.49; withdrawals involving currency conversion 1.2%-4%; moving between balances 0.50%",
      "limits": "",
      "sourceUrl": "https://www.payoneer.com/pricing/",
      "modeled": true
    },
    {
      "name": "Mercury",
      "planName": "Mercury (Free)",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "US startups that want free banking with ACH and wires",
      "notes": "Banking essentials $0 per month; Plus $29.90 per month on annual billing; Pro $299 per month; free ACH, wires and real-time payments; pricing page publishes no currency-conversion rate",
      "limits": "",
      "sourceUrl": "https://mercury.com/pricing",
      "modeled": false
    },
    {
      "name": "PayPal Business",
      "planName": "Commercial transactions",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "businesses selling online that want checkout",
      "notes": "PayPal Checkout 3.49% plus a fixed fee for US domestic receipts; additional 1.50% on international commercial transactions; QR code transactions 2.29% plus fixed fee",
      "limits": "",
      "sourceUrl": "https://www.paypal.com/us/business/paypal-business-fees",
      "modeled": false
    },
    {
      "name": "Brex",
      "planName": "Essentials",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "startups that want cards an
```
