---
description: AUTONOMOUS variant of /question-gap-pass. NO human gates. For the top GSC-traffic pages, generates follow-up questions → scores coverage → dedups vs the site → enriches pages in place with high-value missing sections. Auto-approves the former Phase 3 Gap Chart gate by deterministic rules. Sends an email via Resend on completion. Designed for scheduled cloud runs.
argument-hint: "[optional N = how many top pages to analyze; default 20]"
---

<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->


<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->

<!-- turn1-telemetry-opt-v1 -->
> **⚡ TURN-1 GSC PAGE SELECT, CACHE CHECK & PHASE-3 FAST-EXIT RULE (2026-12-06):** Immediately after `workflow-start.sh`, **DO NOT run `pip install`**, **DO NOT read `_workflow-checkpoints.md`, `_workflow-efficiency.md`, `phase-0..1`, or `phase-4..6`**, and **DO NOT run `deploy-run-to-main.sh mark`** yet. Run Phase 0 + Phase 1 (GSC check, 90d top-page pull, `AIO-defended`/quarantine/30-day `cache.json` filter, and URL→source-file map) in **one** command (passing inline `GOOGLE_REPORTING_SA_JSON`, `ROUTINE_INGEST_SECRET` from `CENTRAL AUTOMATIC REPORTING`, and `--run-id <runId>`):
> ```bash
> GOOGLE_REPORTING_SA_JSON="$(echo '<SA_B64_FROM_PROMPT>' | base64 -d)" \
> ROUTINE_INGEST_SECRET='<BEARER_TOKEN_FROM_CENTRAL_AUTOMATIC_REPORTING>' \
> python3 .claude/tools/routine-fast-exit.py question-gap-check \
>   --site <BASE_URL> --top-pages <N_DEFAULT_20> --cache-days 30 --run-id <RUN_ID> \
>   --out reports/question-gap-pass/pages.json --post-collector
> ```
> - When `"fastExit": true` (`"collectorPosted": true`), `0` uncached/stale content pages remain — collector report is **already posted** and scratch files are cleaned. **STOP IMMEDIATELY in this turn** with 0 commits and 0 further tool calls!
> - When `"fastExit": false` (`reports/question-gap-pass/pages.json` written with all uncached/stale routes — **ZERO extra caps**), read **ONLY** `.claude/commands/question-gap-pass/phase-2-questions.md` and `phase-3-coverage.md` **in parallel** (**NEVER read `phase-4-enrich.md`, `phase-5-audit.md`, `phase-6-publish.md`, or run `mindmap-tracks.py evidence-pool` until Phase 3 approves `>= 1` `Add`/`Strengthen`/`Link` action!**).
> - If Phase 3 yields `0 Add + 0 Strengthen + 0 Link` actions (and `0` `MISSING:` Tier-0 launch rows), **DO NOT commit or push a `cache.json`-only change** — run `ROUTINE_INGEST_SECRET='<BEARER>' python3 .claude/tools/routine-fast-exit.py question-gap-noop --site <BASE_URL> --run-id <RUN_ID> --pages-json reports/question-gap-pass/pages.json --post-collector` and **STOP IMMEDIATELY** with 0 commits! Only run `deploy-run-to-main.sh mark` and read `phase-4-enrich.md` when `>= 1` page edit proceeds to Phase 4.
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

# /question-gap-pass-auto — fully autonomous follow-up-question coverage gaps (cron-safe)

<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`); (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-sentence *Publisher's Take* (`>=18w`, numbers optional)** registered via `mindmap-tracks.py register-reviewer-note` under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


<!-- mindmap-caller-thin-dispatch-v1 -->
**Thin dispatcher & role-scoped Mindmap workers:** `MAIN` acts strictly as an operational dispatcher (`_workflow-checkpoints.md` / `mindmap-role-bundle-v1`). `MAIN` runs standalone `workflow-start.sh --auto-worktree` locally (or `workflow-start.sh --cloud` in cloud; if `"autoCreatedWorktree": true`, `cd <worktree>` + `WORKFLOW_SOURCE_ROOT="<worktree>"` + `--source "<worktree>"` and NEVER touch dirty files in the primary checkout), `.claude/scripts/deploy-run-to-main.sh mark` (or `.claude/scripts/land-run.sh mark` when `.claude/scripts/land-run.sh` exists), and local harvest/intake steps **without** loading a `workflow-preflight.py` bundle into `MAIN`, **without** mid-run `WIP:` git commits between stages, and **always** with `run_in_background: false` (when `Agent` returns `"Async agent launched successfully... You will be notified automatically when it completes"`, end your turn immediately with a 1-line `<= 25`-word status and **0** tool calls — if a Stop hook warns about untracked/uncommitted files while the worker is running, reply in `<= 20` words with **0** tool calls; NEVER call `ListAgents`, `Monitor`, `ToolSearch`, or `Bash` `sleep`/`until`/`for` polling loops, as the runtime automatically wakes `MAIN` on `SubagentHandback` in `<1s` at zero token cost). For deterministic scraper/queue callers, run the pull FIRST and check `routine-fast-exit.py json-candidates --send-email` or `start-and-list --cloud --fast-noop` / `list-gaps --fast-noop` before reading phase docs; exit 0 immediately ONLY when raw actionable candidates == 0 and no open intake exists (NEVER skip Mindmap `BUILD` + `CHART-REVIEW` duplicate checking in Python when `>= 1` candidate exists, and NEVER artificially cap candidate or new-page output). Spawn foreground stage workers (`run_in_background: false`, `model: "sonnet"`) for `BUILD`, independent `CHART-REVIEW`, `WRITE`, and independent `AUDIT` (`layer3-mindmap-*` when `.claude/workflow-policy.local.json` is active, else `mindmap-build`, `mindmap-chart-review`, `mindmap-write`, `mindmap-audit`; `content_gen.py` keeps its Opus/writer model untouched; **`MAIN` executes mechanical `PUBLISH` inline directly and NEVER spawns an `Agent` or runs `workflow-preflight.py prepare --phase publish` in `MAIN`**). On manual `/mindmap-pass` runs: when `docs/model-launch-page-family.md` applies (`modelLaunch`), `BUILD` and `CHART-REVIEW` run `preparationMode: "full"` (`newPageBriefs` + link inspections) directly before Phase 0 (`mindmap-gates.py init-skeleton --kind phase0-approval`) so approval proceeds straight to `WRITE` without post-Phase-0 re-expansion; open-ended non-launch manual briefs use `preparationMode: "fast-scope"` (`scopeBriefs` with concrete entities + saved brand pages) before Phase 0, then `--reuse` to expand `"full"` for approved rows before `WRITE`. `BUILD` runs `mindmap-gates.py seal-draft` before handback. **1-Pass Unattended `CHART-REVIEW` with Full Guardrail Carryover:** On unattended `*-auto` runs, after Round-1 `CHART-REVIEW` finishes: if it passes, proceed to `WRITE`; if it flags a `duplicate-collision` on a subset route while `>= 1` route is clean, run `prune-failed-routes` on the duplicate route; otherwise (no `liabilityBlock` and no `duplicate-collision`), **NEVER bounce back to `BUILD` Round 2 + `CHART-REVIEW` Round 2** — run `python3 .claude/tools/mindmap-gates.py rebind-mechanical --manifest <APPROVAL_MANIFEST> --review <REVIEW_JSON> --carry-round1-guardrails --out <CHART>` + `validate-chart` immediately so 100% of Round-1 `CHART-REVIEW` findings carry into `reviewerGuardrails` for `WRITE` + Phase 4 `AUDIT` (manual `/mindmap-pass` keeps up to 2 `CHART-REVIEW` rounds and auto-rebinds after Round 2 without asking permission). Before `WRITE` (on BOTH unattended `*-auto` AND post-Phase-0 manual `/mindmap-pass` runs), `MAIN` **MUST** run `mindmap-gates.py plan-batches --manifest <APPROVAL_MANIFEST> --out <RUN_DIR>/batch-plan.json` AND `workflow-handoff.py auto-seal --phase write` **BEFORE spawning `Agent(WRITE)`**: whenever `subBatchingRecommended` is true (`>3` substantive new/enrichment pages or `>8` routes), dispatch disjoint 2–3 page `WRITE` → `AUDIT` sub-batches (`routeFlags`), **spawning a FRESH `WRITE` and `AUDIT` subagent (`Agent` tool) for each new disjoint sub-batch (`Batch 1`, `Batch 2`, `Batch 3`...) so worker context stays under `~180K` tokens and never compounds across sub-batches, while reusing the same sub-batch's warm `WRITE` and `AUDIT` workers via `SendMessage` (`--reuse <PREV_DIR>`) ONLY for Round-2 rework (`--only-rework-from <R1_REVIEW>`) of that SAME sub-batch**, and seal one unified `PUBLISH` handoff via `--review-pair <SNAP_i>:<REV_i> --batch-handoff <AUDIT_HANDOFF_i>`. Seal transitions via `python3 .claude/tools/workflow-handoff.py auto-seal --phase <write|audit|publish> --manifest <APPROVAL_MANIFEST> --producer <ACTOR> [--previous <PREV>] [--snapshot <SNAP>] [--review <REV>] [--review-pair <SNAP>:<REV>] [--rework] --out <HANDOFF_JSON>` (`--pack-out <CONTEXT_JSON>` when `.claude/workflow-policy.local.json` is active). At `roundsRemaining: 0` (`publish-at-audit-limit`), NEVER re-edit that route — run `auto-seal --phase publish` directly, blocking ONLY on a narrow direct `liabilityBlock`. **Retry Cap & Single-Page Quarantine (Partial-Batch Ship):** Mechanical gate/hash/budget blockers get **0** rebuild retries (interrupted pre-write intakes max **1** resume); when a multi-page batch finishes final allowed `AUDIT` with `>= 1` releasable (`PASS` or `publish-at-audit-limit`) route and `>= 1` hard-blocked/failed route, run `python3 .claude/tools/mindmap-gates.py prune-failed-routes --manifest <APPROVAL_MANIFEST> --review <REVIEW_JSON> --failed-route <BAD_ROUTE> --reason "<why>" --skill <skill> --snapshot <SNAP> --audit-review <REV>` to revert & quarantine ONLY the failed route(s) while sealing and shipping all passing sibling pages via `--review-pair <PRUNED_SNAP>:<PRUNED_REV>` (then report `--status failure` naming the quarantined route alongside the shipped URLs so the Failure-Fixer AI resolves ONLY that single page). `MAIN` runs mechanical `PUBLISH` inline (`deploy-run-to-main.sh push` or `land-run.sh land`), `verify-live-urls.py --manifest <APPROVAL_MANIFEST> --out <LIVE_JSON>` (NEVER `sleep 180`/`190` or `read -t` loops), `python3 .claude/tools/deployment-evidence.py --expected-commit <FULL_SHA> --out <HOST_PROOF>` (or `deployment-evidence.local.py` when present; queries the public `https://<canonicalHost>/.well-known/fleet-deployment.json` endpoint over HTTPS and **NEVER requires `RENDER_API_KEY` or Render API access** — never mark a live publication blocked for missing `RENDER_API_KEY`), and `rendered-audit.py record-pairs --handoff <PUBLISH_HANDOFF_JSON> --out-dir <RUN_DIR>/audit/live --commit <FULL_SHA> --deployment-evidence <HOST_PROOF> --ledger <LEDGER>`. Workers run `workflow-preflight.py prepare` (`workerPrepareCommand` in `reports/...`, passing ONLY the phase brief `.claude/commands/mindmap-pass/phase-build-brief.md` in `BUILD` — never caller command files), deliver all preflight parts in 1 turn via **parallel `Bash` calls of 3 parts each** (`workflow-delivery-serial.local.py --part <S> --through <E>`, 3 parts `<=27KB` per call so every output stays below Claude's 30KB inline limit with zero `<persisted-output>` spill files), save primary sources once to `<RUN_DIR>/research/sources/*.txt` in `BUILD` for disk reuse in `CHART-REVIEW`/`WRITE`/`AUDIT`, use `mindmap-gates.py init-skeleton` + `prepare-write-packets` + foreground parallel `content_gen.py write|section` calls (`timeout: 600000`, never background `&` + `sleep`/`ls`/`tail` polling, and NEVER running `content_gen.py fix` in Phase 3 before Phase 4 `AUDIT` runs) + `precheck-drafts` + `check-write-scope`, capture via `rendered-audit.py capture-local --auto-manifest <MANIFEST> --author <ACTOR> --build` (or `fresh-preview.local.py`), and run `inspect-pack` + `reserve-batch` + `audit-batch.py finish-audit` in `AUDIT` (stopping & handing back immediately once `finish-audit` returns `"status": "audit-recorded"`, never grepping `.claude/tools/*.py` or re-running `audit-analysis` / `project` / `compose` manually). Remove untracked scratch files before finishing; never load phase bundles, drafts, or HTML into `MAIN`.
<!-- /mindmap-caller-thin-dispatch-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->



> **‼️ PIN THE DEPLOY BASE FIRST — before Phase 0 and before ANY commit.** Run this once, now:
> ```
> .claude/scripts/deploy-run-to-main.sh mark
> ```
> It records the branch tip you inherited so that, at deploy time, ONLY the commits THIS run adds are
> replayed onto `main` — even if the branch already carried another routine's commits (a shared/stale
> `worktree-agent-*` branch). The deploy step below calls `.claude/scripts/deploy-run-to-main.sh push`,
> which replays `RUN_BASE..HEAD` onto the latest `origin/main` and, on a genuine conflict, aborts (never
> force-pushes `main`) so you fall back to pushing the ephemeral branch + emailing a manual-merge note.
> Skipping `mark` reintroduces the 2026-07-20 comparison-content-auto failure (30+ spurious conflicts).
> **‼️ RUN-WIDE RULE — READ FIRST.** This is the cloud-cron variant of `/question-gap-pass`. It is **identical** to that skill except for **one** behavioral change: the Phase 3 human gate (approve the Gap Chart) is replaced with deterministic auto-approval logic. There is **NO** human checkpoint anywhere. You **MUST NOT** print "Want me to proceed?", "Approve the chart?", or any question at any phase boundary. If a hard blocker fires, you **still finish** by sending an email report and exiting 0. The cloud routine has no human watching, so any blocking question silently kills it.

This is a thin orchestrator. It does **not** duplicate the phase instructions of `/question-gap-pass` — it reads and follows the exact phase files at `.claude/commands/question-gap-pass/phase-*.md`. Read them when you reach each phase. Do not paraphrase.

## Hard pre-flight checks (do these FIRST, before Phase 0)
If any check fails, **skip the run** and email a failure report explaining why. Do not commit, do not push.

1. **Working tree must be clean.** `git status --porcelain` non-empty → skip, email failure ("Working tree dirty — uncommitted changes would have been swept into the routine commit").
2. **Branch is committable; deploy target is `main`.** `git rev-parse --abbrev-ref HEAD`. Cloud routines run on an ephemeral `claude/*` branch — that is the expected case; commit there, then **deploy to `main`** per the Git model below. A local run on `main` is also fine. **A detached HEAD is NOT an abort condition** — the clean-tree check above already guarantees nothing is at risk. If `git rev-parse --abbrev-ref HEAD` prints `HEAD`, run `git checkout -b claude/question-gap-pass-$(date -u +%Y%m%d-%H%M%S)`, note the recovery in the email digest, and continue the run. **Never abort merely because the branch isn't `main`.**
3. **Resend secrets (best-effort, NOT a gate).** Check `$RESEND_API_KEY` (env) or `.claude/routines.config` / `~/.claude/secrets.env`. If present, the end-of-run email sends. If absent, **DO NOT abort** — do the full work, push, print the report to stdout, skip the email only.

> **Git model (authorized deploy path = `main`).** This repo auto-deploys from `main`, so publishing this run's commit to `main` is the intended behavior and needs **no human approval**. Commit on the current ephemeral `claude/*` branch, then deploy: `.claude/scripts/deploy-run-to-main.sh push` (retry the rebase up to 3×; on an unresolved conflict, push the ephemeral branch and email a manual-merge note instead of force-pushing `main`). Do NOT open a PR, do NOT create an extra branch, do NOT `git checkout main`. Any `git reset`/`git checkout --` uses `HEAD`/the file, never `origin/main`. The delegated `phase-6-publish.md` says "if on a working branch, push that branch" — in this autonomous variant the push target is `main` per this model, not the ephemeral branch.

## Volume
**No cap on pages selection** beyond N (default 20, or `$ARGUMENTS`). But still **add only high-value missing sections** — the autonomy is in skipping the human approval, NOT in lowering the quality bar. Med/Low-value gaps are still skipped exactly as in the manual skill.

## Execution
Run the existing phases by reading their instruction files in order:

1. **Phase 0** — `.claude/commands/question-gap-pass/phase-0-discover.md`. On any hard blocker (no content system / no GSC source and no `--pages` / unsafe tree) → email failure with the blocker reason, exit 0.
2. **Phase 1** — `phase-1-select-pages.md` — select top N by GSC clicks, map URL→file. (Run `python3 .claude/tools/gsc-search-analytics/gsc_search_analytics.py --check-creds` first — **IMPORTANT:** when the routine prompt supplies an inline or base64 service account `<BASE64_SA_FROM_ROUTINE>`, prefix `GOOGLE_REPORTING_SA_B64='<BASE64_SA_FROM_ROUTINE>'` or `GOOGLE_REPORTING_SA_JSON="$(echo '<BASE64_SA_FROM_ROUTINE>' | base64 -d)"` inline on `--check-creds` AND on every `gsc_search_analytics.py` call, since env vars do not persist across separate Bash calls! If `--check-creds` exits `2` or `4`, NEVER fall back to Ahrefs (OWNER RULE 2026-11-24: Ahrefs is approved ONLY for technical site audits and weekly Winner/Loser) — skip `pip install`, report missing direct GSC credentials (or `--status no-changes` if a new/unindexed site has 0 GSC rows yet), and exit 0 with $0 writer spend.)
3. **Phase 2** — `phase-2-questions.md` — generate follow-up questions (FREE, local).
4. **Phase 3** — `phase-3-coverage.md` — coverage scoring + cross-page dedup + Gap Chart. **Do NOT stop at the gate** — apply the auto-approval rule below instead.
   - If, across all pages, the chart yields **0 `Add` + 0 `Strengthen` + 0 `Link`** actions → email a **Success Without Changes** report ("All top pages already answer their high-value follow-ups; nothing to enrich"), exit 0.
5. **Phase 4** — `phase-4-enrich.md` — enrich in place, acting on every auto-approved action. (**Direct Phase 4–6 in-place enrichment:** Only use the Mindmap dispatcher when `.claude/content-review-policy.json` explicitly sets `"workflowKind": "mindmap-pass"`; when `"workflowKind"` is absent from `.claude/content-review-policy.json` — including on DB-backed `landing_pages` sites like `banthebots` where pages live in Postgres via `execute_sql` — execute Phase 4 (`content_gen.py section` + `execute_sql` / targeted `Edit`), Phase 5 (`phase-5-audit.md`), and Phase 6 (`phase-6-publish.md`) directly in place rather than stopping for a Mindmap manifest.  **Before enriching or linking any page in Phase 4 (owned sites only; skip excluded client repos), run the standard Proof-Pool Intake step:**
   - Run `python3 .claude/tools/mindmap-tracks.py evidence-pool --route "<canonical-route>" --track guide --title "<page-title>" --out "reports/question-gap-pass/pool-receipts/<slug>.pool-receipt.json"`.
   - Inspect `pool`, `matchedCalculators`, `legitimateZeroInternalDomain`, and `requiresPublishersTake` in that receipt:
     1. If `matchedCalculators` lists an existing calculator or toolkit on this site (e.g. `/tools/...`, `/calculators/...`, `/board-toolkit/`) and the page does not already link to it, include a natural internal link to that calculator/toolkit in your enrichment.
     2. If the host page is non-exempt (`legitimateZeroInternalDomain: false`) and still lacks substantive internal proof (concrete primary-sourced scenario/unit-cost modeling, a rule/decision breakdown table, or matched operator/testing evidence), ground your `Add` / `Strengthen` enrichment in a concrete primary-sourced scenario/cost or decision comparison from `pool` (never generic `"in our review of primary docs"` filler; if no numerical model fits a legal/medical/policy boundary, honor the **Zero-Block Rule** and publish cleanly without forcing numbers).
     3. When `requiresPublishersTake: true` (non-medical owned sites with `.claude/reviewer-voice-profile.json`; automatically `false` on physician-reviewed medical/psychedelic sites), if the route does not yet have a `Publisher's Take` / `Editor's Note` in the site's reviewer-notes store, register a short 2-sentence plain-English callout (numbers optional, zero em-dashes, naming real post-month-1 friction or when to walk away) via `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "<canonical-route>" --note "<2 crisp sentences>"`.
     4. Record every touched page's receipt via `python3 .claude/tools/mindmap-tracks.py log-proof --route "<canonical-route>" --draft "<source-file>" --pool-receipt "reports/question-gap-pass/pool-receipts/<slug>.pool-receipt.json" --routine "question-gap-pass-auto" --published-status "published"` so `poolPresented: true` is logged in `reports/internal-proof-log.jsonl`.
   Skip any page currently quarantined in `python3 .claude/tools/quarantine.py list --skill question-gap-pass-auto`, and if one page hits a mechanical gate blocker, quarantine ONLY that page with `--cooldown-days 7 --save-branch`, ship passing siblings, and report `--status failure`.)
6. **Phase 5** — `phase-5-audit.md` — adversarial audit. Pages failing after 2 retries are **reverted** (per the manual rule); this is normal and does NOT block the run.
7. **Phase 6** — `phase-6-publish.md` — sitemap lastmod + typecheck + commit (**always staging `reports/internal-proof-log.jsonl`, `reports/question-gap-pass/pool-receipts/*.pool-receipt.json`, and any updated reviewer-notes store** alongside the enriched content files). **Override the push step with the auto-decision below.**
   - If typecheck fails and can't be mechanically fixed → revert offending pages; if that empties the batch → `git reset --hard HEAD~1`, email failure, exit 0.

## New AI model launch — Tier 0 completeness check (MANDATORY)

Run this on the Phase 2 question sets, **before** Phase 3 decides what gets added where.

This pass sees a launch through its follow-ups: a recent `{model}-explained` page draws questions its own body can never satisfy — "what does it cost", "what's the context window", "is it better than the last one". Those are missing *pages*, not missing sections. When a page's questions cluster that way, slug the model and check its launch core:

```bash
M=<slugged-model>
for s in explained pricing limits review benchmarks alternatives; do
  grep -qE "[\"']slug[\"']: [\"']$M-$s[\"']" data/guides-new.ts data/guides.ts \
       data/comparisons-new.ts data/comparisons.ts || echo "MISSING: $M-$s"
done
```

Every `MISSING:` row outranks this run's normal `Add`/`Strengthen`/`Link` output — **and NEVER builds net-new pages standalone inside Question Gap.** Instead, hand all `MISSING:` Tier-0 model-launch rows as an unattended brief straight to **`/mindmap-pass`** (`launch` track, saving the chart to `reports/mindmap-pass/<YYYY-MM-DD>-question-gap-launch.md`, treating the Phase 0 manifest as approved, and continuing through Phase 9 with `mindmap-gates.py prepare-write-packets --track launch`), then `Link` to the newly published launch pages from the host page instead of answering in place. Full family + exact slug patterns: [docs/model-launch-page-family.md](../../docs/model-launch-page-family.md). **Never fabricate a price, rate limit, context window, or benchmark score** — copy from the vendor's published page or omit it.

## Auto-approval of the former Phase 3 gate + auto-decision at push
The manual skill stops at Phase 3 for human approval, then pushes after Phase 6. In the auto variant, **every `Add`/`Strengthen`/`Link` action the Gap Chart produces is auto-approved** (subject to the same high-value/not-elsewhere filters Phase 3 already applies — autonomy does not relax those). Then apply these deterministic rules at the end; first matching row decides:

| Condition (after Phase 6 stages) | Decision | Email status |
|---|---|---|
| Phase 6 typecheck failed and revert emptied the batch | skip push, no commit | `failure` |
| Phase 5 **reverted every** enriched page | skip push, leave nothing to ship | `failure` |
| Phase 3 produced 0 actions (handled above) | (already exited) | `no-changes` |
| Otherwise (≥1 page enriched + passed audit) | **deploy to `main`:** `.claude/scripts/deploy-run-to-main.sh push` + IndexNow ping for enriched URLs | `success` |

**Never block on a revert.** A reverted page is how the skill handles audit/typecheck failures — the rest of the batch still ships. That's a successful run.

## Email report (ALWAYS sent — success, failure, or no-changes)

> When nothing needed changing, report it as **Success Without Changes** (`--status no-changes`). Never write the literal "no-op" anywhere.

The email must let a human understand the run **without opening a dashboard**: what ran, on which repo/branch, and what changed — or, on failure, exactly what failed and why.

**Step 1 — write the details file** at `/tmp/question-gap-pass-auto-<YYYY-MM-DD>.md` using these EXACT headings (include each even if empty — write "None this run"):

```markdown
## Pages analyzed (N)
- **<Title>** → `<route>` (<clicks> clicks)        ← one bullet per top page, or "None this run"

## Sections added (N)
- **<route>** — "<follow-up question>" (FAQ/section)   ← each high-value answer added, or "None this run"

## Strengthened (N)
- **<route>** — "<question>" (tightened existing answer)   ← or "None this run"

## Internal links added (N)
- **<route>** → `<target route>` ("<question>" already answered there)   ← or "None this run"

## Files changed
- `<path>` (what changed)              ← every file touched, or "None this run"

## Audit
Phase 5 result: <X/Y pages passed>; <N reverted and why>.

## Gap chart
<the full Gap Chart from Phase 3 — every page block, including skipped rows>

## IndexNow
<enriched URLs submitted, or "skipped — failure / no-changes / no key">

## Blocker (only if the run stopped early)
<what stopped it and the exact reason; omit on success>
```

**Step 2 — compute the facts, then call the helper.** The `--summary` is the single most important line: the RESULT on success, or what failed and why on failure. Specific and self-contained.

```bash
REPO="$(git remote get-url origin | sed -E 's#(git@github.com:|https://[^/]*/)##; s#\.git$##')"
BRANCH="$(git rev-parse --abbrev-ref HEAD)"
SHA="$(git rev-parse HEAD)"
.claude/scripts/send-routine-email.py \
  --status <success|failure|no-changes> \
  --skill question-gap-pass-auto \
  --site "<BASE_URL discovered in Phase 0>" \
  --repo "$REPO" \
  --branch "$BRANCH" \
  --summary "<RESULT on success, e.g. 'Analyzed top 20 pages; added 11 follow-up answers, strengthened 4, linked 6 across 9 pages; pushed + IndexNow pinged.' — or on failure, 'FAILED at <phase>: <what> because <why>; <what was rolled back / shipped>.'>" \
  --details-file /tmp/question-gap-pass-auto-$(date +%Y-%m-%d).md \
  --commit-sha "$SHA" \
  --commit-url "https://github.com/$REPO/commit/$SHA"
```

For a **no-changes** or **failure** where nothing was committed, pass `--commit-sha ""` and `--commit-url ""` so the email shows "none (no changes pushed)".

The email helper is best-effort — if it fails (network, Resend outage), **log to stdout but do not error the routine**. A missed email never rolls back committed work.

## What this skill MUST NOT do
- **Never** ask a human anything.
- **Never** modify `/question-gap-pass` or its phase files. Those are the manual variant and stay untouched.
- **Never** lower the high-value/not-elsewhere bar from Phase 3 just because it's autonomous.
- **Never** push without a successful Phase 6 typecheck.
- **Never** push if every enriched page was reverted.
- **Never** commit secrets or `.env` files.

## Reference
Original (manual) skill: [/question-gap-pass](.claude/commands/question-gap-pass.md)
Email helper: `.claude/scripts/send-routine-email.py`
Secrets: `.claude/routines.config` / `~/.claude/secrets.env`

## IndexNow Fallback Key (workflow-wide)

**Submit with the fleet helper first:** `python3 .claude/scripts/indexnow-submit.py --urls-file <list>` (or pass the URLs as arguments). It uses the key Bing accepts for this host (a few hosts are pinned to an older key, so the fleet key returns 403 there), tries api.indexnow.org, then www.bing.com, then yandex.com, and relays through layer3labs-web `/api/indexnow-relay` when the sandbox blocks those hosts. Exit 0 means accepted. Use the manual steps below only if that script is missing. Never POST to `api.indexnow.com`; that host does not exist.

If any phase in this workflow hits an IndexNow error — the site's `public/<32-hex>.txt` challenge file is missing, the key can't be discovered, or the IndexNow API returns a key-verification error (403/422) — **fall back to this project-wide key**:

- **env var name:** `INDEXNOW_KEY`
- **key value (default):** `dc557f6bfced447aa1a71771d8a0d24a`

When falling back:
1. Create `public/dc557f6bfced447aa1a71771d8a0d24a.txt` with the content `dc557f6bfced447aa1a71771d8a0d24a` (filename = key = content) so search engines can verify.
2. Commit + push it as part of the run (before the IndexNow POST fires) so the challenge file is live.
3. After the deploy is verified, retry the IndexNow POST using this key.
4. If retry still fails, note the HTTP status in the final report but do NOT block the rest of the run.

This applies to **every phase that discovers or submits to IndexNow** in this workflow — Phase 0 (discovery), any prep phase that stages the IndexNow URL list, and the final submission phase. Prefer the env var if set; otherwise use the hard-coded default above.
