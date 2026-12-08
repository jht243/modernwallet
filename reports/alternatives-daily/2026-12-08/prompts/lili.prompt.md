# Approved Page Assignment: `/alternatives/lili/` (`lili`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Lili Alternatives: Business Banking Plans Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Lili for small business banking? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Mercury, Bluevine, Relay, Novo, nbkc and Axos Bank are Lili alternatives. Lili Core has a $0 monthly fee and Lili Smart, the plan with invoicing and accounting software, costs $35 a month, against $29.90 for Mercury Plus, $30 for Bluevine Plus and $30 for Relay Grow.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "lili alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"lili alternatives\" checked 2026-12-08."
- **Why New Page / Angle:** No existing site route covers /alternatives/lili/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "Mercury, Bluevine, Relay, Novo, nbkc and Axos Bank are Lili alternatives. Lili Core has a $0 monthly fee and Lili Smart, the plan with invoicing and accounting software, costs $35 a month, against $29.90 for Mercury Plus, $30 for Bluevine Plus and $30 for Relay Grow."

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
  - Operations Manager, Uber (2015): relaunched UberFamily, cut operational costs 50% and grew driver utilization 30% via SQL/A-B testing
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/lili/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/probate/fee-calculator",
    "title": "Probate Fee Calculator: What Probate Actually Costs by State",
    "placementInstruction": "Link and call out `/probate/fee-calculator` (Probate Fee Calculator: What Probate Actually Costs by State) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/interest-calculator",
    "title": "Auto Loan Interest Calculator: See What Your Car Loan Really Costs",
    "placementInstruction": "Link and call out `/auto-loan/interest-calculator` (Auto Loan Interest Calculator: See What Your Car Loan Really Costs) prominently near your top-half scenario table so readers can test their own numbers."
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
1. **Best Lili Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Mercury: Pricing, Caps, and Tradeoffs vs. Lili** — Verified Mercury tiers, hard limits, ideal fit, and where Lili still wins
3. **Bluevine: Pricing, Caps, and Tradeoffs vs. Lili** — Verified Bluevine tiers, hard limits, ideal fit, and where Lili still wins
4. **Relay: Pricing, Caps, and Tradeoffs vs. Lili** — Verified Relay tiers, hard limits, ideal fit, and where Lili still wins
5. **Novo: Pricing, Caps, and Tradeoffs vs. Lili** — Verified Novo tiers, hard limits, ideal fit, and where Lili still wins
6. **nbkc: Pricing, Caps, and Tradeoffs vs. Lili** — Verified nbkc tiers, hard limits, ideal fit, and where Lili still wins
7. **Axos Bank: Pricing, Caps, and Tradeoffs vs. Lili** — Verified Axos Bank tiers, hard limits, ideal fit, and where Lili still wins
8. **How to Choose a Lili Alternative** — Concrete buyer decision criteria and hidden overage traps
9. **When Lili Is Still the Better Fit** — Explicit counterexample and retention scenarios
10. **Who This Is Not For** — Clear scope boundaries
11. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/lili/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/lili/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/lili/",
  "readerQuestion": "What can I use instead of Lili for small business banking? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/approval-manifest.json",
      "sha256": "02cc1910799d0757912ea1d5790d81d85512176bcfe7f245280de6cfc8717960"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/chart-review.json",
      "sha256": "745fea5059364857e3ad872437eceb34c610d6d6e515274d20a235c05d6b012f"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Lili options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Lili, Mercury, Bluevine.",
  "finding": "Mercury, Bluevine, Relay, Novo, nbkc and Axos Bank are Lili alternatives. Lili Core has a $0 monthly fee and Lili Smart, the plan with invoicing and accounting software, costs $35 a month, against $29.90 for Mercury Plus, $30 for Bluevine Plus and $30 for Relay Grow.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-08.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Lili, Mercury, Bluevine shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "Lili is not the most expensive path: Lili Core is $0 a month, savings earn 2.25% APY on balances up to $500,000, a published rate that beats Bluevine's 1.3% Standard and Relay's 1.19% Starter, and Lili's $35 Smart plan costs $5.10 more than Mercury Plus but includes bookkeeping automation, unlimited invoices and bill management. Skip a switch if you only need free checking, since Lili Core, Mercury, Novo and nbkc all show $0 monthly fees.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/lili/cases.json",
    "sha256": "a7452507dcf8c5f2a276ee9d153353ada63723d55894863802c7fe394b7cb76b"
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
      "scope": "Verified public self-serve pricing across 4 of 7 compared options on 2026-12-08.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/lili/public-comparison-plan.json",
        "sha256": "00713c50376f92fb31736805227b1c24e3b78d1499f59313f3b64045fe4f4ac9"
      },
      "coveredItems": [
        "Lili",
        "Mercury",
        "Bluevine",
        "Relay"
      ],
      "excludedItems": {
        "Novo": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "nbkc": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Axos Bank": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Lili",
          "url": "https://lili.co/plans/",
          "checkedAt": "2026-12-08T16:44:33Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/lili-benchmark-vendors.json",
            "sha256": "1ee2d3dec33dfd665d42d43a9e1c0b0e7f859520f246eef6d4f090dc3a24100a"
          },
          "extractedFacts": "Lili (Lili Core): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Mercury",
          "url": "https://www.mercury.com/pricing",
          "checkedAt": "2026-12-08T16:44:33Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/lili-benchmark-vendors.json",
            "sha256": "1ee2d3dec33dfd665d42d43a9e1c0b0e7f859520f246eef6d4f090dc3a24100a"
          },
          "extractedFacts": "Mercury (Mercury free plan): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Bluevine",
          "url": "https://www.bluevine.com/business-checking",
          "checkedAt": "2026-12-08T16:44:33Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/lili-benchmark-vendors.json",
            "sha256": "1ee2d3dec33dfd665d42d43a9e1c0b0e7f859520f246eef6d4f090dc3a24100a"
          },
          "extractedFacts": "Bluevine (Standard): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Relay",
          "url": "https://www.relayfi.com/pricing",
          "checkedAt": "2026-12-08T16:44:33Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/lili-benchmark-vendors.json",
            "sha256": "1ee2d3dec33dfd665d42d43a9e1c0b0e7f859520f246eef6d4f090dc3a24100a"
          },
          "extractedFacts": "Relay (Starter): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/lili-benchmark-vendors.json",
      "sha256": "1ee2d3dec33dfd665d42d43a9e1c0b0e7f859520f246eef6d4f090dc3a24100a"
    },
    {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/lili/benchmark-inputs.json",
      "sha256": "6df3eb2823ed7439231e151bf510acdb6a1215871e3f059a35e5a17e10c2428a"
    },
    {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/lili/public-comparison-plan.json",
      "sha256": "00713c50376f92fb31736805227b1c24e3b78d1499f59313f3b64045fe4f4ac9"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-08/mindmap/evidence/lili/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/lili/model.py",
      "sha256": "2374390e469f2d915bfe8ec64e2eade5ae678245aa22f97fdc5f91c4d1416b64"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/lili/benchmark-inputs.json",
        "sha256": "6df3eb2823ed7439231e151bf510acdb6a1215871e3f059a35e5a17e10c2428a"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/lili/output.json",
      "sha256": "5373a777f0c9929964045a745887e3d4aacb0f72a3649ff1ee790e65c9d8535c"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Lili",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Lili",
    "Mercury"
  ],
  "scenarios": [
    {
      "scenario": "Checking only, $5,000 in savings",
      "lowestCostVendor": "Lili",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Lili": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Lili Core",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Mercury": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Mercury free plan",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Bluevine": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Standard",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Relay": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Starter",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        }
      }
    },
    {
      "scenario": "Invoicing and bookkeeping tools, $50,000 in savings",
      "lowestCostVendor": "Mercury",
      "lowestMonthlyUsd": 29.9,
      "quotes": {
        "Lili": {
          "monthlyUsd": 35.0,
          "annualUsd": 420.0,
          "plan": "Lili Core",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Mercury": {
          "monthlyUsd": 29.9,
          "annualUsd": 358.8,
          "plan": "Mercury free plan",
          "savingsVsSubjectMonthlyUsd": 5.1,
          "savingsVsSubjectAnnualUsd": 61.2
        },
        "Bluevine": {
          "monthlyUsd": 30.0,
          "annualUsd": 360.0,
          "plan": "Standard",
          "savingsVsSubjectMonthlyUsd": 5.0,
          "savingsVsSubjectAnnualUsd": 60.0
        },
        "Relay": {
          "monthlyUsd": 30.0,
          "annualUsd": 360.0,
          "plan": "Starter",
          "savingsVsSubjectMonthlyUsd": 5.0,
          "savingsVsSubjectAnnualUsd": 60.0
        }
      }
    },
    {
      "scenario": "Invoicing and bookkeeping tools, $250,000 in savings",
      "lowestCostVendor": "Mercury",
      "lowestMonthlyUsd": 29.9,
      "quotes": {
        "Lili": {
          "monthlyUsd": 35.0,
          "annualUsd": 420.0,
          "plan": "Lili Core",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Mercury": {
          "monthlyUsd": 29.9,
          "annualUsd": 358.8,
          "plan": "Mercury free plan",
          "savingsVsSubjectMonthlyUsd": 5.1,
          "savingsVsSubjectAnnualUsd": 61.2
        },
        "Bluevine": {
          "monthlyUsd": 30.0,
          "annualUsd": 360.0,
          "plan": "Standard",
          "savingsVsSubjectMonthlyUsd": 5.0,
          "savingsVsSubjectAnnualUsd": 60.0
        },
        "Relay": {
          "monthlyUsd": 30.0,
          "annualUsd": 360.0,
          "plan": "Starter",
          "savingsVsSubjectMonthlyUsd": 5.0,
          "savingsVsSubjectAnnualUsd": 60.0
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "Lili",
      "Mercury",
      "Bluevine",
      "Relay",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "Checking only, $5,000 in savings",
        "$0.00/mo",
        "$0.00/mo",
        "$0.00/mo",
        "$0.00/mo",
        "Lili ($0.00/mo)"
      ],
      [
        "Invoicing and bookkeeping tools, $50,000 in savings",
        "$35.00/mo",
        "$29.90/mo",
        "$30.00/mo",
        "$30.00/mo",
        "Mercury ($29.90/mo)"
      ],
      [
        "Invoicing and bookkeeping tools, $250,000 in savings",
        "$35.00/mo",
        "$29.90/mo",
        "$30.00/mo",
        "$30.00/mo",
        "Mercury ($29.90/mo)"
      ]
    ]
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-08/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-08

1. Target `/alternatives/better-mortgage/` — Better Mortgage Alternatives: Fees and Terms Compared: What can I use instead of Better Mortgage for a home loan? [verb-only — no PAA, no completions]
2. Target `/alternatives/firstrade/` — Firstrade Alternatives: Trading Fees Compared: What can I use instead of Firstrade for stock and options trading? [verb-only — no PAA, no completions]
3. Target `/alternatives/lili/` — Lili Alternatives: Business Banking Plans Compared: What can I use instead of Lili for small business banking? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-08/mindmap/research/sources/lili-vendors.json`
```
{
  "retrievedAt": "2026-12-08T00:00:00Z",
  "subject": "Lili",
  "officialUrl": "https://lili.co/",
  "vendors": [
    {
      "name": "Lili",
      "planName": "Lili Core",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "sole proprietors and LLCs who want $0 checking with an optional accounting plan",
      "notes": "Core $0 per month; Pro $15 per month ($9 per month for the first 3 months) with expense and tax management; Smart $35 per month ($21 per month for the first 3 months) with accounting software, unlimited invoices, bill management and tax savings; Premium $55 per month ($33 per month for the first 3 months) with a metal card and priority service; Pro, Smart and Premium include a 30-day free trial; savings APY is variable: 2.25% APY on balances up to and including $500,000 and 4.00% APY on balances over $500,000 up to $1,000,000 (as disclosed effective January 13, 2026), so savings interest is about $112.50 a year on $5,000, $1,125 on $50,000 and $5,625 on $250,000; FDIC insurance up to $3 million through a sweep network; BusinessBuild credit add-on $18 per month for 3 months then $30; international wires for legal entities only, fees apply; banking by Sunrise Banks, N.A., Member FDIC",
      "limits": "",
      "sourceUrl": "https://lili.co/plans/",
      "modeled": true,
      "requiredAddonMonthlyUsd": 35
    },
    {
      "name": "Mercury",
      "planName": "Mercury free plan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "startups and online businesses that want $0 monthly fees and software integrations",
      "notes": "Mercury plan $0 per month with no monthly fees, overdraft penalties or minimum balances; Plus $29.90 per month on annual pricing with recurring invoices and ACH debit invoicing at $1 per transaction; Pro $299 per month with a relationship manager; savings yield up to 4.36% as published; 1% fee on non-USD international wires; Mercury Books $35 per month and Mercury Payroll $100 per month plus $50 per person (waived until December 31, 2026)",
      "limits": "",
      "sourceUrl": "https://www.mercury.com/pricing",
      "modeled": true,
      "requiredAddonMonthlyUsd": 29.9
    },
    {
      "name": "Bluevine",
      "planName": "Standard",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "owners who want checking interest and free standard ACH",
      "notes": "Standard $0 per month with 1.3% APY up to $250,000 when you spend $500 a month on the debit card or receive $2,500 a month in customer payments; Plus $30 per month with 1.75% APY up to $250,000; Premier $95 per month with up to 3.3% APY on all balances; fees waivable under stated conditions; no overdraft fees; free standard ACH; FDIC insurance up to $3,000,000 through program banks; fees charged on outgoing wires and international payments; Plus plan fee is the add-on cost here",
      "limits": "",
      "sourceUrl": "https://www.bluevine.com/business-checking",
      "modeled": true,
      "requiredAddonMonthlyUsd": 30
    },
    {
      "name": "Relay",
      "planName": "Starter",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
```
### `reports/alternatives-daily/2026-12-08/mindmap/research/sources/lili-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-08T16:44:33Z",
  "route": "/alternatives/lili/",
  "subject": "Lili",
  "officialUrl": "https://lili.co/",
  "vendors": [
    {
      "name": "Lili",
      "planName": "Lili Core",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "sole proprietors and LLCs who want $0 checking with an optional accounting plan",
      "notes": "Core $0 per month; Pro $15 per month ($9 per month for the first 3 months) with expense and tax management; Smart $35 per month ($21 per month for the first 3 months) with accounting software, unlimited invoices, bill management and tax savings; Premium $55 per month ($33 per month for the first 3 months) with a metal card and priority service; Pro, Smart and Premium include a 30-day free trial; savings APY is variable: 2.25% APY on balances up to and including $500,000 and 4.00% APY on balances over $500,000 up to $1,000,000 (as disclosed effective January 13, 2026), so savings interest is about $112.50 a year on $5,000, $1,125 on $50,000 and $5,625 on $250,000; FDIC insurance up to $3 million through a sweep network; BusinessBuild credit add-on $18 per month for 3 months then $30; international wires for legal entities only, fees apply; banking by Sunrise Banks, N.A., Member FDIC",
      "limits": "",
      "sourceUrl": "https://lili.co/plans/",
      "modeled": true,
      "requiredAddonMonthlyUsd": 35
    },
    {
      "name": "Mercury",
      "planName": "Mercury free plan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "startups and online businesses that want $0 monthly fees and software integrations",
      "notes": "Mercury plan $0 per month with no monthly fees, overdraft penalties or minimum balances; Plus $29.90 per month on annual pricing with recurring invoices and ACH debit invoicing at $1 per transaction; Pro $299 per month with a relationship manager; savings yield up to 4.36% as published; 1% fee on non-USD international wires; Mercury Books $35 per month and Mercury Payroll $100 per month plus $50 per person (waived until December 31, 2026)",
      "limits": "",
      "sourceUrl": "https://www.mercury.com/pricing",
      "modeled": true,
      "requiredAddonMonthlyUsd": 29.9
    },
    {
      "name": "Bluevine",
      "planName": "Standard",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "owners who want checking interest and free standard ACH",
      "notes": "Standard $0 per month with 1.3% APY up to $250,000 when you spend $500 a month on the debit card or receive $2,500 a month in customer payments; Plus $30 per month with 1.75% APY up to $250,000; Premier $95 per month with up to 3.3% APY on all balances; fees waivable under stated conditions; no overdraft fees; free standard ACH; FDIC insurance up to $3,000,000 through program banks; fees charged on outgoing wires and international payments; Plus plan fee is the add-on cost here",
      "limits": "",
      "sourceUrl": "https://www.bluevine.com/business-checking",
      "modeled": true,
      "requiredAddonMonthlyUsd": 30
    },
    {
      "name": "Relay",
      "planName": "Starter",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "teams that want multiple checking accounts and spend controls",
      "notes": "Starter $0 per month with 1.19% APY on savings, 1% cash back on credit cards and 20 checking accounts; Grow $30 per month with 1.87% APY, 1.25% cash back, recurring invoices and bookkeeping automations; Scale $120 per month shown as $90 per month in a limited-time discount with 3.21% APY, 1.5% cash back, 50 checking accounts and no fee for same-day ACH; no minimum balance or overdraft fees; deposits up to $3,000,000 FDIC coverage via Thread Bank sweep",
      "limits": "",
      "sourceUrl": "https://www.relayfi.com/pricing",
      "modeled": true,
      "requiredAddonMonthlyUsd": 30
    },
    {
      "name": "Novo",
      "planName": "Novo no-fee business checking",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFi
```
