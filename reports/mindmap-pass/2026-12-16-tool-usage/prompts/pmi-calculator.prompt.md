# Approved Page Assignment: `/mortgage/pmi-calculator/` (`pmi-calculator`)

## AUTHORITATIVE CORRECTIONS (override any conflicting text below, including Col 11, the brief takeaway and old `tool-models` excerpts)
- Automatic termination (78%) is computed from the ORIGINAL amortization schedule: payment 84 on this loan, and extra principal does NOT move it. Never say an extra payment ends PMI automatically sooner. Never use 56 months, $10,220 or "22 months shorter".
- Extra principal of $200 a month moves only the borrower's REQUEST: request after 44 payments instead of 66, $8,030 of PMI if the servicer grants it, versus $15,330 if PMI ends automatically at payment 84. The early request needs a written request, good payment history, no junior lien and evidence the value has not fallen. The $7,300 difference is a saving only if the servicer grants the early request.
- Base case (0.6% PMI, $365,000 loan, 14% down on $425,000, 6.75%, 30 years): $182.50 a month; request after 66 payments ($12,045 of PMI); automatic end after 84 payments ($15,330). 1.0% PMI: $304.17 a month, $20,075 to $25,550. 20% down: no PMI. Midpoint rule: PMI also ends the month after the halfway point of the original term (payment 181 on a 30-year loan).
- The PMI rate of 0.6% is an assumption, not a CFPB figure. Attribute the removal rules to the CFPB page and the figures to "our internal calculation". Never say "we tested".
- Corrected takeaway: asking in writing at 80% usually beats waiting for 78% (worth $3,285 of PMI here); extra payments help only the request date and only if the servicer grants it; confirm conditions with the servicer; changes with a different PMI rate, an FHA or VA loan, a second mortgage, or a home that has lost value.
- Link the calculator-matched pages only from the approved outbound list. Do not cite FTC or IRS like-kind pages.

- **Action ID:** `A7` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** PMI Calculator: Monthly Cost and When PMI Ends
- **Page Type / Format / Medium:** tool | calculator | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** How much is my PMI, and when does it go away? [PAA 5/6 on-topic (how much on $500,000 / $300,000, how to calculate, goes away at 20%, is removing it good); 1/6 adjacent (extra $100 a month); ac question sweep 100 completions]
- **Working Answer (Col 11):** On the persona's $365,000 loan at 0.6% PMI costs about $182.50 a month, you can ask to cancel after about 66 months (balance at 80% of the $425,000 value) and it ends automatically after 84 months (78%), about $12,045 to $15,330 in total, and an extra $200 a month moves those to 44 and 56 months (modeled, with the PMI rate and original-value assumption stated; conventional loans only).
- **Answer Placement (Col 12):** section 1: the calculator result and one-sentence answer directly under the H1

## Demand & Differentiation Context
- **Problem / Gap:** Seed mortgage (6 people, 62 views; persona first-time buyer, $425,000 price, $60,000 down, 6.75%): after '$699 taxes, insurance + PMI' the next job is 'how much of that is PMI, and when does it stop?'. lookup: no match (coverage_lookup saved research/coverage-lookup.txt: no possible home; /mortgage/down-payment-calculator/ and the PITI spoke mention PMI in one FAQ each, they do not compute it, and no page computes the cancellation date). Demand (SEMRUSH us 2026-12-16): pmi calculator 6,600/mo KD 48 CPC $1.00; pmi removal calculator 1,000 KD 6; how to remove pmi 1,600 KD 28; when does pmi drop off 260 KD 25; pmi cost calculator 170. SERP read: winnable, AI Overview present, no forum domains.
- **Keyword Evidence:** "Primary: 'pmi calculator' 6,600/mo KD 48 CPC $1.00 (SEMRUSH us, 2026-12-16, source semrush, kd_source semrush). Supporting: 'pmi removal calculator' 1,000 KD 6 CPC $2.96; 'how to remove pmi' 1,600 KD 28; 'when does pmi drop off' 260 KD 25; 'pmi cost calculator' 170 KD 42. Autocomplete: 100 live completions on 'pmi' question prefixes (is pmi tax deductible, does pmi go away on fha, pmi how long does it last). Provider DataForSEO not needed for volume; used only for the live SERP."
- **Why New Page / Angle:** Closest existing: /mortgage/down-payment-calculator/ (one FAQ on PMI, reader goal: how much down), /mortgage/ PITI spoke FAQ 'How much is PMI and when can I remove it?' (a 2-sentence answer, no computation), /compare/fha-vs-conventional-loan (loan type choice), and /guides/pmi-cancellation-housing-order (surfaced by the chart-level coverage lookup research/coverage-lookup-chart.txt: reader goal = does the October 2026 housing order cancel my PMI, with a fixed $400,000 months-to-80%/78% table; it states the order only authorizes a future FHFA pilot for new loans and existing CFPB rules apply today). None computes monthly PMI or the cancellation date, so reader goals differ. coverage_lookup.py found no home; checked commits: none touch a PMI page; past charts only dropped 'mortgage payment calculator with pmi' as covered by /mortgage/. The site's /mortgage/ tool already shows the lumped PMI part and now links here (A1). Independent duplicate decision: net-new at CHART-REVIEW.
- **Intent-Based Our Takeaway:** "Conditional: if you put under 20% down on a conventional loan, PMI is a temporary cost that ends at 80% by request or 78% automatically, so for the $425,000 example it is about $12,045 to $15,330 at 0.6% and about 22 months shorter to the request with $200 extra a month; request the cancellation in writing at 80% rather than waiting for 78%. It changes if the loan is FHA or VA (different rules), the value fell below the original, you have a second mortgage, or your PMI rate is higher (1.0% raises the total to $20,075 to $25,550). Based on our internal calculation, not a quote; your servicer sets the dates."

## Eligible Internal & Testing Evidence Pool for Page Type `how-to-or-workflow-guide` (Unranked — Choose Best Option or Combine Multiple)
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
- **Publish Registration (prefer dedicated voice call):** Run `python3 .claude/tools/mindmap-tracks.py generate-reviewer-note --route "/mortgage/pmi-calculator/" --title "PMI Calculator: Monthly Cost and When PMI Ends" --register` (or include `"reviewerNote": {"label": "Publisher's Take", "note": "<2-3 short calm executive sentences>"}` and run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/mortgage/pmi-calculator/" --note "<fresh 2-3 sentence quote>"`).

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/mortgage/down-payment-calculator",
    "title": "Down Payment Calculator",
    "placementInstruction": "Link and call out `/mortgage/down-payment-calculator` (Down Payment Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/mortgage",
    "title": "Mortgage",
    "placementInstruction": "Link and call out `/mortgage` (Mortgage) prominently near your top-half scenario table so readers can test their own numbers."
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
1. **PMI Calculator** — H1, one-sentence answer with the worked number, and the calculator with inputs and the result (monthly PMI, request month and date, automatic end, total PMI paid)
2. **How We Modeled PMI on a $425,000 Home** — Top-half 180-240 word 3-scenario model (0.6% PMI, 1.0% PMI, 0.6% with $200 extra a month) with table of monthly PMI, months to 80% and 78%, and total PMI; walk-away counterexample (20% down means no PMI; FHA MIP follows HUD rules, not this tool)
3. **When Can You Remove PMI?** — Homeowners Protection Act via CFPB: request at 80% of original value with written request, good payment history, no junior liens and evidence the value has not fallen; automatic at 78%; final termination at the midpoint of the amortization schedule; 'original value' is the lower of price or appraised value; the October 2026 housing executive order only authorizes a future FHFA pilot for new loans, so existing CFPB rules apply today (link /guides/pmi-cancellation-housing-order/, re-verify the order text at WRITE)
4. **What Changes PMI Cost** — PMI rate drivers (credit score, loan-to-value, loan type) sourced to CFPB; the 0.6% default is an assumption shown as such
5. **PMI Questions** — FAQ from real PAA: how much is PMI on $300,000 / $500,000, does PMI go away at 20%, does it fall off at 78%, is removing it worth it, FHA vs conventional
6. **Our Takeaway** — Conditional conclusion with the evidence basis and what would change it

## Approved Internal Outbound Links
- {"source": "/mortgage/pmi-calculator/", "target": "/mortgage/", "section": "Our Takeaway and result", "anchor": "price the full payment with taxes and insurance", "purpose": "return to the full payment tool", "inspection": {"path": "reports/mindmap-pass/2026-12-16-tool-usage/inspections/cross-links-hubs.txt", "sha256": "21de73c0129e0f7a309f1b863fe114b0655394ed6318ea6a8cdf3d1de4224a1e"}}
- {"source": "/mortgage/pmi-calculator/", "target": "/mortgage/down-payment-calculator/", "section": "What Changes PMI Cost", "anchor": "see how a bigger down payment avoids PMI", "purpose": "reader can test 20% down", "inspection": {"path": "reports/mindmap-pass/2026-12-16-tool-usage/inspections/spoke-down-payment-pmi.txt", "sha256": "c985d07665b91fa79938a09505df228b1b1ea20d4280495f895545126974dadd"}}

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
  "route": "/mortgage/pmi-calculator/",
  "readerQuestion": "How much is my PMI, and when does it go away? [PAA 5/6 on-topic (how much on $500,000 / $300,000, how to calculate, goes away at 20%, is removing it good); 1/6 adjacent (extra $100 a month); ac question sweep 100 completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/approval-manifest.json",
      "sha256": "8a930b6d67ced2c1b3b929d655b65643647d6631c095c8f385f26763125ad890"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/chart-review.json",
      "sha256": "e4405fcce6259c8b2f2cceb1134aebdebb950d8bbeeb45679fbc7bc3f8263564"
    },
    "actionId": "A7"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Calculator and result directly under the H1",
    "reason": "The reader's inputs (price, down payment, rate, extra payment) change both the PMI cost and the removal month, so a static table cannot answer their own case.",
    "readerInputs": [
      "Home price",
      "Down payment",
      "Interest rate",
      "Loan term",
      "PMI rate",
      "Extra monthly principal"
    ],
    "interaction": {
      "decision": "build",
      "reason": "The removal month depends on the reader's own balance schedule; a calculator is the only format that answers it."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "A table with a balance-versus-80%/78% bar updates live; motion would add nothing."
    }
  },
  "basis": "modeled",
  "decisionGap": "The buyer sees one lumped taxes, insurance and PMI amount and cannot see the PMI part, the month PMI can be cancelled, the month it ends on its own, or what extra payments change.",
  "finding": "On a $365,000 loan (14% down on $425,000, 6.75%, 30 years) at an assumed 0.6% PMI rate, PMI costs $182.50 a month. You can ask to cancel after 66 payments (scheduled balance at 80% of the original value), it ends automatically after 84 payments (scheduled balance at 78%), so total PMI is $12,045 if you cancel on request and $15,330 if it ends automatically. At a 1.0% PMI rate it is $304.17 a month, $20,075 to $25,550. Extra principal of $200 a month does not move the automatic end (still payment 84, $15,330 worst case, because the CFPB rule uses the original schedule). It moves only the earlier request, to payment 44 ($8,030 of PMI), and only if the servicer grants a written request with good payment history, no junior lien and evidence the value has not fallen.",
  "conditions": "Conventional loan on a single-family primary residence; original value is the lower of price or appraised value (the price is used); PMI premium modeled as annual rate times the original loan amount divided by 12 (an assumption, real premiums vary by lender, credit score and loan-to-value); borrower current on payments; FHA, VA and lender-paid mortgage insurance follow other rules.",
  "whatWouldChange": "20% down or more (no PMI), a lender-paid or single-premium structure, an FHA or VA loan, a servicer that refuses the early request, a home value below the original value, or a different PMI rate changes the dollar amounts and dates. A change to the Homeowners Protection Act rules or a housing-order pilot that reaches existing loans would change the removal timeline.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-16-tool-usage/evidence/pmi-calculator/cases.json",
    "sha256": "5837f99e2f66f52cb264f8c74e8fe540c375e1c2fd67fa31354a5f1ac387e95c"
  },
  "caseDecisions": "Retrieved cases.json was reviewed. The matches are anonymized client and operator records that do not support a claim about PMI outcomes, so no client or operator record is used. The page attributes its figures to our internal calculation from the CFPB rules.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/coverage-lookup.txt",
      "sha256": "df8722cee37c7147f558f7741707ac3da0ff2f44e815bd851c3fb6693280e061"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/coverage-lookup-chart.txt",
      "sha256": "3965db72cfc5e981524dbd265275c4c081b345879bbb08dd306bb7def3b3e81b"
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
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/autocomplete.pmi.csv",
      "sha256": "e7f82963594e0932f31de35089ec442215f35a46549d5840cf395bb354f73b1a"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/sources/cfpb-pmi-remove.txt",
      "sha256": "b3d7d961b72caed4e47ef0b85ac3312d8bf1fccab8c05c61d15bf922f73bdad4"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/sources/cfpb-pmi-what.txt",
      "sha256": "64806b969a9450667f8861aafb0bef0ee760632a9572d66b5204125023f74432"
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
      "path": "src/components/PmiCalculator.tsx",
      "sha256": "966f32d0daf13d8f72ae85517e4729fe339f5dc28b20847dc7e6483ff5f6d82e"
    },
    {
      "path": "src/lib/pmi.ts",
      "sha256": "2565b6ca43a36ef0f23d13c4a2528851d334dbb7da68245e9a9afcafafb8716e"
    }
  ],
  "method": "Monthly PMI = annual PMI rate x original loan amount / 12 while loan-to-value is above 80%. The scheduled balance follows the standard fully amortizing schedule. Request month = first month the scheduled balance is at or below 80% of original value; with extra payments, the first month the actual balance is at or below 80%. Automatic month = first month the ORIGINAL schedule balance is at or below 78%. Final termination = the month after the midpoint of the original term (payment 181 on 360). Totals = monthly PMI times the payments made until that month.",
  "units": "USD, USD per month, payment number (months)",
  "limitations": "Conventional loans only; the PMI rate is an assumption; no single-premium, split-premium or lender-paid PMI; original value uses the price entered; the model assumes the borrower is current and meets the request conditions.",
  "counterexample": "With 20% down the loan-to-value is 80% and there is no PMI to remove; with $200 extra a month the automatic end does not move from payment 84, and the early request at payment 44 saves $7,300 of PMI only if the servicer grants it.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-16-tool-usage/evidence/pmi-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/evidence/pmi-calculator/model.py",
      "sha256": "37e98cbc7890cda7906a8c596fe599aa119e1085b64413a7ed42c4379896532b"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/sources/cfpb-pmi-remove.txt",
        "sha256": "b3d7d961b72caed4e47ef0b85ac3312d8bf1fccab8c05c61d15bf922f73bdad4"
      },
      {
        "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/sources/cfpb-pmi-what.txt",
        "sha256": "64806b969a9450667f8861aafb0bef0ee760632a9572d66b5204125023f74432"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/evidence/pmi-calculator/output.json",
      "sha256": "154ddb0a176e6fd9acb67bd9f2d77639be367b6e1afab139538c513e1d68fb35"
    }
  },
  "sourceUrls": [
    {
      "url": "https://www.consumerfinance.gov/ask-cfpb/when-can-i-remove-private-mortgage-insurance-pmi-from-my-loan-en-202/",
      "checkedAt": "2026-12-16"
    },
    {
      "url": "https://www.consumerfinance.gov/ask-cfpb/what-is-private-mortgage-insurance-en-122/",
      "checkedAt": "2026-12-16"
    }
  ],
  "takeaway": "You can usually stop paying PMI sooner by asking in writing at 80% than by waiting for the automatic end at 78%, which on this loan is worth $3,285 of PMI. Extra payments help only the request date, and only if the servicer grants it, so confirm the removal conditions with the servicer before counting on the saving. Basis: our internal calculation from the CFPB rules and an assumed 0.6% PMI rate. It changes with a different PMI rate, an FHA or VA loan, or a home that has lost value.",
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Conventional loans; assumed PMI rate; request depends on servicer conditions.",
    "publicMethod": "In our internal calculation, we modeled PMI on a $365,000 loan using the CFPB removal rules; the inputs and the assumed PMI rate are shown beside the table on the page.",
    "placement": "First finding in the top half of the page, repeated in Our Takeaway."
  },
  "growth": {
    "originRoutine": "mindmap-pass tool-usage 2026-12-16",
    "queryFamily": "how much is my pmi and when does it go away",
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
    "price": 425000,
    "down": 60000,
    "rate_pct": 6.75,
    "term_years": 30,
    "units": "USD, months"
  },
  "scenarios": [
    {
      "name": "A: 0.6% PMI, no extra payment",
      "price": 425000,
      "down": 60000,
      "loan": 365000,
      "ltv_pct": 85.88,
      "rate_pct": 6.75,
      "term_years": 30,
      "pmi_rate_pct": 0.6,
      "monthly_pmi": 182.5,
      "monthly_pi": 2367.38,
      "extra_per_month": 0,
      "request_month_scheduled_80pct": 66,
      "request_month_with_extra_80pct": 66,
      "automatic_end_month_78pct_original_schedule": 84,
      "midpoint_backstop_month": 181,
      "pmi_total_if_request_at_scheduled_80pct": 12045.0,
      "pmi_total_if_request_granted_early_with_extra": 12045.0,
      "pmi_total_automatic_worst_case": 15330.0,
      "pmi_saved_if_early_request_granted": 3285.0
    },
    {
      "name": "B: 1.0% PMI, no extra payment",
      "price": 425000,
      "down": 60000,
      "loan": 365000,
      "ltv_pct": 85.88,
      "rate_pct": 6.75,
      "term_years": 30,
      "pmi_rate_pct": 1.0,
      "monthly_pmi": 304.17,
      "monthly_pi": 2367.38,
      "extra_per_month": 0,
      "request_month_scheduled_80pct": 66,
      "request_month_with_extra_80pct": 66,
      "automatic_end_month_78pct_original_schedule": 84,
      "midpoint_backstop_month": 181,
      "pmi_total_if_request_at_scheduled_80pct": 20075.0,
      "pmi_total_if_request_granted_early_with_extra": 20075.0,
      "pmi_total_automatic_worst_case": 25550.0,
      "pmi_saved_if_early_request_granted": 5475.0
    },
    {
      "name": "C: 0.6% PMI, $200 extra a month",
      "price": 425000,
      "down": 60000,
      "loan": 365000,
      "ltv_pct": 85.88,
      "rate_pct": 6.75,
      "term_years": 30,
      "pmi_rate_pct": 0.6,
      "monthly_pmi": 182.5,
      "monthly_pi": 2367.38,
      "extra_per_month": 200,
      "request_month_scheduled_80pct": 66,
      "request_month_with_extra_80pct": 44,
      "automatic_end_month_78pct_original_schedule": 84,
      "midpoint_backstop_month": 181,
      "pmi_total_if_request_at_scheduled_80pct": 12045.0,
      "pmi_total_if_request_granted_early_with_extra": 8030.0,
      "pmi_total_automatic_worst_case": 15330.0,
      "pmi_saved_if_early_request_granted": 7300.0
    }
  ],
  "boundary_20pct_down": {
    "price": 425000,
    "down": 85000,
    "loan": 340000,
    "ltv_pct": 80.0,
    "rate_pct": 6.75,
    "term_years": 30,
    "pmi_rate_pct": 0.6,
    "monthly_pmi": 0.0,
    "monthly_pi": 2205.23,
    "extra_per_month": 0,
    "request_month_scheduled_80pct": 1,
    "request_month_with_extra_80pct": 1,
    "automatic_end_month_78pct_original_schedule": 27,
    "midpoint_backstop_month": 181,
    "pmi_total_if_request_at_scheduled_80pct": 0.0,
    "pmi_total_if_request_granted_early_with_extra": 0.0,
    "pmi_total_automatic_worst_case": 0.0,
    "pmi_saved_if_early_request_granted": 0.0
  },
  "boundary_15yr_term": {
    "price": 425000,
    "down": 60000,
    "loan": 365000,
    "ltv_pct": 85.88,
    "rate_pct": 6.75,
    "term_years": 15,
    "pmi_rate_pct": 0.6,
    "monthly_pmi": 182.5,
    "monthly_pi": 3229.92,
    "extra_per_month": 0,
    "request_month_scheduled_80pct": 21,
    "request_month_with_extra_80pct": 21,
    "automatic_end_month_78pct_original_schedule": 27,
    "midpoint_backstop_month": 91,
    "pmi_total_if_request_at_scheduled_80pct": 3832.5,
    "pmi_total_if_request_granted_early_with_extra": 3832.5,
    "pmi_total_automatic_worst_case": 4927.5,
    "pmi_saved_if_early_request_granted": 1095.0
  },
  "paa_300k_loan_at_0_5_pct": 125.0,
  "paa_500k_loan_at_0_5_pct": 208.33,
  "counterexample": {
    "case": "20% down: no PMI to remove; FHA/VA/lender-paid PMI follow other rules; a servicer can refuse an early request without value evidence",
    "note": "With $200 extra the automatic end stays at the original-schedule month 84; only a granted early request moves the end to month 44."
  },
  "cfpb_cross_check": "Automatic termination uses the original schedule (CFPB: 'scheduled to reach 78 percent'); extra payments do not move it."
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
### `reports/mindmap-pass/2026-12-16-tool-usage/research/coverage-lookup-chart.txt`
```
coverage_lookup: 3 candidate(s) vs 1004 repo pages / 1059 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1620 past-chart lines

### /mortgage/pmi-calculator  — row A7 · create new content
keyword: pmi calculator
reader question (new page intent): How much is my PMI, and when does it go away? [PAA 5/6 on-topic (how much on $500,000 / $300,000, how to calculate, goes away at 20%, is removing it good); 1/6 adjacent (extra $100 a month); ac question sweep 100 completions]
lookup terms: pmi   format cues: calculator

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /mortgage/down-payment-calculator  [in sitemap · src/data/spokes-mortgage.ts · topic match 1.0 on pmi · same format: calculator]
    title: Down Payment Calculator: How Much You Need (+ PMI)
    desc:  Use our down payment calculator to see how much cash you need, your loan amount, and whether putting under 20% down triggers PMI.
- /guides/pmi-cancellation-housing-order  [in sitemap · src/data/guides.ts · topic match 1.0 on pmi]
    title: Automatic PMI Cancellation Under the 2026 Housing Order
    desc:  Learn whether automatic PMI cancellation applies to your loan under the 2026 housing executive order, how current rules work, and what may change.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms: none
Commits naming the topic: none
Same run overlap: none

### /real-estate/1031-exchange-calculator  — row A8 · create new content
keyword: 1031 exchange calculator
reader question (new page intent): How much tax does a 1031 exchange defer on my rental sale? [PAA 6/6 on-topic (95% rule, cost, capital gains versus 1031, 200% rule, downside, poor man's 1031); ac question sweep 72 completions]
lookup terms: v1031 exchange   format cues: calculator

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /compare/1031-exchange-vs-opportunity-zone  [in sitemap · src/data/comparisons.ts · topic match 1.0 on v1031 exchange]
    title: 1031 Exchange vs Opportunity Zone: Which Cuts Your Tax?
    desc:  1031 exchange vs opportunity zone: compare deadlines, hold periods, and which capital gains qualify to pick the right tax deferral strategy.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-25-tool-usage.md [exclusions] - Depreciation-recapture and 1031-exchange calculators: stay specced (Next in line); 3-new-tools cap reached.
- 2026-12-07-xtrends.md [table] | News-driven plus evergreen: Nasdaq and NYSE Arca opened overnight sessions at 9 p.m. ET Sunday Dec 6, 2026 (NYSE Arca extended-hours FAQ v5.0, Nasdaq 23/5 FAQ). SEMRUSH us 2026-12-07: 'overnight trading' 880/mo KD 58; 
- 2026-12-07-xtrends.md [exclusions] - Scout wording '9pm-4am ET Sun-Fri, limit orders only' corrected: session starts Sunday 9 p.m. through Thursday evenings, 8-9 p.m. pause Mon-Thu, close 8 p.m. Friday; market and pegged orders are rejected overnight, oth
- 2026-12-14-xtrends.md [table] | lookup: /guides/aca-id-verification-december-15-deadline - reader goal: finish ACA enrollment by Dec 15 when ID checks stall; page (updated 2026-12-11) has none of the Dec 10-13 state exchange outage extensions. Adjace
- 2026-12-14-xtrends.md [exclusions] - MN, NJ, NM, OR, VA deadlines: no primary source retrieved; omitted, reader told to check 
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
### `reports/mindmap-pass/2026-12-16-tool-usage/research/autocomplete.pmi.csv`
```
seed,suggestion,via
pmi,what pmi,question:what
pmi,what pmi means,question:what
pmi,what pmi stands for,question:what
pmi,what pmi on a mortgage,question:what
pmi,what pmi covers,question:what
pmi,what pmi insurance,question:what
pmi,what's pmi in real estate,question:what
pmi,what's pmi payment,question:what
pmi,what pmi certification,question:what
pmi,what's pmi in finance,question:what
pmi,how pmi is calculated,question:how
pmi,how pmi works,question:how
pmi,how pmi machine works,question:how
pmi,pmi how to remove,question:how
pmi,pmi how much does it cost,question:how
pmi,pmi how long does it last,question:how
pmi,pmis how to apply,question:how
pmi,pmi how long,question:how
pmi,pmi how to avoid,question:how
pmi,pmi how to report pdu,question:how
pmi,why pmi,question:why
pmi,why pmi insurance,question:why
pmi,why pmi is required,question:why
pmi,why pmi test is required,question:why
pmi,why pmi stock is down,question:why
pmi,why pmi is important,question:why
pmi,why pmi is bad,question:why
pmi,why pmi is done,question:why
pmi,why pmi membership,question:why
pmi,pmi why projects fail,question:why
pmi,is pmi tax deductible,question:is
pmi,is pmi required on fha loans,question:is
pmi,is pmi tax deductible 2026,question:is
pmi,is pmi the same as homeowners insurance,question:is
pmi,is pmi and mortgage insurance the same thing,question:is
pmi,is pmi for the life of the loan,question:is
pmi,is pmi based on purchase price or appraisal,question:is
pmi,is pmi required on conventional loans,question:is
pmi,is pmid the same as doi,question:is
pmi,is pmi and home insurance the same,question:is
pmi,does pmi go away on fha,question:does
pmi,does pmi go away after 5 years,question:does
pmi,does pmi fall off fha loan,question:does
pmi,does pmi go towards your mortgage,question:does
pmi,does pmi go away,question:does
pmi,does pmi automatically fall off,question:does
pmi,does pmi ever go away on an fha loan,question:does
pmi,does pmi stay for the life of the loan,question:does
pmi,does pmi come out of escrow,question:does
pmi,does pmi go away after 20 percent,question:does
pmi,can pmi be removed from an fha loan,question:can
pmi,can pmi be removed without refinancing,question:can
pmi,can pmi be removed from conventional loan,question:can
pmi,can pmi be cancelled on an fha loan,question:can
pmi,can pmi be removed from usda loan,question:can
pmi,can pmi be added back to mortgage,question:can
pmi,can pmi be removed,question:can
pmi,can pmi increase,question:can
pmi,can pmi go up,question:can
pmi,can pmi be waived,question:can
pmi,should pmi be palpable,question:should
pmi,should pmi be visible,question:should
pmi,when should pmi be removed,question:should
pmi,where should pmi be,question:should
pmi,where should pmi be located,question:should
pmi,when should pmi drop off,question:should
pmi,should i remove pmi from my mortgage,question:should
pmi,should i cancel pmi,question:should
pmi,should i avoid pmi,question:should
pmi,should i get pmi membership,question:should
pmi,when pmi drops off,question:when
pmi,when pmi is removed,question:when
pmi,when pmi can be removed,question:when
pmi,when pmi is required,question:when
pmi,when pmi goes away,question:when
pmi,when pmi started,question:when
pmi,when pmi release,question:when
pmi,when pmi stops,question:when
pmi,when pmi ends,question:when
pmi,pmi when buying a house,question:when
pmi,where pmi is located,question:where
pmi,pmid where to find,question:where
pmi,pmi where to find,question:where
pmi,where is
```
### `reports/mindmap-pass/2026-12-16-tool-usage/research/sources/cfpb-pmi-remove.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/when-can-i-remove-private-mortgage-insurance-pmi-from-my-loan-en-202/
Retrieved UTC: 2026-12-16T19:16:39.148828Z


When can I remove private mortgage insurance (PMI) from my loan? | Consumer Financial Protection Bureau
            Skip to main content
last reviewed: AUG 28, 2026
            When can I remove private mortgage insurance (PMI) from my loan?
You have the right to remove 
PMI
 for many mortgages, once you have paid down your mortgage to a specified point. Ending PMI reduces your monthly costs.
Some lenders and servicers may allow removal of PMI under their own standards. The information below describes the legal requirements that apply to mortgages for single-family principal residences that closed on or after July 29, 1999.
Mortgages through the 
Federal Housing Administration
 (FHA) or Department of 
Veterans Affairs
 (VA) have different requirements. For answers to questions about mortgage insurance on an FHA or VA loan, contact your servicer. If your lender is paying for your mortgage insurance, different rules apply.
Can I request cancellation of my PMI when my principal balance is 80 percent of the home’s original value?
Yes. You have the right to ask your 
servicer
 to cancel PMI on the date the 
principal balance
 of your mortgage is scheduled to fall to 80 percent of the original value of your home. The first date you can make the request should appear on your PMI disclosure form, which you received along with your mortgage. If you can't find the disclosure form, contact your servicer.
You can ask to cancel PMI ahead of the scheduled date, if you have made additional payments that reduce the principal balance of your mortgage to 80 percent of the original value of your home.
For this purpose, “original value” generally means either the contract sales price or the appraised value of your home at the time you purchased it, whichever is lower. But, if you have refinanced, the “original value” is the appraised value at the time you refinanced.
Your servicer is legally required to grant your request to cancel your PMI as long as you meet the criteria below:
You make your request in writing
You have a good payment history and are current on your payments
You can certify that there are no junior liens (such as a second mortgage) on your home
You can provide evidence (for example, an 
appraisal
) that the value of your property hasn’t declined below the original value of the home—if it has, you may not be able to cancel PMI on schedule
Is my PMI automatically canceled once my principal balance is 78 percent of the home’s original value?
Yes. Even if you don’t ask your servicer to cancel 
PMI
, in general, your servicer must automatically terminate PMI on the date when your principal balance is scheduled to reach 78 percent of the original value of your home. For your PMI to be cancelled on that date, you need to be current on your payments. Otherwise, PMI will not be terminated until shortly after your payments are brought up to date.
Is my PMI automatically canceled once I am halfway through my loan’s term?
Yes. Your lender or servicer must end the PMI the month after you reach the midpoint of your loan’s amortization schedule. (This is true even if the principal balance has not reached 78 percent of the original value of your home.) The midpoint of your loan’s amortization schedule is halfway through the original full term of your loan. For 30-year loans, the midpoint is after
```
### `reports/mindmap-pass/2026-12-16-tool-usage/research/sources/cfpb-pmi-what.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/what-is-private-mortgage-insurance-en-122/
Retrieved UTC: 2026-12-16T19:16:39.626159Z


What is private mortgage insurance? | Consumer Financial Protection Bureau
            Skip to main content
last reviewed: NOV 09, 2026
            What is private mortgage insurance?
Private mortgage insurance (PMI) is a type of mortgage insurance you might be required to buy if you take out a 
conventional loan
 with a down payment of less than 20 percent of the purchase price. PMI protects the lender—not you—if you stop making payments on your loan.
The requirement to buy PMI usually also applies to refinancing a conventional loan, when your equity is less than 20 percent of the value of your home.
PMI is arranged by the lender and provided by private insurance companies. It insures the lender against loss caused by borrowers failing to make loan payments. Make no mistake: If you fall behind on your mortgage payments, PMI does not protect you and you can still lose your home through foreclosure.
PMI can help you qualify for a loan that you might not otherwise be able to get. But it can increase the cost of your loan.
How do I pay for PMI?
Before agreeing to a mortgage, ask lenders what PMI choices they offer.
The most common way to pay for PMI is a 
monthly premium
.
The premium is shown on your 
Loan Estimate
 and 
Closing Disclosure
 on page 1, in the Projected Payments section.
The premium is added to your mortgage payment.
Sometimes you pay for PMI with a one-time 
up-front premium
 paid at closing.
The premium is shown on your 
Loan Estimate
 and 
Closing Disclosure
 on page 2, in section B.
If you make an up-front payment and then move or refinance, you might not be entitled to a refund of the premium.
Sometimes you pay with both 
up-front and monthly premiums
.
The up-front premium is shown on your 
Loan Estimate
 and 
Closing Disclosure
 on page 2, in section B.
The monthly premium added to your monthly mortgage payment is shown on your 
Loan Estimate
 and 
Closing Disclosure
 on page 1, in the Projected Payments section.
Lenders might offer you more than one option. Ask the loan officer to help you calculate the total costs over a few different timeframes that are realistic for you.
How does PMI compare to other parts of my loan offer?
Ask lenders to show you detailed pricing for different options so you can compare and decide which option is the best deal for you.
Interest rate
Lenders sometimes offer conventional loans with smaller down payments that do not require PMI. As a tradeoff, you usually pay a higher interest rate for these loans. Paying a higher interest rate can be more or less expensive than the PMI, depending on a number of factors, including how long you plan to stay in the home.
Taxes
You might want to ask a tax advisor whether paying more in interest or paying PMI might affect your taxes differently.
Other loan programs
Borrowers making a low down payment might want to consider other types of loans, such as an 
FHA loan
. Other types of loans may be more or less expensive than a conventional loan with PMI, depending on your credit score, your down payment amount, the lender, and general market conditions.
Down payment
You might consider saving up the money to make a 20 percent down payment. When you pay 20 percent down, PMI is not required with a 
conventional loan
. You could also receive a lower interest rate with a 20 percent down payment.
Don't see what you're looking for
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
