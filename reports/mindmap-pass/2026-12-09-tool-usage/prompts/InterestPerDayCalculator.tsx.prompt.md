# Approved Page Assignment: `/interest-per-day/ (src/components/InterestPerDayCalculator.tsx)` (`InterestPerDayCalculator.tsx`)
- **Action ID:** `A1` (update existing body text)
- **Active Mindmap Track:** `guide`
- **Title:** In InterestPerDayCalculator.tsx add one short sentence under the compounding box: the APY and compounding lines apply to accounts that add interest to the balance, while loan interest is normally charged on the unpaid balance (CFPB), so for a mortgage or auto loan rely on the per-day and payoff figures and check your loan agreement for exactly how interest is calculated. Explanation only: no math, label or layout removal; keep data-tool root, URL, title, meta, H1; bump the page updated date.
- **Page Type / Format / Medium:** guide | tool fix | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** Does my mortgage compound daily, and is the $581 extra cost? [verb-only - no PAA, no completions; ac 8 completions on 'does mortgage interest compound daily']
- **Working Answer (Col 11):** No: the APY and compounding lines describe interest that is added to a balance (savings-style); loan interest is normally charged on the unpaid balance, so use the per-day and payoff numbers and confirm in your loan agreement (verdict with a stated condition).
- **Answer Placement (Col 12):** section 1: the compounding box directly under the result

## Demand & Differentiation Context
- **Problem / Gap:** interest-per-day (54 people, 57 uses, 115 views; 62 days tracked). Persona 2026-12-09, homeowner at $250,000 and 6.75%: per-day $46.23 is right, but the screen then shows 'Effective annual yield (APY) 6.982%' and 'What daily compounding adds over a year $581.00 ... worth $581 more' and she reads it as extra mortgage cost. lookup: /interest-per-day (exact slug, same reader; existing tool being fixed, not a new page). Evidence: reports/tool-usage-pass/2026-12-09/personas/interest-per-day.md; CFPB pages saved research/sources/cfpb-simple-interest-auto.txt and cfpb-paying-down-mortgage.txt.
- **Keyword Evidence:** "tool-fix row backed by real usage (54 people); volume never vetoes a tool fix; 'does mortgage interest compound daily' 20/mo (SEMRUSH) so no new page"
- **Why New Page / Angle:** In InterestPerDayCalculator.tsx add one short sentence under the compounding box: the APY and compounding lines apply to accounts that add interest to the balance, while loan interest is normally charged on the unpaid balance (CFPB), so for a mortgage or auto loan rely on the per-day and payoff figures and check your loan agreement for exactly how interest is calculated. Explanation only: no math, label or layout removal; keep data-tool root, URL, title, meta, H1; bump the page updated date.
- **Intent-Based Our Takeaway:** ""

## Eligible Internal & Testing Evidence Pool for Page Type `how-to-or-workflow-guide` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs/timelines where multi-scenario break-even or deployment math clarifies the choice.
- **`interactive_tool_or_calculator` (Interactive Calculator / Decision Widget):** Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.

## Phase 3b / Body-Edit Legacy 5-Signal Backfill Requirement (Mandatory on Non-Exempt Existing Pages)
- Because this row refreshes/enriches an existing non-exempt page (`body` edit in `search-gap`, `autocomplete`, `page-1-2`, or `mindmap-pass`), inspect the existing live page before splicing: if the existing page currently lacks ANY of the 5 quality signals — (1) a Paragraph-1 concrete numeric hook WITH unit (`P1_CONCRETE_NUMBER_RE`), (2) a top-half (`<= 40%` offset) `180–240w` (`>= 160w`) 3-scenario internal cost/workload/spec/advisory comparison model + structured `table`, (3) an explicit `walk away if` / `skip ... when` counterexample, (4) a contextual link to any matched site calculator, or (5) a wired 2-sentence (`>= 18` words) *Publisher's Take* in the site's reviewer-notes store on non-medical sites (`/interest-per-day/ (src/components/InterestPerDayCalculator.tsx)` currently LACKS a registered Publisher's Take — you MUST register one via `mindmap-tracks.py register-reviewer-note` in this edit!) — you **MUST additively backfill every missing 5-Signal element in this same edit** while preserving the existing `<title>`, `<h1>`, `slug`, and existing verified copy (and bumping `updatedDate` / `dateModified`).

## Generate Fresh Page-Specific Reviewer Note (Required — Jonathan Teplitsky)
- **Label:** `Publisher's Take` · **Angle:** Harvard Business School MBA, Amazon/Uber Operating Leader & Licensed Florida Real Estate Agent (#3440355)
- **Verified Career Lines (use ONLY these facts; never invent anecdotes, never cite Dapper Labs, and never restate vendor sticker prices—name a post-month-1 friction point or, on news/claim-ledger pages, which unverified claim or missing price/spec readers should wait on before acting; numbers are optional):**
  - Harvard Business School MBA (2014-2016); B.A. Defense Language Institute Foreign Language Center (2013-2014)
  - Founder & CEO, Layer3Labs (2020-2025): led 15 developers building AI/Web3 tools, marketplaces, and 17 games; grew B2C platform to 1.5M+ users with $0 marketing spend; advised Bowlero, NBCU, Jane Goodall Institute
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/interest-per-day/ (src/components/InterestPerDayCalculator.tsx)" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/auto-loan/interest-calculator",
    "title": "Auto Loan Interest Calculator: See What Your Car Loan Really Costs",
    "placementInstruction": "Link and call out `/auto-loan/interest-calculator` (Auto Loan Interest Calculator: See What Your Car Loan Really Costs) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/investing/savings-goal-calculator",
    "title": "Savings Goal Calculator: Find Your Monthly Number",
    "placementInstruction": "Link and call out `/investing/savings-goal-calculator` (Savings Goal Calculator: Find Your Monthly Number) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/auto-loan/payoff-calculator",
    "title": "Auto Loan Payoff Calculator",
    "placementInstruction": "Link and call out `/auto-loan/payoff-calculator` (Auto Loan Payoff Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  }
]
```

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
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

## Pre-Computed Practical Workload & Human-Unit Translations (Verified Closed-World Math — Use Where Helpful)
Translate abstract vendor speeds, caps, credits, or billing cycles into concrete human work units (such as 10-page PDFs, 30-minute meetings, and 8-hour workdays saved) using these exact pre-computed figures and stating the reference assumption transparently (never claim hands-on product execution unless `basis == "measured"`):
```json
[
  {
    "kind": "allowance_to_workday_and_deliverable_units",
    "assumptions": "22 workdays per month (4.33 weeks per month); 25,000 characters (~5,000 words) per 10-page PDF where character caps apply.",
    "tiers": [
      {
        "publishedAllowance": "75 characters",
        "perWorkday_22d": 3.4,
        "perWeek_4_33w": 17.3,
        "approxTenPagePdfs_25000charsEach": 0.0
      }
    ]
  }
]
```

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
  "route": "/interest-per-day/ (src/components/InterestPerDayCalculator.tsx)",
  "readerQuestion": "Does my mortgage compound daily, and is the $581 extra cost? [verb-only - no PAA, no completions; ac 8 completions on 'does mortgage interest compound daily']",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/approval-manifest.json",
      "sha256": "5bc7cb98838acad63c12d6c84e4fef3873dc1274d8594874b875524cef958cda"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/chart-review.json",
      "sha256": "7affc793e7c86d792042544a0dad09db48f56e6c6072baf8f62df26faa90d92f"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Under the 'What daily compounding adds over a year' box in the existing result panel",
    "reason": "A code-level explanation in the existing tool fixes the persona's blocked step in place; the static answer stays readable.",
    "readerInputs": [
      "Balance",
      "Annual rate",
      "Days"
    ],
    "interaction": {
      "decision": "reuse",
      "reason": "The existing interactive tool is kept; no new interaction is needed."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "A corrected sentence or a number table needs no motion; results update as inputs change."
    }
  },
  "basis": "modeled",
  "decisionGap": "TODO: state the specific reader decision gap not resolved by generic summaries",
  "finding": "TODO: state the concrete evidence-backed finding answering readerQuestion",
  "conditions": "TODO: state material conditions/assumptions under which finding holds",
  "whatWouldChange": "TODO: state concrete price/policy/spec changes that would flip the finding",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-09-tool-usage/evidence/InterestPerDayCalculator.tsx/cases.json",
    "sha256": "f93b365dd7ffd825279ff1d9e98a7673a418fb470ee33fdc959b36e3c10ae35d"
  },
  "caseDecisions": "TODO: explain which retrieved cases.json records were used (anonymized) or why none applied",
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
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/sources/cfpb-paying-down-mortgage.txt",
      "sha256": "08730adc94a3ea86c55764513f43f22188935b4a666412ebaa8d9402929a0e2c"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/sources/cfpb-prepaid-interest.txt",
      "sha256": "2d6437685c36ce34ff30a8afe0d60ba9faa62cf02d548c50a8acda73773d2d0c"
    },
    {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/sources/cfpb-simple-interest-auto.txt",
      "sha256": "de0252ea4417311f4e9dfdfc05c3018256192ec275c07493c6e9e5162e55ba3d"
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
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/research/sources/irs-p587.txt",
      "sha256": "fce46009930a1682a5d30ef5ed082725d3de7b0b820b5a855639ecf0e276d31c"
    },
    {
      "path": "reports/tool-usage-pass/2026-12-09/picked.json",
      "sha256": "cd1f1e5b3c448e3204d33a90ab6b2bce52684f712990b5f39fc7c2be3f96cfab"
    },
    {
      "path": "reports/tool-usage-pass/2026-12-09/personas/elder-care.md",
      "sha256": "50d10c76635d6c55291143692134593b731bc9e69e0a63e1485c38655abe6c1b"
    },
    {
      "path": "reports/tool-usage-pass/2026-12-09/personas/florida-amendment-3-calculator.md",
      "sha256": "a867a2ef09577751f8f0a42ebe81b2ae409b69dff48f9679b283e3369a748828"
    },
    {
      "path": "reports/tool-usage-pass/2026-12-09/personas/interest-per-day.md",
      "sha256": "55850bd7baba0b96d944602eec78d6381ae79d0fc876a4865ccc3fa1e4c65d51"
    },
    {
      "path": "reports/tool-usage-pass/2026-12-09/personas/net-worth.md",
      "sha256": "be6c6b3312700a5faf3b3078ce5a695dffc324874651131eeecf0555c371ea10"
    },
    {
      "path": "reports/tool-usage-pass/2026-12-09/personas/probate.md",
      "sha256": "63a19c26c13c89d081fe40c9b4186c169de0f953a7ac8c991712056989ed88d2"
    },
    {
      "path": "reports/tool-usage-pass/2026-12-09/personas/self-employment-tax.md",
      "sha256": "f0f51891c8565f9f490f414e39df8f494f7634b59a01567c6b4d8033c8f82167"
    },
    {
      "path": "reports/tool-usage-pass/2026-12-09/personas/stock-capital-gains-tax-calculator.md",
      "sha256": "0659f84172ee287c83aac402da11b0bf34c48836763a682b429449358672bf13"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "TODO: interactive component path",
      "sha256": "TODO: 64-char sha256"
    }
  ],
  "method": "TODO: describe calculation/model formula and explicit visible assumptions",
  "units": "TODO: explicit units (e.g., USD/month, ms, tokens)",
  "limitations": "TODO: model boundaries and excluded variables",
  "counterexample": "TODO: concrete scenario/input where the recommendation reverses",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-09-tool-usage/evidence/InterestPerDayCalculator.tsx/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/evidence/InterestPerDayCalculator.tsx/model.py",
      "sha256": "TODO: 64-char sha256"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-09-tool-usage/brief.txt",
        "sha256": "fa8b478fe5b37ef7ddff5f2521bc41c5f44ddf3b60310533c47a46d11841bf5c"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-09-tool-usage/evidence/InterestPerDayCalculator.tsx/output.json",
      "sha256": "TODO: 64-char sha256"
    }
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-09-tool-usage/research/sources/cfpb-paying-down-mortgage.txt`
```
SOURCE URL: https://www.consumerfinance.gov/ask-cfpb/how-does-paying-down-a-mortgage-work-en-1943/
RETRIEVED UTC: 2026-12-09T19:17:57.742686+00:00

How does paying down a mortgage work?
The amount you borrow with your mortgage is called the principal or the mortgage balance. Each month, part of your monthly payment goes toward paying off the principal and part pays interest on the loan. Interest is what the lender charges you for lending you money.
Most people’s monthly payments also include additional amounts for 
taxes and insurance
.
The part of your payment that goes to principal reduces the amount you owe on the loan and builds your equity. The part of the payment that goes to interest doesn’t reduce your balance or build your equity. So, the equity you build in your home is much less than the sum of your monthly payments.
With a typical 
fixed-rate loan
, the combined 
principal and interest payment
 does not change over the life of your loan, but the amounts that go to principal rather than interest do change.
Tip
If you’re behind on your mortgage, or having a hard time making payments, 
contact a HUD-approved housing counseling agency in your area
.
If you have a problem with your mortgage, you can 
submit a complaint to the CFPB online
 or by calling (855) 411-CFPB (2372).
How does mortgage amortization work?
In the beginning of your mortgage term, you owe more interest, because your loan balance is still high. Most of your monthly payment is applied to the interest you owe, and the remainder is applied to paying off the principal. Over time, as you pay down the principal, you owe less interest each month, because your loan balance is lower. This means that over time, more of your monthly payment goes to paying down the principal. Near the end of the loan, you owe much less interest, and most of your payment goes to pay off the last of the principal. This process is known as 
amortization.
Lenders use a standard formula to calculate the monthly payment that allows for just the right amount to go to interest and principal, to pay off the loan precisely at the end of the term.
Don't see what you're looking for?
Browse related questions 
How do mortgage lenders calculate monthly payments?
On a mortgage, what’s the difference between my principal and interest payment and my total monthly payment?
What is the difference between a fixed-rate and adjustable-rate mortgage (ARM) loan?
                                    Learn more about
                                    mortgages
            Search for your question
        Search
                    Searches are limited to 75
                    characters.
Page last modified 
Nov. 25, 2026
@
        12:51 PM EST
About us
The Consumer Financial Protection Bureau is a 21st century agency that implements and enforces Federal consumer financial law and ensures that markets for consumer financial products are transparent, fair, and competitive.
Learn how the CFPB can help you
            Legal disclaimer
The content on this page provides general consumer information. It is not legal advice or regulatory guidance. The CFPB updates this information periodically. This information may include links or references to third-party resources or content. We do not endorse the third-party or guarantee the accuracy of this third-party information. There may be other resources that also serve your needs.
Back to top
                        About Us
                        Contact Us
                        Careers
                        Events
                        Industry Whistleblowers
                        CFPB Ombudsman
                        FOIA
                        Website Privacy Policy & Legal Notices
                        Accessibility
                        No FEAR Act & Cummings Act
                        USA.gov
                        Office of Inspector General
                        Public Archive
  An official website of the
United States government

```
### `reports/mindmap-pass/2026-12-09-tool-usage/research/sources/cfpb-prepaid-interest.txt`
```
SOURCE URL: https://www.consumerfinance.gov/ask-cfpb/what-are-prepaid-interest-charges-en-161/
RETRIEVED UTC: 2026-12-09T19:17:58.084369+00:00

What are prepaid interest charges?
Prepaid interest charges are charges due at closing for any daily interest that accrues on your loan between the date you close on your mortgage loan and the period covered by your first monthly mortgage payment.
This amount is listed on Page 2, section F of your 
Loan Estimate
 and Page 2, section F of your 
Closing Disclosure
. These charges may change between the time you receive your Loan Estimate and the Closing Disclosure.
Note: You will not receive a Loan Estimate or Closing Disclosure if you are shopping for:
A 
reverse mortgage
A 
home equity line of credit (HELOC)
A manufactured housing or mobile home loan not secured by real estate
A subordinate loan through certain types of homebuyer assistance programs
For these kinds of loans, you should receive 
Truth-in-Lending disclosures
. If you are shopping for a reverse mortgage, you will also receive a 
Good Faith Estimate (GFE)
 and a 
HUD-1 Settlement Statement
. You can find your prepaid interest charges in Box 8 of your GFE and on Line 901 of your HUD-1 settlement statement.
Don't see what you're looking for?
Browse related questions 
Can my final mortgage costs increase from what was on my Loan Estimate?
I never received a Loan Estimate. What can I do?
What is a Good Faith Estimate (GFE)?
                                    Learn more about
                                    mortgages
            Search for your question
        Search
                    Searches are limited to 75
                    characters.
Page last modified 
May 10, 2024
@
        01:33 PM EDT
About us
The Consumer Financial Protection Bureau is a 21st century agency that implements and enforces Federal consumer financial law and ensures that markets for consumer financial products are transparent, fair, and competitive.
Learn how the CFPB can help you
            Legal disclaimer
The content on this page provides general consumer information. It is not legal advice or regulatory guidance. The CFPB updates this information periodically. This information may include links or references to third-party resources or content. We do not endorse the third-party or guarantee the accuracy of this third-party information. There may be other resources that also serve your needs.
Back to top
                        About Us
                        Contact Us
                        Careers
                        Events
                        Industry Whistleblowers
                        CFPB Ombudsman
                        FOIA
                        Website Privacy Policy & Legal Notices
                        Accessibility
                        No FEAR Act & Cummings Act
                        USA.gov
                        Office of Inspector General
                        Public Archive
  An official website of the
United States government

```
### `reports/mindmap-pass/2026-12-09-tool-usage/research/sources/cfpb-simple-interest-auto.txt`
```
SOURCE URL: https://www.consumerfinance.gov/ask-cfpb/whats-the-difference-between-a-simple-interest-rate-and-precomputed-interest-on-an-auto-loan-en-841/
RETRIEVED UTC: 2026-12-09T19:17:57.223195+00:00

       Back
                Enforcement Overview
        Payments to Harmed Consumers
        2025 Enforcement Lookback
        Enforcement Actions
        Investigatory Authority
        Life Cycle of an Enforcement Action
        Enforcement Principles
        Supervision and Enforcement Priorities
        Supervision
        Back
                Supervision Overview
        Compliance overview
        Compliance resources
        Guidance
        Registration & Submission Programs
        Consumer Complaint Program
        Data & Research
        Back
                Data & Research Overview
        Reports
        Research Hub
        Consumer Complaint Database
        Mortgage Database (HMDA)
        Small Business Lending Database
        Public Data Inventory
        Consumer Credit Trends
        Mortgage Performance Trends
        Financial Well-Being Survey
        Credit Card Surveys & Agreements
        Prepaid Account Agreements
        National Age-Friendly Banking Survey
                        Featured
Help advance financial well-being
        About Us
        Back
        About Us
        Recent Updates
        Careers
        Advisory Committees
        Newsroom
        Contact Us
        Events
(855) 411-2372
             / 
                    Auto loans
last reviewed: JAN 30, 2024
            What's the difference between a simple interest rate and precomputed interest on an auto loan?
Precomputed interest results in the total interest due under the loan being calculated IMMEDIATELY. It is then spread equally among monthly payments. Simple interest – which is far more common - calculates the interest based on the outstanding balance of the loan either on a daily or monthly basis.
Precomputed interest is an uncommon way of calculating interest payments for your auto loan. It benefits the lender if you pay more than the minimum balance each month or pay off your loan early. If you plan to pay your loan off early, you want to make sure lenders are using a simple interest rate, which is generally more common.
Simple interest rate
The simple 
interest rate
 formula (also referred to as an amortizing rate) calculates the interest owed on a daily or monthly basis. The amount of interest you pay each month is calculated based on your actual outstanding balance on the day your payment is due. If you tend to make more than your monthly payment each month, the 
amount you owe – or your principal – gets smaller
 as you pay down your loan.
Precomputed interest rate
With a precomputed interest rate, the interest is added to your principal at the beginning of your loan and then split into monthly payments. This formula allocates more of your payment to interest during the first part of your loan. Making extra payments does not reduce the principal amount (or interest) owed.
If you’re planning to pay off your loan early, a precomputed interest rate would mean you’re ultimately paying more in interest. However, you may get a refund of some “unearned” interest.
See different ways to get an auto loan
You have several options to consider when buying a new car or getting an auto loan. Learn how they can affect your overall money picture.
Read more about the ways to finance your loan
Don't see what you're looking for?
Browse related questions 
Is it better to pay off the interest or principal on my auto loan?
What is the difference between a loan interest rate and the APR?
                                    Learn more about
                                    auto loans
            Search for your question
        Search
                    Searches are limited to 75
                    characters.
Page last modified 
Jan. 30, 2024
@
        02:33 PM EST
About us
The Consumer Financial Protection Bureau is a 21st century agency that implements and enforces Federal consumer financial law and ensures that markets for consumer financial products are transparent, fair, and competitive.
Learn how the CFPB can help you
            Legal disclaimer
The content on this page provides general consumer information. It is not legal advice or regulatory guidance. The CFPB updates this information periodically. This information may include links or references to third-party resources or content. We do not endorse the third-party o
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
The transfer of title is to correct an error;
b. 
The transfer is between legal and equitable title or equitable and equitable title and no additional person applies for a homestead exemption on the property;
c. 
The change or transfer is by means of an instrument in which the owner is listed as both grantor and grantee of the real property and one or more other individuals are additionally named as grantee. However, if any individual who is additionally named as a grantee applies for a homestead exemption on the property, the application is considered a change of ownership;
d. 
The change or transfer is by means of an instrument in which the owner entitled to the homestead exemption is listed as both grantor and grantee of the real property and one or more other individuals, all of whom held title as joint tenants with rights of survivorship with the owner, are named only as grantors and are removed from the title; or
e. 
The person is a lessee entitled to the homestead exemption under s. 
196.041
(1);
2. 
Legal o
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
             1999                             1.6%                             1.6%
             1998                             1.7%                             1.7%
             1997                             3.3%                             3.0%
             1996                             2.5%                             2.5%
Florida Department of Revenue                                                 Revised January 2026
                                SAVE OUR HOMES

             1995                  2.7%           2.7%




Florida Department of Revenue                    Revised January 2026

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
Businesses & Self-Employed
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
Form 1040 Instructions
Form W-9
Form 4506-T
Form W-4
Form 941
Form W-2
Form 9465
POPULAR FOR TAX PROS
Form 1040-X
Form 2848
Form W-7
Circular 230
Report Fraud
Overview
Tax fraud and scams
Identity theft
Fake IRS email or message
Tax return preparer misconduct
Help for tax professionals
Main navigation
File
Pay
Refunds
Credits & Deductions
Forms & Instructions
Info Menu Mobile
Charities & Nonprofits
Help
News
Tax Pros
Search
Include Historical Content
- Any -
No
Include Historical Content
- Any -
No
Search
Home
Publications
          Publication 587 (2025), Business Use of Your Home
```
