import type { SpokeEntry } from "./types";

// Autocomplete pass (2026-12-09): historical inflation and bonus paycheck spokes. Prose via scripts/lib/content_gen.py
// (drafts + meta in reports/mindmap-pass/run-2026-12-09-autocomplete/drafts/). Tools: src/components/HistoricalInflationCalculator.tsx, BonusPaycheckCalculator.tsx.
export const AUTOCOMPLETE_1209_SPOKES: SpokeEntry[] = [
  {
    "published": "2026-12-09",
    "updated": "2026-12-09",
    "calculator": "inflation-calculator",
    "slug": "historical-inflation-calculator",
    "title": "Historical Inflation Calculator: Dollar Value by Year",
    "metaDescription": "Calculate how inflation changed purchasing power between 1913 and 2025 using historical CPI-U data. Compare dollar values, cumulative rates, and salaries.",
    "targetKeyword": "historical inflation calculator",
    "h1": "Historical Inflation Calculator",
    "introText": "A dollar in 2000 has the purchasing power of $1.87 in 2025, meaning $100 then equals $186.93 in 2025 due to an 86.9% rise in prices. To find what money from any past year is worth in another year, multiply your starting dollar amount by the ending year's Consumer Price Index (CPI) and divide by the starting year's index. The historical inflation calculator above runs that calculation across any two years from 1913 through 2025.\n\nFor instance, $100 in 1980 equals $390.66 in 2025. Over a shorter window, $100 in 2020 equals $124.38 in 2025. Entering an amount and two comparison dates displays the equivalent value alongside the annual inflation rate.",
    "howItWorks": "The historical inflation calculator calculates purchasing power adjustments using annual average Consumer Price Index for All Urban Consumers (CPI-U) index values. It divides the end year index by the start year index to determine the cumulative price ratio. Multiplying your starting cash amount by that ratio produces the target dollar value.\n\nThe calculator also evaluates annual compound changes and wage adjustments. It determines the annualized percentage rate across the span of years. When you enter wages, it compares your ending compensation against the target wage required to match average urban price changes.",
    "sections": [
      {
        "heading": "What Your Dollars Are Worth in Another Year",
        "body": "To convert purchasing power between years, multiply the starting amount by the target year price index and divide by the base year price index.\n\nIn our internal calculation, we converted $100 across three start years to 2025 using the [Federal Reserve Bank of Minneapolis](https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-) annual-average CPI-U table, which we cross-checked against monthly data from [FRED](https://fred.stlouisfed.org/series/CPIAUCNS).\n\n| Start year | CPI-U then | CPI-U 2025 | $100 becomes | Cumulative rise | Per year |\n|---|---|---|---|---|---|\n| 1980 | 82.4 | 321.9 | $390.66 | +290.66% | 3.07% |\n| 2000 | 172.2 | 321.9 | $186.93 | +86.93% | 2.53% |\n| 2020 | 258.8 | 321.9 | $124.38 | +24.38% | 4.46% |\n\nDo not use annual averages for contract escalators, tax figures, rent, or a specific item. Do not use annual averages for month-specific questions because the 2025 value is an 11-month average, and broad yearly averages hide within-year moves. Between 2024 and 2025, for example, $100 adjusted to $102.61. For forward-looking cost projections rather than historical conversions, check our [future inflation calculator](/inflation-calculator/).\n\nOur takeaway is that multiplying by the price index ratio gives a clear baseline for past purchasing power. The output reflects an average urban basket for broad comparisons, but it changes if federal agencies revise prior years or if your spending centers on a single category."
      },
      {
        "heading": "How the CPI Formula Works",
        "body": "The calculation uses the standard Consumer Price Index ratio published by federal agencies. The baseline formula states that the equivalent price in year two equals the price in year one multiplied by the year two index, divided by the year one index.\n\nConsider converting $100 from 2000 into 2025 dollars. The annual average index was 172.2 in 2000. In 2025, the index average reached 321.9.\n\nDividing 321.9 by 172.2 yields a price multiplier of 1.8693. Multiplying $100 by 1.8693 gives $186.93 in 2025 money. That shift represents an 86.93% cumulative price increase over 25 years.\n\nTo find the annualized rate across multiple years, take the total price ratio and raise it to the power of one divided by the number of years, then subtract one. Across the 25-year period between 2000 and 2025, that formula yields an average annual inflation rate of 2.53%."
      },
      {
        "heading": "Salary vs Inflation Check",
        "body": "Wage comparisons show whether earnings kept pace with broad consumer prices. Evaluating earnings between two distinct dates requires adjusting your baseline compensation by the cumulative change in price levels.\n\nFor example, an annual salary of $50,000 in 2000 required $93,466.90 in 2025 to buy the same average consumer basket. If your salary in 2025 was under $93,466.90, your real earnings declined despite any nominal raises.\n\nIf your pay in 2025 exceeded $93,466.90, your purchasing power expanded relative to the average basket. You can convert monthly or biweekly pay into yearly totals using our [salary calculator](/salary-calculator/) before running a wage comparison."
      },
      {
        "heading": "Why Calculators Start in 1913",
        "body": "Many historical CPI tables start in 1913 because that is the first year of the national index. That starting line traces directly to historical data collection by the federal government.\n\nAccording to documentation from the [Federal Reserve Bank of Minneapolis](https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-), the federal government began collecting family expenditure figures in 1917. \n\nIn 1921, the agency published a nationwide index that included estimates extending back to 1913. Data and collection methods starting in 1913 are considered generally compatible through the present day. For dates prior to 1913, the Minneapolis Fed maintains a separate reference table built on distinct historical estimates.\n\nStarting after 1978, the official series began reporting data as the Consumer Price Index for All Urban Consumers, known as the CPI-U. At The Modern Wallet, we rebuilt the annual average for every year from 1913 to 2025 as the mean of monthly series values from [FRED](https://fred.stlouisfed.org/series/CPIAUCNS). All 113 calculated annual averages matched the Minneapolis Fed table within 0.05 index points."
      },
      {
        "heading": "Limits of an All-Items CPI-U Calculator",
        "body": "The standard index measures spending patterns across a generalized urban household basket. Your personal expenses may look very different if your budget emphasizes a specific item or rent.\n\nAnnual index averages also obscure monthly price spikes and seasonal shifts. The 2025 index in this calculator is an 11-month average because data for October 2025 was not published. Calendar year 2026 is completely excluded from the dataset.\n\nBecause the calculator relies on generalized annual averages, it should not be used to calculate formal contract escalations or official tax liabilities. You can review our [Social Security COLA calculator](/social-security-cola-calculator/) for benefit adjustment estimates.\n\nTo examine your own dollar conversion across past decades, enter your start and end year in the historical inflation calculator above."
      }
    ],
    "commonMistakes": [
      "Using an annual average index to calculate legal contract escalations that require month-specific figures.",
      "Assuming an all-items consumer price index matches personal price changes in individual expense categories like rent.",
      "Treating the 2025 figure as a standard 12-month calendar average when it reflects an 11-month mean."
    ],
    "commonMistakesHeading": "Common Mistakes With This Calculator",
    "faqs": [
      {
        "question": "How is inflation calculated?",
        "answer": "Inflation is calculated by dividing the price index of the ending year by the price index of the starting year. That ratio is then multiplied by your starting dollar amount to determine equivalent purchasing power. Subtracting one from the ratio gives the cumulative percentage change."
      },
      {
        "question": "Are inflation calculators accurate?",
        "answer": "They accurately reflect the published index numbers for the average urban consumer basket. They do not reflect the exact price changes of individual goods, specific rental contracts, or local taxes. Your personal cost of living will differ based on what you buy."
      },
      {
        "question": "Why do inflation calculators start in 1913?",
        "answer": "The Bureau of Labor Statistics established a nationwide price index in 1921 that included compatible estimates back to 1913. The Minneapolis Fed describes the data and methods starting in 1913 as generally compatible through the present day. Price records prior to 1913 rely on separate historical estimates."
      },
      {
        "question": "How do I calculate inflation since 2020?",
        "answer": "Divide the 2025 index value of 321.9 by the 2020 index value of 258.8. That calculation shows prices rose 24.38% over that period. A purchase of $100 in 2020 requires $124.38 in 2025 to match that purchasing power."
      },
      {
        "question": "Can I calculate inflation by month?",
        "answer": "This calculator uses annual index averages rather than individual months. Monthly Consumer Price Index figures are available on [FRED](https://fred.stlouisfed.org/series/CPIAUCNS) for tracking short-term price movements. Annual averages smooth out short-term monthly fluctuations."
      },
      {
        "question": "Does this calculator include 2026?",
        "answer": "No, 2026 is excluded from this calculator. The dataset spans annual averages from 1913 through 2025. The 2025 figure represents an 11-month average because the October 2025 figure was not published."
      },
      {
        "question": "How do I tell if my raise kept up with inflation?",
        "answer": "Multiply your original pay by the end-year index and divide by the start-year index. For example, a $50,000 salary in 2000 needed to reach $93,466.90 in 2025 to preserve baseline purchasing power. If your current salary is above that adjusted threshold, your real earnings grew. To check a single raise against the current inflation rate, use the [raise calculator](/salary-calculator/raise-calculator/)."
      },
      {
        "question": "What is $100 from 1980 worth today?",
        "answer": "A $100 amount from 1980 equals $390.66 in 2025, which is the latest available annual average. The price index climbed from 82.4 in 1980 to 321.9 in 2025. That difference represents a 290.66% cumulative increase in prices."
      }
    ],
    "sources": [
      {
        "label": "Federal Reserve Bank of Minneapolis: Consumer Price Index, 1913-",
        "url": "https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-"
      },
      {
        "label": "FRED: Consumer Price Index for All Urban Consumers, not seasonally adjusted (CPIAUCNS)",
        "url": "https://fred.stlouisfed.org/series/CPIAUCNS"
      },
      {
        "label": "U.S. Bureau of Labor Statistics: Consumer Price Index",
        "url": "https://www.bls.gov/cpi/"
      }
    ],
    "toolHeading": "Convert dollars between any two years, 1913 to 2025",
    "toolSubheading": "Annual-average CPI-U. Pick a start year, an end year and an amount.",
    "islandId": "historical-inflation-calculator",
    "preset": {},
    "relatedSlugs": []
  },
  {
    "published": "2026-12-09",
    "updated": "2026-12-09",
    "calculator": "paycheck-calculator",
    "slug": "bonus-paycheck-calculator",
    "title": "Bonus Paycheck Calculator: 2026 Take-Home After Tax",
    "metaDescription": "Calculate your net take-home pay and tax withholding on a bonus. See flat 22% federal deductions, payroll taxes, and your estimated tax refund.",
    "targetKeyword": "bonus paycheck calculator",
    "h1": "Bonus Paycheck Calculator",
    "introText": "You keep 70.35% of a bonus paid separately under standard federal withholding before state taxes.\n\nOur bonus paycheck calculator applies the flat 22% federal supplemental rate to calculate deductions. Payroll taxes subtract an additional 6.2% for Social Security and 1.45% for Medicare.\n\nConsider a single worker earning $60,000 in regular wages who receives a $5,000 bonus. Federal withholding takes $1,100, while Social Security deducts $310 and Medicare takes $72.50. The bonus adds $600 of income tax in the 12% bracket, so roughly $500 comes back at filing.",
    "howItWorks": "The bonus paycheck calculator estimates your net payment by applying federal withholding rules and statutory payroll deductions. Under Internal Revenue Service (IRS) guidelines, employers withhold a flat 22% on supplemental wages paid separately from regular salary. If supplemental wages exceed $1 million in a calendar year, a mandatory 37% rate applies to the amount above that threshold.\n\nPayroll taxes apply to every bonus payment under federal law. Social Security takes 6.2% of wages up to the $184,500 wage base for 2026. Medicare withholds 1.45% on all earnings, plus an Additional Medicare Tax of 0.9% on wages exceeding $200,000.",
    "sections": [
      {
        "heading": "How Much of a Bonus You Keep",
        "body": "Federal rules treat bonuses as supplemental wages subject to specific withholding schedules. Employers can apply a flat 22% federal rate when a bonus is paid separately from regular wages. In our internal calculation, we modeled three bonuses with the flat 22% method using the 2026 brackets and the payroll rates in [IRS Topic 751](https://www.irs.gov/taxtopics/tc751).\n\n| Case | Withheld | You keep | Extra income tax the bonus adds | Likely result at filing |\n|---|---|---|---|---|\n| Scenario A: $5,000 bonus on $60,000 pay | $1,482.50 | $3,517.50 | $600 | $500 back |\n| Scenario B: $5,000 bonus on $150,000 pay | $1,482.50 | $3,517.50 | $1,200 | $100 owed |\n| Scenario C: $20,000 bonus on $100,000 pay | $5,930 | $14,070 | $4,400 | about even |\n\nThe flat 22% rate sets only what your employer withholds. Your final tax comes from your bracket when you file. A worker earning $40,000 who receives a $10,000 bonus has $2,965 withheld in total federal deductions. That bonus adds $1,200 in actual income tax, meaning $1,000 was over-withheld and returns at filing.\n\nA worker earning $150,000 owes $1,200 in tax on a $5,000 bonus in the 24% bracket. That earner has $100 less withheld than the tax owed. Your outcome also changes if an employer uses the aggregate method or pays more than $1 million at 37%.\n\nWhen an employer withholds the flat 22% on a separately paid bonus, a $5,000 bonus nets $3,517.50 before state tax. If your marginal bracket is under 22%, you will likely get part back at filing, and if it is higher you may owe more. This finding is based on our internal calculation using [IRS Publication 15](https://www.irs.gov/publications/p15). The outcome changes with the employer's chosen method or a bonus above $1 million. You can model regular paycheck deductions with the [paycheck calculator](/paycheck-calculator/)."
      },
      {
        "heading": "Flat 22% vs Aggregate Withholding",
        "body": "Employers choose between two withholding methods outlined in [IRS Publication 15](https://www.irs.gov/publications/p15) section 7. When an employer pays a bonus separately from regular wages, the payroll software can deduct a flat 22% for federal income tax. IRS rules state that no other percentage is permitted under this flat method.\n\nA higher withholding tier takes effect for high earners. If an employee receives more than $1 million in supplemental wages during a calendar year, mandatory withholding jumps to 37% on the excess. \n\nUnder the aggregate method, the employer adds the bonus to regular wages for that pay period. The payroll software calculates withholding as if the combined total were a single regular payment. This approach can shift your upfront deduction compared to the flat 22% method.\n\nFor example, consider an employee earning $60,000 annually paid biweekly who receives a $1,000 bonus. The flat method withholds $220 in federal income tax. The aggregate calculation estimates a lower federal deduction of $195.\n\nThe gap reverses on larger payouts. A $5,000 bonus for that same worker produces an estimated aggregate federal withholding of $1,127.46. That leaves a net payout of $3,490.04 before state taxes. The flat method yields $3,517.50 because it caps federal withholding at $1,100."
      },
      {
        "heading": "Why Your Final Tax Bill Can Differ",
        "body": "Withholding is an upfront estimate rather than your final tax liability. When you file your annual tax return, your bonus merges with regular salary into ordinary taxable income. Your final tax bill is determined by your annual tax bracket and deductions.\n\nUnder [IRS Revenue Procedure 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf), single filers receive a standard deduction of $16,100 for 2026. The 10% rate covers taxable income up to $12,400. The 12% rate applies to income up to $50,400.\n\nThe 22% bracket spans income up to $105,700. The 24% bracket reaches up to $201,775. Income above those levels faces a 32% rate up to $256,225.\n\nThe highest brackets are 35% up to $640,600 and 37% on remaining income. The flat 22% withholding rate matches your tax rate only if your bonus sits in the 22% bracket. If your regular wages place you in the 12% bracket, the 22% withholding rate over-collects tax.\n\nWorkers in the 24% bracket face the opposite outcome, because the flat 22% deduction takes less than the marginal rate. Those workers may owe extra tax at filing unless other withholding covers the gap. You can estimate your bracket using our [tax bracket calculator](/tax-bracket-calculator/)."
      },
      {
        "heading": "Payroll Taxes on a Bonus",
        "body": "In addition to federal income tax, bonuses are subject to federal payroll taxes. These mandatory taxes fund Social Security and Medicare. Payroll taxes are deducted from bonus pay regardless of which income tax method your employer selects.\n\nAccording to [IRS Topic no. 751](https://www.irs.gov/taxtopics/tc751), Social Security tax is assessed at 6.2%. This tax applies to wages up to the $184,500 wage base limit for 2026. Once your total annual earnings cross $184,500, no further Social Security tax is withheld.\n\nMedicare tax applies to all earnings with no annual cap. The standard Medicare deduction is 1.45% on every dollar of bonus pay. An Additional Medicare Tax of 0.9% is withheld on wages exceeding $200,000 in a calendar year.\n\nYour final Additional Medicare Tax liability depends on filing status as explained in [IRS Topic no. 560](https://www.irs.gov/taxtopics/tc560). The annual threshold is $250,000 for married couples filing jointly. The threshold is $125,000 for married individuals filing separately and $200,000 for single taxpayers."
      },
      {
        "heading": "What the Bonus Calculator Leaves Out",
        "body": "Our calculation provides a baseline estimate of your net bonus pay, but real paychecks include personal deductions. Your employer may apply different withholding rules or pretax allocations before issuing payment.\n\nThe bonus paycheck calculator does not include the following items:\n\n- State and local income taxes: The calculator models federal taxes only and leaves out state or local withholding.\n- Pretax retirement contributions: Deductions for a 401(k) plan reduce taxable wages but are not factored in here.\n- Prior supplemental earnings: The model assumes you have not received earlier supplemental wages this year.\n- Payroll software adjustments: The aggregate estimate uses annualized bracket projections rather than internal [IRS Publication 15-T](https://www.irs.gov/publications/p15t) wage tables.\n\nYour final paycheck depends on your company's payroll system and your current benefit elections. Enter your bonus amount and annual salary into the bonus paycheck calculator above to view your estimated take-home pay and tax breakdown."
      }
    ],
    "commonMistakes": [
      "Assuming that a bonus is taxed permanently at 22% rather than treated as ordinary income at annual tax filing.",
      "Believing that supplemental wage withholding at 22% plus payroll taxes means your bonus tax rate is 40%.",
      "Forgetting that payroll software using the aggregate method taxes a bonus alongside regular wages for that pay period."
    ],
    "commonMistakesHeading": "Common Mistakes With This Calculator",
    "faqs": [
      {
        "question": "How do you calculate your bonus pay?",
        "answer": "Calculate your net bonus pay by subtracting federal withholding, Social Security, and Medicare taxes from your gross bonus amount. Under the flat method, subtract 22% for federal income tax and 6.2% for Social Security up to $184,500. Medicare requires an additional 1.45% deduction. A $5,000 bonus results in $1,482.50 in total federal deductions, leaving $3,517.50 before state taxes."
      },
      {
        "question": "Is bonus taxed at 40%?",
        "answer": "No. The federal supplemental withholding rate is 22% on bonuses up to $1 million. Supplemental wages paid above $1 million face a mandatory 37% federal withholding rate. When combined with 7.65% for payroll taxes, the standard upfront federal deduction is 29.65%."
      },
      {
        "question": "How much will I get taxed on a $10,000 bonus?",
        "answer": "A $10,000 bonus has $2,200 withheld for federal income tax under the flat method. Social Security takes $620, and Medicare takes $145. Total withholding is $2,965, leaving a net payout of $7,035 before state taxes."
      },
      {
        "question": "How much tax will I pay if I get a bonus?",
        "answer": "Your final tax depends on your total taxable income and marginal tax bracket for the year. A bonus is added to your regular earnings and taxed at standard income tax rates. Upfront withholding is set at 22% flat, but any difference between that rate and your actual bracket is settled when you file your tax return."
      },
      {
        "question": "Why was my bonus taxed so much?",
        "answer": "A bonus feels heavily taxed because federal rules require flat 22% withholding on supplemental wages plus 7.65% in payroll taxes. That produces a combined upfront federal deduction of 29.65% before state taxes. If your regular earnings sit in the 12% bracket, the extra withholding will come back as a refund when you file."
      },
      {
        "question": "Can I reduce the tax withheld from a bonus?",
        "answer": "You cannot change the statutory flat 22% rate if your employer uses the separate payment method. However, updating your withholding settings using the [W-4 withholding guide](/guides/w-4-withholding-allowances/) can adjust regular paycheck withholding throughout the year. The employer determines whether to use the flat 22% rate or the aggregate method on supplemental payments."
      },
      {
        "question": "Is a bonus taxed differently from regular pay?",
        "answer": "A bonus is withheld differently upfront but is not taxed differently on your annual return. The IRS treats bonuses as supplemental wages, which allows employers to withhold at a flat 22% rate. At tax filing, the bonus combines with your regular wages and is taxed under standard 2026 income tax brackets."
      },
      {
        "question": "Does a bonus affect my tax refund?",
        "answer": "A bonus can increase your tax refund or reduce the amount you owe. If your regular earnings place you in the 10% or 12% bracket, withholding at 22% takes more than your final tax liability. That surplus withholding is credited to your return and sent back as a refund. If you also got a pay raise, the [raise calculator](/salary-calculator/raise-calculator/) shows your new base pay and what it adds to each paycheck."
      }
    ],
    "sources": [
      {
        "label": "IRS Publication 15 (2026), section 7: supplemental wages",
        "url": "https://www.irs.gov/publications/p15"
      },
      {
        "label": "IRS Topic no. 751, Social Security and Medicare withholding rates",
        "url": "https://www.irs.gov/taxtopics/tc751"
      },
      {
        "label": "IRS Topic no. 560, Additional Medicare Tax",
        "url": "https://www.irs.gov/taxtopics/tc560"
      },
      {
        "label": "IRS Revenue Procedure 2025-32 (2026 inflation adjustments)",
        "url": "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"
      }
    ],
    "toolHeading": "See what a bonus nets after withholding",
    "toolSubheading": "Flat 22% or aggregate method, 2026 rates, federal and payroll tax.",
    "islandId": "bonus-paycheck-calculator",
    "preset": {},
    "relatedSlugs": []
  }
];
