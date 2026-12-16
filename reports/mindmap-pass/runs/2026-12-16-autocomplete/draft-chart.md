---
mindmap_pass_date: 2026-12-16
source: "reports/keyword-pass/2026-12-16.autocomplete.brief.txt"
interpreted_brief: "The caller froze 1,177 live Google Autocomplete completions from four seeds (apy calculator, mortgage payoff calculator, salary calculator, student loan calculator) and asked for a bounded set of traffic-led additions. Calculators are the site's core, so existing calculators are enriched rather than duplicated and only genuine gaps become new pages. Every completion is accounted for by candidate ID (new, enrich, covered, deferred, dropped), inclusion-first, with zero measured volume not a veto. Input modality: text brief of autocomplete rows."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lens 1 direct intent. 'student loan calculator' 27,100/mo KD 82, 'student loan repayment calculator' 12,100 KD 81, 'student loan payoff calculator' 4,400 KD 19 (SEMRUSH, 2026-12-16); 129 US payment/payoff/extra-payment/amortization/interest intake rows are grouped here. lookup: no student-loan calculator on site; /guides/student-loan-standard-repayment-plan, /guides/how-to-calculate-your-monthly-student-loan-payment and /guides/student-loan-borrowing-limits explain rules but none computes the reader's own payment, total interest or payoff date; /student-loan-wage-garnishment-calculator is a garnishment-specific tool. | Create /student-loan-calculator/ [calculator]: balance, rate (presets for the 2026-27 FSA rates 6.52% undergraduate, 8.07% graduate unsubsidized, 9.07% PLUS), term and extra monthly payment return the monthly payment, total interest, payoff date and interest saved, with an amortization schedule. | create new content | /student-loan-calculator/ | calculator - inputs change the payment, interest and payoff date | interactive tool | interactive tool | winnable (AI Overview) | Top 10 is small calculator sites (veritacalc.com, financetoolbelt.com, student-loancalculator.com) plus studentloans.gov; 0/10 major platforms, no forum domination, AI Overview present; no PAA returned. | What will my student loan payment be, and how long will it take to pay off? [verb-only - no PAA returned for the head; ac 129/300 student-loan completions on payment, payoff, extra payment, amortization and interest] | Figure: payment = P x i / (1 - (1 + i)^-n); on $30,000 over 10 years the 2026-27 federal rates of 6.52%, 8.07% and 9.07% give different monthly payments and total interest, and an extra payment cuts months and interest only if loans are on a fixed-payment plan. | section 1: "Your Student Loan Payment, Total Interest and Payoff Date" | A1 |
| Lens 1 direct intent plus Lens 2. 'apy calculator' 27,100/mo KD 33, 'apy to apr calculator' 880 (SEMRUSH, 2026-12-16); 142 intake rows grouped here on compounding frequency, rate-to-APY conversion, earnings over time with deposits, CD and HYSA APY. lookup: /investing/high-yield-savings-calculator gives earnings at an APY the reader already knows, /compare/apr-vs-apy explains the concept, /cd-calculator covers CD growth; none converts a stated rate and compounding frequency into APY or back. | Create /apy-calculator/ [calculator]: nominal rate and compounding frequency return APY (Reg DD formula), a reverse mode converts APY to the nominal rate, and balance, monthly deposit and years return earnings; links to the HYSA, CD and APR pages. | create new content | /apy-calculator/ | calculator - inputs change the APY and earnings | interactive tool | interactive tool | winnable (AI Overview) | Top 10 is small calculator sites (apy.bridgerb.com, savingscalculator.org, apydirect.com) and a bank (amerantbank.com); 0/10 major platforms, no forum domination, AI Overview present with no cited domains returned. PAA 6/6 on-topic. | What is the APY on my rate, and what will my savings earn? [PAA 6/6 on-topic: 'What is 5% APY on $1000?', 'How to calculate APY amount?', 'How is APY calculated monthly?'; ac 142/252 apy-calculator completions] | Figure: APY = (1 + r/n)^n - 1; a 4.00% rate compounded daily is 4.08% APY ($408.08 a year on $10,000), monthly 4.07%, annual 4.00%, so the same stated rate pays different dollars depending on compounding. | section 1: "Your APY and What It Earns" | A2 |
| Lens 1 direct intent plus Lens 2. 'raise calculator' 5,400/mo KD 32 and 'salary raise calculator' 8,100/mo KD 0 (SEMRUSH, 2026-12-16); 12 intake rows grouped here (raise, increase, percentage increase, raises over years, yearly raise). lookup: no raise page; /salary-calculator/ converts pay periods only and /paycheck-calculator/bonus-paycheck-calculator/ covers bonuses; nothing computes a new salary after a raise or compares it with inflation. | Create /salary-calculator/raise-calculator/ [calculator]: current pay, raise as percent or dollars and yearly raises return the new salary, the per-paycheck gain, a multi-year projection and the real (inflation-adjusted) change using the BLS CPI figure. | create new content | /salary-calculator/raise-calculator/ | calculator - inputs change the new salary and real raise | interactive tool | interactive tool | winnable (AI Overview) | Top 10 is omnicalculator.com plus small calculator sites and informational pages; 0/10 major platforms, no forum domination, AI Overview present. PAA 6/6 on-topic raise math. | What is my new salary after a raise, and is the raise really a raise? [PAA 6/6 on-topic: 'What is a 5% raise on a $60,000 salary?', 'Is a 3% raise really a raise?', 'How do I calculate my raise?'; ac 12/324 salary-calculator completions] | Figure: new pay = current pay x (1 + raise%); a 3% raise on $60,000 is $61,800 (+$1,800), but with CPI at 3.7% over the 12 months ending November 2026 the real change is negative, and BLS wages and salaries rose 3.1% over the year to September 2026. | section 1: "Your New Salary After a Raise" | A3 |
| Lens 1 direct intent. 'mortgage payoff calculator' 40,500/mo KD 52 (SEMRUSH, 2026-12-16); 113 intake rows enrich this page: payoff date, how fast, 5/10-year payoff, biweekly plus extra, lump sum, escrow and taxes, payoff vs balance, vs invest/HELOC. lookup: /mortgage/payoff-calculator/ exists (updated 2026-10-14) with an extra-payment section and three payoff-vs-balance FAQs, but 0 mentions of biweekly, one of lump sum, no target-date answer and no worked payoff-amount example. | Add an additive answer section to /mortgage/payoff-calculator/ with a top-half 3-scenario table (extra monthly, one lump sum, biweekly) plus a worked payoff-amount-vs-balance example (per-diem interest and fees), a walk-away counterexample, matched links, a Publisher's Take and 3-4 FAQs; bump the updated date; preserve title, H1 and slug. | update existing body text | /mortgage/payoff-calculator/ | section + 3-scenario table in existing calculator page | text + comparison table | text + comparison table | winnable (AI Overview) | Top 10 is small calculator sites (moneycalckit.com, decidemint.com, mortgcalc.com) and lender pages; 0/10 major platforms, no forum domination, AI Overview present. PAA 6/6 on-topic. | How fast can I pay off my mortgage with extra payments, and why is the payoff amount higher than my balance? [PAA 6/6 on-topic: 'How to calculate your mortgage payoff?', 'What happens if I pay an extra $1000 a month on my mortgage?', 'Why is my mortgage payoff amount higher than my balance?'; ac 113/301 mortgage-payoff completions] | Figure: on $300,000 at 6.75% over 30 years, an extra $200 a month, one $10,000 lump sum or biweekly payments each shorten the payoff by a different number of years, and the payoff quote exceeds the statement balance by the interest accrued to the payoff date. | section 1: "How Much Sooner Will Extra Payments Pay Off Your Mortgage?" | A4 |

## Original request and acceptance

Turn four autocomplete harvests into non-duplicate, source-backed additions: new calculator pages only where no existing page serves the reader, enrichment of the existing mortgage payoff calculator, and a complete per-candidate disposition record.

- **id:** REQ-1
**description:** Account for every completion in the frozen intake (1,177 rows) by candidate ID, grouping variants and dropping only already-shipped, exact duplicate, noise or unsafe rows.
**acceptance:** candidate-dispositions.csv lists all 1,177 candidate IDs with a disposition (new/enrich/covered/deferred/dropped) and a target or reason; chart exclusions summarise the groups; off-topic and adjacent rows are deferred, not dropped.
**actionIds:** - A1
- A2
- A3
- A4
- **id:** REQ-2
**description:** Create new pages only for real gaps in the strongest clusters: a student loan payment/payoff calculator, an APY calculator and a salary raise calculator.
**acceptance:** Each new route ships a working client-side calculator with sourced constants, a direct answer in section 1, a top-half 3-scenario table with walk-away counterexample, and a matched site-calculator link.
**actionIds:** - A1
- A2
- A3
- **id:** REQ-3
**description:** Prefer enriching the existing mortgage payoff calculator over a duplicate page for the payoff, extra-payment, biweekly, lump-sum, escrow and payoff-vs-balance completions.
**acceptance:** /mortgage/payoff-calculator/ gains an additive answer section and FAQs without changing title, H1 or slug, with the 5-signal backfill and a bumped updated date.
**actionIds:** - A4

### Presentation — A1

**medium:** interactive tool
**placement:** Opening section above the explanation
**reason:** The payment and payoff date change with balance, rate, term and extra payment, so a static table cannot show the reader their own number.
**readerInputs:** - Loan balance
- Interest rate (or loan-type preset)
- Term in years
- Extra monthly payment
**interaction:** **decision:** build
**reason:** Four inputs change both the payment and the payoff date; a finite table cannot cover a reader's own balance and rate.
**animation:** **decision:** not-useful
**reason:** The result and schedule update instantly on input change; a static layout with a reduced-motion-safe table answers faster than decorative motion.

### Presentation — A2

**medium:** interactive tool
**placement:** Opening section above the explanation
**reason:** The APY and dollars earned change with rate, compounding and deposits, and the reverse conversion is a distinct reader job a table cannot cover.
**readerInputs:** - Nominal interest rate or APY
- Compounding frequency
- Starting balance
- Monthly deposit
- Years
**interaction:** **decision:** build
**reason:** Rate-to-APY and APY-to-rate are formula conversions on reader-entered numbers; a finite table covers only a few rates.
**animation:** **decision:** not-useful
**reason:** The result and schedule update instantly on input change; a static layout with a reduced-motion-safe table answers faster than decorative motion.

### Presentation — A3

**medium:** interactive tool
**placement:** Opening section above the explanation
**reason:** The new salary, per-paycheck gain and real change all depend on the reader's own pay and raise, which a static table cannot show.
**readerInputs:** - Current salary or hourly pay
- Raise as percent or dollar amount
- Pay periods per year
- Years of repeated raises
- Inflation rate (default BLS CPI)
**interaction:** **decision:** build
**reason:** Percent versus dollar raise, repeated yearly raises and an inflation comparison all change the result for the reader's own numbers.
**animation:** **decision:** not-useful
**reason:** The result and schedule update instantly on input change; a static layout with a reduced-motion-safe table answers faster than decorative motion.

### Presentation — A4

**medium:** text + comparison table
**placement:** Top half, immediately after the calculator's opening answer
**reason:** The three payoff levers are a finite set of cases, so a table answers faster than another input form; the existing calculator already takes the extra payment.
**readerInputs:** - Existing calculator inputs: balance, rate, remaining term, extra payment
**interaction:** **decision:** not-useful
**reason:** The existing mortgage payoff island above already takes the extra-payment input; the new section is three finite cases plus one worked example, so a second widget adds nothing a table does not.
**animation:** **decision:** not-useful
**reason:** The result and schedule update instantly on input change; a static layout with a reduced-motion-safe table answers faster than decorative motion.

## Emerging search patterns (clusters)

- Student loan payment and payoff math (129 intake rows; student loan calculator 27,100/mo): lever create new content, /student-loan-calculator/, calculator.
- APY conversion and earnings (142 intake rows; apy calculator 27,100/mo): lever create new content, /apy-calculator/, calculator.
- Salary raise math (12 intake rows; raise calculator 5,400/mo, salary raise calculator 8,100/mo): lever create new content, /salary-calculator/raise-calculator/, calculator.
- Mortgage payoff extras: biweekly, lump sum, escrow, payoff date, payoff vs balance (113 intake rows; mortgage payoff calculator 40,500/mo): lever update existing body text, /mortgage/payoff-calculator/, text + comparison table.
- Deferred follow-ons, not rejections: RAP vs IBR and income-driven payment math (29 rows, needs the studentaid.gov RAP primary source, unreachable 2026-12-16); state and city take-home salary (89 rows); city cost-of-living salary comparison (7 rows); overtime pay (3 rows).

## Exclusions

- Covered by existing pages (195 candidate IDs): hourly/daily/weekly/annual salary conversions (/salary-calculator/, whose title already targets hourly wage and annual pay, so 'hourly to salary calculator' 40,500/mo is a no-addition); after-tax salary and take-home (/paycheck-calculator/); bonus (/paycheck-calculator/bonus-paycheck-calculator/); salary vs inflation (/inflation-calculator/historical-inflation-calculator/); US-state mortgage payment calculators (/mortgage/ state pages); generic mortgage and loan payment (/mortgage/ hub, /loan-payment-calculator/); Excel/Sheets and amortization-template intent (/guides/compound-interest-formula-excel-google-sheets/, /guides/mortgage-amortization-schedule-excel-template/); federal borrowing limits (/guides/student-loan-borrowing-limits/); deferment (/guides/student-loan-deferment/).
- Deferred, kept as adjacent or off-topic (545 candidate IDs, none dropped): non-US jurisdictions, currencies, banks and student-finance systems (UK, Canada, Australia, NZ, India, South Africa and others; the site is US-only); brand, lender and publisher navigational queries (Ally, Capital One, SoFi, Nelnet, Ramsey, Bankrate, Credit Karma and similar, whose rates the existing roundups own); India Atal Pension Yojana meaning of 'APY'; crypto APY; income-driven plan math (RAP/IBR/PAYE/PSLF); state and city take-home; city cost-of-living comparison; overtime; student loan interest deduction. Reasons per row in candidate-dispositions.csv.
- Dropped (40 candidate IDs): alphabet-sweep noise with no reader intent (xfinity, xero, quickbooks, zillow, youtube and similar) and exact duplicates of an earlier candidate ID. No unsafe rows. A standalone 'mortgage payoff higher than balance' guide was rejected as a duplicate of the existing page's FAQs (demand 75-90/mo); it is folded into A4.

## New-page briefs

### A1 — /student-loan-calculator/

**Identity**

**title:** Student Loan Calculator: Payment, Interest and Payoff Date
**pageType:** calculator hub
**format:** calculator - inputs change the payment, interest and payoff date
**medium:** interactive tool

**Reader and answer**

**question:** What will my student loan payment be, and how long will it take to pay off? [verb-only - no PAA returned for the head; ac 129/300 student-loan completions on payment, payoff, extra payment, amortization and interest]
**answer:** Figure: payment = P x i / (1 - (1 + i)^-n); on $30,000 over 10 years the 2026-27 federal rates of 6.52%, 8.07% and 9.07% give different monthly payments and total interest, and an extra payment cuts months and interest only if loans are on a fixed-payment plan.
**placement:** section 1: "Your Student Loan Payment, Total Interest and Payoff Date"

**Keyword evidence**

Primary 'student loan calculator' 27,100/mo KD 82; supporting 'student loan repayment calculator' 12,100 KD 81, 'student loan payoff calculator' 4,400 KD 19 (SEMRUSH, US database, 2026-12-16, saved research/keyword-volumes.json); 'student loan calculator extra payments' 50/mo KD 64 as an FAQ phrase. Autocomplete corroborated all rows; volumes are measured SEMRUSH figures.

**SERP and questions**

SERP read 2026-12-16 (research/serp.json): winnable, small calculator sites (veritacalc.com, financetoolbelt.com, calculatorplustools.com, student-loancalculator.com) plus studentloans.gov at page one; AI Overview present; no PAA returned. Autocomplete questions used as FAQ spec: how are student loan payments calculated, is a student loan calculator accurate, how long to pay off, should I pay extra. Limit: KD 82 is high, so the page must win on a complete answer plus the 2026-27 rate table, not on length.

**Why a new page**

Closest existing pages: /guides/student-loan-standard-repayment-plan (explains the 10-year default, no calculator), /guides/how-to-calculate-your-monthly-student-loan-payment (formula walk-through), /guides/student-loan-borrowing-limits (caps), /student-loan-wage-garnishment-calculator (garnishment-specific). Reader intents differ: those pages explain rules; none computes the reader's own payment or payoff date. coverage_lookup found no student-loan calculator, and 'Commits naming the topic: none'. Independent duplicate decision recorded in readiness.md section 4.

**Planned outline**

- **heading:** Your Student Loan Payment, Total Interest and Payoff Date
**purpose:** Section 1 answer: calculator plus the worked $30,000 example and the one-sentence formula.
- **heading:** 2026-27 Federal Rates and What They Cost on $30,000
**purpose:** Top-half 3-scenario table (6.52%, 8.07%, 9.07%, 10 years) with walk-away counterexample for income-driven plans.
- **heading:** How Extra Payments Cut Months and Interest
**purpose:** Extra-payment worked case and why it only helps on a fixed-payment plan.
- **heading:** Federal vs Private Loans in the Calculator
**purpose:** What to enter for private loans and what the calculator cannot model.
- **heading:** Common Mistakes With This Calculator
**purpose:** Entering the wrong rate, ignoring capitalization, assuming a fixed payment on an income-driven plan.
- **heading:** Student Loan Calculator FAQ
**purpose:** Remaining autocomplete questions verbatim: accuracy, free, how interest is calculated, how long to pay off.

**Contribution and evidence**

Decision gap: readers cannot see their own payment, total interest or payoff date from the rules guides. Basis: calculated (amortization formula run in a saved script; inputs P, rate, n). Sources retrieved 2026-12-16 and saved verbatim: FSA announcement of 2026-27 Direct Loan rates https://fsapartners.ed.gov/knowledge-center/library/electronic-announcements/2026-06-04/interest-rates-federal-direct-loans-first-disbursed-between-july-1-2026-and-june-30-2027 (6.52% / 8.07% / 9.07%, fixed for the life of the loan, from the 4.468% May 12 2026 auction). Counterexample: on an income-driven plan, in deferment or with capitalized interest, the fixed-term payment is not what the borrower will pay; the section 2 walk-away says so. RAP/IBR figures are not asserted (primary source unreachable).

**Tables, tools or visuals**

Calculator inputs: balance, rate (presets 6.52/8.07/9.07), term, extra monthly payment. Outputs: payment, total interest, payoff date, interest and months saved, amortization schedule with CSV/print. Table: 3 scenarios by loan type on $30,000 over 10 years (payment, total interest, total cost) plus one extra-payment scenario. Sourced constants named in code. Default and boundary cases (0% rate, 1-month term, extra payment above balance) tested in WRITE.

**Testing and review**

Site _experience.md section G excludes legal, financial and professional services, so no TESTED label, byline, method section or schema. Evidence basis is calculated: a reproducible formula run in an executable script with saved JSON output, labelled 'our internal calculation' with inputs inspectable on the page. Author: ModernWallet Research Desk; publisher/editorial reviewer per _experience.md (Jonathan Teplitsky, MBA). Publisher's Take (2 sentences, 18+ words, no em-dashes) generated and registered via mindmap-tracks.py under the canonical route and the bare-slug alias. Review profile: STANDARD floor, escalated to HIGH if the auditor finds a consequential financial claim; 2 content audits maximum, release at first genuine PASS.

**Planned takeaway**

For a borrower with fixed-rate federal or private loans on a set term, the calculator's payment is the payment, and an extra payment applied to principal saves interest in proportion to the rate: the 9.07% PLUS balance gains most. Walk away from this tool if you are on an income-driven plan, in deferment or in default, because the payment then follows income or rules this calculator does not model. Basis: our internal calculation from the FSA 2026-27 rate table. Changes if the borrower's rate is not one of the preset loan types or the plan is income-driven.

**Inbound internal links**

**required:** 3
**placements:** - **source:** /guides/student-loan-standard-repayment-plan/
**target:** /student-loan-calculator/
**section:** FAQ and next steps
**anchor:** run your own numbers in the student loan calculator
**purpose:** Readers who learned the 10-year default can compute their payment
**inspection:** **path:** src/data/guides.ts
**sha256:** c74dd735e2b7884c93803abc7765ebf56b69fcb58321d72202f0886830865b90
- **source:** /guides/how-to-calculate-your-monthly-student-loan-payment/
**target:** /student-loan-calculator/
**section:** Formula section or FAQ
**anchor:** student loan calculator
**purpose:** Readers who saw the formula can skip the hand math
**inspection:** **path:** src/data/guides.ts
**sha256:** c74dd735e2b7884c93803abc7765ebf56b69fcb58321d72202f0886830865b90
- **source:** /guides/should-you-refinance-student-loans/
**target:** /student-loan-calculator/
**section:** Run the numbers section
**anchor:** student loan calculator
**purpose:** Readers comparing a refinance rate can compute the current payment first
**inspection:** **path:** src/data/guides.ts
**sha256:** c74dd735e2b7884c93803abc7765ebf56b69fcb58321d72202f0886830865b90

**Outbound internal links**

**placements:** - **source:** /student-loan-calculator/
**target:** /guides/student-loan-borrowing-limits/
**section:** Federal vs private section
**anchor:** federal borrowing limits
**purpose:** Reader checking how much they can borrow
**inspection:** **path:** src/data/guides.ts
**sha256:** c74dd735e2b7884c93803abc7765ebf56b69fcb58321d72202f0886830865b90
- **source:** /student-loan-calculator/
**target:** /guides/student-loan-forgiveness-programs/
**section:** Walk-away counterexample
**anchor:** forgiveness programs
**purpose:** Income-driven readers who should not use a fixed-term payment
**inspection:** **path:** src/data/guides.ts
**sha256:** c74dd735e2b7884c93803abc7765ebf56b69fcb58321d72202f0886830865b90
- **source:** /student-loan-calculator/
**target:** /roundup/best-student-loan-refinance/
**section:** FAQ
**anchor:** best student loan refinance companies
**purpose:** Reader considering a lower rate
**inspection:** **path:** src/data/roundups.ts
**sha256:** 359c4ccf436b8ae3e3cbca88c218cd117f9b6d74712940b661bb8d8fe5e2fc50

**Technical and measurement scope**

Reuse the hub/spoke pipeline: CalculatorIsland-style island StudentLoanCalculator.tsx in src/components, hub entry in src/data/calculators.ts (id student-loan-calculator, islandId student-loan-calculator), added to LIVE_IDS in src/data/registry.ts. Canonical self-referential; sitemap entry with today's lastmod; IndexNow only after live 200. Measurement: growth.json in reports/content-evidence.jsonl, GSC baseline 'not-yet-published' (new route) with an age-matched comparator, 28/56-day windows; no uplift claimed.

### A2 — /apy-calculator/

**Identity**

**title:** APY Calculator: Convert Rate to APY and See Earnings
**pageType:** calculator hub
**format:** calculator - inputs change the APY and earnings
**medium:** interactive tool

**Reader and answer**

**question:** What is the APY on my rate, and what will my savings earn? [PAA 6/6 on-topic: 'What is 5% APY on $1000?', 'How to calculate APY amount?', 'How is APY calculated monthly?'; ac 142/252 apy-calculator completions]
**answer:** Figure: APY = (1 + r/n)^n - 1; a 4.00% rate compounded daily is 4.08% APY ($408.08 a year on $10,000), monthly 4.07%, annual 4.00%, so the same stated rate pays different dollars depending on compounding.
**placement:** section 1: "Your APY and What It Earns"

**Keyword evidence**

Primary 'apy calculator' 27,100/mo KD 33; supporting 'apy to apr calculator' 880 KD 24 (SEMRUSH, US database, 2026-12-16, research/keyword-volumes.json). Intake groups: compounding frequency (31 rows), rate to APY and reverse (19), earnings with deposits (19), HYSA/savings (13), CD (7), APY vs APR confusion (9), FAQ (34). Measured SEMRUSH volume; autocomplete corroborated.

**SERP and questions**

SERP read 2026-12-16 (research/serp.json): winnable, calculator sites at page one (apy.bridgerb.com, savingscalculator.org, apydirect.com, toolzie.ca) and one bank; AI Overview present. Real PAA used as FAQ spec: What is 5% APY on $1000? What's 4% APY on $5000? Is 3.5 APY good? How to calculate APY amount? How is APY calculated monthly? Do you earn money from APY? Opportunity: answer the dollar questions in section 1 and give the reverse conversion most pages skip.

**Why a new page**

Closest existing pages: /investing/high-yield-savings-calculator (earnings at a known APY with deposits), /compare/apr-vs-apy (APR vs APY concept), /cd-calculator/ (CD growth), /apr-calculator/. None converts a stated nominal rate and compounding frequency into APY, none converts APY back to a rate, and none states the Reg DD formula. coverage_lookup top matches were an alternatives page, the concept comparison and a bank review; 'Commits naming the topic: none'. Independent duplicate decision in readiness.md section 4.

**Planned outline**

- **heading:** Your APY and What It Earns
**purpose:** Section 1: calculator plus the dollar answers to the PAA questions (5% on $1,000, 4% on $5,000).
- **heading:** Same Rate, Three Compounding Schedules
**purpose:** Top-half 3-scenario table: 4.00% daily, monthly, annual on $10,000 with walk-away counterexample.
- **heading:** How APY Is Calculated
**purpose:** Reg DD formula, 365-day basis, worked example.
- **heading:** Convert APY Back to an Interest Rate
**purpose:** Reverse mode and when a bank's 'interest rate' and 'APY' differ.
- **heading:** APY vs APR on Savings and Loans
**purpose:** Disambiguate the 9 intake rows that mix APY with loan APR; link the existing comparison.
- **heading:** APY Calculator FAQ
**purpose:** Remaining PAA and autocomplete questions verbatim: is it accurate, how monthly APY works, what is a good APY.

**Contribution and evidence**

Decision gap: readers see a stated rate and cannot tell what a bank will actually pay. Basis: calculated from the Reg DD Appendix A formula (12 CFR 1030) in a saved script, plus the 3-scenario output. Source retrieved 2026-12-16 and saved verbatim: https://www.ecfr.gov/current/title-12/chapter-X/part-1030/appendix-Appendix%20A%20to%20Part%201030 (APY = 100[(1 + Interest/Principal)^(365/Days) - 1], 365-day year, assumes principal and interest stay on deposit). Counterexample: when an account pays a tiered or promotional rate, or the rate is variable, APY from today's rate overstates future earnings; the section 2 walk-away says so.

**Tables, tools or visuals**

Calculator modes: rate + compounding to APY; APY to nominal rate; balance, monthly deposit and years to earnings with a year-by-year table. Table: 4.00% on $10,000 compounded daily/monthly/annually with APY and first-year dollars. Sourced constant: 365-day year. Boundaries: 0% rate, very high rate, zero deposits tested in WRITE.

**Testing and review**

Site _experience.md section G excludes legal, financial and professional services, so no TESTED label, byline, method section or schema. Evidence basis is calculated: a reproducible formula run in an executable script with saved JSON output, labelled 'our internal calculation' with inputs inspectable on the page. Author: ModernWallet Research Desk; publisher/editorial reviewer per _experience.md (Jonathan Teplitsky, MBA). Publisher's Take (2 sentences, 18+ words, no em-dashes) generated and registered via mindmap-tracks.py under the canonical route and the bare-slug alias. Review profile: STANDARD floor, escalated to HIGH if the auditor finds a consequential financial claim; 2 content audits maximum, release at first genuine PASS.

**Planned takeaway**

A stated rate is not comparable across accounts until it is an APY, and on a fixed rate the compounding schedule moves a $10,000 balance by only a few dollars a year, so the APY gap between accounts matters more than the compounding choice. Walk away from the number if the rate is promotional, tiered or variable. Basis: our internal calculation from the Reg DD formula. Changes if the bank pays interest in a way the 365-day Reg DD formula does not model.

**Inbound internal links**

**required:** 3
**placements:** - **source:** /compare/apr-vs-apy/
**target:** /apy-calculator/
**section:** FAQ or formulas section
**anchor:** APY calculator
**purpose:** Readers who learned the difference can convert a real rate
**inspection:** **path:** src/data/comparisons.ts
**sha256:** f5c4391bf2c212725b9cee544606b3447b1cd447bc55b1540757ffb2ba27b29f
- **source:** /investing/high-yield-savings-calculator/
**target:** /apy-calculator/
**section:** FAQ
**anchor:** convert a rate to APY
**purpose:** Readers with only a nominal rate need the APY first
**inspection:** **path:** src/data/spokes-investing.ts
**sha256:** d32afcaa2216a2a053c7b9ea0ba29e3efb2b66d87e92d865f26073c543f760fd
- **source:** /cd-calculator/
**target:** /apy-calculator/
**section:** FAQ
**anchor:** APY calculator
**purpose:** CD shoppers comparing APY vs nominal rate
**inspection:** **path:** src/data/calculators.ts
**sha256:** c8c3f92318fd5ff98d1b08dd4ecb94ecd1aa5cf33db1dfda092654fc8a92b3b1

**Outbound internal links**

**placements:** - **source:** /apy-calculator/
**target:** /investing/high-yield-savings-calculator/
**section:** Earnings with deposits
**anchor:** high yield savings calculator
**purpose:** Reader who knows the APY and wants growth with deposits
**inspection:** **path:** src/data/spokes-investing.ts
**sha256:** d32afcaa2216a2a053c7b9ea0ba29e3efb2b66d87e92d865f26073c543f760fd
- **source:** /apy-calculator/
**target:** /compare/apr-vs-apy/
**section:** APY vs APR section
**anchor:** APR vs APY
**purpose:** Reader confused by APR on a savings account
**inspection:** **path:** src/data/comparisons.ts
**sha256:** f5c4391bf2c212725b9cee544606b3447b1cd447bc55b1540757ffb2ba27b29f
- **source:** /apy-calculator/
**target:** /roundup/best-high-yield-savings-accounts/
**section:** FAQ: which bank pays what
**anchor:** best high-yield savings accounts
**purpose:** Reader asking which bank offers the APY
**inspection:** **path:** src/data/roundups.ts
**sha256:** 359c4ccf436b8ae3e3cbca88c218cd117f9b6d74712940b661bb8d8fe5e2fc50

**Technical and measurement scope**

Reuse the hub/spoke pipeline: island ApyCalculator.tsx in src/components, hub entry in src/data/calculators.ts (id apy-calculator, islandId apy-calculator), added to LIVE_IDS in src/data/registry.ts. Canonical self-referential; sitemap entry with today's lastmod; IndexNow only after live 200. Measurement: growth.json in reports/content-evidence.jsonl, GSC baseline 'not-yet-published' (new route) with an age-matched comparator, 28/56-day windows; no uplift claimed.

### A3 — /salary-calculator/raise-calculator/

**Identity**

**title:** Raise Calculator: New Salary and Real Pay Change
**pageType:** calculator spoke
**format:** calculator - inputs change the new salary and real raise
**medium:** interactive tool

**Reader and answer**

**question:** What is my new salary after a raise, and is the raise really a raise? [PAA 6/6 on-topic: 'What is a 5% raise on a $60,000 salary?', 'Is a 3% raise really a raise?', 'How do I calculate my raise?'; ac 12/324 salary-calculator completions]
**answer:** Figure: new pay = current pay x (1 + raise%); a 3% raise on $60,000 is $61,800 (+$1,800), but with CPI at 3.7% over the 12 months ending November 2026 the real change is negative, and BLS wages and salaries rose 3.1% over the year to September 2026.
**placement:** section 1: "Your New Salary After a Raise"

**Keyword evidence**

Primary 'raise calculator' 5,400/mo KD 32; supporting 'salary raise calculator' 8,100/mo KD 0 (SEMRUSH, US database, 2026-12-16, research/keyword-volumes.json). Intake group: 12 rows (raise, raise percentage, percentage increase, yearly raise, raise over time, with raises, year over year). Measured SEMRUSH volume.

**SERP and questions**

SERP read 2026-12-16 (research/serp.json): winnable, omnicalculator.com and small calculator pages; AI Overview present. Real PAA used as FAQ spec: Is a 3% raise really a raise? How do I calculate my raise? What is a 4% raise of $18 an hour? Is a 4.75 percent raise good? What is a fair raise in 2026? What is a 5% raise on a $60,000 salary? Opportunity: pair the raise math with the real (inflation-adjusted) answer that most pages skip.

**Why a new page**

Closest existing pages: /salary-calculator/ (pay-period conversion, hourly/annual), /paycheck-calculator/bonus-paycheck-calculator/ (bonus tax), /inflation-calculator/historical-inflation-calculator/ (salary vs inflation across years). None computes a new salary after a percent or dollar raise, a multi-year projection or the real change. coverage_lookup found no home; 'Commits naming the topic: none'. Independent duplicate decision in readiness.md section 4.

**Planned outline**

- **heading:** Your New Salary After a Raise
**purpose:** Section 1: calculator plus the $60,000 at 3%, 5% answers to the PAA questions.
- **heading:** A 3%, 5% and 10% Raise on $60,000, Before and After Inflation
**purpose:** Top-half 3-scenario table (new pay, per-paycheck gain, real change vs 3.7% CPI) with walk-away counterexample.
- **heading:** How to Calculate a Raise by Percent or Dollar Amount
**purpose:** Formula, hourly raise example ($18 an hour at 4%), per-paycheck conversion.
- **heading:** What Repeated Yearly Raises Add Up To
**purpose:** Five-year projection and compounding.
- **heading:** Is Your Raise Keeping Up With Prices and Wages?
**purpose:** BLS CPI and ECI comparators with dates.
- **heading:** Raise Calculator FAQ
**purpose:** Remaining PAA and autocomplete questions verbatim.

**Contribution and evidence**

Decision gap: readers know their raise percent but not whether it beats inflation or what it adds to each paycheck. Basis: calculated (saved script) plus reported BLS figures attributed to BLS. Sources retrieved 2026-12-16 and saved verbatim: BLS CPI news release (all items +3.7% over the 12 months ending November 2026) https://www.bls.gov/news.release/cpi.nr0.htm; BLS Employment Cost Index (wages and salaries +3.1% over the 12 months ending September 2026) https://www.bls.gov/news.release/eci.nr0.htm. Counterexample: a raise below CPI is a real pay cut, so the headline '3% raise' is not a raise at 3.7% inflation; a promotion raise that changes hours or taxes is out of scope. Gross pay only; take-home links to the paycheck calculator.

**Tables, tools or visuals**

Calculator inputs: current pay (annual or hourly), raise as percent or dollars, pay periods, years of repeated raises, inflation rate (default BLS 3.7%). Outputs: new salary, per-paycheck gain, annual gain, N-year projection, real change. Table: 3, 5, 10% raise on $60,000 with new pay, biweekly gain and real change. Boundaries: 0% raise, negative raise (pay cut), hourly input tested in WRITE.

**Testing and review**

Site _experience.md section G excludes legal, financial and professional services, so no TESTED label, byline, method section or schema. Evidence basis is calculated: a reproducible formula run in an executable script with saved JSON output, labelled 'our internal calculation' with inputs inspectable on the page. Author: ModernWallet Research Desk; publisher/editorial reviewer per _experience.md (Jonathan Teplitsky, MBA). Publisher's Take (2 sentences, 18+ words, no em-dashes) generated and registered via mindmap-tracks.py under the canonical route and the bare-slug alias. Review profile: STANDARD floor, escalated to HIGH if the auditor finds a consequential financial claim; 2 content audits maximum, release at first genuine PASS.

**Planned takeaway**

A raise is only a raise if it beats the price increase you face: at the BLS 3.7% CPI reading a 3% raise lowers purchasing power, while a 5% raise adds about 1.3% in real terms. Walk away from the comparison if your own expenses (rent, childcare) rise faster than CPI, because then the real change is worse than shown. Basis: our internal calculation using BLS CPI and ECI figures. Changes when CPI is revised or your costs differ from the average basket.

**Inbound internal links**

**required:** 3
**placements:** - **source:** /salary-calculator/
**target:** /salary-calculator/raise-calculator/
**section:** Pay-offer comparison section
**anchor:** raise calculator
**purpose:** Readers comparing pay can compute the raise first
**inspection:** **path:** src/data/calculators.ts
**sha256:** c8c3f92318fd5ff98d1b08dd4ecb94ecd1aa5cf33db1dfda092654fc8a92b3b1
- **source:** /paycheck-calculator/bonus-paycheck-calculator/
**target:** /salary-calculator/raise-calculator/
**section:** FAQ or next steps
**anchor:** raise calculator
**purpose:** Readers who got a bonus and a raise can compute the new base pay
**inspection:** **path:** src/data/spokes-autocomplete-1209.ts
**sha256:** 3bd89e0ff051198c738abca38671ff709ae677e12b72cfc023a50965bf58f676
- **source:** /inflation-calculator/historical-inflation-calculator/
**target:** /salary-calculator/raise-calculator/
**section:** Salary vs Inflation Check
**anchor:** raise calculator
**purpose:** Readers checking a raise against inflation over years
**inspection:** **path:** src/data/spokes-autocomplete-1209.ts
**sha256:** 3bd89e0ff051198c738abca38671ff709ae677e12b72cfc023a50965bf58f676

**Outbound internal links**

**placements:** - **source:** /salary-calculator/raise-calculator/
**target:** /paycheck-calculator/
**section:** Per-paycheck gain section
**anchor:** paycheck calculator
**purpose:** Reader wanting take-home after the raise
**inspection:** **path:** src/data/calculators.ts
**sha256:** c8c3f92318fd5ff98d1b08dd4ecb94ecd1aa5cf33db1dfda092654fc8a92b3b1
- **source:** /salary-calculator/raise-calculator/
**target:** /inflation-calculator/historical-inflation-calculator/
**section:** Is your raise keeping up
**anchor:** historical inflation calculator
**purpose:** Reader checking a multi-year raise against CPI
**inspection:** **path:** src/data/spokes-autocomplete-1209.ts
**sha256:** 3bd89e0ff051198c738abca38671ff709ae677e12b72cfc023a50965bf58f676
- **source:** /salary-calculator/raise-calculator/
**target:** /salary-calculator/
**section:** Hourly raise example
**anchor:** salary calculator
**purpose:** Reader converting an hourly raise to annual pay
**inspection:** **path:** src/data/calculators.ts
**sha256:** c8c3f92318fd5ff98d1b08dd4ecb94ecd1aa5cf33db1dfda092654fc8a92b3b1

**Technical and measurement scope**

Reuse the hub/spoke pipeline: spoke entry in a new src/data/spokes-autocomplete-1216.ts (calculator: salary-calculator, slug raise-calculator) with island RaiseCalculator.tsx; salary-calculator is already in LIVE_IDS. Canonical self-referential; sitemap entry with today's lastmod; IndexNow only after live 200. Measurement: growth.json in reports/content-evidence.jsonl, GSC baseline 'not-yet-published' (new route) with an age-matched comparator, 28/56-day windows; no uplift claimed.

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/runs/2026-12-16-autocomplete/readiness.md) |

Approve this plan to start the listed content work?
