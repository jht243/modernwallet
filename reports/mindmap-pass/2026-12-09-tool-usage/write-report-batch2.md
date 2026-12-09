# WRITE report, batch 2 (A2, A3, A4, L1, L2), run 2eb2bffc746747459480ec0fa4a12728

Snapshot: reports/mindmap-pass/2026-12-09-tool-usage/audit/batch2/preview-snapshot-v2.json (sha256 3dc7ccc1606743970e29a3b231c0142d196599f229e88692a07eeff7dde36593), capture manifest audit/batch2/capture-manifest-v2.json. Routes: /net-worth/, /florida-amendment-3-calculator/, /self-employment-tax/, /guides/property-tax-appeal/, /guides/home-office-deduction/.
Not capturable: /elder-care/long-term-care-cost-calculator/ and /probate/timeline-calculator/ (capture-local blocks them: "Page blocks indexing: robots"; the elder-care and probate pillars are in src/data/noindex.ts NOINDEX_PILLARS, pre-existing site policy). Verified instead in dist HTML and a 390 px browser run: the skip link is in the first screen, jumps to #calculator-tool, no console errors. audit/batch2/preview-snapshot.json is not written (aborted first attempt; capture-manifest.json there is stale).

## Per-route 5-signal decision (all explicit N/A, no body prose generated, content_gen.py not used)
- A2 /net-worth/: UI note in the tool result (one definition paragraph, hand-written UI text, no new numbers), no math change. 5-signal N/A: UI edit to an existing calculator, page prose untouched. updated 2026-12-09.
- A3 /elder-care/long-term-care-cost-calculator/ and A4 /probate/timeline-calculator/: template edit adding a "Skip to the calculator" link (.skip-tool) and id calculator-tool, condition hasSkipToCalculator = calc.id+slug match for exactly these two. 5-signal N/A: navigation link, no prose. updated bumped in spokes-elder-care.ts and spokes-probate.ts. Checked in the build output: only these two dist pages contain the link or the id.
- L1: cross-links.ts florida-amendment-3-calculator (+ label "What will the Save Our Homes cap do to your assessed value?"); /guides/property-tax-appeal/ one sentence appended to the first section (link-only, updated date preserved 2026-11-29).
- L2: cross-links.ts self-employment-tax (+ "Price your home office deduction"); /guides/home-office-deduction tools list entry (link-only, updated preserved 2026-09-05). CR-9 confirmed: the 1099-tax-calculator spoke has calculator "self-employment-tax", so it uses the same key; dist/self-employment-tax/1099-tax-calculator/ contains the link.
- Content generation fallback: not used in batch 2 (no generated prose). Batch 1 prose used gemini-3.8-flash because both Anthropic keys are out of credit.

## Files changed
src/components/NetWorthCalculator.tsx, src/pages/[category]/[slug].astro, src/data/calculators.ts (net-worth updated date only), src/data/spokes-elder-care.ts, src/data/spokes-probate.ts, src/data/cross-links.ts, src/data/guides.ts, src/data/guides-self-employed.ts.
