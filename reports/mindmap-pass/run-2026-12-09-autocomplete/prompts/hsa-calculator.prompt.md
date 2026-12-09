# ROW PROMPT (data only) — hsa-calculator

route: /hsa-calculator/   page type: calculator hub entry (JSON keys per the output contract)
medium: interactive tool → interactive tool   register: operator   page type: explainer / calculator page (floor 1,200 body words: intro + howItWorks + sections + FAQs; tables are data)
primary keyword: hsa calculator (also: hsa tax savings calculator, hsa contribution calculator, hsa growth calculator)
reader question: "How much will an HSA save me in taxes and grow to?" [verb-only - no PAA (SERP unread); ac 174/174 hsa-calculator completions, dominant: tax savings, contribution, growth, withdrawal]
answer: the 2026 HSA limit is $4,400 self-only or $8,750 family (+$1,000 at 55+); the saving equals contribution x (federal marginal rate + 7.65% FICA when payroll-deducted + state rate); the balance compounds for qualified medical use. introText paragraph one is the answer sentence with a figure and unit; paragraph two is the worked example (self-only $4,400, 22% bracket, payroll, no state tax: $1,304.60 saved the first year, 29.65% of the contribution).
answer placement: section 1 "Your HSA Tax Savings and Balance" (it also holds the top-half model below).
howItWorksHeading: "How the HSA Tax Saving Is Calculated"

## The calculator (describe only what it does)
Inputs: coverage (self-only, family; default self-only); age 55 or older (default no); yearly contribution (default $4,400; capped at the 2026 limit, the page says so); federal marginal bracket (10, 12, 22, 24, 32, 35, 37%; default 22%); state income tax rate (default 0%; enter 0 if the state does not follow federal HSA rules); payroll deduction or self-deposit (default payroll); expected yearly return (default 7%); years of contributions (default 20).
Outputs: first-year tax saving (federal, FICA, state), total saving over the period, HSA balance after the period if nothing is withdrawn, a comparison with a taxable account (same net cost, same return, 15% tax on gains at the end), and a "half spent on bills, half invested" balance, shown as bars.
Method: saving = contribution x (federal rate + state rate + 7.65% when payroll-deducted). Balance assumes the full contribution at the start of each year and annual compounding, no withdrawals. The taxable comparison invests contribution minus first-year saving each year.
Assumptions the page must state: 2026 limits; FICA saving only on payroll (section 125 cafeteria plan) deductions and Social Security's 6.2% stops above the $184,500 wage base (not modeled; above it the FICA saving is only 1.45%); employer contributions are not modeled; investment fees and the 15% gains-tax rate are assumptions; some states do not follow federal HSA treatment, so the state rate is the reader's input; not tax or medical advice.

## CLOSED FACT LIST — every number or rule the page may state. Anything not on this list, you do not know.
Sources (checked 2026-12-09): IRS Publication 969 https://www.irs.gov/publications/p969 (the saved edition is the 2025 edition; its tip states the 2026 limits, so cite the 2026 limits as "IRS Publication 969 lists..."); IRS Publication 15 (2026) https://www.irs.gov/publications/p15; California Franchise Tax Board 2025 Schedule CA (540) instructions https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html.
2026 HSA contribution limits (Pub 969 tip): $4,400 self-only HDHP coverage; $8,750 family HDHP coverage. Age 55 or older at year end: limit increased by $1,000 (so $5,400 self-only; each eligible spouse adds the $1,000 to their own HSA).
2026 HDHP (high deductible health plan) rules (Pub 969): minimum annual deductible $1,700 self-only, $3,400 family; maximum annual deductible and other out-of-pocket expenses $8,500 self-only, $17,000 family.
Once enrolled in Medicare the HSA contribution limit is zero (Pub 969).
Qualified medical expenses include those of you, your spouse and all dependents you claim (Pub 969); this holds even if the spouse is not on your insurance, and the expenses must be incurred after the HSA is established.
Withdrawals not used for qualified medical expenses are included in income and subject to an additional 20% tax (Pub 969). Employer contributions through a cafeteria plan may be excluded from income; earnings are tax free; distributions are tax free for qualified medical expenses.
FICA: Pub 15 states HSA contributions made under a salary reduction arrangement in a section 125 cafeteria plan aren't wages and aren't subject to employment taxes or withholding. Direct deposits you make yourself and deduct on your return do not avoid FICA. FICA = 6.2% Social Security (wage base $184,500 in 2026) + 1.45% Medicare = 7.65%.
California (FTB 2025 Schedule CA instructions): federal law allows a deduction for HSA contributions but California law does not conform; employer HSA contributions (W-2 box 12 code W) are added back to California income; HSA interest and earnings are taxable in the year earned. No other state's HSA treatment has been verified for this page: do not name other states.
Per paycheck: $4,400 / 26 = $169.23 biweekly; $4,400 / 24 = $183.33 twice monthly; $8,750 / 26 = $336.54 biweekly.
Model outputs (calculated by our script, 20 years, 7% return, start-of-year contributions, 15% tax on taxable gains):
- Scenario A self-only $4,400, 22% bracket, payroll, 0% state: saving $1,304.60 a year (29.65%); $26,092 over 20 years; HSA balance $193,006.78; net cost $3,095.40 a year; taxable account after tax $124,699.43; HSA ahead by $68,307.35.
- Scenario B family $8,750, 24% bracket, 5% state, payroll: saving $3,206.88 a year (36.65%); $64,137.50 over 20 years; HSA balance $383,820.30; net cost $5,543.12 a year; taxable after tax $223,307.01; HSA ahead by $160,513.29.
- Scenario C self-only $4,400, 22% bracket, direct deposit, 0% state: saving $968.00 a year (22%); $19,360 over 20 years; HSA balance $193,006.78; net cost $3,432 a year; taxable after tax $138,259.49; HSA ahead by $54,747.28.
- Counterexample D: at 0% return the 20-year balance is $88,000, which equals contributions; the $26,092 total saving exists only if the money is spent on qualified medical costs or left invested.
- Half spent on bills and half invested (scenario A inputs): balance $96,503.39 after 20 years.
The tax saving in scenarios A and C differs by $336.60 a year, which is the FICA saving (7.65% of $4,400).

## Top-half model (section 1, 180 to 240 words)
Section 1 heading "Your HSA Tax Savings and Balance". Open with its answer sentence (the saving formula and the $4,400/$8,750 limits). Then one attribution sentence: "In our internal calculation, we modeled three readers over 20 years at a 7% return using the 2026 limits in IRS Publication 969 and the payroll rule in IRS Publication 15." Then a pipe table with columns Reader | Yearly saving | 20-year HSA balance | Taxable account after tax, rows A, B, C exactly with the values above. Then a "When to skip it" paragraph naming the counterexamples: skip or reduce HSA funding if you do not have HDHP coverage (no contribution is allowed), if cash flow cannot cover the $1,700/$3,400 minimum deductible, or if you will be enrolled in Medicare (limit zero); the saving flips toward the taxable account only if you withdraw for non-medical costs (income tax plus 20%). Link "tax bracket calculator" to /tax-bracket-calculator/ once, in this section.
Then a closing paragraph in section 1 stating the Our Takeaway: for readers with qualifying HDHP coverage who can pay medical bills from cash, maximum funding through payroll is worth it because it stacks federal, FICA and usually state savings; skip or reduce it when coverage is not HSA-eligible, when cash flow cannot absorb the deductible, or in a state that taxes HSA contributions; basis: our internal calculation; it changes if IRS limits change or you lack HDHP coverage.

## Remaining sections (headings verbatim, in this order, after howItWorks)
1. "2026 Limits and HDHP Rules": limits, catch-up, HDHP numbers, Medicare, per-paycheck amounts, the 2025-edition note.
2. "What the Calculator Leaves Out": state treatment (California per FTB; tell readers in other states to check their state tax agency and enter 0 if unsure; no other state named), employer contributions, investment fees, Social Security wage base, penalty on non-medical withdrawals, a list.
sections key order: first the model section "Your HSA Tax Savings and Balance", then the two above. howItWorks (4 paragraphs) goes after the calculator and sections per template (sectionsFirst true): paragraphs explain formula with the scenario A numbers, FICA rule, state rate, balance compounding. Link "HSA triple tax advantage" guide /guides/hsa-triple-tax-advantage/ once in howItWorks and "tax bracket calculator" once.
Internal routes allowed: /guides/hsa-triple-tax-advantage/ /compare/hsa-vs-fsa/ /tax-bracket-calculator/ /guides/average-hsa-balance-by-age/ /paycheck-calculator/.
Last body sentence of the last FAQ-independent section ("What the Calculator Leaves Out") is a concrete next action: enter your own bracket and state rate in the HSA calculator above.

## FAQ questions (verbatim, in this order)
1. How much should I contribute to HSA per paycheck?
2. What are the new HSA rules for 2026?
3. What is the smartest way to use an HSA?
4. Can my wife use my HSA if she's not on my insurance?
5. Is an HSA calculator accurate?
6. Is an HSA worth it?
7. Does California tax HSA contributions?
8. HSA vs FSA: which saves more tax?
FAQ 3 answer: from the model only (payroll max-funding when you can pay bills from cash; keep receipts is NOT on the list, do not say it). FAQ 8 answer links /compare/hsa-vs-fsa/ and says only what the fact list supports (HSA limits; no FSA figures).
