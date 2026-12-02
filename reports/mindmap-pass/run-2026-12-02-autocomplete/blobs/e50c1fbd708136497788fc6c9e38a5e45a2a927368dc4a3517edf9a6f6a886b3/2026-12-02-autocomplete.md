---
mindmap_pass_date: 2026-12-02
source: "reports/mindmap-pass/run-2026-12-02-autocomplete/brief.txt"
interpreted_brief: "Unattended autocomplete pass on five personal-finance calculator seeds. All 1,380 completions were accounted for; the site already covers almost every head-term variant, so the chart keeps four genuine gaps as new calculator pages (FERS pension, Monte Carlo retirement, retirement countdown, wedding budget) and one internal-link row, and records covered, dropped and deferred rows honestly."
status: ready-for-approval
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lens 1 + 3 direct intent. 'fers retirement calculator' 8,100/mo KD27 (SEMRUSH us, 2026-12-02); completions: what is fers retirement calculator, retirement calculator federal employee, gs employee, opm, opm fers, high 3, usps (7 rows). lookup: no match; /retirement/military-retirement-calculator/ serves a different pension system. Site has no federal civilian pension page. | Create /fers-retirement-calculator/ [calculator]: high-3 salary, years of service and retirement age give the FERS basic annuity (1% or 1.1% rule), survivor-election reduction and, where eligible, the annuity supplement estimate. | create new content | /fers-retirement-calculator/ | calculator - inputs change the pension figure | interactive tool | interactive tool | winnable | SERP 2026-12-02: financialfreaks, govmoneybenefits, calcengine, wealthynickel, myfederalretirement, fedcalculator (small calculator sites); AI Overview present, cites formula; no major platform lock. | What will my FERS pension be? [PAA 2/5 on-topic (federal pension formula, average FERS); 3/5 off-topic: general retirement benchmarks; ac 7/7 fers/opm/federal-employee variants] | Figure: FERS basic annuity = 1% of high-3 per year of service (1.1% only if retiring at 62+ with 20+ years), minus any survivor-election reduction, plus an annuity supplement only for eligible immediate retirees before 62. | section 1: "Your FERS Pension Estimate" | A1 |
| Lens 1 direct intent. 'monte carlo retirement calculator' 1,300/mo KD8 and 'retirement calculator monte carlo' 210/mo KD48 (SEMRUSH us); completions: retirement calculator monte carlo, monte carlo simulation, what is monte carlo retirement calculator, retirement calculator simulator (4 rows). lookup: no match; the /retirement/ hub FAQ says it is NOT a Monte Carlo calculator, confirming the gap. | Create /monte-carlo-retirement-calculator/ [calculator]: a seeded, client-side simulation of many return paths showing the share of paths where savings last, with 10th/50th/90th percentile ending balances and a straight-line comparison. | create new content | /monte-carlo-retirement-calculator/ | calculator - inputs change the success rate | interactive tool | interactive tool | winnable | SERP 2026-12-02: fc.wealthmsi, investors.com, evernest, freefincal, cambridgeisb, investglass; AI Overview present; no PAA returned. | How likely is my retirement money to last across many market scenarios? [PAA 0/0 returned; ac 1/4 what-is (monte carlo retirement calculator)] | Verdict: report the share of simulated paths where savings last, shown beside the straight-line result, labelled as a model with the stated volatility and not a forecast. | section 1: "Your Simulated Chance the Money Lasts" | A2 |
| Lens 2 adjacent demand. 'retirement countdown calculator' 390/mo KD37, 'retirement calculator countdown' 50/mo (SEMRUSH us); completions: countdown, countdown app, days left, days left to work, how many days left, date (10 rows). lookup: no match. | Create /retirement-countdown-calculator/ [calculator]: date of birth plus target age (or a target date) gives days, weeks, months and weekdays remaining, with a link to the readiness calculators. | create new content | /retirement-countdown-calculator/ | calculator - date arithmetic | interactive tool | interactive tool | winnable | SERP 2026-12-02: earlyretirementcalculator, tickcounter, runrate.ai, play.google.com, whencanistopworking, whenretire; AI Overview present. | How many days until I retire? [verb-only - no PAA, no completions] | Figure: exact days, weeks, months and weekdays between today and the chosen retirement date, with no investment assumptions. | section 1: "Days Until Your Retirement Date" | A3 |
| Lens 2 adjacent demand. 'wedding budget calculator' 1,300/mo KD25 (SEMRUSH us); completion: budget calculator wedding (1 row from the budget seed). lookup: no match; /budget/ pages are generic monthly budgets. | Create /wedding-budget-calculator/ [calculator]: total budget and guest count split across editable categories, with per-guest cost and a funding timeline (months to save). | create new content | /wedding-budget-calculator/ | calculator - allocation depends on reader choices | interactive tool | interactive tool | winnable | SERP 2026-12-02: credello, fileion tools, myweddingbudgeter, vowfly, weddingguestbudget; AI Overview present; no major platform lock. | How should I split my wedding budget? [verb-only - no PAA, no completions] | Figure: a category split of the reader's own total, per-guest cost and monthly savings needed; starting weights are labelled planning placeholders, not industry averages. | section 1: "Split Your Wedding Budget" | A4 |
| Lens 1 coverage follow-through. The four new calculators need inbound links from relevant existing retirement, budget and guide pages so readers and crawlers reach them; lookup shows no existing links. | Add 2 inbound internal links to each of A1-A4 from inspected relevant existing routes (see per-page link placements). | add internal links | /retirement/ | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | A5 |

## Original request and acceptance

Turn real autocomplete demand around five calculator seeds into the few new or updated pages the site genuinely lacks, without duplicating its existing retirement, net worth, budget, emergency fund and savings goal pages, using conservative YMYL claims.

- **id:** REQ-1
**description:** Account for every completion row in the five frozen CSVs and dedupe against existing pages and history (true drops only).
**acceptance:** candidate-dispositions.csv lists all 1,380 rows with a disposition; the chart exclusions explain covered/dropped/deferred groups.
**actionIds:** - A1
- A2
- A3
- A4
- A5
- **id:** REQ-2
**description:** Create net-new pages only where no existing page serves the reader intent.
**acceptance:** Four new calculator routes exist with working inputs, an answer in section 1 or 2 and no overlap with existing routes.
**actionIds:** - A1
- A2
- A3
- A4
- **id:** REQ-3
**description:** Link each new page from relevant existing pages and register it for sitemap and IndexNow.
**acceptance:** Each new route has at least 2 inbound links from inspected relevant routes.
**actionIds:** - A5
- **id:** REQ-4
**description:** Keep claims conservative for a finance (YMYL) site with no invented tests or measured outcomes.
**acceptance:** Rendered pages label modeled/calculated results, cite OPM for FERS rules, and make no testing or guarantee claims.
**actionIds:** - A1
- A2
- A3
- A4

### Presentation — A1

**medium:** interactive tool
**placement:** Opening section, above the explanation
**reason:** Federal employees need their own high-3, service and age; the 1% versus 1.1% threshold flips on one input.
**readerInputs:** - High-3 average salary
- Years and months of service
- Retirement age
- Survivor election (none/25%/50%)
- Estimated Social Security at 62 (for supplement)
**interaction:** **decision:** build
**reason:** Reader inputs change the answer, so a static table cannot give their own number.
**animation:** **decision:** use
**reason:** Annuity bars update as age crosses 62 so the 1.1% step is visible; reduced-motion shows static values.

### Presentation — A2

**medium:** interactive tool
**placement:** Opening section, above the method
**reason:** Sequence-of-returns risk only appears when many paths are run; a single straight-line number hides it.
**readerInputs:** - Starting balance
- Annual withdrawal
- Expected return
- Volatility (standard deviation)
- Inflation
- Years in retirement
**interaction:** **decision:** build
**reason:** Reader inputs change the answer, so a static table cannot give their own number.
**animation:** **decision:** use
**reason:** A fan of percentile paths redraws as volatility changes; reduced-motion shows the final chart.

### Presentation — A3

**medium:** interactive tool
**placement:** Opening section
**reason:** The reader only needs their own dates; the answer is a live count.
**readerInputs:** - Date of birth
- Target retirement age or date
**interaction:** **decision:** build
**reason:** Reader inputs change the answer, so a static table cannot give their own number.
**animation:** **decision:** not-useful
**reason:** The day count updates as dates change; reduced-motion shows a static count.

### Presentation — A4

**medium:** interactive tool
**placement:** Opening section
**reason:** Totals, guest count and priorities differ per couple; editable weights change every line.
**readerInputs:** - Total budget
- Guest count
- Category weights
- Months until the wedding
**interaction:** **decision:** build
**reason:** Reader inputs change the answer, so a static table cannot give their own number.
**animation:** **decision:** use
**reason:** Bars rescale as weights move so trade-offs are visible; reduced-motion shows static bars.

## Emerging search patterns (clusters)

- Federal civilian pension (FERS): fers retirement calculator 8,100; retirement calculator federal employee / gs employee / opm / opm fers / usps; SEMRUSH measured; create A1.
- Monte Carlo retirement: monte carlo retirement calculator 1,300; retirement calculator monte carlo / simulation / simulator; SEMRUSH measured; create A2.
- Retirement countdown: retirement countdown calculator 390; days left / countdown app; SEMRUSH measured; create A3.
- Wedding budget: wedding budget calculator 1,300; budget calculator wedding; SEMRUSH measured; create A4.
- Covered by existing pages (no action): retirement for couples, with social security/pension, withdrawal/how long will money last, by age, spreadsheet/template, net worth by age/401k/projection/spreadsheet, 50/30/20 and zero-based budgets, emergency fund amount/by income, savings goal calculators.
- Deferred (insufficient primary capture or low volume): retirement/full retirement age (SSA and OPM pages blocked to automated fetch), state/local pension systems (teacher, CalPERS), savings goals by age, savings rate, vacation and weekly budgets.

## Exclusions

- Rows already served by existing pages (861 of 1,380): the retirement hub and its spokes (couples, retirement-income, early-retirement, pension, social-security, 401k, fire), /investing/withdrawal-calculator/, net-worth hub and 7 spokes, budget hub and 5 spokes, /emergency-fund-calculator/, /investing/savings-goal-calculator/, spreadsheet-template guides. coverage-lookup.txt and candidate-dispositions.csv have the per-row mapping.
- Dropped as noise or out of scope (460): non-US jurisdictions and brand-specific completions (UK Budget, Canada, India, banks), college net price calculators, net income/take-home pay variants (paycheck and salary calculators exist), game/crypto/accounting artifacts, one exact duplicate. No row dropped as unsafe.
- Deferred (37): retirement age / full retirement age (volume 2,900-4,400, KD 66-84; SSA/OPM primary pages returned HTTP 403 to automated fetch), state and local pension systems, savings goals by age, savings rate, vacation and weekly budgets.
- Retirement hub already answers 'is this a Monte Carlo calculator' and 'why calculators give different results', and the emergency-fund calculator already answers amount, income basis and timeline, so no body updates were added.

## New-page briefs

### A1 — /fers-retirement-calculator/

**Identity**

**title:** FERS Retirement Calculator: Estimate Your Pension
**pageType:** calculator
**format:** calculator - inputs change the pension figure
**medium:** interactive tool

**Reader and answer**

**question:** What will my FERS pension be? [PAA 2/5 on-topic (federal pension formula, average FERS); 3/5 off-topic: general retirement benchmarks; ac 7/7 fers/opm/federal-employee variants]
**answer:** Figure: FERS basic annuity = 1% of high-3 per year of service (1.1% only if retiring at 62+ with 20+ years), minus any survivor-election reduction, plus an annuity supplement only for eligible immediate retirees before 62.
**placement:** section 1: "Your FERS Pension Estimate"

**Keyword evidence**

Primary 'fers retirement calculator' 8,100/mo KD27 (SEMRUSH us, 2026-12-02, measured); supporting: retirement calculator federal employee, gs employee, opm, opm fers, retirement calculator high 3 (autocomplete 2026-12-02, no separate measured volume).

**SERP and questions**

SERP read 2026-12-02 (serp.json): small calculator sites hold page one, no forum domination, AI Overview present. PAA: 'What is the formula for federal pension?', 'What is the average FERS retirement?' (on-topic); other PAA are generic retirement benchmarks (off-topic). Opportunity: a calculator with the 1% versus 1.1% threshold, survivor reduction and supplement explained. Limit: AI Overview may answer the formula directly.

**Why a new page**

Closest routes: /retirement/military-retirement-calculator/ (military High-3 and 2.0% multipliers, different system), /retirement/pension-calculator/ (generic defined-benefit), /guides/2027-cola-federal-military-retirees/ (COLA news). None answers the FERS civilian formula. coverage-lookup shows no match for the FERS question; no commits touch a FERS route. Independent duplicate review is the CHART-REVIEW decision.

**Planned outline**

- **heading:** Your FERS Pension Estimate
**purpose:** Calculator plus the direct answer: formula, example result, what changes at 62 and 20 years.
- **heading:** How the FERS Basic Annuity Is Calculated
**purpose:** 1% versus 1.1% rule, high-3 definition, service rounding, per OPM.
- **heading:** Survivor Elections and Annuity Reductions
**purpose:** 50% survivor option reduces the annuity 10% and 25% reduces 5%, per OPM; which inputs the tool applies.
- **heading:** FERS Annuity Supplement Before 62
**purpose:** Eligibility and the supplement formula (Social Security estimate x FERS service / 40), earnings test, end date.
- **heading:** Minimum Retirement Age by Birth Year
**purpose:** OPM MRA table and the immediate retirement combinations.
- **heading:** Common Mistakes
**purpose:** Mixing military or CSRS rules, ignoring COLA age rule, assuming supplement for deferred retirees.
- **heading:** FAQs
**purpose:** Formula, average pension (only if sourced), COLA at 62, difference from military pension.

**Contribution and evidence**

Basis: calculated, with reported OPM rules. Decision gap: readers do not know that retiring at 62+ with 20 years raises the multiplier to 1.1% and that the supplement bridges to Social Security. Sources: OPM computation and types-of-retirement pages (saved text, retrieved 2026-12-02; direct fetch returned 403 so quotations came via WebFetch). Calculation: annuity = rate x high-3 x service; supplement = SS estimate x service/40. Counterexample: retiring at 61 with 30 years gives 1% not 1.1%; deferring one year changes the annuity by 10%. Unknowns: COLA percentages and sick leave credit are not in the saved OPM text and are not modeled. Attribution: 'Our calculation applies the OPM formula to your inputs'.

**Tables, tools or visuals**

Tool inputs: high-3, years/months of service, retirement age, survivor election, SS estimate. Outputs: annual and monthly annuity, supplement, reduction. Worked-example table: 3 scenarios (age 60 / 62 / 62 with 20+ yrs) computed from the same formula. Sourced constants: 1%, 1.1%, 10%/5% reductions, MRA table, supplement formula.

**Testing and review**

Site permission: _experience.md section G excludes financial services, so no TESTED format, title, byline or schema; calculated/modeled labels only. Review profile: classify per content-review-policy (consequential retirement-income figures suggest HIGH). No professional review is mandated by local rules; no clinical, tax-advice or legal claims. Publisher's Take registered in WRITE.

**Planned takeaway**

Takeaway: for an immediate FERS retiree the 1.1% multiplier applies only at 62+ with 20+ years, so one year of timing can change the pension; it applies to civilian FERS employees, not military or CSRS, and the result is an estimate pending OPM's own calculation. Supported by OPM text and our formula; changes if OPM revises the rules.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /retirement/military-retirement-calculator/
**target:** /fers-retirement-calculator/
**section:** Related calculators (FAQ or closing)
**anchor:** FERS retirement calculator
**purpose:** Federal civilians landing on the military page reach the right system
**inspection:** **path:** src/data/spokes-retirement.ts
**sha256:** 091b5eb0baf6e706f4100ff6397186663f96271355502a72b41db803afeb5241
- **source:** /guides/2027-cola-federal-military-retirees/
**target:** /fers-retirement-calculator/
**section:** FERS retiree section
**anchor:** estimate your FERS pension
**purpose:** Readers checking COLA can estimate the base annuity
**inspection:** **path:** src/data/guides.ts
**sha256:** 53c57e31c0299f12add0820a6e58c8c12dacd42d9e12b9e039490cbf2fb48c8b

**Outbound internal links**

**placements:** - **source:** /fers-retirement-calculator/
**target:** /retirement/social-security-retirement-calculator/
**section:** FERS Annuity Supplement Before 62
**anchor:** Social Security estimate
**purpose:** Supplement depends on a Social Security estimate
**inspection:** **path:** src/data/spokes-retirement.ts
**sha256:** 091b5eb0baf6e706f4100ff6397186663f96271355502a72b41db803afeb5241
- **source:** /fers-retirement-calculator/
**target:** /guides/2027-social-security-cola/
**section:** Common Mistakes
**anchor:** Social Security COLA
**purpose:** COLA context for the post-62 annuity
**inspection:** **path:** src/data/guides.ts
**sha256:** 53c57e31c0299f12add0820a6e58c8c12dacd42d9e12b9e039490cbf2fb48c8b

**Technical and measurement scope**

New calculator island registered in src/components/CalculatorIsland.tsx and src/data/registry.ts LIVE_IDS following the debt-payoff-calculator precedent; CALCULATORS entry in src/data/calculators.ts (metaTitle <=60 chars, description <=160, FAQs, sources); canonical, sitemap and JSON-LD come from the shared calculator template; IndexNow after live check. Measurement: new route, status not-yet-published, age-matched comparator in growth.json; GSC baseline unavailable (no history), never zero; no uplift claimed.

### A2 — /monte-carlo-retirement-calculator/

**Identity**

**title:** Monte Carlo Retirement Calculator: Chance Your Money Lasts
**pageType:** calculator
**format:** calculator - inputs change the success rate
**medium:** interactive tool

**Reader and answer**

**question:** How likely is my retirement money to last across many market scenarios? [PAA 0/0 returned; ac 1/4 what-is (monte carlo retirement calculator)]
**answer:** Verdict: report the share of simulated paths where savings last, shown beside the straight-line result, labelled as a model with the stated volatility and not a forecast.
**placement:** section 1: "Your Simulated Chance the Money Lasts"

**Keyword evidence**

Primary 'monte carlo retirement calculator' 1,300/mo KD8 (SEMRUSH us, 2026-12-02, measured); supporting 'retirement calculator monte carlo' 210 KD48; completions: monte carlo simulation, what is monte carlo retirement calculator, retirement calculator simulator.

**SERP and questions**

SERP read 2026-12-02: smaller finance sites (fc.wealthmsi, freefincal, cambridgeisb, evernest) and investors.com; no PAA returned; AI Overview present. Opportunity: low KD, and the site's own hub already refers readers elsewhere. Limit: a simulation depends on user-set volatility, so results are illustrative.

**Why a new page**

Closest routes: /retirement/ hub (FAQ states it is not Monte Carlo and uses a fixed return), /investing/withdrawal-calculator/ (fixed-rate withdrawals), /guides/how-long-will-1-million-last-in-retirement/ (straight-line). None runs varied return paths; no commits touch a Monte Carlo route. Independent duplicate review is the CHART-REVIEW decision.

**Planned outline**

- **heading:** Your Simulated Chance the Money Lasts
**purpose:** Calculator, success percentage, percentile ending balances and straight-line comparison.
- **heading:** What a Monte Carlo Simulation Does
**purpose:** Plain-language method: many random return paths, fixed seed, success definition.
- **heading:** Assumptions You Control
**purpose:** Return, volatility, inflation, withdrawal, years; why results move.
- **heading:** Monte Carlo Versus a Straight-Line Projection
**purpose:** Sequence-of-returns risk; worked example showing the same average return with different outcomes.
- **heading:** Limits of the Model
**purpose:** No taxes, no fees, constant spending, normal-style returns; not a forecast.
- **heading:** FAQs
**purpose:** What success rate is enough (no universal threshold claimed), seed and repeatability, difference from the hub calculator.

**Contribution and evidence**

Basis: modeled. Method: seeded PRNG (fixed seed), N trials, annual log-normal returns from user mean and volatility, inflation-adjusted withdrawals, success if balance stays positive through the final year. Executable code, inputs and JSON output saved in WRITE (evidence/<slug>/). Counterexample: volatility 0 reproduces the straight-line result; high volatility with early losses fails even at a favorable average. Unknowns: real return distributions are not normal; no claim about historical outcomes is made. Attribution: 'In our internal modeling we ran N simulated paths using your inputs'.

**Tables, tools or visuals**

Tool inputs: balance, withdrawal, return, volatility, inflation, years. Outputs: success %, 10/50/90 percentile balances, chart of paths. Static scenario table (3 volatility levels) generated by the same code. All parameters are user inputs; defaults labelled placeholders.

**Testing and review**

Site permission: _experience.md section G excludes financial services, so no TESTED format, title, byline or schema; calculated/modeled labels only. Review profile: classify per content-review-policy (consequential retirement-income figures suggest HIGH). No professional review is mandated by local rules; no clinical, tax-advice or legal claims. Publisher's Take registered in WRITE.

**Planned takeaway**

Takeaway: the simulated success rate is a way to see sequence risk, not a prediction; a plan that only works at one fixed return deserves a lower withdrawal or a buffer. Applies to readers with a defined balance and withdrawal; changes if their spending, volatility or horizon differs.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /retirement/
**target:** /monte-carlo-retirement-calculator/
**section:** FAQ: Is this a Monte Carlo retirement calculator?
**anchor:** Monte Carlo retirement calculator
**purpose:** The hub says it is not Monte Carlo; this links to one
**inspection:** **path:** src/data/calculators.ts
**sha256:** b2ad95ca85b8c2868291eaff5c0a6615c381ef01ebba8ef2746f495fba298267
- **source:** /investing/withdrawal-calculator/
**target:** /monte-carlo-retirement-calculator/
**section:** Related tools or FAQ
**anchor:** test your withdrawal across market scenarios
**purpose:** Fixed-rate withdrawal readers can stress-test the plan
**inspection:** **path:** src/data/spokes-investing.ts
**sha256:** 1bbe9ffd27bdc3f1f02659ae99327522f6fec0161b74ea32a410b1da1e6dc882

**Outbound internal links**

**placements:** - **source:** /monte-carlo-retirement-calculator/
**target:** /guides/how-long-will-1-million-last-in-retirement/
**section:** Monte Carlo Versus a Straight-Line Projection
**anchor:** how long $1 million lasts
**purpose:** Straight-line comparison reference
**inspection:** **path:** src/data/guides.ts
**sha256:** 53c57e31c0299f12add0820a6e58c8c12dacd42d9e12b9e039490cbf2fb48c8b
- **source:** /monte-carlo-retirement-calculator/
**target:** /investing/withdrawal-calculator/
**section:** Assumptions You Control
**anchor:** withdrawal calculator
**purpose:** Fixed-rate withdrawal alternative
**inspection:** **path:** src/data/spokes-investing.ts
**sha256:** 1bbe9ffd27bdc3f1f02659ae99327522f6fec0161b74ea32a410b1da1e6dc882

**Technical and measurement scope**

New calculator island registered in src/components/CalculatorIsland.tsx and src/data/registry.ts LIVE_IDS following the debt-payoff-calculator precedent; CALCULATORS entry in src/data/calculators.ts (metaTitle <=60 chars, description <=160, FAQs, sources); canonical, sitemap and JSON-LD come from the shared calculator template; IndexNow after live check. Measurement: new route, status not-yet-published, age-matched comparator in growth.json; GSC baseline unavailable (no history), never zero; no uplift claimed.

### A3 — /retirement-countdown-calculator/

**Identity**

**title:** Retirement Countdown Calculator: Days Until You Retire
**pageType:** calculator
**format:** calculator - date arithmetic
**medium:** interactive tool

**Reader and answer**

**question:** How many days until I retire? [verb-only - no PAA, no completions]
**answer:** Figure: exact days, weeks, months and weekdays between today and the chosen retirement date, with no investment assumptions.
**placement:** section 1: "Days Until Your Retirement Date"

**Keyword evidence**

Primary 'retirement countdown calculator' 390/mo KD37 (SEMRUSH us, 2026-12-02, measured); supporting 'retirement calculator countdown' 50 KD33; completions: countdown app, days left to work, how many days left, retirement calculator date (10 rows).

**SERP and questions**

SERP read 2026-12-02: earlyretirementcalculator, tickcounter, runrate.ai, a Play Store app, whencanistopworking, whenretire; no PAA; AI Overview present. Opportunity: a clean count that links to readiness math. Limit: low-complexity, many app/toy competitors.

**Why a new page**

Closest routes: /guides/am-i-ready-to-retire/ (readiness steps), /retirement/early-retirement-calculator/ (savings gap). Neither counts days. coverage-lookup no match. No commits touch a countdown route. Independent duplicate review is the CHART-REVIEW decision.

**Planned outline**

- **heading:** Days Until Your Retirement Date
**purpose:** Calculator and direct answer: days, weeks, months, weekdays.
- **heading:** How the Countdown Is Counted
**purpose:** Date arithmetic, calendar days versus weekdays, holidays and leave not subtracted.
- **heading:** Choosing Your Date
**purpose:** Age-based dates (62, full retirement age, 67) described conditionally without SSA specifics beyond what is cited.
- **heading:** What to Check Before the Date
**purpose:** Links to readiness and savings calculators.
- **heading:** FAQs
**purpose:** Does it include holidays, how to pick a date, difference from savings readiness.

**Contribution and evidence**

Basis: calculated (date arithmetic, no financial assumptions). Executable check saved in WRITE with boundary dates (leap day, past date). Counterexample: a date already passed shows zero, not negative. Unknowns: exact work days depend on the reader's employer calendar. Attribution: 'Our calculator counts calendar days and weekdays between today and your date'. No external factual claims needed beyond optional SSA age references which must be cited or omitted.

**Tables, tools or visuals**

Inputs: date of birth, target age or date. Outputs: counts. Boundary table (leap day, today, past date). No sourced constants.

**Testing and review**

Site permission: _experience.md section G excludes financial services, so no TESTED format, title, byline or schema; calculated/modeled labels only. Review profile: classify per content-review-policy (consequential retirement-income figures suggest HIGH). No professional review is mandated by local rules; no clinical, tax-advice or legal claims. Publisher's Take registered in WRITE.

**Planned takeaway**

Takeaway: the count answers 'how long', not 'am I ready'; pair it with a savings readiness check before fixing a date. Applies to anyone choosing a date; changes if the date moves.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /guides/am-i-ready-to-retire/
**target:** /retirement-countdown-calculator/
**section:** Next steps or related tools
**anchor:** retirement countdown calculator
**purpose:** Readers with a date can see the days remaining
**inspection:** **path:** src/data/guides.ts
**sha256:** 53c57e31c0299f12add0820a6e58c8c12dacd42d9e12b9e039490cbf2fb48c8b
- **source:** /retirement/early-retirement-calculator/
**target:** /retirement-countdown-calculator/
**section:** Related tools or closing
**anchor:** count the days to your retirement date
**purpose:** Early-retirement readers can turn an age into a date
**inspection:** **path:** src/data/spokes-retirement.ts
**sha256:** 091b5eb0baf6e706f4100ff6397186663f96271355502a72b41db803afeb5241

**Outbound internal links**

**placements:** - **source:** /retirement-countdown-calculator/
**target:** /retirement/
**section:** What to Check Before the Date
**anchor:** retirement calculator
**purpose:** Savings readiness next step
**inspection:** **path:** src/data/calculators.ts
**sha256:** b2ad95ca85b8c2868291eaff5c0a6615c381ef01ebba8ef2746f495fba298267
- **source:** /retirement-countdown-calculator/
**target:** /guides/am-i-ready-to-retire/
**section:** What to Check Before the Date
**anchor:** Am I ready to retire
**purpose:** Readiness guide
**inspection:** **path:** src/data/guides.ts
**sha256:** 53c57e31c0299f12add0820a6e58c8c12dacd42d9e12b9e039490cbf2fb48c8b

**Technical and measurement scope**

New calculator island registered in src/components/CalculatorIsland.tsx and src/data/registry.ts LIVE_IDS following the debt-payoff-calculator precedent; CALCULATORS entry in src/data/calculators.ts (metaTitle <=60 chars, description <=160, FAQs, sources); canonical, sitemap and JSON-LD come from the shared calculator template; IndexNow after live check. Measurement: new route, status not-yet-published, age-matched comparator in growth.json; GSC baseline unavailable (no history), never zero; no uplift claimed.

### A4 — /wedding-budget-calculator/

**Identity**

**title:** Wedding Budget Calculator: Split Your Total
**pageType:** calculator
**format:** calculator - allocation depends on reader choices
**medium:** interactive tool

**Reader and answer**

**question:** How should I split my wedding budget? [verb-only - no PAA, no completions]
**answer:** Figure: a category split of the reader's own total, per-guest cost and monthly savings needed; starting weights are labelled planning placeholders, not industry averages.
**placement:** section 1: "Split Your Wedding Budget"

**Keyword evidence**

Primary 'wedding budget calculator' 1,300/mo KD25 (SEMRUSH us, 2026-12-02, measured); completion 'budget calculator wedding' (autocomplete, budget seed).

**SERP and questions**

SERP read 2026-12-02: credello, fileion tools, myweddingbudgeter, vowfly, weddingguestbudget, weddingengage; no PAA; AI Overview present. Opportunity: low-authority page one. Limit: any 'average wedding cost' claim needs a primary source, so none is planned.

**Why a new page**

Closest routes: /budget/ hub, /budget/50-30-20-budget-calculator/, /guides/how-to-make-a-budget/ (generic monthly budgets). None addresses a one-time event budget. coverage-lookup no match. No commits touch a wedding route. Independent duplicate review is the CHART-REVIEW decision.

**Planned outline**

- **heading:** Split Your Wedding Budget
**purpose:** Calculator: total, guests, category split, per-guest cost, months to save.
- **heading:** How the Split Is Calculated
**purpose:** Weights sum to 100%, per-guest math, savings timeline; weights are placeholders to edit.
- **heading:** Ways to Rebalance the Budget
**purpose:** Trade-offs when guest count or one category changes, shown with the tool's numbers.
- **heading:** Paying for the Wedding Without Debt
**purpose:** Savings timeline and link to emergency fund and savings goal tools; conditional, not advice.
- **heading:** FAQs
**purpose:** What to include, contingency line, deposits, no invented averages.

**Contribution and evidence**

Basis: calculated from user inputs. Executable boundary tests saved in WRITE (weights not summing to 100, zero guests). Counterexample: cutting guests 20% lowers per-guest-driven categories but not fixed venue fees. Unknowns: real vendor prices vary by region and are not asserted. Attribution: 'Our calculator splits the total you enter using weights you can change'.

**Tables, tools or visuals**

Inputs: total, guests, 8 editable category weights, months. Outputs: dollars per category, per-guest cost, monthly savings. Placeholder weights labelled as planning defaults, not averages.

**Testing and review**

Site permission: _experience.md section G excludes financial services, so no TESTED format, title, byline or schema; calculated/modeled labels only. Review profile: classify per content-review-policy (consequential retirement-income figures suggest HIGH). No professional review is mandated by local rules; no clinical, tax-advice or legal claims. Publisher's Take registered in WRITE.

**Planned takeaway**

Takeaway: fix the total and guest count first because they drive every line; a savings timeline shows whether the date or the budget must move. Applies to couples planning a wedding of any size; changes if costs are partly paid by others.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /guides/how-to-make-a-budget/
**target:** /wedding-budget-calculator/
**section:** Special-event or related tools
**anchor:** wedding budget calculator
**purpose:** Readers budgeting a one-time event
**inspection:** **path:** src/data/guides.ts
**sha256:** 53c57e31c0299f12add0820a6e58c8c12dacd42d9e12b9e039490cbf2fb48c8b
- **source:** /budget/
**target:** /wedding-budget-calculator/
**section:** Related budget tools
**anchor:** wedding budget
**purpose:** Budget hub readers with a wedding goal
**inspection:** **path:** src/data/calculators.ts
**sha256:** b2ad95ca85b8c2868291eaff5c0a6615c381ef01ebba8ef2746f495fba298267

**Outbound internal links**

**placements:** - **source:** /wedding-budget-calculator/
**target:** /budget/50-30-20-budget-calculator/
**section:** Paying for the Wedding Without Debt
**anchor:** 50/30/20 budget
**purpose:** Monthly budget to fund the savings
**inspection:** **path:** src/data/spokes-budget.ts
**sha256:** f1e645de7cf847ebd78606b7d292217c348214d8df3b207f5b1723c522aa0117
- **source:** /wedding-budget-calculator/
**target:** /emergency-fund-calculator/
**section:** Paying for the Wedding Without Debt
**anchor:** emergency fund calculator
**purpose:** Keep the safety net separate
**inspection:** **path:** src/data/calculators.ts
**sha256:** b2ad95ca85b8c2868291eaff5c0a6615c381ef01ebba8ef2746f495fba298267

**Technical and measurement scope**

New calculator island registered in src/components/CalculatorIsland.tsx and src/data/registry.ts LIVE_IDS following the debt-payoff-calculator precedent; CALCULATORS entry in src/data/calculators.ts (metaTitle <=60 chars, description <=160, FAQs, sources); canonical, sitemap and JSON-LD come from the shared calculator template; IndexNow after live check. Measurement: new route, status not-yet-published, age-matched comparator in growth.json; GSC baseline unavailable (no history), never zero; no uplift claimed.

## Execution plan

1. Record advisory cannibalization check (no destructive merges).
2. Apply any approved metadata updates (or N/A when none in chart).
3. Generate net-new approved routes with verified evidence packets.
4. Run independent Phase 4 rendered-page audit on all changed routes.
5. Apply any approved existing-page body enrichments (or N/A when none).
6. Add approved inbound and outbound internal links across inspected routes.
7. Update sitemaps and prepare IndexNow URL list without pre-deploy ping.
8. Compile Phase 8 execution and cluster summary.
9. Commit, deploy to main, verify HTTP 200 live renders, and submit IndexNow.

## Reviewer guardrails carried into writing

- F1 (important): Re-disposition these rows: either chart a new budget template/spreadsheet page (budget template google sheets 8,100 KD54 in volumes2.json; do SERP/PAA, coverage and brief) or defer with an honest reason; do not map them to retirement/net-worth spreadsheet guides. Fix the 6 xlsx/xls drops.
- F2 (important): Mark covered by /investing/tsp-calculator/ (and add an A1-to-TSP cross-link consideration).
- REQ-1 (requestCoverage): Every row accounted for (hash and row count match) but F1/F2/F3 show wrongful covered/drop dispositions.

Publication scope: commit: True, push: True, liveVerification: True, indexNow: True

## Preparation check

| Check | Result | Evidence |
|---|---|---|
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/run-2026-12-02-autocomplete/readiness.md) |

Approve this plan to start the listed content work?
