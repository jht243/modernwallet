import type { SpokeEntry } from "./types";

// MortgageIQ (mortgage) spokes. Powered by the same amortization engine (src/lib/auto-loan.ts) in
// mortgageMode — principal & interest only (taxes/insurance/PMI are out of scope and the content
// says so). CONTENT: written via the keyword-gap system (guided research+write vs CFPB / Freddie Mac
// primary sources, engine ground-truth figures) + adversarial audit per page. See CONTENT.md.
//
// Deferred to a later pass (need biweekly / two-loan math the engine lacks): biweekly, refinance.

export const MORTGAGE_SPOKES: SpokeEntry[] = [
  {
    calculator: "mortgage",
    slug: "payoff-calculator",
    updated: "2026-12-16",
    title: "Mortgage Payoff Calculator: See Your Early Payoff Date",
    metaDescription:
      "Use our mortgage payoff calculator to see when your loan ends and how much extra payments save you in interest. Free, fast, and based on 2026 rules.",
    targetKeyword: "mortgage payoff calculator",
    estimatedVolume: 12000,
    estimatedKD: 50,
    h1: "Mortgage Payoff Calculator",
    introText:
      "A mortgage payoff calculator shows when you'll pay off your loan and how much interest you can save with extra payments. Enter your balance, rate, term, and any extra monthly amount in the calculator above to instantly see your new payoff date. On a $300,000 loan at 6.75%, an extra $200 a month ends the loan 84 months early and saves $109,927.52 in interest.\n\nThe biggest takeaway is that paying extra principal early in a 30-year loan saves far more than paying the same amount near the end. That's because interest is charged on your remaining balance, so reducing it sooner prevents more interest from ever accruing.",
        sections: [
      {
        heading: "How Much Sooner Will Extra Payments Pay Off Your Mortgage?",
        body: "On a $300,000 mortgage at 6.75% over 30 years, an extra $200 a month, one $10,000 lump sum, or biweekly payments each shorten the payoff by a different amount, and the payoff quote exceeds the statement balance by the interest accrued to the payoff date. In our internal calculation, we ran the amortization for each scenario on the same $300,000 loan to show how principal reduction alters the schedule. A standard 30-year schedule on this loan requires 360 payments of $1,945.79 for principal and interest, generating $400,485.94 in total interest over three decades.\n\n*Comparison of Mortgage Payoff Strategies on a $300,000 Loan at 6.75%*\n\n| Payment Strategy | New Payoff Timeline | Time Saved | Total Interest Paid | Total Interest Saved |\n| :--- | :--- | :--- | :--- | :--- |\n| Extra $200 each month (applied to principal) | 276 months (about 23.0 years) | 84 months (7.0 years) | $290,558.43 | $109,927.52 |\n| One $10,000 lump sum at first payment | 325 months (about 27.08 years) | 35 months (about 2.92 years) | $342,140.24 | $58,345.70 |\n| Biweekly half payments (26 half payments per year) | 287 months (about 23.92 years) | 73 months (about 6.08 years) | $304,932.95 | $95,553.00 |\n\nExtra payments only generate these modeled interest savings if your mortgage servicer credits the money directly to principal rather than holding it in an unallocated suspense account or applying it to future monthly payments. Skip an aggressive payoff acceleration if your mortgage agreement contains a prepayment penalty, or if you carry higher-rate debt or lack an emergency fund. Walk away from third-party biweekly programs that charge enrollment or processing fees, as administrative costs erode your net interest savings. In addition, real loan servicer biweekly programs differ, and some servicers hold half payments until a full monthly installment arrives rather than applying funds every 14 days. You can test your own numbers with our [extra payment calculator](/mortgage/extra-payment-calculator/), examine timeline reductions in our [early payoff calculator](/mortgage/early-payoff-calculator/), review every-two-week schedules in our [biweekly mortgage calculator](/biweekly-mortgage-calculator/), or assess retaining your remaining term at a lower payment through our [mortgage recast calculator](/mortgage-recast-calculator/).\n\nBorrowers frequently discover that their payoff amount is higher than the principal balance displayed on their latest monthly statement. Guidance published by the [Consumer Financial Protection Bureau](https://www.consumerfinance.gov/ask-cfpb/what-is-a-payoff-statement-en-1943/) (CFPB) confirms that a payoff statement reflects the exact amount required to satisfy the loan on a designated payoff date, because mortgage interest accrues on a daily basis. For example, on this same $300,000 loan at 6.75% after 60 scheduled monthly payments, the remaining principal balance is $281,627.13. Assuming simple daily interest across a 365-day year, the per-diem interest charge is $52.08 per day (calculated as $281,627.13 multiplied by 6.75% divided by 365). Over a 20-day period between your billing cutoff and the closing date, accrued interest adds $1,041.63, creating a total payoff requirement of $282,668.76 before any applicable recording or administrative fees are included.",
      },
    ],
    howItWorks:
      "This calculator compares two paths: your scheduled payoff and a faster payoff with extra principal. It uses your balance, interest rate, and term to build an amortization schedule, then adds your extra payment to principal each month.\n\nEvery dollar of extra payment lowers your balance, so less interest is charged going forward. The CFPB explains that most of an early payment goes to interest, with the rest reducing principal and building equity. As your balance falls, more of each regular payment shifts to principal, which speeds up payoff. Always confirm with your servicer that extra money is applied to principal, not held or pushed to next month's bill.\n\nIf you have a lump sum rather than a monthly extra, the [mortgage recast calculator](/mortgage-recast-calculator/) shows how much a recast lowers your payment.",
    commonMistakes: [
      "Not telling your servicer to apply extra money to principal. Mark each extra payment as 'principal only' or it may be held or counted as an early next-month payment.",
      "Assuming a prepayment penalty applies. Many mortgages have none, and per the CFPB penalties usually apply only if you pay off the whole loan within the first three to five years.",
      "Waiting until late in the loan to add extra payments. Extra principal in year 2 saves far more interest than the same amount in year 25.",
      "Confusing recasting with prepaying. Recasting re-amortizes your balance to lower the monthly payment; prepaying keeps the payment but shortens the term and cuts interest.",
      "Ignoring opportunity cost. Before overpaying, weigh higher-return uses like an employer 401(k) match, high-interest debt, or an emergency fund.",
    ],
    workedExample:
      "Say you owe $300,000 at 6.5% on a 30-year loan. Your scheduled principal and interest payment is $1,896.20. With no extra payments, you pay it off in 360 months and pay about $382,634 in interest. Now add $200 a month toward principal. In month 1, $1,625.00 goes to interest. The scheduled payment covers $271.20 of principal, and your extra $200 lifts the total principal reduction to $471.20. That small change pays the loan off in 277 months, about 23 years and 1 month. Total interest drops to $279,185. You save $103,449 in interest and 83 months, nearly 7 years.",
    faqs: [
      {
        question: "How does a mortgage payoff calculator work?",
        answer:
          "A mortgage payoff calculator builds your amortization schedule and shows your payoff date with and without extra payments. You enter your balance, rate, term, and any extra monthly amount. It then calculates total interest and months saved so you can compare both paths.",
      },
      {
        question: "Do extra payments really go toward principal?",
        answer:
          "Extra payments go toward principal only if you direct them that way. Mark each extra payment as 'principal' and confirm your servicer applied it. Freddie Mac advises checking that the bank credited the extra amount to your balance rather than future interest.",
      },
      {
        question: "Will I owe a penalty for paying off my mortgage early?",
        answer:
          "Usually no, but it depends on your loan terms. The CFPB notes that not all mortgages have a prepayment penalty, and when one exists it typically applies only if you pay off the full balance within the first three to five years. Check your loan documents to be sure.",
      },
      {
        question: "How much can extra payments save me?",
        answer:
          "Extra payments can save tens of thousands in interest and years off your loan. In our example, adding $200 a month to a $300,000 loan at 6.5% saves $103,449 in interest and pays it off 83 months early. Use the calculator above with your own numbers.",
      },
      {
        question: "What is the difference between prepaying and recasting a mortgage?",
        answer:
          "Prepaying means paying extra principal to shorten your term and cut interest while keeping the same monthly payment. Recasting re-amortizes your remaining balance over the original term to lower the monthly payment. Recasting does not save as much interest as prepaying the same amount.",
      },
      {
        question: "Why is my mortgage payoff amount higher than my last statement balance?",
        answer:
          "A mortgage payoff amount is higher than your statement balance because it adds interest and fees your statement doesn't yet show. It includes per-diem interest built up since your last statement, plus any recording or administrative fee your loan allows. Escrow adds another wrinkle. Some servicers apply your remaining escrow balance to lower the payoff number. Others refund escrow separately after your loan closes. Ask your servicer how they will handle yours before sending your final payment.",
      },
      {
        question: "What does a mortgage payoff statement include, and how fast must my servicer send one?",
        answer:
          "A mortgage payoff statement lists the exact amount that fully satisfies your loan. It shows your remaining principal, interest accrued through a stated payoff date, and any fees the payoff includes. Federal mortgage servicing rules set a deadline for this response: your servicer must send an accurate payoff statement within seven business days of your written request, per the [CFPB](https://www.consumerfinance.gov/consumer-tools/mortgages/your-mortgage-servicer-must-comply-with-federal-rules/). If you have an escrow account, that balance is typically handled separately — federal rules require your servicer to refund any leftover escrow within 20 days of your full payoff, not counting weekends or holidays.",
      },
      {
        question: "How long is a mortgage payoff quote good for, and what happens if I pay the wrong amount?",
        answer:
          "A mortgage payoff quote is only accurate through the specific date printed on the statement, because interest keeps accruing every day after that date. If you won't send payment by that date, ask your servicer for an updated payoff statement rather than guessing at the new total. Paying your last statement balance instead of the official payoff amount is a common mistake, since the payoff figure includes interest and fees the statement balance does not. That shortfall leaves a small balance still open on your loan, which can trigger continued interest, a late fee, or a delay in your lien being released. Always pay the exact figure from your payoff statement, sent the way your servicer specifies.",
      },
      {
        question: "Should I use extra money to pay off my mortgage or invest it instead?",
        answer:
          "Paying off a mortgage early earns a guaranteed return equal to your interest rate, while investing the same money offers a higher potential return with real market risk attached. On the $300,000-at-6.5% example above, the $200 extra payment saves $103,449 in guaranteed interest; invested instead for the full 30-year term, that same $200 a month grows to roughly $221,236 to $243,994 at a 6.5% to 7% return, before taxes. See the full [mortgage payoff vs. investing comparison](/guides/pay-off-debt-or-invest/) for the complete numbers and how to weigh the guaranteed savings against the uncertain upside.",
      },
      {
        question: "How do biweekly payments accelerate a 30-year mortgage payoff?",
        answer: "Biweekly schedules accelerate loan repayment by submitting half of your monthly payment every 14 days, resulting in 26 half payments or 13 full monthly payments each year. In our internal calculation for a $300,000 loan at 6.75%, making 622 biweekly half payments retires the balance in 287 months instead of 360 months, eliminating 73 months of payments and saving $95,553.00 in total interest. Confirm how your servicer handles the funds, because some servicers hold partial payments until a full installment accumulates.",
      },
      {
        question: "Does a one-time lump sum save more interest than recurring extra payments?",
        answer: "A one-time lump sum provides immediate interest relief, but consistent monthly prepayments yield greater total interest savings over the life of the loan. On a $300,000 mortgage at 6.75%, applying a single $10,000 lump sum to principal before the first payment saves $58,345.70 and cuts 35 months off the schedule. In contrast, paying an extra $200 every month cuts 84 months and saves $109,927.52 in interest, assuming the servicer applies all excess cash to principal.",
      },
    ],
    sources: [
      { label: "CFPB — How does paying down a mortgage work?", url: "https://www.consumerfinance.gov/ask-cfpb/how-does-paying-down-a-mortgage-work-en-1943/" },
      { label: "CFPB — Can I be charged a penalty for paying off my mortgage early?", url: "https://www.consumerfinance.gov/ask-cfpb/can-i-be-charged-a-penalty-for-paying-off-my-mortgage-early-en-204/" },
      { label: "Freddie Mac — Is there a faster way to be mortgage-free?", url: "https://myhome.freddiemac.com/blog/homeownership/pay-off-mortgage-faster" },
    ],
    toolHeading: "Calculate your mortgage payoff",
    toolSubheading: "Add an extra monthly payment to see your new payoff date and interest saved.",
    preset: { vehiclePrice: 300000, downPayment: 0, interestRatePct: 6.5, loanTermMonths: 360, extraMonthlyPayment: 200, existingLoanOption: true },
    relatedSlugs: ["extra-payment-calculator", "refinance-calculator", "early-payoff-calculator"],
  },

  {
    calculator: "mortgage",
    slug: "extra-payment-calculator",
    updated: "2026-11-04",
    title: "Mortgage Extra Payment Calculator: See Your Savings",
    metaDescription:
      "Use this mortgage extra payment calculator to see how extra monthly payments cut years off your loan and save thousands in interest. Free 2026 tool.",
    targetKeyword: "mortgage extra payment calculator",
    estimatedVolume: 2400,
    estimatedKD: 42,
    h1: "Mortgage Extra Payment Calculator",
    introText:
      "This mortgage extra payment calculator shows how much time and interest you can save by paying more than your required monthly amount. Enter your balance, rate, term, and extra payment above to see your new payoff date. Even a small extra monthly payment can shave years off a 30-year loan. The calculator does the math, letting you compare scenarios in seconds.",
    howItWorks:
      "A mortgage extra payment calculator applies any amount above your scheduled payment directly to your loan principal. Lowering the principal faster means less interest accrues over the life of the loan. That is why a modest monthly extra can save tens of thousands of dollars.\n\nThe tool first finds your scheduled principal-and-interest payment. It then adds your extra amount each month and rebuilds the payoff schedule. You see your new payoff date, total interest, and lifetime savings side by side with the original loan.",
    commonMistakes: [
      "Not telling your servicer to apply the extra money to principal. The CFPB warns that servicers may otherwise put it toward next month's payment or escrow, so add a written note or use the principal-only option.",
      "Paying for a third-party biweekly plan. The CFPB notes you can get the same result for free by sending one extra payment a year yourself, instead of paying a setup or service fee.",
      "Skipping a check for a prepayment penalty before you start. These usually apply only in the first three to five years, but confirm with your lender first.",
      "Funneling extra cash into the mortgage before higher-rate debt or an emergency fund. Mortgage money is hard to pull back out once it is paid.",
      "Confusing your total monthly payment with principal and interest. Taxes and insurance in escrow do not pay down the loan, so base your extra payment on the P&I figure.",
    ],
    workedExample:
      "Consider a $350,000 mortgage at 6.5% for 30 years. The scheduled principal-and-interest payment is $2,212.24. With no extra payments, the loan runs the full 360 months and costs about $446,406 in interest. Now add $300 extra every month. In month one, $1,895.83 goes to interest. The scheduled payment puts $316.41 toward principal, and your extra $300 brings the total principal reduction to $616.40. Keeping that $300 going, the loan is paid off in 261 months, about 21 years and 9 months. Total interest drops to $303,412. That is $142,994 saved in interest and 99 months, over eight years, cut from the term.",
    faqs: [
      {
        question: "How much do I save with a mortgage extra payment calculator?",
        answer:
          "It depends on your loan, but the savings are large. On a $350,000 loan at 6.5% for 30 years, adding $300 a month saves $142,994 in interest and pays the loan off 99 months early. Enter your own numbers in the calculator above to see your figures.",
      },
      {
        question: "Does one extra mortgage payment a year really help?",
        answer:
          "Yes. One extra payment a year still cuts years off a 30-year loan: about 70 months on a $300,000 loan at 6.5%, and fewer at lower rates. A biweekly schedule does the same thing: paying half your amount every two weeks adds up to 26 half-payments, or 13 full monthly payments, each year.",
      },
      {
        question: "How do I make sure extra payments go to principal?",
        answer:
          "Tell your servicer in writing to apply the extra amount to principal. The CFPB cautions that without instructions, a servicer may apply extra money to the next payment or to escrow instead of reducing your balance.",
      },
      {
        question: "Will I pay a penalty for paying my mortgage early?",
        answer:
          "Usually not for small extra principal payments. The CFPB says prepayment penalties typically apply only if you pay off the whole balance within the first three to five years. Check your loan documents or ask your lender to be sure.",
      },
      {
        question: "Is a biweekly plan better than just paying extra?",
        answer:
          "Both reach the same goal, but doing it yourself is free. Third-party biweekly plans can charge setup or service fees. You can match the result by adding one extra payment a year on your own, or using the calculator above to set a monthly extra amount. To compare the two schedules side by side, use the [biweekly mortgage calculator](/biweekly-mortgage-calculator/).",
      },
      {
        question: "Should I pay extra on my mortgage or invest the money instead?",
        answer:
          "It depends on your rate. Prepaying a 6.5% mortgage is a guaranteed 6.5% return, while investing that same money is a real edge only if the market beats your rate over your full time horizon, with no guarantee it will. A sub-4% mortgage tips the math toward investing instead. See the full worked comparison, side by side, in our guide on whether to [pay off debt or invest](/guides/pay-off-debt-or-invest/).",
      },
    ],
    sources: [
      { label: "CFPB — What is a prepayment penalty?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-a-prepayment-penalty-en-1957/" },
      { label: "CFPB — Mortgage key terms: bi-weekly payment", url: "https://www.consumerfinance.gov/consumer-tools/mortgages/answers/key-terms/" },
      { label: "CFPB — How does paying down a mortgage work?", url: "https://www.consumerfinance.gov/ask-cfpb/how-does-paying-down-a-mortgage-work-en-1943/" },
    ],
    toolHeading: "How much will extra payments save?",
    toolSubheading: "Enter your mortgage, then add an extra monthly amount to see the savings.",
    preset: { vehiclePrice: 350000, downPayment: 0, interestRatePct: 6.5, loanTermMonths: 360, extraMonthlyPayment: 300 },
    relatedSlugs: ["payoff-calculator", "refinance-calculator", "amortization-schedule"],
  },

  {
    calculator: "mortgage",
    slug: "amortization-schedule",
    title: "Mortgage Amortization Calculator & Schedule",
    metaDescription:
      "Use our mortgage amortization calculator to see a month-by-month schedule of principal, interest, and balance, and watch your home equity build.",
    targetKeyword: "mortgage amortization calculator",
    estimatedVolume: 9900,
    estimatedKD: 46,
    h1: "Mortgage Amortization Calculator",
    introText:
      "A mortgage amortization calculator shows how each monthly payment is divided between principal and interest until your loan balance reaches zero. The calculator above creates a complete month-by-month schedule, letting you see your balance shrink and your equity grow. Amortization simply means paying off a loan through regular payments over time. Here's the surprising part: early payments go mostly toward interest, not principal.",
    howItWorks:
      "A mortgage amortization schedule lists every payment over your loan term and shows how much goes to interest, how much goes to principal, and what balance remains. Enter your loan amount, interest rate, and term, then the calculator above does the rest.\n\nEach month, interest is charged on your current balance using a monthly rate equal to your APR divided by 12. The payment stays the same, but as the balance falls, less goes to interest and more goes to principal. That is why the split flips slowly. The CFPB notes that interest payments do not build equity, so your ownership stake grows far slower than the dollars you pay in.",
    commonMistakes: [
      "Assuming payments split evenly between principal and interest. Early on, the bulk goes to interest, and principal catches up only in later years.",
      "Confusing the APR with the note rate. The note rate sets your monthly interest; the APR also bundles points and fees, so it usually runs higher.",
      "Expecting fast equity in years 1 to 5. Because early payments are mostly interest, selling or refinancing early can leave you with little equity after closing costs.",
      "Forgetting that taxes, insurance, and PMI sit outside the amortization schedule. The schedule only covers principal and interest.",
      "Mistaking a low minimum payment for progress. If a payment fails to cover the interest due, the balance grows. The CFPB calls this negative amortization.",
    ],
    workedExample:
      "Take a $320,000 mortgage at 6.5% APR over a 30-year, 360-month term with no extra payment. The monthly principal and interest payment is $2,022.62. In month 1, $1,733.33 goes to interest and only $289.28 goes to principal, so just about 14% of that first payment touches what you owe. The split flips slowly over the years, and by the final years almost all of each payment is principal. Across the full term you pay $408,142 in interest, bringing the total of payments to $728,142.",
    faqs: [
      {
        question: "What is a mortgage amortization calculator?",
        answer:
          "A mortgage amortization calculator builds a month-by-month schedule showing how each payment splits between principal and interest, plus your remaining balance. It reveals how slowly your balance falls in the early years and how equity builds over time. Want to build the same schedule yourself in a spreadsheet? See our [mortgage amortization Excel template guide](/guides/mortgage-amortization-schedule-excel-template/) for the formula.",
      },
      {
        question: "Why does most of my early payment go to interest?",
        answer:
          "Interest is charged on your full remaining balance, which is largest at the start. So early payments are mostly interest. On a $320,000 loan at 6.5%, month 1 sends $1,733.33 to interest and only $289.28 to principal.",
      },
      {
        question: "How is the monthly interest calculated?",
        answer:
          "Your monthly interest rate equals your APR divided by 12. That rate is applied to your current balance each month. As the balance drops, the interest portion shrinks and more of your fixed payment goes to principal.",
      },
      {
        question: "What is negative amortization?",
        answer:
          "Negative amortization means the amount you owe goes up even when you pay, because your payment does not cover the interest due. The CFPB warns unpaid interest gets added to your balance, which can leave you owing more than your home is worth.",
      },
      {
        question: "How can I pay off my mortgage faster?",
        answer:
          "Adding to principal shrinks the back of your schedule and cuts total interest. Try our [extra payment calculator](/mortgage/extra-payment-calculator/), [early payoff calculator](/mortgage/early-payoff-calculator/), or [payoff calculator](/mortgage/payoff-calculator/).",
      },
    ],
    sources: [
      { label: "CFPB — How does paying down a mortgage work?", url: "https://www.consumerfinance.gov/ask-cfpb/how-does-paying-down-a-mortgage-work-en-1943/" },
      { label: "CFPB — What is negative amortization?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-negative-amortization-en-103/" },
      { label: "CFPB — Mortgage interest rate vs. APR", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-mortgage-interest-rate-and-an-apr-en-135/" },
    ],
    toolHeading: "Generate your mortgage amortization schedule",
    toolSubheading: "Enter your loan to see the full month-by-month principal and interest breakdown.",
    preset: { vehiclePrice: 320000, downPayment: 0, interestRatePct: 6.5, loanTermMonths: 360, extraMonthlyPayment: 0 },
    relatedSlugs: ["payoff-calculator", "extra-payment-calculator", "piti-calculator"],
  },

  {
    calculator: "mortgage",
    slug: "early-payoff-calculator",
    updated: "2026-10-14",
    title: "Pay Off Mortgage Early Calculator: See Your Savings",
    metaDescription:
      "Use our pay off mortgage early calculator to see how extra payments cut years and interest. See a $250,000 example and decide if early payoff fits your goals.",
    targetKeyword: "pay off mortgage early calculator",
    estimatedVolume: 1900,
    estimatedKD: 40,
    h1: "Pay Off Mortgage Early Calculator",
    introText:
      "A pay off mortgage early calculator shows you how extra monthly payments can shorten your loan and slash the total interest you pay. Enter your balance, rate, term, and extra payment in the calculator above to instantly see your new payoff date. The results can help you decide whether paying down your mortgage beats other uses for that money. Before you commit, use the calculator to compare a few extra-payment amounts.",
    howItWorks:
      "Paying off a mortgage early works by sending extra money toward principal, which is the amount you still owe. Every dollar of extra principal removes future interest from your loan. The calculator above takes your loan details and adds your extra payment to each month's principal. It then rebuilds your amortization schedule to find a new, earlier payoff date.\n\nThe tool reports two numbers that matter most: total interest saved and months removed from your term. Compare those savings against your mortgage rate. If your rate is higher than the yield on a safe investment, prepaying often wins. If a safe investment or higher-rate debt beats your rate, that money may work harder elsewhere.\n\nIf you have a lump sum rather than a monthly extra, the [mortgage recast calculator](/mortgage-recast-calculator/) shows how much a recast lowers your payment.",
    commonMistakes: [
      "Prepaying before building an emergency fund. The CFPB stresses keeping cash for surprise costs, because money sent to your mortgage is hard to get back.",
      "Ignoring higher-rate debt. Credit cards and other loans often cost far more than your mortgage, so pay those off first.",
      "Skipping tax-advantaged accounts. Maxing a 401(k) or IRA match can beat the guaranteed return from prepaying a low-rate loan.",
      "Confusing recasting with prepaying. Recasting lowers your monthly payment but keeps the term, while extra payments shorten the term instead.",
      "Not checking for a prepayment penalty. Some loans charge a fee for early payoff, so read your Note before sending large extra amounts.",
    ],
    workedExample:
      "Take a $250,000 mortgage at 6.0% APR on a 30-year term. The scheduled monthly principal and interest is $1,498.88. With no extra payments, you pay it off in 360 months and owe about $289,595 in total interest. Now add $500 each month toward principal. In month 1, $1,250.00 goes to interest. The scheduled payment covers $248.88 of principal, and your extra $500 brings the total principal reduction to $748.88. With that extra $500, total interest drops to $143,467 and the loan is gone in 197 months, about 16 years and 5 months. That extra payment saves $146,128 in interest and 163 months, over 13 years.",
    faqs: [
      {
        question: "Is it smart to pay off my mortgage early?",
        answer:
          "It can be smart if your mortgage rate is higher than what you can safely earn elsewhere. First build an emergency fund, pay off higher-rate debt, and capture any retirement match. After that, prepaying gives a guaranteed return equal to your mortgage rate.",
      },
      {
        question: "How much can I save by paying off my mortgage early?",
        answer:
          "Savings depend on your balance, rate, and extra payment. In our example, a $250,000 loan at 6.0% with $500 extra each month saves $146,128 in interest and 163 months. Use the calculator above with your own numbers to see your result.",
      },
      {
        question: "Will I be charged a penalty for paying off my mortgage early?",
        answer:
          "Usually no, but some loans carry a prepayment penalty. The CFPB notes these penalties rarely apply when you pay extra principal in small amounts. They more often trigger if you pay off the whole balance early by selling or refinancing. Check your loan documents to be sure.",
      },
      {
        question: "What is the difference between recasting and paying off early?",
        answer:
          "Recasting applies a lump sum to principal and lowers your monthly payment while keeping the same term. Paying off early sends extra money toward principal to shorten the term instead. Recasting eases your budget, while prepaying gets you debt-free sooner.",
      },
      {
        question: "Should I pay off my mortgage early or invest the difference?",
        answer:
          "Paying extra principal earns a guaranteed return equal to your mortgage rate. Investing offers a historically higher, uncertain one instead. The S&P 500 has averaged close to 10% a year since 1957, before inflation, per [S&P Dow Jones Indices](https://www.spglobal.com/spdji/en/indices/equity/sp-500/). Check today's average on [Federal Reserve Economic Data (FRED)](https://fred.stlouisfed.org/series/MORTGAGE30US), since mortgage rates move too. A rate near or above that average favors paying down principal. A rate well below it favors investing instead. Either way, a historical average is not a guarantee for the years ahead.",
      },
    ],
    sources: [
      { label: "CFPB — Can I be charged a penalty for paying off my mortgage early?", url: "https://www.consumerfinance.gov/ask-cfpb/can-i-be-charged-a-penalty-for-paying-off-my-mortgage-early-en-204/" },
      { label: "CFPB — What is a prepayment penalty?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-a-prepayment-penalty-en-1957/" },
      { label: "CFPB — An essential guide to building an emergency fund", url: "https://www.consumerfinance.gov/an-essential-guide-to-building-an-emergency-fund/" },
      { label: "S&P Dow Jones Indices — S&P 500", url: "https://www.spglobal.com/spdji/en/indices/equity/sp-500/" },
      { label: "Federal Reserve Economic Data (FRED) — 30-Year Fixed Rate Mortgage Average", url: "https://fred.stlouisfed.org/series/MORTGAGE30US" },
    ],
    toolHeading: "Should you pay off your mortgage early?",
    toolSubheading: "Enter your balance as the home price, set down payment to $0, and add an extra payment.",
    preset: { vehiclePrice: 250000, downPayment: 0, interestRatePct: 6.0, loanTermMonths: 360, extraMonthlyPayment: 500 },
    relatedSlugs: ["payoff-calculator", "refinance-calculator", "amortization-schedule"],
  },

  {
    calculator: "mortgage",
    slug: "piti-calculator",
    published: "2026-11-24",
    updated: "2026-11-25",
    title: "PITI Mortgage Calculator: All-In Monthly Payment",
    metaDescription:
      "Calculate your full PITI mortgage payment — principal, interest, property taxes, homeowner's insurance, and PMI — to see what you truly owe each month.",
    targetKeyword: "mortgage calculator with taxes and insurance",
    estimatedVolume: 8100,
    estimatedKD: 48,
    h1: "PITI Mortgage Calculator",
    introText:
      "PITI stands for Principal, Interest, Taxes, and Insurance, the four components of your true all-in monthly mortgage payment. The calculator above shows your principal and interest (P&I). Add your estimated property taxes and homeowner's insurance below to calculate your full PITI.\n\nWhy does this matter? When applying the 28% front-end debt-to-income (DTI) rule, lenders use your PITI, not just P&I. That means your PITI must remain below 28% of your gross monthly income to qualify for most conventional loans.",
    howItWorks:
      "PITI is calculated by adding four line items: principal and interest from your amortization schedule, monthly property taxes (annual tax ÷ 12), monthly homeowner's insurance (annual premium ÷ 12), and PMI if your down payment is less than 20%. The calculator above handles the P&I portion; the remaining components depend on your location and loan structure.\n\nProperty taxes vary widely by state and county. State effective rates in the Tax Foundation 2026 table run from 0.29% in Hawaii to 1.88% in New Jersey and Illinois, with a typical state near 0.8%, measured against home market value. See [property tax by state](/guides/property-tax-by-state-mortgage-payment/) for the monthly figure in each state on a $400,000 home. Private mortgage insurance (PMI) typically runs 0.5–1.5% of the loan amount annually for borrowers with less than 20% down, according to the CFPB. PMI is split into 12 monthly installments. Once your equity reaches 20%, you can request PMI cancellation under the Homeowners Protection Act; at 22% equity it is automatically terminated. Not sure what to enter for property tax? Use our [property tax calculator](/property-tax-calculator/). To start from a state average, use our [mortgage calculator by state](/mortgage/mortgage-calculator-by-state/).",
    commonMistakes: [
      "Budgeting only for principal and interest. Taxes and insurance together often add $300–$600 or more per month on a median-priced home, which can push PITI above the lender's 28% front-end limit.",
      "Forgetting PMI when putting less than 20% down. On a $350,000 loan at 1% annual PMI, that adds $292 per month — a cost that disappears once you reach 20% equity.",
      "Using the list-price assessed value to estimate taxes. Assessed value can differ significantly from market price depending on your county. Ask the listing agent for the seller's current tax bill.",
      "Ignoring homeowner's insurance cost differences by location. Coastal or flood-prone areas can carry premiums three to four times the national average. Get a quote before finalizing your budget.",
      "Not asking about escrow. Most lenders escrow taxes and insurance, collecting them monthly as part of your payment. If yours does not, you must budget to pay those bills yourself at year-end.",
    ],
    workedExample:
      "Say you buy a $400,000 home with 20% down ($80,000), leaving a $320,000 loan at 6.75% for 30 years. P&I works out to $2,075.68 per month. Property taxes at an assumed 1.1% of home value on $400,000 add $366.67 per month. Homeowner's insurance at a typical $1,500 per year adds $125 per month. Because you put 20% down, there is no PMI. Total PITI: $2,567.35 per month. To qualify conventionally under the 28% front-end rule, you would need at least $9,169 per month in gross income ($2,567.35 ÷ 0.28).",
    faqs: [
      {
        question: "What does PITI stand for in a mortgage?",
        answer:
          "PITI stands for Principal, Interest, Taxes, and Insurance. These four items make up your total monthly housing cost. Lenders use your full PITI payment — not just principal and interest — when calculating your front-end debt-to-income ratio.",
      },
      {
        question: "What is the 28% rule for PITI?",
        answer:
          "The 28% rule says your PITI should not exceed 28% of your gross monthly income. This is the conventional front-end DTI limit used by most lenders. For example, if you earn $8,000 per month before taxes, your PITI should stay at or below $2,240.",
      },
      {
        question: "How much is PMI and when can I remove it?",
        answer:
          "PMI typically costs 0.5–1.5% of your loan amount per year, according to the CFPB. You can request cancellation once your equity reaches 20% of the original purchase price. Under the federal Homeowners Protection Act, your lender must automatically cancel PMI when your loan balance reaches 78% of the original value.",
      },
      {
        question: "How do I estimate property taxes for my PITI?",
        answer:
          "Divide the annual property tax bill by 12. If you do not have the actual tax bill, use the county's current millage rate applied to the assessed value. State effective rates in the Tax Foundation 2026 table run from 0.29% in Hawaii to 1.88% in New Jersey and Illinois, with a typical state near 0.8%, and local rates vary significantly.",
      },
      {
        question: "Is homeowner's insurance required for a mortgage?",
        answer:
          "Yes. Nearly all lenders require homeowner's insurance for the life of the loan. The premium varies by location, home value, coverage level, and risk factors like flood zone or fire risk. Your lender will typically collect it monthly through your escrow account.",
      },
      {
        question: "Does a mortgage calculator include closing costs and escrow?",
        answer:
          "A basic principal-and-interest calculator does not include closing costs or escrow — that's exactly why PITI exists as a separate figure. Closing costs (2–5% of the loan amount, per the CFPB) are a one-time cash need at signing, while escrow collects your recurring property tax and insurance payments monthly as part of PITI. Use the calculator above for P&I, then add taxes and insurance from the sections above to see your full monthly cost.",
      },
      {
        question: "Does checking a mortgage calculator affect my credit score?",
        answer:
          "No. Running numbers through a mortgage calculator, including this one, does not pull your credit report or affect your score in any way — it's a math tool, not a loan application. Your score is only affected once a lender runs a hard credit inquiry as part of an actual preapproval or application.",
      },
      {
        question: "Does PITI vary by state?",
        answer:
          "Yes. The T and the I in PITI move with your state and county. The P&I portion does not. Per the Tax Foundation, state effective property tax rates run from 0.29% of home value in Hawaii to 1.88% in New Jersey and Illinois, with a typical state near 0.8%. Insurance adds another layer of variation. The [National Association of Insurance Commissioners (NAIC)](https://content.naic.org/article/naic-releases-first-its-kind-national-analysis-homeowners-insurance-market-trends) found inflation-adjusted premiums rising 18.3% to 43.3% across U.S. regions between 2018 and 2024 in its own market analysis. Pull your county's actual tax bill and a real insurance quote before you trust any PITI estimate for your target home.",
      },
    ],
    sources: [
      { label: "CFPB — What is private mortgage insurance?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-private-mortgage-insurance-en-122/" },
      { label: "CFPB — Understand loan options", url: "https://www.consumerfinance.gov/owning-a-home/loan-options/" },
      { label: "Tax Foundation — Property Taxes by State", url: "https://taxfoundation.org/data/all/state/property-taxes-by-state-county/" },
      { label: "CFPB — What are closing costs?", url: "https://www.consumerfinance.gov/ask-cfpb/what-are-closing-costs-en-183/" },
      { label: "NAIC — National Analysis of Homeowners Insurance Market Trends", url: "https://content.naic.org/article/naic-releases-first-its-kind-national-analysis-homeowners-insurance-market-trends" },
    ],
    toolHeading: "Calculate your PITI mortgage payment",
    toolSubheading: "Enter your home price and down payment to see principal and interest, then add taxes and insurance for your full PITI.",
    preset: { vehiclePrice: 400000, downPayment: 80000, interestRatePct: 6.75, loanTermMonths: 360 },
    relatedSlugs: ["affordability-calculator", "amortization-schedule", "interest-only-calculator"],
  },

  {
    calculator: "mortgage",
    slug: "affordability-calculator",
    title: "Mortgage Affordability Calculator: How Much House?",
    metaDescription:
      "Find out how much house you can afford based on your income, debts, and down payment. Uses the 28/36 DTI rules lenders actually apply.",
    targetKeyword: "mortgage affordability calculator",
    estimatedVolume: 22000,
    estimatedKD: 55,
    h1: "Mortgage Affordability Calculator",
    introText:
      "Two lender rules determine the maximum home price you can afford: your PITI must be no more than 28% of your gross monthly income (front-end DTI), and your combined monthly debts must be no more than 36% of your gross monthly income (back-end DTI). To see where your own debts put you, use the [debt-to-income ratio calculator](/debt-to-income-ratio-calculator/).\n\nThe calculator above shows the principal-and-interest payment for any home price. Use the 28% front-end limit to work backward and find a purchase price that fits your income.\n\nHere's the less obvious part: keeping your DTI under 36% does more than help you get approved. Lenders often tier interest rates by DTI, so a lower DTI can earn you a better rate, not just a lender's yes.",
    howItWorks:
      "Lenders measure affordability with two debt-to-income ratios, according to the CFPB and Fannie Mae guidelines. The front-end DTI compares your monthly PITI payment to your gross monthly income; conventional lenders typically cap this at 28%. The back-end DTI adds all monthly debt payments (car loans, student loans, minimum credit card payments, and the new PITI) and divides by gross income; conventional lenders typically cap this at 36%, though Fannie Mae automated underwriting can approve up to 45-50% for strong borrowers. FHA loans allow higher DTIs — often up to 43% and in some cases 50% — making them more accessible for buyers with existing debt.\n\nTo find your maximum home price, start with 28% of your gross monthly income as your PITI budget, subtract estimated taxes and insurance, and the remainder is your maximum P&I. Enter that P&I into the calculator to find the corresponding loan amount, then add your down payment to get your maximum purchase price. Property tax is part of that PITI budget, so see [how state property taxes change affordability](/guides/property-tax-by-state-mortgage-payment/) before you set a price.",
    commonMistakes: [
      "Confusing gross income with take-home pay. DTI is always calculated on gross (pre-tax) monthly income, not the amount deposited in your bank account.",
      "Omitting minimum payments on all debts. Student loans, car payments, and even zero-balance credit cards with minimum payment requirements all count in your back-end DTI.",
      "Forgetting that PITI — not just P&I — goes into the DTI calculation. Taxes and insurance can add hundreds of dollars per month, reducing the loan size you can qualify for.",
      "Buying at the maximum you qualify for. Qualifying for the max does not mean it is comfortable. A lower payment leaves room for maintenance, savings, and life changes.",
      "Ignoring the impact of the down payment on PMI. A down payment below 20% adds PMI to your PITI, which increases your front-end DTI and reduces how much loan you can qualify for.",
    ],
    workedExample:
      "Suppose you earn $7,500 gross per month and have $400 per month in existing debt payments (car loan + student loan minimum). At the 28% front-end limit, your maximum PITI is $2,100. Subtract $350 for taxes and $125 for insurance, leaving $1,625 for P&I. At 6.75% for 30 years, a $1,625 P&I payment corresponds to roughly a $250,000 loan. With a $70,000 down payment, your maximum purchase price is about $320,000. Check the back-end: $2,100 PITI + $400 existing debt = $2,500, which is 33% of $7,500 gross — comfortably under the 36% back-end cap.",
    faqs: [
      {
        question: "How much house can I afford on my income?",
        answer:
          "A common starting point: your total PITI payment should not exceed 28% of your gross monthly income. On $6,000 per month in gross income, that is $1,680 for PITI. After subtracting taxes and insurance, the remaining P&I determines the loan amount you can afford at current rates. To see how the loan term changes the payment, use our [50-year mortgage calculator](/mortgage/50-year-mortgage-calculator/).",
      },
      {
        question: "What DTI do lenders use for mortgage approval?",
        answer:
          "Conventional lenders typically use 28% front-end and 36% back-end DTI as standard guidelines, per Fannie Mae. Automated underwriting can approve up to 45-50% back-end DTI for strong borrowers. FHA allows up to 43% and sometimes 50% back-end DTI, according to HUD.",
      },
      {
        question: "Does a lower DTI get me a better mortgage rate?",
        answer:
          "Yes, in many cases. Lenders often use risk-based pricing that assigns better rates to lower-DTI borrowers. A DTI well under 36% signals stronger repayment capacity and can reduce your rate by 0.125–0.25%, saving thousands over the life of the loan.",
      },
      {
        question: "What counts as debt in my DTI calculation?",
        answer:
          "All monthly minimum debt payments count: car loans, student loans, personal loans, minimum credit card payments, child support, and alimony. The new mortgage PITI is also included in the back-end DTI. Income-driven student loan payments use the actual monthly payment amount in the calculation.",
      },
      {
        question: "How does an FHA loan change my affordability?",
        answer:
          "FHA loans allow higher DTI ratios — often up to 43%, and in some cases 50%, according to HUD — which can increase your maximum purchase price if you carry existing debt. See our [FHA loan calculator](/mortgage/fha-calculator/) for FHA-specific payment estimates including mortgage insurance premiums.",
      },
      {
        question: "How many times my salary can I borrow for a mortgage?",
        answer:
          "There's no fixed multiple — it depends on your rate, debts, and down payment, since lenders qualify you on the 28/36 DTI rule, not a flat income multiple. In our worked example above, $90,000 in gross annual income ($7,500/month) supported a roughly $320,000 purchase price at 6.75%, about 3.6 times income. A lower rate or smaller down payment changes that multiple in either direction.",
      },
      {
        question: "Does this calculator work for jumbo or USDA loans?",
        answer:
          "The math above (28% front-end, 36% back-end) is the same underlying formula lenders use for jumbo and USDA loans, but both have different limits worth knowing. Jumbo loans are anything above the [FHFA conforming loan limit](https://www.fhfa.gov/data/conforming-loan-limit) ($832,750 in most counties for 2026) and typically require a larger down payment and stronger credit — some jumbo lenders keep the loan in-house as a [portfolio loan](/guides/portfolio-loan-mortgage-explained/) rather than selling it, which changes the underwriting. USDA loans use a stricter 29/41 DTI cap and a 1% upfront guarantee fee, per the [USDA Single Family Housing Guaranteed Loan Program](https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loan-program), but allow 0% down in eligible rural areas.",
      },
      {
        question: "How do I find my max home price from a target monthly payment?",
        answer:
          "Subtract your estimated taxes and insurance from your target monthly payment to find your P&I budget. Then work that budget backward through the loan formula. Say you want to cap your total payment at $2,300 a month. Subtract $350 for taxes and $125 for insurance, which leaves a $1,825 P&I budget. That budget supports roughly a $281,000 loan at 6.75% over 30 years. Add a $70,000 down payment and your target price comes out to about $351,000.",
      },
      {
        question: "Does affordability change for a second home?",
        answer:
          "Yes, second-home financing carries stricter down payment and pricing rules than a primary residence. [Freddie Mac](https://sf.freddiemac.com/general/maximum-ltv-tltv-htltv-ratio-requirements-for-conforming-and-super-conforming-mortgages) caps second-home purchase loans at a 90% loan-to-value ratio, which sets your minimum down payment at 10% of the price. That's a bigger down payment than many primary-residence loans require, including FHA's 3.5% minimum. [Fannie Mae](https://selling-guide.fanniemae.com/sel/b2-1.1-01/occupancy-types) also applies a separate loan-level price adjustment to second homes, so the rate typically runs higher than an identical primary-residence loan. You also cannot count rental income from the property toward the 28/36 DTI ratios above. Fannie Mae requires the owner to keep exclusive control of a second home and bars using its rental income to qualify.",
      },
    ],
    sources: [
      { label: "CFPB — How do lenders decide how much to lend?", url: "https://www.consumerfinance.gov/ask-cfpb/how-do-lenders-decide-how-much-money-to-lend-me-en-19/" },
      { label: "Fannie Mae — Debt-to-Income Ratios", url: "https://www.fanniemae.com/media/document/pdf/selling-guide-dti.pdf" },
      { label: "HUD — FHA Loan Eligibility", url: "https://www.hud.gov/buying/loans" },
      { label: "FHFA — Conforming Loan Limit Values", url: "https://www.fhfa.gov/data/conforming-loan-limit" },
      { label: "USDA — Single Family Housing Guaranteed Loan Program", url: "https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loan-program" },
      { label: "Freddie Mac — Maximum LTV/TLTV/HTLTV Ratio Requirements", url: "https://sf.freddiemac.com/general/maximum-ltv-tltv-htltv-ratio-requirements-for-conforming-and-super-conforming-mortgages" },
      { label: "Fannie Mae — Selling Guide: Occupancy Types (Second Home)", url: "https://selling-guide.fanniemae.com/sel/b2-1.1-01/occupancy-types" },
    ],
    toolHeading: "See what your target home price costs monthly",
    toolSubheading: "Enter a home price and down payment to find the P&I payment, then apply the 28% front-end rule to check affordability.",
    preset: { vehiclePrice: 350000, downPayment: 70000, interestRatePct: 6.75, loanTermMonths: 360 },
    relatedSlugs: ["piti-calculator", "fha-calculator", "va-loan-calculator"],
  },

  {
    calculator: "mortgage",
    slug: "refinance-calculator",
    title: "Mortgage Refinance Calculator: Break-Even Analysis",
    metaDescription:
      "Calculate your refinance break-even point: compare your current rate to a new rate, see monthly savings, and find out how long before closing costs pay off.",
    targetKeyword: "mortgage refinance calculator",
    estimatedVolume: 9900,
    estimatedKD: 52,
    h1: "Mortgage Refinance Calculator",
    introText:
      "A mortgage refinance is worth it only if you stay in the home long enough for the monthly savings to cover the closing costs. This is called the break-even point.\n\nEnter your new loan details in the calculator above to see the payment, then subtract that amount from your current payment to find your monthly savings. Divide your total closing costs by your monthly savings to calculate your break-even point in months.\n\nThe non-obvious trap is that even if you lower your rate, resetting to a new 30-year term can cost you more in total interest than staying on your existing loan. Always compare remaining-term options, such as a 20-year or 15-year refinance.",
    howItWorks:
      "Refinancing replaces your existing mortgage with a new one, typically at a lower interest rate or different term. Your new monthly payment is determined by the new loan amount (current balance + any rolled-in costs), the new interest rate, and the new term. Monthly savings equal your old P&I minus your new P&I.\n\nClosing costs typically run 2–5% of the loan amount, according to the CFPB. These include origination fees, appraisal, title insurance, and prepaid interest. Break-even is calculated as: total closing costs ÷ monthly savings = months to break even. If you plan to sell or refinance again before hitting that month, the refinance costs you money net. Some lenders offer no-closing-cost refinances, but the costs are rolled into the rate or loan balance — there is no free lunch, just a different trade-off.",
    commonMistakes: [
      "Resetting to a 30-year term without checking total interest. A 30-year refinance of a loan you have already paid for 8 years extends your payoff by 8 years and can add tens of thousands in interest even at a lower rate.",
      "Ignoring closing costs when calculating savings. A half-point rate drop saves real money monthly, but $8,000 in closing costs means it takes years to come out ahead.",
      "Refinancing right before a planned move. If your break-even is 36 months and you move in 24, you paid closing costs for nothing.",
      "Not shopping at least three lenders. The CFPB recommends comparing Loan Estimates from multiple lenders because rates and fees vary significantly for the same borrower profile. Our [compare mortgage offers calculator](/mortgage/compare-mortgage-offers-calculator/) shows which offer costs less over the years you keep the loan.",
      "Cash-out refinancing for depreciating purchases. Tapping equity to buy cars or pay vacations converts unsecured spending into 30 years of mortgage interest.",
    ],
    workedExample:
      "You have a $280,000 balance at 7.25% with 22 years left. Your current P&I is $2,124. A lender offers a 30-year refinance at 5.75% with $7,000 in closing costs. Your new P&I would be $1,634 per month, saving $490 monthly. Break-even: $7,000 ÷ $490 = 14.3 months. If you plan to stay 5+ years, the refinance makes sense on monthly cash flow. But on the original 22-year remaining term, you would pay $145,608 more in total interest on the new 30-year loan versus finishing the old one — so a 20-year refinance at 5.75% (P&I: $1,948, break-even: 21 months) is worth comparing.",
    faqs: [
      {
        question: "When does it make sense to refinance a mortgage?",
        answer:
          "Refinancing makes sense when your monthly savings from a lower rate exceed closing costs before you plan to move or refinance again. A common rule of thumb is that a rate drop of 1% or more is worth investigating, but the actual math depends on your break-even period and how long you plan to stay. If you are behind on payments rather than looking for a lower rate, compare your options in our [loan modification vs refinance comparison](/compare/loan-modification-vs-refinance/), and if selling is the only way out, see our [short sale vs foreclosure comparison](/compare/short-sale-vs-foreclosure/).",
      },
      {
        question: "How much do refinance closing costs typically run?",
        answer:
          "Refinance closing costs typically run 2–5% of the loan amount, according to the CFPB. On a $300,000 loan, that is $6,000–$15,000. Costs include origination fees, appraisal, title search, and prepaid interest. Always get a Loan Estimate to see itemized costs before committing.",
      },
      {
        question: "What is a no-closing-cost refinance?",
        answer:
          "A no-closing-cost refinance rolls closing costs into your loan balance or offsets them with a higher interest rate (a lender credit). You pay nothing upfront, but you pay more over time through a larger balance or higher rate. It works best if you plan to refinance again soon or are short on cash.",
      },
      {
        question: "Does refinancing reset my mortgage clock?",
        answer:
          "Yes, if you choose a new 30-year term. Restarting the clock means more early payments go to interest, and your payoff date moves further out. Consider a shorter term like 20 or 15 years to avoid extending your debt while still lowering your rate. See our [amortization schedule](/mortgage/amortization-schedule/) to compare total interest by term.",
      },
      {
        question: "How do I calculate my refinance break-even point?",
        answer:
          "Divide your total closing costs by your monthly payment savings. For example, $7,000 in closing costs and $350 monthly savings yields a 20-month break-even. If you stay in the home at least that long, the refinance pays off. If you move sooner, you come out behind.",
      },
      {
        question: "Should I pay off my mortgage early, refinance, or invest the extra money instead?",
        answer:
          "Run the refinance break-even math above first — if refinancing clears it, that's usually the highest-value move since it lowers every future payment. If your rate is already competitive, compare your mortgage rate to what you'd earn investing: a mortgage rate above what you can safely earn elsewhere favors paying extra toward principal, while a low locked-in rate often favors investing the difference instead. See our [pay off mortgage early calculator](/mortgage/early-payoff-calculator/) and the [pay off debt or invest](/guides/pay-off-debt-or-invest/) guide for the full decision framework.",
      },
      {
        question: "What exactly am I paying for inside refinance closing costs?",
        answer:
          "See [mortgage refinance closing costs](/guides/mortgage-refinance-closing-costs/) for a full line-item breakdown of appraisal, title, origination, and prepaid-item fees, plus how a no-closing-cost refinance trades a lower upfront bill for a higher rate or larger balance.",
      },
    ],
    sources: [
      { label: "CFPB — Should I refinance my mortgage?", url: "https://www.consumerfinance.gov/ask-cfpb/when-is-it-a-good-time-to-refinance-my-mortgage-en-1939/" },
      { label: "CFPB — What are closing costs?", url: "https://www.consumerfinance.gov/ask-cfpb/what-are-closing-costs-en-183/" },
      { label: "Freddie Mac — Refinancing", url: "https://myhome.freddiemac.com/refinancing" },
    ],
    toolHeading: "Model your refinance payment",
    toolSubheading: "Enter your new loan amount and rate to see P&I, then compare it to your current payment to find your break-even.",
    preset: { vehiclePrice: 350000, downPayment: 0, interestRatePct: 5.75, loanTermMonths: 360 },
    relatedSlugs: ["payoff-calculator", "interest-only-calculator", "amortization-schedule"],
  },

  {
    calculator: "mortgage",
    slug: "fha-calculator",
    updated: "2026-12-05",
    title: "FHA Loan Calculator: Payment with MIP",
    metaDescription:
      "Calculate your FHA loan payment including upfront and annual mortgage insurance premiums (MIP). See how 3.5% down affects your true monthly cost.",
    targetKeyword: "FHA loan calculator",
    estimatedVolume: 6600,
    estimatedKD: 45,
    h1: "FHA Loan Calculator",
    introText:
      "An FHA loan requires a minimum down payment of 3.5% for borrowers with a credit score of 580 or higher. It also comes with two layers of mortgage insurance: a one-time upfront MIP equal to 1.75% of the loan amount, which is typically financed into the loan, and an annual MIP of 0.55% for most 30-year loans at 3.5% down (0.50% if your LTV is 95% or lower), per HUD's 2023 guidelines. The annual MIP is divided into 12 monthly installments.\n\nThe calculator above shows the principal and interest on your loan amount after the upfront MIP has been financed. One critical fact that may not be obvious is that, unlike conventional PMI, FHA annual MIP remains for the life of the loan if you put less than 10% down. It does not automatically cancel when you reach 20% equity, so many FHA borrowers refinance to a conventional loan once they reach 20% to eliminate the ongoing insurance cost.",
    howItWorks:
      "FHA loans are insured by the Federal Housing Administration, part of HUD, which allows lenders to offer more lenient qualifying terms. With a 580+ credit score, you need only 3.5% down. With a 500–579 credit score, the minimum down payment rises to 10%.\n\nThe upfront MIP (UFMIP) equals 1.75% of the base loan amount. If you do not pay it at closing, it is added to your loan balance. On a $337,750 loan (3.5% down on $350,000), the UFMIP is $5,910.63, making your total financed amount $343,660.63. The annual MIP for a 30-year loan at 3.5% down is 0.55% of the average outstanding balance, per HUD. Divide by 12 to get the monthly MIP; the calculator above shows the dollar amount. Together, P&I plus monthly MIP is your true FHA monthly housing cost.\n\nFHA vs Conventional loan — head-to-head: FHA requires only 3.5% down (vs 5% conventional) and accepts credit scores as low as 580, but charges MIP for the life of the loan (if less than 10% down). Conventional loans with 20%+ down have no PMI at all; with less than 20%, PMI can be cancelled at 80% LTV and ends automatically at 78% LTV (unlike FHA). On credit score, conventional loans reward 720+ borrowers with lower PMI rates that can fall below FHA MIP. Debt-to-income (DTI): FHA allows up to 43–50% DTI; conventional typically caps at 43–45%. Loan limits: FHA's 2027 floor is $556,010 versus the $855,400 conventional baseline, and each program has county-level maximums (see our [2027 FHA loan limits](/guides/fha-loan-limits-2027/)). The verdict: choose FHA when your credit score is below 680 or you need sub-5% down with minimal savings. Choose conventional when your credit score is 680+ and you can put 5–20% down — you'll likely pay less in long-term insurance costs and can drop PMI, unlike FHA MIP. If you have military service, also compare FHA against a VA loan — see our [FHA loan vs VA loan](/compare/fha-loan-vs-va-loan/) breakdown, since VA's 0% down and no monthly mortgage insurance usually beats FHA for eligible borrowers. To compare with a USDA loan, try our [USDA loan calculator](/mortgage/usda-loan-calculator/).",
    commonMistakes: [
      "Assuming FHA MIP cancels at 20% equity like conventional PMI. For loans with less than 10% down originated after June 2013, FHA annual MIP stays for the full loan term per HUD rules — you must refinance to a conventional loan to remove it.",
      "Forgetting to add the UFMIP to the loan amount. If you finance the upfront MIP, your loan balance is 1.75% larger than the purchase price minus down payment.",
      "Not comparing the true cost to conventional PMI. At higher credit scores (720+), conventional PMI can be cheaper than FHA MIP, and conventional PMI cancels at 20% equity.",
      "Using FHA limits without checking local maximums. FHA sets loan limits by county. For case numbers assigned on or after January 1, 2027, the ceiling in high-cost areas is $1,283,100 and the floor in lower-cost areas is $556,010. You cannot borrow above your county's limit.",
      "Overlooking FHA streamline refinances. Once you have an FHA loan, an FHA streamline refinance requires less documentation and no new appraisal, making it easier to lower your rate later.",
    ],
    workedExample:
      "You buy a $350,000 home with 3.5% down ($12,250). Your base loan is $337,750. The UFMIP at 1.75% is $5,910.63, financed into the loan for a total balance of $343,660.63. At 6.5% for 30 years, P&I is $2,172.14 per month. Annual MIP is 0.55% of the balance, charged in monthly installments, so use the calculator above for your dollar figure. By contrast, a conventional loan at 6.75% on the same home with 3.5% down and PMI at 1.0% annually would run $2,211 P&I plus $276 PMI = $2,487 per month initially, and PMI can be cancelled at 80% LTV and ends automatically at 78% LTV.",
    faqs: [
      {
        question: "What is FHA mortgage insurance and how long do I pay it?",
        answer:
          "FHA mortgage insurance has two parts: a one-time upfront MIP of 1.75% of the loan amount, and an annual MIP charged monthly. For 30-year loans with less than 10% down, annual MIP continues for the life of the loan per HUD rules. With 10% or more down, annual MIP cancels after 11 years.",
      },
      {
        question: "What credit score do I need for an FHA loan?",
        answer:
          "You need a 580 or higher credit score to qualify for the 3.5% minimum down payment. With a score between 500 and 579, FHA requires a 10% down payment. Scores below 500 do not qualify for FHA financing, per HUD guidelines.",
      },
      {
        question: "How does FHA compare to conventional for first-time buyers?",
        answer:
          "FHA offers a lower down payment (3.5% vs. 5% for most conventional loans) and accepts lower credit scores. But FHA MIP can be more expensive long-term than conventional PMI, especially if you have strong credit. Once you have 20% equity, conventional loans let you drop PMI — FHA does not unless you refinance.",
      },
      {
        question: "What are the FHA loan limits for 2027?",
        answer:
          "FHA loan limits vary by county. For case numbers assigned on or after January 1, 2027, the national floor is $556,010 for a single-family home in lower-cost areas, and the ceiling in high-cost areas is $1,283,100 (HUD news release no. 26-103). Earlier case numbers follow the older limits. See our [2027 FHA loan limits](/guides/fha-loan-limits-2027/) guide to look up your county and see what changes when your base loan is over the limit.",
      },
      {
        question: "Can I refinance out of FHA to remove MIP?",
        answer:
          "Yes. Once you reach 20% equity, you can refinance into a conventional loan and eliminate MIP entirely. This is one of the most common strategies for FHA borrowers, especially after home values rise. Compare the cost of refinancing against the ongoing MIP savings to find your break-even. See our [refinance calculator](/mortgage/refinance-calculator/) for the analysis.",
      },
      {
        question: "Is an FHA loan better than a conventional loan for first-time buyers?",
        answer:
          "FHA wins when your credit score is below 680 or your savings limit you to 3.5% down — FHA's minimum. Conventional wins when your score is 680+ and you can put 5–20% down: conventional PMI rates are lower for strong-credit borrowers and PMI can be cancelled at 80% LTV and ends automatically at 78% LTV. FHA MIP does not cancel unless you refinance (for loans with less than 10% down). On a $300,000 loan, a 720-credit-score borrower often pays less total insurance cost with conventional PMI over 7 years than with FHA MIP. Use the [mortgage calculator](/mortgage/) to model your own numbers and compare total cost for both loan types side by side.",
      },
    ],
    sources: [
      { label: "HUD — FHA Mortgage Insurance", url: "https://www.hud.gov/program_offices/housing/fhahistory" },
      { label: "HUD — FHA Mortgage Insurance Premiums", url: "https://www.hud.gov/sites/dfiles/OCHCO/documents/2023-07ml.pdf" },
      { label: "CFPB — FHA Loans", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-an-fha-loan-en-1965/" },
    ],
    toolHeading: "Calculate your FHA loan payment",
    toolSubheading: "Enter your home price with 3.5% down to see principal and interest, then add monthly MIP for your true FHA cost.",
    preset: { vehiclePrice: 350000, downPayment: 12250, interestRatePct: 6.5, loanTermMonths: 360 },
    relatedSlugs: ["va-loan-calculator", "piti-calculator", "affordability-calculator"],
  },

  {
    calculator: "mortgage",
    slug: "va-loan-calculator",
    title: "VA Loan Calculator: Payment with Funding Fee",
    metaDescription:
      "Calculate your VA loan payment with no down payment and no PMI. Includes VA funding fee details for veterans, active duty, and surviving spouses.",
    targetKeyword: "VA loan calculator",
    estimatedVolume: 5400,
    estimatedKD: 44,
    h1: "VA Loan Calculator",
    introText:
      "For eligible veterans, active-duty service members, and surviving spouses, VA loans require no down payment or private mortgage insurance, making them the most powerful home-buying benefit available to eligible borrowers.\n\nInstead of PMI, VA loans have a one-time funding fee equal to 2.15% of the loan amount for first-time use with 0% down (2024 rate per VA.gov). That fee is typically financed into the loan.\n\nThe less obvious advantage is that VA loans consistently have the lowest average interest rates of any major loan type, historically 0.25 to 0.5% lower than conventional rates, according to Freddie Mac's Primary Mortgage Market Survey. Combined, the lower rate and lack of PMI save eligible borrowers thousands of dollars per year.",
    howItWorks:
      "The VA Home Loan program is guaranteed by the U.S. Department of Veterans Affairs, which allows VA-approved lenders to offer favorable terms with no down payment requirement and no PMI. The guarantee reduces lender risk, which is why rates run lower than conventional.\n\nThe VA funding fee replaces PMI as the program's cost-recovery mechanism. For first-time use with 0% down, the fee is 2.15% of the loan amount. For subsequent use, it rises to 3.3%. With a 5% or more down payment, the fee drops to 1.5% (first use) or 3.3% (subsequent use). Service members receiving VA disability compensation of any percentage are exempt from the funding fee entirely, a significant savings. The funding fee is added to the loan balance if not paid at closing, which slightly increases your monthly P&I. If you're weighing VA against FHA, see our [FHA loan vs VA loan](/compare/fha-loan-vs-va-loan/) comparison for the full cost breakdown.",
    commonMistakes: [
      "Assuming VA loans are harder to get than conventional. VA loans have no minimum credit score set by VA (though lenders set their own, typically 580–620) and no maximum DTI set by VA — making them accessible to borrowers who might not qualify conventionally.",
      "Paying the funding fee out of pocket when you may be exempt. Veterans with a VA disability rating of any level are exempt from the funding fee. Surviving spouses of veterans who died in service or from service-connected disability are also exempt. Always verify your status before closing.",
      "Not shopping lenders. VA rates vary by lender even within the same loan type. The CFPB recommends comparing at least three lenders to ensure you get the best rate and fees.",
      "Using a VA loan on a home that fails VA appraisal. VA appraisals include minimum property requirements (MPRs) beyond standard market value. Homes with major safety or structural issues can fail VA appraisal, so inspect thoroughly before making an offer.",
      "Confusing VA loan entitlement with a loan limit. VA removed loan limits for eligible borrowers with full entitlement in 2020 — you can borrow as much as a lender will approve with no down payment, assuming your income and credit qualify.",
    ],
    workedExample:
      "You are a first-time VA loan user buying a $400,000 home with 0% down. Your base loan is $400,000. The funding fee at 2.15% is $8,600, financed into the loan for a total balance of $408,600. At 6.25% for 30 years, P&I is $2,516.75 per month. There is no PMI. Compare to a conventional loan on the same home with 5% down ($20,000): base loan $380,000 at 6.75% with 0.9% PMI gives P&I of $2,464.78 plus PMI of $285 = $2,749.78 per month, and you had to bring $20,000 to closing. The VA loan costs $233 less per month even with the higher balance, and required no down payment.",
    faqs: [
      {
        question: "Who is eligible for a VA home loan?",
        answer:
          "Eligible borrowers include veterans, active-duty service members, National Guard and Reserve members who meet service requirements, and surviving spouses of veterans who died in service or from a service-connected disability. VA.gov's eligibility page has the specific service duration requirements for each category.",
      },
      {
        question: "What is the VA funding fee and can it be waived?",
        answer:
          "The VA funding fee is a one-time charge of 2.15% of the loan amount for first-time use with 0% down (2024 rates). It can be financed into the loan or paid at closing. The fee is waived entirely for veterans receiving VA disability compensation of any rating and for eligible surviving spouses.",
      },
      {
        question: "Do VA loans have PMI?",
        answer:
          "No. VA loans have no private mortgage insurance requirement, regardless of your down payment. This is one of the program's most significant financial benefits. The VA funding fee (paid once) serves a similar cost-recovery function for the program but is far less expensive than years of monthly PMI.",
      },
      {
        question: "Are VA loan rates really lower than conventional rates?",
        answer:
          "Yes, historically. Freddie Mac's Primary Mortgage Market Survey data consistently shows VA loan rates averaging 0.25–0.5% lower than conventional rates. The VA guarantee reduces lender risk, which translates directly into better pricing for borrowers.",
      },
      {
        question: "Can I use a VA loan more than once?",
        answer:
          "Yes. You can use VA loan benefits multiple times as long as your entitlement is restored. Entitlement is typically restored when you sell the home and repay the prior VA loan in full. For subsequent use with 0% down, the funding fee increases to 3.3%. See our [affordability calculator](/mortgage/affordability-calculator/) to plan your next purchase.",
      },
    ],
    sources: [
      { label: "VA.gov — VA Home Loan Funding Fee", url: "https://www.va.gov/housing-assistance/home-loans/funding-fee-and-closing-costs/" },
      { label: "VA.gov — VA Home Loan Eligibility", url: "https://www.va.gov/housing-assistance/home-loans/eligibility/" },
      { label: "Freddie Mac — Primary Mortgage Market Survey", url: "https://www.freddiemac.com/pmms" },
    ],
    toolHeading: "Calculate your VA loan payment",
    toolSubheading: "Enter your home price with 0% down to see your VA loan P&I. Add 2.15% of the loan to the price to account for the financed funding fee.",
    preset: { vehiclePrice: 400000, downPayment: 0, interestRatePct: 6.25, loanTermMonths: 360 },
    relatedSlugs: ["fha-calculator", "piti-calculator", "affordability-calculator"],
  },

  {
    calculator: "mortgage",
    slug: "interest-only-calculator",
    title: "Interest-Only Mortgage Calculator",
    metaDescription:
      "Calculate your interest-only mortgage payment and see how the payment jumps when the IO period ends. Understand the risks before choosing an IO loan.",
    targetKeyword: "interest only mortgage calculator",
    estimatedVolume: 4400,
    estimatedKD: 41,
    h1: "Interest-Only Mortgage Calculator",
    introText:
      "With an interest-only (IO) mortgage, your monthly payment covers only the interest due. None of it reduces the principal balance during the IO period, which typically lasts 5 to 10 years. The calculator above shows your loan's principal-and-interest payment, while your IO payment is simply the monthly interest portion: loan balance × annual rate ÷ 12.\n\nOnce the IO period ends, the full remaining balance (unchanged from day one) amortizes over the remaining term, causing a significant increase in your payment. The critical risk is that IO loans build zero equity during the IO period, so a drop in home values can leave you underwater with no equity buffer.",
    howItWorks:
      "During the interest-only period, your monthly payment equals loan balance × (annual interest rate ÷ 12). On a $400,000 loan at 6.75%, that is $400,000 × (0.0675 ÷ 12) = $2,250 per month. You pay $2,250 every month for the IO period and still owe $400,000 when it ends.\n\nAfter the IO period, the full balance must amortize over the remaining term. If you had a 30-year IO loan with a 10-year IO period, the $400,000 balance amortizes over the remaining 20 years (240 months) at the then-current rate. At 6.75%, that payment jumps to $3,044 per month — a 35% increase. If the loan is also adjustable-rate, the rate may be higher at that point, compounding the payment shock.\n\nTotal interest paid over the life of an IO loan significantly exceeds that of a fully amortizing loan because no principal reduction occurs during the IO period, so you pay interest on the full balance for those years.",
    commonMistakes: [
      "Treating the IO payment as your long-term budget. The low IO payment lasts only 5–10 years. Plan for the post-IO payment — which can be 25–40% higher — before you commit.",
      "Assuming the home will appreciate enough to cover the lack of equity build. IO loans became widespread before 2008 on this assumption. Home prices fell instead, leaving many IO borrowers deeply underwater.",
      "Not reading whether the loan is fixed or adjustable. Most IO loans are adjustable-rate (ARM) products. The rate can rise at the IO-period end, which can compound the payment jump beyond what a fixed-rate IO would produce.",
      "Forgetting that selling costs eat into zero-equity positions. If you sell during the IO period, you owe the full original balance. After subtracting realtor fees (typically 5–6%) and closing costs, you may need to bring cash to closing.",
      "Comparing the IO payment to a fully amortizing payment without accounting for total interest. An IO loan looks cheaper monthly but costs significantly more over 30 years because interest runs on the full balance for a decade longer.",
    ],
    workedExample:
      "You take a $400,000 IO loan at 6.75% with a 10-year IO period followed by a 20-year fully amortizing period. During the IO period: $400,000 × (0.0675 ÷ 12) = $2,250 per month for 120 months = $270,000 in interest paid, principal balance still $400,000. After IO period: $400,000 amortizes over 240 months at 6.75%, giving a payment of $3,044 per month. Total interest during amortization period: $330,560. Grand total interest: $600,560 — compared to $562,072 for a standard 30-year fully amortizing $400,000 loan at 6.75% (which has a constant payment of $2,594). The IO loan costs $38,488 more in total interest and carries far more risk.",
    faqs: [
      {
        question: "What is an interest-only mortgage?",
        answer:
          "An interest-only mortgage requires you to pay only the interest owed each month for a set period — typically 5 to 10 years. None of your payment reduces the loan balance. After the IO period ends, the full original balance amortizes over the remaining term, causing your payment to increase substantially.",
      },
      {
        question: "How much does the payment increase after the IO period?",
        answer:
          "The increase depends on your loan amount, rate, and remaining term. On a $400,000 loan at 6.75%, the IO payment is $2,250. After a 10-year IO period, the fully amortizing payment over the remaining 20 years jumps to $3,044 — a 35% increase. If the rate is also adjustable, the jump can be larger.",
      },
      {
        question: "Do interest-only loans build equity?",
        answer:
          "No. During the IO period, your balance does not decrease, so you build zero equity through loan paydown. Any equity gain comes solely from home price appreciation. If prices fall, you lose equity — or go underwater — with no principal reduction to cushion the loss.",
      },
      {
        question: "Who benefits from an interest-only mortgage?",
        answer:
          "IO loans can make sense for borrowers with irregular income (such as commissioned salespeople or investors) who expect large periodic income windfalls to pay down principal, or for short-term holds where the buyer plans to sell before the IO period ends. They require careful planning and carry meaningful risk.",
      },
      {
        question: "How do I calculate my interest-only payment?",
        answer:
          "Multiply your loan balance by your annual interest rate, then divide by 12. For example: $400,000 × 6.75% ÷ 12 = $2,250 per month. Use the calculator above to find your post-IO fully amortizing payment, which you can compare to your IO payment to plan for the transition.",
      },
    ],
    sources: [
      { label: "CFPB — Interest-only mortgages", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-an-interest-only-mortgage-en-1212/" },
      { label: "CFPB — Adjustable-rate mortgages", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-an-adjustable-rate-mortgage-en-100/" },
      { label: "HUD — Risky or Nontraditional Mortgages", url: "https://www.hud.gov/program_offices/housing/sfh/buying/risky_mortgages" },
    ],
    toolHeading: "Calculate your interest-only mortgage payment",
    toolSubheading: "Enter your loan details to see the fully amortizing P&I. Your IO payment is: loan amount × (rate ÷ 12).",
    preset: { vehiclePrice: 500000, downPayment: 100000, interestRatePct: 6.75, loanTermMonths: 360 },
    relatedSlugs: ["piti-calculator", "affordability-calculator", "amortization-schedule"],
  },

  {
    calculator: "mortgage",
    slug: "home-affordability-calculator",
    updated: "2026-10-26",
    title: "Home Affordability Calculator: How Much House Can I Afford",
    metaDescription:
      "Use our free home affordability calculator to see how much house you can afford. The 28/36 rule, your debt, and down payment all shape your budget.",
    targetKeyword: "home affordability calculator",
    estimatedVolume: 40000,
    estimatedKD: 52,
    h1: "Home Affordability Calculator: How Much House Can I Afford?",
    islandId: "affordability",
    introText:
      "This home affordability calculator uses your income, debts, down payment, and mortgage rate to estimate how much house you can afford. Enter your numbers above to see your target home price and monthly payment. Lenders compare your income with your debts to determine how much you can borrow. Knowing what you can afford before you start shopping helps keep your search realistic and your budget safe.",
    howItWorks:
      "The calculator above applies the 28/36 rule, a common guideline lenders use to gauge affordability. Under this rule, your monthly housing payment should stay at or below 28% of your gross monthly income, and your total debt payments should stay at or below 36%. Your gross income is what you earn before taxes. The lower of these two limits sets your real budget.\n\nThe housing payment here means PITI, not just principal and interest. PITI stands for principal, interest, property taxes, and insurance. If your down payment is under 20%, lenders usually add private mortgage insurance (PMI), which raises the payment. Try our [down payment calculator](/mortgage/down-payment-calculator/) and [closing cost calculator](/mortgage/closing-cost-calculator/) to plan the cash you'll need up front.\n\nOne underwriting trap that stops otherwise-qualified buyers: unaddressed IRS back taxes. Fannie Mae, Freddie Mac, and FHA (Handbook 4000.1) will not underwrite while there's IRS debt outstanding unless you're on a formal long-term installment agreement AND have made at least 3 monthly payments on time. A recorded Notice of Federal Tax Lien blocks approval entirely until it's released, discharged, or subordinated to the new mortgage. If back taxes are in the picture, the [back taxes impact calculator](/tax-resolution/back-taxes-impact-calculator/) shows exactly what stops the loan and how to clear each block. If your price range runs near the loan-size line for conventional loans, read about the [2027 conforming loan limit](/guides/conforming-loan-limit-2027/). Once you have a price range, the [home buying checklist](/checklists/home-buying-checklist/) lays out what to do and check at each stage of the purchase.",
    commonMistakes: [
      "Budgeting for only principal and interest. Property taxes, insurance, and PMI are part of every payment and can add hundreds of dollars a month. If you are buying in Minnesota, see [why a Minnesota proposed tax can change your budget](/guides/minnesota-truth-in-taxation-notice/).",
      "Ignoring existing debt. A car loan or student loan payment shrinks your housing budget close to dollar for dollar under the 36% limit.",
      "Treating the lender's maximum as your target. Lenders may approve a debt-to-income ratio well above 36%, but a higher ratio leaves less room for emergencies.",
      "Using take-home pay instead of gross income. The 28/36 rule is based on income before taxes, so using net pay distorts the result.",
      "Forgetting closing costs and a cash cushion. Stretching your down payment to the limit can leave you short on move-in day and beyond.",
    ],
    workedExample:
      "Say you earn $90,000 a year, or $7,500 in gross monthly income. You pay $400 a month toward existing debt, have $40,000 for a down payment, and face a 6.5% rate on a 30-year loan. Under the 28% housing limit, your maximum monthly payment is $2,100. That is the binding limit here, so it sets your budget. With property tax near 1.1% and insurance around $1,800 a year, you can afford a home priced at about $287,000, with a loan of roughly $247,285. The $2,100 payment breaks down to about $1,563 in principal and interest, $263 in property tax, $150 in insurance, and $124 in PMI, since the down payment is under 20%.",
    faqs: [
      { question: "How does a home affordability calculator decide how much house I can afford?", answer: "A home affordability calculator applies the 28/36 rule to your income, debts, down payment, and rate. It caps your housing payment at 28% of gross monthly income and your total debt at 36%. The lower limit sets your maximum home price. It then includes taxes, insurance, and PMI to show a realistic monthly payment. Before you buy, [check your net worth](/net-worth/) to make sure you're financially ready." },
      { question: "What is the 28/36 rule?", answer: "The 28/36 rule says your monthly housing payment should stay at or below 28% of gross monthly income, and all your debt payments combined should stay at or below 36%. It is a guideline, not a law. Lenders use it to estimate how much you can comfortably borrow." },
      { question: "Can I get approved for more than the 28/36 rule allows?", answer: "Yes. Many lenders approve higher debt-to-income ratios. Fannie Mae allows up to 50% for some automated approvals. A higher ratio means a bigger payment and less cushion for emergencies, so the safer payment may be lower than the maximum you qualify for." },
      { question: "How does existing debt affect how much house I can afford?", answer: "Existing debt lowers your home budget close to dollar for dollar. The 36% total-debt limit covers your housing payment plus car loans, student loans, and credit cards. Every $100 in other monthly debt is $100 less you can spend on housing. Once you buy, our [mortgage payoff calculator](/mortgage/payoff-calculator/) shows how extra payments shorten your loan." },
    ],
    sources: [
      { label: "CFPB — What is a debt-to-income ratio?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-a-debt-to-income-ratio-en-1791/" },
      { label: "CFPB — Figure out how much you want to spend", url: "https://www.consumerfinance.gov/owning-a-home/prepare/figure-out-how-much-you-want-to-spend/" },
      { label: "Fannie Mae — Debt-to-Income Ratios (Selling Guide B3-6-02)", url: "https://selling-guide.fanniemae.com/sel/b3-6-02/debt-income-ratios" },
    ],
    toolHeading: "How much house can you afford?",
    toolSubheading: "Enter your income and debts — the tool uses the 28/36 rule to find your price.",
    preset: { kind: "home", annualIncome: 90000, monthlyDebts: 400, downPayment: 40000, interestRatePct: 6.5, loanTermYears: 30 },
    relatedSlugs: ["down-payment-calculator", "closing-cost-calculator", "payoff-calculator", "amortization-schedule"],
  },

  {
    calculator: "mortgage",
    slug: "down-payment-calculator",
    title: "Down Payment Calculator: How Much You Need (+ PMI)",
    metaDescription:
      "Use our down payment calculator to see how much cash you need, your loan amount, and whether putting under 20% down triggers PMI.",
    targetKeyword: "down payment calculator",
    estimatedVolume: 18000,
    estimatedKD: 44,
    h1: "Down Payment Calculator",
    islandId: "mortgage-extras",
    introText:
      "This down payment calculator shows how much cash you'll need to buy a home and whether your down payment will trigger private mortgage insurance (PMI). Enter the home price and down payment percentage in the calculator above to see your down payment amount, loan amount, and loan-to-value (LTV) ratio.\n\nYou may be surprised to learn that you do not need 20% down. Conventional loans can require as little as 3% down, while FHA loans start at 3.5%. However, putting down less than 20% on a conventional loan usually means paying PMI until you build enough equity.",
    howItWorks:
      "The down payment calculator above uses two numbers: your home price and your down payment percent. It multiplies them to find your down payment in dollars. It then subtracts that from the price to show your loan amount. Finally, it divides the loan amount by the price to find your LTV ratio.\n\nLTV is the figure lenders watch most. A 20% down payment means an 80% LTV, which avoids PMI on a conventional loan. Anything under 20% down pushes your LTV above 80% and usually adds PMI. Once you have a price in mind, see how much you can borrow with the [home affordability calculator](/mortgage/home-affordability-calculator/), and budget the rest with the [closing cost calculator](/mortgage/closing-cost-calculator/).\n\nYour down payment also changes the loan size, and loans above the [conforming loan limit for 2027](/guides/conforming-loan-limit-2027/) are jumbo loans.",
    commonMistakes: [
      "Assuming you must put 20% down. Conventional loans go as low as 3%, and FHA loans start at 3.5%. You can buy with far less.",
      "Forgetting that under 20% down usually means PMI. This extra cost is added to your monthly payment until you reach 20% equity.",
      "Budgeting only for the down payment. Closing costs are separate and due at the same time. Estimate them with the closing cost calculator.",
      "Treating PMI as permanent. You can request cancellation at 80% LTV, and it auto-terminates at 78% LTV under federal law.",
      "Draining all your savings into the down payment. Leave a cushion for moving, repairs, and emergencies after closing.",
    ],
    workedExample:
      "Say you are buying a $400,000 home and put 10% down. Your down payment is $40,000, leaving a loan amount of $360,000. That puts your loan-to-value ratio at 90%. Because that is under 20% down, PMI is likely. If you could put down $40,000 more, your total down payment would reach $80,000, or 20%. That larger down payment would avoid PMI and lower both your loan and your lifetime interest.",
    faqs: [
      { question: "How much down payment do I need?", answer: "It depends on your loan type. Conventional loans can require as little as 3% down, and FHA loans require at least 3.5%. Use the down payment calculator above to turn a percent into a dollar amount for your home price. A 20% down payment is the threshold that avoids PMI on a conventional loan, but it is not required to buy." },
      { question: "Does a down payment under 20% mean I pay PMI?", answer: "Usually, yes. On a conventional loan, a down payment under 20% means your loan-to-value is above 80%, so lenders typically require private mortgage insurance (PMI). PMI protects the lender, not you. It is added to your monthly payment until you build enough equity to remove it." },
      { question: "When can I stop paying PMI?", answer: "You can request PMI cancellation in writing once your balance is scheduled to reach 80% of the home's original value. Your servicer must also automatically terminate PMI at 78% of the original value, as long as you are current on payments. This rule comes from the federal Homeowners Protection Act." },
      { question: "Why does a bigger down payment cost less over time?", answer: "A bigger down payment lowers your loan amount, so you borrow less and pay interest on a smaller balance. Reaching 20% down also avoids PMI entirely. Together, that reduces both your monthly payment and the total interest you pay over the life of the loan." },
    ],
    sources: [
      { label: "CFPB — What is private mortgage insurance?", url: "https://www.consumerfinance.gov/ask-cfpb/what-is-private-mortgage-insurance-en-122/" },
      { label: "CFPB — When can I remove PMI from my loan?", url: "https://www.consumerfinance.gov/ask-cfpb/when-can-i-remove-private-mortgage-insurance-pmi-from-my-loan-en-202/" },
      { label: "HUD — Minimum down payment requirement for FHA", url: "https://answers.hud.gov/FHA/s/article/What-is-the-minimum-down-payment-requirement-for-FHA" },
    ],
    toolHeading: "Calculate your down payment",
    toolSubheading: "See your down payment, loan amount, LTV, and whether PMI applies.",
    preset: { kind: "down-payment", homePrice: 400000, downPaymentPct: 10 },
    relatedSlugs: ["home-affordability-calculator", "closing-cost-calculator", "payoff-calculator", "amortization-schedule"],
  },

  {
    calculator: "mortgage",
    slug: "closing-cost-calculator",
    updated: "2026-10-26",
    title: "Closing Cost Calculator: Estimate Your Total",
    metaDescription:
      "Use this closing cost calculator to estimate what you'll pay at closing. See typical 2-5% costs, what's included, and how to compare lender quotes.",
    targetKeyword: "closing cost calculator",
    estimatedVolume: 14000,
    estimatedKD: 43,
    h1: "Closing Cost Calculator",
    islandId: "mortgage-extras",
    introText:
      "This closing cost calculator gives you a rough idea of what you'll pay at the closing table to complete your home purchase. Enter your home price above for an instant estimate.\n\nClosing costs typically range from about 2% to 5% of the home's price. For a $400,000 home, that works out to roughly $8,000 to $20,000, with a typical bill near $12,000, or about 3%. These fees cover the loan, title work, taxes, and prepaid items.\n\nOne key point many buyers miss: closing costs are separate from (and added on top of) your down payment. This calculator provides a planning estimate; the real numbers will appear on your official Loan Estimate from a lender. Use our [mortgage offer comparison calculator](/mortgage/compare-mortgage-offers-calculator/) to compare lender quotes side by side.",
    howItWorks:
      "The closing cost calculator above multiplies your home price by a typical percentage to estimate your total. It then splits that total into the main fee categories so you can see where the money goes. On a $400,000 home with a typical 3% estimate, that is about $12,000. The rough breakdown is loan origination near $2,400, appraisal and inspection near $800, title insurance and search near $2,000, recording and transfer taxes near $2,000, prepaid taxes and insurance near $2,000, and other lender and third-party fees near $2,800.\n\nUse the result as a budgeting guide, not a final bill. After you apply, the lender must give you a Loan Estimate within three business days. That form lists your real closing costs and your estimated cash to close. You can request Loan Estimates from several lenders and compare them side by side. You can also shop separately for some services, like title work, to save money. Plan the rest of your upfront cash with the [down payment calculator](/mortgage/down-payment-calculator/) and the [home affordability calculator](/mortgage/home-affordability-calculator/). Before you sign, run the [final walkthrough checklist](/checklists/final-walkthrough-checklist/) to confirm the house matches your contract; sellers can prepare with the [home selling checklist](/checklists/home-selling-checklist/).",
    commonMistakes: [
      "Treating closing costs as part of the down payment. They are extra money you bring on top of it.",
      "Budgeting only for the loan fees. Title insurance, transfer taxes, and prepaid escrow items add up fast.",
      "Skipping the lender comparison. Requesting Loan Estimates from several lenders can lower your total.",
      "Assuming every fee is fixed. You can shop for some services, and sellers may cover part of the costs.",
      "Treating this estimate as the final number. Your Loan Estimate has the accurate figures, not a calculator.",
    ],
    workedExample:
      "Maya is buying a $400,000 home. The calculator above uses a typical 3% rate and estimates about $12,000 in closing costs. The breakdown shows loan origination near $2,400, appraisal and inspection near $800, title insurance and search near $2,000, recording and transfer taxes near $2,000, prepaid taxes and insurance near $2,000, and other fees near $2,800. Maya now knows this $12,000 is separate from her down payment. She also sees the range runs from $8,000 at 2% to $20,000 at 5%, so she requests Loan Estimates from three lenders to compare and shops for title services.",
    faqs: [
      { question: "How much are closing costs on a house?", answer: "Closing costs typically run about 2% to 5% of the home price. On a $400,000 home, that is roughly $8,000 to $20,000, with a typical bill near $12,000. The closing cost calculator above estimates your total based on your price." },
      { question: "What is included in closing costs?", answer: "Closing costs include loan origination fees, appraisal and inspection, title insurance and search, recording and transfer taxes, and prepaid taxes and insurance for your escrow account. On a typical $400,000 purchase, these categories together total about $12,000. Transfer tax specifically varies a lot by state; see our [real estate transfer tax guide](/guides/real-estate-transfer-tax-explained/) for worked New Jersey and New York examples." },
      { question: "Are closing costs separate from the down payment?", answer: "Yes. Closing costs are separate from and paid on top of your down payment. The down payment goes toward the home price, while closing costs cover the loan, title, taxes, and prepaid items. Budget for both. You can plan your down payment with the [down payment calculator](/mortgage/down-payment-calculator/)." },
      { question: "Can I lower my closing costs?", answer: "Yes, you have options. You can shop separately for some services, like title work, to save money. You can also compare Loan Estimates from several lenders, and sellers may agree to pay part of the costs." },
      { question: "When do I get the real closing cost numbers?", answer: "Your lender must give you a Loan Estimate within three business days of your application. This form lists your actual closing costs and your estimated cash to close. The calculator above gives a planning estimate, but the Loan Estimate has the real figures." },
    ],
    sources: [
      { label: "CFPB — What fees are paid when closing on a mortgage, and who pays them?", url: "https://www.consumerfinance.gov/ask-cfpb/what-fees-or-charges-are-paid-when-closing-on-a-mortgage-and-who-pays-them-en-1845/" },
      { label: "CFPB — Loan Estimate explainer", url: "https://www.consumerfinance.gov/owning-a-home/loan-estimate/" },
      { label: "CFPB — Get to know loan costs", url: "https://www.consumerfinance.gov/owning-a-home/explore/learn-about-loan-costs/" },
    ],
    toolHeading: "Estimate your closing costs",
    toolSubheading: "Enter the home price for a typical estimate and a fee-by-fee breakdown.",
    preset: { kind: "closing-cost", homePrice: 400000 },
    relatedSlugs: ["down-payment-calculator", "home-affordability-calculator", "payoff-calculator", "amortization-schedule"],
  },
  // Keyword-gap pass (2026-12-06), usda-loan-calculator. Prose via scripts/lib/content_gen.py (drafts + meta in reports/mindmap-pass/2026-12-06-keyword-gap/drafts/).
  {
    "calculator": "mortgage",
    "slug": "usda-loan-calculator",
    "published": "2026-12-06",
    "updated": "2026-12-06",
    "title": "USDA Loan Calculator: Monthly Payment With Guarantee Fees",
    "metaDescription": "Estimate a USDA loan payment with the upfront guarantee fee, declining annual fee, property tax and insurance. Compare three fee scenarios.",
    "targetKeyword": "USDA loan calculator",
    "h1": "USDA Loan Calculator",
    "introText": "For a $250,000 loan at an illustrative 6.5% rate over 30 years, the [United States Department of Agriculture (USDA)](https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans) loan payment is approximately $2,002.72 a month in the first year. That estimate includes $350.00 a month for taxes and insurance and an approximately $72.55 monthly annual guarantee fee. The $2,500 upfront fee is paid separately in this example.\n\nEnter your own price, down payment, rate, term, taxes and insurance in the calculator below to see how the payment changes.",
    "howItWorks": "Our internal calculation puts the first-year payment at approximately $2,002.72 on the stated $250,000 example when the $2,500 upfront fee is paid separately. The annual-fee estimate follows the declining scheduled balance, so the modeled last-year payment is approximately $1,933.09 with the entered taxes and insurance held constant.\n\nThe estimate applies only to the inputs and fee arrangement shown. USDA eligibility, a lender's fee collection arrangement, a different annual-fee method or a later fiscal year's published fees can change which payment is relevant. Check the property and household against [USDA's program information](https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans) and discuss the fee arrangement with a USDA-approved lender.\n\nEnter the applicable fee figures and your loan inputs in the USDA loan calculator, then compare the result with a lender's payment breakdown.\n\nConditions: The example assumes a fixed 6.5% rate, a 30-year term, $3,000 a year in tax, $1,200 a year in insurance, fiscal year 2027 fees, and an annual fee approximated from each loan year's 12 scheduled monthly balances.\n\nWhat would change this answer: Different published fiscal-year fees, a lender's fee calculation or collection arrangement, or failure to meet USDA property-location or household-income rules would change the answer.",
    "sections": [
      {
        "heading": "USDA Loan Calculator",
        "body": "A USDA loan payment includes principal, interest, the annual guarantee fee, and the property tax and insurance amounts you enter. The calculator also shows the upfront guarantee fee separately. Enter a home price and down payment to set the starting loan amount, then enter an interest rate and term to calculate principal and interest. The displayed 6.5% rate is an illustrative input, not a market rate or a loan offer.\n\nIn our internal calculation, we modeled three fee scenarios on a $250,000 loan at 6.5% over 30 years. Each uses $3,000 a year in property tax and $1,200 a year in insurance. We calculated each loan year's annual fee from the average of its 12 scheduled monthly balances, then divided that fee into monthly amounts. This is our approximation of the average annual scheduled unpaid principal balance described in [7 Code of Federal Regulations (CFR) 3555.107](https://www.law.cornell.edu/cfr/text/7/3555.107), rather than a lender quote.\n\nWith the upfront fee paid separately, principal and interest are $1,580.17 a month and the first-year payment is $2,002.72. Adding the $2,500 upfront fee to the loan raises the first-year estimate to $2,019.24; that row is a hypothetical lender scenario, not a claim that USDA permits financing the fee. Raising the annual fee input to the 0.5% federal ceiling produces $2,033.81. The ceiling is not the published fiscal year 2027 fee. Run the same home price through the [Federal Housing Administration (FHA) loan calculator](/mortgage/fha-calculator/) to compare payment estimates. Walk away from this result if the property or your household income falls outside USDA eligibility rules; check [USDA's program information](https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans) and ask a USDA-approved lender about eligibility before using this payment to make a decision.\n\n| Fee scenario | Upfront fee | Loan amount | First-year monthly annual fee | First-year monthly payment | Last-year monthly payment |\n|---|---|---|---|---|---|\n| Fiscal year 2027 fees; upfront fee paid separately | $2,500 | $250,000 | Approximately $72.55 | Approximately $2,002.72 | Approximately $1,933.09 |\n| Fiscal year 2027 fees; hypothetical upfront fee added to loan | $2,500 | $252,500 | Approximately $73.27 | Approximately $2,019.24 | Approximately $1,948.92 |\n| Upfront fee paid separately; annual fee input at 0.5% federal ceiling | $2,500 | $250,000 | Approximately $103.64 | Approximately $2,033.81 | Approximately $1,934.34 |"
      },
      {
        "heading": "How to Use the USDA Loan Calculator",
        "body": "The USDA loan calculator uses your entries to estimate a payment; its default entries are an example rather than an eligibility finding. Home price and down payment determine the base loan amount. Interest rate and term determine the level monthly principal-and-interest amount. Enter property tax and insurance as yearly amounts so the calculator can include their monthly shares in the payment.\n\nThe fee fields let you replace the defaults when you have figures for the transaction you are considering. The upfront guarantee fee defaults to 1.00%, and the annual fee defaults to 0.35%. Those are the rates in USDA's fiscal year 2027 bulletin for purchase and refinance transactions. If you change either field, read the result as a scenario using your entered rate, not as a statement that USDA has changed its published fee.\n\nUse the checkbox labeled \"Scenario: my lender adds the upfront fee to the loan\" only to explore that arrangement. With the default $250,000 base loan, checking it makes the illustrated loan amount $252,500. It changes principal and interest as well as the annual-fee estimate because both calculations use the higher loan amount. The USDA fee bulletin does not establish whether the upfront charge may be financed. Ask a USDA-approved lender how the fee would be collected before treating the checked result as an available loan structure.\n\nRead the first-year and last-year payment outputs together. Principal and interest stay level under the calculator's fixed-rate assumption, while its estimated annual fee follows the declining scheduled balance. The last-year figure therefore answers a different question from the first-year figure. Neither output predicts a change in the property tax or insurance amounts you entered; those amounts are held constant in this estimate.\n\nThe total annual-fees output adds the modeled annual charges over the entered term. It does not include the upfront guarantee fee in that total. For the default scenario with the upfront fee paid separately, modeled annual fees total $17,169.45 over 30 years. Look at that amount alongside the separate $2,500 upfront charge when comparing fee arrangements."
      },
      {
        "heading": "USDA Guarantee Fees",
        "body": "USDA's [fiscal year 2027 fee bulletin](https://content.govdelivery.com/accounts/USDARD/bulletins/42b1054) sets a 1.00% upfront guarantee fee and a 0.35% annual fee for both purchase and refinance transactions. Fiscal year 2027 runs from October 1, 2026, through September 30, 2027. On the example $250,000 loan, 1.00% produces a $2,500 upfront fee. Treat that charge separately from the monthly payment unless a lender confirms another collection arrangement.\n\nThe federal rule describes who owes the charges to USDA and how their cost can reach a borrower. Under 7 CFR 3555.107(g), the lender pays a nonrefundable upfront guarantee fee and may pass its cost to the borrower. The rule caps that fee at 3.5% of the principal obligation and says the current fee may change periodically. The cap is a limit on the charge, not the fiscal year 2027 rate. For a payment estimate using the published rate, keep the calculator's upfront field at 1.00%.\n\nUnder 7 CFR 3555.107(h), USDA may impose an annual fee on the lender for the life of the loan. The rule caps it at 0.5% of the average annual scheduled unpaid principal balance and allows the lender to pass the cost to the borrower. The published fiscal year 2027 rate is 0.35%. Entering 0.5% in the calculator shows a ceiling scenario; it does not describe the fee USDA announced for that fiscal year.\n\nThe annual fee in this calculator falls as the scheduled balance falls. For the default example, our scheduled-balance approximation puts it at about $72.55 a month in the first year, $54.01 a month in year 15 and $2.92 a month in the last year. A quicker calculation, 0.35% of the starting $250,000 balance divided by 12, gives $72.92 a month. That $72.92 is a flat-starting-balance approximation for the first year. Repeating it for every year would miss the declining balance used in our estimate.\n\nThe exact annual-fee amount a lender collects may differ from this model's approximation. Keep the fee year in view as well: if USDA publishes different fees for a later fiscal year, replace the defaults with the applicable published figures rather than carrying the fiscal year 2027 example forward."
      },
      {
        "heading": "Who Qualifies for a USDA Loan",
        "body": "USDA loan eligibility depends in part on property location and household income. The payment calculator does not determine either. Its $0 down default is an input for estimating a payment, not a finding that a particular applicant qualifies for a loan with that down payment.\n\nUse USDA's [Single Family Housing Guaranteed Loan Program page](https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans) for program eligibility information, then ask a USDA-approved lender to assess the property and household you have in mind. Do that before relying on a favorable payment comparison. A calculated monthly amount cannot make an ineligible property or household eligible.\n\nKeep the eligibility question separate from the payment question when you use the tool. For the payment question, you can enter a price, rate, term, taxes and insurance and see the effect of each. For the eligibility question, the calculator has no household-income or property-location result. A lower displayed payment cannot settle a question the inputs do not address.\n\nA useful comparison begins with the same home price across the payment tools. If USDA eligibility remains uncertain, keep the USDA figure as a conditional estimate and calculate another loan option as well. That gives you a payment figure to discuss with a lender without assuming the USDA program is available for the property."
      },
      {
        "heading": "USDA vs FHA vs Conventional Payments",
        "body": "Compare USDA, Federal Housing Administration (FHA) and conventional payment figures using the same home price and the same tax and insurance assumptions. Otherwise, a change in the home or its entered costs can obscure the loan difference you meant to examine. Use this USDA loan calculator for the USDA fee estimate and the linked FHA loan calculator for a separate FHA estimate.\n\nA payment comparison needs more than the first displayed monthly number. In the USDA example, the $2,500 upfront fee is outside the $2,002.72 first-year monthly estimate. The alternative checkbox puts that fee into the hypothetical loan amount and raises the first-year estimate to $2,019.24. If you compare those rows with another payment, state which upfront-fee arrangement each USDA number assumes.\n\nFor the program-level choice between USDA and FHA, read [USDA loan vs FHA loan](/compare/usda-loan-vs-fha-loan/) after calculating the payments. If you want another payment estimate with property tax and insurance entered explicitly, use the [mortgage payment calculator with taxes and insurance](/mortgage/piti-calculator/). Neither comparison replaces a lender's eligibility determination or a quote for the loan you are considering.\n\nA conventional payment should likewise use the same price and entered housing costs. This calculator does not supply conventional-loan terms or fees, so do not treat the USDA result alone as proof that USDA costs less. The narrower conclusion supported by the model is that changing the treatment of the upfront fee or the annual fee changes the USDA estimate, even when the example home price and rate stay fixed."
      },
      {
        "heading": "What Would Change Our USDA Payment Answer",
        "body": "A different USDA fee for a later fiscal year would change the fee portion of this estimate. The fiscal year 2027 bulletin supplies the calculator's default 1.00% upfront and 0.35% annual rates; the regulation says the upfront fee may change periodically. Check [USDA's fee bulletin](https://content.govdelivery.com/accounts/USDARD/bulletins/42b1054) and the applicable USDA fee notice before using these defaults for a transaction in another fiscal year.\n\nA lender's treatment of the upfront fee would change both the amount due separately and, in the hypothetical add-to-loan scenario, the calculated monthly payment. On the stated example inputs, those first-year monthly estimates are $2,002.72 and $2,019.24 respectively.\n\nA lender's annual-fee calculation may also differ from our scheduled-balance approximation. Compare the lender's payment breakdown with the calculator's principal-and-interest, annual-fee, tax and insurance amounts to locate the difference. If the property or household fails USDA eligibility rules, stop using a USDA payment as the basis for choosing that loan and compare available alternatives."
      },
      {
        "heading": "Our Takeaway",
        "body": "Our internal calculation puts the first-year payment at approximately $2,002.72 on the stated $250,000 example when the $2,500 upfront fee is paid separately. The annual-fee estimate follows the declining scheduled balance, so the modeled last-year payment is approximately $1,933.09 with the entered taxes and insurance held constant.\n\nThe estimate applies only to the inputs and fee arrangement shown. USDA eligibility, a lender's fee collection arrangement, a different annual-fee method or a later fiscal year's published fees can change which payment is relevant. Check the property and household against [USDA's program information](https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans) and discuss the fee arrangement with a USDA-approved lender.\n\nEnter the applicable fee figures and your loan inputs in the USDA loan calculator, then compare the result with a lender's payment breakdown.\n\nConditions: The example assumes a fixed 6.5% rate, a 30-year term, $3,000 a year in tax, $1,200 a year in insurance, fiscal year 2027 fees, and an annual fee approximated from each loan year's 12 scheduled monthly balances.\n\nWhat would change this answer: Different published fiscal-year fees, a lender's fee calculation or collection arrangement, or failure to meet USDA property-location or household-income rules would change the answer."
      }
    ],
    "commonMistakes": [
      "Do not use the USDA estimate as your only payment figure if you have not established whether the property and household meet USDA's location and income rules. Start with [USDA's program page](https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans) and a USDA-approved lender. If the loan is unavailable, compare an FHA or conventional option instead of adjusting the calculator until the USDA payment looks affordable.",
      "The estimate also does not settle how an upfront fee would be collected. The published bulletin states the fiscal year 2027 fee rates, while the cited regulation says the lender may pass the upfront cost to the borrower. Neither source cited here establishes that adding the fee to the loan is available for your transaction. Leave the checkbox off for a fee-paid-separately estimate.",
      "If you need a payment based on a lender's terms, replace the illustrative 6.5% rate and the example tax and insurance entries with figures for the home and loan you are evaluating. A payment calculated from example entries answers what those entries produce. It does not answer what a lender will offer you."
    ],
    "commonMistakesHeading": "Who This Is Not For",
    "faqs": [
      {
        "question": "How is the USDA monthly payment calculated?",
        "answer": "The calculator adds monthly principal and interest, its estimated monthly annual guarantee fee, and the monthly shares of the property tax and insurance amounts you enter. It shows the upfront fee separately unless you select the hypothetical checkbox for adding that fee to the loan. For the default example with the fee paid separately, $1,580.17 of principal and interest, about $72.55 of annual fee, and $350.00 of tax and insurance produce a first-year estimate of about $2,002.72."
      },
      {
        "question": "What are the USDA guarantee fees for fiscal year 2027?",
        "answer": "USDA's fiscal year 2027 bulletin sets a 1.00% upfront guarantee fee and a 0.35% annual fee for purchase and refinance transactions. That fiscal year runs from October 1, 2026, through September 30, 2027. On the example $250,000 base loan, the 1.00% upfront charge is $2,500. Use the published rates applicable to the transaction you are evaluating."
      },
      {
        "question": "Does the USDA annual fee go down over time?",
        "answer": "The calculator's estimated annual-fee amount falls as the scheduled unpaid principal balance falls. Its calculation approximates the balance measure described in 7 CFR 3555.107(h). On the default example, the estimated monthly fee is $72.55 in the first year, $54.01 in year 15 and $2.92 in the last year."
      },
      {
        "question": "Can I enter a $0 down payment?",
        "answer": "Yes. The calculator accepts $0 down, and its default example uses that input. A $0 entry calculates a payment scenario; it does not establish loan eligibility or the terms a lender would offer. Check [USDA's eligibility information](https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans) and ask a USDA-approved lender about the property and household before relying on the estimate."
      },
      {
        "question": "How much house can I afford with a USDA loan?",
        "answer": "This calculator estimates a payment from the home price and other figures you enter; it does not calculate an affordable home price or determine USDA eligibility. Enter a candidate price to see its payment, then check property-location and household-income eligibility through [USDA's program page](https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans) and a USDA-approved lender. Do not read a displayed payment as an approval amount."
      },
      {
        "question": "Can the upfront USDA fee be rolled into the loan?",
        "answer": "The cited USDA bulletin gives the upfront fee rate but does not say the fee can be financed. Under 7 CFR 3555.107(g), the lender pays the fee and may pass its cost to the borrower. The calculator's add-to-loan checkbox is a hypothetical scenario, not a statement that the arrangement is available. Ask a USDA-approved lender how the fee would be collected for your transaction."
      },
      {
        "question": "Why does the first-year annual fee differ from 0.35% of the starting balance divided by 12?",
        "answer": "Using the flat starting balance on the $250,000 example gives $72.92 a month, which is a first-year shortcut. Our calculation instead uses the average of 12 scheduled monthly balances in the first loan year, producing approximately $72.55 a month. The same scheduled-balance approach makes the estimated fee decline in later years."
      },
      {
        "question": "Should I compare the USDA estimate with an FHA payment?",
        "answer": "Yes, if both are options you are considering. Enter the same home price, tax and insurance assumptions in this calculator and the linked FHA loan calculator. Keep the USDA upfront-fee arrangement clear when comparing monthly figures, and check [USDA's program information](https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans) and ask a USDA-approved lender about eligibility before treating the USDA estimate as an available offer."
      }
    ],
    "sources": [
      {
        "label": "USDA Rural Development: Fiscal Year 2027 Conditional Commitment Notice (SFH Guaranteed bulletin, Sept. 16, 2026)",
        "url": "https://content.govdelivery.com/accounts/USDARD/bulletins/42b1054"
      },
      {
        "label": "7 CFR 3555.107: Guarantee fees and loan note guarantee (Cornell Legal Information Institute)",
        "url": "https://www.law.cornell.edu/cfr/text/7/3555.107"
      },
      {
        "label": "USDA Rural Development: Single Family Housing Guaranteed Loan Program",
        "url": "https://www.rd.usda.gov/programs-services/single-family-housing-programs/single-family-housing-guaranteed-loans"
      }
    ],
    "toolHeading": "Estimate Your USDA Loan Payment",
    "toolSubheading": "Fees shown are USDA's fiscal year 2027 figures; replace the rate, taxes and insurance with your own.",
    "islandId": "usda-loan-calculator",
    "preset": {
      "price": 250000,
      "downPayment": 0,
      "ratePct": 6.5,
      "termYears": 30,
      "upfrontFeePct": 1,
      "annualFeePct": 0.35,
      "addUpfrontToLoan": false,
      "annualPropertyTax": 3000,
      "annualInsurance": 1200
    },
    "relatedSlugs": [
      "fha-calculator",
      "va-loan-calculator",
      "piti-calculator"
    ]
  },
  // Keyword-gap pass (2026-12-06), compare-mortgage-offers-calculator. Prose via scripts/lib/content_gen.py (drafts + meta in reports/mindmap-pass/2026-12-06-keyword-gap/drafts/).
  {
    "calculator": "mortgage",
    "slug": "compare-mortgage-offers-calculator",
    "published": "2026-12-06",
    "updated": "2026-12-06",
    "title": "Compare Mortgage Offers: Rate, Points and Fees Side by Side",
    "metaDescription": "Use a compare mortgage offers calculator to weigh payments, points, lender credits and fees over the years you expect to keep the loan.",
    "targetKeyword": "compare mortgage offers calculator",
    "h1": "Compare Mortgage Offers Calculator",
    "introText": "Compare mortgage offers by adding upfront costs to the interest you would pay while keeping each loan. In our illustrative model, the cheapest offer at 2 years costs $41,081.96, while a different offer wins at 5 years.\n\nEnter your offers in the calculator below, then change the years you expect to keep the loan to see whether your choice changes.",
    "howItWorks": "Choose the lowest interest-plus-upfront cost at a holding period you can defend, while checking that the full payment and cash needed at closing work for you. In our internal calculation, Offer C costs least at 2 years and Offer B costs least at 5 and 10 years. The lower 6.0% rate does not win every time because Offer B requires more cash upfront.\n\nThe 31-month figure is a simple payment-based payback for B versus A, not a promise that B becomes the cheapest of all three offers in that month. A different quoted rate, point charge, lender credit or holding period can reverse the ranking. Put the figures from your Loan Estimates into the compare mortgage offers calculator and run your shortest and most likely holding periods.\n\nConditions: The illustrated ranking assumes a $300,000 loan with a 30-year term for each offer and uses upfront cost plus interest paid over the years kept. The rates, points, fees and credit are illustrative inputs.\n\nWhat would change this answer: A shorter or longer holding period, a sale or refinance, an adjustable rate, different loan amounts or terms, or a different quoted rate reduction for points could change the lowest-cost offer.",
    "sections": [
      {
        "heading": "Compare Mortgage Offers Calculator",
        "body": "The cheapest mortgage offer depends on how long you keep the loan. Enter two or three offers with each loan amount, rate, term, points, other upfront fees and lender credit. Set the years you expect to keep the loan. The calculator shows monthly principal and interest, upfront cost, interest paid and total cost for each offer, then highlights the lowest total cost.\n\nIn our internal calculation, we modeled three offers on the same $300,000, 30-year loan. The rates and charges are illustrative inputs, not market offers. Offer A has a 6.5% rate, no points and $3,000 in fees. Offer B has a 6.0% rate, 1 point and $3,000 in fees. Offer C has a 6.75% rate, $3,000 in fees and a $2,000 lender credit. The table adds upfront cost to interest paid during each holding period. It excludes principal repaid, which builds equity.\n\nAt 2 years, Offer C costs least because its lender credit reduces upfront cost to $1,000. At 5 and 10 years, Offer B costs least despite its $6,000 upfront cost. You can reproduce each row by entering the listed offers and changing the holding period. If the fees on your estimates need sorting before you enter them, use the [closing cost calculator](/mortgage/closing-cost-calculator/).\n\n| Years kept | Offer A: 6.5% | Offer B: 6.0% | Offer C: 6.75% | Lowest cost |\n|---|---|---|---|---|\n| 2 years | $41,577.98 | $41,572.34 | $41,081.96 | Offer C |\n| 5 years | $97,605.18 | $93,082.16 | $99,374.79 | Offer B |\n| 10 years | $184,872.87 | $172,895.36 | $190,398.31 | Offer B |\n\nWalk away from this result if your loan amounts or terms differ, or if you may sell or refinance before the modeled holding period. The simple payment-based payback for B versus A reaches month 31; at 2 years, C is the lowest-cost offer in this model."
      },
      {
        "heading": "How to Read Loan Estimates",
        "body": "Copy comparable figures from each Loan Estimate before deciding which mortgage offer costs less. The [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/owning-a-home/loan-estimate/) says a Loan Estimate describes the loan you requested and recommends requesting multiple estimates from different lenders. Put the estimates next to one another so you can catch differences before entering the numbers.\n\nStart with the loan amount and term. A payment comparison loses its meaning if one estimate uses a different amount or repayment period. Check the purpose, product and loan type as well. Those fields tell you whether the estimates describe the same kind of borrowing decision. If an estimate differs from what you requested, ask the lender why before using it as a comparison input.\n\nEnter the stated interest rate, then read the monthly principal-and-interest figure. The calculator computes its own payment from the amount, rate and term. Compare that result with the estimate before relying on the cost ranking. The CFPB also directs borrowers to review Estimated Total Monthly Payment, which can include charges beyond principal and interest. This calculator's payment result does not represent that broader figure.\n\nFor upfront charges, identify points, other fees and any lender credit. Enter each charge once. Estimated Closing Costs and Estimated Cash to Close are useful checks, but they are not interchangeable with the calculator's individual fee inputs. Cash to close answers how much money you need at closing; this comparison isolates the stated financing charges. If you need to work through the closing-cost figures, use the [closing cost calculator](/mortgage/closing-cost-calculator/) before copying fees into each offer.\n\nThe [CFPB's explanation of points and lender credits](https://www.consumerfinance.gov/ask-cfpb/what-are-discount-points-and-lender-credits-and-how-do-they-work-en-136/) says points lower the rate in exchange for more cash at closing, while lender credits reduce closing costs in exchange for a higher rate. Ask the lender to explain the quoted rate associated with any point or credit. Do not assume that the same point charge produces the same rate reduction across offers.\n\n1. Check that the loan amount, term, purpose, product and loan type match the comparison you intend to make.\n1. Copy the rate and compare the calculated principal-and-interest payment with the estimate.\n1. Separate points, other upfront fees and lender credits so each amount enters the calculator once.\n1. Read Estimated Total Monthly Payment and Estimated Cash to Close separately from the calculator's financing-cost result."
      },
      {
        "heading": "Break-Even Month for Mortgage Points",
        "body": "A simple break-even month divides the extra upfront cost of a lower-payment offer by its monthly payment saving. In the illustration, Offer B costs $6,000 upfront and Offer A costs $3,000. B therefore requires $3,000 more at closing. Its $1,798.65 monthly principal-and-interest payment is $97.55 below A's $1,896.20 payment.\n\nDivide $3,000 by $97.55 to get 30.75 months. Round up to month 31 for the simple payment-based payback. If you expect to keep the loan for less time, that monthly saving alone will not recover the extra upfront cash. If you expect to keep it longer, the lower payment has more months to offset the initial difference.\n\nThe break-even line and the total-cost ranking answer related but distinct questions. Break-even uses the difference in monthly payments. The table uses upfront cost plus interest paid during the holding period, leaving out principal repaid because it becomes equity. Under that cost method, B costs $41,572.34 at 2 years versus A's $41,577.98, even though the simple payment-based payback has not reached month 31. C costs less than either at that horizon.\n\nUse the break-even line as a quick screen for a points decision, then use the total-cost result for the holding period you expect. For a closer look at how a payment is split between interest and principal over time, open the [mortgage amortization calculator](/mortgage/amortization-schedule/). It helps explain why a payment-based payback and an interest-plus-upfront comparison can differ.\n\nThe CFPB suggests asking a loan officer to calculate costs for the shortest, longest and most likely periods you might keep a loan. Run those periods in this calculator too. A single holding-period entry can hide a change in the cheapest offer."
      },
      {
        "heading": "When the Lower Rate Is Not Cheaper",
        "body": "The lowest rate does not always produce the lowest cost over the time you keep a mortgage. Offer B's 6.0% rate is below Offer C's 6.75%, and B's monthly payment is lower. Yet B requires $6,000 upfront compared with C's $1,000. After 2 years, the modeled interest-plus-upfront cost is $41,572.34 for B and $41,081.96 for C.\n\nThe ordering reverses at the longer modeled periods. At 5 years, B costs $93,082.16 while C costs $99,374.79. At 10 years, B costs $172,895.36 while C costs $190,398.31. C's credit helps at closing, but the higher rate increases interest paid over time. B's point increases cash needed at closing, while its lower rate reduces later interest. The holding period determines which effect has more time to matter.\n\nA sale or refinance can shorten that period. If either is a real possibility, run the shorter period instead of treating the full 30-year term as your holding period. The [refinance calculator](/mortgage/refinance-calculator/) addresses a different decision: comparing a proposed refinance with an existing loan. Use it when that is the choice in front of you, rather than treating a new-purchase offer comparison as a refinance calculation.\n\nThis example does not establish what rate reduction a point should buy. The CFPB says that reduction depends on the lender, loan type and mortgage market. Enter the rate each lender has quoted alongside its point charge. If a lender cannot show the rate with and without points, ask for both versions before treating the quoted point as a worthwhile purchase."
      },
      {
        "heading": "Compare Mortgage Offers with Different Inputs",
        "body": "Change one offer's inputs only when its Loan Estimate gives you a reason to change them. A lender credit belongs in the credit field, where it reduces upfront cost. Points belong in the points field, expressed as a percent of the loan amount. Other upfront fees belong in their own field. On a $300,000 loan, the illustrated 1 point on Offer B costs $3,000; its separate $3,000 fee brings upfront cost to $6,000.\n\nOffer C shows the reverse tradeoff. Its $3,000 in fees minus a $2,000 lender credit leaves $1,000 upfront in this calculation. The credit does not reduce the rate entered for C. Its illustrated rate is 6.75%, and its monthly principal-and-interest payment is $1,945.79. Keeping the credit and rate together matters because entering only the credit would make C look cheaper without accounting for its higher interest cost.\n\nUse the number-of-offers control to compare two offers when those are the estimates you have. Add a third when you have a third estimate or a lender gives you another version with different points or credits. Keep the loan amount and term consistent when you want a clean comparison of rates and charges. If they differ, read the outputs as costs for different borrowing arrangements rather than a pure rate comparison.\n\nEnter the period you expect to keep the loan, then run shorter and longer periods if your plans are uncertain. The modeled winner changes between 2 and 5 years. That makes the holding-period field a decision input, not a label describing the loan's full repayment term."
      },
      {
        "heading": "What Would Change Our Answer",
        "body": "A different holding period can change the lowest-cost offer. In our model, C wins at 2 years and B wins at 5 and 10 years. Moving an expected sale or refinance earlier can favor the offer with less upfront cost; keeping the loan longer gives a lower rate more time to reduce interest. Run more than one plausible holding period when you cannot settle on one.\n\nDifferent loan amounts, terms, fees, credits or quoted rate reductions can also change the result. Compare the figures on the Loan Estimates you receive rather than carrying over the illustration's 6.0%, 6.5% or 6.75% inputs. If a point buys a different quoted rate than Offer B's illustrated rate, recalculate both the payment difference and the cost at your holding period.\n\nThe model excludes taxes, insurance, mortgage insurance and the time value of money. An excluded monthly charge could change how affordable an offer feels even when the interest-plus-upfront ranking stays the same. If you plan to judge an extra upfront payment against another use for that cash, the simple break-even line does not price that alternative. Keep the calculator's narrower cost definition in view when you make the choice."
      },
      {
        "heading": "Our Takeaway",
        "body": "Choose the lowest interest-plus-upfront cost at a holding period you can defend, while checking that the full payment and cash needed at closing work for you. In our internal calculation, Offer C costs least at 2 years and Offer B costs least at 5 and 10 years. The lower 6.0% rate does not win every time because Offer B requires more cash upfront.\n\nThe 31-month figure is a simple payment-based payback for B versus A, not a promise that B becomes the cheapest of all three offers in that month. A different quoted rate, point charge, lender credit or holding period can reverse the ranking. Put the figures from your Loan Estimates into the compare mortgage offers calculator and run your shortest and most likely holding periods.\n\nConditions: The illustrated ranking assumes a $300,000 loan with a 30-year term for each offer and uses upfront cost plus interest paid over the years kept. The rates, points, fees and credit are illustrative inputs.\n\nWhat would change this answer: A shorter or longer holding period, a sale or refinance, an adjustable rate, different loan amounts or terms, or a different quoted rate reduction for points could change the lowest-cost offer."
      }
    ],
    "commonMistakes": [
      "This calculator is not a full monthly housing-budget estimate. It compares the stated financing inputs using principal and interest for the payment, then upfront charges and interest for the cost over your chosen period. It leaves out taxes, insurance and mortgage insurance. If your immediate question is how much cash you need at closing, read Estimated Cash to Close on each Loan Estimate and work through the charges with the [closing cost calculator](/mortgage/closing-cost-calculator/).",
      "It is also a poor fit for choosing between offers with rates that may change during the period you enter. The illustration and its 31-month payment-based payback use the listed rates as inputs. A later rate change could change payments and the cost ranking. Check the product and loan type on each Loan Estimate before applying the illustrated fixed-rate comparison to your decision.",
      "Do not use the modeled winner as a market recommendation. The three rates are illustrative, and the calculator does not supply lender quotes. Obtain Loan Estimates for the loans you are considering, enter their figures, and choose a holding period you can explain. If a fee or credit is unclear, ask the lender to identify the charge and its effect on the quoted rate before comparing results."
    ],
    "commonMistakesHeading": "Who This Is Not For",
    "faqs": [
      {
        "question": "How do I compare two mortgage offers?",
        "answer": "Enter each offer's loan amount, rate, term, points, other upfront fees and lender credit. Set the years you expect to keep the loan, then compare monthly principal and interest, upfront cost and total interest-plus-upfront cost. Start by checking that both Loan Estimates describe the amount and type of loan you intend to compare. If the estimates use different terms or amounts, the cost difference includes those differences as well as the rate and fees."
      },
      {
        "question": "What is a discount point?",
        "answer": "A discount point is an upfront charge associated with a lower interest rate. One point equals 1% of the loan amount, so the illustrated point on a $300,000 loan costs $3,000. Enter the points shown for the offer and the rate quoted with those points. A point's effect on the rate varies; ask the lender for a version without points if you need to compare the tradeoff."
      },
      {
        "question": "What is a lender credit?",
        "answer": "A lender credit reduces closing costs upfront in exchange for a higher interest rate, as the CFPB explains for rate-related credits. Enter the credit separately from fees so it reduces the calculator's upfront cost. In the illustration, Offer C has $3,000 in fees and a $2,000 credit, leaving $1,000 upfront. Include C's quoted 6.75% rate too, since the credit alone does not describe its later interest cost."
      },
      {
        "question": "How do I find the break-even month for mortgage points?",
        "answer": "Divide the extra upfront cost of the points offer by its monthly payment saving. In the illustrated B-versus-A comparison, $3,000 divided by $97.55 equals 30.75 months, so the simple payment-based payback reaches month 31. Check the total cost at the years you expect to keep the loan as a separate step. That result counts interest paid rather than treating every dollar of the payment as a cost."
      },
      {
        "question": "Should I pay points on a mortgage offer?",
        "answer": "Consider points if the quoted lower rate reduces cost over a period you expect to keep the loan and you can cover the higher upfront charge. In the illustration, Offer B is cheapest at 5 and 10 years, but Offer C is cheapest at 2 years. If a sale or refinance could shorten your holding period, compare the shorter period too. Ask the lender to show the same loan with and without points so you can enter both quoted rates."
      },
      {
        "question": "What should I enter from my Loan Estimate?",
        "answer": "Enter the loan amount, rate and term from each Loan Estimate, followed by points, other upfront fees and any lender credit. Compare the calculator's principal-and-interest payment with the estimate. Review Estimated Total Monthly Payment and Estimated Cash to Close separately: the calculator does not treat either as a single fee input. If you cannot tell whether a charge is already included in another figure, ask the lender to identify it before entering it twice."
      },
      {
        "question": "Why can the cheapest offer change when I change the years kept?",
        "answer": "Upfront charges are paid at the start, while interest accumulates during the time you keep the loan. The illustrated lender credit gives Offer C the lowest upfront cost and the lowest modeled cost at 2 years. Offer B's lower rate produces the lowest modeled cost at 5 and 10 years despite its higher upfront charge. Change the holding-period field to reflect a possible sale or refinance rather than relying only on the loan's 30-year term."
      }
    ],
    "sources": [
      {
        "label": "CFPB: Loan Estimate explainer",
        "url": "https://www.consumerfinance.gov/owning-a-home/loan-estimate/"
      },
      {
        "label": "CFPB: How should I use lender credits and points?",
        "url": "https://www.consumerfinance.gov/ask-cfpb/what-are-discount-points-and-lender-credits-and-how-do-they-work-en-136/"
      }
    ],
    "toolHeading": "Compare Up to Three Mortgage Offers",
    "toolSubheading": "Enter the rate, points and fees from each Loan Estimate and the years you expect to keep the loan.",
    "islandId": "compare-mortgage-offers-calculator",
    "preset": {
      "horizonYears": 5
    },
    "relatedSlugs": [
      "closing-cost-calculator",
      "refinance-calculator",
      "amortization-schedule"
    ]
  },
  // Keyword-gap pass (2026-12-06), 50-year-mortgage-calculator. Prose via scripts/lib/content_gen.py (drafts + meta in reports/mindmap-pass/2026-12-06-keyword-gap/drafts/).
  {
    "calculator": "mortgage",
    "slug": "50-year-mortgage-calculator",
    "published": "2026-12-06",
    "updated": "2026-12-06",
    "title": "50-Year Mortgage Calculator: Payment and Total Interest",
    "metaDescription": "Compare payments and total interest on 15-, 30-, 40-, and 50-year mortgages. Enter your loan amount and rate to see what a longer term changes.",
    "targetKeyword": "50 year mortgage calculator",
    "h1": "50-Year Mortgage Calculator",
    "introText": "On a $400,000 loan at an illustrative 6.5%, a 50-year mortgage lowers the principal-and-interest payment by $273.40 a month compared with 30 years, but adds $442,742.58 in total interest.\n\nEnter your loan amount and rate in the calculator below to compare terms using your own figures.",
    "howItWorks": "Our internal calculation puts the tradeoff at $273.40 less per month and $442,742.58 more in full-term interest for 50 years versus 30 years on a $400,000 loan at an illustrative 6.5%. If the 30-year payment fits your budget, the 50-year term's interest cost is difficult to justify from this comparison. If the payment is the binding constraint, compare a lower-priced home or larger down payment before relying on a longer term.\n\nThe answer changes if the rates differ, the longer term is unavailable, or you plan to pay extra principal. The figures also exclude costs beyond principal and interest. Enter the amount and rate you want to compare in the 50 year mortgage calculator.\n\nConditions: Fixed, level principal-and-interest payments on the same $400,000 loan at an illustrative 6.5% for every term. The interest totals assume scheduled payments for the full term.\n\nWhat would change this answer: Different rates by term, unavailable longer terms, extra principal payments, or a change to the qualified-mortgage term rule would require a new comparison.",
    "sections": [
      {
        "heading": "50-Year Mortgage Calculator",
        "body": "The 50-year mortgage calculator compares monthly principal-and-interest payments and total interest across loan terms. Enter a loan amount, edit the illustrative interest rate, and select the term to compare against. The results table shows 15, 20, 30, 40, and 50 years side by side. Its payment and interest difference columns use the term you selected as the base.\n\nIn our internal calculation, we held the loan at $400,000 and the fixed rate at an illustrative 6.5% for every term. We calculated level payments and total interest for three decision cases: 15, 30, and 50 years. At 15 years, the payment is $3,484.43 a month and total interest is $227,197.30. At 30 years, the payment falls to $2,528.27 and interest rises to $510,177.95. At 50 years, the payment falls to $2,254.87 while interest reaches $952,920.53.\n\nThe 50-year payment is $273.40 lower per month than the 30-year payment, a 10.8% reduction. Total interest is $442,742.58 higher, an 86.8% increase. These figures cover principal and interest only. The calculation uses the same rate across terms so you can isolate the effect of the repayment period; a lender's rates and available terms may differ. Reproduce the comparison by entering $400,000 and 6.5% below, then use the [mortgage extra payment calculator](/mortgage/extra-payment-calculator/) to examine what extra principal payments would change.\n\n| Term | Monthly payment | Total interest | Decision point |\n|---|---|---|---|\n| 15 years | $3,484.43 | $227,197.30 | Highest payment of these three cases; lowest total interest |\n| 30 years | $2,528.27 | $510,177.95 | Middle payment and interest total |\n| 50 years | $2,254.87 | $952,920.53 | $273.40 less per month than 30 years; $442,742.58 more interest |\n\nWalk away from this result if the payment is not your binding constraint. Compare a lower-priced home or a larger down payment before accepting the 50-year interest total."
      },
      {
        "heading": "50-Year vs 30-Year vs 15-Year",
        "body": "A longer repayment period lowers the scheduled monthly payment in our same-rate example and raises the interest paid over the full term. The table adds the 40-year result to the three cases above. Each row uses the same $400,000 principal and illustrative 6.5% fixed rate. The table is a comparison of terms under shared assumptions, not a set of lender offers.\n\nThe 15-year row asks whether the higher scheduled payment fits your budget. Its $3,484.43 monthly payment comes with $227,197.30 in total interest. The 30-year row brings the payment to $2,528.27 and total interest to $510,177.95.\n\nThe 40-year row shows $2,341.83 a month and $724,077.08 in total interest. For more on that term, read the [40-year mortgage guide](/guides/40-year-mortgage-explained/). The 50-year row brings the scheduled payment down to $2,254.87, with $952,920.53 in total interest. Compare the payment you need against the full interest figure. A smaller monthly bill does not erase the cost of making payments across more years.\n\nThe calculator also displays a 20-year term, so you can compare it with your selected base term using the amount and rate you enter. The published example here does not assign a payment or interest figure to 20 years. To focus on the two shorter terms, see the [15-year vs 30-year mortgage](/compare/15-year-vs-30-year-mortgage/) comparison.\n\n| Loan term | Monthly principal and interest | Total interest |\n|---|---|---|\n| 15 years | $3,484.43 | $227,197.30 |\n| 30 years | $2,528.27 | $510,177.95 |\n| 40 years | $2,341.83 | $724,077.08 |\n| 50 years | $2,254.87 | $952,920.53 |"
      },
      {
        "heading": "Availability and Qualified Mortgage Rules",
        "body": "A loan term over 30 years cannot be a general qualified mortgage under the term limit in [Regulation Z](https://www.consumerfinance.gov/rules-policy/regulations/1026/43/). The rule at 12 CFR 1026.43(e)(2)(ii) specifies a loan \"for which the loan term does not exceed 30 years.\" That answers the qualified-mortgage question for the 40- and 50-year terms in the calculator. It does not establish whether a lender offers either term.\n\nAvailability and pricing of longer terms depend on the lender. The calculator lets you see the payment effect of entering a term; it does not identify an available loan or quote its rate. If you have a rate for a term you are considering, enter that rate rather than treating 6.5% as a quote. Then compare the result with a separate calculation using the rate for the other term. Holding the rate equal is useful for studying term length, while using different offered rates changes both the payment and the interest comparison.\n\nKeep the rule and the arithmetic separate. The rule sets a qualified-mortgage term limit. The arithmetic estimates what level principal-and-interest payments would be under the inputs shown. A calculated 50-year payment is not evidence that you can obtain a 50-year mortgage. If the term is unavailable to you, use an available term in the calculator and compare a lower loan amount instead.\n\nThe calculator excludes taxes, insurance, mortgage insurance, and fees. Its monthly figure is therefore a principal-and-interest result, not a complete housing-cost figure. When deciding whether a payment fits, do not treat that result as the entire amount you would need to budget."
      },
      {
        "heading": "When a Longer Term Hurts",
        "body": "A longer term hurts the full-loan interest comparison when its smaller scheduled payment is not needed. In our $400,000, 6.5% example, moving from 30 to 50 years saves $273.40 a month on principal and interest. It adds $442,742.58 in total interest if you make the scheduled payments across the full term. The monthly saving and the interest increase describe the same change from different time frames.\n\nAsk what the $273.40 monthly difference would solve for you. If you need the lower scheduled payment to make the amount you plan to borrow workable, a longer term may be worth examining. If the 30-year payment fits, the 50-year result asks you to accept a much larger interest total for a payment reduction you do not need. Our comparison does not put a value on that extra monthly room in your budget; it shows the borrowing cost attached to it.\n\nA lower-priced home or a larger down payment changes the amount borrowed. Those are different ways to lower a payment without choosing the 50-year repayment period in this example. Put the smaller proposed loan amount into the calculator rather than assuming the $400,000 illustration applies to every purchase. Compare the resulting payment and total interest with the longer-term result at the original amount.\n\nExtra principal payments offer another comparison. Paying extra principal shortens a long loan, so the full-term interest figure would no longer describe the payment path you follow. Enter a planned extra payment in the linked mortgage extra payment calculator to examine that path. Do not use a full-term interest total as your expected outcome while also assuming you will pay extra principal; those are different assumptions."
      },
      {
        "heading": "What Would Change Our Answer",
        "body": "A different interest rate for a longer term would change the comparison because the example holds every term at 6.5%. Enter each rate you are considering in a separate calculation. A higher rate on the longer term would move its payment and total interest above the same-rate result. Do not carry the example's $273.40 monthly difference into a comparison with different rates.\n\nAn unavailable term would change the decision before its calculated payment matters. The tool can calculate 40- and 50-year schedules, but it cannot show whether a lender makes either term available to you. If a term is unavailable, compare the available terms and test a lower loan amount. A change to the qualified-mortgage term rule would also require a fresh reading of the linked [Regulation Z provision](https://www.consumerfinance.gov/rules-policy/regulations/1026/43/) before using the rule-based conclusion on this page.\n\nYour planned payments can change the interest result too. The table assumes level payments over the stated term. Extra principal shortens a long loan, so compare that plan with its own calculation rather than with the table's full-term interest total. If you intend to pay only the scheduled amount, the table is the matching illustration.\n\nOur recommendation follows those conditions: use a longer term only when its lower scheduled payment addresses the constraint you face, and compare a lower-priced home or larger down payment first. Change the amount, rate, or payment plan in the relevant calculator whenever your assumptions differ from the $400,000 illustration."
      },
      {
        "heading": "Our Takeaway",
        "body": "Our internal calculation puts the tradeoff at $273.40 less per month and $442,742.58 more in full-term interest for 50 years versus 30 years on a $400,000 loan at an illustrative 6.5%. If the 30-year payment fits your budget, the 50-year term's interest cost is difficult to justify from this comparison. If the payment is the binding constraint, compare a lower-priced home or larger down payment before relying on a longer term.\n\nThe answer changes if the rates differ, the longer term is unavailable, or you plan to pay extra principal. The figures also exclude costs beyond principal and interest. Enter the amount and rate you want to compare in the 50 year mortgage calculator.\n\nConditions: Fixed, level principal-and-interest payments on the same $400,000 loan at an illustrative 6.5% for every term. The interest totals assume scheduled payments for the full term.\n\nWhat would change this answer: Different rates by term, unavailable longer terms, extra principal payments, or a change to the qualified-mortgage term rule would require a new comparison."
      }
    ],
    "commonMistakes": [
      "The 50-year term is a poor fit for someone who can make the 30-year payment and wants to limit total interest under the same-rate assumptions. The example's 30-year payment is $2,528.27 a month, compared with $2,254.87 over 50 years. The shorter term has $510,177.95 in total interest rather than $952,920.53. If the 30-year payment is within the amount you can budget, start by comparing that term with the others.",
      "A 50-year calculation also cannot settle a purchase decision for someone who needs a complete monthly housing figure. Principal and interest are only the costs modeled here. Taxes, insurance, mortgage insurance, and fees are outside this comparison.",
      "Someone seeking a qualified mortgage should not use a term over 30 years as the answer to that requirement. Regulation Z's stated term limit rules out the 40- and 50-year terms for that classification. Choose a term within the stated limit for the comparison, while recognizing that the term limit alone does not determine every other characteristic of a loan.",
      "Do not choose a 50-year result solely because it is the smallest scheduled payment in the table. Decide whether the monthly difference solves a real budget constraint. If it does not, compare the 15- and 30-year figures and the interest totals attached to them."
    ],
    "commonMistakesHeading": "Who This Is Not For",
    "faqs": [
      {
        "question": "How much lower is the payment on a 50-year mortgage?",
        "answer": "On the same $400,000 loan at an illustrative 6.5%, our calculation puts the 50-year principal-and-interest payment at $2,254.87 a month. The 30-year payment is $2,528.27, so the 50-year payment is $273.40 lower, or 10.8%. Those figures assume the same fixed rate for both terms. Enter a different amount or rate in the calculator to see how the payment comparison changes. The result excludes taxes, insurance, mortgage insurance, and fees, so do not treat it as a complete monthly housing payment."
      },
      {
        "question": "How much more interest do I pay over 50 years?",
        "answer": "Our same-rate example produces $952,920.53 in total interest over 50 years and $510,177.95 over 30 years. That is $442,742.58 more interest, an 86.8% increase, on the $400,000 loan at an illustrative 6.5%. The comparison assumes scheduled principal-and-interest payments across each full term. A different rate or extra principal payments would change the totals. Use the calculator with the rate and amount you want to examine rather than applying the example's difference to another loan."
      },
      {
        "question": "Is a 50-year mortgage a qualified mortgage?",
        "answer": "A 50-year loan term cannot be a general qualified mortgage under the term limit in [Regulation Z](https://www.consumerfinance.gov/rules-policy/regulations/1026/43/). The provision at 12 CFR 1026.43(e)(2)(ii) requires a loan term that does not exceed 30 years. This rule-based answer does not tell you whether a 50-year loan is available from a lender. If qualified-mortgage status is a requirement for your comparison, use a term that does not exceed the stated limit and assess the loan separately."
      },
      {
        "question": "Can extra principal payments shorten a long loan?",
        "answer": "Yes. Extra principal payments shorten a long loan, so the full-term interest total shown for scheduled payments would no longer match that payment plan. The 50-year example assumes you make the level scheduled payments for the full term. To examine an extra-payment plan, use the [mortgage extra payment calculator](/mortgage/extra-payment-calculator/). Compare the resulting path with the scheduled-payment result using the same loan amount and rate."
      },
      {
        "question": "Should I choose 30 years instead of 50 years?",
        "answer": "Choose the 30-year result as your starting comparison if its scheduled payment fits the amount you can budget. In our $400,000 example at an illustrative 6.5%, 30 years costs $2,528.27 a month in principal and interest, compared with $2,254.87 over 50 years. The 30-year term has $442,742.58 less full-term interest under the same-rate assumptions. If the higher monthly payment does not fit, compare a lower loan amount before relying on the longer term."
      },
      {
        "question": "What interest rate should I enter?",
        "answer": "Enter the rate you want to examine for the loan term you are considering. The calculator starts with an illustrative 6.5% and applies one entered rate to every displayed term. That makes it useful for isolating the effect of term length, but it is not a lender quote. If the rates you are considering differ by term, run a separate calculation for each rate. The payment and interest differences from the shared-rate example will not necessarily carry over."
      },
      {
        "question": "Can I get a 50-year mortgage?",
        "answer": "This calculation cannot establish whether a 50-year mortgage is available to you. Availability and pricing of longer terms depend on the lender, and the calculator shows a payment schedule rather than a loan offer. A term over 30 years also cannot be a general qualified mortgage under the cited Regulation Z term limit. If a 50-year term is unavailable, compare the available terms in the calculator and try a lower loan amount to see how that changes the scheduled payment."
      }
    ],
    "sources": [
      {
        "label": "12 CFR 1026.43: Minimum standards for transactions secured by a dwelling (CFPB)",
        "url": "https://www.consumerfinance.gov/rules-policy/regulations/1026/43/"
      }
    ],
    "toolHeading": "Compare Mortgage Terms Side by Side",
    "toolSubheading": "Edit the loan amount and the illustrative rate to see payment and total interest from 15 to 50 years.",
    "islandId": "50-year-mortgage-calculator",
    "preset": {
      "amount": 400000,
      "ratePct": 6.5,
      "baseTerm": 30
    },
    "relatedSlugs": [
      "extra-payment-calculator",
      "amortization-schedule",
      "affordability-calculator"
    ]
  },

  {
    "calculator": "mortgage",
    "slug": "mortgage-calculator-by-state",
    "islandId": "mortgage-by-state",
    "published": "2026-12-13",
    "updated": "2026-12-13",
    "title": "Mortgage Calculator by State: Payment With Property Tax",
    "metaDescription": "Mortgage calculator by state with property tax and insurance for 19 states. Uses Tax Foundation 2024 average rates. Enter your own county rate.",
    "targetKeyword": "mortgage calculator by state",
    "estimatedVolume": 85000,
    "estimatedKD": 45,
    "h1": "Mortgage Calculator by State: Payment With Property Tax",
    "introText": "On a $400,000 home with 20% down at a 6.75% interest rate for 30 years, Texas's 1.40% average property tax adds $466.67 a month to a $2,075.51 principal and interest payment. That calculation brings your baseline payment to $2,667.18 each month once you include a $1,500 annual homeowners insurance placeholder. Our mortgage calculator by state lets you see how state tax rates change your housing costs before you buy.\n\nA standard mortgage calculator with taxes and insurance often leaves property taxes blank or relies on nationwide guesses. Because tax burdens depend on where you purchase, using a mortgage payment calculator by state gives you a practical look at how local levies shift your monthly housing outlay across 19 states.",
    "howItWorks": "A complete monthly mortgage payment includes principal, interest, real estate taxes, and homeowners insurance. Principal and interest pay down the loan balance and lender finance charges over time according to a fixed amortization schedule. Property taxes and hazard insurance are calculated annually and divided by 12 to establish a regular monthly escrow obligation.\n\nTo find your baseline payment, begin with standard mortgage amortization. On a $400,000 purchase with 20% down ($80,000), the starting loan balance is $320,000. At an entered interest rate of 6.75% across a 30-year term, your monthly principal and interest payment comes out to exactly $2,075.51.\n\nNext, calculate the monthly property tax adjustment using the state effective rate. For a home in Texas with an average effective tax rate of 1.40%, multiply the $400,000 purchase price by 0.0140 to get an annual tax liability of $5,600. Dividing $5,600 by 12 produces a monthly tax payment of $466.67.\n\nFinally, add monthly hazard insurance and any applicable association fees or mortgage insurance. Adding an annual hazard insurance placeholder of $1,500 ($125.00 monthly) to the $2,075.51 principal and interest payment and $466.67 tax obligation results in a total monthly payment of $2,667.18. If your down payment is less than 20%, most lenders add PMI, which you enter from your lender's estimate.",
    "sections": [
      {
        "heading": "Monthly Mortgage Payment by State: Principal, Interest and Property Tax",
        "body": "A complete monthly mortgage payment includes principal, interest, real estate taxes, and homeowners insurance. Principal and interest pay down the loan balance and lender finance charges over time according to a fixed amortization schedule. Property taxes and hazard insurance are calculated annually and divided by 12 to establish a regular monthly escrow obligation.\n\nTo find your baseline payment, begin with standard mortgage amortization. On a $400,000 purchase with 20% down ($80,000), the starting loan balance is $320,000. At an entered interest rate of 6.75% across a 30-year term, your monthly principal and interest payment comes out to exactly $2,075.51.\n\nNext, calculate the monthly property tax adjustment using the state effective rate. For a home in Texas with an average effective tax rate of 1.40%, multiply the $400,000 purchase price by 0.0140 to get an annual tax liability of $5,600. Dividing $5,600 by 12 produces a monthly tax payment of $466.67.\n\nFinally, add monthly hazard insurance and any applicable association fees or mortgage insurance. Adding an annual hazard insurance placeholder of $1,500 ($125.00 monthly) to the $2,075.51 principal and interest payment and $466.67 tax obligation results in a total monthly payment of $2,667.18. If your down payment is less than 20%, most lenders add PMI, which you enter from your lender's estimate."
      },
      {
        "heading": "Three Price Points Modeled",
        "body": "In our internal payment analysis, we modeled three purchase price tiers in Texas alongside all 19 tracked states. Assuming 20% down, 6.75%, 30 years and $1,500 a year insurance, the monthly property tax bill changes the total by up to $466.67. On a $400,000 home, the monthly property tax spans from $160.00 in Arizona up to $626.67 in New Jersey and Illinois. That represents an absolute monthly spread of $466.67, or $5,600 per year, for the exact same loan size and interest rate.\n\nYou can evaluate these multi-scenario baseline numbers directly in our structured tables below, or test custom loan amounts in our matched [PITI mortgage calculator](/mortgage/piti-calculator/) and [property tax calculator](/property-tax-calculator/).\n\n| Home Price | Principal and Interest | Property Tax at 1.40% | Insurance | Total per Month |\n| --- | --- | --- | --- | --- |\n| $300,000 | $1,556.64 | $350.00 | $125.00 | $2,031.64 |\n| $400,000 | $2,075.51 | $466.67 | $125.00 | $2,667.18 |\n| $500,000 | $2,594.39 | $583.33 | $125.00 | $3,302.73 |\n\nWhen to walk away (counterexample): Walk away if you are relying on the state average rate instead of your specific county tax assessment. In Texas, for example, if your local taxing jurisdiction levies an effective rate of 2.00% rather than the 1.40% state average, your monthly tax jumps from $466.67 to $666.67 on a $400,000 purchase. That single variance adds $200.00 per month, pushing your total monthly obligation from $2,667.18 to $2,867.18. Skip the statewide default whenever you have access to your county rate, when evaluating newly constructed homes, or when a property will be reassessed immediately after purchase."
      },
      {
        "heading": "Property Tax Per Month on a $400,000 Home by State",
        "body": "The table below ranks all 19 states by their effective property tax rate, showing the monthly tax obligation and total mortgage payment on a $400,000 home with 20% down ($320,000 loan) at 6.75% interest over 30 years with $1,500 annual hazard insurance.\n\n| State | Effective Rate | Property Tax per Month | Total per Month at Baseline |\n| --- | --- | --- | --- |\n| New Jersey | 1.88% | $626.67 | $2,827.18 |\n| Illinois | 1.88% | $626.67 | $2,827.18 |\n| Connecticut | 1.54% | $513.33 | $2,713.85 |\n| Texas | 1.40% | $466.67 | $2,667.18 |\n| Ohio | 1.36% | $453.33 | $2,653.85 |\n| Wisconsin | 1.32% | $440.00 | $2,640.51 |\n| New York | 1.30% | $433.33 | $2,633.85 |\n| Pennsylvania | 1.26% | $420.00 | $2,620.51 |\n| Massachusetts | 1.00% | $333.33 | $2,533.85 |\n| Minnesota | 1.00% | $333.33 | $2,533.85 |\n| Oregon | 0.81% | $270.00 | $2,470.51 |\n| Florida | 0.78% | $260.00 | $2,460.51 |\n| Indiana | 0.76% | $253.33 | $2,453.85 |\n| Kentucky | 0.74% | $246.67 | $2,447.18 |\n| California | 0.70% | $233.33 | $2,433.85 |\n| North Carolina | 0.66% | $220.00 | $2,420.51 |\n| Arkansas | 0.56% | $186.67 | $2,387.18 |\n| Colorado | 0.50% | $166.67 | $2,367.18 |\n| Arizona | 0.48% | $160.00 | $2,360.51 |"
      },
      {
        "heading": "What the State Average Leaves Out",
        "body": "Statewide average property tax rates are a starting point. When shopping for real estate, you must account for local variations and costs the state rate leaves out.\n\nAccording to the [Consumer Financial Protection Bureau (CFPB)](https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/), an escrow account is set up by your mortgage lender to pay property-related expenses like taxes and insurance. The money comes from a portion of your monthly mortgage payment. Many lenders require that you pay your taxes and insurance using escrow to make sure the bills get paid on time. Because property taxes and insurance premiums can change from year to year, your escrow payment and total monthly mortgage payment will change accordingly.\n\nIf your mortgage does not include an escrow account, you must budget to pay these large bills directly. Failing to pay property taxes can lead to fines, penalties, a tax lien on your property, or foreclosure. Borrowers may also request an escrow account voluntarily to simplify annual budgeting.\n\nTo understand how your all-in payment impacts your overall borrowing capacity, consult our [mortgage affordability calculator](/mortgage/affordability-calculator/) or reference our detailed [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/).\n\n- County and municipal millage rates: Property tax rates differ by county, city and school district within the same state.\n- Homeowners insurance policy pricing: The insurance figure is a $1,500 placeholder that you replace with your own quote.\n- Private mortgage insurance: Most lenders add PMI when a homebuyer puts less than 20% down, which increases the monthly payment.\n- Homeowners association (HOA) dues: HOA dues are reader-entered fees that are not part of property taxes.\n- Property tax reassessments: Skip the state default entirely when buying new construction or a home about to be reassessed."
      },
      {
        "heading": "Where the State Rates Come From",
        "body": "The property tax percentages used in the mortgage calculator by state come directly from the [Tax Foundation](https://taxfoundation.org/data/all/state/property-taxes-by-state-county/) study 'Property Taxes by State and County, 2026', which compiles Table 2 effective rates using [2024 American Community Survey (ACS)](https://www.census.gov/programs-surveys/acs) owner-occupied housing data. An effective property tax rate represents the total real property taxes paid divided by the total owner-occupied home value across the state.\n\nThis dataset provides a uniform metric for comparison, ranking state burdens from highest to lowest. Ranks run from 1st (New Jersey and Illinois, 1.88%) to 47th (Arizona, 0.48%) among the 50 states, and the 19-state table above lists each rate.\n\nThese same 19 verified state effective rates power our reference guide at [property tax by state guide](/guides/property-tax-by-state-mortgage-payment/). Only these 19 states are pre-programmed into the mortgage calculator by state; no other state has a preset rate."
      },
      {
        "heading": "Our Takeaway",
        "body": "A state's average effective tax rate serves as a useful starting default, but you should replace both the tax rate and insurance estimate with your actual quotes before finalizing your housing budget. Based on our internal payment modeling across 19 states, a home purchase of $400,000 can swing your monthly payment by $466.67 simply based on where you live.\n\nYour final monthly housing obligation will flip if your county assessment differs from the state benchmark, if you put down less than 20% and trigger PMI, or if your property is subject to monthly HOA fees. Use our mortgage calculator by state to test your loan terms, and then enter your county's actual rate to lock in your true monthly expense.\n\nWhat would change this answer: The recommendation shifts if a local county millage rate deviates from the state average, if a down payment below 20% adds private mortgage insurance, or if HOA fees apply."
      }
    ],
    "commonMistakes": [],
    "faqs": [
      {
        "question": "How do I calculate my monthly mortgage payment with property tax?",
        "answer": "Add your monthly principal and interest payment to one-twelfth of your annual property tax bill. For example, on a $400,000 Texas home with 20% down at 6.75% for 30 years, principal and interest is $2,075.51. Multiplying $400,000 by Texas's 1.40% tax rate yields $5,600 per year, or $466.67 per month, resulting in a combined $2,542.18 monthly payment before adding insurance."
      },
      {
        "question": "What is a mortgage calculator with taxes and insurance?",
        "answer": "A mortgage calculator with taxes and insurance computes your full PITI payment by adding principal, interest, real estate taxes, and homeowners hazard insurance into one monthly figure. It helps prospective buyers see their true out-of-pocket housing cost instead of looking solely at basic loan amortization."
      },
      {
        "question": "Is the state property tax rate in the calculator my tax bill?",
        "answer": "No, the state property tax rate is a statewide statistical average of total taxes paid divided by owner-occupied home values from the 2024 [American Community Survey](https://www.census.gov/programs-surveys/acs). Your local county, municipality, and school district set your actual millage rate, meaning your final property tax bill could be higher or lower than the state default."
      },
      {
        "question": "Does the payment include escrow?",
        "answer": "The tax and insurance lines are the parts a lender usually escrows. Your lender sets the actual escrow amount."
      },
      {
        "question": "What do I enter for homeowners insurance?",
        "answer": "Enter the specific annual premium quoted by your insurance provider divided by 12, or use our placeholder of $1,500 per year ($125 per month). Replace this placeholder with your own quote before relying on the total."
      },
      {
        "question": "Can I use a mortgage rate calculator to find today's rate?",
        "answer": "No, the mortgage calculator by state does not track, publish, or promise current mortgage rates in the market. It requires you to input an interest rate of your choice, so you should enter the rate quoted directly by your mortgage lender."
      }
    ],
    "sources": [
      {
        "label": "Tax Foundation: Property Taxes by State and County, 2026 (2024 American Community Survey)",
        "url": "https://taxfoundation.org/data/all/state/property-taxes-by-state-county/"
      },
      {
        "label": "U.S. Census Bureau: American Community Survey",
        "url": "https://www.census.gov/programs-surveys/acs"
      },
      {
        "label": "CFPB: What is an escrow or impound account?",
        "url": "https://www.consumerfinance.gov/ask-cfpb/what-is-an-escrow-or-impound-account-en-140/"
      }
    ],
    "toolHeading": "Calculate your mortgage payment with state property tax",
    "toolSubheading": "Pick a state to load its average property tax rate, then enter your price, down payment, rate, insurance, PMI and HOA.",
    "preset": {
      "stateSlug": "texas",
      "homePrice": 400000,
      "downPayment": 80000,
      "interestRatePct": 6.75,
      "loanTermYears": 30,
      "taxRatePct": 1.4,
      "insuranceAnnual": 1500,
      "pmiMonthly": 0,
      "hoaMonthly": 0
    },
    "relatedSlugs": [
      "piti-calculator",
      "affordability-calculator",
      "down-payment-calculator"
    ],
    "stateVariants": [
      "ohio",
      "texas",
      "florida",
      "colorado",
      "california",
      "arizona",
      "wisconsin",
      "oregon",
      "new-jersey",
      "pennsylvania",
      "new-york",
      "illinois",
      "north-carolina",
      "minnesota",
      "arkansas",
      "indiana",
      "kentucky",
      "massachusetts",
      "connecticut"
    ],
    "stateBrowseHeading": "Mortgage Calculators for Each State"
  },
];
