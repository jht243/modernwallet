<!-- workflow-source-freshness-v1 -->
**WORKFLOW SOURCE FRESHNESS — required before every routine.** Before reading routine instructions, editing files or publishing, run `bash .claude/tools/workflow-start.sh` from each active repository. In cloud runs use `bash .claude/tools/workflow-start.sh --cloud`. Local isolated checkouts must include current uncommitted/unpushed source instructions, code, configuration and dependencies; cloud checkouts must match the live published default branch, not a cached remote reference. Cloud cannot see unpublished laptop files: ship reviewed workflow changes before expecting cloud to use them. Missing helpers, failed verification or stale inputs block the affected repository; resolve/integrate the listed dependencies while preserving unrelated work, then recheck. Never bulk-copy dirty files, bypass the check, invent a passing receipt or publish inherited changes without their required review. The check permits this run's own edits after a verified start. Preserve all existing scope, exclusions, schedules, approvals and publication rules. Non-repository tasks have no checkout to check. No new human approval gate.
Run startup as a standalone command and inspect its actual exit code; never pipe it through head/tail/tee or continue after failure.
Startup returns a fresh `runId` after verification; pass it via `--run-id` to this run's later startup checks and every `workflow-preflight.py prepare`. Never reuse an old run ID for a new routine, including in the same chat. A runner may instead supply a fresh per-invocation `WORKFLOW_RUN_ID` consistently.
<!-- /workflow-source-freshness-v1 -->

# Phase BUILD-BRIEF — Generate the chart from a free-form input brief (SEMRUSH-validated)

<!-- keyword-discovery-bounds-v1 -->
**Discovery limits:** `expand --limit N` returns up to N provider ideas PLUS N unique autocomplete ideas (at most 2N, default N=20). This is a per-source batch bound, not a chart/page quota or coverage guarantee. Keep existing provider pins and spending caps. Save raw outputs; filter off-topic matches before ranking, validate exact shortlisted phrases, and record counts by source, rejected topics and the stop/widen reason. If relevant families remain unexplored, prefer free question-prefix mining or narrower seeds before raising the limit. When `docs/model-launch-page-family.md` exists on an AI-model launch brief, its Lean Launch Set overrides legacy Tier-0 lists and Lens-3 `-alternatives`: set `modelLaunch: {level, modelSlug}` (`small`/sub-tier = 3 new pages max `{model}-explained`, `{model}-pricing`, `{model}-vs-{prev}`; never `-alternatives` or `-for-business`; manual caps are ceilings, never quotas). Never terminate other runs with a broad process-name kill; use this run's task ID/PID.
<!-- /keyword-discovery-bounds-v1 -->


<!-- mindmap-visible-checks-v1 -->
**Approval chart: completed preparation only.** Follow `_workflow-checkpoints.md`, “Approval chart — completed preparation only.” Finish applicable instruction reading, primary-source research, duplicate review, testing/evidence decisions, and takeaway briefs BEFORE showing the chart. Show one **Preparation check** row: `✅ Passed` linking readiness evidence (or `❌ Failed` with specific failures blocking approval). Keep Phases 1–9 as future execution; never show pending cells. Unattended `*-auto` callers — AND manual `/mindmap-pass` runs on AI `modelLaunch` briefs (`docs/model-launch-page-family.md`, where the launch page family is deterministic) OR briefs backed by a concrete vendor announcement/blog/release URL or named product/feature/agent launch — build and independently review `preparationMode: "full"` (`## New-page briefs` + link inspections) upfront before Phase 0 (running Round-2 `CHART-REVIEW` when Round 1 flags math, duplicate, source, or scope defects) so human approval goes straight to `WRITE` with zero post-Phase-0 double-review. General open-ended manual `/mindmap-pass` runs without a concrete release URL or named product launch use `preparationMode: "fast-scope"` (`## Scope briefs` inline in saved and displayed charts) before the Phase 0 human gate, then expand `preparationMode: "full"` for approved rows right after approval before Phase 3 writing. Approval remains the sole human gate.
<!-- /mindmap-visible-checks-v1 -->


<!-- workflow-checkpoints-v1 -->
**Complete instructions and rule application:** Before substantive content planning, writing, audit or publication, follow `.claude/commands/_workflow-checkpoints.md`. Use `.claude/tools/workflow-preflight.py` to deliver the current phase and required contracts in complete bounded chunks, then pass its completeness/freshness check. The existing chart reviewer and independent Phase 4 reviewer must audit application with artifact evidence, including source provenance, local exclusions, visible attribution, intent-based takeaways and consistent tested labels. Follow the sibling `_rendered-page-audit.md`: finish central source research before the preparation PASS; audit the complete rendered pages after all template/affiliate/link changes, block inherited contradictions affecting the answer, and verify exact reviewed output live with `rendered-audit.py` before closing deployment and measurement records. Install that contract and helper with the checkpoint dependencies. A read-only reviewer may write internal evidence receipts without editing content. Delivery receipts are not proof of understanding or an audit PASS. Keep existing phases and the sole Phase 0 human gate. Global routines resolve/install the sibling shared checkpoint contract and helper into the active project while preserving local rules.
<!-- /workflow-checkpoints-v1 -->


<!-- decision-evidence-v1 -->
Before selecting expansion work, read available outcomes in `reports/content-evidence.jsonl` and the linked growth records. Reuse the existing reader-question/demand checks; do not add another intent quota. Prefer demonstrated useful approaches where the evidence transfers, retain inconclusive labels, and avoid duplicating existing tools or topics. Phase 3 confirms the evidence and presentation before writing; a tool idea alone is not a growth case.
<!-- /decision-evidence-v1 -->

<!-- fleet-evidence-contract-v2 -->
**Shared evidence and takeaway rules:** Read the active project's `.claude/commands/_decision-evidence.md` and `_testing-labels.md` before planning, writing, enriching, auditing or publishing substantive content. These contracts govern original analysis, honest visible attribution, intent-based takeaways and tested-label decisions, including work handed to mindmap by another routine. Apply them inside the existing Phase 3 / independent Phase 4 process; no separate workflow or extra human gate. Preserve site permissions, medical/psychedelic and all other exclusions, required professional review, existing sufficient verdicts and the no-addition branch. Local eligibility or an old TESTED template never proves a test happened. If this is a global routine, resolve its sibling shared contracts and install them in the active project before use while preserving local rules. These requirements supersede older blanket testing licenses, copied methods and automatic year/label instructions.
<!-- /fleet-evidence-contract-v2 -->

This is Step 1 of `/mindmap-pass`. It replaces seo-gsc-pass's "build chart from 5 GSC screenshots" step. Instead of reading GSC keyword screenshots, it reads **whatever the user handed you** — free text, an image, a chart/screenshot of data, a pasted news article, a URL, or a half-formed "here's a thought" — interprets it into concrete topics the user wants on the site, **validates and expands that intent through the keyword demand ladder (best available provider PER FIELD, plus Google Autocomplete on top of every call)**, reads the LIVE SERP for the surviving cluster heads, clusters the demand, and produces the **same machine-readable chart** the rest of the phases (0–9) consume unchanged.

Run this phase **only when** Phase 0 cannot find a chart at `reports/mindmap-pass/<TODAY>.md`. If today's chart already exists, or the user passed a chart path argument, skip this phase and let Phase 0 load it.

This phase produces the file Phase 0 then loads. Once it is saved, control returns to Phase 0 for selection, staleness check, parsing, and the manifest gate.

## The input can be ANYTHING — capture it first, do not ask for GSC data
Unlike `/seo-gsc-pass`, this workflow does **not** want GSC screenshots. Its input is the user's own brief about what they want added to the site. Accept and handle every input modality present in the current conversation:

- **Free text / a "random thought"** — e.g. "I think we should own the 'AI receptionist for dental offices' angle." Treat the text as the statement of intent; extract the topics, entities, audiences, and angles inside it.
- **An image** — read it. A **photo/screenshot of a whiteboard, slide, or notes** → OCR/transcribe the concepts. A **chart or data screenshot** (e.g. a trend graph, a competitor's traffic table, a keyword list) → read the axes/labels/rows and pull out the themes and any entities named. A **product/marketing screenshot** → identify what product or topic it depicts.
- **A pasted news article or URL** — extract the story's entities, claims, and the emerging theme; treat "what would a searcher look up after reading this?" as the seed set. If it's a bare URL and fetching is available, fetch it; otherwise work from the text the user pasted.
- **A collection / cluster the user typed** — e.g. a list of topics or keywords. Treat each as a seed.
- **A mix** — e.g. an image plus a sentence of context. Merge them into one intent.

**If NO input is present** (no text beyond the bare command, no image, no article) AND no chart exists → **STOP** and ask the user to paste the text / attach the image / drop the article or link describing what they want added. Do NOT invent a brief.

Write a short **Interpreted brief** paragraph at the top of your working notes (and later into the saved chart's frontmatter/source line): 2–4 sentences restating, in your own words, what the user wants added — the topics, the audience, the angle, and the input modality it came from. This is what everything downstream is validated against; if your interpretation is wrong, the user catches it at the Phase 0 manifest gate.

## API key (read from environment — NEVER embed in this file or the saved chart)
- **DATA SOURCE IS SEMRUSH, THEN DATAFORSEO — USER RULES 2026-10-20 + 2026-11-02, overrides every provider line below.** This pass never uses Ahrefs (no Ahrefs API, no Ahrefs MCP). Prefix EVERY `scripts/lib/keyword_data.py` call with `KEYWORD_PROVIDERS=semrush,dataforseo` (in Python, set `os.environ["KEYWORD_PROVIDERS"] = "semrush,dataforseo"` before the first call), so volume, KD and expansion come from SEMRUSH first and DataForSEO only when SEMRUSH has no key, no units or errors. The SEMRUSH reports this file names (`phrase_these`, `phrase_kdi`, `phrase_related`, `phrase_fullsearch`, `phrase_questions`) are what `volumes()` / `expand()` call — never hand-roll them. Live SERP / PAA / AI Overview comes from `scripts/lib/serp.py` (DataForSEO — SEMRUSH has no live SERP). If both are unavailable or capped, the helper drops to the labelled autocomplete estimate — never to Ahrefs. Check with `KEYWORD_PROVIDERS=semrush,dataforseo python3 scripts/lib/keyword_data.py status` (ahrefs must read `off`).
- **Keyword demand comes from the shared ladder, not a single API.** Call `scripts/lib/keyword_data.py` (`volumes()` / `expand()`), which picks the best usable provider for each field automatically (pinned to SEMRUSH then DataForSEO for this pass — see the rule above) and always adds live Google Autocomplete on top. Read `.claude/commands/_keyword-demand-ladder.md` before this phase. Do NOT hand-roll a SEMRUSH call and do NOT hardcode a key — the helper reads `$SEMRUSH_API_KEY` and `$DATAFORSEO_B64` (or `$DATAFORSEO_LOGIN` / `$DATAFORSEO_PASSWORD`) from the environment (`us` database by default; override with `SEMRUSH_DATABASE`).
- **Do not over-read DataForSEO KD or volume (fallback rows, `source: dataforseo`).** Its KD is modeled, not link-graph calibrated; its volume comes from Google but is rounded into buckets with close variants merged. Trust cluster totals over single rows, and never drop a row on a DataForSEO KD alone.
- **DataForSEO controls:** `DFS_ENABLED=0` removes it from every ladder; `DFS_MAX_COST_USD` (default `$2.00`) caps per-process spend, demoting the field rather than overspending. (GSC performance data may still be consulted later, in the execution phases' metadata gates — that is a separate signal, not keyword discovery.)
- **NEVER stop this pass because a key is missing or dry.** The helper demotes a rung and continues. If a phrase has no provider volume, keep going and label that row `source: estimate (autocomplete) — NOT measured`, carrying the band rather than a point figure. Apply floors with `passes_floor()`, and state the rung that ran in the summary (`keyword_data.notes()`). Fabricating a volume number, or inventing a keyword phrase, remains forbidden at every rung.
- If you must call SEMRUSH from a shell, prefix so the key never lands in shell history/logs (e.g. `SEMRUSH_API_KEY="$SEMRUSH_API_KEY" python scripts/semrush_ai_seo_research.py ...`).

## API budget discipline (SEMRUSH costs credits — use it moderately)
Be deliberately economical; do not hammer the API.
- **One pull per seed / phrase.** Expand each seed once (`phrase_related` / `phrase_fullsearch` / `phrase_questions`), validate each candidate once (`phrase_these` for volume/CPC, `phrase_kdi` for difficulty). Batch phrases with `;` joins (both `phrase_these` and `phrase_kdi` accept a `;`-separated `phrase` list) instead of one call per keyword.
- **Only look up metrics for real candidates**, not every raw expansion result. Filter to plausible, on-mission phrases first, then validate that shortlist.
- **Keep the seed set tight** (a handful of seeds derived from the brief). Cache intermediate JSON/CSV under `reports/mindmap-pass/` and read from it instead of re-querying.
- Prefer free signals (the Autocomplete tool, web search, the codebase, the target-keyword doc) for judgment calls; spend SEMRUSH credits only where a real metric is needed.

## SEMRUSH report types (same endpoint the repo scripts already use)
| Need | `type=` | Notes |
|---|---|---|
| Volume / CPC / competition for exact phrases | `phrase_these` | Batch with `phrase=a;b;c`. The primary validation call. |
| Keyword difficulty (KD) | `phrase_kdi` | Batch with `phrase=a;b;c`. |
| Related-keyword expansion | `phrase_related` | Per seed; cap with `display_limit`. |
| Broad-match expansion | `phrase_fullsearch` | Per seed; cap with `display_limit`. |
| Question-format expansion | `phrase_questions` | Per seed; the "what/how/can/is" long-tail. |
| Who ranks (SERP / competition read) | `phrase_organic` | Per top candidate — tells you how contested the term is and who owns it. |

Free live-demand miner (no SEMRUSH credits, real Google data) — run it on every core seed to widen long-tail/question coverage:
```bash
python3 .claude/tools/autocomplete-paa/autocomplete.py \
  --seed "<seed phrase from the brief>" \
  --mode all \
  --csv reports/mindmap-pass/<TODAY>.autocomplete.<seed-slug>.csv
```
`--mode all` runs the 10 question-prefix sweep + the a–z alphabet sweep and dedups; output is `seed,suggestion,via` CSV. Treat every row as a Lens-2 candidate. If the project has a tracked-keyword inventory file, pass `--inventory <that file>` so new suggestions are appended (deduped) to THIS project's inventory only.

---

## ► ANALYZE THE BRIEF THROUGH THREE MANDATORY LENSES — ALL RUN ON EVERY PASS

- **Lens 1 — Direct intent (what the user explicitly wants added).** Parse the interpreted brief into the concrete topics/pages the user is actually asking for. For each, derive the exact keyword phrase(s) a searcher would use, **validate them on SEMRUSH** (`phrase_these` + `phrase_kdi`, and `phrase_organic` on the strongest to read competition), and shape each into a chart row with a real target. This lens honors the user's request literally.
- **Lens 2 — Adjacent-demand discovery (CORE TENET — never skip).** The brief is a seed, not a ceiling. Expand around it with SEMRUSH (`phrase_related` / `phrase_fullsearch` / `phrase_questions`) + the Autocomplete miner + a quick web/news scan, and surface **clusters of real demand the user did NOT name but that belong with their idea** — sibling questions, adjacent audiences/verticals, comparison/format variants, news-driven spikes. This is the same emerging-search-pattern engine `/seo-gsc-pass` runs, re-pointed from "the GSC query set" to "the demand space around the user's brief." **A pass that returns only the literal terms the user typed, with no SEMRUSH-driven adjacent clusters, has failed this rule.**
- **Lens 2b — Sideways formula / pattern expansion (ADDITIVE CORE LENS — run whenever a repeatable modifier wrapper is present).** When the brief, query list, or research pack carries a transferable search modifier formula (e.g. `dumb {device}`, `non-smart {appliance}`, `{app} alternatives without AI`, `{category} without AI`, `{tool} free trial`, `how to turn off {feature}`, `{product} for {audience}`), hold the **winning modifier wrapper** constant and swap the **root category/product noun** across 8–15 on-mission sibling categories not yet covered on the site, validating each via SEMRUSH + Autocomplete. Never let an already-covered seed noun suppress sideways expansion into new uncovered sibling categories.
- **Lens 3 — Comparison / Alternatives / Pricing (CORE TENET — run on EVERY pass; see the dedicated section below).** For every primary entity the brief names or implies (product, tool, vendor, model, platform, service), systematically mine the three highest-commercial-intent bottom-funnel formats: **`{entity} vs {rival}` comparisons**, **`{entity} alternatives`**, and **`{entity} pricing / cost / is it worth it`**. These convert and are where competitors concentrate — a mindmap pass that ships topical/how-to rows but no vs/alternatives/pricing coverage for the brief's entities has failed this rule. All three lenses feed the same output table.
- **Lens 3b — Model-launch overlay (CONDITIONAL).** Runs only on an AI-content repo when the brief or the lenses surfaced a **new AI model release**; every other repo and brief skips it. It forces the Tier 0 Launch Core rows into the chart regardless of keyword-tool volume. See the dedicated section below.

## LENS 1 — Direct intent → validated rows

1. **Extract seeds from the interpreted brief.** List the concrete topics/entities/audiences/angles the user wants. Convert each into 1–3 candidate search phrases (how a real searcher phrases it), not marketing copy.
2. **Validate on SEMRUSH.** Batch the candidates through `phrase_these` (volume, CPC, competition) and `phrase_kdi` (difficulty). For the strongest 3–5, run `phrase_organic` to see who ranks and how contested the SERP is. **No fabrication** — real phrases and real figures only; a phrase SEMRUSH returns no data for is labeled `no tool volume` (still may be worth a long-tail slot, but say so — never invent a number).
3. **Decide the home + lever** for each validated intent using the ladder in "Decide the lever" below. Name the exact target file/route.
4. A brief item the site **already answers well** with a dedicated, intent-matched page is **not** a new row — record it under exclusions ("already covered by `<route>`"), don't pad the table. "Already answers well" is judged from the **coverage lookup** (see "Decide the lever"), not from memory.

## LENS 2 — Adjacent-demand discovery (CORE TENET — run on every pass)

Lens 1 stays inside what the user typed. Lens 2 reads the **demand space around it** and finds the themes worth owning that the user didn't name. Do all four steps; use only real SEMRUSH/Autocomplete/web data — never invent queries, volume, or movement.

1. **Expand the seeds.** For each Lens-1 seed, pull `phrase_related` + `phrase_fullsearch` + `phrase_questions` from SEMRUSH and run the Autocomplete miner. Merge the results into one candidate pool.
2. **Cluster the pool.** Group candidates into semantic clusters by shared intent, entity, or modifier — a recurring product/model/vendor name, a compliance framework, an audience/use-case modifier ("for dentists", "for startups", "for enterprise"), a format signal ("vs", "alternative", "pricing", "template", "checklist", "calculator", "example"), or a question shape ("can X do Y", "is X compliant", "how to X"). A **cluster** is ≥2 related phrases sharing a theme, OR a single phrase carrying a distinct modifier/entity the site has no dedicated answer for.
3. **Identify EMERGING / under-served clusters.** A cluster is emerging/under-served when SEMRUSH/Autocomplete show real demand (volume, question frequency, or a live news signal) but the site has no page that is the clear, dedicated, intent-matched answer for it. Evidence must be real:
   - The cluster's phrases carry SEMRUSH volume (or repeated Autocomplete completions) but no existing page squarely targets the theme — a coverage gap at the *theme* level.
   - An existing page surfaces for the cluster but is an intent/format mismatch (a pillar that structurally can't satisfy a "vs"/pricing/calculator query).
   - **News-driven demand** the brief pointed at (if the input was an article): translate the breaking theme into the phrases searchers will reach for; validate plausibility with SEMRUSH volume where it exists, or label it `demand inferred from live news/Autocomplete — no tool volume yet` and cite the signal. First-mover clusters often have no competitor footprint — that's the upside, not a reason to drop.
   - A cluster the site ALREADY answers well with a dedicated page is **not** emerging — drop it (note under exclusions if noteworthy). Judge "already answers well" from the coverage lookup (see "Decide the lever"), not from memory.
4. **Decide the lever per cluster** (ladder below) and emit each actionable cluster as a real row **and** as a row in the required `## Emerging search patterns (clusters)` block.

## LENS 2b — Sideways formula / pattern expansion (ADDITIVE — keep the winning modifier, swap the category/noun)

Lenses 1, 2, and 3 expand **vertically** around the specific entity named in the brief (`dumb tv` → `4k dumb tv`, `best dumb tvs`, `dumb tv vs monitor`). Lens 2b expands **sideways** across sibling categories whenever searchers reveal a repeatable modifier formula (`dumb <X>`, `non-smart <X>`, `<X> without AI`, `<X> alternatives without AI`, `<X> free trial`, `how to turn off <X>`, `<X> for <audience>`). This is strictly additive — it feeds more uncovered topics into the candidate pool without removing any Lens 1–3 work.

1. **Extract transferable modifier formulas.** Inspect the brief, query list, and any `modifier_patterns` or sideways candidates attached by the caller. Identify repeatable modifier frames (`prefix <X>`, `<X> suffix`, or `prefix <X> suffix`) that express a broader buyer/reader habit rather than a one-off brand lookup. (If the brief contains no transferable modifier wrapper, note `Lens 2b: no transferable modifier wrapper in brief` in working notes and continue — never force artificial swaps.)
2. **Swap `<X>` across 8–15 on-mission sibling categories/entities.** Brainstorm concrete sibling products, device types, software categories, or audiences that genuinely belong on this site and are NOT already covered by a dedicated page in `coverage_lookup.py`. **Anti-suppression rule:** even if the seed page that proved the formula (e.g. `dumb-tv` or `pinterest-alternatives-without-ai`) is already live on the site, that only covers the seed noun — it NEVER blocks testing sibling nouns (`dumb baby monitor`, `dumb watch`, `dumb alarm clock`, `reddit alternatives without ai`, `browsers without ai`, `note taking apps without ai`).
3. **Validate real demand with SEMRUSH + Autocomplete.** Batch-validate the sibling candidates via `scripts/lib/keyword_data.py` (`phrase_these` + `phrase_kdi` / `expand`) and run `.claude/tools/autocomplete-paa/autocomplete.py --mode all` on the modifier stem where phrasing allows (e.g. `"dumb "`, `"non smart "`, `"without ai"`). Keep ONLY sibling categories backed by real search volume or real Autocomplete completions AND real, primary-sourceable products/facts — never invent nonexistent products, specs, or figures to fill a formula slot.
4. **Emit surviving sideways clusters** into BOTH the main action table and the `## Emerging search patterns (clusters)` block (theme = e.g. ``Sideways formula (`dumb <X>`): `dumb baby monitor` ``). Every Lens 2b row goes through the exact same Step 4.5 SERP check, Step 4.6 reader-question gate, coverage lookup, and adversarial duplicate-suppression gate as Lenses 1–3.

## LENS 3 — Comparison / Alternatives / Pricing (CORE TENET — run on every pass)

Lenses 1 & 2 find topical and adjacent demand. Lens 3 guarantees the **bottom-funnel, high-commercial-intent** formats are covered for the brief's entities — the pages that capture buyers already in evaluation. Run all steps with real SEMRUSH/Autocomplete data only; never invent rivals, volume, or prices.

1. **Enumerate the primary entities.** From the interpreted brief (Lens 1) and the strongest adjacent clusters (Lens 2), list the concrete named entities a searcher would compare or price — products, tools, vendors, platforms, models, services. (Pure topic/how-to briefs with no comparable entity: attempt to identify the category leaders a searcher in that space would weigh; if genuinely none exist, say so under exclusions — do not force empty rows.)
2. **Generate the three format families per entity** and validate each phrase on SEMRUSH (`phrase_these` + `phrase_kdi`; `phrase_organic` on the strongest to read who owns the SERP). Use the free Autocomplete miner on `{entity} vs`, `{entity} alternatives`, and `{entity} pricing` to surface the exact real completions (which rivals people actually compare, real "alternative" phrasings, real pricing questions) before spending SEMRUSH credits:
   - **Comparison (versus):** `{entity} vs {rival}` for the rivals SEMRUSH/Autocomplete/SERP actually surface (not invented matchups). Prefer the head-to-heads with real volume; one page per contested pairing.
   - **Alternatives:** `{entity} alternatives`, `best {entity} alternatives`, `{entity} alternatives for {audience}`, `free {entity} alternatives` — an objective, comparison-table listicle of competing options.
   - **Pricing:** `{entity} pricing`, `{entity} cost`, `how much is {entity}`, `{entity} pricing plans`, `is {entity} worth it` — a pricing/plan-breakdown page (plan tiers, what each costs, who each fits, value verdict).
3. **Decide the lever per candidate** with the ladder below. Most vs/alternatives/pricing candidates are `create new content`; if a dedicated, intent-matched page already ranks for the exact pairing/term, it's an enrich or a drop (dedup step handles it), not a new row.
4. **Emit each surviving candidate as a main-table row** with the correct `format`:
   - `{entity} vs {rival}` and `{entity} alternatives` → `format: comparison table/database`, `resolved_deliverable: comparison table/database`.
   - Pricing → `format: comparison table/database` if it's a multi-plan/multi-vendor breakdown, else `article`; if the query signals a personalized estimate ("cost calculator", "ROI"), consider `format: calculator` / `interactive tool`.
   - **Every vs/alternatives/pricing row also appears in the `## Emerging search patterns (clusters)` block** (theme = e.g. "`{entity}` comparison", "`{entity}` alternatives", "`{entity}` pricing") so the manifest surfaces the bottom-funnel coverage each run — same table+block agreement rule as Lens 2.
5. **Objectivity + affiliate rules.** Comparison/alternatives/pricing pages must be genuinely objective (the business is never the auto-winner); honor the repo's affiliate/referral wiring (first-mention company links, sponsored-referral registry) exactly as the content templates already do. Never fabricate prices — cite the vendor's public pricing or label it `pricing not public / verify on vendor site`.

Lens 3 reuses the same dedup, SEMRUSH-validation, and adversarial duplicate-suppression gate as Lenses 1 & 2 — an entity the site already covers with a real, ranking vs/alternatives/pricing page is dropped as already-shipped, not re-created.

## LENS 3b — Model-launch overlay: the Tier 0 Launch Core (CONDITIONAL — skip unless BOTH conditions hold)

**Condition 1: this repo publishes AI-model / AI-tool content. Condition 2: the brief is (or Lenses 1–3 surfaced) a NEW model release this site has no page family for.** If either is false — and on most repos in this fleet Condition 1 is always false — skip this lens entirely and move to the ladder below. A model launch is not one page, it is a page FAMILY, and launch-day queries have no keyword-tool history yet, so these rows are chosen by contract, not by volume.

1. **Slug the model** (`Claude Opus 5` → `claude-opus-5`), then grep the project's content store for each Tier 0 slug (in a Next/TS repo: `data/guides-new.ts`, `data/guides.ts`, `data/comparisons-new.ts`, `data/comparisons.ts`; elsewhere, whatever store Phase 0 discovered):
   ```bash
   M=<slugged-model>
   for s in explained pricing limits review benchmarks alternatives; do
     grep -qrE "[\"']slug[\"']: [\"']$M-$s[\"']" <content store> || echo "MISSING: $M-$s"
   done
   ```
2. **Emit a `create new content` row for every missing member:** `{model}-explained`, `{model}-pricing`, `{model}-limits`, `{model}-review`, `{model}-benchmarks`, `how-to-use-{model}`, `{model}-alternatives`, `is-{model}-worth-it` (flagship releases only) — `format: article` except `-alternatives` (`comparison table/database`).
3. **Three DISTINCT comparison rows** (`format: comparison table/database`) — Lens 3's generic `{entity} vs {rival}` covers only the second: **(1)** `{model}-vs-{prev}` — the prior generation of the SAME product line ("is the upgrade worth it"); **(2)** `{model}-vs-{rival}` — another vendor's current flagship; **(3)** `{model}-vs-{sibling}` — same vendor, DIFFERENT line (e.g. Claude Opus 5 vs Claude Mythos 5), a *routing* question, not an upgrade question. `{prev}` must resolve to a model that already has a page here — never invent a lineage.
4. **Then access + verticals:** `{model}-api-pricing` (vendor ships an API), `is-{model}-free` (free/trial tier exists), and `{model}-for-{vertical}` for `coding`, `writing`, `education`, `research`, `data-analysis`.
5. **Volume rules are suspended for these rows.** SEMRUSH will return nothing for a week-old model; that is expected. Label each `demand inferred — launch, no tool volume yet` with the launch cited as the signal, sort them **above** every other row, and never drop one for thin data. The duplicate-suppression gate may still DROP a row that already shipped (cite the SHA) — that is the only removal path, and the gate must NOT drop these as "unsupported".
6. **No fabricated numbers, ever.** Prices, rate limits, context windows, and benchmark scores are copied from the vendor's published page or omitted, with a line telling the reader to verify. If `docs/model-launch-page-family.md` exists in this repo it is the source of truth and supersedes this list; otherwise apply the list above.

Every Tier 0 row also appears in the `## Emerging search patterns (clusters)` block (theme = `{model} launch core`), same table+block agreement rule as Lenses 2 & 3.

## Step 4.5 — SERP reality check (REQUIRED — read the SERP before you decide the lever)

Demand data says *how many people search a thing*. It does not say *whether a page like ours can win the result page*, and it never says *what shape of page is winning today*. Lenses 1–3 have historically produced rows blind to both. This step fixes that, and it runs **after clustering and before the lever decision**, so the lever and the format are chosen with the SERP in hand.

**Read the top ~10 cluster heads only** — not every candidate phrase. One live SERP is ~$0.004; ten is four cents. Never read the whole candidate pool.

```bash
# one head, human-readable
python3 scripts/lib/serp.py read --keyword "<cluster head phrase>"

# the batch you actually want: heads.txt = one cluster head per line
python3 scripts/lib/serp.py batch \
  --keywords-file reports/mindmap-pass/<TODAY>.heads.txt \
  --out reports/mindmap-pass/<TODAY>.serp.json --cap 12
```

Each read returns a verdict (`winnable` / `contested` / `locked` / `unread`), plus `forum_dominated`, `ai_overview_present` + the domains the AI Overview cites, `featured_snippet`, `top10_domains`, the real `paa` questions, `related_searches`, and a `recommended_shape`.

**Feed all four signals back into the rows — this is the point of the step:**

| SERP signal | What it changes in the chart |
|---|---|
| `forum_dominated` (Reddit/Quora/YouTube own page one) | The `format` must move off `article`. A vendor explainer does not outrank first-person community answers — switch to operator-voice/experience-led, or to an interactive tool. Say so in the `solution` cell. |
| `ai_overview_present` + cited domains | Row is an AEO target: the page needs a directly-extractable answer block up top. Name the cited domains in `serp_evidence` — that is who Google is quoting instead of us. |
| `paa[]` | These are **real** member queries. They REPLACE invented follow-up questions as cluster evidence in col 1, and they are the FAQ spec for the page. Never keep an LLM-guessed question when a real PAA question exists for the same intent. |
| `verdict: locked` (≥6/10 page-one slots held by major platforms) | Keep the row, label it, and sort it BELOW winnable rows. Do not silently drop it. |

**The verdict is ADVISORY — it never drops a row by itself.** A wrong automated DROP in an unattended pass costs far more than a mislabeled row, and this fleet has been bitten by silent single-record failures before. The only removal path in this phase remains the duplicate-suppression gate.

**If the SERP cannot be read** (no credentials, budget cap hit, API error), do NOT stop the pass. Rows carry `serp_verdict: unread` with the reason in `serp_evidence`, and the pass continues on demand data alone — the same never-block rule the demand ladder follows.

## Step 4.6 — Determine the reader's question, the answer, and where it goes (REQUIRED — before the lever, before the format)

Demand data says people search a phrase. The SERP says what shape wins. Neither says **what the
person actually wants to know** — but the tools we already run DO carry that signal, and until
2026-09-22 this workflow spent it in the wrong place: every "People also ask" question went into
the FAQ at the bottom of the page, and the top of the page was shaped by the writer's brief. Five
`…-automation` guides shipped that opened with scope and boundaries while DataForSEO had returned,
verbatim, *"How to automate the onboarding process?"* for the head term. This step makes the
question **evidence-driven and decided on the row before anything is written**; Phases 0, 3 and 4
consume it rather than infer it.

### The evidence — two sources, both already paid for, both mandatory
1. **PAA from the Step 4.5 SERP read** (`scripts/lib/serp.py`, DataForSEO) — the `paa[]` list per
   cluster head. This is Google's own record of what people ask next on that term. Every content
   row's head MUST have a SERP read; if the head was outside the 4.5 cap, read it now
   (one head ≈ $0.004 — never skip a row's PAA to save a cent).
2. **The Autocomplete question sweep** (`.claude/tools/autocomplete-paa/autocomplete.py
   --mode questions`, free, keyless) — the 10 question-prefix completions (what/how/why/is/
   does/can/should…) for the head. Reuse the Lens 2 CSV when the seed matches; otherwise run it.
SEMRUSH `phrase_questions` joins as a third source whenever that key is live. **Never derive the
question from the topic noun or from your own sense of the phrase while either source above has
data.**

### Decide three things, in this order, for EVERY `create new content` and `update existing body text` row
1. **`reader_question`** — the ONE question, in the reader's own words, that brought them to the
   page. Read the PAA list and the question sweep together and find the **dominant intent
   pattern** — the verb family most of the questions share:
   - *how do I / how to / how can I* → the reader wants a **method**
   - *what should be on / included / what are the steps* → the reader wants a **list**
   - *which / what is the best / who has the best* → the reader wants a **pick**
   - *how much / cost / pricing* → the reader wants a **figure**
   - *is it worth / should I* → the reader wants a **verdict**
   - *what is / what does X mean* → the reader wants a **definition** — and this is the ONLY
     pattern that licenses a definitional opener, and only when it is the dominant pattern.
   Write the question as the top on-intent PAA/completion says it, tidied to one sentence. Record
   the evidence inline: `reader_question: "How do I automate client onboarding?" [PAA 2/6 how-to,
   1/6 best-software; ac 3/4 question]`.
   - **No PAA and no completions returned** (it happens — `lawmatics vs clio grow` and `dental
     patient onboarding` both came back empty on 2026-09-22): fall back to the query's verb and
     label it `[verb-only — no PAA, no completions]`. That label is a weakness signal on the row,
     the same way `source: estimate` is for volume; it is never silently dropped.
   - **PAA wanders off-topic** (3 of 6 questions on `law firm client onboarding` were about
     lawyer salaries): use only the on-topic questions, and record `[PAA 3/6 on-topic; 3/6
     off-topic: lawyer salary]`. Half or more off-topic is a **keyword-intent flag** — Google is
     not confident the phrase means what we think — and Phase 0 prints it at the manifest.
   - **A PAA question that names a sibling page we do not have** (`How much does GUIDEcx cost?`
     under `client onboarding software`) is a Lens 2/3 candidate: add it to the candidate pool
     with the PAA cited as its signal, do not lose it.
   If, with the evidence in hand, the row still cannot state the question in one sentence, it has
   no page yet — hold it.
2. **`answer`** — the working answer in one sentence, and its **shape**, which follows from the
   dominant pattern above: **mechanism** (trigger → sequence of hops → parts → build-this-first)
   for a method; **the items** for a list; **the pick with its boundary** for a pick; **the figure
   or the honest absence of one** for a figure; **the verdict with the break-even** for a verdict.
   If you cannot write the answer sentence from the fact list and the SERP read, the row is not
   ready to write. **The shape decides the format**, so this step runs BEFORE the format step
   below: a mechanism wants steps or a template, a pick wants a comparison, a figure wants a
   table or calculator, a list wants a checklist.
3. **`answer_placement`** — which section delivers the answer. It MUST be section 1 or 2, and the
   cell names it (e.g. `section 1: "How to Build the Onboarding Automation"`). Definition, scope,
   boundaries, background and taxonomy never lead unless *definition* was the dominant pattern.

### PAA has two jobs — keep them apart
The **top on-intent question** shapes the opening section (col 12). The **remaining on-topic
questions** are the FAQ spec, verbatim, exactly as before. Off-topic questions go in neither.
A row that sends every PAA question to the FAQ and lets the brief shape the top of the page has
failed this step, whatever the audit says about the prose.

Record all three as chart columns 10–12 (see Output format), with the evidence tag inside col 10.
They flow verbatim into the Phase 3 row prompt, appear per row in the Phase 0 manifest so the user
approves the *question* and its *evidence* and not just the *topic*, and are what Phase 4's
`GATE — Reader question` audits the finished page against. A row missing any of the three fails
Phase 0 parsing as ambiguous; a row whose col 10 carries no evidence tag is treated as missing.

## Decide the lever per row/cluster (top to bottom; first match wins — same ladder as seo-gsc-pass)

**Evidence first — run the coverage lookup before you judge any rung.** The ladder below asks whether an existing page is a "reasonable home" or "already covers it". Do not answer that from memory: run

```bash
python3 scripts/mindmap/coverage_lookup.py --site-url <BASE_URL> --candidate "<proposed route>|<keyword phrase(s)>|<reader question>"   # repeat --candidate per row; or --chart <draft chart> once the table exists
```

For every candidate it lists the existing pages that may already serve the same reader — from `data/*.ts` (live **and** not-yet-deployed), the sitemaps / `search-index.json`, the redirects (a topic deliberately merged elsewhere), past mindmap charts (what earlier runs shipped or dropped, and why), commit messages, and the other rows of this run — each with its title + description. It is evidence only; it never decides. `<BASE_URL>` is the site origin from Phase 0; the tool reads the live sitemap when the repo has no local one (database-backed and build-time-sitemap sites) and fetches titles for pages it only knows from the sitemap.

For each listed page, write one line on **what its reader is trying to do** (from its title + description — nothing more is read) and compare that with the row's reader question (col 10). Same reader goal → the ladder's "already covers it" / "right topical home" rungs apply, exactly as before; a different goal on the same topic → say so and continue down the ladder. The row's col 1 `problem` text must name the strongest lookup match (`lookup: /route — <its reader intent>`) or `lookup: no match`. A page the lookup flags as **NOT IN SITEMAP** counts as existing (another routine built it, or it is live and the sitemap misses it). A **PARENT PAGE** is the broader page the candidate sits under (e.g. `/guides/claude-dashboards` for `claude-dashboards-vs-power-bi`): say whether its reader goal is the same or narrower. "Same run overlap" means two rows of this chart would compete — merge or drop one.
- **No existing page is a reasonable home for this intent →** `create new content` (a new page/hub for the topic). This is the primary engine for net-new pages — exactly what the user is asking for when they say "things I want added."
- **An existing page is the right topical home but doesn't address this angle/subtopic →** `update existing body text` (add a section/FAQ — additive only, never a rewrite).
- **An existing page already covers it in the body AND ranks, but the title/meta/snippet doesn't reflect the framing →** `update existing metadata`.
- **Two existing pages each partly serve the intent →** do NOT pick an edit lever; flag it as `consolidation advisory` for Phase 1 (advisory only — the workflow never executes a 301/canonical).

Name the exact target (file/route) for the chosen lever. For `create new content`, the target is the proposed new route.

- **Chart-planning 5-Signal proof & legacy-refresh rule (`BUILD`):** On every non-exempt `create new content` row — including non-price technical, launch, defense, how-to, company-profile (`/companies/*`), and country-safety (`/countries/*`) topics where dollar prices are undisclosed — plan a top-half (`< 40%` offset), `180–240` word 3-scenario specification, capability-tier, operational-workload, or official-advisory comparison model + structured table + explicit walk-away counterexample grounded in verified primary facts (plus Paragraph-1 concrete number+unit hook, matched site calculator link, and wired `>= 18w` *Publisher's Take* on non-medical sites; pure source-only exemptions apply ONLY to regulated medical/psychedelic/sanctions/legal-claims non-alternatives, devotional `/prayers/*`, public-figure biographies `/people/*` / `who-is-*`, and pure statutory/agency-address lookups). On every `update existing body text` row targeting a non-exempt legacy page, inspect the target page on disk during preparation and explicitly plan additive backfill for any missing 5-Signal elements in the row's `solution` and `presentation` while preserving `<title>`, `<h1>`, `slug`, and existing accurate prose.

### For every `create new content` row — recommend the BEST FORMAT, not just an article

**Start from the answer SHAPE decided in Step 4.6 (col 11), not from the keywords.** The shape is
what the reader needs to receive, so it constrains the format before any query signal is read:

| Answer shape (col 11) | Formats it permits |
|---|---|
| **mechanism** (how) | `article` with a numbered build sequence, `template`, or `interactive tool` — never a bare explainer |
| **list** (what should be on/included) | `template` / downloadable checklist, or `article` built as the list |
| **pick** (which / best) | `comparison table/database`, or `quiz/assessment` when the pick depends on the reader's situation |
| **figure** (how much / cost) | `calculator` when inputs change the number, else `comparison table/database` or `article` |
| **verdict** (is it worth it) | `article` carrying the break-even, or `calculator` for the break-even itself |
| **definition** (what is) | `article` / `glossary/reference` |

Then use the query signals to choose WITHIN that row, and to break ties: (same list as seo-gsc-pass): **interactive tool / calculator** (calculator/estimate/cost/ROI/score signals), **quiz / assessment** (which/what-type/best-for-me signals), **template / downloadable** (template/example/checklist/worksheet signals), **comparison table / database** (vs/alternatives/list-of signals), **glossary / reference** (definitional lookups), **data-driven report / study** (benchmark/stat topics), or **article / guide** (the default only when nothing above fits). Add the `format` field with a one-line rationale grounded in the phrases; for tool/quiz/template rows, note in the solution column what the interactive element would DO.

## ORDER OF OPERATIONS — VALIDATE & CLASSIFY FIRST, THEN DEDUP AGAINST COMMITS
Generate and validate your candidate rows from the brief + SEMRUSH FIRST; do not let commit history bias what you look at. Only once you have a concrete candidate (keyword + action + target file/route) do you check whether it already shipped. Mechanics:
1. Draft + SEMRUSH-validate + classify each candidate (Lenses 1, 2 & 3 above).
2. Run `git log -20 --stat` **once** for topic context (recent new pages/routes + `reports/mindmap-pass/*.md`), then a **targeted `git log -p -- <target>`** only on the file/route each candidate touches.
3. A candidate is a **duplicate** if those commits already show: a page/route created on that topic (`create new content`), a substantive body section already added for that keyword/cluster (`update existing body text`), or that page's title/meta/H1 already rewritten for that term (`update existing metadata`).
4. **Any candidate that duplicates shipped work is DROPPED** — record it in the exclusions paragraph as "already shipped in `<SHA>`," never as a table row. Every surviving row cites the specific SHA(s) checked (or "no prior commits touch this file/route").

## Output format (IDENTICAL to the seo-gsc-pass engine so Phases 0–9 parse it unchanged)

Main action table columns — **col 1: `problem`** (which lens surfaced it — direct-intent vs adjacent-discovery — the cluster/theme + 2–4 member phrases from SEMRUSH/Autocomplete as evidence, the SEMRUSH volume/KD/competition read, and the diagnosis of why the site doesn't own it yet; for inference-based/news rows say so and cite the signal), **col 2: `solution`** (the specific lever in one clause — "Create /route targeting 'X' under the {hub} hub [format]", "Add a section on X to {page}", "Work 'X' into the title + meta of {page}"; for non-article `create new content` rows describe what the format would DO), **col 3: `bucket`** (must map cleanly to exactly one canonical bucket: `update existing metadata`, `create new content`, `update existing body text`, `add internal links`, `consolidation advisory`), **col 4: `target`** (exact file path or route), **col 5: `format`** (for `create new content`: one of `article`, `interactive tool`, `calculator`, `quiz/assessment`, `template`, `comparison table/database`, `glossary/reference`, `data report` + one-line rationale; else `n/a`), **col 6: `best_medium`** (ONLY for `create new content`: one of `text`, `image`, `video`, `chart`, `downloadable data`, `interactive tool`; else `n/a`), **col 7: `resolved_deliverable`** (`best_medium` mapped through our production-capability rules — follow `_mindmap-execution.md`: produce a useful complete feasible asset/page; images, SVGs and screenshots are allowed when supported, and video is outside this workflow. No spec-only completion; `n/a` for non-create rows — this is what Phase 3 actually ships and Phase 4 audits), **col 8: `serp_verdict`** (from Step 4.5 — `winnable` / `contested` / `locked` / `unread`, plus any flags in parentheses, e.g. `winnable (forum-owned, AI Overview)`; `unread` for rows whose head was not read), **col 9: `serp_evidence`** (one clause of the actual SERP read — who owns page one, whether an AI Overview is present and who it cites — or the reason the SERP was unread).

**col 10: `reader_question`** (the question in the reader's words PLUS the evidence tag in brackets — `[PAA n/m <pattern>; ac n/m]`, `[verb-only — no PAA, no completions]`, or `[PAA n/m on-topic; n/m off-topic: <what>]`), **col 11: `answer`** (one sentence + its shape: mechanism / pick / figure / verdict / list), **col 12: `answer_placement`** (`section 1` or `section 2`, with the section's working heading) — from Step 4.6. Required on every `create new content` and `update existing body text` row; `n/a` on metadata, link and advisory rows.

Cols 8–9 are appended AFTER the existing columns so Phases 0–9 parse cols 1–7 exactly as before; they are advisory context for the manifest gate and no phase executes off them. **Cols 10–12 are NOT advisory**: Phase 0 prints them per row in the manifest, Phase 3 copies them into each row prompt, and Phase 4 fails a page whose first two sections do not deliver col 11.

The table contains **only actionable rows.** No "no action / already addressed / leave alone" rows — note those in a brief exclusions paragraph below the table instead. If after filtering there are no actionable rows, say so plainly (Phase 0 will report an empty pass) and still write the file.

**Save the result to a file.** After the on-screen table, write the full chart to `reports/mindmap-pass/<YYYY-MM-DD>.md` (today's date). It MUST begin with this header block, then the table, the emerging-clusters block, and the exclusions paragraph:

```
---
mindmap_pass_date: <YYYY-MM-DD>
source: free-form input brief ({modality: text | image | chart | news article | thought}), SEMRUSH-validated
interpreted_brief: <2–4 sentence restatement of what the user wants added>
generated_by: mindmap-pass build phase — brief interpretation + keyword demand ladder (rung that answered: <dataforseo|estimate>) + Autocomplete miner + live SERP reality check (<N> heads read, <unread reason if any>)
demand_source: <rung that answered>  # dataforseo = measured Google Ads volume + Labs KD
serp_reads: <N heads read; cost from keyword_data.notes()/serp.py>
status: ready-for-execution
---
```

In the saved file, col 3 uses the **exact canonical bucket wording** (the machine-readable handoff to Phases 0–9). Cols 4–7 (`target`, `format`, `best_medium`, `resolved_deliverable`) carry the same meanings as above.

**Emerging-clusters block (REQUIRED — the Lens 2 record).** After the main table and before the exclusions paragraph:

```
## Emerging search patterns (clusters)
| Cluster (theme) | Member queries (from demand ladder / Autocomplete / SERP PAA) | Why emerging / under-served | Current coverage | Lever | Target | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| ... | q1; q2; q3 | coverage gap at theme level / intent mismatch / news-driven | none / partial / snippet-mismatch / cannibalized | create new content | /proposed-route | calculator — searchers want a personalized estimate | interactive tool | interactive tool | winnable (AI Overview) | 1/10 major platforms; AI Overview cites x.com, y.com |
```
- `Lever` uses exact canonical bucket wording (or `consolidation advisory` flag for cannibalized clusters).
- `Format` / `Best medium` / `Resolved deliverable` are populated ONLY for `create new content` clusters (`n/a` otherwise), with the same capability-aware selection under `_mindmap-execution.md`; do not promise an infeasible asset.
- **Every actionable cluster row here must ALSO appear as a row in the main action table** (same bucket + target) — the main table is the parseable handoff; this block is the human/manifest-facing view. The two must agree.
- If no emerging clusters were found, write exactly: `No emerging clusters detected this run.` Do not invent clusters to fill the block.

---

## Duplicate-suppression gate (adversarial reviewer — runs after the table is built, BEFORE the chart is saved)

The author of the chart does not clear its own duplicates. After the table is produced but before saving, spawn a read-only adversarial reviewer (Agent tool, `subagent_type: Explore`) that did NOT build the chart. Hand it the proposed rows + the repo, and have it independently:
1. Check the commits (`git log -20 --stat` for topic context + `git log -p -- <target>` per row, and `reports/mindmap-pass/*.md`), without trusting the author's dedup. Also run `python3 scripts/mindmap/coverage_lookup.py --site-url <BASE_URL> --chart <draft chart>` yourself and check every row's `lookup:` claim against the tool's output — a row that names no match while the tool lists a page with the same reader intent, or that omits a `lookup:` entry, fails the gate. The tool runs the same everywhere (cloud included), so when no reviewer subagent can be spawned the orchestrator runs it inline and records that it did.
2. For each row, decide whether the work is **already shipped** per the three-bucket duplicate definitions (page created / body section added / metadata rewritten for that term).
3. Return `KEEP` or `DROP — already shipped in <SHA>`, SHA cited.
4. **Cluster rows get TWO extra checks (Lens 2 integrity):**
   - **Real evidence:** the cluster's member phrases must actually come from SEMRUSH/Autocomplete/the brief — not invented. A cluster built on unsupported phrases → `DROP — unsupported`.
   - **Right lever:** verify no existing page is already the dedicated, intent-matched answer. If one is, `create new content` is wrong → `RECLASSIFY — <correct bucket>` (or `DROP` if fully served). Conversely, if a row enriches a page that isn't a reasonable home, `RECLASSIFY — create new content`.
   - Every cluster row in the main table must have a matching row in the `## Emerging search patterns (clusters)` block (same bucket + target). A mismatch fails the gate.

**Gate rule:** if the reviewer flags ANY row as already-shipped or unsupported, remove it from the table (and clusters block) and record it under exclusions. Apply any `RECLASSIFY` in BOTH the table and the block. Before dispatch, apply the independent chart review limit in `_mindmap-execution.md` to the original job and its existing rounds. The chart saves only once the reviewer confirms **zero** surviving rows duplicate shipped work, every cluster row is evidence-supported and correctly leveled, and table + block agree. A row without a cited SHA (or "no prior commits touch this file/route") is unverified and fails the gate. At the permitted limit retain unresolved findings and accept only an exact chart the reviewer actually approved.

## After saving
Print: `Chart saved to reports/mindmap-pass/<TODAY>.md ({N} proposed rows, {C} emerging clusters). Interpreted brief: <one line>.` Control returns to Phase 0, which loads this file, runs the staleness check (passes — brand new), and presents the manifest gate.

<!-- mindmap-execution-v1 -->
Follow `_mindmap-execution.md` to save the full structured approval manifest, complete inspected per-page briefs and link placements, and independent preparation review. Render the actual chart using `mindmap-gates.py`; no handwritten abbreviated substitute. Complete feasibility/source research first; do not claim Phase 3 execution has occurred.
<!-- /mindmap-execution-v1 -->
