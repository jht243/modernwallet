# Readiness report - X trends 2026-12-10 (modernwallet) - BUILD stage (preparation only)
Run ID 3f620db5718f4ed2bfc4ac9826f32885; actor mindmap-build; context xtrends-2026-12-10-build epoch 1; job xtrends-2026-12-10-modernwallet.
Preflight bundle: reports/mindmap-pass/2026-12-10-xtrends-run/preflight-build (35 parts delivered, check = delivery-complete-sources-current). Delivery is not proof of audit; independent CHART-REVIEW still required.

## Duplicate check
passed -- 0 new-page rows checked, 0 matched an existing page (both rows are ENRICH of exact existing routes; coverage_lookup.py --site-url https://www.themodernwallet.com output in research/coverage-lookup.txt: /guides/fed-rate-hike-savings-investments/ exact slug in src/data/guides.ts line 20578; /alternatives/mercury/ exact slug in src/data/alternatives.json). No commits name either topic since the Dec 6 / Nov 18 updates; no same-run overlap.

## Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| /guides/fed-rate-hike-savings-investments/ | exact existing home, enrich in place, no near-duplicate page | _experience.md section G excludes financial services; ordinary (non-TESTED) presentation; existing page already says "internal cost modeling (modeled)" - keep | modeled (existing table formula balance x bp / 10,000) + reported (Fed statement, SEP, BLS CPI); no test claim | answer: what the Dec 9 hike changes for card APRs/HELOCs/ARMs/savings; conditions: pass-through, payoff speed, ARM reset date | research/sources/fomc-statement.txt, fomc.txt, bls-cnbc-cpi.txt, h15.txt |
| /alternatives/mercury/ | exact existing home, enrich in place | section G excludes financial services; ordinary presentation; no test claims | reported (Mercury status page, TNW) + modeled exposure scenarios (clearly labelled modeled, no invented outcomes) | which payment rail to use during an active incident; when an alternative matters; when Mercury is still the fit | research/sources/mercury-status.txt, tnw.txt |

## Verified facts (all from saved primary captures)
- Fed statement Dec 9 2026 (fomc-statement.txt): FOMC approved by a 12-0 vote; raised target range by 1/4 pt to 4 to 4-1/4 percent; "Inflation remains elevated."
- Fed SEP Dec 9 2026 (fomc.txt, Table 1): median fed funds rate projection 4.1 (end-2026), 4.6 (end-2027), 4.1 (2028), 3.6 (2029), 3.4 longer run; Sept projection 4.1/4.1/3.9/3.6/3.2. Dot-plot headcounts (scout: 9 see two more hikes, 8 see three) NOT verified from accessible text; do not publish those counts.
- BLS Nov 2026 CPI (WebFetch of bls.gov, cnbc.com; curl 403): all items -0.1% SA m/m, +3.7% 12 months; core +0.2% m/m, +2.9% y/y; CNBC adds energy -4.6%, gasoline -8.6%, shelter +0.4% m/m. Axios page 403: not used.
- H.15 posted Dec 9 covers through Dec 8: effective FFR 3.89, bank prime 7.00, discount window primary credit 4.00; post-hike values not yet posted, so do not state a new prime rate as fact.
- Mercury status page (mercury-status.txt, update Thu Dec 10 08:57 AM, incident opened Dec 8 10:33 AM, status Identified / Partial outage): affected = customers with accounts at Choice Financial Group; ACH unaffected, use ACH for new urgent outgoing; do not send duplicate of a delayed wire/check, even by ACH; internal transfers Personal<->Business resumed Dec 9; incoming wires almost all processed, small Dec 8 backlog; outgoing domestic wires processed manually FIFO, no confirmed restoration time, urgent wires via Support; outgoing international expected to resume later Dec 10 morning; checks via Mercury.com, check deposits, cancellation requests still impacted (checks requested since Tuesday not mailed); wire drawdowns for Dec 8-9 cancelled, do not attempt Dec 10; next update by 12pm ET Dec 10. Status is live and will change; writer must date-stamp "as of 8:57 AM ET Dec 10" and say check the status page.
- TNW Dec 9: reports incident ~18 hours old at midday Europe; Mercury has not named the cause; says Choice is the bank Mercury has been migrating customers away from, and that Mercury has not said whether the disruption is connected. Attribute to TNW; do not assert cause.
- Scout claim "complaints 9->82/day" and CEO public replies are unverified X data: exclude.

## Conflicts flagged in existing Fed guide (must be fixed in the enrichment)
1. Section "What the December 8-9 Fed Meeting Could Change" is pre-decision ("expects", "As of December 6 ... no December 9 statement", "read the statement after the meeting", CPI "on Thursday ... general context"): now stale; restate as decided.
2. Section "What the October 2026 Fed Hold" says "next decision is due after December 8-9": keep as history, update pointer.
3. Registered Publisher's Take (reviewer-notes.ts line 348) says "before CPI lands Thursday ... on Wednesday": stale; re-register new note dated December 10, 2026.
4. H.15 prime 7.00 / EFFR 3.89 "as of December 3" now pre-hike; label as pre-hike.
5. Title/metaDescription/H1 keep (metadata lane unchanged). Page date/updated and dateModified to bump to 2026-12-10.
6. FAQ "How do I know if the Fed will keep raising rates?" should be updated with the actual Dec SEP median 4.6 for 2027 (projection, not guarantee). Rate-hike modeling table already satisfies the 5-signal top-half model + walk-away line + calculator links; backfill needed: none beyond refreshed numbers.
Mercury page 5-signal backfill: P1 number hook present (intro $0/$29.90/$299); top-half 180-240w 3-scenario block + table + walk-away MISSING -> add; matched calculator: none exists for business wire/banking (calculators.ts has no business-banking tool) -> record N/A; Publisher's Take: none registered for /alternatives/mercury/ -> register new 2-sentence note via mindmap-tracks.py register-reviewer-note (both canonical route and alias as the tool requires).

## Keyword evidence (semrush first, research/keyword-volumes.json, 2026-12-10, us)
fed rate hike 9,900/mo KD 57 (semrush); mercury bank outage 30/mo KD 0 (semrush); mercury wire delay ~20 and fed rate hike savings ~20 autocomplete estimate NOT measured. Fresh-trend rule: low volume does not veto; both are in-place enrichments of existing pages, not new URLs.

## Local rules
Testing: no TESTED format (financial services excluded; no executed tests). No medical/psychedelic scope. Professional review: none required by site config beyond existing Publisher/Editorial identity. Vendor research: Mercury already the subject of the original target page; research limited to the new incident claim (changed claims only), existing fee/plan facts untouched. Review profile: HIGH-risk financial claims for Fed page (consequential financial), STANDARD for Mercury; audit ceilings per policy file.
