# Approved Page Assignment: `/compare/apr-vs-apy/` (`apr-vs-apy`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** APR vs APY: Which Rate Shows the Real Cost or Yield?
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the difference between APR and APY? [PAA 6/6 on-topic, definition/which-is-better pattern; ac corroborated]
- **Working Answer (Col 11):** APR is the simple annual rate before compounding; APY includes compounding, so APY is higher than APR on the same nominal rate whenever interest compounds more than once a year. Shape: figure with a worked example.
- **Answer Placement (Col 12):** section 1: opening answer to the reader question

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1/3 comparison: 'apr vs apy' 4400/mo KD 28 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present.
- **Keyword Evidence:** "Primary 'apr vs apy' volume 4400/mo, KD 28; provider SEMRUSH (volume and KD), US database, checked 2026-12-07; Google Autocomplete corroborated live; file reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json."
- **Why New Page / Angle:** coverage_lookup (saved in research/coverage-lookup.txt) and slug scan of src/data found no dedicated page for this pairing at /compare/apr-vs-apy/; existing pages cover it in passing or are neighboring decisions (see inbound links). Recent commits name no page for this topic. Duplicate decision: KEEP, net-new.
- **Intent-Based Our Takeaway:** "Use APY to compare what a deposit earns and APR to compare what credit costs; the gap grows with the rate and compounding frequency, and a deposit with a lower APY can still win if fees or minimums change the net."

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
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/apr-vs-apy/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/auto-loan/interest-calculator",
    "title": "Auto Loan Interest Calculator: See What Your Car Loan Really Costs",
    "placementInstruction": "Link and call out `/auto-loan/interest-calculator` (Auto Loan Interest Calculator: See What Your Car Loan Really Costs) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/elder-care/long-term-care-cost-calculator",
    "title": "Long-Term Care Cost Calculator: What It Costs and Who Pays",
    "placementInstruction": "Link and call out `/elder-care/long-term-care-cost-calculator` (Long-Term Care Cost Calculator: What It Costs and Who Pays) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/freelance-rate/1099-vs-w2-calculator",
    "title": "1099 vs W-2: What Contract Rate Matches a Salary?",
    "placementInstruction": "Link and call out `/freelance-rate/1099-vs-w2-calculator` (1099 vs W-2: What Contract Rate Matches a Salary?) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-043",
    "publicDescription": "A membership-based healthcare business",
    "relationship": "Client projects",
    "topic": "Healthcare website & acquisition",
    "workSummary": "A website migration plan and rebuilt site, membership/signup integration and continuing SEO work. Present in the active client-update registry.",
    "possibleUses": "Migrating a health site, preserving page structure and URLs, connecting signup flows and running content operations.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A membership-based healthcare business, we saw this exact workflow bottleneck around healthcare website & acquisition...\" or \"As we saw working with A membership-based healthcare business, a tool like this fits best when...\"",
    "outcomeLeads": []
  },
  {
    "id": "example-057",
    "publicDescription": "A gaming platform with a recorded history of 60,000 daily players",
    "relationship": "Client projects",
    "topic": "Gaming operations",
    "workSummary": "Existing records describe a gaming platform supporting 60,000 daily players and seven custom games. This is a historical figure, not a current operating claim.",
    "possibleUses": "Game-platform operation, player onboarding, rewards and engagement.",
    "limits": "Approved description and exact quotes only. Do not add new measurements, dates, performance results or a current operating scale.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A gaming platform with a recorded history of 60,000 daily players, we saw this exact workflow bottleneck around gaming operations...\" or \"As we saw working with A gaming platform with a recorded history of 60,000 daily players, a tool like this fits best when...\"",
    "outcomeLeads": []
  }
]
```

## Pre-Computed Practical Workload & Human-Unit Translations (Verified Closed-World Math — Use Where Helpful)
Translate abstract vendor speeds, caps, credits, or billing cycles into concrete human work units (such as 10-page PDFs, 30-minute meetings, and 8-hour workdays saved) using these exact pre-computed figures and stating the reference assumption transparently (never claim hands-on product execution unless `basis == "measured"`):
```json
[
  {
    "kind": "merchant_order_margin_scenarios",
    "assumptions": "Published 1.0% transaction/channel fee + $0.00 fixed per-order fee modeled across $45, $120, and $250 AOV at 25% vs. 55% gross product margin.",
    "scenarios": [
      {
        "orderValueUsd": 45.0,
        "feeUsd": 0.45,
        "netMarginAfterFeeAt25PctGrossUsd": 10.8,
        "shareOf25PctGrossMarginConsumedPct": 4.0,
        "netMarginAfterFeeAt55PctGrossUsd": 24.3
      },
      {
        "orderValueUsd": 120.0,
        "feeUsd": 1.2,
        "netMarginAfterFeeAt25PctGrossUsd": 28.8,
        "shareOf25PctGrossMarginConsumedPct": 4.0,
        "netMarginAfterFeeAt55PctGrossUsd": 64.8
      },
      {
        "orderValueUsd": 250.0,
        "feeUsd": 2.5,
        "netMarginAfterFeeAt25PctGrossUsd": 60.0,
        "shareOf25PctGrossMarginConsumedPct": 4.0,
        "netMarginAfterFeeAt55PctGrossUsd": 135.0
      }
    ]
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
2. **APR vs APY Side by Side** — Structured comparison table of the decisive dimensions
3. **Three Scenarios Compared** — 180-240 word modeled 3-scenario block, top half, with table
4. **When to Walk Away** — Explicit walk-away counterexample and what would change our answer
5. **Our Takeaway** — Intent-based conclusion naming who it fits
6. **FAQ** — Remaining on-topic PAA questions verbatim

## Approved Internal Outbound Links
- {"source": "/compare/apr-vs-apy/", "target": "/apr-calculator/", "section": "Numeric hook", "anchor": "APR calculator", "purpose": "Matched site calculator for loan fees", "inspection": {"path": "src/data/calculators.ts", "sha256": "9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a"}}
- {"source": "/compare/apr-vs-apy/", "target": "/investing/high-yield-savings-calculator/", "section": "APY example", "anchor": "high yield savings calculator", "purpose": "Matched calculator for APY earnings", "inspection": {"path": "src/data/spokes-investing.ts", "sha256": "d32afcaa2216a2a053c7b9ea0ba29e3efb2b66d87e92d865f26073c543f760fd"}}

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
  "route": "/compare/apr-vs-apy/",
  "readerQuestion": "What is the difference between APR and APY? [PAA 6/6 on-topic, definition/which-is-better pattern; ac corroborated]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/approval-manifest.json",
      "sha256": "3a10f09ffc6122c85cb218f9cd59014766585e759a294aacb7e99d086342de5e"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/chart-review.json",
      "sha256": "0bf4bd233ae7cbda9ee57380874cb79524b6d0f577a929384c5acdec55d56925"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer in section 1, table and 3-scenario model above the 40% mark",
    "reason": "Reader needs a decision between two defined options; a finite scenario table decides it faster than a widget",
    "readerInputs": [
      "Nominal rate",
      "Compounding frequency"
    ],
    "interaction": {
      "decision": "not-useful",
      "reason": "APR and HYSA calculators already exist and are linked in the page; a static scenario table answers the comparison"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no changing sequence to explain"
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers see two rate labels for money and cannot tell which one to compare; definitions alone do not show how large the gap gets or when it is irrelevant.",
  "finding": "APY includes compounding and APR does not, so on the same nominal rate APY is higher whenever interest compounds more than once a year. $10,000 at 5.00% nominal earns $500.00 compounded annually, $511.62 monthly (5.116% APY) and $512.67 daily (5.127% APY). A 24% card APR compounded monthly costs an effective 26.82%. A 6% loan with a 1% fee and 5-year term has a fee-inclusive APR of about 6.42%. Use APY to compare deposits and APR to compare credit costs.",
  "conditions": "Illustrative nominal rates, not current offers; assumes no deposits or withdrawals, no fees and no taxes on interest; loan modeled as $10,000 over 60 monthly payments with the fee deducted from proceeds.",
  "whatWouldChange": "A deposit quoting APR-style rate with daily compounding can beat a higher-looking APY (4.95% nominal daily equals 5.074% APY, which beats a 5.00% APY); fees, minimum balances or a different compounding schedule change the net result.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/apr-vs-apy/cases.json",
    "sha256": "0410bf5381d58621dcb788cadee82f2a905fe5c76b78679adcc4a540ff2047e8"
  },
  "caseDecisions": "Retrieved cases.json candidates reviewed: none has honest topical overlap with this consumer-finance rate/tax definition question (matches were incidental words); no client or operator record is used, and none is claimed.",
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
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-apr.txt",
      "sha256": "a20b0a94ebda7d13f4214a1637f51d78e46e2fbbc7f68673431c3a3dfc47cb46"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-reg-dd-apy.txt",
      "sha256": "6700f71144caa6f851afa5ba0ea7515f5c880414e0b6c34de745ec61bee2710c"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/investor-apy.txt",
      "sha256": "b72c8ad6bca280132a4f74daa835978d4eb4af1c3f194382b3de65bf667bf2ec"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/serp/1.json",
      "sha256": "12024b313714929f5ad25bdab6e9dde9335ca6ccce8f8b7420f43acb68a7e756"
    }
  ],
  "method": "Annual percentage yield = (1 + r/n)^n - 1 for nominal rate r and n compounding periods per year. Loan APR solved by bisection for the monthly rate that equates the net proceeds to the present value of 60 level payments, times 12.",
  "units": "percent per year; USD",
  "limitations": "Ignores fees on deposits, tax, rate changes and balance changes; loan APR here is the fee-inclusive nominal annualized rate, not a Regulation Z legal disclosure.",
  "counterexample": "Account A 4.95% nominal compounded daily (5.074% APY) beats Account B at 5.00% APY; at a 1% nominal rate the monthly-compounding gap is only 0.005 percentage points, so the choice does not matter.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-comparison-run/evidence/apr-vs-apy/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/apr-vs-apy/model.py",
      "sha256": "a421ee4aeeec98a9075ce2be0b20c0b92b1cb2f16a3d9f557111600176d40db5"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-apr.txt",
        "sha256": "a20b0a94ebda7d13f4214a1637f51d78e46e2fbbc7f68673431c3a3dfc47cb46"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-reg-dd-apy.txt",
        "sha256": "6700f71144caa6f851afa5ba0ea7515f5c880414e0b6c34de745ec61bee2710c"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/investor-apy.txt",
        "sha256": "b72c8ad6bca280132a4f74daa835978d4eb4af1c3f194382b3de65bf667bf2ec"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/apr-vs-apy/output.json",
      "sha256": "1450071d5635cf49a9ac5178d001dd5d833f9c5d43ed85cbce71e4591b1a4313"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Ignores fees on deposits, tax, rate changes and balance changes; loan APR here is the fee-inclusive nominal annualized rate, not a Regulation Z legal disclosure.",
    "publicMethod": "In our internal analysis, we modeled three scenarios from the cited government sources using a saved deterministic script; inputs and assumptions are listed beside the table.",
    "placement": "Top-half section Three Scenarios Compared, with attribution repeated in Our Takeaway"
  },
  "takeaway": "Use APY to compare what a deposit earns and APR to compare what credit costs; the gap grows with the rate and compounding frequency, and a deposit with a lower APY can still win if fees or minimums change the net.",
  "exclusions": "No TESTED label or product-testing claim; finance topics are excluded from section G; no individualized advice.",
  "unknowns": "Future rate or bracket changes; reader's personal eligibility.",
  "selectedMedium": "text + comparison table"
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "assumptions": {
    "deposit_principal_usd": 10000,
    "note": "Illustrative nominal rates; not current bank offers."
  },
  "savings_5pct_nominal": {
    "annual": {
      "apy_pct": 5.0,
      "interest_year_usd": 500.0
    },
    "monthly": {
      "apy_pct": 5.116,
      "interest_year_usd": 511.62
    },
    "daily_365": {
      "apy_pct": 5.127,
      "interest_year_usd": 512.67
    }
  },
  "card_24pct_apr_monthly": {
    "monthly_rate_pct": 2.0,
    "effective_annual_pct": 26.82,
    "interest_on_10000_carried_12_months_usd": 2682.42,
    "interest_if_apr_taken_literally_usd": 2400.0
  },
  "loan_6pct_rate_1pct_fee_5yr": {
    "monthly_payment_usd": 193.33,
    "fee_usd": 100.0,
    "amount_received_usd": 9900.0,
    "total_paid_usd": 11599.68,
    "stated_rate_pct": 6.0,
    "apr_pct_nominal_actuarial": 6.419
  },
  "gap_by_rate_monthly": {
    "1pct": {
      "apy_monthly_pct": 1.005,
      "gap_pct_points": 0.005
    },
    "5pct": {
      "apy_monthly_pct": 5.116,
      "gap_pct_points": 0.116
    },
    "10pct": {
      "apy_monthly_pct": 10.471,
      "gap_pct_points": 0.471
    },
    "24pct": {
      "apy_monthly_pct": 26.824,
      "gap_pct_points": 2.824
    }
  },
  "counterexample_compare_like_with_like": {
    "account_a_apr_style_rate_pct": 4.95,
    "account_a_compounding": "daily",
    "account_a_apy_pct": 5.074,
    "account_b_quoted_apy_pct": 5.0,
    "winner_by_apy": "A",
    "naive_winner_if_comparing_4.95_apr_to_5.00_apy_as_same_thing": "B",
    "interest_gap_on_10000_usd": -7.42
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
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-apr.txt`
```
URL: https://www.consumerfinance.gov/rules-policy/regulations/1026/22/
Final: 200 https://www.consumerfinance.gov/rules-policy/regulations/1026/22/
Retrieved: 2026-12-07T08:07:29.350271Z

 
 § 1026.22 Determination of annual percentage rate. | Consumer Financial Protection Bureau 
 Skip to main content
 § 1026.22 Determination of annual percentage rate. 
 This version is the current regulation
 View all versions of this regulation 
 Search this regulation 
 Regulation Z
 (a) Accuracy of annual percentage rate. 
 Official interpretation of 22(a) Accuracy of Annual Percentage Rate
 See interpretation of 22(a) Accuracy of Annual Percentage Rate in Supplement I 
 (1) The annual percentage rate is a measure of the cost of credit, expressed as a yearly rate, that relates the amount and timing of value received by the consumer to the amount and timing of payments made. The annual percentage rate shall be determined in accordance with either the actuarial method or the United States Rule method. Explanations, equations and instructions for determining the annual percentage rate in accordance with the actuarial method are set forth in appendix J to this part. An error in disclosure of the annual percentage rate or finance charge shall not, in itself, be considered a violation of this part if: 
 Official interpretation of Paragraph 22(a)(1)
 1. Calculation method. The regulation recognizes both the actuarial method and the United States Rule Method (U.S. Rule) as measures of an exact annual percentage rate. Both methods yield the same annual percentage rate when payment intervals are equal. They differ in their treatment of unpaid accrued interest. 
 2. Actuarial method. When no payment is made, or when the payment is insufficient to pay the accumulated finance charge, the actuarial method requires that the unpaid finance charge be added to the amount financed and thereby capitalized. Interest is computed on interest since in succeeding periods the interest rate is applied to the unpaid balance including the unpaid finance charge. Appendix J provides instructions and examples for calculating the annual percentage rate using the actuarial method. 
 3. U.S. Rule. The U.S. Rule produces no compounding of interest in that any unpaid accrued interest is accumulated separately and is not added to principal. In addition, under the U.S. Rule, no interest calculation is made until a payment is received. 
 4. Basis for calculations. When a transaction involves “step rates” or “split rates” - that is, different rates applied at different times or to different portions of the principal balance - a single composite annual percentage rate must be calculated and disclosed for the entire transaction. Assume, for example, a step-rate transaction in which a $10,000 loan is repayable in 5 years at 10 percent interest for the first 2 years, 12 percent for years 3 and 4, and 14 percent for year 5. The monthly payments are $210.71 during the first 2 years of the term, $220.25 for years 3 and 4, and $222.59 for year 5. The composite annual percentage rate, using a calculator with a “discounted cash flow analysis” or “internal rate of return” function, is 10.75 percent. 
 5. Good faith reliance on faulty calculation tools. Section 1026.22(a)(1) absolves a creditor of liability for an error in the annual percentage rate or finance charge that resulted from a corresponding error in a calculation tool used in good faith by the creditor. Whether or not the creditor's use of
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-reg-dd-apy.txt`
```
URL: https://www.consumerfinance.gov/rules-policy/regulations/1030/
Final: 200 https://www.consumerfinance.gov/rules-policy/regulations/1030/
Retrieved: 2026-12-07T08:07:29.419852Z

 
 12 CFR Part 1030 - Truth in Savings (Regulation DD) | Consumer Financial Protection Bureau 
 Skip to main content
 12 CFR Part 1030 - Truth in Savings (Regulation DD) 
 Most recently amended April 19, 2023
 Regulation DD helps consumers comparison-shop for deposit accounts. 
 View current regulation 
 View all versions of this regulation 
 Search this regulation 
 Deposit accounts include: 
 Savings accounts Checking (demand deposit) accounts Money market accounts Certificates of deposit (CDs) Variable-rate accounts Accounts denominated in a foreign currency 
 The regulation requires institutions to disclose information about: 
 Annual percentage yield (APY) Interest rates Minimum-balance requirements Account-opening disclosures Fee schedules 
 Additional resources Consumer FAQs Bank accounts and services 
 
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/investor-apy.txt`
```
URL: https://www.investor.gov/introduction-investing/investing-basics/glossary/annual-percentage-yield-apy
Final: 200 https://www.investor.gov/introduction-investing/investing-basics/glossary/annual-percentage-yield-apy
Retrieved: 2026-12-07T08:08:53.068244Z


 Glossary | Investor.gov 
 Skip to main content
 The .gov means it’s official. 
 Federal government websites often end in .gov or .mil. Before sharing sensitive information, make sure you’re on a federal government site.
 The site is secure. 
 The
 https:// 
 ensures that you are connecting to the official website and that any information you provide is encrypted and transmitted securely.
 Investor.gov 
 U.S. Securities and Exchange Commission 
 Search Investor.gov 
 Glossary: ANNUAL-PERCENTAGE-YIELD-APY 
 Never stop learning about investing! Stay up to date with Investor Alerts & Bulletins, Quizzes, and more.  
 Get Email Updates from Investor.gov 
 Sign up for Investor Updates Enter Email Address 
 Return to Top 

```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/serp/1.json`
```
{
 "keyword": "apr vs apy",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [
  "us.cibc.com",
  "www.fidelity.com",
  "www.investopedia.com",
  "www.capitalone.com"
 ],
 "featured_snippet": null,
 "top10_domains": [
  "www.blockchain-council.org",
  "www.coolcredit.com",
  "www.calculators.place",
  "docs.vires.finance",
  "moneyopes.com",
  "raisingdebtfree.com",
  "www.getmarketpro.app",
  "www.youtube.com",
  "www.ratesbazar.com"
 ],
 "major_domains": [],
 "forum_domains": [
  "www.youtube.com"
 ],
 "serp_feature_mix": {
  "ai_overview": 1,
  "organic": 9,
  "people_also_ask": 1,
  "related_searches": 1
 },
 "paa": [
  "What is APY APR?",
  "What is the difference between rate of interest and APR?",
  "What is 5% APY on $1000?",
  "Which APR is good?",
  "Is 29% APR really high?",
  "What bank has the best APR?"
 ],
 "related_searches": [
  "Apr vs apy calculator",
  "Apr vs apy savings account"
 ],
 "recommended_shape": "standard article/guide is viable",
 "evidence": "AI Overview present, cites us.cibc.com, www.fidelity.com, www.investopedia.com, www.capitalone.com",
 "se_results_count": 82
}

```


## WRITER ADDENDUM (batch-1, authoritative; overrides any irrelevant block above)
IGNORE the "Pre-Computed Practical Workload" merchant-margin JSON, the auto-loan/long-term-care/1099 calculator suggestions and any client/operator records above: none apply to this consumer-finance page. No client experience is used. Do not mention clients.
CLOSED NUMBERS (all from output.json, illustrative nominal rates, not current offers; $10,000 principal): 5.00% nominal earns $500.00 compounded annually (5.000% APY), $511.62 monthly (5.116% APY), $512.67 daily (5.127% APY). Credit card at 24% APR compounded monthly (2.00% per month) has an effective annual rate of 26.82%, or $2,682.42 on $10,000 carried 12 months versus $2,400.00 if APR were read literally. Loan: $10,000, 6% stated rate, 1% origination fee ($100), 60 monthly payments of $193.33, total paid $11,599.68, proceeds $9,900, fee-inclusive APR about 6.419%. Gap between monthly-compounded APY and nominal rate: 1% -> 0.005 points; 5% -> 0.116; 10% -> 0.471; 24% -> 2.824. Counterexample: account A 4.95% nominal compounded daily = 5.074% APY beats account B quoted 5.00% APY, worth $7.42 per $10,000 per year.
SOURCE FACTS (only these): Regulation Z section 1026.22 (CFPB) says APR is a measure of the cost of credit, expressed as a yearly rate, relating the amount and timing of value received to the amount and timing of payments made. Regulation DD (12 CFR Part 1030, CFPB) helps consumers comparison-shop deposit accounts and requires institutions to disclose annual percentage yield, interest rates, minimum-balance requirements, account-opening disclosures and fee schedules. The APY formula (1 + r/n)^n - 1 is our own calculation. Do NOT state any definition wording that is not on this list. Link first mentions: [CFPB Regulation Z 1026.22](https://www.consumerfinance.gov/rules-policy/regulations/1026/22/), [CFPB Regulation DD](https://www.consumerfinance.gov/rules-policy/regulations/1030/), [Investor.gov APY glossary](https://www.investor.gov/introduction-investing/investing-basics/glossary/annual-percentage-yield-apy).
REQUIRED LINKS in body markdown: [APR calculator](/apr-calculator/) near the loan scenario and [high yield savings calculator](/investing/high-yield-savings-calculator/) near the APY example; also put both in calculatorLinks. relatedComparisons: [] unless the slug exists. Attribution in the Three Scenarios section: "In our internal analysis, we modeled three scenarios using [sources] and saved the script and output." Our Takeaway must repeat that it is our internal modeling, not a test. P1 hook: $10,000 at 5.00% compounded monthly earns $511.62 in a year, a 5.116% APY. The 3-scenario block (180-240 words) with a GFM pipe table goes in sections 1-3. Include the walk-away paragraph and 'What would change our answer'. FAQ: use the six on-topic PAA questions (sentence-case): What is APY APR?; What is the difference between rate of interest and APR?; What is 5% APY on $1000? (compute: $50.00 after one year by definition of APY); Which APR is good?; Is 29% APR really high?; What bank has the best APR? (do NOT name banks or rates; say rates change and point to the Regulation DD APY disclosure each bank must provide). For 'Which APR is good?' and '29% APR' use only: card APR 24% scenario and say we have no sourced benchmark for 'good', link to the site guide [/guides/good-apr-for-credit-card/](/guides/good-apr-for-credit-card/). No TESTED/howWeTested. No individualized advice. Put the disclaimer text only in disclaimerText.
