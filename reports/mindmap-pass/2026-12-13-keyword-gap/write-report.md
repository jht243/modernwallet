# WRITE report: keyword-gap-2026-12-13 (mindmap-write, run b51ad88a068349c69e47da742def6ecf)

Stage: WRITE complete locally. Not committed, not pushed. No audit performed (audit is a separate independent stage). No content_gen `fix` run.

## Snapshot
- Use: reports/mindmap-pass/2026-12-13-keyword-gap/audit/preview-snapshot-v2.json (snapshotSha256 15d2de335ae7f2f8dc7b8e7d22274b1fd88f5281e14a50447b365a4731ecdf82)
- Capture manifest: reports/mindmap-pass/2026-12-13-keyword-gap/audit/capture-manifest-v2.json
- Superseded (do not audit): audit/preview-snapshot.json (sha 9551d690...), captured before the state title/abbreviation edits and the fuel cost-per-mile rounding fix.
- Captured routes (6): /budget/fuel-cost-calculator, /mortgage/mortgage-calculator-by-state, /budget, /guides/how-to-make-a-budget, /mortgage/piti-calculator, /guides/property-tax-by-state-mortgage-payment.
- The 19 state pages under /mortgage/mortgage-calculator-by-state/<state>/ are part of A2 but are not manifest routes, so capture-local did not capture them. Built HTML is in dist/ for all 19.

## Writer
- content_gen preflight and every write/section call FELL BACK from Claude (both Anthropic keys: credit balance too low) to gemini-3.8-flash. Every draft's .meta.json records fallback_used. 21 generator pages: 2 `write` (A1, A2 hub) plus 19 `section` (state pages, slug mortgage-calculator-by-state--<state>). Cost about $1.
- Each state page is a `section` draft on the A2 packet (the gate only admits slug `<route>--<id>` in section mode).

## Evidence
- Both packets basis=calculated, validate-analysis PASS (structural). model.py + output.json executed for each. No testing claims, no TESTED label.
- A1 packet was refreshed after the drafts (cost per mile now 0.125 rounded to 4 places in the tool and model.py). Page prose says "12 cents a mile"; true figure is 12.5 cents. Left as written for the auditor.
- Client records: none used (cases.json had no relevant match).

## Files changed (update and add only)
Added: src/lib/fuel-cost.ts, src/components/FuelCostCalculator.tsx, src/lib/mortgage-by-state.ts, src/components/MortgageByStateCalculator.tsx, src/data/state-overrides-mortgage.ts.
Edited: src/components/CalculatorIsland.tsx (2 islands), src/data/spokes-budget.ts (A1 entry), src/data/spokes-mortgage.ts (A2 entry + stateVariants + one PITI link sentence), src/data/state-overrides.ts (register), src/data/types.ts (StateOverride.preset, .sections), src/data/reviewer-notes.ts (21 Publisher's Takes via register-reviewer-note), src/data/calculators.ts (/budget link sentence), src/data/guides.ts (how-to-make-a-budget bullet, property-tax guide sentence), reports/seo-research/target-keywords.md (new section).
Shared template edits (flag for audit): src/pages/[category]/[slug]/[state].astro (state pages now indexable via isNoindexedPath instead of hardcoded noindex, state preset merge, optional override sections, table styles) and src/pages/[category]/[slug].astro (empty commonMistakes list no longer renders an empty heading). Existing state pages are all under NOINDEX_PILLARS so their robots output is unchanged.
Link-only routes preserve their existing updatedDate (no date bump).

## Open items for the auditor
- F1 supporting keywords carried on the A2 hub; F5: only the 19 verified Tax Foundation rates, attribution visible, insurance a labeled $1,500 placeholder, PMI/HOA reader-entered.
- Existing /mortgage/piti-calculator worked example states P&I $2,075.68 for $320,000 at 6.75% for 30 years; the computed figure is $2,075.51 (used on the new pages). Pre-existing, not edited.
- Writer fact-guard notes: hub flagged untraceable numbers 0.014 and 2542.18 (the second is 2,075.51 + 466.67, correct arithmetic).
