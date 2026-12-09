# florida-amendment-3-calculator — /florida-amendment-3-calculator/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title. The tool estimates the savings from Florida Amendment 3's larger homestead exemption.
- STEP 1 numbers: people 31, uses 32, views 84, use_rate 0.381, people_7d 2, data_days 62.

## Persona
A 58-year-old Florida retiree in a $60,000 mobile home in Polk County with a 17.2 mill non-school rate, phone in the lanai. Job: 'what will Amendment 3 save me?' Done = a yearly dollar figure.

## Walkthrough
Desktop 1366px: loads in 1.4s, no console errors, no horizontal scroll, root 471px down. Defaults ($400,000, 10.5 mills) give $2,085 a year by 2028, $1,035 in 2027, 'approved by voters Nov 3, 2026'.
Phone 390px: loads in 1.2s, no console errors, no horizontal scroll. Persona entered $60,000 and 17.2 mills: $430 saved ($60,000 home, current exemption $35,000 -> taxable $25,000 x 17.2 = $430; the new exemption covers it all). Bill in 2027 and 2028: $0. The result carries the note 'Your assessed value is below the $250,000 exemption, so the exemption cannot remove more than your home's value'. Correct.
Screenshots: `screenshots/florida-amendment-3-calculator-desktop.png`, `screenshots/florida-amendment-3-calculator-mobile.png`.

## Friction
none. Walked, the 2026-11-04 fixes (banded current exemption, approved-by-voters wording, newcomer toggle, zero-millage hint) are live and the math checks by hand.

## Monetization
Verdict: no-fit (nothing new to add: the 'Further reading' book picks for this result already ship in the tool, were exercised in this walk, and need no change; recorded as no-fit because the gate accepts only fit|no-fit|blocked)
Ranked product types already live: books on the result's topic (see the 'Further reading' block under the result).
