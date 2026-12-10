# Approved Page Assignment: `/alternatives/relay/` (`relay`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Relay Alternatives: Business Banking Fees Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Relay for business banking? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Mercury, Bluevine, Novo, Lili, nbkc and Chase are Relay alternatives. Relay's Starter plan is $0 a month with 1.26% APY on savings as of December 10, 2026, which earns $630 a year on $50,000, against $650 at Bluevine Standard's 1.3% and $1,125 at Lili's 2.25%, while Chase Business Complete Banking lists a $15 monthly service fee unless it is avoided.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "relay alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"relay alternatives\" checked 2026-12-10."
- **Why New Page / Angle:** No existing site route covers /alternatives/relay/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "Mercury, Bluevine, Novo, Lili, nbkc and Chase are Relay alternatives. Relay's Starter plan is $0 a month with 1.26% APY on savings as of December 10, 2026, which earns $630 a year on $50,000, against $650 at Bluevine Standard's 1.3% and $1,125 at Lili's 2.25%, while Chase Business Complete Banking lists a $15 monthly service fee unless it is avoided."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/relay/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/investing/savings-goal-calculator",
    "title": "Savings Goal Calculator: Find Your Monthly Number",
    "placementInstruction": "Link and call out `/investing/savings-goal-calculator` (Savings Goal Calculator: Find Your Monthly Number) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/car-affordability-calculator",
    "title": "Car Affordability Calculator: How Much Car Can I Afford?",
    "placementInstruction": "Link and call out `/auto-loan/car-affordability-calculator` (Car Affordability Calculator: How Much Car Can I Afford?) prominently near your top-half scenario table so readers can test their own numbers."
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
1. **Best Relay Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Bluevine: Pricing, Caps, and Tradeoffs vs. Relay** — Verified Bluevine tiers, hard limits, ideal fit, and where Relay still wins
3. **Lili: Pricing, Caps, and Tradeoffs vs. Relay** — Verified Lili tiers, hard limits, ideal fit, and where Relay still wins
4. **nbkc: Pricing, Caps, and Tradeoffs vs. Relay** — Verified nbkc tiers, hard limits, ideal fit, and where Relay still wins
5. **Chase: Pricing, Caps, and Tradeoffs vs. Relay** — Verified Chase tiers, hard limits, ideal fit, and where Relay still wins
6. **Mercury: Pricing, Caps, and Tradeoffs vs. Relay** — Verified Mercury tiers, hard limits, ideal fit, and where Relay still wins
7. **Novo: Pricing, Caps, and Tradeoffs vs. Relay** — Verified Novo tiers, hard limits, ideal fit, and where Relay still wins
8. **How to Choose a Relay Alternative** — Concrete buyer decision criteria and hidden overage traps
9. **When Relay Is Still the Better Fit** — Explicit counterexample and retention scenarios
10. **Who This Is Not For** — Clear scope boundaries
11. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/relay/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/relay/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/relay/",
  "readerQuestion": "What can I use instead of Relay for business banking? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/approval-manifest.json",
      "sha256": "bca13bfc685a5874b802ee3ec5ef5f57f39f4a7ec0875f0c944ea3bd2bb1fac0"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/chart-review.json",
      "sha256": "fdbe3d143a49486a2ff3241c5f78b5348723b6d4786e0a00dba4f3726f33576c"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Relay options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Relay, Bluevine, Lili.",
  "finding": "Mercury, Bluevine, Novo, Lili, nbkc and Chase are Relay alternatives. Relay's Starter plan is $0 a month with 1.26% APY on savings as of December 10, 2026, which earns $630 a year on $50,000, against $650 at Bluevine Standard's 1.3% and $1,125 at Lili's 2.25%, while Chase Business Complete Banking lists a $15 monthly service fee unless it is avoided.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-10.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Relay, Bluevine, Lili shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "Relay Starter is not the highest yield: Relay's own Scale plan pays 3.42% APY for $90 a month (shown as $120 before a limited-time discount), which nets $630 a year at $50,000, the same as Starter's interest, and pulls ahead only above that balance. Skip a switch if you keep under $50,000 in savings, since the gap to Bluevine is $20 a year at that size, Bluevine's 1.3% requires $500 a month of debit card spend or $2,500 a month in customer payments, and Lili's 2.25% is disclosed as effective January 13, 2026.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/relay/cases.json",
    "sha256": "1ad92b701ca07b08e139429f00b83b5355e4c7a9d460677dfb4c3ca2d8aa5379"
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
      "scope": "Verified public self-serve pricing across 5 of 7 compared options on 2026-12-10.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/relay/public-comparison-plan.json",
        "sha256": "a775d0cd08c735fedcff2f8ac079067c40281cddf542f6601065a1f5a12b34c3"
      },
      "coveredItems": [
        "Relay",
        "Bluevine",
        "Lili",
        "nbkc",
        "Chase"
      ],
      "excludedItems": {
        "Mercury": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Novo": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Relay",
          "url": "https://relayfi.com/pricing",
          "checkedAt": "2026-12-10T16:43:06Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-10/mindmap/research/sources/relay-benchmark-vendors.json",
            "sha256": "086747a560ace6fbc83fceb831baddb4570293da68e618b0b0555a13e73a3759"
          },
          "extractedFacts": "Relay (Relay Starter): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Bluevine",
          "url": "https://www.bluevine.com/business-checking",
          "checkedAt": "2026-12-10T16:43:06Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-10/mindmap/research/sources/relay-benchmark-vendors.json",
            "sha256": "086747a560ace6fbc83fceb831baddb4570293da68e618b0b0555a13e73a3759"
          },
          "extractedFacts": "Bluevine (Bluevine Standard): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Lili",
          "url": "https://lili.co/",
          "checkedAt": "2026-12-10T16:43:06Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-10/mindmap/research/sources/relay-benchmark-vendors.json",
            "sha256": "086747a560ace6fbc83fceb831baddb4570293da68e618b0b0555a13e73a3759"
          },
          "extractedFacts": "Lili (Lili Core): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "nbkc",
          "url": "https://www.nbkc.com/business/checking",
          "checkedAt": "2026-12-10T16:43:06Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-10/mindmap/research/sources/relay-benchmark-vendors.json",
            "sha256": "086747a560ace6fbc83fceb831baddb4570293da68e618b0b0555a13e73a3759"
          },
          "extractedFacts": "nbkc (nbkc Business Account): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Chase",
          "url": "https://www.chase.com/business/banking/checking",
          "checkedAt": "2026-12-10T16:43:06Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-10/mindmap/research/sources/relay-benchmark-vendors.json",
            "sha256": "086747a560ace6fbc83fceb831baddb4570293da68e618b0b0555a13e73a3759"
          },
          "extractedFacts": "Chase (Chase Business Complete Banking): base=$15/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/research/sources/relay-benchmark-vendors.json",
      "sha256": "086747a560ace6fbc83fceb831baddb4570293da68e618b0b0555a13e73a3759"
    },
    {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/relay/benchmark-inputs.json",
      "sha256": "08f95fc02b1217e7eb433e300cf6e859e6416e55f4145415eee1fd35cb8912ce"
    },
    {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/relay/public-comparison-plan.json",
      "sha256": "a775d0cd08c735fedcff2f8ac079067c40281cddf542f6601065a1f5a12b34c3"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-10/mindmap/evidence/relay/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/relay/model.py",
      "sha256": "084335822481e593d048661d70e0c893b15c4668305425cf8fb03e05f6290210"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/relay/benchmark-inputs.json",
        "sha256": "08f95fc02b1217e7eb433e300cf6e859e6416e55f4145415eee1fd35cb8912ce"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/relay/output.json",
      "sha256": "bd25df6b791d3124b3c1134ecfa1615ddad537827b2595c67145cca352cf84f7"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Relay",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Lili"
  ],
  "scenarios": [
    {
      "scenario": "$10,000 savings balance for a year",
      "lowestCostVendor": "Lili",
      "lowestMonthlyUsd": -18.75,
      "quotes": {
        "Relay": {
          "monthlyUsd": -10.5,
          "annualUsd": -126.0,
          "plan": "Relay Starter",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Bluevine": {
          "monthlyUsd": -10.83,
          "annualUsd": -129.96,
          "plan": "Bluevine Standard",
          "savingsVsSubjectMonthlyUsd": 0.33,
          "savingsVsSubjectAnnualUsd": 3.96
        },
        "Lili": {
          "monthlyUsd": -18.75,
          "annualUsd": -225.0,
          "plan": "Lili Core",
          "savingsVsSubjectMonthlyUsd": 8.25,
          "savingsVsSubjectAnnualUsd": 99.0
        },
        "nbkc": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "nbkc Business Account",
          "savingsVsSubjectMonthlyUsd": -10.5,
          "savingsVsSubjectAnnualUsd": -126.0
        },
        "Chase": {
          "monthlyUsd": 15.0,
          "annualUsd": 180.0,
          "plan": "Chase Business Complete Banking",
          "savingsVsSubjectMonthlyUsd": -25.5,
          "savingsVsSubjectAnnualUsd": -306.0
        }
      }
    },
    {
      "scenario": "$50,000 savings balance for a year",
      "lowestCostVendor": "Lili",
      "lowestMonthlyUsd": -93.75,
      "quotes": {
        "Relay": {
          "monthlyUsd": -52.5,
          "annualUsd": -630.0,
          "plan": "Relay Starter",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Bluevine": {
          "monthlyUsd": -54.17,
          "annualUsd": -650.04,
          "plan": "Bluevine Standard",
          "savingsVsSubjectMonthlyUsd": 1.67,
          "savingsVsSubjectAnnualUsd": 20.04
        },
        "Lili": {
          "monthlyUsd": -93.75,
          "annualUsd": -1125.0,
          "plan": "Lili Core",
          "savingsVsSubjectMonthlyUsd": 41.25,
          "savingsVsSubjectAnnualUsd": 495.0
        },
        "nbkc": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "nbkc Business Account",
          "savingsVsSubjectMonthlyUsd": -52.5,
          "savingsVsSubjectAnnualUsd": -630.0
        },
        "Chase": {
          "monthlyUsd": 15.0,
          "annualUsd": 180.0,
          "plan": "Chase Business Complete Banking",
          "savingsVsSubjectMonthlyUsd": -67.5,
          "savingsVsSubjectAnnualUsd": -810.0
        }
      }
    },
    {
      "scenario": "$250,000 savings balance for a year",
      "lowestCostVendor": "Lili",
      "lowestMonthlyUsd": -468.75,
      "quotes": {
        "Relay": {
          "monthlyUsd": -262.5,
          "annualUsd": -3150.0,
          "plan": "Relay Starter",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Bluevine": {
          "monthlyUsd": -270.83,
          "annualUsd": -3249.96,
          "plan": "Bluevine Standard",
          "savingsVsSubjectMonthlyUsd": 8.33,
          "savingsVsSubjectAnnualUsd": 99.96
        },
        "Lili": {
          "monthlyUsd": -468.75,
          "annualUsd": -5625.0,
          "plan": "Lili Core",
          "savingsVsSubjectMonthlyUsd": 206.25,
          "savingsVsSubjectAnnualUsd": 2475.0
        },
        "nbkc": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "nbkc Business Account",
          "savingsVsSubjectMonthlyUsd": -262.5,
          "savingsVsSubjectAnnualUsd": -3150.0
        },
        "Chase": {
          "monthlyUsd": 15.0,
          "annualUsd": 180.0,
          "plan": "Chase Business Complete Banking",
          "savingsVsSubjectMonthlyUsd": -277.5,
          "savingsVsSubjectAnnualUsd": -3330.0
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "Relay",
      "Bluevine",
      "Lili",
      "nbkc",
      "Chase",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "$10,000 savings balance for a year",
        "$-10.50/mo",
        "$-10.83/mo",
        "$-18.75/mo",
        "$0.00/mo",
        "$15.00/mo",
        "Lili ($-18.75/mo)"
      ],
      [
        "$50,000 savings balance for a year",
        "$-52.50/mo",
        "$-54.17/mo",
        "$-93.75/mo",
        "$0.00/mo",
        "$15.00/mo",
        "Lili ($-93.75/mo)"
      ],
      [
        "$250,000 savings balance for a year",
        "$-262.50/mo",
        "$-270.83/mo",
        "$-468.75/mo",
        "$0.00/mo",
        "$15.00/mo",
        "Lili ($-468.75/mo)"
      ]
    ]
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/alternatives-daily/2026-12-10/mindmap/request-brief.txt`
```
# Unified Mindmap Scout Intake (alternatives) — mindmap-alternatives-2026-12-10

1. Target `/alternatives/pocketguard/` — PocketGuard Alternatives: Budgeting App Prices Compared: What can I use instead of PocketGuard for budgeting? [verb-only — no PAA, no completions]
2. Target `/alternatives/public-com/` — Public.com Alternatives: Margin Rates and Fees Compared: What can I use instead of Public.com for investing and margin? [verb-only — no PAA, no completions]
3. Target `/alternatives/relay/` — Relay Alternatives: Business Banking Fees Compared: What can I use instead of Relay for business banking? [verb-only — no PAA, no completions]

```
### `reports/alternatives-daily/2026-12-10/mindmap/research/sources/relay-vendors.json`
```
{
  "retrievedAt": "2026-12-10T00:00:00Z",
  "subject": "Relay",
  "officialUrl": "https://relayfi.com/pricing",
  "vendors": [
    {
      "name": "Relay",
      "planName": "Relay Starter",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.00105,
      "bestFit": "small businesses that want no monthly fee, many accounts and unlimited users",
      "notes": "Starter $0 a month with 1.26% APY on savings accounts, 1% cash back on credit cards, 20 checking accounts; Grow $30 a month with 1.99% APY and 1.25% cash back; Scale $90 a month (shown against $120, limited-time discount) with 3.42% APY, 1.5% cash back, 50 checking accounts and no fee for same-day ACH; rates accurate as of 12/10/2026 and variable; all plans include 50 credit and debit cards, unlimited users, invoicing and accounting integrations; no minimum balance or overdraft fees; additional transaction fees apply; Relay is a financial technology company, not a bank, with banking by Thread Bank, Member FDIC; interest at 1.26% is $126 a year on $10,000, $630 on $50,000 and $3,150 on $250,000",
      "limits": "",
      "sourceUrl": "https://relayfi.com/pricing",
      "modeled": true
    },
    {
      "name": "Bluevine",
      "planName": "Bluevine Standard",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.0010833333333333333,
      "bestFit": "businesses that want no monthly fee and a higher-rate tier available",
      "notes": "Standard has no monthly fee and 1.3% APY on up to $250,000 when you spend $500 a month on the debit card or receive $2,500 a month in customer payments; Plus $30 a month at 1.75%; Premier $95 a month at 3.3% on all balances; no overdraft fees; free standard ACH; fees apply to outgoing wires; FDIC insurance up to $3 million; interest at 1.3% is $130 a year on $10,000, $650 on $50,000 and $3,250 on $250,000",
      "limits": "",
      "sourceUrl": "https://www.bluevine.com/business-checking",
      "modeled": true
    },
    {
      "name": "Lili",
      "planName": "Lili Core",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.001875,
      "bestFit": "freelancers and sole proprietors who want a no-fee account with a savings rate",
      "notes": "Core account has $0 monthly fees; savings APY 2.25% on balances up to $500,000, disclosed as effective January 13, 2026 and variable; no minimum balances; paid plans carry monthly fees; FDIC insurance up to $3 million through sweep banks; interest at 2.25% is $225 a year on $10,000, $1,125 on $50,000 and $5,625 on $250,000",
      "limits": "",
      "sourceUrl": "https://lili.co/",
      "modeled": true
    },
    {
      "name": "nbkc",
      "planName": "nbkc Business Account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "businesses that want a no-fee branch-backed account with ATM refunds",
      "notes": "$0 monthly fees, $0 to open, $0 minimum balance, $0 overdraft and NSF fees, $0 for incoming domestic wires; 90,000+ ATM network with up to $12 a month in out-of-network ATM fee refunds; Autobooks invoicing is a $10 a month add-on; no savings rate is shown, so no interest is modeled",
      "limits": 
```
### `reports/alternatives-daily/2026-12-10/mindmap/research/sources/relay-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-10T16:43:06Z",
  "route": "/alternatives/relay/",
  "subject": "Relay",
  "officialUrl": "https://relayfi.com/pricing",
  "vendors": [
    {
      "name": "Relay",
      "planName": "Relay Starter",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.00105,
      "bestFit": "small businesses that want no monthly fee, many accounts and unlimited users",
      "notes": "Starter $0 a month with 1.26% APY on savings accounts, 1% cash back on credit cards, 20 checking accounts; Grow $30 a month with 1.99% APY and 1.25% cash back; Scale $90 a month (shown against $120, limited-time discount) with 3.42% APY, 1.5% cash back, 50 checking accounts and no fee for same-day ACH; rates accurate as of 12/10/2026 and variable; all plans include 50 credit and debit cards, unlimited users, invoicing and accounting integrations; no minimum balance or overdraft fees; additional transaction fees apply; Relay is a financial technology company, not a bank, with banking by Thread Bank, Member FDIC; interest at 1.26% is $126 a year on $10,000, $630 on $50,000 and $3,150 on $250,000",
      "limits": "",
      "sourceUrl": "https://relayfi.com/pricing",
      "modeled": true
    },
    {
      "name": "Bluevine",
      "planName": "Bluevine Standard",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.0010833333333333333,
      "bestFit": "businesses that want no monthly fee and a higher-rate tier available",
      "notes": "Standard has no monthly fee and 1.3% APY on up to $250,000 when you spend $500 a month on the debit card or receive $2,500 a month in customer payments; Plus $30 a month at 1.75%; Premier $95 a month at 3.3% on all balances; no overdraft fees; free standard ACH; fees apply to outgoing wires; FDIC insurance up to $3 million; interest at 1.3% is $130 a year on $10,000, $650 on $50,000 and $3,250 on $250,000",
      "limits": "",
      "sourceUrl": "https://www.bluevine.com/business-checking",
      "modeled": true
    },
    {
      "name": "Lili",
      "planName": "Lili Core",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": -0.001875,
      "bestFit": "freelancers and sole proprietors who want a no-fee account with a savings rate",
      "notes": "Core account has $0 monthly fees; savings APY 2.25% on balances up to $500,000, disclosed as effective January 13, 2026 and variable; no minimum balances; paid plans carry monthly fees; FDIC insurance up to $3 million through sweep banks; interest at 2.25% is $225 a year on $10,000, $1,125 on $50,000 and $5,625 on $250,000",
      "limits": "",
      "sourceUrl": "https://lili.co/",
      "modeled": true
    },
    {
      "name": "nbkc",
      "planName": "nbkc Business Account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "businesses that want a no-fee branch-backed account with ATM refunds",
      "notes": "$0 monthly fees, $0 to open, $0 minimum balance, $0 overdraft and NSF fees, $0 for incoming domestic wires; 90,000+ ATM network with up to $12 a month in out-of-network ATM fee refunds; Autobooks invoicing is a $10 a month add-on; no savings rate is shown, so no interest is modeled",
      "limits": "",
      "sourceUrl": "https://www.nbkc.com/business/checking",
      "modeled": true
    },
    {
      "name": "Chase",
      "planName": "Chase Business Complete Banking",
      "baseMonthlyUsd": 15,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "businesses that want branches and in-person cash deposits",
      "notes": "Monthly service fee $15 or $0 when the fee is avoided; up to 20 paper and teller transactions and $5,000 in-branch cash deposits per statement cycle; Performance Business Checking $40 or $0 and Platinum Business Checking $95 or $0; no interest is modeled on checking; cost shown is the $15 fee",
      "limits": "",
      "sourceUrl": "https://www.chase.com/business/banking/checking",
      "modeled": true
    },
    {
      "name": "Mercury",
      "planName": "Mercury",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "included
```
