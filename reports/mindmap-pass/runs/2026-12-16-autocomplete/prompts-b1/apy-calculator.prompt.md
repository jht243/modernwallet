# Approved Page Assignment: `/apy-calculator/` (`apy-calculator`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** APY Calculator: Convert Rate to APY and See Earnings
- **Page Type / Format / Medium:** calculator hub | calculator - inputs change the APY and earnings | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the APY on my rate, and what will my savings earn? [PAA 6/6 on-topic: 'What is 5% APY on $1000?', 'How to calculate APY amount?', 'How is APY calculated monthly?'; ac 142/252 apy-calculator completions]
- **Working Answer (Col 11):** Figure: APY = (1 + r/n)^n - 1; a 4.00% rate compounded daily is 4.08% APY ($408.08 a year on $10,000), monthly 4.07%, annual 4.00%, so the same stated rate pays different dollars depending on compounding.
- **Answer Placement (Col 12):** section 1: "Your APY and What It Earns"

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1 direct intent plus Lens 2. 'apy calculator' 27,100/mo KD 33, 'apy to apr calculator' 880 (SEMRUSH, 2026-12-16); 142 intake rows grouped here on compounding frequency, rate-to-APY conversion, earnings over time with deposits, CD and HYSA APY. lookup: /investing/high-yield-savings-calculator gives earnings at an APY the reader already knows, /compare/apr-vs-apy explains the concept, /cd-calculator covers CD growth; none converts a stated rate and compounding frequency into APY or back.
- **Keyword Evidence:** "Primary 'apy calculator' 27,100/mo KD 33; supporting 'apy to apr calculator' 880 KD 24 (SEMRUSH, US database, 2026-12-16, research/keyword-volumes.json). Intake groups: compounding frequency (31 rows), rate to APY and reverse (19), earnings with deposits (19), HYSA/savings (13), CD (7), APY vs APR confusion (9), FAQ (34). Measured SEMRUSH volume; autocomplete corroborated."
- **Why New Page / Angle:** Closest existing pages: /investing/high-yield-savings-calculator (earnings at a known APY with deposits), /compare/apr-vs-apy (APR vs APY concept), /cd-calculator/ (CD growth), /apr-calculator/. None converts a stated nominal rate and compounding frequency into APY, none converts APY back to a rate, and none states the Reg DD formula. coverage_lookup top matches were an alternatives page, the concept comparison and a bank review; 'Commits naming the topic: none'. Independent duplicate decision in readiness.md section 4.
- **Intent-Based Our Takeaway:** "A stated rate is not comparable across accounts until it is an APY, and on a fixed rate the compounding schedule moves a $10,000 balance by only a few dollars a year, so the APY gap between accounts matters more than the compounding choice. Walk away from the number if the rate is promotional, tiered or variable. Basis: our internal calculation from the Reg DD formula. Changes if the bank pays interest in a way the 365-day Reg DD formula does not model."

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
  - "Wrike makes you buy seats in blocks of five, and if your organization has more than 15 users, you're pushed into a much more expensive plan. If you have a smaller team with basic task tracking, a simple per-seat tool like ClickUp or Trello makes much more financial sense."
  - "If you're looking to escape an expensive all-encompassing tool like Semrush, ensure you've done the proper financial calculations. Other tools may not cover the entire Semrush suite, so you may end up paying more after purchasing 3 or 4 new tool subscriptions."
  - "Getting off WordPress is one of the first sprints we complete with new clients. However, this requires a strict supervised process to ensure we don't lose hard-won search rankings."
  - "Most business owners only compare Stripe's base swipe rate and overlook international card fees and chargeback costs. If a big share of your customers are overseas, run the numbers on those extra fees before switching processors."
  - "Paying off your highest-interest debt first saves the most money, but may not have the biggest motivational impact. Knocking out a couple of smaller balances early gives people the momentum they need to actually stick with the plan."
- **Publish Registration (prefer dedicated voice call):** Run `python3 .claude/tools/mindmap-tracks.py generate-reviewer-note --route "/apy-calculator/" --title "APY Calculator: Convert Rate to APY and See Earnings" --register` (or include `"reviewerNote": {"label": "Publisher's Take", "note": "<2-3 short calm executive sentences>"}` and run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/apy-calculator/" --note "<fresh 2-3 sentence quote>"`).

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/cd-calculator",
    "title": "Cd Calculator",
    "placementInstruction": "Link and call out `/cd-calculator` (Cd Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/investing",
    "title": "Investing",
    "placementInstruction": "Link and call out `/investing` (Investing) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/investing/high-yield-savings-calculator",
    "title": "High Yield Savings Calculator",
    "placementInstruction": "Link and call out `/investing/high-yield-savings-calculator` (High Yield Savings Calculator) prominently near your top-half scenario table so readers can test their own numbers."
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
1. **Your APY and What It Earns** — Section 1: calculator plus the dollar answers to the PAA questions (5% on $1,000, 4% on $5,000).
2. **Same Rate, Three Compounding Schedules** — Top-half 3-scenario table: 4.00% daily, monthly, annual on $10,000 with walk-away counterexample.
3. **How APY Is Calculated** — Reg DD formula, 365-day basis, worked example.
4. **Convert APY Back to an Interest Rate** — Reverse mode and when a bank's 'interest rate' and 'APY' differ.
5. **APY vs APR on Savings and Loans** — Disambiguate the 9 intake rows that mix APY with loan APR; link the existing comparison.
6. **APY Calculator FAQ** — Remaining PAA and autocomplete questions verbatim: is it accurate, how monthly APY works, what is a good APY.

## Approved Internal Outbound Links
- {"source": "/apy-calculator/", "target": "/investing/high-yield-savings-calculator/", "section": "Earnings with deposits", "anchor": "high yield savings calculator", "purpose": "Reader who knows the APY and wants growth with deposits", "inspection": {"path": "src/data/spokes-investing.ts", "sha256": "d32afcaa2216a2a053c7b9ea0ba29e3efb2b66d87e92d865f26073c543f760fd"}}
- {"source": "/apy-calculator/", "target": "/compare/apr-vs-apy/", "section": "APY vs APR section", "anchor": "APR vs APY", "purpose": "Reader confused by APR on a savings account", "inspection": {"path": "src/data/comparisons.ts", "sha256": "f5c4391bf2c212725b9cee544606b3447b1cd447bc55b1540757ffb2ba27b29f"}}
- {"source": "/apy-calculator/", "target": "/roundup/best-high-yield-savings-accounts/", "section": "FAQ: which bank pays what", "anchor": "best high-yield savings accounts", "purpose": "Reader asking which bank offers the APY", "inspection": {"path": "src/data/roundups.ts", "sha256": "359c4ccf436b8ae3e3cbca88c218cd117f9b6d74712940b661bb8d8fe5e2fc50"}}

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
  "route": "/apy-calculator/",
  "readerQuestion": "What is the APY on my rate, and what will my savings earn? [PAA 6/6 on-topic: 'What is 5% APY on $1000?', 'How to calculate APY amount?', 'How is APY calculated monthly?'; ac 142/252 apy-calculator completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/approval-manifest.json",
      "sha256": "41e106fc27d391d45a0f44f60a29dd8f801bc0679c5e025d2ab0d66a51c673d3"
    },
    "review": {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/chart-review.json",
      "sha256": "e7bd2ee431d96b8ecb44605bdfacc38fc3a3ce80ec82d39871a09d23f29c952b"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Opening section above the explanation",
    "reason": "The APY and dollars earned change with rate, compounding and deposits, and the reverse conversion is a distinct reader job a table cannot cover.",
    "readerInputs": [
      "Nominal interest rate or APY",
      "Compounding frequency",
      "Starting balance",
      "Monthly deposit",
      "Years"
    ],
    "interaction": {
      "decision": "build",
      "reason": "Rate-to-APY and APY-to-rate are formula conversions on reader-entered numbers; a finite table covers only a few rates."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "The result and schedule update instantly on input change; a static layout with a reduced-motion-safe table answers faster than decorative motion."
    }
  },
  "basis": "calculated",
  "decisionGap": "A stated savings rate does not tell the reader what the bank actually pays, and no page on the site converts a stated rate and compounding frequency into APY or APY back into a rate.",
  "finding": "A 4.00% stated rate on $10,000 yields 4.0808% APY ($408.08 in the first year) compounded daily, 4.0742% ($407.42) monthly and 4.00% ($400.00) annually, so the compounding choice moves the first-year dollars by at most $8.08 while the APY gap between two accounts is usually larger. At a 4.08% APY, $10,000 plus $200 a month grows to $25,475.08 in 5 years, with $3,475.08 of interest.",
  "conditions": "Regulation DD assumes a 365-day year and that principal and interest stay on deposit for the term. The stated-rate form (1 + r/n)^n - 1 equals the Regulation DD interest-based formula for a fixed rate compounded n times in a 365-day year. Monthly deposits are added at month end and earn from the next month.",
  "whatWouldChange": "A promotional, tiered or variable rate, or interest paid on a schedule the 365-day formula does not model, makes today's APY overstate future earnings.",
  "caseSelection": {
    "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/evidence/apy-calculator/cases.json",
    "sha256": "b42521656accac981542dcc80a1ad7c37a7908cd14249a3397ad314070c59e30"
  },
  "caseDecisions": "Retrieved cases.json was reviewed. The matches are anonymized owned-app records and unrelated finance-operations client work; none supports a claim about savings APY outcomes, so no client or operator record is used and the page attributes its figures to our internal calculation from the Regulation DD formula.",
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
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/readiness.md",
      "sha256": "f9033111583468eb063248e4ac39012a1c1fd4f8f413760631a62fc29be3dba0"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "src/components/ApyCalculator.tsx",
      "sha256": "9456662dd8b572ce6ed334da441185d2fec9e72662e56bf4fbe7c8486ae9e68a"
    },
    {
      "path": "src/lib/apy.ts",
      "sha256": "f384d20e48133f58db58ff8a7d142ba4b56349137bf5d6f9c2a18a64ea849d30"
    }
  ],
  "method": "Rate to APY: APY = (1 + r/n)^n - 1, with n = 365 for daily compounding. Reverse: r = n[(1 + APY)^(1/n) - 1]. Earnings: the APY is converted to an effective monthly rate (1 + APY)^(1/12) - 1 and applied month by month with deposits at month end. The Regulation DD definition is APY = 100[(1 + Interest/Principal)^(365/Days) - 1].",
  "units": "percent per year, USD",
  "limitations": "Fixed rate only; no tiers, promotions, fees, taxes or withdrawals. Daily compounding on a 365-day basis only; accounts that quote a 360-day basis differ slightly.",
  "counterexample": "When the rate is promotional, tiered or variable, the APY computed from today's rate overstates what the account pays after the rate drops; the page tells that reader to stop trusting the figure.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/runs/2026-12-16-autocomplete/evidence/apy-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/evidence/apy-calculator/model.py",
      "sha256": "724ba77a677b0487881a49313a5bcac8459ae4fad5fcb8eb83a3c84f3c11adf0"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/research/sources/ecfr-reg-dd-apy-appendix-a.txt",
        "sha256": "779a4fb7428ed95c45c7bb9b94855358cbed6476af504938a2a100b338effd9f"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/runs/2026-12-16-autocomplete/evidence/apy-calculator/output.json",
      "sha256": "a5560d4191214e7b12c032cba3b349883b5e1ac9f08620a053173e24c50fdc9e"
    }
  },
  "sourceUrls": [
    {
      "url": "https://www.ecfr.gov/current/title-12/chapter-X/part-1030/appendix-Appendix%20A%20to%20Part%201030",
      "checkedAt": "2026-12-16"
    }
  ],
  "takeaway": "A stated rate is not comparable across accounts until it is an APY, and on a fixed rate the compounding schedule moves a $10,000 balance by only a few dollars a year, so compare the APY between accounts first. Walk away from the number if the rate is promotional, tiered or variable. Basis: our internal calculation from the Regulation DD formula. It changes if the bank pays interest in a way the 365-day formula does not model.",
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Fixed rate only; no tiers, promotions, fees, taxes or withdrawals. Daily compounding on a 365-day basis only; accounts that quote a 360-day basis differ slightly.",
    "publicMethod": "In our internal calculation, we ran the formula in a saved script and cross-checked it against the calculator's engine; the inputs and assumptions are shown beside the table on the page.",
    "placement": "First finding in the top half of the page, repeated in Our Takeaway."
  },
  "growth": {
    "originRoutine": "mindmap-pass autocomplete 2026-12-16",
    "queryFamily": "What is the APY on my rate, and what will my savings earn?",
    "hypothesis": "A calculator with the sourced worked example answers the head-term query better than rules-only pages.",
    "primaryMetric": "incremental Google clicks",
    "baseline": "not-yet-published",
    "comparator": "age-matched new calculator cohort",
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
    "balance": 10000,
    "stated_rate_pct": 4.0,
    "units": "percent and USD",
    "year_basis_days": 365,
    "source": "eCFR 12 CFR part 1030 Appendix A, retrieved 2026-12-16"
  },
  "scenarios": [
    {
      "compounding": "daily",
      "n": 365,
      "apy_pct": 4.0808,
      "first_year_dollars_on_10000": 408.08
    },
    {
      "compounding": "monthly",
      "n": 12,
      "apy_pct": 4.0742,
      "first_year_dollars_on_10000": 407.42
    },
    {
      "compounding": "annual",
      "n": 1,
      "apy_pct": 4.0,
      "first_year_dollars_on_10000": 400.0
    },
    {
      "compounding": "quarterly",
      "n": 4,
      "apy_pct": 4.0604,
      "first_year_dollars_on_10000": 406.04
    },
    {
      "compounding": "semiannual",
      "n": 2,
      "apy_pct": 4.04,
      "first_year_dollars_on_10000": 404.0
    }
  ],
  "paa": {
    "5pct_apy_on_1000_first_year": 50.0,
    "4pct_apy_on_5000_first_year": 200.0,
    "5pct_rate_daily_on_1000_first_year": 51.27,
    "4pct_rate_daily_on_5000_first_year": 204.04
  },
  "reverse": {
    "apy_4.08_daily_nominal_rate_pct": 3.9992,
    "apy_4.00_monthly_nominal_rate_pct": 3.9285
  },
  "boundaries": {
    "zero_rate": {
      "apy_pct": 0.0,
      "earnings_on_10000": 0.0
    },
    "very_high_rate_50pct_daily": {
      "apy_pct": 64.8157
    },
    "zero_deposits_schedule_matches_apy": {
      "first_year": 408.0
    }
  },
  "reg_dd_check": {
    "interest_365_days_daily": 408.08,
    "apy_from_interest_form_pct": 4.0808
  },
  "deposits_case": {
    "start": 10000,
    "monthly": 200,
    "apy_pct": 4.08,
    "years": 5,
    "end_balance": 25475.08,
    "interest": 3475.08
  },
  "counterexample": {
    "case": "Promotional, tiered or variable rate",
    "note": "APY from today's rate overstates future earnings when the rate drops or applies only to part of the balance."
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/keyword-pass/2026-12-16.autocomplete.brief.txt`
```
Source: Google Autocomplete mining for https://themodernwallet.com (seeds: apy calculator, mortgage payoff calculator, salary calculator, student loan calculator). Completions are real live searches; keyword tools lag them, so zero measured volume does not veto a completion on its own.
Unattended run: save the chart to `reports/mindmap-pass/2026-12-16-autocomplete.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.

seed | completion | via
apy calculator | what apy calculator is best | question:what
apy calculator | what apy calculator do banks use | question:what
apy calculator | what apy calculator do i need | question:what
apy calculator | what apy calculator do i use | question:what
apy calculator | what is apy calculator | question:what
apy calculator | what is my apy calculator | question:what
apy calculator | what is apy interest calculator | question:what
apy calculator | how do i calculate my apy | question:what
apy calculator | how is apy calculated monthly | question:what
apy calculator | how apy calculator works | question:how
apy calculator | how apy calculator is calculated | question:how
apy calculator | how much apy calculator | question:how
apy calculator | how is apy savings calculator | question:how
apy calculator | how does apy work calculator | question:how
apy calculator | why apy calculator not working | question:why
apy calculator | why apy calculator is bad | question:why
apy calculator | why apy calculator is wrong | question:why
apy calculator | why apy calculator doesn't work | question:why
apy calculator | is apy calculator accurate | question:is
apy calculator | is apy calculator free | question:is
apy calculator | is apy calculator safe | question:is
apy calculator | is apy monthly | question:is
apy calculator | does apy calculator show interest | question:does
apy calculator | is apy applied monthly | question:does
apy calculator | can apy calculator online | question:can
apy calculator | should apy calculator be accurate | question:should
apy calculator | should apy calculator work | question:should
apy calculator | when apy calculator excel | question:when
apy calculator | when apy calculator online | question:when
apy calculator | when apy calculator is used | question:when
apy calculator | when apy calculator in india | question:when
apy calculator | where apy calculator online | question:where
apy calculator | where apy calculator in excel | question:where
apy calculator | where apy calculators | question:where
apy calculator | where apy calculator in python | question:where
apy calculator | which apy calculator is best | question:which
apy calculator | which apy calculator is most accurate | question:which
apy calculator | which apy calculator is better | question:which
apy calculator | apy calculator app | alphabet:a
apy calculator | apy calculator amex | alphabet:a
apy calculator | apy calculator ally | alphabet:a
apy calculator | apy calculator axos bank | alphabet:a
apy calculator | apy calculator axos | alphabet:a
apy calculator | apy calculator axis bank | alphabet:a
apy calculator | apy calculator age | alphabet:a
apy calculator | apy calculator axis | alphabet:a
apy calculator | apy calculator annual | alphabet:a
apy calculator | apy calculator apple savings | alphabet:a
apy calculator | apy calculator bankrate | alphabet:b
apy calculator | apy calculator bob | alphabet:b
apy calculator 
```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/candidate-dispositions.csv`
```
candidate_id,seed,completion,via,disposition,target_or_reason
C0001,apy calculator,what apy calculator is best,question:what,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0002,apy calculator,what apy calculator do banks use,question:what,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0003,apy calculator,what apy calculator do i need,question:what,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0004,apy calculator,what apy calculator do i use,question:what,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0005,apy calculator,what is apy calculator,question:what,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0006,apy calculator,what is my apy calculator,question:what,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0007,apy calculator,what is apy interest calculator,question:what,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0008,apy calculator,how do i calculate my apy,question:what,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0009,apy calculator,how is apy calculated monthly,question:what,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0010,apy calculator,how apy calculator works,question:how,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0011,apy calculator,how apy calculator is calculated,question:how,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0012,apy calculator,how much apy calculator,question:how,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0013,apy calculator,how is apy savings calculator,question:how,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0014,apy calculator,how does apy work calculator,question:how,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0015,apy calculator,why apy calculator not working,question:why,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0016,apy calculator,why apy calculator is bad,question:why,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0017,apy calculator,why apy calculator is wrong,question:why,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0018,apy calculator,why apy calculator doesn't work,question:why,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0019,apy calculator,is apy calculator accurate,question:is,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0020,apy calculator,is apy calculator free,question:is,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0021,apy calculator,is apy calculator safe,question:is,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0022,apy calculator,is apy monthly,question:is,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0023,apy calculator,does apy calculator show interest,question:does,new,"A2 /apy-calculator/ FAQ group: how APY is calculated, accuracy, which calculator"
C0024,apy ca
```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/research/coverage-lookup.txt`
```
coverage_lookup: 8 candidate(s) vs 1000 repo pages / 1053 sitemap routes (https://themodernwallet.com) / 0 redirects / 1604 past-chart lines

### /apy-calculator/  — row - · create new content
keyword: apy calculator
reader question (new page intent): How do I convert an interest rate to APY and see what my savings earn?
lookup terms: apy   format cues: calculator

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /alternatives/varo  [in sitemap · src/data/alternatives.json · topic match 1.0 on apy]
    title: Varo Alternatives: Bank Account Fees and APY Compared
    desc:  Explore top Varo alternatives like Chime, SoFi, Ally, and Capital One 360 with compared savings APY rates, ATM networks, and fee structures.
- /compare/apr-vs-apy  [in sitemap · src/data/comparisons.ts · topic match 1.0 on apy]
    title: APR vs APY: Which Rate Shows the Real Cost or Yield?
    desc:  APR measures borrowing costs before compounding while APY measures deposit earnings with compounding. See formulas, side-by-side math, and modeled scenarios.
- /guides/axos-bank-review  [in sitemap · src/data/guides.ts · topic match 1.0 on apy]
    title: Axos Bank Review 2026: High APYs and No Monthly Fees
    desc:  Our Axos Bank review breaks down the Summit Savings APY, Axos Checking fees, FDIC insurance limits, and who should bank somewhere with a branch instead.
- /investing/high-yield-savings-calculator  [in sitemap · src/data/spokes-investing.ts · topic match 1.0 on apy · same format: calculator]
    title: High Yield Savings (HYSA) Calculator: APY Earnings
    desc:  Use this high yield savings calculator to see how much your money earns over time at a given APY, with monthly deposits and compounding.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms: none
Commits naming the topic: none
Same run overlap: none

### /mortgage/payoff-calculator/  — row - · create new content
keyword: mortgage payoff calculator with extra payments
reader question (new page intent): How fast can I pay off my mortgage with extra payments?
lookup terms: payoff mortgage extra payment   format cues: calculator

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /auto-loan/payoff-calculator  [EXACT SLUG · in sitemap · src/data/spokes-auto.ts · topic match 0.25 on payoff · same format: calculator]
    title: Auto Loan Payoff Calculator: See Your Payoff Date Fast
    desc:  Use our free auto loan payoff calculator to find your payoff date and full payment schedule, and see how much extra payments save in interest instantly.
- /mortgage/payoff-calculator  [EXACT SLUG · in sitemap · (sitemap only) · title fetched live · topic match 0.25 on payoff · same format: calculator]
    title: Mortgage Payoff Calculator: See Your Early Payoff Date
    desc:  Use our mortgage payoff calculator to see when your loan ends and how much extra payments save you in interest. Free, fast, and based on 2026 rules.
- /auto-loan/extra-payment-calculator  [PARENT PAGE · in sitemap · src/data/spokes-auto.ts · topic match 0.5 on extra payment · same format: calculator]
    title: Auto Loan Extra Payment Calculator: Biweekly vs Extra
    desc:  Use this auto loan extra payment calculator to compare biweekly vs. extra monthly payments and see how much interest and time you save on your car loan.
- /
```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "apy calculator",
   "volume": 27100,
   "volume_low": 27100,
   "volume_high": 27100,
   "kd": "33",
   "cpc": "2.29",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "student loan calculator",
   "volume": 27100,
   "volume_low": 27100,
   "volume_high": 27100,
   "kd": "82",
   "cpc": "3.05",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "student loan payoff calculator",
   "volume": 4400,
   "volume_low": 4400,
   "volume_high": 4400,
   "kd": "19",
   "cpc": "3.8",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "student loan repayment calculator",
   "volume": 12100,
   "volume_low": 12100,
   "volume_high": 12100,
   "kd": "81",
   "cpc": "4.2",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "raise calculator",
   "volume": 5400,
   "volume_low": 5400,
   "volume_high": 5400,
   "kd": "32",
   "cpc": "2.43",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "salary raise calculator",
   "volume": 8100,
   "volume_low": 8100,
   "volume_high": 8100,
   "kd": "0",
   "cpc": "2.51",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "mortgage payoff calculator",
   "volume": 40500,
   "volume_low": 40500,
   "volume_high": 40500,
   "kd": "52",
   "cpc": "0.68",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "mortgage payoff amount",
   "volume": 90,
   "volume_low": 90,
   "volume_high": 90,
   "kd": "32",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 5,
    "corroborates": true
   }
  },
  {
   "keyword": "apy to apr calculator",
   "volume": 880,
   "volume_low": 880,
   "volume_high": 880,
   "kd": "24",
   "cpc": "11.93",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "student loan calculator extra payments",
   "volume": 50,
   "volume_low": 50,
   "volume_high": 50,
   "kd": "64",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 9,
    "corroborates": true
   }
  },
  {
   "keyword": "hourly to salary calculator",
   "volume": 40500,
   "volume_low": 40500,
   "volume_high": 40500,
   "kd": "53",
   "cpc": "0.52",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "why is my mortgage payoff higher than my balance",
   "volume": 75,
   "volume_low": 75,
   "volume_high": 750,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "c
```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/research/serp.json`
```
{
 "rows": [
  {
   "keyword": "apy calculator",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "apy.bridgerb.com",
    "www.cheddarflow.com",
    "www.amerantbank.com",
    "www.savingscalculator.org",
    "fin-tools.net",
    "w3speedup.com",
    "www.apydirect.com",
    "toolzie.ca",
    "numeraty.com"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9,
    "people_also_ask": 1,
    "related_searches": 1
   },
   "paa": [
    "What is 5% APY on $1000?",
    "What's 4% APY on $5000?",
    "Is 3.5 APY good?",
    "How to calculate APY amount?",
    "How is APY calculated monthly?",
    "Do you earn money from APY?"
   ],
   "related_searches": [
    "Best HYSA",
    "Best HYSA 2026"
   ],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present",
   "se_results_count": 51
  },
  {
   "keyword": "student loan calculator",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "veritacalc.com",
    "financetoolbelt.com",
    "calculatorplustools.com",
    "student-loancalculator.com",
    "calchorizon.com",
    "sensiblecalc.com",
    "wealthcalcs.io",
    "www.moneycalc.net",
    "studentloans.gov"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9
   },
   "paa": [],
   "related_searches": [],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present",
   "se_results_count": 67
  },
  {
   "keyword": "raise calculator",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "www.omnicalculator.com",
    "prospyrmed.com",
    "mypassion.ai",
    "www.fncalculator.com",
    "fluentforms.com",
    "www.marketbeat.com",
    "busybusy.com",
    "www.ajdesigner.com"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9,
    "people_also_ask": 1,
    "related_searches": 1
   },
   "paa": [
    "Is a 3% raise really a raise?",
    "How do I calculate my raise?",
    "What is a 4% raise of $18 an hour?",
    "Is a 4.75 percent raise good?",
    "What is a fair raise in 2026?",
    "What is a 5% raise on a $60,000 salary?"
   ],
   "related_searches": [
    "Salary raise calculator",
    "Pay raise calculator with taxes",
    "Salary increase calculator over 10 years",
    "How much is a 3 percent raise salary",
    "Raise calculator over time",
    "Raise Calculator hourly",
    "How much is a 3 percent raise hourly",
    "Biweekly pay raise Calculator"
   ],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present",
   "se_results_count": 77
  },
  {
   "keyword": "mortgage payoff calculator",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "moneycalckit.com",
    "decidemint.com",
    "www.buzzingmoney.com",
    "www.locatemywealth.com",
    "griffinfunding.com",
    "multipl.io",
    "homeflowfinancial.com",
    "calcpulse.com",
    "mo
```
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
   is the total dollar amo
```
### `reports/mindmap-pass/runs/2026-12-16-autocomplete/readiness.md`
```
# Readiness report: Mindmap BUILD, 2026-12-16 autocomplete run

Job: `mindmap-2026-12-16-autocomplete`. Author: `mindmap-build`. Run ID: `a8e81088a69344b4ae99d6f18f067d91`.
Caller: unattended `autocomplete-pass-auto` (Phase 0 treated as approved; chart path `reports/mindmap-pass/2026-12-16-autocomplete.md`).
Intake: `reports/keyword-pass/2026-12-16.autocomplete.brief.txt`, 1,177 real Google Autocomplete completions from four seeds
(apy calculator 252, mortgage payoff calculator 301, salary calculator 324, student loan calculator 300). Frozen intake SHA-256 is recorded in the manifest `evidenceFiles` and `request.source`.

## 1. Workflow preflight and instruction application map

- Preflight bundle: `reports/mindmap-pass/runs/2026-12-16-autocomplete/preflight-build` (32 parts, `workflow-preflight.py check` returned `delivery-complete-sources-current`). Actor `mindmap-build`, context `mindmap-build-2026-12-16-ac`, epoch 1.
- `_decision-evidence.md`: every new page carries a calculated/modeled basis with a top-half 3-scenario table, a walk-away counterexample, a Paragraph-1 number+unit hook, a matched site-calculator link and a registered Publisher's Take (A1-A3 briefs, section "contributionAndEvidence"). A4 (existing page enrichment) backfills the same signals additively. No internal "tested" claim is planned anywhere.
- `_testing-labels.md` and `_experience.md` section G: section G excludes legal, financial and professional services, and none of the four pages involves a product we executed. Decision for all four routes: ordinary (non-TESTED) presentation, analysis labelled "our internal calculation". No `howWeTested`, no tested title/byline/schema.
- `_content-review-policy.md`: STANDARD floor (site minimum). A1, A2 and A4 make consequential financial claims about loan and deposit math (rates, payoff, APY) so they are reviewed at HIGH where the independent auditor finds a consequential claim; A3 is STANDARD. Two content audits maximum, release at first genuine PASS, publish-at-audit-limit otherwise.
- `_vendor-research.md`: no vendor is added. Brand and lender navigational completions (Ally, Capital One, SoFi, Nelnet, Ramsey and similar) are recorded as `deferred` with the existing roundups named as their home; no company/pricing crawl was needed.
- `_keyword-demand-ladder.md`: `KEYWORD_PROVIDERS=semrush,dataforseo`. SEMRUSH answered volume and KD for 11/12 phrases, autocomplete band for 1 (marked estimate). DataForSEO SERP read for 6 heads ($0.0126). Keys passed inline only, never written to the repo.
- `_rendered-page-audit.md`: central source research finished before this PASS (section 3). Rendered audit, deployment evidence and live comparison remain WRITE/AUDIT/PUBLISH duties.
- Site-specific rules: US-only site (non-US jurisdictions deferred, not dropped); `reviewer-voice-profile.json` Publisher's Take registration for every new route under both the canonical route and bare-slug alias.

## 2. Discovery coverage and relevance (chart-gate checks)

- Raw completions: 1,177 rows read in full. `expand --limit` was not used; the intake is the caller's frozen autocomplete harvest (per-seed counts above), so no widening was needed. Remaining uncertainty: completions are estimated demand, not measured, except for the validated heads below.
- Validated heads (SEMRUSH, retrieved 2026-12-16, saved `research/keyword-volumes.json`): apy calculator 27,100 (KD 33); student loan calculator 27,100 (KD 82); student loan payoff calculator 4,400 (KD 1
```


## WRITE-STAGE PAGE INSTRUCTIONS (batch 1; binding, from the sealed chart-review guardrails)
- This page sits directly under a working calculator (inputs: "What do you know" selector for interest rate or APY, the rate, compounding frequency selector (daily, monthly, quarterly, semiannually, annually), starting balance, monthly deposit, years; outputs: APY or equivalent interest rate, interest after the period, ending balance, first-year interest on the starting balance, deposits added, year-by-year earnings). Describe only those controls and outputs.
- Classify as HIGH-risk financial content. Every figure must come from the Executed Scenario Model Output above.
- Show the Regulation DD definition as the sourced formula: APY = 100[(1 + Interest/Principal)^(365/Days in term) - 1], 365-day year, assuming principal and interest remain on deposit (12 CFR part 1030, Appendix A), linking the eCFR URL on the allowed list. Present (1 + r/n)^n - 1 as the equivalent form for a stated rate compounded n times a year, with daily compounding on a 365-day year as the stated assumption. Do not call the stated-rate form the regulation's text.
- Answer in section 1 and the opener: 4.00% compounded daily is 4.08% APY, $408.08 on $10,000 in the first year; monthly 4.07% and $407.42; annual 4.00% and $400.00. Answer the PAA dollar questions from the model output (5% APY on $1,000 is $50.00; 4% APY on $5,000 is $200.00; and note the 5% and 4% stated-rate daily-compounding figures $51.27 and $204.04 where the model gives them).
- Link `/investing/high-yield-savings-calculator/` once for earnings with deposits at a known APY, `/compare/apr-vs-apy/` for APY versus APR, `/roundup/best-high-yield-savings-accounts/` once, and `/cd-calculator/` once. State what is different about this page: it converts a stated rate and compounding frequency into APY and back.
- State the walk-away condition: a promotional, tiered or variable rate makes today's APY overstate future earnings.
- Attribution wording: "In our internal calculation, we ran the Regulation DD formula for a 4.00% stated rate on $10,000 across compounding schedules" (basis: calculated). Never write "we tested". No named clients.
