# self-employment-tax — /self-employment-tax/1099-tax-calculator/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title. Page is the 1099 tax calculator under /self-employment-tax/.
- STEP 1 numbers: people 68, uses 72, views 223, use_rate 0.323, people_7d 8, data_days 62.

## Persona
A 33-year-old freelance UX designer with a roommate, phone on the train, an invoice open in the other tab. Job: 'how much of every payment do I set aside?' Done = a percentage and a quarterly dollar amount.

## Walkthrough
Desktop 1366px: loads in 1.8s, no console errors, no horizontal scroll, root 484px down. Defaults ($50,000 single) give 19.5% set aside, SE tax $7,065 (= 46,175 x 15.3%), quarterly $2,433.
Phone 390px: loads in 1.5s, no console errors, no horizontal scroll (390=390). Persona typed $95,000 profit, no wages: SE tax $13,423 = $87,733 x 15.3% (hand check correct), set-aside 21.9%, quarterly $5,210. The quarterly-dates note, the Form 7206 note and the QBI toggle all read correctly. The result answers the question in one glance.
Screenshots: `screenshots/self-employment-tax-desktop.png`, `screenshots/self-employment-tax-mobile.png`.

## Friction
none. Walked, 2026-11-04 fixes ($400 floor, QBI test, due dates, Form 7206 note) are live and the math checks by hand.

## Monetization
Verdict: no-fit (nothing new to add: the 'Further reading' book picks for this result already ship in the tool, were exercised in this walk, and need no change; recorded as no-fit because the gate accepts only fit|no-fit|blocked)
Ranked product types already live: books on the result's topic (see the 'Further reading' block under the result).
