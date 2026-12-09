# Approved Page Assignment: `/alternatives/marcus-by-goldman-sachs/` (`marcus-by-goldman-sachs`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Marcus Alternatives: Savings Rates and Fees Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Marcus by Goldman Sachs for a high-yield savings account? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Wealthfront Cash, SoFi, Ally, Barclays, Capital One 360 Performance Savings and American Express High Yield Savings are Marcus alternatives. Marcus publishes 3.50% APY with no fees and no minimum deposit as of December 9, 2026, against a 3.55% base APY at Wealthfront Cash, 3.30% at SoFi and 3.20% at Ally, which is $875, $887.50, $825 and $800 a year on $25,000.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "marcus alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"marcus alternatives\" checked 2026-12-09."
- **Why New Page / Angle:** No existing site route covers /alternatives/marcus-by-goldman-sachs/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "Wealthfront Cash, SoFi, Ally, Barclays, Capital One 360 Performance Savings and American Express High Yield Savings are Marcus alternatives. Marcus publishes 3.50% APY with no fees and no minimum deposit as of December 9, 2026, against a 3.55% base APY at Wealthfront Cash, 3.30% at SoFi and 3.20% at Ally, which is $875, $887.50, $825 and $800 a year on $25,000."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/marcus-by-goldman-sachs/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/investing/high-yield-savings-calculator",
    "title": "High Yield Savings Calculator",
    "placementInstruction": "Link and call out `/investing/high-yield-savings-calculator` (High Yield Savings Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/budget/50-30-20-budget-calculator",
    "title": "50/30/20 Budget Calculator",
    "placementInstruction": "Link and call out `/budget/50-30-20-budget-calculator` (50/30/20 Budget Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/estate-planning/prenup-cost-calculator",
    "title": "Prenup Cost Calculator: Attorney Fees by State",
    "placementInstruction": "Link and call out `/estate-planning/prenup-cost-calculator` (Prenup Cost Calculator: Attorney Fees by State) prominently near your top-half scenario table so readers can test their own numbers."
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
1. **Best Marcus by Goldman Sachs Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Wealthfront Cash: Pricing, Caps, and Tradeoffs vs. Marcus by Goldman Sachs** — Verified Wealthfront Cash tiers, hard limits, ideal fit, and where Marcus by Goldman Sachs still wins
3. **SoFi: Pricing, Caps, and Tradeoffs vs. Marcus by Goldman Sachs** — Verified SoFi tiers, hard limits, ideal fit, and where Marcus by Goldman Sachs still wins
4. **Ally: Pricing, Caps, and Tradeoffs vs. Marcus by Goldman Sachs** — Verified Ally tiers, hard limits, ideal fit, and where Marcus by Goldman Sachs still wins
5. **Barclays: Pricing, Caps, and Tradeoffs vs. Marcus by Goldman Sachs** — Verified Barclays tiers, hard limits, ideal fit, and where Marcus by Goldman Sachs still wins
6. **Capital One: Pricing, Caps, and Tradeoffs vs. Marcus by Goldman Sachs** — Verified Capital One tiers, hard limits, ideal fit, and where Marcus by Goldman Sachs still wins
7. **American Express: Pricing, Caps, and Tradeoffs vs. Marcus by Goldman Sachs** — Verified American Express tiers, hard limits, ideal fit, and where Marcus by Goldman Sachs still wins
8. **How to Choose a Marcus by Goldman Sachs Alternative** — Concrete buyer decision criteria and hidden overage traps
9. **When Marcus by Goldman Sachs Is Still the Better Fit** — Explicit counterexample and retention scenarios
10. **Who This Is Not For** — Clear scope boundaries
11. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/marcus-by-goldman-sachs/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/marcus-by-goldman-sachs/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/marcus-by-goldman-sachs/",
  "readerQuestion": "What can I use instead of Marcus by Goldman Sachs for a high-yield savings account? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-09/mindmap/approval-manifest.json",
      "sha256": "195d3ab6d133673df91bb1ff79f0f96b82031b5e167d3ca5971cac20d55b27f4"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-09/mindmap/chart-review.json",
      "sha256": "7645deecdbdb571b7751b05f45bb915a4798644c6b9497e1e2f0247b1cacfe5e"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Marcus by Goldman Sachs options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Marcus by Goldman Sachs, Wealthfront Cash, SoFi.",
  "finding": "Wealthfront Cash, SoFi, Ally, Barclays, Capital One 360 Performance Savings and American Express High Yield Savings are Marcus alternatives. Marcus publishes 3.50% APY with no fees and no minimum deposit as of December 9, 2026, against a 3.55% base APY at Wealthfront Cash, 3.30% at SoFi and 3.20% at Ally, which is $875, $887.50, $825 and $800 a year on $25,000.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-09.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Marcus by Goldman Sachs, Wealthfront Cash, SoFi shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "Marcus is not the highest published rate: Wealthfront Cash's 3.55% base APY earns $12.50 more a year on $25,000 and $50 more on $100,000, and SoFi's boosted 4.40% APY applies to new members with eligible direct deposit or $5,000 in qualifying deposits for up to six months. Skip a switch when the gap is that small, since Marcus has no fees, no minimum deposit and same-day transfers of $100,000 or less, and all of these rates are variable and can change at any time.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-09/mindmap/evidence/marcus-by-goldman-sachs/cases.json",
    "sha256": "6330b00a3eaa716fc5beffa5be3f1ab2a58a1732c1236901353cce79d9aba97d"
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
      "scope": "Verified public self-serve pricing across 4 of 7 compared options on 2026-12-09.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-09/mindmap/evidence/marcus-by-goldman-sachs/public-comparison-plan.json",
        "sha256": "b850f7d366fe1cff7aa55b265896caf182acd6ee53322f0f2db98e2dcbef92b8"
      },
      "coveredItems": [
        "Marcus by Goldman Sachs",
        "Wealthfront Cash",
        "SoFi",
        "Ally"
      ],
      "excludedItems": {
        "Barclays": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Capital One": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "American Express": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Marcus by Goldman Sachs",
          "url": "https://www.marcus.com/us/en/savings/high-yield-savings",
          "checkedAt": "2026-12-09T16:43:29Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-09/mindmap/research/sources/marcus-by-goldman-sachs-benchmark-vendors.json",
            "sha256": "c48e41aead11e24a79f34f95ff1b56a39a607efb7c35fe12c4b5a5c3c483117a"
          },
          "extractedFacts": "Marcus by Goldman Sachs (Online Savings Account): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Wealthfront Cash",
          "url": "https://www.wealthfront.com/cash",
          "checkedAt": "2026-12-09T16:43:29Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-09/mindmap/research/sources/marcus-by-goldman-sachs-benchmark-vendors.json",
            "sha256": "c48e41aead11e24a79f34f95ff1b56a39a607efb7c35fe12c4b5a5c3c483117a"
          },
          "extractedFacts": "Wealthfront Cash (Cash Account): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "SoFi",
          "url": "https://www.sofi.com/banking/savings-account/",
          "checkedAt": "2026-12-09T16:43:29Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-09/mindmap/research/sources/marcus-by-goldman-sachs-benchmark-vendors.json",
            "sha256": "c48e41aead11e24a79f34f95ff1b56a39a607efb7c35fe12c4b5a5c3c483117a"
          },
          "extractedFacts": "SoFi (SoFi Savings): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Ally",
          "url": "https://www.ally.com/bank/online-savings-account/",
          "checkedAt": "2026-12-09T16:43:29Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-09/mindmap/research/sources/marcus-by-goldman-sachs-benchmark-vendors.json",
            "sha256": "c48e41aead11e24a79f34f95ff1b56a39a607efb7c35fe12c4b5a5c3c483117a"
          },
          "extractedFacts": "Ally (Ally Savings Account): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-09/mindmap/research/sources/marcus-by-goldman-sachs-benchmark-vendors.json",
      "sha256": "c48e41aead11e24a79f34f95ff1b56a39a607efb7c35fe12c4b5a5c3c483117a"
    },
    {
      "path": "reports/alternatives-daily/2026-12-09/mindmap/evidence/marcus-by-goldman-sachs/benchmark-inputs.json",
      "sha256": "8138e9aca8f10851232018acee07dbef70cbde7e6d1065876ed76bff9785e26f"
    },
    {
      "path": "reports/alternatives-daily/2026-12-09/mindmap/evidence/marcus-by-goldman-sachs/public-comparison-plan.json",
      "sha256": "b850f7d366fe1cff7aa55b265896caf182acd6ee53322f0f2db98e2dcbef92b8"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-09/mindmap/evidence/marcus-by-goldman-sachs/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-09/mindmap/evidence/marcus-by-goldman-sachs/model.py",
      "sha256": "09964d4ee632d1eb867d1c522522c3b05a50bf7426c58e8a9e7a37409939948d"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-09/mindmap/evidence/marcus-by-goldman-sachs/benchmark-inputs.json",
        "sha256": "8138e9aca8f10851232018acee07dbef70cbde7e6d1065876ed76bff9785e26f"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-09/mindmap/evidence/marcus-by-goldman-sachs/output.json",
      "sha256": "9d3241bca0decc53b0c6766d0d1d116f4fc1fe148e085d232c272753314da2b6"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Marcus by Goldman Sachs",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Wealthfront Cash"
  ],
  "scenarios": [
    {
      "scenario": "$5,000 savings balance for a year",
      "lowestCostVendor": "Wealthfront Cash",
      "lowestMonthlyUsd": -14.79,
      "quotes": {
        "Marcus by Goldman Sachs": {
          "monthlyUsd": -14.58,
          "annualUsd": -174.96,
          "plan": "Online Savings Account",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Wealthfront Cash": {
          "monthlyUsd": -14.79,
          "annualUsd": -177.48,
          "plan": "Cash Account",
          "savingsVsSubjectMonthlyUsd": 0.21,
          "savingsVsSubjectAnnualUsd": 2.52
        },
        "SoFi": {
          "monthlyUsd": -13.75,
          "annualUsd": -165.0,
          "plan": "SoFi Savings",
          "savingsVsSubjectMonthlyUsd": -0.83,
          "savingsVsSubjectAnnualUsd": -9.96
        },
        "Ally": {
          "monthlyUsd": -13.33,
          "annualUsd": -159.96,
          "plan": "Ally Savings Account",
          "savingsVsSubjectMonthlyUsd": -1.25,
          "savingsVsSubjectAnnualUsd": -15.0
        }
      }
    },
    {
      "scenario": "$25,000 savings balance for a year",
      "lowestCostVendor": "Wealthfront Cash",
      "lowestMonthlyUsd": -73.96,
      "quotes": {
        "Marcus by Goldman Sachs": {
          "monthlyUsd": -72.92,
          "annualUsd": -875.04,
          "plan": "Online Savings Account",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Wealthfront Cash": {
          "monthlyUsd": -73.96,
          "annualUsd": -887.52,
          "plan": "Cash Account",
          "savingsVsSubjectMonthlyUsd": 1.04,
          "savingsVsSubjectAnnualUsd": 12.48
        },
        "SoFi": {
          "monthlyUsd": -68.75,
          "annualUsd": -825.0,
          "plan": "SoFi Savings",
          "savingsVsSubjectMonthlyUsd": -4.17,
          "savingsVsSubjectAnnualUsd": -50.04
        },
        "Ally": {
          "monthlyUsd": -66.67,
          "annualUsd": -800.04,
          "plan": "Ally Savings Account",
          "savingsVsSubjectMonthlyUsd": -6.25,
          "savingsVsSubjectAnnualUsd": -75.0
        }
      }
    },
    {
      "scenario": "$100,000 savings balance for a year",
      "lowestCostVendor": "Wealthfront Cash",
      "lowestMonthlyUsd": -295.83,
      "quotes": {
        "Marcus by Goldman Sachs": {
          "monthlyUsd": -291.67,
          "annualUsd": -3500.04,
          "plan": "Online Savings Account",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Wealthfront Cash": {
          "monthlyUsd": -295.83,
          "annualUsd": -3549.96,
          "plan": "Cash Account",
          "savingsVsSubjectMonthlyUsd": 4.16,
          "savingsVsSubjectAnnualUsd": 49.92
        },
        "SoFi": {
          "monthlyUsd": -275.0,
          "annualUsd": -3300.0,
          "plan": "SoFi Savings",
          "savingsVsSubjectMonthlyUsd": -16.67,
          "savingsVsSubjectAnnualUsd": -200.04
        },
        "Ally": {
          "monthlyUsd": -266.67,
          "annualUsd": -3200.04,
          "plan": "Ally Savings Account",
          "savingsVsSubjectMonthlyUsd": -25.0,
          "savingsVsSubjectAnnualUsd": -300.0
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "Marcus by Goldman Sachs",
      "Wealthfront Cash",
      "SoFi",
      "Ally",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "$5,000 savings balance for a year",
        "$-14.58/mo",
        "$-14.79/mo",
        "$-13.75/mo",
        "$-13.33/mo",
        "Wealthfront Cash ($-14.79/mo)"
      ],
      [
        "$25,000 savings balance for a year",
        "$-72.92/mo",
        "$-73.96/mo",
        "$-68.75/mo",
        "$-66.67/mo",
        "Wealthfront Cash ($-73.96/mo)"
      ],
      [
        "$100,000 savings balance for a year",
        "$-291.67/mo",
        "$-295.83/mo",
        "$-275.00/mo",
        "$-266.67/mo",
        "Wealthfront Cash ($-295.83/mo)"
      ]
    ]
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-09/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-09

1. Target `/alternatives/marcus-by-goldman-sachs/` — Marcus Alternatives: Savings Rates and Fees Compared: What can I use instead of Marcus by Goldman Sachs for a high-yield savings account? [verb-only — no PAA, no completions]
2. Target `/alternatives/moomoo/` — Moomoo Alternatives: Trading Fees and Rates Compared: What can I use instead of Moomoo for stock and options trading? [verb-only — no PAA, no completions]
3. Target `/alternatives/patriot-software/` — Patriot Software Alternatives: Payroll Prices Compared: What can I use instead of Patriot Software for small business payroll? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-09/mindmap/research/sources/marcus-by-goldman-sachs-vendors.json`
```
{
  "retrievedAt": "2026-12-09T00:00:00Z",
  "subject": "Marcus by Goldman Sachs",
  "officialUrl": "https://www.marcus.com/us/en/savings/high-yield-savings",
  "vendors": [
    {
      "name": "Marcus by Goldman Sachs",
      "planName": "Online Savings Account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.002916666666666667,
      "bestFit": "savers who want a no-fee account with same-day transfers",
      "notes": "3.50% APY as of December 9, 2026, variable and subject to change; no fees and no minimum deposit; same-day transfers of $100,000 or less to and from other banks; maximum balance limits apply; refer-a-friend 1.00% APY boost for 3 months on top of the standard rate; contact center open 24 hours a day, 7 days a week; interest at 3.50% is $175 a year on $5,000, $875 on $25,000 and $3,500 on $100,000",
      "limits": "",
      "sourceUrl": "https://www.marcus.com/us/en/savings/high-yield-savings",
      "modeled": true
    },
    {
      "name": "Wealthfront Cash",
      "planName": "Cash Account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.002958333333333333,
      "bestFit": "savers who want the highest published base rate and instant withdrawals",
      "notes": "Base 3.55% APY as of 11/13/2026 provided by program banks and subject to change; up to 4.45% APY with a new-client 0.65% APY boost for 3 months on up to $150,000; zero account fees; up to $8 million in FDIC insurance eligibility through program banks; free 24/7 instant withdrawals; not a bank; interest at the 3.55% base is $177.50 a year on $5,000, $887.50 on $25,000 and $3,550 on $100,000",
      "limits": "",
      "sourceUrl": "https://www.wealthfront.com/cash",
      "modeled": true
    },
    {
      "name": "SoFi",
      "planName": "SoFi Savings",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.0027500000000000003,
      "bestFit": "savers who also use SoFi checking with direct deposit",
      "notes": "Current savings APY 3.30% as of 10/20/2026, variable; up to 4.40% APY with a limited-time 1.10% APY boost for up to six months for new Checking and Savings members with eligible direct deposit or $5,000 in qualifying deposits every 31 days; SoFi Plus savings balances can earn 4.70% APY under SoFi Plus terms; interest at 3.30% is $165 a year on $5,000, $825 on $25,000 and $3,300 on $100,000",
      "limits": "",
      "sourceUrl": "https://www.sofi.com/banking/savings-account/",
      "modeled": true
    },
    {
      "name": "Ally",
      "planName": "Ally Savings Account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.0026666666666666666,
      "bestFit": "savers who want buckets and round-up tools in one app",
      "notes": "3.2% APY correct as of 12/08/26, variable and may change after the account is opened; no monthly maintenance fees or minimum balance requirements; savings buckets and round-ups; deposits FDIC-insured up to the legal maximum; combined limit of 10 limited withdrawals and transfers per statement cycle; interest at 3.2% is $160 a year on $5,000, $800 on $25,000 and $3,200 on $100,000",
      "limits": "",
      "sourceUrl": "https://www.al
```
### `reports/alternatives-daily/2026-12-09/mindmap/research/sources/marcus-by-goldman-sachs-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-09T16:43:29Z",
  "route": "/alternatives/marcus-by-goldman-sachs/",
  "subject": "Marcus by Goldman Sachs",
  "officialUrl": "https://www.marcus.com/us/en/savings/high-yield-savings",
  "vendors": [
    {
      "name": "Marcus by Goldman Sachs",
      "planName": "Online Savings Account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.002916666666666667,
      "bestFit": "savers who want a no-fee account with same-day transfers",
      "notes": "3.50% APY as of December 9, 2026, variable and subject to change; no fees and no minimum deposit; same-day transfers of $100,000 or less to and from other banks; maximum balance limits apply; refer-a-friend 1.00% APY boost for 3 months on top of the standard rate; contact center open 24 hours a day, 7 days a week; interest at 3.50% is $175 a year on $5,000, $875 on $25,000 and $3,500 on $100,000",
      "limits": "",
      "sourceUrl": "https://www.marcus.com/us/en/savings/high-yield-savings",
      "modeled": true
    },
    {
      "name": "Wealthfront Cash",
      "planName": "Cash Account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.002958333333333333,
      "bestFit": "savers who want the highest published base rate and instant withdrawals",
      "notes": "Base 3.55% APY as of 11/13/2026 provided by program banks and subject to change; up to 4.45% APY with a new-client 0.65% APY boost for 3 months on up to $150,000; zero account fees; up to $8 million in FDIC insurance eligibility through program banks; free 24/7 instant withdrawals; not a bank; interest at the 3.55% base is $177.50 a year on $5,000, $887.50 on $25,000 and $3,550 on $100,000",
      "limits": "",
      "sourceUrl": "https://www.wealthfront.com/cash",
      "modeled": true
    },
    {
      "name": "SoFi",
      "planName": "SoFi Savings",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.0027500000000000003,
      "bestFit": "savers who also use SoFi checking with direct deposit",
      "notes": "Current savings APY 3.30% as of 10/20/2026, variable; up to 4.40% APY with a limited-time 1.10% APY boost for up to six months for new Checking and Savings members with eligible direct deposit or $5,000 in qualifying deposits every 31 days; SoFi Plus savings balances can earn 4.70% APY under SoFi Plus terms; interest at 3.30% is $165 a year on $5,000, $825 on $25,000 and $3,300 on $100,000",
      "limits": "",
      "sourceUrl": "https://www.sofi.com/banking/savings-account/",
      "modeled": true
    },
    {
      "name": "Ally",
      "planName": "Ally Savings Account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.0026666666666666666,
      "bestFit": "savers who want buckets and round-up tools in one app",
      "notes": "3.2% APY correct as of 12/08/26, variable and may change after the account is opened; no monthly maintenance fees or minimum balance requirements; savings buckets and round-ups; deposits FDIC-insured up to the legal maximum; combined limit of 10 limited withdrawals and transfers per statement cycle; interest at 3.2% is $160 a year on $5,000, $800 on $25,000 and $3,200 on $100,000",
      "limits": "",
      "sourceUrl": "https://www.ally.com/bank/online-savings-account/",
      "modeled": true
    },
    {
      "name": "Barclays",
      "planName": "Tiered Savings",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "savers with larger balances who want a deposit bonus",
      "notes": "Up to 3.65% APY with Barclays Tiered Savings, accurate as of 12/9/2026, with the rate depending on the balance tier and subject to change; no monthly fees and no minimum balance to open; $200 bonus after depositing $25,000 under the page's bonus terms; the per-tier rates are not shown in the page text, so cost is not modeled",
      "limits": "",
      "sourceUrl": "https://www.banking.barclaysus.com/online-savings.html",
      "modeled": false
    },
    {
      "name": "Capital One",
      "planName": "360 Performance Savings",
      "baseMonthlyUsd": 0,
      "perSea
```
### `reports/alternatives-daily/2026-12-09/mindmap/research/sources/moomoo-vendors.json`
```
{
  "retrievedAt": "2026-12-09T00:00:00Z",
  "subject": "Moomoo",
  "officialUrl": "https://www.moomoo.com/us",
  "vendors": [
    {
      "name": "Moomoo",
      "planName": "Moomoo Financial Inc. brokerage",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.005666666666666667,
      "bestFit": "active traders who want $0 commissions, $0 equity options contract fees and a low published margin rate",
      "notes": "$0 commission on US stocks and ETFs; $0 equity options contract fee; index option contract fee $0.50 per contract; platform fee $0 during promotion; 6.8% margin rate, subject to change without notice; regulatory, exchange, ADR custodian ($0.01 to $0.05 per share) and Options Regulatory Fees pass through; cash sweep base rate 3.6% APY as of 09/18/2026 for new accounts and 0.03% otherwise, with a promotional 8.1% APY (a 4.5% booster for 2 months on up to $20,000) for new users; Level 2 data free with a 30-day average account value of $100 or more; margin interest at 6.8% is $28.33 a month on $5,000, $56.67 on $10,000 and $113.33 on $20,000",
      "limits": "",
      "sourceUrl": "https://www.moomoo.com/us",
      "modeled": true
    },
    {
      "name": "Fidelity",
      "planName": "Fidelity brokerage",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.0100625,
      "bestFit": "investors who want no account minimum and a full-service firm",
      "notes": "$0 commissions for online US stock, ETF and option trades; options contract fees apply; no minimums to open an account; margin rate on a debit balance of $0 to $24,999 is base plus 1.250%, an effective 12.075% with a base rate of 10.825% effective since September 18, 2026; $25,000 to $49,999 is 11.575%, $50,000 to $99,999 is 10.625%, $100,000 to $249,999 is 10.575% and $250,000 to $499,999 is 10.325%; bonds secondary issues $1.00 per bond; margin interest at 12.075% is $50.31 a month on $5,000, $100.62 on $10,000 and $201.25 on $20,000",
      "limits": "",
      "sourceUrl": "https://www.fidelity.com/trading/commissions-margin-rates",
      "modeled": true
    },
    {
      "name": "Charles Schwab",
      "planName": "Schwab online trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "investors who want one firm for trading, banking and research",
      "notes": "$0 online stock and ETF commissions; $0 base commission plus $0.65 per options contract online; $0.65 per contract plus a $25 service charge for broker-assisted options; no account or trade minimums; the margin rate is not shown in the page text checked December 9, 2026, so margin cost is not modeled",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/pricing",
      "modeled": false
    },
    {
      "name": "Webull",
      "planName": "Webull brokerage",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "traders who want $0 commissions on stocks, ETFs and options",
      "notes": "No commissions on stocks, ETFs and options listed on US exchanges; $0.50 per contract fee on certain index options; regulatory pass-through fees apply; the margin rate is not shown in the page text
```
