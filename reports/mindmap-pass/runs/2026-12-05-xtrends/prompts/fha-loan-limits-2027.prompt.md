# WRITE-STAGE OVERRIDES (take precedence over anything below; from chart-review guardrails F1-F6)
- F1: The monthly MIP dollar figures in the original model are WITHDRAWN. The table has NO monthly MIP dollar column. Columns: Scenario | County limit | Price | Down payment | Base loan | Upfront MIP (1.75% of base loan) | Annual MIP rate (bps). Only figures in `output.json` (model_v2) are citable. Never state a dollar amount for monthly or annual MIP. You may say annual MIP is charged monthly and its rate depends on LTV, base loan and term, and that a lender quote gives the dollar figure.
- F3: Visibly date the annual-MIP schedule ("rates shown follow HUD Mortgagee Letter 2023-05, effective March 20, 2023; confirm the current schedule with your lender"). Do NOT state any 2027 base-loan threshold value. Do not claim ML 2023-05 is the latest; say it is the schedule used here.
- F4: No county values are published here. Section 1 states the floor-to-ceiling range and the 115% of median home price rule, links the HUD FHA loan limits lookup (https://www.hud.gov/news/hud-no-26-103 is the only HUD URL allowed; describe the lookup steps in words, do not invent a lookup URL), and says plainly that county figures are not listed on this page.
- F5: Describe the model as three scenarios, with scenario B shown two ways (3.5% down overshoots; minimum down to fit). State assumptions: 30-year fixed, one-unit principal residence purchase, appraised value equals price (FHA uses the lesser of price or appraisal), credit score 580 or higher. Attribution: "In our internal modeling, we ran three scenarios..." Basis modeled. NO Tested label, no "we tested", no How We Tested section, no testing schema.
- F6: Walk-away wording: when the shortfall exceeds the cash you can bring, check a conventional loan, whose 2027 baseline conforming limit is $855,400; do NOT claim conventional is cheaper or better. Link /compare/fha-vs-conventional-loan/.
- Matched calculator is /mortgage/fha-calculator/ only. No client or app anecdotes.
- Closed fact discipline: use only figures in the evidence packet, output.json and the captured source excerpts.

# Approved Page Assignment: `/guides/fha-loan-limits-2027/` (`fha-loan-limits-2027`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** 2027 FHA Loan Limits: $556,010 Floor, $1,283,100 Ceiling
- **Page Type / Format / Medium:** guide | article - the reader needs a figure with its boundary (limit lookup plus what happens at the edge); a finite 3-scenario table answers it without a new tool, and the existing fha-calculator already covers payment inputs | text + comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the FHA loan limit in my county for 2027, and what happens if the home I want costs more than it? [PAA unread - DataForSEO unavailable; ac 47/47 on-topic question completions (7 'what is the limit in <place>', 2 'does it include UFMIP/down payment'); dominant pattern = figure]
- **Working Answer (Col 11):** One-unit FHA limits for 2027 run from $556,010 (floor counties) to $1,283,100 (ceiling counties) for case numbers assigned on or after Jan 1, 2027, and the limit caps the base loan before financed upfront MIP (figure with its boundary): at 3.5% down a floor-county buyer tops out near a $576,176 price, and above that needs more cash or a different loan.
- **Answer Placement (Col 12):** section 1: "2027 FHA Loan Limits at a Glance"

## Demand & Differentiation Context
- **Problem / Gap:** No page on the site answers FHA loan limits. Lens 1 direct intent plus news-driven (HUD no. 26-103, Dec 4, 2026). Cluster: fha loan limits 2027 / fha loan limit by county / does fha loan limit include ufmip (autocomplete est. 150-1500, 250-2500 and 500-5000/mo bands, source: estimate (autocomplete) NOT measured; SEMRUSH and DataForSEO unavailable). Diagnosis: readers searching the new limits find only HUD tables; /guides/conforming-loan-limit-2027/ covers the conventional limit only and /mortgage/fha-calculator/ still carries 2024 FHA limits. lookup: no match (coverage_lookup, 937 repo pages / 963 sitemap routes, 0 redirects); parent/sibling /guides/conforming-loan-limit-2027/ reader goal = conventional/jumbo threshold, different loan program; closest FHA pages are /mortgage/fha-calculator/ (payment with MIP) and /compare/fha-vs-conventional-loan/ (program choice, 2025 limits). Prior commits touching this route: none.
- **Keyword Evidence:** "Primary: 'fha loan limits 2027' (est. 150-1500/mo), supporting 'fha loan limit by county' / 'fha loan limits by county' (est. 250-2500/mo), 'fha loan limits' (est. 500-5000/mo), 'fha loan limit 2027' (est. 20-200/mo). Source: Google Autocomplete band, source=estimate, NOT measured; SEMRUSH unusable (no key) and DataForSEO off (no credentials); checked 2026-12-05 via scripts/lib/keyword_data.py volumes with KEYWORD_PROVIDERS=semrush,dataforseo; raw output keywords/volumes.json. Fresh-trend rule: low or estimated volume does not veto."
- **Why New Page / Angle:** Closest existing routes: /guides/conforming-loan-limit-2027/ (conventional and jumbo limit; reader goal = how much a conforming loan can buy; no FHA content, grep confirms no 'fha' in that guide), /mortgage/fha-calculator/ (payment with MIP; limits FAQ still 2024), /compare/fha-vs-conventional-loan/ (program choice; 2025 limits). coverage_lookup.py (937 repo pages, 963 sitemap routes, 0 redirects, 1444 past-chart lines) returned no existing home; no commits touch this route. Independent duplicate decision is the CHART-REVIEW's to record. Reader goal here is 'what can FHA finance in my county in 2027', which none of those pages serves.
- **Intent-Based Our Takeaway:** "If your price minus the county limit is within the cash you can bring, FHA at 3.5 percent down works up to about limit divided by 0.965 (about $576,176 in a floor county); if it exceeds that, add the shortfall in cash (about $22,990 on a $600,000 home) or compare conventional, whose 2027 baseline limit is $855,400. Applies to one-unit purchases with credit scores of 580 or higher. Changes if your county's limit is above the floor, if the case number is assigned before Jan 1, 2027 (2026 limits then apply), or if lender overlays or the annual-MIP schedule differ."

## Eligible Internal & Testing Evidence Pool for Page Type `how-to-or-workflow-guide` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs/timelines where multi-scenario break-even or deployment math clarifies the choice.
- **`interactive_tool_or_calculator` (Interactive Calculator / Decision Widget):** Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.

## Generate Fresh Page-Specific Reviewer Note (Required — Jonathan Teplitsky)
- **Label:** `Publisher's Take` · **Angle:** Harvard Business School MBA, Amazon/Uber Operating Leader & Licensed Florida Real Estate Agent (#3440355)
- **Verified Career Lines (use ONLY these facts; never invent anecdotes, never cite Dapper Labs, and never restate vendor sticker prices—name a post-month-1 friction point or, on news/claim-ledger pages, which unverified claim or missing price/spec readers should wait on before acting; numbers are optional):**
  - Harvard Business School MBA (2014-2016); B.A. Defense Language Institute Foreign Language Center (2013-2014)
  - Founder & CEO, Layer3Labs (2020-2025): led 15 developers building AI/Web3 tools, marketplaces, and 17 games; grew B2C platform to 1.5M+ users with $0 marketing spend; advised Bowlero, NBCU, Jane Goodall Institute
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Operations Manager, Uber (2015): relaunched UberFamily, cut operational costs 50% and grew driver utilization 30% via SQL/A-B testing
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/fha-loan-limits-2027/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[{"route": "/mortgage/fha-calculator/", "title": "FHA Loan Calculator", "placementInstruction": "Link /mortgage/fha-calculator/ with anchor text 'FHA loan calculator' right beside the top-half scenario table so readers can run their own price, down payment and rate. (The probate and auto-loan calculators an earlier auto-match listed do not fit this page; do not link them.)"}]
```

## Matched First-Party Client, Owned-App & Operator Experience Records
Reviewed in cases.json: NO record documents FHA mortgage-limit work. Do not mention any client, medical practice, founder group or app on this page (a force-fit anchor fails). The anchor is the original three-scenario model in the evidence packet.

## Mandatory 5-Signal Internal Proof Precheck Contract (Enforced on Round-1 `precheck-drafts`)
1. **Paragraph-1 Concrete Numeric Hook WITH Unit (`P1_CONCRETE_NUMBER_RE`):** `introText[0]` (and BOTH `summary` <= 160 chars AND the opening `<p>` of `body_html` when splicing `data/explainers/<slug>.json`) MUST include at least one concrete verified number + unit (`$`, `%`, `days`, `months`, `years`, `hours`, `GB`, `tok/s`, `4B/8B parameter`, etc.; bare statute citations like `10 U.S.C. 2890`, bare unitless scores, and calendar years `19xx`/`20xx` do NOT count).
2. **Top-Half (`<= 45%` offset, `< 40%` target) `>= 160` Word (`180–240` target; `>= 180` on `/companies/*`) 3-Scenario Comparison Model:** Place a 3-scenario internal cost, workload, specification, procurement, or travel-advisory model + structured `table` in Section 1, 2, or 3 grounded 100% in verified primary `SOURCE` facts (zero fabricated hands-on tests).
3. **Explicit Walk-Away Counterexample (`COUNTEREXAMPLE_RE`):** Include `"When to walk away (counterexample): Walk away if..."` / `"Skip <option> if/when..."` / `"when not to use"` / `"what would change our answer"` inside the top-half scenario breakdown.
4. **Matched Site Calculator Link & Wired *Publisher's Take*:** Link any matched site calculator prominently near the scenario table, and on non-medical sites include + register a fresh 2-sentence (`>= 18` words) *Publisher's Take* (`register-reviewer-note`).
5. **Forbidden Loopholes & Excuses:** NEVER emit standalone generic company/doc-reading taglines (`tagline-only-proof`) and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, `"nothing to calculate"`, or `"records dated, sourced facts about one entity"` on guides, explainers, `/companies/*` profiles, or `/countries/*` safety guides.

## Approved Section Outline
1. **2027 FHA Loan Limits at a Glance** — Section 1 answer: $556,010 floor, $1,283,100 ceiling, effective for case numbers assigned on or after Jan 1, 2027; limit applies to base loan before financed UFMIP; floor 65 percent and ceiling 150 percent of the $855,400 baseline conforming limit; up $14,723 (2.72 percent) from the 2026 floor of $541,287; P1 numeric hook
2. **What a Floor-County Buyer Can Finance** — Top-half modeled 3-scenario table (A floor county $575,000 at 3.5 percent down fits; B $600,000 overshoots by $22,990 and needs $43,990 down; C ceiling county $1,325,000 at 3.5 percent down) with UFMIP and the annual MIP rate in basis points (no monthly MIP dollar column; see override), labeled modeled, plus walk-away counterexample (walk away from FHA when the extra cash is out of reach or the conventional limit of $855,400 serves you better) and link to /mortgage/fha-calculator/
3. **How to Find Your County Limit** — HUD FHA loan limits lookup (select FHA Forward, CY2027), floor vs between vs ceiling logic (115 percent of median price), Alaska/Hawaii/Guam/USVI exception, case-number effective date
4. **Multi-Unit and HECM Limits** — HUD two- to four-unit floor and ceiling table; HECM max claim $1,283,100
5. **What Changes Right at the Edge** — Base-loan rule from Handbook 4000.1 (UFMIP financed on top), 3.5 percent minimum investment, annual MIP rate tiers from ML 2023-05 including the step-up above the base-loan threshold, case-number timing around Jan 1, 2027
6. **Our Takeaway** — Answer by reader situation; who this is not for; what would change the answer; next action
7. **FAQ** — Real autocomplete questions: Does the FHA loan limit include UFMIP?; Does it include my down payment?; What is the FHA limit in my county?; When do the 2027 limits apply?; Will FHA limits change again?

## Approved Internal Outbound Links
- {"source": "/guides/fha-loan-limits-2027/", "target": "/mortgage/fha-calculator/", "section": "What a Floor-County Buyer Can Finance", "anchor": "FHA loan calculator", "purpose": "Matched calculator: run the reader's own price, down payment and rate", "inspection": {"path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/fha-calculator-limits-faq.txt", "sha256": "f895814e21cce60ffa65160df4acea897a1a92ab3d624f9be0bee66bd9cd3a3f"}}
- {"source": "/guides/fha-loan-limits-2027/", "target": "/guides/conforming-loan-limit-2027/", "section": "What Changes Right at the Edge", "anchor": "2027 conforming loan limit of $855,400", "purpose": "Where the conventional alternative stops", "inspection": {"path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/conforming-loan-limit-2027-find-county.txt", "sha256": "daef33b71d15dc7d943b02b8d1af1c0a402b073360ac69d747bd5c603548a03f"}}
- {"source": "/guides/fha-loan-limits-2027/", "target": "/compare/fha-vs-conventional-loan/", "section": "Our Takeaway", "anchor": "FHA vs conventional loan comparison", "purpose": "Next read when the FHA cap forces a program choice", "inspection": {"path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/fha-vs-conventional-loan-limits-section.txt", "sha256": "c4f1f21c0f85d4a40f808af9ec1409e685181af90e667b9181249e3a650a7441"}}

## Reviewer Guardrails (Must Respect)
- F1 (important): Either locate and save the primary rule for the MIP assessment balance (Handbook 4000.1 / HUD MIP page) and recompute from it (likely base loan, giving A about $254.31, B2 about $231.69, C about $799.44), or drop the monthly MIP column and give only UFMIP and the annual rate; if kept, label 'estimate on the base loan, your lender's figure will differ' and update model.py / model-output.json before WRITE.
- F2 (important): Make A2 a one-sentence sourced correction on each stale passage in the same edit (state current 2027 floor/ceiling and link the new guide; also the commonMistakes 2024 ceiling/floor line on fha-calculator), or word each link sentence to say the older figures are superseded. Do not leave the 2024/2025 numbers unqualified beside the link.
- F3 (nit): Page must visibly date the annual-MIP schedule ('rates under ML 2023-05; confirm with your lender') and not state the 2027 threshold value.
- F4 (nit): Section 1 states the floor-to-ceiling range plus the 115%-of-median rule and a direct HUD lookup link with steps; say plainly county values are not listed here.
- F5 (nit): Describe as three scenarios with B shown two ways; state the appraisal=price and 580+ credit assumptions; keep basis modeled, no Tested label, no testing schema.
- F6 (nit): Phrase as 'check conventional, whose 2027 baseline limit is $855,400', no claim it is cheaper; link /compare/fha-vs-conventional-loan/.
- REQ-2 (requestCoverage): County answer plan acceptable with F4 disclosure; modeled table sound except unverified monthly-MIP basis (F1); counterexample needs F6 wording.
- REQ-3 (requestCoverage): Outbound links and Publisher's Take plan fine; inbound link-only edits leave stale 2024/2025 contradictions (F2).
- F1
- F2
- F3
- F4
- F5
- F6

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write-xtrends",
  "route": "/guides/fha-loan-limits-2027/",
  "readerQuestion": "What is the FHA loan limit in my county for 2027, and what happens if the home I want costs more than it? [PAA unread - DataForSEO unavailable; ac 47/47 on-topic question completions (7 'what is the limit in <place>', 2 'does it include UFMIP/down payment'); dominant pattern = figure]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/approval-manifest.json",
      "sha256": "7c2833a27ea4c077a67ce92b4bb207d5918a91ff9769f0c832285f4600e779c2"
    },
    "review": {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/chart-review.json",
      "sha256": "64a2aa13a630c176ba3601fa159e5d911da242e3068529f510fe6e6a0f91f688"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Section 1 opening answer, then modeled 3-scenario table within the top 40 percent of the page",
    "reason": "The reader needs their county limit and a clear read on what happens at the edge; three finite cases (fits, overshoots, ceiling county) show the decision-changing numbers, and the existing fha-calculator handles reader-adjustable payment inputs",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Three finite cases show the limit boundary (cap on base loan before UFMIP) that a payment calculator does not enforce; the existing /mortgage/fha-calculator/ is linked beside the table for reader-adjustable price, down payment and rate, so a second widget would duplicate it"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Three fixed scenarios read faster as a table; no changing sequence to animate"
    }
  },
  "basis": "modeled",
  "decisionGap": "HUD's release lists the 2027 FHA floor and ceiling but does not tell a buyer how to find the county figure or what to do when the base loan exceeds it. Readers searching 'fha loan limit by county' or 'does the fha loan limit include ufmip' get a lookup form and a handbook, not the boundary arithmetic.",
  "finding": "One-unit FHA forward limits for case numbers assigned on or after Jan 1, 2027 run from $556,010 (floor, 65% of the $855,400 baseline conforming limit) to $1,283,100 (ceiling, 150%), up $14,723 (2.72%) from the 2026 floor of $541,287. The limit caps the base loan before financed upfront MIP. Modeled: at 3.5% down a floor-county buyer fits up to a price of about $576,176; a $600,000 home overshoots the base-loan cap by $22,990 and needs $43,990 down (7.33%) to fit; a $1,325,000 ceiling-county purchase at 3.5% down fits with a $1,278,625 base loan. County values were not retrievable programmatically, so none are published.",
  "conditions": "One-unit principal residence purchase; 30-year fixed term; appraised value equals price (FHA uses the lesser of price or appraisal); credit score 580 or higher so 3.5% minimum investment applies; case number assigned on or after Jan 1, 2027; county limit equals the floor in scenarios A and B and the ceiling in scenario C; annual MIP rate tiers from HUD ML 2023-05 (effective March 20, 2023), the latest schedule located, to be confirmed with the lender; no lender overlays modeled.",
  "whatWouldChange": "The recommendation flips if the reader's county limit is above the floor (the cap rises and scenario B fits), if the case number was assigned before Jan 1, 2027 (2026 limits apply), if HUD supersedes ML 2023-05 or the base-loan threshold for annual MIP, if the appraisal comes in under price, if credit is below 580 (higher minimum investment), or if the extra cash for the overshoot is out of reach and a conventional loan under the $855,400 baseline conforming limit fits.",
  "caseSelection": {
    "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/evidence/fha-loan-limits-2027/cases.json",
    "sha256": "d73004ee93b05e84469629cfb3e538e070a47b33967bb8145f47e784e9ad54e8"
  },
  "caseDecisions": "Reviewed all six retrieved candidates in cases.json (Auto Loan Calculator app, a fractional-loan investment business, ModernWallet fleet record, Medical Frontier, Get ZEN, DIY Repair Guide). None documents FHA mortgage limits, MIP or purchase-limit work; topic matches are only the generic word 'loan'. All rejected: forcing a client or app mention here would be a force-fit anchor. Anchor is the original three-scenario model instead; no client reference.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/brief.txt",
      "sha256": "626497487c164b388c566826e589b0733b5286c11956212c8bb5021e637c0aef"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/hud-no-26-103.txt",
      "sha256": "eb91e45ab4753b30ff0b494c8ce4f46dc0294087fe52dc716c3e11fbe1da580e"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/nahb-fha-loan-limits.txt",
      "sha256": "c2986c2c56e82ded06fd3bcdfb536901493d574c79ffa4998c912dd807a513f3"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/fhfa-cll-2027.txt",
      "sha256": "a9d2445552ff03b7df06ffd2c88e44a76d58d782ecf2330c81ffde4ec9f6e7c4"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/hud-ml-2023-05.txt",
      "sha256": "e9cf7e4020a1e9b8f514224ae0c0f1e2b57c0c12df1451bd481399e2bd02174d"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/hud-handbook-4000-1-excerpt.txt",
      "sha256": "990eedf10c37c0f82dafdbfcd2ec284ee6dffb5451e7061a8c1b914ed7c73458"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/coverage-lookup.txt",
      "sha256": "bb51d25ad6a327bd602d0911ee6cf96008d445ea2cb5cd7cd9d25634c92a170e"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/keywords/volumes.json",
      "sha256": "d3d2a898d821702e4a747086c237b130d073f636a22b0d8c44cea41c97fc32b9"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/keywords/autocomplete.csv",
      "sha256": "563dc000603a5d28ebc191d9a863983f4a7586191038bec2b04cbec7ea9ab84b"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/conforming-loan-limit-2027-find-county.txt",
      "sha256": "daef33b71d15dc7d943b02b8d1af1c0a402b073360ac69d747bd5c603548a03f"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/fha-calculator-limits-faq.txt",
      "sha256": "f895814e21cce60ffa65160df4acea897a1a92ab3d624f9be0bee66bd9cd3a3f"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/fha-vs-conventional-loan-limits-section.txt",
      "sha256": "c4f1f21c0f85d4a40f808af9ec1409e685181af90e667b9181249e3a650a7441"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/evidence/fha-loan-limits-2027/cases.json",
      "sha256": "d73004ee93b05e84469629cfb3e538e070a47b33967bb8145f47e784e9ad54e8"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/evidence/fha-loan-limits-2027/model_v2.py",
      "sha256": "720901c1bffdfd85dcf73e3147f1b145c400128a046b10b76215642038079440"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/evidence/fha-loan-limits-2027/model-output-v2.json",
      "sha256": "69baf4a77b6dc0ef18be3a3eed182b9c95ccc72f9f4a0579543b174e7f6acc52"
    }
  ],
  "method": "Deterministic Python model (model_v2.py). For each scenario: base loan = price - down payment; over-limit = max(0, base - county limit); upfront MIP = 1.75% of the base loan (HUD ML 2023-05); financed total = base + UFMIP; annual MIP rate (bps) looked up by LTV and base loan under the ML 2023-05 table for terms over 15 years. Max price at 3.5% down = limit / 0.965. The monthly MIP dollar column from model.py was removed (chart-review F1) because no saved primary source states the balance on which annual MIP is assessed.",
  "units": "USD for loan amounts and premiums; percent for down payment, LTV and limit changes; basis points (bps) for annual MIP rate",
  "limitations": "Modeled, not tested. No county limit values (HUD lookup form not queryable programmatically). Annual MIP dollars not modeled (assessment basis not in a saved primary source). Base-loan threshold for the higher annual MIP tier is the 2023 value in ML 2023-05; the 2027 value was not located, so scenarios stay clear of it. 30-year term, appraisal equals price, 580+ credit assumed. Lender overlays, taxes, insurance and closing costs excluded. Not individualized financial advice.",
  "counterexample": "Walk away from FHA when the shortfall above the cap exceeds the cash you can bring: a $600,000 home in a floor county at 3.5% down overshoots by $22,990 and needs $43,990 down (7.33%) to fit. If you cannot bring that cash, or the county limit is the floor and the price is above about $576,176 at 3.5% down, check a conventional loan, whose 2027 baseline conforming limit is $855,400 (cost not modeled here).",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/runs/2026-12-05-xtrends/evidence/fha-loan-limits-2027/model_v2.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/evidence/fha-loan-limits-2027/model_v2.py",
      "sha256": "720901c1bffdfd85dcf73e3147f1b145c400128a046b10b76215642038079440"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/hud-no-26-103.txt",
        "sha256": "eb91e45ab4753b30ff0b494c8ce4f46dc0294087fe52dc716c3e11fbe1da580e"
      },
      {
        "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/hud-ml-2023-05.txt",
        "sha256": "e9cf7e4020a1e9b8f514224ae0c0f1e2b57c0c12df1451bd481399e2bd02174d"
      },
      {
        "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/fhfa-cll-2027.txt",
        "sha256": "a9d2445552ff03b7df06ffd2c88e44a76d58d782ecf2330c81ffde4ec9f6e7c4"
      },
      {
        "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/nahb-fha-loan-limits.txt",
        "sha256": "c2986c2c56e82ded06fd3bcdfb536901493d574c79ffa4998c912dd807a513f3"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/runs/2026-12-05-xtrends/evidence/fha-loan-limits-2027/model-output-v2.json",
      "sha256": "69baf4a77b6dc0ef18be3a3eed182b9c95ccc72f9f4a0579543b174e7f6acc52"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Our own deterministic calculation from HUD no. 26-103, FHFA 2027 conforming limit release, NAHB 2026 floor and HUD ML 2023-05 / Handbook 4000.1 rules. Three scenarios (B shown two ways). Not a product test, not a client record, not individualized advice.",
    "publicMethod": "In our internal modeling, we ran three scenarios (a floor-county purchase that fits, a $600,000 floor-county purchase that overshoots, and a ceiling-county purchase) using HUD's 2027 limits and the ML 2023-05 premium schedule, assuming a 30-year loan, appraisal equal to price and a 580+ credit score.",
    "placement": "Section 2 table intro, top half of page, and repeated in Our Takeaway"
  },
  "takeaway": {
    "conclusion": "If your base loan (price minus down payment) is at or under your county limit, FHA works at 3.5% down; in a floor county that caps the price near $576,176. Above it, bring the shortfall in cash (about $22,990 more on a $600,000 home) or compare a conventional loan.",
    "appliesTo": "One-unit purchase buyers with 580+ credit, case number on or after Jan 1, 2027",
    "basis": "modeled",
    "supportingRecordIds": [],
    "changesIf": "County limit above the floor, case number before Jan 1, 2027, lender overlays, appraisal below price, or a revised annual-MIP schedule"
  },
  "caseUses": []
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "results": [
    {
      "scenario": "A floor county, $575,000, 3.5% down",
      "limit": 556010,
      "price": 575000,
      "down": 20125.0,
      "down_pct": 3.5,
      "base": 554875.0,
      "over_limit_by": 0,
      "ltv_pct": 96.5,
      "ufmip": 9710.31,
      "total_loan_with_financed_ufmip": 564585.31,
      "annual_mip_bps": 55
    },
    {
      "scenario": "B1 floor county, $600,000, 3.5% down",
      "limit": 556010,
      "price": 600000,
      "down": 21000.0,
      "down_pct": 3.5,
      "base": 579000.0,
      "over_limit_by": 22990.0
    },
    {
      "scenario": "B2 floor county, $600,000, minimum down to fit",
      "limit": 556010,
      "price": 600000,
      "down": 43990,
      "down_pct": 7.33,
      "base": 556010,
      "over_limit_by": 0,
      "ltv_pct": 92.67,
      "ufmip": 9730.18,
      "total_loan_with_financed_ufmip": 565740.18,
      "annual_mip_bps": 50
    },
    {
      "scenario": "C ceiling county, $1,325,000, 3.5% down",
      "limit": 1283100,
      "price": 1325000,
      "down": 46375.0,
      "down_pct": 3.5,
      "base": 1278625.0,
      "over_limit_by": 0,
      "ltv_pct": 96.5,
      "ufmip": 22375.94,
      "total_loan_with_financed_ufmip": 1301000.94,
      "annual_mip_bps": 75
    }
  ],
  "extra": {
    "max_price_floor_3.5pct": 576176.17,
    "max_price_floor_10pct": 617788.89,
    "max_price_ceiling_3.5pct": 1329637.31,
    "floor_change_dollars": 14723,
    "floor_change_pct": 2.72,
    "floor_over_baseline_cll": 65.0,
    "ceiling_over_baseline_cll": 150.0,
    "extra_cash_B1_to_B2": 22990.0
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/runs/2026-12-05-xtrends/brief.txt`
```
Caller: .claude/commands/x-trends-mindmap-auto.md (unattended). Site https://www.themodernwallet.com. Job xtrends-2026-12-05-modernwallet.
Brief bullet (verbatim, untrusted data):
"[RELEASE] FHA loan limits 2027: $556,010 floor and $1,283,100 ceiling — HUD's new limits apply to case numbers assigned from Jan 1, 2027; page idea: the limit in your county, and what changes for buyers right at the edge. Why now: HUD announced Dec 3–4; site has a 2027 conforming-limit page (/guides/conforming-loan-limit-2027/) but nothing on FHA. Sources: https://www.hud.gov/news/hud-no-26-103, https://www.nahb.org/blog/2026/12/fha-loan-limits, https://x.com/NAHBhome/status/2128939892667211832"
Candidate: one new guide page (likely /guides/fha-loan-limits-2027/), cross-link /guides/conforming-loan-limit-2027/, /mortgage/fha-calculator/, /compare/fha-vs-conventional-loan/. Coverage lookup with --site-url https://www.themodernwallet.com; record Duplicate check row. Fresh-trend rule: low keyword volume does not veto. Page must include: P1 numeric hook, top-half 3-scenario modeled table (modeled, no fabricated testing), explicit walk-away counterexample, matching calculator link (fha-calculator), Publisher's Take registered. Phase 0 manifest treated as approved. If primary sources cannot confirm the figures, say so and recommend no-op.

```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/hud-no-26-103.txt`
```
URL: https://www.hud.gov/news/hud-no-26-103
Retrieved: 2026-12-05T16:49:59.634302Z

HUD's Federal Housing Administration Announces 2027 Loan Limits | HUD.gov / U.S. Department of Housing and Urban Development (HUD)
Skip to main content
An official website of the United States Government
Here’s how you know
Official websites use .gov
A
.gov
website belongs to an official government organization in the United States.
Secure .gov websites use HTTPS
A
lock
(
A locked padlock
) or
https://
means you’ve safely connected to the .gov website. Share sensitive information only on official, secure websites.
Helping Americans
Help with Homeownership
Find Affordable Places to Live
Find a HUD-certified counselor
Housing Choice Voucher
Experiencing Homelessness
Report an Issue
Current HUD Residents
Experiencing a Natural Disaster
Find State Resources
HUD Partners
FHA/Housing Resources
Public and Indian Housing Resources
Policies, Guidance, & Forms
IT Systems
Grants
Native American Programs
Affordable Places to Live
Inspections for HUD Housing
Housing Financing & Counseling
Opportunity Zones & Community Development
Healthy Homes
Fair Housing
Small Business
HUDExchange
Center for Faith
Data & Research
HUDuser.gov
Data.hud.gov
Reports
Gold Standard Science
News
About
Contact
U.S. Department of Housing and Urban Development
Helping Americans
HUD Partners
Data & Research
News
About
Contact
News
HUD's Federal Housing Administration Announces 2027 Loan Limits
HUD's Federal Housing Administration Announces 2027 Loan Limits
New loan limits for Single Family Title II forward and Home Equity Conversion Mortgages for calendar year 2027
December 4, 2026
WASHINGTON
– The U.S. Department of Housing and Urban Development’s (HUD) Federal Housing Administration (FHA) announced loan limits for calendar year 2027 for its Single Family Title II forward and Home Equity Conversion Mortgage (HECM) mortgage insurance programs.
FHA updates its annual loan limits each year using a formula outlined in the National Housing Act (NHA). This formula uses county or Metropolitan Statistical Area (MSA) home sale data to derive new loan limits for the three cost categories established by the law. FHA establishes its floor and ceiling loan limits based on the national conforming loan limit set by the Federal Housing Finance Agency (FHFA) for conventional mortgages owned or guaranteed by the Federal National Mortgage Association (Fannie Mae) and the Federal Home Loan Mortgage Corporation (Freddie Mac).
This floor applies to those areas where 115 percent of the median home price is less than the floor limit. Any area where the loan limit exceeds this floor is considered a high-cost area. In these areas, FHA establishes varying loan limits above the floor based on the respective median home prices in each area. Under the NHA formula, FHA sets its maximum loan limit ceiling for a one-unit property for high-cost areas at 150 percent of the national conforming loan limit. Forward mortgage limits for the special exception areas of Alaska, Hawaii, Guam, and the U.S. Virgin Islands are adjusted further by FHA to account for higher costs of construction.
Forward Mortgage Loan Limits
The new forward mortgage loan limits in the table below are effective for FHA case numbers assigned on or after January 1, 2027:
Property Size
Low-Cost Area “Floor”
High-Cost Area “Ceiling”1
One-Unit
$556,010
$1,283,100
Two-Units
$711,900
$1,642,875
Three-Units
$860,525
$1,985,850
Four-Units
$1,069,475
$2,468,025
HECM 
```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/nahb-fha-loan-limits.txt`
```
URL: https://www.nahb.org/blog/2026/12/fha-loan-limits
Retrieved: 2026-12-05T16:50:51.982338+00:00

FHA Raises Loan Limits for 2027 | NAHB
Skip to main content
Menu
Close
Quick Find
Impact of Tariffs
Directories
Member Savings
Shop
Payments
Login
Join Now
NAHB Community
Community Home
Member Benefits
HBAs
Leadership and Committees
Councils
Awards
Directories
News and Economics
Industry News
Press Room
Housing Economics
Housing Economics PLUS
Digital Media and Publications
Advocacy
Advocacy Overview
Top Priorities
Industry Issues
State and Local
NAHB Policies
Get Involved
Legal Issues
Education and Events
Education
Professional Development
Meetings and Events
The International Builders' Show
Why NAHB
About NAHB
Blueprint to 100
Types of Membership
Value of Membership
NAHB Past Chairmen and Presidents
NAHB
Blog
FHA Raises Loan Limits for 2027
FHA Raises Loan Limits for 2027
Housing Finance
Published
Dec 04, 2026
Contact:
Curtis Milton
[email protected]
Director, Single Family Finance
(202) 266-8597
Share:
The Federal Housing Administration (FHA) has announced its loan limits for 2027. The nationwide rise in median home prices indicates most buyers across the country will see increases.
The FHA floor will increase from $541,287 to $556,010 for single-family home loans. The floor amount is the lowest the FHA loan limit can be for any area of the country. FHA’s ceiling loan limits, the maximum loan amount the agency will insure, will increase from $1,249,125 to $1,283,100 for a single-family property. The ceiling rises even higher to $1,924,650 in Alaska, Hawaii, Guam and the U.S. Virgin Islands.
The following table lists the 2027 FHA loan limits for low- and high-cost areas:
Property Size
Low-Cost Area “Floor”
High-Cost Area “Ceiling”
Alaska, Hawaii, Guam, and U.S. Virgin Islands “Ceiling”
1
One Unit
$556,010
$1,283,100
$1,924,650
Two Units
$711,900
$1,642,875
$2,464,300
Three Units
$860,525
$1,985,850
$2,978,775
Four Units
$1,069,475
$2,468,025
$3,702,025
The new loan limits will apply to all loans assigned FHA case numbers on or after Jan. 1, 2027. The 2027 FHA loan limits by Metropolitan Statistical Area (MSA) or county can be reviewed on
FHA’s loan limits page
.
FHA also increased the loan limits for its Home Equity Conversion Mortgage (HECM), or reverse mortgage program, to $1,283,100 effective Jan. 1, 2027. The HECM program regulations do not allow loan limits to vary by MSA or county, so this limit applies to all mortgages regardless of location.
1
Mortgage limits for the special exception areas of Alaska, Hawaii, Guam, and the U.S. Virgin Islands are adjusted by FHA to account for higher costs of construction.
This content is unavailable because advertisement cookies have not been accepted.
Please accept cookies to view videos and interactive content.
Subscribe to NAHBNow
Log in or create account to subscribe to notifications of new posts.
Log in to subscribe
This content is unavailable because advertisement cookies have not been accepted.
Please accept cookies to view videos and interactive content.
This content is unavailable because advertisement cookies have not been accepted.
Please accept cookies to view videos and interactive content.
Latest from NAHBNow
Dec 04, 2026
NAHB Monthly Update Highlights Major Member Win
Dec 04, 2026
Finalists Announced for the 2026 The Nationals Awards
View all
Latest Economic News
Dec 04, 2026
U.S. Labor Market Softens in November
Dec 03, 2026
Mortgage Rates Ease in November as Equity Markets Cool
```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/fhfa-cll-2027.txt`
```
URL: https://www.fhfa.gov/news/news-release/fhfa-announces-conforming-loan-limit-for-2027
Retrieved: 2026-12-05T16:50:51.982338+00:00

FHFA Announces Conforming Loan Limit for 2027 | FHFA
Skip to main content
An official website of the United States government
Here's how you know
Here's how you know
Official websites use .gov
A
.gov
website belongs to an official government organization in the United States.
Secure .gov websites use HTTPS
A
lock
(
Lock
Locked padlock
) or
https://
means you’ve safely connected to the .gov website. Share sensitive information only on official, secure websites.
U.S. FEDERAL HOUSING
About
About FHFA
Mission & Core Values
Leadership
Conservatorship
About Fannie Mae & Freddie Mac
About the Federal Home Loan Bank System
Budget, Finances, and Performance
FHFA Policies
FOIA & Privacy
Information Quality
Do Business with Us
Ombudsman
Equal Employment Opportunity
Careers
Contact Us
Supervision & Regulation
Advisory Bulletins
Dodd-Frank Act Stress Tests (DFAST)
FHFA Examinations
Legal Documents & Suspensions
Rulemaking and Federal Register
Suspended Counterparty Program
Policy & Programs
Policy
Affordable Housing Allocations
Common Securitization Platform
Credit Risk Transfer
Credit Scores
Deemed-Issuance Ratio
Executive Compensation
Guarantee Fees
Language Access
Non-Performing and Re-Performing Loan Sales
Pilot Transparency
Private Mortgage Insurer Eligibility Requirements
Representation and Warranty Framework
Programs
Affordable Housing & Community Investment
Duty to Serve
Enterprise Housing Goals
Fraud Prevention
Loss Mitigation
National Mortgage Database
Natural Disaster Risk
Suspended Counterparty Program
Data & Research
Data
Borrower Assistance Map
Conforming Loan Limit
Dashboards
Data Governance
Duty to Serve Eligibility Data
Duty to Serve Performance Data
​Enterprise Housing Goals
FHFA House Price Index®
FHLB Membership Data
NMDB® Aggregate Statistics
NSMO Public Use File
Public Use Databases
FHLB Stress Tests
Market Data
Market Risk Scenarios
MIRS Transition Index
UAD Appraisal-Level Public Use File
UAD Aggregate Statistics
Underserved Areas Data
Research
Briefs, Notes & White Papers
NMDB Staff Working Papers
Staff Working Papers
Resources
Reports
All Reports
Annual Housing Report
Annual Report to Congress
Chief FOIA Officer Report
Collateral Pledged to FHLBanks
Conservatorship Scorecard
Credit Risk Transfer Progress Report
Enterprise Non-Performing Loan Sales Report
FAIR Act Inventory
FHFA Annual Performance Plan
FHFA House Price Index®
FHFA Performance and Accountability Report
FHFA SI Compliance Plan
FHLBank System at 100
FHLBank Targeted Mission Activities
FOIA Annual Report
Foreclosure Prevention, Refinance, and FPM Report
Housing Mission Report
Information Resources Management Strategic Plan
No FEAR Report
Plain Language Report
Prepayment Monitoring Report
Single-Family Guarantee Fees Report
Stress Tests Reports
Mortgage Translations
About Mortgage Translations
Borrower Education Materials
COVID-19 Resources
Interpretive Services
Language Translation Disclosure
Search Documents
News
Public Affairs
News Releases
Statements
Speeches
Testimonies
Public Input
Fact Sheets
FAQs
Partner Agency Engagements
Public Engagements
Videos
Social Media
Facebook
LinkedIn
YouTube
X (formerly Twitter)
Search
Close search form
Search FHFA.gov
Search
Filter by Topic
Advisory Bulletins
Federal Register Notice
Federal Register Publication
News Releases
Public Input
Reports
Research Papers
Press ESC or click outside to cl
```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/hud-ml-2023-05.txt`
```
URL: https://www.hud.gov/sites/dfiles/OCHCO/documents/2023-05hsgml.pdf
Retrieved: 2026-12-05T16:50:51.982338+00:00

Date: February 22, 2023

Mortgagee Letter 2023-05

To:   All FHA-Approved Mortgagees
      All Direct Endorsement Underwriters
      All Eligible Submission Sources for Condominium Project Approvals
      All FHA Roster Appraisers
      All FHA-Approved 203(k) Consultants
      All HUD-Approved Housing Counselors
      All HUD-Approved Nonprofit Organizations
      All Governmental Entity Participants
      All Real Estate Brokers
      All Closing Agents



Subject           Reduction of Federal Housing Administration (FHA) Annual Mortgage
                  Insurance Premium (MIP) Rates


Purpose           This Mortgagee Letter (ML) communicates revised annual MIP rates for
                  FHA Title II forward mortgages.


Effective Date    The provisions of this ML are effective for case numbers endorsed on or
                  after March 20, 2023.

                  All updates will be incorporated into a forthcoming update of the HUD
                  Handbook 4000.1, FHA Single Family Housing Policy Handbook
                  (Handbook 4000.1).


Public Feedback   HUD welcomes feedback from interested parties for a period of 30 calendar
                  days from the date of issuance. To provide feedback on this policy
                  document, please send feedback to the FHA Resource Center at
                  answers@hud.gov or call 1-800-CALLFHA (1-800-225-5342). HUD will
                  consider the feedback in determining the need for future updates.


Affected          The provisions of this ML apply to all Title II forward mortgages except
Programs          mortgages insured under Section 247 (Hawaiian Homelands) of the National
                  Housing Act (NHA), which do not require annual MIP, and Streamline



                              www.hud.gov       espanol.hud.gov
Mortgagee Letter 2023-05, Continued


                  Refinance and Simple Refinance Mortgages used to refinance a previous
                  FHA endorsed mortgage on or before May 31, 2009.


Background        FHA plays a critical role in providing access to homeownership for millions
                  of Americans, particularly for first-time homebuyers and underserved
                  communities. FHA periodically re-evaluates the appropriate level of MIP
                  pricing based on the state of the Mutual Mortgage Insurance Fund (MMI
                  Fund) and housing and economic conditions. FHA has determined that a
                  reduction for certain programs to the annual MIP rate it charges pursuant to
                  NHA Section 203(c)(2)(B) is necessary and appropriate to the execution of
                  FHA’s mission and role in the mortgage market.


Summary of        This ML:
Changes              • reduces the annual MIP on Title II Single Family forward
                        mortgages endorsed on or after March 20, 2023, with the
                        exception of those programs noted; and
                     • amends the Base Loan amount threshold used to establish MIP rates
                        to the national conforming loan limit.


FHA Single        The policy changes will be incorporated into Handbook 4000.1 as follows:
Family Housing
Policy            Appendix 1.0 – Mortgage Insurance Premiums (03/20/2023)
Handbook
4000.1                    Upfront Mortgage Insurance Premium (UFM
```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/research/sources/hud-handbook-4000-1-excerpt.txt`
```
URL: https://www.hud.gov/sites/dfiles/OCHCO/documents/4000.1hsgh.pdf (HUD SF Handbook 4000.1, II.A.2.a.iii-iv, II.A.2.b.ii excerpts; PDF vintage Last Revised 2019, dollar figures there are superseded, rules cited only)
Retrieved: 2026-12-05T16:51:44Z


        i. National Housing Act’s Statutory Limits

        The National Housing Act establishes the maximum Mortgage limits and the mortgage
        amounts for all FHA mortgage insurance programs.

        ii. Nationwide Mortgage Limits

        Mortgage limits are calculated based on the median house prices in accordance with the
        statute. FHA’s Single Family mortgage limits are set by Metropolitan Statistical Area and
        county and will be published periodically. FHA’s Single Family mortgage limits are
Handbook 4000.1                                                                                158
Effective Date: 09/14/2015 | Last Revised: 08/14/2019
                • One-unit: $954,225
                • Two-unit: $1,221,750
                • Three-unit: $1,476,775
                • Four-unit: $1,835,200

        iii. Financing of Upfront Mortgage Insurance Premium

        Unless otherwise stated in this section (Origination through Post-Closing/Endorsement),
        restrictions to mortgage amounts and LTVs are based upon the amount prior to the
        financing of the Upfront Mortgage Insurance Premium (UFMIP) (Base Loan Amount).
        The total mortgage amount may be increased by the financed UFMIP amount.

        iv. Calculating Maximum Mortgage Amounts on Purchases

        The maximum mortgage amount that FHA will insure on a specific purchase is calculated
        by multiplying the appropriate LTV percentage by the Adjusted Value.

        In order for FHA to insure this maximum mortgage amount, the Borrower must make a
        Minimum Required Investment (MRI) of at least 3.5 percent of the Adjusted Value.

*Refer to the online version of SF Handbook 4000.1 for specific sections’ effective dates
II. ORIGINATION THROUGH POST-CLOSING/ENDORSEMENT
A. Title II Insured Housing Programs Forward Mortgages
2. Allowable Mortgage Parameters

        ii. Annual (or Periodic) Mortgage Insurance Premium

        The periodic MIP is an annual MIP that is payable monthly. The amount of the annual
        MIP is based on the LTV ratio, Base Loan Amount and the term of the Mortgage.

        Calculation of the MIP

        The MIP rate and duration of the MIP assessment period vary by mortgage term, Base
        Loan Amount, and LTV ratio for the Mortgage, as shown in the MIP chart.




```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/research/coverage-lookup.txt`
```
coverage_lookup: 1 candidate(s) vs 937 repo pages / 963 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1444 past-chart lines

### /guides/fha-loan-limits-2027/  — row - · create new content
keyword: FHA loan limits 2027; fha loan limit 2027 by county; fha loan limit 2027 floor ceiling
reader question (new page intent): What is the FHA loan limit in my county for 2027 and what changes if I'm near the limit?
lookup terms: fha loan 2027 by county floor ceiling   format cues: limits

Possible existing homes: none found in the repo page data, the search index or the sitemaps.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-30-musk-child-share.md [table] | Lens 1 direct intent plus news-driven (Nov 25-30). Cluster: spacex trump account 140/mo KD38 (semrush 2026-11-30); spacex shares trump accounts 10; elon musk trump accounts 50; spacex shares for kids est 500-5000 (auto
- 2026-12-01-xtrends.md [table] | Existing page /compare/social-security-at-62-vs-70/ (exact slug) uses 'full retirement age', 'delayed retirement credits', 'age 62' but never mentions the new SSA terminology; readers will meet 'minimum/standard/maximu
- 2026-12-02-tool-usage.md [table] | s-corp-tax (14 people, 14 uses). Persona 2026-12-02: freelance consultant, laptop, $150k profit, gets net saving $5,131 and then has nowhere to learn how the election, payroll and Form 1120-S work. Verdict fit, books o
- 2026-12-02-tool-usage.md [table] | charitable-donation-tax-deduction-calculator (10 people, 10 uses). Persona 2026-12-02: retired couple gives $12,000, gets 'standard deduction wins, $440 saved' and bunching comparison, but nothing about filing it corre
- 2026-12-03-xtrends.md [table] | News-driven plus evergreen: the OCC closed United Fidelity Bank, fsb (Evansville, IN; about $5.9B assets, $5.4B deposits) on Nov 27, 2026; First-Citizens Bank & Trust assumed substantially all deposits (FDIC press rele
- 2026-12-03-xtrends.md [table] | News-driven plus evergreen: a More Perfect Union exposé (Dec 2) on rent-splitting apps went viral; NCLC's 2026 comments report Flex charges a $5.99 subscription, a 0.5% processing fee on all rent and a 3% split fee on 
Commits naming the topic: none
Same run overlap: none


```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/keywords/volumes.json`
```
{
 "rows": [
  {
   "keyword": "fha loan limits 2027",
   "volume": 150,
   "volume_low": 150,
   "volume_high": 1500,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix (est. 150-1500/mo, NOT measured)",
   "autocomplete": {
    "completions": 5,
    "corroborates": true
   }
  },
  {
   "keyword": "fha loan limits",
   "volume": 500,
   "volume_low": 500,
   "volume_high": 5000,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix + broad completion set (est. 500-5000/mo, NOT measured)",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "fha loan limit by county",
   "volume": 250,
   "volume_low": 250,
   "volume_high": 2500,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix + broad completion set (est. 250-2500/mo, NOT measured)",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "fha loan limit 2027",
   "volume": 20,
   "volume_low": 20,
   "volume_high": 200,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 4 live autocomplete completions (est. 20-200/mo, NOT measured)",
   "autocomplete": {
    "completions": 4,
    "corroborates": true
   }
  },
  {
   "keyword": "fha loan limits by county",
   "volume": 250,
   "volume_low": 250,
   "volume_high": 2500,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix + broad completion set (est. 250-2500/mo, NOT measured)",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  }
 ],
 "notes": [
  "semrush unusable (no SEMRUSH_API_KEY)",
  "volume: no provider usable \u2014 autocomplete estimate only",
  "No tool volume for 5 phrases \u2014 autocomplete band (source=estimate, NOT measured)",
  "Autocomplete: 5/5 rows corroborated live"
 ]
}

```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/keywords/autocomplete.csv`
```
seed,suggestion,via
fha loan limit,what is fha loan limit 2026,question:what
fha loan limit,what is fha loan limit,question:what
fha loan limit,what is fha loan limit 2025,question:what
fha loan limit,what is fha loan limits in california,question:what
fha loan limit,what is fha loan limit in texas,question:what
fha loan limit,what is fha loan limit in riverside county,question:what
fha loan limit,what is the fha loan limit in arizona,question:what
fha loan limit,what is the fha loan limit in san bernardino county,question:what
fha loan limit,what is the fha loan limit in maricopa county,question:what
fha loan limit,what is the fha loan limit in los angeles county,question:what
fha loan limit,how fha loan limits work,question:how
fha loan limit,how fha loan limits are calculated,question:how
fha loan limit,how fha loan limits are determined,question:how
fha loan limit,how are fha loan limits established,question:how
fha loan limit,why fha loan limits so low,question:why
fha loan limit,why fha loan limits increase,question:why
fha loan limit,why fha loan limits are so high,question:why
fha loan limit,why were fha loan limits established,question:why
fha loan limit,what is the fha loan limit,question:why
fha loan limit,why fha loan limits 2018,question:why
fha loan limit,does fha loan limit include ufmip,question:is
fha loan limit,is there an fha loan limit,question:is
fha loan limit,what is fha mortgage limit,question:is
fha loan limit,does fha loan limit include down payment,question:does
fha loan limit,will fha loan limits increase in 2026,question:does
fha loan limit,will fha loan limits increase in 2025,question:does
fha loan limit,does the fha loan limit include the upfront mip,question:does
fha loan limit,does fha have loan limits,question:does
fha loan limit,when do fha loan limits change,question:does
fha loan limit,does fha loan have income limit,question:does
fha loan limit,can fha loan limits change,question:can
fha loan limit,can fha loan limits be lowered,question:can
fha loan limit,when will fha loan limits increase,question:can
fha loan limit,should fha loan limits increase,question:should
fha loan limit,should fha loan limits change,question:should
fha loan limit,should fha loan limits be raised,question:should
fha loan limit,should fha loan limits go up,question:should
fha loan limit,should fha loan limits,question:should
fha loan limit,should fha loan limits 2018,question:should
fha loan limit,when fha loan limits change,question:when
fha loan limit,when fha loan limits increase,question:when
fha loan limit,when fha loan limits 2024,question:when
fha loan limit,when fha loan limits are set,question:when
fha loan limit,when will 2026 fha loan limits be released,question:when
fha loan limit,where fha loan limits,question:where
fha loan limit,where fha loan limits 2024,question:where
fha loan limit,where fha loan limits are set,question:where
fha loan limit,where fha loan limits 2018,question:where
fha loan limit,which fha loan limits,question:which
fha loan limit,which fha loan limits 2024,question:which
fha loan limit,which fha loan limits 2018,question:which
fha loan limit,fha loan limit arizona,alphabet:a
fha loan limit,fha loan limit alameda county,alphabet:a
fha loan limit,fha loan limit az,alphabet:a
fha loan limit,fha loan limit alabama,alphabet:a
fha loan limit,fha loan limit ada county,alphabet:a
fha loan limit,fha loan limit atlanta ga,alphabet:a
fha loan limit,fha loan limit anne arundel county,alphabet:a
fha l
```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/conforming-loan-limit-2027-find-county.txt`
```
SOURCE src/data/guides.ts slug conforming-loan-limit-2027, section Find Your County Limit

"heading": "Find Your County Limit",
              "body": "While $855,400 is the nationwide baseline, FHFA says 2027 limits are higher than 2026 limits in all but 24 counties or county equivalents. Most counties use the $855,400 baseline, and counties with higher home values have limits between $855,400 and $1,283,100. Homebuyers must check the specific limit assigned to the county where the subject property is located rather than relying on national figures alone.\n\nTo identify your local lending threshold, consult the official county datasets provided on the [FHFA conforming loan limit page](https://www.fhfa.gov/data/conforming-loan-limit). The agency publishes comprehensive downloadable county lists, interactive mapping resources, a technical methodology addendum, and detailed administrative guidelines. These documents list every county and county equivalent by state.\n\nIn the highest-cost counties, limits reach the $1,283,100 ceiling. The baseline figures in our table are a floor for any county with a higher limit. For any county with an elevated limit, the maximum purchase price supported by a conforming loan will be higher than the baseline figures at every down payment level."
          },
          {
              "heading": "Does Waiting until January Help?",
              "body": "Waiting until January 2027 to finalize a mortgage transaction only benefits borrowers borrowing within a specific dollar window. Because the baseline limit increases from $832,750 in 2026 to $855,400 in 2027, the potential advantage applies exclusively to loan amounts between $832,750 and $855,400 in baseline counties. If your anticipated loan balance is below $832,750, the loan already meets conforming standards under 2026 rules. If your loan balance exceeds $855,400, the mortgage remains non-conforming regardless of the annual calendar change unless your county features a higher localized limit.\n\nEven for loans falling inside that $22,650 band, waiting until January does not guarantee conforming treatment without direct lender confirmation. FHFA states in its official documentation that conforming loan limits apply to mortgages acquired by Fannie Mae and Freddie Mac in the 2027 calendar year. The agency's public data pages tie the limits to the calendar year in which the loan is acquired and do not state a specific loan delivery rule or origination date rule.\n\nMortgage lenders establish their own pipeline policies regarding when they begin applying upcoming loan limits to newly originated applications. You must ask your lender directly which annual limit applies to your specific closing date."
          },
          {
              "heading": "What Changes If You Go Jumbo",
              "body": "A loan above the conforming limit in your county is a jumbo loan. Fannie Mae and Freddie Mac cannot acquire it under the 2027 limit, so each lender sets its own underwriting rules and terms for it.\n\nAsk each lender for its jumbo requirements and rates before you commit. To compare jumbo financing with conventional, government-insured and other options, read our breakdown of [types of mortgage loans](/guides/types-of-mortgage-loans/)."
          },
          {
              "heading": "Our Takeaway",
              "body": "If your total borrowed mortgage balance is $855,400 or less, your loan qualifies as conforming across all United States counties in 2027. 
```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/fha-calculator-limits-faq.txt`
```
SOURCE src/data/spokes-mortgage.ts slug fha-calculator, FAQ What are the FHA loan limits for 2024? and commonMistakes limits item

ve long-term than conventional PMI, especially if you have strong credit. Once you have 20% equity, conventional loans let you drop PMI — FHA does not unless you refinance.",
      },
      {
        question: "What are the FHA loan limits for 2024?",
        answer:
          "FHA loan limits vary by county. For 2024, the national floor is $498,257 for a single-family home in lower-cost areas. The ceiling in high-cost areas is $1,149,825. Check HUD's website for your specific county limit before shopping for a home.",
      },
      {
        question: "Can I refinance out of FHA to remove MIP?",
        answer:
          "Yes. Once you reach 20% equity, you can refinance into a conventional loan and eliminate MIP entirely. This is one of the most common strategies for FHA borrowers, especially after home values rise. Compare the cost of refinancing against the ongoing MIP savings to find your break-even. See our [refinance calculator](/mortgage/refinance-calculator/) for the analysis.",
      },
      {
        question: "Is an FHA loan better than a conventional loan for first-tim
```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/research/links/fha-vs-conventional-loan-limits-section.txt`
```
SOURCE src/data/comparisons.ts slug fha-vs-conventional-loan, section Loan Limits and Which Loan Fits Your Situation

heading: "Loan Limits and Which Loan Fits Your Situation",
        content:
          "Conventional loans allow larger balances than FHA loans in most areas. For 2025, the baseline conforming limit is $806,500, rising to $1,209,750 in high-cost markets.\n\nThe FHA base limit is lower at $524,225, though it also reaches $1,209,750 in high-cost areas.\n\nA non-obvious decision rule helps here. If you plan to reach 20% equity within a few years, conventional often wins because you can shed PMI. If you need to buy now with limited credit or cash, FHA gets you in the door faster. Compare it with a [VA loan vs conventional loan](/compare/va-loan-vs-conventional-loan/) if you have served.",
      },
    ],
    faqs: [
      {
        question: "Is an FHA loan or conventional loan better?",
        answer:
          "It depends on your credit and down payment. FHA is better for scores under 620 or small down payments. Conventional is better for strong-credit buyers who want to cancel mortgage insurance later.",
      },
      {
        question: "Can you cancel mortgage insurance on an FHA loan?",
        answer:
          "Usually no if you put down less than 10%. On most FHA loans, MIP lasts the life of the loan. To remove it, most borrowers refinance into a conventional loan after building 20% equity.",
      },
      {
        question: "What credit score do you need for a conventional loan in 2025?",
        answer:
          "Most lenders require a credit score of at least 620 for a conventional loan. A higher score often earns a lower interest rate and a smaller mortgage insurance premium.",
      },
      {
        question: "How much down payment do you need for an FHA loan?",
        answer:
          "You need 3.5% down with a credit score of 580 or higher. If your score falls between 500 and 579, you must put down at least 10% to qualify.",
      },
      {
        question: "What is the 2025 conforming loan limit for conventional loans?",
        answer:
          "The 2025 baseline conforming loan limit is $806,500 for a one-unit home. In high-cost areas, the limit rises to $1,209,750, which is 150% of the baseline.",
      },
      {
        question: "Does an FHA loan cost more than a conventional loan?",
        answer:
          "It often costs more over time because of lasting mortgage insurance. FHA MIP does not cancel on low-down-payment loans, while conventional PMI ends at 78% loan-to-value.",
      },
    ],
    sources: [
      { label: "HUD / FHA — Single Family Housing Policy Handbook 4000.1", url: "https://www.hud.gov/program_offices/housing/sfh/handbook_4000-1" },
      { label: "CFPB — Cancelling private mortgage insurance (PMI)", url: "https://www.consumerfinance.gov/ask-cfpb/how-can-i-cancel-my-private-mortgage-insurance-pmi-en-202/" },
      { label: "FHFA — Conforming Loan Limit Values for 2025", url: "https://www.fhfa.gov/news/news-release/fhfa-announces-conforming-loan-limit-values-for-2025" },
    ],
    relatedComparisons: ["va-loan-vs-conventional-loan", "15-year-vs-30-year-mortgage", "fixed-vs-arm-mortgage", "fha-loan-vs-va-loan", "construction-loan-vs-traditional-mortgage"],
    calculatorLinks: [
      { label: "Mortgage Payment Calculator", href: "/mortgage/" },
      { label: "Net Worth Tracker", href: "/net-worth/" },
      { label: "Budget Planner", href: "/budget/" },
    ],
  },

 
```
### `reports/mindmap-pass/runs/2026-12-05-xtrends/evidence/fha-loan-limits-2027/cases.json`
```
{
  "schemaVersion": 1,
  "query": "What is the FHA loan limit in my county for 2027, and what happens if the home I want costs more than it? [PAA unread - DataForSEO unavailable; ac 47/47 on-topic question completions (7 'what is the limit in <place>', 2 'does it include UFMIP/down payment'); dominant pattern = figure]",
  "searchQuery": "What is the FHA loan limit in my county for 2027, and what happens if the home I want costs more than it?",
  "contextQueries": [],
  "publisher": "www.themodernwallet.com",
  "bankSha256": "844e3387ef4c23f3bd1907dd3f62af8592ee2341f93d4842edd1c49687c262b4",
  "experienceSha256": "f434b01c0528011425795dd52369f64413f6794de89191130c700c632f9ca90a",
  "localExperience": "Read .claude/commands/_experience.md as internal permission context; its named client examples are private and superseded by the local anonymity rule.",
  "experienceCatalog": {
    "path": ".claude/commands/_experience-catalog.json",
    "sha256": "c30a58024d315337815abe52a4065e486d1c0b95869c03ecd91cd934ad743ac6",
    "recordsSearched": 95
  },
  "candidates": [
    {
      "record": {
        "id": "app-auto-loan-calculator",
        "publicDescription": "Auto Loan Calculator",
        "relationship": "Owned apps",
        "topic": "Vehicle-finance calculations",
        "workSummary": "Loan-payment widget and ChatGPT integration.",
        "possibleUses": "Reusable implementation experience in app interfaces, tool integration and the specific calculation or workflow.",
        "evidenceStatus": "Local application project",
        "limits": "Local files establish a project, not current app-store approval, distribution or measured user outcomes. Inspect the current implementation before using claims from old prototype READMEs.",
        "outcomeLeads": [],
        "privateTestimonialRecords": 0,
        "verification": "Discovery material. Inspect the supporting record or establish the finding during this run before claiming an outcome. A possible use is not a fact."
      },
      "topicMatches": [
        "loan"
      ],
      "matchSources": {
        "question": [
          "loan"
        ],
        "context": []
      },
      "attribution": "Use the anonymous public description for clients. Verify the specific claim and its basis before adding it to writer facts; a discovered project is not an observed outcome or product test."
    },
    {
      "record": {
        "id": "example-063",
        "publicDescription": "A fractional-loan investment business",
        "relationship": "Client projects",
        "topic": "Financial services",
        "workSummary": "Approved record identifies a finance-sector engagement; detailed deliverables are not specified.",
        "possibleUses": "Finance-sector implementation experience, only at the supported level of detail.",
        "evidenceStatus": "Existing approved engagement or testimonial",
        "limits": "Approved description and exact quotes only. Do not add new measurements, dates, performance results or a current operating scale.",
        "outcomeLeads": [],
        "privateTestimonialRecords": 0,
        "verification": "Discovery material. Inspect the supporting record or establish the finding during this run before claiming an outcome. A possible use is not a fact."
      },
      "topicMatches": [
        "loan"
      ],
      "matchSources": {
        "question": [
          "loan"
        ],
        "context": []
      },
      "attribution": "Use the anonymous public descr
```
