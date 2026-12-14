# Readiness report: comparison-2026-12-14-modernwallet (BUILD, mindmap-build-1)

Caller: comparison-content-auto (unattended; Phase 0 treated as approved; preparationMode full). Frozen intake: reports/comparison-content-creator/2026-12-14-brief.md (sha256 9ac99139c47ab78fd0eb1b4e67a6f19a149624efb2cb81731bc03b20579af6c3), 10 NEW candidates.

## Preflight
Bundle reports/mindmap-pass/2026-12-14-comparison-run/preflight-build, 33 parts read, `check` = delivery-complete-sources-current. Delivery was 3-part ranges (prepare's batchPlan), all 33 parts read in full.

## Candidate dispositions (all 10 reconciled)
Keyword data: SEMRUSH us, 2026-12-14 (keyword-volumes.json); SERP: DataForSEO 2026-12-14 (serp.json). Coverage: coverage-lookup.txt.
| # | Candidate | Volume/KD | Disposition | Reason |
|---|---|---|---|---|
| 1 | fixed vs adjustable mortgage | fixed rate vs arm 480, KD39 | DROP duplicate | /compare/fixed-vs-arm-mortgage (src/data/comparisons.ts, updated 2026-10-11) answers the same reader question; slug differs only |
| 2 | lease vs buy car | 6,600, KD38 | DROP duplicate | /compare/buying-vs-leasing-a-car and /compare/auto-loan-vs-lease already serve it; large demand argues for a later enrichment of the existing page, not a competing page |
| 3 | FICO vs VantageScore | 320, KD37 | DROP duplicate | /compare/fico-score-vs-vantagescore, topic match 1.0 |
| 4 | hard vs soft inquiry | 140 (hard inquiry vs soft inquiry 390; hard pull vs soft pull 390; KD19-31) | BUILD A1 | no existing page; SERP winnable (thin lender/credit-repair sites) |
| 5 | rent vs buy | 3,600, KD23 | DROP duplicate | /compare/renting-vs-buying plus /rent-vs-buy-calculator/ |
| 6 | short vs long term capital gains | 5,400 KD70 (+ "tax" variant 1,300 KD51) | BUILD A2 | largest demand in set; only a section inside /compare/ordinary-income-vs-capital-gains-tax (different head intent: ordinary vs capital); SERP winnable, weak page-one |
| 7 | fiduciary vs broker | 110, KD10 | DROP | weak demand and /guides/what-is-a-fiduciary + /guides/what-is-a-cfp already answer which standard binds advisers and brokers; no primary-source figures captured this run |
| 8 | cash back vs travel rewards | 110, KD41 | DROP | weak demand; value depends on issuer point valuations that change and are not captured from primary sources; /roundup/best-cash-back-credit-cards and best-travel-credit-cards cover it |
| 9 | prepaid vs debit card | 260 (prepaid vs debit card 140, KD36-43) | BUILD A3 | no head-to-head page (only credit-vs-debit); CFPB/Reg E primary sources captured; SERP winnable |
| 10 | wire transfer vs check | 50, KD27 | DROP | weak demand; wire mechanics already in /compare/ach-vs-wire-transfer; no primary sources captured |
Dropped rows go to cache.json `dropped` (STEP 4 of the caller) with these reasons.

## Primary sources (verbatim, UTC-stamped, in research/sources/)
IRS Topic 409; IRS Topic 559 (NIIT); Rev. Proc. 2025-32 (2026 zero/15% rate amounts); IRS 2026 inflation adjustments release (brackets); IRS Pub 550; Form 8949 instructions; CFPB inquiry page; myFICO inquiry pages (3); CFPB prepaid pages (3); Reg E 1005.18 and 1005.6. Unreachable (404/403, discarded, not used): FDIC prepaid page, VantageScore pages, several CFPB ask URLs (redirected to unrelated questions; deleted).

## Evidence/label decision
All three pages: basis modeled (A2: executed calc evidence/short-term-vs-long-term-capital-gains/calc.py, output calc-output.json; A1 and A3: scenario tables from sourced rules, calc to be written in WRITE). No product testing: no TESTED label, no howWeTested, ordinary format; _experience.md section G excludes legal/financial/professional services from tested claims. Publisher's Take required (non-medical site), registered in WRITE. Verified claim limits: VantageScore window figures are NOT captured from a primary VantageScore source and must be omitted or attributed to nothing; the rate-shopping figures are attributed to myFICO.
Counterexample sources: A2 holding-period exceptions (Pub 544/550 for gifts, inherited, commodity futures) stated as exceptions; A3 verification gap in 1005.18 (liability limits apply only after verification) is a condition that reverses the "same protection as debit" answer; A1 rate-shopping protection does not cover credit cards.

## Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| A1 /compare/hard-vs-soft-credit-inquiry | pass: lookup none; guides mention inquiries only in passing | not eligible (financial services excluded); ordinary format | modeled scenarios + reported (CFPB, myFICO) | decided in brief | coverage-lookup.txt, sources/cfpb-hard-inquiry.txt, myfico-* |
| A2 /compare/short-term-vs-long-term-capital-gains | pass with note: section in ordinary-vs-capital page; different head intent; interlink | ordinary format | calculated (calc-output.json) | decided | irs-*, calc files |
| A3 /compare/prepaid-card-vs-debit-card | pass: only credit-vs-debit exists | ordinary format | modeled + reported | decided | cfpb-* , reg e |

## Application map (rules to artifacts)
_decision-evidence.md: 3-scenario top-half model + walk-away + Publisher's Take planned per brief; no-addition not applicable (new pages). _testing-labels.md: ordinary presentation, no tested claims. _keyword-demand-ladder.md: SEMRUSH then DataForSEO, KEYWORD_PROVIDERS pinned, provider recorded in keyword-volumes.json notes. _mindmap-execution.md: manifest full mode, request mapping, presentation decisions. Chart obligations: headings avoid Conclusion/Summary; reader-question answer in section 1; coverage lookup done. Content-correction/review-policy: HIGH profile (consequential tax/credit claims), primary sources saved.

## Deployment/measurement
Publication scope per caller: commit/push/live verify/IndexNow by MAIN. growth: new routes not-yet-published, age-matched comparator.
