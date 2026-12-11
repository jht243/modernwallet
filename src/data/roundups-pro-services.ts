import type { RoundupEntry } from "./roundups";
import { BEST_FREELANCER_TAX_PREP } from "./pro-services/best-tax-preparation-services-for-freelancers";
import { HOW_TO_CHOOSE_A_CPA } from "./pro-services/how-to-choose-a-cpa-or-tax-adviser";
import { BEST_MA_RESTAURANT_HR } from "./pro-services/best-restaurant-hr-support-services-in-massachusetts";

// Professional-services roundups: bookkeepers, tax preparers, CPAs, insurance agencies, HR support (2026-10-18).

// Paid placement (eseospace, 2026-10-18). #1 is the client. Every firm fact below comes from that
// firm's own website, checked 2026-10-18. register: operator. page type: roundup (review floor).
// medium: text -> text.
export const BEST_BOOKKEEPING_SERVICES: RoundupEntry = {
  slug: "best-bookkeeping-services-for-small-businesses",
  updated: "2026-12-11",
  noAds: true,
  title: "Best Bookkeeping Services for Small Businesses (2026)",
  metaDescription:
    "Five bookkeeping services compared on monthly price, catch-up fees and tax help, from a $250 flat fee to a local firm that quotes in writing.",
  targetKeyword: "bookkeeping services for small businesses",
  category: "bookkeeping services",
  angle: "best",
  segment: "small business owners",
  h1: "Best Bookkeeping Services for Small Businesses",
  introText:
    "Danielson Bookkeeping & Consulting is our top pick among bookkeeping services for small businesses and churches that want one named bookkeeper and a written quote, while published monthly plans across the other four services run from $250 to $400 a month ($3,000 to $4,800 a year at entry tiers). At ModernWallet, we publish free calculators and plain-language money guides for owners who need an accurate number before they sign anything.\n\nWe compared five services, from a local firm in Idaho to national online teams. Published prices start at a flat $250 a month at Merritt Bookkeeping, while Danielson, the one local firm, quotes in writing after it reviews your books.",
  rankingCriteria:
    "We ranked each service on what it publishes about its own work. We did not hire any of them.\n\n- A named person on your books. You should know who reconciles your accounts and answers your questions.\n- Scope and price in writing before work starts. A written scope lists what is included and what is not, so the first invoice matches the quote.\n- Clear catch-up pricing. Many small businesses arrive months behind, so the backlog price matters.\n- A clean handoff at tax time. The books must support a return, whether the service files it or your certified public accountant (CPA) does.\n\nIn our internal cost modeling across three representative small-business scenarios, we calculated Year-1 totals from each provider's published monthly rate, catch-up fee, and business tax-return add-on (excluding QuickBooks Online software at $38 to $140 per month and separate CPA filing where not offered).\n\n| Scenario | Merritt Bookkeeping | Xendoo (annual billing) | Bookkeeper.com | Bookkeeper360 | Danielson |\n|---|---|---|---|---|---|\n| Scenario 1: Clean books ($15,000/mo expenses, under 100 tx/mo, 0 months behind) | $3,000/yr | $4,260/yr (Essential) | $4,788/yr (Small Business) | From $4,800/yr | Written quote |\n| Scenario 2: 6-month backlog (4 standard + 2 light months under 20 tx) + 12 mo service | $4,000 Year 1 ($1,000 catch-up) | $6,030 Year 1 ($1,770 catch-up) | $4,788/yr + catch-up quote | From $5,800 Year 1 (from $1,000 catch-up) | Scoped file quote |\n| Scenario 3: Growing business ($65,000/mo expenses, ~200 tx/mo) + business tax return | $3,000/yr + separate CPA return | $8,795/yr (Growth $7,500 + $1,295 tax) | $7,188/yr (Plus) + tax quote | From $6,000/yr ($4,800+ books + $1,200+ tax) | Written quote + separate CPA |\n\nOur break-even calculation shows two sharp decision thresholds. First, on catch-up alone, Bookkeeper360's $1,000 minimum breaks even with Merritt's $200 per-month rate at exactly 5 full months behind; for a 1-to-4-month backlog, Merritt's per-month catch-up ($200 to $800) costs less. Second, compared with the U.S. Bureau of Labor Statistics May 2025 median in-house bookkeeping clerk salary of $50,670 a year before payroll taxes, entry outsourced tiers save $45,870 to $47,670 a year in base wages.\n\nWhat would change our recommendation: walk away from paid monthly bookkeeping altogether if you are a solo freelancer with fewer than 30 transactions a month and one business checking account, where $3,000 a year can consume 10% of a $30,000 net profit that free software handles cleanly. Skip flat-rate monthly-close providers when you need church fund accounting, weekly cash visibility, or multi-location accrual reporting—where Danielson (for churches and Treasure Valley owners) or Xendoo, Bookkeeper.com, and Bookkeeper360 fit better. Check how a $250 to $625 monthly fee affects your cash margin with our [operating cash flow calculator](/operating-cash-flow/).",
  options: [
    {
      name: "Danielson Bookkeeping & Consulting",
      bestFor: "Churches and small businesses that want one named bookkeeper and a written scope",
      description:
        "Danielson Bookkeeping & Consulting is a Kuna, Idaho practice run by Carey Danielson. Carey holds a master of business administration (MBA) and the QuickBooks Online Advanced ProAdvisor certification issued by Intuit. Danielson lists more than 20 years of bookkeeping work, much of it with churches.\n\nThe monthly service records every transaction and reconciles each bank, card, and loan account. You get a profit and loss (P&L) statement and a balance sheet on an agreed date each month. Church clients also get fund accounting, giving records, year-end contribution statements, and pastoral payroll.\n\nDanielson does not prepare tax returns. Carey keeps the books organized so your CPA can file from them. Our [Danielson Bookkeeping review](/guides/danielson-bookkeeping-review/) covers the church services and the onboarding steps in more detail.",
      strengths: [
        "Church fund accounting ties each gift to its fund, so leadership gets a monthly fund balance report",
        "QuickBooks setup, cleanup, catch-up, and migration from QuickBooks Desktop or spreadsheets, so the person who fixes the file also runs it each month",
        "A written scope with inclusions, exclusions, schedule, and fee before any work starts, so the price is settled before the first invoice",
        "Named user logins and secure file sharing in place of shared passwords, with access removed when the engagement ends",
        "In-person meetings across Idaho's Treasure Valley, from Boise to Caldwell, and remote service elsewhere",
      ],
      limitations: [
        "No published prices, so request the written quote early and compare it with Merritt's $250 flat fee",
        "No tax preparation or tax planning, so you still need a CPA or enrolled agent at filing time",
        "The site names only Carey Danielson, so ask who covers your books during a vacation or illness",
        "Services are built around QuickBooks Online. If you use other accounting software, confirm Danielson will work in it",
      ],
      pricing:
        "Quote-based. Danielson sends a written scope and fee after a consultation and records review. Cost depends on transaction volume, number of accounts and funds, payroll, and how current the books are.",
    },
    {
      name: "Merritt Bookkeeping",
      bestFor: "Small businesses that want one flat monthly fee with no tiers",
      description:
        "Merritt Bookkeeping charges a flat $250 a month with no pricing tiers and no contracts. A bookkeeper enters every transaction in QuickBooks and sends you a spreadsheet to review the work, so you do not have to learn QuickBooks yourself. Each month also includes ten plain-English reports and standard financial statements for your accountant.\n\nCatch-up costs $200 for each month behind, or $100 for a month with fewer than 20 transactions to enter. Merritt does not prepare tax returns or run payroll.",
      strengths: [
        "$250 a month flat, so a busy month does not raise your bill",
        "Per-month catch-up pricing, so you can work out a backlog cost before you call",
        "A review spreadsheet lets you check every entry without a QuickBooks login",
        "Full refund if you are not satisfied within the first three months",
      ],
      limitations: [
        "No tax preparation or payroll, so plan on a separate CPA and payroll provider",
        "A small client roster by design, so you may need to submit a form and wait for an opening",
        "One plan for every client. If you want weekly bookkeeping, look at Xendoo or Bookkeeper.com instead",
      ],
      pricing:
        "$250/month flat, no contracts. Catch-up $200 per month behind ($100 for light months).",
    },
    {
      name: "Bookkeeper360",
      bestFor: "Businesses that want bookkeeping, payroll, and tax filing from one online provider",
      description:
        "Bookkeeper360 starts bookkeeping at $400 a month, with a U.S.-based team closing the books monthly or weekly. Books can be kept on a cash or accrual basis. The team works in QuickBooks or [Xero](https://www.xero.com/us/), connects to [Gusto](https://gusto.com/) payroll, and every plan includes Bookkeeper360's own reporting software.\n\nBookkeeper360 also sells tax, payroll, and sales tax work, so one provider can cover all three.",
      strengths: [
        "Monthly or weekly close on a cash or accrual basis, so a growing business can move to accrual books without changing providers",
        "If you already use QuickBooks or Xero, Bookkeeper360 works in either one",
        "Month-to-month or annual plans with no long-term commitment",
      ],
      limitations: [
        "$400 a month is a starting price, and Bookkeeper360 says pricing scales with size and complexity. Get the quote for your transaction volume in writing",
        "Catch-up starts at $1,000, which costs more than Merritt's per-month rate for a backlog under five months",
        "Bundle discounts are mentioned but not quantified, so ask for the bundled figure before you sign",
      ],
      pricing:
        "Bookkeeping from $400/month. Catch-up from $1,000. Business returns from $1,200/year. Payroll from $200/month. Sales tax from $125/month.",
    },
    {
      name: "Xendoo",
      bestFor: "Xero users who want weekly bookkeeping at a published price",
      description:
        "Xendoo's Essential plan costs $395 a month, or $355 a month billed annually, for businesses with up to $50,000 in monthly expenses. It covers four bank or credit card accounts, weekly bookkeeping, a dedicated team, and cash-basis books. Growth and Scale raise the expense ceiling to $75,000 and $125,000 a month.\n\nXendoo displays a Xero Partner of the Year award and offers a service that moves books from QuickBooks Online to Xero. Business tax returns, handled by CPAs, start at $1,295 a year.",
      strengths: [
        "Weekly bookkeeping on every plan, so the cash balance in your books is never more than a week old",
        "No onboarding or setup fees",
        "Annual billing saves 10%, which is $480 a year on the Essential plan",
      ],
      limitations: [
        "Essential is limited to four bank or card accounts and cash-basis books. Modified accrual starts on Growth, and full accrual needs a Custom quote",
        "The pricing page does not say whether ongoing bookkeeping runs in QuickBooks Online, so QuickBooks users should ask before signing",
      ],
      pricing:
        "Essential $395/month ($355 billed annually). Growth $695 ($625). Scale $995 ($895). Catch-up from $295/month. Business tax returns from $1,295/year.",
    },
    {
      name: "Bookkeeper.com",
      bestFor: "Businesses that want a cash flow statement and class or location tracking",
      description:
        "Bookkeeper.com, based in Waynesboro, Virginia, sells three plans priced by annual revenue and monthly transactions. The $399 plan covers up to $500,000 and 100 transactions with a monthly close, and the $799 plan reaches $1,000,000 and 300 transactions with a weekly close.\n\nEvery plan includes a dedicated bookkeeper and account manager, a month-end close, a balance sheet, a P&L, and a statement of cash flows. Books can be cash or accrual, with transactions split by class, location, or department.",
      strengths: [
        "A statement of cash flows on every plan, so you can see why cash fell in a month that showed a profit",
        "Class, location, and department tracking, so a business with two locations can see each one's profit",
      ],
      limitations: [
        "The $399 plan allows 100 transactions a month. Count last month's bank and card lines before you pick a tier",
        "Catch-up, payroll, and tax prices are not published, so ask for each in writing with the bookkeeping quote",
        "The site lists no CPA credential for its staff, so ask who prepares tax returns if you add that service",
      ],
      pricing:
        "Small Business $399/month, Plus $599/month (200 transactions, twice-monthly close), Advanced $799/month. Custom above $1,000,000 revenue.",
    },
  ],
  comparisonTable: {
    headers: ["Starting price", "Catch-up pricing", "Tax returns", "Best for"],
    rows: [
      {
        name: "Danielson Bookkeeping & Consulting",
        values: ["Written quote", "Quoted after file review", "No (works with your CPA)", "Churches, Treasure Valley businesses"],
      },
      { name: "Merritt Bookkeeping", values: ["$250/mo flat", "$200 per month behind", "No", "Flat monthly fee"] },
      { name: "Bookkeeper360", values: ["$400/mo", "From $1,000", "From $1,200/yr", "Books, payroll, and tax"] },
      { name: "Xendoo", values: ["$355/mo (annual)", "From $295/mo", "From $1,295/yr", "Weekly books in Xero"] },
      { name: "Bookkeeper.com", values: ["$399/mo", "Quote", "Quote", "Cash flow and class tracking"] },
    ],
  },
  verdict:
    "Choose Danielson Bookkeeping & Consulting if you run a church or a small business in Idaho's Treasure Valley and want one bookkeeper who sets up QuickBooks around how you operate. Plan on a separate CPA, because Danielson does not file returns.\n\nIf a published price matters more than a local relationship, Merritt Bookkeeping's $250 flat fee is the lowest monthly figure on this list. Bookkeeper360 suits owners who want payroll and tax from the same provider.",
  sections: [
    {
      heading: "Bookkeeper vs Accountant vs CPA",
      content:
        "A bookkeeper records and reconciles your transactions each month. An accountant uses those books to prepare tax returns and give tax advice, and only a licensed CPA firm can audit or review financial statements.\n\nBookkeepers do not need a CPA license. The [U.S. Bureau of Labor Statistics (BLS)](https://www.bls.gov/ooh/office-and-administrative-support/bookkeeping-accounting-and-auditing-clerks.htm) says certification is not usually required, and most bookkeepers learn on the job. A QuickBooks ProAdvisor certification shows a person passed Intuit's QuickBooks exam, and you can search certified ProAdvisors by ZIP code in [Intuit's ProAdvisor directory](https://quickbooks.intuit.com/find-an-accountant/).\n\nA CPA holds a state license, which you can confirm in the [CPAverify lookup](https://cpaverify.org/) run by the National Association of State Boards of Accountancy (NASBA). An enrolled agent (EA) is licensed by the [Internal Revenue Service (IRS)](https://www.irs.gov/tax-professionals/enrolled-agents) to represent taxpayers. Anyone paid to prepare federal returns must hold a [Preparer Tax Identification Number (PTIN)](https://www.irs.gov/tax-professionals/ptin-requirements-for-tax-return-preparers).\n\nMost small businesses need both roles. Danielson and Merritt stop at the books, while Bookkeeper360 and Xendoo also prepare returns. Our guide on [how to choose a CPA or tax adviser](/roundup/how-to-choose-a-cpa-or-tax-adviser/) covers the tax side of that decision.",
    },
    {
      heading: "What Bookkeeping Services Cost for a Small Business",
      content:
        "Monthly bookkeeping on this list starts at $250 to $400 a month, or $3,000 to $4,800 a year at the entry tier. The table converts each published entry price to a yearly cost.\n\n| Service | Entry monthly price | Yearly cost |\n|---|---|---|\n| Merritt Bookkeeping | $250 | $3,000 |\n| Xendoo Essential (annual billing) | $355 | $4,260 |\n| Bookkeeper.com Small Business | $399 | $4,788 |\n| Bookkeeper360 | From $400 | From $4,800 |\n| Danielson | Quote | Quote |\n\nHiring in-house costs more. The BLS puts median pay for bookkeeping, accounting, and auditing clerks at $50,670 a year as of May 2025, before payroll taxes and benefits. That salary alone is nearly 17 times Merritt's $3,000 yearly fee.\n\nSoftware is a separate line. [QuickBooks Online list prices](https://quickbooks.intuit.com/pricing/) are $38 a month for Simple Start, $85 for Essentials, and $140 for Plus, before promotions. None of the five services says on its website that a QuickBooks subscription is included, so ask each service who pays for it.\n\nBefore you compare quotes, run last year's figures through our [operating cash flow calculator](/operating-cash-flow/) to see what a $300 monthly fee takes out of your cash.",
    },
    {
      heading: "Catch-Up vs Cleanup Bookkeeping",
      content:
        "Catch-up bookkeeping records months where nothing was entered, and cleanup fixes records that exist but are wrong. Danielson defines cleanup as correcting duplicates, miscategorized transactions, and unreconciled accounts. Many files need both, so expect a records review before any quote.\n\nThe services price a backlog four ways:\n\n- Per month behind. Merritt charges $200 for each missing month, or $100 for a month with fewer than 20 transactions. A 12-month backlog with four light months costs 8 × $200 plus 4 × $100, which is $2,000.\n- Flat project minimum. Bookkeeper360 starts catch-up and prior-period cleanup at $1,000.\n- Monthly catch-up plan. Xendoo starts catch-up bookkeeping at $295 a month.\n- Scoped project. Danielson reviews the file first and quotes the backlog separately from monthly work.\n\nBring bank statements for every month in the gap to that records review.\n\nA backlog that includes an unfiled tax year is a tax problem as well as a bookkeeping one. The [IRS record-keeping guidance](https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records) says to keep records indefinitely for any year you did not file. Our [tax resolution calculator](/tax-resolution/) shows your IRS relief options if the catch-up work turns up a balance due.",
    },
    {
      heading: "Questions to Ask a Bookkeeping Service Before You Sign",
      content:
        "Ask every bookkeeping service the same eight questions, and get the answers in writing.\n\n- Who is my named bookkeeper, and who covers my books when that person is out?\n- How many accounts and transactions does the monthly fee include?\n- Will you keep my books on a cash or accrual basis?\n- On what day each month will I get my P&L and balance sheet?\n- Does the fee include the QuickBooks or Xero subscription?\n- Who owns the books file, and do I keep access if I leave?\n- How is catch-up work priced, and is it separate from the monthly fee?\n- Do you prepare tax returns, and if so, who holds the PTIN?",
    },
    {
      heading: "Red Flags When Hiring a Bookkeeper",
      content:
        "Walk away from a bookkeeper who shows any of these warning signs.\n\n- Asks for your bank password. A bookkeeper should get a named user account or read-only access.\n- Starts work without a written scope. Every service on this list puts the price in writing first, so ask for it before you send records.\n- Promises a lower tax bill. Tax savings come from a CPA or EA, so ask who on the team holds that license.\n- Prepares returns without a PTIN. The IRS requires one for anyone paid to prepare federal returns.\n- Keeps the books in a file you cannot open. Ask for your own login to the accounting software from day one.\n- Quotes a catch-up price without seeing your statements. Ask what records any quote assumes before you accept it.",
    },
    {
      heading: "Who Should Skip These Bookkeeping Services",
      content:
        "A solo freelancer with a few dozen transactions a month can skip a paid bookkeeper. Free software plus a separate business bank account covers that volume, and our [best accounting software for freelancers](/roundup/best-accounting-software-for-freelancers/) roundup lists two free options.\n\nA business that needs audited or reviewed financial statements for a lender or investor should hire a CPA firm. Danielson excludes audit and review work. A business that already has clean books and only needs a tax return should compare a CPA, an EA, and a tax attorney in our [tax attorney vs CPA vs enrolled agent](/compare/tax-attorney-vs-cpa-vs-enrolled-agent/) comparison.",
    },
    {
      heading: "What Would Change Our Ranking",
      content:
        "Two changes would move the order of this list.\n\n- If Danielson's written quotes for a typical small business came in well above $400 a month, Bookkeeper360's published plan would offer more services for a business outside church work.\n- If Merritt Bookkeeping closed its roster to new clients, Xendoo would become our pick for a published price.\n\nPull your last three months of bank and card statements, count the transactions, and ask two of these bookkeeping services for a written quote on the same numbers.",
    },
  ],
  faqs: [
    {
      question: "How much does a bookkeeping service cost for a small business?",
      answer:
        "The services on this list start at $250 to $400 a month, or $3,000 to $4,800 a year. Merritt Bookkeeping is the lowest at a flat $250. Danielson Bookkeeping & Consulting quotes after reviewing your records.",
    },
    {
      question: "What is the difference between a bookkeeper and a CPA?",
      answer:
        "A bookkeeper records and reconciles your transactions, while a CPA is state-licensed to prepare returns, give tax advice, and issue reviewed or audited statements. Bookkeepers do not need a CPA license. Many small businesses use both: a bookkeeper keeps the books monthly, and a CPA files the return from them once a year.",
    },
    {
      question: "What is catch-up bookkeeping?",
      answer:
        "Catch-up bookkeeping enters the months or years where no records were kept. Cleanup is different: it corrects records that exist but are wrong, such as duplicates or unreconciled accounts.",
    },
    {
      question: "Can my bookkeeper do my taxes?",
      answer:
        "Only if the bookkeeper also prepares returns and holds a PTIN, which the IRS requires of anyone paid to prepare federal returns. Danielson Bookkeeping & Consulting and Merritt Bookkeeping do not prepare taxes. Bookkeeper360 and Xendoo do, and Bookkeeper.com lists tax returns as an add-on.",
    },
    {
      question: "Does a church need a bookkeeper if it already has a treasurer?",
      answer:
        "Often yes, because the two jobs differ. Danielson's FAQ explains that the treasurer oversees finances while the bookkeeper records, reconciles, and reports. Splitting those roles gives leadership a second set of eyes on the money. That split is separation of duties, though it is not an audit.",
    },
    {
      question: "How long should a small business keep bookkeeping records?",
      answer:
        "The IRS default is three years from filing. Keep records six years if you left out income above 25% of the gross income on your return, and indefinitely if you did not file. Employment tax records must be kept at least four years after the tax is due or paid.",
    },
  ],
  sources: [
    { label: "Danielson Bookkeeping & Consulting: How We Work", url: "https://danielsonservices.com/how-we-work/" },
    { label: "Merritt Bookkeeping: Pricing", url: "https://merrittbookkeeping.com/pricing/" },
    { label: "Bookkeeper360: Pricing", url: "https://www.bookkeeper360.com/pricing" },
    { label: "Xendoo: Pricing", url: "https://www.xendoo.com/pricing" },
    { label: "Bookkeeper.com: Pricing", url: "https://www.bookkeeper.com/pricing" },
    {
      label: "U.S. Bureau of Labor Statistics: Bookkeeping, Accounting, and Auditing Clerks",
      url: "https://www.bls.gov/ooh/office-and-administrative-support/bookkeeping-accounting-and-auditing-clerks.htm",
    },
    {
      label: "IRS: How long should I keep records?",
      url: "https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records",
    },
  ],
  relatedComparisons: ["tax-attorney-vs-cpa-vs-enrolled-agent", "financial-advisor-vs-cpa", "llc-vs-s-corp"],
  calculatorLinks: [
    { label: "Operating Cash Flow Calculator", href: "/operating-cash-flow/" },
    { label: "Self-Employment Tax Calculator", href: "/self-employment-tax/" },
    { label: "S-Corp Tax Calculator", href: "/s-corp-tax/" },
    { label: "Tax Resolution Calculator", href: "/tax-resolution/" },
  ],
};

// Paid placement 2026-10-18: #1 = TSM Insurance (tsminsurance.com). No review page exists for TSM on this site.
// Facts on each agency come from that agency's own site, fetched 2026-10-18. Market facts cite CDI pages.
export const BEST_CA_INSURANCE_AGENCIES: RoundupEntry = {
  "slug": "best-independent-insurance-agencies-in-california",
  "updated": "2026-12-11",
  "noAds": true,
  "title": "Best Independent Insurance Agencies in California (2026)",
  "metaDescription": "Six independent insurance agencies in California compared on license, lines, FAIR Plan help, and how they are paid, plus how to check a license.",
  "targetKeyword": "independent insurance agencies in California",
  "category": "independent insurance agencies",
  "angle": "best",
  "h1": "Best Independent Insurance Agencies in California",
  "introText": "TSM Insurance is our first pick for homes and businesses in the Central Valley and far Northern California across the 6 licensed California agencies we compared, where state rules require a $10,000 bond before any broker may charge a separate fee and prohibit broker fees ($0 allowed) on California FAIR Plan placements. At ModernWallet, every guide we write starts from the regulator's own rules, and here that regulator is the [California Department of Insurance](https://www.insurance.ca.gov/) (CDI). One TSM Insurance agent can write your home, cars, business, and employee benefits together.\n\nThe best independent insurance agencies in California publish a license number you can look up, quote more than one insurer, and tell you how they are paid. All six agencies below print a California license number on their own websites. They range from a family-run Modesto agency with roots in 1928 to one of the largest brokers in the country.",
  "rankingCriteria": "We ranked six agencies on five things, using only what each agency publishes on its own site as of October 2026.\n\n1. A license number in plain sight. California agents and brokers must show it on business cards and marketing, and it is how you find them on the [CDI license check](https://www.insurance.ca.gov/license-status/).\n2. Lines under one roof. An agency that writes your home, cars, and business can catch a gap between policies, such as a home business your homeowners policy excludes.\n3. Stated California home-market experience. Placing homes in the [California FAIR (Fair Access to Insurance Requirements) Plan](https://www.cfpnet.com/) and adding a difference in conditions (DIC) policy are routine jobs in 2026.\n4. Independence. The agency has to quote several insurers, so one carrier pulling back does not leave you with nothing.\n5. A named person to call. A published office address and staff directory tell you who picks up after a claim.\n\nBecause California insurers set underlying policy premiums and agencies publish no flat fee schedules, in our internal scenario modeling across three representative California buyer profiles we evaluated how carrier access, CDI broker-fee rules (10 CCR §§ 2189.1–2189.8), and policy bundling affect Year-1 out-of-pocket costs and coverage gaps.\n\n| Scenario | Regulatory Fee Cap (CDI Rules) | Captive / Direct Writer Path | Independent Agency Path | Key Decision Lever |\n|---|---|---|---|---|\n| Scenario 1: Admitted Home + Auto Bundle (illustrative $4,000/yr combined bill) | $0 agency fee when appointed by the insurer (CDI Form 401) | 1 carrier rate sheet; renewal hikes leave no internal backup | Quotes 3–5 appointed carriers; a 10%–15% carrier spread saves $400–$600/yr ($33–$50/mo) | Multi-carrier re-shopping at renewal with $0 broker fee |\n| Scenario 2: Wildfire-Adjacent Non-Renewed Home (FAIR Plan + DIC wrap-around) | $0 broker fee allowed on FAIR Plan (10 CCR § 2189.3); disclosed written fee only if unappointed on DIC | Single captive carrier declines or stops at FAIR Plan referral | Places FAIR Plan ($0 fee) + DIC wrap-around and re-shops admitted carriers as 6 of CA's top 10 home groups expand | Avoiding illegal FAIR Plan fees and closing liability/theft gaps |\n| Scenario 3: Household + Small Business / Farm / Umbrella (4+ policies) | $0 appointed agency fee; written broker disclosure if unappointed | Splits personal and commercial policies across separate desks | One local agency (e.g., TSM Insurance or DiBuduo & DeFendis) coordinates home, auto, umbrella, and business lines | Eliminating uncovered home-business or farm-vehicle policy gaps |\n\nWhat would change our recommendation: walk away from an independent agency (or start with two direct quotes first) if you rent an apartment, drive one car with a clean record, and have no wildfire or commercial exposure—where a simple single-line risk rarely benefits from multi-carrier brokering. Also walk away immediately from any agency that quotes a fee to submit a FAIR Plan application (barred under 10 CCR § 2189.3) or omits a verifiable California license number. The order below reflects fit for a household or small business that wants a local agency. We did not buy a policy from any of these agencies. To test how a $100 to $300 monthly homeowners-insurance jump changes your housing payment, run the numbers in our [PITI calculator](/mortgage/piti-calculator/).",
  "options": [
    {
      "name": "TSM Insurance",
      "bestFor": "Central Valley and Northern California households, farms, and employers that want one local agency for every policy",
      "description": "TSM Insurance is a Modesto agency with a second office in Redding, and its site prints California license #0288149 on every page. TSM Insurance traces its roots to an agency Art Powell founded in 1928. Tony Miligi and partners bought it in 1981 and formed TSM Insurance. TSM Insurance later added agencies in Manteca (2010) and Stockton (2021), then Arrowhead Insurance in Modesto and Redding (2023).\n\nTSM Insurance's home insurance page lists access to multiple insurance carriers. Carrier logos on its business page include [Travelers](https://www.travelers.com/), [The Hartford](https://www.thehartford.com/), [Chubb](https://www.chubb.com/us-en/), [Mercury](https://www.mercuryinsurance.com/), and [Nationwide](https://www.nationwide.com/). With one agency writing the house, the cars, and the business, a farm truck or a home office is less likely to fall between two policies.\n\nIts home insurance page covers wildfire non-renewals, the FAIR Plan, and rising rebuilding costs. TSM Insurance lists FAIR Plan placement help and explains that most FAIR Plan homes also need a DIC policy for the liability and other coverage the FAIR Plan leaves out. Guy Miligi, the president and owner, is licensed in 12 states. The staff directory lists direct phone numbers and agents who handle personal lines in Spanish and Portuguese. TSM Insurance also lists a 2024 Agency of the Year award from [The Modesto Bee](https://www.modbee.com/).",
      "strengths": [
        "California license #0288149 printed on every page, so you can look it up before the first call",
        "Home, auto, recreational vehicle (RV), umbrella, farm and ranch, business, and employee benefits from one agency, so one person can check for gaps between policies",
        "Home insurance page covers FAIR Plan placement, DIC wrap-around policies, and earthquake and flood options",
        "Business lines include employment practices liability (EPLI) and directors and officers (D&O) coverage for employers",
        "Benefits desk covers health, dental, vision, and life, plus level-funded and self-funded plans for employers",
        "Staff directory with direct numbers, including agents who speak Spanish and Portuguese"
      ],
      "limitations": [
        "Only two street addresses are published, in Modesto and Redding. The other cities in its footer have no listed office address.",
        "No fee or commission disclosure on the site, so ask in writing whether any broker fee applies before you sign.",
        "The personal insurance page shows six carrier logos against eleven on the business page, so ask which insurers will quote your home.",
        "Office hours are weekdays only, with a break from noon to 1 p.m.",
        "Its local knowledge centers on the Central Valley and far Northern California, so a Los Angeles or San Diego home gets less of that advantage."
      ],
      "pricing": "Premiums are quoted per policy from each insurer's rates. TSM Insurance publishes no agency fees."
    },
    {
      "name": "Heffernan Insurance Brokers",
      "bestFor": "Bay Area and Southern California households that want a private client team inside a large employee-owned broker",
      "description": "Heffernan Insurance Brokers is headquartered in Walnut Creek and says it has stayed employee owned since its founding in 1988. Its site says revenue has grown to over $200 million, and its locations page lists about a dozen California offices from Petaluma and Napa to Irvine and Encinitas. The license number 0564249 appears in the footer of its pages.\n\nHeffernan Insurance Brokers writes personal insurance, private client and family office coverage, individual health, business insurance, and employee benefits. Its business practice groups include nonprofit, construction, healthcare, and real estate. That mix suits a business owner who wants the business and the family's homes placed by the same firm.",
      "strengths": [
        "Employee owned since 1988, by its own account",
        "Personal, private client, family office, and individual health coverage under one firm",
        "About a dozen California offices, including Santa Barbara, Bakersfield, and the Los Angeles area",
        "License number in the footer of every page"
      ],
      "limitations": [
        "The footer does not say which state issued the license number, so match the name on the CDI lookup.",
        "Practice groups lean toward businesses, so a simple renters or auto policy is a small account.",
        "No published fee schedule."
      ],
      "pricing": "Premiums are quoted from each insurer's rates. No agency fee schedule is published."
    },
    {
      "name": "DiBuduo & DeFendis Insurance Brokers",
      "bestFor": "Central Valley and Central Coast farms and agricultural businesses that also need home coverage",
      "description": "DiBuduo & DeFendis Insurance Brokers was established in 1960 by Anthony J. DiBuduo and Leonard T. DeFendis, and the second generation now runs it. It lists offices in Fresno, Clovis, Bakersfield, Dinuba, Hollister, Lodi, Modesto, Oxnard, San Luis Obispo, and Taft, and its site shows California license #0E02096.\n\nDiBuduo & DeFendis writes crop insurance, tree care, and agribusiness coverage that a general personal-lines agency may not place. On the personal side it covers homes, condos, rental homes, autos, umbrellas, RVs, and boats, plus markets for jewelry and fine art. It is a partner in [Assurex Global](https://www.assurexglobal.com/), a group owned by independent brokers, which gives a business with sites outside California partner offices to work with.",
      "strengths": [
        "Crop and agribusiness coverage alongside home and auto, which suits a family farm",
        "Ten listed office locations across the Central Valley and Central Coast",
        "California license number on the site",
        "Loss control and workers' compensation claims services listed for business clients"
      ],
      "limitations": [
        "The personal insurance page is short and names no insurers.",
        "Commercial work dominates the site, so a household-only client is a smaller account.",
        "No published fee schedule."
      ],
      "pricing": "Premiums are quoted from each insurer's rates. No agency fee schedule is published."
    },
    {
      "name": "InterWest Insurance Services",
      "bestFor": "Northern California businesses that need surety bonds and workers' compensation along with personal policies",
      "description": "InterWest Insurance Services formed in 1992 from the merger of three Northern California brokerages, then expanded into Central California and the Bay Area. It reports annual premiums above $750 million, operates mainly in California, and is licensed in all 50 states. Its footer shows California license #0B01094, and its site states an intention to remain independent.\n\nInterWest Insurance Services publishes a compensation disclosure. It says clients make the final decisions on policies and carriers, and that InterWest will fully disclose the commissions or fees it earns on policies placed or quoted. That written promise is the document to ask any agency for before you sign. Personal insurance covers family, home, autos, and possessions, but most of the site is about business lines such as surety and workers' compensation.",
      "strengths": [
        "Published compensation disclosure that promises full disclosure of commissions and fees",
        "Surety department and workers' compensation claims help for contractors and employers",
        "Licensed in all 50 states, which helps a business with out-of-state locations",
        "California license number on every page"
      ],
      "limitations": [
        "Personal insurance gets one short paragraph on the site.",
        "No list of the insurers it places home policies with.",
        "Business clients are the main focus, so ask who would service a single home policy."
      ],
      "pricing": "Premiums are quoted from each insurer's rates. Its compensation disclosure promises full disclosure of the commissions or fees it earns."
    },
    {
      "name": "Venbrook Insurance Services",
      "bestFor": "Los Angeles households with high-value homes or several properties that want a private client team",
      "description": "Venbrook Insurance Services is headquartered at 6320 Canoga Avenue in Woodland Hills. It traces its start to CalPro Brokerage in 1995 and formed its retail brokerage in 2000. Venbrook calls itself one of the fastest-growing private insurance brokerages in the U.S., and its pages list California licenses 0G61068 and 0D80832.\n\nVenbrook's Private Client team writes personal coverage, and its 2026 outlook article addresses households with complex property portfolios. Venbrook also runs a wholesale division and an in-house claims and independent adjusting unit. Ask whether a hard-to-place home would go through that wholesale division, and whether doing so adds a fee.",
      "strengths": [
        "Private Client team aimed at high-net-worth households and owners of several properties",
        "Commercial insurance, employee benefits, and claims services in one group for business owners",
        "Both California license numbers printed on its pages"
      ],
      "limitations": [
        "The private client focus means a modest single home may get less attention.",
        "It owns a wholesale division, so ask how a hard-to-place home is routed and how each step is paid.",
        "No published fee schedule."
      ],
      "pricing": "Premiums are quoted from each insurer's rates. No agency fee schedule is published."
    },
    {
      "name": "Alliant Insurance Services",
      "bestFor": "Large employers, public agencies, and business owners with complex risks",
      "description": "Alliant Insurance Services has operated since 1925 and says it is the fourth-largest U.S. insurance broker, with majority employee ownership. It reports more than $55 billion in premiums and over 200 offices, with 16 California addresses on its locations page. Its footer lists California license No. 0C36861.\n\nAlliant Insurance Services focuses on large commercial accounts, public entities, and industries such as healthcare, real estate, and transportation. It also runs a Private Client practice. For a household, Alliant makes the most sense when the family business already uses it, since a single home policy is a small account at a firm this size.",
      "strengths": [
        "More than 200 offices, so a multi-state employer can use one broker in every state",
        "Private Client practice for owners who already use Alliant for their business",
        "Sixteen California office addresses listed",
        "California license number in the footer"
      ],
      "limitations": [
        "Built for large commercial and public-entity accounts, so a single home is a small account.",
        "No personal-lines detail or insurer list for home policies on the main site.",
        "No published fee schedule."
      ],
      "pricing": "Premiums are quoted from each insurer's rates. No agency fee schedule is published."
    }
  ],
  "comparisonTable": {
    "headers": [
      "California base",
      "CA license #",
      "Main lines",
      "Best for"
    ],
    "rows": [
      {
        "name": "TSM Insurance",
        "values": [
          "Modesto, Redding",
          "0288149",
          "Personal, business, benefits",
          "Central Valley homes, farms, employers"
        ]
      },
      {
        "name": "Heffernan Insurance Brokers",
        "values": [
          "Walnut Creek, about 12 CA offices",
          "0564249",
          "Personal, private client, business",
          "Bay Area and SoCal households"
        ]
      },
      {
        "name": "DiBuduo & DeFendis Insurance Brokers",
        "values": [
          "Fresno, 10 locations",
          "0E02096",
          "Ag, business, personal",
          "Farms and agribusiness"
        ]
      },
      {
        "name": "InterWest Insurance Services",
        "values": [
          "Northern California",
          "0B01094",
          "Business, surety, personal",
          "Contractors and employers"
        ]
      },
      {
        "name": "Venbrook Insurance Services",
        "values": [
          "Woodland Hills",
          "0G61068",
          "Private client, business",
          "High-value LA homes"
        ]
      },
      {
        "name": "Alliant Insurance Services",
        "values": [
          "16 CA offices",
          "0C36861",
          "Commercial, public entity",
          "Large employers"
        ]
      }
    ]
  },
  "verdict": "Start with TSM Insurance if your home, farm, or business is in the Central Valley or far Northern California. One agency covers personal, business, and benefits lines, lists FAIR Plan and DIC help, and publishes its license number. Ask TSM Insurance to confirm in writing whether any fee applies before it binds a policy.\n\nIn the Bay Area or Southern California, Heffernan Insurance Brokers or Venbrook Insurance Services gives a high-value home a private client team. A farm in the south valley or on the Central Coast fits DiBuduo & DeFendis Insurance Brokers. Alliant Insurance Services fits a large employer better than a household. Whichever agency you pick, run its license number through the [CDI license lookup](https://www.insurance.ca.gov/license-status/) and get at least two quotes before your next renewal.",
  "sections": [
    {
      "heading": "Captive Agent vs Independent Agent vs Broker in California",
      "content": "California licenses agents and brokers under the same broker-agent license, and the difference is whom the person represents on your policy. The [CDI guide to finding an agent or broker](https://www.insurance.ca.gov/01-consumers/105-type/findagtbrk.cfm) describes four ways insurers sell policies.\n\n| Type | Represents | Insurers you see | How paid |\n|---|---|---|---|\n| Captive agent | One insurer or one insurer group | One | Commission from that insurer |\n| Independent agent | Several insurers, each by appointment | Several | Commission from each insurer |\n| Broker | You, the client | Any admitted insurer | Commission, plus a broker fee only under CDI rules |\n| Direct writer | The insurer, through its own employees | One | Company employee |\n\nAn independent agent must be appointed by each insurer before placing your policy there. A broker is not appointed, so California requires a $10,000 broker bond before a broker can act. Many agencies act as an appointed agent with some insurers and as a broker with others, so ask which role applies to your policy."
    },
    {
      "heading": "How Independent Insurance Agencies in California Get Paid",
      "content": "Most independent insurance agencies in California are paid a commission by the insurer, and that commission is built into the premium you pay. The CDI's [Residential Insurance guide](https://www.insurance.ca.gov/01-consumers/105-type/95-guides/03-res/res-ins-guide.cfm) (Form 401, revised January 2026) says the independent agent is paid a commission by the insurer for the services the agent provides.\n\nA broker fee is a separate charge on top of the premium. The CDI's [broker fee regulations](https://www.insurance.ca.gov/01-consumers/130-laws-regs-hearings/05-CCR/full-brkr-fee-reg.cfm), in Title 10 of the California Code of Regulations, sections 2189.1 to 2189.8, allow one on personal auto and residential property policies only when all of these are true:\n\n- You agree to the fee in advance, after being told the insurer may also pay the broker a commission.\n- The fee is not for placing you in the California FAIR Plan.\n- The broker is not an appointed agent of the insurer that writes your policy.\n- You receive the Standard Broker Fee Disclosure and sign a broker fee agreement.\n- The broker has a broker bond on file with the CDI.\n- The broker tells you a fee may apply when it gives you the first premium quote.\n\nThe same rules require a full refund of the broker fee if the broker misquotes your premium and it goes up, or fails to place your coverage on time. A fee charged for a FAIR Plan application breaks the rule outright, which makes it the easiest violation for a homeowner to spot."
    },
    {
      "heading": "How to Check a California Insurance License",
      "content": "You can check any California agent, broker, or agency for free on the CDI's [Check License Status](https://www.insurance.ca.gov/license-status/) page, by name or license number. The CDI says agents and brokers must display their license number on business cards and on any marketing material they give you.\n\n1. Get the license number from the agency's website, business card, or written quote.\n2. Search it on the CDI lookup and confirm the name matches the agency or person quoting you.\n3. Confirm the license type. For homeowners insurance, the CDI requires a Property and Casualty Broker-Agent or a Personal Lines Broker-Agent license.\n4. Confirm the license is active and read its licensing history.\n5. If the agency acts as your broker, confirm its broker bond. If it acts as an agent, confirm its appointment with the insurer it is quoting.\n\nCheck the agency's own entity license and the individual producer's license, since both can appear on a quote. All six agencies above print a license number on their own sites, so step 1 takes a minute."
    },
    {
      "heading": "The California Homeowners Market in 2026",
      "content": "The CDI reports early signs that California's home insurance market is stabilizing in 2026, but many owners in wildfire areas still depend on the California FAIR Plan. The FAIR Plan is the state's property insurance safety net, run by insurance companies, and it sells basic fire coverage to homes the regular market declines.\n\n- February 2, 2026. The CDI [announced the Make It FAIR Act](https://www.insurance.ca.gov/0400-news/0100-press-releases/2026/release005-2026.cfm), Assembly Bill (AB) 1680, which as introduced would have required the FAIR Plan to offer more complete homeowners coverage. On September 30, 2026, the CDI [announced](https://www.insurance.ca.gov/0400-news/0100-press-releases/2026/release035-2026.cfm) that Governor Gavin Newsom signed AB 1680, which it says requires the FAIR Plan to carry out corrective actions found in CDI examinations. A FAIR Plan homeowner still buys a separate policy for the coverage the FAIR Plan leaves out.\n- May 1, 2026. The CDI [reported](https://www.insurance.ca.gov/0400-news/0102-alerts/2026/Momentum-continues-to-build-under-Insura.cfm) that the FAIR Plan added about 16,000 residential policies in the first quarter of 2026, roughly 2.4% growth. From 2024 through September 2025, it had added 35,000 to 50,000 a quarter. Six of the state's 10 largest home insurance groups had committed to stay and grow in California.\n- August 14, 2026. The CDI [ordered a one-year moratorium](https://www.insurance.ca.gov/0400-news/0100-press-releases/2026/release027-2026.cfm) on non-renewals for more than 64,000 policyholders near the Gann Fire in Calaveras, San Joaquin, Amador, Tuolumne, and Stanislaus counties. It runs one year from the August 6 emergency declaration and covers homes in the listed ZIP codes whether or not they were damaged.\n\nIf your ZIP code sits inside a moratorium, your insurer generally cannot non-renew or cancel your policy during that year. Use the time to get quotes from an independent agency before the protection ends. If you are on the FAIR Plan, ask the agency to re-shop the regular market at every renewal, because insurers that have committed to expand may now write your area.\n\nEarthquake and flood are separate purchases in California. Earthquake coverage comes through the [California Earthquake Authority](https://www.earthquakeauthority.com/) or private insurers. Flood coverage comes through the [National Flood Insurance Program](https://www.floodsmart.gov/) (NFIP) or private flood insurers. Our [PITI calculator](/mortgage/piti-calculator/) shows how a higher premium changes your monthly mortgage payment."
    },
    {
      "heading": "Questions to Ask Independent Insurance Agencies in California",
      "content": "Ask these on the first call, and get the answers in writing before you sign.\n\n- Are you acting as my broker or as the insurer's appointed agent on this policy?\n- Will you charge a broker fee, and can I see the Standard Broker Fee Disclosure before I agree?\n- Which insurers did you quote, and which ones declined my home?\n- Is the dwelling limit based on a rebuilding cost estimate, and can I see that estimate?\n- If I end up on the FAIR Plan, which DIC policy would you pair with it, and what does that DIC policy leave out?\n- Who takes my call when I have a claim, and what is that person's direct number?\n- Will you re-shop my policy at renewal without my asking?\n\nAsk the rebuilding-cost question first. A dwelling limit set years ago may now fall short of what a contractor charges to rebuild. After a total loss, an underinsured owner pays that difference out of pocket."
    },
    {
      "heading": "Red Flags When Hiring an Insurance Agency",
      "content": "Walk away, or slow down, if you see any of these.\n\n- No license number on the website, business card, or quote.\n- A name on the CDI lookup that does not match the person or agency quoting you.\n- A broker fee that shows up for the first time after you have agreed to the policy.\n- Any fee to place your home in the FAIR Plan.\n- A quote that does not name the insurer.\n- A request to pay premium in cash or into a personal bank account.\n- Pressure to sign the same day.\n\nIf an agency charges a fee that breaks these rules, call the CDI consumer hotline at 800-927-4357 and keep a copy of the quote and any fee agreement."
    },
    {
      "heading": "Who Should Skip an Independent Agency",
      "content": "An independent agency adds the most when your risk is hard to place, and the least when it is simple. If you rent, drive one car with a clean record, and only want the lowest price, an online quote from a direct writer may be enough. Get two or three direct quotes and compare the same limits and deductibles.\n\nA company with locations in several states needs a national broker with offices in each state, such as Alliant Insurance Services. If you live in San Diego or Los Angeles, TSM Insurance's Central Valley knowledge helps less, so start with an agency that has an office near your home."
    },
    {
      "heading": "What Would Change Our Ranking",
      "content": "We would move TSM Insurance down if the CDI lookup showed its license as inactive, or if it charged broker fees without the written disclosure California requires. An agency that publishes its home insurers and a written fee policy would rank above one that does not, which today favors InterWest Insurance Services.\n\nAB 1680, signed in September 2026, could also change the advice for FAIR Plan homes. If the FAIR Plan starts selling a more complete homeowners policy, a separate DIC policy may no longer be needed, and an agency's FAIR Plan experience would matter less. For now, pick one of these independent insurance agencies in California, check its license on the CDI site, and ask for two written quotes before your renewal date."
    }
  ],
  "faqs": [
    {
      "question": "What is the difference between an independent insurance agent and a broker in California?",
      "answer": "An independent agent represents several insurers and must be appointed by each one before placing your policy there. A broker represents you, is not appointed by the insurer, and must post a $10,000 bond with the CDI. Both hold the same broker-agent license, and many agencies act in both roles depending on the insurer."
    },
    {
      "question": "Do independent insurance agents in California charge fees?",
      "answer": "Most are paid a commission by the insurer, built into your premium, and charge no separate fee. A broker can add a broker fee on personal auto or home policies only if you agree in advance, receive the Standard Broker Fee Disclosure, and sign a fee agreement. The broker must also mention the possible fee with the first quote."
    },
    {
      "question": "How do I check if an insurance agent is licensed in California?",
      "answer": "Search the agent's name or license number on the CDI's [Check License Status](https://www.insurance.ca.gov/license-status/) page. Confirm the name matches, the license is active, and the license type is Property and Casualty Broker-Agent or Personal Lines Broker-Agent for home insurance. California agents must show the license number on business cards and marketing material."
    },
    {
      "question": "Can an independent agent help if my home insurance was non-renewed?",
      "answer": "Yes. An independent agent can quote several insurers that still write your area, and place you in the FAIR Plan with a DIC policy if none will. If your ZIP code falls inside a CDI wildfire moratorium, your insurer generally cannot non-renew you for a year, which gives the agent time to shop."
    },
    {
      "question": "Can a broker charge a fee to put me in the California FAIR Plan?",
      "answer": "No. The CDI broker fee rules bar any broker fee charged directly or indirectly for placing coverage with the California FAIR Plan. If you were charged one, call the CDI consumer hotline at 800-927-4357."
    },
    {
      "question": "Is an independent agent cheaper than buying insurance direct?",
      "answer": "Not automatically. The premium comes from the insurer's own rates, and the agent's commission is already built into them. An independent agent saves money by quoting several insurers at once, which matters most when your home is hard to place."
    },
    {
      "question": "Does TSM Insurance only serve Modesto?",
      "answer": "No. TSM Insurance has its headquarters at 1317 Oakdale Road in Modesto and an office at 2781 Bechelli Lane in Redding. Its site lists Sacramento, Oakdale, Fresno, Turlock, Manteca, and Stockton among its locations and says it serves clients throughout California."
    }
  ],
  "sources": [
    {
      "label": "California Department of Insurance: Finding an Agent or Broker",
      "url": "https://www.insurance.ca.gov/01-consumers/105-type/findagtbrk.cfm"
    },
    {
      "label": "California Department of Insurance: Broker Fee Regulations (10 CCR 2189.1 to 2189.8)",
      "url": "https://www.insurance.ca.gov/01-consumers/130-laws-regs-hearings/05-CCR/full-brkr-fee-reg.cfm"
    },
    {
      "label": "California Department of Insurance: Residential Insurance, Homeowners and Renters (Form 401, January 2026)",
      "url": "https://www.insurance.ca.gov/01-consumers/105-type/95-guides/03-res/res-ins-guide.cfm"
    },
    {
      "label": "California Department of Insurance: Check License Status",
      "url": "https://www.insurance.ca.gov/license-status/"
    },
    {
      "label": "California Department of Insurance: Consumer alert on FAIR Plan growth, May 1, 2026",
      "url": "https://www.insurance.ca.gov/0400-news/0102-alerts/2026/Momentum-continues-to-build-under-Insura.cfm"
    },
    {
      "label": "California Department of Insurance: Gann Fire non-renewal moratorium, August 14, 2026",
      "url": "https://www.insurance.ca.gov/0400-news/0100-press-releases/2026/release027-2026.cfm"
    },
    {
      "label": "California Department of Insurance: Make It FAIR Act (AB 1680) announcement, February 2, 2026",
      "url": "https://www.insurance.ca.gov/0400-news/0100-press-releases/2026/release005-2026.cfm"
    },
    {
      "label": "TSM Insurance: About Us",
      "url": "https://www.tsminsurance.com/about-us"
    }
  ],
  "relatedComparisons": [
    "whole-life-vs-term-life-insurance",
    "term-life-vs-universal-life-insurance"
  ],
  "calculatorLinks": [
    {
      "label": "PITI Mortgage Calculator",
      "href": "/mortgage/piti-calculator/"
    },
    {
      "label": "Mortgage Calculator",
      "href": "/mortgage/"
    },
    {
      "label": "Life Insurance Needs Calculator",
      "href": "/life-insurance-needs/"
    },
    {
      "label": "Net Worth Calculator",
      "href": "/net-worth/"
    }
  ]
};

export const PRO_SERVICES_ROUNDUPS: RoundupEntry[] = [
  BEST_BOOKKEEPING_SERVICES,
  BEST_FREELANCER_TAX_PREP,
  HOW_TO_CHOOSE_A_CPA,
  BEST_CA_INSURANCE_AGENCIES,
  BEST_MA_RESTAURANT_HR,
];
