---
mindmap_pass_date: 2026-12-14
source: "reports/mindmap-pass/run-2026-12-14-xtrends/brief.txt"
interpreted_brief: "Enrich the existing ACA ID-verification/Dec 15 deadline guide with the state-marketplace outage (Vimo vendor) deadline extensions that primary sources confirm: Georgia and Pennsylvania Dec 22, Illinois Dec 31, redo-after-Dec-10 notes for Pennsylvania and Illinois, Nevada outage and its own Dec 31 date (not confirmed as an extension), HealthCare.gov states keep Dec 15. Drop unverified state claims."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lookup: /guides/aca-id-verification-december-15-deadline - reader goal: finish ACA enrollment by Dec 15 when ID checks stall; page (updated 2026-12-11) has none of the Dec 10-13 state exchange outage extensions. Adjacent-demand evidence (autocomplete estimates, NOT measured): pennie deadline extended 150-1500/mo, georgia access deadline 50-500/mo. No other page covers state extensions. Checked commits: git log of src/data/guides.ts shows the 2026-12-11 creation only. | Add a first section 'States That Extended the Dec 15 Deadline' (state table, redo notes, modeled 3-scenario days-left table with walk-away counterexample) to /guides/aca-id-verification-december-15-deadline/, update intro, FAQ, takeaway and sources, refresh Publisher's Take. | update existing body text | /guides/aca-id-verification-december-15-deadline/ | article section with table | text + comparison table | text + comparison table | unread (DataForSEO unavailable) | SERP not readable this run (no DataForSEO access); fresh news trend, keyword tools lag; news coverage from Inquirer, NBC, state sites. | Which states extended the ACA Dec 15 deadline after the state marketplace outage, and what must I redo? [verb-only - no PAA, no completions] | Georgia and Pennsylvania moved Jan 1 coverage deadlines to Dec 22 and Illinois to Dec 31; Pennsylvania and Illinois users must redo Dec 10 actions; HealthCare.gov states keep Dec 15 (shape: list/figure). | section 1: 'States That Extended the Dec 15 Deadline' | A1 |

## Original request and acceptance

A reader on the ACA deadline page on Dec 14 learns which state exchanges moved their Jan 1 deadline, to what date, what to redo, and that HealthCare.gov states still use Dec 15.

- **id:** REQ-1
**description:** Add state-by-state outage deadline extensions only where primary sources confirm them (GA/PA Dec 22, IL Dec 31; Nevada stated date and outage), drop unverified claims
**acceptance:** New section in the guide lists each verified state with date and a linked primary source; no unverified state appears
**actionIds:** - A1
- **id:** REQ-2
**description:** Include redo-after-Dec-10 notes and that HealthCare.gov states keep Dec 15
**acceptance:** Section states PA and IL Dec 10 actions were not retained and must be redone, and HealthCare.gov states keep Dec 15
**actionIds:** - A1
- **id:** REQ-3
**description:** Honor 5-signal guardrail, modeled not tested
**acceptance:** P1 number+unit hook, top-half 180-240w 3-scenario modeled table with walk-away counterexample, link to /budget/aca-subsidy-calculator/, registered Publisher's Take, no testing claim
**actionIds:** - A1

### Presentation — A1

**medium:** text + comparison table
**placement:** New section 1, after the intro, top half
**reason:** Finite state cases with fixed dates are answered by a scannable table; the reader's own state determines the row
**readerInputs:** - State of residence
**interaction:** **decision:** not-useful
**reason:** Five fixed state rows; a lookup table answers it without input widgets. The existing ACA subsidy calculator is linked for cost.
**animation:** **decision:** not-useful
**reason:** Static dates; motion adds nothing

## Emerging search patterns (clusters)

- No emerging clusters detected this run.

## Exclusions

- Nevada 'extended to Dec 31': not confirmed as an extension (Dec 31 is Nevada's standing Jan 1 deadline in its 2025 release); stated only as Nevada's own deadline with outage status.
- MN, NJ, NM, OR, VA deadlines: no primary source retrieved; omitted, reader told to check their exchange.
- Outage cause/cyberattack: unconfirmed, WSJ/AP claims via secondary sources not used.
- X posts (ABC7Chicago, ReinventTrust) and isitahack.com: untrusted/secondary, not used as claim sources.
- Testing label: no tests run; ordinary presentation, modeled analysis only.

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/run-2026-12-14-xtrends/readiness.md) |

Approve this plan to start the listed content work?
