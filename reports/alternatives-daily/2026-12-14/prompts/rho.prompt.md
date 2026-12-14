# Approved Page Assignment: `/alternatives/rho/` (`rho`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Rho Alternatives 2026: Business Banking Fees Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Rho for business banking? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Mercury, Relay, Brex, Bluevine and Novo are Rho alternatives. Rho lists $0 subscription and $0 per user with a 1% foreign currency fee, against $29.90 a month for Mercury Plus, $30 for Relay Grow and $12 per user for Brex Premium.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "rho alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"rho alternatives\" checked 2026-12-14."
- **Why New Page / Angle:** No existing site route covers /alternatives/rho/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "Mercury, Relay, Brex, Bluevine and Novo are Rho alternatives. Rho lists $0 subscription and $0 per user with a 1% foreign currency fee, against $29.90 a month for Mercury Plus, $30 for Relay Grow and $12 per user for Brex Premium."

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
  - Founder & CEO, Layer3Labs (2020-2025): led 15 developers building AI/Web3 tools, marketplaces, and 17 games; grew B2C platform to 1.5M+ users with $0 marketing spend; advised Bowlero, NBCU, Jane Goodall Institute
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Former U.S. Army Captain (Military Intelligence, 35D, 2009-2020): Horn of Africa political/economic/threat intelligence; trained 50+ Ugandan and 20+ Tanzanian military officers for Somalia and DRC deployments
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/rho/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/auto-loan/car-affordability-calculator",
    "title": "Car Affordability Calculator: How Much Car Can I Afford?",
    "placementInstruction": "Link and call out `/auto-loan/car-affordability-calculator` (Car Affordability Calculator: How Much Car Can I Afford?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/estate-planning/prenup-cost-calculator",
    "title": "Prenup Cost Calculator: Attorney Fees by State",
    "placementInstruction": "Link and call out `/estate-planning/prenup-cost-calculator` (Prenup Cost Calculator: Attorney Fees by State) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "group-medical-practices",
    "publicDescription": "Over 7 small medical practices (independent doctor's offices, with over 10 years of experience working with doctors)",
    "relationship": "Unnamed client groups",
    "topic": "Medical practice operations, office optimization, patient intake, billing & healthcare policy impact",
    "workSummary": "Owner-supplied experience (2026-11-25): over 10 years working with doctors and over 7 small medical practices on internal office optimizations, front-desk and patient-intake workflows, eligibility and documentation bottlenecks, scheduling, billing coordination, and small-practice operations.",
    "possibleUses": "Operational, financial, and administrative commentary on how Medicaid/Medicare rules, work requirements, insurance verification, prior authorization, coverage churn, patient intake, and healthcare-finance policy changes affect small doctor's offices, staff workload, cash flow, and patients, plus practical preparation steps for both practices and patients.",
    "limits": "Keep all medical practices and doctors strictly anonymous (never invent clinic names, patient outcomes, or unstated dollar or percentage figures). Restrict commentary to operational, administrative, financial, and workflow impacts; never give clinical or medical advice or claim to have tested medical treatments, clinics, or drugs.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with over 7 small medical practices (independent doctor's offices, with over 10 years of experience working with doctors), we saw this exact workflow bottleneck around medical practice operations, office optimization, patient intake, billing & healthcare policy impact...\" or \"As we saw working with over 7 small medical practices (independent doctor's offices, with over 10 years of experience working with doctors), a tool like this fits best when...\"",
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
    "id": "example-035",
    "publicDescription": "A merchant-cash-advance investment business",
    "relationship": "Client projects",
    "topic": "Finance operations",
    "workSummary": "Accounting engine for merchant-cash-advance data: uploads, validation, journal entries and QuickBooks export. Signed project agreements and sign-off folders are present.",
    "possibleUses": "Keeping accounting calculations predictable; converting different vendors’ files into consistent QuickBooks entries, with checks and a record of each step.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A merchant-cash-advance investment business, we saw this exact workflow bottleneck around finance operations...\" or \"As we saw working with A merchant-cash-advance investment business, a tool like this fits best when...\"",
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
1. **Best Rho Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Mercury: Pricing, Caps, and Tradeoffs vs. Rho** — Verified Mercury tiers, hard limits, ideal fit, and where Rho still wins
3. **Relay: Pricing, Caps, and Tradeoffs vs. Rho** — Verified Relay tiers, hard limits, ideal fit, and where Rho still wins
4. **Brex: Pricing, Caps, and Tradeoffs vs. Rho** — Verified Brex tiers, hard limits, ideal fit, and where Rho still wins
5. **Bluevine: Pricing, Caps, and Tradeoffs vs. Rho** — Verified Bluevine tiers, hard limits, ideal fit, and where Rho still wins
6. **Novo: Pricing, Caps, and Tradeoffs vs. Rho** — Verified Novo tiers, hard limits, ideal fit, and where Rho still wins
7. **How to Choose a Rho Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When Rho Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/rho/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/rho/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "ec29dd233e518e633c48cfdd02fa0bf663ef12d81763c4c2b439cbca4fba6bc4"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/rho/",
  "readerQuestion": "What can I use instead of Rho for business banking? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/approval-manifest.json",
      "sha256": "33a3b834022b6088014c01c80e41880e94ad4d4871528de9e4ec8e1de96f6a53"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/chart-review.json",
      "sha256": "12b27995c940b23e270c4328ccd31d562ea46e12af62568594ca845c4dddf3c7"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Rho options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Published pricing pages list per-plan sticker rates in isolation without modeling seat scaling, volume overages, or add-on break-even thresholds across Rho and its top alternatives.",
  "finding": "Mercury, Relay, Brex, Bluevine and Novo are Rho alternatives. Rho lists $0 subscription and $0 per user with a 1% foreign currency fee, against $29.90 a month for Mercury Plus, $30 for Relay Grow and $12 per user for Brex Premium.",
  "conditions": "Applies to published self-serve USD/EUR rates converted at parity as of the verification date on annual billing unless noted.",
  "whatWouldChange": "A reduction in Rho add-on or overage pricing, or removal of free/starter tier allowances on competing platforms, would shift the break-even threshold.",
  "method": "Deterministic total-cost-of-ownership calculation across 3 standardized team/usage scenarios using published base fees, per-seat charges, included volume caps, overage blocks, and mandatory channel add-ons.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes negotiated enterprise discounts, implementation labor, and third-party telephony/LLM API pass-through usage outside published plan allowances.",
  "counterexample": "Walk away from Rho if you send large foreign payments every month, since 1% of $20,000 is $2,400 a year; skip Brex Premium when you only need the free tier.",
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-14/mindmap/evidence/rho/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/rho/model.py",
      "sha256": "e2a9f41da88780f613b09505298fb9dcc5acc7baa9fe1320d09b7f07ef00453f"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/rho-vendors.json",
        "sha256": "2acfad78c2918ff52c5f601e92c211d895bd2d36ed35f975b1a290e041fe483e"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/rho/output.json",
      "sha256": "7b48b341730a5763992c0a65f4f74a0a15429fce090f274961bb98792035c880"
    }
  },
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/rho/cases.json",
    "sha256": "1acf7e0eee907ccba3f012ccb5b1884985658e3be8cae4126071c6fb13e7fd09"
  },
  "caseDecisions": "Evaluated retrieved _approved-cases.json candidates; relied on deterministic vendor-rate scenario modeling and publisher catalog context without claiming unverified client outcomes.",
  "caseUses": [],
  "comparisons": [
    {
      "kind": "public-data",
      "status": "used",
      "basis": "modeled",
      "reason": "Multi-vendor published pricing tiers and usage caps directly govern switching TCO.",
      "scope": "Published self-serve tiers across 6 compared vendors as of 2026-12-14.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-14/mindmap/evidence/rho/comparison-plan.json",
        "sha256": "9dbe007ea7883da7ce61274486171e1d7a29032bb8e939c47d78fd6f90e5e5aa"
      },
      "coveredItems": [
        "Rho",
        "Mercury",
        "Relay",
        "Brex",
        "Bluevine",
        "Novo"
      ],
      "excludedItems": {},
      "sources": [
        {
          "item": "Rho",
          "url": "https://www.rho.co/pricing",
          "checkedAt": "2026-12-14T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/rho-vendors.json",
            "sha256": "2acfad78c2918ff52c5f601e92c211d895bd2d36ed35f975b1a290e041fe483e"
          },
          "extractedFacts": "Rho (Rho Business Banking): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: teams wanting no platform or per-user fees. Features/Notes: $0 subscription, $0 per user; 1% foreign currency fee; $15 optional SWIFT."
        },
        {
          "item": "Mercury",
          "url": "https://mercury.com/pricing",
          "checkedAt": "2026-12-14T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/rho-vendors.json",
            "sha256": "2acfad78c2918ff52c5f601e92c211d895bd2d36ed35f975b1a290e041fe483e"
          },
          "extractedFacts": "Mercury (Mercury Plus): base=$29.9/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: startups wanting a free base account. Features/Notes: $0 base; Plus $29.90/mo; Pro $299/mo."
        },
        {
          "item": "Relay",
          "url": "https://relayfi.com/pricing",
          "checkedAt": "2026-12-14T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/rho-vendors.json",
            "sha256": "2acfad78c2918ff52c5f601e92c211d895bd2d36ed35f975b1a290e041fe483e"
          },
          "extractedFacts": "Relay (Relay Grow): base=$30/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: small businesses choosing by savings rate. Features/Notes: Starter $0, Grow $30, Scale $90."
        },
        {
          "item": "Brex",
          "url": "https://www.brex.com/pricing",
          "checkedAt": "2026-12-14T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/rho-vendors.json",
            "sha256": "2acfad78c2918ff52c5f601e92c211d895bd2d36ed35f975b1a290e041fe483e"
          },
          "extractedFacts": "Brex (Brex Premium): base=$0/mo, perSeat=$12/mo, includedVolume=0.0001. Best fit: companies centered on corporate cards. Features/Notes: Essentials $0/user; Premium $12/user."
        },
        {
          "item": "Bluevine",
          "url": "https://www.bluevine.com/business-checking",
          "checkedAt": "2026-12-14T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/rho-vendors.json",
            "sha256": "2acfad78c2918ff52c5f601e92c211d895bd2d36ed35f975b1a290e041fe483e"
          },
          "extractedFacts": "Bluevine (Bluevine Business Checking): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: small businesses wanting interest on checking. Features/Notes: No monthly fees; up to 3.3% APY on upgraded plans."
        },
        {
          "item": "Novo",
          "url": "https://www.novo.co/",
          "checkedAt": "2026-12-14T00:00:00Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/rho-vendors.json",
            "sha256": "2acfad78c2918ff52c5f601e92c211d895bd2d36ed35f975b1a290e041fe483e"
          },
          "extractedFacts": "Novo (Novo Business Checking): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001. Best fit: freelancers wanting no-fee checking. Features/Notes: No monthly fees, no minimums."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-14/mindmap/research/sources/rho-vendors.json",
      "sha256": "2acfad78c2918ff52c5f601e92c211d895bd2d36ed35f975b1a290e041fe483e"
    }
  ]
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "subject": "Rho",
  "scenarioCount": 3,
  "scenarios": [
    {
      "scenario": "5 users on base plans, domestic only",
      "seats": 5,
      "monthlyVolume": 0,
      "requiresAddon": false,
      "lowestCostVendor": "Rho",
      "lowestMonthlyUsd": 0.0,
      "lowestAnnualUsd": 0.0,
      "quotes": {
        "Rho": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "unitOverageUsd": 0.01,
          "plan": "Rho Business Banking",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Mercury": {
          "monthlyUsd": 29.9,
          "annualUsd": 358.8,
          "unitOverageUsd": 0.0,
          "plan": "Mercury Plus",
          "savingsVsSubjectMonthlyUsd": -29.9,
          "savingsVsSubjectAnnualUsd": -358.8
        },
        "Relay": {
          "monthlyUsd": 30.0,
          "annualUsd": 360.0,
          "unitOverageUsd": 0.0,
          "plan": "Relay Grow",
          "savingsVsSubjectMonthlyUsd": -30.0,
          "savingsVsSubjectAnnualUsd": -360.0
        },
        "Brex": {
          "monthlyUsd": 60.0,
          "annualUsd": 720.0,
          "unitOverageUsd": 0.0,
          "plan": "Brex Premium",
          "savingsVsSubjectMonthlyUsd": -60.0,
          "savingsVsSubjectAnnualUsd": -720.0
        },
        "Bluevine": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "unitOverageUsd": 0.0,
          "plan": "Bluevine Business Checking",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Novo": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "unitOverageUsd": 0.0,
          "plan": "Novo Business Checking",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        }
      }
    },
    {
      "scenario": "10 users on first paid tier",
      "seats": 10,
      "monthlyVolume": 0,
      "requiresAddon": false,
      "lowestCostVendor": "Rho",
      "lowestMonthlyUsd": 0.0,
      "lowestAnnualUsd": 0.0,
      "quotes": {
        "Rho": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "unitOverageUsd": 0.01,
          "plan": "Rho Business Banking",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Mercury": {
          "monthlyUsd": 29.9,
          "annualUsd": 358.8,
          "unitOverageUsd": 0.0,
          "plan": "Mercury Plus",
          "savingsVsSubjectMonthlyUsd": -29.9,
          "savingsVsSubjectAnnualUsd": -358.8
        },
        "Relay": {
          "monthlyUsd": 30.0,
          "annualUsd": 360.0,
          "unitOverageUsd": 0.0,
          "plan": "Relay Grow",
          "savingsVsSubjectMonthlyUsd": -30.0,
          "savingsVsSubjectAnnualUsd": -360.0
        },
        "Brex": {
          "monthlyUsd": 120.0,
          "annualUsd": 1440.0,
          "unitOverageUsd": 0.0,
          "plan": "Brex Premium",
          "savingsVsSubjectMonthlyUsd": -120.0,
          "savingsVsSubjectAnnualUsd": -1440.0
        },
        "Bluevine": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "unitOverageUsd": 0.0,
          "plan": "Bluevine Business Checking",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Novo": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "unitOverageUsd": 0.0,
          "plan": "Novo Business Checking",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        }
      }
    },
    {
      "scenario": "$20,000 a month in foreign currency",
      "seats": 10,
      "monthlyVolume": 20000,
      "requiresAddon": false,
      "lowestCostVendor": "Bluevine",
      "lowestMonthlyUsd": 0.0,
      "lowestAnnualUsd": 0.0,
      "quotes": {
        "Rho": {
          "monthlyUsd": 200.0,
          "annualUsd": 2400.0,
          "unitOverageUsd": 0.01,
          "plan": "Rho Business Banking",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Mercury": {
          "monthlyUsd": 29.9,
          "annualUsd": 358.8,
          "unitOverageUsd": 0.0,
          "plan": "Mercury Plus",
          "savingsVsSubjectMonthlyUsd": 170.1,
          "savingsVsSubjectAnnualUsd": 2041.2
        },
        "Relay": {
          "monthlyUsd": 30.0,
          "annualUsd": 360.0,
          "unitOverageUsd": 0.0,
          "plan": "Relay Grow",
          "savingsVsSubjectMonthlyUsd": 170.0,
          "savingsVsSubjectAnnualUsd": 2040.0
        },
        "Brex": {
          "monthlyUsd": 120.0,
          "annualUsd": 1440.0,
          "unitOverageUsd": 0.0,
          "plan": "Brex Premium",
          "savingsVsSubjectMonthlyUsd": 80.0,
          "savingsVsSubjectAnnualUsd": 960.0
        },
        "Bluevine": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "unitOverageUsd": 0.0,
          "plan": "Bluevine Business Checking",
          "savingsVsSubjectMonthlyUsd": 200.0,
          "savingsVsSubjectAnnualUsd": 2400.0
        },
        "Novo": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "unitOverageUsd": 0.0,
          "plan": "Novo Business Checking",
          "savingsVsSubjectMonthlyUsd": 200.0,
          "savingsVsSubjectAnnualUsd": 2400.0
        }
      }
    }
  ]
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
### `reports/alternatives-daily/2026-12-14/mindmap/research/sources/rho-vendors.json`
```
{
  "retrievedAt": "2026-12-14T00:00:00Z",
  "subject": "Rho",
  "officialUrl": "https://www.rho.co/pricing",
  "vendors": [
    {
      "name": "Rho",
      "planName": "Rho Business Banking",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.01,
      "bestFit": "teams wanting no platform or per-user fees",
      "notes": "$0 subscription, $0 per user; 1% foreign currency fee; $15 optional SWIFT",
      "limits": "",
      "sourceUrl": "https://www.rho.co/pricing",
      "modeled": true
    },
    {
      "name": "Mercury",
      "planName": "Mercury Plus",
      "baseMonthlyUsd": 29.9,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "startups wanting a free base account",
      "notes": "$0 base; Plus $29.90/mo; Pro $299/mo",
      "limits": "",
      "sourceUrl": "https://mercury.com/pricing",
      "modeled": true
    },
    {
      "name": "Relay",
      "planName": "Relay Grow",
      "baseMonthlyUsd": 30,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "small businesses choosing by savings rate",
      "notes": "Starter $0, Grow $30, Scale $90",
      "limits": "",
      "sourceUrl": "https://relayfi.com/pricing",
      "modeled": true
    },
    {
      "name": "Brex",
      "planName": "Brex Premium",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 12,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "companies centered on corporate cards",
      "notes": "Essentials $0/user; Premium $12/user",
      "limits": "",
      "sourceUrl": "https://www.brex.com/pricing",
      "modeled": true
    },
    {
      "name": "Bluevine",
      "planName": "Bluevine Business Checking",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "small businesses wanting interest on checking",
      "notes": "No monthly fees; up to 3.3% APY on upgraded plans",
      "limits": "",
      "sourceUrl": "https://www.bluevine.com/business-checking",
      "modeled": true
    },
    {
      "name": "Novo",
      "planName": "Novo Business Checking",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "freelancers wanting no-fee checking",
      "notes": "No monthly fees, no minimums",
      "limits": "",
      "sourceUrl": "https://www.novo.co/",
      "modeled": true
    }
  ],
  "scenarios": [
    {
      "name": "5 users on base plans, domestic only",
      "seats": 5,
      "monthlyVolume": 0
    },
    {
      "name": "10 users on first paid tier",
      "seats": 10,
      "monthlyVolume": 0
    },
    {
      "name": "$20,000 a month in foreign currency",
      "seats": 10,
      "monthlyVolume": 20000
    }
  ],
  "notes": []
}

```
