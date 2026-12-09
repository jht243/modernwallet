# Approved Page Assignment: `/guides/401k-alternative-investments-dol-rule/` (`401k-alternative-investments-dol-rule`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** 401(k) Alternatives Rule: What the DOL Change Means for Savers
- **Page Type / Format / Medium:** guide | article - answer is a verdict/boundary with a finite scenario table; no inputs change the result enough to need a tool | text + comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What does the DOL's new 401(k) investment rule mean for savers, and will my plan offer private equity? [verb-only — no PAA, no completions; ac 10/10 completions on 'private equity in 401k']
- **Working Answer (Col 11):** The final rule is an optional safe harbor for employers choosing investments (including private equity, private credit, real estate or crypto exposure, mainly inside target-date funds); it does not require any plan to offer them, so your plan only changes if your employer chooses to, and extra fund costs are the main saver-side trade-off. [verdict/pick shape: what it changes, with its boundary]
- **Answer Placement (Col 12):** section 1: 'What the DOL 401(k) Alternatives Rule Changes for Savers'

## Demand & Differentiation Context
- **Problem / Gap:** lookup: no match (coverage_lookup.py, 972 repo pages / 1004 sitemap routes; no existing page on alternatives in 401(k)); site 401(k) guides cover limits and beneficiaries only. SEMRUSH: '401k private equity' 720/mo KD43, 'private equity in 401k' 90/mo KD8.
- **Keyword Evidence:** "Primary: '401k private equity' 720/mo KD43 CPC $13.22 (semrush, 2026-12-09, us). Supporting: 'private equity in 401k' 90/mo KD8; '401k alternative investments' 50/mo KD18; 'crypto in 401k' 50/mo KD32; 'dol 401k alternatives rule' est. 20-200/mo (autocomplete, NOT measured)."
- **Why New Page / Angle:** coverage_lookup.py: no existing page found, 0 redirects, no commits naming the topic; closest are /guides/401k-contribution-limits-2026/ (limits) and /guides/401k-beneficiary-rules/ (beneficiaries), both different reader goals. Enrich-over-new is not possible because no close page covers alternatives; one new page, not a cluster.
- **Intent-Based Our Takeaway:** "For most savers nothing changes unless their employer opts in; where a target-date fund adds a 5-15% private sleeve, our model puts the extra cost at roughly $50-$150 a year per $100,000 and the sleeve must beat the public assets it replaces by about 1 percentage point a year to break even. Applies to participants in plans that add alternatives; changes if the plan's disclosed fees, lockup terms or your time horizon differ. Not investment advice."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/401k-alternative-investments-dol-rule/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/retirement/401k-calculator",
    "title": "401k Calculator: See How Much Your 401(k) Will Grow",
    "placementInstruction": "Link and call out `/retirement/401k-calculator` (401k Calculator: See How Much Your 401(k) Will Grow) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/probate/cost-vs-trust-calculator",
    "title": "Probate vs Living Trust: What It Actually Costs to Skip Probate",
    "placementInstruction": "Link and call out `/probate/cost-vs-trust-calculator` (Probate vs Living Trust: What It Actually Costs to Skip Probate) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/interest-calculator",
    "title": "Auto Loan Interest Calculator: See What Your Car Loan Really Costs",
    "placementInstruction": "Link and call out `/auto-loan/interest-calculator` (Auto Loan Interest Calculator: See What Your Car Loan Really Costs) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "app-is_it_safe_travel",
    "publicDescription": "Is It Safe To Travel?",
    "relationship": "Owned apps",
    "topic": "Travel advisories",
    "workSummary": "Destination-safety tool using government advisory information.",
    "possibleUses": "Reusable implementation experience in app interfaces, tool integration and the specific calculation or workflow.",
    "limits": "Local files establish a project, not current app-store approval, distribution or measured user outcomes. Inspect the current implementation before using claims from old prototype READMEs.",
    "suggestedFraming": "Natural compliant framing: \"Building and operating Is It Safe To Travel? (travel advisories), we ran into the same tradeoff...\"",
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
1. **What the DOL 401(k) Alternatives Rule Changes for Savers** — Direct answer: optional safe harbor, no plan required, dates (Dec 8 final, Dec 10 FR, 65 days, about Feb 13, 2027)
2. **Cost of Added Alternatives in a Target-Date Fund: 3 Modeled Scenarios** — Top-half 180-240 word model, table, walk-away counterexample, 401(k) calculator link
3. **What the Safe Harbor Actually Covers** — Six selection factors, selection not monitoring, brokerage windows excluded (proposed text), litigation protection for employers
4. **How Alternatives Would Reach Your Account** — Target-date funds, official 5-15% estimate, no standalone crypto allocation per CNBC, how to check your plan's fund fact sheet
5. **Liquidity, Fees and Valuation Risks** — Critics' points attributed; lockups vs job tenure; valuation complexity
6. **Our Takeaway** — Conditional answer, who it affects, what would change it
7. **FAQs** — Five questions from the spec above

## Approved Internal Outbound Links
- {"source": "/guides/401k-alternative-investments-dol-rule/", "target": "/retirement/401k-calculator/", "section": "Cost of Added Alternatives in a Target-Date Fund", "anchor": "401(k) calculator", "purpose": "Reader models their own balance and contributions", "inspection": {"path": "src/data/spokes-retirement.ts", "sha256": "6d22cd38fef36c19f9501d284468467dd1bd3e55b120753692e8b0e80bd7c27c"}}
- {"source": "/guides/401k-alternative-investments-dol-rule/", "target": "/guides/401k-contribution-limits-2026/", "section": "How Alternatives Would Reach Your Account", "anchor": "2026 401(k) contribution limits", "purpose": "Related plan rules", "inspection": {"path": "src/data/guides.ts", "sha256": "d8c063884bd8f275c63e5d0c73017ce783a756a34362bf4c73c6bbb8f963f729"}}
- {"source": "/guides/401k-alternative-investments-dol-rule/", "target": "/compare/target-date-fund-vs-sp500/", "section": "How Alternatives Would Reach Your Account", "anchor": "target-date fund vs S&P 500", "purpose": "Compare target-date funds", "inspection": {"path": "src/data/comparisons.ts", "sha256": "b85ca1e4c8b2d234f53fd75a06d314b820fb70b8e350af003bf96d25c6f673a4"}}

## Reviewer Guardrails (Must Respect)
- CR-F1: Final-rule effective date is not verified: only CNBC's '65 days after Thursday publication' (official briefing); no Federal Register notice retrievable; 65-day counting convention (inclusive/exclusive) unverified.
- CR-F2: Final-rule specifics rest on a single secondary source (CNBC, summary capture); mechanics (brokerage-window exclusion, no categorical ERISA restriction, presumption of prudence) come from the March 2026 PROPOSED rule and may differ in the final text.
- CR-F3: Scope drift risk: the proposal's safe harbor covers selection of any designated investment alternative, not only alternatives; and 'does not require any plan to offer alternatives' must be sourced (CNBC: employers 'that choose to add'; existing law does not prevent adding them).
- CR-F4: Model labeling: break-even 1.0 pp equals fee/allocation by construction (identical across scenarios), assumes the whole added fee is borne by the full balance, 7% gross return, lump sum, no contributions. Not a forecast and not a finding about private-asset returns.
- CR-F5: YMYL/HIGH: no investment advice, no allocation recommendation, no guaranteed-return or 'you should/should not invest' language; X post uncited; crypto statement is an official's statement via CNBC.
- CR-F6: Working title '401(k) Alternatives Rule: What the DOL Change Means for Savers' is a colon two-clause headline of roughly 62 characters and omits the primary keyword 'private equity' (720/mo) from the title.
- CR-F7: Question evidence is verb-only (no PAA, SERP unread, fresh news); coverage lookup was run with a different candidate slug (/guides/alternative-assets-in-401k-dol-rule) than the final target.
- CR-F8: Manifest has no explicit reviewProfile field; profile HIGH recorded only in testingAndReview prose.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "write-1",
  "route": "/guides/401k-alternative-investments-dol-rule/",
  "readerQuestion": "What does the DOL's new 401(k) investment rule mean for savers, and will my plan offer private equity? [verb-only — no PAA, no completions; ac 10/10 completions on 'private equity in 401k']",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/approval-manifest.json",
      "sha256": "bc3af3525f19a7d17c5e15001e4b61c0e0009a5628fc12251d6801e825cefe5c"
    },
    "review": {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/chart-review.json",
      "sha256": "3913941741ea28bc03e7e15c84eb01026197f052a0a5f17a698fd79d66ff5c89"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Section 1 opening answer, then top-half scenario table before 40% offset",
    "reason": "Readers want to know whether their plan changes and what it could cost; three finite allocation cases answer the cost question and the break-even is the same ~1.0 pp in each",
    "readerInputs": [
      "Private-markets allocation (5/10/15%)",
      "Fund fee increase (0.05/0.10/0.15 pp)"
    ],
    "interaction": {
      "decision": "not-useful",
      "reason": "Three finite allocation cases answer the question and plan fee data is unpublished; readers get their own numbers via a link to the existing /retirement/401k-calculator/ rather than a new tool"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static scannable layout answers faster without decorative motion"
    }
  },
  "basis": "modeled",
  "decisionGap": "Savers reading the news cannot tell whether the DOL rule changes their own plan, and what an added private-markets sleeve in a target-date fund would cost them over decades. CNBC gives the official fee-increase range but not a dollar translation.",
  "finding": "The final rule, as reported by CNBC, is an optional safe harbor for employers that choose to add alternatives; nothing requires any plan to offer them. Officials expect alternatives mainly inside target-date funds at about 5% to 15% of the portfolio, adding about 0.05 to 0.15 percentage points of fund cost. In our internal fee-drag modeling on $100,000 over 30 years at an assumed 7% gross return, that extra cost is $50, $100 or $150 in year 1 and reduces the ending balance by $10,599, $21,056 or $31,372 against a $761,226 no-extra-fee baseline. In every case the private sleeve must beat the public assets it replaces by about 1.0 percentage point a year to cover the extra fee (fee divided by allocation, arithmetic not a performance finding).",
  "conditions": "Lump sum of $100,000, no contributions, 30 years, 7% gross return assumed, whole added fee charged on the whole balance each year. Fee range and 5% to 15% allocation come from CNBC officials' estimates; plan-level fees are unpublished. Final rule text was not retrievable (dol.gov 403, Federal Register not yet reachable); mechanics beyond CNBC are labeled as the March 2026 proposal (91 FR 16088). Effective date is our 65-day count from an expected Dec 10 publication (about Feb 13, 2027); confirm in the Federal Register. Not a forecast, not investment advice.",
  "whatWouldChange": "A plan's disclosed fee increase above allocation x 1 pp; an expected stay of under about 5 years (lockups, CNBC tenure point); the final Federal Register text differing from the proposal on brokerage windows or the safe-harbor process; your employer not adding alternatives at all.",
  "caseSelection": {
    "path": "reports/mindmap-pass/run-2026-12-09-xtrends/evidence/401k-alternative-investments-dol-rule/cases.json",
    "sha256": "42d27d6aad26f3a199e3dcc9e5ae67988fcfe0d9ab27d6b3b52c43c9d2554d9c"
  },
  "caseDecisions": "cases.json candidates (example-050 private-equity firm site audits, example-086 amusement business, etc.) rejected: matches are only the words 'private' and 'equity'; none documents 401(k) plan design, target-date funds or retirement-plan fees. No client or fleet record is used; a mention would be a force-fit. The medical-practice and small-business catalog entries do not overlap this topic.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/brief.txt",
      "sha256": "c551183a101cf7cb3b10c93f6cc5f0f0dd1b93e18f00d9f2ae4902b2e7f203e0"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/research/sources/federal-register-proposed-rule-2026-06178.txt",
      "sha256": "cf3fdcc62a2551434ce77fe36b73c3231e329c2798691dc447023c08c7f05041"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/research/sources/cnbc-2026-12-08-401k-alts-rule.txt",
      "sha256": "fa3b18e43c718a17466f64590bc8c41f0dd4d91fd2f2942c16a6d8aeeedf6cd4"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/research/sources/x-usdol-note.txt",
      "sha256": "a81e07f7e1e9c39f690f7b30ea52165fe8cda3f4e07a89d5aa9a119c7b668779"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/research/coverage-lookup.txt",
      "sha256": "c6df65820d870af23a881f9a55a697b25d07bfb3b95c9e487bf5ebf8f312ee40"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/research/keyword-volumes.json",
      "sha256": "7e2a51c483d9a8f8079a9d824f00299977aef9732c287045a26fa44c6fddc70e"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/evidence/401k-alternative-investments-dol-rule/model-output.json",
      "sha256": "11304e0b68a45814d2c19fdf2e701862523efaba227cc933b3ee39b792020ca4"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/evidence/401k-alternative-investments-dol-rule/model.py",
      "sha256": "8afcbe6162ff5625a50a457f23addc1c0fb7fee55065ef6cd6608d4d35d7dec1"
    }
  ],
  "method": "Deterministic Python calculation (model.py): baseline = 100000 x 1.07^30; each scenario ending balance = 100000 x (1.07 - fee)^30 with fee 0.0005, 0.0010 or 0.0015; cost = baseline minus ending balance; year-1 cost = 100000 x fee; break-even sleeve outperformance = fee / allocation (assuming the full added fee is borne by the whole balance).",
  "units": "USD; percent; percentage points per year; years",
  "limitations": "Illustrative assumptions, not forecasts. 7% gross return is an assumption. Does not model contributions, employer match, taxes, the actual plan's fees, private-asset returns, liquidity discounts or lockup effects. The 1.0 pp break-even is identical across scenarios by construction.",
  "counterexample": "Walk away from the added-cost case, or treat it as irrelevant, if your plan does not add alternatives (the rule is optional), if you may leave within about 5 years (lockups), or if the plan's disclosed fee increase is larger than the private allocation times 1 percentage point; in those cases the modeled benefit disappears or the cost exceeds the break-even.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/run-2026-12-09-xtrends/evidence/401k-alternative-investments-dol-rule/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/evidence/401k-alternative-investments-dol-rule/model.py",
      "sha256": "8afcbe6162ff5625a50a457f23addc1c0fb7fee55065ef6cd6608d4d35d7dec1"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/run-2026-12-09-xtrends/brief.txt",
        "sha256": "c551183a101cf7cb3b10c93f6cc5f0f0dd1b93e18f00d9f2ae4902b2e7f203e0"
      },
      {
        "path": "reports/mindmap-pass/run-2026-12-09-xtrends/research/sources/federal-register-proposed-rule-2026-06178.txt",
        "sha256": "cf3fdcc62a2551434ce77fe36b73c3231e329c2798691dc447023c08c7f05041"
      },
      {
        "path": "reports/mindmap-pass/run-2026-12-09-xtrends/research/sources/cnbc-2026-12-08-401k-alts-rule.txt",
        "sha256": "fa3b18e43c718a17466f64590bc8c41f0dd4d91fd2f2942c16a6d8aeeedf6cd4"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/run-2026-12-09-xtrends/evidence/401k-alternative-investments-dol-rule/model-output.json",
      "sha256": "11304e0b68a45814d2c19fdf2e701862523efaba227cc933b3ee39b792020ca4"
    }
  },
  "caseUses": [],
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Reported final-rule facts attributed to CNBC (Dec 8, 2026, summary capture) and the March 2026 proposed rule (91 FR 16088); our fee-drag scenarios use CNBC's officials' 5-15% allocation and 0.05-0.15 pp fee estimates with an assumed 7% gross return; no testing of any fund, plan or product, and no claim about private-asset performance.",
    "publicMethod": "In our internal fee-drag modeling, we ran three scenarios on $100,000 over 30 years with the assumptions listed beside the table; readers can rerun them with their own balance in the linked 401(k) calculator.",
    "placement": "Section 2 table (top 40% of the page) and the Our Takeaway section"
  },
  "takeaway": "For most savers nothing changes unless their employer opts in. Where a target-date fund adds a 5% to 15% private-markets sleeve, our modeling puts the extra fund cost at about $50 to $150 a year per $100,000, and the sleeve must beat the public assets it replaces by about 1 percentage point a year to break even. Applies to participants in plans that add alternatives; changes with the plan's disclosed fees, lockup terms and your time horizon. Not investment advice."
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "inputs": {
    "balance_usd": 100000,
    "years": 30,
    "gross_return": 0.07,
    "basis": "fee drag only; lump sum, no contributions; fee increase range 0.05-0.15 pp and 5-15% allocation per CNBC 2026-12-08 (official estimate); gross return is an assumption"
  },
  "baseline_no_added_cost_usd": 761226,
  "scenarios": [
    {
      "scenario": "A",
      "private_allocation": 0.05,
      "extra_fee_pp": 0.05,
      "extra_annual_cost_year1_usd": 50,
      "ending_balance_usd": 750626,
      "cost_of_extra_fee_30y_usd": 10599,
      "breakeven_sleeve_outperformance_pp": 1.0
    },
    {
      "scenario": "B",
      "private_allocation": 0.1,
      "extra_fee_pp": 0.1,
      "extra_annual_cost_year1_usd": 100,
      "ending_balance_usd": 740169,
      "cost_of_extra_fee_30y_usd": 21056,
      "breakeven_sleeve_outperformance_pp": 1.0
    },
    {
      "scenario": "C",
      "private_allocation": 0.15,
      "extra_fee_pp": 0.15,
      "extra_annual_cost_year1_usd": 150,
      "ending_balance_usd": 729854,
      "cost_of_extra_fee_30y_usd": 31372,
      "breakeven_sleeve_outperformance_pp": 1.0
    }
  ],
  "counterexample": "Walk away if the fund's extra fee exceeds what the private sleeve can plausibly add: break-even is ~1.0 pp a year of extra net return on the sleeve versus the public assets it replaces; if the plan's disclosed fee increase is larger than the allocation x 1 pp, or you may leave within ~5 years (liquidity/lockups), the benefit disappears."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/run-2026-12-09-xtrends/brief.txt`
```
- [RELEASE] Private equity in your 401(k)? What the DOL's new investment selection rule means for savers — the final rule gives employers an optional "safe harbor" when they add alternatives (private equity, private credit, real estate, crypto funds), mainly through target-date funds. It doesn't require any plan to offer them. It's published in the Federal Register Dec 10 and takes effect 65 days later. The site's 401(k) pages don't cover alternatives. Why now: DOL finalized it Dec 8. Sources: https://www.cnbc.com/2026/12/08/401k-alts-rule-labor-department.html, https://x.com/USDOL/status/2130389391889874987

```
### `reports/mindmap-pass/run-2026-12-09-xtrends/research/sources/federal-register-proposed-rule-2026-06178.txt`
```
URL: https://www.govinfo.gov/content/pkg/FR-2026-03-31/html/2026-06178.htm (91 FR 16088, proposed rule RIN 1210-AC38)
RETRIEVED: 2026-12-09T16:51:02Z


Federal Register, Volume 91 Issue 61 (Tuesday, March 31, 2026)


[Federal Register Volume 91, Number 61 (Tuesday, March 31, 2026)]
[Proposed Rules]
[Pages 16088-16144]
From the Federal Register Online via the Government Publishing Office [www.gpo.gov]
[FR Doc No: 2026-06178]



[[Page 16087]]

Vol. 91

Tuesday,

No. 61

March 31, 2026

Part II





Department of Labor





-----------------------------------------------------------------------





Employee Benefits Security Administration





-----------------------------------------------------------------------





29 CFR Part 2550





Fiduciary Duties in Selecting Designated Investment Alternatives; 
Proposed Rule

  Federal Register / Vol. 91 , No. 61 / Tuesday, March 31, 2026 / 
Proposed Rules  

[[Page 16088]]


-----------------------------------------------------------------------

DEPARTMENT OF LABOR

Employee Benefits Security Administration

29 CFR Part 2550

RIN 1210-AC38


Fiduciary Duties in Selecting Designated Investment Alternatives

AGENCY: Employee Benefits Security Administration, Department of Labor.

ACTION: Proposed rule.

-----------------------------------------------------------------------

SUMMARY: This document contains a proposed regulation that clarifies, 
and provides a safe harbor for, a fiduciary's duty of prudence under 
the Employee Retirement Income Security Act of 1974 (ERISA) in 
connection with selecting designated investment alternatives for a 
participant-directed individual account plan, including asset 
allocation funds that include alternative assets. This proposal 
implements section 3(c) of President Trump's Executive Order 14330, 
Democratizing Access to Alternative Assets for 401(k) Investors.

DATES: Comments are due on or before June 1, 2026.

ADDRESSES: You may submit comments, identified by RIN 1210-AC38, by one 
of the following methods:
     Federal eRulemaking Portal: http://www.regulations.gov. 
Follow the instructions for submitting comments.
     Mail or Personal Delivery: Office of Regulations and 
Interpretations, Employee Benefits Security Administration, Room N-
5655, U.S. Department of Labor, 200 Constitution Avenue NW, Washington, 
DC 20210.
    Instructions: All submissions received must include the agency name 
and Regulation Identifier Number (RIN) for this rulemaking. Comments 
received, including any personal information provided, will be posted 
without change to http://www.regulations.gov and http://www.dol.gov/ebsa, and made available for public inspection at the Public Disclosure 
Room, N-1513, Employee Benefits Security Administration, 200 
Constitution Avenue NW, Washington, DC 20210. Persons submitting 
comments electronically are encouraged not to submit paper copies. We 
encourage commenters to include supporting facts, research, and 
evidence in their comments. When doing so, commenters are encouraged to 
provide citations to the published materials referenced, including 
active hyperlinks. Likewise, commenters who reference materials which 
have not been published are encouraged to upload relevant data 
collection instruments, data sets, and detailed findings as a part of 
their comment. Providing such citations and documentation will assist 
us in analyzing the comments.
    Warning: Do not include any personally identifiable or confidential 
business i
```
### `reports/mindmap-pass/run-2026-12-09-xtrends/research/sources/cnbc-2026-12-08-401k-alts-rule.txt`
```
URL: https://www.cnbc.com/2026/12/08/401k-alts-rule-labor-department.html
RETRIEVED: 2026-12-09T16:51:02Z
NOTE: WebFetch returned a model summary, not verbatim text (verbatim not obtainable). Summary of facts as returned:
- Dec 8, 2026 (Tuesday): Labor Dept issued final rule making it easier for employers to add alternative assets (private equity, private credit, venture capital, crypto, real estate) to 401(k) plans.
- To be published in the Federal Register Thursday (Dec 10) and take effect 65 days later (article does not state the date; Dec 10 + 65 days = Feb 13, 2027).
- Safe harbor: legal protection for employers following documented process; six factors: performance, fees and expenses, liquidity, valuation, performance benchmarks, complexity. Fiduciary following "an objective, thorough, and analytical investment selection process" gets deference.
- Officials expect alternatives mainly inside target-date funds, ~5%-15% private markets allocation, raising fund costs ~0.05-0.15 percentage points; rule would not permit a standalone crypto allocation.
- Critics: complexity, illiquidity, fees; lockups vs ~5-year average job tenure.
- Background: Aug 2025 executive order; SEC proposed in September to expand accredited investor pool.
- Final rule text on dol.gov (HTTP 403) and federalregister.gov (blocked redirect) NOT retrievable this run.

```
### `reports/mindmap-pass/run-2026-12-09-xtrends/research/sources/x-usdol-note.txt`
```
https://x.com/USDOL/status/2130389391889874987: not retrievable (untrusted, not cited)

```
### `reports/mindmap-pass/run-2026-12-09-xtrends/research/coverage-lookup.txt`
```
coverage_lookup: 1 candidate(s) vs 972 repo pages / 1004 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1525 past-chart lines

### /guides/alternative-assets-in-401k-dol-rule  — row - · create new content
keyword: 401k alternatives private equity DOL rule
reader question (new page intent): What does the DOL's 401(k) alternatives rule mean for savers?
lookup terms: asset 401k dol rule private equity   format cues: alternatives

Possible existing homes: none found in the repo page data, the search index or the sitemaps.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-10-search-gap.md [table] | Lens 1 direct intent (visitor searches on /, 2026-11-09 19:20 UTC: 'differences between simple ira and' then 'differences between simple ira and 401k', same session). Autocomplete (9/9 question completions, not measure
- 2026-11-12-xtrends.md [table] | Lens 1 direct intent + news-driven (DOL promoted the final rule on X Nov 10 during open enrollment; Federal Register 2026-22306 published 2026-11-02). 'pbm fee disclosure' 500-5000/mo, 'dol pbm rule' 500-5000/mo, 'pbm 
- 2026-11-12-xtrends.md [exclusions] - DOL X post and Morgan Lewis alert: not retrievable (post not fetched; law-firm page HTTP 403); not cited; the Federal Register final rule is the sole fact source.
- 2026-11-16-xtrends.md [table] | Lens 1 direct intent plus fresh news (IRS IR-2026-136, Nov 12 2026). lookup: /guides/401k-contribution-limits-2026 and /guides/ira-contribution-limits-2026 serve a 2026-limits reader, not a 2027 one; /compare/tsp-vs-40
- 2026-11-23-xtrends.md [exclusions] - DOL EBSA duty-of-loyalty / ESG proposal: DEFER. No primary source retrievable (dol.gov 403; Federal Register publication not before Nov 24; X and law/news links unverified). A March 31 2026 EBSA proposal (91 FR 16088) 
- 2026-12-03-xtrends.md [table] | News-driven plus evergreen: the OCC closed United Fidelity Bank, fsb (Evansville, IN; about $5.9B assets, $5.4B deposits) on Nov 27, 2026; First-Citizens Bank & Trust assumed substantially all deposits (FDIC press rele
Commits naming the topic: none
Same run overlap: none


```
### `reports/mindmap-pass/run-2026-12-09-xtrends/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "401k alternative investments",
   "volume": 50,
   "volume_low": 50,
   "volume_high": 50,
   "kd": "18",
   "cpc": "4.27",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "private equity in 401k",
   "volume": 90,
   "volume_low": 90,
   "volume_high": 90,
   "kd": "8",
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
   "keyword": "401k private equity",
   "volume": 720,
   "volume_low": 720,
   "volume_high": 720,
   "kd": "43",
   "cpc": "13.22",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "crypto in 401k",
   "volume": 50,
   "volume_low": 50,
   "volume_high": 50,
   "kd": "32",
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
   "keyword": "dol 401k alternatives rule",
   "volume": 20,
   "volume_low": 20,
   "volume_high": 200,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 3 live autocomplete completions (est. 20-200/mo, NOT measured)",
   "autocomplete": {
    "completions": 3,
    "corroborates": false
   }
  }
 ],
 "notes": [
  "volume: using semrush (quality order semrush > dataforseo)",
  "semrush returned volume for 4/5 phrases",
  "kd: using semrush (quality order semrush > dataforseo)",
  "No tool volume for 1 phrases \u2014 autocomplete band (source=estimate, NOT measured)",
  "Autocomplete: 4/5 rows corroborated live"
 ]
}

```
### `reports/mindmap-pass/run-2026-12-09-xtrends/evidence/401k-alternative-investments-dol-rule/model-output.json`
```
{
 "inputs": {
  "balance_usd": 100000,
  "years": 30,
  "gross_return": 0.07,
  "basis": "fee drag only; lump sum, no contributions; fee increase range 0.05-0.15 pp and 5-15% allocation per CNBC 2026-12-08 (official estimate); gross return is an assumption"
 },
 "baseline_no_added_cost_usd": 761226,
 "scenarios": [
  {
   "scenario": "A",
   "private_allocation": 0.05,
   "extra_fee_pp": 0.05,
   "extra_annual_cost_year1_usd": 50,
   "ending_balance_usd": 750626,
   "cost_of_extra_fee_30y_usd": 10599,
   "breakeven_sleeve_outperformance_pp": 1.0
  },
  {
   "scenario": "B",
   "private_allocation": 0.1,
   "extra_fee_pp": 0.1,
   "extra_annual_cost_year1_usd": 100,
   "ending_balance_usd": 740169,
   "cost_of_extra_fee_30y_usd": 21056,
   "breakeven_sleeve_outperformance_pp": 1.0
  },
  {
   "scenario": "C",
   "private_allocation": 0.15,
   "extra_fee_pp": 0.15,
   "extra_annual_cost_year1_usd": 150,
   "ending_balance_usd": 729854,
   "cost_of_extra_fee_30y_usd": 31372,
   "breakeven_sleeve_outperformance_pp": 1.0
  }
 ],
 "counterexample": "Walk away if the fund's extra fee exceeds what the private sleeve can plausibly add: break-even is ~1.0 pp a year of extra net return on the sleeve versus the public assets it replaces; if the plan's disclosed fee increase is larger than the allocation x 1 pp, or you may leave within ~5 years (liquidity/lockups), the benefit disappears."
}
```
### `reports/mindmap-pass/run-2026-12-09-xtrends/evidence/401k-alternative-investments-dol-rule/model.py`
```
import json
BAL=100000; YRS=30; GROSS=0.07
scen=[("A",0.05,0.0005),("B",0.10,0.0010),("C",0.15,0.0015)]
base=BAL*(1+GROSS)**YRS
out={"inputs":{"balance_usd":BAL,"years":YRS,"gross_return":GROSS,"basis":"fee drag only; lump sum, no contributions; fee increase range 0.05-0.15 pp and 5-15% allocation per CNBC 2026-12-08 (official estimate); gross return is an assumption"},"baseline_no_added_cost_usd":round(base)}
rows=[]
for n,a,f in scen:
    end=BAL*(1+GROSS-f)**YRS
    rows.append({"scenario":n,"private_allocation":a,"extra_fee_pp":f*100,"extra_annual_cost_year1_usd":round(BAL*f),"ending_balance_usd":round(end),"cost_of_extra_fee_30y_usd":round(base-end),"breakeven_sleeve_outperformance_pp":round(f/a*100,2)})
out["scenarios"]=rows
out["counterexample"]="Walk away if the fund's extra fee exceeds what the private sleeve can plausibly add: break-even is ~1.0 pp a year of extra net return on the sleeve versus the public assets it replaces; if the plan's disclosed fee increase is larger than the allocation x 1 pp, or you may leave within ~5 years (liquidity/lockups), the benefit disappears."
json.dump(out,open("model-output.json","w"),indent=1)
print(json.dumps(out,indent=1))

```


# WRITER OVERRIDES AND CLOSED FACT LIST (these supersede anything above on conflict)

## Page identity overrides (reviewer finding CR-F6)
- `metaTitle` and `h1` are exactly: `DOL's 401(k) Private Equity Rule Is Optional for Employers`
- Primary keyword: "401k private equity" (write "private equity in 401(k) plans" naturally); use "401(k)" with the parenthesis in prose.
- The matched calculators listed above other than `/retirement/401k-calculator/` (probate, auto-loan) are irrelevant: do NOT link them. The medical-practice, small-business-founder and app client records above do NOT apply to this page: use NO client or app experience on this page (caseDecisions: none fit; a mention would be force-fit).
- Register: operator, page type: explainer/guide, medium: text + comparison table. Disclaimer ("general education, not investment advice") goes ONLY in the last element of the page (`sourceNote`), never in intro or section 1. Do NOT write any "testing", "tested", "we tested" wording: the evidence basis is modeled. Do not cite or mention the X/Twitter post. Do not state Jonathan's name in prose. No neutrality claims.
- Required attribution at the first finding (Section 2): "In our internal fee-drag modeling, we ran three scenarios on a $100,000 lump sum over 30 years..." with the assumptions listed beside the table (7% assumed gross return, lump sum, 30 years, no contributions, the whole added fee charged on the whole balance every year). Present the 1.0 percentage point break-even as arithmetic (added fee divided by the private allocation), never as a finding about private-asset returns and never as a forecast.
- The `takeaway` object must be conditional and neutral: answer -> evidence basis (our internal fee-drag modeling, CNBC-reported officials' estimates) -> condition that changes it. No "you should/should not invest", no allocation recommendation, no guaranteed return language.
- Guide closing: the last sentence of the last body section before FAQs is a concrete next action (open your plan's fund fact sheet and fee disclosure and compare it with the 401(k) calculator). Mention "private equity in 401(k) plans" in 2 or 3 headings.
- Required Section 2 content: a structured `table` field (not pipe rows) with columns: Scenario | Private allocation | Added fund cost (pp) | Extra cost in year 1 on $100,000 | 30-year balance cost | Break-even sleeve outperformance (pp a year); rows A/B/C below; then a walk-away paragraph beginning "Walk away from the added-cost case if ..." with the three conditions; and a link to the [401(k) calculator](/retirement/401k-calculator/). Section 2 must start before 40% of the page. Section 1 is the direct answer (answer placement), 2 to 3 short paragraphs only so section 2 sits in the top half.

## Mandatory source-attribution wording (reviewer guardrails CR-F1 to CR-F5)
- Distinguish two source labels everywhere: "per CNBC on the final rule" (a news report of the Dec 8, 2026 announcement; we could not read the final rule text) versus "in the March 2026 proposal (91 FR 16088)" (the proposed rule text). Never state that the final rule keeps any proposal detail. Say plainly that we did not review the final rule text.
- Dates: announced Dec 8, 2026 (CNBC). A senior Labor official said it will be published in the Federal Register on Thursday (Dec 10, 2026) and take effect 65 days later (per CNBC). Our own count: Dec 10, 2026 plus 65 days is Saturday, Feb 13, 2027. Write it as "about Feb 13, 2027 by our 65-day count from a Dec 10 publication; confirm the exact date in the Federal Register". Never call Feb 13 the official date and never say publication has already happened.
- "No plan is required to offer them": source to CNBC, which describes the rule as helping employers "that choose to add" alternatives; CNBC says existing law does not currently prevent employers from adding them (summary only). Frame the rule as an optional process safe harbor for employers selecting investments, alternatives included.

## CLOSED FACT LIST (anything not here, you do not know; never invent a price, limit, benchmark, date or URL)
Source C = CNBC, "Labor Department final rule on 401(k) alternative assets", Dec 8, 2026, https://www.cnbc.com/2026/12/08/401k-alts-rule-labor-department.html (our capture was a summary, not verbatim).
Source P = Federal Register, Vol. 91, No. 61, March 31, 2026, 91 FR 16088, "Fiduciary Duties in Selecting Designated Investment Alternatives", proposed rule, RIN 1210-AC38, https://www.govinfo.gov/content/pkg/FR-2026-03-31/html/2026-06178.htm
C1. On Dec 8, 2026 (Tuesday) the U.S. Department of Labor issued a final rule making it easier for employers to add alternative assets (private equity, private credit, venture capital, crypto, real estate) to 401(k) plans. (C)
C2. A senior Labor official said it will be published in the Federal Register on Thursday (Dec 10, 2026) and take effect 65 days later. The article does not state the date. Our arithmetic: Dec 10 plus 65 days = Feb 13, 2027 (a Saturday). Not official; confirm in the Federal Register. (C, our count)
C3. The rule gives employers legal protection (a safe harbor) when they follow a documented process. Six factors: performance, fees and expenses, liquidity, valuation, performance benchmarks, complexity. A fiduciary following "an objective, thorough, and analytical investment selection process" gets deference. (C)
C4. Officials expect alternatives to appear mainly inside target-date funds, at roughly 5% to 15% private-markets allocation, raising fund costs about 0.05 to 0.15 percentage points. The rule would not permit a stand-alone crypto allocation (official's statement via C). (C)
C5. Critics cite complexity, illiquidity and fees, and lockups compared with an average job tenure of about 5 years. (C)
C6. Background: an August 2025 executive order (E.O. 14330, "Democratizing Access to Alternative Assets for 401(k) Investors"); in September the SEC proposed expanding the accredited-investor pool. (C; E.O. title and number from P)
C7. CNBC describes the rule as helping employers "that choose to add" alternatives; existing law does not currently prevent adding them. So no plan is required to offer alternatives. (C, summary)
P1. The March 31, 2026 proposal (91 FR 16088, RIN 1210-AC38, comments were due June 1, 2026) would clarify and provide a safe harbor for a fiduciary's ERISA duty of prudence when selecting designated investment alternatives for a participant-directed individual account plan, including asset-allocation funds that include alternative assets. It implements section 3(c) of Executive Order 14330. (P)
P2. The proposal lists six factors a fiduciary must objectively, thoroughly and analytically consider when selecting designated investment alternatives for the plan menu. A fiduciary that does so would have its judgment on those factors presumed reasonable and entitled to significant deference, so it can rely on it "without undue fear of litigation". (P)
P3. The proposal's definition of "designated investment alternative" does not include brokerage windows, self-directed brokerage accounts or similar arrangements that let participants pick investments beyond those the plan designates. This is a proposal detail; we did not confirm the final text keeps it. (P)
P4. The proposal covers selecting investments for the plan menu; separate existing duties to monitor investments are not replaced (the 1979 Investment Duties Regulation is not disturbed). (P)
M1. Our internal fee-drag model (model.py, output in model-output.json), inputs: $100,000 lump sum, 30 years, 7% assumed gross annual return, no contributions, added fund cost charged on the whole balance each year. Baseline with no added cost ends at $761,226.
M2. Scenario A: 5% private allocation, +0.05 pp fund cost: extra cost $50 in year 1; ending balance $750,626; 30-year cost $10,599; break-even sleeve outperformance 1.0 pp a year.
M3. Scenario B: 10% private allocation, +0.10 pp fund cost: extra cost $100 in year 1; ending balance $740,169; 30-year cost $21,056; break-even 1.0 pp a year.
M4. Scenario C: 15% private allocation, +0.15 pp fund cost: extra cost $150 in year 1; ending balance $729,854; 30-year cost $31,372; break-even 1.0 pp a year.
M5. Break-even = added fee divided by private allocation (0.05/5%, 0.10/10%, 0.15/15% = 1.0 pp), identical in all three by construction; it says the private sleeve would need to beat the public assets it replaces by about 1 pp a year to cover the fee; it says nothing about whether it will.
M6. Walk-away conditions: your plan does not add alternatives (rule is optional); you may leave within about 5 years (lockups, C5); the plan's disclosed fee increase is larger than the allocation times 1 pp.
S1. Site facts: the site's 401(k) calculator is at /retirement/401k-calculator/; related pages: /guides/401k-contribution-limits-2026/ (2026 401(k) contribution limits) and /compare/target-date-fund-vs-sp500/ (target-date fund vs S&P 500).
Unknowns to state plainly: the final rule text; whether the final rule keeps proposal details; which plans will add alternatives; any plan's actual fees, lockup terms, valuation methods; private-asset returns.

## FAQ spec (5 questions, sentence case, each answer leads with the direct answer)
1. Will my employer have to offer private equity in my 401(k)? 2. Which funds would hold private equity in a 401(k)? 3. Can I opt out of private equity in my target-date fund? (state: not covered by our sources; check the plan's fund options and ask the plan administrator; do not invent) 4. What happens to my 401(k) fees if a fund adds private equity? 5. Can I withdraw private equity holdings from my 401(k) early? (liquidity and lockups per C5; plan terms vary; do not invent specifics)

## Internal links allowed (real routes only)
/retirement/401k-calculator/, /guides/401k-contribution-limits-2026/, /compare/target-date-fund-vs-sp500/, /guides/401k-loan-rules/, /guides/how-to-check-your-401k-balance/
