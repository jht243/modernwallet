# Readiness: x-trends 2026-12-16 (themodernwallet.com), job xtrends-2026-12-16

Preparation: BUILD complete, awaiting independent CHART-REVIEW. Unattended x-trends-mindmap-auto: Phase 0 treated as approved by routine authorization (no new human gate).

## Duplicate check
passed - 2 rows checked, 2 matched an existing page (both are ENRICH of the exact existing slug; coverage-lookup.txt). No new-page rows.
- /guides/aca-id-verification-december-15-deadline/ (exists, src/data/guides.ts line 48, updated 2026-12-14, states HealthCare.gov deadline Dec 15, 1 day left). Contradicted by CMS bulletin 12/15/2026 8:20 PM EST. Reader intent same -> enrich/correct, no new page.
- /guides/buy-now-pay-later-risks/ (exists, src/data/guides.ts line 24094, updated 2026-09-25, no Klarna/FTC content). Reader intent (BNPL risks, protections) matches; settlement is the new protection fact -> enrich.
Scout dropped in MAIN: thinkorswim outage (not used).

## Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| /guides/aca-id-verification-december-15-deadline/ | pass, exact slug enrich | Excluded: health insurance/legal-regulatory topic, no tested label (_experience.md G excludes financial/professional services; ordinary presentation) | modeled (dates arithmetic + on-page calculator example), never "tested" | Current enrollees: do nothing is valid but check plan/subsidy; new/changing: finish by Dec 22 (5 a.m. ET Dec 23); else Feb 1 start with 31 uncovered days; state exchange readers use own dates; changes if CMS/exchange notice | research/sources/cms-extension-bulletin.txt, nbc-reuters-aca-extension.txt, evidence/.../model-output.json |
| /guides/buy-now-pay-later-risks/ | pass, exact slug enrich | Excluded (financial service, no testing license), ordinary presentation | modeled hypothetical amounts, reported FTC facts; no testing of Klarna | Do not assume Klarna buyer protection covers services/events/flights/lodging or One-Time Card purchases; use a credit card for those where chargeback rights apply; changes if the court order terms/Klarna policy change | research/sources/ftc-klarna-press-release.txt, paymentsdive-klarna.txt, ftc-credit-card-dispute.txt, evidence/.../model-output.json |

## Source and claim decisions (honesty log)
- Idaho "extended to Dec 18" from the scout: NOT verifiable (WebSearch found nothing for 2026, research/sources/idaho-check.txt). Excluded from page; do not state.
- Scout says WSJ/HHS on Feb 1 end-of-January: CMS bulletin itself confirms Jan 31, 2027 5:00 a.m. ET Feb 1. The page's old Jan 15 statements must be corrected or attributed as superseded for HealthCare.gov states; whether state exchanges moved Jan 15 is unknown (say so).
- Klarna 10-year compliance reporting: reported by Payments Dive, not in the retrieved FTC summary. Attribute to Payments Dive; do not attribute to FTC unless WRITE confirms in the full FTC release. FTC release does not state refund amount or distribution method: say so, never invent a claims process.
- WebFetch returns summaries, not raw verbatim page text; source files say so. WRITE/AUDIT should re-fetch the FTC and CMS pages if quoting.
- Georgia/Pennsylvania Dec 22 and Illinois/Nevada Dec 31 are carried from the existing page's 12-11/12-14 sources and were not re-verified today; table must keep "as of Dec 14" attribution for those rows or re-check them in WRITE (links: oci.georgia.gov, pennie.com, getcovered.illinois.gov, nevadahealthlink.com). Nevada remains unconfirmed.

## Keyword/SERP evidence
SEMRUSH key absent, DataForSEO unavailable (SERP unread; research/serp.json). Autocomplete-only bands (source: estimate, NOT measured): klarna buyer protection 500-5000, klarna ftc settlement 150-1500, klarna refund 50-500, aca enrollment deadline extended 0-50 (no autocomplete signal yet). Fresh-trend rule: low measured volume does not veto. Question evidence: [verb-only plus autocomplete question sweep: ac "how does klarna buyer protection work", "what is the aca deadline for 2026", "when is the aca deadline"].

## 5-signal plan (non-exempt pages; existing-page backfill)
- ACA page already has P1 hook, 3-scenario-style table, walk-away, calculator link, Publisher's Take (reviewer-notes.ts line 688/693): refresh all to Dec 22 facts and re-register Take (updated reviewedDate Dec 16, both route aliases).
- BNPL page lacks P1 numeric hook with unit in intro (add $16 million), top-half modeled 3-scenario table + walk-away (new section placed as section 1, "answer_placement"), calculator link (/budget/monthly-budget-calculator/ and /credit-card-payoff/ already on page tools), and Publisher's Take (none registered; generate via mindmap-tracks.py generate-reviewer-note --register --also-bare-alias).

## Model scripts
evidence/<slug>/model.py + model-output.json (executed 2026-12-16). Prose only by content_gen.py (writer chain claude-opus-5-5 -> gemini-3.8-flash -> gpt-6-sol from .claude/content-gen.env; prior runs fell back to gemini-3.8-flash).

## Application map
Preflight bundle delivered 35/35 parts and passed `check` (reports/mindmap-pass/2026-12-16-xtrends-run/preflight-build). _decision-evidence: modeled/reported labels only; _testing-labels: no tested label (no section-G license for financial services, no run records); _vendor-research: not a vendor-addition task, own-page coverage checked first; _keyword-demand-ladder: estimate rung labeled; chart obligations: 5-signal backfill, date bumps (updated + dateModified), no slug/H1 change on the BNPL page, sitemap lastmod for both, IndexNow on live 200.
Decision for ACA metadata: title/H1/description say "Dec 15" and are now false. Treated as a factual correction inside the body row (not a metadata experiment); slug stays. Reviewer to confirm.
