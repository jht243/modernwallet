# auto-loan — /auto-loan/payoff-calculator/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title and the tool's labels.
- STEP 1 numbers: people 6, views 43, people_7d 0, data_days 69, lane persona

## Persona
A 34-year-old nurse trading in a car, laptop at home, dealer quote in hand. Job: 'what will I pay each month and how much does an extra $150 save?' Done = monthly payment and payoff date.

## Walkthrough
Desktop 1366px: loads clean, root 446px down. Persona entered price $38,000, down $3,000, trade-in $6,000, sales tax 6%, extra $150. Result: tax $1,920 (6% on 38,000 - 6,000), loan $30,920 (29,000 + 1,920), payment $620 + $150 extra, interest $4,797, payoff 3 years 11 months, extra saves $1,457 and ends 1 year 1 month sooner. The $620 re-computes from the formula at 7.5%/60 months.
Phone 390px: same figures, no horizontal scroll, calculator 722px down. One control under 32px tall (the roll-tax checkbox). Two 'Further reading on paying for a car' books render under the result.
Screenshots: `screenshots/auto-loan-desktop.png`, `screenshots/auto-loan-mobile.png`.

## Friction
- Walked, no friction: math, tax-on-trade-in explanation and the book picks are consistent. The 13px checkbox sits inside a full-width label, so the tap area is the label.

## Monetization
Verdict: no-fit (nothing new: two car-payoff books already ship under the result and the persona's result does not map to a third distinct product type)
Recorded without a code change.
