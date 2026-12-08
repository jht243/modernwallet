# Approved Page Assignment: `/alternatives/firstrade/` (`firstrade`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Firstrade Alternatives: Trading Fees Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Firstrade for stock and options trading? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Charles Schwab, Fidelity, Merrill Edge, Webull and Interactive Brokers are Firstrade alternatives. Firstrade charges $0 per options contract and $0 commission on stocks and ETFs, while Schwab, Fidelity and Merrill Edge each charge $0.65 per options contract, which is $65 a month at 100 contracts and $325 at 500.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "firstrade alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"firstrade alternatives\" checked 2026-12-08."
- **Why New Page / Angle:** No existing site route covers /alternatives/firstrade/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "Charles Schwab, Fidelity, Merrill Edge, Webull and Interactive Brokers are Firstrade alternatives. Firstrade charges $0 per options contract and $0 commission on stocks and ETFs, while Schwab, Fidelity and Merrill Edge each charge $0.65 per options contract, which is $65 a month at 100 contracts and $325 at 500."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/firstrade/" --note "<fresh 2-sentence quote>"`.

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
    "route": "/freelance-rate/day-rate-calculator",
    "title": "Day Rate Calculator: What to Charge Per Day",
    "placementInstruction": "Link and call out `/freelance-rate/day-rate-calculator` (Day Rate Calculator: What to Charge Per Day) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-036",
    "publicDescription": "A construction-focused legal and risk-management client",
    "relationship": "Client projects",
    "topic": "Construction & legal workflows",
    "workSummary": "Subcontractor-risk data, contract-document analysis and an expert knowledge library with agents that assemble risk advice. Code, specifications and project notes exist.",
    "possibleUses": "Combining company facts, contracts and reference knowledge; document hierarchy; risk flags and human-reviewed recommendations.",
    "limits": "Use the verified contracting party and delivered work. A person’s employer is not automatically the client for every project they commission.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A construction-focused legal and risk-management client, we saw this exact workflow bottleneck around construction & legal workflows...\" or \"As we saw working with A construction-focused legal and risk-management client, a tool like this fits best when...\"",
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
1. **Best Firstrade Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Charles Schwab: Pricing, Caps, and Tradeoffs vs. Firstrade** — Verified Charles Schwab tiers, hard limits, ideal fit, and where Firstrade still wins
3. **Fidelity: Pricing, Caps, and Tradeoffs vs. Firstrade** — Verified Fidelity tiers, hard limits, ideal fit, and where Firstrade still wins
4. **Merrill Edge: Pricing, Caps, and Tradeoffs vs. Firstrade** — Verified Merrill Edge tiers, hard limits, ideal fit, and where Firstrade still wins
5. **Webull: Pricing, Caps, and Tradeoffs vs. Firstrade** — Verified Webull tiers, hard limits, ideal fit, and where Firstrade still wins
6. **Interactive Brokers: Pricing, Caps, and Tradeoffs vs. Firstrade** — Verified Interactive Brokers tiers, hard limits, ideal fit, and where Firstrade still wins
7. **How to Choose a Firstrade Alternative** — Concrete buyer decision criteria and hidden overage traps
8. **When Firstrade Is Still the Better Fit** — Explicit counterexample and retention scenarios
9. **Who This Is Not For** — Clear scope boundaries
10. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/firstrade/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/firstrade/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/firstrade/",
  "readerQuestion": "What can I use instead of Firstrade for stock and options trading? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/approval-manifest.json",
      "sha256": "02cc1910799d0757912ea1d5790d81d85512176bcfe7f245280de6cfc8717960"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/chart-review.json",
      "sha256": "745fea5059364857e3ad872437eceb34c610d6d6e515274d20a235c05d6b012f"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Firstrade options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Firstrade, Charles Schwab, Fidelity.",
  "finding": "Charles Schwab, Fidelity, Merrill Edge, Webull and Interactive Brokers are Firstrade alternatives. Firstrade charges $0 per options contract and $0 commission on stocks and ETFs, while Schwab, Fidelity and Merrill Edge each charge $0.65 per options contract, which is $65 a month at 100 contracts and $325 at 500.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-08.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Firstrade, Charles Schwab, Fidelity shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "Firstrade is not the lowest-cost choice for every trade: its broker-assisted orders cost $19.95 (options $19.95 plus $0.50 a contract), primary market CDs cost $30, and Treasury and bond trades are on a net yield basis with a markup or markdown. Webull also charges $0 on U.S. options (index options $0.50 a contract), and at 20 contracts a month the $0.65 fee is only $13, or $156 a year, so options volume alone may not decide the choice.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/firstrade/cases.json",
    "sha256": "24b1eadd78fe2032163f67069a0d5c8ca95ca2dbffcca98b8bb80d311ca536be"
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
      "scope": "Verified public self-serve pricing across 5 of 6 compared options on 2026-12-08.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/firstrade/public-comparison-plan.json",
        "sha256": "74e3bdb15577e855ee6ebf7327d70b02b97eefd7aae3528bfa0dd02f37f591a1"
      },
      "coveredItems": [
        "Firstrade",
        "Charles Schwab",
        "Fidelity",
        "Merrill Edge",
        "Webull"
      ],
      "excludedItems": {
        "Interactive Brokers": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Firstrade",
          "url": "https://www.firstrade.com/content/en-us/pricing",
          "checkedAt": "2026-12-08T16:44:33Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/firstrade-benchmark-vendors.json",
            "sha256": "fabb26de63e97e0122d5244057c91c41d7aa557400f1cda963d152deb276de43"
          },
          "extractedFacts": "Firstrade (Online trading): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Charles Schwab",
          "url": "https://www.schwab.com/pricing",
          "checkedAt": "2026-12-08T16:44:33Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/firstrade-benchmark-vendors.json",
            "sha256": "fabb26de63e97e0122d5244057c91c41d7aa557400f1cda963d152deb276de43"
          },
          "extractedFacts": "Charles Schwab (Schwab online trading): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Fidelity",
          "url": "https://www.fidelity.com/trading/commissions-margin-rates",
          "checkedAt": "2026-12-08T16:44:33Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/firstrade-benchmark-vendors.json",
            "sha256": "fabb26de63e97e0122d5244057c91c41d7aa557400f1cda963d152deb276de43"
          },
          "extractedFacts": "Fidelity (Fidelity online trading): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Merrill Edge",
          "url": "https://www.merrilledge.com/pricing",
          "checkedAt": "2026-12-08T16:44:33Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/firstrade-benchmark-vendors.json",
            "sha256": "fabb26de63e97e0122d5244057c91c41d7aa557400f1cda963d152deb276de43"
          },
          "extractedFacts": "Merrill Edge (Merrill Edge Self-Directed): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Webull",
          "url": "https://www.webull.com/pricing",
          "checkedAt": "2026-12-08T16:44:33Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/firstrade-benchmark-vendors.json",
            "sha256": "fabb26de63e97e0122d5244057c91c41d7aa557400f1cda963d152deb276de43"
          },
          "extractedFacts": "Webull (Webull trading): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/research/sources/firstrade-benchmark-vendors.json",
      "sha256": "fabb26de63e97e0122d5244057c91c41d7aa557400f1cda963d152deb276de43"
    },
    {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/firstrade/benchmark-inputs.json",
      "sha256": "4886a7b366d1dc25adf9388f591ffa240b0c3d1e4acdeb4898e7b264ff55edf1"
    },
    {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/firstrade/public-comparison-plan.json",
      "sha256": "74e3bdb15577e855ee6ebf7327d70b02b97eefd7aae3528bfa0dd02f37f591a1"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-08/mindmap/evidence/firstrade/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/firstrade/model.py",
      "sha256": "f96a4f10d0e9d70211fb1983f91c1961d2af8927a6ad2c93dbf22872903e54f7"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/firstrade/benchmark-inputs.json",
        "sha256": "4886a7b366d1dc25adf9388f591ffa240b0c3d1e4acdeb4898e7b264ff55edf1"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-08/mindmap/evidence/firstrade/output.json",
      "sha256": "4a8ab8c9719eba71ef80113a54b18b753f6eedf4952bf1ca9631b030d64be9cd"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Firstrade",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Firstrade"
  ],
  "scenarios": [
    {
      "scenario": "20 options contracts a month",
      "lowestCostVendor": "Firstrade",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Firstrade": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Online trading",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Charles Schwab": {
          "monthlyUsd": 13.0,
          "annualUsd": 156.0,
          "plan": "Schwab online trading",
          "savingsVsSubjectMonthlyUsd": -13.0,
          "savingsVsSubjectAnnualUsd": -156.0
        },
        "Fidelity": {
          "monthlyUsd": 13.0,
          "annualUsd": 156.0,
          "plan": "Fidelity online trading",
          "savingsVsSubjectMonthlyUsd": -13.0,
          "savingsVsSubjectAnnualUsd": -156.0
        },
        "Merrill Edge": {
          "monthlyUsd": 13.0,
          "annualUsd": 156.0,
          "plan": "Merrill Edge Self-Directed",
          "savingsVsSubjectMonthlyUsd": -13.0,
          "savingsVsSubjectAnnualUsd": -156.0
        },
        "Webull": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Webull trading",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        }
      }
    },
    {
      "scenario": "100 options contracts a month",
      "lowestCostVendor": "Firstrade",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Firstrade": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Online trading",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Charles Schwab": {
          "monthlyUsd": 65.0,
          "annualUsd": 780.0,
          "plan": "Schwab online trading",
          "savingsVsSubjectMonthlyUsd": -65.0,
          "savingsVsSubjectAnnualUsd": -780.0
        },
        "Fidelity": {
          "monthlyUsd": 65.0,
          "annualUsd": 780.0,
          "plan": "Fidelity online trading",
          "savingsVsSubjectMonthlyUsd": -65.0,
          "savingsVsSubjectAnnualUsd": -780.0
        },
        "Merrill Edge": {
          "monthlyUsd": 65.0,
          "annualUsd": 780.0,
          "plan": "Merrill Edge Self-Directed",
          "savingsVsSubjectMonthlyUsd": -65.0,
          "savingsVsSubjectAnnualUsd": -780.0
        },
        "Webull": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Webull trading",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        }
      }
    },
    {
      "scenario": "500 options contracts a month",
      "lowestCostVendor": "Firstrade",
      "lowestMonthlyUsd": 0.0,
      "quotes": {
        "Firstrade": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Online trading",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Charles Schwab": {
          "monthlyUsd": 325.0,
          "annualUsd": 3900.0,
          "plan": "Schwab online trading",
          "savingsVsSubjectMonthlyUsd": -325.0,
          "savingsVsSubjectAnnualUsd": -3900.0
        },
        "Fidelity": {
          "monthlyUsd": 325.0,
          "annualUsd": 3900.0,
          "plan": "Fidelity online trading",
          "savingsVsSubjectMonthlyUsd": -325.0,
          "savingsVsSubjectAnnualUsd": -3900.0
        },
        "Merrill Edge": {
          "monthlyUsd": 325.0,
          "annualUsd": 3900.0,
          "plan": "Merrill Edge Self-Directed",
          "savingsVsSubjectMonthlyUsd": -325.0,
          "savingsVsSubjectAnnualUsd": -3900.0
        },
        "Webull": {
          "monthlyUsd": 0.0,
          "annualUsd": 0.0,
          "plan": "Webull trading",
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
      "Firstrade",
      "Charles Schwab",
      "Fidelity",
      "Merrill Edge",
      "Webull",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "20 options contracts a month",
        "$0.00/mo",
        "$13.00/mo",
        "$13.00/mo",
        "$13.00/mo",
        "$0.00/mo",
        "Firstrade ($0.00/mo)"
      ],
      [
        "100 options contracts a month",
        "$0.00/mo",
        "$65.00/mo",
        "$65.00/mo",
        "$65.00/mo",
        "$0.00/mo",
        "Firstrade ($0.00/mo)"
      ],
      [
        "500 options contracts a month",
        "$0.00/mo",
        "$325.00/mo",
        "$325.00/mo",
        "$325.00/mo",
        "$0.00/mo",
        "Firstrade ($0.00/mo)"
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
### `reports/alternatives-daily/2026-12-08/mindmap/research/sources/firstrade-vendors.json`
```
{
  "retrievedAt": "2026-12-08T00:00:00Z",
  "subject": "Firstrade",
  "officialUrl": "https://www.firstrade.com/",
  "vendors": [
    {
      "name": "Firstrade",
      "planName": "Online trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "self-directed traders who want $0 stock and options contract fees",
      "notes": "$0 commission on online stocks, ETFs and options with $0 contract fees and $0 exercise and assignment fees; mutual funds free; no minimums and no inactivity fees; broker-assisted orders $19.95 for stocks and ETFs, options $19.95 plus $0.50 per contract; Primary market CDs $30; Treasuries and bonds on a net yield basis; short-term mutual fund redemption fee $19.95; SEC fee $20.60 per million dollars on sells as of April 6, 2026; Options Regulatory Fee $0.02 per contract (Apex Clearing); SIPC coverage up to $500,000 plus an additional policy up to $37.5 million; extended hours 7am to 8pm ET weekdays and overnight 8pm to 4am ET Sunday to Friday",
      "limits": "",
      "sourceUrl": "https://www.firstrade.com/content/en-us/pricing",
      "modeled": true
    },
    {
      "name": "Charles Schwab",
      "planName": "Schwab online trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "investors who want one firm for trading, banking and research",
      "notes": "$0 online stock trades and $0 base commission plus $0.65 per options contract; $0.65 per contract plus a $25 service charge for broker-assisted options; futures options $2.25 per contract",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/pricing",
      "modeled": true
    },
    {
      "name": "Fidelity",
      "planName": "Fidelity online trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "investors who want Fidelity funds and research with $0 stock trades",
      "notes": "$0 commissions for online U.S. stock and ETF trades; options $0 commission with a $0.65 per contract fee (buy-to-close orders of $0.65 or less are $0); Fidelity funds $0; no-transaction-fee non-Fidelity funds $0",
      "limits": "",
      "sourceUrl": "https://www.fidelity.com/trading/commissions-margin-rates",
      "modeled": true
    },
    {
      "name": "Merrill Edge",
      "planName": "Merrill Edge Self-Directed",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "investors who want Bank of America and Merrill account bundling",
      "notes": "Unlimited $0 online stock and ETF trades with no trade or balance minimums; unlimited $0 online option trades with $0.65 per contract fee",
      "limits": "",
      "sourceUrl": "https://www.merrilledge.com/pricing",
      "modeled": true
    },
    {
      "name": "Webull",
      "planName": "Webull trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "traders who want $0 commissions on U.S. stocks, ETFs and options on mobile",
      "notes": "$0 commission on stocks, ETFs and options listed on U.S. exchanges; $0.50 per co
```
### `reports/alternatives-daily/2026-12-08/mindmap/research/sources/firstrade-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-08T16:44:33Z",
  "route": "/alternatives/firstrade/",
  "subject": "Firstrade",
  "officialUrl": "https://www.firstrade.com/",
  "vendors": [
    {
      "name": "Firstrade",
      "planName": "Online trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "self-directed traders who want $0 stock and options contract fees",
      "notes": "$0 commission on online stocks, ETFs and options with $0 contract fees and $0 exercise and assignment fees; mutual funds free; no minimums and no inactivity fees; broker-assisted orders $19.95 for stocks and ETFs, options $19.95 plus $0.50 per contract; Primary market CDs $30; Treasuries and bonds on a net yield basis; short-term mutual fund redemption fee $19.95; SEC fee $20.60 per million dollars on sells as of April 6, 2026; Options Regulatory Fee $0.02 per contract (Apex Clearing); SIPC coverage up to $500,000 plus an additional policy up to $37.5 million; extended hours 7am to 8pm ET weekdays and overnight 8pm to 4am ET Sunday to Friday",
      "limits": "",
      "sourceUrl": "https://www.firstrade.com/content/en-us/pricing",
      "modeled": true
    },
    {
      "name": "Charles Schwab",
      "planName": "Schwab online trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "investors who want one firm for trading, banking and research",
      "notes": "$0 online stock trades and $0 base commission plus $0.65 per options contract; $0.65 per contract plus a $25 service charge for broker-assisted options; futures options $2.25 per contract",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/pricing",
      "modeled": true
    },
    {
      "name": "Fidelity",
      "planName": "Fidelity online trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "investors who want Fidelity funds and research with $0 stock trades",
      "notes": "$0 commissions for online U.S. stock and ETF trades; options $0 commission with a $0.65 per contract fee (buy-to-close orders of $0.65 or less are $0); Fidelity funds $0; no-transaction-fee non-Fidelity funds $0",
      "limits": "",
      "sourceUrl": "https://www.fidelity.com/trading/commissions-margin-rates",
      "modeled": true
    },
    {
      "name": "Merrill Edge",
      "planName": "Merrill Edge Self-Directed",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.65,
      "bestFit": "investors who want Bank of America and Merrill account bundling",
      "notes": "Unlimited $0 online stock and ETF trades with no trade or balance minimums; unlimited $0 online option trades with $0.65 per contract fee",
      "limits": "",
      "sourceUrl": "https://www.merrilledge.com/pricing",
      "modeled": true
    },
    {
      "name": "Webull",
      "planName": "Webull trading",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "traders who want $0 commissions on U.S. stocks, ETFs and options on mobile",
      "notes": "$0 commission on stocks, ETFs and options listed on U.S. exchanges; $0.50 per contract fee on certain index option trades; regulatory fees pass through; cash and margin brokerage accounts and IRAs",
      "limits": "",
      "sourceUrl": "https://www.webull.com/pricing",
      "modeled": true
    },
    {
      "name": "Interactive Brokers",
      "planName": "IBKR Lite",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "active traders who want global markets and low margin rates",
      "notes": "IBKR Lite: $0 commissions on U.S. stocks and ETFs; options on IBKR Lite are charged a fixed per-contract rate on the first 1,000 U.S. option contracts a month, then the IBKR Pro tiered options schedule; USD 3.38% on uninvested cash and margin loans from 4.38% as published; no account minimums",
      "limits": "",
      "sourceUrl": "https://www.interactivebrokers.com/en/pricing/commissions-stocks.php",
      "modeled":
```
### `reports/alternatives-daily/2026-12-08/mindmap/research/sources/better-mortgage-vendors.json`
```
{
  "retrievedAt": "2026-12-08T00:00:00Z",
  "subject": "Better Mortgage",
  "officialUrl": "https://better.com/",
  "vendors": [
    {
      "name": "Better Mortgage",
      "planName": "Home purchase and home equity",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who want to apply online and compare a personalized quote",
      "notes": "Mortgage rates and fees are quote-based with no public price; the static pages publish no origination fee or minimum purchase down payment. Home equity: HELOC and home equity loan from $50,000 to $500,000, minimum credit score 680, borrow up to 90% of home value, primary residence, second home or investment property; a HELOC requires drawing at least $50,000 or 75% of the credit limit, whichever is greater, at funding; published home equity loan example: $100,000 30-year fixed at 8.625% (8.705% APR) with 0.7 point ($730.10) paid at closing and a $777 monthly payment; HELOC not available in TX, home equity loan not available in MN; the rates page example: $350,000 30-year fixed at 6% is $2,098 a month and at 5.5% is $1,987 a month for principal and interest.",
      "limits": "",
      "sourceUrl": "https://better.com/home-equity",
      "modeled": false
    },
    {
      "name": "SoFi",
      "planName": "Conforming purchase loan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "first-time buyers who want a published origination fee and a 3% down option",
      "notes": "Minimum 3% down payment for qualifying first-time homebuyers and 5% minimum for other borrowers on conforming loans; PMI required above 80% loan-to-value; FHA minimum down payment 3.5%; standard origination fee $1,495 with a one-time $500 member discount and a further $500 discount for SoFi Plus, direct deposit or $5,000 in qualifying deposits (no origination fee on VA loans or any home loan in Texas); minimum loan amount $75,000; average purchase close of 32 days as SoFi reports; down payment at 3% is $3,000 per $100,000 of price; cash down at 3%: $6,000 on a $200,000 home, $12,000 on $400,000, $18,000 on $600,000; at SoFi's 5% minimum for other borrowers: $10,000, $20,000, $30,000; at FHA 3.5%: $7,000, $14,000, $21,000",
      "limits": "",
      "sourceUrl": "https://www.sofi.com/home-loans/",
      "modeled": false
    },
    {
      "name": "Chase",
      "planName": "Home lending",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "borrowers who already bank with Chase and want a branch option",
      "notes": "Down payments as low as 3%; FHA and VA loans offered; rate, points and APR depend on state, loan amount, loan type, occupancy, loan-to-value and credit score; down payment at 3% is $3,000 per $100,000 of price; cash down at 3%: $6,000 on a $200,000 home, $12,000 on $400,000, $18,000 on $600,000",
      "limits": "",
      "sourceUrl": "https://www.chase.com/personal/mortgage",
      "modeled": false
    },
    {
      "name": "Navy Federal",
      "planName": "VA and conventional mortgage",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "military member
```
