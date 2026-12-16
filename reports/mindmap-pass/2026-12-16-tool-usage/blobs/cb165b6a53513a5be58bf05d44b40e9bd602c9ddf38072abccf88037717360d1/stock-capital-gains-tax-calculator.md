# stock-capital-gains-tax-calculator — /stock-capital-gains-tax-calculator/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title and the tool's labels.
- STEP 1 numbers: people 60, views 142, people_7d 0, data_days 69, lane monetize (catch-up)

## Persona
A 40-year-old selling shares to fund a down payment, laptop, brokerage 1099-B open. Job: 'what do I owe on this sale?' Done = federal tax figure.

## Walkthrough
Monetization catch-up: full walk. Desktop 1366px: loads clean, root 534px down. Persona entered taxable income $120,000, cost basis $18,000, proceeds $52,000 (single, long-term): gain $34,000, all at 15%, tax $5,100, NIIT $0, proceeds after tax $46,900. Hand check 34,000 x 15% = 5,100. Phone 390px: same figures, no horizontal scroll, calculator 1,075px down. Two books render under the result, so the product variety is 2 types, below the 3-type rule.
Screenshots: `screenshots/stock-capital-gains-tax-calculator-desktop.png`, `screenshots/stock-capital-gains-tax-calculator-mobile.png`.

## Friction
Monetization catch-up - friction worked 2026-12-09, not re-worked.

## Monetization
Verdict: fit
Two picks ship today. Ranked product types for this result:
1. Plain-English tax basics (Taxes Made Simple) - already shipping.
2. Tax-efficient investing (The Bogleheads' Guide to Investing) - already shipping.
3. Annual tax-preparation guide (J.K. Lasser's Your Income Tax 2027) for reporting the sale on Form 8949 / Schedule D - to add, ASIN already in the catalog from an earlier amazon_pick.py run.
Books only, under the result, after the existing 'estimate only' line.
