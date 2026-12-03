# Approved Page Assignment: `/guides/what-happens-when-your-bank-fails/` (`what-happens-when-your-bank-fails`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** What Happens to Your Money When a Bank Fails
- **Page Type / Format / Medium:** guide | article | structured guide with comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What happens to my money if my bank fails, and how much is protected? [PAA 4/6 on-topic (can banks take your money, over $250,000, causes, lose all your money); 2/6 off-topic: bank mistake deadline, $3000 bank rule; ac 6/16 question completions on-topic: what happens to your money if a bank fails, what happens if an fdic insured bank fails]
- **Working Answer (Col 11):** If your bank is FDIC-insured, your deposits are protected up to $250,000 per depositor, per bank, per ownership category, and in most failures (as with United Fidelity on Nov 27, 2026) another bank assumes the accounts so debit cards, checks and branches keep working; only balances above the limit are at risk. Shape: mechanism plus figure.
- **Answer Placement (Col 12):** section 1: "What Happens to Your Money When a Bank Fails"

## Demand & Differentiation Context
- **Problem / Gap:** News-driven plus evergreen: the OCC closed United Fidelity Bank, fsb (Evansville, IN; about $5.9B assets, $5.4B deposits) on Nov 27, 2026; First-Citizens Bank & Trust assumed substantially all deposits (FDIC press release). SEMRUSH us 2026-12-03: 'fdic insurance limit' 12,100/mo KD 56; 'united fidelity bank' 6,600/mo KD 52; 'bank failure' 2,400/mo KD 60; 'is my money safe in the bank' 140/mo KD 23; 'what happens if your bank fails' 20/mo KD 0 (head phrase small; family is large). lookup: no existing page in repo, sitemap or redirects; /guides/buy-now-pay-later-risks and savings pages are different reader goals. Site has no bank-failure or FDIC page.
- **Keyword Evidence:** "SEMRUSH us 2026-12-03 (KEYWORD_PROVIDERS=semrush,dataforseo): primary 'what happens if your bank fails' 20/mo KD 0; 'what happens to your money if your bank fails' 20/mo; supporting 'fdic insurance limit' 12,100/mo KD 56, 'united fidelity bank' 6,600/mo KD 52, 'bank failure' 2,400/mo KD 60, 'is my money safe in the bank' 140/mo KD 23. Autocomplete corroborated. Fresh-trend rule: head-phrase volume does not veto. Raw file research/volumes.json."
- **Why New Page / Angle:** coverage_lookup.py 2026-12-03: no existing page in repo (924 pages), sitemap (950 routes), redirects or past charts for this intent; checked commits naming the topic: none; closest /guides/how-much-emergency-fund/ and /roundup/best-high-yield-savings-accounts/ are savings-choice pages, not failure mechanics. Independent duplicate review is the CHART-REVIEW stage.
- **Intent-Based Our Takeaway:** "Planned takeaway: if every dollar sits at an FDIC-insured bank and each ownership category stays at or under $250,000, a failure like United Fidelity's changes your bank's name, not your balance; money above the limit is the only exposure. Applies to US deposit accounts, not investments, crypto or app balances not held at an insured bank. Based on our internal modeling of six account setups. Would change if the FDIC changes the limit or the bank is not FDIC-insured."

## Eligible Internal & Testing Evidence Pool for Page Type `regulated-legal-or-financial` (Unranked — Choose Best Option or Combine Multiple)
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
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/what-happens-when-your-bank-fails/" --note "<fresh 2-sentence quote>"`.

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

## Approved Section Outline
1. **What Happens to Your Money When a Bank Fails** — Direct answer: insured up to $250,000 per depositor, per bank, per ownership category; most failures are a purchase-and-assumption with accounts moving automatically; top-half original analysis block with worked coverage cases.
2. **The United Fidelity Bank Failure, Step by Step** — Nov 27, 2026 closure facts from the FDIC release: OCC closed, FDIC receiver, First Citizens assumed substantially all deposits, 22 branches, weekend access, $5.9B assets, $5.4B deposits, $1.83B Deposit Insurance Fund cost, NPR context.
3. **How Much of Your Money Is FDIC Insured** — Ownership-category table (single, joint, retirement, trust) and our six computed worked cases including the over-limit and two-bank cases.
4. **What Happens to Checks, Direct Deposits, Loans and Safe Deposit Boxes** — Situation table split by assumption versus payoff with FDIC wording on checks, direct deposit, loan payments, safe deposit boxes and interest.
5. **What Happens to Money Above the Limit** — Uninsured depositors become receivership claimants; FDIC says recovery depends on asset sales; no promise of timing.
6. **What to Check This Week** — Verify FDIC insurance with BankFind, run EDIE on own accounts, keep balances by ownership category, do not move money in panic; concrete next action.

## Approved Internal Outbound Links
- {"source": "/guides/what-happens-when-your-bank-fails/", "target": "/guides/how-much-emergency-fund/", "section": "What to Check This Week", "anchor": "how much emergency fund you need", "purpose": "reader sizing cash after checking coverage", "inspection": {"path": "src/data/guides.ts", "sha256": "71a14545291f60f93c15798647ac99c44e54d78355f1a99931062816493b5164"}}
- {"source": "/guides/what-happens-when-your-bank-fails/", "target": "/roundup/best-high-yield-savings-accounts/", "section": "How Much of Your Money Is FDIC Insured", "anchor": "best high-yield savings accounts", "purpose": "reader looking for FDIC-insured accounts", "inspection": {"path": "src/data/roundups.ts", "sha256": "fd107a6b9ea7de218c0669fdd4d638e41dfedc8e67ea07073fcca874cc95d77e"}}
- {"source": "/guides/what-happens-when-your-bank-fails/", "target": "/compare/credit-union-vs-bank/", "section": "What to Check This Week", "anchor": "credit union vs bank", "purpose": "reader weighing credit union (NCUA) insurance", "inspection": {"path": "src/data/comparisons.ts", "sha256": "aba37e69eec50dba8c9b7eb1cef03f0ea0359db17a3f42e43dc401ccba0fb09c"}}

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
  "route": "/guides/what-happens-when-your-bank-fails/",
  "readerQuestion": "What happens to my money if my bank fails, and how much is protected? [PAA 4/6 on-topic (can banks take your money, over $250,000, causes, lose all your money); 2/6 off-topic: bank mistake deadline, $3000 bank rule; ac 6/16 question completions on-topic: what happens to your money if a bank fails, what happens if an fdic insured bank fails]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/approval-manifest.json",
      "sha256": "2d6d9d3b4f7ff0d69ef4ec0adf931dd4fa6f214c0aea0811c691e5b01e24da3c"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/chart-review.json",
      "sha256": "feecc6a49010f3a4467c7301a670d74f1a11ec68459c71e9db709dc7a238d8ed"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "structured guide with comparison table",
    "placement": "Opening answer in section 1; United Fidelity timeline in section 2; coverage table with worked examples in section 3; situation table in section 4",
    "reason": "Readers have one of a finite set of situations (account type, check, loan, safe deposit box) and a finite set of ownership categories; tables let them find theirs. FDIC's own EDIE estimator handles personalized totals, so we link it instead of rebuilding it.",
    "readerInputs": [
      "Balance",
      "Ownership category",
      "Number of banks"
    ],
    "interaction": {
      "decision": "not-useful",
      "reason": "The FDIC's official Electronic Deposit Insurance Estimator already takes the reader's own accounts; our finite worked examples answer the common cases without a widget."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static tables answer faster; no sequence or changing values that motion would explain."
    }
  },
  "basis": "calculated",
  "decisionGap": "Readers who just saw the United Fidelity Bank news cannot tell from the news whether their own balance is protected, because the answer depends on ownership category, number of banks and joint ownership.",
  "finding": "Under the FDIC standard of $250,000 per depositor, per insured bank, per ownership category, our six worked cases show the over-limit exposure: $400,000 in one single account leaves $150,000 uninsured; checking $180,000 plus savings $120,000 (both single, same bank) leaves $50,000 uninsured; a joint account of two equal owners is fully insured at $500,000 and leaves $100,000 uninsured at $600,000; single $250,000 plus joint $500,000 plus IRA $250,000 at one bank is fully insured at $1,000,000; and $400,000 split across two insured banks is fully insured. In the United Fidelity Bank failure on November 27, 2026, First-Citizens Bank & Trust assumed substantially all deposits, so depositors kept their funds and deposit insurance coverage.",
  "conditions": "US deposit accounts at an FDIC-insured bank only; joint accounts assume two co-owners with equal shares who each have no other joint accounts at that bank; trust coverage stated only as the EDIE rule (per owner, per bank, up to $250,000 per beneficiary, maximum $1,250,000 for five or more beneficiaries as of April 1, 2024); the FDIC 'When a Bank Fails' facts page is dated July 28, 2014 and the Payment to Depositors page July 27, 2010, so those are used for process facts and checked against the 2026 press release; the FDIC Understanding Deposit Insurance page was last updated April 1, 2024.",
  "whatWouldChange": "The FDIC changing the standard limit or ownership-category rules; a bank that is not FDIC-insured; balances held in non-deposit products (stocks, bonds, mutual funds, annuities, crypto, safe deposit box contents) or at a fintech app that is not itself an insured bank.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/what-happens-when-your-bank-fails/cases.json",
    "sha256": "1e1a378012898932609a8f5e9c620a40686fbf8d18982f57c0e38c395894610f"
  },
  "caseDecisions": "Reviewed the retrieved catalog candidates. None is a documented, relevant observation for this reader decision, so no client or fleet record is used and no client is named; the page rests on cited primary sources and our own calculation.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-ufb-press.txt",
      "sha256": "a5977c051f714c59a7e03e966b05f97fd521f3662239e05e036f941701f55315"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-when-bank-fails.txt",
      "sha256": "0b213385da3e29ea17778175fe63e4a044e094e6a1fc75a1789e4a0dfcd36f15"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-payment.txt",
      "sha256": "f991085ff89c3abfd84086c49b061c69a199ee8db8dc20f1567a4a0004cdb304"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-insurance.txt",
      "sha256": "fcba83a8b8a57c99c40eead57e7595fd5df8fe6307109054ada676ccdd66d892"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-your-insured-deposits.txt",
      "sha256": "40472ffd4909a797bb3ae70b2b31548db5275068dbf496689cc5f7aba754553c"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-edie.txt",
      "sha256": "ada88ba9929ad830f53100c66d4890c31260caf9a94405a83fcebc52327ea93f"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/npr-ufb.txt",
      "sha256": "5d393dcad6fe65e4ab378c3a38b0da93e261b296d4b4ca47185104783b61f6ae"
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
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/what-happens-when-your-bank-fails/coverage_examples.py",
      "sha256": "26245d8044540e228aaa93d067c1e67645211957ac8142851d877df44cf5e7e3"
    },
    {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/what-happens-when-your-bank-fails/coverage_output.json",
      "sha256": "185acb4a790d9d8da874a9c23f9f4110e36ea87da101cd79662b86d67871a325"
    }
  ],
  "method": "Insured amount per case = sum over ownership categories of min(balance in that category, $250,000 per owner), with joint balances split equally between two owners; uninsured = total minus insured.",
  "units": "USD",
  "limitations": "Simplified equal-share joint assumption; ignores trust and business categories beyond the EDIE trust rule; does not model the timing or amount of any recovery on uninsured balances; the FDIC's EDIE tool, not this page, determines a person's actual coverage.",
  "counterexample": "Two single accounts at the same bank are added together, so $300,000 in checking plus savings leaves $50,000 uninsured; moving $50,000 to a different insured bank or a different ownership category flips the result to fully insured.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/what-happens-when-your-bank-fails/coverage_examples.py",
      "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/what-happens-when-your-bank-fails/coverage_output.json"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/what-happens-when-your-bank-fails/coverage_examples.py",
      "sha256": "26245d8044540e228aaa93d067c1e67645211957ac8142851d877df44cf5e7e3"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-ufb-press.txt",
        "sha256": "a5977c051f714c59a7e03e966b05f97fd521f3662239e05e036f941701f55315"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-when-bank-fails.txt",
        "sha256": "0b213385da3e29ea17778175fe63e4a044e094e6a1fc75a1789e4a0dfcd36f15"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-payment.txt",
        "sha256": "f991085ff89c3abfd84086c49b061c69a199ee8db8dc20f1567a4a0004cdb304"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-insurance.txt",
        "sha256": "fcba83a8b8a57c99c40eead57e7595fd5df8fe6307109054ada676ccdd66d892"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-your-insured-deposits.txt",
        "sha256": "40472ffd4909a797bb3ae70b2b31548db5275068dbf496689cc5f7aba754553c"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-edie.txt",
        "sha256": "ada88ba9929ad830f53100c66d4890c31260caf9a94405a83fcebc52327ea93f"
      },
      {
        "path": "reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/npr-ufb.txt",
        "sha256": "5d393dcad6fe65e4ab378c3a38b0da93e261b296d4b4ca47185104783b61f6ae"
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
      "path": "reports/mindmap-pass/2026-12-03-xtrends-run/evidence/what-happens-when-your-bank-fails/coverage_output.json",
      "sha256": "185acb4a790d9d8da874a9c23f9f4110e36ea87da101cd79662b86d67871a325"
    }
  },
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Our own coverage arithmetic on FDIC-published rules for six account setups; reported facts about the United Fidelity Bank failure come from the FDIC press release and NPR (syndicated by St. Louis Public Radio, STLPR); educational only, not personal advice.",
    "publicMethod": "Each worked case lists the account setup, ownership category and the equal-share joint assumption beside the table; readers can run their own accounts through the FDIC's EDIE tool.",
    "placement": "Top-half original analysis block (worked cases table) and the takeaway."
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "limit": 250000,
  "cases": [
    {
      "case": "One single-owner account, $400,000",
      "category": "Single accounts",
      "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
      "total": 400000,
      "insured": 250000,
      "uninsured": 150000
    },
    {
      "case": "Checking $180,000 + savings $120,000, both single-owner, same bank (combined $300,000)",
      "category": "Single accounts",
      "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
      "total": 300000,
      "insured": 250000,
      "uninsured": 50000
    },
    {
      "case": "Joint account of two equal owners, $500,000",
      "category": "Joint accounts",
      "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
      "total": 500000,
      "insured": 500000,
      "uninsured": 0
    },
    {
      "case": "Joint account of two owners, $600,000",
      "category": "Joint accounts",
      "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
      "total": 600000,
      "insured": 500000,
      "uninsured": 100000
    },
    {
      "case": "Single $250,000 + joint (2 owners) $500,000 + IRA $250,000 at one bank",
      "category": "Single accounts, Joint accounts and Certain Retirement Accounts",
      "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
      "total": 1000000,
      "insured": 1000000,
      "uninsured": 0
    },
    {
      "case": "$400,000 split across two different insured banks (single-owner, $200,000 each)",
      "category": "Single accounts, at two different banks",
      "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
      "total": 400000,
      "insured": 400000,
      "uninsured": 0
    }
  ]
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-ufb-press.txt`
```
URL: https://www.fdic.gov/news/press-releases/2026/first-citizens-bank-trust-company-raleigh-north-carolina-assumes
RETRIEVED: 2026-12-03T16:51:08Z



 First-Citizens Bank & Trust Company, Raleigh, North Carolina Assumes Substantially All Deposits and Purchases Substantially All Assets of United Fidelity Bank, fsb, Evansville, Indiana | FDIC.gov

 Skip to main content

 An official website of the United States government

 Here’s how you know

 Here’s how you know

 Official websites use .gov

 A .gov website belongs to an official government organization in the United States.

 Secure .gov websites use HTTPS

 A lock (

 ) or https:// means you’ve safely connected to the .gov website. Share sensitive information only on official, secure websites.

 Cambiar a español

 Search FDIC.gov

 Search

 First-Citizens Bank & Trust Company, Raleigh, North Carolina Assumes Substantially All Deposits and Purchases Substantially All Assets of United Fidelity Bank, fsb, Evansville, Indiana

 November 27, 2026

 Share on Facebook

 Share on X

 Follow the FDIC on LinkedIn

 Share through email

 Print

 WASHINGTON—United Fidelity Bank, fsb, Evansville, Indiana (United Fidelity) was closed today by the Office of the Comptroller of the Currency, which appointed the Federal Deposit Insurance Corporation (FDIC) as receiver. The FDIC entered into an agreement with First-Citizens Bank & Trust Company, Raleigh, North Carolina (First Citizens) to assume substantially all deposits and purchase substantially all assets of United Fidelity.
Depositors of United Fidelity will become depositors of First Citizens, so customers do not need to change their banking relationship and will retain all of their funds and deposit insurance coverage. United Fidelity’s 22 branches in Indiana, Illinois, Florida, Colorado, and the U.S. Virgin Islands will reopen as branches of First Citizens during normal business hours on Saturday at locations that normally operate on Saturdays and on Monday at all other locations. This evening and over the weekend, depositors of United Fidelity can access their money by writing checks or using ATM or debit cards. Checks drawn on United Fidelity will continue to be processed and loan customers should continue to make their payments as usual.
Customers of United Fidelity should continue to use their existing branches until they receive notice from First Citizens that it has completed systems changes to allow First Citizens’ branch offices to process these accounts as well.
Customers with questions about the First Citizens acquisition of United Fidelity may call the FDIC toll-free at 1-866-431-1725. The FDIC’s Call Center will be open this evening until 8 p.m. Central Time (CT); on Saturday from 9:00 a.m. to 5:00 p.m. CT; on Sunday from noon to 4:00 p.m. CT; on Monday from 8:00 a.m. to 5:00 p.m. CT; and thereafter from 8:00 a.m. to 4:00 p.m. CT. Interested parties may also visit the FDIC’s website for further information.
As of September 30, 2026, United Fidelity had approximately $5.9 billion in total assets and $5.4 billion in total deposits.  The FDIC estimates that the cost to the Deposit Insurance Fund (DIF) related to the failure of United Fidelity will be $1.83 billion. 

 Contact(s)

 MediaRequests@fdic.gov

 Last Updated: November 27, 2026


```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-when-bank-fails.txt`
```
URL: https://www.fdic.gov/bank-failures/when-bank-fails-facts-depositors-creditors-and-borrowers
RETRIEVED: 2026-12-03T16:52:15Z



 When a Bank Fails - Facts for Depositors, Creditors, and Borrowers | FDIC.gov

 Skip to main content

 An official website of the United States government

 Here’s how you know

 Here’s how you know

 Official websites use .gov

 A .gov website belongs to an official government organization in the United States.

 Secure .gov websites use HTTPS

 A lock (

 ) or https:// means you’ve safely connected to the .gov website. Share sensitive information only on official, secure websites.

 Cambiar a español

 Search FDIC.gov

 Search

 Bank Failures

 When a Bank Fails - Facts for Depositors, Creditors, and Borrowers

 Share This:
Share on Facebook
Share on X
Follow the FDIC on LinkedIn
Share through email
Print

 The Federal Deposit Insurance Corporation is an independent federal agency created in 1933 to promote public confidence and stability in the nation's banking system.
Throughout its history, the FDIC has provided bank customers with prompt access to their insured deposits whenever an FDIC-insured bank or savings association has failed.
No depositor has ever lost a penny of insured deposits since the FDIC was created in 1933.
The FDIC official sign -- posted at every insured bank and savings association across the country -- is a symbol of confidence for Americans.

Customers know, when they see the FDIC sign, that they will get back all of their insured deposits in the unlikely event their insured bank or savings association should fail.
What is a bank failure?
A bank failure is the closing of a bank by a federal or state banking regulatory agency. Generally, a bank is closed when it is unable to meet its obligations to depositors and others. This brochure deals with the failure of "insured banks." The term "insured bank" means a bank insured by FDIC, including banks chartered by the federal government as well as most banks chartered by the state governments. An insured bank must display an official FDIC sign at each teller window.
What is FDIC's role in a bank failure?
In the event of a bank failure, the FDIC acts in two capacities. First, as the insurer of the bank's deposits, the FDIC pays insurance to the depositors up to the insurance limit. Second, the FDIC, as the "Receiver" of the failed bank, assumes the task of selling/collecting the assets of the failed bank and settling its debts, including claims for deposits in excess of the insured limit.
What is the purpose of FDIC deposit insurance?
The FDIC protects depositors' funds in the unlikely event of the financial failure of their bank or savings institution. FDIC deposit insurance covers the balance of each depositor's account, dollar-for-dollar, up to the insurance limit, including principal and any accrued interest through the date of the insured bank's closing.
What is the FDIC insurance amount?
The standard insurance amount is $250,000 per depositor, per insured bank, for each ownership category. This includes principal and accrued interest and applies to all depositors of an insured bank.
Deposits in separate branches of an insured bank are not separately insured. Deposits in one insured bank are insured separately from deposits in another insured bank.
Deposits maintained in different categories of legal ownership at the same bank can be separately insured. Therefore, it is possible to have deposits of more than $250,000 at one insured 
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-payment.txt`
```
URL: https://fdic.gov/bank-failures/payment-depositors
RETRIEVED: 2026-12-03T16:52:16Z



 Payment to Depositors | FDIC.gov

 Skip to main content

 An official website of the United States government

 Here’s how you know

 Here’s how you know

 Official websites use .gov

 A .gov website belongs to an official government organization in the United States.

 Secure .gov websites use HTTPS

 A lock (

 ) or https:// means you’ve safely connected to the .gov website. Share sensitive information only on official, secure websites.

 Cambiar a español

 Search FDIC.gov

 Search

 Bank Failures

 Payment to Depositors

 Share This:
Share on Facebook
Share on X
Follow the FDIC on LinkedIn
Share through email
Print

 How does the FDIC resolve a closed bank?
In the unlikely event of a bank failure, the FDIC acts quickly to protect insured depositors by arranging a sale to a healthy bank, or by paying depositors directly for their deposit accounts to the insured limit.
Purchase and Assumption Transaction. This is the preferred and most common method, under which a healthy bank assumes the insured deposits of the failed bank. Insured depositors of the failed bank immediately become depositors of the assuming bank and have access to their insured funds. The assuming bank may also purchase loans and other assets of the failed bank.
Deposit Payoff. When there is no open bank acquirer for the deposits, the FDIC will pay the depositor directly by check up to the insured balance in each account. Such payments usually begin within a few days after the bank closing.
When can I expect to receive my money?
Federal law requires the FDIC to make payments of insured deposits "as soon as possible" upon the failure of an insured institution. While every bank failure is unique, there are standard policies and procedures that the FDIC follows in making deposit insurance payments. It is the FDIC's goal to make deposit insurance payments within two business day of the failure of the insured institution.
Note: Some deposits that require supplemental documentation from the depositors, such as accounts linked to a formal written trust agreement, funds placed by a fiduciary on behalf of an owner such as a deposit broker or deposits placed by an administrator of an employee benefit plan may take a little longer. The timing of the completion of the deposit insurance determination is based solely on the depositor providing the documentation needed by the FDIC to determine insurance coverage.
What if the depositor placed money at the failed bank in the name of a trust?
In determining the insurance coverage for a deposit account opened in the name of a formal trust agreement, either revocable (commonly called a "living" or "family" trust) or an irrevocable trust, the FDIC may request the owner or trustee of the trust agreement to provide the FDIC a current copy of the trust document which the FDIC would review to confirm the applicable amount of deposit insurance coverage. The FDIC would review the trust agreement for the purpose of determining information such as the number of beneficiaries and, if applicable, the interests of each beneficiary. The owner or trustee of either a formal revocable trust or an informal trust deposit may be required to complete a declaration of testamentary trust statement.
For more information on the requirements for revocable living trust accounts or irrevocable trust accounts, see the FDIC’s brochure “Your Insured Deposits” which can be acces
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-insurance.txt`
```
URL: https://www.fdic.gov/resources/deposit-insurance/understanding-deposit-insurance
RETRIEVED: 2026-12-03T16:51:08Z



 Understanding Deposit Insurance | FDIC.gov

 Skip to main content

 An official website of the United States government

 Here’s how you know

 Here’s how you know

 Official websites use .gov

 A .gov website belongs to an official government organization in the United States.

 Secure .gov websites use HTTPS

 A lock (

 ) or https:// means you’ve safely connected to the .gov website. Share sensitive information only on official, secure websites.

 Cambiar a español

 Search FDIC.gov

 Search

 Deposit Insurance

 Understanding Deposit Insurance

 Share This:
Share on Facebook
Share on X
Follow the FDIC on LinkedIn
Share through email
Print

 Vea esta página en español

FDIC deposit insurance protects your money in deposit accounts at FDIC-insured banks in the event of a bank failure. Since the FDIC was founded in 1933, no depositor has lost a penny of FDIC-insured funds.
How FDIC Deposit Insurance Works
The FDIC helps maintain stability and public confidence in the U.S. financial system. One way we do this is by insuring deposits to at least $250,000 per depositor, per ownership category at each FDIC-insured bank.
The FDIC maintains the Deposit Insurance Fund (DIF), which:
Insures deposits and protects depositors of FDIC-insured banks and
Helps fund our resolution activities when banks fail.
The DIF is backed by the full faith and credit of the United States government, and it has two sources of funds:
Assessments (insurance premiums) that FDIC-insured institutions pay and
Interest earned on funds invested in U.S. government obligations. The FDIC buys Treasury notes, and the interest on those notes helps the DIF grow.
FDIC deposit insurance only covers deposits, and only if your bank is FDIC-insured.
Make sure your bank is FDIC-insured, using the BankFind Suite search tool.
How to Know If Your Account is Covered
FDIC insurance covers deposits in all types of accounts at FDIC-insured banks, but it does not cover non-deposit investment products, even those offered by FDIC-insured banks. Additionally, FDIC deposit insurance doesn’t cover default or bankruptcy of any non-FDIC-insured institution.

Covered
Money deposited at FDIC-insured banks in:

 Checking accounts

 Negotiable order of withdrawal (NOW) accounts

 Savings accounts

 Money market deposit accounts (MMDAs)

 Time deposits such as certificates of deposit (CDs)

 Cashier’s checks, money orders, and other official items issued by a bank

Not Covered

 Stock investments

 Bond investments

 Mutual funds

 Annuities

 Life insurance policies

 Safe deposit boxes or their contents

 U.S. Treasury bills, bonds, or notes

 Municipal securities

 Crypto assets

 Understanding Your Coverage Limits
FDIC deposit insurance covers $250,000 per depositor, per FDIC-insured bank, for each account ownership category.
Ownership categories include:
Single Accounts
Joint Accounts
Certain Retirement Accounts —for example, Individual Retirement Accounts (IRAs)
Trust Accounts
Employee Benefit Plan Accounts
Corporation / Partnership / Unincorporated Association Accounts
Government Accounts
All of your deposits in the same ownership category in the same FDIC-insured bank are added together for the purpose of determining FDIC deposit insurance coverage. However, you may qualify for more than $250,000 in FDIC deposit insurance coverage if you deposit money in accounts that are in 
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-your-insured-deposits.txt`
```
URL: https://www.fdic.gov/resources/deposit-insurance/brochures/documents/your-insured-deposits-english.pdf
RETRIEVED: 2026-12-03T16:52:06Z
UPDATED APRIL 1, 2024

YOUR
INSURED
DEPOSITS

FEDERAL DEPOSIT INSURANCE CORPORATION

IMPORTANT INFORMATION ABOUT
THIS BROCHURE
Your Insured Deposits describes Federal Deposit Insurance
Corporation (FDIC) deposit insurance coverage for the
most common accounts ofered to consumers. Additional
information about deposit insurance is available on the FDIC
public website, www.fdic.gov, including Deposit Insurance
at a Glance. If you have questions about your coverage, you
can call the FDIC toll-free at 1-877-ASK-FDIC (1-877-275-3342).
In addition, the FDIC Electronic Deposit Insurance Estimator
(EDIE) is a simple tool that can help you calculate your deposit
insurance coverage. It is available at https://edie.fdic.gov.
Depositors should know that federal law expressly limits the
amount of insurance the FDIC can pay to depositors when an
insured bank fails, and no representation made by any person
or organization can either increase or modify that amount.
Please Note: This brochure is not intended as a legal
interpretation of the FDIC laws and regulations, nor is it
intended to provide estate planning advice. Depositors
seeking such assistance should contact a financial or
legal advisor.
The information in this brochure is based on the FDIC laws
and regulations in efect at publication. These rules can be
amended and, therefore, some of the information in this
brochure may become outdated. The online version of this
brochure, available on the FDIC website at https://www.
fdic.gov/resources/deposit-insurance/brochures/insureddeposits/index.html, will be updated immediately, if rule
changes afecting FDIC insurance coverage are made.
For simplicity, this brochure uses the term “insured bank” to
mean any bank or savings association that is insured by the
FDIC. To check whether the FDIC insures a specific bank or
savings association:
y Call the FDIC toll-free: 1-877-ASK-FDIC (1-877-275-3342)
y Use FDIC “BankFind” at: https://banks.data.fdic.gov/
bankfind-suite/bankfind
y Look for the FDIC oficial sign where deposits are received

y Beginning March 1, 2026, look for the FDIC official digital
sign on bank websites, bank applications, and, where
applicable, certain bank ATMs.
FDIC-Insured – Backed by the full faith and credit of the U.S. Government

TABLE OF CONTENTS
WHAT IS THE FDIC? .......................................2
FDIC INSURANCE COVERAGE BASICS ..............2
OWNERSHIP CATEGORIES .............................3
SINGLE ACCOUNTS.................................................4
CERTAIN RETIREMENT ACCOUNTS ........................5
JOINT ACCOUNTS...................................................7
TRUST ACCOUNTS ..................................................9
EMPLOYEE BENEFIT PLAN ACCOUNTS ................14
CORPORATION/PARTNERSHIP/UNINCORPORATED
ASSOCIATION ACCOUNTS ....................................16
GOVERNMENT ACCOUNTS ...................................18
PUTTING IT ALL TOGETHER: USING MULTIPLE
OWNERSHIP CATEGORIES ........................... 19
UNIQUE OWNERSHIP SCENARIOS ................ 22
FREQUENTLY ASKED QUESTIONS ................. 25

See back cover for more resources available from the FDIC.

WHAT IS THE FDIC?
The FDIC—short for the Federal Deposit Insurance
Corporation—is an independent agency of the
United States government. The FDIC protects
depositors of insured banks located in the 
```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/fdic-edie.txt`
```
URL: https://edie.fdic.gov/
RETRIEVED: 2026-12-03T16:55:59Z

﻿

 FDIC: Electronic Deposit Insurance Estimator (EDIE): Home

 -->

 Home

 >Electronic Deposit Insurance Estimator

 -->

 -->

 Home

 Calculator

 Help

 Help Entering Accounts

 Additional Help Entering Trust Accounts

 Frequently Asked Questions (FAQs)

 Glossary

 Tutorial

 Summary of Changes

 EDIE en Español 

 Contact Us 
 -->
 Revocable and Irrevocable Trust Accounts 
 -->

 EDIE en Español    

 -->
 Welcome to the FDIC’s Electronic Deposit Insurance Estimator (EDIE)

 Attention mobile device users, recent visual enhancements have been implemented to improve your experience.

 SUMMARY OF TRUST RULE CHANGE:

 As of April 1, 2024, the maximum insurance coverage for a trust owner with five or more beneficiaries is $1,250,000 per owner for all trust accounts (including Payable on Death (POD) / In Trust For (ITF) accounts, formal revocable trusts, and irrevocable trusts) held at the same bank.

 Depositors can name as many beneficiaries as they wish, however the coverage limit will not exceed $1,250,000 as of April 1, 2024.

 This coverage change applies to both existing and new trust accounts, for all deposit products, including Certificates of Deposit (CDs) regardless of purchase or maturity date.

 You can learn more about the new changes by reviewing this fact sheet (PDF). 

 Questions? 
 You can submit your inquiry using the FDIC Information and Support Center. 
 You can also
 call the FDIC at 1-877-275-3342 or 1-877-ASK-FDIC. 

 EDIE lets consumers and bankers know, on a per-bank basis, how the insurance rules and limits apply to a depositor's specific group of deposit accounts—what's insured and what portion (if any) exceeds coverage limits at that bank. EDIE also allows the
 user to print the report for their records.

 EDIE calculates the insurance coverage for Personal Accounts—deposits held by people in single accounts, joint accounts, payable on death (POD)/in trust for (ITF) accounts, living trust accounts, and Individual Retirement Accounts (IRAs); Business Accounts—deposits held by
 corporations, partnerships, and organizations, both for-profit and not-for-profit; and Government Accounts—deposits held by public units such as school districts, cities, municipalities, counties, and states.

 EDIE can be used to calculate the insurance
 coverage of all types of deposit accounts offered
 by an FDIC-insured bank, including:

 Checking Accounts

 Savings Accounts (both statement and passbook)

 Money Market Deposit Accounts (MMDAs), and

 Certificates of Deposit (CDs)

 EDIE should NOT be used for investments, including:

 Mutual Funds

 Stocks

 Bonds

 Annuities

 Crypto Assets

 ANY investment that is not a deposit

 Even if the above investments were purchased from an insured bank.

 -->
 -->

 Ready to go? 

 Remember—If the accounts entered into EDIE are not deposits in an FDIC-insured bank,
 the coverage information provided in the EDIE report does not apply.


```
### `reports/mindmap-pass/2026-12-03-xtrends-run/research/sources/npr-ufb.txt`
```
URL: https://www.stlpr.org/npr/2026-11-28/federal-regulators-close-united-fidelity-in-biggest-u-s-bank-closure-since-2024
RETRIEVED: 2026-12-03T16:51:56Z



 Federal regulators close United Fidelity in biggest U.S. bank closure since 2024 | STLPR

 Skip to main content

 Search Query
 Show Search

 © 2026 St. Louis Public Radio

 Menu

 Show Search

 Search Query

 Donate

 Play Live Radio

 Next Up:

 0:00

 0:00

 0:00
 0:00

 Available On Air Stations

 On Air

 Now Playing

 St. Louis Public Radio KWMU‑1

 On Air

 Now Playing

 Jazz KWMU‑2

 On Air

 Now Playing

 Classical KWMU‑3

 On Air

 Now Playing

 Local Newscast

 All Streams

 NPR News

 Federal regulators close United Fidelity in biggest U.S. bank closure since 2024

 NPR | 
 By
 Chandelis Duster

 Published November 28, 2026 at 8:03 PM CST

 Facebook

 Twitter

 LinkedIn

 Email

 Manuel Balce Ceneta

 /

 AP

The Federal Deposit Insurance Corporation seal is shown outside its headquarters, March 14, 2023.

 Federal regulators have seized and closed United Fidelity Bank, after finding the Evansville, Ind.-based institution can no longer sustain operations, marking the largest U.S. bank failure in more than two years.

The Federal Deposit Insurance Corporation said Friday that First Citizens Bank will take over "substantially all" of United Fidelity's nearly $6 billion in assets.

The Office of the Comptroller of the Currency, an independent arm of the Treasury Department, said Friday that it appointed the FDIC as the receiver of the bank's fund after it found that the bank was "likely to be unable to pay its obligations or meet its depositors' demands in the normal course of business."

The FDIC on Friday advised United Fidelity Bank customers to continue using the bank's branches until they have been notified by First Citizens that it has completed system changes.

The bank's collapse is the seventh U.S. bank failure this year, according to the FDIC. It is also the largest bank failure since 2024. That April, Republic First Bank was closed by the Pennsylvania Department of Banking and Securities for being in "unsafe and unsound condition." The bank at the time had $6 billion in assets and $4 billion in deposits, according to the FDIC.

United Fidelity Bank had $5.9 billion in total assets and $5.4 billion in total deposits as of Sept. 30, 2026, according to the FDIC. The failure will cost an estimated $1.83 billion to the Deposit Insurance Fund, which protects banks when they close. The bank said in a message on its website that all deposits have been transferred to First-Citizens Bank & Trust Company, known as First Citizens Bank, which will acquire 20 branches across four U.S. states and two in the Virgin Islands.

Frank B. Holding, Jr., chairman and CEO of First Citizens Bank, said Friday that the transaction was "financially and strategically compelling." Holding, Jr. also said they "look forward to welcoming our new customers, earning their trust and positioning our company for continued success."

First Citizens, based in Raleigh, N.C., previously acquired Silicon Valley Bank after the tech industry-focused lender in 2023 became one of the largest banks to fail in the country since the 2008 financial crisis.

Indiana Sen. Jim Banks, a Republican on the Senate Banking Committee, said in a social media post on Saturday he will receive a briefing about United Fidelity's failure on Monday. 

Copyright 2026 NPR

 NPR News

 Facebook

 Twitter

 LinkedIn

 Email

 Chand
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
### `reports/mindmap-pass/2026-12-03-xtrends-run/evidence/what-happens-when-your-bank-fails/coverage_examples.py`
```
#!/usr/bin/env python3
"""FDIC standard maximum deposit insurance amount = $250,000 per depositor, per insured bank, per ownership category (FDIC, fetched 2026-12-03)."""
import json, sys
L = 250_000
def single(b): return min(b, L)
def joint(b, owners=2): return min(b, L * owners)   # simplified: equal shares
cases = []
def add(name, insured, total, category=""): cases.append({"case": name, "category": category, "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank", "total": total, "insured": insured, "uninsured": total - insured})
add("One single-owner account, $400,000", single(400_000), 400_000, "Single accounts")
add("Checking $180,000 + savings $120,000, both single-owner, same bank (combined $300,000)", single(300_000), 300_000, "Single accounts")
add("Joint account of two equal owners, $500,000", joint(500_000), 500_000, "Joint accounts")
add("Joint account of two owners, $600,000", joint(600_000), 600_000, "Joint accounts")
add("Single $250,000 + joint (2 owners) $500,000 + IRA $250,000 at one bank", single(250_000) + joint(500_000) + 250_000, 1_000_000, "Single accounts, Joint accounts and Certain Retirement Accounts")
add("$400,000 split across two different insured banks (single-owner, $200,000 each)", single(200_000) * 2, 400_000, "Single accounts, at two different banks")
json.dump({"limit": L, "cases": cases}, open(sys.argv[1], "w"), indent=1)
for c in cases: print(c)

```
### `reports/mindmap-pass/2026-12-03-xtrends-run/evidence/what-happens-when-your-bank-fails/coverage_output.json`
```
{
 "limit": 250000,
 "cases": [
  {
   "case": "One single-owner account, $400,000",
   "category": "Single accounts",
   "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
   "total": 400000,
   "insured": 250000,
   "uninsured": 150000
  },
  {
   "case": "Checking $180,000 + savings $120,000, both single-owner, same bank (combined $300,000)",
   "category": "Single accounts",
   "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
   "total": 300000,
   "insured": 250000,
   "uninsured": 50000
  },
  {
   "case": "Joint account of two equal owners, $500,000",
   "category": "Joint accounts",
   "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
   "total": 500000,
   "insured": 500000,
   "uninsured": 0
  },
  {
   "case": "Joint account of two owners, $600,000",
   "category": "Joint accounts",
   "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
   "total": 600000,
   "insured": 500000,
   "uninsured": 100000
  },
  {
   "case": "Single $250,000 + joint (2 owners) $500,000 + IRA $250,000 at one bank",
   "category": "Single accounts, Joint accounts and Certain Retirement Accounts",
   "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
   "total": 1000000,
   "insured": 1000000,
   "uninsured": 0
  },
  {
   "case": "$400,000 split across two different insured banks (single-owner, $200,000 each)",
   "category": "Single accounts, at two different banks",
   "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank",
   "total": 400000,
   "insured": 400000,
   "uninsured": 0
  }
 ]
}
```

# BINDING WRITER CONSTRAINTS (added by the WRITE stage; these override anything above that conflicts, including the Working Answer and any matched client records)

- Do NOT use any "Matched First-Party Client, Owned-App & Operator Experience Records" above. No client, practice, app or founder-group reference appears on this page. The only first-party attribution is our own calculation, written as: "At The Modern Wallet, we ..." for the first company-"we" claim, then "In our internal cost analysis / modeling, we [specific action] using [sourced inputs] and found [result]", with the method and assumptions stated right beside the finding so a reader can check them.
- No "tested", "we tested", "Tested 2026", "how we tested", testing schema or measured-score wording anywhere. Evidence basis is reported (named primary sources) plus our own calculation or modeling.
- Anything not in this prompt (its fact list, evidence packet, captured source excerpts and the CLOSED FACT LIST below) you do not know. Never invent a price, limit, date, percentage, quote or URL. Do not cite AP (Associated Press); it was unreachable and nothing from it is a fact here.
- Link only URLs on the allowed-URL list or real internal routes named in this prompt. Link the first mention of every organisation (FDIC, NPR, NCLC, Flex, Livble, RealPage, Federal Reserve, NCUA rule text on eCFR, Berkshire Hathaway) to its allowed URL. No raw HTML. No em-dashes. Headings in Title Case. Educational tone only, no personalized financial advice. Disclaimers go last.

## Page-specific constraints for /guides/what-happens-when-your-bank-fails/ (reviewer finding F5 is binding)
- Section 1 heading is exactly "What Happens to Your Money When a Bank Fails". Sentence 1 of the intro/first section answers the question outright. Put the six worked cases (Table) and the original-analysis attribution in the top half.
- CLOSED FACT LIST (state only these; anything else is unknown):
  1. Source: FDIC press release dated November 27, 2026. United Fidelity Bank, fsb, Evansville, Indiana, was closed by the Office of the Comptroller of the Currency (OCC), which appointed the FDIC as receiver. First-Citizens Bank & Trust Company, Raleigh, North Carolina (First Citizens) agreed to assume substantially all deposits and purchase substantially all assets. Depositors become First Citizens depositors, do not need to change their banking relationship and retain all their funds and deposit insurance coverage. 22 branches (Indiana, Illinois, Florida, Colorado and the U.S. Virgin Islands) reopen as First Citizens branches: Saturday at locations that normally open Saturdays, Monday at all others. Over the weekend depositors could use checks, ATM or debit cards; checks drawn on United Fidelity continue to be processed; loan customers keep making payments as usual; keep using existing branches until First Citizens finishes systems changes. FDIC Call Center toll-free 1-866-431-1725. As of September 30, 2026: about $5.9 billion total assets and $5.4 billion total deposits; FDIC estimated cost to the Deposit Insurance Fund $1.83 billion.
  2. Source: NPR, as syndicated by St. Louis Public Radio (STLPR), published November 28, 2026 (link the STLPR URL, say "NPR, syndicated by St. Louis Public Radio"): the largest U.S. bank failure in more than two years and the seventh U.S. bank failure this year according to the FDIC; the OCC said the bank was "likely to be unable to pay its obligations or meet its depositors' demands in the normal course of business"; Republic First Bank (April 2024, about $6 billion in assets and $4 billion in deposits per the FDIC) was the previous largest.
  3. Source: FDIC "Understanding Deposit Insurance" (last updated April 1, 2024): insures deposits to at least $250,000 per depositor, per FDIC-insured bank, per ownership category. Covered: checking, NOW, savings, money market deposit accounts, CDs and time deposits, cashier's checks and money orders. Not covered: stocks, bonds, mutual funds, annuities, life insurance, safe deposit boxes or their contents, U.S. Treasury securities, municipal securities, crypto assets; also not covered if the bank is not FDIC-insured. Ownership categories: Single Accounts, Joint Accounts, Certain Retirement Accounts (for example IRAs), Trust Accounts, Employee Benefit Plan Accounts, Corporation/Partnership/Unincorporated Association Accounts, Government Accounts. All deposits in the same category at the same bank are added together. Since 1933 no depositor has lost a penny of FDIC-insured funds. Link BankFind Suite (https://banks.data.fdic.gov/bankfind-suite/bankfind) for confirming a bank is insured and EDIE (https://edie.fdic.gov) for personal coverage estimates.
  4. TRUST RULE, state ONLY this (source: FDIC EDIE page): as of April 1, 2024, coverage for trust accounts is per owner, per bank, up to $250,000 per beneficiary, with a maximum of $1,250,000 per owner for five or more beneficiaries (applies to POD/ITF accounts, revocable and irrevocable trusts). Say nothing else about trust coverage; send readers to EDIE for their own trusts.
  5. Joint accounts (FDIC Your Insured Deposits brochure, updated April 1, 2024): each co-owner's share of all joint accounts at the bank is insured up to $250,000, so two co-owners with equal shares are insured up to $500,000 total at one bank.
  6. Source: FDIC "When a Bank Fails - Facts for Depositors, Creditors, and Borrowers" (the FDIC page says Last Updated July 28, 2014; say so wherever you use it, and say the failure facts above come from the 2026 press release): deposit insurance covers principal and accrued interest through the date of closing; deposits in separate branches of one bank are not separately insured; deposits at different insured banks are insured separately; the FDIC notifies depositors in writing at the address on record; FDIC insurance is paid from the Deposit Insurance Fund (premiums paid by banks plus interest on Treasury securities), no tax revenue.
  7. Source: FDIC "Payment to Depositors" page (Last Updated July 27, 2010; say so): two resolution methods. Purchase and Assumption: a healthy bank assumes the insured deposits; insured depositors immediately become depositors of the assuming bank; this is the preferred and most common method. Deposit Payoff: when there is no acquirer, the FDIC pays depositors directly by check up to the insured balance, usually beginning within a few days; the FDIC's goal is payments within two business days; some accounts needing documents (formal trust agreements, fiduciary/broker deposits, employee benefit plans) can take longer. Direct deposits including Social Security are redirected automatically to the assuming bank if the bank is acquired; in a payoff the FDIC typically tries to find a nearby bank to take over direct deposit temporarily. Checks: when deposits are assumed there is usually no interruption in processing; in a payoff, outstanding checks presented after closing are returned unpaid, which does not reflect on your credit, and you must make other funds available to the people you paid. Safe deposit boxes: after an assumption the branches usually reopen the next business day and you have access; in a payoff the FDIC sends a letter on how to remove contents; box contents are not insured. Interest: insurance includes interest through the closing date; interest stops accruing at closing; an acquiring bank can change the interest rate on assumed deposits and the depositor may withdraw insured funds without penalty. Above the limit: a depositor with a $255,000 single account is paid $250,000 and receives a claim against the failed bank's estate (a Receiver's Certificate) for the uninsured $5,000, paid as the bank's assets are liquidated; the FDIC as receiver sells and collects assets and settles debts including claims above the limit. No timing or recovery percentage is stated; do not promise one.
  8. Our calculation (evidence packet and output.json, cite the figures exactly): six worked cases at the $250,000 standard limit, each with its ownership category, and for joint accounts the equal-share assumption (two co-owners, equal shares, no other joint accounts at that bank): (a) Single Accounts: one single-owner account, $400,000 -> insured $250,000, uninsured $150,000. (b) Single Accounts: checking $180,000 plus savings $120,000, both single-owner at one bank (combined $300,000) -> insured $250,000, uninsured $50,000. (c) Joint Accounts: two equal owners, $500,000 -> insured $500,000, uninsured $0. (d) Joint Accounts: two owners, $600,000 -> insured $500,000, uninsured $100,000. (e) Single $250,000 plus joint $500,000 plus IRA $250,000 at one bank, one depositor who is one of the two equal joint owners (categories: Single, Joint, Certain Retirement) -> insured $1,000,000, uninsured $0. (f) Single Accounts at two different insured banks, $200,000 each ($400,000 total) -> insured $400,000, uninsured $0. Counterexample: two single accounts at the same bank are added together, so $300,000 leaves $50,000 uninsured; moving $50,000 to a different insured bank, or into a different ownership category, makes it fully insured.
- Required sections (in this order, Title Case headings): "What Happens to Your Money When a Bank Fails"; "The United Fidelity Bank Failure, Step by Step"; "How Much of Your Money Is FDIC Insured" (ownership-category table with the trust row stated exactly per fact 4, then the six-case table with columns: Account setup, Ownership category, Total, Insured, Uninsured, plus the equal-share joint note); "What Happens to Checks, Direct Deposits, Loans and Safe Deposit Boxes" (table: Situation / If another bank assumes the deposits / If the FDIC pays depositors directly); "What Happens to Money Above the Limit"; "What to Check This Week" (a numbered list of 4 or 5 steps ending with a concrete next action as the last body sentence). Include "Who this is not for" (people holding money in non-deposit products, crypto or fintech app balances not held at an insured bank, and credit union members, for whom FDIC rules do not apply; say credit union accounts are covered by a different system and link /compare/credit-union-vs-bank/) and "What would change our answer" (the FDIC limit or category rules change; bank not FDIC-insured).
- Internal links to include once each at the natural spot (first mention only): /guides/how-much-emergency-fund/ (anchor "how much emergency fund you need"), /roundup/best-high-yield-savings-accounts/ (anchor "best high-yield savings accounts"), /compare/credit-union-vs-bank/ (anchor "credit union vs bank"). relatedLinks: those three.
- Takeaway ("Our Takeaway" in the takeaway field): if every dollar sits at an FDIC-insured bank and each ownership category stays at or under $250,000, a failure like United Fidelity's changes who holds your account, not your balance; only money above the limit is exposed, as the six cases show in our internal modeling. Applies to U.S. deposit accounts at FDIC-insured banks, not investments, crypto, safe deposit box contents or app balances not held at an insured bank. Changes if the FDIC changes the limit or categories, or your bank is not FDIC-insured.
- FAQs (sentence-case questions, direct answer first): Can banks take your money if they fail? ; What if I have more than $250,000 in the bank? ; What causes a bank to fail? (answer only with the OCC statement about being unable to pay obligations or meet depositors' demands; do not invent causes) ; Can I lose all my money if my bank fails? ; How fast will I get my money? ; Is a joint account insured for more? Use only facts above.
- ctaButton: use the site CTA text from the voice sample. reviewerNote: a fresh 2-sentence Publisher's Take per the section above.
