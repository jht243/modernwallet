
<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->


<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->

# Phase 5 — Body text updates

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

Act on every **body** row in the chart. Do NOT touch titles, meta descriptions, or H1s (that was Phase 2). Internal linking is handled separately in Phase 6 — do not add links here beyond what a body section naturally contains. `git add` your work but do NOT commit.


## Content standard

> **HOW TO LOAD (MANDATORY — this is the only sanctioned way).** Run:
> `bash .claude/tools/load-standards.sh "<routine-name>" "<this-phase>"`
> and treat its ENTIRE output as the standard. The script prints `_content-standard.md`, `_anti-ai-language.md`, and `_experience.md` in full and appends the load receipt to `reports/standards-ledger.jsonl` in the same action — reading and proving-you-read are one step, so never open the files another way. `git add reports/standards-ledger.jsonl` with the run. If the script or any file is missing, STOP and report it.

**Load `.claude/commands/_content-standard.md` and apply it IN FULL.** It is the single source of truth for the medium gate, SEO and required page elements, depth floors, quality and sourcing, readability, voice and register, comparison, linking, the proprietary anchor, and neutrality. Start with its `## PREFLIGHT` section. There is no cherry-picking and no substituting your own standard.

**Also load `.claude/commands/_experience.md`** — it defines who "we" are on this site and is the ONLY source a first-person experience claim may draw on. If it is missing or its `## DOMAIN` is empty, STOP.

**Also load `.claude/commands/_anti-ai-language.md`** and apply its WRITER section; it outranks the content standard on any conflict.

Anything inline below this block is superseded by the canonical files above.

---

Update the body text now, but I don't want you to totally recreate the page using scripts. I'd like you to keep the same page, but update it with your suggestions you identified prior. DO NOT recreate the page via script, only make updates where needed.

---

Make the edits in place (targeted Edit operations on the existing file), preserving everything not called out by the chart. Then `git add`, and do not commit.

---
## ▶ WHEN THIS PHASE IS DONE — AUTO-CONTINUE. DO NOT ASK THE USER.
The moment this phase's reviewer gate PASSES, immediately begin the next phase in the SAME turn. Do NOT stop. Do NOT print "Want me to proceed?", "Should I continue?", "Next: Phase X", or any question or hand-off that waits for a human reply.

The `/keyword-gap-pass` run has EXACTLY TWO human stops, and this phase is NOT one of them:
- Stop 1: the Phase 0 manifest approval (before any edits).
- Stop 2: the Phase 8 summary approval (before the push).

Everything between those two — including this phase — runs automatically. The reviewer gates are adversarial SUBAGENTS, not human checkpoints; a passing gate means YOU proceed on your own. Keep going until you reach Stop 2 (Phase 8).


## Anti-AI language — applies to every sentence you ADD here (MANDATORY — added 2026-08-17)

Body-text updates are additive prose, held to the **same** anti-AI-language bar as net-new pages. The Phase 4 audit only re-reviews net-new pages — it does **not** re-scan body edits — so a tell you introduce here ships unaudited. Load `.claude/commands/_anti-ai-language.md` and apply its **WRITER** section to every sentence you add. If the file is missing, STOP and report it.

