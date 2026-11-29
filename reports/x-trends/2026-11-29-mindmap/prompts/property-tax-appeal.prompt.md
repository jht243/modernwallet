# Approved Page Assignment: `/guides/property-tax-appeal/` (`property-tax-appeal`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** How to Appeal Your Property Tax Assessment
- **Page Type / Format / Medium:** guide | article | structured guide with comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** My property tax bill jumped 28%, how do I appeal my assessment?
- **Working Answer (Col 11):** You appeal the assessed value, not the tax rate, and only by the deadline on your notice. Ask the assessor for an informal review, then file the written appeal with the local board, backed by comparable sales or an appraisal; deadlines and caps differ by state (Washington: later of July 1 or 30 days after the value notice; Texas: May 15 or 30 days after the notice is mailed, whichever is later).
- **Answer Placement (Col 12):** Section 1 (opening answer)

## Demand & Differentiation Context
- **Problem / Gap:** Readers whose property tax bill jumped have no appeal guide on the site; property-tax-by-state and rental deductions pages cover rates and deductions, not contesting the assessed value. Earlier chart 2026-11-04-podcast deferred 'how-to-appeal-property-taxes' because procedures are set per county/state and needed official sources.
- **Keyword Evidence:** "Autocomplete only, estimate NOT measured, 2026-11-29 (scripts/lib/keyword_data.py, SEMRUSH key absent): 'how to appeal property taxes' 250-2500/mo (10 completions, exact match), 'property tax appeal' 50-500, 'property tax reassessment' 50-500. Fresh-trend rule applies; demand labeled estimate."
- **Why New Page / Angle:** Closest routes checked in research/coverage-lookup.txt: /guides/property-tax-by-state-mortgage-payment (rates and payment impact), /guides/minnesota-truth-in-taxation-notice (levy proposal notice, not value appeal), /guides/rental-property-tax-deductions (income tax deductions). None answers 'how do I contest my assessed value'; commits naming the topic: none; past chart deferral explains the need for official sources, now gathered.
- **Intent-Based Our Takeaway:** "If your bill jumped, your lever is the assessed value: read the notice, find the exact local deadline, and file with comparable-sale evidence. This applies when the assessor's value is above what the home would sell for; it changes if the rise is a rate or levy increase (appeal the value will not fix it) or the deadline has passed."

## Eligible Internal & Testing Evidence Pool for Page Type `regulated-legal-or-financial` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs where multi-scenario break-even math clarifies the choice.
- **`interactive_tool_or_calculator` (Interactive Calculator / Decision Widget):** Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.

## Generate Fresh Page-Specific Reviewer Note (Required — Jonathan Teplitsky)
- **Label:** `Publisher's Take` · **Angle:** Harvard Business School MBA, Amazon/Uber Operating Leader & Licensed Florida Real Estate Agent (#3440355)
- **Verified Career Lines (use ONLY these facts; never invent anecdotes, never cite Dapper Labs, and never restate vendor sticker prices—name a post-month-1 friction point and who should walk away; numbers are optional):**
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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/property-tax-appeal/" --note "<fresh 2-sentence quote>"`.

## Matched First-Party Client, Owned-App & Operator Experience Records (Use Naturally Within Stated `limits`)
When one of these real engagements illustrates the exact problem or workflow on this page, weave it naturally into your analysis or takeaway (follow `suggestedFraming` below; keep client identities anonymous and never invent metrics or product tests):
```json
[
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
  }
]
```

## Pre-Computed Practical Workload & Human-Unit Translations (Verified Closed-World Math — Use Where Helpful)
Translate abstract vendor speeds, caps, credits, or billing cycles into concrete human work units (such as 10-page PDFs, 30-minute meetings, and 8-hour workdays saved) using these exact pre-computed figures and stating the reference assumption transparently (never claim hands-on product execution unless `basis == "measured"`):
```json
[
  {
    "kind": "merchant_order_margin_scenarios",
    "assumptions": "Published 10.0% transaction/channel fee + $0.00 fixed per-order fee modeled across $45, $120, and $250 AOV at 25% vs. 55% gross product margin.",
    "scenarios": [
      {
        "orderValueUsd": 45.0,
        "feeUsd": 4.5,
        "netMarginAfterFeeAt25PctGrossUsd": 6.75,
        "shareOf25PctGrossMarginConsumedPct": 40.0,
        "netMarginAfterFeeAt55PctGrossUsd": 20.25
      },
      {
        "orderValueUsd": 120.0,
        "feeUsd": 12.0,
        "netMarginAfterFeeAt25PctGrossUsd": 18.0,
        "shareOf25PctGrossMarginConsumedPct": 40.0,
        "netMarginAfterFeeAt55PctGrossUsd": 54.0
      },
      {
        "orderValueUsd": 250.0,
        "feeUsd": 25.0,
        "netMarginAfterFeeAt25PctGrossUsd": 37.5,
        "shareOf25PctGrossMarginConsumedPct": 40.0,
        "netMarginAfterFeeAt55PctGrossUsd": 112.5
      }
    ]
  }
]
```

## Approved Section Outline
1. **The short answer: you appeal the value, not the rate** — Opening answer, distinguishes assessor value from taxing units setting rates (Texas Comptroller notice wording).
2. **Why a reassessment can spike your bill** — Explain market-value reappraisal and that rates are set locally; no 28% claim.
3. **Step-by-step: from notice to hearing** — Read notice and deadline, informal conference, written petition, evidence, hearing, further appeal.
4. **What evidence the boards accept** — Comparable sales, photographs, sales documents, appraisal reports per WA DOR and Texas Comptroller; 'taxes are too high' is not a ground.
5. **How three official systems differ** — Table: Washington, Texas, Cook County IL with filing body, deadline rule, source link.
6. **Caps and exemptions to check on your notice** — Texas 10% homestead cap with conditions as the sourced example; others per notice.
7. **If you miss the deadline or lose** — Late-filing limits (WA), next-level appeals (WA, TX); consult local official or attorney.

## Approved Internal Outbound Links
- {"source": "/guides/property-tax-appeal/", "target": "/guides/property-tax-by-state-mortgage-payment/", "section": "Why a reassessment can spike your bill", "anchor": "property tax by state", "purpose": "Show what a higher bill adds to a monthly payment.", "inspection": {"path": "src/data/guides.ts", "sha256": "80122701def31bb9a76de79a08d1b39810fbe09a8d66fb62942e74587dc8baa0"}}
- {"source": "/guides/property-tax-appeal/", "target": "/guides/minnesota-truth-in-taxation-notice/", "section": "Caps and exemptions to check on your notice", "anchor": "Minnesota Truth-in-Taxation notice", "purpose": "Notice-reading companion for the rate versus value distinction.", "inspection": {"path": "src/data/guides.ts", "sha256": "80122701def31bb9a76de79a08d1b39810fbe09a8d66fb62942e74587dc8baa0"}}

## Reviewer Guardrails (Must Respect)
- CR1 (high): BUILD rewrites A2 presentation: medium 'structured guide with comparison table', placement 'opening answer then table in section 5', reason about converting three official procedures into a comparable table, interaction/animation decisions justified for property tax (no sourced input rule predicts a result). Re-seal manifest and draft-chart.
- CR2 (high): Reword answer and table to 'the later of May 15 or 30 days after the date on the appraisal district notice (Comptroller wording varies between mailing and delivery; follow the deadline printed on your notice)'. Add an explicit WRITE constraint and a Phase 4 check; WRITE should re-fetch the live Comptroller protests page and quote the exact deadline sentence, or keep the hedge. Do not state a single trigger date.
- CR3 (high): Scope the steps as 'in Texas an informal conference is available; in Washington you file the petition directly'. State for Cook County 'deadline set per township, see the Board of Review township schedule' and leave evidence/next-level as 'not covered here, see Board of Review', or fetch the township deadline PDF and Illinois sources and save them. Remove 'Illinois next level' claims unless sourced. Remove or source the 'check exemptions' step beyond the Texas 10% cap.
- CR4 (medium): Reword to 'you cannot see or control the account until a parent or guardian claims it; none of the saved sources says whether the deposit posts before claiming, so check the account at trumpaccounts.gov or the app'. Add the Oct 9 / Form 4547 note or explicitly exclude it. Keep 'over 90% unclaimed' attributed to Dell via Newsweek paraphrase, not as a quote or Treasury figure.
- CR5 (medium): Add to A1 solution an explicit sweep of the Dell guide (intro, FAQ, table '$118,000' cells, 'no application') so the rendered page is internally consistent, and decide whether to change $118,000 on the sibling guides (4214, 7797) or leave 'about $118,000' as acceptable rounding with a note. List these routes in the manifest as in-scope or explicitly out of scope.
- CR6 (medium): Before WRITE, re-read the live WA DOR, Texas Comptroller and Cook BOR pages (or save fuller captures) and cite only claims confirmed in the rendered text; keep numeric deadlines hedged with 'confirm on your notice'. Keep not-legal-or-tax-advice limit. Phase 4 must verify against live pages.
- REQ-1 (requestCoverage): A1 items map to investamerica-dell-250.txt, trumpaccounts-gov-home.txt and newsweek extract (birth years, $117,300 family income, Sept 29 ZIP snapshot, foster care, claim requirement, over-90% via Dell/Newsweek); unverified scout figures excluded. Fails on CR4 (causal framing of unclaimed accounts) and CR5 (inherited 'no application'/'$118,000' wording not scoped).
- REQ-2 (requestCoverage): A2 new page exists once, duplicate check recorded, WA/TX/Cook rows traceable to extracts, no invented tests. Fails on CR1 (copied presentation block), CR2 (Texas deadline ambiguity not carried), CR3 (unsourced generic steps and Cook columns), CR6 (HIGH claims on summarized extracts).
- CR1: A2 presentation block is a copy of A1's: medium 'short checklist section in the existing guide', placement 'New H2 near the top of the existing guide', reason about a missing deposit, interaction reason about Invest America/Treasury. Contradicts A2's new-page structured guide with comparison table.
- CR2: Texas deadline ambiguity. texas-comptroller-protests.txt shows the page says both '30 days from the appraisal district notice's delivery date' and '30 days from the date the district mails a notice, not delivery date'; the extract itself says flag to reader. A2 answer states 'May 15 or 30 days after the notice is mailed, whichever is later' as fact, and no brief field instructs WRITE to carry the caveat. HIGH claim-risk deadline.
- CR3: Overgeneralized steps and unsourced table cells. 'Ask the assessor for informal review, then file written appeal' is sourced only for Texas (optional informal conference). wa-dor extract has no informal assessor step and says letters/calls not accepted. cook-county-bor-home.txt gives no deadline, evidence rule or next-level appeal (only per-township dates, BOR portal). Planned table columns Deadline rule, Evidence/standard, Next level cannot be filled for Cook County from the saved source.
- CR4: A1 lists 'account not yet claimed' as a cause for not seeing the $250 and the answer implies unclaimed accounts show no deposit. trumpaccounts.gov/Newsweek say only that a parent must claim to control the account and that auto-enrollment alone does not activate it; no saved source says the Dell $250 is withheld or hidden until claiming. Also Invest America says cutoff finalized as of Oct 9 2026 and children who claimed or filed Form 4547 before Oct 1 stay eligible under earlier rules, which the checklist omits.
- CR5: Inherited contradictions on the existing Dell page and related guide bodies: the page says 'No application is needed' and repeats 'about $118,000' (src/data/guides.ts introText and sections near lines 7963-8007; also bodies at 4214 and 7797 on other guides). A1 adds that parents must claim and uses $117,300, creating on-page conflict unless the old wording is reconciled.
- CR6: All A2 procedural claims (deadlines, SOAH $1,500 deposit, 60/90-day windows, 45-day decision, 10% cap) rest on WebFetch summaries, not verbatim page text; for a HIGH-risk topic that is thin. Readiness acknowledges the caveat but the manifest provides no mitigation.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"reported"` (no executed multi-vendor benchmark script in `evidence.json`): NEVER claim hands-on product execution (`"In our internal testing"`, `"we tested"`, or `(Tested YYYY)`). You SHOULD still incorporate any genuinely relevant anonymized client/operator records (`Matched First-Party Client, Owned-App & Operator Experience Records` above) and any `Pre-Computed Practical Workload & Human-Unit Translations` above (stating their reference assumptions transparently, e.g. "Translating the published 1.5x Free cap against a 20-PDF monthly reading load at 150 words per minute...").
```json
{
  "gateSchemaVersion": 1,
  "author": "writer-xtrends",
  "route": "/guides/property-tax-appeal/",
  "readerQuestion": "My property tax bill jumped 28%, how do I appeal my assessment?",
  "approvedPlan": {
    "manifest": {
      "path": "reports/x-trends/2026-11-29-mindmap/approval-manifest.json",
      "sha256": "ec2a919fc6aebb003c5caa6a39b92749b1d4c80b57e344e861b63c5efd60e232"
    },
    "review": {
      "path": "reports/x-trends/2026-11-29-mindmap/chart-review.json",
      "sha256": "63744712ad85f4e1113854d3e841cc89fe6df61bf95edd75f67707a48f5ab60d"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "short checklist section in the existing guide",
    "placement": "New H2 near the top of the existing guide",
    "reason": "Parents with a missing deposit need an ordered list of causes, which a short checklist in the existing guide answers without a new page or widget.",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "The causes are fixed facts from Invest America and Treasury sources; no reader input changes a computed result."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static scannable layout answers faster."
    }
  },
  "basis": "reported",
  "decisionGap": "A reader whose bill jumped needs to know what is actually appealable (assessed value, not rate), by when, and with what evidence, and generic summaries blur that procedures differ by jurisdiction.",
  "finding": "You appeal the assessed value, not the tax rate, by the deadline on your notice. Washington: petition the county board of equalization by the later of July 1 or 30 days after the Change of Value Notice (some counties 60 days), with parcel number, assessor value, your estimate and comparable sales; assessor presumed correct, clear and convincing evidence; written decision within 45 days; Board of Tax Appeals within 30 calendar days of the postmark. Texas: later of May 15 or 30 days from the appraisal district notice (the Comptroller page words this as both delivery and mailing, so follow the deadline printed on your notice); optional informal conference; ARB hearing; district court petition within 60 days of the ARB order. Cook County: file through the Board of Review portal; deadlines are per township on the Board's schedule.",
  "conditions": "Holds only for the three named official systems and only as of the 2026-11-29 reads; deadlines vary by notice and county. Cook County evidence rules and next-level appeals are not covered by the saved source and must be left as 'see the Board of Review'. Texas homestead appraised value may not rise more than 10 percent per year if the homestead exemption was held in the preceding and current year. Not legal or tax advice.",
  "whatWouldChange": "A deadline or procedure change on the official pages, a different state or county, the rise being a rate or levy increase (appealing the value will not fix it), or the deadline having passed.",
  "caseSelection": {
    "path": "reports/x-trends/2026-11-29-mindmap/evidence/property-tax-appeal/cases.json",
    "sha256": "57e4ad87ca48194378f85fd9e37cd354c8f7134f643cebf6ebed7e061b3c600d"
  },
  "caseDecisions": "No retrieved cases.json record applies: the candidates are an unrelated rental calculator and similar projects, and the page makes no first-party testing, client or outcome claim.",
  "sourceArtifacts": [
    {
      "path": "reports/x-trends/2026-11-29-mindmap/brief.txt",
      "sha256": "6b58755eb2aa4683719e879ab766299e965c0e405f2ae22d02f99b1d01f0e271"
    },
    {
      "path": "reports/x-trends/2026-11-29-mindmap/research/coverage-lookup.txt",
      "sha256": "3f2f48225be4b203e662f6cf3eb49a4d96572a613d4e8db89729ddbdb24b38ab"
    },
    {
      "path": "reports/x-trends/2026-11-29-mindmap/research/keyword-volumes.json",
      "sha256": "579a1b49a47dd7877bbde23a2b7982f2038cd906510a139b1da8b14cc90b8368"
    },
    {
      "path": "reports/x-trends/2026-11-29-mindmap/research/serp-property-tax-appeal.json",
      "sha256": "cb4feb17eb22572a3867f8a3ffc71e90e701ee83f7c8b769a24920c22ebb9977"
    },
    {
      "path": "reports/x-trends/2026-11-29-mindmap/research/sources/newsweek-dell-unclaimed.txt",
      "sha256": "4e214537f0e4d53c1b37ea2df0398cf8ba55ee28e381d72ca4314bb278a7580c"
    },
    {
      "path": "reports/x-trends/2026-11-29-mindmap/research/sources/investamerica-dell-250.txt",
      "sha256": "ef38fa2e9317e94b6eecad0c9450cc2706b5101b90a9db1ada61e90aef814e44"
    },
    {
      "path": "reports/x-trends/2026-11-29-mindmap/research/sources/trumpaccounts-gov-home.txt",
      "sha256": "d663d2f0f16360002f558eb92265ec867d9ffa2fefaee70e714deb82a3b694d7"
    },
    {
      "path": "reports/x-trends/2026-11-29-mindmap/research/sources/wa-dor-county-board.txt",
      "sha256": "742edabc2c78d8223e9dfdc2b10afd4ccaf946438ccbb6298db278a9295379dc"
    },
    {
      "path": "reports/x-trends/2026-11-29-mindmap/research/sources/texas-comptroller-protests.txt",
      "sha256": "1d5808ee524c56b2b5f2f1ee265df48539ad228a8c3ab597e58df673b3edfd99"
    },
    {
      "path": "reports/x-trends/2026-11-29-mindmap/research/sources/cook-county-bor-home.txt",
      "sha256": "8c8503dfa74e439adcc086c7315936c22560232fc3adf02137264f45c3465626"
    },
    {
      "path": "reports/x-trends/2026-11-29-mindmap/research/live-recheck-2026-11-29.txt",
      "sha256": "8810a9217854ffd87768b63366fba57493c8bb335c280c2d72090cd3a63250ef"
    }
  ],
  "whyNoQuantitativeAnalysis": "Official procedural rules answer the question directly; no synthetic model, savings estimate or outcome statistic is used, and the viral 28% figure is not treated as a fact.",
  "reasoning": "wa-dor-county-board.txt and the 2026-11-29 live re-read give the Washington deadline, petition contents, evidence standard, hearing and BTA appeal. texas-comptroller-protests.txt and the live re-read give the Texas deadline wording (inconsistent, so hedged), informal conference, hearing rule, 60-day court petition, SOAH over $1 million and the 10% homestead limit. cook-county-bor-home.txt gives only the portal and township deadline schedule. Takeaway: find the value, the deadline and the board on your own notice first; it does not apply to a rate or levy increase."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/x-trends/2026-11-29-mindmap/brief.txt`
```
=== themodernwallet.com ===
- [FRUSTRATION] [ENRICH /guides/dell-trump-account-250/] "I don't see Dell's $250 in my kid's Trump Account": who actually got it, why most parents still haven't seen it, and how to check in five minutes. Michael Dell says more than 22 million of the 25 million accounts that received his $250 aren't activated yet. At about 10,000 activations a day, clearing them would take nearly seven years. Parents only see it after activating the account at TrumpAccounts.gov or in the app with SSN or ITIN. Eligibility used ZIP-code median family income of $117,300 or less (per Invest America), not the $150,000 median household income figure, children born 2016–2024. Foster care kids waiting. The existing page (updated Oct 19) has none of this. Why now: Dell's Nov 28 posts pushed Trump Account claim/activate posts. Sources: https://x.com/MichaelDell/status/2126800841780638024, https://www.newsweek.com/michael-dell-says-over-90-of-25m-trump-accounts-he-funded-are-unclaimed-12776527
- [FRUSTRATION] My property tax bill jumped 28%: why reassessments spike bills, and how to appeal your assessment before the deadline. You appeal the assessed value, not the rate. Informal review, then written appeal with county board by the local deadline, comparable sales. Check exemptions and caps. The site has property-tax-by-state and rental deduction pages but no appeal guide. Why now: viral video; many counties mail bills in late fall. Sources: https://x.com/WallStreetApes/status/2126337754258931820, https://dor.wa.gov/taxes-rates/property-tax/appealing-your-property-assessment-county-board-equalization

```
### `reports/x-trends/2026-11-29-mindmap/research/coverage-lookup.txt`
```
coverage_lookup: 1 candidate(s) vs 905 repo pages / 926 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1353 past-chart lines

### /guides/property-tax-appeal/  — row - · create new content
keyword: property tax appeal
reader question (new page intent): My property tax bill jumped 28%, how do I appeal my assessment?
lookup terms: property tax appeal   format cues: -

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /guides/rental-property-tax-deductions  [in sitemap · src/data/guides.ts · topic match 0.67 on property tax]
    title: Rental Property Tax Deductions Landlords Can Claim
    desc:  Discover the top rental property tax deductions for landlords, including mortgage interest, depreciation, repairs, insurance, and mileage rules.
- /guides/capital-gains-tax-on-inherited-property  [in sitemap · src/data/guides.ts · topic match 0.67 on property tax]
    title: Capital Gains Tax on Inherited Property: The Stepped-Up Basis
    desc:  Inheriting a house doesn't create an automatic tax bill. Learn how the stepped-up basis resets your cost basis at death, with a real-number example.
- /compare/tenants-in-common-vs-joint-tenancy  [in sitemap · src/data/comparisons.ts · topic match 0.67 on property tax]
    title: Tenants in Common vs Joint Tenancy Death and Tax Rules
    desc:  Compare tenants in common vs joint tenancy property ownership. Learn how death, survivorship, Florida statute rules, and federal tax basis change your share.
- /guides/minnesota-truth-in-taxation-notice  [in sitemap · src/data/guides.ts · topic match 0.67 on property tax]
    title: Minnesota Truth-in-Taxation Notice for 2027 Property Tax
    desc:  A Minnesota Truth-in-Taxation notice is a proposal, not a bill. See what its columns mean, why levies rose and how to use local hearings before final votes.
- /guides/property-tax-by-state-mortgage-payment  [in sitemap · src/data/guides.ts · topic match 0.67 on property tax]
    title: Property Tax by State: What It Adds to Your Mortgage Payment
    desc:  See what property taxes add to a monthly mortgage payment by state, from $97 in Hawaii to $627 in New Jersey on a $400,000 home.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-10-28-autocomplete.md [table] | Stock capital gains tax calculator | capital gains tax calculator stocks; stock capital gains tax calculator; capital gains tax calculator for stock sale; on sale of stock | coverage gap at theme level (rental-property
- 2026-10-29-xtrends.md [table] | Lens 1 direct intent + news-driven (Zillow and Thumbtack 2026 study, Fox Business 2026-10-22). 'hidden cost of owning a home' 210/mo KD 4, 'cost of owning a home calculator' 170/mo KD 25, 'home maintenance cost calcula
- 2026-11-04-podcast.md [exclusions] - Deferred, not rejected: how-to-appeal-property-taxes (590/mo) - procedures are set per county/state; next step: choose official assessor sources or scope per state.
- 2026-11-04-tool-usage.md [exclusions] - Walked, no monetization fit: florida-amendment-3-calculator (only self-published Florida property-tax books returned; verdict no-fit).
- 2026-11-17-xtrends.md [table] | Lens 1 direct intent plus seasonal news (Minnesota DOR press release 2026-11-12; notices mailed Nov 11-24). lookup: no match (no property-tax-notice page anywhere on the site). Autocomplete bands (estimate, NOT measure
- 2026-11-25-
```
### `reports/x-trends/2026-11-29-mindmap/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "how to appeal property taxes",
   "volume": 250,
   "volume_low": 250,
   "volume_high": 2500,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix + broad completion set (est. 250-2500/mo, NOT measured)",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "property tax appeal",
   "volume": 50,
   "volume_low": 50,
   "volume_high": 500,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 10 live autocomplete completions (est. 50-500/mo, NOT measured)",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "property tax reassessment",
   "volume": 50,
   "volume_low": 50,
   "volume_high": 500,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 10 live autocomplete completions (est. 50-500/mo, NOT measured)",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "dell trump account 250",
   "volume": 500,
   "volume_low": 500,
   "volume_high": 5000,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix + broad completion set (est. 500-5000/mo, NOT measured)",
   "autocomplete": {
    "completions": 9,
    "corroborates": true
   }
  }
 ],
 "notes": [
  "semrush unusable (no SEMRUSH_API_KEY)",
  "volume: no provider usable \u2014 autocomplete estimate only",
  "No tool volume for 4 phrases \u2014 autocomplete band (source=estimate, NOT measured)",
  "Autocomplete: 4/4 rows corroborated live"
 ]
}

```
### `reports/x-trends/2026-11-29-mindmap/research/serp-property-tax-appeal.json`
```
{
 "error": "DataForSEO unavailable \u2014 no SERP read possible"
}

```
### `reports/x-trends/2026-11-29-mindmap/research/sources/newsweek-dell-unclaimed.txt`
```
URL: https://www.newsweek.com/michael-dell-says-over-90-of-25m-trump-accounts-he-funded-are-unclaimed-12776527
Retrieved: 2026-11-29T16:51:00Z
Capture-mode: WebFetch returned a summarized extract only (verbatim reproduction refused). Extract verbatim below.
Byline Emma Marsden. Date not stated in extract. Dell said in an X post that more than 90% of the 25 million children eligible for his $250 have not had Trump Accounts claimed. "Vast majority ... unclaimed" is Newsweek paraphrase, not a direct Dell quote. Treasury said in October more than 60 million accounts created via automatic enrollment; Bloomberg Law reported fewer than 1% claimed in first week. Claiming requires parent/guardian to verify eligibility; automatic enrollment alone does not activate an account. Pledge text in Newsweek says "median household incomes below $150,000" (the original December 2025 framing).
NOT VERIFIED by any source: ">22 million", "10,000 activations a day", "nearly seven years" (X post status 2126800841780638024 not fetched; WebSearch found no confirmation of 22 million).

```
### `reports/x-trends/2026-11-29-mindmap/research/sources/investamerica-dell-250.txt`
```
URL: https://investamerica.org/check-dell-250-eligibility/
Retrieved: 2026-11-29T16:51:00Z
Capture-mode: WebFetch summarized extract only. Extract verbatim below.
Dell $250 to 25 million children born Jan 1 2016 - Dec 31 2024. Eligibility based on child's ZIP code, not family income. Children on military bases included. Final cutoff: ZIP median FAMILY income $117,300 or less as of Oct 9 2026, 2020-2024 ACS 5-year. Original commitment targeted below $150,000; after automatic enrollment, funding went to lowest-income ZIPs first until 25 million funded. Page distinguishes family income from household income, links Census Reporter. Directs users to check child's account at trumpaccounts.gov. Deposits based on Treasury ZIP data as of Sept 29 2026; ZIP codes cannot be updated to receive a deposit; if family moved in 2026 and Treasury lacked new address by that date, last known address used. If account claimed or Form 4547 submitted before Oct 1, child remains eligible under earlier rules, no further action. Foster care: funds reserved, details being determined, contributions expected next year. Children in ZIPs not included may still have an account and receive other contributions.

```
### `reports/x-trends/2026-11-29-mindmap/research/sources/trumpaccounts-gov-home.txt`
```
URL: https://trumpaccounts.gov
Retrieved: 2026-11-29T16:51:00Z
Capture-mode: WebFetch summarized extract only.
Must claim account to control it; auto-enrolled child still needs parent/guardian to claim; claim verifies identity and relationship; use official Trump Accounts app (App Store/Google Play). "All U.S. children under 18 with a valid Social Security number are eligible." ITINs not mentioned on the page (so ITIN claim in scout bullet NOT verified). Dell terms not described on this page.

```
### `reports/x-trends/2026-11-29-mindmap/research/sources/wa-dor-county-board.txt`
```
URL: https://dor.wa.gov/taxes-rates/property-tax/appealing-your-property-assessment-county-board-equalization
Retrieved: 2026-11-29T16:51:00Z
Capture-mode: WebFetch summarized extract only.
Assessors value at 100% true and fair market value; need specific market evidence, "taxes too high" not grounds. File Taxpayer Petition for Review of Property Valuation Determination with county; letters/calls not accepted. Deadline: later of July 1 of assessment year or 30 days after Change of Value Notice issued; some counties allow 60 days; mailed forms postmarked by deadline. Contents: parcel number, assessor value, your estimated value, comparable sales or other evidence. Hearing informal, self-representation allowed; assessor presumed correct, clear and convincing evidence; written decision within 45 days. Further appeal to state Board of Tax Appeals within 30 calendar days of postmark, or pay under protest and sue in Superior Court (RCW 84.68). Late appeals waived only for limited reasons (serious illness, reliance on incorrect written advice, postal delay).

```
### `reports/x-trends/2026-11-29-mindmap/research/sources/texas-comptroller-protests.txt`
```
URL: https://comptroller.texas.gov/taxes/property-tax/protests/index.php and https://comptroller.texas.gov/taxes/property-tax/valuing-property.php
Retrieved: 2026-11-29T16:52:10Z
Capture-mode: WebFetch returned extracted statements only (not full verbatim page text). Extract below is the tool output, verbatim.
PROTESTS PAGE: "You may request an informal conference with the appraisal district to try to resolve your protest before the ARB hearing." Deadline: "In most cases, you have until May 15 or 30 days from the appraisal district notice's delivery date — whichever is later." Clarified later: "the deadline is 30 days from the date the appraisal district mails a notice, not from the delivery date." (page internally inconsistent: delivery vs mailing; use mailing, flag to reader to check notice). Off-shore workers/full-time military may file late. Evidence: "Property photographs (yours and comparables)"; "Sales price documentation, such as listings, closing statements and other information"; receipts/repair estimates, affidavits, appraisal or engineering reports, surveys, deed records. "Take anything that will help make your case." "You cannot go to the hearing and just say the appraisal district is wrong." Owners file Form 50-132 (written notice identifying property and showing dissatisfaction suffices); authorized representative via Form 50-162; lessee only if lease requires paying owner's property taxes. After ARB: regular binding arbitration only for residence homestead or appraised value <= $5 million, request within 60 days of notice of order; SOAH if ARB value over $1 million, $1,500 deposit within 90 days, notice of appeal within 30 days; district court petition within 60 days of receiving ARB written order; generally pay undisputed portion before delinquency; page recommends consulting an attorney.
VALUING PAGE: Residence homestead appraised value "may not increase more than 10 percent per year" if qualified for exemption in preceding and current year; Tax Code 23.23(a): lesser of market value or prior-year appraised value + 10% + market value of new improvements; starts Jan 1 of tax year after qualifying; repairs/ordinary maintenance are not new improvements. Tax Code 23.01: appraise at market value as of Jan 1; market value = price for "cash or its equivalent under prevailing market conditions"; district reappraises at least every three years; methods: sales comparison, income, cost. Notice must state: "The Texas Legislature does not set the amount of your local taxes." and appraisal district only determines value; governing body of each taxing unit determines tax increases.

```
### `reports/x-trends/2026-11-29-mindmap/research/sources/cook-county-bor-home.txt`
```
URL: https://www.cookcountyboardofreview.com/
Retrieved: 2026-11-29T16:51:00Z
Capture-mode: WebFetch summarized extract only.
Board of Review provides "an opportunity to appeal the over-valuation of property assessments." Appeals via online BOR Portal; mail possible (no instructions given). No specific deadlines; links township dates/deadlines PDF. Evidence rules not on this page. Illustrates that deadlines are per-township.

```

## WRITE Constraints From Chart Review (Binding, CR1 to CR6)
- Medium is a structured guide with ONE comparison table (Washington, Texas, Cook County IL) in the section "How three official systems differ" and a short opening answer first. It is not a checklist-only page.
- Texas deadline: write exactly "the later of May 15 or 30 days after the date on the appraisal district notice" and add that the Comptroller's own wording varies between mailing and delivery date, so follow the deadline printed on your notice. Never state a single trigger date. Washington: later of July 1 of the assessment year or 30 days after the Change of Value Notice was issued; some counties allow 60 days. Always add "confirm on your notice".
- Steps are per jurisdiction. In Texas an informal conference with the appraisal district is available before the ARB hearing. In Washington you file the petition with the county board of equalization directly (letters and calls are not accepted). Do not claim an informal assessor step exists everywhere.
- Cook County, Illinois: say only that appeals are filed through the Board of Review portal and the deadline is set per township, see the Board of Review township schedule. Write "not covered here, see the Board of Review" for evidence standard and next-level appeal. Invent no Illinois next-level step, no deadline date, no evidence rule.
- Exemptions and caps: the only sourced cap is the Texas residence homestead limit (appraised value may not rise more than 10 percent per year if the homestead exemption was held in the preceding and current year). Say other states have their own caps and exemptions, to be read on the notice. Do not name Florida, Save Our Homes or any unsourced cap.
- Use only facts in the evidence packet and source excerpts, plus ../research/live-recheck-2026-11-29.txt facts already in them. No 28% claim as a fact, no savings, success rates, tests, outcomes, attorney or appraiser recommendations, affiliate links. Include a plain not-legal-or-tax-advice line. Include the takeaway: find the value, deadline and board on your own notice first; this does not apply to a rate or levy increase.
