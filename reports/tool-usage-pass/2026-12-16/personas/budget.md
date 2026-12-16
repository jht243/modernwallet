# budget — /budget/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title and the tool's labels.
- STEP 1 numbers: people 6, views 25, people_7d 0, data_days 69, lane persona

## Persona
A 28-year-old with $4,200 take-home, phone on the couch after rent day. Job: 'am I overspending, and where?' Done = a clear over/under per bucket and one thing to trim.

## Walkthrough
Desktop 1366px: loads clean, root 471px down. Persona changed income to $4,200, housing to $1,650, groceries to $600 and left the other lines alone. Result: 'Left to budget -$850', total planned $5,050, needs $3,100 (74%, target $2,100, $1,000 over), wants $800 (19%), savings $1,150 (27%).
Phone 390px: same figures, no horizontal scroll, calculator 852px down. The persona is confused: they only typed three numbers, yet the result says they are $850 over. The other lines were pre-filled with example amounts for a $5,000 income and nothing says they are examples. Below the result there is nothing to read next.
Screenshots: `screenshots/budget-desktop.png`, `screenshots/budget-mobile.png`.

## Friction
- "I only entered three numbers, why does it say I'm $850 over?" `src/components/BudgetCalculator.tsx` pre-fills example amounts on every line with no note. Fix: one line above the inputs saying the amounts are examples to replace with their own. No math change.

## Monetization
Verdict: fit
A person who just saw where their money goes buys a system, not a gadget. Ranked product types:
1. Budgeting system book (I Will Teach You to Be Rich) for automating the plan.
2. Debt/overspending plan book (The Total Money Makeover) when the result says they are over budget.
3. Values-based spending book (Your Money or Your Life) for deciding what to trim.
When the result shows a surplus, swap 2 for index-investing (The Bogleheads' Guide to Investing). Books only, below the answer, ASINs from the existing ToolPicks catalog.
