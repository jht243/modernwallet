# Approved Page Assignment: `/compare/sep-ira-vs-roth-ira/` (`sep-ira-vs-roth-ira`)
- **Action ID:** `A9` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** SEP IRA vs Roth IRA for Self-Employed Savers
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What kind of IRA should a self-employed person have, SEP or Roth? [PAA 3/6 on-topic; ac corroborated]
- **Working Answer (Col 11):** A SEP lets you defer tax on up to 25% of pay (employer-style contribution, no income cap); a Roth IRA takes after-tax money with a $7,500 limit for 2026 and income limits. You can fund both. Shape: pick with boundary.
- **Answer Placement (Col 12):** section 1: opening answer to the reader question

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1/3 comparison: 'sep ira vs roth ira' 1000/mo KD 10 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present.
- **Keyword Evidence:** "Primary 'sep ira vs roth ira' volume 1000/mo, KD 10; provider SEMRUSH (volume and KD), US database, checked 2026-12-07; Google Autocomplete corroborated live; file reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json."
- **Why New Page / Angle:** coverage_lookup (saved in research/coverage-lookup.txt) and slug scan of src/data found no dedicated page for this pairing at /compare/sep-ira-vs-roth-ira/; existing pages cover it in passing or are neighboring decisions (see inbound links). Recent commits name no page for this topic. Duplicate decision: KEEP, net-new.
- **Intent-Based Our Takeaway:** "Pick SEP to shelter large income now, Roth for tax-free withdrawals; many freelancers split between them."

## Eligible Internal & Testing Evidence Pool for Page Type `head-to-head-comparison` (Unranked — Choose Best Option or Combine Multiple)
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
  - Former U.S. Army Captain (Military Intelligence, 35D, 2009-2020): Horn of Africa political/economic/threat intelligence; trained 50+ Ugandan and 20+ Tanzanian military officers for Somalia and DRC deployments
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/sep-ira-vs-roth-ira/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/self-employment-tax/1099-tax-calculator",
    "title": "1099 Tax Calculator: Self-Employment and Income Tax",
    "placementInstruction": "Link and call out `/self-employment-tax/1099-tax-calculator` (1099 Tax Calculator: Self-Employment and Income Tax) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/investing/roth-ira-calculator",
    "title": "Roth IRA Calculator",
    "placementInstruction": "Link and call out `/investing/roth-ira-calculator` (Roth IRA Calculator) prominently near your top-half scenario table so readers can test their own numbers."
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
1. **Quick Answer** — Answer the reader question with the P1 number and unit
2. **SEP IRA vs Roth IRA for Self-Employed Savers Side by Side** — Structured comparison table of the decisive dimensions
3. **Three Scenarios Compared** — 180-240 word modeled 3-scenario block, top half, with table
4. **When to Walk Away** — Explicit walk-away counterexample and what would change our answer
5. **Our Takeaway** — Intent-based conclusion naming who it fits
6. **FAQ** — Remaining on-topic PAA questions verbatim

## Approved Internal Outbound Links
- {"source": "/compare/sep-ira-vs-roth-ira/", "target": "/sep-ira-solo-401k-contribution-calculator/", "section": "Contribution step", "anchor": "SEP IRA contribution calculator", "purpose": "Matched calculator", "inspection": {"path": "src/data/calculators.ts", "sha256": "9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a"}}
- {"source": "/compare/sep-ira-vs-roth-ira/", "target": "/compare/roth-ira-vs-traditional-ira/", "section": "Roth basics", "anchor": "Roth IRA vs traditional IRA", "purpose": "Roth detail", "inspection": {"path": "src/data/comparisons.ts", "sha256": "a3cd9fbb46167d5f98988e388604876421debc8c6fd9f12193ffb4fc9bffe85b"}}

## Reviewer Guardrails (Must Respect)
- F1 (medium): Source these from the FTC/CFPB pages (save to research/sources/ with URL and retrieval date) or omit; keep bank cashier's check fees as 'bank-specific'.
- F2 (medium): WRITE must save a deterministic script plus output beside the run, list inputs/assumptions on-page, mark rates and prices as illustrative assumptions (basis modeled), and compute every published figure from it. No TESTED label, no 'we tested' wording.
- F3 (medium): Add the named calculator links in WRITE; keep inbound links (2 per route) as inspected.
- F4 (medium): Use the Pub 560 self-employed calculation (effective rate 20 percent of net earnings after half of SE tax) only if Pub 560 is saved as a source; otherwise state 'up to 25 percent of eligible compensation, lower for owners' without a derived figure and omit the dollar cap. Quote Roth phase-outs from irs-2026-retirement-limits.txt.
- F5 (medium): Replace with a hook computed from the saved script (e.g. total interest and monthly payment for $50,000 under each path, stated term and rate assumptions), labelled illustrative. Do not state a breakeven rate unless the script derives it.
- F6 (low): No change this run. Carry into the next comparison cycle as an enrichment of /compare/1099-vs-w2/ (add classification section) rather than a new route; do not re-propose the slug as a new page.
- F7 (low): Record as deferred (not permanently dropped) in the comparison cache; retry sourcing next cycle. #11 growth-vs-value (KD46, thin sources) and #7 (exact duplicate) are sound drops.
- F1
- F2
- F3
- F4
- F5
- F6
- F7

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "writer-1",
  "route": "/compare/sep-ira-vs-roth-ira/",
  "readerQuestion": "What kind of IRA should a self-employed person have, SEP or Roth? [PAA 3/6 on-topic; ac corroborated]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/approval-manifest.json",
      "sha256": "3a10f09ffc6122c85cb218f9cd59014766585e759a294aacb7e99d086342de5e"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/chart-review.json",
      "sha256": "0bf4bd233ae7cbda9ee57380874cb79524b6d0f577a929384c5acdec55d56925"
    },
    "actionId": "A9"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer in section 1, table and 3-scenario model above the 40% mark",
    "reason": "Reader needs a decision between two defined options; a finite scenario table decides it faster than a widget",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Income cases answered by table; SEP calculator exists"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no changing sequence to explain"
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers cannot see how much a SEP can shelter versus a Roth IRA's $7,500 limit, or when the Roth's tax-free withdrawals beat the SEP deduction.",
  "finding": "For 2026 a Roth IRA caps at $7,500 and gives no deduction; a SEP-IRA allows employer contributions up to 25 percent of eligible compensation. At eligible compensation of $40,000, $80,000 and $160,000 the SEP cap is $10,000, $20,000 and $40,000, saving $2,200, $4,400 and $9,600 at 22%, 22% and 24%. Single Roth eligibility is full below $153,000 and phases out between $153,000 and $168,000. Per $7,500 of pre-tax SEP money at a 22% deduction, retirement-tax rates of 12%, 22% and 32% leave $6,600, $5,850 and $5,100 versus $5,850 in a Roth.",
  "conditions": "2026 IRS limits; eligible compensation is an input, not derived from net profit; single filer; federal only; marginal rates illustrative.",
  "whatWouldChange": "Employees (a SEP must cover eligible employees), a higher retirement tax rate, or Roth phase-out would change the pick.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/sep-ira-vs-roth-ira/cases.json",
    "sha256": "b373c4864ebd25484e900662504170c6fabd90e280dcc08003e0114055bdf8f5"
  },
  "caseDecisions": "Retrieved cases.json candidates reviewed: none has honest topical overlap with this consumer-finance question; no client or operator record is used or claimed.",
  "sourceArtifacts": [
    {
      "path": "reports/comparison-content-creator/2026-12-07-brief.md",
      "sha256": "95f25450fa2611e4790776a8ff1a0b7f34fa2fea0f8b8558fa1b34c864e61428"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/coverage-lookup.txt",
      "sha256": "99d35d89b2a3114aa17ddcb90c72d8765afb5c66b0663aa9d8dc0a787521d8d6"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json",
      "sha256": "47a40fd1ad2defc1deb9ea9f60cd9b81c345750ac089526eacb91836addfc9e0"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-sep-plan.txt",
      "sha256": "f3f3b3ca10770a9aabc215bff85b3a0261c4f64babecf06c80ae923b707e6faf"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-roth.txt",
      "sha256": "e557be0c530bed18fa81b125ee3621596dd0543b66a23ca6879dde71c98aae81"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-2026-retirement-limits.txt",
      "sha256": "d5d82046ffd30513636b57e01f2bede50f106da831f69033c80c3f65fda66861"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/serp/9.json",
      "sha256": "430ff60d4200d9bba6087202a6256c021109c6c469df8ddf0f32423eb16952fa"
    }
  ],
  "method": "SEP cap = 25% x eligible compensation; tax saved now = contribution x marginal rate; Roth value = after-tax dollars; rate flip = 7,500 x (1 - retirement rate).",
  "units": "USD; percent",
  "limitations": "Ignores growth, state tax, the net-profit-to-compensation conversion in Publication 560, employee contributions and partial Roth amounts.",
  "counterexample": "If you expect a 32% rate in retirement, $7,500 of SEP money leaves $5,100 after tax versus $5,850 in a Roth at the same take-home cost.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-comparison-run/evidence/sep-ira-vs-roth-ira/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/sep-ira-vs-roth-ira/model.py",
      "sha256": "bab3e56d91939d437b76580b07f8afee9f8390c9b446e465859c7676b02af3be"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-sep-plan.txt",
        "sha256": "f3f3b3ca10770a9aabc215bff85b3a0261c4f64babecf06c80ae923b707e6faf"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-roth.txt",
        "sha256": "e557be0c530bed18fa81b125ee3621596dd0543b66a23ca6879dde71c98aae81"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-2026-retirement-limits.txt",
        "sha256": "d5d82046ffd30513636b57e01f2bede50f106da831f69033c80c3f65fda66861"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/sep-ira-vs-roth-ira/output.json",
      "sha256": "afa53ff48cb036c2eaf0a660e882dc323e9b1332943aad36a1d408749e600860"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Ignores growth, state tax, the net-profit-to-compensation conversion in Publication 560, employee contributions and partial Roth amounts.",
    "publicMethod": "In our internal analysis, we modeled three scenarios from the cited sources using a saved deterministic script; inputs and assumptions are listed beside the table.",
    "placement": "Top-half section Three Scenarios Compared, repeated in Our Takeaway"
  },
  "takeaway": "Pick SEP to shelter large income now, Roth for tax-free withdrawals; many freelancers split between them.",
  "exclusions": "No TESTED label or testing claim; finance topics excluded from section G; no individualized advice.",
  "unknowns": "Bank terms, personal eligibility.",
  "selectedMedium": "text + comparison table"
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "assumptions": {
    "sep_cap_pct_of_eligible_compensation": 25,
    "roth_limit_2026_usd": 7500,
    "single_roth_phaseout_2026_usd": [
      153000,
      168000
    ],
    "note": "Eligible compensation is an input, not derived from net profit. Marginal rates 22% and 24% are illustrative. Single filer. Federal only."
  },
  "scenarios": {
    "s1": {
      "eligible_compensation_usd": 40000,
      "sep_max_contribution_usd": 10000.0,
      "marginal_rate_pct": 22,
      "sep_tax_saved_now_usd": 2200.0,
      "roth_limit_usd": 7500,
      "roth_eligibility_at_magi": "full",
      "roth_tax_saved_now_usd": 0,
      "roth_magi_assumed_usd": 40000
    },
    "s2": {
      "eligible_compensation_usd": 80000,
      "sep_max_contribution_usd": 20000.0,
      "marginal_rate_pct": 22,
      "sep_tax_saved_now_usd": 4400.0,
      "roth_limit_usd": 7500,
      "roth_eligibility_at_magi": "full",
      "roth_tax_saved_now_usd": 0,
      "roth_magi_assumed_usd": 80000
    },
    "s3": {
      "eligible_compensation_usd": 160000,
      "sep_max_contribution_usd": 40000.0,
      "marginal_rate_pct": 24,
      "sep_tax_saved_now_usd": 9600.0,
      "roth_limit_usd": 7500,
      "roth_eligibility_at_magi": "reduced (inside phase-out range)",
      "roth_tax_saved_now_usd": 0,
      "roth_magi_assumed_usd": 160000
    }
  },
  "rate_flip_per_7500": {
    "deduction_rate_now_pct": 22,
    "take_home_cost_usd": 5850.0,
    "cases": {
      "retirement_rate_12": {
        "sep_after_tax_value_usd": 6600.0,
        "roth_value_for_same_take_home_cost_usd": 5850.0
      },
      "retirement_rate_22": {
        "sep_after_tax_value_usd": 5850.0,
        "roth_value_for_same_take_home_cost_usd": 5850.0
      },
      "retirement_rate_32": {
        "sep_after_tax_value_usd": 5100.0,
        "roth_value_for_same_take_home_cost_usd": 5850.0
      }
    },
    "note": "Same take-home cost today. Values shown before any investment growth; growth multiplies both sides equally."
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/comparison-content-creator/2026-12-07-brief.md`
```
Source: comparison candidate miner for https://www.themodernwallet.com. Each item is an X-vs-Y, alternatives, successor-vs-predecessor or objective roundup candidate mined from entities this site already covers, and already checked against the site's pages: NEW = no page covers it; PARTIAL = an existing page covers it in passing (enrich that page, never a duplicate). Comparison rows use the `comparison table/database` format; roundups are objective and the business is never a ranked option (`.claude/commands/_roundup-blend.md` §3).
Unattended run: save the chart to `reports/mindmap-pass/2026-12-07-comparison.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.
Topic-selection priority: relevant organic-click growth; commercial value only breaks close ties.

Candidates (format=versus, segment=general):
1. NEW | APR vs APY | kw "apr vs apy" | slug apr-vs-apy
2. NEW | Tax credit vs tax deduction | kw "tax credit vs tax deduction" | slug tax-credit-vs-tax-deduction
3. PARTIAL | Marginal vs effective tax rate | kw "marginal vs effective tax rate" | slug marginal-vs-effective-tax-rate (covered in passing in guides.ts)
4. NEW | RSU vs stock options | kw "rsu vs stock options" | slug rsu-vs-stock-options
5. NEW | ISO vs NSO stock options | kw "iso vs nso" | slug iso-vs-nso-stock-options
6. NEW | Cashier's check vs money order | kw "cashier's check vs money order" | slug cashiers-check-vs-money-order
7. PARTIAL | Debt settlement vs bankruptcy | kw "debt settlement vs bankruptcy" | slug debt-settlement-vs-bankruptcy (passing in guides.ts, comparisons.ts)
8. NEW | Credit freeze vs fraud alert | kw "credit freeze vs fraud alert" | slug credit-freeze-vs-fraud-alert
9. PARTIAL | Mortgage pre-qualification vs pre-approval | kw "prequalification vs preapproval" | slug prequalification-vs-preapproval (guides.ts only)
10. NEW | Employee vs independent contractor | kw "employee vs independent contractor" | slug employee-vs-independent-contractor
11. NEW | Growth vs value investing | kw "growth vs value stocks" | slug growth-vs-value-stocks
12. NEW | ACH transfer vs wire transfer | kw "ach vs wire transfer" | slug ach-vs-wire-transfer
13. NEW | SEP IRA vs Roth IRA | kw "sep ira vs roth ira" | slug sep-ira-vs-roth-ira
14. NEW | Home equity loan vs cash-out refinance | kw "home equity loan vs cash out refinance" | slug home-equity-loan-vs-cash-out-refinance
15. NEW | Cosigner vs co-borrower | kw "cosigner vs co-borrower" | slug cosigner-vs-co-borrower
16. PARTIAL | Simple vs compound interest | kw "simple vs compound interest" | slug simple-vs-compound-interest (spokes-auto.ts passing)
Dropped/cached and DUPLICATE candidates excluded (see reports/comparison-content-creator/cache.json).

```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/coverage-lookup.txt`
```
coverage_lookup: 16 candidate(s) vs 951 repo pages / 982 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1479 past-chart lines

### /compare/apr-vs-apy/  — row - · create new content
keyword: apr vs apy
reader question (new page intent): What is the difference between APR and APY
lookup terms: apr apy   format cues: vs

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /apr-calculator  [in sitemap · (sitemap only) · title fetched live · topic match 0.5 on apr]
    title: APR Calculator: Find the True Cost of a Loan With Fees
    desc:  Calculate the true APR on a loan with fees. A $10,000 loan at 6% with a $300 fee has an 8.06% APR. Solve for the rate from a monthly payment.
- /guides/payday-loan-calculator-explained  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: Payday Loan Calculator Math for the True APR and Fees
    desc:  Calculate the true APR on a payday loan. See how a $15 fee becomes a 391% APR, how rollovers compound borrowing costs, and compare cheaper alternatives.
- /guides/axos-bank-review  [in sitemap · src/data/guides.ts · topic match 0.5 on apy]
    title: Axos Bank Review 2026: High APYs and No Monthly Fees
    desc:  Our Axos Bank review breaks down the Summit Savings APY, Axos Checking fees, FDIC insurance limits, and who should bank somewhere with a branch instead.
- /guides/good-apr-for-credit-card  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: What Counts as a Good APR for a Credit Card in 2026?
    desc:  What's a good APR for a credit card? See the current average APR, how issuers set your rate, the different APR types, and how to qualify for a lower one.
- /investing/high-yield-savings-calculator  [in sitemap · src/data/spokes-investing.ts · topic match 0.5 on apy]
    title: High Yield Savings (HYSA) Calculator: APY Earnings
    desc:  Use this high yield savings calculator to see how much your money earns over time at a given APY, with monthly deposits and compounding.
- /guides/credit-score-for-0-apr-credit-card  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: What Credit Score Do You Need for a 0% APR Card?
    desc:  0% intro APR cards generally need good-to-excellent credit, but income matters too. See the score range to expect and the deferred-interest trap to avoid.
- /guides/0-percent-apr-car-loan-explained  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: When 0% APR Isn't the Best Car Loan Deal
    desc:  How 0% APR car financing works, why it usually requires top-tier credit, and the worked math on when a cash rebate beats it instead.
- /guides/is-splash-financial-a-good-personal-loan-lender  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: Is Splash Financial a Good Personal Loan Lender? APR & Fees
    desc:  Splash Financial personal loans explained: the real 8.99%-35.99% APR range, the 0%-15% origination fee, the 680 credit score guideline, and cheaper picks.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-23-xtrends.md [table] | Lens 1 direct intent + news-driven (brief bullet 2). Autocomplete (estimate, NOT measured): 'credit card interest cap trump', 'credit card interest cap when does it start' (31 completions). lookup: EXACT SLUG /credit-c
- 2026-11-25-autocomplete.md [table] | lens 1/2: 'debt payoff calculator' cluste
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "apr vs apy",
   "volume": 4400,
   "volume_low": 4400,
   "volume_high": 4400,
   "kd": "28",
   "cpc": "2.53",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "tax credit vs tax deduction",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "47",
   "cpc": "0.68",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 6,
    "corroborates": true
   }
  },
  {
   "keyword": "marginal vs effective tax rate",
   "volume": 1900,
   "volume_low": 1900,
   "volume_high": 1900,
   "kd": "31",
   "cpc": "0.43",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "rsu vs stock options",
   "volume": 1600,
   "volume_low": 1600,
   "volume_high": 1600,
   "kd": "8",
   "cpc": "0.16",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "iso vs nso",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "10",
   "cpc": "0.51",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "cashier's check vs money order",
   "volume": 8100,
   "volume_low": 8100,
   "volume_high": 8100,
   "kd": "36",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "credit freeze vs fraud alert",
   "volume": 480,
   "volume_low": 480,
   "volume_high": 480,
   "kd": "31",
   "cpc": "2.86",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "prequalification vs preapproval",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "58",
   "cpc": "2.92",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "growth vs value stocks",
   "volume": 1000,
   "volume_low": 1000,
   "volume_high": 1000,
   "kd": "46",
   "cpc": "0.76",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "ach vs wire transfer",
   "volume": 4400,
   "volume_low": 4400,
   "volume_high": 4400,
   "kd": "27",
   "cpc": "4.48",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "sep ira vs roth ira",
   "volume": 1000,
   "volume_low": 1000,
   "volume_high": 1000,
   "kd": "10",
   "cpc": "1.86",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "home equity loan vs cash out refinance",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "47",
   "cpc": "7.61",
   "source": "semrush",
   "confidence": "high",
   "
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-sep-plan.txt`
```
URL: https://www.irs.gov/retirement-plans/plan-sponsor/simplified-employee-pension-plan-sep
Final: 200 https://www.irs.gov/retirement-plans/plan-sponsor/simplified-employee-pension-plan-sep
Retrieved: 2026-12-07T08:08:52.971763Z

 
 Simplified Employee Pension plan (SEP) | Internal Revenue Service 
 Skip to main content
 Official websites use .gov 
 A .gov website belongs to an official government organization in the United States. 
 Secure .gov websites use HTTPS 
 A lock 
 ( )
 or https:// means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.
 Search IRS tasks, forms, and answers
 Suggestions
 English
 Español 中文 (简体) 中文 (繁體) 한국어 Русский Tiếng Việt Kreyòl ayisyen 
 File 
 Overview INFORMATION FOR… Individuals Business and self-employed Charities and nonprofits International filers Retirement Governments and tax-exempt bonds Indian Tribal Governments FILING FOR INDIVIDUALS How to file When to file Where to file Update your information POPULAR Tax record (transcript) Apply for an Employer ID Number (EIN) Amend return Identity Protection PIN (IP PIN) 
 Pay 
 Overview PAY BY Bank Account (Direct Pay) Payment Plan (Installment Agreement) Electronic Federal Tax Payment System (EFTPS) POPULAR Your Online Account Tax Withholding Estimator Estimated Taxes Penalties 
 Refunds 
 Overview About refunds Direct deposit Reduced refunds Where’s my amended return? 
 Credits & Deductions 
 Overview INFORMATION FOR... Individuals Businesses & Self-Employed POPULAR Earned Income Credit (EITC) Child Tax Credit Clean Energy and Vehicle Credits Standard Deduction Retirement Plans 
 Forms 
 Overview POPULAR FORMS & INSTRUCTIONS Form 1040 Form 1040 Instructions Form W-9 Form 4506-T Form W-4 Form 941 Form W-2 Form 9465 POPULAR FOR TAX PROS Form 1040-X Form 2848 Form W-7 Circular 230 
 Report Fraud 
 Overview Tax fraud and scams Identity theft Fake IRS email or message Tax return preparer misconduct Help for tax professionals 
 Search 
 Include Historical Content 
 - Any - No 
 Include Historical Content 
 - Any - No 
 Search 
 Simplified Employee Pension plan (SEP) 
 More In Retirement Plans
 IRAs 
 Types of retirement plans 
 Required minimum distributions 
 Published guidance 
 Forms and publications 
 Operate a retirement plan 
 News 
 Topic index 
 A SEP plan allows employers to contribute to traditional IRAs (SEP-IRAs) set up for employees. A business of any size, even self-employed, can establish a SEP. Choose a SEP Plan Establish a SEP Plan Participate in a SEP Plan Operate and Maintain a SEP Plan Correct SEP Plan Errors Terminate a SEP Plan Additional Resources Choose a SEP plan Simplified Employee Pension (SEP) plans can provide a significant source of income at retirement by allowing employers to set aside money in retirement accounts for themselves and their employees. A SEP does not have the start-up and operating costs of a conventional retirement plan and allows for a contribution of up to 25 percent of each employee's pay. Available to any size business Easily established by adopting Form 5305-SEP PDF , a SEP prototype or an individually designed plan document If Form 5305-SEP is used, cannot have any other retirement plan (except another SEP) No filing requirement for the employer Only the employer contributes To traditional IRAs (SEP-IRAs) set up for each eligible employee Employee is always 100% vested in (or, has ownership of) all SEP-IRA money How does a SEP work? Jed works for the
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-roth.txt`
```
URL: https://www.irs.gov/retirement-plans/roth-iras
Final: 200 https://www.irs.gov/retirement-plans/roth-iras
Retrieved: 2026-12-07T08:07:29.410044Z

 
 Roth IRAs | Internal Revenue Service 
 Skip to main content
 Official websites use .gov 
 A .gov website belongs to an official government organization in the United States. 
 Secure .gov websites use HTTPS 
 A lock 
 ( )
 or https:// means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.
 Search IRS tasks, forms, and answers
 Suggestions
 English
 Español 中文 (简体) 中文 (繁體) 한국어 Русский Tiếng Việt Kreyòl ayisyen 
 File 
 Overview INFORMATION FOR… Individuals Business and self-employed Charities and nonprofits International filers Retirement Governments and tax-exempt bonds Indian Tribal Governments FILING FOR INDIVIDUALS How to file When to file Where to file Update your information POPULAR Tax record (transcript) Apply for an Employer ID Number (EIN) Amend return Identity Protection PIN (IP PIN) 
 Pay 
 Overview PAY BY Bank Account (Direct Pay) Payment Plan (Installment Agreement) Electronic Federal Tax Payment System (EFTPS) POPULAR Your Online Account Tax Withholding Estimator Estimated Taxes Penalties 
 Refunds 
 Overview About refunds Direct deposit Reduced refunds Where’s my amended return? 
 Credits & Deductions 
 Overview INFORMATION FOR... Individuals Businesses & Self-Employed POPULAR Earned Income Credit (EITC) Child Tax Credit Clean Energy and Vehicle Credits Standard Deduction Retirement Plans 
 Forms 
 Overview POPULAR FORMS & INSTRUCTIONS Form 1040 Form 1040 Instructions Form W-9 Form 4506-T Form W-4 Form 941 Form W-2 Form 9465 POPULAR FOR TAX PROS Form 1040-X Form 2848 Form W-7 Circular 230 
 Report Fraud 
 Overview Tax fraud and scams Identity theft Fake IRS email or message Tax return preparer misconduct Help for tax professionals 
 Search 
 Include Historical Content 
 - Any - No 
 Include Historical Content 
 - Any - No 
 Search 
 Roth IRAs 
 More In Retirement Plans
 IRAs 
 Types of retirement plans 
 Required minimum distributions 
 Published guidance 
 Forms and publications 
 Operate a retirement plan 
 News 
 Topic index 
 A Roth IRA is an IRA that, except as explained below, is subject to the rules that apply to a traditional IRA . 
 You cannot deduct contributions to a Roth IRA. 
 If you satisfy the requirements, qualified distributions are tax-free. 
 You can make contributions to your Roth IRA after you reach age 70 ½. 
 You can leave amounts in your Roth IRA as long as you live. 
 The account or annuity must be designated as a Roth IRA when it is set up. 
 The same combined contribution limit applies to all of your Roth and traditional IRAs.  
 Limits on Roth IRA contributions based on modified AGI 
 Your Roth IRA contribution might be limited based on your filing status and income. 
 2023 - Amount of Roth IRA contributions you can make for 2023   
 2024 - Amount of Roth IRA contributions you can make for 2024 
 Related 
 Details about Roth IRAs are contained in Publication 590-A, Contributions to Individual Retirement Arrangements (IRAs) and Publication 590-B, Distributions from Individual Retirement Arrangements (IRAs) and include:
 Setting up your Roth IRA; 
 Contributions to your Roth IRA; and 
 Distributions (withdrawals) from your Roth IRA. 
 Differences between Roth IRAs and designated Roth accounts 
 Individual Retirement Arrangements (IRAs) 
 Page Last Reviewed or Updated: 09-Aug-2026
 Share F
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/irs-2026-retirement-limits.txt`
```
URL: https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500
Final: 200 https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500
Retrieved: 2026-12-07T08:11:04.729477Z

 
 401(k) limit increases to $24,500 for 2026, IRA limit increases to $7,500 | Internal Revenue Service 
 Skip to main content
 Official websites use .gov 
 A .gov website belongs to an official government organization in the United States. 
 Secure .gov websites use HTTPS 
 A lock 
 ( )
 or https:// means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.
 Search IRS tasks, forms, and answers
 Suggestions
 English
 Español 中文 (简体) 中文 (繁體) 한국어 Русский Tiếng Việt Kreyòl ayisyen 
 File 
 Overview INFORMATION FOR… Individuals Business and self-employed Charities and nonprofits International filers Retirement Governments and tax-exempt bonds Indian Tribal Governments FILING FOR INDIVIDUALS How to file When to file Where to file Update your information POPULAR Tax record (transcript) Apply for an Employer ID Number (EIN) Amend return Identity Protection PIN (IP PIN) 
 Pay 
 Overview PAY BY Bank Account (Direct Pay) Payment Plan (Installment Agreement) Electronic Federal Tax Payment System (EFTPS) POPULAR Your Online Account Tax Withholding Estimator Estimated Taxes Penalties 
 Refunds 
 Overview About refunds Direct deposit Reduced refunds Where’s my amended return? 
 Credits & Deductions 
 Overview INFORMATION FOR... Individuals Businesses & Self-Employed POPULAR Earned Income Credit (EITC) Child Tax Credit Clean Energy and Vehicle Credits Standard Deduction Retirement Plans 
 Forms 
 Overview POPULAR FORMS & INSTRUCTIONS Form 1040 Form 1040 Instructions Form W-9 Form 4506-T Form W-4 Form 941 Form W-2 Form 9465 POPULAR FOR TAX PROS Form 1040-X Form 2848 Form W-7 Circular 230 
 Report Fraud 
 Overview Tax fraud and scams Identity theft Fake IRS email or message Tax return preparer misconduct Help for tax professionals 
 Search 
 Include Historical Content 
 - Any - No 
 Include Historical Content 
 - Any - No 
 Search 
 401(k) limit increases to $24,500 for 2026, IRA limit increases to $7,500 
 English Español 中文 (简体) 
 Notice: Historical Content 
 This is an archival or historical document and may not reflect current law, policies or procedures. 
 More In News
 Working Families Tax Cuts 
 News releases 
 News releases for frequently asked questions 
 Tax relief in disaster situations 
 Topics in the news 
 Fact sheets 
 IRS statements and announcements 
 IRS Tax Tips 
 IRS guidance 
 Media center 
 Tax articles to share 
 Posters to share 
 IR-2025-111, Nov. 13, 2025 
 WASHINGTON — The Internal Revenue Service announced today that the amount individuals can contribute to their 401(k) plans in 2026 has increased to $24,500, up from $23,500 for 2025. 
 The IRS today also issued technical guidance regarding all cost‑of‑living adjustments affecting dollar limitations for pension plans and other retirement-related items for tax year 2026 in Notice 2025-67 PDF , posted today on IRS.gov. 
 Highlights of changes for 2026 
 The annual contribution limit for employees who participate in 401(k), 403(b), governmental 457 plans, and the federal government’s Thrift Savings Plan is increased to $24,500, up from $23,500 for 2025. 
 The limit on annual contributions to an IRA is increased to $7,500 from $7,000. The IRA catch‑up contribution limit for individ
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/serp/9.json`
```
{
 "keyword": "sep ira vs roth ira",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [
  "www.thrivent.com",
  "www.irs.gov",
  "www.acorns.com",
  "www.fidelity.com",
  "www.employeefiduciary.com"
 ],
 "featured_snippet": null,
 "top10_domains": [
  "www.preferredtrustcompany.com",
  "verifiedinvesting.com",
  "www.robertprussocpa.com",
  "seekingalpha.com",
  "blog.symsolutionscpa.com"
 ],
 "major_domains": [],
 "forum_domains": [],
 "serp_feature_mix": {
  "ai_overview": 1,
  "discussions_and_forums": 1,
  "organic": 8,
  "people_also_ask": 1,
  "related_searches": 1
 },
 "paa": [
  "Can you do both SEP and Roth?",
  "What kind of IRA should a self-employed person have?",
  "What are the disadvantages of a self-directed IRA?",
  "What are the key differences between a Roth IRA and a self-directed IRA?",
  "What are 11 mistakes to avoid when using a Roth IRA?",
  "What does Dave Ramsey say about Roth IRAs?"
 ],
 "related_searches": [
  "Sep ira vs roth ira reddit",
  "Sep ira vs roth ira fidelity"
 ],
 "recommended_shape": "standard article/guide is viable",
 "evidence": "AI Overview present, cites www.thrivent.com, www.irs.gov, www.acorns.com, www.fidelity.com",
 "se_results_count": 58
}

```


## WRITER ADDENDUM (batch-3, authoritative)

STRUCTURE (mandatory, in this order, as `sections` entries; keep `verdict` as the 'Our Takeaway' field): (1) Quick Answer: direct answer first sentence, then 2 short paragraphs. (2) 'Three Scenarios Compared' IMMEDIATELY after Quick Answer: 180 to 240 words of prose (excluding the table) starting 'In our internal analysis, we modeled three scenarios using [linked sources] and saved the script and output (see our [methodology page](/methodology/))', then list EVERY input and assumption behind the numbers, then a GFM pipe table of the scenarios, then a 'When to walk away (counterexample): ...' paragraph WITH dollar or count figures from output.json, all inside that same section. (3) Side-by-side detail sections and a 'Who This Comparison Is Not For' section. (4) 'What Would Change Our Answer' section with a DIFFERENT flip condition than the counterexample. (5) FAQ answered ONLY from the facts below, each leading with the direct answer. Prose MUST total 1,700+ words (floor 1,500) of real substance. Expand every acronym on first use and link every first-mentioned primary source as a markdown link to the URL given. Title 50 to 60 characters. The `verdict` field is 'Our Takeaway': 2 to 3 sentences naming it as internal modeling and ending on ONE concrete next action sentence containing the page keyword. No 'Bottom Line' or Conclusion section. FORBIDDEN: 'ask your bank' or 'check with your bank' style answers inside table cells or FAQ answers (write 'Varies by bank (not published)' only where a fact is truly unpublished), the phrases 'we have no sourced', 'generally better' or 'always' without the condition stated beside them, meta-narration such as 'this guide covers', filler openers, double punctuation, em-dashes, semicolons, the word 'honest'. Second person 'you'. No client mentions. Ignore the irrelevant merchant-margin JSON and client records above. The Publisher's Take (reviewerNote) is exactly 2 sentences, cites modeled figures from output.json, names a concrete friction point or who should walk away, and states no rule without its condition.

GUARDRAIL F4: 25 percent of pay is the SEP cap on ELIGIBLE COMPENSATION, which the IRS defines for a self-employed person as net earnings from self-employment less one-half of self-employment tax and less contributions to your own SEP-IRA, so the effective rate on net profit is lower than 25 percent. Never write that a self-employed owner can contribute 25% of net profit or of 'pay'. State no SEP dollar cap (none is sourced). Do not convert net profit to compensation anywhere.
CLOSED NUMBERS (output.json, single filer, illustrative rates): Roth IRA 2026 limit $7,500, no deduction. Single Roth phase-out $153,000 to $168,000: full below $153,000, reduced inside the range (the IRS notice gives the range, not the reduced amount, so do not compute one), none above $168,000. Scenarios by ELIGIBLE COMPENSATION (an input): $40,000 -> SEP cap $10,000, saves $2,200 at 22%; $80,000 -> $20,000, saves $4,400 at 22%; $160,000 -> $40,000, saves $9,600 at 24% (Roth reduced at that income). Rate-flip counterexample per $7,500 of pre-tax SEP money with a 22% deduction now (take-home cost $5,850, same as a $5,850 Roth contribution), before growth: retirement tax rate 12% leaves $6,600; 22% leaves $5,850; 32% leaves $5,100 versus $5,850 in the Roth. P1 hook: For 2026 a Roth IRA caps contributions at $7,500, while a SEP-IRA allows employer contributions up to 25 percent of eligible compensation.
SOURCE FACTS (only these): [IRS, SEP plans](https://www.irs.gov/retirement-plans/plan-sponsor/simplified-employee-pension-plan-sep): a SEP lets employers, including self-employed people, set aside money for themselves and their employees and allows a contribution of up to 25 percent of each employee's pay; any business size can use it; only the employer contributes, into traditional IRAs (SEP-IRAs) set up for each eligible employee; employee is always 100 percent vested; contribution rate must be uniform for all eligible employees and you must contribute to the SEP-IRAs of all participants who performed services; for a self-employed person compensation is net earnings from self-employment less one-half of self-employment tax and less contributions to your own SEP-IRA (see Publication 560); contributions are flexible and you need not contribute every year; eligible employee: age 21, worked 3 of the last 5 years, received at least the SEP minimum compensation (employers can be less restrictive); contributions are due by the filing deadline including extensions and are deductible; SEP contributions are not subject to federal income tax withholding, social security, Medicare and FUTA taxes; withdrawals are taxable and a withdrawal before age 59½ generally brings a 10% additional tax; you can set up a SEP as late as the due date including extensions of your business return; no loans. [IRS, Roth IRAs](https://www.irs.gov/retirement-plans/roth-iras): you cannot deduct Roth IRA contributions; qualified distributions are tax-free; contributions allowed after age 70½; the same combined contribution limit applies to all your Roth and traditional IRAs; contribution may be limited by filing status and income. [IRS 2026 limits notice](https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500): IRA limit $7,500 for 2026 (from $7,000); IRA catch-up for age 50 and over $1,100; Roth phase-out for single and head of household $153,000 to $168,000; married filing jointly $242,000 to $252,000; married filing separately $0 to $10,000.
LINKS (markdown, in body): [SEP IRA and solo 401(k) contribution calculator](/sep-ira-solo-401k-contribution-calculator/) near the table; [Roth IRA calculator](/roth-ira-calculator/); [Roth IRA vs traditional IRA](/compare/roth-ira-vs-traditional-ira/); [SEP IRA vs solo 401(k)](/compare/sep-ira-vs-solo-401k/); [2026 tax brackets](/guides/2026-tax-brackets/). calculatorLinks: the SEP/solo 401(k) calculator and the Roth IRA calculator. relatedComparisons: ["sep-ira-vs-solo-401k","roth-ira-vs-traditional-ira"].
FAQ (5, sentence case): Can you do both SEP and Roth? (yes: SEP contributions are employer contributions to a SEP-IRA, a Roth IRA is a separate account with the $7,500 limit that applies across your Roth and traditional IRAs per the IRS text); What kind of IRA should a self-employed person have? (direct answer with the scenarios and who it is not for); What are the disadvantages of a SEP? (must cover eligible employees at the same rate, no loans, taxable withdrawals and 10% before 59½); What are the key limits for a Roth IRA in 2026? ($7,500, phase-outs); Is a Roth IRA better than a SEP? (only conditional on the retirement-rate flip numbers, never unconditional). Skip self-directed IRA, Dave Ramsey and '11 mistakes' questions.
