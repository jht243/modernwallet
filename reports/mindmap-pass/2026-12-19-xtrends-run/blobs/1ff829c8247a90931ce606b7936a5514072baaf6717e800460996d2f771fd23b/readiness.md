# Readiness report: 2026-12-19 X trends (themodernwallet.com), job xtrends-2026-12-19-modernwallet

Author: mindmap-build. Candidate: IRS "Get Ready" for the 2027 filing season (one scout bullet, verbatim in request-brief.txt).

## Duplicate check
passed — 1 new-page rows checked, 1 matched an existing page (routed to enrichment of /guides/common-tax-filing-mistakes/; coverage_lookup found no page for the exact intent, and the prefer-enrichment rule applies)

## Preparation check (per-page)
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| /guides/common-tax-filing-mistakes/ (enrich) | coverage-lookup.txt: no existing "get ready / 2027 filing season" page; topical home = this guide (refund delays, bank details, 1099 matching, filing prep). Not duplicate of w-4-withholding-allowances (W-4 mechanics) or tax-tips (planning). git log -S shows no prior commit adding Get Ready content. | No local testing permission applies to tax/financial-service guidance (_experience.md G excludes legal/financial/professional services). Ordinary presentation; no TESTED label, no howWeTested. | basis: calculated (3-scenario model of tax at stake, run by script at WRITE) plus reported IRS facts. Not a test. | Verify-before-filing checklist; conditional; names who this does not fit and what flips it. | research/sources/*.txt, research/coverage-lookup.txt, research/keyword-volumes.json |

## Source research (primary, verbatim copies saved, UTC retrieval 2026-12-19)
- IR-2026-149 (Dec 7, 2026): research/sources/irs-reminder-get-ready-now-for-2027-filing-season.txt. Facts: second Get Ready reminder; IRS app does not replace IRS.gov or Online Account; Online Account shows payment history, refund/amended return status, records, digital notices; paper refund checks generally stopped after Sept 30, 2025 (Executive Order 14247) with limited exceptions; confirm direct deposit info before filing; IRS will not call, text, email or pop-up for bank account info; AOTC/LLC require SSNs for taxpayer, spouse, and dependent student starting tax year 2026; Form 1099-K threshold $20,000 and more than 200 transactions; digital asset question on every Form 1040; "check withholding or estimated tax payments".
- Working Families Tax Cuts individuals/workers page (last updated Aug 27, 2026 per fetch summary): research/sources/working-families-tax-cuts-individuals-and-workers.txt. Facts: 2026 standard deduction $32,200 MFJ / $16,100 single / $24,150 HoH; 2026 brackets; seniors $6,000 (2025-2028, phaseout over $75,000/$150,000 MAGI); tips up to $25,000 (SSN, joint filing if married, phaseout over $150,000/$300,000, SSTB exclusion); overtime premium up to $12,500/$25,000 joint; car loan interest up to $10,000, loan originated after Dec 31 2024, US final assembly, VIN on return, phaseout over $100,000/$200,000; lease payments excluded.
- IRS Tax Withholding Estimator page: research/sources/irs-tax-withholding-estimator.txt. Facts: for W-2 or pension withholding; about 25 minutes; check every January and after life changes; "If you change your withholding during the year, you may need to update it again in late December to withhold the right amount next year."
- IRS estimated taxes page saved (irs-estimated-taxes.txt); no 2027 due date relied on (not extractable from saved text), so the draft must not state a Q4 date.

## Correction to the scout framing (important for WRITE)
The scout bullet says "verify before Dec 31". The IRS release says "now" and gives NO Dec 31 deadline. The only supported year-end hook is the Estimator's late-December withholding update. The page must not present Dec 31 as an IRS deadline. "Refund delays" are the IRS's general framing ("avoid filing errors, refund delays"); no IRS delay-duration figure exists, so none may be stated. Trump Account $1,000 pilot, digital assets, 1099-K are IRS-listed items already covered elsewhere on the site; only a one-line pointer is allowed.

## Keyword evidence
Keys DATAFORSEO_B64 and SEMRUSH_API_KEY were NOT present in the environment of this run (status output: semrush unavailable, dataforseo off). Per the demand ladder the run fell to labelled Google Autocomplete estimates (research/keyword-volumes.json): "irs online account" est. 500-5000/mo, "get ready for tax season" est. 75-750/mo, "tax return checklist" est. 50-500/mo, "irs get ready 2027 filing season" est. 0-25/mo. All source=estimate, NOT measured. Fresh-trend rule: low volume does not veto. No live SERP/PAA read was possible (DataForSEO unavailable), so SERP verdict is unread and PAA is replaced by the Autocomplete question sweep (research/autocomplete-refund-delay.csv: 38 of 43 question completions ask why/whether a refund is delayed).

## Evidence and 5-signal plan for /guides/common-tax-filing-mistakes/ (non-exempt how-to page)
- P1 hook: concrete number+unit in opening of the new section (for example $25,000 tips deduction cap, $12,500 overtime cap, $10,000 car-loan interest cap, $20,000 and 200 transactions for 1099-K).
- Top-half 180-240 word 3-scenario model + structured table: tax at stake for three illustrative filers if a new deduction is entered correctly versus dropped, computed by a saved script from the IRS 2026 brackets (single 12%/22%, MFJ 22%). basis calculated; assumptions stated beside the table. Never claims delay length.
- Walk-away counterexample inside the block: skip the new-deduction hunt when MAGI is above the phaseout start ($150,000 single / $300,000 joint for tips and overtime; $100,000 / $200,000 car loan), when the "overtime" is straight-time pay, or the car loan is a lease or pre-2025 loan.
- Matched calculator link: /paycheck-calculator/ (withholding check) and /car-loan-interest-deduction-calculator/.
- Publisher's Take: 2 sentences, generate-reviewer-note --register --also-bare-alias, route /guides/common-tax-filing-mistakes/ and bare alias. Existing page has none (checked reviewer-notes.ts).
- Legacy backfill: existing page lacks all five signals; WRITE inspects the page on disk and adds them additively, preserving title, h1, slug and prose; add updated date and dateModified.

## Approved-case selection
research/cases-preview.json (9 candidates). None fits an IRS refund-prep checklist without implying individualized tax advice; selected: none; reason recorded. Medical-practice experience is not relevant here.

## Takeaway brief
Conclusion: before filing, confirm four things in order: (1) IRS Individual Online Account access, (2) direct-deposit routing/account numbers entered only on IRS.gov or the filing software, (3) correct SSNs and records for the new deductions/credits you plan to claim (VIN for car loan interest, SSNs for AOTC/LLC), (4) withholding via the Tax Withholding Estimator, with the late-December update the IRS page mentions. Applies to W-2 and gig filers filing 2026 returns in 2027. Flips when: MAGI above phaseouts, no qualifying expense, no bank account (IRS says open one; paper checks only limited exceptions), or income that does not fit the Estimator. Evidence basis: calculated model plus reported IRS facts. No testing claim.

## Review obligations
Site YMYL finance: factual profile STANDARD floor with HIGH treatment of consequential tax claims (budget 2 audits). No professionalReviewRequired flag. Not a medical page; no liabilityBlock candidate.

## Execution scope
Commit, push, live verification and IndexNow within the existing unattended x-trends authorization (user instruction: unattended, Phase 0 treated as approved; the caller said do not commit or push in BUILD).
