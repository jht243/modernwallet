---
mindmap_pass_date: 2026-12-07
source: "reports/mindmap-pass/2026-12-07-xtrends-run/brief.txt"
interpreted_brief: "Two trend bullets for a US personal-finance site: (1) the Principal Financial 401(k) access outage after suspicious activity detected Dec 2, 2026: is the money safe, what is delayed, when to escalate to the plan sponsor or DOL EBSA; (2) the Dec 6, 2026 start of 23-hour/5-day exchange trading on Nasdaq and NYSE Arca: how the 9 p.m.-4 a.m. ET overnight session works, order limits, and which brokers offer which overnight route. Facts verified on Principal.com, NYSE Arca/Nasdaq FAQs and broker help pages; no investment advice."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| News-driven plus evergreen: Principal Financial took its website, app, portals and call centers offline after detecting suspicious activity on Dec 2, 2026 (Principal.com notice, KCCI Dec 6). SEMRUSH us 2026-12-07: 'principal 401k' 90,500/mo KD 28; 'principal financial login' 33,100/mo KD 39; 'principal 401k login' 22,200/mo KD 23; 'is my 401k safe' 90/mo KD 47; 'principal outage' est. 500-5,000 (autocomplete band, NOT measured). lookup: no existing page in repo, sitemap or redirects; closest /guides/how-to-check-your-401k-balance covers registries and lost accounts, a different reader goal. Site has no 401(k) outage page. | Create /guides/principal-401k-outage/: opening answer from Principal's own notice, what the outage does and does not block, modeled 3-scenario exposure table with walk-away counterexample, fraud-monitoring steps (Principal guarantee page, EBSA security tips), escalation ladder (plan sponsor, Principal, EBSA 1-866-444-3272), FAQs. [article with comparison tables] | create new content | /guides/principal-401k-outage/ | article | structured guide with comparison table | structured guide with comparison table | winnable (AI Overview present) | DataForSEO 2026-12-07 'principal 401k outage': top domains finimize.com, news.orx.org, actionnews5.com, threads.com, beyondmachines.net, reddit.com, principal.com benefit portal; not forum-dominated; AI Overview present (answer block needed up top); PAA all Principal/bank site-down questions | Is my Principal 401(k) money safe during the outage, and what should I do until access is restored? [PAA 1/6 on-topic (Is the principal website down?); 5/6 off-topic: other banks' online banking; ac 4/4 'is principal 401k outage fixed' question completions on-topic] | Principal says it took systems offline as a precaution after spotting suspicious activity on Dec 2, has mitigated it, and has found no impact to customer data or accounts; it gives no firm restoration date. A week without a view does not change what you own, so only deadline-bound needs (loan, withdrawal, rollover) need escalation to your plan sponsor. Shape: verdict with break-even. | section 1: "Is Your Principal 401(k) Money Safe During the Outage" | A1 |
| News-driven plus evergreen: Nasdaq and NYSE Arca opened overnight sessions at 9 p.m. ET Sunday Dec 6, 2026 (NYSE Arca extended-hours FAQ v5.0, Nasdaq 23/5 FAQ). SEMRUSH us 2026-12-07: 'overnight trading' 880/mo KD 58; 'overnight stock trading' 140/mo KD 56; 'nasdaq 23 hour trading' 110/mo KD 47; '23 hour trading' 40/mo KD 39; '23 hour stock trading' 20/mo KD 0; 'robinhood 24 hour market' 320/mo; head volumes small, fresh-trend rule: low volume does not veto. lookup: no market-wide page; /guides/robinhood-24-hour-trading covers one broker's ATS route (reader goal: Robinhood overnight order rules), linked not duplicated. | Create /guides/23-hour-stock-trading/: exchange schedule and holiday rules, order types and price bands, modeled weekly-hours table by access tier, broker availability table from each broker's own page, risks, who should skip it, FAQs; link /guides/robinhood-24-hour-trading/ and add an inbound link from it. [article with comparison tables] | create new content | /guides/23-hour-stock-trading/ | article | structured guide with comparison table | structured guide with comparison table | winnable (AI Overview present) | DataForSEO 2026-12-07 'overnight stock trading': top domains cnn.com, finance.yahoo.com, interactivebrokers.com, robinhood.com, schwab.com, nasdaq.com; not forum-dominated; AI Overview present; PAA: How can you trade overnight stocks?; Is it good to do overnight trading?; Can we trade stock overnight?; Why is overnight trading risky?. '23 hour stock trading' head is forum/social dominated (youtube, facebook, instagram) | How does 23-hour stock trading work, and which brokers let me use it? [PAA 2/6 on-topic (What is 23 hour trading?; Can you trade stock overnight / How can you trade overnight stocks?); 4/6 off-topic: day-trading income; ac 6/12 question completions on-topic: how 23 hour stock trading works, can you trade stocks 24 hours a day] | Since Sunday Dec 6, 2026 Nasdaq and NYSE Arca run an overnight session from 9 p.m. to 4 a.m. ET Sunday through Thursday evenings, giving about 115 exchange hours a week versus 32.5 regular hours, but only through broker-dealers that route there; market orders are rejected overnight, so use a limit order, and your broker's own route and hours decide what you can actually trade. Shape: mechanism plus pick. | section 1: "How 23-Hour Stock Trading Works" | A2 |

## Original request and acceptance

Give readers two primary-sourced, decision-useful pages on this week's trending finance questions, with 5-signal internal proof, linked to existing 401(k) and Robinhood pages and matching calculators, with no tested claims.

- **id:** REQ-1
**description:** Principal 401(k) outage page: money safety, missed contributions/loans, fraud monitoring, when to escalate to plan sponsor/DOL; verify status with Principal and DOL EBSA; no investment advice.
**acceptance:** New /guides/principal-401k-outage/ answers safety in section 1 from Principal.com's own notice with check date, says what Principal has and has not published about contributions and loans, gives fraud-monitoring steps from Principal's guarantee page and EBSA security tips, escalation path with EBSA 1-866-444-3272, a modeled 3-scenario table with walk-away counterexample, links to 401k balance, loan rules and 401(k) calculators.
**actionIds:** - A1
- **id:** REQ-2
**description:** 23-hour stock trading page: Nasdaq/NYSE Arca overnight session 9pm-4am ET, limit orders only, broker availability; prefer new market-wide page linking the Robinhood 24 Hour Trading guide.
**acceptance:** New /guides/23-hour-stock-trading/ gives the exchange schedule and order rules from NYSE Arca/Nasdaq FAQs, a modeled weekly-hours table by access tier, overnight price-band worked examples, a broker availability table sourced to each broker's own help page with check date and an explicit 'not confirmed' for brokers without a readable primary page, and links the Robinhood guide.
**actionIds:** - A2

### Presentation — A1

**medium:** structured guide with comparison table
**placement:** Opening answer in section 1; modeled 3-scenario table in section 2 (top 40%); what-is-affected table in section 3; fraud steps and escalation in sections 4-5
**reason:** Readers are in one of three finite situations (just looking, a late paycheck deferral, a deadline-bound cash need); a static table maps each to what to do, and our existing 401(k) calculators handle personal numbers by link.
**readerInputs:** - Account balance
- Salary and deferral rate
- Cash-need deadline
**interaction:** **decision:** not-useful
**reason:** Three finite situations at fixed balances answer the decision; readers with their own numbers are sent to the existing 401(k) calculators by link, so no new widget is built.
**animation:** **decision:** not-useful
**reason:** Static tables answer faster; no sequence or changing values that motion would explain.

### Presentation — A2

**medium:** structured guide with comparison table
**placement:** Opening answer in section 1; modeled weekly-hours table in section 2 (top 40%); order-rules and price-band worked examples in section 3; broker table in section 4
**reason:** Readers choose among a finite set of access tiers and brokers; tables let them find theirs. Broker pages change, so the table carries check dates and links.
**readerInputs:** - Broker
- Order type
- Stock price
**interaction:** **decision:** not-useful
**reason:** Finite broker and tier cases are answered by a static table; there is no broker-specific input our tool could verify, so a widget would only restate assumptions.
**animation:** **decision:** not-useful
**reason:** Static tables answer faster; no sequence or changing values that motion would explain.

## Emerging search patterns (clusters)

- Outage-and-account-access cluster: 'principal 401k login' 22,200/mo, 'principal financial login' 33,100/mo, 'principal outage' est. 500-5,000 (autocomplete, NOT measured); served by A1 (create /guides/principal-401k-outage/).
- Overnight trading cluster: 'overnight trading' 880/mo, 'overnight stock trading' 140/mo, 'nasdaq 23 hour trading' 110/mo, '23 hour trading' 40/mo, 'robinhood 24 hour market' 320/mo; served by A2 (create /guides/23-hour-stock-trading/).

## Exclusions

- Lens 3 (vs/alternatives/pricing): no comparable-entity page for A1 (single recordkeeper incident); A2 broker comparison is covered inside the page's broker table, no separate '{broker} vs {broker}' pages created.
- Scout claim 'staged restoration' not asserted: Principal's own notice says it is restoring carefully with no firm timeline and no stage schedule.
- Law-firm and aggregator claims that employers could not submit payroll contributions are unconfirmed (not a Principal statement) and are not asserted; the page says Principal has not published contribution or loan processing status.
- Scout wording '9pm-4am ET Sun-Fri, limit orders only' corrected: session starts Sunday 9 p.m. through Thursday evenings, 8-9 p.m. pause Mon-Thu, close 8 p.m. Friday; market and pegged orders are rejected overnight, other order types per Rule 7.31-E are exchange-eligible and brokers restrict further.
- Fidelity and E*Trade overnight-route claims excluded: no readable primary page (Fidelity pages return 403 to automated fetch); the page says 'not confirmed, check with your broker'.
- 'Nasdaq press release' URL in the scout bullet is a third-party QuoteDaddy item hosted on nasdaq.com press-release path; used only for context, all schedule and rule facts cited to NYSE Arca and Nasdaq FAQs.
- Robinhood 24 Hour Trading guide is not rewritten (update-and-add rule, defended reader goal); it receives a one-sentence inbound link to the new market-wide page in Phase 6.

## New-page briefs

### A1 — /guides/principal-401k-outage/

**Identity**

**title:** Principal 401(k) Outage: Is Your Money Safe and What to Do
**pageType:** guide
**format:** article
**medium:** structured guide with comparison table

**Reader and answer**

**question:** Is my Principal 401(k) money safe during the outage, and what should I do until access is restored? [PAA 1/6 on-topic (Is the principal website down?); 5/6 off-topic: other banks' online banking; ac 4/4 'is principal 401k outage fixed' question completions on-topic]
**answer:** Principal says it took systems offline as a precaution after spotting suspicious activity on Dec 2, has mitigated it, and has found no impact to customer data or accounts; it gives no firm restoration date. A week without a view does not change what you own, so only deadline-bound needs (loan, withdrawal, rollover) need escalation to your plan sponsor. Shape: verdict with break-even.
**placement:** section 1: "Is Your Principal 401(k) Money Safe During the Outage"

**Keyword evidence**

SEMRUSH us 2026-12-07 (KEYWORD_PROVIDERS=semrush,dataforseo): supporting 'principal 401k' 90,500/mo KD 28, 'principal financial login' 33,100/mo KD 39, 'principal 401k login' 22,200/mo KD 23, 'is my 401k safe' 90/mo KD 47, '401k hacked' 20/mo KD 0; primary 'principal 401k outage' / 'principal outage' est. 500-5,000 and 'principal financial outage' est. 150-1,500 are autocomplete bands, source: estimate (autocomplete) NOT measured. Fresh-trend rule: low volume does not veto. Raw: research/volumes.json.

**SERP and questions**

research/serp.json (DataForSEO 2026-12-07): 'principal 401k outage' winnable, AI Overview present, not forum-dominated; 'principal financial outage' forum/social dominated (facebook, instagram) so the page leads with an extractable answer block and operator-voice steps. PAA is 1/6 on-topic (Is the principal website down?); remaining PAA are other banks' outages and are off-topic. Autocomplete research/ac.principal.csv: 'is principal 401k outage fixed' question family.

**Why a new page**

coverage_lookup.py 2026-12-07 (962 repo pages, 993 sitemap routes): no existing home for 'principal 401k outage'; checked commits naming the topic: none. Closest /guides/how-to-check-your-401k-balance/ (finding balances and old accounts) and /guides/401k-loan-rules/ (loan mechanics) serve different reader goals; neither mentions outages. Independent duplicate review is the CHART-REVIEW stage.

**Planned outline**

- **heading:** Is Your Principal 401(k) Money Safe During the Outage
**purpose:** Direct answer from Principal.com's own notice with check date: suspicious activity found Dec 2, systems taken offline proactively, mitigated, no customer data or account impact found, no firm timeline. Paragraph 1 carries the number hook ($5,000 swing on a $100,000 balance in a 5% week, modeled).
- **heading:** What a Week Without Access Costs in Three Situations
**purpose:** Top-half 180-240 word original modeled 3-scenario table (just looking, a 30-day-late paycheck deferral, a deadline-bound $20,000 need) plus explicit walk-away counterexample and What would change our answer; calculator links.
- **heading:** What Principal Has and Has Not Said About Contributions and Loans
**purpose:** Table separating Principal-stated facts from unpublished items (payroll deposits, loans, withdrawals, rollovers); no claim beyond Principal's text; law-firm claims excluded.
- **heading:** How to Watch for Fraud While You Are Locked Out
**purpose:** Principal Customer Protection Guarantee (reimburses unauthorized activity through no fault of your own, with registration and contact-info conditions, 800-547-7754) and DOL EBSA Online Security Tips (register, MFA, alerts, phishing); caution against outage-themed phishing.
- **heading:** When to Escalate to Your Plan Sponsor, Principal or the Labor Department
**purpose:** Ladder: HR/plan sponsor for deadline-bound items, Principal, then EBSA 1-866-444-3272 / askebsa.dol.gov; ERISA trust requirement ('funds must be held in trust'); request documents in writing; concrete next action.

**Contribution and evidence**

Decision gap: readers locked out cannot tell from the news whether they should do anything. Evidence basis: reported (Principal.com notice and Customer Protection Guarantee page, KCCI Dec 6, DOL EBSA Ask EBSA page, ERISA FAQ, EBSA Online Security Tips; checked 2026-12-07) plus modeled worked cases (evidence/principal-401k-outage/outage_model.py and outage_output.json; inputs: balances $25,000/$100,000/$250,000, +/-5% weekly move, 6% deferral, 26 pay periods, 7% assumed return, 30-day delay, $20,000 need). Counterexample: skip escalation if you only need to look at a balance in a diversified or target-date fund. Strongest plausible counterexample tested: Principal's 'no impact' is an investigation finding to date, so the page states it as such and does not promise a final conclusion.

**Tables, tools or visuals**

Table 1 (top half): situation | dollars at stake | what to do. Table 2: item | Principal has said | not published. Table 3: fraud step | source. No new calculator; /retirement/401k-calculator/ and /retirement/401k-early-withdrawal-calculator/ linked for personal numbers.

**Testing and review**

Site permission: _experience.md section G does not license testing of financial or retirement services, so no TESTED format, no 'we tested' wording, no testing schema or byline. Evidence basis is reported (primary sources named) plus our own modeled calculation labeled 'In our internal modeling, we modeled three scenarios...'. Review profile HIGH (consequential retirement/financial claims): independent Phase 4 audit within the shared round budget; no professional-review requirement recorded; educational only, no personalized investment advice. Author ModernWallet Research Desk; reviewer Jonathan Teplitsky MBA with a fresh 2-sentence Publisher's Take registered via mindmap-tracks.py register-reviewer-note.

**Planned takeaway**

Planned takeaway: if your plan is invested and you have no loan, withdrawal or rollover due soon, the outage changes your visibility, not your holdings, so wait for Principal's restoration and watch for phishing; if a dated cash need falls inside the next few weeks, contact your plan sponsor now and EBSA if you cannot reach the administrator. Applies to Principal-recordkept employer plans; not investment advice. Based on our internal modeling of three situations. Would change if Principal reports an impact to accounts or data.

**Inbound internal links**

**required:** 3
**placements:** - **source:** /guides/how-to-check-your-401k-balance/
**target:** /guides/principal-401k-outage/
**section:** Section on checking a current employer balance
**anchor:** what to do if Principal's 401(k) access is down
**purpose:** reader cannot log in to check a balance
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672
- **source:** /guides/401k-loan-rules/
**target:** /guides/principal-401k-outage/
**section:** Section on how long a loan takes to process
**anchor:** Principal 401(k) outage and loan delays
**purpose:** reader needs a loan while access is down
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672
- **source:** /guides/what-happens-to-unvested-401k-money/
**target:** /guides/principal-401k-outage/
**section:** Section on checking your plan account
**anchor:** if your 401(k) provider is offline
**purpose:** reader worried about account access
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672

**Outbound internal links**

**placements:** - **source:** /guides/principal-401k-outage/
**target:** /guides/how-to-check-your-401k-balance/
**section:** What Principal Has and Has Not Said About Contributions and Loans
**anchor:** how to check your 401k balance
**purpose:** reader wants other ways to see their balance
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672
- **source:** /guides/principal-401k-outage/
**target:** /guides/401k-loan-rules/
**section:** What a Week Without Access Costs in Three Situations
**anchor:** 401(k) loan rules
**purpose:** reader with a deadline-bound loan need
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672
- **source:** /guides/principal-401k-outage/
**target:** /retirement/401k-calculator/
**section:** What a Week Without Access Costs in Three Situations
**anchor:** 401(k) calculator
**purpose:** reader modeling own balance and deferral
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a
- **source:** /guides/principal-401k-outage/
**target:** /retirement/401k-early-withdrawal-calculator/
**section:** When to Escalate to Your Plan Sponsor, Principal or the Labor Department
**anchor:** 401(k) early withdrawal calculator
**purpose:** reader weighing a withdrawal while access is down
**inspection:** **path:** src/data/calculators.ts
**sha256:** 9d0985c68591e55b0ade5542e5d6c6d5aefffeefff277701807d04da33ffd31a

**Technical and measurement scope**

Canonical https://www.themodernwallet.com/guides/principal-401k-outage/ via the existing guides data record in src/data/guides.ts (Article + FAQPage schema from existing builder); sitemap auto-built; IndexNow after live verification. Time-sensitive: WRITE and AUDIT must re-fetch principal.com immediately before writing and again before publishing; if Principal reports restoration, reword to past tense with its date. Measurement: baseline not-yet-published, age-matched comparator for the 'principal 401k' family; GSC data unavailable here, recorded as unavailable not zero; no uplift claimed.

### A2 — /guides/23-hour-stock-trading/

**Identity**

**title:** 23-Hour Stock Trading: How the Overnight Session Works
**pageType:** guide
**format:** article
**medium:** structured guide with comparison table

**Reader and answer**

**question:** How does 23-hour stock trading work, and which brokers let me use it? [PAA 2/6 on-topic (What is 23 hour trading?; Can you trade stock overnight / How can you trade overnight stocks?); 4/6 off-topic: day-trading income; ac 6/12 question completions on-topic: how 23 hour stock trading works, can you trade stocks 24 hours a day]
**answer:** Since Sunday Dec 6, 2026 Nasdaq and NYSE Arca run an overnight session from 9 p.m. to 4 a.m. ET Sunday through Thursday evenings, giving about 115 exchange hours a week versus 32.5 regular hours, but only through broker-dealers that route there; market orders are rejected overnight, so use a limit order, and your broker's own route and hours decide what you can actually trade. Shape: mechanism plus pick.
**placement:** section 1: "How 23-Hour Stock Trading Works"

**Keyword evidence**

SEMRUSH us 2026-12-07 (KEYWORD_PROVIDERS=semrush,dataforseo): 'overnight trading' 880/mo KD 58, 'robinhood 24 hour market' 320/mo KD 63, '24 hour stock trading' 170/mo KD 57, 'overnight stock trading' 140/mo KD 56, 'nasdaq 23 hour trading' 110/mo KD 47, '23 hour trading' 40/mo KD 39, '23 hour stock trading' 20/mo KD 0; adjacent 'stock market hours' 22,200/mo KD 66. Fresh-trend rule: head volume small, family is large and new. Raw: research/volumes.json.

**SERP and questions**

research/serp.json (DataForSEO 2026-12-07): 'overnight stock trading' winnable, AI Overview present, top domains cnn.com, finance.yahoo.com, interactivebrokers.com, robinhood.com, schwab.com, nasdaq.com; PAA 4/6 on-topic (How can you trade overnight stocks?, Is it good to do overnight trading?, Can we trade stock overnight?, Why is overnight trading risky?). '23 hour stock trading' head is social-dominated, so the page leads with an extractable answer block. Autocomplete research/ac.23hour.csv.

**Why a new page**

coverage_lookup.py 2026-12-07: no market-wide existing page. Closest /guides/robinhood-24-hour-trading/ (reader goal: one broker's ATS overnight order rules, updated 2026-09-30) and /guides/robinhood-agentic-trading-explained/; both predate the Dec 6 exchange launch and a broker-comparison reader goal is different. Checked commits naming the topic: none. Chosen over enriching the Robinhood guide because the reader asks about the market change and which broker, not about Robinhood only. Independent duplicate review is the CHART-REVIEW stage.

**Planned outline**

- **heading:** How 23-Hour Stock Trading Works
**purpose:** Direct answer: schedule (Sun 9 p.m. ET to Fri 8 p.m., 8-9 p.m. pause Mon-Thu, overnight 9 p.m.-4 a.m.), who can trade (member broker-dealers only), limit-order reality. Paragraph 1 numeric hook: about 115 exchange hours a week versus 32.5 regular.
- **heading:** How Many Hours a Week Each Access Tier Gives You
**purpose:** Top-half 180-240 word original modeled 3-scenario table (no overnight access, ATS-based 24/5, exchange 23/5) with weekly hours and multiple of the regular session, plus walk-away counterexample and calculator link.
- **heading:** Order Types and Price Bands Overnight
**purpose:** NYSE Arca: market and pegged orders rejected; other types per Rule 7.31-E; overnight price bands 20% off reference with $3.00 minimum width, worked $100 and $250 examples; no automatic pauses; risk disclosures; trade-date shift after 9 p.m.
- **heading:** Which Brokers Offer Overnight Trading
**purpose:** Table: Robinhood (Sun 8 p.m.-Fri 8 p.m. ET, ATS, limit only), Schwab thinkorswim (24/5, 800+ stocks and ETFs, limit orders), Webull (8 p.m.-4 a.m. Sun-Thu, limit only, day orders, ATS, select securities), Interactive Brokers (24/5 from Sunday 6 p.m. ET); Fidelity/E*Trade 'not confirmed'; each with link and 2026-12-07 check date; note brokers may route to ATS rather than the new exchange sessions.
- **heading:** Who Should Skip the Overnight Session
**purpose:** Thin liquidity, wider spreads, after-hours news, wash-sale awareness; concrete next action: read your broker's overnight page and place a limit order inside the band; link Robinhood guide.

**Contribution and evidence**

Decision gap: readers hear 'trading 23 hours a day' but cannot tell whether their account can use it or at what risk. Evidence basis: reported (NYSE Arca extended-hours FAQ v5.0 Nov 2026, Nasdaq 23/5 trading hours FAQ, Robinhood, Schwab, Webull and Interactive Brokers help pages; checked 2026-12-07) plus calculated hours and price bands (evidence/23-hour-stock-trading/hours_model.py, hours_output.json). Counterexample: skip overnight if you need a guaranteed fill or trade thin stocks around late news. Strongest plausible counterexample tested: brokers' 'overnight' routes (ATS) are not the exchange session, so the broker table states each broker's route and the page never claims every broker reaches Nasdaq/NYSE Arca.

**Tables, tools or visuals**

Table 1 (top half): access tier | weekly hours | multiple of regular session. Table 2: reference price | lower | upper band. Table 3: broker | overnight window ET | order types | source and check date. Linked calculators: /investing/stock-investment-calculator/.

**Testing and review**

Site permission: _experience.md section G does not license testing of financial or retirement services, so no TESTED format, no 'we tested' wording, no testing schema or byline. Evidence basis is reported (primary sources named) plus our own modeled calculation labeled 'In our internal modeling, we modeled three scenarios...'. Review profile HIGH (consequential retirement/financial claims): independent Phase 4 audit within the shared round budget; no professional-review requirement recorded; educational only, no personalized investment advice. Author ModernWallet Research Desk; reviewer Jonathan Teplitsky MBA with a fresh 2-sentence Publisher's Take registered via mindmap-tracks.py register-reviewer-note.

**Planned takeaway**

Planned takeaway: the exchanges now offer about 115 hours a week, but what you can use depends on your broker's route and order types; if your broker offers it, use limit orders inside the price band and keep size small, and if you need certainty or trade thinly traded names around news, skip overnight. Applies to US-listed stocks and ETFs; not investment advice. Based on our internal modeling of three access tiers. Would change if brokers announce routing to the exchange sessions or the SEC alters the price bands.

**Inbound internal links**

**required:** 3
**placements:** - **source:** /guides/robinhood-24-hour-trading/
**target:** /guides/23-hour-stock-trading/
**section:** The Future of 24/7 Stock Trading and Exchange Approvals
**anchor:** 23-hour stock trading on Nasdaq and NYSE Arca
**purpose:** reader asks about the exchange overnight sessions
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672
- **source:** /guides/is-robinhood-safe/
**target:** /guides/23-hour-stock-trading/
**section:** Section on trading hours and order types
**anchor:** how overnight trading works
**purpose:** reader weighs overnight risk on a broker
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672
- **source:** /guides/robinhood-agentic-trading-explained/
**target:** /guides/23-hour-stock-trading/
**section:** Around-the-clock trading paragraph
**anchor:** exchange 23-hour trading
**purpose:** reader of agent trading asks about stock hours
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672

**Outbound internal links**

**placements:** - **source:** /guides/23-hour-stock-trading/
**target:** /guides/robinhood-24-hour-trading/
**section:** Which Brokers Offer Overnight Trading
**anchor:** Robinhood 24 hour trading
**purpose:** reader wants Robinhood-specific rules
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672
- **source:** /guides/23-hour-stock-trading/
**target:** /guides/is-robinhood-safe/
**section:** Who Should Skip the Overnight Session
**anchor:** whether Robinhood is safe
**purpose:** reader checks broker protections
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672
- **source:** /guides/23-hour-stock-trading/
**target:** /guides/wash-sale-rule-explained/
**section:** Who Should Skip the Overnight Session
**anchor:** wash-sale rule
**purpose:** reader repeat-trading around the clock
**inspection:** **path:** src/data/guides.ts
**sha256:** e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672
- **source:** /guides/23-hour-stock-trading/
**target:** /investing/stock-investment-calculator/
**section:** How Many Hours a Week Each Access Tier Gives You
**anchor:** stock investment calculator
**purpose:** reader modeling a stock position
**inspection:** **path:** src/data/spokes-investing.ts
**sha256:** d32afcaa2216a2a053c7b9ea0ba29e3efb2b66d87e92d865f26073c543f760fd

**Technical and measurement scope**

Canonical https://www.themodernwallet.com/guides/23-hour-stock-trading/ via the existing guides data record in src/data/guides.ts (Article + FAQPage schema from existing builder); sitemap auto-built; IndexNow after live verification. Broker pages change: WRITE and AUDIT re-check each broker page before writing and publishing. Measurement: baseline not-yet-published, age-matched comparator for the 'overnight trading' family; GSC data unavailable here, recorded as unavailable not zero; no uplift claimed.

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-07-xtrends-run/readiness.md) |

Approve this plan to start the listed content work?
