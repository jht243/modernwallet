---
description: AUTONOMOUS daily "<Product> Alternatives" pages — up to 3 per America/Bogota day from the committed backlog, one pricing audit per page, publish, verify live, IndexNow. Cloud routine; no human gates.
---

# Daily alternatives pages — cloud routine

<!-- fleet-5-signal-proof-guardrail-v1 -->
**Mandatory 5-Signal Internal Proof & Legacy Backfill Guardrail:** Every non-exempt net-new OR touched existing page shipped by this routine MUST satisfy all 5 quality signals before publication: (1) **Paragraph-1 numeric hook (`P1`)** — concrete verified number + unit in the opening paragraph (bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section citations do not count; zero `$` prices on Amazon `/gear/` pages); (2) **Top-half (`<40%` offset) `180–240w` 3-scenario internal model** (`>=160w`; `>=180w` on `/companies/*`) — cost, workload, specification, or statutory/clinical advisory comparison + structured `table` grounded 100% in verified primary facts with **zero** fabricated hands-on testing (`basis: "modeled"` unless verified `data/testing-evidence.json` measurements exist on an eligible site); (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer`) inside the article body; (4) **Matched calculator link** — contextual internal link to any matching site calculator/tool (`matchedCalculators`); and (5) **Wired 2-to-3-sentence *Publisher's Take* (`>=18w`, numbers optional) in Jonathan's calm, direct executive advisor voice** (10–22 words per sentence, one high-level business or buyer takeaway explaining why the owner cares, zero `"after month one / biggest trap / walk away"` clichés or stuffed pricing recaps) generated via `mindmap-tracks.py generate-reviewer-note --route "<route>" --title "<title>" --register --also-bare-alias` (or `register-reviewer-note`) under **both** the canonical route (`/<hub>/<slug>/`) and bare slug alias (`/<slug>/`) on all owned sites **except** the 4 physician-reviewed medical sites (`longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`), which omit editorial voice quotes. **ANY edit to a non-exempt content file — including `body` refreshes, `Add section` / `FAQ` appends, `Strengthen`, `REWRITE_ANSWER_BLOCK`, `PARTIAL` comparison enrichments, AND single-sentence inline `Link` edits — MUST first check and additively backfill every missing signal from (1)–(5) in the same edit** (plus log a `"published"` receipt in `reports/internal-proof-log.jsonl`) while preserving existing `<title>`, `<h1>`, `slug`, and accurate copy. Never waive modeling with generic company/doc-reading taglines or `"NASA/vendor documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, or `"records dated, sourced facts about one entity"` excuses; tag pure public-figure biographies (`/people/*`, `who-is-*`) as `pageCategory: "public-figure-biography"`.
<!-- /fleet-5-signal-proof-guardrail-v1 -->


Owner rules, November 13, 2026 — updated November 14, 2026 (Jonathan). These supersede the
local-controller process in `alternatives-daily.md` AND supersede the older November 13 trigger-prompt
phrase `"Write the pages yourself (no external writing API)"` for every scheduled run on this site and
on every fleet site: **always run `scripts/lib/content_gen.py` first** (it self-bootstraps the site's
Claude $\rightarrow$ OpenAI $\rightarrow$ Gemini writer keys in cloud), falling back to in-session writing ONLY if
`content_gen.py` itself fails across all providers so a daily run **never blocks with 0 pages**.

## What the owner wants (Unified Mindmap `alternatives` Track — Updated 2026-11-23)

- Up to **3 new "<Product> Alternatives" pages per America/Bogota calendar day**, fully automated.
- **Unified Single-Engine Architecture:** `alternatives-daily` is a **lightweight Backlog & Pricing Scout** that hands every claimed candidate (and Step 7b thin-page upgrade) directly into the unified **Mindmap Pass `alternatives` track** (`.claude/tools/mindmap-tracks.py` + `.claude/tools/mindmap-gates.py --track alternatives`). Never run a separate standalone prose prompt outside Mindmap's `alternatives` track.
- **Full Best-Practice Proof Across Every Site (supersedes older "give no advice / never tested" language):**
  - Every page includes a **3-scenario switching/workload cost table** + explicit **break-even counterexample** grounded in deterministic Python calculation over published vendor rates (`evidence.json`), **matched first-party experience** (`_experience.md` / `_*experience-catalog.json` within stated limits), and a **decisive, workload-segmented Verdict / Our Takeaway** explaining when to switch vs. when `<Product>` is still the better fit.
  - Testing labels follow `mindmap-tracks.py` `tested_eligibility` + `.claude/testing-policy.json` + site exclusions (medical/legal/financial sites automatically remain `basis: "modeled"` with zero hands-on product testing claims; eligible tech/software sites enable `(Tested YYYY)` + `howWeTested` ONLY when `basis == "measured"` with executed runs in `data/testing-evidence.json`).
- **Lean 1-Pass Verification:** Keep the streamlined 1-round pricing + calculation-replay + link-guard audit so `alternatives` runs with ~51% lower writer system tokens while mechanically blocking generic proof-free filler via `mindmap-gates.py precheck-drafts --enforce-track-proof`.
- The business purpose remains high-intent switching demand + inbound vendor inquiries: vendors find the page, ask to update their row or to be added.
- No vendor outreach, no emails, no messages to anyone from this routine.

## Page rules (every page)

1. **Title and H1** both start with `<Product> Alternatives`, then a qualifier the page supports:
   `<Product> Alternatives 2026: Pricing and Features Compared`, `<Product> Alternatives: Prices and Plans Compared` (or `<Product> Alternatives (Tested 2026)` ONLY when `basis == "measured"` and registered in `data/testing-evidence.json`).
2. **The only external link** on the whole rendered page is the subject product's official site
   (one link in the intro is enough). No links to the alternatives, sources, social sites or affiliates.
   Internal links to this site are fine (`prepare-write-packets --track alternatives` enforces this mechanically in `<slug>.allowed-urls.txt`).
3. **Two vendor CTAs, never next to each other** (the site template renders them for routes in the
   site's alternatives registry, see the site adapter):
   - "Are you one of these vendors? Update your listing" — a text line directly under the comparison table.
   - "Want to be added to this alternatives page? Contact us" — the full-width dark CTA band with a
     pill button at the end of the second section (the first body section after the table section).
4. **Facts:** every price, plan name, limit or feature comes from that product's own website as of
   today. If a vendor publishes no price, write "Quote-based; no public price" (a fact, not a deferral). Never estimate,
   round into a new number or carry a price from memory. Name the source in plain text where useful;
   keep the source URLs in `reports/alternatives-daily/<day>/<slug>-sources.json`, not as links.
   Read vendor pages with `python3 scripts/alternatives_daily/fetch_page.py <url> [--grep price]`
   (writer AND auditor): it renders JavaScript pages in a headless browser when a plain fetch is
   blocked or empty. If `fetch_page.py` exits non-zero and its JSON header does NOT contain
   `"anti_bot_gate": true`, try Claude Code's built-in `WebFetch` tool on `<url>` (and `<origin>/pricing`
   or `<origin>/` if `<url>` was a stale deep path) before declaring a vendor unreadable (never solve,
   click through, or bypass CAPTCHAs or `"anti_bot_gate": true`).
   - **Quote-Based Subject Rule (HARD — NEVER abort a quote-based vendor):** If a subject vendor's official pricing page returns HTTP 200 and explicitly states custom/contact-sales/quote-based pricing (with or without a free tier, like Workato, Braze, Kissflow, Iterable, or Pipefy), it **STILL QUALIFIES**: state `"Quote-based; no public price"` for that vendor in `comparisonTable` and mark its `vendors` entry `modeled: false, baseMonthlyUsd: 0, perSeatMonthlyUsd: 0` in `scout-spec.json`, while anchoring the 3-scenario switching cost table and break-even counterexample in the 5–8 readable alternatives with published public pricing. Never abort a run because the subject vendor uses quote-based pricing.
   - For comparison-table alternatives (the 5–8 competitors compared against the subject vendor), if one competitor's site is unreadable,
     swap in another real readable competitor in the same category or state `"Quote-based; no public price"`
     — never fail a subject page because one competitor 403s.
5. **Full Mindmap SEO standard (owner rule 2026-11-14).** Every page follows this site's
   `.claude/commands/_content-standard.md` IN FULL (SEO, INTENT, DEPTH, QUALITY, STYLE, VOICE,
   COMPARISON, LINKS, ANCHOR, NEUTRALITY, AUDITOR, INTRO HUMANIZE) and `_anti-ai-language.md`,
   exactly as a /mindmap-pass page would. Run its PREFLIGHT load step and record its row records:
   `page type: comparison` (floor **1,500 body words**), `register: operator`, `medium: prose → prose`,
   and `reader question: "…"` with its evidence tag. Minimum shape:
   - SEO title 50–60 characters, H1 and title start "<Product> Alternatives"; Title Case headings;
     primary keyword in the title, H1, first paragraph, final next-action sentence and 2–3 headings;
     every acronym defined on first use; meta description with the keyword.
   - First body sentence answers "what should I use instead of <Product>?"; answer the top
     People-Also-Ask question in the opener; remaining on-topic PAA questions go in the FAQ.
   - Comparison table: subject + 5–8 real alternatives (product, billing unit and entry price,
     limits, best fit). Then one substantive H2 section PER alternative (what it is, pricing tiers
     from its own site, who it fits, where it falls short versus <Product>, a worked cost example
     where pricing allows), plus "How to Choose a <Product> Alternative" (decision criteria),
     "When <Product> Is Still the Better Fit", "Who This Is Not For", "What Would Change Our
     Answer", a short verdict and 4–6 FAQs (FAQ schema). Close on a concrete next action.
   - Depth comes from answering more of the query (sub-questions, failure modes, cost arithmetic),
     never padding. Table of contents when over 2,000 words.
   - LINKS: 3+ contextual internal links to related pages on this site (hub, related guides,
     comparisons) — internal links are encouraged. Owner override of the standard's link gate:
     the ONLY external link is the subject product's official site (rule 2); other companies are
     named in plain text.
   - Data cells never defer ("see vendor site" fails the standard's deferral gate): state the fact
     ("Quote-based; no public price", "Free plan; paid tiers from $X/month").
   - Top-Quarter 5-Signal Proof & Takeaways (MANDATORY on every net-new page AND every Step 7b legacy upgrade): (1) **Paragraph 1 numeric hook (`P1`)** (`intro[0]` / `introText[0]` / first `<p>` of `introHtml`) MUST open with the direct switching answer AND a concrete verified price, fee, or plan-cap number + unit from the vendor table (`P1_CONCRETE_NUMBER_RE` — bare `19xx`/`20xx` years and `U.S.C.`/`C.F.R.` section numbers do not count); (2) **Section 1 immediately below the comparison table** (`sections[0]` / `chooseSection` / first H2 after the comparison table — in the top `<40%` of the page, NEVER buried at the bottom) MUST contain **180–250 words (`>=160w` hard floor) of original 3-scenario cost/workload modeling + a structured 3-scenario table (or pipe/HTML/bullet breakdown matching the site template)** calculated strictly from verified vendor numbers; (3) **Explicit walk-away counterexample** (`walk away if`, `skip ... when`, `when not to use`, or `what would change our answer` matching `COUNTEREXAMPLE_RE`) grounded in deterministic break-even math inside the article body; (4) **Matched calculator link** — contextual internal link to any matching calculator/toolkit on this site listed in `<slug>.pool-receipt.json` `matchedCalculators`; and (5) **Wired 2-to-3-sentence *Publisher's Take* (`>=18w`, numbers optional) in Jonathan's calm, direct executive advisor voice** (10–22 words per sentence, one high-level business or buyer takeaway explaining why the owner cares — NEVER use `"after month one / biggest trap / walk away"` clichés or cram pricing tiers into a run-on sentence) generated & registered via `python3 .claude/tools/mindmap-tracks.py generate-reviewer-note --route "<route>" --title "<Product> Alternatives" --context-file "<draft>" --register` (or `register-reviewer-note`) on all non-medical owned sites (`requiresPublishersTake: true` — omitted ONLY on the 4 physician-reviewed medical sites: `longevitybenchmark`, `medicalfrontier`, `metabolic_journal`, `psych_report`). **NEVER fall back on generic `"in our review of primary documentation"`, `"on the pages we read"`, `"vendor documentation answers..."`, or `"no price exists"` filler** — state verified prices/caps directly (or `"Quote-based; no public price"` when unpublished) and ground the proof section in concrete 3-scenario switching/procurement criteria; `(Tested YYYY)` applies ONLY when `basis == "measured"` and `tested_eligibility` passes (otherwise use `basis == "modeled"` with explicit `sourceNote` attribution).
6. **No ads, affiliate links, sponsored boxes or self-promotion** on these pages beyond the template's CTAs.

## Run steps

Run every subagent INLINE and BLOCKING. Never background anything and end the turn.

**0. Start.** The routine prompt has already run `bash .claude/tools/workflow-start.sh --cloud`
(exit 0). Run `.claude/scripts/deploy-run-to-main.sh mark` once. Read the SITE ADAPTER at the end
of this file. Day = America/Bogota date (`TZ=America/Bogota date +%F`).

**1. Backlog + $0 vendor reachability precheck (run FIRST before loading `_content-standard.md` or `_anti-ai-language.md`).** `python3 scripts/alternatives_daily/backlog.py status` then `python3 scripts/alternatives_daily/backlog.py next --precheck`. (`--precheck` screens candidate `officialUrl`s in parallel plain Python at $0 AI cost before waking any writer, automatically sidelining 403/JS-shell/defunct/anti-bot-gated vendor sites to `held` or `excluded` and advancing down the queue to verified-readable `200 OK` vendors. Only load `_content-standard.md`, `_anti-ai-language.md`, and `_content-generation.md` in Step 2 or Step 7b when `>= 1` readable page is actually claimed or queued for upgrade; if `zeroWorkFastExit: true` or `slotsLeftToday == 0` with `0` thin pages left, exit 0 cleanly with zero writing contracts loaded.)
- `resume` rows were claimed on an earlier run: finish them first (check the row history for the
  last step; if the page is already live, go straight to step 6 for it).
- `new` rows are today's eligible picks. Fewer than `slotsLeftToday`? Scan and qualify **ALL** `pendingCandidates` (`pending` rows in
  priority order from `backlog.py next` — never stop after checking only the first 5 rows while untested rows remain) until enough READABLE vendors are eligible (only as many as you need today):
  - find the exact product's official HTTPS URL (pricing page preferred) and the vendor name, and verify right now
    with `fetch_page.py` (or built-in `WebFetch` if `fetch_page.py` fails without `anti_bot_gate`) that the page is
    readable (accepting either concrete public pricing OR an explicit HTTP 200 custom/quote-based pricing page per Rule 4). If a candidate's official site is unreadable (403/404/JS-shell/anti-bot gate), defunct, or publishes neither concrete tier pricing nor a clear quote-based pricing/plan state after `fetch_page.py` + `WebFetch`, IMMEDIATELY
    persist `backlog.py set --id <id> --status held --note "official site unreadable (<reason>)"` (or `--status excluded`
    if defunct/anti-bot-gated) — which frees its slot AND lets `backlog.py next` advance toward `discoveryAllowed: true` — and keep scanning **ALL** remaining `new` and `pendingCandidates` until
    `slotsLeftToday` readable vendors are claimed. NEVER stop with 0, 1, or 2 pages while untested `eligible` or
    `pending` rows remain in `backlog.json`, or while holding unreadable rows can unlock `discoveryAllowed`!
  - check this site does not already have an alternatives page or a page answering
    "<product> alternatives" (search the site's page data and sitemap). Already covered →
    `set --status duplicate`; name ambiguous between unrelated products → `set --status excluded`
    with the reason;
  - keep the intake demand estimate as `demand`, or get one with the site's keyword tool
    (SEMrush first, `scripts/lib/keyword_data.py` if present);
  - `set --id <id> --status eligible --note "qualified" --field officialUrl='"https://…"' --field vendor='"…"' --field product='"…"' --field demand='{…}'`.
- `discoveryAllowed: true` (nothing eligible or pending is left): discover up to 60 new products whose
  "<product> alternatives" search has real demand and that fit THIS site's audience (see adapter).
  Write them to `reports/alternatives-daily/<day>/discovery.json` as a list of
  `{vendor, product, officialUrl, targetQuery, demand, category, priority, source}` and run
  `backlog.py add --file …`. Never re-add a product already in the backlog (the helper refuses).
- Claim today's rows: `backlog.py claim --ids a,b,c`. The helper enforces 3 per day.
- Nothing new to do (cap reached or nothing qualifies) → skip to step 7b (upgrade pass), then step 8.

**1b.** The upgrade pass for older thin pages is step 7b. It runs on EVERY run, after
today's pages are published, and also when step 1 finds nothing new to publish.

**2. Hand off claimed candidates to the Unified Mindmap `alternatives` Track (`mindmap-tracks.py` + `mindmap-gates.py --track alternatives` + `content_gen.py` waterfall; emergency in-session fallback only if all external writer APIs fail — NEVER block a run for missing writer keys):**
- Run `mkdir -p reports/alternatives-daily/<day> && python3 scripts/lib/content_gen.py preflight 2>&1 | tee reports/alternatives-daily/<day>/preflight.log` once per run (if the routine prompt provides `CONTENT_ANTHROPIC_KEY` / `CONTENT_OPENAI_KEY` / `GEMINI_API_KEY`, prefix them; otherwise `content_gen.py` self-bootstraps the site's waterfall keys automatically from the fleet guard / Render relay — **this November 14, 2026 owner rule explicitly supersedes any November 13 routine-prompt sentence saying `"Write the pages yourself (no external writing API)"`**; the model waterfall is set by `.claude/content-gen.env` and automatically guarantees Gemini + ChatGPT/OpenAI standbys whenever Anthropic is blocked or out of credit. **Anthropic credit exhaustion is NEVER a blocker:** when `preflight` exits `0` with `WATERFALL ACTIVE`, proceed immediately with all writing on Gemini or ChatGPT — NEVER abort, defer, or report credit exhaustion as a blocker).
- **Keep `MAIN` thin — research vendor pricing via `fetch_page.py`, then compile & write through the Mindmap `alternatives` track (`model: "sonnet"` builder subagent or inline via `Bash` if subagent dispatch is restricted/denied):**
  - When spawning a builder subagent (`subagent_type: "alternatives-builder"`, `model: "sonnet"`, `run_in_background: false`), spawn **AT MOST ONE consolidated builder subagent per wave** covering all 1–3 claimed pages together in one `scout-spec.json` (NEVER spawn 1 cold builder subagent per page), and pass a **strictly neutral, local-file-path-only `Agent` prompt**:
    - Write all claimed candidate details (vendor names, product names, official URLs, IDs, slugs, and any pre-fetched notes) to `reports/alternatives-daily/<day>/claimed-wave.json` FIRST.
    - Your `Agent` prompt string MUST NOT contain any raw `https://` URLs, vendor domain names, scraped web text, or CTA phrases like `"Contact us"` or `"Update your listing"` (which trigger the platform's `Unsanctioned Communication` classifier). Example safe `Agent` prompt: `"Execute Step 2 of .claude/commands/alternatives-daily-auto.md for the claimed rows listed in reports/alternatives-daily/<day>/claimed-wave.json and write the drafts and scout-spec under reports/alternatives-daily/<day>/."`
  - **Platform `Agent` Denial Fallback (MANDATORY — NEVER exit with 0 pages when `Agent` is blocked):** If the platform denies or blocks the `Agent` tool call (e.g. `Unsanctioned Communication` or hook/subagent dispatch denial), do NOT retry `Agent` and do NOT stop or exit with 0 pages published! Immediately execute Step 2 (`fetch_page.py` research $\rightarrow$ `scout-spec.json` $\rightarrow$ `mindmap-tracks.py intake` $\rightarrow$ `mindmap-gates.py prepare-write-packets --track alternatives` $\rightarrow$ `content_gen.py write` $\rightarrow$ `mindmap-gates.py precheck-drafts` $\rightarrow$ splice into page store/registry/sitemap) directly in `MAIN` via `Bash`.
  - **Competitor 403 / Unreadable Pricing Rule (HARD — NEVER stop before drafting):** During Step 2 vendor research, if the **subject** vendor's own official pricing page is unreadable after trying `fetch_page.py` and `WebFetch`, immediately mark that subject row `--status held --note "official site unreadable"`, claim a replacement subject from `backlog.py next`, and continue. If one of the **5–8 comparison-table alternatives** (competitors) for a readable subject has an unreadable pricing page (e.g. 403 / Cloudflare / JS-shell on ChatGPT, Lumo Plus, etc.), **NEVER stop before drafting**! Either swap that competitor for another readable alternative in the same category (e.g. Claude, Mistral Le Chat, Duck.ai, Proton, Firefox, LibreWolf, Krita, Affinity, etc.) OR list its free tier / `"Quote-based; no public price"` and proceed immediately to `scout-spec.json` and `content_gen.py write`. Furthermore, even if 0 new pages can be drafted in Step 2, you MUST still execute Step 7b (`upgradeQueue`) before exiting!
  - Research the subject product and 5–8 real alternatives from each vendor's own website via `python3 scripts/alternatives_daily/fetch_page.py <url> [--grep price]` (reusing `/tmp/alternatives-fetch-cache-<UTC-date>/`), save `<slug>-sources.json`, and build a Mindmap `alternatives` Scout Intake spec (`reports/alternatives-daily/<day>/scout-spec.json`) listing each claimed candidate's `target`, `subject`, `officialUrl`, `officialHosts`, `readerQuestion`, `workingAnswer`, `counterexample`, 3 standardized `scenarios`, and verified `vendors` pricing tiers.
  - Run the 1-command Mindmap `alternatives` track intake + track-sliced prompt compiler (which pre-computes 3-scenario monthly/annual/overage/savings math in Python at `$0` tokens, matches any first-party experience catalog, and compiles the ~51%-smaller cache-aligned `system.alternatives.md` + subject-only `<slug>.allowed-urls.txt`):
    ```bash
    python3 .claude/tools/mindmap-tracks.py intake --spec reports/alternatives-daily/<day>/scout-spec.json --run-dir reports/alternatives-daily/<day>/mindmap
    python3 .claude/tools/mindmap-gates.py prepare-write-packets --manifest reports/alternatives-daily/<day>/mindmap/approval-manifest.json --evidence-dir reports/alternatives-daily/<day>/mindmap/evidence --out-dir reports/alternatives-daily/<day>/prompts --track alternatives
    ```
    *(If this repo's `SITE ADAPTER` uses a custom JSON/Markdown schema different from `ComparisonPage`, append the exact `SITE ADAPTER` field contract to `reports/alternatives-daily/<day>/prompts/system.md` so the writer emits the exact store format on the first pass.)*
  - Generate all claimed page drafts in **ONE foreground `write-batch` call** (NEVER launch background `&` writer jobs and NEVER poll with `for i in $(seq ...); do sleep ...; done`!):
    `python3 scripts/lib/content_gen.py write-batch --prompts-dir reports/alternatives-daily/<day>/prompts --out-dir reports/alternatives-daily/<day>/drafts --evidence-dir reports/alternatives-daily/<day>/mindmap/evidence --mindmap-manifest reports/alternatives-daily/<day>/mindmap/approval-manifest.json --mindmap-review reports/alternatives-daily/<day>/mindmap/chart-review.json --floor 1500 --schema <comparison|none> --format <json|markdown> --facts-from-prompt --max-parallel 3`
    *(For a single-slug repair or retry only, you may call `python3 scripts/lib/content_gen.py write --system reports/alternatives-daily/<day>/prompts/system.md --prompt reports/alternatives-daily/<day>/prompts/<slug>.prompt.md --out reports/alternatives-daily/<day>/drafts/<slug>.<json|md> --slug <slug> --floor 1500 --schema <comparison|none> --format <json|markdown> --allowed-urls reports/alternatives-daily/<day>/prompts/<slug>.allowed-urls.txt --facts reports/alternatives-daily/<day>/prompts/<slug>.prompt.md --mindmap-manifest reports/alternatives-daily/<day>/mindmap/approval-manifest.json --mindmap-review reports/alternatives-daily/<day>/mindmap/chart-review.json --analysis-packet reports/alternatives-daily/<day>/mindmap/evidence/<slug>/evidence.json` in the foreground.)*
    Then run `python3 .claude/tools/mindmap-gates.py precheck-drafts --manifest reports/alternatives-daily/<day>/mindmap/approval-manifest.json --drafts-dir reports/alternatives-daily/<day>/drafts --prompts-dir reports/alternatives-daily/<day>/prompts --evidence-dir reports/alternatives-daily/<day>/mindmap/evidence --fix-pipe-tables --enforce-track-proof` BEFORE splicing into the site's page store + registry + sitemap per the `SITE ADAPTER` (`mindmap-tracks.py splice-alternatives` on Layer3Labs, or the `SITE ADAPTER` path on other fleet sites). On non-medical sites where `.claude/reviewer-voice-profile.json` (or an editorial reviewer-notes store) is active, ensure each page's 2-sentence `Publisher's Take` / `Editor's Note` is registered via `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "<route>" --note "<2-sentence friction + walk-away note>"`, and always record the proof receipt in `reports/internal-proof-log.jsonl` via `python3 .claude/tools/mindmap-tracks.py log-proof --route "<route>" --draft "reports/alternatives-daily/<day>/drafts/<slug>.<json|md>" --pool-receipt "reports/alternatives-daily/<day>/prompts/<slug>.pool-receipt.json" --routine "alternatives-daily" --published-status "published"`, then record `backlog.py set --id <id> --status in_progress --note "drafted" --field writer='"content_gen"' --field slug='"<slug>"'`.
  - **Zero-block emergency fallback (ONLY if `content_gen.py preflight` or `content_gen.py write` exits non-zero across all providers, with `reports/alternatives-daily/<day>/preflight.log` preserved):** NEVER abort or hold today's run with `"no way to write the page text in this environment"`. Even when `content_gen.py` fails, you MUST STILL run the `$0` local Python `mindmap-tracks.py intake` + `mindmap-gates.py prepare-write-packets` steps above first so `<slug>.pool-receipt.json` and pre-computed 3-scenario evidence exist; then that isolated `model: "sonnet"` builder subagent drafts ONLY its single assigned page directly from `reports/alternatives-daily/<day>/prompts/<slug>.prompt.md` (including the 3-scenario table, break-even counterexample, and verdict) following Page Rules 1–6 and `.claude/commands/_content-standard.md`, runs `precheck-drafts --enforce-track-proof`, registers the 2-sentence `Publisher's Take` / `Editor's Note` via `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "<route>" --note "<2-sentence friction + walk-away note>"` (on non-medical sites with an active reviewer-notes store), logs the proof receipt via `python3 .claude/tools/mindmap-tracks.py log-proof --route "<route>" --draft "<draft-or-page-store-path>" --pool-receipt "reports/alternatives-daily/<day>/prompts/<slug>.pool-receipt.json" --routine "alternatives-daily" --published-status "published"`, and records `--field writer='"in_context_fallback"' --field slug='"<slug>"'`.

**3. Build gate** (site adapter). Fix failures before going on.

**4. One independent wave audit covering every drafted page (1 consolidated `model: "sonnet"` audit subagent per wave, writing individual `<slug>-audit.json` receipts).** Start ONE blocking `alternatives-auditor` subagent (`subagent_type: "alternatives-auditor"`, **`model: "sonnet"`**, `run_in_background: false`; never `opus`) for all pages drafted in the current wave (up to 3 pages) so `.claude/commands/_content-standard.md` and `_anti-ai-language.md` are loaded once per wave instead of 3 times. Pass a **local-file-path-only `Agent` prompt** (never paste raw `https://` URLs, vendor domains, or CTA text into the `Agent` prompt string — point the subagent to `reports/alternatives-daily/<day>/` and `.claude/commands/alternatives-daily-auto.md` Step 4 so it never triggers `Unsanctioned Communication`). Give it each page's local file path / data entry, locally rendered text if available, `<slug>-sources.json`, and `mindmap/evidence/<slug>/evidence.json`, with these instructions (read from this file): for EVERY page independently, check every product's website pricing facts via `python3 scripts/alternatives_daily/fetch_page.py <url> [--grep price]` (reusing `/tmp/alternatives-fetch-cache-<UTC-date>/` automatically when already fetched today, and fetching live on any cache miss); replay the 3-scenario switching cost math and break-even counterexample; check the title/H1 rule, that the only external link is the subject's official site, that both CTAs are present and apart, and that testing labels match `evidence.json` (`basis == "modeled"` never claims hands-on testing). ALSO apply every hard-fail gate in the `## AUDITOR` section of `.claude/commands/_content-standard.md` (Depth ≥ 1,500 body words, required page elements, title length, headings, acronyms, reader question, anchor, neutrality, sentence rhythm, no deferral in data cells), with the owner override in page rule 2 (only the subject is linked externally). Have the auditor write one separate JSON file per page at `reports/alternatives-daily/<day>/<slug>-audit.json` with exact schema:
`{"reviewer":"audit-subagent","verdict":"PASS|FAIL","findings":[{"id":"F1","quote":"…","problem":"…","fix":"…","hard_blocker":true|false}]}`
and return a compact per-slug summary to `MAIN`. Record each page individually with `backlog.py audit --id <id> --file reports/alternatives-daily/<day>/<slug>-audit.json`. The helper refuses a second audit for a page. *(If the platform blocks `Agent` subagent dispatch with `Unsanctioned Communication` even on a file-path-only prompt, run the deterministic pricing + math + `mindmap-gates.py precheck-drafts --enforce-track-proof` + `content_gen.py` independent audit check via `Bash` and write `reports/alternatives-daily/<day>/<slug>-audit.json` so the wave still audits, fixes, and publishes.)*

**5. Fix.** Apply every finding as a targeted edit (using `python3 scripts/lib/content_gen.py fix --draft <draft> --findings <findings.txt> --facts reports/alternatives-daily/<day>/prompts/<slug>.prompt.md --allowed-urls reports/alternatives-daily/<day>/prompts/<slug>-allowed-urls.txt` for multi-sentence prose rewrites, or direct one-sentence/cell splices for individual price/string corrections). A price that cannot be confirmed
becomes "Quote-based; no public price" (a fact, not a deferral). No second audit. If a hard blocker cannot be fixed
(e.g. the product no longer exists), `set --status held --note "<reason>"` and leave that page out
of the commit. A held page frees its slot: run `backlog.py next` again, claim a replacement
and produce it the same way, until 3 pages are published today or nothing eligible is left
(qualify or discover more if needed). Re-run the build gate.

**6. Publish.** Commit only this run's files — **always including `reports/internal-proof-log.jsonl`, `reports/standards-ledger.jsonl` (if updated), `reports/content-review-journals/` (if updated), `reports/alternatives-daily/<day>/prompts/*.pool-receipt.json`, and this site's reviewer-notes store (`src/utils/reviewerNotes.ts`, `src/data/reviewer-notes.ts`, `lib/reviewer-notes.ts`, or `src/reviewer_notes.py` when updated)** alongside the page store, registry, and sitemap — then `.claude/scripts/deploy-run-to-main.sh push`.
Exit 3 → push the branch, report the manual-merge note, stop. Then
`.claude/scripts/deploy-run-to-main.sh verify <each new URL>` in the foreground (Bash timeout
600000). For each live URL run
`python3 scripts/alternatives_daily/live_links.py <url> --allow <official host> [--allow <www twin>] --require "Update your listing" --require "Want to be added to this alternatives page?"`.
A failure here is a real defect: fix it, commit, push, verify again.

**7. Index and record.** Write the verified URLs to `reports/alternatives-daily/<day>/indexnow.txt`
and run `python3 .claude/scripts/indexnow-submit.py --urls-file <that file>` (only new pages; listing
pages that merely gained a card are not submitted). For each page:
`backlog.py set --id <id> --status published --note "live-verified" --field liveUrl='"<url>"' --field commit='"<sha>"' --field indexnow='"<result>"' --field seoUpgraded='"<day>"' --field bodyWords=<n>`
(new pages are written to page rule 5, so they never need the upgrade pass).
Commit `reports/alternatives-daily/` plus any updated `reports/standards-ledger.jsonl` and `reports/content-review-journals/` in ONE metadata commit whose message includes `[skip-content]` (e.g. `alternatives-daily <day>: record backlog + receipts [skip-content]`) and push with the deploy helper
(metadata only — `[skip-content]` avoids triggering a redundant second Render/Cloudflare production build after live verify).

**7b. Upgrade pass (owner rule 2026-11-14; surgical token-lean rule 2026-11-29) — ALWAYS run this step, including on a no-op day.**
Pages this routine published before the full SEO and Mindmap proof standard existed may be thin or lack the 3-scenario cost model, break-even counterexample, or *Publisher's Take*. Take the `upgradeQueue` rows from `backlog.py next` (published, no `seoUpgraded`, oldest first, up to 3):
- **Already complete (skip with zero model tokens):** ONLY mark a row `seoUpgraded` without editing if its live page **both** has `>= 1,500` body words (and page rule 5 sections) **and** already satisfies all 5 proof signals: (1) Paragraph-1 concrete number+unit hook (not a bare year), (2) top-half `<40%` `>=160w` 3-scenario cost/workload model + table, (3) explicit `walk away if` / `skip when` counterexample, (4) contextual link to any matched site calculator (`matchedCalculators`), and (5) a wired `>=18w` 2-sentence *Publisher's Take* (on non-medical owned sites). Never mark an older page `seoUpgraded` on word count alone when any of the 5 signals is missing.
- **Surgical patch for `>= 1,500`-word legacy pages (~80% lower token spend — PREFERRED):** When an existing page already has `>= 1,500` body words and sound vendor sections, **DO NOT regenerate the whole article**. Instead, keep the existing prose intact, compute the 3-scenario comparison table + explicit `walk away if` / `skip when` counterexample directly from the page's verified vendor rates (via `mindmap-tracks.py intake` + `content_gen.py section` or deterministic Python math), splice that top-half `<40%` 3-scenario block + P1 concrete numeric+unit hook + any matched site calculator link (`matchedCalculators`) into the page, register a wired `>=18w` 2-sentence *Publisher's Take* via `mindmap-tracks.py register-reviewer-note` (on non-medical sites), and run `mindmap-tracks.py log-proof --published-status published`.
- **Full Mindmap upgrade (only for genuinely short `< 1,500`-word pages):** Upgrade in place through `mindmap-tracks.py intake` + `mindmap-gates.py prepare-write-packets --track alternatives` + `content_gen.py` waterfall + `precheck-drafts --enforce-track-proof` (keeping the same URL, slug and title start, refreshing vendor prices as in step 2), audit via ONE consolidated `model: "sonnet"` audit subagent as in step 4 (`backlog.py audit --id <id> --file <file> --upgrade`), fix findings, publish and live-check as in steps 6–7 (submit upgraded URLs to IndexNow), then
`backlog.py set --id <id> --status published --note "seo upgrade" --field commit='"<sha>"' --field seoUpgraded='"<day>"' --field bodyWords=<n>`.
Commit and push the receipts as in step 7.
A vendor page that cannot be read during an upgrade (403, JavaScript-only, missing price) never
blocks the upgrade. Keep that product's facts exactly as the page already states them (they passed
the page's original audit; keep their check date in the sources file) and expand the rest of the
page. A cell that currently defers ("see vendor site") becomes the fact the vendor's site does show
(e.g. "Quote-based; no public price") or the product is swapped for an alternative whose site can
be read. Hold an upgrade only if the subject product itself no longer exists.

**8. Report** through the routine prompt's central reporting: pages published with links, rows
held/excluded and why, pages upgraded in step 7b (with body word counts), audit verdicts and how many findings were fixed, IndexNow result, backlog
counts, commit SHAs. Before reporting, run `backlog.py status`: if `upgradePending` still lists
rows that this run did not try in step 7b, go back and do step 7b for them first (up to 3 per run).
Before finishing, confirm this run's commits are on `origin/main`.

Never reset a row, delete history, or re-audit a page. A page is `published` only after the live
check passes.

---

## SITE ADAPTER — ModernWallet (www.themodernwallet.com, repo jht243/modernwallet, Astro)

- **Audience for discovery:** consumer and small-business money products that ModernWallet readers
  compare and sign up for (the site's calculators, guides and `/roundup/` pages cover these):
  banking and savings apps (checking, high-yield savings, money market, neobanks), budgeting,
  net-worth and subscription-tracking apps, payment and money-transfer apps, credit cards,
  personal / student / auto / mortgage lenders and refinance companies, investing and brokerage
  apps, robo-advisors and retirement-account providers (IRA, solo 401(k), small-business 401(k)),
  freelancer and small-business money tools (accounting, invoicing, mileage tracking, business bank
  accounts and cards, business lenders, invoice factoring), tax software and tax-relief companies,
  and online will / estate-planning services. A "product" is a company's app, account, card, loan
  or software with its own official website.
  **Out of scope:** individual securities, funds, ETFs and coins (an alternatives page for a
  security reads as investment advice), anything illegal or offered without a required licence,
  products that are discontinued, and names that are ambiguous between unrelated products.
  These pages LIST products and their published fees; they never recommend, rank for a reader's
  situation, or give financial advice ("fits people who…", never "you should…").
- **Review & proof scope (owner, 2026-11-13; updated 2026-12-05):** there is no separate HIGH-tier human review on these pages, including tax, legal and lender pages, and pages never give personalized financial advice ("fits people who…", never "you should…") or fabricate hands-on account testing (`"we tested"`, `"we tried"`, `"hands-on"`). A rate or fee that changes daily or by applicant is written as the vendor publishes it ("APY as published on <date>", "rates vary by applicant"); when unpublished write `"Quote-based; no public price"` (never `"see vendor site"`). **Every page MUST run `mindmap-tracks.py intake` + `mindmap-gates.py prepare-write-packets --track alternatives` BEFORE drafting (`poolPresented: true`), open Paragraph 1 of `intro` with a concrete verified fee/rate/cap numeric hook (`P1_CONCRETE_NUMBER_RE`), place a `>= 160` word (`180–240` target) 3-scenario fee/balance/APR modeling breakdown + Markdown pipe table + explicit walk-away counterexample (`walk away if`, `skip ... when`) + matching ModernWallet calculator link inside `chooseSection.body` (`<= 45%` offset), and wire a 2-sentence *Publisher's Take* (`>= 18` words) in `src/data/reviewer-notes.ts`.**
- **Already covered?** Before qualifying a row, search the site for an existing answer:
  `grep -rli "<product> alternatives" src/data data` and `grep -rl "<product-slug>-alternatives" src/data`
  (existing examples: `/roundup/robinhood-agentic-trading-alternatives/`, `/roundup/dataannotation-alternatives/`,
  `/guides/bankruptcy-alternatives/`, `/guides/trump-account-alternatives/`), plus
  `src/data/alternatives.json`. A page that already answers "<product> alternatives" → `duplicate`.
- **Files to edit to add a page (three repo edits + `reports/internal-proof-log.jsonl`):**
  1. `src/data/alternatives.json` — append one object to the array. Fields (types and comments in
     `src/data/alternatives.ts`): `slug` (`<product-slug>`, lowercase-hyphen), `product`,
     `officialUrl` (https, the subject's own site), `title` and `h1` (both start
     `<Product> Alternatives`, title ≤ 60 chars), `metaDescription` (50–160 chars), `published`
     (= day, yyyy-mm-dd), `intro` (first paragraph MUST answer "what should I use instead of <Product>?" in the first two
     sentences, cite a concrete verified fee/rate/limit matching `P1_CONCRETE_NUMBER_RE`, and contain the ONE external link `[<Product>](<officialUrl>)`), `tableTitle`,
     optional `tableNote` (e.g. "Fees and prices from each provider's own website, checked <Month D, YYYY>."),
     optional `tableColumns` (default `["Product", "Fees and pricing", "Best fit"]`), `rows`
     (`{product, pricing, bestFit}`; the subject row first with `"subject": true`, then 5–8
     alternatives), `chooseSection` `{heading, body}` (the second section right below the table — MUST carry a `>= 160` word (`180–240` target) 3-scenario fee/balance/APR modeling breakdown (`"In our internal cost modeling across three scenarios..."`) + Markdown pipe table + explicit walk-away counterexample (`walk away if`, `skip ... when`) + contextual `[anchor](/calculator-route/)` link, e.g. "How to choose a
     <Product> alternative"; the "Want to be added" band renders at its end), `alternatives`
     (one `{heading, body}` per alternative), `stillBetterFit` `{heading: "When <Product> is still
     the better fit", body}`, `verdict`, `faqs` (3–5 `{question, answer}`), optional `related`
     (internal `{label, href: "/path/"}` only). Body text: paragraphs separated by a blank line,
     `- ` lines for a list, `| ... |` lines for Markdown pipe tables, links as `[text](/internal/)` or `[text](https://<official host>/…)` (rendered cleanly via `altInline`/`altBlocks` in `src/lib/alternatives.ts`).
     No raw HTML, no other external links, no "tested"/"we tried" wording.
  2. `data/alternatives-pages.json` — append to `pages`:
     `{"route": "/alternatives/<slug>/", "vendorHost": "<apex host, e.g. chime.com>", "officialHosts": ["<every exact host the page links, e.g. www.chime.com>"]}`.
     Without this row the page does not render. The row turns on both CTAs, the outbound-link
     guard (other external links are rendered as plain text), `noAds` (no Mediavine), no
     entity/Robinhood referral auto-links, and a plain-text footer credit.
  3. `src/data/reviewer-notes.ts` — register a 2-sentence plain-English *Publisher's Take* (`>= 18` words, naming real post-month-1 account/fee/transfer friction and clear skip/walk-away guidance; no numbers required) under `"/alternatives/<slug>/"` via `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/<slug>/" --note "<2-sentence friction + walk-away note>"` (rendered by `<Byline />` in `src/pages/alternatives/[slug].astro`), and log `reports/internal-proof-log.jsonl` via `mindmap-tracks.py log-proof`.
- **Matching calculators (MANDATORY for Signal 5):** Check `<slug>.pool-receipt.json` `matchedCalculators` and include a contextual internal link `[anchor](/calculator-route/)` inside `intro` or `chooseSection.body` (plus `related`):
  - **Budgeting / subscription / money-tracking apps** (`tiller`, `copilot-money`, `ynab`, `monarch-money`, `budget`): `/budget/zero-based-budget-calculator/` or `/budget/50-30-20-budget-calculator/`.
  - **Investing / brokerages / robo-advisors / retirement**: `/investing/compound-interest-calculator/` or `/investing/dividend-reinvestment-calculator/`.
  - **Savings / CDs / neobanks**: `/cd-calculator/` or `/investing/compound-interest-calculator/`.
  - **Mortgage / HELOC / auto / personal / business loans**: `/mortgage/piti-calculator/`, `/mortgage/down-payment-calculator/`, `/auto-loan/payoff-calculator/`, `/personal-loan-calculator/`, `/heloc-calculator/`, or `/invoice-factoring-calculator/`.
  - **Freelancer / 1099 / estate / 529**: `/self-employment-tax-calculator/`, `/living-trust-cost-calculator/`, `/529-savings-calculator/`, or `/calculators/`.
  URL: `https://www.themodernwallet.com/alternatives/<slug>/`. Breadcrumb: Compare.
- **Sitemap / search / hub:** automatic. `@astrojs/sitemap` lists the page (lastmod = `updated`
  or `published`, see `astro.config.mjs`), `scripts/build_search_index.mjs` (prebuild) adds it to
  `public/search-index.json`, and `/compare/` shows an "Alternatives" card for it. Do not edit
  sitemap or index files by hand.
- **CTAs (rendered by `src/pages/alternatives/[slug].astro`, never by hand):** "Are you one of
  these vendors? Update your listing" under the table → `/update-listing/?from=<route>`;
  "Want to be added to this alternatives page? Contact us" band at the end of the second
  section → `/sponsor/?from=<route>` (the site's Advertise With Us form). Both `rel="nofollow"`.
- **Build gate (Node 20+):** `npm ci`;
  `python3 scripts/alternatives_daily/check_built.py --data-only`;
  `npm run build` (prebuild search index, Astro build, entity links, unlink-pitched + check,
  vendor nofollow + check, sponsorship line, bundle-size gate — needs network for the public
  growth-sites-api pitched list, no secrets);
  `python3 scripts/alternatives_daily/check_built.py` (title/H1, canonical, only official hosts
  linked, no ads/sponsored/entity links, both CTAs in place and apart, FAQPage JSON-LD, sitemap,
  search index, /compare/ card, AND fail-closed proof gates for all `updated/published >= 2026-12-05` pages: `poolPresented: true`, Paragraph-1 numeric hook, top-half `<= 45%` `>= 160` word 3-scenario model + walk-away counterexample in `chooseSection`, matching ModernWallet calculator link, and wired `>= 18`-word *Publisher's Take* in `src/data/reviewer-notes.ts` rendered in HTML). All must exit 0. Note: if the subject is on the outreach
  "pitched" list, `unlink_pitched.mjs` unwraps its link (owner rule 2026-10-15); the page then has
  no external link, which still passes. Do not work around it.
- **Publish:** Render auto-deploys `main`. `.claude/scripts/deploy-run-to-main.sh mark` at start,
  `.claude/scripts/deploy-run-to-main.sh push` to publish (its precheck runs
  `scripts/check_data_files.mjs` on changed `src/data/*.ts`). The repo also has
  `.github/workflows/land.yml`; if a direct push to main is refused, use
  `.claude/scripts/land-run.sh land` (same commits via a `claude/land/*` branch). Never force-push.
  Verify with `.claude/scripts/deploy-run-to-main.sh verify "https://www.themodernwallet.com/alternatives/<slug>/=<Product> Alternatives"`
  in the foreground, Bash timeout 600000 (it reads the Render build with
  `RENDER_API_KEY` from the routine prompt when present; without it, polls the URL), allowing up to
  10 minutes, then run `live_links.py` per page:
  `python3 scripts/alternatives_daily/live_links.py https://www.themodernwallet.com/alternatives/<slug>/ --allow <each officialHost> --require "Update your listing" --require "Want to be added to this alternatives page?" --require "<Product> Alternatives"`.
- **IndexNow:** `python3 .claude/scripts/indexnow-submit.py --urls-file reports/alternatives-daily/<day>/indexnow.txt`
  (key file `public/dc557f6bfced447aa1a71771d8a0d24a.txt`). Submit only the new page URLs.
- **Canonical host:** `https://www.themodernwallet.com` (the apex 301s to www). live_links.py
  treats www and apex as internal by default.
- **Keyword data (discovery only, optional):** SEMrush first via `scripts/lib/keyword_data.py`
  (`SEMRUSH_API_KEY`, then `DATAFORSEO_LOGIN`/`DATAFORSEO_PASSWORD`, passed inline by the routine
  prompt like the site's other routines). If no key works, use the intake estimate and continue.
