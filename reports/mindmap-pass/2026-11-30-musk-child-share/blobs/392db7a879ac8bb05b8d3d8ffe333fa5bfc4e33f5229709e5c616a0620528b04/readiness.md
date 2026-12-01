# Readiness evidence: Musk SpaceX child-share brief (BUILD) - Round 2 fast-scope (F1-F7) plus post-Phase-0 full expansion (mindmap-build-2, 2026-12-01)

Job: mindmap-2026-11-30-musk-child-share · Run: 38db5afa2d974da88c55138ccced3a3b · Mode: full (post-Phase-0 expansion 2026-12-01; was fast-scope before the human approval) · Risk: HIGH (consequential investment/tax claims, no personalized advice).

## 1. Instruction reading and application map
Preflight bundle `preflight-build` (31 parts, all delivered and read in full; `workflow-preflight.py check` -> `delivery-complete-sources-current`, exit 0). Actor mindmap-build-1, context musk-child-share-build, epoch 1. Independent chart review is a separate role and not performed here.

| Rule | Decision / artifact |
|---|---|
| _decision-evidence.md (basis labels, visible attribution, takeaway) | A1 and A7 evidence basis = `reported` (news + SpaceX release summary) plus `calculated` (per-child value and dilution arithmetic at the $127.44 Nov 25 close) plus our reading of primary regulation text (T.D. 10056). Nothing is labelled tested. Takeaway planned in each brief. |
| _testing-labels.md / _experience.md section G | Section G never covers financial or government services, and Trump Accounts / SpaceX stock gifts are financial. TESTED format excluded; ordinary presentation. We have not opened a Trump Account or received any share, so no first-person test claim is planned. |
| _keyword-demand-ladder.md | `KEYWORD_PROVIDERS=semrush,dataforseo`. SEMRUSH answered volume/KD/expand (DataForSEO live SERP only). Ahrefs not used. Phrases with no SEMRUSH row carry autocomplete bands labelled `estimate, NOT measured`. Raw: research/keyword-volumes.json, keyword-volumes-2.json, expand-*.json. |
| Expand coverage | `expand --limit 20` on 3 seeds (spacex trump account, spacex stock, elon musk spacex shares kids). Off-topic matches rejected (launches, Starship, Shotwell salary, Flowers Fargo, IPO date, ticker queries). Stopped: further widening adds only live-quote/SpaceX-corporate intent outside the brief. |
| SERP/PAA (Step 4.5) | 7 heads read (research/serp.json, serp2.json, ~$0.015). |
| Reader question (Step 4.6) | Decided per row below with PAA/autocomplete evidence tags. |
| Duplicate suppression | coverage_lookup.py -> research/coverage-lookup.txt; git history checks below. |
| _content-review-policy | Classified HIGH (investment-adjacent stock gift and tax-adjacent account rules). 2 audits max unless reviewer quotes a genuine medical/legal claim (none expected); finance alone never earns a 3rd. Record in manifest-level note. |
| AIO-defended lock | reports/ai-answer-citation-pass/defended-pages.json exists; no target route listed (grep elon-musk -> 0, the A2-A6 routes were also checked and none is listed). |
| Metadata cooldown (phase-2 Gate 1) | /guides/elon-musk-spacex-share-for-kids was rewritten 2026-11-26 (ea4950ac), 4 days ago (<7 days hard defer). No metadata row proposed; see exclusions. |
| _vendor-research.md | Not a vendor-addition task. |

## 2. What is actually announced (company verification)
The user's guess is right: SpaceX (Class A, Nasdaq: SPCX). Source files in research/sources/.

| Claim | Status | Basis |
|---|---|---|
| Oct 19, 2026: Musk posted on X he would give one of his SpaceX shares to every kid in America "next year", "the first of many" | CONFIRMED (quoted consistently by CNBC, Al Jazeera/Reuters, 24/7 WSJ) | cnbc-2026-10-19, aljazeera, yahoo-247 |
| Nov 25, 2026 SpaceX release: one newly issued Class A share to "every currently active Trump Account"; Musk personally matches the number; no timeline; subject to "third-party and government approvals"; "active" undefined; no yearly gift | CONFIRMED from the verbatim release text saved by the independent reviewer (chart-review-evidence/spacex-release-verbatim-2026-11-25.txt, sha b554291a...c6). The release says 'currently active Trump Account', Musk 'will personally match', Shotwell 'personal gift of over 2 million SpaceX shares' (no Trump Account tie in the release); no definition of active, no timeline, no yearly gift | chart-review-evidence/spacex-release-verbatim-2026-11-25.txt, cnbc-2026-11-25 |
| "Two shares per child" (one company, one Musk) | REPORTED (X posts not read at source): Musk X post Nov 25 ('Every child in America will receive two SpaceX shares...') as quoted by Barchart/CBS; the release itself says currently active accounts, not every child | yahoo-barchart, cbs-news, aljazeera |
| SpaceX share transfers in December | REPORTED: Musk X post; not in the release | cnbc-2026-11-25, fortune |
| Musk's share transfers when lockup expires June 2027 | REPORTED: Musk X post | cnbc, aljazeera, fortune |
| Value about $255/child, about $17.8-18B if all ~70M accounts | CALCULATED by reporters at $127.44 close; moves with price and active-account count | aljazeera, fortune, barchart |
| Only a fraction of ~70M accounts are claimed (about 10M claimed; 164,000 in week one) | SPECULATIVE / unverified: Barchart author estimates, no Treasury source found | yahoo-barchart |
| Musk "another share to all kids every year" (Nov 26 X reply) | REPORTED but UNRECONCILED: single X reply, not in release, mechanism unexplained | yahoo-247, fortune |
| Shotwell gift: 'over 2 million SpaceX shares' per SpaceX's release (no Trump Account tie in the release); CNBC says her July pledge was to Trump Accounts with December delivery. Older site pages say 'one share each to about 2 million children' (The Next Web); copy must use the release wording and attribute the Trump Account tie to CNBC | CONFIRMED (release wording) / REPORTED (CNBC tie, December) | verbatim release, cnbc-2026-11-25 |
| $135 IPO price and $225.64 52-week high | REPORTED by 24/7 Wall St via Yahoo only; attribute to that outlet. $127.44 close is reported by Reuters/Al Jazeera, Fortune and Barchart | yahoo-247, aljazeera |
| Meaning of 'active' | NOT DEFINED by SpaceX. Treasury (trumpaccounts.gov: auto-enrolled children 'do not already have an active Trump Account'; app lets people activate) and CBS ('must claim the account for it to become active') use 'active' for a claimed/activated account, so claiming is the safest reading; Fortune: SpaceX has not said whether unclaimed accounts qualify. Copy must say SpaceX has not confirmed that unclaimed auto-enrolled accounts are excluded, and keep the advice to claim for the seed and contributions. It must NOT say no source links claiming to the share. | trumpaccounts-gov.txt, cbs-news, fortune |
| Stock held in the account cannot be sold until earlier of 5 years after contribution or end of growth period (Dec 31 of year child turns 17); trustee must repurchase if violated | CONFIRMED from regulation text | federal-register-td-10056 (T.D. 10056, FR 2026-09-30, expires 2029-09-30) |
| Stock enters through a qualified general contribution by an "eligible donor" (government, tribal or 501(c)(3) nonprofit), equal amount to a class of at least 5,000 beneficiaries; qualified stock must be publicly traded, domestic, free of pre-existing transfer restrictions | CONFIRMED from regulation text | federal-register-td-10056 |
| Auto accounts hold qualified stock inside a master group trust; trustee sells within a reasonable period after the hold period and reinvests in eligible investments | CONFIRMED from regulation text (our reading; section I.E / II.D) | federal-register-td-10056 |
| SpaceX (for-profit) and Musk (individual) are not "eligible donors" under the text, and Musk's lockup shares may be restricted securities, which fits the release's "approvals" caveat and the June 2027 date | INFERENCE ONLY (ours). Allowed wording: 'the regulation provides a route for eligible donors; SpaceX has not said which route it will use'. Never 'SpaceX cannot' or 'SpaceX will use the 501(c)(3) route'; no source confirms the route. | federal-register-td-10056 |
| Tax treatment to the child of a gifted share | NOT ESTABLISHED. T.D. 10056 section II.E addresses donor-side deductions (170 / 2522) only; no source states the child's tax on the stock. Planned copy says unknown and points to a tax professional. | federal-register-td-10056 |
| Trump Account basics ($5,000/yr cap, $1,000 seed for 2025-2028 births, under-18 with SSN, claim via app) | CONFIRMED | trumpaccounts-gov.txt (verbatim), cnbc |

## 3. Three lenses
- Lens 1 (direct intent) [Round 2: claim answer reworded per F1]: the existing guide `/guides/elon-musk-spacex-share-for-kids` already answers claim/active/sale; it misses two-share framing, December vs June timing, yearly claim status, current $127.44 valuation, regulation reading. -> A1 body update.
- Lens 2 (adjacent): (a) donor landscape "who is putting money in Trump Accounts" (`trump account donations` 260/mo KD26 measured; PAA "Who all is donating to the Trump Account?") has no home -> A7 new page. (b) stale Oct 19 sentences on eight sibling pages -> A2-A6, A8 (Dell), A9 (custodial); all are accurate for Oct 19 but now incomplete, so each keeps the dated fact and adds the Nov 25 facts. (c) `spacex stock price` 450,000/mo KD54: live-quote intent owned by quote boxes (ir.spacex.com, cnbc, yahoo, morningstar), no static home possible -> excluded. (d) `trump account taxes` 260/mo KD50: existing /guides/trump-accounts, /trump-account-rules cover; SERP locked by irs.gov/schwab/fidelity -> excluded. (e) "can I sell / tax on gifted share": estimated 0-25/mo, existing section in A1 page -> folded into A1, not a new URL.
- Lens 2b: no transferable modifier wrapper in the brief; none forced.
- Lens 3 (comparison/alternatives/pricing): primary entity is the gift itself (no price to compare; no "alternatives" intent). The genuinely comparable set is other funders (Treasury, Dell, Shotwell, employers) -> table inside A7. `spacex vs tesla stock` 30/mo (merger talks reported) is off-intent for a child-gift brief -> excluded. No invented matchups.
- Lens 3b model launch: N/A (not an AI model).

## 4. Duplicate / existing-intent decisions
- /guides/elon-musk-spacex-share-for-kids: coverage_lookup match 0.86; prior commits cd903035 (2026-10-19), 3b2cf786 (2026-10-19), ea4950ac (2026-11-26). `git log -S "two SpaceX shares"` and `-S "127.44"` on guides.ts return nothing, so two-share framing, December transfer, yearly claim and the Nov 25 close are not shipped. A1 is body-only (no new URL).
- A7 /guides/trump-account-donations: the Round-1 text wrongly said the earlier lookup reported no home for A7 (that run covered other candidate routes). Corrected: a real lookup for this exact row is saved at research/coverage-lookup-A7.txt (2026-11-30); it lists two partial homes, /guides/dell-trump-account-250 (0.5, Dell only) and /guides/elon-musk-spacex-share-for-kids (0.5, SpaceX only). Also reviewed without lookup hits: when-will-trump-account-be-funded (deposit timing), trump-account-employer-contributions, trump-account-rules. `git log -S "trump-account-donations"` -> no commits. Chart-review Round 1 independent duplicate review: no duplicateCollision. Reader goal differs (compare funders and learn how to contribute). A7 constraints (F4): SpaceX/Musk only as one summary row linking to A1; no duplicate valuation or status table; answers 'how much can I donate' ($5,000 cap) with links to /guides/trump-account-rules and /guides/trump-account-employer-contributions.
- A2-A6, A8, A9: stale-sentence commits 3b2cf786 (2026-10-19); Dell page last touched 8880ddba (2026-11-29) which kept the Oct 19 sentence; none corrected since.
- Same-run overlap: A1 vs A7 differ (A1 answers the SpaceX gift, A7 compares all funders); A7 links to A1 for SpaceX detail.
- Independent duplicate review is the CHART-REVIEW role's job.

## 5. Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| A1 elon-musk-spacex-share-for-kids | body-only, not shipped (ea4950ac checked) | excluded (financial) | reported + calculated + regulation reading; ordinary | yes, in manifest | sources/*.txt |
| A2-A6, A8, A9 sibling corrections | stale since 3b2cf786 | excluded | reported; one-sentence factual corrections | n/a (corrections point to A1) | sources/*.txt |
| A7 trump-account-donations | no home; no commits | excluded | reported + calculated table; ordinary | yes, in scope brief | sources/*.txt, keyword files |

## 6. Known limitations (honest)
1. CLOSED in Round 2: the SpaceX IR release verbatim text is now on disk (saved by the independent reviewer). Musk's X posts (two shares, December, June 2027, yearly share) were not read at the X source and stay labelled reported.
2. News article full texts not stored verbatim (publisher copyright via fetch tool); files are labelled tool summaries.
3. Claim-rate numbers (10M claimed, 164,000) are one author's estimates; planned copy must not state them as fact.
4. Which route SpaceX will use under T.D. 10056 is unknown; copy must say so.
5. Child's tax treatment of the stock: unestablished. No personalized advice; page directs to tax professional.
6. Price figures date-stamped to Nov 25 close; they will drift.
7. Musk's track record of unfulfilled pledges is reported by CNBC (Oct 19); page may mention it only as attributed reporting, never as prediction.

## 8. Post-Phase-0 full expansion (mindmap-build-2, 2026-12-01)
Phase 0 approved by the user on 2026-12-01 ("Approve plan"); route scope locked to A1-A9 as charted. No row added, dropped or re-scoped; exclusions, HIGH risk (max 2 audits), publicationScope unchanged. `preparationMode` changed from `fast-scope` to `full`; the single scopeBrief for A7 became the 13-field `newPageBriefs` entry (identity, readerAndAnswer, keywordEvidence, serpAndQuestions, whyNewPage, outline, contributionAndEvidence, tablesToolsVisuals, testingAndReview, takeaway, inboundLinks, outboundLinks, technicalAndMeasurement, evidenceFiles). Wording of the reviewed answer, outline and takeaway is copied unchanged from the R2-PASSED scope brief.

Preflight: bundle `preflight-build-full` (actor mindmap-build-2, context musk-child-share-build-full, epoch 2). `workflow-preflight.py prepare` selected warm reuse of the 31-part `preflight-build` reading (0 parts newly delivered; `check` -> `delivery-complete-sources-current`). I read the compiled runbook and the full-expansion rules directly from `preflight-build/part-009, part-010, part-030, part-031` and the role file; the remaining parts are unchanged rule text from the earlier reading.

### Link inspections (read-only; saved under research/link-inspections/, each records line range, git HEAD, guides.ts sha256, headings, existing internal links and the planned insertion section)
| Route | Exists in repo (src/data/guides.ts) | Role for A7 | Already links to A7 |
|---|---|---|---|
| /guides/elon-musk-spacex-share-for-kids | yes (line 4379) | outbound target (A1) + inbound source | no |
| /guides/dell-trump-account-250 | yes (8159) | outbound target + inbound source | no |
| /guides/when-will-trump-account-be-funded | yes (8357) | outbound target + inbound source | no |
| /guides/trump-account-employer-contributions | yes (8446) | outbound target + inbound source | no |
| /guides/trump-accounts | yes (12055) | inbound source | no |
| /guides/trump-account-rules | yes (12300) | outbound target | no |
| /guides/how-to-claim-a-trump-account | yes (7965) | outbound target | no |
| /guides/trump-account-scams | yes (18349) | outbound target | no |
| /guides/form-4547 | yes | outbound target | no |
| /guides/trump-account-eligibility | yes | outbound target | no |
| /guides/trump-account-donations | NO (new route, A7) | the new page | n/a |
Inbound plan: 5 placements (Dell, when-funded, employer, A1, trump-accounts hub), site requirement recorded as 3. Outbound plan: 9 placements. Scope note for WRITE: inbound edits on when-funded, employer and trump-accounts touch routes that are not A-rows; they are link-only edits (preserve updated dates) planned under Phase 6, and check-write-scope must allow them or the chart reviewer drops them to the Dell and A1 placements only (required stays met with Dell, A1 and any one more).

### cases-batch
`mindmap-gates.py cases-batch --publisher themodernwallet.com --out-dir reports/mindmap-pass/2026-11-30-musk-child-share/evidence` retrieved case candidates for A1-A9 (retrieved-not-approved). Financial / government-program topic: no client case is used (see A7 testingAndReview); the retrieval is recorded, nothing is approved from it.

### Guardrails folded into `reviewerGuardrails`
CHART-REVIEW R2 advisory G1 is binding: the $5,000 per child per year limit is ONE combined cap for individuals plus employers; the employer share (up to $2,500) sits inside it; A7 must link the employer guide (verified against the site's own guides: /guides/trump-account-rules and /guides/trump-account-employer-contributions both state it this way). R1 findings F1-F7 (all resolved by R2) are carried unchanged as writer/auditor constraints, plus the never-claim list.
