---
mindmap_pass_date: 2026-12-11
source: "reports/mindmap-pass/2026-12-11-xtrends-run/brief.txt"
interpreted_brief: "Unattended X-trends scout run for ModernWallet. Bullet 1: ACA Marketplace open-enrollment deadline Dec 15 (Jan 1 coverage) plus new identity-proofing (ID upload, selfie, Experian, ID.me/Persona) that stalls broker-assisted applications; site has ACA subsidy calculator and ACA vs Medicaid but no deadline/ID-check page. Bullet 2: enrich /alternatives/rocket-money/ with a dated box on the Dec 10, 2026 FTC and five-state $27.5M proposed settlement (allegations, not findings; court approval pending)."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Lens 1 direct intent + news-driven (Dec 9-10 posts). lookup: no match for deadline/ID-check; nearest are /compare/aca-vs-medicaid/ (reader goal: eligibility/route comparison; mentions Dec 15 in one bullet) and /budget/aca-subsidy-calculator/ (reader goal: credit estimate; mentions Dec 15 in one clause) - neither explains identity proofing. Evidence: healthcare.gov deadline 480/mo KD81 (semrush 2026-12-11); healthcare gov identity verification est 150-1500 (autocomplete band, NOT measured); semrush 0 on exact 'aca identity verification'. | Create /guides/aca-id-verification-december-15-deadline/ as a dated how-to guide with a top-half 3-scenario table, walk-away counterexample, subsidy-calculator link and Publisher's Take | create new content | /guides/aca-id-verification-december-15-deadline/ | article - how-to/mechanism: the reader wants a method for finishing enrollment | structured guide with comparison table | structured guide with comparison table | winnable (AI Overview present, no forum domination) | DataForSEO SERP for 'healthcare.gov identity verification' 2026-12-11: taxnotes, finder.healthcare.gov, studocu, 211, fiercehealthcare; AI Overview present with no cited domains; PAA is off-topic (income/SSN) | How do I get covered Jan 1 by the Dec 15 ACA deadline when the new ID verification stalls my application? [PAA 0/6 on-topic: SERP PAA wandered (income/SSN questions); ac 5 completions healthcare.gov identity verification, 'how long does identity verification take on healthcare gov' sv 20] | Finish and pay by Dec 15 for Jan 1 coverage (Dec 16-Jan 15 means Feb 1), and if ID proofing stalls: mechanism - complete Experian questions, then Persona/ID.me ID upload plus selfie, or apply yourself on HealthCare.gov with an ID upload; do not wait for the deadline to be extended (requested, not granted as of Dec 9). | section 1: opening answer on dates and the stalled-ID path | A1 |
| Lens 1 news-driven (settlement announced Dec 10). lookup: exact existing page /alternatives/rocket-money (updated 2026-11-16) has no mention of the FTC/state settlement; keyword is_rocket_money_legit 4400/mo KD39, rocket money settlement 70/mo, rocket money alternatives 320/mo KD12 (semrush 2026-12-11). | Add a dated settlement box and short section to the existing page; preserve all existing prose; bump updated date and dateModified; additively backfill 5-Signal elements | update existing body text | /alternatives/rocket-money/ | article section - dated callout box plus 3-scenario table | text + comparison table | text + comparison table | winnable (AI Overview present) | DataForSEO SERP for 'rocket money alternatives' read 2026-12-11 (see serp.json); settlement coverage by NC DOJ, HousingWire, TechCrunch (403 to our fetch, not relied on) | Is Rocket Money still worth using after the FTC settlement, and what do the alternatives cost? [verb-only - no PAA read on this phrase; ac: is rocket money legit 9 completions] | Rocket Money agreed on Dec 10, 2026 to pay $27.5M ($25M consumer refunds) to resolve FTC and five-state allegations of inflated savings claims and hard-to-cancel subscriptions; no court finding of violation, court approval pending; verdict: still fits readers who want cancellation help if they accept the terms, and a $15/mo Premium+ costs $180/yr vs $75-$109/yr for budgeting-only alternatives. Shape: verdict with break-even. | section 1: dated settlement box right after the intro | A2 |
| Inbound link: /compare/aca-vs-medicaid/ mentions Dec 15 but has no pointer to the ID-proofing explanation. | Add one contextual inbound link in the existing Marketplace-vs-Medicaid enrollment timing passage (no other edits) | add internal links | /compare/aca-vs-medicaid/ | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | A3 |
| Inbound link: ACA subsidy calculator 'what to do if premium jumped' section is the natural bridge to enrollment mechanics. | Add one contextual inbound link in the existing section that mentions Dec 15 (no other edits) | add internal links | /budget/aca-subsidy-calculator/ | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | A4 |

## Original request and acceptance

Give readers facing the Dec 15 ACA deadline a verified, dated explanation of when coverage starts and how the new ID checks work and what to do when they stall; and make the Rocket Money alternatives page current with the Dec 10 settlement without overstating it.

- **id:** REQ-1
**description:** Cover the ACA Dec 15 deadline and ID-check stalls, checking existing ACA pages first for duplication (bullet 1)
**acceptance:** One new guide at /guides/aca-id-verification-december-15-deadline/ states Dec 15 / Jan 1 / Dec 16-Jan 15 / Feb 1 dates from HealthCare.gov, explains Experian, ID.me/Persona and HealthCare.gov upload fallbacks with sources, scopes the rules to the federal marketplace broker pathway, and links the subsidy calculator and ACA vs Medicaid; existing pages are not duplicated.
**actionIds:** - A1
- A3
- A4
- **id:** REQ-2
**description:** Enrich /alternatives/rocket-money/ with a dated FTC/five-state settlement box (bullet 2)
**acceptance:** A dated box in the first two sections gives the Dec 10, 2026 date, $27.5M amount, $25M refunds, five states plus FTC, allegations framed as allegations, pending court approval, and points the reader to the refund claim path; sourced to NC DOJ and FTC; existing page prose preserved; the unverifiable lawfareclaims refund explainer link is not added.
**actionIds:** - A2

### Presentation — A1

**medium:** structured guide with comparison table
**placement:** Section 1 opening answer, then top-half 3-scenario table (Experian passes / Experian fails then selfie path / self-apply on HealthCare.gov) with walk-away counterexample
**reason:** The reader needs dated steps and a branching path, which a finite 3-scenario table answers; input-driven math is limited to premium-credit sizing already covered by the existing calculator, which is linked.
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** The stall-or-not branching is finite (3 paths), so a static table answers faster than a tool; the existing ACA subsidy calculator is linked for credit sizing.
**animation:** **decision:** not-useful
**reason:** Dated steps read faster as static text; no changing values to animate.

### Presentation — A2

**medium:** text + comparison table
**placement:** Section 1, directly after the intro, ahead of the comparison table
**reason:** Readers evaluating Rocket Money need the settlement facts and the refund path before the price table; a dated box answers that in one scan.
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** Annual-cost scenarios are finite (3 reader jobs) so a static table answers faster than a new tool; the existing monthly budget calculator is linked contextually.
**animation:** **decision:** not-useful
**reason:** Static dated box; no sequence to animate.

## Emerging search patterns (clusters)

- Theme: ACA enrollment friction (deadline + ID proofing): healthcare.gov deadline 480/mo; 'how long does identity verification take on healthcare gov' 20/mo; 'healthcare gov identity verification' est 150-1500 (autocomplete NOT measured); 'does healthcare gov use id me' (autocomplete alphabet sweep); lever create new content -> /guides/aca-id-verification-december-15-deadline/ (A1)
- Theme: Rocket Money settlement and trust: is rocket money legit 4400/mo; rocket money settlement 70/mo; rocket money alternatives 320/mo; lever update existing body text -> /alternatives/rocket-money/ (A2)
- Lens 3 (vs/alternatives/pricing): Rocket Money alternatives already covered by A2's target; ACA is not a vendor-product comparison so no vs rows forced; Lens 2b: no transferable modifier formula in brief.

## Exclusions

- Rocket Money refund explainer on lawfareclaims.org: not linked - no such page found on that site's sitemap (checked 2026-12-11); unverifiable link excluded.
- Separate Rocket Money 'settlement' standalone page: excluded - same reader intent as the existing /alternatives/rocket-money/ page; enrich instead.
- Separate page for ID.me vs Experian: excluded - no measured demand and covered inside A1.
- Bullet claim 'the deadline is Monday': corrected - Dec 15, 2026 is a Tuesday; pages state the date, not a weekday.
- Politico (403) and TechCrunch (403) articles could not be fetched; facts taken from KFF Health News, CMS, HealthCare.gov, HealthSherpa, NC DOJ, FTC post and HousingWire instead.

## New-page briefs

### A1 — /guides/aca-id-verification-december-15-deadline/

**Identity**

**title:** ACA Dec 15 Deadline and ID Verification Steps
**pageType:** guide
**format:** article - how-to/mechanism: the reader wants a method for finishing enrollment
**medium:** structured guide with comparison table
**plannedMetadata:** Title ~50 chars with 'ACA' and 'ID verification'; description names Dec 15 / Jan 1 / Feb 1 and the Experian, ID.me/Persona and HealthCare.gov upload paths

**Reader and answer**

**question:** How do I get covered Jan 1 by the Dec 15 ACA deadline when the new ID verification stalls my application? [PAA 0/6 on-topic: SERP PAA wandered (income/SSN questions); ac 5 completions healthcare.gov identity verification, 'how long does identity verification take on healthcare gov' sv 20]
**answer:** Finish and pay by Dec 15 for Jan 1 coverage (Dec 16-Jan 15 means Feb 1), and if ID proofing stalls: mechanism - complete Experian questions, then Persona/ID.me ID upload plus selfie, or apply yourself on HealthCare.gov with an ID upload; do not wait for the deadline to be extended (requested, not granted as of Dec 9).
**placement:** section 1: opening answer on dates and the stalled-ID path

**Keyword evidence**

Primary: 'healthcare.gov deadline' 480/mo KD81 CPC $3.88 (semrush, us, 2026-12-11); 'aca open enrollment deadline' 50/mo KD50 (semrush). Supporting: 'how long does identity verification take on healthcare gov' 20/mo (semrush expand); 'healthcare gov identity verification' est 150-1500 and 'healthcare gov identity verification problems' est 75-750 (Google Autocomplete band, source: estimate, NOT measured); exact 'aca identity verification' and 'healthcare.gov identity verification' 0 on semrush. Fresh-trend rule applies: unmeasured demand is not a veto; 242 and 218 posts on Dec 9-10 per scout.

**SERP and questions**

DataForSEO live SERP 'healthcare.gov identity verification' 2026-12-11 (verdict winnable, not forum-dominated, AI Overview present): taxnotes.com, finder.healthcare.gov, studocu, tx211tirn.communityos.org, fiercehealthcare.com. PAA returned was off-topic (income, SSN) so FAQ is built from autocomplete questions (how long does it take, does healthcare.gov use ID.me, problems) and the KFF/CMS facts. Limit: no consumer-explainer page from a personal-finance site on page one.

**Why a new page**

Coverage lookup 2026-12-11 (coverage-lookup.txt): no home found. Nearest: /compare/aca-vs-medicaid/ (benefits-comparisons.ts line 188, one bullet: 'Enroll by December 15...') whose reader decides ACA vs Medicaid, and /budget/aca-subsidy-calculator/ (benefits-spokes.ts line 104 area) whose reader sizes a premium credit; neither explains identity proofing or what to do when it stalls. No commits name the topic (git log checked via lookup). Independent duplicate-review decision is required of CHART-REVIEW.

**Planned outline**

- **heading:** Enroll by Dec 15 for Jan 1 Coverage
**purpose:** Opening answer with Dec 15, Jan 1, Dec 16-Jan 15, Feb 1, first-premium rule, Jan 15 end (HealthCare.gov dates page 2026-12-11)
- **heading:** Your 3 Paths When ID Verification Stalls
**purpose:** Top-half 180-240 word 3-scenario table: Experian passes in background; Experian fails then Persona or ID.me ID upload plus selfie; self-apply on HealthCare.gov with ID upload. Includes walk-away counterexample and what would change our answer
- **heading:** Who the New ID Rules Apply To
**purpose:** Federal marketplace (29 states) agent/broker pathway only; state exchanges have their own rules; high-risk definition (first-time, change of state, new agent, premium $30 or less) per KFF Health News Oct 23
- **heading:** What Happens If You Miss Dec 15
**purpose:** Feb 1 start, gap-month cost using the site's calculator worked example ($550 plan, $268.85 credit), extension requests not granted as of Dec 9, Nov 25 SEP for certain lawfully present immigrants through end of January
- **heading:** Check Your Subsidy Before You Pay
**purpose:** Link to /budget/aca-subsidy-calculator/ and /compare/aca-vs-medicaid/
- **heading:** Frequently Asked Questions
**purpose:** 3-5 sentence-case FAQs from autocomplete questions; no Conclusion/Summary heading

**Contribution and evidence**

Basis: calculated/modeled plus reported. Decision gap: readers cannot tell which verification path fits them or what a missed Dec 15 costs. Contribution: in our internal scenario analysis we modeled three verification paths with sourced steps and a one-month-gap cost using the site's own calculator example (benchmark $600, plan $550, credit $268.85, pay $281.15), with a walk-away rule (skip the broker route and self-apply if Experian has failed twice; finish by Dec 15 only if premium can be paid that day). Sources (checked 2026-12-11, saved verbatim): healthcare.gov/quick-guide/dates-and-deadlines; CMS fact sheet Sep 22 2026; KFF Health News Dec 9 and Oct 23 2026; HealthSherpa identity verification FAQ. Politico Dec 5 article could not be fetched (403) and is not relied on. Correction carried: bullet said deadline is Monday; Dec 15, 2026 is a Tuesday. Unknowns: whether CMS extends the deadline; state exchange deadlines vary and are not verified here.

**Tables, tools or visuals**

Table: Path / When it applies / Steps / Source / Time risk before Dec 15 (3 rows). No new tool; reuse /budget/aca-subsidy-calculator/. No SVG.

**Testing and review**

Site _experience.md section G excludes legal, financial and insurance services; no product test occurred and none is claimed. Ordinary presentation, no Tested label, no howWeTested. Review profile HIGH (consequential insurance enrollment/deadline claims; YMYL floor). professionalReviewRequired not asserted; page gives general information, not individual advice. Attribution: 'In our internal scenario analysis' for the model; reported facts name CMS, HealthCare.gov, KFF Health News.

**Planned takeaway**

If you are in a HealthCare.gov state and your application is stalled on ID, switch to the path you can finish and pay for by Dec 15; if you cannot, you can still enroll through Jan 15 with a Feb 1 start, accepting one uncovered month. Applies to federal-marketplace broker-assisted applicants; state-exchange users should check their own deadline. Changes if CMS extends Dec 15 or if your state exchange sets different dates.

**Inbound internal links**

**required:** 2
**placements:** - **source:** /compare/aca-vs-medicaid/
**target:** /guides/aca-id-verification-december-15-deadline/
**section:** Enrollment timing (Marketplace Open Enrollment bullet)
**anchor:** what to do if ID verification stalls before December 15
**purpose:** Reader at the timing passage needs the stalled-ID how-to
**inspection:** **path:** src/data/benefits-comparisons.ts
**sha256:** 733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657
- **source:** /budget/aca-subsidy-calculator/
**target:** /guides/aca-id-verification-december-15-deadline/
**section:** What to Do if Your ACA Premium Jumped
**anchor:** finish enrollment by December 15 when ID checks stall
**purpose:** Reader who has estimated the credit needs to complete enrollment
**inspection:** **path:** src/data/benefits-spokes.ts
**sha256:** 4cdf3e5b1d2520dfc9c17ead8cdcced6f51a2fb80d3211604c880a54c61c1006

**Outbound internal links**

**placements:** - **source:** /guides/aca-id-verification-december-15-deadline/
**target:** /budget/aca-subsidy-calculator/
**section:** Check Your Subsidy Before You Pay
**anchor:** ACA subsidy calculator
**purpose:** Size the credit before paying the first premium
**inspection:** **path:** src/data/benefits-spokes.ts
**sha256:** 4cdf3e5b1d2520dfc9c17ead8cdcced6f51a2fb80d3211604c880a54c61c1006
- **source:** /guides/aca-id-verification-december-15-deadline/
**target:** /compare/aca-vs-medicaid/
**section:** Check Your Subsidy Before You Pay
**anchor:** ACA vs Medicaid
**purpose:** Low-income readers may qualify for Medicaid year-round
**inspection:** **path:** src/data/benefits-comparisons.ts
**sha256:** 733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657
- **source:** /guides/aca-id-verification-december-15-deadline/
**target:** /guides/medicaid-work-requirements-2027-hold-harmless/
**section:** What Happens If You Miss Dec 15
**anchor:** Medicaid work requirements
**purpose:** Related coverage-loss path
**inspection:** **path:** src/data/guides.ts
**sha256:** db16430201974fc5f9537d1c457dce547c874196450a61e90ded6a0b4586db1b

**Technical and measurement scope**

Add entry to GUIDES in src/data/guides.ts (route /guides/<slug>/ via src/pages/guides/[slug].astro); sitemap lastmod today; Article schema via existing template; register Publisher's Take in src/data/reviewer-notes.ts under /guides/aca-id-verification-december-15-deadline/ and bare alias; matched calculator /budget/aca-subsidy-calculator/. Measurement: growth.json new route not-yet-published, GSC baseline unavailable (new route), query family 'healthcare.gov identity verification / deadline'; no uplift claimed.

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-11-xtrends-run/readiness.md) |

Approve this plan to start the listed content work?
