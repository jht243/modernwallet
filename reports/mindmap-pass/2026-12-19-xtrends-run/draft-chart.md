---
mindmap_pass_date: 2026-12-19
source: "reports/mindmap-pass/2026-12-19-xtrends-run/request-brief.txt"
interpreted_brief: "The owner's daily X trend scout flagged the IRS second Get Ready reminder (IR-2026-149, Dec 7, 2026) for the 2027 filing season: readers want a verify-before-filing checklist covering withholding, the new Working Families Tax Cuts deductions, IRS Individual Online Account setup and direct-deposit details so refunds are not delayed. Brief is a single trend bullet (input modality: news article/trend scout). Decision: enrich the existing /guides/common-tax-filing-mistakes/ guide rather than publish a near-duplicate; correct the scout's 'before Dec 31' framing because the IRS release sets no Dec 31 deadline."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lookup: /guides/common-tax-filing-mistakes/ - reader wants to avoid errors and delays when filing (same reader goal, strongest home); no page covers the 2027 filing-season Get Ready checklist (coverage-lookup.txt: no existing homes for the exact intent). Lens 1 direct intent from the scout bullet. Demand: autocomplete estimate only (keys absent): irs online account est. 500-5000/mo, get ready for tax season est. 75-750/mo, tax return checklist est. 50-500/mo, irs get ready 2027 filing season est. 0-25/mo, source estimate NOT measured; fresh-trend rule applies. The guide mentions bank details only in one sentence and none of the 2026 new deductions, Online Account, or paper-check change. No prior commits add Get Ready content (git log -S checked: last edits to this file 2026-12-18, unrelated). | Add section 'Get Ready for the 2027 Filing Season: What to Verify Before You File' to /guides/common-tax-filing-mistakes/ in slot 1 (additive, existing sections preserved), with top-half 3-scenario table, walk-away line, calculator links, FAQ and Publisher's Take [article section + table] | update existing body text | /guides/common-tax-filing-mistakes/ | article | text + comparison table | text + comparison table | unread (DataForSEO credentials absent in this run; no live SERP read possible) | SERP unread; reason: DATAFORSEO_B64 not present in environment. Autocomplete question sweep used instead. | What should I verify before filing my 2026 return so my refund is not delayed? [PAA unavailable (no DataForSEO key); ac 38/43 question completions on 'tax refund delay' ask why/whether a refund is delayed] | Confirm four things before filing: IRS Individual Online Account access, direct-deposit details entered only on IRS.gov or your filing software, correct SSNs and records for the new deductions and credits you will claim, and withholding via the IRS Tax Withholding Estimator. Shape: list with conditions. | section 1: 'Get Ready for the 2027 Filing Season: What to Verify Before You File' | A1 |

## Original request and acceptance

Give readers filing 2026 returns in 2027 a primary-source-verified checklist of what to confirm before filing (withholding, new deductions, Online Account, direct deposit), placed on the best existing page, with the site's 5-signal proof.

- **id:** REQ-1
**description:** Verify every fact about the IRS Get Ready reminder and the 2026 Working Families Tax Cuts rules against irs.gov primary sources and cover withholding, new deductions, IRS Online Account setup and direct-deposit details.
**acceptance:** The enriched section states only facts present in the saved IRS source texts (IR-2026-149, WFTC individuals page, Tax Withholding Estimator page) with inline irs.gov links; no Dec 31 IRS deadline or delay-duration figure is asserted.
**actionIds:** - A1
- **id:** REQ-2
**description:** Run coverage_lookup, record the Duplicate check row, and prefer enriching an existing tax-season page over a near-duplicate.
**acceptance:** readiness.md carries the Duplicate check row; the only action is an update to /guides/common-tax-filing-mistakes/ and no new route is created.
**actionIds:** - A1
- **id:** REQ-3
**description:** Include the walk-away counterexample, matching calculator link and Publisher's Take per the 5-signal guardrail on the touched non-exempt page.
**acceptance:** Rendered page shows a P1 number+unit hook, a top-half 180-240 word 3-scenario block with table and walk-away line, links to /paycheck-calculator/ and /car-loan-interest-deduction-calculator/, and a registered 2-sentence Publisher's Take.
**actionIds:** - A1
- **id:** REQ-4
**description:** Save the chart at reports/mindmap-pass/2026-12-19-xtrends.md and have prose written by content_gen.py, not by the agent.
**acceptance:** Chart exists at that path; the new section has a content_gen .meta.json committed beside its draft.
**actionIds:** - A1

### Presentation — A1

**medium:** text + comparison table
**placement:** Existing article, new section 1 ahead of the existing 'Why Common Tax Mistakes Cost More Than You Think' section; table within the top 40 percent of the page
**reason:** The reader's job is a checklist plus a sense of the dollars at stake for their own filer type; three modeled filer profiles in a finite table answer it, and the matched paycheck calculator covers the variable-input withholding check.
**readerInputs:** - Filer type (single/joint)
- Which new deduction applies (overtime, tips, car loan interest)
- Marginal bracket
**interaction:** **decision:** not-useful
**reason:** A finite three-scenario table answers the checklist question statically; the reader-adjustable withholding and car-loan inputs already live in the existing /paycheck-calculator/ and /car-loan-interest-deduction-calculator/, which the section links instead of rebuilding.
**animation:** **decision:** not-useful
**reason:** A static table answers faster; no changing values to explain.

## Emerging search patterns (clusters)

- No emerging clusters detected this run. Lens 2 expansion was limited to the Autocomplete sweep because SEMRUSH and DataForSEO keys were absent; the 'tax refund delay' and 'get ready for tax season' sweeps surfaced only refund-status and generic season-prep phrases already served by the target page. Lens 3 (vs/alternatives/pricing): no comparable entity in the brief.

## Exclusions

- Net-new page /guides/irs-get-ready-2027-filing-season: dropped, near-duplicate risk with /guides/common-tax-filing-mistakes/ and no demand evidence beyond an est. 0-25/mo autocomplete band; enrichment chosen (coverage-lookup.txt).
- Trump Account $1,000 pilot contribution: already covered by 9 existing guides (trump-accounts, trump-account-eligibility, trump-account-rules and others); one-line pointer only, no new section.
- Digital asset reporting and Form 1099-K thresholds: IRS-listed items already answered on the target page (crypto FAQ); only the $20,000 and 200-transaction 1099-K figure may appear as a verification line.
- Seniors' $6,000 deduction: already covered by /guides/senior-deduction-social-security/; not expanded here.
- Scout framing 'verify before Dec 31': not an IRS deadline (IR-2026-149 says 'now'); excluded as a stated deadline. Only the Estimator's 'update it again in late December' is usable.
- Estimated-tax Q4 due date: not extractable from saved IRS text, excluded.
- Approved client/fleet cases: none selected (cases-preview.json); no relevant anonymized record for an IRS refund-prep checklist.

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-19-xtrends-run/readiness.md) |

Approve this plan to start the listed content work?
