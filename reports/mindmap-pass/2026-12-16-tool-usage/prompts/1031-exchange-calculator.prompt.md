# Approved Page Assignment: `/real-estate/1031-exchange-calculator/` (`1031-exchange-calculator`)

## AUTHORITATIVE CORRECTIONS (override any conflicting text below, including old `tool-models` excerpts)
- Every scenario must BALANCE and the table must show sources and uses: net sale proceeds ($223,000 = $423,000 amount realized minus the $200,000 old mortgage) minus cash taken out plus new mortgage plus extra cash added equals the replacement price.
  - Scenario A, full deferral: buy $500,000 with a $250,000 new mortgage and $27,000 of cash you add. Boot $0, recognized $0, deferred $205,500, tax now $0, tax deferred $36,825, replacement basis $294,500.
  - Scenario B, cash boot: buy $450,000 with a $277,000 new mortgage and take $50,000 cash out. Boot $50,000, recognized $50,000, deferred $155,500, tax now $12,500, tax deferred $24,325, replacement basis $294,500.
  - Scenario C, mortgage relief: buy $380,000 with a $100,000 new mortgage and $57,000 of cash you add. Net mortgage relief (old $200,000 minus new $100,000 minus $57,000 cash added) = $43,000 boot, recognized $43,000, deferred $162,500, tax now $10,750, tax deferred $26,075, replacement basis $217,500.
  - Plain sale: realized gain $205,500 (amount realized $423,000, adjusted basis $217,500), estimated federal tax $36,825.
- State plainly: recognized gain is taxed depreciation-first at the 25% unrecaptured section 1250 ceiling, then 0/15/20% (2026 MFJ bands, $90,000 other taxable income). The IRS instructions do not specify that ordering, so it is a conservative assumption. NIIT, state tax, AMT, installment sales, exchange fees and replacement closing costs are excluded.
- Cite the IRS Form 8824 instructions (https://www.irs.gov/instructions/i8824) for boot, net liabilities, the 45-day identification and the 180-day receipt deadlines. Do NOT cite any other IRS page. Deferred is not erased: the replacement basis carries the deferred gain.
- The calculator warns when the replacement price does not equal net proceeds minus cash taken out plus new mortgage plus cash added, and shows how it treated the gap (a shortfall counts as cash you add, unspent proceeds count as cash received, which is boot).
- Attribution: "In our internal calculation, we modeled ...". Never "we tested". Confirm with a CPA and a qualified intermediary.

- **Action ID:** `A8` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** 1031 Exchange Calculator: Deferred Gain, Boot and New Basis
- **Page Type / Format / Medium:** tool | calculator | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** How much tax does a 1031 exchange defer on my rental sale? [PAA 6/6 on-topic (95% rule, cost, capital gains versus 1031, 200% rule, downside, poor man's 1031); ac question sweep 72 completions]
- **Working Answer (Col 11):** On the persona's $205,500 gain, buying a $500,000 replacement with at least the same debt defers the whole $205,500 and the estimated $36,825 of federal tax, while taking $50,000 cash out makes $50,000 recognized (about $12,500 tax now, $24,325 deferred); deferral lowers the replacement basis to $294,500, so the tax is postponed, not erased (modeled with the recapture-first ordering stated as a conservative assumption).
- **Answer Placement (Col 12):** section 1: the calculator result and one-sentence answer directly under the H1

## Demand & Differentiation Context
- **Problem / Gap:** Seed real-estate capital gains (21 people, 29 uses, 67 views; persona landlord, $450,000 sale, $60,000 depreciation, 8 years rented, MFJ): after 'up to $36,825 owed' the next job is 'how much of that would a 1031 exchange defer?'. lookup: no match (coverage_lookup saved research/coverage-lookup.txt: no home; /compare/1031-exchange-vs-opportunity-zone compares programs and the rental sale panel src/lib/rental-sale-tax.ts prices a sale but states no 1031 deferral, boot or replacement basis is computed). Existing spec reports/mindmap-pass/specs/1031-exchange-calculator-spec.md (2026-10-21), held under the 3-tool cap since. Demand (SEMRUSH us 2026-12-16): 1031 exchange calculator 590/mo KD 14 CPC $1.30; depreciation recapture calculator 390 KD 13. SERP: winnable, AI Overview, no forums.
- **Keyword Evidence:** "Primary: '1031 exchange calculator' 590/mo KD 14 CPC $1.30 (SEMRUSH us, 2026-12-16, source semrush, kd_source semrush). Supporting: 'depreciation recapture calculator' 390 KD 13 (already specced, kept in Next in line). Autocomplete: 72 question completions on '1031 exchange' (does 1031 exchange avoid depreciation recapture, how much 1031 exchange cost, is 1031 exchange worth it). No DataForSEO volume used; live SERP only."
- **Why New Page / Angle:** Closest existing: /real-estate/capital-gains-calculator/ (rental sale tax incl. recapture; no 1031), /compare/1031-exchange-vs-opportunity-zone (program choice, fixed example), the real-estate hub copy mentioning 1031 in one sentence. None computes deferred gain, boot or replacement basis, and none answers 'how much does it defer'. coverage_lookup.py found no home; checked commits: none touch '1031' beyond the comparison. The 2026-10-21 and 2026-11-25 charts held this row for the 3-tool cap, not for duplication (reports/mindmap-pass/2026-11-25-tool-usage.md exclusions). Independent duplicate decision: net-new at CHART-REVIEW; the capital gains page is a different job (price the sale).
- **Intent-Based Our Takeaway:** "Conditional: an exchange is worth planning when you will reinvest all net proceeds and replace the debt, because that defers the whole $205,500 gain and about $36,825 of estimated federal tax in the example; taking $50,000 cash or $43,000 of mortgage relief makes that much gain taxable now. It changes if you cannot identify a property within 45 days or close within 180 days, if the gain is small, or if you plan to sell the replacement soon (the deferred tax comes due with a lower basis). Based on our internal modeling with stated assumptions, not tax advice; confirm with a CPA and a qualified intermediary."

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
  - Intelligence Analyst, U.S. Department of Homeland Security (2011-2012): evidence-based conflict analysis supporting FBI/DHS agents, federal agencies, and U.S. courts
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write 2 to 3 short, clean sentences (10-22 words per sentence; roughly 22-55 words total) in calm, direct executive business English, as a founder advising another business owner or buyer across a table.
  - Focus on ONE clear high-level takeaway and explain why the owner or buyer actually cares (e.g., customer-facing output quality, impacting the entire organization, paying more across 3 or 4 subscriptions, losing search rankings, or surprise post-closing assessments). Do NOT cram multiple pricing tiers or technical table specs into a run-on sentence.
  - Use plain conditionals and natural transitions ('If your organization has more than...', 'If you're looking to...', 'However,...') with natural contractions (don't, it's, you're, can't).
  - NEVER use try-hard copywriter slang or AI Mad-Libs formulas: never write 'The friction after month one is...', 'After month one, the trap...', 'The biggest trap in...', 'Don't let a sticker price fool you', 'walk away', 'blow past your base seat', 'eat the whole group's allowance', or 'on paper'.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' constructions, academic phrasing ('Mathematical modeling shows...', 'cannot be discounted for individuals seeking'), or banned AI buzzwords (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - Only use 'we' when speaking naturally about real work your team runs (e.g., 'Getting off WordPress is one of the first sprints we complete with new clients.'). Never paste stiff boilerplate ('Based on our work optimizing operations across over 7...'), never invent anecdotes, never cite Dapper Labs, and never copy a sample quote verbatim.
- **Real Examples Written by Jonathan (Match This Calm, Direct Cadence — NEVER copy verbatim):**
  - "Wrike makes you buy seats in blocks of five, and if your organization has more than 15 users, you're pushed into a much more expensive plan. If you have a smaller team with basic task tracking, a simple per-seat tool like ClickUp or Trello makes much more financial sense."
  - "If you're looking to escape an expensive all-encompassing tool like Semrush, ensure you've done the proper financial calculations. Other tools may not cover the entire Semrush suite, so you may end up paying more after purchasing 3 or 4 new tool subscriptions."
  - "Getting off WordPress is one of the first sprints we complete with new clients. However, this requires a strict supervised process to ensure we don't lose hard-won search rankings."
  - "If you're buying a Mac mini to run local AI models, avoid the base memory configuration. Apple's memory can't be upgraded later, so you'll run out of capacity fast once you run larger models alongside everyday work."
  - "Paying off your highest-interest debt first saves the most money, but may not have the biggest motivational impact. Knocking out a couple of smaller balances early gives people the momentum they need to actually stick with the plan."
  - "Resort-style pools and clubhouses look great on a tour, but aging equipment often leads to surprise special assessments after closing. Always review the reserve study and operating budget upfront before committing to a purchase."
- **Publish Registration (prefer dedicated voice call):** Run `python3 .claude/tools/mindmap-tracks.py generate-reviewer-note --route "/real-estate/1031-exchange-calculator/" --title "1031 Exchange Calculator: Deferred Gain, Boot and New Basis" --register` (or include `"reviewerNote": {"label": "Publisher's Take", "note": "<2-3 short calm executive sentences>"}` and run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/real-estate/1031-exchange-calculator/" --note "<fresh 2-3 sentence quote>"`).

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/real-estate",
    "title": "Real Estate",
    "placementInstruction": "Link and call out `/real-estate` (Real Estate) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/checklists/landlord-checklist",
    "title": "Landlord Checklist",
    "placementInstruction": "Link and call out `/checklists/landlord-checklist` (Landlord Checklist) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/estate-planning/estate-tax-calculator",
    "title": "Estate Tax Calculator: Federal + State Exposure for 2026",
    "placementInstruction": "Link and call out `/estate-planning/estate-tax-calculator` (Estate Tax Calculator: Federal + State Exposure for 2026) prominently near your top-half scenario table so readers can test their own numbers."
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

## Mandatory 5-Signal Internal Proof Precheck Contract (Enforced on Round-1 `precheck-drafts`)
1. **Paragraph-1 Concrete Numeric Hook WITH Unit (`P1_CONCRETE_NUMBER_RE`):** `introText[0]` (and BOTH `summary` <= 160 chars AND the opening `<p>` of `body_html` when splicing `data/explainers/<slug>.json`) MUST include at least one concrete verified number + unit (`$`, `%`, `days`, `months`, `years`, `hours`, `GB`, `tok/s`, `4B/8B parameter`, etc.; bare statute citations like `10 U.S.C. 2890`, bare unitless scores, and calendar years `19xx`/`20xx` do NOT count).
2. **Top-Half (`<= 45%` offset, `< 40%` target) `>= 160` Word (`180–240` target; `>= 180` on `/companies/*`) 3-Scenario Comparison Model:** Place a 3-scenario internal cost, workload, specification, procurement, or travel-advisory model + structured `table` in Section 1, 2, or 3 grounded 100% in verified primary `SOURCE` facts (zero fabricated hands-on tests).
3. **Explicit Walk-Away Counterexample (`COUNTEREXAMPLE_RE`):** Include `"When to walk away (counterexample): Walk away if..."` / `"Skip <option> if/when..."` / `"when not to use"` / `"what would change our answer"` inside the top-half scenario breakdown.
4. **Matched Site Calculator Link & Wired *Publisher's Take*:** Link any matched site calculator prominently near the scenario table, and on non-medical sites include + register a fresh 2-sentence (`>= 18` words) *Publisher's Take* (`register-reviewer-note`).
5. **Forbidden Loopholes & Excuses:** NEVER emit standalone generic company/doc-reading taglines (`tagline-only-proof`) and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, `"nothing to calculate"`, or `"records dated, sourced facts about one entity"` on guides, explainers, `/companies/*` profiles, or `/countries/*` safety guides.

## Approved Section Outline
1. **1031 Exchange Calculator** — H1, one-sentence answer with the worked number, and the calculator (realized, boot, recognized and deferred gain, new basis, tax now versus plain sale)
2. **How We Modeled a Rental Sale Exchange** — Top-half 180-240 word 3-scenario model on the $450,000 sale (full deferral, $50,000 cash boot, mortgage-relief boot) with table of boot, recognized gain, deferred gain, tax now and replacement basis; walk-away counterexample (small gain, planning to hold for life, or a replacement that cannot be identified in 45 days)
3. **The 45-Day and 180-Day Rules** — IRS Form 8824 instructions: identify in writing within 45 days, receive within 180 days or the tax return due date, qualified intermediary; real property only; related-party and primary-residence limits
4. **Boot and Mortgage Relief** — How cash and net liabilities relieved are recognized gain (IRS Form 8824 instructions, boot lines), with the ordering assumption stated
5. **What Deferral Does to Your Basis** — Replacement basis carries the deferred gain and the old depreciation; deferred is not forgiven
6. **1031 Exchange Questions** — FAQ from real PAA: 95% rule, 200% rule, cost, capital gains versus 1031, downside
7. **Our Takeaway** — Conditional conclusion with the evidence basis and what would change it

## Approved Internal Outbound Links
- {"source": "/real-estate/1031-exchange-calculator/", "target": "/real-estate/capital-gains-calculator/", "section": "Our Takeaway and result", "anchor": "price the sale without an exchange", "purpose": "compare tax now versus deferral", "inspection": {"path": "reports/mindmap-pass/2026-12-16-tool-usage/inspections/spoke-real-estate-capital-gains.txt", "sha256": "8627e2824189866666c47fc655381b13221b3888613a54966cbf26002529ae89"}}
- {"source": "/real-estate/1031-exchange-calculator/", "target": "/compare/1031-exchange-vs-opportunity-zone/", "section": "1031 Exchange Questions", "anchor": "compare 1031 with an opportunity zone", "purpose": "reader asks 'is there a better deferral'", "inspection": {"path": "reports/mindmap-pass/2026-12-16-tool-usage/inspections/compare-pages.txt", "sha256": "89902e798f867ddeee7dc89f7f10f5d086fba4affa50e9e7eaa5c3cb7df3661b"}}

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
  "route": "/real-estate/1031-exchange-calculator/",
  "readerQuestion": "How much tax does a 1031 exchange defer on my rental sale? [PAA 6/6 on-topic (95% rule, cost, capital gains versus 1031, 200% rule, downside, poor man's 1031); ac question sweep 72 completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/approval-manifest.json",
      "sha256": "8a930b6d67ced2c1b3b929d655b65643647d6631c095c8f385f26763125ad890"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/chart-review.json",
      "sha256": "e4405fcce6259c8b2f2cceb1134aebdebb950d8bbeeb45679fbc7bc3f8263564"
    },
    "actionId": "A8"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Calculator and result directly under the H1",
    "reason": "Realized gain, boot and basis depend on the reader's own sale, debt and replacement price, so only a calculator answers 'how much does it defer for me'.",
    "readerInputs": [
      "Sale price",
      "Selling cost %",
      "Original price and closing costs",
      "Improvements",
      "Depreciation claimed",
      "Replacement price",
      "Old and new mortgage",
      "Cash taken out",
      "Filing status and other income"
    ],
    "interaction": {
      "decision": "build",
      "reason": "Boot depends on the interplay of cash and debt; a calculator with a result table is the only way to show it for the reader's case."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "A table plus a deferred-versus-recognized bar updates live; motion would add nothing."
    }
  },
  "basis": "modeled",
  "decisionGap": "Rental sellers see a tax bill and cannot see how much a 1031 exchange would defer, what cash or mortgage relief makes taxable now, or what deferral does to the new property's basis.",
  "finding": "On a $450,000 rental sale (6% selling costs, $217,500 adjusted basis after $60,000 of depreciation, $205,500 realized gain, $200,000 old mortgage, $223,000 net proceeds, MFJ with $90,000 other income), a plain sale owes an estimated $36,825 of federal tax. Scenario A (buy $500,000 with a $250,000 mortgage and $27,000 added cash) has no boot, defers all $205,500 and $36,825 of tax, and gives a $294,500 replacement basis. Scenario B (buy $450,000 with a $277,000 mortgage and take $50,000 cash) recognizes $50,000, owes about $12,500 now, defers $24,325 of tax, basis $294,500. Scenario C (buy $380,000 with a $100,000 mortgage and $57,000 added cash) leaves $43,000 of net mortgage relief as boot, owes about $10,750 now, defers $26,075, basis $217,500. Each scenario balances: net proceeds minus cash taken out plus new mortgage plus cash added equals the replacement price.",
  "conditions": "Real property held for investment exchanged for like-kind real property; identification in writing within 45 days and receipt within 180 days or the return due date with extensions, whichever is earlier; recognized gain taxed depreciation-first at the 25% unrecaptured section 1250 ceiling then 0/15/20% (a conservative assumption the IRS instructions do not specify); 2026 MFJ bands; federal tax only.",
  "whatWouldChange": "A gain that is small, a replacement that cannot be identified in 45 days or closed in 180 days, a plan to sell the replacement soon (the deferred tax comes due on a lower basis), related-party or personal-use rules, state tax, the 3.8% Net Investment Income Tax or the alternative minimum tax would change the result.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-16-tool-usage/evidence/1031-exchange-calculator/cases.json",
    "sha256": "376a2c0ce9fdc13dae55b7fa4a8be3b644187b2fb76a2e1a4e499c85caa87ebd"
  },
  "caseDecisions": "Retrieved cases.json was reviewed. The matches are anonymized client and operator records that do not support a claim about 1031 exchange outcomes, so no client or operator record is used. The page attributes its figures to our internal calculation from the IRS Form 8824 instructions.",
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
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/autocomplete.1031-exchange.csv",
      "sha256": "ec352e571a3bec1d544cb3b59b3dc0cfbcd3aa92d554e5f25cfac0c297d1d40d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/sources/irs-8824-instr.txt",
      "sha256": "3596a81ba797c2fb35e971c6da3801a79bff1882a9aac022448b5803dea6d579"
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
      "path": "reports/mindmap-pass/specs/1031-exchange-calculator-spec.md",
      "sha256": "1283459be67b4f8468e871333ba03dbede3ada267ad2d5056891805b0ef150d5"
    },
    {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/readiness.md",
      "sha256": "86ba8e29869c0dba01a0fac4d52688031990fdd5b846fb8f090a120000546ab6"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "src/components/Exchange1031Calculator.tsx",
      "sha256": "126c0d1663ee5f9538df87890496387ed8f73340495dbd012654cdfef7a171a7"
    },
    {
      "path": "src/lib/exchange-1031.ts",
      "sha256": "ea65ac2e1caab9baab6533fd46f22c7fe11268897e9ecd9436fc2bd8c24c29a4"
    }
  ],
  "method": "Realized gain = amount realized (price less selling costs) minus adjusted basis (price plus closing costs plus improvements minus depreciation). Net proceeds = amount realized minus the old mortgage. Funding gap = replacement price minus (net proceeds minus cash taken out plus new mortgage plus cash added). Boot = cash received (cash taken out plus any unspent proceeds) plus net mortgage relief (old mortgage minus new mortgage minus cash added, floored at zero). Recognized gain = the smaller of realized gain and boot. Deferred gain = realized gain minus recognized gain. Replacement basis = adjusted basis plus new mortgage plus cash added minus old mortgage minus cash received plus recognized gain. Tax uses the site's rental-sale engine constants, depreciation-first.",
  "units": "USD, days",
  "limitations": "Federal tax only; no NIIT, state tax, AMT, installment sale, exchange fees, replacement closing costs, related-party or personal-use rules; the depreciation-first ordering for recognized gain is an assumption.",
  "counterexample": "When the gain is small, the replacement cannot be identified within 45 days, or you plan to sell the replacement soon, deferral buys little or nothing: the deferred gain is carried into a lower replacement basis and comes due when that property is sold.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-16-tool-usage/evidence/1031-exchange-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/evidence/1031-exchange-calculator/model.py",
      "sha256": "cb2e2f80717e0de46ad0a9266e5ea58381649fdef81f1febeb6c254463bbf2f9"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-16-tool-usage/research/sources/irs-8824-instr.txt",
        "sha256": "3596a81ba797c2fb35e971c6da3801a79bff1882a9aac022448b5803dea6d579"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-16-tool-usage/evidence/1031-exchange-calculator/output.json",
      "sha256": "b2571b0a29b445fb7cd22df3fe346f434c5287b93fc16b5765a0484829ea81b5"
    }
  },
  "sourceUrls": [
    {
      "url": "https://www.irs.gov/instructions/i8824",
      "checkedAt": "2026-12-16"
    }
  ],
  "takeaway": "An exchange is worth planning when you will reinvest all net proceeds and replace the debt, because that defers the whole $205,500 gain and about $36,825 of estimated federal tax in this example. Taking $50,000 cash or leaving $43,000 of mortgage relief makes that much gain taxable now. Basis: our internal calculation from the IRS Form 8824 instructions. It changes if you cannot meet the 45-day and 180-day deadlines, if the gain is small, or if you plan to sell the replacement soon.",
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Federal tax only; depreciation-first ordering is an assumption.",
    "publicMethod": "In our internal calculation, we modeled three exchange scenarios on a $450,000 rental sale using the IRS Form 8824 instructions; each scenario's sources and uses are shown in the table on the page.",
    "placement": "First finding in the top half of the page, repeated in Our Takeaway."
  },
  "growth": {
    "originRoutine": "mindmap-pass tool-usage 2026-12-16",
    "queryFamily": "how much tax does a 1031 exchange defer",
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
    "sale": 450000,
    "sell_pct": 6,
    "cost": 250000,
    "closing": 7500,
    "improv": 20000,
    "depr": 60000,
    "other": 90000,
    "filing_status": "mfj",
    "old_mortgage": 200000,
    "units": "USD"
  },
  "scenarios": [
    {
      "name": "A: full deferral. Buy $500,000, new mortgage $250,000, add $27,000 cash",
      "sale_price": 450000,
      "selling_cost_pct": 6,
      "amount_realized": 423000.0,
      "adjusted_basis": 217500,
      "realized_gain": 205500.0,
      "sources_and_uses": {
        "net_proceeds_after_old_mortgage": 223000.0,
        "cash_taken_out": 0,
        "new_mortgage": 250000,
        "extra_cash_added": 27000.0,
        "replacement_price": 500000,
        "balances": true
      },
      "cash_received": 0.0,
      "net_mortgage_relief": 0.0,
      "boot": 0.0,
      "recognized_gain": 0.0,
      "deferred_gain": 205500.0,
      "replacement_basis": 294500.0,
      "tax_plain_sale": 36825.0,
      "tax_now_with_exchange": 0.0,
      "tax_deferred": 36825.0
    },
    {
      "name": "B: cash boot. Buy $450,000, new mortgage $277,000, take $50,000 cash out",
      "sale_price": 450000,
      "selling_cost_pct": 6,
      "amount_realized": 423000.0,
      "adjusted_basis": 217500,
      "realized_gain": 205500.0,
      "sources_and_uses": {
        "net_proceeds_after_old_mortgage": 223000.0,
        "cash_taken_out": 50000,
        "new_mortgage": 277000,
        "extra_cash_added": 0.0,
        "replacement_price": 450000,
        "balances": true
      },
      "cash_received": 50000.0,
      "net_mortgage_relief": 0.0,
      "boot": 50000.0,
      "recognized_gain": 50000.0,
      "deferred_gain": 155500.0,
      "replacement_basis": 294500.0,
      "tax_plain_sale": 36825.0,
      "tax_now_with_exchange": 12500.0,
      "tax_deferred": 24325.0
    },
    {
      "name": "C: mortgage relief. Buy $380,000, new mortgage $100,000, add $57,000 cash",
      "sale_price": 450000,
      "selling_cost_pct": 6,
      "amount_realized": 423000.0,
      "adjusted_basis": 217500,
      "realized_gain": 205500.0,
      "sources_and_uses": {
        "net_proceeds_after_old_mortgage": 223000.0,
        "cash_taken_out": 0,
        "new_mortgage": 100000,
        "extra_cash_added": 57000.0,
        "replacement_price": 380000,
        "balances": true
      },
      "cash_received": 0.0,
      "net_mortgage_relief": 43000.0,
      "boot": 43000.0,
      "recognized_gain": 43000.0,
      "deferred_gain": 162500.0,
      "replacement_basis": 217500.0,
      "tax_plain_sale": 36825.0,
      "tax_now_with_exchange": 10750.0,
      "tax_deferred": 26075.0
    }
  ],
  "boundary_unspent_cash": {
    "sale_price": 450000,
    "selling_cost_pct": 6,
    "amount_realized": 423000.0,
    "adjusted_basis": 217500,
    "realized_gain": 205500.0,
    "sources_and_uses": {
      "net_proceeds_after_old_mortgage": 223000.0,
      "cash_taken_out": 0,
      "new_mortgage": 200000,
      "extra_cash_added": 0.0,
      "replacement_price": 400000,
      "balances": false
    },
    "cash_received": 23000.0,
    "net_mortgage_relief": 0.0,
    "boot": 23000.0,
    "recognized_gain": 23000.0,
    "deferred_gain": 182500.0,
    "replacement_basis": 217500.0,
    "tax_plain_sale": 36825.0,
    "tax_now_with_exchange": 5750.0,
    "tax_deferred": 31075.0
  },
  "boundary_no_gain": {
    "sale_price": 200000,
    "selling_cost_pct": 6,
    "amount_realized": 188000.0,
    "adjusted_basis": 217500,
    "realized_gain": -29500.0,
    "sources_and_uses": {
      "net_proceeds_after_old_mortgage": 188000.0,
      "cash_taken_out": 0,
      "new_mortgage": 0,
      "extra_cash_added": 12000.0,
      "replacement_price": 200000,
      "balances": true
    },
    "cash_received": 0.0,
    "net_mortgage_relief": 0.0,
    "boot": 0.0,
    "recognized_gain": 0.0,
    "deferred_gain": 0.0,
    "replacement_basis": 229500.0,
    "tax_plain_sale": 0.0,
    "tax_now_with_exchange": 0.0,
    "tax_deferred": 0.0
  },
  "counterexample": {
    "case": "Gain is small, the replacement cannot be identified within 45 days, or the replacement is sold soon",
    "note": "Deferred gain is carried into a lower replacement basis, so the tax comes due when the replacement is sold."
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
### `reports/mindmap-pass/2026-12-16-tool-usage/research/autocomplete.1031-exchange.csv`
```
seed,suggestion,via
1031 exchange,what 1031 exchange,question:what
1031 exchange,what 1031 exchange means,question:what
1031 exchange,what is 1031 exchange in real estate,question:what
1031 exchange,what is 1031 exchange california,question:what
1031 exchange,what is 1031 exchange company,question:what
1031 exchange,what is 1031 exchange property,question:what
1031 exchange,what is 1031 exchange and how does it work,question:what
1031 exchange,what are 1031 exchange funds,question:what
1031 exchange,what is 1031 exchange rules,question:what
1031 exchange,what can 1031 exchange funds be used for,question:what
1031 exchange,how 1031 exchange works,question:how
1031 exchange,how 1031 exchange,question:how
1031 exchange,how does 1031 exchange work in real estate,question:how
1031 exchange,how does 1031 exchange work for dummies,question:how
1031 exchange,how many 1031 exchanges per year,question:how
1031 exchange,how long 1031 exchange,question:how
1031 exchange,how does 1031 exchange work in california,question:how
1031 exchange,how much 1031 exchange cost,question:how
1031 exchange,how to 1031 exchange primary residence,question:how
1031 exchange,why 1031 exchange,question:why
1031 exchange,why 1031 exchange is bad,question:why
1031 exchange,why 1031 exchange is good,question:why
1031 exchange,why use 1031 exchange,question:why
1031 exchange,why was the 1031 exchange created,question:why
1031 exchange,what is the purpose of a 1031 exchange,question:why
1031 exchange,why do a 1031 exchange,question:why
1031 exchange,is 1031 exchange worth it,question:why
1031 exchange,is 1031 exchange for investment property only,question:is
1031 exchange,is 1031 exchange still available,question:is
1031 exchange,is 1031 exchange for primary residence,question:is
1031 exchange,is 1031 exchange only for rental property,question:is
1031 exchange,is 1031 exchange only for real estate,question:is
1031 exchange,is 1031 exchange a good idea,question:is
1031 exchange,is 1031 exchange,question:is
1031 exchange,is 1031 exchange tax free,question:is
1031 exchange,does 1031 exchange apply to primary residence,question:is
1031 exchange,does 1031 exchange avoid depreciation recapture,question:does
1031 exchange,does 1031 exchange work for primary residence,question:does
1031 exchange,does 1031 exchange apply to second home,question:does
1031 exchange,does 1031 exchange apply to residential property,question:does
1031 exchange,does 1031 exchange have to be in same state,question:does
1031 exchange,does 1031 exchange apply to stocks,question:does
1031 exchange,does 1031 exchange avoid state taxes,question:does
1031 exchange,does 1031 exchange defer state taxes,question:does
1031 exchange,does 1031 exchange defer depreciation recapture,question:does
1031 exchange,can 1031 exchange be used for second home,question:can
1031 exchange,can 1031 exchange be used for personal residence,question:can
1031 exchange,can 1031 exchange be used for primary residence,question:can
1031 exchange,can 1031 exchange funds be used for closing costs,question:can
1031 exchange,can 1031 exchange be used for stocks,question:can
1031 exchange,can 1031 exchange be used for land,question:can
1031 exchange,can 1031 exchange be used for improvements,question:can
1031 exchange,can 1031 exchange be used for reit,question:can
1031 exchange,can 1031 exchange be used for construction,question:can
1031 exchange,can 1031 exchange funds be used for renovations,question:can
1031 exchange,can 1031 exchange be u
```
### `reports/mindmap-pass/2026-12-16-tool-usage/research/sources/irs-8824-instr.txt`
```
URL: https://www.irs.gov/instructions/i8824
Retrieved UTC: 2026-12-16T19:16:40.643936Z


Instructions for Form 8824 (2026) | Internal Revenue Service
      Skip to main content
Official websites use .gov
A 
.gov
 website belongs to an official government organization in the United States.
Secure .gov websites use HTTPS
          A 
lock
          (
)
          or 
https://
 means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.
      Search IRS tasks, forms, and answers
        Suggestions
      English
Español
中文 (简体)
中文 (繁體)
한국어
Русский
Tiếng Việt
Kreyòl ayisyen
File
Overview
INFORMATION FOR…
Individuals
Business and self-employed
Charities and nonprofits
International filers
Retirement
Governments and tax-exempt bonds
Indian Tribal Governments
FILING FOR INDIVIDUALS
How to file
When to file
Where to file
Update your information
POPULAR
Tax record (transcript)
Apply for an Employer ID Number (EIN)
Amend return
Identity Protection PIN (IP PIN)
Pay
Overview
PAY BY
Bank Account (Direct Pay)
Payment Plan (Installment Agreement)
Electronic Federal Tax Payment System (EFTPS)
POPULAR
Your Online Account
Tax Withholding Estimator
Estimated Taxes
Penalties
Refunds
Overview
About refunds
Direct deposit
Reduced refunds
Where’s my amended return?
Credits & Deductions
Overview
INFORMATION FOR...
Individuals
Businesses & Self-Employed
POPULAR
Earned Income Credit (EITC)
Child Tax Credit
Clean Energy and Vehicle Credits
Standard Deduction
Retirement Plans
Forms
Overview
POPULAR FORMS & INSTRUCTIONS
Form 1040
Form 1040 Instructions
Form W-9
Form 4506-T
Form W-4
Form 941
Form W-2
Form 9465
POPULAR FOR TAX PROS
Form 1040-X
Form 2848
Form W-7
Circular 230
Report Fraud
Overview
Tax fraud and scams
Identity theft
Fake IRS email or message
Tax return preparer misconduct
Help for tax professionals
Search
Include Historical Content
- Any -
No
Include Historical Content
- Any -
No
Search
Instructions for Form 8824 - Introductory Material
Future Developments
What’s New
End of statutory deferral period for qualified opportunity funds (QOFs).
Reminders
Write-in space available for e-filed Form 8824.
Line 25b.
Treatment of capital gains from the sale or exchange of qualified farmland property.
Exchanges limited to real property.
General Instructions
Purpose of Form
Multiple exchanges.
When To File
Like-Kind Exchanges (Form 8824: Parts I, II, and III)
Section 1031 regulations.
Like-kind property.
Definition of Real Property
Tangible property.
Intangible property.
Intangible property that is never real property under section 1031.
Stock that is real property.
Property affixed to or integrated into real property.
Deferred Exchanges
Safe harbors.
Incidental personal property.
Exchange with a related party.
Multi-Asset Exchanges
Reporting of multi-asset exchanges.
Exchanges Using a Qualified Exchange Accommodation Arrangement (QEAA)
Property Used as Home
Property used partly as home.
More information.
Additional Information
Specific Instructions
Lines 1 and 2.
Line 5.
Line 6.
Line 7.
Replacement property previously owned by a related party.
Tolling of holding period.
Lines 11a through 11c.
Line 11c.
Lines 12, 12a, 13, and 14.
Line 12a.
Line 13.
Line 14.
Lines 15 and 15a.
Line 15a.
Line 18.
Line 19.
Line 20.
Figuring amounts for lines 15 through 20.
Example.
Line 21.
Section 1245 real property.
Section 1250 property.
Section 1252, 1254, and 1255 property.
Line 22.
Line 24.
Figuring amounts for lines 21 through 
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
### `reports/mindmap-pass/specs/1031-exchange-calculator-spec.md`
```
# Spec — /real-estate/1031-exchange-calculator/ (tool-usage pass 2026-10-21, next in line)

- **Route:** /real-estate/1031-exchange-calculator/ (real-estate spoke with its own `islandId`).
- **Format + rationale:** calculator — "1031 exchange calculator" 480/mo, KD 0 (dataforseo); PAA "How do you calculate gain on a 1031 exchange?", "Is it better to pay capital gains or do a 1031 exchange?". The existing /compare/1031-exchange-vs-opportunity-zone answers a different question (which program).
- **What it does:** inputs relinquished property sale price, selling costs, adjusted basis (or price + improvements − depreciation), replacement property price, new mortgage vs old mortgage relieved, cash received; outputs realized gain, recognized gain (boot: cash + net mortgage relief), deferred gain, basis of the replacement property, and the tax on the boot using `computeSaleTax()` from `src/lib/rental-sale-tax.ts`. Shows the 45-day identification and 180-day exchange deadlines.
- **Data sources:** IRS Form 8824 instructions (realized/recognized gain, boot netting, replacement basis); IRS "Like-Kind Exchanges — Real Estate Tax Tips" (45/180-day rules; real property only after 2017).
- **Keywords:** 1031 exchange calculator; how to calculate gain on a 1031 exchange; 1031 boot calculator; 1031 exchange basis calculator.
- **Dependencies:** `src/lib/rental-sale-tax.ts`; book picks via `ToolPicks`.
- **Placeholder route:** none needed.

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
