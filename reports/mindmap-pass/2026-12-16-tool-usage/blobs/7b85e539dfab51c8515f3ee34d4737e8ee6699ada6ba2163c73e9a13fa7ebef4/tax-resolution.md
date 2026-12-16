# tax-resolution — /tax-resolution/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title and the tool's labels.
- STEP 1 numbers: people 2, views 50, people_7d 0, use_rate low, data_days 69, lane low-use

## Persona
A 45-year-old with an unpaid $27,000 IRS balance, on a phone late at night, worried and short on patience. Job: 'is there any way out of this besides paying it all?' Done = knowing whether an Offer in Compromise or a payment plan is realistic.

## Walkthrough
Desktop 1366px: loads clean, calculator 547px down. Persona entered debt $27,000, income $4,800, expenses $4,300, net asset equity $5,000. Result: suggested OIC floor $11,000 (RCP = 5,000 + 12 x 500), Offer in Compromise 'best fit', Partial Pay Installment Agreement as fallback, Form 656 + $205 fee, and a clear 'consult a licensed tax attorney, CPA or EA' line. Math re-adds by hand.
Phone 390px: no horizontal scroll, but the calculator starts 953px down, after a long intro; a worried reader scrolls through paragraphs before the first input. No skip link exists. (Two checkbox inputs are 13px tall inside labels.)
Screenshots: `screenshots/tax-resolution-desktop.png`, `screenshots/tax-resolution-mobile.png`.

## Friction
- "I came to see if I qualify, why am I reading two screens of intro first?" `src/pages/[category]/index.astro` renders the intro before the tool with no jump link on /tax-resolution/. Fix: add a 'Skip to the calculator' link and a tool-section id on this route only, like the 2026-12-09 pass did for elder-care and probate. No other change.

## Monetization
Verdict: no-fit (the persona's next step is a licensed tax professional, and the only plausible book, Nolo's Stand Up to the IRS, returns several Amazon listings with no way to confirm the current edition; a book would also read as a substitute for professional help on a collection case)
