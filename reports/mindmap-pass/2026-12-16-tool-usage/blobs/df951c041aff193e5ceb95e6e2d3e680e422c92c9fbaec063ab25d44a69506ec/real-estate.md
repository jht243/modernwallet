# real-estate — /real-estate/capital-gains-calculator/

## Evidence
- GSC queries: no service-account credentials in this cloud run, so intent is read from the page H1/title and the tool's labels.
- STEP 1 numbers: people 21, views 67, people_7d 1, data_days 69, lane persona

## Persona
A landlord who has rented a house for 8 years and is about to sell it, laptop at the kitchen table, closing statement beside them. Job: 'how much federal tax do I owe on this sale?' Done = one dollar figure to set aside before closing.

## Walkthrough
Desktop 1366px: page loads with no console errors and no horizontal scroll; the calculator root sits 477px down. Persona entered sale price $450,000, improvements $20,000, depreciation claimed $60,000, 8 years rented, other income $90,000, married filing jointly. Result: 'up to $36,825' on a $205,500 gain; amount realized $423,000 (450,000 less 6% selling costs), adjusted basis $217,500 (250,000 + 7,500 + 20,000 - 60,000), recapture $60,000 taxed at up to 25% = $15,000, remaining $145,500 at 15% = $21,825. Every line re-adds by hand. The NIIT note appears because income plus gain passes $250,000.
Phone 390px: same figures, no horizontal scroll (scrollWidth 390), calculator 847px down, no small tap targets. A 'Use $59,927' button estimates depreciation when the persona does not have the total.
Screenshots: `screenshots/real-estate-desktop.png`, `screenshots/real-estate-mobile.png`.

## Friction
- Walked, no friction: the tax math, the depreciation helper and the NIIT warning all answered the persona's question. (NIIT is flagged, not computed; the right computation is not certain here, so it stays an on-page explanation.)

## Monetization
Verdict: fit (already shipping, verified live in this walk; no code change needed)
The 'Further reading on taxes when you sell a rental' block shows 3 books under the result. Ranked product types:
1. Real-estate tax-strategy book (depreciation recapture, 1031) - The Book on Tax Strategies for the Savvy Real Estate Investor.
2. Advanced planning book for a large gain (exchanges, cost segregation, timing) - The Book on Advanced Tax Strategies.
3. Annual tax-preparation guide (Form 4797 / Schedule D reporting) - J.K. Lasser's Your Income Tax 2027.
