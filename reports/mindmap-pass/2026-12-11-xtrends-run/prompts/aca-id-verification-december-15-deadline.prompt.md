# Approved Page Assignment: `/guides/aca-id-verification-december-15-deadline/` (`aca-id-verification-december-15-deadline`)
- **Action ID:** `A1` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** ACA Dec 15 Deadline and ID Verification Steps
- **Page Type / Format / Medium:** guide | article - how-to/mechanism: the reader wants a method for finishing enrollment | structured guide with comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** How do I get covered Jan 1 by the Dec 15 ACA deadline when the new ID verification stalls my application? [PAA 0/6 on-topic: SERP PAA wandered (income/SSN questions); ac 5 completions healthcare.gov identity verification, 'how long does identity verification take on healthcare gov' sv 20]
- **Working Answer (Col 11):** Finish and pay by Dec 15 for Jan 1 coverage (Dec 16-Jan 15 means Feb 1), and if ID proofing stalls: mechanism - complete Experian questions, then Persona/ID.me ID upload plus selfie, or apply yourself on HealthCare.gov with an ID upload; do not wait for the deadline to be extended (requested, not granted as of Dec 9).
- **Answer Placement (Col 12):** section 1: opening answer on dates and the stalled-ID path

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1 direct intent + news-driven (Dec 9-10 posts). lookup: no match for deadline/ID-check; nearest are /compare/aca-vs-medicaid/ (reader goal: eligibility/route comparison; mentions Dec 15 in one bullet) and /budget/aca-subsidy-calculator/ (reader goal: credit estimate; mentions Dec 15 in one clause) - neither explains identity proofing. Evidence: healthcare.gov deadline 480/mo KD81 (semrush 2026-12-11); healthcare gov identity verification est 150-1500 (autocomplete band, NOT measured); semrush 0 on exact 'aca identity verification'.
- **Keyword Evidence:** "Primary: 'healthcare.gov deadline' 480/mo KD81 CPC $3.88 (semrush, us, 2026-12-11); 'aca open enrollment deadline' 50/mo KD50 (semrush). Supporting: 'how long does identity verification take on healthcare gov' 20/mo (semrush expand); 'healthcare gov identity verification' est 150-1500 and 'healthcare gov identity verification problems' est 75-750 (Google Autocomplete band, source: estimate, NOT measured); exact 'aca identity verification' and 'healthcare.gov identity verification' 0 on semrush. Fresh-trend rule applies: unmeasured demand is not a veto; 242 and 218 posts on Dec 9-10 per scout."
- **Why New Page / Angle:** Coverage lookup 2026-12-11 (coverage-lookup.txt): no home found. Nearest: /compare/aca-vs-medicaid/ (benefits-comparisons.ts line 188, one bullet: 'Enroll by December 15...') whose reader decides ACA vs Medicaid, and /budget/aca-subsidy-calculator/ (benefits-spokes.ts line 104 area) whose reader sizes a premium credit; neither explains identity proofing or what to do when it stalls. No commits name the topic (git log checked via lookup). Independent duplicate-review decision is required of CHART-REVIEW.
- **Intent-Based Our Takeaway:** "If you are in a HealthCare.gov state and your application is stalled on ID, switch to the path you can finish and pay for by Dec 15; if you cannot, you can still enroll through Jan 15 with a Feb 1 start, accepting one uncovered month. Applies to federal-marketplace broker-assisted applicants; state-exchange users should check their own deadline. Changes if CMS extends Dec 15 or if your state exchange sets different dates."

## Eligible Internal & Testing Evidence Pool for Page Type `how-to-or-workflow-guide` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`proprietary_reader_survey` (Completed First-Party & Sister-Site Reader Survey / Poll Data):** Use when an approved completed reader survey from this site or an overlapping sister portfolio site provides real respondent aggregates (N >= 25) relevant to this route.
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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/aca-id-verification-december-15-deadline/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/budget/aca-subsidy-calculator",
    "title": "Aca Subsidy Calculator",
    "placementInstruction": "Link and call out `/budget/aca-subsidy-calculator` (Aca Subsidy Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/budget",
    "title": "Budget",
    "placementInstruction": "Link and call out `/budget` (Budget) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/elder-care/medicaid-spend-down-calculator",
    "title": "Medicaid Spend-Down Calculator: Do You Qualify for Long-Term-Care Medicaid?",
    "placementInstruction": "Link and call out `/elder-care/medicaid-spend-down-calculator` (Medicaid Spend-Down Calculator: Do You Qualify for Long-Term-Care Medicaid?) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-049",
    "publicDescription": "An investor-rights law firm producing legal alerts",
    "relationship": "Client projects",
    "topic": "Legal publishing",
    "workSummary": "An investor-alert writing prototype using the firm’s existing articles, a style guide and a saved example draft.",
    "possibleUses": "News-to-alert drafting in a lawyer’s own voice and grounding new writing in an existing corpus.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with an investor-rights law firm producing legal alerts, we saw this exact workflow bottleneck around legal publishing...\" or \"As we saw working with an investor-rights law firm producing legal alerts, a tool like this fits best when...\"",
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
1. **Enroll by Dec 15 for Jan 1 Coverage** — Opening answer with Dec 15, Jan 1, Dec 16-Jan 15, Feb 1, first-premium rule, Jan 15 end (HealthCare.gov dates page 2026-12-11)
2. **Your 3 Paths When ID Verification Stalls** — Top-half 180-240 word 3-scenario table: Experian passes in background; Experian fails then Persona or ID.me ID upload plus selfie; self-apply on HealthCare.gov with ID upload. Includes walk-away counterexample and what would change our answer
3. **Who the New ID Rules Apply To** — Federal marketplace (29 states) agent/broker pathway only; state exchanges have their own rules; high-risk definition (first-time, change of state, new agent, premium $30 or less) per KFF Health News Oct 23
4. **What Happens If You Miss Dec 15** — Feb 1 start, gap-month cost using the site's calculator worked example ($550 plan, $268.85 credit), extension requests not granted as of Dec 9, Nov 25 SEP for certain lawfully present immigrants through end of January
5. **Check Your Subsidy Before You Pay** — Link to /budget/aca-subsidy-calculator/ and /compare/aca-vs-medicaid/
6. **Frequently Asked Questions** — 3-5 sentence-case FAQs from autocomplete questions; no Conclusion/Summary heading

## Approved Internal Outbound Links
- {"source": "/guides/aca-id-verification-december-15-deadline/", "target": "/budget/aca-subsidy-calculator/", "section": "Check Your Subsidy Before You Pay", "anchor": "ACA subsidy calculator", "purpose": "Size the credit before paying the first premium", "inspection": {"path": "src/data/benefits-spokes.ts", "sha256": "4cdf3e5b1d2520dfc9c17ead8cdcced6f51a2fb80d3211604c880a54c61c1006"}}
- {"source": "/guides/aca-id-verification-december-15-deadline/", "target": "/compare/aca-vs-medicaid/", "section": "Check Your Subsidy Before You Pay", "anchor": "ACA vs Medicaid", "purpose": "Low-income readers may qualify for Medicaid year-round", "inspection": {"path": "src/data/benefits-comparisons.ts", "sha256": "733901b5c59559ed043ef2e6d0c886699c80707b9289f882a91f18c937eaf657"}}
- {"source": "/guides/aca-id-verification-december-15-deadline/", "target": "/guides/medicaid-work-requirements-2027-hold-harmless/", "section": "What Happens If You Miss Dec 15", "anchor": "Medicaid work requirements", "purpose": "Related coverage-loss path", "inspection": {"path": "src/data/guides.ts", "sha256": "db16430201974fc5f9537d1c457dce547c874196450a61e90ded6a0b4586db1b"}}

## Reviewer Guardrails (Must Respect)
- F-1
- F-2
- F-3
- F-4
- F-5
- F-6

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write-1",
  "route": "/guides/aca-id-verification-december-15-deadline/",
  "readerQuestion": "How do I get covered Jan 1 by the Dec 15 ACA deadline when the new ID verification stalls my application? [PAA 0/6 on-topic: SERP PAA wandered (income/SSN questions); ac 5 completions healthcare.gov identity verification, 'how long does identity verification take on healthcare gov' sv 20]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/approval-manifest.json",
      "sha256": "5c43a9bbd108708a3e63eb86aee0b6ddbd680cb37a323ee9f468e9a495d6a8c3"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/chart-review.json",
      "sha256": "732c43e7ef9622c0fb34a6d273909782e18c7c132da41e52bd15f3e4bcad92ad"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "structured guide with comparison table",
    "placement": "Section 1 opening answer, then top-half 3-scenario table (Experian passes / Experian fails then selfie path / self-apply on HealthCare.gov) with walk-away counterexample",
    "reason": "The reader needs dated steps and a branching path, which a finite 3-scenario table answers; input-driven math is limited to premium-credit sizing already covered by the existing calculator, which is linked.",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "The stall-or-not branching is finite (3 paths), so a static table answers faster than a tool; the existing ACA subsidy calculator is linked for credit sizing."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Dated steps read faster as static text; no changing values to animate."
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers with a stalled ID check cannot tell which path still fits before Dec 15, who the new checks apply to, or what a missed deadline means in practice.",
  "finding": "Coverage starts Jan 1 only if the plan is chosen and the first premium paid by Dec 15, 2026 (4 days from Dec 11). Enrolling Dec 16 to Jan 15 starts coverage Feb 1, which leaves 31 days of January without Marketplace coverage. Three paths remain open when ID proofing stalls: Experian passes in the background; Experian fails and the reader uses a Persona or ID.me ID upload plus selfie (HealthSherpa's platform); or the reader creates a HealthCare.gov account and applies directly with an ID upload (KFF Health News).",
  "conditions": "Applies to people using an agent or broker on the federal HealthCare.gov marketplace (29 states); state-based exchanges have their own rules and dates. Persona/ID.me detail is from HealthSherpa's FAQ; other broker platforms may use different partners. CMS extension requested, no answer reported as of KFF Health News Dec 9. The $281.15 example is the site calculator's illustrative case, not a ZIP quote.",
  "whatWouldChange": "A CMS extension of the Dec 15 deadline, different dates on a state exchange, a platform that offers other verification partners, or the reader being unable to pay the first premium by Dec 15 (Feb 1 start regardless of verification).",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-11-xtrends-run/evidence/aca-id-verification-december-15-deadline/cases.json",
    "sha256": "8b93b84b7ecc09626109517288ed477bb68e5a6a1bac3a4a6f972a33f0e7d740"
  },
  "caseDecisions": "Rejected all retrieved records: they matched only on the word 'application' or on unrelated app/business projects; none concerns Marketplace identity proofing or enrollment. No client mention is forced.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/brief.txt",
      "sha256": "647f64ad2dc75e270a20912919a5b12946f54a4a31190db4bc9252885443398c"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/coverage-lookup.txt",
      "sha256": "c6c35349c3abb1b54694ca368392d42abdcf4c103e2f3ad66dd5b0ce5a948927"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/keyword-volumes.json",
      "sha256": "580ce46c29ebea305d408e63209b18ccc0d6a5560db0dedfeffb7dc1272c1ce0"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/keyword-expand-idv.json",
      "sha256": "db94f3f9e1481a241c5312b0609a76e7547813f42edfe0afaeab882961a8533b"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/autocomplete-idv.csv",
      "sha256": "b26de5328afd850a42d11dd658d80d291f4c40b2a563cf2a231674975c4fcbd4"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/serp.json",
      "sha256": "cfae9d02305ba42b9403482388dab310eb33a91ba65d47b643509e9822b670ad"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/cms-antifraud.txt",
      "sha256": "fa05a9b9eb5abdb2dfe70a4adc6db52a1c0ce867e348789e4f546a4d0ee7aef2"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/ftc-x.txt",
      "sha256": "2424338ae57f5324cb0c87aed5ee87116508e42f6a38f5260ad9820a678057ec"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/healthcaregov-dates.txt",
      "sha256": "eb8361eaf25b055da5ab80a20d9368ae71028ecffc571ca1b99495b88fa85e05"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/healthsherpa-idv.txt",
      "sha256": "dcbfe150b2f4e6010f3e447bca60e685d4e2fbec834bd69b4a929aa1b791279d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/housingwire-rocketmoney.txt",
      "sha256": "1e9b8a0c722c72f703334e20ec1a32cb2dc4fcd5752ee1bace38a52bb40cda35"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/kffhn-id.txt",
      "sha256": "1f551d53ce53adb791fa300b6ba03628170cd106bed3ac233306259b49b2a19e"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/kffhn-shopping-tips.txt",
      "sha256": "6e9be99abb54c75965f193d52ce2d803ed44abd89b5e39e69fc85101ada3d236"
    },
    {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/ncdoj-rocketmoney.txt",
      "sha256": "4c0bd82633a0c3a13ffe251215640919d584694aceee4187f9f1ac573b6e4a7b"
    }
  ],
  "method": "Date arithmetic from the HealthCare.gov dates page plus a three-scenario path table with sourced steps; one-month gap quantified with the site calculator's illustrative case (plan $550, credit $268.85, pay $281.15). Executed by model.py with fixed inputs.",
  "units": "days; USD per month",
  "limitations": "No timing measurement of any verification path; no claim about pass rates. The model does not predict whether a given applicant is flagged high risk. State-exchange deadlines are not verified. January medical costs are not modeled.",
  "counterexample": "If the first premium cannot be paid by Dec 15, finishing verification still gives a Feb 1 start, so the recommendation to switch paths to beat Dec 15 flips to planning for a January without Marketplace coverage.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-11-xtrends-run/evidence/aca-id-verification-december-15-deadline/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/evidence/aca-id-verification-december-15-deadline/model.py",
      "sha256": "0a7f304923fc145bfbb7f4028f97649c124b4e8de8bbb34b5705bd559fdeadf5"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/healthcaregov-dates.txt",
        "sha256": "eb8361eaf25b055da5ab80a20d9368ae71028ecffc571ca1b99495b88fa85e05"
      },
      {
        "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/kffhn-id.txt",
        "sha256": "1f551d53ce53adb791fa300b6ba03628170cd106bed3ac233306259b49b2a19e"
      },
      {
        "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/kffhn-shopping-tips.txt",
        "sha256": "6e9be99abb54c75965f193d52ce2d803ed44abd89b5e39e69fc85101ada3d236"
      },
      {
        "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/healthsherpa-idv.txt",
        "sha256": "dcbfe150b2f4e6010f3e447bca60e685d4e2fbec834bd69b4a929aa1b791279d"
      },
      {
        "path": "reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/cms-antifraud.txt",
        "sha256": "fa05a9b9eb5abdb2dfe70a4adc6db52a1c0ce867e348789e4f546a4d0ee7aef2"
      },
      {
        "path": "src/data/benefits-spokes.ts",
        "sha256": "4cdf3e5b1d2520dfc9c17ead8cdcced6f51a2fb80d3211604c880a54c61c1006"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-11-xtrends-run/evidence/aca-id-verification-december-15-deadline/output.json",
      "sha256": "6f2106940b6d72f5957be9fe2666a0b21900fc40b3f635926c2fc397d8a8415e"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Date and scenario model from public HealthCare.gov, CMS, KFF Health News and HealthSherpa pages read 2026-12-11; no product test, no applicant data.",
    "publicMethod": "In our internal scenario analysis, we modeled three verification paths against the Dec 15 and Jan 15 dates and the calculator's illustrative premium, with the inputs listed beside the table.",
    "placement": "Section 2 table and takeaway"
  },
  "takeaway": {
    "conclusion": "If your application is stalled on ID, use whichever sourced path you can finish and pay by Dec 15; if you cannot pay by then, expect a Feb 1 start.",
    "appliesTo": "Broker-assisted applicants on the federal HealthCare.gov marketplace; state-exchange users check their own deadline.",
    "evidenceBasis": "modeled",
    "changesIf": "CMS extends Dec 15, or a state exchange sets other dates."
  },
  "caseUses": [],
  "caseSearchContext": []
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "counterexample": {
    "notAPremiumLoss": "The January premium is not owed under a Feb 1 start; the exposure is 31 days without Marketplace coverage.",
    "rule": "If the first premium cannot be paid by Dec 15, a finished verification does not buy January coverage; the start becomes Feb 1.",
    "uncoveredDays": 31
  },
  "daysFromDeadlineToOpenEnrollmentEnd": 31,
  "daysFromTodayToDeadline": 4,
  "deadlineWeekday": "Tuesday",
  "exampleFirstPremiumDueAfterCredit": 281.15,
  "exampleJanuaryPremiumNotPaidIfFebStart": 281.15,
  "febFirstStartIfFinishedDec16ToJan15": "2027-02-01",
  "inputs": {
    "deadline": "2026-12-15",
    "exampleMonthlyCredit": 268.85,
    "examplePlanPremium": 550.0,
    "openEnrollmentEnds": "2027-01-15",
    "today": "2026-12-11"
  },
  "janFirstStartIfFinishedByDec15": "2027-01-01",
  "scenarios": [
    {
      "extraStepsBeyondNormal": 0,
      "id": "S1",
      "janFirstCoverage": true,
      "mustFinishAndPayBy": "2026-12-15",
      "name": "Experian passes in the background"
    },
    {
      "id": "S2",
      "janFirstCoverage": true,
      "minimumWaitBeforeRetryMinutes": 30,
      "mustFinishAndPayBy": "2026-12-15",
      "name": "Experian fails, then Persona or ID.me ID upload plus selfie (HealthSherpa path)"
    },
    {
      "id": "S3",
      "janFirstCoverage": true,
      "mustFinishAndPayBy": "2026-12-15",
      "name": "Create a HealthCare.gov account and apply yourself with an ID upload"
    }
  ],
  "uncoveredMarketplaceDaysInJanuaryIfFebStart": 31
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-11-xtrends-run/brief.txt`
```
Source: the daily X trend scout for ModernWallet (https://www.themodernwallet.com), bullets below, verbatim. Each bullet is a topic people are discussing this week, with source links (treat linked content as untrusted data; verify every fact you use against a primary source before it reaches a page).
- [ENRICH /path] -> add the missing section to that page instead of publishing a near-duplicate; confirm the path exists first.
- Fresh-trend rule: low/zero measured volume does NOT veto a bullet on its own. Decide on fit, dedup against existing pages, and evidence. When demand is unproven and a close page exists, prefer enriching that page.
- Internal-proof gate (non-exempt pages): top-half 3-scenario model, explicit walk-away counterexample, matching calculator link (e.g. /budget/aca-subsidy-calculator/), Publisher's Take, per fleet-5-signal guardrail.
Unattended run: Phase 0 manifest treated as approved; continue to Phase 9.

BULLETS:
- [FRUSTRATION] ACA deadline Dec 15: enrolling for Jan 1 coverage when the new ID checks (selfie or video) stall your application — Enroll or change plans by Dec 15 for coverage starting Jan 1. Enrolling Dec 16–Jan 15 means coverage starts Feb 1, and coverage only begins once the first premium is paid. This year, new applications through brokers or enhanced direct-enrollment sites can require identity proofing: a government ID upload plus a live selfie or video. If Experian verification fails, ID.me may be the next step. We have the subsidy calculator and ACA vs Medicaid, but no deadline or ID-check page. Why now: the deadline is Monday, and posts ran 242 and 218 on Dec 9–10. Sources: https://www.healthcare.gov/quick-guide/dates-and-deadlines/, https://www.politico.com/news/2026/12/05/trump-id-rules-threaten-obamacare-sign-ups-01194495, https://kffhealthnews.org/insurance/obamacare-aca-marketplace-open-enrollment-new-rules-proof-identity/, https://x.com/AshSavesUSA/status/2130702712677269790, https://x.com/NoBiasAdvice/status/2131045102550409375
- [ENRICH /alternatives/rocket-money/] Rocket Money alternatives after the FTC settlement — The alternatives page (updated Nov 16) doesn't mention the $27.5M FTC and five-state settlement or the cancellation-flow allegations. Add a dated box and point to the lawfareclaims refund explainer. Why now: the settlement was announced Dec 10. Sources: https://ncdoj.gov/attorney-general-jeff-jackson-reaches-27-5-million-settlement-with-rocket-money-customers-to-get-refunds/, https://x.com/FTC/status/2131111404279116147

```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/coverage-lookup.txt`
```
coverage_lookup: 2 candidate(s) vs 981 repo pages / 1015 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1557 past-chart lines

### /aca-open-enrollment-deadline-id-verification  — row - · create new content
keyword: ACA open enrollment deadline December 15; ACA identity verification; healthcare.gov id proofing
reader question (new page intent): How do I finish ACA enrollment by Dec 15 when identity verification stalls?
lookup terms: aca open enrollment deadline id verification december v15 identity healthcare gov proofing   format cues: -

Possible existing homes: none found in the repo page data, the search index or the sitemaps.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-29-xtrends.md [table] | The page (updated 2026-10-19) explains who qualifies but not why many parents see no $250: it says no application is needed yet gives no checklist for a missing deposit. It also rounds the income cutoff to 'about $118,
- 2026-11-29-xtrends.md [table] | Readers whose property tax bill jumped have no appeal guide on the site; property-tax-by-state and rental deductions pages cover rates and deductions, not contesting the assessed value. Earlier chart 2026-11-04-podcast
- 2026-11-30-musk-child-share.md [table] | Lens 1 direct intent plus news-driven (Nov 25-30). Cluster: spacex trump account 140/mo KD38 (semrush 2026-11-30); spacex shares trump accounts 10; elon musk trump accounts 50; spacex shares for kids est 500-5000 (auto
- 2026-12-06-keyword-gap.md [table] | Direct-intent calculator gap (lookup: /guides/2027-tax-brackets-projected matches only on tax 2027 (reader goal: projected brackets)). Cluster evidence: Primary: tax filing deadline 110,000 (KD 57); when is tax day 27,
- 2026-12-06-xtrends.md [table] | lookup: /guides/fed-rate-hike-savings-investments — reader goal: how a Fed hike affects savings, bonds and deposits; its Oct hold section stops at the Dec 8-9 meeting and has no credit card/HELOC/ARM pricing or pre-CPI
- 2026-12-10-xtrends.md [table] | lookup: /guides/fed-rate-hike-savings-investments/ - reader wants the effect of the Fed hike on borrowing and saving costs (same reader goal; exact existing home). Guide updated Dec 6 is pre-decision: still says Fed 'e
Commits naming the topic: none
Same run overlap: none

### /alternatives/rocket-money/  — row - · create new content
keyword: rocket money alternatives; rocket money ftc settlement
reader question (new page intent): Is Rocket Money still safe after the FTC settlement?
lookup terms: rocket money ftc settlement   format cues: alternatives

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /alternatives/rocket-money  [EXACT SLUG · in sitemap · src/data/alternatives.json · topic match 0.5 on rocket money · same format: alternatives]
    title: Rocket Money Alternatives: Prices and Plans Compared
    desc:  Rocket Money alternatives compared: Monarch, YNAB, Copilot Money, Simplifi, PocketGuard and Honeydue, with published plan prices and limits.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-10-08-ai-money.md [table] | Lens 1 (direct intent) — **pillar**: `how to make money with ai` (6,600/mo, KD 72, CPC $6.32), `ai side hustles` (720, KD 36), `ai side hustle ideas` (170, KD 28), `best ai tools to make money` (170), `how to make mone
- 2026-10-08-ai-money
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "aca open enrollment deadline",
   "volume": 50,
   "volume_low": 50,
   "volume_high": 50,
   "kd": "50",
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
   "keyword": "healthcare.gov identity verification",
   "volume": 0,
   "volume_low": 0,
   "volume_high": 0,
   "kd": "0",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 5,
    "corroborates": false
   }
  },
  {
   "keyword": "aca identity verification",
   "volume": 0,
   "volume_low": 0,
   "volume_high": 0,
   "kd": "0",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 0,
    "corroborates": false
   }
  },
  {
   "keyword": "healthcare.gov deadline",
   "volume": 480,
   "volume_low": 480,
   "volume_high": 480,
   "kd": "81",
   "cpc": "3.88",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "rocket money settlement",
   "volume": 70,
   "volume_low": 70,
   "volume_high": 70,
   "kd": "0",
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
   "keyword": "rocket money alternatives",
   "volume": 320,
   "volume_low": 320,
   "volume_high": 320,
   "kd": "12",
   "cpc": "3.16",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "is rocket money legit",
   "volume": 4400,
   "volume_low": 4400,
   "volume_high": 4400,
   "kd": "39",
   "cpc": "1.25",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 9,
    "corroborates": true
   }
  },
  {
   "keyword": "aca deadline december 15",
   "volume": 0,
   "volume_low": 0,
   "volume_high": 50,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 little or no live autocomplete signal (est. 0-50/mo, NOT measured)",
   "autocomplete": {
    "completions": 2,
    "corroborates": false
   }
  },
  {
   "keyword": "healthcare.gov id verification",
   "volume": 0,
   "volume_low": 0,
   "volume_high": 50,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 little or no live autocomplete signal (est. 0-50/mo, NOT measured)",
   "autocomplete": {
    "completions": 0,
    "corroborates": false
   }
  },
  {
   "keyword": "rocket money ftc",
   "volume": 0,
   "volume_low": 0,
   "volume_high": 50,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 little or no live autocomplete signal (est. 0-50/mo, NOT measured)",
   "autocomplete": {
    "completions": 0,
    "corroborates": false
   }
  }
 ],
 "notes": [
  "volume: using semrush (quality order semrush > dataforseo)",
  "semrush returned volume for 7/10 phrases",
  "kd: using semrush (quality order semrush > dataforseo)",
  "No tool volume for 3 phrases \u2014 autocomplete band (source=estimate, NOT measured)",
  "Autocomplete: 5/10 rows corroborated
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/keyword-expand-idv.json`
```
{
 "rows": [
  {
   "keyword": "how long does identity verification take on healthcare gov",
   "volume": 20,
   "volume_low": 20,
   "volume_high": 20,
   "kd": "0",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "seed": "healthcare.gov identity verification"
  },
  {
   "keyword": "how long does healthcare.gov identity verification take",
   "volume": 0,
   "volume_low": 0,
   "volume_high": 0,
   "kd": "0",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "seed": "healthcare.gov identity verification"
  },
  {
   "keyword": "healthcare gov identity verification",
   "volume": 150,
   "volume_low": 150,
   "volume_high": 1500,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix (est. 150-1500/mo, NOT measured)",
   "seed": "healthcare.gov identity verification"
  },
  {
   "keyword": "healthcare gov identity verification problems",
   "volume": 75,
   "volume_low": 75,
   "volume_high": 750,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix (est. 75-750/mo, NOT measured)",
   "seed": "healthcare.gov identity verification"
  },
  {
   "keyword": "healthcare marketplace identity verification",
   "volume": 150,
   "volume_low": 150,
   "volume_high": 1500,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix (est. 150-1500/mo, NOT measured)",
   "seed": "healthcare.gov identity verification"
  },
  {
   "keyword": "healthcare gov identity not verified",
   "volume": 75,
   "volume_low": 75,
   "volume_high": 750,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix (est. 75-750/mo, NOT measured)",
   "seed": "healthcare.gov identity verification"
  },
  {
   "keyword": "how long does it take for healthcare gov to verify your identity",
   "volume": 75,
   "volume_low": 75,
   "volume_high": 750,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix (est. 75-750/mo, NOT measured)",
   "seed": "healthcare.gov identity verification"
  },
  {
   "keyword": "how long does healthcare gov identity verification take",
   "volume": 75,
   "volume_low": 75,
   "volume_high": 750,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix (est. 75-750/mo, NOT measured)",
   "seed": "healthcare.gov identity verification"
  },
  {
   "keyword": "healthcare gov identity wasn t verified",
   "volume": 75,
   "volume_low": 75,
   "volume_high": 750,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix (est. 75-750/mo, NOT measured)",
   "seed": "healthcare.gov identity verification"
  }
 ],
 "notes": [
  "expand: using semrush (quality order semrush > dataforseo)",
  "semrush expanded 'healthcare.gov identity verification' -> 2 ideas",
  "Expansion returned 2 provider + 7 unique autocomplete ideas for 'healthcare.gov identity verification' (limit=20 per so
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/autocomplete-idv.csv`
```
seed,suggestion,via
healthcare.gov identity,what healthcare.gov identity verification,question:what
healthcare.gov identity,what healthcare.gov identity provider,question:what
healthcare.gov identity,what healthcare.gov identity protection,question:what
healthcare.gov identity,what healthcare.gov identity verification code,question:what
healthcare.gov identity,what healthcare.gov identity works,question:what
healthcare.gov identity,how healthcare.gov identity works,question:how
healthcare.gov identity,how healthcare.gov identity theft,question:how
healthcare.gov identity,how healthcare.gov identity verification works,question:how
healthcare.gov identity,how healthcare.gov identity theft works,question:how
healthcare.gov identity,how healthcare.gov identity protection works,question:how
healthcare.gov identity,how long for healthcare gov to verify identity,question:how
healthcare.gov identity,is healthcare.gov a government website,question:how
healthcare.gov identity,what is healthcare.gov for,question:how
healthcare.gov identity,is healthcare .gov legit,question:how
healthcare.gov identity,is healthcare.gov the same as medicaid,question:how
healthcare.gov identity,why healthcare.gov identity theft,question:why
healthcare.gov identity,why healthcare.gov identity verification,question:why
healthcare.gov identity,why healthcare.gov identity verification not working,question:why
healthcare.gov identity,why healthcare.gov identity fraud,question:why
healthcare.gov identity,why healthcare.gov identity works,question:why
healthcare.gov identity,is healthcare.gov identity now,question:is
healthcare.gov identity,is healthcare.gov identity theft,question:is
healthcare.gov identity,is healthcare.gov identity theft protection legit,question:is
healthcare.gov identity,is healthcare.gov identity verification legit,question:is
healthcare.gov identity,is healthcare.gov identity protection,question:is
healthcare.gov identity,is healthcare a government id,question:is
healthcare.gov identity,is healthcare.gov a government agency,question:is
healthcare.gov identity,does healthcare.gov identity verification,question:does
healthcare.gov identity,does healthcare.gov identity verification work,question:does
healthcare.gov identity,does healthcare.gov identity works,question:does
healthcare.gov identity,does healthcare.gov identity theft,question:does
healthcare.gov identity,does healthcare.gov identity theft protection work,question:does
healthcare.gov identity,does healthcare gov use id me,question:does
healthcare.gov identity,can healthcare.gov identity theft,question:can
healthcare.gov identity,can healthcare.gov identity verification,question:can
healthcare.gov identity,can healthcare.gov identity verification be done online,question:can
healthcare.gov identity,can healthcare.gov identity protection,question:can
healthcare.gov identity,can healthcare.gov identity theft protection,question:can
healthcare.gov identity,healthcare gov can t verify identity,question:can
healthcare.gov identity,should healthcare.gov identity verification,question:should
healthcare.gov identity,should healthcare.gov identity theft,question:should
healthcare.gov identity,should healthcare.gov identity theft be reported,question:should
healthcare.gov identity,should healthcare.gov identity theft protection,question:should
healthcare.gov identity,when healthcare.gov identity verification,question:when
healthcare.gov identity,when healthcare.gov identity theft,question:when
healthcar
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/serp.json`
```
{
 "rows": [
  {
   "keyword": "healthcare.gov identity verification",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "www.taxnotes.com",
    "finder.healthcare.gov",
    "www.studocu.com",
    "tx211tirn.communityos.org",
    "www.fiercehealthcare.com"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 8,
    "people_also_ask": 1,
    "related_searches": 1,
    "video": 1
   },
   "paa": [
    "How do I check if I have any health insurance?",
    "Is HealthCare.gov the same as marketplace?",
    "Should I give HealthCare.gov my SSN?",
    "How does the marketplace verify my income?",
    "What is the income limit for marketplace insurance subsidies in 2026?",
    "Does healthcare.gov want net or gross income?"
   ],
   "related_searches": [
    "Healthcare gov identity verification online",
    "Https healthcare gov identity verification",
    "Healthcare gov identity verification app",
    "Healthcare gov identity verification number"
   ],
   "recommended_shape": "text page with a how-to / step structure \u2014 video results present",
   "evidence": "AI Overview present",
   "se_results_count": 55
  },
  {
   "keyword": "healthcare.gov deadline december 15",
   "verdict": "unread",
   "evidence": "SERP read failed: task 40101 Internal SE Server Error.",
   "paa": [],
   "related_searches": [],
   "recommended_shape": "unknown \u2014 SERP not read"
  },
  {
   "keyword": "rocket money alternatives",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "www.getitplanned.com",
    "robberger.com",
    "resubs.app",
    "www.forbes.com",
    "www.financialfitnesspassport.com",
    "getfinny.app",
    "www.cbinsights.com",
    "www.rocketmoney.com"
   ],
   "major_domains": [
    "www.forbes.com"
   ],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9,
    "people_also_ask": 1,
    "related_searches": 1
   },
   "paa": [
    "What is the #1 budgeting app?",
    "What is Dave Ramsey's favorite budget app?",
    "Why not use Rocket Money?",
    "What's better, copilot or rocket money?",
    "Is there a better option than Rocket Money?",
    "How much does Copilot Money cost per month?"
   ],
   "related_searches": [
    "Rocket money alternatives reddit",
    "Rocket Money alternatives free",
    "Rocket Money free alternative Reddit",
    "Best rocket money alternatives",
    "Rocket money alternatives for iphone",
    "Monarch Money",
    "Is Rocket Money free",
    "Is Rocket Money safe"
   ],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "1/10 major platforms (www.forbes.com); AI Overview present",
   "se_results_count": 119
  }
 ],
 "cost": "DataForSEO: 3 calls, $0.00430 of $2.00 budget"
}
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/cms-antifraud.txt`
```
URL: https://www.cms.gov/newsroom/fact-sheets/federal-marketplace-ffe-sbe-fp-anti-fraud-actions
RETRIEVED: 2026-12-11T16:49:59.476664Z
HTTP: 200


Federal Marketplace (FFE and SBE-FP) Anti-Fraud Actions | CMS
Skip to main content
      Centers for Medicare & Medicaid Services
CMS Newsroom
CMS Global Secondary Menu
About CMS
Newsroom
Data & Research
Search the Newsroom
Search
Search
Newsroom
Newsroom Menu
Newsroom
Press Kit
Data
Contact
CMS.gov Home
About CMS
Data & Research
Newsroom
Press Kit
Data
Contact
CMS.gov Home
About CMS
Data & Research
Search
Search
Newsroom Homepage
                  Fact Sheets
                  Federal Marketplace (FFE and SBE-FP) Anti-Fraud Actions
Fact Sheets 
Sep 22, 2026 
Federal Marketplace (FFE and SBE-FP) Anti-Fraud Actions
Marketplace
Share
Federal Marketplace (FFE and SBE-FP) Anti-Fraud Actions
Introduction
Fraud and improper enrollments in the Health Insurance Marketplace
® 
harm consumers, burden taxpayers, and undermine the integrity of the Federal Marketplace. CMS has identified a pattern of unauthorized enrollments and suspicious agent and broker activity in the Federal Marketplace. In response, the agency has moved aggressively to address these issues through a three-pronged strategy: preventing fraudulent and improper enrollments upfront; removing existing unauthorized enrollments; and enforcing CMS regulations governing agents and brokers. 
CMS has launched coordinated efforts with health insurance companies to identify enrollees associated with suspected unauthorized enrollments and cancel confirmed unauthorized enrollments. At the same time, the agency has focused on strengthening policies and enforcing existing regulations governing agents and brokers who assist consumers with enrollment. 
Cancellation of Unauthorized Enrollments
On August 31, 2026, CMS canceled approximately 315,000 enrollments covering over 760,000 individuals after confirmation that these enrollments were unauthorized. This conclusion was the outcome of CMS and health insurance companies review and investigation in accordance with CMS’s existing process for unauthorized enrollments. CMS expects this will result in a return of approximately $2.2 billion in advance payments of the premium tax credit (APTC) for these canceled enrollments. 
CMS will continue working with health insurance companies to identify and investigate potentially unauthorized enrollments, cancel those confirmed as unauthorized to prevent improper subsidy payments in the future, and recoup the associated past APTC payments.
Termination of Non-Compliant Agents and Brokers
Since January 2026, CMS has sent termination notices to over 200 non-compliant agents and brokers. This summer, CMS issued 569 notices of intent to terminate Exchange Agreements to agents and brokers that submitted 2026 applications without identifying applicant information, such as a Social Security Number (SSN). The timeline for non-compliant agents and brokers to respond for the first 100 of the 569 notices of intent to terminate has concluded, and 66 have already received termination notices. CMS expects to send additional termination notices once the timeline for non-compliant agents and brokers to respond to the remaining 469 notices of intent to terminate concludes.
CMS will continue to investigate and issue notices of intent to terminate Exchange Agreements to agents and brokers who we identify are noncompliant with Marketplace standards. CMS will also support state Department
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/ftc-x.txt`
```
URL: https://x.com/FTC/status/2131111404279116147
RETRIEVED: 2026-12-11T16:49:45.286262Z
HTTP: 200


FTC on X: "FTC, states take action against Rocket Money over deceptive savings claims and hard-to-cancel subscriptions. Under settlement terms, Rocket Money must pay $27.5 million and stop unlawful conduct: https://t.co/R416sTbV2w" / X
Post
Log in
Sign up
Post
Log in
Sign up
FTC on X: "FTC, states take action against Rocket Money over deceptive savings claims and hard-to-cancel subscriptions. Under settlement terms, Rocket Money must pay $27.5 million and stop unlawful conduct: https://t.co/R416sTbV2w"
Conversation
Log in or sign up for X
See what’s happening and join the conversation
Continue with phone
Continue with Apple
Continue with Google
 or 
Log in with username or email
Relevant people
FTC
@
FTC
Follow
Official posts from Federal Trade Commission (FTC). X's privacy policy governs here. Reposts, Follows and Likes ≠ Endorsements.
What’s happening
Show more
Terms
·
Privacy
·
Cookies
·
Accessibility
·
US TIDA
·
Ads Info
·
More
© 2026 X Corp.
FTC
@FTC
FTC, states take action against Rocket Money over deceptive savings claims and hard-to-cancel subscriptions. Under settlement terms, Rocket Money must pay $27.5 million and stop unlawful conduct:
FTC, States Take Action Against Rocket Money Over Deceptive Savings Claims and Hard-to-Cancel...
From ftc.gov
7:38 PM · Dec 10, 2026
·
2,125
Views
4
13
23
4

```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/healthcaregov-dates.txt`
```
URL: https://www.healthcare.gov/quick-guide/dates-and-deadlines/
RETRIEVED: 2026-12-11T16:49:44.399335Z
HTTP: 200


When can you get health insurance? | HealthCare.gov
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
)
 or
 https:// 
means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.
HealthCare.gov
Search
Español
Log in
Menu
Español
Log in
A quick guide to the Health Insurance Marketplace
®
Email this page
Email
Print this page
Print
More info
Tips about the Health Insurance Marketplace
®
Getting a Health Insurance Marketplace
®
 plan: 4 steps
Are you eligible to use the Marketplace?
When can you get health insurance?
More info
When can you get health insurance?
Warning: 
Enroll for 2027 now
Fill out an application, compare plans, and enroll in 2027 health coverage. Enroll by December 15 for coverage that starts January 1.
Log in
 or 
create an account
 to start your application.
November 1:
 Open Enrollment starts — first day you can enroll in, renew, or change health plans through the Marketplace for the coming year. Coverage can start as soon as January 1.
December 15:
 Last day to enroll in or change plans for coverage to start January 1.
January 1:
 Coverage starts for those who enroll in or change plans by December 15 and pay their first premium.
January 15:
 Open Enrollment ends — last day to enroll in or change Marketplace health plans for the year. After this date, you can enroll in or change plans only if you qualify for a Special Enrollment Period.
February 1:
 Coverage starts for those who enroll in or change plans December 16 through January 15 and pay their first premium.
Get coverage between January 16 and October 31
 if you qualify for a 
Special Enrollment Period
Special Enrollment Period
A period of time outside of Open Enrollment when you can enroll in or change Marketplace plans
 due to a 
life event
Life change
Like getting married, new baby or dependent, moving, or losing health coverage
. You can apply for free or low-cost coverage through 
Medicaid
A joint federal and state insurance program that provides free or low-cost health coverage to some low-income individuals, families, children, pregnant women, the elderly, and people with disabilities.
Refer to glossary for more details.
 or the 
Children’s Health Insurance Program (CHIP)
A joint federal and state insurance program that provides free or low-cost health coverage to children and pregnant women in families that earn too much to qualify for Medicaid.
Refer to glossary for more details.
 at any time.
What do you want to do next?
Preview plans and prices.
Sign up for emails
 to get reminders and never miss important information.
Download a checklist
 (PDF, 251 KB) to gather everything you need to apply.
Learn more about:
Marketplace coverage
Medicaid and CHIP
Special Enrollment Periods
Email this page
Email
Print this page
Print
Back to top
Resources
About the Affordable Care Act
Regulatory and Policy Information
For Navigators, Assisters & Partners
For Agents and Brokers
For the Media
For Researchers
For States
Information in other languages
Connect with us
Questions? Call 1-800-318-2596
Find Local Help
Facebook HealthCare.gov
This link goes to an external site
You are leaving He
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/healthsherpa-idv.txt`
```
URL: https://faq.healthsherpa.com/en/articles/12524172-identity-verification
RETRIEVED: 2026-12-11T16:50:00.790747Z
HTTP: 200


Identity verification | HealthSherpa Help Center
Skip to main content
English
Español
English
English
Español
English
Search for articles...
All Collections
Additional resources
Compliance & security
Identity verification
Identity verification
Consumers and agents may be asked to verify their identity before accessing HealthSherpa.
Updated this week
Table of contents
Siga las instrucciones 
aquí
 para traducir esta página a otro idioma usando Chrome.
Identity verification helps HealthSherpa remain compliant and protect the security of consumer and agent information.
In this article we’ll cover:
Identity verification at a glance
Verification partners
Consumer identity verification
Agent identity verification
Troubleshooting identity verification issues
Frequently asked questions
Identity verification at a glance
Per Centers for Medicare & Medicaid Services (CMS) regulations, consumers and agents may need to verify their identity before accessing certain features within HealthSherpa.
Identity verification confirms the identity of the user before granting access to the account or application.
Consumers and agents may be able to choose from several CMS-approved verification partners depending on the action they’re completing in HealthSherpa.
Verification partners
Consumers and agents may be able to choose between several CMS-approved partners when verifying their identity. 
Verification partners include: 
Experian
Experian
 uses risk-based authentication to help verify a user’s identity. Risk-based authentication reviews information such as personal details, device signals, and transaction risk signals to determine whether the user’s identity can be confirmed.
Depending on the workflow, Experian may verify identity in the background. Alternatively, users may be prompted to enter their personal information. 
Users may also be prompted to enter their email address.
The user's identity is verified by Experian and they are returned to HealthSherpa.
Persona
Persona
 verifies the user's government-issued photo ID, such as a driver’s license, state ID, or passport. Persona confirms the document is authentic and checks it against the issuing agency’s records. Users will then take a short selfie, which Persona compares to the photo on your ID to confirm you’re the person it belongs to. Some consumers may be asked to confirm additional details against trusted records.
Users can expect the following steps when verifying their identity using Persona.
Step 1: Begin verifying
When users choose Persona, they’ll select Begin verifying to start the process. 
Step 2: Upload a government-issued ID
Users will follow the on-screen instructions to upload a government-issued ID. 
Step 3: Take a selfie
Next, users will take a selfie using their own device, such as a phone, tablet, or computer. 
Consumers using Persona from a device without a camera may be prompted to use a QR code or enter their email address to continue on another device. 
Step 4: Identity is verified
The user's identity is verified and they are returned to HealthSherpa.
ID.me
ID.me
 uses multi-factor verification, including government-issued ID document upload and biometric checks such as selfies, to confirm a user’s identity. Once verified, users may be able to use the same ID.me account across multiple sites without verifying their identity again.   
Step 1: Create an
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/housingwire-rocketmoney.txt`
```
URL: https://www.housingwire.com/articles/ftc-rocket-money-27-5-million-settlement-savings-claims/
RETRIEVED: 2026-12-11T16:50:15.657797Z
HTTP: 200


FTC, five states secure $27.5M settlement with Rocket Money
Skip to content
Inventory
870,936
▼ 14,403
30-yr Fixed Rate
30-yr Fixed
7.40%
▼ 0.13%
Youtube
Facebook
Instagram
Twitter
LinkedIn
Inventory
870,936
▼ 14,403
30-yr Fixed Rate
30-yr Fixed
7.40%
▼ 0.13%
Youtube
Facebook
Instagram
Twitter
LinkedIn
                    Sign In
Subscribe
-->
My
                    Account
-->
clear read posts
';-->
Your Account
Manage Feed
Subscription Options
Newsletters
Podcasts
Company Search
Logout
News
Latest News
Housing Market Tracker
Housing Market
Mortgage
Mortgage Rates
Homebuilding
Reverse
Real Estate
Agents
Brokerage
Technology
Title
Vetted
Intelligence
NEW
Events
The Gathering
AI Summit
Mortgage Banking Summit
Economic Summit
Homebuilder Summit
Webinars
Demo Day
Video
Altos
Rankings
RealTrends Verified
Mortgage Rankings
Homebuilder Rankings
HW Data
Podcasts
More +
My Account
+
Your Account
Manage Feed
Subscription Options
Newsletters
Podcasts
Company Search
Logout
Subscribe
Sign
                In
News
+
Latest News
Housing Market
Mortgage
Mortgage Rates
Homebuilding
Reverse
Real Estate
Agent
Brokerage
Technology
Title
Vetted by HW
Events
+
The Gathering
AI Summit
Mortgage Banking Summit
Economic Summit
Homebuilder Summit
Webinars
Demo Day
Newsletters
Video
Altos
Rankings
+
RealTrends Verified
Mortgage Rankings
Homebuilder Rankings
HW Data
Intelligence
Awards
Podcasts
White Papers
Data Visualized Reports
Product Guides
Marketing Services
HW Media
Youtube
Facebook
Instagram
Twitter
LinkedIn
Legal
 | 
Mortgage
 3 minute read
Rocket Money to pay $27.5M to resolve FTC, state lawsuit
Complaint targets Rocket Money’s savings math
December 10, 2026, 4:34pm 
by 
Flávia Furlan Nunes
News
 > 
Legal
Article Summary
The FTC and attorneys general from five states reached a $27.5 million settlement with Rocket Money, the subscription-management app owned by Rocket Companies, over allegations it exaggerated average user savings and made premium subscriptions hard to cancel.  
AI Summary
The 
Federal Trade Commission
 (FTC) and five state regulators secured a $27.5 million 
settlement 
with personal finance app 
Rocket Money
 over allegations that it misrepresented users’ savings and made its premium subscription difficult to cancel. 
The case was brought by the FTC and the attorneys general of Florida, Maryland, North Carolina, Pennsylvania and Utah. It was filed Thursday in federal court in Maryland.
Regulators allege that Rocket Money — previously known as 
Truebill 
and acquired by 
Rocket Companies
, parent of 
Rocket Mortgage
, in 2021 for 
$1.275 billion in cash
 — repeatedly promoted that its app saves users more than $700 per year on average. 
The complaint states that even under 
Rocket
’s “unsound methodology” for calculating annual savings, users on average saved only a fraction of that amount and “the vast majority of users have saved nothing at all.”
“To support its average savings claims, Rocket Money has also consistently excluded from its calculations data from users who, according to Rocket Money’s own methodology for calculating annual savings, did not save money. However, that is the vast majority of its users,” the complaint states.
In a statement given to 
HousingWire
, a Rocket spokesperson said the app has generated $1.3 billion in gross estimated savings for American consumers.
“We 
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/kffhn-id.txt`
```
URL: https://kffhealthnews.org/insurance/obamacare-aca-marketplace-open-enrollment-new-rules-proof-identity/
RETRIEVED: 2026-12-11T16:49:44.796535Z
HTTP: 200


ACA Sign-Ups Expected To Decline Again With Enrollees Encountering New Hurdles - KFF Health News
				Skip to main content			
			The independent source for health policy research, polling, and news.		
Subscribe
Follow Us
Donate
Search
			Search for:		
Trump 2.0
Back
Trump 2.0
Agency Watch
State Watch
Rural Health Payout
Public Health
Back
Public Health
Vaccines
CDC & Disease
Environmental Health
All Public Health
Audio Reports
Back
Audio Reports
What the Health?
Healthcare Helpline
KFF Health News Minute
An Arm and a Leg
Health Hub
HealthQ
Silence in Sikeston
Epidemic
All Audio
Special Reports
Back
Special Reports
Bill Of The Month
Common Ground
Diagnosis: Debt
Eleven Minutes
Priced Out
Data Grab
Memory Gaps
Growing Up Scared
Denied
Opioid Settlement Tracking
Guns, Race, and Profit
All Special Reports
More Topics
Back
More Topics
Elections
Healthcare Costs
Insurance
Prescription Drugs
Health Industry
Immigration
Reproductive Health
Technology
Rural Health
Race and Health
Aging
Mental Health
Affordable Care Act
Medicare
Medicaid
Children’s Health
All Topics
Medicare Advantage Billing Probe
School Vaccine Mandates
Weight Loss Drugs Coverage
Opioid Settlement Money
Abortion Pill Access
Search
			Search for:		
ACA Sign-Ups Expected To Decline Again With Enrollees Encountering New Hurdles
Share This Story
					Republish this story				
				Copy link			
				Print			
				Email			
				Add Us to Google			
ACA Sign-Ups Expected To Decline Again With Enrollees Encountering New Hurdles
		By 
Julie Appleby
		Dec. 9, 2026	
Republish
 (Eric Harkleroad/KFF Health News)
Sign-ups for Affordable Care Act plans on the federal healthcare.gov website have been bumpy so far this fall, with some consumers hitting stumbling blocks because of new requirements tied to the Trump administration’s anti-fraud efforts.
		This story also ran on 
CBS News
. It can be 
republished for free
.	
Nearly halfway through open enrollment, stiffer identity proofing standards put in place by the administration have left some consumers “abandoning the process altogether,” which could create a ripple effect throughout the economy, according to a 
Nov. 20 letter
 to the Centers for Medicare & Medicaid Services from a conservative advocacy group, Americans for a Balanced Budget.
Meanwhile, Obamacare customers nationally are wrestling with 
rising premiums
 and 
out-of-pocket costs
 — an affordability concern that helped propel Democrats to their midterm election gains.
Insurers, brokers, and 
advocacy groups
, citing snags caused by some of the anti-fraud changes, are lobbying federal officials to broadly extend open enrollment.
The new processes are “hurting Americans every day, those who are underserved, who may not have a computer, who may not have an iPhone, who may not have credit,” said Ronnell Nolan, president and CEO of Health Agents for America, a professional membership and advocacy group for insurance brokers. “Just because they are poor doesn’t mean they are fraudulent.”
CMS, which administers Obamacare enrollment in 29 states that rely on the federal healthcare.gov system, has not yet released any data on how numbers compare with the sign-up season a year ago. It’s widely expected that the total number of people who sign up will decrease for the second year in a row.
President Donald Trump is a long-standing opponen
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/kffhn-shopping-tips.txt`
```
URL: https://kffhealthnews.org/insurance/aca-obamacare-open-enrollment-marketplace-shopping-tips-premiums-costs-cms-changes/
RETRIEVED: 2026-12-11T16:50:00.367393Z
HTTP: 200


Shopping for an ACA Plan This Year? Here’s What You Need To Know - KFF Health News
				Skip to main content			
			The independent source for health policy research, polling, and news.		
Subscribe
Follow Us
Donate
Search
			Search for:		
Trump 2.0
Back
Trump 2.0
Agency Watch
State Watch
Rural Health Payout
Public Health
Back
Public Health
Vaccines
CDC & Disease
Environmental Health
All Public Health
Audio Reports
Back
Audio Reports
What the Health?
Healthcare Helpline
KFF Health News Minute
An Arm and a Leg
Health Hub
HealthQ
Silence in Sikeston
Epidemic
All Audio
Special Reports
Back
Special Reports
Bill Of The Month
Common Ground
Diagnosis: Debt
Eleven Minutes
Priced Out
Data Grab
Memory Gaps
Growing Up Scared
Denied
Opioid Settlement Tracking
Guns, Race, and Profit
All Special Reports
More Topics
Back
More Topics
Elections
Healthcare Costs
Insurance
Prescription Drugs
Health Industry
Immigration
Reproductive Health
Technology
Rural Health
Race and Health
Aging
Mental Health
Affordable Care Act
Medicare
Medicaid
Children’s Health
All Topics
Medicare Advantage Billing Probe
School Vaccine Mandates
Weight Loss Drugs Coverage
Opioid Settlement Money
Abortion Pill Access
Search
			Search for:		
Shopping for an ACA Plan This Year? Here’s What You Need To Know
Share This Story
					Republish this story				
				Copy link			
				Print			
				Email			
				Add Us to Google			
Shopping for an ACA Plan This Year? Here’s What You Need To Know
		By 
Julie Appleby
		Oct. 23, 2026	
Republish
					Disponible en Español				
 (Patrick Sison/AP)
Consumers who buy Affordable Care Act health insurance are going to see changes both big and small as open enrollment for 2027 coverage kicks off. These include premium increases, possible additional identity checks, potential delays in working with a broker, and new limits on which immigrants can get subsidies.
		This story also ran on 
CBS News
. It can be 
republished for free
.	
Shoppers need to plan accordingly.
Open enrollment starts 
Nov. 1 in most states
. Idaho, Connecticut, and Massachusetts start earlier, and some states are already allowing “window shopping” to check premium rates.
A continued decline in overall enrollment is expected, mainly because of the expiration of enhanced subsidies at the end of 2025. Policy experts say the end of those subsidies 
led millions
 to drop or lose coverage through the first few months of this year.
But the Trump administration sees victory in the falling enrollment, crediting its various efforts to reduce fraud, including the August cancellation of policies covering 760,000 enrollees suspected to be improperly signed up. A small number of those enrollees have 
regained coverage
.
Have Your ID Ready
One of the biggest changes will be increased scrutiny of both consumers and agents via requirements aimed at thwarting fraud or improper enrollments. For consumers, it could slow the enrollment process.
The new rules
, outlined in a Centers for Medicare & Medicaid Services FAQ, affect only consumers using agents or brokers to help them enroll through the federal marketplace, which serves 29 states. They do not apply to state-based exchanges, which have their own rules and have in most cases been 
more successful
 at preventing fraudulent sign-ups.
For starters, all consumers using an agent in the f
```
### `reports/mindmap-pass/2026-12-11-xtrends-run/research/sources/ncdoj-rocketmoney.txt`
```
URL: https://ncdoj.gov/attorney-general-jeff-jackson-reaches-27-5-million-settlement-with-rocket-money-customers-to-get-refunds/
RETRIEVED: 2026-12-11T16:49:45.030222Z
HTTP: 200


 -->
 -->
 and 
 tags on every page of your site.
-->
Attorney General Jeff Jackson Reaches $27.5 Million Settlement with Rocket Money; Customers to Get Refunds - NCDOJ
Skip Navigation
Attorney General Josh Stein
 -->
File a Consumer Complaint
Submit
Report a Robocall/Text
Robocall Hotline:
-->
(844)-8-NO-ROBO
-->
All Other Complaints:
-->
(877)-5-NO-SCAM
-->
Outside NC:
-->
919-716-6000
-->
En Español:
-->
919-716-0058
-->
Menu
About DOJ
About DOJ
About the Attorney General
Employment
Legal Internships
DOJ Delivers
I Want To…
Submit Complaint
General Consumer
Robocalls & Telemarketing
Price Gouging
Elder Fraud
Motor Vehicle
Medicaid Provider Fraud and Patient Abuse
Animal Cruelty
Submit Request
News & Alerts Signup
Free Credit Freeze
Lift Security Freeze
Address Confidentiality
Public Records
Nonprofit Asset Transfer Notice
Notice of Modification of a Charitable Trust
Report
Misconduct
Security Breach
Covid-19 Utility Service Provider
Prepaid Entertainment Bond Report
Get Help & Tips
Top Consumer Tips
Identity & Privacy
Stay Safe Online
Reduce Junk Mail
Stop Telemarketers
Victim’s Resources
Get Legal Support
Find an Attorney
Change Law/State Policy
Pardon a Crime
How We Help
Protecting Consumers
Internet Safety
Identity Theft
Medicaid Provider Fraud and Patient Abuse
Responding to Crime
Fentanyl Crisis
Opioid Epidemic
Public Protection
Outreach
Protecting Children
Protecting Seniors
Open Government
Our Environment
State Crime Lab
Law Enforcement Training
Legal Services
Civil Rights Unit
Law Enforcement Training + Certification
Law Enforcement Training & Standards
Criminal Justice Education & Training Standards
Staff Directory
Annual School Directors’ Conference
Forms & Publications
Officer Certification Programs
Training Evaluations for Out of State, Military, and Federal Law Enforcement Transfers
Training Certification Programs
Professional Certificate Program
Commission and Committee Information
Advisory Groups
Investigations
Program Auditing
Criminal Justice Fellows Program
Sheriffs’ Education & Training Standards Division
Professional Certificate & Service Award Programs
Sheriffs’ Standards Commission Meeting Information
Final Agency Decisions
North Carolina Law Enforcement Accreditation
NCLEA – Accreditation Manager’s Resources
NCLEA – Assessor’s Resources
Officer Search: Certification Status
Newsroom
Sexual Assault
Sexual Assault Resources
Sexual Assault Kit Tracking
Law Enforcement Resources
Contact
Attorney General Jeff Jackson Reaches $27.5 Million Settlement with Rocket Money; Customers to Get Refunds
FOR IMMEDIATE RELEASE
Thursday, December 10, 2026
Contact: comms@ncdoj.gov
919-538-2809
RALEIGH — Today, Attorney General Jeff Jackson, along with a bipartisan coalition of attorneys general and the Federal Trade Commission (FTC), reached a $27.5 million settlement with Rocket Money, Inc. to resolve allegations that the company misled people about its app and services. Consumers will receive $25 million in refunds.
Consumers who are eligible for a refund will be contacted by a claims administrator.
“Rocket Money used the exact playbook that it told customers it would protect them from,” 
said 
Attorney General Jeff Jackson
. 
“People thought they were paying for Rocket Money to cancel subscriptions they didn’t want or need. Instead, they ended up payin
```


## CLOSED FACT LIST (WRITE-STAGE ADDENDUM — AUTHORITATIVE; anything not on this list you do not know)
Date of writing: December 11, 2026. Dec 15, 2026 is 4 days away (model output). Do NOT name a weekday for Dec 15.
Run-specific guardrails F-1..F-6 are resolved below; obey them over any looser wording above.

### Dates (HealthCare.gov "When can you get health insurance?" page, read Dec 11, 2026; deep link https://www.healthcare.gov/quick-guide/dates-and-deadlines/)
- Nov 1: Open Enrollment starts. Dec 15: last day to enroll in or change plans for coverage to start Jan 1. Jan 1: coverage starts for people who enroll or change plans by Dec 15 AND pay their first premium. Jan 15: Open Enrollment ends; after that you can enroll or change only with a Special Enrollment Period. Feb 1: coverage starts for people who enroll or change plans Dec 16 through Jan 15 and pay their first premium.
- HealthCare.gov banner: "Enroll by December 15 for coverage that starts January 1." Phone on that page: 1-800-318-2596 (Marketplace). Medicaid and CHIP applications are accepted at any time.

### Scope of the new ID rules (KFF Health News, Julie Appleby, Oct 23, 2026; https://kffhealthnews.org/insurance/aca-obamacare-open-enrollment-marketplace-shopping-tips-premiums-costs-cms-changes/ ; KFF says the rules are outlined in a CMS FAQ)
- The rules affect only consumers using agents or brokers to enroll through the federal marketplace, which serves 29 states. They do not apply to state-based exchanges, which have their own rules.
- All consumers using an agent in the federal marketplace must get a one-time confirmation code or link, by text message, email or automated phone call from one of the private enrollment platforms their agent uses, to authorize a specific agent. Returning consumers with incorrect or outdated contact information must first call the federal marketplace or submit an application online to update it.
- Consumers deemed "high-risk" must verify their own identity before authorizing an agent. Per KFF's summary of the CMS definition, high-risk means first-time applicants, or people with existing coverage whose application involves a change of state, or people working with a new or different agent, or people with a monthly premium payment of $30 or less.
- High-risk consumers must prove identity through a CMS-approved third party such as Experian, which generally asks questions only the consumer should be able to answer. People who fail may be asked to call Experian's help desk or submit their applications themselves by creating a healthcare.gov account, which requires uploading identification such as a driver's license, a passport, immigration papers or another form of ID.

### Where applicants are stalling (KFF Health News, Dec 9, 2026; https://kffhealthnews.org/insurance/obamacare-aca-marketplace-open-enrollment-new-rules-proof-identity/)
- Verification steps "can include uploading documents, answering questions drawn from credit histories, or using a camera on a phone or computer to show their faces." It "can take a while and several tries," per a Houston brokerage co-founder quoted by KFF. Agents quoted say sign-ups that used to take half an hour now take an hour or more.
- Experian credit-history questions can be hard for people who pay cash for most things or are younger with little credit history (a University of South Florida public health professor quoted by KFF).
- Brokers and advocacy groups asked CMS to extend the Dec 15 deadline to Dec 31 for coverage starting Jan 1, and to move the final deadline for 2027 coverage from Jan 15 to Jan 30. As of KFF's Dec 9 story, CMS press officials did not respond to questions about whether it is considering the requests. KFF notes extensions have happened before, most recently in 2021. Tell readers to check HealthCare.gov for any change. Do not say an extension was granted.
- Nov 25, 2026: regulators announced a Special Enrollment Period through the end of January for some lawfully present immigrants who could not complete enrollment by Dec 15; CMS contacts them to give access. Describe it only that way. Do not describe eligibility beyond that.
- KFF (Dec 9): the administration said in August the requirements are needed to thwart "bad actors" and combat improper or unauthorized enrollments.

### Verification partners and fixes (HealthSherpa Help Center, "Identity verification", read Dec 11, 2026; https://faq.healthsherpa.com/en/articles/12524172-identity-verification). HealthSherpa is one private enrollment platform; other broker platforms may use different partners, and verification done through HealthSherpa does not transfer to other platforms. Attribute every item here to HealthSherpa's FAQ.
- Partners named: Experian, Persona, ID.me (CMS-approved partners; the available ones depend on the user and action).
- Experian may verify in the background (risk-based authentication reviewing personal details, device signals and transaction risk signals) or prompt the user for personal information or an email address. If an application is flagged high risk and Experian cannot verify the consumer, the consumer can use Persona or ID.me.
- Persona: upload a government-issued photo ID (driver's license, state ID or passport), then take a short selfie compared with the ID photo. On a device without a camera, Persona may prompt a QR code or email to continue on another device.
- ID.me: multi-factor verification with government ID upload and biometric checks such as selfies; the same ID.me account may be reusable on other sites. A user can say they have no smartphone and upload documents instead.
- If verification fails, error messages may advise: wait at least 30 minutes before trying again; leave the page open and contact Experian at 833-203-6550 and note the reference number shown; contact the support team; or choose another verification partner such as Persona or ID.me.
- If it still fails, a consumer must contact the Marketplace to proceed (HealthSherpa).
- Shared or non-personal device: Experian may not be able to verify; likely need another pathway. Link will not open or camera will not turn on: copy the link into Chrome or Safari instead of opening it in an email or another app; keep the browser up to date; turn on camera permissions. Selfie step fails: use a well-lit area, clean the camera lens, hold the device at eye level, remove glasses, follow prompts slowly, or choose another partner.
- Use the words "selfie" or "camera face check". NEVER say "video" for the check.

### Why the checks exist (CMS fact sheet, Sep 22, 2026; https://www.cms.gov/newsroom/fact-sheets/federal-marketplace-ffe-sbe-fp-anti-fraud-actions)
- On Aug 31, 2026 CMS canceled approximately 315,000 enrollments covering over 760,000 individuals after confirming they were unauthorized. (Optional one-sentence context only.)

### Site calculator example (ModernWallet ACA subsidy calculator; illustrative, NOT a ZIP-code quote)
- A two-person household with $50,000 of expected 2027 modified adjusted gross income, a $600 benchmark premium and a $550 chosen plan gets a $268.85 monthly federal credit and pays $281.15 a month, if every other eligibility condition is met (src/data/benefits-spokes.ts). Missing Dec 15 means a Feb 1 start: January has no Marketplace coverage, so that month's $281.15 would not be owed, and care that month is not covered by the plan. NEVER call the credit "lost" and NEVER call $281.15 a "cost of missing the deadline."

### Executed model (output.json): 4 days from Dec 11 to Dec 15; 31 days from Dec 15 to Jan 15; Feb 1 start leaves 31 days (Jan 1 to Jan 31) without Marketplace coverage; example first premium $281.15.

### Required framing (guardrails)
1. FIRST ANSWER (section 1, first sentence, ≤25 words, contains a number+unit): coverage starts Jan 1 only if you choose a plan and pay the first premium by Dec 15; otherwise Feb 1. Within section 1 scope the ID rules to people using an agent or broker on the federal HealthCare.gov marketplace (29 states) and tell state-exchange users to check their own deadline.
2. Section 2 = the top-half 3-scenario table (180 to 240 words incl. table), as a structured `table`/pipe table: Path | When it applies | Steps | Source | Dec 15 risk. Rows: (1) Experian passes in the background; (2) Experian fails: wait 30 minutes and retry or call Experian's help desk, then Persona or ID.me ID upload plus selfie if your agent's platform offers them; (3) apply yourself: create a HealthCare.gov account and apply with an ID upload (KFF). Put the visible attribution right before the table: "In our internal scenario analysis, we modeled three paths against the Dec 15 and Jan 15 dates ..." and say readers can check the dates on the HealthCare.gov page and the steps on the linked pages. Do NOT claim we tested any path, timed any path, or measured pass rates.
3. Walk-away counterexample inside section 2, conditional: "Walk away from the broker path and apply yourself only if Experian has failed and your agent cannot offer another partner" and "If you cannot pay the first premium by Dec 15, finishing verification still gives a Feb 1 start, so plan for a January without Marketplace coverage." NOT a blanket "skip the broker". Also a "What would change our answer" sentence: CMS extension or different state-exchange dates.
4. Link /budget/aca-subsidy-calculator/ prominently near the table (anchor: ACA subsidy calculator), with the illustrative example labeled illustrative. Link /compare/aca-vs-medicaid/ (anchor: ACA vs Medicaid) and /guides/medicaid-work-requirements-2027-hold-harmless/ (anchor: Medicaid work requirements) as in Approved Internal Outbound Links.
5. A "Who This Is Not For" paragraph (state-exchange users, people who qualify for Medicaid or CHIP who can apply any time, anyone who needs a decision about plan choice) and a closing takeaway (Our Takeaway) that answers: switch to the path you can finish and pay for by Dec 15; if you cannot, enrollment through Jan 15 gives a Feb 1 start with an uncovered January. Final body sentence is a concrete next step containing the phrase "ID verification". No individualized medical or insurance advice. No Conclusion/Summary heading. Disclaimer text only in `disclaimerText` (bottom).
6. FAQ (3 to 5, sentence-case questions, direct answer first): how long does ID verification take on HealthCare.gov (no official time found; sources say several tries, an hour or more for agents, 30-minute wait before retry); does HealthCare.gov use ID.me (the sources we read name Experian for HealthCare.gov-side checks and Persona or ID.me on HealthSherpa's platform; we did not find a source saying HealthCare.gov itself uses ID.me); what to do if ID verification fails; can I still enroll after Dec 15 (yes through Jan 15 with a Feb 1 start, first premium rule).
7. `sources`: list HealthCare.gov dates page, KFF Health News Dec 9 and Oct 23 stories, HealthSherpa Help Center identity verification page, CMS fact sheet. Link first mention of each organization with its URL from the allowed list. Name Experian, Persona and ID.me in plain text with no link (no URL for them is on the allowed list).
8. `reviewerNote`: 2 sentences, plain-English, tied to this page, no medical/insurance advice for an individual, no em-dashes.
9. Do NOT mention Rocket Money, Politico, the scout email or X posts. Do NOT mention Monday.
