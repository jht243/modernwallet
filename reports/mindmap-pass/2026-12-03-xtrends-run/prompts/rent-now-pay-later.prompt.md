# Approved Page Assignment: `/guides/rent-now-pay-later/` (`rent-now-pay-later`)
- **Action ID:** `A3` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** Rent Now Pay Later: What Flex and Livble Really Cost
- **Page Type / Format / Medium:** guide | article | structured guide with comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** Is rent now pay later worth the cost, and what are cheaper ways to cover rent? [PAA 2/6 on-topic (Afterpay for rent, Afterpay for Flex); 4/6 off-topic: rent affordability, 2% rule, Zelle; ac 5/16 question completions on-topic: how does rent now pay later work, is it legit, no credit check]
- **Working Answer (Col 11):** Flex and Livble are expensive short-term credit: using NCLC's reported fee schedules, splitting $1,400 of rent for 27 days costs about $34 on Flex (about 66% annualized in our calculation) and a $30 to $40 Livble split on a $750 deferral for 14 days is 104% to 139% annualized, versus about $6 of interest on a credit card at roughly 21% APR for the same deferral, so ask the landlord for a later due date first. Shape: verdict with the break-even.
- **Answer Placement (Col 12):** section 1: "What Rent Now Pay Later Really Costs"

## Demand & Differentiation Context
- **Problem / Gap:** News-driven plus evergreen: a More Perfect Union exposé (Dec 2) on rent-splitting apps went viral; NCLC's 2026 comments report Flex charges a $5.99 subscription, a 0.5% processing fee on all rent and a 3% split fee on the deferred portion (about 60% APR) and that RealPage's Livble charges $30 to $40 per split (104% to 139% APR). SEMRUSH us 2026-12-03: 'flex rent' 33,100/mo KD 38; 'livble' 5,400/mo KD 33; 'pay rent in installments' 1,600/mo KD 21; 'rent now pay later' 590/mo KD 46. lookup: /guides/buy-now-pay-later-risks is general BNPL (different reader goal, no rent, no Flex or Livble); /guides/how-much-should-i-spend-on-rent and /checklists/renting-checklist are budget and checklist pages. No page covers rent-splitting cost.
- **Keyword Evidence:** "SEMRUSH us 2026-12-03: primary 'rent now pay later' 590/mo KD 46; supporting 'flex rent' 33,100/mo KD 38 (brand head, mixed intent), 'livble' 5,400/mo KD 33, 'pay rent in installments' 1,600/mo KD 21. Autocomplete corroborated. Raw file research/volumes.json."
- **Why New Page / Angle:** coverage_lookup.py 2026-12-03: only /guides/buy-now-pay-later-risks (general BNPL, no rent, no Flex/Livble; different reader goal: risk of BNPL shopping) matched; no commits name the topic; /guides/how-much-should-i-spend-on-rent and /checklists/renting-checklist are budget and checklist pages. Independent duplicate review is the CHART-REVIEW stage.
- **Intent-Based Our Takeaway:** "Planned takeaway: rent-splitting apps charge flat fees that equal roughly 50% to 140% annualized in our modeling, so use them only when a landlord's late fee or the risk of a notice is larger than the split fee and you cannot move the due date or borrow cheaper; otherwise ask the landlord, a credit union payday alternative loan or a card first. Applies to US renters with short, one-off gaps; repeated monthly use signals a budget gap. Based on our internal cost analysis using NCLC-reported fees. Would change if Flex or Livble change fees."

## Eligible Internal & Testing Evidence Pool for Page Type `how-to-or-workflow-guide` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs where multi-scenario break-even math clarifies the choice.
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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/rent-now-pay-later/" --note "<fresh 2-sentence quote>"`.

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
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
    "id": "app-is_it_safe_travel",
    "publicDescription": "Is It Safe To Travel?",
    "relationship": "Owned apps",
    "topic": "Travel advisories",
    "workSummary": "Destination-safety tool using government advisory information.",
    "possibleUses": "Reusable implementation experience in app interfaces, tool integration and the specific calculation or workflow.",
    "limits": "Local files establish a project, not current app-store approval, distribution or measured user outcomes. Inspect the current implementation before using claims from old prototype READMEs.",
    "suggestedFraming": "Natural compliant framing: \"Building and operating Is It Safe To Travel? (travel advisories), we ran into the same tradeoff...\"",
    "outcomeLeads": []
  },
  {
    "id": "app-whats_it_worth",
    "publicDescription": "What’s It Worth",
    "relationship": "Owned apps",
    "topic": "Valuation tools",
    "workSummary": "Item and collection valuation widget project.",
    "possibleUses": "Reusable implementation experience in app interfaces, tool integration and the specific calculation or workflow.",
    "limits": "Local files establish a project, not current app-store approval, distribution or measured user outcomes. Inspect the current implementation before using claims from old prototype READMEs.",
    "suggestedFraming": "Natural compliant framing: \"Building and operating What’s It Worth (valuation tools), we ran into the same tradeoff...\"",
    "outcomeLeads": []
  }
]
```

## Approved Section Outline
1. **What Rent Now Pay Later Really Costs** — Direct answer with annualized cost figures, the credit card and credit union comparison, and the top-half original analysis block with cost table and flip case.
2. **How Flex Charges for Splitting Rent** — Subscription, processing and split fees as reported by NCLC with the conflicting older fee structure noted; attribution and a prompt to confirm current fees in the app.
3. **How Livble Charges and Why RealPage Matters** — $30/$35/$40 finance charges by split date, RealPage purchase July 2025 and landlord-portal integration (NCLC).
4. **Our Cost Table: Rent Size, Days Deferred and Annualized Cost** — Modeled grid of five Flex cases and four Livble cases with fees, annualized cost and the credit card and payday alternative loan interest on the same deferral.
5. **Cheaper Ways to Cover Rent Until Payday** — Table: ask landlord for a later due date, credit union payday alternative loan (NCUA rule: $200-$1,000, 1-6 months, application fee max $20, rate 10 points above the Board ceiling), credit card (Fed G.19 about 21%).
6. **When a Split Can Still Cost Less Than the Late Fee** — Counterexample: if the landlord's late fee or eviction-notice risk exceeds the split fee, the math flips; do the comparison with own lease numbers.

## Approved Internal Outbound Links
- {"source": "/guides/rent-now-pay-later/", "target": "/guides/buy-now-pay-later-risks/", "section": "How Flex Charges for Splitting Rent", "anchor": "buy now pay later risks", "purpose": "reader compares to general BNPL", "inspection": {"path": "src/data/guides.ts", "sha256": "71a14545291f60f93c15798647ac99c44e54d78355f1a99931062816493b5164"}}
- {"source": "/guides/rent-now-pay-later/", "target": "/guides/payday-loan-calculator-explained/", "section": "Cheaper Ways to Cover Rent Until Payday", "anchor": "how short-term loan costs are calculated", "purpose": "reader converts fees to APR", "inspection": {"path": "src/data/guides.ts", "sha256": "71a14545291f60f93c15798647ac99c44e54d78355f1a99931062816493b5164"}}
- {"source": "/guides/rent-now-pay-later/", "target": "/guides/how-much-should-i-spend-on-rent/", "section": "When a Split Can Still Cost Less Than the Late Fee", "anchor": "how much to spend on rent", "purpose": "reader fixing underlying budget gap", "inspection": {"path": "src/data/guides.ts", "sha256": "71a14545291f60f93c15798647ac99c44e54d78355f1a99931062816493b5164"}}

## Reviewer Guardrails (Must Respect)
- F1 (important): Rewrite the answer so each product's cost is paired with the card interest for its own case: Flex $1,400 rent, $700 deferred 27 days = $33.99, about 66%, versus $10.87 on a card at the cited rate; Livble $750 for 14 days = $30-$40, 104%-139%, versus $6.04. State the takeaway range from rent_output.json (about 54% to 142% in our modeled cases) or say 'roughly 50% to 140%+' with the table showing the min/max.
- F2 (important): Either (a) fetch the NCUA primary source for the current Board ceiling, save it to research/sources, and regenerate the figures with a source-bound ceiling and label them 'at the ceiling', or (b) drop the PAL dollar-interest column and describe PAL only by the rule text (rate 10 points above the Board ceiling, $200-$1,000, 1-6 months, max $20 application fee, one-month membership, one-month minimum term). In both cases state that PALs cannot cover a 14-day gap. Mention PAL II exists (up to 12 months) only if sourced from the saved rule text.
- F3 (important): Scope the claim to the rows shown (say 'at a 4% withdrawal rate') or include the 5% rows; add the 5% bad-first depletion (year 21 vs 22) as the visible counterexample; state that the model shows 90/10 with the deepest early drawdown (balance after year 3 $643,811 vs $742,970 vs $777,557) but not a lower ending balance at 4%; word the takeaway as 'deeper early drawdown, higher or equal long-run ending balance under these assumptions, earlier depletion only at 5% with bad early returns'. Keep the visible 'In our internal modeling, we ...' attribution and list the assumptions (7% stocks, 3% bonds, 2.5% inflation step-up, annual rebalance, 50/50 as a stand-in for a near-retirement target-date fund, not a specific fund). No historical-returns or 'tested' wording.
- F4 (important): Add to the A1 brief/execution constraints: (1) quote attributed as 'the 2013 Berkshire shareholder letter (published February 2014)', his instruction to a trustee for cash bequeathed to his wife, as of that letter, not a current or confirmed plan or a recommendation; (2) the philanthropy sentence is either omitted or labeled as a 2013 statement without a current source; (3) the BRK.B note limited to NPR-sourced facts plus 'we have not verified current estate or shareholder details' and no price or buy/sell guidance; (4) no AP-sourced claim (AP unreachable).
- F5 (important): State trust coverage only as the EDIE-sourced rule (per owner, per bank, up to $250,000 per beneficiary, maximum $1,250,000 for five or more beneficiaries as of April 1, 2024) and link EDIE; label each worked case with its ownership category and the equal-share joint assumption; cite the FDIC 'Understanding Deposit Insurance' page (last updated April 1, 2024) for limits and the 2026 press release for the failure facts; say the FDIC facts page is dated 2014 where used. Attribute the NPR facts to NPR as syndicated by STLPR.
- REQ-1 (requestCoverage): Section 2 plan, Berkshire 2013 quote, modeled 90/10 / 60/40 / 50/50 table and no-withdrawal counterexample are source-bound and the sequence numbers match sequence_output.json; not satisfied yet because the answer overstates the model ('every order', 'flips') and the philanthropy/current-plan caveat is not a chart obligation (F3, F4). No personalized advice, no tested label; AIO-defended-pages check recorded.
- REQ-2 (requestCoverage): Closure facts, categories, six worked cases (arithmetic verified), checks/direct deposit/loan payments and receivership above-limit coverage are supported by saved FDIC and NPR text; trust-category rule and category labels on worked cases still need the fix in F5. HIGH profile retained; no testing label.
- REQ-3 (requestCoverage): Flex and Livble fees reproduce from NCLC text; 98% APR correctly excluded; flip case and alternatives table present. Not satisfied until the answer pairs each case with its own card cost (F1) and the PAL 28% ceiling is source-bound or removed (F2).
- F1
- F2
- F3
- F4
- F5

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"calculated"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write-b1",
  "route": "/guides/rent-now-pay-later/",
  "readerQuestion": "Is rent now pay later worth the cost, and what are cheaper ways to cover rent? [PAA 2/6 on-topic (Afterpay for rent, Afterpay for Flex); 4/6 off-topic: rent affordability, 2% rule, Zelle; ac 5/16 question completions on-topic: how does rent now pay later work, is it legit, no credit check]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/approval-manifest.json",
      "sha256": "2d6d9d3b4f7ff0d69ef4ec0adf931dd4fa6f214c0aea0811c691e5b01e24da3c"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/chart-review.json",
      "sha256": "feecc6a49010f3a4467c7301a670d74f1a11ec68459c71e9db709dc7a238d8ed"
    },
    "actionId": "A3"
  },
  "presentation": {
    "medium": "structured guide with comparison table",
    "placement": "Opening answer and cost table in section 1; alternatives table in section 4",
    "reason": "The answer depends on rent, split amount and days deferred; a finite cost table across common cases shows the pattern, and the break-even against a late fee is one comparison. Our existing payday-loan and credit-card calculators cover reader-specific numbers.",
    "readerInputs": [
      "Monthly rent",
      "Amount deferred",
      "Days deferred",
      "Late fee"
    ],
    "interaction": {
      "decision": "not-useful",
      "reason": "A grid of representative rents and deferral lengths shows the cost pattern without interaction; a custom calculator would restate a one-line formula (fees / deferred amount x 365 / days) already explained in the page."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static tables answer faster; no sequence or changing values that motion would explain."
    }
  },
  "basis": "calculated",
  "decisionGap": "Readers who see a flat dollar fee on a rent-splitting app cannot compare it with an interest rate on a credit card or a credit union loan, so they cannot tell whether the split costs more than the alternatives for their own deferral.",
  "finding": "Using the Flex and Livble fee schedules reported by the National Consumer Law Center (NCLC) in 2026, our nine modeled cases (Flex $1,400/$2,000/$840/$1,500 rent; Livble $1,500 rent) annualize to between 54.1% and 141.5% in simple-interest terms (fee divided by deferred amount, times 365 over days deferred). Each case costs more than card interest on the same deferral at an assumed 21% rate, for example Flex $1,400 rent with $700 deferred 27 days: $33.99 in fees (65.6% annualized) versus $10.87 of card interest; Livble $750 deferred 14 days: $30 to $40 (104.3% to 139.0%) versus $6.04. The split can still cost less than a landlord late fee that exceeds the split fee.",
  "conditions": "Fee schedules are as reported by NCLC (Flex comments dated November 13, 2026; Livble per NCLC quoting Livble's page) and can change; simple annualization ignores compounding; card comparator uses an assumed 21% APR consistent with the Federal Reserve G.19 release (about 21% for all credit card accounts); Flex's own page returned HTTP 403 so Flex fees are NCLC-reported, not verified on Flex's site; the case grid is illustrative, not every rent amount. A payday alternative loan (PAL) is described by rule text only because no current NCUA rate ceiling is saved as a source.",
  "whatWouldChange": "Flex or Livble changing fees; a landlord late fee or notice risk larger than the split fee; a landlord granting a later due date or two installments at no cost; a credit union PAL being unavailable inside the deferral window (PALs run one to six months, so they cannot bridge a 14-day gap).",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/rent-now-pay-later/cases.json",
    "sha256": "deedaefcc310116ac17e92c8856c205a59ecf72c86e5871358d251ee8e3ad1d9"
  },
  "caseDecisions": "Reviewed the retrieved catalog candidates. None is a documented, relevant observation for this reader decision, so no client or fleet record is used and no client is named; the page rests on cited primary sources and our own calculation.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/nclc-flex.txt",
      "sha256": "3e9f927e93fe3af6ff0a9ffad9ef00696f4516221684f001838c1549774273e7"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/nclc-rent.txt",
      "sha256": "5727bb74cef1395efdc211fae21a9c35a99b31d074baaf2532f00c49b7267836"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/ecfr-12cfr701-21.txt",
      "sha256": "69f1473287b7286284b9da7ba2de33c802f10e184784f633dffd9a2335dac319"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fed-g19.txt",
      "sha256": "28d30e2de46b35e990f67d26be8d5e7966cb0811b57e3a8708705f5dc075a4f8"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/cfpb-bnpl.txt",
      "sha256": "afa3016f8e256842cee05ca36b25ab1b6e75359ca863407c22f9f93048c2c830"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/volumes.json",
      "sha256": "6610b61194d020336863e1d45b94987189e3a2d0a46b29490b4c032ea638a1d6"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/serp.json",
      "sha256": "37fb8df0ba2bb5f0a7cccb18c38f784b7e5b1f4b68b8078430d17279a6c7ccf3"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/coverage-lookup.txt",
      "sha256": "2277031b66388c24bea9c7db12ccd698a7ffb2e53aa1175d559efb59e1856fe0"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/rent-now-pay-later/rent_split_cost.py",
      "sha256": "90dfe31ce1b9fcbf51d5b6f178dcf7b329f563d9d26727282bc41b09db887705"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/rent-now-pay-later/rent_output.json",
      "sha256": "b1c3e617cd5d948cf2c2e6b9b9e0a3d141135db730c566c2885aa48cd294c10c"
    }
  ],
  "method": "Annualized cost = fees / deferred amount x 365 / days deferred. Flex fees = $5.99 subscription + 0.5% of full rent + 3% of the deferred portion (no credit-card surcharge case). Livble fee = $30, $35 or $40 flat by split day. Card interest = deferred amount x 21% x days / 365.",
  "units": "USD for fees and interest; percent annualized (simple interest)",
  "limitations": "Simple (non-compounded) annualization; fees as reported by NCLC rather than verified on each app; credit card rate is an assumption; no credit-score, late-fee or eviction-risk effects modeled; PAL interest not modeled because the current NCUA ceiling is not a saved source.",
  "counterexample": "If a landlord's late fee is larger than the split fee (for example a $75 late fee versus a $30 Livble split) or a missed due date risks a notice, the split costs less than the penalty and the recommendation flips for that one month.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/rent-now-pay-later/rent_split_cost.py",
      "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/rent-now-pay-later/rent_output.json"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/rent-now-pay-later/rent_split_cost.py",
      "sha256": "90dfe31ce1b9fcbf51d5b6f178dcf7b329f563d9d26727282bc41b09db887705"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/nclc-flex.txt",
        "sha256": "3e9f927e93fe3af6ff0a9ffad9ef00696f4516221684f001838c1549774273e7"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/nclc-rent.txt",
        "sha256": "5727bb74cef1395efdc211fae21a9c35a99b31d074baaf2532f00c49b7267836"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/ecfr-12cfr701-21.txt",
        "sha256": "69f1473287b7286284b9da7ba2de33c802f10e184784f633dffd9a2335dac319"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fed-g19.txt",
        "sha256": "28d30e2de46b35e990f67d26be8d5e7966cb0811b57e3a8708705f5dc075a4f8"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/cfpb-bnpl.txt",
        "sha256": "afa3016f8e256842cee05ca36b25ab1b6e75359ca863407c22f9f93048c2c830"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/volumes.json",
        "sha256": "6610b61194d020336863e1d45b94987189e3a2d0a46b29490b4c032ea638a1d6"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/serp.json",
        "sha256": "37fb8df0ba2bb5f0a7cccb18c38f784b7e5b1f4b68b8078430d17279a6c7ccf3"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/coverage-lookup.txt",
        "sha256": "2277031b66388c24bea9c7db12ccd698a7ffb2e53aa1175d559efb59e1856fe0"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/rent-now-pay-later/rent_output.json",
      "sha256": "b1c3e617cd5d948cf2c2e6b9b9e0a3d141135db730c566c2885aa48cd294c10c"
    }
  },
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Our own annualized-cost arithmetic on NCLC-reported fee schedules for the nine cases shown; assumed 21% card APR; not a test of either app and not a statement about every renter's cost.",
    "publicMethod": "Formula and inputs listed beside the cost table: fees / deferred amount x 365 / days deferred.",
    "placement": "Top-half original analysis block and cost table, with the takeaway restating the range."
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "inputs": {
    "flex_fees": "5.99 subscription + 0.5% processing on full rent + 3% split fee on deferred portion (NCLC, 2026)",
    "livble_fees": "$30 split on day 1, $35 day 2-3, $40 day 4+ (NCLC, 2026)",
    "cc_apr_assumption": 21.0
  },
  "cases": [
    {
      "product": "Flex",
      "rent": 1400,
      "deferred": 700,
      "days": 27,
      "fees": 33.99,
      "apr_pct": 65.6,
      "credit_card_interest_same_deferral": 10.87
    },
    {
      "product": "Flex",
      "rent": 1400,
      "deferred": 700,
      "days": 14,
      "fees": 33.99,
      "apr_pct": 126.6,
      "credit_card_interest_same_deferral": 5.64
    },
    {
      "product": "Flex",
      "rent": 2000,
      "deferred": 1000,
      "days": 27,
      "fees": 45.99,
      "apr_pct": 62.2,
      "credit_card_interest_same_deferral": 15.53
    },
    {
      "product": "Flex",
      "rent": 840,
      "deferred": 420,
      "days": 14,
      "fees": 22.79,
      "apr_pct": 141.5,
      "credit_card_interest_same_deferral": 3.38
    },
    {
      "product": "Flex",
      "rent": 1500,
      "deferred": 750,
      "days": 14,
      "fees": 35.99,
      "apr_pct": 125.1,
      "credit_card_interest_same_deferral": 6.04
    },
    {
      "product": "Livble",
      "rent": 1500,
      "deferred": 750,
      "days": 14,
      "fees": 30,
      "apr_pct": 104.3,
      "credit_card_interest_same_deferral": 6.04
    },
    {
      "product": "Livble",
      "rent": 1500,
      "deferred": 750,
      "days": 14,
      "fees": 35,
      "apr_pct": 121.7,
      "credit_card_interest_same_deferral": 6.04
    },
    {
      "product": "Livble",
      "rent": 1500,
      "deferred": 750,
      "days": 14,
      "fees": 40,
      "apr_pct": 139.0,
      "credit_card_interest_same_deferral": 6.04
    },
    {
      "product": "Livble",
      "rent": 1500,
      "deferred": 750,
      "days": 27,
      "fees": 30,
      "apr_pct": 54.1,
      "credit_card_interest_same_deferral": 11.65
    }
  ],
  "apr_range_pct": {
    "min": 54.1,
    "max": 141.5
  },
  "annual_if_monthly": {
    "flex_1400_rent_split_700": 407.88,
    "livble_30_fee": 360,
    "livble_40_fee": 480
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/nclc-flex.txt`
```
URL: https://www.nclc.org/wp-content/uploads/2026/11/2026.12.13_Comments_re-Flex-Application-for-Deposit-Insurance-and-Bank-Charter.pdf
RETRIEVED: 2026-12-03T16:51:34Z

November 13, 2026
Via electronic submission
Travis Hill
Chairman
Federal Deposit Insurance Corporation
550 17th Street, Northwest
Washington, DC 20429
Paul Worthing
Regional Director
San Francisco Regional Offices
25 Jessie Street at Ecker Square, Suite 2300
San Francisco, CA 91405
Re: Application of Flexible Finance, Inc. for deposit insurance and to charter Flex Bank, a Utah
state-chartered industrial bank
Dear Chairman Hill and Director Worthing:
Please consider these comments on behalf of the 15 undersigned consumer, civil rights, legal services,
and other advocacy organizations on the application by Flexible Finance, Inc. (Flex) for deposit insurance
and to charter Flex Bank, a Utah state-chartered industrial bank. We understand that the formal comment
window is closed, but we respectfully request that you exercise your discretion to consider our views in
light of the important issues that Flex’s application poses.
We urge the Federal Deposit Insurance Corp. (FDIC) to deny Flex’s application. Our concerns include:
●

●

●
●

Steep fees. Flex offers short-term (less than 30-day) payment-splitting loans with various
confusing fees that presently amount to about a 60% annual percentage rate (APR). This business
model threatens to trap borrowers in a cycle of debt and reborrowing every month, adding more
fees to already strapped budgets and making it harder to achieve financial stability. The loans
may not meet the standards of the Interagency Guidance for Responsible Small-Dollar Loans.1
Expansion into loans for other essentials. Flex’s newly announced expansion from rentsplitting into the splitting other types of payments, including broadband, car, insurance, mortgage,
and utility payments,2 could result in struggling families paying fees simply to pay nearly all their
regular bills.
Evasion of state rate caps. The primary purpose of the application appears to be to evade state
interest rate limits so that Flex can make high-cost loans that would be prohibited in many states.
That is not an appropriate purpose for a bank charter.
Risky business model. Flex proposes a business model that may not be safe or sound.
Lawmakers in both parties as well as President Trump have called for national interest rate limits
ranging from 10% APR to 36% APR. 3 Bills have also been introduced to require banks to comply

1

Bd. of Governors of the Fed. Reserve Sys., Fed. Deposit Ins. Corp., Nat’l Credit Union Admin., Off. of the
Comptroller of the Currency, Interagency Lending Principles for Offering Responsible Small-Dollar Loans
Principles for Offering Responsible Small-Dollar Loans (2020), https://www.fdic.gov/news/pressreleases/2020/pr20061a.pdf.
2
Press Release, Flex, Flex Expands Beyond Rent to Build the Payment Layer for Life’s Financial Obligations
(October 20, 2026) [hereinafter Flex Press Release], https://getflex.com/resources/flex-expands-beyond-rent-tobuild-the-payment-layer-for-lifes-financial-obligations.
3
See, e.g., K. Singh & J. Ward, Trump calls for 10% credit card rate cap, Reuters (Jan. 10, 2026); 10 Percent Credit
card Interest Rate Cap Act, S. 381, 119th Cong. (2025) (cosponsored by Republican Sen. Josh Hawley (R-MO) and

1

●

●

with state interest rate limits.4 The FDIC should consider whether a Flex Bank would be safe and
sound if its loans were limited to re
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/nclc-rent.txt`
```
URL: https://www.nclc.org/wp-content/uploads/2026/10/2026.10_What-States-Can-Do_Rent-Splitting-Loans.pdf
RETRIEVED: 2026-12-03T16:51:34Z

W H AT STAT E S CA N D O TO

Protect Tenants from Rent-Splitting Loans

As renters across the country struggle with increasing housing
insecurity, companies selling rent-splitting loans, sometimes called
“rent now, pay later,” are proliferating. Rent-splitting companies
include Flex, Esusu, Split Pay, Qira, and Livble.
Rent-splitting companies claim to solve tenants’ “cash flow
problem” by allowing tenants to break rent into multiple payments.
They promote their products as a lifeline for lower-income people
and those with unpredictable income, like gig-economy workers.
But these products do not address the root problems of housing
unaffordability. To the contrary, rent-splitting loans come at a cost
and risk increasing financial pressure on families struggling to keep
a roof over their heads.

Millions of renters across
the United States use risky
rent-splitting products.

Many companies charge steep fees. These fees can include
membership or application fees, late fees, processing fees, "split"
fees, and origination fees. And when tenants provide direct bank account access, the loan products could result
in bank overdraft and insufficient funds fees. Some companies lure tenants by burying cost information or
structuring their products so they appear inexpensive when they are not. Some may claim 0% interest but
charge high fees, for example. And some capitalize on the ubiquity of landlord-imposed junk fees, such as
excessive late fees and fees to pay rent, advertising that their product might charge lower fees.
Some companies may not comply with state loan laws, including interest rate and fee caps, or the rate caps in
the Military Lending Act.
Like payday loans and other short-term loans, rent-splitting loans can lead to a cycle of debt, reborrowing, and
multiplying fees that is hard to escape. Paying the remaining rent much later in the month can leave tenants
without enough income for the next month’s rent, forcing them to borrow again and again.
Tenants turning to rent-splitting loans also risk:


Technical and customer service failures. If the company fails to pay rent, the tenant can face threats of eviction.



Bundling. Subscriptions may come with other products, like rent reporting, that can drive up overall costs and
jeopardize access to future housing.



Contractual traps. Tenants may be bound by arbitration clauses and class action waivers that limit their ability
to hold companies accountable and obtain relief.

States should address housing unaffordability and strengthen tenant protections to ensure tenants do not have
to resort to high-cost credit products to pay rent on time. They also should strengthen existing laws governing
rent-splitting loans and enforce those laws.

W H AT STAT E S CA N D O TO P R OT E C T T E N A N T S F R O M R E N T- S P L I T T I N G LOA N S

Strengthen Tenant Protections to Make Rent-Splitting Loans Unnecessary
CONSUMER PROBLEMS

STAT E S O L U T I O N S

Facing sky-high rents, tenants
often struggle to pay rent in full
by the first of the month.

Require landlords to accept rent in two
installments without cost to the tenant.

Paychecks, Social Security, and
other benefits often arrive after the
first of the month, making it hard for
tenants to pay rent by the first.

Require landlords to change the rent due date for
free upon request. Require a grace
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/ecfr-12cfr701-21.txt`
```
URL: https://www.ecfr.gov/current/title-12/part-701/section-701.21
RETRIEVED: 2026-12-03T16:54:39Z


§ 701.21 Loans to members and lines of credit to members.

(a) Statement of scope and purpose. Section 701.21 complements the provisions of section 107(5) of the Federal Credit Union Act (12 U.S.C. 1757(5)) authorizing Federal credit unions to make loans to members and issue lines of credit (including credit cards) to members. Section 107(5) of the Act contains limitations on matters such as loan maturity, rate of interest, security, and prepayment penalties. Section 701.21 interprets and implements those provisions. In addition, § 701.21 states the NCUA Board's intent concerning preemption of state laws, and expands the authority of Federal credit unions to enforce due-on-sale clauses in real property loans. Also, while § 701.21 generally applies to Federal credit unions only, certain provisions apply to loans made by federally insured, state-chartered credit unions as specified in § 741.203 of this chapter. Part 722 of this chapter sets forth requirements for appraisals for certain real estate secured loans made under § 701.21 and any other applicable lending authority. Finally, it is noted that § 701.21 does not apply to loans by Federal credit unions to other credit unions (although certain statutory limitations in section 107 of the Act apply), nor to loans to credit union organizations which are governed by section 107(5)(D) of the Act and part 712 of this chapter.

(b) [Reserved]

(c) General rules —

(1) Scope. The following general rules apply to all loans to members and, where indicated, all lines of credit (including credit cards) to members, except as otherwise provided in the remaining provisions of § 701.21.

(2) Written policies. The board of directors of each Federal credit union shall establish written policies for loans and lines of credit consistent with the relevant provisions of the Act, NCUA's regulations, and other applicable laws and regulations.

(3) Credit applications and overdrafts. Consistent with policies established by the board of directors, the credit committee or loan officer shall ensure that a credit application is kept on file for each borrower supporting the decision to make a loan or establish a line of credit. A credit union may advance money to a member to cover an account deficit without having a credit application from the borrower on file if the credit union has a written overdraft policy. The policy must: set a cap on the total dollar amount of all overdrafts the credit union will honor consistent with the credit union's ability to absorb losses; establish a time limit not to exceed forty-five calendar days for a member either to deposit funds or obtain an approved loan from the credit union to cover each overdraft; limit the dollar amount of overdrafts the credit union will honor per member; and establish the fee and interest rate, if any, the credit union will charge members for honoring overdrafts.

(4) Maturity —

(i) In general. The maturity of a loan to a member may not exceed 15 years. Lines of credit are not subject to a statutory or regulatory maturity limit. Amortization of line of credit balances and the type and amount of security on any line of credit shall be as determined by contract between the Federal credit union and the member/borrower. In the case of a lending action that qualifies as a “new loan” under GAAP, the new loan's maturity is calculated from the new date of origin
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fed-g19.txt`
```
URL: https://www.federalreserve.gov/releases/g19/current/
RETRIEVED: 2026-12-03T16:54:30Z



 Federal Reserve Board - Consumer Credit - G.19

 Skip to main content

 An official website of the United States Government

Here's how you know
Official websites use .gov
A .gov website belongs to an official government organization in the United States.

Secure .gov websites use HTTPS
A lock () or https:// means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.

 Back to Home

 Board of Governors of the Federal Reserve System

 Stay Connected

 Federal Reserve Facebook Page

 Federal Reserve Instagram Page

 Federal Reserve YouTube Page

 Federal Reserve Flickr Page

 Federal Reserve LinkedIn Page

 Federal Reserve Threads Page

 Federal Reserve Twitter Page

 Subscribe to RSS

 Subscribe to Email

 Recent Postings

 Calendar

 Publications

 Site Map

 A-Z index

 Careers

 FAQs

 Videos

 Contact

 Search

 Submit Search Button

 Advanced

 Toggle Dropdown Menu

 Board of Governors of the Federal Reserve System

 The Federal Reserve, the central bank of the United States,
 provides the nation with a safe, flexible, and stable monetary and
 financial system.

 Main Menu Toggle Button

 Sections

 Search Toggle Button

 Search

 Search Submit Button
 Submit

 Home

 Data

 Consumer Credit - G.19

 Current Release

 Release Dates

 Revisions

 Historical Data

 Charts

 About

 Announcements

 Technical Q&As

 As announced on July 16, the Build Your Package function in the Data
 Download Program has been retired.

 On March 31, 2027, the preformatted data package
 feature in the Data Download Program (DDP) will be retired in
 preparation for the July 1, 2027, DDP page removal.
 Users can access data and expanded download options through the
 Federal Reserve Bank of St. Louis's
 Federal Reserve Economic Data (FRED). Learn more about the

 DDP and FRED partnership.

 The XML format is still available on Board statistical release pages
 for users who wish to manually download Board data from the Board's
 website.

 Current Release

 PDF
 Data Download
 FRED
 XML

Release Date*: November 6, 2026

September 2026 

Consumer credit increased at a seasonally adjusted annual rate of 4.2 percent during the third quarter. Revolving credit increased at an annual rate of 4.1 percent, while nonrevolving credit increased at an annual rate of 4.2 percent. In September, consumer credit increased at an annual rate of 6.4 percent. 

 Consumer Credit Outstanding 1

 Seasonally adjusted. Billions of dollars except as noted.

 2025
 2026

 2021
 2022
 2023
 2024
 2025
 Q3
 Q4
 Q1
 Q2
 Q3p
 Julr
 Augr
 Sepp

 Total percent change (annual rate)2
 5.7 
 7.7 
 2.7 
 2.0 
 2.2 
 2.3 
 2.1 
 2.6 
 3.1 
 4.2 
 4.1 
 1.9 
 6.4 

 Revolving 
 6.9 
 15.4 
 8.9 
 4.1 
 3.1 
 3.4 
 3.5 
 4.2 
 4.9 
 4.1 
 2.4 
 -4.4 
 14.5 

 Nonrevolving 3
 5.4 
 5.4 
 0.6 
 1.2 
 1.8 
 1.9 
 1.6 
 2.0 
 2.4 
 4.2 
 4.7 
 4.1 
 3.6 

 Total flow (annual rate)2,4
 237.8 
 345.7 
 129.8 
 98.0 
 107.2 
 113.7 
 107.4 
 130.4 
 157.3 
 214.6 
 211.6 
 98.3 
 334.1 

 Revolving 
 65.7 
 159.1 
 106.2 
 52.9 
 40.0 
 43.9 
 46.4 
 55.4 
 64.9 
 56.1 
 32.4 
 -59.6 
 195.6 

 Nonrevolving 3
 172.2 
 186.6 
 23.6 
 45.1 
 67.2 
 69.8 
 61.0 
 75.0 
 92.4 
 158.5 
 179.1 
 157.9 
 138.5 

 Total outstanding 
 4,512.7 
 4,858.4 
 4,988.2 
 4,947.2 
 5,098.8 
 5,072.0 
 5,098.8 
 5,131.4 
 5,170.8 
 5,224.4 
 5,188.4 
 5,196.6 
 5,224.4 

 Revol
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/cfpb-bnpl.txt`
```
URL: https://www.consumerfinance.gov/data-research/research-reports/consumer-use-of-buy-now-pay-later-and-other-unsecured-debt/
RETRIEVED: 2026-12-03T16:51:08Z



 Consumer Use of Buy Now, Pay Later and Other Unsecured Debt | Consumer Financial Protection Bureau

 Skip to main content

 An official website of the
 United States government

 (855) 411-2372

 Submit a Complaint

 Search

 Search

 Close

 Search

 Category:

 Office of Research Publication

 Consumer Use of Buy Now, Pay Later and Other Unsecured Debt

 JAN 13, 2025

 Buy Now, Pay Later (BNPL) loans, generally defined as zero-interest loans repaid in four or fewer installments (“pay-in-four” loans), have grown rapidly in the United States (U.S.) since 2019. Lenders have typically not reported BNPL loans to the nationwide consumer reporting companies. As a result, the loans have not appeared in credit records in large enough volumes for external observers to measure key statistics relevant to consumers in this market, including overall persistence in use, loan stacking across firms and total unsecured consumer debt balances. This study overcomes this data gap by using a matched sample of BNPL applications and originations for pay-in-four loans from six large BNPL firms (Affirm, Afterpay, Klarna, PayPal, Sezzle, and Zip) with their corresponding de-identified credit records.
Full report
Read the full report 

 Page last modified Jan. 13, 2025
 @

 04:26 PM EST

 Further reading

 Related reports

 Topics

 •
 Financial service providers

 •
 Office of Research Publication

 •
 Research

 Further reading

 Newsroom

 2025 HMDA Data on Mortgage Lending Now Available

 MAR 31, 2026

 CFPB Amends Wise Order for Remittance Practices

 MAY 15, 2025

 Events

 Nonbank Registration Technical Readiness Event

 SEP 30, 2024

 Nonbank Registration Technical Readiness Event

 OCT 09, 2024

 National Town Hall on Scams and Older Adults

 OCT 30, 2024

 View more


```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/volumes.json`
```
{
 "rows": [
  {
   "keyword": "buffett 90/10",
   "volume": 30,
   "volume_low": 30,
   "volume_high": 30,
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
   "keyword": "warren buffett 90/10 portfolio",
   "volume": 10,
   "volume_low": 10,
   "volume_high": 10,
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
   "keyword": "buffett 90 10 portfolio",
   "volume": 20,
   "volume_low": 20,
   "volume_high": 20,
   "kd": "0",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 6,
    "corroborates": true
   }
  },
  {
   "keyword": "what happens if your bank fails",
   "volume": 20,
   "volume_low": 20,
   "volume_high": 20,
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
   "keyword": "what happens to your money if your bank fails",
   "volume": 20,
   "volume_low": 20,
   "volume_high": 20,
   "kd": "0",
   "cpc": "0",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 6,
    "corroborates": true
   }
  },
  {
   "keyword": "is my money safe in the bank",
   "volume": 140,
   "volume_low": 140,
   "volume_high": 140,
   "kd": "23",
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
   "keyword": "fdic insurance limit",
   "volume": 12100,
   "volume_low": 12100,
   "volume_high": 12100,
   "kd": "56",
   "cpc": "0.96",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "united fidelity bank",
   "volume": 6600,
   "volume_low": 6600,
   "volume_high": 6600,
   "kd": "52",
   "cpc": "6.1",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "rent now pay later",
   "volume": 590,
   "volume_low": 590,
   "volume_high": 590,
   "kd": "46",
   "cpc": "4.59",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "flex rent",
   "volume": 33100,
   "volume_low": 33100,
   "volume_high": 33100,
   "kd": "38",
   "cpc": "5.65",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "livble",
   "volume": 5400,
   "volume_low": 5400,
   "volume_high": 5400,
   "kd": "33",
   "cpc": "3.86",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "pay rent in installments",
   "volume": 1600,
   "volume_low": 1600,
   "volume_high": 1600,
   "kd": "21",
   "cpc": "3.92",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/serp.json`
```
{
 "rows": [
  {
   "keyword": "what happens if your bank fails",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "www.sewkis.com",
    "www.anthemeap.com",
    "www.providentfc.com",
    "finance.yahoo.com",
    "www.americanhartfordgold.com",
    "www.mybanktracker.com",
    "www.cnbc.com",
    "www.bloomberg.com",
    "www.jdsupra.com"
   ],
   "major_domains": [
    "www.bloomberg.com"
   ],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9,
    "people_also_ask": 1
   },
   "paa": [
    "Can banks take your money if they fail?",
    "Is it safe to keep over $250,000 in one bank account?",
    "How long does a bank have to fix a mistake?",
    "What causes a bank to fail?",
    "Do you lose all your money if a bank fails?",
    "What is the $3000 bank rule?"
   ],
   "related_searches": [],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "1/10 major platforms (www.bloomberg.com); AI Overview present",
   "se_results_count": 73
  },
  {
   "keyword": "rent now pay later",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "www.connectcre.com",
    "www.kvue.com",
    "moneywise.com",
    "www.wjtv.com",
    "www.f6s.com",
    "www.wpri.com"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 8,
    "people_also_ask": 1,
    "video": 1
   },
   "paa": [
    "Is it legal to pay rent in advance?",
    "What salary do I need to afford $1500 rent?",
    "What is the 2% rule for rentals?",
    "Is there an Afterpay for rent?",
    "Can I use Zelle to collect rent?",
    "Can I use Afterpay for flex rent?"
   ],
   "related_searches": [],
   "recommended_shape": "text page with a how-to / step structure \u2014 video results present",
   "evidence": "AI Overview present",
   "se_results_count": 63
  },
  {
   "keyword": "buffett 90/10 portfolio",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "beanstox.com",
    "in.pinterest.com",
    "winchellhouse.com",
    "www.awesomefintech.com",
    "www.newtraderu.com",
    "economictimes.indiatimes.com"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "images": 1,
    "organic": 7,
    "people_also_ask": 1,
    "video": 1
   },
   "paa": [
    "What is the 60/40 portfolio rule?",
    "Who is Warren Buffett?",
    "What are the latest news and updates about Berkshire Hathaway stock?",
    "What if you invested $1000 in Berkshire Hathaway 20 years ago?",
    "What if I invested $10,000 in Nvidia 10 years ago?",
    "What percentage of Americans have $300,000 in the stock market?"
   ],
   "related_searches": [],
   "recommended_shape": "text page with a how-to / step structure \u2014 video results present",
   "evidence": "AI Overview present",
   "se_results_count": 94
  }
 ],
 "cost": "DataForSEO: 3 calls, $0.00645 of $2.00 budget"
}
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/coverage-lookup.txt`
```
coverage_lookup: 3 candidate(s) vs 924 repo pages / 950 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1425 past-chart lines

### /guides/what-is-an-index-fund  — row - · create new content
keyword: Warren Buffett 90/10 plan index fund
reader question (new page intent): How does Buffett's 90/10 S&P 500 plan compare to 60/40 and target date funds?
lookup terms: index fund warren buffett v90.10   format cues: pricing release

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /guides/what-is-an-index-fund  [EXACT SLUG · in sitemap · src/data/guides.ts · topic match 0.4 on index fund]
    title: What Is an Index Fund and How Does It Work?
    desc:  What is an index fund? Learn how index funds work, what they cost, how they differ from ETFs and mutual funds, and how to start investing.
- /roundup/best-index-funds  [PARENT PAGE · in sitemap · src/data/roundups.ts · topic match 0.4 on index fund · same format: pricing]
    title: Best Index Funds to Invest In (2026): 8 Ranked by Cost
    desc:  8 best index funds to invest in for 2026, ranked by expense ratio: 0.00% (FZROX) to 0.03% (VOO), plus coverage and minimums for long-term investors.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-10-29-trend-lane-c.md [table] | Preparation check | ✅ Passed | reports/mindmap-pass/2026-10-29-trend-lane-c.serp.json, .volumes.json, .autocomplete.index-investment-funds.csv; reviewer verdicts below |
- 2026-10-29-trend-lane-c.md [exclusions] - /guides/index-investment-funds ("index investment funds" 74,000/mo KD 37, measured): DROP. /roundup/best-index-funds, /guides/what-is-an-index-fund, /compare/index-fund-vs-etf, /investing/sp500-calculator serve it. SER
- 2026-11-04-podcast.md [table] | Lens 1 direct intent (podcast: How to Money 'capital gains harvesting', Ready For Retirement brokerage episode). 'tax loss harvesting' 12,100/mo KD 53 CPC $3.93 (SEMRUSH us 2026-11-04, measured); 'tax loss harvesting r
- 2026-11-23-comparison.md [table] | Lens 1 direct intent (brief candidate). 'bonds vs bond funds': 480/mo KD 6 (DataForSEO 2026-11-23, us). lookup: no same-intent page; Closest existing: /compare/stocks-vs-bonds (asset-class question), /compare/i-bonds-v
- 2026-11-25-search-gap.md [table] | Direct intent (6 search events from /investing/, one visitor refining one question). Cluster: dividend stock vs S&P 500 index stock; members 'dividend stocks vs s&p 500', 'dividend stock vs index fund', 'are dividend s
- 2026-11-25-search-gap.md [table] | The asker was on /investing/ (investment calculator) when the search returned zero results, and no page on the site links a dividend-vs-index answer from it; its body already mentions index funds and dividend-paying fu
Commits naming the topic: none
Same run overlap: none

### /guides/what-happens-when-your-bank-fails  — row - · create new content
keyword: bank failure what happens to my money; FDIC insurance limit; United Fidelity Bank failure
reader question (new page intent): What happens to my money if my bank fails?
lookup terms: happen bank fail failure money fdic insurance united fidelity   format cues: limits

Possible existing homes: none found in the repo page data, the search index or the sitemaps.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-04-podcast.md [table] | Lens 1 direct in
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/evidence/rent-now-pay-later/rent_split_cost.py`
```
#!/usr/bin/env python3
"""Effective annualized cost of splitting rent. Fee inputs are as reported by NCLC (comments dated 2026, quoting Flex and Livble pages);
simple-interest annualization: fees / deferred_amount * 365 / days_deferred. Credit-card comparator uses a stated APR assumption."""
import json, sys
def apr(fee, deferred, days): return fee / deferred * 365 / days * 100
def flex(rent, defer, days, card=False):
    f = 5.99 + 0.005 * rent + 0.03 * defer + (0.025 * rent if card else 0)
    return f
out = {"inputs": {"flex_fees": "5.99 subscription + 0.5% processing on full rent + 3% split fee on deferred portion (NCLC, 2026)",
                  "livble_fees": "$30 split on day 1, $35 day 2-3, $40 day 4+ (NCLC, 2026)", "cc_apr_assumption": 21.0}, "cases": []}
for rent, defer, days in ((1400, 700, 27), (1400, 700, 14), (2000, 1000, 27), (840, 420, 14), (1500, 750, 14)):
    f = flex(rent, defer, days)
    out["cases"].append({"product": "Flex", "rent": rent, "deferred": defer, "days": days, "fees": round(f, 2), "apr_pct": round(apr(f, defer, days), 1),
        "credit_card_interest_same_deferral": round(defer * 0.21 * days / 365, 2)})
for rent, defer, days, fee in ((1500, 750, 14, 30), (1500, 750, 14, 35), (1500, 750, 14, 40), (1500, 750, 27, 30)):
    out["cases"].append({"product": "Livble", "rent": rent, "deferred": defer, "days": days, "fees": fee, "apr_pct": round(apr(fee, defer, days), 1),
        "credit_card_interest_same_deferral": round(defer * 0.21 * days / 365, 2)})
aprs = [c["apr_pct"] for c in out["cases"]]
out["apr_range_pct"] = {"min": min(aprs), "max": max(aprs)}
# Annual cost if used every month
f = flex(1400, 700, 27); out["annual_if_monthly"] = {"flex_1400_rent_split_700": round(f * 12, 2), "livble_30_fee": 360, "livble_40_fee": 480}
json.dump(out, open(sys.argv[1], "w"), indent=1)
for c in out["cases"]: print(c)
print(out["annual_if_monthly"])

```
### `reports/mindmap-pass/2026-12-03-xtrends-run/evidence/rent-now-pay-later/rent_output.json`
```
{
 "inputs": {
  "flex_fees": "5.99 subscription + 0.5% processing on full rent + 3% split fee on deferred portion (NCLC, 2026)",
  "livble_fees": "$30 split on day 1, $35 day 2-3, $40 day 4+ (NCLC, 2026)",
  "cc_apr_assumption": 21.0
 },
 "cases": [
  {
   "product": "Flex",
   "rent": 1400,
   "deferred": 700,
   "days": 27,
   "fees": 33.99,
   "apr_pct": 65.6,
   "credit_card_interest_same_deferral": 10.87
  },
  {
   "product": "Flex",
   "rent": 1400,
   "deferred": 700,
   "days": 14,
   "fees": 33.99,
   "apr_pct": 126.6,
   "credit_card_interest_same_deferral": 5.64
  },
  {
   "product": "Flex",
   "rent": 2000,
   "deferred": 1000,
   "days": 27,
   "fees": 45.99,
   "apr_pct": 62.2,
   "credit_card_interest_same_deferral": 15.53
  },
  {
   "product": "Flex",
   "rent": 840,
   "deferred": 420,
   "days": 14,
   "fees": 22.79,
   "apr_pct": 141.5,
   "credit_card_interest_same_deferral": 3.38
  },
  {
   "product": "Flex",
   "rent": 1500,
   "deferred": 750,
   "days": 14,
   "fees": 35.99,
   "apr_pct": 125.1,
   "credit_card_interest_same_deferral": 6.04
  },
  {
   "product": "Livble",
   "rent": 1500,
   "deferred": 750,
   "days": 14,
   "fees": 30,
   "apr_pct": 104.3,
   "credit_card_interest_same_deferral": 6.04
  },
  {
   "product": "Livble",
   "rent": 1500,
   "deferred": 750,
   "days": 14,
   "fees": 35,
   "apr_pct": 121.7,
   "credit_card_interest_same_deferral": 6.04
  },
  {
   "product": "Livble",
   "rent": 1500,
   "deferred": 750,
   "days": 14,
   "fees": 40,
   "apr_pct": 139.0,
   "credit_card_interest_same_deferral": 6.04
  },
  {
   "product": "Livble",
   "rent": 1500,
   "deferred": 750,
   "days": 27,
   "fees": 30,
   "apr_pct": 54.1,
   "credit_card_interest_same_deferral": 11.65
  }
 ],
 "apr_range_pct": {
  "min": 54.1,
  "max": 141.5
 },
 "annual_if_monthly": {
  "flex_1400_rent_split_700": 407.88,
  "livble_30_fee": 360,
  "livble_40_fee": 480
 }
}
```

# BINDING WRITER CONSTRAINTS (added by the WRITE stage; these override anything above that conflicts, including the Working Answer and any matched client records)

- Do NOT use any "Matched First-Party Client, Owned-App & Operator Experience Records" above. No client, practice, app or founder-group reference appears on this page. The only first-party attribution is our own calculation, written as: "At The Modern Wallet, we ..." for the first company-"we" claim, then "In our internal cost analysis / modeling, we [specific action] using [sourced inputs] and found [result]", with the method and assumptions stated right beside the finding so a reader can check them.
- No "tested", "we tested", "Tested 2026", "how we tested", testing schema or measured-score wording anywhere. Evidence basis is reported (named primary sources) plus our own calculation or modeling.
- Anything not in this prompt (its fact list, evidence packet, captured source excerpts and the CLOSED FACT LIST below) you do not know. Never invent a price, limit, date, percentage, quote or URL. Do not cite AP (Associated Press); it was unreachable and nothing from it is a fact here.
- Link only URLs on the allowed-URL list or real internal routes named in this prompt. Link the first mention of every organisation (FDIC, NPR, NCLC, Flex, Livble, RealPage, Federal Reserve, NCUA rule text on eCFR, Berkshire Hathaway) to its allowed URL. No raw HTML. No em-dashes. Headings in Title Case. Educational tone only, no personalized financial advice. Disclaimers go last.

## Page-specific constraints for /guides/rent-now-pay-later/ (reviewer findings F1 and F2 are binding)
- Section 1 heading is exactly "What Rent Now Pay Later Really Costs". Sentence 1 answers: rent-splitting apps like Flex and Livble are expensive short-term credit. Surface the sharpest verified numbers in paragraph 1 and put the cost table and original-analysis attribution in the top half.
- CLOSED FACT LIST (state only these; anything else is unknown):
  1. Fees as reported by the National Consumer Law Center (NCLC) (link the two NCLC PDFs on the allowed list; NCLC comments to the FDIC on Flex's deposit-insurance and bank-charter application dated November 13, 2026, and NCLC's October 2026 "What States Can Do to Protect Tenants from Rent-Splitting Loans"). Flex's own site returned an error to our check (HTTP 403), so Flex fees are NCLC-reported, not verified on Flex's site; say so and tell readers to confirm current fees in the app. Flex fees per NCLC: $5.99 subscription, 0.5% processing fee on the entire rent, 3% split fee on the portion deferred, 2.5% surcharge for paying with a credit card; NCLC says Flex's fees recently changed and are found in the fine print, no APR is disclosed, and NCLC puts the effective APR at about 60%. Flex's example: $1,400 rent, one payment of $712.99 due October 1 and another of $721.00 due October 28, so deferring $700 until the 28th costs $33.99. NCLC's slider example: $2,000 rent, first payment $1,015.99 and second $1,030.00, monthly fees $45.99 (no card). NCLC: the 0.5% and 3% fees alone could add up to $100 or more a month if Flex expands to other payments. (Do not state any "98% APR" figure; no source supports it.)
  2. Livble per NCLC: lets renters split rent into up to four payments; RealPage bought Livble in July 2025 and announced Livble would be integrated into its nationwide rental management platform (link RealPage at https://www.realpage.com/); Livble works through landlords' online payment platforms, shown as an option next to ACH or card. Livble charges $30 if you split on the first day of the month, $35 on the second or third day, $40 on the fourth day or later, plus a $15 late fee for overdue installments. NCLC's illustration: $1,500 rent split into two $750 payments two weeks apart: $30 finance charge is over 104% APR and $40 is over 139% APR. Link Livble at https://www.livble.com/.
  3. NCLC general: rent-splitting companies include Flex, Esusu, Split Pay, Qira and Livble; NCLC warns these loans can lead to a cycle of debt, reborrowing and multiplying fees; paying the rest of rent later in the month can leave tenants short for next month's rent; if a company fails to pay rent a tenant can face eviction threats; arbitration clauses and class action waivers can limit remedies; overdraft or NSF fees can follow if the account is short when the app debits. NCLC suggests states require landlords to accept rent in two installments free, change the due date free on request, and allow a grace period before late fees.
  4. Our calculation (evidence packet and output.json, cite exactly; method: annualized cost = fees / deferred amount x 365 / days deferred, simple interest, no compounding; Flex fees = $5.99 + 0.5% of full rent + 3% of the deferred portion, no card surcharge; card interest = deferred amount x 21% x days / 365, where 21% is an assumed APR consistent with the Federal Reserve G.19 release, which lists about 21% for all credit card accounts). Nine cases, each paired with its own card interest:
     Flex, rent $1,400, deferred $700, 27 days: fees $33.99, 65.6% annualized, card interest $10.87.
     Flex, rent $1,400, deferred $700, 14 days: fees $33.99, 126.6%, card $5.64.
     Flex, rent $2,000, deferred $1,000, 27 days: fees $45.99, 62.2%, card $15.53.
     Flex, rent $840, deferred $420, 14 days: fees $22.79, 141.5%, card $3.38.
     Flex, rent $1,500, deferred $750, 14 days: fees $35.99, 125.1%, card $6.04.
     Livble, rent $1,500, deferred $750, 14 days, split day 1: fee $30, 104.3%, card $6.04.
     Livble, rent $1,500, deferred $750, 14 days, split day 2 or 3: fee $35, 121.7%, card $6.04.
     Livble, rent $1,500, deferred $750, 14 days, split day 4 or later: fee $40, 139.0%, card $6.04.
     Livble, rent $1,500, deferred $750, 27 days, split day 1: fee $30, 54.1%, card $11.65.
     RANGE: across these nine cases the annualized cost runs from 54.1% to 141.5% (say "about 54% to 142%"; the takeaway may say "roughly 50% to 140%"). Every case costs more than card interest on the same deferral. Our Flex $2,000 case (62.2%) is in line with NCLC's "about 60%", and our Livble figures match NCLC's 104% and 139%. Used every month, the fees add up: Flex $1,400 rent with $700 deferred 27 days is $33.99 x 12 = $407.88 a year; Livble at $30 is $360 and at $40 is $480 a year.
  5. Credit union payday alternative loans (PALs), rule text only (source: 12 CFR 701.21, link the eCFR URL): PALs I let a federal credit union charge an interest rate 1000 basis points (10 percentage points) above the maximum rate the NCUA Board sets under the rule; principal at least $200 and no more than $1,000; minimum maturity one month and maximum six months; fully amortizing; no rollovers; borrower must be a member for at least one month; application fee must reflect actual processing cost and never exceed $20; a credit union may make no more than three PALs in a rolling six months and only one at a time. PALs II: principal up to $2,000, maturity one to 12 months, application fee never above $20. Because the minimum maturity is one month, a PAL cannot cover a 14-day gap and a membership requirement means you cannot join and borrow the same week. We have not saved a current Board rate ceiling, so DO NOT state any PAL APR, ceiling number, or PAL dollar-interest figure and do not include a PAL interest column; describe PALs by the rule text only.
  6. Federal Reserve G.19 consumer credit release (link the URL): average interest rate on credit card plans for all accounts about 21% (21.19 in the latest column) and about 22% for accounts assessed interest. Say 21% is our assumption for the comparison.
  7. CFPB research report "Consumer Use of Buy Now, Pay Later and Other Unsecured Debt" is on file; you may link it as a related source but state no figure from it.
- Required sections (Title Case): "What Rent Now Pay Later Really Costs"; "How Flex Charges for Splitting Rent"; "How Livble Charges and Why RealPage Matters"; "Our Cost Table: Rent Size, Days Deferred and Annualized Cost" (one table of the nine cases with columns Product, Rent, Deferred, Days, Fees, Annualized cost, Card interest on same deferral; assumptions listed under the table: simple interest, 21% card APR, NCLC-reported fees, no compounding); "Cheaper Ways to Cover Rent Until Payday" (table: Option / What it costs / Speed / The catch; rows: ask the landlord for a later due date or two installments (no fee stated by any source: say cost depends on your lease, ask first), credit union PAL (rule-text details only, cannot cover a 14-day gap), credit card (assumed 21% APR, $10.87 on the Flex $700/27-day case and $6.04 on the $750/14-day case), and the Flex/Livble split itself for comparison); "When a Split Can Still Cost Less Than the Late Fee" (counterexample: if your lease's late fee, or the risk of a notice, is larger than the split fee (Livble's $30 to $40, Flex's $33.99 on $1,400 rent) the split can cost less for that one month; compare with your own lease numbers; do NOT invent a late-fee amount; repeated monthly use signals a budget gap and the fees compound into the annual figures above). Include "Who this is not for" and "What would change our answer" (Flex or Livble changing fees; a landlord late fee or notice risk larger than the split fee; a landlord agreeing to a later due date).
- Internal links, first mention only: /guides/buy-now-pay-later-risks/ (anchor "buy now pay later risks"), /guides/payday-loan-calculator-explained/ (anchor "how short-term loan costs are calculated"), /guides/how-much-should-i-spend-on-rent/ (anchor "how much to spend on rent"). relatedLinks: those three.
- Takeaway: rent-splitting apps charge flat fees that work out to about 54% to 142% annualized in our modeling of nine cases, each above card interest on the same deferral, so use one only when the late fee or the risk of a notice is larger than the split fee and you cannot move the due date or borrow cheaper; otherwise ask the landlord first. Applies to U.S. renters with a short one-off gap; monthly use signals a budget gap. Based on our internal cost analysis using NCLC-reported fees. Changes if Flex or Livble change fees.
- FAQs (sentence-case questions, direct answer first, only sourced facts): How does rent now pay later work? ; Is rent now pay later worth it? ; What does Flex cost? ; What does Livble cost? ; Is there a cheaper way to pay rent late? (landlord, then card/credit union by rule text). Do NOT answer any "Is there an Afterpay for rent?" or "Can I use Afterpay for Flex?" question (no source). Do not state "no credit check" claims.
- ctaButton: use the site CTA text from the voice sample. reviewerNote: a fresh 2-sentence Publisher's Take per the section above.
