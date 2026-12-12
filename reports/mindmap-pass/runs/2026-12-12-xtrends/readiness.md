# Readiness report: 2026-12-12 X-trends BUILD (ModernWallet)

Job: xtrends-2026-12-12-medicaid-states. Mode: full, unattended (/x-trends-mindmap-auto, Phase 0 treated as approved). One candidate, one action (A1, `update existing body text`).

## Preflight
- workflow-preflight prepare/check: `delivery-complete-sources-current`, 34 parts, run-id d8a7ae3223994b9f930f06c60e2a9f78, context build-xtrends-20261212 epoch 1.
- Application map: eval of 5-signal guardrail -> A1 solution/presentation; HIGH risk floor (consequential Medicaid eligibility claims); `_decision-evidence.md` modeled basis (not tested; `_testing-labels.md` -> no TESTED label, site section G excludes medical/benefits services); `_experience.md` section A (7 small medical practices, operational framing only); no-medical-advice guardrail.

## Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| /guides/medicaid-work-requirements-2027-hold-harmless/ | passed - 1 row checked, 1 matched an existing page (EXACT SLUG); lever is body enrichment, not a new page | Excluded: Medicaid/benefits eligibility (health/legal service); ordinary presentation, no TESTED label | basis modeled (3 member-situation scenarios from CMS/KFF/OHCA figures) + reported; no hands-on test claimed | Conditional by state status; flips if state decision or CMS approval changes | coverage-lookup.txt; sources/*.txt |

## Duplicate / coverage
`research/coverage-lookup.txt`: only match is the target page itself (guides.ts, updated 2026-11-25). Its reader goal (explain rule + hold-harmless mechanics) predates state decisions; it names only Oregon as verified. New reader intent = state-by-state outcome after Dec 11, so enrichment (not a new page) is the home. No other page covers it; no redirects; no commits name the topic.

## Source status (honest limits)
- CMS press release (Nov 13, 2026), KFF Quick Insight (Dec 11 count): fetched; WebFetch returns summaries, not verbatim text (saved as summaries with that caveat).
- AP article: blocked by fetch tool. Stateline/The Hill: HTTP 403. Oklahoma 126,000 and OHCA facts: via search snippets of oklahoma.gov/ohca pages only.
- UNVERIFIED at primary level: Georgia protected through June 2027 (a Dec 3 tracker found no announcement; Stateline Dec 11 says opted in), New York six months (Hochul office via Stateline), family-caregiver exemption claim, X post. WRITE must re-fetch the state primary sources or attribute these as reported by a named outlet, or omit.
- Conflicts: intake says "31 states plus D.C."; KFF headline says 31 including D.C. (map caption says 30 incl. D.C.). Use KFF's wording, and write "31 states including D.C." with the caption discrepancy handled by attribution/"as of Dec 11". "12 did not" = KFF. Alaska undecided and 7 states not required are separate.
- Oklahoma: existing guide says non-adopting states apply Jan 1; OHCA says proposed rule effective Jan 1 2027 contingent on CMS approval; documentation requirements begin Jan 1 2028 per OHCA. Do not state "126,000 will lose coverage"; it is members subject to the rule.
- Existing page contradictions to fix: introText/Oregon-only framing ("the one state this page verified") and FAQ final answer; Takeaway.

## Other
Dropped in MAIN (off-niche, SpiceJet India refund) retained in brief-intake.txt. Reviewer note: only `/guides/medicaid-work-requirements-2027-hold-harmless/` is registered in src/data/reviewer-notes.ts; the bare alias `/medicaid-work-requirements-2027-hold-harmless/` is NOT registered, WRITE must register a fresh note under both via mindmap-tracks.py register-reviewer-note.
