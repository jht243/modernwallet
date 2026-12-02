# Readiness report: Mindmap BUILD, 2026-12-02 autocomplete (unattended)

Job: mindmap-2026-12-02-autocomplete. Author: build-worker. Preflight bundle: preflight-build (31 parts delivered, `check` = delivery-complete-sources-current).

## Intake accounting
- 1,380 completion rows read from the 5 frozen CSVs (SHA-256s in the manifest evidenceFiles), 1,379 unique strings; one exact duplicate. Per-row disposition: `candidate-dispositions.csv` (every row, no pre-filtering).
- Buckets: new-page 22 rows (4 pages), covered by existing routes 861, dropped 460 (out-of-scope jurisdiction/brand, noise: college net price, take-home pay, games/crypto, business accounting, format artifacts, exact duplicate), deferred 37.
- Autocomplete mix: 1,109 alphabet, 271 question completions. Per-source cap not an issue (completions supplied by caller).

## Research
- Demand: SEMRUSH first (KEYWORD_PROVIDERS=semrush,dataforseo), 88 phrases (volumes.json, volumes2.json). Key figures (US, SEMRUSH): fers retirement calculator 8,100 KD27; monte carlo retirement calculator 1,300 KD8 (retirement calculator monte carlo 210); wedding budget calculator 1,300 KD25; retirement countdown calculator 390 KD37; vacation budget 210; weekly budget 140.
- SERP/PAA: 12 heads read (serp.json, $0.0246). All winnable, no forum domination, AI Overview present on all.
- Coverage: coverage_lookup.py output saved (coverage-lookup.txt) for 31 candidates, plus grep of src/data. Existing site already has retirement hub + 11 spokes, net-worth hub + 7 spokes, budget hub + 5 spokes, emergency-fund calculator, savings-goal calculator, many guides. Retirement hub FAQ already says it is NOT a Monte Carlo calculator and already answers why calculators disagree (so no body update). Emergency-fund calculator FAQs already answer amount/income/timeline. Net worth 401k/home questions already in how-to-calculate-net-worth.
- Genuine gaps (no existing page): FERS pension calculator, Monte Carlo retirement calculator, retirement countdown, wedding budget calculator.
- Primary sources saved to research/sources: OPM FERS computation and types-of-retirement pages. Limitation: direct fetch of opm.gov/ssa.gov returned HTTP 403 (policy denial, not retried); the OPM text came via WebFetch as extracted quotations and is labelled as such in the files. SSA-dependent pages (retirement age / full retirement age, 2,900-4,400 vol, KD 66-84) are deferred, not invented.

## Local rules applied
- Testing: _experience.md section G excludes financial services; calculators here are calculated/modeled, never TESTED. testing-evidence stays empty for these routes; ordinary presentation, accurate attribution ("our calculation uses ...").
- Evidence basis: A1 calculated (OPM formula, reported source); A2 modeled (seeded simulation, executed in WRITE); A3 calculated (date arithmetic); A4 calculated (user-allocated split, no cited industry averages).
- YMYL: claims conservative, no guarantee language. Suggested review profile: A1 and A2 HIGH-eligible (consequential retirement-income figures), A3 and A4 STANDARD. Reviewer to classify.
- Reviewer notes (Publisher's Take) registered in WRITE per _experience.md.
- Phase 0 treated as approved per the caller's explicit unattended authorization (brief header).

## Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| A1 /fers-retirement-calculator/ | no home in coverage-lookup (military-retirement-calculator is a different system) | excluded (financial) ordinary | calculated from OPM formula | brief in manifest | opm sources, serp.json |
| A2 /monte-carlo-retirement-calculator/ | no home; hub FAQ confirms gap | excluded ordinary | modeled, seeded run in WRITE | brief in manifest | volumes.json, serp.json |
| A3 /retirement-countdown-calculator/ | no home | excluded ordinary | calculated | brief in manifest | volumes.json |
| A4 /wedding-budget-calculator/ | no home (budget hub is generic) | excluded ordinary | calculated, user inputs | brief in manifest | volumes.json |
