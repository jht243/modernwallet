# Approved Page Assignment: `/home-office-deduction-calculator/` (`home-office-deduction-calculator`)
- **Action ID:** `A6` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** Home Office Deduction Calculator: Simplified vs Actual Method
- **Page Type / Format / Medium:** tool | calculator | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** How much can I deduct for my home office, simplified or actual method? [verb-only - no PAA, no completions; persona job from self-employment-tax, autocomplete corroborated on 'home office deduction calculator']
- **Working Answer (Col 11):** The simplified method pays $5 per square foot up to 300 square feet (maximum $1,500); the actual-expense method pays your business percentage of home expenses, limited by the business's gross income: a 150 sq ft office in a 1,500 sq ft home with $24,000 of home expenses is $750 simplified versus $2,400 actual (modeled), and an employee gets neither.
- **Answer Placement (Col 12):** section 1: the calculator result and the method comparison directly under the H1

## Demand & Differentiation Context
- **Problem / Gap:** Seed self-employment-tax (68 people, 72 uses, 223 views; persona 33-year-old freelance UX designer, $95,000 profit; walked with no friction). After the set-aside number she asks what she can deduct. lookup: /guides/home-office-deduction (rules explainer: exclusive-use test, simplified vs actual, no calculator; reader goal = understand rules, not compute the number). Demand (SEMRUSH 2026-12-09, us): home office deduction calculator 480/mo KD 33 CPC $1.70; home office deduction 5,400 KD 77; simplified home office deduction calculator 20.
- **Keyword Evidence:** "Primary: 'home office deduction calculator' 480/mo KD 33 CPC $1.70 (SEMRUSH, us, 2026-12-09); supporting 'simplified home office deduction calculator' 20 KD 0; head term 'home office deduction' 5,400 KD 77 is owned by the guide /guides/home-office-deduction and the IRS. Provider volume=semrush, kd=semrush."
- **Why New Page / Angle:** Closest existing: /guides/home-office-deduction (rules, exclusive-use test, myths; no calculator; reader goal = understand rules). Different job: compute and compare methods. Checked commits: none add a home office calculator. coverage_lookup.py lists only that guide. Independent duplicate decision: net-new at CHART-REVIEW; the guide stays and links to the tool.
- **Intent-Based Our Takeaway:** "Conditional: the simplified method is fastest and capped at $1,500; the actual method wins when your office share and home expenses are high (e.g. 10% of $24,000 = $2,400) but needs records and is limited by business income, and depreciation has sale consequences not modeled here. It flips if your office is under about 100 sq ft share of costs, if income limits the deduction, or if you are an employee. Based on our internal modeling of IRS rules, not tax advice."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/home-office-deduction-calculator/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/investing/how-much-can-i-withdraw-calculator",
    "title": "How Much Can I Withdraw in Retirement?",
    "placementInstruction": "Link and call out `/investing/how-much-can-i-withdraw-calculator` (How Much Can I Withdraw in Retirement?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/mortgage/home-affordability-calculator",
    "title": "Home Affordability Calculator: How Much House Can I Afford?",
    "placementInstruction": "Link and call out `/mortgage/home-affordability-calculator` (Home Affordability Calculator: How Much House Can I Afford?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/self-employment-tax/1099-tax-calculator",
    "title": "1099 Tax Calculator: Self-Employment and Income Tax",
    "placementInstruction": "Link and call out `/self-employment-tax/1099-tax-calculator` (1099 Tax Calculator: Self-Employment and Income Tax) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-049",
    "publicDescription": "An investor-rights law firm producing legal alerts",
    "relationship": "Client projects",
    "topic": "Legal publishing",
    "workSummary": "An investor-alert writing prototype using the firm’s existing articles, a style guide and a saved example draft.",
    "possibleUses": "News-to-alert drafting in a lawyer’s own voice and grounding new writing in an existing corpus.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with an investor-rights law firm producing legal alerts, we saw this exact workflow bottleneck around legal publishing...\" or \"As we saw working with an investor-rights law firm producing legal alerts, a tool like this fits best when...\"",
    "outcomeLeads": []
  },
  {
    "id": "example-057",
    "publicDescription": "A gaming platform with a recorded history of 60,000 daily players",
    "relationship": "Client projects",
    "topic": "Gaming operations",
    "workSummary": "Existing records describe a gaming platform supporting 60,000 daily players and seven custom games. This is a historical figure, not a current operating claim.",
    "possibleUses": "Game-platform operation, player onboarding, rewards and engagement.",
    "limits": "Approved description and exact quotes only. Do not add new measurements, dates, performance results or a current operating scale.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A gaming platform with a recorded history of 60,000 daily players, we saw this exact workflow bottleneck around gaming operations...\" or \"As we saw working with A gaming platform with a recorded history of 60,000 daily players, a tool like this fits best when...\"",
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
1. **Home Office Deduction Calculator** — H1, one-sentence answer, calculator, two-method result
2. **How We Modeled the Two Methods** — Top-half 180-240 word 3-scenario model (100, 150 and 300 sq ft offices in a 1,500 sq ft home with $24,000 of home expenses) with table and walk-away counterexample (skip actual method when the income limit binds or records are not kept; employees get no deduction)
3. **Simplified Method Rules** — $5 per sq ft, 300 sq ft cap, $1,500 max, part-year averaging, no carryover; Pub 587 and Rev. Proc. 2013-13
4. **Actual Expense Method Rules** — Business percentage, indirect vs direct expenses, depreciation, gross income limit, carryover; Pub 587
5. **Who Can Not Claim It** — Employees, no regular and exclusive use; link to the guide for the test
6. **Home Office Deduction Questions** — FAQ from autocomplete/PAA: simplified vs actual, does it trigger an audit, can renters claim it
7. **Our Takeaway** — Conditional recommendation with evidence basis and what flips it

## Approved Internal Outbound Links
- {"source": "/home-office-deduction-calculator/", "target": "/guides/home-office-deduction", "section": "Who Can Not Claim It", "anchor": "home office deduction rules and the exclusive-use test", "purpose": "verify the exclusive-use test before claiming", "inspection": {"path": "reports/mindmap-pass/2026-12-09-tool-usage/inspections/guide-home-office-deduction.txt", "sha256": "6825a9bb05621711022ddbfb935bc4316b7cd98e67966c14e87cce5df6d9a4c9"}}
- {"source": "/home-office-deduction-calculator/", "target": "/self-employment-tax/", "section": "Our Takeaway", "anchor": "self-employment tax calculator", "purpose": "see how the deduction changes what you set aside", "inspection": {"path": "reports/mindmap-pass/2026-12-09-tool-usage/inspections/cross-links-se.txt", "sha256": "52f94292cb5c2d048e804df6e9d475a03999806375b14f041775290f3b561f69"}}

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
  "route": "/home-office-deduction-calculator/",
  "readerQuestion": "How much can I deduct for my home office, simplified or actual method? [verb-only - no PAA, no completions; persona job from self-employment-tax, autocomplete corroborated on 'home office deduction calculator']",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/approval-manifest.json",
      "sha256": "5bc7cb98838acad63c12d6c84e4fef3873dc1274d8594874b875524cef958cda"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/chart-review.json",
      "sha256": "7affc793e7c86d792042544a0dad09db48f56e6c6072baf8f62df26faa90d92f"
    },
    "actionId": "A6"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Calculator directly under the H1 with a two-method comparison table in the result",
    "reason": "The better method depends on the reader's office share, home expenses and business income, so adjustable inputs change which method wins; a fixed table cannot.",
    "readerInputs": [
      "Office sq ft",
      "Home sq ft",
      "Months used",
      "Annual home expenses",
      "Business gross income",
      "Other business expenses",
      "Employee or self-employed"
    ],
    "interaction": {
      "decision": "build",
      "reason": "Inputs flip which method is larger and whether the income limit binds, which only a live calculation shows."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "A corrected sentence or a number table needs no motion; results update as inputs change."
    }
  },
  "basis": "modeled",
  "decisionGap": "Freelancers and small-business owners who know the home office rules cannot tell which method pays more for their own office share, home costs and business income, or what the gross income limit does to each method.",
  "finding": "For a 150 sq ft office in a 1,500 sq ft home with $24,000 of yearly mortgage interest, real estate taxes and operating expenses, the simplified method deducts $750 and the actual-expense method deducts $2,400 (a 10% business share). A 100 sq ft office gets $500 against $1,600 and a 300 sq ft office gets $1,500 against $4,800. The actual-expense method pays more when yearly expenses per home square foot exceed $5, before the income limit, records burden and depreciation consequences: with $6,000 of expenses ($4.00 per sq ft) the 150 sq ft case flips to $750 simplified against $600 actual. If you itemize, mortgage interest and real estate taxes are already deductible on Schedule A, so the added deduction from the actual method is $800 in the 150 sq ft case, against $750 simplified. Used 7 months, the 150 sq ft simplified deduction is $437.50 (average monthly area of 87.5 sq ft). An employee gets no deduction.",
  "conditions": "Space used regularly and exclusively for a qualifying business use as the principal place of business; self-employed (Schedule C) filer; expenses assumed even across the year for part-year use; the income limit is gross income from the business use of the home minus business expenses unrelated to the home; depreciation is entered by the reader and applied last; cited to IRS Publication 587 (2025), the edition on irs.gov on 2026-12-09, and Rev. Proc. 2013-13 only as Pub. 587 cites it.",
  "whatWouldChange": "Expenses under $5 per home square foot (for an office of 300 sq ft or less) favor the simplified method; an employee has no deduction; a business-income limit caps both methods and only the actual method carries the unallowed amount forward; depreciation taken under the actual method has sale consequences not modeled here; a 2026 edition of Publication 587 with different rules would change the page.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-09-tool-usage/evidence/home-office-deduction-calculator/cases.json",
    "sha256": "0279e4f57687822425c0a95f5f28415d150c26a600fd7cb1a3b284382390ff26"
  },
  "caseDecisions": "cases.json returned only unrelated records (a DIY repair guide and the independent medical-practice operations group); neither concerns the home office deduction, so no client or operator case is used and none is forced.",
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
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/save-our-homes-model.out.json",
      "sha256": "f7b4d91296196a9fa444bdefe1bcf18f6822f230560fe912ba3e5e81a3ad7172"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/sources/irs-p587.txt",
      "sha256": "fce46009930a1682a5d30ef5ed082725d3de7b0b820b5a855639ecf0e276d31c"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/readiness.md",
      "sha256": "589bd99b9d26e7ec7b854a2827b4cc75dff29cff0c539436c82e1723fd06dcdb"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/serp-home-office-deduction-calculator.json",
      "sha256": "3c3683f20246af20fc5ebed73a8c09a1f5318357be45027348acc706f34f6895"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "src/components/HomeOfficeDeductionCalculator.tsx",
      "sha256": "269aab7ae5a84b535a2aec1d59c17a8047fe44d36f7b87f8de6cd3b2d94ff840"
    },
    {
      "path": "src/lib/home-office.ts",
      "sha256": "5d5a0962a43f4bfb849240a31ddd169bb94ea97fc290db29aa7d149ad6ce64d3"
    }
  ],
  "method": "Simplified = min($5 x average monthly allowable area (each month's area capped at 300 sq ft, summed, divided by 12), gross income minus unrelated business expenses). Actual = business share (office / home) x months used / 12 x (mortgage interest + real estate taxes) with no income limit, plus business share x operating expenses, then depreciation last, the latter two together limited to gross income - unrelated business expenses - business share of mortgage interest and taxes; unallowed amounts carry over. Employee = 0.",
  "units": "USD per year; square feet; percent; USD per home square foot",
  "limitations": "Modeled arithmetic from Publication 587, not tax advice. The regular-and-exclusive-use test, daycare rules, qualified joint ventures, shared space, more than one home, depreciation calculation and recapture on sale, state rules and the effect on income and self-employment tax are not modeled.",
  "counterexample": "With $6,000 of yearly expenses in a 1,500 sq ft home (a $4.00 per sq ft figure) a 150 sq ft office gets $750 simplified against $600 actual; an employee gets $0 under both methods; with $10,500 of gross income and $10,000 of unrelated expenses both methods are capped at $500 and only the actual method carries $1,900 forward.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-09-tool-usage/evidence/home-office-deduction-calculator/home-office-model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/evidence/home-office-deduction-calculator/home-office-model.py",
      "sha256": "4d2531110f3a516f92006e2aca4c1c3aee99492c85878474a0ed642c17f5738d"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/sources/irs-p587.txt",
        "sha256": "fce46009930a1682a5d30ef5ed082725d3de7b0b820b5a855639ecf0e276d31c"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/evidence/home-office-deduction-calculator/home-office-model.out.json",
      "sha256": "e278e5183f63fdfde5786cb54c88cb84405afaed728479a9e20e78ee6fafd750"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Calculated by our script (home-office-model.py) from IRS Publication 587 with stated assumptions; not a test, not individualized tax advice.",
    "publicMethod": "Formula, example inputs and assumptions shown on the page beside the model table and in the calculator; the code is src/lib/home-office.ts.",
    "placement": "Section 1, top half of the page, directly under the calculator"
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "assumptions": {
    "source": "IRS Publication 587 (2025), https://www.irs.gov/publications/p587, captured 2026-12-09",
    "simplifiedRatePerSqFt": 5,
    "simplifiedMaxSqFt": 300,
    "simplifiedMaxDeduction": 1500,
    "baseHome": {
      "home": 1500,
      "months": 12,
      "mortgage": 12000,
      "taxes": 4000,
      "operating": 8000,
      "depreciation": 0,
      "gross": 60000,
      "other": 10000
    },
    "orderOfExpenses": "mortgage interest and real estate taxes (business share) first; operating expenses next; depreciation last",
    "partYear": "simplified uses average monthly allowable area; actual counts expenses only for months used (expenses assumed even across the year)"
  },
  "scenarios": [
    {
      "name": "S1 100 sq ft office",
      "employee": false,
      "officeSqft": 100,
      "homeSqft": 1500,
      "monthsUsed": 12,
      "mortgageInterest": 12000,
      "realEstateTaxes": 4000,
      "operatingExpenses": 8000,
      "depreciation": 0,
      "grossIncome": 60000,
      "otherExpenses": 10000,
      "businessPct": 0.066667,
      "expensePerHomeSqft": 16.0,
      "breakEvenPerSqft": 5.0,
      "incomeLimit": 50000,
      "avgMonthlyArea": 100.0,
      "simplifiedBase": 500.0,
      "simplified": 500.0,
      "actualTier1": 1066.67,
      "actualOperatingBusiness": 533.33,
      "actualOperatingAllowed": 533.33,
      "actualDepreciationAllowed": 0,
      "actual": 1600.0,
      "actualIncremental": 533.33,
      "carryoverOperating": 0.0,
      "carryoverDepreciation": 0,
      "winner": "actual",
      "winnerIfItemizing": "actual",
      "difference": 1100.0
    },
    {
      "name": "S2 150 sq ft office",
      "employee": false,
      "officeSqft": 150,
      "homeSqft": 1500,
      "monthsUsed": 12,
      "mortgageInterest": 12000,
      "realEstateTaxes": 4000,
      "operatingExpenses": 8000,
      "depreciation": 0,
      "grossIncome": 60000,
      "otherExpenses": 10000,
      "businessPct": 0.1,
      "expensePerHomeSqft": 16.0,
      "breakEvenPerSqft": 5.0,
      "incomeLimit": 50000,
      "avgMonthlyArea": 150.0,
      "simplifiedBase": 750.0,
      "simplified": 750.0,
      "actualTier1": 1600.0,
      "actualOperatingBusiness": 800.0,
      "actualOperatingAllowed": 800.0,
      "actualDepreciationAllowed": 0,
      "actual": 2400.0,
      "actualIncremental": 800.0,
      "carryoverOperating": 0.0,
      "carryoverDepreciation": 0,
      "winner": "actual",
      "winnerIfItemizing": "actual",
      "difference": 1650.0
    },
    {
      "name": "S3 300 sq ft office",
      "employee": false,
      "officeSqft": 300,
      "homeSqft": 1500,
      "monthsUsed": 12,
      "mortgageInterest": 12000,
      "realEstateTaxes": 4000,
      "operatingExpenses": 8000,
      "depreciation": 0,
      "grossIncome": 60000,
      "otherExpenses": 10000,
      "businessPct": 0.2,
      "expensePerHomeSqft": 16.0,
      "breakEvenPerSqft": 5.0,
      "incomeLimit": 50000,
      "avgMonthlyArea": 300.0,
      "simplifiedBase": 1500.0,
      "simplified": 1500.0,
      "actualTier1": 3200.0,
      "actualOperatingBusiness": 1600.0,
      "actualOperatingAllowed": 1600.0,
      "actualDepreciationAllowed": 0,
      "actual": 4800.0,
      "actualIncremental": 1600.0,
      "carryoverOperating": 0.0,
      "carryoverDepreciation": 0,
      "winner": "actual",
      "winnerIfItemizing": "actual",
      "difference": 3300.0
    }
  ],
  "counterexamples": [
    {
      "name": "C1 low expenses: $6,000 total, 150 sq ft ($4.00 per home sq ft)",
      "employee": false,
      "officeSqft": 150,
      "homeSqft": 1500,
      "monthsUsed": 12,
      "mortgageInterest": 3000,
      "realEstateTaxes": 1000,
      "operatingExpenses": 2000,
      "depreciation": 0,
      "grossIncome": 60000,
      "otherExpenses": 10000,
      "businessPct": 0.1,
      "expensePerHomeSqft": 4.0,
      "breakEvenPerSqft": 5.0,
      "incomeLimit": 50000,
      "avgMonthlyArea": 150.0,
      "simplifiedBase": 750.0,
      "simplified": 750.0,
      "actualTier1": 400.0,
      "actualOperatingBusiness": 200.0,
      "actualOperatingAllowed": 200.0,
      "actualDepreciationAllowed": 0,
      "actual": 600.0,
      "actualIncremental": 200.0,
      "carryoverOperating": 0.0,
      "carryoverDepreciation": 0,
      "winner": "simplified",
      "winnerIfItemizing": "simplified",
      "difference": 150.0
    },
    {
      "name": "C2 income limit binds: operating expenses only (renter), gross $10,500, unrelated $10,000",
      "employee": false,
      "officeSqft": 150,
      "homeSqft": 1500,
      "monthsUsed": 12,
      "mortgageInterest": 0,
      "realEstateTaxes": 0,
      "operatingExpenses": 24000,
      "depreciation": 0,
      "grossIncome": 10500,
      "otherExpenses": 10000,
      "businessPct": 0.1,
      "expensePerHomeSqft": 16.0,
      "breakEvenPerSqft": 5.0,
      "incomeLimit": 500,
      "avgMonthlyArea": 150.0,
      "simplifiedBase": 750.0,
      "simplified": 500,
      "actualTier1": 0.0,
      "actualOperatingBusiness": 2400.0,
      "actualOperatingAllowed": 500.0,
      "actualDepreciationAllowed": 0,
      "actual": 500.0,
      "actualIncremental": 500.0,
      "carryoverOperating": 1900.0,
      "carryoverDepreciation": 0,
      "winner": "tie",
      "winnerIfItemizing": "tie",
      "difference": 0.0
    },
    {
      "name": "C3 part year: 150 sq ft used 7 months",
      "employee": false,
      "officeSqft": 150,
      "homeSqft": 1500,
      "monthsUsed": 7,
      "mortgageInterest": 12000,
      "realEstateTaxes": 4000,
      "operatingExpenses": 8000,
      "depreciation": 0,
      "grossIncome": 60000,
      "otherExpenses": 10000,
      "businessPct": 0.1,
      "expensePerHomeSqft": 16.0,
      "breakEvenPerSqft": 5.0,
      "incomeLimit": 50000,
      "avgMonthlyArea": 87.5,
      "simplifiedBase": 437.5,
      "simplified": 437.5,
      "actualTier1": 933.33,
      "actualOperatingBusiness": 466.67,
      "actualOperatingAllowed": 466.67,
      "actualDepreciationAllowed": 0,
      "actual": 1400.0,
      "actualIncremental": 466.67,
      "carryoverOperating": 0.0,
      "carryoverDepreciation": 0,
      "winner": "actual",
      "winnerIfItemizing": "actual",
      "difference": 962.5
    },
    {
      "name": "C4 employee: no deduction",
      "employee": true,
      "officeSqft": 150,
      "homeSqft": 1500,
      "monthsUsed": 12,
      "mortgageInterest": 12000,
      "realEstateTaxes": 4000,
      "operatingExpenses": 8000,
      "depreciation": 0,
      "grossIncome": 60000,
      "otherExpenses": 10000,
      "businessPct": 0.1,
      "expensePerHomeSqft": 16.0,
      "breakEvenPerSqft": 5.0,
      "simplified": 0.0,
      "actual": 0.0,
      "actualIncremental": 0.0,
      "winner": "none",
      "winnerIfItemizing": "none"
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
### `reports/mindmap-pass/2026-12-09-tool-usage/research/sources/irs-p587.txt`
```
SOURCE URL: https://www.irs.gov/publications/p587
RETRIEVED UTC: 2026-12-09T19:17:18.966350Z


Publication 587 (2025), Business Use of Your Home | Internal Revenue Service
      Skip to main content
      An official website of the United States government
        Here's how you know
Official websites use .gov
A 
.gov
 website belongs to an official government organization in the United States.
Secure .gov websites use HTTPS
          A 
lock
          (
)
          or 
https://
 means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.
      Search IRS tasks, forms, and answers
        Suggestions
Information Menu
Sign in 
Individual
Business
Tax Pro
Access your tax information with an IRS account.
Refunds
Payments
Tax records
Create account
Main navigation
File
Overview
INFORMATION FOR…
Individuals
Business and self-employed
Charities and nonprofits
International filers
Retirement
Governments and tax-exempt bonds
Indian Tribal Governments
FILING FOR INDIVIDUALS
How to file
When to file
Where to file
Update your information
POPULAR
Tax record (transcript)
Apply for an Employer ID Number (EIN)
Amend return
Identity Protection PIN (IP PIN)
Pay
Overview
PAY BY
Bank Account (Direct Pay)
Payment Plan (Installment Agreement)
Electronic Federal Tax Payment System (EFTPS)
POPULAR
Your Online Account
Tax Withholding Estimator
Estimated Taxes
Penalties
Refunds
Overview
About refunds
Direct deposit
Reduced refunds
Where’s my amended return?
Credits & Deductions
Overview
INFORMATION FOR...
Individuals
            For you and your family
Businesses & Self-Employed
            Standard mileage and other information
POPULAR
Earned Income Credit (EITC)
Child Tax Credit
Clean Energy and Vehicle Credits
Standard Deduction
Retirement Plans
Forms
Overview
POPULAR FORMS & INSTRUCTIONS
Form 1040
            Individual Income Tax Return
Form 1040 Instructions
            Instructions for Form 1040 
Form W-9
            Request for Taxpayer Identification Number (TIN) and Certification
Form 4506-T
            Request for Transcript of Tax Return
Form W-4
            Employee's Withholding Certificate
Form 941
            Employer's Quarterly Federal Tax Return
Form W-2
            Wage and Tax Statement
Form 9465
            Installment Agreement Request
POPULAR FOR TAX PROS
Form 1040-X
            Amended Individual Income Tax Return
Form 2848
            Power of Attorney
Form W-7
            Apply for an ITIN
Circular 230
            Regulations Governing Practice before the IRS
Report Fraud
Overview
Tax fraud and scams
Identity theft
Fake IRS email or message
Tax return preparer misconduct
Help for tax professionals
Information Menu 2
Help
News
Tax Pros
      English
Español
中文 (简体)
中文 (繁體)
한국어
Русский
Tiếng Việt
Kreyòl ayisyen
Help Menu Mobile
Sign in 
Individual
Business
Tax Pro
Access your tax information with an IRS account.
Refunds
Payments
Tax records
Create account
File
Overview
INFORMATION FOR…
Individuals
Business and self-employed
Charities and nonprofits
International filers
Retirement
Governments and tax-exempt bonds
Indian Tribal Governments
FILING FOR INDIVIDUALS
How to file
When to file
Where to file
Update your information
POPULAR
Tax record (transcript)
Apply for an Employer ID Number (EIN)
Amend return
Identity Protection PIN (IP PIN)
Pay
Overview
PAY BY
Bank Account (Direct Pay)
Payment Plan (Installment Agreement)
Electronic Federal Tax Payment System (EFTPS)
POPULAR
Your Online A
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
