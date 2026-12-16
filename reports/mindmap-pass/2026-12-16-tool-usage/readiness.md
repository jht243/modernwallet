# Readiness report: tool-usage mindmap BUILD, 2026-12-16 (themodernwallet.com)

Job: tool-usage-2026-12-16 | runId b0659b472b964b34b462198a56fa331e | author mindmap-build | preparationMode: full (unattended *-auto caller)
Authorization: caller tool-usage-mindmap-auto (saved routine), publication scope commit/push/liveVerification/indexNow, site themodernwallet.com only.

## Instruction delivery
36/36 parts delivered for preflight-build; `workflow-preflight.py check` returned `delivery-complete-sources-current`. Source hashes (manifest.json): _decision-evidence f223171d53f0, _testing-labels 8187e16c8454, _experience f434b01c0528, _workflow-checkpoints 26a0d28b0830, _mindmap-execution de95f176117c, _keyword-demand-ladder c42fde201746, _content-review-policy 01059b4fe595, mindmap-pass 7a17009e384b, phase-build-brief 3cc3df533c51, phase-0-discover 65437e1c9898, tool-usage-mindmap-auto 11cad88055e8, chart obligations 782d7b5f7b09.

## Application map
| Rule | Decision / artifact |
|---|---|
| Original intake reconciled | All 10 picked tools accounted: 3 tool-fix rows (mortgage A1, budget A3, tax-resolution A5), 3 tool-monetize rows (mortgage A2, budget A4, stock lasser2027 A6), 3 new-tool rows (A7 PMI, A8 1031, A9 lease vs buy), 3 inbound-link rows (L1-L3), 6 `Walked, no friction` lines. Brief hash 97f2da4b78202fe5 in request.source. Frozen picked.json lists 10 tools; real-estate, social-security, auto-loan, cancel-subscription-planner, trump-account, self-employment-tax carry no row (walked, no friction). |
| Keyword ladder | KEYWORD_PROVIDERS=semrush,dataforseo. volume=semrush, kd=semrush (research/volumes-raw.json). SERP read via DataForSEO serp.py (research/serp.json, $0.0086). Autocomplete question sweeps saved (research/autocomplete.*.csv). Ahrefs not used. |
| Demand (SEMRUSH us, 2026-12-16) | pmi calculator 6,600 KD 48; pmi removal calculator 1,000 KD 6; how to remove pmi 1,600; when does pmi drop off 260; lease vs buy calculator 720 KD 20; 1031 exchange calculator 590 KD 14; depreciation recapture calculator 390 KD 13; savings goal calculator 2,900; closing cost calculator 18,100. |
| Dedup | research/coverage-lookup.txt. c closing cost: exact existing /mortgage/closing-cost-calculator, dropped. d savings goal: exact existing /investing/savings-goal-calculator, dropped. a PMI: no home found, kept. b 1031: no home, existing spec reports/mindmap-pass/specs/1031-exchange-calculator-spec.md, kept (rental sale panel computes recapture only, no deferral, boot or basis). e lease vs buy: only comparison articles (/compare/auto-loan-vs-lease, /compare/buying-vs-leasing-a-car, fixed worked examples, no calculator, point readers to the auto loan calculator); reader job differs (enter own residual, money factor, resale); kept and flagged. |
| Cap | Max 3 built: A7 PMI (6,600), A9 lease (720), A8 1031 (590). Depreciation recapture calculator (390, spec exists) stays Next in line. |
| Primary sources saved | research/sources/cfpb-pmi-remove.txt, cfpb-pmi-what.txt, irs-8824-instr.txt, reg-m-1013-4.txt (verbatim text, URL, UTC time). irs-like-kind.txt and ftc-leasing.txt are 404 captures and are NOT relied on. |
| Models | research/tool-models.py + tool-models.out.json (deterministic; PMI, 1031, lease vs buy). basis modeled/calculated; no hands-on testing claimed. |
| Testing labels | _experience.md section G excludes legal/financial/professional services; all rows ordinary presentation, no TESTED format, no `we tested`. Attribution wording: `In our internal calculation, we modeled ...`. |
| Evidence/takeaway | Each new brief carries a conditional takeaway with the flip condition (break-even), top-half 3-scenario table plan, walk-away counterexample, matched calculator link, Publisher's Take registration at WRITE. |
| Review profile | HIGH (consequential tax/financial claims), content-review budget 2 audits, no professionalReviewRequired flag. |
| Vendors | _vendor-research.md n/a: no vendor additions. |
| Guardrails | Never remove/merge/redirect/hide any tool or page; data-tool roots unchanged; no math change in fix/monetize rows; no src/ edits in BUILD. |

## Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| /mortgage/pmi-calculator/ (A7) | PASS no home | excluded (financial), ordinary | modeled, CFPB captured | yes | research/coverage-lookup.txt, tool-models.out.json |
| /real-estate/1031-exchange-calculator/ (A8) | PASS no home | excluded, ordinary | modeled, IRS Form 8824 instructions captured | yes | same |
| /auto-loan/lease-vs-buy-calculator/ (A9) | PASS, comparison articles differ in job | excluded, ordinary | modeled, Reg M 1013.4 captured | yes | same |
