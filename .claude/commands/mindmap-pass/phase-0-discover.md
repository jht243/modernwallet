
<!-- fleet-author-defaults-v1 -->
**Author defaults — owner instruction, 2026-10-29:** Apply `_content-standard.md`, “Existing site author by default; missing person never holds publication,” ahead of older generic named-reviewer rules. Reuse this site's established default/category author automatically. If no person exists, use the existing publisher/editorial identity or omit an optional personal byline; a person can be added later. Do not ask for an author/professional assignment, block preparation or publication, or fabricate credentials/review dates. The independent Phase 4 reviewer is an automatic agent; internal `author`/`reviewer` actor IDs remain distinct and are separate from the public byline. Keep source, safety/exclusion, rendered-page and live-verification checks.
<!-- /fleet-author-defaults-v1 -->

<!-- mindmap-unattended-publication-v1 -->
**Unattended Mindmap authorization and recovery:** Apply `_mindmap-execution.md`, “Authorized unattended Mindmap: continue through publication,” before the default Phase 0/stop rules below. Explicitly authorized end-to-end routines record their existing authorization, save the complete independently reviewed chart and continue through publication without asking. Use the single shared per-page audit budget. Once all allowed audits are exhausted, automatically publish the exact final audited snapshot with non-liability FAIL findings preserved (never editing an exhausted route post-audit or asking how held pages should go out), isolating ONLY a narrow direct legal/physical-harm `liabilityBlock` (e.g. incorrect medical dosing; never general medical pricing, clinic locations, attribution phrasing, `scopeAndExclusions`, or SEO/style findings), explicit `professionalReviewRequired: true`, explicit client holds, or mechanical deployment failures. Manual runs retain their Phase 0 approval gate. A generated `ready-for-approval` chart is accepted after structural validation plus the separately recorded authorization; never rewrite it merely to change status.
<!-- /mindmap-unattended-publication-v1 -->

<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->

# Phase 0 — Discover project facts + load chart

<!-- mindmap-visible-checks-v1 -->
**Approval chart: completed preparation only.** Follow `_workflow-checkpoints.md`, “Approval chart — completed preparation only.” Finish applicable instruction reading, primary-source research, duplicate review, testing/evidence decisions, and takeaway briefs BEFORE showing the chart. Show one **Preparation check** row: `✅ Passed` linking readiness evidence (or `❌ Failed` with specific failures blocking approval). Keep Phases 1–9 as future execution; never show pending cells. Unattended `*-auto` callers — AND manual `/mindmap-pass` runs on AI `modelLaunch` briefs (`docs/model-launch-page-family.md`, where the launch page family is deterministic) OR briefs backed by a concrete vendor announcement/blog/release URL or named product/feature/agent launch — build and independently review `preparationMode: "full"` (`## New-page briefs` + link inspections) upfront before Phase 0 (running Round-2 `CHART-REVIEW` when Round 1 flags math, duplicate, source, or scope defects) so human approval goes straight to `WRITE` with zero post-Phase-0 double-review. General open-ended manual `/mindmap-pass` runs without a concrete release URL or named product launch use `preparationMode: "fast-scope"` (`## Scope briefs` inline in saved and displayed charts) before the Phase 0 human gate, then expand `preparationMode: "full"` for approved rows right after approval before Phase 3 writing. Approval remains the sole human gate.
<!-- /mindmap-visible-checks-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


Before presenting the manifest, read available `reports/content-evidence.jsonl` outcomes under `_decision-evidence.md`, even when reusing an existing chart. Use them to explain proposed priorities within the requested scope; do not silently expand or replace an approved chart.

<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->

Auto-discover every project fact by inspecting the repo. Hardcode nothing; print what you find.

- **BASE_URL** — from sitemap `<loc>`, the canonical logic, or JsonLd builders.
- **Framework + deploy mode** — e.g. Next.js static export vs server. Static export = **no server-side 301s**; consolidation must use canonical, never `redirects()`.
- **Canonical mechanism** — where `<link rel="canonical">` is emitted (often a shared Layout/Head). Note whether it's auto self-referential and whether a prop overrides it. Note any auto title-branding or description truncation.
- **IndexNow key** — find `public/<32-hex>.txt` (filename = key, content = same key). If absent, note IndexNow will be skipped + flagged.
- **Sitemaps** — list `public/sitemap*.xml`. Infer the route→file routing from existing `<loc>` entries. Note the `<url><loc>…</loc><lastmod>…</lastmod></url>` format.
- **Page template + schema builders** — the strongest existing pillar page and the reusable SEO components / JsonLd builders it uses. New pages mirror these.
- **Depth checker** — does `package.json` expose a `check-depth` script (i.e. `scripts/check_depth.mjs`, installed by `/new-site`)? Record yes/no. Phase 4's depth gate runs it when present and falls back to source-level word counting when absent. Do NOT create it here if it's missing — that is `/new-site`'s job at build time.
- **CONTENT STANDARD** — read 2–3 of the highest-quality existing pages and extract voice, depth, claims discipline, structure, and CTA style. This derived profile is the quality bar Phases 3 and 5 must match. Print a short summary.
- **Business / brand name** — the site's own brand name (from the `<title>` branding suffix, logo alt text, footer, `package.json`, schema.org `Organization`/`publisher`, or the About page). This is the `{BUSINESS_NAME}` value: Phase 3 substitutes it into the content-writing prompt wherever `{BUSINESS_NAME}` appears, so internal-link guidance names the right brand. If genuinely undiscoverable, fall back to the bare domain.
- **Push target** — default to the repo's default branch unless conventions say otherwise.

## Load the chart

By the time Phase 0 runs, the chart already exists — Step 1 in the orchestrator (`phase-build-brief.md`) built it from the user's input brief (SEMRUSH-validated), OR the user passed an existing chart path. Phase 0 only needs to LOAD the right file. Selection rules, in order:

1. **Argument path wins.** If the user passed a chart path as an argument, use that file exactly.
2. **Today's chart.** Else use `reports/mindmap-pass/<TODAY>.md` (`<TODAY>` = `date +%Y-%m-%d`) — this is the file Step 1 just wrote.
3. **Newest by filename date.** Else, list all `reports/mindmap-pass/*.md`, parse the `YYYY-MM-DD` from each filename, and pick the latest date **in the filename** (NOT by mtime — re-saving an old chart bumps mtime misleadingly).
4. **Ambiguity → STOP and ask.** Tie on filename date, or a filename that doesn't parse as `YYYY-MM-DD.md` → STOP and list candidates. Do not guess.
5. **Nothing to load → STOP.** If no chart exists, Step 1 should have built it. If it didn't (no input brief was provided), STOP: "No chart to load. Paste the text / attach the image / drop the news article or link describing what you want added, then re-run — or pass `/mindmap-pass <path/to/chart.md>`."

After selecting:
- Print the selected chart path AND the date in its filename, so the user can verify.
- **Staleness check:** parse `mindmap_pass_date:` from the chart's frontmatter. If it is more than **7 days old** vs today, STOP and warn: "Chart is N days old — the brief and its SEMRUSH validation may have moved on. Run anyway, or rebuild from a fresh brief?" Wait for confirmation. (Old SEMRUSH/news data ⇒ stale recommendations.)
- Require frontmatter `status: ready-for-approval` (or legacy `status: ready-for-execution`) validated by `mindmap-gates.py validate-chart`. If missing, STOP — chart isn't ready.
- Parse each row → `problem`, `solution`, `bucket`, `target`. Classify `bucket` by intent (consolidation / metadata / new-content / body / internal-links), not literal string. Ambiguous rows → "Ambiguous / skipped."
- **Parse the `## Emerging search patterns (clusters)` block** (Lens 2 output). For each cluster capture: theme, member queries, lever (bucket), and target. If the block says `No emerging clusters detected this run.`, record zero clusters. Cross-check: every actionable cluster MUST have a matching row in the main action table (same bucket + target). If a cluster has no matching table row — or a cluster claims `create new content`/`update existing body text`/`update existing metadata` but no corresponding row exists in that bucket — treat it as a chart defect and STOP (the chart is internally inconsistent; the cluster would be silently dropped from execution).

## Pre-execution manifest gate (HARD HUMAN GATE)

After parsing the chart, verify coverage results and the independent duplicate-review report for every applicable content target, including the recorded existing-page intent decision and checked commits. A `lookup:` entry alone never passes the Duplicate check. Complete every applicable preparation check and link its independent review evidence before presenting the approval chart. Then **STOP and print the manifest table, then wait for the user's explicit approval before starting Phase 1.** Never auto-proceed past this gate.

The manifest mirrors the format of the Phase 8 end-of-run summary so the user sees the same shape going in and coming out. One table, three columns: **Phase / Rows / Plan**. No redundant bucket column — each phase maps to exactly one bucket.

### Manifest format

| Phase                  | Rows | Plan |
|------------------------|------|------|
| 1 — Cannibalization detection (advisory) | {N}  | Per-row plan: "FLAG /page-a vs /page-b (same cluster) — recommend manual-consolidate / differentiate; **no edits, detection only**" |
| 2 — Metadata           | {N}  | Per-row plan: "Rewrite metaTitle+desc on: {target 1}, {target 2}, ..." (or "skipped — no rows") |
| 3 — New content        | {N}  | Per-row plan: "Create /route-a [article, page type + its depth floor — e.g. `comparison, ≥1,500 words`] — **answers "{reader_question}" in {answer_placement}**; create /route-b [calculator — user inputs X → outputs Y, BUILT in Phase 3c] — answers "{reader_question}"; ..." — name format for each row, the floor from the `phase-3-new-content.md` table, AND the chart's `reader_question` + `answer_placement` (cols 10–12) so the user approves the *question each page answers*, not just its topic |
| 4 — Audit              | —    | "Adversarial review of {N} new pages from Phase 3" |
| 5 — Body text          | {N}  | Per-row plan: "{target}: {section description} — answers "{reader_question}" at {answer_placement}; ..." |
| 6 — Internal linking   | {N} + inbound | Per-row plan: "Add inbound to {target 1}, {target 2}; reinforce {N} Phase-3 pages with ≥3 inbound each" |
| 7 — Sitemap + IndexNow | —    | "Add {N} routes; refresh lastmod on {N}; remove {N} consolidation losers; submit to IndexNow" |
| 8 — Summary            | —    | "Print run summary, then auto-continue to Phase 9 (no approval stop)" |
| 9 — Commit + deliver   | —    | "Single commit; push to {branch}; verify every affected live route and canonical; report failures; submit only verified live URLs to IndexNow after deployment; report SHA. Local-only scope excludes these publication actions and leaves deployment fields empty" |

### Emerging search patterns detected this run (print directly above the phase table)

This block makes the Lens 2 findings visible so the user reviews the *new search demand* — not just per-page tweaks — before approving. Source it from the chart's `## Emerging search patterns (clusters)` block:

| Cluster (theme) | Member queries | Why emerging | Lever | Target | Format |
|---|---|---|---|---|---|
| {theme} | {q1; q2; q3} | {coverage gap / intent mismatch / rising} | {create new content / update existing body text / update existing metadata / flag→Phase 1} | {route or file} | {article / calculator / quiz/assessment / template / etc. — or n/a if lever isn't create-new-content} |

- If zero clusters were detected, print exactly: **"⚠️ No emerging search patterns detected this run."** — and call it out explicitly, because emerging-pattern detection is a core tenet. A run with zero clusters AND only literal-intent rows is a signal the brief was too narrow or Lens 2's SEMRUSH expansion underperformed; tell the user so they can decide whether to re-run with a richer brief.
- Each cluster's lever here must reconcile with the phase counts below (a `create new content` cluster is counted in Phase 3's rows, a `update existing body text` cluster in Phase 5, etc.).

### Rules
- **Rows column**: integer count of chart rows in that bucket, or `—` if the phase has no chart rows (audit, sitemap, summary, commit).
- **Reader question is part of the approval.** Every Phase-3 and Phase-5 row in the Plan column carries the chart's `reader_question` **with its evidence tag** (`[PAA n/m <pattern>; ac n/m]`) and `answer_placement` (cols 10–12). A create/body row whose chart entry lacks them, or whose col 10 has no evidence tag, is an **Ambiguous / skipped** row (HARD STOP below) — the pass does not write a page whose question was never decided from evidence.
- **Print the question-evidence flags above the phase table**, as their own short list, so the user sees them before approving: every row tagged `[verb-only — no PAA, no completions]` (the question is a guess, not a measurement) and every row tagged with half or more off-topic PAA (`[PAA 3/6 off-topic: lawyer salary]` — Google is not confident the phrase means what we think). Zero flags → print `Question evidence: every content row's question is PAA- or completion-backed.`
- **Plan column**: must list the **actual targets and actions per row** — never just row numbers. Sourced from each chart row's `solution` / `target` columns, restated in one short clause per row, joined with semicolons. If a phase has zero rows, write `skipped — no rows` instead of leaving the cell blank.
- **Omit rows whose count is 0** unless it's one of the always-present phases (4, 7, 8, 9). For 0-row buckets, write `skipped — no rows` in the Plan column instead of dropping the row.
- **Ambiguous / skipped rows**: if any chart rows could not be classified, append a final row to the table:

  | — | Ambiguous / skipped | {N} | "**HARD STOP** — list each ambiguous row + why it could not be classified. User must reclassify or remove before approving." |

  If `N > 0` here, the gate cannot be approved until the user resolves them.

### After printing the table

Prompt the user with **exactly this question** (or its functional equivalent):
> "Manifest above ({N} actionable rows across {M} phases, including {C} emerging search-pattern clusters). Approve to start Phase 1, or pause to revise the chart?"

Acceptable approvals: "approve", "go", "start", "yes", or any clear affirmative.

If the user declines or wants to revise: STOP cleanly. Do not start Phase 1. Wait for them to either edit the chart and re-run, or give new direction.

Only after explicit approval, begin Phase 1.

**Unified testing contract:** read `.claude/commands/_testing-labels.md`. Preserve this site's exclusions; distinguish eligibility from reviewed evidence; use the same decision for writer format, title, byline, methods, picks and testing-related schema. Missing or stale evidence cannot turn the TESTED format on.

<!-- mindmap-execution-v1 -->
Load `_mindmap-execution.md` and validate/render this exact chart from its independently reviewed manifest before presenting it. Preserve every full brief and the single evidenced preparation row; revalidate imported charts rather than accepting missing detail. The existing Phase 0 approval remains the sole human gate.
<!-- /mindmap-execution-v1 -->
