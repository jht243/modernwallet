# Approved Page Assignment: `/guides/aca-id-verification-december-15-deadline/` (`aca-id-verification-december-15-deadline`)
- **Action ID:** `A1` (update existing body text)
- **Active Mindmap Track:** `guide`
- **Title:** Add a first section 'States That Extended the Dec 15 Deadline' (state table, redo notes, modeled 3-scenario days-left table with walk-away counterexample) to /guides/aca-id-verification-december-15-deadline/, update intro, FAQ, takeaway and sources, refresh Publisher's Take.
- **Page Type / Format / Medium:** guide | article section with table | text + comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** Which states extended the ACA Dec 15 deadline after the state marketplace outage, and what must I redo? [verb-only - no PAA, no completions]
- **Working Answer (Col 11):** Georgia and Pennsylvania moved Jan 1 coverage deadlines to Dec 22 and Illinois to Dec 31; Pennsylvania and Illinois users must redo Dec 10 actions; HealthCare.gov states keep Dec 15 (shape: list/figure).
- **Answer Placement (Col 12):** section 1: 'States That Extended the Dec 15 Deadline'

## Demand & Differentiation Context
- **Problem / Gap:** lookup: /guides/aca-id-verification-december-15-deadline - reader goal: finish ACA enrollment by Dec 15 when ID checks stall; page (updated 2026-12-11) has none of the Dec 10-13 state exchange outage extensions. Adjacent-demand evidence (autocomplete estimates, NOT measured): pennie deadline extended 150-1500/mo, georgia access deadline 50-500/mo. No other page covers state extensions. Checked commits: git log of src/data/guides.ts shows the 2026-12-11 creation only.
- **Keyword Evidence:** "SERP not readable this run (no DataForSEO access); fresh news trend, keyword tools lag; news coverage from Inquirer, NBC, state sites."
- **Why New Page / Angle:** Add a first section 'States That Extended the Dec 15 Deadline' (state table, redo notes, modeled 3-scenario days-left table with walk-away counterexample) to /guides/aca-id-verification-december-15-deadline/, update intro, FAQ, takeaway and sources, refresh Publisher's Take.
- **Intent-Based Our Takeaway:** ""

## Eligible Internal & Testing Evidence Pool for Page Type `how-to-or-workflow-guide` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`proprietary_reader_survey` (Completed First-Party & Sister-Site Reader Survey / Poll Data):** Use when an approved completed reader survey from this site or an overlapping sister portfolio site provides real respondent aggregates (N >= 25) relevant to this route.
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs/timelines where multi-scenario break-even or deployment math clarifies the choice.
- **`interactive_tool_or_calculator` (Interactive Calculator / Decision Widget):** Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.

## Phase 3b / Body-Edit Legacy 5-Signal Backfill Requirement (Mandatory on Non-Exempt Existing Pages)
- Because this row refreshes/enriches an existing non-exempt page (`body` edit in `search-gap`, `autocomplete`, `page-1-2`, or `mindmap-pass`), inspect the existing live page before splicing: if the existing page currently lacks ANY of the 5 quality signals — (1) a Paragraph-1 concrete numeric hook WITH unit (`P1_CONCRETE_NUMBER_RE`), (2) a top-half (`<= 40%` offset) `180–240w` (`>= 160w`) 3-scenario internal cost/workload/spec/advisory comparison model + structured `table`, (3) an explicit `walk away if` / `skip ... when` counterexample, (4) a contextual link to any matched site calculator, or (5) a wired 2-sentence (`>= 18` words) *Publisher's Take* in the site's reviewer-notes store on non-medical sites — you **MUST additively backfill every missing 5-Signal element in this same edit** while preserving the existing `<title>`, `<h1>`, `slug`, and existing verified copy (and bumping `updatedDate` / `dateModified`).

## Generate Fresh Page-Specific Reviewer Note (Required — Jonathan Teplitsky)
- **Label:** `Publisher's Take` · **Angle:** Harvard Business School MBA, Amazon/Uber Operating Leader & Licensed Florida Real Estate Agent (#3440355)
- **Verified Career Lines (use ONLY these facts; never invent anecdotes, never cite Dapper Labs, and never restate vendor sticker prices—name a post-month-1 friction point or, on news/claim-ledger pages, which unverified claim or missing price/spec readers should wait on before acting; numbers are optional):**
  - Harvard Business School MBA (2014-2016); B.A. Defense Language Institute Foreign Language Center (2013-2014)
  - Founder & CEO, Layer3Labs (2020-2025): led 15 developers building AI/Web3 tools, marketplaces, and 17 games; grew B2C platform to 1.5M+ users with $0 marketing spend; advised Bowlero, NBCU, Jane Goodall Institute
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Intelligence Analyst, U.S. Department of Homeland Security (2011-2012): evidence-based conflict analysis supporting FBI/DHS agents, federal agencies, and U.S. courts
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/aca-id-verification-december-15-deadline/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/estate-planning/will-cost-calculator",
    "title": "Will Cost Calculator: Attorney vs Online, by State",
    "placementInstruction": "Link and call out `/estate-planning/will-cost-calculator` (Will Cost Calculator: Attorney vs Online, by State) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/estate-planning/prenup-cost-calculator",
    "title": "Prenup Cost Calculator: Attorney Fees by State",
    "placementInstruction": "Link and call out `/estate-planning/prenup-cost-calculator` (Prenup Cost Calculator: Attorney Fees by State) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/probate/fee-calculator",
    "title": "Probate Fee Calculator: What Probate Actually Costs by State",
    "placementInstruction": "Link and call out `/probate/fee-calculator` (Probate Fee Calculator: What Probate Actually Costs by State) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "group-law",
    "publicDescription": "Other law-firm engagements",
    "relationship": "Unnamed client groups",
    "topic": "Legal workflows",
    "workSummary": "Approved experience covers intake, onboarding, engagement letters, Clio, CRM cleanup and outreach. Named projects above may overlap with this group.",
    "possibleUses": "Legal workflow lessons supported by the specific engagement records.",
    "limits": "Do not count this group as additional named clients or invent firm names.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with other law-firm engagements, we saw this exact workflow bottleneck around legal workflows...\" or \"As we saw working with other law-firm engagements, a tool like this fits best when...\"",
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
  }
]
```

## Reviewer Guardrails (Must Respect)
- CR-1: Nevada must not be grouped under an 'extended' row.
- CR-2: Redo language is source-specific.
- CR-3: Reconcile inherited statements with the new section.
- CR-4: Source captures are condensed WebFetch extractions, not verbatim page text.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-writer",
  "route": "/guides/aca-id-verification-december-15-deadline/",
  "readerQuestion": "Which states extended the ACA Dec 15 deadline after the state marketplace outage, and what must I redo? [verb-only - no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/approval-manifest.json",
      "sha256": "fb3cdefeb7d83eab66898eb19cb0a95d6fef0d2cdd22ea1841a328a2f802c980"
    },
    "review": {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/chart-review.json",
      "sha256": "3404b30ba9d5b89f686393df1dbd8bf6553c294a72c40351a6fb8e72330dcd41"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "New section 1, after the intro, top half",
    "reason": "Finite state cases with fixed dates are answered by a scannable table; the reader's own state determines the row",
    "readerInputs": [
      "State of residence"
    ],
    "interaction": {
      "decision": "not-useful",
      "reason": "Five fixed state rows; a lookup table answers it without input widgets. The existing ACA subsidy calculator is linked for cost."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static dates; motion adds nothing"
    }
  },
  "basis": "modeled",
  "decisionGap": "After the Dec 10-13 state exchange outage, readers cannot tell which exchanges moved the Jan 1 deadline, to what date, and what must be redone.",
  "finding": "As of Dec 14, Georgia and Pennsylvania list Dec 22 and Illinois lists Dec 31 for Jan 1 coverage; Pennsylvania and Illinois say Dec 10 actions must be redone; Nevada states Dec 31 with its platform not operational; HealthCare.gov's dates page still lists Dec 15. That leaves 1 day for HealthCare.gov enrollees, 8 for Georgia and Pennsylvania, and 17 for Illinois and Nevada.",
  "conditions": "Dates are as published by each exchange on Dec 14, 2026 and can change. Georgia's release has no redo statement. Nevada's Dec 31 matches its standing date and is not shown to be an extension. Other state exchanges were not verified.",
  "whatWouldChange": "A CMS extension for HealthCare.gov, a new state notice, or Nevada confirming an extension would change the table.",
  "caseSelection": {
    "path": "reports/mindmap-pass/run-2026-12-14-xtrends/evidence/aca-id-verification-december-15-deadline/cases.json",
    "sha256": "7bed244cfb0393a54628965bfad2732d63e95f58f164067a5497f5578e516afa"
  },
  "caseDecisions": "cases.json reviewed; no approved client or operator case overlaps state exchange outage deadlines, so none is used.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/brief.txt",
      "sha256": "d8c6c91701da95313f50eba40cca98c8b0e45306bb932d5e3b767bd8a9fff915"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/coverage-lookup.txt",
      "sha256": "373e7b3d8d77568f0f7e2318d91410d72c0f22aa2e75f23cf0dbc0c330c5c668"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/keyword-volumes.json",
      "sha256": "41fc9ef5252b49e04b670a04e7625129fa926f1cfa8e9b53b82d2b4009675838"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/autocomplete.json",
      "sha256": "401804dd0c2832a49241f615bd05b408a3d7f6eafce1bd98afce4450b2ab8ad1"
    },
    {
      "path": "reports/x-trends/2026-12-14.md",
      "sha256": "d8c6c91701da95313f50eba40cca98c8b0e45306bb932d5e3b767bd8a9fff915"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/georgia-access-press-release.txt",
      "sha256": "21828ca44a8006245d7ecb7c681db71ce90928b8fa1dba8c7372f2a165dde8d0"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/get-covered-illinois-notice.txt",
      "sha256": "6e424c331eae832842ddbfa14a1d7582ef8267e6934d6a07ec1cefa10ff1b142"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/healthcare-gov-dates.txt",
      "sha256": "0a34323778669c26962d7c3bfad4c2bfea4a9540e6a2a4c23383ff2595239587"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/isitahack-vimo-incident.txt",
      "sha256": "d671487e5953b11e325a73a4bf4cc84a9039f13cdf426d416592f0be91fb055c"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/nbc-news-vimo-outage.txt",
      "sha256": "c8a75669633b2116eca517238f961804494ba0ddc8a9da9d76c6d19d6b1c2377"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/nevada-health-link-notice.txt",
      "sha256": "c042d0ce7f78666923003a106fa9a3d38a35101a1e55c80a46522c374a05af21"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/pennie-outage-notice.txt",
      "sha256": "5d942340cb3889a54f185eb270c89d688953a4d0dc16e354beaf9983e31d20a7"
    }
  ],
  "method": "Count calendar days from the Dec 14, 2026 as-of date to each exchange's published deadline for Jan 1 coverage. Deadlines come from saved primary captures in research/sources.",
  "units": "calendar days",
  "limitations": "No product or workflow testing. Counts calendar days only, not processing time or portal capacity. Cause of the outage is unconfirmed and not modeled.",
  "counterexample": "Walk away from waiting on an extension if you use HealthCare.gov or a state exchange not listed: the Dec 15 date still stands on the dates page, with 1 day left.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/run-2026-12-14-xtrends/evidence/aca-id-verification-december-15-deadline/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/evidence/aca-id-verification-december-15-deadline/model.py",
      "sha256": "f55726687fedce325761d0463832dcdeb298f0dd4b35106b3a901e5bf9ed2c0b"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/run-2026-12-14-xtrends/brief.txt",
        "sha256": "d8c6c91701da95313f50eba40cca98c8b0e45306bb932d5e3b767bd8a9fff915"
      },
      {
        "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/georgia-access-press-release.txt",
        "sha256": "21828ca44a8006245d7ecb7c681db71ce90928b8fa1dba8c7372f2a165dde8d0"
      },
      {
        "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/get-covered-illinois-notice.txt",
        "sha256": "6e424c331eae832842ddbfa14a1d7582ef8267e6934d6a07ec1cefa10ff1b142"
      },
      {
        "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/healthcare-gov-dates.txt",
        "sha256": "0a34323778669c26962d7c3bfad4c2bfea4a9540e6a2a4c23383ff2595239587"
      },
      {
        "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/nevada-health-link-notice.txt",
        "sha256": "c042d0ce7f78666923003a106fa9a3d38a35101a1e55c80a46522c374a05af21"
      },
      {
        "path": "reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/pennie-outage-notice.txt",
        "sha256": "5d942340cb3889a54f185eb270c89d688953a4d0dc16e354beaf9983e31d20a7"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/run-2026-12-14-xtrends/evidence/aca-id-verification-december-15-deadline/output.json",
      "sha256": "6b19ef5f159aa6ee41bb3049fd8e94be02fcafa33952db8eb0d6156a47c34a96"
    }
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "asOf": "2026-12-14",
  "rows": [
    {
      "scenario": "HealthCare.gov state",
      "deadline": "2026-12-15",
      "source": "healthcare-gov-dates.txt",
      "daysLeftFromAsOf": 1
    },
    {
      "scenario": "Georgia or Pennsylvania",
      "deadline": "2026-12-22",
      "source": "georgia-access-press-release.txt; pennie-outage-notice.txt",
      "daysLeftFromAsOf": 8
    },
    {
      "scenario": "Illinois",
      "deadline": "2026-12-31",
      "source": "get-covered-illinois-notice.txt",
      "daysLeftFromAsOf": 17
    },
    {
      "scenario": "Nevada (stated deadline, not confirmed as extension)",
      "deadline": "2026-12-31",
      "source": "nevada-health-link-notice.txt",
      "daysLeftFromAsOf": 17
    }
  ],
  "uncoveredDaysIfMissed": 31,
  "counterexample": "A reader in a state not listed here, or on HealthCare.gov, has 1 day; extra days elsewhere do not transfer."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/georgia-access-press-release.txt`
```
URL: https://oci.georgia.gov/press-releases/2026-12-11/georgia-access-announces-enrollment-extension-and-system-maintenance
Retrieved (UTC): 2026-12-14T16:51:02Z
Capture note: WebFetch condensed extraction (verbatim reproduction refused by tool); quoted fragment is exact.
- Dated December 11, 2026. Office of the Commissioner of Insurance and Safety Fire learned late Thursday of unusual activity in some state technology systems nationwide; cited recent reports of fraudulent enrollments through HealthCare.gov; unscheduled maintenance to add security measures; Georgia Access portal temporarily unavailable.
- Exact fragment: "are, therefore, extending the enrollment deadline for January coverage from December 15 to December 22."
- Page does not mention any redo of actions and does not itself say whether Georgia Access is a state-based exchange.

```
### `reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/get-covered-illinois-notice.txt`
```
URL: https://getcovered.illinois.gov/latest-news.html
Retrieved (UTC): 2026-12-14T16:51:02Z
Capture note: WebFetch condensed extraction; quoted fragments exact.
- "was down from December 10-13 to address a security incident"
- "the deadline for January 1 coverage has been extended to December 31."
- "The system did not retain any actions taken on Thursday, December 10." Consumers who applied, enrolled or made updates that day "will need to take those actions again".

```
### `reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/healthcare-gov-dates.txt`
```
URL: https://www.healthcare.gov/quick-guide/dates-and-deadlines/
Retrieved (UTC): 2026-12-14T16:51:02Z
Capture note: WebFetch condensed extraction; quoted fragments exact.
- "Coverage starts for those who enroll in or change plans by December 15 and pay their first premium."
- Open Enrollment ends Jan 15. Page does not discuss state-based marketplaces.

```
### `reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/isitahack-vimo-incident.txt`
```
URL: https://isitahack.com/incidents/2026-12-vimo-state-health-marketplaces-outage.html
Retrieved (UTC): 2026-12-14T16:51:02Z
Capture note: secondary aggregator (untrusted); used only as a pointer. Condensed extraction.
- Dec 10 ~9pm ET Vimo (formerly GetInsured) took exchange systems offline in nine states; status as of Dec 14: PA and IL back; Nevada not operational. Cause unconfirmed (verdict "Still unclear"); CMS via NBC: HealthCare.gov remains operational.
- Not used as a source for any claim in the page; every used fact is traced to a state/NBC/HealthCare.gov source above.

```
### `reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/nbc-news-vimo-outage.txt`
```
URL: https://www.nbcnews.com/tech/security/unusual-cyber-activity-causes-states-take-health-insurance-marketplace-rcna614175
Retrieved (UTC): 2026-12-14T16:51:02Z
Capture note: WebFetch condensed extraction.
- Steve Kopack, NBC News; published Dec. 11, 2026 10:33 PM EST, updated Dec. 12, 2026 3:32 PM EST.
- Marketplace sites offline in at least nine states (NJ, OR, IL, MN, GA, VA, NM, NV, PA); some outages into a third day; officials cited "unusual activity".
- Per Vimo as of Dec 12: restored GA, MN, NJ, NM, OR, VA; working on timelines for IL, NV, PA.
- Extensions named in article: Illinois Dec. 31; Pennsylvania Dec. 22.

```
### `reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/nevada-health-link-notice.txt`
```
URL: https://www.nevadahealthlink.com
Retrieved (UTC): 2026-12-14T16:51:02Z
Capture note: WebFetch condensed extraction; quoted fragments exact.
- "Nevada Health Link's enrollment platform is currently not operational."
- "Nevadans have until 12/31/2026 to enroll or change plans for a January 1, 2027 coverage start date."
- General open enrollment Nov 1 - Jan 15.
Context: Nevada Health Link's 2025 launch release (nevadahealthlink.com/wp-content/uploads/2025/11/NVHL-PR-OEPLaunch-PY26-FINAL.pdf) also set Dec 31 for Jan 1 coverage, so Dec 31 is Nevada's standing date. The brief's "extended to Dec 31" for Nevada is NOT confirmed as an extension: DROPPED as an extension claim; kept only as Nevada's stated deadline plus outage status.

```
### `reports/mindmap-pass/run-2026-12-14-xtrends/research/sources/pennie-outage-notice.txt`
```
URL: https://www.pennie.com
Retrieved (UTC): 2026-12-14T16:51:02Z
Capture note: WebFetch condensed extraction; quoted fragments exact.
- Banner: "The Pennie system was down from Dec 10 – Dec 13 to address a cyber security incident, but it is now safely back online."
- "Due to this outage, the deadline for Jan 1 coverage has been extended until Dec 22."
- "If you enrolled or made updates on Dec 10, you will need to take those actions again."
Corroboration: Philadelphia Inquirer (https://www.inquirer.com/health/pennie-down-cybersecurity-extended-enrollment-deadline-20261212.html, Dec 12 2026): Pennie "extended the deadline to enroll for 2027 coverage by a week, until Dec. 22".

```
