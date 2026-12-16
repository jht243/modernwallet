# Approved Page Assignment: `/mortgage/payoff-calculator/` (`payoff-calculator`)
- **Action ID:** `A4` (update existing body text)
- **Active Mindmap Track:** `guide`
- **Title:** Add an additive answer section to /mortgage/payoff-calculator/ with a top-half 3-scenario table (extra monthly, one lump sum, biweekly) plus a worked payoff-amount-vs-balance example (per-diem interest and fees), a walk-away counterexample, matched links, a Publisher's Take and 3-4 FAQs; bump the updated date; preserve title, H1 and slug.
- **Page Type / Format / Medium:** guide | section + 3-scenario table in existing calculator page | text + comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** How fast can I pay off my mortgage with extra payments, and why is the payoff amount higher than my balance? [PAA 6/6 on-topic: 'How to calculate your mortgage payoff?', 'What happens if I pay an extra $1000 a month on my mortgage?', 'Why is my mortgage payoff amount higher than my balance?'; ac 113/301 mortgage-payoff completions]
- **Working Answer (Col 11):** Figure: on $300,000 at 6.75% over 30 years, an extra $200 a month, one $10,000 lump sum or biweekly payments each shorten the payoff by a different number of years, and the payoff quote exceeds the statement balance by the interest accrued to the payoff date.
- **Answer Placement (Col 12):** section 1: "How Much Sooner Will Extra Payments Pay Off Your Mortgage?"

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1 direct intent. 'mortgage payoff calculator' 40,500/mo KD 52 (SEMRUSH, 2026-12-16); 113 intake rows enrich this page: payoff date, how fast, 5/10-year payoff, biweekly plus extra, lump sum, escrow and taxes, payoff vs balance, vs invest/HELOC. lookup: /mortgage/payoff-calculator/ exists (updated 2026-10-14) with an extra-payment section and three payoff-vs-balance FAQs, but 0 mentions of biweekly, one of lump sum, no target-date answer and no worked payoff-amount example.
- **Keyword Evidence:** "Top 10 is small calculator sites (moneycalckit.com, decidemint.com, mortgcalc.com) and lender pages; 0/10 major platforms, no forum domination, AI Overview present. PAA 6/6 on-topic."
- **Why New Page / Angle:** Add an additive answer section to /mortgage/payoff-calculator/ with a top-half 3-scenario table (extra monthly, one lump sum, biweekly) plus a worked payoff-amount-vs-balance example (per-diem interest and fees), a walk-away counterexample, matched links, a Publisher's Take and 3-4 FAQs; bump the updated date; preserve title, H1 and slug.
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
- Because this row refreshes/enriches an existing non-exempt page (`body` edit in `search-gap`, `autocomplete`, `page-1-2`, or `mindmap-pass`), inspect the existing live page before splicing: if the existing page currently lacks ANY of the 5 quality signals — (1) a Paragraph-1 concrete numeric hook WITH unit (`P1_CONCRETE_NUMBER_RE`), (2) a top-half (`<= 40%` offset) `180–240w` (`>= 160w`) 3-scenario internal cost/workload/spec/advisory comparison model + structured `table`, (3) an explicit `walk away if` / `skip ... when` counterexample, (4) a contextual link to any matched site calculator, or (5) a wired 2-sentence (`>= 18` words) *Publisher's Take* in the site's reviewer-notes store on non-medical sites (`/mortgage/payoff-calculator/` currently LACKS a registered Publisher's Take — you MUST register one via `mindmap-tracks.py register-reviewer-note` in this edit!) — you **MUST additively backfill every missing 5-Signal element in this same edit** while preserving the existing `<title>`, `<h1>`, `slug`, and existing verified copy (and bumping `updatedDate` / `dateModified`).

## Generate Fresh Page-Specific Reviewer Note (Required — Jonathan Teplitsky)
- **Label:** `Publisher's Take` · **Angle:** Harvard Business School MBA, Amazon/Uber Operating Leader & Licensed Florida Real Estate Agent (#3440355)
- **Jonathan's Calm Executive Voice (CRITICAL):** Write 2 to 3 short, clean sentences (10–22 words per sentence; ~22–55 words total) in plain executive business English explaining ONE clear high-level takeaway and why the owner or buyer actually cares. NEVER cram multiple pricing tiers into a run-on sentence, and NEVER use robotic AI Mad-Libs ("The friction after month one is...", "The biggest trap...", "walk away", "on paper", "blow past your base seat").
- **Verified Background Context (reference ONLY when genuinely natural; never paste stiff boilerplate, never invent anecdotes, and never cite Dapper Labs):**
  - Harvard Business School MBA (2014-2016); B.A. Defense Language Institute Foreign Language Center (2013-2014)
  - Founder & CEO, Layer3Labs (2020-2025): led 15 developers building AI/Web3 tools, marketplaces, and 17 games; grew B2C platform to 1.5M+ users with $0 marketing spend; advised Bowlero, NBCU, Jane Goodall Institute
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write 2 to 3 short, clean sentences (10-22 words per sentence; roughly 22-55 words total) in calm, direct executive business English, as a founder advising another business owner or buyer across a table.
  - Focus on ONE clear high-level takeaway and explain why the owner or buyer actually cares (e.g., customer-facing output quality, impacting the entire organization, paying more across 3 or 4 subscriptions, losing search rankings, or surprise post-closing assessments). Do NOT cram multiple pricing tiers or technical table specs into a run-on sentence.
  - Use plain conditionals and natural transitions ('If your organization has more than...', 'If you're looking to...', 'However,...') with natural contractions (don't, it's, you're, can't).
  - NEVER use try-hard copywriter slang or AI Mad-Libs formulas: never write 'The friction after month one is...', 'After month one, the trap...', 'The biggest trap in...', 'Don't let a sticker price fool you', 'walk away', 'blow past your base seat', 'eat the whole group's allowance', or 'on paper'.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' constructions, academic phrasing ('Mathematical modeling shows...', 'cannot be discounted for individuals seeking'), or banned AI buzzwords (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - Only use 'we' when speaking naturally about real work your team runs (e.g., 'Getting off WordPress is one of the first sprints we complete with new clients.'). Never paste stiff boilerplate ('Based on our work optimizing operations across over 7...'), never invent anecdotes, never cite Dapper Labs, and never copy a sample quote verbatim.
- **Real Examples Written by Jonathan (Match This Calm, Direct Cadence — NEVER copy verbatim):**
  - "Business owners need to be careful when usage is almost at its limit. When ChatGPT hits its rolling cap, it will switch to a weaker model mid-conversation without warning, reducing the quality of output. This can cause issues if the content created is customer-facing."
  - "One complicated prompt using a frontier model can easily wipe out pooled usage across an entire team. Admins need to create per-user spend caps to avoid a single user impacting the entire organization."
  - "Wrike makes you buy seats in blocks of five, and if your organization has more than 15 users, you're pushed into a much more expensive plan. If you have a smaller team with basic task tracking, a simple per-seat tool like ClickUp or Trello makes much more financial sense."
  - "Getting off WordPress is one of the first sprints we complete with new clients. However, this requires a strict supervised process to ensure we don't lose hard-won search rankings."
  - "Most business owners only compare Stripe's base swipe rate and overlook international card fees and chargeback costs. If a big share of your customers are overseas, run the numbers on those extra fees before switching processors."
  - "Paying off your highest-interest debt first saves the most money, but may not have the biggest motivational impact. Knocking out a couple of smaller balances early gives people the momentum they need to actually stick with the plan."
- **Publish Registration (prefer dedicated voice call):** Run `python3 .claude/tools/mindmap-tracks.py generate-reviewer-note --route "/mortgage/payoff-calculator/" --title "payoff-calculator" --register` (or include `"reviewerNote": {"label": "Publisher's Take", "note": "<2-3 short calm executive sentences>"}` and run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/mortgage/payoff-calculator/" --note "<fresh 2-3 sentence quote>"`).

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/mortgage",
    "title": "Mortgage",
    "placementInstruction": "Link and call out `/mortgage` (Mortgage) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/tax-resolution/back-taxes-impact-calculator",
    "title": "Back Taxes Impact Calculator: What Happens to Your Life",
    "placementInstruction": "Link and call out `/tax-resolution/back-taxes-impact-calculator` (Back Taxes Impact Calculator: What Happens to Your Life) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/mortgage/extra-payment-calculator",
    "title": "Mortgage Extra Payment Calculator",
    "placementInstruction": "Link and call out `/mortgage/extra-payment-calculator` (Mortgage Extra Payment Calculator) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-035",
    "publicDescription": "A merchant-cash-advance investment business",
    "relationship": "Client projects",
    "topic": "Finance operations",
    "workSummary": "Accounting engine for merchant-cash-advance data: uploads, validation, journal entries and QuickBooks export. Signed project agreements and sign-off folders are present.",
    "possibleUses": "Keeping accounting calculations predictable; converting different vendors’ files into consistent QuickBooks entries, with checks and a record of each step.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A merchant-cash-advance investment business, we saw this exact workflow bottleneck around finance operations...\" or \"As we saw working with A merchant-cash-advance investment business, a tool like this fits best when...\"",
    "outcomeLeads": []
  },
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
  }
]
```

## Reviewer Guardrails (Must Respect)
- F-ALL-1: Review profile is under-stated as STANDARD floor escalated only if the auditor finds a consequential claim; these pages state loan payments, payoff dates, APY earnings and real-pay conclusions that readers act on.
- F-A4-1: A4 plans a 3-scenario extra/lump-sum/biweekly table on /mortgage/payoff-calculator/ but the duplicate review never names the sibling pages that already own those intents: /mortgage/extra-payment-calculator/, /mortgage/early-payoff-calculator/ (both in spokes-mortgage.ts) and /biweekly-mortgage-calculator/.
- F-A1-1: The 2026-27 FSA rates apply only to Direct Loans first disbursed 2026-07-01 through 2027-06-30; the presets must not be presented as every student's rate, and the source's PLUS row covers parent and graduate/professional PLUS without confirming current grad-PLUS availability.
- F-A1-2: The existing generic /loan-payment-calculator/ already returns payment, total interest and the effect of an extra payment, but A1's duplicate rationale and outbound links do not mention it.
- F-A2-1: A2 answer states APY = (1 + r/n)^n - 1, while the cited Reg DD source states the interest-based formula APY = 100[(1 + Interest/Principal)^(365/Days) - 1].
- F-A3-1: The new spoke data file src/data/spokes-autocomplete-1216.ts must be registered in the spokes aggregator (src/data/spokes.ts, as spokes-autocomplete-1209 is) or the route will not render.
- F-MECH-1: Small accounting text mismatches: A1 is credited with 129 intake rows but the CSV routes 130 rows to A1 (new 284 = 130+142+12); exclusions say dropped rows include exact duplicates but all 40 dropped rows are alphabet-sweep noise and no exact duplicate exists; three dropped rows are arguably adjacent rather than noise (C0734 'salary calculator lausd', C1038 'student loan calculator kansas', C0851 'salary calculator x city').

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"calculated"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write",
  "route": "/mortgage/payoff-calculator/",
  "readerQuestion": "How fast can I pay off my mortgage with extra payments, and why is the payoff amount higher than my balance? [PAA 6/6 on-topic: 'How to calculate your mortgage payoff?', 'What happens if I pay an extra $1000 a month on my mortgage?', 'Why is my mortgage payoff amount higher than my balance?'; ac 113/301 mortgage-payoff completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/approval-manifest.json",
      "sha256": "41e106fc27d391d45a0f44f60a29dd8f801bc0679c5e025d2ab0d66a51c673d3"
    },
    "review": {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/chart-review.json",
      "sha256": "e7bd2ee431d96b8ecb44605bdfacc38fc3a3ce80ec82d39871a09d23f29c952b"
    },
    "actionId": "A4"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Top half, immediately after the calculator's opening answer",
    "reason": "The three payoff levers are a finite set of cases, so a table answers faster than another input form; the existing calculator already takes the extra payment.",
    "readerInputs": [
      "Existing calculator inputs: balance, rate, remaining term, extra payment"
    ],
    "interaction": {
      "decision": "not-useful",
      "reason": "The existing mortgage payoff island above already takes the extra-payment input; the new section is three finite cases plus one worked example, so a second widget adds nothing a table does not."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "The result and schedule update instantly on input change; a static layout with a reduced-motion-safe table answers faster than decorative motion."
    }
  },
  "basis": "calculated",
  "decisionGap": "Readers cannot see how an extra monthly payment, a one-time lump sum and biweekly payments compare on the same loan, and why the payoff quote exceeds the statement balance.",
  "finding": "On $300,000 at 6.75% over 30 years (payment $1,945.79), an extra $200 a month pays the loan off in 276 months and saves $109,927.52 of interest, biweekly half payments in about 287 months saving $95,553.00, and one $10,000 lump sum at the first payment in 325 months saving $58,345.70. After 60 payments the principal is $281,627.13, and 20 days of interest at $52.08 a day lifts the payoff to $282,668.76 before fees.",
  "conditions": "Extra money must be applied to principal; biweekly is modeled as 26 half payments with interest at rate/26 per period, which approximates a servicer program; payoff example uses simple daily interest on a 365-day year with no fees or escrow.",
  "whatWouldChange": "A prepayment penalty, a servicer that holds extra payments unapplied, a biweekly program that charges a fee or only applies full payments, or higher-return debt or an unfunded emergency fund reverses the prepay-first answer.",
  "caseSelection": {
    "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/evidence/payoff-calculator/cases.json",
    "sha256": "f34dd5f285ff5e1f47c8bd0e8a8d0713135e726797c52d141c842f651c335747"
  },
  "caseDecisions": "Retrieved cases.json reviewed; matches are anonymized owned-app and finance-operations records. None supports a mortgage payoff outcome claim, so no client record is used; the page attributes figures to our internal calculation.",
  "sourceArtifacts": [
    {
      "path": "reports/keyword-pass/2026-12-16.autocomplete.brief.txt",
      "sha256": "696042f49ab1c293f92d9bad3d09e47e9991b880f5db72028aeb41ce54bd4388"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/candidate-dispositions.csv",
      "sha256": "4b57df2d80f6c218b7b93409647e5b639cd6f8d8a40aa40f920004616e1fe92f"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/coverage-lookup.txt",
      "sha256": "d6a3b9908bc02e9ec609caf4966df4b4fccb0b1915ece62499b39ba4dbbd24ee"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/keyword-volumes.json",
      "sha256": "42647280125a47843bf88149b2d3738a7661fa1397f2278d398630c78b8e5063"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/serp.json",
      "sha256": "7ca8a6ecdc2664446223f82fc5d203db41f60583637e5e32cf5215d6164f52ba"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/ecfr-reg-dd-apy-appendix-a.txt",
      "sha256": "779a4fb7428ed95c45c7bb9b94855358cbed6476af504938a2a100b338effd9f"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/fsa-direct-loan-rates-2026-27.txt",
      "sha256": "6ed73b28e2ba9df084e5c089c0bee3aff2995b0b8d3d1d44b902b19813ca632c"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/bls-eci-news-release.txt",
      "sha256": "2ef52296cd56b4081304a0407c0c61fbeaad3c6298f0111532d7cd1471927471"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/bls-cpi-news-release.txt",
      "sha256": "6d420e473ee9b7f5b730d8e32eb4e60db6758e32992509a29c207a57de0eb592"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/ecfr-reg-z-1026-36.txt",
      "sha256": "8f2b7d5b4282a5c4e4f053c52de7295c3ab14ba63294f62c7d5aa72356396c22"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/cfpb-payoff-statement.txt",
      "sha256": "4f2d858b2e4c056ed1190e19aeec263b4c99c796ae11d176c3f65b26d32ad8c3"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/cfpb-student-loans.txt",
      "sha256": "7c50a3b8c3b5d47b05dc0cd011e4c19e4fe5169c1bd3025a9d4a06860ec6673e"
    }
  ],
  "method": "Monthly amortization with P&I = P r / (1 - (1+r)^-n); extra payment and lump sum applied to principal; biweekly modeled as 26 half payments a year; payoff = principal + per-diem interest x days.",
  "units": "USD, months, years",
  "limitations": "Fixed-rate loan; no escrow, fees, taxes, recast or servicer-specific allocation rules.",
  "counterexample": "With a prepayment penalty, unapplied extra payments, or higher-rate debt, prepaying the mortgage is not the better use of the cash.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/runs/2026-12-16-autocomplete/evidence/payoff-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/evidence/payoff-calculator/model.py",
      "sha256": "511b530000749ba2d14820652e1ba6342eaa56b12d85ddd61bc44d3a880da102"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/cfpb-payoff-statement.txt",
        "sha256": "4f2d858b2e4c056ed1190e19aeec263b4c99c796ae11d176c3f65b26d32ad8c3"
      },
      {
        "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/ecfr-reg-z-1026-36.txt",
        "sha256": "8f2b7d5b4282a5c4e4f053c52de7295c3ab14ba63294f62c7d5aa72356396c22"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/evidence/payoff-calculator/output.json",
      "sha256": "e680fe8aa4fc15716427eb435fc9d08ec57d271d0ee50a345b75f8c51dd56313"
    }
  },
  "takeaway": "For a fixed-rate mortgage with no prepayment penalty, an extra monthly amount beats a one-time $10,000 lump sum on the same $300,000 loan, and biweekly payments land between them. Walk away from prepaying if the loan has a penalty or you carry higher-rate debt. Basis: our internal calculation. It changes if the servicer does not apply extra money to principal.",
  "presentationArtifacts": [
    {
      "path": "src/data/spokes-mortgage.ts",
      "sha256": "1e44a89bc993047aad9783f3bb32f215f9331d8aab06f8b03896374c1e96b204"
    }
  ],
  "sourceUrls": [
    {
      "url": "https://www.consumerfinance.gov/ask-cfpb/what-is-a-payoff-statement-en-1943/",
      "checkedAt": "2026-12-16"
    },
    {
      "url": "https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?part=1026&section=1026.36",
      "checkedAt": "2026-12-16"
    }
  ],
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Fixed-rate loan; no escrow, fees, taxes, recast or servicer-specific allocation rules.",
    "publicMethod": "In our internal calculation, we ran the amortization for each scenario on the same loan; inputs and assumptions are shown beside the table.",
    "placement": "Top-half section 1 table."
  },
  "growth": {
    "originRoutine": "mindmap-pass autocomplete 2026-12-16",
    "queryFamily": "mortgage payoff calculator",
    "hypothesis": "Additive payoff-lever table improves coverage for payoff queries",
    "primaryMetric": "incremental Google clicks",
    "baseline": "existing page pre-edit GSC window",
    "comparator": "unchanged mortgage spokes",
    "reviewWindows": {
      "day28": "first 28 complete live days",
      "day56": "second 28 complete live days"
    },
    "outcomeStatus": "not-yet-published"
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "inputs": {
    "balance": 300000.0,
    "rate_pct": 6.75,
    "term_months": 360,
    "units": "USD, months, years"
  },
  "monthly_payment": 1945.79,
  "scenarios": [
    {
      "scenario": "base (scheduled)",
      "months": 360,
      "years": 30.0,
      "months_saved": 0,
      "total_interest": 400485.94,
      "interest_saved": 0.0,
      "note": "no extra"
    },
    {
      "scenario": "extra $200 a month",
      "months": 276,
      "years": 23.0,
      "months_saved": 84,
      "total_interest": 290558.43,
      "interest_saved": 109927.52,
      "note": "applied to principal each month"
    },
    {
      "scenario": "one $10,000 lump sum at the first payment",
      "months": 325,
      "years": 27.08,
      "months_saved": 35,
      "total_interest": 342140.24,
      "interest_saved": 58345.7,
      "note": "applied to principal before month 1"
    },
    {
      "scenario": "biweekly half payments",
      "months": 287,
      "years": 23.92,
      "months_saved": 73,
      "total_interest": 304932.95,
      "interest_saved": 95553.0,
      "note": "622 half payments; ~23.92 years"
    }
  ],
  "payoff_example": {
    "principal_after_60_payments": 281627.13,
    "per_diem_interest": 52.08,
    "days_of_interest": 20,
    "interest_accrued_20_days": 1041.63,
    "payoff_before_fees": 282668.76,
    "assumption": "simple daily interest on the unpaid principal, 365-day year; fees and escrow not included"
  },
  "boundaries": {
    "zero_extra_equals_base": true,
    "extra_above_balance_months": 1
  },
  "counterexample": {
    "case": "Mortgage with a prepayment penalty, an interest-bearing recast need, or a servicer that holds extra money unapplied",
    "note": "Extra payments save the modeled interest only if applied to principal; high-rate debt or an unfunded emergency fund can beat prepaying."
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/ecfr-reg-dd-apy-appendix-a.txt`
```
URL: https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?part=1030&appendix=Appendix%20A%20to%20Part%201030
Retrieved (UTC): 2026-12-16T08:10:59.975503Z


Appendix A to Part 1030—Annual Percentage Yield Calculation
The annual percentage yield measures the total amount of interest paid on an account based on the interest rate and the frequency of compounding. The annual percentage yield reflects only interest and does not include the value of any bonus (or other consideration worth $10 or less) that may be provided to the consumer to open, maintain, increase or renew an account. Interest or other earnings are not to be included in the annual percentage yield if such amounts are determined by circumstances that may or may not occur in the future. The annual percentage yield is expressed as an annualized rate, based on a 365-day year. Institutions may calculate the annual percentage yield based on a 365-day or a 366-day year in a leap year. Part I of this appendix discusses the annual percentage yield calculations for account disclosures and advertisements, while part II discusses annual percentage yield earned calculations for periodic statements.
Part I. Annual Percentage Yield for Account Disclosures and Advertising Purposes 
In general, the annual percentage yield for account disclosures under 
§§ 1030.4
 and 
1030.5
 and for advertising under 
§ 1030.8
 is an annualized rate that reflects the relationship between the amount of interest that would be earned by the consumer for the term of the account and the amount of principal used to calculate that interest. Special rules apply to accounts with tiered and stepped interest rates, and to certain time accounts with a stated maturity greater than one year.
A. General Rules 
Except as provided in part I.E. of this appendix, the annual percentage yield shall be calculated by the formula shown below. Institutions shall calculate the annual percentage yield based on the actual number of days in the term of the account. For accounts without a stated maturity date (such as a typical savings or transaction account), the calculation shall be based on an assumed term of 365 days. In determining the total interest figure to be used in the formula, institutions shall assume that all principal and interest remain on deposit for the entire term and that no other transactions (deposits or withdrawals) occur during the term. This assumption shall not be used if an institution requires, as a condition of the account, that consumers withdraw interest during the term. In such a case, the interest (and annual percentage yield calculation) shall reflect that requirement. For time accounts that are offered in multiples of months, institutions may base the number of days on either the actual number of days during the applicable period, or the number of days that would occur for any actual sequence of that many calendar months. If institutions choose to use the latter rule, they must use the same number of days to calculate the dollar amount of interest earned on the account that is used in the annual percentage yield formula (where “Interest” is divided by “Principal”).
The annual percentage yield is calculated by use of the following general formula (“APY” is used for convenience in the formulas):
APY=100 [(1+Interest/Principal)
(365/Days in term)
−1] 
“Principal”
   is the amount of funds assumed to have been deposited at the beginning of the account.
“Interest”
   is the total dollar amount of interest earned on the Principal for the term of the account.
“Days in term”
   is the actual number of days in the term of the account. When the “days in term” is 365 (that is, where the stated maturity is 365 days or where the account does not have a stated maturity), the annual percentage yield can be calculated by use of the following simple formula:
APY=100 (Interest/Principal) 
Examples:
(
1
)
 If an institution pays $61.68 in interest for a 365-day year on $1,000 deposited into a NOW account, using the general formula above, the annual percentage yield is 6.17%:
APY=100[(1+61.68/1,000)
(365/365)
−1] 
APY=6.17% 
Or, using the simple formula above (since, as an account without a stated term, the term is deemed to be 365 days):
APY=100(61.68/1,000) 
APY=6.17% 
(
2
)
 If an institution pays $30.37 in interest on a $1,000 six-month certificate of deposit (where the six-month period used by the institution contains 182 days), using the general formula above, the annual percenta
```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/fsa-direct-loan-rates-2026-27.txt`
```
URL: https://fsapartners.ed.gov/knowledge-center/library/electronic-announcements/2026-06-04/interest-rates-federal-direct-loans-first-disbursed-between-july-1-2026-and-june-30-2027
Retrieved (UTC): 2026-12-16T08:13:25.563840Z


Interest Rates for Federal Direct Loans First Disbursed Between July 1, 2026 and June 30, 2027 | Knowledge Center
What's New
Library
Topics
Search
Search
Knowledge Center Home
Library
Electronic Announcements
          Interest Rates for Federal Direct Loans First Disbursed Between July 1, 2026 and June 30, 2027
              (GENERAL-26-33)
                        Interest Rates for Federal Direct Loans First Disbursed Between July 1, 2026 and June 30, 2027
Print
Posted Date
June 04, 2026
Author
Federal Student Aid
Electronic Announcement ID
GENERAL-26-33
Subject
Interest Rates for Federal Direct Loans First Disbursed Between July 1, 2026 and June 30, 2027
Federal Direct Subsidized Loans, Direct Unsubsidized Loans, and Direct PLUS Loans first disbursed on or after July 1, 2013, have fixed interest rates that are determined in accordance with formulas specified in sections 455(b)(8)(A) through (C) of the Higher Education Act of 1965, as amended (HEA).
The interest rate is determined annually for all loans first disbursed during any 12-month period beginning on July 1 and ending on June 30, and is equal to the high yield of the 10-year Treasury Notes auctioned at the final auction held before June 1 of that 12-month period, plus a statutory add-on percentage that varies depending on the loan type and, for Direct Unsubsidized Loans, whether the loan was made to an undergraduate or graduate student. Loans first disbursed during different 12-month periods can have different interest rates, but the interest rate determined for any loan is fixed for the life of that loan.
For each loan type, the calculated interest rate may not exceed a maximum rate specified in the HEA. The maximum interest rates are 8.25% for Direct Subsidized Loans and Direct Unsubsidized Loans made to undergraduate students, 9.50% for Direct Unsubsidized Loans made to graduate and professional students, and 10.50% for Direct PLUS Loans made to parents of dependent undergraduate students or to graduate or professional students.
                  Direct Loan Interest Rates for 2026–2027
On May 12, 2026, the U.S. Department of Treasury held a 10-year Treasury Note auction that resulted in a high yield of 4.468%. The chart below shows the interest rates for Direct Subsidized Loans, Direct Unsubsidized Loans, and Direct PLUS Loans first disbursed on or after July 1, 2026, and before July 1, 2027.
Interest Rates for Direct Subsidized Loans, Direct Unsubsidized Loans, and Direct PLUS Loans First Disbursed on or After July 1, 2026, and Before July 1, 2027
Loan Type
10-Year Treasury Note High Yield
Add-On
Fixed Interest Rate
Direct Subsidized Loans and Direct Unsubsidized Loans for Undergraduate Students
4.468%
2.05%
6.52%
Direct Unsubsidized Loans for Graduate and Professional Students
4.468%
3.60%
8.07%
Direct PLUS Loans for Parents of Dependent Undergraduate Students and for Graduate or Professional Students
4.468%
4.60%
9.07%
Thank you for your continued support of the federal student aid programs.
Tags
Electronic Announcements
Direct Loan
General

```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/bls-eci-news-release.txt`
```
URL: https://www.bls.gov/news.release/eci.nr0.htm
Retrieved (UTC): 2026-12-16T08:11:01.246612Z


 Employment Cost Index Summary
 - 2026 Q03 Results 
Skip to Content
An official website of the United States government 
Here is how you know 
  United States Department of Labor
The .gov means it's official.
 Federal government websites often end in .gov or .mil. Before sharing sensitive information,
			make sure you're on a federal government site.
The site is secure.
 The
https://
 ensures that you are connecting to the official website and that any
			information you provide is encrypted and transmitted securely.
U.S. Bureau of Labor Statistics
Release Calendar
 | 
Subscribe
Search button
Search:
Menu
Search button
Search:
Release Calendar
 | 
Subscribe
Home 
About BLS
History
Our Leadership
Budget and Performance
Questions and Answers
A-Z Index
Glossary
BLS Speakers Available
Errata
Contact BLS
Overview of BLS Statistics
Guide to Programs & Services
Demographics
Industries
Business Costs
Occupations
Geography
Resources For
Business Leaders
Consumers
Developers
Economists
Investors
Jobseekers
Media
Public Policymakers
Researcher
Students & Teachers
Survey Respondents
Subjects 
Inflation & Prices
Consumer Price Index
Producer Price Indexes
Import/Export Price Indexes
Contract Escalation
Price Index Research
Pay & Benefits
Employment Cost Index
Employer Costs for Employee Compensation
Wage Data by Occupation
Earnings by Demographics
Earnings by Industry
County Wages
Benefits
Modeled Wage Estimates
Compensation Research
Strikes & Lockouts 
Wage Records from Unemployment Insurance
Occupational Requirements
Unemployment
National Unemployment Rate 
State & Local Unemployment Rates 
Unemployment Research
Employment
National Employment 
State & Local Employment 
County Employment 
Worker Characteristics 
American Indian Report
Employment Projections 
Job Openings & Labor Turnover Survey 
Business Response Survey
Employment by Occupation 
Work Experience Over Time 
Business Employment Dynamics 
Foreign Direct Investment 
Employment Research
Workplace Injuries
Productivity
Labor and Total Factor Productivity
Productivity Research
Spending & Time Use
Consumer Expenditures 
How Americans Spend Time
International
International Technical Cooperation
Import/Export Price Indexes
Geographic Information
Northeast (Boston-New York)
Mid-Atlantic (Philadelphia)
Southeast (Atlanta)
Midwest (Chicago)
Southwest (Dallas)
Mountain-Plains (Kansas City)
West (San Francisco)
Data Tools 
Data Retrieval Tools
BLS Popular Series
Series Report
Top Picks, One Screen, Multi-Screen, and Maps
Data Finder
Public Data API
Charts and Applications
Charts for Economic News Releases
CPI Inflation Calculator
Injury and Illness Calculator
Pay Measure Comparison
Demographic Data Sources
COVID-19 Economic Trends
Industry Productivity Viewer
Employment and Wages Data Viewer
Industry Finder from the Quarterly Census of Employment and Wages
Customized Tables
U.S. Economy at a Glance
Regions, States & Areas at a Glance
Industry at a Glance
Text Files
News Release Tables
More Sources of Data
Restricted Data Access
Discontinued Databases 
Questions & Answers
Special Notices 
Publications 
Latest Publications
The Economics Daily
Monthly Labor Review
Beyond the Numbers
Spotlight on Statistics
Reports
Videos
Career Outlook
Occupational Outlook Handbook
Geographic Profile
Handbook of Methods
Research Papers
Copyright Information
Contact & Help 
Weekly Update
Economic Releases 
Latest Releases
Major Economic Indicators
Schedules for news Releases
By Month
By News Release
Current Year
Prior Years
Archived News Releases
Employment & Unemployment
Monthly
Quarterly, annual, and other
 Inflation & Prices
Pay & Benefits & Workplace Injuries
Productivity & Technology
Employment Projections
Regional News Releases
Classroom 
K-12 Student & Teacher Resources
Games & Quizzes
Student's Desk
Teacher's Desk
Questions & Answers
Beta 
Redesigned News Releases
Economic News Release
            SHARE ON:
-->
PRINT:
ECT 
Employment Cost Trends
×
ECT Homepage
ECT FAQ
Contact ECT
Close
Employment Cost Index Summary
Transmission of material in this release is embargoed until                                   USDL-26-1620
8:30 a.m. (ET) Friday, October 30, 2026
Technical information: (202) 691-6199  �  ncsinfo@bls.gov  �  www.bls.gov/eci
Media contact:         (202) 691-5902  �  pressoffice@bls.gov
                                   EMPLOYMENT COST INDEX � SEPTEMBER 2026
Compensation costs for civ
```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/bls-cpi-news-release.txt`
```
URL: https://www.bls.gov/news.release/cpi.nr0.htm
Retrieved (UTC): 2026-12-16T08:17:06.207581Z


 Consumer Price Index Summary 
 - 2026 M11 Results 
Skip to Content
An official website of the United States government 
Here is how you know 
  United States Department of Labor
The .gov means it's official.
 Federal government websites often end in .gov or .mil. Before sharing sensitive information,
			make sure you're on a federal government site.
The site is secure.
 The
https://
 ensures that you are connecting to the official website and that any
			information you provide is encrypted and transmitted securely.
U.S. Bureau of Labor Statistics
Release Calendar
 | 
Subscribe
Search button
Search:
Menu
Search button
Search:
Release Calendar
 | 
Subscribe
Home 
About BLS
History
Our Leadership
Budget and Performance
Questions and Answers
A-Z Index
Glossary
BLS Speakers Available
Errata
Contact BLS
Overview of BLS Statistics
Guide to Programs & Services
Demographics
Industries
Business Costs
Occupations
Geography
Resources For
Business Leaders
Consumers
Developers
Economists
Investors
Jobseekers
Media
Public Policymakers
Researcher
Students & Teachers
Survey Respondents
Subjects 
Inflation & Prices
Consumer Price Index
Producer Price Indexes
Import/Export Price Indexes
Contract Escalation
Price Index Research
Pay & Benefits
Employment Cost Index
Employer Costs for Employee Compensation
Wage Data by Occupation
Earnings by Demographics
Earnings by Industry
County Wages
Benefits
Modeled Wage Estimates
Compensation Research
Strikes & Lockouts 
Wage Records from Unemployment Insurance
Occupational Requirements
Unemployment
National Unemployment Rate 
State & Local Unemployment Rates 
Unemployment Research
Employment
National Employment 
State & Local Employment 
County Employment 
Worker Characteristics 
American Indian Report
Employment Projections 
Job Openings & Labor Turnover Survey 
Business Response Survey
Employment by Occupation 
Work Experience Over Time 
Business Employment Dynamics 
Foreign Direct Investment 
Employment Research
Workplace Injuries
Productivity
Labor and Total Factor Productivity
Productivity Research
Spending & Time Use
Consumer Expenditures 
How Americans Spend Time
International
International Technical Cooperation
Import/Export Price Indexes
Geographic Information
Northeast (Boston-New York)
Mid-Atlantic (Philadelphia)
Southeast (Atlanta)
Midwest (Chicago)
Southwest (Dallas)
Mountain-Plains (Kansas City)
West (San Francisco)
Data Tools 
Data Retrieval Tools
BLS Popular Series
Series Report
Top Picks, One Screen, Multi-Screen, and Maps
Data Finder
Public Data API
Charts and Applications
Charts for Economic News Releases
CPI Inflation Calculator
Injury and Illness Calculator
Pay Measure Comparison
Demographic Data Sources
COVID-19 Economic Trends
Industry Productivity Viewer
Employment and Wages Data Viewer
Industry Finder from the Quarterly Census of Employment and Wages
Customized Tables
U.S. Economy at a Glance
Regions, States & Areas at a Glance
Industry at a Glance
Text Files
News Release Tables
More Sources of Data
Restricted Data Access
Discontinued Databases 
Questions & Answers
Special Notices 
Publications 
Latest Publications
The Economics Daily
Monthly Labor Review
Beyond the Numbers
Spotlight on Statistics
Reports
Videos
Career Outlook
Occupational Outlook Handbook
Geographic Profile
Handbook of Methods
Research Papers
Copyright Information
Contact & Help 
Weekly Update
Economic Releases 
Latest Releases
Major Economic Indicators
Schedules for news Releases
By Month
By News Release
Current Year
Prior Years
Archived News Releases
Employment & Unemployment
Monthly
Quarterly, annual, and other
 Inflation & Prices
Pay & Benefits & Workplace Injuries
Productivity & Technology
Employment Projections
Regional News Releases
Classroom 
K-12 Student & Teacher Resources
Games & Quizzes
Student's Desk
Teacher's Desk
Questions & Answers
Beta 
Redesigned News Releases
Economic News Release
            SHARE ON:
-->
PRINT:
CPI 
Consumer Price Index
×
CPI Homepage
CPI Overview
CPI FAQs
Contact CPI
Close
Consumer Price Index Summary 
Transmission of material in this release is embargoed until                                        
8:30 a.m. (ET) Thursday, December 10, 2026          USDL-26-1764
Technical information: (202) 691-7000  *  cpi_info@bls.gov  *  www.bls.gov/cpi
Media contact:         (202) 691-5902  *  PressOffice@bls.gov 
CONSUMER PRICE INDEX - NOVEMBER 2026
The Consumer Price Index for Al
```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/ecfr-reg-z-1026-36.txt`
```
URL: https://www.ecfr.gov/api/renderer/v1/content/enhanced/current/title-12?part=1026&section=1026.36
Retrieved (UTC): 2026-12-16T08:11:00.948024Z


§ 1026.36 Prohibited acts or practices and certain requirements for credit secured by a dwelling.
(
a
)
Definitions
 —
(
1
)
Loan originator.
(
i
)
 For purposes of this section, the term “loan originator” means a person who, in expectation of direct or indirect compensation or other monetary gain or for direct or indirect compensation or other monetary gain, performs any of the following activities: takes an application, offers, arranges, assists a consumer in obtaining or applying to obtain, negotiates, or otherwise obtains or makes an extension of consumer credit for another person; or through advertising or other means of communication represents to the public that such person can or will perform any of these activities. The term “loan originator” includes an employee, agent, or contractor of the creditor or loan originator organization if the employee, agent, or contractor meets this definition. The term “loan originator” includes a creditor that engages in loan origination activities if the creditor does not finance the transaction at consummation out of the creditor's own resources, including by drawing on a 
bona fide
 warehouse line of credit or out of deposits held by the creditor. All creditors that engage in any of the foregoing loan origination activities are loan originators for purposes of 
paragraphs (f)
 and 
(g)
 of this section. The term does not include:
(
A
)
 A person who does not take a consumer credit application or offer or negotiate credit terms available from a creditor, but who performs purely administrative or clerical tasks on behalf of a person who does engage in such activities.
(
B
)
 An employee of a manufactured home retailer who does not take a consumer credit application, offer or negotiate credit terms available from a creditor, or advise a consumer on credit terms (including rates, fees, and other costs) available from a creditor.
(
C
)
 A person that performs only real estate brokerage activities and is licensed or registered in accordance with applicable State law, unless such person is compensated by a creditor or loan originator or by any agent of such creditor or loan originator for a particular consumer credit transaction subject to this section.
(
D
)
 A seller financer that meets the criteria in 
paragraph (a)(4)
 or 
(a)(5)
 of this section, as applicable.
(
E
)
 A servicer or servicer's employees, agents, and contractors who offer or negotiate terms for purposes of renegotiating, modifying, replacing, or subordinating principal of existing mortgages where consumers are behind in their payments, in default, or have a reasonable likelihood of defaulting or falling behind. This exception does not apply, however, to a servicer or servicer's employees, agents, and contractors who offer or negotiate a transaction that constitutes a refinancing under 
§ 1026.20(a)
 or obligates a different consumer on the existing debt.
(
ii
)
 An “individual loan originator” is a natural person who meets the definition of “loan originator” in 
paragraph (a)(1)(i)
 of this section.
(
iii
)
 A “loan originator organization” is any loan originator, as defined in 
paragraph (a)(1)(i)
 of this section, that is not an individual loan originator.
(
2
)
Mortgage broker.
  For purposes of this section, a mortgage broker with respect to a particular transaction is any loan originator that is not an employee of the creditor.
(
3
)
Compensation.
  The term “compensation” includes salaries, commissions, and any financial or similar incentive.
(
4
)
Seller financers; three properties.
  A person (as defined in 
§ 1026.2(a)(22)
) that meets all of the following criteria is not a loan originator under 
paragraph (a)(1)
 of this section:
(
i
)
 The person provides seller financing for the sale of three or fewer properties in any 12-month period to purchasers of such properties, each of which is owned by the person and serves as security for the financing.
(
ii
)
 The person has not constructed, or acted as a contractor for the construction of, a residence on the property in the ordinary course of business of the person.
(
iii
)
 The person provides seller financing that meets the following requirements:
(
A
)
 The financing is fully amortizing.
(
B
)
 The financing is one that the person determines in good faith the consumer has a reasonable ability to repay.
(

```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/cfpb-payoff-statement.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/what-is-a-payoff-statement-en-1943/
Retrieved (UTC): 2026-12-16T08:11:00.578284Z


How does paying down a mortgage work? | Consumer Financial Protection Bureau
            Skip to main content
  An official website of the
United States government
(855) 411-2372
Submit a Complaint
            Search
Search
Close
        Search
                Open the main menu
                Close the main menu
        Submit a Complaint
        Consumer Education
        Back
        Resources for Yourself
        Resources for Helping Others
        Consumer Advisories
                 Money Topics
        Auto Loans
        Bank Accounts & Services
        Credit Cards
        Credit Reports & Scores
        Debt Collection
        Fraud & Scams
                 Money Topics
        Money Transfers
        Mortgages
        Payday Loans
        Prepaid Cards
        Private Student Loans
        Reverse Mortgages
                        Additional Resources
Submit a Complaint
Plain Writing
Browse Ask CFPB
        Rules & Policy
        Back
                Rules & Policy Overview
        Final Rules
        Interactive Regulations
        Rules Under Development
        Notices and Opportunities to Comment
        Regulatory Agenda
        Competition and Innovation
        Advisory Committees
        Enforcement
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
                    Mortgages
last reviewed: NOV 20, 2026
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
Lenders use 
```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/cfpb-student-loans.txt`
```
URL: https://www.consumerfinance.gov/consumer-tools/student-loans/
Retrieved (UTC): 2026-12-16T08:13:19.119311Z


Student loans | Consumer Financial Protection Bureau
            Skip to main content
  An official website of the
United States government
(855) 411-2372
Submit a Complaint
            Search
Search
Close
        Search
                Open the main menu
                Close the main menu
        Submit a Complaint
        Consumer Education
        Back
        Resources for Yourself
        Resources for Helping Others
        Consumer Advisories
                 Money Topics
        Auto Loans
        Bank Accounts & Services
        Credit Cards
        Credit Reports & Scores
        Debt Collection
        Fraud & Scams
                 Money Topics
        Money Transfers
        Mortgages
        Payday Loans
        Prepaid Cards
        Private Student Loans
        Reverse Mortgages
                        Additional Resources
Submit a Complaint
Plain Writing
Browse Ask CFPB
        Rules & Policy
        Back
                Rules & Policy Overview
        Final Rules
        Interactive Regulations
        Rules Under Development
        Notices and Opportunities to Comment
        Regulatory Agenda
        Competition and Innovation
        Advisory Committees
        Enforcement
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
Private student loans
Whether you are preparing for college, attending school, or already repaying your student loans, we have tools and resources to help you make the best decisions for you.
Private vs. federal student loans
Congress gave the CFPB statutory authority over private student loans, so our online resources are focused accordingly. Federal student loan programs, including federal loans, are within the sole legal purview of the 
Department of Education
.
Select the option that best fits your situation:
Getting a student loan
An existing student loan
Getting a student loan
Get started
It is generally recommended that undergraduate students exhaust their federal student loan options before considering a private student loan. If you know you are interested in a federal student loan, please visit the Department of Education’s website by 
clicking here
.
If you are not sure what type of loan you want you may have options around how you pay for your education. Understanding your choices can help you make the right decision for your situation. 
Read more
Compare your college costs and financial aid offers
Be sure you know whether you are being offered grants, scholarships, work study, or loans. If you are weighing multiple financial aid offers, our Paying for College tool can help you compare your offers. 
Use our comparison tool
Find out how to apply for student loans
Explore basics
Key terms
Co-signer
Cost of attendance
FAFSA®
Federal student loans
Grant
GI Bill®
Private student loans
Student loan servicer
Subsidized loan
Total loan balance
Unsubsidized loan
Work study
Explore key terms
Understand your situation
Common issues
You are applying for student loans, but do not know how much to borrow
Your grants and scholarships do not cover the cost of attendance
You are a parent and want to borrow student loans for your child’s education
Explore common issues
Know your rights
Serviceme
```
