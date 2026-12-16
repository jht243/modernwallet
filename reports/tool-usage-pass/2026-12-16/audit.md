# Phase 4 audit, tool-usage 2026-12-16 (run b0659b47, job tool-usage-2026-12-16), Round 1 of 2

Auditor: mindmap-audit (independent of mindmap-write). Snapshot: reports/mindmap-pass/2026-12-16-tool-usage/audit/preview-snapshot.json (sha256 f185ec5a...). Review: .../audit/review.json. Recorded via audit-batch.py finish-audit (reserve-batch, content-review-policy record). Each route has 1 round used, 1 remaining (maximum 2).

Method: preflight delivered 36/36 parts and passed check. I read rendered text and HTML for all 14 routes, replayed the three evidence models in an isolated directory (byte-identical to saved output.json), independently recomputed the PMI schedule, verified 1031 basis/tax arithmetic and the lease break-even, compared claims to the saved CFPB, IRS Form 8824 and Reg M sources, and read the source diff and new libs/components. Limitation: the three islands are client-rendered, so tool-side additions (PMI note, ToolPicks, examples note) were verified from source and static HTML, not a browser screenshot.

## Verdicts by route
| Route | Verdict | Disposition | Findings |
|---|---|---|---|
| /mortgage/ | FAIL | rework-and-reaudit | MG-1 |
| /budget/ | PASS | publish | none |
| /tax-resolution/ | PASS | publish | none |
| /stock-capital-gains-tax-calculator/ | PASS | publish | STK note (below) |
| /mortgage/pmi-calculator/ | FAIL | rework-and-reaudit | PMI-1, PMI-2, PMI-3 (advisory) |
| /real-estate/1031-exchange-calculator/ | FAIL | rework-and-reaudit | X1031-1, X1031-2 (advisory) |
| /auto-loan/lease-vs-buy-calculator/ | FAIL | rework-and-reaudit | LVB-1, LVB-2, LVB-3 (advisory) |
| /real-estate/capital-gains-calculator/ | PASS | publish | link-only, date preserved |
| /auto-loan/ | PASS | publish | link-only, date preserved |
| /mortgage/down-payment-calculator/ | PASS | publish | unchanged |
| /guides/pmi-cancellation-housing-order/ | PASS | publish | unchanged |
| /guides/avoid-capital-gains-tax-on-land-sale/ | PASS | publish | unchanged |
| /guides/auto-lease-buyout-calculator/ | PASS | publish | unchanged |
| /guides/how-to-buy-a-car/ | PASS | publish | unchanged |

## Prior chart-review findings
- CR-1 (PMI): FIXED. Page, lib/pmi.ts, model.py, FAQ and /mortgage/ A1 note use the original-schedule 78% date for automatic end (payment 84); extra payments move only the early request (66 to 44). Independently recomputed: payment $2,367.38, 80% at 66, 78% at 84, 80% with $200 extra at 44. Matches CFPB (reviewed Aug 28, 2026).
- CR-2 (5-Signal on link sources): ADDRESSED. Failing pages (down-payment FAQ, 4 guides) were not edited, placements dropped; inbound counts for A7/A8/A9 are met via CROSS_LINKS hub lists plus tool notes. Advisory: A1 to A6 hubs were not backfilled with 5-Signal blocks (tool-additive scope), logged not blocking.
- CR-3 (1031 balance): FIXED. All three scenarios satisfy net proceeds - cash out + new mortgage + cash added = replacement price; boundaries and calculator warnings handle gaps; basis 294,500 / 294,500 / 217,500 and deferred tax 36,825 / 24,325 / 26,075 recompute. Excess liabilities assumed do not offset cash received, matching the IRS Taylor/Finley example.
- CR-4 (lease): FIXED. Reg M cited only for disclosure terms; rent-charge formula and money factor x 2,400 labelled industry convention; opportunity cost and purchase sales tax listed as omitted.

## Guardrail checks
Tool edits are additive: lib/rental-sale-tax.ts, lib/budget.ts and every existing data-tool root are untouched, no calculation changed; three new islands carry data-tool roots (pmi-calculator, 1031-exchange-calculator, lease-vs-buy-calculator) and are client-side only. Books use ASINs already in the BOOKS catalog (amazon_pick api:false, so not re-resolved, acceptable; REQ-4 literal 're-resolved' not possible), ToolPicks renders rel="sponsored nofollow noopener noreferrer", the Amazon Associate disclosure and data-tool-picks, no stored prices. Modeled content is labelled "In our internal calculation/modeling", never tested; no tested badge or Tested-year claim. Dates: edited hubs show dateModified 2026-12-16 with earlier datePublished; link-only /auto-loan/ and /real-estate/capital-gains-calculator/ and unchanged pages preserve their dates.

## Findings (exact FIX replacements are in review.json)
- MG-1 /mortgage/ (FAIL, blocker): inherited FAQ "No, this calculator does not include private mortgage insurance (PMI)... until you reach 20 percent equity" contradicts the tool, which adds an estimated PMI line to PITI, contradicts the new A1 note, and misstates when PMI ends (CFPB: request at scheduled 80%, automatic at 78%). Fix the FAQ answer in src/data/calculators.ts (replacement supplied).
- PMI-1 /mortgage/pmi-calculator/ (FAIL): "Crucially", "utilize", "A critical legal definition", "rigid standard".
- PMI-2 (FAIL): four parallel conditions as First/Second/Third/Fourth in one paragraph; make a numbered list.
- PMI-3 (advisory): title 46 chars (target 50 to 60); 50-word opener; FAQ uses 0.5% vs page 0.6%; Publisher's Take 3 sentences and date format differs; orphan reviewer-notes aliases (/pmi-calculator/, /lease-vs-buy-calculator/, /1031-exchange-calculator/).
- X1031-1 /real-estate/1031-exchange-calculator/ (FAIL): "significant capital gains", "non-negotiable".
- X1031-2 (advisory): First/Second deadlines as prose plus a duplicated bullet block; CPA not defined.
- LVB-1 /auto-loan/lease-vs-buy-calculator/ (FAIL): "7 or more years" threshold is unsupported (model covers 36 months only; no source) and appears in counterexample, takeaway and what-would-change text.
- LVB-2 (FAIL): P1 calls $19,770 "total payments" but it is total outlay (cap reduction + fees + payments); tells: "It is essential to distinguish", "key leasing figures", "precise point... surrendering the keys", coy "the tool omits".
- LVB-3 (advisory): filler sentence "Our interactive modeling breaks down..."; unsourced rules-of-thumb FAQ; 3-sentence Take.
- STK note: A6 acceptance said ASIN "re-resolved by amazon_pick.py"; not possible (api:false). lasser2027 is an existing catalog ASIN used elsewhere; accepted.
- Scope note: the non-mortgage AutoLoanCalculator lease sentence and the RentalSaleTaxPanel 1031 sentence render on every route using those shared islands (link-only, accurate), not only the captured routes; their dates are correctly preserved as link-only.

No liabilityBlock and no professionalReviewRequired flag on any route (financial education, no medical or acute-safety content).

## Counters
Round 1 of 2 used for all 14 routes (roundsRemaining 1). The 7 PASS routes release at the recorded PASS; the 4 FAIL routes need a targeted fix pass (Rung 1 replacements supplied) and one independent re-audit, after which the exact final audited snapshot publishes regardless of result absent a liabilityBlock.


# Round 2 (final allowed round) re-audit

Snapshot: reports/mindmap-pass/2026-12-16-tool-usage/audit/preview-snapshot-r2.json (sha256 63487fdc...). Review: audit/review-r2.json. Reserved round 2 of 2 for the four reworked routes only (same job); 10 round-1 PASS routes unchanged (fingerprints identical in r2) and keep their recorded PASS. Models replayed again, byte-identical to saved output; replay files saved as analysis-reviews/<slug>.replay.json. audit-analysis verified for all three packets.

Prior findings verification (fresh full r2 text read):
- MG-1 fixed: /mortgage/ FAQ now says the P&I excludes PMI but the monthly total adds a 0.6 percent estimate, request at scheduled 80 percent, automatic at 78 percent, links the PMI calculator. Consistent with A1 note and CFPB.
- PMI-1 fixed (no Crucially/utilize/critical/rigid); PMI-2 fixed (four conditions are a list); PMI-3: title now 58 chars, Take reduced to two sentences with December 16, 2026 format, orphan aliases removed.
- X1031-1 fixed (significant/non-negotiable gone); X1031-2 advisory accepted.
- LVB-1 fixed ("well past the 36-month hold"; "seven or more years" survives only in hashed evidence.json, not user-facing); LVB-2 fixed ($19,770 is "total outlay", tells and "the tool" removed); LVB-3 advisory accepted.
CR-1 to CR-4 remain fixed. Figures unchanged and re-verified.

Round-2 recorded verdicts:
- /mortgage/ PASS (round 2, publish)
- /mortgage/pmi-calculator/ PASS (publish)
- /real-estate/1031-exchange-calculator/ PASS (publish)
- /auto-loan/lease-vs-buy-calculator/ PASS (publish)
- Round-1 PASS retained: /budget/, /tax-resolution/, /stock-capital-gains-tax-calculator/, /real-estate/capital-gains-calculator/, /auto-loan/, /mortgage/down-payment-calculator/, /guides/pmi-cancellation-housing-order/, /guides/avoid-capital-gains-tax-on-land-sale/, /guides/auto-lease-buyout-calculator/, /guides/how-to-buy-a-car/.

No liabilityBlock, no professionalReviewRequired. Remaining advisories (non-blocking): first PMI body sentence is long; 5-Signal not backfilled on A1 to A6 hubs. Note: finish-audit's whole-snapshot rendered check reports "review must cover every route exactly once" because r2 review covers only 4 routes; use workflow-handoff.py auto-seal --review-pair (round-1 snapshot/review for the 10 PASS routes plus r2 pair) to bind the composite.

VERDICT: PASS
