# Approved Page Assignment: `/social-security-payment-schedule-calculator/` (`social-security-payment-schedule-calculator`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** Social Security Payment Date Calculator for 2027
- **Page Type / Format / Medium:** calculator | calculator - date depends on birth day, claim date and SSI status | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** When will my Social Security payment arrive each month in 2027? [PAA unread - no DataForSEO key; ac 30 question completions, how/is pattern: how does social security payment schedule work, is social security payment schedule changing]
- **Working Answer (Col 11):** Retirement and disability benefits are paid on the second, third or fourth Wednesday for birth days 1-10, 11-20 and 21-31; people paid on the 3rd (pre-May 1997 claims or SSI too) and SSI-only recipients (1st) move to the prior non-holiday day when the date lands on a weekend or holiday. Shape: figure.
- **Answer Placement (Col 12):** section 1: "Social Security Payment Date Calculator" (tool with opening answer above it)

## Demand & Differentiation Context
- **Problem / Gap:** Direct-intent calculator gap (lookup: no match for payment schedule; /guides/social-security-changes-2027 and /guides/2027-ssdi-cola cover COLA amounts not payment dates (grep for payment schedule titles: none)). Cluster evidence: Primary: december 2025 social security 33,100 (KD 39); social security and ssi august payment schedules are now available 18,100 (KD 30). Intake cached 2026-11-15.
- **Keyword Evidence:** "Primary: december 2025 social security 33,100 (KD 39); social security and ssi august payment schedules are now available 18,100 (KD 30). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/)."
- **Why New Page / Angle:** lookup: no match for payment schedule; /guides/social-security-changes-2027 and /guides/2027-ssdi-cola cover COLA amounts not payment dates (grep for payment schedule titles: none). No commits touch the route.
- **Intent-Based Our Takeaway:** "Find your birth-day group and read your 2027 dates; if SSA schedule PDF differs for a month, SSA prevails. Not for individual benefit amounts or eligibility questions."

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
  - Intelligence Analyst, U.S. Department of Homeland Security (2011-2012): evidence-based conflict analysis supporting FBI/DHS agents, federal agencies, and U.S. courts
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/social-security-payment-schedule-calculator/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/retirement/social-security-retirement-calculator",
    "title": "Social Security Retirement Calculator: Add SSA Benefits to Your Plan",
    "placementInstruction": "Link and call out `/retirement/social-security-retirement-calculator` (Social Security Retirement Calculator: Add SSA Benefits to Your Plan) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/retirement/early-retirement-calculator",
    "title": "Early Retirement Calculator: Are You Ready to Retire Early?",
    "placementInstruction": "Link and call out `/retirement/early-retirement-calculator` (Early Retirement Calculator: Are You Ready to Retire Early?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/budget/50-30-20-budget-calculator",
    "title": "50/30/20 Budget Calculator",
    "placementInstruction": "Link and call out `/budget/50-30-20-budget-calculator` (50/30/20 Budget Calculator) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-063",
    "publicDescription": "A fractional-loan investment business",
    "relationship": "Client projects",
    "topic": "Financial services",
    "workSummary": "Approved record identifies a finance-sector engagement; detailed deliverables are not specified.",
    "possibleUses": "Finance-sector implementation experience, only at the supported level of detail.",
    "limits": "Approved description and exact quotes only. Do not add new measurements, dates, performance results or a current operating scale.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A fractional-loan investment business, we saw this exact workflow bottleneck around financial services...\" or \"As we saw working with A fractional-loan investment business, a tool like this fits best when...\"",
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
1. **Social Security Payment Date Calculator** — Tool: birth day, group (Wednesday cycle / 3rd / SSI 1st), outputs all 12 2027 dates
2. **How SSA Assigns Your Payment Day** — Birth-day rule, pre-1997 and SSI exceptions, survivor rule
3. **2027 Payment Calendar** — Table of the three Wednesday cycles plus 1st and 3rd by month
4. **If Your Payment Is Late** — What SSA says to do (verify on ssa.gov)
5. **FAQs** — PAA: can I change my date, why did I get paid early

## Approved Internal Outbound Links
- {"source": "/social-security-payment-schedule-calculator/", "target": "/social-security-cola-calculator/", "section": "Amount after COLA", "anchor": "Social Security COLA calculator", "purpose": "Reader continues to the related existing page", "inspection": {"path": "src/data/calculators.ts", "sha256": "8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979"}}
- {"source": "/social-security-payment-schedule-calculator/", "target": "/social-security-break-even-calculator/", "section": "Claiming age", "anchor": "break-even calculator", "purpose": "Reader continues to the related existing page", "inspection": {"path": "src/data/calculators.ts", "sha256": "8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979"}}

## Reviewer Guardrails (Must Respect)
- F1
- F2
- F3
- F4
- F5
- F6
- F7

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"calculated"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write-b1",
  "route": "/social-security-payment-schedule-calculator/",
  "readerQuestion": "When will my Social Security payment arrive each month in 2027? [PAA unread - no DataForSEO key; ac 30 question completions, how/is pattern: how does social security payment schedule work, is social security payment schedule changing]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/approval-manifest.json",
      "sha256": "cc9842849aa1d0ce7328848db9814002943ceae33a5c4faa1daf5234ad28d5f7"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/chart-review.json",
      "sha256": "17e15adb46828564bb43d903ab72d846625bdfe37417129cdf8ad44ff1155c3d"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Page top, directly under the opening answer",
    "reason": "The reader's own inputs change the answer.",
    "readerInputs": [
      "See tool inputs in brief"
    ],
    "interaction": {
      "decision": "build",
      "reason": "Birth day and benefit type change every date; a single static table cannot answer for each reader"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static result cards answer faster; no sequence needs motion."
    }
  },
  "basis": "calculated",
  "decisionGap": "Readers searching for December 2025 or monthly Social Security payment dates cannot find, on this site, which Wednesday or day of the month applies to them and when a weekend or holiday moves the payment.",
  "finding": "By 20 CFR 404.1807, Title II benefits go out on the second, third or fourth Wednesday for an insured worker born on days 1 to 10, 11 to 20 and 21 to 31. Benefits for applications filed before May 1, 1997, and several other groups are paid on the 3rd, and SSI is paid on the 1st under 20 CFR 416.502. In 2027 none of the 36 Wednesday dates is moved by a holiday. The 3rd moves in January (to Thursday, December 31, 2026), April (April 2), July (July 2) and October (October 1). SSI moves in January (December 31, 2026), May (April 30) and August (July 30).",
  "conditions": "Rule-based dates from the regulations and the statutory holiday list, 5 U.S.C. 6103(a), by statutory date. The tool does not read SSA's published schedule, individual benefit amounts or eligibility, and covers the assigned payment day, not one-off early or late payments. Survivor and dependent benefits follow the insured worker's birth day.",
  "whatWouldChange": "A different assigned payment day on the SSA notice, a new Federal holiday, a change to the regulations or a different SSA published schedule would change the dates. SSA's schedule prevails if it differs.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/social-security-payment-schedule-calculator/cases.json",
    "sha256": "dec806994cd0f77bddefbdad8133c96b05db8f6518f5627d412e8f9418675fb3"
  },
  "caseDecisions": "Retrieved records in cases.json were reviewed. None is a client observation about this calculation or a tested outcome, so no named or anonymized client case is used in the page; the editorial 'we' is limited to the internal calculation described in provenance.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/brief.md",
      "sha256": "013adf3fd252856e3da6e036a4685814cb42767592c0be250284beafa09a0ee4"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/coverage-lookup.txt",
      "sha256": "2a21cbc47acfb325baea71356cb4e1a53533a17342e3dc4554cf14fc767d273f"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/cluster-dispositions.json",
      "sha256": "d3d3c9fec0525cfe7b74fc8632a965fa644720f3816bdf0c39d47a1e6b0bc082"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/serp.json",
      "sha256": "27faeef906646abd31d6bc60f959788bee6773d632f0593ce2f6a6f80759648b"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/ssa-payment-dates.txt",
      "sha256": "97c395fe6d3468d1a710742e69e3924c14b2713d0b186d554c5e9ed1a3250b42"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfr-404-1807.txt",
      "sha256": "9c591baf3bc0e757e4d0eb53a79b641624692aff274630641b9243076da8dea4"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfr-416-502.txt",
      "sha256": "8fc0201cf772a8512b5ef9a7d48f25cc9bebde55b086c8212d7b5b81f2eb63f0"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/poms-gn-02401-035.txt",
      "sha256": "6a093fc62c75d716350e9ff07e4351dc0be725f3fd901de3ec6b75f6b65fbcbc"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/usc-5-6103.txt",
      "sha256": "b820f0dff4bc09896109ca56aac3551b41c0a64e19b21d1f36f306b789734fe5"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "src/components/SocialSecurityPaymentDateCalculator.tsx",
      "sha256": "9d6016baf2260577615d5b5d178ded2a56fa168d0dcdfcac799afccf16a9c593"
    },
    {
      "path": "src/lib/ss-payment-dates.ts",
      "sha256": "47eb43659b174b56ed2d10717c94e93af9f55154eef2c7dbe444e4a4a18b3ba7"
    },
    {
      "path": "scripts/test-ss-payment-dates.mjs",
      "sha256": "3424427fb907a7e7ccda324b6823111bbe3fd08e6be0f4ecb93a9ec3018f0fa4"
    }
  ],
  "method": "Python model (model.py, independent of the TypeScript engine) builds the nth-Wednesday, 3rd and 1st dates for 2027, computes the statutory holiday dates and moves any weekend or holiday date to the first preceding day that is neither. scripts/test-ss-payment-dates.mjs checks the TypeScript engine against the same rule outputs and 2026 spot checks.",
  "units": "calendar dates",
  "limitations": "Not SSA's 2027 payment-schedule PDF (ssa.gov blocked automated capture in this run), so no claim is made that it was read. Does not cover Medicare Part B premium deduction, benefit amounts, SSI state supplements, representative-payee delays or direct-express timing.",
  "counterexample": "If the SSA notice assigns a different payment day, or SSA's own schedule shows a different date for a month, follow SSA. The tool is also wrong for anyone whose payment day was reassigned for a reason it does not model.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/social-security-payment-schedule-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/social-security-payment-schedule-calculator/model.py",
      "sha256": "ee2f88d9467ce8e1ff0c72d1dac508744ce12493294d35ea6d22b3b5eed47c50"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/brief.md",
        "sha256": "013adf3fd252856e3da6e036a4685814cb42767592c0be250284beafa09a0ee4"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfr-404-1807.txt",
        "sha256": "9c591baf3bc0e757e4d0eb53a79b641624692aff274630641b9243076da8dea4"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfr-416-502.txt",
        "sha256": "8fc0201cf772a8512b5ef9a7d48f25cc9bebde55b086c8212d7b5b81f2eb63f0"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/poms-gn-02401-035.txt",
        "sha256": "6a093fc62c75d716350e9ff07e4351dc0be725f3fd901de3ec6b75f6b65fbcbc"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/usc-5-6103.txt",
        "sha256": "b820f0dff4bc09896109ca56aac3551b41c0a64e19b21d1f36f306b789734fe5"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/social-security-payment-schedule-calculator/output.json",
      "sha256": "de2a5b1bfa2bc1ab1e830170d57710daa7a7ba3a7f41796db00579b55186b590"
    }
  },
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Calculated from primary-source rules (20 CFR 404.1807, 20 CFR 416.502, SSA POMS GN 02401.035, 5 U.S.C. 6103); no testing of SSA systems or client observation is claimed.",
    "publicMethod": "In our internal calculation we applied 20 CFR 404.1807 and 20 CFR 416.502 to every 2027 month for each payment group and checked the Federal holiday dates under 5 U.S.C. 6103. Readers can verify any month by selecting the same group and birth day in the calculator above.",
    "placement": "Top half, in the opening answer section directly under the calculator, then repeated in Our Takeaway"
  },
  "takeaway": "Find your birth-day group and read your 2027 dates; if SSA schedule PDF differs for a month, SSA prevails. Not for individual benefit amounts or eligibility questions."
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "method": "Wednesday group by insured birth day (1-10 = 2nd, 11-20 = 3rd, 21-31 = 4th Wednesday); 3rd-of-month group; SSI on the 1st. Any date on a Saturday, Sunday or 5 USC 6103(a) holiday moves to the first preceding day that is not one.",
  "units": "calendar dates (ISO 8601), 2027",
  "holidays2027": [
    "2027-01-01",
    "2027-01-18",
    "2027-02-15",
    "2027-05-31",
    "2027-06-19",
    "2027-07-04",
    "2027-09-06",
    "2027-10-11",
    "2027-11-11",
    "2027-11-25",
    "2027-12-25"
  ],
  "wednesday2nd": [
    {
      "month": 1,
      "scheduled": "2027-01-13",
      "paid": "2027-01-13",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 2,
      "scheduled": "2027-02-10",
      "paid": "2027-02-10",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 3,
      "scheduled": "2027-03-10",
      "paid": "2027-03-10",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 4,
      "scheduled": "2027-04-14",
      "paid": "2027-04-14",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 5,
      "scheduled": "2027-05-12",
      "paid": "2027-05-12",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 6,
      "scheduled": "2027-06-09",
      "paid": "2027-06-09",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 7,
      "scheduled": "2027-07-14",
      "paid": "2027-07-14",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 8,
      "scheduled": "2027-08-11",
      "paid": "2027-08-11",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 9,
      "scheduled": "2027-09-08",
      "paid": "2027-09-08",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 10,
      "scheduled": "2027-10-13",
      "paid": "2027-10-13",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 11,
      "scheduled": "2027-11-10",
      "paid": "2027-11-10",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 12,
      "scheduled": "2027-12-08",
      "paid": "2027-12-08",
      "weekday": "Wednesday",
      "moved": false
    }
  ],
  "wednesday3rd": [
    {
      "month": 1,
      "scheduled": "2027-01-20",
      "paid": "2027-01-20",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 2,
      "scheduled": "2027-02-17",
      "paid": "2027-02-17",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 3,
      "scheduled": "2027-03-17",
      "paid": "2027-03-17",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 4,
      "scheduled": "2027-04-21",
      "paid": "2027-04-21",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 5,
      "scheduled": "2027-05-19",
      "paid": "2027-05-19",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 6,
      "scheduled": "2027-06-16",
      "paid": "2027-06-16",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 7,
      "scheduled": "2027-07-21",
      "paid": "2027-07-21",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 8,
      "scheduled": "2027-08-18",
      "paid": "2027-08-18",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 9,
      "scheduled": "2027-09-15",
      "paid": "2027-09-15",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 10,
      "scheduled": "2027-10-20",
      "paid": "2027-10-20",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 11,
      "scheduled": "2027-11-17",
      "paid": "2027-11-17",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 12,
      "scheduled": "2027-12-15",
      "paid": "2027-12-15",
      "weekday": "Wednesday",
      "moved": false
    }
  ],
  "wednesday4th": [
    {
      "month": 1,
      "scheduled": "2027-01-27",
      "paid": "2027-01-27",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 2,
      "scheduled": "2027-02-24",
      "paid": "2027-02-24",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 3,
      "scheduled": "2027-03-24",
      "paid": "2027-03-24",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 4,
      "scheduled": "2027-04-28",
      "paid": "2027-04-28",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 5,
      "scheduled": "2027-05-26",
      "paid": "2027-05-26",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 6,
      "scheduled": "2027-06-23",
      "paid": "2027-06-23",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 7,
      "scheduled": "2027-07-28",
      "paid": "2027-07-28",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 8,
      "scheduled": "2027-08-25",
      "paid": "2027-08-25",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 9,
      "scheduled": "2027-09-22",
      "paid": "2027-09-22",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 10,
      "scheduled": "2027-10-27",
      "paid": "2027-10-27",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 11,
      "scheduled": "2027-11-24",
      "paid": "2027-11-24",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 12,
      "scheduled": "2027-12-22",
      "paid": "2027-12-22",
      "weekday": "Wednesday",
      "moved": false
    }
  ],
  "third": [
    {
      "month": 1,
      "scheduled": "2027-01-03",
      "paid": "2026-12-31",
      "weekday": "Thursday",
      "moved": true
    },
    {
      "month": 2,
      "scheduled": "2027-02-03",
      "paid": "2027-02-03",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 3,
      "scheduled": "2027-03-03",
      "paid": "2027-03-03",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 4,
      "scheduled": "2027-04-03",
      "paid": "2027-04-02",
      "weekday": "Friday",
      "moved": true
    },
    {
      "month": 5,
      "scheduled": "2027-05-03",
      "paid": "2027-05-03",
      "weekday": "Monday",
      "moved": false
    },
    {
      "month": 6,
      "scheduled": "2027-06-03",
      "paid": "2027-06-03",
      "weekday": "Thursday",
      "moved": false
    },
    {
      "month": 7,
      "scheduled": "2027-07-03",
      "paid": "2027-07-02",
      "weekday": "Friday",
      "moved": true
    },
    {
      "month": 8,
      "scheduled": "2027-08-03",
      "paid": "2027-08-03",
      "weekday": "Tuesday",
      "moved": false
    },
    {
      "month": 9,
      "scheduled": "2027-09-03",
      "paid": "2027-09-03",
      "weekday": "Friday",
      "moved": false
    },
    {
      "month": 10,
      "scheduled": "2027-10-03",
      "paid": "2027-10-01",
      "weekday": "Friday",
      "moved": true
    },
    {
      "month": 11,
      "scheduled": "2027-11-03",
      "paid": "2027-11-03",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 12,
      "scheduled": "2027-12-03",
      "paid": "2027-12-03",
      "weekday": "Friday",
      "moved": false
    }
  ],
  "ssi": [
    {
      "month": 1,
      "scheduled": "2027-01-01",
      "paid": "2026-12-31",
      "weekday": "Thursday",
      "moved": true
    },
    {
      "month": 2,
      "scheduled": "2027-02-01",
      "paid": "2027-02-01",
      "weekday": "Monday",
      "moved": false
    },
    {
      "month": 3,
      "scheduled": "2027-03-01",
      "paid": "2027-03-01",
      "weekday": "Monday",
      "moved": false
    },
    {
      "month": 4,
      "scheduled": "2027-04-01",
      "paid": "2027-04-01",
      "weekday": "Thursday",
      "moved": false
    },
    {
      "month": 5,
      "scheduled": "2027-05-01",
      "paid": "2027-04-30",
      "weekday": "Friday",
      "moved": true
    },
    {
      "month": 6,
      "scheduled": "2027-06-01",
      "paid": "2027-06-01",
      "weekday": "Tuesday",
      "moved": false
    },
    {
      "month": 7,
      "scheduled": "2027-07-01",
      "paid": "2027-07-01",
      "weekday": "Thursday",
      "moved": false
    },
    {
      "month": 8,
      "scheduled": "2027-08-01",
      "paid": "2027-07-30",
      "weekday": "Friday",
      "moved": true
    },
    {
      "month": 9,
      "scheduled": "2027-09-01",
      "paid": "2027-09-01",
      "weekday": "Wednesday",
      "moved": false
    },
    {
      "month": 10,
      "scheduled": "2027-10-01",
      "paid": "2027-10-01",
      "weekday": "Friday",
      "moved": false
    },
    {
      "month": 11,
      "scheduled": "2027-11-01",
      "paid": "2027-11-01",
      "weekday": "Monday",
      "moved": false
    },
    {
      "month": 12,
      "scheduled": "2027-12-01",
      "paid": "2027-12-01",
      "weekday": "Wednesday",
      "moved": false
    }
  ],
  "movedDates2027": {
    "third": [
      {
        "month": 1,
        "scheduled": "2027-01-03",
        "paid": "2026-12-31",
        "weekday": "Thursday",
        "moved": true
      },
      {
        "month": 4,
        "scheduled": "2027-04-03",
        "paid": "2027-04-02",
        "weekday": "Friday",
        "moved": true
      },
      {
        "month": 7,
        "scheduled": "2027-07-03",
        "paid": "2027-07-02",
        "weekday": "Friday",
        "moved": true
      },
      {
        "month": 10,
        "scheduled": "2027-10-03",
        "paid": "2027-10-01",
        "weekday": "Friday",
        "moved": true
      }
    ],
    "ssi": [
      {
        "month": 1,
        "scheduled": "2027-01-01",
        "paid": "2026-12-31",
        "weekday": "Thursday",
        "moved": true
      },
      {
        "month": 5,
        "scheduled": "2027-05-01",
        "paid": "2027-04-30",
        "weekday": "Friday",
        "moved": true
      },
      {
        "month": 8,
        "scheduled": "2027-08-01",
        "paid": "2027-07-30",
        "weekday": "Friday",
        "moved": true
      }
    ]
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-06-keyword-gap/brief.md`
```
> Source: weekly competitor keyword-gap pull for https://www.themodernwallet.com (competitors: calculator.net, bankrate.com, nerdwallet.com, smartasset.com, investopedia.com, mortgagecalculator.org, ramseysolutions.com, fidelity.com, themodestwallet.com). Every cluster row preserves 100% of discovered keywords (`Primary Keyword` + all `Supporting Variants`) with measured volume/KD from the gap engine — use those figures, do not re-pull them, and never drop `adjacent` or supporting variants (carry every member keyword of an approved cluster into the page's supporting keywords). Evaluate dispositions at the SERP-intent cluster level rather than repeating duplicate prose per spelling inflection.
> Unattended run: save the chart to `reports/mindmap-pass/2026-12-06-keyword-gap.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.
>
> Site notes: heavily calculator-led; where a gap keyword is best served by a CALCULATOR, build the tool. YMYL finance guardrail: never invent rates/limits/thresholds; cite official sources; no individualized advice. Data cached (21d old, DFS/SEMRUSH cache); keyword-gap.json at reports/seo-research/keyword-gap.json. Prior keyword-gap run: 2026-11-15 (dedup against it and recent commits). Exclude brand/navigational competitor-product queries (e.g. credit karma, rocket mortgage, zillow/nerdwallet/bankrate-branded calculators) unless a credible independent page exists; insurance-product head terms are off-mission unless a calculator/decision tool fits.

# Clustered Competitor Keyword Gap — themodernwallet.com

- **Competitors (9):** calculator.net, bankrate.com, nerdwallet.com, smartasset.com, investopedia.com, mortgagecalculator.org, ramseysolutions.com, fidelity.com, themodestwallet.com
- **Total raw gap keywords preserved (0 cut):** 473 across **411** SERP-intent clusters

| # | Primary Keyword | Intent | Tier | Combined Vol (Primary) | Min KD | Comps | Supporting Variants (include ALL on target page & inventory) | Pre-Matched Existing Route(s) |
|---:|---|---|---|---:|---:|---:|---|---|
| 1 | credit cards | general | adjacent | 2919000 (1830000) | 66.0 | 3 | best credit cards (823000); credit card (165000); best credit cards 2026 (60500); best credit cards 2025 (40500) | `business-credit-card-with-ein-only` (src/data/guides-business.ts); `does-closing-a-credit-card-hurt-your-credit-score` (src/data/guides.ts) |
| 2 | social security | general | adjacent | 4090000 (4090000) | 90.0 | 2 | — | `2027-ssdi-cola` (src/data/guides.ts); `social-security-changes-2027` (src/data/guides.ts) |
| 3 | term life insurance | general | adjacent | 1500000 (1500000) | 70.0 | 3 | — | `whole-life-vs-term-life-insurance` (src/data/comparisons.ts); `term-life-vs-universal-life-insurance` (src/data/comparisons.ts) |
| 4 | how to budget | general | core | 1000000 (550000) | 59.0 | 3 | budget (450000) | `how-to-make-a-budget` (src/data/guides.ts); `how-to-budget-with-irregular-income` (src/data/guides.ts) |
| 5 | credit karma | general | adjacent | 3350000 (3350000) | 85.0 | 1 | — | none (new-page candidate) |
| 6 | best insurance | general | adjacent | 1000000 (550000) | 53.0 | 2 | insurance (450000) | `how-much-life-insurance-do-i-need` (src/data/guides.ts); `borrowing-against-life-insurance` (src/data/guides.ts) |
| 7 | whole life insurance | general | adjacent | 1220000 (1220000) | 67.0 | 2 | — | `whole-life-vs-term-life-insurance` (
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/coverage-lookup.txt`
```
coverage_lookup: 12 candidate(s) vs 941 repo pages / 967 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1454 past-chart lines

### /apr-calculator/  — row - · create new content
keyword: apr calculator; interest rate calculator
reader question (new page intent): How do I calculate the APR of a loan with fees?
lookup terms: apr interest rate   format cues: calculator

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /compare/factor-rate-vs-interest-rate  [in sitemap · src/data/comparisons-business.ts · topic match 0.67 on interest rate]
    title: Factor Rate vs Interest Rate: Key Differences
    desc:  Factor rate vs interest rate: a 1.40 factor on $100,000 is a fixed $40,000 fee (~95% APR). See why a factor rate never shrinks and APR does.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-23-trend-lane-c.md [table] | [coverage / top-10] Lane B: 'rule of 78 calculator' (0 clicks, 3 impr, pos 64.33) is UNCOVERED. Lens 1 direct intent; Lens 2 cluster 'Rule of 78 loan interest': rule of 78 1,000/mo; what is the rule of 78 210; rule of 
- 2026-11-23-xtrends.md [table] | Lens 1 direct intent + news-driven (brief bullet 2). Autocomplete (estimate, NOT measured): 'credit card interest cap trump', 'credit card interest cap when does it start' (31 completions). lookup: EXACT SLUG /credit-c
- 2026-11-25-autocomplete.md [table] | lens 1/2: 'debt payoff calculator' cluster, 181 completions + 65 template/planner variants (avalanche, snowball, multiple loans/cards, extra payments, biweekly, lump sum, how long, payoff date). Source: estimate (autoc
- 2026-11-25-autocomplete.md [table] | lens 1/2: 'compound interest calculator excel / google sheets / formula / spreadsheet / template' 28 completions. Source: estimate (autocomplete) NOT measured. lookup: /investing/compound-interest-calculator/ is a web 
- 2026-11-25-autocomplete.md [table] | lens 1/2: 'mortgage calculator <state> / with taxes and insurance / property tax / escrow' 90 completions across ~45 states. Source: estimate (autocomplete) NOT measured. lookup: /mortgage/piti-calculator generic; no s
- 2026-12-03-xtrends.md [table] | News-driven plus evergreen: a More Perfect Union exposé (Dec 2) on rent-splitting apps went viral; NCLC's 2026 comments report Flex charges a $5.99 subscription, a 0.5% processing fee on all rent and a 3% split fee on 
Commits naming the topic: none
Same run overlap: none

### /sales-tax-calculator/  — row - · create new content
keyword: sales tax calculator
reader question (new page intent): How do I add or back out sales tax from a price?
lookup terms: sale tax   format cues: calculator pricing

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /compare/sales-tax-vs-use-tax  [in sitemap · src/data/comparisons.ts · topic match 1.0 on sale tax]
    title: Sales Tax vs. Use Tax: What's the Difference?
    desc:  Sales tax vs. use tax explained: who collects each, when use tax applies to online purchases, and how to report it on your state return.
- /guides/sales-tax-holidays-guide  [in sitemap · src/data/guides.ts · topic match 1.0 on sale tax]
    title: Sales Tax Holidays: Do They Actually Save You Money?
    desc:  How state sales tax holidays work, what typically qualifies, the real math on savings, and how to find 
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/cluster-dispositions.json`
```
[
{
"n": 1,
"primary": "credit cards",
"intent": "general",
"vol": 2919000,
"kd": 66.0,
"variants": [
"best credit cards",
"credit card",
"best credit cards 2026",
"best credit cards 2025"
],
"pre": "`business-credit-card-with-ein-only` (src/data/guides-business.ts); `does-closing-a-credit-card-hurt-your-credit-score` (src/data/guides.ts)",
"disposition": "DROP-BRAND",
"reason": "retailer/issuer credit card brand navigational query (login/apply intent)"
},
{
"n": 2,
"primary": "social security",
"intent": "general",
"vol": 4090000,
"kd": 90.0,
"variants": [],
"pre": "`2027-ssdi-cola` (src/data/guides.ts); `social-security-changes-2027` (src/data/guides.ts)",
"disposition": "DEFERRED-OR-UNWINNABLE",
"reason": "head term unwinnable (KD>=50 with institutional SERPs) or needs vendor/rate/statistics data not retrievable this run (personal-loan and HYSA roundups need verified APRs; gold IRA, BLS average salary and Fed DFA tables not fetched); reconsider with GSC evidence"
},
{
"n": 3,
"primary": "term life insurance",
"intent": "general",
"vol": 1500000,
"kd": 70.0,
"variants": [],
"pre": "`whole-life-vs-term-life-insurance` (src/data/comparisons.ts); `term-life-vs-universal-life-insurance` (src/data/comparisons.ts)",
"disposition": "COVERED-PARTIAL",
"reason": "/life-insurance-needs/ and life vs term comparisons serve the decision intent; head term unwinnable (KD>=67, insurer-dominated)"
},
{
"n": 4,
"primary": "how to budget",
"intent": "general",
"vol": 1000000,
"kd": 59.0,
"variants": [
"budget"
],
"pre": "`how-to-make-a-budget` (src/data/guides.ts); `how-to-budget-with-irregular-income` (src/data/guides.ts)",
"disposition": "COVERED-PARTIAL",
"reason": "existing guide/spoke/comparison is the topical home (see pre-match and slug check); head/informational term not a calculator gap; no-addition (metadata/links are GSC-gated Phase 2 work)"
},
{
"n": 5,
"primary": "credit karma",
"intent": "general",
"vol": 3350000,
"kd": 85.0,
"variants": [],
"pre": "none (new-page candidate)",
"disposition": "DROP-OFFMISSION",
"reason": "brand navigational, foreign-jurisdiction, or off-mission service/head term with no calculator fit"
},
{
"n": 6,
"primary": "best insurance",
"intent": "general",
"vol": 1000000,
"kd": 53.0,
"variants": [
"insurance"
],
"pre": "`how-much-life-insurance-do-i-need` (src/data/guides.ts); `borrowing-against-life-insurance` (src/data/guides.ts)",
"disposition": "DROP-OFFMISSION",
"reason": "insurance product head/quote term: off-mission per brief unless a decision tool fits; none identified"
},
{
"n": 7,
"primary": "whole life insurance",
"intent": "general",
"vol": 1220000,
"kd": 67.0,
"variants": [],
"pre": "`whole-life-vs-term-life-insurance` (src/data/comparisons.ts); `whole-life-vs-universal-life-insurance` (src/data/comparisons.ts)",
"disposition": "COVERED-PARTIAL",
"reason": "/life-insurance-needs/ and life vs term comparisons serve the decision intent; head term unwinnable (KD>=67, insurer-dominated)"
},
{
"n": 8,
"primary": "disability insurance",
"intent": "general",
"vol": 1220000,
"kd": 70.0,
"variants": [],
"pre": "`short-term-vs-long-term-disability-insurance` (src/data/comparisons.ts)",
"disposition": "COVERED-PARTIAL",
"reason": "/life-insurance-needs/ and life vs term comparisons serve the decision intent; head term unwinnable (KD>=67, insurer-dominated)"
},
{
"n": 9,
"primary": "estate planning lawyer",
"intent": "general",
"vol": 823000,
"kd": 24.0,
"variants": [],
"pre": "`first-time-estate-planning` (src/da
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/serp.json`
```
{
 "rows": [
  {
   "keyword": "apr calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "sales tax calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "social security payment schedule",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "full retirement age",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "tax filing deadline",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "usda loan calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "compare mortgage offers",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "home equity loan calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "dave ramsey investment calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "50 year mortgage calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "create a budget spreadsheet",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "property tax calculator",
   "verdict": "unread",
   "evidence": "SERP read failed: DataForSEO unavailable \u2014 no SERP read possible",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  }
 ],
 "cost": "DataForSEO: 0 calls, $0.00000 of $2.00 budget"
}
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/ssa-payment-dates.txt`
```
URL: https://www.ssa.gov/kc/rp_paybenefits.htm ; https://www.ssa.gov/OP_Home/cfr20/404/404-1807.htm ; https://www.ssa.gov/pubs/ES-05-10931-2027.pdf
RETRIEVED_UTC: 2026-12-06T08:11:09Z
PROVENANCE: ssa.gov returns HTTP 403 from this environment. Text below is the ssa.gov-restricted WebSearch result summary, NOT verbatim. WRITE/AUDIT must re-verify against ssa.gov or the published SSA 2027 payment schedule PDF before publication.
Rule: insured individuals born 1st-10th are paid the second Wednesday of the month; 11th-20th the third Wednesday; 21st-31st the fourth Wednesday. If the scheduled day is a federal legal holiday, payment is made on the first preceding day that is not a federal legal holiday. Benefits are paid on the 3rd of the month for people who were receiving or applied for benefits on or before April 30, 1997, or who also receive SSI. SSI-only recipients are paid on the 1st. Survivor benefits follow the deceased worker's birth date.

```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfr-404-1807.txt`
```
URL: https://www.law.cornell.edu/cfr/text/20/404.1807
RETRIEVED_UTC: 2026-12-06
SOURCE: 20 CFR 404.1807 (verbatim text captured via curl, whitespace flattened)

§ 404.1807 Monthly payment day. (a) General. Once we have made a determination or decision that you are entitled to recurring monthly benefits , you will be assigned a monthly payment day. Thereafter, any recurring monthly benefits which are payable to you will be certified to the Managing Trustee for delivery on or before that day of the month as part of our certification under § 404.1805(a)(3) . Except as provided in paragraphs (c)(2) through (c)(6) of this section , once you have been assigned a monthly payment day, that day will not be changed. (b) Assignment of payment day. (1) We will assign the same payment day for all individuals who receive benefits on the earnings record of a particular insured individual. (2) The payment day will be selected based on the day of the month on which the insured individual was born. Insured individuals born on the 1st through the 10th of the month will be paid on the second Wednesday of each month. Insured individuals born on the 11th through the 20th of the month will be paid on the third Wednesday of each month. Insured individuals born after the 20th of the month will be paid on the fourth Wednesday of each month. See paragraph (c) of this section for exceptions. (3) We will notify you in writing of the particular monthly payment day that is assigned to you . (c) Exceptions. (1) If you or any other person became entitled to benefits on the earnings record of the insured individual based on an application filed before May 1, 1997, you will continue to receive your benefits on the 3rd day of the month (but see paragraph (c)(6) of this section ). All persons who subsequently become entitled to benefits on that earnings record will be assigned to the 3rd day of the month as the monthly payment day. (2) If you or any other person become entitled to benefits on the earnings record of the insured individual based on an application filed after April 30, 1997, and also become entitled to Supplemental Security Income (SSI) benefits or have income which is deemed to an SSI beneficiary (per § 416.1160 ), all persons who are or become entitled to benefits on that earnings record will be assigned to the 3rd day of the month as the monthly payment day. We will notify you in writing if your monthly payment day is being changed to the 3rd of the month due to this provision. (3) If you or any other person become entitled to benefits on the earnings record of the insured individual based on an application filed after April 30, 1997, and also reside in a foreign country, all persons who are or become entitled to benefits on that earnings record will be assigned to the 3rd day of the month as the monthly payment day. We will notify you in writing if your monthly payment day is being changed to the 3rd of the month due to this provision. (4) If you or any other person become entitled on the earnings record of the insured individual based on an application filed after April 30, 1997, and are not entitled to SSI but are or become eligible for the State where you live to pay your Medicare premium under the provisions of section 1843 of the Act , all persons who are or become entitled to benefits on that earnings record will be assigned to the 3rd day of the month as the monthly payment day. We will notify you in writing if your monthly payment day is being changed to the 3rd of the month due to this provision. (5) After April 30, 1997, all individuals who become entitled on one record and later entitled on another record, without a break in entitlement, will be paid all benefits to which they are entitled no later than their current payment day. Individuals who are being paid benefits on one record on the 3rd of the month, and who become entitled on another record without a break in entitlement, will continue to receive all benefits on the 3rd of the month. (6) If the day regularly scheduled for the delivery of your benefit payment falls on a Saturday, Sunday, or Federal legal holiday, you will be paid on the first preceding day that is not a Saturday, Sunday, or Federal legal holiday. [ 62 FR 6120 , Feb. 11, 1997] CFR Toolbox Law about... Articles from Wex Table of Popular Names Parallel Table of Authorities Accessibility About LII Contact us Advertise here Help Terms of use Privacy 

```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/cfr-416-502.txt`
```
URL: https://www.law.cornell.edu/cfr/text/20/416.502
RETRIEVED_UTC: 2026-12-06
SOURCE: 20 CFR 416.502 (verbatim text captured via curl, whitespace flattened)

§ 416.502 Manner of payment. For the month an individual reestablishes eligibility after a month of ineligibility, an SSI payment will be made on or after the day of the month on which the individual becomes reeligible to receive benefits. In all other months, a payment will be made on the first day of each month and represents payment for that month. If the first day of the month falls on a Saturday, Sunday, or legal holiday, payments will be made on the first day preceding such day which is not a Saturday, Sunday, or legal holiday. Unless otherwise indicated, the monthly amount for an eligible couple will be divided equally and paid separately to each individual. Section 416.520 explains emergency advance payments . [ 55 FR 4422 , Feb. 8, 1990, as amended at 64 FR 31974 , June 15, 1999] CFR Toolbox Law about... Articles from Wex Table of Popular Names Parallel Table of Authorities Accessibility About LII Contact us Advertise here Help Terms of use Privacy 

```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/poms-gn-02401-035.txt`
```
URL: https://secure.ssa.gov/poms.Nsf/lnx/0202401035
RETRIEVED_UTC: 2026-12-06
SOURCE: SSA POMS GN 02401.035 (verbatim text captured via curl, whitespace flattened)

 SSA - POMS: GN 02401.035 - Supplemental Security Income (SSI) Checks - 02/13/2017 Skip to content Social Security Search Menu Languages Sign in / up Program Operations Manual System (POMS) Effective Dates: 02/13/2017 - Present Previous | Next TN 51 (12-24) GN 02401.035 Supplemental Security Income (SSI) Checks A. SSI check information 1. Check date The Department of the Treasury (Treasury) dates monthly SSI checks for the first day of the month. For dates falling on Saturdays, Sundays, or Federal holidays, Treasury dates the SSI check for the business day immediately preceding the 1 st . For example, the SSI check payment date for September 1, 2024, fell on a Sunday, so the payment date for the September 2024 SSI check was August 30, 2024. 2. Separate payments Each eligible individual receives a separate check. Spouses cannot have their checks combined, except in force-pay situations. B. Process to issue SSI checks 1. Check issuance Treasury’s Regional Financial Centers (RFCs) splits the processes and issues of SSI checks between its Kansas City RFC and Philadelphia RFC. The Philadelphia RFC processes and issues SSI checks with zip codes starting with the digits 0, 1, 2, 3, or 4. The Kansas City RFC processes all remaining SSI check payments. The SSI daily printing rotates on a quarterly basis between Kansas City and Philadelphia. 2. Check identifiers Here are some common check identifiers: • SSI checks issued for supplemental payments will contain the acronym “SSI” at the bottom of the check; • SSI checks that are reoccurring will contain the verbiage “SSI for (payment month)”; • checks including a State Supplement will always contain “STATE PAYMENT INCLUDED”; and • checks replaced due to nonreceipt allegations will contain “Replaces check 4009 99999999 dated mm/dd/yyyy.” (“4009” represents the original check symbol, and “99999999” represents the original check number). C. References • SI 02004.000 Direct Field Office Payments • SI 02004.001 Emergency Advance Payments and Immediate Payments To Link to this section - Use this URL: http://policy.ssa.gov/poms.nsf/lnx/0202401035 GN 02401.035 - Supplemental Security Income (SSI) Checks - 02/13/2017 Batch run: 09/18/2026 Rev: 02/13/2017 Important Information: Accessibility FOIA Open Government Glossary Privacy Report Fraud, Waste or Abuse Site Map Website Policies Other Government Websites: Benefits.gov Disability.gov Healthcare.gov MyMoney.gov Regulations.gov USA.gov Other Government Sites Follow: Twitter Facebook YouTube Blog More Social Media This website is produced and published at U.S. taxpayer expense. 

```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/usc-5-6103.txt`
```
URL: https://www.law.cornell.edu/uscode/text/5/6103
RETRIEVED_UTC: 2026-12-06
SOURCE: 5 USC 6103 (verbatim text captured via curl, whitespace flattened)

ck search by citation: Title Section Go! 5 U.S. Code § 6103 - Holidays U.S. Code Notes Authorities (CFR) prev | next (a) The following are legal public holidays: New Year’s Day, January 1. Birthday of Martin Luther King, Jr., the third Monday in January. Washington’s Birthday, the third Monday in February. Memorial Day, the last Monday in May. Juneteenth National Independence Day, June 19. Independence Day, July 4. Labor Day, the first Monday in September. Columbus Day, the second Monday in October. Veterans Day, November 11. Thanksgiving Day, the fourth Thursday in November. Christmas Day, December 25. (b) For the purpose of statutes relating to pay and leave of employees, with respect to a legal public holiday and any other day declared to be a holiday by Federal statute or Executive order, the following rules apply: (1) Instead of a holiday that occurs on a Saturday, the Friday immediately before is a legal public holiday for— (A) employees whose basic workweek is Monday through Friday; and (B) the purpose of section 6309 [1] of this title. (2) Instead of a holiday that occurs on a regular weekly non-workday of an employee whose basic workweek is other than Monday through Friday, except the regular weekly non-workday administratively scheduled for the employee instead of Sunday, the workday immediately before that regular weekly nonworkday is a legal public holiday for the employee. (3) Instead of a holiday that is designated under subsection (a) to occur on a Monday, for an employee at a duty post outside the United States whose basic workweek is other than Monday through Friday, and for whom Monday is a regularly scheduled workday, the legal public holiday is the first workday of the workweek in which the Monday designated for the observance of such holiday under subsection (a) occurs. This subsection, except subparagraph (B) of paragraph (1), does not apply to an employee whose basic workweek is Monday through Saturday. (c) January 20 of each fourth year after 1965, Inauguration Day, is a legal public holiday for the purpose of statutes relating to pay and leave of employees as defined by section 2105 of this title and individuals employed by the government of the District of Columbia employed in the District of Columbia, Montgomery and Prince Georges Counties in Maryland, Arlington and Fairfax Counties in Virginia, and the cities of Alexandria and Falls Church in Virginia. When January 20 of any fourth year after 1965 falls on Sunday, the next succeeding day selected for the public observance of the inauguration of the President is a legal public holiday for the purpose of this subsection. (d) (1) For purposes of this subsection— (A) the term “ compressed schedule ” has the meaning given such term by section 6121(5); and (B) the term “ adverse agency impact ” has the meaning given such term by section 6131(b). (2) An agency may prescribe rules under which employees on a compressed schedule may, in the case of a holiday that occurs on a regularly scheduled non-workday for such employees, and notwithstanding any other provision of law or the terms of any collective bargaining agreement, be required to observe such holiday on a workday other than as provided by subsection (b), if the agency head determines that it is necessary to do so in order to prevent an adverse agency impact . ( Pub. L. 89–554 , Sept. 6, 1966 , 80 Stat. 515 ; Pub. L. 90–363, § 1(a) , June 28, 1968 , 82 Stat. 250 ; Pub. L. 94–97 , Sept. 18, 1975 , 89 Stat. 479 ; Pub. L. 98–144, § 1 , Nov. 2, 1983 , 97 Stat. 917 ; Pub. L. 104–201, div. A, title XVI, § 1613 , Sept. 23, 1996 , 110 Stat. 2739 ; Pub. L. 105–261, div. A, title XI, § 1107 , Oct. 17, 1998 , 112 Stat. 2142 ; Pub. L. 117–17, § 2 , June 17, 2021 , 135 Stat. 287 .) [1] See References in Text note below. Historical and Revision Notes Derivation U.S. Code Revised Statutes and Statutes at Large (a) 5 U.S.C. 87 . June 28, 1894, ch. 118 , 28 Stat. 96 . 5 U.S.C. 87a . May 13, 1938, ch. 210 , 52 Stat. 351 . June 1, 1954, ch. 250 , 68 Stat. 168 . 5 U.S.C. 87b . Dec. 26, 1941, ch. 631 , 55 Stat. 862 . (b) 5 U.S.C. 87c . Sept. 22, 1959 , Pub. L. 86–362 , §§ 1, 2, 73 Stat. 643 , 644. (c) [Uncodified]. Jan. 11, 1957 , Pub. L. 85–1 , 71 Stat. 3 . In subsection (a), former sections 87 , 87a , and 87b are combined and restated for clarity. The names o
```


---
# WRITER ADDENDUM FOR THIS PAGE (binding; overrides any conflicting default above)
- **Register:** operator. Sentence 1 of `introText[0]` is the direct answer with a number and unit. Speak as "you". Use the site name "The Modern Wallet" only where the first company "we" claim appears ("At The Modern Wallet, we ...") and only if it reads naturally; otherwise stay with the editorial "we" for the internal calculation described below.
- **Medium and page type:** `medium: interactive tool + text → interactive tool`, `page type: explainer/spoke (calculator page)`. The calculator is rendered by the template directly under the intro. Do NOT describe a different tool than the one specified below. Write for a reader who can already see the calculator.
- **Output mapping:** produce the `guide` JSON. `introText` = 2 short paragraphs (the answer with the number hook, then one sentence about what the reader can do in the calculator). Section 1 holds the original-analysis block: 180 to 240 words, a structured `table` of 3 scenarios, and an explicit walk-away counterexample sentence starting "Walk away from this result if". `takeaway.paragraphs` is the **Our Takeaway** (answer, evidence basis, material exception, next step). Add a `reviewerNote` of `{"label":"Publisher's Take","note":"<two sentences, 18+ words, no em-dashes>"}`.
- **Attribution:** the original work is internal calculation only. Use the visible attribution given in `evidence.json` `provenance.publicMethod` (adapt the wording naturally). Never write "we tested", "in our testing", "tested", "reviewed by a professional" or any client/customer claim. Do not use case records for this page.
- **Headings:** Title Case. Zero em-dashes. No Conclusion or Summary heading. FAQ questions in sentence case. Define every acronym on first use.
- **No stale dates:** do not write "December 2025" or any year not in the closed facts. Never use "now", "still" or "new" to imply a change.
- **Closing line:** the last sentence of `takeaway.paragraphs` is a concrete next action that carries the primary keyword.
- **Links:** the first mention of any organisation or rule is a markdown link, using only URLs from the allowed list. Internal links only to the routes named below.
- **Primary keyword:** social security payment schedule calculator (also covers "social security payment dates"). **metaTitle:** `Social Security Payment Date Calculator for 2027`. H1: `Social Security Payment Date Calculator`. The year in the title is 2027; never write "December 2025".
- **Tool as built (describe exactly this):** a select "Which payment do you receive?" with three groups: (1) retirement, disability or survivor benefits with an application filed after April 30, 1997 (Wednesday schedule), (2) benefits paid on the 3rd of the month (filed before May 1, 1997, also on SSI, living abroad, or state pays the Part B premium), (3) SSI only (paid on the 1st); a birth-day field (1 to 31, the worker's birth day, shown only for the Wednesday group); and a year select (2026 to 2030, default 2027). Output: the payment date for January and a 12-month table with a note when a date moved earlier from its scheduled day because of a weekend or Federal holiday. No benefit amounts. Default: Wednesday group, birth day 15, year 2027 (third Wednesday).
- **CLOSED FACTS:** 20 CFR 404.1807(b)(2): insured individuals born on the 1st through the 10th are paid on the second Wednesday of each month; the 11th through the 20th on the third Wednesday; after the 20th on the fourth Wednesday. The same payment day applies to everyone who receives benefits on that insured person's earnings record. (c)(1): applications filed before May 1, 1997, continue to be paid on the 3rd. (c)(2): applications filed after April 30, 1997, where the person also becomes entitled to SSI or has income deemed to an SSI beneficiary are paid on the 3rd. (c)(3): living in a foreign country. (c)(4): not entitled to SSI but the State pays the Medicare premium under section 1843 of the Act. SSA notifies you in writing of your assigned payment day. (c)(6): if the scheduled day is a Saturday, Sunday or Federal legal holiday, you are paid on the first preceding day that is not one. 20 CFR 416.502: SSI is paid on the first day of each month; if the 1st is a Saturday, Sunday or legal holiday it is paid on the first preceding day that is not one. SSA POMS GN 02401.035: for SSI, Treasury dates the check for the business day immediately preceding the 1st; for example September 1, 2024 was a Sunday so the September 2024 SSI payment date was August 30, 2024. 5 U.S.C. 6103(a) legal public holidays: New Year's Day (Jan 1), Birthday of Martin Luther King Jr. (3rd Monday of January), Washington's Birthday (3rd Monday of February), Memorial Day (last Monday of May), Juneteenth (June 19), Independence Day (July 4), Labor Day (1st Monday of September), Columbus Day (2nd Monday of October), Veterans Day (Nov 11), Thanksgiving (4th Thursday of November), Christmas (Dec 25). Our 2027 results (calculated): second Wednesday (birth days 1 to 10): Jan 13, Feb 10, Mar 10, Apr 14, May 12, Jun 9, Jul 14, Aug 11, Sep 8, Oct 13, Nov 10, Dec 8. Third Wednesday (11 to 20): Jan 20, Feb 17, Mar 17, Apr 21, May 19, Jun 16, Jul 21, Aug 18, Sep 15, Oct 20, Nov 17, Dec 15. Fourth Wednesday (21 to 31): Jan 27, Feb 24, Mar 24, Apr 28, May 26, Jun 23, Jul 28, Aug 25, Sep 22, Oct 27, Nov 24, Dec 22. None of those 36 Wednesday dates falls on a Federal holiday in 2027. Paid on the 3rd in 2027: Dec 31, 2026 (Thursday; Jan 3 is a Sunday and Jan 1 a holiday), Feb 3, Mar 3, Apr 2 (Friday, from Saturday Apr 3), May 3, Jun 3, Jul 2 (Friday, from Saturday Jul 3), Aug 3, Sep 3, Oct 1 (Friday, from Sunday Oct 3), Nov 3, Dec 3. SSI on the 1st in 2027: Dec 31, 2026 (Thursday, because Jan 1 is a holiday), Feb 1, Mar 1, Apr 1, Apr 30 (Friday, May 1 is a Saturday), Jun 1, Jul 1, Jul 30 (Friday, Aug 1 is a Sunday), Sep 1, Oct 1, Nov 1, Dec 1. Example for 2026: the second Wednesday of November 2026 is Veterans Day, so that payment moves to Tuesday, November 10, 2026 (calculated by rule). Our dates come from these rules, not from SSA's published 2027 schedule, which we could not retrieve automatically; the SSA schedule and your own SSA notice control if they differ. Anything not on this list you do not know: no benefit amounts, no COLA figure, no eligibility rules, no claim that SSA's 2027 PDF was read, no statement about direct-deposit timing, and no "what to do if late" steps beyond telling the reader to compare with their SSA notice and the SSA page https://www.ssa.gov/kc/rp_paybenefits.htm and contact SSA.
- **Source links allowed:** https://www.law.cornell.edu/cfr/text/20/404.1807 ; https://www.law.cornell.edu/cfr/text/20/416.502 ; https://secure.ssa.gov/poms.Nsf/lnx/0202401035 ; https://www.law.cornell.edu/uscode/text/5/6103 ; https://www.ssa.gov/kc/rp_paybenefits.htm .
- **Internal links (real routes only):** /social-security-cola-calculator/ (anchor "Social Security COLA calculator"), /social-security-break-even-calculator/ (anchor "break-even calculator"). Use /social-security-cola-calculator/ as the matched site calculator link near the scenario table. IGNORE unrelated pre-matched calculators above.
- **Section plan:** 1 "Social Security Payment Date Calculator" (answer + 3-scenario table: second, third and fourth Wednesday for 2027 January, June and December, plus a walk-away: use your SSA notice when it assigns a different day), 2 "How SSA Assigns Your Payment Day" (birth-day rule, 3rd-of-month groups (c)(1) to (c)(4), SSI on the 1st, survivor and dependent benefits follow the worker's birth day), 3 "2027 Payment Calendar" (structured table: month, second/third/fourth Wednesday, 3rd, SSI 1st, using the closed dates), 4 "If Your Payment Is Late" (only: compare with your SSA notice and the SSA payment page, contact SSA; no invented steps), 5 "Who This Is Not For" and "What Would Change Our Answer", then FAQs (6 to 8: when do I get Social Security on the 3rd, why was my payment early, who is paid on the second Wednesday, can I change my payment day (say only that SSA assigns it and the exceptions are in 404.1807), is SSI paid on the 1st, how are holidays handled).
- **Guardrails carried (F2):** cite 20 CFR 404.1807 as the primary source; include all (c) categories; the SSI 1st rule is cited to 20 CFR 416.502 and POMS GN 02401.035; do not claim the SSA 2027 PDF was read; holidays by 5 U.S.C. 6103; SSA schedule prevails; no benefit-amount advice; no stale-year keyword.
