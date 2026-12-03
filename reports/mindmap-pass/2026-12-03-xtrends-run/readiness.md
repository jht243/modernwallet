# Readiness report: 2026-12-03 X trends (job xtrends-2026-12-03)

Author: mindmap-build. Preparation mode: full (unattended X-trends caller, Phase 0 treated as approved). Independent chart review still required (CHART-REVIEW).

## Duplicate check
passed -- 3 rows checked (2 new-page rows, 1 enrichment), 0 matched an existing page with the same reader intent (coverage_lookup.py 2026-12-03, research/coverage-lookup.txt). Enrichment target /guides/what-is-an-index-fund/ is the existing home (exact slug, no Buffett content). Partial neighbors, different reader goals: /guides/buy-now-pay-later-risks/ (general BNPL), /compare/60-40-vs-90-10-portfolio/ (allocation comparison), /roundup/best-index-funds/. Independent duplicate review is the CHART-REVIEW stage.

## Per-page preparation checks
| Page | Duplicate check | Testing eligibility | Evidence and label decision | Takeaway brief | Evidence |
|---|---|---|---|---|---|
| A1 /guides/what-is-an-index-fund/ (enrich) | exact-slug home, no Buffett section; neighbors linked not duplicated | Not eligible: financial topic outside _experience.md section G; ordinary format | modeled (our own stylized sequence model) + reported (Berkshire 2013 letter, NPR); no tested label | 90/10 fits long horizons and tolerance for early drawdown; flips with near-term withdrawals; zero-withdrawal counterexample shows order does not matter | evidence/what-is-an-index-fund/sequence_model.py, sequence_output.json; sources/berkshire-2013-letter.txt, npr-buffett.txt |
| A2 /guides/what-happens-when-your-bank-fails/ (new) | no existing page | Not eligible (financial) | reported (FDIC, NPR) + calculated worked cases | Insured to $250,000 per depositor per bank per category; only the excess is exposed | evidence/what-happens-when-your-bank-fails/coverage_examples.py; sources/fdic-*.txt, npr-ufb.txt |
| A3 /guides/rent-now-pay-later/ (new) | only general BNPL page, different intent | Not eligible (financial) | reported (NCLC, NCUA rule, Fed G.19) + calculated annualized cost | Roughly 50-140% annualized; ask landlord / PAL / card first; flips only when late fee exceeds split fee | evidence/rent-now-pay-later/rent_split_cost.py; sources/nclc-*.txt, ecfr-12cfr701-21.txt, fed-g19.txt |

## Keyword and SERP evidence
SEMRUSH first (KEYWORD_PROVIDERS=semrush,dataforseo), 13 phrases, all measured: fdic insurance limit 12,100 (KD 56); united fidelity bank 6,600 (52); flex rent 33,100 (38); livble 5,400 (33); bank failure 2,400 (60); pay rent in installments 1,600 (21); rent now pay later 590 (46); is my money safe in the bank 140 (23); buffett 90/10 30; buffett 90 10 portfolio 20; what happens if your bank fails 20; warren buffett 90/10 portfolio 10. SEMRUSH Buffett volumes lag the news spike; fresh-trend rule applied (no volume veto). SERP read for 3 heads via DataForSEO ($0.00645): all winnable, AI Overview present on all, none forum-dominated. Autocomplete question sweep saved per head. Discovery bounded to three question heads; no capped expand run, so no coverage-completeness claim is made; adjacent families (Livble alone, FDIC limit alone) are folded into the page FAQs rather than separate pages (avoids thin pages).

## Source verification and conflicts
- Buffett death Dec 1, 2026 at 96: NPR (saved) plus Fortune, Washington Post, Rolling Stone in search; AP page blocked (HTTP 403), not asserted.
- Buffett 90/10 quote: primary, Berkshire 2013 shareholder letter (saved), "Put 10% of the cash in short-term government bonds and 90% in a very low-cost S&P 500 index fund." It applies to cash for his wife's trustee; the letter also says Berkshire shares go to philanthropy over ten years after estate closing (2013 statement; do not present as current plan without a current source).
- United Fidelity: FDIC press release saved (dated Nov 27, 2026, 22 branches, $5.9B assets, $5.4B deposits, $1.83B DIF cost); NPR: seventh failure this year, largest since 2024. FDIC FAQ URL in intake returned 404; not used.
- Flex fees: Flex help page 403 to fetch. NCLC (saved) reports two schedules: current $5.99 + 0.5% + 3% split (+2.5% card), about 60% APR, and an older $14.99 membership + 1% bill payment fee line-of-credit product. Intake's "98% APR" not reproduced, excluded. Livble $30/$35/$40, 104% and 139% APR reproduced by our script.
- Fed G.19 credit card rate: the saved release (Nov 6, 2026) table is flattened; WRITE must re-read the saved text and state the rate only if the latest-quarter all-accounts value (about 21%) is confirmed, else say "above 20%" with the assumption labeled.
- NCUA PAL: from 12 CFR 701.21 text saved; rate ceiling is "1000 basis points above" the Board's general ceiling; do not state 28% unless the Board's current ceiling is checked.

## Application map (rules to artifacts)
- Decision evidence / attribution: A1 basis modeled + reported with "In our internal modeling, we ..." visible attribution beside the table; A3 "In our internal cost analysis, we modeled ..." ; A2 calculated worked cases. Counterexamples recorded (no-withdrawal case; split cheaper than late fee; two-bank / category split).
- Testing labels: no TESTED format, no "we tested", no testing schema (financial excluded; no runs).
- Takeaways in manifest briefs; no personalized advice; disclaimers at bottom only.
- Reviewer voice: fresh Publisher's Take for A2 and A3 via mindmap-tracks.py register-reviewer-note in WRITE.
- Chart obligations: reader question/answer in section 1 (A2, A3) or 2 (A1); no Conclusion/Summary heading; Title Case headings; 3 inbound links each; Phase 7 sitemap + IndexNow after live check.
- AIO-defended pages: reports/ai-answer-citation-pass/defended-pages.json checked: /guides/what-is-an-index-fund/ is not listed in defended-pages.json, so enrichment is allowed.
- Claim-risk: HIGH (consequential financial claims). Round budget shared 1/2 per page.

## Publication scope
Commit, push, live verification, IndexNow: authorized for this unattended run (caller scope). Chart: reports/mindmap-pass/2026-12-03-xtrends.md.
