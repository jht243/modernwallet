# Approved Page Assignment: `/guides/how-to-buy-anthropic-stock/` (`how-to-buy-anthropic-stock`)
- **Action ID:** `A1` (update existing body text)
- **Active Mindmap Track:** `guide`
- **Title:** Add a top-placed 'Anthropic and the Nasdaq-100 on Dec 21' section (modeled 3-scenario table, walk-away) to the existing guide; update intro/FAQ/takeaway with targeted edits; add FAQ items; link calculator and index-fund guide.
- **Page Type / Format / Medium:** guide | article section with modeled scenario table - extends existing guide | text + comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What does Anthropic joining the Nasdaq-100 on Dec 21 mean for index fund and QQQ holders? [verb-only — no PAA, no completions]
- **Working Answer (Col 11):** Nasdaq says ANT enters before the Dec 21 open under Fast Entry, so Nasdaq-100 funds will hold a small slice automatically (verdict-shaped: you need not buy ANT separately; exposure depends on its assigned weight, which Nasdaq's release does not state); state officials reportedly asked for a delay but no delay has been announced.
- **Answer Placement (Col 12):** section 1: 'Anthropic and the Nasdaq-100: What Index Holders Should Know'

## Demand & Differentiation Context
- **Problem / Gap:** lookup: /guides/how-to-buy-anthropic-stock — reader intent: how to buy ANT and what the IPO/S-1 shows; page has no Nasdaq-100/index-fund content (grep none). News-driven: Nasdaq release Dec 3, state-official letters reported Dec 8, effective Dec 21. SEMRUSH/DFS no tool volume; autocomplete estimate 'anthropic nasdaq 100' ~500/mo band, 'anthropic qqq' ~50 (estimate, NOT measured). Prior commits: enriched 2026-11-25 only.
- **Keyword Evidence:** "Not read: fresh Dec 3-8 news story, rule says low volume does not veto; secondary coverage found via web search (Bloomberg Tax, Finimize, Unite.AI) is news, not evergreen guides."
- **Why New Page / Angle:** Add a top-placed 'Anthropic and the Nasdaq-100 on Dec 21' section (modeled 3-scenario table, walk-away) to the existing guide; update intro/FAQ/takeaway with targeted edits; add FAQ items; link calculator and index-fund guide.
- **Intent-Based Our Takeaway:** ""

## Eligible Internal & Testing Evidence Pool for Page Type `how-to-or-workflow-guide` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs/timelines where multi-scenario break-even or deployment math clarifies the choice.
- **`interactive_tool_or_calculator` (Interactive Calculator / Decision Widget):** Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.

## Phase 3b / Body-Edit Legacy 5-Signal Backfill Requirement (Mandatory on Non-Exempt Existing Pages)
- Because this row refreshes/enriches an existing non-exempt page (`body` edit in `search-gap`, `autocomplete`, `page-1-2`, or `mindmap-pass`), inspect the existing live page before splicing: if the existing page currently lacks ANY of the 5 quality signals — (1) a Paragraph-1 concrete numeric hook WITH unit (`P1_CONCRETE_NUMBER_RE`), (2) a top-half (`<= 40%` offset) `180–240w` (`>= 160w`) 3-scenario internal cost/workload/spec/advisory comparison model + structured `table`, (3) an explicit `walk away if` / `skip ... when` counterexample, (4) a contextual link to any matched site calculator, or (5) a wired 2-sentence (`>= 18` words) *Publisher's Take* in the site's reviewer-notes store on non-medical sites (`/guides/how-to-buy-anthropic-stock/` currently LACKS a registered Publisher's Take — you MUST register one via `mindmap-tracks.py register-reviewer-note` in this edit!) — you **MUST additively backfill every missing 5-Signal element in this same edit** while preserving the existing `<title>`, `<h1>`, `slug`, and existing verified copy (and bumping `updatedDate` / `dateModified`).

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/how-to-buy-anthropic-stock/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/estate-planning/will-cost-calculator",
    "title": "Will Cost Calculator: Attorney vs Online, by State",
    "placementInstruction": "Link and call out `/estate-planning/will-cost-calculator` (Will Cost Calculator: Attorney vs Online, by State) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/estate-planning/estate-tax-calculator",
    "title": "Estate Tax Calculator: Federal + State Exposure for 2026",
    "placementInstruction": "Link and call out `/estate-planning/estate-tax-calculator` (Estate Tax Calculator: Federal + State Exposure for 2026) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/investing/sp500-calculator",
    "title": "S&P 500 Investment Calculator",
    "placementInstruction": "Link and call out `/investing/sp500-calculator` (S&P 500 Investment Calculator) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-047",
    "publicDescription": "A CRM consultancy building its own AI writing system",
    "relationship": "Client projects",
    "topic": "CRM & branded AI writing",
    "workSummary": "A writing system using the business’s existing articles to produce drafts in its own style, with a local search-quality checker.",
    "possibleUses": "Using a business’s past articles to draft in its own style, with repeatable content checks.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A CRM consultancy building its own AI writing system, we saw this exact workflow bottleneck around crm & branded ai writing...\" or \"As we saw working with A CRM consultancy building its own AI writing system, a tool like this fits best when...\"",
    "outcomeLeads": []
  }
]
```

## Reviewer Guardrails (Must Respect)
- CR1-weight-claim: Manifest answer says index funds 'will hold a small slice' while also admitting Nasdaq did not state weight; 'small' is unsupported (Nasdaq-100 is modified market-cap weighted and ANT weight depends on unpublished share count/float treatment).
- CR2-source-paraphrase: Saved source files are fetch-tool paraphrases, not verbatim text, and the nasdaq.com original was never retrieved (HTTP 503).
- CR3-single-source-letter: State-officials delay request has a single reporting chain (Reuters via TheNextWeb); Reuters could not verify; no outcome known.
- CR4-ymyl-neutrality: HIGH investment-claim page: modeled table must not read as advice or prediction.
- CR5-link-and-note-verification: Publisher's Take not yet registered (no anthropic entry in reviewer-notes.ts); calculator link and internal targets must be re-verified at WRITE.
- CR6-serp-unread: SERP not read and no measured volume; question tag is verb-only.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "writer-xtrends",
  "route": "/guides/how-to-buy-anthropic-stock/",
  "readerQuestion": "What does Anthropic joining the Nasdaq-100 on Dec 21 mean for index fund and QQQ holders? [verb-only — no PAA, no completions]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/approval-manifest.json",
      "sha256": "8bca8bb44eb9593b12528902761acc4bbe65915666d2f95db5414f0b7ce765c5"
    },
    "review": {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/chart-review.json",
      "sha256": "bf0cf924467e99de9c0f049510be49c9848d41820cf2805ed03fde4b348cfd7f"
    },
    "actionId": "A1"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "New first section of the existing guide, above 'After the IPO', after the intro",
    "reason": "Readers hold a fixed index position; a finite 3-weight x price-move table shows the dollar exposure per $10,000 without needing inputs",
    "readerInputs": [
      "Share of portfolio in a Nasdaq-100 fund (assumed 0.5/1/2% ANT weight)"
    ],
    "interaction": {
      "decision": "not-useful",
      "reason": "The actual index weight is unpublished, so a finite assumed-weight table answers the question; a calculator would invite false precision. The compound-interest calculator is linked for growth math."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; nothing changes over time within the page"
    }
  },
  "basis": "modeled",
  "decisionGap": "Index fund and QQQ holders and prospective ANT buyers cannot tell from the existing guide what the Dec 21 Nasdaq-100 entry means for a fund they already hold. The guide covers buying ANT directly and the post-IPO price, but has no index-inclusion content, and Nasdaq's release does not state the weight.",
  "finding": "Nasdaq says Anthropic, PBC (ANT) joins the Nasdaq-100 before the open on Monday Dec 21, 2026 under the Fast Entry provision, so Nasdaq-100 funds will hold ANT automatically and a holder need not buy it separately. Nasdaq's release does not state the weight. Modeled at illustrative 0.5%, 1% and 2% weights, $10,000 in a Nasdaq-100 fund carries $50, $100 or $200 of ANT, and a 25% ANT move changes the fund value by $12.50, $25 or $50 (0.125%, 0.25%, 0.5% of the holding). Reuters reported via TheNextWeb on Dec 8 that officials from five US states asked Nasdaq and FTSE Russell to delay; the letters are not public and Reuters could not verify them; no delay has been announced as of Dec 8.",
  "conditions": "Weights are illustrative assumptions, not Nasdaq data or an estimate. Fund-specific rules (tracking method, rebalance timing, fees) are not modeled. Dec 3 close of $121.04 is dated and not a current price. Nasdaq may change the schedule.",
  "whatWouldChange": "Nasdaq publishing the actual ANT weight, a Nasdaq announcement that entry is delayed or altered, or a materially different ANT price before Dec 21 would change the dollar exposure figures.",
  "caseSelection": {
    "path": "reports/mindmap-pass/run-2026-12-08-xtrends/evidence/how-to-buy-anthropic-stock/cases.json",
    "sha256": "3f43d14c49d3224d480dc3bf15c03ef9251a673e9cde230576f6be9343970ee4"
  },
  "caseDecisions": "None applied. The retrieved anonymized records concern small-business founder and medical-practice operations; none bears on index inclusion mechanics, so no client experience is claimed on this page.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/brief.txt",
      "sha256": "c0e788b2f4fa4f1014ae890801bf254177fbb8bae1513631486d4312e3d44ea3"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/research/sources/nasdaq-pr-via-finviz.txt",
      "sha256": "6696b00b6c2d998fdfd166ff95d6c21f3f1561186b67911857473b6fadd7c383"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/research/sources/cnbc-2026-12-03.txt",
      "sha256": "4a1bcee334b6fdbfcf1e709baa0f26737e4a6df94039e67195724899b5b36844"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/research/sources/thenextweb-2026-12-08.txt",
      "sha256": "cfa2219199d4c31a42efbbd701333deafafc8f89779239f0f3d58dd86b525ea5"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/research/coverage-lookup.txt",
      "sha256": "585bf38203ec816991d0baecd9cda88237b38f6b07688a1e4b2ded70cd726a2d"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/research/keyword-volumes.json",
      "sha256": "e9e54204c9297d37e9716bb5cb1cd743445f0ae14943b9bdc21bee6742c88c0b"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/evidence/how-to-buy-anthropic-stock/model.py",
      "sha256": "2f8b41df69623ff592d7ba9b4b7a2b46a7ffd922ec4baf9dff289fea8a487b10"
    },
    {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/evidence/how-to-buy-anthropic-stock/model-output.json",
      "sha256": "dab93430fff50407b93846cc3d0453c1e9d07e9e129402239f90225b180be27c"
    }
  ],
  "method": "Modeled scenarios: exposure = $10,000 holding x assumed ANT weight (0.5%, 1%, 2%); impact = exposure x +/-25% ANT move; portfolio impact = weight x 25%. Price context from CNBC: IPO $83, open $111.50 on Nov 19, close $121.04 on Dec 3 (+45.8% vs IPO, +8.6% vs open).",
  "units": "USD per $10,000 held in a Nasdaq-100 fund; percent of holding",
  "limitations": "Illustrative weights only. Does not model fund tracking error, other index changes announced after close Dec 11, float adjustments, or fees. Not a forecast of ANT price or fund return, and not a product test.",
  "counterexample": "Walk away from the extra analysis if you already hold ANT directly, or if you want zero single-stock exposure: a Nasdaq-100 fund will carry ANT from Dec 21 regardless, so a broad-market fund that excludes ANT or a different index would be the alternative. The recommendation also flips if Nasdaq publishes a weight far outside 0.5% to 2%.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/run-2026-12-08-xtrends/evidence/how-to-buy-anthropic-stock/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/evidence/how-to-buy-anthropic-stock/model.py",
      "sha256": "2f8b41df69623ff592d7ba9b4b7a2b46a7ffd922ec4baf9dff289fea8a487b10"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/run-2026-12-08-xtrends/brief.txt",
        "sha256": "c0e788b2f4fa4f1014ae890801bf254177fbb8bae1513631486d4312e3d44ea3"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/run-2026-12-08-xtrends/evidence/how-to-buy-anthropic-stock/model-output.json",
      "sha256": "dab93430fff50407b93846cc3d0453c1e9d07e9e129402239f90225b180be27c"
    }
  },
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Internal modeling at assumed index weights; no product test, no client record, no survey. Weights are assumptions, not Nasdaq data.",
    "publicMethod": "Exposure = $10,000 x assumed weight; impact = exposure x 25% move; assumptions shown beside the table.",
    "placement": "Section 1, directly above the scenario table"
  },
  "takeaway": {
    "conclusion": "If you hold a Nasdaq-100 fund, you will own ANT from Dec 21 under Nasdaq's announced schedule without buying it; at assumed weights of 0.5% to 2% a 25% ANT move shifts a fund by 0.125% to 0.5%.",
    "appliesTo": "Nasdaq-100 index fund and QQQ holders; direct ANT buyers should treat it as separate exposure",
    "evidenceBasis": "Nasdaq release via GlobeNewswire, CNBC, Reuters via TheNextWeb, and our internal modeling at illustrative weights",
    "condition": "Nasdaq publishes the actual weight or announces a delay"
  },
  "whatWeDid": "In our internal modeling, we ran three illustrative ANT weights against a $10,000 index holding.",
  "usedInternalProof": true
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "holding": 10000,
  "scenarios": [
    {
      "assumedWeightPct": 0.5,
      "dollarsInANT": 50.0,
      "impactIfANTdown25": -12.5,
      "impactIfANTup25": 12.5,
      "portfolioPctDown25": -0.125
    },
    {
      "assumedWeightPct": 1.0,
      "dollarsInANT": 100.0,
      "impactIfANTdown25": -25.0,
      "impactIfANTup25": 25.0,
      "portfolioPctDown25": -0.25
    },
    {
      "assumedWeightPct": 2.0,
      "dollarsInANT": 200.0,
      "impactIfANTdown25": -50.0,
      "impactIfANTup25": 50.0,
      "portfolioPctDown25": -0.5
    }
  ],
  "context": {
    "vsIPO_pct": 45.8,
    "vsOpen_pct": 8.6
  }
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/run-2026-12-08-xtrends/research/sources/nasdaq-pr-via-finviz.txt`
```
URL: https://finviz.com/news/430081/anthropic-pbc-to-join-the-nasdaq-100-index-inclusion-to-coincide-with-annual-december-reconstitution (GlobeNewswire copy of Nasdaq release; nasdaq.com original returned HTTP 503 twice)
Retrieved: 2026-12-08T16:50:23Z  (fetch-tool paraphrase, NOT verbatim; tool declined verbatim reproduction)
- Release dated Dec 3, 2026. Anthropic, PBC (Nasdaq: ANT) joins Nasdaq-100 per annual December reconstitution, effective before market open Monday Dec 21, 2026.
- Implemented under Nasdaq-100 Methodology Fast Entry provisions ("accelerated inclusion process for newly listed companies that satisfy the applicable eligibility requirements").
- Full reconstitution results (other additions/removals) announced after close Friday Dec 11, 2026.
- Release does not state weighting.

```
### `reports/mindmap-pass/run-2026-12-08-xtrends/research/sources/cnbc-2026-12-03.txt`
```
URL: https://www.cnbc.com/2026/12/03/anthropic-will-join-the-nasdaq-100-on-dec-21.html
Retrieved: 2026-12-08T16:50:23Z (fetch-tool summary, not verbatim)
- Published Thu Dec 3 2026 8:18pm EST, Jenny Lee. Nasdaq says Anthropic joins Nasdaq-100 in annual December reconstitution, effective before open Mon Dec 21.
- Shares rose ~8% Thursday to close $121.04. Fast Entry provisions; SpaceX used same after June IPO; eligible companies can join after as few as 15 trading days.
- Nasdaq-100 tracked by funds/ETFs with more than $800B in assets; may create new buying demand.

```
### `reports/mindmap-pass/run-2026-12-08-xtrends/research/sources/thenextweb-2026-12-08.txt`
```
URL: https://thenextweb.com/news/anthropic-index-entry-delay-state-treasurers
Retrieved: 2026-12-08T16:50:23Z (fetch-tool summary, not verbatim; Reuters-sourced report)
- Published Dec 8 2026 11:42 GMT. Officials from five US states asked Nasdaq and FTSE Russell to delay adding Anthropic this month: treasurers of Massachusetts, New Mexico, Illinois, Washington; Maryland comptroller. NYC comptroller also signed FTSE Russell letter. Letters sent Monday, not public, seen by Reuters, which could not independently verify them.
- Request: pause entry this month; revisit speed/trading-history rules for very large IPOs.
- FTSE Russell plans to add at close Dec 11; Nasdaq before open Dec 21. SpaceX listed June at $135, traded $104.83-$225.64. Nasdaq, Anthropic, LSEG declined comment.
- Secondary: WebSearch reports JPMorgan est ~$12.7B passive buying (via CNBC, unverified here); ~7% SpaceX drop on its Nasdaq-100 entry day and Dec 15 lock-up expiry per analysts (unverified; do not use).

```
### `reports/mindmap-pass/run-2026-12-08-xtrends/research/coverage-lookup.txt`
```
coverage_lookup: 1 candidate(s) vs 967 repo pages / 998 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1508 past-chart lines

### /guides/how-to-buy-anthropic-stock/  — row - · create new content
keyword: anthropic nasdaq-100 inclusion qqq index fund
reader question (new page intent): What does Anthropic joining the Nasdaq-100 mean for index fund and QQQ holders?
lookup terms: buy anthropic stock nasdaq v100 inclusion qqq index fund   format cues: -

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /guides/how-to-buy-anthropic-stock  [EXACT SLUG · in sitemap · src/data/guides.ts · topic match 0.33 on buy anthropic stock]
    title: How to Buy Anthropic Stock: IPO Status and Rules
    desc:  Learn how to buy Anthropic stock, what the filed Form S-1 shows, how initial public offering allocations work, and what risks pre-IPO offerings carry.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-11-25-xtrends.md [table] | lookup: /guides/what-is-an-ipo contains 'nothing trades yet' about Anthropic (src/data/guides.ts:12857), an inherited contradiction of A1. | One-sentence targeted correction in /guides/what-is-an-ipo/ section 'How IPOs
- 2026-11-30-musk-child-share.md [table] | Page (2026-10-19) uses the Oct 16 close ($146.03) as the latest price context and says Musk 'did not set up a claim website' with no mention that SpaceX tied the gift to Trump Accounts on Nov 25. Reader intent (buy SPC
- 2026-11-30-musk-child-share.md [table] | Page says Musk did not confirm whether Trump Accounts would serve as the distribution vehicle (2026-10-19): accurate for Oct 19 but now incomplete, because SpaceX's Nov 25 release names them. | Keep the dated Oct 19 se
- 2026-12-03-xtrends.md [table] | News-driven plus evergreen: Warren Buffett's death was reported Dec 1, 2026 (NPR, Fortune, Washington Post) and readers search his 90/10 plan (SEMRUSH us 2026-12-03: 'buffett 90/10' 30/mo, 'buffett 90 10 portfolio' 20/
- 2026-12-03-xtrends.md [exclusions] - Separate /guides/buffett-90-10-portfolio page: dropped, enrich-over-thin-new-page rule; the close page /guides/what-is-an-index-fund/ exists and 90/10 vs 60/40 is already /compare/60-40-vs-90-10-portfolio/ (linked, not
- 2026-12-07-xtrends.md [table] | News-driven plus evergreen: Nasdaq and NYSE Arca opened overnight sessions at 9 p.m. ET Sunday Dec 6, 2026 (NYSE Arca extended-hours FAQ v5.0, Nasdaq 23/5 FAQ). SEMRUSH us 2026-12-07: 'overnight trading' 880/mo KD 58; 
Commits naming the topic: none
Same run overlap: none


```
