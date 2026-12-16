# social-security-taxable-benefits-calculator — /social-security-taxable-benefits-calculator/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title and the tool's labels.
- STEP 1 numbers: people 15, views 28, people_7d 1, data_days 69, lane persona

## Persona
A 68-year-old married retiree on a tablet, SSA-1099 and a pension 1099-R in hand. Job: 'how much of my Social Security is taxable?' Done = a taxable dollar figure and what to do about withholding.

## Walkthrough
Desktop 1366px: loads clean, no console errors, root 502px down. Persona entered benefits $30,000, other income $35,000, tax-exempt interest $2,000 (married filing jointly). Result: provisional income $52,000, taxable part $12,800 (42.7%). Hand check: 0.85 x (52,000 - 44,000) + 6,000 = 12,800, under the 85% cap of $25,500. Page points to Form W-4V and the bracket calculator.
Phone 390px: same result, no horizontal scroll, calculator 949px down, no small tap targets. Input help text (Box 5, Form 1099-R box 2a) is clear.
Screenshots: `screenshots/social-security-taxable-benefits-calculator-desktop.png`, `screenshots/social-security-taxable-benefits-calculator-mobile.png`.

## Friction
- Walked, no friction: result is right and sourced to IRS Pub 915. The tool states it does not compute the tax on the taxable part and links the next steps.

## Monetization
Verdict: fit (already shipping, verified live)
Three books render under the result (tier picks vary with the provisional-income tier). Ranked product types:
1. Plain-English tax book on how the taxable part is taxed (Taxes Made Simple).
2. Withdrawal-ordering / retirement-income planning book (Retirement Planning Guidebook by Wade Pfau).
3. Annual tax-preparation guide (J.K. Lasser's Your Income Tax 2027).
No change needed.
