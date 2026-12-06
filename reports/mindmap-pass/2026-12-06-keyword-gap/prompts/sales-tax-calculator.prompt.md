# Approved Page Assignment: `/sales-tax-calculator/` (`sales-tax-calculator`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** Sales Tax Calculator: Add or Remove Tax From Any Price
- **Page Type / Format / Medium:** calculator | calculator - the answer depends on the reader price and local rate | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** How do I add sales tax to a price, or work out the pre-tax price from a total? [PAA unread - no DataForSEO key; ac 46 question completions, how-calculate pattern: how sales tax calculate, how sales tax calculator works]
- **Working Answer (Col 11):** Total = price x (1 + rate); pre-tax price = total / (1 + rate); at a 7% combined rate a $50.00 item totals $53.50, and a $107.00 receipt contains $7.00 of tax. The rate is the reader own combined state-plus-local rate. Shape: figure.
- **Answer Placement (Col 12):** section 1: "Sales Tax Calculator" (tool with opening answer above it)

## Demand & Differentiation Context
- **Problem / Gap:** Direct-intent calculator gap (lookup: /compare/sales-tax-vs-use-tax (reader goal: understand use tax) and /guides/sales-tax-holidays-guide (reader goal: save during holidays)). Cluster evidence: Primary: sales tax calculator 90,500 (KD 55); mn sales tax calculator 2,400 (KD 16). Intake cached 2026-11-15.
- **Keyword Evidence:** "Primary: sales tax calculator 90,500 (KD 55); mn sales tax calculator 2,400 (KD 16). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/)."
- **Why New Page / Angle:** lookup: /compare/sales-tax-vs-use-tax (reader goal: understand use tax) and /guides/sales-tax-holidays-guide (reader goal: save during holidays). Neither computes tax on a price. No commits touch /sales-tax-calculator.
- **Intent-Based Our Takeaway:** "Use the receipt or your state revenue department combined rate; a calculator cannot know local exemptions. Walk away from the result when buying exempt categories (groceries, clothing in some states) because the taxable amount differs."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/sales-tax-calculator/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/freelance-rate/1099-vs-w2-calculator",
    "title": "1099 vs W-2: What Contract Rate Matches a Salary?",
    "placementInstruction": "Link and call out `/freelance-rate/1099-vs-w2-calculator` (1099 vs W-2: What Contract Rate Matches a Salary?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/estate-planning/estate-tax-calculator",
    "title": "Estate Tax Calculator: Federal + State Exposure for 2026",
    "placementInstruction": "Link and call out `/estate-planning/estate-tax-calculator` (Estate Tax Calculator: Federal + State Exposure for 2026) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/freelance-rate/day-rate-calculator",
    "title": "Day Rate Calculator: What to Charge Per Day",
    "placementInstruction": "Link and call out `/freelance-rate/day-rate-calculator` (Day Rate Calculator: What to Charge Per Day) prominently near your top-half scenario table so readers can test their own numbers."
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

## Mandatory 5-Signal Internal Proof Precheck Contract (Enforced on Round-1 `precheck-drafts`)
1. **Paragraph-1 Concrete Numeric Hook WITH Unit (`P1_CONCRETE_NUMBER_RE`):** `introText[0]` (and BOTH `summary` <= 160 chars AND the opening `<p>` of `body_html` when splicing `data/explainers/<slug>.json`) MUST include at least one concrete verified number + unit (`$`, `%`, `days`, `months`, `years`, `hours`, `GB`, `tok/s`, `4B/8B parameter`, etc.; bare statute citations like `10 U.S.C. 2890`, bare unitless scores, and calendar years `19xx`/`20xx` do NOT count).
2. **Top-Half (`<= 45%` offset, `< 40%` target) `>= 160` Word (`180–240` target; `>= 180` on `/companies/*`) 3-Scenario Comparison Model:** Place a 3-scenario internal cost, workload, specification, procurement, or travel-advisory model + structured `table` in Section 1, 2, or 3 grounded 100% in verified primary `SOURCE` facts (zero fabricated hands-on tests).
3. **Explicit Walk-Away Counterexample (`COUNTEREXAMPLE_RE`):** Include `"When to walk away (counterexample): Walk away if..."` / `"Skip <option> if/when..."` / `"when not to use"` / `"what would change our answer"` inside the top-half scenario breakdown.
4. **Matched Site Calculator Link & Wired *Publisher's Take*:** Link any matched site calculator prominently near the scenario table, and on non-medical sites include + register a fresh 2-sentence (`>= 18` words) *Publisher's Take* (`register-reviewer-note`).
5. **Forbidden Loopholes & Excuses:** NEVER emit standalone generic company/doc-reading taglines (`tagline-only-proof`) and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, `"nothing to calculate"`, or `"records dated, sourced facts about one entity"` on guides, explainers, `/companies/*` profiles, or `/countries/*` safety guides.

## Approved Section Outline
1. **Sales Tax Calculator** — Tool: price or total, combined rate, quantity; add-tax and remove-tax modes, tax amount shown
2. **How Sales Tax Is Calculated** — Add and reverse formulas with worked examples
3. **Find Your Combined Rate** — Why state, county and city rates stack; link to the state revenue department lookup (no rate table invented)
4. **Common Mistakes** — Taxable vs exempt items, rounding per item vs per receipt, use tax
5. **FAQs** — PAA questions on rounding, exemptions, online purchases

## Approved Internal Outbound Links
- {"source": "/sales-tax-calculator/", "target": "/paycheck-calculator/", "section": "Take-home tools", "anchor": "paycheck calculator", "purpose": "Reader continues to the related existing page", "inspection": {"path": "src/data/calculators.ts", "sha256": "8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979"}}
- {"source": "/sales-tax-calculator/", "target": "/compare/sales-tax-vs-use-tax/", "section": "Use tax explained", "anchor": "sales tax vs use tax", "purpose": "Reader continues to the related existing page", "inspection": {"path": "src/data/comparisons.ts", "sha256": "2f2fb61d4a3b7b8d8aa594d36455a1320e4d7e57af3aa7c3f3f2a3203991f5ca"}}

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
  "route": "/sales-tax-calculator/",
  "readerQuestion": "How do I add sales tax to a price, or work out the pre-tax price from a total? [PAA unread - no DataForSEO key; ac 46 question completions, how-calculate pattern: how sales tax calculate, how sales tax calculator works]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/approval-manifest.json",
      "sha256": "cc9842849aa1d0ce7328848db9814002943ceae33a5c4faa1daf5234ad28d5f7"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/chart-review.json",
      "sha256": "17e15adb46828564bb43d903ab72d846625bdfe37417129cdf8ad44ff1155c3d"
    },
    "actionId": "A2"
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
      "reason": "Any price and rate; reverse mode is a different question than add mode"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static result cards answer faster; no sequence needs motion."
    }
  },
  "basis": "calculated",
  "decisionGap": "A shopper or small seller who has a price and a rate cannot get, on this site, the tax and total, or the pre-tax price from a receipt total, with the rounding method visible.",
  "finding": "At a combined rate of 7% a $50.00 item totals $53.50 and a $107.00 receipt contains $100.00 pre-tax and $7.00 tax. The same $200 purchase totals $208.00, $214.00 and $220.00 at 4%, 7% and 10%. Three $0.99 items at 8.25% carry $0.25 tax when the subtotal is taxed once and $0.24 when each item is rounded first. Stacking a 6.5% state rate and a 2.375% local rate gives 8.875%.",
  "conditions": "One combined rate applied to the whole amount, entered by the reader. Cent rounding half up. No exemptions, caps, holidays or special local taxes are modeled.",
  "whatWouldChange": "An exempt item, a state tax holiday, a rate cap or a local special tax changes the tax owed. The seller's receipt method decides rounding.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/sales-tax-calculator/cases.json",
    "sha256": "2caefecbc8727cec4f4b60933ffad9f077e75b36f1fa1d20e5b9cf8ecee1bb0c"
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
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/mn-dor-rate-calculator.txt",
      "sha256": "d18501c5416b8e5b1c1047910a5ab3d0befe9729e8ab5504d3df3bb04f40c21d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/sstgb-home.txt",
      "sha256": "03d15574684dc597178e5c8e20606f10c877fc60ce478840b0609538e2f22d18"
    }
  ],
  "presentationArtifacts": [
    {
      "path": "src/components/SalesTaxCalculator.tsx",
      "sha256": "3c35049b08bf2431e6d8d7f1b718a90d12d845572894af06db04ac6cb534eaab"
    },
    {
      "path": "src/lib/sales-tax.ts",
      "sha256": "1450534c52347c7ca84adaa88cb4c1032f5f9901e1313a7d80ca1c469883a478"
    },
    {
      "path": "scripts/test-sales-tax.mjs",
      "sha256": "373bd66b77c5936e5b65c0936f450b39224bb9d3b644f99f626d37d3ece97eb0"
    }
  ],
  "method": "Python model (model.py, Decimal arithmetic, independent of the TypeScript engine) computes add and remove cases for explicit scenario inputs. The TypeScript engine uses integer cents and is checked against these figures in scripts/test-sales-tax.mjs.",
  "units": "US dollars; percent",
  "limitations": "No rate table is stored or implied. Does not model exempt categories, tax holidays, rate caps, shipping or fee taxability, or use tax. Rounding shown is one-cent half-up.",
  "counterexample": "If the purchase is exempt in the buyer's state, such as groceries in many states, the correct tax is $0.00 and the calculator's $14.00 on a $200 item at 7% overstates the total. Do not use the result for exempt purchases.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/sales-tax-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/sales-tax-calculator/model.py",
      "sha256": "ce9b2fb279f1ffdd5d2d51dee37e41c707ec1aa38e272381ac9164bd68ab08c1"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/brief.md",
        "sha256": "013adf3fd252856e3da6e036a4685814cb42767592c0be250284beafa09a0ee4"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/mn-dor-rate-calculator.txt",
        "sha256": "d18501c5416b8e5b1c1047910a5ab3d0befe9729e8ab5504d3df3bb04f40c21d"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/sstgb-home.txt",
        "sha256": "03d15574684dc597178e5c8e20606f10c877fc60ce478840b0609538e2f22d18"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/sales-tax-calculator/output.json",
      "sha256": "ad8f785af6fac03eaea7169a4b520abc2d966c40f691164884103df35e4a81c8"
    }
  },
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Calculated from arithmetic on stated inputs; the combined rate is always the reader's own entry. Rate sources are state revenue departments and the Streamlined Sales Tax Governing Board, cited for lookup only.",
    "publicMethod": "In our internal calculation we ran add and remove cases at 4%, 7% and 10% plus a stacked 8.875% rate and a multi-item rounding case. Readers can reproduce each row by entering the same price and rate in the calculator above.",
    "placement": "Top half, in the opening answer section directly under the calculator, then repeated in Our Takeaway"
  },
  "takeaway": "Use the receipt or your state revenue department combined rate; a calculator cannot know local exemptions. Walk away from the result when buying exempt categories (groceries, clothing in some states) because the taxable amount differs."
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "method": "add: tax = round(price x rate, cents), total = price + tax. remove: pre-tax = round(total / (1 + rate), cents), tax = total - pre-tax. Rate is the reader's combined state+local rate; no rates stored.",
  "units": "US dollars; percent",
  "sameItemThreeRates": [
    {
      "pricePerItem": "200",
      "ratePct": "4",
      "quantity": 1,
      "preTax": "200.00",
      "tax": "8.00",
      "total": "208.00",
      "taxIfRoundedPerItem": "8.00"
    },
    {
      "pricePerItem": "200",
      "ratePct": "7",
      "quantity": 1,
      "preTax": "200.00",
      "tax": "14.00",
      "total": "214.00",
      "taxIfRoundedPerItem": "14.00"
    },
    {
      "pricePerItem": "200",
      "ratePct": "10",
      "quantity": 1,
      "preTax": "200.00",
      "tax": "20.00",
      "total": "220.00",
      "taxIfRoundedPerItem": "20.00"
    }
  ],
  "reverse": [
    {
      "totalPaid": "107",
      "ratePct": "7",
      "preTax": "100.00",
      "tax": "7.00"
    },
    {
      "totalPaid": "10",
      "ratePct": "8.875",
      "preTax": "9.18",
      "tax": "0.82"
    }
  ],
  "stackedRate": [
    {
      "pricePerItem": "19.99",
      "ratePct": "8.875",
      "quantity": 1,
      "preTax": "19.99",
      "tax": "1.77",
      "total": "21.76",
      "taxIfRoundedPerItem": "1.77"
    }
  ],
  "roundingCase": [
    {
      "pricePerItem": "0.99",
      "ratePct": "8.25",
      "quantity": 3,
      "preTax": "2.97",
      "tax": "0.25",
      "total": "3.22",
      "taxIfRoundedPerItem": "0.24"
    }
  ],
  "exemptCounterexample": {
    "note": "A $200 purchase of an item exempt in the buyer's state owes $0 tax, so a calculator that applies the combined rate overstates the total by the tax shown above (e.g. $14.00 at 7%).",
    "overstatementAt7Pct": "14.00"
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
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/mn-dor-rate-calculator.txt`
```
URL: https://www.revenue.state.mn.us/sales-tax-rate-calculator
RETRIEVED_UTC: 2026-12-06

Use this calculator to find the general state and local sales tax rate for any location in Minnesota. The results do not include special local taxes that may also apply — such as admissions, entertainment, liquor, lodging, and restaurant taxes. For more information, see Local Sales Tax Information . Note: Changes to the sales and use tax rates are published about 30 days before they begin. The Sales Tax Rate Calculator may not provide an accurate sales tax rate when a 9-digit ZIP code crosses city or county boundaries. If you notice an inaccurate rate or error message, use the Sales Tax Rate Map . Find a Sales and Use Tax Rate You can search by address, 9-digit ZIP code, or by searching on an interactive map. Look up a ZIP code or verify an address on the U.S. Postal Service website. Address [+] Enter an address. Address * Address 2 City * State: MN Effective Period Dollar Amount Zip+4 [+] Enter a nine-digit ZIP code. ZIP Code * - Effective Period Dollar Amount Error Message: You must use the full 9-digit ZIP code to get accurate results. Map [+] Select the sales tax location on the Sales Tax Rate Map . field_block:node:landing_page:field_paragraph Map [+] Select the sales tax location on the Sales Tax Rate Map . Contact Info Email Go to Contact Form Phone [+] 651-296-6181 800-657-3777 651-556-3102 (fax) Hours [+] 8:00 a.m.- 4:30 p.m. Mon.- Fri. Address [+] Minnesota Revenue Mail Station 6330 600 N. Robert St. St. Paul, MN 55146-6330 How Are We Doing? Rate Our Website field_b

```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/sstgb-home.txt`
```
URL: https://www.streamlinedsalestax.org/
RETRIEVED_UTC: 2026-12-06

 Home 18 Dec Governing Board Teleconference Dec 18, 2026 States and businesses working together to create simpler, more uniform sales and use tax systems. Learn more about sales tax registration and reporting requirements for: Do you qualify for free sales tax calculation and reporting services? Learn more Learn more about exemptions Register to collect and report sales tax in Streamlined States Register Now Log In Member State Map Full Member States Arkansas Georgia Indiana Iowa Kansas Kentucky Michigan Minnesota Nebraska Nevada New Jersey North Carolina North Dakota Ohio Oklahoma Rhode Island South Dakota Utah Vermont Washington West Virginia Wisconsin Wyoming Associate Member States Tennessee Public Notices View All Public Notices News View All News Streamlined Sales Tax Governing Board Announces 2027 Voluntary Disclosure Program for Remote Sellers Oct 27, 2026 Penny Elimination The Streamlined Sales Tax Governing Board released the following information in response to the elimination of the penny. ﻿ Apr 1, 2026 GAO Issues Report on Remote Sales Tax Dec 22, 2022 Sellers May Be Required to Collect Sales Tax In States Where They Have No Physical Presence After the U.S. Supreme Court’s decision in South Dakota v. Wayfair, et. al., states may now require sellers that do not have a physical presence in their state to collect and remit their taxes on sales of products delivered into their state. Find out if you need to be collecting and remitting taxes for states where you have no physical presence - and what help is available through the Streamlined Sales Tax Governing Board and its member states. Oct 28, 2020 Upcoming Events View Calendar 10 Dec Finance Committee Meeting Thu, Dec 10, 2026 10:00 AM 11 Dec Executive Committee Teleconference Fri, Dec 11, 2026 10:00 AM 18 Dec Governing Board Teleconference Fri, Dec 18, 2026 10:00 AM 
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
- **Primary keyword:** sales tax calculator. **metaTitle:** `Sales Tax Calculator: Add or Remove Tax From a Price` (50 to 60 characters). H1: `Sales Tax Calculator`.
- **Tool as built (describe exactly this):** a select "What do you want to find?" (Add tax to a price / Remove tax from a total), Price of one item before tax (or Total paid, tax included), State rate, Local rate (county, city, district), and Quantity (add mode only). Outputs: total with tax (or price before tax), sales tax, subtotal (or total paid), and, when quantity is above 1 and rounding differs, a note comparing taxing the subtotal once with rounding the tax on one item first. Default inputs: $50.00, 7% state, 0% local, quantity 1 (total $53.50). No rates are stored; 7% is a placeholder for illustration.
- **CLOSED FACTS (every number you may use):** add mode: tax = price x rate, total = price + tax, rounded to the cent half up. Remove mode: pre-tax = total / (1 + rate), tax = total - pre-tax. $50.00 at 7% = $3.50 tax, $53.50 total. A $107.00 receipt at 7% = $100.00 pre-tax, $7.00 tax. A $200 purchase at 4% / 7% / 10% = tax $8.00 / $14.00 / $20.00, total $208.00 / $214.00 / $220.00. Stacked rate: 6.5% state + 2.375% local = 8.875%; $19.99 at 8.875% = $1.77 tax, $21.76 total. $10.00 total at 8.875% = $9.18 pre-tax, $0.82 tax. Rounding: three $0.99 items at 8.25%: $2.97 subtotal, tax $0.25 when the subtotal is taxed once, $0.24 when each item's tax is rounded first. An exempt purchase owes $0.00, so applying 7% to a $200 exempt item overstates the total by $14.00. Minnesota Department of Revenue rate calculator page: finds the general state and local sales tax rate for any Minnesota location; results do not include special local taxes such as admissions, entertainment, liquor, lodging and restaurant taxes; rate changes are published about 30 days before they begin. Streamlined Sales Tax Governing Board: states and businesses working together to create simpler, more uniform sales and use tax systems. Anything not on this list you do not know: do NOT state any state's rate, which states have no sales tax, which items are exempt in which state, or any tax holiday date. For rates, tell the reader to use their receipt or their own state revenue department (Minnesota's rate page is one example; link it).
- **Source links allowed:** https://www.revenue.state.mn.us/sales-tax-rate-calculator ; https://www.streamlinedsalestax.org/ .
- **Internal links (real routes only):** /compare/sales-tax-vs-use-tax/ (anchor "sales tax vs use tax"), /paycheck-calculator/ (anchor "paycheck calculator"), /guides/sales-tax-holidays-guide/ (anchor "sales tax holidays"). Use /paycheck-calculator/ as the matched site calculator link near the scenario table if it reads naturally; otherwise link /compare/sales-tax-vs-use-tax/ there. IGNORE unrelated pre-matched calculators above.
- **Section plan:** 1 "Sales Tax Calculator" (answer + 3-scenario table at 4/7/10% on $200 + walk-away for exempt items), 2 "How Sales Tax Is Calculated" (add and reverse formulas, the $50 and $107 examples), 3 "Find Your Combined Rate" (state, county, city and district rates stack; the 8.875% example; link the MN and SSTGB pages; no rate table), 4 "Common Mistakes" (taxable vs exempt items; rounding per item vs per receipt with the $0.99 example; use tax with link), 5 "Who This Is Not For" and "What Would Change Our Answer", then FAQs (6 to 8: how do I calculate sales tax on a price, how do I take tax out of a total, how do I find my combined rate, does rounding change the tax, are groceries taxed (answer only that it depends on the state and item and to check the state revenue department), do online purchases have sales tax (answer only that use tax can apply when no tax is collected, link the comparison)).
- **Guardrails carried:** no state rate table, no exemption lists, no tax advice; the combined rate is the reader's own entry.
