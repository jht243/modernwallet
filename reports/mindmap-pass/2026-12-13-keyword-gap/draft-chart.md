---
mindmap_pass_date: 2026-12-13
source: "reports/mindmap-pass/2026-12-13-keyword-gap/brief.md"
interpreted_brief: "Weekly competitor keyword-gap pull (9 competitors): 400 intent clusters / 461 keywords, volumes already measured. Every cluster was dispositioned once against existing coverage; the calculator-led gaps with no existing home become two new calculator builds (a fuel cost calculator and a state-aware mortgage calculator family); the rest are already covered, brand-navigational, volatile-rate, insurance/credit-card product, or deferred for lack of verified 2026 state tax sources. Update and add only; no rates invented."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Adjacent-demand cluster #160 'petrol expense calculator' (22,200/mo, KD 58, 1 competitor, tier adjacent); lookup: no match (no fuel-cost page in repo, sitemap or past charts). Budget and mileage calculators exist but none prices a month of fuel. | Create /budget/fuel-cost-calculator [interactive tool]: distance, fuel economy and price per gallon in, cost per trip, month and year out; built in Phase 3c. | create new content | /budget/fuel-cost-calculator | calculator - searchers want a personal estimate from their own miles, mpg and price | interactive tool | interactive tool | winnable (AI Overview) | Page one is small calculator sites (bizntools, supercalx, nyxbo, calcforcars); no major platform or forum; AI Overview present with no cited domains. | How do I calculate my monthly fuel expense? [PAA 6/6 on-topic: how to calculate trip/monthly fuel cost, MPG; ac not run] | Monthly fuel cost = (miles per month / miles per gallon) x price per gallon; shape: figure with a worked example. | section 1: "Monthly Fuel Cost Formula and Worked Example" | A1 |
| Direct-intent calculator clusters 'mortgage calculator <state>' across 19 states (22 clusters, about 85,000 combined monthly searches in the brief, KD 17-79; Texas 9,900, Florida 12,100, California 6,600, Ohio 6,600). lookup: /mortgage and /mortgage/piti-calculator serve the generic intent but no page carries a state property-tax default; /guides/property-tax-by-state-mortgage-payment lists rates without a calculator. | Create /mortgage/mortgage-calculator-by-state [calculator] with stateVariants for 19 states (/mortgage/mortgage-calculator-by-state/<state>/): PITI payment with the state effective property-tax rate preset from the Tax Foundation 2024 ACS table; insurance, PMI and HOA are reader-entered; built in Phase 3c reusing the existing PITI engine. | create new content | /mortgage/mortgage-calculator-by-state | calculator - searchers want a personal estimate from their own miles, mpg and price | interactive tool | interactive tool | winnable (AI Overview, major-platform mix) | For 'mortgage calculator texas' page one is Bankrate, SoFi, Yahoo Finance, NYT plus local lenders; AI Overview present; no forum. Contested by brands, winnable on state-specific sourced defaults. | What would my monthly mortgage payment be in Texas, including property tax? [verb-only - PAA empty for head; ac not run; SERP read shows state-specific calculator intent] | Monthly payment = principal and interest + (home price x state effective tax rate / 12) + insurance you enter; shape: figure with the state rate shown. | section 1: "Monthly Mortgage Payment in <State>: Principal, Interest and Property Tax" | A2 |

## Original request and acceptance

Turn the competitor keyword gap into traffic-led additions: build calculators where a gap keyword is best served by one, update-and-add only, dedup against existing routes, YMYL-safe with official sources.

- **id:** REQ-1
**description:** Evaluate every one of the 400 clusters once and carry all 461 keywords (primary plus supporting variants); nothing capped or dropped.
**acceptance:** research/cluster-dispositions.json has 400 rows with disposition, home and reason; variants preserved; approved action rows carry their member keywords.
**actionIds:** - A1
- A2
- **id:** REQ-2
**description:** Where a gap keyword is best served by a calculator and has no existing home, propose a calculator build.
**acceptance:** A1 and A2 ship as working client-side calculators on new routes; existing-home clusters are dispositioned not duplicated.
**actionIds:** - A1
- A2
- **id:** REQ-3
**description:** YMYL safety: no invented rates, limits or thresholds; official sources; no individualized advice.
**acceptance:** A2 state rates come only from the saved Tax Foundation 2024 ACS table; insurance is reader-entered; A1 uses reader-entered price and mpg; state income tax set is deferred, not guessed.
**actionIds:** - A1
- A2

### Presentation — A1

**medium:** interactive tool
**placement:** Tool at top, formula and worked example directly beneath
**reason:** Result changes with each reader's miles, mpg and price
**readerInputs:** - Miles per week or month
- miles per gallon
- price per gallon
- trips per month
**interaction:** **decision:** build
**reason:** Three reader inputs change the answer and no static table covers every car and commute.
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no changing sequence to explain.

### Presentation — A2

**medium:** interactive tool
**placement:** Tool at top, state tax default and sources directly beneath
**reason:** Home price, down payment, rate and term change the answer; the state sets the tax default
**readerInputs:** - Home price
- down payment
- interest rate
- loan term
- annual insurance
- state
**interaction:** **decision:** reuse
**reason:** Reuses the existing PITI mortgage engine and island with a state tax preset.
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no changing sequence to explain.

## Emerging search patterns (clusters)

- Fuel cost calculator: petrol expense calculator (22,200; KD 58) - coverage none - create /budget/fuel-cost-calculator (A1)
- State mortgage calculators: mortgage calculator florida (12,100), texas (9,900), california/ohio (6,600 each), nj/ny (4,400), plus 13 more states - coverage partial (generic /mortgage and PITI exist, no state default) - create /mortgage/mortgage-calculator-by-state (A2)
- State income tax / salary / paycheck by state (28 clusters, e.g. salary calculator arkansas 33,100) - deferred: official 2026 state schedules not verifiable this run
- Competitor-branded calculator queries (93 clusters) - brand navigational; generic intent served by existing calculators

## Exclusions

- Dispositions for all 400 clusters: research/cluster-dispositions.json (A1 1, A2 22, covered 156, covered-brand-navigational 93, exclude 50, no-addition 30, deferred-state-data 28, exclude-volatile-rates 20).
- No-addition: annual/yearly/gross income and salary clusters - /salary-calculator already converts to annual and every pay period with worked sections; daily compound interest - /investing/compound-interest-calculator has a compounding-frequency control and daily-compounding copy; mortgage with taxes, insurance or escrow, extra payments, payoff, amortization - /mortgage/piti-calculator and existing spokes already answer (CFPB escrow source saved).
- Deferred, not dropped: state income tax calculators (CA, NY, NJ, FL, TX, IL, MI, WA, NYC) until official 2026 state sources are captured; live rates (mortgage, HELOC, HYSA) need a licensed feed; insurance and credit-card head terms need quote feeds and carry no calculator fit; celebrity net worth is off mission.
- Existing pages untouched: update-and-add only; no existing route regenerated or deleted.

## New-page briefs

### A1 — /budget/fuel-cost-calculator

**Identity**

**title:** Fuel Cost Calculator: Monthly and Yearly Gas Expense
**pageType:** calculator
**format:** calculator
**medium:** interactive tool

**Reader and answer**

**question:** How do I calculate my monthly fuel expense? [PAA 6/6 on-topic: how to calculate trip/monthly fuel cost, MPG; ac not run]
**answer:** Monthly fuel cost = (miles per month / miles per gallon) x price per gallon; shape: figure with a worked example.
**placement:** section 1: "Monthly Fuel Cost Formula and Worked Example"

**Keyword evidence**

Primary 'petrol expense calculator' 22,200/mo, KD 58, 1 competitor, source brief SEMRUSH gap engine 2026-12-13; supporting terms to carry in copy: gas expense calculator, fuel cost calculator, monthly fuel expense (no volume claimed for these; not in brief).

**SERP and questions**

SERP read 2026-12-13 (DataForSEO): winnable, small calculator sites, AI Overview present; PAA: How to work out MPG; Can Google Maps calculate fuel cost; How to calculate trip fuel cost; How many times will I fill my tank; How to calculate monthly fuel expense. Opportunity: a clean calculator with worked example and budget link; limit: AI Overview may absorb the formula.

**Why a new page**

No existing home (coverage-lookup: none in repo, sitemap or past charts). /mileage-reimbursement-calculator prices IRS reimbursement, not the driver's own fuel spend; /budget hub has no fuel line tool. No prior commits touch the topic.

**Planned outline**

- **heading:** Monthly Fuel Cost Formula and Worked Example
**purpose:** Answer first: miles / mpg x price, with a worked month at stated inputs.
- **heading:** Fuel Cost Calculator
**purpose:** Tool: distance, mpg, price per gallon, trips per month; trip, month and year totals.
- **heading:** Three Commutes Compared
**purpose:** Modeled table of three scenarios (short, average, long commute) at stated mpg and price, plus when the answer flips.
- **heading:** What Raises Your Real Fuel Bill
**purpose:** Driving conditions, tire pressure, price variation; link to fueleconomy-style guidance only if sourced.
- **heading:** FAQs
**purpose:** The remaining on-topic PAA questions verbatim.

**Contribution and evidence**

Basis: calculated. Formula miles/mpg x price is arithmetic on reader inputs; example numbers computed in the Phase 3 evidence packet via executable script. EIA gasoline page saved as context only, no price is asserted as current; the tool asks the reader for their local price. Walk-away counterexample: for EVs or hybrids with charging, skip this tool.

**Tables, tools or visuals**

Reader inputs: miles (per week or month), miles per gallon, price per gallon. Outputs: cost per trip, per month, per year, cost per mile. Defaults are clearly labeled examples, not market claims. Mobile-first layout, reduced-motion not applicable.

**Testing and review**

Experience section G licenses product tests only; this is a calculator, so evidence basis is calculated/modeled, no TESTED label, title or byline. No medical or legal claims; not individualized advice; disclaimer at the bottom. Review profile STANDARD (financial figures).

**Planned takeaway**

If your monthly miles and mpg are known, fuel cost is miles divided by mpg times your local price; for a long commute at low mpg the annual figure can exceed other budget lines, and for EVs this tool does not apply.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /budget
**target:** /budget/fuel-cost-calculator
**section:** hub howItWorks
**anchor:** fuel cost calculator
**purpose:** Reader budgeting variable costs finds the fuel tool
**inspection:** **path:** reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md
**sha256:** 525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6
- **source:** /guides/how-to-make-a-budget
**target:** /budget/fuel-cost-calculator
**section:** Which Calculator Fits the Way You Make a Budget
**anchor:** monthly fuel cost calculator
**purpose:** Variable-cost line in a budget
**inspection:** **path:** reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md
**sha256:** 525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6

**Outbound internal links**

**placements:** - **source:** /budget/fuel-cost-calculator
**target:** /mileage-reimbursement-calculator
**section:** What Raises Your Real Fuel Bill
**anchor:** mileage reimbursement calculator
**purpose:** Work drivers compare fuel spend to reimbursement
**inspection:** **path:** reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md
**sha256:** 525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6
- **source:** /budget/fuel-cost-calculator
**target:** /guides/how-to-make-a-budget
**section:** FAQs
**anchor:** how to make a budget
**purpose:** Next step after the number
**inspection:** **path:** reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md
**sha256:** 525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6

**Technical and measurement scope**

New spoke under budget hub (src/data/spokes-budget.ts) with new island registered in components/islands and registry; canonical self-referential; sitemap lastmod today; Publisher's Take registered via mindmap-tracks.py; baseline GSC not-yet-published, age-matched comparator at day 28/56.

### A2 — /mortgage/mortgage-calculator-by-state

**Identity**

**title:** Mortgage Calculator by State: Payment With Property Tax
**pageType:** calculator
**format:** calculator
**medium:** interactive tool

**Reader and answer**

**question:** What would my monthly mortgage payment be in Texas, including property tax? [verb-only - PAA empty for head; ac not run; SERP read shows state-specific calculator intent]
**answer:** Monthly payment = principal and interest + (home price x state effective tax rate / 12) + insurance you enter; shape: figure with the state rate shown.
**placement:** section 1: "Monthly Mortgage Payment in <State>: Principal, Interest and Property Tax"

**Keyword evidence**

Primary state clusters from brief (SEMRUSH gap engine 2026-12-13): mortgage calculator florida 12,100 KD 59; texas 9,900 KD 40; california 6,600 KD 74; ohio 6,600 KD 45; nj 4,400 KD 61; ny 4,400 KD 76; arizona/az 3,600 KD 24; pennsylvania/pa 3,600 KD 57; north carolina/nc 3,600 KD 63; indiana 3,600 KD 72; colorado 3,600 KD 17; illinois 2,900 KD 50; mn 2,900 KD 53; oregon 2,900 KD 23; wi 2,400 KD 18 and wisconsin 1,900 KD 27; ma 1,900 KD 68; arkansas 1,600 KD 30; ky 1,600 KD 50; ct 1,600 KD 79; mortgage payment calculator texas 1,900 KD 68; mortgage payment calculator mn 1,600 KD 56. Each state page carries its state cluster keywords and abbreviation variants as supporting keywords.

**SERP and questions**

SERP read 'mortgage calculator texas' 2026-12-13: winnable, Bankrate/SoFi/Yahoo/NYT plus local lenders, AI Overview present, no PAA returned. Opportunity: state tax default with a cited source; limit: brand-dominated page one.

**Why a new page**

Closest routes: /mortgage hub (generic P&I), /mortgage/piti-calculator (taxes entered by hand), /guides/property-tax-by-state-mortgage-payment (rates, no tool), /property-tax-calculator. None carries a state default or targets the state queries; checked via coverage-lookup, no prior commits for state mortgage pages.

**Planned outline**

- **heading:** Monthly Mortgage Payment in <State>: Principal, Interest and Property Tax
**purpose:** Answer first with a worked payment at stated price, rate, term and the state tax rate.
- **heading:** Mortgage Calculator for <State>
**purpose:** Tool with state tax default, editable by county rate.
- **heading:** Three Price Points Modeled
**purpose:** Table of three home prices showing tax and total at the state rate; flip when county rate differs.
- **heading:** What the State Average Leaves Out
**purpose:** County variation, insurance, PMI, HOA; CFPB escrow explanation.
- **heading:** FAQs
**purpose:** Escrow, tax estimate, insurance entry.

**Contribution and evidence**

Basis: calculated with reported inputs. State effective property tax rate from Tax Foundation Table 2 (2024 ACS owner-occupied value), saved verbatim; the same figures already power /guides/property-tax-by-state-mortgage-payment. Escrow definition from CFPB (saved). Insurance and PMI are reader-entered, never defaulted from invented market data. Counterexample: when the county rate differs materially from the state average, use the county rate.

**Tables, tools or visuals**

Inputs: home price, down payment, rate, term, state (fixed per page), annual insurance, optional county tax rate override. Output: P&I, tax, insurance, total monthly. Reuses PITI island; state rates table sourced as above for all 19 states: Ohio, Texas, Florida, Colorado, California, Arizona, Wisconsin, Oregon, New, Jersey, Pennsylvania, New, York, Illinois, North, Carolina, Minnesota, Arkansas, Indiana, Kentucky, Massachusetts, Connecticut.

**Testing and review**

Experience section G licenses product tests only; this is a calculator, so evidence basis is calculated/modeled, no TESTED label, title or byline. No medical or legal claims; not individualized advice; disclaimer at the bottom. Review profile STANDARD (financial figures).

**Planned takeaway**

A state's average effective tax rate is a starting default; your county bill and insurance quote decide the real payment, so replace both with your own numbers before relying on the total.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /mortgage/piti-calculator
**target:** /mortgage/mortgage-calculator-by-state
**section:** howItWorks (property taxes paragraph)
**anchor:** mortgage calculator by state
**purpose:** Reader needing a state tax default
**inspection:** **path:** reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md
**sha256:** 525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6
- **source:** /guides/property-tax-by-state-mortgage-payment
**target:** /mortgage/mortgage-calculator-by-state
**section:** What Else Goes Into Escrow
**anchor:** state mortgage calculator
**purpose:** Move from state table to a payment tool
**inspection:** **path:** reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md
**sha256:** 525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6

**Outbound internal links**

**placements:** - **source:** /mortgage/mortgage-calculator-by-state
**target:** /mortgage/affordability-calculator
**section:** What the State Average Leaves Out
**anchor:** mortgage affordability calculator
**purpose:** Next decision after payment
**inspection:** **path:** reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md
**sha256:** 525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6
- **source:** /mortgage/mortgage-calculator-by-state
**target:** /property-tax-calculator
**section:** What the State Average Leaves Out
**anchor:** property tax calculator
**purpose:** County-level estimate
**inspection:** **path:** reports/mindmap-pass/2026-12-13-keyword-gap/research/link-inspections.md
**sha256:** 525af6342819bef5148f9e34ed7570f0d022d8a012d881842c72518352141bc6

**Technical and measurement scope**

New spoke under mortgage hub with stateVariants (19 slugs) and state overrides carrying only sourced rates; self-referential canonicals; sitemap lastmod today for hub and 19 state routes; Publisher's Take registered; baseline GSC not-yet-published with age-matched comparator.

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

Publication scope: commit: True, push: True, liveVerification: True, indexNow: True

## Preparation check

| Check | Result | Evidence |
|---|---|---|
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-13-keyword-gap/readiness.md) |

Approve this plan to start the listed content work?
