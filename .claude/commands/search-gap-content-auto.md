---
description: AUTONOMOUS user-question harvester. Takes what real visitors asked yesterday — zero-result site searches, the same list that appears in this site's 8am "Site search" digest email — and feeds them straight into the mindmap engine as a brief. Questions in, live pages out. NO human gates.
argument-hint: "[optional: --days N (lookback, default 1)]"
---

## Scheduled Search Gap recovery

For a verified empty intake, send the required collector no-op once and finish. An empty intake needs no Git commit, branch push, audit, build or deployment.

Apply the current site risk floor and release policy throughout this scheduled Search Gap run. Before dispatching the writer, retain the approved chart and manifest together. Before dispatching an independent content auditor, register the reviewer and seal the exact candidate and its evidence through the native AUDIT handoff. A saved independent PASS or last allowed editorial FAIL goes straight to the normal publication checks. Preserve professional reviews, exclusions and source requirements. A pending item or failed intake must appear as unfinished in the collector.

On partial finish, resume only the saved pending candidate IDs. Previously acknowledged decisions keep their evidence. Use the original job, actual independent review counts and latest saved stage.

On new scheduled invocations use the existing repository landing workflow from the outset: run `.claude/scripts/land-run.sh mark` before content commits, then `.claude/scripts/land-run.sh land` to submit the reviewed commits. Verify the merge and exact live output before finish. This replaces legacy direct-to-main instructions. An explicit deployment denial stays pending under its original permission boundary.


<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->


<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->

<!-- turn1-telemetry-opt-v1 -->
> **⚡ ZERO-TURN COLLECTOR NO-OP & `[skip-content]` RULE (2026-12-09):** Before reading the rest of this file, loading `_decision-evidence.md` / `_testing-labels.md` / `_workflow-efficiency.md`, or pinning a deploy base, run STEP 1 intake pull FIRST (`ROUTINE_INGEST_SECRET='<BEARER_TOKEN>'` inline with `start-and-list --cloud --fast-noop --out reports/search-gap/intake-current.json`, or `ROUTINE_INGEST_SECRET='<BEARER_TOKEN>' python3 .claude/tools/routine-fast-exit.py json-candidates --skill search-gap-content-auto --site "<BASE_URL>" --input <pull.json> --run-id "<RUN_ID>" --post-collector`). When `candidateCount == 0` / `"fastExit": true` (`"fastNoopReported": true` or `"collectorPosted": true`), the collector `no-op` (`https://layer3labs-web.onrender.com/api/routine-run`) is **already posted** — **STOP immediately in this turn** (NEVER grep `.claude/scripts/send-routine-email.py` or call `/api/routine-run` again). Tag any non-content commit with `[skip-content]`.
> **Standalone `list-gaps` rule (no pipes / `|| true`):** Run `list-gaps` / `start-and-list` as a direct standalone command — NEVER pipe to `tail`/`head`/`cat` and NEVER append `|| true`.
<!-- /turn1-telemetry-opt-v1 -->


> **‼️ PROSE RULE FOR THIS RUN (2026-09-07) — READ BEFORE ANY PHASE FILE.** Every page this run
> creates and every enrichment longer than ONE sentence (a section, an FAQ answer, body
> paragraphs, an answer block, a rewrite) is generated by the API writer —
> `python3 scripts/lib/content_gen.py write|section` per `.claude/commands/_content-generation.md`
> — and its `.meta.json` is committed beside the draft. You assemble the prompt, run the
> generator, verify, splice, audit. **You do not write the prose yourself, in any lane, in any
> phase, even when a phase file below reads "write" or "draft".** A run that commits page prose
> with no `.meta.json` for it has violated this rule. One-sentence edits (titles, descriptions,
> link sentences, corrections) are the only in-context text.

# /search-gap-content-auto — user questions → live content

<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`) inside the article body; (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-to-3-sentence *Publisher's Take* (`>=18w`, numbers optional) in Jonathan's calm, direct executive advisor voice** (10–22 words per sentence, one high-level business or buyer takeaway explaining why the owner cares, zero `"after month one / biggest trap / walk away"` clichés or stuffed pricing recaps) generated via `mindmap-tracks.py generate-reviewer-note --route "<route>" --title "<title>" --register --also-bare-alias` (or `register-reviewer-note`) under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


<!-- mindmap-caller-thin-dispatch-v1 -->
**Thin dispatcher & role-scoped Mindmap workers (canonical runbook in `.claude/commands/_workflow-efficiency.md` — read ONLY after Turn-1 fast-exit returns `"fastExit": false"`):** `MAIN` is strictly a stage coordinator and inline mechanical `PUBLISH` runner:
1. **Startup & Turn-1 Fast-Exit:** Run standalone `workflow-start.sh --cloud` (or `--auto-worktree` locally; `cd <worktree>` + `WORKFLOW_SOURCE_ROOT="<worktree>"` if created), then run STEP 1 harvest + `ROUTINE_INGEST_SECRET='<BEARER>' python3 .claude/tools/routine-fast-exit.py ... --run-id <RUN_ID> --post-collector` (or `start-and-list --cloud --fast-noop`) **BEFORE** reading phase/contract docs or running `mark`. Exit 0 immediately when `"fastExit": true` (`0` actionable candidates & no open intake); never skip Mindmap `BUILD` + `CHART-REVIEW` dedup when `>= 1` candidate survives, and never cap candidates. Tag any ledger/cache-only commit (0 site/content files changed) with `[skip-content]`.
2. **Stage Workers (`model: "sonnet"`, `run_in_background: false`):** Never run `workflow-preflight.py prepare` or load phase bundles/drafts/HTML in `MAIN`, and never make mid-run `WIP:` commits. Spawn `layer3-mindmap-*` (when `.claude/workflow-policy.local.json` exists) or `mindmap-{build,chart-review,write,audit}` (`content_gen.py` keeps its writer model). When `Agent` launches asynchronously, end your turn immediately in `<= 15` words with **0** tool calls (zero `ListAgents`/`Monitor`/`sleep` polling); if a platform Stop hook mentions uncommitted/unpushed changes while a stage `Agent` is still running asynchronously, **NEVER** commit or push mid-run WIP/`reports/` files (reply `"Holding single audited commit until publish."` with **0** tool calls).
3. **1-Pass `CHART-REVIEW`, Sub-Batches & Inline `PUBLISH`:** On unattended `*-auto` runs: if Round-1 `CHART-REVIEW` returns `PASS`, run `validate-chart` directly (**NEVER** call `rebind-mechanical` on an already-bound `PASS`); if `FAIL` without `liabilityBlock` or `duplicate-collision` (prune subset duplicates via `prune-failed-routes`), run `mindmap-gates.py rebind-mechanical --manifest <M> --review <R> --carry-round1-guardrails --out <CHART>` + `validate-chart` (never loop `BUILD` R2 unless 0 actionable routes remain). Run `mindmap-gates.py plan-batches` + `workflow-handoff.py auto-seal --phase write` before `WRITE` (fresh `WRITE`/`AUDIT` worker per disjoint sub-batch; `SendMessage` `--reuse` ONLY for R2 rework of the same sub-batch). At `roundsRemaining: 0` (`publish-at-audit-limit`), never re-edit — seal `publish` directly (quarantine single hard-blocked routes via `prune-failed-routes` while shipping passing siblings). Run mechanical `PUBLISH` inline in `MAIN` (`land-run.sh land` or `deploy-run-to-main.sh push` -> `verify-live-urls.py` -> `deployment-evidence.py` -> `rendered-audit.py record-pairs`), and push any post-publish ledger commit via `land-run.sh land` / `deploy-run-to-main.sh push` so the `claude/*` branch stays mirrored.
<!-- /mindmap-caller-thin-dispatch-v1 -->


<!-- search-gap-durable-v3 -->
**Permanent search-only reliability (2026-11-13; 1-turn fast-exit 2026-11-28):** Run STEP 1 `start-and-list --cloud --fast-noop --out reports/search-gap/intake-current.json` (or locally omit `--cloud`) FIRST as Turn 1's single command (`start-and-list` runs `workflow-start.sh`, claims/lists gaps using `workflowRunId` as `--owner`, and installs `session_end.py` runtime hooks automatically when non-empty/resumed; standalone `workflow-start.sh` + `list-gaps --owner <workflowRunId> --fast-noop` remains supported); when `candidateCount == 0` and `resumed == false` (`fastNoopReported: true`), **STOP IMMEDIATELY with zero file reads or further tool calls**. Only when `candidateCount >= 1` or `resumed == true`, read `scripts/search_gap/CONTRACT.md` (`scripts/search_gap/RECOVERY.md` is read ONLY when `resumed == true` or `finish` fails) before STEP 2. It supersedes this caller's older rolling-window, skip-on-error, HTTP-only verification, discard-after-audit and leave-pending-for-next-schedule wording. Use `--owner <workflowRunId>` returned by `start-and-list`; it delegates to `job_worker.py`. Resume the exact server-stored job, restore its private checkpoint/Storage artifacts (`search-gap-evidence`) and original canonical identities/findings/counters; checkpoint actual stage results after every stage via `--metadata-json '{...}'` (never `/tmp/claude-0`; `checkpoint` automatically backs up internal `reports/` evidence to private Storage — NEVER commit raw visitor search text, intakes, or unpublished drafts to Git refs) and renew the lease before publication. Different active owners must not duplicate work. Every candidate still goes through native mindmap and independent reviews. **STANDING OWNER RULE — finish or close out in this same run:** Never end an invocation leaving an `active` job open in `search_gap_jobs` for a future schedule. Only validated `finish` permits operational success; if `finish` cannot complete for any reason, revert any held or unreviewed sibling edits in the working tree so reviewed pages can release cleanly, and run `python3 scripts/search_gap/job_worker.py end-run --site <site> --owner <workflowRunId> --intake reports/search-gap/intake-current.json --deploy [--completion <completion.json>] [--written reports/search-gap/auto-close-written.json] --reason "<specific blocker>"` BEFORE calling `/api/routine-run`, calling `send-routine-email.py`, or ending the session (`PreToolUse` and `Stop` hooks block collector reporting and exit while an `auto_close` job lease remains open). Lawfare's isolated public-data/signature preview and genuine Next font-input pin are search-only helpers; preserve independent full-render review and unchanged native exact comparison. Never edit mindmap-pass, shared phase/render helpers, other routines, schedules or site-local restrictions to implement this. No new human gate.
<!-- /search-gap-durable-v3 -->

<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


> **‼️ AUTONOMOUS.** No human checkpoint. Never print "Approve?". Auto-publishes to the live site. Nothing to write → exit 0 silently.

**The whole idea:** real people told us what they want. Turn that into pages. This is a thin wrapper around the mindmap engine — mindmap does the writing, auditing, and publishing. Do not build classification logic here.

## Project facts
- BASE_URL `https://www.themodernwallet.com` · repo `jht243/modernwallet` (Render autodeploys `main`) · search site key `themodernwallet.com`
- Content store: Astro content collections (Markdown files with frontmatter under `src/content/`) — Phase 0 of mindmap-pass discovers the exact page shape; template new pages into it exactly as this repo's `seo-gsc-pass/phase-3-new-content.md` does.
- Build gate: `npm run build (Node 20)`
- Deploy through the repository landing workflow described above.
- Search data comes from the shared fleet API (`growth-sites-api`) → Supabase `search_queries` rows with `site = themodernwallet.com`; the same rows feed the 8am "Site search" digest email for this site.

## STEP 1 — Get the questions
```
SEARCH_SITE=themodernwallet.com node scripts/search_gap_worker.mjs start-and-list --cloud --fast-noop --out reports/search-gap/intake-current.json
```
Returns `candidates: [{ term, kind, count, paths }]` — `kind:'search'` are zero-result nav searches (this site has no chat widget, so `kind:'chat'` will not appear). `paths` = the page they were on when they searched.

`candidateCount: 0` and `resumed: false` after a successful durable intake → `--fast-noop` automatically submits the collector no-op report (`fastNoopReported: true`) and cleans up the empty intake file; **exit 0 immediately with zero further reads or tool calls** (if `fastNoopReported` is false/absent, submit the collector no-op once and exit 0). Whenever `candidateCount >= 1` or `resumed: true`, proceed to STEP 2 (never skip Mindmap duplicate checking in Python when candidates exist).

Requires `SUPABASE_URL` + `SUPABASE_SERVICE_ROLE_KEY`; missing → nonzero operational failure, never empty.

## STEP 2 — Resume the saved job or dispatch a fresh intake

Read nextAction, resumed, recoverySummary and checkpointFile before the candidate list. If recoverySummary.completionFile exists, restore the checkpoint and reuse that exact already-reviewed completion, its chartReview and original rendered evidence. Perform only its unfinished mechanical preview/deployment/finish work. Do not dispatch BUILD, repeat a decision review, rewrite content or allocate another content audit for that retained completion.

For a fresh packet without a retained final completion, send the complete candidate list into native mindmap. The following no-filtering rules apply to that fresh intake.
**Do not filter. Do not classify. Do not judge. Do not skip.** The candidate list from STEP 1 goes into the brief whole, exactly as returned. Both streams. Junk, gibberish, probing, off-mission, things you are certain we already cover — all of it. Mindmap decides what becomes a page, what becomes an enrichment of the page in `paths`, and what gets dropped. That is its job and it is better at it than you are.

This routine has failed twice by pre-judging — once aliasing "already covered" terms, once ignoring "off-mission" ones — and both times real demand died before mindmap ever saw it while the run reported success. So there is no bucket, no filter, and no exception:

- **No aliasing.** `data/search-aliases.json` (if this repo has one) is not part of this routine. Do not open it.
- **No "already covered, no action."** A page existing while a real person still had to ask means that page failed them.
- **No off-mission or junk call.** Not yours to make.
- **No ignore list.** `data/search-gap-ignore.json` is no longer read or written by this routine. Do not add to it.

New observations remain distinct demand. Unfinished observations retain their existing canonical job and genuine decisions, findings and counters. Never repeat completed stages for the same immutable intake, and never drop new events because older observations were resolved.

## Not this routine's job — repo checklists
Do not add synthetic "we should also have X" rows to the brief (missing hub pages, series completeness, keyword wishlists). Those belong to the keyword/trend routines. On layer3 a checklist block once put 9 synthetic rows ahead of 20 real questions and consumed the run. The brief is what visitors searched for. Nothing else goes in it.

## STEP 3 — Feed them to mindmap (the full pass, unattended)
Write the complete intake questions **and searches** into one brief and run **`/mindmap-pass` in full** — every phase, in order, the same way the X-trends routine does. **Read each phase file; do not paraphrase.**

Brief = the raw terms, verbatim, one per line, each tagged with its `kind` and the `paths` page it came from. Demand rule: a real person asked, so low search volume never vetoes a term on its own; SEMRUSH/DataForSEO (optional) sharpens the angle only. Everything else is mindmap's normal process — including its coverage lookup (duplicate protection) and its lever ladder (create / add to an existing page / drop as already covered).

> Unattended run: save the chart to `reports/mindmap-pass/<YYYY-MM-DD>-search-gap.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.

Phases that matter most: `phase-build-brief.md` (coverage lookup + lever ladder) → `phase-3-new-content.md` (API writer, see the prose rule) → `phase-4-audit.md` (release the exact independently reviewed candidate at first PASS or its final allowed audit (LIGHT 1, STANDARD 2, HIGH 2 or 3 only under the medical/legal rule; Bot Scout always 2), retain all findings and counters, and complete native build, deployment, link and exact live checks) → **`phase-5-body.md` (the "add to an existing page" rows — this is where a question already half-answered by a page gets its missing section)** → `phase-6-internal-linking.md` → `phase-7-sitemap-indexnow.md` → `phase-9-commit-deliver.md` (commit → deploy → 200-verify → IndexNow).

**No cap. Work the entire brief.** Every candidate gets addressed in this run — there is no per-run page limit, no "roll to the next run", and no stopping early because the list is long. Mindmap's own dedup decides new-page-vs-existing; that is its job, not yours.

A run ends when the brief is empty, not when a counter is hit. If the brief is large, keep going.

**One rule mindmap does not know:** when `paths` shows the asker was already on a page that should have answered them, the fix is to **add the missing section to that page**, not publish a near-duplicate. Pass this to mindmap in the brief and let its dedup handle the rest.

## STEP 4 — Verify before you trust it
- The build gate above passes (this repo's `build` also runs `scripts/check-bundle-size.mjs` where present — a failure there is a real bug, not noise)
- **Confirm each new/edited page actually rendered** in the build output (or, for a server-rendered site, that its route answers 200 locally) before you push. A page that typechecks/builds but never appears is the classic silent failure.
- Every new page must appear in the sitemap AND in `search-index.json` on the next build (the index is baked from the same source at build time — if it is not there, the page is not reachable to the search box that asked for it).
- Any page that cannot reach 200 after 2 fixes → revert it, never leave a 404 live

## STEP 4B — Mandatory end-of-run close-out (never leave an active job open)
- Every non-empty Search Gap run MUST close its job in the same invocation — either `complete` via `finish`, or `owner-closed` via `job_worker.py end-run --deploy` (when `auto_close` is enabled). Never report "queued for the next schedule" while leaving `search_gap_jobs.status = 'active'`.
- If a subset of candidates passed independent Phase 4 review while another candidate is held (medical/legal/client fact hold) or unfinished, revert ONLY the held/unreviewed candidate's working-tree source edits before deploying or running `end-run --deploy`, so reviewed pages ship immediately without unreviewed sibling diffs blocking deployment.
- Before calling `/api/routine-run` or `send-routine-email.py` on any unfinished run, execute:
  ```bash
  python3 scripts/search_gap/job_worker.py end-run --site themodernwallet.com --owner "$WORKFLOW_RUN_ID" \
    --intake reports/search-gap/intake-current.json --deploy \
    --reason "<specific blocker>"
  ```
  (adding `--completion <completion.json>` if a reviewed completion exists, and `--written reports/search-gap/auto-close-written.json` if supplying explicit `requiredText` phrases).

- **Zero-burn full-run close-out rules:**
  1. **1-Pass `chart-decision-review.json` (`init-decision-review`, NEVER wake `CHART-REVIEW` post-publish):** Have `CHART-REVIEW` generate `<RUN_DIR>/chart-decision-review.json` in 1 call via `python3 scripts/search_gap/job_worker.py init-decision-review --intake reports/search-gap/intake-current.json --chart <CHART_PATH> --author <BUILD_ACTOR> --reviewer <REVIEW_ACTOR> --decisions-file <DECISIONS_JSON> --out <RUN_DIR>/chart-decision-review.json` (`verdict: "PASS"`, `pendingDecisions` with `status: "pending"` + target `paths` for every candidate entering `WRITE`/`AUDIT`, and `no-addition`/`dropped` for settled ones). `finish` natively validates `pending` → `published` transitions — **NEVER wake `CHART-REVIEW` via `SendMessage` after `PUBLISH`**. (Only if Round-1 `CHART-REVIEW` rejects an exclusion with `verdict: "FAIL"`, move that candidate to `pending` and re-sign via `SendMessage` **before `PUBLISH`** while the working tree is clean.)
  2. **Seal `WRITE` handoff BEFORE spawning `WRITE`, & sub-batch >3 substantive pages:** Run `mindmap-gates.py plan-batches` + `workflow-handoff.py auto-seal --phase write` **before** launching `Agent(WRITE)`. When `WRITE`/`AUDIT` runs in 2+ sub-batches (`>3` new+enrichment pages or `>8` routes), each sub-batch's `AUDIT` binds its own sub-batch's `--writer-preflight`, and `completion.rendered` MUST be passed to `finish` as a JSON array `[{approved, review, live}, ...]` (one entry per sub-batch, never merged into one review).
  3. **Use `--metadata-json` (never `/tmp/claude-0`) & foreground `timeout: 600000`:** Pass inline `--metadata-json '{...}'` (or `reports/search-gap/ckpt-meta.json`) to `job_worker.py checkpoint`, and always pass `timeout: 600000` on `finish`, `end-run`, `deploy-run-to-main.sh push` / `land-run.sh land`, and `rendered-audit.py` so they finish synchronously without auto-backgrounding at 120s.
  4. **Clean tracked review journals before ending:** After `record-pairs` / `finish` / `end-run`, if tracked `reports/content-review-journals/*.jsonl` were updated in the working tree, commit/push them cleanly before ending so no git-dirty Stop hook re-prompts at session end.

## STEP 5 — Email the owner (only if something shipped)
Write `/tmp/search-gap-<YYYY-MM-DD>.md` with the sections below **before** you send the email, and pass it via `--details-file`. `send-routine-email.py` renders the markdown as the email body — write it for a human reading their inbox, not for a log.

**Required sections, in order:**

0. **`## Duplicate check`** — one line, copied from the Phase 0 manifest's Duplicate check row: `passed — {N} new-page rows checked, {M} matched an existing page` (or `FAILED — …` with the rows). Every new page in the next section went through it.
1. **`## New pages`** — every net-new URL published this run. One per line, as a markdown link. Example:
   ```
   - [<page title>](https://www.themodernwallet.com/<path>) — from "<the search term>" (search, /<page they were on>)
   ```
2. **`## Enrichments`** — every existing page you added a section to. Same shape, and name the section added.
3. **`## Dropped`** — every candidate mindmap discarded, with the one-line reason (duplicate of existing page, gibberish, prompt injection, out of scope, audit hard-failed twice, etc.). If the candidate list was 40 and you published 12 + enriched 6, the dropped section explains the other 22 — otherwise the report reads as if they vanished.
4. **`## Live verification`** — HTTP status for every new/enriched URL. Any non-200 is a run failure, not a footnote.

Do not summarize. Do not omit URLs "for brevity". Every URL that changed appears as a clickable link in this email — that is the whole point of the report.

```bash
REPO="$(git remote get-url origin | sed -E 's#(git@github.com:|https://[^/]*/)##; s#\.git$##')"
SHA="$(git rev-parse HEAD)"
NEW_COUNT=$(...)  # count of ## New pages entries
ENR_COUNT=$(...)  # count of ## Enrichments entries
.claude/scripts/send-routine-email.py --status success --skill search-gap-content-auto \
  --site themodernwallet.com --repo "$REPO" --branch main --commit-sha "$SHA" \
  --summary "${NEW_COUNT} new pages, ${ENR_COUNT} enrichments from user questions." \
  --details-file /tmp/search-gap-<YYYY-MM-DD>.md
```

Silent on empty runs (nothing published + nothing enriched → no email).

## Known limitation (context only — not a task for this routine)
The site search matcher ANDs every token, so multi-token phrases (`best mini pc budget`, `increase citations in llms`) return 0 even when a good page exists. That is a search-quality bug in the nav-search matcher, not this routine's. It is **not** your problem here and it is **not** a reason to skip a candidate — it just means some zero-result searches point at pages we already have. Send them to mindmap like everything else; mindmap will enrich the existing page rather than duplicate it.
