# Phase 0 manifest: tool-usage pass 2026-12-16 (themodernwallet.com)

Duplicate check: passed -- 3 new-page rows checked, 0 matched an existing page

Chart: reports/mindmap-pass/2026-12-16-tool-usage.md (rendered from approval-manifest.json after independent chart review; review input: reports/mindmap-pass/2026-12-16-tool-usage/draft-chart.md). Authorization: caller tool-usage-mindmap-auto (unattended, sole publication scope commit/push/live verification/IndexNow). Job: tool-usage-2026-12-16.

## Duplicate check

passed -- 3 new-page rows checked, 0 matched an existing page

Basis: coverage_lookup.py (research/coverage-lookup.txt and research/coverage-lookup-chart.txt). The two candidates that did match were dropped before the chart: closing cost calculator (exact existing /mortgage/closing-cost-calculator) and savings goal calculator (exact existing /investing/savings-goal-calculator). Related-only pages for the three kept rows (different reader job, flagged for the chart reviewer): A7 /guides/pmi-cancellation-housing-order and /mortgage/down-payment-calculator; A8 /compare/1031-exchange-vs-opportunity-zone; A9 /compare/auto-loan-vs-lease and /compare/buying-vs-leasing-a-car.

## Question evidence

Every new-tool row's question is PAA- and completion-backed (A7 5/6 on-topic, A8 6/6, A9 6/6). Tool fix and monetize rows A1-A6 carry persona-question tags; A3, A5, A6 are `[verb-only - no PAA, no completions]` (persona questions, no search demand needed for a tool fix).

## Emerging search patterns detected this run

| Cluster (theme) | Member queries | Why emerging | Lever | Target | Format |
|---|---|---|---|---|---|
| PMI cost and removal | pmi calculator 6,600; pmi removal calculator 1,000; how to remove pmi 1,600; when does pmi drop off 260 | coverage gap: no page computes monthly PMI or the end date | create new content | /mortgage/pmi-calculator/ | calculator |
| 1031 exchange deferral | 1031 exchange calculator 590; PAA 95% rule, 200% rule | coverage gap: sale tax priced, deferral/boot/basis not | create new content | /real-estate/1031-exchange-calculator/ | calculator |
| Lease vs buy | lease vs buy calculator 720; PAA 90%/1.5%/1% rules | intent mismatch: articles with fixed example only | create new content | /auto-loan/lease-vs-buy-calculator/ | calculator |

## Phase table

| Phase | Rows | Plan |
|---|---|---|
| 1 Cannibalization detection (advisory) | 3 | FLAG only: /guides/pmi-cancellation-housing-order vs /mortgage/pmi-calculator/ (policy news vs computation, differentiate); /compare/auto-loan-vs-lease vs /auto-loan/lease-vs-buy-calculator/ (qualitative vs calculator, differentiate); no edits |
| 2 Metadata | 0 | skipped, no rows |
| 3 New content | 3 | Create /mortgage/pmi-calculator/ [calculator, BUILT in 3c] answers "How much is my PMI, and when does it go away?" in section 1 (A7); create /real-estate/1031-exchange-calculator/ [calculator] answers "How much tax does a 1031 exchange defer on my rental sale?" in section 1 (A8); create /auto-loan/lease-vs-buy-calculator/ [calculator] answers "Is it cheaper to lease or buy this car?" in section 1 (A9) |
| 4 Audit | - | Adversarial review of the 3 new tools and the 6 tool-fix/monetize diffs |
| 5 Body text | 6 | A1 /mortgage/ PMI note (AutoLoanCalculator.tsx, tool fix); A2 /mortgage/ ToolPicks whenever mortgageMode (tool monetize); A3 /budget/ examples line (BudgetCalculator.tsx, tool fix); A4 /budget/ ToolPicks (tool monetize); A5 /tax-resolution/ skip link + tool-section id for calc.id==='tax-resolution' only (src/pages/[category]/index.astro, tool fix); A6 /stock-capital-gains-tax-calculator/ add lasser2027 so 3 types render (tool monetize) |
| 6 Internal linking | 3 + inbound | L1 PMI calculator from mortgage hub cross-links, down-payment spoke FAQ, PMI housing-order guide and the A1 note; L2 1031 calculator from real-estate hub cross-links, capital-gains spoke and the land-sale guide; L3 lease calculator from auto-loan hub cross-links, lease buyout guide and how-to-buy-a-car guide |
| 7 Sitemap + IndexNow | - | Add 3 routes; lastmod on substantive changes only; IndexNow list prepared, submitted after live 200 |
| 8 Summary | - | Print run summary, auto-continue |
| 9 Commit + deliver | - | Single commit; push; verify live routes, data-tool roots and data-tool-picks blocks; IndexNow for live URLs only |

Walked, no friction: real-estate (/real-estate/capital-gains-calculator/); social-security-taxable-benefits-calculator; auto-loan (/auto-loan/payoff-calculator/); cancel-subscription-planner; trump-account; self-employment-tax.

## Next in line (not built this run, 3-tool cap)

- depreciation-recapture-calculator (390/mo KD 13; spec reports/mindmap-pass/specs/depreciation-recapture-calculator-spec.md, seed real-estate; the rental sale tool already shows the recapture slice, so lowest priority).
- Dropped as already covered: closing cost calculator (/mortgage/closing-cost-calculator/), savings goal / sinking fund calculator (/investing/savings-goal-calculator/).

Keyword data: volume=semrush, kd=semrush (DataForSEO live SERP only, $0.0086).
