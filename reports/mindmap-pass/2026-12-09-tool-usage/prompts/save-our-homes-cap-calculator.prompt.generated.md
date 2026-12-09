# Approved Page Assignment: `/save-our-homes-cap-calculator/` (`save-our-homes-cap-calculator`)
- **Action ID:** `A5` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** Save Our Homes Cap Calculator for Florida Homestead Assessments
- **Page Type / Format / Medium:** tool | calculator | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What will my assessed value do each year under the Save Our Homes cap, and what happens if I move? [verb-only - no PAA, no completions; persona job from florida-amendment-3-calculator, autocomplete corroborated on 'save our homes calculator']
- **Working Answer (Col 11):** Your assessed value rises by the lower of 3% or the prior-year CPI change (2.7% for 2026), never above just value, so after 5 years a $250,000 assessment on a $400,000 home growing 6% a year is about $285,600 against a $535,300 just value, a gap that saves about $4,244 a year at 17 mills; a sale resets it to just value and a move within 3 years can port up to $500,000 of the gap (modeled, with the cap and just-value growth stated as assumptions).
- **Answer Placement (Col 12):** section 1: the calculator result and worked example directly under the H1

## Demand & Differentiation Context
- **Problem / Gap:** Seed florida-amendment-3-calculator (31 people, 32 uses, 84 views; persona 58-year-old Florida retiree, $60,000 mobile home, 17.2 mills; walked with no friction). After 'what will Amendment 3 save me' her next job is 'what will my assessed value do each year under the Save Our Homes cap, and what happens if I move?'. lookup: no match (coverage_lookup saved research/coverage-lookup.txt: no possible home for save our homes cap; /florida-amendment-3-calculator/ = Amendment 3 exemption savings, /guides/property-tax-appeal = contest assessment; different reader job). Demand (SEMRUSH 2026-12-09, us): save our homes calculator 720/mo KD 39 CPC $1.46; save our homes cap 70 KD 31; no tool volume for 'save our homes cap calculator' (autocomplete est. 0-25, NOT measured).
- **Keyword Evidence:** "Primary: 'save our homes calculator' 720/mo KD 39 CPC $1.46 (SEMRUSH, us, 2026-12-09); supporting 'save our homes cap' 70 KD 31; 'save our homes cap calculator' and 'florida homestead assessment cap calculator' have no tool volume (autocomplete est. 0-25, NOT measured). Provider: volume=semrush, kd=semrush; DataForSEO fallback not needed."
- **Why New Page / Angle:** Closest existing: /florida-amendment-3-calculator/ (Amendment 3 exemption savings, same seed reader, different job: it prices the new exemption, not assessed-value growth or moving), /guides/property-tax-appeal (contest your value), /compare/fixed-vs-arm-mortgage (irrelevant keyword match). coverage_lookup.py found no possible home; checked commits: none touch 'save our homes'. Independent duplicate decision: net-new at CHART-REVIEW.
- **Intent-Based Our Takeaway:** "Conditional: if you stay in the home, the cap keeps assessed value below just value by the lower of 3% or CPI each year, so the benefit grows while market prices outrun the cap; if you sell, it resets, and a move to another Florida homestead within 3 years can carry up to $500,000 of the gap. It changes if CPI is below 3% (smaller increases) or if just value falls below assessed value (assessed drops to just value). Based on our internal modeling, not a guarantee; the reader's county property appraiser sets the actual figures."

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
  - Former U.S. Army Captain (Military Intelligence, 35D, 2009-2020): Horn of Africa political/economic/threat intelligence; trained 50+ Ugandan and 20+ Tanzanian military officers for Somalia and DRC deployments
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/save-our-homes-cap-calculator/" --note "<fresh 2-sentence quote>"`.

## Matched Portfolio & Niche Operator Benchmarks (Verified Reference Context — Use in Section 1–3 Analysis)
```json
[
  {
    "id": "fleet-hoa-per-door-governance",
    "benchmark": "Working with HOA and condo boards across the U.S., software minimum monthly platform fees ($100-$300/month floors) punish self-managed associations under 40-50 doors ($3-$7/door/month), whereas 150+ door communities care far more about automated ACH collection, architectural tracking, and clean treasurer handoffs than per-door sticker price.",
    "counterexampleCondition": "Under 25-unit associations with <20 monthly transactions often spend less staying on bank ACH + spreadsheet reserves than adopting enterprise HOA suites."
  }
]
```

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/tax-resolution/back-taxes-impact-calculator",
    "title": "Back Taxes Impact Calculator: What Happens to Your Life",
    "placementInstruction": "Link and call out `/tax-resolution/back-taxes-impact-calculator` (Back Taxes Impact Calculator: What Happens to Your Life) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/retirement/retirement-income-calculator",
    "title": "Retirement Income Calculator: How Long Will Your Savings Last?",
    "placementInstruction": "Link and call out `/retirement/retirement-income-calculator` (Retirement Income Calculator: How Long Will Your Savings Last?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/freelance-rate/1099-vs-w2-calculator",
    "title": "1099 vs W-2: What Contract Rate Matches a Salary?",
    "placementInstruction": "Link and call out `/freelance-rate/1099-vs-w2-calculator` (1099 vs W-2: What Contract Rate Matches a Salary?) prominently near your top-half scenario table so readers can test their own numbers."
  }
]
```

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
  {
    "id": "group-medical-practices",
    "publicDescription": "Over 7 small medical practices (independent doctor's offices, with over 10 years of experience working with doctors)",
    "relationship": "Unnamed client groups",
    "topic": "Medical practice operations, office optimization, patient intake, billing & healthcare policy impact",
    "workSummary": "Owner-supplied experience (2026-11-25): over 10 years working with doctors and over 7 small medical practices on internal office optimizations, front-desk and patient-intake workflows, eligibility and documentation bottlenecks, scheduling, billing coordination, and small-practice operations.",
    "possibleUses": "Operational, financial, and administrative commentary on how Medicaid/Medicare rules, work requirements, insurance verification, prior authorization, coverage churn, patient intake, and healthcare-finance policy changes affect small doctor's offices, staff workload, cash flow, and patients, plus practical preparation steps for both practices and patients.",
    "limits": "Keep all medical practices and doctors strictly anonymous (never invent clinic names, patient outcomes, or unstated dollar or percentage figures). Restrict commentary to operational, administrative, financial, and workflow impacts; never give clinical or medical advice or claim to have tested medical treatments, clinics, or drugs.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with over 7 small medical practices (independent doctor's offices, with over 10 years of experience working with doctors), we saw this exact workflow bottleneck around medical practice operations, office optimization, patient intake, billing & healthcare policy impact...\" or \"As we saw working with over 7 small medical practices (independent doctor's offices, with over 10 years of experience working with doctors), a tool like this fits best when...\"",
    "outcomeLeads": []
  },
  {
    "id": "group-smb-founders",
    "publicDescription": "Over 50 small business founders and operators across medical, legal, finance, hospitality, real estate, retail, and tech",
    "relationship": "Unnamed client groups",
    "topic": "Small business founder finance, investing, cash-flow tradeoffs, bandwidth & career-stage patterns",
    "workSummary": "Owner-supplied experience (2026-11-25): direct operational, automation, and advisory work with over 50 small business founders and operators across independent doctor's offices, law firms, finance and lending firms, hospitality, construction/HOA boards, wellness/retail, multi-business executives, and tech/gaming companies.",
    "possibleUses": "Wide-and-deep personal-finance, investing, dividend stocks vs S&P 500 index fund, ETF, tax-drag, retirement, cash-flow, and tool-selection commentary comparing how different business types (such as time-poor high-bracket doctors and lawyers vs. seasonal/lumpy-cash-flow owners vs. multi-business executives) and career/age stages (accumulation-phase founders vs. exit-minded or near-retiree owners) weigh simplicity, cash yield, concentration risk, and total return.",
    "limits": "Keep all clients and founders strictly anonymous (never invent client names, fake survey percentages, or unstated portfolio returns). Frame patterns as qualitative operator observations paired with transparent educational math, never individualized investment, tax, or legal advice.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with over 50 small business founders and operators across medical, legal, finance, hospitality, real estate, retail, and tech, we saw this exact workflow bottleneck around small business founder finance, investing, cash-flow tradeoffs, bandwidth & career-stage patterns...\" or \"As we saw working with over 50 small business founders and operators across medical, legal, finance, hospitality, real estate, retail, and tech, a tool like this fits best when...\"",
    "outcomeLeads": []
  },
  {
    "id": "example-035",
    "publicDescription": "A merchant-cash-advance investment business",
    "relationship": "Client projects",
    "topic": "Finance operations",
    "workSummary": "Accounting engine for merchant-cash-advance data: uploads, validation, journal entries and QuickBooks export. Signed project agreements and sign-off folders are present.",
    "possibleUses": "Keeping accounting calculations predictable; converting different vendors’ files into consistent QuickBooks entries, with checks and a record of each step.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A merchant-cash-advance investment business, we saw this exact workflow bottleneck around finance operations...\" or \"As we saw working with A merchant-cash-advance investment business, a tool like this fits best when...\"",
    "outcomeLeads": []
  }
]
```

## Mandatory 5-Signal Internal Proof Precheck Contract (Enforced on Round-1 `precheck-drafts`)
1. **Paragraph-1 Concrete Numeric Hook WITH Unit (`P1_CONCRETE_NUMBER_RE`):** `introText[0]` (and BOTH `summary` <= 160 chars AND the opening `<p>` of `body_html` when splicing `data/explainers/<slug>.json`) MUST include at least one concrete verified number + unit (`$`, `%`, `days`, `months`, `years`, `hours`, `GB`, `tok/s`, `4B/8B parameter`, etc.; bare statute citations like `10 U.S.C. 2890`, bare unitless scores, and calendar years `19xx`/`20xx` do NOT count).
2. **Top-Half (`<= 45%` offset, `< 40%` target) `>= 160` Word (`180–240` target; `>= 180` on `/companies/*`) 3-Scenario Comparison Model:** Place a 3-scenario internal cost, workload, specification, procurement, or travel-advisory model + structured `table` in Section 1, 2, or 3 grounded 100% in verified primary `SOURCE` facts (zero fabricated hands-on tests).
3. **Explicit Walk-Away Counterexample (`COUNTEREXAMPLE_RE`):** Include `"When to walk away (counterexample): Walk away if..."` / `"Skip <option> if/when..."` / `"when not to use"` / `"what would change our answer"` inside the top-half scenario breakdown.
4. **Matched Site Calculator Link & Wired *Publisher's Take*:** Link any matched site calculator prominently near the scenario table, and on non-medical sites include + register a fresh 2-sentence (`>= 18` words) *Publisher's Take* (`register-reviewer-note`).
5. **Forbidden Loopholes & Excuses:** NEVER emit standalone generic company/doc-reading taglines (`tagline-only-proof`) and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, `"nothing to calculate"`, or `"records dated, sourced facts about one entity"` on guides, explainers, `/companies/*` profiles, or `/countries/*` safety guides.

## Approved Section Outline
1. **Save Our Homes Cap Calculator** — H1, one-sentence answer, and the calculator with inputs and the year-by-year assessed value result
2. **How We Modeled the Cap** — Top-half 180-240 word 3-scenario model (3.0%, 2.7%, 1.5% cap on a $250,000 assessment, $400,000 just value growing 6%) with table and walk-away counterexample (the cap stops mattering after a sale or when just value falls below assessed)
3. **How the Cap Is Set** — Statute 193.155(1)-(2): lower of 3% or prior-calendar-year CPI, never above just value; DOR table of recent caps (2020 to 2026) with the note that the 2027 cap is not known until BLS publishes calendar-2026 CPI
4. **What Resets Your Assessment** — Change of ownership resets to just value on the next Jan 1; improvements assessed at just value; sourced to 193.155(3),(4)
5. **Moving and Portability** — 193.155(8): up to $500,000 of the gap ports within 3 years; formulas for a costlier and a cheaper new home with worked examples
6. **Save Our Homes Questions** — FAQ from real PAA/autocomplete: does the cap lower my tax, is it 3% every year, what if I sell, how does portability work, does Amendment 3 change it
7. **Our Takeaway** — Conditional conclusion with evidence basis and what would change it

## Approved Internal Outbound Links
- {"source": "/save-our-homes-cap-calculator/", "target": "/florida-amendment-3-calculator/", "section": "What Resets Your Assessment / Questions", "anchor": "Florida Amendment 3 property tax calculator", "purpose": "price the new exemption alongside the cap", "inspection": {"path": "reports/mindmap-pass/2026-12-09-tool-usage/inspections/cross-links-fl3.txt", "sha256": "21634310197e4f577c65d68bdfb8cdc778b32ff52eece9dd1ce217028cd4a74d"}}
- {"source": "/save-our-homes-cap-calculator/", "target": "/guides/property-tax-appeal", "section": "Our Takeaway", "anchor": "how to appeal a property tax assessment", "purpose": "if the just value looks wrong, appeal it", "inspection": {"path": "reports/mindmap-pass/2026-12-09-tool-usage/inspections/guide-property-tax-appeal.txt", "sha256": "6c51fcbfb4840e96de48a9efe8ca22a93b443fb5a5cc9b7ec710f75375fcc536"}}

## Reviewer Guardrails (Must Respect)
- CR-1 (substantive): Replace the flip sentence in the A6 takeaway/answer with the real break-even (actual wins when annual home expenses divided by home square feet exceed $5, before the gross income limit, records burden and depreciation consequences), and carry the 3-scenario table and walk-away counterexample (income limit binds, employee, no records, or expenses under $5 per home sq ft) from the executed model, not from prose.
- CR-2 (substantive): WRITE must create a separate executable (for example home-office-model.py) with saved JSON output covering the three scenarios, an income-limit-binding case, a part-year simplified case (average monthly area) and the employee no-deduction case, wire it in evidence.json execution {command, code, inputs, output}, and Phase 4 AUDIT replays it. Do not reuse the Save Our Homes script as the A6 basis.
- CR-3 (substantive): Specify separate inputs for mortgage interest, real estate taxes, operating expenses (insurance, utilities, repairs, rent) and depreciation; apply the Pub 587 ordering with depreciation last; show carryover only for the actual method; say mortgage interest and taxes are not lost under the simplified method; compute part-year simplified area as the average monthly allowable area (Pub 587 Area Adjustment), not a flat months/12 factor; cite Pub 587 (2025) and re-check whether a 2026 edition exists before generation. The Rev. Proc. 2013-13 capture was discarded as binary, so cite it only as Pub 587 cites it.
- CR-5 (substantive): The rendered sentence must say interest on a mortgage or installment loan is usually charged on the unpaid balance (CFPB), so the APY and compounding lines describe accounts that add interest to the balance, and must keep 'check your loan agreement'; never 'No', 'never' or 'all loans'. Cite the CFPB pages by name beside the sentence. No math change; per-day and payoff figures unchanged.
- CR-6 (substantive): In WRITE, either capture the Amendment 3 joint resolution / Florida Constitution text (or the DOR or Division of Elections page) into sources/ and quote it, or limit the FAQ to what the site's existing page already attributes and say Save Our Homes rules are unchanged only as reported there; never merge the 10% to 5% non-homestead cap with the homestead cap. State portability as 'homestead exemption in any of the 3 immediately preceding years'. Label 2.7% as the last published (2026) cap used as an example assumption, never as the 2027 cap; bound or validate the custom cap input (the statute sets only a 3% ceiling); say the tool follows 193.155 as amended by ch. 2026-239 and excludes calamity, improvement, joint-owner and spouse-designation rules.
- CR-7 (substantive): Before writing, WRITE (or MAIN pre-write) runs python3 scripts/lib/serp.py read for 'save our homes calculator' and 'home office deduction calculator', saves the JSON under research/, uses real on-topic PAA for the FAQ specs and top answer, and records the verdict; if a read fails, record unread with the reason. Do not drop either row for this.
- CR-8 (substantive): Record at WRITE a per-route decision: these four are UI or template edits to existing calculator tools with no body-prose change, so the decision is an explicit N/A with reason, or the missing signals are additively backfilled via content_gen.py section. Bump the rendered updated date/dateModified on all four routes; scope A3/A4 strictly by slug (elder-care long-term-care-cost-calculator, probate timeline-calculator) and verify no other [category]/[slug] route gains the link or the id; keep title, meta, H1 and data-tool roots byte-identical.
- REQ-5 (requestCoverage): A6 plus L2 are the right deliverable and demand is measured, but the approved takeaway flip condition is wrong (CR-1), the reproducible model lacks the promised scenarios (CR-2), and income-limit inputs do not follow Pub 587 ordering (CR-3). The request is not narrowed; the plan needs these corrections carried into WRITE.
- CR-1: A6 takeaway flip condition 'if your office is under about 100 sq ft share of costs' is garbled and unsupported by the model or Pub 587.
- CR-2: The reproducible model does not cover what the A6 outline promises: only the 150 sq ft actual case and the 300 sq ft simplified cap exist; no 100/300 sq ft actual-method scenarios, no income-limit case, no part-year case.
- CR-3: A6 inputs lump mortgage interest and real estate taxes with operating expenses; Pub 587 treats them differently under the income limit and the simplified method.
- CR-4: A6 testingAndReview says the page 'says to confirm with a property appraiser or tax professional'; property appraiser belongs to A5, not a home office page.
- CR-5: A1 answer cell opens with 'No:' (does my mortgage compound daily), a universal negative the CFPB captures do not establish.
- CR-6: A5 plans an FAQ 'does Amendment 3 change it' and loose portability phrasing without a captured primary source or precise statutory wording.
- CR-7: Step 4.5/4.6 SERP and PAA reads were not run for the two create rows, so reader questions are verb-only and FAQs lack real PAA.
- CR-8: No recorded decision on the 5-Signal backfill rule or the updated-date bump for the four existing-page tool-fix rows.
- CR-9: L2 must confirm the self-employment-tax cross-links key also renders on /self-employment-tax/1099-tax-calculator/.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write-tu-b1-20261209",
  "route": "/save-our-homes-cap-calculator/",
  "readerQuestion": "What will my assessed value do each year under the Save Our Homes cap, and what happens if I move? [verb-only - no PAA, no completions; persona job from florida-amendment-3-calculator, autocomplete corroborated on 'save our homes calculator']",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/approval-manifest.json",
      "sha256": "5bc7cb98838acad63c12d6c84e4fef3873dc1274d8594874b875524cef958cda"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/chart-review.json",
      "sha256": "7affc793e7c86d792042544a0dad09db48f56e6c6072baf8f62df26faa90d92f"
    },
    "actionId": "A5"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Calculator directly under the H1 with a worked-example table above the fold",
    "reason": "Assessed value depends on the reader's own assessed value, just value, cap and move scenario, so adjustable inputs change the answer; a static table alone cannot price their home.",
    "readerInputs": [
      "Prior-year assessed value",
      "Current just value",
      "Just value growth",
      "Cap % (3.0 / 2.7 / custom)",
      "Millage",
      "Years",
      "Move: new home just value"
    ],
    "interaction": {
      "decision": "build",
      "reason": "These inputs change the projected gap and the portability result, which a fixed example cannot show for the reader's home."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "A corrected sentence or a number table needs no motion; results update as inputs change."
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers who have priced the Amendment 3 saving cannot see how far their assessed value will sit below just value, what that gap is worth in tax each year, or what a sale or a move does to it.",
  "finding": "At an example 2.7% cap, a $250,000 assessment and a $400,000 just value growing 6% a year, assessed value is $285,622 after 5 years against a $535,290 just value. That $249,668 gap is worth $4,244 a year at 17 mills. At the 3.0% statutory ceiling the gap is $245,472 ($4,173 a year); at a 1.5% cap it is $265,969 ($4,521 a year). Moving to a $750,000 home after year 5 would carry $249,668 of the gap under 193.155(8)(a), for a first-year assessed value of $500,332 instead of $750,000, if the owner qualifies; a sale without portability resets the assessment to just value.",
  "conditions": "Homestead exemption on the prior home as of Jan 1 of any of the 3 immediately preceding years; the cap is the reader's input (the 2027 cap is unknown until calendar-2026 CPI is reported, and 2.7% is the last DOR-published cap, used only as an example); 6% just-value growth and 17 mills are assumptions; assessed value never exceeds just value; exemptions and millage changes are not modeled; the tool follows Fla. Stat. 193.155 as it appears in the 2026 Florida Statutes (history note: amended by ch. 2026-239, first applying to the 2027 roll) and leaves out calamity, improvement, joint-owner and spouse-designation rules.",
  "whatWouldChange": "A sale or other change of ownership resets the assessment to just value; just value falling below the capped value lowers assessed value to just value; a flat market closes the gap (year 7 at a 3% cap on a $250,000 assessment with $300,000 flat just value); a 2027 cap below or above the 2.7% example changes the yearly gap; a $500,000 portability limit can reduce the carried amount.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-09-tool-usage/evidence/save-our-homes-cap-calculator/cases.json",
    "sha256": "65b4cc5884c1e58c8ec81f80e626f823812000d0e06f547243b008b829b30a08"
  },
  "caseDecisions": "cases.json returned only unrelated records (a merchant-cash-advance accounting build, a founder's marketing role, fitness equipment); none concerns property tax assessment, so no client or operator case is used and none is forced.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/brief.txt",
      "sha256": "fa8b478fe5b37ef7ddff5f2521bc41c5f44ddf3b60310533c47a46d11841bf5c"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/coverage-lookup.txt",
      "sha256": "0f0fbf8e5aa057e6fc0653fab9ab1afa6127e00d2494f002e4a8f497e419a470"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/keyword-volumes.json",
      "sha256": "0bdfa0cb7f18d15310f79aaefeb32f6540e2458402da6afef3e787bd0d92daa1"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/save-our-homes-model.py",
      "sha256": "fc068c0b4a8adb59baa69f3c2572fd3f337e72e4de3c46de2d200327791f6d20"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/save-our-homes-model.out.json",
      "sha256": "f7b4d91296196a9fa444bdefe1bcf18f6822f230560fe912ba3e5e81a3ad7172"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/sources/fl-193-155.txt",
      "sha256": "6d9e4e2a821d0d367a5e30ed22f084493c47d0f1b8bb94670376aec7f36c64a4"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/sources/fl-dor-soh-pdf.txt",
      "sha256": "86b2fe4f1d852cbc069be9aae0b5830d4bab56829cc9b9feb8ed6b382d67e8a3"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/readiness.md",
      "sha256": "589bd99b9d26e7ec7b854a2827b4cc75dff29cff0c539436c82e1723fd06dcdb"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/serp-save-our-homes-calculator.json",
      "sha256": "a837e14e7061552a9a25aa183fe46c7f33f40dcf21a7d587668c3d1e879195e5"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "src/components/SaveOurHomesCalculator.tsx",
      "sha256": "bdbaf52f63d632126ae601f94aef050efa54d3474a5a717428df493335a252a1"
    },
    {
      "path": "src/lib/save-our-homes.ts",
      "sha256": "2bf532ea1cc4feb65062f118c19ce577d248b42750ea91326e5f30c6402be1c4"
    }
  ],
  "method": "Assessed value(year t) = min(assessed(t-1) x (1 + cap), just value(t)); just value(t) = just value(0) x (1 + growth)^t; tax saved = (just - assessed) x mills / 1,000. Portability per Fla. Stat. 193.155(8)(a) and (b) with the $500,000 limit.",
  "units": "USD of assessed or just value; USD of property tax per year; percent; mills (dollars per $1,000)",
  "limitations": "Modeled arithmetic from the statute and the Florida DOR table, not a forecast. Exemptions, improvements, calamity rules, joint-owner and spouse rules, millage changes and the 2027 cap are not modeled. A county property appraiser sets the real assessment and decides portability.",
  "counterexample": "The cap saves nothing after a sale (reset to just value); in a flat market with $300,000 just value and a $250,000 assessment at the 3% ceiling the gap closes in year 7; assessed value above just value is lowered to just value.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-09-tool-usage/evidence/save-our-homes-cap-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/evidence/save-our-homes-cap-calculator/model.py",
      "sha256": "b92e1a59d1f3d813848d1e52ce82b0770c11976c5083a2b66079d7511b673497"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/sources/fl-193-155.txt",
        "sha256": "6d9e4e2a821d0d367a5e30ed22f084493c47d0f1b8bb94670376aec7f36c64a4"
      },
      {
        "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/sources/fl-dor-soh-pdf.txt",
        "sha256": "86b2fe4f1d852cbc069be9aae0b5830d4bab56829cc9b9feb8ed6b382d67e8a3"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/evidence/save-our-homes-cap-calculator/output.json",
      "sha256": "a5f5ca85f4e3b59c9c9d0350e709250ab63a53bc26bfbd96f0354aa899592052"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Calculated by our script from Fla. Stat. 193.155 and the Florida DOR Save Our Homes table with stated assumptions; not a test, not a forecast, not individualized tax advice.",
    "publicMethod": "Formula, example inputs and assumptions shown on the page beside the model table and in the calculator; the code is src/lib/save-our-homes.ts.",
    "placement": "Section 1, top half of the page, directly under the calculator"
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "assumptions": {
    "sources": [
      "Fla. Stat. 193.155 (2026), http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0193/Sections/0193.155.html",
      "Florida DOR Save Our Homes table (revised January 2026), https://floridarevenue.com/property/Documents/SaveOurHomes.pdf"
    ],
    "example": {
      "assessed": 250000.0,
      "just": 400000.0,
      "growth": 0.06,
      "years": 5,
      "mills": 17.0
    },
    "capCeilingPct": 3.0,
    "dor2026CapPct": 2.7,
    "portabilityLimit": 500000,
    "notModeled": "exemptions, improvements, calamity rules, joint-owner and spouse rules, millage changes, the 2027 cap (unknown until calendar-2026 CPI is reported)"
  },
  "scenarios": [
    {
      "name": "3.0% cap (statutory maximum)",
      "capPct": 3.0,
      "rows": [
        {
          "year": 0,
          "just": 400000.0,
          "assessed": 250000.0,
          "gap": 150000.0,
          "taxSaved": 2550.0
        },
        {
          "year": 1,
          "just": 424000.0,
          "assessed": 257500.0,
          "gap": 166500.0,
          "taxSaved": 2830.5
        },
        {
          "year": 2,
          "just": 449440.0,
          "assessed": 265225.0,
          "gap": 184215.0,
          "taxSaved": 3131.66
        },
        {
          "year": 3,
          "just": 476406.4,
          "assessed": 273181.75,
          "gap": 203224.65,
          "taxSaved": 3454.82
        },
        {
          "year": 4,
          "just": 504990.78,
          "assessed": 281377.2,
          "gap": 223613.58,
          "taxSaved": 3801.43
        },
        {
          "year": 5,
          "just": 535290.23,
          "assessed": 289818.52,
          "gap": 245471.71,
          "taxSaved": 4173.02
        }
      ],
      "finalAssessed": 289818.52,
      "finalJust": 535290.23,
      "finalGap": 245471.71,
      "finalTaxSaved": 4173.02,
      "cumulativeTaxSaved": 17391.42
    },
    {
      "name": "2.7% cap (2026 DOR table)",
      "capPct": 2.7,
      "rows": [
        {
          "year": 0,
          "just": 400000.0,
          "assessed": 250000.0,
          "gap": 150000.0,
          "taxSaved": 2550.0
        },
        {
          "year": 1,
          "just": 424000.0,
          "assessed": 256750.0,
          "gap": 167250.0,
          "taxSaved": 2843.25
        },
        {
          "year": 2,
          "just": 449440.0,
          "assessed": 263682.25,
          "gap": 185757.75,
          "taxSaved": 3157.88
        },
        {
          "year": 3,
          "just": 476406.4,
          "assessed": 270801.67,
          "gap": 205604.73,
          "taxSaved": 3495.28
        },
        {
          "year": 4,
          "just": 504990.78,
          "assessed": 278113.32,
          "gap": 226877.47,
          "taxSaved": 3856.92
        },
        {
          "year": 5,
          "just": 535290.23,
          "assessed": 285622.38,
          "gap": 249667.86,
          "taxSaved": 4244.35
        }
      ],
      "finalAssessed": 285622.38,
      "finalJust": 535290.23,
      "finalGap": 249667.86,
      "finalTaxSaved": 4244.35,
      "cumulativeTaxSaved": 17597.68
    },
    {
      "name": "1.5% cap (illustrative low CPI)",
      "capPct": 1.5,
      "rows": [
        {
          "year": 0,
          "just": 400000.0,
          "assessed": 250000.0,
          "gap": 150000.0,
          "taxSaved": 2550.0
        },
        {
          "year": 1,
          "just": 424000.0,
          "assessed": 253750.0,
          "gap": 170250.0,
          "taxSaved": 2894.25
        },
        {
          "year": 2,
          "just": 449440.0,
          "assessed": 257556.25,
          "gap": 191883.75,
          "taxSaved": 3262.02
        },
        {
          "year": 3,
          "just": 476406.4,
          "assessed": 261419.59,
          "gap": 214986.81,
          "taxSaved": 3654.78
        },
        {
          "year": 4,
          "just": 504990.78,
          "assessed": 265340.89,
          "gap": 239649.9,
          "taxSaved": 4074.05
        },
        {
          "year": 5,
          "just": 535290.23,
          "assessed": 269321.0,
          "gap": 265969.23,
          "taxSaved": 4521.48
        }
      ],
      "finalAssessed": 269321.0,
      "finalJust": 535290.23,
      "finalGap": 265969.23,
      "finalTaxSaved": 4521.48,
      "cumulativeTaxSaved": 18406.57
    }
  ],
  "counterexamples": [
    {
      "name": "Flat market: just value stays $300,000, assessed $250,000, 3% cap",
      "catchUpYear": 7,
      "rows": [
        {
          "year": 0,
          "just": 300000.0,
          "assessed": 250000.0,
          "gap": 50000.0,
          "taxSaved": 850.0
        },
        {
          "year": 1,
          "just": 300000.0,
          "assessed": 257500.0,
          "gap": 42500.0,
          "taxSaved": 722.5
        },
        {
          "year": 2,
          "just": 300000.0,
          "assessed": 265225.0,
          "gap": 34775.0,
          "taxSaved": 591.17
        },
        {
          "year": 3,
          "just": 300000.0,
          "assessed": 273181.75,
          "gap": 26818.25,
          "taxSaved": 455.91
        },
        {
          "year": 4,
          "just": 300000.0,
          "assessed": 281377.2,
          "gap": 18622.8,
          "taxSaved": 316.59
        },
        {
          "year": 5,
          "just": 300000.0,
          "assessed": 289818.52,
          "gap": 10181.48,
          "taxSaved": 173.09
        },
        {
          "year": 6,
          "just": 300000.0,
          "assessed": 298513.07,
          "gap": 1486.93,
          "taxSaved": 25.28
        },
        {
          "year": 7,
          "just": 300000.0,
          "assessed": 300000.0,
          "gap": 0.0,
          "taxSaved": 0.0
        },
        {
          "year": 8,
          "just": 300000.0,
          "assessed": 300000.0,
          "gap": 0.0,
          "taxSaved": 0.0
        },
        {
          "year": 9,
          "just": 300000.0,
          "assessed": 300000.0,
          "gap": 0.0,
          "taxSaved": 0.0
        },
        {
          "year": 10,
          "just": 300000.0,
          "assessed": 300000.0,
          "gap": 0.0,
          "taxSaved": 0.0
        }
      ]
    },
    {
      "name": "Assessed above just value is lowered to just value (193.155(2))",
      "rows": [
        {
          "year": 0,
          "just": 200000.0,
          "assessed": 200000.0,
          "gap": 0.0,
          "taxSaved": 0.0
        },
        {
          "year": 1,
          "just": 200000.0,
          "assessed": 200000.0,
          "gap": 0.0,
          "taxSaved": 0.0
        },
        {
          "year": 2,
          "just": 200000.0,
          "assessed": 200000.0,
          "gap": 0.0,
          "taxSaved": 0.0
        },
        {
          "year": 3,
          "just": 200000.0,
          "assessed": 200000.0,
          "gap": 0.0,
          "taxSaved": 0.0
        }
      ]
    },
    {
      "name": "Sale or other change of ownership resets assessment to just value (193.155(3)); no portability: new assessed = new just",
      "exampleNewJust": 750000,
      "newAssessedWithoutPortability": 750000
    }
  ],
  "portability": [
    {
      "name": "Move up: prior just 600,000 / assessed 300,000 to a 750,000 home",
      "priorJust": 600000,
      "priorAssessed": 300000,
      "newJust": 750000,
      "newAssessed": 450000,
      "carried": 300000,
      "limitBinds": false
    },
    {
      "name": "Move down: prior just 600,000 / assessed 300,000 to a 450,000 home",
      "priorJust": 600000,
      "priorAssessed": 300000,
      "newJust": 450000,
      "newAssessed": 225000.0,
      "carried": 225000.0,
      "limitBinds": false
    },
    {
      "name": "Limit binds going up: prior just 2,000,000 / assessed 500,000 to a 2,500,000 home",
      "priorJust": 2000000,
      "priorAssessed": 500000,
      "newJust": 2500000,
      "newAssessed": 2000000,
      "carried": 500000,
      "limitBinds": true
    },
    {
      "name": "Limit binds going down: prior just 4,000,000 / assessed 500,000 to a 3,900,000 home",
      "priorJust": 4000000,
      "priorAssessed": 500000,
      "newJust": 3900000,
      "newAssessed": 3400000,
      "carried": 500000,
      "limitBinds": true
    },
    {
      "name": "After year 5 at 2.7%: move to a 750,000 home",
      "priorJust": 535290.23,
      "priorAssessed": 285622.38,
      "newJust": 750000,
      "newAssessed": 500332.15,
      "carried": 249667.85,
      "limitBinds": false,
      "yearlyTaxAt17Mills": 4244.35
    }
  ]
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-09-tool-usage/brief.txt`
```
# Tool-usage brief 2026-12-09 (themodernwallet.com, BASE_URL https://www.themodernwallet.com, data_days 62)

Caller: tool-usage-mindmap-auto (read .claude/commands/tool-usage-mindmap-auto.md for the chart rules). Run dir: reports/tool-usage-pass/2026-12-09/. Personas (read them): reports/tool-usage-pass/2026-12-09/personas/*.md. Chart output name: reports/mindmap-pass/2026-12-09-tool-usage.md (all 12 build-brief columns, `lookup:` on every create row, every picked tool present). Canonical job: 2026-12-09-tool-usage. Mindmap run dir: reports/mindmap-pass/2026-12-09-tool-usage/.

Picked tools (7): stock-capital-gains-tax-calculator, self-employment-tax, interest-per-day, net-worth, florida-amendment-3-calculator, elder-care, probate.
Walked, no friction (add line `Walked, no friction: <tool>` under the chart table): stock-capital-gains-tax-calculator, self-employment-tax, florida-amendment-3-calculator.
Monetization: every persona tool is `no-fit (no new row)` because book picks already ship; there are NO tool monetize rows this run.

## Rows to include (original intake, none to be cut)
1. TOOL FIX /interest-per-day/ (src/components/InterestPerDayCalculator.tsx). Persona: homeowner, $250,000 at 6.75%, sees "Effective annual yield (APY) 6.982%" and "What daily compounding adds over a year $581.00" and reads it as extra mortgage cost. Fix: explanation only, no math change. Add one short sentence under the compounding box saying mortgages and most installment loans accrue simple daily interest on the unpaid principal and do not compound daily, so for those the APY/compounding lines do not apply while the per-day and per-diem payoff figures do; savings accounts and credit cards are the ones that compound. Source the claim to CFPB (consumerfinance.gov) or the lender-disclosure wording the builder verifies; if no primary source supports the exact claim, soften to "check your loan agreement for how interest is calculated".
2. TOOL FIX /net-worth/ (src/components/NetWorthCalculator.tsx). Persona: 27-year-old renter with $32,000 student loans gets net worth -$29,200, "Liquid net worth -$35,200", "Debt-to-asset 343.3%" with no explanation. Fix: additive note under the stat row in the non-liquidFocus view: liquid net worth = cash + taxable investments minus ALL debts (retirement accounts, home, vehicles and other assets not counted); debt-to-asset = total debts / total assets; when net worth is below zero add one neutral sentence (debts exceed what you own; it changes as you pay down debt and build assets). No math change, no new numbers.
3. TOOL FIX (page template) elder-care /elder-care/long-term-care-cost-calculator/ and probate /probate/timeline-calculator/. Low-use (36 and 26 views, 2 people each). At 390px the tool root starts 1,669px and 1,123px down, so the first screen has no input. src/pages/[category]/[slug].astro already renders a `.skip-tool` link ("Skip to the checklist") for checklist pages. Add the same pattern, link text "Skip to the calculator", for ONLY these two routes (scope by calc.id/slug, not site-wide), anchoring to an id on the existing tool-section. Additive only; keep the data-tool root, title, meta, H1.
4. NEW TOOL, seed florida-amendment-3-calculator persona (58-year-old Florida retiree/homeowner; next job after "what will Amendment 3 save me" is "what will my assessed value do each year under the Save Our Homes cap, and what happens if I move?"): a Florida Save Our Homes cap / homestead assessment calculator (calculato
```
### `reports/mindmap-pass/2026-12-09-tool-usage/research/coverage-lookup.txt`
```
coverage_lookup: 6 candidate(s) vs 976 repo pages / 1008 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1533 past-chart lines

### /save-our-homes-cap-calculator  — row - · create new content
keyword: save our homes cap calculator florida
reader question (new page intent): What will my assessed value do each year under Save Our Homes
lookup terms: save home cap florida   format cues: calculator

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /compare/fixed-vs-arm-mortgage  [in sitemap · src/data/comparisons.ts · topic match 0.5 on save home]
    title: Fixed vs ARM Mortgage: Which Rate Will Save You More?
    desc:  Fixed vs ARM mortgage compared: rate stability, initial rates, long-term cost, and which loan type saves more for your situation.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-12-01-xtrends.md [table] | Existing page /compare/social-security-at-62-vs-70/ (exact slug) uses 'full retirement age', 'delayed retirement credits', 'age 62' but never mentions the new SSA terminology; readers will meet 'minimum/standard/maximu
- 2026-12-05-xtrends.md [table] | No page on the site answers FHA loan limits. Lens 1 direct intent plus news-driven (HUD no. 26-103, Dec 4, 2026). Cluster: fha loan limits 2027 / fha loan limit by county / does fha loan limit include ufmip (autocomple
- 2026-12-06-keyword-gap.md [table] | Direct-intent calculator gap (lookup: /compare/home-equity-loan-vs-personal-loan and /compare/heloc-vs-home-equity-loan are comparisons; /heloc-calculator/ models a variable line of credit (draw/repay), not a fixed-rat
- 2026-12-06-keyword-gap.md [table] | Direct-intent calculator gap (lookup: /guides/property-tax-appeal (reader goal: contest assessment) and /florida-amendment-3-calculator (Florida-only)). Cluster evidence: Primary: property tax calculator 14,800 (KD 12)
- 2026-12-09-autocomplete.md [table] | Lens 1 direct intent. 'hsa calculator' est. 50-500/mo (autocomplete estimate, NOT measured; no SEMRUSH/DataForSEO key in this run); 174 completions: hsa tax savings calculator (2025, 2026), hsa contribution calculator,
- 2026-12-09-autocomplete.md [table] | Lens 2 adjacent. 33 'paycheck calculator' completions name Texas, Florida, Tennessee, Nevada, Washington, Dallas, Houston, Austin, Jacksonville, Seattle (est. 500-5,000/mo each, autocomplete, NOT measured). lookup: /pa
Commits naming the topic: none
Same run overlap: none

### /home-office-deduction-calculator  — row - · create new content
keyword: home office deduction calculator
reader question (new page intent): How much can I deduct for my home office
lookup terms: home office deduction   format cues: calculator

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /guides/home-office-deduction  [in sitemap · src/data/guides-self-employed.ts · topic match 1.0 on home office deduction]
    title: Home Office Deduction: Rules, Methods, and Myths
    desc:  The home office deduction explained: the exclusive-use test, simplified vs actual method, why yours may be zero, and whether it really triggers an audit.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-09-09-cybercab.md [table] | 6 | **Lens 2 — the biggest head in the entire set, and the site's actual gig-ec
```
### `reports/mindmap-pass/2026-12-09-tool-usage/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "save our homes calculator",
   "volume": 720,
   "volume_low": 720,
   "volume_high": 720,
   "kd": "39",
   "cpc": "1.46",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "save our homes cap",
   "volume": 70,
   "volume_low": 70,
   "volume_high": 70,
   "kd": "31",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "home office deduction calculator",
   "volume": 480,
   "volume_low": 480,
   "volume_high": 480,
   "kd": "33",
   "cpc": "1.7",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "home office deduction",
   "volume": 5400,
   "volume_low": 5400,
   "volume_high": 5400,
   "kd": "77",
   "cpc": "0.62",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "simplified home office deduction calculator",
   "volume": 20,
   "volume_low": 20,
   "volume_high": 20,
   "kd": "0",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 2,
    "corroborates": true
   }
  },
  {
   "keyword": "does mortgage interest compound daily",
   "volume": 20,
   "volume_low": 20,
   "volume_high": 20,
   "kd": "0",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 8,
    "corroborates": true
   }
  },
  {
   "keyword": "liquid net worth",
   "volume": 2400,
   "volume_low": 2400,
   "volume_high": 2400,
   "kd": "43",
   "cpc": "9.63",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "save our homes cap calculator",
   "volume": 0,
   "volume_low": 0,
   "volume_high": 25,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 little or no live autocomplete signal (est. 0-25/mo, NOT measured)",
   "autocomplete": {
    "completions": 0,
    "corroborates": false
   }
  },
  {
   "keyword": "florida homestead assessment cap calculator",
   "volume": 0,
   "volume_low": 0,
   "volume_high": 25,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 little or no live autocomplete signal (est. 0-25/mo, NOT measured)",
   "autocomplete": {
    "completions": 0,
    "corroborates": false
   }
  }
 ],
 "notes": [
  "volume: using semrush (quality order semrush > dataforseo)",
  "semrush returned volume for 7/9 phrases",
  "kd: using semrush (quality order semrush > dataforseo)",
  "No tool volume for 2 phrases \u2014 autocomplete band (source=estimate, NOT measured)",
  "Autocomplete: 7/9 rows corroborated live"
 ]
}

```
### `reports/mindmap-pass/2026-12-09-tool-usage/research/save-our-homes-model.py`
```
# Deterministic example used in the Save Our Homes brief (modeled, not measured). Re-run: python3 save-our-homes-model.py
import json
out={}
for cap in (0.03,0.027,0.015):
    a=250000.0
    for y in range(1,6):
        a=min(a*(1+cap),400000*1.06**y)
    j=400000*1.06**5
    out[f"cap_{cap}"]={"assessed_y5":round(a),"just_y5":round(j),"gap":round(j-a),"tax_at_17_mills":round((j-a)*0.017)}
# portability (193.155(8)): prior just 600k, assessed 300k
out["portability_up"]={"new_just":750000,"new_assessed":750000-min(500000,600000-300000)}
out["portability_down"]={"new_just":450000,"new_assessed":450000/600000*300000}
# home office
out["home_office"]={"simplified_150sqft":150*5,"regular_10pct_of_24000":150/1500*24000,"simplified_cap_300sqft":300*5}
print(json.dumps(out,indent=1))

```
### `reports/mindmap-pass/2026-12-09-tool-usage/research/save-our-homes-model.out.json`
```
{
 "cap_0.03": {
  "assessed_y5": 289819,
  "just_y5": 535290,
  "gap": 245472,
  "tax_at_17_mills": 4173
 },
 "cap_0.027": {
  "assessed_y5": 285622,
  "just_y5": 535290,
  "gap": 249668,
  "tax_at_17_mills": 4244
 },
 "cap_0.015": {
  "assessed_y5": 269321,
  "just_y5": 535290,
  "gap": 265969,
  "tax_at_17_mills": 4521
 },
 "portability_up": {
  "new_just": 750000,
  "new_assessed": 450000
 },
 "portability_down": {
  "new_just": 450000,
  "new_assessed": 225000.0
 },
 "home_office": {
  "simplified_150sqft": 750,
  "regular_10pct_of_24000": 2400.0,
  "simplified_cap_300sqft": 1500
 }
}

```
### `reports/mindmap-pass/2026-12-09-tool-usage/research/sources/fl-193-155.txt`
```
SOURCE URL: http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0193/Sections/0193.155.html
RETRIEVED UTC: 2026-12-09T19:17:17.912624Z


Statutes & Constitution 
      :View Statutes 
    :
  Online Sunshine
Skip to Menu
 | 
Skip to Main Content
        December 9, 2026
Search Statutes:
2026 
2025 
2024 
2023 
2022 
2021 
2020 
2019 
2018 
2017 
2016 
2015 
2014 
2013 
2012 
2011 
2010 
2009 
2008 
2007 
2006 
2005 
2004 
2003 
2002 
2001 
2000 
1999 
1998 
1997 
		Search Terms:
Home
Senate
House
Citator
Statutes, Constitution,
& Laws of Florida
Florida Statutes
Search & Browse Download
Search Statutes
Search Tips
Florida Constitution
Laws of Florida
Legislative & Executive Branch Lobbyists
Information Center
Joint Legislative Committees & 
Other Entities
Joint Administrative Procedures Committee (JAPC)
Joint Committee on Public Counsel Oversight(JCPO)
Joint Legislative Auditing Committee (JLAC)
Joint Legislative Budget Commission (JLBC)
Joint Select Committee on Collective Bargaining (JSCB)
Public Service Commission Nominating Council (PSCNC)
 -->         
Office of Program Policy Analysis & Government Accountability (OPPAGA)
Auditor General
Commission on Ethics
Economic and Demographic Research (EDR)
Florida Historic Capitol
Florida Government Efficiency Task Force
Legislative Employment
Legistore
Links
 -->
  Select Year:  
2026 
2025 
2024 
2023 
2022 
2021 
2020 
2019 
2018 
2017 
2016 
2015 
2014 
2013 
2012 
2011 
2010 
2009 
2008 
2007 
2006 
2005 
2004 
2003 
2002 
2001 
2000 
1999 
1998 
1997 
The Florida Statutes
The 2026 Florida Statutes 
Title XIV
TAXATION AND FINANCE
Chapter 193
ASSESSMENTS
View Entire Chapter
F.S. 193.155
193.155 
Homestead assessments.
—
Homestead property shall be assessed at just value as of January 1, 1994. Property receiving the homestead exemption after January 1, 1994, shall be assessed at just value as of January 1 of the year in which the property receives the exemption unless the provisions of subsection (8) apply.
(1) 
Beginning in 1995, or the year following the year the property receives homestead exemption, whichever is later, the property shall be reassessed annually on January 1. Any change resulting from such reassessment shall not exceed the lower of the following:
(a) 
Three percent of the assessed value of the property for the prior year; or
(b) 
The percentage change in the Consumer Price Index for All Urban Consumers, U.S. City Average, all items 1967=100, or successor reports for the preceding calendar year as initially reported by the United States Department of Labor, Bureau of Labor Statistics.
(2) 
If the assessed value of the property as calculated under subsection (1) exceeds the just value, the assessed value of the property shall be lowered to the just value of the property.
(3)(a) 
Except as provided in this subsection or subsection (8), property assessed under this section shall be assessed at just value as of January 1 of the year following a change of ownership. Thereafter, the annual changes in the assessed value of the property are subject to the limitations in subsections (1) and (2). For the purpose of this section, a change of ownership means any sale, foreclosure, or transfer of legal title or beneficial title in equity to any person, except if any of the following apply:
1. 
Subsequent to the change or transfer, the same person is entitled to the homestead exemption as was previously entitled and:
a. 
The transfer of title is to co
```
### `reports/mindmap-pass/2026-12-09-tool-usage/research/sources/fl-dor-soh-pdf.txt`
```
SOURCE URL: https://floridarevenue.com/property/Documents/SaveOurHomes.pdf
RETRIEVED UTC: 2026-12-09T19:17:42Z

                                        SAVE OUR HOMES

As section 193.155(1), F.S., provides, beginning in 1995, or the year after the property receives
homestead exemption, an annual increase in assessment shall not exceed the lower of the following:
    a. Three percent of the assessed value of the property for the prior year; or
    b. The percentage change in the Consumer Price Index (CPI) for all urban consumers, U.S. city
        average, all items 1967 = 100 or successor reports* for the preceding calendar year as initially
        reported by the U.S. Department of Labor, Bureau of Labor Statistics.
The current successor report is the 1982 – 84 = 100 current series.
The CPI change amounts in the chart below are from the year prior to the year listed.
*The percentage changes are rounded to the nearest tenth of a percent. The income limitation
amounts are based on the unrounded CPI data.
                                Save Our Homes Annual Increase
             Year                         CPI Change*                          Cap*
             2026                             2.7%                             2.7%
             2025                             2.9%                             2.9%
             2024                             3.4%                             3.0%
             2023                             6.5%                             3.0%
             2022                             7.0%                             3.0%
             2021                             1.4%                             1.4%
             2020                             2.3%                             2.3%
             2019                             1.9%                             1.9%
             2018                             2.1%                             2.1%
             2017                             2.1%                             2.1%
             2016                             0.7%                             0.7%
             2015                             0.8%                             0.8%
             2014                             1.5%                             1.5%
             2013                             1.7%                             1.7%
             2012                             3.0%                             3.0%
             2011                             1.5%                             1.5%
             2010                             2.7%                             2.7%
             2009                             0.1%                             0.1%
             2008                             4.1%                             3.0%
             2007                             2.5%                             2.5%
             2006                             3.4%                             3.0%
             2005                             3.3%                             3.0%
             2004                             1.9%                             1.9%
             2003                             2.4%                             2.4%
             2002                             1.6%                             1.6%
             2001                             3.4%                             3.0%
             2000                             2.7%                             2.7%
             1999                             1.6%               
```
### `reports/mindmap-pass/2026-12-09-tool-usage/readiness.md`
```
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
- IRS Publication 587 (2025), irs-p587.txt: simplified method is $5 per square foot, area limited to 300 square feet (so $1,500 maximum); regular method business percentage = business area / whole home; deduc
```
