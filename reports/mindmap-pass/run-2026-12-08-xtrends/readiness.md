# Readiness: xtrends 2026-12-08 (modernwallet) — BUILD round 1

Run ID a1f6eaa732f1467983750644aedcaeff; job xtrends-2026-12-08-modernwallet; preflight bundle preflight-build (35 parts, check = delivery-complete-sources-current).

## Duplicate check
passed -- 1 row checked (enrich, no new page), 1 matched an existing page: /guides/how-to-buy-anthropic-stock (exact slug, src/data/guides.ts:2751, updated 2026-11-25). coverage output: research/coverage-lookup.txt. Existing page has no Nasdaq-100 / index-fund section (grep for "Nasdaq-100|QQQ" in guides.ts: none). No commits name the topic. No new URL.

## Claim verification (primary-source status, honest)
- Inclusion Dec 21 (before open), annual December reconstitution, Fast Entry provisions, results of full reconstitution after close Dec 11: Nasdaq release dated Dec 3, 2026. nasdaq.com returned HTTP 503 twice; verified via GlobeNewswire copy on Finviz plus CNBC (Dec 3). Writer must cite CNBC and the Nasdaq URL (attributed to Nasdaq's release) and say "Nasdaq said".
- State officials' letter: ONLY via TheNextWeb relaying Reuters (Dec 8): treasurers of MA, NM, IL, WA and MD comptroller asked Nasdaq and FTSE Russell to delay; letters not public, Reuters could not verify them. Must be written as "reported by Reuters via TheNextWeb", not as established fact. X post (ReutersLegal) not fetched; not used.
- FTSE Russell Dec 11 add: reported by same article; attribute.
- NOT usable (unverified secondary): JPMorgan $12.7B passive buying, ~7% SpaceX day-one drop, Dec 15 lock-up expiry. Excluded.
- Price context usable: CNBC Dec 3 close $121.04 (+~8%). IPO $83, open $111.50 already on page (CNBC Nov 24).
- Nasdaq-100 weight for Anthropic: not stated by Nasdaq release; model uses assumed weights, labeled modeled.

## Evidence basis / label decision
basis: modeled (evidence/how-to-buy-anthropic-stock/model.py -> model-output.json). Not tested; _experience.md section G excludes financial services, so no TESTED format. Wording: "In our internal modeling, we assumed...". Finance/YMYL: general info, no personalized advice, HIGH-risk profile (investment claims).

## 5-signal backfill inspection (existing page)
- P1 numeric hook: present ($83, Nov 19). Update intro with Dec 21 / $121.04 fact via targeted edit.
- Top-half 3-scenario model + table + walk-away: existing top section is a holder-entry-price table (3-ish rows, no walk-away phrase). ADD new section 1 (placement: first section, before "After the IPO") of 180-240w: three assumed index weights (0.5/1/2%) x +/-25% ANT move on $10,000 index holding: $50/$100/$200 exposure; +/-$12.50/$25/$50; walk away if you want zero single-stock exposure, or already hold ANT directly.
- Calculator link: /investing/compound-interest-calculator/ (exists, spokes-investing.ts:14) plus existing tools pill /investing/.
- Publisher's Take: none for this page in src/data/reviewer-notes.ts (grep anthropic: none). WRITE must register under /guides/how-to-buy-anthropic-stock/ AND /how-to-buy-anthropic-stock/ via mindmap-tracks.py register-reviewer-note.
- Existing "what-is-an-ipo" inherited contradiction flagged by a past chart ("nothing trades yet") appears already fixed (line 13656 now says it began trading); out of scope.

## Keyword evidence
SEMRUSH/DataForSEO (keyword-volumes.json): no tool volume for any phrase; autocomplete estimates: "anthropic nasdaq 100" ~500/mo band (estimate, NOT measured), "anthropic qqq" ~50, "anthropic stock index fund" ~20. Fresh-trend rule: low volume does not veto; enrich-over-new-page.

## Other
Internal links to plan: /guides/what-is-an-index-fund/ (exists per past chart), /guides/concentrated-stock-position-risk/, /guides/how-to-buy-spacex-stock/. WRITE must verify routes exist. updated date bump + dateModified; sitemap lastmod refresh for the route; IndexNow after live 200.
