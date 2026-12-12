---
mindmap_pass_date: 2026-12-12
source: "reports/mindmap-pass/runs/2026-12-12-xtrends/brief-intake.txt"
interpreted_brief: "The X trend scout flags that the Dec 11 CMS deadline for electing the Medicaid hold-harmless period has passed, and readers want to know which states took the grace period and which did not. The brief is an enrichment of the existing Nov 25 guide with the post-deadline state picture (KFF count, Oklahoma as a non-elector, Georgia/New York and caregiver exemptions only where primary-verified) using a modeled 3-scenario table and walk-away counterexample. Input modality: news-scout text bullet with source links."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lookup: /guides/medicaid-work-requirements-2027-hold-harmless/ (reader goal: understand the Jan 1 rule and the hold-harmless mechanics; names only Oregon as verified, predates Dec 11 state decisions). KFF Dec 11 count 31 incl. D.C. elected vs 12 did not; autocomplete 'which states have implemented medicaid work requirements', 'which states will have medicaid work requirements', 'how many states have medicaid work requirements'. Volume estimate only (autocomplete, NOT measured): 'medicaid work requirements by state' est. 250-2500/mo, 'medicaid work requirements' est. 500-5000/mo; no provider key available. Commits naming the topic: none beyond the 2026-11-25 creation (coverage_lookup 'Commits naming the topic: none'). | Enrich the existing guide in place: new opening state-outcomes section answering the question first with a top-half 3-scenario table and walk-away counterexample, update intro/Oregon-only text/takeaway/FAQ, link ACA subsidy calculator, bump updated date, register Publisher's Take under both route aliases. Additive/targeted; keep title, h1, slug. | update existing body text | /guides/medicaid-work-requirements-2027-hold-harmless/ | article - existing guide enrichment (state-status section + comparison table) | text + comparison table | text + comparison table | unread | DataForSEO SERP unavailable this run (scripts/lib/serp.py: 'DataForSEO unavailable'); judged on autocomplete and coverage lookup only | Do I lose Medicaid on January 1? Which states took the grace period and which didn't? [verb-only/which-list pattern; ac 4/35 which/what-states completions; PAA unavailable - DataForSEO down] | Not if your state elected CMS's hold-harmless option (31 states including D.C. as of Dec 11, per KFF): no denials or disenrollments solely for missing the 80-hour rule through June 30, 2027. In the 12 states that did not, including Oklahoma (about 126,000 members subject per the state agency), the rule applies from Jan 1, so check your state first. (list-then-condition) | Section 1 (opening answer), above existing Oregon/mechanics material | A1 |

## Original request and acceptance

Update the existing Medicaid work-requirements guide so a reader can tell, after the Dec 11 deadline, whether their state delayed enforcement and what to do if not, without adding a duplicate page.

- **id:** REQ-1
**description:** Add post-Dec-11 state outcome: KFF count (31 including D.C. elected through June 30, 2027; 12 did not) and what each means for a member
**acceptance:** Opening section 1 states both counts with 'as of December 11' and KFF attribution, and replaces the Oregon-only framing in intro, takeaway and FAQ
**actionIds:** - A1
- **id:** REQ-2
**description:** Cover Oklahoma as a non-electing state (about 126,000 members, 80 hours/month from Jan 1) and Georgia/New York status, plus the family-caregiver exemption-claim step, only to the extent primary-verified
**acceptance:** Oklahoma facts attributed to Oklahoma Health Care Authority; Georgia/New York stated only if re-verified at a primary or named-outlet source with attribution, else omitted or flagged; caregiver exemption step matches the OHCA/CMS exemption text
**actionIds:** - A1
- **id:** REQ-3
**description:** Honor 5-signal internal proof guardrail and HIGH medical/benefits risk floor
**acceptance:** P1 number+unit hook, top-half 180-240w 3-scenario table with walk-away counterexample, link to /budget/aca-subsidy-calculator/, Publisher's Take registered under both route aliases, modeled (not tested) labeling, no individualized advice
**actionIds:** - A1

### Presentation — A1

**medium:** text + comparison table
**placement:** Existing guide, new section 1 immediately after the opening answer (top half, under 40% offset)
**reason:** Finite set of three member situations (state elected hold-harmless, state did not and member meets 80 hours or $580, exemption such as caregiver); a table answers it without inputs. It matches the site's modeled 3-scenario proof requirement.
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** The answer turns on one fact the reader looks up (state status) and three finite situations; a table covers it. The existing ACA subsidy calculator is linked for the follow-on coverage cost question.
**animation:** **decision:** not-useful
**reason:** Static scannable table answers faster; no changing values to show

## Emerging search patterns (clusters)

- No emerging clusters detected this run. Single ENRICH bullet; related autocomplete family 'which states have/will have medicaid work requirements' is served by the same enriched page (no new page).

## Exclusions

- SpiceJet India airline-refund bullet: dropped in MAIN as off-niche (not a US personal-finance topic); retained in the original intake record brief-intake.txt.
- No new page for 'medicaid work requirements by state': exact reader intent is served by the enriched /guides/medicaid-work-requirements-2027-hold-harmless/ (coverage lookup: exact slug match); a second page would cannibalize it.
- No TESTED label: medical/benefits eligibility is excluded under _experience.md section G; evidence basis is modeled/reported only.
- Georgia/New York protection and family-caregiver claims from the scout bullet are unverified at primary level (Stateline/AP unreachable here): WRITE must verify or attribute/omit them; no unverified state is listed as elected.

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/runs/2026-12-12-xtrends/readiness.md) |

Approve this plan to start the listed content work?
