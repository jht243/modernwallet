---
mindmap_pass_date: 2026-11-29
source: "reports/x-trends/2026-11-29-mindmap/brief.txt"
interpreted_brief: "Two surviving X trend scout bullets for themodernwallet.com: (1) enrich /guides/dell-trump-account-250/ with only the verified, genuinely missing 'why my child did not get the Dell $250' material; (2) a new US property-tax assessment appeal guide. The Turkey funds bullet was dropped in MAIN as off-niche."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| The page (updated 2026-10-19) explains who qualifies but not why many parents see no $250: it says no application is needed yet gives no checklist for a missing deposit. It also rounds the income cutoff to 'about $118,000' while Invest America states $117,300 and a Treasury ZIP snapshot of Sept 29 2026 that cannot be updated. Michael Dell reportedly said over 90% of the 25 million children have unclaimed accounts (Newsweek paraphrase of an X post). | Add one section, 'Why you may not see the $250 in your child's account', as a short checklist: account not yet claimed (trumpaccounts.gov: parent/guardian must claim; auto-enrollment alone does not activate); ZIP outside the $117,300 family-income cutoff or snapshot ZIP as of Sept 29 2026 (cannot be updated; last known address if moved); birth year outside 2016-2024; family vs household income mix-up; foster care reserved, details pending, expected next year. Attribute the 'over 90% unclaimed' figure to Dell via Newsweek. Correct 'about $118,000' wording to $117,300 where the sources say so. | update existing body text | /guides/dell-trump-account-250/ | article | short checklist section in the existing guide | short checklist section in the existing guide | Existing page already ranks for the core eligibility intent; the gap is the missing-deposit troubleshooting angle, so enrich rather than add a near-duplicate page. | Autocomplete (estimate, not measured): 'dell trump account 250' 9 completions, band 500-5000/mo, 2026-11-29. Coverage lookup: EXACT SLUG /guides/dell-trump-account-250 in sitemap; no other page covers the missing-deposit intent. | Why don't I see Dell's $250 in my child's Trump Account, and what should I check? | Check, in order: has a parent or guardian claimed the account at trumpaccounts.gov or in the official app (Dell reportedly said over 90% of the 25 million children have unclaimed accounts); is the child born 2016-2024; does the ZIP code Treasury had on Sept 29 2026 have median family income of $117,300 or less (not household income); foster-care funds are reserved and expected next year. | New section directly after the intro and before 'Who Qualifies for the Dell $250' | A1 |
| Readers whose property tax bill jumped have no appeal guide on the site; property-tax-by-state and rental deductions pages cover rates and deductions, not contesting the assessed value. Earlier chart 2026-11-04-podcast deferred 'how-to-appeal-property-taxes' because procedures are set per county/state and needed official sources. | New guide explaining that the appeal targets the assessed value, not the tax rate; how a reassessment raises a bill; the typical steps (read the notice, ask for informal review, file a written appeal by the notice deadline, bring comparable-sales evidence, check exemptions/caps); and a state-by-state table with Washington, Texas and Cook County, Illinois taken from the official pages; everything else is told to follow the notice. | create new content | /guides/property-tax-appeal/ | article | structured guide with comparison table | structured guide with comparison table | SERP read unavailable this run (DataForSEO not configured, see research/serp-property-tax-appeal.json); verdict rests on the on-site coverage gap plus autocomplete, labeled as such. Scope narrowed to official procedures for WA, TX and Cook County. | Autocomplete (estimate, NOT measured, 2026-11-29): 'how to appeal property taxes' 10 completions, band 250-2500/mo; 'property tax appeal' 50-500/mo; 'property tax reassessment' 50-500/mo. SEMRUSH unavailable (no key); DataForSEO no usable volume. Fresh-trend rule: low measured volume does not veto. | My property tax bill jumped 28%, how do I appeal my assessment? | You appeal the assessed value, not the tax rate, and only by the deadline on your notice. Ask the assessor for an informal review, then file the written appeal with the local board, backed by comparable sales or an appraisal; deadlines and caps differ by state (Washington: later of July 1 or 30 days after the value notice; Texas: May 15 or 30 days after the notice is mailed, whichever is later). | Section 1 (opening answer) | A2 |

## Original request and acceptance

Turn the two surviving Grok scout bullets into one narrowly scoped enrichment of the Dell Trump Account guide and one new property tax appeal guide, each verified against primary sources, without invented figures, tests or outcomes.

- **id:** REQ-1
**description:** Bullet 1 [ENRICH /guides/dell-trump-account-250/]: add only genuinely missing, primary-verified material on why parents do not see the Dell $250 (unactivated accounts, ZIP snapshot, family vs household income, foster care). No-addition branch for anything unverifiable (>22M, 10,000/day, ~7 years, ITIN).
**acceptance:** Enrichment row A1 names only items present in research/sources/investamerica-dell-250.txt or trumpaccounts-gov-home.txt; unverified scout figures are in exclusions and not planned.
**actionIds:** - A1
- **id:** REQ-2
**description:** Bullet 2 [NEW]: guide on why reassessments spike property tax bills and how to appeal the assessed value (informal review, written appeal to the board by the local deadline, comparable sales, exemptions/caps), HIGH claim-risk, no invented tests or outcomes.
**acceptance:** New page A2 exists once, duplicate check recorded, every procedural claim maps to the WA DOR, Texas Comptroller or Cook County Board of Review source files; deadlines are described as jurisdiction-specific.
**actionIds:** - A2

### Presentation — A1

**medium:** short checklist section in the existing guide
**placement:** New H2 near the top of the existing guide
**reason:** Parents with a missing deposit need an ordered list of causes, which a short checklist in the existing guide answers without a new page or widget.
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** The causes are fixed facts from Invest America and Treasury sources; no reader input changes a computed result.
**animation:** **decision:** not-useful
**reason:** Static scannable layout answers faster.

### Presentation — A2

**medium:** short checklist section in the existing guide
**placement:** New H2 near the top of the existing guide
**reason:** Parents with a missing deposit need an ordered list of causes, which a short checklist in the existing guide answers without a new page or widget.
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** The causes are fixed facts from Invest America and Treasury sources; no reader input changes a computed result.
**animation:** **decision:** not-useful
**reason:** Static scannable layout answers faster.

## Emerging search patterns (clusters)

- Property-tax cluster on the site is rate/payment and deduction content only (property-tax-by-state-mortgage-payment, rental-property-tax-deductions, minnesota-truth-in-taxation-notice); the appeal and reassessment intent is the open gap. Adjacent autocomplete: 'property tax reassessment' 50-500/mo (estimate). No other cluster this run.

## Exclusions

- Scout figures not verifiable from primary sources and therefore NOT planned: '>22 million of 25 million not activated', '10,000 activations a day', 'nearly seven years', and 'ITIN accepted' (trumpaccounts.gov names SSNs only; Newsweek gives only Dell's 'over 90%' via X; Dell's X post was not retrievable).
- The '$150,000 household' wording: the page already explains the $150,000 to $117,300 change; Newsweek still says household $150,000, so no copied household figure.
- The '28%' bill jump is a viral anecdote with no source; not used as a fact or typical figure.
- Florida (VAB, 25 days), Save Our Homes 3% cap and other states: official pages could not be read (404 / binary PDF); only a search summary exists, so excluded rather than planned.
- Turkey funds bullet dropped in MAIN: non-US reader/off-niche. No tests, testing labels, outcomes or savings promises; no 'Tested' label; no tax-attorney or appraisal-company recommendations or affiliate links.
- No new Dell page: A1 enriches the existing route (no near-duplicate).

## New-page briefs

### A2 — /guides/property-tax-appeal/

**Identity**

**title:** How to Appeal Your Property Tax Assessment
**pageType:** guide
**format:** article
**medium:** structured guide with comparison table

**Reader and answer**

**question:** My property tax bill jumped 28%, how do I appeal my assessment?
**answer:** You appeal the assessed value, not the tax rate, and only by the deadline on your notice. Ask the assessor for an informal review, then file the written appeal with the local board, backed by comparable sales or an appraisal; deadlines and caps differ by state (Washington: later of July 1 or 30 days after the value notice; Texas: May 15 or 30 days after the notice is mailed, whichever is later).
**placement:** Section 1 (opening answer)

**Keyword evidence**

Autocomplete only, estimate NOT measured, 2026-11-29 (scripts/lib/keyword_data.py, SEMRUSH key absent): 'how to appeal property taxes' 250-2500/mo (10 completions, exact match), 'property tax appeal' 50-500, 'property tax reassessment' 50-500. Fresh-trend rule applies; demand labeled estimate.

**SERP and questions**

SERP pull attempted and unavailable (research/serp-property-tax-appeal.json: DataForSEO unavailable); opportunity judged from coverage gap and autocomplete questions. Reader sub-questions: appeal assessed value vs rate, deadline, evidence, what happens at the hearing, what if I lose. Limit: no per-county coverage.

**Why a new page**

Closest routes checked in research/coverage-lookup.txt: /guides/property-tax-by-state-mortgage-payment (rates and payment impact), /guides/minnesota-truth-in-taxation-notice (levy proposal notice, not value appeal), /guides/rental-property-tax-deductions (income tax deductions). None answers 'how do I contest my assessed value'; commits naming the topic: none; past chart deferral explains the need for official sources, now gathered.

**Planned outline**

- **heading:** The short answer: you appeal the value, not the rate
**purpose:** Opening answer, distinguishes assessor value from taxing units setting rates (Texas Comptroller notice wording).
- **heading:** Why a reassessment can spike your bill
**purpose:** Explain market-value reappraisal and that rates are set locally; no 28% claim.
- **heading:** Step-by-step: from notice to hearing
**purpose:** Read notice and deadline, informal conference, written petition, evidence, hearing, further appeal.
- **heading:** What evidence the boards accept
**purpose:** Comparable sales, photographs, sales documents, appraisal reports per WA DOR and Texas Comptroller; 'taxes are too high' is not a ground.
- **heading:** How three official systems differ
**purpose:** Table: Washington, Texas, Cook County IL with filing body, deadline rule, source link.
- **heading:** Caps and exemptions to check on your notice
**purpose:** Texas 10% homestead cap with conditions as the sourced example; others per notice.
- **heading:** If you miss the deadline or lose
**purpose:** Late-filing limits (WA), next-level appeals (WA, TX); consult local official or attorney.

**Contribution and evidence**

Original contribution: one checklist converting three official procedures into a comparable table and a 'what to read on your notice' list, with explicit differences. Primary sources saved at research/sources: WA DOR county board page, Texas Comptroller protests and valuing-property pages, Cook County Board of Review homepage; retrieval 2026-11-29 (tool returned extracts, not full page text).

**Tables, tools or visuals**

One comparison table, columns: Jurisdiction | Who you file with | Deadline rule | Evidence/standard | Next level. Rows only for Washington, Texas, Cook County IL (no cap figures beyond Texas). No calculator: no sourced input rule that predicts a result.

**Testing and review**

No testing claims, no 'Tested' label; guide only summarizes official procedures. HIGH claim-risk (financial/legal-adjacent): independent review per content-review-policy, no outcome or savings promises, includes 'confirm on your own notice/local office' limit; not legal or tax advice. No professional review flag in the site rules for this topic.

**Planned takeaway**

If your bill jumped, your lever is the assessed value: read the notice, find the exact local deadline, and file with comparable-sale evidence. This applies when the assessor's value is above what the home would sell for; it changes if the rise is a rate or levy increase (appeal the value will not fix it) or the deadline has passed.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /guides/property-tax-by-state-mortgage-payment/
**target:** /guides/property-tax-appeal/
**section:** closing section on property tax amounts
**anchor:** how to appeal your property tax assessment
**purpose:** Readers who see a high property tax figure learn they can contest the value.
**inspection:** **path:** src/data/guides.ts
**sha256:** 80122701def31bb9a76de79a08d1b39810fbe09a8d66fb62942e74587dc8baa0
- **source:** /guides/minnesota-truth-in-taxation-notice/
**target:** /guides/property-tax-appeal/
**section:** what to do with the notice
**anchor:** appealing your assessed value
**purpose:** Distinguishes the levy proposal notice from an assessment appeal.
**inspection:** **path:** src/data/guides.ts
**sha256:** 80122701def31bb9a76de79a08d1b39810fbe09a8d66fb62942e74587dc8baa0

**Outbound internal links**

**placements:** - **source:** /guides/property-tax-appeal/
**target:** /guides/property-tax-by-state-mortgage-payment/
**section:** Why a reassessment can spike your bill
**anchor:** property tax by state
**purpose:** Show what a higher bill adds to a monthly payment.
**inspection:** **path:** src/data/guides.ts
**sha256:** 80122701def31bb9a76de79a08d1b39810fbe09a8d66fb62942e74587dc8baa0
- **source:** /guides/property-tax-appeal/
**target:** /guides/minnesota-truth-in-taxation-notice/
**section:** Caps and exemptions to check on your notice
**anchor:** Minnesota Truth-in-Taxation notice
**purpose:** Notice-reading companion for the rate versus value distinction.
**inspection:** **path:** src/data/guides.ts
**sha256:** 80122701def31bb9a76de79a08d1b39810fbe09a8d66fb62942e74587dc8baa0

**Technical and measurement scope**

Route /guides/property-tax-appeal/ via src/data/guides.ts entry, canonical, Article+FAQ schema per site template, sitemap and search-index; baseline GSC clicks/impressions for 'property tax appeal' queries at 0 (new URL); recheck at 28 days.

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
| Preparation check | ✅ Passed | [Full readiness report](reports/x-trends/2026-11-29-mindmap/readiness.md) |

Approve this plan to start the listed content work?
