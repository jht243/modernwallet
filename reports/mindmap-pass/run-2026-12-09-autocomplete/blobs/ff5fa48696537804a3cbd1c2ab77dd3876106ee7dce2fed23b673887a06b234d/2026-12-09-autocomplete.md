---
mindmap_pass_date: 2026-12-09
source: "reports/mindmap-pass/run-2026-12-09-autocomplete/brief.txt"
interpreted_brief: "Unattended Google Autocomplete harvest for themodernwallet.com: 1,407 unfiltered completions from five seeds (paycheck, tax bracket, refinance, HSA, inflation calculators). The site already ships paycheck, salary, tax-bracket, inflation, mortgage-refinance and auto-refinance calculators, so most completions are served by existing hubs. The real gaps are an HSA calculator (none exists), a historical CPI inflation calculator (the existing tool is future-only and says it has no historical data), and bonus-withholding take-home pay. The paycheck hub also lacks the no-state-income-tax answer (Texas, Florida and similar) that about 33 completions ask for. All 1,407 completions are dispositioned by candidate ID."
status: ready-for-approval
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lens 1 direct intent. 'hsa calculator' est. 50-500/mo (autocomplete estimate, NOT measured; no SEMRUSH/DataForSEO key in this run); 174 completions: hsa tax savings calculator (2025, 2026), hsa contribution calculator, hsa growth/investment/interest calculator, hsa withdrawal tax calculator, hsa vs fsa calculator, hsa worth it calculator, irs hsa calculator. lookup: no HSA calculator on site; /guides/hsa-triple-tax-advantage (limits explainer), /compare/hsa-vs-fsa and /guides/average-hsa-balance-by-age answer different reader goals (read about limits, pick an account, see averages), none computes the reader's own tax saving or balance. | Create /hsa-calculator/ [calculator]: inputs coverage type, age 55+, contribution, tax bracket, state tax, FICA treatment, return and years give the 2026 contribution cap, first-year tax saving and projected balance, with a medical-spending-vs-invest comparison. | create new content | /hsa-calculator/ | calculator - inputs change the tax saving and balance | interactive tool | interactive tool | unread | DataForSEO unavailable (no DATAFORSEO_B64 in run env); SERP not read. Autocomplete only: 174 completions on the HSA seed, including question-prefix hits on accuracy, legitimacy and which-calculator-to-use. | How much will an HSA save me in taxes and grow to? [verb-only - no PAA (SERP unread); ac 174/174 hsa-calculator completions, dominant: tax savings, contribution, growth, withdrawal] | Figure: 2026 HSA cap is $4,400 self-only or $8,750 family (+$1,000 at 55+); the saving equals contribution x (marginal rate + FICA 7.65% when payroll-deducted + state rate), and the balance compounds tax-free for qualified medical use. | section 1: "Your HSA Tax Savings and Balance" | A1 |
| Lens 1 direct intent plus Lens 2. 'inflation calculator by year' est. 500-5,000/mo (autocomplete estimate, NOT measured); 134 completions: by year/month/date, since 2020/2000, past vs present, what was money worth, salary/wages vs inflation, cpi inflation calculator, why calculators start in 1913. lookup: /inflation-calculator/ exists but is future-only and states it has no historical price data; no page answers the past-to-present question. | Create /inflation-calculator/historical-inflation-calculator/ [calculator]: amount, start year and end year use annual-average CPI-U 1913-2025 to show the equivalent amount, cumulative and annualised inflation; plus a salary-vs-CPI check and an FAQ on why series start in 1913. | create new content | /inflation-calculator/historical-inflation-calculator/ | calculator - start and end year change the result | interactive tool | interactive tool | unread | DataForSEO unavailable (no key in run env); SERP not read. Autocomplete only; likely incumbents are BLS, Minneapolis Fed and US Inflation Calculator (data page fetched: Minneapolis Fed publishes annual-average CPI-U 1913-2026). | What was a dollar in one year worth in another year? [verb-only - no PAA (SERP unread); ac 134/134 inflation-calculator completions, dominant: by year, past vs present, since, salary] | Figure: equivalent amount = amount x (CPI of end year / CPI of start year); for example $100 in 2000 (CPI-U 172.2) equals $186.93 in 2025 (CPI-U 321.9), a 86.9% rise. | section 1: "What Your Dollars Are Worth in Another Year" | A2 |
| Lens 2 adjacent. 'paycheck calculator bonus' / 'with bonus' / 'tax rate calculator bonus' est. 500-5,000/mo (autocomplete estimate, NOT measured); 3 completions on the paycheck seed. lookup: /paycheck-calculator/ takes one gross figure and cannot show bonus withholding; /guides/bank-account-bonus-taxes is a different bonus; no bonus-withholding page. | Create /paycheck-calculator/bonus-paycheck-calculator/ [calculator]: gross bonus, regular pay, pay frequency and filing status show withholding by the 22% flat supplemental method (37% over $1M) versus the aggregate method, FICA, and the amount kept, plus why the final tax bill can differ. | create new content | /paycheck-calculator/bonus-paycheck-calculator/ | calculator - bonus size and method change the withholding | interactive tool | interactive tool | unread | DataForSEO unavailable (no key in run env); SERP not read. | How much of my bonus will I keep after tax? [verb-only - no PAA (SERP unread); ac 3/3 bonus completions on paycheck seed] | Figure: a bonus paid separately is withheld at a flat 22% federal rate (37% on supplemental wages above $1 million in a year) plus 6.2% Social Security and 1.45% Medicare, so a $5,000 bonus withholds $1,100 + $382.50 = $1,482.50 and nets about $3,517.50 before state tax. | section 1: "How Much of a Bonus You Keep" | A3 |
| Lens 2 adjacent. 33 'paycheck calculator' completions name Texas, Florida, Tennessee, Nevada, Washington, Dallas, Houston, Austin, Jacksonville, Seattle (est. 500-5,000/mo each, autocomplete, NOT measured). lookup: /paycheck-calculator/ (federal only) never says that in states without a wage income tax the federal result is the answer; no Texas/Florida mention in hub text. Tax Foundation: eight states levy no individual income tax; Washington taxes capital gains only. | Add an answer section to /paycheck-calculator/ for no-state-income-tax states (Texas, Florida, Tennessee, Nevada, Washington, Wyoming, South Dakota, Alaska, New Hampshire), with the 3-scenario top-half model, walk-away counterexample, state-payroll-program caveats and a Publisher's Take; add a FAQ; bump updated date. Additive only. | update existing body text | /paycheck-calculator/ | section + 3-scenario table in existing calculator page | text + comparison table | text + comparison table | unread | DataForSEO unavailable (no key in run env); SERP not read. | What is my take-home pay in Texas or Florida? [verb-only - no PAA (SERP unread); ac 33/310 paycheck completions name a no-income-tax state or its city] | Figure: in a state with no wage income tax the hub's federal take-home figure is the state-level answer too, so a $60,000 single filer keeps about $50,390 a year ($1,938.08 biweekly) in Texas or Florida, before any local payroll programs. | section 1: "Paycheck Calculator for States With No Income Tax" | A4 |

## Original request and acceptance

Turn the five autocomplete seed harvests into non-duplicate, evidence-backed additions: new pages only for real gaps, enrichment of existing calculators where they already serve the topic, every completion accounted for by candidate ID.

- **id:** REQ-1
**description:** Account for every completion in the five frozen CSVs (1,407 rows) by candidate ID and dedupe against existing pages.
**acceptance:** candidate-dispositions.csv lists all 1,407 candidate IDs with disposition new/enrich/covered/deferred/dropped and a target or reason; chart exclusions summarise the groups.
**actionIds:** - A1
- A2
- A3
- A4
- **id:** REQ-2
**description:** Create new pages only where no existing page serves the reader question (HSA calculator, historical inflation, bonus paycheck).
**acceptance:** Each new page ships a working calculator with sourced 2026/CPI constants and an answer in section 1.
**actionIds:** - A1
- A2
- A3
- **id:** REQ-3
**description:** Prefer enriching existing calculators over duplicates where they already serve the topic (paycheck hub for no-income-tax states).
**acceptance:** /paycheck-calculator/ gains the no-state-income-tax answer additively without changing title, H1 or slug.
**actionIds:** - A4

### Presentation — A1

**medium:** interactive tool
**placement:** Opening section, above the explanation
**reason:** The tax saving flips on bracket, payroll vs direct deposit and state; a static table cannot show a reader their own number.
**readerInputs:** - Coverage type (self-only/family)
- Age 55 or older
- Annual contribution
- Marginal federal bracket
- State income tax rate
- Payroll deduction (FICA saved) yes/no
- Expected return
- Years
**interaction:** **decision:** build
**reason:** Reader inputs change the answer, so a table cannot give their own number.
**animation:** **decision:** use
**reason:** Balance bars update as years and return change; reduced-motion shows static values.

### Presentation — A2

**medium:** interactive tool
**placement:** Opening section, above the explanation
**reason:** Any pair of years gives a different result; readers want their own start and end year, not a fixed table.
**readerInputs:** - Amount
- Start year
- End year
- Optional salary then and now
**interaction:** **decision:** build
**reason:** Two year selectors change the CPI ratio, so a static table cannot give the reader their pair.
**animation:** **decision:** use
**reason:** Equivalent-value bar and cumulative percent update as years change; reduced-motion shows static values.

### Presentation — A3

**medium:** interactive tool
**placement:** Opening section, above the explanation
**reason:** Bonus size and the withholding method change the check; readers want their own bonus figure.
**readerInputs:** - Bonus amount
- Regular annual pay
- Pay frequency
- Filing status
- Withholding method (flat or aggregate)
**interaction:** **decision:** build
**reason:** Bonus size and method flip the withholding, so a fixed example is not enough.
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence to animate

### Presentation — A4

**medium:** text + comparison table
**placement:** New section directly after the introduction, before the federal figures
**reason:** Finite cases (three salaries, nine states) are answered by a table; the existing calculator already supplies the reader input.
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** A finite table of three salaries across the nine no-income-tax states answers the question; the existing paycheck calculator already on the page takes any custom input, so no second tool is needed.
**animation:** **decision:** not-useful
**reason:** Static table answers the question faster than motion

## Emerging search patterns (clusters)

- HSA calculator family (tax savings, contribution cap, growth, withdrawal, worth-it, vs FSA): 174 completions; no tool on site -> A1 create /hsa-calculator/. Demand: autocomplete estimate 50-500/mo head (NOT measured).
- Historical inflation (by year, past vs present, since 2020, salary vs CPI, why 1913): 134 completions; existing /inflation-calculator/ is future-only -> A2 create /inflation-calculator/historical-inflation-calculator/. Demand: autocomplete estimate 500-5,000/mo (NOT measured).
- Bonus take-home (paycheck calculator bonus / with bonus): 3 completions; autocomplete estimate 500-5,000/mo (NOT measured) -> A3 create /paycheck-calculator/bonus-paycheck-calculator/.
- No-income-tax-state paychecks (Texas, Florida, Tennessee, Nevada, Washington and their cities): 33 completions -> A4 enrich /paycheck-calculator/.
- Deferred, not dropped: US state/local paycheck and tax-bracket calculators (178 completions) need a sourced multi-state withholding engine; cash-out/cash-in refinance calculator (12) needs a primary-source LTV rule (Fannie Mae, CFPB, Freddie Mac URLs returned 404 this run); overtime-premium paycheck math; DSCR refinance; housing/cost-of-living inflation series.

## Exclusions

- Covered by existing pages (407 completions): /paycheck-calculator/ + /salary-calculator/ (take-home, deductions, filing status, 401k, hourly/weekly conversions), /tax-bracket-calculator/ + /guides/2026-tax-brackets/ + /compare/marginal-vs-effective-tax-rate/, /mortgage/refinance-calculator/ + /auto-loan/refinance-calculator/ + /guides/should-you-refinance-student-loans/ + /mortgage/va-loan-calculator/, /inflation-calculator/ (future cost, real return), site hubs for generic loan/mortgage calculators.
- Dropped (449): non-US jurisdictions, currencies and banks (site is US-only), brand/lender/vendor navigational queries, spreadsheet/template intent, alphabet-sweep noise, news/opinion questions. Reasons per row in candidate-dispositions.csv.
- Deferred (195): see the last emerging-cluster line; each is a dependency gap, not a rejection.
- No TESTED labels or testing claims: modeled/calculated evidence only (site section G does not cover tax/financial services). No medical or clinical claims on the HSA page beyond IRS account rules; no individualized tax, medical or investment advice.

## New-page briefs

### A1 — /hsa-calculator/

**Identity**

**title:** HSA Calculator: 2026 Tax Savings and Growth
**pageType:** calculator hub
**format:** calculator - inputs change the tax saving and balance
**medium:** interactive tool

**Reader and answer**

**question:** How much will an HSA save me in taxes and grow to? [verb-only - no PAA (SERP unread); ac 174/174 hsa-calculator completions, dominant: tax savings, contribution, growth, withdrawal]
**answer:** Figure: 2026 HSA cap is $4,400 self-only or $8,750 family (+$1,000 at 55+); the saving equals contribution x (marginal rate + FICA 7.65% when payroll-deducted + state rate), and the balance compounds tax-free for qualified medical use.
**placement:** section 1: "Your HSA Tax Savings and Balance"

**Keyword evidence**

Primary 'hsa calculator' (autocomplete estimate 50-500/mo, source: estimate NOT measured, 2026-12-09, us). Supporting from the 174 completions: hsa tax savings calculator 2026, hsa contribution calculator, hsa growth calculator, hsa investment calculator, hsa withdrawal calculator, hsa worth it calculator, hsa vs fsa calculator. No SEMRUSH/DataForSEO key was available; no volume is invented. See volumes-estimate.json.

**SERP and questions**

SERP unread (no DataForSEO key). Autocomplete question sweep: what/which hsa calculator, is hsa calculator accurate/free/legit, is hsa worth it calculator. Opportunity: no site tool; limit: SERP competitors unknown, so winnability unlabeled.

**Why a new page**

Closest routes: /guides/hsa-triple-tax-advantage/ (2026 limits explainer; reader reads about limits), /compare/hsa-vs-fsa/ (choose an account), /guides/average-hsa-balance-by-age/ (benchmarks). None computes the reader's own tax saving or balance. coverage-lookup.txt shows topic matches only on these three; no commits name an HSA calculator (git log -i --grep=hsa checked). Net-new route is the calculator home; inbound links from the three guides.

**Planned outline**

- **heading:** Your HSA Tax Savings and Balance
**purpose:** Answer first: tool plus the 2026 cap and the saving formula with the $4,400/$8,750 figures
- **heading:** How the HSA Tax Saving Is Calculated
**purpose:** Federal bracket + FICA (if payroll) + state rate, with the 7.65% FICA rule stated and sourced
- **heading:** Three Scenarios: Spend, Invest, Mix
**purpose:** Top-half 180-240 word model, structured table and walk-away counterexample (skip when no HDHP coverage or when cash flow cannot absorb the contribution)
- **heading:** 2026 Limits and HDHP Rules
**purpose:** $4,400/$8,750, $1,000 catch-up at 55, HDHP minimum deductible $1,700/$3,400 and out-of-pocket max $8,500/$17,000 from IRS Pub 969
- **heading:** What the Calculator Leaves Out
**purpose:** State non-conformity (California, New Jersey), employer contributions, investing fees, penalties
- **heading:** HSA Calculator FAQs
**purpose:** Accuracy, worth-it, vs FSA, withdrawal tax; verbatim autocomplete questions

**Contribution and evidence**

Decision gap: readers cannot see their own saving or balance. Basis: calculated. Sources (retrieved 2026-12-09, saved verbatim): IRS Pub 969 https://www.irs.gov/publications/p969 (2026 limits). Formula and 3-scenario outputs saved as evidence/hsa-calculator/ script + JSON in WRITE. Counterexample: a reader without HDHP coverage cannot contribute; a reader in a state that taxes HSAs (CA, NJ) saves less. Strongest counterexample to a universal 'HSA always wins' claim is tested in section 3.

**Tables, tools or visuals**

Interactive island (build in Phase 3c, <=30 KB gz): inputs coverage, 55+, contribution (capped at limit), bracket, state rate, payroll yes/no, return, years; outputs first-year saving, balance, tax-free vs taxable comparison table; SVG balance chart from the same outputs; reduced-motion supported; answer readable without interaction.

**Testing and review**

Site _experience.md section G does not license tested claims for tax, financial or health-account services, so no TESTED label, byline, method section or schema. Evidence basis is calculated (reproducible formula run in an executable script with saved output), labelled 'our internal calculation' with inputs inspectable on the page. Author: ModernWallet Research Desk; publisher/reviewer identity per _experience.md; Publisher's Take registered via mindmap-tracks.py register-reviewer-note under canonical route and bare-slug alias. Review profile: STANDARD floor, HIGH for the tax and health-account claims (2 content audits max, release at first genuine PASS).

**Planned takeaway**

Planned takeaway: for readers with qualifying HDHP coverage who can pay medical bills from cash, max-funding via payroll is worth it because it stacks federal, FICA and usually state savings; skip or reduce it when coverage is not HSA-eligible, when cash flow cannot absorb the deductible, or in a state that taxes HSA contributions. Basis: our internal calculation. Changes if IRS limits change or the reader lacks HDHP coverage.

**Inbound internal links**

**required:** 3
**placements:** - **source:** /guides/hsa-triple-tax-advantage/
**target:** /hsa-calculator/
**section:** Calculators / next steps or FAQ
**anchor:** estimate your own HSA tax savings
**purpose:** Readers who learned the limits can compute their saving
**inspection:** **path:** src/data/guides.ts
**sha256:** 2e4315bf29d23f1e086da3f73459fbfc951b2fb2c189891d7eb61b251df235a2
- **source:** /compare/hsa-vs-fsa/
**target:** /hsa-calculator/
**section:** Closing section
**anchor:** HSA calculator
**purpose:** Readers choosing HSA can size it
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 58629fddf5510fc72dbe72cd8da38eaad314c634d814ceeb2aed2388eca4b71b
- **source:** /guides/average-hsa-balance-by-age/
**target:** /hsa-calculator/
**section:** Closing / related tools
**anchor:** project your own HSA balance
**purpose:** Compare benchmark to own projection
**inspection:** **path:** src/data/guides.ts
**sha256:** 2e4315bf29d23f1e086da3f73459fbfc951b2fb2c189891d7eb61b251df235a2

**Outbound internal links**

**placements:** - **source:** /hsa-calculator/
**target:** /compare/hsa-vs-fsa/
**section:** FAQ: vs FSA
**anchor:** HSA vs FSA
**purpose:** Reader deciding between accounts
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 58629fddf5510fc72dbe72cd8da38eaad314c634d814ceeb2aed2388eca4b71b
- **source:** /hsa-calculator/
**target:** /guides/hsa-triple-tax-advantage/
**section:** How the saving is calculated
**anchor:** HSA triple tax advantage
**purpose:** Background on the three tax breaks
**inspection:** **path:** src/data/guides.ts
**sha256:** 2e4315bf29d23f1e086da3f73459fbfc951b2fb2c189891d7eb61b251df235a2
- **source:** /hsa-calculator/
**target:** /tax-bracket-calculator/
**section:** Inputs: marginal bracket
**anchor:** find your 2026 tax bracket
**purpose:** Reader needs their bracket to use the tool
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a

**Technical and measurement scope**

Reuse the hub/spoke pipeline (src/data/spokes*.ts entry or calculators.ts hub per route type, island registered in src/components/islands.ts and src/data/registry.ts LIVE_IDS where needed), canonical self-referential, sitemap entry with today's lastmod, IndexNow after live 200. Measurement: growth.json in reports/content-evidence.jsonl, GSC baseline 'not-yet-published' (new route), 28/56-day windows; no uplift claimed.

### A2 — /inflation-calculator/historical-inflation-calculator/

**Identity**

**title:** Historical Inflation Calculator: CPI by Year, 1913-2025
**pageType:** calculator spoke
**format:** calculator - start and end year change the result
**medium:** interactive tool

**Reader and answer**

**question:** What was a dollar in one year worth in another year? [verb-only - no PAA (SERP unread); ac 134/134 inflation-calculator completions, dominant: by year, past vs present, since, salary]
**answer:** Figure: equivalent amount = amount x (CPI of end year / CPI of start year); for example $100 in 2000 (CPI-U 172.2) equals $186.93 in 2025 (CPI-U 321.9), a 86.9% rise.
**placement:** section 1: "What Your Dollars Are Worth in Another Year"

**Keyword evidence**

Primary 'inflation calculator by year' (autocomplete estimate 500-5,000/mo, source: estimate NOT measured, 2026-12-09, us). Supporting: inflation calculator since 2020, past vs present, what was money worth, cpi inflation calculator, inflation calculator salary/wages, why do inflation calculators start in 1913. No paid-provider key available; no volume invented.

**SERP and questions**

SERP unread (no DataForSEO key). Autocomplete questions: how is inflation calculated, are inflation calculators accurate, why do calculators start at 1913. Opportunity: existing site tool is future-only. Limit: BLS, Minneapolis Fed and others likely rank; winnability unlabeled.

**Why a new page**

Closest route /inflation-calculator/ (future cost at a chosen rate; its own text says it has no historical price data) and /guides/build-wealth-during-high-inflation/ (strategy). Different reader goal: past-to-present equivalence. coverage-lookup.txt: no existing home for the candidate; git log shows no commit on historical CPI. Net-new spoke under the existing inflation hub.

**Planned outline**

- **heading:** What Your Dollars Are Worth in Another Year
**purpose:** Answer first: tool plus the worked $100 in 2000 = $186.93 in 2025 example
- **heading:** How the CPI Formula Works
**purpose:** Amount x end-year CPI / start-year CPI with annual-average CPI-U and a 3-scenario model (1980, 2000, 2020 start years) with table and walk-away counterexample (annual averages are not monthly; do not use for contracts)
- **heading:** Salary vs Inflation Check
**purpose:** Did a raise keep up: compare salary then and now with CPI
- **heading:** Why Calculators Start in 1913
**purpose:** BLS national CPI estimated back to 1913; earlier data is a different, less compatible series
- **heading:** Limits of an All-Items CPI-U Calculator
**purpose:** Personal inflation differs by basket; not housing-specific
- **heading:** Historical Inflation FAQs
**purpose:** Accuracy, since 2020, by month, how inflation is calculated

**Contribution and evidence**

Decision gap: readers cannot convert past dollars. Basis: calculated from annual-average CPI-U. Source: Minneapolis Fed 'Consumer Price Index, 1913-' https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913- (retrieved 2026-12-09 UTC, saved verbatim; reproduces BLS annual-average CPI-U 1913-2025 with the 2026 value an estimate; BLS site itself returned 403 to the fetcher, so BLS is cited via this reproduction and the writer must verify a sample of years against BLS). Counterexample: month-specific questions and non-US currencies are out of scope; 2026 estimate excluded from the data table.

**Tables, tools or visuals**

Interactive island with embedded annual CPI-U table 1913-2025 (data file fetched by relative URL or inline <=15 KB): amount, start year, end year, optional salary then/now; outputs equivalent amount, cumulative %, annualised %, salary real change; SVG line of CPI index; reduced-motion supported.

**Testing and review**

Site _experience.md section G does not license tested claims for tax, financial or health-account services, so no TESTED label, byline, method section or schema. Evidence basis is calculated (reproducible formula run in an executable script with saved output), labelled 'our internal calculation' with inputs inspectable on the page. Author: ModernWallet Research Desk; publisher/reviewer identity per _experience.md; Publisher's Take registered via mindmap-tracks.py register-reviewer-note under canonical route and bare-slug alias. Review profile: STANDARD floor, HIGH for the tax and health-account claims (2 content audits max, release at first genuine PASS).

**Planned takeaway**

Planned takeaway: to compare past and present money, multiply by the CPI ratio of the two years; the result describes the average urban consumer basket, so use it for rough purchasing-power comparisons and not for contracts, taxes or a specific item. Basis: our internal calculation on published CPI-U data. Changes if BLS revises a year or you need a specific category.

**Inbound internal links**

**required:** 3
**placements:** - **source:** /inflation-calculator/
**target:** /inflation-calculator/historical-inflation-calculator/
**section:** Intro / howItWorks: no historical data
**anchor:** historical inflation calculator
**purpose:** Hub says it has no history; sends readers to past-year tool
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a
- **source:** /salary-calculator/
**target:** /inflation-calculator/historical-inflation-calculator/
**section:** Related tools
**anchor:** check a raise against inflation
**purpose:** Readers comparing pay across years
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a
- **source:** /guides/build-wealth-during-high-inflation/
**target:** /inflation-calculator/historical-inflation-calculator/
**section:** Opening or tools section
**anchor:** what past dollars are worth today
**purpose:** Readers asking how bad inflation was
**inspection:** **path:** src/data/guides.ts
**sha256:** 2e4315bf29d23f1e086da3f73459fbfc951b2fb2c189891d7eb61b251df235a2

**Outbound internal links**

**placements:** - **source:** /inflation-calculator/historical-inflation-calculator/
**target:** /inflation-calculator/
**section:** Future-cost note
**anchor:** future inflation calculator
**purpose:** Reader wanting forward projection
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a
- **source:** /inflation-calculator/historical-inflation-calculator/
**target:** /salary-calculator/
**section:** Salary vs inflation section
**anchor:** salary calculator
**purpose:** Convert pay periods before comparing
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a
- **source:** /inflation-calculator/historical-inflation-calculator/
**target:** /social-security-cola-calculator/
**section:** FAQ: benefits and inflation
**anchor:** Social Security COLA calculator
**purpose:** Retirees tracking inflation adjustments
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a

**Technical and measurement scope**

Reuse the hub/spoke pipeline (src/data/spokes*.ts entry or calculators.ts hub per route type, island registered in src/components/islands.ts and src/data/registry.ts LIVE_IDS where needed), canonical self-referential, sitemap entry with today's lastmod, IndexNow after live 200. Measurement: growth.json in reports/content-evidence.jsonl, GSC baseline 'not-yet-published' (new route), 28/56-day windows; no uplift claimed.

### A3 — /paycheck-calculator/bonus-paycheck-calculator/

**Identity**

**title:** Bonus Paycheck Calculator: 2026 Take-Home After Tax
**pageType:** calculator spoke
**format:** calculator - bonus size and method change the withholding
**medium:** interactive tool

**Reader and answer**

**question:** How much of my bonus will I keep after tax? [verb-only - no PAA (SERP unread); ac 3/3 bonus completions on paycheck seed]
**answer:** Figure: a bonus paid separately is withheld at a flat 22% federal rate (37% on supplemental wages above $1 million in a year) plus 6.2% Social Security and 1.45% Medicare, so a $5,000 bonus withholds $1,100 + $382.50 = $1,482.50 and nets about $3,517.50 before state tax.
**placement:** section 1: "How Much of a Bonus You Keep"

**Keyword evidence**

Primary 'bonus paycheck calculator' (autocomplete estimate 500-5,000/mo, source: estimate NOT measured, 2026-12-09, us). Supporting: paycheck calculator bonus, paycheck calculator with bonus, tax rate calculator bonus. No paid key; no volume invented.

**SERP and questions**

SERP unread (no DataForSEO key). Autocomplete shows only 3 bonus completions on the paycheck seed, so demand is inferred from the exact-match band; labelled as such.

**Why a new page**

Closest route /paycheck-calculator/ (one gross figure, no bonus method) and /guides/how-to-stop-living-paycheck-to-paycheck/ (unrelated). /guides/bank-account-bonus-taxes/ covers bank sign-up bonuses, a different reader goal. coverage-lookup.txt: no home. No commit names a bonus withholding page. Net-new spoke under the paycheck hub.

**Planned outline**

- **heading:** How Much of a Bonus You Keep
**purpose:** Answer first: tool plus the $5,000 bonus = $1,482.50 withheld example
- **heading:** Flat 22% vs Aggregate Withholding
**purpose:** Explain the two IRS methods and the 37% over $1 million rule; 3-scenario model (small, mid, large bonus) with table and walk-away counterexample (the flat rate is withholding, not final tax; a lower-bracket earner is over-withheld)
- **heading:** Why Your Final Tax Bill Can Differ
**purpose:** Withholding vs liability; refund at filing
- **heading:** Payroll Taxes on a Bonus
**purpose:** 6.2% Social Security up to wage base, 1.45% Medicare, 0.9% above $200,000
- **heading:** What the Bonus Calculator Leaves Out
**purpose:** State tax, 401(k) deferral of bonus, local taxes
- **heading:** Bonus Paycheck FAQs
**purpose:** Is a bonus taxed more, how to reduce withholding, W-4 effect

**Contribution and evidence**

Decision gap: readers cannot see the net of a bonus. Basis: calculated. Source: IRS Publication 15 (2026) section 7, withholding on supplemental wages at 22% (37% over $1 million) https://www.irs.gov/publications/p15 (retrieved 2026-12-09 UTC, saved verbatim; TC 751 page saved too). Payroll rates reuse src/lib/paycheck.ts constants (2026, Rev. Proc. 2025-32, IRS Topic 751). Counterexample in section 2.

**Tables, tools or visuals**

Interactive island reusing src/lib/paycheck.ts: inputs bonus, regular annual pay, frequency, filing status, method; outputs withholding by each method, FICA, net bonus, estimated final-tax difference; comparison table; static answer readable without interaction.

**Testing and review**

Site _experience.md section G does not license tested claims for tax, financial or health-account services, so no TESTED label, byline, method section or schema. Evidence basis is calculated (reproducible formula run in an executable script with saved output), labelled 'our internal calculation' with inputs inspectable on the page. Author: ModernWallet Research Desk; publisher/reviewer identity per _experience.md; Publisher's Take registered via mindmap-tracks.py register-reviewer-note under canonical route and bare-slug alias. Review profile: STANDARD floor, HIGH for the tax and health-account claims (2 content audits max, release at first genuine PASS).

**Planned takeaway**

Planned takeaway: most employers withhold 22% flat on a separately paid bonus, so a $5,000 bonus nets about $3,517.50 before state tax; if your marginal bracket is under 22% you will likely get part back at filing, and if it is higher you may owe more. Basis: our internal calculation on IRS Pub 15. Changes with the employer's chosen method or bonus above $1 million.

**Inbound internal links**

**required:** 3
**placements:** - **source:** /paycheck-calculator/
**target:** /paycheck-calculator/bonus-paycheck-calculator/
**section:** Intro / What this leaves out
**anchor:** bonus paycheck calculator
**purpose:** Hub lacks bonus withholding
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a
- **source:** /tax-bracket-calculator/
**target:** /paycheck-calculator/bonus-paycheck-calculator/
**section:** FAQ: withholding vs bracket
**anchor:** see how a bonus is withheld
**purpose:** Readers confusing bracket with withholding
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a
- **source:** /guides/w-4-withholding-allowances/
**target:** /paycheck-calculator/bonus-paycheck-calculator/
**section:** Related tools
**anchor:** bonus withholding calculator
**purpose:** W-4 readers asking about bonus checks
**inspection:** **path:** src/data/guides.ts
**sha256:** 2e4315bf29d23f1e086da3f73459fbfc951b2fb2c189891d7eb61b251df235a2

**Outbound internal links**

**placements:** - **source:** /paycheck-calculator/bonus-paycheck-calculator/
**target:** /paycheck-calculator/
**section:** Intro
**anchor:** paycheck calculator
**purpose:** Regular take-home
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a
- **source:** /paycheck-calculator/bonus-paycheck-calculator/
**target:** /tax-bracket-calculator/
**section:** Final tax bill section
**anchor:** tax bracket calculator
**purpose:** Reader finding their marginal bracket
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a
- **source:** /paycheck-calculator/bonus-paycheck-calculator/
**target:** /guides/w-4-withholding-allowances/
**section:** FAQ: reduce withholding
**anchor:** W-4 withholding guide
**purpose:** How to change withholding
**inspection:** **path:** src/data/guides.ts
**sha256:** 2e4315bf29d23f1e086da3f73459fbfc951b2fb2c189891d7eb61b251df235a2

**Technical and measurement scope**

Reuse the hub/spoke pipeline (src/data/spokes*.ts entry or calculators.ts hub per route type, island registered in src/components/islands.ts and src/data/registry.ts LIVE_IDS where needed), canonical self-referential, sitemap entry with today's lastmod, IndexNow after live 200. Measurement: growth.json in reports/content-evidence.jsonl, GSC baseline 'not-yet-published' (new route), 28/56-day windows; no uplift claimed.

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

- F1 (substantive): Either fetch and save the WA Employment Security/WA Cares and Alaska DOLWD pages before WRITE and cite them, or narrow the section-1 answer and table to states with no wage income tax AND state in the caveat that Washington and Alaska have separate payroll deductions not modeled; no WA/AK premium figures without a saved source. Keep 'before local payroll programs' wording in the top answer and takeaway.
- F2 (substantive): Save a primary or Tax Foundation/state agency source for state HSA conformity before WRITE, or drop the named states and tell readers to enter 0% state rate if their state does not follow federal HSA treatment, with an unsourced-state caveat. Also disclose that FICA saving applies only to payroll (Section 125) contributions, not self-funded deposits, and that Pub 969 saved is the 2025 edition with the 2026 limits in its tip.
- F3 (substantive): Writer must disclose that 2025 is an 11-month average (October 2025 not published) and cite Minneapolis Fed plus FRED as the retrieval path; verify 5+ years across the table (1913, 1950, 1980, 2000, 2020) against FRED and save the output in evidence; exclude 2026.
- F4 (substantive): MAIN runs scripts/lib/serp.py batch for the four heads (hsa calculator, inflation calculator by year, bonus paycheck calculator, paycheck calculator texas) with the prompt-supplied DataForSEO key inline, saves output to research/, and gives WRITE the real PAA as FAQ spec; if still unreadable keep labels honest. Do not state volumes as measured.
- F7 (advisory): No action required this run; note military pay as a future candidate.

Publication scope: commit: True, push: True, liveVerification: True, indexNow: True

## Preparation check

| Check | Result | Evidence |
|---|---|---|
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/run-2026-12-09-autocomplete/readiness.md) |

Approve this plan to start the listed content work?
