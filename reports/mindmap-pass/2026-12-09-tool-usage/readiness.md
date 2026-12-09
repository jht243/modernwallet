# Readiness report — 2026-12-09-tool-usage (BUILD, mindmap-build-tu-20261209)

Run ID 2eb2bffc746747459480ec0fa4a12728, context build-tu-20261209 epoch 1. Preflight bundle: preflight-build (36 parts delivered, `workflow-preflight.py check` = delivery-complete-sources-current).
Frozen intake: reports/mindmap-pass/2026-12-09-tool-usage-brief.md == research copy brief.txt, sha256 fa8b478fe5b37ef7ddff5f2521bc41c5f44ddf3b60310533c47a46d11841bf5c. All 6 original rows and all 7 picked tools are accounted for (none cut).

## Intake reconciliation
| Intake | Disposition | Action ID |
|---|---|---|
| Row 1 interest-per-day tool fix | kept, explanation only, softened claim (no primary source says mortgages never compound daily) | A1 |
| Row 2 net-worth tool fix | kept, additive note, no math change | A2 |
| Row 3 elder-care + probate skip link | kept, split into one action per route, template scoped by slug | A3, A4 |
| Row 4 Save Our Homes tool | kept, BUILDABLE (demand + primary data verified; 2027 cap input is user-entered) | A5 |
| Row 5 home office deduction calculator | kept, BUILDABLE | A6 |
| Row 6 internal links, one row per new route | kept | L1, L2 |
| Picked tools stock-capital-gains-tax-calculator, self-employment-tax, florida-amendment-3-calculator | Walked, no friction (no rows); appear in exclusions | n/a |
| Monetization (all 7) | no-fit, books already ship, no tool monetize rows | n/a |

## Duplicate check
coverage_lookup.py saved to research/coverage-lookup.txt (run with --site-url https://www.themodernwallet.com). Result: `passed -- 2 new-page rows checked, 0 matched an existing page`. SOH: no possible home (closest unrelated /compare/fixed-vs-arm-mortgage; /florida-amendment-3-calculator/ = Amendment 3 savings, /guides/property-tax-appeal = contest assessment; different reader goals). Home office: only /guides/home-office-deduction (rules explainer, no calculator) so the calculator is a different reader job (a number), linked both ways. interest-per-day, net-worth, elder-care and probate are exact existing routes being fixed, not new pages.

## Primary sources (verbatim captures in research/sources/, UTC timestamps inside)
- Fla. Stat. 193.155 (2026 Florida Statutes), fl-193-155.txt: annual increase limited to lower of 3% or CPI change for the preceding calendar year (1)(a),(b); assessed capped at just value (2); change of ownership resets to just value Jan 1 of the following year (3); portability (8)(a) new just >= prior just: new assessed = new just minus lesser of $500,000 or prior (just - assessed); (8)(b) new just < prior just: ratio rule, difference capped at $500,000; requires homestead exemption in any of the 3 preceding years. History note: ch. 2026-239 amendments to 193.155 first apply to the 2027 roll (WRITE must not model calamity/improvement rules; tool excludes them and says so).
- Florida DOR Save Our Homes table (Revised January 2026), fl-dor-soh-pdf.txt: cap 2026 = 2.7% (CPI change 2.7%), 2025 = 2.9%, 2024 = 3.0% (CPI 3.4%), 2023 = 3.0%, 2022 = 3.0%, 2021 = 1.4%, 2020 = 2.3%. The 2027 cap uses calendar-2026 CPI, which BLS publishes in January 2027, so it is NOT yet known on 2026-12-09: the tool takes the cap as a reader input (3.0% maximum, 2.7% last published, custom) and never states a 2027 cap as fact.
- IRS Publication 587 (2025), irs-p587.txt: simplified method is $5 per square foot, area limited to 300 square feet (so $1,500 maximum); regular method business percentage = business area / whole home; deduction limited by gross income from business use; unallowed expenses carry over under the actual method only; an employee using the home gets no deduction (Figure A, Decision 2); part-year use averages monthly area (15-day month rule); cites Rev. Proc. 2013-13 (IRB 2013-06) for the simplified method. The rp-13-13.pdf capture was binary and was discarded; Pub 587 is the primary capture. WRITE must re-check the 2026 edition of Pub 587 if published before generation.
- CFPB, cfpb-simple-interest-auto.txt: simple interest calculates interest "based on the outstanding balance of the loan either on a daily or monthly basis"; cfpb-paying-down-mortgage.txt: interest owed falls as principal falls. No CFPB page states that mortgages never compound daily, so A1 uses the softened sentence with "check your loan agreement". cfpb-prepaid-interest.txt kept as context.

## Demand and SERP (research/keyword-volumes.json, SEMRUSH primary, DataForSEO fallback, keyword_data.py 2026-12-09)
volume=semrush, kd=semrush. save our homes calculator 720/mo KD 39 CPC $1.46; save our homes cap 70 KD 31; home office deduction calculator 480 KD 33 CPC $1.70; home office deduction 5,400 KD 77; liquid net worth 2,400 KD 43; simplified home office deduction calculator 20; does mortgage interest compound daily 20 (supports a short explanation, not a new page). No tool volume (autocomplete estimate 0-25, NOT measured) for 'save our homes cap calculator' and 'florida homestead assessment cap calculator'. A live serp.py read was not run in this BUILD (volume never vetoes a tool row; SERP verdict is recorded as unread with reason). Autocomplete corroborated live for the measured rows.

## Evidence basis and testing decision
All new-tool evidence is calculated/modeled (research/save-our-homes-model.py and .out.json: reproducible). No testing label: _experience.md section G excludes financial/tax guidance; ordinary presentation, ModernWallet Research Desk byline, publisher/editorial reviewer note via register-reviewer-note at WRITE. Review profile HIGH (consequential tax claims), no professionalReviewRequired flag.

## Buildable vs spec
Both new-tool rows are BUILDABLE client-side now (2 of the 3-tool cap). Nothing goes to Next in line. Rates and limits to be cited on the page: Fla. Stat. 193.155, Florida DOR SOH table, IRS Pub 587 / Rev. Proc. 2013-13.

## Mechanical notes for MAIN/WRITE
- A3/A4 share src/pages/[category]/[slug].astro; scope by calc/slug so no other route changes; keep the existing `.skip-tool` pattern and add an id on the tool-section (it already sets id for checklist and irs-mileage-rate-2026).
- "Walked, no friction: <tool>" line for stock-capital-gains-tax-calculator, self-employment-tax, florida-amendment-3-calculator must sit under the chart table; the deterministic renderer does not emit it, so MAIN adds it after render-chart or the gate may need it recorded in exclusions (recorded there as well).
- Gate `chart` needs `lookup:` on every create row: present in A5/A6 problem text.
