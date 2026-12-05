---
mindmap_pass_date: 2026-12-05
source: "reports/mindmap-pass/runs/2026-12-05-xtrends/brief.txt"
interpreted_brief: "HUD announced (Dec 4, 2026, no. 26-103) 2027 FHA forward-mortgage limits: $556,010 one-unit floor and $1,283,100 ceiling for case numbers assigned on or after Jan 1, 2027. The site has a 2027 conforming-limit guide but nothing on FHA limits. Build one new guide that tells a reader how to find their county limit and what changes when a purchase sits at the edge, with a modeled 3-scenario table, walk-away counterexample, fha-calculator link and Publisher's Take. Source modality: X-trends scout bullet (untrusted); every figure re-verified on HUD, NAHB, FHFA and HUD handbook/ML primary text."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| No page on the site answers FHA loan limits. Lens 1 direct intent plus news-driven (HUD no. 26-103, Dec 4, 2026). Cluster: fha loan limits 2027 / fha loan limit by county / does fha loan limit include ufmip (autocomplete est. 150-1500, 250-2500 and 500-5000/mo bands, source: estimate (autocomplete) NOT measured; SEMRUSH and DataForSEO unavailable). Diagnosis: readers searching the new limits find only HUD tables; /guides/conforming-loan-limit-2027/ covers the conventional limit only and /mortgage/fha-calculator/ still carries 2024 FHA limits. lookup: no match (coverage_lookup, 937 repo pages / 963 sitemap routes, 0 redirects); parent/sibling /guides/conforming-loan-limit-2027/ reader goal = conventional/jumbo threshold, different loan program; closest FHA pages are /mortgage/fha-calculator/ (payment with MIP) and /compare/fha-vs-conventional-loan/ (program choice, 2025 limits). Prior commits touching this route: none. | Create /guides/fha-loan-limits-2027/ targeting 'FHA loan limits 2027' under the mortgage guides as an article with a modeled 3-scenario table; links to fha-calculator, conforming-loan-limit-2027 and fha-vs-conventional-loan | create new content | /guides/fha-loan-limits-2027/ | article - the reader needs a figure with its boundary (limit lookup plus what happens at the edge); a finite 3-scenario table answers it without a new tool, and the existing fha-calculator already covers payment inputs | text + comparison table | text + comparison table | unread (DataForSEO unavailable) | SERP not readable this run (no DataForSEO credentials); demand from live Google Autocomplete only (47 on-topic question completions incl. does the fha loan limit include the upfront mip). Likely page one: hud.gov, nahb.org, lenders; AI Overview unknown. | What is the FHA loan limit in my county for 2027, and what happens if the home I want costs more than it? [PAA unread - DataForSEO unavailable; ac 47/47 on-topic question completions (7 'what is the limit in <place>', 2 'does it include UFMIP/down payment'); dominant pattern = figure] | One-unit FHA limits for 2027 run from $556,010 (floor counties) to $1,283,100 (ceiling counties) for case numbers assigned on or after Jan 1, 2027, and the limit caps the base loan before financed upfront MIP (figure with its boundary): at 3.5% down a floor-county buyer tops out near a $576,176 price, and above that needs more cash or a different loan. | section 1: "2027 FHA Loan Limits at a Glance" | A1 |
| Three existing pages discuss FHA or conforming limits but cannot reach the new page: /guides/conforming-loan-limit-2027/ (Find Your County Limit, conventional only), /mortgage/fha-calculator/ (limits FAQ cites 2024 figures) and /compare/fha-vs-conventional-loan/ (Loan Limits section, 2025 figures). lookup: strongest matches are these three pages. | Add one natural inbound link to /guides/fha-loan-limits-2027/ from each of the three pages (link-only edits, no date bump, no body rewrite) | add internal links | src/data/guides.ts; src/data/spokes-mortgage.ts; src/data/comparisons.ts | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | A2 |

## Original request and acceptance

Capture 2027 FHA loan-limit search interest with an accurate, original guide that answers the county-limit question and edge-of-limit consequences, wired to the fha-calculator, conforming-limit guide and FHA vs conventional comparison.

- **id:** REQ-1
**description:** One new guide /guides/fha-loan-limits-2027/ confirming the $556,010 floor and $1,283,100 ceiling from HUD primary sources, effective for case numbers assigned from Jan 1, 2027
**acceptance:** Rendered page states both figures with HUD no. 26-103 cited, plus the multi-unit table and the case-number effective date; P1 contains a number+unit hook
**actionIds:** - A1
- **id:** REQ-2
**description:** Cover the limit in the reader's county (how to find it) and what changes for buyers right at the edge
**acceptance:** Section 1 answers the county/edge question; top-half modeled 3-scenario table (floor fits, floor overshoots, ceiling county) with explicit walk-away counterexample; labeled modeled, no testing claim
**actionIds:** - A1
- **id:** REQ-3
**description:** Cross-link /guides/conforming-loan-limit-2027/, the fha-calculator spoke and fha-vs-conventional-loan; matching calculator link; Publisher's Take registered
**acceptance:** New page links all three outbound; each of three existing pages carries an inbound link to the new page; reviewer note registered via mindmap-tracks.py register-reviewer-note
**actionIds:** - A1
- A2

### Presentation — A1

**medium:** text + comparison table
**placement:** Section 1 opening answer, then modeled 3-scenario table within the top 40 percent of the page
**reason:** The reader needs their county limit and a clear read on what happens at the edge; three finite cases (fits, overshoots, ceiling county) show the decision-changing numbers, and the existing fha-calculator handles reader-adjustable payment inputs
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** Three finite cases show the limit boundary (cap on base loan before UFMIP) that a payment calculator does not enforce; the existing /mortgage/fha-calculator/ is linked beside the table for reader-adjustable price, down payment and rate, so a second widget would duplicate it
**animation:** **decision:** not-useful
**reason:** Three fixed scenarios read faster as a table; no changing sequence to animate

## Emerging search patterns (clusters)

- FHA loan limit lookup (fha loan limits 2027; fha loan limit by county; fha loan limit 2027): news-driven release, existing coverage none, lever create new content -> /guides/fha-loan-limits-2027/ [article, text + comparison table]; demand source: autocomplete estimate, NOT measured
- FHA limit mechanics (does fha loan limit include ufmip / down payment): answered inside the same page (Handbook 4000.1 base-loan rule), no separate page
- Sideways formula (Lens 2b): no transferable modifier wrapper in this brief
- Lens 3: entity FHA loan; vs/alternatives/pricing already covered by /compare/fha-vs-conventional-loan/, /compare/fha-loan-vs-va-loan/, /compare/usda-loan-vs-fha-loan/ and /mortgage/fha-calculator/; no new vs/alternatives row (see exclusions)

## Exclusions

- HECM 2027 maximum claim amount ($1,283,100): mentioned in one sentence only; reverse-mortgage intent not a separate page this run
- County-by-county limit values: the HUD lookup form could not be queried programmatically, so no county figures are published; the page sends readers to HUD's FHA loan limits lookup (CY2027)
- 2027 annual-MIP base-loan threshold: HUD ML 2023-05 ties the threshold to the national conforming limit ($726,200 in 2023); the 2027 threshold value was not found in a primary source, so the page models only scenarios far from any threshold and tells readers to confirm with their lender
- FHA vs conventional, FHA vs VA, USDA vs FHA and an 'FHA loan limit' vs 'conforming limit' standalone comparison: already shipped (/compare/fha-vs-conventional-loan/, /compare/fha-loan-vs-va-loan/, /compare/usda-loan-vs-fha-loan/, /guides/conforming-loan-limit-2027/); no new row
- Stale 2024 FHA limit figures on /mortgage/fha-calculator/ and 2025 figures on /compare/fha-vs-conventional-loan/: both are dated in-text; correcting them is an existing-body edit outside this run's one-page brief, flagged to MAIN as a follow-up
- Scout-bullet X post (x.com/NAHBhome status 2128939892667211832): not fetched; NAHB blog and HUD release used instead

## New-page briefs

### A1 — /guides/fha-loan-limits-2027/

**Identity**

**title:** 2027 FHA Loan Limits: $556,010 Floor, $1,283,100 Ceiling
**pageType:** guide
**format:** article - the reader needs a figure with its boundary (limit lookup plus what happens at the edge); a finite 3-scenario table answers it without a new tool, and the existing fha-calculator already covers payment inputs
**medium:** text + comparison table

**Reader and answer**

**question:** What is the FHA loan limit in my county for 2027, and what happens if the home I want costs more than it? [PAA unread - DataForSEO unavailable; ac 47/47 on-topic question completions (7 'what is the limit in <place>', 2 'does it include UFMIP/down payment'); dominant pattern = figure]
**answer:** One-unit FHA limits for 2027 run from $556,010 (floor counties) to $1,283,100 (ceiling counties) for case numbers assigned on or after Jan 1, 2027, and the limit caps the base loan before financed upfront MIP (figure with its boundary): at 3.5% down a floor-county buyer tops out near a $576,176 price, and above that needs more cash or a different loan.
**placement:** section 1: "2027 FHA Loan Limits at a Glance"

**Keyword evidence**

Primary: 'fha loan limits 2027' (est. 150-1500/mo), supporting 'fha loan limit by county' / 'fha loan limits by county' (est. 250-2500/mo), 'fha loan limits' (est. 500-5000/mo), 'fha loan limit 2027' (est. 20-200/mo). Source: Google Autocomplete band, source=estimate, NOT measured; SEMRUSH unusable (no key) and DataForSEO off (no credentials); checked 2026-12-05 via scripts/lib/keyword_data.py volumes with KEYWORD_PROVIDERS=semrush,dataforseo; raw output keywords/volumes.json. Fresh-trend rule: low or estimated volume does not veto.

**SERP and questions**

SERP not readable (no DataForSEO). Autocomplete question sweep (keywords/autocomplete.csv, 295 suggestions, 47 question-form): what is the FHA loan limit in <state/county> (7), does the FHA loan limit include UFMIP / the upfront MIP / down payment (3), how FHA loan limits are calculated/determined (3), will limits increase (4), when do limits change (5). Opportunity: first-mover news query with a boundary explanation HUD's release does not give; limit: no live SERP, no measured volume.

**Why a new page**

Closest existing routes: /guides/conforming-loan-limit-2027/ (conventional and jumbo limit; reader goal = how much a conforming loan can buy; no FHA content, grep confirms no 'fha' in that guide), /mortgage/fha-calculator/ (payment with MIP; limits FAQ still 2024), /compare/fha-vs-conventional-loan/ (program choice; 2025 limits). coverage_lookup.py (937 repo pages, 963 sitemap routes, 0 redirects, 1444 past-chart lines) returned no existing home; no commits touch this route. Independent duplicate decision is the CHART-REVIEW's to record. Reader goal here is 'what can FHA finance in my county in 2027', which none of those pages serves.

**Planned outline**

- **heading:** 2027 FHA Loan Limits at a Glance
**purpose:** Section 1 answer: $556,010 floor, $1,283,100 ceiling, effective for case numbers assigned on or after Jan 1, 2027; limit applies to base loan before financed UFMIP; floor 65 percent and ceiling 150 percent of the $855,400 baseline conforming limit; up $14,723 (2.72 percent) from the 2026 floor of $541,287; P1 numeric hook
- **heading:** What a Floor-County Buyer Can Finance
**purpose:** Top-half modeled 3-scenario table (A floor county $575,000 at 3.5 percent down fits; B $600,000 overshoots by $22,990 and needs $43,990 down; C ceiling county $1,325,000 at 3.5 percent down) with UFMIP and first-year monthly MIP, labeled modeled, plus walk-away counterexample (walk away from FHA when the extra cash is out of reach or the conventional limit of $855,400 serves you better) and link to /mortgage/fha-calculator/
- **heading:** How to Find Your County Limit
**purpose:** HUD FHA loan limits lookup (select FHA Forward, CY2027), floor vs between vs ceiling logic (115 percent of median price), Alaska/Hawaii/Guam/USVI exception, case-number effective date
- **heading:** Multi-Unit and HECM Limits
**purpose:** HUD two- to four-unit floor and ceiling table; HECM max claim $1,283,100
- **heading:** What Changes Right at the Edge
**purpose:** Base-loan rule from Handbook 4000.1 (UFMIP financed on top), 3.5 percent minimum investment, annual MIP rate tiers from ML 2023-05 including the step-up above the base-loan threshold, case-number timing around Jan 1, 2027
- **heading:** Our Takeaway
**purpose:** Answer by reader situation; who this is not for; what would change the answer; next action
- **heading:** FAQ
**purpose:** Real autocomplete questions: Does the FHA loan limit include UFMIP?; Does it include my down payment?; What is the FHA limit in my county?; When do the 2027 limits apply?; Will FHA limits change again?

**Contribution and evidence**

Decision gap: HUD's release gives limits but not what a buyer near the cap should do. Evidence basis: modeled (calculated from sourced inputs), no testing claim. Sources, all checked 2026-12-05 and saved verbatim: HUD no. 26-103 (hud-no-26-103.txt), NAHB (2026 floor $541,287, ceiling and AK/HI figure $1,924,650), FHFA 2027 CLL release ($855,400, ceiling $1,283,100 = 150 percent), HUD ML 2023-05 (UFMIP 1.75 percent; annual MIP table; threshold equals national conforming limit), HUD Handbook 4000.1 II.A.2 (restrictions based on Base Loan Amount before UFMIP; 3.5 percent minimum required investment). Model: evidence/fha-loan-limits-2027/model.py -> model-output.json (A: base $554,875, UFMIP $9,710.31, 55 bps, ~$258.77/mo first-year MIP; B1 base $579,000 over by $22,990; B2 down $43,990 (7.33 percent), 50 bps, ~$235.73/mo; C base $1,278,625, UFMIP $22,375.94, 75 bps, ~$813.13/mo). Counterexample: when price minus limit exceeds the cash you can bring, or a conventional loan fits, walk away from FHA. Limitations: annual MIP schedule read from ML 2023-05, effective March 20, 2023, the latest located; county values not verified; first-year MIP estimate on opening balance; lender overlays not modeled. Publisher's Take: WRITE registers a fresh 2-sentence note (>=18 words, no em-dashes) via mindmap-tracks.py register-reviewer-note for the route.

**Tables, tools or visuals**

Modeled table, columns: Scenario | County limit | Price | Down payment | Base loan | Upfront MIP (1.75 percent) | Annual MIP rate | First-year monthly MIP. Rows A, B (B1 at 3.5 percent vs B2 minimum down), C. A second small HUD table: one- to four-unit floor and ceiling. Inputs and outputs sourced above; no calculator built, existing /mortgage/fha-calculator/ linked beside the table. No chart, screenshot or animation.

**Testing and review**

Site _experience.md section G licenses first-person product testing only for products/software/AI models and excludes financial services; FHA mortgage figures are a government rule, not a tested product, so ordinary presentation with no Tested label, no howWeTested, no testing schema. Attribution wording: 'In our internal modeling, we ran three scenarios using HUD's 2027 limits...' (basis: modeled). Not medical/legal/psychedelic; consequential financial claim, so HIGH review profile expected from CHART-REVIEW (mortgage figures); author ModernWallet Research Desk, publisher/reviewer Jonathan Teplitsky per _experience.md; no professional review obligation recorded.

**Planned takeaway**

If your price minus the county limit is within the cash you can bring, FHA at 3.5 percent down works up to about limit divided by 0.965 (about $576,176 in a floor county); if it exceeds that, add the shortfall in cash (about $22,990 on a $600,000 home) or compare conventional, whose 2027 baseline limit is $855,400. Applies to one-unit purchases with credit scores of 580 or higher. Changes if your county's limit is above the floor, if the case number is assigned before Jan 1, 2027 (2026 limits then apply), or if lender overlays or the annual-MIP schedule differ.

**Inbound internal links**

**required:** 3
**placements:** - **source:** /guides/conforming-loan-limit-2027/
**target:** /guides/fha-loan-limits-2027/
**section:** Find Your County Limit
**anchor:** FHA's separate 2027 loan limits
**purpose:** Readers checking county limits for a low-down-payment loan reach the FHA limits
**inspection:** **path:** reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/conforming-loan-limit-2027-find-county.txt
**sha256:** daef33b71d15dc7d943b02b8d1af1c0a402b073360ac69d747bd5c603548a03f
- **source:** /mortgage/fha-calculator/
**target:** /guides/fha-loan-limits-2027/
**section:** FAQ: What are the FHA loan limits for 2024?
**anchor:** 2027 FHA loan limits
**purpose:** Calculator users checking the cap reach the current limits
**inspection:** **path:** reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/fha-calculator-limits-faq.txt
**sha256:** f895814e21cce60ffa65160df4acea897a1a92ab3d624f9be0bee66bd9cd3a3f
- **source:** /compare/fha-vs-conventional-loan/
**target:** /guides/fha-loan-limits-2027/
**section:** Loan Limits and Which Loan Fits Your Situation
**anchor:** 2027 FHA loan limits
**purpose:** Readers weighing FHA against conventional see the current FHA cap
**inspection:** **path:** reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/fha-vs-conventional-loan-limits-section.txt
**sha256:** c4f1f21c0f85d4a40f808af9ec1409e685181af90e667b9181249e3a650a7441

**Outbound internal links**

**placements:** - **source:** /guides/fha-loan-limits-2027/
**target:** /mortgage/fha-calculator/
**section:** What a Floor-County Buyer Can Finance
**anchor:** FHA loan calculator
**purpose:** Matched calculator: run the reader's own price, down payment and rate
**inspection:** **path:** reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/fha-calculator-limits-faq.txt
**sha256:** f895814e21cce60ffa65160df4acea897a1a92ab3d624f9be0bee66bd9cd3a3f
- **source:** /guides/fha-loan-limits-2027/
**target:** /guides/conforming-loan-limit-2027/
**section:** What Changes Right at the Edge
**anchor:** 2027 conforming loan limit of $855,400
**purpose:** Where the conventional alternative stops
**inspection:** **path:** reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/conforming-loan-limit-2027-find-county.txt
**sha256:** daef33b71d15dc7d943b02b8d1af1c0a402b073360ac69d747bd5c603548a03f
- **source:** /guides/fha-loan-limits-2027/
**target:** /compare/fha-vs-conventional-loan/
**section:** Our Takeaway
**anchor:** FHA vs conventional loan comparison
**purpose:** Next read when the FHA cap forces a program choice
**inspection:** **path:** reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/fha-vs-conventional-loan-limits-section.txt
**sha256:** c4f1f21c0f85d4a40f808af9ec1409e685181af90e667b9181249e3a650a7441

**Technical and measurement scope**

Route is a guides entry in src/data/guides.ts (slug fha-loan-limits-2027, same structure as conforming-loan-limit-2027, reviewerNote registered via register-reviewer-note into src/data/reviewer-notes.ts); canonical, JSON-LD and sitemap come from the guides template and sitemap generation; IndexNow after live 200 in Phase 9. Measurement hypothesis: new news-driven query family 'fha loan limits 2027'; baseline not-yet-published, age-matched comparator /guides/conforming-loan-limit-2027/; GSC data unavailable at this time, recorded as unavailable not zero; no uplift claimed. Growth record in reports/content-evidence.jsonl at Phase 8.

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/runs/2026-12-05-xtrends/readiness.md) |

Approve this plan to start the listed content work?
