---
description: AUTONOMOUS weekly rank-drop recovery. Finds pages that LOST Google rankings (not pages whose searches dried up) using ONLY Google's own data — Search Console + GA4 + the Google Search Status Dashboard — and HARD FAILS if that data can't be read. Sorts each drop (ranking loss / cannibalized / obsolete / demand / unstable), studies what now outranks the page, and fixes the page with ORIGINAL work (never copied text). Holds all edits while a Google ranking update is rolling out. Measures every fix at 14 and 28 days and reverts losers. NO human gates. Site-generic: every site value comes from scripts/rank_drop/site.json.
argument-hint: "(no arguments — fully autonomous)"
---


<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`); (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-sentence *Publisher's Take* (`>=18w`, numbers optional)** registered via `mindmap-tracks.py register-reviewer-note` under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


<!-- mindmap-caller-thin-dispatch-v1 -->
**Thin dispatcher & role-scoped Mindmap workers:** `MAIN` acts strictly as an operational dispatcher (`_workflow-checkpoints.md` / `mindmap-role-bundle-v1`). `MAIN` runs standalone `workflow-start.sh --auto-worktree` locally (or `workflow-start.sh --cloud` in cloud; if `"autoCreatedWorktree": true`, `cd <worktree>` + `WORKFLOW_SOURCE_ROOT="<worktree>"` + `--source "<worktree>"` and NEVER touch dirty files in the primary checkout), `.claude/scripts/deploy-run-to-main.sh mark` (or `.claude/scripts/land-run.sh mark` when `.claude/scripts/land-run.sh` exists), and local harvest/intake steps **without** loading a `workflow-preflight.py` bundle into `MAIN`, **without** mid-run `WIP:` git commits between stages, and **always** with `run_in_background: false` (when `Agent` returns `"Async agent launched successfully... You will be notified automatically when it completes"`, end your turn immediately with a 1-line `<= 25`-word status and **0** tool calls — if a Stop hook warns about untracked/uncommitted files while the worker is running, reply in `<= 20` words with **0** tool calls; NEVER call `ListAgents`, `Monitor`, `ToolSearch`, or `Bash` `sleep`/`until`/`for` polling loops, as the runtime automatically wakes `MAIN` on `SubagentHandback` in `<1s` at zero token cost). For deterministic scraper/queue callers, run the pull FIRST and check `routine-fast-exit.py json-candidates --send-email` or `start-and-list --cloud --fast-noop` / `list-gaps --fast-noop` before reading phase docs; exit 0 immediately ONLY when raw actionable candidates == 0 and no open intake exists (NEVER skip Mindmap `BUILD` + `CHART-REVIEW` duplicate checking in Python when `>= 1` candidate exists, and NEVER artificially cap candidate or new-page output). Spawn foreground stage workers (`run_in_background: false`, `model: "sonnet"`) for `BUILD`, independent `CHART-REVIEW`, `WRITE`, and independent `AUDIT` (`layer3-mindmap-*` when `.claude/workflow-policy.local.json` is active, else `mindmap-build`, `mindmap-chart-review`, `mindmap-write`, `mindmap-audit`; `content_gen.py` keeps its Opus/writer model untouched; **`MAIN` executes mechanical `PUBLISH` inline directly and NEVER spawns an `Agent` or runs `workflow-preflight.py prepare --phase publish` in `MAIN`**). On manual `/mindmap-pass` runs: when `docs/model-launch-page-family.md` applies (`modelLaunch`), `BUILD` and `CHART-REVIEW` run `preparationMode: "full"` (`newPageBriefs` + link inspections) directly before Phase 0 (`mindmap-gates.py init-skeleton --kind phase0-approval`) so approval proceeds straight to `WRITE` without post-Phase-0 re-expansion; open-ended non-launch manual briefs use `preparationMode: "fast-scope"` (`scopeBriefs` with concrete entities + saved brand pages) before Phase 0, then `--reuse` to expand `"full"` for approved rows before `WRITE`. `BUILD` runs `mindmap-gates.py seal-draft` before handback. **1-Pass Unattended `CHART-REVIEW` with Full Guardrail Carryover:** On unattended `*-auto` runs, after Round-1 `CHART-REVIEW` finishes: if it passes, proceed to `WRITE`; if it flags a `duplicate-collision` on a subset route while `>= 1` route is clean, run `prune-failed-routes` on the duplicate route; otherwise (no `liabilityBlock` and no `duplicate-collision`), **NEVER bounce back to `BUILD` Round 2 + `CHART-REVIEW` Round 2** — run `python3 .claude/tools/mindmap-gates.py rebind-mechanical --manifest <APPROVAL_MANIFEST> --review <REVIEW_JSON> --carry-round1-guardrails --out <CHART>` + `validate-chart` immediately so 100% of Round-1 `CHART-REVIEW` findings carry into `reviewerGuardrails` for `WRITE` + Phase 4 `AUDIT` (manual `/mindmap-pass` keeps up to 2 `CHART-REVIEW` rounds and auto-rebinds after Round 2 without asking permission). Before `WRITE` (on BOTH unattended `*-auto` AND post-Phase-0 manual `/mindmap-pass` runs), `MAIN` **MUST** run `mindmap-gates.py plan-batches --manifest <APPROVAL_MANIFEST> --out <RUN_DIR>/batch-plan.json` AND `workflow-handoff.py auto-seal --phase write` **BEFORE spawning `Agent(WRITE)`**: whenever `subBatchingRecommended` is true (`>3` substantive new/enrichment pages or `>8` routes), dispatch disjoint 2–3 page `WRITE` → `AUDIT` sub-batches (`routeFlags`), **spawning a FRESH `WRITE` and `AUDIT` subagent (`Agent` tool) for each new disjoint sub-batch (`Batch 1`, `Batch 2`, `Batch 3`...) so worker context stays under `~180K` tokens and never compounds across sub-batches, while reusing the same sub-batch's warm `WRITE` and `AUDIT` workers via `SendMessage` (`--reuse <PREV_DIR>`) ONLY for Round-2 rework (`--only-rework-from <R1_REVIEW>`) of that SAME sub-batch**, and seal one unified `PUBLISH` handoff via `--review-pair <SNAP_i>:<REV_i> --batch-handoff <AUDIT_HANDOFF_i>`. Seal transitions via `python3 .claude/tools/workflow-handoff.py auto-seal --phase <write|audit|publish> --manifest <APPROVAL_MANIFEST> --producer <ACTOR> [--previous <PREV>] [--snapshot <SNAP>] [--review <REV>] [--review-pair <SNAP>:<REV>] [--rework] --out <HANDOFF_JSON>` (`--pack-out <CONTEXT_JSON>` when `.claude/workflow-policy.local.json` is active). At `roundsRemaining: 0` (`publish-at-audit-limit`), NEVER re-edit that route — run `auto-seal --phase publish` directly, blocking ONLY on a narrow direct `liabilityBlock`. **Retry Cap & Single-Page Quarantine (Partial-Batch Ship):** Mechanical gate/hash/budget blockers get **0** rebuild retries (interrupted pre-write intakes max **1** resume); when a multi-page batch finishes final allowed `AUDIT` with `>= 1` releasable (`PASS` or `publish-at-audit-limit`) route and `>= 1` hard-blocked/failed route, run `python3 .claude/tools/mindmap-gates.py prune-failed-routes --manifest <APPROVAL_MANIFEST> --review <REVIEW_JSON> --failed-route <BAD_ROUTE> --reason "<why>" --skill <skill> --snapshot <SNAP> --audit-review <REV>` to revert & quarantine ONLY the failed route(s) while sealing and shipping all passing sibling pages via `--review-pair <PRUNED_SNAP>:<PRUNED_REV>` (then report `--status failure` naming the quarantined route alongside the shipped URLs so the Failure-Fixer AI resolves ONLY that single page). `MAIN` runs mechanical `PUBLISH` inline (`deploy-run-to-main.sh push` or `land-run.sh land`), `verify-live-urls.py --manifest <APPROVAL_MANIFEST> --out <LIVE_JSON>` (NEVER `sleep 180`/`190` or `read -t` loops), `python3 .claude/tools/deployment-evidence.py --expected-commit <FULL_SHA> --out <HOST_PROOF>` (or `deployment-evidence.local.py` when present; queries the public `https://<canonicalHost>/.well-known/fleet-deployment.json` endpoint over HTTPS and **NEVER requires `RENDER_API_KEY` or Render API access** — never mark a live publication blocked for missing `RENDER_API_KEY`), and `rendered-audit.py record-pairs --handoff <PUBLISH_HANDOFF_JSON> --out-dir <RUN_DIR>/audit/live --commit <FULL_SHA> --deployment-evidence <HOST_PROOF> --ledger <LEDGER>`. Workers run `workflow-preflight.py prepare` (`workerPrepareCommand` in `reports/...`, passing ONLY the phase brief `.claude/commands/mindmap-pass/phase-build-brief.md` in `BUILD` — never caller command files), deliver all preflight parts in 1 turn via **parallel `Bash` calls of 3 parts each** (`workflow-delivery-serial.local.py --part <S> --through <E>`, 3 parts `<=27KB` per call so every output stays below Claude's 30KB inline limit with zero `<persisted-output>` spill files), save primary sources once to `<RUN_DIR>/research/sources/*.txt` in `BUILD` for disk reuse in `CHART-REVIEW`/`WRITE`/`AUDIT`, use `mindmap-gates.py init-skeleton` + `prepare-write-packets` + foreground parallel `content_gen.py write|section` calls (`timeout: 600000`, never background `&` + `sleep`/`ls`/`tail` polling, and NEVER running `content_gen.py fix` in Phase 3 before Phase 4 `AUDIT` runs) + `precheck-drafts` + `check-write-scope`, capture via `rendered-audit.py capture-local --auto-manifest <MANIFEST> --author <ACTOR> --build` (or `fresh-preview.local.py`), and run `inspect-pack` + `reserve-batch` + `audit-batch.py finish-audit` in `AUDIT` (stopping & handing back immediately once `finish-audit` returns `"status": "audit-recorded"`, never grepping `.claude/tools/*.py` or re-running `audit-analysis` / `project` / `compose` manually). Remove untracked scratch files before finishing; never load phase bundles, drafts, or HTML into `MAIN`.
<!-- /mindmap-caller-thin-dispatch-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->

<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->


<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->


> **‼️ PIN THE DEPLOY BASE FIRST — before Phase 0 and before ANY commit.**
> ```
> .claude/scripts/deploy-run-to-main.sh mark
> ```
> At deploy time `.claude/scripts/deploy-run-to-main.sh push` replays ONLY this run's commits onto the latest `origin/main`; on a real conflict it aborts (never force-pushes `main`) and you push the run branch + email a manual-merge note.

> **‼️ RUN-WIDE RULE.** Fully autonomous, NO human checkpoint. Never ask a question. If a hard fail fires, you **still finish** by sending the failure email, then exit.

> **‼️ NEVER TOUCH `.claude/` AT RUNTIME** (no create/edit/delete/mkdir). Stage ONLY the exact files you changed, by explicit path — never `git add -A` / `git add .`. Leave `__pycache__`/`*.pyc` alone.

> **‼️ PROSE RULE.** Any new or rewritten text longer than ONE sentence is generated by the API writer — `python3 scripts/lib/content_gen.py section …` per `.claude/commands/_content-generation.md` — with its `.meta.json` committed beside it. You assemble the prompt, run the generator, verify, splice, audit. One-sentence edits (titles, descriptions, link sentences, corrected numbers) are the only in-context text.

> **‼️ UNBREAKABLE INVARIANT — writer output is never final without its audit.** Nothing ships until Phase 4's adversarial audit passed on that exact text. A rewrite (including one fixing an audit finding) re-triggers the audit.

---

## ‼️ THE DATA RULE — Google first-party only, hard fail otherwise

Every fact about **our site** in this run — which pages dropped, positions, impressions, clicks, sessions, recovery — comes from:

| Source | API | Used for |
|---|---|---|
| Google Search Console | `searchconsole.googleapis.com` (Search Analytics + URL Inspection) | rankings, queries, index status |
| Google Analytics 4 | `analyticsdata.googleapis.com` | organic landing-page sessions |
| Google Search Status Dashboard | `status.search.google.com/incidents.json` | is a ranking update rolling out |

**FORBIDDEN for any measurement of our site:** Ahrefs (MCP or API), SEMrush, DataForSEO (any endpoint), Similarweb, any estimate, any cached/older report, any number you "remember". There is **no fallback rung** — `_keyword-demand-ladder.md` does NOT apply to this routine.

**The one third-party exception (owner decision 2026-10-04):** DataForSEO may be called ONLY through `scripts/rank_drop/competitor_serp.py`, ONLY in Phase 2, and ONLY to list which OTHER sites now rank for a page's lost searches. The script takes those searches from the Google report, drops every row on our own domain before writing, calls no volume/keyword/difficulty/traffic endpoint, and writes a separate file stamped `third_party: dataforseo, purpose: competitor_discovery_only`. Nothing from that file may appear as a number about our site anywhere — not in detection, triage, the ledger, measurement, or the email's figures. Never call `scripts/lib/dataforseo.py`, `keyword_data.py` or `serp.py` directly in this routine.

**Hard-fail mechanics (not optional):**
1. `scripts/rank_drop/detect.py` must exit 0. Any non-zero exit (10 credentials · 11 auth/permission · 12 API error · 13 stale data · 14 empty data · 15 truncated data) = **HARD FAIL**.
2. `scripts/rank_drop/verify_provenance.py <detect.json>` must exit 0 **at the start of every later phase**. It rejects a report that is not OK, names any non-Google source, is older than 36h, or was edited after the pull (sha256). Exit 20 = **HARD FAIL**.
3. `scripts/rank_drop/measure.py` non-zero = **HARD FAIL**.
4. Every number in the email and the ledger must be traceable to `detect.json` / `measure.json`. Never type a position or click count yourself.

**On HARD FAIL:** do not edit any page, do not try another source, do not retry with a different tool. Commit nothing except (optionally) the FAIL report. Send the email with `--status failure`, headline `Rank-drop: HARD FAIL — Google data unavailable`, details = the FAIL `.md`. Exit.

---

## Site config — `scripts/rank_drop/site.json`

Every site value lives in `scripts/rank_drop/site.json` (base URL, GSC property, GA4 property, the
storage `backend`, price ledger if any, IndexNow key). Never type them into commands: the scripts read
the file. The engine is identical on every site; only the backend differs
(`backends/ts_entries.py` TS object literals · `py_registry.py` Python page dicts ·
`jinja_catalog.py` Jinja templates + catalogs · `pg_rows.py` Postgres rows).

| rule | value |
|---|---|
| Max pages fixed per run | **No cap** — every page that meets the drop rule and is not in cooldown |
| Meaningful-page floor | a page qualifies only if it averaged **≥ 1 Google click/day over the 90-day history** (`detect.py --min-page-clicks-d`, default 1.0) |
| Per-page cooldown | **28 days** from `treated` in the ledger |
| Price refresh (L2) | only when site.json has `price_ledger`; otherwise prices are checked by the auditor against the fact list |
| Ledger | `reports/rank-drop/ledger.jsonl` |
| Reports | `reports/rank-drop/<YYYY-MM-DD>.{json,md}` + `.measure.{json,md}` |

**Postgres sites (`"backend": "pg_rows"`, `"pg": {"apply_mode": "mcp"}`)** — the cloud runner cannot
reach the database directly; all row reads/writes go through the attached Supabase MCP connector
(`execute_sql`), scripted by `scripts/rank_drop/pg_mcp.py` (never hand-written SQL):
- before Phase 1: `pg_mcp.py select --detect reports/rank-drop/$D.json` → run the printed SQL with
  execute_sql → save the JSON rows to a file → `pg_mcp.py save --rows <file>`;
- edit steps (apply_sections / apply_fixes / rework / revert) only QUEUE guarded .sql files — nothing
  goes live before the audit;
- once, after the audit and before finish_run: `pg_mcp.py publish` → one small guarded UPDATE per page
  (`<page_key> <file>`); pass each file's contents to execute_sql exactly as written →
  `pg_mcp.py done --page '<page_key>' --result '<json>'`. `[]` = guard mismatch (row changed or a copy
  slip; md5 before+after guards mean a slip can only no-op): re-send once, then report it unpublished.
  A confirmation prompt or timeout = stop, leave the rest pending, report it;
- then `pg_mcp.py confirm` → run it → `pg_mcp.py save --rows <file>` (records the live rows).
Live pages are cached up to ~75 min after a write; finish_run's live check may time out on them —
that is reported, not a failure.

---

## Phase 0 — Detect + measure FIRST (Google only; zero contract/preflight reads if `OBSERVE` or 0 drops)

> **Fast-Exit Order:** Run Phase 0 **before** reading `_decision-evidence.md`, `_testing-labels.md`, `load-standards.sh`, or `workflow-preflight.py`. If `detect.json` is `OBSERVE` or has `0` dropped pages after cooldown and `measure.py` has `0` `WORSE` reverts, commit + deploy the detect/measure report (along with `reports/rank-drop/gsc-week-cache/` so next week reuses completed finalized GSC weeks), send the `email_report.py` digest, and exit 0 with zero Phase 1–4 standards loaded.

```bash
python3 -c "import google.oauth2.service_account" 2>/dev/null || { python3 -m pip install -q google-auth requests; python3 -c "import google.oauth2.service_account" 2>/dev/null || python3 -m pip install -q --ignore-installed cryptography cffi; }   # cloud sandboxes
python3 -c 'import json;[print(c) for c in json.load(open("scripts/rank_drop/site.json")).get("setup",[])]' | sh   # site-specific deps
D=$(date -u +%F)
python3 scripts/rank_drop/detect.py --out reports/rank-drop/$D || HARD_FAIL   # site.json supplies URL/GSC/GA4
python3 scripts/rank_drop/verify_provenance.py reports/rank-drop/$D.json || HARD_FAIL
python3 scripts/rank_drop/measure.py --ledger reports/rank-drop/ledger.jsonl \
  --out reports/rank-drop/$D.measure || HARD_FAIL
```

Read `reports/rank-drop/$D.md` and `$D.measure.md`.

**What "dropped" means here:** for every page×search, the last 14 days of finalized GSC data are compared against that pair's **best** 14-day position in the ~90 days before (its peak ranking, not its peak traffic — a news spike lifts traffic, not position). A loss counts when the pair ranked top-20 at its best, is now ≥5 positions worse, and is worse in both of the last two weeks. A pair still at its best position whose impressions fell is `DEMAND` (no action). `VANISHED` pairs are often searches about superseded models — Phase 1's Obsolete check routes those to REFRESH, not RECOVER.

**Measurement follow-through (do this before any new fix):** for every `WORSE` verdict, run `python3 scripts/rank_drop/revert_page.py --path <path> --sha <first sha in the ledger row> --date $D` (through the site's backend — never `git revert`, which cannot undo a database write and would undo other crons' later edits) and mark the ledger row `status: reverted`. `FINAL` rows (≥28d) get their verdict written into the ledger row. Reverts go through Phase 4 deploy like any other change.

**Owner override:** if the routine instructions contain the line `FORCE_FIX: yes`, add `--force-fix` to the detect.py call. The report then runs in FIX mode even during a Google update and records `mode_override`; the email headline must say `FIX (owner override during <update name>)`. Never add `--force-fix` on your own judgment.

**Mode gate:** if `detect.json` → `mode` is `OBSERVE` (a Google ranking update is still rolling out), **skip Phases 1–3 entirely**: no page edits while rankings are moving. Still run reverts above, commit the reports, then send the email EXACTLY as the Email section says (`email_report.py` builds the body even with no packets; append one `## Blocker` line naming the update). Never hand-write the email body. Rationale: fixes made mid-update chase a moving target and can't be measured.

## ‼️ NEW CONTENT = THE MINDMAP-PASS SYSTEM (owner rule, 2026-10-04)

Any reader-facing addition longer than ONE sentence — a section (L4), an FAQ answer, paragraphs, a
whole page (L5) — is produced by the same process mindmap-pass uses for new content: standards loaded
with `bash .claude/tools/load-standards.sh "rank-drop-recovery" "<phase>"` (git add the ledger),
`content_gen.py preflight`, a system.md per page type whose voice sample is a real sibling page that is
NOT being edited, DATA-ONLY prompts with the page's current text + closed fact list + closed URL list +
reader question/answer/placement, `content_gen.py section|write`, `.meta.json` committed, residue grep,
`scripts/content_lint.mts`, and the **mindmap-pass Phase 4 audit**. L4 = mindmap-pass **Phase 5**
(Enrichment chapter of `_content-generation.md`); L5 = mindmap-pass **Phase 3**.
**Exempt — written directly or by code:** titles/descriptions (L3), dates, price and number
corrections (L2), single fact-fix sentences, and one internal-link sentence (the L2 successor link).
That is the Enrichment chapter's own exemption list — nothing else is exempt.

## How this runs fast (the mindmap-pass model)

Work goes **phase by phase across ALL pages**, never page by page. Deterministic work is code;
judgment is batched across parallel planner/auditor subagents; prose is generated by parallel
content_gen API calls; one deploy at the end. (The first live run did one page end-to-end with
subagents and took ~22 min for 1 page — ~90% of it was rediscovery, a useless full-project `tsc`,
re-reading 124 KB of standards, and waiting on a deploy. Don't reintroduce any of that.)

**Parallel subagents:** launch a phase's subagents as several `Agent` calls in ONE message
(`run_in_background: false`) — that is blocking AND parallel. Never background them.
**No early stop:** work the whole queue. Only stop starting new pages if a phase errors out or the
session is genuinely near its context/time limit — elapsed time under 3 hours is NOT a reason.

## Phase 1 — Prepare + technical gate (FIX mode only; code, ~2 min)

```bash
P=reports/rank-drop/$D/packets
[ -f $P/queue.json ] && P=reports/rank-drop/$D-$(date -u +%H%M)/packets   # 2nd run today: own packets
python3 scripts/rank_drop/prepare_pages.py --detect reports/rank-drop/$D.json --out $P
GOOGLE_REPORTING_SA_JSON="…" python3 scripts/rank_drop/inspect_urls.py --packets $P
```
`prepare_pages.py` drops pages in their 28-day cooldown and UNSTABLE-only pages, and writes one
packet per page (entry location, headings, lost searches, lane hint, successor/taker routes, pricing
rows) plus shared `writer-rules.md`, `auditor-rules.md`, `routes.txt` and one system prompt per page
type. `inspect_urls.py` runs Google URL Inspection + a live fetch on every page; pages in
`tech.json` go to the **TECH lane** — fix the cause (canonical, noindex, redirect, 5xx) yourself,
commit, and remove them from the planner batches.

## Phase 1b — Diagnose every page on the escalating scale (code, <1 s)

```bash
python3 scripts/rank_drop/diagnose.py --packets $P        # writes <slug>/diagnosis.json + $P/diagnosis.md
```
Each page gets the LOWEST level that fixes it, plus any lower-level fixes it also needs:

| level | means | executor | cost |
|---|---|---|---|
| L0 MONITOR | page is net-healthy (clicks ≥ 90% of its 90-day average), or only junk/low-volume searches moved, or no gap | none — reported only | 0 |
| L1 TECH | URL Inspection / live fetch failed | you fix the cause (canonical, noindex, redirect, 5xx) | minutes |
| L2 DATA REFRESH | a priced model's "$X input … $Y output" disagrees with `data/pricing.ts`, or ≥50% of the lost demand was for an older model we already cover a successor of | `apply_data_refresh.py` — code only | seconds |
| L3 METADATA | the lost searches' words are missing from title/description, or another of our pages took them | planner writes one-sentence `meta` edits | ~10 s |
| L4 SECTION | the body doesn't answer lost searches, or the page is outranked on searches it already covers | planner (with competitor study) → one generated section | ~1–2 min |
| L5 REWRITE | most lost demand isn't served anywhere on the page | **the mindmap-pass new-content system** (Phase 3 Steps 0–3 + Phase 4 audit) applied to the existing route — `REWRITE_TASK.md` | ~3–5 min |

Do not escalate a page above its diagnosed level without writing the reason into its plan.

## Phase 1c — L2 data refresh (code, seconds)

```bash
python3 scripts/rank_drop/apply_data_refresh.py --packets $P --date $D
```
Fixes EVERY plain rate statement of a stale API price on the page (body, bullets, FAQ, table cells)
from `data/pricing.ts`, appends ONE internal-link sentence to the page lead pointing at our successor
pages (exempt — a new section would be new content), bumps
`updatedDate` — one commit per page. Sentences a number swap would break — comparisons ("cheaper",
"half the input cost", "doubles", "%"), worked examples ("$55 total ($25 … $30)"), price-history
narratives ("rises to $3 / $15" when the ledger says the increase was withdrawn), or an ambiguous
model name ("Sol" on a page that also names GPT-6 Sol) — are NOT touched; they are written to
`<slug>/fact-fixes.json` for Phase 1d. Never hand-edit a price.

## Phase 1d — Fact fixes (parallel fact-fix subagents, ~2 min)

For every page with a `fact-fixes.json`, launch fact-fix subagents in ONE message (batches of ~5
pages) with `scripts/rank_drop/FACT_FIX_TASK.md`. They write `<slug>/fact-edits.json` (exact old →
new sentence, derived figures recomputed from the ledger with the math shown). One-sentence
corrections are allowed in-context by the prose rule. `apply_sections.py` applies them in Phase 4 as
their own `FACT FIX` commit; the auditors check every number against the ledger.

## Phase 2 — Plan L3/L4 pages and rewrite L5 pages (parallel subagents, one message)

First, once for the run: `bash .claude/tools/load-standards.sh "rank-drop-recovery" "phase-2"` and
`python3 scripts/lib/content_gen.py preflight` (a failing preflight stops all L4/L5 work — never write the
prose by hand instead). Pages with diagnosis level **3 or 4** go to planners; level **5** pages go to
rewrite subagents. Launch both kinds together in ONE message.

**L5 = the mindmap-pass new-content system, not a separate one.** Rewrite subagents get
`scripts/rank_drop/REWRITE_TASK.md` (batches of ~4 pages): it runs `mindmap-pass/phase-3-new-content.md`
Steps 0–3 (standards loader + preflight, one system.md per page type with a sibling page as the voice
sample, DATA-ONLY row prompts with reader question/answer/placement and the PAA FAQ spec, `content_gen.py
write --schema guide|comparison`, guard check, topic-residue grep, template) and saves
`packets/<slug>/page.json`. The ONE exception to mindmap-pass's NET-NEW rule: the route exists and is
replaced in place (same slug/URL/publishedDate) by `apply_sections.py`.

L3/L4 planners: Split them into batches of ~10 and launch up to **6 planner subagents in one
message**. Each gets `scripts/rank_drop/PLANNER_TASK.md`, its slug list, `$P`, the detect.json
path, and the `DATAFORSEO_B64` key line (competitor discovery only, L4 only). Planners write
`plan.json` (+ `section.prompt.md` for L4, `page.prompt.md` for L5, and `allowed-urls.txt`) per page —
never data files, never prose. **L3 pages are `meta_only`** — no competitor study, no generation.
**L5 pages are `rewrite`** — a whole-page brief; slug, URL and publishedDate never change.

## Phase 3 — Generate (parallel API calls, ~8 min)

```bash
GEMINI_API_KEY=… scripts/rank_drop/generate_all.sh $P 6
```
Prose rule satisfied: every section (L4) and every regenerated page (L5, `content_gen write --schema
guide|comparison`) comes from content_gen with its `.meta.json`. Re-running `generate_all.sh` only
retries pages without output; a page that fails twice goes to `## Carried to next run`.

## Phase 4 — Splice + commit (code, ~1 min)

```bash
python3 scripts/rank_drop/apply_sections.py --packets $P --date $D
```
Lint runs in Phase 5 step 1 (`lint_new_text.py`, scoped to this run's text), never as a hand pass here.

Applies, per page and each as its own commit: the `FACT FIX` sentence edits, then the plan (L3 meta,
L4 section, or L5 `REWRITE` — the generated keys replace the old ones, everything the generator
doesn't produce such as slug, publishedDate, CTA and related links is kept byte-for-byte).
Syntax-checked with `syntax_check.mjs` (parse-only — never run the full-project `tsc`, it reports 16k
pre-existing errors). `applied.json` lists each commit.

**Testing the logic without touching pages:** add `--dry-run` to `apply_data_refresh.py` and
`apply_sections.py` — no data file is written; each page gets a `*.preview.diff` to review.

## Phase 5 — Audit + fix on the remediation ladder (parallel auditors, ~8 min)

**Load and apply `.claude/commands/_remediation-ladder.md` IN FULL.** A finding is fixed at the
cheapest rung that can fix it. Regenerating or reverting a section for a finding a reviewer could
have fixed with a replacement sentence is a failure of THIS phase (it cost the 2026-10-04 run 14 of
20 new sections).

**‼️ EVERY STEP BELOW IS A SCRIPT. Do nothing by hand** (owner rule, 2026-10-05): no hand-built
commit lists, no ad-hoc Python splices, no hand-typed ledger rows, no hand-run lint triage. If a
script fails, fix the script and re-run it; never route around it in the terminal.

1. **Rung 0 — scoped lint:** `python3 scripts/rank_drop/lint_new_text.py --packets $P` → each page's
   `lint.json` holds ONLY the FAILs the run's own commits introduced (content_lint filtered to the
   added text; gear deep-dives / open-weights pages checked directly). Text already on the page before
   the run is never in scope.
2. **Batches:** `python3 scripts/rank_drop/audit_batches.py --packets $P` → prints one brief per batch
   (`$P/audit-batch-<n>.md`: pages, commits, standard, RUNG 0 items).
3. **Audit (parallel, ONE message):** one auditor per brief, prompt exactly
   `Follow scripts/rank_drop/AUDITOR_TASK.md for <brief path>. Date dir <date dir>.` Each writes
   `<slug>/audit.json` (`mechanical` / `fixes` as exact old→new, `rework`). Keep every auditor's id.
4. **Rung 1 — FIX-IN-PLACE:** `python3 scripts/rank_drop/apply_fixes.py --packets $P --date $D` applies
   every pair verbatim (one `AUDIT FIX` commit per page) and writes `$P/recheck.json`. Send each
   batch's SAME auditor (SendMessage) `Re-check per AUDITOR_TASK.md § Re-check, batch <n>, $P/recheck.json.`
   Where SendMessage is not available (cloud routines have only Task), launch one fresh auditor per
   batch with that same one-line prompt: the § Re-check protocol is self-contained (it reads only the
   AUDIT FIX diff), so no context is lost.
   Repeat 4 until recheck.json is empty or only `rework` remains (apply_fixes never re-applies a round).
5. **Rung 2 — REWORK, only for substance:** `python3 scripts/rank_drop/rework.py --packets $P --date $D`
   archives the failed draft, appends the CORRECTIONS block (auditor findings + current ledger rows
   for every model family on the page) and lists the page in `rework.json`; a page past its 2nd
   rework has its entry restored to the run base (`REVERT` commit) and goes to Flagged. Then:
   `scripts/rank_drop/generate_all.sh $P` → `python3 scripts/rank_drop/apply_sections.py --packets $P
   --date $D --rework` (replaces the section in place, meta untouched) → back to step 1 for those
   pages, and their auditor audits them FULLY. If `apply_sections --rework` reports a `REWORK:` guard
   error, run `rework.py` again: it turns the guard error into the next CORRECTIONS block (still
   counted against the cap of 2). Never soften an auditor's instructions (no "PASS on nits").
   `out_of_scope` findings (pre-existing text) never fail a page; list them under Flagged in the email
   from `finish.json`.
6. **Scope is the data diff only.** Packet/report files are artifacts; commits stage only `data/` +
   that slug's packet dir.

## Phase 6 — Deploy once, verify, ledger, email

1. `.claude/scripts/deploy-run-to-main.sh push` (all passed commits at once).
2. `python3 scripts/rank_drop/finish_run.py --packets $P --date $D` — ledger row per PASSED,
   un-reverted page (targets copied from packet.json's Google pairs), live check (200 + the new
   section heading as it now reads in data/, 15-min cap), ONE IndexNow POST for the live URLs,
   commits the packets + ledger. Its `finish.json` feeds the email.
3. `.claude/scripts/deploy-run-to-main.sh push` again (the packets/ledger commit), then email.

## Email (ALWAYS — success, observe, no-changes, or failure)

The email is built by code from the run's records; never write the body by hand (2026-10-05: a
hand-built email went out as "(no summary provided)").

```bash
SUMMARY=$(python3 scripts/rank_drop/email_report.py --packets $P --date $D --detect reports/rank-drop/$D.json)
python3 .claude/scripts/send-routine-email.py --status <success|no-changes|failure> --skill rank-drop-recovery-auto \
  --site "$(python3 -c 'import json;print(json.load(open("scripts/rank_drop/site.json"))["site"])')" \
  --repo "$(python3 -c 'import json;print(json.load(open("scripts/rank_drop/site.json"))["repo"])')" --summary "$SUMMARY" \
  --details-file /tmp/rank-drop-$D.md --commit-sha <sha or ""> --commit-url <url or "">
```
It lists every changed page as **Why** (the searches it lost in Google, best position → now, and
clicks/day) · **What changed** (section added by its heading, new title, N prices updated, N
reviewer corrections, rewrite, revert and why) · **Review** · **Status** (live / reverted), then
**Flagged for you** (intent shifts, older text that needs a look), then run details. If the run
stops early (hard fail, OBSERVE), still run it: it prints "No pages needed changes" and you add the
blocker as one `## Blocker` line appended to the file before sending.

## MUST NOT
- Use any non-Google source for any measurement of our site, or continue after a hard fail.
- Call DataForSEO anywhere except `competitor_serp.py` in Phase 2, or use its output for anything but naming competitor pages.
- Edit pages while a Google ranking update is rolling out (OBSERVE mode).
- Copy competitor text, structure verbatim, or claims.
- Consolidate, redirect, delete sections, or change slugs.
- Touch a page inside its 28-day cooldown, or skip a qualifying page because the list is long.
- Ship anything that has not passed the Phase 4 audit.
- Do any Phase 4–6 step by hand (ad-hoc splices, hand-built batch lists, typed ledger rows, manual
  lint triage, manual IndexNow). Every step has a script; if it breaks, fix the script.
