---
description: AUTONOMOUS content engine on a 7-day GSC window. Pulls the top-10 GSC queries + top-10 pages (7 days) plus the top-20 queries. Two RESEARCH lanes use no external API — Lane A (trend) detects a shared theme and, only for a ledger-NEW trend, maps its gaps; Lane B (query check) finds top-20 queries with no dedicated page. Their findings plus the top-10 queries become the brief for Lane C, the mindmap engine — the ONLY builder (cap 25 pages per run total), which validates, dedups, writes, audits and auto-publishes under the site's finance/YMYL guardrails. Emails a Resend digest. NO human gates. Designed for scheduled cloud runs.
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
> **⚡ TURN-1 GSC PULL + PRECHECK & ZERO-EXTRA-TURN FAST-EXIT RULE (2026-12-06):** Immediately after `workflow-start.sh`, **DO NOT run `pip install`**, **DO NOT read `_workflow-checkpoints.md`, `_workflow-efficiency.md`, or `phase-*.md`**, and **DO NOT run `mark`** yet. Run the GSC pull + precheck in **one** deterministic command (`--run-pull` automatically selects `gsc_pull_7d.py` when `--window 7d` exists or `gsc_pull_24h.py`, checks creds, writes `--pull-json`, and builds `.precheck.json` with exact slug matches + `relatedSlugs` per query):
> ```bash
> GOOGLE_REPORTING_SA_JSON="$(echo '<SA_B64_FROM_PROMPT>' | base64 -d)" \
> ROUTINE_INGEST_SECRET='<BEARER_TOKEN_FROM_CENTRAL_AUTOMATIC_REPORTING>' \
> python3 .claude/tools/routine-fast-exit.py trend-pull-precheck \
>   --run-pull --window <24h_OR_7d> --site <BASE_URL> --site-url <SC_DOMAIN_IF_KNOWN> \
>   --pull-json reports/trend-pass/$(date -u +%Y-%m-%d).pull.json --run-id <RUN_ID> --post-collector
> ```
> 1. If `trend-pull-precheck` returns `"fastExit": true` (`"collectorPosted": true`), `/tmp/trend-pass-auto-<YYYY-MM-DD>.md` + collector `no-op` are **already posted** — **STOP IMMEDIATELY in this turn** with 0 further tool calls!
> 2. If `trend-pull-precheck` returns `"fastExit": false`, read `reports/trend-pass/<YYYY-MM-DD>.precheck.json`, `trend-pass/phase-1-trend-detect.md`, `trend-pass/phase-1b-coverage.md`, and `trend-pass/phase-4-dedup.md` **in parallel in ONE turn** (preserve all 3 discovery lanes — Trend, Top-20 Uncovered Queries, and Wide View `rising`/`spillover`/`modifier_patterns`, with **ZERO candidate caps**), write `reports/trend-pass/<YYYY-MM-DD>.research.md`, and run `ROUTINE_INGEST_SECRET='<BEARER>' python3 .claude/tools/routine-fast-exit.py trend-research-pack --research-md reports/trend-pass/<YYYY-MM-DD>.research.md --pull-json reports/trend-pass/<YYYY-MM-DD>.pull.json --site <BASE_URL> --run-id <RUN_ID> --post-collector` — **STOP IMMEDIATELY in that turn** when `"fastExit": true` (`"collectorPosted": true`)!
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

> **‼️ LANE C IS THE PASS — NEVER SKIP OR SHORTEN IT WHEN ANY DISCOVERY LANE FINDS AN OPPORTUNITY (owner rule 2026-10-07, updated 2026-11-15 with Wide-View gate).** **NEVER run a "condensed" Lane C, skip spawning `BUILD / CHART-REVIEW / WRITE / AUDIT` stage workers when any uncovered query, trend gap, or wide-view opportunity exists, or mark a gap `HELD` because the full pipeline was not run this session** (`HELD` is strictly for an external primary source returning 403/unreachable after attempting to fetch it — including public statute mirrors such as `ecfr.gov` and `law.cornell.edu/cfr` — never for skipping stage workers). Right after Phase 4 writes `reports/trend-pass/<YYYY-MM-DD>.research.md`, run `python3 .claude/tools/routine-fast-exit.py trend-research-pack --research-md reports/trend-pass/<YYYY-MM-DD>.research.md --pull-json reports/trend-pass/<YYYY-MM-DD>.pull.json --site <BASE_URL> --send-email`:
> - **ONLY when ALL THREE discovery lanes return 0 surviving opportunities** — Trend (`Tier-0` + `Trend gap findings`) == `0` **AND** Top-20 Query Check == `0` **AND** **Wide View** (`Rising & spillover uncovered queries` + `Sideways formula / pattern expansion candidates`) == `0` — `trend-research-pack` returns `"fastExit": true`, writes `/tmp/trend-pass-auto-<YYYY-MM-DD>.md`, sends the `--status no-changes` digest, and `MAIN` **exits 0 immediately** without spawning Phase 4c Mindmap workers.
> - **Whenever ANY lane surfaces `>= 1` opportunity (including when Trend = NO and Top-20 = NO, but Wide View found `>= 1` rising/spillover or sideways-formula candidate)**, `"fastExit": false` is returned and Phase 4c runs **100% in full** (`phase-build-brief.md` with all lenses, keyword demand ladder, Autocomplete, SERP reads, and independent chart/audit stage workers, saving `reports/mindmap-pass/<date>-trend-lane-c.md`).

# /trend-pass-auto — WEEKLY-window top-down trend detection → capped auto-publish (portable)

<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`) inside the article body; (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-to-3-sentence *Publisher's Take* (`>=18w`, numbers optional) in Jonathan's calm, direct executive advisor voice** (10–22 words per sentence, one high-level business or buyer takeaway explaining why the owner cares, zero `"after month one / biggest trap / walk away"` clichés or stuffed pricing recaps) generated via `mindmap-tracks.py generate-reviewer-note --route "<route>" --title "<title>" --register --also-bare-alias` (or `register-reviewer-note`) under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


<!-- trend-pass-thin-dispatch-v1 -->
**Thin dispatcher & role-scoped Mindmap workers:** Phases 0, 1, 1b, 2 and 4 are local GSC/ledger intake steps: `MAIN` runs standalone `workflow-start.sh --auto-worktree` on local non-cloud runs (or `workflow-start.sh --cloud` in cloud; if `"autoCreatedWorktree": true` is returned, `MAIN` switches `cd <worktree>` + `WORKFLOW_SOURCE_ROOT="<worktree>"` + `--source "<worktree>"` to that clean worktree and NEVER touches dirty files in the primary checkout), and those local harvest steps directly **without** loading a `workflow-preflight.py` content bundle into `MAIN` (running `land-run.sh mark` or `deploy-run-to-main.sh mark` only once `trend-research-pack` returns `"fastExit": false`). At Phase 4c (Lane C), `MAIN` acts strictly as dispatcher (`_workflow-dispatch.local.md` / `mindmap-role-bundle-v1`): spawn foreground (`run_in_background: false`, `model: "sonnet"`) `BUILD`, independent `CHART-REVIEW`, `WRITE`, and independent `AUDIT` stage workers (`layer3-mindmap-*` when `.claude/workflow-policy.local.json` is active, else `mindmap-build`, `mindmap-chart-review`, `mindmap-write`, `mindmap-audit`; when an `Agent` auto-backgrounds at 120s, end your turn in `<= 15` words with **0** tool calls — and **NEVER** commit or push mid-run WIP/`reports/` files to `main` if a platform Stop hook mentions uncommitted/unpushed changes while a stage `Agent` is still running asynchronously; reply `"Holding single audited commit until publish."` with **0** tool calls). After Round-1 `CHART-REVIEW` finishes without a `liabilityBlock` or `duplicate-collision`, run 1-pass `python3 .claude/tools/mindmap-gates.py rebind-mechanical --manifest <APPROVAL_MANIFEST> --review <REVIEW_JSON> --carry-round1-guardrails --out <CHART>` + `validate-chart` (NEVER bounce back to `BUILD` R2 + `CHART-REVIEW` R2); spawn a **FRESH** `WRITE` and `AUDIT` worker (`Agent` tool) for each new disjoint sub-batch (`Batch 1`, `Batch 2`, `Batch 3`...) so worker context stays under `~180K` tokens, reusing a sub-batch's warm worker via `SendMessage` (`--reuse`) ONLY for Round-2 rework (`--only-rework-from <R1_REVIEW>`) of that SAME sub-batch; and execute Phase 5 mechanical publish + `verify-live-urls.py` inline in `MAIN` (never spawning a `PUBLISH` subagent or `sleep` loop), pushing the final ledger commit via `land-run.sh land` / `deploy-run-to-main.sh push` so the `claude/*` branch stays mirrored cleanly.
<!-- /trend-pass-thin-dispatch-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


> **‼️ RUN-WIDE RULE.** Fully autonomous, NO human checkpoint anywhere. Never ask a question at any phase boundary. On any hard blocker, still finish by sending an email report and exiting 0.

**‼️ Writer output is never final without its audit.** Nothing a phase writes may be published or committed as final until mindmap's adversarial audit has run on that exact output and passed. A rewrite voids any prior pass and re-triggers the audit.

**The three lanes** (redesign ported from layer3 2026-10-06 — research lanes feed one builder):
1. **Lane A, trend (research only)** — *"What did the last 7 days' winning pages have in common, and what is missing from that theme?"* (maps gaps only for a genuinely NEW trend).
2. **Lane B, query check (research only, EVERY run)** — *"Are any of our top-20 queries missing a dedicated page?"*
3. **Lane C, mindmap (the ONLY builder, EVERY run)** — gets the top-10 queries plus Lanes A/B's findings as its brief, and decides what to build.

This is a thin orchestrator. Phase instructions live at `.claude/commands/trend-pass/phase-*.md` — read each file when you reach that phase. Do not paraphrase from memory.

## Hard pre-flight (FIRST) — any failure → email failure, exit 0, no commit
1. **Working tree clean** for your files (`git status --porcelain`); if the tree has unrelated dirty files from other crons, DO NOT touch them — stage only your own trend-pass/mindmap files by pathspec.
2. **Branch committable** (cloud `claude/*` branch expected). "push" = `git fetch origin main && git rebase origin/main && git push origin HEAD:main` (this deploys straight to `main` — intended, no approval needed).
3. **GSC credentials** present (`$GOOGLE_REPORTING_SA_JSON` / SA file). Missing → email failure.
4. **Ledgers exist** (`reports/trend-pass/trends.md` + `ledger.md`). Missing → email failure.
5. **Resend secrets** best-effort: present → email; absent → do the work, print report, skip email only.
6. **Keyword data** best-effort (NOT a gate). Only mindmap's BUILD-BRIEF (Phase 4c) touches keyword providers, through the demand ladder (`.claude/commands/_keyword-demand-ladder.md`); a dry/missing key demotes a rung rather than blocking. Lanes A/B never call one. Note the rung that ran in the digest (`Keyword data: ahrefs (SEMRUSH units exhausted)`).

## Site facts (this repo)
- BASE_URL / GSC property: use the `--base-url` given in the trigger (`https://www.themodernwallet.com`); property is `sc-domain:themodernwallet.com`.
- **Site:** The Modern Wallet — a personal-finance site (Astro) of free calculators + plain-language money guides. **Finance is YMYL.**
- **Content store:** pages are objects in the `src/data/*.ts` registries (`calculators.ts`, `spokes-*.ts`, `guides*.ts`, `comparisons*.ts`, `roundups*.ts`, hub files); calculator engines live in `src/lib/*`. The content system is `CONTENT.md` (engine ground-truth numbers, primary sources). Mindmap (Phase 4c) is the only thing that writes to them. NEVER rewrite an existing page.

## Execution — phases in order
| Phase | File | Purpose |
|---|---|---|
| 0 | `trend-pass/phase-0-pull.md` | Top-10 queries + top-10 pages + top-20 queries (+ additive `rising_queries`, `spillover_queries`, `modifier_patterns` from the same 25k pull) |
| 1 | `trend-pass/phase-1-trend-detect.md` | **Lane A (research):** classify → clear-trend rule → trend-ledger match → refutation subagent |
| 1b | `trend-pass/phase-1b-coverage.md` | **Lane B (research, EVERY run):** uncovered top-20 + rising/spillover gaps + sideways formula expansion (`modifier_patterns`) |
| 2 | `trend-pass/phase-2-matrix.md` | **Lane A (research):** entity × angle gap matrix (ledger-NEW trends only) |
| 4 | `trend-pass/phase-4-dedup.md` | Local pre-filter (slug inventory + git + ledger) → assemble the **research pack** |
| 4c | `trend-pass/phase-4c-mindmap.md` | **Lane C (the ONLY builder):** top-10 queries + research pack → mindmap brief → chart → build ≤25 pages + enrichments → audit, under binding finance/YMYL guardrails |
| 5 | `trend-pass/phase-5-execute-publish.md` | Build check → ledgers → ONE commit → push → 200s → IndexNow → digest |

**Research → build model.** Lanes A and B **research only — they never write, build, or publish anything, and they use NO external API or data source** (no Autocomplete, no SEMrush/Ahrefs/DataForSEO, no SERP reads, no new GSC calls). They work only from the Phase 0 pull, local repo files, and the two ledgers, and they answer two questions: *is there a new trend?* and *is something missing?* Their findings go into one **research pack** (Phase 4). **Lane C — the mindmap engine — is the only builder.** It receives the top-10 queries plus the research pack as its brief, does all keyword/SERP validation, dedup, winner protection, writing and auditing, and decides what ships. Mindmap may drop or reshape any A/B finding.

**Control flow.** Every phase runs every run except Phase 2 (only on a ledger-NEW trend):
- Phase 1 finds **no clear trend** or a trend that **matches `trends.md`** → Lane A contributes only its verdict to the pack (no trend findings). Never exit here.
- Phase 1 finds a **ledger-NEW trend** → Phase 2 maps its gaps into the pack.
- Phase 1b always runs and adds its uncovered top-20 queries plus Wide View (`rising_queries` / `spillover_queries` / `modifier_patterns` sideways formulas) (may be none).
- Right after Phase 4 writes `reports/trend-pass/<YYYY-MM-DD>.research.md`, run `python3 .claude/tools/routine-fast-exit.py trend-research-pack --research-md reports/trend-pass/<YYYY-MM-DD>.research.md --pull-json reports/trend-pass/<YYYY-MM-DD>.pull.json --site <BASE_URL> --send-email`: if `"fastExit": true` (all three lanes — Trend, Top-20 Query Check, and Wide View — have `0` surviving items), the `no-changes` digest is already sent and `MAIN` exits `0` immediately; whenever `"fastExit": false` (ANY lane, including Wide View alone, has `>= 1` opportunity), Phase 4c runs in full.

**The ONLY full early-exit (SUCCESS, `--status no-changes`, exit 0):** mindmap ships zero pages and zero enrichments. Email the digest and exit 0. A run that ships even one page or enrichment is `--status success`.

## Breadth framework (Lanes A + B — suggest all the angles)
Whenever a trend or an uncovered query centers on a discrete entity (product, brand, service, tool, account type…), suggest the full angle cluster — deep-dive, comparison, alternatives, pricing, is-it-worth-it, how-to-use, safety, evidence, roundup — not a single narrow page. Framework + entity-type presets + the HARD fit gate: [`.claude/commands/trend-pass/_breadth-framework.md`](trend-pass/_breadth-framework.md); Phase 2 and Phase 1b apply it by reasoning only (no keyword lookups). These are suggestions in the pack; mindmap validates and decides. **Never fabricate a fact to complete a cluster — a relevant omission beats a forced page.**

## Hard guardrails (no phase may override)
1. **Additive only** — never rewrite/regenerate an existing page.
2. **No metadata rows** — mindmap phase-2 never runs inside this pass.
3. **No consolidation/redirects** — ever. (Mindmap's cannibalization phase is advisory-only and may run; it writes no edits.)
4. **"Owned by another engine" is NEVER a stop/drop reason.** Overlap is resolved solely by content-existence dedup (mutual — whoever writes it first wins).
5. **Winner protection lives in mindmap** — this pass adds no separate winner-protection filter.
6. **Cap: 25 new pages per run TOTAL**, across everything mindmap builds. Body enrichments don't count. Overflow is flagged "over cap — not built" and left un-ledgered so it re-competes next run.
7. **No external data in Lanes A/B** — only the Phase 0 GSC pull, local files and the ledgers.
8. **YMYL caution (binding in Phase 4c)** — every figure comes from the site's `src/lib/*` engine or a primary source (CFPB, Fed/FRED, IRS, FTC, SEC, BLS); never invent figures, rates, limits, statutes or advice. If a fact can't be grounded, drop the row instead of building.
9. **Digest email passes the site voice standard** like every Resend report.

## Email digest (ALWAYS sent) — write `/tmp/trend-pass-auto-<YYYY-MM-DD>.md` with these EXACT headings (include every heading even if empty — write "None this run")
Three top-level sections — `# Trends` (Lane A's verdict + what mindmap built from it), `# Query check` (Lane B's findings + what mindmap built from them) and `# Mindmap` (the brief, plus pages built from the top-10 queries directly) — then `# Run details`. Every shipped page/enrichment is listed ONCE, under the section of the finding it came from (`source: trend` / `coverage` / `top-10`).

```markdown
# Trends
## Trend verdict
<one of: "NEW TREND: <theme statement>" / "Trend already caught on <date>: <theme>" / "No clear trend" — plus the query/page evidence counts that triggered or failed the bar>

## Trend findings sent to mindmap (N)
- <suggested slug/angle> — <gap cell>

## Built from trend findings (N)
- **<Title>** → <live URL>

# Query check
## Coverage verdict (top-20 queries)
<counts: covered / uncovered — and the list of UNCOVERED queries sent to mindmap, or "All top-20 queries already covered">

## Built from query-check findings (N)
- **<Title>** → <live URL> (query "<query>")

# Mindmap
## Brief
<the 10 queries sent with clicks, the count of A/B findings attached, and the chart path reports/mindmap-pass/<date>-trend-lane-c.md>

## Built from top-10 queries (N)
- **<Title>** → <live URL> (query "<query>")

## Body enrichments (N)
- **<route>** — <section added> (source: trend / coverage / top-10)

## Flagged specs, not built (N)
- <slug> — <template/glossary/data-report spec path> (tool/calculator/quiz rows are built, not specced)

## Over cap, not built (N)
- <slug> — over the 25-page per-run cap. NOT ledgered — re-competes next run.

## Dropped by mindmap (N)
- <slug> — <source> — <reason: exists / ledger / winner protection / weak demand / SERP locked / metadata or redirect row / spec-only format (template/glossary/data report) / non-groundable YMYL fact / failed audit>

## Cannibalization advisory
<pairs mindmap's advisory phase flagged, or "None this run">

# Run details
## Ledger deltas
trends.md: <new trend row added, or "None — already-caught / no-trend run">
ledger.md: <KEPT/DROPPED rows appended, or "None this run">

## Keyword data
<the demand-ladder rung mindmap's BUILD-BRIEF used, e.g. "ahrefs (SEMRUSH units exhausted)">

## Audit
<mindmap audit result: X/Y passed; reverts and why>

## IndexNow
<URLs submitted + HTTP status, or "skipped — <reason>">

## Blocker (only if the run stopped early)
<what stopped it and the exact reason; omit on success>
```

**Email SUBJECT is fixed for this routine.** It is always `Trend (yes|no) / Query (yes|no) / Mindmap (yes|no)` and nothing else — pass it verbatim as `--headline`: `Trend yes` = at least one page shipped from a trend finding; `Query yes` = at least one page shipped from a query-check finding; `Mindmap yes` = at least one page shipped from the top-10 queries directly. The `--summary` stays the longer one-liner (it becomes the inbox preview) and leads with all three.

```bash
REPO="$(git remote get-url origin | sed -E 's#(git@github.com:|https://[^/]*/)##; s#\.git$##')"
BRANCH="$(git rev-parse --abbrev-ref HEAD)"; SHA="$(git rev-parse HEAD)"
.claude/scripts/send-routine-email.py --status <success|failure|no-changes> \
  --skill trend-pass-auto --site "<BASE_URL>" --repo "$REPO" --branch "$BRANCH" \
  --headline "Trend (<yes|no>) / Query (<yes|no>) / Mindmap (<yes|no>)" \
  --summary "Trend: <NO — no clear trend / YES — <theme>>. Query check: <NO — all top-20 already covered / YES — N page(s): <titles>>. Mindmap: <NO — nothing built / YES — N page(s), M enrichment(s)>.<deploy/verify note if anything shipped>" \
  --details-file /tmp/trend-pass-auto-$(date +%Y-%m-%d).md \
  --commit-sha "$SHA" --commit-url "https://github.com/$REPO/commit/$SHA"
```
No-changes/failure with nothing committed → `--commit-sha "" --commit-url ""`. Helper is best-effort; log to stdout on failure, never error the routine.

## What this skill MUST NOT do
- Never ask a human anything.
- Never let Lane A or Lane B build, write, or publish anything, or call any external API/data source (Autocomplete, SEMrush, Ahrefs, DataForSEO, SERP reads, extra GSC calls). They research and hand off.
- Never do trend-gap research on a trend that matches a `trends.md` row — Lane A reports the verdict only. (This does NOT stop the run — Lanes B and C still run.)
- Never put a finding into the research pack whose slug/intent appears in `ledger.md` as KEPT or DROPPED (an owner OVERRIDE row beats DROPPED; HELD rows never block — they re-compete every run).
- Never exceed 25 new pages in one run, under any reasoning.
- Never run mindmap's metadata phase (phase-2) or its own sitemap/summary/commit phases (7/8/9) inside this pass, and never consolidate, redirect, or rewrite existing pages.
- Never invent YMYL facts — figures, rates, limits, statutes, or advice.
- Never widen the *trend* input beyond the two top-10 lists (`coverage_queries[20]` plus additive `rising_queries`, `spillover_queries`, and `modifier_patterns` from the Phase 0 pull feed only Lane B and Mindmap Lane C).
- Never hardcode an API key into a committed file. Never commit secrets/.env. Never commit `dist/`.

## Reference
Breadth framework: `.claude/commands/trend-pass/_breadth-framework.md` · Pull: `scripts/trend_pass/gsc_pull_7d.py` (adds `coverage_queries[20]`) · Inventory: `scripts/trend_pass/slug_inventory.py` · Builder: `.claude/commands/mindmap-pass/` phases (via Phase 4c) · Ledgers: `reports/trend-pass/{trends,ledger}.md` · Content system: `CONTENT.md` + `.claude/commands/_content-standard.md` + `mindmap-pass/phase-4-audit.md` · Email: `.claude/scripts/send-routine-email.py`

## IndexNow Fallback Key (workflow-wide)

**Submit with the fleet helper first:** `python3 .claude/scripts/indexnow-submit.py --urls-file <list>` (or pass the URLs as arguments). It uses the key Bing accepts for this host (a few hosts are pinned to an older key, so the fleet key returns 403 there), tries api.indexnow.org, then www.bing.com, then yandex.com, and relays through layer3labs-web `/api/indexnow-relay` when the sandbox blocks those hosts. Exit 0 means accepted. Use the manual steps below only if that script is missing. Never POST to `api.indexnow.com`; that host does not exist.
On any IndexNow error (missing `public/<32-hex>.txt`, key not discoverable, 403/422), fall back to env `INDEXNOW_KEY` (default `dc557f6bfced447aa1a71771d8a0d24a`): create `public/<key>.txt` containing the key, commit+push before the POST, retry; if still failing, note the status in the digest and continue.
