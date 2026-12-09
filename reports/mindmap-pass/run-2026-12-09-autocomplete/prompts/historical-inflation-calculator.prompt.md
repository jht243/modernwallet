# ROW PROMPT (data only) — historical-inflation-calculator

route: /inflation-calculator/historical-inflation-calculator/   page type: calculator spoke entry under the inflation hub (JSON keys per the output contract)
medium: interactive tool → interactive tool   register: operator   page type: explainer / calculator page (floor 1,200 body words: intro + sections + FAQs; tables are data)
primary keyword: historical inflation calculator (also: inflation calculator by year, cpi inflation calculator, inflation calculator since 2020)
reader question: "What was a dollar in one year worth in another year?" [verb-only - no PAA (SERP unread); ac 134/134 inflation-calculator completions, dominant: by year, past vs present, since, salary]
answer: equivalent amount = amount x (CPI of end year / CPI of start year); $100 in 2000 (CPI-U 172.2) equals $186.93 in 2025 (CPI-U 321.9), an 86.9% rise. introText paragraph one is the answer sentence; paragraph two the worked example, which also gives $100 in 1980 = $390.66 and $100 in 2020 = $124.38 in 2025.
answer placement: section 1 "What Your Dollars Are Worth in Another Year" (it holds the top-half model).
Also include key "commonMistakes": 3 strings.
howItWorks: two short paragraphs summarising the formula (not rendered on the page when sections exist; keep consistent with the sections).

## The calculator (describe only what it does)
Inputs: amount (default $100); start year and end year (selectors, 1913 to 2025; defaults 2000 and 2025); optional salary in the start year and in the end year.
Outputs: equivalent amount in end-year dollars as the headline, cumulative change, average per year, the salary the start-year pay needs in the end year and the real change of the end-year pay, and a line chart of the CPI index with the chosen years highlighted.
Method: equivalent = amount x (end-year CPI / start-year CPI); average per year = (ratio)^(1/years) - 1; salary needed = start salary x ratio; real change = end salary / salary needed - 1.
Assumptions the page must state: annual-average CPI-U (all items, urban consumers), 1913 to 2025; 2025 is the average of 11 months because October 2025 was not published; 2026 is excluded; annual averages are not month-specific; the result describes an average urban basket, not the reader's own spending, a specific item, a contract escalator or a tax figure.

## CLOSED FACT LIST — every number or rule the page may state. Anything not on this list, you do not know.
Sources (checked 2026-12-09): Federal Reserve Bank of Minneapolis, "Consumer Price Index, 1913-" https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913- (annual average CPI-U table; it states year 2 price = year 1 price x (year 2 CPI / year 1 CPI)); FRED, Federal Reserve Bank of St. Louis, series CPIAUCNS https://fred.stlouisfed.org/series/CPIAUCNS (monthly CPI-U, not seasonally adjusted); U.S. Bureau of Labor Statistics CPI https://www.bls.gov/cpi/ (the original publisher; we did not retrieve BLS directly, so describe the table as the Minneapolis Fed's reproduction of BLS data).
History (Minneapolis Fed): the BLS began collecting family expenditure data in 1917 and published its first price indexes for select cities in 1919; in 1921 it published a national CPI including estimates back to 1913; data and methods starting in 1913 are considered generally compatible through the present; the Minneapolis Fed keeps a separate table with estimates before 1913. After 1978 the series reflects CPI for all urban consumers (CPI-U).
Our verification (internal check, 2026-12-09): we rebuilt the annual average for every year 1913 to 2025 as the mean of FRED's monthly CPIAUCNS values and compared it with the Minneapolis Fed table; all 113 years matched within 0.05 index points. Spot checks (Minneapolis Fed vs FRED mean of months): 1913 9.9 vs 9.883; 1950 24.1 vs 24.067; 1980 82.4 vs 82.408; 2000 172.2 vs 172.2; 2020 258.8 vs 258.811; 2024 313.7 vs 313.689; 2025 321.9 vs 321.943 (11 months).
Annual average CPI-U: 1913 9.9; 1950 24.1; 1980 82.4; 2000 172.2; 2020 258.8; 2024 313.7; 2025 321.9.
Model outputs (our script): $100 in 1980 = $390.66 in 2025 (+290.66%, 3.07% a year); $100 in 2000 = $186.93 (+86.93%, 2.53% a year); $100 in 2020 = $124.38 (+24.38%, 4.46% a year); $100 in 2024 = $102.61 in 2025 (+2.61%).
Salary example: $50,000 in 2000 needs $93,466.90 in 2025 to buy the same average basket.

## Top-half model (section 1, 180 to 240 words)
Section 1 heading "What Your Dollars Are Worth in Another Year". Open with the formula sentence. Then one attribution sentence: "In our internal calculation, we converted $100 across three start years to 2025 using the Minneapolis Fed annual-average CPI-U table, which we cross-checked against FRED monthly data." Then a pipe table with columns Start year | CPI-U then | CPI-U 2025 | $100 becomes | Cumulative rise | Per year, with rows 1980, 2000, 2020 from the facts. Then a "When not to use it" paragraph: do not use annual averages for contract escalators, tax figures, rent or a specific item, and do not use it for month-specific questions because the 2025 value is an 11-month average and annual averages hide within-year moves (the 2024 to 2025 case: $100 becomes $102.61). Include a link to the future-cost tool: [future inflation calculator](/inflation-calculator/). The Our Takeaway sentence: to compare past and present money, multiply by the CPI ratio of the two years; the result describes the average urban basket, so use it for rough purchasing-power comparisons and not for contracts, taxes or one item; it changes if BLS revises a year or you need a specific category. Basis: our internal calculation on published CPI-U data.

## Remaining sections (headings verbatim, in this order)
1. "How the CPI Formula Works": formula, worked $100 2000 to 2025 example with CPI values, annualised formula.
2. "Salary vs Inflation Check": the $50,000 in 2000 example; link [salary calculator](/salary-calculator/) once for converting pay periods.
3. "Why Calculators Start in 1913": per the history facts.
4. "Limits of an All-Items CPI-U Calculator": personal basket differs, annual averages, 11-month 2025, 2026 excluded; one link to Social Security: [Social Security COLA calculator](/social-security-cola-calculator/) for benefit adjustments (only say it is a separate tool for COLA estimates).
Internal routes allowed: /inflation-calculator/ /salary-calculator/ /social-security-cola-calculator/ /guides/build-wealth-during-high-inflation/.
The last body sentence of section 4 is a concrete next action: enter your start and end year in the historical inflation calculator above.

## FAQ questions (verbatim, in this order)
1. How is inflation calculated?
2. Are inflation calculators accurate?
3. Why do inflation calculators start in 1913?
4. How do I calculate inflation since 2020?
5. Can I calculate inflation by month?
6. Does this calculator include 2026?
7. How do I tell if my raise kept up with inflation?
8. What is $100 from 1980 worth today?
FAQ 4 answer uses the 2020 to 2025 numbers. FAQ 5: no, annual averages only; monthly CPI is on FRED (link the FRED URL). "Today" in FAQ 8 means 2025, the latest full-year average.
