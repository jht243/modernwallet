# Approved Page Assignment: `/alternatives/melio/` (`melio`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Melio Alternatives 2026: Fees and Plans Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Melio to pay business bills? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** BILL, Ramp, Mercury, Brex and Airwallex are Melio alternatives. Melio's Free plan includes 5 ACH payments a month and charges $0.50 for each one after, so 60 payments cost $27.50 a month, against $84.40 on BILL Essentials ($49 per user plus $0.59 per ACH) and $0 in bill pay fees at Mercury and Ramp.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "melio alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"melio alternatives\" checked 2026-12-07."
- **Why New Page / Angle:** No existing site route covers /alternatives/melio/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "BILL, Ramp, Mercury, Brex and Airwallex are Melio alternatives. Melio's Free plan includes 5 ACH payments a month and charges $0.50 for each one after, so 60 payments cost $27.50 a month, against $84.40 on BILL Essentials ($49 per user plus $0.59 per ACH) and $0 in bill pay fees at Mercury and Ramp."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/melio/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/estate-planning/prenup-cost-calculator",
    "title": "Prenup Cost Calculator: Attorney Fees by State",
    "placementInstruction": "Link and call out `/estate-planning/prenup-cost-calculator` (Prenup Cost Calculator: Attorney Fees by State) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/freelance-rate/day-rate-calculator",
    "title": "Day Rate Calculator: What to Charge Per Day",
    "placementInstruction": "Link and call out `/freelance-rate/day-rate-calculator` (Day Rate Calculator: What to Charge Per Day) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-047",
    "publicDescription": "A CRM consultancy building its own AI writing system",
    "relationship": "Client projects",
    "topic": "CRM & branded AI writing",
    "workSummary": "A writing system using the business’s existing articles to produce drafts in its own style, with a local search-quality checker.",
    "possibleUses": "Using a business’s past articles to draft in its own style, with repeatable content checks.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A CRM consultancy building its own AI writing system, we saw this exact workflow bottleneck around crm & branded ai writing...\" or \"As we saw working with A CRM consultancy building its own AI writing system, a tool like this fits best when...\"",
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
    "introMonthlyUsd": 10.0,
    "renewalMonthlyUsd": 100.0,
    "year1TotalUsd": 120.0,
    "years2And3RenewalTotalUsd": 2400.0,
    "thirtySixMonthTotalTcoUsd": 2520.0,
    "renewalStepUpDollarDeltaOver36MonthsUsd": 2160.0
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
1. **Best Melio Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **BILL: Pricing, Caps, and Tradeoffs vs. Melio** — Verified BILL tiers, hard limits, ideal fit, and where Melio still wins
3. **Ramp: Pricing, Caps, and Tradeoffs vs. Melio** — Verified Ramp tiers, hard limits, ideal fit, and where Melio still wins
4. **Mercury: Pricing, Caps, and Tradeoffs vs. Melio** — Verified Mercury tiers, hard limits, ideal fit, and where Melio still wins
5. **Brex: Pricing, Caps, and Tradeoffs vs. Melio** — Verified Brex tiers, hard limits, ideal fit, and where Melio still wins
6. **Airwallex: Pricing, Caps, and Tradeoffs vs. Melio** — Verified Airwallex tiers, hard limits, ideal fit, and where Melio still wins
7. **How to Choose a Melio Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When Melio Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/melio/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/melio/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/melio/",
  "readerQuestion": "What can I use instead of Melio to pay business bills? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/approval-manifest.json",
      "sha256": "1fe21c64263874c9342c733a88ff4bb18e965f53fe8332176ed7d7e945a99e66"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/chart-review.json",
      "sha256": "7fd5f898ceb22f7bd17d9689aef1c01575e4e3a418fe940b6c263ffe8165da64"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Melio options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Melio, BILL, Ramp.",
  "finding": "BILL, Ramp, Mercury, Brex and Airwallex are Melio alternatives. Melio's Free plan includes 5 ACH payments a month and charges $0.50 for each one after, so 60 payments cost $27.50 a month, against $84.40 on BILL Essentials ($49 per user plus $0.59 per ACH) and $0 in bill pay fees at Mercury and Ramp.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-07.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Melio, BILL, Ramp shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "Melio is not the cheapest option at every volume: its $80 Unlimited plan only beats the Free plan above 165 ACH payments a month, a card-funded payment costs 2.9% at both Melio and BILL ($290 on $10,000), and Mercury and Ramp charge $0 for ACH bill pay but run it through their own accounts.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/melio/cases.json",
    "sha256": "8137c8dbd60a1a9ab32f9db85ad524da9cfb609e44eb97ac341ef844a1c52a9c"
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
      "scope": "Verified public self-serve pricing across 4 of 6 compared options on 2026-12-07.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/melio/public-comparison-plan.json",
        "sha256": "82826d888be1669dfd1d39f8ebf027c77adbcf620b722332576194ba2c756404"
      },
      "coveredItems": [
        "Melio",
        "BILL",
        "Ramp",
        "Mercury"
      ],
      "excludedItems": {
        "Brex": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Airwallex": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Melio",
          "url": "https://melio.com/pricing/",
          "checkedAt": "2026-12-07T16:52:51Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-07/mindmap/research/sources/melio-benchmark-vendors.json",
            "sha256": "fa8731a8a90d6268ea9a93e113248b098ba983f59c1986fca02cc551e59e28d9"
          },
          "extractedFacts": "Melio (Free plan): base=$0/mo, perSeat=$0/mo, includedVolume=5."
        },
        {
          "item": "BILL",
          "url": "https://www.bill.com/pricing",
          "checkedAt": "2026-12-07T16:52:51Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-07/mindmap/research/sources/melio-benchmark-vendors.json",
            "sha256": "fa8731a8a90d6268ea9a93e113248b098ba983f59c1986fca02cc551e59e28d9"
          },
          "extractedFacts": "BILL (Essentials): base=$0/mo, perSeat=$49/mo, includedVolume=0.0001."
        },
        {
          "item": "Ramp",
          "url": "https://ramp.com/pricing",
          "checkedAt": "2026-12-07T16:52:51Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-07/mindmap/research/sources/melio-benchmark-vendors.json",
            "sha256": "fa8731a8a90d6268ea9a93e113248b098ba983f59c1986fca02cc551e59e28d9"
          },
          "extractedFacts": "Ramp (Free): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Mercury",
          "url": "https://mercury.com/pricing",
          "checkedAt": "2026-12-07T16:52:51Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-07/mindmap/research/sources/melio-benchmark-vendors.json",
            "sha256": "fa8731a8a90d6268ea9a93e113248b098ba983f59c1986fca02cc551e59e28d9"
          },
          "extractedFacts": "Mercury (Mercury free plan): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/research/sources/melio-benchmark-vendors.json",
      "sha256": "fa8731a8a90d6268ea9a93e113248b098ba983f59c1986fca02cc551e59e28d9"
    },
    {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/melio/benchmark-inputs.json",
      "sha256": "e5ccbec2e5170a4927f8a3bf703108555985953ccc241dbaf6c2db9354c2fe3c"
    },
    {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/melio/public-comparison-plan.json",
      "sha256": "82826d888be1669dfd1d39f8ebf027c77adbcf620b722332576194ba2c756404"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-07/mindmap/evidence/melio/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/melio/model.py",
      "sha256": "0c39190b3bff03e3594d3f1bfdf4cd9a1c5e689a918aa5fce9b1430dd572156e"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/melio/benchmark-inputs.json",
        "sha256": "e5ccbec2e5170a4927f8a3bf703108555985953ccc241dbaf6c2db9354c2fe3c"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-07/mindmap/evidence/melio/output.json",
      "sha256": "44e5d00d255c495eeea872b20883272241e5309a96549b39e5d652ccbfcb9a3a"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Melio",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Ramp"
  ],
  "scenarios": [
    {
      "scenario": "20 ACH payments a month, 1 user",
      "lowestCostVendor": "Ramp",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Melio": {
          "monthlyUsd": 7.5,
          "annualUsd": 90.0,
          "plan": "Free plan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "BILL": {
          "monthlyUsd": 60.8,
          "annualUsd": 729.6,
          "plan": "Essentials",
          "savingsVsSubjectMonthlyUsd": -53.3,
          "savingsVsSubjectAnnualUsd": -639.6
        },
        "Ramp": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Free",
          "savingsVsSubjectMonthlyUsd": 7.5,
          "savingsVsSubjectAnnualUsd": 90.0
        },
        "Mercury": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Mercury free plan",
          "savingsVsSubjectMonthlyUsd": 7.5,
          "savingsVsSubjectAnnualUsd": 90.0
        }
      }
    },
    {
      "scenario": "60 ACH payments a month, 1 user",
      "lowestCostVendor": "Ramp",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Melio": {
          "monthlyUsd": 27.5,
          "annualUsd": 330.0,
          "plan": "Free plan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "BILL": {
          "monthlyUsd": 84.4,
          "annualUsd": 1012.8,
          "plan": "Essentials",
          "savingsVsSubjectMonthlyUsd": -56.9,
          "savingsVsSubjectAnnualUsd": -682.8
        },
        "Ramp": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Free",
          "savingsVsSubjectMonthlyUsd": 27.5,
          "savingsVsSubjectAnnualUsd": 330.0
        },
        "Mercury": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Mercury free plan",
          "savingsVsSubjectMonthlyUsd": 27.5,
          "savingsVsSubjectAnnualUsd": 330.0
        }
      }
    },
    {
      "scenario": "150 ACH payments a month, 1 user",
      "lowestCostVendor": "Ramp",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Melio": {
          "monthlyUsd": 72.5,
          "annualUsd": 870.0,
          "plan": "Free plan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "BILL": {
          "monthlyUsd": 137.5,
          "annualUsd": 1650.0,
          "plan": "Essentials",
          "savingsVsSubjectMonthlyUsd": -65.0,
          "savingsVsSubjectAnnualUsd": -780.0
        },
        "Ramp": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Free",
          "savingsVsSubjectMonthlyUsd": 72.5,
          "savingsVsSubjectAnnualUsd": 870.0
        },
        "Mercury": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Mercury free plan",
          "savingsVsSubjectMonthlyUsd": 72.5,
          "savingsVsSubjectAnnualUsd": 870.0
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "Melio",
      "BILL",
      "Ramp",
      "Mercury",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "20 ACH payments a month, 1 user",
        "$7.50/mo",
        "$60.80/mo",
        "$0.00/mo",
        "$0.00/mo",
        "Ramp ($0.00/mo)"
      ],
      [
        "60 ACH payments a month, 1 user",
        "$27.50/mo",
        "$84.40/mo",
        "$0.00/mo",
        "$0.00/mo",
        "Ramp ($0.00/mo)"
      ],
      [
        "150 ACH payments a month, 1 user",
        "$72.50/mo",
        "$137.50/mo",
        "$0.00/mo",
        "$0.00/mo",
        "Ramp ($0.00/mo)"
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
### `reports/alternatives-daily/2026-12-07/mindmap/research/sources/melio-vendors.json`
```
{
  "retrievedAt": "2026-12-07T00:00:00Z",
  "subject": "Melio",
  "officialUrl": "https://melio.com/",
  "vendors": [
    {
      "name": "Melio",
      "planName": "Free plan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 5,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.5,
      "bestFit": "owners who want to pay vendors from an existing bank account without moving it",
      "notes": "Free plan $0 per month, one user, 5 free ACH payments a month then $0.50 per ACH; Core $25/month ($20 billed annually) with 20 free ACH and $10/month per additional user; Boost $55/month ($44 annual) with 50 free ACH and $10 per extra user; Unlimited $80/month ($64 annual) with unlimited ACH and unlimited users; paid plans show $0 for the first 90 days; card payments 2.9%; check $1.50; fast check $20; overnight check $50; wire $10; instant bank transfer and same-day ACH 1% ($75 max); international ACH $20 flat; free ACH invoicing and AR; Free plan monthly cost at 20, 60 and 150 ACH payments: $7.50, $27.50, $72.50; Core at 60 payments for one user: $45; Unlimited $80 beats the Free plan above 165 ACH payments a month; a $10,000 card-funded payment costs $290 at 2.9%",
      "limits": "",
      "sourceUrl": "https://melio.com/pricing/",
      "modeled": true
    },
    {
      "name": "BILL",
      "planName": "Essentials",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 49,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.59,
      "bestFit": "teams that want accounts payable software with 2-way accounting sync on higher plans",
      "notes": "Essentials $49 per user per month, Team $65 per user per month, Corporate $89 per user per month; Enterprise by quote; ACH $0.59, mailed check $1.99, instant payment 1.0% ($9.99 min, $100 max), pay faster ACH $11.99, card payments 2.9%, international USD wire $19.99; free plan covers corporate cards and expense tracking, not bill pay; Essentials monthly cost at 20, 60 and 150 ACH payments for one user: $60.80, $84.40, $137.50; a $10,000 card-funded payment costs $290 at 2.9%",
      "limits": "",
      "sourceUrl": "https://www.bill.com/pricing",
      "modeled": true
    },
    {
      "name": "Ramp",
      "planName": "Free",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "businesses that will also run corporate cards and spend management on one platform",
      "notes": "Free plan $0 per month per user with accounts payable (ACH, card, check, wire), approval workflows and unlimited cards; free wires and same-day ACH via Bill Pay; Plus $15 per user per month (20% off billed annually) plus a platform fee based on team size; Enterprise by quote",
      "limits": "",
      "sourceUrl": "https://ramp.com/pricing",
      "modeled": true
    },
    {
      "name": "Mercury",
      "planName": "Mercury free plan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "owners who also want a business bank account with bill pay included",
      "notes": "Mercury plan $0 per month with unlimited bill payments, free ACH, wires, real-time payments and checks in USD; Plus $29.90 per month with annual pricing (15% off); Mercury Books $35/month and Mercury Payroll $100/month plus $50 per person, both waived until
```
### `reports/alternatives-daily/2026-12-07/mindmap/research/sources/melio-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-07T16:52:51Z",
  "route": "/alternatives/melio/",
  "subject": "Melio",
  "officialUrl": "https://melio.com/",
  "vendors": [
    {
      "name": "Melio",
      "planName": "Free plan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 5,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.5,
      "bestFit": "owners who want to pay vendors from an existing bank account without moving it",
      "notes": "Free plan $0 per month, one user, 5 free ACH payments a month then $0.50 per ACH; Core $25/month ($20 billed annually) with 20 free ACH and $10/month per additional user; Boost $55/month ($44 annual) with 50 free ACH and $10 per extra user; Unlimited $80/month ($64 annual) with unlimited ACH and unlimited users; paid plans show $0 for the first 90 days; card payments 2.9%; check $1.50; fast check $20; overnight check $50; wire $10; instant bank transfer and same-day ACH 1% ($75 max); international ACH $20 flat; free ACH invoicing and AR; Free plan monthly cost at 20, 60 and 150 ACH payments: $7.50, $27.50, $72.50; Core at 60 payments for one user: $45; Unlimited $80 beats the Free plan above 165 ACH payments a month; a $10,000 card-funded payment costs $290 at 2.9%",
      "limits": "",
      "sourceUrl": "https://melio.com/pricing/",
      "modeled": true
    },
    {
      "name": "BILL",
      "planName": "Essentials",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 49,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.59,
      "bestFit": "teams that want accounts payable software with 2-way accounting sync on higher plans",
      "notes": "Essentials $49 per user per month, Team $65 per user per month, Corporate $89 per user per month; Enterprise by quote; ACH $0.59, mailed check $1.99, instant payment 1.0% ($9.99 min, $100 max), pay faster ACH $11.99, card payments 2.9%, international USD wire $19.99; free plan covers corporate cards and expense tracking, not bill pay; Essentials monthly cost at 20, 60 and 150 ACH payments for one user: $60.80, $84.40, $137.50; a $10,000 card-funded payment costs $290 at 2.9%",
      "limits": "",
      "sourceUrl": "https://www.bill.com/pricing",
      "modeled": true
    },
    {
      "name": "Ramp",
      "planName": "Free",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "businesses that will also run corporate cards and spend management on one platform",
      "notes": "Free plan $0 per month per user with accounts payable (ACH, card, check, wire), approval workflows and unlimited cards; free wires and same-day ACH via Bill Pay; Plus $15 per user per month (20% off billed annually) plus a platform fee based on team size; Enterprise by quote",
      "limits": "",
      "sourceUrl": "https://ramp.com/pricing",
      "modeled": true
    },
    {
      "name": "Mercury",
      "planName": "Mercury free plan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "owners who also want a business bank account with bill pay included",
      "notes": "Mercury plan $0 per month with unlimited bill payments, free ACH, wires, real-time payments and checks in USD; Plus $29.90 per month with annual pricing (15% off); Mercury Books $35/month and Mercury Payroll $100/month plus $50 per person, both waived until Dec 31, 2026",
      "limits": "",
      "sourceUrl": "https://mercury.com/pricing",
      "modeled": true
    },
    {
      "name": "Brex",
      "planName": "Essentials",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "startups that want cards, travel and bill pay under one platform",
      "notes": "Essentials $0 per user per month including bill pay, reimbursements, global card acceptance, one local card program, local currency wires, accounting integrations and travel booking (free on Essentials), up to two entities; Premium adds multiple customizable expense policies, dynamic expense review chains and multi-entity support; Premium $12 per user per month; Enterprise by quote; per-payment bill pay fees not listed on the pricing page",
      "limits": "",
      "sourceUrl": "https://www.brex.com/pricing",
      "modeled": false
   
```
### `reports/alternatives-daily/2026-12-07/mindmap/research/sources/axos-bank-vendors.json`
```
{
  "retrievedAt": "2026-12-07T00:00:00Z",
  "subject": "Axos Bank",
  "officialUrl": "https://www.axosbank.com/",
  "vendors": [
    {
      "name": "Axos Bank",
      "planName": "Axos Checking and Axos ONE",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "savers who want a no-fee checking account plus a high-rate savings account at one bank",
      "notes": "Axos Checking: no monthly maintenance, minimum balance, opening or overdraft fees; 1.00% APY in a statement cycle with direct deposits of at least $1 (base 0.00%); unlimited domestic ATM fee reimbursements; 95,000+ ATMs. Axos ONE bundle: checking 0.51% and savings 4.21% boosted APY on the first $249,999.99 (3.50% above) when monthly direct deposits and average daily checking balance are each at least $1,500, or $5,000 each; savings base up to 1.00%; new customers can add a 0.79% promotional increase for 5.00% on the first $49,999.99 of savings. APYs accurate as of 12/7/2026 and variable. Annual interest at 4.21% savings: $5,000 earns $210.50, $25,000 earns $1,052.50, $100,000 earns $4,210. At 1.00% checking: $50, $250, $1,000",
      "limits": "",
      "sourceUrl": "https://www.axosbank.com/Personal/Checking",
      "modeled": false
    },
    {
      "name": "Capital One 360 Checking",
      "planName": "360 Checking",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want a no-fee account with 70,000+ fee-free ATMs and in-person cafes",
      "notes": "No monthly fees, no minimums, no overdraft fees; no-fee Overdraft option; 70,000+ fee-free Capital One, MoneyPass and Allpoint ATMs; interest is tiered by balance ($0-$9,999.99, $10,000-$24,999.99, $25,000-$49,999.99, $50,000-$99,999.99, $100,000+); rate figures not readable on the page",
      "limits": "",
      "sourceUrl": "https://www.capitalone.com/bank/checking-accounts/online-checking-account/",
      "modeled": false
    },
    {
      "name": "SoFi",
      "planName": "SoFi Checking and Savings",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who will route direct deposit to one app for checking and savings",
      "notes": "No account, service or maintenance fees on SoFi Checking and Savings; fees on outgoing wires, Instant Transfers and global remittances; savings 3.30% APY with Eligible Direct Deposit (as of 10/20/2026); new members can earn up to 4.40% APY with a limited-time 1.10% boost; Qualifying Deposits of $5,000 every 31 days also qualify for the boost; annual interest at 3.30%: $5,000 earns $165, $25,000 earns $825, $100,000 earns $3,300",
      "limits": "",
      "sourceUrl": "https://www.sofi.com/banking/",
      "modeled": false
    },
    {
      "name": "Charles Schwab Bank",
      "planName": "Investor Checking",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "investors who already hold or want a Schwab One brokerage account",
      "notes": "No monthly service fees; no overdraft fees; no foreign transaction fees; unlimited ATM fee rebates for cash withdrawals worldwide; Investor Checking is offered only as a linked account w
```
