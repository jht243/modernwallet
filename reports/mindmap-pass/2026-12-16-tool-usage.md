---
mindmap_pass_date: 2026-12-16
source: "reports/mindmap-pass/2026-12-16-tool-usage/brief.txt"
interpreted_brief: "Caller tool-usage-mindmap-auto for themodernwallet.com (69 days tracked, 10 picked tools). Persona walkthroughs on the live site found: the mortgage tool lumps an unexplained PMI estimate into 'Taxes, insurance + PMI' and never shows its book picks (gated on existingLoanOption); the budget tool says -$850 over because only three of its example lines were replaced; tax-resolution starts 953px down on a phone with no skip link; stock capital gains ships two book types. Fix those in place (explanations, a skip link and picks only, no math changes), add monetization books, then build the next tools the personas need under a 3-tool cap by demand: a PMI calculator (6,600/mo, seed mortgage), a lease vs buy calculator (720/mo, seed auto-loan) and a 1031 exchange calculator (590/mo, seed real-estate), each linked from its seed and hub. Closing cost and savings goal calculators already exist and are dropped. Six tools were walked with no friction."
status: ready-for-approval
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mortgage (6 people, 6 uses, 62 views; 69 days tracked). Persona 2026-12-16, first-time buyer, $425,000 price, $60,000 down (14%), 6.75%, $200 extra, phone: 'Taxes, insurance + PMI $699' lumps PMI with no basis (tax $4,400 + insurance $1,800 = $517, so about $182 is PMI; src/components/AutoLoanCalculator.tsx adds 0.6%/yr of the loan when down payment is under 20%). lookup: /mortgage/ (exact existing route, same reader; tool fix on an existing tool, not a new page). Evidence: reports/tool-usage-pass/2026-12-16/personas/mortgage.md; CFPB page saved research/sources/cfpb-pmi-remove.txt. | In AutoLoanCalculator.tsx, mortgageMode only, when pmiMonthly > 0 add one note directly under the stat row: the monthly PMI part of the lump (pmiMonthly, formatted), that the estimate assumes 0.6% of the loan per year when the down payment is under 20% (actual PMI varies by lender, credit score and loan-to-value), and that conventional PMI can be removed once the balance is scheduled to reach 80% of the home's original value and ends automatically at 78% (CFPB, link to https://www.consumerfinance.gov/ask-cfpb/when-can-i-remove-private-mortgage-insurance-pmi-from-my-loan-en-202/), FHA and VA differ; then a link to the new /mortgage/pmi-calculator/ (A7). No math change; keep data-tool root, URL, title, meta, H1; bump the page updated date. | update existing body text | /mortgage/ | tool fix | interactive tool | interactive tool | unread | tool row backed by real usage; volume never vetoes a tool fix or monetize row (no SERP read needed) | Where did the PMI number come from, and when does it go away? [PAA 2/6 on-topic from 'pmi calculator' (how do I calculate my PMI; does PMI go away once you hit 20%); persona question 2026-12-16] | The PMI part is about $182 a month here (0.6% of the $365,000 loan a year, an assumption), and on a conventional loan you can ask to cancel it when the balance is scheduled to reach 80% of the original value and it ends automatically at 78% (CFPB); FHA and VA follow different rules (figure with its stated condition). | section 1: the note directly under the stat row of the result | A1 |
| mortgage monetization (same persona; verdict fit in reports/tool-usage-pass/2026-12-16/personas/mortgage.md). After pricing the payment the buyer's next step is learning the buying process and deciding what to do with extra cash. ToolPicks tool="mortgage" in AutoLoanCalculator.tsx is gated on existingLoanOption, so no books ever render on /mortgage/ (checked inspections/autoloan-pmi-statrow.txt). lookup: /mortgage/ (existing tool, no new page). YMYL tool, so books only (owner rule 2026-10-12); ASINs only from the existing ToolPicks.tsx BOOKS catalog (noloFirstHome 1413332420, totalMoneyMakeover 140034252X, bogleheads 1119847672, each returned earlier by amazon_pick.py). | In AutoLoanCalculator.tsx render the existing tool="mortgage" ToolPicks block whenever mortgageMode (drop only the existingLoanOption gate; keep it below the result and after any adviser line, with the Amazon disclosure line and data-tool-picks="mortgage"). Tier map: no extra payment -> noloFirstHome then totalMoneyMakeover; extra payment -> totalMoneyMakeover then bogleheads (the 'investing vs extra payment' pick); existing-loan and payoff pages keep today's picks. Books only; no price/rating text; rel="sponsored nofollow noopener noreferrer"; site amazon_tag; never above the answer. Every ASIN is re-resolved at WRITE with amazon_pick.py before it ships. | update existing body text | /mortgage/ | tool monetize | interactive tool | interactive tool | unread | tool row backed by real usage; volume never vetoes a tool fix or monetize row (no SERP read needed) | What should I read next after I price my mortgage payment? [verb-only - no PAA, no completions; persona question 2026-12-16] | A first-time buyer who has priced the payment gets a home-buying guide (Nolo) and, with an extra payment, a payoff-plan book and an index-investing book for the 'pay extra or invest' choice; none replaces a lender or adviser (pick with its boundary). | section 1: Further reading block directly under the result and PMI note | A2 |
| budget (6 people, 6 uses, 25 views). Persona 2026-12-16, 28-year-old, $4,200 take-home, phone: changed income, housing and groceries only; every other line is pre-filled with $5,000-income example amounts, so the result says 'Left to budget -$850' with no explanation. src/components/BudgetCalculator.tsx keeps DEFAULT_AMOUNTS with no note. lookup: /budget/ (exact existing route, same reader; tool fix). Evidence: reports/tool-usage-pass/2026-12-16/personas/budget.md. | In BudgetCalculator.tsx add one short line directly above the input list: 'The amounts below are examples for a $5,000 monthly income. Replace each one with your own, or the total will not match your budget.' Additive text only; no default, label, input or math change; keep data-tool root, URL, title, meta, H1; bump the page updated date. | update existing body text | /budget/ | tool fix | interactive tool | interactive tool | unread | tool row backed by real usage; volume never vetoes a tool fix or monetize row (no SERP read needed) | Why does it say I'm $850 over when I only typed three numbers? [verb-only - no PAA, no completions; persona question 2026-12-16] | Every line except the three you changed still holds an example amount for a $5,000 income, so the -$850 reflects those examples; replace each line with your own number (method with the reason). | section 1: the line directly above the inputs | A3 |
| budget monetization (same persona; verdict fit in reports/tool-usage-pass/2026-12-16/personas/budget.md). A person who just saw where their money goes buys a system, not a gadget. BudgetCalculator.tsx renders no ToolPicks today. lookup: /budget/ (existing tool). YMYL, books only (owner rule 2026-10-12); ASINs from ToolPicks.tsx BOOKS: iwtytbr 1523505745, totalMoneyMakeover 140034252X, bogleheads 1119847672, ymoyl 0143115766. | In BudgetCalculator.tsx import ToolPicks + book and render <ToolPicks tool="budget" ...> inside the result panel below the result, wrapped data-tool-picks="budget" by the component, only after the visitor has a computed result. Tier map: over budget (left to budget < 0) -> totalMoneyMakeover then iwtytbr; surplus (>= 0) -> bogleheads then iwtytbr; always ymoyl as the third pick for 'what to trim', so 3 products types render (debt plan or investing, system, values-based spending). Books only, one plain 'why this fits your number' line each, no stored price/rating/stars, rel sponsored nofollow noopener noreferrer, disclosure line under the picks, ASINs re-resolved with amazon_pick.py at WRITE. | update existing body text | /budget/ | tool monetize | interactive tool | interactive tool | unread | tool row backed by real usage; volume never vetoes a tool fix or monetize row (no SERP read needed) | What should I read to fix a budget that is over? [verb-only - no PAA, no completions; persona question 2026-12-16] | When the result is over budget the best-fit book is a debt-clearing plan, when there is a surplus it is an index-investing guide, and a system book and a values-based spending book fit both (pick with the result condition). | section 1: Further reading block under the budget result | A4 |
| tax-resolution (2 people, 5 uses, 50 views, 10% use rate; lane low-use). Persona 2026-12-16, 45-year-old with an unpaid $27,000 IRS balance, phone, late at night: calculator starts 953px down after a long intro, no skip link. lookup: /tax-resolution/ (exact existing route, same reader). Pattern already shipped 2026-12-09 for elder-care and probate in src/pages/[category]/[slug].astro (hasSkipToCalculator, .skip-tool). Evidence: reports/tool-usage-pass/2026-12-16/personas/tax-resolution.md. Monetization: no-fit (next step is a licensed tax professional; a book would read as a substitute) so there is no tool monetize row. | In src/pages/[category]/index.astro render the existing .skip-tool anchor ('Skip to the calculator') above the intro and set id="calculator-tool" on the tool-section, conditioned on calc.id === 'tax-resolution' ONLY (never site-wide; mirror the hasSkipToCalculator pattern in [slug].astro; reuse its .skip-tool CSS, duplicating the rule locally if the class is scoped to [slug].astro). Additive; keep the data-tool root, title, meta, H1; no other route gains the link or the id. | update existing body text | /tax-resolution/ | tool fix | interactive tool | interactive tool | unread | tool row backed by real usage; volume never vetoes a tool fix or monetize row (no SERP read needed) | Where do I check if I qualify without reading the whole intro first? [verb-only - no PAA, no completions; persona question 2026-12-16] | A 'Skip to the calculator' link in the first screen jumps to the calculator inputs in one tap (method). | section 1: the hero area above the intro, before the first long section | A5 |
| stock-capital-gains-tax-calculator (60 people, 61 uses, 142 views, monetize catch-up lane). Persona 2026-12-16, 40-year-old selling shares for a down payment: federal tax $5,100 on $34,000 gain at 15% (hand-checked). StockCapitalGainsCalculator.tsx ships two book picks, below the 3-product-type rule; the persona file lists J.K. Lasser's Your Income Tax 2027 (lasser2027, ASIN 1394461577 in the BOOKS catalog) as the third, for reporting the sale on Form 8949 and Schedule D. lookup: /stock-capital-gains-tax-calculator/ (existing tool). Evidence: reports/tool-usage-pass/2026-12-16/personas/stock-capital-gains-tax-calculator.md. Friction was worked 2026-12-09 and is not re-worked. | In StockCapitalGainsCalculator.tsx extend the existing picks array so every branch returns three books: add book("lasser2027", 'The reference for reporting this sale on Form 8949 and Schedule D.') as the third pick in the loss, short-term and standard branches (the niit/20% branch already leads with it, so add taxesMadeSimple or bogleheads as its third instead). Keep the existing 'estimate only' line before the picks, the disclosure and data-tool-picks. Re-resolve ASIN 1394461577 with amazon_pick.py at WRITE. No result or math change. | update existing body text | /stock-capital-gains-tax-calculator/ | tool monetize | interactive tool | interactive tool | unread | tool row backed by real usage; volume never vetoes a tool fix or monetize row (no SERP read needed) | What do I need to report this sale on my tax return? [verb-only - no PAA, no completions; persona question 2026-12-16] | A current-year tax-preparation guide covers Form 8949 and Schedule D reporting of the sale, alongside the tax-basics and investing books already shown (pick with the result condition). | section 1: Further reading block under the result | A6 |
| Seed mortgage (6 people, 62 views; persona first-time buyer, $425,000 price, $60,000 down, 6.75%): after '$699 taxes, insurance + PMI' the next job is 'how much of that is PMI, and when does it stop?'. lookup: no match (coverage_lookup saved research/coverage-lookup.txt: no possible home; /mortgage/down-payment-calculator/ and the PITI spoke mention PMI in one FAQ each, they do not compute it, and no page computes the cancellation date). Demand (SEMRUSH us 2026-12-16): pmi calculator 6,600/mo KD 48 CPC $1.00; pmi removal calculator 1,000 KD 6; how to remove pmi 1,600 KD 28; when does pmi drop off 260 KD 25; pmi cost calculator 170. SERP read: winnable, AI Overview present, no forum domains. | Create /mortgage/pmi-calculator/ [calculator, client-side, data-tool="pmi-calculator"]: inputs home price, down payment, loan rate and term, annual PMI rate (default 0.6% matching the mortgage tool, adjustable 0.3-1.5%), optional extra monthly principal. Outputs: loan-to-value, monthly PMI, the month and date PMI can be requested (scheduled balance at 80% of original value), the month it ends automatically (78%), the 50%-of-term backstop, total PMI paid under each, and the PMI saved by the extra payment. States that FHA and VA follow different rules and that value-based removal needs an appraisal. | create new content | /mortgage/pmi-calculator/ | calculator | interactive tool | interactive tool | winnable (AI Overview) | DataForSEO serp.py 2026-12-16: verdict winnable, no forum domains, AI Overview present; page one = myhome.freddiemac.com, nerdwallet.com, hsh.com, smartasset.com, creditkarma.com, experian.com and lender sites; PAA lists how much / how to calculate / goes away at 20% (saved research/serp.json) | How much is my PMI, and when does it go away? [PAA 5/6 on-topic (how much on $500,000 / $300,000, how to calculate, goes away at 20%, is removing it good); 1/6 adjacent (extra $100 a month); ac question sweep 100 completions] | On the persona's $365,000 loan at 0.6% PMI costs about $182.50 a month, you can ask to cancel after about 66 months (balance at 80% of the $425,000 value) and it ends automatically after 84 months (78%), about $12,045 to $15,330 in total, and an extra $200 a month moves those to 44 and 56 months (modeled, with the PMI rate and original-value assumption stated; conventional loans only). | section 1: the calculator result and one-sentence answer directly under the H1 | A7 |
| Seed real-estate capital gains (21 people, 29 uses, 67 views; persona landlord, $450,000 sale, $60,000 depreciation, 8 years rented, MFJ): after 'up to $36,825 owed' the next job is 'how much of that would a 1031 exchange defer?'. lookup: no match (coverage_lookup saved research/coverage-lookup.txt: no home; /compare/1031-exchange-vs-opportunity-zone compares programs and the rental sale panel src/lib/rental-sale-tax.ts prices a sale but states no 1031 deferral, boot or replacement basis is computed). Existing spec reports/mindmap-pass/specs/1031-exchange-calculator-spec.md (2026-10-21), held under the 3-tool cap since. Demand (SEMRUSH us 2026-12-16): 1031 exchange calculator 590/mo KD 14 CPC $1.30; depreciation recapture calculator 390 KD 13. SERP: winnable, AI Overview, no forums. | Create /real-estate/1031-exchange-calculator/ [calculator, client-side, data-tool="1031-exchange-calculator"] per the saved spec, reusing computeSaleTax() in src/lib/rental-sale-tax.ts: inputs sale price, selling cost %, purchase price and closing costs, improvements, depreciation, filing status, other taxable income, replacement price, old and new mortgage, cash taken out. Outputs: realized gain, boot (cash plus net mortgage relief), recognized gain, deferred gain, replacement-property basis, federal tax this year with the exchange versus a plain sale, tax deferred, and the 45-day identification and 180-day closing deadlines from the sale date. | create new content | /real-estate/1031-exchange-calculator/ | calculator | interactive tool | interactive tool | winnable (AI Overview) | DataForSEO serp.py 2026-12-16: verdict winnable, no forum domains, AI Overview present; page one = calk-usa.com, magnifyequity.com, olympic1031.com, moodyexchange.com, bakertilly.com, multicalify.com, 1031federal.com, turner1031.com (qualified-intermediary and advisory firms); PAA: 95% rule, cost, capital gains versus 1031, 200% rule, downside, poor man's 1031 (research/serp.json) | How much tax does a 1031 exchange defer on my rental sale? [PAA 6/6 on-topic (95% rule, cost, capital gains versus 1031, 200% rule, downside, poor man's 1031); ac question sweep 72 completions] | On the persona's $205,500 gain, buying a $500,000 replacement with at least the same debt defers the whole $205,500 and the estimated $36,825 of federal tax, while taking $50,000 cash out makes $50,000 recognized (about $12,500 tax now, $24,325 deferred); deferral lowers the replacement basis to $294,500, so the tax is postponed, not erased (modeled with the recapture-first ordering stated as a conservative assumption). | section 1: the calculator result and one-sentence answer directly under the H1 | A8 |
| Seed auto-loan payoff calculator (6 people, 6 uses, 43 views; persona 34-year-old nurse trading in a car with a dealer quote in hand): after pricing the loan the next job is 'would leasing cost less for the 3 years I keep it?'. lookup: related, different job (coverage_lookup saved research/coverage-lookup.txt: /compare/auto-loan-vs-lease and /compare/buying-vs-leasing-a-car are articles with a fixed $35,000 example and tell readers to get quotes; /guides/auto-lease-buyout-calculator is lease-end; none lets the reader enter their own residual, money factor and resale, and no existing page computes the break-even resale value). Past charts held (2026-10-21) and dropped an article-format 'lease vs buy' (2026-12-14); this row is the calculator job only. Demand (SEMRUSH us 2026-12-16): lease vs buy calculator 720/mo KD 20 CPC $2.43. SERP: winnable, AI Overview, no forums (bank and credit-union calculators). | Create /auto-loan/lease-vs-buy-calculator/ [calculator, client-side, data-tool="lease-vs-buy-calculator"]: lease inputs from the quote (agreed vehicle price, capitalized cost reduction, residual value, money factor or APR equivalent, term, fees, sales tax on payments) and purchase inputs (down payment, APR, loan term, fees, assumed resale value at the end of the hold). Outputs: lease payment split into depreciation and rent charge, total lease cost over the term, loan payment, loan balance and net cost of buying over the same hold, and the break-even resale value at which buying equals leasing. Money factor x 2,400 shown as the APR equivalent. | create new content | /auto-loan/lease-vs-buy-calculator/ | calculator | interactive tool | interactive tool | winnable (AI Overview) | DataForSEO serp.py 2026-12-16: verdict winnable, no forum domains, AI Overview present; page one = firstcitizens.com, christianfinancialcu.com, horizonfcu.org, autozis.com, emblemcu.com and other bank or credit-union calculators; PAA: 90% rule, 1.5% rule, 1% rule, lease or buy in 2026 (research/serp.json) | Is it cheaper to lease or buy this car? [PAA 6/6 on-topic (90% rule, 1.5% rule, 1% rule, lease or buy in 2026, dealers prefer, smartest way to buy); ac sweep 34 completions incl. 'lease vs buy car calculator'] | On a $35,000 car over 36 months with a 60% residual and a 0.0025 money factor, leasing costs about $19,770 against $20,296 net for buying at a 58% resale and $23,096 at 50%, and buying only wins when the car resells above about 59.5% of its price (modeled, with the resale value as the reader's own assumption and sales tax excluded in the example). | section 1: the calculator result and one-sentence answer directly under the H1 | A9 |
| Inbound links to the new PMI calculator (A7) are missing: no seed tool page, hub or related spoke points to it. | Add 'Estimate your PMI and when it ends' to the CROSS_LINKS 'mortgage' list in src/data/cross-links.ts (renders on /mortgage/ hub and spokes), a contextual sentence-and-link in the 'When can I stop paying PMI?' FAQ answer of /mortgage/down-payment-calculator/ (src/data/spokes-mortgage.ts), a link in the 'How PMI Ends Today' section of /guides/pmi-cancellation-housing-order (src/data/guides.ts), and the link inside the A1 note on /mortgage/. Link edits only, no updated-date bump on link-only touches. | add internal links | /mortgage/ | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | L1 |
| Inbound links to the new 1031 exchange calculator (A8) are missing: the seed capital gains page, the real-estate hub and the land-sale 1031 guide do not point to it. | Add 'See how much a 1031 exchange would defer' to the CROSS_LINKS 'real-estate' list (src/data/cross-links.ts), a contextual link in the capital-gains-calculator spoke body (src/data/spokes-real-estate.ts) after the recapture explanation, and one in the 1031 section of /guides/avoid-capital-gains-tax-on-land-sale (src/data/guides.ts). Link edits only. | add internal links | /real-estate/capital-gains-calculator/ | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | L2 |
| Inbound links to the new lease vs buy calculator (A9) are missing: the seed auto-loan pages, the auto-loan hub and the related lease guides do not point to it. | Add 'Lease or buy? Compare the full cost' to the CROSS_LINKS 'auto-loan' list (src/data/cross-links.ts; renders on /auto-loan/payoff-calculator/ and the hub), and contextual links in /guides/auto-lease-buyout-calculator and /guides/how-to-buy-a-car (src/data/guides.ts). The two comparison articles are not edited (they fail the on-disk 5-Signal check and a link-only edit would deadlock); they stay the qualitative answer. Link edits only. | add internal links | /auto-loan/ | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | L3 |

## Original request and acceptance

Turn real tool usage into corrected and monetized tools plus the next three calculators, with every rate and limit cited to CFPB/IRS/Regulation M primary sources, without removing or changing any existing tool, page, URL, title, meta or data-tool root.

- **id:** REQ-1
**description:** mortgage: add one note under the stat row stating the monthly PMI part, the 0.6% assumption and that conventional PMI can be removed at 80% (CFPB, cited); render the existing ToolPicks mortgage books whenever mortgageMode (books noloFirstHome, totalMoneyMakeover, bogleheads; data-tool-picks="mortgage"). No math change.
**acceptance:** On /mortgage/ with the persona inputs the note shows about $182 PMI, the 0.6% assumption and the CFPB link, and the books block renders below the result with the disclosure; the result figures are unchanged and the data-tool root is unchanged.
**actionIds:** - A1
- A2
- **id:** REQ-2
**description:** budget: add one line above the inputs saying the amounts are examples to replace; render ToolPicks below the result (iwtytbr, totalMoneyMakeover when over budget or bogleheads on surplus, ymoyl; data-tool-picks="budget").
**acceptance:** The line is visible above the inputs at 390px; picks render below the result and change with over-budget versus surplus; results and defaults unchanged.
**actionIds:** - A3
- A4
- **id:** REQ-3
**description:** tax-resolution: add a 'Skip to the calculator' .skip-tool link and a tool-section id for ONLY calc.id==='tax-resolution' in src/pages/[category]/index.astro.
**acceptance:** At 390px the link is in the first screen on /tax-resolution/ and jumps to the calculator; no other [category] route gets the link; title/meta/H1/data-tool root unchanged.
**actionIds:** - A5
- **id:** REQ-4
**description:** stock-capital-gains-tax-calculator: add the third book lasser2027 so three product types render.
**acceptance:** Every result branch shows three books including J.K. Lasser's Your Income Tax 2027 with the ASIN re-resolved by amazon_pick.py; results unchanged.
**actionIds:** - A6
- **id:** REQ-5
**description:** Build a client-side PMI calculator (seed mortgage) with CFPB 80%/78%/midpoint rules and link it from the mortgage hub, the down payment spoke and the mortgage note.
**acceptance:** /mortgage/pmi-calculator/ live with data-tool root, CFPB citation, worked example matching research/tool-models.out.json (monthly PMI $182.50, months 66/84 at 0.6%), and at least 2 inbound links.
**actionIds:** - A7
- L1
- **id:** REQ-6
**description:** Build a client-side 1031 exchange calculator (seed real-estate) reusing computeSaleTax(), with Form 8824 45/180-day rules, and link it from the capital gains spoke, the real-estate hub and the 1031 comparison.
**acceptance:** /real-estate/1031-exchange-calculator/ live with data-tool root, IRS citation, worked scenarios matching tool-models.out.json (deferred $36,825 / $24,325 / $26,075), and at least 2 inbound links.
**actionIds:** - A8
- L2
- **id:** REQ-7
**description:** Build a client-side lease vs buy calculator (seed auto-loan) with Regulation M terms and break-even resale, linked from the auto-loan hub and the lease buyout and how-to-buy guides.
**acceptance:** /auto-loan/lease-vs-buy-calculator/ live with data-tool root, Regulation M citation, worked example matching tool-models.out.json (lease $19,770, break-even resale 59.5%), and at least 2 inbound links.
**actionIds:** - A9
- L3

### Presentation — A1

**medium:** interactive tool
**placement:** Note directly under the 'Taxes, insurance + PMI' stat row in the existing result panel
**reason:** The persona's blocked step is one unexplained stat; a short in-place note with the monthly PMI amount answers it without a new widget.
**readerInputs:** - Home price
- Down payment
- Rate
- Term
**interaction:** **decision:** reuse
**reason:** The existing calculator is kept; the fix is explanatory and links to the new PMI calculator for the removal date.
**animation:** **decision:** not-useful
**reason:** Results update live as inputs change; a number table and bar need no motion.

### Presentation — A2

**medium:** interactive tool
**placement:** ToolPicks block below the result panel, after the stat rows and PMI note
**reason:** Books follow directly from the result tier (extra payment or not) and sit after the answer, so the result is unchanged.
**readerInputs:** - Extra payment amount
**interaction:** **decision:** reuse
**reason:** The existing ToolPicks component and BOOKS catalog are reused; picks change with the result tier.
**animation:** **decision:** not-useful
**reason:** Results update live as inputs change; a number table and bar need no motion.

### Presentation — A3

**medium:** interactive tool
**placement:** One line directly above the input list in the existing calculator
**reason:** The blocked step is the pre-filled examples; a single sentence above them fixes it without changing inputs or math.
**readerInputs:** - Monthly income
- Each budget line
**interaction:** **decision:** reuse
**reason:** The existing calculator is kept; the fix is a sentence.
**animation:** **decision:** not-useful
**reason:** Results update live as inputs change; a number table and bar need no motion.

### Presentation — A4

**medium:** interactive tool
**placement:** ToolPicks block below the result panel
**reason:** The picks follow from the result tier (over budget or surplus) and sit after the answer.
**readerInputs:** - Income
- Budget lines
**interaction:** **decision:** reuse
**reason:** The existing ToolPicks component is reused; no new interaction.
**animation:** **decision:** not-useful
**reason:** Results update live as inputs change; a number table and bar need no motion.

### Presentation — A5

**medium:** interactive tool
**placement:** Skip link in the hero above the intro, jumping to the existing tool-section
**reason:** The persona's blocked step is distance to the first input on a phone; a jump link fixes it without changing the page.
**readerInputs:** - IRS balance owed
- Monthly income
- Monthly expenses
- Net asset equity
**interaction:** **decision:** reuse
**reason:** The existing calculator is kept; only a link and an id are added.
**animation:** **decision:** not-useful
**reason:** Results update live as inputs change; a number table and bar need no motion.

### Presentation — A6

**medium:** interactive tool
**placement:** Existing ToolPicks block under the result, third book added
**reason:** A third product type follows from the same result and sits after the answer.
**readerInputs:** - Taxable income
- Cost basis
- Proceeds
- Filing status
- Holding period
**interaction:** **decision:** reuse
**reason:** The existing component and BOOKS catalog are reused.
**animation:** **decision:** not-useful
**reason:** Results update live as inputs change; a number table and bar need no motion.

### Presentation — A7

**medium:** interactive tool
**placement:** Calculator and result directly under the H1
**reason:** The reader's inputs (price, down payment, rate, extra payment) change both the PMI cost and the removal month, so a static table cannot answer their own case.
**readerInputs:** - Home price
- Down payment
- Interest rate
- Loan term
- PMI rate
- Extra monthly principal
**interaction:** **decision:** build
**reason:** The removal month depends on the reader's own balance schedule; a calculator is the only format that answers it.
**animation:** **decision:** not-useful
**reason:** A table with a balance-versus-80%/78% bar updates live; motion would add nothing.

### Presentation — A8

**medium:** interactive tool
**placement:** Calculator and result directly under the H1
**reason:** Realized gain, boot and basis depend on the reader's own sale, debt and replacement price, so only a calculator answers 'how much does it defer for me'.
**readerInputs:** - Sale price
- Selling cost %
- Original price and closing costs
- Improvements
- Depreciation claimed
- Replacement price
- Old and new mortgage
- Cash taken out
- Filing status and other income
**interaction:** **decision:** build
**reason:** Boot depends on the interplay of cash and debt; a calculator with a result table is the only way to show it for the reader's case.
**animation:** **decision:** not-useful
**reason:** A table plus a deferred-versus-recognized bar updates live; motion would add nothing.

### Presentation — A9

**medium:** interactive tool
**placement:** Calculator and result directly under the H1
**reason:** The answer flips with the reader's residual, money factor and resale, which an article's fixed example cannot reflect, so only a calculator resolves 'cheaper for me'.
**readerInputs:** - Vehicle price
- Down payment or cap cost reduction
- Residual value
- Money factor or APR
- Lease term
- Fees
- Loan APR and term
- Expected resale value
- Hold period
**interaction:** **decision:** build
**reason:** Break-even resale value depends on all of the reader's quote numbers at once; a calculator that outputs it is the useful answer.
**animation:** **decision:** not-useful
**reason:** A table plus a cost-by-resale bar updates live; motion would add nothing.

## Emerging search patterns (clusters)

- PMI cluster: pmi calculator 6,600/mo KD 48, pmi removal calculator 1,000 KD 6, how to remove pmi 1,600 KD 28, when does pmi drop off 260 KD 25 (SEMRUSH measured 2026-12-16; SERP winnable, AI Overview) -> create /mortgage/pmi-calculator/ (A7); the 'is pmi tax deductible' and 'does pmi go away on fha' completions stay in the page FAQ or a later guide
- 1031 exchange cluster: 1031 exchange calculator 590/mo KD 14 (SEMRUSH measured 2026-12-16; SERP winnable) with PAA 95% rule, 200% rule, cost -> create /real-estate/1031-exchange-calculator/ (A8); depreciation recapture calculator 390 KD 13 stays specced (Next in line)
- Lease vs buy cluster: lease vs buy calculator 720/mo KD 20 (SEMRUSH measured 2026-12-16; SERP winnable) with PAA 90%/1.5%/1% leasing rules -> create /auto-loan/lease-vs-buy-calculator/ (A9); the existing comparison articles stay the qualitative answer and are not edited this run

## Exclusions

- Walked, no friction: real-estate (/real-estate/capital-gains-calculator/)
- Walked, no friction: social-security-taxable-benefits-calculator
- Walked, no friction: auto-loan (/auto-loan/payoff-calculator/)
- Walked, no friction: cancel-subscription-planner
- Walked, no friction: trump-account
- Walked, no friction: self-employment-tax
- closing cost calculator (18,100/mo KD 57): DROP, already covered by /mortgage/closing-cost-calculator/ (exact existing calculator; coverage_lookup 2026-12-16)
- savings goal / sinking fund calculator (2,900/mo KD 50): DROP, already covered by /investing/savings-goal-calculator/ (EXACT SLUG, same reader) with /guides/what-is-a-sinking-fund and /compare/sinking-fund-vs-emergency-fund
- depreciation recapture calculator (390/mo KD 13): not built this run (3-tool cap by demand); the existing spec reports/mindmap-pass/specs/depreciation-recapture-calculator-spec.md stays in Next in line, and the rental sale tool already prices the recapture slice
- Monetization no-fit: tax-resolution (next step is a licensed tax professional), cancel-subscription-planner (nothing to buy for a cancellation script), auto-loan (two car books already ship); already shipping and unchanged: real-estate, social-security-taxable-benefits-calculator, self-employment-tax, trump-account
- Never removed, merged, redirected or hidden: no tool, feature or page is touched beyond the additive rows above; no math changes anywhere; data-tool roots unchanged

## New-page briefs

### A7 — /mortgage/pmi-calculator/

**Identity**

**title:** PMI Calculator: Monthly Cost and When PMI Ends
**pageType:** tool
**format:** calculator
**medium:** interactive tool

**Reader and answer**

**question:** How much is my PMI, and when does it go away? [PAA 5/6 on-topic (how much on $500,000 / $300,000, how to calculate, goes away at 20%, is removing it good); 1/6 adjacent (extra $100 a month); ac question sweep 100 completions]
**answer:** On the persona's $365,000 loan at 0.6% PMI costs about $182.50 a month, you can ask to cancel after about 66 months (balance at 80% of the $425,000 value) and it ends automatically after 84 months (78%), about $12,045 to $15,330 in total, and an extra $200 a month moves those to 44 and 56 months (modeled, with the PMI rate and original-value assumption stated; conventional loans only).
**placement:** section 1: the calculator result and one-sentence answer directly under the H1

**Keyword evidence**

Primary: 'pmi calculator' 6,600/mo KD 48 CPC $1.00 (SEMRUSH us, 2026-12-16, source semrush, kd_source semrush). Supporting: 'pmi removal calculator' 1,000 KD 6 CPC $2.96; 'how to remove pmi' 1,600 KD 28; 'when does pmi drop off' 260 KD 25; 'pmi cost calculator' 170 KD 42. Autocomplete: 100 live completions on 'pmi' question prefixes (is pmi tax deductible, does pmi go away on fha, pmi how long does it last). Provider DataForSEO not needed for volume; used only for the live SERP.

**SERP and questions**

DataForSEO serp.py read of 'pmi calculator' and 'when does pmi drop off' (research/serp.json): both winnable, AI Overview present with no cited domains returned, no forum domination. PAA: How much is PMI on a $500,000 loan?; How do I calculate my PMI?; Does PMI go away once you hit 20%?; How much is PMI on a $300,000 home?; Is removing PMI a good idea?; Does PMI automatically fall off at 78%?. Opportunity: Freddie Mac and NerdWallet own page one but the removal date from the reader's own schedule is not a top-of-page answer. Limit: AI Overview will paraphrase the rule, so the page must lead with a worked number.

**Why a new page**

Closest existing: /mortgage/down-payment-calculator/ (one FAQ on PMI, reader goal: how much down), /mortgage/ PITI spoke FAQ 'How much is PMI and when can I remove it?' (a 2-sentence answer, no computation), /compare/fha-vs-conventional-loan (loan type choice), and /guides/pmi-cancellation-housing-order (surfaced by the chart-level coverage lookup research/coverage-lookup-chart.txt: reader goal = does the October 2026 housing order cancel my PMI, with a fixed $400,000 months-to-80%/78% table; it states the order only authorizes a future FHFA pilot for new loans and existing CFPB rules apply today). None computes monthly PMI or the cancellation date, so reader goals differ. coverage_lookup.py found no home; checked commits: none touch a PMI page; past charts only dropped 'mortgage payment calculator with pmi' as covered by /mortgage/. The site's /mortgage/ tool already shows the lumped PMI part and now links here (A1). Independent duplicate decision: net-new at CHART-REVIEW.

**Planned outline**

- **heading:** PMI Calculator
**purpose:** H1, one-sentence answer with the worked number, and the calculator with inputs and the result (monthly PMI, request month and date, automatic end, total PMI paid)
- **heading:** How We Modeled PMI on a $425,000 Home
**purpose:** Top-half 180-240 word 3-scenario model (0.6% PMI, 1.0% PMI, 0.6% with $200 extra a month) with table of monthly PMI, months to 80% and 78%, and total PMI; walk-away counterexample (20% down means no PMI; FHA MIP follows HUD rules, not this tool)
- **heading:** When Can You Remove PMI?
**purpose:** Homeowners Protection Act via CFPB: request at 80% of original value with written request, good payment history, no junior liens and evidence the value has not fallen; automatic at 78%; final termination at the midpoint of the amortization schedule; 'original value' is the lower of price or appraised value; the October 2026 housing executive order only authorizes a future FHFA pilot for new loans, so existing CFPB rules apply today (link /guides/pmi-cancellation-housing-order/, re-verify the order text at WRITE)
- **heading:** What Changes PMI Cost
**purpose:** PMI rate drivers (credit score, loan-to-value, loan type) sourced to CFPB; the 0.6% default is an assumption shown as such
- **heading:** PMI Questions
**purpose:** FAQ from real PAA: how much is PMI on $300,000 / $500,000, does PMI go away at 20%, does it fall off at 78%, is removing it worth it, FHA vs conventional
- **heading:** Our Takeaway
**purpose:** Conditional conclusion with the evidence basis and what would change it

**Contribution and evidence**

Decision gap: the buyer sees a lumped $699 and cannot see the PMI part, the removal date or what an extra payment does to it. Evidence basis: modeled/calculated from CFPB's PMI-removal rules (saved sources/cfpb-pmi-remove.txt, page last reviewed Aug 28, 2026; HPA: request at 80% scheduled, automatic at 78%, midpoint backstop) and explicit scenario inputs, reproducible via research/tool-models.py (output tool-models.out.json): $365,000 loan at 6.75% over 30 years, PMI 0.6% = $182.50 a month, request month 66, automatic month 84, midpoint month 181, total $12,045 (request) to $15,330 (automatic); extra $200: months 44 and 56, $8,030 to $10,220; PMI 1.0% = $304.17 a month, $20,075 to $25,550. Unknown stated: the reader's actual PMI rate and servicer terms; PMI premium schedules vary (monthly, single, lender-paid). Cross-check: the site's own guide /guides/pmi-cancellation-housing-order models 15% down at 6.5% as 56 and 75 months, consistent with this model's 66 and 84 months at 14% down and 6.75%. Checked 2026-12-16.

**Tables, tools or visuals**

Interactive calculator, client-side deterministic, data-tool="pmi-calculator", <= 30 KB gz, reusing the amortization engine in src/lib/auto-loan.ts and the CalculatorIsland wiring used by /biweekly-mortgage-calculator/. Inputs: price, down payment, rate, term, PMI rate, extra principal. Output table: month of request (80%), automatic termination (78%), midpoint backstop, total PMI paid each way, PMI saved by extra payments; plus a horizontal bar of balance versus the 80% and 78% lines. Constants cited on page (CFPB link); 0.6% default and 'original value' definition stated. Copy-result button reused.

**Testing and review**

Testing excluded (financial/tax guidance; _experience.md section G covers products and models, never financial services); ordinary presentation, ModernWallet Research Desk byline, publisher/editorial reviewer note (Publisher's Take, 2 sentences, >= 18 words) via register-reviewer-note at WRITE; YMYL disclaimer at the bottom via template; HIGH review profile (consequential financial claims), no professionalReviewRequired flag; attribution: 'In our internal calculation, we modeled ...', never 'we tested'.

**Planned takeaway**

Conditional: if you put under 20% down on a conventional loan, PMI is a temporary cost that ends at 80% by request or 78% automatically, so for the $425,000 example it is about $12,045 to $15,330 at 0.6% and about 22 months shorter to the request with $200 extra a month; request the cancellation in writing at 80% rather than waiting for 78%. It changes if the loan is FHA or VA (different rules), the value fell below the original, you have a second mortgage, or your PMI rate is higher (1.0% raises the total to $20,075 to $25,550). Based on our internal calculation, not a quote; your servicer sets the dates.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /mortgage/
**target:** /mortgage/pmi-calculator/
**section:** cross-links list 'mortgage' (hub and every mortgage spoke render it)
**anchor:** Estimate your PMI and when it ends
**purpose:** after the payment is priced the next question is the PMI part and its end date
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/cross-links-hubs.txt
**sha256:** 21de73c0129e0f7a309f1b863fe114b0655394ed6318ea6a8cdf3d1de4224a1e
- **source:** /mortgage/down-payment-calculator/
**target:** /mortgage/pmi-calculator/
**section:** FAQ 'When can I stop paying PMI?' answer body
**anchor:** calculate your PMI and removal month
**purpose:** the FAQ explains the rule but cannot compute the reader's date
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/spoke-down-payment-pmi.txt
**sha256:** c985d07665b91fa79938a09505df228b1b1ea20d4280495f895545126974dadd
- **source:** /guides/pmi-cancellation-housing-order/
**target:** /mortgage/pmi-calculator/
**section:** section How PMI Ends Today Under Existing Rules (after the fixed $400,000 table)
**anchor:** calculate your own PMI end date
**purpose:** the guide shows a fixed table; the reader can compute their own loan
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/guide-pmi-housing-order.txt
**sha256:** 9384d82c512700f4d45b2f5117e843136dd3fa355b09f237de3853bf15c3add2
- **source:** /mortgage/
**target:** /mortgage/pmi-calculator/
**section:** new note under the stat row of the existing mortgage tool (A1)
**anchor:** PMI calculator
**purpose:** reader sees the PMI part and can compute its end
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/autoloan-pmi-statrow.txt
**sha256:** 51e1667e13e2850a7ccb220333befe17b1ce29e176a39f245a178c33309d47b4

**Outbound internal links**

**placements:** - **source:** /mortgage/pmi-calculator/
**target:** /mortgage/
**section:** Our Takeaway and result
**anchor:** price the full payment with taxes and insurance
**purpose:** return to the full payment tool
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/cross-links-hubs.txt
**sha256:** 21de73c0129e0f7a309f1b863fe114b0655394ed6318ea6a8cdf3d1de4224a1e
- **source:** /mortgage/pmi-calculator/
**target:** /mortgage/down-payment-calculator/
**section:** What Changes PMI Cost
**anchor:** see how a bigger down payment avoids PMI
**purpose:** reader can test 20% down
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/spoke-down-payment-pmi.txt
**sha256:** c985d07665b91fa79938a09505df228b1b1ea20d4280495f895545126974dadd

**Technical and measurement scope**

Route /mortgage/pmi-calculator/ in src/data/spokes-mortgage.ts (islandId for the new component) per the existing spoke wiring; canonical self-referential; add to sitemap with lastmod 2026-12-16; HowTo/FAQPage schema from the existing template; measurement: GSC baseline for 'pmi calculator' family is not-yet-published (age-matched comparator at day 28 and 56); no uplift claimed.

### A8 — /real-estate/1031-exchange-calculator/

**Identity**

**title:** 1031 Exchange Calculator: Deferred Gain, Boot and New Basis
**pageType:** tool
**format:** calculator
**medium:** interactive tool

**Reader and answer**

**question:** How much tax does a 1031 exchange defer on my rental sale? [PAA 6/6 on-topic (95% rule, cost, capital gains versus 1031, 200% rule, downside, poor man's 1031); ac question sweep 72 completions]
**answer:** On the persona's $205,500 gain, buying a $500,000 replacement with at least the same debt defers the whole $205,500 and the estimated $36,825 of federal tax, while taking $50,000 cash out makes $50,000 recognized (about $12,500 tax now, $24,325 deferred); deferral lowers the replacement basis to $294,500, so the tax is postponed, not erased (modeled with the recapture-first ordering stated as a conservative assumption).
**placement:** section 1: the calculator result and one-sentence answer directly under the H1

**Keyword evidence**

Primary: '1031 exchange calculator' 590/mo KD 14 CPC $1.30 (SEMRUSH us, 2026-12-16, source semrush, kd_source semrush). Supporting: 'depreciation recapture calculator' 390 KD 13 (already specced, kept in Next in line). Autocomplete: 72 question completions on '1031 exchange' (does 1031 exchange avoid depreciation recapture, how much 1031 exchange cost, is 1031 exchange worth it). No DataForSEO volume used; live SERP only.

**SERP and questions**

DataForSEO serp.py read of '1031 exchange calculator' (research/serp.json): winnable, AI Overview present, no forum domination; page one is qualified intermediaries and CPA firms with calculators. PAA: What is the 95% rule in a 1031 exchange?; How much does a 1031 exchange usually cost?; Is it better to pay capital gains or do a 1031 exchange?; What is the 1031 200% rule?; What is the downside of a 1031 exchange?; What is a poor man's 1031 exchange?. Opportunity: an independent tool that ties the deferral to the reader's own sale tax and shows the basis consequence. Limit: intermediary sites own the commercial terms.

**Why a new page**

Closest existing: /real-estate/capital-gains-calculator/ (rental sale tax incl. recapture; no 1031), /compare/1031-exchange-vs-opportunity-zone (program choice, fixed example), the real-estate hub copy mentioning 1031 in one sentence. None computes deferred gain, boot or replacement basis, and none answers 'how much does it defer'. coverage_lookup.py found no home; checked commits: none touch '1031' beyond the comparison. The 2026-10-21 and 2026-11-25 charts held this row for the 3-tool cap, not for duplication (reports/mindmap-pass/2026-11-25-tool-usage.md exclusions). Independent duplicate decision: net-new at CHART-REVIEW; the capital gains page is a different job (price the sale).

**Planned outline**

- **heading:** 1031 Exchange Calculator
**purpose:** H1, one-sentence answer with the worked number, and the calculator (realized, boot, recognized and deferred gain, new basis, tax now versus plain sale)
- **heading:** How We Modeled a Rental Sale Exchange
**purpose:** Top-half 180-240 word 3-scenario model on the $450,000 sale (full deferral, $50,000 cash boot, mortgage-relief boot) with table of boot, recognized gain, deferred gain, tax now and replacement basis; walk-away counterexample (small gain, planning to hold for life, or a replacement that cannot be identified in 45 days)
- **heading:** The 45-Day and 180-Day Rules
**purpose:** IRS Form 8824 instructions: identify in writing within 45 days, receive within 180 days or the tax return due date, qualified intermediary; real property only; related-party and primary-residence limits
- **heading:** Boot and Mortgage Relief
**purpose:** How cash and net liabilities relieved are recognized gain (IRS Form 8824 instructions, boot lines), with the ordering assumption stated
- **heading:** What Deferral Does to Your Basis
**purpose:** Replacement basis carries the deferred gain and the old depreciation; deferred is not forgiven
- **heading:** 1031 Exchange Questions
**purpose:** FAQ from real PAA: 95% rule, 200% rule, cost, capital gains versus 1031, downside
- **heading:** Our Takeaway
**purpose:** Conditional conclusion with the evidence basis and what would change it

**Contribution and evidence**

Decision gap: sellers see a tax bill and cannot see how much an exchange defers or what it does to their basis. Evidence basis: modeled/calculated from IRS Instructions for Form 8824 (saved sources/irs-8824-instr.txt: nonrecognition on like-kind real property; 45-day identification and 180-day receipt; boot as other property, cash and net liabilities) and the site's own sale-tax engine; reproducible via research/tool-models.py: realized gain $205,500 (amount realized $423,000, adjusted basis $217,500); A full deferral tax now $0, deferred $36,825, replacement basis $294,500; B $50,000 cash boot recognized $50,000, tax now $12,500, deferred $24,325; C $43,000 net mortgage relief recognized $43,000, tax now $10,750, deferred $26,075, replacement basis $217,500. Assumptions: recognized gain taxed depreciation-first at the 25% unrecaptured section 1250 ceiling then 15%, MFJ 2026 bands from rental-sale-tax.ts; NIIT, state tax, AMT and installment sale excluded. Unknown stated: whether boot is taxed depreciation-first (the forms do not specify; conservative). The IRS like-kind exchanges page fetched 404 (not relied on). Checked 2026-12-16.

**Tables, tools or visuals**

Interactive calculator, client-side deterministic, data-tool="1031-exchange-calculator", <= 30 KB gz, imports computeSaleTax() from src/lib/rental-sale-tax.ts and the RentalSaleTaxPanel input conventions; ToolPicks books (tax strategy) reused. Output table: realized gain, boot, recognized gain, deferred gain, replacement basis, tax this year versus plain sale, deadlines. Constants cited on page (IRS Form 8824 instructions).

**Testing and review**

Testing excluded (financial/tax guidance; section G never covers financial services); ordinary presentation, ModernWallet Research Desk byline, Publisher's Take via register-reviewer-note at WRITE, YMYL disclaimer at the bottom; HIGH review profile; no professionalReviewRequired flag; attribution 'In our internal calculation, we modeled ...', never 'we tested'; page says to confirm with a CPA and qualified intermediary.

**Planned takeaway**

Conditional: an exchange is worth planning when you will reinvest all net proceeds and replace the debt, because that defers the whole $205,500 gain and about $36,825 of estimated federal tax in the example; taking $50,000 cash or $43,000 of mortgage relief makes that much gain taxable now. It changes if you cannot identify a property within 45 days or close within 180 days, if the gain is small, or if you plan to sell the replacement soon (the deferred tax comes due with a lower basis). Based on our internal modeling with stated assumptions, not tax advice; confirm with a CPA and a qualified intermediary.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /real-estate/capital-gains-calculator/
**target:** /real-estate/1031-exchange-calculator/
**section:** cross-links list 'real-estate' rendered on the real-estate hub and spokes, plus result note in spokes-real-estate.ts capital-gains-calculator
**anchor:** See how much a 1031 exchange would defer
**purpose:** reader who just priced the sale tax can price the deferral
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/cross-links-hubs.txt
**sha256:** 21de73c0129e0f7a309f1b863fe114b0655394ed6318ea6a8cdf3d1de4224a1e
- **source:** /real-estate/capital-gains-calculator/
**target:** /real-estate/1031-exchange-calculator/
**section:** spoke body in src/data/spokes-real-estate.ts (capital-gains-calculator)
**anchor:** 1031 exchange calculator
**purpose:** next step after the recapture result
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/spoke-real-estate-capital-gains.txt
**sha256:** 8627e2824189866666c47fc655381b13221b3888613a54966cbf26002529ae89
- **source:** /guides/avoid-capital-gains-tax-on-land-sale/
**target:** /real-estate/1031-exchange-calculator/
**section:** section 1031 Exchanges: Defer Tax by Reinvesting in Real Estate
**anchor:** calculate your own deferred gain
**purpose:** reader reading the 1031 rules can run the exchange numbers
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/realestate-link-sources.txt
**sha256:** 955f22855e0809374be22c141ce2a2a81a040349d8ee560649961a170ccd18b3

**Outbound internal links**

**placements:** - **source:** /real-estate/1031-exchange-calculator/
**target:** /real-estate/capital-gains-calculator/
**section:** Our Takeaway and result
**anchor:** price the sale without an exchange
**purpose:** compare tax now versus deferral
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/spoke-real-estate-capital-gains.txt
**sha256:** 8627e2824189866666c47fc655381b13221b3888613a54966cbf26002529ae89
- **source:** /real-estate/1031-exchange-calculator/
**target:** /compare/1031-exchange-vs-opportunity-zone/
**section:** 1031 Exchange Questions
**anchor:** compare 1031 with an opportunity zone
**purpose:** reader asks 'is there a better deferral'
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/compare-pages.txt
**sha256:** 89902e798f867ddeee7dc89f7f10f5d086fba4affa50e9e7eaa5c3cb7df3661b

**Technical and measurement scope**

Route /real-estate/1031-exchange-calculator/ in src/data/spokes-real-estate.ts with its own islandId; canonical self-referential; sitemap lastmod 2026-12-16; FAQPage schema from the existing template; measurement not-yet-published baseline, age-matched comparator at day 28 and 56; no uplift claimed.

### A9 — /auto-loan/lease-vs-buy-calculator/

**Identity**

**title:** Lease vs Buy Calculator: Which Costs Less Over Your Hold
**pageType:** tool
**format:** calculator
**medium:** interactive tool

**Reader and answer**

**question:** Is it cheaper to lease or buy this car? [PAA 6/6 on-topic (90% rule, 1.5% rule, 1% rule, lease or buy in 2026, dealers prefer, smartest way to buy); ac sweep 34 completions incl. 'lease vs buy car calculator']
**answer:** On a $35,000 car over 36 months with a 60% residual and a 0.0025 money factor, leasing costs about $19,770 against $20,296 net for buying at a 58% resale and $23,096 at 50%, and buying only wins when the car resells above about 59.5% of its price (modeled, with the resale value as the reader's own assumption and sales tax excluded in the example).
**placement:** section 1: the calculator result and one-sentence answer directly under the H1

**Keyword evidence**

Primary: 'lease vs buy calculator' 720/mo KD 20 CPC $2.43 (SEMRUSH us, 2026-12-16, source semrush, kd_source semrush). Supporting: autocomplete 'lease vs buy car calculator', 'lease vs buy car calculator edmunds', 'is leasing or buying car better' (34 completions, free, live; volumes not measured). Live SERP via DataForSEO; no DataForSEO volume used.

**SERP and questions**

DataForSEO serp.py read of 'lease vs buy calculator' (research/serp.json): winnable, AI Overview present, no forum domination; page one is bank and credit-union calculators plus one tool site. PAA: What is the 90% rule in leasing?; What is the 1.5% rule in leasing?; What is the 1% rule for leasing a car?; Is it better to lease or buy a car in 2026?; Do dealerships prefer lease or buy?; What is the smartest way to buy a car in 2026?. Opportunity: a calculator that outputs the break-even resale value and explains money factor, residual and rent charge from the federal lease disclosure terms. Limit: bank calculators rank on brand.

**Why a new page**

Closest existing: /compare/auto-loan-vs-lease and /compare/buying-vs-leasing-a-car (qualitative comparison with a fixed example; same topic, different job: they say 'run your own numbers through the auto loan calculator', which cannot model a lease), /guides/how-to-buy-a-car (buying steps), /guides/auto-lease-buyout-calculator (lease-end buyout). coverage_lookup.py flagged the comparisons as related, not as an intent match; 2026-12-14-comparison.md dropped an article 'lease-vs-buy-a-car' as a duplicate of them, so this row is deliberately a calculator and cites both as the qualitative answer. Checked commits: none add a lease calculator. Independent duplicate decision: net-new at CHART-REVIEW, flagged for explicit review as the only row with a related comparison page.

**Planned outline**

- **heading:** Lease vs Buy Calculator
**purpose:** H1, one-sentence answer with the worked number, and the calculator (lease payment split, total lease cost, loan payment, net cost of buying, break-even resale)
- **heading:** How We Modeled a $35,000 Car
**purpose:** Top-half 180-240 word 3-scenario model (resale 50%, 58%, 66% of price over 36 months) with table of lease cost, net buy cost and the difference; walk-away counterexample (high mileage, keeping the car 7+ years, or a resale below about 59.5% flips the answer)
- **heading:** What Money Factor, Residual and Rent Charge Mean
**purpose:** Federal lease disclosure terms (Regulation M 12 CFR 1013.4): gross and adjusted capitalized cost, residual, depreciation and any amortized amounts, rent charge; money factor x 2,400 as APR equivalent noted as an industry convention, not a federal figure
- **heading:** What the Calculator Leaves Out
**purpose:** Mileage overage, wear charges, disposition fee, insurance differences, state sales tax treatment, early termination; sources stated and tax excluded unless entered
- **heading:** Lease vs Buy Questions
**purpose:** FAQ from real PAA: 90%, 1.5% and 1% rules of thumb (stated as industry rules of thumb), is it better to lease or buy in 2026, do dealerships prefer leases
- **heading:** Our Takeaway
**purpose:** Conditional conclusion with the evidence basis and what would change it

**Contribution and evidence**

Decision gap: existing pages compare lease and buy in words with a fixed example; readers with a dealer quote cannot see the break-even resale. Evidence basis: modeled/calculated from Regulation M's disclosure definitions (saved sources/reg-m-1013-4.txt: adjusted capitalized cost, residual value, depreciation and amortized amounts = adjusted cap cost minus residual, rent charge) and standard amortization, reproducible via research/tool-models.py: price $35,000, $3,000 down both ways, residual 60%, money factor 0.0025 (6.0% equivalent), 36 months, $1,000 fees each side; lease payment $438.06 (depreciation $305.56 + rent charge $132.50), lease total $19,770; loan 6.5% over 60 months payment $626.12, balance $14,055 after 36 months; buy net cost $23,096 at 50% resale, $20,296 at 58%, $17,496 at 66%; break-even resale 59.5%. Unknown stated: the reader's actual residual, money factor and resale. The FTC consumer pages fetched 404 and are not relied on; formulas rest on Regulation M definitions and the arithmetic shown. Checked 2026-12-16.

**Tables, tools or visuals**

Interactive calculator, client-side deterministic, data-tool="lease-vs-buy-calculator", <= 30 KB gz, reusing the loan engine in src/lib/auto-loan.ts and the CalculatorIsland wiring. Output table: lease payment split, total lease cost, loan payment and balance at end of hold, net buy cost, break-even resale; bar of buy cost across resale percentages. Inputs validated (residual 0-100% of price, money factor 0-0.01).

**Testing and review**

Testing excluded (financial guidance; section G never covers financial services); ordinary presentation, ModernWallet Research Desk byline, Publisher's Take via register-reviewer-note at WRITE, YMYL disclaimer at the bottom; HIGH review profile; no professionalReviewRequired flag; attribution 'In our internal calculation, we modeled ...', never 'we tested'.

**Planned takeaway**

Conditional: leasing is cheaper over a 36-month hold when the car resells for less than about 59.5% of its price (in the example), and buying wins above that, so a car that holds its value or a driver who keeps it past the lease favors buying; the break-even moves with the residual, money factor, APR and fees. It changes if you drive over the mileage cap, want to keep the car 7+ years, or your quote has a high money factor or large fees. Based on our internal modeling with the reader's own assumptions, not a quote; read the lease disclosure before signing.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /auto-loan/
**target:** /auto-loan/lease-vs-buy-calculator/
**section:** cross-links list 'auto-loan' (hub and every auto-loan spoke including /auto-loan/payoff-calculator/ render it)
**anchor:** Lease or buy? Compare the full cost
**purpose:** reader who priced the loan can test the lease alternative
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/cross-links-hubs.txt
**sha256:** 21de73c0129e0f7a309f1b863fe114b0655394ed6318ea6a8cdf3d1de4224a1e
- **source:** /guides/auto-lease-buyout-calculator/
**target:** /auto-loan/lease-vs-buy-calculator/
**section:** section on residual value and the lease-end decision
**anchor:** lease versus buy calculator
**purpose:** reader weighing a buyout can test the lease-or-buy cost of the same car
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/guides-link-sources.txt
**sha256:** 4cfae3a86c60b692f7e660aa614e116c5ea23927e413940efec5d99b48607f76
- **source:** /guides/how-to-buy-a-car/
**target:** /auto-loan/lease-vs-buy-calculator/
**section:** financing and decision section
**anchor:** lease versus buy calculator
**purpose:** reader deciding how to pay can test leasing against buying
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/guides-link-sources.txt
**sha256:** 4cfae3a86c60b692f7e660aa614e116c5ea23927e413940efec5d99b48607f76

**Outbound internal links**

**placements:** - **source:** /auto-loan/lease-vs-buy-calculator/
**target:** /auto-loan/payoff-calculator/
**section:** Our Takeaway
**anchor:** see how fast a loan pays off
**purpose:** buyer-side next step
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/spoke-auto-payoff.txt
**sha256:** 9fe8b56267f8760eba87ba7d67f3bed66558cfb94f42cb4e36a8249c563431bc
- **source:** /auto-loan/lease-vs-buy-calculator/
**target:** /compare/auto-loan-vs-lease/
**section:** What the Calculator Leaves Out
**anchor:** read the loan versus lease comparison
**purpose:** qualitative factors the tool omits
**inspection:** **path:** reports/mindmap-pass/2026-12-16-tool-usage/inspections/compare-pages.txt
**sha256:** 89902e798f867ddeee7dc89f7f10f5d086fba4affa50e9e7eaa5c3cb7df3661b

**Technical and measurement scope**

Route /auto-loan/lease-vs-buy-calculator/ in src/data/spokes-auto.ts with its own islandId; canonical self-referential; sitemap lastmod 2026-12-16; FAQPage schema from the existing template; measurement not-yet-published baseline, age-matched comparator at day 28 and 56; no uplift claimed.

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

- CR-1 (substantive): Compute the automatic-termination month from the ORIGINAL amortization schedule (84 months at 0.6%/6.75%/30 years, midpoint backstop month 181) regardless of extra payments; compute only the request month from the actual balance (44 with $200 extra). Re-run tool-models.py, refresh out.json and its hash in the manifest, and restate A7 answer/takeaway/table/FAQ and the calculator logic: with $200 extra, request after about 44 months ($8,030 if cancelled then), automatic end still 84 months ($15,330 worst case); label the actual-balance request as dependent on written request, good payment history, no junior lien and value evidence. The calculator's 'PMI saved by extra payments' output must be framed as saved only if the servicer grants the early request.
- CR-2 (substantive): At WRITE, run the on-disk 5-Signal check (P1 number+unit, top-half model, counterexample, calculator link, wired Publisher's Take) on every link-source page before editing. For any that fail, either backfill additively with content_gen.py in the same edit (preserving title, h1, slug, prose) or drop that placement. Each of A7, A8, A9 still needs at least 2 inbound links, which the CROSS_LINKS hub lists plus the capital-gains and down-payment spoke edits supply. The A9 decision to leave the compare pages unedited is accepted (3 inbound placements remain).
- CR-3 (substantive): State each scenario's sources and uses in the table (net proceeds, new debt, extra cash from the buyer, cash taken out) so every scenario balances, correct the scenario A label, and have the calculator warn when replacement price exceeds net proceeds plus new debt plus cash paid in. Keep the stated assumption that recognized gain is taxed depreciation-first at the 25% unrecaptured section 1250 ceiling (the saved IRS instructions do not specify ordering; accepted as a disclosed conservative assumption) and keep NIIT, state tax and AMT as stated exclusions.
- CR-4 (minor): Attribute Reg M only to the disclosure definitions and describe the payment formula as the standard lease-payment calculation shown on the page; state the omitted opportunity cost and purchase sales tax in 'What the Calculator Leaves Out'. Keep the 59.5% break-even tied to the stated example inputs.
- REQ-5 (requestCoverage): FAIL: page plan, sources and 66/84/$182.50 base figures are correct, but the extra-payment automatic-termination figures (56 months, $10,220) contradict the saved CFPB source; see CR-1 and CR-2 (link-source 5-Signal verification). Acceptance text itself (66/84 at 0.6%) is satisfiable once CR-1 is fixed.

Publication scope: commit: True, push: True, liveVerification: True, indexNow: True

## Preparation check

| Check | Result | Evidence |
|---|---|---|
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-16-tool-usage/readiness.md) |

Approve this plan to start the listed content work?
