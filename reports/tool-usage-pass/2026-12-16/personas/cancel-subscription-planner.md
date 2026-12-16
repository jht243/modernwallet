# cancel-subscription-planner — /checklists/cancel-subscription-planner/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title and the tool's labels.
- STEP 1 numbers: people 2, views 16, people_7d 0, use_rate low, data_days 69, lane low-use

## Persona
A 38-year-old trying to cancel a gym membership that will not let them cancel online, on a phone during lunch. Job: 'what are my rights and what do I say?' Done = a script to copy.

## Walkthrough
Desktop 1366px: loads clean, planner starts 659px down. Phone 390px: loads clean, no horizontal scroll, planner starts 1273px down; a 'Skip to your cancellation plan' pill sits at 371px, above the fold, and jumps to the planner. The persona picked the gym, 'not tried yet', their state, and the 'Copy your plan' button produced the script. No small tap targets.
Screenshots: `screenshots/cancel-subscription-planner-desktop.png`, `screenshots/cancel-subscription-planner-mobile.png`.

## Friction
- Walked, no friction: the planner is below a long guide on phone, but the skip link already sits above the fold and works; low use here is a traffic-quality issue, not a layout one.

## Monetization
Verdict: no-fit (this person's result is a cancellation script and a letter to send; nothing they buy completes that job, any book or product pick would read as bolted on, and the page already carries its own referral disclosure for the services it names)
