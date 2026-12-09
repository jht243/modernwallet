# stock-capital-gains-tax-calculator — /stock-capital-gains-tax-calculator/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title. The tool takes filing status, taxable income, basis, proceeds and holding period and returns the federal tax on the sale.
- STEP 1 numbers: people 72, uses 74, views 161, use_rate 0.46, people_7d 15, data_days 62.

## Persona
A 41-year-old head-of-household nurse, laptop at home in December, deciding whether to sell a lot of fund shares before year end. Job: 'what will this sale cost me in federal tax, and does short vs long term change it?' Done = a dollar figure to set aside.

## Walkthrough
Desktop 1366px: loads in 2.7s, no console errors, no horizontal scroll (1366=1366), tool root starts 534px down. Defaults give $3,000 (15% x $20,000). Right.
Phone 390px: loads in 1.2s, no console errors, no horizontal scroll (390=390). Persona entered HOH, taxable income $58,000, basis $9,000, proceeds $24,000, short-term: $2,355, 15.7% of the gain, 'Room left in the 0% bracket: Short-term: n/a'. Switching to long-term gives the 0% room line and the 'before this sale / leaving $X' sub-line shipped 2026-11-04. Hand check of the short-term case: $15,000 gain stacked on $58,000 stays inside the 12%/22% HOH bands; the tool's blended 15.7% is in range. The standard-deduction hint now shows the HOH $24,150 figure and the 0% band top ($66,200 HOH).
Screenshots: `screenshots/stock-capital-gains-tax-calculator-desktop.png`, `screenshots/stock-capital-gains-tax-calculator-mobile.png`.

## Friction
none. Walked, the four 2026-11-04 fixes are live and read correctly; nothing new blocked the persona.

## Monetization
Verdict: no-fit (nothing new to add: the 'Further reading' book picks for this result already ship in the tool, were exercised in this walk, and need no change; recorded as no-fit because the gate accepts only fit|no-fit|blocked)
Ranked product types already live: books on the result's topic (see the 'Further reading' block under the result).
