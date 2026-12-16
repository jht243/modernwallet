import type { SpokeEntry } from "./types";

// Tool-usage pass (2026-12-16): three new calculator spokes. Prose via scripts/lib/content_gen.py
// (drafts + .meta.json in reports/mindmap-pass/2026-12-16-tool-usage/drafts/). Tools: src/components/PmiCalculator.tsx,
// Exchange1031Calculator.tsx, LeaseVsBuyCalculator.tsx; engines src/lib/pmi.ts, exchange-1031.ts, lease-vs-buy.ts.
// Modeled figures come from the saved scripts in reports/mindmap-pass/2026-12-16-tool-usage/evidence/<slug>/model.py (modeled, not tested).
export const TOOL_USAGE_1216_SPOKES: SpokeEntry[] = [
  {
    "published": "2026-12-16",
    "updated": "2026-12-16",
    "calculator": "mortgage",
    "slug": "pmi-calculator",
    "title": "PMI Calculator: Monthly Cost and When PMI Ends",
    "metaDescription": "Calculate your monthly private mortgage insurance (PMI) cost, scheduled removal at 80% loan-to-value, and automatic termination at 78% under CFPB rules.",
    "targetKeyword": "pmi calculator",
    "h1": "PMI Calculator: Monthly Cost and When PMI Ends",
    "introText": "On a conventional loan of $365,000 with 14% down on a $425,000 home at an assumed 0.6% annual rate, private mortgage insurance (PMI) costs $182.50 a month. You can request cancellation after 66 payments once your principal balance reaches 80% of the original property value, while your loan servicer must automatically terminate coverage after 84 payments once the balance reaches 78% on the original schedule.\n\nThose dates represent a total lifetime cost of $12,045 if canceled by written request at payment 66, compared to $15,330 if you wait for automatic termination at payment 84. In our internal calculation based on rules established under the Homeowners Protection Act of 1998, asking your servicer to cancel coverage the moment you cross the 80% threshold saves $3,285 on that exact loan profile.\n\nPaying an extra $200 toward principal every month accelerates your balance reduction, bringing your loan down to 80% loan-to-value (LTV) at payment 44 instead of payment 66. However, under [Consumer Financial Protection Bureau](https://www.consumerfinance.gov/) guidelines, extra payments do not move the automatic cancellation date from month 84 because federal law ties automatic termination strictly to the original amortization schedule.",
    "howItWorks": "Monthly PMI is the annual PMI rate times the original loan amount, divided by 12, while the loan-to-value is above 80%. The tool builds the standard amortization schedule, then finds the first payment where the scheduled balance is at or below 80% of the original value (you can ask to cancel) and where the original schedule reaches 78% (PMI ends automatically). PMI also ends the month after the halfway point of the loan.",
    "sections": [
      {
        "heading": "How We Modeled PMI on a $425,000 Home",
        "body": "In our internal calculation, we evaluated three conventional loan scenarios for a $425,000 purchase with $60,000 down, creating an initial loan balance of $365,000 at a 6.75% fixed interest rate over 30 years. The monthly principal and interest payment across all three base cases is $2,367.38. We then applied two assumed annual PMI rates alongside an accelerated principal prepayment schedule to isolate how premiums accumulate over time.\n\nScenario A assumes an annual premium of 0.6% with no prepayments. This yields a monthly PMI cost of $182.50. Under the loan's standard amortization schedule, the borrower reaches the 80% loan-to-value benchmark at payment 66, having paid $12,045 in total PMI fees. If the borrower misses the request window, the balance reaches the mandatory 78% threshold at payment 84, pushing cumulative insurance premiums to $15,330.\n\nScenario B evaluates a higher annual premium of 1.0%. Here, monthly PMI jumps to $304.17. The timeline to reach the 80% and 78% thresholds remains identical at 66 and 84 months, but total out-of-pocket costs rise to $20,075 at the request date and $25,550 at automatic termination. Scenario C returns to the 0.6% premium but adds $200 a month in extra principal. The accelerated principal drops the balance to 80% at payment 44, cutting total PMI paid to $8,030 if the servicer approves the early request. The automatic termination date remains fixed at payment 84.\n\nConventional Mortgage PMI Scenarios ($425,000 Purchase, $365,000 Loan, 6.75% Interest Rate)\n\n| Scenario Name | Annual PMI Rate | Monthly PMI Cost | Request Month (80% LTV) | Automatic End Month (78% LTV) | Total PMI (Request Date) | Total PMI (Automatic End) |\n| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n| Scenario A (Base Case) | 0.60% | $182.50 | Month 66 | Month 84 | $12,045.00 | $15,330.00 |\n| Scenario B (1.0% PMI) | 1.00% | $304.17 | Month 66 | Month 84 | $20,075.00 | $25,550.00 |\n| Scenario C ($200 Extra Monthly Principal) | 0.60% | $182.50 | Month 44 | Month 84 | $8,030.00 | $15,330.00 |\n\nWhen to walk away (counterexample): Walk away if you put down 20% or more, which equals $85,000 on a $425,000 purchase. At an 80% starting loan-to-value ratio, conventional loans carry zero monthly PMI, making both cancellation schedules and prepayment strategies irrelevant. Similarly, skip this calculator model when evaluating government-backed mortgages; loans insured by the Federal Housing Administration (FHA) follow HUD mortgage insurance rules rather than this tool."
      },
      {
        "heading": "When Can You Remove Private Mortgage Insurance",
        "body": "Federal rights governing the cancellation and termination of private mortgage insurance stem from the Homeowners Protection Act of 1998, with regulatory oversight provided by the Consumer Financial Protection Bureau. These statutory protections apply specifically to conventional mortgages on single-family primary residences closed on or after July 29, 1999.\n\nThe law establishes two distinct mechanisms for eliminating coverage: borrower-requested cancellation at 80% loan-to-value and automatic servicer termination at 78% loan-to-value.\n\nBorrower-requested cancellation gives you the right to submit a formal written request to your mortgage servicer once your principal balance reaches 80% of the original value of the property. Under published guidelines from the [Consumer Financial Protection Bureau on when you can remove PMI](https://www.consumerfinance.gov/ask-cfpb/when-can-i-remove-private-mortgage-insurance-pmi-from-my-loan-en-202/), your servicer must approve this cancellation if you satisfy four statutory conditions:\n\nFirst, you must deliver your request in writing directly to the loan servicer. Second, you must have a good payment history and be current on your payments. Third, you must verify that the property has no junior liens, such as a second mortgage or a home equity line of credit. Fourth, you must provide documentation, for example through an appraisal, demonstrating that the market value of your home has not declined below its original purchase valuation.\n\nIf you make accelerated principal payments, you can submit this written request as soon as your outstanding balance touches the 80% threshold. In our Scenario C model with $200 in monthly prepayments, that point arrives at payment 44. If approved, you pay $8,030 in total PMI, saving $7,300 compared to automatic termination at payment 84.\n\nAutomatic termination functions under a separate, rigid standard that does not require an appraisal or a written borrower request. The loan servicer must terminate PMI coverage automatically on the date your principal balance is scheduled to touch 78% of the original value, provided your account is current. Crucially, the statute commands servicers to compute this termination date using the original amortization schedule. Prepaying your principal does not move this automatic milestone forward.\n\nThe Homeowners Protection Act provides a third backstop known as final termination. The servicer must drop PMI the month following the midpoint of your original loan amortization schedule. For a standard 30-year fixed mortgage comprising 360 monthly payments, final termination takes effect at payment 181, provided your payments are up to date."
      },
      {
        "heading": "How Original Value Is Defined",
        "body": "A critical legal definition in the Homeowners Protection Act is original value. Federal guidelines dictate that original value equals the lesser of the contract sales price or the appraised property value at the exact time of purchase. If you purchased a residence for $425,000 but the lender appraisal arrived at $420,000, your 80% cancellation threshold is calculated against $420,000 ($336,000 maximum balance), not the contract price.\n\nIf you subsequently complete a mortgage refinance, the new appraised value established during that refinancing transaction replaces the purchase figure as your updated original value for all subsequent cancellation calculations.\n\nSome lenders and servicers may allow removal of PMI under their own standards.\n\nFederal policy initiatives periodically generate confusion regarding these statutory requirements. In October 2026, an executive housing order addressed mortgage insurance mechanisms. However, as detailed in our guide on [automatic PMI cancellation under the 2026 housing order](/guides/pmi-cancellation-housing-order/), that administrative action merely authorized a future pilot program under the [Federal Housing Finance Agency](https://www.fhfa.gov/) for newly originated loans. It did not alter existing Consumer Financial Protection Bureau regulations or cancel PMI on loans already active in the market today."
      },
      {
        "heading": "What Changes Private Mortgage Insurance Rates",
        "body": "Private mortgage insurance is arranged by your lender through private underwriters to protect the investor against financial loss if you default. As outlined by the [Consumer Financial Protection Bureau on private mortgage insurance details](https://www.consumerfinance.gov/ask-cfpb/what-is-private-mortgage-insurance-en-122/), PMI can increase the cost of your loan.\n\nThe primary pricing driver is your credit score. Your credit score is one of the factors that changes your mortgage insurance cost.\n\nLoan-to-value ratio represents the second major cost variable. Your down payment amount also influences the total cost of your loan offer. To evaluate how altering your upfront equity changes your financing structure, [see how a bigger down payment avoids PMI](/mortgage/down-payment-calculator/) entirely by crossing the 20% equity threshold.\n\nLoan type also influences mortgage insurance options.\n\nBorrowers can also choose between alternative premium payment structures. While monthly premiums added to the standard escrow billing represent the standard choice, lenders may offer single-premium upfront policies paid at closing or split-premium options that combine an upfront fee with reduced monthly installments. In our calculator models, we utilize an annual rate of 0.6% assessed against the original loan amount, divided across twelve monthly installments."
      },
      {
        "heading": "Our Takeaway on Managing Mortgage Insurance",
        "body": "Submitting a formal written cancellation request to your mortgage servicer the moment your loan touches 80% loan-to-value is almost always preferable to waiting for automatic termination at 78%. On our baseline $365,000 loan, that eighteen-month difference between payment 66 and payment 84 saves $3,285 in out-of-pocket insurance fees. Making extra principal payments of $200 per month accelerates your ability to request removal to payment 44, potentially reducing your total insurance expense to $8,030. However, because federal law ties automatic cancellation to the original amortization schedule, prepayments only produce savings if you fulfill all servicer verification requirements and your servicer approves the early request in writing.\n\nConditions: Applies to conventional mortgages on single-family primary residences where original value is based on the purchase price. Assumes the borrower maintains on-time payments, holds zero junior liens, and can prove property value has not fallen below the purchase baseline.\n\nWhat would change our answer: The analysis flips if you put down 20% or more (eliminating PMI entirely), hold an FHA or VA loan subject to different requirements, or experience a decline in home value that prevents the servicer from granting an early cancellation request."
      }
    ],
    "commonMistakes": [],
    "faqs": [
      {
        "question": "How much is PMI on a $300,000 loan?",
        "answer": "At an assumed annual premium rate of 0.5%, monthly PMI on a $300,000 loan is $125.00."
      },
      {
        "question": "How much is PMI on a $500,000 loan?",
        "answer": "At an assumed annual rate of 0.5%, monthly PMI on a $500,000 loan is $208.33."
      },
      {
        "question": "Does PMI go away once you hit 20% equity?",
        "answer": "PMI does not disappear automatically the moment your equity reaches 20%. You must submit a written request to your servicer, have a clean payment history, verify no second mortgages exist, and demonstrate that your property value has not declined."
      },
      {
        "question": "Does PMI automatically fall off at 78%?",
        "answer": "Yes, federal law requires your servicer to terminate PMI automatically on the date your principal balance is scheduled to reach 78% of the original property value, provided your payments are current. This automatic date is based on your original amortization schedule and is not moved forward by extra principal payments."
      },
      {
        "question": "Is removing PMI early worth the cost of an appraisal?",
        "answer": "On our base loan, asking at payment 66 instead of waiting for payment 84 saves $3,285 of PMI, so an appraisal that costs less than that pays for itself if your servicer requires one."
      },
      {
        "question": "Does PMI apply to FHA loans?",
        "answer": "FHA and VA loans follow different mortgage insurance rules than the conventional-loan rules on this page, so ask your servicer how and when yours ends."
      }
    ],
    "sources": [
      {
        "label": "CFPB: When can I remove private mortgage insurance (PMI) from my loan?",
        "url": "https://www.consumerfinance.gov/ask-cfpb/when-can-i-remove-private-mortgage-insurance-pmi-from-my-loan-en-202/"
      },
      {
        "label": "CFPB: What is private mortgage insurance?",
        "url": "https://www.consumerfinance.gov/ask-cfpb/what-is-private-mortgage-insurance-en-122/"
      }
    ],
    "toolHeading": "Estimate your PMI and see when it can end",
    "toolSubheading": "Enter your price, down payment and rate. The PMI rate defaults to an assumed 0.6% a year of the loan.",
    "islandId": "pmi-calculator",
    "preset": {},
    "relatedSlugs": [
      "down-payment-calculator",
      "extra-payment-calculator",
      "piti-calculator"
    ]
  },
  {
    "published": "2026-12-16",
    "updated": "2026-12-16",
    "calculator": "real-estate",
    "slug": "1031-exchange-calculator",
    "title": "1031 Exchange Calculator: Deferred Gain, Boot and New Basis",
    "metaDescription": "Calculate 1031 exchange deferred gain, taxable boot, and replacement basis. Modeled across three real estate scenarios using IRS Form 8824 rules.",
    "targetKeyword": "1031 exchange calculator",
    "h1": "1031 Exchange Calculator: Deferred Gain, Boot and New Basis",
    "introText": "On a $450,000 rental property sale with $60,000 of depreciation and a $205,500 realized gain, completing a full like-kind exchange defers the entire $205,500 gain and an estimated $36,825 federal tax liability into a $294,500 replacement basis.\n\nSection 1031 of the Internal Revenue Code allows real estate investors to postpone paying federal taxes on investment property dispositions when reinvesting all proceeds into qualifying replacement real estate. However, taking cash out or reducing debt without adding cash creates taxable boot.\n\nThis calculator computes realized gain, cash boot, net mortgage relief boot, recognized taxable gain, deferred gain, and carryover replacement basis under federal tax rules.",
    "howItWorks": "Realized gain is the amount realized (price less selling costs) minus adjusted basis. Boot is cash received plus net mortgage relief. Recognized gain is the smaller of realized gain and boot, deferred gain is the rest, and the replacement basis carries the deferred gain. Tax is priced depreciation-first at the 25% ceiling, then at 0%, 15% and 20%.",
    "sections": [
      {
        "heading": "What a 1031 Exchange Defers on a $450,000 Rental Sale",
        "body": "A Section 1031 exchange postpones capital gains and depreciation recapture taxes by rolling equity from a relinquished investment property into a replacement property. In our baseline scenario, selling a $450,000 rental with 6% selling costs yields a $423,000 amount realized. Subtracting an adjusted basis of $217,500 ($250,000 original purchase plus $7,500 closing costs plus $20,000 improvements minus $60,000 accumulated depreciation) produces a realized gain of $205,500. Without an exchange, a married couple filing jointly with $90,000 in other taxable income faces an estimated $36,825 federal tax bill.\n\nExecuting a full deferral requires acquiring a replacement property of equal or greater value while replacing all existing mortgage debt and rolling over all net cash proceeds. When debt is eliminated without injecting cash or when cash is pulled out of escrow, the [Internal Revenue Service](https://www.irs.gov/) classifies that difference as boot, making that portion immediately taxable.\n\nThe calculator evaluates whether your replacement purchase, new debt structure, and equity rollover satisfy complete deferral requirements or generate taxable boot under official reporting standards."
      },
      {
        "heading": "How We Modeled a Rental Sale Exchange",
        "body": "In our internal calculation, we modeled three distinct transaction scenarios for a $450,000 rental property sale with an existing $200,000 mortgage payoff and $223,000 in net sale proceeds ($423,000 amount realized minus $200,000 debt). Each scenario shows exact sources and uses where net proceeds minus cash taken out plus new mortgage plus extra cash added balances to the replacement purchase price.\n\nIn Scenario A (Full Deferral), the investor purchases a $500,000 replacement property using $223,000 in net sale proceeds, takes out a $250,000 new mortgage, and adds $27,000 in personal cash. Because debt increased and zero cash was withheld, boot is $0. Recognized gain is $0, deferring the entire $205,500 gain and $36,825 in federal tax. The replacement basis becomes $294,500 ($217,500 old adjusted basis plus $250,000 new mortgage plus $27,000 cash added minus $200,000 old mortgage minus $0 cash received plus $0 recognized gain).\n\nIn Scenario B (Cash Boot), the investor acquires a $450,000 replacement property with a $277,000 mortgage, reinvests $173,000 of net proceeds, and pockets $50,000 in cash. That $50,000 represents cash boot, creating $50,000 in recognized gain taxed at $12,500 today while deferring $155,500 in gain and $24,325 in federal tax. The replacement basis remains $294,500.\n\nIn Scenario C (Mortgage Relief Boot), the investor downsizes into a $380,000 replacement property with a $100,000 new mortgage and injects $57,000 in added cash. Relieving $200,000 in old debt while adding only $100,000 in new debt and $57,000 in cash creates $43,000 in net mortgage relief boot ($200,000 old debt minus $100,000 new debt minus $57,000 cash added). This triggers $43,000 in recognized gain taxed at $10,750 today, deferring $162,500 in gain and $26,075 in tax, leaving a replacement basis of $217,500.\n\n1031 Exchange Sources, Uses, Boot, and Tax Impact Across Three Scenarios\n\n| Metric | Plain Sale (No Exchange) | Scenario A: Full Deferral | Scenario B: Cash Boot ($50k Out) | Scenario C: Debt Relief ($43k Boot) |\n| :--- | :--- | :--- | :--- | :--- |\n| Relinquished Sale Price | $450,000 | $450,000 | $450,000 | $450,000 |\n| Selling Costs (6%) | $27,000 | $27,000 | $27,000 | $27,000 |\n| Amount Realized | $423,000 | $423,000 | $423,000 | $423,000 |\n| Old Mortgage Payoff | $200,000 | $200,000 | $200,000 | $200,000 |\n| Net Proceeds from Escrow | $223,000 | $223,000 | $223,000 | $223,000 |\n| Replacement Purchase Price | N/A | $500,000 | $450,000 | $380,000 |\n| New Mortgage Placed | N/A | $250,000 | $277,000 | $100,000 |\n| Extra Cash Injected | N/A | $27,000 | $0 | $57,000 |\n| Cash Withdrawn (Boot) | N/A | $0 | $50,000 | $0 |\n| Sources and Uses Balanced | N/A | Yes ($500,000) | Yes ($450,000) | Yes ($380,000) |\n| Total Taxable Boot | N/A | $0 | $50,000 | $43,000 |\n| Recognized Gain (Taxed Now) | $205,500 | $0 | $50,000 | $43,000 |\n| Deferred Capital Gain | $0 | $205,500 | $155,500 | $162,500 |\n| Federal Tax Due Now | $36,825 | $0 | $12,500 | $10,750 |\n| Federal Tax Deferred | $0 | $36,825 | $24,325 | $26,075 |\n| New Replacement Basis | N/A | $294,500 | $294,500 | $217,500 |\n\nWhen to walk away (counterexample): Walk away if your realized gain is small, or if you cannot identify a viable replacement property within 45 days. You should also skip a 1031 exchange if you intend to sell the replacement asset shortly after acquisition, as deferred gain is carried into a lower replacement basis and comes due when that property is sold."
      },
      {
        "heading": "The 45-Day and 180-Day Rules",
        "body": "Statutory exchange timelines are non-negotiable under federal tax law. Investors must comply with exact filing instructions detailed in the official [IRS Form 8824 instructions](https://www.irs.gov/instructions/i8824) to avoid immediate disqualification of deferred status.\n\nTwo binding deadlines govern deferred exchanges from the date the relinquished property deed transfers:\n\nFirst, the 45-day identification period requires investors to formally identify potential replacement real estate in an unambiguous written document delivered to the qualified intermediary.\n\nSecond, the 180-day exchange period dictates that the investor must receive and take title to the replacement property by the earlier of 180 calendar days after the relinquished property closing or the due date (including extensions) of the federal income tax return for the tax year of the sale.\n\nSection 1031 treatment applies exclusively to real property held for productive use in a trade or business or for investment. Exchanges between related parties are subject to special rules, and personal residences remain strictly excluded from Section 1031 deferral.\n\n- 45-Day Identification Window: Unambiguous written identification of prospective replacement properties delivered to the qualified intermediary within 45 calendar days of closing.\n- 180-Day Receipt Window: Legal closing and title conveyance of the designated replacement asset within 180 calendar days or the tax return due date, whichever occurs first.\n- Qualified Intermediary Use: A qualified intermediary holds transaction funds, and unspent proceeds count as boot.\n- Real Estate Limitation: Following statutory changes, Section 1031 applies solely to real property held for business or investment use, excluding personal residences and stocks.\n- Related-Party Holding Rule: Property acquired from or transferred to related parties is subject to statutory limits under IRS rules."
      },
      {
        "heading": "Boot and Mortgage Relief",
        "body": "Boot represents any non-like-kind property, cash, or net debt relief received by an investor during an exchange. According to the [IRS Form 8824 instructions](https://www.irs.gov/instructions/i8824), realized gain is taxable up to the total fair market value of boot received.\n\nBoot occurs primarily in two forms: cash boot and mortgage relief boot. Cash boot arises when an investor withholds funds from the sale proceeds or unspent escrow balances remain after acquiring the replacement property. Mortgage relief boot occurs when the investor's liabilities decrease upon transferring the relinquished property.\n\nUnder IRS Form 8824 boot netting rules, debt relief can be offset by taking on equal or greater debt on the replacement asset or by injecting additional out-of-pocket cash into the transaction. However, excess debt assumed cannot offset cash boot received. If an investor pulls $50,000 cash out of escrow, taking on a larger mortgage will not shield that cash from taxation.\n\nIn our modeling calculations, recognized gain is taxed depreciation-first at the 25% unrecaptured section 1250 ceiling, followed by long-term capital gains brackets (0%, 15%, or 20% under 2026 married filing jointly thresholds). While the IRS Form 8824 instructions do not mandate a specific ordering sequence between capital gains and unrecaptured depreciation on partial boot, applying depreciation recapture first represents a prudent, conservative modeling assumption."
      },
      {
        "heading": "What Deferral Does to Your Basis",
        "body": "A Section 1031 exchange postpones income tax liability rather than eliminating it. The primary mechanism enforcing this deferral is a downward basis adjustment on the replacement property, ensuring unrealized gains remain subject to future taxation.\n\nThe tax basis of replacement real estate equals its purchase price reduced by the deferred gain from the relinquished sale. In Scenario A, purchasing a $500,000 replacement asset while deferring $205,500 in gain produces an adjusted replacement tax basis of $294,500 ($500,000 purchase price minus $205,500 deferred gain).\n\nIf the replacement property is eventually sold in a conventional taxable transaction, the cumulative deferred gain plus any new post-exchange appreciation becomes recognized and taxable."
      },
      {
        "heading": "Our Takeaway",
        "body": "A Section 1031 exchange is worth planning when you reinvest all net escrow proceeds and replace all outstanding mortgage liabilities. In our modeled $450,000 rental sale, full reinvestment defers $205,500 in realized gains and approximately $36,825 in estimated federal taxes. Conversely, taking $50,000 cash out or leaving $43,000 in unreplaced debt creates immediate recognized taxable boot.\n\nThese figures reflect our internal modeling based on statutory IRS Form 8824 instructions using conservative depreciation-first tax ordering under 2026 married filing jointly tax thresholds. Results exclude state taxes, the 3.8% Net Investment Income Tax, and alternative minimum tax liabilities. Confirm with a CPA and a qualified intermediary.\n\nConditions: Applies to real property held for investment or business use exchanged for like-kind real estate, meeting the 45-day written identification and 180-day acquisition deadlines under IRS Form 8824 guidelines.\n\nWhat would change our answer: Our recommendation flips if your realized gain is small, if you cannot secure a viable replacement property within 45 days, or if you intend to sell the replacement asset soon."
      }
    ],
    "commonMistakes": [],
    "faqs": [
      {
        "question": "How much does a 1031 exchange usually cost?",
        "answer": "Qualified intermediary and closing fees vary by provider and property, so this calculator leaves them out and you should get a written fee quote from your intermediary before you sell."
      },
      {
        "question": "Is it better to pay capital gains or do a 1031 exchange?",
        "answer": "A 1031 exchange is generally preferable when significant capital gains and depreciation recapture taxes would severely erode reinvestment capital. However, paying taxes upfront can be superior if your taxable gain is small or if you plan to sell the replacement property soon."
      },
      {
        "question": "What is the downside of a 1031 exchange?",
        "answer": "Downsides include strict 45-day identification and 180-day closing deadlines, and deferred gain is carried into a lower replacement basis rather than forgiven."
      },
      {
        "question": "Does a 1031 exchange erase the tax?",
        "answer": "No, the deferred gain lowers the replacement property's basis, so the tax comes due when that property is sold in a taxable sale."
      }
    ],
    "sources": [
      {
        "label": "IRS: Instructions for Form 8824, Like-Kind Exchanges",
        "url": "https://www.irs.gov/instructions/i8824"
      }
    ],
    "toolHeading": "See how much tax a 1031 exchange would defer",
    "toolSubheading": "Enter your sale, your replacement purchase and how the money moves. Every scenario must balance sources and uses.",
    "islandId": "1031-exchange-calculator",
    "preset": {},
    "relatedSlugs": [
      "capital-gains-calculator",
      "depreciation-calculator"
    ]
  },
  {
    "published": "2026-12-16",
    "updated": "2026-12-16",
    "calculator": "auto-loan",
    "slug": "lease-vs-buy-calculator",
    "title": "Lease vs Buy Calculator: Which Costs Less Over Your Hold",
    "metaDescription": "Compare leasing vs buying a $35,000 vehicle over 36 months. See payments, total cash outlay, and the exact 59.5% break-even resale threshold.",
    "targetKeyword": "lease vs buy calculator",
    "h1": "Lease vs Buy Calculator: Which Costs Less Over Your Hold",
    "introText": "On a $35,000 car held over 36 months with a 60% residual and a 0.0025 money factor, leasing costs $19,770 in total payments against a net cost of $20,296 to buy at a 58% resale value or $23,096 at a 50% resale value. Buying only costs less than leasing when the car resells above 59.5% of its original price, which equals $20,826 in our baseline model with sales tax set to zero.\n\nOur interactive modeling breaks down both financing structures to evaluate total out-of-pocket costs across identical holding periods. By matching cash inputs, acquisition fees, and financing rates, you can see the precise point where owning and selling outperforms surrendering the keys at lease expiration.",
    "howItWorks": "The lease payment is the depreciation part (adjusted capitalized cost minus residual, divided by the term) plus a rent charge of (adjusted capitalized cost plus residual) times the money factor. The loan is a standard amortizing loan. Net cost of buying is the cash paid over the hold minus the car's resale value less the loan balance, and the break-even resale value is where that equals the lease total.",
    "sections": [
      {
        "heading": "Lease and Loan Costs on a $35,000 Car",
        "body": "Leasing a $35,000 vehicle with $3,000 down yields a base monthly payment of $438.06 over a 36-month term when using a 60% residual and a 0.0025 money factor. In contrast, financing the same car with an auto loan at a 6.5% Annual Percentage Rate (APR) over 60 months requires a monthly payment of $626.12. If you sell the purchased vehicle at month 36, the remaining principal balance on that loan is $14,055.43.\n\nThe comparison between these two payment paths shifts when factoring in resale proceeds. Under the lease, the driver walks away after 36 months having spent $19,770.00 across the down payment, periodic payments, and fees. Under the loan, the driver makes 36 payments of $626.12 plus $3,000 down and $1,000 in upfront fees, netting out any proceeds left over after paying off the $14,055.43 balance."
      },
      {
        "heading": "How We Modeled a $35,000 Car Across Three Resale Scenarios",
        "body": "In our internal calculation, we modeled three distinct resale outcomes for a $35,000 car over a 36-month hold to find the financial tipping point. Each scenario uses a $3,000 capitalized cost reduction or down payment, $1,000 in upfront documentation and acquisition fees on both sides, and zero sales tax. The lease model applies a 60% residual ($21,000) and a 0.0025 money factor, yielding a $438.06 monthly payment split into $305.56 in base depreciation and $132.50 in rent charge. Total leasing outlay over the term equals $19,770.00.\n\nThe financing model uses a standard 60-month amortizing auto loan at a 6.5% Annual Percentage Rate (APR), resulting in a $626.12 monthly payment and a remaining loan balance of $14,055.43 at month 36. You can analyze how interest accumulates over different terms using the [auto loan interest calculator](/auto-loan/interest-calculator/). Buying nets $23,095.63 in cost if the car resells at 50% ($17,500), making the lease $3,325.63 cheaper. At a 58% resale value ($20,300), buying costs $20,295.63, leaving leasing $525.63 cheaper. At a 66% resale value ($23,100), buying costs $17,495.63, saving $2,274.37 over leasing.\n\nCost Comparison for a $35,000 Vehicle Over a 36-Month Period\n\n| Scenario Resale % | Resale Value | Total Lease Outlay | Ending Loan Balance | Net Buying Outlay | Cost Advantage |\n| :--- | :--- | :--- | :--- | :--- | :--- |\n| 50% Resale | $17,500.00 | $19,770.00 | $14,055.43 | $23,095.63 | Leasing saves $3,325.63 |\n| 58% Resale | $20,300.00 | $19,770.00 | $14,055.43 | $20,295.63 | Leasing saves $525.63 |\n| 59.5% Break-Even | $20,825.63 | $19,770.00 | $14,055.43 | $19,770.00 | Exact Cost Parity ($0.00) |\n| 66% Resale | $23,100.00 | $19,770.00 | $14,055.43 | $17,495.63 | Buying saves $2,274.37 |\n\nWhen to walk away (counterexample): Walk away if you plan to keep the car for 7 or more years, exceed annual mileage caps, or expect the vehicle to retain over 59.5% ($20,825.63) of its initial purchase price, because buying saves money under those conditions. Conversely, skip buying when the car resells below about 59.5% of its price, where leasing costs less in our model."
      },
      {
        "heading": "What Money Factor, Residual, and Rent Charge Mean",
        "body": "Consumer automotive leases are federally regulated under [Regulation M (12 CFR 1013.4)](https://www.ecfr.gov/current/title-12/section-1013.4), which mandates transparent disclosure of key leasing figures. It is essential to distinguish between what federal law requires lenders to disclose and the industry formulas used to calculate monthly payments.\n\nUnder 12 CFR 1013.4, lessors must explicitly state the gross capitalized cost, capitalized cost reduction, adjusted capitalized cost, residual value, and rent charge. Gross capitalized cost represents the agreed-upon value of the vehicle plus any options, service contracts, or administrative fees rolled into the contract. Subtracting the capitalized cost reduction (trade-in allowances, rebates, or cash down) yields the adjusted capitalized cost. The residual value is the projected market worth of the car at scheduled termination, while depreciation reflects adjusted capitalized cost minus residual.\n\nThe standard payment formula used across consumer leases is an established industry convention rather than statutory language in Regulation M. Base monthly depreciation is calculated by dividing total depreciation by the lease term in months: ($32,000 adjusted cap cost - $21,000 residual) / 36 = $305.56 per month.\n\nThe monthly rent charge uses an industry pricing formula multiplying the sum of the adjusted capitalized cost and the residual value by the money factor: ($32,000 + $21,000) * 0.0025 = $132.50 per month. Multiplying the money factor by 2,400 provides the approximate APR equivalent (0.0025 * 2,400 = 6.0% APR). This 2,400 multiplier is an industry shortcut to translate lease rent into an annualized interest rate, not a government-mandated metric."
      },
      {
        "heading": "What the Baseline Calculator Leaves Out",
        "body": "A baseline comparison strips out variable ownership friction to isolate pure financing math, but real-world leasing carries distinct secondary expenses. Before signing a contract, borrowers must review transaction variables that can eliminate the initial paper savings of a lease agreement.\n\nTo understand qualitative factors the tool omits, [read the loan versus lease comparison](/compare/auto-loan-vs-lease/).\n\nOur baseline scenario assumes zero sales tax, but state tax treatment can shift the break-even threshold. On a $35,000 car, a 6% sales tax adds $2,100 to the purchase price, increasing loan payments to $667.21 per month and lifting the break-even resale threshold from 59.5% to approximately 66.4% ($23,227.22).\n\nThe calculation also omits several specific fees and financial tradeoffs:\n\n- Opportunity Cost: Upfront cash allocations of $3,000 or more forego investment returns over a 36-month horizon.\n- State Sales Tax: A purchase sales tax of 6% moves the break-even resale threshold to about 66.4%.\n- Mileage and Wear Charges: Leases assess charges for exceeding mileage limits and excess wear.\n- Disposition Fees: Lenders charge fixed administrative fees at vehicle turn-in if you decide not to purchase the car.\n- Early Termination: Ending a lease early triggers early termination charges."
      },
      {
        "heading": "Our Takeaway on Leasing Versus Buying",
        "body": "Leasing costs less over a 36-month holding period when the car resells for less than 59.5% of its initial purchase price under our modeled inputs, while buying wins whenever resale value exceeds that mark. A vehicle that holds its value exceptionally well favors buying, while rapid depreciation favors leasing.\n\nThis baseline conclusion rests on our internal calculation using identical $3,000 down payments and $1,000 upfront fees. If you plan to keep the car 7 or more years, exceed the mileage cap, or face a high money factor or large fees, buying can cost less.\n\nConditions: Vehicle price $35,000, $3,000 down/cap reduction, 36-month hold, 60% residual, 0.0025 money factor, 6.5% 60-month loan APR, $1,000 upfront fees, zero sales tax.\n\nWhat would change our answer: The break-even point flips if resale value exceeds 59.5%, if you keep the car 7 or more years, if mileage overages accrue, or if local purchase sales taxes shift the loan balance."
      }
    ],
    "commonMistakes": [],
    "faqs": [
      {
        "question": "How does sales tax affect the lease vs buy break-even calculation?",
        "answer": "State sales tax treatment shifts the break-even resale threshold. On a $35,000 car, a 6% purchase sales tax adds $2,100 to the loan, increasing the monthly payment to $667.21 and pushing the break-even resale threshold up from 59.5% to about 66.4%."
      },
      {
        "question": "What happens if I want to exit my car lease early?",
        "answer": "Early termination is an omitted cost in the calculator; ending a lease before its term triggers contractual early termination charges."
      },
      {
        "question": "Is it cheaper to lease or buy a car?",
        "answer": "In the worked example leasing costs less when the car resells below about 59.5% of its price over 36 months, and buying costs less above that."
      },
      {
        "question": "What are the 1%, 1.5% and 90% rules for car leases?",
        "answer": "They are informal industry rules of thumb, not federal rules, so test your own quote in the calculator above instead of relying on them."
      }
    ],
    "sources": [
      {
        "label": "eCFR: Regulation M, 12 CFR 1013.4, Content of disclosures",
        "url": "https://www.ecfr.gov/current/title-12/section-1013.4"
      }
    ],
    "toolHeading": "Compare the full cost of leasing and buying",
    "toolSubheading": "Enter your dealer's lease quote and a loan for the same car. The break-even resale value shows when buying wins.",
    "islandId": "lease-vs-buy-calculator",
    "preset": {},
    "relatedSlugs": [
      "payoff-calculator",
      "interest-calculator",
      "car-affordability-calculator"
    ]
  }
];
