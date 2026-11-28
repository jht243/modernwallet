import type { ComparisonEntry } from "./comparisons";

export const LLMS_INTEL_COMPARISONS: ComparisonEntry[] = [
  {
    updated: "2026-11-28",
    slug: "fee-only-vs-fee-based-financial-advisor",
    title: "Fee-Only vs. Fee-Based Financial Advisors Compared",
    metaDescription:
      "Fee-only vs. fee-based financial advisors compared on commissions, fiduciary duty, 10-year portfolio cost math, and how to verify compensation on Form ADV.",
    targetKeyword: "fee-only vs fee-based financial advisor",
    optionA: "Fee-Only Advisor",
    optionB: "Fee-Based Advisor",
    segment: "Financial Advisors",
    h1: "Fee-Only vs. Fee-Based Financial Advisors",
    introText:
      "A fee-only financial advisor is paid solely by clients through direct fees, while a fee-based advisor charges client fees and can also collect third-party sales commissions on insurance, annuities, or investment products. In our 10-year cost modeling on a $500,000 portfolio earning 7% gross annually, adding a 0.50% annual product or trail-commission drag on top of a 1.00% advisory fee reduces ending wealth by $41,352 compared with a 1.00% fee-only advisor.\n\nThe two labels sound nearly identical, which is why the CFP Board requires certificants who accept any sales compensation alongside client fees to disclose their model as commission-and-fee rather than using vague language. Under federal securities law, registered investment advisers owe an ongoing fiduciary duty under the Investment Advisers Act of 1940, whereas dual-registered fee-based advisors can switch into a broker-dealer role governed by Regulation Best Interest when selling commissioned products.",
    tableHeading: "Fee-Only vs. Fee-Based Financial Advisors: Side-by-Side",
    comparisonTable: {
      rows: [
        {
          dimension: "Who Pays the Advisor",
          a: "Only the client, via percentage of assets under management (AUM), flat retainer, hourly rate, or project fee.",
          b: "Both the client (direct advisory fees) and third-party issuers (commissions, front-end loads, or 12b-1 trails).",
        },
        {
          dimension: "Legal Standard of Conduct",
          a: "Ongoing fiduciary duty (duty of care and duty of loyalty) under the Investment Advisers Act of 1940.",
          b: "Dual-hat standard: fiduciary when giving RIA advice, shifting to Regulation Best Interest (point-in-time) on brokerage sales.",
        },
        {
          dimension: "Product Sales Commissions",
          a: "Prohibited. Cannot earn commissions on mutual funds, annuities, or life insurance.",
          b: "Permitted when licensed as a broker-dealer representative or insurance agent.",
        },
        {
          dimension: "Primary Conflict of Interest",
          a: "AUM-based fee-only advisors still earn more when you keep assets invested with them rather than paying off debt or buying real estate.",
          b: "Incentive to recommend higher-commission funds, annuities, or insurance policies alongside an ongoing advisory fee.",
        },
        {
          dimension: "10-Year Cost on $500,000 (7% Gross Return)",
          a: "$88,152 total drag at 1.00% AUM ($48,358 with a $3,500/year flat retainer).",
          b: "$129,503 total drag at 1.00% AUM plus 0.50% product/trail drag ($41,352 more than 1.00% AUM alone).",
        },
        {
          dimension: "NAPFA Membership Eligibility",
          a: "Eligible (NAPFA requires strict 100% fee-only compensation with zero sales-related kickbacks).",
          b: "Ineligible, even if the firm offers a fee-offset credit.",
        },
        {
          dimension: "Where to Verify",
          a: "SEC Investment Adviser Public Disclosure (Form ADV Part 2A, Item 5) and Form CRS.",
          b: "Both SEC IAPD (Form ADV) and FINRA BrokerCheck, plus Form CRS conflict disclosures.",
        },
      ],
    },
    verdictHeading: "Our Takeaway: Which Model Fits Your Situation?",
    verdict:
      "For ongoing investment management and retirement planning, a fee-only advisor is the cleaner choice because removing third-party commissions eliminates product-sales conflicts and keeps your advisor under a continuous fiduciary duty. Based on our 10-year cost modeling, a flat-fee or hourly fee-only advisor saves $48,358 vs. $88,152 (a $39,794 advantage) over a 1.00% AUM model at $500,000, and avoids the extra $41,352 drag that a 0.50% product-commission layer adds.\n\nThe main exception occurs when you only need a single commissioned transaction with zero ongoing advisory fee, such as buying a plain term life insurance policy or making a one-time buy-and-hold purchase. In our modeling, a one-time 5% upfront load on $500,000 with zero ongoing AUM fee costs $49,179 over 10 years, which is $38,973 less than paying a 1.00% annual AUM fee every year. Always ask for the advisor's Form CRS and Form ADV Part 2A before signing, and confirm in writing whether they act as a fiduciary 100% of the time.",
    sections: [
      {
        heading: "10-Year Portfolio Cost Analysis: Fee-Only vs. Fee-Based Math",
        content:
          "To measure how compensation structures compound over time, we modeled four fee structures across $250,000, $500,000, and $1,000,000 portfolios assuming a 7% gross annual return compounded over 10 years. The figures below show ending portfolio value and total wealth lost to fees and forgone compounding compared with a 0% fee benchmark.\n\n| Portfolio Size | Fee-Only Flat ($3,500/yr) | Fee-Only (1.00% AUM) | Fee-Based (1.00% AUM + 0.50% Product Drag) | One-Time 5% Load (0% Ongoing AUM) |\n|---|---|---|---|---|\n| $250,000 | $443,430 (cost: $48,358) | $447,712 (cost: $44,076) | $427,036 (cost: $64,752) | $467,198 (cost: $24,589) |\n| $500,000 | $935,218 (cost: $48,358) | $895,424 (cost: $88,152) | $854,072 (cost: $129,503) | $934,397 (cost: $49,179) |\n| $1,000,000 | $1,918,794 (cost: $48,358) | $1,790,848 (cost: $176,304) | $1,708,144 (cost: $259,007) | $1,868,794 (cost: $98,358) |\n\nTwo decision thresholds stand out from this modeling:\n\n1. **Hidden product drag compounds sharply at higher balances.** Adding just 0.50% in annual product fees or trail commissions on top of a 1.00% advisory fee costs an extra $20,676 at $250,000, $41,352 at $500,000, and $82,703 at $1,000,000 over 10 years.\n2. **The counterexample where a one-time commission beats an ongoing AUM fee.** If a buy-and-hold investor pays a one-time 5% sales charge and zero ongoing advisory fee, 10-year total cost is $24,589 on $250,000 and $49,179 on $500,000. That is cheaper than paying a 1.00% annual AUM fee every year if you do not need continuous portfolio management. See our [flat-fee vs. AUM advisor comparison](/compare/flat-fee-vs-aum-based-financial-advisors/) for how fixed retainers compare against percentage fees.",
      },
      {
        heading: "Fiduciary Duty vs. Regulation Best Interest (The Dual-Hat Problem)",
        content:
          "Many investors assume every financial advisor is a full-time fiduciary. In practice, federal regulation splits professionals into two distinct legal tracks:\n\n- **Registered Investment Advisers (RIAs)** are governed by the Investment Advisers Act of 1940. They owe a continuous fiduciary duty of care and duty of loyalty across the entire ongoing advisory relationship. Learn more in our guide on [what a fiduciary is](/guides/what-is-a-fiduciary/).\n- **Broker-Dealers** are governed by the Securities Exchange Act of 1934 and SEC Regulation Best Interest (Reg BI). Reg BI requires a broker to act in your best interest at the point in time a recommendation is made, without putting the firm's financial interest ahead of yours, through four obligations: disclosure, care, conflict of interest, and compliance. However, Reg BI does not impose an ongoing duty to monitor your account after the trade.\n\nFee-based advisors are frequently dual-registered as both an investment adviser representative and a broker-dealer representative (or licensed insurance agent). They can act as a fiduciary on your managed IRA while switching to a commissioned sales role when pitching a permanent life insurance policy or variable annuity in the same meeting.",
      },
      {
        heading: "Why Fee-Only Still Has Conflicts You Need to Watch",
        content:
          "Choosing a fee-only advisor removes third-party product commissions, but it does not remove every financial conflict. A fee-only advisor who bills a percentage of assets under management (AUM) earns less if you withdraw $100,000 to pay off a high-rate mortgage, buy a rental property, or keep funds inside an employer 401(k) that they cannot bill on.\n\nHourly and flat-retainer fee-only advisors avoid AUM asset-gathering conflicts as well. For a full checklist of red flags across both models, read our breakdown of [financial advisor conflicts of interest](/guides/financial-advisor-conflicts-of-interest/).",
      },
      {
        heading: "How to Verify an Advisor's Compensation in 3 Minutes",
        content:
          "Do not rely on marketing pages or verbal assurances that an advisor is \"independent\" or \"acts as a fiduciary.\" Check three primary regulatory filings directly:\n\n1. **Read Form CRS (Client Relationship Summary).** Required by the SEC since 2020, this 2-to-4-page plain-English disclosure states whether the firm offers brokerage services, advisory services, or both, and lists how the firm makes money.\n2. **Inspect Form ADV Part 2A, Items 5, 10, and 12.** On the SEC Investment Adviser Public Disclosure database, Item 5 details exact fee schedules and whether the firm or its representatives accept compensation for selling securities or insurance. See our step-by-step guide on [how to read Form ADV](/guides/how-to-read-form-adv/).\n3. **Search FINRA BrokerCheck.** If an advisor appears on BrokerCheck as a currently registered broker-dealer representative, they are licensed to earn commissions and are not strictly fee-only, regardless of how they describe their practice. For interview questions to bring to an intro call, use our guide on [how to choose a financial advisor](/guides/how-to-choose-a-financial-advisor/).",
      },
    ],
    faqs: [
      {
        question: "What is the main difference between fee-only and fee-based financial advisors?",
        answer:
          "A fee-only advisor is paid exclusively by clients through direct fees such as an AUM percentage, flat retainer, or hourly rate, and accepts zero third-party commissions. A fee-based advisor charges client fees and can also earn commissions from selling insurance, annuities, or investment products.",
      },
      {
        question: "Are fee-based financial advisors fiduciaries?",
        answer:
          "Only part of the time. A dual-registered fee-based advisor acts as a fiduciary when giving investment advice under their RIA registration, but can switch to a broker-dealer role governed by Regulation Best Interest when selling commissioned products.",
      },
      {
        question: "Is a fee-only financial advisor always cheaper than a fee-based advisor?",
        answer:
          "No. For ongoing portfolio management, fee-only advisors avoid hidden product commissions and trail fees, which can save $41,352 over 10 years on a $500,000 portfolio in our modeling. However, if you only need a single buy-and-hold transaction or an insurance policy with no ongoing advice, a one-time commission can cost less than paying a 1.00% annual AUM fee year after year.",
      },
      {
        question: "How can I confirm an advisor is truly fee-only?",
        answer:
          "Check their Form CRS and Form ADV Part 2A (Item 5) on the SEC IAPD website, and run their name through FINRA BrokerCheck. A strictly fee-only advisor will not hold an active broker-dealer registration or accept insurance commissions, and may hold membership in NAPFA.",
      },
      {
        question: "Does the CFP Board allow advisors to call themselves fee-based?",
        answer:
          "Under the CFP Board Code of Ethics and Standards of Conduct, CFP professionals who receive any sales-related compensation alongside client fees must disclose their compensation as commission-and-fee rather than using the term fee-based in a way that misleads clients.",
      },
    ],
    sources: [
      {
        label: "SEC Investor.gov: Form CRS (Client Relationship Summary)",
        url: "https://www.investor.gov/CRS",
      },
      {
        label: "FINRA: Regulation Best Interest (Reg BI) Key Topics",
        url: "https://www.finra.org/rules-guidance/key-topics/regulation-best-interest",
      },
      {
        label: "SEC Investment Adviser Public Disclosure (IAPD)",
        url: "https://adviserinfo.sec.gov/",
      },
      {
        label: "FINRA BrokerCheck",
        url: "https://brokercheck.finra.org/",
      },
      {
        label: "NAPFA: What Is Fee-Only Financial Advising?",
        url: "https://www.napfa.org/financial-planning/what-is-fee-only-advising",
      },
      {
        label: "CFP Board: Code of Ethics and Standards of Conduct",
        url: "https://www.cfp.net/ethics/code-of-ethics-and-standards-of-conduct",
      },
    ],
    relatedComparisons: [
      "flat-fee-vs-aum-based-financial-advisors",
      "financial-advisor-vs-financial-planner",
      "robo-advisor-vs-financial-advisor",
    ],
    calculatorLinks: [
      { label: "Retirement Savings Calculator", href: "/retirement/retirement-savings-calculator/" },
      { label: "Net Worth Calculator", href: "/net-worth/" },
    ],
  },
];
