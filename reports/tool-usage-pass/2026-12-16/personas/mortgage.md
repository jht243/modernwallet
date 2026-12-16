# mortgage — /mortgage/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title and the tool's labels.
- STEP 1 numbers: people 6, views 62, people_7d 0, data_days 69, lane persona

## Persona
A first-time buyer, 31, on a phone in the car outside an open house, pre-approved at about 6.75%. Job: 'what will my real monthly payment be, and does an extra $200 matter?' Done = a payment figure to compare to their budget.

## Walkthrough
Desktop 1366px: loads clean, root 440px down, no horizontal scroll. Persona entered price $425,000, down payment $60,000 (14%), rate 6.75%, extra $200. Result: $3,067 total monthly (+$200 extra), P&I $2,367, 'Taxes, insurance + PMI' $699, loan $365,000, payoff 23 years 11 months, extra payment saves $116,303 of interest.
Phone 390px: same figures, no horizontal scroll, calculator 758px down, no small tap targets. The persona stops at '$699 taxes, insurance + PMI': tax $4,400 and insurance $1,800 account for $517, so about $182 is PMI, but nothing says how it was estimated. Below the result there is nothing for a buyer to read next.
Screenshots: `screenshots/mortgage-desktop.png`, `screenshots/mortgage-mobile.png`.

## Friction
- "Where did the PMI number come from, and is it my real rate?" `src/components/AutoLoanCalculator.tsx` adds 0.6%/yr of the loan when the down payment is under 20% but shows only a lumped total. Fix: a one-line note under the stat row stating the monthly PMI part, the 0.6% assumption, and that PMI can be removed at 80% (CFPB). No math change.
- "Is there a guide for what happens after I price the payment?" The mortgage book picks are gated on `existingLoanOption`, so they never render on /mortgage/. Fix: render them whenever mortgageMode.

## Monetization
Verdict: fit
The buyer's next step after pricing a payment is learning the buying process and deciding what to do with extra cash. Ranked product types:
1. Home-buying guide (Nolo's Essential Guide to Buying Your First Home) for the buying steps after the payment is priced.
2. Debt/payoff plan book (The Total Money Makeover) when the persona adds an extra payment.
3. Index-investing book (The Bogleheads' Guide to Investing) for 'would the extra earn more elsewhere?'.
Tier mapping: no extra payment -> 1 then 2; extra payment -> 2 then 3. Books only (YMYL), under the result, never as a substitute for a lender or adviser. ASINs already in the ToolPicks catalog, each returned earlier by amazon_pick.py.
