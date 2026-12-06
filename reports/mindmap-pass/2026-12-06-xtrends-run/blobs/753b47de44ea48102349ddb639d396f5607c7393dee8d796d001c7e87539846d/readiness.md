# Readiness report: x-trends 2026-12-06, ENRICH /guides/fed-rate-hike-savings-investments/

Run ID 0989cccc5b2f47a4ab0db2347f9ef340. Preflight bundle: reports/mindmap-pass/2026-12-06-xtrends-run/preflight-build (34 parts delivered, check status delivery-complete-sources-current). Application map: _decision-evidence (5-signal backfill + modeled basis, no tested claims), _testing-labels (no tested permission use; finance excluded from section G; label stays modeled), _content-review-policy (HIGH: consequential financial claims, max 2 audits, publish-at-audit-limit), _vendor-research (n/a, no vendor), _keyword-demand-ladder (semrush/dfs keys absent; autocomplete estimate only, labeled NOT measured), chart-obligations (answer in section 1-2, no Conclusion heading, p1 hook, walk-away, calculator link, Publisher's Take register).

## Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| /guides/fed-rate-hike-savings-investments/ | passed: 1 row checked, exact-slug existing page is the target (enrich, not new page); no commits/redirects/same-run overlap | Finance excluded from tested format; ordinary presentation, no testing claims | basis modeled (calculated scenarios), attribution "internal cost modeling", no tested label | Conditional answer by product type; flips if hold or fixed-rate | research/coverage-lookup.txt, evidence/.../model-output.json |

## Primary-source verification of the bullet (untrusted data)
- FOMC meeting Dec 8-9, 2026, SEP meeting: VERIFIED, Fed calendar (research/sources/fomc-calendar.txt). Decision day is Wednesday Dec 9 (bullet says "Tuesday": WRONG; Dec 8 is the Tuesday first day).
- November CPI release Dec 10, 2026 8:30 AM: VERIFIED, BLS schedule (research/sources/bls-cpi-schedule.txt).
- Current range 3-3/4 to 4 percent; Oct 28 hold 10-2, Cook and Hammack dissented for +25bp: VERIFIED, Fed statement (already on page).
- Prime 7.00% and effective FFR 3.89% on Dec 3: VERIFIED, Fed H.15.
- "Fed set to hike Dec 9, 25bp to 4.00-4.25%": NOT verifiable from a primary source (the Fed does not announce in advance). Only secondary source: Marc to Market weekly note (market commentary, says market confident of a quarter-point hike; futures price ~37bp tightening in Q1 2027). Frame as MARKET EXPECTATION attributed to that commentary, never fact. The Dec 9 outcome is unknown until the statement posts. No CME FedWatch/primary pricing fetched.
- "Soft jobs report": source says November payrolls unexpectedly FELL; it does not itself verify BLS numbers. No BLS Employment Situation page fetched; do NOT cite payroll figures on page; at most say a weak jobs report did not remove hike expectations per the commentary, attributed.
- Do not use Warsh/dollar/Bloomberg CPI survey figures (unverified secondary).
- ARM/index-margin mechanics: CFPB Ask CFPB (research/sources/cfpb-arm-cards.txt). Credit card variable-rate mechanics: card agreement governs (CFPB agreement database).

## Plan
Enrich existing guide (bucket: update existing body text): new section 1/2 slot "What the December 8-9 Fed Meeting Could Change", top-half (<40% offset) 180-240w 3-scenario modeled block + table (hold / +25bp / +50bp across HYSA $10k, HELOC $20k, card $6k, ARM $300k), walk-away counterexample, P1 numeric hook, links to /heloc-calculator/, /credit-card-interest-calculator/, /investing/high-yield-savings-calculator/, /compare/fixed-vs-arm-mortgage/, Publisher's Take registered under /guides/fed-rate-hike-savings-investments/ and /fed-rate-hike-savings-investments/ via mindmap-tracks.py register-reviewer-note, and bump updated + dateModified. Existing Oct hold section's "next meeting" sentence stays; avoid contradicting the stale "October 2026 Fed Hold" heading (add dated note, no rewrite). Update FAQs only if contradicted (none).
Time sensitivity: Dec 9 statement may post before publication; WRITE/AUDIT must re-check federalreserve.gov press release monetary20261209a at write time and, if a decision posted, report actual outcome instead of expectation.

## Gaps
Keyword data: SEMRUSH/DataForSEO unavailable (no keys): autocomplete bands only (fed rate hike est 500-5000/mo, NOT measured). SERP read unavailable. Autocomplete CSV: research/autocomplete-fed.csv. Risk profile: HIGH (financial/investment, rate-sensitive claims), 2 audits max.
