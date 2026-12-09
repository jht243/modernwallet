---
mindmap_pass_date: 2026-12-09
source: "reports/mindmap-pass/run-2026-12-09-xtrends/brief.txt"
interpreted_brief: "Create one new guide explaining the DOL final rule (announced Dec 8, 2026) giving employers an optional safe harbor when selecting 401(k) investment options including alternatives, mainly via target-date funds: it does not require any plan to offer them; published in the Federal Register Dec 10 with effect 65 days later (about Feb 13, 2027, to be confirmed). Neutral, no investment advice; includes modeled fee-drag scenarios and links to the 401(k) calculator."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lookup: no match (coverage_lookup.py, 972 repo pages / 1004 sitemap routes; no existing page on alternatives in 401(k)); site 401(k) guides cover limits and beneficiaries only. SEMRUSH: '401k private equity' 720/mo KD43, 'private equity in 401k' 90/mo KD8. | Create /guides/401k-alternative-investments-dol-rule/ [article with modeled 3-scenario table] explaining the optional safe harbor, target-date delivery, cost and liquidity trade-offs | create new content | /guides/401k-alternative-investments-dol-rule/ | article - answer is a verdict/boundary with a finite scenario table; no inputs change the result enough to need a tool | text + comparison table | text + comparison table | unread (fresh news, SERP not read; no tool volume for the rule itself) | Not read: rule finalized Dec 8, 2026; fresh-trend rule applies; head term '401k private equity' has measured volume 720/mo | What does the DOL's new 401(k) investment rule mean for savers, and will my plan offer private equity? [verb-only — no PAA, no completions; ac 10/10 completions on 'private equity in 401k'] | The final rule is an optional safe harbor for employers choosing investments (including private equity, private credit, real estate or crypto exposure, mainly inside target-date funds); it does not require any plan to offer them, so your plan only changes if your employer chooses to, and extra fund costs are the main saver-side trade-off. [verdict/pick shape: what it changes, with its boundary] | section 1: 'What the DOL 401(k) Alternatives Rule Changes for Savers' | A1 |

## Original request and acceptance

Give 401(k) savers a neutral, dated, source-attributed explanation of the DOL rule, the optional nature of the safe harbor, the likely target-date-fund delivery and the cost/liquidity trade-offs, filling a gap in the site's 401(k) coverage.

- **id:** REQ-1
**description:** New guide covering what the DOL final rule does and does not do (optional safe harbor; not required of any plan; six selection factors; target-date funds)
**acceptance:** Rendered guide opens with the answer in section 1, states plainly that no plan is required to offer alternatives, and attributes each final-rule fact to CNBC or the proposed-rule Federal Register text
**actionIds:** - A1
- **id:** REQ-2
**description:** State dates correctly: Dec 8 announcement, Dec 10 Federal Register publication, effective 65 days later
**acceptance:** Page gives Feb 13, 2027 as the 65-day count with a note to confirm in the Federal Register, and does not assert an unverified date as official
**actionIds:** - A1
- **id:** REQ-3
**description:** Original modeled 3-scenario cost analysis with walk-away counterexample and a link to the 401(k) calculator
**acceptance:** Top-half table of 5/10/15% allocations with 0.05/0.10/0.15 pp fee increases, matching model-output.json, labeled as modeling; walk-away conditions; link to /retirement/401k-calculator/
**actionIds:** - A1

### Presentation — A1

**medium:** text + comparison table
**placement:** Section 1 opening answer, then top-half scenario table before 40% offset
**reason:** Readers want to know whether their plan changes and what it could cost; three finite allocation cases answer the cost question and the break-even is the same ~1.0 pp in each
**readerInputs:** - Private-markets allocation (5/10/15%)
- Fund fee increase (0.05/0.10/0.15 pp)
**interaction:** **decision:** not-useful
**reason:** Three finite allocation cases answer the question and plan fee data is unpublished; readers get their own numbers via a link to the existing /retirement/401k-calculator/ rather than a new tool
**animation:** **decision:** not-useful
**reason:** Static scannable layout answers faster without decorative motion

## Emerging search patterns (clusters)

- No emerging clusters detected this run. Adjacent: 'private equity in 401k' ~90/mo, '401k alternative investments' ~50/mo, 'crypto in 401k' ~50/mo covered inside the one page; separate pages dropped as thin (demand unproven).

## Exclusions

- Separate /crypto-in-401k, /private-credit-in-401k pages: dropped, thin volume (~50/mo), covered by sections of the one guide.
- X post (x.com/USDOL/status/2130389391889874987): not retrievable, not cited.
- Final-rule Federal Register/DOL text: not retrievable pre-publication (dol.gov 403, FR blocked); final-rule claims limited to CNBC-attributed facts and the proposed rule's text.
- Investment advice / allocation recommendations: excluded (YMYL neutral).
- TESTED label: not eligible (financial content, no site permission).

## New-page briefs

### A1 — /guides/401k-alternative-investments-dol-rule/

**Identity**

**title:** 401(k) Alternatives Rule: What the DOL Change Means for Savers
**pageType:** guide
**format:** article - answer is a verdict/boundary with a finite scenario table; no inputs change the result enough to need a tool
**medium:** text + comparison table

**Reader and answer**

**question:** What does the DOL's new 401(k) investment rule mean for savers, and will my plan offer private equity? [verb-only — no PAA, no completions; ac 10/10 completions on 'private equity in 401k']
**answer:** The final rule is an optional safe harbor for employers choosing investments (including private equity, private credit, real estate or crypto exposure, mainly inside target-date funds); it does not require any plan to offer them, so your plan only changes if your employer chooses to, and extra fund costs are the main saver-side trade-off. [verdict/pick shape: what it changes, with its boundary]
**placement:** section 1: 'What the DOL 401(k) Alternatives Rule Changes for Savers'

**Keyword evidence**

Primary: '401k private equity' 720/mo KD43 CPC $13.22 (semrush, 2026-12-09, us). Supporting: 'private equity in 401k' 90/mo KD8; '401k alternative investments' 50/mo KD18; 'crypto in 401k' 50/mo KD32; 'dol 401k alternatives rule' est. 20-200/mo (autocomplete, NOT measured).

**SERP and questions**

SERP not read (fresh news). Autocomplete corroborated 10/10 on 'private equity in 401k'. Question evidence is verb-only (no PAA); flagged weak. FAQ spec: will my employer have to offer it; which funds would hold it; can I opt out; what happens to fees; can I withdraw private holdings early.

**Why a new page**

coverage_lookup.py: no existing page found, 0 redirects, no commits naming the topic; closest are /guides/401k-contribution-limits-2026/ (limits) and /guides/401k-beneficiary-rules/ (beneficiaries), both different reader goals. Enrich-over-new is not possible because no close page covers alternatives; one new page, not a cluster.

**Planned outline**

- **heading:** What the DOL 401(k) Alternatives Rule Changes for Savers
**purpose:** Direct answer: optional safe harbor, no plan required, dates (Dec 8 final, Dec 10 FR, 65 days, about Feb 13, 2027)
- **heading:** Cost of Added Alternatives in a Target-Date Fund: 3 Modeled Scenarios
**purpose:** Top-half 180-240 word model, table, walk-away counterexample, 401(k) calculator link
- **heading:** What the Safe Harbor Actually Covers
**purpose:** Six selection factors, selection not monitoring, brokerage windows excluded (proposed text), litigation protection for employers
- **heading:** How Alternatives Would Reach Your Account
**purpose:** Target-date funds, official 5-15% estimate, no standalone crypto allocation per CNBC, how to check your plan's fund fact sheet
- **heading:** Liquidity, Fees and Valuation Risks
**purpose:** Critics' points attributed; lockups vs job tenure; valuation complexity
- **heading:** Our Takeaway
**purpose:** Conditional answer, who it affects, what would change it
- **heading:** FAQs
**purpose:** Five questions from the spec above

**Contribution and evidence**

Basis: modeled. Fee-drag model (model.py -> model-output.json): $100,000 over 30 years at an assumed 7% gross; 5/10/15% private allocation with 0.05/0.10/0.15 pp added fund cost (CNBC officials' estimates) costs $10,599 / $21,056 / $31,372 in ending balance; break-even sleeve outperformance 1.0 pp a year in every case. Sources checked 2026-12-09: CNBC 2026-12-08 (summary only); 91 FR 16088 proposed rule RIN 1210-AC38 (six factors, brokerage windows excluded, no categorical ERISA restriction, 2026 target-date litigation example). Effective date: Dec 10 + 65 days = Sat Feb 13, 2027 (our arithmetic; confirm in FR). Counterexample: walk away from the added-cost case if the plan offers no alternatives (rule is optional), if you may leave within about 5 years (lockups), or if disclosed fee increase exceeds allocation x 1 pp.

**Tables, tools or visuals**

Top-half table: scenario | private allocation | added fund cost (pp) | extra cost year 1 on $100,000 | 30-year balance cost | break-even sleeve outperformance. Static; link to existing /retirement/401k-calculator/ for own numbers. Labeled modeling with assumptions beside the table.

**Testing and review**

Site _experience.md section G excludes financial services; no TESTED format, no testing schema/byline. Attribution: 'In our internal fee-drag modeling...' (modeled, not tested). Author ModernWallet Research Desk; publisher/reviewer Jonathan Teplitsky per _experience.md; Publisher's Take via register-reviewer-note in WRITE. Review profile: HIGH (consequential retirement/investment claims) - max 2 independent audits. No professional-review flag on this site; page states it is not investment advice.

**Planned takeaway**

For most savers nothing changes unless their employer opts in; where a target-date fund adds a 5-15% private sleeve, our model puts the extra cost at roughly $50-$150 a year per $100,000 and the sleeve must beat the public assets it replaces by about 1 percentage point a year to break even. Applies to participants in plans that add alternatives; changes if the plan's disclosed fees, lockup terms or your time horizon differ. Not investment advice.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /guides/401k-contribution-limits-2026/
**target:** /guides/401k-alternative-investments-dol-rule/
**section:** closing / related reading section
**anchor:** DOL 401(k) alternatives rule
**purpose:** Readers checking 401(k) rules learn about the new investment-selection rule
**inspection:** **path:** src/data/guides.ts
**sha256:** d8c063884bd8f275c63e5d0c73017ce783a756a34362bf4c73c6bbb8f963f729
- **source:** /compare/target-date-fund-vs-sp500/
**target:** /guides/401k-alternative-investments-dol-rule/
**section:** target-date fund discussion
**anchor:** how the DOL rule could add private assets to target-date funds
**purpose:** Target-date fund readers learn what may change inside those funds
**inspection:** **path:** src/data/comparisons.ts
**sha256:** b85ca1e4c8b2d234f53fd75a06d314b820fb70b8e350af003bf96d25c6f673a4

**Outbound internal links**

**placements:** - **source:** /guides/401k-alternative-investments-dol-rule/
**target:** /retirement/401k-calculator/
**section:** Cost of Added Alternatives in a Target-Date Fund
**anchor:** 401(k) calculator
**purpose:** Reader models their own balance and contributions
**inspection:** **path:** src/data/spokes-retirement.ts
**sha256:** 6d22cd38fef36c19f9501d284468467dd1bd3e55b120753692e8b0e80bd7c27c
- **source:** /guides/401k-alternative-investments-dol-rule/
**target:** /guides/401k-contribution-limits-2026/
**section:** How Alternatives Would Reach Your Account
**anchor:** 2026 401(k) contribution limits
**purpose:** Related plan rules
**inspection:** **path:** src/data/guides.ts
**sha256:** d8c063884bd8f275c63e5d0c73017ce783a756a34362bf4c73c6bbb8f963f729
- **source:** /guides/401k-alternative-investments-dol-rule/
**target:** /compare/target-date-fund-vs-sp500/
**section:** How Alternatives Would Reach Your Account
**anchor:** target-date fund vs S&P 500
**purpose:** Compare target-date funds
**inspection:** **path:** src/data/comparisons.ts
**sha256:** b85ca1e4c8b2d234f53fd75a06d314b820fb70b8e350af003bf96d25c6f673a4

**Technical and measurement scope**

New entry in src/data/guides.ts (route /guides/<slug>/, canonical self-referential), Article+FAQ schema per existing guide builder, sitemap entry with lastmod 2026-12-09, IndexNow after live 200. Measurement: new route, status not-yet-published; baseline unavailable (no GSC history), age-matched comparator later; hypothesis: capture '401k private equity' query family (~720/mo) and rule-news queries; no uplift claimed.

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/run-2026-12-09-xtrends/readiness.md) |

Approve this plan to start the listed content work?
