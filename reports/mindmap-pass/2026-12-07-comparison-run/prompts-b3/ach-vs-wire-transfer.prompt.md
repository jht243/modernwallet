# Approved Page Assignment: `/compare/ach-vs-wire-transfer/` (`ach-vs-wire-transfer`)
- **Action ID:** `A8` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** ACH vs Wire Transfer: Speed, Cost and Reversibility
- **Page Type / Format / Medium:** comparison | comparison table/database | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the difference between ACH and a wire transfer? [PAA 5/6 on-topic; ac corroborated]
- **Working Answer (Col 11):** ACH is a batch network (low cost, can be returned); Fedwire transfers are real time and final and irrevocable once processed. Shape: pick with boundary.
- **Answer Placement (Col 12):** section 1: opening answer to the reader question

## Demand & Differentiation Context
- **Problem / Gap:** Lens 1/3 comparison: 'ach vs wire transfer' 4400/mo KD 27 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present.
- **Keyword Evidence:** "Primary 'ach vs wire transfer' volume 4400/mo, KD 27; provider SEMRUSH (volume and KD), US database, checked 2026-12-07; Google Autocomplete corroborated live; file reports/mindmap-pass/2026-12-07-comparison-run/research/keyword-volumes.json."
- **Why New Page / Angle:** coverage_lookup (saved in research/coverage-lookup.txt) and slug scan of src/data found no dedicated page for this pairing at /compare/ach-vs-wire-transfer/; existing pages cover it in passing or are neighboring decisions (see inbound links). Recent commits name no page for this topic. Duplicate decision: KEEP, net-new.
- **Intent-Based Our Takeaway:** "ACH for routine, recurring and low-cost payments; wire for large time-critical payments to verified payees."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/ach-vs-wire-transfer/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/elder-care/long-term-care-cost-calculator",
    "title": "Long-Term Care Cost Calculator: What It Costs and Who Pays",
    "placementInstruction": "Link and call out `/elder-care/long-term-care-cost-calculator` (Long-Term Care Cost Calculator: What It Costs and Who Pays) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/estate-planning/living-trust-cost-calculator",
    "title": "Living Trust Cost Calculator: RLT, ILIT, and Irrevocable Trusts",
    "placementInstruction": "Link and call out `/estate-planning/living-trust-cost-calculator` (Living Trust Cost Calculator: RLT, ILIT, and Irrevocable Trusts) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/investing/how-much-can-i-withdraw-calculator",
    "title": "How Much Can I Withdraw in Retirement?",
    "placementInstruction": "Link and call out `/investing/how-much-can-i-withdraw-calculator` (How Much Can I Withdraw in Retirement?) prominently near your top-half scenario table so readers can test their own numbers."
  }
]
```

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
  {
    "id": "example-037",
    "publicDescription": "A financial-management and professional-referral business",
    "relationship": "Client projects",
    "topic": "Professional referral & client workflows",
    "workSummary": "A client-intake application and a proposed professional-network search and referral tool. Project code and a referral-tool proposal/invoice trail are present.",
    "possibleUses": "Client onboarding, controlled-access workflows, referral matching and turning an existing professional network into searchable records.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A financial-management and professional-referral business, we saw this exact workflow bottleneck around professional referral & client workflows...\" or \"As we saw working with A financial-management and professional-referral business, a tool like this fits best when...\"",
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
2. **ACH vs Wire Transfer Side by Side** — Structured comparison table of the decisive dimensions
3. **Three Scenarios Compared** — 180-240 word modeled 3-scenario block, top half, with table
4. **When to Walk Away** — Explicit walk-away counterexample and what would change our answer
5. **Our Takeaway** — Intent-based conclusion naming who it fits
6. **FAQ** — Remaining on-topic PAA questions verbatim

## Approved Internal Outbound Links
- {"source": "/compare/ach-vs-wire-transfer/", "target": "/compare/cashiers-check-vs-money-order/", "section": "Alternatives", "anchor": "cashier's check vs money order", "purpose": "Sibling run page", "inspection": {"path": "src/data/comparisons.ts", "sha256": "a3cd9fbb46167d5f98988e388604876421debc8c6fd9f12193ffb4fc9bffe85b"}}
- {"source": "/compare/ach-vs-wire-transfer/", "target": "/guides/what-happens-when-your-bank-fails/", "section": "Safety", "anchor": "bank failure guide", "purpose": "Related", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}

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
  "route": "/compare/ach-vs-wire-transfer/",
  "readerQuestion": "What is the difference between ACH and a wire transfer? [PAA 5/6 on-topic; ac corroborated]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/approval-manifest.json",
      "sha256": "3a10f09ffc6122c85cb218f9cd59014766585e759a294aacb7e99d086342de5e"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/chart-review.json",
      "sha256": "0bf4bd233ae7cbda9ee57380874cb79524b6d0f577a929384c5acdec55d56925"
    },
    "actionId": "A8"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer in section 1, table and 3-scenario model above the 40% mark",
    "reason": "Reader needs a decision between two defined options; a finite scenario table decides it faster than a widget",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Finite comparison"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no changing sequence to explain"
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers do not know which rail fits a rent payment, a payroll run or a closing, or how a missed cutoff changes timing.",
  "finding": "Fedwire transfers are immediate, final and irrevocable once processed, with a 6:45 p.m. ET deadline for third-party transfers. ACH sends batches, can take days and can be returned. A $1,800 rent payment is 12 ACH payments ($21,600) a year; a 25-employee payroll of $2,400 net each is 1 ACH batch ($60,000) versus 25 wires; a $60,000 closing wire started at 6:50 p.m. ET Friday misses the deadline and waits 50.17 hours for the Sunday 9:00 p.m. ET opening.",
  "conditions": "Federal Reserve and CFPB pages retrieved 2026-12-07; amounts illustrative; bank fees and deadlines not modeled; only the Fedwire deadline is used.",
  "whatWouldChange": "A bank ACH amount limit below the payment, or a payee you cannot verify, would change the pick.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/ach-vs-wire-transfer/cases.json",
    "sha256": "5173108472dd566b8c4f316cfc9a76ecbbdd5cd83d2068a49be9a03f4802d1d4"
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
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/fed-ach.txt",
      "sha256": "fbc49039e544345ed11c19e6d73d5e2b398ec87c4a73fddc3fc8eb307e6b6beb"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/fed-wire.txt",
      "sha256": "8e7839d9815c5ed5db715e77451ebea32931508314bb8c4082289d4a41f4797d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/serp/8.json",
      "sha256": "4fece740853015a94aff68b5e27a3beba92fe0da7cb3991010e382f19581460e"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-what-is-ach.txt",
      "sha256": "a213a90c1f2508c7e8533c54d6b51cef316d97ee710a07c91c6f53d7a70f9f35"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-money-transfer-faq.txt",
      "sha256": "4a0e19975158a806e4320ddbfd354da8df7af2132dc2b11da879f0024b8d6976"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/occ-cashiers-check-tips.txt",
      "sha256": "168d21b434415f5ca0cd17c07e61bfd936e9c2955e2f8cdafe75b2488dc0f31c"
    }
  ],
  "method": "Counts and elapsed hours computed from the stated deadline and opening times.",
  "units": "USD; payments; hours",
  "limitations": "Excludes fees, bank cutoffs, same-day ACH windows, international transfers and card networks.",
  "counterexample": "Wiring $60,000 to a payee you have not verified exposes $60,000 because the bank cannot recover a wire.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-comparison-run/evidence/ach-vs-wire-transfer/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/ach-vs-wire-transfer/model.py",
      "sha256": "731360d9aa524dd8e8415802b3bf3daf106c137a4ae7b6f26aef77accf63886c"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/fed-wire.txt",
        "sha256": "8e7839d9815c5ed5db715e77451ebea32931508314bb8c4082289d4a41f4797d"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/fed-ach.txt",
        "sha256": "fbc49039e544345ed11c19e6d73d5e2b398ec87c4a73fddc3fc8eb307e6b6beb"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-what-is-ach.txt",
        "sha256": "a213a90c1f2508c7e8533c54d6b51cef316d97ee710a07c91c6f53d7a70f9f35"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-money-transfer-faq.txt",
        "sha256": "4a0e19975158a806e4320ddbfd354da8df7af2132dc2b11da879f0024b8d6976"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-comparison-run/research/sources/occ-cashiers-check-tips.txt",
        "sha256": "168d21b434415f5ca0cd17c07e61bfd936e9c2955e2f8cdafe75b2488dc0f31c"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-07-comparison-run/evidence/ach-vs-wire-transfer/output.json",
      "sha256": "7e9f2b3f101b689192a6a641f8fb39f698f24936510947edf41b76c74d7d1920"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Excludes fees, bank cutoffs, same-day ACH windows, international transfers and card networks.",
    "publicMethod": "In our internal analysis, we modeled three scenarios from the cited sources using a saved deterministic script; inputs and assumptions are listed beside the table.",
    "placement": "Top-half section Three Scenarios Compared, repeated in Our Takeaway"
  },
  "takeaway": "ACH for routine, recurring and low-cost payments; wire for large time-critical payments to verified payees.",
  "exclusions": "No TESTED label or testing claim; finance topics excluded from section G; no individualized advice.",
  "unknowns": "Bank terms, personal eligibility.",
  "selectedMedium": "text + comparison table"
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "assumptions": {
    "fedwire_third_party_deadline_et": "18:45",
    "fedwire_close_et": "19:00",
    "fedwire_opens_for_monday_et": "Sunday 21:00",
    "bank_fees": "bank-specific, not sourced, not modeled",
    "note": "Only the Federal Reserve deadline is modeled; a bank can set its own earlier deadline."
  },
  "rent_1800_monthly": {
    "payment_usd": 1800,
    "payments_per_year": 12,
    "annual_total_usd": 21600,
    "network": "ACH",
    "wire_instructions_needed_per_year": 12
  },
  "payroll_batch": {
    "employees": 25,
    "net_pay_each_usd": 2400,
    "batch_total_usd": 60000,
    "ach_instructions": 1,
    "wire_instructions": 25,
    "wire_instructions_per_year_biweekly": 650,
    "ach_instructions_per_year_biweekly": 26
  },
  "closing_wire_60000": {
    "amount_usd": 60000,
    "initiated_friday_1830_before_deadline": true,
    "settles_same_business_day": true,
    "initiated_friday_1850_after_deadline": true,
    "next_fedwire_opening": "Sunday 21:00 ET (for Monday business day)",
    "hours_from_1850_friday_to_sunday_open": 50.17,
    "minutes_late_vs_deadline": 5
  },
  "exposure": {
    "unverified_payee_wire_exposure_usd": 60000,
    "note": "A wire is final and irrevocable once processed (Federal Reserve); the OCC says a wire cannot be recovered by the bank."
  },
  "limit_flip": {
    "example_ach_limit_usd": 25000,
    "payment_usd": 60000,
    "payments_needed_under_limit": 3,
    "note": "CFPB says a bank may set an ACH amount limit; the $25,000 limit is an illustrative assumption, not a published bank limit."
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
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/fed-ach.txt`
```
URL: https://www.federalreserve.gov/paymentsystems/fedach_about.htm
Final: 200 https://www.federalreserve.gov/paymentsystems/fedach_about.htm
Retrieved: 2026-12-07T08:07:29.394659Z

﻿ 
 Federal Reserve Board - Automated Clearinghouse Services 
 Skip to main content 
 An official website of the United States Government Here's how you know Official websites use .gov A .gov website belongs to an official government organization in the United States. Secure .gov websites use HTTPS A lock ( Lock Locked padlock icon ) or https:// means you've safely connected to the .gov website. Share sensitive information only on official, secure websites. 
 Back to Home 
 Board of Governors of the Federal Reserve System 
 Stay Connected 
 Federal Reserve Facebook Page 
 Federal Reserve Instagram Page 
 Federal Reserve YouTube Page 
 Federal Reserve Flickr Page 
 Federal Reserve LinkedIn Page 
 Federal Reserve Threads Page 
 Federal Reserve X Page 
 Federal Reserve Bluesky Page 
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
 Main Menu Toggle Button 
 Sections 
 Search Toggle Button 
 Search 
 Search Submit Button 
 Submit 
 Home 
 Payment Systems 
 Automated Clearinghouse Services
 Chapters -->
 Data 
 The automated clearinghouse (ACH) system is a nationwide network through which depository institutions send each other batches of electronic credit and debit transfers. The direct deposit of payroll, social security benefits, and tax refunds are typical examples of ACH credit transfers. The direct debiting of mortgages and utility bills are typical examples of ACH debit transfers. While the ACH network was originally used to process mostly recurring payments, the network is today being used extensively to process one-time debit transfers, such as converted check payments and payments made over the telephone and Internet. 
 The Reserve Banks and Electronic Payments Network (EPN) are the two national ACH operators. As an ACH operator, the Reserve Banks receive files of ACH payments from originating depository financial institutions, edit and sort the payments, deliver the payments to receiving depository financial institutions, and settle the payments by crediting and debiting the depository financial institutions' settlement accounts. The Reserve Banks and EPN rely on each other to process interoperator ACH payments--that is, payments in which the originating depository financial institution and the receiving depository financial institution are served by different operators. These interoperator payments are settled by the Reserve Banks. 
 Network Statistics (Nacha website) 
 Reports to Congress 
 Report to the Congress on the Use of the Automated Clearinghouse System for Remittance Transfers to Foreign Countries 
 2019 Report (PDF) | 2017 Report (PDF) | 2015 Report (PDF) | 2013 Report (PDF) | 2011 Report (PDF) 
 Same-day ACH 
 The Board and Reserve Banks provided comment on Nacha’s October 8, 2024 request for comment on proposed rules to expand same-day ACH. 
 Board Staff Comment Letter – December 13, 2024 (PDF) 
 Reserve Banks’ Staff Comment Letter – December 13, 2024 (PDF) 
 On December 23, 2019, the Board approved modifications to the Federal Reserve Banks' National Settlement Service and Fedwire ® Funds Service to support enhancements to the same-day ACH service. On September 25, 2020, the Board
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/fed-wire.txt`
```
URL: https://www.federalreserve.gov/paymentsystems/fedfunds_about.htm
Final: 200 https://www.federalreserve.gov/paymentsystems/fedfunds_about.htm
Retrieved: 2026-12-07T08:07:29.152469Z

﻿ 
 Federal Reserve Board - Fedwire Funds Services 
 Skip to main content 
 An official website of the United States Government Here's how you know Official websites use .gov A .gov website belongs to an official government organization in the United States. Secure .gov websites use HTTPS A lock ( Lock Locked padlock icon ) or https:// means you've safely connected to the .gov website. Share sensitive information only on official, secure websites. 
 Back to Home 
 Board of Governors of the Federal Reserve System 
 Stay Connected 
 Federal Reserve Facebook Page 
 Federal Reserve Instagram Page 
 Federal Reserve YouTube Page 
 Federal Reserve Flickr Page 
 Federal Reserve LinkedIn Page 
 Federal Reserve Threads Page 
 Federal Reserve X Page 
 Federal Reserve Bluesky Page 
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
 Main Menu Toggle Button 
 Sections 
 Search Toggle Button 
 Search 
 Search Submit Button 
 Submit 
 Home 
 Payment Systems 
 Fedwire Funds Services
 Chapters -->
 Data and Additional Information 
 The Federal Reserve Banks provide the Fedwire Funds Service, a real-time gross settlement system that enables participants to initiate funds transfer that are immediate, final, and irrevocable once processed. Depository institutions and certain other financial institutions that hold an account with a Federal Reserve Bank are eligible to participate in the Fedwire Funds Services. In 2008, approximately 7,300 participants made Fedwire funds transfers. The Fedwire Funds Service is generally used to make large-value, time-critical payments. 
 The Fedwire Funds Service is a credit transfer service. Participants originate funds transfers by instructing a Federal Reserve Bank to debit funds from its own account and credit funds to the account of another participant. Participants may originate funds transfers online, by initiating a secure electronic message, or off line, via telephone procedures. 
 The Fedwire Funds Service business day begins at 9:00 p.m. eastern time (ET) on the preceding calendar day and ends at 7:00 p.m. ET, Monday through Friday, excluding designated holidays. For example, the Fedwire Funds Service opens for Monday at 9:00 p.m. on the preceding Sunday. The deadline for initiating transfers for the benefit of a third party (such as a bank's customer) is 6:45 p.m. ET each business day. Under certain circumstances, Fedwire Funds Service operating hours may be extended by the Federal Reserve Banks. 
 For further information about Fedwire Funds Service, please see the Fedwire Funds Service page on the Federal Reserve Financial Services website. 
 Back to Top 
 Last Update:
 June 25, 2024
 /paymentsystems/fedfunds_data.htm /paymentsystems/fedfunds_coreprinciples.htm -->
 
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/serp/8.json`
```
{
 "keyword": "ach vs wire transfer",
 "verdict": "winnable",
 "forum_dominated": false,
 "ai_overview_present": true,
 "ai_overview_cited_domains": [
  "www.reddit.com",
  "plaid.com",
  "www.chase.com",
  "www.citi.com",
  "quickbooks.intuit.com",
  "agcu.org",
  "www.investopedia.com"
 ],
 "featured_snippet": null,
 "top10_domains": [
  "www.patriotsoftware.com",
  "gocardless.com",
  "www.cnbtn.com",
  "trustpair.com",
  "blog.mscu.net",
  "www.linkedin.com",
  "corp.sertifi.com"
 ],
 "major_domains": [],
 "forum_domains": [
  "www.linkedin.com"
 ],
 "serp_feature_mix": {
  "ai_overview": 1,
  "organic": 9,
  "people_also_ask": 1,
  "related_searches": 1
 },
 "paa": [
  "What is the difference between an electronic funds transfer (EFT) and a bank wire transfer?",
  "Can wire transfers be reversed?",
  "Is Zelle considered a wire transfer?",
  "What is a wire transfer?",
  "Is a wire transfer the same as ACH?",
  "What are the disadvantages of wire transfer?"
 ],
 "related_searches": [
  "Ibt vs ach crowncoins",
  "Skrill"
 ],
 "recommended_shape": "standard article/guide is viable",
 "evidence": "AI Overview present, cites www.reddit.com, plaid.com, www.chase.com, www.citi.com",
 "se_results_count": 68
}

```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-what-is-ach.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/what-is-an-ach-transaction-en-1065/
Final: 200 https://www.consumerfinance.gov/ask-cfpb/what-is-an-ach-transaction-en-1065/
Retrieved: 2026-12-07T09:25:53.126697+00:00

What is an ACH transaction? | Consumer Financial Protection Bureau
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
Money transfers
last reviewed: AUG 28, 2026
What is an ACH transaction?
An ACH transaction is an electronic money transfer made between banks and credit unions across a network called the Automated Clearing House (ACH).
ACH is used for all kinds of money transfers, including direct deposit of paychecks and monthly debits for routine payments. Businesses often allow you to pay bills via ACH by providing your account number and bank routing number. Some online payment services also conduct transactions via ACH, including online bill payment services through banks and credit unions.
Are ACH payments faster than other payment types?
It’s possible for ACH payments to clear quickly, even on the same day they are entered, on business days during business hours. That might not mean a transaction you make through ACH is completed on the same day you enter it. Because of the way ACH transactions are processed and because the network must guard against fraud and money laundering, payments can take days to complete.
Your bank or credit union might have a limit on the amount you can transfer, and they might charge you a fee for each transaction. ACH transactions can “bounce,” or be returned for nonpayment, if there is not enough money in the account.
Don't see what you're looking for?
Browse related questions
Can I use the Automated Clearing House (ACH) network to transfer funds abroad?
What is a demand draft, telephone check, or preauthorized draft?
How do I get my money back after I discover an unauthorized transaction or money missing from my bank account?
Learn more about
money transfers
Search for your question
Search
Searches are limited to 75
characters.
Page last modified
Aug. 31, 2026
@
12:05 PM EDT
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
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/cfpb-money-transfer-faq.txt`
```
URL: https://www.consumerfinance.gov/consumer-tools/money-transfers-revisions-sept-2023/money-transfer-frequently-asked-questions/
Final: 200 https://www.consumerfinance.gov/consumer-tools/money-transfers-revisions-sept-2023/money-transfer-frequently-asked-questions/
Retrieved: 2026-12-07T09:25:53.480946+00:00

Money transfer frequently asked questions | Consumer Financial Protection Bureau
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
Money transfers (Sept 2023 revisions)
Navigate this section
Money transfers key terms
Money transfer frequently asked questions
Money transfer frequently asked questions
What are money and remittance transfers? And how do they work? Learn more about transferring money from the United States to other countries and your consumer protections.
General questions about sending money
What is a wire transfer?
Wire transfers move money electronically from one bank account to another. They can be domestic (between two U.S. accounts) or between a U.S. and international account.
A wire transfer is a common way to electronically move money from one person to another. The two main types of wire transfers are international and domestic.
In general, the majority of wire transfers made by consumers from the United States to other countries are "
remittance transfers
" under federal law and come with certain consumer protections if you send them through remittance-transfer providers.
When you transfer money from one bank or credit union account to another within the United States, it’s likely done through a domestic wire transfer.
If you have a problem with your wire transfer, contact the company right away and explain the issue. You can also
submit a complaint to the CFPB
.
What is an ACH?
An ACH is an electronic fund transfer made between banks and credit unions across what is called the Automated Clearing House network.
ACH is used for all kinds of fund transfer transactions, including direct deposit of paychecks and monthly debits for routine payments. Merchants often enable consumers to pay bills via ACH by providing an account number and bank routing number. A number of online payment services also conduct transactions via ACH, including most banks and credit unions’ online bill payment services.
While many ACH payments clear quickly, because of the way in which an ACH is processed and precautions against fraud and money laundering, transactions can sometimes take several days to complete.
ACH transactions can trigger a return notification if there are insufficient funds in the account.
Can I cancel a money transfer?
You may be able to cancel a money transfer but it depends on the circumstances. If you would like to cancel a transfer, review your contract and receipt, and contact the company immediately.
If you sent money internationally, you have the right to cancel the transfer at no cost if it meet
```
### `reports/mindmap-pass/2026-12-07-comparison-run/research/sources/occ-cashiers-check-tips.txt`
```
URL: https://www.occ.gov/news-issuances/news-releases/2007/nr-occ-2007-3.html
Final: 200 https://www.occ.gov/news-issuances/news-releases/2007/nr-occ-2007-3.html
Retrieved: 2026-12-07T09:20:14.901659+00:00

OCC Offers Tips to Help Consumers Avoid Cashier's Check Fraud | OCC
Skip to main content
An official website of the United States government
Careers
Quick Access
Most Requested
Bank Secrecy Act (BSA)
Contact Us
Community Reinvestment Act (CRA)
Comptroller's Handbook
Corporate Applications Search
Enforcement Action Search
Financial Institution Lists
Newsroom
Third-Party Relationships: Interagency Guidance on Risk Management
More OCC Websites
BankNet.gov
Find resources for bankers.
HelpWithMyBank.gov
Get answers to banking questions.
Careers
Join one of the best places to work.
-->
Search
Top Searches
File a Bank Complaint
Bank Lists
Enforcement Actions
Jobs
Comptroller's Handbook
-->
More Search Tools
Financial Institution Search
CRA Performance Evaluations Search
Enforcement Actions Search
Corporate Applications Search (CAS)
​
Search
Menu
Menu
About
About Overview
Who We Are
Comptroller
Leadership
Organization
Office Locations
History
What We Do
Annual Report
Key Data & Statistics
Careers
Connect With Us
Contact the OCC
Locations
Media Resources
Doing Business with the OCC
Freedom of Information Act (FOIA)
OCC Outreach
Public Comments
Legislative Affairs
Consumer Information
BankNet
OCC Alumni
Whistleblower Reporting
Licensing Office Contacts
News & Events
News & Events Overview
Newsroom
News Releases
Bulletins
Speeches
Congressional Testimonies
Advisory Letters
News & Issuances By Year
Events
Digital Media Library
Media Resources
News & Issuance Archive
Rescinded Issuances
Publications & Resources
Publications & Resources Overview
Publications
Comptroller's Handbook
Comptroller's Licensing Manual
Mortgage Metrics Report
Semiannual Risk Perspective
All Publications
Tools
BankNet
Corporate Applications Search (CAS)
Financial Institution Search
All Tools
Forms
Dodd-Frank Act Stress Test
Licensing Filing Forms
Suspicious Activity Report (SAR) Program
All Forms
Information For...
Bankers and Bank Directors
Bank Customers
Media Representatives
OCC Alumni
Topics
Topics Overview
Supervision & Examination
Bank Management
Bank Operations
Bank Secrecy Act (BSA)
Capital
Capital Markets
Community Reinvestment Act (CRA)
Consumer Compliance
Credit
Dispute Resolution
Examinations
Financial Technology
International Banking
Economics
On Point
Economic Snapshot Reports
OCC Working Papers
Moments in History
Laws & Regulations
OCC Regulations
Enforcement Actions
Interpretations & Precedents
Litigation
Charters & Licensing
Comptroller's Licensing Manual
Corporate Application Search (CAS)
De Novos
Digital Assets Licensing Applications
Financial Institution Lists
Genius Act
Interpretations & Decisions
Licensing Filing Forms
Public Comments on Applications
Weekly Bulletin
Consumers & Communities
Community Development
Community Reinvestment Act (CRA)
Consumer Protection
Financial Literacy
Strategic Partnerships
Project REACh
Public Bank Information
An official website of the
United States government
Home
News & Events
Newsroom
News Release 2007-3
|
January 16, 2007
OCC Offers Tips to Help Consumers Avoid Cashier's Check Fraud
Share This Page:
WASHINGTON—The Office of the Comptroller of the Currency issued an advisory today that provides advice to help consumers avoid becoming victims of scams involving cashier's checks.
The consumer advisory was issued in response to a growing incidence of scams involving cashier's checks. In most of these cases, individuals receive a cashier's check and are asked to deposit the check into their account, wait until funds become available and then wire some part of the funds from their account to a third party, often in a foreign country.
Although the amount of a cashier's check quickly becomes "available" for withdrawal by the consumer after the consumer deposits the check, these funds do not belong to the consumer if the check proves to be fraudulent. It may take weeks to discover that a cashier's check is fraudulent. In the meantime, the consumer may have irrevocably wired the funds to a scam artist or otherwise used the funds—only to find out later, when the fraud is detected—that the consumer owes the bank the full amount of the cashier's check that had been deposited.
A cashier's check is an instrument issued and sold by a bank, and is a direct obligation of the bank. For decades, cashier's checks ha
```


## WRITER ADDENDUM (batch-3, authoritative)

STRUCTURE (mandatory, in this order, as `sections` entries; keep `verdict` as the 'Our Takeaway' field): (1) Quick Answer: direct answer first sentence, then 2 short paragraphs. (2) 'Three Scenarios Compared' IMMEDIATELY after Quick Answer: 180 to 240 words of prose (excluding the table) starting 'In our internal analysis, we modeled three scenarios using [linked sources] and saved the script and output (see our [methodology page](/methodology/))', then list EVERY input and assumption behind the numbers, then a GFM pipe table of the scenarios, then a 'When to walk away (counterexample): ...' paragraph WITH dollar or count figures from output.json, all inside that same section. (3) Side-by-side detail sections and a 'Who This Comparison Is Not For' section. (4) 'What Would Change Our Answer' section with a DIFFERENT flip condition than the counterexample. (5) FAQ answered ONLY from the facts below, each leading with the direct answer. Prose MUST total 1,700+ words (floor 1,500) of real substance. Expand every acronym on first use and link every first-mentioned primary source as a markdown link to the URL given. Title 50 to 60 characters. The `verdict` field is 'Our Takeaway': 2 to 3 sentences naming it as internal modeling and ending on ONE concrete next action sentence containing the page keyword. No 'Bottom Line' or Conclusion section. FORBIDDEN: 'ask your bank' or 'check with your bank' style answers inside table cells or FAQ answers (write 'Varies by bank (not published)' only where a fact is truly unpublished), the phrases 'we have no sourced', 'generally better' or 'always' without the condition stated beside them, meta-narration such as 'this guide covers', filler openers, double punctuation, em-dashes, semicolons, the word 'honest'. Second person 'you'. No client mentions. Ignore the irrelevant merchant-margin JSON and client records above. The Publisher's Take (reviewerNote) is exactly 2 sentences, cites modeled figures from output.json, names a concrete friction point or who should walk away, and states no rule without its condition.

CLOSED NUMBERS (output.json): Rent $1,800 monthly: 12 ACH payments a year = $21,600. Payroll: 25 employees at $2,400 net each = $60,000 batch, 1 ACH batch instruction vs 25 wire instructions per pay date (650 wire instructions vs 26 ACH batches a year if paid biweekly). Closing wire $60,000: Fedwire third-party deadline 6:45 p.m. ET each business day; initiated Friday 6:30 p.m. ET it can go that business day; initiated Friday 6:50 p.m. ET (5 minutes late) it waits 50.17 hours until the Fedwire opening for Monday at 9:00 p.m. ET Sunday. Exposure: a wire to an unverified payee puts the full $60,000 at risk. Limit flip: if your bank sets an ACH amount limit of $25,000 (illustrative assumption, not a published limit), a $60,000 payment needs 3 ACH payments or one wire. P1 hook: Fedwire settles in real time and is final and irrevocable, with a 6:45 p.m. ET deadline for third-party transfers each business day.
SOURCE FACTS (only these): [Federal Reserve, Fedwire Funds Service](https://www.federalreserve.gov/paymentsystems/fedfunds_about.htm): real-time gross settlement system; transfers are immediate, final and irrevocable once processed; generally used for large-value, time-critical payments; participants are depository institutions with Federal Reserve accounts; business day begins 9:00 p.m. ET on the preceding calendar day and ends 7:00 p.m. ET Monday through Friday excluding designated holidays; the deadline for third-party transfers (such as a bank's customer) is 6:45 p.m. ET; hours may be extended in some circumstances. [Federal Reserve, Automated Clearinghouse Services](https://www.federalreserve.gov/paymentsystems/fedach_about.htm): ACH is a nationwide network through which depository institutions send each other batches of electronic credit and debit transfers; payroll direct deposit, Social Security benefits and tax refunds are typical credit examples; mortgage and utility debits are typical debit examples; used for one-time debits too; the Reserve Banks and Electronic Payments Network (EPN) are the two national operators. [CFPB, What is an ACH transaction?](https://www.consumerfinance.gov/ask-cfpb/what-is-an-ach-transaction-en-1065/): ACH payments can clear quickly, even the same day on business days during business hours, but can take days; your bank or credit union might limit the amount and charge a fee per transaction; ACH transactions can be returned for nonpayment if the account lacks funds. [CFPB money transfer FAQ](https://www.consumerfinance.gov/consumer-tools/money-transfers-revisions-sept-2023/money-transfer-frequently-asked-questions/): wire transfers move money electronically between bank accounts, domestic or international; a transfer between two U.S. accounts is likely a domestic wire; an ACH is an electronic fund transfer across the Automated Clearing House network; you may be able to cancel a transfer depending on circumstances, so contact the company immediately; international remittance transfers have a 30-minute cancellation right and 180 days to report errors. [OCC advisory](https://www.occ.gov/news-issuances/news-releases/2007/nr-occ-2007-3.html): wire transfers are an instantaneous and irreversible transfer of funds, and if you have wired money to a third party the bank cannot recover it. No fee amounts are sourced: write 'Varies by bank (not published)' in fee cells only. No Zelle facts: skip that PAA question.
LINKS (markdown, in body): [cashier's check vs money order](/compare/cashiers-check-vs-money-order/) once; [bank failure guide](/guides/what-happens-when-your-bank-fails/) once. No matched calculator: calculatorLinks: []. relatedComparisons: ["cashiers-check-vs-money-order"].
FAQ (6, sentence case): What is the difference between an electronic funds transfer (EFT) and a bank wire transfer? (CFPB calls an ACH an electronic fund transfer; wire is a separate real-time service); Can wire transfers be reversed? (Federal Reserve final and irrevocable; OCC cannot be recovered; contact the bank immediately per CFPB, no promise); What is a wire transfer?; Is a wire transfer the same as ACH? (no, with the table facts); What are the disadvantages of wire transfer? (finality, 6:45 p.m. ET deadline, exposure $60,000 scenario; no fee amounts); What are the disadvantages of ACH? (days, returns, possible limit and fee set by your bank or credit union per CFPB). Skip the Zelle question.
