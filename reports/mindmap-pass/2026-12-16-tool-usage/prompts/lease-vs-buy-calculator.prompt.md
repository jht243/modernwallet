# Approved Page Assignment: `/auto-loan/lease-vs-buy-calculator/` (`lease-vs-buy-calculator`)

## AUTHORITATIVE CORRECTIONS (override any conflicting text below, including old `tool-models` excerpts)
- Regulation M (12 CFR 1013.4, https://www.ecfr.gov/current/title-12/section-1013.4) defines only the lease DISCLOSURE terms: adjusted capitalized cost, residual value, "depreciation and any amortized amounts" (adjusted cap cost minus residual) and the rent charge (total base payments minus depreciation and amortized amounts). The payment formula (rent charge = (adjusted cap cost + residual) x money factor, and money factor x 2,400 as an APR equivalent) is the standard lease-payment calculation and industry convention, NOT Regulation M text and not a federal figure. Say so.
- Worked example (modeled, sales tax zero): $35,000 car, $3,000 cap cost reduction and $3,000 down on the loan, residual 60%, money factor 0.0025 (6.0% equivalent), 36 months, $1,000 fees on each side. Lease payment $438.06 (depreciation $305.56 plus rent charge $132.50), lease total $19,770. Loan 6.5% over 60 months: payment $626.12, balance $14,055 after 36 months. Net cost of buying: $23,096 at 50% resale, $20,296 at 58%, $17,496 at 66%. Break-even resale 59.5% of price ($20,826); the 59.5% holds only for these inputs.
- "What the Calculator Leaves Out" MUST name: the opportunity cost of the cash tied up in the down payment on both sides, sales tax on the purchase (a 6% purchase tax moves the break-even to about 66.4%), mileage and wear charges, disposition fee, insurance differences and early termination.
- Do not cite FTC pages. Attribution: "In our internal calculation, we modeled ...". Never "we tested". 90%, 1.5% and 1% rules of thumb are industry rules of thumb, not federal rules.

- **Action ID:** `A9` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** Lease vs Buy Calculator: Which Costs Less Over Your Hold
- **Page Type / Format / Medium:** tool | calculator | interactive tool
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** Is it cheaper to lease or buy this car? [PAA 6/6 on-topic (90% rule, 1.5% rule, 1% rule, lease or buy in 2026, dealers prefer, smartest way to buy); ac sweep 34 completions incl. 'lease vs buy car calculator']
- **Working Answer (Col 11):** On a $35,000 car over 36 months with a 60% residual and a 0.0025 money factor, leasing costs about $19,770 against $20,296 net for buying at a 58% resale and $23,096 at 50%, and buying only wins when the car resells above about 59.5% of its price (modeled, with the resale value as the reader's own assumption and sales tax excluded in the example).
- **Answer Placement (Col 12):** section 1: the calculator result and one-sentence answer directly under the H1

## Demand & Differentiation Context
- **Problem / Gap:** Seed auto-loan payoff calculator (6 people, 6 uses, 43 views; persona 34-year-old nurse trading in a car with a dealer quote in hand): after pricing the loan the next job is 'would leasing cost less for the 3 years I keep it?'. lookup: related, different job (coverage_lookup saved research/coverage-lookup.txt: /compare/auto-loan-vs-lease and /compare/buying-vs-leasing-a-car are articles with a fixed $35,000 example and tell readers to get quotes; /guides/auto-lease-buyout-calculator is lease-end; none lets the reader enter their own residual, money factor and resale, and no existing page computes the break-even resale value). Past charts held (2026-10-21) and dropped an article-format 'lease vs buy' (2026-12-14); this row is the calculator job only. Demand (SEMRUSH us 2026-12-16): lease vs buy calculator 720/mo KD 20 CPC $2.43. SERP: winnable, AI Overview, no forums (bank and credit-union calculators).
- **Keyword Evidence:** "Primary: 'lease vs buy calculator' 720/mo KD 20 CPC $2.43 (SEMRUSH us, 2026-12-16, source semrush, kd_source semrush). Supporting: autocomplete 'lease vs buy car calculator', 'lease vs buy car calculator edmunds', 'is leasing or buying car better' (34 completions, free, live; volumes not measured). Live SERP via DataForSEO; no DataForSEO volume used."
- **Why New Page / Angle:** Closest existing: /compare/auto-loan-vs-lease and /compare/buying-vs-leasing-a-car (qualitative comparison with a fixed example; same topic, different job: they say 'run your own numbers through the auto loan calculator', which cannot model a lease), /guides/how-to-buy-a-car (buying steps), /guides/auto-lease-buyout-calculator (lease-end buyout). coverage_lookup.py flagged the comparisons as related, not as an intent match; 2026-12-14-comparison.md dropped an article 'lease-vs-buy-a-car' as a duplicate of them, so this row is deliberately a calculator and cites both as the qualitative answer. Checked commits: none add a lease calculator. Independent duplicate decision: net-new at CHART-REVIEW, flagged for explicit review as the only row with a related comparison page.
- **Intent-Based Our Takeaway:** "Conditional: leasing is cheaper over a 36-month hold when the car resells for less than about 59.5% of its price (in the example), and buying wins above that, so a car that holds its value or a driver who keeps it past the lease favors buying; the break-even moves with the residual, money factor, APR and fees. It changes if you drive over the mileage cap, want to keep the car 7+ years, or your quote has a high money factor or large fees. Based on our internal modeling with the reader's own assumptions, not a quote; read the lease disclosure before signing."

## Eligible Internal & Testing Evidence Pool for Page Type `head-to-head-comparison` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`proprietary_reader_survey` (Completed First-Party & Sister-Site Reader Survey / Poll Data):** Use when an approved completed reader survey from this site or an overlapping sister portfolio site provides real respondent aggregates (N >= 25) relevant to this route.
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs/timelines where multi-scenario break-even or deployment math clarifies the choice.
- **`interactive_tool_or_calculator` (Interactive Calculator / Decision Widget):** Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.

## Generate Fresh Page-Specific Reviewer Note (Required — Jonathan Teplitsky)
- **Label:** `Publisher's Take` · **Angle:** Harvard Business School MBA, Amazon/Uber Operating Leader & Licensed Florida Real Estate Agent (#3440355)
- **Jonathan's Calm Executive Voice (CRITICAL):** Write 2 to 3 short, clean sentences (10–22 words per sentence; ~22–55 words total) in plain executive business English explaining ONE clear high-level takeaway and why the owner or buyer actually cares. NEVER cram multiple pricing tiers into a run-on sentence, and NEVER use robotic AI Mad-Libs ("The friction after month one is...", "The biggest trap...", "walk away", "on paper", "blow past your base seat").
- **Verified Background Context (reference ONLY when genuinely natural; never paste stiff boilerplate, never invent anecdotes, and never cite Dapper Labs):**
  - Harvard Business School MBA (2014-2016); B.A. Defense Language Institute Foreign Language Center (2013-2014)
  - Founder & CEO, Layer3Labs (2020-2025): led 15 developers building AI/Web3 tools, marketplaces, and 17 games; grew B2C platform to 1.5M+ users with $0 marketing spend; advised Bowlero, NBCU, Jane Goodall Institute
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Operations Manager, Uber (2015): relaunched UberFamily, cut operational costs 50% and grew driver utilization 30% via SQL/A-B testing
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write 2 to 3 short, clean sentences (10-22 words per sentence; roughly 22-55 words total) in calm, direct executive business English, as a founder advising another business owner or buyer across a table.
  - Focus on ONE clear high-level takeaway and explain why the owner or buyer actually cares (e.g., customer-facing output quality, impacting the entire organization, paying more across 3 or 4 subscriptions, losing search rankings, or surprise post-closing assessments). Do NOT cram multiple pricing tiers or technical table specs into a run-on sentence.
  - Use plain conditionals and natural transitions ('If your organization has more than...', 'If you're looking to...', 'However,...') with natural contractions (don't, it's, you're, can't).
  - NEVER use try-hard copywriter slang or AI Mad-Libs formulas: never write 'The friction after month one is...', 'After month one, the trap...', 'The biggest trap in...', 'Don't let a sticker price fool you', 'walk away', 'blow past your base seat', 'eat the whole group's allowance', or 'on paper'.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' constructions, academic phrasing ('Mathematical modeling shows...', 'cannot be discounted for individuals seeking'), or banned AI buzzwords (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - Only use 'we' when speaking naturally about real work your team runs (e.g., 'Getting off WordPress is one of the first sprints we complete with new clients.'). Never paste stiff boilerplate ('Based on our work optimizing operations across over 7...'), never invent anecdotes, never cite Dapper Labs, and never copy a sample quote verbatim.
- **Real Examples Written by Jonathan (Match This Calm, Direct Cadence — NEVER copy verbatim):**
  - "Business owners need to be careful when usage is almost at its limit. When ChatGPT hits its rolling cap, it will switch to a weaker model mid-conversation without warning, reducing the quality of output. This can cause issues if the content created is customer-facing."
  - "Wrike makes you buy seats in blocks of five, and if your organization has more than 15 users, you're pushed into a much more expensive plan. If you have a smaller team with basic task tracking, a simple per-seat tool like ClickUp or Trello makes much more financial sense."
  - "If you're looking to escape an expensive all-encompassing tool like Semrush, ensure you've done the proper financial calculations. Other tools may not cover the entire Semrush suite, so you may end up paying more after purchasing 3 or 4 new tool subscriptions."
  - "Getting off WordPress is one of the first sprints we complete with new clients. However, this requires a strict supervised process to ensure we don't lose hard-won search rankings."
  - "Most business owners only compare Stripe's base swipe rate and overlook international card fees and chargeback costs. If a big share of your customers are overseas, run the numbers on those extra fees before switching processors."
  - "Paying off your highest-interest debt first saves the most money, but may not have the biggest motivational impact. Knocking out a couple of smaller balances early gives people the momentum they need to actually stick with the plan."
- **Publish Registration (prefer dedicated voice call):** Run `python3 .claude/tools/mindmap-tracks.py generate-reviewer-note --route "/auto-loan/lease-vs-buy-calculator/" --title "Lease vs Buy Calculator: Which Costs Less Over Your Hold" --register` (or include `"reviewerNote": {"label": "Publisher's Take", "note": "<2-3 short calm executive sentences>"}` and run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/auto-loan/lease-vs-buy-calculator/" --note "<fresh 2-3 sentence quote>"`).

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/auto-loan",
    "title": "Auto Loan",
    "placementInstruction": "Link and call out `/auto-loan` (Auto Loan) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/interest-calculator",
    "title": "Auto Loan Interest Calculator: See What Your Car Loan Really Costs",
    "placementInstruction": "Link and call out `/auto-loan/interest-calculator` (Auto Loan Interest Calculator: See What Your Car Loan Really Costs) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/probate/cost-vs-trust-calculator",
    "title": "Probate vs Living Trust: What It Actually Costs to Skip Probate",
    "placementInstruction": "Link and call out `/probate/cost-vs-trust-calculator` (Probate vs Living Trust: What It Actually Costs to Skip Probate) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-047",
    "publicDescription": "A CRM consultancy building its own AI writing system",
    "relationship": "Client projects",
    "topic": "CRM & branded AI writing",
    "workSummary": "A writing system using the business’s existing articles to produce drafts in its own style, with a local search-quality checker.",
    "possibleUses": "Using a business’s past articles to draft in its own style, with repeatable content checks.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A CRM consultancy building its own AI writing system, we saw this exact workflow bottleneck around crm & branded ai writing...\" or \"As we saw working with A CRM consultancy building its own AI writing system, a tool like this fits best when...\"",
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
1. **Lease vs Buy Calculator** — H1, one-sentence answer with the worked number, and the calculator (lease payment split, total lease cost, loan payment, net cost of buying, break-even resale)
2. **How We Modeled a $35,000 Car** — Top-half 180-240 word 3-scenario model (resale 50%, 58%, 66% of price over 36 months) with table of lease cost, net buy cost and the difference; walk-away counterexample (high mileage, keeping the car 7+ years, or a resale below about 59.5% flips the answer)
3. **What Money Factor, Residual and Rent Charge Mean** — Federal lease disclosure terms (Regulation M 12 CFR 1013.4): gross and adjusted capitalized cost, residual, depreciation and any amortized amounts, rent charge; money factor x 2,400 as APR equivalent noted as an industry convention, not a federal figure
4. **What the Calculator Leaves Out** — Mileage overage, wear charges, disposition fee, insurance differences, state sales tax treatment, early termination; sources stated and tax excluded unless entered
5. **Lease vs Buy Questions** — FAQ from real PAA: 90%, 1.5% and 1% rules of thumb (stated as industry rules of thumb), is it better to lease or buy in 2026, do dealerships prefer leases
6. **Our Takeaway** — Conditional conclusion with the evidence basis and what would change it

## Approved Internal Outbound Links
- {"source": "/auto-loan/lease-vs-buy-calculator/", "target": "/auto-loan/payoff-calculator/", "section": "Our Takeaway", "anchor": "see how fast a loan pays off", "purpose": "buyer-side next step", "inspection": {"path": "reports/mindmap-pass/2026-12-16-tool-usage/inspections/spoke-auto-payoff.txt", "sha256": "9fe8b56267f8760eba87ba7d67f3bed66558cfb94f42cb4e36a8249c563431bc"}}
- {"source": "/auto-loan/lease-vs-buy-calculator/", "target": "/compare/auto-loan-vs-lease/", "section": "What the Calculator Leaves Out", "anchor": "read the loan versus lease comparison", "purpose": "qualitative factors the tool omits", "inspection": {"path": "reports/mindmap-pass/2026-12-16-tool-usage/inspections/compare-pages.txt", "sha256": "89902e798f867ddeee7dc89f7f10f5d086fba4affa50e9e7eaa5c3cb7df3661b"}}

## Reviewer Guardrails (Must Respect)
- CR-1 (substantive): Compute the automatic-termination month from the ORIGINAL amortization schedule (84 months at 0.6%/6.75%/30 years, midpoint backstop month 181) regardless of extra payments; compute only the request month from the actual balance (44 with $200 extra). Re-run tool-models.py, refresh out.json and its hash in the manifest, and restate A7 answer/takeaway/table/FAQ and the calculator logic: with $200 extra, request after about 44 months ($8,030 if cancelled then), automatic end still 84 months ($15,330 worst case); label the actual-balance request as dependent on written request, good payment history, no junior lien and value evidence. The calculator's 'PMI saved by extra payments' output must be framed as saved only if the servicer grants the early request.
- CR-2 (substantive): At WRITE, run the on-disk 5-Signal check (P1 number+unit, top-half model, counterexample, calculator link, wired Publisher's Take) on every link-source page before editing. For any that fail, either backfill additively with content_gen.py in the same edit (preserving title, h1, slug, prose) or drop that placement. Each of A7, A8, A9 still needs at least 2 inbound links, which the CROSS_LINKS hub lists plus the capital-gains and down-payment spoke edits supply. The A9 decision to leave the compare pages unedited is accepted (3 inbound placements remain).
- CR-3 (substantive): State each scenario's sources and uses in the table (net proceeds, new debt, extra cash from the buyer, cash taken out) so every scenario balances, correct the scenario A label, and have the calculator warn when replacement price exceeds net proceeds plus new debt plus cash paid in. Keep the stated assumption that recognized gain is taxed depreciation-first at the 25% unrecaptured section 1250 ceiling (the saved IRS instructions do not specify ordering; accepted as a disclosed conservative assumption) and keep NIIT, state tax and AMT as stated exclusions.
- CR-4 (minor): Attribute Reg M only to the disclosure definitions and describe the payment formula as the standard lease-payment calculation shown on the page; state the omitted opportunity cost and purchase sales tax in 'What the Calculator Leaves Out'. Keep the 59.5% break-even tied to the stated example inputs.
- REQ-5 (requestCoverage): FAIL: page plan, sources and 66/84/$182.50 base figures are correct, but the extra-payment automatic-termination figures (56 months, $10,220) contradict the saved CFPB source; see CR-1 and CR-2 (link-source 5-Signal verification). Acceptance text itself (66/84 at 0.6%) is satisfiable once CR-1 is fixed.
- CR-1
- CR-2
- CR-3
- CR-4

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write",
  "route": "/auto-loan/lease-vs-buy-calculator/",
  "readerQuestion": "Is it cheaper to lease or buy this car? [PAA 6/6 on-topic (90% rule, 1.5% rule, 1% rule, lease or buy in 2026, dealers prefer, smartest way to buy); ac sweep 34 completions incl. 'lease vs buy car calculator']",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/approval-manifest.json",
      "sha256": "8a930b6d67ced2c1b3b929d655b65643647d6631c095c8f385f26763125ad890"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/chart-review.json",
      "sha256": "e4405fcce6259c8b2f2cceb1134aebdebb950d8bbeeb45679fbc7bc3f8263564"
    },
    "actionId": "A9"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Calculator and result directly under the H1",
    "reason": "The answer flips with the reader's residual, money factor and resale, which an article's fixed example cannot reflect, so only a calculator resolves 'cheaper for me'.",
    "readerInputs": [
      "Vehicle price",
      "Down payment or cap cost reduction",
      "Residual value",
      "Money factor or APR",
      "Lease term",
      "Fees",
      "Loan APR and term",
      "Expected resale value",
      "Hold period"
    ],
    "interaction": {
      "decision": "build",
      "reason": "Break-even resale value depends on all of the reader's quote numbers at once; a calculator that outputs it is the useful answer."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "A table plus a cost-by-resale bar updates live; motion would add nothing."
    }
  },
  "basis": "modeled",
  "decisionGap": "Existing pages compare leasing and buying in words with a fixed example, so a reader holding a dealer quote cannot see the break-even resale value for their own residual, money factor and loan.",
  "finding": "On a $35,000 car with $3,000 down on both paths, a 60% residual, a 0.0025 money factor (6.0% APR equivalent), 36 months and $1,000 of fees on each side, the lease payment is $438.06 (depreciation $305.56 plus rent charge $132.50) and the lease total is $19,770. A 6.5% 60-month loan costs $626.12 a month with a $14,055 balance after 36 months. Buying nets $23,096 at a 50% resale value, $20,296 at 58% and $17,496 at 66%, so buying wins only when the car resells above about 59.5% of its price ($20,826). Sales tax is excluded in the example.",
  "conditions": "The resale value is the reader's own assumption; sales tax is zero in the example; the lease and the hold cover the same 36 months; the opportunity cost of the cash put down, mileage and wear charges, disposition fees and insurance differences are left out.",
  "whatWouldChange": "Driving over the mileage cap, keeping the car 7 or more years, a high money factor or large fees on the quote, a car that holds its value better than the residual implies, or a purchase sales tax (6% moves the break-even from 59.5% to about 66.4%) would change which path costs less.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-16-tool-usage/evidence/lease-vs-buy-calculator/cases.json",
    "sha256": "94e4f049855247cd3d991eab1542906d2b382797c8f27ad96d2ebd087345009a"
  },
  "caseDecisions": "Retrieved cases.json was reviewed. The matches are anonymized client and operator records that do not support a claim about car lease outcomes, so no client or operator record is used. The page attributes its figures to our internal calculation.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/coverage-lookup.txt",
      "sha256": "df8722cee37c7147f558f7741707ac3da0ff2f44e815bd851c3fb6693280e061"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/volumes-raw.json",
      "sha256": "670df670dd70aa087dd9d07bf482d5ac6198d103e25640a738d0d434d09eeb2b"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/serp.json",
      "sha256": "827161b205fffe1ff61a7ecef1dacc65c826a63d4304e6347f8d5aac55223634"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/autocomplete.lease-vs-buy-car.csv",
      "sha256": "1e54056f03df0ac947b1615a99f8e1bf7ad0d142548365bd47bc5209d6abc88a"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/sources/reg-m-1013-4.txt",
      "sha256": "8c4d9ffc08ad5be3b9bd23c1861155abfbfcaecccfee786af31c0ce0758d3930"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/tool-models.py",
      "sha256": "60b8377529b05363ebcdbb7fde48932f94ba86c2d2cd33c853be50cea468810d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/tool-models.out.json",
      "sha256": "a0821a919eb96a45aa0d5826bb44ac9b16fac8b82d06f4d9845738bce0a26539"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/readiness.md",
      "sha256": "86ba8e29869c0dba01a0fac4d52688031990fdd5b846fb8f090a120000546ab6"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "src/components/LeaseVsBuyCalculator.tsx",
      "sha256": "b16b6d70dc1ee6dc4decd87f39855d54fb050ce899bdf9bec8fec12ed0148a99"
    },
    {
      "path": "src/lib/lease-vs-buy.ts",
      "sha256": "d89c38a79ce104d5baefd11b1b347caf7091c3e17c2032cac69d1fee72ea8c8a"
    }
  ],
  "method": "Lease: adjusted capitalized cost = price minus cap cost reduction; residual = price x residual %; depreciation part = (adjusted cap cost minus residual) / term; rent charge = (adjusted cap cost plus residual) x money factor; payment = depreciation part plus rent charge; lease total = cap cost reduction plus fees plus payments (plus lease sales tax). Buy: standard amortizing loan on price plus purchase tax minus down; net cost = down plus fees plus loan payments over the hold minus (resale value minus the loan balance at the end of the hold). Break-even resale % = (cash out minus lease total plus ending balance) / price.",
  "units": "USD, USD per month, months, percent of price",
  "limitations": "The payment formula (rent charge on the sum of adjusted cap cost and residual, money factor x 2,400 as APR) is industry convention; Regulation M defines the disclosure terms only. No opportunity cost of cash tied up, mileage or wear charges, disposition fee, insurance or early termination.",
  "counterexample": "When the car resells above about 59.5% of its price, or you keep it well past the lease term, buying costs less; when it resells below that, leasing does.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-16-tool-usage/evidence/lease-vs-buy-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/evidence/lease-vs-buy-calculator/model.py",
      "sha256": "a8ddb0ed239cb0882565c4dd404735fee9bfd25c9c8fb7189c28f088dc44347a"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/sources/reg-m-1013-4.txt",
        "sha256": "8c4d9ffc08ad5be3b9bd23c1861155abfbfcaecccfee786af31c0ce0758d3930"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/evidence/lease-vs-buy-calculator/output.json",
      "sha256": "52c8901a940c3f87d33d68cab267842c6994d28850cdbb40a597ae04689b3fd9"
    }
  },
  "sourceUrls": [
    {
      "url": "https://www.ecfr.gov/current/title-12/section-1013.4",
      "checkedAt": "2026-12-16"
    }
  ],
  "takeaway": "Leasing costs less over 36 months when the car resells for less than about 59.5% of its price, and buying wins above that, so a car that holds its value or a driver who keeps it past the lease favors buying. Basis: our internal calculation using the quote terms you enter. It changes with mileage over the cap, a high money factor or large fees, or a 7-year hold.",
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Resale value is the reader's assumption; several costs left out.",
    "publicMethod": "In our internal calculation, we modeled leasing against buying a $35,000 car at three resale values; the quote terms and assumptions are shown beside the table on the page.",
    "placement": "First finding in the top half of the page, repeated in Our Takeaway."
  },
  "growth": {
    "originRoutine": "mindmap-pass tool-usage 2026-12-16",
    "queryFamily": "is it cheaper to lease or buy this car",
    "hypothesis": "A calculator with a sourced worked example answers the head-term query better than rules-only pages.",
    "primaryMetric": "incremental Google clicks",
    "baseline": "not-yet-published",
    "comparator": "age-matched new calculator cohort",
    "reviewWindows": {
      "day28": "first 28 complete live days",
      "day56": "second 28 complete live days"
    },
    "outcomeStatus": "not-yet-published"
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "inputs": {
    "price": 35000,
    "cap_reduction": 3000,
    "residual_pct": 60,
    "mf": 0.0025,
    "term": 36,
    "fees_lease": 1000,
    "lease_tax_pct": 0,
    "down": 3000,
    "apr": 0.065,
    "loan_term": 60,
    "fees_buy": 1000,
    "buy_tax_pct": 0,
    "hold": 36,
    "units": "USD, months"
  },
  "scenarios": [
    {
      "price": 35000,
      "resale_pct": 50,
      "lease_payment": 438.06,
      "lease_depreciation_part": 305.56,
      "lease_rent_charge": 132.5,
      "apr_equivalent_pct": 6.0,
      "lease_total_cost": 19770.0,
      "loan_payment": 626.12,
      "loan_balance_at_hold_end": 14055.43,
      "assumed_resale": 17500.0,
      "buy_net_cost": 23095.63,
      "buy_minus_lease": 3325.63,
      "break_even_resale_pct": 59.5,
      "break_even_resale_dollars": 20825.63
    },
    {
      "price": 35000,
      "resale_pct": 58,
      "lease_payment": 438.06,
      "lease_depreciation_part": 305.56,
      "lease_rent_charge": 132.5,
      "apr_equivalent_pct": 6.0,
      "lease_total_cost": 19770.0,
      "loan_payment": 626.12,
      "loan_balance_at_hold_end": 14055.43,
      "assumed_resale": 20300.0,
      "buy_net_cost": 20295.63,
      "buy_minus_lease": 525.63,
      "break_even_resale_pct": 59.5,
      "break_even_resale_dollars": 20825.63
    },
    {
      "price": 35000,
      "resale_pct": 66,
      "lease_payment": 438.06,
      "lease_depreciation_part": 305.56,
      "lease_rent_charge": 132.5,
      "apr_equivalent_pct": 6.0,
      "lease_total_cost": 19770.0,
      "loan_payment": 626.12,
      "loan_balance_at_hold_end": 14055.43,
      "assumed_resale": 23100.0,
      "buy_net_cost": 17495.63,
      "buy_minus_lease": -2274.37,
      "break_even_resale_pct": 59.5,
      "break_even_resale_dollars": 20825.63
    }
  ],
  "boundary_with_6pct_purchase_tax": {
    "price": 35000,
    "resale_pct": 58,
    "lease_payment": 438.06,
    "lease_depreciation_part": 305.56,
    "lease_rent_charge": 132.5,
    "apr_equivalent_pct": 6.0,
    "lease_total_cost": 19770.0,
    "loan_payment": 667.21,
    "loan_balance_at_hold_end": 14977.82,
    "assumed_resale": 20300.0,
    "buy_net_cost": 22697.22,
    "buy_minus_lease": 2927.22,
    "break_even_resale_pct": 66.36,
    "break_even_resale_dollars": 23227.22
  },
  "boundary_zero_money_factor": {
    "price": 35000,
    "resale_pct": 58,
    "lease_payment": 305.56,
    "lease_depreciation_part": 305.56,
    "lease_rent_charge": 0.0,
    "apr_equivalent_pct": 0.0,
    "lease_total_cost": 15000.0,
    "loan_payment": 626.12,
    "loan_balance_at_hold_end": 14055.43,
    "assumed_resale": 20300.0,
    "buy_net_cost": 20295.63,
    "buy_minus_lease": 5295.63,
    "break_even_resale_pct": 73.13,
    "break_even_resale_dollars": 25595.63
  },
  "counterexample": {
    "case": "Car resells above the break-even percent, or you keep it far past the lease term",
    "note": "Buying wins when resale is above about 59.5% of price in the worked example."
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-16-tool-usage/research/coverage-lookup.txt`
```
coverage_lookup: 5 candidate(s) vs 1004 repo pages / 1059 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1620 past-chart lines

### /mortgage/pmi-calculator/  — row - · create new content
keyword: pmi calculator; when does pmi drop off; remove pmi
reader question (new page intent): How much is my PMI and when can I drop it?
lookup terms: pmi drop off remove   format cues: calculator

Possible existing homes: none found in the repo page data, the search index or the sitemaps.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-10-14.md [exclusions] - **stimulus check 2026, 401k/IRA contribution limits 2026, 2027 calendar, chinese new year 2027, social security office/appointment/number/name change:** DROP. These came from expansion but are off-brief or navigational
- 2026-10-27-podcast.md [table] | 4 | Direct intent (podcast: How to Money #1117 "Cutting Up 13 Credit Cards"). Cluster: does closing a credit card hurt your credit score 1,900/mo KD 21 (DataForSEO measured); ac: does closing a credit card affect/lower
- 2026-10-28-autocomplete.md [exclusions] - `mortgage payment calculator with pmi` (2,400, KD 66), down payment and home affordability variants (`home affordability calculator by income` est.; `how much is 10 percent down payment` 10): DROP, /mortgage/ calculato
- 2026-11-16-xtrends.md [table] | Lens 1 direct intent plus release news (Google blog Nov 13 2026). lookup: no match in repo, sitemap or past charts; /roundup/best-budgeting-apps is an app ranking (different reader goal). Autocomplete question sweep ru
- 2026-11-23-xtrends.md [exclusions] - GTA 6 PlayStation refund: DROP. Sony policy verified (14-day cancel only before download/stream starts; faulty content exempt) but gaming-consumer topic is off-mission for a personal finance site, no existing games con
- 2026-11-30-musk-child-share.md [table] | Page (2026-10-19) uses the Oct 16 close ($146.03) as the latest price context and says Musk 'did not set up a claim website' with no mention that SpaceX tied the gift to Trump Accounts on Nov 25. Reader intent (buy SPC
Commits naming the topic: none
Same run overlap: none

### /real-estate/1031-exchange-calculator/  — row - · create new content
keyword: 1031 exchange calculator; depreciation recapture 1031 deferral
reader question (new page intent): How much tax does a 1031 exchange defer on my rental sale?
lookup terms: v1031 exchange depreciation recapture deferral   format cues: calculator

Possible existing homes: none found in the repo page data, the search index or the sitemaps.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-10-21-tool-usage.md [table] | 3 | Lens 1 (tool usage, real-estate — same persona, reading the body). The page's howItWorks states "For 2024, long-term CG rates are 0% (taxable income under ~$47,025 single / ~$94,050 married) … 20% (income above ~$5
- 2026-10-21-tool-usage.md [table] | 12 | Lens C (monetize, real-estate). Result = an estimated federal tax on the sale incl. recapture. Verdict fit — YMYL → books. Pick types: RE-investor tax strategy, advanced RE tax planning, annual income-tax guide. |
- 2026-10-21-tool-usage.md [table] | Rental sale tax (capital gains + recapture) | capital gains tax on rental property (880); rental property capital gains calculator (110); How much capital gains will I pay on a rental property? (PAA) | intent mismatch 
- 2026-10-28-autocompl
```
### `reports/mindmap-pass/2026-12-16-tool-usage/research/volumes-raw.json`
```
{
 "rows": [
  {
   "keyword": "pmi calculator",
   "volume": 6600,
   "volume_low": 6600,
   "volume_high": 6600,
   "kd": "48",
   "cpc": "1",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "when does pmi drop off",
   "volume": 260,
   "volume_low": 260,
   "volume_high": 260,
   "kd": "25",
   "cpc": "0.42",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "how to remove pmi",
   "volume": 1600,
   "volume_low": 1600,
   "volume_high": 1600,
   "kd": "28",
   "cpc": "0.82",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "pmi removal calculator",
   "volume": 1000,
   "volume_low": 1000,
   "volume_high": 1000,
   "kd": "6",
   "cpc": "2.96",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "1031 exchange calculator",
   "volume": 590,
   "volume_low": 590,
   "volume_high": 590,
   "kd": "14",
   "cpc": "1.3",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "depreciation recapture calculator",
   "volume": 390,
   "volume_low": 390,
   "volume_high": 390,
   "kd": "13",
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
   "keyword": "lease vs buy calculator",
   "volume": 720,
   "volume_low": 720,
   "volume_high": 720,
   "kd": "20",
   "cpc": "2.43",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "savings goal calculator",
   "volume": 2900,
   "volume_low": 2900,
   "volume_high": 2900,
   "kd": "50",
   "cpc": "1.9",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "closing cost calculator",
   "volume": 18100,
   "volume_low": 18100,
   "volume_high": 18100,
   "kd": "57",
   "cpc": "2.08",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "pmi cost calculator",
   "volume": 170,
   "volume_low": 170,
   "volume_high": 170,
   "kd": "42",
   "cpc": "3.35",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  }
 ],
 "notes": [
  "volume: using semrush (quality order semrush > dataforseo)",
  "semrush returned volume for 10/10 phrases",
  "kd: using semrush (quality order semrush > dataforseo)",
  "Autocomplete: 10/10 rows corroborated live"
 ]
}

```
### `reports/mindmap-pass/2026-12-16-tool-usage/research/serp.json`
```
{
 "rows": [
  {
   "keyword": "pmi calculator",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "myhome.freddiemac.com",
    "www.nerdwallet.com",
    "www.oxfordbank.bank",
    "www.hsh.com",
    "www.washtrustmortgage.com",
    "smartasset.com",
    "www.creditkarma.com",
    "www.experian.com",
    "www.guildmortgage.com"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9,
    "people_also_ask": 1,
    "related_searches": 1
   },
   "paa": [
    "How much is PMI on a $500,000 loan?",
    "How do I calculate my PMI?",
    "Does PMI go away once you hit 20%?",
    "How much is PMI on a $300,000 home?",
    "Is removing PMI a good idea?",
    "What happens if I pay an extra $100 a month on my 30 year mortgage?"
   ],
   "related_searches": [
    "Free pmi calculator",
    "Pmi calculator weight",
    "PMI calculator to remove",
    "PMI calculator FHA",
    "How much is PMI monthly",
    "How much is PMI on a 500k house",
    "Radian pmi calculator",
    "MGIC pmi calculator"
   ],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present",
   "se_results_count": 84
  },
  {
   "keyword": "when does pmi drop off",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "maxloans.com",
    "www.premiermtg.com",
    "www.realtyohio.com",
    "valor.mortgage",
    "ironpointmortgage.com",
    "vignetterealty.com",
    "www.midwestloanservices.com",
    "www.metromountainmortgage.com",
    "www.apgfcu.com"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9,
    "people_also_ask": 1
   },
   "paa": [
    "Does PMI go away after 20 percent?",
    "Does PMI automatically fall off at 78%?",
    "What is the average PMI per month for a $300,000 home?",
    "Does PMI go away at 20%?",
    "Is removing PMI a good idea?",
    "How much is PMI insurance on a $400,000 house?"
   ],
   "related_searches": [],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present",
   "se_results_count": 58
  },
  {
   "keyword": "1031 exchange calculator",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "calk-usa.com",
    "www.magnifyequity.com",
    "olympic1031.com",
    "moodyexchange.com",
    "www.bakertilly.com",
    "multicalify.com",
    "www.1031federal.com",
    "www.utah4sale.com",
    "www.turner1031.com"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9,
    "people_also_ask": 1
   },
   "paa": [
    "What is the 95% rule in a 1031 exchange?",
    "How much does a 1031 exchange usually cost?",
    "Is it better to pay capital gains or do a 1031 exchange?",
    "What is the 1031 200% rule?",
    "What is the downside of a 1031 exchange?",
    "What is a poor man's 1031 exchange?"
   ],
   "related_searches": [],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present",
   "se_results_count": 58
  },
  {
   "keyword": "lease vs buy calculator",
   "verdict": "winna
```
### `reports/mindmap-pass/2026-12-16-tool-usage/research/autocomplete.lease-vs-buy-car.csv`
```
seed,suggestion,via
lease vs buy car,what lease vs buy car means,question:what
lease vs buy car,what lease vs buy car should i get,question:what
lease vs buy car,what's better lease or buy car,question:what
lease vs buy car,lease vs buy car calculator,question:what
lease vs buy car,lease vs buy car reddit,question:what
lease vs buy car,lease vs buy car canada,question:what
lease vs buy car,lease vs buy car pros cons,question:what
lease vs buy car,lease vs buy car calculator edmunds,question:what
lease vs buy car,leasing vs buying car tax benefits,question:what
lease vs buy car,how lease vs buy car works,question:how
lease vs buy car,is it better to.lease or buy a car,question:how
lease vs buy car,why lease vs buy car,question:why
lease vs buy car,why lease vs own car,question:why
lease vs buy car,why lease or buy a car,question:why
lease vs buy car,lease v buy car,question:why
lease vs buy car,is lease vs buy car worth it,question:is
lease vs buy car,is lease vs buy car cheaper,question:is
lease vs buy car,is leasing or buying car better,question:is
lease vs buy car,does lease vs buy car affect credit score,question:does
lease vs buy car,does lease vs buy car matter,question:does
lease vs buy car,can lease vs buy cars,question:can
lease vs buy car,can lease vs buy car reddit,question:can
lease vs buy car,is it better to lease a car than buy it,question:can
lease vs buy car,should lease or buy car,question:should
lease vs buy car,when should you lease vs buy car,question:should
lease vs buy car,when to lease vs buy car,question:when
lease vs buy car,when should i lease vs buy a car,question:when
lease vs buy car,when to lease vs buy,question:when
lease vs buy car,where lease vs buy car 2024,question:where
lease vs buy car,where lease vs buy car in usa,question:where
lease vs buy car,is car lease better than buying in india,question:where
lease vs buy car,which lease vs buy car is best,question:which
lease vs buy car,which is better lease or buy car,question:which
lease vs buy car,who should lease vs buy a car,question:which

```
### `reports/mindmap-pass/2026-12-16-tool-usage/research/sources/reg-m-1013-4.txt`
```
URL: eCFR 12 CFR 1013.4 (Regulation M, content of disclosures)
Retrieved UTC: 2026-12-16T19:17:05.732444+00:00


§ 1013.4 Content of disclosures.
For any consumer lease subject to this part, the lessor shall disclose the following information, as applicable:
(
a
)
Description of property.
  A brief description of the leased property sufficient to identify the property to the lessee and lessor.
(
b
)
Amount due at lease signing or delivery.
  The total amount to be paid prior to or at consummation or by delivery, if delivery occurs after consummation, using the term “amount due at lease signing or delivery.” The lessor shall itemize each component by type and amount, including any refundable security deposit, advance monthly or other periodic payment, and capitalized cost reduction; and in motor vehicle leases, shall itemize how the amount due will be paid, by type and amount, including any net trade-in allowance, rebates, noncash credits, and cash payments in a format substantially similar to the model forms in 
appendix A of this part
.
(
c
)
Payment schedule and total amount of periodic payments.
  The number, amount, and due dates or periods of payments scheduled under the lease, and the total amount of the periodic payments.
(
d
)
Other charges.
  The total amount of other charges payable to the lessor, itemized by type and amount, that are not included in the periodic payments. Such charges include the amount of any liability the lease imposes upon the lessee at the end of the lease term; the potential difference between the residual and realized values referred to in 
paragraph (k)
 of this section is excluded.
(
e
)
Total of payments.
  The total of payments, with a description such as “the amount you will have paid by the end of the lease.” This amount is the sum of the amount due at lease signing (less any refundable amounts), the total amount of periodic payments (less any portion of the periodic payment paid at lease signing), and other charges under 
paragraphs (b)
, 
(c)
, and 
(d)
 of this section. In an open-end lease, a description such as “you will owe an additional amount if the actual value of the vehicle is less than the residual value” shall accompany the disclosure.
(
f
)
Payment calculation.
  In a motor vehicle lease, a mathematical progression of how the scheduled periodic payment is derived, in a format substantially similar to the applicable model form in 
appendix A of this part
, which shall contain the following:
(
1
)
Gross capitalized cost.
  The gross capitalized cost, including a disclosure of the agreed upon value of the vehicle, a description such as “the agreed upon value of the vehicle [state the amount] and any items you pay for over the lease term (such as service contracts, insurance, and any outstanding prior credit or lease balance),” and a statement of the lessee's option to receive a separate written itemization of the gross capitalized cost. If requested by the lessee, the itemization shall be provided before consummation.
(
2
)
Capitalized cost reduction.
  The capitalized cost reduction, with a description such as “the amount of any net trade-in allowance, rebate, noncash credit, or cash you pay that reduces the gross capitalized cost.”
(
3
)
Adjusted capitalized cost.
  The adjusted capitalized cost, with a description such as “the amount used in calculating your base [periodic] payment.”
(
4
)
Residual value.
  The residual value, with a description such as “the value of the vehicle at t
```
### `reports/mindmap-pass/2026-12-16-tool-usage/research/tool-models.py`
```
"""Deterministic worked examples for the 2026-12-16 tool-usage briefs (PMI, 1031, lease vs buy).
Pure arithmetic from stated inputs; no network. Output: tool-models.out.json"""
import json, math

def pmt(p, r_annual, n):
    r = r_annual/12
    return p/n if r == 0 else p*r/(1-(1+r)**-n)

# ---------- 1) PMI: when does it end (HPA 1998: request at 80%, auto at 78%, midpoint cap) ----------
def pmi_case(price, down, rate, term_yrs, pmi_rate, extra=0.0, lump=0.0):
    loan = price-down-lump  # lump = one-time principal prepayment at month 1
    n = term_yrs*12; pay = pmt(price-down, rate, n)
    bal = price-down-lump; r = rate/12
    pm = (price-down)*pmi_rate/12  # PMI on original loan amount (tool convention)
    req=auto=None; paid=0.0
    for m in range(1, n+1):
        bal = bal*(1+r) - pay - extra
        if bal < 0: bal = 0
        if req is None and bal <= 0.80*price: req = m
        if auto is None and bal <= 0.78*price: auto = m
        if req is not None and m <= (auto or n): pass
    # PMI is paid until request month (borrower requests) ; worst case auto month ; hard stop = midpoint
    mid = n//2 + 1
    def stop(x): return min(x or mid, mid)
    return {"price":price,"down":down,"loan":price-down,"ltv_pct":round(100*(price-down)/price,2),
            "rate":rate,"pmi_rate":pmi_rate,"monthly_pmi":round(pm,2),"monthly_pi":round(pmt(price-down,rate,n),2),
            "extra_per_month":extra,"lump":lump,
            "request_month_80pct":req,"auto_month_78pct":auto,"midpoint_month":mid,
            "pmi_total_if_request":round(pm*(stop(req)),2),"pmi_total_if_auto":round(pm*(stop(auto)),2)}

pmi = [
 pmi_case(425000,60000,0.0675,30,0.006),
 pmi_case(425000,60000,0.0675,30,0.006,extra=200),
 pmi_case(425000,60000,0.0675,30,0.010),
]
# counterexample: value-based removal needs appraisal; here show 20% down -> no PMI
pmi_no = {"price":425000,"down":85000,"ltv_pct":80.0,"note":"20% down: loan-to-value 80%, no PMI needed on a conventional loan"}

# ---------- 2) 1031 exchange: realized/recognized/deferred, tax priced like src/lib/rental-sale-tax.ts ----------
LTCG_TOPS={"mfj":(98900,613700)}
def sale_tax(gain_recognized, depreciation, other_income, status="mfj"):
    g=max(0,gain_recognized); rec=min(depreciation,g); rem=g-rec
    t0,t15=LTCG_TOPS[status]; start=other_income+rec; end=start+rem
    sl=lambda lo,hi:max(0,min(end,hi)-max(start,lo))
    return round(rec*0.25 + sl(t0,t15)*0.15 + sl(t15,1e18)*0.20,2), round(rec,2), round(rem,2)

def x1031(sale, sell_pct, basis_cost, improv, depr, other_income, repl_price, old_mortgage, new_mortgage, cash_in_hand):
    amount_realized = sale*(1-sell_pct/100)
    adj_basis = basis_cost+improv-depr
    realized = amount_realized-adj_basis
    # boot: cash received + net mortgage relief (old debt paid off minus new debt placed, floored at 0 each side netted with cash paid in)
    cash_paid_in = max(0.0, repl_price - (amount_realized - old_mortgage) - new_mortgage) if cash_in_hand==0 else 0.0
    net_relief = max(0.0, old_mortgage - new_mortgage - cash_paid_in)
    boot = cash_in_hand + net_relief
    recognized = max(0.0, min(realized, boot))
    deferred = realized-recognized
    tax_sale, rec_a, rem_a = sale_tax(realized, depr, other_income)
    tax_ex, rec_b, rem_b = sale_tax(recognized, depr, other_income)
    new_basis = repl_price - deferred if recognized>=0 else None
    return {"amount_realized":round(amount_realized,2),"adjusted_basis":round(adj_basis,2),"realized_gain":round(realized,
```
### `reports/mindmap-pass/2026-12-16-tool-usage/research/tool-models.out.json`
```
{
 "pmi": [
  {
   "price": 425000,
   "down": 60000,
   "loan": 365000,
   "ltv_pct": 85.88,
   "rate": 0.0675,
   "pmi_rate": 0.006,
   "monthly_pmi": 182.5,
   "monthly_pi": 2367.38,
   "extra_per_month": 0.0,
   "lump": 0.0,
   "request_month_80pct": 66,
   "auto_month_78pct": 84,
   "midpoint_month": 181,
   "pmi_total_if_request": 12045.0,
   "pmi_total_if_auto": 15330.0
  },
  {
   "price": 425000,
   "down": 60000,
   "loan": 365000,
   "ltv_pct": 85.88,
   "rate": 0.0675,
   "pmi_rate": 0.006,
   "monthly_pmi": 182.5,
   "monthly_pi": 2367.38,
   "extra_per_month": 200,
   "lump": 0.0,
   "request_month_80pct": 44,
   "auto_month_78pct": 56,
   "midpoint_month": 181,
   "pmi_total_if_request": 8030.0,
   "pmi_total_if_auto": 10220.0
  },
  {
   "price": 425000,
   "down": 60000,
   "loan": 365000,
   "ltv_pct": 85.88,
   "rate": 0.0675,
   "pmi_rate": 0.01,
   "monthly_pmi": 304.17,
   "monthly_pi": 2367.38,
   "extra_per_month": 0.0,
   "lump": 0.0,
   "request_month_80pct": 66,
   "auto_month_78pct": 84,
   "midpoint_month": 181,
   "pmi_total_if_request": 20075.0,
   "pmi_total_if_auto": 25550.0
  }
 ],
 "pmi_no_pmi_case": {
  "price": 425000,
  "down": 85000,
  "ltv_pct": 80.0,
  "note": "20% down: loan-to-value 80%, no PMI needed on a conventional loan"
 },
 "x1031": [
  {
   "scenario": "A full deferral: buy $500,000, keep $200,000 debt-equivalent",
   "amount_realized": 423000.0,
   "adjusted_basis": 217500,
   "realized_gain": 205500.0,
   "cash_received": 0,
   "net_mortgage_relief": 0.0,
   "boot": 0.0,
   "recognized_gain": 0.0,
   "deferred_gain": 205500.0,
   "tax_if_sold_no_exchange": 36825.0,
   "tax_this_year_with_exchange": 0.0,
   "tax_deferred": 36825.0,
   "replacement_basis_carryover": 294500.0,
   "replacement_price": 500000
  },
  {
   "scenario": "B boot from cash: buy $450,000, take $50,000 cash",
   "amount_realized": 423000.0,
   "adjusted_basis": 217500,
   "realized_gain": 205500.0,
   "cash_received": 50000,
   "net_mortgage_relief": 0.0,
   "boot": 50000.0,
   "recognized_gain": 50000.0,
   "deferred_gain": 155500.0,
   "tax_if_sold_no_exchange": 36825.0,
   "tax_this_year_with_exchange": 12500.0,
   "tax_deferred": 24325.0,
   "replacement_basis_carryover": 294500.0,
   "replacement_price": 450000
  },
  {
   "scenario": "C mortgage relief: buy $380,000, new mortgage $100,000",
   "amount_realized": 423000.0,
   "adjusted_basis": 217500,
   "realized_gain": 205500.0,
   "cash_received": 0,
   "net_mortgage_relief": 43000.0,
   "boot": 43000.0,
   "recognized_gain": 43000.0,
   "deferred_gain": 162500.0,
   "tax_if_sold_no_exchange": 36825.0,
   "tax_this_year_with_exchange": 10750.0,
   "tax_deferred": 26075.0,
   "replacement_basis_carryover": 217500.0,
   "replacement_price": 380000
  }
 ],
 "lease_vs_buy": [
  {
   "price": 35000,
   "lease_payment_before_tax": 438.06,
   "lease_depreciation_part": 305.56,
   "lease_rent_charge": 132.5,
   "equivalent_apr_pct": 6.0,
   "lease_total_cost_36mo": 19770.0,
   "loan_payment": 626.12,
   "loan_balance_at_hold_end": 14055.43,
   "assumed_resale_pct": 50,
   "assumed_resale": 17500.0,
   "buy_net_cost_36mo": 23095.63,
   "buy_minus_lease": 3325.63,
   "break_even_resale_pct": 59.5
  },
  {
   "price": 35000,
   "lease_payment_before_tax": 438.06,
   "lease_depreciation_part": 305.56,
   "lease_rent_charge": 132.5,
   "equivalent_apr_pct": 6.0,
   "lease_total_cost_36mo": 19770.0,
   "loan_payment": 626.12,
   "loan_balance_at_hold_end": 14055.43,
   "
```
### `reports/mindmap-pass/2026-12-16-tool-usage/readiness.md`
```
# Readiness report: tool-usage mindmap BUILD, 2026-12-16 (themodernwallet.com)

Job: tool-usage-2026-12-16 | runId b0659b472b964b34b462198a56fa331e | author mindmap-build | preparationMode: full (unattended *-auto caller)
Authorization: caller tool-usage-mindmap-auto (saved routine), publication scope commit/push/liveVerification/indexNow, site themodernwallet.com only.

## Instruction delivery
36/36 parts delivered for preflight-build; `workflow-preflight.py check` returned `delivery-complete-sources-current`. Source hashes (manifest.json): _decision-evidence f223171d53f0, _testing-labels 8187e16c8454, _experience f434b01c0528, _workflow-checkpoints 26a0d28b0830, _mindmap-execution de95f176117c, _keyword-demand-ladder c42fde201746, _content-review-policy 01059b4fe595, mindmap-pass 7a17009e384b, phase-build-brief 3cc3df533c51, phase-0-discover 65437e1c9898, tool-usage-mindmap-auto 11cad88055e8, chart obligations 782d7b5f7b09.

## Application map
| Rule | Decision / artifact |
|---|---|
| Original intake reconciled | All 10 picked tools accounted: 3 tool-fix rows (mortgage A1, budget A3, tax-resolution A5), 3 tool-monetize rows (mortgage A2, budget A4, stock lasser2027 A6), 3 new-tool rows (A7 PMI, A8 1031, A9 lease vs buy), 3 inbound-link rows (L1-L3), 6 `Walked, no friction` lines. Brief hash 97f2da4b78202fe5 in request.source. Frozen picked.json lists 10 tools; real-estate, social-security, auto-loan, cancel-subscription-planner, trump-account, self-employment-tax carry no row (walked, no friction). |
| Keyword ladder | KEYWORD_PROVIDERS=semrush,dataforseo. volume=semrush, kd=semrush (research/volumes-raw.json). SERP read via DataForSEO serp.py (research/serp.json, $0.0086). Autocomplete question sweeps saved (research/autocomplete.*.csv). Ahrefs not used. |
| Demand (SEMRUSH us, 2026-12-16) | pmi calculator 6,600 KD 48; pmi removal calculator 1,000 KD 6; how to remove pmi 1,600; when does pmi drop off 260; lease vs buy calculator 720 KD 20; 1031 exchange calculator 590 KD 14; depreciation recapture calculator 390 KD 13; savings goal calculator 2,900; closing cost calculator 18,100. |
| Dedup | research/coverage-lookup.txt. c closing cost: exact existing /mortgage/closing-cost-calculator, dropped. d savings goal: exact existing /investing/savings-goal-calculator, dropped. a PMI: no home found, kept. b 1031: no home, existing spec reports/mindmap-pass/specs/1031-exchange-calculator-spec.md, kept (rental sale panel computes recapture only, no deferral, boot or basis). e lease vs buy: only comparison articles (/compare/auto-loan-vs-lease, /compare/buying-vs-leasing-a-car, fixed worked examples, no calculator, point readers to the auto loan calculator); reader job differs (enter own residual, money factor, resale); kept and flagged. |
| Cap | Max 3 built: A7 PMI (6,600), A9 lease (720), A8 1031 (590). Depreciation recapture calculator (390, spec exists) stays Next in line. |
| Primary sources saved | research/sources/cfpb-pmi-remove.txt, cfpb-pmi-what.txt, irs-8824-instr.txt, reg-m-1013-4.txt (verbatim text, URL, UTC time). irs-like-kind.txt and ftc-leasing.txt are 404 captures and are NOT relied on. |
| Models | research/tool-models.py + tool-models.out.json (deterministic; PMI, 1031, lease vs buy). basis modeled/calculated; no hands-on testing claimed. |
| Testing labels | _experience.md section G excludes legal/financial/professional services; all rows ordinary presentation, no TESTED format, no `we tested`. Attribution wording: `In ou
```
