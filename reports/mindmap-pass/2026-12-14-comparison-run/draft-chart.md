---
mindmap_pass_date: 2026-12-14
source: "reports/comparison-content-creator/2026-12-14-brief.md"
interpreted_brief: "Unattended comparison miner brief: 10 NEW versus candidates for themodernwallet.com. After coverage lookup, demand check and primary-source capture, 3 are built (hard vs soft credit inquiry, short-term vs long-term capital gains, prepaid card vs debit card) and 7 are dropped (4 duplicates of existing /compare/ pages, 3 weak-demand or already-answered)."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lookup: no match for hard vs soft inquiry; only /guides/how-to-build-credit-fast and /guides/what-is-a-good-credit-score touch inquiries in passing. Lens 1/3 comparison: hard inquiry vs soft inquiry 390/mo KD31, hard pull vs soft pull 390 KD19, hard vs soft inquiry 140 KD30 (semrush us, 2026-12-14). | Create /compare/hard-vs-soft-credit-inquiry [comparison table/database]: which checks affect scores, how long each stays, rate-shopping window, what to do before applying. | create new content | /compare/hard-vs-soft-credit-inquiry | comparison table/database | text + comparison table | text + comparison table | winnable (AI Overview) | Page one is thin lender and credit-repair sites (thecreditpros, ibusinesslender, answers.com, moneylend, medium), 0 major platforms, AI Overview present with no cited domains; PAA: what do hard inquiries mean, is 3 hard inquiries in 2 months bad, do scores go up when inquiries fall off. | What is the difference between a hard and a soft credit inquiry? [PAA 3/6 on-topic (what do hard inquiries mean, is 3 hard inquiries in 2 months bad, does score go up when they fall off); 3/6 off-topic: loan score thresholds; ac 1/1] | A hard inquiry is a lender review after you apply for credit and can lower your score; a soft inquiry (prescreens, your own checks, existing-account reviews) never does. Shape: verdict with the boundary (hard pulls dent scores by five to ten points on average per myFICO, FICO counts only the last 12 months, rate-shopping for one loan type inside 45 days counts once). | section 1: "Hard Inquiry vs Soft Inquiry at a Glance" | A1 |
| lookup: no dedicated page; only a section 'Short-Term vs Long-Term Capital Gains' inside /compare/ordinary-income-vs-capital-gains-tax (different head intent) and /stock-capital-gains-tax-calculator/. Lens 1 comparison: short term vs long term capital gains 5,400/mo KD70 and the 'tax' variant 1,300 KD51 (semrush us, 2026-12-14). | Create /compare/short-term-vs-long-term-capital-gains [comparison table/database]: holding-period rule, 2026 rates and thresholds, $10,000-gain scenarios, exceptions and timing. | create new content | /compare/short-term-vs-long-term-capital-gains | comparison table/database | text + comparison table | text + comparison table | winnable (AI Overview) | Page one is law-firm and Q&A pages (gdblaw, justanswer, thestreet), 0 forums, AI Overview present with no cited domains; PAA: pay more tax on short- or long-term gains, examples of capital assets, tax on $100,000. | Do you pay more tax on short-term or long-term capital gains? [PAA 3/6 on-topic (short vs long tax, examples of capital assets, how much tax on $100,000); 3/6 off-topic: the 6 year rule, $300,000, avoid taxes; ac 1/1] | Short-term gains (held one year or less) are taxed at ordinary rates of 10% to 37%; long-term gains (held more than one year) at 0%, 15% or 20%. Shape: the figure with its break-even, modeled at three income levels where a $10,000 gain costs $1,200 vs $0, $2,200 vs $1,500 and $3,313 vs $1,500 in 2026 federal tax. | section 1: "Short-Term vs Long-Term Capital Gains Tax in 2026" | A2 |
| lookup: only /compare/credit-card-vs-debit-card and /guides/money-market-account-debit-card; no prepaid-vs-debit page. prepaid card vs debit card 260/mo KD36, prepaid vs debit card 140 KD43 (semrush us, 2026-12-14). | Create /compare/prepaid-card-vs-debit-card [comparison table/database]: where the money sits, fraud liability under Regulation E, deposit insurance, fees, credit reporting and overdraft. | create new content | /compare/prepaid-card-vs-debit-card | comparison table/database | text + comparison table | text + comparison table | winnable (AI Overview) | Page one is fintech and card-issuer blogs (joingerald, weststeincard, getdebit, yeahhub, askthemoneycoach) plus 2 Facebook results, AI Overview present with no cited domains; PAA: is a debit card a prepaid card, pros and cons, which prepaid cards offer overdraft. | What is the difference between a prepaid card and a debit card? [PAA 3/6 on-topic (is a debit card a prepaid card, pros and cons of prepaid, safest prepaid); 3/6 off-topic: overdraft banks, limits; ac 1/1] | A debit card draws on your own bank checking account; a prepaid card draws on a stored balance at a card provider. Both carry Regulation E protection ($50 liability with prompt notice), but a prepaid card gets it only after the provider verifies your identity, and deposit insurance depends on the card. Shape: pick with its boundary. | section 1: "Prepaid Card vs Debit Card at a Glance" | A3 |

## Original request and acceptance

Add only comparison pages that earn incremental organic clicks, with objective primary-sourced answers and no duplicate of existing /compare/ routes.

- **id:** REQ-1
**description:** Reconcile every one of the 10 original candidates with a build or drop disposition and reason
**acceptance:** readiness.md lists all 10 with volumes, coverage evidence and reasons; manifest exclusions repeat the 7 drops
**actionIds:** - A1
- A2
- A3
- **id:** REQ-2
**description:** Build objective comparison table/database pages for candidates with real demand and no existing same-intent page
**acceptance:** Three /compare/ routes with comparison table, top-half 3-scenario model, walk-away counterexample, FAQ from PAA, primary-source links
**actionIds:** - A1
- A2
- A3
- **id:** REQ-3
**description:** Consequential tax and credit claims use primary sources saved verbatim
**acceptance:** IRS, CFPB, Reg E and myFICO page text saved under research/sources and cited in briefs
**actionIds:** - A1
- A2
- A3

### Presentation — A1

**medium:** text + comparison table
**placement:** Top-half scenario table after the opening answer
**reason:** The reader needs a quick yes or no per situation, so a table of who pulls, score effect and visibility fits; no inputs change the answer.
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** Fixed rules, not variable inputs; a static scenario table answers it.
**animation:** **decision:** not-useful
**reason:** Finite scenarios read faster as a static table; motion adds nothing.

### Presentation — A2

**medium:** text + comparison table
**placement:** Top-half scenario table after the opening answer
**reason:** Three finite income levels explain the principle; the existing stock capital gains calculator handles reader-specific inputs and is linked prominently.
**readerInputs:** - Other taxable income
- Filing status
- Gain size
**interaction:** **decision:** not-useful
**reason:** Three finite income scenarios answer the holding-period question; reader-specific inputs are served by linking the existing stock capital gains calculator rather than duplicating it.
**animation:** **decision:** not-useful
**reason:** Finite scenarios read faster as a static table; motion adds nothing.

### Presentation — A3

**medium:** text + comparison table
**placement:** Top-half scenario table after the opening answer
**reason:** Finite attributes (money location, liability, insurance, fees, overdraft) read best as a comparison table plus three reader scenarios.
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** Rules are fixed; fee levels vary by card and are not invented.
**animation:** **decision:** not-useful
**reason:** Finite scenarios read faster as a static table; motion adds nothing.

## Emerging search patterns (clusters)

- Credit inquiry cluster: hard inquiry vs soft inquiry 390; hard pull vs soft pull 390; hard vs soft inquiry 140 (semrush us 2026-12-14). Lever: create /compare/hard-vs-soft-credit-inquiry. Format comparison table/database.
- Capital gains holding-period cluster: short term vs long term capital gains 5,400 (KD70); short term vs long term capital gains tax 1,300 (KD51). Lever: create /compare/short-term-vs-long-term-capital-gains, interlinked with the existing ordinary-income page and stock capital gains calculator.
- Prepaid card cluster: prepaid card vs debit card 260; prepaid vs debit card 140. Lever: create /compare/prepaid-card-vs-debit-card.

## Exclusions

- fixed-rate-vs-adjustable-rate-mortgage: drop, duplicate of /compare/fixed-vs-arm-mortgage
- lease-vs-buy-a-car: drop, duplicate of /compare/buying-vs-leasing-a-car and /compare/auto-loan-vs-lease
- fico-vs-vantagescore: drop, duplicate of /compare/fico-score-vs-vantagescore
- rent-vs-buy-a-home: drop, duplicate of /compare/renting-vs-buying and /rent-vs-buy-calculator/
- fiduciary-vs-broker: drop, weak demand (110/mo) and answered by /guides/what-is-a-fiduciary and /guides/what-is-a-cfp
- cash-back-vs-travel-rewards-credit-cards: drop, weak demand (110/mo); roundups cover it; point valuations not primary-sourced
- wire-transfer-vs-check: drop, weak demand (50/mo); wire mechanics covered by /compare/ach-vs-wire-transfer
- Pure source-only exemptions not used: all three pages are non-exempt comparison pages carrying the 5-signal model. No TESTED label or testing claims on any page (financial/legal topics are excluded by _experience.md section G).

## New-page briefs

### A1 — /compare/hard-vs-soft-credit-inquiry

**Identity**

**title:** Hard vs Soft Credit Inquiry: What Each Does to Your Score
**pageType:** comparison
**format:** comparison table/database
**medium:** text + comparison table

**Reader and answer**

**question:** What is the difference between a hard and a soft credit inquiry? [PAA 3/6 on-topic (what do hard inquiries mean, is 3 hard inquiries in 2 months bad, does score go up when they fall off); 3/6 off-topic: loan score thresholds; ac 1/1]
**answer:** A hard inquiry is a lender review after you apply for credit and can lower your score; a soft inquiry (prescreens, your own checks, existing-account reviews) never does. Shape: verdict with the boundary (hard pulls dent scores by five to ten points on average per myFICO, FICO counts only the last 12 months, rate-shopping for one loan type inside 45 days counts once).
**placement:** section 1: "Hard Inquiry vs Soft Inquiry at a Glance"

**Keyword evidence**

Primary hard inquiry vs soft inquiry (390/mo, KD31); supporting hard pull vs soft pull (390, KD19), hard vs soft inquiry (140, KD30). SEMRUSH us, 2026-12-14, measured.

**SERP and questions**

SERP read 2026-12-14: winnable, AI Overview present, no forum domination; PAA on hard inquiries meaning, 3 in 2 months, scores rising when inquiries fall off. Opportunity: thin competitors; limit: AI Overview will answer the basic definition.

**Why a new page**

Closest existing: /guides/what-is-a-good-credit-score (score ranges), /guides/how-to-build-credit-fast (inquiries in passing), /compare/fico-score-vs-vantagescore (models). None answers hard vs soft; coverage_lookup shows no match; git log shows no commit naming the topic. Independent duplicate review is the chart reviewer's.

**Planned outline**

- **heading:** Hard Inquiry vs Soft Inquiry at a Glance
**purpose:** Opening answer plus P1 hook: five to ten points average (myFICO), two years on report, 12 months scored
- **heading:** What Happens to Your Score in Three Scenarios
**purpose:** 180-240 word 3-scenario model and table: one mortgage rate shop in 45 days, five credit card applications in 45 days, checking your own report weekly, with walk-away counterexample
- **heading:** Which Checks Are Hard and Which Are Soft
**purpose:** Table of who pulls and visibility (CFPB list)
- **heading:** How Rate Shopping Windows Treat Hard Inquiries
**purpose:** 45-day newer FICO, 14-day older FICO, same loan type only, not credit cards
- **heading:** How to Apply Without Stacking Hard Inquiries
**purpose:** Prequalify with soft pulls, sequence applications, our takeaway
- **heading:** Hard vs Soft Inquiry FAQs
**purpose:** On-topic PAA verbatim: what do hard inquiries mean, is 3 in 2 months bad, do scores recover when they fall off

**Contribution and evidence**

Decision gap: readers cannot tell which checks hurt and how many are too many. Evidence basis: reported (CFPB inquiry definitions, myFICO 5-10 points, 45/14-day windows, 12-month scoring) plus modeled counting scenarios using those rules; no VantageScore figures. Sources saved: research/sources/cfpb-hard-inquiry.txt, myfico-hard-inquiries-how-long.txt, myfico-manage-inquiries.txt, myfico-credit-checks-inquiries.txt (retrieved 2026-12-14).

**Tables, tools or visuals**

Comparison table: rows Who triggers it, Needs your application, Score effect, Visible to lenders, Stays on report, Counted by FICO, Examples. Scenario table: scenario, inquiries counted, expected effect from the sourced rule. No calculator; links to /compare/fico-score-vs-vantagescore. Counterexample: rate-shopping grouping does not apply to credit cards, so five card applications count five.

**Testing and review**

Site permission: _experience.md section G does not license testing claims for financial or legal topics, so no TESTED label, howWeTested or measured claims. Basis modeled/reported with visible 'In our internal scenario analysis, we modeled...' attribution and method inputs beside the table. Review profile HIGH (consequential tax or credit claims, primary sources). No professional-review requirement is configured for this site; no personalised advice.

**Planned takeaway**

Answer: hard inquiries cost a few points for a limited time, soft ones cost none; for a single mortgage or auto loan shop inside the window the cost is one inquiry. Applies to anyone about to apply for credit; changes if applying for several cards (each counts) or if the lender uses an older FICO version (14-day window).

**Inbound internal links**

**required:** 2
**placements:** - **source:** /guides/what-is-a-good-credit-score
**target:** /compare/hard-vs-soft-credit-inquiry
**section:** How to Check Your Score for Free
**anchor:** hard vs soft inquiry
**purpose:** Reader checking own score wonders if checking hurts
**inspection:** **path:** src/data/guides.ts
**sha256:** ac316bc188fc8c67bb65eadf9fc0a6c26ab380b516566766e431db14c0724c82
- **source:** /guides/how-to-build-credit-fast
**target:** /compare/hard-vs-soft-credit-inquiry
**section:** Requesting Higher Credit Limits Without Adding Debt
**anchor:** hard inquiry versus soft inquiry
**purpose:** Limit requests may trigger a hard pull
**inspection:** **path:** src/data/guides.ts
**sha256:** ac316bc188fc8c67bb65eadf9fc0a6c26ab380b516566766e431db14c0724c82
- **source:** /guides/does-closing-a-credit-card-hurt-your-credit-score
**target:** /compare/hard-vs-soft-credit-inquiry
**section:** Steps to Reduce Score Impact When Closing an Account
**anchor:** hard and soft inquiries
**purpose:** Opening a replacement card adds a hard inquiry
**inspection:** **path:** src/data/guides.ts
**sha256:** ac316bc188fc8c67bb65eadf9fc0a6c26ab380b516566766e431db14c0724c82

**Outbound internal links**

**placements:** - **source:** /compare/hard-vs-soft-credit-inquiry
**target:** /guides/what-is-a-good-credit-score
**section:** Which Checks Are Hard and Which Are Soft
**anchor:** FICO score ranges
**purpose:** Reader wants ranges context
**inspection:** **path:** src/data/guides.ts
**sha256:** ac316bc188fc8c67bb65eadf9fc0a6c26ab380b516566766e431db14c0724c82
- **source:** /compare/hard-vs-soft-credit-inquiry
**target:** /compare/fico-score-vs-vantagescore
**section:** How Rate Shopping Windows Treat Hard Inquiries
**anchor:** FICO Score vs VantageScore
**purpose:** Different scoring models treat windows differently
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 8528b1d9a3a499beb2e8cd849854202d30bca46258d63567c4ab7d27a877a90f

**Technical and measurement scope**

Register in src/data/comparisons.ts (existing ComparisonEntry shape, route /compare/<slug>/), canonical self-referential via the compare template, Article and FAQ schema from the template, sitemap lastmod today, IndexNow after live 200. Publisher's Take registered in src/data/reviewer-notes.ts under /compare/<slug>/ and bare slug. Growth: not-yet-published, age-matched comparator, day-28/56 windows after deployment; no uplift claimed.

### A2 — /compare/short-term-vs-long-term-capital-gains

**Identity**

**title:** Short-Term vs Long-Term Capital Gains Tax Rates in 2026
**pageType:** comparison
**format:** comparison table/database
**medium:** text + comparison table

**Reader and answer**

**question:** Do you pay more tax on short-term or long-term capital gains? [PAA 3/6 on-topic (short vs long tax, examples of capital assets, how much tax on $100,000); 3/6 off-topic: the 6 year rule, $300,000, avoid taxes; ac 1/1]
**answer:** Short-term gains (held one year or less) are taxed at ordinary rates of 10% to 37%; long-term gains (held more than one year) at 0%, 15% or 20%. Shape: the figure with its break-even, modeled at three income levels where a $10,000 gain costs $1,200 vs $0, $2,200 vs $1,500 and $3,313 vs $1,500 in 2026 federal tax.
**placement:** section 1: "Short-Term vs Long-Term Capital Gains Tax in 2026"

**Keyword evidence**

Primary short term vs long term capital gains (5,400/mo, KD70); supporting short term vs long term capital gains tax (1,300, KD51). SEMRUSH us, 2026-12-14, measured.

**SERP and questions**

SERP read 2026-12-14: winnable, thin law-firm and Q&A pages, AI Overview present, PAA on which is taxed more and tax on $100,000. Opportunity: concrete 2026 figures; limit: KD70 head term.

**Why a new page**

Closest existing: /compare/ordinary-income-vs-capital-gains-tax (reader question: ordinary vs capital buckets; short vs long is one section there), /stock-capital-gains-tax-calculator/ (tool), /guides/tax-loss-harvesting. Different reader goal: holding-period decision. Page will link the existing page for the bucket question and not repeat it. No commits name the topic. Independent duplicate review is the chart reviewer's.

**Planned outline**

- **heading:** Short-Term vs Long-Term Capital Gains Tax in 2026
**purpose:** Opening answer with P1 hook (10% to 37% vs 0/15/20%, one-year rule)
- **heading:** What a $10,000 Gain Costs at Three Income Levels
**purpose:** 180-240 word 3-scenario model + table from calc-output.json, with walk-away counterexample and link to the stock capital gains calculator
- **heading:** How the One-Year Holding Period Is Counted
**purpose:** Day after acquisition through disposal; exceptions pointer (gifts, inherited, commodity futures)
- **heading:** 2026 Long-Term Rate Thresholds by Filing Status
**purpose:** Table of zero/15% maximums from Rev. Proc. 2025-32 and the 3.8% NIIT thresholds
- **heading:** When Waiting Past One Year Is Not Worth It
**purpose:** Concentration, price risk, losses offsetting gains; link tax loss harvesting
- **heading:** Short-Term vs Long-Term Capital Gains FAQs
**purpose:** On-topic PAA: which is taxed more, examples of capital assets, tax on $100,000 at stated assumptions

**Contribution and evidence**

Decision gap: reader cannot see in dollars what waiting a day past one year saves. Evidence basis: calculated, executed script evidence/short-term-vs-long-term-capital-gains/calc.py with output calc-output.json (single filer 2026, federal only, other taxable income 30k/90k/250k, $10,000 gain: short 1,200/2,200/3,313.25; long 0/1,500/1,500; NIIT 380 at the 250k level). Sources saved: irs-topic-409.txt, irs-rev-proc-2025-32.txt (zero rate to $49,450 single, 15% to $545,500), irs-newsroom-2026-inflation-adjustments.txt (brackets), irs-topic-559-net-investment-income-tax.txt, irs-pub-550.txt, irs-form-8949-instructions.txt (retrieved 2026-12-14).

**Tables, tools or visuals**

Comparison table: rows Holding period, Tax rate, 2026 federal rates, Where reported (Form 8949, Schedule D), NIIT exposure, Losses. Scenario table from calc-output.json. Inputs and formula stated beside the table; stacking method disclosed. Counterexample: waiting loses when the price drop exceeds the tax saved (on the $90,000 scenario the saving is 7% of the gain). Existing /stock-capital-gains-tax-calculator/ linked for reader inputs.

**Testing and review**

Site permission: _experience.md section G does not license testing claims for financial or legal topics, so no TESTED label, howWeTested or measured claims. Basis modeled/reported with visible 'In our internal scenario analysis, we modeled...' attribution and method inputs beside the table. Review profile HIGH (consequential tax or credit claims, primary sources). No professional-review requirement is configured for this site; no personalised advice.

**Planned takeaway**

Answer: long-term is cheaper in all three modeled cases, saving $700 to $1,813 on a $10,000 gain; worth waiting for sellers within weeks of the one-year mark with no reason to sell, not worth it when the price risk exceeds the saving or the asset is in a retirement account. Applies to federal tax on taxable-account sales; state tax and NIIT can change it.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /compare/ordinary-income-vs-capital-gains-tax
**target:** /compare/short-term-vs-long-term-capital-gains
**section:** Short-Term vs Long-Term Capital Gains
**anchor:** short-term vs long-term capital gains
**purpose:** Dedicated page for the holding-period question
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 8528b1d9a3a499beb2e8cd849854202d30bca46258d63567c4ab7d27a877a90f
- **source:** /guides/tax-loss-harvesting
**target:** /compare/short-term-vs-long-term-capital-gains
**section:** What a Harvested Loss Is Worth at 0%, 15% and 20%
**anchor:** short-term versus long-term gains
**purpose:** Loss value depends on the gain's holding period
**inspection:** **path:** src/data/guides.ts
**sha256:** ac316bc188fc8c67bb65eadf9fc0a6c26ab380b516566766e431db14c0724c82
- **source:** /stock-capital-gains-tax-calculator/
**target:** /compare/short-term-vs-long-term-capital-gains
**section:** howItWorks (calculator body)
**anchor:** short-term vs long-term comparison
**purpose:** Calculator readers who want the side-by-side explainer
**inspection:** **path:** src/data/calculators.ts
**sha256:** 865567eda600a3f2dc8d81347116f3577c711edd236d39d8a42aff4ec9381d43

**Outbound internal links**

**placements:** - **source:** /compare/short-term-vs-long-term-capital-gains
**target:** /stock-capital-gains-tax-calculator/
**section:** What a $10,000 Gain Costs at Three Income Levels
**anchor:** stock capital gains tax calculator
**purpose:** Matched site calculator for the reader's own numbers
**inspection:** **path:** src/data/calculators.ts
**sha256:** 865567eda600a3f2dc8d81347116f3577c711edd236d39d8a42aff4ec9381d43
- **source:** /compare/short-term-vs-long-term-capital-gains
**target:** /compare/ordinary-income-vs-capital-gains-tax
**section:** 2026 Long-Term Rate Thresholds by Filing Status
**anchor:** ordinary income vs capital gains tax
**purpose:** Bucket question and brackets
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 8528b1d9a3a499beb2e8cd849854202d30bca46258d63567c4ab7d27a877a90f
- **source:** /compare/short-term-vs-long-term-capital-gains
**target:** /guides/tax-loss-harvesting
**section:** When Waiting Past One Year Is Not Worth It
**anchor:** tax loss harvesting
**purpose:** Offsetting gains with losses
**inspection:** **path:** src/data/guides.ts
**sha256:** ac316bc188fc8c67bb65eadf9fc0a6c26ab380b516566766e431db14c0724c82

**Technical and measurement scope**

Register in src/data/comparisons.ts (existing ComparisonEntry shape, route /compare/<slug>/), canonical self-referential via the compare template, Article and FAQ schema from the template, sitemap lastmod today, IndexNow after live 200. Publisher's Take registered in src/data/reviewer-notes.ts under /compare/<slug>/ and bare slug. Growth: not-yet-published, age-matched comparator, day-28/56 windows after deployment; no uplift claimed.

### A3 — /compare/prepaid-card-vs-debit-card

**Identity**

**title:** Prepaid Card vs Debit Card: Protections, Fees and Limits
**pageType:** comparison
**format:** comparison table/database
**medium:** text + comparison table

**Reader and answer**

**question:** What is the difference between a prepaid card and a debit card? [PAA 3/6 on-topic (is a debit card a prepaid card, pros and cons of prepaid, safest prepaid); 3/6 off-topic: overdraft banks, limits; ac 1/1]
**answer:** A debit card draws on your own bank checking account; a prepaid card draws on a stored balance at a card provider. Both carry Regulation E protection ($50 liability with prompt notice), but a prepaid card gets it only after the provider verifies your identity, and deposit insurance depends on the card. Shape: pick with its boundary.
**placement:** section 1: "Prepaid Card vs Debit Card at a Glance"

**Keyword evidence**

Primary prepaid card vs debit card (260/mo, KD36); supporting prepaid vs debit card (140, KD43). SEMRUSH us, 2026-12-14, measured.

**SERP and questions**

SERP read 2026-12-14: winnable, issuer and fintech blogs plus Facebook, AI Overview present; PAA: is a debit card a prepaid card, prepaid pros and cons, overdraft. Opportunity: primary-sourced liability and insurance answer; limit: fee levels vary by card.

**Why a new page**

Closest existing: /compare/credit-card-vs-debit-card (credit vs debit), /guides/money-market-account-debit-card (MMA debit access). Neither addresses stored-value prepaid accounts. No commits name the topic. Independent duplicate review is the chart reviewer's.

**Planned outline**

- **heading:** Prepaid Card vs Debit Card at a Glance
**purpose:** Opening answer with P1 hook: $50 liability with prompt notice, up to $500 if late; prepaid only after identity verification
- **heading:** What Happens After Fraud: Three Scenarios
**purpose:** 180-240 word 3-scenario model and table: verified prepaid reported within two business days, unverified prepaid, debit card reported late; walk-away counterexample
- **heading:** Where the Money Sits and Who Insures It
**purpose:** Bank checking account (FDIC up to $250,000 per CFPB) vs prepaid pass-through that depends on the card
- **heading:** Fees, Credit Reporting and Overdraft Compared
**purpose:** Prepaid fees per CFPB guidance, no overdraft by default; no invented fee amounts
- **heading:** Who Should Pick Which
**purpose:** Takeaway by reader situation
- **heading:** Prepaid Card vs Debit Card FAQs
**purpose:** On-topic PAA: is debit a prepaid card, pros and cons of prepaid, safest prepaid

**Contribution and evidence**

Decision gap: readers assume both carry identical protection. Evidence basis: reported (CFPB prepaid pages, Regulation E 1005.6 and 1005.18) plus modeled liability scenarios from the Regulation E tiers; no fee figures. Sources saved: cfpb-prepaid-cards.txt, cfpb-prepaid-know-your-rights.txt, cfpb-prepaid-rule.txt, cfpb-reg-e-1005-6-liability.txt, cfpb-reg-e-1005-18-prepaid.txt (retrieved 2026-12-14). Write must re-read 1005.18 to state the verification condition and 120-day option exactly.

**Tables, tools or visuals**

Comparison table: rows Funded from, Federal fraud protection, Deposit insurance, Fees, Overdraft, Builds credit, Best for. Scenario table of liability under the Reg E tiers. Counterexample: an unverified prepaid account may lack the liability limit, so a reader holding a large balance on one should skip it.

**Testing and review**

Site permission: _experience.md section G does not license testing claims for financial or legal topics, so no TESTED label, howWeTested or measured claims. Basis modeled/reported with visible 'In our internal scenario analysis, we modeled...' attribution and method inputs beside the table. Review profile HIGH (consequential tax or credit claims, primary sources). No professional-review requirement is configured for this site; no personalised advice.

**Planned takeaway**

Answer: pick a debit card on a bank checking account for everyday spending and the strongest default protection; pick a prepaid card for budgeting, teens or no bank account, after confirming verification and deposit insurance. Changes if the prepaid provider has not completed verification (limits may not apply) or the card is not insured.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /compare/credit-card-vs-debit-card
**target:** /compare/prepaid-card-vs-debit-card
**section:** What Happens When a Card Is Stolen
**anchor:** prepaid card vs debit card
**purpose:** Stolen-card readers compare other card types
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 8528b1d9a3a499beb2e8cd849854202d30bca46258d63567c4ab7d27a877a90f
- **source:** /guides/money-market-account-debit-card
**target:** /compare/prepaid-card-vs-debit-card
**section:** MMA with debit card vs checking account: which should hold your cash?
**anchor:** prepaid card versus debit card
**purpose:** Readers weighing card types for cash access
**inspection:** **path:** src/data/guides.ts
**sha256:** ac316bc188fc8c67bb65eadf9fc0a6c26ab380b516566766e431db14c0724c82

**Outbound internal links**

**placements:** - **source:** /compare/prepaid-card-vs-debit-card
**target:** /compare/credit-card-vs-debit-card
**section:** Who Should Pick Which
**anchor:** credit card vs debit card
**purpose:** Third card type
**inspection:** **path:** src/data/comparisons.ts
**sha256:** 8528b1d9a3a499beb2e8cd849854202d30bca46258d63567c4ab7d27a877a90f
- **source:** /compare/prepaid-card-vs-debit-card
**target:** /guides/money-market-account-debit-card
**section:** Where the Money Sits and Who Insures It
**anchor:** money market accounts with debit cards
**purpose:** Bank-held funds alternative
**inspection:** **path:** src/data/guides.ts
**sha256:** ac316bc188fc8c67bb65eadf9fc0a6c26ab380b516566766e431db14c0724c82

**Technical and measurement scope**

Register in src/data/comparisons.ts (existing ComparisonEntry shape, route /compare/<slug>/), canonical self-referential via the compare template, Article and FAQ schema from the template, sitemap lastmod today, IndexNow after live 200. Publisher's Take registered in src/data/reviewer-notes.ts under /compare/<slug>/ and bare slug. Growth: not-yet-published, age-matched comparator, day-28/56 windows after deployment; no uplift claimed.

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

Publication scope: commit: True, push: True, liveVerification: True, indexNow: True

## Preparation check

| Check | Result | Evidence |
|---|---|---|
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-14-comparison-run/readiness.md) |

Approve this plan to start the listed content work?
