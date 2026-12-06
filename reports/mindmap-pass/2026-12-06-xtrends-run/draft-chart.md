---
mindmap_pass_date: 2026-12-06
source: "reports/mindmap-pass/2026-12-06-xtrends-run/brief.txt"
interpreted_brief: "Enrich the existing Fed rate hike guide with a section on the Dec 8-9, 2026 FOMC meeting: what a 25bp move (market expectation, not fact) changes for credit card APRs, HELOCs, ARMs and HYSAs, and what to do before the Dec 10 November CPI release. Bullet claims verified against Fed calendar, BLS schedule, Fed H.15; hike outcome framed as expectation only."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lookup: /guides/fed-rate-hike-savings-investments — reader goal: how a Fed hike affects savings, bonds and deposits; its Oct hold section stops at the Dec 8-9 meeting and has no credit card/HELOC/ARM pricing or pre-CPI action list. Trend bullet: Dec 9 hike expectation (market commentary), Dec 10 CPI. Direct-intent (Lens 1) enrichment; Lens 3 n/a (no vendor entity). Keyword: fed rate hike est 500-5000/mo autocomplete, NOT measured (no SEMRUSH/DataForSEO key). Commits: git log on guides.ts checked via coverage lookup, no prior commit covers the Dec meeting. | Add a section 'What the December 8-9 Fed Meeting Could Change' in the section 1-2 slot of the existing guide (additive, no rewrite), with modeled 3-scenario table, walk-away counterexample, calculator links and a pre-CPI checklist; register Publisher's Take; bump updated date | update existing body text | /guides/fed-rate-hike-savings-investments/ | article | text + comparison table | text + comparison table | unread (DataForSEO unavailable) | SERP unread: no DataForSEO credentials; autocomplete only (research/autocomplete-fed.csv) | What does the expected Dec 9 Fed hike change for credit card APRs, HELOCs, adjustable-rate loans and high-yield savings, and what should I do before November CPI on Dec 10? [PAA unavailable (no SERP key); ac 0/0 verb-only — no PAA, no completions] | Variable-rate debt (cards, HELOCs, ARMs after reset) reprices with the benchmark; a 25bp move costs about $50 a year per $20,000 HELOC balance and $15 per $6,000 card balance, while fixed loans are unchanged; the hike is a market expectation until the Fed statement posts. Shape: verdict with break-even. | section 2: What the December 8-9 Fed Meeting Could Change | A1 |

## Original request and acceptance

Give readers a decision-useful, correctly hedged section on the Dec 9 FOMC meeting and Dec 10 CPI inside the existing guide, with 5-signal internal proof, no tested claims.

- **id:** REQ-1
**description:** Add a section on the upcoming Dec 9 FOMC meeting covering credit card APRs, HELOCs, adjustable-rate loans and high-yield savings, and what to do before Dec 10 CPI
**acceptance:** Section sits in slot section 1 or 2 of /guides/fed-rate-hike-savings-investments/, names each product type with a modeled dollar effect and an action before Dec 10
**actionIds:** - A1
- **id:** REQ-2
**description:** Hike and 4.00-4.25% range stated only as market expectation attributed to its source unless verified; dates (Dec 8-9 meeting, Dec 10 CPI) verified from Fed and BLS
**acceptance:** Rendered page says expected/market-priced, cites federalreserve.gov calendar and bls.gov schedule, never says the Fed has hiked; weekday is Wednesday
**actionIds:** - A1
- **id:** REQ-3
**description:** 5-signal proof: numeric P1 hook, top-half 180-240w 3-scenario modeled table with walk-away counterexample, matched calculator link, registered Publisher's Take, intent-based takeaway, honest modeled labels
**acceptance:** Rendered page shows all five signals with basis modeled and no tested claims; calculator links to /heloc-calculator/, /credit-card-interest-calculator/, /investing/high-yield-savings-calculator/
**actionIds:** - A1

### Presentation — A1

**medium:** text + comparison table
**placement:** Existing guide, new section directly after the opening Oct hold section (top 40% of page)
**reason:** Finite scenarios (hold, +25bp, +50bp) across four fixed balances answer the reader's decision; a static table keeps the answer readable and the existing calculators handle personal balances
**readerInputs:** - Loan or deposit balance
- Variable vs fixed rate
**interaction:** **decision:** not-useful
**reason:** Finite scenarios across fixed balances are fully answered by a static table; readers with their own balance are sent to the existing HELOC, credit card interest and high-yield savings calculators by link, so no new widget is built
**animation:** **decision:** not-useful
**reason:** Static table answers faster; no sequence to animate

## Emerging search patterns (clusters)

- No emerging clusters detected this run. Autocomplete sweep of 'fed rate hike' questions saved at research/autocomplete-fed.csv; sibling intents (HELOC rates after Fed hike, credit card APR after Fed hike) are served by this same enrichment.

## Exclusions

- Bullet claim 'decision is Tuesday' dropped: Fed calendar shows Dec 8-9, decision Wednesday Dec 9.
- Bullet claim that Fed 'is set to hike' kept only as market expectation (Marc to Market commentary); no primary source can confirm.
- 'Soft jobs report' and payroll/CPI consensus figures, Warsh and dollar commentary excluded: unverified secondary data.
- No new page: exact-slug page exists (coverage lookup), duplicate risk if created.

## New-page briefs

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-06-xtrends-run/readiness.md) |

Approve this plan to start the listed content work?
