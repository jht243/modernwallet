
<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->


<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->

# Phase 5 — Publish (all three lanes, one commit)

<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`); (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-sentence *Publisher's Take* (`>=18w`, numbers optional)** registered via `mindmap-tracks.py register-reviewer-note` under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


Mindmap (Phase 4c) has already written and audited everything this run ships. This phase only publishes: build check, ledgers, one commit, deploy, 200-verify, IndexNow, digest. It writes no prose. (Monetization check, content standard and the finance/YMYL guardrails are applied inside mindmap's phase-3 / phase-5-body / phase-4-audit.)

## 1. Sitemap + build check
The sitemap is build-generated by `@astrojs/sitemap` from the routes (filtered by `src/data/noindex.ts`) — do NOT hand-edit it. Run `npm run build` (prebuild search index → `astro build` → entity links → bundle-size gate); it doubles as the typecheck. Mechanical fixes only, otherwise revert the offending page (flagged in the digest, "build revert"). `dist/` is gitignored — never commit built output; the host builds from source on deploy.

## 2. Ledger writes (before the commit, so they ship in it)
- `reports/trend-pass/ledger.md`: one row per chart row mindmap touched this run — **KEPT** (built + shipped) or **DROPPED** (mindmap's reason: exists, winner protection, weak demand, SERP locked, metadata/redirect row, non-article, non-groundable YMYL fact, failed audit, build revert). Tag every row with its source (`trend` / `coverage` / `top-10`). **Exception:** an **over-cap** row is NOT written here — it stays eligible next run. There is no DEFERRED status.
  Use **HELD** (not DROPPED) for any row blocked only because a YMYL fact source was unreachable or not yet supplied — it re-competes next run (Phase 4c ledger statuses).
- `reports/trend-pass/trends.md`: **only if a NEW trend fired this run.** The trend row was already added in Phase 1 (status `MINED`) — fill in its "Coverage / pointers" with the pages shipped; the trend is now permanently caught. **On a run with no new trend, do NOT touch `trends.md`.**
- Save the run report `reports/trend-pass/<YYYY-MM-DD>.md` (trend verdict, classification tables, matrix, research pack path, mindmap chart path `reports/mindmap-pass/<YYYY-MM-DD>-trend-lane-c.md`, row outcomes).

## 3. Stale-base check → commit → push (concurrent-cron clobber hazard)
Other crons commit to `main` mid-run. Stage ONLY this run's files by explicit pathspec (never `git add -A`), then:
```bash
git fetch origin && git status
git diff --cached HEAD --numstat   # after staging: NO deletions you didn't make
```
Any staged deletion of a file you didn't touch = stale base — fix before committing. Then a single commit — name the driver of the run:
`trend-pass-auto <date>: <trend theme | coverage gap | mindmap> — N new pages (T from trend / C from query check / K from top-10), M enrichments (cap 25)`, then push per the trigger (publish-to-main): `git fetch origin main && git rebase origin/main && git push origin HEAD:main`. This repo auto-deploys from `main`. Never force-push `main`.

## 4. Verify 200s + IndexNow
After the deploy settles (poll the live site, allow a few minutes), `curl -s -o /dev/null -w "%{http_code}"` every new URL — all must be 200 before IndexNow. Submit new + enriched URLs to IndexNow (fallback key block in the orchestrator). Non-200s: report in the digest, skip them from IndexNow, do NOT roll back the run.

## 5. Digest
Assemble the details file and send per the orchestrator's Email section.
