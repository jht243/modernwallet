---
mindmap_pass_date: 2026-12-16
source: "reports/mindmap-pass/2026-12-16-xtrends-run/brief.txt"
interpreted_brief: "Unattended x-trends run for ModernWallet. Two news-driven ENRICH rows on existing pages: (1) CMS extended the HealthCare.gov Jan 1 coverage deadline from Dec 15 to Dec 22, 2026 (5:00 a.m. ET Dec 23) with Feb 1 coverage through Jan 31, 2027 and auto re-enrollment for current enrollees, so the ACA guide's stale Dec 15 / 1 day left statements must be corrected; (2) the FTC's $16 million Klarna buyer-protection order (Dec 15) adds a protection-gap section to the BNPL risks guide. thinkorswim outage dropped in triage."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lookup: /guides/aca-id-verification-december-15-deadline - reader goal: finish ACA enrollment by the Jan 1 deadline; page (updated 2026-12-14) says HealthCare.gov deadline Dec 15 with 1 day left, now contradicted by the CMS bulletin sent 12/15/2026 8:20 PM EST. Scout bullet [ENRICH]. Autocomplete: 'what is the aca deadline for 2026', 'when is aca deadline' (ac-aca.csv); no tool volume (SEMRUSH key absent), fresh-trend rule applies. | Correct and refresh the existing guide in place: HealthCare.gov Jan 1 deadline Dec 22 (5:00 a.m. ET Dec 23), Feb 1 coverage by Jan 31, 2027, auto re-enrollment for current enrollees who do not pick a plan; rework the stale table, Dec 15 sections, FAQs, takeaway, title/meta and sources; keep slug. | update existing body text | /guides/aca-id-verification-december-15-deadline/ | article | text + comparison table | text + comparison table | unread (DataForSEO unavailable) | SERP not read: DataForSEO unavailable; demand from fresh news plus autocomplete question sweep. | When is the ACA enrollment deadline for Jan 1 coverage after the extension, and what should I do now? [verb-only - no PAA; ac 'what is the aca deadline for 2026', 'when is aca deadline'] | HealthCare.gov states: enroll by Dec 22, 2026 (5:00 a.m. ET Dec 23) for Jan 1 coverage, or by Jan 31, 2027 for Feb 1; current enrollees who do nothing are auto-re-enrolled for Jan 1; state exchanges set their own dates. Shape: verdict with break-even (6 days left from Dec 16 versus 31 uncovered days). | section 1: States and HealthCare.gov deadlines after the Dec 22 extension (replaces 'States That Extended the Dec 15 Deadline') | A1 |
| lookup: /guides/buy-now-pay-later-risks - reader goal: understand BNPL risks and protections; page (updated 2026-09-25) has no Klarna or FTC buyer-protection content and says protections depend on user agreements. Klarna FTC order announced Dec 15, 2026. Autocomplete: 'how does klarna buyer protection work', 'how good is klarna buyer protection' (ac-klarna.csv); estimate bands klarna buyer protection 500-5000/mo, klarna ftc settlement 150-1500/mo, klarna refund 50-500/mo (NOT measured). | Add a section in position 1-2 on Klarna's $16 million FTC order: what buyer protection excluded, what FTC alleged, order terms, what the release does not say about refunds, a modeled 3-scenario exposure table with walk-away counterexample and credit-card dispute alternative; backfill P1 $16 million hook, calculator link and Publisher's Take; update FAQ and sources. | update existing body text | /guides/buy-now-pay-later-risks/ | article | text + comparison table | text + comparison table | unread (DataForSEO unavailable) | SERP not read: DataForSEO unavailable; demand from fresh news plus autocomplete question sweep. | Which purchases does Klarna buyer protection not cover, and how do I get a refund? [verb-only - no PAA; ac 'what is klarna buyer protection', 'how does klarna buyer protection work'] | Per the FTC: services and event purchases (concert tickets, flights, lodging) and purchases made with the Klarna One-Time Card were excluded; the release does not state a refund process or amount, so file a dispute with Klarna and use a credit card's billing-error rights for excluded purchases. Shape: pick with its boundary. | section 1: Klarna's $16 Million FTC Order and What Buyer Protection Left Out (inserted before 'Loan Stacking') | A2 |

## Original request and acceptance

Correct the ACA deadline guide to the CMS Dec 22 extension and add the Klarna FTC buyer-protection exclusions to the BNPL risks guide, with verified primary facts, modeled (never tested) 3-scenario proof, walk-away counterexamples, matched calculator links and Publisher's Takes.

- **id:** REQ-1
**description:** Refresh /guides/aca-id-verification-december-15-deadline/ for the CMS Dec 22 extension (Jan 1 coverage), Jan 31 for Feb 1 coverage, auto re-enrollment, state exchange caveat; replace stale Dec 15 / 1 day left statements in body, table, FAQs, takeaway, metadata and sources.
**acceptance:** Rendered page contains no statement that HealthCare.gov Jan 1 deadline is Dec 15 except as history; states Dec 22 5:00 a.m. ET Dec 23, Jan 31 / Feb 1, auto re-enrollment, links CMS bulletin; modeled table and walk-away present; Idaho Dec 18 not stated.
**actionIds:** - A1
- **id:** REQ-2
**description:** Add Klarna $16M FTC settlement section to /guides/buy-now-pay-later-risks/: which purchases buyer protection excluded, what FTC alleged, order terms, refund path, sourced to FTC press release.
**acceptance:** Rendered page leads with $16 million hook, names excluded categories and One-Time Card, cites FTC release, states what the release does not say about refunds, has modeled 3-scenario table + walk-away, calculator link and Publisher's Take.
**actionIds:** - A2

### Presentation — A1

**medium:** text + comparison table
**placement:** Existing guide, section 1 and intro, 3-scenario table in top half
**reason:** Finite cases (auto re-enroll, finish by Dec 22, miss Dec 22) decide the action; a static table answers it without input.
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** The three finite cases decide the answer without reader inputs; the existing matched calculator is linked beside the table for readers who want their own numbers, so no new tool is built.
**animation:** **decision:** not-useful
**reason:** Dates and a three-row table read faster static.

### Presentation — A2

**medium:** text + comparison table
**placement:** Existing guide, new first section
**reason:** Three finite purchase types show where buyer protection stops; static table is enough.
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** The three finite cases decide the answer without reader inputs; the existing matched calculator is linked beside the table for readers who want their own numbers, so no new tool is built.
**animation:** **decision:** not-useful
**reason:** Static table is quicker to read.

## Emerging search patterns (clusters)

- No emerging clusters detected this run (two ENRICH rows from a trend scout; adjacent Klarna refund/settlement phrasing covered inside A2).

## Exclusions

- thinkorswim desktop outage Dec 16: transient outage, no durable question (dropped in MAIN triage; not used).
- Idaho 'extended Jan 1 deadline to Dec 18': scout claim not verifiable from any source found (research/sources/idaho-check.txt); excluded from page copy.
- No new-page rows: both candidates are exact-slug ENRICH of existing pages, so no `Create new content` and no newPageBriefs.

## New-page briefs

## Execution plan

1. Record advisory cannibalization check (no destructive merges).
2. Apply any approved metadata updates (or N/A when none in chart).
3. Generate net-new approved routes with verified evidence packets.
4. Run independent Phase 4 rendered-page audit on all changed routes.
5. Apply any approved existing-page body enrichments (or N/A when none).
6. Add approved inbound and outbound internal links across inspected routes.
7. Update sitemaps and prepare IndexNow URL list without pre-deploy ping.
8. Compile Phase 8 execution and cluster summary.
9. Commit, deploy to main, verify HTTP 200 live renders, and submit IndexNow.

Publication scope: commit: True, push: True, liveVerification: True, indexNow: True

## Preparation check

| Check | Result | Evidence |
|---|---|---|
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-16-xtrends-run/readiness.md) |

Approve this plan to start the listed content work?
