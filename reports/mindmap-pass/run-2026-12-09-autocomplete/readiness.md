# Readiness report: autocomplete run 2026-12-09 (BUILD, preparationMode full)

Actor mindmap-build; run id 72d08510ec6c412f92334d90a8bd0e04; context build-2026-12-09-autocomplete epoch 1; jobId autocomplete-2026-12-09. Preflight bundle: reports/mindmap-pass/run-2026-12-09-autocomplete/preflight-build (33 parts delivered in full, `check` returned delivery-complete-sources-current). Delivery is not an audit PASS; independent CHART-REVIEW is still required.

## Application map (rule -> concrete decision)
- Keyword demand ladder: no SEMRUSH_API_KEY or DATAFORSEO_B64 in the run env, so `keyword_data.py volumes` returned the labelled autocomplete estimate (source: estimate, NOT measured) saved in research/volumes-estimate.json. No volume is invented; every brief says so. SERP/PAA not read (serp.py needs DataForSEO), so serp_verdict is `unread` and reader_question tags are `[verb-only - no PAA (SERP unread); ac n/m]`, a weakness flag, not a PASS.
- Coverage first: research/coverage-lookup.txt (coverage_lookup.py over 970 repo pages and 1,001 sitemap routes) plus the route inventory of hubs/spokes/guides/compare; existing paycheck, salary, tax-bracket, inflation, mortgage and auto refinance calculators judged by reader intent (hub text and TaxBracket/Paycheck components read). Results: no HSA calculator, no historical inflation tool, no bonus withholding page.
- _decision-evidence / 5-signal: each new page plans a top-half 180-240 word 3-scenario model + table + walk-away counterexample, P1 number+unit hook, matched calculator link, wired Publisher's Take. A4 enrichment inspected /paycheck-calculator/ on disk: it has no walk-away counterexample and no reviewer note, so the backfill is planned in the same additive edit (title/H1/slug unchanged).
- _testing-labels / section G: tax, financial and health-account services are excluded from tested claims; all evidence basis is calculated; no TESTED label, byline, method section or schema.
- Source provenance (verbatim, UTC timestamps, in research/sources/): IRS Pub 969 (2026 HSA $4,400/$8,750, HDHP $1,700/$3,400 min deductible, $8,500/$17,000 OOP max), IRS Pub 15 (supplemental wages 22%, 37% over $1M), IRS TC 751, Minneapolis Fed CPI-U annual 1913-2026 (BLS pages returned HTTP 403 to this fetcher; BLS is cited via this reproduction and the writer must spot-check years), Tax Foundation 2026 state income tax rates (eight states no individual income tax; Washington capital gains only).
- Deferred with honest reason (not dropped): cash-out/cash-in refinance calculator (Fannie Mae, CFPB, Freddie Mac URLs 404; no primary LTV source), US state/local paycheck and tax-bracket engines, overtime math, DSCR, housing inflation.
- Candidate accounting: candidate-dispositions.csv lists all 1,407 completions with IDs C0001-C1407 and disposition (new, enrich, covered, deferred, dropped) and target/reason. Frozen intake SHA is in evidenceFiles (brief.txt).
- Unattended authorization: caller autocomplete-pass-auto and MAIN dispatch record Phase 0 as approved for this run; manifest status will be rendered ready-for-approval by mindmap-gates after independent review.
- Hype radar gate: not applicable (no frozen hype intake).

## Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| A1 /hsa-calculator/ | no existing calculator; 3 HSA pages serve other intents | excluded (health-account/tax service) | calculated, no tested label | conditional on HDHP + cash flow | coverage-lookup.txt, irs-pub969.txt |
| A2 /inflation-calculator/historical-inflation-calculator/ | hub is future-only; no home found | excluded (financial) | calculated from CPI-U | rough purchasing-power only | minneapolisfed-cpi.txt |
| A3 /paycheck-calculator/bonus-paycheck-calculator/ | no bonus-withholding page | excluded | calculated | 22% flat withholding vs bracket | irs-pub15.txt, irs-supplemental-wages.txt |
| A4 /paycheck-calculator/ (enrich) | additive section on existing hub, no duplicate URL | excluded | modeled 3-scenario from existing lib | federal figure is the answer in no-tax states, with caveats | taxfoundation-state-2026.txt |

## Counts
New 3, enrich 1, links via brief placements (9 inbound/9 outbound), skip: covered 407 completions, dropped 449, deferred 195 (candidate rows: new 323 / enrich 33 / covered 407 / deferred 195 / dropped 449 = 1,407).

## Known limits for reviewers
Demand figures are autocomplete bands, not measured. SERP unread. A2 relies on a reproduction of BLS data. State tax caveats for A4 must cite the Tax Foundation page and state agency pages the writer fetches for Washington payroll programs (WA PFML page returned 404; writer must not state WA premium figures without a source).
