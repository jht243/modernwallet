---
mindmap_pass_date: 2026-12-10
source: "reports/mindmap-pass/2026-12-10-xtrends-run/brief.txt"
interpreted_brief: "Unattended X-trends run for ModernWallet (www.themodernwallet.com). Two in-place ENRICH rows: (1) refresh /guides/fed-rate-hike-savings-investments/ for the Dec 9 2026 FOMC hike to 4-4.25% (12-0, SEP median 4.6% end-2027) and Nov CPI (-0.1% m/m, 3.7% y/y, core 2.9%), replacing its pre-decision content; (2) add an attributed, dated incident section to /alternatives/mercury/ for the Choice Financial Group payment delays since Dec 8, sourced to Mercury's status page. No new pages."
status: pending-chart-review
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lookup: /guides/fed-rate-hike-savings-investments/ - reader wants the effect of the Fed hike on borrowing and saving costs (same reader goal; exact existing home). Guide updated Dec 6 is pre-decision: still says Fed 'expects', 'no December 9 statement posted', CPI 'Thursday'. Demand: 'fed rate hike' 9,900/mo KD 57 (semrush 2026-12-10); X posts on Fed + mortgage/card rates spiked Dec 9-10 (scout, unverified). Commits naming topic: none since Dec 6 update. | Update existing body text in /guides/fed-rate-hike-savings-investments/: restate the Dec 8-9 section as the actual decision (12-0 to 4-4.25%, SEP median 4.6% end-2027), add Nov CPI (BLS) context, refresh the modeled table/walk-away to the new range, relabel H.15 values as pre-hike, update FAQ on future hikes, bump updated/dateModified, re-register Publisher's Take. | update existing body text | /guides/fed-rate-hike-savings-investments/ | article section + modeled scenario table | text | text + comparison table | contested (news-driven; Bankrate/NerdWallet/CNBC-type results expected; SERP not read - fresh-trend rule) | No live SERP read this run; demand from semrush volume and scout spike only; existing page already ranks as the ModernWallet answer. | What does the Dec 9 Fed hike mean for my card APR, HELOC, adjustable mortgage and savings rate? [verb-only - no PAA read; scout spike evidence; semrush 'fed rate hike' 9,900/mo] | A 25 bp hike to 4-4.25% raises variable-rate costs (cards, HELOCs, ARMs after reset) about $0.25 per $100 per year (e.g. $50/yr on $20,000 HELOC, $15/yr on a $6,000 card) and savings yields only as far as your bank passes it through; the Fed's median points to about 50 bp more by end-2027, so paying down variable debt beats guessing. Shape: verdict with break-even. | section 1: 'What the December 9 Fed Hike Changes for Savings, Cards, HELOCs and Mortgages' | A1 |
| lookup: /alternatives/mercury/ - reader wants alternatives/fee comparison (different goal from a live outage question); page updated Nov 18 has no reliability section (verified by reading alternatives.json). Mercury status page (Dec 10 08:57 AM) shows an active partial outage for Choice Financial Group accounts since Dec 8; TNW Dec 9 corroborates. Demand: 'mercury bank outage' 30/mo KD 0 (semrush), 'mercury wire delay' ~20 est autocomplete NOT measured; fresh-trend rule, low volume does not veto. Commits naming topic: none. | Update existing body text in /alternatives/mercury/: add a dated 'Payment Delays at Choice Financial Group Accounts' section (as of Dec 10, 8:57 AM ET, per Mercury status) with what Mercury says is affected, its do-not-resubmit / use-ACH guidance, a modeled 3-scenario table for choosing a payment rail, walk-away line, a link to the live status page, a FAQ, and a registered Publisher's Take; keep existing fee/plan facts untouched; bump updated/dateModified. | update existing body text | /alternatives/mercury/ | article section + modeled scenario table | text | text + comparison table | winnable (status page and news own page one; no comparison-site reliability answer expected; SERP not read) | No live SERP read; Mercury status page and TNW are the primary/secondary sources found; reader intent evidence is the scout's complaint spike (unverified, not published). | Are Mercury wires and checks delayed right now, and what should I do for urgent payments? [verb-only - no PAA read; scout spike evidence; semrush 'mercury bank outage' 30/mo] | Per Mercury's status page as of 8:57 AM ET Dec 10, wires and checks are delayed only for accounts held at Choice Financial Group; ACH is unaffected, so use ACH for new urgent outgoing payments, do not resend a delayed wire or check, and ask Support to push an urgent wire. Shape: list with a decision table (which rail, when to wait). | section 1: 'Mercury Payment Delays for Choice Financial Group Accounts (Updated December 10)' | A2 |

## Original request and acceptance

Make two existing pages accurate and useful for readers searching today's Fed decision and the Mercury payment delays, with primary-source verification, modeled scenarios labelled as modeled, walk-away counterexamples, matching calculator links where one exists, and Publisher's Take registration.

- **id:** REQ-1
**description:** ENRICH /guides/fed-rate-hike-savings-investments/ with what the Dec 9 hike and Nov CPI mean now for card APRs, HELOCs, mortgages (ARMs) and savings; verify exact numbers; flag and fix stale pre-decision content.
**acceptance:** Rendered guide states the Dec 9 decision (12-0, 4 to 4-1/4%) and SEP median 4.6% end-2027 with Fed links, Nov CPI per BLS, a modeled scenario table at the new rate, walk-away line, calculator links, new Publisher's Take, and no remaining 'expects/will decide' pre-decision wording.
**actionIds:** - A1
- **id:** REQ-2
**description:** ENRICH /alternatives/mercury/ with a dated reliability/outage section on the Choice Financial Group delays, attributed to Mercury's status page, with no invented outcomes.
**acceptance:** Rendered page has an as-of-dated incident section citing status.mercury.com and TNW, listing which rails are affected per Mercury, Mercury's guidance (no duplicates, ACH for urgent), a modeled 3-scenario table clearly labelled modeled, walk-away counterexample, and a registered Publisher's Take; no cause claims or resolution claims beyond the status page.
**actionIds:** - A2

### Presentation — A1

**medium:** text + comparison table
**placement:** Existing section 2 slot (replaces pre-decision 'Could Change' section), ahead of mechanism sections
**reason:** Reader needs the dollar effect per balance type; a finite table of 0/+25/+50 bp scenarios already answers it and existing calculators let readers enter their own balances
**readerInputs:** - Variable-rate balance
- Basis-point move (25 vs 50)
- Bank pass-through
**interaction:** **decision:** not-useful
**reason:** The finite 0/+25/+50 bp table answers the decision; readers with their own balances use the already-linked HELOC, credit card interest and high-yield savings calculators, so no new widget is built
**animation:** **decision:** not-useful
**reason:** Static table answers faster; no sequence or changing values to animate

### Presentation — A2

**medium:** text + comparison table
**placement:** New section directly after the intro, before the fee comparison table
**reason:** Reader in an incident needs status and the safest rail first; a finite three-case table (wire, ACH, check) answers it without inputs, and an interactive tool has no defensible math because restoration time is unknown
**readerInputs:** 
**interaction:** **decision:** not-useful
**reason:** No sourced formula exists for outage duration; a static table of rails and Mercury's stated guidance answers the decision
**animation:** **decision:** not-useful
**reason:** Static table answers faster; no sequence or changing values to animate

## Emerging search patterns (clusters)

- No emerging clusters detected this run. Fed-rate cluster (card APR/HELOC/mortgage/savings after hike) handled by enriching the existing guide; Mercury outage handled by enriching the existing alternatives page.

## Exclusions

- Scout X-post metrics (1,335 Fed posts/day; complaints 9->82/day; CEO replies) excluded as unverified; not published.
- Dot-plot headcounts (9 officials two more hikes, 8 three) excluded: not verifiable from accessible FOMC text; only the verified median 4.6% is used.
- Axios Fed/Warsh article excluded as source: HTTP 403, unreadable.
- No new pages: no separate /news/mercury-outage page (would duplicate intent of the enriched alternatives page and age within days); no new Fed 'what the dot plot means' page (existing section covers it).
- No TESTED label or testing claims on either page (financial services excluded in _experience.md section G; no executed tests).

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
| Preparation check | ✅ Passed | [Full readiness report](reports/mindmap-pass/2026-12-10-xtrends-run/readiness.md) |

Approve this plan to start the listed content work?
