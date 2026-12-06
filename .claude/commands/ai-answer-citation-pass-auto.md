---
description: AUTONOMOUS AI Answer Citation engine. Pulls the top-traffic pages from Google Search Console, reads each page's own live Google SERP (via scripts/lib/serp.py -> dataforseo.py), and classifies every page by who Google's AI Overview cites: DEFEND (Google cites US -> lock the page so no other routine can alter the cited answer), STEAL (Google cites a COMPETITOR and we rank but aren't cited -> rewrite our answer block to out-answer theirs and take the citation), or ABSENT (an AI Overview exists and we're nowhere -> flag for mindmap/trend to build a new page). Every edit passes the adversarial audit before publish. Maintains a committed defend-ledger every editing routine honors. NO human gates. Designed for scheduled cloud runs.
argument-hint: "(no arguments — fully autonomous)"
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
> **⚡ TURN-1 GSC + SERP CITATION CLASSIFY & FAST-EXIT RULE (2026-12-06):** Immediately after `workflow-start.sh`, **DO NOT run `pip install`**, **DO NOT read `_workflow-checkpoints.md`, `_workflow-efficiency.md`, `phase-0-pull.md`, or `phase-1-classify.md`**, and **DO NOT run `deploy-run-to-main.sh mark`** yet. Run Phase 0 + Phase 1 in **one** deterministic command (passing inline `GOOGLE_REPORTING_SA_JSON`, `DATAFORSEO_B64`, `ROUTINE_INGEST_SECRET` from `CENTRAL AUTOMATIC REPORTING`, and `--run-id <runId>` from `workflow-start.sh`):
> ```bash
> GOOGLE_REPORTING_SA_JSON="$(echo '<SA_B64_FROM_PROMPT>' | base64 -d)" \
> DATAFORSEO_B64='<DATAFORSEO_B64_FROM_PROMPT>' \
> ROUTINE_INGEST_SECRET='<BEARER_TOKEN_FROM_CENTRAL_AUTOMATIC_REPORTING>' \
> python3 .claude/tools/routine-fast-exit.py ai-citation-check \
>   --site <BASE_URL> --top-pages 25 --run-id <RUN_ID> \
>   --out reports/ai-answer-citation-pass/$(date -u +%Y-%m-%d).classified.json --post-collector
> ```
> (`gsc_search_analytics.py` auto-installs `google-auth` + `requests` silently if absent — NEVER run `pip install` manually.)
> - When `"fastExit": true` (`"collectorPosted": true`), `defended-pages.json` is already landed if changed, `/tmp/ai-answer-citation-pass-<YYYY-MM-DD>.md` + collector `no-op` are **already posted** (including `Run ID` and `## Duplicate check`), and scratch files are cleaned — **STOP IMMEDIATELY in this turn** with 0 further tool calls (do NOT `cat` the digest or write a second collector script!).
> - When `"fastExit": false` (`>= 1` eligible `STEAL` page, with **ZERO candidate caps**), run `[ -f .claude/scripts/deploy-run-to-main.sh ] && .claude/scripts/deploy-run-to-main.sh mark` and jump straight to `ai-answer-citation-pass/phase-2-enrich.md` + `phase-3-audit-publish.md` using `stealCandidates` in `reports/ai-answer-citation-pass/<YYYY-MM-DD>.classified.json`.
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

# /ai-answer-citation-pass-auto — win and defend the pages Google cites in its AI answer

<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`); (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-sentence *Publisher's Take* (`>=18w`, numbers optional)** registered via `mindmap-tracks.py register-reviewer-note` under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


<!-- mindmap-caller-thin-dispatch-v1 -->
**Thin dispatcher & role-scoped Mindmap workers:** `MAIN` acts strictly as an operational dispatcher (`_workflow-checkpoints.md` / `mindmap-role-bundle-v1`). `MAIN` runs standalone `workflow-start.sh --auto-worktree` locally (or `workflow-start.sh --cloud` in cloud; if `"autoCreatedWorktree": true`, `cd <worktree>` + `WORKFLOW_SOURCE_ROOT="<worktree>"` + `--source "<worktree>"` and NEVER touch dirty files in the primary checkout), `.claude/scripts/deploy-run-to-main.sh mark` (or `.claude/scripts/land-run.sh mark` when `.claude/scripts/land-run.sh` exists), and local harvest/intake steps **without** loading a `workflow-preflight.py` bundle into `MAIN`, **without** mid-run `WIP:` git commits between stages, and **always** with `run_in_background: false` (when `Agent` returns `"Async agent launched successfully... You will be notified automatically when it completes"`, end your turn immediately with a 1-line `<= 25`-word status and **0** tool calls — if a Stop hook warns about untracked/uncommitted files while the worker is running, reply in `<= 20` words with **0** tool calls; NEVER call `ListAgents`, `Monitor`, `ToolSearch`, or `Bash` `sleep`/`until`/`for` polling loops, as the runtime automatically wakes `MAIN` on `SubagentHandback` in `<1s` at zero token cost). For deterministic scraper/queue callers, run the pull FIRST and check `routine-fast-exit.py json-candidates --send-email` or `start-and-list --cloud --fast-noop` / `list-gaps --fast-noop` before reading phase docs; exit 0 immediately ONLY when raw actionable candidates == 0 and no open intake exists (NEVER skip Mindmap `BUILD` + `CHART-REVIEW` duplicate checking in Python when `>= 1` candidate exists, and NEVER artificially cap candidate or new-page output). Spawn foreground stage workers (`run_in_background: false`, `model: "sonnet"`) for `BUILD`, independent `CHART-REVIEW`, `WRITE`, and independent `AUDIT` (`layer3-mindmap-*` when `.claude/workflow-policy.local.json` is active, else `mindmap-build`, `mindmap-chart-review`, `mindmap-write`, `mindmap-audit`; `content_gen.py` keeps its Opus/writer model untouched; **`MAIN` executes mechanical `PUBLISH` inline directly and NEVER spawns an `Agent` or runs `workflow-preflight.py prepare --phase publish` in `MAIN`**). On manual `/mindmap-pass` runs: when `docs/model-launch-page-family.md` applies (`modelLaunch`), `BUILD` and `CHART-REVIEW` run `preparationMode: "full"` (`newPageBriefs` + link inspections) directly before Phase 0 (`mindmap-gates.py init-skeleton --kind phase0-approval`) so approval proceeds straight to `WRITE` without post-Phase-0 re-expansion; open-ended non-launch manual briefs use `preparationMode: "fast-scope"` (`scopeBriefs` with concrete entities + saved brand pages) before Phase 0, then `--reuse` to expand `"full"` for approved rows before `WRITE`. `BUILD` runs `mindmap-gates.py seal-draft` before handback. **1-Pass Unattended `CHART-REVIEW` with Full Guardrail Carryover:** On unattended `*-auto` runs, after Round-1 `CHART-REVIEW` finishes: if it passes, proceed to `WRITE`; if it flags a `duplicate-collision` on a subset route while `>= 1` route is clean, run `prune-failed-routes` on the duplicate route; otherwise (no `liabilityBlock` and no `duplicate-collision`), **NEVER bounce back to `BUILD` Round 2 + `CHART-REVIEW` Round 2** — run `python3 .claude/tools/mindmap-gates.py rebind-mechanical --manifest <APPROVAL_MANIFEST> --review <REVIEW_JSON> --carry-round1-guardrails --out <CHART>` + `validate-chart` immediately so 100% of Round-1 `CHART-REVIEW` findings carry into `reviewerGuardrails` for `WRITE` + Phase 4 `AUDIT` (manual `/mindmap-pass` keeps up to 2 `CHART-REVIEW` rounds and auto-rebinds after Round 2 without asking permission). Before `WRITE` (on BOTH unattended `*-auto` AND post-Phase-0 manual `/mindmap-pass` runs), `MAIN` **MUST** run `mindmap-gates.py plan-batches --manifest <APPROVAL_MANIFEST> --out <RUN_DIR>/batch-plan.json` AND `workflow-handoff.py auto-seal --phase write` **BEFORE spawning `Agent(WRITE)`**: whenever `subBatchingRecommended` is true (`>3` substantive new/enrichment pages or `>8` routes), dispatch disjoint 2–3 page `WRITE` → `AUDIT` sub-batches (`routeFlags`), **spawning a FRESH `WRITE` and `AUDIT` subagent (`Agent` tool) for each new disjoint sub-batch (`Batch 1`, `Batch 2`, `Batch 3`...) so worker context stays under `~180K` tokens and never compounds across sub-batches, while reusing the same sub-batch's warm `WRITE` and `AUDIT` workers via `SendMessage` (`--reuse <PREV_DIR>`) ONLY for Round-2 rework (`--only-rework-from <R1_REVIEW>`) of that SAME sub-batch**, and seal one unified `PUBLISH` handoff via `--review-pair <SNAP_i>:<REV_i> --batch-handoff <AUDIT_HANDOFF_i>`. Seal transitions via `python3 .claude/tools/workflow-handoff.py auto-seal --phase <write|audit|publish> --manifest <APPROVAL_MANIFEST> --producer <ACTOR> [--previous <PREV>] [--snapshot <SNAP>] [--review <REV>] [--review-pair <SNAP>:<REV>] [--rework] --out <HANDOFF_JSON>` (`--pack-out <CONTEXT_JSON>` when `.claude/workflow-policy.local.json` is active). At `roundsRemaining: 0` (`publish-at-audit-limit`), NEVER re-edit that route — run `auto-seal --phase publish` directly, blocking ONLY on a narrow direct `liabilityBlock`. **Retry Cap & Single-Page Quarantine (Partial-Batch Ship):** Mechanical gate/hash/budget blockers get **0** rebuild retries (interrupted pre-write intakes max **1** resume); when a multi-page batch finishes final allowed `AUDIT` with `>= 1` releasable (`PASS` or `publish-at-audit-limit`) route and `>= 1` hard-blocked/failed route, run `python3 .claude/tools/mindmap-gates.py prune-failed-routes --manifest <APPROVAL_MANIFEST> --review <REVIEW_JSON> --failed-route <BAD_ROUTE> --reason "<why>" --skill <skill> --snapshot <SNAP> --audit-review <REV>` to revert & quarantine ONLY the failed route(s) while sealing and shipping all passing sibling pages via `--review-pair <PRUNED_SNAP>:<PRUNED_REV>` (then report `--status failure` naming the quarantined route alongside the shipped URLs so the Failure-Fixer AI resolves ONLY that single page). `MAIN` runs mechanical `PUBLISH` inline (`deploy-run-to-main.sh push` or `land-run.sh land`), `verify-live-urls.py --manifest <APPROVAL_MANIFEST> --out <LIVE_JSON>` (NEVER `sleep 180`/`190` or `read -t` loops), `python3 .claude/tools/deployment-evidence.py --expected-commit <FULL_SHA> --out <HOST_PROOF>` (or `deployment-evidence.local.py` when present; queries the public `https://<canonicalHost>/.well-known/fleet-deployment.json` endpoint over HTTPS and **NEVER requires `RENDER_API_KEY` or Render API access** — never mark a live publication blocked for missing `RENDER_API_KEY`), and `rendered-audit.py record-pairs --handoff <PUBLISH_HANDOFF_JSON> --out-dir <RUN_DIR>/audit/live --commit <FULL_SHA> --deployment-evidence <HOST_PROOF> --ledger <LEDGER>`. Workers run `workflow-preflight.py prepare` (`workerPrepareCommand` in `reports/...`, passing ONLY the phase brief `.claude/commands/mindmap-pass/phase-build-brief.md` in `BUILD` — never caller command files), deliver all preflight parts in 1 turn via **parallel `Bash` calls of 3 parts each** (`workflow-delivery-serial.local.py --part <S> --through <E>`, 3 parts `<=27KB` per call so every output stays below Claude's 30KB inline limit with zero `<persisted-output>` spill files), save primary sources once to `<RUN_DIR>/research/sources/*.txt` in `BUILD` for disk reuse in `CHART-REVIEW`/`WRITE`/`AUDIT`, use `mindmap-gates.py init-skeleton` + `prepare-write-packets` + foreground parallel `content_gen.py write|section` calls (`timeout: 600000`, never background `&` + `sleep`/`ls`/`tail` polling, and NEVER running `content_gen.py fix` in Phase 3 before Phase 4 `AUDIT` runs) + `precheck-drafts` + `check-write-scope`, capture via `rendered-audit.py capture-local --auto-manifest <MANIFEST> --author <ACTOR> --build` (or `fresh-preview.local.py`), and run `inspect-pack` + `reserve-batch` + `audit-batch.py finish-audit` in `AUDIT` (stopping & handing back immediately once `finish-audit` returns `"status": "audit-recorded"`, never grepping `.claude/tools/*.py` or re-running `audit-analysis` / `project` / `compose` manually). Remove untracked scratch files before finishing; never load phase bundles, drafts, or HTML into `MAIN`.
<!-- /mindmap-caller-thin-dispatch-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


**‼️ UNBREAKABLE INVARIANT — writer output is never final without its audit.** No phase that writes or rewrites reader-facing text may be marked complete, and nothing it produced may be published, served, committed as final, screenshotted, or shown to the user, until the adversarial audit phase has run on that exact output and passed. A rewrite (including one that fixes an audit finding) voids any prior pass and re-triggers the audit. This holds in autonomous runs, manual runs, tests, demos, and single-page one-offs alike. See `.claude/commands/_content-standard.md` (PHASE 4 IS NOT OPTIONAL).


> **‼️ PIN THE DEPLOY BASE FIRST — before Phase 0 and before ANY commit.** Only if this repo HAS the helper:
> ```
> [ -f .claude/scripts/deploy-run-to-main.sh ] && .claude/scripts/deploy-run-to-main.sh mark
> ```
> Where the helper exists it records the branch tip you inherited so that, at deploy time, ONLY the commits
> THIS run adds are replayed onto `main` (the deploy step below calls `.claude/scripts/deploy-run-to-main.sh
> push`, which replays `RUN_BASE..HEAD` onto latest `origin/main` and aborts on a genuine conflict — never
> force-pushes). **If this repo has NO `deploy-run-to-main.sh`** (some Astro/Render auto-deploy sites don't),
> SKIP this pin — at deploy time you publish with a plain `git fetch origin main && git rebase origin/main &&
> git push origin HEAD:main` instead (retry 3x, never force-push, else push the ephemeral branch + a
> manual-merge note). Either way, never force-push `main`.
> **‼️ RUN-WIDE RULE — READ FIRST.** Fully autonomous, NO human checkpoint anywhere. Never print "Want me to proceed?" or any question at any phase boundary. If a hard blocker fires, you **still finish** by sending an email report and exiting 0. The cloud routine has no human watching; any blocking question silently kills it.

> **‼️ NEVER TOUCH `.claude/` AT RUNTIME — not create, edit, delete, `mkdir`, `rm`, `git checkout`, or `mv`.** ANY write/delete under `.claude/` (tools, commands, scripts, settings, or a `__pycache__` inside them) triggers the harness's sensitive-file permission prompt, which PAUSES the unattended run and kills the automation. Rules:
> - `.claude/` is **strictly read-only** for the whole run. If a helper the skill references is missing, do NOT create it under `.claude/` — use the repo's `scripts/` equivalents, inline stdlib Python in `/tmp`, or the lane's documented fallback.
> - **Do NOT clean up build artifacts.** Leave `__pycache__/`, `*.pyc`, and `*.tsbuildinfo` where they are — they are gitignored and will not enter your commit.
> - **Stage ONLY the exact content files you created/edited, by explicit path** (`git add <path> <path> …`). NEVER `git add -A` or `git add .`.
> - Any action that would require approval (writing outside the repo, installing to system paths, cleaning `.claude/`) → SKIP it, use the fallback, note it in the digest. NEVER pause for a prompt.

**The one question this engine asks:** *"On the queries our top pages already rank for, who does Google's AI Overview cite as the source — and where a competitor holds that citation instead of us, how do we rewrite OUR answer so Google quotes us instead?"*

This is a sibling of `/page-quality-pass-auto`. That pass selects on **weak GA4 engagement** and fixes under-serving pages. THIS pass selects on **AI-Overview citation ownership** — a page can have perfectly healthy engagement while silently losing the answer-box click to a competitor Google cites, and no engagement metric can see that. It reads the live SERP, buckets each page DEFEND / STEAL / ABSENT, rewrites only the answer block on STEAL pages, and — the part unique to this pass — **writes a committed defend-ledger that every other editing routine reads and honors**, so a page whose answer Google is quoting is frozen from edits until we lose the citation. The two engines share ledgers so they never churn the same page in the same cycle (see Cross-engine rules).

**Why the SERP, not engagement:** an AI Overview appears on a query and often takes the click even when you rank #1 organically. Whether Google cites YOU or a competitor is invisible in GSC clicks and GA4 engagement alike — it looks like normal ranking. The live SERP read is the only signal that surfaces it. Citation share (how many of your top queries cite you) is the KPI this pass moves, and nothing else in the fleet measures it.

This is a thin orchestrator. ALL phases live at `.claude/commands/ai-answer-citation-pass/phase-*.md` — read each file when you reach it. Do not paraphrase any phase file from memory, and do NOT substitute another pass's phase files — the semantics here (SERP-citation selection, defend/steal/absent buckets, answer-block rewrites, the defend-ledger) exist only in this pass.

## Hard pre-flight checks (FIRST, before Phase 0)
If any check fails → skip the run, email a failure report (see Email section), exit 0. No commit, no push.

1. **Working tree must be clean.** `git status --porcelain` non-empty → skip, email failure.
2. **Branch is committable.** Cloud routines run on an ephemeral `claude/*` branch — expected. Commit there, then deploy to `main` per the Git model below. **A detached HEAD is NOT an abort condition** — the clean-tree check above already guarantees nothing is at risk. If `git rev-parse --abbrev-ref HEAD` prints `HEAD`, run `git checkout -b claude/ai-answer-citation-pass-$(date -u +%Y%m%d-%H%M%S)`, note the recovery in the email digest, and continue the run.
3. **Credentials.** `python3 -c "import google.oauth2.service_account"` must succeed (else `python3 -m pip install -q google-auth requests && (python3 -c "import google.oauth2.service_account" 2>/dev/null || python3 -m pip install -q --ignore-installed cryptography cffi)`), and one of `$GOOGLE_REPORTING_SA_JSON` / `$GOOGLE_REPORTING_SA_FILE` / `~/.claude/secrets/gsc-service-account.json` must exist (GSC `webmasters.readonly` — this pass has no GA4 dependency). Missing → email failure, exit 0. **Do NOT fall back to Ahrefs/any MCP in cron runs.** DataForSEO is ALSO required for the SERP read: `DATAFORSEO_B64` (or `DATAFORSEO_LOGIN`+`DATAFORSEO_PASSWORD`) must resolve. If DataForSEO is unavailable the SERP can't be read — email a `no-changes` report saying so and exit 0 (never guess citations).
4. **Ledgers (self-bootstrapping):** this pass's page ledger `reports/ai-answer-citation-pass/ai-answer-citation-audits.md`, the committed **defend-ledger** `reports/ai-answer-citation-pass/defended-pages.json`, and the shared candidate ledger `reports/trend-pass/ledger.md`. **If missing, CREATE them** (the defend-ledger as `{"generated":"","pages":[]}`). Absence is NOT a blocker.
5. **Resend secrets (best-effort, NOT a gate).** Absent → do the work, print the report to stdout, skip only the email.

> **Git model (authorized deploy path = `main`).** Publishing to **`main`** is the authorized, intended deploy path for this scheduled routine — the same path every other nightly routine in this repo uses to ship (that is how the repo deploys; there is no separate staging branch or PR flow for these passes). The routine message that invokes this skill states the same. Steps: commit on the current ephemeral `claude/*` branch, then `.claude/scripts/deploy-run-to-main.sh push`. Do NOT open a PR or create extra branches. **Deploy only AFTER** the Phase 4 adversarial audit passes and the 200-verify succeeds — a failed audit/verify reverts the offending change before the push. If the `main` push still conflicts after 3 rebased retries, push the ephemeral branch instead and email a manual-merge note (never force-push `main`).

## Site facts (portable — nothing site-specific is hardcoded)
This skill is repo-agnostic. The **routine message supplies this site's base URL, inline `GOOGLE_REPORTING_SA_JSON`, and DataForSEO credentials** as literal values. Pass them as flags on each command that needs them, prefixing the SA inline — env vars do NOT persist across separate Bash calls. Never hardcode a domain or key in these files.
- **BASE_URL** — pass via `--base-url` / `--page` (Phase 0 GSC pull + per-page queries) and `--site` (email). If the routine omits it, auto-discover from the repo.
- **GSC property** — derived from BASE_URL automatically by the evidence tool.
- **DataForSEO** — `scripts/lib/serp.py` reads `DATAFORSEO_B64` from the environment; prefix the SERP commands with it inline (`DATAFORSEO_B64='<...>' python3 scripts/lib/serp.py ...`).

## Execution — phases in order

| Phase | File | Purpose |
|---|---|---|
| 0 | `ai-answer-citation-pass/phase-0-pull.md` | Top-25 GSC pages + each page's top query → read the live SERP for each → capture AI-Overview presence + cited domains |
| 1 | `ai-answer-citation-pass/phase-1-classify.md` | Bucket every page DEFEND / STEAL / ABSENT → write the committed defend-ledger → cooldown/buffer filter → STEAL candidates only |
| 2 | `ai-answer-citation-pass/phase-2-enrich.md` | Per STEAL page: read the live body, diff our answer vs the cited competitor's, prescribe + apply the answer-block rewrite + build gate |
| 3 | `ai-answer-citation-pass/phase-3-audit-publish.md` | Adversarial audit + regression check → ledgers → push → 200s → IndexNow → email |

**Early exits (SUCCESS, not failure):**
- No page has an AI Overview on its top query → digest "No AI Overviews on our top queries this run", `--status no-changes`, exit 0. Expected on some sites/verticals.
- Every AI Overview cites US (all DEFEND, no STEAL) → **still a success and still does work**: refresh the defend-ledger, digest the citations we hold, `--status no-changes` for edits, exit 0. Holding every citation is the best outcome, not a no-op.
- All STEAL candidates on cooldown/buffer → digest with the per-page table and next-eligible dates, `--status no-changes`, exit 0. This pass treats a page at most once per week.

## Caps
**None.** Every page that clears Phase 1 gets diagnosed; every prescription that clears Phase 4's audit ships. What bounds this pass is evidence (the flagging bar), cooldowns, and the audit — not numeric ceilings.

## Monetization check — MANDATORY on EVERY top page (only if the affiliate engine is installed)

**Run this on every page in your top-25 pull — not just the pages you rewrite for engagement.** For each of the 25 pages, before you finish with it, do the two-step check below and CREATE monetization when it is missing. This is a required part of the pass: a fit page that reaches the end of the run un-monetized is a defect. Record the outcome for every page (already-monetized / created-now / no-fit) in the digest so the coverage is auditable.

**Step 1 — Is the page already monetized?** It counts as monetized if the live page renders an affiliate section or a `sponsored` link, OR its slug is already in `AFFILIATE_INJECTIONS`, OR it is an auto-covered vertical (`/{model}-for-{industry}`) or model-vs-model comparison. Already monetized → nothing to do, move on.

**Step 2 — If it is NOT monetized, create it** by classifying the page (details in the fit gate below):
- open-weights model with a stated size → **hardware** entry `{ modelName, profileKey }`
- closed model / model comparison / coding roundup → **how-to-use** entry
- a page that prominently uses a tool already in the `ENTITY_LINKS` registry which has a referral program → make sure that tool's link is the **referral URL** (this is how non-model pages monetize)
- a genuine non-fit — a pure conversion / nav / pricing page with no product or tool to recommend → log **"no monetization fit"** and move on
When unsure whether a model/tool page fits, it fits — add the how-to-use section. The section, its rels, the disclosure, and the date-bump are all automatic; your only action is the one-line map entry (or confirming a referral URL).

**Precondition — skip this whole check unless BOTH `src/utils/affiliateInject.ts` and `data/affiliate/catalog.ts` exist in this repo.** They exist only where the inline-affiliate engine is installed (layer3labs). Absent → this check does nothing; never create them.

**What it does:** place a "What you need to run {model} yourself" section — an honest API/rent/buy tier table with monetized links. The section, its `sponsored nofollow` rels, the bottom-of-page FTC disclosure, and the "Last updated" date-bump are ALL automatic. This lane's ONLY action is to add ONE line to the `AFFILIATE_INJECTIONS` map in `src/utils/affiliateInject.ts` (a normal repo file — editing it is allowed; it is NOT under `.claude/`). It is an APPEND (adds a section); it never rewrites body prose, so it is compatible with the section-level-only data-safety rule.

**Fit gate — add an entry ONLY when ALL are true:**
1. The page is about ONE specific model (NOT a comparison, use-case "X for law firms", pricing, or compliance page).
2. That model is **open-weights / self-hostable** — weights publicly downloadable. Closed models (GPT, Claude, Gemini, Grok) are NEVER eligible; you cannot self-host them.
3. The page **states the model's size** (parameter count / MoE). No stated size → skip; you cannot advise honestly.
4. The page does NOT already carry an affiliate link and its slug is not already in `AFFILIATE_INJECTIONS` (dedup — never double-monetize).

**Pick the profileKey from the size the PAGE states (never guess):** `small-local` (≤~14B), `mid-large` (~15–150B), `frontier-moe` (>~150B / very large MoE), or `general-spectrum` for a multi-model "best/how-to-run open-weights" page (set `modelName` to the category) — but SKIP general-spectrum if the page already has a hardware / "what runs where" section (redundant). No profile fits (image/video model, robotics) → skip. NEVER invent a profile or product; the catalog is the only source.

**Closed/hosted models + comparisons (the `how-to-use` kind):** where hardware can't be sold — a single closed model (GPT/Claude/Gemini/Grok) explainer or coding roundup, or a model-vs-model comparison — add a how-to-use section instead of skipping. Guide entry: `{ kind: 'how-to-use', subject: '<model or "these models">', models: [{ name, vendor }] }`. Comparison entry (in the same map, keyed by comparison slug): just `{ kind: 'how-to-use' }` — the two models auto-derive from `optionAName`/`optionBName`. It leads with Cursor (affiliate) + each maker's own tool (Claude Code / Codex / Antigravity). **Fit:** the reader must plausibly use the model through an AI IDE/tool (dev / coding / general-model audience).

**Vertical pages are AUTO-covered — do nothing:** `/{model}-for-{industry}` pages (e.g. `claude-fable-5-for-accounting`) get a "setup" section automatically at build (the injection layer detects them from the H1 and adds a cloud-first / on-prem-for-compliance section with Cursor + hardware links). Do NOT add them to the map — they are already monetized. If one shows up in your top pages, treat it as done.

**The edit:** one line, e.g. `'deepseek-v3-explained': { modelName: 'DeepSeek V3', profileKey: 'frontier-moe' },`. `git add src/utils/affiliateInject.ts` explicitly. The Phase-3 build gate + Phase-4 200-verify confirm it renders.

**Phase-4 audit additions (per entry you added):** confirm the model is genuinely open-weights, the profileKey matches the page's stated size, the live page shows the section + the bottom disclosure, affiliate links carry `rel="sponsored nofollow"`. Any miss → remove the entry before push. Log each under **## Affiliate sections added (N)**.

## Data-safety rules (NOT caps — these keep an unattended run from damaging live pages)
- **Section-level rewrites only — NEVER regenerate a whole page.** A rewrite replaces the prose *inside* one diagnosed-weak section at a time. Page slug, route, section count, and heading order are preserved; new sections may be APPENDED for missing high-value sub-intents. Never delete a section.
- **Facts are preserved or improved, never invented.** Research-first: every claim in a rewritten section must be as-verifiable or more-verifiable than what it replaces. If the old section's facts can't be verified, the rewrite states what IS verifiable rather than keeping unverified claims.
- **Only content-archetype pages get body edits** (guides, comparisons, explainers, roundups, vertical spokes, briefings). Conversion/nav/hub pages (home, service, audit/booking, resource hubs, about) are NEVER body-edited by this pass — weak engagement there is a design/UX question; flag it in the digest for the human instead.
- **No consolidation, no redirects, no deletions — ever.**
- **Metadata rewrites require that page's GSC verdict `underperforming` + `rewrite_recommended`**, AND no metadata rewrite for that page already KEPT in the shared ledger within 28 days (the other engine may have just done it).
- ‼️ **`canonicalOverride` must NEVER be set to `undefined`** anywhere in a data record — it breaks the entire static export and tsc cannot catch it. Escape or double-quote every apostrophe in single-quoted generated strings.
- **Render-time rules stay intact:** byline never in body prose; first mention of any external company links to its official site UNLESS the project's auto-link registry covers it (in layer3: `ENTITY_LINKS` in `src/utils/sectionContent.tsx` — CHECK it, never assume); the site's inline CTA component stays below the first body section.
- **Digest email passes the site voice standard** (standing email-voice mandate).

## Cross-engine rules (this pass ↔ ga4-top-pages-pass and the nightly builders)
1. **Own cooldown — HARD 7 days:** a page this pass treated in the prior 7 days is never re-treated (ledger `reports/ai-answer-citation-pass/ai-answer-citation-audits.md`).
2. **48h buffer vs the GA4 pass:** a page audited by ga4-top-pages-pass in the last **48 hours** (per `reports/trend-pass/ga4-page-audits.md`) is skipped tonight — avoids two engines editing the same file in the same cycle. Older than 48h → eligible: that pass builds satellites and appends; it does NOT fix weak bodies, so deferring longer would leave sick pages sick. (The GLM case that motivated this engine was GA4-audited 3 days before it was still at 6s dwell.)
3. **Action-level dedup via the shared ledger** `reports/trend-pass/ledger.md`: never redo an answer-block rewrite that ANY pass already shipped (KEPT) or rejected (DROPPED). This pass tags its rows `source: ai-overview`.
4. **The defend-ledger is authoritative for ALL editing routines.** Before any pass edits a page, it checks `reports/ai-answer-citation-pass/defended-pages.json`; a listed route is frozen (see the DEFEND-LEDGER section below). This pass is the ONLY writer of that file — it refreshes it every run, so a page drops out of DEFEND automatically the moment we lose the citation.

## ‼️ THE DEFEND-LEDGER (the flag every editing routine honors)

This is the mechanism that stops any routine from rewriting away a citation we already hold.

- **File:** `reports/ai-answer-citation-pass/defended-pages.json` — committed to the repo, rewritten IN FULL by Phase 1 every run.
- **What goes in it:** every route whose top-query AI Overview cites US this run (the DEFEND bucket).
- **Who reads it:** EVERY editing routine, via the shared `_content-standard.md` PREFLIGHT rule. Before a routine edits a page, it checks this file; if the route is listed, the page is **frozen** — the routine skips it and logs `skipped — AIO-defended` in its digest. Editing routines: page-quality-pass, question-gap-pass, ga4-top-pages-pass, keyword-gap-pass, seo-gsc-pass, mindmap-pass, trend-pass, comparison, downloadable, competitor-monitor.
- **The lock is self-releasing.** Because Phase 1 REBUILDS the file from the live SERP every run, a page stays frozen only as long as Google still cites us. The run we lose the citation, that route drops out of the file → the page is editable again the same day. No manual unlock, ever.
- **The one exception — a factual error.** A DEFEND page may be edited ONLY to correct a genuine factual mistake (e.g. a YMYL fact went stale). Any such edit re-triggers the Phase 4 audit AND forces a fresh SERP read on the next run to confirm the citation survived. A hard freeze on stale medical/legal facts would be dangerous — protect the passage, don't ossify it.
- **THIS pass is the ONLY writer** of the file. No other routine adds, removes, or edits it.

## The feedback loop (what no other pass has)
This pass's ledger stores every page's **bucket per run** (DEFEND / STEAL / ABSENT) and whether we were cited. On every run, Phase 1 computes **citation share** — how many of our top queries cite us this run vs last run — and the digest's Citation scoreboard reports the delta. That number trending up is the KPI; a page that flips STEAL→DEFEND after a rewrite is this engine proving it earned its keep. No automated action is taken from the trend in v1 — it is the measurement.

## Ledgers
- `reports/ai-answer-citation-pass/ai-answer-citation-audits.md` (THIS pass's own) — one row per page seen: `route | seen | top_query | bucket (DEFEND/STEAL/ABSENT) | we_cited | competitor_cited | action | audit`. Drives the 7-day cooldown AND the citation-share feedback loop.
- `reports/ai-answer-citation-pass/defended-pages.json` (COMMITTED — read by every editing routine) — the live DEFEND set. Shape: `{"generated":"<date>","pages":[{"route":"/x","cited_domains":["ourdomain.com"],"cited_since":"<date>","top_query":"..."}]}`. Rewritten in full every run.
- `reports/trend-pass/ledger.md` (SHARED) — one row per shipped/killed answer-block rewrite, tagged `source: ai-overview`.

## Email digest (ALWAYS sent — success, failure, or no-changes)

Write `/tmp/ai-answer-citation-pass-<YYYY-MM-DD>.md` with these EXACT headings (write "None this run" where empty):

```markdown
## Citation scoreboard
- Citation share this run: <X of N top queries cite us> (last run: <Y of M>)

## 🟢 Defended (Google cites us) (N)
| page | top query | our cited domain | cited since |

## 🔴 Stolen-back this run (rewrote our answer to take the citation) (N)
- **<route>** — query "<q>" | competitor we out-answered: <domain> | § "<heading>" before→after word count | Stage 4: passed

## ⚫ Absent (AI Overview exists, we're nowhere) — flagged for mindmap/trend (N)
| page | query | who Google cites |

## Citations lost since last run (dropped out of DEFEND) (N)
| page | query | who has it now |

## Monetization coverage (all pages checked)
| page | status (already-monetized / created-now / no-fit) | how (hardware / how-to-use / referral-link / —) |
## Affiliate sections added (N)
- **<route>** — model: <name> | profile: <small-local / mid-large / frontier-moe / general-spectrum>

## Skipped (cooldown / buffer / no-AI-Overview) (N)
## Defend-ledger deltas (added / removed routes)
## Ledger deltas
## Audit
## IndexNow
## Blocker (only if the run stopped early)
```

Send exactly as the sibling passes do (`.claude/scripts/send-routine-email.py`), `--skill ai-answer-citation-pass-auto`, `--site <BASE_URL>`. For no-changes/failure with nothing committed: `--commit-sha "" --commit-url ""`.

## What this skill MUST NOT do
- **Never** ask a human anything.
- **Never** regenerate a full page body, delete a section, consolidate, or redirect.
- **Never** body-edit a conversion/nav/hub page — flag-only.
- **Never** treat a page inside its own 7-day cooldown or the 48h page-quality-pass buffer.
- **Never** rewrite anything on a DEFEND page except to correct a genuine factual error — Google is quoting it; leave the winning answer alone.
- **Never** edit an answer block on any site without first confirming, from the live SERP THIS run, that a competitor (not us) currently holds the citation. No stale citation data.
- **Never** fabricate a citation, a competitor, or an AI-Overview presence — every bucket decision traces to the SERP JSON this run produced.
- **Never** ship ANY edit that has not passed the Phase 4 adversarial audit + regression check.
- **Never** emit an action whose slug/intent appears in `ledger.md` as KEPT or DROPPED (any source).
- **Never** commit secrets or `.env` files.

## Reference
Top GSC pages + per-page queries: `.claude/tools/gsc-search-analytics/gsc_search_analytics.py --top-pages 25` then `--page <url>` per page · Live SERP + AI-Overview citations: `scripts/lib/serp.py` (`paa` for route→query pairs, or `read`/`batch`) · Slug inventory: `scripts/trend_pass/slug_inventory.py` · Write standard: `.claude/commands/_content-standard.md` · Adversarial audit: `.claude/commands/seo-gsc-pass/phase-4-audit.md` · Email: `.claude/scripts/send-routine-email.py`

## IndexNow Fallback Key (workflow-wide)

**Submit with the fleet helper first:** `python3 .claude/scripts/indexnow-submit.py --urls-file <list>` (or pass the URLs as arguments). It uses the key Bing accepts for this host (a few hosts are pinned to an older key, so the fleet key returns 403 there), tries api.indexnow.org, then www.bing.com, then yandex.com, and relays through layer3labs-web `/api/indexnow-relay` when the sandbox blocks those hosts. Exit 0 means accepted. Use the manual steps below only if that script is missing. Never POST to `api.indexnow.com`; that host does not exist.

If any phase hits an IndexNow error — the site's `public/<32-hex>.txt` challenge file is missing, the key can't be discovered, or the API returns a key-verification error (403/422) — **fall back to this project-wide key**:

- **env var name:** `INDEXNOW_KEY`
- **key value (default):** `dc557f6bfced447aa1a71771d8a0d24a`

When falling back:
1. Create `public/dc557f6bfced447aa1a71771d8a0d24a.txt` with content `dc557f6bfced447aa1a71771d8a0d24a` (filename = key = content).
2. Commit + push it as part of the run (before the IndexNow POST) so the challenge file is live.
3. After the deploy is verified, retry the IndexNow POST with this key.
4. If retry still fails, note the HTTP status in the digest but do NOT block the rest of the run.

Prefer the env var if set; otherwise use the hard-coded default above.

## Affiliate engine reference (layer3labs only)
Catalog + profiles: `data/affiliate/catalog.ts` (run profiles keyed by size class). Section builder: `src/utils/affiliateSection.ts`. Injection map + guardrails: `src/utils/affiliateInject.ts`. Detector: `pageHasAffiliateLinks` in `src/utils/affiliate.ts`. Full design + TODO: memory `inline-affiliate-section-engine`.
