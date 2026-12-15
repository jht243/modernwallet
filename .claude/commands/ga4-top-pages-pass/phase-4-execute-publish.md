
<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->


<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->

# Phase 4 — Execute (capped) + publish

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

**New pages (lanes A/B) and on-page tools (lane E) are built by `/mindmap-pass`, not here** — section 8 hands every surviving A/B/E candidate to it as one brief (MINDMAP HAND-OFF, 2026-10-25). This phase writes and ships the edits to existing pages itself: **body/FAQ enrichments** (lane C) and **metadata rewrites** (lane D). No trend ledger exists in this pass — the two ledgers are the shared candidate ledger and this pass's page-audit ledger.

## 1. Apply the cap (the only one — per source page)
- **≤10 new pieces of content per audited page** (new pages + tools spawned from that page's audit, combined): take that page's top 10 such survivors by evidence rank; anything beyond 10 for that page → append to `reports/trend-pass/ledger.md` as **DEFERRED** (tagged `source: ga4-top-pages`, with the source page's route), drained via Phase 1's deferred-drain path, still re-passing Phase 3 first.
- **No other cap.** Enrichments and metadata rewrites are edits to existing pages (not "new pieces of content"), so they are not bounded by the per-page 10 and have no run-wide ceiling — every enrichment/metadata/tool candidate that cleared Phase 3 ships. A metadata rewrite still requires that page's GSC `underperforming` + `rewrite_recommended` verdict (Lane D's trigger, quoted in the digest) — that is a correctness condition, not a numeric cap.

## 2. Write the content — EVERY action passes BOTH Stage 3 and Stage 4 (no exceptions)
Every action type below — **enrichment sections and metadata rewrites** — must go through both stages before it can reach the commit (new pages and tools go to mindmap in section 8, which runs its own generate + audit):
- **Stage 3 (write):** author it per the verbatim content-generation prompt guide in `.claude/commands/seo-gsc-pass/phase-3-new-content.md` **if that skill is present in this repo**; otherwise apply the equivalent standard inline — research-first, E-E-A-T, real answers, correct internal linking, the site's voice.
- **Stage 4 (audit):** it must then clear the adversarial audit in `.claude/commands/seo-gsc-pass/phase-4-audit.md` **if present**; otherwise run an equivalent adversarial review inline (a reviewer that did not write it tries to find thin/wrong/duplicate content and rejects on any hit).

Anything that fails Stage 4 after 2 retries is reverted + logged **DROPPED** ("failed audit"); a partial batch still ships. Nothing — not even a single metadata title — ships without passing both stages.

Per action type (how the two stages apply):
- **Enrichments & Internal-Proof Upgrades (Lane C)** — Stage 3 writes each new section via `content_gen.py section` (APPEND / SPLICE only — never rewrite, reorder, or delete existing copy; preserve all paid placements intact).
  - When fulfilling a **Commercial / Product Internal-Proof Upgrade**, the generated section (180–250 words) must walk through a concrete **three-scenario cost, workload, or spec breakdown** grounded strictly in the CLOSED FACT LIST, state an explicit **break-even counterexample** (when to skip or choose a cheaper/simpler option), and link naturally to an existing matching calculator/tool on the site when one exists. On Amazon hardware or `/gear/` routes, NEVER write dollar prices (`$`) — use verified manufacturer physical specs only. Never mention `"Dapper Labs"`.
  - When fulfilling a missing **Publisher's Take / Editor's Note** (ONLY when `.claude/reviewer-voice-profile.json` exists in the repo; NEVER on the 4 physician-reviewed medical sites `longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`, and NEVER write inside `.claude/` at runtime), register a crisp 2-sentence route-specific editorial takeaway via `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "<route>" --note "<2 crisp natural sentences>"` (and verify with `lint-reviewer-note`). **Numbers are optional** inside `Publisher's Take` / `Editor's Note` — never require forced statistics inside the note.
  - Stage 4 audits every new section and ReviewerNote.
- **Metadata (Lane D) & Strict Date Honesty (NO Fake Backdating)** — Stage 3 drafts the title/meta-description per the standard's metadata guidance, grounded in the page's real GSC `top_queries`. Stage 4 audits it — the new title must match the page's actual intent AND the `underperforming` evidence, or it's DROPPED.
  - ‼️ **NO FAKE FRESHNESS / NO BACKDATING:** Bump a page's visible `updatedDate` / `updated` / `lastUpdated` / `last_generated_at` field **ONLY** when substantive new body sections or verified fact corrections ship on that page — **NEVER** bump visible page dates for metadata-only (`metaTitle`/`metaDescription`) rewrites or when only registering a `ReviewerNote`. Never touch `publishedDate`.
  - ‼️ `canonicalOverride` must NEVER be set to `undefined` anywhere (breaks static export).

## 3. Sitemap + build check
Run typecheck AND `next build` (Node 20) — the undefined-serialization hazard makes tsc alone insufficient. Mechanical fixes only; otherwise revert the offending change (digest: "build revert").

## 4. Ledger writes (before the commit, so they ship in it)
- `reports/trend-pass/ledger.md`: one row per candidate touched — **KEPT** / **DROPPED** (+reason) / **DEFERRED** (over-cap only), all tagged `source: ga4-top-pages`.
- `reports/trend-pass/ga4-page-audits.md`: one row per page audited tonight — route, date, views-at-audit, per-lane action counts, deferred remaining. This is what enforces the 7-day cooldown next run.
- Run report `reports/trend-pass/<YYYY-MM-DD>.ga4.md`: per-page verdict table, lane outcomes, candidate dispositions.

## 5. Stale-base check → commit → push (concurrent-cron clobber hazard)
Radar crons commit to main mid-session. Before committing:
```bash
git fetch origin && git status
git diff --cached HEAD --numstat   # NO deletions you didn't make
```
Remote moved → rebase/re-stage so the commit contains ONLY this run's changes. Any staged deletion of an untouched file = stale base — fix first. Single commit:
`ga4-top-pages-pass <date>: M enrichments, K metadata across P audited winners; N new-page/tool rows sent to mindmap`, then deploy to the authorized branch: `git fetch origin main && git rebase origin/main && git push origin HEAD:main` (see the launcher's Git model — `main` is this repo's authorized nightly deploy path). This runs only after the Phase 4 audit passed.

## 6. Verify 200s + IndexNow
After the deploy settles, `curl -s -o /dev/null -w "%{http_code}"` every new AND every edited URL — all must be 200 before IndexNow (an enrichment that 404s its page is a rollback, not a skip: revert that page's change, re-push). Submit new + changed URLs to IndexNow (fallback key block in the orchestrator). Other non-200s: digest + skip from IndexNow, do NOT roll back the whole run.

## 7. Digest
Assemble the details file and send per the orchestrator's Email section, after section 8 — its "Pages shipped" and "Tools built" sections come from the mindmap chart.

## 8. Hand new pages + tools to /mindmap-pass
Every lane A, B and E candidate that survived Phase 3 and the per-page cap goes into ONE brief, as returned: the winning page it came from (route, views, channel split), lane, proposed slug and format (`article` / `comparison table/database` / `interactive tool` / `calculator` / `quiz/assessment`), and the evidence (autocomplete query, GSC query). No filtering, no judging. Start the brief with these lines, verbatim, then the candidates:

> Source: GA4 top-pages audit for <BASE_URL>. Each item is a page or tool that one of our 10 most-visited pages (last 24h, all channels) is missing — a spoke/sibling, a comparison/alternatives/worth-it page, or an on-page tool — already checked against the site's pages and the shared candidate ledger. Roundups are objective and the business is never a ranked option (`.claude/commands/_roundup-blend.md` §3).
> Unattended run: save the chart to `reports/mindmap-pass/<YYYY-MM-DD>-ga4.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.

```
/mindmap-pass <the brief>
```
Then, from the finished chart, append one `reports/trend-pass/ledger.md` row per sent candidate — **KEPT** (mindmap built it) or **DROPPED** (+ mindmap's reason), tagged `source: ga4-top-pages` — commit, and deploy with `git fetch origin main && git rebase origin/main && git push origin HEAD:main`. No sent candidates → skip this section.

## Updated-page date-honesty rule (MANDATORY — NO fake freshness / NO backdating)

**Editors & Auditors:** Bump an existing page's visible "last updated" date (`updatedDate`, `updated`, `dateModified`, `last_generated_at`, etc.) and JSON-LD `dateModified` to the run date **ONLY when substantive rendered body content changed** (a new body/FAQ/scenario section or a verified factual correction). **NEVER bump visible updated dates on metadata-only (`title`/`metaDescription`) edits, internal-link-only additions, ReviewerNote-only registrations, or non-rendering technical fixes** — bumping dates without real substantive body changes fakes freshness. Never modify `publishedDate`.
