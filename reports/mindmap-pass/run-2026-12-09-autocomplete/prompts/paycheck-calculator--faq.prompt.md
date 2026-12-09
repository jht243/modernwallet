# ROW PROMPT (data only): two FAQ entries for /paycheck-calculator/ (existing page; see paycheck-calculator.page.md)
Task: output markdown with exactly two entries in this format, nothing else:
**Q:** <question>
**A:** <answer, two to four short sentences, leads with the direct answer>
Questions verbatim, in order: 1. "What is my take-home pay in Texas or Florida?" 2. "Do Washington and Alaska have payroll deductions the calculator misses?"
Answer 1 uses the $60,000 figures and says state income tax is zero in those states. Answer 2 says yes, they can: separate state payroll program deductions exist and are not modeled (no figures), and the reader should compare the pay stub; link nothing.
## CLOSED FACT LIST — every number or rule you may state. Anything not on this list, you do not know.
Source: Tax Foundation, 2026 State Individual Income Tax Rates and Brackets https://taxfoundation.org/data/all/state/state-income-tax-rates-2026/ (checked 2026-12-09): eight states levy no individual income tax at all: Alaska, Florida, Nevada, New Hampshire, South Dakota, Tennessee, Texas and Wyoming (New Hampshire repealed its interest and dividends tax as of 2025). Washington taxes capital gains income only, so it has no tax on wages either. Forty-one states tax wage and salary income. Tax Foundation also notes that Washington has a payroll tax that funds a long-term care insurance program (WA Cares) and a paid family and medical leave payroll tax; no premium figures are on this list, give none. No source has been read for Alaska employee payroll deductions: say only that separate state payroll program deductions can exist in Washington and Alaska, that we have not modeled them, and that readers should read their pay stub for them.
Federal figures (IRS Rev. Proc. 2025-32, IRS Topic 751, IRS Publication 15 (2026)): 2026 single standard deduction $16,100; Social Security 6.2% to the $184,500 wage base; Medicare 1.45% (+0.9% above $200,000).
Model outputs (our script, single filer, standard deduction, state tax 0), per year and per biweekly check (26): 
- $40,000: federal $2,620; Social Security $2,480; Medicare $580; take-home $34,320; $1,320.00 biweekly; 85.8%.
- $60,000: federal $5,020; Social Security $3,720; Medicare $870; take-home $50,390; $1,938.08 biweekly ($969.04 weekly); 84.0%.
- $100,000: federal $13,170; Social Security $6,200; Medicare $1,450; take-home $79,180; $3,045.38 biweekly; 79.2%.
- Illustration D: a $60,000 earner in a state that took 5% of gross as wage tax would keep $47,390 ($1,822.69 biweekly), $3,000 less. This is an illustration, not a statement about any named state.
Internal routes allowed: /tax-bracket-calculator/ /salary-calculator/ /paycheck-calculator/bonus-paycheck-calculator/.
