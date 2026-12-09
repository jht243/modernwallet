# elder-care — /elder-care/long-term-care-cost-calculator/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title. Page is the long-term care cost calculator under /elder-care/. Low-use lane: 36 views, 2 people used it.
- STEP 1 numbers: people 2, uses 2, views 36, use_rate 0.056, people_7d 0, data_days 62.

## Persona
A 52-year-old whose mother is 77 and needs help soon, reading on a phone in a hospital waiting room. Job: 'what will care cost and can she pay for it?' Done = a monthly shortfall and whether Medicaid is realistic.

## Walkthrough
Desktop 1366px: loads in 1.8s, no console errors, no horizontal scroll, tool root starts 839px down (just under the 900px first screen). Defaults (nursing home private room, Florida, age 77, 4 years): $534,855 total, monthly shortfall $7,218, shortfall rising costs $381,255, copay $217 (2026). All shown with the 4.5% inflation note.
Phone 390px: loads in 1.6s, no console errors, no horizontal scroll (390=390). The tool root starts 1,669px down, about two phone screens: the first screen is the intro, byline and proof stats; the first input is about 1.4 screens away. The checkbox's tap row is 316x44, fine.
Screenshots: `screenshots/elder-care-desktop.png`, `screenshots/elder-care-mobile.png`.

## Friction
- **"I scrolled and scrolled, where do I put her details?"** On a 390px phone the calculator starts 1,669px down, so the first screen shows no input. The checklist pages already carry a 'Skip to the checklist' link (`.skip-tool` in `src/pages/[category]/[slug].astro`); the calculator pages don't. Fix: add a 'Skip to the calculator' link for these two low-use tools only (see chart row).

## Monetization
Verdict: no-fit (nothing new to add: the 'Further reading' book picks for this result already ship in the tool, were exercised in this walk, and need no change; recorded as no-fit because the gate accepts only fit|no-fit|blocked)
Ranked product types already live: books on the result's topic (see the 'Further reading' block under the result).
