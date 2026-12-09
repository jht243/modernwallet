---
mindmap_pass_date: 2026-12-09
source: "reports/mindmap-pass/2026-12-09-tool-usage/brief.txt"
interpreted_brief: "Caller tool-usage-mindmap-auto for themodernwallet.com (62 days tracked, 7 picked tools). Persona walkthroughs found: interest-per-day reads as if mortgages compound daily (APY and 'compounding adds $581' lines), net-worth shows 'Liquid net worth' and 'Debt-to-asset 343.3%' unexplained, and the elder-care and probate calculators start 1,669px and 1,123px down on a phone with no jump link. Fix those in place (explanation only, no math changes), then build the next tools the personas need: a Florida Save Our Homes cap and portability calculator (seed: Florida Amendment 3) and a home office deduction calculator (seed: self-employment tax), and link each from its seed. Stock capital gains, self-employment tax and Florida Amendment 3 were walked with no friction. Monetization is no-fit for all tools (book picks already ship)."
status: ready-for-approval
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| interest-per-day (54 people, 57 uses, 115 views; 62 days tracked). Persona 2026-12-09, homeowner at $250,000 and 6.75%: per-day $46.23 is right, but the screen then shows 'Effective annual yield (APY) 6.982%' and 'What daily compounding adds over a year $581.00 ... worth $581 more' and she reads it as extra mortgage cost. lookup: /interest-per-day (exact slug, same reader; existing tool being fixed, not a new page). Evidence: reports/tool-usage-pass/2026-12-09/personas/interest-per-day.md; CFPB pages saved research/sources/cfpb-simple-interest-auto.txt and cfpb-paying-down-mortgage.txt. | In InterestPerDayCalculator.tsx add one short sentence under the compounding box: the APY and compounding lines apply to accounts that add interest to the balance, while loan interest is normally charged on the unpaid balance (CFPB), so for a mortgage or auto loan rely on the per-day and payoff figures and check your loan agreement for exactly how interest is calculated. Explanation only: no math, label or layout removal; keep data-tool root, URL, title, meta, H1; bump the page updated date. | update existing body text | /interest-per-day/ (src/components/InterestPerDayCalculator.tsx) | tool fix | interactive tool | interactive tool | unread | tool-fix row backed by real usage (54 people); volume never vetoes a tool fix; 'does mortgage interest compound daily' 20/mo (SEMRUSH) so no new page | Does my mortgage compound daily, and is the $581 extra cost? [verb-only - no PAA, no completions; ac 8 completions on 'does mortgage interest compound daily'] | No: the APY and compounding lines describe interest that is added to a balance (savings-style); loan interest is normally charged on the unpaid balance, so use the per-day and payoff numbers and confirm in your loan agreement (verdict with a stated condition). | section 1: the compounding box directly under the result | A1 |
| net-worth (37 people, 38 uses, 106 views). Persona 2026-12-09, 27-year-old renter with $32,000 student loans: net worth -$29,200 ($12,000 assets minus $41,200 debt, hand-checked), 'Liquid net worth -$35,200', 'Debt-to-asset 343.3%' with no explanation; she asks what liquid net worth means and whether a negative number is a disaster. lookup: /net-worth (exact slug, same reader); /net-worth/liquid-net-worth-calculator explains liquid net worth but the main view shows the bare stat. Evidence: personas/net-worth.md; 'liquid net worth' 2,400/mo KD 43 (SEMRUSH). | In NetWorthCalculator.tsx, non-liquidFocus view only, add an additive note under the stat row: liquid net worth = cash + taxable investments minus all debts (retirement accounts, home, vehicles and other assets not counted); debt-to-asset = total debts divided by total assets; when net worth is below zero add one neutral sentence (debts exceed what you own today; it changes as you pay down debt and build assets) and link the liquid net worth page. No math change, no new numbers; keep data-tool root, URL, title, meta, H1; bump updated date. | update existing body text | /net-worth/ (src/components/NetWorthCalculator.tsx) | tool fix | interactive tool | interactive tool | unread | tool-fix row backed by real usage; volume never vetoes a tool fix | What is liquid net worth, and is a negative net worth a disaster? [verb-only - no PAA, no completions; persona question 2026-12-09] | Liquid net worth is cash plus taxable investments minus all debts, so it is lower than net worth when you have debt but few liquid assets; a negative figure only says debts currently exceed what you own and moves as you pay down debt (definition with the break-even condition). | section 1: the note directly under the stat row of the result | A2 |
| elder-care (2 people, 36 views (low-use); 62 days tracked). Persona: 52-year-old with a 77-year-old mother, phone in a hospital waiting room; at 390px the tool root starts 1,669px down so the first screen has no input. lookup: /elder-care/long-term-care-cost-calculator/ (exact existing route, same reader); the checklist pages already carry a '.skip-tool' link in src/pages/[category]/[slug].astro. Evidence: personas/elder-care.md. | In src/pages/[category]/[slug].astro render the existing .skip-tool anchor with text 'Skip to the calculator' for ONLY the /elder-care/long-term-care-cost-calculator/ route (condition on calc.id / slug, never site-wide), anchored to an id on the existing tool-section (checklist and mileage pages already set ids there). Additive only; keep the data-tool root, title, meta, H1. | update existing body text | /elder-care/long-term-care-cost-calculator/ (src/pages/[category]/[slug].astro) | tool fix | interactive tool | interactive tool | unread | low-use lane tool fix; volume never vetoes a tool fix | Where do I enter her details? [verb-only - no PAA, no completions; persona question 2026-12-09 on long-term-care cost] | A jump link in the first screen takes the reader straight to the calculator inputs (method: one tap). | section 1: the hero area above the intro, before the first long section | A3 |
| probate (2 people, 26 views (low-use); 62 days tracked). Persona: 45-year-old executor of a Texas estate on a laptop; at 390px the tool root starts 1,123px down so the first screen has no input. lookup: /probate/timeline-calculator/ (exact existing route, same reader); the checklist pages already carry a '.skip-tool' link in src/pages/[category]/[slug].astro. Evidence: personas/probate.md. | In src/pages/[category]/[slug].astro render the existing .skip-tool anchor with text 'Skip to the calculator' for ONLY the /probate/timeline-calculator/ route (condition on calc.id / slug, never site-wide), anchored to an id on the existing tool-section (checklist and mileage pages already set ids there). Additive only; keep the data-tool root, title, meta, H1. | update existing body text | /probate/timeline-calculator/ (src/pages/[category]/[slug].astro) | tool fix | interactive tool | interactive tool | unread | low-use lane tool fix; volume never vetoes a tool fix | Where do I enter her details? [verb-only - no PAA, no completions; persona question 2026-12-09 on probate timeline] | A jump link in the first screen takes the reader straight to the calculator inputs (method: one tap). | section 1: the hero area above the intro, before the first long section | A4 |
| Seed florida-amendment-3-calculator (31 people, 32 uses, 84 views; persona 58-year-old Florida retiree, $60,000 mobile home, 17.2 mills; walked with no friction). After 'what will Amendment 3 save me' her next job is 'what will my assessed value do each year under the Save Our Homes cap, and what happens if I move?'. lookup: no match (coverage_lookup saved research/coverage-lookup.txt: no possible home for save our homes cap; /florida-amendment-3-calculator/ = Amendment 3 exemption savings, /guides/property-tax-appeal = contest assessment; different reader job). Demand (SEMRUSH 2026-12-09, us): save our homes calculator 720/mo KD 39 CPC $1.46; save our homes cap 70 KD 31; no tool volume for 'save our homes cap calculator' (autocomplete est. 0-25, NOT measured). | Create /save-our-homes-cap-calculator/ [calculator, client-side]: inputs prior-year assessed value, current just (market) value, expected yearly just-value growth, cap % (3.0% statutory maximum / 2.7% last DOR-published 2026 cap / custom for the 2027 cap that depends on calendar-2026 CPI), years to project, millage, optional move scenario (new home just value, prior homestead within 3 years). Outputs: assessed value by year, gap to just value, tax saved by the cap, and portability assessed value under Fla. Stat. 193.155(8) with the $500,000 limit; states that sale or transfer resets to just value. | create new content | /save-our-homes-cap-calculator/ | calculator | interactive tool | interactive tool | unread | No live SERP read in BUILD (serp.py not run); demand measured 720/mo KD 39; tool row backed by seed-tool usage; reader intent is a figure/projection, calculator shape | What will my assessed value do each year under the Save Our Homes cap, and what happens if I move? [verb-only - no PAA, no completions; persona job from florida-amendment-3-calculator, autocomplete corroborated on 'save our homes calculator'] | Your assessed value rises by the lower of 3% or the prior-year CPI change (2.7% for 2026), never above just value, so after 5 years a $250,000 assessment on a $400,000 home growing 6% a year is about $285,600 against a $535,300 just value, a gap that saves about $4,244 a year at 17 mills; a sale resets it to just value and a move within 3 years can port up to $500,000 of the gap (modeled, with the cap and just-value growth stated as assumptions). | section 1: the calculator result and worked example directly under the H1 | A5 |
| Seed self-employment-tax (68 people, 72 uses, 223 views; persona 33-year-old freelance UX designer, $95,000 profit; walked with no friction). After the set-aside number she asks what she can deduct. lookup: /guides/home-office-deduction (rules explainer: exclusive-use test, simplified vs actual, no calculator; reader goal = understand rules, not compute the number). Demand (SEMRUSH 2026-12-09, us): home office deduction calculator 480/mo KD 33 CPC $1.70; home office deduction 5,400 KD 77; simplified home office deduction calculator 20. | Create /home-office-deduction-calculator/ [calculator, client-side]: inputs office square feet, home square feet, months used, annual home expenses (mortgage interest or rent, property tax, insurance, utilities, repairs, depreciation as entered), business gross income and other business expenses, employee flag. Outputs: simplified method ($5 x up to 300 sq ft, max $1,500, part-year averaged), actual-expense method (business percentage x expenses, limited by gross income, carryover shown), which is larger, and a clear 'no deduction' result for employees. No tax-savings dollar guarantee; links to the guide for the exclusive-use test. | create new content | /home-office-deduction-calculator/ | calculator | interactive tool | interactive tool | unread | No live SERP read in BUILD (serp.py not run); demand measured 480/mo KD 33; intent is a computed figure, calculator shape; existing guide covers the rules only | How much can I deduct for my home office, simplified or actual method? [verb-only - no PAA, no completions; persona job from self-employment-tax, autocomplete corroborated on 'home office deduction calculator'] | The simplified method pays $5 per square foot up to 300 square feet (maximum $1,500); the actual-expense method pays your business percentage of home expenses, limited by the business's gross income: a 150 sq ft office in a 1,500 sq ft home with $24,000 of home expenses is $750 simplified versus $2,400 actual (modeled), and an employee gets neither. | section 1: the calculator result and the method comparison directly under the H1 | A6 |
| Inbound links to the Save Our Homes calculator are missing (new route A5). | Add 'What will the Save Our Homes cap do to your assessed value?' to the florida-amendment-3-calculator cross-link list (src/data/cross-links.ts) and to the property-tax-appeal guide body (guides.ts). | add internal links | /florida-amendment-3-calculator/ | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | L1 |
| Inbound links to the home office deduction calculator are missing (new route A6). | Add 'Price your home office deduction' to the self-employment-tax cross-link list (covers /self-employment-tax/ and /self-employment-tax/1099-tax-calculator/) and to the /guides/home-office-deduction body. | add internal links | /self-employment-tax/ | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | L2 |

Walked, no friction: stock-capital-gains-tax-calculator, self-employment-tax, florida-amendment-3-calculator.

## Original request and acceptance

Turn real tool usage into corrected tools and two next-job calculators with every rate and limit cited to Florida statute/DOR and IRS sources, without removing or changing any existing tool, page, URL, title, meta or data-tool root.

- **id:** REQ-1
**description:** interest-per-day: add one explanatory sentence under the compounding box saying the APY and compounding lines apply to accounts that add interest to the balance and that loan interest is normally charged on the unpaid balance, softened to 'check your loan agreement' because no primary source supports a universal mortgage claim; no math change.
**acceptance:** Sentence renders under the compounding box on /interest-per-day/ with a CFPB citation, per-day and payoff outputs unchanged, data-tool root unchanged.
**actionIds:** - A1
- **id:** REQ-2
**description:** net-worth: add a note under the stat row of the non-liquidFocus view defining liquid net worth and debt-to-asset and adding one neutral sentence when net worth is below zero; no math change, no new numbers.
**acceptance:** Note renders on /net-worth/ for the persona inputs (net worth -$29,200); liquidFocus page unchanged; values unchanged.
**actionIds:** - A2
- **id:** REQ-3
**description:** Add a 'Skip to the calculator' link for ONLY /elder-care/long-term-care-cost-calculator/ and /probate/timeline-calculator/ anchoring to the existing tool-section.
**acceptance:** At 390px the link is visible in the first screen on both routes, jumps to the tool root, no other route gets the link, title/meta/H1/data-tool root unchanged.
**actionIds:** - A3
- A4
- **id:** REQ-4
**description:** Build a client-side Florida Save Our Homes cap and portability calculator, primary sources only (Fla. Stat. 193.155, DOR table), 2027 cap entered by the reader, and link it from /florida-amendment-3-calculator/.
**acceptance:** /save-our-homes-cap-calculator/ live with data-tool root, cited statute and DOR figures, worked examples matching research/save-our-homes-model.out.json, and at least 2 inbound links.
**actionIds:** - A5
- L1
- **id:** REQ-5
**description:** Build a client-side home office deduction calculator (simplified $5/sq ft up to 300 sq ft vs actual-expense method by business-use percentage with the gross income limit), IRS Pub 587 / Rev. Proc. 2013-13 sources, and link it from self-employment-tax cross-links and the home office guide.
**acceptance:** /home-office-deduction-calculator/ live with data-tool root, cited IRS limits, worked example matching the model output, and at least 2 inbound links.
**actionIds:** - A6
- L2

### Presentation — A1

**medium:** interactive tool
**placement:** Under the 'What daily compounding adds over a year' box in the existing result panel
**reason:** A code-level explanation in the existing tool fixes the persona's blocked step in place; the static answer stays readable.
**readerInputs:** - Balance
- Annual rate
- Days
**interaction:** **decision:** reuse
**reason:** The existing interactive tool is kept; no new interaction is needed.
**animation:** **decision:** not-useful
**reason:** A corrected sentence or a number table needs no motion; results update as inputs change.

### Presentation — A2

**medium:** interactive tool
**placement:** Note directly under the Liquid net worth / Debt-to-asset stat row
**reason:** The persona's blocked step is an unexplained stat; a short in-place note answers it without a new widget.
**readerInputs:** - Assets
- Debts
- Age
**interaction:** **decision:** reuse
**reason:** The existing calculator is kept; the fix is explanatory.
**animation:** **decision:** not-useful
**reason:** A corrected sentence or a number table needs no motion; results update as inputs change.

### Presentation — A3

**medium:** interactive tool
**placement:** Pill link in the hero area, above the intro text, at phone width
**reason:** A jump link removes the 1.4 to 2 screens of scrolling the persona hit; no new interaction on the tool itself.
**readerInputs:** - Care type
- State
- Age
- Years of care
**interaction:** **decision:** reuse
**reason:** The existing calculator is kept unchanged; the fix is a navigation link to it.
**animation:** **decision:** not-useful
**reason:** A corrected sentence or a number table needs no motion; results update as inputs change.

### Presentation — A4

**medium:** interactive tool
**placement:** Pill link in the hero area, above the intro text, at phone width
**reason:** A jump link removes the 1.4 to 2 screens of scrolling the persona hit; no new interaction on the tool itself.
**readerInputs:** - State
- Estate value
- Estate complexity
**interaction:** **decision:** reuse
**reason:** The existing calculator is kept unchanged; the fix is a navigation link to it.
**animation:** **decision:** not-useful
**reason:** A corrected sentence or a number table needs no motion; results update as inputs change.

### Presentation — A5

**medium:** interactive tool
**placement:** Calculator directly under the H1 with a worked-example table above the fold
**reason:** Assessed value depends on the reader's own assessed value, just value, cap and move scenario, so adjustable inputs change the answer; a static table alone cannot price their home.
**readerInputs:** - Prior-year assessed value
- Current just value
- Just value growth
- Cap % (3.0 / 2.7 / custom)
- Millage
- Years
- Move: new home just value
**interaction:** **decision:** build
**reason:** These inputs change the projected gap and the portability result, which a fixed example cannot show for the reader's home.
**animation:** **decision:** not-useful
**reason:** A corrected sentence or a number table needs no motion; results update as inputs change.

### Presentation — A6

**medium:** interactive tool
**placement:** Calculator directly under the H1 with a two-method comparison table in the result
**reason:** The better method depends on the reader's office share, home expenses and business income, so adjustable inputs change which method wins; a fixed table cannot.
**readerInputs:** - Office sq ft
- Home sq ft
- Months used
- Annual home expenses
- Business gross income
- Other business expenses
- Employee or self-employed
**interaction:** **decision:** build
**reason:** Inputs flip which method is larger and whether the income limit binds, which only a live calculation shows.
**animation:** **decision:** not-useful
**reason:** A corrected sentence or a number table needs no motion; results update as inputs change.

## Emerging search patterns (clusters)

- Florida homestead assessment cluster: save our homes calculator 720/mo KD 39, save our homes cap 70 KD 31 (SEMRUSH measured 2026-12-09); no tool volume for 'save our homes cap calculator' (autocomplete estimate 0-25, NOT measured) -> create /save-our-homes-cap-calculator/ (A5)
- Home office deduction cluster: home office deduction calculator 480/mo KD 33, simplified home office deduction calculator 20, head 'home office deduction' 5,400 KD 77 (SEMRUSH measured 2026-12-09) -> create /home-office-deduction-calculator/ (A6); the guide /guides/home-office-deduction stays the rules answer
- Liquid net worth cluster: liquid net worth 2,400/mo KD 43 -> in-place explanation on /net-worth/ (A2); /net-worth/liquid-net-worth-calculator already owns the dedicated intent

## Exclusions

- Walked, no friction: stock-capital-gains-tax-calculator, self-employment-tax, florida-amendment-3-calculator (persona walkthroughs 2026-12-09, math hand-checked); no rows.
- Monetization for all seven picked tools: no-fit (nothing to add), book picks already ship; there are no tool monetize rows this run.
- A page for 'does mortgage interest compound daily' (20/mo): not created; answered by the A1 in-tool sentence.
- Any statement of the 2027 Save Our Homes cap as a number: excluded; it depends on calendar-2026 CPI that BLS publishes in January 2027, so the tool takes it as a reader input.
- Next in line: none; both new-tool rows are buildable and within the 3-new-tools cap (2 of 3).

## New-page briefs

### A5 — /save-our-homes-cap-calculator/

**Identity**

**title:** Save Our Homes Cap Calculator for Florida Homestead Assessments
**pageType:** tool
**format:** calculator
**medium:** interactive tool

**Reader and answer**

**question:** What will my assessed value do each year under the Save Our Homes cap, and what happens if I move? [verb-only - no PAA, no completions; persona job from florida-amendment-3-calculator, autocomplete corroborated on 'save our homes calculator']
**answer:** Your assessed value rises by the lower of 3% or the prior-year CPI change (2.7% for 2026), never above just value, so after 5 years a $250,000 assessment on a $400,000 home growing 6% a year is about $285,600 against a $535,300 just value, a gap that saves about $4,244 a year at 17 mills; a sale resets it to just value and a move within 3 years can port up to $500,000 of the gap (modeled, with the cap and just-value growth stated as assumptions).
**placement:** section 1: the calculator result and worked example directly under the H1

**Keyword evidence**

Primary: 'save our homes calculator' 720/mo KD 39 CPC $1.46 (SEMRUSH, us, 2026-12-09); supporting 'save our homes cap' 70 KD 31; 'save our homes cap calculator' and 'florida homestead assessment cap calculator' have no tool volume (autocomplete est. 0-25, NOT measured). Provider: volume=semrush, kd=semrush; DataForSEO fallback not needed.

**SERP and questions**

No live SERP read run in BUILD (verdict unread; serp.py not called, no dry key involved). PAA/autocomplete: 10 live completions on 'save our homes calculator'; no PAA text retrieved, so reader question is verb-only labelled. Opportunity: county property appraiser pages and explainers dominate this query family; a projection calculator with portability is the missing job. Limit: appraiser sites own the brand terms.

**Why a new page**

Closest existing: /florida-amendment-3-calculator/ (Amendment 3 exemption savings, same seed reader, different job: it prices the new exemption, not assessed-value growth or moving), /guides/property-tax-appeal (contest your value), /compare/fixed-vs-arm-mortgage (irrelevant keyword match). coverage_lookup.py found no possible home; checked commits: none touch 'save our homes'. Independent duplicate decision: net-new at CHART-REVIEW.

**Planned outline**

- **heading:** Save Our Homes Cap Calculator
**purpose:** H1, one-sentence answer, and the calculator with inputs and the year-by-year assessed value result
- **heading:** How We Modeled the Cap
**purpose:** Top-half 180-240 word 3-scenario model (3.0%, 2.7%, 1.5% cap on a $250,000 assessment, $400,000 just value growing 6%) with table and walk-away counterexample (the cap stops mattering after a sale or when just value falls below assessed)
- **heading:** How the Cap Is Set
**purpose:** Statute 193.155(1)-(2): lower of 3% or prior-calendar-year CPI, never above just value; DOR table of recent caps (2020 to 2026) with the note that the 2027 cap is not known until BLS publishes calendar-2026 CPI
- **heading:** What Resets Your Assessment
**purpose:** Change of ownership resets to just value on the next Jan 1; improvements assessed at just value; sourced to 193.155(3),(4)
- **heading:** Moving and Portability
**purpose:** 193.155(8): up to $500,000 of the gap ports within 3 years; formulas for a costlier and a cheaper new home with worked examples
- **heading:** Save Our Homes Questions
**purpose:** FAQ from real PAA/autocomplete: does the cap lower my tax, is it 3% every year, what if I sell, how does portability work, does Amendment 3 change it
- **heading:** Our Takeaway
**purpose:** Conditional conclusion with evidence basis and what would change it

**Contribution and evidence**

Decision gap: readers know Amendment 3 saves money but cannot see how their assessed value diverges from market value or what a move costs them. Evidence basis: modeled/calculated from Fla. Stat. 193.155 (2026 Florida Statutes capture) and the Florida DOR Save Our Homes table (Revised January 2026), reproducible via research/save-our-homes-model.py (5-year example: cap 3.0% gap $245,472, 2.7% gap $249,668, 1.5% gap $265,969; $4,244 yearly tax at 17 mills for the 2.7% case; portability up $750,000 new just to $450,000 assessed, down $450,000 new just to $225,000 assessed). Unknown stated: the 2027 cap, county millage, just value changes. Sources checked 2026-12-09.

**Tables, tools or visuals**

Interactive calculator (inputs: assessed value, just value, just-value growth, cap % chooser, millage, years, optional move). Outputs: year-by-year table, SVG/HTML bar of assessed vs just value, tax saved, portability assessed value. Constants from the statute and DOR table with citations on page; client-side deterministic, no API, data-tool='save-our-homes-cap-calculator', <= 30 KB gz. Reuse the FloridaAmendment3Calculator layout and CalculatorIsland wiring.

**Testing and review**

Testing excluded (financial/tax guidance; _experience.md section G covers products and models, never financial services); ordinary presentation, ModernWallet Research Desk byline and publisher/editorial reviewer note via register-reviewer-note at WRITE; YMYL disclaimer at the bottom via template; HIGH review profile (consequential tax claims), no professionalReviewRequired flag; page says to confirm with a property appraiser or tax professional for unusual situations. Attribution: 'In our internal calculation, we modeled ...' beside the worked example, never 'we tested'.

**Planned takeaway**

Conditional: if you stay in the home, the cap keeps assessed value below just value by the lower of 3% or CPI each year, so the benefit grows while market prices outrun the cap; if you sell, it resets, and a move to another Florida homestead within 3 years can carry up to $500,000 of the gap. It changes if CPI is below 3% (smaller increases) or if just value falls below assessed value (assessed drops to just value). Based on our internal modeling, not a guarantee; the reader's county property appraiser sets the actual figures.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /florida-amendment-3-calculator/
**target:** /save-our-homes-cap-calculator/
**section:** cross-links list florida-amendment-3-calculator
**anchor:** What will the Save Our Homes cap do to your assessed value?
**purpose:** next step after the Amendment 3 savings number
**inspection:** **path:** reports/mindmap-pass/2026-12-09-tool-usage/inspections/cross-links-fl3.txt
**sha256:** 21634310197e4f577c65d68bdfb8cdc778b32ff52eece9dd1ce217028cd4a74d
- **source:** /guides/property-tax-appeal
**target:** /save-our-homes-cap-calculator/
**section:** body of the property-tax-appeal guide, where assessed vs just value is explained
**anchor:** see how the Save Our Homes cap limits your assessed value
**purpose:** readers contesting a value need to know the cap already limits increases
**inspection:** **path:** reports/mindmap-pass/2026-12-09-tool-usage/inspections/guide-property-tax-appeal.txt
**sha256:** 6c51fcbfb4840e96de48a9efe8ca22a93b443fb5a5cc9b7ec710f75375fcc536

**Outbound internal links**

**placements:** - **source:** /save-our-homes-cap-calculator/
**target:** /florida-amendment-3-calculator/
**section:** What Resets Your Assessment / Questions
**anchor:** Florida Amendment 3 property tax calculator
**purpose:** price the new exemption alongside the cap
**inspection:** **path:** reports/mindmap-pass/2026-12-09-tool-usage/inspections/cross-links-fl3.txt
**sha256:** 21634310197e4f577c65d68bdfb8cdc778b32ff52eece9dd1ce217028cd4a74d
- **source:** /save-our-homes-cap-calculator/
**target:** /guides/property-tax-appeal
**section:** Our Takeaway
**anchor:** how to appeal a property tax assessment
**purpose:** if the just value looks wrong, appeal it
**inspection:** **path:** reports/mindmap-pass/2026-12-09-tool-usage/inspections/guide-property-tax-appeal.txt
**sha256:** 6c51fcbfb4840e96de48a9efe8ca22a93b443fb5a5cc9b7ec710f75375fcc536

**Technical and measurement scope**

Add 'save-our-homes-cap-calculator' to LIVE_IDS (src/data/registry.ts), a calculators.ts entry (navOrder, metaTitle, metaDescription, targetKeyword 'save our homes calculator', h1, introText, howItWorks, faqs, sources), CalculatorIsland component map, cross-links.ts entries, sitemap <loc> with today's lastmod, canonical via template, WebApplication/FAQ schema via existing builders; data-tool beacon verified with verify_beacons.cjs. Measurement: new route not-yet-published, age-matched comparator /florida-amendment-3-calculator/ cohorts; GSC unavailable in cloud (recorded unavailable, not zero); no uplift claimed.

### A6 — /home-office-deduction-calculator/

**Identity**

**title:** Home Office Deduction Calculator: Simplified vs Actual Method
**pageType:** tool
**format:** calculator
**medium:** interactive tool

**Reader and answer**

**question:** How much can I deduct for my home office, simplified or actual method? [verb-only - no PAA, no completions; persona job from self-employment-tax, autocomplete corroborated on 'home office deduction calculator']
**answer:** The simplified method pays $5 per square foot up to 300 square feet (maximum $1,500); the actual-expense method pays your business percentage of home expenses, limited by the business's gross income: a 150 sq ft office in a 1,500 sq ft home with $24,000 of home expenses is $750 simplified versus $2,400 actual (modeled), and an employee gets neither.
**placement:** section 1: the calculator result and the method comparison directly under the H1

**Keyword evidence**

Primary: 'home office deduction calculator' 480/mo KD 33 CPC $1.70 (SEMRUSH, us, 2026-12-09); supporting 'simplified home office deduction calculator' 20 KD 0; head term 'home office deduction' 5,400 KD 77 is owned by the guide /guides/home-office-deduction and the IRS. Provider volume=semrush, kd=semrush.

**SERP and questions**

No live SERP read run in BUILD (verdict unread). Autocomplete: 10 live completions on 'home office deduction calculator'; no PAA retrieved so the reader question is verb-only labelled. Opportunity: IRS and tax-software pages answer the rules; a two-method comparison calculator with the income limit is the gap. Limit: tax-software brands own the head.

**Why a new page**

Closest existing: /guides/home-office-deduction (rules, exclusive-use test, myths; no calculator; reader goal = understand rules). Different job: compute and compare methods. Checked commits: none add a home office calculator. coverage_lookup.py lists only that guide. Independent duplicate decision: net-new at CHART-REVIEW; the guide stays and links to the tool.

**Planned outline**

- **heading:** Home Office Deduction Calculator
**purpose:** H1, one-sentence answer, calculator, two-method result
- **heading:** How We Modeled the Two Methods
**purpose:** Top-half 180-240 word 3-scenario model (100, 150 and 300 sq ft offices in a 1,500 sq ft home with $24,000 of home expenses) with table and walk-away counterexample (skip actual method when the income limit binds or records are not kept; employees get no deduction)
- **heading:** Simplified Method Rules
**purpose:** $5 per sq ft, 300 sq ft cap, $1,500 max, part-year averaging, no carryover; Pub 587 and Rev. Proc. 2013-13
- **heading:** Actual Expense Method Rules
**purpose:** Business percentage, indirect vs direct expenses, depreciation, gross income limit, carryover; Pub 587
- **heading:** Who Can Not Claim It
**purpose:** Employees, no regular and exclusive use; link to the guide for the test
- **heading:** Home Office Deduction Questions
**purpose:** FAQ from autocomplete/PAA: simplified vs actual, does it trigger an audit, can renters claim it
- **heading:** Our Takeaway
**purpose:** Conditional recommendation with evidence basis and what flips it

**Contribution and evidence**

Decision gap: freelancers know the rules but not which method pays more for their numbers. Evidence basis: modeled/calculated from IRS Publication 587 (2025 edition capture 2026-12-09) and Rev. Proc. 2013-13 as cited there; reproducible via research/save-our-homes-model.py (150 sq ft office: simplified $750; regular 10% of $24,000 = $2,400; 300 sq ft simplified maximum $1,500). Unknown stated: depreciation basis, recapture on sale, state rules; the tool states these are out of scope.

**Tables, tools or visuals**

Interactive calculator (inputs: office and home sq ft, months used, annual home expenses incl. optional depreciation, business gross income and other business expenses, employee flag). Outputs: both methods side by side, which is larger, income-limit effect and carryover, a clear no-deduction message for employees. IRS constants cited on page; client-side deterministic, no API, data-tool='home-office-deduction-calculator', <= 30 KB gz. Reuse the SelfEmploymentTaxCalculator layout.

**Testing and review**

Testing excluded (financial/tax guidance; _experience.md section G covers products and models, never financial services); ordinary presentation, ModernWallet Research Desk byline and publisher/editorial reviewer note via register-reviewer-note at WRITE; YMYL disclaimer at the bottom via template; HIGH review profile (consequential tax claims), no professionalReviewRequired flag; page says to confirm with a property appraiser or tax professional for unusual situations. Attribution: 'In our internal calculation, we modeled ...' beside the worked example, never 'we tested'.

**Planned takeaway**

Conditional: the simplified method is fastest and capped at $1,500; the actual method wins when your office share and home expenses are high (e.g. 10% of $24,000 = $2,400) but needs records and is limited by business income, and depreciation has sale consequences not modeled here. It flips if your office is under about 100 sq ft share of costs, if income limits the deduction, or if you are an employee. Based on our internal modeling of IRS rules, not tax advice.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /self-employment-tax/
**target:** /home-office-deduction-calculator/
**section:** cross-links list self-employment-tax (also serves /self-employment-tax/1099-tax-calculator/)
**anchor:** Price your home office deduction
**purpose:** next step after the SE tax set-aside number
**inspection:** **path:** reports/mindmap-pass/2026-12-09-tool-usage/inspections/cross-links-se.txt
**sha256:** 52f94292cb5c2d048e804df6e9d475a03999806375b14f041775290f3b561f69
- **source:** /guides/home-office-deduction
**target:** /home-office-deduction-calculator/
**section:** body of the home office deduction guide, simplified vs actual method section
**anchor:** home office deduction calculator
**purpose:** readers who learned the rules want the number
**inspection:** **path:** reports/mindmap-pass/2026-12-09-tool-usage/inspections/guide-home-office-deduction.txt
**sha256:** 6825a9bb05621711022ddbfb935bc4316b7cd98e67966c14e87cce5df6d9a4c9

**Outbound internal links**

**placements:** - **source:** /home-office-deduction-calculator/
**target:** /guides/home-office-deduction
**section:** Who Can Not Claim It
**anchor:** home office deduction rules and the exclusive-use test
**purpose:** verify the exclusive-use test before claiming
**inspection:** **path:** reports/mindmap-pass/2026-12-09-tool-usage/inspections/guide-home-office-deduction.txt
**sha256:** 6825a9bb05621711022ddbfb935bc4316b7cd98e67966c14e87cce5df6d9a4c9
- **source:** /home-office-deduction-calculator/
**target:** /self-employment-tax/
**section:** Our Takeaway
**anchor:** self-employment tax calculator
**purpose:** see how the deduction changes what you set aside
**inspection:** **path:** reports/mindmap-pass/2026-12-09-tool-usage/inspections/cross-links-se.txt
**sha256:** 52f94292cb5c2d048e804df6e9d475a03999806375b14f041775290f3b561f69

**Technical and measurement scope**

Add 'home-office-deduction-calculator' to LIVE_IDS, calculators.ts entry, CalculatorIsland map, cross-links.ts entries, sitemap <loc> with today's lastmod, canonical via template, WebApplication/FAQ schema via existing builders; data-tool beacon verified with verify_beacons.cjs. Measurement: new route not-yet-published, age-matched comparator /guides/home-office-deduction cohorts; GSC unavailable in cloud (recorded unavailable, not zero); no uplift claimed.

## Execution plan

1. Record advisory cannibalization check (no destructive merges).
2. Apply any approved metadata updates (or N/A when none in chart).
3. Generate net-new approved routes with verified evidence packets.
4. Run independent Phase 4 rendered-page audit on all changed routes.
5. Apply any approved existing-page body enrichments (or N/A when none).
6. Add approved inbound and outbound internal links across inspected routes.
7. Update sitemaps and prepare IndexNow URL list without pre-deploy ping.
8. Compile Phase 8 execution and cluster summary.
9. Commit, deploy to main, verify HTTP 200 live renders, and submit IndexNow.

## Reviewer guardrails carried into writing

- CR-1 (substantive): Replace the flip sentence in the A6 takeaway/answer with the real break-even (actual wins when annual home expenses divided by home square feet exceed $5, before the gross income limit, records burden and depreciation consequences), and carry the 3-scenario table and walk-away counterexample (income limit binds, employee, no records, or expenses under $5 per home sq ft) from the executed model, not from prose.
- CR-2 (substantive): WRITE must create a separate executable (for example home-office-model.py) with saved JSON output covering the three scenarios, an income-limit-binding case, a part-year simplified case (average monthly area) and the employee no-deduction case, wire it in evidence.json execution {command, code, inputs, output}, and Phase 4 AUDIT replays it. Do not reuse the Save Our Homes script as the A6 basis.
- CR-3 (substantive): Specify separate inputs for mortgage interest, real estate taxes, operating expenses (insurance, utilities, repairs, rent) and depreciation; apply the Pub 587 ordering with depreciation last; show carryover only for the actual method; say mortgage interest and taxes are not lost under the simplified method; compute part-year simplified area as the average monthly allowable area (Pub 587 Area Adjustment), not a flat months/12 factor; cite Pub 587 (2025) and re-check whether a 2026 edition exists before generation. The Rev. Proc. 2013-13 capture was discarded as binary, so cite it only as Pub 587 cites it.
- CR-5 (substantive): The rendered sentence must say interest on a mortgage or installment loan is usually charged on the unpaid balance (CFPB), so the APY and compounding lines describe accounts that add interest to the balance, and must keep 'check your loan agreement'; never 'No', 'never' or 'all loans'. Cite the CFPB pages by name beside the sentence. No math change; per-day and payoff figures unchanged.
- CR-6 (substantive): In WRITE, either capture the Amendment 3 joint resolution / Florida Constitution text (or the DOR or Division of Elections page) into sources/ and quote it, or limit the FAQ to what the site's existing page already attributes and say Save Our Homes rules are unchanged only as reported there; never merge the 10% to 5% non-homestead cap with the homestead cap. State portability as 'homestead exemption in any of the 3 immediately preceding years'. Label 2.7% as the last published (2026) cap used as an example assumption, never as the 2027 cap; bound or validate the custom cap input (the statute sets only a 3% ceiling); say the tool follows 193.155 as amended by ch. 2026-239 and excludes calamity, improvement, joint-owner and spouse-designation rules.
- CR-7 (substantive): Before writing, WRITE (or MAIN pre-write) runs python3 scripts/lib/serp.py read for 'save our homes calculator' and 'home office deduction calculator', saves the JSON under research/, uses real on-topic PAA for the FAQ specs and top answer, and records the verdict; if a read fails, record unread with the reason. Do not drop either row for this.
- CR-8 (substantive): Record at WRITE a per-route decision: these four are UI or template edits to existing calculator tools with no body-prose change, so the decision is an explicit N/A with reason, or the missing signals are additively backfilled via content_gen.py section. Bump the rendered updated date/dateModified on all four routes; scope A3/A4 strictly by slug (elder-care long-term-care-cost-calculator, probate timeline-calculator) and verify no other [category]/[slug] route gains the link or the id; keep title, meta, H1 and data-tool roots byte-identical.
- REQ-5 (requestCoverage): A6 plus L2 are the right deliverable and demand is measured, but the approved takeaway flip condition is wrong (CR-1), the reproducible model lacks the promised scenarios (CR-2), and income-limit inputs do not follow Pub 587 ordering (CR-3). The request is not narrowed; the plan needs these corrections carried into WRITE.

Publication scope: commit: True, push: True, liveVerification: True, indexNow: True

## Preparation check

| Check | Result | Evidence |
|---|---|---|
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-09-tool-usage/readiness.md) |

Approve this plan to start the listed content work?
