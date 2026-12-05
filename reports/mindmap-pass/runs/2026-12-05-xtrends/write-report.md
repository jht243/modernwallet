# WRITE report: xtrends 2026-12-05 (job xtrends-2026-12-05-modernwallet)

Actor mindmap-write-xtrends, runId 4d14f72b810940f38af89cd3b05e0c62, context xtrends-write-20261205-a epoch 1. No commit, no push.

## Writer model
Primary claude-opus-5-5 unavailable (both Anthropic keys: credit balance too low). Fallback gemini-3.8-flash wrote the page (FALLBACK USED, recorded in drafts/fha-loan-limits-2027.json.meta.json). OpenAI not needed. Cost about $0.12.

## Guardrail handling
- F1: no saved primary source states the annual-MIP assessment balance (HUD Handbook 4000.1 PDF re-read, ML 2023-05 table gives rates only). Monthly MIP dollar column dropped. New model evidence/fha-loan-limits-2027/model_v2.py -> model-output-v2.json (original model.py and model-output.json left untouched so manifest hashes stay valid). Table columns: scenario, limit, price, down, base loan, upfront MIP, annual MIP rate (bps). evidence.json execution points at model_v2.
- F2: stale figures corrected beside the inbound links: fha-calculator FAQ (now "for 2027", links guide) and commonMistakes line; fha-vs-conventional comparison row and Loan Limits section (2025 FHA/conforming figures replaced by 2027, link added). Third link is one sentence added to the conforming guide (updated date preserved). The fha-calculator and comparison records have no per-page updated field, so no date to bump.
- F3-F6: carried to the writer prompt as overrides; draft states ML 2023-05 schedule date, no county values, 3 scenarios with B two ways plus assumptions, conventional only "check", baseline 855,400.

## Known items for AUDIT
- precheck-drafts returned FAIL kind missed-matching-calculator for /auto-loan/extra-payment-calculator (auto-matcher false positive; the real matched calculator /mortgage/fha-calculator/ is linked in the top-half table section). Not linked on purpose (irrelevant).
- Gemini guard notes: untraceable numbers "0.55" (55 bps restated as 0.55 percent, derivable) and an earlier "3000" removed by claim check. Phrases worth a look: "elevated construction and development expenses" (AK/HI sentence), "announced ... each November or December" (FAQ), intro paragraph 2 opens "At The Modern Wallet, our guides break down lending formulas".
- cases.json: no relevant client or app record; none used.
- Remaining stale items outside F2 scope: comparison page title/meta say 2025, its FAQ "2025 conforming loan limit".
- Page body about 2,630 words (floor 1,800). No em-dashes in page content (7 in template chrome only).
- Publisher's Take auto-registered in src/data/reviewer-notes.ts by the generator.

## Files
Edited: src/data/guides.ts (new entry + inbound sentence), src/data/spokes-mortgage.ts, src/data/comparisons.ts, src/data/reviewer-notes.ts. Evidence/prompts/drafts under the run dir. Untracked reports/content-review-evidence/* were created by tooling.
