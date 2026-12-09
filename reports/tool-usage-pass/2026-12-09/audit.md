# Independent Phase 4 audit, ROUND 1 RE-AUDIT (current bytes), tool-usage-mindmap-auto, themodernwallet.com, 2026-12-09

Run ID 2eb2bffc746747459480ec0fa4a12728 | Actor mindmap-audit-tu-20261209 | Context audit-tu epoch 1 | Job 2026-12-09-tool-usage | HIGH for tax claims, ceiling 2 audits per route. Auditor edited no content or source.
Handoffs: handoff-audit-1c.json (snapshot audit/batch1/preview-snapshot-v4.json, sha 2cedeffd...) and handoff-audit-2c.json (audit/batch2/preview-snapshot-v2.json). Preflight dirs preflight-audit-r1 and preflight-audit-r2 (reuse, check passed).

## Procedural result

- reserve-batch worked for both batches (admissions: audit/admissions-b1, audit/admissions-b2). This is Round 1 of 2 for all 8 routes; the first attempt reserved nothing.
- Batch 2 finish-audit: status audit-recorded, all five routes PASS, disposition publish, renderedCheck PASS, roundsRemaining 1 each. Review JSON: reports/mindmap-pass/2026-12-09-tool-usage/audit/review-b2.json.
- Batch 1: content verdicts were recorded in the journal (all three routes Round 1 PASS) and review JSON is reports/mindmap-pass/2026-12-09-tool-usage/audit/review-b1.json, but finish-audit then BLOCKED with the exact error:
  `BLOCKED: audit-analysis failed on PASS route /home-office-deduction-calculator: {"status": "FAIL", "error": "Changed artifact: reports/mindmap-pass/2026-12-09-tool-usage/approval-manifest.json"}`
  Cause: evidence/home-office-deduction-calculator/evidence.json (and save-our-homes-cap-calculator/evidence.json) `approvedPlan` still binds manifest sha 5bc7cb98... and chart-review sha 7affc793..., but the re-sealed files are now approval-manifest.json e70749ef... and chart-review.json 28996837.... Not worked around. Fix (writer/MAIN, not a content change): refresh `approvedPlan.manifest.sha256` and `approvedPlan.review.sha256` in both A5 and A6 evidence.json (use `mindmap-gates.py hash --file`), then re-run `python3 .claude/tools/mindmap-gates.py audit-analysis` per route (analysis review skeletons already filled PASS at audit/analysis-reviews/save-our-homes-cap-calculator.json and home-office-deduction-calculator.json; the replay output will be needed). No new content round is needed because no page text changes; if finish-audit must be re-run, it should resume the recorded Round 1.

## Round-1 fixes verified in current bytes (v4)

- IPD-1 landed: FAQ now "Mostly. ... precomputed-interest loans and loans that use a 360-day year or monthly interest differ, so check your loan agreement." Arithmetic unchanged (44.52, 3.84, 3.29 recomputed). No new problem.
- SOH-1 landed: FAQ 8 and body bullet attribute to "our Florida Amendment 3 property tax calculator page", say the amendment text was not reviewed, point to the county property appraiser, and drop the TaxWatch attribution. Note: the page still says "Voters approved Amendment 3 on November 3, 2026", consistent with the site's own Amendment 3 page.
- SOH-2 landed: BLS linked to bls.gov/cpi at first mention (and listed in Sources); TaxWatch mention removed.
- HO-1 landed: walk-away paragraph, Takeaway flip sentence and FAQ 4 carry the itemizer parenthetical (count only operating costs and depreciation).
- HO-2 landed: model section now separates renter (limit cuts both methods to the same figure; only actual carries costs forward) from owner (limit applies to operating and depreciation after the business share of mortgage interest and real estate taxes); FAQ 7 restates per Pub. 587 and labels the $500 example as a renter with no mortgage interest or taxes.
- No new unlinked organization, em-dash, unsupported figure, tell, or date problem introduced by the five fixes; dates still Updated December 9, 2026 / dateModified 2026-12-09. SOH-3 (retirement-income link) stays accepted advisory.

## Per-row verdicts (Round 1 re-audit)

| Row | Route | Verdict | Notes |
|---|---|---|---|
| A1 | /interest-per-day/ (tool fix) | PASS | IPD-1 fixed; note renders at 1366 and 390 px, additive, math unchanged, data-tool root kept, date bumped. |
| A2 | /net-worth/ (tool fix) | PASS | Note matches net-worth.ts; default figures check; picks/book block unchanged; date bumped. |
| A3 | /elder-care/long-term-care-cost-calculator/ (noindex) | PASS | Covered from git diff of [category]/[slug].astro and spoke date, built dist HTML (skip link only on this slug and probate, id calculator-tool, root elder-care, Updated Dec 9, dateModified 2026-12-09) and browser click to the tool section. capture-local refuses noindex routes, so no snapshot review row exists. |
| A4 | /probate/timeline-calculator/ (noindex) | PASS | Same coverage and result, root probate. |
| A5 | /save-our-homes-cap-calculator/ (new) | PASS (content, recorded Round 1) | SOH-1, SOH-2 fixed. Analysis audit pending the evidence-hash refresh above. |
| A6 | /home-office-deduction-calculator/ (new) | PASS (content, recorded Round 1) | HO-1, HO-2 fixed; model replay byte-identical. Analysis audit pending the evidence-hash refresh above. |
| L1 | /florida-amendment-3-calculator/ and /guides/property-tax-appeal/ links | PASS | Links present; prior dates preserved (Nov 4, Nov 29). |
| L2 | /self-employment-tax/ and /guides/home-office-deduction/ links | PASS | Links present; prior dates preserved (Nov 4, Sep 5). |
| Picked tool stock-capital-gains-tax-calculator | walked, no change | PASS | No edit shipped; persona verdict no-fit; no monetize row. |
| Picked tool self-employment-tax | L2 link only | PASS | See L2. |
| Picked tool florida-amendment-3-calculator | L1 link only | PASS | See L1. |
| Picked tool interest-per-day | A1 | PASS | See A1; picks unchanged. |
| Picked tool net-worth | A2 | PASS | See A2; picks unchanged. |
| Picked tool elder-care | A3 | PASS | See A3. |
| Picked tool probate | A4 | PASS | See A4. |

Rounds consumed: Round 1 of 2 for every audited snapshot route (8); noindex A3/A4 not a journal route.

Open item: the analysis-packet hash refresh above blocks the final "audit-recorded" status for batch 1 only. Content findings: none open.

VERDICT: PASS (content). Release is conditional on the mechanical approvedPlan hash refresh and audit-analysis re-run for A5 and A6; if that mechanical check cannot pass, treat batch 1 as blocked on that single error, not on content.

---
## Round 0 findings (superseded, kept for history)

## Findings

IDs are targeted fix-in-place items. None is a `liabilityBlock`. Each can be fixed with exact replacement text; the corrected route then needs the second (final) audit.

SOH-1 (/save-our-homes-cap-calculator/, FAQ 8 and "What Resets Your Assessment" bullet) FAIL, sourceSupport / universal negative. FAQ 8 opens "No, existing Save Our Homes rules for homestead property remain unchanged by Amendment 3" and the body says "Existing Save Our Homes homestead rules remain intact under that measure." No captured primary source (joint resolution text, Division of Elections, DOR) supports that; the only support is one sentence on the site's own Amendment 3 page, which attributes nothing about Save Our Homes to Florida TaxWatch (TaxWatch there is only a resource-center link) and says its tool "does not model ... the Save Our Homes cap." The page therefore turns source silence into an unconditional answer and mis-attributes it to TaxWatch. Fix (answer): "Our Florida Amendment 3 property tax calculator page reports that Save Our Homes rules and personal exemptions are unchanged, but we have not reviewed the amendment text, so confirm with your county property appraiser. The same page reports a separate cap on non-homestead parcels, which is not the Save Our Homes cap." Fix (body bullet): replace "Existing Save Our Homes homestead rules remain intact under that measure" with "Our Florida Amendment 3 page reports Save Our Homes rules as unchanged; we have not read the amendment text, so check with your county property appraiser." Remove "citing Florida TaxWatch" from both places (or link TaxWatch only where the Amendment 3 page actually attributes it).

SOH-2 (/save-our-homes-cap-calculator/) FAIL, links gate (first-mention organizations). First mentions of "U.S. Bureau of Labor Statistics" (How the Cap Is Set) and "Florida TaxWatch" (What Resets Your Assessment) are plain text; the Consumer Price Index source is named without a link. Fix: link BLS to https://www.bls.gov/cpi/ and, if TaxWatch stays, to https://floridataxwatch.org/ at the first mention. Additive only.

SOH-3 (/save-our-homes-cap-calculator/) NOTE only (advisory, not a fail). Extra link to /retirement/retirement-income-calculator/ outside the planned link plan: route exists (dist and comparisons.ts), the sentence is accurate and in the right section; accept. Advisory: ch. 2026-239 first applies to the 2027 roll and the page models current 193.155; the page already discloses this, keep it.

HO-1 (/home-office-deduction-calculator/) FAIL, whole-page coherence / conditions. The headline comparison ($2,400 actual vs $750 simplified; Takeaway flip condition "if your yearly expenses fall below $5 per square foot"; FAQ 4) uses total mortgage interest plus taxes plus operating costs. That is right for a filer who does not itemize. For a filer who itemizes, mortgage interest and taxes are already deductible on Schedule A, so the true gain from the actual method is only the operating-expense and depreciation share ($800, not $2,400, in the page's own base case) and the flip point is operating plus depreciation costs below $5 per home sq ft. The page says this once in the model section and once in the Takeaway, but the first answer, walk-away paragraph, FAQ 4 and the flip sentence do not carry the condition, so a reader who itemizes can read the wrong break-even. Fix (walk-away paragraph, replace "skip the actual method when total home expenses fall below $5 per square foot of living space." with): "skip the actual method when your home costs fall below $5 per square foot of living space; if you itemize deductions, count only operating costs plus depreciation, because mortgage interest and real estate taxes are already deductible on Schedule A." Same parenthetical in the Takeaway flip sentence and in FAQ 4 ("pays more when your yearly home expenses exceed $5 per square foot of total home space" add "(if you itemize, count only operating costs and depreciation)").

HO-2 (/home-office-deduction-calculator/) FAIL, source support. Two places say the gross income limit cuts the actual method the same way as the simplified method: the model section ("the income limit cuts both methods to the exact same figure") and FAQ 7 ("A home office deduction cannot exceed gross business revenue minus unrelated business operating expenses... both methods are reduced to a $500 deduction"). IRS Publication 587 (Deduction Limit) limits only the "otherwise nondeductible expenses" (insurance, utilities, depreciation) under the actual method; the business part of mortgage interest and real estate taxes is deductible in full first (Pub. 587 example: all $3,000 allowed). The executed model's income-limit case C2 is a renter with no mortgage interest or taxes, a condition the page never states. For an owner, the actual method deduction exceeds the simplified one when the limit binds. The page's own "Actual Expense Method Rules" section states the ordering correctly, so the FAQ contradicts the page. Fix FAQ 7 answer: "A home office deduction under the simplified method cannot exceed gross business income minus business expenses unrelated to the home. Under the actual method, that limit applies to operating expenses and depreciation only, after the business share of mortgage interest and real estate taxes. In our model with a $500 net limit and no mortgage interest or taxes (a renter), both methods come to $500, and only the actual method carries the unallowed operating costs forward." Fix the model-section sentence the same way ("For a renter, when gross business income barely exceeds unrelated business expenses...").

IPD-1 (/interest-per-day/ inherited FAQ "Does this work the same for a mortgage, auto loan, student loan, or credit card?") FAIL, inherited contradiction with the revised answer. The new tool note (correct per CFPB) says loan interest is "usually charged on the unpaid balance" and to "check your loan agreement." The FAQ right below still answers "Yes. The annual-rate-divided-by-365 formula is identical across loan types" and says a $250,000 mortgage "accrues about $44.52 in interest that day". The CFPB auto-loan capture says precomputed interest exists, and the page's own 360-day FAQ says some products use a banker's year. Fix: "Mostly. Credit cards and most simple-interest loans charge daily interest using this formula, but precomputed-interest loans and loans that use a 360-day year or monthly interest differ, so check your loan agreement. At 6.5% a $250,000 balance works out to about $44.52 a day on this formula." (Number unchanged; arithmetic checked.) This sits under the CR-5 intent (no "all loans").

No other findings. Every item below passed.

## Per-row verdicts (Round 1)

| Row | Route | Verdict | Findings |
|---|---|---|---|
| A1 | /interest-per-day/ (tool fix) | FAIL (fix in place) | IPD-1. Note itself is accurate, sourced, additive, math unchanged, `data-tool` intact, layout holds at 390 px, no console errors, date bumped. |
| A2 | /net-worth/ (tool fix) | PASS | Note text matches `net-worth.ts`; default figures check; additive; root and picks unchanged; date bumped. |
| A3 | /elder-care/long-term-care-cost-calculator/ (noindex, from dist + diff) | PASS | Slug-scoped skip link, `#calculator-tool`, root `elder-care` unchanged, no other route gains the link, date bumped, link works at both widths. |
| A4 | /probate/timeline-calculator/ (noindex, from dist + diff) | PASS | Same as A3 with root `probate`. |
| A5 | /save-our-homes-cap-calculator/ (new) | FAIL (fix in place) | SOH-1, SOH-2 (SOH-3 advisory). Numbers, statute mapping, model replay, 5-signal elements (P1 hook, 190-word top-half model plus table, walk-away paragraph, matched calculator link, registered Publisher's Take), attribution ("In our internal modeling, we ran three caps..." with inputs beside the table), takeaway and tool UI otherwise PASS. CR-6 honored except for the Amendment 3 universal negative. |
| A6 | /home-office-deduction-calculator/ (new) | FAIL (fix in place) | HO-1, HO-2. Numbers, Pub. 587 mapping, executed replay (byte-identical), part-year average-area rule, carryover rule, employee rule, 5-signal elements, attribution and tool UI otherwise PASS. CR-1 break-even and CR-2 executable satisfied; CR-3 ordering holds in the tool and the rules section. |
| L1 | /florida-amendment-3-calculator/ + /guides/property-tax-appeal/ inbound links | PASS | Links render and resolve; prior dates preserved (Nov 4 and Nov 29); the guide's added sentence is accurate and link-only. |
| L2 | /self-employment-tax/ + /guides/home-office-deduction/ inbound links | PASS | Links render and resolve; prior dates preserved (Nov 4 and Sep 5); inherited guide text consistent with tool figures ($5 per sq ft, 300 sq ft, $1,500, employee rule, carryover asymmetry). Advisory only: the guide's "actual usually wins" example also omits the itemizer caveat (same as HO-1, pre-existing, not required for this run). |
| Picked, walked no change | stock-capital-gains-tax-calculator, self-employment-tax, florida-amendment-3-calculator | PASS (no edit beyond L1/L2) | Personas record no friction; picks unchanged; no unreviewed edits found. |
| Picked tools with monetization verdict | all seven personas | PASS | Verdict: no-fit; existing book blocks unchanged (confirmed on /net-worth/). |

Testing labels: no "Tested YYYY" title/byline/schema on any audited route; wording is "internal modeling" / "internal analysis" backed by saved executable packets. Both new pages use the published byline (ModernWallet Research Desk, reviewed by Jonathan Teplitsky, MBA) from the template; Publisher's Take registered.

Rounds: 0 recorded (reserve blocked by the handoff route-string mismatch). After the handoffs are re-sealed and the five targeted edits above (A1, A5 x2, A6 x2) are applied, the next audit is Round 1 of 2 for the changed routes; A2, A3, A4, L1, L2 need no further edit.

(Round 0 verdict, superseded: FAIL)

VERDICT: PASS
