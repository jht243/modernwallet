# WRITE report, Round 1, job xtrends-2026-12-11-modernwallet (actor mindmap-write-1, context xt-1211-write, epoch 1)

Snapshot: reports/mindmap-pass/2026-12-11-xtrends-run/audit/preview-snapshot-v2.json (sha256 db4e13660b8225df47967c735fd2f02764e0af0648c4cba3b77d1e1985c15a2a)
Capture manifest: audit/capture-manifest-v2.json. The earlier preview-snapshot.json (sha 4a7caff8...) is SUPERSEDED (captured before the alternatives restructure; never audited). Do not reserve it.

Writer model: claude-opus-5-5 unavailable (both Anthropic keys: credit balance too low). All prose via content_gen.py on gemini-3.8-flash (FALLBACK, recorded in each .meta.json). Intro humanize not run (generator-written pages exempt).

Routes
- NEW /guides/aca-id-verification-december-15-deadline/ : entry added to src/data/guides.ts (after AMEX_GUIDES). Draft + meta in drafts/.
- ENRICH /alternatives/rocket-money/ (src/data/alternatives.json, updated bumped to 2026-12-11): new P1 intro paragraph; 3-scenario model + pipe table + walk-away moved into chooseSection (site gate check_built.py requires it there); new section "Rocket Money Settlement Facts and Yearly Cost Scenarios" at alternatives[0]; 3 PAA FAQs; verdict paragraph.
- LINK-ONLY /compare/aca-vs-medicaid/ (benefits-comparisons.ts) and /budget/aca-subsidy-calculator/ (benefits-spokes.ts): one inbound link each, updatedDate untouched.
- Publisher's Take registered (canonical + bare slug) for both content routes in src/data/reviewer-notes.ts; log-proof "published" receipts written.

Guardrails F-1..F-6 handling
- F-1: court status written as "sources we checked do not say whether the court has entered it"; no "pending approval"/"no admission"; five states only; $2.5M remainder not explained.
- F-2: Persona/ID.me attributed to HealthSherpa FAQ; Experian help desk + 30-minute wait listed before switching paths; high-risk definition attributed to KFF summary of CMS; federal-marketplace broker scope in intro, section 3, FAQ, takeaway; "selfie or camera face check", never video; extension "requested, CMS had not responded as of KFF Dec 9".
- F-3: $281.15 example labelled the site calculator's illustrative case; Feb 1 start = 31 days of January without Marketplace coverage, credit not called lost; walk-away conditional.
- F-4: scenarios use only on-page prices (Free $0, Premium+ $180/yr, $74.99 to $109 alternatives), Premium has no public price, conditional verdict, table note still "checked November 16, 2026", no testing claim.
- F-5: refund path = claims administrator will contact eligible consumers (NC DOJ); no claim URL/deadline invented.
- F-6: 3 on-topic PAA used as FAQs; cases-batch run (cases unchanged, none used). A1 deadline-head SERP was unread (task 40101); "winnable" covers the identity-verification head only.

Known deviations / doubts for AUDIT
1. Alternatives template rule (src/lib/alternatives.ts + check_built.py): only the subject's official site may be linked, so NC DOJ, FTC and HousingWire are named in plain text with dates, not hyperlinked (conflicts with the chart's "link NC DOJ/FTC" and the first-mention-link rule; site owner rule wins).
2. The dated box sits in the intro (P1) and a new section after the price table, not "directly after intro ahead of the table" (no template slot without a shared template change).
3. alternatives.json FAQs capped at 5 by site gate: removed 3 existing FAQs whose content is covered by the table/new FAQs (What should I use instead; Which alternative is free; Can another app cancel). Flagged as a change to existing prose.
4. Hand edits (single-sentence/word level) applied at splice to generator output: binder->first premium, ACA acronym expansion, high-risk wording to match KFF, unsourced phrases removed (frequently, flat under even lighting, higher manual processing risk, express consent), heading colon removed, "utilizes" FAQ sentence, bold markers removed (renderer does not parse **), testing wording removed from alternatives. No prose over one sentence was hand-written.
5. check_built.py also flags other pages (e.g. mercury) and a matching-calculator suggestion (social security calculator) for rocket-money that is not relevant; ignored.
6. No lint script exists in this repo (scripts/content_lint.mts absent); checked via grep for em-dashes/banned words, precheck-drafts PASS, check-write-scope PASS, check_built rocket-money clean, build + capture OK.
