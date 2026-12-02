# Independent audit, tool-usage pass 2026-12-02 (themodernwallet.com)

Scope: uncommitted diff (5 files, 74 insertions, 0 deletions) vs chart reports/mindmap-pass/2026-12-02-tool-usage.md rows M1-M4 and STEP 3b of .claude/commands/tool-usage-mindmap-auto.md. Read-only.

## ASIN verification
amazon_pick.py --index Books re-run (keys passed only via env, not written anywhere):
- 1950967182 -> "LLC vs. S-Corp vs. C-Corp: Explained in 100 Pages or Less" (Simple Subjects, LLC; first result). Matches catalog piperLlcScorp. OK.
- 0593518780 -> "Paying for College, 2026" (Princeton Review; first result). Matches catalog payingForCollege2026. OK.
Existing catalog ASINs used, all present with matching titles: taxSavvy 1413332315, lasserSmallBiz2027 1394448961, piperContractorTaxes 1950967174 (also returned by the run), kidMoneyGenius 1476766819, bogleheads 1119847672, lasser2027 1394461577, taxesMadeSimple 1950967204, noloEstateBasics 1413333257, noloPlanEstate 1413329810, noloAvoidProbate 1413333400, noloLivingTrust 1413330576, noloExecutorGuide 1413331742. OK.
estatePicks() switch: PlanType = simple-will, moderate-will, complex-will, living-trust, living-trust-with-snt, full-estate-plan. The two SNT/full cases go to `default`, so every PlanType is covered. OK.

## Rule checks common to all rows
- Books only, all four tools are YMYL (tax, college, estate, charitable): OK.
- <ToolPicks> wrapper emits data-tool-picks=<slug>; tag soulcircle01-20 via amazonProductLink; rel "sponsored nofollow noopener noreferrer"; target _blank; one disclosure line; no price/rating/stock stored: OK (shared component unchanged apart from 3 added catalog lines).
- Additive only: git diff shows 0 removed lines. No data-tool root or result code touched. No new TS errors in the touched files (tsc errors are pre-existing, in src/data/guides.ts).
- Picks are in the result block, not above it, not a popup. dist bundle (served at :8765, HTTP 200) contains the new headings.

## Per-row verdicts

### M1 (SCorpTaxCalculator, s-corp-tax): PASS
Picks vary by `saves` (net saving > 0): Piper, Tax Savvy, Lasser vs Piper, contractor taxes, Tax Savvy, matching the chart tier map. Placed after the answer and note, before the "Estimate only" disclaimer. The tool shows no professional-referral line, so there is nothing to follow. Heading "Further reading on the S-corp election".

### M2 (CollegeSavings529Calculator, 529-savings-calculator): PASS
Three books as charted (Paying for College 2026, Kid Money Genius, Bogleheads), same at every tier as charted. Placed after the schedule toggle and before the disclaimer. No professional line to follow.

### M3 (EstatePlanningHubCalculator, estate-planning): FAIL
Tier mapping and ASINs are correct and the switch is exhaustive, but placement breaks the rule. STEP 3b says YMYL books go "under the result, after any 'talk to a professional' line the tool already shows", and the chart row says "after the estate-tax and attorney notes". In the code, `<ToolPicks>` (line ~109) is rendered BEFORE the S.note block that carries "attorney advice is recommended for anything above simple facts" and the 2026 exemption note. So the books appear above the tool's own attorney-advice line, and the attorney line becomes the last thing on the page instead of preceding the books.
Fix: move the <ToolPicks .../> line below the closing </div> of the final S.note block (still inside the result panel).

### M4 (CharitableDeductionCalculator, charitable-donation-tax-deduction-calculator): PASS
Two books (Lasser 2027, Taxes Made Simple) ordered by `r.itemizes` as charted. Placed after the bunching paragraph, before the disclaimer. Chart row header text says "Three current books" in the Answer column, but the Solution column and the code have two, and the chart's ranked list names two; this is a chart wording inconsistency, not a code fault. Only 2 book types are shown, which is acceptable for a books-only YMYL tool (the 3+ aim is "aim", and the chart lists exactly two).

## Findings
1. (blocking) M3: ToolPicks sits above the estate calculator's attorney-advice note, contrary to STEP 3b and chart row M3. Move it below that note.
2. (non-blocking, wording) M1-M4 Answer column says "Three current books" while M4 ships two; correct the chart text or ignore.

(Round 1 final line, superseded by round 2 below.) Round 1 result: FAIL

## Round 2 re-audit

- M3: ToolPicks now renders after the final S.note block carrying the attorney-advice and exemption text (and after the inheritance-tax note), still inside the result panel. Placement rule satisfied. PASS.
- M1, M2, M4: unchanged, still PASS.
- Regressions: diff is still 74 insertions, 0 deletions in the same 5 files; ToolPicks.tsx change still only the 3 catalog lines; no tsc errors in touched files; dist bundle at :8765 contains the estate heading.
- Chart wording: no "Three current books" mismatch remains.

## Final row verdicts (round 2)

- M1 /s-corp-tax/s-corp-reasonable-salary-calculator/ : PASS
- M2 /529-savings-calculator/ : PASS
- M3 /estate-planning/ : PASS
- M4 /charitable-donation-tax-deduction-calculator/ : PASS

VERDICT: PASS
