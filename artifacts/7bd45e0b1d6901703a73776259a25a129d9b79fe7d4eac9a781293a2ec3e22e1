import type { SpokeEntry } from "./types";

// Budget spokes. Powered by src/lib/budget.ts (50/30/20 + zero-based). CONTENT: guided research+write
// (CFPB / Warren "All Your Worth" / Ramsey EveryDollar as primary frameworks; engine ground-truth
// targets) + adversarial audit per page. See CONTENT.md. The 50/30/20 split is after-tax income.

export const BUDGET_SPOKES: SpokeEntry[] = [
  {
    calculator: "budget",
    slug: "50-30-20-budget-calculator",
    title: "50/30/20 Budget Calculator: Split Your Paycheck",
    metaDescription:
      "Free 50/30/20 budget calculator. Enter your take-home pay to split it into 50% needs, 30% wants, and 20% savings — with targets and over/under flags.",
    targetKeyword: "50 30 20 budget calculator",
    estimatedVolume: 4200,
    estimatedKD: 36,
    h1: "50/30/20 Budget Calculator",
    introText:
      "The 50/30/20 budget calculator divides your after-tax income into three buckets: 50% for needs, 30% for wants, and 20% for savings and debt payoff. Enter your monthly take-home pay and spending in the calculator above to see the target for each bucket and where you're over budget. With a monthly take-home income of $6,000, the rule allocates $3,000 to needs, $1,800 to wants, and $1,200 to savings.",
    howItWorks:
      "The 50/30/20 rule comes from Senator Elizabeth Warren and Amelia Warren Tyagi's book All Your Worth. It works off your after-tax income — the money that actually hits your account — and divides it three ways.\n\nNeeds (50%) are the costs you can't skip: housing, utilities, groceries, transportation, insurance, and minimum debt payments. Wants (30%) are lifestyle spending: dining out, streaming, hobbies, and travel. Savings (20%) covers your emergency fund, retirement and investing, and any extra debt payoff above the minimum. The most common mistake is putting all debt payments in the 20% bucket — only the extra above your minimums belongs there; the minimums are needs. If your needs run above 50%, which is common in high-cost cities, the rule still helps by showing exactly how much that squeezes your wants and savings.",
    commonMistakes: [
      "Budgeting off gross (pre-tax) income instead of take-home pay — the rule is built on after-tax dollars.",
      "Putting full debt payments in the 20% savings bucket. Only extra payoff above the minimum counts there; minimum payments are needs.",
      "Misclassifying wants as needs. A phone plan is a need; the premium unlimited tier is partly a want.",
      "Treating 50/30/20 as rigid. In expensive areas needs often exceed 50% — the fix is a smaller wants bucket, not abandoning the plan.",
      "Forgetting irregular costs like annual insurance or car repairs. Divide them by 12 and budget a monthly slice.",
    ],
    workedExample:
      "Take a household with $6,000 in monthly take-home pay. The 50/30/20 rule sets three targets: $3,000 for needs (housing, utilities, groceries, transportation, insurance, minimum debt payments), $1,800 for wants (dining, subscriptions, shopping, travel), and $1,200 for savings and debt payoff (emergency fund, retirement, extra payments). If their actual needs come to $3,400, they're $400 over the needs target — a signal to trim a fixed cost or accept a smaller wants budget to keep the 20% savings intact.",
    faqs: [
      { question: "How does the 50/30/20 rule work?", answer: "The 50/30/20 rule divides your after-tax income into 50% needs, 30% wants, and 20% savings and debt payoff. You enter your take-home pay, and the calculator above multiplies it by each percentage to give you a dollar target for every bucket." },
      { question: "Is the 50/30/20 rule realistic?", answer: "It's a starting point, not a law. In low-cost areas many people save more than 20%; in expensive cities, needs often exceed 50%, leaving less for wants. The value is in seeing the trade-offs clearly so you can adjust on purpose rather than by accident." },
      { question: "What counts as a need versus a want?", answer: "Needs are essentials you can't avoid: housing, utilities, groceries, transportation, insurance, and minimum debt payments. Wants are choices that improve life but aren't required: dining out, streaming services, hobbies, and vacations. When unsure, ask whether skipping it would cause real harm." },
      { question: "Does the 20% include my 401(k)?", answer: "Yes. Retirement contributions — including payroll-deducted 401(k) savings — count in the 20% savings bucket, alongside your emergency fund and any extra debt payoff. If you save through payroll, add that amount back to your take-home income first." },
      { question: "What if my needs are more than 50%?", answer: "That's common with high rent or a car payment. The rule still works as a diagnostic: a 60% needs share means wants and savings must absorb the difference. Use it to spot the biggest fixed cost to attack, or switch to the zero-based mode for tighter control." },
    ],
    sources: [
      { label: "Consumer Financial Protection Bureau — Making a budget", url: "https://www.consumerfinance.gov/consumer-tools/educator-tools/youth-financial-education/teach/activities/creating-budget/" },
      { label: "Warren & Tyagi — All Your Worth: The Ultimate Lifetime Money Plan", url: "https://www.elizabethwarren.com/" },
    ],
    toolHeading: "Calculate your 50/30/20 budget",
    toolSubheading: "Enter your take-home pay and spending to see your needs, wants, and savings targets.",
    preset: {
      monthlyIncome: 6000,
      mode: "50-30-20",
      amounts: { housing: 1800, utilities: 250, groceries: 600, transportation: 350, insurance: 200, minimumDebt: 200, dining: 350, entertainment: 150, shopping: 250, funMisc: 200, emergencyFund: 300, retirement: 800, extraDebt: 350 },
    },
    relatedSlugs: ["monthly-budget-calculator", "zero-based-budget-calculator", "household-budget-calculator"],
  },

  {
    calculator: "budget",
    slug: "monthly-budget-calculator",
    title: "Monthly Budget Calculator: Plan Every Dollar",
    metaDescription:
      "Free monthly budget calculator. Enter your income and expenses to see what's left, your savings rate, and how spending compares to the 50/30/20 rule.",
    targetKeyword: "monthly budget calculator",
    estimatedVolume: 2800,
    estimatedKD: 28,
    h1: "Monthly Budget Calculator",
    introText:
      "A monthly budget calculator shows how much money you have left after expenses and whether your spending aligns with proven targets. Enter your take-home pay and monthly costs in the calculator above to see your surplus or shortfall, your savings rate, and how each category compares with the 50/30/20 rule. With a monthly income of $4,500, the rule allocates $2,250 to needs, $1,350 to wants, and $900 to savings.",
    howItWorks:
      "A monthly budget compares one month of take-home income to one month of planned spending. The calculator adds up your needs, wants, and savings, subtracts the total from your income, and shows the leftover — money you can still assign to a goal.\n\nIt also computes your savings rate: the share of take-home pay going to your emergency fund, retirement, and extra debt payoff. A higher savings rate is the single strongest predictor of long-term financial progress. To make the targets meaningful, the tool benchmarks your buckets against the 50/30/20 rule (50% needs, 30% wants, 20% savings), so an over-budget category stands out immediately. That over/under number is the same actual-minus-budget calculation businesses call [budget variance](/guides/budget-variance-calculation-explained/), just applied to your own spending. Build the surplus, then put it to work — see how to [grow it through investing](/investing/) or [track your net worth](/net-worth/) over time. If your income swings month to month or you earn across borders, [getzen.cash's digital-nomad money guides](https://getzen.cash/rankings/) cover budgeting and banking for remote and location-independent work. Prefer a file? Download our free [budget template](/templates/budget-spreadsheet-template/).",
    commonMistakes: [
      "Leaving out irregular bills. Annual or quarterly costs — insurance, car registration, holidays — should be divided by 12 and budgeted monthly.",
      "Budgeting from gross pay. Use take-home income so the plan matches what actually arrives.",
      "Forgetting buffer for variable costs like groceries and gas, which swing month to month.",
      "Setting it once and never revisiting. Incomes and bills change; a budget is a monthly check-in, not a one-time setup.",
      "Counting a bonus or side income you don't reliably receive. Budget the income you can count on.",
    ],
    workedExample:
      "Suppose you bring home $4,500 a month. Your needs — rent, utilities, groceries, transportation, insurance, and minimum debt payments — add up to $2,250, exactly the 50% target. Your wants total $900, and you direct $900 to savings and extra debt payoff. That's $4,050 planned, leaving $450 unassigned. Against the 50/30/20 benchmark ($2,250 / $1,350 / $900), your needs land right on target and your wants run well under, so the smartest move is to send that $450 to savings — lifting your savings rate from 20% to 30%.",
    faqs: [
      { question: "What is a monthly budget calculator?", answer: "A monthly budget calculator totals one month of income and expenses to show your surplus or shortfall and your savings rate. The calculator above also compares your spending to the 50/30/20 rule so you can see which categories are over or under target." },
      { question: "How do I make a monthly budget?", answer: "Start with your take-home pay, list every monthly expense (dividing annual bills by 12), group them into needs, wants, and savings, then subtract the total from income. If money is left over, assign it to savings or debt. The calculator above does the math as you type. If you are weighing a bank-linked AI tool instead, read our guide to [connecting accounts to Gemini](/guides/google-wallet-gemini-bank-connection/) first." },
      { question: "What is a good savings rate?", answer: "Aim for at least 20% of take-home pay across your emergency fund, retirement, and extra debt payoff — the savings target in the 50/30/20 rule. Saving more accelerates every financial goal, so treat 20% as a floor rather than a ceiling when your budget allows." },
      { question: "How is a monthly budget different from the 50/30/20 rule?", answer: "The 50/30/20 rule is one method for setting category targets; a monthly budget is the broader practice of matching income to expenses each month. This calculator combines both — it tracks your actual monthly plan and benchmarks it against the 50/30/20 targets." },
      { question: "How often should I update my budget?", answer: "Review it monthly. Checking in once a month catches changes in income, bills, and spending habits without becoming a chore, and keeps your savings rate trending in the right direction." },
      { question: "How do I enter an hourly wage or annual salary into this calculator?", answer: "Convert it to monthly take-home pay first. For an hourly wage, multiply your hourly rate by your average weekly hours, then by 4.33 (the average weeks per month), then subtract taxes and any payroll deductions to get take-home pay. For an annual salary, divide your after-tax annual income by 12. The calculator needs that single monthly take-home number, not the hourly rate or the annual figure directly." },
      { question: "How much of my budget should go toward retirement?", answer: "Retirement contributions count in the 20% savings bucket alongside your emergency fund and any extra debt payoff. If you contribute through payroll deduction, add that amount back into your take-home pay first, then include it as part of your savings line here so the 50/30/20 comparison reflects your full savings effort. See our [retirement savings calculator](/retirement/retirement-savings-calculator/) to check whether that contribution rate is on track for your retirement age." },
    ],
    sources: [
      { label: "Consumer Financial Protection Bureau — Making a budget", url: "https://www.consumerfinance.gov/consumer-tools/educator-tools/youth-financial-education/teach/activities/creating-budget/" },
      { label: "U.S. Bureau of Labor Statistics — Consumer Expenditure Surveys", url: "https://www.bls.gov/cex/" },
    ],
    toolHeading: "Build your monthly budget",
    toolSubheading: "Enter income and expenses to see what's left and your savings rate.",
    preset: {
      monthlyIncome: 4500,
      mode: "50-30-20",
      amounts: { housing: 1300, utilities: 180, groceries: 400, transportation: 200, insurance: 120, minimumDebt: 50, dining: 350, entertainment: 150, shopping: 250, funMisc: 150, emergencyFund: 200, retirement: 500, extraDebt: 200 },
    },
    relatedSlugs: ["student-budget-calculator", "50-30-20-budget-calculator", "zero-based-budget-calculator"],
  },

  {
    calculator: "budget",
    slug: "zero-based-budget-calculator",
    title: "Zero-Based Budget Calculator: Every Dollar a Job",
    metaDescription:
      "Free zero-based budget calculator. Assign every dollar of income until income minus expenses equals zero — the method behind EveryDollar.",
    targetKeyword: "zero based budget calculator",
    estimatedVolume: 1300,
    estimatedKD: 42,
    h1: "Zero-Based Budget Calculator",
    introText:
      "A zero-based budget calculator gives every dollar of income a job until your income minus expenses equals zero. Switch the calculator above to zero-based mode, enter your take-home pay, and divide it among needs, wants, savings, and debt until no money is left unassigned. Reaching $0 doesn't mean you've spent everything, money put toward savings or debt payoff also counts as a job done.",
    howItWorks:
      "Zero-based budgeting, the method behind Dave Ramsey's EveryDollar app, starts every month from zero and gives each dollar a purpose before the month begins. The formula is simple: income minus all allocations equals zero.\n\nYou begin with your monthly take-home income, then assign amounts to each category — housing, food, utilities, transportation, savings, debt payoff, and so on — until the leftover hits exactly zero. If you have money still unassigned, the budget isn't finished: send it to an emergency fund, retirement, or extra debt payoff. If you've assigned more than you earn, you have to cut somewhere. The discipline is what makes it powerful: no dollar drifts away unaccounted for. It pairs naturally with Ramsey's approach of funding the Four Walls first — food, utilities, shelter, and transportation — before anything else. Once your plan balances, direct the savings toward [investing](/investing/) or [retirement](/retirement/).",
    commonMistakes: [
      "Thinking zero-based means spending every dollar. Savings and debt payoff are jobs too — the goal is zero unassigned, not zero saved.",
      "Forgetting irregular expenses. Break annual costs into monthly slices so they don't blow up the budget when they hit.",
      "Not budgeting a category for fun. A plan with no wants is hard to stick to; give yourself a realistic line.",
      "Starting from last month's leftovers instead of from zero. Each month begins fresh with the income you expect.",
      "Leaving a buffer category out. A small miscellaneous line absorbs the surprises that every month brings.",
    ],
    workedExample:
      "Imagine $4,000 in monthly take-home pay. You assign $2,320 to needs (housing, utilities, groceries, transportation, insurance, minimum debt payments), $560 to wants (dining, entertainment, shopping, fun), and $1,120 to savings and debt payoff (emergency fund, retirement, extra payments). That's $2,320 + $560 + $1,120 = $4,000 — exactly your income, leaving $0 unassigned. Every dollar has a job, which is the definition of a balanced zero-based budget.",
    faqs: [
      { question: "What is zero-based budgeting?", answer: "Zero-based budgeting assigns every dollar of monthly income a specific job — spending, saving, or debt payoff — until income minus expenses equals zero. It's the method behind the EveryDollar app and is designed so no money is left unaccounted for." },
      { question: "Does a zero-based budget mean spending all my money?", answer: "No. Reaching zero means every dollar is assigned, not spent. Dollars sent to your emergency fund, retirement, or extra debt payoff count as jobs. A balanced zero-based budget can still save 20% or more of your income." },
      { question: "How is zero-based budgeting different from 50/30/20?", answer: "The 50/30/20 rule sets broad percentage targets (50% needs, 30% wants, 20% savings). Zero-based budgeting is more granular — you assign every dollar to a specific category until the leftover is zero. Use the toggle in the calculator above to compare both on your own numbers." },
      { question: "What if I assign more than I earn?", answer: "Then your budget is over by that amount, and you'll see a negative leftover. Trim a category — usually a want or a flexible need — until the plan balances to zero. You can't finalize a zero-based budget while it's in the red." },
      { question: "What are the Four Walls in budgeting?", answer: "The Four Walls, a Dave Ramsey concept, are the essentials to fund first in a tight month: food, utilities, shelter, and transportation. In a zero-based budget you assign dollars to these before discretionary categories like dining out or subscriptions." },
    ],
    sources: [
      { label: "Consumer Financial Protection Bureau — Making a budget", url: "https://www.consumerfinance.gov/consumer-tools/educator-tools/youth-financial-education/teach/activities/creating-budget/" },
      { label: "Ramsey Solutions — How to make a zero-based budget", url: "https://www.ramseysolutions.com/budgeting/how-to-make-a-zero-based-budget" },
    ],
    toolHeading: "Build a zero-based budget",
    toolSubheading: "Assign every dollar until your leftover reaches $0.",
    preset: {
      monthlyIncome: 4000,
      mode: "zero-based",
      amounts: { housing: 1200, utilities: 180, groceries: 420, transportation: 250, insurance: 150, minimumDebt: 120, dining: 220, entertainment: 100, shopping: 150, funMisc: 90, emergencyFund: 200, retirement: 520, extraDebt: 400 },
    },
    relatedSlugs: ["student-budget-calculator", "50-30-20-budget-calculator", "monthly-budget-calculator"],
  },

  {
    published: "2026-06-25",
    updated: "2026-11-04",
    calculator: "budget",
    slug: "household-budget-calculator",
    title: "Household Budget Calculator: Plan Family Spending",
    metaDescription:
      "Free household budget calculator. Combine your family's income and expenses to see needs, wants, and savings targets using the 50/30/20 rule.",
    targetKeyword: "household budget calculator",
    estimatedVolume: 1900,
    estimatedKD: 34,
    h1: "Household Budget Calculator",
    introText:
      "A household budget calculator adds up your family's total take-home income and expenses, showing where your money goes and how much you can save. Enter your household's monthly net pay and shared costs into the calculator above to see targets for needs, wants, and savings based on the 50/30/20 rule. With a combined take-home income of $7,500, that means $3,750 for needs, $2,250 for wants, and $1,500 for savings.",
    howItWorks:
      "A household budget works like an individual one, scaled to everyone under the roof. You can [estimate SNAP food benefits](/budget/snap-benefits-calculator/) separately from cash income because SNAP can pay only for eligible food. Add up all reliable take-home income — both partners' paychecks plus any steady side income — then list shared and personal expenses across needs, wants, and savings.\n\nThe calculator applies the 50/30/20 rule to your combined income: 50% for needs like housing, utilities, groceries, transportation, insurance, and minimum debt payments; 30% for wants; and 20% for savings and debt payoff. For families, the savings bucket often carries extra weight — an emergency fund sized to household expenses, retirement for two, and goals like a 529 college account. Because households have more moving parts, the most useful habit is a monthly review where both partners see the same numbers, comparing each bucket's actual spending against its target the same way our [budget variance guide](/guides/budget-variance-calculation-explained/) explains for a business budget. Once you know your savings target, plan the bigger picture: [check your net worth](/net-worth/) and [stay on track for retirement](/retirement/).",
    commonMistakes: [
      "Counting income you don't reliably receive. Budget steady take-home pay; treat bonuses and variable side income as extra.",
      "Tracking only one partner's spending. A household budget needs every account and card in the picture.",
      "Underbudgeting kid-related costs — childcare, activities, and growing grocery bills add up fast. If food costs are hard to cover, [compare SNAP and WIC](/compare/snap-vs-wic/) for the assistance each program offers.",
      "Skipping a shared emergency fund. Size it to household monthly expenses, not a single income.",
      "Not giving each partner a personal-spending line. A little autonomy makes the shared budget easier to keep.",
    ],
    workedExample:
      "Consider a two-income household bringing home $7,500 a month. The 50/30/20 rule sets targets of $3,750 for needs, $2,250 for wants, and $1,500 for savings. This family's actual needs — mortgage, utilities, groceries, two commutes, insurance, and minimum debts — come to $4,350, about $600 over the needs target and 58% of income. Their wants run light at $1,300, and they put $1,800 toward savings, a 24% savings rate. Because the wants bucket has room, the household still saves above 20% and ends the month with $50 left to assign — a healthy plan even though needs run high, which is typical for families in higher-cost areas.",
    faqs: [
      { question: "What is a household budget calculator?", answer: "A household budget calculator combines all of a family's take-home income and expenses to show needs, wants, and savings targets. The calculator above applies the 50/30/20 rule to your combined income and flags any category running over its target." },
      { question: "How do you budget for a household with two incomes?", answer: "Add both partners' reliable take-home pay into one total, list all shared and personal expenses, and apply the same needs/wants/savings split. Treating income as one pool — while keeping a personal-spending line for each partner — keeps the plan fair and easy to follow." },
      { question: "What percentage of household income should go to housing?", answer: "Housing is the largest need for most families. A common guideline keeps total housing costs at or below about 28% of income, and within the 50/30/20 rule it should fit inside the 50% needs bucket alongside utilities, food, transportation, and insurance." },
      { question: "How much should a family save each month?", answer: "Target at least 20% of combined take-home pay across your emergency fund, retirement, and other goals — the savings share of the 50/30/20 rule. Families with childcare or high housing costs may start lower and raise the rate as those costs ease." },
      { question: "How do we stick to a household budget?", answer: "Hold a short monthly money meeting where both partners review the same numbers, give each person a personal-spending allowance, and automate savings transfers so the 20% leaves before it can be spent. Shared visibility is what makes a household budget last." },
    ],
    sources: [
      { label: "Consumer Financial Protection Bureau — Making a budget", url: "https://www.consumerfinance.gov/consumer-tools/educator-tools/youth-financial-education/teach/activities/creating-budget/" },
      { label: "U.S. Bureau of Labor Statistics — Consumer Expenditure Surveys", url: "https://www.bls.gov/cex/" },
    ],
    toolHeading: "Build your household budget",
    toolSubheading: "Combine your family's income and expenses to see your targets.",
    preset: {
      monthlyIncome: 7500,
      mode: "50-30-20",
      amounts: { housing: 2200, utilities: 320, groceries: 850, transportation: 450, insurance: 280, minimumDebt: 250, dining: 450, entertainment: 200, shopping: 350, funMisc: 300, emergencyFund: 400, retirement: 1000, extraDebt: 400 },
    },
    relatedSlugs: ["monthly-budget-calculator", "50-30-20-budget-calculator", "zero-based-budget-calculator"],
  },

  {
    calculator: "budget",
    slug: "student-budget-calculator",
    title: "Student Budget Calculator: Budget on a Student Income",
    metaDescription:
      "Free student budget calculator. Enter your part-time job income and college costs to see if your plan balances, built for irregular student income.",
    targetKeyword: "budget calculator for students",
    h1: "Student Budget Calculator",
    introText:
      "A student budget calculator turns your part-time paycheck and semester costs into a single plan you can review each month. Switch the calculator above to zero-based mode, enter your monthly take-home pay from work, and add your rent, food, and other costs to see whether your plan balances or comes up short. Most students find that fixed costs take up a much larger share of their income than the standard 50/30/20 split assumes. That's normal on a part-time wage. The tool's job is to show you the actual gap, not help you hit a textbook ratio.",
    howItWorks:
      "The calculator above uses the same zero-based engine as our other budget tools, just with student-sized numbers. You enter your monthly take-home income (usually a part-time job, work-study, or a steady allowance), then fill in what you actually spend across housing, food, transportation, and the rest. The tool adds it up and shows your leftover: positive means you have room to save, negative means the plan is short and something has to give.\n\nOne rule matters more for students than anyone else: only count income you can rely on every single month. A financial aid refund check is real money, but it typically lands once a semester, not monthly. Treat it as a lump sum you divide across the term, not as this month's income. Mixing a one-time refund into a monthly budget is the single most common way a student's budget looks fine on paper, then falls apart mid-semester once the check is long spent.",
    commonMistakes: [
      "Counting a semester's financial aid refund as monthly income. Divide it by the number of months it needs to cover, and budget that smaller number instead.",
      "Leaving out irregular costs like textbooks, a parking permit, or a lab fee. These usually land at the start of the semester, so set aside a monthly slice ahead of time.",
      "Underestimating food costs when a meal plan doesn't cover every day. Off-plan groceries and dining out add up fast on a student income.",
      "Skipping any emergency fund because the amount feels too small to matter. Even $20 to $30 a month builds a real cushion before the next unplanned expense.",
      "Using a credit card to cover a shortfall instead of trimming a want first. A revolving balance at typical student card rates can cost far more than the gap it covered.",
    ],
    workedExample:
      "Take a student living off-campus with roommates, working part-time for $1,200 a month in take-home pay. Needs run $990 (rent $600, utilities $60, groceries $250, transportation $80): 82.5% of income, well above the standard 50% target, which is typical once rent enters the picture on a part-time wage. Wants total $250 (dining, entertainment, shopping, misc.), and the plan sets aside just $30 for an emergency fund with nothing left for investing. That's $1,270 in total spending against $1,200 income, a $70 monthly shortfall. The fix isn't panic. It means trimming $70 from the wants bucket, picking up a few extra work hours, or moving to a cheaper meal plan, then re-running the numbers above until the leftover reaches zero or better.",
    faqs: [
      { question: "Is there a budget calculator for students?", answer: "Yes. The calculator above is built for a student income. Switch it to zero-based mode, enter your part-time job or work-study take-home pay, and list your actual college-living costs to see whether your plan balances." },
      { question: "Should I count my financial aid refund as monthly income?", answer: "No, not directly. A refund check usually arrives once a semester, so treat it as a lump sum and divide it across the months it needs to cover. Budgeting the full refund amount as if it repeats every month is the most common way a student budget runs out mid-semester." },
      { question: "What if my student budget doesn't balance?", answer: "A shortfall is common on a part-time income once rent and food are in the picture. Our worked example above runs $70 short before any changes. Trim a want first, look for a cheaper housing or meal-plan option, or add part-time work hours, then re-run the calculator until the leftover reaches zero or better." },
      { question: "How much should a student save each month?", answer: "Even a small, consistent amount, $20 to $30 a month, builds a real emergency fund over a school year and matters more than the exact dollar figure. Save what's left after covering needs and a modest wants budget, and raise the amount once income grows." },
      { question: "Should I use a credit card to cover a budget gap?", answer: "Treat that as a last resort, not a plan. Covering a shortfall with a revolving credit card balance adds interest on top of the original gap, so it's cheaper to trim spending or pick up extra hours first. See our [debt snowball vs. avalanche comparison](/compare/debt-snowball-vs-avalanche/) if a balance has already built up." },
    ],
    sources: [
      { label: "Consumer Financial Protection Bureau: Making a budget", url: "https://www.consumerfinance.gov/consumer-tools/educator-tools/youth-financial-education/teach/activities/creating-budget/" },
      { label: "U.S. Bureau of Labor Statistics: Consumer Expenditure Surveys", url: "https://www.bls.gov/cex/" },
    ],
    toolHeading: "Build your student budget",
    toolSubheading: "Enter your part-time income and college living costs to see if your plan balances.",
    preset: {
      monthlyIncome: 1200,
      mode: "zero-based",
      amounts: { housing: 600, utilities: 60, groceries: 250, transportation: 80, insurance: 0, minimumDebt: 0, dining: 120, entertainment: 40, shopping: 60, funMisc: 30, emergencyFund: 30, retirement: 0, extraDebt: 0 },
    },
    relatedSlugs: ["monthly-budget-calculator", "zero-based-budget-calculator", "50-30-20-budget-calculator"],
  },

  {
    "calculator": "budget",
    "slug": "fuel-cost-calculator",
    "islandId": "fuel-cost-calculator",
    "published": "2026-12-13",
    "updated": "2026-12-13",
    "title": "Fuel Cost Calculator: Monthly and Yearly Gas Expense",
    "metaDescription": "Fuel cost calculator (also called a petrol expense calculator): enter miles, mpg and price per gallon to see cost per trip, month and year.",
    "targetKeyword": "fuel cost calculator",
    "estimatedVolume": 22200,
    "estimatedKD": 58,
    "h1": "Fuel Cost Calculator: Monthly and Yearly Gas Expense",
    "introText": "To calculate your monthly fuel expense, divide your monthly miles by your vehicle's miles per gallon (MPG) and multiply by the price per gallon: at 660 miles a month with 28 MPG and gas at $3.50 a gallon, your monthly fuel expense comes to exactly $82.50. Whether you search for a fuel cost calculator or an international petrol expense calculator, the underlying arithmetic remains identical across gallons, liters, and local currencies.\n\nUnderstanding this figure helps you plan variable transportation spending before prices shift at the pump. We modeled three realistic commute distances and sensitivity tables so you can see how changes in distance, fuel efficiency, and regional prices shift your annual transportation budget.",
    "howItWorks": "Your monthly fuel expense depends on three factors: total distance driven, fuel efficiency, and the retail fuel price. The foundational formula calculates total gallons consumed and multiplies that quantity by your cost per gallon.\n\nGallons consumed equals total miles divided by miles per gallon. Total cost equals gallons consumed multiplied by the price per gallon. For monthly budgeting, monthly cost equals (monthly miles / MPG) multiplied by price per gallon. Annual cost is simply the monthly cost multiplied by 12, while your cost per mile equals the price per gallon divided by your MPG.\n\nConsider a worked commute example with labeled baseline inputs: 30 miles per round trip, 22 commuting trips per month, an average fuel efficiency of 28 MPG, and regular gasoline priced at $3.50 per gallon. Multiplying 30 miles by 22 trips yields 660 miles per month. Dividing 660 miles by 28 MPG results in 23.57 gallons of fuel consumed each month. Multiplying 23.57 gallons by $3.50 gives a monthly cost of $82.50, which equals an annual fuel expense of $990.00. Broken down further, each individual trip costs $3.75 for 1.07 gallons, resulting in an operating cost of 12 cents per mile. If your vehicle has a 13-gallon fuel tank, this volume requires approximately 1.81 fill-ups per month.",
    "sections": [
      {
        "heading": "Monthly Fuel Cost Formula and Worked Example",
        "body": "Your monthly fuel expense depends on three factors: total distance driven, fuel efficiency, and the retail fuel price. The foundational formula calculates total gallons consumed and multiplies that quantity by your cost per gallon.\n\nGallons consumed equals total miles divided by miles per gallon. Total cost equals gallons consumed multiplied by the price per gallon. For monthly budgeting, monthly cost equals (monthly miles / MPG) multiplied by price per gallon. Annual cost is simply the monthly cost multiplied by 12, while your cost per mile equals the price per gallon divided by your MPG.\n\nConsider a worked commute example with labeled baseline inputs: 30 miles per round trip, 22 commuting trips per month, an average fuel efficiency of 28 MPG, and regular gasoline priced at $3.50 per gallon. Multiplying 30 miles by 22 trips yields 660 miles per month. Dividing 660 miles by 28 MPG results in 23.57 gallons of fuel consumed each month. Multiplying 23.57 gallons by $3.50 gives a monthly cost of $82.50, which equals an annual fuel expense of $990.00. Broken down further, each individual trip costs $3.75 for 1.07 gallons, resulting in an operating cost of 12 cents per mile. If your vehicle has a 13-gallon fuel tank, this volume requires approximately 1.81 fill-ups per month."
      },
      {
        "heading": "Three Commutes Compared",
        "body": "In our internal cost analysis, we modeled three commutes (10, 30, and 80 miles round trip, 22 trips a month, 28 MPG, and $3.50 a gallon) with the same formula the calculator uses. Assuming those inputs, the month costs $27.50, $82.50, and $220.00. The formula and the example numbers are on the page, so you can rerun them with your own. You can test your personal spending alongside our broader [Budget calculators](/budget/) or track overall household cash flow inside our [Monthly Budget Calculator](/budget/monthly-budget-calculator/).\n\n| Commute | Miles per month | Gallons | Cost per month | Cost per year |\n| --- | --- | --- | --- | --- |\n| Short commute (10 miles round trip) | 220 | 7.86 | $27.50 | $330.00 |\n| Average commute (30 miles round trip) | 660 | 23.57 | $82.50 | $990.00 |\n| Long commute (80 miles round trip) | 1,760 | 62.86 | $220.00 | $2,640.00 |\n\nA short 10-mile daily commute totals 220 miles per month, requiring 7.86 gallons of gas for a monthly expense of $27.50 and an annual total of $330.00, or $1.25 per trip. The average 30-mile commute covers 660 miles, burning 23.57 gallons for $82.50 monthly and $990.00 annually at $3.75 per trip. A long 80-mile round trip totals 1,760 miles each month and burns 62.86 gallons, pushing monthly expense to $220.00 and annual spending to $2,640.00 at $10.00 per trip. Because cost per mile remains fixed at 12 cents under identical vehicle efficiency and gas prices, distance scales your total cash outlay directly.\n\nWhen to walk away (counterexample): Walk away if you drive an electric vehicle or want to price the electric portion of a plug-in hybrid commute. For an electric car or plug-in hybrid operating on battery power, miles run on electricity rather than gasoline, meaning miles divided by MPG will overstate your fuel cost because those miles use no gasoline. Skip this tool for those battery miles. Furthermore, the calculation flips if your real mpg or local fuel price differs from the numbers entered, as a lower mpg or higher price raises the monthly expense."
      },
      {
        "heading": "What Raises Your Real Fuel Bill",
        "body": "Your actual monthly fuel spending varies based on your vehicle's real fuel efficiency and local fuel prices. In our modeled sensitivity analysis on the 80-mile commute (1,760 monthly miles), lowering vehicle efficiency from 28 MPG to 20 MPG increases monthly fuel use to 88.0 gallons, driving costs to $308.00 per month ($3,696.00 annually) at 17 cents per mile, which adds $88.00 each month. Conversely, improving efficiency to 40 MPG cuts consumption to 44.0 gallons, lowering spending to $154.00 per month ($1,848.00 annually) at 9 cents per mile.\n\nPrice sensitivity also shifts total expenses across long distances. Keeping efficiency at 28 MPG on an 80-mile commute, a drop in gas price to $3.00 per gallon lowers monthly cost to $188.57 ($2,262.86 annually) at 11 cents per mile. If the price rises to $4.50 per gallon, monthly cost jumps to $282.86 ($3,394.29 annually) at 16 cents per mile. A $1.00 swing in fuel price near $3.50 moves your monthly fuel expense by approximately $62.86 on an 80-mile daily routine. If you drive for work or business travel, you can evaluate your fuel costs against standard reimbursement rates using our [mileage reimbursement calculator](/mileage-reimbursement-calculator/).\n\nGeographic location plays an equally prominent role in retail fuel expense. According to the [U.S. Energy Information Administration weekly Gasoline and Diesel Fuel Update](https://www.eia.gov/petroleum/gasdiesel/) (release date December 8, 2026, with the next release scheduled for December 15, 2026), the national regular gasoline price averaged $3.464 per gallon on December 7, 2026. However, regional averages showed substantial spreads on that date: the Gulf Coast averaged $3.003 per gallon, the Midwest averaged $3.166, the Rocky Mountain region averaged $3.260, the Central Atlantic averaged $3.704, and the West Coast averaged $4.614. These figures are reference points only, so use the actual price from your local gas station receipt rather than national benchmarks.\n\nTo calculate your vehicle's actual MPG using simple arithmetic without specialized equipment, follow a basic fill-up routine:"
      },
      {
        "heading": "How Fuel Cost Fits in a Budget",
        "body": "Fuel represents a flexible, variable expense within a household spending plan because pump prices and discretionary driving change from week to week. You can structure these variable transportation expenses alongside your essential bills by learning [how to make a budget](/guides/how-to-make-a-budget/).\n\nTo establish a realistic monthly allocation, take your annual fuel estimate from our calculation and divide it by 12. Real-world fuel economy moves with vehicle speed, total passenger and cargo load, ambient weather conditions, and tire pressure. Checking your trip computer or conducting manual fill-up arithmetic provides the exact consumption figures needed to prevent budget deficits."
      },
      {
        "heading": "Our Takeaway",
        "body": "Based on our internal cost modeling, your monthly fuel expense is strictly determined by dividing total monthly miles by your vehicle's actual miles per gallon and multiplying by your local fuel price. On longer commutes, total mileage and vehicle efficiency exert a substantially larger financial impact on your annual cash flow than short-term retail price fluctuations.\n\nThis recommendation and formula apply specifically to gasoline vehicles. Our model flips if you commute in an electric vehicle or cover daily miles via the battery pack of a plug-in hybrid, as those miles consume electricity rather than gasoline. To keep your transportation budget predictable, determine your exact vehicle MPG across your last three fill-ups and enter your verified numbers into the fuel cost calculator.\n\nWhat would change this answer: Swapping to an electric vehicle, driving electric miles in a plug-in hybrid, or encountering significant shifts in vehicle fuel efficiency or local pump prices."
      }
    ],
    "commonMistakes": [
      "Fill your fuel tank completely and record the starting odometer reading.",
      "Drive your typical commute and routine trips until the tank requires another fill.",
      "Fill the tank completely a second time and record the exact gallons pumped from the pump receipt.",
      "Subtract your first odometer reading from the second reading to find total miles driven.",
      "Divide the miles driven by the gallons added to obtain your real-world MPG, and repeat across two or three fill-ups to calculate a reliable average."
    ],
    "commonMistakesHeading": "How to Work Out Your Own MPG",
    "faqs": [
      {
        "question": "How do I calculate my monthly fuel expense?",
        "answer": "Divide your estimated monthly mileage by your car's miles per gallon (MPG) and multiply the result by your local price per gallon. For example, driving 660 miles per month at 28 MPG with gas at $3.50 per gallon results in 23.57 gallons consumed, which equals an $82.50 monthly fuel expense."
      },
      {
        "question": "How do I calculate trip fuel cost?",
        "answer": "Divide the one-way or round-trip mileage by your vehicle's MPG to determine the gallons needed, then multiply those gallons by the price per gallon. A 30-mile trip in a car getting 28 MPG uses 1.07 gallons, costing $3.75 at $3.50 per gallon."
      },
      {
        "question": "How do I work out my mpg?",
        "answer": "Fill your fuel tank full, write down your odometer mileage, drive normally, and fill the tank full again. Divide the miles driven since the last fill by the number of gallons required to refill the tank, and repeat over two to three tanks for an accurate average."
      },
      {
        "question": "How many times will I fill my tank each month?",
        "answer": "Divide your monthly gallons consumed by your vehicle's fuel tank capacity. If you consume 23.57 gallons per month and have a 13-gallon fuel tank, you will make approximately 1.81 fill-ups each month."
      },
      {
        "question": "What is a petrol expense calculator?",
        "answer": "A petrol expense calculator is simply an alternative international term for a fuel cost calculator. It uses the exact same mathematical formula to calculate fuel spending, whether measured in gallons and dollars or liters and local currency."
      },
      {
        "question": "Does this fuel cost calculator work for an electric car?",
        "answer": "No, this calculator does not apply to electric vehicles or the electric miles of plug-in hybrids. For an electric vehicle or the electric miles of a plug-in hybrid, miles run on electricity rather than gasoline, so miles divided by MPG overstates fuel cost; skip this tool for those miles and explore [how to make a budget](/guides/how-to-make-a-budget/) to organize your overall household spending."
      }
    ],
    "sources": [
      {
        "label": "U.S. Energy Information Administration: Gasoline and Diesel Fuel Update",
        "url": "https://www.eia.gov/petroleum/gasdiesel/"
      }
    ],
    "toolHeading": "Calculate your monthly fuel cost",
    "toolSubheading": "Enter your miles per trip, trips per month, miles per gallon and price per gallon. The starting numbers are examples.",
    "preset": {
      "milesPerTrip": 30,
      "tripsPerMonth": 22,
      "mpg": 28,
      "pricePerGallon": 3.5,
      "tankGallons": 13
    },
    "relatedSlugs": [
      "monthly-budget-calculator",
      "zero-based-budget-calculator",
      "household-budget-calculator"
    ]
  },
];
