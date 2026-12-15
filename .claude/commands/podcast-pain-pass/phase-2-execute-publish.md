
<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->


<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->

# Phase 2 — EXECUTE + PUBLISH (via the site's OWN content engine)

<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`) inside the article body; (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-to-3-sentence *Publisher's Take* (`>=18w`, numbers optional) in Jonathan's calm, direct executive advisor voice** (10–22 words per sentence, one high-level business or buyer takeaway explaining why the owner cares, zero `"after month one / biggest trap / walk away"` clichés or stuffed pricing recaps) generated via `mindmap-tracks.py generate-reviewer-note --route "<route>" --title "<title>" --register --also-bare-alias` (or `register-reviewer-note`) under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


<!-- podcast-no-circuit-breaker-hold-v1 -->
**No candidate-count circuit-breaker hold (2026-11-13 fleet rule):** Never hold, abort, or skip shipping because `validated_terms.json` or surviving chart rows exceed 10, 15, 20, or 30, and never write `HOLD-chart.md` for candidate volume. When more candidates survive than a single run's `BUILD_CAP` (10–15 pages), auto-approve and ship the top `BUILD_CAP` highest-volume uncovered pages in this run and queue the remaining rows in `reports/podcast-pain-pass/ledger.json` (`deferred_rows` / `validated_terms_overflow.json`) for the next run. This rule supersedes any older 10/20/30-term circuit-breaker wording in prompts or phase files.
<!-- /podcast-no-circuit-breaker-hold-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


Input: the auto-approved chart from Phase 1. This routine does NOT carry its own page generator — it hands the chart to **this repo's existing content engine**, exactly as `trend-pass-auto` does. Do not invent a new page shape.

## ‼️ BUILD THROUGHPUT + INCREMENTAL BACKLOG (BUILD_CAP = 15) — no approved page is ever stranded
Two mechanisms together (the checkpoint is what actually guarantees safety, so the cap can be generous):
1. **Incremental backlog checkpoint (the real safety net):** at the START of Phase 2, write EVERY approved row (deferred-backlog rows first, then newly-mined by descending SEMRUSH volume) into `reports/podcast-pain-pass/ledger.json` under `deferred_rows`. Then build one at a time (parallelize the writer subagents, but register/record serially); **after each page is published + 200-verified, remove it from `deferred_rows`.** If the session ends for ANY reason (budget, error) part-way, `deferred_rows` already holds exactly the unbuilt remainder — Phase 1 drains it FIRST next run. Nothing is stranded, no matter how many pages a run approves.
2. **Soft cap (BUILD_CAP = 15):** attempt up to **15 pages this run** — enough to ship a big week in one go. Approved rows beyond 15 just stay in `deferred_rows` for the next run. This is a throughput ceiling, not a content cap — tune it to how many pages a cloud session reliably completes (start at 15).
There is NO survivor-count circuit-breaker hold: whenever total approved rows exceed BUILD_CAP, build and ship the top BUILD_CAP pages in this run and keep the rest in `deferred_rows` for the next run (never hold or stop the run).

## 1. Write the content — additive, via the repo's own approach
For each KEPT row, discover this repo's add-a-page mechanism (Phase 0 site-facts: additive data file / markdown / content dir / bundled generator on this Flask + SQLite site) and use **`.claude/commands/seo-gsc-pass/phase-3-new-content.md` VERBATIM** as the writing prompt, then audit via **`.claude/commands/seo-gsc-pass/phase-4-audit.md`**. Constraints:
- **Additive only** — new routes only; never edit/rewrite an existing page.
- Match the site's existing page shape, voice, internal-link patterns, and CTA/disclosure standard. Internal-link each new page up to its `hub`.
- **YMYL health — this is the hard rule.** Ground every factual/medical claim in the repo's own sourced content or a reputable primary source (link the first mention per the first-mention rule). NEVER invent dosages, lab ranges, statistics, or treatment advice. The mined pain sentence anchors *search intent only* — never present it, or anything derived from a podcast, as medical fact. If a claim can't be grounded, drop the page (flag it) rather than guess. Include the site's standard medical disclaimer.
- Pages failing audit after 2 retries are reverted (flagged "failed audit"); a partial batch still ships.

## 2. Sitemap + build check
Update the sitemap for new routes (follow the repo's existing generation — do NOT hand-edit if build-generated). Run the repo's typecheck/build if present; mechanical fixes only, else revert the offending page.

## 3. Ledger writes (before the commit)
- `reports/podcast-pain-pass/ledger.json`: append every shipped slug to `shipped_slugs`; the dedup reviewer treats these as covered next week. (Processed episode GUIDs were already written by `pull_new_episodes.py`.)
- Save `reports/podcast-pain-pass/run-$DATE/summary.md`: episodes pulled per show, pain clusters found, validated terms, what shipped (with routes), what was deduped, deferred_rows backlog notes.

## 4. Stale-base check → commit → push
Other crons commit mid-run. `git fetch origin && git status`; after staging your files by explicit pathspec, `git diff --cached HEAD --numstat` must show NO deletions you didn't make. Single commit `podcast-pain-pass-auto <date>: N pages from <shows>`; push per the trigger (publish-to-main override — `git fetch origin main && git rebase origin/main && git push origin HEAD:main`, retry rebase up to 3×; on unresolved conflict push the ephemeral branch + email a manual-merge note, never force-push main).

## 5. Verify 200s + IndexNow
After deploy settles (poll a few min), curl each new URL — all 200 before IndexNow. Submit new URLs to IndexNow (fallback key `dc557f6bfced447aa1a71771d8a0d24a` if the site key file is absent). Non-200 → report, skip from IndexNow, do NOT roll back.

## 6. Email `success`
Assemble the details file and send per the orchestrator's Email section.

**‼️ The details file MUST list every new page — this is non-negotiable.** The email helper's `clean_details` strips analytics/roster/table noise and keeps only "what changed" sections, so the new-page list must be under a surviving heading (`## New pages shipped`) with this EXACT shape — one `[Title](FULL-URL)` bullet per page, using the **full absolute URL** you just 200-verified (a markdown link's target is NOT host-resolved, so a bare `/route` here would render as a broken relative link — always paste the complete `https://…` URL):

```markdown
## New pages shipped
- [Magnesium for Sleep](https://www.themetabolicjournal.com/guides/magnesium-for-sleep)
- [Magnesium Glycinate vs Citrate](https://www.themetabolicjournal.com/compare/magnesium-glycinate-vs-citrate)
- [Magnesium Deficiency Symptoms](https://www.themetabolicjournal.com/symptoms/magnesium-deficiency)
```

Rules for this section:
- **List ALL of them** — one bullet per page actually shipped this run, never a truncated/"top N" subset, never a count-only summary line ("1 new page"). If 15 pages shipped, all 15 bullets appear.
- Each bullet is `[Human title](https://www.themetabolicjournal.com<route>)` using the exact route from `shipped_slugs` + the live host, so every page renders as a clickable link.
- If the run also updated existing page bodies, add a second section titled EXACTLY `## Updated pages` (this heading survives the filter — `## Body updates` does NOT) listing each as a `[Title](FULL-URL)` bullet the same way.
- If ZERO pages shipped (empty/no-changes run), send `no-changes` — there is no New-pages section to build.
