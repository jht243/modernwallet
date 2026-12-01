# Podcast pain pass 2026-12-01 - BUILD readiness (NO CANDIDATE SURVIVES)

Run id 4c2253aa35714f43b056832a6c6f756d, job podcast-pain-2026-12-01. Preflight: 31 parts delivered, check = delivery-complete-sources-current.
No approval-manifest.json and no chart were produced: a skeleton manifest would have contained only unsourced rows (YMYL, no invented figures).

## Coverage (research/coverage-lookup.txt, coverage_lookup.py vs 918 repo pages / 939 sitemap routes)
- Priority "safe withdrawal rate / how much can I spend from portfolio": COVERED by /guides/retirement-withdrawal-strategies ("Safe Rates and Account Order", 4% rule to bucket plans), plus withdrawal calculator, retirement income calculator and /guides/how-much-do-i-need-to-retire-by-age. Not a new-page gap; a duplicate would cannibalize.
- Tax-free account mix: covered by /guides/tax-free-retirement-account and Roth/Traditional compare pages.
- retirement withdrawal taxes: covered by retirement-withdrawal-strategies.

## Demand (SEMRUSH us, research/keyword-volumes.json)
safe withdrawal rate 720 KD62; 4% rule 2900 KD15; retirement budget 1300 KD36; tax free retirement income 390; how much can i spend in retirement 170; retirement spending smile 90 KD21; average retirement spending 70; retirement spending by age 50 (below floor); how much do retirees spend per month 40 (below floor).
Only genuinely uncovered terms: "4% rule" (no dedicated page) and "retirement spending smile" (90/mo). Neither has a retrievable primary source: investor.gov glossary page returned no definition text, Morningstar/Fidelity 403, finra insights 404, bls.gov and ssa.gov 403. Bengen/Trinity/Blanchett figures cannot be cited from the official or primary source, so not built.

## Deferred rows revalidated once (2026-12-01)
- house-hacking: hud.gov 4000.1 landing 200 (research/sources/hud-4000-1-landing.txt) but zero owner-occupancy / 2-4 unit text; still deferred.
- retirement-budget: bls.gov 403, ssa.gov 403 (research/sources/bls-ssa-403.txt); still deferred.
- how-to-appeal-property-taxes: state/county-specific, no single primary source; still deferred.
Ledger deferred_rows updated with this run's note and the 2 new deferred candidates.

## Blockers
Primary-source access (bls.gov, ssa.gov, morningstar, fidelity 403; hud current handbook text absent). Next: supply a fact list (Bengen 1994, SSA/BLS) or a browser-capable fetch.
