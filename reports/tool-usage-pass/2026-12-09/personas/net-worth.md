# net-worth — /net-worth/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title. Page is the net worth calculator with an age benchmark from the Fed's Survey of Consumer Finances.
- STEP 1 numbers: people 37, uses 38, views 106, use_rate 0.358, people_7d 13, data_days 62.

## Persona
A 27-year-old renter with $32,000 of student loans, phone on the sofa. Job: 'am I behind for my age?' Done = one number and a sense of whether it is bad.

## Walkthrough
Desktop 1366px: loads in 1.3s, no console errors, no horizontal scroll, root 409px down. Defaults give $254,000 net worth and -$241,000 'Liquid net worth' beside it with no explanation.
Phone 390px: loads in 1.2s, no console errors, no horizontal scroll (390=390). Persona entered cash $4,000, investments $2,000, car $6,000, auto loan $6,000, student loans $32,000, cards $3,200, age 27: net worth -$29,200 ($12,000 assets minus $41,200 debt), liquid net worth -$35,200, debt-to-asset 343.3%, below the $39,000 median for under 35 by $68,200. Sums check by hand (12,000 - 41,200 = -29,200; 6,000 - 41,200 = -35,200). The number is right. The persona then asks what 'liquid net worth' and 'debt-to-asset 343.3%' mean and whether a negative number is a disaster.
Screenshots: `screenshots/net-worth-desktop.png`, `screenshots/net-worth-mobile.png`.

## Friction
- **"What is liquid net worth, and why is it lower than my net worth? Is negative bad?"** In `src/components/NetWorthCalculator.tsx` the main view shows 'Liquid net worth' and 'Debt-to-asset' as bare stats; only the liquid-net-worth page explains what counts. Fix: add one explanatory note under the stat row (no math change).

## Monetization
Verdict: no-fit (nothing new to add: the 'Further reading' book picks for this result already ship in the tool, were exercised in this walk, and need no change; recorded as no-fit because the gate accepts only fit|no-fit|blocked)
Ranked product types already live: books on the result's topic (see the 'Further reading' block under the result).
