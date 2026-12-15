
<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->


<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->

# Phase 3 — Execute: apply the prescriptions, then prove the build

<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`) inside the article body; (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-to-3-sentence *Publisher's Take* (`>=18w`, numbers optional) in Jonathan's calm, direct executive advisor voice** (10–22 words per sentence, one high-level business or buyer takeaway explaining why the owner cares, zero `"after month one / biggest trap / walk away"` clichés or stuffed pricing recaps) generated via `mindmap-tracks.py generate-reviewer-note --route "<route>" --title "<title>" --register --also-bare-alias` (or `register-reviewer-note`) under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


> **‼️ GOVERNING RULE — ENRICHMENT PROSE IS GENERATED BY THE API WRITER (2026-09-06).** This phase
> adds to or rewrites parts of EXISTING pages. **Any reader-facing addition longer than ONE
> sentence — an FAQ answer, a new section, body paragraphs, an answer block, an expansion, a
> rewritten section or intro — is generated with `scripts/lib/content_gen.py section` per the
> "Enrichment" chapter of `.claude/commands/_content-generation.md`, never written in-context.**
> You still choose WHAT to add and WHERE, assemble the closed fact list + closed URL list, hand
> the writer the page's CURRENT text, run the generator, then splice the verified draft in with a
> targeted `Edit` (TS/JSON stores: one paragraph → one `content[]` string / the FAQ `answer`
> field, no re-wording). Commit the `<slug>--<section-id>.md.meta.json` beside the draft. The
> reviewer gate below audits the addition with the fact list beside it, exactly as before.
> **Exempt (write in-context, `_anti-ai-language.md` still applies):** titles, descriptions, a
> single clarifying sentence, an internal-link sentence, a number/date correction, alt text,
> schema fields. Every instruction below that says "write", "draft", "add a section/answer" means
> "generate it through the section command"; the prose rules below are the writer's system
> prompt, not a licence to write the prose yourself.

Apply every prescription from Phase 2, one page at a time. Every word of new prose is written to the Stage-3 standard: `.claude/commands/seo-gsc-pass/phase-3-new-content.md` **if present** (research-first, E-E-A-T, answer-first, readability, internal linking); otherwise apply that standard inline. Nothing in this phase publishes — Phase 4 audits first.

## Mechanics per prescription type

### `REWRITE_SECTION`
- Replace ONLY the prose inside that one section, in place, in the page's source (data-file entry / markdown / template — wherever Phase 2 found it). Heading stays; position stays; every other section stays byte-identical.
- The new prose must deliver the content brief: specific, verified facts — numbers, names, steps, dates, trade-offs. Answer within the first two sentences; no filler openers ("In today's fast-moving world of…" is an instant Phase 4 kill).
- **Fact discipline:** every claim traces to the brief's verification. An old claim you could not verify does NOT survive into the rewrite.
- Length: whatever delivering the answer takes — a rewrite may be shorter than the filler it replaces, but the page's total information content must go UP, never down (Phase 4 checks this).

### `APPEND_SECTION`
Append after the last body section (before any FAQ block, matching the site's section order conventions), one section per prescription, answering its sub-intent completely. Same write standard.

### `ADD_LINKS`
Weave each link into an existing sentence where the reader's next question naturally arises — or add ONE short transitional sentence where no anchor point exists. Use the site's internal-link syntax/component exactly as sibling pages do. Verify every target route exists in the inventory AND returns content in the repo (a route in the inventory that was reverted upstream is a 404 waiting to ship).

### `EMBED_TOOL`
Build per the Phase 2 spec: working client-side logic (no fake outputs, no new dependencies, no secrets), placed where the prescription says, styled like the site's existing interactive components. All on-page copy (intro, labels, result text) meets the write standard.

### `REWRITE_METADATA`
Edit title/meta-description in the page's data record only. ‼️ NEVER emit `canonicalOverride: undefined` — omit the key entirely (it silently 404s the whole static export; tsc cannot catch it).

## Formatting hazards (all mandatory)
- **Apostrophes:** escape (`\'`) or double-quote every apostrophe inside single-quoted generated strings — one unescaped apostrophe fails the whole build and every deploy after it.
- **Byline:** never in body prose — it renders from the header + JSON-LD.
- **First-mention links:** first mention of any external company/product/model links to its official site UNLESS the project's auto-link registry covers it (layer3: `ENTITY_LINKS` in `src/utils/sectionContent.tsx` — CHECK the registry, never assume). Recurring new entity → note "registry candidate" in the digest; hand-link for now. Never hand-write a referral URL.
- **Inline CTA:** the site's standard CTA component below the first body section stays exactly where it is.

## Build gate (before Phase 4)
Typecheck AND full `next build` (or the repo's build command) — **Node 20** (`export PATH="/opt/homebrew/opt/node@20/bin:$PATH"` locally; cloud images default correctly). tsc alone is insufficient (undefined-serialization + apostrophe hazards only surface in the build). Build failure → fix mechanically if trivial (an escape, a missing comma); otherwise REVERT the offending page's edits entirely, log DROPPED ("build revert"), continue with the rest.

## Output
The edited working tree + per-page change manifest (files touched, sections rewritten/appended with before/after word counts, links added with targets, tools built, metadata diffs) → `phase-4-audit-publish.md`. **No commit yet.**


