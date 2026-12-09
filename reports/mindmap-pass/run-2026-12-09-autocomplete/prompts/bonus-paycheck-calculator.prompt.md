# ROW PROMPT (data only) — bonus-paycheck-calculator

route: /paycheck-calculator/bonus-paycheck-calculator/   page type: calculator spoke entry under the paycheck hub (JSON keys per the output contract)
medium: interactive tool → interactive tool   register: operator   page type: explainer / calculator page (floor 1,200 body words: intro + sections + FAQs; tables are data)
primary keyword: bonus paycheck calculator (also: paycheck calculator bonus, bonus tax calculator, bonus after tax)
reader question: "How much of my bonus will I keep after tax?" [verb-only - no PAA (SERP unread); ac 3/3 bonus completions on paycheck seed; real PAA read from DataForSEO for this head]
answer: a bonus paid separately is withheld at a flat 22% federal rate (37% on supplemental wages above $1 million in a year) plus 6.2% Social Security and 1.45% Medicare, so a $5,000 bonus withholds $1,100 + $382.50 = $1,482.50 and nets $3,517.50 before state tax. introText paragraph one is the answer sentence; paragraph two the worked example ($5,000 bonus on $60,000 single pay: $1,100 federal, $310 Social Security, $72.50 Medicare; the bonus actually adds $600 of federal tax, so about $500 comes back at filing).
answer placement: section 1 "How Much of a Bonus You Keep" (it holds the top-half model).
Also include key "commonMistakes": 3 strings.
howItWorks: two short paragraphs summarising the withholding rule (not rendered on the page when sections exist; keep consistent).

## The calculator (describe only what it does)
Inputs: gross bonus (default $5,000); regular pay per year (default $60,000); pay frequency (default every two weeks); filing status (single, married filing jointly, head of household; default single); withholding method (flat 22%, or aggregate, default flat).
Outputs: net bonus after federal withholding, Social Security and Medicare as the headline, both methods side by side, the extra income tax the bonus really adds under the 2026 brackets and standard deduction, and the likely refund or extra tax owed at filing.
Method: flat = 22% of the bonus (37% on the part over $1 million); aggregate (estimate) = tax on annualized regular pay plus bonus minus tax on annualized regular pay, spread per pay period; Social Security 6.2% up to the $184,500 wage base; Medicare 1.45%, plus 0.9% on wages above $200,000; extra tax = annual tax with the bonus minus without.
Assumptions the page must state: no earlier supplemental wages this year; standard deduction; no state or local tax; no 401(k) deferral of the bonus; the aggregate figure is an annualized-bracket estimate, not IRS Publication 15-T tables; withholding is not final tax.

## CLOSED FACT LIST — every number or rule the page may state. Anything not on this list, you do not know.
Sources (checked 2026-12-09): IRS Publication 15 (2026) https://www.irs.gov/publications/p15 section 7 (supplemental wages): the withholding rate on supplemental wages remains 22% (37% if supplemental wages paid to an employee during the calendar year exceed $1 million); with the flat method you withhold a flat 22% (no other percentage allowed); if supplemental wages are paid concurrently with regular wages, you add them to the regular wages and withhold as if the total were a single payment for a regular payroll period (the aggregate method); example: a $1,000 bonus withholds $220 at 22%. IRS Topic no. 751 https://www.irs.gov/taxtopics/tc751: Social Security 6.2% on wages up to $184,500 (2026), Medicare 1.45% on all wages, extra 0.9% Additional Medicare Tax withheld on wages above $200,000. IRS Topic no. 560 https://www.irs.gov/taxtopics/tc560: final Additional Medicare liability uses $250,000 for married filing jointly, $125,000 married filing separately, $200,000 others. IRS Revenue Procedure 2025-32 https://www.irs.gov/pub/irs-drop/rp-25-32.pdf: 2026 brackets and standard deduction ($16,100 single).
2026 single brackets (taxable income): 10% to $12,400; 12% to $50,400; 22% to $105,700; 24% to $201,775; 32% to $256,225; 35% to $640,600; 37% above.
Model outputs (our script, single filer, flat method, standard deduction, no state tax):
- Scenario A, $5,000 bonus on $60,000 pay (12% bracket): federal withholding $1,100; Social Security $310; Medicare $72.50; total withheld $1,482.50; net $3,517.50 (70.35%); the bonus adds $600 of income tax, so $500 is over-withheld and likely comes back at filing.
- Scenario B, $5,000 bonus on $150,000 pay (24% bracket): same withholding $1,482.50, net $3,517.50; the bonus adds $1,200 of income tax, so $100 less than needed is withheld; you may owe $100 more.
- Scenario C, $20,000 bonus on $100,000 pay (22% bracket): federal $4,400; Social Security $1,240; Medicare $290; total $5,930; net $14,070 (70.35%); extra tax $4,400, so withholding matches the extra tax.
- Counterexample D, $10,000 bonus on $40,000 pay (12% bracket): withheld $2,965 total, net $7,035; extra tax $1,200 so $1,000 is over-withheld.
- $10,000 bonus on $60,000 pay: federal $2,200, Social Security $620, Medicare $145, total $2,965, net $7,035. (This answers "how much will I get taxed on a $10,000 bonus".)
- Aggregate estimate for $5,000 on $60,000 biweekly: federal $1,127.46, net $3,490.04. For $1,000 on $60,000: aggregate $195 vs flat $220.
Net share of a bonus under the flat method below the Social Security wage base is 70.35% (22% + 7.65% withheld) before state tax.

## Top-half model (section 1, 180 to 240 words)
Section 1 heading "How Much of a Bonus You Keep". Open with the flat-rate rule. Then one attribution sentence: "In our internal calculation, we modeled three bonuses with the flat 22% method using the 2026 brackets and the payroll rates in IRS Topic 751." Then a pipe table with columns Case | Withheld | You keep | Extra income tax the bonus adds | Likely result at filing, rows A, B, C from the facts (result strings: "$500 back", "$100 owed", "about even"). Then a "When the flat rate misleads you" paragraph using counterexample D and scenario B: the flat 22% is withholding, not final tax; a lower-bracket earner is over-withheld, a 24% earner under-withheld; the bonus also varies if the employer adds it to regular pay (aggregate) or pays more than $1 million (37%). The Our Takeaway sentence: most employers withhold 22% flat on a separately paid bonus, so a $5,000 bonus nets $3,517.50 before state tax; if your marginal bracket is under 22% you will likely get part back at filing, and if it is higher you may owe more; basis: our internal calculation on IRS Publication 15; it changes with the employer's chosen method or a bonus above $1 million. Link [paycheck calculator](/paycheck-calculator/) once in section 1.

## Remaining sections (headings verbatim, in this order)
1. "Flat 22% vs Aggregate Withholding": the two IRS methods (facts above), the $1 million rule, aggregate vs flat example.
2. "Why Your Final Tax Bill Can Differ": withholding vs liability; refund at filing; link [tax bracket calculator](/tax-bracket-calculator/).
3. "Payroll Taxes on a Bonus": 6.2% to the wage base, 1.45%, 0.9% above $200,000, final liability thresholds (Topic 560).
4. "What the Bonus Calculator Leaves Out": list: state and local tax, 401(k) deferral of the bonus, earlier supplemental wages this year, employer-specific payroll software; the last sentence is a concrete next action to enter your bonus above.
Internal routes allowed: /paycheck-calculator/ /tax-bracket-calculator/ /guides/w-4-withholding-allowances/.

## FAQ questions (verbatim, in this order)
1. How do you calculate your bonus pay?
2. Is bonus taxed at 40%?
3. How much will I get taxed on a $10,000 bonus?
4. How much tax will I pay if I get a bonus?
5. Why was my bonus taxed so much?
6. Can I reduce the tax withheld from a bonus?
7. Is a bonus taxed differently from regular pay?
8. Does a bonus affect my tax refund?
FAQ 2: the federal supplemental rate is 22% (37% above $1 million), not 40%; say nothing about states. FAQ 6: link the [W-4 withholding guide](/guides/w-4-withholding-allowances/); say only that withholding settings on Form W-4 change regular withholding and that the flat rate is set by the employer's method; do not give a procedure not in the facts. FAQ 5: 22% federal plus 7.65% payroll is 29.65% before state tax.
