# Readiness report: x-trends 2026-12-18 (BUILD, job xtrends-2026-12-18, run f60f854dbffe465d84145dd2569300d0)

Preflight: 34/34 parts delivered, `workflow-preflight.py check` = delivery-complete-sources-current. Actor mindmap-build, context xtrends-build-20261218, epoch 1. Delivery is not proof of audit; independent CHART-REVIEW still required.

## Duplicate check
passed — 3 rows checked (all existing-page enrichments, 0 new pages), 3 matched an existing exact-slug page (the intended enrichment target); 2 bullets dropped (1 transient, 1 already covered). Evidence: research/coverage-lookup.txt.

## Per-bullet dispositions
| # | Bullet | Disposition | Reason / evidence |
|---|---|---|---|
| 1 | thinkorswim outage day three | DROP | Transient incident, no durable question, dropped Dec 16; no verified primary (CNBC/Qz not fetched). No page home (coverage lookup: none). |
| 2 | SpaceX lock-up waiver [ENRICH /guides/trump-account-donations/] | ENRICH A1 | Page exists (updated 2026-12-15) with no waiver content. PR Newswire (Dec 16) and CNBC (Dec 17) captured. |
| 3 | HELOC vs HE loan vs 7.15% refi [ENRICH /compare/cash-out-refinance-vs-heloc/] | ENRICH A2 | Page exists, rate-trap section has generic 3% example only. Freddie Mac PMMS Dec 17 captured: 30y 7.15%, 15y 6.55%. |
| 4 | 10% credit card APR cap | DROP (already covered) | /credit-card-interest-calculator/ has "10% APR Cap Scenario" + 2 FAQs, CRS IF12861 + S.381 text, updated 2026-11-23 (coverage_lookup missed it; found by grep of src/data/calculators.ts:2411). Scout's new claims unverified. |
| 5 | SAVE shutdown auto-enrollment [ENRICH /guides/how-to-calculate-your-monthly-student-loan-payment/] | ENRICH A3 | Page exists with no SAVE content. studentaid.gov returned 503 and ed.gov 403 on every fetch; facts come from a search-result summary quoting ED text. OPEN RISK: WRITE/AUDIT must re-fetch studentaid.gov before stating plan terms; Tiered Standard terms live on /guides/student-loan-standard-repayment-plan/ (link, do not restate). |

## Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| /guides/trump-account-donations/ | exact slug is home; sibling /guides/elon-musk-spacex-share-for-kids/ stays unedited and is linked | Excluded: financial/government program, no tested label; ordinary presentation | basis calculated (claim-timing table from sourced dates) + reported; not tested | Claim now: the waiver does not change what a claim requires; walk away from planning around a delivery date or dollar value that no source confirms; changes if Treasury confirms distribution terms or SpaceX defines "active" | spacex-prnewswire-lockup-waiver.txt, cnbc-trump-accounts-spacex-shares.txt |
| /compare/cash-out-refinance-vs-heloc/ | exact slug; siblings heloc-vs-home-equity-loan and home-equity-loan-vs-cash-out-refinance linked | Excluded (financial); ordinary presentation | basis calculated: evidence/cash-out-refinance-vs-heloc/model.py -> model-output.json | Keep the sub-4% loan and add a HELOC/home equity loan unless existing rate >= ~7.08%; closing cost ~$9,000 at 3% assumed; changes if existing rate, fees or HELOC rate differ | freddiemac-pmms-2026-12-17.txt, sub4-and-home-equity-rates-search.txt |
| /guides/how-to-calculate-your-monthly-student-loan-payment/ | exact slug; sibling standard-repayment-plan guide linked | Excluded (financial); ordinary presentation | basis calculated: evidence/student-loan-save/model-output.json ($50,000 at 6.52%: 10y $568.25, 20y $373.38, 25y $338.23) + reported (ED) | Check the assigned plan against amortization figure; walk away from the auto-assigned plan only after comparing in studentaid.gov; changes if loans are IDR-eligible or servicer notice differs | save-ed-studentaid-search.txt |

## 5-signal plan (all three pages are non-exempt how-to/comparison/guide enrichments)
- P1 numeric hook with unit: A1 "1 share per eligible child, Dec 18, 2026 waiver, hold until earlier of 5 years / Dec 31 of year child turns 17"; A2 "7.15% (Freddie Mac, Dec 17, 2026)" + "$10,200 more year-one interest"; A3 "90 days from notice" + "$568.25 vs $338.23 per month on $50,000 at 6.52%".
- Top-half (<40%) 180-240w 3-scenario model + table + walk-away counterexample: A1 claim-timing (claim before Dec 22 / by Dec 31 2026 / by Dec 31 2028); A2 refi vs keep+HELOC vs keep+HE loan (payments $2,026.22 / $1,588.33 / $1,666.25; break-even existing rate 7.08%); A3 10y/20y/25y payment table.
- Matched calculator links: A1 /trump-account/ (calculator; exists, 30 inbound refs); A2 /mortgage/refinance-calculator/ (exists in spokes-mortgage.ts) and /guides/heloc-calculator-explained/; A3 /student-loan-calculator/ (guides.ts id "student-loan-calculator", component StudentLoanCalculator.tsx).
- Publisher's Take: WRITE registers via mindmap-tracks.py register-reviewer-note for each route (A1 already has one dated 2026-11-30 that says SpaceX's release gives no timeline: refresh it, since the waiver now supplies a date).
- Backfill: WRITE must inspect each page on disk for missing signals; preserve title/h1/slug; bump updated/dateModified.

## Review profile
Financial consequential claims (loan repayment, government account) = HIGH review profile expected, 2 audits unless a medical/legal consequential claim is found. Not liabilityBlock candidates.

## Source and honesty notes
- Fetch tool returns model extracts, not verbatim pages; saved source files say so. WRITE/AUDIT must re-fetch exact quotes.
- HELOC 7.5% and home equity loan 8.1% are assumed scenario inputs near Bankrate/Curinos mid-2026 averages (not December averages). Page copy must label them assumptions.
- Not verified, must NOT appear as fact: ~$294 combined share value; Dec 22 Treasury distribution as confirmed (only Musk's "most likely Tuesday" per CNBC); "auto-created accounts get no shares until claimed" beyond CNBC's "active accounts"; 7.66%/8.2-8.67% averages; "nearly half sub-4%" (49.1% Q2 Realtor.com seen only via search summary).
- Keyword tools not run: fresh-trend rule, exact-slug homes, no demand gate for enrichments (DataForSEO/SEMRUSH spend skipped; recorded as "unread").
- Internal-link plan: enrichments add outbound links inside the new sections; no new inbound requirement (no new routes). Link inspections: guides.ts, comparisons.ts, spokes-mortgage.ts hashed in manifest evidenceFiles.

## Application map (source -> decision)
_decision-evidence.md (3-scenario non-price fallback, walk-away, calculator pairing) -> A1/A2/A3 models above. _testing-labels.md + _experience.md section G (excludes financial services) -> no tested label on any page. _mindmap-execution.md -> request requirements REQ-1..4, presentation decisions per action. _keyword-demand-ladder.md -> no spend, recorded. _content-review-policy.md -> HIGH expected, publish-at-audit-limit, no liabilityBlock. Chart obligations (headline bans, reader question in section 1/2, no Conclusion heading) -> placements in actions.
