# Approved Page Assignment: `/alternatives/public-com/` (`public-com`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `alternatives`
- **Title:** Public.com Alternatives: Margin Rates and Fees Compared
- **Page Type / Format / Medium:** comparison | comparison | structured comparison table with scenario cost model
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What can I use instead of Public.com for investing and margin? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Moomoo, Fidelity, Charles Schwab, Webull, Firstrade, Interactive Brokers and Robinhood are Public.com alternatives. Public publishes a 5.15% base margin rate on balances up to $50,000 as of December 10, 2026, which is $42.92 a month on a $10,000 loan, against $56.67 at Moomoo's 6.8% and $100.62 at Fidelity's 12.075%.
- **Answer Placement (Col 12):** Section 1 (opening sentence)

## Demand & Differentiation Context
- **Problem / Gap:** Readers searching "public.com alternatives" lack verified 2026 plan caps and switching break-even math.
- **Keyword Evidence:** "Validated backlog query \"public.com alternatives\" checked 2026-12-10."
- **Why New Page / Angle:** No existing site route covers /alternatives/public-com/; verified deduplication against published pages and sitemap.
- **Intent-Based Our Takeaway:** "Moomoo, Fidelity, Charles Schwab, Webull, Firstrade, Interactive Brokers and Robinhood are Public.com alternatives. Public publishes a 5.15% base margin rate on balances up to $50,000 as of December 10, 2026, which is $42.92 a month on a $10,000 loan, against $56.67 at Moomoo's 6.8% and $100.62 at Fidelity's 12.075%."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/public-com/" --note "<fresh 2-sentence quote>"`.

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
1. **Best Public.com Alternatives by Team Workload** — Direct switching map + 3-scenario monthly/annual break-even cost model and counterexample
2. **Moomoo: Pricing, Caps, and Tradeoffs vs. Public.com** — Verified Moomoo tiers, hard limits, ideal fit, and where Public.com still wins
3. **Fidelity: Pricing, Caps, and Tradeoffs vs. Public.com** — Verified Fidelity tiers, hard limits, ideal fit, and where Public.com still wins
4. **Charles Schwab: Pricing, Caps, and Tradeoffs vs. Public.com** — Verified Charles Schwab tiers, hard limits, ideal fit, and where Public.com still wins
5. **Webull: Pricing, Caps, and Tradeoffs vs. Public.com** — Verified Webull tiers, hard limits, ideal fit, and where Public.com still wins
6. **Firstrade: Pricing, Caps, and Tradeoffs vs. Public.com** — Verified Firstrade tiers, hard limits, ideal fit, and where Public.com still wins
7. **Interactive Brokers: Pricing, Caps, and Tradeoffs vs. Public.com** — Verified Interactive Brokers tiers, hard limits, ideal fit, and where Public.com still wins
8. **How to Choose a Public.com Alternative** — Concrete buyer decision criteria and hidden overage traps
9. **When Public.com Is Still the Better Fit** — Explicit counterexample and retention scenarios
10. **Who This Is Not For** — Clear scope boundaries
11. **What Would Change Our Answer** — Specific vendor price or cap changes that would flip the verdict

## Approved Internal Outbound Links
- {"source": "/alternatives/public-com/", "target": "/alternatives", "section": "How to Choose", "anchor": "alternatives", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/alternatives.ts", "sha256": "b0abd7619030e9f484d93d2d56465a6d032bd984a3d9f244fda45dffdb09957b"}}
- {"source": "/alternatives/public-com/", "target": "/benefits-comparisons", "section": "How to Choose", "anchor": "benefits comparisons", "purpose": "Connect readers to broader site pricing and implementation benchmarks.", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-scout-intake-writer",
  "route": "/alternatives/public-com/",
  "readerQuestion": "What can I use instead of Public.com for investing and margin? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/approval-manifest.json",
      "sha256": "bca13bfc685a5874b802ee3ec5ef5f57f39f4a7ec0875f0c944ea3bd2bb1fac0"
    },
    "review": {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/chart-review.json",
      "sha256": "fdbe3d143a49486a2ff3241c5f78b5348723b6d4786e0a00dba4f3726f33576c"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "structured comparison table with scenario cost model",
    "placement": "Opening direct answer followed by comparison matrix and 3-scenario cost/break-even table",
    "reason": "Buyers comparing Public.com options need verifiable tier math and explicit break-even thresholds rather than generic prose.",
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
  "decisionGap": "Vendor pricing pages publish isolated tier or token numbers without normalizing multi-scenario workload caps, cache hits, or switching break-even math across Public.com, Moomoo, Fidelity.",
  "finding": "Moomoo, Fidelity, Charles Schwab, Webull, Firstrade, Interactive Brokers and Robinhood are Public.com alternatives. Public publishes a 5.15% base margin rate on balances up to $50,000 as of December 10, 2026, which is $42.92 a month on a $10,000 loan, against $56.67 at Moomoo's 6.8% and $100.62 at Fidelity's 12.075%.",
  "conditions": "Published USD self-serve pricing and API token rates verified as of 2026-12-10.",
  "whatWouldChange": "Any tier repricing, included-cap change, or cache-read rate cut among Public.com, Moomoo, Fidelity shifts the break-even crossover.",
  "method": "Deterministic 3-scenario seat, cap, and overage cost model over verified primary vendor pricing snapshots.",
  "units": "USD/month and USD/year",
  "limitations": "Excludes unpublished enterprise commits, custom volume discounts, and implementation labor.",
  "counterexample": "Public is not the lowest advertised margin rate at every size: Interactive Brokers shows margin loans starting at 4.38%, which would be $438 a year on $10,000 against Public's $515, though IBKR's page does not show the rate for a small balance. Skip a switch if you never borrow on margin, since Moomoo, Firstrade, Webull, Fidelity and Schwab each show $0 online stock commissions, and Public's options rebate of $0.06 to $0.18 per contract is the only feature the others do not match, against Schwab's $0.65 per options contract.",
  "caseSelection": {
    "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/public-com/cases.json",
    "sha256": "73bf241570c41d7bca1fe5fe96158fceb5005a9fb103a52ec670ec99e8fc5473"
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
      "scope": "Verified public self-serve pricing across 3 of 8 compared options on 2026-12-10.",
      "plan": {
        "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/public-com/public-comparison-plan.json",
        "sha256": "1a5db7d62ec6c04ba20f58fae01433fab99d190ac11fab9ab8bba9343d139cec"
      },
      "coveredItems": [
        "Public.com",
        "Moomoo",
        "Fidelity"
      ],
      "excludedItems": {
        "Charles Schwab": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Webull": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Firstrade": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Interactive Brokers": "Quote-based / custom enterprise pricing; no public self-serve rate.",
        "Robinhood": "Quote-based / custom enterprise pricing; no public self-serve rate."
      },
      "sources": [
        {
          "item": "Public.com",
          "url": "https://public.com/",
          "checkedAt": "2026-12-10T16:43:06Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-10/mindmap/research/sources/public-com-benchmark-vendors.json",
            "sha256": "23c479038e1d64eaa1ab6c5cf586e3ef218010b6193c02f8a69017ede7df44b3"
          },
          "extractedFacts": "Public.com (Public margin account): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Moomoo",
          "url": "https://www.moomoo.com/us",
          "checkedAt": "2026-12-10T16:43:06Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-10/mindmap/research/sources/public-com-benchmark-vendors.json",
            "sha256": "23c479038e1d64eaa1ab6c5cf586e3ef218010b6193c02f8a69017ede7df44b3"
          },
          "extractedFacts": "Moomoo (Moomoo Financial Inc. brokerage): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        },
        {
          "item": "Fidelity",
          "url": "https://www.fidelity.com/trading/commissions-margin-rates",
          "checkedAt": "2026-12-10T16:43:06Z",
          "snapshot": {
            "path": "reports/alternatives-daily/2026-12-10/mindmap/research/sources/public-com-benchmark-vendors.json",
            "sha256": "23c479038e1d64eaa1ab6c5cf586e3ef218010b6193c02f8a69017ede7df44b3"
          },
          "extractedFacts": "Fidelity (Fidelity brokerage): base=$0/mo, perSeat=$0/mo, includedVolume=0.0001."
        }
      ]
    }
  ],
  "sourceArtifacts": [
    {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/research/sources/public-com-benchmark-vendors.json",
      "sha256": "23c479038e1d64eaa1ab6c5cf586e3ef218010b6193c02f8a69017ede7df44b3"
    },
    {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/public-com/benchmark-inputs.json",
      "sha256": "c72551c75697bba5a2ee1b7c024e567bd054a328102fcb4043ab9afa67f709b3"
    },
    {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/public-com/public-comparison-plan.json",
      "sha256": "1a5db7d62ec6c04ba20f58fae01433fab99d190ac11fab9ab8bba9343d139cec"
    }
  ],
  "execution": {
    "command": [
      "python3",
      "reports/alternatives-daily/2026-12-10/mindmap/evidence/public-com/model.py"
    ],
    "code": {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/public-com/model.py",
      "sha256": "3ae2c2a89d8b8ce50e1ca54fe92549d2fbcc50cddbcc4c80185f980901ed5f6d"
    },
    "inputs": [
      {
        "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/public-com/benchmark-inputs.json",
        "sha256": "c72551c75697bba5a2ee1b7c024e567bd054a328102fcb4043ab9afa67f709b3"
      }
    ],
    "output": {
      "path": "reports/alternatives-daily/2026-12-10/mindmap/evidence/public-com/output.json",
      "sha256": "2f396bd151ff2657ca3799ec1d6601317082035d3e30a2b9adf9458bbaf1c867"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Populate `sections[0].table` (or `scenarioTable` on Vertical/Template pages) directly from `scenarioTable` below so every figure matches the verified benchmark.
```json
{
  "mode": "saas-tco",
  "subject": "Public.com",
  "scenarioCount": 3,
  "distinctScenarioWinners": [
    "Public.com"
  ],
  "scenarios": [
    {
      "scenario": "$5,000 on margin for a year",
      "lowestCostVendor": "Public.com",
      "lowestMonthlyUsd": 21.46,
      "quotes": {
        "Public.com": {
          "monthlyUsd": 21.46,
          "annualUsd": 257.52,
          "plan": "Public margin account",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Moomoo": {
          "monthlyUsd": 28.33,
          "annualUsd": 339.96,
          "plan": "Moomoo Financial Inc. brokerage",
          "savingsVsSubjectMonthlyUsd": -6.87,
          "savingsVsSubjectAnnualUsd": -82.44
        },
        "Fidelity": {
          "monthlyUsd": 50.31,
          "annualUsd": 603.72,
          "plan": "Fidelity brokerage",
          "savingsVsSubjectMonthlyUsd": -28.85,
          "savingsVsSubjectAnnualUsd": -346.2
        }
      }
    },
    {
      "scenario": "$10,000 on margin for a year",
      "lowestCostVendor": "Public.com",
      "lowestMonthlyUsd": 42.92,
      "quotes": {
        "Public.com": {
          "monthlyUsd": 42.92,
          "annualUsd": 515.04,
          "plan": "Public margin account",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Moomoo": {
          "monthlyUsd": 56.67,
          "annualUsd": 680.04,
          "plan": "Moomoo Financial Inc. brokerage",
          "savingsVsSubjectMonthlyUsd": -13.75,
          "savingsVsSubjectAnnualUsd": -165.0
        },
        "Fidelity": {
          "monthlyUsd": 100.62,
          "annualUsd": 1207.44,
          "plan": "Fidelity brokerage",
          "savingsVsSubjectMonthlyUsd": -57.7,
          "savingsVsSubjectAnnualUsd": -692.4
        }
      }
    },
    {
      "scenario": "$20,000 on margin for a year",
      "lowestCostVendor": "Public.com",
      "lowestMonthlyUsd": 85.83,
      "quotes": {
        "Public.com": {
          "monthlyUsd": 85.83,
          "annualUsd": 1029.96,
          "plan": "Public margin account",
          "savingsVsSubjectMonthlyUsd": 0.0,
          "savingsVsSubjectAnnualUsd": 0.0
        },
        "Moomoo": {
          "monthlyUsd": 113.33,
          "annualUsd": 1359.96,
          "plan": "Moomoo Financial Inc. brokerage",
          "savingsVsSubjectMonthlyUsd": -27.5,
          "savingsVsSubjectAnnualUsd": -330.0
        },
        "Fidelity": {
          "monthlyUsd": 201.25,
          "annualUsd": 2415.0,
          "plan": "Fidelity brokerage",
          "savingsVsSubjectMonthlyUsd": -115.42,
          "savingsVsSubjectAnnualUsd": -1385.04
        }
      }
    }
  ],
  "scenarioTable": {
    "caption": "Internal Plan & Workload Cost Model Across 3 Standardized Scenarios",
    "headers": [
      "Workload Scenario",
      "Public.com",
      "Moomoo",
      "Fidelity",
      "Lowest-Cost Pick"
    ],
    "rows": [
      [
        "$5,000 on margin for a year",
        "$21.46/mo",
        "$28.33/mo",
        "$50.31/mo",
        "Public.com ($21.46/mo)"
      ],
      [
        "$10,000 on margin for a year",
        "$42.92/mo",
        "$56.67/mo",
        "$100.62/mo",
        "Public.com ($42.92/mo)"
      ],
      [
        "$20,000 on margin for a year",
        "$85.83/mo",
        "$113.33/mo",
        "$201.25/mo",
        "Public.com ($85.83/mo)"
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
### `reports/alternatives-daily/2026-12-10/mindmap/research/sources/public-com-vendors.json`
```
{
  "retrievedAt": "2026-12-10T00:00:00Z",
  "subject": "Public.com",
  "officialUrl": "https://public.com/",
  "vendors": [
    {
      "name": "Public.com",
      "planName": "Public margin account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.004291666666666667,
      "bestFit": "investors who want a low published margin rate, options rebates and an IRA match",
      "notes": "Base margin rate 5.15% on balances up to $50,000, 5.00% from $50,001 to $100,000, 4.75% from $100,001 to $1 million, down to 4.20% above $50 million, per the page checked December 10, 2026; options rebate of $0.06 to $0.18 per stock or ETF contract; traditional and Roth IRAs with an uncapped 1% match on annual contributions; High-Yield Cash Account shown at 3.30% APY in the menu and 4.00% APY in the homepage banner, variable; margin interest at 5.15% is $21.46 a month on $5,000, $42.92 on $10,000 and $85.83 on $20,000",
      "limits": "",
      "sourceUrl": "https://public.com/",
      "modeled": true
    },
    {
      "name": "Moomoo",
      "planName": "Moomoo Financial Inc. brokerage",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.005666666666666667,
      "bestFit": "active traders who want a published $0 commission and a mid-range margin rate",
      "notes": "$0 commission on US stocks and ETFs; 6.8% margin rate, subject to change without notice; cash sweep 3.6% APY as of 09/18/2026 for new accounts with a promotional 8.1% APY for new users for 2 months on up to $20,000; margin interest at 6.8% is $28.33 a month on $5,000, $56.67 on $10,000 and $113.33 on $20,000",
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
      "notes": "$0 commissions for online US stock, ETF and option trades with option contract fees applying; no minimums to open an account; margin rate on a debit balance of $0 to $24,999 is an effective 12.075%, from a base rate of 10.825% effective since September 18, 2026, and 11.575% for $25,000 to $49,999; margin interest at 12.075% is $50.31 a month on $5,000, $100.62 on $10,000 and $201.25 on $20,000",
      "limits": "",
      "sourceUrl": "https://www.fidelity.com/trading/commissions-margin-rates",
      "modeled": true
    },
    {
      "name": "Charles Schwab",
      "planName": "Schwab brokerage",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "investors who want a large branch and phone-support firm",
      "notes": "$0 online equity trade commissions; $0.65 per options contract; no account or trade minimums; the margin rate is not shown in the page text checked December 10, 2026, so cost is not modeled",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/pricing",
      "modeled": false
    },
    {
      "name": "Webull",
      "planName": "Webull",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageU
```
### `reports/alternatives-daily/2026-12-10/mindmap/research/sources/public-com-benchmark-vendors.json`
```
{
  "retrievedAt": "2026-12-10T16:43:06Z",
  "route": "/alternatives/public-com/",
  "subject": "Public.com",
  "officialUrl": "https://public.com/",
  "vendors": [
    {
      "name": "Public.com",
      "planName": "Public margin account",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.004291666666666667,
      "bestFit": "investors who want a low published margin rate, options rebates and an IRA match",
      "notes": "Base margin rate 5.15% on balances up to $50,000, 5.00% from $50,001 to $100,000, 4.75% from $100,001 to $1 million, down to 4.20% above $50 million, per the page checked December 10, 2026; options rebate of $0.06 to $0.18 per stock or ETF contract; traditional and Roth IRAs with an uncapped 1% match on annual contributions; High-Yield Cash Account shown at 3.30% APY in the menu and 4.00% APY in the homepage banner, variable; margin interest at 5.15% is $21.46 a month on $5,000, $42.92 on $10,000 and $85.83 on $20,000",
      "limits": "",
      "sourceUrl": "https://public.com/",
      "modeled": true
    },
    {
      "name": "Moomoo",
      "planName": "Moomoo Financial Inc. brokerage",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0.005666666666666667,
      "bestFit": "active traders who want a published $0 commission and a mid-range margin rate",
      "notes": "$0 commission on US stocks and ETFs; 6.8% margin rate, subject to change without notice; cash sweep 3.6% APY as of 09/18/2026 for new accounts with a promotional 8.1% APY for new users for 2 months on up to $20,000; margin interest at 6.8% is $28.33 a month on $5,000, $56.67 on $10,000 and $113.33 on $20,000",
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
      "notes": "$0 commissions for online US stock, ETF and option trades with option contract fees applying; no minimums to open an account; margin rate on a debit balance of $0 to $24,999 is an effective 12.075%, from a base rate of 10.825% effective since September 18, 2026, and 11.575% for $25,000 to $49,999; margin interest at 12.075% is $50.31 a month on $5,000, $100.62 on $10,000 and $201.25 on $20,000",
      "limits": "",
      "sourceUrl": "https://www.fidelity.com/trading/commissions-margin-rates",
      "modeled": true
    },
    {
      "name": "Charles Schwab",
      "planName": "Schwab brokerage",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "investors who want a large branch and phone-support firm",
      "notes": "$0 online equity trade commissions; $0.65 per options contract; no account or trade minimums; the margin rate is not shown in the page text checked December 10, 2026, so cost is not modeled",
      "limits": "",
      "sourceUrl": "https://www.schwab.com/pricing",
      "modeled": false
    },
    {
      "name": "Webull",
      "planName": "Webull",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "self-directed traders who want no commissions on stocks, ETFs and options",
      "notes": "No commissions on stocks, ETFs and options listed on US exchanges; $0.50 per contract fee on certain index options; regulatory and exchange fees pass through; no margin rate is shown in the page text checked December 10, 2026, so cost is not modeled",
      "limits": "",
      "sourceUrl": "https://www.webull.com/pricing",
      "modeled": false
    },
    {
      "name": "Firstrade",
      "planName": "Firstrade",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 0,
      "bestFit": "investors who want $0 commissions and $0 options contract fees",
      "notes": "$0 commission and $0 options contract fees for online stocks, ETFs, options and mutual funds; no minimums and no inactivity fees; no margin ra
```
### `reports/alternatives-daily/2026-12-10/mindmap/research/sources/pocketguard-vendors.json`
```
{
  "retrievedAt": "2026-12-10T00:00:00Z",
  "subject": "PocketGuard",
  "officialUrl": "https://pocketguard.com/pricing",
  "vendors": [
    {
      "name": "PocketGuard",
      "planName": "PocketGuard Plus",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 6.2491666666666665,
      "bestFit": "people who want a low-priced budgeting app with bank sync, bill tracking and a 7-day trial",
      "notes": "Plus $74.99 billed yearly ($6.25 a month, shown as saving $81 a year), $12.99 a month billed monthly ($155.88 a year), or $149.99 lifetime; 7-day free trial; unlimited bank accounts; bank connectivity in the US, Canada and the UK; subscription tracking; debt payoff plan; no ads and no sale of data; prices as of December 10, 2026; cost on the annual plan is $74.99 for 1 year, $149.98 for 2 years and $224.97 for 3 years",
      "limits": "",
      "sourceUrl": "https://pocketguard.com/pricing",
      "modeled": true
    },
    {
      "name": "EveryDollar",
      "planName": "EveryDollar premium",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 6.665833333333333,
      "bestFit": "people who follow the Ramsey budgeting method and want a free manual version available",
      "notes": "Free version with no time limit; premium with bank connect, financial roadmap and expert coaching is $79.99 billed yearly ($6.67 a month) or $17.99 billed monthly after a 14-day free trial for new users; cost on the annual plan is $79.99 for 1 year, $159.98 for 2 years and $239.97 for 3 years",
      "limits": "",
      "sourceUrl": "https://www.ramseysolutions.com/ramseyplus/everydollar",
      "modeled": true
    },
    {
      "name": "Tiller",
      "planName": "Tiller",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 8.25,
      "bestFit": "people who want their bank data in Google Sheets or Microsoft Excel",
      "notes": "$99 a year after a 30-day free trial, then a further 30 days backed by a full refund; no ads; card not charged until the trial ends; cost is $99 for 1 year, $198 for 2 years and $297 for 3 years",
      "limits": "",
      "sourceUrl": "https://tiller.com/pricing",
      "modeled": true
    },
    {
      "name": "Monarch",
      "planName": "Monarch Core",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 8.3325,
      "bestFit": "households that want a shared view with a wide set of reports",
      "notes": "Core $99.99 a year or $14.99 a month; Plus $199.99 a year with forecasting, multiple income sources and deeper investment tools; 30% off the first year of annual Core with code WELCOME for new users, which the page says may expire at any time; cost on Core annual is $99.99 for 1 year, $199.98 for 2 years and $299.97 for 3 years",
      "limits": "",
      "sourceUrl": "https://www.monarch.com/pricing",
      "modeled": true
    },
    {
      "name": "YNAB",
      "planName": "YNAB annual plan",
      "baseMonthlyUsd": 0,
      "perSeatMonthlyUsd": 0,
      "includedVolume": 0.0001,
      "overageUnitSize": 1,
      "overageUsdPerUnit": 9.083333333333334,
      "bestFit": "people who want zero-based budgeting and a shared plan for up to six people",
     
```
