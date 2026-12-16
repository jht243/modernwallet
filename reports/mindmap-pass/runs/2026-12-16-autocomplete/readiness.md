# Readiness report: Mindmap BUILD, 2026-12-16 autocomplete run

Job: `mindmap-2026-12-16-autocomplete`. Author: `mindmap-build`. Run ID: `a8e81088a69344b4ae99d6f18f067d91`.
Caller: unattended `autocomplete-pass-auto` (Phase 0 treated as approved; chart path `reports/mindmap-pass/2026-12-16-autocomplete.md`).
Intake: `reports/keyword-pass/2026-12-16.autocomplete.brief.txt`, 1,177 real Google Autocomplete completions from four seeds
(apy calculator 252, mortgage payoff calculator 301, salary calculator 324, student loan calculator 300). Frozen intake SHA-256 is recorded in the manifest `evidenceFiles` and `request.source`.

## 1. Workflow preflight and instruction application map

- Preflight bundle: `reports/mindmap-pass/runs/2026-12-16-autocomplete/preflight-build` (32 parts, `workflow-preflight.py check` returned `delivery-complete-sources-current`). Actor `mindmap-build`, context `mindmap-build-2026-12-16-ac`, epoch 1.
- `_decision-evidence.md`: every new page carries a calculated/modeled basis with a top-half 3-scenario table, a walk-away counterexample, a Paragraph-1 number+unit hook, a matched site-calculator link and a registered Publisher's Take (A1-A3 briefs, section "contributionAndEvidence"). A4 (existing page enrichment) backfills the same signals additively. No internal "tested" claim is planned anywhere.
- `_testing-labels.md` and `_experience.md` section G: section G excludes legal, financial and professional services, and none of the four pages involves a product we executed. Decision for all four routes: ordinary (non-TESTED) presentation, analysis labelled "our internal calculation". No `howWeTested`, no tested title/byline/schema.
- `_content-review-policy.md`: STANDARD floor (site minimum). A1, A2 and A4 make consequential financial claims about loan and deposit math (rates, payoff, APY) so they are reviewed at HIGH where the independent auditor finds a consequential claim; A3 is STANDARD. Two content audits maximum, release at first genuine PASS, publish-at-audit-limit otherwise.
- `_vendor-research.md`: no vendor is added. Brand and lender navigational completions (Ally, Capital One, SoFi, Nelnet, Ramsey and similar) are recorded as `deferred` with the existing roundups named as their home; no company/pricing crawl was needed.
- `_keyword-demand-ladder.md`: `KEYWORD_PROVIDERS=semrush,dataforseo`. SEMRUSH answered volume and KD for 11/12 phrases, autocomplete band for 1 (marked estimate). DataForSEO SERP read for 6 heads ($0.0126). Keys passed inline only, never written to the repo.
- `_rendered-page-audit.md`: central source research finished before this PASS (section 3). Rendered audit, deployment evidence and live comparison remain WRITE/AUDIT/PUBLISH duties.
- Site-specific rules: US-only site (non-US jurisdictions deferred, not dropped); `reviewer-voice-profile.json` Publisher's Take registration for every new route under both the canonical route and bare-slug alias.

## 2. Discovery coverage and relevance (chart-gate checks)

- Raw completions: 1,177 rows read in full. `expand --limit` was not used; the intake is the caller's frozen autocomplete harvest (per-seed counts above), so no widening was needed. Remaining uncertainty: completions are estimated demand, not measured, except for the validated heads below.
- Validated heads (SEMRUSH, retrieved 2026-12-16, saved `research/keyword-volumes.json`): apy calculator 27,100 (KD 33); student loan calculator 27,100 (KD 82); student loan payoff calculator 4,400 (KD 19); student loan repayment calculator 12,100 (KD 81); raise calculator 5,400 (KD 32); salary raise calculator 8,100 (KD 0); mortgage payoff calculator 40,500 (KD 52); hourly to salary calculator 40,500 (KD 53, covered by the existing salary hub); apy to apr calculator 880; mortgage payoff amount 90; "why is my mortgage payoff higher than my balance" 75 (autocomplete estimate, NOT measured). SEMRUSH KD is the KD provider.
- SERP (`research/serp.json`): all six heads read `winnable`, no forum domination, AI Overview present on every head. Top 10s are small calculator sites (apy.bridgerb.com, student-loancalculator.com, omnicalculator.com and similar), not major platforms. PAA captured: APY (6), raise (6), mortgage payoff (6), payoff vs balance (6). Student-loan and hourly-to-salary heads returned no PAA.
- Disposition accounting (`candidate-dispositions.csv`, 1,177 of 1,177 candidate IDs): see manifest `exclusions`. Counts: new 284, enrich 113, covered 195, deferred 545, dropped 40 (alphabet-sweep noise and exact duplicates only). Off-topic and adjacent completions (non-US systems, brands, state/city pay, RAP/IBR) are kept as `deferred`, never dropped.

## 3. Primary-source research (verbatim captures in `research/sources/`, UTC timestamps inside each file)

| Source file | Used for |
|---|---|
| `ecfr-reg-dd-apy-appendix-a.txt` (12 CFR 1030 App. A) | APY formula APY = 100[(1 + Interest/Principal)^(365/Days) - 1]; 365-day year; worked $1,000 examples. A2. |
| `fsa-direct-loan-rates-2026-27.txt` (FSA announcement 2026-06-04) | 2026-27 fixed rates: 6.52% undergraduate, 8.07% graduate unsubsidized, 9.07% PLUS, from the 4.468% May 12 2026 auction; statutory caps. A1. |
| `bls-eci-news-release.txt` (ECI, Sept 2026) | Wages and salaries +3.1% over 12 months. A3. |
| `bls-cpi-news-release.txt` (CPI, Nov 2026) | All items +3.7% over 12 months ending November. A3 (a 3% raise is a real pay cut at this inflation rate). |
| `ecfr-reg-z-1026-36.txt` (12 CFR 1026.36(c)(3)) | Payoff statement must state the total outstanding balance as of a specified date and be sent within 7 business days of a written request. A4. |
| `cfpb-payoff-statement.txt` | CFPB amortization explanation (interest front-loaded; lenders use a standard formula). A4. |
| `cfpb-student-loans.txt` | Federal vs private context for A1 caveats. |

Not obtainable: studentaid.gov pages (RAP formula, standard-plan tiers) closed the connection from the sandbox. Consequence, stated honestly: no RAP/IBR/PSLF payment figures are planned anywhere; RAP vs IBR completions are `deferred` as a follow-on page that needs that primary source. A1 uses only the generic amortization formula plus the FSA rate table, and sends income-driven readers to the existing forgiveness and standard-plan guides.

Strongest counterexamples tested: A1 "a fixed 10-year payment is your payment" fails for anyone on an income-driven plan, in deferment or with a capitalizing balance; A2 "higher APY always wins" fails when the account has a balance tier, a promotional rate that ends, or a variable rate; A3 "a 3% raise is a raise" fails against 3.7% CPI; A4 "extra payments always beat investing" is not claimed (links the existing pay-off-or-invest tool; the walk-away case is a loan rate below the reader's after-tax return or an unfunded emergency fund).

## 4. Duplicate and existing-page decisions (`research/coverage-lookup.txt`)

- A1 `/student-loan-calculator/`: lookup found no student-loan payment/payoff calculator (only guides, a roundup, a comparison and the wage-garnishment calculator, all different reader goals). Create.
- A2 `/apy-calculator/`: nearest are `/investing/high-yield-savings-calculator` (earnings at an APY you already know), `/compare/apr-vs-apy` (concept) and `/cd-calculator/`; none converts a stated rate and compounding into APY, or APY back to a rate. Create.
- A3 `/salary-calculator/raise-calculator/`: lookup found no home; the salary hub converts pay periods only. Create.
- A4 `/mortgage/payoff-calculator/`: exists (updated 2026-10-14) and already answers extra payments plus three payoff-vs-balance FAQs, but has no biweekly, lump-sum, escrow, target-date or worked payoff-amount section. Enrich additively, no new URL. A standalone "payoff higher than balance" guide was considered and rejected (demand 75-90/mo, existing FAQs).
- Excluded as already covered: hourly to salary (40,500/mo) is the existing `/salary-calculator/` hub's stated purpose (title "Convert Hourly Wage and Annual Pay"); state/city take-home is partly covered by `/paycheck-calculator/` (federal plus nine no-wage-tax states, 2026-12-09) with the remaining state tables deferred.
- Checked commits: no commit names any of the four topics (`Commits naming the topic: none`).

## 5. Per-page preparation checks

| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| A1 /student-loan-calculator/ | PASS, no existing calculator | Excluded by section G (financial services); ordinary format | Calculated, no tested claim | Planned, conditional on fixed-rate federal loan | coverage-lookup, FSA rates capture, keyword-volumes, serp |
| A2 /apy-calculator/ | PASS, distinct from HYSA/CD/APR pages | Excluded; ordinary format | Calculated from Reg DD formula | Planned, conditional on fixed compounding and no tiers | Reg DD capture, serp, keyword-volumes |
| A3 /salary-calculator/raise-calculator/ | PASS, no home | Excluded; ordinary format | Calculated; reported BLS ECI/CPI figures labelled as BLS | Planned, conditional on inflation comparator | BLS ECI and CPI captures, serp |
| A4 /mortgage/payoff-calculator/ | PASS, enrich existing page | Excluded; ordinary format | Calculated; Reg Z paraphrase attributed | Planned, walk-away when loan rate < after-tax return or no emergency fund | Reg Z, CFPB captures, existing spoke inspected |

## 6. Tool and presentation feasibility

All three new pages are client-side deterministic calculators (formula plus sourced constants), each under the ~30 KB gz island budget, mirroring `LoanPaymentCalculator.tsx`, `HysaVsCdCalculator.tsx` and `BonusPaycheckCalculator.tsx` wiring (island in `src/components`, hub/spoke entry in `src/data/calculators.ts` or `spokes-*.ts`, `LIVE_IDS` in `registry.ts`). A4 reuses the existing mortgage payoff island. No per-use paid API.

## 7. Growth, publication and measurement scope

`growth.json` per route: hypothesis = a working calculator with a first-section answer earns incremental clicks on the validated head and its question family; baseline `not-yet-published` (new routes) with age-matched comparator; A4 baseline from GSC when available, otherwise `unavailable` (never zero). 28/56-day windows declared at publish. Publication scope: commit, push, live verification and IndexNow, all authorized by the unattended caller. No uplift is claimed.
