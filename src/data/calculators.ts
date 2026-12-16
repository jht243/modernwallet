import type { CalculatorDef, SpokeEntry } from "./types";
import { SPOKES } from "./spokes";
import { LIVE_IDS } from "./registry";
import { MCA_HUB } from "./bf-mca-hub";
import { FACTORING_HUB } from "./bf-factoring-hub";
import { LOC_HUB } from "./bf-loc-hub";
import { SELF_EMPLOYMENT_TAX_HUB, MILEAGE_DEDUCTION_HUB, FREELANCE_RATE_HUB, S_CORP_TAX_HUB } from "./se-hubs";

// The 7 calculator hubs. Each targets a head term; its spokes (in src/data/spokes*.ts) target the
// winnable long-tail. A calculator is "live" (gets built pages) only once its island is registered
// in src/components/islands.ts — until then it shows on the home page as upcoming.

export const CALCULATORS: CalculatorDef[] = [
  {
    id: "auto-loan",
    updated: "2026-10-21",
    islandId: "auto-loan",
    label: "Auto Loan",
    navOrder: 1,
    metaTitle: "Auto Loan Calculator: Enter Any Amount, Instant Payment",
    metaDescription:
      "Enter any car loan amount and APR to see your exact monthly payment instantly. Free calculator with amortization, refinance tools, and 2026 rates.",
    targetKeyword: "auto loan calculator",
    h1: "Auto Loan Calculator",
    introText:
      "An auto loan calculator estimates your monthly car payment and the total cost of financing a vehicle. The calculator above gives you both numbers in seconds. Just enter the vehicle price, down payment, interest rate (APR), and loan term. For example, financing a $35,000 car with $5,000 down at 7.5% APR over 60 months results in a monthly payment of $601.14.",
    howItWorks:
      "Your monthly car payment is set by three things: the loan amount, the APR, and the loan term. The loan amount is the price minus your down payment and trade-in. In the example above, $35,000 minus $5,000 down leaves a $30,000 loan. To calculate it yourself, start with the vehicle price. Subtract your down payment and any trade-in credit to get the loan amount. Then apply the APR and loan term to that amount using a fixed-payment amortization formula, the same one lenders use. The calculator above runs that formula the instant you change a number, so you can test a different down payment or term without doing the math by hand.\n\nEach payment is split between interest and principal through a process called amortization. Early on, more of your money goes to interest. In month one, the $601.14 payment splits into $187.50 of interest and $413.64 of principal. Over the full 60 months, you pay $6,068 in interest, for a total of $36,068.\n\nTo see the full month-by-month breakdown, use the [auto loan amortization calculator](/auto-loan/amortization-schedule/). To see how a higher payment cuts your interest, try the [auto loan extra payment calculator](/auto-loan/extra-payment-calculator/). Not sure how much car fits your budget first? Start with the [car affordability calculator](/auto-loan/car-affordability-calculator/). Already have a loan and wondering if a lower rate is out there? Run your numbers through the [auto loan refinance calculator](/auto-loan/refinance-calculator/).",
    faqs: [
      {
        question: "Is this the same as a car loan payment calculator?",
        answer:
          "Yes. An auto loan calculator and a car loan payment calculator solve the same problem: your monthly payment from a price, a down payment, an APR, and a term. Enter those four numbers in the calculator above and it returns your payment instantly, plus the full amortization schedule most bare payment calculators skip.",
      },
      {
        question: "What is a good interest rate on an auto loan in 2026?",
        answer:
          "A good rate depends on your credit and whether the car is new or used. In mid-2025, the average new-car APR was about 6.8%, and the average used-car APR was about 11.5%, according to Experian. Borrowers with strong credit often qualify for rates below these averages. Always compare offers from a bank or credit union before you visit the dealer. The strongest credit profiles sometimes see a manufacturer's 0% APR offer instead of a standard-rate loan, which works differently and isn't automatically the better deal — see our [0% APR car loan guide](/guides/0-percent-apr-car-loan-explained/) for when a cash rebate wins instead.",
      },
      {
        question: "Does this work as a used car loan calculator?",
        answer:
          "Yes. Enter a used car's price, your down payment, and its APR the same way you would for a new one, since the calculator runs the identical amortization math either way. The one thing to change is the rate you enter. Experian's mid-2025 data put the average used-car APR at 11.5%, well above the 6.8% average for new cars, because used vehicles carry more lending risk. Quote your own used-car rate from a bank or credit union rather than assuming the new-car average applies.",
      },
      {
        question: "Are auto loan rates going up or down right now?",
        answer:
          "Auto loan rates track the [Federal Reserve's](https://www.federalreserve.gov/monetarypolicy/openmarket.htm) federal funds rate, the benchmark most lenders price their own rates against. Experian's mid-2025 data put the average new-car APR near 6.8% and the average used-car APR near 11.5%. Those averages shift a little each time the Fed moves its target rate. Your own quote still depends far more on your credit score and your lender than on that general trend. Get a current rate quote from your bank or credit union, then plug it into the calculator above to see your exact payment — our [roundup of the best auto loan calculators by bank and credit union](/roundup/best-auto-loan-calculators-by-bank-and-credit-union/) is a fast way to check several at once.",
      },
      {
        question: "How does this auto loan calculator estimate my payment?",
        answer:
          "The auto loan calculator uses your loan amount, APR, and term to compute a fixed monthly payment. It applies a standard amortization formula, the same math lenders use. The result shows your principal and interest payment. It does not include taxes, registration, or insurance, so budget extra for those costs.",
      },
      {
        question: "Are car loan interest rates annual or monthly, and are they fixed or variable?",
        answer:
          "Car loan rates are quoted as an annual percentage, called the APR, even though interest is calculated and charged against your balance every month. The APR includes the interest rate plus any lender fees rolled into the loan, per the CFPB, so it's usually the slightly higher number on your paperwork. Nearly every auto loan carries a fixed rate. The APR you sign for stays the same for the full term, unlike a variable-rate loan that moves up or down with the market. That fixed rate is why the calculator above returns one stable monthly payment instead of a range.",
      },
      {
        question: "Should I choose a longer loan term to lower my payment?",
        answer:
          "A longer term lowers your monthly payment but raises the total interest you pay. Stretching a loan to 72 or 84 months also raises the risk of owing more than the car is worth. This is called being underwater. A shorter term costs more each month but saves money overall. As a rule, pick the shortest term you can comfortably afford. Our guide on [how long a car loan should be](/guides/how-long-should-a-car-loan-be/) walks through the exact interest cost at each common term length.",
      },
      {
        question: "What is a common dealer financing trap to avoid?",
        answer:
          "Watch out for dealer interest rate markup. When a dealer arranges your loan, they can add a markup to the lender's rate and keep the difference. This can cost you hundreds or thousands over the loan. Get a pre-approved rate from your own bank or credit union first — see our [roundup of bank and credit union auto loan calculators](/roundup/best-auto-loan-calculators-by-bank-and-credit-union/) to check several before you visit the dealer. The CFPB confirms your auto loan terms are negotiable, so use that outside offer as leverage.",
      },
      {
        question: "How much does a bigger down payment help?",
        answer:
          "A bigger down payment lowers your loan amount, which lowers both your payment and your total interest. It also reduces the risk of going underwater on the loan. Many buyers aim for at least 20% down on a new car and 10% on a used car. Even a small increase in your down payment can save you money over the life of the loan.",
      },
      {
        question: "Does this calculator include sales tax, fees, and my trade-in?",
        answer:
          "Yes for your trade-in. Enter its value and any amount you still owe in the calculator above, and it nets the two against your vehicle price the same way a dealer would. Sales tax and title fees are left out of the total, since they vary too much by state, county, and dealer to build into one number. Add your own state's sales tax rate to the vehicle price before you enter it, and the result comes close to your true out-the-door price. That's also why a calculator built for one specific state wouldn't be any more accurate than this one. The trade-in and tax math is identical everywhere. Only the tax rate itself changes, and you're the one who already knows your own rate.",
      },
      {
        question: "Are auto loans a good idea?",
        answer:
          "An auto loan is a reasonable way to buy a car you can't pay cash for. It works in your favor when the payment fits your budget and the rate isn't inflated by a dealer markup. Financing also keeps your cash free for emergencies instead of tied up in one asset that loses value the moment you drive it home. The loan becomes a bad idea when the term stretches past 60 months just to chase a lower payment. That longer term raises both your total interest and your odds of owing more than the car is worth. Run your own numbers through the calculator above before you decide, and weigh that payment against the rest of your monthly budget. If a private-party purchase or an older vehicle makes a standard auto loan hard to get, a personal loan is the usual fallback — see our [personal loan vs auto loan comparison](/compare/personal-loan-vs-auto-loan/) for the real cost gap between the two.",
      },
      {
        question: "Can I save money by paying off my car loan early?",
        answer:
          "Yes, paying early reduces the total interest you pay, since interest is charged on your remaining balance. Even small extra payments toward principal can shorten your loan. First, confirm your lender has no prepayment penalty. To run the numbers, use the [pay off car loan early calculator](/auto-loan/early-payoff-calculator/), the [auto loan payoff calculator](/auto-loan/payoff-calculator/), or the [auto loan interest calculator](/auto-loan/interest-calculator/).",
      },
      {
        question: "What's the monthly payment on a $50,000 car loan?",
        answer:
          "At 7.5% APR over 60 months with no down payment, a $50,000 car loan costs $1,001.90 a month. Enter $50,000 in the calculator above to see this instantly. Over the full 60 months you would pay $10,113.85 in interest, bringing the total of payments to $60,113.85. A larger down payment or a shorter term both lower that interest cost — try the [auto loan interest calculator](/auto-loan/interest-calculator/) to compare terms side by side.",
      },
      {
        question: "What's the monthly payment on a $27,000 car loan?",
        answer:
          "At 7.5% APR over 60 months with no down payment, a $27,000 car loan costs $541.02 a month. Enter $27,000 in the calculator above to check this against your own rate and term. Total interest over the 60 months is $5,461.48, for a total of payments of $32,461.48. If you already have a loan this size and want to see how extra payments would shrink that interest, use the [auto loan extra payment calculator](/auto-loan/extra-payment-calculator/).",
      },
      {
        question: "What is gap insurance, and do I need it?",
        answer:
          "Gap insurance covers the difference between what you still owe on your loan and what your insurer pays out if the car is totaled or stolen, since a car's value drops faster than a loan balance in the first few years. It matters most with a small down payment, a long loan term, or a new car that depreciates quickly right after purchase. Dealers often sell it at signing, but an independent insurer or credit union usually offers the same coverage for less.",
      },
      {
        question: "What happens if I can't make my car loan payments?",
        answer:
          "Your lender can repossess the car once you default, usually after missing multiple payments, because the vehicle itself is collateral for the loan. If the lender then sells the repossessed car for less than you still owe, you can still be responsible for that remaining balance, called a deficiency balance, plus repossession fees. Call your lender before you miss a payment; many offer a hardship deferment or a modified payment plan instead.",
      },
    ],
    sources: [
      { label: "Consumer Financial Protection Bureau — Auto Loans", url: "https://www.consumerfinance.gov/consumer-tools/auto-loans/" },
      { label: "CFPB — What is a dealer markup?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-a-dealer-markup-en-799/" },
      { label: "Experian — Auto Loan Rates and Financing", url: "https://www.experian.com/blogs/ask-experian/auto-loan-rates-financing/" },
      { label: "Federal Reserve — Open Market Operations (federal funds rate)", url: "https://www.federalreserve.gov/monetarypolicy/openmarket.htm" },
    ],
    defaultPreset: {
      vehiclePrice: 35000,
      downPayment: 5000,
      tradeInValue: 0,
      tradeInOwed: 0,
      cashIncentives: 0,
      salesTaxPct: 0,
      titleFees: 0,
      includeTaxesFees: false,
      interestRatePct: 7.5,
      loanTermMonths: 60,
      extraMonthlyPayment: 0,
    },
  },

  {
    id: "mortgage",
    islandId: "mortgage", // not yet registered → "upcoming" until Phase 2
    label: "Mortgage",
    published: "2026-11-24",
    updated: "2026-12-16",
    navOrder: 2,
    metaTitle: "Free Mortgage Calculator: Instant Home Loan Estimate",
    metaDescription:
      "Use our free, simple mortgage calculator to instantly estimate your monthly principal and interest, see full amortization, and learn how a home loan works.",
    targetKeyword: "mortgage calculator",
    h1: "Mortgage Calculator",
    introText:
      "This mortgage calculator estimates your monthly principal and interest (P&I) payment and shows the full amortization schedule for your home loan. Enter your home price, down payment, interest rate, and term in the calculator above to see your number instantly. You can also include property taxes and homeowners insurance to see your full monthly payment, known as PITI (principal, interest, taxes, and insurance), the number that actually hits your bank account.",
    howItWorks:
      "A mortgage calculator works by spreading your loan amount over the term at a fixed interest rate, then solving for the level monthly payment. Take a common 2026 example: a $400,000 home with $80,000 down leaves a $320,000 loan. At a 6.5% APR over 30 years, the monthly P&I payment is $2,022.62.\n\nHere is the part most buyers miss. In month one, $1,733.33 of that payment goes to interest and only $289.28 goes to principal. Early payments are almost all interest, and principal builds slowly. Over the full 30 years you would pay $408,142 in interest, bringing the total of payments to $728,142. That is why even small extra payments early on can save so much.",
    faqs: [
      {
        question: "How do I use this mortgage calculator?",
        answer:
          "Enter your home price, down payment, interest rate, and loan term in the calculator above. It instantly returns your monthly principal and interest payment and a full amortization schedule. For a $320,000 loan at 6.5% over 30 years, the monthly P&I is $2,022.62.",
      },
      {
        question: "What is the difference between P&I and PITI?",
        answer:
          "P&I is principal and interest only, the part this calculator computes. PITI adds property taxes and insurance, and your real monthly payment is PITI, not P&I. Lenders collect taxes and insurance through an escrow account on top of P&I, so your actual bill will be higher than the number shown above. The CFPB explains how escrow accounts pay these property-related expenses.",
      },
      {
        question: "Does this calculator include PMI?",
        answer:
          "The P&I figure does not include private mortgage insurance (PMI), but the monthly total adds an estimate of 0.6 percent of the loan a year when your down payment is under 20 percent. According to the CFPB, conventional PMI protects the lender, not you. You can ask your servicer in writing to cancel it once the balance is scheduled to reach 80 percent of the original home value, and it ends automatically at 78 percent. See the exact months in our [PMI calculator](/mortgage/pmi-calculator/).",
      },
      {
        question: "What is the current 30-year mortgage rate?",
        answer:
          "The average 30-year fixed mortgage rate was 6.66% as of August 27, 2026, according to Freddie Mac's Primary Mortgage Market Survey. Rates change weekly, so use today's quoted rate in the calculator above for an accurate estimate. A small rate change moves your payment more than most people expect.",
      },
      {
        question: "Is a mortgage calculator the same as a mortgage quote or a mortgage estimator?",
        answer:
          "A mortgage calculator, a mortgage quote, and a mortgage estimator all point at the same question: what will this loan cost me each month? A quote from a lender is the real, binding version, built from your actual credit and the property. The calculator above is the free, instant version you run before you talk to anyone, using your own home price, down payment, rate, and term to estimate that same monthly principal and interest payment.",
      },
      {
        question: "Why does so little of my early payment go to principal?",
        answer:
          "Early payments are almost all interest because interest is charged on your full remaining balance. In month one of a $320,000 loan at 6.5%, $1,733.33 goes to interest and just $289.28 reduces principal. The balance shrinks slowly at first, then principal accelerates over time. See the full breakdown with our [mortgage amortization calculator](/mortgage/amortization-schedule/).",
      },
      {
        question: "How can I pay off my mortgage faster?",
        answer:
          "Adding extra money to your monthly payment goes straight to principal and shortens your loan. Because early payments are mostly interest, extra principal early saves the most interest over the life of the loan. Run the numbers with our [mortgage extra payment calculator](/mortgage/extra-payment-calculator/), [pay off mortgage early calculator](/mortgage/early-payoff-calculator/), and [mortgage payoff calculator](/mortgage/payoff-calculator/).",
      },
      {
        question: "What is a mortgage calculator?",
        answer:
          "A mortgage calculator is a tool that estimates your monthly principal and interest (P&I) payment on a home loan from four inputs: home price, down payment, interest rate, and loan term. Enter those figures in the calculator above and it returns your monthly payment plus a full amortization schedule breaking down interest versus principal for every payment.",
      },
      {
        question: "How does a mortgage calculator work?",
        answer:
          "A mortgage calculator applies the standard amortization formula: M = P × [r(1+r)^n] ÷ [(1+r)^n − 1], where M is the monthly payment, P is your loan principal, r is your monthly interest rate (annual rate ÷ 12), and n is your total number of payments (loan term in years × 12). For the $320,000 loan at 6.5% over 30 years described above, r is 0.5417% and n is 360, and running those numbers through the formula returns the $2,022.62 monthly P&I payment shown in the example. Plug the same formula into a spreadsheet if you want to check the calculator's math yourself.",
      },
      {
        question: "Is a mortgage calculator accurate?",
        answer:
          "This calculator accurately estimates your monthly principal and interest payment from the numbers you enter, using the same amortization math your lender applies. What it can't know is your actual lender-quoted APR or your final closing costs, since those depend on your specific lender, your credit profile, and points or fees that vary deal to deal. Treat the number above as a solid planning estimate, then confirm your real rate and fees on a [Loan Estimate](https://www.consumerfinance.gov/owning-a-home/loan-estimate/) from an actual lender before you commit.",
      },
    ],
    sources: [
      { label: "Freddie Mac — Primary Mortgage Market Survey (current rates)", url: "https://www.freddiemac.com/pmms" },
      { label: "CFPB — What is private mortgage insurance (PMI)?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-private-mortgage-insurance-en-122/" },
      { label: "CFPB — What is an escrow or impound account?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/" },
    ],
    defaultPreset: {
      vehiclePrice: 400000, // reuses the auto-loan engine: "price" = home price
      downPayment: 80000,
      interestRatePct: 6.5,
      loanTermMonths: 360,
      extraMonthlyPayment: 0,
      propertyTaxAnnual: 4400, // ~1.1% of $400k — showcases PITI
      homeInsuranceAnnual: 1800,
    },
  },

  {
    id: "retirement",
    islandId: "retirement",
    label: "Retirement",
    navOrder: 3,
    metaTitle: "Retirement Calculator: Are You On Track to Retire?",
    metaDescription:
      "Use our free retirement calculator to project your investment growth, see how much you'll have saved, and whether your money lasts through retirement.",
    targetKeyword: "retirement calculator",
    h1: "Retirement Calculator: See If You're On Track",
    introText:
      "A retirement calculator is a free planning tool that estimates how much money you'll have saved by your target retirement age and how long those savings will last once you begin making withdrawals. Enter your age, current savings, monthly contribution, and expected return in the calculator above to see your projected balance. It also shows your balance in today's dollars, so inflation doesn't fool you. For example, a 35-year-old saving $500 a month could have about $1,097,072 by age 67.",
    howItWorks:
      "The retirement calculator works in two stages: it grows your savings until retirement, then estimates how much you can safely withdraw each year. During the saving years, it compounds your current balance plus monthly contributions at a fixed annual return you choose. In our example saver's case (age 35, $50,000 saved, $500/month, 7% return), the balance grows to $1,097,072 by age 67. The striking part is the source of that money: your $50,000 starting balance plus $192,000 of new contributions add up to $242,000 you put in. Compound growth adds the other $855,072, so time does the heavy lifting.\n\nFor spending, the calculator applies the 4% rule. It withdraws 4% of your balance in year one, which is $43,883 (about $3,657 per month) for our example. At that rate, the savings last through age 95. The 4% rule is a planning guideline, not a guarantee. To go deeper, try our [retirement savings calculator](/retirement/retirement-savings-calculator/), or model your workplace plan with the [401k calculator](/retirement/401k-calculator/). If the numbers feel high-stakes and you want a professional second opinion, our guide on [how to choose a financial advisor](/guides/how-to-choose-a-financial-advisor/) walks through fiduciary status, fees, and credentials.\n\nHave a retirement plan — now protect it. Once you've projected a nest egg above a few hundred thousand, the next question is what happens to it if you die before spending it, become incapacitated, or need long-term care. A revocable living trust avoids probate on the accounts and property that fund your retirement lifestyle; an ILIT removes life insurance from your taxable estate; and beneficiary designations on 401(k)/IRA accounts override your will, so those need to match your intent. See our [estate planning calculator](/estate-planning/) for a specific plan tier, and the [estate tax calculator](/estate-planning/estate-tax-calculator/) for federal and state exposure under the 2026 $15M exemption (permanent under OBBBA P.L. 119-21).\n\nThe biggest untracked retirement risk is long-term care. Median 2026 nursing home private room is $132,000/year and inflates at ~4.5% annually — a 4-year care period starting at age 82 can consume $600,000+ that your 4%-rule withdrawal was never meant to cover. Medicare pays essentially zero for custodial care. Project your exposure with the [long-term care cost calculator](/elder-care/long-term-care-cost-calculator/), and if projected shortfall is large, model the Medicaid safety net with the [Medicaid spend-down calculator](/elder-care/medicaid-spend-down-calculator/). Start Medicaid Asset Protection Trust planning 5+ years before care is needed — the 60-month lookback under 42 U.S.C. §1396p(c) blocks any last-minute transfers.",
    faqs: [
      { question: "How much will I have when I retire?", answer: "It depends on your savings, contributions, return, and time. The retirement calculator above projects your total. In our example, a 35-year-old saving $500 a month at a 7% return reaches $1,097,072 by age 67, which is about $426,034 in today's dollars." },
      { question: "How much of my retirement balance comes from compound growth?", answer: "Most of it, if you start early. In our example, you start with $50,000 and add $192,000 in contributions, for $242,000 of your own money. Investment growth adds $855,072 more, reaching $1,097,072. Compounding does far more work than your contributions alone." },
      { question: "Will my retirement savings last?", answer: "Often yes, if you withdraw at a careful rate. The calculator uses the 4% rule, taking 4% in year one. In our example that is $43,883, about $3,657 a month, and the savings last through age 95. The 4% rule is a guideline, not a guarantee." },
      { question: "What is the 4% rule?", answer: "The 4% rule is a guideline that says you can withdraw about 4% of your savings in your first year of retirement. It is an assumption built into this calculator, not a promise. Market returns, inflation, and how long you live can all change the outcome." },
      { question: "When do I have to start withdrawing from my retirement accounts?", answer: "Age 73 for most accounts. The IRS requires minimum distributions (RMDs) from traditional IRAs and 401(k)s starting at age 73. Roth IRAs are exempt while you are alive. Use our [RMD calculator](/retirement/rmd-calculator/) to estimate your required amount." },
      { question: "What if I withdraw from my 401(k) early?", answer: "Early 401(k) withdrawals before age 59½ usually trigger a 10% IRS penalty plus income tax. This shrinks your retirement balance and its future growth. Estimate the cost first with our [401k early withdrawal calculator](/retirement/401k-early-withdrawal-calculator/), and see our [tax tips guide](/guides/tax-tips/) for legal ways to reduce the bracket that penalty stacks on top of." },
      { question: "Is this a Monte Carlo retirement calculator?", answer: "No — this calculator uses a straight-line projection with one fixed annual return, not a Monte Carlo simulation. A [Monte Carlo retirement calculator](/monte-carlo-retirement-calculator/) runs thousands of randomized market-return sequences and reports a probability, such as an 85% chance your money lasts to age 95, instead of one number. This calculator's simpler approach is faster for testing 'what if I contribute more' or 'what if I retire later' scenarios, but unlike Monte Carlo tools it can't show how a bad market in your first few retirement years (sequence-of-returns risk) would hurt more than the same loss arriving later, even with an identical average return." },
      { question: "Why do retirement calculators give different results for the same numbers?", answer: "Retirement calculators disagree mainly because of different built-in assumptions, not because the math is wrong. Feed identical age, savings, and contribution figures into two tools and you can still get very different projected balances if one assumes a 7% return and the other 6%, if one strips out inflation and the other doesn't, or if one models taxes on withdrawals while the other shows a pre-tax balance. This calculator shows both a nominal balance and a real (inflation-adjusted) balance, and its 4%-rule withdrawal figure is pre-tax — check what return, inflation, and tax assumptions any other calculator uses before treating one number as more 'right' than another. See our [roundup of the best retirement calculators](/roundup/best-retirement-calculators/) for how several popular tools compare on methodology." },
      { question: "How do I use this retirement calculator?", answer: "Enter your current age, the age you plan to retire, how much you've already saved, your monthly contribution, and an expected annual return. The calculator above compounds those numbers forward to your retirement age, then applies the 4% rule to estimate a year-one withdrawal. Try changing one input at a time — a later retirement age or a higher monthly contribution — to see which lever moves your projected balance the most." },
      { question: "What is the formula behind this retirement calculator?", answer: "The saving side compounds your contributions forward in plain English: each year, the calculator adds your contributions for that year, then grows the running balance by your annual return — the standard compound-growth formula applied to both your existing savings and everything you keep adding. The spending side then applies the 4% rule, multiplying your projected balance at retirement by 4% to estimate your first-year withdrawal." },
      { question: "Can I build my own version of this retirement calculator in a spreadsheet?", answer: "Yes. The same compound-growth and 4%-rule math behind this calculator can be copied cell by cell into Google Sheets or Excel. Our [retirement calculator spreadsheet template](/guides/retirement-calculator-spreadsheet-template/) walks through the exact formulas, so you can see every assumption in plain view before switching back to this calculator to model Social Security, taxes, and inflation together." },
      { question: "Should I count bitcoin or crypto toward my retirement number?", answer: "Be cautious. This calculator assumes one fixed annual return, which fits a diversified stock-and-bond portfolio far better than a volatile single asset like bitcoin. See our guide on [bitcoin retirement calculator considerations](/guides/bitcoin-retirement-calculator-considerations/) for the volatility, tax, and sequence-of-returns risks of leaning on crypto for retirement income." },
      { question: "Does this retirement calculator work if I don't live in the United States?", answer: "No. This calculator is built around U.S. 401(k) and IRA rules, U.S. federal tax brackets, and the Social Security benefit formula, so it will not give an accurate projection for a non-U.S. pension system. See our [international retirement calculators guide](/guides/international-retirement-calculators/) for official retirement resources in the UK, Canada, India, Australia, and New Zealand." },
    ],
    sources: [
      { label: "IRS — 401(k) limit increases to $24,500 for 2026, IRA limit increases to $7,500", url: "https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500" },
      { label: "IRS — Retirement Topics: Required Minimum Distributions (RMDs)", url: "https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-required-minimum-distributions-rmds" },
      { label: "Social Security Administration — Full Retirement Age", url: "https://www.ssa.gov/benefits/retirement/planner/agereduction.html" },
    ],
    defaultPreset: { mode: "projection", currentAge: 35, retirementAge: 67, currentSavings: 50000, monthlyContribution: 500, annualReturnPct: 7, inflationPct: 3, lifeExpectancy: 95 },
  },

  {
    id: "investing",
    islandId: "investing",
    label: "Investing",
    navOrder: 4,
    metaTitle: "Investment Calculator: Project Your Growth",
    metaDescription:
      "Use our free investment calculator to project how your money grows with regular contributions, compounding, and time. See your future balance fast.",
    targetKeyword: "investment calculator",
    h1: "Investment Calculator",
    introText:
      "This investment calculator shows how your money could grow over time based on your starting balance, regular contributions, and chosen annual return. Enter your numbers above to see your estimated future balance. For example, if you start with $10,000 and contribute $500 a month at a 7% annual return, your balance grows to about $300,851 over 20 years. You put in $130,000, and compounding adds $170,851 in growth.",
    howItWorks:
      "The investment calculator above multiplies your contributions by a fixed annual return that compounds monthly. You provide a starting balance, a monthly contribution, an annual return rate, and a number of years. The tool then projects your ending balance and splits it into what you contributed versus what growth added.\n\nHere is the key insight: in the example above, growth of $170,851 is larger than the $130,000 you contributed. Compounding means you earn returns on past returns, so over time growth can overtake your own deposits. The earlier you start, the bigger this effect becomes. This is an estimate — the calculator assumes one fixed annual return, but real markets rise and fall, so actual results will vary. Explore the [compound interest calculator](/investing/compound-interest-calculator/) and [investment growth calculator](/investing/investment-growth-calculator/) to go deeper.\n\nInvestment basics start with three building blocks. A stock is partial ownership in one company. An ETF holds a basket of stocks (or bonds) and trades like a single stock during market hours. An index fund tracks a benchmark like the S&P 500 and simply owns what the index owns — that is why fees are lower. Where you hold them matters too: a taxable brokerage account gives full flexibility but taxes gains each year, while a retirement account (401(k), IRA) defers or eliminates tax but locks the money until age 59½. The SEC's investor.gov guide recommends using tax-advantaged accounts first, then a brokerage for extra savings.\n\nHow to invest in stocks — a 4-step starter framework. First, open a brokerage or IRA account at a low-fee provider (no minimum, no trade commissions on stocks and ETFs). Second, buy a broad, low-cost S&P 500 or total-market index fund — one purchase gives you exposure to hundreds of companies. Third, automate contributions on payday so investing happens before you can spend the money. Fourth, ignore the daily headlines; the S&P 500 has returned about 10% a year on average since 1957 despite dozens of scary drawdowns along the way. Use the [S&P 500 calculator](/investing/sp500-calculator/) to see what a steady contribution schedule would have produced. If you'd rather delegate the plan than DIY it, read our guide on [how to choose a financial advisor](/guides/how-to-choose-a-financial-advisor/) before you sign anywhere.\n\nInvestment strategies worth knowing. Buy-and-hold owns the market long term and skips timing decisions. [Dollar-cost averaging](/investing/dollar-cost-averaging-calculator/) invests the same amount on a fixed schedule, which buys more shares when prices fall and fewer when they rise. Tax-advantaged prioritization means filling accounts in this order: employer 401(k) up to the match, then Roth or traditional IRA, then more 401(k), then a taxable brokerage. The order captures free money and tax breaks before flexibility. Once your accounts are funded, dividend-paying funds and interest-bearing accounts can become steady [passive income streams](/guides/passive-income-ideas/) that complement earned income. If you are deciding how to hold stocks that pay income, see [dividend stocks vs. an S&P 500 index fund](/compare/dividend-stocks-vs-sp500/).",
    faqs: [
      { question: "What is an investment calculator?", answer: "An investment calculator is a tool that projects how your money grows over time. You enter a starting amount, regular contributions, an annual return, and a time period. It then estimates your future balance and how much of it comes from growth versus your own deposits." },
      { question: "How accurate is this investment calculator?", answer: "The calculator gives an estimate, not a guarantee. It assumes one fixed annual return that compounds monthly. Real investment returns change year to year, so your actual balance could be higher or lower than the projection." },
      { question: "Why does growth eventually exceed my contributions?", answer: "Growth exceeds contributions because of compounding. You earn returns on your money and on past returns too. In the example above, $130,000 in deposits produced $170,851 in growth over 20 years, so growth outpaced what you put in." },
      { question: "Why does starting early matter so much?", answer: "Starting early matters because compounding needs time to build. The longer your money stays invested, the more returns stack on top of past returns. FINRA notes that even small investments can grow over time and benefit from compounding." },
      { question: "Which calculator should I use next?", answer: "Pick the tool that matches your goal. Try the [compound interest calculator](/investing/compound-interest-calculator/), the [investment growth calculator](/investing/investment-growth-calculator/), the [high yield savings calculator](/investing/high-yield-savings-calculator/), or the [savings goal calculator](/investing/savings-goal-calculator/). Modeling a systematic monthly contribution outside the U.S.? See the [SIP calculator](/investing/sip-calculator/). Projecting a specific stock or ETF? Try the [stock investment calculator](/investing/stock-investment-calculator/). A federal employee? See the [TSP calculator](/investing/tsp-calculator/). Not sure which type of tool fits your question? Read [how to choose an investment calculator](/guides/how-to-choose-an-investment-calculator/). See all our [free financial calculators](/calculators/)." },
      { question: "I only have a little money to invest — is it even worth starting?", answer: "Yes, you can start investing with as little as $1. Many major brokerages, including [Fidelity](https://www.fidelity.com/trading/fractional-shares) and [Schwab](https://www.schwab.com/brokerage), have a $0 account minimum. Both also let you buy fractional shares for as little as $1. That means you don't need thousands of dollars saved before you begin. Fractional shares let you own a slice of an expensive stock without buying a full share. Your starting amount matters less than consistency. Step three of the 4-step starter framework above is automating a small recurring contribution. Even $25 or $50 a month adds up if it happens automatically, before you can spend the money. See how steady small contributions add up over time with the [dollar-cost averaging calculator](/investing/dollar-cost-averaging-calculator/)." },
      { question: "Can this calculator model biweekly, quarterly, or increasing contributions?", answer: "Not directly. It applies one fixed monthly contribution across your entire timeline, with no separate input for biweekly or quarterly deposits, a one-time lump sum, or a contribution that steps up over time. For biweekly contributions, multiply your biweekly amount by 26 pay periods a year and divide by 12 to get the equivalent monthly figure to enter above. For quarterly, multiply by 4 and divide by 12. To model a raise or a planned increase, run the calculator once per contribution amount: enter your current monthly figure for the years until your next change, note the ending balance, then run it again using that ending balance as your new starting balance and the higher monthly amount for the next stretch. Chaining segments this way builds the same year-by-year schedule a spreadsheet with a changing contribution column would produce. If you would rather not chain runs, the [investment calculator with increasing contributions](/investing/investment-calculator-increasing-contributions/) steps the deposit up each year for you." },
      { question: "Does this calculator adjust for inflation?", answer: "No, this calculator projects nominal returns, not inflation-adjusted (real) returns. The annual return rate you enter compounds on its own without subtracting inflation's effect on purchasing power. To approximate a real return, subtract your expected inflation rate from your return rate before entering it, so a 7% nominal return minus roughly 3% average inflation is close to a 4% real return. A nominal projection answers what your account balance will actually read. A real return answers what that balance will be worth in today's dollars. For a closer look at where the nominal-vs-real gap comes from, and why some well-known 12% return assumptions skip it, see our breakdown of [Dave Ramsey's 12% return rule](/guides/dave-ramsey-12-percent-investment-return-explained/)." },
      { question: "What compounding formula does this calculator use?", answer: "This calculator compounds monthly using the standard future-value-with-contributions formula: FV = P × (1 + r)^n + PMT × [((1 + r)^n − 1) ÷ r], where P is your starting balance, PMT is your monthly contribution, r is your annual return divided by 12, and n is your number of months (years × 12). Enter the same P, PMT, r, and n into a spreadsheet's FV function, written as FV(rate, nper, -payment, -pv), and it reproduces the balance the calculator shows." },
      { question: "What does a 10-year example look like?", answer: "Using the same $10,000 starting balance and $500 monthly contribution from the example above, a 7% annual return over 10 years grows to roughly $106,600. You contribute $70,000 of that total, $10,000 upfront plus $500 for 120 months, and compounding adds about $36,600 in growth. Growth is a smaller share of the total than in the 20-year example above, because compounding needs more time to overtake your own deposits. Run the same inputs for 20 years instead and growth of $170,851 outpaces the $130,000 you put in." },
      { question: "Does this calculator include dividend reinvestment?", answer: "Only if you build it into the return rate you enter. This calculator applies a single blended annual return. It doesn't separately model price appreciation and dividend payouts. Enter a total-return rate, one that already assumes dividends are reinvested, rather than a price-only rate if you want dividends reflected in your projection. For a dedicated walkthrough of dividend reinvestment (DRIP) math and its tax caveats, see our [dividend reinvestment calculator](/investing/dividend-calculator/)." },
      { question: "Does this calculator work outside the United States?", answer: "The calculator itself is USD-based and its examples use U.S. figures, but the compound-growth formula behind it works the same in any currency. Enter your own starting balance and contribution in your local currency and the math still applies. Just use your own country's typical investment return instead of the U.S. figures cited on this page. For appraisal math (NPV, IRR, payback period) that also applies globally, see our [investment appraisal methods guide](/guides/investment-appraisal-methods-npv-irr/). To benchmark net worth internationally rather than project growth, see the [international net worth calculator](/net-worth/net-worth-calculator-international/)." },
      { question: "Do the 401(k), IRA, and TSP references on this page apply if I'm not in the United States?", answer: "No, the 401(k), IRA, and TSP accounts mentioned on this page are US-specific tax structures that have no direct equivalents abroad. While the calculator's compounding math is currency-agnostic, you should substitute your own country's tax-advantaged account rules rather than following the US funding order outlined here. If you project growth using our [S&P 500 calculator](/investing/sp500-calculator/), the historical return percentage applies universally, but the inputs and outputs are denominated in USD. You will need to convert your local currency contributions into US dollars, or convert the final balance projection back into your local currency, to make an accurate comparison." },
    ],
    sources: [
      { label: "SEC Investor.gov — Compound Interest Calculator", url: "https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator" },
      { label: "SEC Investor.gov — Save and Invest", url: "https://www.investor.gov/introduction-investing/investing-basics/save-and-invest" },
      { label: "FINRA — Financial Tips for New Investors", url: "https://www.finra.org/investors/insights/tips-new-investors" },
    ],
    defaultPreset: { currentBalance: 10000, monthlyContribution: 500, annualReturnPct: 7, years: 20 },
  },

  {
    id: "portfolio",
    islandId: "portfolio",
    label: "Portfolio",
    navOrder: 5,
    metaTitle: "Portfolio Calculator: Return, Risk & Growth",
    metaDescription:
      "Free online portfolio calculator — no app or spreadsheet needed. Enter stocks, bonds, real estate, and cash to estimate return, risk, Sharpe ratio, and growth.",
    targetKeyword: "portfolio calculator",
    h1: "Portfolio Calculator",
    introText:
      "This portfolio calculator estimates your investment mix's expected return, risk, and long-term growth based on how your money is divided among stocks, bonds, real estate, and cash. Enter your holdings above to see your projected return, volatility, and Sharpe ratio in seconds.\n\nThe figures are based on long-run historical averages used as model assumptions, so treat them as estimates, not guarantees. Use the calculator to see how changes to your asset mix affect the balance between risk and reward.\n\nIt models only an unleveraged mix. If you're borrowing against the account itself, see our guide to [portfolio margin and leverage](/guides/portfolio-margin-and-leverage-explained/) to understand how that risk works instead.",
    howItWorks:
      "The portfolio calculator turns your asset mix into three core numbers: expected return, volatility, and the Sharpe ratio. Expected return is the weighted average of each asset class's long-run estimate. Volatility measures how much your value may swing year to year, and it accounts for how assets move together. Because stocks and bonds often move differently, holding both lowers volatility more than it lowers return. That is diversification, sometimes called the only free lunch in investing.\n\nThe Sharpe ratio equals expected return minus the 2.5% risk-free rate, divided by volatility, so it rewards return per unit of risk. A 100% stock mix has a higher expected return but usually a worse Sharpe ratio than a diversified mix. Take a balanced $100,000 portfolio of $60,000 stocks, $30,000 bonds, and $10,000 cash, contributing $500 a month. It shows a 7.45% expected return, 9.87% volatility, and a 0.50 Sharpe ratio. These outputs rest on model assumptions drawn from historical averages, so they are estimates, not promises of future results. Dig deeper with the [asset allocation calculator](/portfolio/asset-allocation-calculator/) and the [portfolio risk calculator](/portfolio/portfolio-risk-calculator/).\n\nThis calculator models pre-tax return and risk, not what you actually keep after taxes. If part of your mix sits in a regular taxable brokerage account, selling a winner to rebalance or fund a goal triggers capital gains tax. That tax shrinks the return shown above before it ever reaches your pocket. The [taxable vs. tax-deferred calculator](/taxable-vs-tax-deferred/) shows how much that tax bite costs over time compared with holding the same mix inside a 401(k) or IRA.\n\nIf retirement is why you're running these numbers, treat this calculator as one piece of a bigger plan. The [retirement calculator](/retirement/) layers your Social Security estimate, savings rate, and withdrawal plan on top of the return and risk figures shown here. Together they show whether this specific asset mix actually gets you to your retirement goal.",
    faqs: [
      { question: "What does this portfolio calculator do?", answer: "This portfolio calculator analyzes your asset mix to estimate expected return, risk, and long-term growth. You enter how much you hold in stocks, bonds, real estate, and cash. It then returns a weighted expected return, a portfolio volatility figure, and a Sharpe ratio. To go deeper on any one piece, try the [asset allocation calculator](/portfolio/asset-allocation-calculator/) or the [expected return calculator](/portfolio/expected-return-calculator/)." },
      { question: "How does diversification lower my risk?", answer: "Diversification lowers risk by spreading money across assets that do not move together. The SEC notes that diversification can limit losses when one investment falls but others hold up. Because stocks and bonds often move in different directions, a blended portfolio swings less than a single asset class. This is why volatility can drop more than expected return, giving you a better risk-adjusted result. Read the volatility figure above as your portfolio's diversification score. The lower it sits compared with an all-stock mix, the more your holdings are actually spreading risk instead of moving together." },
      { question: "What is a good Sharpe ratio?", answer: "A higher Sharpe ratio is better because it means more return per unit of risk. The example balanced portfolio above shows a Sharpe ratio of 0.50. A 100% stock mix may earn a higher expected return but often posts a lower Sharpe ratio, since its risk rises faster than its reward. Use the [portfolio risk calculator](/portfolio/portfolio-risk-calculator/) to compare risk-adjusted results across mixes." },
      { question: "Are the return and risk figures guaranteed?", answer: "No, the figures are estimates, not guarantees. They use long-run historical averages as model assumptions, such as 10% expected return for stocks and 4% for bonds. Real markets vary widely from year to year, and past performance does not predict future results. In the example, a typical year for the balanced portfolio could range from about $97,583 to $117,317. To see how a specific mix would have actually performed across real historical market cycles instead of a model estimate, compare the [best portfolio backtesting tools](/roundup/best-portfolio-backtesting-and-analysis-tools/)." },
      { question: "What growth can a balanced portfolio show over time?", answer: "Growth depends on your mix, contributions, and time horizon. In the example, a $100,000 balanced portfolio with $500 monthly contributions projects to about $679,255 over 20 years. Of that total, $220,000 is contributions and $459,255 is estimated growth. The classic 60/30/10 split is close to a [60/40 portfolio calculator](/portfolio/60-40-portfolio-calculator/) mix, and you can compare more tools on our [calculators](/calculators/) page." },
      { question: "What do portfolio alpha, attribution, and tracking error actually measure?", answer: "Alpha measures the return your portfolio earned above what a benchmark like the S&P 500 would predict for the same amount of risk. Attribution splits that gap into two pieces: how much came from your overall asset mix, and how much came from the specific holdings you picked. Tracking error measures how closely your return follows a chosen benchmark day to day. Duration measures how much a bond's price moves for each 1% change in interest rates. This calculator computes your expected return, volatility, and Sharpe ratio directly, and each of those other measures is built from those same inputs. It doesn't output a separate alpha, attribution, or duration number for every holding. A portfolio concentrated in one stock shows higher volatility here than the same money spread across stocks, bonds, real estate, and cash. That volatility gap is the same risk alpha, attribution, and concentration analysis are all trying to describe in more specialized terms. For the exact formula behind beta, variance, turnover, and NAV, with worked examples, see our [portfolio metrics formulas guide](/guides/portfolio-metrics-formulas-explained/)." },
      { question: "How do fees affect my portfolio return?", answer: "Fees reduce your return every year, and because your portfolio compounds, that reduction compounds too. Take the balanced $100,000 portfolio example above, growing at a 7.45% expected return with $500 added monthly: over 20 years it reaches about $679,255. Add a 1% annual fund fee and the return drops to 6.45%. The same portfolio then reaches only about $580,764, a gap of roughly $98,490 lost to fees alone over the same 20 years. Run your own numbers through the calculator above at a lower return to see what a real fund fee would cost your specific mix." },
    ],
    sources: [
      { label: "SEC Investor.gov — Beginners' Guide to Asset Allocation, Diversification, and Rebalancing", url: "https://www.investor.gov/additional-resources/general-resources/publications-research/info-sheets/beginners-guide-asset" },
      { label: "FINRA — Asset Allocation and Diversification", url: "https://www.finra.org/investors/investing/investing-basics/asset-allocation-diversification" },
    ],
    defaultPreset: { stocks: 60000, bonds: 30000, realEstate: 0, cash: 10000, monthlyContribution: 500, years: 20 },
  },

  {
    id: "real-estate",
    islandId: "real-estate",
    label: "Real Estate",
    navOrder: 6,
    metaTitle: "Rental Property Calculator: Cash Flow & ROI Tools",
    metaDescription:
      "Use our free rental property calculator to analyze cash flow, cap rate, cash-on-cash return, and long-term ROI before you buy.",
    targetKeyword: "rental property calculator",
    h1: "Rental Property Calculator: Analyze Cash Flow and Returns",
    introText:
      "The rental property calculator above helps you determine whether a single-family rental is a smart investment. Enter the purchase price, rent, loan terms, and expenses, and you'll see the cash flow, cap rate, cash-on-cash return, and long-term ROI in seconds. It's designed for first-time buyers and seasoned landlords alike. The detailed guides below explain each metric so you can read your results with confidence.",
    howItWorks:
      "A rental property calculator estimates your profit by subtracting all costs from your rental income. It starts with effective gross income, which is your annual rent minus a vacancy allowance. Then it subtracts operating expenses like taxes, insurance, maintenance, and management to find net operating income (NOI). Finally, it subtracts your mortgage payment to reveal your cash flow.\n\nFour numbers tell the story. NOI is income after operating costs but before the loan. Cap rate is NOI divided by purchase price, a quick way to compare deals. Cash flow is the cash left each month after the mortgage. Cash-on-cash return is annual cash flow divided by the cash you invested.\n\nReal estate investing fundamentals for first-time buyers. Cap rate compares deals as if you paid cash — use the [cap rate calculator](/real-estate/cap-rate-calculator/) to screen properties in seconds. Cash-on-cash return measures the yield on your actual down payment, which is what a leveraged investor really earns; the [cash flow calculator](/real-estate/cash-flow-calculator/) shows both. The 1% rule (monthly rent ≥ 1% of purchase price) is a screening shortcut, not a verdict — most deals in expensive metros fail it, so run the full numbers before you walk away. Leverage cuts both ways: a mortgage magnifies your return when rents rise and your losses when values fall, so early on prioritize positive cash flow over hoped-for appreciation. Beginners lose more money to bad cash flow than to bad markets. Rental cash flow is one of the classic streams covered in our [passive income ideas guide](/guides/passive-income-ideas/), alongside dividends and interest.\n\nTaxes are where rentals quietly beat other investments. IRS Publication 527 lets you depreciate the building (not the land) over 27.5 years using GDS, which creates a paper loss that shelters real rental income. You can also deduct mortgage interest, property taxes, insurance, repairs, and management fees. A 1031 like-kind exchange lets you sell one rental and roll the gain into another without paying capital gains tax — the rules are strict on timing and property use, so read Pub 527 and consult a CPA before you file. This is general information, not tax advice. The [ROI calculator](/real-estate/roi-calculator/) helps you compare total returns across properties before you commit.",
    faqs: [
      { question: "How does a rental property calculator work?", answer: "A rental property calculator subtracts your vacancy loss, operating expenses, and mortgage payment from your rental income. Take this example: a $350,000 home with 25% down rents for $2,800 a month. After a 5% vacancy allowance, taxes, insurance, maintenance, and management, the net operating income is $20,844 a year. The mortgage of $1,746 a month leaves cash flow near break-even, about -$9 a month." },
      { question: "Is a break-even rental property still a good investment?", answer: "Yes, a near break-even property can still earn a strong return. In the example above, monthly cash flow is roughly -$9, yet the 20-year annualized return (IRR) is 9.45%. Two forces drive this: the property appreciates over time, and each mortgage payment builds your equity. Cash flow is only part of the picture, so judge a deal on total return, not just monthly profit." },
      { question: "What is a good cap rate and cash-on-cash return?", answer: "Cap rate and cash-on-cash return depend on your market, but here is what the example shows. The cap rate is 5.96%, found by dividing the $20,844 NOI by the $350,000 price. The cash-on-cash return is -0.12%, the annual cash flow of about -$113 divided by the $98,000 invested. Use the [cap rate calculator](/real-estate/cap-rate-calculator/) and [cash-on-cash return calculator](/real-estate/cash-on-cash-return-calculator/) to test your own numbers." },
      { question: "What does DSCR mean for a rental property?", answer: "DSCR (debt service coverage ratio) measures whether rent covers the mortgage. It divides net operating income by your annual loan payment. In the example, the DSCR is 0.99, just under 1.0. A DSCR below 1 means the property's income does not fully cover the loan payment, so you must add cash to make up the gap. Many lenders want a DSCR of 1.2 or higher. A DSCR loan for an investor who already carries several other financed properties is often a [portfolio loan](/guides/portfolio-loan-mortgage-explained/) the lender keeps in-house rather than sells, which changes what it costs." },
      { question: "What is the 1% rule in rental investing?", answer: "The 1% rule says monthly rent should equal at least 1% of the purchase price. In the example, $2,800 in rent on a $350,000 home is 0.80%, below the threshold. The rule is a fast screen, not a verdict. It ignores taxes, financing, and appreciation, so always run the full numbers in the [rental cash flow calculator](/real-estate/cash-flow-calculator/) before deciding." },
      { question: "How is rental income taxed?", answer: "Rental income is taxable, but many costs are deductible. The IRS requires you to report all rent you receive, including advance rent and certain tenant payments. You can deduct operating expenses like mortgage interest, property taxes, insurance, repairs, and management fees. You also depreciate the building over 27.5 years. See IRS Topic No. 414 and Publication 527 for the full rules." },
    ],
    sources: [
      { label: "IRS Topic No. 414, Rental Income and Expenses", url: "https://www.irs.gov/taxtopics/tc414" },
      { label: "IRS Publication 527, Residential Rental Property", url: "https://www.irs.gov/publications/p527" },
    ],
    defaultPreset: {
      purchasePrice: 350000, downPaymentPct: 25, closingCostsPct: 3, interestRatePct: 7, loanTermYears: 30,
      monthlyRent: 2800, vacancyRatePct: 5, propertyTaxAnnual: 4200, insuranceAnnual: 1500,
      maintenancePctOfRent: 8, managementPctOfRent: 8, appreciationPct: 3, rentGrowthPct: 2,
      expenseGrowthPct: 2, sellingCostsPct: 7, holdYears: 20,
    },
  },

  {
    id: "net-worth",
    updated: "2026-12-09",
    islandId: "net-worth",
    label: "Net Worth",
    navOrder: 7,
    metaTitle: "Net Worth Calculator: Quick, Easy & Free",
    metaDescription:
      "Free net worth calculator. Add assets, subtract debts, and compare your total to Federal Reserve median net worth by age.",
    targetKeyword: "net worth calculator",
    h1: "Net Worth Calculator",
    introText:
      "Use this free net worth calculator to add up your assets, subtract your debts, and see how you compare with Federal Reserve benchmarks. In the calculator above, enter your cash, investments, retirement accounts, home equity, and vehicles, then add your mortgages, loans, and credit card balances. In seconds, you will see your total net worth, your [liquid net worth](/net-worth/liquid-net-worth-calculator/), and your debt-to-asset ratio.",
    howItWorks:
      "Net worth equals everything you own minus everything you owe. The Federal Reserve's 2022 Survey of Consumer Finances reports median net worth that rises sharply with age: $39,000 under 35, $135,600 at 35–44, $247,200 at 45–54, $364,500 at 55–64, $409,900 at 65–74, and $335,600 at 75 or older. The median is the better yardstick than the average (mean), because a small number of very wealthy households pulls the average sharply higher.\n\nTake a sample household with a 40-year-old head: $550,000 in total assets ($15,000 cash, $40,000 taxable investments, $120,000 retirement, $350,000 home, $25,000 vehicles) and $296,000 in total debts ($250,000 mortgage, $18,000 auto, $22,000 student loans, $6,000 cards). Net worth is $254,000, about $118,400 above the 35–44 median of $135,600. Liquid net worth, however, is -$241,000 because only $55,000 of those assets are liquid. That gap is why homeowners often look wealthier than they feel. Learn the full method on [how to calculate net worth](/net-worth/how-to-calculate-net-worth/). Households crossing the seven-figure mark often start weighing professional help — see our guide on [how to choose a financial advisor](/guides/how-to-choose-a-financial-advisor/) for what to look for.\n\nKnow your net worth — now protect it for your family. Once you cross a few hundred thousand in combined assets (especially with kids or cross-state property), a will alone stops being enough and the calculus flips to probate avoidance, guardianship, and — above roughly $15M federal or a state estate tax threshold — estate tax planning. Our [estate planning calculator](/estate-planning/) maps your specific net worth and family situation to the right plan tier (simple will, complex will, revocable trust, or full estate plan), and the [estate tax calculator](/estate-planning/estate-tax-calculator/) shows your federal + state exposure using the 2026 numbers.",
    faqs: [
      { question: "What is a net worth calculator?", answer: "A net worth calculator totals your assets and subtracts your liabilities to show what you would have left if you sold everything and paid off every debt. The calculator above does this instantly and benchmarks the result against Federal Reserve median net worth data by age." },
      { question: "What is a good net worth for my age?", answer: "A good benchmark is the Federal Reserve SCF median for your age bracket: $39,000 under 35, $135,600 at 35–44, $247,200 at 45–54, $364,500 at 55–64, and $409,900 at 65–74. See age-by-age targets in our [net worth by age calculator](/net-worth/net-worth-by-age-calculator/)." },
      { question: "Why is mean net worth so much higher than median?", answer: "Mean net worth is much higher than median because wealth in the U.S. is heavily skewed toward the top. A small share of ultra-wealthy households pulls the average up, so the median is the better yardstick for a typical family." },
      { question: "What is liquid net worth and why does it matter?", answer: "Liquid net worth counts only assets you can convert to cash quickly, like checking, savings, and taxable investments, minus your total debt. It often surprises homeowners because home equity and retirement accounts are not liquid. Try the [liquid net worth calculator](/net-worth/liquid-net-worth-calculator/) for the full picture." },
      { question: "What counts as an asset versus a liability?", answer: "Assets are things you own with cash value: bank accounts, investments, retirement accounts, real estate, and vehicles. Liabilities are debts you owe: mortgages, auto loans, student loans, and credit card balances. The calculator above walks you through each category." },
      { question: "How often should I recalculate my net worth?", answer: "Recalculate your net worth once a quarter. That cadence catches investment swings, debt paydown, and home value changes without becoming noise. Bookmark the calculator above, or if you'd rather build your own running spreadsheet, see our [net worth spreadsheet template guide](/guides/net-worth-calculator-spreadsheet-template/). For a broader comparison of calculators and linked-account tracking apps, see [best net worth tracking tools](/roundup/best-net-worth-tracking-tools/). Not sure which calculator to run first, or how they connect to each other? See [how to use a financial planning calculator](/guides/financial-planning-calculator/). Or browse more tools at [our calculator hub](/calculators/)." },
      { question: "Why does net worth matter?", answer: "Net worth matters because it nets out everything you own against everything you owe, which reads your financial position more clearly than income alone. Two people earning the same salary can carry very different net worth, since one may hold high debt and low savings while the other has paid down debt and built assets. Tracking the number over time shows whether you're actually building wealth or just moving money around, because a rising net worth means assets are growing faster than debt. For how your own number compares to others your age, see our [net worth by age calculator](/net-worth/net-worth-by-age-calculator/)." },
      { question: "How does net worth relate to retirement readiness?", answer: "Net worth relates to retirement readiness through your invested assets specifically, not your total net worth. Home equity and a paid-off car count toward net worth but don't produce retirement income unless you sell or borrow against them, so readiness depends on retirement accounts and other invested assets rather than the full total. Run your full retirement plan with our [retirement calculator](/retirement/), or check whether your current invested assets have already grown large enough to coast to that number on their own with the [Coast FIRE calculator](/coast-fire/)." },
      { question: "Is net worth the same as net income or equity?", answer: "Net worth is not the same as net income or equity. Net income measures what you earn over a period like a month or a year after taxes, while net worth is a point-in-time snapshot of your total assets minus all liabilities. Equity measures your ownership stake in a single asset, such as a home value minus its mortgage balance, and it serves as just one input that feeds into your total net worth." },
    ],
    sources: [
      { label: "Federal Reserve — Survey of Consumer Finances", url: "https://www.federalreserve.gov/econres/scfindex.htm" },
      { label: "Consumer Financial Protection Bureau — Your Money, Your Goals", url: "https://www.consumerfinance.gov/consumer-tools/educator-tools/your-money-your-goals/" },
    ],
    defaultPreset: { cash: 15000, investments: 40000, retirement: 120000, realEstate: 350000, vehicles: 25000, mortgage: 250000, autoLoans: 18000, studentLoans: 22000, creditCards: 6000, age: 40 },
  },

  {
    id: "budget",
    islandId: "budget",
    label: "Budget",
    published: "2026-11-24",
    updated: "2026-12-16",
    navOrder: 8,
    metaTitle: "Budget Calculator: Plan Your Monthly Spending",
    metaDescription:
      "Free budget calculator using the 50/30/20 rule or zero-based method. Enter your take-home pay and expenses to see exactly where your money should go.",
    targetKeyword: "budget calculator",
    h1: "Budget Calculator",
    introText:
      "A budget calculator gives every dollar a plan by dividing your take-home pay among needs, wants, and savings. The calculator above uses the popular 50/30/20 rule: 50% of income goes to needs, 30% to wants, and 20% to savings and debt payoff. It also includes a zero-based mode for budgeting every dollar to zero.\n\nEnter your monthly income and spending to see your targets, where you're over, and how much you have left to assign. For example, if you take home $5,000 a month after tax, the 50/30/20 rule allocates $2,500 to needs, $1,500 to wants, and $1,000 to savings.",
    howItWorks:
      "A budget works by comparing what you earn to what you plan to spend, then steering the gap toward your goals. The calculator above groups spending into three buckets. Needs are costs you can't skip — housing, utilities, groceries, transportation, insurance, and the minimum payments on your debts. Wants are lifestyle choices like dining out, subscriptions, travel, and — often overlooked — [an annual-fee credit card whose perks you don't actually use](/guides/credit-card-perks-worth-it/). Savings covers your emergency fund, retirement and investing, and any extra debt payoff above the minimum.\n\nThe 50/30/20 rule, popularized by Senator Elizabeth Warren in her book All Your Worth, recommends 50% of after-tax income for needs, 30% for wants, and 20% for savings and debt. These are guidelines, not laws — in high-cost areas, needs often run higher, which simply means a smaller wants bucket. The zero-based method, used by Dave Ramsey's EveryDollar and others, takes a different angle: income minus expenses should equal zero, so every dollar is assigned a job before the month begins. Use the toggle above to switch between the two. To turn your leftover into wealth, see how to [grow your savings](/investing/) and [track your net worth](/net-worth/).\n\nHow to make a budget in 5 steps. First, tally your monthly take-home pay — the amount that actually hits your bank account after taxes and payroll deductions. Second, list every expense, splitting fixed costs (rent, insurance, loan payments) from variable ones (groceries, gas, dining). Price the gas line with the [fuel cost calculator](/budget/fuel-cost-calculator/). Third, pick a framework: the [50/30/20 rule](/budget/50-30-20-budget-calculator/) if you want a quick guardrail, zero-based if you want tight control, or a [household budget](/budget/household-budget-calculator/) approach if two incomes fund one plan. Fourth, allocate leftover income to savings and debt payoff before wants — the CFPB's Money Smart guide calls this \"paying yourself first.\" Fifth, review once a month and adjust; a budget only works if it survives contact with real spending.\n\nHow to create a family budget adds three layers. Child care and education are often the second-largest line after housing — the BLS Consumer Expenditure Survey shows families with children spend 5–15% of income here, so treat it as a need, not a want. Joint accounts simplify the math but require a monthly money check-in so no one is surprised. Build a \"kid inflation\" buffer for growth spurts, school fees, and activities that arrive in lumpy bursts. The [monthly budget calculator](/budget/monthly-budget-calculator/) handles single-earner households; the [household budget calculator](/budget/household-budget-calculator/) is built for two incomes and shared bills.\n\nA looser cousin of 50/30/20 worth knowing is the 70/20/10 rule: 70% of income for everyday living expenses, 20% for savings, and 10% for debt payoff or giving. The appeal is simplicity — only three numbers instead of the finer needs/wants split 50/30/20 requires. The trade-off is real: lumping needs and wants into one 70% bucket makes it harder to spot which part of that spending is optional, so a household that could easily cut wants to escape high-interest debt may not notice the room to do it. 70/20/10 tends to fit best for disciplined savers with modest fixed costs and little or no high-interest debt; it fits worst for anyone carrying credit card balances, since the plan has no built-in signal to prioritize debt payoff the way 50/30/20's separate wants bucket does. If your fixed costs are unusually low relative to income, run both frameworks through the calculator above and see which produces a savings target you'll actually hit.",
    faqs: [
      { question: "What is a budget calculator?", answer: "A budget calculator totals your take-home income and planned spending to show whether you have a surplus or a shortfall, and how your spending compares to recommended targets. The calculator above splits your money into needs, wants, and savings using the 50/30/20 rule, or lets you budget every dollar to zero." },
      { question: "What is the 50/30/20 budget rule?", answer: "The 50/30/20 rule allocates 50% of your after-tax income to needs, 30% to wants, and 20% to savings and debt payoff. It comes from Senator Elizabeth Warren's book All Your Worth and is the most widely used quick-start budgeting framework because it needs just one number — your monthly take-home pay." },
      { question: "What is the 70/20/10 budget rule and how does it compare to 50/30/20?", answer: "The 70/20/10 rule allocates 70% of income to everyday living expenses, 20% to savings, and 10% to debt payoff or giving — one broad spending bucket instead of 50/30/20's separate needs and wants categories. It's simpler to set up, but because needs and wants are combined, it's harder to tell how much of that 70% is actually optional, which can hide room to cut spending and pay down debt faster." },
      { question: "Is the 70/20/10 budget a good idea if I have credit card debt?", answer: "Usually not as a starting point. Because 70/20/10 lumps needs and wants together and only sets aside 10% for debt, it doesn't force the same scrutiny of discretionary spending that 50/30/20's separate wants bucket does — and high-interest debt can grow faster than a flat 10% allocation pays it down. The 50/30/20 rule or a zero-based budget generally works better once you're actively paying off debt; see what [credit score you'd need for a 0% APR balance transfer card](/guides/credit-score-for-0-apr-credit-card/) as a faster way to attack the balance." },
      { question: "Should I use gross or take-home income for a budget?", answer: "Use take-home (after-tax) income — the amount that actually lands in your account. The 50/30/20 rule is built on after-tax pay. If you save for retirement through payroll deductions, you can add that back in and count it inside your 20% savings bucket." },
      { question: "What is zero-based budgeting?", answer: "Zero-based budgeting assigns every dollar of income a specific job until income minus expenses equals zero. It doesn't mean spending everything — money sent to savings or debt counts as a job. This is the method behind Dave Ramsey's EveryDollar app, and you can switch to it with the toggle in the calculator above." },
      { question: "Do minimum debt payments count as a need or savings?", answer: "Minimum required debt payments are needs — they're non-negotiable, so they belong in the 50% bucket. Any extra you pay above the minimum to get out of debt faster counts in the 20% savings and debt-payoff bucket. Keeping the two separate is the most common 50/30/20 mistake. If credit card debt is the target, see what [credit score a 0% APR card typically needs](/guides/credit-score-for-0-apr-credit-card/) before assuming a balance transfer is an option." },
      { question: "How much of my income should I save?", answer: "The 50/30/20 rule targets 20% of take-home pay for savings and debt payoff combined. If you have high-interest debt, focus that 20% on eliminating it first, then redirect it to an emergency fund and investing. See the [savings goal calculator](/investing/savings-goal-calculator/) to plan a target, or read [how to use a financial planning calculator](/guides/financial-planning-calculator/) to see how your savings rate connects to net worth and retirement readiness. If you are saving toward one event, such as a wedding, the [wedding budget calculator](/wedding-budget-calculator/) turns a total into category amounts and a monthly savings figure." },
      { question: "Can selling unused PTO help me hit a savings goal faster?", answer: "It can, if your employer offers a leave sell-back or PTO buyback option. Use the [PTO cash-out calculator](/pto-cashout/) to see the gross and estimated net payout from selling a specific number of days, then route that lump sum straight into the savings or debt-payoff bucket above." },
    ],
    sources: [
      { label: "Consumer Financial Protection Bureau — Making a budget", url: "https://www.consumerfinance.gov/consumer-tools/educator-tools/youth-financial-education/teach/activities/creating-budget/" },
      { label: "Warren & Tyagi — All Your Worth: The Ultimate Lifetime Money Plan", url: "https://www.elizabethwarren.com/" },
    ],
    defaultPreset: {
      monthlyIncome: 5000,
      mode: "50-30-20",
      amounts: { housing: 1500, utilities: 220, groceries: 500, transportation: 300, insurance: 180, minimumDebt: 150, dining: 300, entertainment: 130, shopping: 220, funMisc: 150, emergencyFund: 250, retirement: 600, extraDebt: 300 },
    },
  },

  // ---- Pillar 1: Professional Services — Tax Resolution ----
  // Different audience from /guides/tax-tips (which covers proactive planning). This hub is for
  // taxpayers already behind — negotiating IRS debt, penalties, and collection notices. Grounded in
  // IRS Form 656-B (OIC), IRC §6502 (CSED), IRM 5.14/5.16 (IA + CNC), and Pub 971 (Innocent Spouse).
  // Engine: src/lib/tax-resolution-hub.ts. Island: TaxResolutionHubCalculator.
  {
    id: "tax-resolution",
    islandId: "tax-resolution",
    label: "Tax Resolution",
    published: "2026-11-24",
    updated: "2026-12-16",
    navOrder: 9,
    metaTitle: "Tax Resolution Calculator: What Are Your IRS Options?",
    metaDescription:
      "Free tax resolution calculator. Enter what you owe, your income, and assets — see whether an OIC, IRS payment plan, or hardship status fits your situation.",
    targetKeyword: "tax resolution calculator",
    h1: "Tax Resolution Calculator: See Your IRS Relief Options",
    introText:
      "A tax resolution calculator matches your IRS debt with the specific relief program most likely to work: Offer in Compromise, installment agreement, Currently Not Collectible, penalty abatement, or Innocent Spouse Relief. The calculator above does this in seconds. Just enter how much you owe, your monthly income, your allowable living expenses, your net asset equity, and whether the debt is joint.\n\nFor example, if someone owes $42,000, has $700 a month in disposable income, and has $8,000 in equity, their IRS Reasonable Collection Potential is $16,400, the floor for a viable Offer in Compromise.",
    howItWorks:
      "An IRS tax debt has five main paths out, and the right one depends on the ratio of what you can pay to what you owe. The calculator applies the IRS's own math — Reasonable Collection Potential (RCP) — which equals your net asset equity plus a multiple of your monthly disposable income: 12 months for a Lump-Sum Cash Offer, 24 months for a Periodic Payment Offer. If RCP is meaningfully less than your debt, an Offer in Compromise is viable. The IRS accepted 7,199 of 33,591 offers in FY2025 — a 21.4% acceptance rate — so it's a real path, not a marketing slogan.\n\nIf your RCP equals or exceeds the debt, the IRS will collect in full and you're choosing between installment structures. A short-term payment plan (up to 180 days, no setup fee) works if you can pay it off fast. A streamlined installment agreement is the online default for individuals owing $50,000 or less — $22 setup with direct debit, and your failure-to-pay penalty drops from 0.5% to 0.25% per month the day the plan is approved. Owe more than $50,000 and the IRS requires Form 433-F to review your full financial picture before approving a non-streamlined agreement.\n\nThere's also a hardship track. If your allowable living expenses meet or exceed your income — measured against the IRS Collection Financial Standards for your county and family size — the IRS should place your account in Currently Not Collectible status. Active collection stops, but the 10-year Collection Statute Expiration Date (CSED) under IRC §6502(a)(1) keeps running in your favor. If the CSED expires before your finances improve, the debt is gone. Two frequently overlooked options round out the picture: First Time Abate strips out failure-to-file and failure-to-pay penalties if you've been penalty-free for the last 3 years, and Innocent Spouse Relief under IRC §6015 can remove liability entirely if the debt came from a spouse's under-reporting. If you're current on taxes and looking for planning rather than resolution, our [tax tips guide](/guides/tax-tips/) covers that side. This page is for when you're already behind.",
    faqs: [
      {
        question: "What is a tax resolution calculator?",
        answer:
          "A tax resolution calculator maps IRS tax debt to the relief program most likely to fit — Offer in Compromise, installment agreement, Currently Not Collectible, penalty abatement, or Innocent Spouse Relief. This one takes your debt amount, income, allowable living expenses, and asset equity, then applies the IRS's Reasonable Collection Potential formula to show which path applies and roughly what professional help would cost.",
      },
      {
        question: "Is IRS tax relief legit?",
        answer:
          "IRS tax relief is real. Offer in Compromise, installment agreements, Currently Not Collectible status, and penalty abatement are all statutory programs the IRS administers under the Internal Revenue Code, not marketing gimmicks. The FY2025 IRS Data Book shows 7,199 of 33,591 offers were accepted — a 21.4% acceptance rate. The catch is that companies promising 'pennies on the dollar' before ever seeing your Form 433 financials rarely deliver what the IRS actually approves. Real relief is what the IRS's own Reasonable Collection Potential math says you can pay.",
      },
      {
        question: "How much does tax relief cost?",
        answer:
          "Professional fees typically run $3,500 to $7,500 for an Offer in Compromise, $500 to $1,500 for a penalty-abatement request, and $1,500 to $3,500 for a non-streamlined installment agreement above the $50,000 threshold. Streamlined online installment agreements cost just $22 to set up with direct debit — most people don't need a professional for those. The IRS's own $205 Offer in Compromise application fee is waived if your income is at or below 250% of the federal poverty guidelines.",
      },
      {
        question: "Can back taxes be forgiven?",
        answer:
          "Yes, in three specific ways. An accepted Offer in Compromise settles the debt for less than the balance owed. A Partial Pay Installment Agreement lets you pay less than the full amount over the remaining CSED; whatever is unpaid when the 10-year statute expires disappears. And if the IRS places you in Currently Not Collectible status and your finances don't recover before the CSED, the debt expires. Blanket 'IRS forgiveness programs' pitched in ads are usually one of these three routes in disguise.",
      },
      {
        question: "What happens if I ignore back taxes?",
        answer:
          "Ignoring back taxes triggers a predictable escalation. Failure-to-pay penalty runs 0.5% per month (capped at 25% of the balance), interest accrues at the IRS quarterly underpayment rate (7% per year for the third quarter of 2026), and a Notice of Federal Tax Lien can be filed against your assets. Continued non-response leads to wage garnishment or a bank levy, and the State Department can revoke or refuse passport renewal once seriously delinquent tax debt exceeds roughly $62,000. The debt does not go away on its own — the 10-year CSED clock starts only when the tax is assessed.",
      },
      {
        question: "What's the difference between a tax attorney, CPA, and Enrolled Agent?",
        answer:
          "All three can represent you before the IRS, but their strengths differ. Enrolled Agents are federally licensed by the IRS specifically for tax representation and are usually the most affordable option ($150–$300/hour). CPAs bring broader accounting depth — useful if bookkeeping errors caused the debt. Tax attorneys ($300–$600/hour) add attorney-client privilege and are the right call if there is criminal exposure, complex Innocent Spouse issues, or a Tax Court petition on the table.",
      },
    ],
    sources: [
      { label: "IRS — Payment plans (installment agreements)", url: "https://www.irs.gov/payments/payment-plans-installment-agreements" },
      { label: "IRS — Offer in Compromise", url: "https://www.irs.gov/payments/offer-in-compromise" },
      { label: "IRS — Form 656 Booklet (OIC application)", url: "https://www.irs.gov/pub/irs-pdf/f656b.pdf" },
      { label: "IRS — Failure to Pay Penalty", url: "https://www.irs.gov/payments/failure-to-pay-penalty" },
      { label: "IRS — Quarterly interest rates on underpayments", url: "https://www.irs.gov/payments/quarterly-interest-rates" },
      { label: "IRS — Innocent Spouse Relief (IRC §6015)", url: "https://www.irs.gov/businesses/small-businesses-self-employed/innocent-spouse-relief" },
      { label: "IRS — First Time Abate (penalty relief)", url: "https://www.irs.gov/payments/penalty-relief-due-to-first-time-abate-or-other-administrative-waiver" },
      { label: "IRS Data Book (FY2025) — Publication 55B", url: "https://www.irs.gov/pub/irs-pdf/p55b.pdf" },
    ],
    defaultPreset: {
      totalDebt: 42000,
      yearsBehind: 0,
      monthlyIncome: 6500,
      monthlyAllowableExpenses: 5800,
      assetEquity: 8000,
      isJointSpousal: false,
      cleanPriorThreeYears: false,
    },
  },

  // ---- Pillar 2: Professional Services — Estate Planning ----
  // Grounded in IRS Rev. Proc. 2025-32 (2026 federal $15M exemption, permanent under OBBBA),
  // state DOR pages for the 12 estate-tax states + 5 inheritance-tax states, ABA fee surveys
  // for attorney costs, and Uniform Law Commission for UPC/UPAA adoption.
  // Engine: src/lib/estate-planning-hub.ts. Island: EstatePlanningHubCalculator.
  {
    id: "estate-planning",
    islandId: "estate-planning",
    label: "Estate Planning",
    navOrder: 10,
    metaTitle: "Estate Planning Calculator: What Do You Actually Need?",
    metaDescription:
      "Free estate planning calculator. Answer 6 questions to see whether a simple will, living trust, or full estate plan fits your situation.",
    targetKeyword: "estate planning calculator",
    h1: "Estate Planning Calculator: What Do You Actually Need?",
    introText:
      "An estate planning calculator uses your family and asset situation to identify the specific documents you need, from a simple will to a full estate plan with irrevocable trusts. The calculator above gives you a recommendation in seconds based on six inputs: state, net worth, marital status, kids, cross-state property, and any special-needs dependents.\n\nFor a married couple with kids and $850,000 in net worth living in California, it recommends a will with guardianship nomination, durable powers of attorney, and healthcare directives. The attorney cost is $750 to $2,500, compared with $199 to $299 through online services like Trust & Will or LegalZoom.\n\nFor the full document checklist, help with the DIY-vs-attorney decision, and the right order to tackle everything, see our [first-time estate planning guide](/guides/first-time-estate-planning/).",
    howItWorks:
      "Estate planning breaks down into five tiers, and the right tier depends on the ratio of your family complexity to your net worth. The calculator above evaluates six inputs and routes you to one of them, each with a specific document list and a cost band.\n\nTier 1 is a simple will for a single person with no children and no cross-state property. Even someone young, healthy, and unmarried benefits from at least the healthcare directive and power of attorney, as our [first-time estate planning guide](/guides/first-time-estate-planning/) explains. A last will and testament, [durable power of attorney](/compare/power-of-attorney-vs-guardianship/), and advance healthcare directive cover the essentials. Attorney cost is $300 to $800; FreeWill offers all three at $0 (monetized via nonprofit partnerships) and Trust & Will's individual will is $199. Skip the will and your estate passes under your state's intestacy laws instead of your own wishes; the probate court then decides who administers it. See what actually happens if you die without any estate plan at all in our review of the [best estate planning software](/roundup/best-estate-planning-software/). See the [probate calculator](/probate/) for what that costs and how long it takes. Tier 2 is a moderate will for a single parent or a married couple without kids — it adds guardian nomination or spousal executor structure. Attorney $500 to $1,500; LegalZoom Basic $129 individual / $229 couple; Trust & Will $199 to $299. Tier 3 is a complex will for a married couple with kids: guardian nomination, executor, testamentary trust for the children until age 25 or 30, and a mandatory beneficiary designation review because 401(k), IRA, and life insurance designations override the will. Attorney $750 to $2,500; Trust & Will couple $299.\n\nTier 4 is a revocable living trust, needed when you own real estate or business interests in more than one state or when you have a special-needs dependent. A living trust holds title to real estate in every state and avoids ancillary probate — a separate probate proceeding in each state — that would otherwise duplicate cost and delay; see [living trust vs. probate](/compare/probate-vs-trust/) for the full cost and timeline comparison. If a special-needs dependent is involved, a Third-Party Special Needs Trust preserves the dependent's eligibility for means-tested benefits like SSI and Medicaid while providing supplemental resources. Attorney $1,500 to $5,000 for a straightforward revocable living trust; $3,500 to $7,500 when a Special Needs Trust is added. Trust & Will's trust product is $499 individual / $599 couple for simple facts. See the [living trust cost calculator](/estate-planning/living-trust-cost-calculator/) for the full funding checklist and cost breakdown.\n\nTier 5 is a full estate plan for households above the federal or state estate tax exemption. It combines a revocable living trust with irrevocable structures — an ILIT for life insurance ($2,500–$4,000), a dynasty trust for generational transfers ($5,000–$10,000+), a Medicaid Asset Protection Trust ($3,000–$6,000), or a gifting trust to remove appreciating assets from the taxable estate. Attorney cost typically $5,000 to $15,000+; DIY tools are not appropriate at this net-worth tier.\n\nThe 2026 federal estate tax exemption is $15,000,000 per individual — permanent and indexed under the One Big Beautiful Bill Act (P.L. 119-21, July 2025), which amended IRC §2010(c)(3). Married couples can shield up to $30 million via portability by filing Form 706 at the first spouse's death, and the GST tax exemption mirrors at $15 million. The federal rate on the excess is a flat 40%. Twelve states plus DC impose their own estate tax with much lower thresholds — Oregon starts at $1 million, Massachusetts at $2 million, Washington at $3 million (with a rate reset from 35% to 20% effective July 1, 2026). Five states also impose an inheritance tax that hits beneficiaries directly regardless of estate size: Kentucky, Maryland, Nebraska, New Jersey, and Pennsylvania. Before you meet with an attorney or open an online service, run your household through the [net worth calculator](/net-worth/) — the plan tier hinges on that number and on the beneficiary designations feeding your [401(k) calculator](/retirement/401k-calculator/), because retirement-account beneficiaries override anything a will says. For your household's specific federal and state exposure, run the [estate tax calculator](/estate-planning/estate-tax-calculator/) directly.",
    faqs: [
      {
        question: "What is an estate planning calculator?",
        answer:
          "An estate planning calculator maps your family situation and net worth to the specific documents you need — from a simple will up through a full estate plan with irrevocable trusts. The calculator above evaluates six inputs (state, net worth, marital status, kids, cross-state property, special-needs dependents) and returns a plan tier with an attorney cost band, an online cost band, and the exact document list that tier includes.",
      },
      {
        question: "How much does estate planning cost?",
        answer:
          "Attorney estate planning costs run from $300 for a simple will (single, no kids) up to $15,000+ for a full estate plan with irrevocable trusts (net worth above the $15M federal exemption). Middle-of-the-road: $750–$2,500 for a married-with-kids will package, $1,500–$5,000 for a revocable living trust, $2,500–$4,000 for an ILIT. Online services are meaningfully cheaper: FreeWill is $0, Trust & Will is $199–$599, LegalZoom is $129–$299, and Nolo Quicken WillMaker is $99–$209 — they cover the simple-to-moderate tiers well but not the full-estate-plan tier.",
      },
      {
        question: "Do I need a living trust or is a will enough?",
        answer:
          "A will is enough for most households — a will is faster to draft, cheaper, and easier to update than a trust. You need a revocable living trust when at least one of three facts is true: you own real estate in more than one state (a trust avoids ancillary probate), you have a special-needs dependent (paired with a Third-Party Special Needs Trust to preserve SSI/Medicaid eligibility), or you want to avoid probate entirely for privacy or speed reasons. Below the estate tax exemption, a trust is a probate-avoidance tool, not a tax-avoidance tool.",
      },
      {
        question: "What is the 2026 federal estate tax exemption?",
        answer:
          "The 2026 federal estate tax exemption is $15,000,000 per individual, made permanent and indexed to inflation by the One Big Beautiful Bill Act (P.L. 119-21, signed July 2025), which amended IRC §2010(c)(3). The rate on the excess is a flat 40%. Married couples can shield up to $30 million by combining exemptions via portability (Form 706 election at the first spouse's death). The GST tax exemption mirrors at $15 million, and the annual gift tax exclusion for 2026 is $19,000 per donee. That $15,000,000 exemption applies only to a US citizen or resident — a nonresident alien gets a $60,000 exemption instead, covered in our guide to [US estate tax for non-citizens](/estate-planning/us-estate-tax-for-non-citizens/).",
      },
      {
        question: "Which states have their own estate tax in 2026?",
        answer:
          "Twelve states plus DC impose an estate tax in 2026, with exemptions much lower than the federal $15M: Oregon ($1M — the lowest), Massachusetts ($2M), Rhode Island ($1.84M, indexed), Washington ($3M with a rate reset from 35% to 20% effective 7/1/2026), Minnesota ($3M), Illinois ($4M), DC ($4.99M), Maryland ($5M — also has inheritance tax), Vermont ($5M), Hawaii ($5.49M), Maine ($7M), New York ($7.35M with a 105% cliff), and Connecticut ($15M, tied to federal). Five additional states impose an inheritance tax on beneficiaries: Kentucky, Maryland, Nebraska, New Jersey, and Pennsylvania.",
      },
      {
        question: "Can I do estate planning online?",
        answer:
          "Yes, for simple-to-moderate cases. Trust & Will ($199 individual will / $299 couple / $499–$599 trust) is the market leader, LegalZoom Basic Will is $129, and FreeWill is $0 through nonprofit partnerships. These services handle straightforward wills, POAs, and healthcare directives well. Online tools are not appropriate for revocable living trusts with real estate in multiple states, Special Needs Trusts, or any full estate plan above the estate tax exemption — those require attorney-drafted documents and, in most states, execution formalities that online tools cannot supervise.",
      },
      {
        question: "When should I update my estate plan?",
        answer:
          "Update your will, trust, and beneficiary designations after any major life change: marriage, divorce, a new child, a move to a new state, the death of a named executor or guardian, or a significant change in your net worth. Beneficiary designations on your 401(k), IRA, and life insurance override your will, so review those separately any time your life changes; a stale form can undo even a freshly updated will.",
      },
      {
        question: "Does estate planning work the same way in every state?",
        answer:
          "No, state law controls how a will must be signed and witnessed to be valid, small-estate and probate thresholds, and (for 12 states plus DC) whether an additional state estate or inheritance tax applies. Because the exact requirements differ by state, confirm your state's specific rules with a local attorney or your state courts' self-help resources before you sign anything.",
      },
      {
        question: "At what age should you start estate planning, and what is considered estate planning?",
        answer:
          "Estate planning is any legal and financial step that controls what happens to your money, property, and medical care if you become incapacitated or die. For most households that means four documents: a will, a power of attorney, a healthcare directive, and a review of your beneficiary designations, plus a trust for some situations. Start once any one of these applies to you: a spouse or partner, a minor child, real estate you own, or savings you'd want distributed on your own terms. For most people that point lands in their 20s or 30s, and definitely by the time they buy a first home or have a child. Waiting past that point doesn't remove the need. It just means the same documents get drafted later, often after life has already gotten more complicated to plan around.",
      },
      {
        question: "What are common mistakes to avoid in estate planning?",
        answer:
          "The single most common estate planning mistake is signing a revocable living trust and never actually retitling assets into it, which leaves the trust empty and forces probate anyway despite the money already spent. See our [living trust cost calculator](/estate-planning/living-trust-cost-calculator/) for the funding checklist that catches this specifically. A second common mistake is naming no guardian for minor children, which hands that decision to a court instead of the parents. Both mistakes are easy to avoid once you know to check for them, since neither requires redoing the plan itself, just finishing the last step.",
      },
    ],
    sources: [
      { label: "IRS Rev. Proc. 2025-32 — 2026 inflation adjustments (OBBBA)", url: "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf" },
      { label: "IRS — Estate Tax", url: "https://www.irs.gov/businesses/small-businesses-self-employed/estate-tax" },
      { label: "IRS — 2026 inflation adjustments (One Big Beautiful Bill Act)", url: "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill" },
      { label: "IRS — Estate Tax Portability (Form 706)", url: "https://www.irs.gov/businesses/small-businesses-self-employed/frequently-asked-questions-on-estate-taxes" },
      { label: "ABA — Real Property, Trust and Estate Law Section", url: "https://www.americanbar.org/groups/real_property_trust_estate/" },
      { label: "Uniform Law Commission — Uniform Probate Code", url: "https://www.uniformlaws.org/" },
    ],
    defaultPreset: {
      married: true,
      kids: true,
      multipleStates: false,
      netWorth: 850000,
      state: "california",
      specialNeedsDependent: false,
    },
  },

  // ---- Pillar 3: Professional Services — Probate ----
  // Grounded in state probate codes (Cal. Prob. Code §10810 statutory fee schedule,
  // Fla. Stat. §733.6171, Iowa Code §633.197, Mo. Rev. Stat. §473.153, NY SCPA §2307,
  // plus reasonable-fee jurisdictions), Uniform Probate Code adoption, and state
  // small-estate thresholds. Engine: src/lib/probate-hub.ts.
  {
    id: "probate",
    islandId: "probate",
    updated: "2026-11-04",
    label: "Probate",
    navOrder: 11,
    metaTitle: "Probate Calculator: What Will It Cost and How Long?",
    metaDescription:
      "Free probate calculator. Enter state and estate value to see total cost, timeline, small-estate options, and how much a living trust would have saved.",
    targetKeyword: "probate calculator",
    h1: "Probate Calculator: Cost, Timeline, and What a Trust Would've Saved",
    introText:
      "A probate calculator estimates how much it will cost (and how long it will take) to probate an estate in your state. That includes attorney fees (statutory in 9 states and reasonable-fee in ~41), executor commission, court filing fees, and any ancillary probate required for out-of-state real property.\n\nWhere an actual state fee schedule exists, the calculator above applies it. California follows Cal. Prob. Code §10810, with 4%/3%/2%/1%/0.5% tiers. Florida follows Fla. Stat. §733.6171, with a $1,500 base plus tiered percentages. Another 7 states have their own statutes.\n\nFor a moderate California estate valued at $750,000, the total probate cost runs about $36,000 to $42,000 over 15 to 30 months. By comparison, a revocable living trust that would have avoided probate entirely costs $2,025 to $6,750.",
    howItWorks:
      "Probate cost has four components. First, attorney fees — California, Florida, Iowa, Missouri, Montana, New York (executor only), Wyoming, Arkansas, Oklahoma, and New Jersey (executor only) set statutory schedules; every other state uses a reasonable-fee model at roughly 2-4% of gross estate. Second, executor commission — in California and Iowa, both the attorney and executor get the same statutory percentage, roughly doubling the bill. Third, court filing fees + publication + certified copies, typically $400-$1,500 uncontested, $900-$4,500 contested. Fourth, ancillary probate — a separate probate opened in each additional state where the decedent owned titled real property, running $2,000-$8,000 per additional state.\n\nTimelines vary sharply by state. Texas independent administration under Estates Code §401.001 closes in 3-6 months. Uniform Probate Code informal states (Utah, Colorado, Arizona, Minnesota, Idaho) close in 4-8 months. California takes 12-24 months because Prob. Code §9100's 4-month creditor claim period plus urban court backlogs push things out. New York Surrogate's Court runs 12-24 months for anything beyond voluntary administration (SCPA Article 13, available for personal property under $50,000). Contested probate — will contests, creditor litigation — runs 2-5 years everywhere.\n\nEvery state has a small-estate procedure that lets estates under a threshold skip full probate: California $208,850 (indexed 2025), Texas $75,000 excluding homestead, New York $50,000 personal property (SCPA Article 13), Florida $75,000 or death 2+ years old (summary administration), Wyoming $200,000. The calculator above flags when your estate qualifies. Below the threshold, fees drop to under $1,000 and timeline shortens to weeks.\n\nThe biggest single lever to reduce probate cost is a revocable living trust set up during life. Because trust assets don't pass through probate, the entire attorney-executor-court stack disappears. The [living trust cost calculator](/estate-planning/living-trust-cost-calculator/) shows attorney fees of $1,500-$5,000 for a revocable trust in most states, $5,000-$10,000+ in California and other HNW metros. For any California estate over about $200,000 gross, the trust math wins decisively — a lesson probate teaches families the expensive way.",
    faqs: [
      {
        question: "What is a probate calculator?",
        answer:
          "A probate calculator estimates the total cost and timeline of probating an estate in your state. Inputs: state, gross estate value, complexity (uncontested vs contested), and number of additional states where real property is located (which triggers ancillary probate). The calculator above applies actual state fee schedules — California's Cal. Prob. Code §10810, Florida's Fla. Stat. §733.6171, and 7 other statutory states — and market-typical percentages for the ~41 reasonable-fee states.",
      },
      {
        question: "How much does probate cost?",
        answer:
          "Probate cost runs 3-8% of gross estate in most states for uncontested cases, or roughly $10,000-$60,000 for typical estates. In statutory-fee states like California, both the attorney and executor get the same percentage schedule (Cal. Prob. Code §10810), so total statutory fees roughly double: a $500,000 California estate faces about $26,000 in combined attorney + executor fees. Reasonable-fee states like Texas and Colorado run 2-4% of gross estate. Contested cases hit $50,000+ almost everywhere. Ancillary probate for real property in additional states adds $2,000-$8,000 per state.",
      },
      {
        question: "How long does probate take?",
        answer:
          "Uncontested probate takes 6-12 months in most states, 9-18 months with real estate, and 12-24 months in California and New York. Texas independent administration closes fastest (3-6 months). Uniform Probate Code informal states (Utah, Colorado, Arizona, Minnesota, Idaho) close in 4-8 months. California is slow because Prob. Code §9100 sets a 4-month creditor claim period plus urban courts run backlogs. Contested probate — will contests or creditor litigation — takes 2-5 years everywhere. Small-estate procedures bypass full probate and close in weeks.",
      },
      {
        question: "Which states have statutory probate fees?",
        answer:
          "Nine states set statutory attorney or executor fee schedules: California (Cal. Prob. Code §10810), Florida (Fla. Stat. §733.6171 attorney + §733.617 PR), Iowa (Iowa Code §633.197/198), Missouri (§473.153), Montana (§72-3-631), New York (SCPA §2307 executor only), Wyoming (§2-7-803), Arkansas (§28-48-108), Oklahoma (tit. 58 §527), and New Jersey (§3B:18-14, executor only). The other ~41 states use a 'reasonable fee' standard subject to court approval on contested cases and market-typical practice on uncontested cases (2-4% of gross estate typical).",
      },
      {
        question: "How can I avoid probate?",
        answer:
          "The most reliable way is a revocable living trust set up during life. Assets titled to the trust pass to beneficiaries at death without going through probate court. Other probate-avoidance tools: transfer-on-death deeds for real estate (available in ~30 states); pay-on-death designations on bank accounts; joint tenancy with rights of survivorship on real estate and vehicles; beneficiary designations on 401(k), IRA, and life insurance (these override wills and trusts). A living trust is the most comprehensive because it covers assets these individual tools miss. See the [living trust cost calculator](/estate-planning/living-trust-cost-calculator/) for setup costs by state.",
      },
      {
        question: "What is ancillary probate?",
        answer:
          "Ancillary probate is a separate probate proceeding opened in each state (other than the decedent's domicile) where the decedent owned titled real property — real estate, mineral interests, sometimes vehicles/boats. The domicile-state probate must be opened first; the ancillary state then admits the domicile-state letters testamentary. Cost typically $2,000-$8,000 per additional state, plus 6-12 months of additional timeline. A revocable living trust that holds all real property avoids ancillary probate entirely because the trust doesn't die when the grantor does.",
      },
      {
        question: "How much does probate cost in Michigan, Missouri, Connecticut, South Dakota, or Virginia?",
        answer:
          "It varies widely because these five states don't all use the same fee model. Missouri sets a statutory attorney/executor percentage schedule (Mo. Rev. Stat. §473.153). Michigan and South Dakota use 'reasonable compensation' standards — Michigan with no percentage guideline at all, South Dakota with a non-binding one. Connecticut's statutory fee is actually a probate COURT fee (not an attorney or executor commission), capped at $40,000. Virginia has no attorney/executor fee statute but does levy a separate probate tax on the estate. See the [probate fee calculator](/probate/fee-calculator/) for the worked numbers and statute citations for each of these five states.",
      },
    ],
    sources: [
      { label: "Cal. Prob. Code §10810 — attorney statutory schedule", url: "https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=10810&lawCode=PROB" },
      { label: "Fla. Stat. §733.6171 — attorney presumed reasonable", url: "https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0700-0799/0733/Sections/0733.6171.html" },
      { label: "Iowa Code §633.197 — executor commission", url: "https://www.legis.iowa.gov/docs/code/633.197.pdf" },
      { label: "Mo. Rev. Stat. §473.153 — statutory fee", url: "https://revisor.mo.gov/main/OneSection.aspx?section=473.153" },
      { label: "NY SCPA §2307 — executor commissions", url: "https://www.nysenate.gov/legislation/laws/SCP/2307" },
      { label: "Uniform Law Commission — Uniform Probate Code", url: "https://www.uniformlaws.org/" },
      { label: "American College of Trust and Estate Counsel (ACTEC)", url: "https://www.actec.org/" },
    ],
    defaultPreset: {
      state: "california",
      estateValue: 750_000,
      complexity: "moderate",
      ancillaryStates: 0,
    },
  },

  // ---- Pillar 4: Professional Services — Elder Care ----
  // Grounded in 2026 CMS Medicaid figures (CIB 12/9/2025 — CSRA, MMMNA, home equity, income cap),
  // POMS SI 01120.199-.204 (Special Needs Trust rules under 42 U.S.C. §1396p(d)(4)), and the
  // CareScout 2025 Cost of Care Survey. OBBBA (P.L. 119-21) caps home equity at $1M eff. 1/1/2028.
  {
    id: "elder-care",
    islandId: "elder-care",
    label: "Elder Care",
    navOrder: 12,
    metaTitle: "Elder Care Planning Calculator: Medicaid + LTC Strategy",
    metaDescription:
      "Free elder care planning calculator. Assess Medicaid spend-down exposure, 5-year lookback deadlines, MAPT costs, and long-term care coverage gaps.",
    targetKeyword: "elder care planning calculator",
    h1: "Elder Care Planning Calculator: Protect Assets, Plan for LTC",
    introText:
      "An elder care planning calculator uses your age, assets, income, and long-term care outlook to identify the specific planning steps that can protect assets from the median nursing home cost of $115,000 per year while preserving Medicaid eligibility.\n\nThe calculator above uses the 2026 federal figures: a Community Spouse Resource Allowance of $32,532-$162,660, an MMMNA minimum of $2,644, an institutional income cap of $2,982/month, and the 60-month lookback under 42 U.S.C. §1396p(c).\n\nFor a married couple, both age 62, with $550,000 in countable assets and possible LTC needs within 5 years, the recommendation is to fund a Medicaid Asset Protection Trust now, attorney-drafted for $3,000-$6,000. Every month of delay compresses the lookback window and shifts assets from protected to countable.",
    howItWorks:
      "Elder care planning is the legal and financial preparation that protects an aging person's money, health decisions, and care options as their needs increase. Elder care itself is the broader term for the medical and daily-living support an older adult receives, anywhere from an in-home aide to a nursing home stay.\n\nElder care planning turns on three deadlines and one core rule. The core rule: Medicaid pays for long-term nursing home care once you qualify, but qualification requires countable assets under $2,000 (single) and CSRA-adjusted amounts for a community spouse. Medicare does NOT cover long-term custodial care — only up to 100 days of skilled nursing after a 3-day hospital stay (2026 days 21-100 = $217/day patient share). Private pay at the national median is $115,000/year for a semi-private nursing home room, or $129,575/year for a private room (CareScout 2025 Cost of Care Survey).\n\nDeadline 1: the 5-year Medicaid lookback. Transfers within 60 months of a Medicaid application trigger a penalty period equal to the transferred amount divided by the state's monthly divisor (California $14,440/month, Texas $7,900, Florida $10,645). Funding a Medicaid Asset Protection Trust (MAPT) — an irrevocable trust — 5+ years before application fully shields the assets; funding within 5 years creates partial exposure. This is why elder care planning starts in the mid-50s to early 60s: the earlier the trust is funded, the more assets it protects.\n\nDeadline 2: Community Spouse Resource Allowance (CSRA). If your spouse enters a nursing home while you remain in the community, federal law under 42 U.S.C. §1924(f) protects between $32,532 and $162,660 of assets for you (2026 figures per CMS CIB 12/9/2025). Above that, assets must be spent down or converted to exempt (home improvements, prepaid burial trust, spousal transfers). Attorney-guided spend-down converts countable to exempt at 1:1 ratios rather than the 50% you'd lose to private pay.\n\nDeadline 3: the 100-day Medicare skilled nursing window. After discharge from a hospital, Medicare covers days 1-20 fully and days 21-100 with a $217/day copay in 2026. Day 101 forward is 100% out-of-pocket until Medicaid qualification. Long-term care insurance ($2,200-$3,750/year for a 55-year-old single, $7,137-$12,250 at 65 per AALTCI 2025) fills this gap.\n\nGovernment programs beyond Medicaid also matter, and most elder-care planning conversations skip them. VA Aid & Attendance is an enhanced monthly payment added on top of the [VA Veterans Pension](https://www.va.gov/pension/aid-attendance-housebound/) for wartime veterans (and surviving spouses) who need help with daily activities like bathing and dressing, are substantially bedridden, or are in a nursing home — it requires an underlying pension award, which itself has net-worth and income limits set annually by the VA. Because the VA excludes unreimbursed recurring medical and care expenses (including assisted living and in-home care costs) when counting income for the pension, many veterans who look over-income on paper still qualify once those costs are deducted. PACE — the [Program of All-Inclusive Care for the Elderly](https://www.medicaid.gov/medicaid/long-term-services-supports/program-of-all-inclusive-care-for-elderly) — is a joint Medicare/Medicaid program for people 55 or older who need a nursing-home level of care but can still live safely in the community; an interdisciplinary team delivers medical care, adult day care, transportation, meals, and therapy through a local PACE center, financed by a capped monthly payment rather than fee-for-service billing. PACE primarily serves people dually eligible for Medicare and Medicaid, though Medicaid-only enrollees are also eligible where a local PACE program operates. Both programs interact with Medicaid planning rather than replace it: VA pension income generally still counts toward a state's Medicaid income limit, so a veteran pursuing both benefits should model the combined effect (ideally with an elder-law attorney) rather than assume they stack cleanly; PACE, by keeping someone at home under a Medicaid-funded plan of care, can reduce or delay the need for institutional Medicaid altogether, which changes the urgency and sizing of any MAPT or spend-down strategy.\n\nOne 2026 change worth flagging: California re-added a Medicaid asset test on January 1, 2026 after 2 years without one. Community Medi-Cal now applies a $130,000 individual / $195,000 couple asset limit — much higher than the federal $2,000, but a real cap that CA residents need to plan around. Every state's specific figures live in the [Medicaid spend-down calculator](/elder-care/medicaid-spend-down-calculator/). For long-term care cost projections, see the [long-term care cost calculator](/elder-care/long-term-care-cost-calculator/), and for special-needs family members the [special-needs trust calculator](/elder-care/special-needs-trust-calculator/). Working through the practical, non-Medicaid steps first — the care assessment, the legal documents, the family conversation? Our [elder care planning checklist](/guides/elder-care-planning-checklist/) walks through those six steps in order.",
    faqs: [
      {
        question: "What is an elder care planning calculator?",
        answer:
          "An elder care planning calculator assesses your Medicaid spend-down exposure, 5-year lookback deadline, and long-term care coverage gap. It applies the 2026 federal Medicaid figures — Community Spouse Resource Allowance $32,532-$162,660, MMMNA minimum $2,644, institutional income cap $2,982/month — and returns a plan tways with cost bands: Medicaid Asset Protection Trust $3,000-$6,000, third-party Special Needs Trust $2,500-$5,000, LTC insurance premiums by age.",
      },
      {
        question: "What is the Medicaid 5-year lookback?",
        answer:
          "Under 42 U.S.C. §1396p(c), Medicaid reviews all asset transfers made within 60 months before your application. Uncompensated transfers (including gifts to family, funding an irrevocable trust) trigger a penalty period equal to the transferred amount divided by the state's monthly divisor (California $14,440/month in 2026, Texas $7,900, Florida $10,645). A $200,000 transfer in California creates a ~14-month ineligibility period. Fund a MAPT more than 5 years before application and the lookback fully closes.",
      },
      {
        question: "What is CSRA (Community Spouse Resource Allowance)?",
        answer:
          "When one spouse enters a nursing home while the other remains in the community, federal spousal-impoverishment rules under 42 U.S.C. §1924 protect assets for the community spouse. The 2026 CSRA range is $32,532 minimum to $162,660 maximum (CMS CIB 12/9/2025). The community spouse can keep half the couple's countable assets up to the maximum, plus a minimum $2,644/month income allowance (MMMNA). Assets above the CSRA must be spent down before the institutional spouse qualifies for Medicaid.",
      },
      {
        question: "Does Medicare cover long-term care?",
        answer:
          "No — Medicare does NOT cover long-term custodial care. Medicare covers up to 100 days of skilled nursing after a qualifying 3-day inpatient hospital stay: days 1-20 fully covered, days 21-100 with a $217/day patient coinsurance in 2026, day 101+ is 100% patient responsibility until Medicaid qualifies or private funds run out. Private-pay nursing home costs are $114,975/year semi-private (national median, CareScout 2025). This is why long-term care insurance, MAPT planning, or spend-down strategy matters.",
      },
      {
        question: "What is a Medicaid Asset Protection Trust?",
        answer:
          "A Medicaid Asset Protection Trust (MAPT) is an irrevocable trust designed to remove assets from your countable Medicaid pool while allowing you to receive limited benefits (typically income, sometimes limited access). Attorney-drafted: $3,000-$6,000. Because it's irrevocable, transfers into a MAPT trigger the 5-year lookback under 42 U.S.C. §1396p(c) — fund it 5+ years before Medicaid application and it fully shields the assets. Fund it within 5 years and you face a penalty period. This is why MAPT planning starts in the mid-50s to early 60s.",
      },
      {
        question: "How much does long-term care cost?",
        answer:
          "National median costs from the CareScout 2025 Cost of Care Survey: home health aide $34/hour ($77,792/year full-time), adult day care $95/day, assisted living $6,200/month ($74,400/year), nursing home semi-private $315/day ($114,975/year), private $355/day ($129,575/year). State variation is dramatic: Alaska tops $330,000/year for nursing home care, while Texas is $65,700/year. See the [long-term care cost calculator](/elder-care/long-term-care-cost-calculator/) for your specific state and care type.",
      },
      {
        question: "What is VA Aid & Attendance and who qualifies?",
        answer:
          "VA Aid & Attendance is an increased monthly benefit added on top of the VA Veterans Pension (or Survivors Pension) for wartime veterans and surviving spouses who need help with daily activities, are substantially bedridden, or reside in a nursing home. It isn't a standalone benefit — you must first qualify for the underlying pension, which has its own net-worth and income limits set annually by the VA. Unreimbursed recurring care costs (assisted living, in-home aides) are deducted from countable income for the pension test, which is why many veterans who look over-income on paper still qualify. Current rates and the net-worth limit are published on va.gov and change every December; apply with VA Form 21-2680.",
      },
      {
        question: "What is PACE and how does it relate to Medicaid?",
        answer:
          "PACE (Program of All-Inclusive Care for the Elderly) is a joint Medicare/Medicaid program for people 55 or older who need a nursing-home level of care but can still live safely in the community. A PACE team provides medical care, adult day care, meals, therapy, and transportation, financed through a capped monthly payment instead of fee-for-service billing. It primarily serves people dually eligible for Medicare and Medicaid, though Medicaid-only enrollees can also qualify. PACE doesn't replace Medicaid planning — by keeping someone at home under a Medicaid-funded care plan, it can reduce or delay the need for institutional Medicaid, which changes how urgently a MAPT or spend-down strategy needs to be in place. Availability is local; not every county has a PACE program.",
      },
    ],
    sources: [
      { label: "CMS CMCS Informational Bulletin — 2026 SSI + Spousal Impoverishment Standards", url: "https://www.medicaid.gov/federal-policy-guidance/downloads/cib12092025.pdf" },
      { label: "42 U.S.C. §1396p — Medicaid transfers, home equity, estate recovery", url: "https://uscode.house.gov/view.xhtml?req=granuleid:USC-prelim-title42-section1396p" },
      { label: "42 U.S.C. §1924 — Spousal impoverishment (CSRA, MMMNA)", url: "https://www.law.cornell.edu/uscode/text/42/1396r-5" },
      { label: "CareScout 2025 Cost of Care Survey", url: "https://www.carescout.com/cost-of-care" },
      { label: "SSA POMS SI 01120.203 — Trusts (SNT rules)", url: "https://secure.ssa.gov/poms.nsf/lnx/0501120203" },
      { label: "Medicaid.gov — Home & Community Based Services (HCBS)", url: "https://www.medicaid.gov/medicaid/home-community-based-services/index.html" },
      { label: "Medicare.gov — Skilled Nursing Facility Care", url: "https://www.medicare.gov/coverage/skilled-nursing-facility-care" },
      { label: "VA.gov — Aid and Attendance benefits and Housebound allowance", url: "https://www.va.gov/pension/aid-attendance-housebound/" },
      { label: "Medicaid.gov — Program of All-Inclusive Care for the Elderly (PACE)", url: "https://www.medicaid.gov/medicaid/long-term-services-supports/program-of-all-inclusive-care-for-elderly" },
    ],
    defaultPreset: {
      age: 62,
      countableAssets: 550_000,
      monthlyIncome: 4_200,
      maritalStatus: "married-both-well",
      careRisk: "within-5-years",
      specialNeedsDependent: false,
    },
  },

  {
    id: "trump-account",
    updated: "2026-10-14",
    islandId: "trump-account",
    label: "Trump Account",
    navOrder: 13,
    metaTitle: "Trump Account Calculator: $1,000 Value at 18",
    metaDescription:
      "See what a Trump Account investment could be worth at 18 — also called a Trump savings or baby account. Project the $1,000 federal seed plus your contributions.",
    targetKeyword: "trump account calculator",
    h1: "Trump Account Calculator",
    introText:
      "A Trump Account calculator shows how the new $1,000 federal seed, along with the contributions you make each year, could grow by the time your child turns 18. Enter your child's age, the seed amount, and the annual contributions from your family and any employer in the calculator above to see the projected value.\n\nFor example, a newborn's $1,000 seed, plus $200 a month at a 7% annual return, grows to about $89,657 by age 18: $44,200 put in and $45,457 in tax-deferred growth.",
    howItWorks:
      "The calculator above starts with the seed deposit, adds your yearly contributions in monthly steps, and compounds the balance at the return you choose until the child turns 18. Trump Accounts launched on July 4, 2026: the federal government seeds $1,000 for each U.S.-citizen child born between 2025 and 2028, and the money must be invested in a low-cost fund that tracks the S&P 500 or a similar U.S.-stock index. Growth is tax-deferred, and withdrawals are generally blocked until January 1 of the year the child turns 18 — after which the account is taxed like a traditional IRA.\n\nContributions are capped. Families, relatives, and friends can add up to $5,000 per year combined, and an employer can chip in up to $2,500 — but that employer money counts toward the same $5,000 cap, not on top of it. The $1,000 federal seed does not count against the cap. Going over the cap has a real consequence beyond the calculator: contributing beyond the cap can trigger IRS correction requirements. The calculator mirrors that boundary by trimming anything you enter above the limits and showing a warning, so your projection reflects what the law actually allows.\n\nTime does the heavy lifting. The $1,000 seed alone, left untouched at a 7% return, grows to about $3,513 by age 18. Add $200 a month and the balance reaches roughly $89,657. Max out the $5,000 yearly limit from birth and it grows to about $182,980 — of which about half is growth you never contributed. This calculator only projects out to age 18, since that's when the account unlocks. For a longer horizon, like what $1,000 could grow into over 20 years, use the [compound interest calculator](/investing/compound-interest-calculator/) instead. To compare that path against other accounts, see [Trump Account vs 529](/compare/trump-account-vs-529/), [Trump Account vs a custodial account](/compare/trump-account-vs-custodial-account/), [Trump Account vs a savings account](/compare/trump-account-vs-savings-account/), [Trump Account vs a brokerage account](/compare/trump-account-vs-brokerage-account/), [Trump Account vs a Roth IRA](/compare/trump-account-vs-roth-ira/), and [Trump Account vs baby bonds](/compare/trump-account-vs-baby-bonds/), or read [what a Trump Account is and how to open one](/guides/trump-accounts/). For step-by-step setup see [how to open a Trump Account](/guides/how-to-open-a-trump-account/), the full [contribution rules](/guides/trump-account-rules/), and [what the account is invested in](/guides/what-are-trump-accounts-invested-in/). To pressure-test whether it's the right home for your money, see [are Trump Accounts worth it](/guides/trump-account-worth-it/). For a general projection with different assumptions, the [investment calculator](/investing/) uses the same compounding math.",
    faqs: [
      { question: "How does this Trump Account calculator work?", answer: "The Trump Account calculator takes your child's age, the $1,000 federal seed, and your yearly family and employer contributions, then compounds the balance monthly at the return you choose until age 18. It enforces the $5,000 yearly contribution cap (including the $2,500 employer limit) so the projection matches the real rules. The result is an estimate — actual index returns vary year to year, and the projection does not model any account fees. Our [Trump Account worth-it guide](/guides/trump-account-worth-it/) covers what, if anything, the account costs." },
      { question: "How much will a Trump Account be worth at 18?", answer: "It depends on contributions and returns. The $1,000 seed alone at a 7% average return grows to about $3,513 by age 18. Adding $200 a month brings it to roughly $89,657, and contributing the full $5,000 per year from birth reaches about $182,980. Use the calculator above to model your own numbers. Because the account is invested in a stock index, the balance can also fall in a bad year rather than just grow more slowly. See our [Trump Account vs brokerage account](/compare/trump-account-vs-brokerage-account/) comparison for how large a real downturn has gotten." },
      { question: "Who gets the $1,000 Trump Account seed?", answer: "The federal government deposits $1,000 for each U.S.-citizen child born between January 1, 2025 and December 31, 2028 who has a Social Security number. Children outside that birth window can still have a Trump Account opened and funded, but they do not receive the $1,000 seed. Set the seed to $0 in the calculator if your child isn't eligible." },
      { question: "How much can you contribute to a Trump Account each year?", answer: "Up to $5,000 per year combined from family, relatives, and friends. An employer can contribute up to $2,500, but that amount counts toward the same $5,000 cap rather than adding to it. The $1,000 federal seed is separate and does not count against the limit. The cap is indexed to inflation after 2027, so our [Trump savings account guide](/guides/trump-savings-account/) is where to check the current-year number before assuming last year's cap still applies." },
      { question: "Is Trump Account growth taxed?", answer: "Growth inside a Trump Account is tax-deferred — you owe no tax on gains while the money stays invested. Contributions are made with after-tax dollars and are not deductible. Once the child turns 18, the account is treated like a traditional IRA, so withdrawals are generally taxed as income. Compare the tax treatment in our [Trump Account vs 529](/compare/trump-account-vs-529/) guide." },
      { question: "Who manages a Trump Account before the child turns 18?", answer: "A parent or legal guardian opens the account and manages it on the child's behalf until then; the money legally belongs to the child, not the parent. At 18, the child gains full control and the account starts working like a traditional IRA. A parent's immigration status does not affect a child's eligibility; see the full [eligibility rules](/guides/trump-account-eligibility/) for details." },
      { question: "Is TrumpAccounts.gov legit, or is it a scam?", answer: "TrumpAccounts.gov is the real, official U.S. Treasury site for opening a Trump Account, live since the program's July 4, 2026 launch. Copycat sites, phishing texts, and fake \"processing fee\" calls have already shown up around the program; see [Trump Account scams to know](/guides/trump-account-scams/) for the full list of red flags before you enter your child's Social Security number anywhere." },
      { question: "Does an adopted child qualify for a Trump Account the same as a biological child?", answer: "Yes, an adopted child qualifies for a Trump Account the same way a biological child does. The law's eligibility test looks only at citizenship, birth year, and having a Social Security number. If the adoption finalizes after the child's 2025-2028 birth window, confirm the exact timing rule on the [IRS's Trump Accounts page](https://www.irs.gov/trumpaccounts) before assuming either way." },
    ],
    sources: [
      { label: "IRS — Trump Accounts", url: "https://www.irs.gov/trumpaccounts" },
      { label: "IRS — Guidance on Trump Accounts (Working Families Tax Cuts)", url: "https://www.irs.gov/newsroom/treasury-irs-issue-guidance-on-trump-accounts-established-under-the-working-families-tax-cuts-notice-announces-upcoming-regulations" },
      { label: "Congressional Research Service — Trump Accounts: Overview (R48910)", url: "https://www.congress.gov/crs-product/R48910" },
      { label: "U.S. Treasury — BNY named financial agent for Trump Accounts", url: "https://home.treasury.gov/news/press-releases/sb0433" },
    ],
    defaultPreset: {
      childCurrentAge: 0,
      seedDeposit: 1000,
      annualFamilyContribution: 2400,
      annualEmployerContribution: 0,
      annualReturnPct: 7,
    },
  },

  {
    id: "529-savings-calculator",
    updated: "2026-09-23",
    islandId: "529-savings-calculator",
    label: "529 College Savings",
    navOrder: 14,
    metaTitle: "529 Calculator: College Savings Projection",
    metaDescription:
      "Free 529 calculator: project your college savings growth to 18, compare it to inflated college costs, and see the monthly amount to fully fund it.",
    targetKeyword: "529 savings calculator",
    h1: "529 Savings Calculator",
    introText:
      "A 529 savings calculator shows how much your college fund could grow by the time your child turns 18 and whether it will cover the cost of college. In the calculator above, enter your child's age, current balance, monthly contribution, and expected return. For example, starting with $0 and saving $300 a month at a 6% return grows to about $116,206 over 18 years, $64,800 in contributions and $51,406 in tax-free growth. Add a college-cost target, and the tool will also show your projected coverage and the monthly amount needed to fully fund it.",
    howItWorks:
      "The calculator compounds your 529 balance monthly at the return you choose until your child turns 18, then splits the result into what you contributed versus tax-free growth. A 529 plan grows tax-free and stays tax-free at withdrawal when the money pays for qualified education. In the example above, $300 a month reaches about $116,206 by age 18.\n\nWhen you enter a total four-year college cost in today's dollars, the calculator inflates it to your child's college-start year (college costs have historically risen about 5% a year, faster than general inflation) and compares it to your projected balance. It then shows your coverage percentage and the monthly contribution needed to close any gap. A $120,000 cost today, for instance, projects to roughly $289,000 in 18 years — so a $300/month plan would cover about 40% of it.\n\nUse the result to decide your next move. See what a 529 can actually pay for in our [529 qualified expenses guide](/guides/529-qualified-expenses/), and what happens to money you don't use in [529 leftover money options](/guides/529-leftover-money-options/). Weighing a 529 against other accounts? Compare [529 vs Roth IRA](/compare/529-vs-roth-ira/), [Trump Account vs 529](/compare/trump-account-vs-529/), and the full lineup in [best investment account for kids](/guides/best-investment-account-for-kids/). For a general (non-529) projection, the [investment calculator](/investing/) uses the same compounding math. Not sure which fund menu to pick once you open the account? See our [529 investment strategy by age](/guides/529-investment-strategy-by-age/) guide for age-based vs. static portfolios. Wondering whether your contribution also earns a state tax break? See our [529 plan tax deduction by state](/guides/529-plan-tax-deduction-by-state/) guide.",
    faqs: [
      { question: "How does this 529 calculator work?", answer: "This 529 calculator projects your college-savings balance by compounding your current balance and monthly contributions at a chosen annual return until your child turns 18. If you enter a college-cost target, it inflates that cost to your child's college year, shows what percentage you're on track to cover, and calculates the monthly contribution needed to fully fund it. Results are estimates — real returns and college costs vary." },
      { question: "How much should I save in a 529 per month?", answer: "The right monthly amount depends on your child's age, your target college cost, and your expected return. Saving $300 a month from birth at a 6% return grows to about $116,206 by age 18. To hit a specific college cost, enter it in the calculator above and it will show the exact monthly contribution needed to close the gap. Starting earlier lowers the monthly amount because compounding has more time to work." },
      { question: "What return should I assume for a 529 plan?", answer: "A common assumption for a 529 plan is 5% to 7% a year. Most 529 plans use age-based portfolios that start aggressive and shift toward bonds and cash as college nears, which lowers the expected return over time. A 6% average is a reasonable middle estimate. Use a lower rate if your child is close to college age, since the portfolio will be more conservative." },
      { question: "Does the calculator account for rising college costs?", answer: "Yes, when you enter a college-cost target the calculator inflates it to your child's college-start year. It defaults to 5% annual college-cost inflation, which is roughly the historical average and higher than general CPI inflation. You can change the rate. This is why a cost that looks affordable today can be far larger by the time your child enrolls." },
      { question: "Is 529 growth really tax-free?", answer: "Yes, growth in a 529 plan is tax-free, and withdrawals are also tax-free when used for qualified education expenses like tuition, fees, books, and room and board. Money used for non-qualified purposes owes income tax plus a 10% penalty on the earnings. See our [529 qualified expenses guide](/guides/529-qualified-expenses/) for the full list of what counts." },
      { question: "Should I trust this calculator over my 529 plan provider's own calculator (Fidelity, Vanguard, Schwab, etc.)?", answer: "The underlying compound-growth math is standardized across tools, so our calculator and a plan provider's tool yield the same numbers when given the exact same balance, contributions, and timeline. Any discrepancy between two projections almost always stems from a different assumed annual return rate or deposit schedule instead of a calculation error on either side. Compare the specific inputs and return presets in both calculators before assuming either result is wrong." },
      { question: "Can I use this for multiple children, a one-time lump sum, or figure out the withdrawal penalty?", answer: "Run the calculator once for each child using their specific age, balance, and target, because differing timelines until college mean no single combined number works across different ages. To project a one-time lump sum without further additions, enter the lump sum as the current balance and set the monthly contribution to $0. Any non-qualified withdrawal triggers ordinary income tax plus a 10% penalty on the earnings portion only, whereas your original contributions return tax-free and penalty-free. Read our guide on [what counts as a qualified withdrawal](/guides/529-qualified-expenses/) to check which education expenses avoid those penalties." },
      { question: "Does this 529 calculator require an account, and where can I check state tax benefits?", answer: "No account, email, or login is required — The Modern Wallet 529 Savings Calculator is completely free to use directly in your browser. It models federal tax-free compounding and inflated college costs; to pair your projection with your state's specific income-tax deduction or credit limits (including tax-parity states that allow deductions for out-of-state plans), check our companion [529 plan tax deduction by state guide](/guides/529-plan-tax-deduction-by-state/)." },
      { question: "Which states offer the largest 529 plan tax deductions or credits alongside tax-free growth?", answer: "Over 30 states and Washington, D.C. offer state income-tax breaks on 529 contributions on top of federal tax-free compounding. Tax-credit states (including Indiana's 20% credit up to $1,500/year, Utah, Minnesota, and Oregon) reduce your tax bill dollar-for-dollar, while tax-parity states (such as Arizona, Kansas, Maine, Missouri, Montana, and Pennsylvania) let residents deduct contributions to any state's 529 plan. At a 6% annual return from birth to age 18, $200/month grows to roughly $77,470, $300/month to $116,206, and $500/month to $193,676 — pair your custom projection above with our [529 plan tax deduction by state guide](/guides/529-plan-tax-deduction-by-state/)." },
    ],
    sources: [
      { label: "IRS — Topic No. 313, Qualified Tuition Programs (529 plans)", url: "https://www.irs.gov/taxtopics/tc313" },
      { label: "SEC Investor.gov — An Introduction to 529 Plans", url: "https://www.investor.gov/introduction-investing/investing-basics/investment-products/529-plans" },
      { label: "SEC Investor.gov — Compound Interest Calculator", url: "https://www.investor.gov/financial-tools-calculators/calculators/compound-interest-calculator" },
    ],
    defaultPreset: {
      childCurrentAge: 0,
      currentBalance: 0,
      monthlyContribution: 300,
      annualReturnPct: 6,
      collegeCostToday: 0,
      costInflationPct: 5,
    },
  },

  {
    id: "coast-fire",
    islandId: "coast-fire",
    label: "Coast FIRE",
    navOrder: 15,
    updated: "2026-09-09",
    metaTitle: "Coast FIRE Calculator: Find Your Coast FI Number",
    metaDescription:
      "Free Coast FIRE calculator, also called Coast FI: see if your savings alone will grow into your full retirement number, and when you'd reach it.",
    targetKeyword: "coast fire calculator",
    h1: "Coast FIRE Calculator",
    introText:
      "A Coast FIRE calculator shows whether your current retirement savings will grow into a full retirement nest egg by your target retirement age without any additional contributions. Enter your age, current savings, expected return, and desired retirement spending in the calculator above. For example, a 35-year-old with $150,000 saved who plans to retire at 65, expects a 7% return, and wants to spend $60,000 a year needs $197,051 invested today to coast. That saver is not quite there yet and needs to keep contributing.",
    howItWorks:
      "The calculator above works backward from your retirement goal. First, it turns your desired annual retirement spending into a target nest egg (your \"FIRE number\") using the safe-withdrawal-rate rule: spending divided by the withdrawal rate, so a $60,000 spending goal at a 4% withdrawal rate needs a $1,500,000 nest egg.\n\nNext, it discounts that FIRE number back to today at your expected return, which gives your \"coast number\" — the amount you'd need invested right now, untouched, to grow into your FIRE number by retirement through compounding alone. If your current savings already clear that number, you've reached Coast FIRE: you could stop contributing entirely and still retire on schedule. If not, the calculator simulates your real monthly contribution month by month to find the exact age you'd cross the coast number, since that number shrinks every month your investments grow.\n\nThe Coast FIRE idea matters because it separates two different jobs: saving enough principal, and then giving that principal time to compound. Once you've coasted, extra income can go toward paying down debt, working fewer hours, or a lower-stress career change, because your retirement is already funded by growth. Use our [retirement calculator](/retirement/) to model your full retirement plan with continued contributions, or the [investment calculator](/investing/) to project a taxable brokerage account using the same compounding math. Planning with a partner? See [Coast FIRE for couples](/guides/coast-fire-for-couples/) for how to combine two incomes into one household number. Want a reference point before you enter anything? Our [benchmark grid of coast targets from 25 to 55](/guides/coast-fire-number-by-age/) shows what the number looks like at each age for four spending levels, and [Coast FIRE against full FIRE](/compare/coast-fire-vs-fire/) shows how far the coast number sits below the number you would need to retire today. If you want to check this tool against the others, we compared [which Coast FIRE calculator accepts inflation and fee inputs](/roundup/best-coast-fire-calculators/) and where ours falls short. Considering cutting to part-time now instead of waiting? [Coast FIRE vs. Barista FIRE](/compare/coast-fire-vs-barista-fire/) shows why that costs a much bigger number upfront.",
    faqs: [
      { question: "What is Coast FIRE?", answer: "Coast FIRE is the point where your current retirement savings, left to grow untouched at your expected return, will compound into your full retirement number by your target retirement age without any more contributions. Once you reach it, you can \"coast\" — keep working or not, but stop adding to retirement and still retire on time." },
      { question: "How is the Coast FIRE number calculated?", answer: "First, your desired annual retirement spending is divided by a safe withdrawal rate (commonly 4%) to get your FIRE number — the full nest egg you need. That FIRE number is then discounted back to today at your expected annual return over your years until retirement, which gives the amount you'd need invested right now to coast." },
      { question: "What is a good expected return to use?", answer: "A common planning assumption for a diversified stock-heavy portfolio is 6% to 8% annually after inflation. Using a lower return is more conservative and raises your coast number; a higher return lowers it but assumes more risk. Try a few different rates in the calculator to see how sensitive your result is." },
      { question: "Is Coast FIRE the same as full FIRE?", answer: "No. Full FIRE (Financial Independence, Retire Early) means you already have enough invested to retire and live off withdrawals now. Coast FIRE means your current savings will grow into that number LATER, by your target retirement age, without more contributions — you're not retiring yet, just no longer required to save for retirement." },
      { question: "What if I haven't reached Coast FIRE yet?", answer: "The calculator shows both your gap today and, if you enter a monthly contribution, the specific age you're projected to reach Coast FIRE by continuing at that pace. Contributing more, extending your timeline, or accepting a higher (riskier) expected return all move that date earlier." },
      { question: "Does this calculator account for Social Security or a pension?", answer: "Not as a separate input, but you can approximate it. Look up your estimated benefit with the [Social Security Administration](https://www.ssa.gov/benefits/retirement/planner/agereduction.html)'s tools, then subtract your expected annual Social Security or pension income from the \"desired annual spend\" figure you enter — that leaves only the portion your investments actually need to cover, since Social Security and a pension both supplement your portfolio rather than compete with it." },
      { question: "Can I use this calculator if I'll have rental income or plan to include real estate?", answer: "Yes, the same way as Social Security: subtract your expected net rental income (after expenses) from your desired annual spend, since that income covers part of your retirement need without your portfolio. Keep real estate equity itself out of the \"current savings\" field unless you'd actually sell and reinvest it, since this calculator projects liquid, invested assets compounding at a market return, not property appreciation." },
      { question: "Does having a mortgage change my Coast FIRE number?", answer: "Only through your spending goal, not as a separate input. If your mortgage will be paid off before you retire, don't include the payment in your \"desired annual spend\" — only your post-mortgage living costs. If you'll still be paying it in retirement, include that payment in your spending goal so the calculator solves for a portfolio big enough to cover it." },
      { question: "Is there a free Coast FIRE calculator spreadsheet I can download?", answer: "This page's calculator does the same math a spreadsheet would — projecting your current savings forward and discounting your retirement number back to today — without needing a download or a Google account. The formula behind it is straightforward: divide desired annual spending by your withdrawal rate for the FIRE number, then divide that by (1 + expected return) raised to your years until retirement for the coast number, so you're welcome to rebuild it in your own spreadsheet if you prefer to track it that way." },
      { question: "Does it matter whether my coast number is in a Roth, traditional 401(k), or a taxable account?", answer: "Yes — the calculator's growth math is pre-tax, so where your coast number sits changes what it's worth in retirement. A traditional 401(k) or IRA grows tax-deferred. But withdrawals count as ordinary income, so you'll owe tax before you can spend it. A Roth account grows tax-free. Qualified withdrawals owe no tax at all, so a Roth balance keeps its full value. A taxable brokerage account — the kind our [investment calculator](/investing/) projects — owes capital gains tax on growth when you sell. Long-term capital gains are usually taxed at a lower rate than ordinary income. If most coast-number dollars sit in a traditional account, plan for a higher real number than the calculator shows. That gives your after-tax spending enough room to hit your actual goal." },
      { question: "Should I enter a nominal or a real (inflation-adjusted) return in the Coast FIRE calculator?", answer: "Use a real, inflation-adjusted return, not a nominal one, if your spend goal is in today's dollars. The calculator's expected-return field is just one growth rate; it doesn't separate market growth from inflation. The long-run nominal average often quoted for the [S&P 500](/investing/) is close to 10% a year. A real return subtracts inflation's effect, showing what your money actually gains in buying power. [Federal Reserve research](https://www.federalreserve.gov/pubs/feds/2011/201114/index.html) puts the long-run historical real return on U.S. stocks at about 6.5% a year. Entering a 10% nominal return with a spend goal in today's dollars overstates how close you are to coasting. It ignores that future dollars will buy less. A real return like 6% to 7% keeps your coast number honest instead. It already accounts for inflation eating into your purchasing power over time." },
      { question: "Do my HSA and my emergency fund count toward the \"current retirement savings\" field?", answer: "An emergency fund does not count toward this field, and a health savings account (HSA) belongs only if the balance is invested for retirement. This calculator projects liquid, invested assets compounding at a market return. An emergency fund is held in cash so it can be spent at short notice, and cash does not compound at a market return. Counting it makes you look closer to coasting than you are, and it quietly assumes you would liquidate the cushion to fund retirement.\n\nAn HSA counts only to the extent it is invested rather than sitting in the account's cash sweep. You must also plan to leave those investments untouched, because balances spent on current medical bills cannot compound toward retirement. Money you plan to spend before retirement does not belong in this field." },
    ],
    sources: [
      { label: "U.S. SEC Investor.gov — Retirement Planning", url: "https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/retirement-planning" },
      { label: "U.S. Department of Labor — Top 10 Ways to Prepare for Retirement", url: "https://www.dol.gov/sites/dolgov/files/ebsa/about-ebsa/our-activities/resource-center/publications/top-10-ways-to-prepare-for-retirement.pdf" },
      { label: "Social Security Administration — Full Retirement Age", url: "https://www.ssa.gov/benefits/retirement/planner/agereduction.html" },
    ],
    defaultPreset: {
      currentAge: 35,
      retirementAge: 65,
      currentSavings: 150000,
      monthlyContribution: 500,
      annualReturnPct: 7,
      desiredAnnualSpend: 60000,
      withdrawalRatePct: 4,
    },
  },

  {
    id: "business-loan-payoff",
    islandId: "business-loan-payoff",
    label: "Business Loan Payoff",
    navOrder: 16,
    metaTitle: "Business Loan Payoff Calculator: Early Payoff & Schedule",
    metaDescription:
      "Free business loan payoff calculator: see your full amortization schedule and how early extra payments cut your payoff date and interest cost instantly.",
    targetKeyword: "business loan payoff calculator",
    h1: "Business Loan Payoff Calculator",
    introText:
      "A business loan payoff calculator shows how much sooner you can pay off a standard term loan (such as an [SBA 7(a)](https://www.sba.gov/funding-programs/loans/7a-loans) or bank loan) by putting extra money toward your monthly payment. Enter your remaining balance, rate, remaining term, and any extra amount in the calculator above. For example, if you have a $100,000 balance at 9.5% APR with 60 months left, paying an extra $300 each month pays off the loan 9 months sooner and saves $4,187 in interest.",
    howItWorks:
      "This calculator rebuilds your loan's amortization schedule — the same month-by-month breakdown your lender uses. Each month, interest is charged on your remaining balance first, and the rest of your payment reduces principal. Because interest is calculated on a shrinking balance, applying extra money to principal today reduces every future interest charge, not just the current one.\n\nPick your goal above the calculator. \"I can pay extra each month\" compares your original schedule to that same payment plus a fixed extra amount, showing the months and interest you save. \"I want a payoff date\" works backward instead: tell it how many months until you want to be debt-free, and it solves for the exact extra monthly payment that gets you there. This is a standard amortizing-loan calculation — it does not apply to a merchant cash advance or invoice factoring, which are priced by a fixed factor rate instead of an annual interest rate; see our [merchant cash advance calculator](/merchant-cash-advance/) for that math. It also doesn't apply to a balloon-structured loan, where the payment is calculated over a longer amortization period than the loan actually runs — see our [balloon payment business loan guide](/guides/balloon-payment-business-loan-explained/) for the lump sum due at maturity.\n\nBefore sending extra principal, confirm two things with your lender in writing: that extra payments are applied to principal (not just credited toward next month's payment), and that your loan has no prepayment penalty. SBA 7(a) loans over $500,000 with a term of 15+ years, and many bank term loans in their early years, sometimes carry one.",
    faqs: [
      { question: "How does a business loan payoff calculator work?", answer: "It rebuilds your loan's amortization schedule month by month, charging interest on your remaining balance first and applying the rest of the payment to principal. Adding a fixed extra amount every month is applied straight to principal, which shrinks the balance faster and lowers every future month's interest charge. Switch to \"I want a payoff date\" if you'd rather work backward from a target timeline to the required payment." },
      { question: "Does paying extra on a business loan always save money?", answer: "On a standard amortizing loan (fixed rate, interest charged on the declining balance), yes — extra principal payments always reduce total interest, as long as your lender applies the extra to principal rather than future payments and there's no prepayment penalty. Confirm both with your lender before paying extra." },
      { question: "What's the difference between this and a merchant cash advance payoff?", answer: "A term loan charges interest on your declining balance, so paying early genuinely reduces the total cost. A merchant cash advance uses a fixed factor rate applied once to the full advance, so the total payback is generally fixed regardless of timing. Use the merchant cash advance payoff calculator for that math instead." },
      { question: "Should I pay off my business loan early or invest the extra cash?", answer: "Compare your loan's interest rate to your realistic after-tax return on alternative uses of that cash. If your loan rate is higher than what you'd confidently earn elsewhere, paying it down is the safer, guaranteed return. If your rate is low and the business has a strong growth use for the cash, reinvesting may win — run both scenarios before deciding." },
      { question: "What should I check before making extra payments on a business loan?", answer: "Four things: whether your lender has a prepayment penalty, whether extra payments are applied to principal (get this in writing), whether you're keeping enough cash reserve for payroll and emergencies before sending extra money to the loan, and the loan's tax treatment — interest on a business term loan is generally deductible as a business expense, so paying it off faster also shrinks that deduction going forward." },
      { question: "Why is my loan's payoff quote higher than my current balance?", answer: "Your statement balance usually only reflects interest posted through your last billing cycle, while a payoff quote adds per-diem interest accrued since that statement through your actual payoff date, plus any fee your loan agreement allows (like an unpaid late fee). The gap is normal and grows the longer you wait after requesting the quote — ask your lender for the quote's expiration date and pay before it lapses to avoid the number moving again." },
      { question: "How do you calculate a loan payoff amount?", answer: "A payoff amount is your remaining principal plus interest accrued from your last statement date to the day you actually pay. It also includes any fee your loan agreement allows, like an unpaid late fee. Lenders calculate that accrued interest per diem, meaning day by day, so the exact number shifts slightly the longer you wait to pay it. That's different from running the numbers through a standard amortization formula, whether in this calculator or a spreadsheet in Excel. A standard amortization schedule shows your scheduled balance as of your last payment, not the real-time number your lender will actually collect. For the exact figure, ask your lender for a payoff quote in writing, and pay before its stated expiration date so per-diem interest doesn't push the number higher again." },
      { question: "Can I negotiate my business loan's payoff amount?", answer: "Rarely on a standard, current, amortizing term loan — the payoff is simply your remaining principal plus accrued interest, which isn't a negotiable figure the way a settlement is. Negotiation becomes realistic mainly if the loan is in default or you're proposing a lump-sum settlement for less than the full balance, which a lender may accept to avoid a costly collection process, but that route also typically damages your business credit far more than paying the loan off in full." },
      { question: "How much can my business borrow in the first place?", answer: "Lenders weigh your revenue, time in business, credit profile, and existing debt payments, and the answer varies widely by lender and loan type. If you're exploring a revolving option instead of a fixed term loan, the [business line of credit calculator](/business-line-of-credit/) shows the true cost of a specific draw amount once fees are included, which can help you size a realistic borrowing request before you apply. See our full breakdown of [how much business loan you can qualify for](/guides/how-much-business-loan-can-i-qualify-for/) for the revenue, credit score, and DSCR thresholds lenders actually check." },
      { question: "Is this business loan payoff calculator free without broker lead-gen forms?", answer: "Yes. Unlike small-business lending portals that gate amortization results behind phone and EIN lead forms, this calculator and our companion [business line of credit calculator](/business-line-of-credit/) calculate your payoff timeline, extra-principal interest savings, and effective borrowing cost directly in your browser with no signup." },
    ],
    sections: [
      {
        heading: "Small Business Term Loan vs. Business Line of Credit vs. MCA Payoff Math",
        body: "Before sending extra cash toward a business balance, confirm which structure you hold — early principal payments cut interest on amortizing term loans and revolving credit lines, but usually do not reduce a fixed factor-rate advance.\n\n| Financing Type | How Interest / Cost Accrues | Does Paying Early Save Money? | Free Calculator to Run |\n| --- | --- | --- | --- |\n| SBA 7(a) / Bank Term Loan | Declining principal balance (monthly amortization) | Yes — every extra principal dollar cuts future interest (check prepayment penalty rules first) | This Business Loan Payoff Calculator |\n| Business Line of Credit (LOC) | Daily or monthly interest on drawn balance + draw/maintenance fees | Yes — paying down a draw early stops daily interest immediately | [Business Line of Credit Calculator](/business-line-of-credit/) |\n| Merchant Cash Advance (MCA) | Fixed factor rate (e.g., 1.25x–1.45x) set at funding | Rarely, unless contract includes an explicit early-payoff discount | [Merchant Cash Advance Calculator](/merchant-cash-advance/) |",
      },
    ],
    sources: [
      { label: "U.S. Small Business Administration — 7(a) loans", url: "https://www.sba.gov/funding-programs/loans/7a-loans" },
      { label: "Federal Reserve Banks — Small Business Credit Survey", url: "https://www.fedsmallbusiness.org/" },
    ],
    defaultPreset: {
      loanBalance: 100000,
      interestRatePct: 9.5,
      remainingTermMonths: 60,
      extraMonthlyPayment: 300,
      targetPayoffMonths: 36,
    },
  },
  // Personal loan — competitor-monitor pass (2026-07-20). A standard amortizing unsecured
  // personal loan (debt consolidation, home improvement) — NOT a business term loan (see
  // business-loan-payoff above) or a factor-rate product. The only calculator on the market
  // this pass reviewed that also models the origination fee lenders deduct from your payout.
  {
    id: "personal-loan",
    islandId: "personal-loan",
    label: "Personal Loan",
    navOrder: 17,
    metaTitle: "U.S. Personal Loan Calculator: True Cost With Fees",
    metaDescription:
      "Free personal loan calculator: see your monthly payment plus the real effective APR once the lender's origination fee is factored in — not just the stated rate.",
    targetKeyword: "personal loan calculator",
    h1: "Personal Loan Calculator",
    introText:
      "A personal loan calculator estimates your monthly payment on an unsecured personal loan. When used correctly, it also shows the loan's true cost after fees. Enter your loan amount, interest rate, and term in the calculator above to see your payment instantly.\n\nFor example, a $15,000 loan at 12.5% APR over 48 months costs $398.70 per month. But if the lender charges a 3% origination fee, you receive only $14,550 up front, pushing your real effective APR above the stated 12.5% rate.",
    howItWorks:
      "Your personal loan payment is set by three numbers: the loan amount, the annual percentage rate (APR), and the term in months. The calculator spreads the loan amount over the term at a fixed rate and solves for the level monthly payment, the same amortization math your lender uses. In the example above, a $15,000 loan at 12.5% APR over 48 months produces a $398.70 monthly payment and $4,137.60 in total interest.\n\nHere is what most personal loan calculators leave out. Most online personal loan lenders charge an origination fee, typically 1% to 10% of the loan amount, and subtract it from your payout before you ever see the cash. Your payment is still calculated on the full loan amount, not the smaller amount you actually receive. That gap means your real borrowing cost is higher than the stated APR suggests. The [Consumer Financial Protection Bureau](https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-mortgage-interest-rate-and-an-apr-en-135/) explains APR as the rate that captures a loan's full cost, including fees — this calculator applies that same logic and shows you the effective APR on the cash you actually get, not just the face value of the loan.\n\nA 3% origination fee on the example above drops your payout to $14,550 while your $398.70 payment stays the same, which raises your effective APR to roughly 14.15%. On a shorter loan term, the same fee percentage pushes the effective rate up even more, since the fee is spread over fewer months of benefit. Always ask a lender for the origination fee percentage before comparing offers by stated rate alone — two loans with the same advertised APR can cost meaningfully different amounts once fees are included.",
    faqs: [
      {
        question: "How does this personal loan calculator work?",
        answer:
          "It uses your loan amount, APR, and term to compute a fixed monthly payment with standard amortization — the same math lenders use. It then goes a step further: if you enter an origination fee, it shows the cash you'll actually receive after the fee is deducted, and calculates the effective APR on that smaller amount, which is your real cost of borrowing.",
      },
      {
        question: "What is a good interest rate on a personal loan in 2026?",
        answer:
          "Rates vary widely by credit score, income, and lender. Borrowers with excellent credit (typically a [FICO Score](https://www.myfico.com/credit-education/whats-in-your-credit-score) of 720 or higher) tend to land toward the lower end of the market range, while fair-to-poor credit borrowers see substantially higher rates. Always compare your actual offers rather than relying on a single average, since lenders weigh income and existing debt alongside your score. See what several major banks and credit unions publish about their own personal loan rates in our [personal loan rates by lender](/roundup/personal-loan-rates-by-lender/) comparison.",
      },
      {
        question: "What is an origination fee and do all personal loans have one?",
        answer:
          "An origination fee is a one-time charge, usually 1% to 10% of the loan amount, that a lender subtracts from your loan proceeds to cover processing costs. Not every lender charges one — some credit unions and banks skip it entirely — so ask directly and enter 0% in the calculator above if your offer has none.",
      },
      {
        question: "Why is the effective APR higher than the interest rate I was quoted?",
        answer:
          "Your quoted interest rate only reflects the cost of the money over time. It ignores that an origination fee shrinks the amount you actually receive while your payment stays based on the full loan amount. The effective APR restates the true annualized cost against the smaller amount you actually got, which is why it's always equal to or higher than the stated rate whenever a fee applies.",
      },
      {
        question: "Should I choose a longer term to lower my personal loan payment?",
        answer:
          "A longer term lowers your monthly payment but increases the total interest you pay over the life of the loan, since you're borrowing the money for more months. A shorter term costs more per month but saves money overall. Run both terms through the calculator above and compare the total interest and total cost of borrowing, not just the monthly payment.",
      },
      {
        question: "Is a personal loan or a credit card cheaper for debt consolidation?",
        answer:
          "It depends on your rate on each. A personal loan typically has a fixed rate and a fixed payoff date, which can beat carrying a balance on a high-rate credit card indefinitely. A 0% intro APR balance transfer card can beat a personal loan for the promotional period if you can pay off the balance before it ends — see our guide on [choosing a balance transfer credit card](/guides/how-to-choose-a-balance-transfer-credit-card/) to compare the two paths.",
      },
      {
        question: "How much can I borrow with a personal loan?",
        answer:
          "It depends on the lender, and mainly on your credit score, income, and existing debt payments relative to that income (your debt-to-income ratio) rather than a single fixed limit. Lenders each set their own minimum and maximum loan amounts, so the honest way to know your real number is to check pre-qualification offers from a few lenders, which typically show an estimated amount and rate without a hard credit inquiry.",
      },
      {
        question: "Is a personal loan or a credit card better for a big purchase (not just consolidating debt)?",
        answer:
          "A personal loan usually wins for a purchase you can't pay off within a few months, since its fixed rate and fixed term protect you from a card's variable APR and the temptation to only pay the minimum. A 0% intro APR credit card can beat a personal loan if you're confident you'll pay the full purchase off before the promotional period ends, since that path carries no interest cost at all during the promo window — the moment you might carry a balance past that window, the math usually flips back to the personal loan. For a car purchase specifically, an auto loan usually beats both, since its collateral lowers the rate further still — see [personal loan vs auto loan](/compare/personal-loan-vs-auto-loan/) for the real numbers.",
      },
      {
        question: "Can I pay more than my scheduled monthly payment on a personal loan?",
        answer:
          "Most personal loans allow it, and extra payments go toward principal the same way they do on a standard amortizing loan, which reduces your total interest and can shorten your payoff timeline. Confirm two things with your lender first: that there's no prepayment penalty, and that extra amounts are actually applied to principal rather than just counted as an early payment toward next month's bill. See our [personal loan extra payment calculator](/personal-loan/extra-payment-calculator/) to see exactly how much a specific extra amount saves.",
      },
      {
        question: "What is a personal loan calculator?",
        answer:
          "A personal loan calculator is a tool that estimates your fixed monthly payment on an unsecured personal loan from three numbers: the amount you borrow, the annual percentage rate (APR), and the loan term in months. Enter those figures in the calculator above and it returns your monthly payment using the same amortization math your lender uses to set your bill.",
      },
      {
        question: "Why are personal loan rates so high?",
        answer:
          "Personal loan rates run higher than secured loans like mortgages or auto loans because there's no collateral for the lender to seize if you stop paying. Without a house or a car backing the loan, the lender prices that added risk into the rate, and where you land within the market range depends mainly on your credit score, your debt-to-income (DTI) ratio, and your income stability. The [Federal Reserve's Consumer Credit (G.19)](https://www.federalreserve.gov/releases/g19/current/) release tracks the average finance rate lenders charge on personal loans over time, and that average consistently runs above mortgage and auto-loan averages for the same reason: no asset backs the loan.",
      },
      {
        question: "How much personal loan should I take?",
        answer:
          "Borrow the smallest amount that actually solves what you're borrowing for, not the maximum a lender is willing to approve. Run your quoted rate and term through the calculator above to see the real monthly payment and total interest, then check that payment against your budget after every other fixed cost, since a payment that only just fits today's income leaves no cushion if that income drops. Lenders weigh your debt-to-income (DTI) ratio, your total monthly debt payments divided by your gross monthly income, when they set both your approval and your rate, and the [CFPB's guide to DTI](https://www.consumerfinance.gov/ask-cfpb/what-is-a-debt-to-income-ratio-en-1791/) explains why keeping that ratio low matters even after you're approved. Borrowing less than the maximum also leaves more DTI room for whatever you need to qualify for next, like a mortgage.",
      },
      {
        question: "Does this calculator work outside the United States?",
        answer:
          "The calculator itself is set up in U.S. dollars, but the amortization math behind it works the same in any currency. It spreads a loan amount over a term at a fixed rate to solve for a level payment. Enter your own loan amount, rate, and term in your local currency and the same formula still applies. The rate itself gets quoted differently by country, though, and that difference matters more than the math does. Many countries outside the U.S. quote personal loan rates as a flat or reducing-balance rate instead of an APR, which changes what the quoted number actually means. Check which convention your lender uses before comparing offers, because a flat rate understates the true cost against an APR.",
      },
    ],
    sources: [
      { label: "Consumer Financial Protection Bureau — What is the difference between a mortgage interest rate and an APR?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-mortgage-interest-rate-and-an-apr-en-135/" },
      { label: "Federal Reserve — Consumer Credit (G.19)", url: "https://www.federalreserve.gov/releases/g19/current/" },
      { label: "myFICO — What's in my FICO Scores?", url: "https://www.myfico.com/credit-education/whats-in-your-credit-score" },
    ],
    defaultPreset: {
      loanAmount: 15000,
      interestRatePct: 12.5,
      loanTermMonths: 48,
      originationFeePct: 3,
    },
  },
  // Interest per day — competitor-monitor pass (2026-08-03): the daily-rate gap most simple
  // "interest per day" calculators skip is the interest-rate-vs-APY distinction once that daily
  // rate compounds. Works both directions (savings/HYSA/CD earning it, or loan/credit card owing it).
  {
    id: "interest-per-day",
    islandId: "interest-per-day",
    updated: "2026-12-09",
    label: "Interest Per Day",
    navOrder: 18,
    metaTitle: "Interest Per Day Calculator: Daily Interest + APY",
    metaDescription:
      "Free interest per day calculator: see the daily, weekly, and monthly interest on any balance or loan, plus the effective yield (APY) once it compounds daily.",
    targetKeyword: "interest per day calculator",
    h1: "Interest Per Day Calculator",
    introText:
      "An interest per day calculator shows how much interest a balance earns (or how much a loan costs) in a single day. Enter a balance and its annual rate above to instantly see the daily, weekly, and monthly dollar amounts. For example, $10,000 at a 4.5% annual rate earns about $1.23 a day, $8.63 a week, and $36.99 over a 30-day month.\n\nMost day-rate tools stop there. This one also shows the effective annual yield (APY) when that daily rate compounds daily, the number that actually appears in your account balance a year later.",
    howItWorks:
      "Daily interest is the annual rate divided by 365, then multiplied by the balance. In the example above, a 4.5% annual rate divided by 365 days gives a daily rate of about 0.0123%, and 0.0123% of $10,000 is $1.23. Multiply that daily figure by 7 for a week or 30 for a typical month to see the running total.\n\nThe part most day-rate calculators leave out is the difference between a stated interest rate and the effective annual yield (APY) once that daily rate compounds. A bank that pays 4.5% and compounds daily doesn't just pay you 4.5% of your starting balance over a year — each day's interest gets added to the balance, so the next day's interest is calculated on a slightly larger number. Compounded daily, a stated 4.5% rate works out to roughly a 4.60% APY, and the [CFPB's Regulation DD rule on how APY is calculated](https://www.consumerfinance.gov/rules-policy/regulations/1030/A) is the reason banks are required to disclose the APY separately: it is the number that reflects what you actually earn.\n\nThe same daily math applies on the other side of the ledger. A credit card or loan balance that accrues interest daily is charged using the same principal-times-daily-rate formula, which is why a balance that sits unpaid for even a few extra days adds up faster than a monthly-only view suggests.",
    faqs: [
      {
        question: "How do I calculate interest per day on a loan?",
        answer:
          "Divide the annual interest rate by 365 to get the daily rate, then multiply that daily rate by the loan balance. For example, a $15,000 loan balance at a 7% annual rate has a daily rate of about 0.0192%, which works out to roughly $2.88 in interest for that day. Because most loans amortize, the balance shrinks with each payment, so the dollar amount of daily interest gradually falls over the life of the loan even though the rate stays fixed.",
      },
      {
        question: "What's the interest per day for a $500,000 balance at 4% interest per year?",
        answer:
          "At a 4% annual rate, the daily rate is about 0.01096%, so a $500,000 balance earns or accrues roughly $54.79 per day. Over a 30-day month that's about $1,643.84, and over a full year the simple total is $20,000 — slightly less than the compounded total if the balance earns daily compounding instead of a flat annual rate.",
      },
      {
        question: "How much interest does $1 billion earn per day?",
        answer:
          "At a 4.5% annual rate, $1 billion earns about $123,288 per day using the standard daily-rate formula (annual rate divided by 365, times the balance). The exact figure scales directly with whatever rate actually applies, so doubling the rate to 9% simply doubles the daily interest to roughly $246,575.",
      },
      {
        question: "Is interest calculated using a 365-day year or a 360-day year?",
        answer:
          "Most consumer savings accounts, HYSAs, and credit cards use a 365-day year (a 366-day count in a leap year), which is what this calculator assumes. Some commercial loans and a handful of legacy lending products instead use a 360-day \"banker's year,\" which produces a slightly higher daily rate for the same stated annual percentage. Check your account agreement or loan disclosure to confirm which method your specific product uses.",
      },
      {
        question: "Why is my effective APY higher than my stated interest rate?",
        answer:
          "Your stated interest rate is the simple annual rate before compounding. The annual percentage yield (APY) restates that same rate after accounting for how often it compounds — daily compounding means each day's interest starts earning its own interest, so the total collected over a year is slightly more than the simple rate alone would produce. The more frequently a rate compounds, the larger this gap becomes.",
      },
      {
        question: "What's the Excel formula for daily interest?",
        answer:
          "In Excel or Google Sheets, simple daily interest is =Principal*(Rate/365), where Rate is entered as a decimal (4.5% as 0.045). For $10,000 at 4.5%, that's =10000*(0.045/365), which returns $1.23 — matching the calculator above. To project a balance that compounds daily instead of just totaling flat daily interest, use =Principal*(1+Rate/365)^Days in place of simple multiplication.",
      },
      {
        question: "How do I calculate interest that compounds daily?",
        answer:
          "Daily compounding uses A = P × (1 + r/365)^n, where P is the principal, r is the annual rate as a decimal, and n is the number of days. For $10,000 at 4.5% compounded daily over 365 days, that's 10000 × (1.000123)^365 ≈ $10,460 — the extra $460, versus $450 under simple interest, is exactly the APY gap this calculator's effective-yield figure shows.",
      },
      {
        question: "Does this work the same for a mortgage, auto loan, student loan, or credit card?",
        answer:
          "Mostly. Credit cards and most simple-interest loans charge daily interest using this formula, but precomputed-interest loans and loans that use a 360-day year or monthly interest differ, so check your loan agreement. At 6.5% a $250,000 balance works out to about $44.52 a day on this formula. A $20,000 auto loan balance at 7% accrues about $3.84. A $5,000 credit card balance at 24% accrues about $3.29. Enter your own loan's balance and rate above for the exact figure, then see the [auto loan interest calculator](/auto-loan/interest-calculator/) or [mortgage amortization schedule](/mortgage/amortization-schedule/) for the full day-by-day payoff breakdown instead of a single day's snapshot.",
      },
      {
        question: "How does my banking app calculate the 'interest per day' it shows me?",
        answer:
          "Any bank or savings app that displays a daily interest figure is running the same math this calculator does: your balance times the annual rate divided by 365 (or that same figure compounded daily for a running balance). If an app's number doesn't match what you compute here with your actual balance and stated rate, check whether it's compounding daily, weekly, or monthly, since that changes the total, or whether it's using a promotional rate on only part of your balance.",
      },
    ],
    sources: [
      { label: "Consumer Financial Protection Bureau — 12 CFR Part 1030 (Regulation DD), Appendix A: Annual Percentage Yield Calculation", url: "https://www.consumerfinance.gov/rules-policy/regulations/1030/A" },
      { label: "Consumer Financial Protection Bureau — 12 CFR Part 1030, Truth in Savings (Regulation DD)", url: "https://www.consumerfinance.gov/rules-policy/regulations/1030/" },
    ],
    defaultPreset: {
      principal: 10000,
      annualRatePct: 4.5,
    },
  },
  // Taxable vs. tax-deferred — competitor-monitor pass (2026-08-05): most "401(k) vs brokerage"
  // content stops at a rule of thumb; this shows the actual dollar gap for your own return, tax
  // rate, and how much of a taxable account's annual gain gets realized (dividends/interest) vs.
  // stays unrealized until you sell.
  {
    id: "taxable-vs-tax-deferred",
    updated: "2026-08-30",
    islandId: "taxable-vs-tax-deferred",
    label: "Taxable vs. Tax-Deferred",
    navOrder: 19,
    metaTitle: "Taxable vs. Tax-Deferred Growth Calculator",
    metaDescription:
      "See the real dollar gap between a taxable brokerage account and a tax-deferred 401(k)/IRA for your own return, tax rate, and years invested.",
    targetKeyword: "taxable vs tax deferred calculator",
    h1: "Taxable vs. Tax-Deferred Investment Growth Calculator",
    introText:
      "A taxable vs. tax-deferred calculator compares how much your money could grow in a regular brokerage account and a tax-deferred account, such as a traditional 401(k) or IRA, using the same starting balance, contributions, and return. Enter your numbers above to see the final balances side by side.\n\nFor example, if you start with $10,000 and add $6,000 a year for 25 years at a 7% return, taxed at 24%, the tax-deferred account ends up meaningfully larger than the taxable one, even though it owes a bigger one-time tax bill at the end.",
    howItWorks:
      "The taxable account model applies tax every year, but only to the share of that year's gain you'd actually realize — dividends and interest paid out, not appreciation you haven't sold. Enter the percentage of your gain that's realized each year: closer to 100% for a bond or high-dividend fund, closer to 0-20% for a low-turnover stock index fund. That realized share is taxed at your rate immediately; the rest keeps compounding untaxed until you eventually sell.\n\nThe tax-deferred account skips all of that. The full balance compounds every year with no annual tax bill, the same way a traditional 401(k) or IRA works. The tradeoff shows up at the end: the entire final balance, contributions and growth combined, is taxed once at your ordinary income tax rate when you withdraw it, the same way a 401(k) or traditional IRA withdrawal is taxed.\n\nBoth sides of this calculator use the SAME tax rate, on purpose. That isolates the one variable that actually matters here — timing. Tax-deferred growth usually wins specifically because untaxed money compounds faster than money that gets taxed away a little at a time, not because of a rate difference. In practice, long-term capital gains and qualified dividends often get a lower rate than ordinary income, which would narrow the gap in the taxable account's favor — this calculator doesn't model that separately, so treat the deferred account's advantage here as an upper-bound estimate.",
    faqs: [
      {
        question: "Is a tax-deferred account always better than a taxable account?",
        answer:
          "Not always, but it usually grows to a larger balance for the same return and tax rate, because untaxed money compounds faster than money that loses a slice to tax every year. A taxable account can still make sense for money you need before retirement age, since a 401(k) or traditional IRA charges an early-withdrawal penalty on top of ordinary income tax if you pull money out before 59½.",
      },
      {
        question: "What does 'percent realized' mean in this calculator?",
        answer:
          "It's the share of a taxable account's annual gain that actually gets taxed that year, like dividends or interest paid out to you. The rest of the gain is unrealized appreciation — the investment is worth more, but you haven't sold it, so nothing is taxed yet. A high-dividend or bond fund realizes most of its gain every year; a low-turnover stock index fund realizes very little until you sell.",
      },
      {
        question: "Why does the tax-deferred account still get taxed at the end?",
        answer:
          "Because a traditional 401(k) or IRA was never taxed going in or during the growth years, the IRS taxes the entire withdrawal as ordinary income. That's different from a Roth account, which is taxed up front so withdrawals in retirement are tax-free. This calculator models the traditional (pre-tax) version specifically.",
      },
      {
        question: "Does this calculator account for the lower long-term capital gains rate?",
        answer:
          "No, it uses one tax rate for both accounts to isolate the effect of tax timing. In reality, long-term capital gains and qualified dividends are often taxed at a lower rate than ordinary income, which would shrink the taxable account's disadvantage shown here. Treat the tax-deferred account's edge in this calculator as a reasonable upper-bound estimate, not an exact prediction.",
      },
      {
        question: "Should I max out a 401(k) before investing in a taxable brokerage account?",
        answer:
          "Most financial planners suggest capturing any employer 401(k) match first, since that's an immediate guaranteed return, then weighing a taxable account against further tax-advantaged contributions based on when you'll need the money. See our [401(k) vs. brokerage account comparison](/compare/401k-vs-brokerage-account/) for the full tradeoff, including access before retirement age.",
      },
      {
        question: "What's the difference between tax-deferred and tax-exempt?",
        answer:
          "Tax-deferred means the tax bill is postponed, not eliminated: a traditional 401(k) or IRA skips tax on the way in and during growth, then the IRS taxes the full withdrawal as ordinary income later. Tax-exempt means the growth is never taxed again once it's in the account: a Roth IRA is funded with money you've already paid tax on, so qualified withdrawals in retirement owe nothing further. This calculator models the taxable-vs-tax-deferred pairing only; run the numbers for the tax-exempt side with the [Roth IRA calculator](/investing/roth-ira-calculator/).",
      },
      {
        question: "How do taxable, tax-deferred, and tax-exempt accounts compare side by side?",
        answer:
          "Taxable, tax-deferred, and tax-exempt describe when the IRS takes its cut, not whether it does. A taxable brokerage account is taxed annually on realized gains, dividends, and interest, and again when you eventually sell. A tax-deferred account (traditional 401(k)/IRA) owes nothing until withdrawal, then the entire amount is taxed as ordinary income. A tax-exempt account (Roth IRA) is taxed once, up front, and qualified withdrawals afterward are tax-free. For the same contribution and return, tax-exempt and tax-deferred accounts usually end up close in after-tax value when your tax rate stays flat; tax-exempt pulls ahead if your tax rate is higher in retirement than it is now, and tax-deferred pulls ahead if it's lower. Only a few accounts qualify as tax-exempt, and our guide to [tax-free retirement accounts](/guides/tax-free-retirement-account/) names them and explains which products only borrow the label.",
      },
    ],
    sources: [
      { label: "IRS — Retirement Topics: Tax on Early Distributions", url: "https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-tax-on-early-distributions" },
      { label: "IRS — Topic no. 409, Capital Gains and Losses", url: "https://www.irs.gov/taxtopics/tc409" },
      { label: "IRS — Publication 550, Investment Income and Expenses (dividends and interest)", url: "https://www.irs.gov/publications/p550" },
      { label: "IRS — Roth IRAs", url: "https://www.irs.gov/retirement-plans/roth-iras" },
    ],
    defaultPreset: {
      startingBalance: 10000,
      annualContribution: 6000,
      annualReturnPct: 7,
      years: 25,
      taxRatePct: 24,
      taxableSharePct: 30,
    },
  },
  // Credit card payoff — competitor-monitor pass (2026-08-12): the gap most "credit card payoff
  // calculator" tools leave out is the minimum-payment-only comparison. This one computes that path
  // automatically, using the greater-of-$25-or-1%-plus-interest formula behind the minimum-payment
  // warning box every card statement must show under Regulation Z, 12 CFR 1026.7(b)(12).
  {
    id: "credit-card-payoff",
    islandId: "credit-card-payoff",
    label: "Credit Card Payoff",
    navOrder: 20,
    metaTitle: "Credit Card Payoff Calculator: Time & Interest Cost",
    metaDescription:
      "Free credit card payoff calculator. See how long a balance takes to pay off and the interest it costs, versus paying only the minimum.",
    targetKeyword: "credit card payoff calculator",
    h1: "Credit Card Payoff Calculator",
    introText:
      "A credit card payoff calculator shows how long it will take to clear a balance and how much interest you'll pay, based on your APR and monthly payment. Enter your balance and APR in the calculator above, along with either a monthly payment or a target payoff date.\n\nFor example, a $6,000 balance at 24% APR, paid at $250 a month, is paid off in 34 months and costs $2,255.61 in interest. The calculator also automatically shows the minimum-payment-only path. With the same balance and rate, making minimum payments alone takes 252 months (about 21 years) and costs $10,886.92 in interest. That's over $8,600 more than the $250-a-month plan for the same starting balance.",
    howItWorks:
      "Interest on a credit card accrues on the remaining balance each month, then whatever you pay above that interest reduces the principal. The calculator repeats that month by month: it takes your balance and APR, applies one month of interest, subtracts your payment, and moves to the next month until the balance hits zero. That is the same mechanic behind every amortization schedule, just without a fixed loan term forcing the math.\n\nThe minimum-payment comparison uses the formula behind most major issuers' minimum-payment box: the greater of $25 or 1% of the balance plus that month's interest. Because that minimum is recalculated every month against a shrinking balance, the required minimum payment also shrinks over time, which is exactly why minimum-only payoff stretches out for years. The [Truth in Lending Act's Regulation Z](https://www.consumerfinance.gov/rules-policy/regulations/1026/7/) requires every statement to disclose an estimated payoff time at minimum payments for this reason, but the disclosure is usually a single line buried near the payment coupon. Running your own numbers above puts the full month-by-month comparison in front of you instead.\n\nIf you enter a target payoff date instead of a payment amount, the calculator solves the problem in reverse: it finds the fixed monthly payment that clears the balance by that date, using the same standard amortization formula lenders use for a fixed-term loan.\n\nPutting extra money toward the balance compounds because every dollar of principal you clear early stops accruing interest for every remaining month. On the $6,000-at-24%-APR example above, raising the payment from $250 to $300 a month, $50 more, cuts the payoff from 34 months to 26 months and drops total interest from $2,255.61 to $1,739.24, a savings of over $500 for an 8-month-shorter payoff. A biweekly schedule works the same way through a different mechanism: paying $125 every two weeks instead of $250 once a month adds up to 26 payments a year instead of 12 monthly payments, the equivalent of one extra full payment annually. On the same balance, that pattern pays it off in 30 months and costs $2,005.98 in interest. Enter whichever fixed payment you'd actually make (biweekly total, or your regular payment plus a lump sum) as the monthly payment above to see your own numbers. If you owe more than one balance, use the [debt payoff calculator for several balances](/debt-payoff-calculator/) to compare avalanche, snowball and minimum-only plans.",
    faqs: [
      {
        question: "How much interest will I pay on my credit card?",
        answer:
          "It depends on your balance, APR, and payment size. On a $6,000 balance at 24% APR, paying $250 a month costs $2,255.61 in total interest over 34 months. Enter your own numbers in the calculator above to see your exact figure. Even a $50 change in monthly payment can shift total interest by hundreds of dollars.",
      },
      {
        question: "How long does it take to pay off a credit card at the minimum payment?",
        answer:
          "Far longer than most cardholders expect, because the minimum payment shrinks as the balance does. A $6,000 balance at 24% APR paid at the typical minimum (the greater of $25 or 1% of the balance plus interest) takes about 252 months, roughly 21 years, and costs $10,886.92 in interest, nearly double the original balance.",
      },
      {
        question: "How much extra should I pay to get out of credit card debt faster?",
        answer:
          "Any amount above the minimum helps, but the payoff time drops fastest on the first extra dollars, since more of each payment starts going to principal instead of interest. Try a few payment amounts in the calculator above and compare the total interest column. The gap between $150 and $250 a month on a mid-size balance is often a difference of a year or more in payoff time.",
      },
      {
        question: "What is a good APR for a credit card?",
        answer:
          "Rewards and travel cards for excellent credit often carry APRs in the high teens to low twenties, while cards built for building or rebuilding credit run higher, sometimes above 25%. Whatever your card's stated APR is, enter it directly in the calculator above. The payoff math depends on your exact rate, not a category average.",
      },
      {
        question: "Should I pay off a credit card or save the money instead?",
        answer:
          "For most people, paying down a card with a double-digit APR beats saving the same money in an account earning a few percent, since the guaranteed 'return' of not paying that interest almost always outpaces a savings account's yield. The one exception is a fully-matched employer 401(k) contribution or a true emergency fund with zero cash cushion. Cover those first, then direct extra money at the card.",
      },
      {
        question: "Does this calculator account for new purchases on the card?",
        answer:
          "No. It assumes no new charges are added while you pay down the existing balance, which is the only way a payoff date is predictable. Adding new purchases resets the math: interest keeps accruing on a bigger balance, and the payoff date shown above no longer applies. If you're actively using the card, re-run the calculator with your current balance each time it changes meaningfully.",
      },
      {
        question: "Is a balance transfer or a personal loan better than just paying off the card directly?",
        answer:
          "Both can beat paying a high-APR card down directly if you qualify. A 0% intro APR balance transfer card eliminates interest for the promotional period, but only if you can clear the balance before it ends: see [how to choose a balance transfer credit card](/guides/how-to-choose-a-balance-transfer-credit-card/). A fixed-rate personal loan trades a variable, often-higher card APR for a fixed rate and a fixed end date; compare the two directly with the [personal loan calculator](/personal-loan/).",
      },
      {
        question: "What if I have more than one credit card to pay off?",
        answer:
          "Run each card through this calculator separately, then decide which one to attack first with any extra money once all the minimums are covered. The two standard orderings are the avalanche method, highest APR first, which minimizes total interest, and the snowball method, smallest balance first, which clears individual cards faster and can be easier to stick with. See [debt snowball vs. avalanche](/compare/debt-snowball-vs-avalanche/) for a full worked comparison of both orderings on the same set of balances.",
      },
    ],
    sources: [
      { label: "Consumer Financial Protection Bureau — Regulation Z, 12 CFR 1026.7(b)(12): Minimum payment disclosures", url: "https://www.consumerfinance.gov/rules-policy/regulations/1026/7/" },
      { label: "Consumer Financial Protection Bureau — What the payoff box on your credit card statement means", url: "https://www.consumerfinance.gov/ask-cfpb/a-box-on-my-credit-card-bill-says-that-i-will-pay-off-the-balance-in-three-years-if-i-pay-a-certain-amount-what-does-that-mean-do-i-have-to-pay-that-much-if-i-pay-that-much-and-make-new-purchases-will-i-still-owe-nothing-after-three-years-en-36/" },
      { label: "Federal Reserve — Consumer Credit (G.19), credit card interest rates", url: "https://www.federalreserve.gov/releases/g19/current/" },
    ],
    defaultPreset: {
      balance: 6000,
      aprPct: 24,
      mode: "payment",
      monthlyPayment: 250,
      targetMonths: 24,
    },
  },
  // HELOC calculator — keyword-gap-pass (2026-09-28): the equity limit (home value x lender CLTV cap,
  // less the mortgage) plus the draw-period vs repayment-period payment. Every rate, cap and term is a
  // user input. Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/).
  {
    id: "heloc-calculator",
    islandId: "heloc-calculator",
    label: "HELOC",
    navOrder: 38,
    metaTitle: "HELOC Calculator: Payments, Borrowing Limit & Interest",
    metaDescription:
      "Free HELOC calculator. Estimate your borrowing limit, interest-only draw payments, repayment amounts, and rate increase impact.",
    targetKeyword: "heloc calculator",
    h1: "HELOC Calculator",
    introText:
      "A home equity line of credit (HELOC) calculator shows how much borrowing power your home equity supports and what your monthly payment will be during both the draw and repayment periods. Enter your property value, remaining mortgage balance, the lender's combined loan-to-value (CLTV) limit, your planned draw, and your annual percentage rate (APR) in the tool above.\n\nFor example, consider a $400,000 home with a $250,000 mortgage balance and a lender combined loan-to-value cap of 85%. The most your equity supports is $90,000. If you draw $50,000 at 8.5% APR with a 10-year draw period and a 20-year repayment period, your combined loan-to-value after the draw is 75%. During the draw period, an interest-only payment is $354.17 a month, totaling $42,500 in interest over 10 years. In the repayment period, the monthly payment increases by $79.74 to $433.91, generating $54,138.79 in interest over 20 years. That brings the total interest across 30 years to $96,638.79.",
    howItWorks:
      "A home equity line of credit (HELOC) divides into two separate phases: a draw period and a repayment period. During the draw period, which is 10 years in the worked example, many HELOCs permit interest-only payments. In that scenario, your monthly payment covers only the interest that accrues on the balance. In many HELOCs, once the repayment period begins you repay both principal and interest across the remaining term, such as 20 years. Lenders set their own draw periods, repayment terms and fees, so check your lender's offer. If the draw period was interest-only, your monthly obligation rises because you are amortizing the full loan balance over a shorter window.\n\nYour borrowing limit depends on your home value, your current mortgage, and your lender's combined loan-to-value (CLTV) cap. The calculator finds your borrowing ceiling by multiplying your home value by the lender's CLTV cap, then subtracting your outstanding mortgage balance. In the worked example, an 85% cap on a $400,000 property allows up to $340,000 in total debt. Subtracting the $250,000 mortgage leaves a maximum credit line of $90,000. If you take out a $50,000 line, your combined loan debt reaches $300,000, which results in a 75% CLTV.\n\nYou can also select a principal-and-interest draw option, which pays down principal from the first month. Under this schedule, your monthly payment does not jump when repayment starts because you pay down principal from the first month. Paying principal and interest on a $50,000 draw over 30 years at 8.5% APR requires a level payment of $384.46 every month. That path results in $88,404.43 in total interest, compared to $96,638.79 on the interest-only draw path, saving over $8,200 in interest charges across the full term.\n\nThe calculator includes a rate-stress row to show the financial impact of higher interest rates. If your rate rises by 2 percentage points from 8.5% to 10.5% on that $50,000 balance, the monthly interest-only draw payment increases from $354.17 to $437.50, and the monthly repayment amount rises from $433.91 to $499.19. This tool assumes one lump-sum draw at the start, one fixed rate held for the entire term, no fees, no additional draws, and no rate caps. Many HELOCs carry variable rates in practice. The interest rate and CLTV limit in the tool are placeholders. They are not quotes, so replace them with your lender's stated terms.\n\nAccording to [IRS Publication 936](https://www.irs.gov/publications/p936) from the Internal Revenue Service (IRS), interest on home equity loans and lines of credit is deductible only if you use the borrowed funds to buy, build, or substantially improve the home securing the loan. The loan must also be secured by your main home or a second home and satisfy additional federal rules. Consult a qualified tax professional to evaluate your specific situation.",
    faqs: [
      {
        question: "How much can I borrow with a HELOC?",
        answer:
          "Your maximum borrowing line equals your home value multiplied by your lender's combined loan-to-value (CLTV) limit, minus your current mortgage balance. On a $400,000 property with an 85% cap and a $250,000 mortgage, the most you can borrow is $90,000. Lenders establish their own CLTV limits, so check with your lender for their exact caps.",
      },
      {
        question: "How is a HELOC payment calculated?",
        answer:
          "During an interest-only draw period, your monthly payment is calculated by applying your annual percentage rate (APR) to the drawn balance and dividing by 12. During the repayment period, the calculator uses a standard loan amortization formula over the remaining years to pay off both principal and interest. If you choose principal-and-interest payments from the start, the calculator amortizes the balance across the entire term.",
      },
      {
        question: "What is the difference between the draw period and the repayment period?",
        answer:
          "In many HELOCs the draw period is when you borrow against the line, and many agreements permit interest-only payments. In many HELOCs, once the repayment period begins you repay principal and interest each month until the full balance hits zero.",
      },
      {
        question: "Why does my HELOC payment go up when the repayment period starts?",
        answer:
          "Your payment rises because you must begin paying down loan principal in addition to interest. On an interest-only draw schedule, none of your previous payments reduced the loan balance. The remaining balance must now be fully amortized across the shorter repayment window.",
      },
      {
        question: "What is CLTV and why does it matter for a HELOC?",
        answer:
          "Combined loan-to-value (CLTV) is the percentage of your home value that is encumbered by all mortgage debt combined. It matters because your lender's CLTV cap multiplied by your home value, minus your existing mortgage balance, sets your maximum borrowing line. A lower mortgage balance or higher property appraisal creates more borrowing capacity.",
      },
      {
        question: "Is HELOC interest tax deductible?",
        answer:
          "Under Internal Revenue Service (IRS) Publication 936, HELOC interest is deductible only if the funds buy, build, or substantially improve the home securing the debt. The debt must also be secured by your primary or secondary residence and meet other requirements. Speak with a tax professional to determine if your expenses qualify.",
      },
      {
        question: "What happens to my HELOC payment if interest rates rise?",
        answer:
          "A higher interest rate increases your monthly payments during both phases. On a $50,000 balance, a 2-point increase from 8.5% to 10.5% raises an interest-only payment from $354.17 to $437.50 and the repayment payment from $433.91 to $499.19. Many lines carry variable rates, meaning your costs can change over time.",
      },
      {
        question: "Should I use a HELOC, a home equity loan, or a personal loan?",
        answer:
          "Lenders set their own interest rates, repayment terms, and fees for each product, so you should compare actual quotes. You can examine tradeoffs in our guide on [home equity loans vs personal loans](/compare/home-equity-loan-vs-personal-loan/) before deciding. You can also calculate alternative borrowing costs with our [personal loan calculator](/personal-loan/). For a fixed-rate lump sum, try our [home equity loan calculator](/home-equity-loan-calculator/).",
      },
    ],
    sources: [
      { label: "IRS — Publication 936, Home Mortgage Interest Deduction", url: "https://www.irs.gov/publications/p936" },
    ],
    updated: "2026-09-28",
    defaultPreset: {
      homeValue: 400000,
      mortgageBalance: 250000,
      maxCltvPct: 85,
      drawnBalance: 50000,
      aprPct: 8.5,
      drawYears: 10,
      repayYears: 20,
      drawPaymentType: "interest-only",
      stressPoints: 2,
    },
  },
  // Commercial mortgage calculator — keyword-gap-pass (2026-10-04): payment amortized over longer than the
  // term, balloon balance due at term end, DSCR / debt yield, optional interest-only period. Every rate,
  // LTV, term and DSCR minimum is a user input. Prose generated via scripts/lib/content_gen.py (meta
  // beside the draft in reports/keyword-gap-pass/2026-10-04/drafts/).
  {
    id: "commercial-mortgage-calculator",
    islandId: "commercial-mortgage-calculator",
    label: "Commercial Mortgage",
    navOrder: 39,
    metaTitle: "Commercial Mortgage Calculator: Payment & Balloon",
    metaDescription:
      "Commercial mortgage calculator. Estimate your monthly debt service, balloon payment, debt service coverage ratio (DSCR), and debt yield.",
    targetKeyword: "commercial mortgage calculator",
    h1: "Commercial Mortgage Calculator",
    introText:
      "A commercial mortgage calculator shows the monthly payment, the balloon balance due when the term ends, and how property income covers annual debt service.\n\nFor example, purchase a $1,000,000 property with a 75% loan-to-value (LTV) ratio. The loan amount is $750,000, and the down payment is $250,000. Apply a 7% interest rate (APR) over a 25-year amortization schedule with a 10-year loan term. The monthly principal-and-interest payment is $5,300.84, which equals $63,610.13 in annual debt service. Over the 10-year term, principal paid down equals $160,249.53, while total interest reaches $475,851.75. When the 10-year term ends, the remaining balloon balance owed is $589,750.47. If the property generates $100,000 in net operating income (NOI), the debt service coverage ratio (DSCR) is 1.57x, and the debt yield is 13.3%.",
    howItWorks:
      "Many commercial loans feature an amortization schedule that runs longer than the loan term itself. In the example above, payments spread across a 25-year amortization schedule, yet the loan term lasts 10 years. Because the loan term concludes before the full schedule completes, regular monthly payments do not retire all of the principal. The remaining balance comes due as a lump sum known as a balloon payment. With an initial loan of $750,000, principal reduction over 10 years totals $160,249.53. That leaves a balloon balance of $589,750.47 owed at maturity. Many borrowers refinance the balance or sell the property before the term ends.\n\nLenders evaluate loan eligibility by qualifying the property on its income, not only on the borrower's personal income. The primary metric for this evaluation is the debt service coverage ratio (DSCR). The calculator finds DSCR by dividing annual net operating income (NOI) by annual debt service. With $100,000 in NOI and $63,610.13 in annual payments, coverage comes to 1.57x. A companion metric is debt yield, calculated as NOI divided by loan amount. For this $750,000 debt, debt yield is 13.3%. Lenders define NOI, DSCR, and debt yield in their own way, and each institution sets its own requirements. If a lender requires a minimum DSCR of 1.25x on that $100,000 NOI, the calculator determines the largest loan that specific coverage test supports. At a 7% rate and 25-year amortization, that maximum loan is $943,246.02. This figure represents a coverage limit, which functions alongside separate lender limits such as the maximum LTV ratio.\n\nAdding an interest-only period lowers initial cash outflows while shifting more principal repayment into the final balloon. Consider the same $750,000 loan balance structured at 7% APR. With a 2-year interest-only period, monthly payments start at $4,375.00 for the first 24 months. After that period, monthly principal-and-interest payments adjust to $5,300.84. Because no principal is retired during the opening 2 years, total interest paid over the 10-year term rises to $495,188.92. The balloon balance due at the end of the 10-year term increases to $631,307.89. Amortization is counted from the end of any interest-only period. For a deeper breakdown of coverage tests and balloon mechanics, read our [guide to commercial mortgage calculations](/guides/commercial-mortgage-calculator-explained/). You can also evaluate property returns directly with our [cap rate calculator](/real-estate/cap-rate-calculator/).\n\nInterest rate changes alter both the monthly obligation and the property coverage margin. If the rate rises to 8% with all other terms unchanged, the monthly payment increases to $5,788.62. With higher debt service against the same $100,000 NOI, the DSCR falls to 1.44x. At maturity, the balloon balance due reaches $605,724.80. Missing payments on a commercial mortgage can lead to foreclosure on the property.\n\nThe calculator models figures under specific baseline assumptions. It assumes a fixed interest rate across the whole term, regular monthly payments, and no additional fees, reserves, prepayment charges, property taxes, or hazard insurance. The DSCR calculation uses the amortizing payment amount. The rate, LTV, term and minimum DSCR in the calculator are placeholders, not quotes. Replace them with the figures in your lender's term sheet.",
    faqs: [
      {
        question: "How is a commercial mortgage payment calculated?",
        answer:
          "The monthly payment is calculated using standard loan amortization formulas based on the loan balance, interest rate, and amortization length. When an interest-only period applies, the initial payment covers only monthly accrued interest. After an interest-only window closes, the amortization period is counted from the end of the interest-only period.",
      },
      {
        question: "What is a balloon payment on a commercial mortgage?",
        answer:
          "A balloon payment is the remaining principal balance due in full when a loan term ends before the full amortization schedule runs out. Because many commercial loans use an amortization period longer than the term, regular payments leave an unpaid balance at maturity. Many borrowers refinance the balance or sell the property.",
      },
      {
        question: "What is DSCR and how do lenders use it?",
        answer:
          "Debt service coverage ratio (DSCR) is annual net operating income divided by annual debt service. Lenders use DSCR to qualify the property on its income, not only on the borrower's personal income. Lenders set their own minimum DSCR thresholds.",
      },
      {
        question: "How much commercial mortgage can I afford?",
        answer:
          "Affordability depends on the net operating income generated by the property, the lender's minimum DSCR, and maximum LTV limits. A higher net income supports greater debt service, while higher interest rates reduce the supported loan size. Enter your property's net income and target terms into the calculator above to see the maximum loan size based on debt service coverage.",
      },
      {
        question: "What is debt yield?",
        answer:
          "Debt yield is the property's annual net operating income divided by the total loan amount, expressed as a percentage. In the calculator's worked example, $100,000 in NOI divided by a $750,000 loan results in a 13.3% debt yield. Lenders define debt yield in their own way.",
      },
      {
        question: "What does an interest-only period do to a commercial loan?",
        answer:
          "An interest-only period reduces required payments early in the loan by postponing principal repayment. Because the principal balance remains unchanged during those years, total interest paid across the term increases. The balloon balance due at the end of the term is also larger.",
      },
      {
        question: "How is a commercial mortgage different from a residential mortgage?",
        answer:
          "Many commercial loans feature terms shorter than their amortization schedules, creating a balloon balance at maturity. Commercial lenders also underwrite on property income using DSCR alongside borrower qualifications. You can evaluate residential financing using our [home mortgage calculator](/mortgage/).",
      },
      {
        question: "Should I use a commercial mortgage or a home equity line to buy property?",
        answer:
          "Lenders set their own rates, terms and fees for each product, so compare actual lender offers directly. Review borrowing details on our [HELOC calculator](/heloc-calculator/) and our [guide to commercial mortgage calculations](/guides/commercial-mortgage-calculator-explained/).",
      },
    ],
    updated: "2026-10-04",
    defaultPreset: {
      propertyValue: 1000000,
      ltvPct: 75,
      aprPct: 7,
      amortYears: 25,
      termYears: 10,
      ioYears: 0,
      noi: 100000,
      minDscr: 1.25,
    },
  },
  // CD calculator — autocomplete-pass (2026-10-07): maturity balance at an APY, interest after tax, and an early-withdrawal penalty entered as months of interest. Every rate, term, tax rate and penalty length is a user input. Prose generated via scripts/lib/content_gen.py (meta beside the draft in
  // reports/autocomplete-pass/2026-10-07/drafts/).
  {
    id: "cd-calculator",
    islandId: "cd-calculator",
    label: "CD Calculator",
    navOrder: 40,
    metaTitle: "CD Calculator: Maturity Value & Interest",
    metaDescription:
      "Free CD calculator. See your certificate of deposit balance at maturity, interest earned, after-tax total, and early withdrawal penalty.",
    targetKeyword: "cd calculator",
    h1: "CD Calculator",
    introText:
      "A CD calculator shows the final balance and total interest earned on a certificate of deposit based on your deposit, rate, and term.\n\nFor example, take a $10,000 deposit at a 4.5% APY for 12 months. That balance reaches $10,450.00 at maturity, producing $450.00 in total interest. At a 22% tax rate, the interest after tax comes to $351.00. That return averages $37.50 in monthly earnings across the full term.",
    howItWorks:
      "Interest on a certificate of deposit compounds over the term, and the annual percentage yield already accounts for that compounding. To find the balance at maturity, the tool multiplies the starting deposit by one plus the APY raised to the number of years. Take a $10,000 deposit at a 4.5% APY for 12 months. That formula delivers a maturity balance of $10,450.00 and $450.00 in interest. Hold that same deposit at the same APY for 60 months, and the balance grows to $12,461.82. That 60-month term earns $2,461.82 in total interest, showing how compounding builds earnings over longer holding periods.\n\nTaxes reduce the dollar amount you keep once the term finishes. The calculator applies one flat tax rate directly to the total interest earned over the holding period. On the 12-month example with $450.00 in total interest, applying a 22% tax rate leaves $351.00 after taxes. Because the calculator uses a single flat rate, it shows an estimate rather than an exact filing result. You can read about how tax rules treat these accounts in our guide on [is savings and cd interest taxable](/guides/is-savings-and-cd-interest-taxable/).\n\nCashing out before maturity triggers a fee that lowers your final payout. The calculator models this fee as a set number of months of interest on the initial deposit at the chosen APY. Imagine withdrawing the 12-month CD at month 6 with a penalty equal to 3 months of interest. The accrued interest by month 6 is $222.52, while the penalty costs $112.50. That early exit leaves a net balance received of $10,110.02, which represents a net gain of $110.02 above the original deposit. Because banks calculate penalties differently, check the exact terms on your agreement before requesting funds.\n\nComparing certificates of deposit requires matching annual percentage yields across identical terms. Comparing offers across different durations can obscure the actual dollar return, because longer durations give funds more time to compound. You can review alternative cash vehicles in our guides on [CD vs money market accounts](/compare/cd-vs-money-market/) and [CD vs Treasury bills](/compare/cd-vs-treasury-bill/).\n\nEvery calculation relies on several core assumptions. The tool assumes the APY stays fixed for the entire term, with no additional deposits added along the way. The penalty calculation assumes a simple deduction of interest months from the balance, though some institutions apply different methods. The APY, tax rate and penalty in the calculator are placeholders, not quotes. Replace them with the figures in your bank's CD disclosure.",
    faqs: [
      {
        question: "How do you calculate CD interest?",
        answer:
          "The calculator multiplies the deposit by one plus the APY raised to the number of years. On a $10,000 deposit at 4.5% APY, 12 months yields $450.00 in total interest. Subtracting the initial principal from the final maturity figure gives the exact dollar return.",
      },
      {
        question: "How much does a $10,000 CD earn?",
        answer:
          "At a 4.5% APY, a $10,000 deposit earns $450.00 after 12 months. Held for 60 months at the same APY, it earns $2,461.82. The exact dollar gain depends on your term and the stated annual percentage yield.",
      },
      {
        question: "What is the difference between APY and interest rate on a CD?",
        answer:
          "The annual percentage yield includes the effect of compounding over the year. A plain interest rate reflects only the base rate before compounding occurs. Because APY captures compounding, it represents the accurate annual metric for comparing returns. If a CD lists only a stated rate and a compounding schedule, convert it with the [APY calculator](/apy-calculator/) before you enter it here.",
      },
      {
        question: "Is CD interest taxable?",
        answer:
          "CD interest is generally taxed as ordinary income. A flat tax rate reduces the total dollars you keep at maturity, as explained in our guide on [is savings and cd interest taxable](/guides/is-savings-and-cd-interest-taxable/). Enter your estimated rate in the tool to view your post-tax return.",
      },
      {
        question: "What happens if I withdraw from a CD early?",
        answer:
          "Banks charge an early withdrawal penalty that reduces your accrued earnings. Say a 12-month certificate is pulled at month 6 with a 3-month interest penalty. The penalty costs $112.50. That deduction leaves $10,110.02 from an initial $10,000 deposit.",
      },
      {
        question: "Does a longer CD term always earn more?",
        answer:
          "A longer term earns more total dollars only when the APY remains the same. A 12-month term at 4.5% APY earns $450.00, whereas a 60-month term earns $2,461.82. However, banks set a different APY for each term.",
      },
      {
        question: "How is a CD different from a money market account?",
        answer:
          "A certificate of deposit commits your cash for a fixed term, whereas money market accounts provide ongoing access. The two products differ in terms and access rules, so compare actual offers directly. Review our guide on [CD vs money market accounts](/compare/cd-vs-money-market/) for details.",
      },
      {
        question: "How does a CD compare with a Treasury bill?",
        answer:
          "Certificates of deposit and Treasury bills differ in their structure, rules, and access terms. Review current offers across both options to see which matches your holding timeframe. You can read our detailed side-by-side comparison in [CD vs Treasury bills](/compare/cd-vs-treasury-bill/).",
      },
    ],
    updated: "2026-10-14",
    defaultPreset: { deposit: 10000, apyPct: 4.5, termMonths: 12, taxRatePct: 22, penaltyMonths: 3, withdrawMonth: 6 },
  },
  // Emergency fund calculator — autocomplete-pass (2026-10-07): target from essential monthly bills times a chosen number of months, the gap, and time to goal. The months to cover is a user input, not a recommendation. Prose generated via scripts/lib/content_gen.py (meta beside the draft in
  // reports/autocomplete-pass/2026-10-07/drafts/).
  {
    id: "emergency-fund-calculator",
    islandId: "emergency-fund-calculator",
    label: "Emergency Fund",
    navOrder: 41,
    metaTitle: "Emergency Fund Calculator: Target and Timeline",
    metaDescription:
      "Free emergency fund calculator. Turn essential monthly costs into a savings target, check your progress, and see how long it takes to save.",
    targetKeyword: "emergency fund calculator",
    h1: "Emergency Fund Calculator",
    introText:
      "An emergency fund calculator turns your essential monthly bills and the number of months you choose into a savings target. Enter your must-pay expenses across the seven categories, the months you want covered, your current savings, your planned deposit, and an optional savings yield in the calculator above.\n\nFor example, monthly essential costs of $3,000 covered for 6 months create an emergency fund target of $18,000. If you have $3,000 saved so far, that balance covers 1.0 month of bills. The remaining gap is $15,000 to save. Adding a deposit of $400 a month with no yield reaches that target in 38 months, or 3 years 2 months. If your goal is to finish saving within 12 months with no yield, the required monthly deposit is $1,250.",
    howItWorks:
      "An emergency fund target starts from essential expenses rather than your take-home pay, because your required spending drops when non-essential purchases stop. The calculator tallies seven monthly bills that continue even after a job loss: rent or mortgage, food, utilities, insurance, minimum debt payments, transportation, and other must-pay costs. In the worked example, monthly essentials total $3,000. That includes rent or mortgage of $1,500 and food of $500. It also includes utilities of $250 and insurance of $200. The remaining costs in that total are minimum debt payments of $250, transportation of $200, and other must-pay costs of $100. Discretionary spending is left out because those purchases pause during an emergency.\n\nThe calculator takes that monthly essentials figure and multiplies it by the number of months you select to find your savings target. Choosing 6 months against the $3,000 monthly total produces a target of $18,000. It then compares that target to your current balance to determine your remaining gap and your current safety cushion. With $3,000 saved so far, you currently cover 1.0 month of essential expenses. That leaves an amount still to save of $15,000 to reach the full target. You can review your regular spending with the [budget calculator](/budget/) to identify where your must-pay bills currently stand.\n\nTo map your path toward the goal, the tool calculates both your estimated completion timeline and an accelerated option. If you deposit $400 a month with no yield, closing the $15,000 gap takes 38 months. That equals 3 years 2 months of steady saving. The tool also provides a fixed 12-month comparison row. Reaching that same target in 12 months with no yield requires a deposit of $1,250 a month. Tracking both figures shows how adjusting your monthly contribution shifts your finish date.\n\nAdding an optional savings yield shortens the time needed to reach your goal. The calculator compounds interest monthly and applies that return directly to your growing balance. Because the earned interest contributes to the balance alongside your deposits, a higher yield trims the number of months required to finish saving. The tool allows you to enter any annual percentage yield to model how interest changes your timeline. If you want to compare fixed-rate options for holding cash, run potential terms through the [CD calculator](/cd-calculator/).\n\nThe calculations rely on a few steady assumptions. The tool assumes your monthly essential spending remains constant and that you make the same deposit each month. It also assumes that any entered yield compounds monthly without changes to interest rates or inflation over time. The 6 months shown in the tool is an adjustable placeholder rather than a recommendation. The right cushion depends on your household, job stability, and health. For details on how to choose your number of months, visit our guide on [how much emergency fund you need](/guides/how-much-emergency-fund/).",
    faqs: [
      {
        question: "How much emergency fund do I need?",
        answer:
          "The target depends on your own monthly essential costs and the number of months you choose to cover. In our worked example, essential bills of $3,000 a month covered for 6 months create a target of $18,000. Read our guide on [how much emergency fund you need](/guides/how-much-emergency-fund/) to decide what cushion fits your household.",
      },
      {
        question: "What counts as an essential expense?",
        answer:
          "Essential expenses are the bills that continue after an income disruption or job loss. These include housing, groceries, utilities, insurance, transportation, minimum debt payments, and other unavoidable obligations. Discretionary spending on dining out, entertainment, and non-essential shopping is excluded from this target.",
      },
      {
        question: "Should the target be based on income or expenses?",
        answer:
          "The target is built from essential expenses rather than income. When pay stops, only mandatory bills continue, so replacing your full gross or take-home pay is unnecessary. The calculator focuses strictly on the must-pay costs required to keep your household running.",
      },
      {
        question: "How long does it take to build an emergency fund?",
        answer:
          "Your timeline depends on the gap between your current savings and your target, along with your monthly deposit. In the worked example, closing a $15,000 gap with deposits of $400 a month takes 38 months. Increasing that deposit to $1,250 a month reaches the target in 12 months.",
      },
      {
        question: "Where should I keep my emergency fund?",
        answer:
          "Most people look for an account that is easy to reach quickly and does not lose value when financial markets drop. You can explore how fixed-rate options grow over time using the [CD calculator](/cd-calculator/).",
      },
      {
        question: "Should I pay off debt or build an emergency fund first?",
        answer:
          "Both orders are common approaches. Deciding between them depends on the interest rate on your debt and how stable your income is. Review the tradeoffs in our guide on [how to pay off debt](/guides/how-to-pay-off-debt/) before choosing which goal to fund first.",
      },
      {
        question: "What is the difference between a sinking fund and an emergency fund?",
        answer:
          "An emergency fund covers unexpected disruptions, such as a sudden job loss or an urgent unplanned bill. A sinking fund sets aside money for a known future expense, like planned car maintenance or an annual insurance premium. See our breakdown of [sinking funds vs. emergency funds](/compare/sinking-fund-vs-emergency-fund/) to separate the two.",
      },
      {
        question: "Should I include my minimum debt payments?",
        answer:
          "Yes, because minimum debt payments continue even after a job loss. In the worked example, minimum debt payments account for $250 of the $3,000 monthly essential costs. Leaving them out would leave your emergency target short of your actual ongoing obligations.",
      },
    ],
    updated: "2026-10-07",
    defaultPreset: { housing: 1500, food: 500, utilities: 250, insurance: 200, debtMinimums: 250, transport: 200, other: 100, targetMonths: 6, currentSavings: 3000, monthlyDeposit: 400, apyPct: 0 },
  },
  // Debt consolidation calculator — autocomplete-pass (2026-10-07): up to four debts played forward at today's payments against one new fixed-rate loan with the origination fee taken from the proceeds. Every balance, rate, payment, term and fee is a user input. Prose generated via scripts/lib/content_gen.py (meta beside the draft in
  // reports/autocomplete-pass/2026-10-07/drafts/).
  {
    id: "debt-consolidation-calculator",
    islandId: "debt-consolidation-calculator",
    label: "Debt Consolidation",
    navOrder: 42,
    metaTitle: "Debt Consolidation Calculator: Compare Interest & Payments",
    metaDescription:
      "Free debt consolidation calculator. Compare your current payments and interest against a new consolidation loan to see whether you save money after fees.",
    targetKeyword: "debt consolidation calculator",
    h1: "Debt Consolidation Calculator",
    introText:
      "A debt consolidation calculator shows whether replacing multiple existing balances with one fixed-rate loan lowers your monthly payment and your total interest after fees.\n\nFor example, take three debts. The first is $8,000 at 24% annual percentage rate (APR), paid at $250 a month. The second is $5,000 at 19% APR, paid at $150 a month. The third is $3,000 at 29% APR, paid at $100 a month. Together, those balances total $16,000 and require $500 a month in payments. Keeping those debts as they are takes 55 months to clear the last balance and costs $9,469.39 in interest. Now take a 48-month consolidation loan at 12% APR with a 3% origination fee. It produces a $434.37 monthly payment. That payment is $65.63 less each month, and consolidating costs $4,619.50 less overall once the fee is counted.",
    howItWorks:
      "The calculator starts by simulating each current debt separately. Every month, interest accrues on each remaining balance, and your payment reduces the principal after interest is covered. The tool projects this month by month until every balance reaches zero, assuming you make the exact payments you entered. In our worked example, clearing the final debt takes 55 months, which is 4 years 7 months. Across all three accounts, total interest reaches $9,469.39. If a payment is no larger than the monthly interest, the balance never reaches zero, and the tool flags that debt.\n\nNext, the calculator sizes the proposed consolidation loan. In this tool the fee is taken out of the loan proceeds, so the new loan is sized to cover the balances plus the fee. On a $16,000 total balance with a 3% origination fee, the fee comes out to $494.85. That puts the total borrowed amount at $16,494.85. Using that balance, the tool amortizes the debt over a 48-month term at 12% APR. This gives a monthly payment of $434.37, which is $65.63 lower each month than the combined $500 payment made today.\n\nThe tool then balances total borrowing costs between the two paths. The new loan generates $4,355.04 in total interest over its term. Adding the $494.85 origination fee brings total borrowing costs to $4,849.89. Compared to the $9,469.39 in interest from keeping the individual balances, the consolidation path costs $4,619.50 less. This cost difference accounts for the entire borrowing period and reflects the net interest saved after absorbing the upfront fee into the loan balance.\n\nA lower monthly payment does not automatically mean a loan is cheaper overall. Monthly payments drop when you secure a lower APR, but they also drop if you extend repayment across a longer term. A stretched timeline can cause total interest to rise even when your monthly bill decreases. You need to inspect both the monthly payment change and total interest costs rather than relying only on the immediate cash-flow relief.\n\nAll calculations rely on fixed rates and assume no new borrowing occurs on paid-off accounts. Consolidating does not erase the debt, and charging new purchases onto cleared cards can rebuild the original balances. The tool also assumes you continue making today's stated payments on your existing accounts without change. Rates, fees, and eligibility are set by each lender, meaning the rates, terms, and fee percentages entered in the tool serve as placeholders rather than guaranteed quotes.",
    faqs: [
      {
        question: "Does debt consolidation save money?",
        answer:
          "It can, but only when the new loan costs less in total, not just per month. In our example, keeping three debts costs $9,469.39 in interest over 55 months. Consolidating with a 48-month loan costs $4,849.89 in combined interest and fees. That saves $4,619.50 overall.",
      },
      {
        question: "How does a debt consolidation loan work?",
        answer:
          "A lender issues a single fixed-rate loan large enough to pay off your individual balances. You use those loan proceeds to clear the accounts, leaving you with one monthly payment over a fixed term. You can test potential borrowing rates using our [personal loan calculator](/personal-loan/).",
      },
      {
        question: "How is the new loan amount calculated?",
        answer:
          "The calculator sums your existing balances to find the net payoff amount needed. It then adds the origination fee percentage to that principal so the proceeds fully cover the original debts. On a $16,000 balance with a 3% fee, the total loan amount becomes $16,494.85.",
      },
      {
        question: "Does an origination fee change the math?",
        answer:
          "Yes, an origination fee raises the loan amount and the overall cost of borrowing. In our example, the 3% fee adds $494.85 to the balance. Consolidating still costs $4,619.50 less once the fee is counted, but you must factor that cost into the net comparison.",
      },
      {
        question: "Is a lower monthly payment always better?",
        answer:
          "No, because a lower payment can result from stretching the debt across a longer term rather than securing a lower interest rate. A longer repayment window can lead to higher overall borrowing costs. You should always evaluate total interest alongside the monthly payment.",
      },
      {
        question: "What debts can you consolidate?",
        answer:
          "Credit cards and personal loans are two general kinds of debt a consolidation loan may cover. Each lender sets its own policies and decides which debts are eligible for consolidation. Check specific lender terms before applying.",
      },
      {
        question: "What is the difference between debt consolidation and a balance transfer?",
        answer:
          "A debt consolidation loan is an installment loan with a fixed repayment term and interest rate. A balance transfer moves card balances onto a single credit card, often with a temporary introductory rate. Learn more about evaluating transfer terms in our guide on [how to choose a balance transfer credit card](/guides/how-to-choose-a-balance-transfer-credit-card/).",
      },
      {
        question: "Should I consolidate or use the snowball or avalanche method?",
        answer:
          "Consolidation replaces multiple accounts with one payment, while the snowball and avalanche methods organize your existing payments without opening a new loan. Snowball clears the smallest balance first, while avalanche targets the highest APR first. You can compare both acceleration strategies in our [debt snowball vs. avalanche](/compare/debt-snowball-vs-avalanche/) guide.",
      },
    ],
    updated: "2026-10-07",
    defaultPreset: { debts: [{ balance: 8000, aprPct: 24, payment: 250 }, { balance: 5000, aprPct: 19, payment: 150 }, { balance: 3000, aprPct: 29, payment: 100 }, { balance: 0, aprPct: 0, payment: 0 }], newAprPct: 12, newTermMonths: 48, feePct: 3 },
  },
  // Inflation calculator — keyword-gap-pass (2026-10-11). Prose generated via scripts/lib/content_gen.py (meta beside the draft in
  // reports/keyword-gap-pass/2026-10-11/drafts/). The rate / return inputs are the reader's; none is built in.
  {
    id: "inflation-calculator",
    islandId: "inflation-calculator",
    label: "Inflation",
    navOrder: 44,
    metaTitle: "Inflation Calculator: Future Cost and Buying Power",
    metaDescription:
      "Free inflation calculator. See what an amount of money will cost or buy in future years at the inflation rate you choose, plus your real return after inflation.",
    targetKeyword: "inflation calculator",
    h1: "Inflation Calculator",
    introText:
      "An inflation calculator shows what an amount of money will cost or buy in the future at an average annual inflation rate you choose. Enter an amount in today's dollars, a number of years, and an inflation rate in the calculator above. You can also add an optional annual return if the money is invested. The tool has no historical price data built in. For measured price changes, use the [Consumer Price Index (CPI) data from the Bureau of Labor Statistics (BLS)](https://www.bls.gov/cpi/).\n\nFor example, enter $10,000, a 3% inflation rate, and 10 years. The same purchases then cost $13,439. Held unchanged, the $10,000 buys only what $7,441 buys today. That is a 25.6% loss of buying power. Kept as cash, the money has a real return of -2.91% a year. Add a 5% annual return and the real return after inflation becomes 1.94% a year. The balance grows to $16,289, which is worth $12,121 in today's dollars.",
    howItWorks:
      "The calculator takes an amount in today's dollars and raises the price of what it buys by your inflation rate, compounded once a year for the number of years you enter. The formula is future cost = amount x (1 + inflation)^years. Enter $10,000, a 3% rate, and 10 years. The same purchases then cost $13,439 at the end of the period.\n\nBuying power uses the same math in reverse. The calculator divides your amount by (1 + inflation)^years to show what it will buy later, measured in today's dollars. With the same inputs, $10,000 held unchanged buys what $7,441 buys today, a 25.6% loss of buying power. The calculator also reports how long buying power takes to halve, using ln 2 / ln(1 + inflation), which comes to about 23.4 years at 3%.\n\nReal return is what money earns each year after inflation is taken out, and the calculator computes it as (1 + nominal return) / (1 + inflation) - 1. Held as cash at 0%, the money has a real return of -2.91% a year against 3% inflation. At a 5% annual return, the real return rises to 1.94% a year. The $10,000 then grows to $16,289 in future dollars, which is worth $12,121 in today's dollars. Compare that $12,121 with the $7,441 the same money buys after sitting as cash.\n\nThe inflation rate is an input because one rate cannot describe every year or every budget. Real inflation changes from year to year, and the prices of different things rise at different speeds. The 3% in the tool is a placeholder for you to replace, so run several rates and watch how far the future cost and real return move. Measured price changes come from the CPI program the BLS publishes, and this calculator does not include that data.\n\nThe calculator assumes one steady inflation rate in every year of the period. It does not model taxes or fees on the return, so the ending balance and the real return are both shown before those costs. To work out a return figure first, use the [compound interest calculator](/investing/compound-interest-calculator/), the [high-yield savings calculator](/investing/high-yield-savings-calculator/), or the [CD calculator](/cd-calculator/), then enter that rate here to see what it earns after inflation. Skip this future-cost tool when you want past prices, and use the [historical inflation calculator](/inflation-calculator/historical-inflation-calculator/) instead, because this tool has no historical data.",
    faqs: [
      {
        question: "How do I calculate the effect of inflation on money?",
        answer:
          "Multiply the amount by (1 + inflation rate) raised to the number of years to get the future cost of the same purchases. Divide the amount by that same factor to see what it buys later in today's dollars. For example, enter $10,000 and 3% for 10 years in the calculator above. The future cost is $13,439, and the unchanged amount buys what $7,441 buys today.",
      },
      {
        question: "What is the formula for future cost with inflation?",
        answer:
          "Future cost equals the amount times (1 + inflation) raised to the number of years. In the formula the rate is written as a decimal, so 3% becomes 0.03, while the calculator takes it as a percent. Applied to $10,000 over 10 years, the formula gives $13,439.",
      },
      {
        question: "What inflation rate should I enter?",
        answer:
          "The calculator does not pick a rate for you. The 3% in the tool is a placeholder, and you can test several rates to see how much the future cost and buying power change. For measured price changes, use the [Consumer Price Index data from the Bureau of Labor Statistics](https://www.bls.gov/cpi/).",
      },
      {
        question: "What does real return mean?",
        answer:
          "Real return is the yearly growth of your money after inflation is removed. The calculator uses (1 + nominal return) / (1 + inflation) - 1. A 5% return with 3% inflation gives a real return of 1.94% a year. For a second explanation, read the [real rate of return entry on Investor.gov](https://www.investor.gov/introduction-investing/investing-basics/glossary/real-rate-return), the investor site of the Securities and Exchange Commission (SEC).",
      },
      {
        question: "Why does money held as cash lose value?",
        answer:
          "Cash in this calculator earns 0%, so prices rise each year while the balance stays the same. At 3% inflation, cash has a real return of -2.91% a year. Over 10 years, $10,000 held as cash buys what $7,441 buys today. That is 25.6% less buying power.",
      },
      {
        question: "How long does it take for inflation to halve my buying power?",
        answer:
          "At 3% inflation, buying power halves in about 23.4 years. The calculator finds this with ln 2 / ln(1 + inflation).",
      },
      {
        question: "Does this calculator use historical CPI data?",
        answer:
          "No. The calculator has no historical CPI data built in, so you supply the inflation rate yourself. Measured price changes are published by the [Bureau of Labor Statistics CPI program](https://www.bls.gov/cpi/).",
      },
      {
        question: "Can I use this for retirement planning?",
        answer:
          "It covers one part of retirement planning. The calculator shows how a fixed amount loses buying power over a retirement-length horizon at the rate you enter, and the optional return shows the ending balance in today's dollars. It does not model taxes, fees, withdrawals, or a rate that changes over time. For a full projection, use the [retirement planning pages](/retirement/).",
      },
    ],
    sources: [
      { label: "Bureau of Labor Statistics: Consumer Price Index", url: "https://www.bls.gov/cpi/" },
      { label: "Investor.gov (SEC): Inflation", url: "https://www.investor.gov/introduction-investing/investing-basics/glossary/inflation" },
    ],
    updated: "2026-12-09",
    published: "2026-11-04",
    defaultPreset: {"amount": 10000, "years": 10, "inflationPct": 3, "nominalReturnPct": 0},
  },
  // Expense Ratio calculator — keyword-gap-pass (2026-10-11). Prose generated via scripts/lib/content_gen.py (meta beside the draft in
  // reports/keyword-gap-pass/2026-10-11/drafts/). The rate / return inputs are the reader's; none is built in.
  {
    id: "expense-ratio-calculator",
    islandId: "expense-ratio-calculator",
    label: "Expense Ratio",
    navOrder: 45,
    metaTitle: "Expense Ratio Calculator: Fund Fee Cost Over Time",
    metaDescription:
      "Free expense ratio calculator. Compare two funds' annual fees and see how much each one takes from your ending balance over the years you invest.",
    targetKeyword: "expense ratio calculator",
    h1: "Expense Ratio Calculator",
    introText:
      "An expense ratio calculator shows how much a fund's annual fee costs over time by comparing the ending balances of two funds that differ only in their expense ratio. Enter your starting balance, monthly contribution, years invested, an assumed return before fund costs, and the expense ratio of Fund A and Fund B in the calculator above. It returns each fund's ending balance, the dollar gap between them, the growth each ratio takes compared with a no-fee benchmark, and the total you put in.\n\nFor example, start with $10,000, add $500 a month, and invest for 30 years. Assume a 7% return before fund costs, then give Fund A a 0.05% expense ratio and Fund B a 1% ratio. Fund A ends at $654,429 and Fund B ends at $544,691, a gap of $109,738 from the same deposits.",
    howItWorks:
      "An expense ratio is an annual percentage of a fund's assets that is taken out of the fund itself. The calculator subtracts each fund's ratio from the return you assume before fund costs, which gives a net annual return for Fund A and a separate one for Fund B. In the math, a 1% ratio lowers a 7% assumed return to 6%. Each net return then compounds monthly, and each monthly contribution is added at the end of the month.\n\nThe worked example starts with $10,000 and adds $500 a month for 30 years. That puts $190,000 into each fund. With no fund cost at all, the same deposits growing at 7% end at $660,849, and that no-fee balance is the benchmark both funds are measured against.\n\nFund A, at a 0.05% expense ratio, ends at $654,429, so its ratio takes $6,419 of growth compared with the no-fee benchmark. Fund B, at a 1% expense ratio, ends at $544,691, so its ratio takes $116,157 of growth. Read each cost-of-ratio row as the dollars of growth that fund's fee removed. The dollar gap between the two funds is $109,738, which equals $116,157 minus $6,419.\n\nThe gap widens with time because the expense ratio is charged on the whole balance, including growth from earlier years. Every dollar the fee removes in an early year also stops earning returns for all the years that follow, so the cost compounds along with the balance. Change the years invested above to watch the gap shift, or use the [compound interest calculator](/investing/compound-interest-calculator/) to see the same deposits grow with no fund cost.\n\nThe calculator assumes one steady return every year and treats the expense ratio as the only difference between the two funds, so trading costs, sales loads, taxes and differences in holdings are not modeled. The 7% return and the 0.05% and 1% ratios loaded in the tool are placeholders for your own numbers, and none of them is a typical or recommended value. A lower ratio does not guarantee a higher return, and each fund's real expense ratio is listed in its prospectus or fact sheet. Pull the ratios for the two funds you are weighing, enter them as Fund A and Fund B, and set the return and years to match your own plan.",
    faqs: [
      {
        question: "How much does an expense ratio cost over time?",
        answer:
          "Over 30 years in the worked example above, a 1% expense ratio takes $116,157 of growth. A 0.05% ratio takes $6,419 over the same period. That example starts with $10,000, adds $500 a month and assumes a 7% return before fund costs. Enter your own balance, contributions and years in the calculator above to see your figure.",
      },
      {
        question: "How is an expense ratio calculated?",
        answer:
          "An expense ratio is stated as an annual percentage of a fund's assets, and that percentage is taken out of the fund. In this calculator, each fund's ratio is subtracted from your assumed return to give a net annual return. That net return compounds monthly, with each contribution added at the end of the month.",
      },
      {
        question: "Where do I find a fund's expense ratio?",
        answer:
          "A fund's prospectus and fact sheet both list its expense ratio. Enter that figure as Fund A or Fund B in the calculator above. For more background, read the Investor.gov [glossary entry on expense ratios](https://www.investor.gov/introduction-investing/investing-basics/glossary/expense-ratio).",
      },
      {
        question: "What is a good expense ratio?",
        answer:
          "This calculator sets no benchmark for a good ratio, because it only compares the two ratios you enter. Our guide on [what counts as a good expense ratio](/guides/what-is-a-good-expense-ratio/) covers that question. Use the calculator to put a dollar amount on the gap between two specific ratios over the years you plan to invest.",
      },
      {
        question: "Do ETFs and mutual funds charge the same expense ratio?",
        answer:
          "Exchange-traded funds (ETFs) and mutual funds both charge expense ratios, and the ratio varies from fund to fund within each type. Compare the two specific funds you are considering by entering both ratios in the calculator above. For how the two fund types differ in other ways, see [ETF vs. mutual fund](/compare/etf-vs-mutual-fund/).",
      },
      {
        question: "Does a lower expense ratio mean a better fund?",
        answer:
          "No. The expense ratio is one cost among many, and it does not predict a fund's return. Two funds can also differ in holdings, trading costs, sales loads and taxes, and this calculator models none of those. Use the calculator to measure the fee's dollar cost, then weigh that number alongside what each fund holds.",
      },
      {
        question: "Does the calculator include other fees?",
        answer:
          "No. Sales loads, trading costs and taxes are not modeled, so the expense ratio is the only difference between Fund A and Fund B. Read the Investor.gov [glossary entry on mutual fund fees and expenses](https://www.investor.gov/introduction-investing/investing-basics/glossary/mutual-fund-fees-and-expenses) for more on those other costs.",
      },
      {
        question: "How does the expense ratio affect my return?",
        answer:
          "The calculator subtracts the expense ratio from your assumed return, so a 1% ratio on a 7% assumed return leaves a 6% net return. A 0.05% ratio on the same assumption leaves 6.95%. Because that net return compounds on the whole balance, the dollar difference between two funds keeps growing the longer the money stays invested.",
      },
    ],
    sources: [
      { label: "Investor.gov (SEC): Expense ratio", url: "https://www.investor.gov/introduction-investing/investing-basics/glossary/expense-ratio" },
      { label: "Investor.gov (SEC): Mutual fund fees and expenses", url: "https://www.investor.gov/introduction-investing/investing-basics/glossary/mutual-fund-fees-and-expenses" },
    ],
    updated: "2026-10-11",
    defaultPreset: {"startBalance": 10000, "monthlyContribution": 500, "years": 30, "grossReturnPct": 7, "ratioAPct": 0.05, "ratioBPct": 1},
  },
  // Social Security Break-Even calculator — tool-usage pass (2026-10-11), the next tool after a used seed tool. Prose generated via
  // scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-10-11-tool-usage/drafts/).
  {
    id: "social-security-break-even-calculator",
    islandId: "social-security-break-even-calculator",
    label: "Social Security Break-Even",
    navOrder: 46,
    metaTitle: "Social Security Break Even Calculator: 62 vs 67 vs 70",
    metaDescription:
      "Free Social Security break even calculator. Enter your full retirement age benefit and see the age when claiming later pays more in total.",
    targetKeyword: "social security break even calculator",
    h1: "Social Security Break-Even Calculator",
    introText:
      "A Social Security break even calculator finds your break-even age, which is the age past which claiming later instead of earlier has paid you more in total. For anyone born in 1960 or later, full retirement age is 67. Waiting from 62 to full retirement age breaks even at age 78 and 8 months. Waiting from full retirement age to 70 breaks even at age 82 and 6 months. Enter your own benefit, birth year and two claiming ages in the calculator above to find your break-even age.\n\nFor example, take a $2,000 monthly benefit at full retirement age for someone born in 1962. Claiming at 62 pays $1,400 a month, and claiming at 67 pays $2,000. Claiming at 70 pays $2,480 a month. By age 80, the claim at 62 has paid $302,400 in total. The claim at 67 has paid $312,000 by then. By age 85, those totals reach $386,400 and $432,000.",
    howItWorks:
      "The calculator first sets your full retirement age from your birth year, then cuts the benefit for each month you claim before that age. Full retirement age is 66 for people born 1943 through 1954. It rises by two months for each birth year after 1954. Anyone born 1960 or later has a full retirement age of 67. The cut is 5/9 of 1% per month for the first 36 months early. Each month beyond 36 costs another 5/12 of 1%. With a full retirement age of 67, claiming at 62 pays 70% of the full benefit. That 30% reduction turns a $2,000 benefit into $1,400 a month.\n\nAfter full retirement age, the calculator adds delayed retirement credits of 2/3 of 1% per month, which is 8% a year. Credits stop at 70. With a full retirement age of 67, claiming at 70 pays 124% of the full benefit. On a $2,000 benefit, that is $2,480 a month. The results show each claim's monthly benefit next to its share of the full benefit, so the reduction and the credit sit side by side.\n\nThe break-even age is the first age at which the later claim's running total reaches the earlier claim's total. Each total starts at its own claiming age and adds one monthly payment per month, so the earlier claim builds a lead that the larger later payment has to close. In the example, waiting from 62 to full retirement age breaks even at age 78 and 8 months. Waiting from full retirement age to 70 breaks even at age 82 and 6 months. The table lists each claim's total by ages 70, 75, 80, 85, 90 and 95. At age 80, claiming at 62 has paid $302,400. Claiming at 67 has paid $312,000. At age 85, those totals are $386,400 and $432,000.\n\nThe optional cost-of-living input raises both claims by the same percentage each year. Left at its default, every amount stays in today's dollars. Because the increase scales both claims alike, it changes the dollar totals in the table more than it moves the break-even age. \n\nClaiming ages are whole years from 62 to 70. The benefit you type is the full retirement age amount from your Social Security statement, and the calculator does not estimate it. The earnings test, income taxes, and spousal and survivor benefits are not modeled. Treat the break-even age as one input to the decision, alongside your health, your other income and a spouse's benefits. Once you pick a claiming age, add that monthly benefit to a savings projection in the [Social Security retirement calculator](/retirement/social-security-retirement-calculator/). You can look up your exact month with our [full retirement age calculator](/retirement/full-retirement-age-calculator/).",
    faqs: [
      {
        question: "What is a Social Security break-even calculator?",
        answer:
          "A Social Security break-even calculator finds the age at which a later claim has paid more in total than an earlier one. You enter your full retirement age benefit, your birth year and two claiming ages. It returns the break-even age, the monthly benefit for each claim, and running totals by age.",
      },
      {
        question: "What is the break-even age for claiming at 62 vs 67?",
        answer:
          "For anyone born in 1960 or later, full retirement age is 67. Waiting from 62 to full retirement age breaks even at age 78 and 8 months. If you live past 78 and 8 months, claiming at 67 has paid more in total.",
      },
      {
        question: "Should I take Social Security at 65 or 67?",
        answer:
          "Take a $2,000 benefit with a full retirement age of 67. Claiming at 65 pays $1,733 a month. Waiting until 67 breaks even at age 80. The better choice depends on your health, your other income and a spouse's benefits, which this calculator does not weigh.",
      },
      {
        question: "How much more do I get by waiting until 70?",
        answer:
          "With a full retirement age of 67, waiting until 70 pays 124% of the full benefit. On a $2,000 benefit, that is $2,480 a month. Compared with claiming at full retirement age, the wait breaks even at age 82 and 6 months. Compared with claiming at 62, it breaks even at age 80 and 5 months.",
      },
      {
        question: "Where do I find my benefit at full retirement age?",
        answer:
          "Your benefit at full retirement age is on your Social Security statement, which you can view in a [my Social Security account](https://www.ssa.gov/myaccount/). Enter that monthly amount in the calculator's first field. The calculator does not estimate it for you.",
      },
      {
        question: "Does working before full retirement age change the math?",
        answer:
          "Yes, if you claim before full retirement age and keep working, the Social Security Administration (SSA) [2026 earnings test](https://www.ssa.gov/oact/cola/rtea.html) can withhold benefits. Before the year you reach full retirement age, SSA withholds $1 for every $2 earned above $24,480. In that year, it withholds $1 for every $3 above $65,160. The [2027 limits](https://www.ssa.gov/news/en/cola/factsheets/2027.html) rise to $25,560 and $67,920. Withheld benefits are not lost, since SSA raises your monthly benefit at full retirement age, but this calculator does not model the earnings test.",
      },
      {
        question: "Does this calculator include spousal or survivor benefits?",
        answer:
          "No. The calculator compares two claims on your own benefit only. SSA's rules for spousal and survivor benefits differ from the rules for your own retirement benefit, so the break-even age shown here does not cover them.",
      },
      {
        question: "Is Social Security taxable?",
        answer:
          "This calculator does not model income taxes, so every total it shows is before tax. The guide [is Social Security taxable](/guides/is-social-security-taxable/) covers when benefits are taxed, and the [Social Security taxable benefits calculator](/social-security-taxable-benefits-calculator/) works out how much of yours is taxable.",
      },
    ],
    sources: [
      { label: "SSA: Retirement age and benefit reduction", url: "https://www.ssa.gov/benefits/retirement/planner/agereduction.html" },
      { label: "SSA: Delayed retirement credits", url: "https://www.ssa.gov/benefits/retirement/planner/delayret.html" },
      { label: "SSA: Full retirement age by year of birth", url: "https://www.ssa.gov/benefits/retirement/planner/ageincrease.html" },
      { label: "SSA: Exempt amounts under the earnings test", url: "https://www.ssa.gov/oact/cola/rtea.html" },
    ],
    updated: "2026-10-14",
    defaultPreset: {"benefitAtFra": 2000, "birthYear": 1962, "claimAgeA": 62, "claimAgeB": 67, "colaPct": 0},
  },
  // Mileage Reimbursement calculator — tool-usage pass (2026-10-11), the next tool after a used seed tool. Prose generated via
  // scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-10-11-tool-usage/drafts/).
  {
    id: "mileage-reimbursement-calculator",
    islandId: "mileage-reimbursement-calculator",
    label: "Mileage Reimbursement",
    navOrder: 47,
    metaTitle: "Mileage Reimbursement Calculator for 2026 Business Miles",
    metaDescription:
      "Free mileage reimbursement calculator. Enter business miles and your employer's rate to see what you're owed at the 2026 federal rates and what's taxable.",
    targetKeyword: "mileage reimbursement calculator",
    h1: "Mileage Reimbursement Calculator",
    introText:
      "A mileage reimbursement calculator works out what you're owed by multiplying business miles by a rate per mile. Unless your employer sets its own rate, use the Internal Revenue Service (IRS) business rate: 72.5 cents a mile for January through June 2026, and 76 cents a mile from July 1. Enter your miles for each half of the year in the calculator above, plus your employer's rate if it has one. Under an accountable plan, a reimbursement at or below the IRS rate is not taxable wages.\n\nFor example, say you drive 1,200 business miles from January to June and 1,000 miles from July to December. At the IRS rates, the first half pays $870 and the second half pays $760. That's a total reimbursement of $1,630, a blended rate of about 74.09 cents a mile. If your employer pays 80 cents a mile instead, you get $1,760. The $130 above the IRS-rate amount counts as taxable wages. At 60 cents a mile, you get $1,320, which is $310 less than the IRS-rate amount.",
    howItWorks:
      "The calculator takes business miles in two batches because the IRS business rate changed partway through 2026. The rate is 72.5 cents a mile from January 1 to June 30, and 76 cents a mile from July 1 to December 31. Each batch of miles is multiplied by its own rate, and the two results are added to give the mileage portion. If you leave the employer rate blank, the calculator uses the IRS rate for each half. Earlier rates, including 70 cents a mile for 2025, are in the [IRS mileage rate history](/guides/irs-mileage-rate-history/).\n\nThe worked example shows the math step by step. The 1,200 miles from January to June, times 72.5 cents, come to $870. The 1,000 miles from July to December, times 76 cents, add $760. Together that's $1,630 for the year. Divide $1,630 by 2,200 miles and the blended rate is about 74.09 cents a mile.\n\nWhen an employer pays its own rate, the calculator measures the gap against the IRS rate half by half, since the IRS rate changed on July 1. At 80 cents a mile, the same 2,200 miles pay $1,760. That is $130 more than the IRS-rate amount of $1,630, and the IRS includes that $130 in the employee's wages. At 60 cents a mile, the reimbursement is $1,320, or $310 below the IRS-rate amount. Under an accountable plan none of that $1,320 is wages, and most employees cannot deduct unreimbursed mileage on their federal return.\n\nBusiness tolls and parking fees are separate from the per-mile rate, so the calculator adds them on top of the mileage portion. Parking at your regular workplace is a commuting expense, so leave it out. Count business miles only. The regular commute from home to your usual workplace is not business mileage.\n\nYour employer's written policy decides what rate it pays, and federal law does not require an employer to use the IRS rate. Some states set their own reimbursement rules, which the [state mileage reimbursement guide](/guides/state-mileage-reimbursement-law-california-texas-michigan/) covers. If you're self-employed and deduct mileage instead of being reimbursed, the same rates apply on the [2026 IRS mileage deduction page](/mileage-deduction/irs-mileage-rate-2026/). Record every business trip in the [mileage log template](/templates/mileage-log-template/), then enter each half's total miles in the calculator above.",
    faqs: [
      {
        question: "How do I calculate mileage reimbursement?",
        answer:
          "Multiply your business miles by the reimbursement rate, then add any business tolls and parking. In 2026, use 72.5 cents a mile for January through June and 76 cents a mile from July 1, unless your employer sets its own rate. For example, 1,200 first-half miles and 1,000 second-half miles come to $1,630 at the IRS rates.",
      },
      {
        question: "What are the IRS mileage rates for 2026?",
        answer:
          "The IRS business standard mileage rate is 72.5 cents a mile from January 1 to June 30, 2026. It rises to 76 cents a mile from July 1 to December 31, 2026. Both rates are listed in the [IRS standard mileage rates table](https://www.irs.gov/tax-professionals/standard-mileage-rates). The 2025 business rate was 70 cents a mile.",
      },
      {
        question: "Is mileage reimbursement taxable?",
        answer:
          "Mileage reimbursement is not taxable when it's paid at or below the IRS rate under an accountable plan. [IRS Publication 463](https://www.irs.gov/publications/p463) keeps that allowance out of your wages. Any part paid above the IRS rate is included in wages. In the worked example, an 80-cent rate pays $1,760, and $130 of it counts as wages.",
      },
      {
        question: "What is the IRS rule for mileage reimbursement?",
        answer:
          "Under an accountable plan, a mileage allowance at or below the federal rate is not included in the employee's wages, and the part above that rate is. The rule is set out in [IRS Publication 463](https://www.irs.gov/publications/p463). Because the IRS rate changed on July 1, 2026, the calculator measures any excess half by half. [IRS Publication 15](https://www.irs.gov/publications/p15) is the employer's tax guide.",
      },
      {
        question: "Does my employer have to pay the IRS mileage rate?",
        answer:
          "No, federal law does not require an employer to use the IRS rate, and the employer's written policy decides what it pays. Some states set their own reimbursement rules, covered in the [state mileage reimbursement guide](/guides/state-mileage-reimbursement-law-california-texas-michigan/). Enter your employer's rate in the calculator above to see any gap. At 60 cents a mile, the example's miles pay $310 less than the IRS-rate amount.",
      },
      {
        question: "Can I deduct mileage my employer doesn't reimburse?",
        answer:
          "Most employees cannot deduct unreimbursed mileage on their federal return. IRS Publication 463 limits that deduction to a few groups, such as Armed Forces reservists and qualified performing artists.",
      },
      {
        question: "Are tolls and parking reimbursed separately?",
        answer:
          "Business tolls and parking fees are separate from the per-mile rate, so the calculator adds them on top of the mileage portion. Parking at your regular workplace is a commuting expense, so leave it out. Your employer's written policy decides what it pays.",
      },
      {
        question: "Does my commute count as business mileage?",
        answer:
          "No, the regular commute from home to your usual workplace is not business mileage. Enter only business miles in the calculator, and record each trip in a [mileage log](/templates/mileage-log-template/). Parking at your regular workplace is a commuting expense too.",
      },
    ],
    sources: [
      { label: "IRS: Standard mileage rates", url: "https://www.irs.gov/tax-professionals/standard-mileage-rates" },
      { label: "IRS Publication 463: Travel, Gift, and Car Expenses", url: "https://www.irs.gov/publications/p463" },
      { label: "IRS Publication 15: Employer's Tax Guide", url: "https://www.irs.gov/publications/p15" },
    ],
    updated: "2026-10-11",
    defaultPreset: {"milesFirstHalf": 1200, "milesSecondHalf": 1000, "employerRateCents": 0, "tollsAndParking": 0},
  },
  // Portfolio Rebalancing calculator — tool-usage pass (2026-10-11), the next tool after a used seed tool. Prose generated via
  // scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-10-11-tool-usage/drafts/).
  {
    id: "portfolio-rebalancing-calculator",
    islandId: "portfolio-rebalancing-calculator",
    label: "Portfolio Rebalancing",
    navOrder: 48,
    metaTitle: "Portfolio Rebalancing Calculator: How Much to Buy or Sell",
    metaDescription:
      "Free portfolio rebalancing calculator. See how much to buy or sell in each holding to reach your target mix, or use new money so you don't have to sell.",
    targetKeyword: "portfolio rebalancing calculator",
    h1: "Portfolio Rebalancing Calculator",
    introText:
      "A portfolio rebalancing calculator shows how much to buy or sell in each holding: multiply the holding's target percentage by the portfolio total, then subtract what the holding is worth now. A positive result is the dollar amount to buy, and a negative result is the amount to sell. Enter the current value and target percentage for Stocks, Bonds, Real estate / other, and Cash in the calculator above, plus any new money you plan to invest.\n\nFor example, take a portfolio with $70,000 in Stocks, $25,000 in Bonds and $5,000 in Cash. That is a total of $100,000, and the current split is 70% / 25% / 5%. Say the target is 60% Stocks, 35% Bonds and 5% Cash. The calculator says to sell $10,000 of Stocks and buy $10,000 of Bonds, while Cash needs no trade. If you would rather not sell, check the new-money-only box: adding $30,000 lands the portfolio exactly on target without a single sale.",
    howItWorks:
      "The calculator first works out what each holding should be worth, then compares that figure to what the holding is worth now. A holding's target value is its target percentage times the portfolio total, and the total includes any new money you enter. The trade is the target value minus the current value, so a positive result is a buy and a negative result is a sale.\n\nIn the default example, the portfolio holds $70,000 in Stocks, $25,000 in Bonds and $5,000 in Cash, with no new money added. The targets are 60% Stocks, 35% Bonds and 5% Cash. Stocks should be worth 60% of $100,000, or $60,000. That is $10,000 less than the current $70,000, so the table shows a sale of $10,000. Bonds should be worth $35,000 against $25,000 now, so the table shows a buy of $10,000. Cash already sits on target and needs no trade.\n\nChecking the \"Use new money only\" box tells the calculator to skip every sale. New money goes only to holdings below target, split in proportion to how far below target each one is. With $10,000 to invest in the default example, nothing is sold. The calculator sends $9,642.86 to Bonds and $357.14 to Cash. The mix ends at about 63.6% / 31.5% / 4.9%, which is closer to the target without reaching it.\n\nEnough new money closes every gap. With $30,000 to invest, the portfolio grows to $130,000 and the calculator sends $8,000 to Stocks. It sends $20,500 to Bonds and $1,500 to Cash. That lands the portfolio exactly on 60% / 35% / 5% with nothing sold. If you enter more new money than it takes to fill every gap, the remainder is split by target percentage. To see the expected return and risk of the mix you are aiming for, run it through the [60/40 portfolio calculator](/portfolio/60-40-portfolio-calculator/).\n\nThe calculator is pure arithmetic on the numbers you enter. Selling in a taxable account can trigger capital gains tax, and trades can carry costs, but the calculator models neither one. Rebalancing inside a tax-advantaged account, or with new money, avoids the question of whether a sale creates a tax bill. The tool does not recommend a target mix, and the [portfolio rebalancing guide](/guides/portfolio-rebalancing/) covers when and how often to rebalance. If your targets do not add up to 100%, a note appears, so fix the percentages before you place any trade.",
    faqs: [
      {
        question: "How do I calculate how much to rebalance?",
        answer:
          "Multiply each holding's target percentage by the portfolio total, including any new money, then subtract what the holding is worth now. A positive result is the amount to buy, and a negative result is the amount to sell. Take $70,000 in Stocks inside a $100,000 portfolio with a 60% Stocks target. The calculation says to sell $10,000 of Stocks.",
      },
      {
        question: "Can I rebalance without selling?",
        answer:
          "Yes, if you have new money to add. Check the \"Use new money only\" box, and the calculator sends new money only to holdings below target, in proportion to how far below each one is. In the default example, $30,000 of new money lands exactly on target. With $10,000, the mix ends closer to target without reaching it.",
      },
      {
        question: "How often should I rebalance my portfolio?",
        answer:
          "This calculator answers how much to trade, and it does not set a schedule or a drift trigger. The [portfolio rebalancing guide](/guides/portfolio-rebalancing/) covers when and how often to rebalance. Once you decide to act, enter your current values and targets above to get the dollar amounts.",
      },
      {
        question: "Does rebalancing trigger taxes?",
        answer:
          "It can. Selling a holding in a taxable account can trigger capital gains tax, and the calculator does not model that tax or any trading costs. Rebalancing inside a tax-advantaged account, or using the new-money-only box so nothing is sold, avoids the sale question.",
      },
      {
        question: "What if my target percentages don't add up to 100%?",
        answer:
          "The calculator shows a note when your targets do not add up to 100%. Adjust the percentages until they do.",
      },
      {
        question: "Can I use this for a 60/40 portfolio?",
        answer:
          "Yes. Set the Stocks target to 60 and the Bonds target to 40, set the other holdings to zero, and the table shows what to buy or sell. For the expected return and risk of that mix, use the [60/40 portfolio calculator](/portfolio/60-40-portfolio-calculator/).",
      },
      {
        question: "Does the calculator recommend an allocation?",
        answer:
          "No. The tool runs arithmetic on the target you enter and does not suggest a mix. The U.S. Securities and Exchange Commission (SEC) has an introduction to the topic on its [Investor.gov asset allocation page](https://www.investor.gov/introduction-investing/getting-started/asset-allocation).",
      },
      {
        question: "Where can I learn more about rebalancing?",
        answer:
          "You can read more in the [rebalancing entry in the SEC's Investor.gov glossary](https://www.investor.gov/introduction-investing/investing-basics/glossary/rebalancing). For when and how often to rebalance, read the [portfolio rebalancing guide](/guides/portfolio-rebalancing/). You can also run your funds through the [expense ratio calculator](/expense-ratio-calculator/).",
      },
    ],
    sources: [
      { label: "Investor.gov (SEC): Rebalancing", url: "https://www.investor.gov/introduction-investing/investing-basics/glossary/rebalancing" },
      { label: "Investor.gov (SEC): Asset allocation", url: "https://www.investor.gov/introduction-investing/getting-started/asset-allocation" },
    ],
    updated: "2026-10-11",
    defaultPreset: {"holdings": [{"label": "Stocks", "value": 70000, "targetPct": 60}, {"label": "Bonds", "value": 25000, "targetPct": 35}, {"label": "Real estate / other", "value": 0, "targetPct": 0}, {"label": "Cash", "value": 5000, "targetPct": 5}], "newMoney": 0, "noSell": false},
  },
  {
    id: "pto-cashout",
    islandId: "pto-cashout",
    label: "PTO Cash-Out",
    navOrder: 33,
    metaTitle: "PTO Cash-Out Calculator: Sell Back Leave Days",
    metaDescription:
      "Free PTO cash-out calculator. See your gross payout, an estimated net-of-tax payout, and what selling leave days is really worth versus taking time off.",
    targetKeyword: "pto cash out calculator",
    h1: "PTO Cash-Out Calculator",
    introText:
      "A PTO cash-out calculator converts unused paid time off, vacation, or leave days into a dollar amount. It calculates your daily pay rate, then multiplies that rate by the number of days you choose to sell back.\n\nEnter your salary or hourly rate, the number of leave days you have available, and how many you want to cash out. The calculator above will show your gross payout, an estimated net payout based on a simple flat tax-rate estimate, and what those same days would have been worth as paid time off instead.\n\nFor example, someone earning $72,000 a year on a standard five-day work week has a daily rate of about $276.92. Selling 5 days would produce a gross payout of about $1,384.62, or roughly $1,080 after a 22% tax-rate estimate.",
    howItWorks:
      "Selling back leave days works on one simple idea: your employer already pays you a certain amount for each day you work, so cashing out a day of leave pays that same daily rate instead of the day being spent resting. The calculator's job is to find that daily rate accurately, then do the multiplication for you.\n\nIf you're paid an annual salary, the calculator divides your salary by the number of paid work days in a year. It assumes a fixed number of work days per week, all year, with no unpaid weeks and no overtime folded in: work days per week times 52 weeks. A $72,000 salary on a standard five-day week gives 260 work days a year, so the daily rate is $72,000 divided by 260, which comes out to $276.92. Selling 5 days at that rate gives a gross payout of $276.92 times 5, or $1,384.62. If you're paid monthly, the calculator first multiplies your monthly salary by 12 to get an annual figure, then runs the same formula. If you're paid hourly, the daily rate is simpler: your hourly rate times your standard hours in one workday, typically 8. A $35-an-hour employee on an 8-hour day has a daily rate of $280, with no overtime premium included in that figure.\n\nOnce the calculator has a daily rate, the gross payout is just that rate times the number of days you sell. There's no rounding trick and no bonus for selling more days at once. It's a straight multiplication, the same way most employer payroll systems price out a leave-day cash-out or an unused-vacation payment at termination.\n\nThe improvement over a plain gross-payout number is the net estimate. A PTO cash-out is usually paid as a separate, lump-sum item on a paycheck rather than blended into your regular salary, and the [IRS](https://www.irs.gov/publications/p15) treats amounts like this as \"supplemental wages.\" Employers are generally required to withhold supplemental wages at a flat rate, currently 22% for most employees (37% only applies once an employee's supplemental wages for the year pass $1 million), rather than using your regular paycheck's withholding formula. That flat rate is often higher or lower than what you'd actually owe once your full year's income is taxed, so the number on your pay stub the week you cash out leave isn't necessarily your final tax bill on that money. It's just what gets withheld up front. Entering a tax-rate estimate above lets the calculator show a rough net figure using the same idea: gross payout times one minus the rate you enter. On the $1,384.62 example above, a 22% estimate withholds about $304.62, leaving roughly $1,080.00 net. This is a simplified planning number, not a payroll calculation — it doesn't account for Social Security or Medicare withholding, state tax rules, or your employer's specific payroll setup, all of which can shift the real number in either direction.\n\nThe calculator also shows what those same days would have been worth as paid time off, using the identical daily rate. That number matches the gross payout exactly, on purpose. Selling a leave day doesn't manufacture extra value or lose any either. Your employer pays you the same daily rate whether you take the day off or exchange it for cash. The actual decision isn't a math problem; it's a tradeoff between having cash now and having rest, flexibility, or a buffer of paid days later. Someone who is already stretched thin on time off, or who expects a slow season where those days would go unused anyway, tends to lean toward selling. Someone who values the recovery time, or who is worried about being able to take leave later in the year, tends to lean toward keeping the days. The calculator's only job is to make sure both sides of that tradeoff are priced the same way, so the decision comes down to what you actually need rather than a guess about which option pays more.\n\nTwo more assumptions worth naming plainly: the calculator does not model overtime pay, shift differentials, commissions, or bonuses on top of a base rate, and it does not apply any state-specific tax or leave-payout rules. Some employers cap how many days can be sold in a year, some only allow a cash-out during a specific open-enrollment window, and some public-sector and military leave-sale programs have their own eligibility rules and formulas set by policy rather than a simple daily-rate calculation. Check your own employer's leave policy or HR department for the rules that actually apply to your payout.",
    faqs: [
      {
        question: "Can I sell back unused PTO?",
        answer:
          "It depends entirely on your employer's policy. There's no general legal right to cash out unused paid time off in most private-sector jobs. Some employers offer a \"PTO sell-back\" or \"vacation buyback\" option, often once a year or tied to a use-it-or-lose-it deadline, letting employees convert a limited number of days into pay instead of losing them. Others don't offer any cash-out option at all and simply carry leave over, cap it, or forfeit it. Check your employee handbook or ask HR whether a sell-back program exists and how many days it allows.",
      },
      {
        question: "Is a PTO cash-out taxed differently than my regular paycheck?",
        answer:
          "The total tax you owe for the year is calculated the same way regardless of how the income arrived, but the amount withheld up front often isn't. A PTO cash-out is commonly treated as a \"supplemental wage\" for withholding purposes, and the [IRS](https://www.irs.gov/publications/p15) generally has employers withhold supplemental wages at a flat rate, 22% for most employees as of the current rate, rather than running it through your regular paycheck's withholding formula. That can make the check look smaller or larger than expected compared to a normal paycheck of the same size. Your actual tax liability gets reconciled when you file your return; the flat withholding rate is just what's taken out at the time of payment.",
      },
      {
        question: "Is my employer legally required to pay out unused PTO when I leave?",
        answer:
          "It depends on your state, and it's a different question from whether your employer offers a sell-back program while you're still working. A handful of states treat earned vacation as wages you've already earned, so it can't be forfeited: California ([Labor Code §227.3](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=LAB&sectionNum=227.3.)) bans use-it-or-lose-it policies outright and requires payout in the final paycheck; Colorado (Colorado Wage Act) and Illinois (820 ILCS 115/5) similarly bar forfeiture of vacation pay earned under the employer's own policy. Most other states, including Texas and Florida, have no such law — the [federal Fair Labor Standards Act](https://www.dol.gov/general/topic/workhours/holidays) doesn't require payment for unused vacation at all, so whether you're paid out on separation comes down entirely to your employer's written policy or contract. Check your own state's labor department and your employee handbook before assuming either way.",
      },
      {
        question: "Does selling leave days affect my other benefits?",
        answer:
          "It can, depending on how your employer structures benefits and accruals. Some plans calculate future PTO accrual, retirement contribution matching, or short-term disability pay using your leave balance or a rolling average of pay that includes lump-sum leave payments, in which case a cash-out could nudge those numbers slightly. Others treat a leave sell-back as a one-time payment with no effect on ongoing benefit calculations. Because this varies a lot by employer and plan design, ask your HR or benefits team directly before selling a large number of days if you're relying on any benefit that's tied to your leave balance or average pay.",
      },
      {
        question: "What is a holiday purchase scheme?",
        answer:
          "A holiday purchase scheme runs the opposite direction from a PTO cash-out: instead of trading unused leave days for cash, an employee pays to buy extra paid leave days on top of their standard allowance, usually through a payroll deduction spread across the year. These schemes are more common outside the U.S., particularly in the U.K. and Ireland, where many employers offer an annual window to buy or sell a set number of holiday days as part of flexible-benefits enrollment. The math is the same daily-rate idea in reverse: the cost of buying a day is typically close to that day's normal pay rate, deducted from future paychecks instead of added to one.",
      },
      {
        question: "How many PTO days can employers let you sell back?",
        answer:
          "There's no universal number. It's set entirely by each employer's policy, and many cap it well below your full leave balance to make sure employees still take some time off. A common structure allows selling back only the days earned beyond a minimum carryover amount, or a flat cap like five or ten days per year, often tied to a specific enrollment period rather than being available year-round. Some public-sector and military leave-sale programs work differently again, with their own statutory limits; for example, federal employees who separate from service receive a lump-sum payment for unused annual leave under rules set by the Office of Personnel Management, a different mechanism from a private-employer sell-back program. Always check your specific plan's cap before assuming a number.",
      },
      {
        question: "Should I sell my leave days or take the time off?",
        answer:
          "There's no universally correct answer, because the dollar value is identical either way. The calculator above deliberately shows the same daily rate on both sides. The decision comes down to what you need more right now: cash for a specific expense, debt payoff, or savings goal, versus rest, flexibility, or a buffer of paid days for later in the year. Check whether your employer caps how many days you can carry over or requires you to use leave by a certain deadline, since a use-it-or-lose-it policy can make selling the more practical choice even if you'd otherwise prefer the time off.",
      },
    ],
    sources: [
      { label: "IRS Publication 15 (Circular E) — Employer's Tax Guide, Section 7: Supplemental wages", url: "https://www.irs.gov/publications/p15" },
      { label: "U.S. Office of Personnel Management — Fact Sheet: Lump-Sum Payments for Annual Leave", url: "https://www.opm.gov/policy-data-oversight/pay-leave/leave-administration/fact-sheets/lump-sum-payments-for-annual-leave/" },
    ],
    defaultPreset: {
      payBasis: "annual",
      annualSalary: 72000,
      monthlySalary: 6000,
      hourlyRate: 35,
      hoursPerWeek: 40,
      hoursPerDay: 8,
      workDaysPerWeek: 5,
      daysAvailable: 15,
      daysToSell: 5,
      taxRatePct: 22,
    },
  },
  {
    id: "iul-calculator",
    updated: "2026-08-30",
    islandId: "iul-calculator",
    label: "IUL",
    navOrder: 21,
    metaTitle: "IUL Calculator: What the Cap and Fees Cost",
    metaDescription:
      "Free IUL calculator projects indexed universal life cash value year by year, showing what the cap and the rising cost of insurance take out.",
    targetKeyword: "iul calculator",
    h1: "IUL Calculator",
    introText:
      "This IUL calculator projects an indexed universal life (IUL) policy year by year, showing what the cap and the cost of insurance actually take out of it. Every guide we write here starts with the math. For an indexed universal life policy, that math turns on charges the sales illustration tends to leave in the footnotes, the same charges that fund the [commission an agent earns](/guides/iul-agent-commission-explained/) for selling the policy in the first place.\n\nEnter your premium, death benefit, and the cap and participation rate you were quoted. The calculator's year-by-year projection table shows the cash value, surrender value, and death benefit through the age you choose. Alongside it, the calculator puts the same premium into a 401(k) or a taxable brokerage account, letting you see both paths at once.\n\nThe calculator is free to use, with no signup and no Excel file to download. As you change the premium, cap, participation rate, or cost-of-insurance inputs, the table updates using the numbers you enter rather than one carrier's hard-coded rates.\n\nUsing the numbers loaded above, a 40-year-old who pays $12,000 a year for 20 years into a $500,000 policy reaches a surrender value of $583,785 at age 70. With no cap, the same policy would have reached $1,277,172. The cap cost $693,386, while the cost of insurance took another $49,109.",
    howItWorks:
      "An indexed universal life policy credits interest tied to a stock index, but it does not own the index and it does not pay you the index return. Three settings decide what actually lands in your account. The participation rate is the share of the index move you start with. The cap is the ceiling on that credited rate in a good year. The floor, usually 0%, is what you get in a year the index falls.\n\nThe cap is the setting that costs the most and gets the least attention. In the projection above, year 1 has the index up 19.7% while the policy credits 9%, the cap. That single year hands back $1,207. Repeat it across 30 years and the gap compounds: $583,785 with the cap against $1,277,172 without it. The calculator shows both, because one number without the other is a sales illustration rather than a projection.\n\nCost of insurance is the charge that ends policies. It is billed against the net amount at risk, which is the death benefit minus your cash value, at a rate per $1,000 that rises every year you age. It comes out of cash value. You never write a check for it, so it is easy to miss. While you are still paying premiums it is invisible, because the premium is larger than the charge. After the premiums stop, it is the only thing moving.\n\nThe 0% floor gets misread here. It sets a minimum on the credited rate. It does not set a minimum on your balance. In year 23 of the projection above, the index falls 8.3% and the policy credits 0%, exactly as advertised. Cash value still drops $1,370 that year, because the $1,250 cost of insurance and the $120 annual admin fee are deducted regardless. A floor is not a guarantee that your money cannot go down.\n\nSurrender value is what you would actually walk away with, and for the first several years it is meaningfully less than the cash value. The surrender charge starts at a percentage of cash value and grades to zero over a set number of years. In year 1 above, cash value is $10,956 while surrender value is $9,860, against $12,000 of premium paid. Most of the loss in an indexed universal life policy comes from cancelling early.\n\nThe baseline column runs your premium dollars into a 401(k) with an employer match or a taxable brokerage account instead. With a 50% match, the 401(k) reaches $1,520,634 against the policy's $583,785. Against a taxable brokerage at the same 7% return, the policy trails by $130,639. The match is doing most of that work. Our [IUL vs 401k comparison](/compare/iul-vs-401k/) treats the match as the deciding fact, and our [IUL vs Roth IRA comparison](/compare/iul-vs-roth-ira/) turns on the contribution ceiling instead.\n\nThe defaults loaded above are illustrative assumptions. No carrier's published rates, real cap, or cost-of-insurance table is built into this tool. Ask for an in-force illustration run at the guaranteed maximum charges, then enter those figures here.",
    faqs: [
      {
        question: "What does IUL stand for?",
        answer:
          "IUL stands for indexed universal life, a form of permanent life insurance that credits interest tied to a stock market index instead of paying that index's actual return. An IUL calculator, sometimes called an index universal life insurance calculator, projects what a policy is actually worth. It applies the cap, the participation rate, and the rising cost of insurance, then subtracts each from the index gain the policy is credited. A sales illustration usually skips that math. This calculator runs it in full, using the cap and cost figures you enter rather than generic defaults.",
      },
      {
        question: "Is an IUL a good investment?",
        answer:
          "An indexed universal life policy is life insurance with a savings component. It is usually a poor substitute for a retirement account. On the projection above, the policy ends at $583,785 while the same dollars in a 401(k) with a 50% match reach $1,520,634. It fits a narrow case: someone already maxing every tax-advantaged account who also needs a permanent death benefit and will fund the policy well above its minimum. It is worth it only for that narrow case, and it is not worth it as a first retirement account. That narrow case rarely extends to buying the policy on a child instead of an adult — see [what an IUL for kids actually costs](/guides/iul-for-kids-child-life-insurance/) before running that math separately. An IUL is relatively safe against a market downturn: the 0% floor means a bad index year credits 0% instead of a negative number. It is not safe against the policy's own charges, which still come out of cash value even in a 0% year. In year 23 of the projection above, the index fell 8.3% and the policy credited 0%. Cash value still dropped $1,370 that year, because the cost of insurance and the admin fee were deducted regardless. If you are choosing between a policy and an unfunded 401(k) match, the match wins on arithmetic that is not close.",
      },
      {
        question: "How much does an IUL cost per month?",
        answer:
          "There is no standard monthly cost, because the charge depends on your age, health, the death benefit, and the carrier's own rate table. The shape is predictable: the cost of insurance is charged on the death benefit minus your cash value, and the rate per $1,000 rises every year you age. On the assumptions loaded above, the annual charge starts at $1,219 and totals $49,109 over 30 years. Ask any agent for the policy's guaranteed maximum charges. The illustrated ones are not the number to plan on. Enter the guaranteed figures here. Premium and cost of insurance are two different numbers, and mixing them up is the most common source of confusion. You pay the premium in: $12,000 a year on the assumptions loaded above. The policy pays the cost of insurance out of your cash value to cover the death benefit. On those same assumptions, that charge starts at $1,219 in year one and rises every year you age, totaling $49,109 over 30 years. The price quoted upfront is the premium. The cost of insurance is a separate, ongoing charge that keeps rising even after premiums stop.",
      },
      {
        question: "What happens if I stop paying premiums on an IUL?",
        answer:
          "The charges keep coming out of cash value until the cash value runs out, and then the policy lapses and the coverage ends. This is the most common way an indexed universal life policy fails. Set the premium low against a large death benefit in the calculator above and you can watch it happen. At $2,400 a year against a $750,000 death benefit, the policy lapses in year 7, at age 46, after $16,800 of premiums. If a lapsed policy has gain in it, a tax bill can follow the loss of coverage.",
      },
      {
        question: "How does this calculator project the IUL death benefit?",
        answer:
          "This calculator projects the death benefit for every year of the policy, alongside cash value and surrender value, using the premium, cap, and cost-of-insurance inputs you enter. It also approximates the section 7702 corridor that keeps the death benefit above cash value as the policy grows, the same adjustment that keeps the cost-of-insurance charge accurate. The death benefit is not guaranteed to stay level. If cash value runs out, the policy lapses and the coverage, including the death benefit, ends with it. On $2,400 a year against a $750,000 death benefit, that happens in year 7, at age 46, after $16,800 of premiums.",
      },
      {
        question: "Can the insurance company lower my cap rate?",
        answer:
          "Yes, on most products, and this is the single most important question to ask before you sign. The cap is typically declared by the carrier and can be reset on a policy already in force. The rate in your illustration is not a rate you are owed. Two things are contractual. The guaranteed minimum floor and the guaranteed maximum charges hold. Ask which elements of your specific policy are guaranteed in writing, then run this calculator again with the cap lowered to see what the downside looks like. See how that redeclaration risk actually plays out across specific carriers in our guide to [IUL illustrations by carrier](/guides/iul-illustrations-by-carrier/).",
      },
      {
        question: "What is the 0% floor protecting?",
        answer:
          "The floor sets a minimum on the credited interest rate. It does not set one on your balance. In a year the index falls, the policy credits 0% instead of a negative number, which is real protection against market loss. The policy charges are still deducted from cash value that same year. Toggle the year-by-year table and watch a 0% year after your premiums stop. The balance still shrinks. The floor stops a negative credit and does nothing about the charges.",
      },
      {
        question: "What kind of return does an IUL calculator project?",
        answer:
          "This calculator does not assume one fixed growth rate. It runs the index return you enter, year by year, through the participation rate, cap, and floor you set, then shows the rate that gets credited to cash value. On the assumptions loaded above, a 100% participation rate and a 9% cap turn a 19.7% index year into a 9% credited year. Over 30 years, that produces a surrender value of $583,785, against $1,277,172 for the identical policy with no cap. The gap between those two numbers is the credited growth after the cap and the cost of insurance take their share. Plan around that number, since the index's own return never reaches the policy in full.",
      },
      {
        question: "Is this the same as an infinite banking calculator?",
        answer:
          "Infinite banking usually describes an overfunded whole life policy rather than an indexed universal life one, so the crediting mechanics differ. The cost structure is the same idea: premiums go in, charges come out of cash value, and you borrow against what is left. A policy loan is not free money. It is a loan against your own cash value that accrues interest and reduces the death benefit if you never repay it. Our [infinite banking guide](/guides/infinite-banking/) works through the break-even math, and our [guide to borrowing against life insurance](/guides/borrowing-against-life-insurance/) covers the loan mechanics.",
      },
      {
        question: "What is cash value in an IUL calculator?",
        answer:
          "Cash value is the running account balance inside the policy, the number this calculator tracks year by year as premiums, credited interest, and the cost of insurance move through it. It is not the same as surrender value. Surrender value is the amount the carrier would actually pay you to cancel before the surrender charge phases out. In year 1 of the projection above, cash value is $10,956 while surrender value is $9,860, after $12,000 of premium paid. Cash value is also not the death benefit, which a beneficiary receives if you die while the policy is in force. Watch the cash value row against the cap and cost-of-insurance figures in the year-by-year table to see what moves it each year.",
      },
      {
        question: "Why is the surrender value lower than the cash value?",
        answer:
          "A surrender charge applies for the first several policy years. It grades down to zero on a schedule written into the contract. Cash value is the account balance. Surrender value is what the carrier would pay you to cancel. On the numbers above, year 1 shows $10,956 of cash value against $9,860 of surrender value, after $12,000 of premium. Ask for the surrender-charge schedule in writing before you sign, because it varies by product and by your age at issue.",
      },
      {
        question: "How does an IUL compare to a Roth IRA or a 401(k)?",
        answer:
          "Both accounts beat the policy on cost and access, and the 401(k) adds an employer match the policy cannot match. An indexed universal life policy has no federal contribution cap. A saver who has already filled every tax-advantaged account can keep putting money in. That is a real advantage for a small number of people. Our [IUL vs 401k comparison](/compare/iul-vs-401k/) and [IUL vs Roth IRA comparison](/compare/iul-vs-roth-ira/) work through each decision, and the [taxable vs tax-deferred calculator](/taxable-vs-tax-deferred/) shows the three-way tax math on ordinary accounts.",
      },
      {
        question: "Does this calculator model taxes on the policy?",
        answer:
          "No. It models the policy's cash value, charges, and surrender value, and it applies a tax rate only to the taxable brokerage baseline. It does not model modified endowment contract status, the IRC section 7702 premium limits, or how a policy loan is taxed. Each of those can change the outcome for a specific policy. It does approximate the section 7702 corridor that keeps a death benefit above cash value, because ignoring it would understate the cost of insurance. Treat every figure here as an illustration of the assumptions you entered.",
      },
      {
        question: "How is this different from a carrier's in-force illustration?",
        answer:
          "Every number this calculator shows is an estimate built from the assumptions you enter. No carrier has approved or guaranteed it. This calculator runs on the cap, participation rate, and cost-of-insurance figures you enter. A carrier's in-force illustration runs on its own software and your policy's actual contract terms. Both show a similar year-by-year path: cash value, surrender value, and death benefit. This calculator does not model modified endowment contract status or the section 7702 premium limits in full. It also does not know how your specific carrier prices cost of insurance at your age and health rating. Use it to test how a cap change, a skipped premium, or a lower participation rate would move the numbers. Then confirm the result against an in-force illustration run at guaranteed maximum charges.",
      },
    ],
    sources: [
      { label: "NAIC — Life Insurance Illustrations Model Regulation", url: "https://content.naic.org/sites/default/files/model-law-582.pdf" },
      { label: "NAIC — Life Insurance Consumer Information", url: "https://content.naic.org/consumer/life-insurance.htm" },
      { label: "FINRA — Insurance", url: "https://www.finra.org/investors/investing/investment-products/insurance" },
      { label: "Legal Information Institute — 26 U.S. Code 7702", url: "https://www.law.cornell.edu/uscode/text/26/7702" },
      { label: "Wisconsin Office of the Commissioner of Insurance — Consumer Alert on Universal Life Insurance", url: "https://oci.wi.gov/Pages/Regulation/CA20211203UniversalLifeInsurance.aspx" },
    ],
    defaultPreset: {
      annualPremium: 12000,
      yearsFunded: 20,
      currentAge: 40,
      projectToAge: 70,
      deathBenefit: 500000,
      capRatePct: 9,
      participationRatePct: 100,
      floorPct: 0,
      assumedIndexReturnPct: 7,
      variableReturns: true,
      coiPerThousand: 2.5,
      coiEscalationPct: 8,
      premiumLoadPct: 6,
      monthlyAdminFee: 10,
      surrenderChargePct: 10,
      surrenderChargeYears: 10,
      baseline: "401k",
      baselineReturnPct: 7,
      baselineExpenseRatioPct: 0.1,
      employerMatchPct: 50,
      taxRatePct: 24,
    },
  },
  // Zakat — competitor-monitor pass (2026-09-02): most zakat calculators hardcode a fixed dollar
  // nisab that goes stale within days of a gold/silver price move. This one takes today's metal
  // price as an input and derives the nisab threshold live, from the actual weight-based definition
  // (87.48g gold or 612.36g silver), the way it's actually meant to work.
  {
    id: "zakat",
    updated: "2026-09-02",
    islandId: "zakat",
    label: "Zakat",
    navOrder: 34,
    metaTitle: "Zakat Calculator: Live Nisab, 2.5% Estimate",
    metaDescription:
      "Free zakat calculator with a live nisab threshold based on today's gold or silver price. Enter your assets and debts to see the 2.5% zakat you owe.",
    targetKeyword: "zakat calculator",
    h1: "Zakat Calculator",
    introText:
      "A zakat calculator works out the 2.5% you owe on your zakatable wealth once it clears the nisab threshold, the minimum amount that must be reached before zakat becomes due. In the guides we publish here, every calculator is built around a number you can verify today. This one uses today's gold or silver price to derive the nisab threshold live, rather than hardcoding a dollar figure that can go wrong within days of a price move. Enter your cash, investments, gold, and silver, add any money owed to you, and subtract debts and bills due now. The calculator above then returns your zakatable wealth, your nisab threshold, and the zakat due if you clear it.",
    howItWorks:
      "Zakat is calculated as 2.5% of your net zakatable wealth, once two conditions are met: that wealth reaches the nisab threshold, and you've held it for one full lunar year, called the hawl. Miss either condition and no zakat is due yet on that portion of your wealth.\n\nThe nisab is defined as a weight of precious metal. [The Zakat Foundation of America](https://www.zakat.org/what-is-ni-ab-in-islam) puts the classical gold threshold at roughly 85 grams, while other zakat organizations, including [Islamic Relief Canada](https://www.islamicreliefcanada.org/our-work/zakat/zakat-on-gold), cite the more commonly used modern conversion of 87.48 grams of gold, or 612.36 grams of silver. This calculator defaults to the 87.48-gram gold figure and the 612.36-gram silver figure, and lets you enter today's price per gram for whichever metal you choose. That way the dollar threshold updates itself, instead of relying on a number that was only accurate on the day it was written. Most scholars recommend the silver standard by default. Silver's lower price per gram sets a lower dollar threshold, which brings more people into zakat eligibility and is treated as the more cautious, inclusive reading. The gold standard sets a materially higher bar. At a recent price of roughly $139 a gram, 87.48 grams of gold prices the gold nisab near $12,160, versus roughly $1,292 for the silver nisab at $2.11 a gram, a gap that matters most for someone whose wealth sits between the two thresholds.\n\nZakatable wealth adds up the assets zakat actually applies to and subtracts what you owe. On the asset side, that's cash and bank balances, gold and silver held as savings or investment (not classified as personal jewelry, where scholars disagree, covered below), investments and stock, business inventory, and money genuinely owed to you that you expect to collect. It excludes the home you live in, a car you use personally, and other personal-use items, since zakat targets wealth that's productive or held as savings. Everyday property you actually use doesn't count. On the liability side, subtract debts and bills due right now. A mortgage balance stretching years into the future doesn't count here. Only what's actually due today does. Once you have that net number, compare it to the nisab threshold: below it, no zakat is due; at or above it, multiply the full zakatable wealth by 2.5%.\n\nA worked example: say you hold $8,000 in cash and bank accounts and $5,000 in investments, no gold or silver, $1,500 in bills due now, and nothing owed to you. Zakatable wealth is $8,000 plus $5,000, minus $1,500, which comes to $11,500. Using the silver standard at $2.11 a gram, the nisab threshold is 612.36 grams times $2.11, about $1,292.08. Since $11,500 clears that easily, zakat due is 2.5% of $11,500, or $287.50. Check [Kitco's live gold and silver spot prices](https://www.kitco.com/charts/silver) for today's per-gram figure before you rely on the calculator's result, since a price even a few days old shifts the nisab threshold.",
    faqs: [
      {
        question: "What is zakat?",
        answer:
          "Zakat is one of the five pillars of Islam: an obligatory annual payment of 2.5% of a Muslim's net zakatable wealth, owed once that wealth reaches the nisab threshold and has been held for one full lunar year. It functions as a wealth purification and redistribution mechanism, distinct from sadaqah, which is voluntary charity given at any time in any amount.",
      },
      {
        question: "What is nisab?",
        answer:
          "Nisab is the minimum amount of wealth a Muslim must hold before zakat becomes due, defined as a weight of gold or silver rather than a fixed dollar figure. The most commonly used modern conversion sets it at 87.48 grams of gold or 612.36 grams of silver, though the [Zakat Foundation of America](https://www.zakat.org/what-is-ni-ab-in-islam) cites a slightly different classical gold conversion of roughly 85 grams. Because the dollar value of either standard moves with the metal's live price, the calculator above asks for today's price rather than assuming a fixed number. Which standard applies to you, and how jewelry and retirement accounts factor in, depends on your school of thought — see our [zakat calculation by madhab](/guides/zakat-calculation-by-madhab-hanafi-shafii-shia/) guide for the Hanafi, Shafi'i, Maliki, Hanbali, and Ja'fari differences.",
      },
      {
        question: "What assets are subject to zakat?",
        answer:
          "Cash and bank balances, gold and silver held as savings or investment, stocks and other investments, business inventory, and money owed to you that you genuinely expect to collect are all zakatable. A home you live in, a car you use personally, and everyday personal-use items are generally excluded, since zakat targets wealth that's productive or held as savings rather than property in active personal use. If you hold cryptocurrency, see our guide on [zakat on cryptocurrency](/guides/zakat-on-cryptocurrency-calculator-explained/) for how digital assets are classified and valued.",
      },
      {
        question: "How do I calculate zakat the right way?",
        answer:
          "Add up your zakatable assets, cash, gold, silver, investments, and money owed to you, then subtract debts and bills due now to get your net zakatable wealth. Compare that figure to the nisab threshold for the metal standard you're using. If your wealth meets or exceeds nisab and you've held it for a full lunar year, multiply the entire zakatable wealth by 2.5% to get the zakat due. Use the full figure here. The amount above nisab alone is a common calculation mistake. If you live under a state-administered system such as Malaysia's, see our [zakat calculator Malaysia by state](/guides/zakat-calculator-malaysia-by-state/) guide for how official collection and tax-rebate rules differ from this general calculation.",
      },
      {
        question: "Should I pay zakat on jewelry I wear?",
        answer:
          "Scholars disagree on this point. This calculator doesn't take a side. The Hanafi school generally holds that gold and silver jewelry is zakatable regardless of whether it's worn, since the underlying material carries zakat by its nature. Many scholars in the Shafi'i, Maliki, and Hanbali schools instead exempt jewelry that's genuinely worn for personal use, treating it more like a personal item than a store of wealth. If jewelry makes up a meaningful share of your assets, confirm which view your local Islamic center or a qualified scholar follows before you decide whether to include it above.",
      },
      {
        question: "Am I eligible to pay zakat?",
        answer:
          "Zakat is generally due from a Muslim adult of sound mind whose net zakatable wealth meets or exceeds the nisab threshold and has been held for one full lunar year. Below nisab, no zakat is owed. If your wealth dips below nisab at any point before that year is up, most scholars restart the clock once you cross the threshold again. A person whose wealth never reaches nisab isn't obligated to pay, though voluntary charity (sadaqah) is still encouraged at any level.",
      },
      {
        question: "How much zakat do I pay on savings of $200,000?",
        answer:
          "Assuming no debts are subtracted, $200,000 in zakatable savings clears nisab easily under either the gold or silver standard. The math is simple. $200,000 times 2.5% comes to $5,000 in zakat due. Subtract any debts or bills due now from the $200,000 first, if you have them. Zakat is calculated on the amount left after subtracting debts.",
      },
      {
        question: "Why does this calculator ask for today's gold or silver price instead of just showing a dollar amount?",
        answer:
          "Because the nisab is defined as a weight of metal. Gold and silver prices move daily, so a dollar figure fixed at launch is only accurate on the day it was published, and drifts further from correct every day after. Entering today's price per gram, easy to find from a live bullion-price source, keeps the threshold accurate whenever you actually run the numbers.",
      },
      {
        question: "Does this calculator issue a religious ruling (fatwa)?",
        answer:
          "No. It applies the standard 2.5% rate to the net zakatable wealth and nisab threshold you enter, which covers the arithmetic every school of thought agrees on. Points where scholars genuinely disagree, such as jewelry worn for personal use or how to treat a retirement account you can't access yet, aren't resolved by any calculator. Bring those specific questions to a qualified scholar or your local Islamic center.",
      },
      // ── Autocomplete-pass-auto 2026-09-16: currency / gold-silver-unit / debt / format / salary / business-inventory / catch-up FAQs ──
      {
        question: "Does this zakat calculator work in currencies other than US dollars?",
        answer:
          "Yes, this zakat calculator works in any currency. Rather than hardcoding a fixed dollar threshold, the tool derives your nisab baseline directly from the gold or silver price per gram you enter. The calculation remains accurate for any currency as long as you enter your assets, debts, and metal prices using that same unit consistently. You only need to look up today's local gold or silver price per gram in your own currency, as the calculator does not pull automated exchange rates.",
      },
      {
        question: "My gold is weighed in tola, not grams. How do I use it in this calculator?",
        answer:
          "Multiply your weight in tolas by 11.6638 to find the total in grams, since one South Asian tola equals [11.6638 grams](https://yconvert.com/convert/weight/tola-to-gram.php). Retail jewelers commonly round this conversion to 11.664 grams for daily transactions. Enter that converted gram figure into our calculator, which evaluates both gold and silver nisab standards to determine your zakat.",
      },
      {
        question: "How do a mortgage, other debt, or a 401(k) I can't access yet affect my zakat calculation?",
        answer:
          "Only debts and bills currently due reduce your zakatable wealth. You deduct this month's mortgage payment instead of the full remaining loan balance, because as Islamic scholar [Joe Bradford notes](https://joebradford.substack.com/p/how-to-calculate-your-zakat), future obligations do not reduce current assets. Treatment for a restricted 401(k) or pension remains an open scholarly debate. One view applying [classical ownership principles cited by Bradford](https://joebradford.substack.com/p/zakat-on-retirement-accounts-a-complete) holds that zakat is not owed on wealth you cannot access without penalty, while other scholars assess zakat annually on the estimated net balance after taxes and penalties. Our calculator does not provide an automatic restricted-account adjustment, so bring your specific plan details to a qualified scholar to determine which ruling to follow.",
      },
      {
        question: "Can I download this as an Excel sheet or template instead of using the calculator?",
        answer:
          "No, this calculator does not offer a downloadable Excel spreadsheet or offline template. It runs directly in your browser, with no built-in export, CSV download, or print button. To keep a record of your calculations, use your browser's print function to save the page as a PDF, or copy your asset figures into your own document.",
      },
      {
        question: "Do I owe zakat directly on my salary or income?",
        answer:
          "No, you do not owe zakat directly on your salary or income as you earn it. Zakat applies only to accumulated net wealth once your qualifying assets minus immediate debts reach the nisab threshold and you hold that balance for one full lunar year (the hawl). Any portion of your paycheck spent on living expenses during the year is never zakatable. Your earnings only count toward zakat if you save them and that surplus remains part of your accumulated wealth at the one-year mark.",
      },
      {
        question: "How do I value business inventory for zakat?",
        answer:
          "Value business inventory at its current resale value on your zakat due date rather than its original cost. Only goods held for resale count. Equipment, machinery, and fixtures used to run the business remain exempt. Because this calculator does not have a dedicated inventory field, add that total resale figure to your zakatable assets alongside cash and investments.",
      },
      {
        question: "How do I calculate zakat I owe from previous years I didn't pay?",
        answer:
          "Calculate missed zakat sequentially year by year, treating each unpaid year's zakat as a debt that reduces your zakatable wealth before you figure the next year's balance. As documented by [SeekersGuidance](https://seekersguidance.org/answers/hanafi-fiqh/how-do-i-pay-zakat-from-previous-years/), if you owed zakat on 500 grams of gold, year one requires 2.5% (12.5 grams), leaving 487.5 grams subject to zakat in year two. Because our calculator evaluates one year at a time, you must run it separately for each missed year. Manually deduct the previous year's unpaid zakat from your assets before calculating each subsequent year.",
      },
    ],
    sources: [
      { label: "Zakat Foundation of America — What Is Nisab in Islam?", url: "https://www.zakat.org/what-is-ni-ab-in-islam" },
      { label: "Islamic Relief Canada — Zakat on Gold", url: "https://www.islamicreliefcanada.org/our-work/zakat/zakat-on-gold" },
      { label: "Kitco — Live Gold and Silver Spot Prices", url: "https://www.kitco.com/charts/silver" },
      { label: "Yconvert — Tola to Gram Converter", url: "https://yconvert.com/convert/weight/tola-to-gram.php" },
      { label: "Joe Bradford — How to Calculate Your Zakat", url: "https://joebradford.substack.com/p/how-to-calculate-your-zakat" },
      { label: "Joe Bradford — Zakat on Retirement Accounts", url: "https://joebradford.substack.com/p/zakat-on-retirement-accounts-a-complete" },
      { label: "SeekersGuidance — How Do I Pay Zakat from Previous Years?", url: "https://seekersguidance.org/answers/hanafi-fiqh/how-do-i-pay-zakat-from-previous-years/" },
    ],
    defaultPreset: {
      cashAndBank: 8000,
      investmentsAndStock: 5000,
      goldValue: 0,
      silverValue: 0,
      receivables: 0,
      debtsDueNow: 1500,
      nisabStandard: "silver",
      metalPricePerGram: 2.11,
    },
  },
  // Competitor-monitor pass (2026-09-07): present-value needs-based life insurance calculator --
  // most free "how much life insurance" tools use a flat income multiple; this one discounts the
  // income-replacement years at a stated real rate and nets out debt, final expenses, an education
  // fund, existing coverage, and liquid savings.
  {
    id: "life-insurance-needs",
    updated: "2026-09-07",
    islandId: "life-insurance-needs",
    label: "Life Insurance Needs",
    navOrder: 35,
    metaTitle: "Life Insurance Needs Calculator: Find Your Coverage",
    metaDescription:
      "Use our life insurance needs calculator to find your coverage amount using present-value income replacement, debt balances, and existing household savings.",
    targetKeyword: "life insurance needs calculator",
    h1: "Life Insurance Needs Calculator",
    introText:
      "A life insurance needs calculator determines the total death benefit required to protect your dependents if your income disappears. The math is straightforward. At ModernWallet, we calculate recommended coverage by adding future income needs to existing debts and subtracting liquid household assets. Consider an illustrative household. Assume you need to replace $70,000 in annual income for 15 years. You also carry $10,000 in personal debt and a $250,000 mortgage balance. You budget $15,000 for final expenses and $60,000 for a child's college fund. These obligations total $335,000 on top of your income replacement.\n\nYour income replacement does not require a simple multiplication of $70,000 by 15 years. Invested lump sums earn returns over time. Discounted at a 3% real annual rate, that 15-year income stream equals roughly $835,655 today. Now subtract your existing resources. If you have $50,000 in current coverage and $30,000 in liquid savings, your family holds $80,000 in assets. Combining those figures leaves a recommended policy amount of approximately $1,090,655. This worked scenario reflects our baseline assumptions, but your own coverage target will depend entirely on your specific household balance sheet.",
    howItWorks:
      "The calculator establishes your target coverage through a three-part equation: recommended coverage equals income replacement present value plus total obligations minus total resources. Income replacement forms the foundation. Most online tools simply multiply your annual salary by an arbitrary number of years. That method overstates your need. A lump sum received today does not sit idle in a vault. When your family invests that money, the principal generates interest while they withdraw annual income. Because the remaining balance continues compounding, a smaller starting lump sum provides the exact same stream of income.\n\nOur formula discounts your income replacement using an annual real return of 3%. A real rate accounts for inflation, meaning the investment growth matches your family's future purchasing power. To calculate this stream, the tool applies the present value formula for an ordinary annuity: annual income multiplied by the factor (1 - (1 + 0.03)^-years) divided by 0.03. In this formula, the years variable represents how long your dependents need support. This duration typically matches the years until your youngest child reaches adulthood or your spouse reaches retirement. For a 15-year horizon, each dollar of annual income requires roughly $11.94 in upfront principal rather than $15.00. The difference is substantial. This math keeps your coverage target realistic. It ensures your family receives adequate financial security without burdening you with unnecessarily expensive monthly insurance premiums.\n\nNext, the calculator adds your family's explicit financial obligations and subtracts existing assets. Obligations include outstanding debts like credit cards, auto loans, student loans, your remaining mortgage balance, and dedicated college savings funds. College funds should reflect planned contributions per child. It also incorporates final expenses, such as funeral and burial costs, which you can evaluate further in our [final expense insurance vs. whole life insurance guide](/compare/final-expense-insurance-vs-whole-life-insurance/). Liquid assets offset these liabilities. The model subtracts existing life insurance policies and cash reserves. Existing retirement balances can also be included if a surviving spouse would tap them immediately. The net result is your recommended death benefit, floored at zero so negative totals show zero coverage needed.",
    faqs: [
      { question: "How much life insurance do I actually need?", answer: "You need enough life insurance to cover your family's future living expenses and outstanding debts minus the assets you already own. Start with income replacement. Calculate how many years your dependents will rely on your earnings to cover food, housing, and other daily costs. Add your outstanding liabilities, such as your mortgage, personal loans, and future college tuition for your children. Include final estate and funeral expenses. Once you have that total, subtract your liquid savings, investment accounts, and any existing life insurance coverage. Our answer changes if your household balance sheet shifts substantially. If you pay off your mortgage or your children become financially independent, your required coverage drops. Retiring changes the calculation as well. Test your specific numbers in our calculator above to find your exact coverage target." },
      { question: "Is a flat '10x your income' rule good enough?", answer: "A flat multiple of your income is not good enough because it ignores your debts, family size, and accumulated savings. Rules of thumb treat everyone identically. A 30-year-old earning $80,000 with three toddlers and a $400,000 mortgage has different needs than a 55-year-old with no dependents. Multiplying salary by 10 leaves the young parent underinsured. That same calculation forces the older worker to buy unnecessary coverage. Real planning demands specific balance sheet numbers. You must account for actual liabilities, education costs, and existing investments. A personalized formula prevents both dangerous coverage gaps and wasted monthly premiums." },
      { question: "What is the difference between term and permanent life insurance for this calculator's purpose?", answer: "This calculator determines your overall coverage amount, which applies equally whether you choose term or permanent insurance. Term insurance lasts for a set duration, such as 10, 20, or 30 years. It pays a benefit only if death occurs during that term. Premiums remain level throughout the contract. Permanent coverage lasts for your entire lifetime and includes a cash value account, but it costs far more. Most families choose term life to cover income replacement years affordably. You can explore policy structures in our [term life vs. universal life insurance comparison](/compare/term-life-vs-universal-life-insurance/). For readers focusing purely on long-term wealth rather than income protection, our [retirement planning guides](/retirement/) offer relevant analysis." },
      { question: "Do I need life insurance if I have no kids or debt?", answer: "You generally do not need life insurance if nobody depends on your income and you have no shared debt. Life insurance exists to replace financial support. Single individuals without dependents or co-signers rarely need substantial coverage. This tool is not for households that have already achieved financial independence. Personal savings can cover modest obligations. You might still consider coverage if you financially support aging parents. A small policy also locks in insurability while you are young and healthy. Modest burial policies can prevent funeral costs from falling on relatives. Otherwise, putting your money into emergency reserves or investments makes better financial sense." },
      { question: "Why does this calculator use a discount rate instead of just multiplying my income by the years?", answer: "We use a 3% real discount rate because death benefits are paid out as an immediate lump sum that generates investment returns. Simple multiplication ignores compound growth. If your family needs $70,000 annually for 15 years, multiplying yields $1,050,000. That calculation is misleading. Survivors invest the death benefit. As they withdraw $70,000 each year for living expenses, the remaining money keeps earning returns. At an inflation-adjusted 3% rate, roughly $835,655 in initial principal funds all 15 annual payments. A flat multiplication forces you to buy unneeded coverage. Present value math matches real financial behavior." },
      { question: "Where should I buy life insurance and how do I shop for coverage?", answer: "You should purchase life insurance through licensed insurance carriers or independent brokers who can compare multiple underwriting guidelines. Shop around across multiple companies. Underwriting criteria differ a lot among carriers. Your premium depends on your age, health history, tobacco status, coverage amount, and term length. Insurers examine medical records to assign your risk rating. Because term insurance is largely standardized, you can focus on insurer financial strength and competitive pricing. Avoid buying unnecessary riders that inflate monthly bills. Once you identify your coverage target with our calculator, get quotes from licensed brokers to secure your policy." },
      { question: "What key terms and definitions should I know before buying a policy?", answer: "Understanding five basic insurance terms makes comparing policies straightforward. The death benefit is the tax-free lump sum paid to your beneficiaries. Beneficiaries are the people or trusts designated to receive the payout. The premium is the scheduled payment required to maintain coverage. A term is the fixed number of years your policy stays in force before it expires. Common terms are 10, 20, and 30 years. Cash value is a savings component found only in permanent policies. Term insurance carries no cash value. Mastering these core definitions ensures you buy only the features your family actually needs." },
    ],
    sources: [
      { label: "The Modern Wallet, Term Life vs. Universal Life Insurance Guide", url: "/compare/term-life-vs-universal-life-insurance/" },
      { label: "The Modern Wallet, Final Expense vs. Whole Life Insurance Guide", url: "/compare/final-expense-insurance-vs-whole-life-insurance/" },
    ],
    defaultPreset: {
      annualIncome: 70000,
      yearsToReplace: 15,
      otherDebt: 10000,
      mortgageBalance: 250000,
      finalExpenses: 15000,
      educationFund: 60000,
      existingCoverage: 50000,
      liquidSavings: 30000,
    },
  },
  // Competitor-monitor pass (2026-09-07): operating cash flow (indirect method, FASB ASC 230) --
  // built for the business-financing vertical so an SMB owner can check their own cash-flow
  // health before shopping for a loan or line of credit.
  {
    id: "operating-cash-flow",
    updated: "2026-09-23",
    islandId: "operating-cash-flow",
    label: "Operating Cash Flow",
    navOrder: 36,
    metaTitle: "Operating Cash Flow Calculator: Cash from Operations",
    metaDescription:
      "Use our free operating cash flow calculator to measure the cash your core business generates using net income, non-cash charges, and working capital changes.",
    targetKeyword: "operating cash flow calculator",
    h1: "Operating Cash Flow Calculator",
    introText:
      "An operating cash flow calculator measures the net cash a business generates from its regular operations over a given period. Net income records revenue and expenses when earned or incurred, but operating cash flow tracks the actual dollars moving into and out of your bank account. For example, a business with $120,000 in net income, $25,000 in depreciation, and $5,000 in amortization has $30,000 in non-cash add-backs. If accounts receivable grew by $15,000, inventory grew by $10,000, and accounts payable grew by $8,000 during the same period, working capital tied up $17,000 in net cash. Adding the $30,000 in non-cash expenses and subtracting the $17,000 working capital change leaves $133,000 in operating cash flow.\n\nAt ModernWallet, we built this operating cash flow calculator to help operators evaluate real liquidity before taking on debt or signing a bank covenant. Commercial lenders evaluate this metric closely. Accounting profit cannot service monthly loan payments if customers have not paid their invoices. Enter your net income, non-cash charges, and working capital movements above to calculate your cash from operations instantly.",
    howItWorks:
      "The calculator uses the indirect method defined under Financial Accounting Standards Board (FASB) Accounting Standards Codification (ASC) Topic 230. This approach starts with net income from the bottom of the income statement and reconciles it back to cash. Accrual accounting records revenue when billed and expenses when incurred. Operating cash flow tracks when money actually moves. The operating cash flow formula adjusts net income through two steps: adding back non-cash expenses and calculating the net change in operating working capital balances. In plain terms, operating cash flow equals net income plus non-cash add-backs plus working capital change.\n\nNon-cash add-backs include depreciation and amortization. Depreciation spreads the purchase cost of tangible equipment over its useful life, while amortization does the same for intangible assets like software licenses. Because neither expense requires writing a check in the current operating period, both are added back to net income in full. Working capital adjustments track current operating assets and liabilities. When accounts receivable increase, customers owe money for delivered goods. The company recognized revenue on paper, but cash has not arrived yet. When inventory increases, cash was spent on goods that remain unsold. Both asset increases tie up liquidity and are subtracted from net income. When accounts payable increase, the company purchased supplies on vendor credit. Delaying that cash outflow preserves bank balances, so growing payables are added.\n\nThis calculator isolates cash generated strictly by core business operations. It excludes cash flows from investing activities, such as purchasing machinery or selling real estate. It also excludes cash flows from financing activities, such as issuing equity, drawing on a [business line of credit](/business-line-of-credit/), or distributing dividends to owners. A business can show cash in the bank after securing a loan, but that wire represents financing cash rather than operating cash. Isolating operations shows whether daily trading sustains the business. If working capital absorbs cash faster than operations produce it, measuring your cash turnover speed is the logical next step. Our [cash conversion cycle calculator](/cash-conversion-cycle/) pinpoints whether that drag stems from slow collections, excess inventory, or early vendor payments. Want the figure after capital spending too? See our [free cash flow calculator and DCF valuation guide](/guides/free-cash-flow-calculator-and-dcf-valuation-explained/) for the one extra step that turns this operating number into free cash flow.",
    faqs: [
      { question: "What is operating cash flow?", answer: "Operating cash flow is the net dollar amount a company generates from its regular, ongoing business activities over a specific period. It measures cash produced by delivering services or manufacturing goods, excluding transactions related to capital investments or outside financing. To find operating cash flow, companies examine the cash flow statement, where it appears as the first major section under cash flows from operating activities. It captures the core financial health of an enterprise by stripping out paper gains, paper losses, and non-cash accounting entries. If a software company sells annual subscriptions, operating cash flow reflects the cash collected from users minus cash paid for hosting, salaries, office space, and routine administrative overhead. It does not count money spent acquiring real estate, cash paid to buy back shares, or incoming funds from a bank loan. A business that generates positive operating cash flow can fund daily operations, replace worn equipment, and service debt without relying on continuous outside capital." },
      { question: "Is operating cash flow the same as net income?", answer: "No, operating cash flow is not the same as net income. Net income is an accounting calculation of revenue minus expenses under accrual rules, while operating cash flow measures actual cash received and disbursed by core operations. Two major discrepancies separate the two metrics. The first discrepancy involves non-cash expenses. Net income subtracts depreciation on physical equipment and amortization of intangible assets, which reduces stated profit on paper even though zero dollars left the bank. The operating cash flow calculation adds those expenses back. The second discrepancy involves timing differences in working capital. Under accrual accounting, sending an invoice immediately records revenue on the income statement, increasing net income. If the client takes 90 days to settle the bill, net income rises today, but operating cash flow does not change until the payment deposits into the account. Similarly, buying raw inventory with cash depletes bank balances immediately, but that expense only hits net income later as cost of goods sold when items are sold. Because of these timing gaps, a company can report high net income while running out of cash, or report an accounting loss while generating cash." },
      { question: "What does negative operating cash flow mean for my business?", answer: "Negative operating cash flow means a company spent more cash supporting its core operations than it collected from customers during that period. This indicates that regular trading consumed cash reserves rather than adding to them. A single negative period is not always an emergency if it reflects deliberate operational expansion, such as a seasonal retailer building inventory ahead of peak shopping months. However, persistent negative operating cash flow creates severe credit risk. Commercial banks evaluate operating cash flow when auditing debt service covenants. If core operations burn cash, the business cannot pay interest or principal from daily trading. It must fund debt service by selling assets, raising outside equity, or taking out expensive bridge financing like a [merchant cash advance](/merchant-cash-advance/). A company facing sustained negative cash flow should audit its receivables aging report to see which clients are late, evaluate obsolete stock tying up cash, and renegotiate vendor deadlines. Relying on continuous debt to patch an operating deficit increases leverage while the underlying operations remain cash-negative." },
      { question: "How can I improve my operating cash flow?", answer: "A business can improve operating cash flow by accelerating customer collections, reducing inventory holding levels, and negotiating longer payment terms with vendors. Each of these three actions corresponds directly to a working capital component in the operating cash flow formula. First, reduce accounts receivable by invoicing immediately upon delivery, offering early-payment discounts like 2% for payment within ten days, and requiring upfront deposits on large orders. Every dollar collected sooner turns outstanding receivables into usable bank deposits. Second, adjust purchasing cycles to reduce inventory on hand. Excess inventory represents cash spent on raw materials or finished products sitting in a warehouse without generating a return. Adopting just-in-time restocking releases cash that would otherwise stay locked in physical stock. Third, negotiate longer vendor payment terms, such as moving from net-30 to net-60 days with major suppliers. Extending accounts payable lets you keep cash in your account longer without incurring interest charges. Tracking these operational levers through our [cash conversion cycle calculator](/cash-conversion-cycle/) reveals how many days cash remains trapped in working capital from the initial supplier order until final customer collection." },
      { question: "What is a good operating cash flow number?", answer: "A good operating cash flow number is positive, grows consistently over time, and exceeds both net income and current debt service obligations. There is no universal dollar target or single industry average that fits every company. Appropriate cash benchmarks vary by industry, company size, and growth stage. A mature manufacturing firm with heavy machinery should generate operating cash flow well above net income because substantial depreciation charges get added back to cash. In contrast, an early-stage distribution business expanding rapidly may see operating cash flow lag net income as it builds regional inventory and extends terms to win enterprise accounts. Instead of comparing your business to an external benchmark, evaluate two internal metrics: your period-over-period trend, and whether operating cash flow comfortably covers your annual loan principal and interest payments. Your specific lender sets the exact coverage ratio it requires, so confirm that number directly with them rather than assuming a fixed rule. If operating cash flow declines over two consecutive quarters while revenue rises, rapid sales growth is likely masking an underlying working capital leak." },
      { question: "How long does it take for operating cash flow to double?", answer: "There is no standard timeline, because growth depends on your reinvestment rate, pricing, and how well you manage working capital. A business doubles its operating cash flow by widening margins, growing sales volume, or cutting the cash trapped in receivables and inventory, not by waiting out a fixed clock. Cash flow can double in a single year if a company drops an unprofitable product line, renegotiates supplier pricing, and shortens its average collection period. It can also stay flat even as revenue doubles, if all of that extra profit sits in unpaid invoices instead of the bank account. Rather than projecting a doubling date, track your own rolling twelve-month operating cash flow and check that it keeps pace with your top-line sales growth." },
      { question: "Why do commercial lenders review operating cash flow instead of net income?", answer: "Commercial lenders review operating cash flow because cash pays loan debt, whereas accounting profit does not. A business can report positive net income on an income statement while lacking the liquid funds required to make scheduled monthly loan payments. When an underwriter reviews an application for a commercial term loan or a [business line of credit](/business-line-of-credit/), their primary concern is repayment reliability. Net income can be distorted by accrual accounting, such as booking large invoices to customers who may never pay or capitalizing development expenses. Operating cash flow cuts through accounting conventions to show the actual cash surplus generated by running the enterprise. Lenders use this figure to calculate debt service coverage ratios, comparing available operating cash against total annual debt obligations. If a company generates $200,000 in net income but produces negative $50,000 in operating cash flow due to delinquent receivables, a bank will hesitate to extend credit. Core operations must generate real cash to prove that the business can service debt without requiring emergency refinancing." },
      { question: "What is the difference between the direct and indirect method for calculating operating cash flow?", answer: "This calculator uses the indirect method, which begins with net income, adds back non-cash charges like depreciation, and adjusts for balance sheet changes in working capital. The direct method instead lists actual cash collections from customers and subtracts cash paid directly to suppliers and employees line by line. Under Financial Accounting Standards Board (FASB) Accounting Standards Codification (ASC) 230, both methods must arrive at the identical total operating cash flow figure and differ only in how they present the underlying data." },
      { question: "What is the operating cash flow ratio, and how is it different from the operating cash flow margin?", answer: "The operating cash flow (OCF) ratio divides operating cash flow by current liabilities to measure liquidity, where a result above 1.0 indicates that cash from operations alone covers near-term obligations. In contrast, the operating cash flow margin divides operating cash flow by revenue to measure efficiency, showing what percentage of every revenue dollar converts into spendable cash. Because liquidity and revenue conversion answer completely different financial questions, a business should not treat the two metrics interchangeably. Using this page's $133,000 OCF alongside an illustrative $100,000 in current liabilities produces an OCF ratio of 1.33, whereas pairing that $133,000 with an illustrative $1,000,000 in revenue yields a 13.3% margin." },
      { question: "Is there a cash flow calculator for my mortgage, retirement, or personal budget instead of a business?", answer: "This calculator is scoped strictly to business operating cash flow rather than personal finances. If you are financing a property or preparing for your post-career years, use [the mortgage calculator](/mortgage/) to evaluate a home loan or [the retirement calculator](/retirement/) for retirement income planning. To track everyday household cash inflows and map out a personal spending plan, manage your numbers with [the monthly budget calculator](/budget/)." },
    ],
    sources: [
      { label: "Financial Accounting Standards Board (FASB) - Statement of Cash Flows (Topic 230)", url: "https://www.fasb.org" },
    ],
    defaultPreset: {
      netIncome: 120000,
      depreciation: 25000,
      amortization: 5000,
      changeInReceivables: 15000,
      changeInInventory: 10000,
      changeInPayables: 8000,
      otherAdjustments: 0,
    },
  },
  // Competitor-monitor pass (2026-09-07): cash conversion cycle (DIO + DSO - DPO) -- built for
  // the business-financing vertical so an SMB owner can size how much short-term financing their
  // own operating cycle actually needs, rather than guessing.
  {
    id: "cash-conversion-cycle",
    updated: "2026-09-23",
    islandId: "cash-conversion-cycle",
    label: "Cash Conversion Cycle",
    navOrder: 37,
    metaTitle: "Cash Conversion Cycle Calculator: Measure Your Cash Gap",
    metaDescription:
      "Use this cash conversion cycle calculator to find how long cash stays tied up in inventory and receivables, and plan working capital financing.",
    targetKeyword: "cash conversion cycle calculator",
    h1: "Cash Conversion Cycle Calculator",
    introText:
      "A cash conversion cycle calculator measures the number of days a business takes to convert inventory investments into cash collections from customers. It tracks your working capital timeline. For example, take a business with $600,000 in annual cost of goods sold and $1,000,000 in annual revenue. It maintains $90,000 in average inventory, $110,000 in average receivables, and $70,000 in average payables over a 365-day year. Its inventory sits for 54.8 days. Customer payments take 40.2 days to arrive. The company takes 42.6 days to pay its own suppliers. This produces a cash conversion cycle of 52.4 days. Every dollar invested in inventory remains tied up for over seven weeks before flowing back into the company.\n\nAt ModernWallet, we see business owners use this metric to decide how much financing they need to bridge operating gaps. That 52.4-day span is a funding gap. You have paid your vendors, but customer cash has not yet arrived. Without cash reserves, you must finance those 52.4 days of operations. Many owners guess their financing needs and take on excess debt. This cash conversion cycle calculator provides an exact day count based on your financial statements. You can immediately see whether collections, inventory turnover, or vendor terms drain working capital.",
    howItWorks:
      "The cash conversion cycle formula unites three balance-sheet ratios into one timeline. It measures the days your cash remains locked away in operations. The calculation starts with Days Inventory Outstanding (DIO). DIO tracks how many days, on average, inventory sits in your warehouse before selling. You calculate DIO as average inventory divided by cost of goods sold, multiplied by the period days. Using our defaults, $90,000 divided by $600,000 times 365 days gives 54.8 days. Next, Days Sales Outstanding (DSO) measures collection speed. DSO calculates how many days it takes to collect cash after completing a sale. The formula divides average accounts receivable by total revenue, then multiplies by the period length. Here, $110,000 divided by $1,000,000 across 365 days equals 40.2 days. Combined, DIO and DSO form the gross operating cycle. In this case, that operating cycle spans 95.0 days. Your capital stays locked in goods and receivables throughout that span.\n\nThird, Days Payable Outstanding (DPO) accounts for the credit your suppliers extend to you. DPO measures how many days your business takes to pay its own vendors. You calculate DPO by dividing average accounts payable by cost of goods sold, then multiplying by period days. Our default example divides $70,000 by $600,000 times 365 days to reach 42.6 days. Supplier credit delays your cash outflow. Because your vendors finance that portion of your operating timeline, you subtract DPO from the sum of DIO and DSO. The final formula is CCC = DIO + DSO - DPO. Subtracting 42.6 days from 95.0 days leaves a net cash conversion cycle of 52.4 days. You can run this calculation across 365 days for a full calendar year or 90 days for a financial quarter. All balance sheet averages and income statement metrics must match the chosen period. Mismatched timeframes distort the output. Pairing annual cost data with quarterly payables ruins the calculation.\n\nSome companies generate a negative cash conversion cycle. This condition occurs when DPO exceeds the combined total of DIO and DSO. A high-volume grocery store provides a clear example. The store turns over food inventory in days and collects debit or cash payments at checkout immediately. Meanwhile, it negotiates 30 to 60 days to pay wholesale food distributors. Suppliers fund the daily operation. The grocer receives cash from customers weeks before paying its vendor invoices. For businesses with positive cycles, slow customer payments create an immediate cash gap. That delay forces borrowing. Owners frequently use a [business line of credit](/business-line-of-credit/) to bridge seasonal inventory builds. Others rely on [invoice factoring](/invoice-factoring/) to advance cash against unpaid invoices or take a [merchant cash advance](/merchant-cash-advance/) against future sales. Pairing this tool with an [operating cash flow](/operating-cash-flow/) analysis reveals whether internal cash generation can sustain growth without taking on expensive debt. Tracking this metric regularly helps management protect liquidity. For the distinct, capital-spending-adjusted number analysts use in valuation, see our [free cash flow calculator and DCF valuation guide](/guides/free-cash-flow-calculator-and-dcf-valuation-explained/).",
    faqs: [
      { question: "What is the cash conversion cycle?", answer: "The cash conversion cycle (CCC) measures the time in days between paying cash for inventory and collecting cash from customer sales. It tracks how efficiently a company manages working capital across procurement, storage, and customer billing. The formula adds Days Inventory Outstanding (DIO) to Days Sales Outstanding (DSO), then subtracts Days Payable Outstanding (DPO). The sum of DIO and DSO represents the gross operating cycle. That total shows how long operations take from inventory arrival to final invoice delivery. Subtracting DPO accounts for the trade credit extended by your suppliers. A cycle of 50 days means cash remains tied up in operations for 50 days before returning to bank accounts. Shorter cycles free up liquidity. Longer cycles tie up cash and increase borrowing needs. Businesses calculate this figure quarterly or annually to monitor operational discipline. Rising cycle times often signal emerging cash flow bottlenecks. Fast action preserves operating liquidity." },
      { question: "What is a negative cash conversion cycle and is it good?", answer: "A negative cash conversion cycle means a business collects money from sales before paying its suppliers for the goods sold. This condition occurs when Days Payable Outstanding exceeds the combined total of Days Inventory Outstanding and Days Sales Outstanding. Yes, a negative cycle is advantageous because suppliers effectively finance daily operations. Cash arrives before bills come due. High-turnover retail businesses routinely maintain negative cycles. They sell goods within days and collect electronic or cash payments at checkout immediately. At the same time, they negotiate 30-day to 60-day payment terms with distributors. The business holds customer cash for weeks before disbursing it to vendors. This creates interest-free operational funding. Management can hold that money in short-term interest accounts before paying invoices. However, this structure depends entirely on predictable sales velocity. If sales drop abruptly, supplier invoices still arrive on schedule. Prudent cash reserves remain necessary." },
      { question: "How do I lower my cash conversion cycle?", answer: "You lower your cash conversion cycle by reducing inventory holding days, collecting receivables faster, or extending supplier payment timelines. Each lever targets one specific formula component. First, decrease Days Inventory Outstanding by ordering smaller batches and liquidating stagnant inventory. Trimming excess stock frees trapped capital. Automated inventory tracking prevents overstocking finished goods. Second, decrease Days Sales Outstanding by enforcing strict credit terms and invoicing promptly upon delivery. Offering small early-payment discounts can accelerate collections. In our default model, shortening collection by 10 days drops DSO from 40.2 to 30.2 days. That adjustment cuts the overall cycle from 52.4 to 42.4 days. Third, increase Days Payable Outstanding by negotiating 45-day or 60-day terms with key vendors. Never delay payments past invoice due dates to artificially boost DPO. Damaging supplier trust destroys future purchasing flexibility. Small improvements across all three ratios compound into substantial cash relief." },
      { question: "What is a good cash conversion cycle number?", answer: "A good cash conversion cycle varies widely across business sectors, making internal period-over-period comparisons more useful than external industry averages. Capital requirements differ by business model. A service company carrying zero physical inventory often runs one of the shortest cycles, since its timeline reflects billing collections alone. Custom equipment manufacturers typically run one of the longest, because long production phases, specialized raw materials, and extended wholesale credit terms all add days you cannot shortcut. Because capital models vary, comparing a retailer to an industrial contractor makes little sense. Focus on your historical trajectory instead. Track your number each quarter. A rising cycle warns that working capital is stalling in warehouses or uncollected invoices. A shrinking cycle proves that operating cash is returning to the business faster. Aim for a steady downward trend that protects liquidity during demand shifts." },
      { question: "How does the cash conversion cycle relate to needing a business loan or line of credit?", answer: "The cash conversion cycle dictates the exact funding gap that business loans and credit facilities are designed to bridge. A positive cycle means operating expenses occur before customer cash arrives. When your cycle is 52.4 days, your business must fund almost two months of expenses out of pocket. Rapid sales growth worsens this strain. Each new order requires upfront inventory purchases and labor before generating cash. To survive that delay, companies turn to commercial credit. A revolving [business line of credit](/business-line-of-credit/) provides flexible liquidity to cover supplier invoices and payroll during long cycles. If unpaid customer invoices drive the delay, [invoice factoring](/invoice-factoring/) converts outstanding receivables into instant cash. Businesses needing fast inventory capital sometimes choose a [merchant cash advance](/merchant-cash-advance/) to fund stock purchases against future sales. Calculating your cycle ensures you borrow only what your operating timeline demands. Matching facility size to your cash gap prevents costly overborrowing." },
      { question: "Can I calculate the cash conversion cycle in Excel?", answer: "Yes, you can calculate the cash conversion cycle (CCC) in Excel, though this calculator page already does this calculation for free online. To build your own spreadsheet, use three formulas. DIO equals average inventory divided by COGS, times the period days. DSO equals average receivables divided by revenue, times the period days. DPO equals average payables divided by COGS, times the period days. CCC equals DIO plus DSO minus DPO. In our 365-day worked example, $90,000 average inventory on $600,000 cost of goods sold (COGS) produces 54.8 days DIO, and $110,000 average receivables on $1,000,000 revenue produces 40.2 days DSO. Subtracting 42.6 days DPO ($70,000 average payables on $600,000 COGS) from that subtotal yields the final CCC of 52.4 days." },
    ],
    defaultPreset: {
      cogs: 600000,
      averageInventory: 90000,
      revenue: 1000000,
      averageReceivables: 110000,
      averagePayables: 70000,
      periodDays: 365,
    },
  },
  MCA_HUB,
  FACTORING_HUB,
  LOC_HUB,
  SELF_EMPLOYMENT_TAX_HUB,
  MILEAGE_DEDUCTION_HUB,
  FREELANCE_RATE_HUB,
  S_CORP_TAX_HUB,
  // Hurricane Deductible calculator — x-trends pass (2026-10-12). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-12-xtrends/drafts/).
  {
    id: "hurricane-deductible-calculator",
    islandId: "hurricane-deductible-calculator",
    label: "Hurricane Deductible",
    navOrder: 49,
    metaTitle: "Hurricane Deductible Calculator for Florida Homeowners",
    metaDescription:
      "Free hurricane deductible calculator. Turn a 2%, 5%, or 10% Florida hurricane deductible into dollars and see what you pay and what the insurer pays.",
    targetKeyword: "hurricane deductible calculator",
    h1: "Hurricane Deductible Calculator",
    introText:
      "A hurricane deductible calculator turns a Florida hurricane deductible into dollars by multiplying the deductible percentage by the dwelling coverage limit. Enter the dwelling limit, the deductible option, and the amount of covered hurricane damage in the calculator above, plus any part of the deductible an earlier hurricane already used this year and your policy's all-other-perils deductible (it starts at $1,000, the figure in the Florida CFO example). It returns the deductible, what you pay, what the insurer pays, and the balance left for any later hurricane this calendar year.\n\nFor example, take a $300,000 dwelling limit. A 2% hurricane deductible on that limit comes to $6,000. At 5% the same limit carries a $15,000 deductible, and the 10% option raises it to $30,000. Say a hurricane causes $40,000 of covered damage and the policy carries the 5% option. You pay the $15,000 deductible and the insurer pays the remaining $25,000. Under the 10% option, $9,000 of damage falls short of the $30,000 deductible, so you pay all of it and the insurer pays nothing.",
    howItWorks:
      "The calculator multiplies the hurricane deductible percentage by the dwelling coverage limit to get the deductible in dollars. Under the rules published by [Florida's Chief Financial Officer (CFO)](https://myfloridacfo.com/division/consumers/consumerprotections/floridashurricanedeductible), insurers must offer hurricane deductible options of $500, 2%, 5%, or 10% of the dwelling limit, with exceptions for higher-value homes. The declarations page must list the hurricane deductible as a dollar amount even when it is a percentage, so you can enter that figure as a flat amount or let the calculator work it out from the limit.\n\nUsing the $300,000 dwelling limit from the example above, the 2% option produces a $6,000 deductible. The 5% option produces $15,000. The 10% option produces $30,000. The insurer's share is the covered damage minus the deductible that applies, and it never drops below zero. On $40,000 of damage with the 5% deductible, the insurer pays $25,000. On $9,000 of damage against the 10% deductible of $30,000, the insurer pays nothing, and the calculator shows a note that you pay the whole amount.\n\nThe hurricane deductible applies from the time the National Hurricane Center issues a hurricane watch or warning for any part of Florida until 72 hours after the last watch or warning ends. The storm must be a hurricane declared by the National Hurricane Center. While the hurricane deductible applies to a claim, no other deductible under the policy can be applied, so the calculator uses one deductible per claim.\n\nThe hurricane deductible runs on an annual basis across all covered hurricane losses in the calendar year, for policies from the same insurer or insurer group. If an earlier hurricane used only part of it, the next claim's deductible is the greater of the balance left or the all-other-perils deductible. The CFO's example uses a $200,000 policy with a 2% hurricane deductible, which is $4,000. Its all-other-perils deductible is $1,000. The first hurricane causes $2,000 of damage, so the policyholder pays all of it and $2,000 of the hurricane deductible remains. The second hurricane causes $5,000 of damage, and the $2,000 balance is greater than the $1,000 deductible. The insurer pays $3,000, and any later hurricane claim that year carries the $1,000 deductible.\n\nThis hurricane deductible calculator follows Florida's rules for personal residential policies, and other states' wind and hurricane deductibles work differently and are not modeled. It does not model deductibles applied per structure, exclusions, or coinsurance. Its result is an estimate, and the insurer's adjuster decides how a claim is applied. Under [section 627.70132, Florida Statutes](https://www.flsenate.gov/Laws/Statutes/2025/627.70132), a claim is barred unless the insurer gets notice within 1 year after the date of loss, and a supplemental claim has 18 months. The CFO also publishes [resources for hurricane Isaias](https://www.myfloridacfo.com/division/ICA/isaias). For a hurricane, the date of loss is the date of landfall, so write that date down when you start a claim.",
    faqs: [
      { question: "How much is my hurricane deductible?", answer: "Multiply the hurricane deductible percentage by the dwelling coverage limit, using the options listed on the [Florida CFO's hurricane deductible page](https://myfloridacfo.com/division/consumers/consumerprotections/floridashurricanedeductible). On a $300,000 dwelling limit, a 2% deductible is $6,000. The 5% option on that limit is $15,000. The 10% option is $30,000." },
      { question: "What is a hurricane deductible?", answer: "A hurricane deductible is the part of a covered hurricane loss you pay before the insurer pays the rest. In Florida, most policies set it at 2 to 5 percent of insured value, and some use a set amount such as $2,000. When it applies to a claim, no other deductible on the policy applies." },
      { question: "When does the hurricane deductible apply?", answer: "It applies from the time the National Hurricane Center issues a hurricane watch or warning for any part of Florida until 72 hours after the last watch or warning ends. The storm must be a hurricane declared by the National Hurricane Center." },
      { question: "Does the hurricane deductible apply every time there is a hurricane?", answer: "It applies once a year across all covered hurricane losses. It applies on an annual basis to all covered hurricane losses in the calendar year with the same insurer or insurer group. If an earlier hurricane used only part of it, the next claim's deductible is the greater of the balance left or the all-other-perils deductible. Once the full hurricane deductible is used, later hurricane claims that year carry the all-other-perils deductible." },
      { question: "What hurricane deductible options does a Florida insurer have to offer?", answer: "Under [section 627.701, Florida Statutes](https://www.flsenate.gov/Laws/Statutes/2025/627.701), the standard options are $500, 2%, 5%, or 10% of the dwelling limit. Homes insured for $250,000 or more need not be offered the $500 option, and homes above $3 million need only be offered the higher two percentages. A home insured for less than $500,000 cannot carry a hurricane deductible above 10% unless the policyholder personally writes and signs a statement." },
      { question: "Can I have a hurricane deductible and my regular deductible at the same time?", answer: "No. When a hurricane deductible is applied to a claim, Florida does not allow any other deductible under the policy to apply to that claim. The all-other-perils deductible can still apply to a later hurricane claim in the same calendar year, once the hurricane deductible is used up or its balance falls below that deductible." },
      { question: "How long do I have to file a hurricane claim in Florida?", answer: "Under [section 627.70132, Florida Statutes](https://www.flsenate.gov/Laws/Statutes/2025/627.70132), a claim is barred unless you give the insurer notice within 1 year after the date of loss. A supplemental claim has 18 months after the date of loss. For a hurricane, the date of loss is the date of landfall, so both deadlines count from that day." },
      { question: "Where do I find my hurricane deductible on my policy?", answer: "It is on the policy's declarations page. Florida requires the hurricane deductible to be listed there as a dollar amount even when it is a percentage, as the [Florida CFO's hurricane deductible page](https://myfloridacfo.com/division/consumers/consumerprotections/floridashurricanedeductible) explains. Enter that dollar figure as a flat amount in the calculator above, or enter the percentage and the dwelling limit." },
    ],
    sources: [
      { label: "Florida CFO: Florida's Hurricane Deductible", url: "https://myfloridacfo.com/division/consumers/consumerprotections/floridashurricanedeductible" },
      { label: "Florida Statutes section 627.701: Liability of insureds; coinsurance; deductibles", url: "https://www.flsenate.gov/Laws/Statutes/2025/627.701" },
      { label: "Florida Statutes section 627.70132: Notice of property insurance claim", url: "https://www.flsenate.gov/Laws/Statutes/2025/627.70132" },
    ],
    updated: "2026-10-12",
    defaultPreset: {"dwellingLimit": 300000, "kind": "percent", "deductibleValue": 5, "damage": 40000, "alreadyUsed": 0, "otherPerilsDeductible": 1000},
  },
  // Annuity calculator — autocomplete pass (2026-10-14). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-14-autocomplete/drafts/).
  {
    id: "annuity-calculator",
    islandId: "annuity-calculator",
    label: "Annuity",
    navOrder: 50,
    metaTitle: "Annuity Calculator: Payout, Growth & Value Today",
    metaDescription:
      "Free annuity calculator. See what a lump sum pays each month, what level deposits grow to, or what a stream of payments is worth as one sum today.",
    targetKeyword: "annuity calculator",
    h1: "Annuity Calculator",
    introText:
      "An annuity calculator finds one of three numbers: what a lump sum pays out each period, what level deposits grow to, or what a stream of payments is worth as one sum today. Pick the question in the calculator above, then enter the amount, the interest rate, the term in years, and how often payments happen. You also choose whether each payment falls at the end of the period or at the start.\n\nFor example, take a $100,000 lump sum paid out over 20 years at 5% a year, with a payment at the end of each month. The calculator returns $659.96 a month across 240 payments. Those payments total $158,389.38, and $58,389.38 of that is interest. Shorten the term to 10 years and the payment rises to $1,060.66 a month. The 5% rate is a placeholder, so replace it with the rate you want to test.",
    howItWorks:
      "The calculator answers three questions, and each one starts from a different amount. The payout question starts from a lump sum and returns the level payment it supports each period. The growth question starts from a deposit per period and returns the ending balance. The value-today question starts from a payment per period and returns what that stream is worth as one sum now. All three use the annual rate, the term in years, the payment frequency (monthly, quarterly, semiannual, or annual), and the payment timing. Each result also shows the total of all payments, the interest in the result, and the number of payments.\n\nThe payout payment is the lump sum divided by a present-value factor, (1 − (1 + i)^−n) ÷ i. In that factor, i is the annual rate divided by payments per year, and n is the number of years times payments per year. In the $100,000 example, i is the 5% annual rate divided by 12 monthly payments. Over 20 years, n is 240 payments, and the payment comes out to $659.96. Cut the term to 10 years and n drops to 120, which raises the payment to $1,060.66. Those payments total $127,278.62, and subtracting the $100,000 principal leaves $27,278.62 of interest. At a 0% rate the factor is simply n, so the payment is the lump sum divided by the number of payments.\n\nAn ordinary annuity makes each payment at the end of the period, and an annuity due makes it at the start. For an annuity due, the calculator multiplies the factor by (1 + i). The same lump sum then supports a smaller payment. On the $100,000 example, the end-of-month payment is $659.96. With payments at the start of each month, it is $657.22, and the payments total $157,732.16.\n\nThe growth result is the payment times ((1 + i)^n − 1) ÷ i. Take $500 deposited each month at 6% a year. Over 20 years that is 240 deposits totaling $120,000. The ending balance is $231,020.45, so growth accounts for $111,020.45. The value-today result is the payment times the same present-value factor used for payouts. Take $1,000 a month for 10 years, discounted at 5%. The 120 payments total $120,000, but as one sum today they are worth $94,281.35. The $25,718.65 gap is the discount. If the payments arrive at the start of each month, the value today rises to $94,674.19.\n\nThe calculator assumes a fixed rate and level payments for the whole term. It leaves out fees, taxes, and any inflation adjustment. It is also not an insurer's quote. A real annuity contract prices life expectancy and the insurer's margin, so a contract's payment will differ from the result above. To weigh an annuity against other choices, see [annuity vs CD](/compare/annuity-vs-cd/) and [pension vs annuity](/compare/pension-vs-annuity/).",
    faqs: [
      { question: "How do I calculate my annuity payment?", answer: "Divide the lump sum by the present-value factor, (1 − (1 + i)^−n) ÷ i. Here i is the annual rate divided by payments per year, and n is the number of years times payments per year. The calculator above does this for you once you choose the payout question and enter the lump sum, rate, term, and payment frequency." },
      { question: "How much does a $100,000 annuity pay per month?", answer: "It depends on the rate and term you enter. Over 20 years at 5%, it pays $659.96 a month with payments at the end of each month. Over 10 years at the same rate, it pays $1,060.66 a month. Enter your own rate and term above to see your figure." },
      { question: "What is the difference between an ordinary annuity and an annuity due?", answer: "An ordinary annuity makes each payment at the end of the period, and an annuity due makes it at the start. For an annuity due, the calculator multiplies the present-value factor by (1 + i). On the $100,000 payout example, that moves the monthly payment from $659.96 to $657.22." },
      { question: "How do I find the present value of an annuity?", answer: "Multiply the payment by the present-value factor, (1 − (1 + i)^−n) ÷ i. Take $1,000 a month for 10 years, discounted at 5%. Those 120 payments total $120,000 but are worth $94,281.35 as one sum today." },
      { question: "How do I find the future value of an annuity?", answer: "Multiply the payment by ((1 + i)^n − 1) ÷ i. At 6% a year, $500 a month grows to $231,020.45. That takes 240 deposits over 20 years, totaling $120,000." },
      { question: "Does this annuity calculator give me an insurer's quote?", answer: "No, it returns the math for a fixed rate and level payments, with no fees, taxes, or inflation adjustment. A real annuity contract also prices life expectancy and the insurer's margin, so its quote will differ from the result here. For one contract type, see [QLAC explained](/guides/qlac-qualified-longevity-annuity-contract/)." },
      { question: "What happens to the payment if the interest rate is 0%?", answer: "The present-value factor becomes simply n, so the payment is the lump sum divided by the number of payments. Spread over 240 monthly payments, a $100,000 lump sum pays $416.67 a month. The payments total exactly $100,000, so no interest is included." },
      { question: "Does the calculator account for inflation or taxes?", answer: "No, results assume a fixed rate and level payments with no tax or inflation adjustment. To see how inflation changes what a fixed payment buys over time, use the [inflation calculator](/inflation-calculator/)." },
      { question: "How does a fixed annuity payout compare to the 4% retirement withdrawal rule?", answer: "A 20-year fixed annuity payout spends down both interest and principal by the end of the term, producing a much higher monthly check than a 4% portfolio withdrawal designed to preserve principal. On $250,000 at 5% a year, a 20-year ordinary annuity pays $1,649.89 a month ($19,799/year), whereas a 4% initial portfolio withdrawal starts at $833.33 a month ($10,000/year) while keeping remaining principal invested and liquid." },
    ],
    sections: [
      {
        heading: "Annuity Payout vs. 4% Retirement Withdrawal Rule (Side-by-Side Math)",
        body: "Use this table to compare a 20-year fixed-period payout (at a sample 5% annual rate, end-of-month payments) against a classic 4% initial portfolio withdrawal rule before requesting insurance quotes.\n\n| Starting Lump Sum | 20-Year Fixed Annuity Monthly Payout (5%) | 4% Rule Starting Monthly Withdrawal | Key Tradeoff |\n| --- | --- | --- | --- |\n| $100,000 | $659.96 / mo ($158,389 total paid) | $333.33 / mo ($4,000 / yr) | Annuity pays nearly 2x monthly income for 20 years, but principal reaches $0 at year 20 |\n| $250,000 | $1,649.89 / mo ($395,973 total paid) | $833.33 / mo ($10,000 / yr) | Portfolio keeps liquidity and heirs' balance; annuity maximizes guaranteed fixed cash flow |\n| $500,000 | $3,299.78 / mo ($791,947 total paid) | $1,666.67 / mo ($20,000 / yr) | Many retirees split both — compare [Annuity vs. CD](/compare/annuity-vs-cd/) and [Pension vs. Annuity](/compare/pension-vs-annuity/) |",
      },
    ],
    updated: "2026-10-14",
    defaultPreset: {"mode": "payout", "lumpSum": 100000, "payment": 1000, "ratePct": 5, "years": 20, "perYear": 12, "atStart": false},
  },
  // Credit Card Interest calculator — autocomplete pass (2026-10-14). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-14-autocomplete/drafts/).
  {
    id: "credit-card-interest-calculator",
    islandId: "credit-card-interest-calculator",
    label: "Credit Card Interest",
    navOrder: 51,
    metaTitle: "Credit Card Interest Calculator: Monthly Interest Cost",
    metaDescription:
      "Free credit card interest calculator. See one billing cycle's interest from your APR and average daily balance, and what a mid-cycle payment saves you.",
    targetKeyword: "credit card interest calculator",
    h1: "Credit Card Interest Calculator",
    introText:
      "A credit card interest calculator finds one billing cycle's interest by dividing your annual percentage rate (APR) by the days in the year, then multiplying that daily rate by your average daily balance and by the number of days in the cycle. Enter your starting balance, APR, cycle length and 365- or 360-day basis in the calculator above. You can also add a payment made during the cycle and the day it posts. The calculator then shows the daily periodic rate, the average daily balance, the yearly cost if the balance stays flat, and the effective annual rate with daily compounding.\n\nFor example, take a $5,000 balance at 24% APR with no payment during the cycle. The cycle runs 30 days, and the daily rate uses a 365-day year. That gives a daily rate of 0.0658%, an average daily balance of $5,000, and interest of $98.63 for the cycle. If a $1,000 payment posts on day 11, interest for the same cycle drops to $85.48. That payment saves $13.15 compared with paying nothing during the cycle. For a closed-end loan with fees, use our [APR calculator](/apr-calculator/) to compare its APR with the interest rate.",
    howItWorks:
      "The daily periodic rate is your APR divided by the number of days in the year your card issuer uses. At 24% APR on a 365-day year, the daily rate is 0.0658%. Some issuers divide by 360 instead, which raises the daily rate to 0.0667%. On the same $5,000 balance, that lifts one cycle's interest from $98.63 to $100.00. Set the day-count input to match the basis printed on your statement.\n\nThe average daily balance is the average of each day's balance across the billing cycle. The calculator uses the full balance until your payment posts and the reduced balance from that day on. Take the same $5,000 balance with a $1,000 payment that posts on day 11 of the cycle. The balance sits at $5,000 for the first 10 days. It sits at $4,000 for the remaining 20 days, which averages out to $4,333.33. Every day after the payment counts at the lower balance, so the same payment posted earlier in the cycle pulls the average down further.\n\nInterest for the cycle equals the average daily balance times the daily rate times the days in the cycle. With no payment, the average daily balance stays at $5,000 and the daily rate is 0.0658%. Over 30 days, that comes to $98.63. With the day-11 payment, the same math on $4,333.33 gives $85.48. The calculator reports the $13.15 difference as the interest that payment saves.\n\nThe calculator also shows what your APR costs over a full year if the balance stays flat. Held flat for a year, the $5,000 balance costs $1,200 in simple interest. When interest compounds daily, each day's interest joins the balance and is charged interest itself. The effective annual rate then works out to 27.11%, above the 24% APR. The formula is one plus the daily rate, raised to the power of the days in the year, minus one.\n\nThe calculator covers purchase interest only. It leaves out any grace period, fees, cash advances and new purchases. Issuers also differ in how they compound within a cycle and how they round, so your statement can come in slightly off the figure above. Use the APR, cycle length and day-count basis shown on your statement, since the defaults in the calculator are placeholders. To pay a balance down, use the [credit card payoff calculator](/credit-card-payoff/). To judge the rate itself, read [what counts as a good APR for a credit card](/guides/good-apr-for-credit-card/).",
    sectionsFirst: true,
    sections: [
      { heading: "10% APR Cap Scenario", body: "No 10% credit card interest cap is law today; S.381 and H.R.1944 are proposals. Per the [Congressional Research Service](https://crsreports.congress.gov/product/pdf/IF/IF12861) (CRS) report updated March 10, 2026 and the text of S.381 on [govinfo](https://www.govinfo.gov/content/pkg/BILLS-119s381is/html/BILLS-119s381is.htm), S.381 and H.R.1944 are proposals in the 119th Congress that would cap credit card annual percentage rates (APRs) at 10% until January 1, 2031. S.381 was introduced February 4, 2025 and referred to the Senate Committee on Banking, Housing, and Urban Affairs, and committee status after those records is not confirmed here.\n\nIn our internal modeling, we compared one billing cycle at 24% and at 10% on the $5,000 example used above.\n\n| APR | One 30-Day Cycle | One Year, Flat Balance |\n| --- | --- | --- |\n| 24% | $98.63 | $1,200.00 |\n| 10% | $41.10 | $500.00 |\n| Difference | $57.53 | $700.00 |\n\nThese numbers assume simple interest on a flat $5,000 balance, a 30-day cycle in a 365-day year, no payments made during the cycle, no new fees added, and the card staying open at 10%. To evaluate your current rate against common ranges, read our guide on [what counts as a good APR for a credit card](/guides/good-apr-for-credit-card/).\n\nThe CRS report describes several practical tradeoffs if a cap takes effect:\n\n* Access to credit from traditional sources could be affected.\n* Banks may choose to limit credit products or add auxiliary fees.\n* Borrowers may shift to higher-APR sources outside banking.\n* Some economists state that reduced credit availability could benefit some consumers.\n\nA single new fee of $57.53 or more per cycle would wipe out the entire monthly interest savings on this $5,000 balance, and losing access to an existing card line could cost more than the rate reduction saves.\n\nBased on our internal modeling, a cardholder who keeps a $5,000 balance at 10% with no added charges would save about $57.53 per 30-day cycle. The saving depends on the final bill language and on how card issuers respond. S.381 as introduced, in section 107(f)(2), bars fees used to evade the cap and limits non-finance-charge fees to finance charges assessed. CRS also notes that cardholders who still revolve a balance at the lower APR could benefit. Per CRS, the proposed limits apply generally to consumer cards rather than business credit lines.\n\nThis scenario does not apply to anyone who pays their full statement balance each month, because carrying no balance generates zero interest charges. Passage of a federal bill with altered caps, different fee rules, or another expiration date would change these numbers.\n\nEnter your current balance and rate in the calculator above, or plan a zero-balance target with our [credit card payoff calculator](/credit-card-payoff/)." },
    ],
    faqs: [
      { question: "How do I calculate my credit card interest?", answer: "Divide your APR by the days in the year to get the daily rate, multiply it by your average daily balance, then multiply by the days in the billing cycle. Take a $5,000 balance at 24% APR. Over a 30-day cycle on a 365-day year, it is charged $98.63. Enter the figures from your own statement in the calculator above to get your number." },
      { question: "How much interest will a $5,000 balance cost in a month?", answer: "At 24% APR, a $5,000 balance is charged $98.63 in one billing cycle. That assumes a 30-day cycle, a 365-day year and no payment during the cycle. On a 360-day basis, the same cycle costs $100.00. A different APR changes the figure, so enter your own rate above." },
      { question: "What is the daily periodic rate?", answer: "The daily periodic rate is your APR divided by the days in the year. At 24% APR on a 365-day year, it is 0.0658% a day. On a 360-day year, the same APR gives 0.0667% a day." },
      { question: "What is the average daily balance?", answer: "The average daily balance is the average of each day's balance across the billing cycle. A payment lowers it from the day the payment posts. Start with $5,000 and post a $1,000 payment on day 11. Across a 30-day cycle, the balance averages $4,333.33." },
      { question: "Does paying early in the billing cycle lower my interest?", answer: "Yes. A payment lowers the balance for every remaining day in the cycle, so an earlier payment means a lower average daily balance. On a $5,000 balance at 24% APR, a $1,000 payment posting on day 11 drops the cycle's interest to $85.48. That is $13.15 less than the $98.63 charged with no payment." },
      { question: "Why is the effective annual rate higher than my APR?", answer: "When interest compounds daily, each day's interest is added to the balance and then charged interest itself. At 24% APR, daily compounding over a 365-day year gives an effective annual rate of 27.11%. Simple interest on a flat $5,000 balance comes to $1,200 for the year." },
      { question: "Why does my statement show a slightly different amount?", answer: "Some issuers divide the APR by 365 days and some by 360. On the $5,000 example, that difference is $98.63 versus $100.00 for one cycle. Issuers also differ in how they compound within a cycle and how they round, which can shift the statement amount slightly. Set the day-count input to the basis on your statement to get closer." },
      { question: "Does this calculator include a grace period or fees?", answer: "No. It covers purchase interest only, with no grace period, fees, cash advances or new purchases. To pay a balance down, use the [credit card payoff calculator](/credit-card-payoff/)." },
      { question: "Is there a 10% credit card interest cap?", answer: "No, a 10% credit card interest cap is not federal law. Proposals [S. 381](https://www.govinfo.gov/content/pkg/BILLS-119s381is/html/BILLS-119s381is.htm) and H.R. 1944 in the 119th Congress would cap consumer credit card rates at 10% until January 2031, per a [Congressional Research Service](https://crsreports.congress.gov/product/pdf/IF/IF12861) (CRS) report updated March 10, 2026. S. 381 was introduced on February 4, 2025, and referred to Senate Banking, though current status after that is not confirmed here." },
      { question: "How much would a 10% APR cap save on a $5,000 balance?", answer: "A 10% cap saves $57.53 in interest over one 30-day billing cycle on a $5,000 balance, dropping the charge from $98.63 at 24% to $41.10. Our calculation assumes a 365-day year, simple interest, no payments, no new fees, and the card staying available at 10%. Auxiliary fees or lost access to credit if banks limit products could erase those savings." },
    ],
    sources: [
      { label: "Congressional Research Service — IF12861, Credit Card Interest Rate Caps", url: "https://crsreports.congress.gov/product/pdf/IF/IF12861" },
      { label: "govinfo — S.381, 10 Percent Credit Card Interest Rate Cap Act (as introduced)", url: "https://www.govinfo.gov/content/pkg/BILLS-119s381is/html/BILLS-119s381is.htm" },
    ],
    published: "2026-10-14",
    updated: "2026-11-23",
    defaultPreset: {"balance": 5000, "aprPct": 24, "cycleDays": 30, "yearDays": 365, "payment": 0, "paymentDay": 15},
  },
  // Loan Payment calculator — autocomplete pass (2026-10-14). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-14-autocomplete/drafts/).
  {
    id: "loan-payment-calculator",
    islandId: "loan-payment-calculator",
    label: "Loan Payment",
    navOrder: 52,
    metaTitle: "Loan Payment Calculator: Monthly Payment & Interest",
    metaDescription:
      "Free loan payment calculator. Enter the loan amount, rate and term to see your monthly payment, total interest, and what an extra payment saves.",
    targetKeyword: "loan payment calculator",
    h1: "Loan Payment Calculator",
    introText:
      "A loan payment calculator works out the monthly payment, total interest and total cost of a fixed-rate installment loan from three inputs: the loan amount, the annual percentage rate (APR) and the term in years. Enter the amount, rate and term from a lender's offer in the calculator above, replacing the placeholder figures it starts with. Add an optional extra monthly payment to see how much sooner the loan ends and how much interest that extra money saves.\n\nFor example, take a $25,000 loan at 8% APR over 5 years. The payment is $506.91 a month, so you pay $30,414.59 in total, and $5,414.59 of that is interest. Adding $100 a month clears the loan 11 months sooner and cuts total interest by $1,089.30. If the loan has fees, our [APR calculator](/apr-calculator/) shows how they change the true annual rate.",
    howItWorks:
      "The calculator sets your monthly payment with this formula: payment = loan amount × r ÷ (1 − (1 + r)^−n). In that formula, r is the monthly rate, found by dividing the APR by 12, and n is the number of payments, found by multiplying the term in years by 12. On the $25,000 loan from the example above, the formula returns a payment of $506.91 a month.\n\nEach payment first covers a month's interest on the remaining balance, and the rest of the payment reduces principal. The first month's interest on the example loan is $166.67, which is the full $25,000 times the monthly rate at 8% APR. The other $340.24 of the $506.91 payment cuts the balance, so the second month charges interest on a smaller amount and each later payment puts more toward principal.\n\nAn extra monthly payment goes straight to principal, and the calculator then reports the new payoff time, the interest saved and the months saved. Adding $100 a month to the example loan pays it off in 49 months instead of 60. Total interest falls from $5,414.59 to $4,325.29, a saving of $1,089.30.\n\nAt a 0% rate there is no interest to charge, so the calculator skips the formula and divides the loan amount by the number of payments. Spread over 60 payments, the same $25,000 comes to $416.67 a month. The $90.24 monthly gap between $416.67 and $506.91 is what the interest adds to each payment.\n\nThe results assume a fixed rate, equal monthly payments from the first month, and no fees or prepayment penalties. Taxes, insurance and lender fees are left out, so an actual mortgage or car payment runs higher than the figure shown here. For those loans, use the [mortgage calculator](/mortgage/) or the [auto loan calculator](/auto-loan/), and use the [personal loan calculator](/personal-loan/) for a personal loan.",
    faqs: [
      { question: "How is my monthly loan payment calculated?", answer: "The payment equals the loan amount × r ÷ (1 − (1 + r)^−n), where r is the APR divided by 12 and n is the number of monthly payments. Take a $25,000 loan at 8% APR over 5 years. The formula gives a payment of $506.91 a month." },
      { question: "How much is the monthly payment on a $25,000 loan?", answer: "The payment is $506.91 a month for a $25,000 loan at 8% APR. That figure assumes a 5-year term of 60 payments. A different rate or term changes the payment, so enter the numbers from your lender's offer in the calculator above." },
      { question: "How much interest will I pay over the life of the loan?", answer: "Total interest depends on the amount, rate and term, and the calculator above shows it next to your monthly payment. On the $25,000 example at 8% APR, total interest is $5,414.59. You pay $30,414.59 in total across the 60 payments." },
      { question: "What does an extra monthly payment save?", answer: "An extra payment cuts both the payoff time and the total interest, because it goes straight to principal. Adding $100 a month to the $25,000 example ends the loan in 49 months. That saves 11 months and $1,089.30 in interest." },
      { question: "How does amortization split each payment?", answer: "Each payment first covers that month's interest on the remaining balance, and the rest reduces principal. On the $25,000 example, the first payment splits into $166.67 of interest and $340.24 of principal. As the balance falls, interest takes a smaller share of each payment and principal takes a larger one. A precomputed loan splits interest differently, as the [Rule of 78 interest and early payoff refund](/rule-of-78-calculator/) calculator shows." },
      { question: "What if the loan has a 0% rate?", answer: "At a 0% rate, the payment is the loan amount divided by the number of payments, and no interest is charged. A $25,000 loan over 60 payments comes to $416.67 a month at that rate. Enter 0 as the APR in the calculator above to see your own figure." },
      { question: "Does the payment include taxes, insurance or fees?", answer: "No. The payment covers principal and interest only, with no taxes, insurance or lender fees added. A mortgage or car payment will run higher once those costs are included. The calculator also assumes a fixed rate and no prepayment penalty." },
      { question: "Should I use this or a mortgage, auto or personal loan calculator?", answer: "Use this calculator for any fixed-rate installment loan where you know the amount, rate and term. For a home, car or personal loan, the [mortgage calculator](/mortgage/), [auto loan calculator](/auto-loan/) and [personal loan calculator](/personal-loan/) each cover that loan type on its own page. To find a tool for another kind of debt, browse [all calculators](/calculators/)." },
    ],
    updated: "2026-10-14",
    defaultPreset: {"amount": 25000, "aprPct": 8, "years": 5, "extraMonthly": 0},
  },
  // HYSA vs CD calculator — tool-usage pass (2026-10-14). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-14-tool-usage/drafts/).
  {
    id: "hysa-vs-cd-calculator",
    islandId: "hysa-vs-cd-calculator",
    label: "HYSA vs CD",
    navOrder: 53,
    metaTitle: "HYSA vs CD Calculator: Which Earns More on Your Deposit",
    metaDescription:
      "Free HYSA vs CD calculator: compare a high-yield savings account (HYSA) with a certificate of deposit (CD), see which earns more, and test a rate drop.",
    targetKeyword: "hysa vs cd calculator",
    h1: "HYSA vs CD Calculator",
    introText:
      "The account with the higher annual percentage yield (APY) earns more, as long as the savings rate holds for your term. This HYSA vs CD calculator compares a certificate of deposit (CD) with a high-yield savings account (HYSA) on the same deposit and term, then shows the savings rate that would tie them. The starting APYs are placeholders, so enter your deposit, your term in months and the rates on the CD and savings account you are weighing.\n\nTake a $25,000 deposit held for 12 months. The CD pays 4.25% APY and the HYSA pays 4.00% APY. The CD earns $1,062.50 and the HYSA earns $1,000.00, so the CD comes out $62.50 ahead if both rates hold.",
    howItWorks:
      "This calculator grows each deposit from its APY and compares the interest each account earns over your term. APY already includes compounding, so the deposit grows by (1 + APY) each year. The calculator applies that monthly as (1 + APY)^(1/12). On the example deposit, that math gives the CD $1,062.50 of interest against $1,000.00 for the HYSA, a $62.50 lead.\n\nA CD rate stays fixed for the term, but a HYSA rate can change at any time. The calculator takes an optional later HYSA APY and the month it starts. If the example HYSA drops to 3.50% APY after month 6, its interest falls to $937.42. The CD's lead grows to $125.08. To tie the CD, the HYSA would need about 4.50% APY for months 7 to 12.\n\nAn early-withdrawal penalty is a number of months of interest at the CD rate on the deposit. Each bank sets its own penalty, so copy the figure from the CD's terms. Break the example CD at month 6 with a 3-month interest penalty, and it is worth $25,525.72 before the penalty. The $260.59 penalty leaves $25,265.14 in cash. By month 6 the HYSA would hold $25,495.10 with no penalty, which is $229.96 more than the CD pays out.\n\nA CD fits money with a fixed date that you will not touch until it matures. For that case, see the [CD calculator](/cd-calculator/). The answer changes in two cases: the HYSA rate falls below the tie rate, which favors the CD, or you need the money before the CD matures, which can favor the HYSA.\n\nThe calculator leaves out taxes on interest, fees and any deposits after day one. If you will add money every month, use the [high-yield savings calculator](/investing/high-yield-savings-calculator/) instead. [Federal Deposit Insurance Corporation (FDIC)](https://www.fdic.gov/resources/deposit-insurance/understanding-deposit-insurance) insurance covers deposits up to $250,000 per depositor, per insured bank, per ownership category, for both CDs and savings accounts at FDIC-insured banks. For the tradeoffs beyond the interest math, read the [HYSA vs CD comparison](/compare/hysa-vs-cd/).",
    faqs: [
      { question: "Is it better to put my money in a CD or a high-yield savings account?", answer: "The account with the higher APY earns more, as long as the HYSA rate holds and you keep the CD to maturity. On a $25,000 deposit for 12 months, the CD earns $62.50 more. That assumes a CD at 4.25% APY and a HYSA at 4.00% APY that both hold. If you may need the money before the term ends, the HYSA avoids an early-withdrawal penalty." },
      { question: "How much will a $10,000 CD make in one year?", answer: "At 4.25% APY, a $10,000 CD makes $425 of interest. APY is one year's interest on the deposit, so that figure assumes you hold the CD for the full year. A different APY changes the result, so enter your CD's rate in the calculator above." },
      { question: "How much will $10,000 make in a high-yield savings account?", answer: "At 4.00% APY, $10,000 in a high-yield savings account makes $400 of interest. That figure covers one year, because APY is one year's interest on the deposit. A HYSA rate can change at any time, so the result moves with the APY the bank pays." },
      { question: "What happens if my HYSA rate drops?", answer: "The HYSA earns less, and a CD with a fixed rate pulls further ahead. In the example, a drop to 3.50% APY after month 6 cuts HYSA interest to $937.42. The CD then earns $125.08 more. The HYSA would need about 4.50% APY for months 7 to 12 to tie the CD." },
      { question: "What does breaking a CD early cost?", answer: "Breaking a CD early costs the penalty in the CD's terms, counted as months of interest at the CD rate on the deposit. The example CD, broken at month 6 with a 3-month penalty, pays out $25,265.14. The penalty is $260.59, and the HYSA would hold $25,495.10 by then with no penalty. Each bank sets its own penalty, so copy it from your CD's terms into the calculator." },
      { question: "Is it smart to put $100,000 in a CD?", answer: "It depends on whether the money can stay put for the full term. If you might need part of it before the CD matures, the early-withdrawal penalty can leave you with less than a HYSA would hold. FDIC insurance covers deposits up to $250,000 per depositor, per insured bank, per ownership category. Run the amount, term and both APYs through the calculator above to see which earns more." },
      { question: "Are CDs and high-yield savings accounts FDIC insured?", answer: "Yes, when the bank is FDIC-insured. Federal Deposit Insurance Corporation (FDIC) insurance covers deposits up to $250,000 per depositor, per insured bank, per ownership category. Both CDs and savings accounts at FDIC-insured banks are covered, so the same limit applies to either account." },
      { question: "Which is better for an emergency fund?", answer: "A high-yield savings account fits an emergency fund better, because you may need the money before a CD term ends. Size the fund first with the [emergency fund calculator](/emergency-fund-calculator/), then compare rates in our list of [best high-yield savings accounts](/roundup/best-high-yield-savings-accounts/)." },
    ],
    updated: "2026-10-14",
    defaultPreset: {"deposit": 25000, "termMonths": 12, "hysaApyPct": 4, "cdApyPct": 4.25, "hysaLaterApyPct": 0, "changeAfterMonths": 6, "penaltyMonths": 3, "withdrawMonth": 0},
  },
  // Trump Account vs 529 calculator — tool-usage pass (2026-10-14). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-14-tool-usage/drafts/).
  {
    id: "trump-account-vs-529-calculator",
    islandId: "trump-account-vs-529-calculator",
    label: "Trump Account vs 529",
    navOrder: 54,
    metaTitle: "Trump Account vs 529 Calculator: Which Leaves More at 18",
    metaDescription:
      "Free Trump Account vs 529 calculator. Enter your child's age, yearly savings and tax rate to see which account leaves more after tax at 18.",
    targetKeyword: "trump account vs 529 calculator",
    h1: "Trump Account vs 529 Calculator",
    introText:
      "Yes, a child can have both a Trump Account and a 529. The account that should get this year's money depends on whether the money will pay for college. For college, the 529 usually leaves more because qualified education withdrawals are free of federal income tax, while the Trump Account taxes the seed and the growth. If the money is cashed out at 18 for something else, the Trump Account can leave more. Enter your child's age, yearly savings, expected return and tax rate in the Trump Account vs 529 calculator below to see which account leaves more for your family.\n\nTake a newborn who gets the $1,000 seed, with $2,400 a year going in at a 7% return. The money pays for college, and the tax rate on the withdrawal is 12%. The 529 reaches $86,144.21 at 18 and owes no tax. The Trump Account reaches $89,656.74, but $5,574.81 of tax leaves $84,081.94. The 529 comes out $2,062.27 ahead.",
    howItWorks:
      "The calculator puts the same yearly money into both accounts, spreads it evenly by month, and compounds it monthly at the same return until age 18. Trump Account family contributions are after-tax money, so they come out untaxed, while the seed and the growth are taxed at your withdrawal rate. A 529 spent on qualified education owes no federal income tax, so in the college example it leaves $86,144.21 against $84,081.94 for the Trump Account. The 10% additional tax on early Trump Account withdrawals does not apply here, because qualified higher-education costs are an exception.\n\nWhen the money is cashed out at 18 for something other than college, the Trump Account comes out ahead in the example. The difference comes from the $1,000 seed. Both accounts return family contributions untaxed and tax the growth at your rate plus a 10% additional tax. Only the Trump Account also holds the seed and the seed's growth. The Trump Account owes $5,574.81 of income tax plus $4,645.67 of additional tax. The 529 taxes its earnings at your rate plus a 10% additional tax on those earnings, which comes to $5,153.30 plus $4,294.42. That leaves $79,436.26 in the Trump Account and $76,696.48 in the 529, a gap of $2,739.78. Without the seed, and at $5,000 a year or less, both accounts leave the same amount for a non-college use.\n\nA Trump Account takes at most $5,000 a year from all private sources combined, and an employer may give up to $2,500 of that. A 529 has no federal yearly contribution limit, and the calculator shows a warning when your yearly amount goes above the Trump Account cap. At $6,000 a year from birth with the seed, the Trump Account is held to $5,000 and reaches $182,979.63. The 529 takes the full amount and reaches $215,360.51.\n\nThe $1,000 federal seed goes to U.S.-citizen children with a Social Security number. The child must be born between January 1, 2025 and December 31, 2028. Because a child can have both accounts, a family can open the Trump Account to collect the seed and still save for college in a 529. To project one account on its own, use the [Trump Account calculator](/trump-account/) or the [529 savings calculator](/529-savings-calculator/). If the money is for college only, the 529 savings calculator is the simpler one to use.\n\nThe return you enter is a placeholder for comparison and does not forecast markets. State tax breaks on 529 contributions and financial aid are left out. The calculator cashes both accounts out at 18, while a Trump Account can stay invested after 18 under traditional individual retirement account (IRA) rules. The result can flip on whether your child goes to college, the tax rate at withdrawal, and yearly savings above $5,000. For the full rules side by side, read the [Trump Account vs 529 comparison](/compare/trump-account-vs-529/).",
    faqs: [
      { question: "Can you have both a Trump Account and a 529 account?", answer: "Yes, a child can have both a Trump Account and a 529. A family can open the Trump Account to collect the $1,000 federal seed and still save for college in a 529. Run your numbers in the calculator above to see which account should get this year's money." },
      { question: "Which leaves more for college, a Trump Account or a 529?", answer: "The 529 usually leaves more for college, because withdrawals spent on qualified education costs are free of federal income tax. The Trump Account taxes the seed and the growth at your rate. Take a newborn with $2,400 a year at 7% and a 12% tax rate. The 529 leaves $2,062.27 more after tax." },
      { question: "When does a Trump Account come out ahead of a 529?", answer: "A Trump Account can come out ahead when the money is cashed out at 18 for something other than college. The $1,000 seed makes the difference, because both accounts return family contributions untaxed and tax the growth plus a 10% additional tax. In the newborn example at $2,400 a year, the Trump Account leaves $79,436.26 and the 529 leaves $76,696.48." },
      { question: "How much is $100 a month in a 529 for 18 years?", answer: "Saving $100 a month in a 529 from birth reaches $43,072.10 at age 18. That figure assumes a 7% return, which is a placeholder for comparison. Enter your own amount and return in the [529 savings calculator](/529-savings-calculator/)." },
      { question: "How are Trump Account withdrawals taxed?", answer: "Family contributions come out untaxed because they went in as after-tax money. The seed, employer money and growth are taxed as ordinary income when withdrawn. A 10% additional tax applies to withdrawals before age 59½ unless an exception applies, and qualified higher-education costs are an exception." },
      { question: "What happens to 529 money that is not spent on school?", answer: "A non-qualified 529 withdrawal taxes the earnings as income plus a 10% additional tax on the earnings. In the newborn example cashed out at 18, the 529 owes $5,153.30 of tax plus $4,294.42 of additional tax. Pick the non-college option in the calculator above to see your own figure." },
      { question: "Is there a limit on how much I can put in each account?", answer: "A Trump Account takes at most $5,000 a year from all private sources combined, and an employer may give up to $2,500 of that. A 529 has no federal yearly contribution limit. The calculator shows a warning when your yearly amount goes above the Trump Account cap." },
      { question: "Who gets the $1,000 Trump Account seed?", answer: "The $1,000 federal seed goes to U.S.-citizen children who have a Social Security number. The child must be born between January 1, 2025 and December 31, 2028. For how the account works beyond the seed, read [what is a Trump Account](/guides/trump-accounts/)." },
    ],
    updated: "2026-10-14",
    defaultPreset: {"childAge": 0, "yearlyContribution": 2400, "returnPct": 7, "seedEligible": true, "taxRatePct": 12, "forCollege": true},
  },
  // Mortgage Recast calculator — tool-usage pass (2026-10-14). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-14-tool-usage/drafts/).
  {
    id: "mortgage-recast-calculator",
    islandId: "mortgage-recast-calculator",
    label: "Mortgage Recast",
    navOrder: 55,
    metaTitle: "Mortgage Recast Calculator: New Payment & Interest Saved",
    metaDescription:
      "Mortgage recast calculator. Enter your balance, rate and lump sum to see the new payment, interest saved, and how a recast compares to prepaying.",
    targetKeyword: "mortgage recast calculator",
    h1: "Mortgage Recast Calculator",
    introText:
      "A recast lowers your monthly payment by spreading a smaller balance over the same months left at the same rate. Enter your current balance, interest rate, months left and lump sum in the mortgage recast calculator below, along with any recast fee your servicer charges. The calculator returns the new payment, the interest saved and the months a fee takes to earn back, and it also shows the same lump sum prepaid without a recast.\n\nFor example, take a $238,000 balance at 6.875% with 312 months left. The payment is $1,639.33 a month in principal and interest. A $30,000 recast cuts it to $1,432.69, which is $206.64 a month less.",
    howItWorks:
      "The mortgage recast calculator sets a payment with payment = balance × r ÷ (1 − (1 + r)^−n), where r is the annual rate divided by 12 and n is the months left. A recast reruns the formula on the lower balance with the same r and n. On the example loan, the new $208,000 balance gives a payment of $1,432.69, down from $1,639.33.\n\nEnter the recast fee your servicer charges, and the calculator shows how many months of the lower payment it takes to earn the fee back. On the example, a $250 fee is earned back in 2 months, and the recast still saves $34,221.26 in interest after the fee.\n\nPrepay $30,000 without a recast and keep paying $1,639.33, and the lower balance clears the example loan in 228 months. That is 84 months, or 7 years, sooner, with $109,002.12 saved in interest. The recast saves $34,471.26, so it gives up interest savings in exchange for a lower required payment.\n\nA recast fits a borrower who wants a lower required payment, for example after a home sale or a drop in income. If you want to shorten the loan, prepay without a recast and use the [mortgage payoff calculator](/mortgage/payoff-calculator/) to test monthly extra payments. To compare paying down the mortgage with investing the lump sum, read the [pay off mortgage early or invest](/guides/pay-off-mortgage-early-or-invest/) guide.\n\nThe calculator assumes a fixed-rate loan and shows principal and interest only, so taxes and insurance are not included. Your servicer sets the recast fee and the minimum lump sum. The servicer also decides whether a loan can be recast at all. Many servicers do not recast government-backed loans such as [Federal Housing Administration (FHA)](https://www.hud.gov/federal_housing_administration) and [U.S. Department of Veterans Affairs (VA)](https://www.va.gov/housing-assistance/home-loans/) loans, so if the servicer will not recast your loan, use the prepay results instead.",
    faqs: [
      { question: "How much will my payment drop if I recast my mortgage?", answer: "Your payment drops to whatever the formula gives on the lower balance, using the same rate and months left. Take a $238,000 balance at 6.875% with 312 months left. A $30,000 recast lowers the payment from $1,639.33 to $1,432.69. That is $206.64 a month less." },
      { question: "What are the downsides of recasting a mortgage?", answer: "A recast saves less interest than prepaying the same lump sum without one. On the example loan, the recast saves $34,471.26, while prepaying saves $109,002.12. Your servicer may charge a recast fee, and it may not recast your loan at all." },
      { question: "What are the benefits of recasting?", answer: "A recast lowers your required monthly payment and keeps the same rate and months left. On the example loan, a $30,000 lump sum lowers the payment by $206.64 a month. It also saves $34,471.26 in interest over the remaining 312 months." },
      { question: "Is it better to recast or just pay extra principal?", answer: "Paying extra principal without a recast saves more interest, and a recast gives a lower required payment. With the same $30,000, prepaying ends the example loan 84 months sooner and saves $109,002.12. The recast saves $34,471.26 but cuts the payment by $206.64 a month. Pick the recast for the lower payment, and prepay to get the loan gone sooner." },
      { question: "How long does it take to earn back a recast fee?", answer: "The calculator shows how many months of the lower payment it takes to cover the fee you enter. A $250 fee against a $206.64 monthly drop is earned back in 2 months. After that fee, the example recast still saves $34,221.26 in interest. A higher fee takes longer to earn back." },
      { question: "Can every mortgage be recast?", answer: "No. Your servicer decides which loans can be recast, and it sets the fee and the minimum lump sum. Many servicers do not recast government-backed loans such as FHA and VA loans. If your servicer will not recast the loan, you can still put the lump sum toward principal, and the calculator's prepay result shows the interest that saves. The calculator also assumes a fixed-rate loan." },
      { question: "Does recasting change my interest rate or loan term?", answer: "No. A recast keeps the same interest rate and the same months left, so only the balance and the payment change. On the example loan, the rate stays at 6.875% with 312 months left. The payment falls to $1,432.69 on the $208,000 balance." },
      { question: "How do I cut years off my mortgage instead?", answer: "Prepay principal without a recast and keep making your current payment. Putting $30,000 toward the example loan and keeping the $1,639.33 payment ends it in 228 months. That is 7 years sooner. To test monthly extra payments, use the [mortgage payoff calculator](/mortgage/payoff-calculator/)." },
    ],
    updated: "2026-11-04",
    defaultPreset: {"balance": 238000, "ratePct": 6.875, "monthsLeft": 312, "lumpSum": 30000, "fee": 250},
  },
  // Biweekly mortgage calculator — tool-usage pass (2026-11-04). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-11-04-tool-usage/drafts/).
  {
    "id": "biweekly-mortgage-calculator",
    "islandId": "biweekly-mortgage-calculator",
    "label": "Biweekly Mortgage",
    "navOrder": 57,
    "metaTitle": "Biweekly Mortgage Calculator: Payoff Time & Interest Saved",
    "metaDescription": "Biweekly mortgage calculator. Enter your balance, rate and months left to see how much sooner biweekly payments end the loan and the interest saved.",
    "targetKeyword": "biweekly mortgage calculator",
    "h1": "Biweekly Mortgage Calculator",
    "introText": "On a $300,000, 30-year loan at 6.5%, biweekly payments end the mortgage about 70 months sooner. Enter your balance, rate, months left and any plan fees in the biweekly mortgage calculator below to see the result for your own loan. It returns the months saved, the interest saved and the half-payment, and it also shows the same 13th payment made with no biweekly plan.\n\nTake a $300,000 balance at 6.5% with 360 months left. At ModernWallet, we ran that loan three ways in an internal calculation: monthly, biweekly, and monthly with 1/12 of a payment added. The monthly payment is $1,896.20, and biweekly half-payments of $948.10 save $88,121.78 in interest. Adding $158.02 a month instead saves $87,256.29, which is $865.49 less and needs no plan. You can check every figure by changing the inputs in the calculator.",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Biweekly vs. 1/12 Extra Monthly Mortgage Payoff Benchmarks (6.5%, 30-Year Fixed)",
        "body": "Comparing true biweekly scheduling against the free DIY 1/12 extra monthly payment shows almost identical interest savings—and reveals how typical third-party setup and per-debit fees wipe out the tiny timing edge.\n\n| Loan Balance (6.5%, 30-Yr) | Monthly P&I Payment | True Biweekly Savings ($0 Fees) | Free 1/12 Extra Monthly Savings | Paid Plan Net Savings ($400 + $2.50/debit) |\n|---|---|---|---|---|\n| $300,000 | $1,896.20 | $88,121.78 (70.2 mo sooner) | $87,256.29 (70 mo sooner) | $86,151.78 (worse than free DIY) |\n| $400,000 | $2,528.27 | $117,495.71 (70.2 mo sooner) | $116,341.72 (70 mo sooner) | $115,525.71 (worse than free DIY) |\n| $500,000 | $3,160.34 | $146,869.64 (70.2 mo sooner) | $145,427.15 (70 mo sooner) | $144,899.64 (worse than free DIY) |\n\n**Walk-away rule:** Skip any paid third-party biweekly service if your mortgage rate is near 3% (savings shrink to $20,637.30 on $300k), if plan fees exceed the $865.49 biweekly-over-DIY gap, or if your servicer holds half-payments in suspense under Regulation Z (`12 CFR 1026.36(c)(1)`)."
      }
    ],
    "howItWorks": "The biweekly mortgage calculator sets the monthly payment with payment = balance × r ÷ (1 − (1 + r)^−n), where r is the annual rate divided by 12 and n is the months left. A biweekly plan pays half that amount every two weeks. That is 26 half-payments a year, or the value of 13 monthly payments. Each two-week period is charged the annual rate divided by 26 in interest, and each half-payment is applied the day it is paid. On the example loan, the biweekly schedule takes 628 half-payments, about 289.8 months. Total interest falls from $382,633.47 to $294,511.68. The calculator covers fixed-rate loans and shows principal and interest only, so taxes, insurance and escrow are not included.\n\nThe calculator assumes your servicer applies each half-payment the day it arrives, and a servicer may hold it instead. Regulation Z, at 12 Code of Federal Regulations (CFR) 1026.36(c)(1), says a servicer must credit a full periodic payment as of the date it is received. A half-payment is a partial payment, so the servicer may hold it in a suspense or unapplied-funds account and show it on the periodic statement. Once enough builds up to cover a full payment, the servicer must treat the funds as a payment received. If your servicer holds half-payments, the real saving is somewhat smaller than the calculator shows, so ask your servicer whether it applies each half-payment on arrival.\n\nYou can get almost the same result with no plan by adding 1/12 of the monthly payment to each monthly payment. That path also adds 13 payments' worth a year, and it does not depend on when the servicer applies a half-payment. On the example loan, the extra is $158.02 a month. The loan ends in 290 months, 70 months sooner, with $87,256.29 saved in interest. That is $865.49 less than the biweekly saving.\n\nPlan fees come out of the interest you save, and the calculator shows the plan fees over the loan and the interest saved after fees. As an illustration, take a $400 setup fee plus $2.50 per debit. Over 628 debits, those fees cost $1,970. That leaves $86,151.78 saved after fees, which is less than the $87,256.29 the free 1/12-extra path saves. A lower rate also shrinks the saving: take the same $300,000 at 3% for 360 months. The payment is $1,264.81, and biweekly saves $20,637.30 in interest. At 0% interest, biweekly saves $0.\n\nSkip a paid biweekly plan if your rate is low, if your servicer holds half-payments, or if the fee is larger than the gap between the plan and the 1/12-extra path. If your servicer applies each half-payment the day it arrives and charges no fee, its biweekly option saves $865.49 more than the 1/12-extra path on the example loan. Based on our internal calculation, biweekly payments end the example loan about 70 months sooner, and adding 1/12 of a payment each month comes within $865.49 with no plan. That saving depends on the rate, falling to $20,637.30 at 3% and $0 at 0%. To test a different extra amount, use the [mortgage extra payment calculator](/mortgage/extra-payment-calculator/), and to decide whether to prepay at all, use the [pay off mortgage or invest calculator](/pay-off-mortgage-or-invest-calculator/).",
    "sources": [
      {
        "label": "CFPB Regulation Z — 12 CFR 1026.36(c)(1) Payment Crediting",
        "url": "https://www.consumerfinance.gov/rules-policy/regulations/1026/36/"
      }
    ],
    "published": "2026-11-04",
    "updated": "2026-12-16",
    "faqs": [
      {
        "question": "How much faster will biweekly payments pay off my mortgage?",
        "answer": "Biweekly payments end the example loan about 70 months, or 5 years 10 months, sooner. The example is a $300,000 balance at 6.5% with 360 months left. It takes 628 half-payments, about 289.8 months, instead of 360 monthly payments. Enter your own balance, rate and months left to see your result."
      },
      {
        "question": "Does paying biweekly really save money?",
        "answer": "Yes, when the loan charges interest. On the example loan, biweekly payments cut total interest from $382,633.47 to $294,511.68, a saving of $88,121.78. At 0% interest, biweekly saves nothing. A plan fee, or a servicer that holds half-payments, lowers the saving."
      },
      {
        "question": "Is a biweekly plan better than paying extra each month?",
        "answer": "The two give almost the same result. Adding 1/12 of the payment each month, $158.02 on the example loan, saves $87,256.29. Biweekly saves $865.49 more when the servicer applies each half-payment the day it is paid and charges no fee. The 1/12-extra path needs no plan and does not depend on when the servicer applies a payment."
      },
      {
        "question": "Can my servicer hold my half payments?",
        "answer": "Yes. Under [Regulation Z, 12 CFR 1026.36(c)(1)](https://www.consumerfinance.gov/rules-policy/regulations/1026/36/), a servicer may hold a payment smaller than a full periodic payment in a suspense or unapplied-funds account. It must show those funds on the periodic statement and treat them as a payment once they cover a full payment. If your servicer holds half-payments, the real saving is somewhat smaller than the calculator shows, so ask the servicer how it applies them."
      },
      {
        "question": "Is a biweekly mortgage plan worth a fee?",
        "answer": "A plan fee is worth paying only if it stays below the gap between the biweekly saving and the free 1/12-extra saving. On the example loan, that gap is $865.49. A sample $400 setup fee plus $2.50 per debit costs $1,970 over the loan. That leaves $86,151.78 saved after fees, which is less than the $87,256.29 the free path saves."
      },
      {
        "question": "Is biweekly worth it on a low-rate mortgage?",
        "answer": "The saving is much smaller on a low-rate loan. Take $300,000 at 3% for 360 months. There, biweekly saves $20,637.30, against $88,121.78 at 6.5%. At 0% it saves $0."
      },
      {
        "question": "How much extra do I pay each year with biweekly payments?",
        "answer": "Biweekly payments add one monthly payment's worth each year. The 26 half-payments equal 13 monthly payments. On the example loan, the extra is one payment of $1,896.20 a year. Spread over 12 months, that is $158.02 a month."
      },
      {
        "question": "How much interest do biweekly mortgage payments save on a $300k, $400k, or $500k loan?",
        "answer": "On a 30-year fixed loan at 6.5%, true biweekly payments (26 half-payments per year applied on receipt) shave roughly 70 months (nearly 6 years) off the term across any loan size: about $88,122 in interest saved on a $300,000 mortgage, $117,496 saved on a $400,000 mortgage, and $146,870 saved on a $500,000 mortgage. Enter your exact balance, APR, and months left in The Modern Wallet biweekly mortgage calculator above to see your exact payoff date and interest savings — with zero signup or lender lead-gen popups."
      },
      {
        "question": "Is The Modern Wallet biweekly mortgage calculator free and accurate without giving my email or phone number?",
        "answer": "Yes — it is 100% free with no account, email gate, or mortgage-broker phone solicitation. Unlike simplified calculators that ignore servicer fees or assume every biweekly plan beats DIY prepayments, it models exact 26-period amortization, compares true biweekly payments side-by-side against adding 1/12 of a monthly payment yourself (often saving within 1% of the same interest for $0 in setup fees), and deducts any third-party plan fees from your net savings."
      },
      {
        "question": "Does the calculator include taxes and insurance?",
        "answer": "No. The calculator covers fixed-rate loans and shows principal and interest only, so taxes, insurance and escrow are not included. Copy the balance, rate and months left from your mortgage statement to get your own figures. To work out a monthly payment from a loan amount, use the [mortgage payment calculator](/mortgage/)."
      }
    ],
    "defaultPreset": {
      "balance": 300000,
      "ratePct": 6.5,
      "monthsLeft": 360,
      "setupFee": 0,
      "perDebitFee": 0
    }
  },
  // Pay off mortgage or invest calculator — tool-usage pass (2026-11-04). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-11-04-tool-usage/drafts/).
  {
    "id": "pay-off-mortgage-or-invest-calculator",
    "islandId": "pay-off-mortgage-or-invest-calculator",
    "label": "Pay Off Mortgage or Invest",
    "navOrder": 58,
    "metaTitle": "Pay Off Mortgage or Invest Calculator: Break-Even Return",
    "metaDescription": "Pay off mortgage or invest calculator. Enter your loan, extra cash, return and tax rate to see which path ends ahead after tax and your break-even return.",
    "targetKeyword": "pay off mortgage or invest calculator",
    "h1": "Pay Off Mortgage or Invest Calculator",
    "introText": "Pay off the mortgage when your expected return is below the break-even return. If your expected return is above it, invest the extra instead. Enter your balance, mortgage rate, months left, extra cash each month, expected annual return and tax rate on gains in the pay off mortgage or invest calculator below. It shows which path ends ahead after tax and by how much, the break-even return, the interest saved by paying off early and how much sooner the loan is gone.\n\nTake a $300,000 balance at 6.5% with 360 months left. You have $300 extra a month, expect a 7% return and pay 15% tax on gains. The monthly payment is $1,896.20. In our internal calculation, we followed the same $300 a month both ways, month by month. Paying off early ends $8,188.38 ahead because the 7% return sits below the 7.19% break-even. You can check the result by changing any input.",
    "howItWorks": "The calculator gives both paths the same cash each month until the loan's scheduled payoff date. That cash is the mortgage payment plus the extra. Paying off early sends the extra to principal. Once the loan is gone, the full payment plus the extra is invested every month, including the cash left over in the payoff month. Investing sends the extra to investments every month while the loan runs on schedule. Investments grow monthly at your annual return, and at the end, tax is charged on gains (balance minus contributions) at your tax rate. Both homes are paid off by the original payoff date, so the comparison comes down to the after-tax invested balance on each path.\n\nThe break-even return is the annual return at which both paths end equal. Compare it with the return you expect after fees. Below the break-even, paying off early wins, and above it, investing wins. On the example loan, the break-even is 7.19%, so the 7% placeholder leaves paying off early $8,188.38 ahead. Paying off early also ends the loan 110 months sooner and saves $135,115.17 in interest. The pay-off-early path ends with an after-tax balance of $322,598.79 at the original payoff date, against $314,410.41 for investing the $300. At a 5% return on the same loan, paying off early ends $72,807.70 ahead. Treat the 7% return and 15% tax rate as placeholders and replace them with your own.\n\nA lower mortgage rate moves the break-even down. Keep the same balance, term, extra cash and tax rate but use a 3% mortgage, and the break-even return is 3.40%. At a 7% return, investing then ends $116,226.56 ahead. A tax-free account also lowers the break-even. Enter 0% tax for a Roth individual retirement account (IRA) or another account with no tax on gains, and the 6.5% loan has a break-even of 6.70%. That break-even equals the loan's effective annual rate. At a 7% return, investing ends $14,210.46 ahead.\n\nThe calculator assumes steady returns with no market losses. Real returns vary year to year, and investing can lose money while paying off principal cannot. It ignores the mortgage-interest deduction because [Internal Revenue Service (IRS) Publication 936](https://www.irs.gov/publications/p936) lets you deduct home mortgage interest only if you itemize deductions on Schedule A. Results cover principal and interest only. Prepaid principal cannot be taken back out without selling or borrowing against the home. If you have no emergency fund, size one with the [emergency fund calculator](/emergency-fund-calculator/) before you send extra cash to the loan.\n\nBased on our internal calculation, pay off early when your expected return is below the break-even, and invest when it is above. A lower mortgage rate or a tax-free account lowers the break-even, which tips the result toward investing. For more worked examples, read the [pay off mortgage early or invest](/guides/pay-off-mortgage-early-or-invest/) guide. Run your own numbers in the pay off mortgage or invest calculator, then use the [mortgage payoff calculator](/mortgage/payoff-calculator/) to see your new payoff date.",
    "faqs": [
      {
        "question": "Should I pay off my mortgage or invest the money?",
        "answer": "Pay off the mortgage if your expected return is below the break-even return, and invest if it is above. Take a $300,000 loan at 6.5% with $300 extra a month. With a 15% tax on gains, the break-even return is 7.19%. At a 7% return, paying off early ends $8,188.38 ahead."
      },
      {
        "question": "What return do I need to beat my mortgage rate?",
        "answer": "You need a return above the break-even return the calculator shows, and that figure can sit above your mortgage rate. With a 15% tax on gains, a 6.5% loan has a break-even return of 7.19%. With no tax on gains, the break-even is 6.70%, which equals the loan's effective annual rate."
      },
      {
        "question": "Is it better to pay off a 3% mortgage or invest?",
        "answer": "On a 3% mortgage, investing comes out ahead at a 7% return. The example uses a $300,000 balance, 360 months left and $300 extra a month. With a 15% tax on gains, the break-even return is 3.40%. At a 7% return, investing ends $116,226.56 ahead."
      },
      {
        "question": "Does a Roth IRA change the answer?",
        "answer": "Yes, a Roth IRA lowers the break-even return because gains are not taxed. Enter 0% tax for a Roth IRA or any account with no tax on gains. On the 6.5% example loan, the break-even drops from 7.19% to 6.70%. At a 7% return, investing then ends $14,210.46 ahead."
      },
      {
        "question": "Should I count the mortgage interest deduction?",
        "answer": "The calculator leaves the mortgage-interest deduction out. [IRS Publication 936](https://www.irs.gov/publications/p936) lets you deduct home mortgage interest only if you itemize deductions on Schedule A. If you itemize, the results do not include the deduction, so read the [pay off mortgage vs invest comparison](/compare/pay-off-mortgage-vs-invest/) before you decide."
      },
      {
        "question": "What does the calculator leave out?",
        "answer": "The calculator assumes steady returns with no market losses, though real returns vary year to year and investing can lose money. It ignores the mortgage-interest deduction and shows principal and interest only. To see how weaker returns change the answer, enter a lower return: at 5% on the example loan, paying off early ends $72,807.70 ahead."
      },
      {
        "question": "Should I build an emergency fund before paying extra on my mortgage?",
        "answer": "Build the emergency fund first. Prepaid principal cannot be taken back out without selling or borrowing against the home. Size your fund with the [emergency fund calculator](/emergency-fund-calculator/), then come back and test extra payments."
      },
      {
        "question": "What if I pay off the mortgage early and then invest?",
        "answer": "The calculator models that path when you choose to pay off early. Once the loan is gone, the full payment plus the extra is invested every month, including the cash left over in the payoff month. On the example loan, the loan ends 110 months sooner, and the after-tax balance reaches $322,598.79 at the original payoff date. To see the new payoff date for your own loan, use the [mortgage payoff calculator](/mortgage/payoff-calculator/)."
      }
    ],
    "updated": "2026-11-04",
    "defaultPreset": {
      "balance": 300000,
      "ratePct": 6.5,
      "monthsLeft": 360,
      "extraPerMonth": 300,
      "returnPct": 7,
      "taxOnGainsPct": 15
    }
  },
  // Social Security COLA calculator — mindmap-pass 2026-10-14 (2027 COLA brief). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-14-cola/drafts/).
  {
    "id": "social-security-cola-calculator",
    "islandId": "social-security-cola-calculator",
    "label": "Social Security COLA",
    "navOrder": 56,
    "metaTitle": "Social Security COLA Calculator: Your 2027 Benefit at 3.6%",
    "metaDescription": "Free Social Security COLA calculator. Enter your monthly benefit to see your 2027 amount after the 3.6% raise, plus a chart of common benefit amounts.",
    "targetKeyword": "social security cola calculator",
    "h1": "Social Security COLA Calculator for 2027",
    "introText": "A Social Security cost-of-living adjustment (COLA) calculator finds your 2027 benefit by multiplying your current monthly benefit by 1.036 and rounding down to the dime. If a Medicare Part B premium comes out of your check, subtract it and round the payment down to the whole dollar. The [Social Security Administration (SSA)](https://www.ssa.gov/news/en/press/releases/2026-10-14.html) set the 2027 COLA at 3.6%. Enter your benefit in the Social Security COLA calculator below to see your own 2027 amount.\n\nFor example, take a $2,000 monthly benefit before any Medicare deduction. Multiplied by 1.036, it becomes $2,072.00 in 2027. That is $72.00 more a month and $864.00 more over 12 months. A $1,642 benefit, SSA's estimated average for all disabled workers before the raise, becomes $1,701.10. That is $59.10 more a month. A $2,095 benefit, the estimated average for retired workers, becomes $2,170.40, or $75.40 more each month.",
    "howItWorks": "The calculator follows SSA's rounding rule in its [Program Operations Manual System (POMS), section RS 00601.020](https://secure.ssa.gov/poms.nsf/lnx/0300601020). Enter the benefit before any Medicare deduction, as shown on your 2026 COLA notice or in my Social Security. The calculator multiplies that amount by 1.036, which applies the 3.6% COLA for 2027. It then rounds the result down to the next lower dime, because SSA rounds any monthly benefit that is not a multiple of $0.10 that way. If you entered a Medicare Part B premium, the calculator subtracts it and rounds the payment down to the next lower whole dollar. On a $2,000 benefit, multiplying gives exactly $2,072.00, so no dime rounding is needed. The results show the 2027 benefit to the cent, the monthly increase and the increase over 12 months. For $2,000, those increases are $72.00 a month and $864.00 a year.\n\nBelow the calculator, the 2027 COLA increase chart lists common benefit amounts. The rows run from $500 to $4,000 in steps of $250. Each row shows the benefit now, the 2027 benefit and the monthly increase, all before any Medicare deduction. A $1,000 benefit becomes $1,036.00, a raise of $36.00 a month. A $3,000 benefit becomes $3,108.00, or $108.00 more each month. Every row rises by 3.6%, so the dollar increase grows as the benefit grows. If your benefit falls between two rows, type the exact amount into the calculator instead.\n\nSSA applies the COLA to your primary insurance amount (PIA), which is your benefit at full retirement age, and then recomputes your benefit from it. The calculator applies 3.6% straight to the amount you enter and skips that recomputation. If you claimed early or receive a family benefit, your actual 2027 amount can differ from this estimate by a few cents. Your COLA notice from SSA shows the exact figure, so go by the notice when the two disagree. Taxes are not modeled. Every amount the calculator shows is before tax.\n\nOn November 17, 2026, the Centers for Medicare & Medicaid Services (CMS) announced the 2027 standard Medicare Part B premium in its [fact sheet](https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles). The standard monthly rate is $209.40, up $6.50 from $202.90. The Part B field still starts at zero so the gross raise shows first, a button fills in $209.40, and higher-income enrollees enter the amount on their notice. For example, a $1,642 benefit with a $200 premium entered pays $1,501.\n\nSocial Security benefits rise starting with the January 2027 payment. Your COLA notice appears online in my Social Security starting late November and arrives by mail in December. If you are not enrolled in paperless delivery, the notice is mailed in December. The one-page notice lists the exact dates and dollar amounts of your new benefit and any deductions. If you get Supplemental Security Income (SSI), payments rise starting December 31, 2026, and the [SSI increase for 2027](/guides/ssi-increase-2027/) guide covers them. If you get Social Security Disability Insurance (SSDI), see the [2027 SSDI COLA](/guides/2027-ssdi-cola/) guide. For the announcement and SSA's average benefit estimates, read the [2027 Social Security COLA guide](/guides/2027-social-security-cola/).",
    "faqs": [
      {
        "question": "How do I calculate my COLA increase for 2027?",
        "answer": "Multiply your current monthly benefit by 1.036, then round down to the next lower dime. If a Medicare Part B premium is deducted, subtract it and round the payment down to the next lower whole dollar. A $2,000 benefit becomes $2,072.00, which is $72.00 more a month."
      },
      {
        "question": "What is the COLA increase for 2027?",
        "answer": "The cost-of-living adjustment (COLA) for 2027 is 3.6%. The Social Security Administration (SSA) announced it on October 14, 2026, in a [press release](https://www.ssa.gov/news/en/press/releases/2026-10-14.html). It is based on the increase in the Consumer Price Index for Urban Wage Earners and Clerical Workers (CPI-W) from the third quarter of 2025 through the third quarter of 2026. The 2026 COLA was 2.8%."
      },
      {
        "question": "How much will a $2,000 Social Security check be in 2027?",
        "answer": "A $2,000 benefit becomes $2,072.00 a month in 2027, before any Medicare deduction. That is $72.00 more each month, or $864.00 more over 12 months. If Medicare Part B comes out of your check, subtract the 2027 premium and round the payment down to the whole dollar."
      },
      {
        "question": "When will I see the 2027 COLA in my check?",
        "answer": "Social Security benefits rise starting with the January 2027 payment. Supplemental Security Income (SSI) payments rise starting December 31, 2026. Your COLA notice with the exact new amount appears in [my Social Security](https://www.ssa.gov/myaccount/) starting late November and arrives by mail in December. If you are not enrolled in paperless delivery, the notice is mailed in December."
      },
      {
        "question": "Why is my COLA notice a few cents different from the calculator?",
        "answer": "SSA applies the COLA to your primary insurance amount (PIA), your benefit at full retirement age, and recomputes your benefit from it. The calculator applies 3.6% directly to the amount you enter, so an early-claim or family benefit can come out a few cents different. SSA's [rounding rule](https://secure.ssa.gov/poms.nsf/lnx/0300601020) then rounds the benefit down to the dime. Your COLA notice shows the exact figure."
      },
      {
        "question": "Does the calculator include the 2027 Medicare Part B premium?",
        "answer": "Yes, one click applies the Centers for Medicare & Medicaid Services (CMS) final $209.40 standard premium from the [CMS fact sheet](https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles), though the field starts at 0 until you click. Higher-income enrollees enter their own amount from their notice, or check the Message Center of their [my Social Security](https://www.ssa.gov/myaccount/) account. A benefit of $1,642 with a $200 deduction leaves a net payment of $1,501."
      },
      {
        "question": "Does the COLA apply to SSI and disability benefits?",
        "answer": "Yes. Supplemental Security Income (SSI) payments rise starting December 31, 2026, and disability benefits rise with the January 2027 payment. SSA estimates the average benefit for all disabled workers rises from $1,642 to $1,701. See the [2027 SSDI COLA guide](/guides/2027-ssdi-cola/) for Social Security Disability Insurance (SSDI) and the [SSI increase guide](/guides/ssi-increase-2027/) for SSI."
      },
      {
        "question": "Is my COLA taxable?",
        "answer": "This calculator does not model income taxes, so every amount it shows is before tax. Our guide to [whether Social Security is taxable](/guides/is-social-security-taxable/) covers when benefits are taxed."
      }
    ],
    "sources": [
      {
        "label": "SSA: Social Security Announces 3.6 Percent Benefit Increase for 2027",
        "url": "https://www.ssa.gov/news/en/press/releases/2026-10-14.html"
      },
      {
        "label": "SSA: 2027 Cost-of-Living Adjustment (COLA) Fact Sheet",
        "url": "https://www.ssa.gov/news/en/cola/factsheets/2027.html"
      },
      {
        "label": "SSA POMS RS 00601.020: Rounding of benefits",
        "url": "https://secure.ssa.gov/poms.nsf/lnx/0300601020"
      },
      {
        "label": "CMS: 2027 Medicare Parts A & B Premiums and Deductibles",
        "url": "https://www.cms.gov/newsroom/fact-sheets/2027-medicare-parts-b-premiums-deductibles"
      }
    ],
    "updated": "2026-11-25",
    "defaultPreset": {
      "currentBenefit": 2000,
      "partBPremium": 0
    }
  },
  // Roth vs Traditional 401(k) calculator — trend pass (2026-10-17, Lane C). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-17-trend-lane-c/drafts/).
  {
    id: "roth-vs-traditional-401k-calculator",
    islandId: "roth-vs-traditional-401k-calculator",
    label: "Roth vs Traditional 401(k)",
    navOrder: 57,
    metaTitle: "Roth vs Traditional 401(k) Calculator: Taxes & Balance",
    metaDescription:
      "Free Roth vs Traditional 401(k) calculator. See which account leaves more after tax, find your break-even tax rate, and compare balances.",
    targetKeyword: "roth vs traditional 401k calculator",
    h1: "Roth vs Traditional 401(k) Calculator",
    introText:
      "The Roth finishes ahead when your tax rate in retirement is higher than your rate today, the Traditional finishes ahead when it is lower, and the two finish even when the rates match. Enter your yearly deferral, tax rate today, retirement tax rate, annual return and years until withdrawal in the tool above to see who finishes ahead and by how much.\n\nFor example, put $10,000 a year into a Traditional 401(k) at a 22% tax rate today, assuming a 7% annual return over 25 years. The equal-take-home Roth deferral is $7,800 a year. After 25 years, the tax-free Roth balance is $526,547, while the Traditional balance before tax reaches $675,060. If your retirement tax rate matches today's rate at 22%, the tax on the Traditional balance is $148,513, leaving $526,547 after tax. Both accounts finish even. If your retirement rate drops to 12%, the Traditional finishes $67,506 ahead; at 32%, the Roth does.",
    howItWorks:
      "This calculator compares both accounts by holding your take-home pay constant. A Traditional deferral lowers your taxable income, so deferring $10,000 at a 22% tax rate costs $7,800 in take-home pay. A Roth deferral comes out of after-tax pay, so $7,800 into a Roth costs the same $7,800 of take-home pay. Over 25 years, you defer $250,000 into the Traditional account or $195,000 into the Roth. Month-end contributions compound monthly at one twelfth of the annual return, growing the balances over the full term.\n\nBecause both balances grow by the same return factor, that factor cancels out in the comparison. The break-even retirement tax rate always equals your tax rate today. If your tax rate stays at 22% in retirement, the tax on the $675,060 Traditional balance is $148,513, leaving an after-tax balance of $526,547 that ties the Roth. If your retirement rate drops to 12%, the Traditional tax is $81,007, leaving $594,053 after tax. That gives the Traditional account a $67,506 advantage. If your retirement rate rises to 32%, the Traditional tax is $216,019, leaving $459,041 after tax. That gives the Roth a $67,506 win.\n\nIRS contribution rules set the ceiling on how much you can defer each year. For 2026, the [IRS employee deferral limit](https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500) is $24,500. Deferring that full $24,500 into a Traditional 401(k) lowers your taxable income by $24,500. At a 22% tax rate, that creates $5,390 less federal income tax this year than putting the maximum into a Roth. Contributing the full limit to a Roth therefore requires $5,390 more out of your take-home pay. You can split annual elective deferrals between both accounts, provided your combined total stays within the legal limit. Savers aged 50 and over can generally make an $8,000 catch-up contribution if the plan allows it, raising their total to $32,500, while the catch-up limit for ages 60, 61, 62, and 63 is $11,250.\n\nAccording to the [IRS Roth comparison chart](https://www.irs.gov/retirement-plans/roth-comparison-chart), designated Roth 401(k) withdrawals of contributions and earnings are tax-free if the distribution is qualified. A qualified distribution requires holding the account for at least 5 years and taking the payout on or after age 59 and a half, upon disability, or after death. Traditional pre-tax withdrawals are subject to federal and most state income tax. The [IRS required minimum distribution guidance](https://www.irs.gov/retirement-plans/retirement-plans-faqs-regarding-required-minimum-distributions) notes that original owners do not have to take distributions from designated Roth accounts while alive.\n\nThe calculator applies flat tax rates, assumes the same investment return for both options, assumes your Roth withdrawals are qualified, and does not model progressive tax brackets, employer matches, plan fees, or state-specific rules. The starting values are placeholders that you can adjust for your own situation. The calculator compares the two accounts; it does not choose one for you. For the full side-by-side, read our [Roth 401(k) vs Traditional 401(k) comparison](/compare/roth-401k-vs-traditional-401k/) or check the [2026 401(k) limits guide](/guides/401k-contribution-limits-2026/).",
    faqs: [
      { question: "Is it better to use a Roth or traditional 401(k)?", answer: "The Roth is better if your tax rate in retirement will be higher than your rate today, and the Traditional is better if it will be lower. In our worked example, if your tax rate falls from 22% today to 12% in retirement, the Traditional 401(k) finishes ahead by $67,506. If your rate rises to 32% in retirement, the Roth finishes ahead by $67,506, while equal 22% rates result in a tie. Use the calculator to run your own rates." },
      { question: "What is the break-even tax rate for a Roth vs a traditional 401(k)?", answer: "The break-even retirement tax rate equals your tax rate today. Because both accounts experience the same investment compounding over time, the growth factor cancels out completely. If your retirement tax rate matches your current tax rate, both accounts provide the same after-tax spending money." },
      { question: "Why is the Roth deferral smaller than the Traditional deferral in this calculator?", answer: "The calculator equalizes your take-home pay between the two options. Traditional contributions use pre-tax dollars, which reduces your current taxable income and lowers your tax bill. A Roth contribution uses after-tax dollars, so you must contribute a smaller dollar amount to give up the same take-home pay." },
      { question: "How do I know what my tax rate will be in retirement?", answer: "No one can know their future tax rate with certainty. You can review current brackets on the [IRS federal income tax rates page](https://www.irs.gov/filing/federal-income-tax-rates-and-brackets) and test several different retirement rates in the calculator." },
      { question: "Can I split my contributions between a Roth and a traditional 401(k)?", answer: "Yes, if your plan offers both, you can split your annual deferrals between them. Your combined elective deferrals cannot exceed the 2026 annual limit of $24,500. Savers aged 50 and over can generally add an $8,000 catch-up contribution if the plan allows it, which raises their overall deferral limit to $32,500." },
      { question: "When are Roth 401(k) withdrawals tax-free?", answer: "Roth 401(k) distributions are tax-free when they meet IRS qualified distribution rules. You must have held the account for at least 5 years. The payout must also occur on or after age 59 and a half, as a result of disability, or after your death." },
      { question: "Do I have to take required minimum distributions from a Roth 401(k)?", answer: "Original account owners do not have to take required minimum distributions from designated Roth accounts during their lifetime. Beneficiaries who inherit a designated Roth account, however, remain subject to IRS distribution rules." },
      { question: "What does this calculator leave out?", answer: "The tool does not model employer matching contributions, plan administrative fees, state tax nuances, or progressive tax brackets. It also leaves out annual IRS contribution caps. For more details on these rules, read our [Roth 401(k) vs Traditional 401(k) comparison](/compare/roth-401k-vs-traditional-401k/) and our overview of [2026 401(k) limits](/guides/401k-contribution-limits-2026/)." },
    ],
    sources: [
      { label: "IRS: 401(k) limit increases to $24,500 for 2026, IRA limit increases to $7,500", url: "https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500" },
      { label: "IRS: Roth comparison chart", url: "https://www.irs.gov/retirement-plans/roth-comparison-chart" },
      { label: "IRS: Retirement plans FAQs regarding required minimum distributions", url: "https://www.irs.gov/retirement-plans/retirement-plans-faqs-regarding-required-minimum-distributions" },
      { label: "IRS: Federal income tax rates and brackets", url: "https://www.irs.gov/filing/federal-income-tax-rates-and-brackets" },
    ],
    updated: "2026-10-17",
    defaultPreset: {"traditionalAnnual": 10000, "currentRatePct": 22, "retirementRatePct": 22, "returnPct": 7, "years": 25},
  },
  // Florida Amendment 3 calculator — X-trends pass (2026-10-19). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-19-xtrends/drafts/).
  {
    id: "florida-amendment-3-calculator",
    islandId: "florida-amendment-3-calculator",
    label: "Florida Amendment 3",
    navOrder: 58,
    metaTitle: "Florida Amendment 3 Property Tax Calculator",
    metaDescription:
      "Calculate your property tax savings under Florida Amendment 3. See estimated 2027 and 2028 homestead savings based on your home value and millage rate.",
    targetKeyword: "florida amendment 3 property tax calculator",
    h1: "Florida Amendment 3 Property Tax Calculator",
    introText:
      "Florida Amendment 3 property tax savings equal your extra exempt value multiplied by your non-school millage rate. At the 10.5-mill statewide average, savings are about $1,035 in 2027 and about $2,085 in 2028 for homes assessed above $250,000. Lower-valued homes save less because the exemption cannot exceed the assessed value of the property.\n\nTake a home with an assessed value of $400,000 taxed at 10.5 mills. The non-school property tax bill today is $3,660.18 under the current $51,411 exemption. In 2027, the bill drops to $2,625.00 for a savings of $1,035.18. In 2028, the bill falls to $1,575.00, saving you $2,085.18 each year.",
    howItWorks:
      "The calculator works out your non-school property tax bill with this formula: tax bill equals assessed value minus the homestead exemption, multiplied by mills divided by 1,000. One mill equals $1 of tax per $1,000 of taxable value. The baseline calculation uses the current non-school exemption figure of $51,411. Florida voters approved Amendment 3 on November 3, 2026 (about 62% yes on election-night reporting, above the 60% needed), so the exemption increases to $150,000 in 2027 and reaches $250,000 in 2028.\n\nOnly non-school levies change under this proposal. These non-school taxes fund county services, cities, and special districts. School property taxes make up about 40% of the average tax bill and stay completely unchanged. \n\nThe savings come directly from shielding more value from non-school taxes. In 2027, the $150,000 exemption frees an extra $98,589 from taxation compared to the current $51,411 baseline. In 2028, the $250,000 exemption protects an extra $198,589. At the 10.5-mill average rate, those extra exemptions produce your annual tax reductions.\n\nA home assessed at $100,000 pays a non-school bill of $510.18 today at 10.5 mills. That bill drops to $0.00 in 2027 and stays at $0.00 in 2028. Total savings are $510.18 both years, because the exemption cannot exceed the home's value. A $400,000 home taxed at 15 mills pays $5,228.84 today. That bill drops to $3,750.00 in 2027, saving $1,478.84. In 2028, the bill drops to $2,250.00, saving $2,978.84.\n\nState economists estimate a recurring local property tax revenue loss of nearly $12 billion. Local governments may adjust future millage rates in response, which would alter your final bill. The tool does not model annual inflation adjustments starting in 2029, the five-year phase-in for newcomers, or the Save Our Homes cap. This tool is not for renters or owners of vacation and rental homes, who receive no homestead exemption. To see how property taxes factor into your total monthly housing payment, use our [mortgage calculator](/mortgage/). You can also browse [all calculators](/calculators/) to model other household expenses.",
    faqs: [
      { question: "Did Florida Amendment 3 pass?", answer: "Yes, Florida voters approved Amendment 3 on November 3, 2026 with about 62% yes on election-night reporting, above the 60% needed, according to the [WUSF/News Service of Florida report](https://www.wusf.org/politics-issues/2026-11-03/florida-2026-election-results-voters-approve-amendment-3-property-tax-reduction); final certified totals may differ slightly." },
      { question: "How much will Florida Amendment 3 save me on property taxes?", answer: "A home assessed above $250,000 saves about $1,035 in 2027 and about $2,085 in 2028 at the 10.5-mill statewide average. Higher millage rates yield larger dollar savings, while lower-valued homes save less because the exemption cannot exceed the property's assessed value. Enter your assessed value and local non-school millage in the calculator above to see your exact figures." },
      { question: "What does Florida Amendment 3 change?", answer: "Amendment 3 raises the homestead exemption for non-school levies to $150,000 in 2027 and $250,000 in 2028. It also lowers the annual assessment growth cap on non-homestead property from 10% to 5%. Existing Save Our Homes rules and personal exemptions remain unchanged." },
      { question: "Does Amendment 3 lower school property taxes?", answer: "No. The amendment does not apply to school property taxes. School taxes make up about 40% of the average tax bill and stay unchanged under the approved amendment." },
      { question: "When would the bigger homestead exemption start?", answer: "The first expansion takes effect on January 1, 2027, raising the non-school exemption to $150,000. The full $250,000 exemption begins on January 1, 2028. Annual inflation adjustments using the Consumer Price Index begin on January 1, 2029." },
      { question: "Why do I save less if my home is worth less than $250,000?", answer: "Your exemption cannot be larger than the assessed value of your home. A home assessed at $100,000 pays zero non-school taxes once the exemption reaches $100,000. Any exemption value beyond the home's total assessed value produces no additional savings." },
      { question: "Who gets the full $250,000 exemption?", answer: "Permanent Florida residents as of December 31, 2026 receive the full expanded exemptions in 2027 and 2028. Newcomers start with a $50,000 exemption and ramp up to $250,000 after five years. Local governments can shorten that five-year waiting period after 2030." },
      { question: "What happens to rental and vacation property under Amendment 3?", answer: "Non-homestead properties do not receive the larger homestead exemption. Instead, commercial, rental, and vacation properties see their annual assessment growth cap drop from 10% to 5%. That cap limits how quickly an assessed value can increase each year." },
      { question: "Where do I find my millage rate?", answer: "The statewide average non-school rate used in published examples is 10.5 mills. Sum the rates for your county, municipality, and special districts while excluding school districts. For more on the amendment and local rates, see the [Florida TaxWatch property-tax resource center](https://floridataxwatch.org/research/florida-property-tax-resource-center/)." },
    ],
    sources: [
      { label: "Florida TaxWatch: Florida property tax resource center", url: "https://floridataxwatch.org/research/florida-property-tax-resource-center/" },
      { label: "WUSF / News Service of Florida: voters approve Amendment 3", url: "https://www.wusf.org/politics-issues/2026-11-03/florida-2026-election-results-voters-approve-amendment-3-property-tax-reduction" },
    ],
    updated: "2026-11-04",
    defaultPreset: {"mills": 10.5, "assessedValue": 400000},
  },
  // Student loan wage garnishment calculator — X-trends pass (2026-10-20). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-20-xtrends/drafts/).
  {
    id: "student-loan-wage-garnishment-calculator",
    islandId: "student-loan-wage-garnishment-calculator",
    label: "Student Loan Garnishment",
    navOrder: 59,
    metaTitle: "Student Loan Wage Garnishment Calculator: 15% Rule",
    metaDescription:
      "Free student loan wage garnishment calculator. See how much of your paycheck, tax refund and Social Security could be taken for a defaulted federal loan.",
    targetKeyword: "student loan wage garnishment calculator",
    h1: "Student Loan Wage Garnishment Calculator",
    introText:
      "The government can take up to 15% of your disposable pay per paycheck for a defaulted federal student loan. Disposable pay is what remains after legally required withholdings are subtracted. On $2,000 of disposable pay every two weeks, that is $300 per paycheck. It adds up to about $650 a month and $7,800 a year. Enter your own balance, disposable pay, pay frequency, tax refund and Social Security benefit in the calculator above to replace its starting figures.\n\nFor example, take a $30,000 defaulted balance with $2,000 of disposable pay every two weeks. Add an expected $3,000 federal tax refund and no Social Security. Wage garnishment takes $7,800 in the first year, and the refund offset takes the full $3,000. That puts first-year exposure at $10,800. Garnishment alone would need about 47 months to clear the balance.",
    howItWorks:
      "The calculator takes 15% of the disposable pay you enter for each paycheck. That is the most an administrative wage garnishment may take under [Title 20 of the United States Code (U.S.C.), section 1095a](https://www.law.cornell.edu/uscode/text/20/1095a), unless you agree in writing to more. Disposable pay is the part of your pay left after legally required withholdings are subtracted, so leave voluntary deductions such as 401(k) contributions or health premiums in the number you enter. The monthly amount is 15% of disposable pay times paychecks per year, divided by 12.\n\nA tax refund can be taken in part or in full, because the Treasury can apply a federal refund to certain unpaid debts and send the rest to the filer, as the [Internal Revenue Service (IRS)](https://www.irs.gov/newsroom/tax-refunds-may-be-applied-to-offset-certain-debts) explains. The calculator counts the refund you enter, up to your balance. For Social Security, it uses the cap in [Title 31 of the Code of Federal Regulations (CFR), section 285.4](https://www.law.cornell.edu/cfr/text/31/285.4), which is the lesser of 15% of the monthly benefit or the amount above $750. The rule's own example is an $850 benefit, which has a $100 cap.\n\nGarnishment cannot start without written notice at least 30 days before proceedings begin. If you file a petition within 15 days of the notice's mailing, you get a hearing. A refund offset follows a separate Treasury notice that schedules the offset to begin in 65 days. According to [Federal Student Aid](https://studentaid.gov/articles/default/), a repayment agreement with the first payment made within 65 days of the notice avoids the offset, and a hearing request must be postmarked within 65 days of receiving it.\n\nThe first-year total adds 12 months of wage garnishment, the refund and 12 months of Social Security offset, and it never exceeds the balance. With the starting inputs, that total is $10,800 on a $30,000 balance. Drop the balance to $5,000 and the first-year total is capped at $5,000, with garnishment alone clearing it in about 8 months. A third case uses $1,500 of disposable pay every two weeks, a $20,000 balance, no refund and $1,800 a month in Social Security. Garnishment takes $225 per paycheck, or $5,850 a year, and the Social Security offset is $270 a month, for a first-year total of $9,090.\n\nThe calculator does not add interest or collection costs to the balance, and it does not model other garnishments, state rules or a hardship hearing. Any of those, or a hearing outcome, can change your real figure. Skip this tool if you hold only private student loans, because private lenders cannot use these federal tools. It also does not fit borrowers who are current, since federal loans enter default only after 270 days without a payment. The Washington Sun reported on Oct 19, 2026, that the administration is preparing garnishment and offsets for roughly 10 million defaulted borrowers, likely starting next year, and the Education Department has not confirmed that timing. To leave default, read [what happens if you don't pay your student loans](/guides/what-happens-if-you-dont-pay-your-student-loans/) for rehabilitation and Direct Consolidation, then contact your servicer.",
    faqs: [
      { question: "How much can the government garnish from my paycheck for defaulted student loans?", answer: "The government can take up to 15% of your disposable pay per paycheck, unless you agree in writing to more. On $2,000 of disposable pay every two weeks, that is $300 per paycheck. Across 26 paychecks it comes to $7,800 a year." },
      { question: "What counts as disposable pay?", answer: "Disposable pay is the part of your pay that remains after legally required withholdings are subtracted. Voluntary deductions such as 401(k) contributions or health premiums are not subtracted. Leave them in the disposable pay figure you enter in the calculator above." },
      { question: "Can my tax refund be taken for a defaulted student loan?", answer: "Yes. The Treasury can use part or all of a federal tax refund to pay certain unpaid debts and sends the rest to the filer, according to the [Internal Revenue Service](https://www.irs.gov/newsroom/tax-refunds-may-be-applied-to-offset-certain-debts). The calculator counts the full refund you enter, up to your balance. A $3,000 refund on a $30,000 balance is taken in full." },
      { question: "Can Social Security be garnished for student loans?", answer: "Yes, a Social Security offset can take the lesser of 15% of the monthly benefit or the amount above $750. Take an $800 monthly benefit, where 15% would be $120. Only $50 of that benefit sits above $750, so the offset is $50. Under this rule, a benefit of $750 or less leaves nothing to offset." },
      { question: "Do I get notice before wage garnishment starts?", answer: "Yes. You must get written notice at least 30 days before wage garnishment proceedings start, under [20 U.S.C. 1095a](https://www.law.cornell.edu/uscode/text/20/1095a). If you file a petition within 15 days of the notice's mailing, you get a hearing. A tax refund offset comes with its own Treasury notice and a 65-day window." },
      { question: "Are student loan collections really coming back after the midterms?", answer: "The Education Department has not announced when expanded collections will start. The Washington Sun reported on Oct 19, 2026, that the administration is preparing wage garnishment and offsets for roughly 10 million borrowers in default, likely starting next year. The report said an announcement is unlikely before the midterm elections and that some officials want garnishment to begin for the 2027 tax year. It also said Treasury is moving to hire private debt collectors, possibly as soon as November." },
      { question: "Does this apply to private student loans?", answer: "No. Private lenders cannot use these wage garnishment and offset tools, which apply to defaulted federal student loans. If you hold only private loans, the calculator's figures do not apply to you." },
      { question: "How do I stop garnishment or offset?", answer: "You can avoid a refund offset with a repayment agreement if the first payment is made within 65 days of the notice, and you can leave default through rehabilitation or Direct Consolidation. Rehabilitation takes nine on-time agreed payments over roughly 10 months and removes the default record. Direct Consolidation can resolve the default in weeks but leaves the default record. Contact your servicer and read the [Federal Student Aid default page](https://studentaid.gov/articles/default/) before you choose." },
    ],
    sources: [
      { label: "20 U.S.C. 1095a: Garnishment requirements", url: "https://www.law.cornell.edu/uscode/text/20/1095a" },
      { label: "31 CFR 285.4: Offset of Social Security benefit payments", url: "https://www.law.cornell.edu/cfr/text/31/285.4" },
      { label: "IRS: Tax refunds may be applied to offset certain debts", url: "https://www.irs.gov/newsroom/tax-refunds-may-be-applied-to-offset-certain-debts" },
      { label: "Federal Student Aid: Student loan default and collections FAQs", url: "https://studentaid.gov/articles/default/" },
    ],
    updated: "2026-10-28",
    defaultPreset: {"disposablePay": 2000, "frequency": "biweekly", "taxRefund": 3000, "ssBenefit": 0, "balance": 30000},
  },
  // Tax bracket calculator, Autocomplete pass (2026-10-21). Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-10-21-autocomplete/drafts/).
  {
    "id": "tax-bracket-calculator",
    "islandId": "tax-bracket-calculator",
    "label": "Tax Bracket",
    "navOrder": 60,
    "metaTitle": "Tax Bracket Calculator 2026: Find Your Bracket & Rate",
    "metaDescription": "Tax bracket calculator for 2026. Enter income and filing status to see your federal bracket, estimated tax, effective rate and room left in your bracket.",
    "targetKeyword": "tax bracket calculator",
    "h1": "Tax Bracket Calculator",
    "introText": "Your tax bracket is the rate on your last dollar of taxable income. The tax bracket calculator above finds your taxable income by subtracting a deduction from your income before deductions. It uses the standard deduction unless you enter your own total. Add your filing status to see your 2026 federal bracket, estimated tax and effective rate, plus the room left before the next bracket starts.\n\nFor example, take a single filer with $85,000 of income and the $16,100 standard deduction. Taxable income is $68,900, so the top dollars land in the 22% bracket and the tax comes to $9,870. That is an effective rate of 11.6%, with $36,800 of room before the 24% bracket starts.",
    "howItWorks": "The calculator subtracts the standard deduction, or a custom itemized total you enter, from your income before deductions to get taxable income, which never goes below zero. The 2026 standard deduction is $16,100 for a single filer and for married filing separately. It is $32,200 for married filing jointly and $24,150 for head of household, and your filing status also sets where each bracket starts.\n\nTax is figured band by band, so only the dollars inside each band are taxed at that band's rate. For the single filer in the example above, the first $12,400 of taxable income is taxed at 10%, which is $1,240. The next $38,000 is taxed at 12%, which adds $4,560.\n\nThe last $18,500 is taxed at 22% for $4,070, and that top band sets the marginal rate, which is the rate of the highest band holding any taxable dollar. The effective rate divides total tax by income before deductions, so $9,870 on $85,000 comes to 11.6%. Room left is the taxable income you can add before the next bracket starts, which is $36,800 here because the 24% band begins at $105,700.\n\nA married couple filing jointly with $150,000 of income lands in the 22% bracket at an effective rate of 10.2%. A head of household with $60,000 of income owes $3,948 and sits in the 12% bracket. A single filer with $250,000 of income reaches the 32% bracket, but the effective rate is 20.5%.\n\nThe calculator applies ordinary-income brackets only, so it leaves out credits, capital gains rates, the qualified business income deduction, payroll tax and state tax. It is the wrong tool if you need a full return, owe self-employment tax or have capital gains, and [ordinary income vs capital gains tax](/compare/ordinary-income-vs-capital-gains-tax/) covers capital gains rates. A bigger deduction or a different filing status changes the result, so rerun the calculator with those inputs, then read the guide on [how much tax you will owe](/guides/how-much-tax-will-i-pay/). For filing and extension dates, see our [tax filing deadline 2027](/guides/tax-filing-deadline-2027/) guide. Skip the bracket rate when you want the size of your check, because withholding is not the same as tax owed; the [paycheck calculator](/paycheck-calculator/) and the [bonus paycheck calculator](/paycheck-calculator/bonus-paycheck-calculator/) show what you keep.",
    "faqs": [
      {
        "question": "What tax bracket am I in?",
        "answer": "Your bracket is the rate on your last dollar of taxable income, which is your income after the deduction. A single filer with $85,000 of income has $68,900 of taxable income and lands in the 22% bracket. Enter your own income and filing status in the calculator above to see yours."
      },
      {
        "question": "How do you calculate your tax bracket?",
        "answer": "Subtract your deduction from your income, then find the band that holds your last taxable dollar. For a single filer, the 22% band covers taxable income over $50,400 up to $105,700. The calculator above does both steps and names the bracket for you."
      },
      {
        "question": "What is the difference between a marginal and an effective tax rate?",
        "answer": "The marginal rate is the rate on your last taxable dollar, and the effective rate is your total tax divided by income before deductions. A single filer with $85,000 of income has a 22% marginal rate. The same filer's effective rate is 11.6%, because $9,870 of tax is spread across all $85,000."
      },
      {
        "question": "Does moving into a higher bracket mean all my income is taxed more?",
        "answer": "No. Only the dollars inside the higher band are taxed at the higher rate. A single filer whose taxable income rises past $105,700 pays 24% on the dollars above that line. The tax on every dollar below $105,700 stays the same."
      },
      {
        "question": "What are the 2026 federal tax brackets?",
        "answer": "The 2026 federal rates run from 10% to 37% across seven brackets. For a single filer, the top 37% rate starts above $640,600 of taxable income. The [2026 tax brackets guide](/guides/2026-tax-brackets/) lists every threshold for each filing status, and the [projected 2027 brackets](/guides/2027-tax-brackets-projected/) cover the following year. The figures come from the Internal Revenue Service (IRS) [Revenue Procedure for the 2026 tax year](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf)."
      },
      {
        "question": "What is the standard deduction for 2026?",
        "answer": "The 2026 standard deduction is $16,100 for a single filer. It is also $16,100 for married filing separately, $32,200 for married filing jointly and $24,150 for head of household. The calculator uses it by default unless you enter a custom deduction. The amounts appear in the [IRS release on the 2026 adjustments](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill)."
      },
      {
        "question": "How do I lower my taxable income to drop a bracket?",
        "answer": "In this calculator, a deduction larger than the standard deduction is what lowers taxable income. A single filer with $68,900 of taxable income must get it to $50,400 or less to reach the 12% bracket. That takes $18,500 more in deductions, so enter a custom total above to test it. This page does not give personal tax advice."
      },
      {
        "question": "Does this calculator include state tax?",
        "answer": "No. The calculator covers federal ordinary-income brackets only, with no state tax. It also leaves out payroll tax, credits, capital gains rates and the qualified business income deduction. Add your state tax separately, and browse [all calculators](/calculators/) for other money tools. To [estimate your take-home pay](/paycheck-calculator/) after payroll tax, use the paycheck calculator."
      }
    ],
    "sources": [
      {
        "label": "IRS Revenue Procedure 2025-32 (2026 inflation adjustments)",
        "url": "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"
      },
      {
        "label": "IRS: Tax inflation adjustments for tax year 2026",
        "url": "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill"
      }
    ],
    "updated": "2026-12-09",
    "published": "2026-10-21",
    "defaultPreset": {
      "income": 85000,
      "status": "single",
      "useStandard": true,
      "itemized": 0
    }
  },
  // Debt-to-Income Ratio calculator — tool-usage pass (2026-10-21). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-21-tool-usage/drafts/).
  {
    id: "debt-to-income-ratio-calculator",
    islandId: "debt-to-income-ratio-calculator",
    label: "Debt-to-Income Ratio",
    navOrder: 61,
    metaTitle: "Debt to Income Ratio Calculator: DTI vs Lender Limits",
    metaDescription:
      "Debt to income ratio calculator. Enter income and debt payments to see your DTI, housing ratio and room before Fannie Mae's 36%, 45% and 50% limits.",
    targetKeyword: "debt to income ratio calculator",
    h1: "Debt-to-Income Ratio Calculator",
    introText:
      "Divide your monthly debt payments by your gross monthly income, then multiply by 100. The result is your debt-to-income (DTI) ratio, which the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-a-debt-to-income-ratio-en-1791/) defines as all your monthly debt payments divided by your gross monthly income. Enter your income and each payment in the debt to income ratio calculator below to see your DTI, your housing-only ratio and your total monthly debt payments. It also shows how much more you could pay each month before reaching the 36%, 45% and 50% limits in the [Fannie Mae Selling Guide](https://selling-guide.fanniemae.com/sel/b3-6-02/debt-income-ratios).\n\nFor example, take $6,500 of gross monthly income. Housing costs $1,650 and the auto loan costs $450. Student loans add $250 and card minimums add $120, for $2,470 a month. That is a 38.0% DTI, which is $130 over Fannie Mae's 36% limit on a manually underwritten mortgage. You still have $455 of room before the 45% line.",
    howItWorks:
      "The debt to income ratio calculator uses DTI = total monthly debt payments ÷ gross monthly income × 100. Your housing payment counts with taxes, insurance and homeowners association (HOA) dues included. Auto loans, student loans, credit card minimums, personal loans, child support and alimony count too. Enter the monthly minimum payment for each debt, because the balance does not go in the formula. Utilities, phone, groceries and insurance you pay on your own stay out of the total. The CFPB example adds a $1,500 mortgage, a $100 auto loan and $400 of other debts. That is $2,000 a month on $6,000 of income, which the calculator shows as 33.3%.\n\nEnter gross monthly income, which is your pay before taxes. If you want to know whether a payment fits the take-home pay that reaches your bank account, DTI will not tell you, because it uses income before taxes. Use the [budget calculator](/budget/) for that question. The calculator also returns a housing-only ratio, called the front-end ratio, which divides only the rent or mortgage payment by gross monthly income. On the example, housing alone is 25.4% while the total ratio is 38.0%.\n\nFannie Mae Selling Guide B3-6-02 caps total DTI at 36% of stable monthly income for a manually underwritten loan. That maximum can be exceeded up to 45% if you meet Fannie Mae's credit score and reserve requirements. Loans run through Desktop Underwriter (DU), Fannie Mae's automated underwriting system, can go up to 50%. The room figures use gross monthly income × the line − total monthly debt payments, and they show $0 when you are already over. On the example, room before 45% is $455. Room before 50% is $780.\n\nThese lines are Fannie Mae's limits for mortgages it buys. Meeting one does not mean a lender approves you, since every lender also weighs credit and savings. Federal Housing Administration (FHA), U.S. Department of Veterans Affairs (VA), auto and personal lenders set their own limits. A lender that counts income or debts differently, or a loan program with its own limit, would change where your number lands.\n\nPaying off a whole loan removes its full payment from the total. Clear the $450 auto loan in the example and payments fall to $2,020. DTI drops to 31.1%, with $320 of room before 36%. Raising your gross income also lowers the ratio, and avoiding new debt before you apply keeps payments from climbing. To compare rolling balances into one loan, use the [debt consolidation calculator](/debt-consolidation-calculator/), and to plan card payoff, use the [credit card payoff calculator](/credit-card-payoff/). Then test a price with the [home affordability calculator](/mortgage/home-affordability-calculator/) or the [car affordability calculator](/auto-loan/car-affordability-calculator/), and rerun the debt to income ratio calculator with the new payment.",
    faqs: [
      { question: "How to calculate debt-to-income ratio?", answer: "Add up your monthly debt payments, divide by your gross monthly income and multiply by 100. On $6,500 of gross income, $2,470 of payments gives a 38.0% DTI. The CFPB example of $2,000 a month on $6,000 of income comes out to 33.3%." },
      { question: "What is a good debt-to-income ratio?", answer: "Fannie Mae sets 36% as the maximum total DTI on a manually underwritten mortgage. That can rise to 45% if you meet its credit score and reserve requirements, and to 50% through Desktop Underwriter. FHA, VA, auto and personal lenders set their own limits. A lower ratio leaves more monthly room under each line." },
      { question: "Is 37% a good debt-to-income ratio?", answer: "A 37% DTI is over Fannie Mae's 36% limit for a manually underwritten mortgage. It is under the 45% line, which applies if you meet the credit score and reserve requirements. It is also under the 50% line for Desktop Underwriter loans. The calculator's room figures show how far you are from each line." },
      { question: "Is 35 DTI too high?", answer: "A 35% DTI is under all three Fannie Mae lines. It sits just below the 36% maximum for a manually underwritten loan, so a small new payment could push it over. It is further under the 45% and 50% lines." },
      { question: "What debts count in a debt-to-income ratio?", answer: "Your rent or mortgage payment counts, with taxes, insurance and HOA dues included. Auto loans, student loans, credit card minimums, personal loans, child support and alimony count too. Utilities, phone, groceries and insurance you pay on your own do not count. Enter monthly minimum payments, since balances do not go in the formula." },
      { question: "Do lenders use gross or net income for DTI?", answer: "DTI uses gross income, your pay before taxes. Fannie Mae measures it against stable monthly income. To see whether a payment fits your take-home pay, use the [budget calculator](/budget/) instead." },
      { question: "What is the difference between front-end and back-end DTI?", answer: "Front-end DTI counts only your housing payment. Back-end DTI, the total ratio, counts every monthly debt payment. On the example, the front-end ratio is 25.4% and the total is 38.0%. Fannie Mae's 36%, 45% and 50% lines apply to the total ratio." },
      { question: "How can I lower my debt-to-income ratio quickly?", answer: "Pay off a whole loan to remove its payment from the total. In the example, clearing the $450 auto loan drops DTI from 38.0% to 31.1%. That leaves $320 of room before 36%. Avoid taking on new debt before you apply." },
    ],
    sources: [
      { label: "CFPB: What is a debt-to-income ratio?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-a-debt-to-income-ratio-en-1791/" },
      { label: "Fannie Mae Selling Guide B3-6-02: Debt-to-Income Ratios", url: "https://selling-guide.fanniemae.com/sel/b3-6-02/debt-income-ratios" },
    ],
    updated: "2026-10-21",
    defaultPreset: {"grossMonthlyIncome": 6500, "housing": 1650, "auto": 450, "studentLoans": 250, "creditCards": 120, "otherDebts": 0},
  },
  // Taxable Social Security calculator — tool-usage pass (2026-10-21). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-21-tool-usage/drafts/).
  {
    id: "social-security-taxable-benefits-calculator",
    islandId: "social-security-taxable-benefits-calculator",
    label: "Taxable Social Security",
    navOrder: 62,
    metaTitle: "Social Security Taxable Benefits Calculator 2026",
    metaDescription:
      "Social Security taxable benefits calculator. Enter your benefits and other income to see provisional income, the taxable part and the 50% or 85% tier.",
    targetKeyword: "social security taxable benefits calculator",
    h1: "Social Security Taxable Benefits Calculator",
    introText:
      "You figure the taxable amount from your provisional income. Provisional income is half your Social Security benefits plus all your other income and any tax-exempt interest. Above $25,000 (single) or $32,000 (married filing jointly), up to 50% of benefits is taxable. Above $34,000 or $44,000, up to 85% is taxable. The Social Security taxable benefits calculator below returns the taxable part, your provisional income, the share of benefits taxed and which tier applies.\n\nFor example, take a married couple filing jointly with $42,000 of benefits and $30,000 of other income. Their provisional income is $51,000, and $11,950 of their benefits is taxable. That is 28.5% of the benefits.",
    howItWorks:
      "The calculator follows Worksheet 1 of Internal Revenue Service (IRS) Publication 915 and starts with provisional income. Provisional income is all your other income plus tax-exempt interest plus half your benefits. Other income covers pensions, individual retirement account (IRA) withdrawals, wages, interest and dividends. For benefits, enter box 5 of your Social Security Administration (SSA) statement, Form SSA-1099, with both spouses' benefits on a joint return, or 12 times your monthly benefit before Medicare. Tax-exempt interest from municipal bonds counts too. Adding $5,000 of it to the joint example below raises provisional income to $56,000. Taxable benefits then go from $11,950 to $16,200, or 38.6% of the benefits.\n\nThe calculator compares provisional income with a base amount and an upper amount for your filing status. The base amount is $25,000 if you are single, head of household, a qualifying surviving spouse, or married filing separately and lived apart all year. It is $32,000 for married filing jointly and $0 for married filing separately if you lived with your spouse at any time in the year. At or below the base amount, none of your benefits is taxable. Between the base amount and $34,000 ($44,000 joint), the taxable part is the smaller of half the benefits or half the income above the base. Above $34,000 ($44,000 joint), the taxable part is the smaller of 85% of the benefits or a second figure. That second figure is 85% of the income above the upper amount, plus the smaller of half the benefits or $4,500 ($6,000 joint).\n\nTake the joint couple with $42,000 of benefits and $30,000 of other income. Half the benefits is $21,000, so provisional income is $51,000. That is above the $44,000 joint upper amount, so the 85% tier applies. The income above $44,000 is $7,000. Taking 85% of that gives $5,950. The smaller of half the benefits or $6,000 is $6,000, and adding it brings the total to $11,950. That total is under the cap of 85% of benefits, or $35,700, so $11,950 is taxable.\n\nThe base and upper amounts are written into Title 26 of the United States Code, section 86, and are not indexed to inflation. Benefits rise with each cost-of-living adjustment (COLA) while those thresholds stay fixed, so a raise can push provisional income over a threshold and make more of your benefits taxable. Run your new benefit through the [2027 COLA calculator](/social-security-cola-calculator/), then enter the yearly amount here. This calculator covers federal tax only, and the [states that tax Social Security](/guides/states-that-tax-social-security/) guide covers state rules. The deduction for people 65 and older is also separate. It is worth up to $6,000 per person for tax years 2025 through 2028. It lowers taxable income but does not change how much of your benefits counts as taxable, as the [senior deduction guide](/guides/senior-deduction-social-security/) explains.\n\nThe calculator stops at the taxable amount and does not compute the tax you owe on it. If you want your total federal tax bill, this result is only the first step. The taxable part is added to your other income and taxed at your normal rates, and the [tax bracket calculator](/tax-bracket-calculator/) shows the rate on that amount. Married filing separately while living with your spouse has a $0 base amount, so benefits are taxable from the first dollar of provisional income. The calculator leaves out worksheet adjustments such as student loan interest, the foreign earned income exclusion and lump-sum back payments for earlier years. For returns with those items, the IRS worksheet in tax software gives the exact figure. For the full background, read [is Social Security taxable](/guides/is-social-security-taxable/), then enter your own figures in the Social Security taxable benefits calculator above.",
    faqs: [
      { question: "How do I figure the taxable amount of Social Security benefits?", answer: "Add half your benefits to all your other income and any tax-exempt interest to get provisional income. Above $25,000 single or $32,000 joint, up to 50% of benefits is taxable. Above $34,000 or $44,000, up to 85% is taxable. A joint couple with $42,000 of benefits and $30,000 of other income has $11,950 taxable." },
      { question: "How do I calculate my taxable Social Security benefits for 2026?", answer: "The calculator uses the method in the 2025 edition of IRS Publication 915. Its dollar thresholds come from the tax code and are not indexed to inflation. Enter your benefits from box 5 of Form SSA-1099, or 12 times your monthly benefit before Medicare, along with your other income and tax-exempt interest. The calculator returns the taxable part and the share of benefits taxed." },
      { question: "What is the formula for calculating the Social Security tax deduction?", answer: "The formula on this page finds the taxable part of your benefits, and it is separate from any deduction. Provisional income equals other income plus tax-exempt interest plus half your benefits. The tier rules then turn provisional income into a taxable amount. For the deduction for people 65 and older, read the [senior deduction guide](/guides/senior-deduction-social-security/)." },
      { question: "Where can I find the worksheet for calculating taxable Social Security benefits?", answer: "The worksheet is Worksheet 1 in [IRS Publication 915](https://www.irs.gov/publications/p915). Tax software runs the same worksheet and gives the exact figure. This calculator follows Worksheet 1 but leaves out adjustments such as student loan interest and lump-sum back payments." },
      { question: "What is the new $6000 tax break for seniors?", answer: "It is a separate deduction for people 65 and older. It is worth up to $6,000 per person for tax years 2025 through 2028. It lowers taxable income but does not change how much of your benefits counts as taxable. The [senior deduction guide](/guides/senior-deduction-social-security/) covers it in full." },
      { question: "Does tax-exempt interest count toward provisional income?", answer: "Yes. Tax-exempt interest, such as municipal bond interest, is added into provisional income. Adding $5,000 of it to the joint example raises provisional income from $51,000 to $56,000. Taxable benefits rise from $11,950 to $16,200." },
      { question: "Can more than 85% of my Social Security be taxed?", answer: "No. The most that can be taxable is 85% of your benefits. A single filer with $30,000 of benefits and $60,000 of other income has provisional income of $75,000. The calculator shows $25,500 taxable, which is the 85% maximum." },
      { question: "Will my 2027 COLA make more of my benefits taxable?", answer: "It can. The thresholds are set by law and do not rise with cost-of-living adjustments (COLAs), so a raise lifts half your benefits while the thresholds stay fixed. That can push provisional income over a threshold and make more of your benefits taxable. Run the new benefit through the [COLA calculator](/social-security-cola-calculator/), then enter it here." },
    ],
    sources: [
      { label: "IRS Publication 915: Social Security and Equivalent Railroad Retirement Benefits", url: "https://www.irs.gov/publications/p915" },
    ],
    updated: "2026-11-04",
    defaultPreset: {"status": "mfj", "benefits": 42000, "otherIncome": 30000, "taxExemptInterest": 0},
  },
  // SEP IRA & Solo 401(k) Limits calculator — tool-usage pass (2026-11-25). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-11-25-tool-usage/drafts/).
  {
    id: "sep-ira-solo-401k-contribution-calculator",
    islandId: "sep-ira-solo-401k-contribution-calculator",
    label: "SEP IRA & Solo 401(k) Limits",
    navOrder: 69,
    metaTitle: "SEP IRA Contribution Calculator: Solo 401(k) Limits",
    metaDescription:
      "Compare your maximum SEP IRA and solo 401(k) contributions. Enter your net profit to see deferrals, employer shares, and limits for 2026 and 2027.",
    targetKeyword: "sep ira contribution calculator",
    h1: "SEP IRA and Solo 401(k) Contribution Calculator",
    introText:
      "You can put roughly 20% of net earnings into a SEP IRA. A solo 401(k) allows that same 20% employer share plus an employee deferral of up to $25,500 for 2027. Both plans cap contributions at the $75,000 annual limit for 2027.\n\nIn our internal calculation, we ran the SEP IRA and solo 401(k) formulas for $100,000 of profit to see how the two accounts compare. Net earnings come to $92,935 after subtracting half of the $14,130 in self-employment tax. For an owner under 50, the SEP IRA maximum is $18,587. The solo 401(k) maximum is $44,087, which is $25,500 more than the SEP IRA.",
    howItWorks:
      "The SEP IRA contribution calculator figures net earnings before finding your contribution cap. Net earnings equal your Schedule C profit minus half of your self-employment tax. For self-employment tax, 92.35% of profit serves as the earnings base. That base faces 12.4% for Social Security and 2.9% for Medicare. There is no self-employment tax under $400 of net earnings. You can calculate your tax using our [self-employment tax calculator](/self-employment-tax/).\n\nUnder [IRS Publication 560](https://www.irs.gov/publications/p560), self-employed business owners use a reduced contribution rate. A 25% plan rate becomes 20% of net earnings. A SEP IRA allows only this employer contribution. Earnings above the annual compensation limit are ignored.\n\nOfficial limits change each tax year under [IRS Notice 2026-66](https://www.irs.gov/pub/irs-drop/n-26-66.pdf). For 2027, the elective deferral limit is $25,500. That limit was $24,500 for 2026. The section 415(c) annual limit is $75,000 for 2027. The previous annual limit was $72,000 for 2026. The annual compensation limit is $375,000 for 2027. It was $360,000 for 2026. Catch-up contributions sit outside the annual limit. The catch-up for age 50 or older is $8,500 for 2027. That catch-up was $8,000 for 2026. Between ages 60 and 63, the catch-up contribution is $11,750. The corresponding limit was $11,250 for 2026.\n\nA solo 401(k) allows the employer share plus an employee elective deferral. On $100,000 of profit, net earnings are $92,935. The SEP IRA maximum is $18,587. The solo 401(k) adds the $25,500 deferral, bringing the total to $44,087. At $20,000 of profit, self-employment tax is $2,826. Net earnings reach $18,587, which limits the SEP IRA to $3,717. The solo 401(k) allows the full $18,587 of net earnings because the deferral is limited by earnings. For a detailed breakdown of rules and filing choices, explore our [SEP-IRA vs Solo 401(k) comparison](/compare/sep-ira-vs-solo-401k/).\n\nPlan setup deadlines differ between the two retirement accounts. A SEP IRA can be established as late as the due date of your return, including extensions. A sole proprietor with no employees can adopt a section 401(k) plan after the tax year ends, if adopted by the filing deadline without extensions. Solo 401(k) employee deferrals are generally elected by the end of the tax year and can then be made by the filing deadline, including extensions. A sole proprietor with no employees who adopts a new plan after year end must make first-year deferrals before the filing deadline, without extensions, according to IRS Publication 560. The calculator assumes a sole proprietor or single-member LLC with Schedule C profit and no employees. It also assumes you share your deferral limit across any other 401(k) or 403(b) plans. Self-employment tax uses the Social Security wage base for the year you pick: $184,500 for 2026 and $192,300 for 2027, per the [Social Security Administration notice in the Federal Register](https://www.federalregister.gov/documents/2026/10/26/2026-21796/cost-of-living-increase-and-other-determinations-for-2027).\n\nFor most sole proprietors, a solo 401(k) provides much higher contribution room because the employee deferral adds to the 20% employer share. At $500,000 of profit, both accounts reach the $75,000 limit, making the SEP IRA simpler to administer. This guidance applies to self-employed individuals with no outside staff. It is not for business owners with eligible employees or workers who already max out a workplace 401(k) plan. Hiring staff, changing your deferrals at another job, or adjustments to annual IRS limits would change the optimal choice. Enter your Schedule C profit into the SEP IRA contribution calculator above to compare both maximums before opening an account.",
    faqs: [
      { question: "How much am I allowed to contribute to my SEP IRA?", answer: "You can contribute up to 20% of your net self-employment earnings. For 2027, total contributions cannot exceed $75,000. For 2026, the maximum cap is $72,000. On $100,000 of profit, an owner under 50 can contribute $18,587." },
      { question: "How is SEP IRA contribution calculated for the self-employed?", answer: "The contribution starts by subtracting half of your self-employment tax from Schedule C profit to find net earnings. You then multiply those net earnings by an effective rate of 20%. Any earnings above the annual compensation limit are excluded." },
      { question: "What is the solo 401(k) contribution limit for 2027?", answer: "The overall limit is $75,000 for 2027 under section 415(c). This total includes an employee elective deferral of up to $25,500 plus the employer share. Savers age 50 or older can add an $8,500 catch-up outside the annual limit. For ages 60 to 63, the catch-up contribution is $11,750." },
      { question: "What is the SEP IRA contribution deadline?", answer: "You can set up and fund a SEP IRA as late as the due date of your income tax return, including extensions. Contributions made by that deadline are deductible for that tax year." },
      { question: "How do SEP IRA contributions affect taxes?", answer: "Contributions are deducted from your gross income for the tax year the contribution is made for. You must make the contribution by the tax return due date, including extensions, to take the deduction." },
      { question: "Can I have a SEP IRA and a solo 401(k) at the same time?", answer: "Yes, but the limits are shared. [IRS Publication 560](https://www.irs.gov/publications/p560) says you can have more than one plan, and a SEP counts as a defined contribution plan, so your contributions to both are added together against one annual limit ($75,000 for 2027, $72,000 for 2026). The employee deferral limit is also shared across your 401(k) plans. The employer share of both plans draws on the same 20% of net earnings, so confirm the split with a tax professional." },
      { question: "Does a SEP IRA or solo 401(k) allow more at low income?", answer: "A solo 401(k) allows significantly more at low income levels because you can contribute employee deferrals up to your net earnings. On $20,000 of profit, net earnings are $18,587 after self-employment tax. A solo 401(k) permits the full $18,587 contribution. A SEP IRA is limited to 20% of net earnings, which is $3,717." },
      { question: "Can I contribute if I also have a 401(k) at my day job?", answer: "Yes, but the employee elective deferral limit is shared across all 401(k) and 403(b) plans you participate in. If you contribute $25,500 at your day job for 2027, your solo 401(k) employee deferral is $0. You can still make the employer contribution of up to 20% of net self-employment earnings in one plan, or split it across two plans within one combined limit." },
    ],
    sources: [
      { label: "IRS Publication 560: Retirement Plans for Small Business", url: "https://www.irs.gov/publications/p560" },
      { label: "IRS Notice 2026-66: 2027 cost-of-living adjustments for retirement plans", url: "https://www.irs.gov/pub/irs-drop/n-26-66.pdf" },
      { label: "IRS: 401(k) limit increases to $25,500 for 2027", url: "https://www.irs.gov/newsroom/401k-limit-increases-to-25500-for-2027-ira-limit-remains-7500" },
      { label: "IRS: 401(k) limit increases to $24,500 for 2026", url: "https://www.irs.gov/newsroom/401k-limit-increases-to-24500-for-2026-ira-limit-increases-to-7500" },
      { label: "SSA: Cost-of-Living Increase and Other Determinations for 2027 (Federal Register)", url: "https://www.federalregister.gov/documents/2026/10/26/2026-21796/cost-of-living-increase-and-other-determinations-for-2027" },
    ],
    updated: "2026-11-25",
    defaultPreset: {"netProfit": 100000, "year": 2027, "age": "under50", "otherDeferrals": 0},
  },
  // Social Security Withholding calculator — tool-usage pass (2026-11-25). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-11-25-tool-usage/drafts/).
  {
    id: "social-security-withholding-calculator",
    islandId: "social-security-withholding-calculator",
    label: "Social Security Withholding",
    navOrder: 70,
    metaTitle: "Social Security Withholding Calculator: Pick Your W-4V Rate",
    metaDescription:
      "Social Security withholding calculator. Find your 2026 Form W-4V tax rate from 7%, 10%, 12% or 22% to cover your estimated federal tax on benefits.",
    targetKeyword: "social security withholding calculator",
    h1: "Social Security Withholding Calculator",
    introText:
      "To withhold federal tax from your Social Security benefit, estimate your tax on the payments and choose the Form W-4V rate that covers it without falling short. Internal Revenue Service (IRS) [Form W-4V](https://www.irs.gov/pub/irs-pdf/fw4v.pdf) allows only 7%, 10%, 12%, or 22% of each monthly payment, with no other percentage or dollar amount permitted. You submit the form directly to the Social Security Administration (SSA), not the IRS, and the choice stays in effect until you change or stop it.\n\nIn our internal calculation, we ran a single retiree age 65 or older with a $2,400 monthly benefit ($28,800 a year) and $30,000 of other income to see which W-4V rate covers the tax. Provisional income equals $44,400, which makes $13,340 of the benefits taxable under IRS rules. After a standard deduction of $18,150, the estimated federal tax is $2,775. Withholding 7% takes $2,016 yearly, falling short by $759. Withholding 10% takes $2,880, covering the bill with a $105 buffer, making 10% the closest match. The senior deduction of up to $6,000 would lower that tax to about $2,055, and 10% would still be the closest rate that does not fall short.",
    howItWorks:
      "Form W-4V manages voluntary federal income tax withholding from Social Security payments. Under the [Form W-4V instructions](https://www.irs.gov/pub/irs-pdf/fw4v.pdf), you can only select 7%, 10%, 12%, or 22% of each payment, but no other percentage or amount. The signed form must be given directly to the payer, so you deliver it to Social Security rather than sending it to the IRS. You can also handle requests through the [SSA online withholding request](https://www.ssa.gov/manage-benefits/request-withhold-taxes) page or by calling 1-800-772-1213. The choice remains in place until you change the rate or stop it by filing a new form with line 7 checked. First figure [how much of your Social Security is taxable](/social-security-taxable-benefits-calculator/) to gauge your exposure.\n\nThe calculator models federal tax using rules from [IRS Publication 915](https://www.irs.gov/publications/p915) Worksheet 1. It adds other taxable income to half your benefits to determine provisional income. If provisional income tops $25,000 for single filers or $32,000 for married couples filing jointly, up to 50% becomes taxable. Above $34,000 single or $44,000 joint, up to 85% is taxable. Married people filing separately who lived with a spouse have a $0 base amount. The tool then applies the standard deduction and tax brackets from [IRS Revenue Procedure 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf). Calculations use 2026 tax rules, omitting state taxes, credits, and the senior deduction for 2025 through 2028.\n\nComparing withholding rates across different income levels reveals whether a standard percentage fits your liability. A married couple filing jointly, both 65 or older, with a $3,800 monthly benefit and $50,000 of other income owes an estimated $4,902 in tax. At 10%, withholding takes $4,560, leaving them short by $342. Choosing 12% withholds $5,472, which covers the bill with $570 over. This example leaves out the senior deduction of up to $6,000 per person for 2025 through 2028, which phases out above $75,000 of modified adjusted gross income ($150,000 on a joint return) according to the [IRS](https://www.irs.gov/newsroom/working-families-tax-cuts-tax-deductions-for-working-americans-and-seniors). Taking $12,000 of senior deductions would cut this couple's estimated tax to about $3,462, and 10% would then cover it with $1,098 over, so a lower rate may fit you. If your monthly benefit rises after an inflation bump, check the [2027 Social Security COLA calculator](/social-security-cola-calculator/) to update your annual planning numbers.\n\nSome benefit situations require alternative approaches instead of Form W-4V. A single beneficiary receiving a $1,500 monthly benefit with zero other income owes $0 in estimated tax, so no withholding request is needed. In contrast, a single filer with a $3,000 monthly benefit and $200,000 of other income owes an estimated $44,440. Even the highest 22% rate withholds just $7,920, leaving a $36,520 gap. If you have other income not subject to withholding, consider making estimated tax payments using Form 1040-ES.\n\nPick the lowest Form W-4V rate whose yearly total covers your estimated tax bill. It is not built for filers seeking state tax guidance, final return precision, or those with unusual income sources. Higher outside earnings, changes to 2027 brackets, taking the senior deduction, or adjusting the active months will change the required withholding rate. Enter your monthly benefit and other taxable income in the social security withholding calculator above, find your rate, and submit Form W-4V to Social Security.",
    faqs: [
      { question: "How is Social Security withholding calculated?", answer: "The calculator first determines your taxable benefits using IRS Publication 915 rules. It combines taxable benefits with other income, subtracts the standard deduction, and calculates ordinary income tax using 2026 brackets. It then compares the 7%, 10%, 12%, and 22% rates against that tax to identify the closest match." },
      { question: "How do I submit Form W-4V to Social Security?", answer: "Give your completed, signed Form W-4V directly to the Social Security Administration, not the IRS. You can submit requests through the [SSA online withholding request](https://www.ssa.gov/manage-benefits/request-withhold-taxes) page or submit Form W-4V to the Social Security Administration. You can also call the Social Security Administration at 1-800-772-1213." },
      { question: "Can I complete Form W-4V online for Social Security?", answer: "The IRS Form W-4V instructions state that beneficiaries can request withholding changes online with Social Security. You can manage your request directly at the [SSA online withholding request](https://www.ssa.gov/manage-benefits/request-withhold-taxes) page. The choice stays active until you formally submit a change." },
      { question: "Can I choose another percentage than 7%, 10%, 12% or 22%?", answer: "No, IRS rules prohibit custom amounts or alternate percentages on Form W-4V. You must select exactly 7%, 10%, 12%, or 22% of each payment, but no other percentage or amount." },
      { question: "How do I stop withholding from my Social Security benefits?", answer: "To stop withholding, complete a new Form W-4V and check the box on line 7. Sign the form and give it to the Social Security Administration." },
      { question: "Does withholding count as tax paid, or do I still owe at filing?", answer: "Federal withholding from your benefits counts directly toward your total tax payments for the calendar year. When you file your annual return, your total tax liability is matched against all withholding. Any difference is either refunded to you or settled as an additional balance owed." },
      { question: "Is my Social Security taxed if I have no other income?", answer: "Benefits are not taxed when provisional income remains below the federal base threshold. For example, a single filer age 65 or older receiving $1,500 monthly with no other income has $0 in estimated tax. In this situation, none of the benefits are taxable and no Form W-4V request is needed." },
      { question: "Do I need estimated tax payments instead of Form W-4V?", answer: "Form W-4V instructions note that filers with other income not subject to withholding should consider making estimated tax payments using Form 1040-ES." },
    ],
    sources: [
      { label: "IRS Form W-4V: Voluntary Withholding Request", url: "https://www.irs.gov/pub/irs-pdf/fw4v.pdf" },
      { label: "SSA: Request to withhold taxes from your benefits", url: "https://www.ssa.gov/manage-benefits/request-withhold-taxes" },
      { label: "IRS Publication 915: Social Security and Equivalent Railroad Retirement Benefits", url: "https://www.irs.gov/publications/p915" },
      { label: "IRS Revenue Procedure 2025-32", url: "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf" },
      { label: "IRS: Tax deductions for working Americans and seniors", url: "https://www.irs.gov/newsroom/working-families-tax-cuts-tax-deductions-for-working-americans-and-seniors" },
    ],
    updated: "2026-11-25",
    defaultPreset: {"status": "single", "monthlyBenefit": 2400, "months": 12, "otherIncome": 30000, "filers65": 1, "alreadyPaid": 0},
  },
  // Capital Loss Carryover calculator — tool-usage pass (2026-11-25). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-11-25-tool-usage/drafts/).
  {
    id: "capital-loss-carryover-calculator",
    islandId: "capital-loss-carryover-calculator",
    label: "Capital Loss Carryover",
    navOrder: 71,
    metaTitle: "Capital Loss Carryover Calculator: Years to Use a Loss",
    metaDescription:
      "Calculate your capital loss carryover and yearly deduction. See how much offsets income, what carries forward, and how many years it will last.",
    targetKeyword: "capital loss carryover calculator",
    h1: "Capital Loss Carryover Calculator",
    introText:
      "You can deduct up to $3,000 of net capital losses against other income each year, or $1,500 if you are married filing separately. Capital losses first offset capital gains dollar for dollar, and any remaining net loss carries forward to future tax years with no expiration. The capital loss carryover calculator figures your deduction for this year, splits the remaining balance into short-term and long-term amounts, and displays your complete schedule.\n\nIn our internal calculation, we ran the IRS carryover worksheet rules year by year for a single filer with a $30,000 short-term loss and a $20,000 long-term loss. With no capital gains, this $50,000 net loss provides a $3,000 deduction against other income this year. The remaining $47,000 carries forward, split into $27,000 of short-term loss and $20,000 of long-term loss. The deductions run $3,000 a year for 16 tax years in total. A final deduction of $2,000 in the 17th tax year finishes the entire $50,000 loss.",
    howItWorks:
      "The calculator begins by netting your capital transactions according to [IRS Topic no. 409](https://www.irs.gov/taxtopics/tc409). You enter short-term gains and losses alongside long-term gains and losses as positive dollar amounts. The tool also incorporates short-term and long-term carryovers from earlier tax years. Short-term losses first reduce short-term gains, while long-term losses first reduce long-term gains. If a net loss remains in one category, it reduces any net gain in the other category.\n\nWhen your total capital losses exceed total capital gains, the allowable deduction against other income is the lesser of your total net loss or $3,000. For married individuals filing separately, the annual statutory limit is $1,500. Any remaining net loss carries forward to the next year as if you incurred it then, continuing indefinitely until completely used up. This connects to [how tax loss harvesting works](/guides/tax-loss-harvesting/).\n\nCarried-over losses preserve their original character as either short-term or long-term. Under [IRS Publication 550](https://www.irs.gov/publications/p550), you must use short-term capital losses first to absorb the deduction against ordinary income. Consider a single filer with a $30,000 short-term loss and a $20,000 long-term loss. The short-term carryover absorbs $3,000 each year and is gone in year 10. The $20,000 long-term carryover then shrinks through year 16. A final $2,000 deduction in the 17th tax year exhausts the total $50,000 loss.\n\nFiling status changes how loss carryovers apply. If you file married filing separately, your maximum annual deduction is $1,500. On that same $50,000 loss, a separate filer deducts $1,500 each year across 34 tax years. The final deduction in that schedule is $500, and the first-year carryover is $48,500. A joint return carryover belongs only to the spouse who had the loss if the couple later files separately. Spouses who previously filed separately combine their separate carryovers when filing jointly. The calculation follows Worksheet 4-1 (Capital Loss Carryover Worksheet), which figures carryovers after accounting for the current year allowable deduction.\n\nFuture capital gains accelerate how fast carryovers are absorbed. Assume you have a $50,000 loss and realize a $10,000 net long-term gain in each later year. The loss provides $3,000 annual deductions for 4 tax years, totaling $12,000 deducted. In the 5th tax year, the carryover is used up, leaving a $2,000 net gain. With $100,000 of net long-term gain in each later year, the carryover is absorbed in year 2 with no further deduction. The tool assumes your taxable income is high enough to absorb the deduction every year. It does not model the alternative minimum tax or state tax rules.\n\nA net capital loss never disappears: it offsets capital gains dollar for dollar, reduces up to $3,000 of other income each year, and carries forward indefinitely until fully absorbed. This schedule applies to individual investors with allowable net losses, but it is not for someone whose loss was disallowed under the [wash sale rule](/guides/wash-sale-rule-explained/) or who needs state tax results. What would change this outcome is realizing future gains, having taxable income too low to absorb the deduction, or incurring wash sales. Enter your current year gains, losses, and prior carryover amounts into the capital loss carryover calculator above to see your full schedule.",
    faqs: [
      { question: "How do I find out if I have a capital loss carryover?", answer: "Look at your prior year tax return on Schedule D or the Capital Loss Carryover Worksheet in [IRS Publication 550](https://www.irs.gov/publications/p550). Worksheet 4-1 calculates your exact unused short-term and long-term loss carryovers. If you filed a joint return previously but now file separately, you may only claim the loss you personally incurred." },
      { question: "What are the rules for carry forward of losses?", answer: "Capital losses first offset capital gains dollar for dollar. If your losses exceed gains, you can deduct up to $3,000 of net loss against other income, or $1,500 if married filing separately. Any unused net loss carries forward to future tax years until completely used up, retaining its short-term or long-term character." },
      { question: "How is capital loss carryover calculated?", answer: "You figure your carryover using Worksheet 4-1 after reducing your net loss by the allowable current-year deduction. Short-term losses offset short-term gains, and long-term losses offset long-term gains, before net balances cross over. The remaining unused loss carries to the next tax year as if incurred in that year." },
      { question: "How much capital loss carryover can I use each year?", answer: "You can use your carryover to offset capital gains, plus up to $3,000 of other income per year. If you are married filing separately, the limit against other income is $1,500 per year. Any loss beyond those limits carries forward to the following year." },
      { question: "Which capital loss carryover is used first?", answer: "You must use short-term capital loss carryovers first against ordinary income, even if you incurred them after a long-term loss. When offsetting capital gains, a long-term carryover reduces that year's long-term gains before its short-term gains." },
      { question: "Does a capital loss carryover expire?", answer: "No, a capital loss carryover never expires under federal tax law. An unused net capital loss carries over to the next tax year and continues indefinitely until completely absorbed. For example, a $50,000 net loss with no gains takes 17 tax years to deduct fully for a single filer." },
      { question: "What happens to a capital loss carryover at death?", answer: "A capital loss carryover ends with the deceased taxpayer. A decedent's capital loss can be deducted only on their final individual return. The estate cannot carry it over." },
      { question: "How does a wash sale affect my capital loss carryover?", answer: "A loss disallowed under the [wash sale rule](/guides/wash-sale-rule-explained/) cannot be deducted and is not part of the loss this calculator counts." },
      { question: "Is this capital loss carryover calculator free to use without signing up?", answer: "Yes. The Modern Wallet Capital Loss Carryover Calculator is 100% free with no login or email required. Enter your short-term and long-term gains, losses, prior carryovers, and filing status above to instantly get your IRS Schedule D / Publication 550 Worksheet 4-1 year-by-year deduction and carryover schedule." },
    ],
    sources: [
      { label: "IRS Topic no. 409: Capital gains and losses", url: "https://www.irs.gov/taxtopics/tc409" },
      { label: "IRS Publication 550: Investment Income and Expenses", url: "https://www.irs.gov/publications/p550" },
    ],
    updated: "2026-11-25",
    defaultPreset: {"status": "single", "stGains": 0, "stLosses": 30000, "ltGains": 0, "ltLosses": 20000, "priorSt": 0, "priorLt": 0, "futureGain": 0},
  },
  // Charitable donation tax deduction calculator — GA4 top-pages pass (2026-10-26). Prose generated via
  // scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-10-26-ga4/drafts/); engine in src/lib/charitable-deduction.ts.
  {
    id: "charitable-donation-tax-deduction-calculator",
    islandId: "charitable-donation-tax-deduction-calculator",
    label: "Charitable Donation Deduction",
    navOrder: 64,
    metaTitle: "Charitable Donation Tax Deduction Calculator 2026",
    metaDescription:
      "Charitable donation tax deduction calculator for 2026. See if your gifts beat the standard deduction, model bunching, and find your federal tax savings.",
    targetKeyword: "charitable donation tax deduction calculator",
    h1: "Charitable Donation Tax Deduction Calculator",
    introText:
      "Charitable donations lower your 2026 taxes only if your itemized deductions exceed the standard deduction, or through the non-itemizer cash allowance. Most households take the standard deduction, which is $16,100 for single filers and $32,200 for married couples filing jointly under [IRS 2026 inflation adjustments](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill). Non-itemizers can deduct cash gifts up to $1,000, or $2,000 on a joint return. Itemizers face a floor of 0.5% of adjusted gross income (AGI). The charitable donation tax deduction calculator below compares both routes, shows what your giving adds, and tests two-year bunching.\n\nFor example, take a married couple filing jointly with $150,000 AGI who give $12,000 in cash and have $20,000 of other itemized deductions. Their deductible giving after the $750 floor is $11,250, bringing their itemized total to $31,250. The standard deduction plus the $2,000 cash allowance gives them $34,200, so the standard route wins. Giving adds $2,000 of deductions, which saves $440 at a 22% marginal tax rate.",
    howItWorks:
      "The calculator compares two paths to see which yields larger deductions: itemizing or claiming the standard deduction. Under Public Law 119-21, itemizers can deduct cash gifts only above a floor of 0.5% of AGI. For a household with $150,000 of AGI, that floor is $750. A $500 gift falls below that threshold, so itemizing deducts nothing from it. If you do not itemize, the law provides a cash deduction of up to $1,000 for single filers or $2,000 for married couples filing jointly. The tool takes the larger of the two overall deduction totals and subtracts what you would receive without giving. You can review the general trade-offs in our [standard vs itemized deduction guide](/compare/standard-vs-itemized-deduction/).\n\nCash gifts to churches and other public charities are generally capped at 60% of AGI under [IRS Publication 526](https://www.irs.gov/publications/p526). For an income of $150,000, that annual ceiling is $90,000. In our internal modeling, we ran the calculator's own formula on several scenarios to see when donations change the tax bill. For a married couple with $150,000 AGI and no other deductions, giving $1,500 in cash adds $1,500 through the non-itemizer allowance, saving $330 at a 22% rate. When the same couple gives $500, the cash allowance deducts the full $500, which saves $110 at that 22% rate. For a single filer with $20,000 AGI, $20,000 of other deductions, and a $15,000 cash gift, the 60% limit caps deductible giving at $12,000. Subtracting the $100 floor leaves $11,900 deductible.\n\nThe tool also runs a two-year bunching test to compare steady giving against concentrating two years of gifts into one tax year. In our internal modeling, the married couple giving $12,000 each year receives $68,400 in total deductions over two years. If they instead bunch $24,000 into year one and give nothing in year two, they itemize $43,250 in year one and claim the $32,200 standard deduction in year two. That creates $75,450 in total deductions, adding $7,050 in deductions and saving about $1,551 at a 22% rate. For a single filer with $90,000 AGI, $18,000 of other deductions, and a $6,000 gift, bunching adds $450 in deductions, saving about $108 at a 24% rate. However, bunching can lose deductions when the concentrated gift exceeds the 60% limit, because the excess is not deductible that year. For the single filer with $20,000 AGI, bunching $30,000 into one year is capped at $12,000, leaving them with $51,900 in total deductions compared to $63,800 when giving evenly.\n\nThis tool models cash gifts to a church or public charity and covers federal income tax only. It leaves out non-cash property, appreciated stock, carryovers, the extra standard deduction for age 65 or older, and the [senior deduction](/guides/senior-deduction-social-security/). Gifts to donor-advised funds do not qualify for the non-itemizer cash allowance, as detailed in our [donor-advised funds explainer](/guides/donor-advised-funds-explained/). The calculator applies the 60% cap before subtracting the 0.5% floor, though the IRS has not published a final worksheet confirming that ordering for 2026. If you need to check your marginal bracket, use our [tax bracket calculator](/tax-bracket-calculator/).\n\nBased on our internal modeling and the IRS 2026 figures above, giving adds only the $1,000 or $2,000 cash allowance for most households under the 2026 standard deductions, unless your other deductions already approach the standard threshold. Giving evenly remains the safe baseline, while bunching helps when two years of gifts lift your itemized deductions above the standard deduction without exceeding 60% of your AGI. A bunched gift that exceeds 60% of AGI loses its deduction on the excess amount, and households far below the standard deduction gain nothing from the strategy. If you give cash to a qualified congregation, our guide on [church donation deductions](/guides/are-church-donations-tax-deductible/) outlines the rules before you enter your figures above.",
    faqs: [
      { question: "Will my charitable donations lower my taxes in 2026?", answer: "Donations lower your tax bill if you itemize or claim the non-itemizer cash allowance. Non-itemizers can deduct cash gifts up to $1,000, or $2,000 for married couples filing jointly. Itemizers deduct gifts exceeding 0.5% of AGI if their total itemized deductions surpass the standard deduction." },
      { question: "How much of my church donations can I deduct?", answer: "Churches are qualified public charities under federal tax rules. If you itemize, you can deduct cash gifts up to 60% of your AGI, minus the 0.5% floor. If you take the standard deduction, your cash deduction is capped at $1,000, or $2,000 on a joint return." },
      { question: "Can I deduct donations if I take the standard deduction?", answer: "Yes, under Public Law 119-21. Non-itemizers can claim a cash deduction of up to $1,000 for single filers or $2,000 for married couples filing jointly. This deduction is claimed in addition to your standard deduction amount." },
      { question: "What is the 0.5% of AGI floor on charitable deductions?", answer: "Starting in 2026, itemizers can deduct only the portion of charitable giving that exceeds 0.5% of their AGI. For an AGI of $150,000, the floor is $750. Donations up to that $750 threshold provide no itemized deduction." },
      { question: "What is the 60% of AGI limit on cash gifts?", answer: "IRS Publication 526 limits deductions for cash gifts to public charities to 60% of your AGI. For someone earning $150,000, deductible cash giving cannot exceed $90,000 in that tax year. Any contributions beyond that ceiling are not deductible in that year." },
      { question: "Does bunching donations save tax?", answer: "Bunching combines two years of giving into one calendar year so that itemized deductions clear the standard deduction. In our modeled scenario, a married couple with $150,000 AGI and $20,000 of other itemized deductions who give $24,000 in year one and nothing in year two, instead of $12,000 each year, add $7,050 of deductions, about $1,551 of tax at 22%. It does not help small givers or a gift above 60% of AGI, where the excess loses its deduction." },
      { question: "Do donor-advised fund gifts count for the non-itemizer deduction?", answer: "Gifts to donor-advised funds do not qualify for the non-itemizer cash deduction. For more details, read our [donor-advised funds explainer](/guides/donor-advised-funds-explained/)." },
      { question: "What proof do I need for a donation of $250 or more?", answer: "Under [IRS Publication 1771](https://www.irs.gov/pub/irs-pdf/p1771.pdf), you must obtain a written acknowledgment from the charity for any contribution of $250 or more." },
    ],
    sources: [
      { label: "IRS Publication 526: Charitable Contributions", url: "https://www.irs.gov/publications/p526" },
      { label: "IRS Publication 1771: Charitable Contributions Substantiation and Disclosure Requirements", url: "https://www.irs.gov/pub/irs-pdf/p1771.pdf" },
      { label: "IRS: 2026 tax inflation adjustments including amendments from the One Big Beautiful Bill", url: "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill" },
    ],
    updated: "2026-10-26",
    defaultPreset: {"status": "mfj", "agi": 150000, "cashGifts": 12000, "otherItemized": 20000, "marginalRatePct": 22},
  },
  // Car loan interest deduction calculator — x-trends pass (2026-10-27). Prose generated via scripts/lib/content_gen.py
  // (meta beside the draft in reports/mindmap-pass/2026-10-27-xtrends/drafts/); engine in src/lib/car-loan-deduction.ts.
  {
      "id": "car-loan-interest-deduction-calculator",
      "islandId": "car-loan-interest-deduction-calculator",
      "label": "Car Loan Interest Deduction",
      "navOrder": 65,
      "metaTitle": "Car Loan Interest Deduction Calculator 2026",
      "metaDescription": "Car loan interest deduction calculator. Enter your loan interest and MAGI to see your deduction, phase-out reduction, and federal tax savings.",
      "targetKeyword": "car loan interest deduction calculator",
      "h1": "Car Loan Interest Deduction Calculator",
      "introText": "You can deduct up to $10,000 of car loan interest each year if your income qualifies. The deduction phases out above $100,000 of modified adjusted gross income (MAGI), or $200,000 for married couples filing jointly. Every $1,000, or part of $1,000, of MAGI above those limits cuts the deduction by $200. The car loan interest deduction calculator below shows your allowed deduction, your phase-out reduction, and your federal tax savings.\n\nFor example, take a single filer with $95,000 of MAGI who pays $4,200 in interest on an eligible vehicle loan. Because income is under the $100,000 threshold, no phase-out applies. They deduct the full $4,200, which saves about $924 in federal tax at a 22% marginal rate. At $120,001 of MAGI, that same interest yields no deduction.",
      "howItWorks": "Under Internal Revenue Service (IRS) Publication 6126, you can deduct loan interest paid on an eligible vehicle bought from 2025 through 2028. The deduction is available to both itemizing and non-itemizing taxpayers, which you can compare in our [standard vs itemized deduction guide](/compare/standard-vs-itemized-deduction/). To qualify, the vehicle must be new, for personal use, and purchased after December 31, 2024. It must have a gross vehicle weight rating of less than 14,000 pounds and have undergone final assembly in the United States. Eligible types include cars, minivans, vans, sport utility vehicles, pickup trucks, and motorcycles. You must report the vehicle identification number (VIN) on your tax return. This deduction is not for used vehicles, vehicles assembled outside the United States, or interest you already deduct on Schedule C, E, or F, which is not counted.\n\nThe calculator follows the arithmetic on Part IV of Schedule 1-A (Form 1040). It takes the smaller of your interest paid or the $10,000 annual cap. For single filers, the phase-out starts by subtracting $100,000 from your MAGI. If that difference is greater than zero, the result is divided by $1,000 and rounded up to the next whole number. Multiplying that step count by $200 gives your deduction cut. In our internal modeling, we re-implemented the Schedule 1-A arithmetic in two separate programs and ran the scenarios below through both to see how income and the size of the loan interest change the deduction. The two programs agreed on every scenario, and you can enter the same inputs in the calculator above. For a single filer with $4,200 of interest, an income of $100,000 yields the full $4,200 deduction. At $105,000 of MAGI, the deduction drops to $3,200. At $110,000, it falls to $2,200. The deduction reaches $200 at an income of $120,000. It drops to $0 once MAGI hits $120,001.\n\nBecause the phase-out subtracts a flat $200 per step, a smaller interest total phases out at a lower income than a larger one. For a single filer with $12,000 of interest, line 24 caps the eligible interest at $10,000. That filer receives a $10,000 deduction at $100,000 of MAGI. Earning $100,001 triggers a full step and reduces the deduction to $9,800. The deduction falls to $5,000 at $125,000 of MAGI. It drops to $200 at $149,000 of MAGI. It reaches $0 at $149,001. The $2,000 above the cap never qualifies for a deduction. For married couples filing jointly with that same $12,000 interest, the threshold begins at $200,000. Their deduction drops to $200 at $249,000 of MAGI. It reaches $0 at $249,001 of MAGI.\n\nThe calculator estimates your interest or lets you enter the exact amount from your year-end lender statement. For example, consider a $45,000 loan balance at a 9% annual percentage rate (APR) with 72 months remaining. The first 12 payments account for about $3,809.58 in interest. You can explore financing terms using our [auto loan interest calculator](/auto-loan/interest-calculator/). Note that our tool assumes your vehicle and loan meet all legal qualifications. It does not figure state tax adjustments or include interest already claimed on Schedule C, E, or F. Check your marginal tax rate with our [tax bracket calculator](/tax-bracket-calculator/) to see what your deduction saves.\n\nFor filers at or below $100,000 of MAGI, or $200,000 for joint returns, the deduction equals your eligible interest up to $10,000. Within the phase-out range, each additional $1,000 of MAGI eliminates $200 of deduction. At a 22% marginal tax rate, that lost deduction increases your tax bill by $44. If your vehicle was assembled abroad or your MAGI is at or above the zero point for your interest, your deduction is $0 regardless of loan interest. This calculator provides educational estimates rather than formal tax advice, and a preparer settles the individual case. Before buying your next vehicle, review common [car loan mistakes](/guides/car-loan-mistakes/) to make sure your financing aligns with your budget.",
      "faqs": [
          {
              "question": "How much car loan interest can I deduct?",
              "answer": "You can deduct up to $10,000 of interest each year on a qualifying vehicle loan. The deduction is capped at your actual interest paid or $10,000, whichever is less. Phase-out rules apply if your modified adjusted gross income (MAGI) exceeds $100,000, or $200,000 on a joint return. Each $1,000, or part of $1,000, of excess income reduces your deduction by $200."
          },
          {
              "question": "What is the income limit for the car loan interest deduction?",
              "answer": "The phase-out begins at $100,000 of MAGI for single filers and $200,000 for married couples filing jointly. Because each step removes $200 of deduction, the point where the benefit reaches $0 depends on your interest amount. For a single filer with $10,000 of interest, the deduction falls to $0 at $149,001 of MAGI (joint filers: $249,001). For a $4,200 interest total, the deduction falls to $0 at $120,001."
          },
          {
              "question": "Does my car qualify for the car loan interest deduction?",
              "answer": "Your vehicle qualifies if it is a new vehicle purchased after December 31, 2024, for personal use. It must have undergone final assembly in the United States and have a gross vehicle weight rating under 14,000 pounds. Qualifying types include passenger cars, minivans, vans, SUVs, pickup trucks, and motorcycles. You can check U.S. assembly by inspecting the dealer label or checking the VIN."
          },
          {
              "question": "Do I need to itemize to deduct car loan interest?",
              "answer": "No, you do not need to itemize deductions. Under IRS Publication 6126, the car loan interest deduction is available to both itemizing and non-itemizing taxpayers. You can claim it whether you take the standard deduction or itemize your return."
          },
          {
              "question": "Can I deduct interest on a used car?",
              "answer": "No, you cannot deduct loan interest on a used car. IRS Publication 6126 requires the vehicle to be new at the time of purchase. Because of this requirement, used vehicles do not qualify for the deduction."
          },
          {
              "question": "How do I claim the car loan interest deduction?",
              "answer": "You claim the deduction on Part IV of Schedule 1-A (Form 1040). You must list the vehicle identification number (VIN) and interest for each loan. The form applies the $10,000 cap and reduces the total if your income exceeds the phase-out limit."
          },
          {
              "question": "Which tax years does the car loan interest deduction cover?",
              "answer": "The deduction is available for tax years 2025 through 2028 under IRS Publication 6126. To qualify, the new personal vehicle must have been purchased after December 31, 2024."
          },
          {
              "question": "What if I refinance my car loan?",
              "answer": "Interest paid on a refinanced car loan is generally eligible for the deduction. Under IRS Publication 6126, interest paid on the refinanced amount generally qualifies."
          }
      ],
      "sources": [
          {
              "label": "IRS Publication 6126: Purchased a New Vehicle?",
              "url": "https://www.irs.gov/pub/irs-pdf/p6126.pdf"
          },
          {
              "label": "IRS Schedule 1-A (Form 1040), Part IV: No Tax on Car Loan Interest",
              "url": "https://www.irs.gov/pub/irs-pdf/f1040s1a.pdf"
          }
      ],
      "updated": "2026-10-27",
      "defaultPreset": {
          "status": "single",
          "magi": 95000,
          "interestPaid": 4200,
          "marginalRatePct": 22
      }
  },
  // Rent vs buy calculator - Autocomplete pass (2026-10-28). Prose generated via scripts/lib/content_gen.py (meta beside the draft in
  // reports/mindmap-pass/2026-10-28-autocomplete/drafts/); engine in src/lib/rent-vs-buy.ts; evidence in evidence/rent-vs-buy-calculator/.
  {
    "id": "rent-vs-buy-calculator",
    "islandId": "rent-vs-buy-calculator",
    "label": "Rent vs Buy",
    "navOrder": 66,
    "metaTitle": "Rent vs Buy Calculator with Break-Even Year and Net Worth",
    "metaDescription": "Rent vs buy calculator. Compare buying a home with renting and investing the same cash to see your net worth, break-even year, and monthly costs.",
    "targetKeyword": "rent vs buy calculator",
    "h1": "Rent vs Buy Calculator",
    "introText": "Buy only if you will stay in the home past the break-even year. That year depends on your mortgage rate, your rent, how fast the home gains value and what your invested cash earns. The defaults are a $400,000 home, $2,200 monthly rent and a 7.32% mortgage rate. With those inputs, the modeled break-even is year 21, and a 5% rate moves it to year 5. The rent vs buy calculator below compares your net worth if you buy with your net worth if you rent and invest the same cash. It also shows the year buying pulls ahead.\n\nIn our internal modeling, we took a buyer who puts 20% down on the default $400,000 home and pays 3% in closing costs. That is $92,000 of cash on day one and a $320,000 loan. At 7.32% over 30 years, the principal and interest payment is $2,198.18 a month. Adding property tax, insurance and maintenance brings the first-month cost of owning to $3,032. A similar rental costs $2,215 a month with renter's insurance. The renter invests the $92,000 and the $817 monthly difference at a 6% return. Seven years in, buying leaves $169,338 and renting and investing leaves $210,495, so renting leads by $41,156.",
    "howItWorks": "The calculator tracks two paths, buying and renting, month by month. Buying costs the down payment and closing costs on day one. Each month after that, the buyer pays the mortgage payment plus property tax, insurance and maintenance, each figured as a percent of the home's current value. HOA dues are added, and so is mortgage insurance at 0.5% of the original loan a year. Mortgage insurance applies only while the down payment is under 20% and the loan is above 80% of the price. Renting costs the rent, which grows each year, plus renter's insurance. The renter keeps the down payment and closing costs and invests them on day one. Each month, whichever path costs less invests the difference. At every year-end, buying net worth is the home value after selling costs, minus the loan balance, plus the buyer's own investments. Renting net worth is the renter's investments. The break-even year is the first year-end at which buying net worth is at least renting net worth. In our internal modeling, we compared buying with renting and investing the same cash over 1 to 30 years. We then changed one assumption at a time to see which ones move the break-even year. We wrote the model twice, once in Python and once in the calculator's TypeScript code, and the two versions agreed on every scenario below. You can enter the same numbers in the calculator above to check them.\n\nAt the defaults, owning costs more than renting in the first month. The price-to-rent ratio, which is the price divided by 12 months of rent, is 15.2. Buying trails renting by $39,311 after 3 years. After 5 years, the gap is $40,669. After 7 years, it reaches $41,156. The gap then starts to close and is $39,815 after 10 years. After 15 years, buying is worth $346,033 and renting is worth $375,959. Renting is still ahead by $29,926 at that point. Buying first catches up in year 21, which is the break-even year at the defaults.\n\nChanging one input at a time shows which assumptions move the break-even year. At a 6% rate, the payment falls to $1,918.56 and the break-even comes in year 8. Renting is still ahead by $5,977 after 7 years. At 5%, the payment is $1,717.83 and the break-even is year 5. Buying is then ahead by $20,214 after 7 years. At 4%, the payment is $1,527.73 and the break-even is year 4. Buying leads by $45,917 after 7 years. Higher rent also helps buying. At $2,600 rent, a price-to-rent ratio of 12.8, the break-even is year 7. At $2,800 rent, a ratio of 11.9, it is year 5. Home price growth of 5% a year moves the break-even to year 5. At 1% growth, buying never catches up within 30 years. The investment return works in the other direction, because the renter invests the $817 monthly difference. At a 3% return, the break-even is year 9. At 9%, buying never catches up within 30 years. A smaller down payment pushes the break-even out. With 10% down, or $40,000, the cash to buy drops to $52,000. The principal and interest payment is $2,472.95, mortgage insurance is added on top, and the break-even moves to year 30. You can size your own down payment with our [down payment calculator](/mortgage/down-payment-calculator/), and see how a monthly investment grows with our [compound interest calculator](/investing/compound-interest-calculator/).\n\nThese results come from a model. They are not measurements, and they are not a forecast of home prices, rents or returns. The default mortgage rate comes from the [Freddie Mac Primary Mortgage Market Survey](https://www.freddiemac.com/pmms). It is the 30-year fixed-rate average for the week of October 22, 2026. That average was 7.32%, down from 7.40% the week before. The other defaults are planning assumptions, and you should replace them with local figures. Property tax is set at 1.0%, insurance at 0.5% and maintenance at 1.0% of the home's value a year. Closing costs are 3%, selling costs are 6%, and home prices and rent each grow 3% a year. The investment return is 6%, and renter's insurance is $15 a month. Property tax and insurance vary a lot by state, so enter your own tax rate and insurance quote. For rent, use what a similar home rents for near you, and our guide on [how much to spend on rent](/guides/how-much-should-i-spend-on-rent/) can help you set that budget. The model leaves out the income-tax effects of owning. Mortgage interest and property tax deductions help only filers who itemize, so find your bracket with our [tax bracket calculator](/tax-bracket-calculator/) before you count on them. Moving costs and special assessments are not modeled either. To set a home price you can carry, run our [mortgage affordability calculator](/mortgage/affordability-calculator/) first.\n\nBased on our internal modeling, buy only if you expect to stay past the break-even year. At the defaults, the break-even is year 21, so a seven-year stay favors renting and investing the difference. A lower mortgage rate, higher rent or faster home price growth moves the break-even earlier. The result swings back toward renting if home prices stall or your invested cash earns more than assumed. If you expect to move within a few years, the defaults favor renting for any stay shorter than the break-even year, so keep renting and invest the cash. If you want to buy for space, stability or control of the property, the model does not price those reasons. This calculator is informational and is not financial advice. Enter your own price, rent and local tax rate in the rent vs buy calculator above, then read our [renting vs buying guide](/compare/renting-vs-buying/) for more on the decision.",
    "faqs": [
      {
        "question": "Is it better to rent or buy a house?",
        "answer": "It is better to buy only if you stay past the break-even year. At this calculator's defaults, that is year 21. For a 7-year stay, renting and investing comes out ahead by $41,156. Enter your own numbers above to find your break-even year."
      },
      {
        "question": "How long do you have to stay in a home for buying to beat renting?",
        "answer": "You need to stay past the break-even year, which this calculator finds for your inputs. At the defaults, it is year 21. A 5% mortgage rate or $2,800 rent moves it to year 5. At 1% home price growth, buying never catches up within 30 years."
      },
      {
        "question": "How does opportunity cost change the rent vs buy decision?",
        "answer": "Opportunity cost is the return your down payment and extra monthly costs would earn if you invested them instead. For the renter, the calculator invests the $92,000 of day-one cash and the $817 monthly difference at a 6% return. At a 3% return, the break-even moves to year 9. At 9%, buying never catches up within 30 years."
      },
      {
        "question": "What costs does a rent vs buy calculator include?",
        "answer": "This one counts the down payment and closing costs on day one, then the mortgage payment, property tax, insurance, maintenance, HOA dues and mortgage insurance. On the renting side, it counts rent, which grows each year, plus renter's insurance. It subtracts selling costs from the home's value when it figures buying net worth. It does not include moving costs, special assessments or income-tax effects."
      },
      {
        "question": "How much does the mortgage rate change the break-even year?",
        "answer": "At the default 7.32% rate, the break-even is year 21. At 6%, it moves to year 8. At 5%, it is year 5. At 4%, it is year 4."
      },
      {
        "question": "Does a bigger down payment make buying better?",
        "answer": "At the 7.32% default rate, which is above the 6% investment return, a bigger down payment helps buying. With 10% down, or $40,000, the cash to buy is $52,000. The principal and interest payment is $2,472.95, and mortgage insurance is added on top of that. The break-even moves to year 30, compared with year 21 at 20% down."
      },
      {
        "question": "What is a price-to-rent ratio?",
        "answer": "A price-to-rent ratio is the home price divided by 12 months of rent. At the defaults, it is 15.2. This calculator does not use a ratio cutoff to pick a winner. It runs the full model of costs, home equity and invested cash instead."
      },
      {
        "question": "Does this calculator include the mortgage interest tax deduction?",
        "answer": "No, the mortgage interest tax deduction is not modeled. That deduction, like the property tax deduction, helps only filers who itemize. You can find your bracket with our [tax bracket calculator](/tax-bracket-calculator/)."
      }
    ],
    "sources": [
      {
        "label": "Freddie Mac: Primary Mortgage Market Survey",
        "url": "https://www.freddiemac.com/pmms"
      }
    ],
    "updated": "2026-10-28",
    "defaultPreset": {
      "price": 400000,
      "downPct": 20,
      "ratePct": 7.32,
      "termYears": 30,
      "propTaxPct": 1.0,
      "insurancePct": 0.5,
      "maintPct": 1.0,
      "hoaMonth": 0,
      "closingPct": 3.0,
      "sellPct": 6.0,
      "apprPct": 3.0,
      "rent": 2200,
      "rentGrowthPct": 3.0,
      "renterInsMonth": 15,
      "returnPct": 6.0,
      "years": 7
    }
  },
  // Stock capital gains tax calculator - Autocomplete pass (2026-10-28). Prose generated via scripts/lib/content_gen.py (meta beside the draft in
  // reports/mindmap-pass/2026-10-28-autocomplete/drafts/); engine in src/lib/stock-capital-gains.ts; evidence in evidence/stock-capital-gains-tax-calculator/.
  {
    "id": "stock-capital-gains-tax-calculator",
    "islandId": "stock-capital-gains-tax-calculator",
    "label": "Stock Capital Gains Tax",
    "navOrder": 67,
    "metaTitle": "Stock Capital Gains Tax Calculator for 2026 Stock Sales",
    "metaDescription": "Stock capital gains tax calculator for 2026. Enter income, cost basis and sale price to see federal tax on a long-term or short-term stock sale.",
    "targetKeyword": "stock capital gains tax calculator",
    "h1": "Stock Capital Gains Tax Calculator",
    "introText": "Your tax depends on how long you held the stock and how much other income you have. Stock held more than one year gets the long-term rates. Those rates are 0%, 15% or 20%, depending on where the gain lands on top of your other taxable income. A gain on stock held one year or less is taxed as ordinary income. High earners also add the 3.8% Net Investment Income Tax. The stock capital gains tax calculator below shows your gain, federal tax, surtax and proceeds after tax for 2026.\n\nIn our internal calculation, we took a single filer with $85,000 of other taxable income. They sell stock bought for $30,000 for $50,000, which is a $20,000 gain. If they held it more than one year, the gain is taxed at 15%, so the tax is $3,000. If they held it one year or less, the same gain is taxed at 22% as ordinary income. That tax is $4,400. Holding past one year saves $1,400.",
    "howItWorks": "The calculator starts with your gain, which is sale proceeds minus cost basis. Under [IRS Topic 703](https://www.irs.gov/taxtopics/tc703), your basis for stock is the purchase price plus commissions and recording or transfer fees. The calculator does not check basis. You also enter your filing status, your taxable income before this sale (after deductions) and your holding period. [IRS Topic 409](https://www.irs.gov/taxtopics/tc409) treats stock held more than one year as long-term. In our internal calculation, we re-implemented the 2026 stacking rule in two separate programs. We ran the scenarios below through both to see how income and holding period change the tax. The two programs agreed on every scenario, and you can enter the same numbers in the calculator above to check them. Take a single filer with $20,000 of other taxable income and a $5,000 long-term gain. The whole gain sits inside the 0% bracket, so the tax is $0. To see the profit on a position before tax, use our [stock profit calculator](/investing/stock-profit-calculator/), and our guide to [realized vs unrealized gains](/compare/realized-vs-unrealized-gains/) explains when a gain counts as realized.\n\nLong-term gains are stacked on top of your other taxable income. The part of the gain at or below the 0% limit is taxed at 0%. The part between the 0% limit and the 15% limit is taxed at 15%. Anything above the 15% limit is taxed at 20%. The limits come from [Revenue Procedure 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf). For single filers, the 0% bracket runs to $49,450 of taxable income. The 15% bracket runs to $545,500. Married couples filing jointly get limits of $98,900 and $613,700. Heads of household get $66,200 and $579,600. Married filing separately shares the $49,450 zero-rate limit but tops out at $306,850 for the 15% rate. At $85,000 of other taxable income, a single filer is already past the 0% limit. Every dollar of a $20,000 long-term gain then lands at 15%. A single filer with $40,000 of other taxable income and a $20,000 long-term gain lands in two brackets. The first $9,450 fills the rest of the 0% bracket. The other $10,550 is taxed at 15%, for a tax of $1,582.50. At $540,000 of other taxable income, a single filer's $30,000 gain crosses the top threshold. Of that gain, $5,500 is taxed at 15%. The remaining $24,500 is taxed at 20%, which brings the income tax to $5,725. The Net Investment Income Tax adds $1,140, for a total of $6,865.\n\nShort-term gains are taxed as ordinary income at graduated rates. The calculator figures the ordinary-income tax on your other taxable income plus the gain, then subtracts the tax on your other taxable income alone. For single filers in 2026, the 22% bracket ends at $105,700. The 24% bracket ends at $201,775. In the $85,000 case, income plus gain comes to $105,000. That total sits under $105,700, so the whole $20,000 is taxed at 22% for a tax of $4,400. A single filer with $100,000 of other taxable income and a $10,000 short-term gain crosses a bracket line. The first $5,700 of the gain is taxed at 22%. The other $4,300 is taxed at 24%, for a tax of $2,286. You can [find your tax bracket](/tax-bracket-calculator/) or read how [ordinary income vs capital gains tax](/compare/ordinary-income-vs-capital-gains-tax/) differ. For the dollar difference at three income levels, see our [short-term vs long-term comparison](/compare/short-term-vs-long-term-capital-gains/). The Net Investment Income Tax is 3.8%, per [IRS Topic 559](https://www.irs.gov/taxtopics/tc559). It applies to the smaller of the gain or the amount by which modified adjusted gross income (MAGI) is over a threshold. The threshold is $200,000 for single and head of household filers. It is $250,000 for married filing jointly and $125,000 for married filing separately. The calculator estimates MAGI as your taxable income plus the 2026 standard deduction plus the gain. That deduction is $16,100 for single filers and $32,200 for joint filers. If you itemize, the estimate understates your MAGI. A single filer with $190,000 of other taxable income sells for a $40,000 long-term gain. Income tax on the gain is $6,000 at 15%. The surtax adds $1,520, for a total of $7,520. A married couple filing jointly with $650,000 of other taxable income and a $200,000 long-term gain pays 20% on all of it. That is $40,000 of income tax plus $7,600 of surtax, for a total of $47,600.\n\nThe calculator covers federal tax for 2026 only. It leaves out state income tax, other investment income, qualified dividends, loss carryovers and wash sales, and it assumes the gain is your only investment income. If you live in a state with its own income tax, add the state figure on your own, because the calculator does not estimate it. The calculator is built for stock, exchange-traded fund (ETF) and fund shares in a taxable account. Sales inside a retirement account such as an individual retirement account (IRA) or 401(k) are not taxed this way. If you are selling real estate, use the [rental property capital gains calculator](/real-estate/capital-gains-calculator/). A loss owes no capital gains tax. A single filer who paid $30,000 and sells for $20,000 has a $10,000 loss. Topic 409 limits the net capital loss deduction to $3,000 a year, or $1,500 if married filing separately. Any excess carries forward. You report each sale on Form 8949 and summarize it on Schedule D (Form 1040).\n\nHold a winning position for more than a year when you can. At $85,000 of other taxable income, a $20,000 gain costs $3,000 held long-term. Sold within a year, the same gain costs $4,400, a $1,400 difference in our internal calculation. A price drop larger than that $1,400 would cost more than the tax you save by waiting. If your other taxable income is under the 0% limit, long-term gains up to the room left in that bracket are tax-free. The calculator shows how much room you have. The 3.8% surtax adds to the bill only for high earners. State income tax, wash-sale or loss-carryover rules, or other investment income you did not enter can change this result. This calculator gives informational estimates rather than tax advice, and a preparer settles the individual case. Before you sell, enter your numbers in the stock capital gains tax calculator above and compare both holding periods.",
    "faqs": [
      {
        "question": "How is capital gains tax on stock calculated?",
        "answer": "Subtract your cost basis from the sale proceeds to get the gain. A long-term gain is stacked on top of your other taxable income and taxed at 0%, 15% or 20% by where it lands. A short-term gain is taxed as ordinary income at graduated rates. High earners may also owe the 3.8% Net Investment Income Tax."
      },
      {
        "question": "What are the long-term capital gains tax rates for 2026?",
        "answer": "The long-term rates are 0%, 15% and 20%. For single filers, the 0% rate covers taxable income up to $49,450. The 15% rate runs to $545,500, and 20% applies above that. Married couples filing jointly get limits of $98,900 and $613,700."
      },
      {
        "question": "How long do I have to hold a stock to get the long-term rate?",
        "answer": "Hold the stock more than one year, per IRS Topic 409, and the gain is long-term. Stock held one year or less produces a short-term gain, which is taxed as ordinary income at graduated rates."
      },
      {
        "question": "Are short-term stock gains taxed at a higher rate?",
        "answer": "They can be, because short-term gains are taxed as ordinary income at graduated rates. A single filer with $85,000 of other taxable income pays $4,400 on a $20,000 short-term gain. Held more than one year, the same gain costs $3,000."
      },
      {
        "question": "What is the Net Investment Income Tax on a stock sale?",
        "answer": "The Net Investment Income Tax is a 3.8% surtax described in IRS Topic 559. It applies to the smaller of your net investment income or your modified adjusted gross income (MAGI) above a threshold. The threshold is $200,000 for single or head of household filers and $250,000 for joint filers. It is $125,000 if married filing separately."
      },
      {
        "question": "Can I owe no tax when I sell stock?",
        "answer": "Yes, if your long-term gain fits inside the 0% bracket. A single filer with $20,000 of other taxable income owes $0 on a $5,000 long-term gain. A sale at a loss also owes no capital gains tax."
      },
      {
        "question": "What happens if I sell stock at a loss?",
        "answer": "A loss owes no capital gains tax. Under IRS Topic 409, you can deduct up to $3,000 of net capital loss a year, or $1,500 if married filing separately. Any excess carries forward."
      },
      {
        "question": "How do I find my cost basis?",
        "answer": "Your cost basis is usually the purchase price plus commissions and recording or transfer fees, per IRS Topic 703. Check your brokerage records for the price you paid and the fees charged. The calculator does not check basis, so the result depends on the figure you enter."
      }
    ],
    "sources": [
      {
        "label": "IRS Revenue Procedure 2025-32 (2026 inflation adjustments)",
        "url": "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"
      },
      {
        "label": "IRS Topic 409: Capital gains and losses",
        "url": "https://www.irs.gov/taxtopics/tc409"
      },
      {
        "label": "IRS Topic 559: Net Investment Income Tax",
        "url": "https://www.irs.gov/taxtopics/tc559"
      },
      {
        "label": "IRS Topic 703: Basis of assets",
        "url": "https://www.irs.gov/taxtopics/tc703"
      }
    ],
    "published": "2026-11-04",
    "updated": "2026-12-16",
    "defaultPreset": {
      "status": "single",
      "taxableIncome": 85000,
      "basis": 30000,
      "proceeds": 50000,
      "longTerm": true
    }
  },
  // Checklists hub — mindmap-pass (2026-10-25). Prose generated via scripts/lib/content_gen.py
  // (reports/mindmap-pass/2026-10-25/drafts/checklists-hub.json). Spokes live in spokes-checklists.ts.
  {
    "id": "checklists",
    "islandId": "checklists",
    "label": "Checklists",
    "navOrder": 63,
    "metaTitle": "House Checklist Library: Free Interactive Checklists",
    "metaDescription": "Pick a house checklist for buying, selling, or renting. Filter by property hazards and print your worksheet as a Portable Document Format (PDF) file.",
    "targetKeyword": "house checklist",
    "h1": "House Checklist Library for Buyers, Sellers, and Renters",
    "introText": "To get the checklist you need, pick the move you are making from buying, selling, renting, renting out, inspection, final walkthrough, move-in condition reporting, moving into a first apartment, or [moving to a new home](/checklists/moving-checklist/). You can answer a few quick questions to customize the tasks, then print or save the list as a Portable Document Format (PDF) worksheet. This house checklist library requires no signup.\n\nChoose one of the nine options from the Checklist dropdown below to load your questions. Select your home type, construction era, payment method, state, and local hazard conditions like freezing winters or coastal storms. Click the Print or save as PDF button to create your clean printable worksheet, while your checkmarks and notes stay stored in your browser.",
    "howItWorks": "Buyers use three checklists, in this order. Start with the [Home Buying Checklist](/checklists/home-buying-checklist/) to manage 59 financing and purchase tasks, or estimate your price range with our [home affordability calculator](/mortgage/home-affordability-calculator/). During your inspection window, use the 62 checks on the [Home Inspection Checklist](/checklists/home-inspection-checklist/) to examine physical systems, then complete the 30 verification steps on the [Final Walkthrough Checklist](/checklists/final-walkthrough-checklist/) before signing closing papers.\n\nSellers follow an organized process to prepare a residence, market the listing, and coordinate required transfer documents. The [Home Selling Checklist](/checklists/home-selling-checklist/) draws from a 44-item library to plan pre-listing repairs, staging and your seller disclosures. \n\nTenants and property owners use dedicated tools tailored to leasing decisions and daily management. The [Rental Checklist for Renters](/checklists/renting-checklist/) contains 53 items for lease reviews, while first-time renters can use the 42 items on the [First Apartment Checklist](/checklists/first-apartment-checklist/) alongside our [renting vs buying comparison](/compare/renting-vs-buying/). Document property turnover room by room with the [Move-In / Move-Out Condition Checklist](/checklists/move-in-move-out-checklist/), which creates 36 items for a studio or 89 for a 3-bedroom, 2-bathroom house with laundry, a dishwasher, a garage and a yard, and apply the 45-item [Landlord Checklist](/checklists/landlord-checklist/) for lease compliance.\n\nYour property details and regional hazard conditions directly determine which checklist items appear. For a buyer in Miami, Florida, the state preset deactivates freezing winter settings to remove frozen-pipe checks, while activating coastal hazard toggles for roof and wind-deductible tasks. Items on deposit limits, disclosure forms and notice deadlines tell you to check your state's rule instead of stating a number, so pick your situation above to produce your customized house checklist.",
    "faqs": [
      {
        "question": "Which checklist should I use?",
        "answer": "Select the checklist that matches your immediate real estate transaction or leasing transition. Buyers can start with the home buying or inspection lists, sellers can pick the selling guide, and tenants can choose between rental, first apartment, or condition reports. Property owners managing tenants can select the dedicated landlord checklist to oversee leasing and maintenance."
      },
      {
        "question": "Can I print these checklists or save them as a PDF?",
        "answer": "Yes, every checklist includes a dedicated print button that formats your custom list as a clean worksheet. You can print physical copies or use your browser settings to save a Portable Document Format (PDF) file. The printed version prints only the checklist as a worksheet."
      },
      {
        "question": "Why does the checklist ask for my state?",
        "answer": "Your state selection adjusts environmental hazard toggles such as freezing winters or coastal wind zones to keep tasks relevant. State statutes also govern security deposit limits, return deadlines, disclosure forms, and notice rules. Items on these topics tell you to check your state's rule instead of stating a number."
      },
      {
        "question": "Do the checklists save my progress?",
        "answer": "Yes, your checkmarks and notes save automatically in your web browser. No account creation or email signup is required to preserve your progress."
      },
      {
        "question": "Is there a checklist for landlords?",
        "answer": "Yes, the landlord checklist provides 45 operational tasks designed specifically for property owners and managers. Select Landlord Checklist from the dropdown menu above to customize your worksheet."
      },
      {
        "question": "Are these checklists legal advice?",
        "answer": "No, these checklists serve as an educational planning aid and do not constitute legal advice. The items draw from guidance published by the [Environmental Protection Agency (EPA)](https://www.epa.gov/lead/real-estate-disclosure), the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-a-closing-disclosure-en-1983/), the [Federal Emergency Management Agency (FEMA)](https://msc.fema.gov/portal/home) and the [American Society of Home Inspectors (ASHI)](https://www.homeinspector.org/standards-of-practice)."
      }
    ],
    "sources": [
      {
        "label": "EPA: Real estate disclosures about lead-based paint",
        "url": "https://www.epa.gov/lead/real-estate-disclosure"
      },
      {
        "label": "CFPB: What is a Closing Disclosure?",
        "url": "https://www.consumerfinance.gov/ask-cfpb/what-is-a-closing-disclosure-en-1983/"
      },
      {
        "label": "FEMA Flood Map Service Center",
        "url": "https://msc.fema.gov/portal/home"
      },
      {
        "label": "ASHI: Standard of Practice for home inspections",
        "url": "https://www.homeinspector.org/standards-of-practice"
      }
    ],
    "published": "2026-10-26",
    "updated": "2026-10-29",
    "defaultPreset": {
      "checklist": "home-buying",
      "picker": true
    }
  },
  // /Checklists hub
  // Hidden cost of owning a home calculator - x-trends pass (2026-10-29). Prose generated via scripts/lib/content_gen.py (meta beside the draft in
  // reports/mindmap-pass/2026-10-29-xtrends/drafts/); engine in src/lib/home-ownership-costs.ts; evidence in evidence/hidden-cost-of-owning-a-home-calculator/.
  {
      "id": "hidden-cost-of-owning-a-home-calculator",
      "islandId": "hidden-cost-of-owning-a-home-calculator",
      "label": "Hidden Cost of Owning a Home",
      "navOrder": 68,
      "metaTitle": "Hidden Cost of Owning a Home Calculator for 2026 Budgets",
      "metaDescription": "Hidden cost of owning a home calculator. Enter maintenance, property taxes and insurance to see your monthly and yearly cost on top of the mortgage.",
      "targetKeyword": "hidden cost of owning a home",
      "h1": "Hidden Cost of Owning a Home Calculator",
      "introText": "The typical homeowner pays $16,566 a year on top of the mortgage. That works out to about $1,380 a month for maintenance, property taxes and homeowners insurance. The figures come from the [Zillow and Thumbtack release](https://zillow.mediaroom.com/2026-10-22-Hidden-costs-of-homeownership-top-16-5K-year,-up-nearly-32-in-5-years) of October 22, 2026. Maintenance makes up about two-thirds of that total. The hidden cost of owning a home calculator below starts with those national typical amounts. Replace them with your own tax bill, insurance quote and maintenance reserve to see what owning costs you each month, each year and over five years.\n\nIn our internal cost modeling, we ran a newer home that needs $3,000 a year of maintenance through the calculator. It keeps the typical $3,129 property tax bill and $2,266 insurance premium. Its hidden cost comes to $8,395 a year, or $699.58 a month. That is $8,171 a year below the national typical. Over five years at 3% yearly growth, the total is $44,570.",
      "howItWorks": "The calculator adds three yearly costs and one monthly cost: maintenance and repairs, property taxes, homeowners insurance and homeowners association (HOA) dues. Its starting values are the national typical amounts from the Zillow and Thumbtack study: $11,171 for maintenance, $3,129 for property taxes and $2,266 for insurance. Those add to $16,566 a year, or $1,380.50 a month on top of the mortgage. These starting values are typical amounts reported for the whole country. They are not a quote for any house. In our internal cost modeling, we ran the calculator's arithmetic over seven homeowner scenarios, including a low-maintenance home, a condo with HOA dues and a high-insurance market. We chose those scenarios ourselves to see how far one household's cost can sit from the national typical. None of them was measured on a real house or drawn from a client case, and you can enter the same numbers in the calculator above to check them. With the national inputs, maintenance alone is $930.92 a month. Maintenance takes 67% of the total, property taxes 19% and insurance 14%. With nothing entered, the calculator returns $0 and asks for the three yearly figures.\n\nMaintenance, property taxes and insurance sit on separate lines because you find each number in a different place. Your property tax figure is the yearly amount on your tax bill. The calculator leaves out the income-tax effects of owning, and our [tax deductions for homeowners guide](/guides/tax-deductions-for-homeowners/) covers that side of property taxes. Your insurance figure is the yearly premium on a homeowners insurance quote. Maintenance has no bill, so you enter a yearly reserve for upkeep and repairs. In the study, Thumbtack built the maintenance figure from home projects requested on Thumbtack, and Zillow estimated property taxes and insurance for a typical U.S. homeowner. If your home has HOA dues, enter the monthly amount and the calculator multiplies it by 12.\n\nThe calculator projects your costs forward with a simple growth rule. Year one is your yearly total. Each later year is the previous year times one plus the growth rate, and the projection total is the sum of the years. The default growth rate is 3%. In the study, overall costs rose 2.8% over the last year, which rounds to about 3%. At the national inputs, five years at 3% growth total $87,951. The fifth year alone comes to $18,645. With no growth over ten years, the total is $165,660. Maintenance growth slowed to 1% in 2026. It had been 9% in 2022.\n\nThe national typical can sit far from one household's real cost, and three of our modeled cases show how far. A low-maintenance home with $3,000 of yearly upkeep and the typical tax and insurance figures costs $8,395 a year. That is $699.58 a month, or $8,171 below the national typical. Our condo case uses $3,000 for maintenance, $3,129 for property taxes and $800 for insurance. Those three lines add to $6,929, which is $9,637 below the national typical. Add $400 a month of HOA dues, or $4,800 a year, and the household total is $11,729. That is $977.42 a month, and HOA dues make up 41% of it. The comparison line in the calculator leaves HOA out, so it shows the $9,637 gap. Compare the full $11,729 total against the national $16,566 as a separate step. A high-insurance market moves the cost the other way, and the release puts Miami insurance at nearly $5,000 a year. Put $5,000 of insurance into the national inputs and the total becomes $19,300 a year. That is $1,608.33 a month and $2,734 above the national typical. Its five-year total is $102,466.\n\nOver five years, the national total in the study is up 31.7%. Insurance rose fastest, up 54%. Maintenance is up 32% and property taxes are up 19% over the same period. Those changes describe what already happened. They do not predict the next five years, so the growth rate stays an input you can edit. If your own insurance quotes have climbed faster than your other costs, raise the growth rate to see a more cautious projection.\n\nThe mortgage line is optional. Enter your monthly principal and interest to see mortgage plus these costs per month, and enter a home value to see the yearly cost as a percent of that value. With the national inputs, a $2,200 payment and a $400,000 home, the all-in cost is $3,580.50 a month. The yearly cost on top of the mortgage is 4.1% of that home value. The $2,200 payment and $400,000 value are illustrative inputs we picked. To size the mortgage itself, use our [home affordability calculator](/mortgage/home-affordability-calculator/). If you are deciding between renting and buying, the [rent vs buy calculator](/rent-vs-buy-calculator/) shows the break-even year.\n\nThe calculator leaves out utilities, furnishings, remodeling you choose to do, mortgage insurance and the income-tax effects of owning. The study covers the typical U.S. homeowner and 30 metro areas, and costs vary by market. The release does not define a typical home or state the home value behind the typical figures. Across the metros, the total ranges from $14,187 in Phoenix to $25,111 in New York. Six metros top $3,000 a year for insurance. The low-maintenance, condo, high-insurance and mortgage cases above are our own illustrative inputs. They describe no real house.\n\nTreat $1,380 a month as the national typical starting point. Then replace it with your own insurance quote, property tax bill and maintenance reserve, and budget the sum. In our internal cost modeling, a newer home or a condo whose association pays for exteriors ran well below the typical, as the $3,000-maintenance case at $8,395 a year shows. A high-premium market can run well above it, as the $5,000-insurance case at $19,300 a year shows. Your own quotes change the answer. If you already have a full year of your own bills, use those totals directly. If you are weighing renting against buying, the rent vs buy calculator fits that decision better. This calculator gives educational estimates and is not financial advice. If you are shopping for a home, add your three quotes to our [home buying checklist](/checklists/home-buying-checklist/) so the hidden cost of owning a home is in your budget from the first month.",
      "faqs": [
          {
              "question": "How much does it cost to own a home each year beyond the mortgage?",
              "answer": "The typical homeowner pays $16,566 a year beyond the mortgage, which is $1,380.50 a month. That figure covers maintenance, property taxes and homeowners insurance in the Zillow and Thumbtack study. Your own number depends on your insurance quote, tax bill and maintenance reserve, which you can enter in the calculator above."
          },
          {
              "question": "What are the hidden costs of owning a home?",
              "answer": "The study names maintenance at $11,171 a year, property taxes at $3,129 and homeowners insurance at $2,266. Maintenance is the largest, at about two-thirds of the total. Some homes also carry HOA dues, which the calculator takes as a monthly amount."
          },
          {
              "question": "How much should I budget for home maintenance each month?",
              "answer": "The national typical maintenance figure works out to $930.92 a month. In our low-maintenance case, with $3,000 a year of upkeep, the set-aside drops to $250 a month. Enter your own yearly reserve, and the calculator shows the monthly set-aside."
          },
          {
              "question": "Which hidden cost of homeownership has risen fastest?",
              "answer": "Homeowners insurance has risen fastest, up 54% over five years. Maintenance is up 32% and property taxes are up 19% over the same period. Miami has the highest insurance cost in the study, at nearly $5,000 a year."
          },
          {
              "question": "Does this calculator include the mortgage payment?",
              "answer": "No, the headline figure is the cost on top of the mortgage. If you enter your monthly principal and interest, the calculator adds a line showing mortgage plus these costs per month. With a home value entered, it also shows the yearly cost as a percent of that value."
          },
          {
              "question": "Why might my cost be lower than the national typical?",
              "answer": "Your cost sits below the typical when your upkeep or insurance runs lower. A home with $3,000 of yearly maintenance comes to $8,395 a year, which is $8,171 below the national typical. Our condo case, with $3,000 maintenance and $800 insurance, totals $6,929 on the three lines. Its $4,800 of yearly HOA dues lift the household total to $11,729."
          },
          {
              "question": "How much will these costs grow over five years?",
              "answer": "At the default 3% yearly growth, the national typical reaches $18,645 in the fifth year. The five-year total is $87,951. The 3% matches the reported one-year change of 2.8%, rounded, and works as a planning default. Change the growth rate to test a faster or slower rise."
          },
          {
              "question": "What does this calculator leave out?",
              "answer": "It leaves out utilities, furnishings, remodeling you choose to do, mortgage insurance and the income-tax effects of owning. It also leaves out the mortgage payment unless you enter it. Budget those costs separately from the calculator's total."
          }
      ],
      "sources": [
          {
              "label": "Zillow and Thumbtack, Hidden costs of homeownership (2026-10-22)",
              "url": "https://zillow.mediaroom.com/2026-10-22-Hidden-costs-of-homeownership-top-16-5K-year,-up-nearly-32-in-5-years"
          }
      ],
      "updated": "2026-10-29",
      "defaultPreset": {
          "maintenance": 11171,
          "propertyTax": 3129,
          "insurance": 2266,
          "hoaMonthly": 0,
          "mortgageMonthly": 0,
          "homeValue": 0,
          "growthPct": 3,
          "years": 5
      }
  },
  // Salary calculator, keyword-gap pass (2026-11-15). Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-11-15-keyword-gap-run/drafts/).
  {
    "id": "salary-calculator",
    "islandId": "salary-calculator",
    "label": "Salary",
    "navOrder": 64,
    "metaTitle": "Salary Calculator to Convert Hourly Wage and Annual Pay",
    "metaDescription": "Convert salary or wages between hourly, daily, weekly, biweekly, twice-monthly, monthly and annual gross pay using your work hours and paid weeks.",
    "targetKeyword": "salary calculator",
    "h1": "Salary Calculator",
    "introText": "Divide annual salary by hours per week times weeks per year to get an hourly rate: $52,000 divided by 2,080 hours is $25.00 an hour. The salary calculator also works in reverse. Enter an hourly wage, your weekly hours and your paid weeks to find annual pay, or choose another pay period to convert that amount.\n\nFor example, enter $25 an hour with a 40-hour week and 52 paid weeks. Annual pay is $52,000, or $1,000.00 a week and $2,000.00 every two weeks. Monthly pay is $4,333.33, before taxes and deductions.",
    "howItWorks": "The salary calculator first turns the pay amount you enter into annual gross pay. For an hourly amount, it multiplies the hourly rate by hours per week and weeks per year. To convert an annual salary back to an hourly rate, it divides annual pay by hours per week times weeks per year. A $52,000 salary spread across 2,080 work hours gives $25.00 an hour.\n\nThe period you select tells the calculator how to interpret your pay amount. You can enter pay by the hour, day, week, every two weeks, half month, month or year. It then shows an hourly headline rate alongside annual, monthly, twice-a-month, every-two-weeks, weekly and daily amounts. Enter the hours and days you work so the time-based amounts use your schedule rather than the starting values.\n\nMonthly pay is annual pay divided by 12. Twice-a-month pay is annual pay divided by 24. Every-two-weeks pay divides annual pay by half the number of paid weeks, which means 26 checks across 52 paid weeks. Daily pay divides annual pay by days worked per week times weeks per year.\n\nThe starting schedule of 40 hours across 52 weeks produces 2,080 hours because 40 multiplied by 52 equals 2,080. Change either input when a pay offer uses a different schedule. For instance, a $60,000 salary works out to $28.85 an hour across 52 paid weeks at 40 hours a week. Across 50 paid weeks at the same weekly hours, the hourly figure is $30.00. The calculator uses the paid weeks you enter. It does not model unpaid leave separately.\n\nYou can start with a monthly or biweekly amount instead of annual pay. Entering $5,000 a month gives $60,000 a year, or $28.85 an hour on the starting schedule. Entering $2,000 every two weeks gives $52,000 a year when you use 52 paid weeks. The hourly result is $25.00. An hourly offer also responds to a change in weekly hours: $30 an hour at 37.5 hours a week gives $58,500 a year and $4,875.00 a month when you enter 52 paid weeks. Skip gross salary comparisons when overtime or unpaid hours change the hours you really work, and use the [paycheck calculator](/paycheck-calculator/) to compare what you keep after tax.",
    "howItWorksHeading": "How the Salary Conversion Works",
    "sections": [
      {
        "heading": "Salary Versus Hourly Pay by Hours and Weeks Worked",
        "body": "The table converts the same $60,000 salary across 35 to 45 hour weeks to show how the hourly rate moves. The table uses 52 paid weeks and gross pay throughout. It holds annual salary steady so you can see the effect of changing weekly hours alone.\n\n| Hours per week | Hours per year | Hourly rate |\n|---|---|---|\n| 35 | 1,820 | $32.97 |\n| 37.5 | 1,950 | $30.77 |\n| 40 | 2,080 | $28.85 |\n| 45 | 2,340 | $25.64 |\n\nMore hours per week lower the hourly rate when annual salary stays the same. Paid weeks change the divisor too: at 40 hours a week, using 50 paid weeks instead of 52 moves the rate on a $60,000 salary from $28.85 to $30.00 an hour. Enter the hours and paid weeks that match the offer you want to compare."
      },
      {
        "heading": "Comparing Two Pay Offers",
        "body": "A higher salary can pay less per hour. A $62,000 salary at 45 hours a week works out to $26.50 an hour (62,000 divided by 2,340 hours), while the $60,000 salary at 40 hours a week works out to $28.85 an hour.\n\nPaid weeks change the comparison too. A rate of $25 an hour for 40 hours a week is $52,000 over 52 paid weeks. Over 50 paid weeks, the same rate is $50,000, which averages $24.04 an hour across 2,080 hours (50,000 divided by 2,080).\n\nThe pay schedule changes the size of each check but not the annual total. Twenty-six checks of $2,000 and 24 checks of $2,166.67 (rounded to the cent) both come to $52,000 a year. Put each offer on the same hours and paid weeks before you decide which one pays more."
      },
      {
        "heading": "What Gross Pay Leaves Out",
        "body": "The salary calculator shows gross pay before taxes and deductions. An hourly conversion tells you how annual pay relates to work time. It does not tell you what will reach a bank account. Use the [paycheck calculator](/paycheck-calculator/) when you need take-home pay after federal income tax and payroll tax.\n\nOvertime, bonuses, unpaid leave and benefits are not modeled. If you are paid overtime or commission, enter an average pay amount and average hours for the conversion. Keep any comparison on the same basis. Bonuses are not modeled, so account for them separately when comparing pay offers.\n\nThe hourly answer also changes when you work more hours, have fewer paid weeks or earn overtime, so update the inputs when those parts of an offer differ. Enter your own hours and paid weeks above, then take the monthly result to the [budget calculator](/budget/) or the [paycheck calculator](/paycheck-calculator/)."
      }
    ],
    "faqs": [
      {
        "question": "How do I convert my annual salary to an hourly wage?",
        "answer": "Divide annual salary by hours per week multiplied by weeks per year. A $52,000 salary divided by 2,080 work hours is $25.00 an hour. Enter your own hours and paid weeks in the salary calculator if they differ from the starting schedule."
      },
      {
        "question": "How do I convert hourly pay to an annual salary?",
        "answer": "Multiply your hourly rate by hours per week, then by weeks per year. At $25 an hour, working 40 hours a week across 52 paid weeks gives $52,000 a year. Change the hours or paid weeks to match the pay offer you are comparing."
      },
      {
        "question": "How many hours are in a work year?",
        "answer": "A 40-hour week across 52 weeks gives 2,080 work hours. That figure comes from multiplying the weekly hours by the weeks worked, so it changes with your schedule. For example, 37.5 hours a week across 52 weeks gives 1,950 hours."
      },
      {
        "question": "Is a salary calculator accurate for monthly or biweekly pay?",
        "answer": "The salary calculator converts monthly and every-two-weeks amounts using the annual pay implied by your input. Monthly pay is annual pay divided by 12. Every-two-weeks pay depends on your paid weeks. Across 52 paid weeks, it represents 26 checks. Twice-a-month pay is annual pay divided by 24."
      },
      {
        "question": "How do I turn a monthly salary into an hourly rate?",
        "answer": "Multiply monthly pay by 12 to get annual pay, then divide by hours per week times weeks per year. A $5,000 monthly salary becomes $60,000 a year. At 40 hours across 52 weeks, the hourly rate is $28.85."
      },
      {
        "question": "Does this salary calculator include overtime?",
        "answer": "No. The salary calculator converts the pay amount and work schedule you enter without modeling separate overtime pay. If your pay varies with overtime, enter an average pay amount and average hours for the conversion. The result remains gross pay."
      },
      {
        "question": "Does this salary calculator show pay after taxes?",
        "answer": "No. The salary calculator shows gross pay before taxes and deductions. To estimate take-home pay after federal income tax and payroll tax, use the [paycheck calculator](/paycheck-calculator/). Do not use the gross monthly figure as an after-tax budget amount. To see what a raise adds to your pay and whether it beats inflation, use the [raise calculator](/salary-calculator/raise-calculator/)."
      },
      {
        "question": "What if I work fewer than 52 weeks a year?",
        "answer": "Enter the number of paid weeks that matches your schedule. Fewer paid weeks change the hourly conversion for a fixed annual pay amount. At 40 hours a week, a $60,000 salary converts to $30.00 an hour across 50 paid weeks, compared with $28.85 across 52. The calculator does not model unpaid leave separately."
      }
    ],
    "sources": [],
    "published": "2026-11-15",
    "updated": "2026-12-09",
    "defaultPreset": {
      "amount": 52000,
      "period": "annual",
      "hoursPerWeek": 40,
      "weeksPerYear": 52,
      "daysPerWeek": 5
    }
  },
  // Paycheck calculator, keyword-gap pass (2026-11-15). Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-11-15-keyword-gap-run/drafts/).
  {
    "id": "paycheck-calculator",
    "islandId": "paycheck-calculator",
    "label": "Paycheck",
    "navOrder": 65,
    "metaTitle": "Paycheck Calculator: 2026 Federal Take-Home Pay Estimate",
    "metaDescription": "Estimate take-home pay per paycheck after 2026 federal income tax, Social Security and Medicare. Compare filing statuses and pre-tax retirement contributions.",
    "targetKeyword": "paycheck calculator",
    "h1": "Paycheck Calculator",
    "introText": "At $60,000, a single filer keeps an estimated $50,390 a year before state tax. That is $1,938.08 per biweekly paycheck after federal income tax and payroll tax. The paycheck calculator above starts with annual gross pay and biweekly checks, but you can enter pay per paycheck and choose a different schedule.\n\nIt shows take-home pay per check as the headline result, with each deduction shown per check and per year. The result estimates annual federal tax liability for a W-2 employee who takes the standard deduction. It does not predict the exact amount an employer will withhold.\n\nFor the worked example, enter $60,000 in annual gross pay, choose single filing and leave pre-tax retirement at $0. The standard deduction leaves $43,900 of taxable income. Federal income tax comes to $5,020, while Social Security takes $3,720 and Medicare takes $870.\n\nTogether, those payroll taxes are $4,590. Subtract federal and payroll tax from gross pay to get $50,390 for the year. Across 26 biweekly checks, that is $1,938.08 per check, or 84.0% of gross pay.\n\nState tax, credits and other withholding could change what appears on a pay stub.",
    "howItWorks": "The paycheck calculator estimates annual take-home pay, then divides it by the number of checks in your pay schedule. Annual take-home pay equals gross pay minus pre-tax retirement contributions, federal income tax, Social Security and Medicare. For the $60,000 single-filer example, the result is $50,390 a year and $1,938.08 across 26 biweekly checks. You can enter gross pay by year or by paycheck. The schedule choices are weekly, every two weeks, twice a month and monthly, with 52, 26, 24 and 12 checks respectively. If you need to convert a pay figure before entering it, use the [salary calculator](/salary-calculator/).\n\nFederal income tax starts with taxable income: gross pay minus your annual pre-tax retirement contribution and the standard deduction, with a floor of zero. The calculator applies the [Internal Revenue Service (IRS) 2026 brackets](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) band by band to that amount. For a single filer earning $60,000, taxable income is $43,900. The first $12,400 is taxed at 10%, producing $1,240. The remaining $31,500 is taxed at 12%, producing $3,780. Those bands add up to $5,020 in federal income tax. Being in a higher bracket does not apply that bracket's rate to every dollar of taxable income.\n\nSocial Security is 6.2% of gross wages up to the $184,500 wage base. Medicare is 1.45% of all gross wages, and employers withhold an additional 0.9% on wages above $200,000 in a calendar year. Neither tax shrinks when you make a pre-tax retirement contribution. For example, Social Security on a $300,000 salary stops at $11,439, while Medicare comes to $5,250. On $250,000, Medicare is $4,075, which includes $450 in Additional Medicare withholding. The calculator shows Social Security and Medicare separately.\n\nA pre-tax retirement contribution lowers the income used to calculate federal income tax, but it does not lower the gross wages used for Social Security or Medicare. On a $100,000 single-filer salary, a $10,000 contribution reduces federal income tax from $13,170 to $10,970. Social Security stays at $6,200, and Medicare stays at $1,450. Annual take-home pay is $71,380 with the contribution, compared with $79,180 without it. The contribution lowers take-home pay by $7,800 because federal income tax falls by $2,200. Enter the contribution as an annual amount, even if you enter gross pay per paycheck. For filing dates and extensions, see our [tax deadline](/guides/tax-filing-deadline-2027/) guide.",
    "howItWorksHeading": "How Take-Home Pay Is Calculated",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Paycheck Calculator for States With No Income Tax",
        "body": "In a state with no wage income tax, the calculator's federal take-home figure is the state-level answer too, so a $60,000 single filer keeps about $50,390 a year ($1,938.08 biweekly) in Texas or Florida, before any local payroll programs. In our internal modeling, we ran 2026 federal brackets and payroll tax for three single filers using the same assumptions as the calculator above.\n\n| Gross pay | Federal income tax | Social Security and Medicare | Take-home per year | Take-home per biweekly check |\n|---|---|---|---|---|\n| $40,000 | $2,620 | $3,060 | $34,320 | $1,320.00 |\n| $60,000 | $5,020 | $4,590 | $50,390 | $1,938.08 |\n| $100,000 | $13,170 | $7,650 | $79,180 | $3,045.38 |\n\nAccording to the [Tax Foundation](https://taxfoundation.org/data/all/state/state-income-tax-rates-2026/), eight states levy no individual income tax: Alaska, Florida, Nevada, New Hampshire, South Dakota, Tennessee, Texas, and Wyoming. Washington taxes capital gains only, leaving wages untaxed. Separate state payroll program deductions can exist in Washington and Alaska that we have not modeled, so readers should read their pay stub for them. In our internal modeling, the federal figure is a good first estimate for a W-2 worker in these states, but it changes with a state or local payroll tax.\n\nSkip this shortcut if your state taxes wages or local payroll programs apply, because the federal figure overstates the check. Under an illustrative 5% state wage tax, a $60,000 earner keeps $47,390 a year. That comes to $1,822.69 biweekly, which is $3,000 less.\n\nExplore your federal tax bracket with the [tax bracket calculator](/tax-bracket-calculator/)."
      },
      {
        "heading": "2026 Federal Figures Used",
        "body": "The paycheck calculator uses the following 2026 standard deductions, income tax brackets and payroll tax figures.\n\n| Item | 2026 figure | Source |\n|---|---|---|\n| Standard deduction, single | $16,100 | [IRS 2026 adjustments](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill) |\n| Standard deduction, married filing jointly | $32,200 | [IRS 2026 adjustments](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill) |\n| Standard deduction, head of household | $24,150 | [IRS 2026 adjustments](https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill) |\n| Income tax rates | 10%, 12%, 22%, 24%, 32%, 35%, 37% | [IRS Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |\n| Single, top of the 10% and 12% brackets | $12,400 and $50,400 of taxable income | [IRS Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |\n| Social Security tax | 6.2% up to $184,500 of wages | [IRS Topic 751](https://www.irs.gov/taxtopics/tc751) |\n| Medicare tax | 1.45% of all wages | [IRS Topic 751](https://www.irs.gov/taxtopics/tc751) |\n| Additional Medicare withholding | 0.9% of wages above $200,000 | [IRS Topic 751](https://www.irs.gov/taxtopics/tc751) |\n\nFor more detail on where taxable income falls, use the [federal tax bracket calculator](/tax-bracket-calculator/). The figures above were checked on the linked IRS pages on 2026-11-15."
      },
      {
        "heading": "Take-Home Pay at Different Salaries",
        "body": "In our internal modeling, we ran 2026 federal brackets and payroll tax across salaries from $40,000 to $150,000 to estimate take-home pay. The table assumes a single filer taking the standard deduction, with no state tax, retirement contribution or other deductions. Each biweekly figure spreads the annual estimate across 26 checks. These figures are modeled results, so your entries in the paycheck calculator above may produce different amounts.\n\n| Gross salary | Federal income tax | Social Security | Medicare | Take-home per year | Take-home per biweekly check | Share of gross |\n|---|---|---|---|---|---|---|\n| $40,000 | $2,620 | $2,480 | $580 | $34,320 | $1,320.00 | 85.8% |\n| $60,000 | $5,020 | $3,720 | $870 | $50,390 | $1,938.08 | 84.0% |\n| $100,000 | $13,170 | $6,200 | $1,450 | $79,180 | $3,045.38 | 79.2% |\n| $150,000 | $24,734 | $9,300 | $2,175 | $113,791 | $4,376.58 | 75.9% |\n\nThe take-home share falls from 85.8% to 75.9% across the table as more taxable income reaches higher brackets. Social Security stops applying once wages reach $184,500. Pre-tax retirement can change the income-tax part of the result: a $10,000 contribution lowers take-home pay by $7,800 in the $100,000 single-filer case. Filing status changes the estimate too. At $60,000, married filing jointly produces $52,570 in annual take-home pay, or $2,021.92 per biweekly check. Head of household at $60,000 produces $51,462 annually and $1,979.31 per biweekly check. Choose the filing status that applies to the estimate you want to see. Married filing separately is not offered. The married filing jointly figures treat the pay you enter as the household's only income."
      },
      {
        "heading": "What This Estimate Leaves Out",
        "body": "The paycheck calculator leaves out taxes, deductions and withholding choices that can change the amount on an actual pay stub.\n\n- State and local income tax.\n- Tax credits, including the child tax credit.\n- Itemized deductions.\n- Health premiums, health savings account (HSA) contributions and other pre-tax items.\n- Extra withholding requested on [Form W-4](https://www.irs.gov/forms-pubs/about-form-w-4).\n- Tips, overtime, senior and qualified business income (QBI) deductions.\n\nThis is an annual-liability estimate using the standard deduction. It does not calculate withholding under [IRS Publication 15-T](https://www.irs.gov/publications/p15t). An employer's actual check can therefore differ from the calculator's per-check figure. The calculator models 0.9% Additional Medicare withholding above $200,000 for every filing status. Final Additional Medicare liability uses different thresholds, including $250,000 for married filing jointly, as explained in [IRS Topic 560](https://www.irs.gov/taxtopics/tc560). A married couple's final liability can therefore differ from the Additional Medicare amount withheld.\n\nThis paycheck calculator is not suited to self-employed or 1099 income, multiple jobs or itemized deductions. For self-employed or 1099 income, use the [self-employment tax calculator](/self-employment-tax/). For multiple jobs or itemized deductions, use the [IRS Tax Withholding Estimator](https://www.irs.gov/individuals/tax-withholding-estimator). State tax, credits or extra W-4 withholding would also change the answer, so treat the result as an estimate rather than personalized withholding advice. Enter your gross pay and filing status in the paycheck calculator above, then compare its result with your pay stub. If the pay is a bonus, use the [bonus paycheck calculator](/paycheck-calculator/bonus-paycheck-calculator/) instead."
      }
    ],
    "faqs": [
      {
        "question": "How much of my paycheck will I keep after taxes?",
        "answer": "At $60,000 a year, a single filer keeps an estimated $50,390 before state tax. That is $1,938.08 per biweekly check, or 84.0% of gross pay. The estimate subtracts federal income tax, Social Security and Medicare. Enter your own pay in the calculator above because filing status and pre-tax retirement contributions can change the result."
      },
      {
        "question": "Is a paycheck calculator accurate?",
        "answer": "It is an estimate of annual federal tax liability and take-home pay under the listed assumptions. It uses the standard deduction and does not calculate an employer's exact withholding under IRS Publication 15-T. State tax, credits and health premiums are also left out. Compare the per-check result with a pay stub if you need to understand a difference."
      },
      {
        "question": "How do I calculate my paycheck manually?",
        "answer": "Start with annual gross pay and subtract pre-tax retirement contributions and the standard deduction to find taxable income. Apply the federal brackets to taxable income band by band. Then subtract federal income tax, Social Security, Medicare and the retirement contribution from gross pay. Divide annual take-home pay by the number of checks in your chosen pay schedule."
      },
      {
        "question": "Does this paycheck calculator include state tax?",
        "answer": "No. The paycheck calculator does not subtract state or local income tax. Its take-home figure is therefore before those taxes. If state or local tax appears on your pay stub, that is one reason the actual net check can be lower than this estimate."
      },
      {
        "question": "Why is my real paycheck different from this estimate?",
        "answer": "Your employer's withholding can differ from this annual-liability estimate. The calculator also leaves out state tax, credits, health premiums and extra W-4 withholding. It does not model tips or overtime deductions. Compare the deduction rows with your pay stub to identify which amounts the estimate leaves out."
      },
      {
        "question": "How does a 401(k) contribution change my take-home pay?",
        "answer": "A pre-tax retirement contribution reduces the income used for federal income tax, while Social Security and Medicare still use gross wages. In the $100,000 single-filer case, a $10,000 contribution lowers federal income tax by $2,200. Take-home pay falls by $7,800 rather than the full contribution amount. Enter your annual contribution to see the change in the calculator."
      },
      {
        "question": "Why does Social Security tax stop on high salaries?",
        "answer": "Social Security tax applies only up to the 2026 wage base of $184,500. The employee rate is 6.2%, so the modeled Social Security tax on a $300,000 salary is $11,439. Medicare still applies to gross wages above the Social Security wage base. The calculator shows both taxes separately in its results."
      },
      {
        "question": "Does a paycheck calculator include Medicare tax?",
        "answer": "Yes. This paycheck calculator subtracts Medicare tax at 1.45% of gross wages. It also models an extra 0.9% withheld on wages above $200,000. Final Additional Medicare liability can use a different threshold for married filing jointly, so that withholding estimate may differ from the final tax."
      },
      {
        "question": "What is my take-home pay in Texas or Florida?",
        "answer": "Your take-home pay is $50,390 a year on a $60,000 salary in Texas or Florida, which comes to $1,938.08 biweekly. State income tax is zero on wages in both states. A single filer using the standard deduction pays $5,020 in federal income tax, $3,720 in Social Security, and $870 in Medicare."
      },
      {
        "question": "Do Washington and Alaska have payroll deductions the calculator misses?",
        "answer": "Yes, separate state payroll program deductions can exist in Washington and Alaska that this calculator does not model. Washington, for example, can withhold for state programs such as paid leave or long-term care, and Alaska can also have separate state payroll deductions. Read your pay stub to see any deductions withheld for those programs."
      }
    ],
    "sources": [
      {
        "label": "IRS Revenue Procedure 2025-32 (2026 inflation adjustments)",
        "url": "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"
      },
      {
        "label": "IRS: Tax inflation adjustments for tax year 2026",
        "url": "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill"
      },
      {
        "label": "IRS Topic no. 751, Social Security and Medicare withholding rates",
        "url": "https://www.irs.gov/taxtopics/tc751"
      },
      {
        "label": "IRS Topic no. 560, Additional Medicare Tax",
        "url": "https://www.irs.gov/taxtopics/tc560"
      }
    ],
    "published": "2026-11-15",
    "updated": "2026-12-09",
    "defaultPreset": {
      "gross": 60000,
      "basis": "annual",
      "frequency": "biweekly",
      "status": "single",
      "pretax": 0
    }
  },
  // Rule of 78 calculator, trend-pass Lane C (2026-11-23). Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-11-23-trend-lane-c-run/drafts/).
  {
    "id": "rule-of-78-calculator",
    "islandId": "rule-of-78-calculator",
    "label": "Rule of 78",
    "navOrder": 66,
    "metaTitle": "Rule of 78 Calculator for Early Loan Payoff Refunds",
    "metaDescription": "Calculate how the Rule of 78 splits loan interest and see how much an early payoff costs compared with the actuarial method on precomputed loans.",
    "targetKeyword": "rule of 78 calculator",
    "h1": "Rule of 78 Calculator",
    "introText": "The Rule of 78 is a method that allocates more of a precomputed loan's finance charge to earlier months using the sum of the digits. This schedule credits interest heavily toward the start of the loan, so paying off early refunds less unearned interest than the actuarial method. On a $15,000 loan at 7% APR over 48 months paid off after 12 payments, the lender keeps $28.65 more in interest under the Rule of 78. Federal law under [15 U.S.C. 1615](https://www.govinfo.gov/content/pkg/USCODE-2024-title15/html/USCODE-2024-title15-chap41-subchapI-partA-sec1615.htm) requires a refund at least as favorable as the actuarial method only for precomputed consumer credit transactions longer than 61 months that were made after September 30, 1993.\n\nIn our internal modeling, we compared the Rule of 78 with the actuarial method on the same loans to see what an early payoff costs. For a $15,000 loan at 7% over 48 months, paying the balance in full after 12 payments yields an unearned interest refund of $1,269.31 under the Rule of 78 compared with $1,297.96 under the actuarial method. That difference leaves $28.65 more with the lender. Enter your own loan in the calculator below, or read the month-by-month table further down, to check these figures.",
    "howItWorks": "A precomputed loan calculates the total finance charge at origination and adds it to the principal before spreading the total across equal monthly installments. The standard monthly installment is calculated using the principal, monthly rate, and number of payments. You can inspect equal monthly installments and standard amortization schedules with our [loan payment calculator](/loan-payment-calculator/). The total finance charge equals the monthly payment multiplied by the number of months minus the principal amount borrowed. When you prepay a precomputed loan, the lender calculates how much of that total finance charge has been earned and how much must be refunded.\n\nThe Rule of 78 weights each payment's interest using the sum of the digits of the loan term. For a loan of n months, the denominator S equals n(n + 1) / 2. On a 12-month loan, S equals 12 + 11 + ... + 1, which totals 78. That calculation gives the rule its name. On a 48-month loan, S equals 1,176. In month j, the lender earns a fraction of the finance charge equal to (n - j + 1) / S. After k payments, the earned interest fraction is k(2n - k + 1) / (n(n + 1)). The refund of unearned interest is the total finance charge minus this earned interest amount.\n\nConsider our baseline example of a $15,000 loan at 7% APR over 48 months with a total finance charge of $2,241.30. In month 1, the Rule of 78 assigns 48 / 1,176 of the total interest, which equals $91.48. Month 48 is credited just $1.91. Under the actuarial method, month 1 interest is $87.50, based on the initial balance multiplied by the monthly rate, while month 48 interest is $2.08. After 12 payments, the Rule of 78 has earned $971.99, or 43.37% of the finance charge, while the actuarial method has earned $943.34, or 42.09%.\n\nThe actuarial method applies each payment first to accumulated interest on the actual remaining balance and then subtracts the remainder from the unpaid principal. The calculator assumes a fixed-rate precomputed loan, level monthly payments, payoff immediately after a scheduled payment, and no additional fees. It does not account for specific contract terms, state-level regulations, or rebate-on-default rules. For terms exceeding 61 months, the calculator displays a notice stating that the result is a formula illustration because federal law restricts this practice on consumer loans.",
    "howItWorksHeading": "How the Rule of 78 Splits Your Interest",
    "sections": [
      {
        "heading": "What Early Payoff Costs Under the Rule of 78",
        "body": "The month-by-month table illustrates the first 12 months of interest credited on a $15,000 loan at 7% APR over 48 months, while the calculator lists every month across the full schedule.\n\n| Month | Rule of 78 interest | Actuarial interest |\n|---|---|---|\n| 1 | $91.48 | $87.50 |\n| 2 | $89.58 | $85.92 |\n| 3 | $87.67 | $84.32 |\n| 4 | $85.76 | $82.72 |\n| 5 | $83.86 | $81.10 |\n| 6 | $81.95 | $79.48 |\n| 7 | $80.05 | $77.85 |\n| 8 | $78.14 | $76.21 |\n| 9 | $76.23 | $74.56 |\n| 10 | $74.33 | $72.90 |\n| 11 | $72.42 | $71.23 |\n| 12 | $70.52 | $69.55 |\n\n| Loan | Total finance charge | Paid off after payment | Extra interest kept |\n|---|---|---|---|\n| $5,000 at 6% over 24 months | $318.47 | 12 | $1.64 |\n| $15,000 at 3% over 48 months | $936.72 | 12 | $5.23 |\n| $15,000 at 7% over 48 months | $2,241.30 | 12 | $28.65 |\n| $15,000 at 7% over 48 months | $2,241.30 | 24 | $26.26 |\n| $15,000 at 7% over 48 months | $2,241.30 | 42 | $3.30 |\n| $15,000 at 7% over 48 months | $2,241.30 | 48 | $0.00 |\n| $25,000 at 8% over 60 months | $5,414.59 | 12 | $88.13 |\n\nThe dollar gap between the two methods is widest during the earlier and middle months of repayment. On the $15,000 loan at 7% over 48 months, the lender keeps $28.65 more after 12 payments and $26.26 more after 24 payments. By payment 42, that extra interest drops to $3.30. By payment 48, both methods have credited the entire finance charge, reducing the difference to $0.00.\n\nLarger loans, higher interest rates, and longer maturities widen the gap in unearned interest. On a $25,000 loan at 8% over 60 months, paying off after 12 payments leaves $88.13 more with the lender under the Rule of 78. Conversely, small loans or lower rates produce small differences. A $5,000 loan at 6% over 24 months paid off at month 12 results in a $1.64 difference, while a $15,000 loan at 3% over 48 months paid off at month 12 costs $5.23 more. As a pure formula illustration, a $30,000 loan at 9% over 72 months paid off after 24 payments would produce a $227.82 difference, but federal law restricts precomputed terms of that length for consumer loans."
      },
      {
        "heading": "Is the Rule of 78 Legal?",
        "body": "Federal law under 15 U.S.C. 1615(b) requires that any refund of interest on a precomputed consumer credit transaction with a term exceeding 61 months consummated after September 30, 1993, must be computed using a method at least as favorable as the actuarial method. This requirement means the Rule of 78 cannot be used to reduce an early payoff refund below the actuarial level on those long-term consumer loans. It is not a blanket ban across all credit transactions.\n\nUnder 15 U.S.C. 1615(a)(1), if a consumer prepays the financed amount in full under any consumer credit transaction, the creditor must promptly refund any unearned portion of the interest charge. This rule applies regardless of whether prepayment occurs through refinancing, consolidation, restructuring, or creditor acceleration. Under 1615(a)(2), no refund is required if the total refund amount is less than $1.\n\nFederal statute 15 U.S.C. 1615(b) does not address terms of 61 months or less, leaving those shorter loans subject to state laws and individual contract provisions. We take no position on state laws governing credit terms. Under 15 U.S.C. 1615(c), a creditor must provide a payoff statement within 5 days of a consumer request detailing the amount needed to prepay in full, including any required refund. A consumer is entitled to one free payoff statement per year."
      },
      {
        "heading": "Who This Is Not For",
        "body": "This calculation does not apply to simple-interest loans. According to the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/whats-the-difference-between-a-simple-interest-rate-and-precomputed-interest-on-an-auto-loan-en-841/), simple interest is far more common for auto loans than precomputed interest. On a simple-interest loan, interest accrues daily or monthly on the actual outstanding balance. Borrowers looking to calculate extra payment savings on a simple-interest auto loan should use our [auto loan early payoff calculator](/auto-loan/early-payoff-calculator/) instead.\n\nThis calculator also does not cover business credit or loans originated outside the United States. Subsection (b) of 15 U.S.C. 1615 covers precomputed consumer credit transactions, and business loans follow rules this page does not cover. \n\nBorrowers who need a formal legal interpretation of an existing financing agreement cannot rely solely on a mathematical model. For a term of 61 months or less, the contract and state law decide. A written payoff statement from the lender shows the refund it will actually give, and 15 U.S.C. 1615(c) entitles you to one free statement each year."
      },
      {
        "heading": "What Would Change Our Answer",
        "body": "A loan contract based on simple interest or the actuarial method will invalidate this comparison. If an agreement does not use precomputed interest, interest is calculated solely on the outstanding principal balance rather than front-loaded via sum-of-the-digits arithmetic. In that case, interest is charged on the actual outstanding balance, so the Rule of 78 split does not apply.\n\nA precomputed consumer loan with a term exceeding 61 months also alters the outcome under federal statute. Loans exceeding 61 months consummated after September 30, 1993, must provide a refund at least as favorable as the actuarial method under 15 U.S.C. 1615(b). Any lender gain shown on such a loan is only a formula illustration.\n\nSpecific state laws or contract terms can also dictate different rebate requirements. Finally, an official payoff statement from the lender showing a different calculated figure supersedes any estimate from this model."
      },
      {
        "heading": "Our Takeaway",
        "body": "Based on our internal modeling, the Rule of 78 accelerates interest charges into the early months of a precomputed loan, reducing the refund of unearned interest when you pay the balance off early. That cost difference ranges from a few dollars on small, short-term loans ($1.64 on a 24-month loan at 6%) to dozens of dollars on larger balances ($28.65 on our 48-month baseline and $88.13 on a 60-month loan at 8%), eventually tapering to $0.00 at the end of the term. Federal law requires an actuarial-or-better refund only for precomputed consumer loans longer than 61 months made after September 30, 1993. To see how your own financing is affected, run your loan terms through the rule of 78 calculator and compare the result against your lender's written payoff statement."
      }
    ],
    "faqs": [
      {
        "question": "What is the Rule of 78?",
        "answer": "The Rule of 78 is a method used on precomputed loans to allocate interest charges across payment periods. It assigns larger shares of interest to early payments based on the sum of the digits of the loan term. This means paying off early refunds less unearned interest than the actuarial method."
      },
      {
        "question": "What is the Rule of 78 formula?",
        "answer": "The formula credits each month with a share of the finance charge equal to the number of months from that month to the end of the loan, divided by the sum of all the month numbers in the term. For an n-month loan, the sum is S = n(n + 1) / 2. Each month j is allocated a fraction of the total finance charge equal to (n - j + 1) / S."
      },
      {
        "question": "Can you show a Rule of 78 example?",
        "answer": "On a $15,000 loan at 7% over 48 months, the total finance charge is $2,241.30. In month 1, the Rule of 78 credits $91.48 of interest, compared with $87.50 under the actuarial method. After 12 payments, paying off the loan yields a $1,269.31 refund under the Rule of 78, leaving the lender with $28.65 more."
      },
      {
        "question": "Is the Rule of 78 legal?",
        "answer": "Federal law under 15 U.S.C. 1615(b) requires an actuarial-or-better refund on precomputed consumer credit transactions longer than 61 months consummated after September 30, 1993. The statute does not address terms of 61 months or less. Individual state laws and credit contracts determine whether it can be used for shorter loans."
      },
      {
        "question": "Does the Rule of 78 apply to car loans?",
        "answer": "It applies only if the auto financing agreement is written as a precomputed interest loan. The CFPB notes that precomputed interest is uncommon on auto loans, while simple interest is far more standard. Simple-interest auto loans calculate interest on the unpaid daily balance rather than using the Rule of 78."
      },
      {
        "question": "How do I find out what my lender will refund if I pay off early?",
        "answer": "You can request an official payoff statement directly from your loan servicer. Under 15 U.S.C. 1615(c), creditors must provide a statement showing the payoff balance and any unearned interest refund within 5 days of your request. Consumers are entitled to receive one such statement each year without charge."
      },
      {
        "question": "How is the Rule of 78 different from simple interest?",
        "answer": "Simple-interest loans charge interest strictly based on the outstanding principal balance as payments are made. Precomputed loans calculate the total finance charge upfront and allocate it across payments using a set formula. With the Rule of 78, more of each early payment goes toward interest, reducing your savings if you prepay."
      },
      {
        "question": "Why does the Rule of 78 refund less when I pay off early?",
        "answer": "The Rule of 78 front-loads interest by crediting larger portions of the total finance charge to earlier months. By the time you pay off the balance, the lender has already recognized more earned interest than under standard amortization. This leaves a smaller remaining unearned interest balance to refund."
      }
    ],
    "sources": [
      {
        "label": "15 U.S.C. 1615, Prohibition on use of \"Rule of 78's\" in connection with mortgage refinancings and other consumer loans (U.S. Government Publishing Office)",
        "url": "https://www.govinfo.gov/content/pkg/USCODE-2024-title15/html/USCODE-2024-title15-chap41-subchapI-partA-sec1615.htm"
      },
      {
        "label": "Consumer Financial Protection Bureau: What's the difference between a simple interest rate and precomputed interest on an auto loan?",
        "url": "https://www.consumerfinance.gov/ask-cfpb/whats-the-difference-between-a-simple-interest-rate-and-precomputed-interest-on-an-auto-loan-en-841/"
      }
    ],
    "published": "2026-11-23",
    "updated": "2026-11-23",
    "defaultPreset": {
      "amount": 15000,
      "aprPct": 7,
      "termMonths": 48,
      "payoffAfter": 12
    }
  },
  // Debt payoff calculator, autocomplete pass (2026-11-25). Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-11-25-autocomplete-run/drafts/).
  {
    "id": "debt-payoff-calculator",
    "islandId": "debt-payoff-calculator",
    "label": "Debt Payoff",
    "navOrder": 67,
    "metaTitle": "Debt Payoff Calculator: Compare Snowball vs Avalanche",
    "metaDescription": "Free debt payoff calculator comparing debt snowball and avalanche strategies. Enter balances, APRs, and extra payments to see dates, interest, and payoff order.",
    "targetKeyword": "debt payoff calculator",
    "h1": "Debt Payoff Calculator",
    "introText": "You can clear all three sample debts totaling $19,500 in 34 months and pay $4,783.63 in total interest using the avalanche method, compared to 91 months and $12,291.39 in interest when paying only minimums. \n\nTo decide which debt to pay first, make minimum payments across every balance, send your extra monthly budget to your target debt, and roll each freed minimum payment into the next balance once an account hits zero. The avalanche strategy targets the balance carrying the highest annual percentage rate (APR), while the snowball method targets the smallest balance first to give faster early wins.\n\nThis calculator starts preloaded with a store card, a credit card, and a personal loan so you can immediately see the three-plan comparison. Replace the rows with your own balances, interest rates, minimum payments, and extra monthly budget to compare your payoff dates.",
    "howItWorks": "In our internal modeling, we compared avalanche, snowball, and minimum-payment schedules across $19,500 in consumer debt with a $200 extra monthly payment to measure the gap in total interest and completion time. The avalanche strategy clears all three balances in 34 months with $4,783.63 in total interest. The snowball strategy clears the debts in 35 months with $5,120.19 in interest, costing $336.56 more. Paying only minimums stretches the repayment period to 91 months and accumulates $12,291.39 in interest, which is $7,507.76 more interest and 57 additional months compared to avalanche.\n\nThe [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/about-us/blog/how-reduce-your-debt) describes the highest interest rate method as focusing extra payments on your costliest balances to reduce total borrowing costs over the long run. In contrast, the CFPB defines the snowball method as paying off your smallest balance first so you eliminate individual obligations sooner. In our preloaded example, the snowball method eliminates the $2,500 store card in month 10, whereas the avalanche method eliminates its first balance (the $6,000 credit card at 27.99% APR) in month 22. Snowball clears its first debt 12 months sooner than avalanche clears its first, which is a faster early win, and it costs $336.56 in additional interest.\n\nThe financial difference between avalanche and snowball depends entirely on your rate spread. When all your debts share the same interest rate, the choice disappears. In our modeling of two debts at an identical 18% APR ($3,000 and $7,000 with a $150 extra payment), both avalanche and snowball finish in exactly 30 months and cost identical interest of $2,464.56. When your smallest balance also happens to carry your highest APR, the two methods follow the exact same payoff order. Modeling a $1,500 balance at 26% APR alongside a $9,000 loan at 9% APR with $100 extra per month produces an identical 35-month timeline, $1,611.43 in total interest, and a month-12 payoff for the first account across both strategies.",
    "howItWorksHeading": "Snowball vs Avalanche on Your Numbers",
    "sections": [
      {
        "heading": "How the Calculator Works",
        "body": "The calculator runs a deterministic month-by-month mathematical simulation to project your payoff dates across all open accounts. Each month, the engine adds interest to every active account by multiplying the current balance by its APR divided by 12. Next, it subtracts the required minimum payment from each account, capping that payment at the remaining balance. Finally, the tool sums your original minimum payments, your extra monthly payment, and any month-one lump sum into a unified monthly budget, directing every unallocated dollar to your target debt before spilling excess funds down the order.\n\nRolling payments forward is the core mechanism that speeds up both strategies. When you fully pay off an account, that account's required minimum payment does not disappear from your budget. Instead, the engine automatically rolls that freed payment into the extra payment pool for the next debt in line. If a lender sets a minimum payment that falls below the account's monthly accrued interest, the calculator warns you that the balance is not shrinking on that minimum alone. For an individual account payoff or detailed amortization steps, use our [credit card payoff calculator](/credit-card-payoff/) to evaluate single-card minimums.\n\nThe model assumes fixed interest rates, on-time payments, no new charges or penalties, and consistent monthly funding throughout the payoff timeline. If you are deciding between paying accounts individually or replacing them with a single personal loan, our [debt consolidation calculator](/debt-consolidation-calculator/) evaluates taking out one new loan rather than ordering payments across existing accounts."
      },
      {
        "heading": "Worked Example: Three Debts and $200 Extra",
        "body": "To see the math in action, examine the baseline scenario preloaded into the calculator. This profile includes three common consumer obligations totaling $19,500 in principal and $515 in base minimum payments. Adding $200 per month raises the total monthly debt budget to $715.\n\n| Debt Name | Starting Balance | APR | Minimum Monthly Payment |\n| :--- | :--- | :--- | :--- |\n| Store card | $2,500 | 19.99% | $75 |\n| Credit card | $6,000 | 27.99% | $160 |\n| Personal loan | $11,000 | 11.00% | $280 |\n\nHere is how the three strategies perform when handling these balances:\n\n| Payoff Strategy | Debt-Free Timeline | Total Interest Paid | Total Amount Paid | Account Payoff Order |\n| :--- | :--- | :--- | :--- | :--- |\n| Avalanche | 34 months | $4,783.63 | $24,283.63 | Credit card (mo. 22), Store card (mo. 26), Personal loan (mo. 34) |\n| Snowball | 35 months | $5,120.19 | $24,620.19 | Store card (mo. 10), Credit card (mo. 27), Personal loan (mo. 35) |\n| Minimums Only | 91 months | $12,291.39 | $31,791.39 | Personal loan (mo. 49), Store card (mo. 50), Credit card (mo. 91) |\n\nAvalanche minimizes total interest charges whenever interest rates differ across accounts, while snowball costs slightly more in exchange for faster early eliminations. With equal interest rates or when your smallest balance also carries your highest rate, the choice between the two methods produces identical costs. This payoff ordering applies to unsecured debts and installment loans that you can prepay without penalty. Our recommendation would change if an account carries a prepayment penalty, if you have access to a 0% promotional rate, or if you hold only a single account.\n\nThis multi-debt calculator is not intended for someone carrying only one balance, who should use the credit card payoff calculator instead. It is also not suitable for debts with active 0% promotional periods that should not be prioritized ahead of high-interest accounts."
      }
    ],
    "faqs": [
      {
        "question": "Which debt should I pay off first?",
        "answer": "Pay off the debt with the highest APR first if you want to pay the least total interest, which is the avalanche method. Choose your smallest balance first if you want faster early wins, which is the snowball method. Regardless of strategy, always make minimum payments on all other accounts."
      },
      {
        "question": "How long will it take to pay off all my debts?",
        "answer": "Payoff time depends on your total balances, interest rates, and extra payments. In our baseline $19,500 example, paying only minimums takes 91 months. Adding $200 extra per month cuts that timeline to 34 months under avalanche and 35 months under snowball, saving nearly five years of payments."
      },
      {
        "question": "Does adding a lump sum payment speed up debt payoff?",
        "answer": "Applying a lump sum immediately reduces principal, lowering monthly interest accrual across all remaining months. In our model, adding a $2,000 month-one lump sum to the sample debts reduces avalanche repayment from 34 to 30 months and drops total interest from $4,783.63 to $3,323.03, saving $1,460.60 in interest."
      },
      {
        "question": "Can I use this calculator for biweekly payments?",
        "answer": "The calculator runs on monthly cycles, but you can approximate biweekly payments by adjusting your extra monthly input. Because 26 biweekly half-payments equal 13 full payments per year, divide your total monthly debt payment by 12 and enter that figure as your extra monthly payment to simulate the extra annual payment."
      },
      {
        "question": "Can I include a car loan, student loan, or HELOC?",
        "answer": "Yes, you can include any debt that has a fixed balance, an APR, and a monthly minimum payment. Keep in mind that car loans and home equity lines of credit are secured by collateral, and some installment loans carry prepayment penalties that alter the financial advantage of accelerating payoff."
      },
      {
        "question": "Why might my lender's payoff date differ from this calculator?",
        "answer": "Some lenders add interest daily, while this calculator adds it monthly using APR divided by 12. Differences also occur if your APR is variable, if the lender charges account maintenance fees, or if your actual payment dates vary from month to month."
      },
      {
        "question": "Can I track debt payoff in Excel or Google Sheets?",
        "answer": "You can replicate this logic in a spreadsheet by creating a row for each month and tracking interest, minimums, extra payments, and rolling balances across columns. This calculator runs those monthly allocation loops automatically, showing instant comparison totals without requiring manual formula maintenance or schedule rebuilding."
      },
      {
        "question": "Should I pay off debt or invest extra cash?",
        "answer": "Compare your guaranteed debt interest rate against your expected after-tax investment return. Read our guide on whether to [pay off debt or invest](/guides/pay-off-debt-or-invest/) to evaluate your options."
      }
    ],
    "sources": [
      {
        "label": "Consumer Financial Protection Bureau: How to reduce your debt",
        "url": "https://www.consumerfinance.gov/about-us/blog/how-reduce-your-debt"
      }
    ],
    "published": "2026-11-25",
    "updated": "2026-11-25",
    "defaultPreset": {
      "debts": [
        {
          "name": "Store card",
          "balance": 2500,
          "aprPct": 19.99,
          "minPayment": 75
        },
        {
          "name": "Credit card",
          "balance": 6000,
          "aprPct": 27.99,
          "minPayment": 160
        },
        {
          "name": "Personal loan",
          "balance": 11000,
          "aprPct": 11,
          "minPayment": 280
        }
      ],
      "extraMonthly": 200,
      "lumpSum": 0
    }
  },
  // fers-retirement-calculator, autocomplete pass (2026-12-02). Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/run-2026-12-02-autocomplete/drafts/).
  {
    "id": "fers-retirement-calculator",
    "islandId": "fers-retirement-calculator",
    "label": "FERS Retirement",
    "navOrder": 80,
    "metaTitle": "FERS Retirement Calculator: Estimate Your Pension",
    "metaDescription": "Calculate your FERS basic annuity pension, high-3 average salary, survivor reductions, and the FERS annuity supplement using official OPM rules.",
    "targetKeyword": "fers retirement calculator",
    "h1": "FERS Retirement Calculator: Estimate Your Pension",
    "introText": "Your Federal Employees Retirement System (FERS) basic annuity equals 1 percent of your high-3 average salary for each year of creditable service, rising to 1.1 percent if you retire at age 62 or older with at least 20 years of service. On a $90,000 high-3 average salary with 30 years of creditable service, the change from 1% to 1.1% increases the modeled annual gross pension from $27,000 at age 61 to $29,700 at age 62, a $2,700 annual difference.\n\nIn our internal calculation, we applied the Office of Personnel Management (OPM) FERS formula to the modeled scenarios. Your modeled FERS income can also change with a survivor election or, if eligible before age 62, an annuity supplement.\n\nThe 1.1 percent multiplier applies only when you retire at age 62 or older with at least 20 years of service. Retiring at age 61 with 30 years of service, or at age 62 with 19 years and 11 months, leaves the multiplier at 1 percent.",
    "howItWorks": "Our internal calculation shows how the age 62 threshold changes the modeled annual FERS annuity. With the same high-3 and service years, the 1.1 percent multiplier at age 62 with at least 20 years yields a basic annuity 10 percent higher than the 1 percent calculation at age 61. If you retire before age 62, check whether you meet immediate, voluntary, age-unreduced criteria, such as MRA with 30 years or age 60 with 20 years, for supplement eligibility.\n\nThis guidance applies specifically to civilian FERS employees considering immediate voluntary retirement, excluding disability cases, special law enforcement provisions, and CSRS personnel. The calculator result is an estimate; the official figure comes from OPM.\n\nCivilian FERS non-disability immediate voluntary retirement under standard statutory provisions.\n\nOPM revisions to the multiplier, age or service thresholds, survivor reductions, or supplement formula.",
    "howItWorksHeading": "Our Takeaway on Timing Your FERS Retirement",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Your FERS Pension Estimate and Scenarios",
        "body": "Your FERS basic annuity is calculated from high-3 average basic pay, creditable service, and the applicable multiplier. In our internal calculation, we applied the OPM FERS formula to modeled high-3, service, age, and survivor-election inputs to calculate gross annuities. For the modeled $90,000 high-3, the multiplier changes from 1 percent to 1.1 percent at age 62 if the employee has at least 20 years of service.\n\nConsider an employee retiring with 30 years of creditable service and a $90,000 high-3 average salary. Retiring at age 60 or age 61 yields an unreduced gross pension of $27,000 annually, or $2,250 per month, calculated at the standard 1 percent rate. Waiting until age 62 shifts the calculation to 1.1 percent, raising the gross pension to $29,700 annually, or $2,475 per month. That is a $2,700 difference in modeled annual annuity. With a 50 percent survivor election, the modeled annuity drops by 10 percent to $26,730 annually ($2,227.50 per month). A partial 25 percent survivor annuity reduces the payout by 5 percent to $28,215 annually ($2,351.25 per month).\n\nThe following counterexample shows the effect of the age and service thresholds. An employee who separates at age 62 with 19 years and 11 months of service receives a 1 percent multiplier, producing a gross pension of $17,925 per year ($1,493.75 monthly) on a $90,000 high-3. At the same $90,000 high-3, reaching exactly 20 years of service at age 62 applies the 1.1 percent multiplier and yields $19,800 per year ($1,650 monthly). That single month of additional service produces an ongoing pension increase of $1,875 per year. If an employee separates under an immediate MRA+10 provision at age 57 with 10 years of service, the gross pension of $9,000 is reduced by 5 percent for every year the employee is under age 62 (a 25 percent total reduction of $2,250), leaving an annual pension of $6,750 ($562.50 monthly).\n\nModeled FERS Basic Annuity Scenarios ($90,000 High-3 Salary)\n\n| Retirement Scenario | Retirement Age | Service Length | Applicable Multiplier | Gross Annual Pension | Gross Monthly Pension | Monthly Supplement |\n| --- | --- | --- | --- | --- | --- | --- |\n| Standard Unreduced | Age 60 | 30 Years | 1.0 Percent | $27,000 | $2,250.00 | $1,800.00 (assuming $2,400 Social Security estimate) |\n| Pre-62 Benchmark | Age 61 | 30 Years | 1.0 Percent | $27,000 | $2,250.00 | $1,800.00 (assuming $2,400 Social Security estimate) |\n| Enhanced Multiplier | Age 62 | 30 Years | 1.1 Percent | $29,700 | $2,475.00 | $0.00 |\n| Survivor Option (25%) | Age 62 | 30 Years | 1.1 Percent (5% Red.) | $28,215 | $2,351.25 | $0.00 |\n| Survivor Option (50%) | Age 62 | 30 Years | 1.1 Percent (10% Red.) | $26,730 | $2,227.50 | $0.00 |\n| Threshold Miss (19y 11m) | Age 62 | 19y 11m | 1.0 Percent | $17,925 | $1,493.75 | $0.00 |\n| Threshold Hit (20y Exact) | Age 62 | 20 Years | 1.1 Percent | $19,800 | $1,650.00 | $0.00 |\n| Early MRA+10 (Age 57) | Age 57 | 10 Years | 1.0% (25% Early Red.) | $6,750 | $562.50 | $0.00 |\n| No Immediate Annuity | Age 55 | 20 Years | 1.0 Percent (No Immediate Annuity) | $0 (no immediate annuity at 55) | $0.00 | $0.00 |"
      },
      {
        "heading": "How the FERS Basic Annuity Is Calculated",
        "body": "The [Office of Personnel Management](https://www.opm.gov/retirement-center/fers-information/computation/) gives the formula for non-disability FERS basic annuities. The formula multiplies your high-3 average salary by your creditable service years and by your statutory pension multiplier. OPM defines high-3 as the highest average basic pay earned during any 3 consecutive years of service.\n\nYour high-3 average pay represents the highest average basic pay earned during any 3 consecutive years of service. OPM says the high-3 period is usually the final three years of service.\n\nOPM adds periods of creditable service to determine service length. When OPM computes your total service time, it tallies total years and months, dropping any remaining fractional month from the final calculation.\n\n- Standard Multiplier: 1.0 percent per year of service for employees retiring before age 62, or at age 62 and older with less than 20 years of service.\n- Enhanced Multiplier: 1.1 percent per year of service for employees who retire at age 62 or older with at least 20 full years of creditable service.\n- High-3 Base: The highest average basic pay earned during any 3 consecutive years of service.\n- Service Rounding: Add creditable service periods and drop any remaining fractional month."
      },
      {
        "heading": "Survivor Elections and Annuity Reductions",
        "body": "Selecting a survivor annuity reduces your FERS basic annuity. OPM lists a 10 percent annuity reduction for the 50 percent survivor option and a 5 percent reduction for the 25 percent option.\n\nUnder the maximum 50 percent survivor annuity election, your gross annual pension is reduced by exactly 10 percent. For a retiree with a $29,700 unreduced pension, the 10 percent reduction equals $2,970 per year, yielding a net gross annuity of $26,730.\n\nUnder the partial 25 percent survivor annuity election, your gross annual pension is reduced by exactly 5 percent. For that same $29,700 pension, the 5 percent reduction equals $1,485 per year, resulting in a modeled annual annuity of $28,215."
      },
      {
        "heading": "FERS Annuity Supplement Before 62",
        "body": "The FERS annuity supplement is calculated using a Social Security benefit estimate and FERS service. The supplement ends at the earlier of the month before Social Security entitlement or the month you turn 62. The supplement is available only to employees who retire under immediate, voluntary, age-unreduced provisions, such as reaching your Minimum Retirement Age (MRA) with 30 years of service, or retiring at age 60 with 20 years of service.\n\nOPM calculates the supplement by estimating what your full Social Security benefit would be at age 62 based on a 40-year career, and then multiplying that estimate by your actual FERS service divided by 40. For example, if your calculated [Social Security estimate](/retirement/social-security-retirement-calculator/) at age 62 is $2,400 per month, and you completed 30 years of creditable civilian service under FERS, your monthly supplement equals $2,400 multiplied by 30/40 (0.75), yielding $1,800 per month. If you completed 20 years of service, the supplement equals $2,400 multiplied by 20/40 (0.50), or $1,200 per month.\n\nThe FERS annuity supplement is subject to the Social Security earnings test. The supplement is reduced by $1 for every $2 of earnings above the annual limit. The supplement ends at the earlier of the month before Social Security entitlement or the month you turn 62. Deferred, disability, and MRA+10 retirees are not eligible for the supplement."
      },
      {
        "heading": "Minimum Retirement Age by Birth Year and Immediate Retirement Rules",
        "body": "Some immediate FERS retirement combinations depend on the Minimum Retirement Age (MRA), which varies by birth year. An immediate annuity begins within 30 days after you separate from federal service. The listed FERS MRA thresholds range from age 55 to age 57.\n\nWorkers born between 1953 and 1964 have an MRA of 56. The age requirements then step up by two months for each subsequent birth year from 1965 through 1969. Anyone born in 1970 or later reaches their MRA at age 57. At MRA, the listed immediate retirement pathways also require qualifying years of service.\n\nOPM lists age and service combinations for immediate retirement, including unreduced and MRA+10 reduced annuities.\n\n- MRA with 30 Years: Immediate, unreduced basic annuity plus eligibility for the FERS annuity supplement.\n- Age 60 with 20 Years: Immediate, unreduced basic annuity plus eligibility for the FERS annuity supplement.\n- Age 62 with 5 Years: Immediate, unreduced basic annuity. If service reaches 20 years, the 1.1 percent multiplier applies.\n- MRA with 10 Years (MRA+10): Immediate annuity subject to a 5 percent reduction per year under age 62. You can postpone receipt to reduce or eliminate the penalty.\n- Other listed immediate-retirement combinations include age 50 with 20 years for early optional or discontinued-service retirement, and any age with 25 years for listed special groups.\n\nOPM Minimum Retirement Age (MRA) Schedule by Birth Year\n\n| Year of Birth | Minimum Retirement Age (MRA) |\n| --- | --- |\n| Before 1948 | 55 Years |\n| 1948 | 55 Years, 2 Months |\n| 1949 | 55 Years, 4 Months |\n| 1950 | 55 Years, 6 Months |\n| 1951 | 55 Years, 8 Months |\n| 1952 | 55 Years, 10 Months |\n| 1953 to 1964 | 56 Years |\n| 1965 | 56 Years, 2 Months |\n| 1966 | 56 Years, 4 Months |\n| 1967 | 56 Years, 6 Months |\n| 1968 | 56 Years, 8 Months |\n| 1969 | 56 Years, 10 Months |\n| 1970 or Later | 57 Years |"
      },
      {
        "heading": "Common Mistakes in Federal Retirement Planning",
        "body": "FERS, CSRS, and military retirement use different pension rules. The standard civilian FERS rates are 1.0 percent and, when age and service thresholds are met, 1.1 percent. Use the civilian FERS multiplier when estimating a civilian FERS annuity.\n\nAnother distinction involves cost-of-living adjustments (COLAs). Under standard FERS rules, regular retirees do not receive annual COLAs on their basic annuity until they turn age 62. A standard FERS retiree at age 57 under MRA+30 is not eligible for a FERS annuity COLA until age 62. For related context, see [Social Security COLA](/guides/2027-social-security-cola/); OPM states that standard FERS retirees under 62 are not eligible for annuity COLAs.\n\nHaving 10 or 20 years of service alone does not establish eligibility for the FERS annuity supplement. Deferred retirees are not eligible for the FERS annuity supplement. A deferred retiree is not eligible for the FERS annuity supplement."
      }
    ],
    "faqs": [
      {
        "question": "What is the formula for a federal FERS pension?",
        "answer": "The basic annuity formula multiplies your high-3 average salary by your years of creditable service, multiplied by your statutory multiplier. The multiplier is 1.0 percent for most retirees, but increases to 1.1 percent if you retire at age 62 or older with 20 or more years of service."
      },
      {
        "question": "What counts toward my high-3 average salary?",
        "answer": "Your high-3 average salary is the highest average basic pay earned during any 3 consecutive years of service. OPM describes the measure as average basic pay."
      },
      {
        "question": "Do FERS retirees receive annual COLAs before age 62?",
        "answer": "Standard FERS retirees do not receive annual cost-of-living adjustments on their basic annuity until they reach age 62. OPM lists exceptions for certain special-provision retirees, qualifying disability retirees, and annuities with a CSRS-computed portion."
      },
      {
        "question": "How much does a survivor annuity reduce my FERS pension?",
        "answer": "Electing a full 50 percent survivor annuity reduces your gross pension by 10 percent. Electing a partial 25 percent survivor annuity reduces your gross pension by 5 percent."
      },
      {
        "question": "Who qualifies for the FERS annuity supplement?",
        "answer": "You qualify for the supplement if you retire under an immediate, unreduced voluntary retirement provision before age 62, such as MRA with 30 years of service or age 60 with 20 years of service. Retirees taking deferred retirement, disability retirement, or MRA+10 early retirement are not eligible."
      },
      {
        "question": "How does FERS differ from a military retirement pension?",
        "answer": "Standard FERS civilian calculations use a 1.0 percent or 1.1 percent multiplier per year of service; military retirement pay uses a different formula, covered by the [military retirement calculator](/retirement/military-retirement-calculator/). For eligible retirees, the FERS annuity supplement is calculated using a Social Security benefit estimate and FERS service."
      }
    ],
    "sources": [
      {
        "label": "U.S. Office of Personnel Management: FERS computation",
        "url": "https://www.opm.gov/retirement-center/fers-information/computation/"
      },
      {
        "label": "U.S. Office of Personnel Management: FERS types of retirement and annuity supplement",
        "url": "https://www.opm.gov/retirement-center/fers-information/types-of-retirement/"
      }
    ],
    "published": "2026-12-02",
    "updated": "2026-12-02",
    "defaultPreset": {
      "high3": 90000,
      "serviceYears": 30,
      "serviceMonths": 0,
      "retireAge": 60,
      "birthYear": 1966,
      "survivor": 0,
      "ssEstimateAt62": 2400
    }
  },
  // monte-carlo-retirement-calculator, autocomplete pass (2026-12-02). Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/run-2026-12-02-autocomplete/drafts/).
  {
    "id": "monte-carlo-retirement-calculator",
    "islandId": "monte-carlo-retirement-calculator",
    "label": "Monte Carlo Retirement",
    "navOrder": 81,
    "metaTitle": "Monte Carlo Retirement Calculator: Chance Your Money Lasts",
    "metaDescription": "Test your retirement plan across 2,000 simulated market paths. See how sequence risk and volatility affect your portfolio beyond straight-line math.",
    "targetKeyword": "monte carlo retirement calculator",
    "h1": "Monte Carlo Retirement Calculator: Chance Your Money Lasts",
    "introText": "A Monte Carlo retirement calculator shows the share of simulated market paths where your portfolio balance stays above zero, which drops to 62.0% in our internal modeling of a 30-year plan with $1,000,000 and 12% volatility even though a straight-line 6% return leaves $1,056,555.\n\nAt The Modern Wallet, we show the math, name what moves it, and explain the tradeoff across retirement horizons.\n\nTesting your savings against thousands of volatile paths reveals whether a single bad run of early market years will drain your nest egg before you finish spending.",
    "howItWorks": "Based on our internal modeling across 2,000 simulated paths, a plan that succeeds under a fixed 6% return can still fail nearly 40% of the time once 12% portfolio volatility is introduced. Relying entirely on a straight-line projection leaves your retirement exposed to sequence-of-returns risk, where bad market timing early in retirement permanently exhausts your capital.\n\nUse simulated success rates as a stress-testing gauge rather than an absolute guarantee. If your plan falls below an acceptable survival threshold, adjust your initial withdrawal downward, reduce equity volatility, or establish a cash reserve before entering retirement.\n\nResults apply to a $1,000,000 starting portfolio, $40,000 initial withdrawal indexed to 3% annual inflation, 6% mean return, 12% volatility, and a 30-year horizon using seed 20261202 across 2,000 trials.\n\nThe verdict and survival rate would shift significantly with altered asset allocation volatility, dynamic spending cutbacks during bear markets, lower initial withdrawal rates, or the inclusion of investment fees and taxes.",
    "howItWorksHeading": "Our Takeaway",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Your Simulated Chance the Money Lasts",
        "body": "Your simulated success rate represents the exact proportion of tested return sequences where your balance remains positive through your final year of retirement.\n\nIn our internal modeling, we ran 2,000 simulated paths using seed 20261202, a $1,000,000 starting balance, a $40,000 initial withdrawal grown annually by 3% inflation, a 6% arithmetic mean return, and 30 retirement years. The straight-line projection leaves a balance of $1,056,555, but testing the exact same average return under market volatility paints a completely different picture.\n\nAt 12% annual volatility, the modeled success rate reaches only 62.0%, leaving a median 50th percentile ending balance of $399,172 and a 10th percentile balance of $0. When we lowered volatility to 8%, the success rate climbed to 76.9% with a median ending balance of $773,448. Conversely, increasing volatility to 18% caused the success rate to plummet to 48.4%, where more than half of the simulated paths ran out of money before year 30.\n\nOur modeling also produced a stark counterexample: if you increase your first-year withdrawal to $60,000 under a higher 7% average return with 20% volatility, the plan succeeds in only 25.45% of paths. Meanwhile, the straight-line model shows your money running out in year 26.\n\nModeled Success Rates and Ending Balances Across Volatility Scenarios ($1M Starting, $40k Starting Withdrawal, 6% Return, 3% Inflation, 30 Years)\n\n| Annual Volatility | Success Rate | 10th Percentile Balance | Median (50th) Balance | 90th Percentile Balance | Straight-Line Ending Balance |\n| --- | --- | --- | --- | --- | --- |\n| 0% (Fixed Return) | 100.0% | $1,056,555 | $1,056,555 | $1,056,555 | $1,056,555 |\n| 8% Volatility | 76.9% | $0 | $773,448 | $2,966,548 | $1,056,555 |\n| 12% Volatility | 62.0% | $0 | $399,172 | $3,938,732 | $1,056,555 |\n| 18% Volatility | 48.4% | $0 | $0 | $4,862,807 | $1,056,555 |\n| 20% Vol ($60k withdraw, 7% return) | 25.5% | $0 | $0 | $3,425,317 | $0 (depleted yr 26) |"
      },
      {
        "heading": "What a Monte Carlo Simulation Does",
        "body": "A Monte Carlo simulation tests thousands of possible financial futures by applying randomized annual returns rather than assuming markets produce identical gains each year.\n\nTraditional financial tools calculate growth by compounding a constant percentage year after year. A randomized engine samples returns based on your targeted mean return and standard deviation, assembling thousands of distinct multi-decade sequences.\n\nOur simulation runs 2,000 distinct trials using a seeded pseudo-random number generator and Box-Muller normal transforms to generate annual log-normal returns. Each trial begins with your starting capital, subtracts your inflation-adjusted spending at the start of the year, applies that specific year's randomized market performance, and carries the remaining balance into the next cycle.\n\nSuccess is defined strictly as maintaining a portfolio balance greater than zero at the conclusion of your final retirement year. If a path reaches zero in year 18 or year 29, that trial counts as a failure. Examining the distribution of ending balances reveals not just whether you survive, but the wide dispersion between worst-case and best-case outcomes.\n\n- Generates 2,000 independent return sequences based on chosen mean return and volatility parameters.\n- Applies withdrawals at the start of each year and indexes them annually to inflation.\n- Calculates the exact percentage of completed paths that finish with positive net capital.\n- Ranks ending portfolio balances into percentiles to demonstrate the full range of potential outcomes."
      },
      {
        "heading": "Assumptions You Control",
        "body": "The accuracy of your simulation depends heavily on selecting realistic inputs for portfolio volatility, inflation, spending rates, and retirement duration.\n\nYour expected annual return represents the long-term arithmetic mean you anticipate earning across your entire asset base before adjusting for inflation. Volatility, measured as annual standard deviation, reflects how widely your returns scatter around that average.\n\nYour withdrawal rate dictates the starting dollar amount pulled from savings during your first year of retirement. Pairing our simulation with a dedicated [withdrawal calculator](/investing/withdrawal-calculator/) lets you examine how fixed spending schedules interact with fluctuating returns. Setting your annual inflation rate ensures each subsequent withdrawal increases in nominal terms, matching the rising cost of living.\n\nRetirement horizon is the final critical lever. A shorter retirement horizon requires enduring fewer market cycles than an extended retirement."
      },
      {
        "heading": "Monte Carlo Versus a Straight-Line Projection",
        "body": "Sequence-of-returns risk explains why two retirees with identical average returns can experience entirely opposite financial outcomes.\n\nWhen you make regular withdrawals from an investment portfolio, the timing of market downturns matters just as much as the overall average rate of return.\n\nStraight-line retirement calculations completely ignore sequence risk by assuming returns arrive smoothly every twelve months. A straight-line benchmark shows [how long $1 million lasts](/guides/how-long-will-1-million-last-in-retirement/) under a fixed return, but early downturns can shorten portfolio longevity.\n\nIn our modeled scenarios, paths sharing the same 6% expected return end with vastly different balances depending on return order. When negative returns hit early during withdrawals, the portfolio depletes much faster than when downturns occur later in retirement."
      },
      {
        "heading": "Limits of the Model",
        "body": "While Monte Carlo modeling provides critical perspective on volatility, it relies on theoretical assumptions that do not fully capture real-world financial conditions.\n\nOur mathematical engine models returns using log-normal distributions with independent annual draws, but real financial markets exhibit fat tails. Additionally, the model assumes independent annual returns.\n\nThe model also assumes constant, mechanical spending that blindly adjusts for inflation regardless of market performance. In practice, flexible spending rules during downturns would change the modeled results.\n\nFinally, this baseline model does not deduct taxes or fees.\n\n- Assumes standard log-normal distributions that understate real-world fat-tail market crashes.\n- Treats annual returns as independent events.\n- Assumes rigid inflation-adjusted withdrawals rather than dynamic real-world spending cuts.\n- Excludes taxes and fees."
      }
    ],
    "faqs": [
      {
        "question": "What is a good success rate on a Monte Carlo retirement calculator?",
        "answer": "There is no universal success rate threshold that fits every retirement plan. The simulated rate is a tool to see sequence risk rather than a prediction, and plans that only succeed under fixed returns may warrant a lower withdrawal or an added buffer."
      },
      {
        "question": "Why does my result change every time I run a simulation?",
        "answer": "Unless a simulation uses a fixed random seed, each run draws a fresh sequence of randomized annual returns, causing the success rate to vary by a few percentage points. Our internal modeling locks in seed 20261202 across 2,000 trials to guarantee repeatable and testable figures."
      },
      {
        "question": "How does this differ from the standard retirement hub calculator?",
        "answer": "The standard calculator on our retirement hub uses a straight-line deterministic formula that assumes an identical return every single year. This Monte Carlo model injects annual standard deviation to simulate real market volatility, revealing the sequence risk that fixed-rate calculators overlook."
      },
      {
        "question": "Does this Monte Carlo calculator factor in taxes and investment fees?",
        "answer": "No, the baseline simulation operates on gross nominal returns and does not deduct taxes or fees. To account for fees and taxes, you can manually lower your expected return input or increase your annual withdrawal figure."
      }
    ],
    "published": "2026-12-02",
    "updated": "2026-12-02",
    "defaultPreset": {
      "balance": 1000000,
      "withdrawal": 40000,
      "meanPct": 6,
      "volPct": 12,
      "inflationPct": 3,
      "years": 30
    }
  },
  // retirement-countdown-calculator, autocomplete pass (2026-12-02). Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/run-2026-12-02-autocomplete/drafts/).
  {
    "id": "retirement-countdown-calculator",
    "islandId": "retirement-countdown-calculator",
    "label": "Retirement Countdown",
    "navOrder": 82,
    "metaTitle": "Retirement Countdown Calculator: Days Until You Retire",
    "metaDescription": "Calculate the exact days, weeks, months, and weekdays until your retirement date. Free retirement countdown calculator with no signup or financial assumptions.",
    "targetKeyword": "retirement countdown calculator",
    "h1": "Retirement Countdown Calculator: Days Until You Retire",
    "introText": "From December 2, 2026, a target retirement date of June 15, 2040 is exactly 4,944 calendar days away, which equals 706 weeks and 2 days, or 3,532 weekdays.\n\nAt The Modern Wallet, we show the math, name what moves it, and explain the tradeoffs.\n\nA retirement countdown calculator measures pure calendar duration without forcing assumptions about investment returns, inflation rates, or market swings. When you set a target date, you need an exact measure of the time remaining on the clock. Tracking your timeline across distinct units like calendar days, full work weeks, and weekdays gives you an exact count of the time remaining until your chosen date.",
    "howItWorks": "A retirement countdown calculator answers the logistical question of how much time remains on your working calendar, but it cannot answer whether your savings are sufficient to support you. Knowing that you have 4,944 days or 3,532 working weekdays left gives you a structured timeline to plan your career exit and complete necessary administrative filings. Pair the countdown with a savings readiness check before fixing a date.\n\nCalendar calculations assume standard seven-day weeks and five-day Monday through Friday working weeks without subtracting employer holidays or accrued personal leave balances.",
    "howItWorksHeading": "Our Takeaway",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Days Until Your Retirement Date",
        "body": "Your retirement countdown depends on precise calendar math between today and your planned separation date. Date arithmetic calculates the difference in elapsed Coordinated Universal Time (UTC) days, splits that span into full calendar weeks, and isolates working weekdays from Monday through Friday.\n\nIn our internal calculation, we applied date arithmetic across multiple retirement target dates starting from a baseline date of December 2, 2026. For an individual born on June 15, 1975 who plans to retire at age 65 on June 15, 2040, the countdown stands at 4,944 calendar days. That total breaks down into 706 full weeks plus 2 extra days, representing 3,532 Monday through Friday weekdays. For a nearer milestone like a leap day retirement on February 29, 2028, the span is 454 calendar days, 64 weeks and 6 days, or 324 weekdays.\n\nThe counterexample to standard forward counting occurs when a user enters a target date that has already passed or matches the current day. If you enter January 1, 2020 or December 2, 2026, our calculator shows 0 days, 0 weeks, and 0 weekdays rather than displaying negative digits or throwing a processing error.\n\nModeled Retirement Countdown Scenarios from December 2, 2026\n\n| Scenario Description | Target Date | Calendar Days | Full Weeks | Extra Days | Weekdays |\n| --- | --- | --- | --- | --- | --- |\n| Age 65 Target (Born June 15, 1975) | 2040-06-15 | 4,944 | 706 | 2 | 3,532 |\n| Leap Day Milestone Target | 2028-02-29 | 454 | 64 | 6 | 324 |\n| Age 62 Target (Born February 29, 1968; Rolls to Non-Leap) | 2030-03-01 | 1,185 | 169 | 2 | 847 |\n| Short-Horizon Target (One Week Ahead) | 2026-12-09 | 7 | 1 | 0 | 5 |\n| Same Day Target (Today) | 2026-12-02 | 0 | 0 | 0 | 0 |\n| Past Milestone Boundary Check | 2020-01-01 | 0 | 0 | 0 | 0 |"
      },
      {
        "heading": "How the Countdown Is Counted",
        "body": "Calendar duration counts the total elapsed days from the start of the current date to the start of your retirement date. This calculation provides the total span of life days remaining before your planned retirement begins. It treats every calendar day equally, including weekends, statutory federal holidays, and personal vacation days.\n\nWeekday counts filter that continuous calendar timeline to isolate Monday through Friday blocks. Weekdays represent Monday through Friday dates over the interval. Over a 4,944-day span, exactly 1,412 days fall on Saturdays and Sundays, leaving 3,532 working weekdays. This distinction helps you separate non-working weekend rest periods from the days you must dedicate to professional responsibilities.\n\nOur calculation does not automatically subtract public holidays, accrued sick leave, or floating personal paid time off. Employer holiday and leave schedules are not subtracted by the model. You can mentally subtract your accumulated paid leave days from the weekday figure to find your final day on the job.\n\n- Calendar days count every midnight that passes between today and the target retirement morning.\n- Weekdays include only Monday, Tuesday, Wednesday, Thursday, and Friday intervals.\n- Holidays and employer leave remain included in weekday counts unless manually subtracted.\n- Leap years add a 366th day to the calendar count during February cycles, which the algorithm accounts for automatically."
      },
      {
        "heading": "Choosing Your Retirement Date",
        "body": "Selecting a retirement date involves balancing personal career goals, benefits timing, and institutional vesting rules. Many individuals align their departure conditionally with age-based milestone dates, such as age 62 or age 65. Others target age 67 or their full retirement age.\n\nLeap day birth dates introduce unique edge cases in date arithmetic. For someone born on February 29, 1968 reaching age 62 in a non-leap year like 2030, the anniversary date automatically rolls forward to March 1, 2030. When modeling an upcoming leap year target, such as February 29, 2028, the 454-day count incorporates the quadrennial leap day seamlessly."
      },
      {
        "heading": "What to Check Before the Date",
        "body": "A countdown clock tells you how much time remains, but it cannot evaluate whether your capital can sustain your lifestyle. Before anchoring your identity to a fixed departure day, you must evaluate whether your accumulated wealth covers your anticipated expenses across decades. The count answers how long, not whether you are financially ready, so pair it with a savings readiness check before fixing a date.\n\nStart by stress-testing your savings against inflation, expected medical costs, and withdrawal rates. Our main [retirement calculator](/retirement/) lets you model investment growth, expected annual spending, and portfolio longevity under multiple market return assumptions.\n\nNext, run through our readiness guide [Am I ready to retire](/guides/am-i-ready-to-retire/) to review your readiness steps. Transitioning from daily work to retirement requires structural lifestyle planning alongside balance sheet verification. Establishing your target date on a countdown calendar is the final administrative step after your income engine is verified.\n\n- Pair your target date with a savings readiness check before fixing your date.\n- Review your age-based milestones before choosing a final retirement date.\n- Check your readiness steps using a readiness guide before fixing a date.\n- Recalculate your countdown whenever your target retirement date changes."
      }
    ],
    "faqs": [
      {
        "question": "Does the retirement countdown calculator subtract holidays and vacation time?",
        "answer": "No, the calculator does not subtract paid holidays or personal leave. The weekday calculation measures all Monday through Friday calendar dates occurring between today and your retirement date. Because paid time off and statutory holiday schedules differ across companies and government entities, you should subtract your known accumulated leave days from the weekday total to estimate your actual remaining shifts on the job."
      },
      {
        "question": "How does the countdown handle leap years?",
        "answer": "The calculator includes leap days automatically in its date arithmetic. A target retirement date that spans a leap year like 2028 adds the 366th calendar day to the overall count. For birth dates falling on February 29, the calculator advances the annual age milestone to March 1 during non-leap years to ensure the calendar arithmetic remains continuous."
      },
      {
        "question": "What is the difference between calendar days and weekdays in the countdown?",
        "answer": "Calendar days measure the total continuous time elapsed between today and your retirement date, including Saturdays and Sundays. Weekdays isolate only the Monday through Friday dates within that same period. For a target date of June 15, 2040 calculated from December 2, 2026, the 4,944 total calendar days contain exactly 3,532 weekdays and 1,412 weekend days."
      },
      {
        "question": "How should I choose my target retirement date?",
        "answer": "You can choose your date around age-based milestones, such as age 62, age 65, age 67, or your full retirement age."
      },
      {
        "question": "Does this countdown calculator measure financial readiness to retire?",
        "answer": "No, this calculator measures only calendar duration and date arithmetic. It does not factor in your savings balance, expected investment returns, inflation rates, Social Security benefits, or monthly spending requirements. To evaluate whether your wealth can support your departure timeline, run your portfolio figures through our dedicated retirement calculator before locking in your date."
      }
    ],
    "published": "2026-12-02",
    "updated": "2026-12-02",
    "defaultPreset": {
      "dob": "1975-06-15",
      "mode": "age",
      "targetAge": 65,
      "targetDate": ""
    }
  },
  // wedding-budget-calculator, autocomplete pass (2026-12-02). Prose generated via scripts/lib/content_gen.py; one generated paragraph (a force-fit client reference) and one emptied FAQ were dropped at splice.
  {
    "id": "wedding-budget-calculator",
    "islandId": "wedding-budget-calculator",
    "label": "Wedding Budget",
    "navOrder": 83,
    "metaTitle": "Wedding Budget Calculator: How to Split Your Total",
    "metaDescription": "Calculate how to split your wedding budget by category, per-guest cost, and monthly savings timeline without taking on event debt.",
    "targetKeyword": "wedding budget calculator",
    "h1": "Wedding Budget Calculator: Split Your Total",
    "introText": "To split your wedding budget, allocate 100 percent of your total dollar cap across key categories using planning placeholders such as 45 percent for reception and catering, 12 percent for photography and video, 10 percent for attire and beauty, 8 percent for music and entertainment, 8 percent for flowers and decor, 7 percent for wedding rings, 5 percent for stationery and gifts, and 5 percent for a cash contingency buffer.\n\nAt ModernWallet, our guides evaluate one-time milestone expenses alongside long-term cash flow goals so you avoid draining your foundational liquid reserves for a single weekend. Your total dollar amount and your guest count establish the arithmetic boundary for every line item.\n\nThis calculator translates your headline total into category allocations, calculates your true cost per attending guest, and maps your required monthly savings timeline against your chosen wedding date.",
    "howItWorks": "Based on our internal cost modeling across multiple spending thresholds, fixing your total dollar ceiling and your maximum guest list size before contacting vendors prevents mid-planning budget inflation. Fix the total and guest count first, since every category amount is a share of that total.\n\nTrack your required monthly savings against real calendar deadlines. If your planned date requires saving more than your monthly savings timeline allows, either the wedding date or the total budget must move.\n\nApplies to couples planning a wedding of any size.\n\nThis recommendation changes if costs are partly paid by others.",
    "howItWorksHeading": "Our Takeaway on Wedding Budget Allocations",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Split Your Wedding Budget",
        "body": "A practical wedding budget allocation splits your total available cash into distinct operational buckets while tying per-person costs directly to your guest count. In our internal cost analysis, we modeled how standard planning placeholder weights perform across three distinct budget levels ($15,000, $35,000, and $65,000) for a benchmark celebration of 100 guests over an 18-month engagement window.\n\nWhen you divide total venue and catering spending by guest count, small shifts in attendance alter per-guest financial headroom faster than trimming minor decorative items. In our modeled $35,000 scenario with 100 guests, the 45 percent reception allocation yields $15,750, which provides exactly $157.50 per guest for venue rental, food service, beverages, tables, chairs, and staffing fees. A couple attempting to host 150 guests on that same $35,000 total compresses their per-guest reception allowance down to $105.00 per person, demonstrating that headcount changes the math far more aggressively than negotiating attire or stationery.\n\nThe following baseline allocation model shows how a 100 percent distributed budget maps across core event lines, provides the per-guest unit cost, and defines the monthly savings required assuming zero initial seed savings at the start of an 18-month timeline.\n\nModeled Wedding Budget Allocations Across Three Spending Tiers (100 Guests, 18-Month Timeline)\n\n| Category | Baseline Weight | Modest Tier ($15,000) | Core Tier ($35,000) | Expanded Tier ($65,000) |\n| --- | --- | --- | --- | --- |\n| Reception, Venue & Catering | 45% | $6,750 ($67.50/guest) | $15,750 ($157.50/guest) | $29,250 ($292.50/guest) |\n| Photography & Videography | 12% | $1,800 | $4,200 | $7,800 |\n| Attire, Hair & Makeup | 10% | $1,500 | $3,500 | $6,500 |\n| Music & Entertainment | 8% | $1,200 | $2,800 | $5,200 |\n| Flowers & Decor | 8% | $1,200 | $2,800 | $5,200 |\n| Wedding Rings & Bands | 7% | $1,050 | $2,450 | $4,550 |\n| Stationery, Favors & Gifts | 5% | $750 | $1,750 | $3,250 |\n| Contingency Buffer Fund | 5% | $750 | $1,750 | $3,250 |\n| Total Sum | 100% | $15,000 ($150.00/guest) | $35,000 ($350.00/guest) | $65,000 ($650.00/guest) |\n| Monthly Savings (18 Months) | N/A | $833.33/month | $1,944.44/month | $3,611.11/month |"
      },
      {
        "heading": "How the Split Is Calculated",
        "body": "Every line item in a balanced wedding budget is a mathematical derivative of three primary inputs: your total spending cap, your target guest list count, and the number of calendar months remaining until your event. The category percentages function as planning placeholders rather than rigid rules, ensuring that your individual assignments sum exactly to 100 percent without leaving unallocated financial leaks.\n\nPer-guest costs separate your variable expenses from your fixed commitments. Variable expenses scale in direct proportion to your headcount, including passed appetizers, plated entrees, bar packages, cake servings, chair rentals, place settings, and printed menu cards. As an illustrative example, not market data, suppose a reception contract costs $140 per attendee. Inviting 120 guests then requires $16,800, whereas inviting 80 guests drops that to $11,200, releasing $5,600 for other categories.\n\nFixed expenses do not change whether 20 people or 200 people attend your reception. Your photographer's standard eight-hour coverage fee, the ceremony officiant fee, the reception disc jockey, your marriage license, and your wedding attire remain identical regardless of room density.\n\nYour monthly savings timeline translates the gross budget into an ongoing operational requirement. As an illustrative example, not data, a $30,000 target with 15 months until your final vendor balance due date means saving $2,000 a month after basic living expenses. If your free cash flow allows only $1,200 a month over those 15 months, your debt-free funding capacity is $18,000, signaling that either your total budget must contract or your wedding date must move further out.\n\n- Formula for variable cost per attendee: Total Variable Allocation divided by Confirmed Guest Count.\n- Formula for monthly savings contribution: (Total Event Budget minus Existing Dedicated Cash) divided by Months Remaining.\n- Mathematical check: Sum of all category weights must equal exactly 100.0 percent."
      },
      {
        "heading": "Ways to Rebalance the Budget",
        "body": "Rebalancing becomes mandatory the moment real vendor quotes collide with your preliminary percentage placeholders. If local venue pricing demands 55 percent of your total budget rather than the suggested 45 percent baseline, you must intentionally subtract 10 percentage points from other categories rather than allowing your gross total to inflate unchecked.\n\nTo offset an expanded venue or catering commitment, you can reduce entertainment from 8 percent to 4 percent to rebalance the categories. Similarly, trimming the floral and decorative allocation from 8 percent to 4 percent frees capital for other categories.\n\nGuest count changes the budget more than any other single input. Because food, alcohol, table rentals, linens, and favors scale per capita, cutting 20 percent of the guests from the calculator's default $30,000 budget with 100 guests lowers the total by $3,000, not $6,000, because the fixed categories do not shrink. This targeted cut resolves a deficit without requiring you to eliminate professional photography or compromise on wardrobe quality.\n\n- Prioritize vendor quality over quantity by funding two non-negotiable categories at full market rate while discounting secondary decor lines.\n- Audit vendor proposals for additional service charges and taxes before locking your category percentages."
      },
      {
        "heading": "Paying for the Wedding Without Debt",
        "body": "Funding a major life event requires strict separation between everyday living expenses, dedicated event savings, and your core financial security safety net. You should never deplete your baseline emergency reserves to cover deposit schedules, floral retainers, or final catering balances.\n\nBefore allocating cash toward wedding deposits, confirm that your liquid emergency safety net remains fully intact inside a separate high-yield account. You can verify your required reserve size using an [emergency fund calculator](/emergency-fund-calculator/) to keep your safety net separate.\n\nEvaluate your monthly disposable surplus by structuring your regular paychecks through a structured framework like the [50/30/20 budget](/budget/50-30-20-budget-calculator/).\n\nVendor deposit schedules create lumpy cash flow hurdles across the engagement calendar. Stashing dedicated wedding funds in a separate liquid savings vehicle protects your capital from accidental spending."
      }
    ],
    "faqs": [
      {
        "question": "What categories should be included in a wedding budget?",
        "answer": "A standard wedding budget includes reception venue rental, catering and bar services, photography and videography, attire and personal grooming, music and entertainment, floral arrangements and decor, wedding bands, stationery and postage, officiant fees, transportation, and a dedicated cash contingency buffer."
      },
      {
        "question": "Why is a contingency buffer necessary in a wedding budget?",
        "answer": "A contingency line protects your wedding budget against unexpected expenses and costs that exceed initial estimates."
      },
      {
        "question": "How does guest count affect total wedding costs?",
        "answer": "Guest count directly dictates variable catering, beverage, tableware, favor, and printed paper costs."
      },
      {
        "question": "When are wedding vendor payments typically due?",
        "answer": "Vendor deposit schedules typically require an initial deposit upon signing, followed by scheduled installments leading up to the event date."
      }
    ],
    "published": "2026-12-02",
    "updated": "2026-12-02",
    "defaultPreset": {
      "total": 30000,
      "guests": 100,
      "monthsToWedding": 12,
      "alreadySaved": 0
    }
  },
  // Keyword-gap pass (2026-12-06), apr-calculator. Prose generated via scripts/lib/content_gen.py (gemini-3.8-flash fallback; drafts + meta in reports/mindmap-pass/2026-12-06-keyword-gap/drafts/).
  {
    "id": "apr-calculator",
    "islandId": "apr-calculator",
    "label": "APR",
    "navOrder": 91,
    "metaTitle": "APR Calculator: Find the True Cost of a Loan With Fees",
    "metaDescription": "Calculate the true APR on a loan with fees. A $10,000 loan at 6% with a $300 fee has an 8.06% APR. Solve for the rate from a monthly payment.",
    "targetKeyword": "apr calculator",
    "h1": "APR Calculator",
    "introText": "To calculate the Annual Percentage Rate (APR) on a loan with fees, you must find the discount rate that equates the net amount financed to the present value of every scheduled monthly payment. For example, a $10,000 loan with a 6% note rate over 36 months requires a monthly payment of $304.22, but adding a $300 prepaid fee reduces your net proceeds to $9,700 and increases your true APR to 8.06%.\n\nThe APR calculator below lets you choose between two calculation modes: enter your stated note rate to uncover your true APR and total finance charges, or enter your agreed monthly payment to reverse-engineer the underlying interest rate. You can also adjust your planned holding period to see how paying off debt ahead of schedule changes your effective annual borrowing cost.",
    "howItWorks": "Based on our internal cost modeling under Regulation Z Appendix J, the annual percentage rate is the only reliable figure for comparing competing loan offers with identical repayment terms, because it incorporates upfront lender fees directly into an annualized percentage. On a $10,000 loan over 36 months at a 6% note rate, a $300 fee increases your true borrowing cost from 6.00% to 8.06% APR.\n\nHowever, APR alone will mislead you if you compare loans of different lengths or plan to retire your balance before maturity. Extending that same $10,000 debt to 60 months produces a lower APR of 7.27% but adds $647.78 in total finance charges, while prepaying the 36-month loan after one year drives your effective yearly cost to 9.67%, our own comparison measure rather than a disclosed APR.\n\nWhen evaluating financing options, compare the APR for identical loan terms, review the total finance charge in dollars across different maturities, and use our [APR calculator](/apr-calculator/) to confirm your true borrowing expenses before signing your final loan agreement.\n\nConditions: Equal monthly payments, first payment one month after funding, fixed rate, prepaid fees deducted from cash received, no odd first periods, and no rounding tolerance.\n\nWhat would change this answer: Refundable fees lower your true cost below the APR shown, an odd first period can move it either way, and an adjustable rate, an open-end line of credit or an earlier payoff date would change the comparison.",
    "howItWorksHeading": "Our Takeaway",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "APR Calculator Scenarios and Fee Impact",
        "body": "In our internal calculation, we modeled three distinct fee scenarios on a $10,000 loan with a 6% note rate and a 36-month term using the actuarial method specified in [Regulation Z](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?part=1026&appendix=Appendix%20J%20to%20Part%201026). When a loan has zero fees, the net amount financed equals the full $10,000 note principal, and the APR matches the 6.00% note rate exactly. The borrower pays $304.22 each month, generating $951.90 in total interest and an identical finance charge of $951.90.\n\nWhen a lender deducts prepaid fees from your loan proceeds, your borrowing cost rises even though your contract note rate and monthly payment remain unchanged. Adding a $300 prepaid fee reduces the amount financed to $9,700, elevating the APR by 2.06 percentage points to 8.06% and pushing the total finance charge to $1,251.90. If that prepaid charge doubles to $600, your amount financed drops to $9,400, driving the APR up by 4.21 percentage points to 10.21% with a total finance charge of $1,551.90.\n\nYou can test your own loan terms using the interactive calculator above or model raw amortization schedules with our [loan payment calculator](/loan-payment-calculator/). The table below details how prepaid fees widen the gap between your nominal contract rate and your true annual percentage rate across identical 36-month repayment terms.\n\n| Loan Amount | Note Rate | Prepaid Fees | Amount Financed | Monthly Payment | APR | Rate Gap | Total Finance Charge |\n|---|---|---|---|---|---|---|---|\n| $10,000 | 6.00% | $0 | $10,000 | $304.22 | 6.00% | 0.00% | $951.90 |\n| $10,000 | 6.00% | $300 | $9,700 | $304.22 | 8.06% | +2.06% | $1,251.90 |\n| $10,000 | 6.00% | $600 | $9,400 | $304.22 | 10.21% | +4.21% | $1,551.90 |\n\nWalk away from this result if you are comparing loans with different terms or plan to repay your balance early, because a lower APR does not always mean a cheaper loan. For instance, extending that same $10,000 loan with a $300 fee to a 60-month term lowers the APR to 7.27%, yet the total finance charge balloons to $1,899.68 compared to $1,251.90 on the 36-month loan. If you take the 36-month loan and repay the remaining $6,864.06 balance after 12 payments, the compressed fee amortization increases your effective yearly cost to 9.67%, which is our own comparison measure and not a disclosed APR."
      },
      {
        "heading": "How APR Is Calculated Under Federal Rules",
        "body": "Federal lending disclosures follow strict mathematical standards established in [Regulation Z Appendix J](https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?part=1026&appendix=Appendix%20J%20to%20Part%201026). Under Section 1026.22(a) of Regulation Z, the annual percentage rate for closed-end credit must be determined through either the actuarial method or the United States Rule method.\n\nUnder the actuarial method defined in Appendix J paragraph (b)(1), the annual percentage rate is the nominal annual percentage rate determined by multiplying the unit-period rate by the number of unit-periods in a year. For a loan with monthly payments, the calendar year contains exactly 12 unit-periods, and federal rules treat all months as equal in length. At the end of each unit-period, the outstanding balance of the amount financed increases by the finance charge earned during that period and decreases by the total payment made by the borrower.\n\nTo calculate the rate manually, the formula solves for the periodic interest rate that satisfies the basic present value equation: the net amount financed must equal the sum of every scheduled payment discounted by the periodic rate over the payment series.\n\nConsider our standard worked example: a borrower signs a note for $10,000 at a 6% contract rate repayable across 36 equal monthly installments. The lender charges $300 in prepaid finance fees, which are withheld directly from the disbursement check.\n\nThe worked example takes four steps:\n\n1. Determine the contractual monthly payment using standard amortization. A principal of $10,000 amortized over 36 monthly cycles at an annual interest rate of 6% produces an exact monthly payment of $304.22. Over the full 36-month lifecycle, the borrower will submit 36 payments of $304.22, totaling $10,951.90 in aggregate cash outflows.\n2. Identify the net amount financed. The note principal is $10,000, but the borrower pays $300 in upfront fees, leaving net disbursed funds of $9,700. In federal disclosure terms, $9,700 is the official amount financed.\n3. Establish the total finance charge. The total finance charge includes all contractual interest plus all prepaid finance charges. Subtracting the $10,000 note principal from total payments of $10,951.90 yields $951.90 in pure interest. Adding the $300 prepaid fee produces an aggregate finance charge of $1,251.90.\n4. Solve for the discount rate. The actuarial method calculates the exact monthly rate that discounts 36 successive payments of $304.22 down to a present value of exactly $9,700. That monthly periodic rate is approximately 0.6714%. Multiplying this monthly rate by 12 periods per year yields the annualized nominal APR of 8.06%.\n\n- Unit-periods are defined consistently, with exactly 12 equal monthly periods counted per year.\n- The amount financed represents net cash proceeds after deducting all prepaid finance charges.\n- The total finance charge aggregates contract interest and mandatory prepaid credit fees.\n- The APR is the annualized discount rate that balances scheduled payments against the amount financed."
      },
      {
        "heading": "APR vs Interest Rate: Understanding the Cost Difference",
        "body": "The core distinction between an interest rate and an annual percentage rate centers on fees. The [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-mortgage-interest-rate-and-an-apr-en-135/) explains that an interest rate measures the cost you pay each year to borrow money, expressed as a straight percentage rate. The note rate dictates your monthly payment calculation, but it completely excludes fees, points, and other lender transaction charges.\n\nAn annual percentage rate provides a broader measure of borrowing costs by combining the interest rate with mandatory upfront expenses. According to the CFPB, the APR reflects the interest rate, any points, mortgage broker fees, and other charges paid to secure financing. Because it packages upfront expenses into an annualized percentage alongside ongoing interest, the APR is almost always higher than the note rate whenever fees exist.\n\nWhen reviewing official credit paperwork, borrowers can see this distinction directly on standardized forms. If you apply for home financing, the CFPB notes that your Loan Estimate displays the contract interest rate on page 1 under Loan Terms, while the comprehensive APR appears on page 3 under Comparisons.\n\nWhile the APR provides a standardized metric for loan shopping, evaluating loan offers solely by APR can produce misleading conclusions if you ignore loan duration or loan structure. Borrowers must evaluate several structural nuances when comparing figures across lenders:\n\n- Interest rate determines your required monthly payment, excluding closing fees and points.\n- APR combines the interest rate and financing fees to reflect the comprehensive annual cost of credit.\n- Standard Loan Estimate disclosures position the interest rate on page 1 and the APR on page 3.\n- Longer repayment terms can display a lower APR while generating substantially higher dollar finance charges.\n- Adjustable-rate loan APRs do not disclose the maximum possible interest rate of the borrowing contract.\n- Prepaying a loan before maturity concentrates upfront fees and raises your effective borrowing rate.\n\n1. Compare like terms only. An APR comparison is mathematically valid only when comparing loans with identical repayment horizons. A 60-month loan at 6% with a $300 fee shows an APR of 7.27%, which looks lower and more attractive than an 8.06% APR on a 36-month loan. However, the 60-month loan accrues $1,599.68 in interest, driving total finance charges to $1,899.68 compared to just $1,251.90 for the 36-month loan. The lower APR costs $647.78 more in real dollars.\n2. Be careful when comparing fixed and variable credit. The CFPB cautions that the APR for an Adjustable-Rate Mortgage (ARM) does not reflect the maximum interest rate that the loan can reach over its lifetime.\n3. Do not cross credit categories. The CFPB cautions against comparing the APR of a closed-end installment loan with the APR of an open-end Home Equity Line of Credit (HELOC).\n4. Account for your anticipated holding period. Because official APR calculations assume that you maintain the loan for its full contractual term, prepaying early compresses upfront fees into fewer months. On our $10,000 loan with a $300 fee, paying off the loan after 12 months raises the effective yearly cost to 9.67%, while holding it for 24 months yields an effective rate of 8.32%. Both figures are our own comparison measure, not a disclosed APR."
      },
      {
        "heading": "Solve for the Interest Rate From a Payment",
        "body": "In addition to computing an APR from known rates and fees, borrowers frequently need an interest rate calculator to solve the reverse problem: discovering the underlying interest rate implied by an advertised monthly payment.\n\nOur calculator includes a dedicated mode to solve for this rate directly. By toggling the input selector to indicate that you know the monthly payment, you can enter the note principal, loan term, and scheduled monthly payment to uncover the exact contract rate. The mathematical engine executes an inverse actuarial calculation, determining what annual interest rate amortizes the stated balance to zero over the specified number of unit-periods.\n\nTo verify this calculation using our benchmark figures, enter a loan amount of $10,000, a loan term of 36 months, and an agreed monthly payment of $304.22 with zero fees. The tool resolves the equation to reveal an underlying contract interest rate of exactly 6.00%. If you then enter prepaid fees of $300 into the same scenario, the tool maintains the 6.00% note rate for payment calculations while showing the true borrowing cost as an 8.06% APR.\n\nYou can also model vehicle financing with our [auto loan interest calculator](/auto-loan/interest-calculator/).\n\nThis reverse-calculation capability is equally valuable when evaluating business financing options. Many short-term business products use alternative pricing models rather than conventional interest. If a commercial lender quotes funding based on a fixed payback multiplier, you can examine our [factor rate vs interest rate](/compare/factor-rate-vs-interest-rate/) guide to understand why factor rates remain fixed while interest rates decline as principal is repaid.\n\nYou can evaluate open-end revolving balances using our [credit card interest calculator](/credit-card-interest-calculator/) to model daily interest accrual without fixed amortization terms."
      },
      {
        "heading": "Who This Calculator Is Not For",
        "body": "While this calculator provides precise actuarial modeling for standard closed-end installment loans, certain borrowing structures operate outside these formulas and should not be analyzed using this tool.\n\nThe calculator does not fit these cases:\n\n- This calculator is not intended for borrowers evaluating open-end revolving credit lines, such as credit cards or home equity lines of credit.\n- This tool does not support variable-rate loans or adjustable-rate mortgages where the interest rate adjusts periodically based on an external index.\n- Borrowers with irregular payment schedules cannot use this calculator. The standard actuarial engine relies on equal monthly payments and uniform monthly unit-periods as specified in Regulation Z Appendix J paragraph (b)(3).\n- If you are negotiating financing where fees are fully refundable upon early payoff or where closing costs are paid entirely outside of closing as separate cash items, standard prepaid finance charge deductions will not accurately reflect your net proceeds.\n\nIn all lending transactions, the lender's disclosed APR controls."
      },
      {
        "heading": "What Would Change Our Answer",
        "body": "Our calculation results depend on specific assumptions regarding loan structure, fee treatment, and repayment timing. Several practical factors can alter your effective borrowing cost or change which financing offer provides the superior value:\n\nFee Refundability: If prepaid fees are refundable upon early payoff, you effectively pay less than the fees entered here, so your true cost is lower than the APR shown.\n\nRepayment Timing and Holding Periods: If you keep a loan for its entire contractual term, the disclosed APR accurately captures your annual credit cost. However, when you will repay early, compare total cost over your holding period instead.\n\nNon-Finance Charges: APR does not include non-finance charges. If a lender includes optional add-on products or mandatory fees that qualify as finance charges, the required APR will rise accordingly.\n\nOdd First Periods: Our model assumes that the first monthly payment arrives exactly one full month after loan consummation. An odd first period can move the APR up or down, so rely on the APR in your lender's disclosure."
      }
    ],
    "faqs": [
      {
        "question": "Is APR the same as interest rate?",
        "answer": "No, APR is not the same as the interest rate. The interest rate measures the annual cost of borrowing the principal balance and determines your contractual monthly payment. The annual percentage rate is a broader metric that combines the interest rate with upfront fees, prepaid finance charges, and points to reflect the total annual cost of credit."
      },
      {
        "question": "How is APR calculated when a loan has fees?",
        "answer": "To calculate APR with fees under Regulation Z, you deduct prepaid finance charges from the note amount to establish the net amount financed. You then solve for the discount rate that equates the present value of all scheduled monthly payments to that net amount financed, and multiply the resulting monthly rate by 12."
      },
      {
        "question": "Does a longer loan term lower your APR?",
        "answer": "A longer loan term can lower your calculated APR when prepaid fees are present, because upfront costs are spread across more monthly periods. For example, a $300 fee on a $10,000 loan at 6% results in an 8.06% APR over 36 months but drops to 7.27% over 60 months. However, the 60-month loan costs $1,899.68 in total finance charges compared to $1,251.90 for the 36-month loan."
      },
      {
        "question": "How do I find the interest rate from a monthly payment?",
        "answer": "You can find the underlying interest rate by running an inverse amortization calculation. By entering the loan balance, term in months, and scheduled monthly payment into the calculator, the mathematical engine solves for the unique interest rate that amortizes the principal balance to zero over the payment schedule."
      },
      {
        "question": "Why is my lender's disclosed APR slightly different from this calculator?",
        "answer": "Lenders may account for specific transaction details such as odd first periods, daily accrual, or rounding. The lender's disclosed APR controls."
      },
      {
        "question": "Where do I find the interest rate and APR on a Loan Estimate?",
        "answer": "According to the Consumer Financial Protection Bureau, the contract interest rate appears on page 1 of the standard Loan Estimate under the Loan Terms section. The annual percentage rate appears on page 3 under the Comparisons section."
      },
      {
        "question": "What charges does the APR include?",
        "answer": "The APR reflects the interest rate, any points, mortgage broker fees and other charges you pay to get the loan, according to the Consumer Financial Protection Bureau."
      },
      {
        "question": "What happens to the effective APR if I pay off my loan early?",
        "answer": "If you pay off a loan early, your effective annual borrowing cost increases because upfront prepaid fees are amortized over a shorter holding period. On a $10,000 loan at 6% with a $300 fee, holding the loan for its full 36-month term yields an 8.06% APR, but paying off the balance after 12 months increases the effective annual cost to 9.67%."
      }
    ],
    "sources": [
      {
        "label": "Regulation Z, 12 CFR Part 1026, Appendix J: Annual Percentage Rate Computations for Closed-End Credit Transactions",
        "url": "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?part=1026&appendix=Appendix%20J%20to%20Part%201026"
      },
      {
        "label": "Consumer Financial Protection Bureau: What is the difference between a mortgage interest rate and an APR?",
        "url": "https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-mortgage-interest-rate-and-an-apr-en-135/"
      }
    ],
    "published": "2026-12-06",
    "updated": "2026-12-06",
    "defaultPreset": {
      "mode": "rate",
      "amount": 10000,
      "noteRatePct": 6,
      "payment": 304.22,
      "termMonths": 36,
      "fees": 300,
      "holdMonths": 36
    }
  },
  // Keyword-gap pass (2026-12-06), sales-tax-calculator. Prose generated via scripts/lib/content_gen.py (gemini-3.8-flash fallback; drafts + meta in reports/mindmap-pass/2026-12-06-keyword-gap/drafts/).
  {
    "id": "sales-tax-calculator",
    "islandId": "sales-tax-calculator",
    "label": "Sales Tax",
    "navOrder": 92,
    "metaTitle": "Sales Tax Calculator: Add or Remove Tax From a Price",
    "metaDescription": "Calculate sales tax on any purchase or back out pre-tax amounts from receipt totals. Enter your combined rate to see tax owed, total price, and rounding.",
    "targetKeyword": "sales tax calculator",
    "h1": "Sales Tax Calculator",
    "introText": "To calculate sales tax on a purchase, multiply the pre-tax price by your combined tax rate, which means a $50.00 item at a 7% rate incurs $3.50 in tax for a $53.50 total. To back sales tax out of a receipt, divide the total by 1 plus the tax rate, which shows that a $107.00 receipt at a 7% rate contains $100.00 before tax and $7.00 in sales tax.\n\nOur interactive tool computes both calculations without storing rates or requiring signups. You enter the pre-tax price or receipt total along with your state and local percentage rates to review the exact tax dollar amount, final price, and rounding adjustments.",
    "howItWorks": "Your register receipt or state revenue department combined rate provides the figures needed to calculate final costs. In our internal calculation, applying a 7% rate to a $200.00 purchase that your state exempts, such as groceries in some states, overstates the total by $14.00.\n\nAlways verify local product exemptions and point-of-sale rounding methods when balancing records. To calculate exact cash flow impacts on your household budget, enter your verified combined percentage into our sales tax calculator.\n\nConditions: One combined rate applied to the whole amount, entered by the reader. Cent rounding half up. No exemptions, caps, holidays or special local taxes are modeled.\n\nWhat would change this answer: An exempt item, a state tax holiday, a rate cap or a local special tax changes the tax owed. The seller's receipt method decides rounding.",
    "howItWorksHeading": "Our Takeaway",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Sales Tax Calculator and Comparison Scenarios",
        "body": "In our internal calculation, we modeled three tax rate scenarios using an identical $200.00 pre-tax purchase at combined rates of 4%, 7%, and 10%. At a 4% combined rate, the purchase incurs $8.00 in tax for a $208.00 total. Increasing the rate to 7% raises the tax obligation to $14.00 for a $214.00 total. At a 10% rate, the purchase incurs $20.00 in tax for a $220.00 total.\n\nThe arithmetic demonstrates how each added rate point adds to the cost of identical merchandise. Each calculation applies standard rounding half up to the nearest cent. You can cross-reference your net purchasing power against our [paycheck calculator](/paycheck-calculator/) to understand how sales tax impacts take-home earnings on recurring household expenditures.\n\n| Pre-Tax Price | Combined Rate | Tax Amount | Total Price |\n|---|---|---|---|\n| $200.00 | 4% | $8.00 | $208.00 |\n| $200.00 | 7% | $14.00 | $214.00 |\n| $200.00 | 10% | $20.00 | $220.00 |\n\nWhen to walk away (counterexample): Walk away if you are purchasing exempt items like qualifying groceries or clothing in your jurisdiction. If an item is exempt in your state, it owes $0.00 in sales tax. Applying a 7% rate to a $200.00 purchase in a state that exempts that item overstates your true total by $14.00, because the calculator has no exemption table. Skip the standard calculator total when buying non-taxable goods because the statutory tax rate does not apply to that merchandise."
      },
      {
        "heading": "How Sales Tax Is Calculated for Purchases and Receipts",
        "body": "Adding sales tax to a price requires converting your combined tax rate from a percentage to a decimal, multiplying it by the purchase price, and rounding half up to the nearest cent. Once you have the tax figure, add it directly to the purchase price to obtain the final total.\n\nFormula for adding sales tax:\n\nTax Amount = Price x Tax Rate\n\nTotal Price = Price + Tax Amount\n\nFor example, if you purchase a $50.00 item in a jurisdiction with a 7% combined rate, convert 7% to 0.07. Multiplying $50.00 by 0.07 yields $3.50 in tax. Adding $3.50 to $50.00 gives a final total of $53.50.\n\nRemoving sales tax from a receipt total requires reversing the process by dividing the final figure by 1 plus the tax rate expressed as a decimal. This calculation isolates the original pre-tax price from the tax collected.\n\nFormula for removing sales tax:\n\nPre-Tax Price = Total Paid / (1 + Tax Rate)\n\nTax Amount = Total Paid - Pre-Tax Price\n\nIf you hold a receipt for $107.00 from a store charging a 7% combined rate, divide $107.00 by 1.07. The result is exactly $100.00 for the pre-tax price. Subtracting $100.00 from $107.00 leaves $7.00 as the sales tax collected.\n\nIn jurisdictions with fractional percentages, the reverse calculation follows the exact same formula. For instance, paying $10.00 under an 8.875% stacked rate gives a pre-tax amount of $9.18 ($10.00 / 1.08875 rounded) and an isolated tax figure of $0.82 ($10.00 - $9.18)."
      },
      {
        "heading": "Find Your Combined Rate Across State and Local Jurisdictions",
        "body": "Sales tax rates in the United States typically represent a stacked total of separate levies assessed by states, counties, cities, and districts. A merchant collects the single combined rate that applies at the physical point of sale or delivery address.\n\nStacking occurs when local taxing authorities add optional surcharges on top of the statutory state rate. For instance, combining a 6.5% state rate with a 2.375% local county and city rate produces an 8.875% combined tax rate. Buying a $19.99 item under this 8.875% stacked rate generates $1.77 in sales tax ($19.99 x 0.08875 = $1.7741125, rounded half up), producing a final register charge of $21.76.\n\nBecause tax rates vary by address, combined rates depend on specific municipal boundaries. The [Minnesota Department of Revenue rate calculator](https://www.revenue.state.mn.us/sales-tax-rate-calculator) demonstrates how state agencies publish combined rates searchable by address and 9-digit ZIP code. That portal notes that general tools do not include special local taxes on admissions, entertainment, liquor, lodging, or restaurant dining, and changes are published roughly 30 days before taking effect.\n\nFor multi-state compliance and statutory coordination, the [Streamlined Sales Tax Governing Board](https://www.streamlinedsalestax.org/) works with participating states and businesses to create simpler, more uniform sales and use tax systems. Your receipt or state revenue department provides the active combined rate for your transaction."
      },
      {
        "heading": "Common Mistakes: Exemptions, Rounding Methods, and Use Tax",
        "body": "Assuming every purchased item faces the same tax rate is a frequent budgeting mistake. State rules establish taxable and non-taxable merchandise, and some states exempt categories such as clothing. Minnesota, for example, [exempts clothing](https://www.revenue.state.mn.us/clothing) from sales tax. Whether a grocery item is taxed depends on your state.\n\nDuring designated [sales tax holidays](/guides/sales-tax-holidays-guide/), state rules can alter the tax owed on a purchase. Entering an exempt transaction into a standard calculator distorts your accounting because zero tax is legally due.\n\nRounding rules introduce another common discrepancy between shopping carts and registers. Tax can be calculated on the aggregated receipt subtotal or calculated on each item individually and summed.\n\nIn our internal calculation, we evaluated three $0.99 items purchased at an 8.25% sales tax rate to observe rounding divergence:\n\nMethod 1 (Subtotal Rounding): Multiplying the $2.97 subtotal ($0.99 x 3) by 0.0825 equals $0.245025. Rounded half up to the nearest cent, the sales tax is $0.25, bringing the total paid to $3.22.\n\nMethod 2 (Itemized Rounding): Multiplying an individual $0.99 item by 0.0825 equals $0.081675, which rounds down to $0.08 per item. Summing the tax across all three items yields $0.24 ($0.08 x 3).\n\nThe final register total differs by $0.01 depending on the seller's receipt method. Some states publish bracket schedules instead of a half-up cent rule, so follow your receipt and your state revenue department.\n\nAnother common mistake is confusing sales tax with use tax. Minnesota's [use tax page](https://www.revenue.state.mn.us/use-tax-individuals) says that when you buy a taxable item without paying sales tax, such as online or outside the state, you may owe use tax at the same rate. Other states set their own rules, so check your state revenue department. To review how these obligations compare, examine our guide on [sales tax vs use tax](/compare/sales-tax-vs-use-tax/)."
      },
      {
        "heading": "Who This Calculator Is Not For",
        "body": "This tool does not model exempt categories, tax holidays, rate caps, or use tax.\n\nThis tool also does not model special local taxes such as admissions, entertainment, liquor, lodging, or restaurant taxes."
      },
      {
        "heading": "What Would Change the Calculation Results",
        "body": "Our calculation results depend entirely on the combined rate and product taxability parameters provided by the user. Several legal and statutory adjustments will alter the final tax figures:\n\n- Rate changes at the state, county, or municipal level that alter the combined rate.\n- Purchasing an item that qualifies for a statutory exemption, such as groceries in some states, which reduces the tax owed to $0.00.\n- Shopping during an active state tax holiday or under a rate cap.\n- A seller using per-item tax rounding rather than subtotal rounding on multi-unit orders of identical low-cost goods."
      }
    ],
    "faqs": [
      {
        "question": "How do I calculate sales tax on a price?",
        "answer": "Multiply the pre-tax price by your combined sales tax rate expressed as a decimal and round half up to the nearest cent. For example, a $50.00 purchase at a 7% rate requires multiplying $50.00 by 0.07, which yields $3.50 in sales tax for a total of $53.50."
      },
      {
        "question": "How do I take sales tax out of a total receipt price?",
        "answer": "Divide the total receipt price by 1 plus the tax rate as a decimal to find the pre-tax amount, then subtract the pre-tax amount from the total to isolate the tax. For instance, a $107.00 receipt at a 7% rate divided by 1.07 equals $100.00 before tax, leaving $7.00 in sales tax."
      },
      {
        "question": "How do I find my combined sales tax rate?",
        "answer": "Combined rates can be found on store receipts or through state revenue department websites. State revenue departments, such as Minnesota with its online rate calculator, offer address and 9-digit ZIP code lookups that combine state and local rates."
      },
      {
        "question": "Does rounding change the total sales tax on a purchase?",
        "answer": "Yes, rounding can change the final sales tax by a cent or more depending on whether the merchant rounds tax on each item individually or calculates tax on the subtotal. On three $0.99 items at an 8.25% rate, subtotal rounding produces $0.25 in tax while itemized rounding produces $0.24."
      },
      {
        "question": "Are groceries subject to sales tax?",
        "answer": "Whether groceries are taxed depends on the state and the specific item purchased. Different states establish their own exemption rules for specific grocery items."
      },
      {
        "question": "Do online purchases have sales tax?",
        "answer": "When an online retailer does not collect sales tax on a taxable item, use tax typically applies instead."
      }
    ],
    "sources": [
      {
        "label": "Minnesota Department of Revenue: Sales Tax Rate Calculator",
        "url": "https://www.revenue.state.mn.us/sales-tax-rate-calculator"
      },
      {
        "label": "Streamlined Sales Tax Governing Board",
        "url": "https://www.streamlinedsalestax.org/"
      },
      {
        "label": "Minnesota Department of Revenue: Use Tax for Individuals",
        "url": "https://www.revenue.state.mn.us/use-tax-individuals"
      },
      {
        "label": "Minnesota Department of Revenue: Clothing",
        "url": "https://www.revenue.state.mn.us/clothing"
      }
    ],
    "published": "2026-12-06",
    "updated": "2026-12-06",
    "defaultPreset": {
      "mode": "add",
      "amount": 50,
      "statePct": 7,
      "localPct": 0,
      "quantity": 1
    }
  },
  // Keyword-gap pass (2026-12-06), social-security-payment-schedule-calculator. Prose generated via scripts/lib/content_gen.py (gemini-3.8-flash fallback; drafts + meta in reports/mindmap-pass/2026-12-06-keyword-gap/drafts/).
  {
    "id": "social-security-payment-schedule-calculator",
    "islandId": "social-security-payment-schedule-calculator",
    "label": "Social Security Payment Dates",
    "navOrder": 93,
    "metaTitle": "Social Security Payment Schedule Calculator for 2027",
    "metaDescription": "Find your 2027 Social Security payment dates by birth day and group: Wednesday cycles, the 3rd of the month and SSI, with holiday and weekend moves.",
    "targetKeyword": "social security payment schedule calculator",
    "h1": "Social Security Payment Schedule Calculator",
    "introText": "Your Social Security payment arrives on the second, third or fourth Wednesday of the month, or on the 1st or 3rd, and the calculator below shows each of the 12 months of 2027.\n\nSelect your benefit group and insured worker birth day in the calculator below to view your full 12-month calendar and see every date shifted earlier by a weekend or holiday.",
    "howItWorks": "In our internal calculation, we applied 20 CFR 404.1807 and 20 CFR 416.502 across every month of 2027 to verify benefit delivery dates against 5 U.S.C. 6103 federal holidays. None of the 36 Wednesday payment dates shifts in 2027, while weekend and holiday conflicts shift four payment dates for the 3rd-of-the-month group and three dates for SSI recipients.\n\nIdentify your birth-day group and read your 2027 dates directly from the calendar, but remember that your official written notice from the Social Security Administration controls if it shows a different payment day than the one you read here.\n\nCheck your assigned cohort against your official agency documentation and use our social security payment schedule calculator to track every scheduled deposit date across the entire year.\n\nConditions: Dates are derived by rule from 20 CFR 404.1807, 20 CFR 416.502, SSA POMS GN 02401.035, and 5 U.S.C. 6103. The calculation does not evaluate benefit amounts, eligibility, Medicare Part B deductions, or direct deposit processing speeds.\n\nWhat would change this answer: An individual notice assigning a different date, a revision to federal statutory holidays, or an operational shift published in the official SSA schedule would change these dates.",
    "howItWorksHeading": "Our Takeaway",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Social Security Payment Date Calculator",
        "body": "In our internal calculation, we applied Title 20 of the Code of Federal Regulations, Section 404.1807 ([20 CFR 404.1807](https://www.law.cornell.edu/cfr/text/20/404.1807)) and Section 416.502 ([20 CFR 416.502](https://www.law.cornell.edu/cfr/text/20/416.502)) to every month of 2027 for each payment group, cross-referencing statutory holidays under Title 5 of the United States Code, Section 6103(a) ([5 U.S.C. 6103](https://www.law.cornell.edu/uscode/text/5/6103)). None of the 36 Wednesday benefit dates in 2027 lands on a federal legal holiday, meaning Wednesday distribution dates remain on their scheduled calendar day throughout the entire year.\n\nTo test how your benefit amounts interact with annual cost-of-living updates, use our [Social Security COLA calculator](/social-security-cola-calculator/). If you are deciding when to file for retirement benefits, our [break-even calculator](/social-security-break-even-calculator/) models different claiming ages.\n\nWe modeled three representative operational scenarios for calendar year 2027 to demonstrate how the birth-day formula assigns delivery dates across early, mid, and late parts of each month. Scenario A covers an insured worker born on day 5 of the month (second Wednesday). Scenario B covers an insured worker born on day 15 (third Wednesday). Scenario C covers an insured worker born on day 25 (fourth Wednesday). In all three scenarios, scheduled Wednesday payments encounter zero holiday disruptions in 2027, delivering steady payment intervals across January, June, and December.\n\n| Scenario | Birth Day Group | Assigned Schedule | January 2027 Date | June 2027 Date | December 2027 Date |\n|---|---|---|---|---|---|\n| Scenario A (Day 1 to 10) | Day 5 | Second Wednesday | January 13, 2027 | June 9, 2027 | December 8, 2027 |\n| Scenario B (Day 11 to 20) | Day 15 | Third Wednesday | January 20, 2027 | June 16, 2027 | December 15, 2027 |\n| Scenario C (Day 21 to 31) | Day 25 | Fourth Wednesday | January 27, 2027 | June 23, 2027 | December 22, 2027 |\n\nWhen to walk away (counterexample): Walk away from this result if your written notice from the [Social Security Administration](https://www.ssa.gov/) assigns an alternative payment date, such as the 3rd of the month, or if the agency publishes an operational schedule that overrides standard regulatory timing."
      },
      {
        "heading": "How SSA Assigns Your Payment Day",
        "body": "The Social Security Administration (SSA) determines your monthly payment schedule according to the primary insured worker's date of birth and the date your initial application was filed. Under 20 CFR 404.1807(b)(2), individuals receiving benefits on the earnings record of an insured worker born on the 1st through the 10th of a month are paid on the second Wednesday. Insured individuals born on the 11th through the 20th receive their deposit on the third Wednesday. Those born after the 20th receive their payment on the fourth Wednesday.\n\nThe exact same payment day applies to all individuals who receive benefits on the earnings record of that particular insured individual. Under 20 CFR 404.1807(b)(1), family members, spouses, and children drawing auxiliary or survivor benefits follow the birthday of the primary insured worker rather than their own calendar birth date.\n\nFederal regulations establish specific statutory exceptions that place recipients on fixed calendar dates rather than the rotating Wednesday cycle. Under 20 CFR 404.1807(c)(1), individuals entitled to benefits based on an application filed before May 1, 1997, continue to receive their payments on the 3rd day of the month.\n\nAdditional categories assigned to the 3rd day of the month under 20 CFR 404.1807(c) include:\n\n- Recipients who filed after April 30, 1997, and also become entitled to Supplemental Security Income (SSI) benefits or have income deemed to an SSI beneficiary (20 CFR 404.1807(c)(2)).\n- Beneficiaries who filed after April 30, 1997, and reside in a foreign country (20 CFR 404.1807(c)(3)).\n- Individuals not entitled to SSI whose state of residence pays their Medicare Part B premium under Section 1843 of the Social Security Act (20 CFR 404.1807(c)(4)).\n- Beneficiaries entitled on one record before May 1, 1997, who become entitled on another record without a break in entitlement (20 CFR 404.1807(c)(5)).\n\nFor recipients of Supplemental Security Income (SSI), manner of payment is governed separately under 20 CFR 416.502. Recurring monthly SSI payments are delivered on the first day of each month, representing payment for that specific calendar month. When the 1st lands on a weekend or legal holiday, payment moves to the immediately preceding business day."
      },
      {
        "heading": "2027 Payment Calendar",
        "body": "Under 20 CFR 404.1807(c)(6) and 20 CFR 416.502, whenever a scheduled payment date falls on a Saturday, Sunday, or federal legal holiday, the payment is made on the first preceding day that is not a weekend or holiday. Federal legal holidays established under 5 U.S.C. 6103(a) include New Year's Day (January 1), Martin Luther King Jr. Day (third Monday in January), Washington's Birthday (third Monday in February), Memorial Day (last Monday in May), Juneteenth National Independence Day (June 19), Independence Day (July 4), Labor Day (first Monday in September), Columbus Day (second Monday in October), Veterans Day (November 11), Thanksgiving Day (fourth Thursday in November), and Christmas Day (December 25).\n\nIn 2027, none of the 36 Wednesday distribution dates falls on a federal legal holiday, so every Wednesday payment is paid on its scheduled date. However, several dates for the 3rd-of-the-month group and the SSI 1st-of-the-month group are shifted earlier. For 3rd-of-the-month recipients, January 3, 2027, falls on a Sunday and January 1 is a holiday, which moves the payment to Thursday, December 31, 2026. April 3 falls on a Saturday, moving the payment to Friday, April 2, 2027. July 3 falls on a Saturday, moving the payment to Friday, July 2, 2027. October 3 falls on a Sunday, moving the payment to Friday, October 1, 2027.\n\nFor SSI recipients receiving funds on the 1st, January 1, 2027, is New Year's Day, shifting the payment to Thursday, December 31, 2026. May 1, 2027, falls on a Saturday, shifting payment to Friday, April 30, 2027. August 1, 2027, falls on a Sunday, shifting payment to Friday, July 30, 2027. In accordance with SSA Program Operations Manual System (POMS) GN 02401.035 ([SSA POMS GN 02401.035](https://secure.ssa.gov/poms.Nsf/lnx/0202401035)), the [Department of the Treasury](https://www.fiscal.treasury.gov/) dates monthly SSI checks for the business day immediately preceding the 1st whenever a weekend or holiday occurs.\n\nThe following calendar details every payment date across all benefit groups for each month of 2027 based on regulatory calculation rules.\n\n| Month | Second Wednesday (Birth 1-10) | Third Wednesday (Birth 11-20) | Fourth Wednesday (Birth 21-31) | 3rd of the Month | SSI (1st of Month) |\n|---|---|---|---|---|---|\n| January 2027 | January 13, 2027 | January 20, 2027 | January 27, 2027 | December 31, 2026 (moved) | December 31, 2026 (moved) |\n| February 2027 | February 10, 2027 | February 17, 2027 | February 24, 2027 | February 3, 2027 | February 1, 2027 |\n| March 2027 | March 10, 2027 | March 17, 2027 | March 24, 2027 | March 3, 2027 | March 1, 2027 |\n| April 2027 | April 14, 2027 | April 21, 2027 | April 28, 2027 | April 2, 2027 (moved) | April 1, 2027 |\n| May 2027 | May 12, 2027 | May 19, 2027 | May 26, 2027 | May 3, 2027 | April 30, 2027 (moved) |\n| June 2027 | June 9, 2027 | June 16, 2027 | June 23, 2027 | June 3, 2027 | June 1, 2027 |\n| July 2027 | July 14, 2027 | July 21, 2027 | July 28, 2027 | July 2, 2027 (moved) | July 1, 2027 |\n| August 2027 | August 11, 2027 | August 18, 2027 | August 25, 2027 | August 3, 2027 | July 30, 2027 (moved) |\n| September 2027 | September 8, 2027 | September 15, 2027 | September 22, 2027 | September 3, 2027 | September 1, 2027 |\n| October 2027 | October 13, 2027 | October 20, 2027 | October 27, 2027 | October 1, 2027 (moved) | October 1, 2027 |\n| November 2027 | November 10, 2027 | November 17, 2027 | November 24, 2027 | November 3, 2027 | November 1, 2027 |\n| December 2027 | December 8, 2027 | December 15, 2027 | December 22, 2027 | December 3, 2027 | December 1, 2027 |"
      },
      {
        "heading": "If Your Payment Is Late",
        "body": "If your monthly deposit does not appear on your assigned payment day, compare your deposit records with the assigned date on your official written notice from the SSA. The official schedule and individual award notices are documented on the [SSA Payment Rules Page](https://www.ssa.gov/kc/rp_paybenefits.htm).\n\nIf your payment has not arrived by your scheduled date, contact the Social Security Administration directly."
      },
      {
        "heading": "Who This Is Not For",
        "body": "This payment date schedule is not for individuals seeking benefit amount calculations, early retirement reductions, or eligibility determinations. Our model only identifies statutory calendar distribution dates established by federal regulations.\n\nStandard calendar projections do not model individual administrative delays, representative-payee delays, or state-specific Supplemental Security Income supplement timing differences."
      },
      {
        "heading": "What Would Change Our Answer",
        "body": "Our calculated schedule reflects existing federal regulations in Title 20 of the Code of Federal Regulations and the statutory holiday calendar established under 5 U.S.C. 6103(a). If Congress designates an additional federal legal holiday, payment dates that coincide with that new holiday will shift to the first preceding business day.\n\nSimilarly, if the Social Security Administration publishes an official annual payment calendar that assigns alternative operational processing dates, the agency's published schedule and your individual written notice prevail over our rule-based calculation."
      }
    ],
    "faqs": [
      {
        "question": "When do I get Social Security on the 3rd?",
        "answer": "You receive benefits on the 3rd of the month if you filed your application before May 1, 1997, if you receive both Social Security and Supplemental Security Income, if you live abroad, or if your state pays your Medicare Part B premium under 20 CFR 404.1807(c)."
      },
      {
        "question": "Why was my payment early?",
        "answer": "Your payment arrives early whenever your regular payment day lands on a Saturday, Sunday, or federal legal holiday. Under 20 CFR 404.1807(c)(6) and 20 CFR 416.502, payments scheduled on non-business days shift to the first preceding business day."
      },
      {
        "question": "Who is paid on the second Wednesday?",
        "answer": "Under 20 CFR 404.1807(b)(2), benefits are paid on the second Wednesday of each month to beneficiaries whose payments are based on an insured worker born between the 1st and the 10th day of the month."
      },
      {
        "question": "Can I change my payment day?",
        "answer": "The Social Security Administration assigns your payment day automatically based on birth date and statutory criteria under 20 CFR 404.1807(a). Beneficiaries cannot request a personal change to their assigned payment day outside the statutory exceptions listed in the regulations."
      },
      {
        "question": "Is SSI paid on the 1st?",
        "answer": "Yes, under 20 CFR 416.502, Supplemental Security Income is paid on the first day of each month. When the 1st falls on a weekend or federal holiday, Treasury issues the payment on the immediately preceding business day."
      },
      {
        "question": "How are holidays handled for Wednesday payments?",
        "answer": "If a scheduled Wednesday payment falls on a federal legal holiday listed under 5 U.S.C. 6103, the payment moves to the first preceding day that is not a weekend or holiday. In 2027, none of the 36 scheduled Wednesday payment dates coincides with a federal holiday."
      }
    ],
    "sources": [
      {
        "label": "20 CFR 404.1807, Monthly payment day (Title II)",
        "url": "https://www.law.cornell.edu/cfr/text/20/404.1807"
      },
      {
        "label": "20 CFR 416.502, Manner of payment (SSI)",
        "url": "https://www.law.cornell.edu/cfr/text/20/416.502"
      },
      {
        "label": "SSA Program Operations Manual System GN 02401.035, Supplemental Security Income (SSI) Checks",
        "url": "https://secure.ssa.gov/poms.Nsf/lnx/0202401035"
      },
      {
        "label": "5 U.S.C. 6103, Holidays",
        "url": "https://www.law.cornell.edu/uscode/text/5/6103"
      },
      {
        "label": "Social Security Administration: Paying Monthly Benefits",
        "url": "https://www.ssa.gov/kc/rp_paybenefits.htm"
      }
    ],
    "published": "2026-12-06",
    "updated": "2026-12-06",
    "defaultPreset": {
      "group": "wednesday",
      "birthDay": 15,
      "year": 2027
    }
  },
  // Keyword-gap pass (2026-12-06), home-equity-loan-calculator. Prose via scripts/lib/content_gen.py (drafts + meta in reports/mindmap-pass/2026-12-06-keyword-gap/drafts/).
  {
    "id": "home-equity-loan-calculator",
    "islandId": "home-equity-loan-calculator",
    "label": "Home Equity Loan",
    "navOrder": 94,
    "metaTitle": "Home Equity Loan Calculator: How Much Can You Borrow?",
    "metaDescription": "Estimate how much you can borrow against your home and the fixed monthly payment. Adjust home value, mortgage balance, lender cap, rate, term, and costs.",
    "targetKeyword": "home equity loan calculator",
    "h1": "Home Equity Loan Calculator",
    "introText": "A home equity loan calculator estimates your borrowing limit by multiplying your home value by a lender's combined loan-to-value cap, then subtracting your mortgage balance. At an assumed 80% cap, a $400,000 home with a $250,000 mortgage leaves room for a $70,000 loan. Enter your figures in the calculator below to estimate the limit and a fixed monthly payment.\n\nLeave the amount you want to borrow blank to calculate the maximum, or enter a smaller amount to see its payment.",
    "howItWorks": "Based on our internal calculation, an assumed 80% cap leaves room for a $70,000 home equity loan on a $400,000 home with a $250,000 mortgage. Borrowing that full amount at an illustrative fixed 8% for 15 years produces a calculated $668.96 monthly payment. Changing the lender's cap or the loan terms changes the estimate.\n\nBorrow only the amount the payment and your plan justify, even when the assumed cap allows more. A higher mortgage balance can erase the room entirely: $330,000 leaves a $0 maximum under the modeled 80% cap. Walk away if the payment strains your budget or the spending would not build value or cash flow. Enter your planned amount, lender cap, rate, term, and costs in the home equity loan calculator.\n\nConditions: The examples assume a $400,000 home, a $250,000 mortgage, a fixed 8% rate, a 15-year term, and no closing costs included in the payment. The CLTV cap is lender-set; the table models 70%, 80%, and 85% as assumptions.\n\nWhat would change this answer: A different lender cap, home value, mortgage balance, rate, term, or treatment of closing costs changes the estimate. Repeated draws call for a HELOC calculation instead of a fixed lump-sum payment.",
    "howItWorksHeading": "Our Takeaway",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Home Equity Loan Calculator",
        "body": "The home equity loan calculator separates the most you could borrow under an assumed lender cap from the amount you choose to borrow. Its limit uses home value, mortgage balance, and a combined loan-to-value (CLTV) cap. Its fixed-payment estimate also uses the interest rate and term you enter. Closing costs appear separately; they are not included in the modeled payment.\n\nIn our internal calculation, we modeled three CLTV caps for a $400,000 home with a $250,000 mortgage. Each row assumes you borrow the full amount permitted by that cap, take a 15-year fixed loan, and pay an illustrative 8% rate. The 80% cap permits $70,000, with a calculated payment of $668.96 a month. Raising the assumed cap to 85% permits $90,000, but the payment rises to $860.09. Lowering the cap to 70% cuts the limit to $30,000 and the payment to $286.70.\n\nThese are borrowing-limit scenarios, not lender offers. The lender sets its cap, and you must enter the rate and term you want to model. You can reproduce a row by entering its figures in the calculator and leaving the requested amount blank. Then enter the amount you would choose to borrow, even if the displayed maximum is higher. For a comparison with a line you can draw from more than once, use the [HELOC calculator](/heloc-calculator/). Walk away from this result if the payment strains your budget or the borrowing would fund spending that does not build value or cash flow. Your home secures the loan, and missed payments put it at risk.\n\n| Assumed lender CLTV cap | Maximum loan | Monthly payment | Total interest | Equity left |\n|---|---|---|---|---|\n| 70% | $30,000 | $286.70 | $21,605.21 | $120,000 |\n| 80% | $70,000 | $668.96 | $50,412.16 | $80,000 |\n| 85% | $90,000 | $860.09 | $64,815.64 | $60,000 |"
      },
      {
        "heading": "How Home Equity Loan Borrowing Limits Work",
        "body": "A CLTV cap limits the total borrowing against the home in this calculator. Multiply the home value by the assumed cap, then subtract the existing mortgage balance. At the modeled 80% cap, 80% of $400,000 is $320,000; subtracting the $250,000 mortgage leaves $70,000. The 80% figure is an editable assumption, not a cap that every lender offers.\n\nHome equity and room under a CLTV cap answer different questions. In the 80% scenario, the home has $150,000 in value above the existing $250,000 mortgage. The modeled loan limit is $70,000 because the assumed cap leaves part of that equity outside the amount available to borrow. If you take the full $70,000, the calculated equity left is $80,000 and the combined loan-to-value after borrowing is 80%.\n\nA positive equity figure does not guarantee borrowing room. Change only the mortgage balance to $330,000 while keeping the $400,000 value and 80% cap. The balance already puts combined loan-to-value at 82.5%, so the calculated maximum is $0. Enter a different value or lender cap if those assumptions change; increasing the mortgage balance reduces the available room under a fixed cap.\n\nThe [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-home-equity-loan-and-a-home-equity-line-of-credit-heloc-en-247/) describes a home equity loan as a specific amount borrowed against the equity in your home. The formula here estimates a limit under your entered figures. It does not decide whether a lender will approve a loan: credit, income, debt-to-income, and appraisal rules are outside this calculation. Ask a prospective lender for the cap and terms it would apply before treating an estimate as an available loan."
      },
      {
        "heading": "Fixed Payment and Total Interest",
        "body": "The fixed-payment estimate spreads the loan amount and interest across the term you enter. The calculator models level monthly payments at the entered rate. It shows the payment for the amount used in the calculation, which may be less than the maximum allowed under your assumed CLTV cap. Entering a requested amount lets you compare a smaller loan with the full-limit result.\n\nFor the modeled $70,000 loan at an illustrative 8% over 15 years, the calculated monthly payment is $668.96 and total interest is $50,412.16. The interest figure comes from the unrounded payment calculation across the full term, less the $70,000 borrowed. Multiplying the displayed, rounded monthly payment can produce a slightly different total. Neither figure includes closing costs in the payment.\n\nLook at both outputs before choosing an amount. The maximum answers how much room the assumed cap leaves; the payment answers what the modeled fixed loan would require each month. In our three scenarios, moving from a 70% to an 85% cap increases the permitted loan from $30,000 to $90,000. Borrowing the full higher amount also raises the modeled monthly payment from $286.70 to $860.09 and total interest from $21,605.21 to $64,815.64.\n\nA shorter or longer term changes the level-payment calculation, so enter the term you want to examine rather than treating the 15-year example as a required choice. The rate matters as well: the 8% used here is an illustration, not a supplied rate or offer. If an offered rate or term differs, put those terms into the calculator and use the revised payment to make your decision.\n\nClosing costs need their own check. Enter them to keep the displayed cost alongside the borrowing and payment figures, but do not assume the modeled monthly payment finances those costs. If costs would be added to a loan, the payment on the resulting amount would differ from a payment calculated without them. Compare the amount you would borrow and the costs you would pay under the terms you are considering."
      },
      {
        "heading": "Home Equity Loan vs Home Equity Line of Credit",
        "body": "A home equity loan provides a lump sum, while a home equity line of credit (HELOC) lets you draw from an available limit more than once. The CFPB says a home equity loan may carry a fixed or adjustable rate. This calculator deliberately models a fixed rate and level payments, so its payment does not describe every home equity loan.\n\nThe CFPB says a HELOC usually has an adjustable rate. Its payment can also vary with the outstanding balance. That makes a single fixed-loan payment a poor substitute for a line-of-credit calculation. Use the [HELOC vs home equity loan](/compare/heloc-vs-home-equity-loan/) comparison to examine the borrowing structures, then enter line-of-credit assumptions in the [HELOC calculator](/heloc-calculator/) if repeated draws fit the way you would borrow.\n\nThe borrowing question comes before the payment comparison. If you know the amount you would take as a lump sum, enter that requested amount here and examine its fixed-payment estimate. If you would draw money multiple times, compare a HELOC estimate instead of reading this calculator's full-limit payment as a forecast of those draws. Neither calculation turns an assumed cap or rate into a lender commitment.\n\nThe CFPB also notes that, when you already have a mortgage, either form of home equity borrowing would be a second mortgage paid in addition to the first. Judge the estimated new payment alongside that existing obligation. If the combined payments would strain your budget, a borrowing limit alone is not a reason to take the loan."
      },
      {
        "heading": "Who This Home Equity Loan Estimate Is Not For",
        "body": "Do not use the fixed-payment result to plan an adjustable-rate loan. The CFPB says a home equity loan can have an adjustable rate, while this calculator holds the entered rate fixed throughout the term. Ask for the proposed rate terms and use the fixed-payment result only if a fixed-rate scenario is the one you intend to compare.\n\nThis estimate is also a poor basis for taking the full available loan when you need less. At the illustrative 80% cap, the maximum is $70,000. Enter the amount you would use instead of leaving the requested amount blank; the payment should reflect your planned borrowing, not merely the room under the assumed cap. If a lower amount meets your purpose, the maximum remains a limit rather than a target.\n\nPeople having trouble paying an existing mortgage should take a different next step. The [CFPB's home equity borrowing guidance](https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-home-equity-loan-and-a-home-equity-line-of-credit-heloc-en-247/) says to talk to a housing counselor before taking out a home equity loan or HELOC in that situation. The calculated maximum does not include your existing mortgage payment, and missed payments on a loan secured by the home put the home at risk.\n\nIf you do not want to secure the borrowing with your home, compare [home equity loan vs personal loan](/compare/home-equity-loan-vs-personal-loan/) rather than relying on this calculator to choose for you. The calculator shows the modeled home equity loan amount and payment. It does not calculate the terms of the alternative."
      },
      {
        "heading": "What Would Change Our Answer",
        "body": "A different lender CLTV cap changes the maximum before any payment calculation begins. Our modeled home and mortgage support $30,000 at 70%, $70,000 at 80%, and $90,000 at 85%. Enter the cap a lender would use rather than assuming the default 80% applies. A lower home value or higher mortgage balance reduces the room under a fixed cap; a higher value or lower balance increases it.\n\nA different rate, term, or borrowing amount changes the modeled fixed payment and total interest. The table holds the home value, mortgage balance, rate, and term steady so you can see the effect of changing the cap. It does not show what would happen under another rate or term. Change one input at a time in the calculator if you want to see which assumption changes your result.\n\nFees change the cost you must consider even though the modeled payment excludes closing costs. Enter the closing costs you expect to compare with the displayed loan and interest figures. If costs would be rolled into borrowing, calculate the payment using the amount that would be financed. Do not read the separate closing-cost display as proof those costs are included in the monthly payment.\n\nOur recommendation would change if the amount needed, the terms available, or the risk to your home changed. A higher permitted limit alone does not improve a payment you cannot comfortably make. If you need access to money through repeated draws, use the HELOC comparison and calculator instead of forcing that borrowing pattern into a fixed lump-sum estimate."
      },
      {
        "heading": "Choosing a Home Equity Loan Amount",
        "body": "Choose the amount to model from the borrowing you plan, then use the cap result as a boundary. Leaving the requested amount blank answers the maximum-loan question. Filling it in answers the separate payment question for the amount you enter. If the request exceeds the assumed cap, read the calculator's warning and reduce the request or revisit the lender-cap assumption.\n\nThe $330,000 mortgage-balance example is a useful check on that boundary. A $400,000 home can have $70,000 of equity above that balance, yet the modeled 80% cap leaves $0 available to borrow. If the calculator shows no room, changing the loan term or interest rate cannot create room under that same value, balance, and cap. Recheck the inputs and ask a lender which cap it would apply.\n\nOnce the requested amount fits within the assumed limit, look at the monthly payment, total interest, closing costs, and equity left together. The payment is for the new modeled loan; an existing mortgage remains payable as well. If the new payment would strain your budget, enter a smaller requested amount or walk away from home-secured borrowing."
      }
    ],
    "faqs": [
      {
        "question": "How much can I borrow with a home equity loan?",
        "answer": "Under this calculator's limit formula, multiply your home value by the assumed lender CLTV cap and subtract your mortgage balance. A $400,000 home and $250,000 mortgage leave a calculated $70,000 maximum at an assumed 80% cap. That is an estimate under entered assumptions, not a loan offer. Change the cap to the figure a lender would use; the maximum falls when the cap falls or the mortgage balance rises."
      },
      {
        "question": "What is combined loan-to-value?",
        "answer": "Combined loan-to-value compares borrowing secured by the home with the home's value. In the modeled 80% scenario, a $250,000 existing mortgage plus a $70,000 home equity loan reaches the assumed cap on a $400,000 home. The cap is an editable lender assumption in this calculator. Use the cap that applies to the terms you are considering rather than treating 80% as a rule for every loan."
      },
      {
        "question": "Is a home equity loan a second mortgage?",
        "answer": "Yes, if you already have a mortgage, the [CFPB explains](https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-home-equity-loan-and-a-home-equity-line-of-credit-heloc-en-247/) that a home equity loan would be a second mortgage paid in addition to the first. The monthly payment shown here covers only the new modeled loan. Include the existing mortgage payment when deciding whether you could manage both."
      },
      {
        "question": "What happens if I miss payments on a home equity loan?",
        "answer": "Your home secures the loan, so missed payments put the home at risk. Do not treat a calculated borrowing maximum as an amount you must take. Enter the amount you plan to borrow and judge its payment against your budget. If you are having trouble paying an existing mortgage, the [CFPB says to talk to a housing counselor](https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-home-equity-loan-and-a-home-equity-line-of-credit-heloc-en-247/) before taking out home equity borrowing."
      },
      {
        "question": "How is a home equity loan different from a HELOC?",
        "answer": "A home equity loan gives you a lump sum, while a HELOC allows multiple draws from an available limit. The CFPB says home equity loans may have fixed or adjustable rates; HELOCs usually have adjustable rates and payments that vary with the outstanding balance. This page models a fixed loan. Use the [HELOC calculator](/heloc-calculator/) for a line-of-credit estimate."
      },
      {
        "question": "How does the loan term change the payment?",
        "answer": "The term changes how the calculator spreads repayment of the entered loan amount at a fixed rate. The table uses a 15-year term, so its payments apply only to that modeled term and rate. Enter the term you want to examine and compare both the new monthly payment and total interest. The CLTV-based maximum does not change merely because you edit the term."
      },
      {
        "question": "Does the monthly payment include closing costs?",
        "answer": "No. The calculator displays entered closing costs separately from its modeled fixed monthly payment. If costs would be financed, a payment calculated without that added borrowing would not describe the financed amount. Keep the costs beside the interest and payment figures when comparing terms, and calculate the payment using the amount that would be borrowed."
      },
      {
        "question": "Can I have equity but no room for a home equity loan?",
        "answer": "Yes, under an assumed CLTV cap. With a $400,000 home and $330,000 mortgage balance, the modeled 80% cap leaves a $0 maximum even though the home's value exceeds the balance. The existing balance already puts combined loan-to-value at 82.5%. Recheck the home value, balance, and lender cap; changing only the rate or term will not create borrowing room under those same limit inputs."
      }
    ],
    "sources": [
      {
        "label": "CFPB: What is the difference between a home equity loan and a HELOC?",
        "url": "https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-home-equity-loan-and-a-home-equity-line-of-credit-heloc-en-247/"
      }
    ],
    "published": "2026-12-06",
    "updated": "2026-12-06",
    "defaultPreset": {
      "homeValue": 400000,
      "mortgageBalance": 250000,
      "maxCltvPct": 80,
      "requested": 0,
      "ratePct": 8,
      "termYears": 15,
      "closingCosts": 0
    }
  },
  // Keyword-gap pass (2026-12-06), property-tax-calculator. Prose via scripts/lib/content_gen.py (drafts + meta in reports/mindmap-pass/2026-12-06-keyword-gap/drafts/).
  {
    "id": "property-tax-calculator",
    "islandId": "property-tax-calculator",
    "label": "Property Tax",
    "navOrder": 95,
    "metaTitle": "Property Tax Calculator: Estimate Your Annual Bill",
    "metaDescription": "Estimate annual property tax and monthly escrow using your home's value, assessment ratio, exemptions, and local rate in percent or mills.",
    "targetKeyword": "property tax calculator",
    "h1": "Property Tax Calculator",
    "introText": "Annual property tax is taxable assessed value multiplied by the local tax rate. On a $300,000 home with a 100% assessment ratio, a $50,000 exemption, and a 1.1% rate, the estimated bill is $2,750 a year.\n\nEnter your own figures in the property tax calculator below. It does not supply local rates or assessment ratios.",
    "howItWorks": "Calculate an annual estimate by applying your entered rate to taxable assessed value. Our three-scenario calculation shows why the ratio, exemption, and rate unit all need to match the figures you mean to model: two cases produced a $2,750 bill from different inputs, while removing the exemption raised the modeled bill to $3,300.\n\nIf your estimate differs from your bill, identify the differing assessment, exemption, rate, or levy before changing a housing budget. Consider an appeal only if your assessment looks inaccurate, for example if it is higher than comparable homes or than your local assessment ratio implies. Copy the applicable figures from your tax bill into the property tax calculator.\n\nConditions: The estimate applies to the market value, assessment ratio, exemptions, and rate the reader enters. Rates and ratios are local, and the calculator supplies neither.\n\nWhat would change this answer: A reassessment, different exemption, changed levy, or item omitted from the calculator can change the bill. The tax bill controls the amount charged.",
    "howItWorksHeading": "Our Takeaway",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Property Tax Calculator",
        "body": "The property tax calculator turns your entered value, assessment ratio, exemptions, and rate into an estimated annual bill and monthly escrow amount. The example inputs are placeholders. Replace them with figures from your tax bill or local assessor before using the result for a housing budget.\n\nIn our internal calculation, we modeled three bills for a $300,000 home. With a 100% assessment ratio, a $50,000 exemption, and a 1.1% rate, the taxable value is $250,000 and the bill is $2,750. Remove the exemption while keeping the other inputs fixed, and the modeled bill is $3,300. The change comes from taxing the full $300,000 rather than $250,000.\n\nThe third case uses different inputs: a 50% ratio, a $25,000 exemption, and a rate of 22 mills. Its taxable value is $125,000, and its bill is also $2,750. Matching bills do not mean the assessment or rate is the same. You can reproduce each row by entering its inputs in the calculator. If you want to place the monthly amount beside a home payment, use the [mortgage calculator with taxes and insurance](/mortgage/piti-calculator/).\n\n| Scenario | Market value | Assessment ratio | Exemption | Entered rate | Taxable value | Annual bill | Monthly estimate |\n|---|---|---|---|---|---|---|---|\n| With exemption | $300,000 | 100% | $50,000 | 1.1% | $250,000 | $2,750 | $229.17 |\n| Without exemption | $300,000 | 100% | $0 | 1.1% | $300,000 | $3,300 | $275.00 |\n| Lower ratio, rate in mills | $300,000 | 50% | $25,000 | 22 mills | $125,000 | $2,750 | $229.17 |\n\nWalk away from this result if your bill includes a different assessed value or levies the calculator omits. Use the bill's figures instead. A difference between the estimate and the bill alone does not establish a case for an assessment appeal."
      },
      {
        "heading": "How Property Tax Is Calculated",
        "body": "Property tax starts with taxable assessment, which is assessed value minus granted exemptions. The [New York State Department of Taxation and Finance](https://www.tax.ny.gov/pit/property/learn/proptaxcalc.htm) expresses the calculation as taxable assessment multiplied by the property tax rate per thousand. The calculator accepts a rate as a percent, in mills, or in dollars per $1,000, then applies the equivalent rate to the taxable value.\n\nFor the calculator's examples, assessed value equals market value multiplied by the assessment ratio you enter. That ratio is an input, not a figure the calculator assigns to your location. At a $300,000 market value and a 100% ratio, the modeled assessed value is $300,000. Subtract the example's $50,000 exemption to get $250,000 in taxable value. Applying the entered 1.1% rate produces a $2,750 annual estimate.\n\nA mill is $1 of tax per $1,000 of taxable value, equivalent to 0.1%. That unit changes how a rate is written; it does not change the value being taxed. In the modeled lower-ratio case, 22 mills is a 2.2% rate. Applying it to $125,000 in taxable value produces the same $2,750 bill as the first case. Enter the unit shown on your tax bill so the calculator interprets the rate correctly.\n\nNew York's published example shows a taxable assessment of $150,000 taxed at $50 per $1,000, producing a $7,500 bill. It also shows how a taxing jurisdiction derives a rate: subtract non-property-tax revenue from its budget to get the tax levy, then divide the levy by total taxable assessed value and express the result per $1,000. That example explains the arithmetic. It is not a rate to enter for another property."
      },
      {
        "heading": "Find Your Local Rate",
        "body": "Your local tax bill or assessor's record supplies the rate and assessment figures this calculator cannot supply. Copy the rate together with its unit. A number expressed in mills must go into the mills setting; a number expressed as dollars per $1,000 belongs in that setting. Enter exemptions as dollars only when they apply to the assessment you are modeling.\n\nKeep the assessed value on the record separate from your estimate of market value. The calculator asks for market value and an assessment ratio because those inputs let you model an assessed value. If your record shows an assessed value that differs from the model, use the record to identify the difference before relying on the annual result. Changing the rate to force a match would hide which input needs attention.\n\nRates come from local taxing jurisdictions. The [Texas Comptroller of Public Accounts](https://comptroller.texas.gov/taxes/property-tax/) says Texas has no state property tax and that local taxing units set its property tax rates. The Comptroller directs most appraisal and property-tax questions to a local appraisal district or tax assessor-collector. That is why this calculator contains no Texas rate and no rate for any other location.\n\nA tax bill may also reflect more than one taxing jurisdiction. New York names school districts, municipalities, counties, and special districts in its explanation of property taxes. If the rate you have is tied to only one part of your bill, a calculation using that rate will not represent the whole bill. Use the bill's applicable figures when comparing its total with the estimate."
      },
      {
        "heading": "Reading the Property Tax Calculator Results",
        "body": "The annual property tax result is an estimate based on the inputs you provide. The monthly escrow figure spreads that annual estimate across monthly payments; it does not establish the amount on a mortgage statement. In the first modeled case, the $2,750 annual bill corresponds to $229.17 a month. Without the $50,000 exemption, the modeled annual bill is $3,300 and the monthly figure is $275.00.\n\nThe assessed-value and taxable-value results show where exemptions enter the calculation. Assessed value comes from the entered market value and ratio. Taxable value then reflects the entered exemption. Read those outputs before focusing on the final bill: a mistyped ratio can change assessed value, while an exemption entered for the wrong property can change taxable value.\n\nThe calculator also displays the rate as a percent and the estimated bill as a share of market value. Those outputs help you read an entry made in mills or dollars per $1,000 alongside an entry made as a percent. The bill still depends on taxable value. Do not replace the taxable-value calculation with a percentage of market value merely because the calculator displays that comparison.\n\nFor a housing-payment estimate, carry the monthly tax figure into the [mortgage calculator with taxes and insurance](/mortgage/piti-calculator/). Keep the tax bill beside the calculator as you enter the figures. If its assessed value, exemption, or listed levies differ from your inputs, revise the inputs or treat the result as a limited estimate."
      },
      {
        "heading": "Why Your Bill Changes",
        "body": "A property tax bill can change when the assessment, exemptions, or a taxing jurisdiction's levy changes. New York's tax department says changes in budgets, revenue, total taxable assessed value, and the distribution of a levy among municipalities can affect a bill. Its explanation also identifies changes in a property's assessment or exemptions. A higher modeled market value by itself does not tell you which of those figures changed on an actual bill.\n\nThe calculator's expected-yearly-increase field projects a bill from the increase you enter. Starting with the modeled $2,750 bill and entering 3% produces $2,832.50 in year 2, $2,917.47 in year 3 (the unrounded value is $2,917.475, and each year is rounded to the cent), $3,005.00 in year 4, and $3,095.15 in year 5. That projection is arithmetic on an assumed increase. It does not predict a local levy, a reassessment, or an exemption decision.\n\nUse the projection to see how an entered increase changes a housing budget over time. Use the actual tax bill to identify the reason a real bill changed. If an assessment changed, compare it with comparable homes and your local assessment ratio before considering an appeal. If the assessment is fair but the bill rose, New York's explanation points instead to taxing jurisdictions' budgets and expenditures as matters to raise with the relevant local forum.\n\nThe estimate also leaves out caps, abatements, credits, and additional levies that may affect a particular bill. Do not assume an omitted item always raises the result or always lowers it. Compare the bill's listed amounts with the calculator inputs, then use the bill when you need the amount charged."
      },
      {
        "heading": "Who This Property Tax Calculator Is Not For",
        "body": "The property tax calculator is not a substitute for a tax bill when you need the amount charged for a property. It uses a reader-entered ratio, exemption, and rate, and it does not supply local figures. If you have a bill, use its assessed value and listed charges to understand the amount due. Use the calculator to model how different entered figures affect an estimate.\n\nIt is also a poor basis for deciding to appeal solely because its answer differs from the bill. A missing levy or a different exemption can account for a mismatch without showing that the assessment is too high. New York's tax department says to consider whether the assessment is accurate first. If your assessment looks inaccurate, for example if it is higher than comparable homes or than your local assessment ratio implies, the [property tax appeal](/guides/property-tax-appeal/) guide is the relevant next read.\n\nOur answer would change if the inputs on a local bill differ from those used here. A different assessment ratio changes assessed value. A different exemption changes taxable value. A different rate or additional levy changes the estimated charge. Replace the modeled input with the applicable local figure rather than treating the example's $2,750 result as a local quote."
      }
    ],
    "faqs": [
      {
        "question": "How do I calculate my annual property tax?",
        "answer": "Find the taxable assessed value, then multiply it by the applicable property tax rate. For the calculator's model, multiply market value by the assessment ratio and subtract the entered exemption to get taxable value. A $300,000 home modeled at a 100% ratio with a $50,000 exemption has $250,000 in taxable value. At the entered 1.1% rate, its estimated annual bill is $2,750. Use figures from your own tax bill rather than treating those example inputs as local figures."
      },
      {
        "question": "What is a mill in property tax?",
        "answer": "One mill means $1 of tax per $1,000 of taxable value, equivalent to 0.1%. The calculator lets you enter a rate in mills instead of converting it yourself. In our modeled example, a 22-mill rate applied to $125,000 in taxable value produces a $2,750 annual bill. Select mills only if that is the unit used for the rate you are entering."
      },
      {
        "question": "What is an assessment ratio?",
        "answer": "In this calculator, the assessment ratio is the percentage of entered market value used to model assessed value. At a $300,000 market value, entering 50% gives the model a $150,000 assessed value. The calculator does not determine the ratio for your property. Use the figure applicable to your local assessment rather than copying a ratio from an example."
      },
      {
        "question": "How do I find my property tax rate?",
        "answer": "Use the rate and unit on your tax bill or local taxing records. Rates are set locally; the [Texas Comptroller's property tax page](https://comptroller.texas.gov/taxes/property-tax/) directs appraisal and property-tax questions to local appraisal districts or tax assessor-collectors in Texas. The calculator stores no local rates, so an example rate cannot stand in for the one applicable to your property."
      },
      {
        "question": "Why did my property tax bill go up?",
        "answer": "A changed assessment, exemption, or levy can change the bill. The [New York tax department's calculation explanation](https://www.tax.ny.gov/pit/property/learn/proptaxcalc.htm) also identifies changes in taxing-jurisdiction budgets, revenue, and total taxable assessed value. Compare the figures on the bills for the periods in question to identify what changed; the calculator's yearly projection cannot identify the cause of an actual increase."
      },
      {
        "question": "How much should I allow for property tax each month?",
        "answer": "Use the calculator's monthly escrow output as a budgeting estimate based on your entered annual bill. The modeled $2,750 annual bill corresponds to $229.17 a month. If you are estimating a broader home payment, enter the tax amount in the [mortgage calculator with taxes and insurance](/mortgage/piti-calculator/). Use the tax bill for the amount charged."
      },
      {
        "question": "Should I appeal if the calculator shows a lower bill?",
        "answer": "A lower estimate alone is not a reason to appeal. The calculator may omit a levy or use an assessment, exemption, or rate that differs from your bill. Compare the bill's assessed value with market value first. If your assessment looks inaccurate, for example if it is higher than comparable homes or than your local assessment ratio implies, read the [property tax appeal](/guides/property-tax-appeal/) guide for the next step."
      }
    ],
    "sources": [
      {
        "label": "New York State Department of Taxation and Finance: How property taxes are calculated",
        "url": "https://www.tax.ny.gov/pit/property/learn/proptaxcalc.htm"
      },
      {
        "label": "Texas Comptroller of Public Accounts: Property tax",
        "url": "https://comptroller.texas.gov/taxes/property-tax/"
      }
    ],
    "published": "2026-12-06",
    "updated": "2026-12-06",
    "defaultPreset": {
      "marketValue": 300000,
      "assessmentRatioPct": 100,
      "exemptions": 50000,
      "rate": 1.1,
      "unit": "percent",
      "annualIncreasePct": 0
    }
  },
  // Autocomplete pass (2026-12-09), hsa-calculator. Prose via scripts/lib/content_gen.py (draft + meta in reports/mindmap-pass/run-2026-12-09-autocomplete/drafts/).
  {
    "id": "hsa-calculator",
    "islandId": "hsa-calculator",
    "label": "HSA",
    "navOrder": 96,
    "metaTitle": "HSA Calculator: 2026 Tax Savings and 20-Year Growth",
    "metaDescription": "Calculate your 2026 HSA tax savings and balance growth. See federal, FICA, and state tax deductions compared to a taxable account.",
    "targetKeyword": "hsa calculator",
    "h1": "HSA Calculator",
    "introText": "A health savings account (HSA) saves on taxes based on your contribution and tax rate while letting your balance compound for qualified medical use. For 2026, the contribution limit is $4,400 for self-only coverage and $8,750 for family coverage under a qualifying high deductible health plan (HDHP). Eligible account holders aged 55 or older can contribute an extra $1,000 catch-up amount. The total tax savings equal your annual contribution multiplied by the sum of your federal income tax bracket, state tax rate, and the 7.65% payroll tax deduction.\n\nFor example, an individual with self-only coverage contributes $4,400 through payroll deductions in the 22% federal tax bracket with a 0% state tax rate. The first-year tax saving is $1,304.60, which represents 29.65% of the total contribution. The net out-of-pocket cost is $3,095.40 for that year. Over 20 years at an assumed 7% annual return, the tax-free HSA balance grows to $193,006.78. An equivalent taxable account reaches $124,699.43 after accounting for a 15% tax on investment gains, leaving the HSA ahead by $68,307.35.",
    "howItWorks": "The calculator determines your upfront tax deduction with this formula: total tax savings = annual contribution × (federal income tax rate + state income tax rate + payroll tax rate). The payroll tax rate is 7.65% when you contribute through an employer salary reduction arrangement. If you make direct deposits yourself, the calculator sets the payroll tax savings to 0%. You can verify your federal rate using our [tax bracket calculator](/tax-bracket-calculator/) before running the numbers. On a $4,400 contribution at a 22% federal rate, the formula calculates an upfront reduction of $1,304.60.\n\nContributions made through an employer section 125 cafeteria plan escape employment taxes entirely under [IRS Publication 15](https://www.irs.gov/publications/p15). That payroll deduction avoids the 6.2% Social Security tax and the 1.45% Medicare tax. In scenario A, this payroll benefit saves $336.60 each year on a $4,400 deposit. Direct deposits made outside of payroll still qualify for an income tax deduction, but they do not reduce your payroll taxes. That single difference accounts for the gap between payroll deductions and direct deposits.\n\nState income taxes apply on top of federal deductions in states that conform to federal tax rules. If your state income tax rate is 5%, that percentage is added directly to your savings calculation. In scenario B, a family contributing $8,750 in the 24% federal bracket with a 5% state tax rate saves $3,206.88 in year one. That total represents a 36.65% combined tax reduction on the contribution. If your state taxes HSA accounts, you should enter 0% for the state tax field.\n\nThe calculator models investment growth by compounding your full contribution annually at the start of each year. Over 20 years at a 7% annual return, scenario A accumulates $26,092 in cumulative tax savings alongside a final balance of $193,006.78. A taxable account receiving the same net annual investment of $3,095.40 grows to $124,699.43 after a 15% capital gains tax. This investment compounding demonstrates the core advantages outlined in our [HSA triple tax advantage](/guides/hsa-triple-tax-advantage/) guide.",
    "howItWorksHeading": "How the HSA Tax Saving Is Calculated",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Your HSA Tax Savings and Balance",
        "body": "Your annual HSA tax savings equal your total yearly deposit multiplied by your combined federal, state, and payroll tax rates, up to the 2026 limits of $4,400 for self-only or $8,750 for family coverage.\n\nIn our internal calculation, we modeled three readers over 20 years at a 7% return using the 2026 limits in [IRS Publication 969](https://www.irs.gov/publications/p969) and the payroll rule in [IRS Publication 15](https://www.irs.gov/publications/p15).\n\n| Reader | Yearly saving | 20-year HSA balance | Taxable account after tax |\n|---|---|---|---|\n| Scenario A (Self-only, 22% federal, 0% state, payroll) | $1,304.60 | $193,006.78 | $124,699.43 |\n| Scenario B (Family, 24% federal, 5% state, payroll) | $3,206.88 | $383,820.30 | $223,307.01 |\n| Scenario C (Self-only, 22% federal, 0% state, direct deposit) | $968.00 | $193,006.78 | $138,259.49 |\n\nIn Scenario A, the individual invests $4,400 annually with an initial net cost of $3,095.40. Over 20 years, total tax savings reach $26,092, and the HSA ends $68,307.35 ahead of the taxable account. In Scenario B, the family deposits $8,750 each year at a net cost of $5,543.12. Cumulative tax savings total $64,137.50, and the HSA outperforms the taxable balance by $160,513.29. In Scenario C, depositing directly without payroll deductions lowers annual savings to $968.00. The net annual cost rises to $3,432, leaving the 20-year taxable account at $138,259.49 and the HSA ahead by $54,747.28.\n\nIf investment returns are 0% over 20 years, the 20-year HSA balance is $88,000, which matches total deposits. If half the funds are spent on healthcare bills each year while half remain invested at 7%, the 20-year balance in Scenario A becomes $96,503.39. Check your marginal tax rate on our [tax bracket calculator](/tax-bracket-calculator/) to see your own brackets.\n\nSkip or reduce HSA contributions if you do not have qualifying HDHP coverage, because contributions are not allowed without an eligible health plan. You should also reduce deposits if your household cash flow cannot cover the mandatory $1,700 self-only or $3,400 family deductible. Enrolling in Medicare sets your HSA contribution limit to zero. Non-medical withdrawals are taxed as ordinary income and, before age 65, carry an additional 20% tax, which can outweigh the tax-free growth.\n\nOur takeaway: for readers with qualifying HDHP coverage who can pay routine medical bills from regular cash flow, maximum funding through payroll deductions is worth it because it stacks federal, payroll, and state tax savings. Skip or reduce contributions when coverage is not HSA-eligible, when cash flow cannot absorb the deductible, or in a state that taxes HSA accounts. Our basis is our internal calculation, and this conclusion changes if IRS limits change or you lack HDHP coverage."
      },
      {
        "heading": "2026 Limits and HDHP Rules",
        "body": "The Internal Revenue Service establishes annual contribution caps and health plan eligibility benchmarks under [IRS Publication 969](https://www.irs.gov/publications/p969). The 2025 edition of Publication 969 states the 2026 limits in a tip.\n\nIRS Publication 969 lists the 2026 HSA contribution limits as $4,400 for self-only coverage and $8,750 for family coverage. Account owners aged 55 or older before the close of the tax year can add a $1,000 catch-up contribution. A married couple where both spouses are 55 or older can each contribute an additional $1,000, provided each spouse maintains their own separate HSA. You can review our [average HSA balance by age](/guides/average-hsa-balance-by-age/) guide to track balance benchmarks across age groups.\n\nTo qualify for an HSA, your health coverage must meet statutory HDHP definitions under IRS Publication 969. For 2026, the minimum annual deductible is $1,700 for self-only coverage and $3,400 for family coverage. The maximum annual limit on out-of-pocket expenses is $8,500 for self-only plans and $17,000 for family plans. \n\nBeginning with the first month you are enrolled in Medicare, your HSA contribution limit is zero. Qualified medical expenses incurred by you, your spouse, and any dependents you claim can be paid tax-free from your HSA, even if your spouse is covered under a separate non-HDHP policy. The medical expenses must occur after the HSA is established.\n\nPayroll contributions break down evenly across common payroll schedules. For self-only coverage at the $4,400 maximum, the contribution is $169.23 biweekly over 26 paychecks or $183.33 twice monthly over 24 paychecks. For family coverage at the $8,750 maximum, the contribution equals $336.54 biweekly over 26 paychecks. You can evaluate your net take-home pay using our [paycheck calculator](/paycheck-calculator/)."
      },
      {
        "heading": "What the Calculator Leaves Out",
        "body": "The calculator provides an estimate based on standardized assumptions, but individual financial and tax situations introduce specific exceptions.\n\nSpecific rules not modeled in the core calculation include:\n\n* State tax non-conformity: According to the [California Franchise Tax Board 2025 Schedule CA (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html), California does not conform to federal HSA rules. Employer contributions reported on Form W-2 in box 12 under code W are added back to California taxable income, and interest or investment earnings are taxable in the year earned. Readers in other states should enter 0% in the calculator if they are unsure of local rules.\n* Employer contributions: Employer contributions are not modeled in the calculator.\n* Investment management fees: Investment fees are excluded from the projected balance calculations.\n* Social Security wage base limit: Under IRS Publication 15, the 6.2% Social Security tax applies only to earnings up to the $184,500 wage base for 2026. For income earned above $184,500, payroll contributions yield only the 1.45% Medicare tax savings rather than the full 7.65% FICA rate.\n* Non-medical withdrawal penalties: If you withdraw funds for expenses other than qualified medical costs, the amount is included in gross income and, before age 65, hit with an additional 20% tax under IRS Publication 969; the additional tax does not apply after you are disabled, reach age 65 or die.\n\nEnter your own tax bracket and state income tax rate in the HSA calculator above to see your exact savings."
      }
    ],
    "faqs": [
      {
        "question": "How much should I contribute to HSA per paycheck?",
        "answer": "To reach the 2026 limit of $4,400 for self-only coverage, contribute $169.23 biweekly across 26 paychecks or $183.33 across 24 paychecks. For family coverage with an $8,750 limit, contribute $336.54 biweekly over 26 pay periods."
      },
      {
        "question": "What are the new HSA rules for 2026?",
        "answer": "For 2026, IRS Publication 969 lists the contribution limit as $4,400 for self-only coverage and $8,750 for family plans. High deductible health plans must carry an annual deductible of at least $1,700 for self-only or $3,400 for families. Out-of-pocket maximum expenses cannot exceed $8,500 for individuals or $17,000 for families."
      },
      {
        "question": "What is the smartest way to use an HSA?",
        "answer": "The most effective approach is max-funding the account through payroll deductions while paying medical bills from current cash flow. This strategy secures federal income tax savings, state tax deductions, and a 7.65% FICA payroll reduction. Over 20 years at a 7% return, a maxed self-only balance can compound to $193,006.78 tax-free."
      },
      {
        "question": "Can my wife use my HSA if she's not on my insurance?",
        "answer": "Yes, you can use your HSA funds to pay for your spouse's qualified medical expenses. IRS Publication 969 confirms that tax-free distributions cover medical expenses for you, your spouse, and any dependents you claim. This rule applies even if your spouse is covered under a separate health insurance policy."
      },
      {
        "question": "Is an HSA calculator accurate?",
        "answer": "The calculator provides an accurate estimate based on federal tax rules, stated investment returns, and standard payroll tax rates. It does not model employer matching contributions, individual investment fees, or non-conforming state tax adjustments. It also assumes your income sits below the $184,500 Social Security wage base."
      },
      {
        "question": "Is an HSA worth it?",
        "answer": "An HSA is worth it for individuals with qualifying HDHP coverage who can cover their deductible from existing cash flow. Contributing through payroll provides an immediate 29.65% tax reduction in the 22% federal bracket with no state income tax. The account is not suitable if you lack an HDHP or expect to use the funds for non-medical expenses before age 65."
      },
      {
        "question": "Does California tax HSA contributions?",
        "answer": "Yes, California law does not conform to federal tax treatment for health savings accounts. Under California Franchise Tax Board Schedule CA instructions, employer contributions are added back to taxable income. In addition, interest and investment earnings inside the HSA are taxed in the year they are earned."
      },
      {
        "question": "HSA vs FSA: which saves more tax?",
        "answer": "For 2026, the HSA contribution limits are $4,400 for individuals and $8,750 for families. Review our [HSA vs FSA](/compare/hsa-vs-fsa/) guide for detailed plan comparisons. HSA earnings and distributions are tax-free when used for qualified medical expenses."
      }
    ],
    "sources": [
      {
        "label": "IRS Publication 969, Health Savings Accounts and Other Tax-Favored Health Plans (2026 limits in its tip)",
        "url": "https://www.irs.gov/publications/p969"
      },
      {
        "label": "IRS Publication 15 (2026), Employer's Tax Guide",
        "url": "https://www.irs.gov/publications/p15"
      },
      {
        "label": "California Franchise Tax Board: 2025 Schedule CA (540) instructions",
        "url": "https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html"
      }
    ],
    "published": "2026-12-09",
    "updated": "2026-12-09",
    "defaultPreset": {
      "coverage": "self",
      "age55": false,
      "contribution": 4400,
      "fedBracketPct": 22,
      "stateRatePct": 0,
      "payroll": true,
      "returnPct": 7,
      "years": 20
    }
  },
  // Tool-usage pass (2026-12-09). Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-12-09-tool-usage/drafts/).
  {
    "id": "save-our-homes-cap-calculator",
    "islandId": "save-our-homes-cap-calculator",
    "label": "Save Our Homes",
    "navOrder": 97,
    "metaTitle": "Save Our Homes Calculator: Florida Cap & Portability",
    "metaDescription": "Calculate your Florida Save Our Homes assessment cap, projected tax savings, and homestead portability under section 193.155 with our free calculator.",
    "targetKeyword": "save our homes calculator",
    "h1": "Save Our Homes Cap Calculator",
    "introText": "Under Florida law, your homestead assessed value rises each year by the lower of 3% or the prior calendar year CPI-U change, and never above just value. Property must receive the homestead exemption to qualify for this cap under [section 193.155](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0193/Sections/0193.155.html).\n\nConsider an assessed value of $250,000 on a home with a just value of $400,000. Assume the market value grows at 6% each year. Under the 2026 cap of 2.7% published in the [Florida Department of Revenue table](https://floridarevenue.com/property/Documents/SaveOurHomes.pdf), the assessed value after 5 years reaches $285,622. Over the same 5 years, the just value grows to $535,290. That growth creates an assessment gap of $249,668. At a total millage rate of 17 mills, that gap saves $4,244 in property tax during the fifth year alone.",
    "howItWorksHeading": "Our Takeaway",
    "howItWorks": "When you remain in your permanent residence, the Save Our Homes cap holds your assessed value below market value by limiting yearly increases to the lower of 3% or inflation. As long as local market prices increase faster than the statutory cap, your annual tax savings continue to compound. Selling your residence resets your property assessment to full just value on January 1 of the following year. If you establish a replacement Florida homestead, portability rules let you transfer up to $500,000 of that accumulated assessment gap. These outcomes reflect our internal modeling under statutory formulas rather than an individualized tax guarantee. The projected financial advantage shrinks if CPI-U inflation falls, if market value stays flat, or if market price drops below assessed value.\n\nYour actual tax bill depends on local millage rates and official assessments set directly by your county property appraiser. If you believe your base market valuation exceeds fair market value, review [how to appeal a property tax assessment](/guides/property-tax-appeal/) before your county deadline. Enter your current assessed value, market valuation, and millage into the Save Our Homes cap calculator above to project your future assessment path.",
    "sectionsFirst": true,
    "sections": [
      { "heading": "How We Modeled the Cap", "body": "A tighter statutory cap holds down assessed value, which widens the assessment gap and increases your annual property tax savings.\n\nIn our internal modeling, we ran three caps on a $250,000 assessment and a $400,000 just value growing 6% a year, using section 193.155 and the Florida Department of Revenue table.\n\n| Cap | Year-5 assessed value | Year-5 just value | Gap | Tax saved in year 5 at 17 mills |\n|---|---|---|---|---|\n| 3.0% (statutory maximum) | $289,819 | $535,290 | $245,472 | $4,173 |\n| 2.7% (2026 cap) | $285,622 | $535,290 | $249,668 | $4,244 |\n| 1.5% (illustrative low cap) | $269,321 | $535,290 | $265,969 | $4,521 |\n\nWhen to walk away (counterexample): skip this projection after a sale, because a change of ownership resets assessed value to full just value as of the next January 1. You should also disregard these projections when just value stays flat. For example, with a $250,000 starting assessment and a flat $300,000 just value at a 3% cap, the capped assessment catches up to just value in year 7, eliminating all tax savings from that point forward. The calculation also fails if market price falls below assessed value, as assessed value is automatically lowered to just value. Our [Florida Amendment 3 property tax calculator](/florida-amendment-3-calculator/) prices the separate non-school exemption adjustments alongside this cap. The figures above use baseline example assumptions of 6% annual growth and 17 mills, while 2.7% reflects the 2026 published cap rather than a known 2027 rate." },
      { "heading": "How the Cap Is Set", "body": "Section 193.155 of the Florida Statutes dictates that homestead property is reassessed annually on January 1. The increase in assessed value from the prior year cannot exceed the lower of 3% or the percentage change in the Consumer Price Index for All Urban Consumers (CPI-U), U.S. city average, all items, for the preceding calendar year as initially reported by the U.S. [Bureau of Labor Statistics](https://www.bls.gov/cpi/). Furthermore, subsection 2 mandates that if the capped assessed value would ever exceed market value, the assessed value is lowered to match just value. Only real property that currently receives a valid homestead exemption qualifies under subsection 6.\n\nThe Florida Department of Revenue publishes an updated historical table each January listing the applicable CPI-U changes alongside the official cap:\n\n| Year | CPI change | Cap |\n|---|---|---|\n| 2026 | 2.7% | 2.7% |\n| 2025 | 2.9% | 2.9% |\n| 2024 | 3.4% | 3.0% |\n| 2023 | 6.5% | 3.0% |\n| 2022 | 7.0% | 3.0% |\n| 2021 | 1.4% | 1.4% |\n| 2020 | 2.3% | 2.3% |\n\nThe official cap for 2027 remains unknown until the Bureau of Labor Statistics initially reports the final calendar-year 2026 CPI figures. Our interactive tool calculates each projected year by taking the lower of the prior assessed value multiplied by one plus the cap, or the projected just value. The tool restricts custom cap inputs to between 0% and 3% because Florida law sets a strict 3% ceiling. The history note on the 2026 statute records that section 193.155 was amended by chapter 2026-239, with those amendments first taking effect on the 2027 tax roll." },
      { "heading": "What Resets Your Assessment", "body": "A change of ownership completely removes the accumulated cap benefit and resets the property's assessed value to just value as of the next January 1. Under subsection 3 of section 193.155, a change of ownership includes any sale, foreclosure, or transfer of legal or beneficial title. The statute outlines specific exceptions that prevent a reset, such as transfers of title between husband and wife. Newly completed improvements, additions, or structural changes are also assessed at full just value on January 1 following substantial completion under subsection 4. If an entered assessed value is higher than just value, the tool automatically resets the starting assessment down to just value.\n\nOur calculator isolates the basic growth cap mechanics and excludes several complex statutory scenarios:\n\n- Calamity and misfortune assessment adjustments under subsection 4\n- Joint ownership splits, allocations, and spouse designations\n- Local millage rate fluctuations over time\n- Personal exemption deductions\n\nVoters approved Amendment 3 on November 3, 2026. Our [Florida Amendment 3 property tax calculator](/florida-amendment-3-calculator/) page reports Save Our Homes rules as unchanged and reports a separate 5% cap on non-homestead parcels; we have not read the amendment text, so check with your county property appraiser. Renters, owners of non-homestead property, and taxpayers seeking an exact millage bill should not rely on this calculator." },
      { "heading": "Moving and Portability", "body": "Homestead portability allows Florida homeowners to transfer their accumulated assessment differential from an abandoned homestead to a new primary residence. Subsection 8 of section 193.155 provides that a homeowner qualifies for portability if they held a homestead exemption on January 1 of any of the 3 immediately preceding years. A husband and wife who both resided on the previous homestead are each treated as having received the exemption. The maximum differential that can ever be transferred to a new property is $500,000.\n\nThe statutory transfer formula depends directly on the relative value of your replacement home. When upsizing to a home where just value is greater than or equal to the prior home, the new assessed value equals the new just value minus the accumulated gap, capped at $500,000. For instance, moving from a home with a $600,000 just value and a $300,000 assessed value into a $750,000 home results in an assessed value of $450,000, preserving the full $300,000 gap. When downsizing to a less expensive home, the new assessed value equals the new just value divided by the prior just value and multiplied by the prior assessed value. Selling that same $600,000 home to buy a $450,000 residence produces a new assessed value of $225,000, transferring a $225,000 gap. If a homeowner leaves a home with a $2,000,000 just value and a $500,000 assessed value to purchase a $2,500,000 home, the statutory $500,000 limit binds, establishing a new assessment of $2,000,000 instead of carrying the entire $1,500,000 difference.\n\nTo claim this tax benefit, you must file the state portability form alongside your homestead application with your [county property appraiser](https://floridarevenue.com/property/Pages/LocalOfficials.aspx) by March 1. If you miss that statutory deadline, you may still submit the application and file a petition with your local value adjustment board. If a move is part of a retirement plan, our [retirement income calculator](/retirement/retirement-income-calculator/) shows how long your savings last. Check your exact just and assessed values before completing your homestead portability paperwork." },
    ],
    "faqs": [
      { "question": "Who qualifies for Save Our Homes in Florida?", "answer": "Property that receives a Florida homestead exemption qualifies for the Save Our Homes assessment cap under section 193.155. The cap takes effect on January 1 of the year after the homestead exemption is first granted. Eligibility for the underlying homestead exemption is determined by your [county property appraiser](https://floridarevenue.com/property/Pages/LocalOfficials.aspx)." },
      { "question": "How much can my assessed value go up each year under Save Our Homes?", "answer": "Your assessed value cannot increase by more than the lower of 3% or the prior calendar year change in the Consumer Price Index. The assessed value can never exceed the property's just value. In years where inflation exceeds 3%, the annual increase is capped at exactly 3%." },
      { "question": "Is the Save Our Homes cap 3% every year?", "answer": "No, the cap is not 3% every year. It equals the statutory 3% ceiling only when calendar-year CPI inflation reaches or exceeds that level. When prior-year inflation is lower, such as 2.7% in 2026 or 1.4% in 2021, the lower rate becomes the official cap." },
      { "question": "What is the Save Our Homes cap for 2027?", "answer": "The 2027 cap is not yet known. It will equal the lower of 3% or the calendar-year 2026 CPI-U change as initially reported by the U.S. Bureau of Labor Statistics. For 2026, the Florida Department of Revenue set the cap at 2.7%." },
      { "question": "Does the Save Our Homes cap lower my property tax?", "answer": "The cap does not directly reduce tax rates, but it keeps your assessed value below market value during inflationary periods. In our baseline five-year model, holding back assessment increases generated an annual tax saving of $4,244 at 17 mills. Your actual savings depend on local millage rates and how quickly market value rises." },
      { "question": "What happens to my Save Our Homes assessment if I sell?", "answer": "Selling your property triggers a change of ownership that eliminates the existing cap. The property's assessed value resets to full just value on January 1 of the year following the sale. A buyer purchasing a $750,000 home without portability will be assessed at the full $750,000." },
      { "question": "How does Save Our Homes portability work?", "answer": "Portability lets you carry part of your assessment gap to a new Florida homestead if you received a homestead exemption as of January 1 of any of the 3 immediately preceding years. When moving to a home of equal or greater value, you can transfer up to $500,000 of your accumulated differential. When moving to a less expensive home, the transferred benefit is reduced proportionally." },
      { "question": "Does Amendment 3 change Save Our Homes?", "answer": "Our [Florida Amendment 3 property tax calculator](/florida-amendment-3-calculator/) page reports that Save Our Homes rules and personal exemptions are unchanged, but we have not reviewed the amendment text, so confirm with your [county property appraiser](https://floridarevenue.com/property/Pages/LocalOfficials.aspx). The same page reports a separate cap on non-homestead parcels, which is not the Save Our Homes cap." },
    ],
    "sources": [
      { "label": "Florida Statutes 193.155: Homestead assessments (2026)", "url": "http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0193/Sections/0193.155.html" },
      { "label": "Florida Department of Revenue: Save Our Homes table (revised January 2026)", "url": "https://floridarevenue.com/property/Documents/SaveOurHomes.pdf" },
      { "label": "Florida Department of Revenue: county property appraisers", "url": "https://floridarevenue.com/property/Pages/LocalOfficials.aspx" },
      { "label": "U.S. Bureau of Labor Statistics: Consumer Price Index", "url": "https://www.bls.gov/cpi/" },
    ],
    "published": "2026-12-09",
    "updated": "2026-12-09",
    "defaultPreset": {"assessedValue": 250000, "justValue": 400000, "justGrowthPct": 6, "capPct": 2.7, "years": 5, "mills": 17, "newJustValue": 0},
  },
  // Tool-usage pass (2026-12-09). Prose generated via scripts/lib/content_gen.py (meta beside the draft in reports/mindmap-pass/2026-12-09-tool-usage/drafts/).
  {
    "id": "home-office-deduction-calculator",
    "islandId": "home-office-deduction-calculator",
    "label": "Home Office Deduction",
    "navOrder": 98,
    "metaTitle": "Home Office Deduction Calculator: Simplified vs Actual",
    "metaDescription": "Compare the simplified and actual home office deduction methods. See the $1,500 cap, break-even expenses, income limits, and how much you can write off.",
    "targetKeyword": "home office deduction calculator",
    "h1": "Home Office Deduction Calculator",
    "introText": "The simplified method gives a deduction of $5 per square foot up to 300 square feet, which sets a $1,500 maximum, while the actual expense method deducts your business share of home costs limited by what the business earns. An employee receives a $0 deduction under both methods according to [IRS Publication 587](https://www.irs.gov/publications/p587).\n\nFor example, take a 150 sq ft office inside a 1,500 sq ft home with $24,000 in yearly mortgage interest, property taxes, and operating expenses. The simplified method returns a $750 deduction. The actual expense method claims a 10% share of those costs, which yields a $2,400 deduction.",
    "howItWorksHeading": "Our Takeaway",
    "howItWorks": "The simplified method is fastest to calculate and caps out at $1,500. The actual expense method yields a larger write-off whenever your business share and yearly expenses exceed $5 per square foot of total home space, such as a 10% share of $24,000 producing $2,400. The actual method needs records, is limited by business income, and involves depreciation rules that create sale consequences not modeled here. If you itemize deductions on Schedule A, the actual method only creates an extra write-off for the operating-expense share. The outcome flips in favor of the simplified method if your yearly expenses fall below $5 per square foot of home space (if you itemize, count only operating costs and depreciation), if the income limit binds your deduction, or if you work as an employee. These comparisons reflect our internal modeling of Publication 587 rules and do not constitute individual tax advice.\n\nUse our [self-employment tax calculator](/self-employment-tax/) to see what you set aside for self-employment tax. Run your specific office area, full home footage, and annual household expenses in the home office deduction calculator above to compare your deductions.",
    "sectionsFirst": true,
    "sections": [
      { "heading": "How We Modeled the Two Methods", "body": "The actual expense method delivers a larger deduction whenever yearly home expenses exceed $5 per square foot of total living area.\n\nIn our internal modeling, we ran three office sizes in a 1,500 sq ft home with $24,000 of yearly home expenses, using the rules in IRS Publication 587.\n\n| Office size | Business share | Simplified | Actual expenses |\n|---|---|---|---|\n| 100 sq ft | 6.7% | $500 | $1,600 |\n| 150 sq ft | 10% | $750 | $2,400 |\n| 300 sq ft | 20% | $1,500 | $4,800 |\n\nWhen to walk away (counterexample): skip the actual method when your home costs fall below $5 per square foot of living space; if you itemize deductions, count only operating costs plus depreciation, because mortgage interest and real estate taxes are already deductible on Schedule A. In a 1,500 sq ft home with $6,000 in annual expenses, an actual 10% share produces $600 while the simplified method delivers $750. Skip the actual method if you do not keep records. Employees must walk away from both methods because Publication 587 sets their deduction to $0. For a renter whose gross business income barely exceeds unrelated business expenses, the income limit cuts both methods to the same figure, and only the actual method carries the unallowed operating costs forward. For an owner, the limit applies under the actual method only to operating expenses and depreciation, after the business share of mortgage interest and real estate taxes. These figures represent modeled scenarios rather than a verified tax outcome for any specific filer. To see the self-employment tax side, use our [1099 tax calculator](/self-employment-tax/1099-tax-calculator/)." },
      { "heading": "Simplified Method Rules", "body": "The simplified method calculates your deduction using a prescribed rate of $5 per square foot for qualified business space. The allowable area cannot exceed 300 square feet, which fixes the maximum possible deduction at $1,500 per tax year. Publication 587 cites Revenue Procedure 2013-13. You choose the simplified option each tax year by claiming it on a timely filed original return, and that election becomes irrevocable once made.\n\nUnder this method, you cannot deduct actual household operating expenses or claim depreciation on the home. Depreciation for the business area is deemed zero for the year. Choosing the simplified route does not forfeit mortgage interest, real estate taxes, or casualty losses, which remain deductible as personal expenses on Schedule A if you itemize. Any disallowed actual expense carryovers from prior years cannot be deducted in a simplified year, but they remain intact to carry forward to the next year you use actual expenses.\n\nThe deduction is limited to the smaller of $5 times your allowable area or gross business income minus business expenses unrelated to the home. Unrelated expenses include advertising, wages, supplies, business dues, and equipment depreciation. If these unrelated expenses exceed your gross revenue from the home business, your deduction becomes zero for the year.\n\nPart-year space use requires finding the average monthly allowable square footage. You add the allowable square feet used in each month, capped at 300 square feet per month, and divide that sum by 12. A month with fewer than 15 days of qualifying business use counts as zero. In Publication 587 Example 1, a taxpayer using 420 sq ft from July 20 to the end of the year earns an average of 125 allowable square feet. That calculation takes zero for the first 7 months and 300 square feet for 5 qualifying months divided by 12. Self-employed Schedule C filers figure this deduction using the Simplified Method Worksheet found in the Instructions for Schedule C." },
      { "heading": "Actual Expense Method Rules", "body": "The actual expense method determines your write-off by multiplying total home costs by your business percentage. You calculate this percentage by dividing the business square footage by the total home area using any reasonable method. For example, a 240 sq ft dedicated office inside a 1,200 sq ft house represents a 20% business share.\n\nIf gross business income equals or exceeds all business costs, you deduct the full business share of mortgage interest, real estate taxes, operating expenses, and home depreciation. When business earnings are limited, expenses must be deducted in a precise statutory order. The business portion of mortgage interest and real estate taxes applies first, operating expenses such as insurance and utilities apply second, and home depreciation applies last.\n\nYour deduction for operating expenses and depreciation cannot exceed gross business income minus two items: the business portion of mortgage interest and taxes, and all business expenses unrelated to the home. If you are self-employed, do not include one-half of your self-employment tax in those unrelated expenses. Any operating costs or depreciation disallowed by this cap carry over to the next tax year you use actual expenses. You can claim that carryover in the future whether or not you still reside in the same house.\n\nPart-year users can only deduct actual costs incurred during the months the home was actively used for business. If you launch your home business on July 1, you can only tally household expenses paid during the final six months of the year.\n\nPublication 587 illustrates this limitation with a worked example using a 20% business share and $6,000 in gross business income. The filer claims $3,000 as the 20% share of mortgage interest and real estate taxes, alongside $2,000 in unrelated business costs. These entries reduce the deduction limit for remaining home expenses to $1,000. The 20% share of maintenance, insurance, and utilities equals $800, which leaves $200 of allowed depreciation out of $1,600 in total depreciation. The unallowed $1,400 of depreciation carries over into 2026.\n\nSelf-employed filers report the actual expense deduction, limits, and carryovers on Form 8829. For homeowners who itemize on Schedule A, mortgage interest and real estate taxes are already deductible personal costs. In our base model of $24,000 in total costs, $8,000 covers operating expenses, which equals $5.33 per home square foot. The actual method only adds a net write-off of $533 for a 100 sq ft office, $800 for a 150 sq ft office, and $1,600 for a 300 sq ft office compared to itemizing on Schedule A alone." },
      { "heading": "Who Can Not Claim It", "body": "Employees who work from home cannot claim a home office deduction under either method. Figure A in Publication 587 establishes that using any part of your home as an employee yields no tax deduction.\n\nSelf-employed workers must satisfy regular and exclusive business use tests to claim any home office write-off. Exclusive use requires using a specific area of your home solely for your trade or business. Using an office space for both personal activities and business work fails the exclusive use test entirely.\n\nQualifying spaces must serve exclusively and regularly as your principal place of business, or as a location to meet clients, patients, or customers during normal operations. A separate structure not attached to your home qualifies if used for business. Qualifying uses also include certain storage use on a regular basis, rental use, or use as a daycare facility. Review our detailed guide on [home office deduction rules and the exclusive-use test](/guides/home-office-deduction/) before claiming your space. Confirm that your work area meets regular and exclusive business use criteria before you enter your figures into the calculator." },
    ],
    "faqs": [
      { "question": "How to determine deduction for home office?", "answer": "You determine your deduction by comparing the simplified method against the actual expense method. The simplified method multiplies qualifying business space by $5 per square foot up to 300 square feet. The actual expense method multiplies total home costs by your business percentage, subject to business income caps." },
      { "question": "What is the maximum you can write off for home office?", "answer": "The maximum deduction under the simplified method is $1,500 per year. The actual expense method does not have a fixed dollar cap in Publication 587. Your actual write-off is bounded only by your home expenses, business area ratio, and the gross-income limit." },
      { "question": "Where can I find the simplified method worksheet for Schedule C?", "answer": "The simplified worksheet appears in the Instructions for Schedule C. Publication 587 also prints a copy of this worksheet near the end of the text. Filers calculate their allowable square footage and gross income limitations on this sheet." },
      { "question": "Is the simplified or actual method better for a home office?", "answer": "The actual method pays more when your yearly home expenses exceed $5 per square foot of total home space (if you itemize, count only operating costs and depreciation). In our baseline model, a 150 sq ft office yielded $2,400 with actual expenses versus $750 under the simplified method. The simplified option works better if your expenses are low or you want to avoid tracking detailed receipts." },
      { "question": "Can employees deduct a home office?", "answer": "No, employees cannot deduct home office expenses. Publication 587 Figure A states that using a home office as an employee produces no deduction. This restriction applies to both the simplified method and the actual expense method." },
      { "question": "How is the simplified method figured if I used my office for part of the year?", "answer": "Part-year space use is calculated using your average monthly allowable square footage. You tally the allowable square feet for each month, capped at 300 square feet per month, and divide by 12. Any month with fewer than 15 qualifying business days counts as zero square feet." },
      { "question": "What happens if my business income is too low for the home office deduction?", "answer": "A home office deduction under the simplified method cannot exceed gross business income minus business expenses unrelated to the home. Under the actual method, that limit applies to operating expenses and depreciation only, after the business share of mortgage interest and real estate taxes. In our model with a $500 net limit and no mortgage interest or taxes (a renter), both methods come to $500, and only the actual method carries the unallowed operating costs forward." },
      { "question": "Do I still deduct mortgage interest and property taxes with the simplified method?", "answer": "Yes, you do not lose these deductions when choosing the simplified method. Mortgage interest and real estate taxes remain classified as personal itemized deductions. You can deduct them in full on Schedule A if you itemize." },
    ],
    "sources": [
      { "label": "IRS Publication 587 (2025): Business Use of Your Home", "url": "https://www.irs.gov/publications/p587" },
    ],
    "published": "2026-12-09",
    "updated": "2026-12-09",
    "defaultPreset": {"employee": false, "officeSqft": 150, "homeSqft": 1500, "monthsUsed": 12, "mortgageInterest": 12000, "realEstateTaxes": 4000, "operatingExpenses": 8000, "depreciation": 0, "grossIncome": 60000, "otherExpenses": 10000},
  },
  // Autocomplete pass (2026-12-16), student-loan-calculator. Prose generated via scripts/lib/content_gen.py (gemini-3.8-flash fallback; drafts + meta in reports/mindmap-pass/runs/2026-12-16-autocomplete/drafts/).
  {
    "id": "student-loan-calculator",
    "islandId": "student-loan-calculator",
    "label": "Student Loan",
    "navOrder": 99,
    "metaTitle": "Student Loan Calculator: Payment, Interest and Payoff Date",
    "metaDescription": "Calculate your monthly student loan payment, total interest, and payoff date under 2026-27 federal rates. See how extra monthly payments cut your balance.",
    "targetKeyword": "student loan calculator",
    "h1": "Student Loan Calculator: Payment, Interest and Payoff Date",
    "introText": "On a $30,000 balance repaid over an illustrative 10-year term, your monthly payment is $340.95 at the 6.52% undergraduate federal Direct Loan rate for loans first disbursed July 1, 2026 through June 30, 2027, requiring $10,913.92 in total interest across 120 payments.\n\nThis calculator estimates your monthly payment, total interest charge, total lifetime cost, and final payoff date based on your outstanding principal balance, annual interest rate, and repayment term in years. For borrowers holding federal debt first disbursed between July 1, 2026, and June 30, 2027, the tool includes preset buttons for standard undergraduate, graduate unsubsidized, and PLUS loans.\n\nIf you hold loans disbursed before July 2026, carry private debt, or have refinanced, you can type your servicer rate directly into the interest rate field to model your amortization schedule. A 10-year term is the legacy Standard plan and the shortest Tiered Standard tier, and loans first disbursed on or after July 1, 2026 get a term set by balance, so enter the term from your servicer and confirm the details on studentaid.gov. Our [standard repayment plan guide](/guides/student-loan-standard-repayment-plan/) explains how terms are set. Adding an optional extra monthly payment shows immediately how many months you eliminate from your repayment schedule and the dollar amount of interest you save over the life of the loan.",
    "howItWorks": "For a borrower with fixed-rate federal or private loans on a set term, the calculator's payment estimates what you owe each month, and an extra payment applied to principal saves more interest at higher rates, so the 9.07% PLUS balance gains most.\n\nIn our internal calculation using the [Federal Student Aid](https://fsapartners.ed.gov/knowledge-center/library/electronic-announcements/2026-06-04/interest-rates-federal-direct-loans-first-disbursed-between-july-1-2026-and-june-30-2027) 2026-27 rate schedule, an extra $100 monthly payment on a $30,000 balance saves $3,359.17 at 6.52%, $4,342.76 at 8.07%, and $5,019.18 at 9.07%, while shortening repayment by nearly three full years in each case.\n\nWalk away from this tool if you are on an income-driven plan, in deferment, or in default, because your monthly obligation follows income formulas or administrative rules that fixed level-payment amortization does not model.\n\nConditions: Applies to fixed-rate federal or private student loans on level repayment schedules without active deferment, forbearance, or income-driven adjustments.\n\nWhat would change our answer: The verdict and payment numbers flip if your loans carry interest rates from earlier disbursement windows, if interest capitalizes, or if you enroll in an income-driven repayment plan.",
    "howItWorksHeading": "Our Takeaway on Student Loan Payments",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Your Student Loan Payment, Total Interest and Payoff Date",
        "body": "Your monthly payment on a fixed-term loan follows the fixed-rate amortization equation: payment = P x r / (1 - (1 + r)^-n), where P represents the loan balance, r is your monthly interest rate calculated as the annual rate divided by 12, and n represents the total number of monthly billing cycles. On a 10-year term, n equals 120 months.\n\nApplying this standard formula to a $30,000 balance over 10 years at the 2026-27 undergraduate rate of 6.52% gives a monthly payment of $340.95. Over 120 billing periods, total payments amount to $40,913.92, which consists of the original $30,000 principal plus $10,913.92 in cumulative interest. At zero percent interest, that same $30,000 debt across 10 years would require an even $250.00 monthly payment. Interest adds $90.95 to each monthly payment.\n\nThe calculator processes your loan balance, interest rate, term length, and extra monthly contribution to generate an immediate payoff summary and an annual amortization schedule. The inputs and outputs reflect level-payment amortization.\n\nBorrowers comparing other fixed-rate loans can use our standalone [loan payment calculator](/loan-payment-calculator/), while this page provides federal rate presets, a payoff date, and a year-by-year schedule for student debt.\n\n- Balance: The outstanding principal balance owed across your loan accounts.\n- Interest Rate: Your fixed annual percentage rate, selectable via 2026-27 federal Direct Loan presets or custom entry.\n- Term in Years: Your repayment window. The calculator starts at an illustrative 10 years, so enter the term from your servicer.\n- Extra Monthly Payment: Additional cash applied directly to principal reduction each billing cycle.\n- Outputs: Level monthly payment, total interest paid, total loan cost, months to payoff, and overall calendar payoff date."
      },
      {
        "heading": "2026-27 Federal Rates and What They Cost on $30,000",
        "body": "Federal student loan interest rates are set once a year by formulas in the Higher Education Act of 1965. Each rate is the high yield of the May 10-year Treasury Note auction plus a fixed add-on for the loan type. For all federal Direct Loans first disbursed between July 1, 2026, and June 30, 2027, the benchmark 10-year Treasury auction yield was 4.468%, establishing fixed rates across three distinct loan categories.\n\nIn our internal calculation, we ran the amortization formula for three [2026-27 federal Direct Loan rates](https://fsapartners.ed.gov/knowledge-center/library/electronic-announcements/2026-06-04/interest-rates-federal-direct-loans-first-disbursed-between-july-1-2026-and-june-30-2027) on $30,000 over 10 years to determine the baseline monthly obligation, total financing expense, and the financial impact of a recurring $100 monthly prepayment against principal. The underlying statutory margin is 2.05% for Direct Subsidized and Unsubsidized loans for undergraduate students (6.52% total), 3.60% for Direct Unsubsidized loans for graduate and professional students (8.07% total), and 4.60% for Direct PLUS Loans for parents of dependent undergraduate students and for graduate or professional students (9.07% total).\n\nThe scenario model shows that higher rates raise borrowing costs and make each prepaid dollar save more. On a $30,000 balance, moving from the undergraduate rate of 6.52% to the PLUS rate of 9.07% adds $40.21 to each monthly payment and $4,825.85 in cumulative interest charges over a 10-year term. Contributing an extra $100 each month reduces the repayment timeline from 120 months down to 86 months for undergraduate debt, and down to 85 months for graduate and PLUS debt.\n\nComparison of 2026-27 Federal Direct Loan Rates on a $30,000 Balance Over 10 Years\n\n| Loan Category & Rate | Base Monthly Payment | Total Interest (10 Yr) | Total Lifetime Cost | Payoff With +$100/mo | Interest Saved (+$100/mo) |\n| :--- | :--- | :--- | :--- | :--- | :--- |\n| Direct Undergraduate (6.52%) | $340.95 | $10,913.92 | $40,913.92 | 86 months (saves 34 mos) | $3,359.17 |\n| Direct Graduate Unsubsidized (8.07%) | $365.09 | $13,811.20 | $43,811.20 | 85 months (saves 35 mos) | $4,342.76 |\n| Direct PLUS Loan (9.07%) | $381.16 | $15,739.77 | $45,739.77 | 85 months (saves 35 mos) | $5,019.18 |\n\nWhen to walk away (counterexample): Walk away if you are repaying federal student loans under an income-driven repayment plan, or if your loans are currently paused in deferment or forbearance. On income-driven plans, your required monthly payment is set by income or rules rather than your loan balance or repayment term, so a fixed-term amortization does not apply. Borrowers on income-driven plans should review available [forgiveness programs](/guides/student-loan-forgiveness-programs/) rather than prepaying principal on a fixed-term schedule."
      },
      {
        "heading": "How Extra Payments Cut Months and Interest",
        "body": "Extra payments accelerate loan payoff by retiring principal earlier than scheduled, which reduces the remaining balance upon which interest is calculated. Because interest is calculated on the remaining balance, a smaller principal balance generates lower interest charges throughout every subsequent billing cycle.\n\nOn an undergraduate loan of $30,000 at 6.52%, adding $100 per month raises your total monthly outlay to $440.95. This continuous prepayment reduces your required repayment period from 120 months to 86 months, eliminating nearly three full years of payments. Cumulative interest drops from $10,913.92 to $7,554.74, generating a total direct cash savings of $3,359.17.\n\nPrepayments save more as the interest rate rises. For graduate borrowers carrying $30,000 at 8.07%, an identical $100 extra payment trims 35 months off the schedule and preserves $4,342.76 in interest. For PLUS borrowers at 9.07%, that same $100 monthly addition cuts the term to 85 months and saves $5,019.18 in cumulative interest charges.\n\nPrepayments only produce these savings when your loan servicer applies the extra funds directly toward the principal balance. Because the servicer decides allocation, verify that excess funds are applied directly to principal to shorten your term and save interest.\n\n- Rate Effect: Higher-interest obligations generate greater savings per dollar of prepayment.\n- Term Compression: A consistent $100 monthly extra contribution eliminates approximately 34 to 35 months of payments on a 10-year $30,000 balance.\n- Servicer Allocation: Extra payments reduce interest only if applied to principal, which the servicer decides."
      },
      {
        "heading": "Federal vs Private Loans in the Calculator",
        "body": "This calculator amortizes both federal and private student loans using standard fixed-term mathematics, but borrowers must account for structural differences in how interest rates, terms, and borrower protections operate across loan types. The preset buttons on the calculator apply strictly to federal Direct Loans first disbursed between July 1, 2026, and June 30, 2027.\n\nFederal Direct Loans carry fixed statutory interest rates established by congressional legislation. Federal student loans are also subject to statutory borrowing limits. Borrowers evaluating total federal capacity can verify annual and aggregate thresholds via our guide on [federal borrowing limits](/guides/student-loan-borrowing-limits/).\n\nPrivate student loans, by contrast, require you to enter the rate provided by your lender or servicer. Private loans may feature fixed interest rates or variable rates. If you carry a variable-rate private loan, this calculator models your payments accurately only for periods where the rate remains constant; any benchmark movement will adjust your actual monthly obligation and total interest.\n\nBorrowers in severe default facing administrative collection actions or salary offsets should be aware that standard amortization does not apply to involuntary collections. Those facing wage garnishment should consult our [student loan wage garnishment calculator](/student-loan-wage-garnishment-calculator/) to evaluate garnishment rules.\n\n- Undergraduate Borrowing: Federal direct loans carry statutory rate ceilings and strict aggregate loan caps.\n- Graduate and PLUS Debt: Graduate unsubsidized and Direct PLUS loans carry higher add-on margins and interest rates. Confirm current eligibility for new borrowing on studentaid.gov.\n- Private Fixed Loans: Enter your approved contractual interest rate manually into the rate field.\n- Private Variable Loans: Calculator estimates reflect the current rate setting; adjustments occur whenever the benchmark changes.\n- Protection Differences: Federal loans offer access to income-driven plans and discharge programs, whereas private loans adhere strictly to contractual terms."
      },
      {
        "heading": "Common Mistakes With This Calculator",
        "body": "Using a fixed-term student loan calculator requires entering figures that match your actual promissory note and servicer billing records. Small input discrepancies can alter your estimated payoff date and total interest projections by thousands of dollars.\n\nThe most common mistake is selecting the 2026-27 federal rate presets for loans disbursed during earlier academic cycles. Federal interest rates change every year on July 1. Loans first disbursed during different 12-month periods carry different fixed interest rates. Always check your actual loan statement from your servicer to identify your exact fixed rate before calculating payments.\n\nAnother frequent error is ignoring capitalized interest. If you entered repayment after an unsubsidized deferment, forbearance, or grace period where unpaid interest was added to your principal balance, your starting balance in the calculator must reflect that higher capitalized total. Amortizing an original borrowed amount rather than your current capitalized balance will underestimate your monthly payment.\n\nFinally, do not rely on this calculator to project payments for income-driven plans. These plans set payments based on income or rules, meaning your balance does not determine your monthly bill.\n\n- Selecting Current Presets for Older Loans: Check your actual servicer account for historical rates rather than assuming 2026-27 figures apply to older debt.\n- Overlooking Capitalized Interest: Ensure your balance input includes all unpaid interest that was added to principal at the conclusion of deferment or school status.\n- Applying Fixed Schedules to Income Plans: Do not use level amortization to estimate payments on income-driven repayment structures.\n- Assuming Automatic Principal Allocation: Verify that your loan servicer applies extra payments toward principal reduction."
      }
    ],
    "faqs": [
      {
        "question": "Is this student loan calculator accurate?",
        "answer": "Yes, the calculator uses the standard mathematical formula for level-payment installment loans: payment = P x r / (1 - (1 + r)^-n). It estimates monthly payment and interest for fixed-rate debt, assuming payments begin immediately on the stated balance and no additional fees or interest capitalization occur."
      },
      {
        "question": "Is this student loan calculator free to use?",
        "answer": "Yes, this student loan calculator is completely free to use with no account registration, login credentials, or personal information required."
      },
      {
        "question": "How is interest calculated on student loans?",
        "answer": "In this calculator, interest is calculated using monthly level-payment amortization where the monthly rate is the annual rate divided by 12. Each month, your payment first covers the interest that accrued over the prior billing cycle, and all remaining funds reduce your outstanding principal balance."
      },
      {
        "question": "How long will it take to pay off my student loan?",
        "answer": "A 10-year term is the legacy Standard plan and the shortest Tiered Standard tier, and loans first disbursed on or after July 1, 2026 get a term set by balance, so enter the term from your servicer or confirm it on studentaid.gov. Our [standard repayment plan guide](/guides/student-loan-standard-repayment-plan/) explains how terms are set. An extra monthly payment shows how many months you eliminate; for example, adding $100 per month to a $30,000 loan at 6.52% over 10 years reduces your repayment timeline from 120 months to 86 months."
      },
      {
        "question": "Can I use this calculator for private student loans?",
        "answer": "Yes, you can enter any private student loan balance, interest rate, and repayment term into the calculator. If your private loan features a variable interest rate, note that your monthly payment will fluctuate whenever the underlying reference rate adjusts."
      },
      {
        "question": "Should I refinance my student loans to get a lower payment?",
        "answer": "Refinancing to a lower interest rate reduces both your required monthly payment and your total lifetime interest expense. However, refinancing federal loans into private debt forfeits federal benefits, including income-driven repayment plans and deferment options. Review our guide on the [best student loan refinance companies](/roundup/best-student-loan-refinance/) to compare current market rates before relinquishing federal protections."
      }
    ],
    "sources": [
      {
        "label": "Federal Student Aid: Interest Rates for Direct Loans First Disbursed July 1, 2026 to June 30, 2027 (GENERAL-26-33)",
        "url": "https://fsapartners.ed.gov/knowledge-center/library/electronic-announcements/2026-06-04/interest-rates-federal-direct-loans-first-disbursed-between-july-1-2026-and-june-30-2027"
      },
      {
        "label": "Consumer Financial Protection Bureau: Student loans",
        "url": "https://www.consumerfinance.gov/consumer-tools/student-loans/"
      }
    ],
    "updated": "2026-12-16",
    "published": "2026-12-16",
    "defaultPreset": {
      "balance": 30000,
      "ratePct": 6.52,
      "years": 10,
      "extraMonthly": 0
    }
  },
  // Autocomplete pass (2026-12-16), apy-calculator. Prose generated via scripts/lib/content_gen.py (gemini-3.8-flash fallback; drafts + meta in reports/mindmap-pass/runs/2026-12-16-autocomplete/drafts/).
  {
    "id": "apy-calculator",
    "islandId": "apy-calculator",
    "label": "APY",
    "navOrder": 100,
    "metaTitle": "APY Calculator: Convert Rate to APY and See Earnings",
    "metaDescription": "Convert a stated rate to APY, or APY back to a rate, and see what savings earn. A 4.00% rate compounded daily is 4.08% APY, or $408.08 on $10,000.",
    "targetKeyword": "apy calculator",
    "h1": "APY Calculator: Convert Rate to APY and See Earnings",
    "introText": "A 4.00% nominal interest rate compounded daily produces an Annual Percentage Yield (APY) of 4.08%, earning $408.08 on a $10,000 balance over one full year.\n\nCompounding frequency changes the interest credited to your balance, so two accounts with the same stated rate can pay different dollar amounts by year end.\n\nOur interactive calculator converts a stated interest rate into APY, models ongoing monthly contributions, and performs reverse calculations from APY back to an underlying nominal interest rate.",
    "howItWorks": "A stated rate is not comparable across accounts until it is an APY, and on a fixed rate the compounding schedule moves a $10,000 balance by only a few dollars a year, so compare the APY between accounts first.\n\nWalk away from the number if the rate is promotional, tiered or variable, because future rate reductions will invalidate initial yield projections.\n\nConditions: Regulation DD assumes a 365-day year and that principal and interest stay on deposit for the term. The stated-rate form (1 + r/n)^n - 1 equals the Regulation DD interest-based formula for a fixed rate compounded n times in a 365-day year. Monthly deposits are added at month end and earn from the next month.\n\nWhat would change our answer: A promotional, tiered or variable rate, or interest paid on a schedule the 365-day formula does not model, makes today's APY overstate future earnings.",
    "howItWorksHeading": "Our Takeaway on Stated Rates and APY",
    "sectionsFirst": true,
    "sections": [
      {
        "heading": "Your APY and What It Earns",
        "body": "Annual Percentage Yield (APY) is the total interest an account pays over a 365-day period, based on the stated rate and the compounding frequency. Unlike a simple rate, APY includes interest earned on earlier interest, so you can compare deposit accounts directly.\n\nWhen an account advertises an APY, that percentage already incorporates compounding. For example, a 5.00% APY on a $1,000.00 initial deposit generates exactly $50.00 in total interest over one year if no additional deposits or withdrawals occur. Similarly, a 4.00% APY on a $5,000.00 initial deposit generates exactly $200.00 in interest over the course of a 365-day year.\n\nA nominal rate without compounding generates lower earnings than an equivalent stated APY. A 4.00% nominal interest rate compounded daily on a $5,000.00 deposit generates $204.04 in interest over one year, which is an effective yield of 4.08% APY.\n\nThe table below outlines common starting balances, comparing the dollar earnings produced by a stated APY against the dollar earnings produced by a nominal rate compounded daily.\n\nFirst-Year Interest Comparison Across Stated APY and Daily Compounded Rates\n\n| Deposit Amount | Stated APY | Interest from Stated APY | Equivalent Rate Compounded Daily | Interest from Daily Rate |\n| :--- | :--- | :--- | :--- | :--- |\n| $1,000.00 | 5.00% APY | $50.00 | 5.00% nominal rate | $51.27 |\n| $5,000.00 | 4.00% APY | $200.00 | 4.00% nominal rate | $204.04 |\n| $10,000.00 | 4.00% APY | $400.00 | 4.00% nominal rate | $408.08 |\n| $10,000.00 | 4.08% APY | $408.00 | 4.00% nominal rate | $408.08 |"
      },
      {
        "heading": "Same Rate, Three Compounding Schedules",
        "body": "In our internal calculation, we ran the [Regulation DD](https://www.ecfr.gov/current/title-12/chapter-X/part-1030/appendix-Appendix%20A%20to%20Part%201030) formula for a 4.00% stated rate on $10,000 across compounding schedules to measure how frequency influences real dollar returns over a 365-day year.\n\nWhen evaluating a $10,000.00 principal balance at a 4.00% nominal interest rate, daily compounding generates an APY of 4.0808% and credits $408.08 in first-year interest. Monthly compounding at that same 4.00% rate yields an APY of 4.0742% and credits $407.42 in first-year interest. Annual compounding adds interest once, so the APY is 4.0000% and first-year interest is $400.00.\n\nQuarterly compounding on the same 4.00% rate yields an APY of 4.0604% and credits $406.04 in first-year interest, while semiannual compounding generates an APY of 4.0400% and credits $404.00 in first-year interest. Across a $10,000.00 balance, the difference between daily compounding and monthly compounding is only $0.66 over the entire year, while the gap between daily compounding and annual compounding is $8.08.\n\nModeled Compounding Scenarios for a 4.00% Stated Rate on $10,000 Principal\n\n| Compounding Frequency | Compounding Periods (n) | Resulting APY | First-Year Interest Earned | Ending Balance (Year 1) |\n| :--- | :--- | :--- | :--- | :--- |\n| Daily Compounding | 365 | 4.0808% | $408.08 | $10,408.08 |\n| Monthly Compounding | 12 | 4.0742% | $407.42 | $10,407.42 |\n| Quarterly Compounding | 4 | 4.0604% | $406.04 | $10,406.04 |\n| Semiannual Compounding | 2 | 4.0400% | $404.00 | $10,404.00 |\n| Annual Compounding | 1 | 4.0000% | $400.00 | $10,400.00 |\n\nWhen to walk away (counterexample): Walk away if an account uses promotional introductory rates, tiered balance caps, or variable interest schedules, because APY from today's nominal rate will overstate future earnings. That happens once a promotional window ends or deposits pass the balance cap. If you want to model ongoing wealth accumulation, use our [high-yield savings calculator](/investing/high-yield-savings-calculator/) to test your exact monthly savings schedule.\n\nTo evaluate fixed terms against savings products, check our [CD calculator](/cd-calculator/) or explore broader wealth-building strategies in our [investing hub](/investing/)."
      },
      {
        "heading": "How APY Is Calculated",
        "body": "Federal regulations require financial institutions to follow standardized mathematical formulas when publishing deposit yields. Deposit account disclosures and mathematical formulas are codified in Regulation DD (12 CFR Part 1030).\n\nThe official general formula for advertising and account disclosures appears in Appendix A to Part 1030 of Title 12 in the Electronic Code of Federal Regulations (eCFR). The Regulation DD formula defines APY as: APY = 100 * [(1 + Interest / Principal) ^ (365 / Days in term) - 1]. In this rule, Principal represents the beginning deposit amount, Interest represents the total dollar amount of interest earned during the term, and Days in term represents the actual duration of the disclosure period.\n\nFor accounts without a fixed maturity date, such as standard savings accounts and transaction accounts, Regulation DD establishes an assumed term of 365 days. The calculation mandates two primary baseline assumptions: first, that all principal and interest remain on deposit for the entire 365-day term; and second, that no additional deposits or account withdrawals take place during that term.\n\nWhen an institution states a nominal interest rate (denoted as r) compounded n times per 365-day year, the equivalent mathematical equation for calculating APY is: APY = (1 + r / n) ^ n - 1. For daily compounding with a 365-day year, n equals 365. For monthly compounding, n equals 12.\n\nTo observe the mechanics of the formula, consider a nominal interest rate of 4.00% (r = 0.04) compounded daily (n = 365). Dividing the nominal rate by 365 produces a daily periodic rate of approximately 0.000109589. Adding 1 yields 1.000109589. Raising that base to the 365th power yields 1.04080849. Subtracting 1 and multiplying by 100 results in an APY of 4.0808%.\n\nWhen regular deposits occur alongside compound interest, earnings expand across consecutive months. In our internal calculation, an initial principal of $10,000.00 with recurring end-of-month deposits of $200.00 at an APY of 4.08% grows over 5 years (60 months) to an ending balance of $25,475.08. Of that total, $12,000.00 comes from cumulative monthly deposits, $10,000.00 represents starting principal, and $3,475.08 represents total accumulated compound interest.\n\n- Regulation DD Formula: APY = 100 * [(1 + Interest / Principal) ^ (365 / Days in term) - 1] as defined by Regulation DD.\n- Periodic Compounding Form: APY = (1 + r / n) ^ n - 1 where r is the stated annual interest rate and n is the compounding frequency per year.\n- Daily Frequency Basis: n = 365 under the Regulation DD calculation. Check your account disclosure if it states a different day count.\n- Compounding Baseline: Assumes zero intermediate withdrawals and that all earned interest remains credited to the principal balance throughout the term."
      },
      {
        "heading": "Convert APY Back to an Interest Rate",
        "body": "A saver holding an account with a published APY often needs to determine the underlying nominal interest rate used to compute daily periodic earnings. Because banks calculate interest accrual on daily ledger balances using the periodic rate rather than the annualized APY, converting APY back to a nominal rate shows the daily rate applied.\n\nTo convert a known APY back to a nominal rate (r) under n compounding periods per year, invert the compounding equation: r = n * [(1 + APY) ^ (1 / n) - 1]. In this equation, APY is expressed as a decimal value rather than a percentage.\n\nFor example, if a high-yield savings account advertises an APY of 4.08% (0.0408) with daily compounding (n = 365), you first add 1 to obtain 1.0408. Taking the 365th root of 1.0408 yields approximately 1.000109567. Subtracting 1 gives a daily periodic rate of 0.000109567. Multiplying that daily rate by 365 produces a nominal interest rate of 3.9992%, which rounds to a 4.00% base rate.\n\nSimilarly, if an account quotes an APY of 4.00% (0.0400) with monthly compounding (n = 12), calculating the 12th root of 1.0400 yields 1.0032737. Subtracting 1 gives a monthly periodic rate of 0.0032737. Multiplying by 12 produces an underlying nominal interest rate of 3.9285%.\n\nConvert in both directions before you compare deposit agreements. A bank's truth-in-savings disclosure must list both the interest rate and the APY. When reviewing account terms, the stated interest rate will always be equal to or lower than the APY, never higher, provided compounding occurs at least once per year."
      },
      {
        "heading": "APY vs APR on Savings and Loans",
        "body": "Financial institutions use two distinct percentage metrics to describe money: Annual Percentage Yield (APY) and Annual Percentage Rate (APR). While both figures express annualized percentages, they serve opposite sides of consumer banking transactions.\n\nAnnual Percentage Rate (APR) measures the simple cost of borrowing or nominal annual interest without factoring in compounding within the year. For consumer credit products, APR can also include mandatory upfront financing fees. In contrast, APY measures deposit earnings and explicitly incorporates the compounding of interest.\n\nBecause compounding increases the effective yield, APY is the governing metric for savings accounts, money market deposit accounts, and certificates of deposit. Conversely, APR is the standard disclosure metric for mortgages, auto loans, and credit cards.\n\nConfusing these metrics can distort financial decisions. For a detailed review of how regulatory disclosures divide borrowing expenses from deposit returns, consult our [APR vs APY](/compare/apr-vs-apy/) comparison.\n\n- APY Measures Yield: Standard metric for consumer deposit products, reflecting compound interest credited to the saver over a 365-day year.\n- APR Measures Borrowing Cost: Standard metric for consumer debt, reflecting the annual contract interest rate and required finance charges before deposit compounding.\n- Compounding Direction: Compounding works in favor of the consumer on APY deposit accounts, while compounding works against the consumer on revolving debt balances.\n- Regulatory Oversight: APY calculations and account disclosures are governed by Regulation DD (12 CFR Part 1030)."
      }
    ],
    "faqs": [
      {
        "question": "What is 5% APY on $1000?",
        "answer": "A 5.00% APY on a $1,000.00 deposit earns exactly $50.00 in interest after one full 365-day year, resulting in an ending balance of $1,050.00. If the account instead pays a 5.00% nominal rate compounded daily, that account earns $51.27 over that same year."
      },
      {
        "question": "What's 4% APY on $5000?",
        "answer": "A 4.00% APY on a $5,000.00 deposit earns exactly $200.00 in interest over one year, bringing the total balance to $5,200.00. If the 4.00% figure represents a nominal rate compounded daily rather than an APY, the account earns $204.04 in interest over 365 days."
      },
      {
        "question": "How is APY calculated monthly?",
        "answer": "When interest compounds monthly, the annual nominal rate is divided by 12 to establish a monthly periodic rate. That monthly rate is applied to the balance at the end of each cycle, and the compounding formula uses n = 12: APY = (1 + r / 12) ^ 12 - 1. For example, a 4.00% nominal rate compounded monthly generates an APY of 4.0742%."
      },
      {
        "question": "Is an APY calculator accurate?",
        "answer": "An APY calculator using the 365-day Regulation DD formula is mathematically accurate for fixed-rate accounts that do not charge administrative maintenance fees or alter rates. It will not predict returns accurately if an account has variable rate adjustments, balance tiers with lower marginal yields, or unexpected early withdrawal penalties."
      },
      {
        "question": "What is the difference between nominal interest rate and APY?",
        "answer": "The nominal interest rate is the base percentage a financial institution pays on principal before accounting for compounding. APY is the effective annualized return that includes the compound interest accumulated across all compounding periods during a 365-day year."
      },
      {
        "question": "Which institutions offer the highest yields on cash balances?",
        "answer": "To inspect current market options, view our roundup of the [best high-yield savings accounts](/roundup/best-high-yield-savings-accounts/)."
      }
    ],
    "sources": [
      {
        "label": "eCFR: 12 CFR Part 1030, Appendix A, Annual Percentage Yield Calculation (Regulation DD)",
        "url": "https://www.ecfr.gov/current/title-12/chapter-X/part-1030/appendix-Appendix%20A%20to%20Part%201030"
      }
    ],
    "updated": "2026-12-16",
    "published": "2026-12-16",
    "defaultPreset": {
      "mode": "rate-to-apy",
      "ratePct": 4,
      "frequency": "daily",
      "balance": 10000,
      "monthlyDeposit": 0,
      "years": 1
    }
  },
];

export const CALC_BY_ID: Record<string, CalculatorDef> = Object.fromEntries(
  CALCULATORS.map((c) => [c.id, c]),
);

/** A calculator is live (builds pages) once its island is registered. */
export function isLive(c: CalculatorDef): boolean {
  return LIVE_IDS.has(c.islandId);
}

export function liveCalculators(): CalculatorDef[] {
  return CALCULATORS.filter(isLive).sort((a, b) => a.navOrder - b.navOrder);
}

/** Spokes that belong under a calculator. */
export function spokesForCalc(id: string): SpokeEntry[] {
  return SPOKES.filter((s) => s.calculator === id);
}

/** Up to n related spokes within the same calculator: curated first, then siblings. */
export function relatedSpokes(entry: SpokeEntry, n = 4): SpokeEntry[] {
  const out: SpokeEntry[] = [];
  const seen = new Set([entry.slug]);
  for (const sl of entry.relatedSlugs ?? []) {
    const m = SPOKES.find((s) => s.calculator === entry.calculator && s.slug === sl);
    if (m && !seen.has(m.slug)) {
      out.push(m);
      seen.add(m.slug);
    }
  }
  if (entry.suppressRelatedFallback) return out.slice(0, n);
  for (const s of spokesForCalc(entry.calculator)) {
    if (out.length >= n) break;
    if (!seen.has(s.slug)) {
      out.push(s);
      seen.add(s.slug);
    }
  }
  return out.slice(0, n);
}
