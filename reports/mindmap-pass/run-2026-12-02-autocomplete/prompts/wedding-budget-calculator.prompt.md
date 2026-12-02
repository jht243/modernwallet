# Approved Page Assignment: `/wedding-budget-calculator/` (`wedding-budget-calculator`)
- **Action ID:** `A4` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** Wedding Budget Calculator: Split Your Total
- **Page Type / Format / Medium:** calculator | calculator - allocation depends on reader choices | interactive tool
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** How should I split my wedding budget? [verb-only - no PAA, no completions]
- **Working Answer (Col 11):** Figure: a category split of the reader's own total, per-guest cost and monthly savings needed; starting weights are labelled planning placeholders, not industry averages.
- **Answer Placement (Col 12):** section 1: "Split Your Wedding Budget"

## Demand & Differentiation Context
- **Problem / Gap:** Lens 2 adjacent demand. 'wedding budget calculator' 1,300/mo KD25 (SEMRUSH us); completion: budget calculator wedding (1 row from the budget seed). lookup: no match; /budget/ pages are generic monthly budgets.
- **Keyword Evidence:** "Primary 'wedding budget calculator' 1,300/mo KD25 (SEMRUSH us, 2026-12-02, measured); completion 'budget calculator wedding' (autocomplete, budget seed)."
- **Why New Page / Angle:** Closest routes: /budget/ hub, /budget/50-30-20-budget-calculator/, /guides/how-to-make-a-budget/ (generic monthly budgets). None addresses a one-time event budget. coverage-lookup no match. No commits touch a wedding route. Independent duplicate review is the CHART-REVIEW decision.
- **Intent-Based Our Takeaway:** "Takeaway: fix the total and guest count first because they drive every line; a savings timeline shows whether the date or the budget must move. Applies to couples planning a wedding of any size; changes if costs are partly paid by others."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/wedding-budget-calculator/" --note "<fresh 2-sentence quote>"`.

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
    "id": "example-063",
    "publicDescription": "A fractional-loan investment business",
    "relationship": "Client projects",
    "topic": "Financial services",
    "workSummary": "Approved record identifies a finance-sector engagement; detailed deliverables are not specified.",
    "possibleUses": "Finance-sector implementation experience, only at the supported level of detail.",
    "limits": "Approved description and exact quotes only. Do not add new measurements, dates, performance results or a current operating scale.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A fractional-loan investment business, we saw this exact workflow bottleneck around financial services...\" or \"As we saw working with A fractional-loan investment business, a tool like this fits best when...\"",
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
1. **Split Your Wedding Budget** — Calculator: total, guests, category split, per-guest cost, months to save.
2. **How the Split Is Calculated** — Weights sum to 100%, per-guest math, savings timeline; weights are placeholders to edit.
3. **Ways to Rebalance the Budget** — Trade-offs when guest count or one category changes, shown with the tool's numbers.
4. **Paying for the Wedding Without Debt** — Savings timeline and link to emergency fund and savings goal tools; conditional, not advice.
5. **FAQs** — What to include, contingency line, deposits, no invented averages.

## Approved Internal Outbound Links
- {"source": "/wedding-budget-calculator/", "target": "/budget/50-30-20-budget-calculator/", "section": "Paying for the Wedding Without Debt", "anchor": "50/30/20 budget", "purpose": "Monthly budget to fund the savings", "inspection": {"path": "src/data/spokes-budget.ts", "sha256": "f1e645de7cf847ebd78606b7d292217c348214d8df3b207f5b1723c522aa0117"}}
- {"source": "/wedding-budget-calculator/", "target": "/emergency-fund-calculator/", "section": "Paying for the Wedding Without Debt", "anchor": "emergency fund calculator", "purpose": "Keep the safety net separate", "inspection": {"path": "src/data/calculators.ts", "sha256": "b2ad95ca85b8c2868291eaff5c0a6615c381ef01ebba8ef2746f495fba298267"}}

## Reviewer Guardrails (Must Respect)
- F1 (important): Re-disposition these rows: either chart a new budget template/spreadsheet page (budget template google sheets 8,100 KD54 in volumes2.json; do SERP/PAA, coverage and brief) or defer with an honest reason; do not map them to retirement/net-worth spreadsheet guides. Fix the 6 xlsx/xls drops.
- F2 (important): Mark covered by /investing/tsp-calculator/ (and add an A1-to-TSP cross-link consideration).
- REQ-1 (requestCoverage): Every row accounted for (hash and row count match) but F1/F2/F3 show wrongful covered/drop dispositions.
- F1: Budget/emergency-fund/savings-goal spreadsheet, Excel, Sheets, template and printable completions (about 53 rows plus 6 dropped xlsx rows) are wrongly marked covered or dropped.
- F2: 'retirement calculator tsp' dropped as noise while /investing/tsp-calculator exists and TSP is federal-employee intent adjacent to A1.
- F3: Disposition counts disagree: CSV has drop 461 / new 21, readiness and chart exclusions say 460 / 22.
- F4: Drop and covered reasons are bucket-level text applied by pattern, not per-row; US state 'net income calculator' rows are dropped as 'noise' with the claim that paycheck/salary calculators exist, without a cited route.
- F5: A1 relies on OPM text from WebFetch extraction only, for a HIGH-eligible retirement-income figure.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"calculated"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "write-b1",
  "route": "/wedding-budget-calculator/",
  "readerQuestion": "How should I split my wedding budget? [verb-only - no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/run-2026-12-02-autocomplete/approval-manifest.json",
      "sha256": "9d79d5434c9f10688322aef100fc6caec8cec178909d8b3f1479a8a20258ca24"
    },
    "review": {
      "path": "reports/mindmap-pass/run-2026-12-02-autocomplete/chart-review.json",
      "sha256": "4d64ff4995ada23fa241ebb5f60c70b4644aa207e406011c2cb842c262576c07"
    },
    "actionId": "A4"
  },
  "presentation": {
    "medium": "interactive tool",
    "placement": "Opening section",
    "reason": "Totals, guest count and priorities differ per couple; editable weights change every line.",
    "readerInputs": [
      "Total budget",
      "Guest count",
      "Category weights",
      "Months until the wedding"
    ],
    "interaction": {
      "decision": "build",
      "reason": "Reader inputs change the answer, so a static table cannot give their own number."
    },
    "animation": {
      "decision": "use",
      "reason": "Bars rescale as weights move so trade-offs are visible; reduced-motion shows static bars."
    }
  },
  "basis": "calculated",
  "decisionGap": "TODO: state the specific reader decision gap not resolved by generic summaries",
  "finding": "TODO: state the concrete evidence-backed finding answering readerQuestion",
  "conditions": "TODO: state material conditions/assumptions under which finding holds",
  "whatWouldChange": "TODO: state concrete price/policy/spec changes that would flip the finding",
  "caseSelection": {
    "path": "reports/mindmap-pass/run-2026-12-02-autocomplete/evidence/wedding-budget-calculator/cases.json",
    "sha256": "2f357b3c2f5b4fb151363f7af9daff7fcf28f9c169ef794452a064f509701037"
  },
  "caseDecisions": "TODO: explain which retrieved cases.json records were used (anonymized) or why none applied",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/run-2026-12-02-autocomplete/brief.txt",
      "sha256": "07d0ef971929596e4b2d9df70695fccba926267346bb28cedec18c48460edf56"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-02-autocomplete/research/volumes.json",
      "sha256": "065861f05fdad222098c5fee0a2826ed175cfc203c6cd56b63423ddd252e115b"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-02-autocomplete/research/serp.json",
      "sha256": "1a765f7eceaa78c812b11528fd4f467252799ecee24525a7b8771f61f300de7c"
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
      "reports/mindmap-pass/run-2026-12-02-autocomplete/evidence/wedding-budget-calculator/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/run-2026-12-02-autocomplete/evidence/wedding-budget-calculator/model.py",
      "sha256": "TODO: 64-char sha256"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/run-2026-12-02-autocomplete/brief.txt",
        "sha256": "07d0ef971929596e4b2d9df70695fccba926267346bb28cedec18c48460edf56"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/run-2026-12-02-autocomplete/evidence/wedding-budget-calculator/output.json",
      "sha256": "TODO: 64-char sha256"
    }
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/run-2026-12-02-autocomplete/brief.txt`
```
Source: Google Autocomplete mining for https://themodernwallet.com (seeds: retirement calculator, savings goal calculator, emergency fund calculator, net worth calculator, budget calculator). Completions are real live searches; keyword tools lag them, so zero measured volume does not veto a completion on its own.
Unattended run: save the chart to `reports/mindmap-pass/2026-12-02-autocomplete.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.
Completions: every row in reports/keyword-pass/2026-12-02.autocomplete.{retirement-calculator,savings-goal-calculator,emergency-fund-calculator,net-worth-calculator,budget-calculator}.csv, as returned, no pre-filtering. Dedupe against existing pages/git history (true drops only: already shipped, exact duplicates, noise, unsafe). Finance (YMYL) site: conservative claims, no invented tests/measured outcomes.

```
### `reports/mindmap-pass/run-2026-12-02-autocomplete/research/volumes.json`
```
{
 "rows": [
  {
   "keyword": "retirement calculator monte carlo",
   "volume": 210,
   "volume_low": 210,
   "volume_high": 210,
   "kd": "48",
   "cpc": "1.49",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "monte carlo retirement calculator",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "8",
   "cpc": "1.41",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "retirement countdown calculator",
   "volume": 390,
   "volume_low": 390,
   "volume_high": 390,
   "kd": "37",
   "cpc": "1.34",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "retirement calculator countdown",
   "volume": 50,
   "volume_low": 50,
   "volume_high": 50,
   "kd": "33",
   "cpc": "1.02",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "4 percent rule calculator",
   "volume": 590,
   "volume_low": 590,
   "volume_high": 590,
   "kd": "0",
   "cpc": "1.34",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "are retirement calculators accurate",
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
   "keyword": "retirement calculator if i stop contributing",
   "volume": 20,
   "volume_low": 20,
   "volume_high": 20,
   "kd": "0",
   "cpc": "1.98",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 4,
    "corroborates": true
   }
  },
  {
   "keyword": "retirement age calculator",
   "volume": 2900,
   "volume_low": 2900,
   "volume_high": 2900,
   "kd": "81",
   "cpc": "1.02",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "when can i retire calculator",
   "volume": 2400,
   "volume_low": 2400,
   "volume_high": 2400,
   "kd": "71",
   "cpc": "1.08",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "retirement calculator employer match",
   "volume": 10,
   "volume_low": 10,
   "volume_high": 10,
   "kd": "0",
   "cpc": "0.98",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "will my retirement last calculator",
   "volume": 40,
   "volume_low": 40,
   "volume_high": 40,
   "kd": "15",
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
   "keyword": "how long will my retirement savings last calculator",
   "volume": 2900,
   "volume_low": 2900,
   "volume_high": 2900,
   "kd":
```
### `reports/mindmap-pass/run-2026-12-02-autocomplete/research/serp.json`
```
{
 "rows": [
  {
   "keyword": "fers retirement calculator",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [
    "www.opm.gov",
    "www.youtube.com",
    "www.myfeba.org"
   ],
   "featured_snippet": null,
   "top10_domains": [
    "financialfreaks.com",
    "govmoneybenefits.com",
    "www.calcengine.org",
    "wealthynickel.com",
    "www.myfederalretirement.com",
    "fers-calculator.lovable.app",
    "fedcalculator.com",
    "ferspensioncalculator.org",
    "ffcalcs.com"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9,
    "people_also_ask": 1
   },
   "paa": [
    "How much Social Security will I get at age 62?",
    "What is the formula for federal pension?",
    "What is the average Fers retirement?",
    "How much money do you need to retire with $100,000 a year income at age 55?",
    "What percentage of Americans retire with $1,000,000?",
    "How much do you have to make to get $3,000 a month in Social Security?"
   ],
   "related_searches": [],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present, cites www.opm.gov, www.youtube.com, www.myfeba.org",
   "se_results_count": 82
  },
  {
   "keyword": "monte carlo retirement calculator",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [
    "www.portfoliovisualizer.com",
    "indexlongrun.com",
    "www.troweprice.com",
    "truthifi.com",
    "www.investopedia.com",
    "www.portfoliolab.app",
    "content.sharefc.com"
   ],
   "featured_snippet": null,
   "top10_domains": [
    "fc.wealthmsi.com",
    "www.investors.com",
    "evernest-retirement.com",
    "freefincal.com",
    "cambridgeisb.com",
    "www.investglass.com"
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
   "evidence": "AI Overview present, cites www.portfoliovisualizer.com, indexlongrun.com, www.troweprice.com, truthifi.com",
   "se_results_count": 59
  },
  {
   "keyword": "retirement age calculator",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [
    "www.ssa.gov",
    "www.youtube.com",
    "www.aarp.org",
    "www.richify.ai"
   ],
   "featured_snippet": null,
   "top10_domains": [
    "secure.ssa.gov",
    "www.calcularize.com",
    "earlyretirementcalculator.com",
    "jscalc-blog.com",
    "retireagewiz.com",
    "www.toolerz.com",
    "www.calcxml.com",
    "www.oldcalculator.com",
    "www.nymeo.org"
   ],
   "major_domains": [],
   "forum_domains": [],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 9,
    "related_searches": 1
   },
   "paa": [],
   "related_searches": [
    "Class of age calculator",
    "Age calculator university",
    "High school graduation age calculator",
    "Age Wizard",
    "Class of 2021 age",
    "Class of 2017 age",
    "2032 graduation year age"
   ],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present, cites www.ssa.gov, www.youtube.com, www.aarp.org, www.richify.ai",
   "se_results_count": 72
  },
  {
   "keyword": "wedding budget calculator",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overvie
```
### `reports/mindmap-pass/run-2026-12-02-autocomplete/candidate-dispositions.csv`
```
seed,completion,via,disposition,target_or_reason
budget calculator,what budget calculator should i use,question:what,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,what budget calculator is free,question:what,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,what budget calculator do i need,question:what,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,what budget calculator do i use,question:what,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,which budget calculator,question:what,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,what uni budget calculator,question:what,drop,"noise: different intent (college net price, take-home pay, game/crypto, business accounting, brand/format artifact) or exact-duplicate-intent artifact"
budget calculator,what is my budget calculator,question:what,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,what is my house budget calculator,question:what,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,what budget means for me calculator,question:what,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,what is the best budget calculator,question:what,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,how budget calculator,question:how,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,how budget calculator works,question:how,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,how budget calculator works in excel,question:how,covered,"/guides/retirement-calculator-spreadsheet-template/, /guides/net-worth-calculator-spreadsheet-template/ and hub calculators (spreadsheet/template intents)"
budget calculator,how budget calculator is used,question:how,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,what is the formula for budget,question:how,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,why budget calculator is bad,question:why,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,why budget calculator not working,question:why,covered,"/budget/ hub + /budget/50-30-20-budget-calculator/, monthly, zero-based, household, student; /guides/how-to-make-a-budget/"
budget calculator,why budget calculator doesn't work,question:why,c
```
