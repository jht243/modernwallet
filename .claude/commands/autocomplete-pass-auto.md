---
description: AUTONOMOUS weekly Autocomplete routine. Mines Google Autocomplete from fresh seeds and hands the completions to /mindmap-pass as a brief. NO human gates.
argument-hint: "[optional: comma-separated seed phrases to mine]"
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
> **⚡ TURN-1 AUTOCOMPLETE FAST-EXIT & 24-PART/TURN RANGE PREFLIGHT (2026-11-16):** Run STEP 1's seed selection and `autocomplete.py` harvest FIRST (with `timeout: 600000` in foreground). When `0` fresh seeds or `0` completions survive, record the collector `no-op` once via `routine-fast-exit.py --post-collector` and **STOP immediately**. In STEP 2 (`/mindmap-pass`), dispatch fresh `model: "sonnet"` stage workers, deliver preflight chunks using 4–6 parallel 6-part `--through` range calls per turn (`24–36` parts/turn, `<=54KB` each, zero single-part loops), and never run `sleep` polling loops while a stage worker is running.
<!-- /turn1-telemetry-opt-v1 -->


# /autocomplete-pass-auto — Google Autocomplete → /mindmap-pass

<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`) inside the article body; (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-to-3-sentence *Publisher's Take* (`>=18w`, numbers optional) in Jonathan's calm, direct executive advisor voice** (10–22 words per sentence, one high-level business or buyer takeaway explaining why the owner cares, zero `"after month one / biggest trap / walk away"` clichés or stuffed pricing recaps) generated via `mindmap-tracks.py generate-reviewer-note --route "<route>" --title "<title>" --register --also-bare-alias` (or `register-reviewer-note`) under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


<!-- mindmap-caller-thin-dispatch-v1 -->
**Thin dispatcher & role-scoped Mindmap workers (canonical runbook in `.claude/commands/_workflow-efficiency.md` — read ONLY after Turn-1 fast-exit returns `"fastExit": false"`):** `MAIN` is strictly a stage coordinator and inline mechanical `PUBLISH` runner:
1. **Startup & Turn-1 Fast-Exit:** Run standalone `workflow-start.sh --cloud` (or `--auto-worktree` locally; `cd <worktree>` + `WORKFLOW_SOURCE_ROOT="<worktree>"` if created), then run STEP 1 harvest + `ROUTINE_INGEST_SECRET='<BEARER>' python3 .claude/tools/routine-fast-exit.py ... --run-id <RUN_ID> --post-collector` (or `start-and-list --cloud --fast-noop`) **BEFORE** reading phase/contract docs or running `mark`. Exit 0 immediately when `"fastExit": true` (`0` actionable candidates & no open intake); never skip Mindmap `BUILD` + `CHART-REVIEW` dedup when `>= 1` candidate survives, and never cap candidates. Tag any ledger/cache-only commit (0 site/content files changed) with `[skip-content]`.
2. **Stage Workers (`model: "sonnet"`, `run_in_background: false`):** Never run `workflow-preflight.py prepare` or load phase bundles/drafts/HTML in `MAIN`, and never make mid-run `WIP:` commits. Spawn `layer3-mindmap-*` (when `.claude/workflow-policy.local.json` exists) or `mindmap-{build,chart-review,write,audit}` (`content_gen.py` keeps its writer model). When `Agent` launches asynchronously, end your turn immediately in `<= 15` words with **0** tool calls (zero `ListAgents`/`Monitor`/`sleep` polling); if a platform Stop hook mentions uncommitted/unpushed changes while a stage `Agent` is still running asynchronously, **NEVER** commit or push mid-run WIP/`reports/` files (reply `"Holding single audited commit until publish."` with **0** tool calls).
3. **1-Pass `CHART-REVIEW`, Sub-Batches & Inline `PUBLISH`:** On unattended `*-auto` runs: if Round-1 `CHART-REVIEW` returns `PASS`, run `validate-chart` directly (**NEVER** call `rebind-mechanical` on an already-bound `PASS`); if `FAIL` without `liabilityBlock` or `duplicate-collision` (prune subset duplicates via `prune-failed-routes`), run `mindmap-gates.py rebind-mechanical --manifest <M> --review <R> --carry-round1-guardrails --out <CHART>` + `validate-chart` (never loop `BUILD` R2 unless 0 actionable routes remain). Run `mindmap-gates.py plan-batches` + `workflow-handoff.py auto-seal --phase write` before `WRITE` (fresh `WRITE`/`AUDIT` worker per disjoint sub-batch; `SendMessage` `--reuse` ONLY for R2 rework of the same sub-batch). At `roundsRemaining: 0` (`publish-at-audit-limit`), never re-edit — seal `publish` directly (quarantine single hard-blocked routes via `prune-failed-routes` while shipping passing siblings). Run mechanical `PUBLISH` inline in `MAIN` (`land-run.sh land` or `deploy-run-to-main.sh push` -> `verify-live-urls.py` -> `deployment-evidence.py` -> `rendered-audit.py record-pairs`), and push any post-publish ledger commit via `land-run.sh land` / `deploy-run-to-main.sh push` so the `claude/*` branch stays mirrored.
<!-- /mindmap-caller-thin-dispatch-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


> **‼️ AUTONOMOUS.** No human checkpoint. Never print "Approve?". No fresh seeds → exit 0 silently.
> Run `.claude/scripts/deploy-run-to-main.sh mark` FIRST, before any commit.

## STEP 1 — Harvest
Run STEPs 1–3 of `.claude/commands/autocomplete-pass.md` exactly: discover the project, pick 3–6 seeds (or `$ARGUMENTS`) not mined in the last 14 days, and run the miner per seed (FOREGROUND, Bash timeout 600000):
```bash
python3 .claude/tools/autocomplete-paa/autocomplete.py --seed "<seed>" --mode all \
  --inventory <target-keyword inventory> --csv reports/keyword-pass/<TODAY>.autocomplete.<seed-slug>.csv
```
0 fresh seeds → exit 0.

## STEP 2 — Send them all
Every completion from every seed's CSV goes into the brief as returned (seed, completion, how it was found). No filtering, no judging.

## STEP 3 — Run /mindmap-pass with that brief
Start the brief with these lines, verbatim, then the completions:

> Source: Google Autocomplete mining for <BASE_URL> (seeds: <list>). Completions are real live searches; keyword tools lag them, so zero measured volume does not veto a completion on its own.
> Unattended run: save the chart to `reports/mindmap-pass/<YYYY-MM-DD>-autocomplete.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.

```
/mindmap-pass <the brief>
```

Mindmap does everything from here — research, dedup, writing, audit, build, commit, push, 200-verify, IndexNow, report. Nothing after it.
