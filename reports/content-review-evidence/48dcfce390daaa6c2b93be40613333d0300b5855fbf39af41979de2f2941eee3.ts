import type { StateOverride } from "./types";

// Mortgage calculator by state (mindmap-pass 2026-12-13, action A2). One override per state with a verified rate.
// Rates: Tax Foundation, Property Taxes by State and County, 2026 (Table 2, 2024 American Community Survey), the same
// source as /guides/property-tax-by-state-mortgage-payment/. Prose generated through scripts/lib/content_gen.py.
// Only these 19 states carry a preset; the parent spoke lists them in `stateVariants`.

export const MORTGAGE_BY_STATE_OVERRIDES: Record<string, StateOverride> = {
  "ohio": {
    "title": "Ohio (OH) Mortgage Calculator With Property Tax",
    "metaDescription": "Ohio (OH) mortgage calculator with property tax. Uses the 1.36% state average (Tax Foundation, 2024). On a $400,000 home that adds $453.33 a month.",
    "h1": "Ohio Mortgage Calculator: Payment With Property Tax",
    "introText": "Your monthly payment on a $400,000 home in Ohio would be $2,653.85 under our baseline example, including $453.33 in monthly property taxes at the state's 1.36% average rate. You can test custom terms in the Ohio mortgage calculator above.\n\nAccording to the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/), Ohio's 1.36% effective rate ranks 8th highest of 50 states, down from 1.41% in the 2023 column. That effective rate is a statewide average rather than an individual tax bill.",
    "preset": {
      "stateSlug": "ohio",
      "taxRatePct": 1.36
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Ohio: Principal, Interest and Property Tax",
        "body": "For a $400,000 home with 20% down, the loan is $320,000. At a 6.75% interest rate over 30 years, monthly principal and interest equal $2,075.51. Adding $453.33 for property taxes and $125.00 for insurance ($1,500 a year) brings the baseline total to $2,653.85, assuming zero private mortgage insurance (PMI) and zero homeowners association (HOA) fees.\n\nIn our internal payment analysis, we modeled Ohio at $300,000, $400,000 and $500,000. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, monthly totals are $2,021.64 at $300,000, $2,653.85 at $400,000, and $3,286.06 at $500,000. On the $400,000 home, Ohio's tax line is $173.34 a month below the highest in our 19-state set (New Jersey and Illinois at 1.88%) and $293.33 a month above the lowest (Arizona at 0.48%).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $340.00 | $125.00 | $2,021.64 |\n| $400,000 | $2,075.51 | $453.33 | $125.00 | $2,653.85 |\n| $500,000 | $2,594.39 | $566.67 | $125.00 | $3,286.06 |\n\nWhen to walk away (counterexample): skip the 1.36% state average if your county rate is higher. If your county rate were 0.50 percentage points above average (1.86% instead of 1.36%), monthly tax on the $400,000 home would rise by $166.67, bringing your total to $2,820.52. Check your actual county tax bill and use our [property tax calculator](/property-tax-calculator/) before finalizing a budget.\n\nMany lenders require escrow for taxes and insurance, which the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/) notes will adjust when those bills change. To test other payment scenarios, use our principal, interest, taxes, and insurance ([PITI mortgage calculator](/mortgage/piti-calculator/)) or consult our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Ohio for a mortgage payment?",
        "answer": "Ohio's effective property tax rate is 1.36%, ranked 8th highest of 50 states by the Tax Foundation (down from 1.41% in the 2023 column). This is a statewide average, not a tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Ohio?",
        "answer": "Property tax on a $400,000 home in Ohio is $453.33 a month ($5,440.00 a year) at the 1.36% state average. County rates change this amount."
      }
    ]
  },
  "texas": {
    "title": "Texas (TX) Mortgage Calculator With Property Tax",
    "metaDescription": "Texas (TX) mortgage calculator with property tax. Uses the 1.40% state average (Tax Foundation, 2024). On a $400,000 home that adds $466.67 a month.",
    "h1": "Texas Mortgage Calculator: Payment With Property Tax",
    "introText": "Your monthly mortgage payment in Texas would be $2,667.18 on a $400,000 baseline home, including $466.67 in monthly property taxes based on the state's 1.40% effective rate. This Texas mortgage calculator example assumes a 20% down payment, a 6.75% interest rate, and a 30-year loan term.\n\nMany lenders require you to pay taxes and homeowners insurance through an escrow account, as noted by the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/). When your local taxes change, your monthly escrow bill adjusts to match. You can test your own home price and financing numbers above to plan your monthly housing budget.",
    "preset": {
      "stateSlug": "texas",
      "taxRatePct": 1.4
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Texas: Principal, Interest and Property Tax",
        "body": "To see how this baseline payment works on a $400,000 home purchase, break the total into its core components. A 20% down payment leaves a $320,000 loan balance. At a 6.75% fixed interest rate over 30 years, principal and interest come to $2,075.51 every month. Adding the state average property tax of $466.67 ($5,600.00 annually) and a $125.00 monthly insurance placeholder ($1,500.00 a year) brings the full payment to $2,667.18.\n\nIn our internal payment analysis, we modeled Texas at $300,000, $400,000 and $500,000 purchase prices. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, the total monthly payments come out to $2,031.64 for $300,000, $2,667.18 for $400,000, and $3,302.73 for $500,000. For a $400,000 home, Texas's tax line sits $160.00 a month below the highest states in our 19-state set (New Jersey and Illinois at $626.67) and $306.67 a month above the lowest state (Arizona at $160.00).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $350.00 | $125.00 | $2,031.64 |\n| $400,000 | $2,075.51 | $466.67 | $125.00 | $2,667.18 |\n| $500,000 | $2,594.39 | $583.33 | $125.00 | $3,302.73 |\n\nWhen to walk away (counterexample): Walk away from statewide estimates if your county rate is higher. If an assumed county rate sits 0.50 percentage points above the 1.40% average at 1.90%, the tax payment on a $400,000 home rises by $166.67 each month. That increase drives your total payment to $2,833.85 a month. You should check your actual county tax bill and run your exact numbers through our [property tax calculator](/property-tax-calculator/).\n\nTo model private mortgage insurance (PMI) or different down payment amounts, enter your figures into our [PITI mortgage calculator](/mortgage/piti-calculator/). You can also compare Texas against other regions by reading our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) or checking the [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/) hub."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Texas for a mortgage payment?",
        "answer": "Texas has a 1.40% average effective property tax rate, ranking 7th highest among all 50 states according to 2024 data published by the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/). This figure is a statewide average rather than an individual tax bill, down from 1.47% reported in the 2023 table column."
      },
      {
        "question": "How much is property tax on a $400,000 home in Texas?",
        "answer": "Property tax on a $400,000 home in Texas is $466.67 a month, which equals $5,600.00 a year at the 1.40% statewide average rate. Your actual payment will change depending on your specific county tax bill."
      }
    ]
  },
  "florida": {
    "title": "Florida (FL) Mortgage Calculator With Property Tax",
    "metaDescription": "Florida (FL) mortgage calculator with property tax. Uses the 0.78% state average (Tax Foundation, 2024). On a $400,000 home that adds $260.00 a month.",
    "h1": "Florida Mortgage Calculator: Payment With Property Tax",
    "introText": "At Florida's effective property tax rate of 0.78%, monthly property tax on a $400,000 baseline home is $260.00, giving a total monthly payment of $2,460.51 as an example. Use this Florida mortgage calculator to model your monthly payment across different loan balances.\n\nUnder [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/) guidelines, lenders often require property taxes and insurance to be paid through an escrow account. The escrow portion of your payment changes whenever local tax bills or insurance premiums adjust. You can compare how other states handle these lines on our [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/) hub.",
    "preset": {
      "stateSlug": "florida",
      "taxRatePct": 0.78
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Florida: Principal, Interest and Property Tax",
        "body": "On a $400,000 home purchase with 20% down ($80,000), your loan balance is $320,000. At a 6.75% interest rate over a 30-year term, your monthly principal and interest payment is $2,075.51. Adding $260.00 in property tax and a $125.00 monthly insurance placeholder ($1,500 annually) brings your total payment to $2,460.51, with private mortgage insurance (PMI) and association fees set at $0.\n\nIn our internal payment analysis, we modeled Florida at $300,000, $400,000 and $500,000 purchase prices. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, the total monthly payments are $1,876.64 for a $300,000 home, $2,460.51 for a $400,000 home, and $3,044.39 for a $500,000 home. Florida's $260.00 tax line on the $400,000 home is $366.67 below the highest in our 19-state set (New Jersey and Illinois at 1.88% or $626.67 a month) and $100.00 above the lowest (Arizona at 0.48% or $160.00 a month).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $195.00 | $125.00 | $1,876.64 |\n| $400,000 | $2,075.51 | $260.00 | $125.00 | $2,460.51 |\n| $500,000 | $2,594.39 | $325.00 | $125.00 | $3,044.39 |\n\nWhen to walk away (counterexample): skip this statewide average if your county rate runs higher. If your county rate were 0.50 percentage points above the state average at 1.28%, property tax on a $400,000 home rises by $166.67 a month, bringing your total monthly payment to $2,627.18. Check your local bill with our [property tax calculator](/property-tax-calculator/).\n\nTo test your full principal, interest, taxes, and insurance (PITI) budget, use our [PITI mortgage calculator](/mortgage/piti-calculator/). You can also review regional rates in our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) or check borrowing limits with our [mortgage affordability calculator](/mortgage/affordability-calculator/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Florida for a mortgage payment?",
        "answer": "Florida has an effective property tax rate of 0.78%, ranking 27th highest of 50 states in Table 2 of the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) 2026 report, down from 0.80% in its 2023 column. Sourced from 2024 American Community Survey data, this figure is a statewide average, not a specific tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Florida?",
        "answer": "Property tax on a $400,000 home in Florida averages $260.00 a month ($3,120.00 a year) at the 0.78% statewide average rate. Actual county rates vary and will change this payment."
      }
    ]
  },
  "colorado": {
    "title": "Colorado (CO) Mortgage Calculator With Property Tax",
    "metaDescription": "Colorado (CO) mortgage calculator with property tax. Uses the 0.50% state average (Tax Foundation, 2024). On a $400,000 home that adds $166.67 a month.",
    "h1": "Colorado Mortgage Calculator: Payment With Property Tax",
    "introText": "Using a Colorado mortgage calculator with a 0.50% effective property tax rate, your total monthly payment on an example $400,000 home is $2,367.18, including $166.67 in property taxes. This labeled baseline assumes 20% down, a 6.75% interest rate on a 30-year term, and $125.00 a month for homeowners insurance.\n\nMany lenders require property taxes and homeowners insurance to be paid through an [escrow account](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/). Because your monthly escrow payment changes whenever local taxes or insurance premiums adjust, your ongoing housing payment will change over time.",
    "preset": {
      "stateSlug": "colorado",
      "taxRatePct": 0.5
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Colorado: Principal, Interest and Property Tax",
        "body": "On a $400,000 Colorado home, a 20% down payment leaves a $320,000 loan balance. At a 6.75% interest rate over 30 years, principal and interest equal $2,075.51 a month. Adding $166.67 in property taxes ($2,000.00 a year) and a $125.00 insurance placeholder ($1,500.00 a year) brings your total monthly payment to $2,367.18, assuming $0 for private mortgage insurance (PMI) and $0 for homeowner association fees.\n\nIn our internal payment analysis, we modeled Colorado at $300,000, $400,000 and $500,000 purchase prices. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, total monthly payments are $1,806.64 for a $300,000 home, $2,367.18 for a $400,000 home, and $2,927.73 for a $500,000 home. On the $400,000 home, Colorado's tax line sits $460.00 a month below New Jersey and Illinois (1.88%) and $6.67 a month above Arizona (0.48%) in our 19-state set.\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $125.00 | $125.00 | $1,806.64 |\n| $400,000 | $2,075.51 | $166.67 | $125.00 | $2,367.18 |\n| $500,000 | $2,594.39 | $208.33 | $125.00 | $2,927.73 |\n\nWhen to walk away (counterexample): do not rely on the 0.50% state average if your county bills a higher rate. If your county rate were 0.50 percentage points above the state average (1.00% instead of 0.50%), taxes on a $400,000 home would rise by $166.67 a month, bringing your total payment to $2,533.85. Check your county tax bill and test your figures using our [property tax calculator](/property-tax-calculator/).\n\nTo calculate your total payment including principal, interest, taxes, and insurance (PITI), adjust your numbers in our [PITI mortgage calculator](/mortgage/piti-calculator/). You can also review how effective rates compare across the country in our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Colorado for a mortgage payment?",
        "answer": "Colorado has an effective property tax rate of 0.50%, ranked 44th highest of 50 states in the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) 2026 report based on 2024 American Community Survey data. This is a statewide average, not an individual tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Colorado?",
        "answer": "At Colorado's 0.50% average rate, property tax on a $400,000 home is $166.67 a month ($2,000.00 a year). Local county rates will change that number."
      }
    ]
  },
  "california": {
    "title": "California (CA) Mortgage Calculator With Property Tax",
    "metaDescription": "California (CA) mortgage calculator with property tax. Uses the 0.70% state average (Tax Foundation, 2024). On a $400,000 home that adds $233.33 a month.",
    "h1": "California Mortgage Calculator: Payment With Property Tax",
    "introText": "At California's 0.70% average effective property tax rate, monthly property tax on a baseline $400,000 home is $233.33, making your total monthly payment $2,433.85 in this example. You can test your purchase price with our California mortgage calculator above assuming 20% down, 6.75% interest over 30 years, and a $125.00 monthly insurance placeholder.\n\nAccording to the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/), many lenders require taxes and insurance to be paid through escrow. The escrow payment changes when taxes or insurance change.",
    "preset": {
      "stateSlug": "california",
      "taxRatePct": 0.7
    },
    "sections": [
      {
        "heading": "Mortgage Payment in California: Principal, Interest and Property Tax",
        "body": "On a $400,000 purchase with 20% down, your loan is $320,000. At a 6.75% interest rate over 30 years, monthly principal and interest is $2,075.51. Adding $233.33 for property tax ($2,800.00 a year) and $125.00 for homeowners insurance brings the total monthly payment to $2,433.85, with $0 for private mortgage insurance (PMI) and $0 homeowner association dues.\n\nIn our internal payment analysis, we modeled California at $300,000, $400,000 and $500,000 home values. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, total monthly payments reach $1,856.64, $2,433.85, and $3,011.06. Data from the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) shows California's 2024 effective property tax rate unchanged at 0.70%, ranking 32nd highest of 50 states. In our 19-state set, California's tax line on a $400,000 home is $393.34 a month below the highest (New Jersey and Illinois at 1.88%, or $626.67 a month) and $73.33 a month above the lowest (Arizona at 0.48%, or $160.00 a month).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $175.00 | $125.00 | $1,856.64 |\n| $400,000 | $2,075.51 | $233.33 | $125.00 | $2,433.85 |\n| $500,000 | $2,594.39 | $291.67 | $125.00 | $3,011.06 |\n\nWhen to walk away (counterexample): California's 0.70% effective rate is a statewide average, not a tax bill. If your county rate were 0.50 percentage points above average (1.20% instead of 0.70%), tax on the $400,000 home would rise by $166.67 a month to a total of $2,600.52. Check your county tax bill and enter your local rate into our [property tax calculator](/property-tax-calculator/) for accurate numbers.\n\nTo test other inputs, enter your numbers into our [PITI mortgage calculator](/mortgage/piti-calculator/) (covering principal, interest, taxes, and insurance). You can also review state comparisons in our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) or check our [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/) directory."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in California for a mortgage payment?",
        "answer": "California's 2024 effective property tax rate is 0.70%, ranking 32nd highest of 50 states in Table 2 of the 2026 Tax Foundation report. It is a statewide average, not an individual tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in California?",
        "answer": "At California's 0.70% average rate, property tax on a $400,000 home is $233.33 a month, or $2,800.00 a year. Local county rates vary, so your actual bill may differ."
      }
    ]
  },
  "arizona": {
    "title": "Arizona (AZ) Mortgage Calculator With Property Tax",
    "metaDescription": "Arizona (AZ) mortgage calculator with property tax. Uses the 0.48% state average (Tax Foundation, 2024). On a $400,000 home that adds $160.00 a month.",
    "h1": "Arizona Mortgage Calculator: Payment With Property Tax",
    "introText": "Your monthly mortgage payment in Arizona would be $2,360.51 on a $400,000 baseline home example, including $160.00 for property taxes at the 0.48% state average effective rate. Use this Arizona mortgage calculator to test loan amounts and interest rates for your budget.\n\nMany lenders require taxes and insurance paid through escrow accounts, as noted by the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/). Escrow payments change when taxes adjust, which you can compare on our [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/) hub.",
    "preset": {
      "stateSlug": "arizona",
      "taxRatePct": 0.48
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Arizona: Principal, Interest and Property Tax",
        "body": "For a $400,000 purchase with 20% down ($80,000) and a $320,000 loan at 6.75% for 30 years, principal and interest is $2,075.51. Adding $160.00 in property taxes ($1,920.00 a year) and a $125.00 monthly insurance placeholder ($1,500 a year) totals $2,360.51, with $0 for private mortgage insurance (PMI) and $0 for homeowners association dues.\n\nIn our internal payment analysis, we modeled Arizona at $300,000, $400,000 and $500,000. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, monthly payments are $1,801.64 for $300,000 (loan $240,000, principal and interest $1,556.64, tax $120.00), $2,360.51 for $400,000, and $2,919.39 for $500,000 (loan $400,000, principal and interest $2,594.39, tax $200.00). In our 19-state set, Arizona has the lowest rate at 0.48% ($160.00 a month on a $400,000 home), which is $0.00 above the lowest and $466.67 below the highest states, New Jersey and Illinois at 1.88% ($626.67 a month).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $120.00 | $125.00 | $1,801.64 |\n| $400,000 | $2,075.51 | $160.00 | $125.00 | $2,360.51 |\n| $500,000 | $2,594.39 | $200.00 | $125.00 | $2,919.39 |\n\nWhen to walk away (counterexample): skip relying on this baseline if your county rate exceeds the state average. If your county rate were 0.50 percentage points above the state average (0.98% instead of 0.48%), tax on the $400,000 home would rise by $166.67 a month, and the total would be $2,527.18 a month. Check your county tax bill in our [property tax calculator](/property-tax-calculator/).\n\nTo test custom loan terms, use our [PITI mortgage calculator](/mortgage/piti-calculator/), which totals principal, interest, taxes, and insurance (PITI). You can also review regional tax differences in our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Arizona for a mortgage payment?",
        "answer": "Arizona's effective property tax rate is 0.48%, ranked 47th highest of 50 states in the 2024 [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) report (down from 0.51% in 2023). This is a statewide average, not a tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Arizona?",
        "answer": "Property tax on a $400,000 home in Arizona is $160.00 a month ($1,920.00 a year) at the 0.48% state average. County rates change your payment."
      }
    ]
  },
  "wisconsin": {
    "title": "Wisconsin (WI) Mortgage Calculator With Property Tax",
    "metaDescription": "Wisconsin (WI) mortgage calculator with property tax. Uses the 1.32% state average (Tax Foundation, 2024). On a $400,000 home that adds $440.00 a month.",
    "h1": "Wisconsin Mortgage Calculator: Payment With Property Tax",
    "introText": "At Wisconsin's 1.32% average property tax rate, monthly property tax on a baseline $400,000 home is $440.00, giving a total monthly payment of $2,640.51 as an example. You can enter your loan details in this Wisconsin mortgage calculator to see your monthly payment.\n\nAccording to the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/), Wisconsin's 2024 effective rate is 1.32%, ranked 10th highest among all 50 states and down from 1.39% in 2023. Lenders typically collect taxes and insurance via escrow, as explained by the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/), so tax changes directly affect your required payment.",
    "preset": {
      "stateSlug": "wisconsin",
      "taxRatePct": 1.32
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Wisconsin: Principal, Interest and Property Tax",
        "body": "On a $400,000 home with 20% down ($80,000), your loan is $320,000. At 6.75% interest over 30 years, principal and interest total $2,075.51 a month. Adding $440.00 for property tax ($5,280.00 annually) and a $125.00 insurance placeholder ($1,500.00 a year) brings the monthly payment to $2,640.51 with $0 private mortgage insurance (PMI) and $0 homeowners association dues.\n\nIn our internal payment analysis, we modeled Wisconsin at $300,000, $400,000 and $500,000 purchase prices. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, the monthly totals are $2,011.64 for $300,000 ($330.00 tax), $2,640.51 for $400,000 ($440.00 tax), and $3,269.39 for $500,000 ($550.00 tax). Wisconsin's tax on the $400,000 home is $186.67 a month below the highest in our 19-state set (New Jersey and Illinois at $626.67) and $280.00 above the lowest (Arizona at $160.00).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $330.00 | $125.00 | $2,011.64 |\n| $400,000 | $2,075.51 | $440.00 | $125.00 | $2,640.51 |\n| $500,000 | $2,594.39 | $550.00 | $125.00 | $3,269.39 |\n\nWhen to walk away (counterexample): skip the 1.32% state average if your county rate is higher. If your county rate were 0.50 percentage points above average at 1.82%, tax on the $400,000 home would rise by $166.67 a month, reaching $2,807.18 total. Use your actual county tax bill in our [property tax calculator](/property-tax-calculator/) before deciding on a loan size.\n\nTo review your full principal, interest, taxes, and insurance (PITI) payment, use our [PITI mortgage calculator](/mortgage/piti-calculator/). You can also compare state rates in our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Wisconsin for a mortgage payment?",
        "answer": "Wisconsin's effective property tax rate is 1.32%, ranked 10th highest of 50 states by the Tax Foundation from 2024 data. This rate is a statewide average, not an individual tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Wisconsin?",
        "answer": "Property tax on a $400,000 home in Wisconsin is $440.00 a month ($5,280.00 a year) at the 1.32% state average. County rates vary and will change that amount."
      }
    ]
  },
  "oregon": {
    "title": "Oregon (OR) Mortgage Calculator With Property Tax",
    "metaDescription": "Oregon (OR) mortgage calculator with property tax. Uses the 0.81% state average (Tax Foundation, 2024). On a $400,000 home that adds $270.00 a month.",
    "h1": "Oregon Mortgage Calculator: Payment With Property Tax",
    "introText": "Your monthly mortgage payment in Oregon would be $2,470.51 on a baseline $400,000 home example, which includes $270.00 in monthly property taxes at the state average rate of 0.81%. This Oregon mortgage calculator baseline assumes you put 20% down ($80,000) on a 30-year fixed loan at 6.75%, leaving private mortgage insurance (PMI) and homeowners association fees at $0. It also includes an estimated $125.00 monthly homeowners insurance placeholder.\n\nMany lenders require taxes and insurance be paid through an escrow account. According to the [CFPB](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/), your escrow payment changes whenever actual property taxes or insurance premiums change over time.",
    "preset": {
      "stateSlug": "oregon",
      "taxRatePct": 0.81
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Oregon: Principal, Interest and Property Tax",
        "body": "On a $400,000 purchase with 20% down ($80,000), your loan balance is $320,000. At a 6.75% interest rate over 30 years, principal and interest equal $2,075.51 a month. Adding the state average property tax of $270.00 ($3,240.00 a year) and the $125.00 insurance placeholder ($1,500.00 a year) brings the total monthly payment to $2,470.51.\n\nIn our internal payment analysis, we modeled Oregon at $300,000, $400,000 and $500,000. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, monthly totals are $1,884.14 for the $300,000 home ($240,000 loan; $1,556.64 principal and interest; $202.50 tax), $2,470.51 for the $400,000 home, and $3,056.89 for the $500,000 home ($400,000 loan; $2,594.39 principal and interest; $337.50 tax). On the $400,000 baseline, Oregon's tax line is $356.67 below the highest in our 19-state set (New Jersey and Illinois at 1.88%, or $626.67 a month) and $110.00 above the lowest (Arizona at 0.48%, or $160.00 a month).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $202.50 | $125.00 | $1,884.14 |\n| $400,000 | $2,075.51 | $270.00 | $125.00 | $2,470.51 |\n| $500,000 | $2,594.39 | $337.50 | $125.00 | $3,056.89 |\n\nWhen to walk away (counterexample): skip the state average if your county tax rate runs higher. If your county rate were 0.50 percentage points above the state average (1.31% instead of 0.81%), tax on the $400,000 home would rise by $166.67 a month, creating a $2,637.18 total payment. Check your county tax bill and enter your figures into our [property tax calculator](/property-tax-calculator/) rather than relying on state-level averages.\n\nTo test custom loan terms, enter your details into our [PITI mortgage calculator](/mortgage/piti-calculator/) (principal, interest, taxes, and insurance). You can also evaluate other regions in our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Oregon for a mortgage payment?",
        "answer": "Oregon's average effective property tax rate is 0.81%, ranking 24th highest among all 50 states according to [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) data for 2024 (down from 0.83% in the 2023 table). This figure is a statewide average of real taxes paid divided by home value, not an individual tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Oregon?",
        "answer": "At the 0.81% state average, property tax is $270.00 a month, which equals $3,240.00 a year. Your local county tax rate will change that payment."
      }
    ]
  },
  "new-jersey": {
    "title": "New Jersey (NJ) Mortgage Calculator With Property Tax",
    "metaDescription": "New Jersey (NJ) mortgage calculator with property tax. Uses the 1.88% state average (Tax Foundation, 2024). On a $400,000 home that adds $626.67 a month.",
    "h1": "New Jersey Mortgage Calculator: Payment With Property Tax",
    "introText": "Your monthly mortgage payment in New Jersey on a baseline $400,000 home is $2,827.18, which includes $626.67 in property taxes based on the state average effective rate of 1.88%. At The Modern Wallet, our New Jersey mortgage calculator presets this average so you can quickly see how tax impacts your total housing budget.\n\nAccording to the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/), many lenders require you to pay taxes and homeowners insurance through an escrow account. The escrow payment changes when taxes or insurance change.",
    "preset": {
      "stateSlug": "new-jersey",
      "taxRatePct": 1.88
    },
    "sections": [
      {
        "heading": "Mortgage Payment in New Jersey: Principal, Interest and Property Tax",
        "body": "On a $400,000 home purchase with a 20% down payment, your starting loan balance is $320,000. At a 6.75% interest rate over a 30-year term, principal and interest equal $2,075.51 a month. Adding New Jersey's 1.88% effective property tax rate brings a monthly tax expense of $626.67, or $7,520.00 each year. With a placeholder homeowners insurance premium of $125.00 a month ($1,500.00 annually) and zero private mortgage insurance (PMI) or homeowners association fees, your full monthly payment reaches $2,827.18.\n\nIn our internal payment analysis, we modeled New Jersey at $300,000, $400,000 and $500,000 purchase prices. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, the monthly payment is $2,151.64 for a $300,000 home ($470.00 tax), $2,827.18 for a $400,000 home ($626.67 tax), and $3,502.73 for a $500,000 home ($783.33 tax). On the $400,000 home, New Jersey sits $0.00 a month below the highest tax line in our 19-state set (tied with Illinois at 1.88%) and $466.67 a month above the lowest state (Arizona at 0.48% or $160.00 a month).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $470.00 | $125.00 | $2,151.64 |\n| $400,000 | $2,075.51 | $626.67 | $125.00 | $2,827.18 |\n| $500,000 | $2,594.39 | $783.33 | $125.00 | $3,502.73 |\n\nWhen to walk away (counterexample): do not rely on this baseline if your local county rate diverges sharply from the statewide number. For example, if your county rate were 0.50 percentage points above the state average (2.38% instead of 1.88%), the tax line on that $400,000 home would rise by $166.67 a month, lifting your total monthly outlay to $2,993.85.\n\nTo stress-test your numbers with exact bills, take your local tax figures to our [PITI mortgage calculator](/mortgage/piti-calculator/) to review principal, interest, taxes, and insurance (PITI) side by side. You can also benchmark other jurisdictions using our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) or test local levies directly in our [property tax calculator](/property-tax-calculator/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in New Jersey for a mortgage payment?",
        "answer": "New Jersey's effective property tax rate is 1.88%, ranked 1st highest among all 50 states according to 2024 American Community Survey data reported by the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) (down from 1.98% in their 2023 column). This figure represents a statewide average across owner-occupied housing rather than an individual tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in New Jersey?",
        "answer": "At the statewide average rate of 1.88%, property tax on a $400,000 home is $626.67 a month, which equals $7,520.00 a year. Actual payments change depending on your specific county rate."
      }
    ]
  },
  "pennsylvania": {
    "title": "Pennsylvania (PA) Mortgage Calculator With Property Tax",
    "metaDescription": "Pennsylvania (PA) mortgage calculator with property tax. Uses the 1.26% state average (Tax Foundation, 2024). On a $400,000 home that adds $420.00 a month.",
    "h1": "Pennsylvania Mortgage Calculator: Payment With Property Tax",
    "introText": "As an example, a baseline monthly mortgage payment on a $400,000 home in Pennsylvania is $2,620.51, which includes $420.00 in monthly property taxes based on the state's 1.26% average effective rate. This Pennsylvania mortgage calculator lets you test different home prices, down payments, and loan terms to see your total monthly payment.\n\nAccording to the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/), Pennsylvania ranks 12th highest of 50 states, with its 2024 effective rate down from 1.31% in the 2023 column. The [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/) explains that many lenders require you to pay taxes and insurance through an escrow account, which adjusts whenever your local taxes change.",
    "preset": {
      "stateSlug": "pennsylvania",
      "taxRatePct": 1.26
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Pennsylvania: Principal, Interest and Property Tax",
        "body": "On a $400,000 home purchase with 20% down, you finance a $320,000 loan. At a 6.75% interest rate over a 30-year term, your monthly principal and interest payment is $2,075.51. Adding Pennsylvania's average property tax of $420.00 ($5,040.00 a year) and a $125.00 monthly homeowners insurance placeholder ($1,500.00 annually) produces a total payment of $2,620.51 a month.\n\nIn our internal payment analysis, we modeled Pennsylvania at $300,000, $400,000 and $500,000 home prices to see how property taxes change the total cost. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance ($125.00 a month), total monthly payments are $1,996.64 on a $300,000 home, $2,620.51 on a $400,000 home, and $3,244.39 on a $500,000 home. On that $400,000 property, Pennsylvania's $420.00 tax line sits $206.67 a month below the highest in our 19-state set (New Jersey and Illinois at 1.88%, or $626.67 a month) and $260.00 a month above the lowest in our set (Arizona at 0.48%, or $160.00 a month).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $315.00 | $125.00 | $1,996.64 |\n| $400,000 | $2,075.51 | $420.00 | $125.00 | $2,620.51 |\n| $500,000 | $2,594.39 | $525.00 | $125.00 | $3,244.39 |\n\nWhen to walk away (counterexample): skip the statewide average if your specific county charges higher millage. If your county rate were 0.50 percentage points above the state average (1.76% instead of 1.26%), tax on a $400,000 home would rise by $166.67 a month, bringing your total monthly payment to $2,787.18. Check your county tax bill directly and test the exact local rate in our [property tax calculator](/property-tax-calculator/).\n\nTo model a complete payment with private mortgage insurance (PMI) or association dues, enter your numbers into our [PITI mortgage calculator](/mortgage/piti-calculator/), which calculates principal, interest, taxes, and insurance together. You can also view national differences across our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) or compare other locations using the [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Pennsylvania for a mortgage payment?",
        "answer": "Pennsylvania has a 1.26% effective property tax rate, ranking 12th highest of 50 states in Tax Foundation data built from the 2024 American Community Survey. This figure is a statewide average rather than an individual tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Pennsylvania?",
        "answer": "Property tax on a $400,000 home in Pennsylvania averages $420.00 a month ($5,040.00 a year) at the 1.26% state benchmark. Local county tax rates will change that number."
      }
    ]
  },
  "new-york": {
    "title": "New York (NY) Mortgage Calculator With Property Tax",
    "metaDescription": "New York (NY) mortgage calculator with property tax. Uses the 1.30% state average (Tax Foundation, 2024). On a $400,000 home that adds $433.33 a month.",
    "h1": "New York Mortgage Calculator: Payment With Property Tax",
    "introText": "Your monthly mortgage payment in New York would be $2,633.85 on a $400,000 baseline home, including $433.33 in monthly property tax at the 1.30% state average. We preloaded these numbers into the New York mortgage calculator above for quick scenario testing.\n\nAccording to the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/), many lenders require taxes and insurance be paid through escrow, and payments change when taxes or insurance change. The 1.30% baseline comes from the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) \"Property Taxes by State and County, 2026\" report, built from 2024 American Community Survey data.",
    "preset": {
      "stateSlug": "new-york",
      "taxRatePct": 1.3
    },
    "sections": [
      {
        "heading": "Mortgage Payment in New York: Principal, Interest and Property Tax",
        "body": "On a $400,000 baseline home with 20% down, your loan balance is $320,000. At a 6.75% interest rate over 30 years, your monthly principal and interest equals $2,075.51. Adding $433.33 in property taxes ($5,200.00 yearly) and a $125.00 insurance placeholder ($1,500.00 yearly) totals $2,633.85 a month, assuming $0 for private mortgage insurance (PMI) and $0 for homeowners association dues.\n\nIn our internal payment analysis, we modeled New York at $300,000, $400,000 and $500,000 purchase prices. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, monthly totals are $2,006.64 ($325.00 tax) at $300,000, $2,633.85 at $400,000, and $3,261.06 ($541.67 tax) at $500,000. New York's tax line on the $400,000 home sits $193.34 below the highest in our 19-state set (New Jersey and Illinois at 1.88% or $626.67 a month) and $273.33 above the lowest (Arizona at 0.48% or $160.00 a month).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $325.00 | $125.00 | $2,006.64 |\n| $400,000 | $2,075.51 | $433.33 | $125.00 | $2,633.85 |\n| $500,000 | $2,594.39 | $541.67 | $125.00 | $3,261.06 |\n\nWhen to walk away (counterexample): skip the statewide average if your county rate exceeds it. If your county rate were 0.50 percentage points higher (1.80% instead of 1.30%), tax on the $400,000 home would rise by $166.67 a month, and the total would be $2,800.52 a month. Check your actual county tax bill with our [property tax calculator](/property-tax-calculator/) before budgeting.\n\nCalculate your full monthly payment using our [PITI mortgage calculator](/mortgage/piti-calculator/) to adjust principal, interest, taxes, and insurance (PITI). To evaluate other states, read our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in New York for a mortgage payment?",
        "answer": "New York's effective property tax rate is 1.30%, ranking 11th highest nationally in the Tax Foundation 2024 data (down from 1.31% in 2023). It represents a statewide average, not a specific tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in New York?",
        "answer": "Monthly property taxes average $433.33 ($5,200.00 annually) at the 1.30% state average. Local county rates vary, which directly alters your final escrow bill."
      }
    ]
  },
  "illinois": {
    "title": "Illinois (IL) Mortgage Calculator With Property Tax",
    "metaDescription": "Illinois (IL) mortgage calculator with property tax. Uses the 1.88% state average (Tax Foundation, 2024). On a $400,000 home that adds $626.67 a month.",
    "h1": "Illinois Mortgage Calculator: Payment With Property Tax",
    "introText": "An example monthly mortgage payment in Illinois totals $2,827.18 on a $400,000 home, with property taxes at $626.67 per month under the state's 1.88% average effective rate. This Illinois mortgage calculator baseline assumes 20% down, a 6.75% rate over 30 years, and a $125.00 monthly insurance placeholder.\n\nFrom the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/), Illinois's 1.88% effective rate ranks 2nd highest of 50 states, down from 1.91% in the 2023 column. The effective rate measures total property taxes paid divided by home value, providing a state average rather than an individual tax bill.",
    "preset": {
      "stateSlug": "illinois",
      "taxRatePct": 1.88
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Illinois: Principal, Interest and Property Tax",
        "body": "On a $400,000 home with 20% down, your loan amount is $320,000. At 6.75% interest over 30 years, principal and interest equal $2,075.51 monthly. Adding $626.67 in property taxes and $125.00 in homeowners insurance yields $2,827.18 total, with zero private mortgage insurance (PMI). Lenders often require escrow payments for taxes and insurance, which adjust whenever those underlying bills change, per the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/).\n\nIn our internal payment analysis, we modeled Illinois at $300,000, $400,000 and $500,000. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance ($125.00 a month), monthly totals come to $2,151.64 for $300,000 ($470.00 tax), $2,827.18 for $400,000 ($626.67 tax), and $3,502.73 for $500,000 ($783.33 tax). Illinois is $0.00 below the highest in our 19-state set (New Jersey and Illinois at 1.88%) and $466.67 a month above the lowest (Arizona at 0.48%).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $470.00 | $125.00 | $2,151.64 |\n| $400,000 | $2,075.51 | $626.67 | $125.00 | $2,827.18 |\n| $500,000 | $2,594.39 | $783.33 | $125.00 | $3,502.73 |\n\nWhen to walk away (counterexample): skip the 1.88% average if your county rate runs higher. If your county rate were 0.50 percentage points above the state average (2.38% instead of 1.88%), monthly tax on the $400,000 home rises by $166.67 to $2,993.85 total. Check your county tax bill and enter your rate into our [property tax calculator](/property-tax-calculator/).\n\nTo calculate your payment with exact numbers, use our [PITI mortgage calculator](/mortgage/piti-calculator/) and explore our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) to compare state rates."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Illinois for a mortgage payment?",
        "answer": "Illinois has a 1.88% effective property tax rate, ranked 2nd highest of 50 states in Tax Foundation 2024 data (down from 1.91% in the 2023 column). It is a statewide average, not a personal tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Illinois?",
        "answer": "At the 1.88% average, property tax on a $400,000 home is $626.67 a month ($7,520.00 a year). Local county rates change this amount."
      }
    ]
  },
  "north-carolina": {
    "title": "North Carolina (NC) Mortgage Calculator With Property Tax",
    "metaDescription": "North Carolina (NC) mortgage calculator with property tax. Uses the 0.66% state average (Tax Foundation, 2024). On a $400,000 home that adds $220.00 a month.",
    "h1": "North Carolina Mortgage Calculator: Payment With Property Tax",
    "introText": "Your monthly mortgage payment on a $400,000 home in North Carolina is $2,420.51 as an example, including $220.00 in monthly property taxes at the 0.66% state average. Our North Carolina mortgage calculator uses this rate to estimate your payment before you apply for a loan.\n\nAccording to the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/), North Carolina ranks 33rd highest of 50 states, down from 0.69% in the table's 2023 column. Many lenders require taxes and insurance be paid through escrow accounts according to the [CFPB](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/), and escrow payments change when taxes or insurance change.",
    "preset": {
      "stateSlug": "north-carolina",
      "taxRatePct": 0.66
    },
    "sections": [
      {
        "heading": "Mortgage Payment in North Carolina: Principal, Interest and Property Tax",
        "body": "For a $400,000 home with 20% down, your loan amount is $320,000. At 6.75% interest over 30 years, principal and interest equal $2,075.51 monthly. Adding $220.00 in property taxes ($2,640.00 annually) and a $125.00 insurance placeholder ($1,500 yearly) totals $2,420.51 a month with $0 private mortgage insurance (PMI).\n\nIn our internal payment analysis, we modeled North Carolina at $300,000, $400,000 and $500,000. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, total payments are $1,846.64 ($165.00 tax), $2,420.51 ($220.00 tax), and $2,994.39 ($275.00 tax). On the $400,000 home, North Carolina's tax is $406.67 below the highest states in our 19-state set (New Jersey and Illinois at 1.88% or $626.67) and $60.00 above the lowest (Arizona at 0.48% or $160.00).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $165.00 | $125.00 | $1,846.64 |\n| $400,000 | $2,075.51 | $220.00 | $125.00 | $2,420.51 |\n| $500,000 | $2,594.39 | $275.00 | $125.00 | $2,994.39 |\n\nWhen to walk away (counterexample): do not rely on the state average if your county levies higher rates. If your county rate were 0.50 percentage points above average at 1.16% instead of 0.66%, monthly taxes on a $400,000 home rise by $166.67, reaching $2,587.18 total. Use your actual tax bill and our [property tax calculator](/property-tax-calculator/).\n\nTo test other terms, check your principal, interest, taxes, and insurance (PITI) payment on our [PITI mortgage calculator](/mortgage/piti-calculator/). You can also review state rankings in our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) or compare options across our [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/) hub."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in North Carolina for a mortgage payment?",
        "answer": "North Carolina has a 0.66% effective property tax rate for 2024, ranking 33rd highest of 50 states in the Tax Foundation report. This is a statewide average, not a fixed bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in North Carolina?",
        "answer": "Property tax on a $400,000 home in North Carolina averages $220.00 a month ($2,640.00 a year). Local county rates will alter this payment."
      }
    ]
  },
  "minnesota": {
    "title": "Minnesota (MN) Mortgage Calculator With Property Tax",
    "metaDescription": "Minnesota (MN) mortgage calculator with property tax. Uses the 1.00% state average (Tax Foundation, 2024). On a $400,000 home that adds $333.33 a month.",
    "h1": "Minnesota Mortgage Calculator: Payment With Property Tax",
    "introText": "On a $400,000 baseline home in Minnesota, your monthly mortgage payment is an estimated $2,533.85, which includes $333.33 in monthly property tax based on the state's 1.00% average effective rate. This Minnesota mortgage calculator sets that 1.00% figure by default so you can see principal, interest, taxes, and insurance together before adjusting the inputs to fit your specific loan.\n\nMany lenders require you to pay taxes and insurance through an escrow account, as explained by the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/). Your total escrow payment adjusts whenever local taxes or insurance premiums change over time.",
    "preset": {
      "stateSlug": "minnesota",
      "taxRatePct": 1.0
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Minnesota: Principal, Interest and Property Tax",
        "body": "For a $400,000 purchase price, putting 20% down requires an $80,000 cash down payment and leaves a loan balance of $320,000. At a 6.75% fixed interest rate over 30 years, your monthly principal and interest payment comes out to $2,075.51. Adding $333.33 for property tax ($4,000.00 a year) and a $125.00 monthly placeholder for homeowners insurance ($1,500.00 a year) brings the monthly total to $2,533.85, assuming $0 for private mortgage insurance (PMI) and $0 for homeowner association fees.\n\nIn our internal payment analysis, we modeled Minnesota at $300,000, $400,000 and $500,000 home values. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, total monthly payments are $1,931.64 for a $300,000 home ($250.00 tax), $2,533.85 for a $400,000 home ($333.33 tax), and $3,136.06 for a $500,000 home ($416.67 tax). According to the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/), Minnesota's 2024 effective rate of 1.00% ranks 17th highest among all 50 states, down from 1.01% in the 2023 column. On a $400,000 home, Minnesota's property tax line is $293.34 a month below the highest states in our 19-state set (New Jersey and Illinois at 1.88%, or $626.67 a month) and $173.33 a month above the lowest (Arizona at 0.48%, or $160.00 a month).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $250.00 | $125.00 | $1,931.64 |\n| $400,000 | $2,075.51 | $333.33 | $125.00 | $2,533.85 |\n| $500,000 | $2,594.39 | $416.67 | $125.00 | $3,136.06 |\n\nWhen to walk away (counterexample): skip using the 1.00% statewide average if your property is located in a higher-tax jurisdiction. For instance, if your county rate were 0.50 percentage points above the state average at 1.50%, your tax on a $400,000 home would rise by $166.67 a month to $500.00, pushing your total payment to $2,700.52 a month. Enter the exact rate from your county tax bill into the [property tax calculator](/property-tax-calculator/) rather than relying on statewide benchmark averages.\n\nTo calculate your full principal, interest, taxes, and insurance payment with custom loan inputs, run your figures through our [PITI mortgage calculator](/mortgage/piti-calculator/). You can also check how other locations compare by reading our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) or browsing our broader [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/) directory."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Minnesota for a mortgage payment?",
        "answer": "Minnesota's effective property tax rate is 1.00%, based on 2024 data from the Tax Foundation, ranking it 17th highest among all 50 states. This figure represents a statewide average rather than an individual tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Minnesota?",
        "answer": "At the statewide average rate of 1.00%, property taxes on a $400,000 home equal $333.33 a month, or $4,000.00 a year. Actual payments change depending on your specific county rate."
      }
    ]
  },
  "arkansas": {
    "title": "Arkansas (AR) Mortgage Calculator With Property Tax",
    "metaDescription": "Arkansas (AR) mortgage calculator with property tax. Uses the 0.56% state average (Tax Foundation, 2024). On a $400,000 home that adds $186.67 a month.",
    "h1": "Arkansas Mortgage Calculator: Payment With Property Tax",
    "introText": "Your monthly mortgage payment in Arkansas would be $2,387.18 on a $400,000 baseline home, including $186.67 in property taxes calculated from the state average 0.56% effective rate. This Arkansas mortgage calculator example assumes you put 20% down on a 30-year fixed loan at 6.75% interest, with homeowners insurance set to a $125.00 monthly placeholder ($1,500 a year) and zero private mortgage insurance (PMI).\n\nBecause property taxes vary by county, your actual escrow payment can differ from this baseline. The [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) reports Arkansas's 2024 effective property tax rate at 0.56%, down from 0.57% in the 2023 data table and ranking 37th highest among all 50 states.",
    "preset": {
      "stateSlug": "arkansas",
      "taxRatePct": 0.56
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Arkansas: Principal, Interest and Property Tax",
        "body": "On a $400,000 purchase with 20% down ($80,000), your loan balance is $320,000. At 6.75% over 30 years, principal and interest equal $2,075.51 a month. Adding Arkansas's average monthly property tax of $186.67 ($2,240.00 annually) and the $125.00 insurance estimate brings your total monthly outlay to $2,387.18.\n\nIn our internal payment analysis, we modeled Arkansas at $300,000, $400,000 and $500,000 price points. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, total monthly payments come to $1,821.64 for a $300,000 home (with $140.00 in taxes), $2,387.18 for $400,000, and $2,952.73 for a $500,000 home (with $233.33 in taxes). Inside our 19-state set, Arkansas's monthly tax on the $400,000 baseline sits $440.00 below the highest states, New Jersey and Illinois at 1.88% ($626.67 a month), and $26.67 above the lowest state, Arizona at 0.48% ($160.00 a month).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $140.00 | $125.00 | $1,821.64 |\n| $400,000 | $2,075.51 | $186.67 | $125.00 | $2,387.18 |\n| $500,000 | $2,594.39 | $233.33 | $125.00 | $2,952.73 |\n\nWhen to walk away (counterexample): skip this statewide average if your specific county charges a higher rate. If your county rate were 0.50 percentage points above the state average (1.06% instead of 0.56%), your monthly tax on a $400,000 home would rise by $166.67, lifting your total monthly bill to $2,553.85. Use your county tax bill in our [property tax calculator](/property-tax-calculator/) rather than relying on statewide averages.\n\nAs the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/) explains, many mortgage lenders require you to pay taxes and insurance through an escrow account, which adjusts whenever taxes or insurance change. To run custom purchase prices, test your complete figures in our [PITI mortgage calculator](/mortgage/piti-calculator/) (covering principal, interest, taxes, and insurance) and compare regional rankings in our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Arkansas for a mortgage payment?",
        "answer": "Arkansas has a 2024 effective property tax rate of 0.56%, ranking 37th highest among all 50 states according to Tax Foundation data, though this figure represents a statewide average rather than an individual tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Arkansas?",
        "answer": "Property tax on a $400,000 home in Arkansas averages $186.67 a month ($2,240.00 a year) at the statewide effective rate, but your local county tax rate can raise or lower that payment."
      }
    ]
  },
  "indiana": {
    "title": "Indiana (IN) Mortgage Calculator With Property Tax",
    "metaDescription": "Indiana (IN) mortgage calculator with property tax. Uses the 0.76% state average (Tax Foundation, 2024). On a $400,000 home that adds $253.33 a month.",
    "h1": "Indiana Mortgage Calculator: Payment With Property Tax",
    "introText": "At Indiana's 0.76% average property tax rate, your monthly mortgage payment on a $400,000 baseline home example is $2,453.85, which includes $253.33 for property taxes. Use our Indiana mortgage calculator to adjust loan terms and pricing before making an offer.\n\nThe [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/) explains that many lenders require taxes and insurance through escrow. Escrow payments adjust whenever local tax assessments or insurance premiums change.",
    "preset": {
      "stateSlug": "indiana",
      "taxRatePct": 0.76
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Indiana: Principal, Interest and Property Tax",
        "body": "On a $400,000 home with 20% down, your loan amount is $320,000. At a 6.75% interest rate over 30 years, monthly principal and interest equals $2,075.51. Adding Indiana's 0.76% average property tax of $253.33 ($3,040.00 a year) and a $125.00 monthly insurance placeholder ($1,500.00 a year) brings your total payment to $2,453.85 a month. Private mortgage insurance (PMI) and homeowner association fees sit at $0 in this baseline.\n\nIn our internal payment analysis, we modeled Indiana at $300,000, $400,000 and $500,000 purchase tiers. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, total monthly payments reach $1,871.64 at $300,000, $2,453.85 at $400,000, and $3,036.06 at $500,000. On the $400,000 home, Indiana's tax line is $373.34 a month below the highest in our 19-state set (New Jersey and Illinois at $626.67) and $93.33 a month above the lowest (Arizona at $160.00).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $190.00 | $125.00 | $1,871.64 |\n| $400,000 | $2,075.51 | $253.33 | $125.00 | $2,453.85 |\n| $500,000 | $2,594.39 | $316.67 | $125.00 | $3,036.06 |\n\nWhen to walk away (counterexample): skip state averages if local rates run higher. If your county rate were 0.50 percentage points above the state average (1.26% instead of 0.76%), tax on the $400,000 home would rise by $166.67 a month, and the total would be $2,620.52 a month. Use your county tax bill in our [property tax calculator](/property-tax-calculator/) to check local figures.\n\nTo evaluate monthly payments combining principal, interest, taxes, and insurance, use our [PITI mortgage calculator](/mortgage/piti-calculator/). You can also compare state rates in our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) or review our broader [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/) hub."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Indiana for a mortgage payment?",
        "answer": "Indiana's effective property tax rate is 0.76%, ranked 29th highest of 50 states in the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) 2026 report built from 2024 American Community Survey data. That is down from 0.77% in the report's 2023 column. It represents a statewide average, not a tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Indiana?",
        "answer": "At Indiana's 0.76% state average, property tax is $253.33 a month ($3,040.00 a year). Local county rates alter that amount."
      }
    ]
  },
  "kentucky": {
    "title": "Kentucky (KY) Mortgage Calculator With Property Tax",
    "metaDescription": "Kentucky (KY) mortgage calculator with property tax. Uses the 0.74% state average (Tax Foundation, 2024). On a $400,000 home that adds $246.67 a month.",
    "h1": "Kentucky Mortgage Calculator: Payment With Property Tax",
    "introText": "Your monthly mortgage payment on a $400,000 home in Kentucky is $2,447.18 in our baseline example, including $246.67 in monthly property taxes at the 0.74% state average. Use our Kentucky mortgage calculator to test custom home prices and down payments for your budget.\n\nKentucky's 0.74% effective tax rate comes from [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) 2024 data, ranking 31st highest of 50 states and down from 0.76% in 2023. This is an average, not an individual tax bill. Compare it across our [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/) hub.",
    "preset": {
      "stateSlug": "kentucky",
      "taxRatePct": 0.74
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Kentucky: Principal, Interest and Property Tax",
        "body": "For a $400,000 home with 20% down ($80,000), a $320,000 loan at 6.75% over 30 years requires $2,075.51 monthly in principal and interest. Adding $246.67 in property taxes ($2,960.00 yearly), a $125.00 insurance placeholder ($1,500 yearly), and $0 private mortgage insurance (PMI) totals $2,447.18 monthly. Many lenders collect escrow for taxes and insurance, as outlined by the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/), which adjusts when tax bills change.\n\nIn our internal payment analysis, we modeled Kentucky at $300,000, $400,000 and $500,000. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, monthly totals are $1,866.64 on $300,000 ($1,556.64 principal and interest, $185.00 taxes), $2,447.18 on $400,000, and $3,027.73 on $500,000 ($2,594.39 principal and interest, $308.33 taxes). On a $400,000 home, Kentucky's tax line sits $380.00 a month below the highest in our 19-state set (New Jersey and Illinois at 1.88%, or $626.67) and $86.67 above the lowest (Arizona at 0.48%, or $160.00).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $185.00 | $125.00 | $1,866.64 |\n| $400,000 | $2,075.51 | $246.67 | $125.00 | $2,447.18 |\n| $500,000 | $2,594.39 | $308.33 | $125.00 | $3,027.73 |\n\nWhen to walk away (counterexample): skip the 0.74% state average if your county rate runs higher. If your county rate is 0.50 percentage points above the average at 1.24%, taxes on a $400,000 home rise by $166.67 a month to a $2,613.85 total. Check your local bill with our [property tax calculator](/property-tax-calculator/) instead.\n\nTo test other loan setups, use our [PITI mortgage calculator](/mortgage/piti-calculator/) to review principal, interest, taxes, and insurance together. You can also compare nationwide patterns in our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Kentucky for a mortgage payment?",
        "answer": "Kentucky's average effective property tax rate is 0.74%, ranking 31st highest among 50 states in 2024 Tax Foundation data. This represents a statewide average, not a specific tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Kentucky?",
        "answer": "Property tax on a $400,000 home in Kentucky averages $246.67 monthly ($2,960.00 annually) at the 0.74% state average, though local county rates vary."
      }
    ]
  },
  "massachusetts": {
    "title": "Massachusetts (MA) Mortgage Calculator With Property Tax",
    "metaDescription": "Massachusetts (MA) mortgage calculator with property tax. Uses the 1.00% state average (Tax Foundation, 2024). On a $400,000 home that adds $333.33 a month.",
    "h1": "Massachusetts Mortgage Calculator: Payment With Property Tax",
    "introText": "At Massachusetts's 1.00% average effective property tax rate, monthly property tax on a $400,000 baseline home is $333.33, creating an example monthly mortgage payment of $2,533.85. This Massachusetts mortgage calculator preset assumes 20% down, a 6.75% rate for 30 years, and a $125.00 monthly insurance placeholder.\n\nAccording to the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/), many lenders require property taxes and insurance paid through escrow. Escrow payments change whenever local taxes or insurance change.",
    "preset": {
      "stateSlug": "massachusetts",
      "taxRatePct": 1.0
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Massachusetts: Principal, Interest and Property Tax",
        "body": "On a $400,000 home, a 20% down payment leaves a $320,000 loan. At a 6.75% rate for 30 years, principal and interest is $2,075.51 a month. Adding $333.33 for property tax ($4,000.00 a year) and a $125.00 insurance placeholder yields a $2,533.85 total monthly payment with $0 private mortgage insurance (PMI) and $0 HOA fees.\n\nIn our internal payment analysis, we modeled Massachusetts at $300,000, $400,000 and $500,000 home values. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, monthly totals are $1,931.64 for $300,000, $2,533.85 for $400,000, and $3,136.06 for $500,000. On the $400,000 home, Massachusetts's tax line is $293.34 a month below the highest in our 19-state set (New Jersey and Illinois at 1.88%) and $173.33 a month above the lowest (Arizona at 0.48%).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $250.00 | $125.00 | $1,931.64 |\n| $400,000 | $2,075.51 | $333.33 | $125.00 | $2,533.85 |\n| $500,000 | $2,594.39 | $416.67 | $125.00 | $3,136.06 |\n\nWhen to walk away (counterexample): do not rely on statewide averages if your county rate differs. If your county rate were 0.50 percentage points above the state average (1.50% instead of 1.00%), tax on the $400,000 home would rise by $166.67 a month to $2,700.52 total. Use your county tax bill and enter your rate into our [property tax calculator](/property-tax-calculator/).\n\nTo test alternative down payments, evaluate your budget in our [PITI mortgage calculator](/mortgage/piti-calculator/) (principal, interest, taxes, and insurance). You can also compare state rates using our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) or the broader [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/)."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Massachusetts for a mortgage payment?",
        "answer": "Massachusetts has an average effective property tax rate of 1.00%, ranking 16th highest of 50 states in the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) 2026 report, down from 1.03% in 2023. This is a statewide average from 2024 American Community Survey data, not a specific tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Massachusetts?",
        "answer": "At the 1.00% statewide average, property tax on a $400,000 home is $333.33 a month ($4,000.00 a year). Local county rates change this amount."
      }
    ]
  },
  "connecticut": {
    "title": "Connecticut (CT) Mortgage Calculator With Property Tax",
    "metaDescription": "Connecticut (CT) mortgage calculator with property tax. Uses the 1.54% state average (Tax Foundation, 2024). On a $400,000 home that adds $513.33 a month.",
    "h1": "Connecticut Mortgage Calculator: Payment With Property Tax",
    "introText": "Your monthly mortgage payment in Connecticut would be $2,713.85 on a $400,000 baseline home, including $513.33 each month for property taxes at the state average 1.54% effective rate as an example. You can test different purchase prices, down payments, and interest rates using this Connecticut mortgage calculator.\n\nAccording to the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/), Connecticut carries the 3rd highest effective property tax rate in the nation at 1.54%, down from 1.62% in the previous survey year. Many mortgage lenders require monthly taxes and insurance to pass through an escrow account, as detailed by the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/), meaning your total monthly payment adjusts whenever local taxes change.",
    "preset": {
      "stateSlug": "connecticut",
      "taxRatePct": 1.54
    },
    "sections": [
      {
        "heading": "Mortgage Payment in Connecticut: Principal, Interest and Property Tax",
        "body": "On a $400,000 home purchase, putting 20% down leaves a loan balance of $320,000. At a 6.75% fixed interest rate over a 30-year term, monthly principal and interest equal $2,075.51. Adding Connecticut's 1.54% average property tax of $513.33 ($6,160.00 a year) and a $125.00 monthly homeowners insurance placeholder ($1,500.00 a year) brings the total payment to $2,713.85, assuming $0 for private mortgage insurance (PMI) and $0 for HOA fees.\n\nIn our internal payment analysis, we modeled Connecticut at $300,000, $400,000 and $500,000 home values. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, monthly totals come to $2,066.64 for a $300,000 home, $2,713.85 for a $400,000 home, and $3,361.06 for a $500,000 home. Within our 19-state comparison set, Connecticut's $400,000 tax line sits $113.34 a month below the highest states, New Jersey and Illinois (1.88% at $626.67 a month), and $353.33 a month above the lowest state, Arizona (0.48% at $160.00 a month).\n\n| Home price | Principal and interest | Property tax | Insurance | Total per month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $385.00 | $125.00 | $2,066.64 |\n| $400,000 | $2,075.51 | $513.33 | $125.00 | $2,713.85 |\n| $500,000 | $2,594.39 | $641.67 | $125.00 | $3,361.06 |\n\nWhen to walk away (counterexample): skip the statewide average if your specific local tax rate runs higher. For example, if your county rate were 0.50 percentage points above the state benchmark at 2.04%, property taxes on a $400,000 home would rise by $166.67 a month, lifting your total monthly outlay to $2,880.52. Plug your actual county tax bill into our [property tax calculator](/property-tax-calculator/) to see your specific payment.\n\nTo calculate your combined principal, interest, taxes, and insurance liability under custom terms, run your numbers through our [PITI mortgage calculator](/mortgage/piti-calculator/). You can also compare state tax benchmarks across the country using our [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/) and our [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/) hub."
      }
    ],
    "extraFaqs": [
      {
        "question": "What is the property tax rate in Connecticut for a mortgage payment?",
        "answer": "Connecticut's average effective property tax rate is 1.54%, which ranks 3rd highest in the nation according to the Tax Foundation 2026 report based on 2024 data. This figure reflects a statewide average, not an individual tax bill."
      },
      {
        "question": "How much is property tax on a $400,000 home in Connecticut?",
        "answer": "Property tax on a $400,000 home in Connecticut averages $513.33 a month, which equals $6,160.00 a year at the 1.54% state average. Your actual monthly escrow payment will adjust depending on your specific county tax rate."
      }
    ]
  }
};
