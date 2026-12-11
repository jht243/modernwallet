# Approved Page Assignment: `/alternatives/taxact/` (`taxact`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** TaxAct Alternatives: Tax Software Prices Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of TaxAct for filing taxes online? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** TurboTax, FreeTaxUSA, Cash App Taxes and TaxSlayer are TaxAct alternatives. TaxAct lists $59.99 for federal Deluxe, $99.99 for Premier and $109.99 for Self-Employed with state additional as of December 11, 2026, against $19.99 at TaxSlayer Classic, $0 federal at FreeTaxUSA and $0 at Cash App Taxes.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "taxact alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"taxact alternatives\" checked 2026-12-11."
- **Why New Page / Angle:** No existing site route covers /alternatives/taxact/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "TurboTax, FreeTaxUSA, Cash App Taxes and TaxSlayer are TaxAct alternatives. TaxAct lists $59.99 for federal Deluxe, $99.99 for Premier and $109.99 for Self-Employed with state additional as of December 11, 2026, against $19.99 at TaxSlayer Classic, $0 federal at FreeTaxUSA and $0 at Cash App Taxes."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/taxact/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/estate-planning/estate-tax-calculator",
    "title": "Estate Tax Calculator: Federal + State Exposure for 2026",
    "placementInstruction": "Link and call out `/estate-planning/estate-tax-calculator` (Estate Tax Calculator: Federal + State Exposure for 2026) prominently near your top-half scenario table so readers can test their own numbers."
  },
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
1. **Best TaxAct Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **TaxSlayer: Pricing, Caps, and Tradeoffs vs. TaxAct** — Verified TaxSlayer tiers, hard limits, ideal fit, and where TaxAct still wins
3. **FreeTaxUSA: Pricing, Caps, and Tradeoffs vs. TaxAct** — Verified FreeTaxUSA tiers, hard limits, ideal fit, and where TaxAct still wins
4. **Cash App Taxes: Pricing, Caps, and Tradeoffs vs. TaxAct** — Verified Cash App Taxes tiers, hard limits, ideal fit, and where TaxAct still wins
5. **TurboTax: Pricing, Caps, and Tradeoffs vs. TaxAct** — Verified TurboTax tiers, hard limits, ideal fit, and where TaxAct still wins
6. **How to Choose a TaxAct Alternative** — Concrete buyer decision criteria and hidden overage traps
7. **When TaxAct Is Still the Better Fit** — Explicit counterexample and retention scenarios
8. **Who This Is Not For** — Clear scope boundaries
9. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/taxact/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/taxact/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/taxact/",
  "readerQuestion": "What can I use instead of TaxAct for filing taxes online? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/approval-manifest.json",
      "sha256": "f9c1dc04c8c33d219c3935ae2e4576d00d60417c6641570dc7bad3464b421949"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/chart-review.json",
      "sha256": "3efc754b4fcd56859686c37f3cf8a0e08e532ad80fbd56671c8452a824229aaf"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing TaxAct options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across TaxAct, TaxSlayer, FreeTaxUSA.",
  "finding": "TurboTax, FreeTaxUSA, Cash App Taxes and TaxSlayer are TaxAct alternatives. TaxAct lists $59.99 for federal Deluxe, $99.99 for Premier and $109.99 for Self-Employed with state additional as of December 11, 2026, against $19.99 at TaxSlayer Classic, $0 federal at FreeTaxUSA and $0 at Cash App Taxes.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-11.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among TaxAct, TaxSlayer, FreeTaxUSA shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "TaxAct is not the cheapest for a return with home or family items: TaxSlayer Classic lists $19.99 for all situations with state additional, and FreeTaxUSA lists $0 federal with $15.99 per state. Skip a switch if your return fits TaxAct's $0 Free tier, which TaxAct says about 40% of filers qualified for, since the savings are then $0, and skip it if you want the $100,000 refund and accuracy guarantee TaxAct lists that other listed providers cap at penalties and interest.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/taxact/cases.json",
    "sha256": "397191be423089ec95c6a6ad5e9fdcdc6cab089b3dd4fb61b5bb66a59894ad50"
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
      "scope": "Verified public self-serve pricing across 4 of 5 compared options on 2026-12-11.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/taxact/public-comparison-plan.json",
        "sha256": "bc34fcece22f5841b333e2a21bb298a5d988a8f821e6e1c9e7740e95a733c693"
      },
      "coveredItems": [
        "TaxAct",
        "TaxSlayer",
        "FreeTaxUSA",
        "Cash App Taxes"
      ],
      "excludedItems": {
        "TurboTax": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "TaxAct",
          "url": "https://www.taxact.com/",
          "checkedAt": "2026-12-11T16:37:11Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-11/mindmap/research/sources/taxact-benchmark-vendors.json",
            "sha256": "72e9445519dcc4b63eeb689b1f5f22f86ef3a2e45ad60a80513ded9bdf53e825"
          },
          "extractedFacts": "TaxAct (TaxAct Deluxe): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "TaxSlayer",
          "url": "https://www.taxslayer.com/",
          "checkedAt": "2026-12-11T16:37:11Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-11/mindmap/research/sources/taxact-benchmark-vendors.json",
            "sha256": "72e9445519dcc4b63eeb689b1f5f22f86ef3a2e45ad60a80513ded9bdf53e825"
          },
          "extractedFacts": "TaxSlayer (TaxSlayer Classic): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "FreeTaxUSA",
          "url": "https://www.freetaxusa.com/",
          "checkedAt": "2026-12-11T16:37:11Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-11/mindmap/research/sources/taxact-benchmark-vendors.json",
            "sha256": "72e9445519dcc4b63eeb689b1f5f22f86ef3a2e45ad60a80513ded9bdf53e825"
          },
          "extractedFacts": "FreeTaxUSA (FreeTaxUSA): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Cash App Taxes",
          "url": "https://cash.app/taxes",
          "checkedAt": "2026-12-11T16:37:11Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-11/mindmap/research/sources/taxact-benchmark-vendors.json",
            "sha256": "72e9445519dcc4b63eeb689b1f5f22f86ef3a2e45ad60a80513ded9bdf53e825"
          },
          "extractedFacts": "Cash App Taxes (Cash App Taxes): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/research/sources/taxact-benchmark-vendors.json",
      "sha256": "72e9445519dcc4b63eeb689b1f5f22f86ef3a2e45ad60a80513ded9bdf53e825"
    },
    {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/taxact/benchmark-inputs.json",
      "sha256": "bd6b041d3ee3ec55e0e2eff2e8354e7de71273ef289eae4d688302c44fea91c9"
    },
    {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/taxact/public-comparison-plan.json",
      "sha256": "bc34fcece22f5841b333e2a21bb298a5d988a8f821e6e1c9e7740e95a733c693"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-11/mindmap/evidence/taxact/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/taxact/model.py",
      "sha256": "67406b4dd63b8979884cc80aece56c1bc9f33ff71cf3c55d9fbc886593099751"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/taxact/benchmark-inputs.json",
        "sha256": "bd6b041d3ee3ec55e0e2eff2e8354e7de71273ef289eae4d688302c44fea91c9"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/taxact/output.json",
      "sha256": "021ca5e089cfd02f274ce73f8cbd04092099449d2ba51c6d63481ae410456388"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "TaxAct",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "FreeTaxUSA"
  ],
  "scenarios": [
    {
      "scenario": "1 federal return filed on the mid-tier plan",
      "lowestCostVendor": "FreeTaxUSA",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "TaxAct": {
          "monthlyUsd": 59.98,
          "annualUsd": 719.76,
          "plan": "TaxAct Deluxe",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "TaxSlayer": {
          "monthlyUsd": 19.99,
          "annualUsd": 239.88,
          "plan": "TaxSlayer Classic",
          "savingsVsSubjectMonthlyUsd": 39.99,
          "savingsVsSubjectAnnualUsd": 479.88
        },
        "FreeTaxUSA": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "FreeTaxUSA",
          "savingsVsSubjectMonthlyUsd": 59.98,
          "savingsVsSubjectAnnualUsd": 719.76
        },
        "Cash App Taxes": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Cash App Taxes",
          "savingsVsSubjectMonthlyUsd": 59.98,
          "savingsVsSubjectAnnualUsd": 719.76
        }
      }
    },
    {
      "scenario": "2 federal returns filed on the mid-tier plan",
      "lowestCostVendor": "FreeTaxUSA",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "TaxAct": {
          "monthlyUsd": 119.97,
          "annualUsd": 1439.64,
          "plan": "TaxAct Deluxe",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "TaxSlayer": {
          "monthlyUsd": 39.98,
          "annualUsd": 479.76,
          "plan": "TaxSlayer Classic",
          "savingsVsSubjectMonthlyUsd": 79.99,
          "savingsVsSubjectAnnualUsd": 959.88
        },
        "FreeTaxUSA": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "FreeTaxUSA",
          "savingsVsSubjectMonthlyUsd": 119.97,
          "savingsVsSubjectAnnualUsd": 1439.64
        },
        "Cash App Taxes": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Cash App Taxes",
          "savingsVsSubjectMonthlyUsd": 119.97,
          "savingsVsSubjectAnnualUsd": 1439.64
        }
      }
    },
    {
      "scenario": "3 federal returns filed on the mid-tier plan",
      "lowestCostVendor": "FreeTaxUSA",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "TaxAct": {
          "monthlyUsd": 179.96,
          "annualUsd": 2159.52,
          "plan": "TaxAct Deluxe",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "TaxSlayer": {
          "monthlyUsd": 59.97,
          "annualUsd": 719.64,
          "plan": "TaxSlayer Classic",
          "savingsVsSubjectMonthlyUsd": 119.99,
          "savingsVsSubjectAnnualUsd": 1439.88
        },
        "FreeTaxUSA": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "FreeTaxUSA",
          "savingsVsSubjectMonthlyUsd": 179.96,
          "savingsVsSubjectAnnualUsd": 2159.52
        },
        "Cash App Taxes": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Cash App Taxes",
          "savingsVsSubjectMonthlyUsd": 179.96,
          "savingsVsSubjectAnnualUsd": 2159.52
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "TaxAct",
      "TaxSlayer",
      "FreeTaxUSA",
      "Cash App Taxes",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "1 federal return filed on the mid-tier plan",
        "$59.98/mo",
        "$19.99/mo",
        "$0.00/mo",
        "$0.00/mo",
        "FreeTaxUSA ($0.00/mo)"
      ],
      [
        "2 federal returns filed on the mid-tier plan",
        "$119.97/mo",
        "$39.98/mo",
        "$0.00/mo",
        "$0.00/mo",
        "FreeTaxUSA ($0.00/mo)"
      ],
      [
        "3 federal returns filed on the mid-tier plan",
        "$179.96/mo",
        "$59.97/mo",
        "$0.00/mo",
        "$0.00/mo",
        "FreeTaxUSA ($0.00/mo)"
      ]
    ]
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-11/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-11

1. Target `/alternatives/varo/` — Varo Alternatives: Bank Account Fees and APY Compared: What can I use instead of Varo for a fee-free bank account and savings? [verb-only — no PAA, no completions]
2. Target `/alternatives/tastytrade/` — Tastytrade Alternatives: Options Fees Compared: What can I use instead of tastytrade for options trading? [verb-only — no PAA, no completions]
3. Target `/alternatives/taxact/` — TaxAct Alternatives: Tax Software Prices Compared: What can I use instead of TaxAct for filing taxes online? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-11/mindmap/research/sources/taxact-vendors.json`
```
{
  "retrievedAt": "2026-12-11T00:00:00Z",
  "subject": "TaxAct",
  "officialUrl": "https://www.taxact.com/",
  "vendors": [
    {
      "name": "TaxAct",
      "planName": "TaxAct Deluxe",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 59.99,
      "bestFit": "filers with home ownership, dependents or HSA items who want a mid-priced online product",
      "notes": "Free $0 federal; Deluxe $59.99; Premier $99.99; Self-Employed $109.99; state additional on each; live expert help $45 additional; expert filing from $99; guarantee covers IRS penalties, interest and tax owed up to $100,000; Deluxe cost is $59.99 for 1 return, $119.98 for 2 and $179.97 for 3, federal only",
      "limits": "",
      "sourceUrl": "https://www.taxact.com/",
      "modeled": true
    },
    {
      "name": "TaxSlayer",
      "planName": "TaxSlayer Classic",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 19.99,
      "bestFit": "filers who want all forms and schedules at a lower price with state additional",
      "notes": "Simply Free $0 with one state included for simple returns; Classic $19.99 with state additional covers all situations including self-employment and rental income; Premium $39.99 with state additional; Classic cost is $19.99 for 1 return, $39.98 for 2 and $59.97 for 3, federal only",
      "limits": "",
      "sourceUrl": "https://www.taxslayer.com/",
      "modeled": true
    },
    {
      "name": "FreeTaxUSA",
      "planName": "FreeTaxUSA",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "filers who want free federal filing and pay only for state returns",
      "notes": "Federal $0 for everyone including freelancers; state $15.99 per state; e-file, support, printable return and extension $0; cost for 1, 2 or 3 federal returns is $0",
      "limits": "",
      "sourceUrl": "https://www.freetaxusa.com/",
      "modeled": true
    },
    {
      "name": "Cash App Taxes",
      "planName": "Cash App Taxes",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "filers who want federal and state free including 1099 income",
      "notes": "100% free federal and state, including W-2, 1099, investment and self-employment income per its page; over 12 million returns filed; cost for 1, 2 or 3 returns is $0",
      "limits": "",
      "sourceUrl": "https://cash.app/taxes",
      "modeled": true
    },
    {
      "name": "TurboTax",
      "planName": "TurboTax Do It Yourself",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "filers who want a large brand with guided tools and optional expert help",
      "notes": "Free Edition $0; Do It Yourself range $0 to $99 federal; Expert Assist $39 to $159 for filing yourself with on-demand expert help; state additional; prices end 2/28 per its page",
      "limits": "",
      "sourceUrl": "https://turbotax.intuit.com/personal-taxes/online/",
      "modeled": false
    }
  ],
  "scenarios": [
    {
      "name": "1 federal return filed on the mid-tier plan",
      "seats": 1,
      "m
```
### `reports/alternatives-daily/2026-12-11/mindmap/research/sources/taxact-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-11T16:37:11Z",
  "route": "/alternatives/taxact/",
  "subject": "TaxAct",
  "officialUrl": "https://www.taxact.com/",
  "vendors": [
    {
      "name": "TaxAct",
      "planName": "TaxAct Deluxe",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 59.99,
      "bestFit": "filers with home ownership, dependents or HSA items who want a mid-priced online product",
      "notes": "Free $0 federal; Deluxe $59.99; Premier $99.99; Self-Employed $109.99; state additional on each; live expert help $45 additional; expert filing from $99; guarantee covers IRS penalties, interest and tax owed up to $100,000; Deluxe cost is $59.99 for 1 return, $119.98 for 2 and $179.97 for 3, federal only",
      "limits": "",
      "sourceUrl": "https://www.taxact.com/",
      "modeled": true
    },
    {
      "name": "TaxSlayer",
      "planName": "TaxSlayer Classic",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 19.99,
      "bestFit": "filers who want all forms and schedules at a lower price with state additional",
      "notes": "Simply Free $0 with one state included for simple returns; Classic $19.99 with state additional covers all situations including self-employment and rental income; Premium $39.99 with state additional; Classic cost is $19.99 for 1 return, $39.98 for 2 and $59.97 for 3, federal only",
      "limits": "",
      "sourceUrl": "https://www.taxslayer.com/",
      "modeled": true
    },
    {
      "name": "FreeTaxUSA",
      "planName": "FreeTaxUSA",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "filers who want free federal filing and pay only for state returns",
      "notes": "Federal $0 for everyone including freelancers; state $15.99 per state; e-file, support, printable return and extension $0; cost for 1, 2 or 3 federal returns is $0",
      "limits": "",
      "sourceUrl": "https://www.freetaxusa.com/",
      "modeled": true
    },
    {
      "name": "Cash App Taxes",
      "planName": "Cash App Taxes",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "filers who want federal and state free including 1099 income",
      "notes": "100% free federal and state, including W-2, 1099, investment and self-employment income per its page; over 12 million returns filed; cost for 1, 2 or 3 returns is $0",
      "limits": "",
      "sourceUrl": "https://cash.app/taxes",
      "modeled": true
    },
    {
      "name": "TurboTax",
      "planName": "TurboTax Do It Yourself",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "filers who want a large brand with guided tools and optional expert help",
      "notes": "Free Edition $0; Do It Yourself range $0 to $99 federal; Expert Assist $39 to $159 for filing yourself with on-demand expert help; state additional; prices end 2/28 per its page",
      "limits": "",
      "sourceUrl": "https://turbotax.intuit.com/personal-taxes/online/",
      "modeled": false
    }
  ],
  "scenarios": [
    {
      "name": "1 federal return filed on the mid-tier plan",
      "seats": 1,
      "monthlyVolume": 1
    },
    {
      "name": "2 federal returns filed on the mid-tier plan",
      "seats": 1,
      "monthlyVolume": 2
    },
    {
      "name": "3 federal returns filed on the mid-tier plan",
      "seats": 1,
      "monthlyVolume": 3
    }
  ]
}

```
