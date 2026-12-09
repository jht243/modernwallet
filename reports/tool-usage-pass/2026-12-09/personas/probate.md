# probate — /probate/timeline-calculator/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title. Page is the probate timeline calculator under /probate/. Low-use lane: 26 views, 2 people used it.
- STEP 1 numbers: people 2, uses 2, views 26, use_rate 0.077, people_7d 0, data_days 62.

## Persona
A 45-year-old executor of a parent's Texas estate, laptop on the dining table, asking 'how long and how much?' Done = a month range and a cost range.

## Walkthrough
Desktop 1366px: loads in 1.4s, no console errors, no horizontal scroll, tool root 623px down. Defaults (California $750,000 moderate): $36,400-$39,300 and 15-30 months, with the Cal. Prob. Code 10810 note.
Phone 390px: loads in 1.2s, no console errors, no horizontal scroll. Persona: Texas, $85,000, simple: $3,375-$8,300, 3-6 months, independent administration note and the living-trust comparison. The tool root starts 1,123px down on the phone, more than a full screen, so the first screen has no input.
Screenshots: `screenshots/probate-desktop.png`, `screenshots/probate-mobile.png`.

## Friction
- **Same as the elder-care tool:** on a 390px phone the calculator starts below the first screen and there is no jump link. Fix: the same 'Skip to the calculator' link (see chart row).

## Monetization
Verdict: no-fit (nothing new to add: the 'Further reading' book picks for this result already ship in the tool, were exercised in this walk, and need no change; recorded as no-fit because the gate accepts only fit|no-fit|blocked)
Ranked product types already live: books on the result's topic (see the 'Further reading' block under the result).
