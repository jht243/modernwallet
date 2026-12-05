---
description: AUTONOMOUS weekly tool-usage pass for ONE fleet site. Reads which of this site's tools real visitors used (our own tracking, the same data as the fleet tool-usage dashboard), becomes the person using each one, and runs /mindmap-pass on what that person needs — (1) fixes to the tool they used, (2) the next tools they'd want, built for real (max 3 per run), (3) what they'd buy for their result, placed in the tool as affiliate picks. Usage in, better + new + monetized tools out. NO human gates. One copy of this file lives in each fleet repo that runs it; the site comes from the routine prompt.
argument-hint: "(no arguments; TOOL_SITE and BASE_URL come from the routine prompt)"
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
> **⚡ TURN-1 TOOL-USAGE FAST-EXIT, PURE-STDLIB PNG CHECK & SONNET RANGE DISPATCH (2026-11-16):**
> 1. Run `site_tool_usage.py` + STEP 2's cooldown/ledger filter **BEFORE** reading `_decision-evidence.md`, `_testing-labels.md`, or installing Playwright. When `0` tools survive into `picked.json`, run `python3 .claude/tools/routine-fast-exit.py json-candidates --skill tool-usage-mindmap-auto --site <BASE_URL> --input reports/tool-usage-pass/<DATE>/picked.json --post-collector` and **STOP immediately in that turn** (`collectorPosted: true`).
> 2. `.claude/tools/gsc-search-analytics/gsc_search_analytics.py` auto-installs `google-auth` + `requests` silently (`--break-system-packages`) — never run `pip install` manually. To check PNG screenshot dimensions in STEP 2, use pure stdlib `struct.unpack('>II', open(p, 'rb').read(24)[16:24])` (NEVER import `PIL`/`Pillow`, which fails on Debian C-extensions). Always pass `timeout: 600000` on foreground Playwright, build, and `content_gen.py` commands so `.claude/tools/no-background-agents.sh` never blocks.
> 3. In STEP 3 (`/mindmap-pass`), `MAIN` acts strictly as a thin dispatcher: spawn fresh `model: "sonnet"` `mindmap-build`, `mindmap-chart-review`, `mindmap-write`, and `mindmap-audit` stage workers, deliver preflight in 6–8 parallel 3-part `--through` range calls per turn (`18–24` parts/turn), and end your turn immediately when an async `Agent` launches (zero `sleep` polling loops).
<!-- /turn1-telemetry-opt-v1 -->


> **‼️ PROSE RULE FOR THIS RUN — READ BEFORE ANY PHASE FILE.** Every page this run creates and
> every enrichment longer than ONE sentence (intro, how-to, FAQ, explanation sections) is
> generated by the API writer — `python3 scripts/lib/content_gen.py write|section` per
> `.claude/commands/_content-generation.md` — and its `.meta.json` is committed beside the draft.
> You do not write page prose yourself. Tool CODE (components, logic, labels, button text) is
> yours to write; one-sentence edits (titles, descriptions, link sentences, UI labels) are too.

# /tool-usage-mindmap-auto — used tools → better tools + the next tools

<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`); (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-sentence *Publisher's Take* (`>=18w`, numbers optional)** registered via `mindmap-tracks.py register-reviewer-note` under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


<!-- mindmap-caller-thin-dispatch-v1 -->
**Thin dispatcher & role-scoped Mindmap workers:** `MAIN` acts strictly as an operational dispatcher (`_workflow-checkpoints.md` / `mindmap-role-bundle-v1`). `MAIN` runs standalone `workflow-start.sh --auto-worktree` locally (or `workflow-start.sh --cloud` in cloud; if `"autoCreatedWorktree": true`, `cd <worktree>` + `WORKFLOW_SOURCE_ROOT="<worktree>"` + `--source "<worktree>"` and NEVER touch dirty files in the primary checkout), `.claude/scripts/deploy-run-to-main.sh mark` (or `.claude/scripts/land-run.sh mark` when `.claude/scripts/land-run.sh` exists), and local harvest/intake steps **without** loading a `workflow-preflight.py` bundle into `MAIN`, **without** mid-run `WIP:` git commits between stages, and **always** with `run_in_background: false` (when `Agent` returns `"Async agent launched successfully... You will be notified automatically when it completes"`, end your turn immediately with a 1-line `<= 25`-word status and **0** tool calls — if a Stop hook warns about untracked/uncommitted files while the worker is running, reply in `<= 20` words with **0** tool calls; NEVER call `ListAgents`, `Monitor`, `ToolSearch`, or `Bash` `sleep`/`until`/`for` polling loops, as the runtime automatically wakes `MAIN` on `SubagentHandback` in `<1s` at zero token cost). For deterministic scraper/queue callers, run the pull FIRST and check `routine-fast-exit.py json-candidates --send-email` or `start-and-list --cloud --fast-noop` / `list-gaps --fast-noop` before reading phase docs; exit 0 immediately ONLY when raw actionable candidates == 0 and no open intake exists (NEVER skip Mindmap `BUILD` + `CHART-REVIEW` duplicate checking in Python when `>= 1` candidate exists, and NEVER artificially cap candidate or new-page output). Spawn foreground stage workers (`run_in_background: false`, `model: "sonnet"`) for `BUILD`, independent `CHART-REVIEW`, `WRITE`, and independent `AUDIT` (`layer3-mindmap-*` when `.claude/workflow-policy.local.json` is active, else `mindmap-build`, `mindmap-chart-review`, `mindmap-write`, `mindmap-audit`; `content_gen.py` keeps its Opus/writer model untouched; **`MAIN` executes mechanical `PUBLISH` inline directly and NEVER spawns an `Agent` or runs `workflow-preflight.py prepare --phase publish` in `MAIN`**). On manual `/mindmap-pass` runs: when `docs/model-launch-page-family.md` applies (`modelLaunch`), `BUILD` and `CHART-REVIEW` run `preparationMode: "full"` (`newPageBriefs` + link inspections) directly before Phase 0 (`mindmap-gates.py init-skeleton --kind phase0-approval`) so approval proceeds straight to `WRITE` without post-Phase-0 re-expansion; open-ended non-launch manual briefs use `preparationMode: "fast-scope"` (`scopeBriefs` with concrete entities + saved brand pages) before Phase 0, then `--reuse` to expand `"full"` for approved rows before `WRITE`. `BUILD` runs `mindmap-gates.py seal-draft` before handback. **1-Pass Unattended `CHART-REVIEW` with Full Guardrail Carryover:** On unattended `*-auto` runs, after Round-1 `CHART-REVIEW` finishes: if it passes, proceed to `WRITE`; if it flags a `duplicate-collision` on a subset route while `>= 1` route is clean, run `prune-failed-routes` on the duplicate route; otherwise (no `liabilityBlock` and no `duplicate-collision`), **NEVER bounce back to `BUILD` Round 2 + `CHART-REVIEW` Round 2** — run `python3 .claude/tools/mindmap-gates.py rebind-mechanical --manifest <APPROVAL_MANIFEST> --review <REVIEW_JSON> --carry-round1-guardrails --out <CHART>` + `validate-chart` immediately so 100% of Round-1 `CHART-REVIEW` findings carry into `reviewerGuardrails` for `WRITE` + Phase 4 `AUDIT` (manual `/mindmap-pass` keeps up to 2 `CHART-REVIEW` rounds and auto-rebinds after Round 2 without asking permission). Before `WRITE` (on BOTH unattended `*-auto` AND post-Phase-0 manual `/mindmap-pass` runs), `MAIN` **MUST** run `mindmap-gates.py plan-batches --manifest <APPROVAL_MANIFEST> --out <RUN_DIR>/batch-plan.json` AND `workflow-handoff.py auto-seal --phase write` **BEFORE spawning `Agent(WRITE)`**: whenever `subBatchingRecommended` is true (`>3` substantive new/enrichment pages or `>8` routes), dispatch disjoint 2–3 page `WRITE` → `AUDIT` sub-batches (`routeFlags`), **spawning a FRESH `WRITE` and `AUDIT` subagent (`Agent` tool) for each new disjoint sub-batch (`Batch 1`, `Batch 2`, `Batch 3`...) so worker context stays under `~180K` tokens and never compounds across sub-batches, while reusing the same sub-batch's warm `WRITE` and `AUDIT` workers via `SendMessage` (`--reuse <PREV_DIR>`) ONLY for Round-2 rework (`--only-rework-from <R1_REVIEW>`) of that SAME sub-batch**, and seal one unified `PUBLISH` handoff via `--review-pair <SNAP_i>:<REV_i> --batch-handoff <AUDIT_HANDOFF_i>`. Seal transitions via `python3 .claude/tools/workflow-handoff.py auto-seal --phase <write|audit|publish> --manifest <APPROVAL_MANIFEST> --producer <ACTOR> [--previous <PREV>] [--snapshot <SNAP>] [--review <REV>] [--review-pair <SNAP>:<REV>] [--rework] --out <HANDOFF_JSON>` (`--pack-out <CONTEXT_JSON>` when `.claude/workflow-policy.local.json` is active). At `roundsRemaining: 0` (`publish-at-audit-limit`), NEVER re-edit that route — run `auto-seal --phase publish` directly, blocking ONLY on a narrow direct `liabilityBlock`. **Retry Cap & Single-Page Quarantine (Partial-Batch Ship):** Mechanical gate/hash/budget blockers get **0** rebuild retries (interrupted pre-write intakes max **1** resume); when a multi-page batch finishes final allowed `AUDIT` with `>= 1` releasable (`PASS` or `publish-at-audit-limit`) route and `>= 1` hard-blocked/failed route, run `python3 .claude/tools/mindmap-gates.py prune-failed-routes --manifest <APPROVAL_MANIFEST> --review <REVIEW_JSON> --failed-route <BAD_ROUTE> --reason "<why>" --skill <skill> --snapshot <SNAP> --audit-review <REV>` to revert & quarantine ONLY the failed route(s) while sealing and shipping all passing sibling pages via `--review-pair <PRUNED_SNAP>:<PRUNED_REV>` (then report `--status failure` naming the quarantined route alongside the shipped URLs so the Failure-Fixer AI resolves ONLY that single page). `MAIN` runs mechanical `PUBLISH` inline (`deploy-run-to-main.sh push` or `land-run.sh land`), `verify-live-urls.py --manifest <APPROVAL_MANIFEST> --out <LIVE_JSON>` (NEVER `sleep 180`/`190` or `read -t` loops), `python3 .claude/tools/deployment-evidence.py --expected-commit <FULL_SHA> --out <HOST_PROOF>` (or `deployment-evidence.local.py` when present; queries the public `https://<canonicalHost>/.well-known/fleet-deployment.json` endpoint over HTTPS and **NEVER requires `RENDER_API_KEY` or Render API access** — never mark a live publication blocked for missing `RENDER_API_KEY`), and `rendered-audit.py record-pairs --handoff <PUBLISH_HANDOFF_JSON> --out-dir <RUN_DIR>/audit/live --commit <FULL_SHA> --deployment-evidence <HOST_PROOF> --ledger <LEDGER>`. Workers run `workflow-preflight.py prepare` (`workerPrepareCommand` in `reports/...`, passing ONLY the phase brief `.claude/commands/mindmap-pass/phase-build-brief.md` in `BUILD` — never caller command files), deliver all preflight parts in 1 turn via **parallel `Bash` calls of 3 parts each** (`workflow-delivery-serial.local.py --part <S> --through <E>`, 3 parts `<=27KB` per call so every output stays below Claude's 30KB inline limit with zero `<persisted-output>` spill files), save primary sources once to `<RUN_DIR>/research/sources/*.txt` in `BUILD` for disk reuse in `CHART-REVIEW`/`WRITE`/`AUDIT`, use `mindmap-gates.py init-skeleton` + `prepare-write-packets` + foreground parallel `content_gen.py write|section` calls (`timeout: 600000`, never background `&` + `sleep`/`ls`/`tail` polling, and NEVER running `content_gen.py fix` in Phase 3 before Phase 4 `AUDIT` runs) + `precheck-drafts` + `check-write-scope`, capture via `rendered-audit.py capture-local --auto-manifest <MANIFEST> --author <ACTOR> --build` (or `fresh-preview.local.py`), and run `inspect-pack` + `reserve-batch` + `audit-batch.py finish-audit` in `AUDIT` (stopping & handing back immediately once `finish-audit` returns `"status": "audit-recorded"`, never grepping `.claude/tools/*.py` or re-running `audit-analysis` / `project` / `compose` manually). Remove untracked scratch files before finishing; never load phase bundles, drafts, or HTML into `MAIN`.
<!-- /mindmap-caller-thin-dispatch-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


> **‼️ AUTONOMOUS.** No human checkpoint. Never print "Approve?". **Every run ends with an owner email (USER RULE 2026-10-11)** — shipped, nothing to work, or failed (STEP 8). Never stop early after walkthroughs or mark a healthy run "INCOMPLETE": you have full unattended turn/context budget to complete STEP 3 persona files, `tool_usage_gate.py persona`, STEP 4, STEP 5 Mindmap stage workers, `chart`/`build`/`final` gates, deploy, `live` gate, and STEP 8 in this single session.
> Run `.claude/scripts/deploy-run-to-main.sh mark` FIRST, before any commit.

**Inputs from the routine prompt:** `TOOL_SITE` (the bare domain as tracked, e.g. `chalkbox.org`) and `BASE_URL` (the host that answers 200, e.g. `https://chalkbox.org`).

**The whole idea:** people used these tools. Be that person, find what got in their way, fix it, ask what they'd buy now that they have their answer, then build the tool they'd reach for next. This is a thin wrapper around the mindmap engine — mindmap does validation, dedup, writing, audit, linking, sitemap, IndexNow, deploy and live verification. This file only adds the persona work, the `tool fix` and `tool monetize` rows, and a 3-new-tools-per-run cap; mindmap itself builds tool rows (Phase 3c).

## ‼️ NO SHORTCUTS — enforced by hooks, not by trust (USER RULE 2026-10-11)
The 2026-10-11 pilot edited tools before walking them, never saved a mindmap chart, skipped mindmap phases 0/1/2/5/6/8 and still shipped. So every stage now ends with a gate command, and `.claude/tools/tool-usage-gates.sh` (PreToolUse hook) **blocks** the next stage until that gate has passed:

| Gate (`python3 scripts/tool_usage/tool_usage_gate.py …`) | Run it after | It requires | Unlocks |
|---|---|---|---|
| `start --site "$TOOL_SITE" --base-url "$BASE_URL"` | STEP 1 found work | — | the run (until then every edit, deploy and email is blocked on this branch) |
| `persona` | STEP 3 + 3b | `picked.json`; per tool `personas/<tool>.md` (Evidence / Persona / Walkthrough with desktop+phone / Friction / Monetization with a `Verdict:` line) + `screenshots/<tool>-desktop.png` and `-mobile.png` | — |
| `chart` | mindmap build-brief + Phase 0 | `reports/mindmap-pass/<DATE>-tool-usage.md` with all 12 build-brief columns, `lookup:` on every create row, every picked tool present; it runs `coverage_lookup.py` itself | code edits, page writing (`content_gen.py`) |
| `build` | Phases 1–8 | the site's real build exits 0 | — |
| `final` | build | `phase0-manifest.md` (Duplicate check passed), `audit.md` (auditor report naming every row, no FAIL verdict), standards-ledger phase-3/phase-5 entries, a `.meta.json` per new page, an inbound link to every new route, `phase8-summary.md`, ledger lines | `deploy-run-to-main.sh push` |
| `live` | deploy | every changed URL 200 with its `data-tool` root; every `tool monetize` page ships its `data-tool-picks` block, the site's `amazon_tag` and every pinned ASIN → writes `live.md` | the owner email |

Run dir = `reports/tool-usage-pass/<DATE>/`. Stamps (`*.ok`) and `/tmp/tool-usage-run.json` are written ONLY by the gate script; the hook blocks hand-made ones. A blocked call means: do the step it names. Never work around a block — there is no "small fix" exception.

**USER RULE — adds only.** The fleet is young. Low usage means "needs promotion or a fix", never "cut it". This routine never removes, merges, redirects, hides or deprioritizes a tool, a feature of a tool, or a page.

## STEP 1 — Pull this site's usage FIRST (before reading contracts or installing Playwright)
> **Turn-1 Fast-Exit Order:** Run `site_tool_usage.py` and STEP 2's ledger/cooldown filter **before** reading `_decision-evidence.md`, `_testing-labels.md`, Mindmap phase files, or installing Playwright/Chromium. If `0` tools qualify after STEP 1 + STEP 2, send the STEP 8 `--status no-op` email and exit 0 immediately. When `>= 1` tool qualifies, run the full STEP 3 browser persona walk and `/mindmap-pass` (`BUILD` + `CHART-REVIEW` duplicate removal).

```
python3 scripts/tool_usage/site_tool_usage.py --site "$TOOL_SITE" --days 30 > /tmp/tool-usage.json
```
Returns `{data_days, tools:[{tool, path, people, uses, views, use_rate, people_7d, lane}]}` from our own tracking table (non-bot only). `lane` is set by the script:
- `persona` — 3+ people used it → full persona pass (STEP 3 + STEP 4)
- `low-use` — 10+ views but under 25% of viewers touched it → persona pass focused on "why did they leave without using it" (STEP 3 only)
- `thin` — listed in the email, not worked

`error` in the output → STEP 8 email with `--status failure` (say what failed). No `persona`/`low-use` tools → STEP 8 email with `--status no-op` listing every tool and its numbers ("nothing crossed the bar this week"), then exit 0.

Otherwise open the run now: `python3 scripts/tool_usage/tool_usage_gate.py start --site "$TOOL_SITE" --base-url "$BASE_URL"`.

**Young-data rule.** `data_days` is how long this site has been tracked. Under ~30 days the numbers only decide WHICH tools to look at, never how big a change to make. Don't read meaning into rank order between tools 3 people apart.

## STEP 2 — Pick this week's tools
Ledger = `reports/tool-usage-pass/ledger.jsonl` (one JSON object per line, this repo). Skip any tool with a `worked` line in the last 28 days — UNLESS its `people_7d` is now at least double what the ledger recorded (it took off; look again). Also defer to next week any tool whose `path` currently has an open (unclosed) route cycle in `reports/content-review-journals/*.jsonl` from another routine, noting it in the summary rather than colliding on its held route lock.

Work up to **5 `persona` tools** (most people first) and **2 `low-use` tools** (most views first). The rest wait for next week.

**Monetization catch-up (lane `monetize`).** Tools skipped above for a recent `worked` line still get a monetization look if they have **3+ people** and no `monetize` verdict in the ledger in the last 28 days — or whose last shipped picks cover fewer than 3 product types (`pick_types` missing or < 3: re-do it with the variety rule below) — add up to **3** of them (most people first) with `"lane": "monetize"`. They get the full STEP 3 walk (you can't pick products for a result you haven't seen) but no new friction work: their `## Friction` says `Monetization catch-up — friction worked <date>, not re-worked`. Skip STEP 4 for them.

Write them to `reports/tool-usage-pass/<DATE>/picked.json` — a list of the STEP 1 objects (`tool`, `path`, `people`, `lane`…).

## STEP 3 — Become the person using each tool (Lane A: fix what's in their way)
For each picked tool, in order:

1. **Evidence.** Collect, don't guess:
   - The page's top Google queries, last 28 days: `python3 .claude/tools/gsc-search-analytics/gsc_search_analytics.py --base-url "$BASE_URL" --page "$BASE_URL<path>"` (no GSC access → note it, use the page's H1/title/keyword instead). Queries are the closest thing we have to "what they came to do".
   - The tool's numbers from STEP 1 (people, uses, views, use_rate).
   - The tool's source (find the component that renders inside the `[data-tool="<tool>"]` root) and the live page.
2. **Persona card** (3 lines, grounded in the evidence): who they are + where they are (role, setting, device — e.g. "4th-grade teacher, laptop on a projector, class in the room"), the job they came to do (from the queries), and what "done" looks like for them (printed sheet, projected screen, a number to act on, a file).
3. **Do the job as them, on the live page.** Open `$BASE_URL<path>` in a headless browser at desktop (1366px) and phone (390px) widths and complete the job end to end with realistic inputs that persona would type. Browser setup in the cloud: `npm i --no-save --prefix /tmp/pw playwright-core playwright && npx --prefix /tmp/pw playwright install chromium` then drive it with a short script (`require('/tmp/pw/node_modules/playwright')`). The cloud image ships Chromium at `/opt/pw-browsers/chromium-*/chrome-linux/chrome` (pass it as `executablePath`). Save a full-page screenshot per width to `reports/tool-usage-pass/<DATE>/screenshots/<tool>-desktop.png` and `<tool>-mobile.png`. **Walk BEFORE you read or change the tool's code** — the walk is the evidence; the code is only for diagnosing what the walk found. No browser at all → stop the run and send a `--status failure` email saying so; never walk it "on paper".
   Record every point of friction, in the persona's voice:
   - a step that blocked or confused them; a label or output they wouldn't understand
   - an input they'd need that isn't there (their grade level, units, a second option…)
   - math/logic that is wrong, unexplained, or gives an answer they can't act on
   - no way to keep what they made (print, copy, download, fullscreen/project, share link) when their "done" needs one
   - phone layout breaks, controls too small, console errors, slow or broken load
   - `low-use` tools: what on the page, before the tool, would make them leave without trying it (tool below the fold, unclear first step, intimidating form)
4. **Write the persona file** `reports/tool-usage-pass/<DATE>/personas/<tool>.md` with exactly these sections: `## Evidence` (queries or "no GSC access", the STEP 1 numbers), `## Persona` (the card), `## Walkthrough` (what they did and saw at desktop 1366px AND phone 390px, step by step), `## Friction` (each item, or "none"), `## Monetization` (STEP 3b — write it before running the gate).
   After the last tool: `python3 scripts/tool_usage/tool_usage_gate.py persona`. Until it passes you cannot edit code.
5. **Turn each friction into a chart row** for the brief:
   - Tool behaviour/code → bucket `update existing body text`, **format `tool fix`**, target = the component file + route, solution = the exact change, problem = the persona quote + evidence.
   - Missing explanation/FAQ/how-to on the page → a normal `update existing body text` row (mindmap writes it via the API writer).
   - Nothing worth fixing → say so in the ledger and add the line `Walked, no friction: <tool>` under the chart table; that is a valid result (the `chart` gate checks every picked tool appears in the chart).

**Tool-fix guardrails** (the auditor fails any row that breaks one):
- Additive and bounded: never remove an existing input, output, mode, setting or feature; never change the URL, title, meta description or H1.
- The `data-tool="<slug>"` root stays exactly as it is (our usage tracking hangs off it).
- No new per-use paid API calls, no new runtime dependency over ~30 KB gz (the bundle gate will fail the build anyway).
- Math changes need a stated reason + a worked example in the row; if the right formula isn't certain, the fix is an explanation on the page, not new math.

## STEP 3b — What would they buy for this result? (Lane C: monetization)
Same person, same walkthrough, one more question: **now that they have their answer, what do they buy to act on it?** The hardware calculator is the model case — the visitor learns they need 24 GB of VRAM; the next thing they do is shop for a 24 GB card or a Mac with enough unified memory. Putting the right product, for THEIR number, under the answer is a service, not an ad.

**Site config first** — `.claude/tool-usage.site.json`:
- `amazon_tag` — this site's own Amazon tracking ID. Missing → every fitting tool is `Verdict: blocked` (no row, no code). Use only the tag the owner set there — it may be shared across fleet sites (owner rule 2026-10-12: untagged sites share `soulcircle01-20`, and the owner lists each site on the Associates account); never pick or copy a tag yourself.
- `affiliate_placement` — `in-tool` (default), `footer-only` or `off`. Anything but `in-tool` → `Verdict: no-fit (site rule: <value>)`.
- The site's existing monetization wins where it fits better: its own product/store (rank 1 on the monetization ladder) or an existing affiliate engine/helper (layer3: `src/utils/affiliate.ts` `amazonProductLink()` + referral constants, `data/affiliate/catalog.ts`). Reuse the site's helper; hand-write a URL only when the site has none.

**The fit test** (natural fit is the gate — a forced pick is as bad as a missed one):
- `fit` — the purchase follows directly from the visitor's RESULT, and someone with that result would plausibly buy it to finish the job. Hardware calculator → GPU/workstation for the computed VRAM tier. Shaving cost calculator → the razor/blades the math favoured. Classroom noise meter → a printed voice-level chart or a classroom timer. Trip packing tool → the gear on their list.
- **Legal, medical, tax and money tools (YMYL) → books (owner rule 2026-10-12).** Their visitor's next step is understanding their situation, so the picks are books on THEIR result's topic: a TSP withdrawal result → a federal-retirement planning book; a VA claim estimate → a VA-claims guide; a psychedelic-law lookup → a book on that law or the research behind it; a metabolic tool → a book by a physician or researcher on that marker. Book rules: current edition (or the standard text), a credentialed author or established publisher (Nolo, academic/medical presses, recognised practitioners), mainstream and evidence-based — no fringe, miracle-cure or get-rich titles. Heading = "Further reading on <their topic>"; one line on what the book helps them do. Never present a book as a substitute for a lawyer, doctor or adviser, and never place it inside a diagnosis, dosage, legal-outcome or buy/sell answer — under the result, after any "talk to a professional" line the tool already shows. No physical products, supplements, devices or treatments on these tools.
- `no-fit` — the honest answer is "nothing", or a product or book would read as bolted on. Say why in one line.
- `blocked` — it fits but the site has no `amazon_tag` (or the user must decide something). List the picks you would ship so the owner can unblock it.

**Pick the products (fit only):**
1. **Variety, ranked (owner rule 2026-10-13).** List EVERY kind of item this person could buy to act on the result — not one product type. Hardware calculator example: complete computers (Mac Studio / Mac mini with enough unified memory, prebuilt AI workstations, mini PCs), the GPU itself, then what the build also needs (RAM, power supply, NVMe drive), then books/courses on running local models. Rank the list by priority: (1) how directly it completes the visitor's job for THIS result, (2) how likely this persona buys it (a dev lead buys a whole machine before parts), (3) order value. Aim for **3+ product types** in the ranked list for every `fit` tool.
   Then map the tool's OUTPUT tiers to the ranked list (e.g. ≤16 GB → Mac mini 24–32 GB, 16 GB card, 32 GB RAM kit · ≤24 GB → Mac Studio 64 GB, RTX 4090 prebuilt, 24 GB card · ≤48 GB → Mac Studio 128 GB, 48 GB workstation card · above → "rent, don't buy"). Every tier gets its picks **in priority order, highest first**, or an explicit "nothing to buy here" (rent / use what you own). Books work on any tool where a book genuinely helps more than a product (search with `--index Books`). Include the honest non-purchase option when one exists (cloud GPU, a free alternative) — via the site's referral constant if it has one.
2. Find real listings: `python3 scripts/tool_usage/amazon_pick.py "<exact product phrase>" ["<phrase 2>" …] --index Electronics` (`--index Books` for books — search by exact title + author) (Creators API; returns real ASINs + titles with the site's tag). Pin the ASIN whose title names the exact brand + model you mean — no resellers, renewed units, clones or bundles. Nothing confident → keep the search link it returns. **Never type an ASIN the script didn't return.**
3. Write `## Monetization` in the persona file: `Verdict: fit|no-fit|blocked`, then the reasoning in the persona's terms, then (fit/blocked) the **ranked product-type list** (numbered, highest priority first) and the tier → pick table with ASINs and the one-line "why this, for this result".

**Each `fit` becomes one chart row:** bucket `update existing body text`, **format `tool monetize`**, target = the component file + route, problem = the persona + the result that triggers the purchase, solution = the tier → product table with ASINs, the link helper, and where it renders. The `chart` gate fails if a `fit` tool has no `tool monetize` row.

**How picks appear in the tool** (the auditor fails a row that breaks one; the Tool-fix guardrails below apply too):
- Inside the result panel, BELOW the answer, only after the visitor computes; picks change when the result changes. Never above the answer, never a popup, never delaying or hiding the result.
- Wrapped in `<div data-tool-picks="<tool slug>">` (the `live` gate looks for it). Heading in plain words tied to the result ("Hardware that fits 24 GB"). Up to 5 picks per tier, shown in priority order (highest first), mixing product types where they fit (a complete computer, the part, the accessory); each = product name + one line on why it fits THIS number + a "Check price on Amazon" button.
- No price, rating, stars, stock or "deal" claims stored in code (Amazon's 24-hour rule) — the button sends them to the live price.
- Links: the site's helper with its tag, `target="_blank"`, `rel="sponsored nofollow noopener noreferrer"`. One disclosure line directly under the picks: "As an Amazon Associate we earn from qualifying purchases."
- Monetization stays in the tool: no affiliate links added to the page's prose in this run (that is /monetization-pass's job).


For each `persona` tool only: list the 2–3 jobs this same person does right before or right after this one (noise meter → a voice-level chart to print, a "quiet work" timer that ties to the meter; TSP withdrawal calculator → TSP vs IRA rollover comparison). Each becomes a `create new content` row, format `interactive tool` / `calculator` / `quiz/assessment`, with the seed tool + persona card as the `problem` evidence and what the tool DOES (inputs → outputs) in `solution`.

Client-side, deterministic tools only (no tool that costs us an API call per use). Do not dedup or validate here — mindmap's coverage lookup and demand ladder do that.

## STEP 5 — Run /mindmap-pass in full, unattended
Write the STEP 3 + STEP 4 rows, the persona cards and the usage numbers into one brief and run **`/mindmap-pass` in full** — every phase, in order, the same way the X-trends routine does. **Read each phase file; do not paraphrase.**

> Unattended run: save the chart to `reports/mindmap-pass/<YYYY-MM-DD>-tool-usage.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.

**Every phase, in order, each phase file read before you act on it** — build-brief, 0, 1, 2, 3 (+3c), 4, 5, 6, 7, 7b, 8, 9. A phase with nothing to do still runs and says "nothing to do" in the Phase 8 summary. Files the gates check:
- after build-brief + Phase 0: save Phase 0's manifest table to `reports/tool-usage-pass/<DATE>/phase0-manifest.md`, then `tool_usage_gate.py chart`
- Phase 4: paste the independent auditor's full report to `reports/tool-usage-pass/<DATE>/audit.md`, ending with a line `VERDICT: PASS` (or `VERDICT: FAIL` — then fix and re-audit; the gate refuses a FAIL)
- Phase 8: save the summary to `reports/tool-usage-pass/<DATE>/phase8-summary.md`
- before Phase 9's deploy: `tool_usage_gate.py build`, then `tool_usage_gate.py final` (STEP 7's ledger lines must already be written)
- after Phase 9's deploy: `tool_usage_gate.py live`

Demand rule: a `tool fix` row is backed by real usage — volume never vetoes it. A new-tool row needs mindmap's normal demand read, but "a real user of the seed tool needs this next" is a valid signal when keyword tools return nothing; label it so.

### Tool rows: mindmap builds them (Phase 3c), this routine caps them at 3
mindmap's Phase 3 builds `interactive tool` / `calculator` / `quiz/assessment` rows for real via `phase-3c-tool-build.md`, and Phase 4 audits them with its tool checklist. **This routine's only addition: build at most 3 new tools per run** (by demand, then by seed-tool people). Give any extra tool rows a spec (`reports/mindmap-pass/specs/<slug>-spec.md`) and list them under "Next in line"; next week's run builds those first (the ledger's `spec` lines, STEP 2).

### `tool fix` rows — Phase 5 applies them, Phase 4's tool checklist audits them
Phase 5 routes `format: tool fix` rows to a code change in the named component (not the prose writer), then bumps the page's "last updated" date in the same change, per the Phase 4 editor rule. The same independent auditor checks every tool-fix diff against Phase 4's tool checklist plus: the diff only touches what the row says, and every STEP 3 guardrail holds. Fail → fix in place (2 tries), then drop that row.

### `tool monetize` rows — same path as `tool fix`
Phase 5 applies them as code in the named component; the Phase 4 auditor additionally checks: the picks follow from each result tier (not generic), every ASIN re-resolves to the named product (`amazon_pick.py` on the same phrase), the tag is this site's `amazon_tag`, rel + disclosure + `data-tool-picks` present, no stored price/rating, the result itself is unchanged. Fail → fix in place (2 tries), then drop the row and log it under Dropped.

Phases 6 (internal linking — every new tool gets a link FROM its seed tool's page, "next step" style, plus its hub), 7 (sitemap + IndexNow), 7b, 8 and 9 (commit → deploy → 200-verify → IndexNow) run unchanged.

## STEP 6 — Verify before you trust it
- The site's full build passes (Node 20).
- Every new and changed tool URL answers 200 live.
- Tracking still works on every new and changed tool: `PW_CORE=/tmp/pw/node_modules/playwright-core node scripts/tool_usage/verify_beacons.cjs "$BASE_URL" <path> [...]` → PASS (1 view + 1 use). No browser → `curl -s` the live page and confirm `data-tool="<slug>"` is in the HTML.
- Re-do the persona's job once on each fixed tool: the friction you fixed is gone.
- Monetized tools: compute at least two different result tiers in the browser — the picks change with the result, each link opens `amazon.com` with this site's tag, the disclosure shows, and the phone layout holds.
- Any page that can't reach 200 after 2 fixes → revert it; never leave a 404 live.

## STEP 7 — Ledger
Append one line per tool to `reports/tool-usage-pass/ledger.jsonl` and commit it with the run:
`{"date","tool","lane","people","people_7d","views","use_rate","persona","findings":[...],"shipped":[...],"monetize":"shipped"|"no-fit"|"blocked"|"dropped","picks":["<ASIN or search phrase>",...],"pick_types":["computer","gpu","ram",...],"status":"worked"}`
(`monetize` lane tools: same line with `"status":"monetized"`.) STEP 2's catch-up reads the `monetize` field.
and one `{"date","tool":"<new slug>","seed":"<tool>","status":"built"|"spec"|"dropped","reason"}` line per new-tool row.

## STEP 8 — Email the owner — EVERY run (USER RULE 2026-10-11)
Every run sends exactly one email through `.claude/scripts/send-routine-email.py`, the same script and layout as the other routines. Pick the status:
- `--status success` — something shipped. The hook blocks this until `tool_usage_gate.py live` has passed; use its `live.md` as the `## Live verification` section.
- `--status no-op` — the run worked but nothing changed (no tool crossed the bar, or every row was dropped). Still list the data and why nothing shipped.
- `--status failure` — a step or gate failed and could not be fixed. Name the step, the error, and what is left on the `claude/*` branch.

Write `/tmp/tool-usage-<YYYY-MM-DD>.md` first and pass it with `--details-file`. Written for a person reading their inbox. Sections, in order (skip a section only when it is empty, and say so in `## What changed`):

0. **`## Duplicate check`** — the Phase 0 manifest row (or "no new-page rows").
1. **`## What changed`** — 2–4 plain sentences: how many tools fixed, how many new tools, anything notable (a site-wide bug, a corrected figure). On a no-op/failure run, say why.
2. **`## Data`** — `<TOOL_SITE>, <data_days> days tracked. Worked: <tool> (<people> people), …`; note when `data_days` < 30 that the numbers are early.
3. **`## Fixes shipped`** — per tool: the persona in one line, then each fix as `- [<tool name>](<live url>) — <what changed> (why: "<persona quote>")`.
4. **`## New tools`** — `- [<name>](<live url>) — <what it does>. Next step after [<seed tool>](<url>).`
5. **`## Monetization`** — per tool: verdict + one line. Shipped → `- [<tool>](<live url>) — <tier → product, …>`. Blocked → what it needs (e.g. "create an Amazon tracking ID for <site>, add the site to the Associates account, set `amazon_tag` in `.claude/tool-usage.site.json`") + the picks that would ship. No-fit → why.
6. **`## Next in line`** — tool rows specced, not built this week.
7. **`## Dropped`** — every row mindmap or the auditor dropped, with the one-line reason.
8. **`## Live verification`** — the gate's `live.md` (HTTP status + tracking for every new and changed URL).

```bash
REPO="$(git remote get-url origin | sed -E 's#(git@github.com:|https://[^/]*/)##; s#\.git$##')"
.claude/scripts/send-routine-email.py --status <success|no-op|failure> --skill tool-usage-mindmap-auto \
  --site "$TOOL_SITE" --repo "$REPO" --branch main --commit-sha "$(git rev-parse HEAD)" \
  --summary "<N> tool fixes, <M> new tools, <K> tools monetized from real tool usage." \
  --details-file /tmp/tool-usage-<YYYY-MM-DD>.md
```
A run that ends without sending this email is a failed run.

## Rolling this routine out to another fleet site (no shortcuts there either)
Copy ALL of these into the target repo, then pilot one run before scheduling more:
1. `.claude/commands/tool-usage-mindmap-auto.md`, `scripts/tool_usage/{site_tool_usage.py,tool_usage_gate.py,verify_beacons.cjs,amazon_pick.py}`, `.claude/tools/tool-usage-gates.sh` (chmod +x), and `.claude/tool-usage.site.json` = `{"site": "<tracked domain>", "base_url": "https://…", "build_cmd": "<the site's real build>", "amazon_tag": "<this site's tracking ID, or omit>", "affiliate_placement": "in-tool"}` (the `build` gate runs `build_cmd`; no `amazon_tag` → monetization runs as `blocked` and the email says what to set up).
   Real ASINs need `AMZ_CLIENT_ID` / `AMZ_CLIENT_SECRET` (layer3labs' Creators API client) exported in the routine prompt; without them `amazon_pick.py` falls back to tagged search links.
2. In `.claude/settings.json`: add `$CLAUDE_PROJECT_DIR/.claude/tools/tool-usage-gates.sh` as a PreToolUse hook with matcher `Edit|Write|MultiEdit|NotebookEdit|Bash`, and `"modelSettings": {"claude-opus-5-5": {"effortLevel": "medium"}}`.
3. The repo's mindmap-pass must have Phase 3c (MINDMAP-BUILDS-TOOLS). `scripts/mindmap/coverage_lookup.py` must exist.
4. Routine: `model: claude-sonnet-5-5` on the trigger (RemoteTrigger update `{"model": "claude-sonnet-5-5"}`), branch `claude/tool-usage-<site>` (the hook keys on the `claude/tool-usage` prefix), prompt cloned from Chalkbox's (`trig_01VG4Bqr2GvqHCiihMCwLCq6`) with that site's keys.
5. After the first run: `get_run_log` → confirm `init: model=claude-opus-5-5` and that all six gates passed in order.
