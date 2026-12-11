# Approved Page Assignment: `/alternatives/tastytrade/` (`tastytrade`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Tastytrade Alternatives: Options Fees Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of tastytrade for options trading? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Robinhood, Webull, Charles Schwab, Fidelity and Interactive Brokers are tastytrade alternatives. Tastytrade lists $1 per contract to open a stock or ETF option (capped at $10 per leg) and $0 to close, as of December 11, 2026, which is $20 for 20 contracts opened and closed, against $26 at Schwab's $0.65 per contract each way and $0 in commission at Robinhood and Webull.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "tastytrade alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"tastytrade alternatives\" checked 2026-12-11."
- **Why New Page / Angle:** No existing site route covers /alternatives/tastytrade/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "Robinhood, Webull, Charles Schwab, Fidelity and Interactive Brokers are tastytrade alternatives. Tastytrade lists $1 per contract to open a stock or ETF option (capped at $10 per leg) and $0 to close, as of December 11, 2026, which is $20 for 20 contracts opened and closed, against $26 at Schwab's $0.65 per contract each way and $0 in commission at Robinhood and Webull."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/tastytrade/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/investing/how-much-can-i-withdraw-calculator",
    "title": "How Much Can I Withdraw in Retirement?",
    "placementInstruction": "Link and call out `/investing/how-much-can-i-withdraw-calculator` (How Much Can I Withdraw in Retirement?) prominently near your top-half scenario table so readers can test their own numbers."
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
1. **Best Tastytrade Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Schwab: Pricing, Caps, and Tradeoffs vs. Tastytrade** — Verified Schwab tiers, hard limits, ideal fit, and where Tastytrade still wins
3. **Robinhood: Pricing, Caps, and Tradeoffs vs. Tastytrade** — Verified Robinhood tiers, hard limits, ideal fit, and where Tastytrade still wins
4. **Webull: Pricing, Caps, and Tradeoffs vs. Tastytrade** — Verified Webull tiers, hard limits, ideal fit, and where Tastytrade still wins
5. **Interactive Brokers: Pricing, Caps, and Tradeoffs vs. Tastytrade** — Verified Interactive Brokers tiers, hard limits, ideal fit, and where Tastytrade still wins
6. **Fidelity: Pricing, Caps, and Tradeoffs vs. Tastytrade** — Verified Fidelity tiers, hard limits, ideal fit, and where Tastytrade still wins
7. **How to Choose a Tastytrade Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When Tastytrade Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/tastytrade/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/tastytrade/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/tastytrade/",
  "readerQuestion": "What can I use instead of tastytrade for options trading? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/approval-manifest.json",
      "sha256": "f9c1dc04c8c33d219c3935ae2e4576d00d60417c6641570dc7bad3464b421949"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/chart-review.json",
      "sha256": "3efc754b4fcd56859686c37f3cf8a0e08e532ad80fbd56671c8452a824229aaf"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Tastytrade options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Tastytrade, Schwab, Robinhood.",
  "finding": "Robinhood, Webull, Charles Schwab, Fidelity and Interactive Brokers are tastytrade alternatives. Tastytrade lists $1 per contract to open a stock or ETF option (capped at $10 per leg) and $0 to close, as of December 11, 2026, which is $20 for 20 contracts opened and closed, against $26 at Schwab's $0.65 per contract each way and $0 in commission at Robinhood and Webull.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-11.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Tastytrade, Schwab, Robinhood shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "Tastytrade is not the cheapest on a per-contract basis: Robinhood and Webull list $0 commission on stock and ETF options, and a 100-contract month costs $100 at tastytrade against $130 at Schwab. Walk away from a switch if you place larger trades, since the $10 per-leg cap makes a 50-contract open cost $10 at tastytrade against $32.50 at Schwab. Also skip a move if you want the lowest margin rate, because tastytrade's 6.75% flat rate applies only to a first margin account or $25,000 or more in new assets, while Interactive Brokers lists margin loans from 4.64%.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/tastytrade/cases.json",
    "sha256": "e4a4f2bd3ac2bbba7112eafbbaa29c58e57d93f17a78ff6cba87c6a91acf3647"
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
      "scope": "Verified public self-serve pricing across 4 of 6 compared options on 2026-12-11.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/tastytrade/public-comparison-plan.json",
        "sha256": "60fad30a5f7fdd998220166bc1741a9c69bbbf85263dbd9a7bcfd43cdae3acf9"
      },
      "coveredItems": [
        "Tastytrade",
        "Schwab",
        "Robinhood",
        "Webull"
      ],
      "excludedItems": {
        "Interactive Brokers": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Fidelity": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Tastytrade",
          "url": "https://tastytrade.com/pricing/",
          "checkedAt": "2026-12-11T16:37:11Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-11/mindmap/research/sources/tastytrade-benchmark-vendors.json",
            "sha256": "2b6492f86b3c024de931b0da4024ef7f5d2cc9b948e3c0f0199cd9d95aaeff5e"
          },
          "extractedFacts": "Tastytrade (tastytrade stock and ETF options): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Schwab",
          "url": "https://www.schwab.com/pricing",
          "checkedAt": "2026-12-11T16:37:11Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-11/mindmap/research/sources/tastytrade-benchmark-vendors.json",
            "sha256": "2b6492f86b3c024de931b0da4024ef7f5d2cc9b948e3c0f0199cd9d95aaeff5e"
          },
          "extractedFacts": "Schwab (Schwab online options): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Robinhood",
          "url": "https://robinhood.com/us/en/about/options/",
          "checkedAt": "2026-12-11T16:37:11Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-11/mindmap/research/sources/tastytrade-benchmark-vendors.json",
            "sha256": "2b6492f86b3c024de931b0da4024ef7f5d2cc9b948e3c0f0199cd9d95aaeff5e"
          },
          "extractedFacts": "Robinhood (Robinhood options): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Webull",
          "url": "https://www.webull.com/pricing",
          "checkedAt": "2026-12-11T16:37:11Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-11/mindmap/research/sources/tastytrade-benchmark-vendors.json",
            "sha256": "2b6492f86b3c024de931b0da4024ef7f5d2cc9b948e3c0f0199cd9d95aaeff5e"
          },
          "extractedFacts": "Webull (Webull options): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/research/sources/tastytrade-benchmark-vendors.json",
      "sha256": "2b6492f86b3c024de931b0da4024ef7f5d2cc9b948e3c0f0199cd9d95aaeff5e"
    },
    {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/tastytrade/benchmark-inputs.json",
      "sha256": "abd5357692e48c198e6b5fb90c43a52cfa6c582ebcbafce4a247aa3c225ca84e"
    },
    {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/tastytrade/public-comparison-plan.json",
      "sha256": "60fad30a5f7fdd998220166bc1741a9c69bbbf85263dbd9a7bcfd43cdae3acf9"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-11/mindmap/evidence/tastytrade/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/tastytrade/model.py",
      "sha256": "e3d06cf75a40a04141502773551b2685f0931591ab26d22524f59b856afe7b0a"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/tastytrade/benchmark-inputs.json",
        "sha256": "abd5357692e48c198e6b5fb90c43a52cfa6c582ebcbafce4a247aa3c225ca84e"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-11/mindmap/evidence/tastytrade/output.json",
      "sha256": "71c08b071fede57bde15d57c546988ca99e959a924bfa446ac47be8a7638c490"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Tastytrade",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Robinhood"
  ],
  "scenarios": [
    {
      "scenario": "20 options contracts opened and closed in a month",
      "lowestCostVendor": "Robinhood",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Tastytrade": {
          "monthlyUsd": 20.0,
          "annualUsd": 240.0,
          "plan": "tastytrade stock and ETF options",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Schwab": {
          "monthlyUsd": 26.0,
          "annualUsd": 312.0,
          "plan": "Schwab online options",
          "savingsVsSubjectMonthlyUsd": -6.0,
          "savingsVsSubjectAnnualUsd": -72.0
        },
        "Robinhood": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Robinhood options",
          "savingsVsSubjectMonthlyUsd": 20.0,
          "savingsVsSubjectAnnualUsd": 240.0
        },
        "Webull": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Webull options",
          "savingsVsSubjectMonthlyUsd": 20.0,
          "savingsVsSubjectAnnualUsd": 240.0
        }
      }
    },
    {
      "scenario": "100 options contracts opened and closed in a month",
      "lowestCostVendor": "Robinhood",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Tastytrade": {
          "monthlyUsd": 100.0,
          "annualUsd": 1200.0,
          "plan": "tastytrade stock and ETF options",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Schwab": {
          "monthlyUsd": 130.0,
          "annualUsd": 1560.0,
          "plan": "Schwab online options",
          "savingsVsSubjectMonthlyUsd": -30.0,
          "savingsVsSubjectAnnualUsd": -360.0
        },
        "Robinhood": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Robinhood options",
          "savingsVsSubjectMonthlyUsd": 100.0,
          "savingsVsSubjectAnnualUsd": 1200.0
        },
        "Webull": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Webull options",
          "savingsVsSubjectMonthlyUsd": 100.0,
          "savingsVsSubjectAnnualUsd": 1200.0
        }
      }
    },
    {
      "scenario": "500 options contracts opened and closed in a month",
      "lowestCostVendor": "Robinhood",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Tastytrade": {
          "monthlyUsd": 500.0,
          "annualUsd": 6000.0,
          "plan": "tastytrade stock and ETF options",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Schwab": {
          "monthlyUsd": 650.0,
          "annualUsd": 7800.0,
          "plan": "Schwab online options",
          "savingsVsSubjectMonthlyUsd": -150.0,
          "savingsVsSubjectAnnualUsd": -1800.0
        },
        "Robinhood": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Robinhood options",
          "savingsVsSubjectMonthlyUsd": 500.0,
          "savingsVsSubjectAnnualUsd": 6000.0
        },
        "Webull": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Webull options",
          "savingsVsSubjectMonthlyUsd": 500.0,
          "savingsVsSubjectAnnualUsd": 6000.0
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "Tastytrade",
      "Schwab",
      "Robinhood",
      "Webull",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "20 options contracts opened and closed in a month",
        "$20.00/mo",
        "$26.00/mo",
        "$0.00/mo",
        "$0.00/mo",
        "Robinhood ($0.00/mo)"
      ],
      [
        "100 options contracts opened and closed in a month",
        "$100.00/mo",
        "$130.00/mo",
        "$0.00/mo",
        "$0.00/mo",
        "Robinhood ($0.00/mo)"
      ],
      [
        "500 options contracts opened and closed in a month",
        "$500.00/mo",
        "$650.00/mo",
        "$0.00/mo",
        "$0.00/mo",
        "Robinhood ($0.00/mo)"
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
### `reports/alternatives-daily/2026-12-11/mindmap/research/sources/tastytrade-vendors.json`
```
{
  "retrievedAt": "2026-12-11T00:00:00Z",
  "subject": "Tastytrade",
  "officialUrl": "https://tastytrade.com/pricing/",
  "vendors": [
    {
      "name": "Tastytrade",
      "planName": "tastytrade stock and ETF options",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 1.0,
      "bestFit": "active options and futures traders who place larger multi-contract trades",
      "notes": "$1 per contract to open stock and ETF options with a $10 maximum per leg and $0 to close; $0 stock and ETF commissions; futures $0.75 to $1.25 per contract each way; crypto 1% or 0.75% for BTC and ETH; margin 6.75% flat (Base Rate minus 3.25%) for qualifying accounts; exchange, clearing and regulatory fees still apply; cost for 10-contract single-leg opens is $20 for 20 contracts, $100 for 100 and $500 for 500",
      "limits": "",
      "sourceUrl": "https://tastytrade.com/pricing/",
      "modeled": true
    },
    {
      "name": "Schwab",
      "planName": "Schwab online options",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 1.3,
      "bestFit": "investors who want one broker for stocks, options and banking with a $0.65 contract fee",
      "notes": "$0 online equity commissions and $0 base options commission plus $0.65 per contract; $0.65 on both opening and closing is $1.30 per contract round trip, so $26 for 20 contracts, $130 for 100 and $650 for 500",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/pricing",
      "modeled": true
    },
    {
      "name": "Robinhood",
      "planName": "Robinhood options",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want no per-contract fee on stock and ETF options",
      "notes": "No contract fees or commissions for all stock and ETF options per its options page; index options carry a separate low contract fee; regulatory fees still apply",
      "limits": "",
      "sourceUrl": "https://robinhood.com/us/en/about/options/",
      "modeled": true
    },
    {
      "name": "Webull",
      "planName": "Webull options",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want $0 commission stocks, ETFs and options",
      "notes": "No commissions for stocks, ETFs and options listed on U.S. exchanges; $0.50 per contract fee for certain index option trades; regulatory and exchange pass-through fees apply",
      "limits": "",
      "sourceUrl": "https://www.webull.com/pricing",
      "modeled": true
    },
    {
      "name": "Interactive Brokers",
      "planName": "IBKR Pro and IBKR Lite",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "investors who want global market access and lower margin rates",
      "notes": "Options commission from USD 0.25 to USD 0.65 per contract by premium on the IBKR Pro schedule for up to 10,000 contracts a month; margin loans start at USD 4.64% and USD 3.64% interest on uninvested cash; $0 commissions on US stocks and ETFs with IBKR Lite",
      "limits": "",
      "sourceUrl": "https://www.interactivebrokers.c
```
### `reports/alternatives-daily/2026-12-11/mindmap/research/sources/tastytrade-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-11T16:37:11Z",
  "route": "/alternatives/tastytrade/",
  "subject": "Tastytrade",
  "officialUrl": "https://tastytrade.com/pricing/",
  "vendors": [
    {
      "name": "Tastytrade",
      "planName": "tastytrade stock and ETF options",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 1.0,
      "bestFit": "active options and futures traders who place larger multi-contract trades",
      "notes": "$1 per contract to open stock and ETF options with a $10 maximum per leg and $0 to close; $0 stock and ETF commissions; futures $0.75 to $1.25 per contract each way; crypto 1% or 0.75% for BTC and ETH; margin 6.75% flat (Base Rate minus 3.25%) for qualifying accounts; exchange, clearing and regulatory fees still apply; cost for 10-contract single-leg opens is $20 for 20 contracts, $100 for 100 and $500 for 500",
      "limits": "",
      "sourceUrl": "https://tastytrade.com/pricing/",
      "modeled": true
    },
    {
      "name": "Schwab",
      "planName": "Schwab online options",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 1.3,
      "bestFit": "investors who want one broker for stocks, options and banking with a $0.65 contract fee",
      "notes": "$0 online equity commissions and $0 base options commission plus $0.65 per contract; $0.65 on both opening and closing is $1.30 per contract round trip, so $26 for 20 contracts, $130 for 100 and $650 for 500",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/pricing",
      "modeled": true
    },
    {
      "name": "Robinhood",
      "planName": "Robinhood options",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want no per-contract fee on stock and ETF options",
      "notes": "No contract fees or commissions for all stock and ETF options per its options page; index options carry a separate low contract fee; regulatory fees still apply",
      "limits": "",
      "sourceUrl": "https://robinhood.com/us/en/about/options/",
      "modeled": true
    },
    {
      "name": "Webull",
      "planName": "Webull options",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "people who want $0 commission stocks, ETFs and options",
      "notes": "No commissions for stocks, ETFs and options listed on U.S. exchanges; $0.50 per contract fee for certain index option trades; regulatory and exchange pass-through fees apply",
      "limits": "",
      "sourceUrl": "https://www.webull.com/pricing",
      "modeled": true
    },
    {
      "name": "Interactive Brokers",
      "planName": "IBKR Pro and IBKR Lite",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "investors who want global market access and lower margin rates",
      "notes": "Options commission from USD 0.25 to USD 0.65 per contract by premium on the IBKR Pro schedule for up to 10,000 contracts a month; margin loans start at USD 4.64% and USD 3.64% interest on uninvested cash; $0 commissions on US stocks and ETFs with IBKR Lite",
      "limits": "",
      "sourceUrl": "https://www.interactivebrokers.com/en/pricing/commissions-options.php",
      "modeled": false
    },
    {
      "name": "Fidelity",
      "planName": "Fidelity online options",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "investors who want a large full-service broker with $0 stock and ETF commissions",
      "notes": "$0 commissions for online US stock, ETF and option trades with option contract fees applying; buy-to-close orders of $0.65 or less carry $0 contract fee; $0 for US Treasuries at auction and secondary online",
      "limits": "",
      "sourceUrl": "https://www.fidelity.com/trading/commissions-margin-rates",
      "modeled": false
    }
  ],
  "scenarios": [
    {
      "name": "20 options contracts opened and closed in a month",
      "seats": 1,
      "monthlyVolume": 20
    },
    {
      "name": "100 options contracts opened and closed in a
```
