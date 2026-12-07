# Approved Page Assignment: `/compare/simple-vs-compound-interest/` (`simple-vs-compound-interest`)
- **Action ID:** `A11` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** Simple vs Compound Interest: Formulas and Examples
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the difference between simple and compound interest, and which pays more? [PAA 5/6 on-topic; ac corroborated]
- **Working Answer (Col 11):** Simple interest is charged on the principal only; compound interest is charged on principal plus accumulated interest. $10,000 at 5% for 10 years earns $5,000 simple vs $6,288.95 compounded annually. Shape: figure.
- **Answer Placement (Col 12):** section 1: opening answer to the reader question

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1/3 comparison: 'simple vs compound interest' 3600/mo KD 43 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present.
- **Keyword Evidence:** "Primary 'simple vs compound interest' volume 3600/mo, KD 43; provider SEMRUSH (volume and KD), US database, checked 2026-12-07; Google Autocomplete corroborated live; file reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json."
- **Why New Page / Angle:** coverage_lookup (saved in research/coverage-lookup.txt) and slug scan of src/data found no dedicated page for this pairing at /compare/simple-vs-compound-interest/; existing pages cover it in passing or are neighboring decisions (see inbound links). Recent commits name no page for this topic. Duplicate decision: KEEP, net-new.
- **Intent-Based Our Takeaway:** "Savers want compounding and borrowers want simple interest; check each product statement for its method."

## Eligible Internal & Testing Evidence Pool for Page Type `head-to-head-comparison` (Unranked — Choose Best Option or Combine Multiple)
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
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Former U.S. Army Captain (Military Intelligence, 35D, 2009-2020): Horn of Africa political/economic/threat intelligence; trained 50+ Ugandan and 20+ Tanzanian military officers for Somalia and DRC deployments
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/simple-vs-compound-interest/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/investing/compound-interest-calculator",
    "title": "Compound Interest Calculator",
    "placementInstruction": "Link and call out `/investing/compound-interest-calculator` (Compound Interest Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/elder-care/long-term-care-cost-calculator",
    "title": "Long-Term Care Cost Calculator: What It Costs and Who Pays",
    "placementInstruction": "Link and call out `/elder-care/long-term-care-cost-calculator` (Long-Term Care Cost Calculator: What It Costs and Who Pays) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/mortgage/interest-only-calculator",
    "title": "Interest-Only Mortgage Calculator",
    "placementInstruction": "Link and call out `/mortgage/interest-only-calculator` (Interest-Only Mortgage Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  }
]
```

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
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
    "id": "example-043",
    "publicDescription": "A membership-based healthcare business",
    "relationship": "Client projects",
    "topic": "Healthcare website & acquisition",
    "workSummary": "A website migration plan and rebuilt site, membership/signup integration and continuing SEO work. Present in the active client-update registry.",
    "possibleUses": "Migrating a health site, preserving page structure and URLs, connecting signup flows and running content operations.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A membership-based healthcare business, we saw this exact workflow bottleneck around healthcare website & acquisition...\" or \"As we saw working with A membership-based healthcare business, a tool like this fits best when...\"",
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

## Mandatory 5-Signal Internal Proof Precheck Contract (Enforced on Round-1 `precheck-drafts`)
1. **Paragraph-1 Concrete Numeric Hook WITH Unit (`P1_CONCRETE_NUMBER_RE`):** `introText[0]` (and BOTH `summary` <= 160 chars AND the opening `<p>` of `body_html` when splicing `data/explainers/<slug>.json`) MUST include at least one concrete verified number + unit (`$`, `%`, `days`, `months`, `years`, `hours`, `GB`, `tok/s`, `4B/8B parameter`, etc.; bare statute citations like `10 U.S.C. 2890`, bare unitless scores, and calendar years `19xx`/`20xx` do NOT count).
2. **Top-Half (`<= 45%` offset, `< 40%` target) `>= 160` Word (`180–240` target; `>= 180` on `/companies/*`) 3-Scenario Comparison Model:** Place a 3-scenario internal cost, workload, specification, procurement, or travel-advisory model + structured `table` in Section 1, 2, or 3 grounded 100% in verified primary `SOURCE` facts (zero fabricated hands-on tests).
3. **Explicit Walk-Away Counterexample (`COUNTEREXAMPLE_RE`):** Include `"When to walk away (counterexample): Walk away if..."` / `"Skip <option> if/when..."` / `"when not to use"` / `"what would change our answer"` inside the top-half scenario breakdown.
4. **Matched Site Calculator Link & Wired *Publisher's Take*:** Link any matched site calculator prominently near the scenario table, and on non-medical sites include + register a fresh 2-sentence (`>= 18` words) *Publisher's Take* (`register-reviewer-note`).
5. **Forbidden Loopholes & Excuses:** NEVER emit standalone generic company/doc-reading taglines (`tagline-only-proof`) and NEVER opt out with `"NASA documentation answers..."`, `"Reported GAO findings..."`, `"no price exists"`, `"nothing to calculate"`, or `"records dated, sourced facts about one entity"` on guides, explainers, `/companies/*` profiles, or `/countries/*` safety guides.

## Approved Section Outline
1. **Quick Answer** — Answer the reader question with the P1 number and unit
2. **Simple vs Compound Interest Side by Side** — Structured comparison table of the decisive dimensions
3. **Three Scenarios Compared** — 180-240 word modeled 3-scenario block, top half, with table
4. **When to Walk Away** — Explicit walk-away counterexample and what would change our answer
5. **Our Takeaway** — Intent-based conclusion naming who it fits
6. **FAQ** — Remaining on-topic PAA questions verbatim

## Approved Internal Outbound Links
- {"source": "/compare/simple-vs-compound-interest/", "target": "/investing/compound-interest-calculator/", "section": "Worked example", "anchor": "compound interest calculator", "purpose": "Matched calculator", "inspection": {"path": "src/data/spokes-investing.ts", "sha256": "d32afcaa2216a2a053c7b9ea0ba29e3efb2b66d87e92d865f26073c543f760fd"}}
- {"source": "/compare/simple-vs-compound-interest/", "target": "/guides/compound-interest-formula-excel-google-sheets/", "section": "Formula", "anchor": "compound interest formula", "purpose": "Formula reference", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}

## Reviewer Guardrails (Must Respect)
- F1 (medium): Source these from the FTC/CFPB pages (save to research/sources/ with URL and retrieval date) or omit; keep bank cashier's check fees as 'bank-specific'.
- F2 (medium): WRITE must save a deterministic script plus output beside the run, list inputs/assumptions on-page, mark rates and prices as illustrative assumptions (basis modeled), and compute every published figure from it. No TESTED label, no 'we tested' wording.
- F3 (medium): Add the named calculator links in WRITE; keep inbound links (2 per route) as inspected.
- F4 (medium): Use the Pub 560 self-employed calculation (effective rate 20 percent of net earnings after half of SE tax) only if Pub 560 is saved as a source; otherwise state 'up to 25 percent of eligible compensation, lower for owners' without a derived figure and omit the dollar cap. Quote Roth phase-outs from irs-2026-retirement-limits.txt.
- F5 (medium): Replace with a hook computed from the saved script (e.g. total interest and monthly payment for $50,000 under each path, stated term and rate assumptions), labelled illustrative. Do not state a breakeven rate unless the script derives it.
- F6 (low): No change this run. Carry into the next comparison cycle as an enrichment of /compare/1099-vs-w2/ (add classification section) rather than a new route; do not re-propose the slug as a new page.
- F7 (low): Record as deferred (not permanently dropped) in the comparison cache; retry sourcing next cycle. #11 growth-vs-value (KD46, thin sources) and #7 (exact duplicate) are sound drops.
- F1
- F2
- F3
- F4
- F5
- F6
- F7

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "writer-1",
  "route": "/compare/simple-vs-compound-interest/",
  "readerQuestion": "What is the difference between simple and compound interest, and which pays more? [PAA 5/6 on-topic; ac corroborated]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/approval-manifest.json",
      "sha256": "3a10f09ffc6122c85cb218f9cd59014766585e759a294aacb7e99d086342de5e"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/chart-review.json",
      "sha256": "0bf4bd233ae7cbda9ee57380874cb79524b6d0f577a929384c5acdec55d56925"
    },
    "actionId": "A11"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer in section 1, table and 3-scenario model above the 40% mark",
    "reason": "Reader needs a decision between two defined options; a finite scenario table decides it faster than a widget",
    "readerInputs": [
      "Principal",
      "Rate",
      "Years"
    ],
    "interaction": {
      "decision": "not-useful",
      "reason": "Compound interest calculator already exists and is linked; a static scenario table answers the comparison"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no changing sequence to explain"
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers know compound interest earns more but not how much more, when the two are equal, or what it costs a borrower.",
  "finding": "$10,000 at 5% for 10 years earns $5,000 simple, $6,288.95 compounded annually and $6,470.09 compounded monthly. Over 30 years simple interest is $15,000 versus $33,219.42 compounded annually. A $10,000 card balance at 24% costs $2,400 on principal alone but $2,682.42 with monthly compounding.",
  "conditions": "Illustrative 5% nominal rate and 24% card rate, no deposits or withdrawals, no taxes or fees; compounded values use (1 + r/n)^(nt).",
  "whatWouldChange": "A product that pays interest out in cash (like a brokered CD) or a loan that charges interest only on the outstanding balance changes which method applies.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/simple-vs-compound-interest/cases.json",
    "sha256": "a7e78ec64a6ddfe277832b728d07756a858b57f3d814c6dee8c34949569a741a"
  },
  "caseDecisions": "Retrieved cases.json candidates reviewed: none has honest topical overlap with this consumer-finance question; no client or operator record is used or claimed.",
  "sourceArtifacts": [
    {
      "path": "reports/comparison-content-creator/2026-12-07-brief.md",
      "sha256": "95f25450fa2611e4790776a8ff1a0b7f34fa2fea0f8b8558fa1b34c864e61428"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/coverage-lookup.txt",
      "sha256": "99d35d89b2a3114aa17ddcb90c72d8765afb5c66b0663aa9d8dc0a787521d8d6"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json",
      "sha256": "47a40fd1ad2defc1deb9ea9f60cd9b81c345750ac089526eacb91836addfc9e0"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/investor-compound.txt",
      "sha256": "068b6b645f929e4419565b8e8bf9a59115a6ec0c4fd689f75fecf4c984b74cf5"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-apr.txt",
      "sha256": "a20b0a94ebda7d13f4214a1637f51d78e46e2fbbc7f68673431c3a3dfc47cb46"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/serp/11.json",
      "sha256": "0e30fb164e85807db1c0ec47933ce26d44c3cdc912b391e9914128339524263b"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-compound-interest.txt",
      "sha256": "52516eb08a50b1624f92c86bd98129d499b7b3e2615317f7c7e58c615902fc75"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-simple-vs-precomputed.txt",
      "sha256": "ba60a2a245e381f4785773e5c0b445909df083b657ae763e5965b2d8d7eb923d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/investor-brokered-cds.txt",
      "sha256": "5fa0e139b14bf403df4237ea9ed29d9f7891aafaea586b917dd4e8cf76807eb4"
    }
  ],
  "method": "Simple = P x r x t; compound = P x (1 + r/n)^(n x t) minus P.",
  "units": "USD; percent; years",
  "limitations": "Does not model deposits, taxes, fees, changing rates or auto-loan amortization.",
  "counterexample": "For the first year at 5% with annual compounding, simple and compound interest are equal at $500.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-comparison-run/evidence/simple-vs-compound-interest/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/simple-vs-compound-interest/model.py",
      "sha256": "a7e9c8918dbea229888b2302fa1772ac6cd8793ef3431afed0a68832c3f6ef52"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/investor-compound.txt",
        "sha256": "068b6b645f929e4419565b8e8bf9a59115a6ec0c4fd689f75fecf4c984b74cf5"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-compound-interest.txt",
        "sha256": "52516eb08a50b1624f92c86bd98129d499b7b3e2615317f7c7e58c615902fc75"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-simple-vs-precomputed.txt",
        "sha256": "ba60a2a245e381f4785773e5c0b445909df083b657ae763e5965b2d8d7eb923d"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/investor-brokered-cds.txt",
        "sha256": "5fa0e139b14bf403df4237ea9ed29d9f7891aafaea586b917dd4e8cf76807eb4"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/simple-vs-compound-interest/output.json",
      "sha256": "9217b79b745aa3fe2c5661f8984157af2ec2fd248a71770f24b63dd1e39f27ed"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Does not model deposits, taxes, fees, changing rates or auto-loan amortization.",
    "publicMethod": "In our internal analysis, we modeled three scenarios from the cited sources using a saved deterministic script; inputs and assumptions are listed beside the table.",
    "placement": "Top-half section Three Scenarios Compared, repeated in Our Takeaway"
  },
  "takeaway": "Savers want compounding and borrowers want simple interest; check each product statement for its method.",
  "exclusions": "No TESTED label or testing claim; finance topics excluded from section G; no individualized advice.",
  "unknowns": "Current market rates, personal eligibility.",
  "selectedMedium": "text + comparison table"
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "assumptions": {
    "principal_usd": 10000.0,
    "rate_pct": 5.0,
    "years": 10,
    "note": "Illustrative nominal rate, not an offer. Compounded values use (1 + r/n)^(n*t)."
  },
  "saver_5pct_10yr": {
    "annual": {
      "ending_balance_usd": 16288.95,
      "interest_usd": 6288.95
    },
    "monthly": {
      "ending_balance_usd": 16470.09,
      "interest_usd": 6470.09
    },
    "simple": {
      "ending_balance_usd": 15000.0,
      "interest_usd": 5000.0
    }
  },
  "compounding_edge_usd": {
    "annual_vs_simple": 1288.95,
    "monthly_vs_simple": 1470.09
  },
  "horizon_30yr_5pct": {
    "simple_interest_usd": 15000.0,
    "annual_compound_interest_usd": 33219.42
  },
  "borrower_card_24pct_12mo": {
    "simple_on_principal_usd": 2400.0,
    "monthly_compounding_interest_usd": 2682.42,
    "extra_cost_usd": 282.42
  },
  "short_horizon_counterexample": {
    "one_year_5pct_simple_usd": 500.0,
    "one_year_5pct_annual_compound_usd": 500.0,
    "difference_usd": 0.0,
    "note": "With annual compounding the two methods are equal for the first year."
  },
  "faq_figures": {
    "8pct_10000_1yr_annual_usd": 800.0,
    "8pct_10000_2yr_annual_usd": 1664.0,
    "5000_2yr_12pct_annual_compound_interest_usd": 1272.0,
    "5000_2yr_12pct_simple_interest_usd": 1200.0,
    "5000_2yr_9pct_simple_usd": 900.0,
    "5000_2yr_9pct_compound_usd": 940.5,
    "5000_2yr_9pct_difference_usd": 40.5
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/comparison-content-creator/2026-12-07-brief.md`
```
Source: comparison candidate miner for https://www.themodernwallet.com. Each item is an X-vs-Y, alternatives, successor-vs-predecessor or objective roundup candidate mined from entities this site already covers, and already checked against the site's pages: NEW = no page covers it; PARTIAL = an existing page covers it in passing (enrich that page, never a duplicate). Comparison rows use the `comparison table/database` format; roundups are objective and the business is never a ranked option (`.claude/commands/_roundup-blend.md` §3).
Unattended run: save the chart to `reports/mindmap-pass/2026-12-07-comparison.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.
Topic-selection priority: relevant organic-click growth; commercial value only breaks close ties.

Candidates (format=versus, segment=general):
1. NEW | APR vs APY | kw "apr vs apy" | slug apr-vs-apy
2. NEW | Tax credit vs tax deduction | kw "tax credit vs tax deduction" | slug tax-credit-vs-tax-deduction
3. PARTIAL | Marginal vs effective tax rate | kw "marginal vs effective tax rate" | slug marginal-vs-effective-tax-rate (covered in passing in guides.ts)
4. NEW | RSU vs stock options | kw "rsu vs stock options" | slug rsu-vs-stock-options
5. NEW | ISO vs NSO stock options | kw "iso vs nso" | slug iso-vs-nso-stock-options
6. NEW | Cashier's check vs money order | kw "cashier's check vs money order" | slug cashiers-check-vs-money-order
7. PARTIAL | Debt settlement vs bankruptcy | kw "debt settlement vs bankruptcy" | slug debt-settlement-vs-bankruptcy (passing in guides.ts, comparisons.ts)
8. NEW | Credit freeze vs fraud alert | kw "credit freeze vs fraud alert" | slug credit-freeze-vs-fraud-alert
9. PARTIAL | Mortgage pre-qualification vs pre-approval | kw "prequalification vs preapproval" | slug prequalification-vs-preapproval (guides.ts only)
10. NEW | Employee vs independent contractor | kw "employee vs independent contractor" | slug employee-vs-independent-contractor
11. NEW | Growth vs value investing | kw "growth vs value stocks" | slug growth-vs-value-stocks
12. NEW | ACH transfer vs wire transfer | kw "ach vs wire transfer" | slug ach-vs-wire-transfer
13. NEW | SEP IRA vs Roth IRA | kw "sep ira vs roth ira" | slug sep-ira-vs-roth-ira
14. NEW | Home equity loan vs cash-out refinance | kw "home equity loan vs cash out refinance" | slug home-equity-loan-vs-cash-out-refinance
15. NEW | Cosigner vs co-borrower | kw "cosigner vs co-borrower" | slug cosigner-vs-co-borrower
16. PARTIAL | Simple vs compound interest | kw "simple vs compound interest" | slug simple-vs-compound-interest (spokes-auto.ts passing)
Dropped/cached and DUPLICATE candidates excluded (see reports/comparison-content-creator/cache.json).

```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/coverage-lookup.txt`
```
coverage_lookup: 16 candidate(s) vs 951 repo pages / 982 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1479 past-chart lines

### /compare/apr-vs-apy/  — row - · create new content
keyword: apr vs apy
reader question (new page intent): What is the difference between APR and APY
lookup terms: apr apy   format cues: vs

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /apr-calculator  [in sitemap · (sitemap only) · title fetched live · topic match 0.5 on apr]
    title: APR Calculator: Find the True Cost of a Loan With Fees
    desc:  Calculate the true APR on a loan with fees. A $10,000 loan at 6% with a $300 fee has an 8.06% APR. Solve for the rate from a monthly payment.
- /guides/payday-loan-calculator-explained  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: Payday Loan Calculator Math for the True APR and Fees
    desc:  Calculate the true APR on a payday loan. See how a $15 fee becomes a 391% APR, how rollovers compound borrowing costs, and compare cheaper alternatives.
- /guides/axos-bank-review  [in sitemap · src/data/guides.ts · topic match 0.5 on apy]
    title: Axos Bank Review 2026: High APYs and No Monthly Fees
    desc:  Our Axos Bank review breaks down the Summit Savings APY, Axos Checking fees, FDIC insurance limits, and who should bank somewhere with a branch instead.
- /guides/good-apr-for-credit-card  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: What Counts as a Good APR for a Credit Card in 2026?
    desc:  What's a good APR for a credit card? See the current average APR, how issuers set your rate, the different APR types, and how to qualify for a lower one.
- /investing/high-yield-savings-calculator  [in sitemap · src/data/spokes-investing.ts · topic match 0.5 on apy]
    title: High Yield Savings (HYSA) Calculator: APY Earnings
    desc:  Use this high yield savings calculator to see how much your money earns over time at a given APY, with monthly deposits and compounding.
- /guides/credit-score-for-0-apr-credit-card  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: What Credit Score Do You Need for a 0% APR Card?
    desc:  0% intro APR cards generally need good-to-excellent credit, but income matters too. See the score range to expect and the deferred-interest trap to avoid.
- /guides/0-percent-apr-car-loan-explained  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: When 0% APR Isn't the Best Car Loan Deal
    desc:  How 0% APR car financing works, why it usually requires top-tier credit, and the worked math on when a cash rebate beats it instead.
- /guides/is-splash-financial-a-good-personal-loan-lender  [in sitemap · src/data/guides.ts · topic match 0.5 on apr]
    title: Is Splash Financial a Good Personal Loan Lender? APR & Fees
    desc:  Splash Financial personal loans explained: the real 8.99%-35.99% APR range, the 0%-15% origination fee, the 680 credit score guideline, and cheaper picks.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-23-xtrends.md [table] | Lens 1 direct intent + news-driven (brief bullet 2). Autocomplete (estimate, NOT measured): 'credit card interest cap trump', 'credit card interest cap when does it start' (31 completions). lookup: EXACT SLUG /credit-c
- 2026-11-25-autocomplete.md [table] | lens 1/2: 'debt payoff calculator' cluste
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "apr vs apy",
   "volume": 4400,
   "volume_low": 4400,
   "volume_high": 4400,
   "kd": "28",
   "cpc": "2.53",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "tax credit vs tax deduction",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "47",
   "cpc": "0.68",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 6,
    "corroborates": true
   }
  },
  {
   "keyword": "marginal vs effective tax rate",
   "volume": 1900,
   "volume_low": 1900,
   "volume_high": 1900,
   "kd": "31",
   "cpc": "0.43",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "rsu vs stock options",
   "volume": 1600,
   "volume_low": 1600,
   "volume_high": 1600,
   "kd": "8",
   "cpc": "0.16",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "iso vs nso",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "10",
   "cpc": "0.51",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "cashier's check vs money order",
   "volume": 8100,
   "volume_low": 8100,
   "volume_high": 8100,
   "kd": "36",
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
   "keyword": "credit freeze vs fraud alert",
   "volume": 480,
   "volume_low": 480,
   "volume_high": 480,
   "kd": "31",
   "cpc": "2.86",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "prequalification vs preapproval",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "58",
   "cpc": "2.92",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "growth vs value stocks",
   "volume": 1000,
   "volume_low": 1000,
   "volume_high": 1000,
   "kd": "46",
   "cpc": "0.76",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "ach vs wire transfer",
   "volume": 4400,
   "volume_low": 4400,
   "volume_high": 4400,
   "kd": "27",
   "cpc": "4.48",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "sep ira vs roth ira",
   "volume": 1000,
   "volume_low": 1000,
   "volume_high": 1000,
   "kd": "10",
   "cpc": "1.86",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "home equity loan vs cash out refinance",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "47",
   "cpc": "7.61",
   "source": "semrush",
   "confidence": "high",
   "
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/investor-compound.txt`
```
URL: https://www.investor.gov/introduction-investing/investing-basics/glossary/compound-interest
Final: 200 https://www.investor.gov/introduction-investing/investing-basics/glossary/compound-interest
Retrieved: 2026-12-07T08:07:29.330458Z


 Compound Interest | Investor.gov 
 Skip to main content
 The .gov means it’s official. 
 Federal government websites often end in .gov or .mil. Before sharing sensitive information, make sure you’re on a federal government site.
 The site is secure. 
 The
 https:// 
 ensures that you are connecting to the official website and that any information you provide is encrypted and transmitted securely.
 Investor.gov 
 U.S. Securities and Exchange Commission 
 Search Investor.gov 
 Compound Interest 
 Interest paid on principal and on accumulated interest. 
 Featured Content 
 Take This Month's Quiz 
 Check your knowledge of common math concepts used in investment decision-making in our December quiz!  
 Calculate Your RMD; Use Other Tools 
 Access Investor.gov's required minimum distribution (RMD) calculator, plus other financial tools. 
 Invest for Your Child's Future 
 Learn about Trump Accounts today!   
 Common Scams 
 Learn about common scams reported to the SEC’s Office of Investor Education & Assistance. 
 Never stop learning about investing! Stay up to date with Investor Alerts & Bulletins, Quizzes, and more.  
 Get Email Updates from Investor.gov 
 Sign up for Investor Updates Enter Email Address 
 Return to Top 

```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-apr.txt`
```
URL: https://www.consumerfinance.gov/rules-policy/regulations/1026/22/
Final: 200 https://www.consumerfinance.gov/rules-policy/regulations/1026/22/
Retrieved: 2026-12-07T08:07:29.350271Z

 
 § 1026.22 Determination of annual percentage rate. | Consumer Financial Protection Bureau 
 Skip to main content
 § 1026.22 Determination of annual percentage rate. 
 This version is the current regulation
 View all versions of this regulation 
 Search this regulation 
 Regulation Z
 (a) Accuracy of annual percentage rate. 
 Official interpretation of 22(a) Accuracy of Annual Percentage Rate
 See interpretation of 22(a) Accuracy of Annual Percentage Rate in Supplement I 
 (1) The annual percentage rate is a measure of the cost of credit, expressed as a yearly rate, that relates the amount and timing of value received by the consumer to the amount and timing of payments made. The annual percentage rate shall be determined in accordance with either the actuarial method or the United States Rule method. Explanations, equations and instructions for determining the annual percentage rate in accordance with the actuarial method are set forth in appendix J to this part. An error in disclosure of the annual percentage rate or finance charge shall not, in itself, be considered a violation of this part if: 
 Official interpretation of Paragraph 22(a)(1)
 1. Calculation method. The regulation recognizes both the actuarial method and the United States Rule Method (U.S. Rule) as measures of an exact annual percentage rate. Both methods yield the same annual percentage rate when payment intervals are equal. They differ in their treatment of unpaid accrued interest. 
 2. Actuarial method. When no payment is made, or when the payment is insufficient to pay the accumulated finance charge, the actuarial method requires that the unpaid finance charge be added to the amount financed and thereby capitalized. Interest is computed on interest since in succeeding periods the interest rate is applied to the unpaid balance including the unpaid finance charge. Appendix J provides instructions and examples for calculating the annual percentage rate using the actuarial method. 
 3. U.S. Rule. The U.S. Rule produces no compounding of interest in that any unpaid accrued interest is accumulated separately and is not added to principal. In addition, under the U.S. Rule, no interest calculation is made until a payment is received. 
 4. Basis for calculations. When a transaction involves “step rates” or “split rates” - that is, different rates applied at different times or to different portions of the principal balance - a single composite annual percentage rate must be calculated and disclosed for the entire transaction. Assume, for example, a step-rate transaction in which a $10,000 loan is repayable in 5 years at 10 percent interest for the first 2 years, 12 percent for years 3 and 4, and 14 percent for year 5. The monthly payments are $210.71 during the first 2 years of the term, $220.25 for years 3 and 4, and $222.59 for year 5. The composite annual percentage rate, using a calculator with a “discounted cash flow analysis” or “internal rate of return” function, is 10.75 percent. 
 5. Good faith reliance on faulty calculation tools. Section 1026.22(a)(1) absolves a creditor of liability for an error in the annual percentage rate or finance charge that resulted from a corresponding error in a calculation tool used in good faith by the creditor. Whether or not the creditor's use of
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/serp/11.json`
```
{
 "keyword": "simple vs compound interest",
 "verdict": "winnable",
 "forum_dominated": true,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [
  "www.investopedia.com",
  "www.thrivent.com",
  "www.westernsouthern.com",
  "www.capitalone.com",
  "www.clearviewfcu.org"
 ],
 "featured_snippet": null,
 "top10_domains": [
  "www.answers.com",
  "www.youtube.com",
  "www.investkraft.com",
  "www.youtube.com",
  "compoundinterest.dapplesoft.com",
  "monerohub.io",
  "www.moneyrates.com",
  "www.youtube.com"
 ],
 "major_domains": [],
 "forum_domains": [
  "www.youtube.com",
  "www.youtube.com",
  "www.youtube.com"
 ],
 "serp_feature_mix": {
  "ai_overview": 1,
  "images": 1,
  "organic": 8,
  "people_also_ask": 1
 },
 "paa": [
  "Can simple interest and compound interest be the same?",
  "What is the 8% interest of 10,000 compound interest?",
  "How to differentiate between SI and CI?",
  "What is the difference between simple interest and compound interest on \u20b95000 for 2 years at 9% per annum?",
  "Which pays more interest, simple or compound?",
  "What will be the compound interest on 5000 for 2 years at 12% per annum?"
 ],
 "related_searches": [],
 "recommended_shape": "experience-led / operator-voice or interactive tool \u2014 a vendor explainer will not outrank first-person community answers",
 "evidence": "forum/community results own the SERP (www.youtube.com); AI Overview present, cites www.investopedia.com, www.thrivent.com, www.westernsouthern.com, www.capitalone.com",
 "se_results_count": 82
}

```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-compound-interest.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/how-does-compound-interest-work-en-1683/
Final: 200 https://www.consumerfinance.gov/ask-cfpb/how-does-compound-interest-work-en-1683/
Retrieved: 2026-12-07T09:57:30.283518+00:00

How does compound interest work? | Consumer Financial Protection Bureau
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
Bank accounts and services
last reviewed: NOV 20, 2026
How does compound interest work?
Compound interest is when you earn interest on the money you’ve saved and on the interest you earn along the way.
Here’s an example to help explain compound interest.
Data for your calculations
Explanations
Amount you start with
$1,000
Also called your principal
How much you earn
5 percent
Also called your interest rate, or rate of return
How often you calculate interest
Once a year
Also called your compounding frequency
Amount after the first year
$1,050
Amount you started the year with, plus 5 percent
0.05 x $1,000 = $50
$1,000 + $50 = $1,050
Amount after the second year
$1,102.50
Amount you started the year with, plus 5 percent
0.05 x $1,050 = $52.50
$1,050 + $52.50 = $1,102.50
Increasing the compounding frequency, finding a higher interest rate, and adding to your principal amount are ways to help your savings grow even faster.
You can also crunch numbers using different interest rates, periods of time, and compounding frequencies at the Securities and Exchange Commission’s website
Investor.gov
.
Don't see what you're looking for?
Browse related questions
The interest rate offered for CDs (certificates of deposit) is low. Is there anything I can do about that?
Is it better to pay off the interest or principal on my auto loan?
What is the difference between a mortgage interest rate and an APR?
Learn more about
bank accounts
Search for your question
Search
Searches are limited to 75
characters.
Page last modified
Nov. 25, 2026
@
12:30 PM EST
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
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-simple-vs-precomputed.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/whats-the-difference-between-a-simple-interest-rate-and-precomputed-interest-on-an-auto-loan-en-841/
Final: 200 https://www.consumerfinance.gov/ask-cfpb/whats-the-difference-between-a-simple-interest-rate-and-precomputed-interest-on-an-auto-loan-en-841/
Retrieved: 2026-12-07T09:57:32.449748+00:00

What's the difference between a simple interest rate and precomputed interest on an auto loan? | Consumer Financial Protection Bureau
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
The Consumer Financial Protection Bureau is a 21st centur
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/investor-brokered-cds.txt`
```
URL: https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/brokered-cds-investor-bulletin
Final: 200 https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/brokered-cds-investor-bulletin
Retrieved: 2026-12-07T09:57:32.800771+00:00

Brokered CDs: Investor Bulletin | Investor.gov
Skip to main content
An official website of the United States government
Here’s how you know
Here’s how you know
The .gov means it’s official.
Federal government websites often end in .gov or .mil. Before sharing sensitive information, make sure you’re on a federal government site.
The site is secure.
The
https://
ensures that you are connecting to the official website and that any information you provide is encrypted and transmitted securely.
Investor.gov
U.S. Securities and Exchange Commission
Auxiliary Header
About Us
Contact Us
Follow Us
Glossary
Información en Español
Search Investor.gov
Main navigation
Introduction to Investing
Getting Started
Five Questions to Ask Before You Invest
Understanding Fees
Asset Allocation and Diversification
Investing on Your Own
Working with an Investment Professional
Researching Investments
Investing Basics
Save and Invest
Invest For Your Goals
How Stock Markets Work
Investment Accounts
Investment Products
Glossary
What is Risk?
Role of the SEC
General Resources
Investor Alerts & Bulletins
Publications and Research
Financial Tools & Calculators
Financial Tools
Investment Professional Background Check
EDGAR - Search Company Filings
Fund Analyzer
Retirement Ballpark E$timate
Social Security Retirement Estimator
Calculators
Compound Interest Calculator
Savings Goal Calculator
Required Minimum Distribution Calculator
College Savings Calculator
Protect Your Investments
Fraud
Types of Fraud
How to Avoid Fraud
Resources for Victims
Get Help
Submit Questions and Complaints
Arbitration and Mediation Clinics
Additional Resources
Spotlight
Common Scams
Crypto Assets
HoweyTrade
Never Stop Learning
Public Service Campaign
World Investor Week
Investing Quizzes
Videos
Retirement Toolkit
First Job
Switching Jobs
Employer-Sponsored Plans
Federal Government Plans
Managing Lifetime Income
Senior Specialist Designations
Social Security
Avoiding Retirement Fraud
Information For:
Students
Military
Veterans
Older Investors
Teachers
Youth
Entrepreneurs
Breadcrumb
Home
Introduction to Investing
Investor Alerts and Bulletins
Main navigation (Alerts)
Investor Alerts & Bulletins
Publications and Research
Brokered CDs: Investor Bulletin
Nov. 30, 2023
The SEC’s Office of Investor Education and Advocacy is issuing this Investor Bulletin to inform investors about the potential risks of some certificate of deposit accounts (
CDs
). When looking for a low-risk investment for their hard-earned cash, many investors turn to CDs. In combination with recent market volatility, advertisements for CDs with attractive yields have generated considerable interest. While CDs issued by insured banks are federally insured and generally considered safe, some CDs are more complex and may carry more risk. We discuss these risks below and provide some tips for investors to consider before investing their money in these CDs.
The Basics of CDs
A CD is a special type of deposit account with a bank that typically offers a higher rate of interest than a regular savings account. When you purchase a CD directly from a bank, you invest a fixed sum of money for a fixed period – generally anywhere from six months to five years – and, in exchange, the issuing bank pays you interest, typically at regular intervals. When you cash in or redeem your CD, you receive the money you originally invested plus any accrued interest. If you redeem your CD before it matures, the terms of the CD may require you to pay an “early withdrawal” penalty or forfeit a portion of the interest you earned.
Unlike other investments, CDs issued by federally insured banks feature insurance coverage that protects customers up to a specified amount in the event of the issuing bank’s failure. The Federal Deposit Insurance Corporation (FDIC) provides this deposit insurance (federal deposit insurance) for deposit accounts at FDIC-insured banks. This insurance generally applies to products such as checking and savings accounts, money market deposit accounts, and CDs. Customers are insured up to $250,000 per customer, per insured bank, for each account ownership category. Common example
```


## WRITER ADDENDUM (batch-4, authoritative)

STRUCTURE (mandatory, in this order, as `sections` entries; keep `verdict` as the 'Our Takeaway' field): (1) Quick Answer: direct answer first sentence, then 2 short paragraphs. (2) 'Three Scenarios Compared' IMMEDIATELY after Quick Answer: 180 to 240 words of prose (excluding the table) starting 'In our internal analysis, we modeled three scenarios using [linked sources] and saved the script and output (see our [methodology page](/methodology/))', then list EVERY input and assumption behind the numbers, then a GFM pipe table, then a short paragraph reading the table, then 'When to walk away (counterexample): ...' WITH dollar figures from output.json, all in that same section. (3) Side-by-side detail sections and a 'Who This Comparison Is Not For' section with at least 3 sentences. (4) 'What Would Change Our Answer' section with a DIFFERENT flip condition than the counterexample. (5) FAQ answered ONLY from the facts below, each leading with the direct answer. Prose MUST total 1,700+ words (floor 1,500). Expand every acronym on first use (Annual Percentage Rate (APR), home equity line of credit (HELOC), Consumer Financial Protection Bureau (CFPB), Internal Revenue Service (IRS)) and link every first-mentioned primary source as a markdown link. Title 50 to 60 characters. `verdict` = 'Our Takeaway': 2 to 3 sentences naming it as internal modeling and ending on ONE concrete next action sentence containing the page keyword. No 'Bottom Line' or Conclusion section. FORBIDDEN: 'ask your bank' or 'check with your bank' answers in cells or FAQs (write 'Varies by lender (not published)' only for truly unpublished facts), 'we have no sourced', 'generally better' or 'always' without the condition stated, meta-narration ('this guide covers', 'this breakdown'), filler openers, double punctuation, em-dashes, semicolons, the word 'honest', invented current market rates. Second person 'you'. No client mentions. Ignore the irrelevant merchant-margin JSON and client records above. The Publisher's Take (reviewerNote) is exactly 2 sentences, cites modeled figures with their condition, and names a concrete friction point or who should walk away; no rule stated without its condition.

CLOSED NUMBERS (output.json): $10,000 at 5% for 10 years: simple interest $5,000 (ending $15,000); annual compounding $6,288.95 (ending $16,288.95); monthly compounding $6,470.09 (ending $16,470.09); compounding edge $1,288.95 annual and $1,470.09 monthly. 30 years at 5%: simple $15,000 versus $33,219.42 annual compounding. Borrower view: $10,000 card balance at 24% for 12 months: $2,400 on the principal alone versus $2,682.42 with monthly compounding, an extra $282.42. Counterexample (equal case): in year 1 at 5% with annual compounding simple and compound are both $500, and the gap starts only in year 2. FAQ figures: 8% on $10,000 compounded annually earns $800 in 1 year and $1,664 in 2 years; $5,000 at 12% for 2 years compounded annually earns $1,272 versus $1,200 simple; $5,000 at 9% for 2 years earns $900 simple versus $940.50 compound, a $40.50 difference. P1 hook: $10,000 at 5% for 10 years earns $5,000 in simple interest and $6,288.95 compounded annually.
SOURCE FACTS (only these): [Investor.gov glossary](https://www.investor.gov/introduction-investing/investing-basics/glossary/compound-interest): compound interest is interest paid on principal and on accumulated interest. [CFPB, How does compound interest work?](https://www.consumerfinance.gov/ask-cfpb/how-does-compound-interest-work-en-1683/): compound interest is when you earn interest on money you saved and on interest earned along the way; example $1,000 at 5% compounded once a year is $1,050 after year one and $1,102.50 after year two; increasing compounding frequency, a higher rate, and adding to principal help savings grow faster. [Investor.gov brokered CDs bulletin](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/brokered-cds-investor-bulletin): brokered CDs generally pay simple interest, based only on the original amount, paid out in cash at intervals rather than compounding inside the CD; compound interest is based on the original amount plus accumulated interest; $1,000 at 5% for 5 years is $1,250 simple versus $1,276.28 compound, an extra $26.28. [CFPB, simple interest vs precomputed interest on an auto loan](https://www.consumerfinance.gov/ask-cfpb/whats-the-difference-between-a-simple-interest-rate-and-precomputed-interest-on-an-auto-loan-en-841/): for an auto loan, simple interest is calculated on the outstanding balance daily or monthly, so paying down principal lowers interest, and it is far more common; precomputed interest adds the interest at the start, so extra payments do not reduce interest owed. IMPORTANT: say that auto-loan 'simple interest' is calculated on the outstanding balance and differs from the savings-account sense of simple interest (principal only). Our formula P x r x t is our own calculation. Do NOT claim all loans use simple interest.
LINKS (markdown, in body): [compound interest calculator](/investing/compound-interest-calculator/) near the table; [credit card interest calculator](/credit-card-interest-calculator/); [compound interest formula in Excel and Google Sheets](/guides/compound-interest-formula-excel-google-sheets/); [APR vs APY](/compare/apr-vs-apy/); [how savings account interest is calculated](/guides/how-is-savings-account-interest-calculated/). calculatorLinks: the compound interest calculator and the credit card interest calculator. relatedComparisons: ["apr-vs-apy"].
FAQ (6, sentence case): Can simple interest and compound interest be the same? (yes in year 1 with annual compounding or when interest is paid out); What is the 8% interest of $10,000 compound interest?; How do you differentiate between simple and compound interest?; What is the difference between simple and compound interest on $5,000 for 2 years at 9%?; Which pays more interest, simple or compound? (conditional: compound pays more when interest stays in the account and the term exceeds one compounding period); What will be the compound interest on $5,000 for 2 years at 12%?.
