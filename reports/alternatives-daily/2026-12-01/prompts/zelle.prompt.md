# Approved Page Assignment: `/alternatives/zelle/` (`zelle`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Zelle Alternatives 2026: Fees and Transfer Limits Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Zelle to send money to someone? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Venmo, PayPal, Cash App, Apple Cash and a bank ACH transfer are five Zelle alternatives. Zelle lists no fee to send or receive, while Venmo, PayPal and Apple Cash charge 1.75%, 1.75% and 1.7% to move money to a bank account instantly, which is $3.50, $3.50 and $3.40 on a $200 payment.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "zelle alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"zelle alternatives\" checked 2026-12-01."
- **Why New Page / Angle:** No existing Layer3Labs route covers /alternatives/zelle/; verified deduplication against data/comparisons*.ts and sitemap.
- **Intent-Based Our Takeaway:** "Venmo, PayPal, Cash App, Apple Cash and a bank ACH transfer are five Zelle alternatives. Zelle lists no fee to send or receive, while Venmo, PayPal and Apple Cash charge 1.75%, 1.75% and 1.7% to move money to a bank account instantly, which is $3.50, $3.50 and $3.40 on a $200 payment."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/zelle/" --note "<fresh 2-sentence quote>"`.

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
    "id": "app-is_it_safe_travel",
    "publicDescription": "Is It Safe To Travel?",
    "relationship": "Owned apps",
    "topic": "Travel advisories",
    "workSummary": "Destination-safety tool using government advisory information.",
    "possibleUses": "Reusable implementation experience in app interfaces, tool integration and the specific calculation or workflow.",
    "limits": "Local files establish a project, not current app-store approval, distribution or measured user outcomes. Inspect the current implementation before using claims from old prototype READMEs.",
    "suggestedFraming": "Natural compliant framing: \"Building and operating Is It Safe To Travel? (travel advisories), we ran into the same tradeoff...\"",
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
    "assumptions": "Published 2.9% transaction/channel fee + $0.30 fixed per-order fee modeled across $45, $120, and $250 AOV at 25% vs. 55% gross product margin.",
    "scenarios": [
      {
        "orderValueUsd": 45.0,
        "feeUsd": 1.6,
        "netMarginAfterFeeAt25PctGrossUsd": 9.65,
        "shareOf25PctGrossMarginConsumedPct": 14.2,
        "netMarginAfterFeeAt55PctGrossUsd": 23.15
      },
      {
        "orderValueUsd": 120.0,
        "feeUsd": 3.78,
        "netMarginAfterFeeAt25PctGrossUsd": 26.22,
        "shareOf25PctGrossMarginConsumedPct": 12.6,
        "netMarginAfterFeeAt55PctGrossUsd": 62.22
      },
      {
        "orderValueUsd": 250.0,
        "feeUsd": 7.55,
        "netMarginAfterFeeAt25PctGrossUsd": 54.95,
        "shareOf25PctGrossMarginConsumedPct": 12.1,
        "netMarginAfterFeeAt55PctGrossUsd": 129.95
      }
    ]
  }
]
```

## Approved Section Outline
1. **Best Zelle Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Venmo: Pricing, Caps, and Tradeoffs vs. Zelle** — Verified Venmo tiers, hard limits, ideal fit, and where Zelle still wins
3. **PayPal: Pricing, Caps, and Tradeoffs vs. Zelle** — Verified PayPal tiers, hard limits, ideal fit, and where Zelle still wins
4. **Apple Cash: Pricing, Caps, and Tradeoffs vs. Zelle** — Verified Apple Cash tiers, hard limits, ideal fit, and where Zelle still wins
5. **Ally Bank: Pricing, Caps, and Tradeoffs vs. Zelle** — Verified Ally Bank tiers, hard limits, ideal fit, and where Zelle still wins
6. **Cash App: Pricing, Caps, and Tradeoffs vs. Zelle** — Verified Cash App tiers, hard limits, ideal fit, and where Zelle still wins
7. **How to Choose a Zelle Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When Zelle Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/zelle/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader Layer3Labs pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/zelle/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader Layer3Labs pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/zelle/",
  "readerQuestion": "What can I use instead of Zelle to send money to someone? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/approval-manifest.json",
      "sha256": "db4ebea34b83c2bb453dc5f7baeb2dba953080f23ae8ba7ccb53e2d87ed97b3d"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/chart-review.json",
      "sha256": "041325e3623f77130fe2c32094bf73b9cb6e4c533b0a6bc4dfb139337d0eff05"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Zelle options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Zelle, Venmo, PayPal.",
  "finding": "Venmo, PayPal, Cash App, Apple Cash and a bank ACH transfer are five Zelle alternatives. Zelle lists no fee to send or receive, while Venmo, PayPal and Apple Cash charge 1.75%, 1.75% and 1.7% to move money to a bank account instantly, which is $3.50, $3.50 and $3.40 on a $200 payment.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-01.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Zelle, Venmo, PayPal shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "Zelle's fee advantage disappears when you can wait. Venmo and Apple Cash move money to a bank account for $0 on the standard option, which takes 1 to 3 business days, and PayPal lists no fee for a standard transfer to a linked bank account. The instant fee also stops growing at $25, reached at $1,428.58 of 1.75% (Venmo and PayPal) and $1,470.59 of 1.7% (Apple Cash), so a very large instant cash-out costs the same $25 on every one of them. Zelle's help center says its payments cannot be reversed once the recipient is enrolled, and both people need a U.S. bank account.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/zelle/cases.json",
    "sha256": "4470e8d68e78413894c06a8bb9d3b56c06c80c92f8445cb5b5af1fbe4dc2ba67"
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
      "scope": "Verified public self-serve pricing across 5 of 6 compared options on 2026-12-01.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/zelle/public-comparison-plan.json",
        "sha256": "384829bdea351993c14bfa046e05bc445fccf02ea0a2e0b524a8d4d49cff4d37"
      },
      "coveredItems": [
        "Zelle",
        "Venmo",
        "PayPal",
        "Apple Cash",
        "Ally Bank"
      ],
      "excludedItems": {
        "Cash App": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Zelle",
          "url": "https://www.zellepay.com/faq",
          "checkedAt": "2026-12-01T16:44:29Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/zelle-benchmark-vendors.json",
            "sha256": "f00d936752d48251096417ccacfd412d63c428fc192ff1efac23ae2aa52082a8"
          },
          "extractedFacts": "Zelle (Bank-linked Zelle): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Venmo",
          "url": "https://venmo.com/about/fees/",
          "checkedAt": "2026-12-01T16:44:29Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/zelle-benchmark-vendors.json",
            "sha256": "f00d936752d48251096417ccacfd412d63c428fc192ff1efac23ae2aa52082a8"
          },
          "extractedFacts": "Venmo (Venmo balance, bank or debit funded): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "PayPal",
          "url": "https://www.paypal.com/us/digital-wallet/paypal-consumer-fees",
          "checkedAt": "2026-12-01T16:44:29Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/zelle-benchmark-vendors.json",
            "sha256": "f00d936752d48251096417ccacfd412d63c428fc192ff1efac23ae2aa52082a8"
          },
          "extractedFacts": "PayPal (Friends and family, balance or bank funded): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Apple Cash",
          "url": "https://support.apple.com/en-us/120401",
          "checkedAt": "2026-12-01T16:44:29Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/zelle-benchmark-vendors.json",
            "sha256": "f00d936752d48251096417ccacfd412d63c428fc192ff1efac23ae2aa52082a8"
          },
          "extractedFacts": "Apple Cash (Apple Cash): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Ally Bank",
          "url": "https://www.ally.com/help/bank/transfers/",
          "checkedAt": "2026-12-01T16:44:29Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/zelle-benchmark-vendors.json",
            "sha256": "f00d936752d48251096417ccacfd412d63c428fc192ff1efac23ae2aa52082a8"
          },
          "extractedFacts": "Ally Bank (External ACH transfer): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/research/sources/zelle-benchmark-vendors.json",
      "sha256": "f00d936752d48251096417ccacfd412d63c428fc192ff1efac23ae2aa52082a8"
    },
    {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/zelle/benchmark-inputs.json",
      "sha256": "93d4961057083746c5ffeee62867853d1986de1d444d9c7d0eb6518ff51bf9c9"
    },
    {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/zelle/public-comparison-plan.json",
      "sha256": "384829bdea351993c14bfa046e05bc445fccf02ea0a2e0b524a8d4d49cff4d37"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-01/mindmap/evidence/zelle/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/zelle/model.py",
      "sha256": "50bd924bdfe27e8faf9886f85df998a50ecae7c9e4d8e0379ad3de1298f25199"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/zelle/benchmark-inputs.json",
        "sha256": "93d4961057083746c5ffeee62867853d1986de1d444d9c7d0eb6518ff51bf9c9"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-01/mindmap/evidence/zelle/output.json",
      "sha256": "5537e1c6c883ff65dfc076c58b0574dd7b44563f59265fa9b2310eb39079aa51"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Zelle",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Zelle"
  ],
  "scenarios": [
    {
      "scenario": "Occasional: 2 instant cash-outs of $200 a month",
      "lowestCostVendor": "Zelle",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Zelle": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Bank-linked Zelle",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Venmo": {
          "monthlyUsd": 7.0,
          "annualUsd": 84.0,
          "plan": "Venmo balance, bank or debit funded",
          "savingsVsSubjectMonthlyUsd": -7.0,
          "savingsVsSubjectAnnualUsd": -84.0
        },
        "PayPal": {
          "monthlyUsd": 7.0,
          "annualUsd": 84.0,
          "plan": "Friends and family, balance or bank funded",
          "savingsVsSubjectMonthlyUsd": -7.0,
          "savingsVsSubjectAnnualUsd": -84.0
        },
        "Apple Cash": {
          "monthlyUsd": 6.8,
          "annualUsd": 81.6,
          "plan": "Apple Cash",
          "savingsVsSubjectMonthlyUsd": -6.8,
          "savingsVsSubjectAnnualUsd": -81.6
        },
        "Ally Bank": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "External ACH transfer",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        }
      }
    },
    {
      "scenario": "Regular: 8 instant cash-outs of $200 a month",
      "lowestCostVendor": "Zelle",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Zelle": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Bank-linked Zelle",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Venmo": {
          "monthlyUsd": 28.0,
          "annualUsd": 336.0,
          "plan": "Venmo balance, bank or debit funded",
          "savingsVsSubjectMonthlyUsd": -28.0,
          "savingsVsSubjectAnnualUsd": -336.0
        },
        "PayPal": {
          "monthlyUsd": 28.0,
          "annualUsd": 336.0,
          "plan": "Friends and family, balance or bank funded",
          "savingsVsSubjectMonthlyUsd": -28.0,
          "savingsVsSubjectAnnualUsd": -336.0
        },
        "Apple Cash": {
          "monthlyUsd": 27.2,
          "annualUsd": 326.4,
          "plan": "Apple Cash",
          "savingsVsSubjectMonthlyUsd": -27.2,
          "savingsVsSubjectAnnualUsd": -326.4
        },
        "Ally Bank": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "External ACH transfer",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        }
      }
    },
    {
      "scenario": "Heavy: 20 instant cash-outs of $200 a month",
      "lowestCostVendor": "Zelle",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Zelle": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Bank-linked Zelle",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Venmo": {
          "monthlyUsd": 70.0,
          "annualUsd": 840.0,
          "plan": "Venmo balance, bank or debit funded",
          "savingsVsSubjectMonthlyUsd": -70.0,
          "savingsVsSubjectAnnualUsd": -840.0
        },
        "PayPal": {
          "monthlyUsd": 70.0,
          "annualUsd": 840.0,
          "plan": "Friends and family, balance or bank funded",
          "savingsVsSubjectMonthlyUsd": -70.0,
          "savingsVsSubjectAnnualUsd": -840.0
        },
        "Apple Cash": {
          "monthlyUsd": 68.0,
          "annualUsd": 816.0,
          "plan": "Apple Cash",
          "savingsVsSubjectMonthlyUsd": -68.0,
          "savingsVsSubjectAnnualUsd": -816.0
        },
        "Ally Bank": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "External ACH transfer",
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
      "Zelle",
      "Venmo",
      "PayPal",
      "Apple Cash",
      "Ally Bank",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "Occasional: 2 instant cash-outs of $200 a month",
        "$0.00/mo",
        "$7.00/mo",
        "$7.00/mo",
        "$6.80/mo",
        "$0.00/mo",
        "Zelle ($0.00/mo)"
      ],
      [
        "Regular: 8 instant cash-outs of $200 a month",
        "$0.00/mo",
        "$28.00/mo",
        "$28.00/mo",
        "$27.20/mo",
        "$0.00/mo",
        "Zelle ($0.00/mo)"
      ],
      [
        "Heavy: 20 instant cash-outs of $200 a month",
        "$0.00/mo",
        "$70.00/mo",
        "$70.00/mo",
        "$68.00/mo",
        "$0.00/mo",
        "Zelle ($0.00/mo)"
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
### `reports/alternatives-daily/2026-12-01/mindmap/research/sources/zelle-vendors.json`
```
{
  "retrievedAt": "2026-12-01T00:00:00Z",
  "subject": "Zelle",
  "officialUrl": "https://www.zellepay.com/",
  "vendors": [
    {
      "name": "Zelle",
      "planName": "Bank-linked Zelle",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want money in a bank account in minutes",
      "notes": "No fee from Zelle to send or receive; 99.40% of linked consumer accounts charge no fee (Q1 2026 survey of banks); money typically available in minutes for enrolled recipients; payments cannot be reversed; both parties need U.S. bank accounts",
      "limits": "",
      "sourceUrl": "https://www.zellepay.com/faq",
      "modeled": true
    },
    {
      "name": "Venmo",
      "planName": "Venmo balance, bank or debit funded",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 3.5,
      "bestFit": "social payments",
      "notes": "No fee to send from balance, bank or debit card; 3.00% to send with a credit card; standard transfer to bank $0 in 1 to 3 business days; Instant Transfer 1.75% (minimum $0.25, maximum $25)",
      "limits": "",
      "sourceUrl": "https://venmo.com/about/fees/",
      "modeled": true
    },
    {
      "name": "PayPal",
      "planName": "Friends and family, balance or bank funded",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 3.5,
      "bestFit": "people who need a wider checkout network",
      "notes": "No fee to send from PayPal balance or bank account; 2.90% + $0.30 to send with a credit or debit card; no fee to receive; instant transfer 1.75% (minimum $0.25, maximum $25); standard transfer to linked bank free",
      "limits": "",
      "sourceUrl": "https://www.paypal.com/us/digital-wallet/paypal-consumer-fees",
      "modeled": true
    },
    {
      "name": "Apple Cash",
      "planName": "Apple Cash",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 3.4,
      "bestFit": "iPhone users",
      "notes": "No fee to send, receive or request; Instant Transfer to debit card 1.7% (minimum $0.25, maximum $25); transfer to bank account free in 1 to 3 business days; $10,000 per message and $10,000 in 7 days for sending",
      "limits": "",
      "sourceUrl": "https://support.apple.com/en-us/120401",
      "modeled": true
    },
    {
      "name": "Ally Bank",
      "planName": "External ACH transfer",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "scheduled bank-to-bank transfers",
      "notes": "Transfers between Ally accounts and accounts at other institutions are free; $20 fee per outgoing domestic wire; standard (not instant) timing",
      "limits": "",
      "sourceUrl": "https://www.ally.com/help/bank/transfers/",
      "modeled": true
    },
    {
      "name": "Cash App",
      "planName": "Cash App",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "app-based payments",
      "notes": "Send money for free (homepage); no monthly fees; instant deposit fee not read fr
```
### `reports/alternatives-daily/2026-12-01/mindmap/research/sources/zelle-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-01T16:44:29Z",
  "route": "/alternatives/zelle/",
  "subject": "Zelle",
  "officialUrl": "https://www.zellepay.com/",
  "vendors": [
    {
      "name": "Zelle",
      "planName": "Bank-linked Zelle",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want money in a bank account in minutes",
      "notes": "No fee from Zelle to send or receive; 99.40% of linked consumer accounts charge no fee (Q1 2026 survey of banks); money typically available in minutes for enrolled recipients; payments cannot be reversed; both parties need U.S. bank accounts",
      "limits": "",
      "sourceUrl": "https://www.zellepay.com/faq",
      "modeled": true
    },
    {
      "name": "Venmo",
      "planName": "Venmo balance, bank or debit funded",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 3.5,
      "bestFit": "social payments",
      "notes": "No fee to send from balance, bank or debit card; 3.00% to send with a credit card; standard transfer to bank $0 in 1 to 3 business days; Instant Transfer 1.75% (minimum $0.25, maximum $25)",
      "limits": "",
      "sourceUrl": "https://venmo.com/about/fees/",
      "modeled": true
    },
    {
      "name": "PayPal",
      "planName": "Friends and family, balance or bank funded",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 3.5,
      "bestFit": "people who need a wider checkout network",
      "notes": "No fee to send from PayPal balance or bank account; 2.90% + $0.30 to send with a credit or debit card; no fee to receive; instant transfer 1.75% (minimum $0.25, maximum $25); standard transfer to linked bank free",
      "limits": "",
      "sourceUrl": "https://www.paypal.com/us/digital-wallet/paypal-consumer-fees",
      "modeled": true
    },
    {
      "name": "Apple Cash",
      "planName": "Apple Cash",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 3.4,
      "bestFit": "iPhone users",
      "notes": "No fee to send, receive or request; Instant Transfer to debit card 1.7% (minimum $0.25, maximum $25); transfer to bank account free in 1 to 3 business days; $10,000 per message and $10,000 in 7 days for sending",
      "limits": "",
      "sourceUrl": "https://support.apple.com/en-us/120401",
      "modeled": true
    },
    {
      "name": "Ally Bank",
      "planName": "External ACH transfer",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "scheduled bank-to-bank transfers",
      "notes": "Transfers between Ally accounts and accounts at other institutions are free; $20 fee per outgoing domestic wire; standard (not instant) timing",
      "limits": "",
      "sourceUrl": "https://www.ally.com/help/bank/transfers/",
      "modeled": true
    },
    {
      "name": "Cash App",
      "planName": "Cash App",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "app-based payments",
      "notes": "Send money for free (homepage); no monthly fees; instant deposit fee not read from an official page",
      "limits": "",
      "sourceUrl": "https://cash.app/",
      "modeled": false
    }
  ],
  "scenarios": [
    {
      "name": "Occasional: 2 instant cash-outs of $200 a month",
      "seats": 1,
      "monthlyVolume": 2
    },
    {
      "name": "Regular: 8 instant cash-outs of $200 a month",
      "seats": 1,
      "monthlyVolume": 8
    },
    {
      "name": "Heavy: 20 instant cash-outs of $200 a month",
      "seats": 1,
      "monthlyVolume": 20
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
