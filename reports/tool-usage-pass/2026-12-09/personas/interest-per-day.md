# interest-per-day — /interest-per-day/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title. The tool returns interest per day for a balance and APR, plus a payoff-on-a-date section.
- STEP 1 numbers: people 54, uses 57, views 115, use_rate 0.496, people_7d 9, data_days 62.

## Persona
A 36-year-old homeowner refinancing next month, phone in hand at the kitchen table, mortgage statement open. Job: 'what does my $250,000 loan at 6.75% cost me per day, and what do I owe if I pay it off in 12 days?' Done = a per-diem figure and a payoff number.

## Walkthrough
Desktop 1366px: loads in 1.3s, no console errors, no horizontal scroll, root 440px down. Typed a card balance of $6,430.55 at 24.99% and 19 days: $4.40/day, $83.65 interest, payoff $6,514.20. Hand check: 6,430.55 x 0.2499 / 365 = $4.4028/day x 19 = $83.65. Correct, and the decimal point survives typing (2026-10-21 fix).
Phone 390px: loads in 1.2s, no console errors, no horizontal scroll. Mortgage persona: $250,000 at 6.75%, 12 days: $46.23/day, $554.79 for 12 days, payoff $250,554.79. Correct per-diem math. But the screen then says 'Effective annual yield (APY) 6.982%' and 'What daily compounding adds over a year $581.00 ... worth $581 more', and the 'Further reading' heading is 'growing your savings' (APR under 10%).
Screenshots: `screenshots/interest-per-day-desktop.png`, `screenshots/interest-per-day-mobile.png`.

## Friction
- **"Does my mortgage compound daily? It says I'm paying $581 more a year."** In `src/components/InterestPerDayCalculator.tsx` the APY and 'daily compounding adds' blocks describe savings accounts and credit cards. A mortgage or installment loan normally accrues simple daily interest on the unpaid principal. Nothing on the page says which lines apply to a loan, so a homeowner reads $581 as extra cost. Fix: explanation only, no math change, one sentence under the compounding box (see chart row).

## Monetization
Verdict: no-fit (nothing new to add: the 'Further reading' book picks for this result already ship in the tool, were exercised in this walk, and need no change; recorded as no-fit because the gate accepts only fit|no-fit|blocked)
Ranked product types already live: books on the result's topic (see the 'Further reading' block under the result).
