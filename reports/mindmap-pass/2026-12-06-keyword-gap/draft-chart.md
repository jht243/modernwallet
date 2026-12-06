---
mindmap_pass_date: 2026-12-06
source: "reports/mindmap-pass/2026-12-06-keyword-gap/brief.md"
interpreted_brief: "Unattended weekly competitor keyword-gap run for themodernwallet.com. Intake: 411 SERP-intent clusters / 473 keywords. All clusters evaluated with a disposition in cluster-dispositions.json (BUILD 12 actions covering 38 clusters; covered by existing routes 216; deferred 71; dropped 86). Calculator-led: where a gap is best served by a calculator, tools are built from official-source rules (Reg Z Appendix J, SSA, IRS, USDA FY2027 bulletin). State income-tax and state mortgage pages deferred because official 2026 state schedules/data were not retrievable (Arkansas changed rates retroactively in 2026)."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Direct-intent calculator gap (lookup: /compare/factor-rate-vs-interest-rate (reader goal: converting MCA factor rates to APR for business financing; different reader, no general loan APR tool)). Cluster evidence: Primary: apr calculator 27,100 (KD 57); interest rate calculator 27,100 (KD 57); head term apr 74,000 (KD 92, informational). SEMRUSH/DataForSEO gap-engine intake cached 2026-11-15 (21d old), not re-pulled. | Create /apr-calculator/ targeting apr calculator [calculator] | create new content | /apr-calculator/ | calculator - searchers want to enter loan terms and fees and get the APR (and the implied rate from a payment) | interactive tool | interactive tool | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | How do I calculate the APR of a loan that has fees? [PAA unread - no DataForSEO key; ac 67 question completions, what-is/how pattern: what is apr in loan calculator, how is apr calculated] | APR is the rate that makes the present value of every scheduled payment equal the net amount financed (loan minus prepaid finance charges), per Regulation Z Appendix J; $10,000 at 6% for 36 months with a $300 fee has a $304.22 payment and an APR of about 8.06%. Shape: figure. | section 1: "APR Calculator" (tool with opening answer above it) | A1 |
| Direct-intent calculator gap (lookup: /compare/sales-tax-vs-use-tax (reader goal: understand use tax) and /guides/sales-tax-holidays-guide (reader goal: save during holidays)). Cluster evidence: Primary: sales tax calculator 90,500 (KD 55); mn sales tax calculator 2,400 (KD 16). Intake cached 2026-11-15. | Create /sales-tax-calculator/ targeting sales tax calculator [calculator] | create new content | /sales-tax-calculator/ | calculator - the answer depends on the reader price and local rate | interactive tool | interactive tool | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | How do I add sales tax to a price, or work out the pre-tax price from a total? [PAA unread - no DataForSEO key; ac 46 question completions, how-calculate pattern: how sales tax calculate, how sales tax calculator works] | Total = price x (1 + rate); pre-tax price = total / (1 + rate); at a 7% combined rate a $50.00 item totals $53.50, and a $107.00 receipt contains $7.00 of tax. The rate is the reader own combined state-plus-local rate. Shape: figure. | section 1: "Sales Tax Calculator" (tool with opening answer above it) | A2 |
| Direct-intent calculator gap (lookup: no match for payment schedule; /guides/social-security-changes-2027 and /guides/2027-ssdi-cola cover COLA amounts not payment dates (grep for payment schedule titles: none)). Cluster evidence: Primary: december 2025 social security 33,100 (KD 39); social security and ssi august payment schedules are now available 18,100 (KD 30). Intake cached 2026-11-15. | Create /social-security-payment-schedule-calculator/ targeting december 2025 social security [calculator] | create new content | /social-security-payment-schedule-calculator/ | calculator - date depends on birth day, claim date and SSI status | interactive tool | interactive tool | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | When will my Social Security payment arrive each month in 2027? [PAA unread - no DataForSEO key; ac 30 question completions, how/is pattern: how does social security payment schedule work, is social security payment schedule changing] | Retirement and disability benefits are paid on the second, third or fourth Wednesday for birth days 1-10, 11-20 and 21-31; people paid on the 3rd (pre-May 1997 claims or SSI too) and SSI-only recipients (1st) move to the prior non-holiday day when the date lands on a weekend or holiday. Shape: figure. | section 1: "Social Security Payment Date Calculator" (tool with opening answer above it) | A3 |
| Direct-intent calculator gap (lookup: /guides/ideal-retirement-age-for-your-health and /guides/average-retirement-savings-by-age match only on phrase retirement age; /retirement/social-security-retirement-calculator estimates benefit, not FRA). Cluster evidence: Primary: full retirement age 12,100 (KD 42). Intake cached 2026-11-15; ac 71 question completions (how is full retirement age determined, is full retirement age 67 or 70). | Create /retirement/full-retirement-age-calculator/ targeting full retirement age [calculator] | create new content | /retirement/full-retirement-age-calculator/ | calculator - birth date gives the exact age and date | interactive tool | interactive tool | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | What is my full retirement age for Social Security, and what happens if I claim earlier? [PAA unread - no DataForSEO key; ac 71 question completions, what/how/is pattern: how is full retirement age determined, is full retirement age 67 or 70] | Born 1943-1954 it is 66, rising two months per birth year to 66 and 10 months for 1959, and 67 for 1960 or later; the calculator returns your age and the calendar month you reach it. Shape: figure. | section 1: "Full Retirement Age Calculator" (tool with opening answer above it) | A4 |
| Direct-intent calculator gap (lookup: /guides/2027-tax-brackets-projected matches only on tax 2027 (reader goal: projected brackets)). Cluster evidence: Primary: tax filing deadline 110,000 (KD 57); when is tax day 27,100 (KD 41); tax dates for refund 8,100 (KD 45); refund from tax return 22,200 (KD 66). Intake cached 2026-11-15. | Create /guides/tax-filing-deadline-2027/ targeting tax filing deadline [guide] | create new content | /guides/tax-filing-deadline-2027/ | article | text + comparison table | text + comparison table | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | When is the tax filing deadline for my 2026 return, and what if I need more time? [PAA unread - no DataForSEO key; ac 48 question completions, when/how/is pattern: how to extend tax filing deadline, is tax filing deadline extended] | Individual 2026 returns are due Thursday, April 15, 2027 (the IRS rule is April 15, moved to the next business day if it falls on a weekend or legal holiday); Form 4868 extends filing to Friday, October 15, 2027 but not payment. Shape: figure. | section 1: "Tax Filing Deadline for 2026 Returns" | A5 |
| Direct-intent calculator gap (lookup: /compare/usda-loan-vs-fha-loan is a comparison (reader goal: choose between loans), not a payment tool). Cluster evidence: Primary: calculate usda mortgage 3,600 (KD 53); usda home loan calculator 1,600 (KD 50). Intake cached 2026-11-15. | Create /mortgage/usda-loan-calculator/ targeting calculate usda mortgage [calculator] | create new content | /mortgage/usda-loan-calculator/ | calculator - payment depends on price, rate, term and USDA fees | interactive tool | interactive tool | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | What would my monthly payment be on a USDA home loan? [PAA unread - no DataForSEO key; ac 38 question completions, how/what pattern: how usda loan calculator works, how much usda loan do i qualify for calculator] | A USDA guaranteed loan charges a 1.00% upfront guarantee fee (financeable) and a 0.35% annual fee for FY 2027 per USDA bulletin; on a $250,000 loan the upfront fee is $2,500 and the annual fee is about $73 a month, added to principal, interest, taxes and insurance. Shape: figure. | section 1: "USDA Loan Calculator" (tool with opening answer above it) | A6 |
| Direct-intent calculator gap (lookup: /compare/fixed-vs-arm-mortgage and /guides/mortgage-mistakes-before-applying differ (product choice, application mistakes)). Cluster evidence: Primary: compare home loan offers 8,100 (KD 80); compare mortgage rates 8,100 (KD 86); compare loan mortgage quote 5,400 (KD 65); mortgage quotation 5,400 (KD 78); mortgage comparison 1,600 (KD 74); compare mortgage interest rates 1,600 (KD 88); mortgage quote 90,500 (KD 91, head). Intake cached 2026-11-15. | Create /mortgage/compare-mortgage-offers-calculator/ targeting compare home loan offers [calculator] | create new content | /mortgage/compare-mortgage-offers-calculator/ | calculator - the better offer depends on how long the reader keeps the loan | interactive tool | interactive tool | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | How do I compare two or three mortgage offers to see which costs less? [PAA unread - no DataForSEO key; ac 33 question completions, how-to-compare pattern: how to compare mortgage rates, how compare mortgage offers calculator] | Compare monthly payment, upfront cash, and total cost over the years you will keep the loan: the lower-rate offer with more points wins only if you hold it past the break-even month (upfront cost difference / monthly payment difference). Shape: pick with its boundary. | section 1: "Compare Mortgage Offers Calculator" (tool with opening answer above it) | A7 |
| Direct-intent calculator gap (lookup: /compare/home-equity-loan-vs-personal-loan and /compare/heloc-vs-home-equity-loan are comparisons; /heloc-calculator/ models a variable line of credit (draw/repay), not a fixed-rate lump-sum loan). Cluster evidence: Primary: home equity loan calculator 40,500 (KD 68). Intake cached 2026-11-15. | Create /home-equity-loan-calculator/ targeting home equity loan calculator [calculator] | create new content | /home-equity-loan-calculator/ | calculator - borrowing limit and payment depend on value, balance and lender CLTV cap | interactive tool | interactive tool | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | How much can I borrow with a home equity loan and what will the payment be? [PAA unread - no DataForSEO key; ac 37 question completions, how/what pattern: how much home equity loan can i get] | Maximum loan = home value x lender combined loan-to-value cap minus your mortgage balance; at a 80% cap, a $400,000 home with a $250,000 balance supports $70,000, and the fixed payment follows from rate and term. The cap is lender-set; 80% is an adjustable assumption. Shape: figure. | section 1: "Home Equity Loan Calculator" (tool with opening answer above it) | A8 |
| Direct-intent calculator gap (lookup: /guides/dave-ramsey-12-percent-investment-return-explained (reader goal: understand whether 12% is realistic; match 1). Cluster evidence: Primary: dave ramsey investment calculator 24,820 (22,200 head); ramsey invest calc 18,100; ramsey investment calculator 18,100; dave ramsey investment calc 480; ramsey compound interest calculator 480; dave ramsey compound interest calculator 480. Intake cached 2026-11-15. Brand-adjacent: independent comparison, not the Ramsey Solutions tool. | Create /investing/dave-ramsey-investment-calculator/ targeting dave ramsey investment calculator [calculator] | create new content | /investing/dave-ramsey-investment-calculator/ | calculator - reader enters contributions and sees 12% beside lower return scenarios | interactive tool | interactive tool | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | What would my investments grow to at Dave Ramsey 12% return, and is that realistic? [PAA unread - no DataForSEO key; ac 37 question completions, how/is pattern] | At 12% a steady $500 a month for 30 years grows to about $1.75 million; at 7% it is about $0.61 million, so the 12% assumption nearly triples the result (tool computes exact values for your inputs). Ramsey publishes 12% as his assumption; this site does not endorse it as a forecast. Shape: figure with condition. | section 1: "Dave Ramsey Investment Calculator" (tool with opening answer above it) | A9 |
| Direct-intent calculator gap (lookup: no 50-year page (lookup found none); /compare/15-year-vs-30-year-mortgage compares two terms; /guides/40-year-mortgage-explained covers 40 years). Cluster evidence: Primary: 50 year mortgage calculator 2,900 (KD 75); 10 year mortgage calculator 2,900 (KD 77); 50 year home loan calculator 1,900 (KD 68). Intake cached 2026-11-15. | Create /mortgage/50-year-mortgage-calculator/ targeting 50 year mortgage calculator [calculator] | create new content | /mortgage/50-year-mortgage-calculator/ | calculator - payment and total interest depend on rate and term | interactive tool | interactive tool | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | How much lower is the payment on a 50-year mortgage, and how much more interest do I pay? [PAA unread - no DataForSEO key; ac 19 question completions, can/is pattern: can you get a 50 year mortgage, is there a 50 year mortgage] | At an illustrative 6.5%, stretching a $400,000 loan from 30 to 50 years lowers the payment about 11% ($2,528 to $2,255) but raises total interest about 87% ($510,178 to $952,921); the calculator shows exact figures at the rate you enter. Shape: figure. | section 1: "50-Year Mortgage Calculator" (tool with opening answer above it) | A10 |
| Direct-intent calculator gap (lookup: no match (coverage lookup found no budget template/spreadsheet page); /guides/how-to-make-a-budget covers method, not a file; /budget/ calculators compute, not a spreadsheet). Cluster evidence: Primary: create a budget spreadsheet 74,000 (KD 70); best free budget templates 110,000 (KD 58); budget planner 40,500 (KD 43); how to create a budget 135,000 (KD 65). Intake cached 2026-11-15. | Create /templates/budget-spreadsheet-template/ targeting create a budget spreadsheet [template] | create new content | /templates/budget-spreadsheet-template/ | template | downloadable data | downloadable data | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | How do I make a budget spreadsheet, and where can I get a free template? [PAA unread - no DataForSEO key; ac 36 question completions, how-to pattern: how to make a simple budget spreadsheet, how to create a budget spreadsheet] | Download the free CSV, open it in Excel or Google Sheets, enter take-home income and each category, and the sheet totals spending and the amount left; the page walks through a 50/30/20 starting split. Shape: mechanism with downloadable list. | section 1: "Free Budget Spreadsheet Template" | A11 |
| Direct-intent calculator gap (lookup: /guides/property-tax-appeal (reader goal: contest assessment) and /florida-amendment-3-calculator (Florida-only)). Cluster evidence: Primary: property tax calculator 14,800 (KD 12); property taxes 22,200 (KD 72, head); smartasset property tax calculator 2,400 (brand variant). Intake cached 2026-11-15. | Create /property-tax-calculator/ targeting property tax calculator [calculator] | create new content | /property-tax-calculator/ | calculator - bill depends on assessed value, assessment ratio and local rate | interactive tool | interactive tool | unread | DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Competitors in gap intake: calculator.net, bankrate.com, nerdwallet.com, smartasset.com et al.; autocomplete only. | How do I calculate my annual property tax bill? [PAA unread - no DataForSEO key; ac 48 question completions, how pattern: how property tax calculator works, how property tax is calculated] | Annual property tax = assessed value x tax rate, where assessed value is market value x your jurisdiction assessment ratio less exemptions; at a $300,000 home, 100% ratio, $50,000 exemption and a 1.1% rate the bill is $2,750. The rate and ratio are local; the tool does not supply them. Shape: figure. | section 1: "Property Tax Calculator" (tool with opening answer above it) | A12 |

## Original request and acceptance

Turn the highest-value, safely answerable competitor keyword gaps into verifiable, official-source-backed calculators and guides, with an honest disposition for every cluster.

- **id:** REQ-1
**description:** Preserve every original cluster and keyword with an honest disposition (build / covered / deferred / dropped with reason).
**acceptance:** cluster-dispositions.json lists all 411 clusters and 473 keywords with disposition and reason; chart exclusions summarize counts.
**actionIds:** - A1
- A2
- A3
- A4
- A5
- A6
- A7
- A8
- A9
- A10
- A11
- A12
- **id:** REQ-2
**description:** Build calculators where the gap keyword is best served by a calculator, using only cited official rules and reader-entered rates (no invented rates/limits).
**acceptance:** A1-A4, A6-A10, A12 render working client-side tools whose constants match saved sources; assumptions are labeled on page.
**actionIds:** - A1
- A2
- A3
- A4
- A6
- A7
- A8
- A9
- A10
- A12
- **id:** REQ-3
**description:** Serve non-calculator gaps with the format that answers the reader question (dated guide, downloadable template).
**acceptance:** A5 date table guide and A11 downloadable budget template ship with sources and links.
**actionIds:** - A5
- A11

### Presentation — A1

**medium:** interactive tool
**placement:** Page top, directly under the opening answer
**reason:** The reader's own inputs change the answer.
**readerInputs:** - See tool inputs in brief
**interaction:** **decision:** build
**reason:** Fees, term and rate each change APR; a static table cannot cover a reader own loan
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A2

**medium:** interactive tool
**placement:** Page top, directly under the opening answer
**reason:** The reader's own inputs change the answer.
**readerInputs:** - See tool inputs in brief
**interaction:** **decision:** build
**reason:** Any price and rate; reverse mode is a different question than add mode
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A3

**medium:** interactive tool
**placement:** Page top, directly under the opening answer
**reason:** The reader's own inputs change the answer.
**readerInputs:** - See tool inputs in brief
**interaction:** **decision:** build
**reason:** Birth day and benefit type change every date; a single static table cannot answer for each reader
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A4

**medium:** interactive tool
**placement:** Page top, directly under the opening answer
**reason:** The reader's own inputs change the answer.
**readerInputs:** - See tool inputs in brief
**interaction:** **decision:** build
**reason:** Birth date changes the answer; the table alone makes readers do date arithmetic
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A5

**medium:** text + comparison table
**placement:** Page top after the opening answer
**reason:** Dates are finite and fixed; a table answers faster than inputs
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** Dates are finite and fixed; a table answers faster than inputs
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A6

**medium:** interactive tool
**placement:** Page top, directly under the opening answer
**reason:** The reader's own inputs change the answer.
**readerInputs:** - See tool inputs in brief
**interaction:** **decision:** build
**reason:** Price, rate and down payment change the payment and fee dollar amounts
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A7

**medium:** interactive tool
**placement:** Page top, directly under the opening answer
**reason:** The reader's own inputs change the answer.
**readerInputs:** - See tool inputs in brief
**interaction:** **decision:** build
**reason:** Offers, points and hold time interact; no static table can cover them
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A8

**medium:** interactive tool
**placement:** Page top, directly under the opening answer
**reason:** The reader's own inputs change the answer.
**readerInputs:** - See tool inputs in brief
**interaction:** **decision:** build
**reason:** Value, balance and cap change the limit; reader needs own numbers
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A9

**medium:** interactive tool
**placement:** Page top, directly under the opening answer
**reason:** The reader's own inputs change the answer.
**readerInputs:** - See tool inputs in brief
**interaction:** **decision:** reuse
**reason:** Reuses the existing investment island; presets change the answer, inputs vary by reader
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A10

**medium:** interactive tool
**placement:** Page top, directly under the opening answer
**reason:** The reader's own inputs change the answer.
**readerInputs:** - See tool inputs in brief
**interaction:** **decision:** reuse
**reason:** Reuses the mortgage island with term presets; reader inputs change totals
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A11

**medium:** downloadable data
**placement:** Page top after the opening answer
**reason:** The deliverable is a downloadable file; the existing /budget/ calculators already provide interactive versions
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** The deliverable is a downloadable file; the existing /budget/ calculators already provide interactive versions
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

### Presentation — A12

**medium:** interactive tool
**placement:** Page top, directly under the opening answer
**reason:** The reader's own inputs change the answer.
**readerInputs:** - See tool inputs in brief
**interaction:** **decision:** build
**reason:** Value, ratio, exemptions and rate vary by reader
**animation:** **decision:** not-useful
**reason:** Static result cards answer faster; no sequence needs motion.

## Emerging search patterns (clusters)

- APR / interest rate calculator: apr calculator 27,100; interest rate calculator 27,100 -> create /apr-calculator/ (A1)
- Sales tax calculator 90,500; mn sales tax calculator 2,400 -> create /sales-tax-calculator/ (A2)
- Social Security payment dates: december 2025 social security 33,100; ssi august schedules 18,100 -> create payment date calculator (A3)
- Full retirement age 12,100 -> create /retirement/full-retirement-age-calculator/ (A4)
- Tax deadline: tax filing deadline 110,000; when is tax day 27,100; tax dates for refund 8,100; refund from tax return 22,200 -> create dated guide (A5)
- USDA loan calculator: calculate usda mortgage 3,600; usda home loan calculator 1,600 -> create spoke (A6)
- Compare mortgage offers/quotes: 8,100+8,100+5,400+5,400+1,600+1,600 (+ mortgage quote 90,500 head) -> create comparison calculator (A7)
- Home equity loan calculator 40,500 -> create /home-equity-loan-calculator/ (A8)
- Dave Ramsey investment calculators: 24,820+18,100+18,100+ small variants -> create comparison spoke (A9); Ramsey retirement/mortgage/net-worth variants partially covered (guide) and not pursued
- 50/10-year mortgage terms: 2,900+2,900+1,900 -> create spoke (A10)
- Budget spreadsheet/template/planner: 74,000+110,000+40,500+135,000 -> create downloadable template (A11)
- Property tax calculator 14,800; property taxes 22,200 -> create /property-tax-calculator/ (A12)
- Deferred: state income-tax/salary calculators (25 clusters, ~230k combined) and state mortgage calculators (22 clusters, ~90k) pending verifiable official state data; HYSA/bad-credit-loan roundups pending verified APRs

## Exclusions

- All 411 clusters / 473 keywords have dispositions in reports/mindmap-pass/2026-12-06-keyword-gap/cluster-dispositions.json (hash in evidenceFiles). Counts: COVERED-PARTIAL 112, COVERED 104, DROP-OFFMISSION 49, DEFERRED-STATE-TAX 25, DEFERRED-OR-UNWINNABLE 24, DEFERRED-STATE-MORTGAGE 22, DROP-UNWINNABLE 20, DROP-BRAND 17, BUILD 38 clusters across A1-A12 (counts verified in readiness.md).
- Dropped: celebrity net worth (off-mission, living-person biography), insurance product heads (off-mission per brief; none has a decision-tool fit), retailer/issuer credit-card brand queries, credit karma/rocket mortgage/tax act/credit lock brand navigational, UK universal credit, income statement, real estate agent/property management/wealth management service heads, live-rate queries (mortgage/HELOC/HYSA rates; rates cannot be invented).
- Already served: fidelity aarp 401k warning (early 401k withdrawal cost; /retirement/401k-early-withdrawal-calculator/ and guides), us inflation calculator (/inflation-calculator/), salary/paycheck/tax-bracket tools live, generic mortgage calculator variants (/mortgage/ hub, PITI, amortization, extra payment, payoff, refinance, affordability), auto loan variants (/auto-loan/ hub and spokes), HYSA/savings calculators, debt payoff, credit card calculators, 401k/IRA/Roth limit guides.
- No SERP/PAA read: DataForSEO key not supplied to BUILD, rows carry serp_verdict unread. SSA pages blocked fetch (HTTP 403); SSA rules recorded from ssa.gov search summaries and must be re-verified by WRITE/AUDIT.

## New-page briefs

### A1 — /apr-calculator/

**Identity**

**title:** APR Calculator: Find the True Cost of a Loan
**pageType:** calculator
**format:** calculator - searchers want to enter loan terms and fees and get the APR (and the implied rate from a payment)
**medium:** interactive tool

**Reader and answer**

**question:** How do I calculate the APR of a loan that has fees? [PAA unread - no DataForSEO key; ac 67 question completions, what-is/how pattern: what is apr in loan calculator, how is apr calculated]
**answer:** APR is the rate that makes the present value of every scheduled payment equal the net amount financed (loan minus prepaid finance charges), per Regulation Z Appendix J; $10,000 at 6% for 36 months with a $300 fee has a $304.22 payment and an APR of about 8.06%. Shape: figure.
**placement:** section 1: "APR Calculator" (tool with opening answer above it)

**Keyword evidence**

Primary: apr calculator 27,100 (KD 57); interest rate calculator 27,100 (KD 57); head term apr 74,000 (KD 92, informational). SEMRUSH/DataForSEO gap-engine intake cached 2026-11-15 (21d old), not re-pulled. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: /compare/factor-rate-vs-interest-rate (reader goal: converting MCA factor rates to APR for business financing; different reader, no general loan APR tool). No page titled or targeting apr calculator in 941 repo pages. Existing /loan-payment-calculator/ and /credit-card-interest-calculator/ compute payments, not APR with fees. Commits: no prior commit touches /apr-calculator.

**Planned outline**

- **heading:** APR Calculator
**purpose:** Tool: amount, note rate or payment, term, prepaid fees; returns APR, payment, total finance charge
- **heading:** How APR Is Calculated
**purpose:** Actuarial method from Reg Z Appendix J in plain steps with the $10,000 worked example
- **heading:** APR vs Interest Rate
**purpose:** Why fees raise APR and when APR comparisons mislead (different terms, points)
- **heading:** Solve for the Interest Rate From a Payment
**purpose:** Second mode: enter payment, find implied rate (answers "interest rate calculator")
- **heading:** FAQs
**purpose:** PAA/autocomplete questions: is APR the same as interest rate, does APR include taxes, what is a good APR (no invented benchmarks)

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: CFPB Regulation Z 12 CFR 1026 Appendix J (eCFR, captured 2026-12-06); CFPB consumer explainer on APR vs rate (WRITE to capture). Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Inputs: loan amount, note rate (or monthly payment), term in months, prepaid finance charges (points, origination fee). Outputs: payment, APR, finance charge, rate-vs-APR gap. Constants: none beyond Reg Z method; solver is bisection on the actuarial equation, unit-tested against the $10,000 example.

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

For comparing loan offers, APR (not note rate) is the like-for-like number when terms match; when terms differ or you will repay early, compare total cost over your holding period instead. APR does not include non-finance charges. Would change if fees are refundable or the loan is open-end.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /loan-payment-calculator/
**target:** /apr-calculator/
**section:** FAQ answer on rate vs APR
**anchor:** apr calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979
- **source:** /credit-card-interest-calculator/
**target:** /apr-calculator/
**section:** How it works, APR vs interest paragraph
**anchor:** APR calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979

**Outbound internal links**

**placements:** - **source:** /apr-calculator/
**target:** /loan-payment-calculator/
**section:** Next step after APR
**anchor:** loan payment calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979
- **source:** /apr-calculator/
**target:** /compare/factor-rate-vs-interest-rate/
**section:** Factor rate to APR
**anchor:** factor rate vs interest rate
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/comparisons-business.ts
**sha256:** 72a67818d4eedee559ac0cced1dbfee01f90c6607337121ba95c71422e470c81

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A2 — /sales-tax-calculator/

**Identity**

**title:** Sales Tax Calculator: Add or Remove Tax From Any Price
**pageType:** calculator
**format:** calculator - the answer depends on the reader price and local rate
**medium:** interactive tool

**Reader and answer**

**question:** How do I add sales tax to a price, or work out the pre-tax price from a total? [PAA unread - no DataForSEO key; ac 46 question completions, how-calculate pattern: how sales tax calculate, how sales tax calculator works]
**answer:** Total = price x (1 + rate); pre-tax price = total / (1 + rate); at a 7% combined rate a $50.00 item totals $53.50, and a $107.00 receipt contains $7.00 of tax. The rate is the reader own combined state-plus-local rate. Shape: figure.
**placement:** section 1: "Sales Tax Calculator" (tool with opening answer above it)

**Keyword evidence**

Primary: sales tax calculator 90,500 (KD 55); mn sales tax calculator 2,400 (KD 16). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: /compare/sales-tax-vs-use-tax (reader goal: understand use tax) and /guides/sales-tax-holidays-guide (reader goal: save during holidays). Neither computes tax on a price. No commits touch /sales-tax-calculator.

**Planned outline**

- **heading:** Sales Tax Calculator
**purpose:** Tool: price or total, combined rate, quantity; add-tax and remove-tax modes, tax amount shown
- **heading:** How Sales Tax Is Calculated
**purpose:** Add and reverse formulas with worked examples
- **heading:** Find Your Combined Rate
**purpose:** Why state, county and city rates stack; link to the state revenue department lookup (no rate table invented)
- **heading:** Common Mistakes
**purpose:** Taxable vs exempt items, rounding per item vs per receipt, use tax
- **heading:** FAQs
**purpose:** PAA questions on rounding, exemptions, online purchases

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: State department of revenue sites (reader-entered rate; no rate table published by us); Streamlined Sales Tax Governing Board rate lookup (WRITE to capture); existing /compare/sales-tax-vs-use-tax/. Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Inputs: amount, combined rate %, mode (add/remove), quantity. Outputs: tax, total, pre-tax price. Pure arithmetic; no rates stored, so nothing can go stale; default rate field is blank-with-example (7%) labeled illustrative.

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

Use the receipt or your state revenue department combined rate; a calculator cannot know local exemptions. Walk away from the result when buying exempt categories (groceries, clothing in some states) because the taxable amount differs.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /compare/sales-tax-vs-use-tax/
**target:** /sales-tax-calculator/
**section:** Related tools
**anchor:** sales tax calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 2f2fb61d4a3b7b8d8aa594d36455a1320e4d7e57af3aa7c3f3f2a3203991f5ca
- **source:** /guides/sales-tax-holidays-guide/
**target:** /sales-tax-calculator/
**section:** How to calculate savings
**anchor:** sales tax calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/guides.ts
**sha256:** b3ad31b853817525a0c8c40ae439302d1d6ec43836a4b96a2ede9cb9c335cf65

**Outbound internal links**

**placements:** - **source:** /sales-tax-calculator/
**target:** /paycheck-calculator/
**section:** Take-home tools
**anchor:** paycheck calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979
- **source:** /sales-tax-calculator/
**target:** /compare/sales-tax-vs-use-tax/
**section:** Use tax explained
**anchor:** sales tax vs use tax
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 2f2fb61d4a3b7b8d8aa594d36455a1320e4d7e57af3aa7c3f3f2a3203991f5ca

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A3 — /social-security-payment-schedule-calculator/

**Identity**

**title:** Social Security Payment Date Calculator for 2027
**pageType:** calculator
**format:** calculator - date depends on birth day, claim date and SSI status
**medium:** interactive tool

**Reader and answer**

**question:** When will my Social Security payment arrive each month in 2027? [PAA unread - no DataForSEO key; ac 30 question completions, how/is pattern: how does social security payment schedule work, is social security payment schedule changing]
**answer:** Retirement and disability benefits are paid on the second, third or fourth Wednesday for birth days 1-10, 11-20 and 21-31; people paid on the 3rd (pre-May 1997 claims or SSI too) and SSI-only recipients (1st) move to the prior non-holiday day when the date lands on a weekend or holiday. Shape: figure.
**placement:** section 1: "Social Security Payment Date Calculator" (tool with opening answer above it)

**Keyword evidence**

Primary: december 2025 social security 33,100 (KD 39); social security and ssi august payment schedules are now available 18,100 (KD 30). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: no match for payment schedule; /guides/social-security-changes-2027 and /guides/2027-ssdi-cola cover COLA amounts not payment dates (grep for payment schedule titles: none). No commits touch the route.

**Planned outline**

- **heading:** Social Security Payment Date Calculator
**purpose:** Tool: birth day, group (Wednesday cycle / 3rd / SSI 1st), outputs all 12 2027 dates
- **heading:** How SSA Assigns Your Payment Day
**purpose:** Birth-day rule, pre-1997 and SSI exceptions, survivor rule
- **heading:** 2027 Payment Calendar
**purpose:** Table of the three Wednesday cycles plus 1st and 3rd by month
- **heading:** If Your Payment Is Late
**purpose:** What SSA says to do (verify on ssa.gov)
- **heading:** FAQs
**purpose:** PAA: can I change my date, why did I get paid early

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: SSA Knowledge Center Paying Monthly Benefits; 20 CFR 404.1807; SSA 2027 payment schedule publication (ssa.gov blocks fetch in BUILD env: WRITE/AUDIT must re-verify; see source note). Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Inputs: birth day of month, benefit type (retirement/SSDI/survivor via worker birth day, pre-1997 or SSI-too, SSI-only). Outputs: 12 dates for 2027 with holiday shifts using the 5 USC 6103 federal holiday list (rule-based, tested). Constants sourced to SSA rule; holidays computed by statute.

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

Find your birth-day group and read your 2027 dates; if SSA schedule PDF differs for a month, SSA prevails. Not for individual benefit amounts or eligibility questions.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /guides/social-security-changes-2027/
**target:** /social-security-payment-schedule-calculator/
**section:** Payment timing mention
**anchor:** Social Security payment dates
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/guides.ts
**sha256:** b3ad31b853817525a0c8c40ae439302d1d6ec43836a4b96a2ede9cb9c335cf65
- **source:** /guides/2027-ssdi-cola/
**target:** /social-security-payment-schedule-calculator/
**section:** When COLA arrives
**anchor:** payment schedule calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/guides.ts
**sha256:** b3ad31b853817525a0c8c40ae439302d1d6ec43836a4b96a2ede9cb9c335cf65

**Outbound internal links**

**placements:** - **source:** /social-security-payment-schedule-calculator/
**target:** /social-security-cola-calculator/
**section:** Amount after COLA
**anchor:** Social Security COLA calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979
- **source:** /social-security-payment-schedule-calculator/
**target:** /social-security-break-even-calculator/
**section:** Claiming age
**anchor:** break-even calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A4 — /retirement/full-retirement-age-calculator/

**Identity**

**title:** Full Retirement Age Calculator: Your Social Security Age
**pageType:** calculator
**format:** calculator - birth date gives the exact age and date
**medium:** interactive tool

**Reader and answer**

**question:** What is my full retirement age for Social Security, and what happens if I claim earlier? [PAA unread - no DataForSEO key; ac 71 question completions, what/how/is pattern: how is full retirement age determined, is full retirement age 67 or 70]
**answer:** Born 1943-1954 it is 66, rising two months per birth year to 66 and 10 months for 1959, and 67 for 1960 or later; the calculator returns your age and the calendar month you reach it. Shape: figure.
**placement:** section 1: "Full Retirement Age Calculator" (tool with opening answer above it)

**Keyword evidence**

Primary: full retirement age 12,100 (KD 42). Intake cached 2026-11-15; ac 71 question completions (how is full retirement age determined, is full retirement age 67 or 70). Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: /guides/ideal-retirement-age-for-your-health and /guides/average-retirement-savings-by-age match only on phrase retirement age; /retirement/social-security-retirement-calculator estimates benefit, not FRA. No FRA tool.

**Planned outline**

- **heading:** Full Retirement Age Calculator
**purpose:** Tool: birth date, returns FRA and date, earliest age 62 and age 70 months
- **heading:** Full Retirement Age by Birth Year
**purpose:** SSA table
- **heading:** Claiming Before or After Full Retirement Age
**purpose:** Early reduction and delayed credit rules as published by SSA (cite, no invented percentages)
- **heading:** Born on the 1st or January 1
**purpose:** SSA edge cases
- **heading:** FAQs
**purpose:** PAA: is FRA 67 or 70, does FRA change

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: SSA Normal Retirement Age table; SSA Benefits Planner (ssa.gov blocks fetch in BUILD env: WRITE/AUDIT must re-verify, see source note). Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Inputs: birth date. Outputs: FRA (years and months), FRA date, age 62 date, age 70 date; edge cases for 1st-of-month and Jan 1 births per SSA.

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

Use your FRA as the anchor for the claiming decision; claiming earlier permanently reduces and later increases your monthly benefit per SSA, and the right age depends on health, other income and spouse benefits. Not a recommendation to claim at a given age.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /social-security-break-even-calculator/
**target:** /retirement/full-retirement-age-calculator/
**section:** How it works, FRA mention
**anchor:** full retirement age calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979
- **source:** /retirement/social-security-retirement-calculator/
**target:** /retirement/full-retirement-age-calculator/
**section:** FAQ on FRA
**anchor:** full retirement age calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/spokes-retirement.ts
**sha256:** 36eeedbb94be6fd593eb42b98638cd38b9af0d9c67ea9a391bfa82bfc1a2a4da

**Outbound internal links**

**placements:** - **source:** /retirement/full-retirement-age-calculator/
**target:** /social-security-break-even-calculator/
**section:** Compare claiming ages
**anchor:** Social Security break-even calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979
- **source:** /retirement/full-retirement-age-calculator/
**target:** /retirement/social-security-retirement-calculator/
**section:** Estimate benefit
**anchor:** retirement calculator with Social Security
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/spokes-retirement.ts
**sha256:** 36eeedbb94be6fd593eb42b98638cd38b9af0d9c67ea9a391bfa82bfc1a2a4da

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A5 — /guides/tax-filing-deadline-2027/

**Identity**

**title:** Tax Filing Deadline 2027: Dates for 2026 Returns
**pageType:** guide
**format:** article
**medium:** text + comparison table

**Reader and answer**

**question:** When is the tax filing deadline for my 2026 return, and what if I need more time? [PAA unread - no DataForSEO key; ac 48 question completions, when/how/is pattern: how to extend tax filing deadline, is tax filing deadline extended]
**answer:** Individual 2026 returns are due Thursday, April 15, 2027 (the IRS rule is April 15, moved to the next business day if it falls on a weekend or legal holiday); Form 4868 extends filing to Friday, October 15, 2027 but not payment. Shape: figure.
**placement:** section 1: "Tax Filing Deadline for 2026 Returns"

**Keyword evidence**

Primary: tax filing deadline 110,000 (KD 57); when is tax day 27,100 (KD 41); tax dates for refund 8,100 (KD 45); refund from tax return 22,200 (KD 66). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: /guides/2027-tax-brackets-projected matches only on tax 2027 (reader goal: projected brackets). No guide covers deadlines (title grep found none). Past charts: none. No commits touch the route.

**Planned outline**

- **heading:** Tax Filing Deadline for 2026 Returns
**purpose:** Direct answer plus the date table (file, pay, extension, estimated payments)
- **heading:** Key Dates Table
**purpose:** Return, extension, quarterly estimated payment dates for 2027 derived from IRS rules
- **heading:** What Happens If You Miss the Deadline
**purpose:** Failure-to-file and failure-to-pay penalties from IRS (WRITE to capture exact figures)
- **heading:** When the Date Moves
**purpose:** Weekend, holiday, disaster and military relief per IRS
- **heading:** Refund Timing
**purpose:** What IRS says about refund timing and where to check
- **heading:** FAQs
**purpose:** PAA

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: IRS When to file (captured 2026-12-06); IRS Form 4868 and penalty pages (WRITE to capture). Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Static dates table with 3-scenario model: file on time, extension with payment, late; penalty arithmetic on a reader-chosen balance via a tiny inline estimator is NOT built (table is finite). 2027 dates derived from rule and labeled so.

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

Mark April 15, 2027 for filing and paying; an extension buys time to file only. Walk away from extending only to avoid owing: interest and penalties still accrue on unpaid tax.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /tax-bracket-calculator/
**target:** /guides/tax-filing-deadline-2027/
**section:** FAQ, filing timing
**anchor:** tax filing deadline 2027
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979
- **source:** /paycheck-calculator/
**target:** /guides/tax-filing-deadline-2027/
**section:** FAQ on withholding and refunds
**anchor:** tax deadline
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979

**Outbound internal links**

**placements:** - **source:** /guides/tax-filing-deadline-2027/
**target:** /guides/2026-tax-brackets/
**section:** Brackets for the return
**anchor:** 2026 tax brackets
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/guides.ts
**sha256:** b3ad31b853817525a0c8c40ae439302d1d6ec43836a4b96a2ede9cb9c335cf65
- **source:** /guides/tax-filing-deadline-2027/
**target:** /tax-bracket-calculator/
**section:** Estimate what you owe
**anchor:** tax bracket calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A6 — /mortgage/usda-loan-calculator/

**Identity**

**title:** USDA Loan Calculator: Payment With Guarantee Fees
**pageType:** calculator
**format:** calculator - payment depends on price, rate, term and USDA fees
**medium:** interactive tool

**Reader and answer**

**question:** What would my monthly payment be on a USDA home loan? [PAA unread - no DataForSEO key; ac 38 question completions, how/what pattern: how usda loan calculator works, how much usda loan do i qualify for calculator]
**answer:** A USDA guaranteed loan charges a 1.00% upfront guarantee fee (financeable) and a 0.35% annual fee for FY 2027 per USDA bulletin; on a $250,000 loan the upfront fee is $2,500 and the annual fee is about $73 a month, added to principal, interest, taxes and insurance. Shape: figure.
**placement:** section 1: "USDA Loan Calculator" (tool with opening answer above it)

**Keyword evidence**

Primary: calculate usda mortgage 3,600 (KD 53); usda home loan calculator 1,600 (KD 50). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: /compare/usda-loan-vs-fha-loan is a comparison (reader goal: choose between loans), not a payment tool. Mortgage hub has FHA and VA calculators but no USDA. No commits touch the route.

**Planned outline**

- **heading:** USDA Loan Calculator
**purpose:** Tool: price, down payment, rate, term, tax, insurance; shows financed fee and annual fee
- **heading:** USDA Guarantee Fees
**purpose:** FY 2027 fees from the USDA bulletin and how annual fee is computed
- **heading:** Who Qualifies
**purpose:** Eligibility basics from USDA (cite; no invented income limits)
- **heading:** USDA vs FHA vs Conventional
**purpose:** Link to existing comparison
- **heading:** FAQs
**purpose:** PAA

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: USDA Rural Development SFH Guaranteed bulletins FY2026 and FY2027 (captured 2026-12-06); rd.usda.gov program page (blocked in BUILD env: WRITE to re-verify eligibility text). Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Inputs: price, down payment (0 allowed), rate, term, property tax, insurance. Outputs: payment with fees, upfront fee financed, annual fee monthly. Constants 1.00% / 0.35% sourced to the FY2027 bulletin; annual fee uses average annual balance method NOT assumed: WRITE must verify how USDA computes annual fee and state the approximation used.

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

Compare the USDA payment with FHA and conventional using the same price; USDA wins when low mortgage-insurance cost and eligibility fit, and loses when location or income limits exclude you. Fees can change each fiscal year.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /compare/usda-loan-vs-fha-loan/
**target:** /mortgage/usda-loan-calculator/
**section:** Related tools
**anchor:** USDA loan calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 2f2fb61d4a3b7b8d8aa594d36455a1320e4d7e57af3aa7c3f3f2a3203991f5ca
- **source:** /mortgage/fha-calculator/
**target:** /mortgage/usda-loan-calculator/
**section:** Compare with other loans
**anchor:** USDA loan calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4

**Outbound internal links**

**placements:** - **source:** /mortgage/usda-loan-calculator/
**target:** /mortgage/fha-calculator/
**section:** Compare payments
**anchor:** FHA loan calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4
- **source:** /mortgage/usda-loan-calculator/
**target:** /mortgage/va-loan-calculator/
**section:** Zero down options
**anchor:** VA loan calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A7 — /mortgage/compare-mortgage-offers-calculator/

**Identity**

**title:** Compare Mortgage Offers: Rate, Points and Fees Side by Side
**pageType:** calculator
**format:** calculator - the better offer depends on how long the reader keeps the loan
**medium:** interactive tool

**Reader and answer**

**question:** How do I compare two or three mortgage offers to see which costs less? [PAA unread - no DataForSEO key; ac 33 question completions, how-to-compare pattern: how to compare mortgage rates, how compare mortgage offers calculator]
**answer:** Compare monthly payment, upfront cash, and total cost over the years you will keep the loan: the lower-rate offer with more points wins only if you hold it past the break-even month (upfront cost difference / monthly payment difference). Shape: pick with its boundary.
**placement:** section 1: "Compare Mortgage Offers Calculator" (tool with opening answer above it)

**Keyword evidence**

Primary: compare home loan offers 8,100 (KD 80); compare mortgage rates 8,100 (KD 86); compare loan mortgage quote 5,400 (KD 65); mortgage quotation 5,400 (KD 78); mortgage comparison 1,600 (KD 74); compare mortgage interest rates 1,600 (KD 88); mortgage quote 90,500 (KD 91, head). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: /compare/fixed-vs-arm-mortgage and /guides/mortgage-mistakes-before-applying differ (product choice, application mistakes). /mortgage/refinance-calculator covers one refinance offer vs current loan. No multi-offer comparison tool. No commits touch the route.

**Planned outline**

- **heading:** Compare Mortgage Offers Calculator
**purpose:** Tool: up to 3 offers (amount, rate, term, points, lender fees), years to keep loan
- **heading:** How to Read Loan Estimates
**purpose:** CFPB Loan Estimate fields to copy into the tool
- **heading:** Break-Even Month
**purpose:** Formula and worked example
- **heading:** When the Lower Rate Is Not Cheaper
**purpose:** Counterexample: short hold, points not refunded
- **heading:** FAQs
**purpose:** PAA

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: CFPB Loan Estimate explainer and form (WRITE to capture); CFPB ask-cfpb on points and lender credits (WRITE to capture). Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Inputs per offer: loan amount, rate, term, discount points, other upfront fees, lender credit; global: years before sale/refi. Outputs: payment, cash to close difference, total cost at horizon, break-even month between each pair. No rates are supplied by us.

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

Pick the offer with the lowest total cost at the horizon you honestly expect, not the lowest rate; if you may sell or refinance within the break-even month, take the lower-upfront-cost offer.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /mortgage/refinance-calculator/
**target:** /mortgage/compare-mortgage-offers-calculator/
**section:** Comparing lender offers
**anchor:** compare mortgage offers
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4
- **source:** /mortgage/closing-cost-calculator/
**target:** /mortgage/compare-mortgage-offers-calculator/
**section:** Closing cost FAQ
**anchor:** mortgage offer comparison calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4

**Outbound internal links**

**placements:** - **source:** /mortgage/compare-mortgage-offers-calculator/
**target:** /mortgage/closing-cost-calculator/
**section:** Estimate fees
**anchor:** closing cost calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4
- **source:** /mortgage/compare-mortgage-offers-calculator/
**target:** /mortgage/amortization-schedule/
**section:** See interest by year
**anchor:** mortgage amortization calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A8 — /home-equity-loan-calculator/

**Identity**

**title:** Home Equity Loan Calculator: How Much Can You Borrow?
**pageType:** calculator
**format:** calculator - borrowing limit and payment depend on value, balance and lender CLTV cap
**medium:** interactive tool

**Reader and answer**

**question:** How much can I borrow with a home equity loan and what will the payment be? [PAA unread - no DataForSEO key; ac 37 question completions, how/what pattern: how much home equity loan can i get]
**answer:** Maximum loan = home value x lender combined loan-to-value cap minus your mortgage balance; at a 80% cap, a $400,000 home with a $250,000 balance supports $70,000, and the fixed payment follows from rate and term. The cap is lender-set; 80% is an adjustable assumption. Shape: figure.
**placement:** section 1: "Home Equity Loan Calculator" (tool with opening answer above it)

**Keyword evidence**

Primary: home equity loan calculator 40,500 (KD 68). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: /compare/home-equity-loan-vs-personal-loan and /compare/heloc-vs-home-equity-loan are comparisons; /heloc-calculator/ models a variable line of credit (draw/repay), not a fixed-rate lump-sum loan. No home equity loan calculator. No commits touch the route.

**Planned outline**

- **heading:** Home Equity Loan Calculator
**purpose:** Tool: value, balance, CLTV cap, rate, term, fees
- **heading:** How Borrowing Limits Work
**purpose:** CLTV formula; CFPB explanation of home equity borrowing
- **heading:** Fixed Payment and Total Interest
**purpose:** Amortization of the fixed loan
- **heading:** Home Equity Loan vs HELOC
**purpose:** Link to /heloc-calculator/ and comparison
- **heading:** FAQs
**purpose:** PAA; risk that home secures the loan (CFPB)

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: CFPB home equity loan and HELOC consumer guidance (WRITE to capture); lender CLTV caps vary (stated as assumption). Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Inputs: home value, mortgage balance, max CLTV % (default 80, editable), rate, term, closing costs. Outputs: max loan, payment, total interest, equity left. Fixed-rate amortization only; no rates supplied.

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

Borrow only what the payment and your plan justify even if the cap allows more; the home is collateral, so walk away if the borrowing is for spending that does not build value or cash flow.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /heloc-calculator/
**target:** /home-equity-loan-calculator/
**section:** FAQ on fixed-rate alternative
**anchor:** home equity loan calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979
- **source:** /compare/heloc-vs-home-equity-loan/
**target:** /home-equity-loan-calculator/
**section:** Related tools
**anchor:** home equity loan calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 2f2fb61d4a3b7b8d8aa594d36455a1320e4d7e57af3aa7c3f3f2a3203991f5ca

**Outbound internal links**

**placements:** - **source:** /home-equity-loan-calculator/
**target:** /heloc-calculator/
**section:** Variable-rate line
**anchor:** HELOC calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/calculators.ts
**sha256:** 8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979
- **source:** /home-equity-loan-calculator/
**target:** /compare/home-equity-loan-vs-personal-loan/
**section:** Alternatives
**anchor:** home equity loan vs personal loan
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 2f2fb61d4a3b7b8d8aa594d36455a1320e4d7e57af3aa7c3f3f2a3203991f5ca

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A9 — /investing/dave-ramsey-investment-calculator/

**Identity**

**title:** Dave Ramsey Investment Calculator: 12% vs Realistic Returns
**pageType:** calculator
**format:** calculator - reader enters contributions and sees 12% beside lower return scenarios
**medium:** interactive tool

**Reader and answer**

**question:** What would my investments grow to at Dave Ramsey 12% return, and is that realistic? [PAA unread - no DataForSEO key; ac 37 question completions, how/is pattern]
**answer:** At 12% a steady $500 a month for 30 years grows to about $1.75 million; at 7% it is about $0.61 million, so the 12% assumption nearly triples the result (tool computes exact values for your inputs). Ramsey publishes 12% as his assumption; this site does not endorse it as a forecast. Shape: figure with condition.
**placement:** section 1: "Dave Ramsey Investment Calculator" (tool with opening answer above it)

**Keyword evidence**

Primary: dave ramsey investment calculator 24,820 (22,200 head); ramsey invest calc 18,100; ramsey investment calculator 18,100; dave ramsey investment calc 480; ramsey compound interest calculator 480; dave ramsey compound interest calculator 480. Intake cached 2026-11-15. Brand-adjacent: independent comparison, not the Ramsey Solutions tool. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: /guides/dave-ramsey-12-percent-investment-return-explained (reader goal: understand whether 12% is realistic; match 1.0). It is a guide, with no interactive calculator at 12% presets. Calculator spoke complements, does not duplicate; guide gets an inbound link. Brand rule: credible independent page exists. No commits touch the route.

**Planned outline**

- **heading:** Dave Ramsey Investment Calculator
**purpose:** Tool: monthly amount, years, starting balance, return presets 12% / 10% / 7% / custom
- **heading:** What the 12% Assumption Is
**purpose:** Attribution to Ramsey Solutions and why we compare it (cite existing guide)
- **heading:** 12% vs Historical Returns
**purpose:** Scenario table; S&P 500 historical figures from a primary source (WRITE to capture)
- **heading:** Walk-Away Counterexample
**purpose:** When planning on 12% is unsafe: fixed retirement date
- **heading:** FAQs
**purpose:** PAA

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: Ramsey Solutions published investment calculator assumption (WRITE to capture and attribute); S&P Dow Jones Indices or Federal Reserve data for historical returns (WRITE to capture); existing /guides/dave-ramsey-12-percent-investment-return-explained/. Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Pre-configured spoke of the existing investment/compound interest island with presets; no new engine. $500/month figures computed with the site engine at build time (WRITE: ground-truth script).

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

Plan with a range that includes a conservative return, and treat 12% as an upside case; if your retirement date is fixed, the 12% case should not be the only number you save against.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /guides/dave-ramsey-12-percent-investment-return-explained/
**target:** /investing/dave-ramsey-investment-calculator/
**section:** Try it yourself
**anchor:** Dave Ramsey investment calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/guides.ts
**sha256:** b3ad31b853817525a0c8c40ae439302d1d6ec43836a4b96a2ede9cb9c335cf65
- **source:** /investing/compound-interest-calculator/
**target:** /investing/dave-ramsey-investment-calculator/
**section:** Related calculators
**anchor:** Ramsey 12% investment calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/spokes-investing.ts
**sha256:** 261df22159498f2454db0fda10c71c4a702d377717a5d292ce11d1f6ebc3bcef

**Outbound internal links**

**placements:** - **source:** /investing/dave-ramsey-investment-calculator/
**target:** /guides/dave-ramsey-12-percent-investment-return-explained/
**section:** Background
**anchor:** 12% return explained
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/guides.ts
**sha256:** b3ad31b853817525a0c8c40ae439302d1d6ec43836a4b96a2ede9cb9c335cf65
- **source:** /investing/dave-ramsey-investment-calculator/
**target:** /investing/compound-interest-calculator/
**section:** Custom rate
**anchor:** compound interest calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/spokes-investing.ts
**sha256:** 261df22159498f2454db0fda10c71c4a702d377717a5d292ce11d1f6ebc3bcef

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A10 — /mortgage/50-year-mortgage-calculator/

**Identity**

**title:** 50-Year Mortgage Calculator: Payment and Total Interest
**pageType:** calculator
**format:** calculator - payment and total interest depend on rate and term
**medium:** interactive tool

**Reader and answer**

**question:** How much lower is the payment on a 50-year mortgage, and how much more interest do I pay? [PAA unread - no DataForSEO key; ac 19 question completions, can/is pattern: can you get a 50 year mortgage, is there a 50 year mortgage]
**answer:** At an illustrative 6.5%, stretching a $400,000 loan from 30 to 50 years lowers the payment about 11% ($2,528 to $2,255) but raises total interest about 87% ($510,178 to $952,921); the calculator shows exact figures at the rate you enter. Shape: figure.
**placement:** section 1: "50-Year Mortgage Calculator" (tool with opening answer above it)

**Keyword evidence**

Primary: 50 year mortgage calculator 2,900 (KD 75); 10 year mortgage calculator 2,900 (KD 77); 50 year home loan calculator 1,900 (KD 68). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: no 50-year page (lookup found none); /compare/15-year-vs-30-year-mortgage compares two terms; /guides/40-year-mortgage-explained covers 40 years. Spoke of mortgage hub adds the 50-year case and 10-year. No commits touch the route.

**Planned outline**

- **heading:** 50-Year Mortgage Calculator
**purpose:** Tool: amount, rate, term selector 10/15/20/30/40/50, side-by-side
- **heading:** 50-Year vs 30-Year vs 15-Year
**purpose:** Scenario table at an illustrative rate
- **heading:** Availability and Qualified Mortgage Rules
**purpose:** Whether 50-year loans are Qualified Mortgages per CFPB/regs (WRITE to verify before stating)
- **heading:** When a Longer Term Hurts
**purpose:** Counterexample
- **heading:** FAQs
**purpose:** PAA

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: CFPB/Regulation Z qualified mortgage term limit (WRITE to capture exact text); existing /guides/40-year-mortgage-explained/. Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Pre-configured spoke of the mortgage island with term presets; no rates supplied (illustrative rate labeled; reader edits).

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

A longer term lowers the payment but costs far more interest; use it only if the payment is the binding constraint, and compare against a lower-priced home or a larger down payment first.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /compare/15-year-vs-30-year-mortgage/
**target:** /mortgage/50-year-mortgage-calculator/
**section:** Related tools
**anchor:** 50-year mortgage calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 2f2fb61d4a3b7b8d8aa594d36455a1320e4d7e57af3aa7c3f3f2a3203991f5ca
- **source:** /mortgage/affordability-calculator/
**target:** /mortgage/50-year-mortgage-calculator/
**section:** FAQ on term length
**anchor:** 50-year mortgage calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4

**Outbound internal links**

**placements:** - **source:** /mortgage/50-year-mortgage-calculator/
**target:** /compare/15-year-vs-30-year-mortgage/
**section:** Compare terms
**anchor:** 15-year vs 30-year mortgage
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 2f2fb61d4a3b7b8d8aa594d36455a1320e4d7e57af3aa7c3f3f2a3203991f5ca
- **source:** /mortgage/50-year-mortgage-calculator/
**target:** /mortgage/extra-payment-calculator/
**section:** Cut interest
**anchor:** mortgage extra payment calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A11 — /templates/budget-spreadsheet-template/

**Identity**

**title:** Free Budget Spreadsheet Template for Excel and Google Sheets
**pageType:** template
**format:** template
**medium:** downloadable data

**Reader and answer**

**question:** How do I make a budget spreadsheet, and where can I get a free template? [PAA unread - no DataForSEO key; ac 36 question completions, how-to pattern: how to make a simple budget spreadsheet, how to create a budget spreadsheet]
**answer:** Download the free CSV, open it in Excel or Google Sheets, enter take-home income and each category, and the sheet totals spending and the amount left; the page walks through a 50/30/20 starting split. Shape: mechanism with downloadable list.
**placement:** section 1: "Free Budget Spreadsheet Template"

**Keyword evidence**

Primary: create a budget spreadsheet 74,000 (KD 70); best free budget templates 110,000 (KD 58); budget planner 40,500 (KD 43); how to create a budget 135,000 (KD 65). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: no match (coverage lookup found no budget template/spreadsheet page); /guides/how-to-make-a-budget covers method, not a file; /budget/ calculators compute, not a spreadsheet. Template route exists (templates.ts, scripts/build_templates.py). No commits touch the route.

**Planned outline**

- **heading:** Free Budget Spreadsheet Template
**purpose:** Download button, what is in the file, how to open in Excel and Google Sheets
- **heading:** Set Up Your Budget in 5 Steps
**purpose:** Income, fixed costs, variable costs, goals, review
- **heading:** Starting Splits
**purpose:** 50/30/20 and zero-based, linking to existing calculators
- **heading:** Common Budget Mistakes
**purpose:** Irregular expenses, forgetting annual bills
- **heading:** FAQs
**purpose:** PAA

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: Existing site budget calculators (/budget/); BLS Consumer Expenditure Survey for reference categories (WRITE to capture); no invented benchmarks. Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

CSV generated by scripts/build_templates.py (standard library) with formula-bearing cells for totals; categories and columns specified in WRITE; verified by opening and recomputing. No xlsx dependency.

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

Start with the simplest sheet you will actually update monthly; if your income varies, budget from your lowest recent month. A spreadsheet will not fix overspending by itself.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /guides/how-to-make-a-budget/
**target:** /templates/budget-spreadsheet-template/
**section:** Next step
**anchor:** budget spreadsheet template
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/guides.ts
**sha256:** b3ad31b853817525a0c8c40ae439302d1d6ec43836a4b96a2ede9cb9c335cf65
- **source:** /budget/monthly-budget-calculator/
**target:** /templates/budget-spreadsheet-template/
**section:** Prefer a file?
**anchor:** free budget template
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/spokes-budget.ts
**sha256:** f1e645de7cf847ebd78606b7d292217c348214d8df3b207f5b1723c522aa0117

**Outbound internal links**

**placements:** - **source:** /templates/budget-spreadsheet-template/
**target:** /budget/50-30-20-budget-calculator/
**section:** Starting split
**anchor:** 50/30/20 budget calculator
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/spokes-budget.ts
**sha256:** f1e645de7cf847ebd78606b7d292217c348214d8df3b207f5b1723c522aa0117
- **source:** /templates/budget-spreadsheet-template/
**target:** /budget/zero-based-budget-calculator/
**section:** Zero-based method
**anchor:** zero-based budget
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/spokes-budget.ts
**sha256:** f1e645de7cf847ebd78606b7d292217c348214d8df3b207f5b1723c522aa0117

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

### A12 — /property-tax-calculator/

**Identity**

**title:** Property Tax Calculator: Estimate Your Annual Bill
**pageType:** calculator
**format:** calculator - bill depends on assessed value, assessment ratio and local rate
**medium:** interactive tool

**Reader and answer**

**question:** How do I calculate my annual property tax bill? [PAA unread - no DataForSEO key; ac 48 question completions, how pattern: how property tax calculator works, how property tax is calculated]
**answer:** Annual property tax = assessed value x tax rate, where assessed value is market value x your jurisdiction assessment ratio less exemptions; at a $300,000 home, 100% ratio, $50,000 exemption and a 1.1% rate the bill is $2,750. The rate and ratio are local; the tool does not supply them. Shape: figure.
**placement:** section 1: "Property Tax Calculator" (tool with opening answer above it)

**Keyword evidence**

Primary: property tax calculator 14,800 (KD 12); property taxes 22,200 (KD 72, head); smartasset property tax calculator 2,400 (brand variant). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/).

**SERP and questions**

DataForSEO key not provided to BUILD (serp.py batch made 0 calls); SERP unread. Autocomplete question sweep saved to research/ac/. Competing pages (from gap intake competitor set): calculator.net, bankrate.com, nerdwallet.com, smartasset.com, fidelity.com, ramseysolutions.com as relevant. Opportunity: tool plus plain explanation with primary-source method; limit: SERP shape unverified, and PAA not captured.

**Why a new page**

lookup: /guides/property-tax-appeal (reader goal: contest assessment) and /florida-amendment-3-calculator (Florida-only). No general property tax calculator. State/city (NYC) variants deferred. No commits touch the route.

**Planned outline**

- **heading:** Property Tax Calculator
**purpose:** Tool: market value, assessment ratio, exemptions, rate as % or mills, escrow monthly
- **heading:** How Property Tax Is Calculated
**purpose:** Formula, mills explained
- **heading:** Find Your Local Rate
**purpose:** Where to find rate and ratio (county assessor, tax bill); no rate table invented
- **heading:** Why Your Bill Changes
**purpose:** Reassessment, caps, levies
- **heading:** FAQs
**purpose:** PAA

**Contribution and evidence**

Decision gap: reader cannot get the answer on-site today. Evidence basis: calculated/modeled from cited primary rules; no hands-on testing claimed. Primary sources: County assessor / state department of revenue explanations (WRITE to capture two primary examples); existing /guides/property-tax-appeal/. Five-signal plan: P1 number+unit hook from the answer above; top-half 180-240 word 3-scenario model with table and walk-away counterexample; matched calculator link; Publisher's Take registered via mindmap-tracks.py. Check date 2026-12-06.

**Tables, tools or visuals**

Inputs: market value, assessment ratio %, exemptions, rate (percent or mills), optional annual increase. Outputs: annual bill, monthly escrow, 5-year projection if increase entered. Pure arithmetic, no stored rates.

**Testing and review**

Site _experience.md section G licenses testing of products/apps/models only; none are tested here, so ordinary (non-TESTED) presentation. Attribution: 'In our internal calculation we modeled three scenarios' only where the model is run and saved; no first-person testing claim. YMYL finance: content-review profile HIGH-floor claims reviewed independently; no individualized advice; professional review not required (no medical/legal dosing).

**Planned takeaway**

Use the numbers on your own tax bill for rate and ratio; if the estimate and bill differ, look for exemptions or levies the formula omits, and consider an appeal only if assessed value exceeds market value.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /guides/property-tax-appeal/
**target:** /property-tax-calculator/
**section:** Estimate your bill first
**anchor:** property tax calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/guides.ts
**sha256:** b3ad31b853817525a0c8c40ae439302d1d6ec43836a4b96a2ede9cb9c335cf65
- **source:** /mortgage/piti-calculator/
**target:** /property-tax-calculator/
**section:** Property tax input help
**anchor:** property tax calculator
**purpose:** Reader moves to the dedicated tool/answer
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4

**Outbound internal links**

**placements:** - **source:** /property-tax-calculator/
**target:** /mortgage/piti-calculator/
**section:** Add to mortgage payment
**anchor:** mortgage calculator with taxes and insurance
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/spokes-mortgage.ts
**sha256:** 428775bdebd02070290c4bd4451d388efd49a9d468ebf45f62f4eb6e96f3eed4
- **source:** /property-tax-calculator/
**target:** /guides/property-tax-appeal/
**section:** Contest the assessment
**anchor:** property tax appeal
**purpose:** Reader continues to the related existing page
**inspection:** **path:** src/data/guides.ts
**sha256:** b3ad31b853817525a0c8c40ae439302d1d6ec43836a4b96a2ede9cb9c335cf65

**Technical and measurement scope**

Canonical self-referential via BaseLayout; add route to sitemap and IndexNow list after live verify; JSON-LD WebApplication/FAQPage/Article via existing templates; measurement: growth.json with not-yet-published status, age-matched comparator, GSC baseline unavailable (new route), day-28/56 windows.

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-06-keyword-gap/readiness.md) |

Approve this plan to start the listed content work?
