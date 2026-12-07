# Approved Page Assignment: `/guides/23-hour-stock-trading/` (`23-hour-stock-trading`)
- **Action ID:** `A2` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** 23-Hour Stock Trading: How the Overnight Session Works
- **Page Type / Format / Medium:** guide | article | structured guide with comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** How does 23-hour stock trading work, and which brokers let me use it? [PAA 2/6 on-topic (What is 23 hour trading?; Can you trade stock overnight / How can you trade overnight stocks?); 4/6 off-topic: day-trading income; ac 6/12 question completions on-topic: how 23 hour stock trading works, can you trade stocks 24 hours a day]
- **Working Answer (Col 11):** Since Sunday Dec 6, 2026 Nasdaq and NYSE Arca run an overnight session from 9 p.m. to 4 a.m. ET Sunday through Thursday evenings, giving about 115 exchange hours a week versus 32.5 regular hours, but only through broker-dealers that route there; market orders are rejected overnight, so use a limit order, and your broker's own route and hours decide what you can actually trade. Shape: mechanism plus pick.
- **Answer Placement (Col 12):** section 1: "How 23-Hour Stock Trading Works"

## Demand & Differentiation Context
- **Problem / Gap:** News-driven plus evergreen: Nasdaq and NYSE Arca opened overnight sessions at 9 p.m. ET Sunday Dec 6, 2026 (NYSE Arca extended-hours FAQ v5.0, Nasdaq 23/5 FAQ). SEMRUSH us 2026-12-07: 'overnight trading' 880/mo KD 58; 'overnight stock trading' 140/mo KD 56; 'nasdaq 23 hour trading' 110/mo KD 47; '23 hour trading' 40/mo KD 39; '23 hour stock trading' 20/mo KD 0; 'robinhood 24 hour market' 320/mo; head volumes small, fresh-trend rule: low volume does not veto. lookup: no market-wide page; /guides/robinhood-24-hour-trading covers one broker's ATS route (reader goal: Robinhood overnight order rules), linked not duplicated.
- **Keyword Evidence:** "SEMRUSH us 2026-12-07 (KEYWORD_PROVIDERS=semrush,dataforseo): 'overnight trading' 880/mo KD 58, 'robinhood 24 hour market' 320/mo KD 63, '24 hour stock trading' 170/mo KD 57, 'overnight stock trading' 140/mo KD 56, 'nasdaq 23 hour trading' 110/mo KD 47, '23 hour trading' 40/mo KD 39, '23 hour stock trading' 20/mo KD 0; adjacent 'stock market hours' 22,200/mo KD 66. Fresh-trend rule: head volume small, family is large and new. Raw: research/volumes.json."
- **Why New Page / Angle:** coverage_lookup.py 2026-12-07: no market-wide existing page. Closest /guides/robinhood-24-hour-trading/ (reader goal: one broker's ATS overnight order rules, updated 2026-09-30) and /guides/robinhood-agentic-trading-explained/; both predate the Dec 6 exchange launch and a broker-comparison reader goal is different. Checked commits naming the topic: none. Chosen over enriching the Robinhood guide because the reader asks about the market change and which broker, not about Robinhood only. Independent duplicate review is the CHART-REVIEW stage.
- **Intent-Based Our Takeaway:** "Planned takeaway: the exchanges now offer about 115 hours a week, but what you can use depends on your broker's route and order types; if your broker offers it, use limit orders inside the price band and keep size small, and if you need certainty or trade thinly traded names around news, skip overnight. Applies to US-listed stocks and ETFs; not investment advice. Based on our internal modeling of three access tiers. Would change if brokers announce routing to the exchange sessions or the SEC alters the price bands."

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
  - Published Author & Contributor: 'What is Blockchain?' (Amazon), Nasdaq ('Ukraine's Crypto Donation Triumph'), Toolbox B2B, LinkedIn AI cost-math posts ($10,000 agency packaging vs. $12/mo AI prototyping)
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/23-hour-stock-trading/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/freelance-rate/billable-hours-calculator",
    "title": "Billable Hours Calculator: What Your Hours Must Earn",
    "placementInstruction": "Link and call out `/freelance-rate/billable-hours-calculator` (Billable Hours Calculator: What Your Hours Must Earn) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/probate/cost-vs-trust-calculator",
    "title": "Probate vs Living Trust: What It Actually Costs to Skip Probate",
    "placementInstruction": "Link and call out `/probate/cost-vs-trust-calculator` (Probate vs Living Trust: What It Actually Costs to Skip Probate) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/retirement/early-retirement-calculator",
    "title": "Early Retirement Calculator: Are You Ready to Retire Early?",
    "placementInstruction": "Link and call out `/retirement/early-retirement-calculator` (Early Retirement Calculator: Are You Ready to Retire Early?) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-049",
    "publicDescription": "An investor-rights law firm producing legal alerts",
    "relationship": "Client projects",
    "topic": "Legal publishing",
    "workSummary": "An investor-alert writing prototype using the firm’s existing articles, a style guide and a saved example draft.",
    "possibleUses": "News-to-alert drafting in a lawyer’s own voice and grounding new writing in an existing corpus.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with an investor-rights law firm producing legal alerts, we saw this exact workflow bottleneck around legal publishing...\" or \"As we saw working with an investor-rights law firm producing legal alerts, a tool like this fits best when...\"",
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

## Pre-Computed Practical Workload & Human-Unit Translations (Verified Closed-World Math — Use Where Helpful)
Translate abstract vendor speeds, caps, credits, or billing cycles into concrete human work units (such as 10-page PDFs, 30-minute meetings, and 8-hour workdays saved) using these exact pre-computed figures and stating the reference assumption transparently (never claim hands-on product execution unless `basis == "measured"`):
```json
[
  {
    "kind": "audio_reading_workload_translation",
    "assumptions": "Standard 150 words-per-minute baseline narration pace; 500 words per page (5,000 words per 10-page PDF report; 4,500 words per 30-minute meeting transcript); 8-hour workday.",
    "single10PagePdfMinutes": {
      "at_1.0x": 33.3,
      "at_5x": 6.7,
      "at_3x": 11.1
    },
    "monthly20PdfWorkload": {
      "workload": "20 ten-page PDFs per month (5 per week, 100,000 words total, or ~22 thirty-minute meeting transcripts)",
      "hoursAt_5x": 2.22,
      "hoursAt_3x": 3.7,
      "hoursSavedPerMonth_3x_vs_5x": -1.48,
      "thirtyMinMeetingsEquivalentSavedPerMonth": -3.0,
      "eightHourWorkdaysSavedPerYear": -2.2
    }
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
1. **How 23-Hour Stock Trading Works** — Direct answer: schedule (Sun 9 p.m. ET to Fri 8 p.m., 8-9 p.m. pause Mon-Thu, overnight 9 p.m.-4 a.m.), who can trade (member broker-dealers only), limit-order reality. Paragraph 1 numeric hook: about 115 exchange hours a week versus 32.5 regular.
2. **How Many Hours a Week Each Access Tier Gives You** — Top-half 180-240 word original modeled 3-scenario table (no overnight access, ATS-based 24/5, exchange 23/5) with weekly hours and multiple of the regular session, plus walk-away counterexample and calculator link.
3. **Order Types and Price Bands Overnight** — NYSE Arca: market and pegged orders rejected; other types per Rule 7.31-E; overnight price bands 20% off reference with $3.00 minimum width, worked $100 and $250 examples; no automatic pauses; risk disclosures; trade-date shift after 9 p.m.
4. **Which Brokers Offer Overnight Trading** — Table: Robinhood (Sun 8 p.m.-Fri 8 p.m. ET, ATS, limit only), Schwab thinkorswim (24/5, 800+ stocks and ETFs, limit orders), Webull (8 p.m.-4 a.m. Sun-Thu, limit only, day orders, ATS, select securities), Interactive Brokers (24/5 from Sunday 6 p.m. ET); Fidelity/E*Trade 'not confirmed'; each with link and 2026-12-07 check date; note brokers may route to ATS rather than the new exchange sessions.
5. **Who Should Skip the Overnight Session** — Thin liquidity, wider spreads, after-hours news, wash-sale awareness; concrete next action: read your broker's overnight page and place a limit order inside the band; link Robinhood guide.

## Approved Internal Outbound Links
- {"source": "/guides/23-hour-stock-trading/", "target": "/guides/robinhood-24-hour-trading/", "section": "Which Brokers Offer Overnight Trading", "anchor": "Robinhood 24 hour trading", "purpose": "reader wants Robinhood-specific rules", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}
- {"source": "/guides/23-hour-stock-trading/", "target": "/guides/is-robinhood-safe/", "section": "Who Should Skip the Overnight Session", "anchor": "whether Robinhood is safe", "purpose": "reader checks broker protections", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}
- {"source": "/guides/23-hour-stock-trading/", "target": "/guides/wash-sale-rule-explained/", "section": "Who Should Skip the Overnight Session", "anchor": "wash-sale rule", "purpose": "reader repeat-trading around the clock", "inspection": {"path": "src/data/guides.ts", "sha256": "e012a0cfcee107f440759fee88e27ae61352a158dba5be3090c2a31ccf9cf672"}}
- {"source": "/guides/23-hour-stock-trading/", "target": "/investing/stock-investment-calculator/", "section": "How Many Hours a Week Each Access Tier Gives You", "anchor": "stock investment calculator", "purpose": "reader modeling a stock position", "inspection": {"path": "src/data/spokes-investing.ts", "sha256": "d32afcaa2216a2a053c7b9ea0ba29e3efb2b66d87e92d865f26073c543f760fd"}}

## Reviewer Guardrails (Must Respect)
- CR1-F1 (medium): WRITE: state NYSE Arca 9 p.m.-4 a.m. and Nasdaq 9 p.m.-3:55 a.m. ET (orders cancelled at 3:55, re-enter at 4), cite both FAQs; correct the answer sentence, section 1 and the tier table wording.
- CR1-F2 (medium): WRITE/AUDIT: re-fetch nasdaq.com/23-5-trading and nyse.com/extended-hours-trading before writing (nasdaq.com returned 503 at review time); cite Yahoo Finance Dec 7 for the began-trading statement; do not cite the QuoteDaddy release as a Nasdaq source; if Nasdaq go-live cannot be confirmed, hedge Nasdaq wording.
- CR1-F3 (medium): Use Principal's wording ('systems we proactively took offline') and attribute website/call-center impact to KCCI; do not assert app/portals.
- CR1-F4 (medium): Add caveat that Principal's call centers were reported affected as of Dec 6-7 and the number may not be answering; lead the deadline-bound ladder with plan sponsor then EBSA; date-stamp the guarantee page and state its registration and no-fault conditions; do not imply the guarantee covers outage-related delays.
- CR1-F5 (low): Use the product page figure (S&P 500, Nasdaq 100, Dow 30 stocks plus 600+ ETFs, over 1,300) with check date 2026-12-07, or state both with source; keep 'select securities' framing.
- CR1-F6 (medium): State in Paragraph 1 and the tier table that the exchange sessions matter chiefly for brokers that route to them, that ATS 24/5 brokers already offer about 120 weekly hours, and label Tier 1 and band reference-price (lesser/greater of official close and 7:30 p.m. last sale; $3.00 minimum width applies to securities >= $1) as stated assumptions. Add NYSE Arca's price band reference rule to the worked $100/$250 examples.
- CR1-F7 (low): One sentence noting other venues per Yahoo (attributed, secondary); Fidelity: say 'reported by Yahoo Finance to plan 22/5 by summer 2027; verify with Fidelity', not asserted as primary.
- CR1-F8 (low): Label Scenarios A-C as illustrative assumptions (5% move, 6% deferral, 7% return, 30 days) beside the table; keep the statement that the real risk is whether deposits and match are credited, which Principal has not addressed; keep Principal's no-impact finding framed as an investigation result to date.
- CR1-F9 (low): Phone and askebsa.dol.gov re-verified by this reviewer on beta.dol.gov Ask EBSA 2026-12-07; WRITE should cite only those plus the full-text EBSA security-tips PDF, and AUDIT should re-fetch before publishing; keep the labelled limitation.
- CR1-F1: Nasdaq overnight session ends 3:55 a.m. ET, not 4:00 a.m.; A2 answer, outline and tier table treat Nasdaq and NYSE Arca identically.
- CR1-F2: Launch-occurred claim rests on pre-launch FAQs plus Yahoo and a paid third-party PR; Nasdaq FAQ says 'subject to SEC approval' and 'currently expected'.
- CR1-F3: A1 problem text says Principal took 'website, app, portals and call centers' offline; saved sources support only 'systems' (Principal) and 'website, call centers and other platforms' (KCCI).
- CR1-F4: Escalation ladder and fraud steps direct readers to call Principal at 800-547-7754 although KCCI reports call centers disrupted; Customer Protection Guarantee page is dated Sept 22, 2025 and has registration conditions.
- CR1-F5: Schwab eligible-security count conflicts: 'more than 800' (Learn story) vs 'over 1,300' (schwab.com/stocks/extended-hours-trading product page, both saved).
- CR1-F6: Hours model shows ATS 24/5 (120 h) exceeds exchange 23/5 (115 h), but the A2 headline compares 115 to 32.5 regular hours as the benefit; Tier-1 80 h assumes a 4 a.m.-8 p.m. window that varies by broker.
- CR1-F7: Yahoo lists Cboe EDGX, MEMX, 24X also starting 23/5 and Fidelity 22/5 by summer 2027, TradeStation Dec 6; chart scopes to Nasdaq and NYSE Arca only.
- CR1-F8: A1 Scenario C 'a $20,000 need is blocked entirely if the plan cannot process the loan' is a tautological assumption; Scenario B cents-level foregone earnings could reassure readers although Principal has published nothing on contributions.
- CR1-F9: DOL facts (EBSA phone, ERISA FAQ) were captured via WebFetch extractor quotes, not full page text.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-writer",
  "route": "/guides/23-hour-stock-trading/",
  "readerQuestion": "How does 23-hour stock trading work, and which brokers let me use it? [PAA 2/6 on-topic (What is 23 hour trading?; Can you trade stock overnight / How can you trade overnight stocks?); 4/6 off-topic: day-trading income; ac 6/12 question completions on-topic: how 23 hour stock trading works, can you trade stocks 24 hours a day]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/approval-manifest.json",
      "sha256": "b3cd3d4c55c8828d379a11267b25e95f6c8f15bd9934f03afe293d91c380a9c3"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/chart-review.json",
      "sha256": "4ece0537615d2382cc19fe171abe01afaa0d7447d7f200ae42ef119f5b57ab17"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "structured guide with comparison table",
    "placement": "Opening answer in section 1; modeled weekly-hours table in section 2 (top 40%); order-rules and price-band worked examples in section 3; broker table in section 4",
    "reason": "Readers choose among a finite set of access tiers and brokers; tables let them find theirs. Broker pages change, so the table carries check dates and links.",
    "readerInputs": [
      "Broker",
      "Order type",
      "Stock price"
    ],
    "interaction": {
      "decision": "not-useful",
      "reason": "Finite broker and tier cases are answered by a static table; there is no broker-specific input our tool could verify, so a widget would only restate assumptions."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static tables answer faster; no sequence or changing values that motion would explain."
    }
  },
  "basis": "modeled",
  "decisionGap": "Readers hear that stocks now trade 23 hours a day but cannot tell whether their broker reaches the exchange session, what order types work overnight, or what the price bands are.",
  "finding": "Since Sunday Dec 6, 2026 Nasdaq and NYSE Arca run an overnight session from 9 p.m. ET (NYSE Arca to 4 a.m.; Nasdaq's hub says 4 a.m. while its trading-hours FAQ cancels open orders at 3:55 a.m.), about 115 exchange hours a week versus 32.5 regular hours (3.54x), but only broker-dealers that are members of the exchange can route there. ATS-based 24/5 brokers already offer about 120 weekly hours (3.69x). Market and pegged orders are rejected overnight; overnight price bands sit 20% beyond the lesser/greater of the official close and the 7:30 p.m. last sale.",
  "conditions": "Hours are modeled from published schedules; NYSE Arca FAQ v5.0 (Nov 2026), Nasdaq 23/5 hub (re-fetched 2026-12-07) and Nasdaq trading-hours FAQ; broker routes and eligible lists change; none of the brokers confirmed exchange routing as of Yahoo Finance's Dec 7 article; Tier 1 assumes regular plus 4 a.m.-8 p.m. extended only.",
  "whatWouldChange": "Brokers announcing routing to the exchange sessions; SEC changes to the overnight price bands; a broker widening or narrowing its overnight eligible list; Fidelity moving from its reported 22/5 plan.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-07-xtrends-run/evidence/23-hour-stock-trading/cases.json",
    "sha256": "e7cfd4f6ab9196ab138c53ce60a1afc23fed624cb25a3ee997cc57d433b0cbc9"
  },
  "caseDecisions": "Retrieved cases.json candidates (marketplace, hospitality, media, games, medical-practice and small-business-founder groups) rejected: topic matches are generic words ('work', 'trading' in a sneaker marketplace); none documents securities trading or broker routing. No client record used.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/nyse-arca-extended-hours-faq.txt",
      "sha256": "35c31783ab8cdb6b27697865a74c0896f8e238868cbc7de982b5a840e4b1dd36"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/nasdaq-trading-hours-faq.txt",
      "sha256": "a1dae7ef0cea3482cfdf281aed4b209b87626c477653ce7361986796da14625d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/quotedaddy-nasdaq-pr.txt",
      "sha256": "208634e8f6f99d935d2fa76fbafbca06850eab259543b4248008d670a84b5bea"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/yahoo-23-hour-trading.txt",
      "sha256": "0cd50b41e5ef6fd5cc73e6db8c11ba90536170a2b2a5e28002a5f728517603e5"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/robinhood-24hour-market.txt",
      "sha256": "1c93effadfd1e4d526bac05e17fe06e5d860d02c782840e8adc5d7241c554f73"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/schwab-24-5.txt",
      "sha256": "fe87306f4777bd468021ef10f1ff95c4c314730ad3c9907663e8872b56795b76"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/schwab-extended-hours.txt",
      "sha256": "59bb57bdc20e9b84cd1d669b9cc61da0110097bc7a7d7d4fbac48f9a241ee303"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/webull-overnight-faq.txt",
      "sha256": "c9cebb71bcbb1e36b97af8e00fd2f52592b85e42fd33d08b9b12ffbef0d6b338"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/ibkr-overnight.txt",
      "sha256": "3549cada68cd8e06e35eb40fb6e22da59d0db85f8dabd1906fe603b5a4021a9d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/websearch-notes.txt",
      "sha256": "0680386d7a2d6203a62cf576e259e5e411d7ec43dfa49fa5490d6e02caea77c1"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/ac.23hour.csv",
      "sha256": "cb287f61a999cf2b5c7e59de54fef10a206b20b591598966ddf9a5c0ce4a462d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/evidence/23-hour-stock-trading/hours_model.py",
      "sha256": "904a059351f9ffdc8b048e2b26bcef9c5fae17ab143bc3110a47d751017e5e01"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/evidence/23-hour-stock-trading/hours_output.json",
      "sha256": "dc0ad9c6bebd7f9ddf6249cbf6cfbf90711e296e7d89d86f80b5f1f73172578a"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/brief.txt",
      "sha256": "69a0f7659395657f1d68298637db2e1bd80a4b482109b2af8271f97242c98beb"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/coverage-lookup.txt",
      "sha256": "77f4335a679acbc2d8645e079df8df4c3d609af316609903b4936b0145503316"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/volumes.json",
      "sha256": "2d9a826dfbf36f93f62f784ee95c7482cb23962918946735cad6d356def26a1a"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/serp.json",
      "sha256": "2bb847758f5ecbe68128568d1f425e903506ec0585580ad3a3c1acc4bd76e98a"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/nasdaq-23-5-refetch.txt",
      "sha256": "111e73d07a95503d3216295ec47b73f10e4219dc5138188f3e75a23b6fb2ad90"
    },
    {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/fidelity-extended-hours.txt",
      "sha256": "783947ce7768989c013974a8421dfd52f31d634ea7e7b2cddad4a785bc62e185"
    }
  ],
  "method": "Deterministic Python calculation (hours_model.py): weekly hours by access tier from published schedules (regular 5 x 6.5 = 32.5; extended 5 x 16 = 80; ATS 24/5 Sun 8 p.m. to Fri 8 p.m. = 120; exchange 23/5 Sun 9 p.m. to Fri 8 p.m. minus four 1-hour pauses = 115) and band arithmetic (reference x 0.8 and x 1.2).",
  "units": "hours per week; USD per share; multiple of regular session",
  "limitations": "Exchange hours are venue hours, not what a given broker lets a retail customer trade. Liquidity overnight is thin (SEC staff figure reported by Yahoo: 0.9% of exchange-listed volume 8 p.m.-4 a.m. in August 2026). Does not model spreads or fills. Band minimum width rules differ in wording between NYSE Arca FAQ and Nasdaq FAQ and are quoted, not derived.",
  "counterexample": "Skip overnight if you need a guaranteed fill (market orders are rejected) or you trade a thin small-cap after an after-hours earnings release: a limit order may never fill. Supplemental arithmetic on the page: with a $100 official close and a $96 last sale at 7:30 p.m., the lower band is 20% below $96 = $76.80 and the upper band is 20% above $100 = $120.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-07-xtrends-run/evidence/23-hour-stock-trading/hours_model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/evidence/23-hour-stock-trading/hours_model.py",
      "sha256": "904a059351f9ffdc8b048e2b26bcef9c5fae17ab143bc3110a47d751017e5e01"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/nyse-arca-extended-hours-faq.txt",
        "sha256": "35c31783ab8cdb6b27697865a74c0896f8e238868cbc7de982b5a840e4b1dd36"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/nasdaq-trading-hours-faq.txt",
        "sha256": "a1dae7ef0cea3482cfdf281aed4b209b87626c477653ce7361986796da14625d"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/quotedaddy-nasdaq-pr.txt",
        "sha256": "208634e8f6f99d935d2fa76fbafbca06850eab259543b4248008d670a84b5bea"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/yahoo-23-hour-trading.txt",
        "sha256": "0cd50b41e5ef6fd5cc73e6db8c11ba90536170a2b2a5e28002a5f728517603e5"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/robinhood-24hour-market.txt",
        "sha256": "1c93effadfd1e4d526bac05e17fe06e5d860d02c782840e8adc5d7241c554f73"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/schwab-24-5.txt",
        "sha256": "fe87306f4777bd468021ef10f1ff95c4c314730ad3c9907663e8872b56795b76"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/schwab-extended-hours.txt",
        "sha256": "59bb57bdc20e9b84cd1d669b9cc61da0110097bc7a7d7d4fbac48f9a241ee303"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/webull-overnight-faq.txt",
        "sha256": "c9cebb71bcbb1e36b97af8e00fd2f52592b85e42fd33d08b9b12ffbef0d6b338"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/ibkr-overnight.txt",
        "sha256": "3549cada68cd8e06e35eb40fb6e22da59d0db85f8dabd1906fe603b5a4021a9d"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/websearch-notes.txt",
        "sha256": "0680386d7a2d6203a62cf576e259e5e411d7ec43dfa49fa5490d6e02caea77c1"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/nasdaq-23-5-refetch.txt",
        "sha256": "111e73d07a95503d3216295ec47b73f10e4219dc5138188f3e75a23b6fb2ad90"
      },
      {
        "path": "reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/fidelity-extended-hours.txt",
        "sha256": "783947ce7768989c013974a8421dfd52f31d634ea7e7b2cddad4a785bc62e185"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-07-xtrends-run/evidence/23-hour-stock-trading/hours_output.json",
      "sha256": "dc0ad9c6bebd7f9ddf6249cbf6cfbf90711e296e7d89d86f80b5f1f73172578a"
    }
  },
  "caseUses": [],
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [],
    "scopeAndLimits": "Reported schedule and rule facts attributed to NYSE Arca, Nasdaq and each broker's own page (checked 2026-12-07); our modeled weekly hours by access tier; no testing of any broker.",
    "publicMethod": "In our internal modeling, we modeled three access tiers from published schedules and show the hours arithmetic beside the table so readers can check it.",
    "placement": "Section 2 table (top 40%) and the takeaway after the broker table"
  },
  "takeaway": "The exchanges now offer about 115 hours a week, but what you can use depends on your broker's route and order types; if your broker offers overnight trading, use limit orders inside the price band and keep size small, and skip overnight if you need a certain fill or trade thin names around news. Based on our internal modeling of three access tiers; changes if brokers announce routing to the exchange sessions or the SEC alters the bands."
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "regular_session_hours": 32.5,
  "tiers": [
    {
      "id": "1",
      "tier": "No overnight access (regular + 4a-8p extended only)",
      "weekly_hours": 80,
      "multiple_of_regular_session": 2.46
    },
    {
      "id": "2",
      "tier": "ATS-based 24/5 (Sun 8pm-Fri 8pm ET, Robinhood/Schwab style)",
      "weekly_hours": 120,
      "multiple_of_regular_session": 3.69
    },
    {
      "id": "3",
      "tier": "Exchange 23/5 (NYSE Arca/Nasdaq, Sun 9pm-Fri 8pm minus 4 one-hour pauses)",
      "weekly_hours": 115,
      "multiple_of_regular_session": 3.54
    }
  ],
  "price_band_examples": [
    {
      "reference_price": 100.0,
      "lower": 80.0,
      "upper": 120.0,
      "min_width_floor_dollars": 3.0
    },
    {
      "reference_price": 250.0,
      "lower": 200.0,
      "upper": 300.0,
      "min_width_floor_dollars": 3.0
    }
  ],
  "counterexample": "A buyer who needs a guaranteed fill (market order) or trades a thin small-cap after an after-hours earnings release should skip overnight: market orders are rejected and a limit may never fill."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/nyse-arca-extended-hours-faq.txt`
```
SOURCE: https://www.nyse.com/publicdocs/nyse/NYSE_Extended_Hours_Trading_FAQ.pdf
RETRIEVED_UTC: 2026-12-07T16:51:52Z
---
Extended-hours trading
Frequently asked questions
Updated November 2026
All times in this document refer to Eastern Time (ET).



General

Q: What will be the operating hours for NYSE Arca’s extended-hours trading?
A: Beginning Sunday, December 6, 2026, NYSE Arca will operate nearly continuously, offering trading 23
hours a day from 9:00 PM through 8:00 PM, five days a week. The trading week will begin at 9:00 PM on
Sunday and end at 8:00 PM on Friday. A 1-hour pause from 8:00 PM to 9:00 PM, Monday through
Thursday, will ensure proper trade clearance, system maintenance, processing of corporate actions, and
the transition to the next trade date. The governing rule is NYSE Arca Rule 7.34-E(T), which is
summarized in Regulatory Memo NYSE Arca RM-26-08 (November 10, 2026).

Q: What is changing with extended-hours trading?
A: NYSE Arca will introduce a new fourth trading session, the Overnight Trading Session (“Overnight
Session”), which will begin at 9:00 PM and end at 4:00 AM the following day. The timing of the existing
Early, Core and Late Sessions will not change. The Overnight Session will not have an opening auction;
the Early Session will continue to open at 4:00 AM with the Early Open Auction. Orders routed to the
Overnight Session will use a new TradingSessionID value.

Q: When will the new extended-hours trading be available on NYSE Arca?
A: The first Overnight Session will begin at 9:00 PM on Sunday, December 6, 2026, and trades in that
session will carry a trade date of Monday, December 7, 2026. Any updates will be shared via Trader
Update.

Q: Will other NYSE Group exchanges offer additional extended-hours trading?
A: No. NYSE, NYSE American, NYSE National and NYSE Texas will continue to operate within their
current trading hours. Securities listed on those exchanges, and on other listing exchanges, will be
eligible to trade on NYSE Arca during the Overnight Session.

Q: Will options be available for extended-hours trading?
A: NYSE American Options began extended trading hours on October 19, 2026, opening at 7:30 AM for a
select list of eligible symbols. For more information see the NYSE American Options extended hours
FAQ.

Q: Who will be able to trade on NYSE Arca during the extended hours?
A: US broker-dealers that are members of NYSE Arca (ETP Holders) will be the only entities allowed to
trade during the extended hours. All other firms will need to establish a relationship with an NYSE Arca
member to trade. A list of NYSE Arca members can be found here.



New York Stock Exchange                  Extended-hours FAQs for members | v 5.0 | November 2026   1
© 2026 Intercontinental Exchange, Inc.
Q: What symbols will be available during the Overnight Session?
A: All National Market System (NMS) securities will be eligible, including all US exchange-listed common
stocks, American Depositary Receipts (ADRs) and exchange-traded products (ETPs). Securities subject
to a regulatory halt or a corporate action halt will not trade until the halt is lifted (see “Price protections,
halts and clearly erroneous executions” below).

Q: Are there testing opportunities remaining before launch?
A: The final NYSE Arca industry test is scheduled for Friday, December 4, 2026. Firms may also continue
to test using test symbols in the production environment, which have been available since November 22.
The Securities Informati
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/nasdaq-trading-hours-faq.txt`
```
SOURCE: https://www.nasdaq.com/docs/nasdaq-global-trading-hours-faqs
RETRIEVED_UTC: 2026-12-07T16:51:52Z
---
Nasdaq global trading hours
Frequently Asked Questions


What are global trading hours?
To meet rising demand for U.S. equities across the globe, Nasdaq is engaging with regulators to offer nearly continuous trading 23
hours a day, 5 days a week, on the Nasdaq Stock Market.

The expanded trading schedule will include new trading hours from 9 p.m. to 3:55 a.m. Together with Nasdaq’s current extended
trading hours from 4 a.m. to 9:30 a.m. and 4 p.m. to 8 p.m., these hours will constitute Nasdaq’s Global Trading Session.

Nasdaq’s Global Trading Session enables issuers to more efficiently attract capital from across the globe while enabling investors to
broaden access and expand wealth-building opportunities.

The U.S. Trading Session, from 9:30 a.m. to 4:00 p.m. and marked by the Opening and Closing Crosses, will continue to set the
prices to drive investor transparency across all hours of market operation.

All times throughout this document are in Eastern Time (ET).


What changes can I expect as an investor?
Subject to SEC approval, Nasdaq will introduce a new trading session on the Nasdaq Stock Market from 9 p.m. to 3:55 a.m. ET.

Trading will commence at 9 p.m. ET on Sunday evening and conclude at 8 p.m. ET on Friday evening with a 1-hour industry-wide
trading pause from 8 p.m. to 9 p.m. ET daily to allow for processing and transition to the next trade date.


When will the new session be available on Nasdaq?
The industry’s transition to a 23-hour trading day is currently expected to occur on Sunday, December 6, 2026, pending SIP
readiness as well as any applicable SEC rule changes.


How will the existing Nasdaq Stock Market trading hours be impacted?
Currently the Nasdaq Stock Market operates from 4:00 a.m. to 8:00 p.m. There will be no substantive change to current
functionality or operations during this time frame.


Will other Nasdaq exchanges support the adjusted operating schedule?
No, Nasdaq Texas (NTX) and Nasdaq PSX equity exchanges will continue to operate on their current schedules; NTX: 7 a.m. to 7
p.m. and PSX: 8 a.m. to 5 p.m. Nasdaq options exchanges will also continue to operate on their current schedules.




nasdaq.com/23-5-trading                                                                                                              1
How will trade date and settlement be affected?
 • 9:00 p.m. to Midnight: Trades will be reported with the next calendar day’s trade date.

 • Midnight to 8:00 p.m.: Trades will be reported with the current day’s trade date.

Settlement terms will be based on trade date as they are today.


What about correspondent clearing arrangements?
Subject to SEC approval, if a member who seeks to trade in the new hours clears and settles trades through another member that is a
clearing member, the designated clearing member must complete and provide Nasdaq with a Clearing Letter of Guarantee before the
designating member’s MPID may be associated with an order-entry port enabled for trading between 9 p.m. and 3:55 a.m.


Will Nasdaq be available for trading on U.S. exchange holidays?
Yes, if a holiday falls between Monday and Thursday, trading will commence at 9 p.m. ET on the holiday evening. For example, if
Monday is a U.S. exchange holiday, trading will begin at 9 p.m. on Monday and continue until 8 p.m. on Tuesday.




nasdaq.com/23-5-trading                                    
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/quotedaddy-nasdaq-pr.txt`
```
SOURCE: https://www.nasdaq.com/press-release/us-stock-trading-now-runs-23-hours-day-five-days-week-2026-12-07
RETRIEVED_UTC: 2026-12-07T16:51:30Z
---

U.S. Stock Trading Now Runs 23 Hours a Day, Five Days a Week | Nasdaq
      Skip to main content
U.S. Stock Trading Now Runs 23 Hours a Day, Five Days a Week
Published
Dec 7, 2026 9:45am EST
linkedin
facebook
x
email
reddit
NEW YORK
, 
Dec. 7, 2026
 /PRNewswire/ -- 
Quote Daddy
 News Commentary - 
U.S
. stock exchanges did not close for the night on Sunday. At 
9:00 p.m. ET
 on 
Sunday, December 6
, the 
Nasdaq Stock Market
 and NYSE Arca opened overnight sessions that keep 
U.S
. equities trading 23 hours a day, five days a week, with a one-hour pause each weeknight from 
8:00 p.m. to 9:00 p.m. ET
. For the exchanges, brokers and data providers that produce and deliver the market's prices, Monday's open is the first full trading day under the new clock. 
Companies active in the market-quotation and trading-venue space this week include 
Nasdaq, Inc.
 (
Nasdaq
: NDAQ)
, 
Intercontinental Exchange, Inc.
 (NYSE: ICE)
, Cboe Global Markets, Inc. 
(Cboe: CBOE)
, 
CME Group Inc.
(
Nasdaq
: 
CME
)
, and 
Interactive Brokers Group, Inc.
(
Nasdaq
: IBKR)
.
A New Overnight Session, Built on Its Own Rules
The 
SEC
 approved 
Nasdaq
's 23/5 proposal on 
April 10, 2026
, and NYSE Arca filed its rule change on 
May 12, 2026
, effective upon filing. On NYSE Arca the day is now split into four sessions, with the new overnight session running from 
9:00 p.m. to 4:00 a.m. ET
. 
Nasdaq
 runs a night session over the same hours, followed by a day session from 
4:00 a.m. to 8:00 p.m. ET
.
The overnight hours come with guardrails. Overnight trading is limited to orders carrying a limit price, with temporary price bands of 20% above and below reference prices, and mandatory overnight halts for certain corporate actions such as splits, mergers and symbol changes. The NYSE itself is keeping its hours, while NYSE-listed stocks can trade overnight on NYSE Arca and other venues. Trade dates shift too: trades from 
9:00 p.m. to midnight ET
 carry the next calendar day's trade date.
…. CONTINUED. For more in-depth information on this sector, please visit us at 
https://QuoteDaddy.com
The Exchanges Wiring the Night Session
Nasdaq, Inc.
 (
Nasdaq
: NDAQ)
 built its night session on a second independent matching engine inside the 
Nasdaq Stock Exchange
, an approach the company 
said
 creates an extended trading day while minimizing the potential for disruption to the existing market model. 
Nasdaq
 TotalView, 
Nasdaq
 Basic and 
Nasdaq
 Last Sale all support the 
9:00 p.m. to 4:00 a.m. ET
 session, and its new 
Nasdaq
 Plus suite consolidates market data from 
Nasdaq
, 
Nasdaq
 PSX and 
Nasdaq
 Texas into a single solution built for the 23-hour day.
Intercontinental Exchange, Inc.
 (NYSE: ICE)
 owns NYSE Arca, the electronic exchange that opened its overnight session alongside 
Nasdaq
 on Sunday night. ICE 
reported
 on 
December 3
 that total average daily volume across its markets rose 12% year over year in November, with NYSE cash equities ADV up 10% and NYSE equity options ADV up 22%.
Cboe Global Markets, Inc. (Cboe: CBOE)
 moved its Cboe EDGX Equities Exchange to a 23x5 schedule effective 
December 6, 2026
, trade date 
December 7
, according to an exchange 
notice
. Cboe already runs overnight trading in its own index options: in November, its proprietary index options set a monthly average daily volume record of
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/yahoo-23-hour-trading.txt`
```
SOURCE: https://finance.yahoo.com/personal-finance/investing/article/235-stock-trading-arrives-dec-6-what-changes-for-investors-130000643.html
RETRIEVED_UTC: 2026-12-07T16:54:56Z
---

23-hour stock trading has begun. What it means for investors.
Oops, something went wrong
Skip to navigation  
Skip to main content  
ADVERTISEMENT 
Some offers on this page are from advertisers who pay us, which may affect which products we write about, but not our recommendations. See our 
Advertiser Disclosure
.
23-hour stock trading has begun. What it means for investors.
Yahia Barakah   
·
 Personal finance writer
Mon, December 7, 2026 at 6:25 AM PST
9 min read
The Nasdaq and several other U.S. stock exchanges moved to 23/5 trading, a schedule that runs 23 hours a day, five days a week, beginning Sunday, Dec. 6, at 9 p.m. ET. The new schedule adds an overnight session from 9 p.m. to about 4 a.m. ET. Regular hours stay the same, from 9:30 a.m. to 4 p.m. ET.
The overnight session allows for more time to respond to news that could move stock prices before the next trading day. But brokers decide whether to offer that session and which stocks can trade in it.
How 23/5 trading works
As of Dec. 6, the trading week at participating exchanges will begin at 9 p.m. ET on Sundays and end at 8 p.m. ET on Fridays. From Monday through Thursday, the schedule leaves a one-hour break between the end of after-hours trading and the start of the next trading day.
When the exchanges reopen at 9 p.m. ET, trades in the overnight session will count toward the next trading day. For example, Tuesday's trading day begins on Monday night at NYSE Arca, an exchange in the New York Stock Exchange (NYSE) group. Here's how it works:
Session
Hours (ET)
Overnight (Tuesday trading begins)
9 p.m. Monday to 4 a.m. Tuesday
Premarket
Tuesday, 4 a.m. to 9:30 a.m.
Regular
Tuesday, 9:30 a.m. to 4 p.m.
After-hours
Tuesday, 4 p.m. to 8 p.m.
Daily break
Tuesday, 8 p.m. to 9 p.m.
Nasdaq will end overnight trading at 3:55 a.m. ET, five minutes before its premarket session begins.
Say a company reports earnings at 8:30 p.m. ET on a Monday. That's during the break. On a participating exchange, the first chance to trade on that news is at 9 p.m. ET, during the overnight session. Those first trades show how investors react to the report before more buyers and sellers enter the market on Tuesday morning.
Which exchanges are moving to 23/5?
Five U.S. stock exchanges have announced or are targeting a Dec. 6 start for their 23/5 schedules:
Nasdaq Stock Market:
 Nasdaq's main U.S. stock exchange plans to move to a 23/5 schedule on Dec. 6.
NYSE Arca:
 Not to be confused with the main NYSE exchange, NYSE Arca is a separate exchange that lists many exchange-traded funds (ETFs). Arca will switch to 23/5 on Dec. 6, while the main NYSE will keep its current hours.
Cboe EDGX:
Options
 are Cboe's biggest business, but EDGX is one of its stock exchanges. On Dec. 6, EDGX plans to switch to 23/5 for the stocks and ETFs it already trades.
MEMX:
 MEMX is another place to buy and sell stocks and ETFs listed on exchanges like Nasdaq or the NYSE. It's targeting Dec. 6 for the start of its 23/5 schedule.
24X National Exchange:
 24X is a U.S. stock exchange built for nearly round-the-clock trading. It already trades stocks and ETFs during the day and plans to move to a 23/5 schedule on Dec. 6.
Learn more: 
How to trade options in 7 steps
Which brokers will support 23/5?
Several brokers plan to offer 23/5 trading on Dec. 6. Ot
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/robinhood-24hour-market.txt`
```
SOURCE: https://robinhood.com/us/en/support/articles/24hour-market/
RETRIEVED_UTC: 2026-12-07T16:52:30Z
HTTP: 200
---

Robinhood 24 Hour Market | Robinhood
Getting started
Account and login
Investing 
Investing with stocks: The basics
Extended-hours trading
Robinhood 24 Hour Market
Cancel or replace an order
Dividends
How to buy a stock
How to sell a stock
Market order
Limit order
Stop order
Stop limit order
Take profit / stop loss order
Trailing stop order
Stock, ETF, and options order routing
Fractional shares
Dividend reinvestment (DRIP)
About recurring investments and orders
Price alerts
Tax lots
Agentic trading and cards
Robinhood Gold
Robinhood Strategies
Robinhood Advisor Network
Robinhood Crypto
Robinhood Ventures
Robinhood Social
Robinhood Legend
Robinhood Derivatives
Retirement
Robinhood Concierge
Bank transfers and linking
Robinhood Banking
Robinhood Platinum Credit Card
Robinhood Gold Credit Card
Spending
Robinhood Wallet
Robinhood Chain
Documents and taxes
General questions
Investing with stocks: The basics
Help Center
Investing 
Investing with stocks: The basics
Robinhood 24 Hour Market
You can track and trade select stocks and ETFs on Robinhood even when other markets are closed, 24 hours a day, 5 days a week.
Robinhood 24 Hour Market is available from Sunday 8 PM ET through Friday 8 PM ET. Orders entered for the 24 Hour Market generally could be executed 12 AM-8 PM ET on a full trading day (meaning Monday-Friday except for 
stock market holidays and half-days
), 12 AM-5 PM ET on a stock market half-day, and 8 PM-12 AM ET on the day before either a full trading day or a stock market half-day.
Update on recent market volatility
Update on recent market volatility
For the 24 Hour Market, Robinhood uses Alternative Trading Systems (ATS) to execute overnight trading orders.
An ATS has its own risk controls to prevent stocks from trading more than a defined percentage above or below the price established near the end of an extended hours trading session. Public exchanges have similar controls to prevent extreme price movements during market hours, including Limit Up and Limit Down halts.
An ATS uses price bands based on the market price of a stock prior to 8 PM ET to help mitigate large price movements. This means individual securities in the 24 Hour Market won’t trade outside these pricing bands. An ATS may also reject orders with limit prices outside of these price bands.
Keep in mind, you can continue to place orders during 
market or extended trading hours
, which aren’t impacted by ATS pricing bands.
For example, let’s say YOWL trades at $10 a share at 7:30 PM ET, which is an ATS reference price for YOWL during that day’s 24 Hour Market. This means that ATS price bands for YOWL during the overnight session are $8 (low) and $12 (high). Therefore, YOWL won’t trade outside the price bands from 8 PM ET through 4 AM ET on the next trading day. ATS may also reject orders for YOWL with limit prices outside of these price bands.
24-hour trading
24-hour trading
Use your Robinhood account to trade when you want to during the trading week. Check out 
Lists
 → 
24 Hour Market
 to get started.
Place an order
You can trade 
whole-share
, 
limit orders
 of any assets included in our 
24 Hour Market
 list. To place an order in the app or on the web:
Select a stock in the 
24 Hour Market
 list
Select 
Trade
 → 
Buy
 or 
Sell
Select 
Dollars
 or 
Shares
 at top right of the screen to view the order type menu, and then select:
Limit Order
 t
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/schwab-24-5.txt`
```
SOURCE: https://www.schwab.com/learn/story/ins-and-outs-245-trading
RETRIEVED_UTC: 2026-12-07T16:52:31Z
HTTP: 200
---

The Ins and Outs of 24/5 Trading | Charles Schwab
Search Learn
Trading
The Ins and Outs of 24/5 Trading
Around-the-clock trading gives traders the freedom to trade on their schedule, not the market's. But 24/5 trading has unique risks that require an adjusted approach.
August 15, 2025
•
Joe Mazzola
 • 
Advanced
 • 
Beginner
Picture this: It's Thursday night and 
news breaks
 that a major tech company has been hit with a cybersecurity breach. Within minutes, social media is ablaze and investors are scrambling to assess the damage.
It used to be that traders would have to wait until Friday morning's opening bell to alter their positions, but now several brokerages—including Schwab—offer 
24/5 trading
. This allows clients to trade from 8 p.m. Eastern time (ET) on Sunday through 8 p.m. ET on Friday with just five minutes of downtime before and after the regular trading session (see "Extended-hours trading with the thinkorswim
®
 platform").
However, it's not all upside. Traders should understand the heightened risks around 24/5 trading—and what they can do to adjust their approach.
More opportunity, more risk
There are fundamental differences to trading outside standard market hours:
Less liquidity
: With fewer traders active after hours, even popular stocks experience lower trading volumes, which can lead to wider bid/ask spreads that could amplify losses or reduce profits.
More volatility
: By the same token, having fewer trades means stocks are potentially exposed to greater and more frequent price fluctuations. This can be particularly likely during 
earnings season
, since many earnings announcements occur after the standard trading day has ended.
Uncertain prices
: Unlike regular trading hours, during which brokers must fill orders at the best available price across all trading venues, an after-hours quote may not reflect the best available price in the market.
Broker-imposed restrictions
: Most brokers accept only 
limit orders
 for trades placed outside regular market hours, meaning your trade will execute only if the stock reaches your specified price (or better). A broker may also limit trades to just a portion of the market or cancel unfilled after-hours orders prior to the start of regular trading hours.
Dive deeper into your trading strategy.
Explore thinkorswim®
Learning to adjust
It's wise to go slow and use more cautious tactics when it comes to extended-hours trading, which might include:
Taking smaller positions
: Generally speaking, many traders may not see after-hours trading as the time to take big swings. Instead, traders might consider buying or selling just a portion of their overall trade at different times to reduce the risk of uncertain pricing. For example, if a test trade goes through at an advantageous price, it might make sense to open another similarly sized position in short order. However, if the initial trade doesn't go as intended, waiting until conditions improve could make more sense.
Focusing on more-liquid stocks
: Stocks that attract more investor attention may have higher trading volumes and therefore greater liquidity, which could result in narrower bid-ask spreads and a better chance of transacting at a desired price.
Avoiding off-peak hours
: Liquidity is typically highest in the hour before the market opens and the hour after it closes (the latter being when many companies repo
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/schwab-extended-hours.txt`
```
SOURCE: https://www.schwab.com/stocks/extended-hours-trading
RETRIEVED_UTC: 2026-12-07T16:52:31Z
HTTP: 200
---

Extended Hours Trading: Pre-Market & After-Hours Trading | Charles Schwab
        Skip to main navigation
        Skip to content
Accounts
Brokerage and Trading
Retirement Accounts (IRAs)
Education and Custodial
Personal Choice Retirement 
Small Business
Accounts by Financial Goal
Open an Account
Trading
Schwab Trading®
thinkorswim® Trading Platforms
Platforms Overview
Education
Support
Order Execution
Research
Investment Products
Mutual Funds
ETFs
Stocks
Options
Futures
Bonds, CDs & Fixed Income
Money Market Funds
Cash Solutions & Rates
Annuities
Cryptocurrency
More Investment Products
Banking & Borrowing
Bank Offerings
Checking
Savings
Home Loans & Rates
Pledged Asset Line
Credit Cards
Featured Offerings
Schwab Investing Themes™
Schwab Starter Kit™
Schwab Personalized Indexing™
Generating Retirement Income
Tax-Efficient Investing
Schwab Personal Trust Services
Alternative Investments
Fractional Shares
Advice Solutions
Schwab Wealth Advisory™
Automated Investing
More Advice Solutions 
Financial Planning
Financial Planning Offering 
How Much You Need to Retire
Planning Calculators
Complimentary Plan
Pricing
Commissions and Fees
Understanding Investment Fees
Low-Cost Investments
Transferring Accounts
Costs and Considerations
Other Details
Client Relationship Summaries
$0 online equity trade commissions + Satisfaction Guarantee.
See our pricing
The Schwab Difference
Why Choose Schwab
Our Education
Our Satisfaction Guarantee
Our Security Knowledge Center
Our Experts
Our Account Protections
Ways to Invest with Us
Overview
Self-Directed Investing                     
Active Trading
Automated Investing
Wealth and Investment Management Solutions
How We Compare
Compare Us to Our Competitors
See Our #1 Rankings
More choices. More ways to invest how you want.
Explore ways to invest
            Extended Hours Trading
Trade equities even when the U.S. exchanges are closed and get award-winning support 24/7.
      Open an account
Already a client? Log in to get started
            Pre-market and after-hours trading at Schwab
Take advantage of breaking news and events when they happen—24 hours a day, 5 days a week.
            24/5 trading for over 1,300 popular stocks and ETFs.
Trade all S&P 500, NASDAQ 100, and Dow 30 stocks, plus over 600 ETFs, on any thinkorswim
®
 platform 24 hours a day, 5 days a week. You can also trade any listed equity during extended hours on all Schwab platforms.
See how to place trades during extended hours 
See how to place a 24/5 trade on thinkorswim
            24/7 help from trading specialists: When you're up, we're up.
Enjoy the same high-quality trade support Schwab is known for even when the exchanges are closed, whether it's early in the morning or late at night.
Connect with our support team 24/7 via phone and chat on Schwab.com or the thinkorswim platforms.
            Extended hours trading sessions
Outside of the regular U.S. exchange market hours of 9:30 a.m. to 4:00 p.m. ET, Schwab offers extended pre-market and after-hours trading sessions on all of our platforms. Additionally, extended+overnight (24/5) trading of all S&P 500, Nasdaq 100, and Dow 30 stocks, plus over 600 exchange-traded funds (ETFs) is available on any thinkorswim platform. That's over 1,300 stocks and ETFs to choose from.
            Pre-market session:  7:00 a.m. to 9:25 a.m.
Orders eligible for pre-market execution must be pla
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/webull-overnight-faq.txt`
```
SOURCE: https://www.webull.com/help/faq/10988-All-about-24-5-trading
RETRIEVED_UTC: 2026-12-07T16:52:32Z
HTTP: 200
---

All About Overnight Trading - Webull
Help Center
Trading and Investing
Equities Trading
All About Overnight Trading
Category
About Us
Account and Login
Bank Transfer
Account Transfer
Trading and Investing
Equities Trading
Options Trading
Margin Trading
Futures Trading
Perps Trading
Event Trading
Fixed Income Trading
Mutual Funds
Capital Markets
Corporate Actions
Webull Advisors
Market Closures
Crypto
Retirement
Documents and Taxes
Webull Premium
Promotions
Market Data and Analysis
Platform Navigation and Features 
All About Overnight Trading
What is overnight trading?
Overnight trading offers access to an extended trading session, which operates from 8:00 PM to 4:00 AM ET, Sunday through Thursday. The addition of this overnight session enables trading 24 hours a day, 5 days a week (for select securities).
How does overnight trading work?
Overnight trading executions and quote data are provided by overnight alternative trading systems. This alternative trading system functions outside of traditional stock exchanges, linking buyers and sellers to facilitate trades. Major price fluctuations, corporate actions, and modifications to internal risk controls can temporarily or permanently affect the securities available for trading.
How does overnight trading affect settlement?
Trades placed during regular trading hours will settle in the same night's overnight trading session. While the trades are considered settled, the funds will not be available for withdrawal until the following morning.
How do I place an overnight trade?
Make sure you read and understand the Extended Hours Trading Disclosure before placing a trade. You can find it at 
https://www.webull.com/policy
. No additional permissions or applications are needed to enable overnight trading on your account.
Mobile App:
Confirm that the stock you are trading is tradeable in the overnight session (
24H 
icon).
Navigate to
 Trade ➝ Buy
 or 
Sell
.
Tap
 Order Type
: 
Limit
.
Specify a 
Limit Price
 and 
Quantity
.
Select
 Trading Hours: Overnight
.
Select
 Time-in-Force: Day
.
Tap
 Confirm 
to submit your order.
Desktop App:
Confirm that the stock you are trading is tradeable in the overnight session (
24H
 icon).
Right click on the chart 
➝ Create New Order
Click 
Order Type: Limit.
Specify a
 Limit Price 
and
 Quantity.
Select 
Trading Hours: Overnight.
Place Order
Overnight trading and Overnight market data are not supported on the iPad HD version of the app.
What rules should I be aware of?
Shorting is not available in the overnight session.
Only LIMIT orders are available. Market, Stop, Stop Limit and Trailing Stop orders are not available in the overnight session.
Fractional orders are not available.
Only day orders are supported in the overnight session. Day orders will remain open until the end of the overnight trading session. If un-filled, the order will be automatically cancelled at 4:00 AM ET.
Margin usage is not available in the overnight session. If your order’s dollar amount exceeds your Cash Buying Power, the order will be rejected.
Selecting overnight hours will ensure your trade is active between 8:00 PM and 4:00 AM ET. Your trade will not be active in the extended or regular trading session (4:00 AM to 8:00 PM ET).
If your account holds any short position, including covered options, your buying power for the overnight session will be $0.
How is buying
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/ibkr-overnight.txt`
```
SOURCE: https://www.interactivebrokers.com/en/trading/us-overnight-trading.php
RETRIEVED_UTC: 2026-12-07T16:52:33Z
HTTP: 200
---

Overnight Trading | Interactive Brokers LLC
Interactive Brokers Home
Ask a Question 
Portal Login
Open Account
Back
OPEN ACCOUNT
Start Application
Finish an Application
What You Need
A Guide to Choosing the Right Account
IBKR Prediction Markets
Why IBKR
Back
Why IBKR
Why Choose IBKR
Discover why millions choose us
IBKR Comparison
See how your broker compares
Our Awards
Industry-recognized excellence
Strength & Security
Strong client protection
Best Execution
Maximize execution quality, minimize market impact
Products
Back
PRODUCTS
Trading & Investment Products
Stocks
ETFs
Options
Futures/Futures Options
Spot Currencies
US Spot Gold
Bonds
Mutual Funds
Prediction Markets
Hedge Funds
Products and Exchange Search
Tools & Analytics
AI Integration
Top Ten Products
IBKR APIs
Research and News
Order Types
Securities Financing
Fundamentals Explorer
Risk Navigator
Options Trading Tools
Features
Top Features
24/5 Trading
Fractional Shares
Recurring Investments
Sustainable Investing
Platforms
Back
PLATFORMS
Platforms
Client Portal
Browser-based trading and account management
IBKR Desktop
Our newest streamlined, high-speed platform
IBKR Mobile
Powerful trading on iOS and Android
Trader Workstation (TWS)
Professional trading platform
IBKR GlobalTrader
Simplified mobile trading
IBKR Prediction Markets
Trade yes-or-no questions on events
IMPACT
Sustainable investing app
Compare All IBKR Platforms
Explore our award-winning platforms
Trading & Portfolio Services
Paper Trading
Try IBKR risk-free with simulated funds.
PortfolioAnalyst
Insights via unified portfolio data
Reporting
Professional-grade reporting for all investors
Interactive Advisors
Smart diversified portfolios built around goals
Global Outsourced Trading Desk
Execution support for large or complex trades
Third Party Integration
Link trading and reporting with external systems
IBKR GlobalAnalyst
Scan global stocks for opportunities
IBKR ATS
Zero Spread Trades on Block Orders 
Cash & Account Services
Cash Management
Earn, spend, and manage cash seamlessly
Investors' Marketplace
Connect with third-party services
Account Types
Back
ACCOUNT TYPES
For Individuals
Personal Brokerage Accounts
For individual, joint, trust and retirement
Non-Professional Advisor
For exempt advisors serving 15 or fewer clients
For Institutions
Financial Advisors
Manage client portfolios at low cost.
Hedge Funds
Execute complex strategies across global markets.
Proprietary Trading Groups
Run multiple strategies with one account.
Introducing Brokers
Launch and scale your brokerage business.
Other Institutions
One platform for institutional trading and management.
Pricing
Back
PRICING
Commissions, Rates & Fees
Commissions
Fixed, Tiered and $0 Commissions
Margin Rates
Competitive borrowing rates as low as 
4.38%
Interest Rates
Earn interest on cash balance up to USD 
3.38%
Short Sale Cost
Calculate the cost of borrowing stock
Stock Yield Enhancement Program
Earn extra income lending fully-paid shares
IBKR Lite
Explore our $0 commission account
No Transaction Fee ETFs
"Fee waived" program with over 150 ETFs
Other Fees
Institutional client account minimum and client billing
Research & Data
Market Data
Real-time and delayed data
Short Securities Availability
Search for real-time availability
Education
Back
EDUCATION
IBKR Campus
Traders' Academy
Traders' Insight Daily Commentary
IBKR Quant Blog
IBKR
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/websearch-notes.txt`
```
RETRIEVED_UTC: 2026-12-07T16:54:56Z
Secondary/aggregator corroboration via WebSearch (not primary; used only for context, never as sole support):
- Principal outage: Neowin, BleepingComputer (quote "Our investigation has not found any impact to customer data or customer accounts"), TheStreet; law-firm notice says employers may have had trouble submitting payroll contributions (UNCONFIRMED, not a Principal statement; not asserted).
- Brokers: Webull help center says overnight 8 PM-4 AM ET Sun-Thu via ATS (page text in webull-overnight-faq.txt). Fidelity primary pages blocked (HTTP 403 to curl; WebFetch returned a landing page with no extended-hours content): NO Fidelity claim is made beyond "verify with Fidelity".
- Reuters (via Fidelity news, 403): ~0.9% of prior average daily volume in overnight so far. NOT used (primary unreadable).

```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/ac.23hour.csv`
```
seed,suggestion,via
23 hour stock trading,what 23 hour stock trading hours,question:what
23 hour stock trading,what 23 hour stock trading is today,question:what
23 hour stock trading,what 23 hour stock trading time,question:what
23 hour stock trading,what 23 hour stock trading strategy,question:what
23 hour stock trading,what 23 hour stock trading is best,question:what
23 hour stock trading,is stock trading 24 hours,question:what
23 hour stock trading,can you trade stocks 24 hours a day,question:what
23 hour stock trading,is stock trading 24/7,question:what
23 hour stock trading,how 23 hour stock trading works,question:how
23 hour stock trading,how 23 hour stock trading is done,question:how
23 hour stock trading,how to trade stocks 24 hours a day,question:how
23 hour stock trading,why 23 hour stock trading is bad,question:why
23 hour stock trading,why 23 hour stock trading is good,question:why
23 hour stock trading,why 23 hour stock trading hours,question:why
23 hour stock trading,why 23 hour stock trading is better,question:why
23 hour stock trading,why 23 hour stock trading is not allowed,question:why
23 hour stock trading,is 23 hour stock trading good,question:is
23 hour stock trading,is 23 hour stock trading worth it,question:is
23 hour stock trading,is 23 hour stock trading legal,question:is
23 hour stock trading,is 23 hour stock trading allowed,question:is
23 hour stock trading,is 23 hour stock trading legal in usa,question:is
23 hour stock trading,can you trade stocks 24 hours,question:is
23 hour stock trading,does 23 hour stock trading work,question:does
23 hour stock trading,does 23 hour stock trading still work,question:does
23 hour stock trading,does 23 hour stock trading count,question:does
23 hour stock trading,can 23 hour stock trading work,question:can
23 hour stock trading,can 23 hour stock trading be taxed,question:can
23 hour stock trading,should 23 hour stock trading be 2,question:should
23 hour stock trading,should 23 hour stock trading be done on,question:should
23 hour stock trading,should 23 hour stock trading be 1,question:should
23 hour stock trading,is daily stock trading worth it,question:should
23 hour stock trading,should 23 hour stock trading,question:should
23 hour stock trading,should 23 hour stock trading work,question:should
23 hour stock trading,when 23 hour stock trading start,question:when
23 hour stock trading,when 23 hour stock trading ends,question:when
23 hour stock trading,when 23 hour stock trading work,question:when
23 hour stock trading,where 23 hour stock trading is legal,question:where
23 hour stock trading,where 23 hour stock trading available,question:where
23 hour stock trading,where 23 hour stock trading in usa,question:where
23 hour stock trading,where 23 hour stock trading starts,question:where
23 hour stock trading,24 hour stock market clock,question:where
23 hour stock trading,is there a 24 hour stock market,question:where
23 hour stock trading,which 23 hour stock trading is best,question:which
23 hour stock trading,which 23 hour stock trading platform is best,question:which
23 hour stock trading,which 23 hour stock trading app is best,question:which
23 hour stock trading,23 hour stock trading app,alphabet:a
23 hour stock trading,23 hour stock trading api,alphabet:a
23 hour stock trading,23 hour stock trading account,alphabet:a
23 hour stock trading,23 hour stock trading after hours,alphabet:a
23 hour stock trading,23 hour stock trading app free,alphabet:a
23 hour stock trading,23 h
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/evidence/23-hour-stock-trading/hours_model.py`
```
#!/usr/bin/env python3
"""Weekly tradable hours by broker access tier, and overnight price-band examples. Modeled from published schedules."""
import json
def hrs(a,b): return b-a
# Week measured from Sunday 00:00 as hour 0.
regular=5*6.5
extended_standard=5*16            # 4:00 a.m.-8:00 p.m. ET Mon-Fri (NYSE Arca Early+Core+Late)
exchange_23_5=(4*24+20)-(21)      # Sun 21:00 -> Fri 20:00 = 4d23h =119h ; hours measured below
span=(5*24+20)-(0*24+21)          # Fri 20:00 minus Sun 21:00
pauses=4*1                        # 8-9 p.m. pause Mon-Thu
exchange=span-pauses
ats_24_5=(5*24+20)-(0*24+20)      # Sun 20:00 -> Fri 20:00 (Robinhood 24 Hour Market window)
tiers=[
 {"id":"1","tier":"No overnight access (regular + 4a-8p extended only)","weekly_hours":extended_standard},
 {"id":"2","tier":"ATS-based 24/5 (Sun 8pm-Fri 8pm ET, Robinhood/Schwab style)","weekly_hours":ats_24_5},
 {"id":"3","tier":"Exchange 23/5 (NYSE Arca/Nasdaq, Sun 9pm-Fri 8pm minus 4 one-hour pauses)","weekly_hours":exchange},
]
for t in tiers: t["multiple_of_regular_session"]=round(t["weekly_hours"]/regular,2)
bands=[]
for ref in (100.0,250.0):
    bands.append({"reference_price":ref,"lower":round(ref*0.8,2),"upper":round(ref*1.2,2),"min_width_floor_dollars":3.0})
out={"regular_session_hours":regular,"tiers":tiers,"price_band_examples":bands,
 "counterexample":"A buyer who needs a guaranteed fill (market order) or trades a thin small-cap after an after-hours earnings release should skip overnight: market orders are rejected and a limit may never fill."}
print(json.dumps(out,indent=2))

```
### `reports/mindmap-pass/2026-12-07-xtrends-run/evidence/23-hour-stock-trading/hours_output.json`
```
{
  "regular_session_hours": 32.5,
  "tiers": [
    {
      "id": "1",
      "tier": "No overnight access (regular + 4a-8p extended only)",
      "weekly_hours": 80,
      "multiple_of_regular_session": 2.46
    },
    {
      "id": "2",
      "tier": "ATS-based 24/5 (Sun 8pm-Fri 8pm ET, Robinhood/Schwab style)",
      "weekly_hours": 120,
      "multiple_of_regular_session": 3.69
    },
    {
      "id": "3",
      "tier": "Exchange 23/5 (NYSE Arca/Nasdaq, Sun 9pm-Fri 8pm minus 4 one-hour pauses)",
      "weekly_hours": 115,
      "multiple_of_regular_session": 3.54
    }
  ],
  "price_band_examples": [
    {
      "reference_price": 100.0,
      "lower": 80.0,
      "upper": 120.0,
      "min_width_floor_dollars": 3.0
    },
    {
      "reference_price": 250.0,
      "lower": 200.0,
      "upper": 300.0,
      "min_width_floor_dollars": 3.0
    }
  ],
  "counterexample": "A buyer who needs a guaranteed fill (market order) or trades a thin small-cap after an after-hours earnings release should skip overnight: market orders are rejected and a limit may never fill."
}

```
### `reports/mindmap-pass/2026-12-07-xtrends-run/brief.txt`
```
- [FRUSTRATION] Locked out of your Principal 401(k)? What the outage means and what to do — Principal took its website, app, portals and call centers offline after spotting suspicious activity on Dec 2. It says the incident is contained, no impact on customer data found, restoring systems in stages. Site has 401(k) pages but nothing on account access or outages. Why now: X posts 16 (Dec 4) to 87 (Dec 6) to 105 (Dec 7). Sources: https://www.kcci.com/article/principal-financial-reports-technology-disruption-in-des-moines/74624871
- [FRUSTRATION] 23-hour stock trading: how it works and which brokers have it — Nasdaq and NYSE Arca overnight session 9pm to 4am ET, limit orders only. Site has no extended-hours page. Why now: started Dec 6. Sources: https://www.nasdaq.com/press-release/us-stock-trading-now-runs-23-hours-day-five-days-week-2026-12-07, https://finance.yahoo.com/personal-finance/investing/article/235-stock-trading-arrives-dec-6-what-changes-for-investors-130000643.html

```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/coverage-lookup.txt`
```
coverage_lookup: 2 candidate(s) vs 962 repo pages / 993 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1497 past-chart lines

### /retirement/principal-401k-outage  — row - · create new content
keyword: principal 401k outage; principal 401k login not working; principal financial outage
reader question (new page intent): Is my Principal 401(k) money safe during the outage and what should I do?
lookup terms: principal 401k outage login not working financial   format cues: -

Possible existing homes: none found in the repo page data, the search index or the sitemaps.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-12-01-xtrends.md [table] | Reader gap, news-driven plus evergreen: Apple Cash had an Apple-listed issue Nov 30 4:00-7:12 p.m. PST (resolved) and readers search 'apple cash not working', 'apple cash pending', 'cancel apple cash payment' (autocomp
- 2026-12-01-xtrends.md [exclusions] - Double-charge/outage-chatter claims from the IBTimes AU article: not verified by Apple's status feed; not asserted.
- 2026-12-02-tool-usage.md [table] | 529-savings-calculator (12 people, 12 uses). Persona 2026-12-02: mother, phone, $300/mo into a 529 gets $116,206 at 18 and a shortfall line when she enters a college cost, but no next step on aid. Verdict fit, books on
- 2026-12-03-xtrends.md [table] | News-driven plus evergreen: the OCC closed United Fidelity Bank, fsb (Evansville, IN; about $5.9B assets, $5.4B deposits) on Nov 27, 2026; First-Citizens Bank & Trust assumed substantially all deposits (FDIC press rele
- 2026-12-06-keyword-gap.md [table] | Direct-intent calculator gap (lookup: /compare/usda-loan-vs-fha-loan is a comparison (reader goal: choose between loans), not a payment tool). Cluster evidence: Primary: calculate usda mortgage 3,600 (KD 53); usda home
- 2026-12-07-comparison.md [table] | Lens 1/3 comparison: 'simple vs compound interest' 3600/mo KD 43 (semrush, 2026-12-07). lookup: no dedicated /compare/ page; closest pages cover it in passing or not at all. SERP winnable, AI Overview present. | Create
Commits naming the topic: none
Same run overlap: none

### /investing/23-hour-stock-trading  — row - · create new content
keyword: 23 hour stock trading; overnight stock trading; nasdaq 23 hour trading brokers
reader question (new page intent): How does 23-hour stock trading work and which brokers offer it?
lookup terms: v23 hour stock trading overnight nasdaq broker   format cues: -

Possible existing homes: none found in the repo page data, the search index or the sitemaps.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-09-30-robinhood.md [exclusions] - **Already shipped (f28f0e2, 2026-09-09):** "robinhood agentic trading" (2,900) → `/guides/robinhood-agentic-trading-explained` (enriched by row 1, not recreated); "robinhood ai alternatives" → `/roundup/robinhood-agent
- 2026-10-19.md [table] | Lens 2 (adjacent, highest measured demand). Cluster "how to buy SpaceX stock": `how to buy spacex stock` 7,400/KD 22 (ahrefs), `how to buy stock in spacex` 800/KD 0, `how to buy spacex stock 2026` 500, `how to buy spac
- 2026-10-27-xtrends.md [table] | 2 | Lens 2 (news-driven, scout bullet "Can you buy Anthropic IPO shares?"). `anthropic stock` 110,000/mo KD 10 and `anthropic ipo` 74,000/mo KD 20 (DataForSEO measured); `how to buy anthropic stock` est. 250-2,500 (ban
- 2026-11-09-competitor-9031ce2b2c89.md [tab
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/volumes.json`
```
{
 "rows": [
  {
   "keyword": "principal 401k",
   "volume": 90500,
   "volume_low": 90500,
   "volume_high": 90500,
   "kd": "28",
   "cpc": "3.74",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "principal 401k login",
   "volume": 22200,
   "volume_low": 22200,
   "volume_high": 22200,
   "kd": "23",
   "cpc": "3.23",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "principal financial login",
   "volume": 33100,
   "volume_low": 33100,
   "volume_high": 33100,
   "kd": "39",
   "cpc": "0.05",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "is my 401k safe",
   "volume": 90,
   "volume_low": 90,
   "volume_high": 90,
   "kd": "47",
   "cpc": "2.13",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "401k hacked",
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
   "keyword": "23 hour trading",
   "volume": 40,
   "volume_low": 40,
   "volume_high": 40,
   "kd": "39",
   "cpc": "21.06",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "23 hour stock trading",
   "volume": 20,
   "volume_low": 20,
   "volume_high": 20,
   "kd": "0",
   "cpc": "4.5",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "overnight stock trading",
   "volume": 140,
   "volume_low": 140,
   "volume_high": 140,
   "kd": "56",
   "cpc": "3.71",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "24 hour stock trading",
   "volume": 170,
   "volume_low": 170,
   "volume_high": 170,
   "kd": "57",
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
   "keyword": "overnight trading",
   "volume": 880,
   "volume_low": 880,
   "volume_high": 880,
   "kd": "58",
   "cpc": "3.49",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "nasdaq 23 hour trading",
   "volume": 110,
   "volume_low": 110,
   "volume_high": 110,
   "kd": "47",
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
   "keyword": "stock market hours",
   "volume": 22200,
   "volume_low": 22200,
   "volume_high": 22200,
   "kd": "66",
   "cpc": "3.01",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": tr
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/serp.json`
```
{
 "rows": [
  {
   "keyword": "principal 401k outage",
   "verdict": "winnable",
   "forum_dominated": false,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "finimize.com",
    "news.orx.org",
    "www.actionnews5.com",
    "www.threads.com",
    "beyondmachines.net",
    "www.reddit.com",
    "app.benefitevent.retirement.workforce.dev.principal.com"
   ],
   "major_domains": [],
   "forum_domains": [
    "www.reddit.com"
   ],
   "serp_feature_mix": {
    "ai_overview": 1,
    "images": 1,
    "organic": 8,
    "people_also_ask": 1
   },
   "paa": [
    "Is the principal website down?",
    "Why is my online banking not working?",
    "Is Fifth Third Bank having problems today?",
    "Is Wells Fargo online system down?",
    "Is there a glitch with Wells Fargo?",
    "Why does Wells Fargo say online access is currently unavailable?"
   ],
   "related_searches": [],
   "recommended_shape": "standard article/guide is viable",
   "evidence": "AI Overview present",
   "se_results_count": 91
  },
  {
   "keyword": "principal financial outage",
   "verdict": "winnable",
   "forum_dominated": true,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "www.facebook.com",
    "www.gjsentinel.com",
    "www.instagram.com",
    "www.allpoliticsnow.com",
    "www.facebook.com"
   ],
   "major_domains": [],
   "forum_domains": [
    "www.facebook.com",
    "www.facebook.com"
   ],
   "serp_feature_mix": {
    "ai_overview": 1,
    "images": 1,
    "organic": 8,
    "people_also_ask": 1
   },
   "paa": [
    "Is the principal website down?",
    "Is FCB online banking down?",
    "Is Morgan Stanley experiencing an outage?",
    "Why is my online banking not working?",
    "Is current Online Banking down today?",
    "Is there a banking crisis today?"
   ],
   "related_searches": [],
   "recommended_shape": "experience-led / operator-voice or interactive tool \u2014 a vendor explainer will not outrank first-person community answers",
   "evidence": "forum/community results own the SERP (www.facebook.com) incl. #1; AI Overview present",
   "se_results_count": 98
  },
  {
   "keyword": "23 hour stock trading",
   "verdict": "winnable",
   "forum_dominated": true,
   "ai_overview_present": true,
   "ai_overview_cited_domains": [],
   "featured_snippet": null,
   "top10_domains": [
    "www.youtube.com",
    "www.facebook.com",
    "www.instagram.com",
    "www.indexbox.io",
    "edition.cnn.com",
    "www.facebook.com",
    "daytradingtoolkit.com"
   ],
   "major_domains": [],
   "forum_domains": [
    "www.youtube.com",
    "www.facebook.com",
    "www.facebook.com"
   ],
   "serp_feature_mix": {
    "ai_overview": 1,
    "organic": 7,
    "people_also_ask": 1,
    "perspectives": 1,
    "video": 1
   },
   "paa": [
    "Is the US market open now?",
    "Who owns 90% of the US stock market?",
    "How much money do day traders with $100,000 accounts make per day on average?",
    "What is 23 hour trading?",
    "Can you make $1000 a day with day. Trading?",
    "Is it better to trade on the 24 hour market?"
   ],
   "related_searches": [],
   "recommended_shape": "experience-led / operator-voice or interactive tool \u2014 a vendor explainer will not outrank first-person community answers",
   "evidence": "forum/community results own the SERP (www.youtube.com, www.facebook.com) incl. #1; AI Overview present",
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/nasdaq-23-5-refetch.txt`
```
SOURCE: https://www.nasdaq.com/23-5-trading
RETRIEVED_UTC: 2026-12-07T17:01:05Z
---
23/5 Trading Information Hub | Nasdaq
Skip to main content
Products
Featured Products
By Objective
By Institution
View All
Global Index Solutions
Nasdaq Calypso
Financial Crime Management Technology
Digital Liquidity Networks
Trade & Invest in Markets
List on Nasdaq
Manage Governance, Risk & Compliance
Power & Protect Financial Systems
Harness Data & Intelligence
Asset Managers
Banks & Brokers
Corporates
Investors
Market Operators & FMI
Regulators & Central Banks
Markets
U.S. Activity
European Activity
List on Nasdaq
Data Feeds & Products
Market Resources
Stocks
Options
ETFs
Mutual Funds
Indexes
Cryptocurrency
IPOs
Symbol Screener
U.S. Most Active
Nasdaq Top 100
Shares
Indexes
Fixed Income
Options & Futures
ETPs
Warrants & Certificates
Funds
News
Explore All European Markets
Nasdaq Listings
U.S. ETF Listings
Transfer to Nasdaq
List on European Markets
European ETP Listings
U.S. Market Data
Nasdaq-100 Index
Nasdaq-100 Index Options
European Market Data
Nasdaq Global Indexes
Nasdaq Data Link
Earnings Calendar
Economic Calendar
Dividends Calendar
IPO Calendar
Market Holidays
North American Markets
Market Structure
U.S. Regulation
European Regulation
Public Policy Hub
Insights
Insights & News
Nasdaq Originals
Perspectives
Education
Newsroom
Nasdaq Economic Institute
Newsletters
Driving Excellence
Nasdaq Public Policy Resources
Rewrite Tomorrow
Trust is the Traction
Frontiers of the Future
The Winning Formula
Journey Across the Financial System
The Print with Phil Mackintosh
Options Insights with Kevin Davitt
Regulatory Roundup with Tony Sio
Index Research Insights
Just for Funds
Nasdaq IPO Academy
Derivatives Academy
Nasdaq ETF Education
FinTech Education & Learning Services
Nasdaq Center for Board Excellence
About
About Us
Policy
Purpose
View All
Our People
Board of Directors
Nasdaq MarketSite
Careers
Investor Relations
Market Structure Policy
Public Policy
Sustainability
Nasdaq and the Cloud
Nasdaq Purpose
Nasdaq Foundation
Nasdaq Entrepreneurial Center
Nordic Foundation
Purpose@Work
Login
23/5 Trading Information Hub
As of December 6, as part of a broader industry shift, the Nasdaq Stock Market expanded its trading schedule allowing nearly continuous trading 23 hours a day five days a week.
23/5 Trading
Nasdaq: Now Trading 23 Hours a Day
Frequently Asked Questions
On December 6, 2026, Nasdaq extended to 23 hours of trading, 5 days a week.
Global Trading Session
: 9:00 pm-9:30 am & 4:00 pm-9:00 pm ET
US Trading Session
: 9:30 am-4:00 pm ET (Opening and Closing Crosses)
Nasdaq Explains
What is 23/5 Trading?
What the industry is calling “23/5 trading” reflects a broader shift in how capital moves around the world. As investing becomes increasingly global, market infrastructure is evolving to provide greater access while maintaining the protections and transparency of a registered national securities exchange.
Turning that vision into reality requires more than extended trading hours. It requires coordinated updates across the market ecosystem to ensure investors can access U.S. markets with the same transparency and resiliency they expect today.
Here’s What to Know ->
Understanding Global Trading on Nasdaq
Webinar Replay : Always-On Markets: What Boards Need to Know About 23/5 Trading & Tokenization
In this on-demand webinar from the Nasdaq Center for Board Excellence, Jeff Davis (SVP, General Counsel Americas), Chuck Mack (SVP, Head of Strategic Operations and Public Policy) and Scott Bacigalupo (SVP, Capital Formation) explain what the move to 23/5 trading and the rise of tokenized securities mean for public companies and their boards. They cover how the new overnight session will work, the guardrails that protect investors, and why the 4 p.m. ET closing price and issuer disclosure obligations stay the same. They also walk through the three types of tokens and the oversight questions boards should be asking management.
...
Read More
...
Show Less
Dec 02, 2026
North American Markets: 23/5 Trading Industry Readiness
As the industry approaches the planned launch of 23/5 trading on December 6, Erin Sheehan is joined by Andrew Oppenheimer, Head of Equities at Nasdaq; Katie Kolchin, Head of Equity & Options Market Structure at SIFMA; and Raven Small, Senior Manager of the UTP SIP, to discuss the industry-wide collaboration and preparation supporting the transition.
The conversation explores market readiness, operational and technical resilien
```
### `reports/mindmap-pass/2026-12-07-xtrends-run/research/sources/fidelity-extended-hours.txt`
```
SOURCE: https://www.fidelity.com/viewpoints/active-investor/extended-hours-trading
RETRIEVED_UTC: 2026-12-07T16:52:32Z
HTTP: 403
---

Access Denied
Access Denied
You don't have permission to access "http://www.fidelity.com/viewpoints/active-investor/extended-hours-trading" on this server.
Reference #18.ddda0760.1796662352.b49aa673
https://errors.edgesuite.net/18.ddda0760.1796662352.b49aa673


```


# WRITER OVERRIDES AND CLOSED FACT LIST (AUTHORITATIVE OVER ANY EARLIER TEXT IN THIS FILE)

## Overrides
- IGNORE the "Matched First-Party Client, Owned-App & Operator Experience Records" block and any client, founder, medical-practice or sneaker-marketplace record: NONE applies. Do not mention clients, founders or apps. First-party attribution is only our own modeling: "In our internal modeling, we modeled three access tiers from published schedules ...". No "we tested", no "Tested", no testing byline or schema. Educational only, not investment advice.
- Link ONLY these internal routes: `/guides/robinhood-24-hour-trading/` (anchor "Robinhood 24 hour trading"), `/guides/is-robinhood-safe/` (anchor "whether Robinhood is safe"), `/guides/wash-sale-rule-explained/` (anchor "wash-sale rule"), `/investing/stock-investment-calculator/` (anchor "stock investment calculator"). Link the first mention of every company or source with a URL from the allowed list only. Do NOT name any company/exchange that has no allowed URL (no Cboe, MEMX, 24X, TradeStation, E*Trade, Public, SoFi, Merrill): write "other U.S. exchanges and brokers" and attribute to Yahoo Finance.
- Register: operator ("you"). Sentence 1 of the intro is the direct answer. Paragraph 1 must carry, with units: about 115 exchange hours a week versus 32.5 regular hours (3.54 times), AND that the exchange sessions matter chiefly for brokers that route to them, while ATS-based 24/5 brokers already offer about 120 weekly hours.
- Time-sensitive: state facts "as of December 7, 2026". The overnight session began Sunday, December 6, 2026 at 9 p.m. ET: cite Yahoo Finance's Dec 7 article ("23-hour stock trading has begun") and the NYSE Arca FAQ and Nasdaq 23/5 hub. Do NOT cite any press-release or QuoteDaddy source.
- Hours wording (guardrail CR1-F1): NYSE Arca Overnight Session 9 p.m. to 4 a.m. ET. Nasdaq: its 23/5 hub says the new session runs 9 p.m. to 4:00 a.m. ET, while its trading-hours FAQ (written before launch) says 9 p.m. to 3:55 a.m., with open overnight orders cancelled at 3:55 a.m. and re-enterable at 4 a.m.; Yahoo Finance also says Nasdaq ends overnight trading at 3:55 a.m. Say "Nasdaq ends its overnight orders at 3:55 a.m. ET" and cite all three. Treat Nasdaq and NYSE Arca identically otherwise only where both sources say so.
- Nasdaq price-band and order-type rules come from its trading-hours FAQ, which was written before launch and describes bands "subject to SEC approval"; NYSE Arca's FAQ says the SEC approved the overnight bands in August 2026. Hedge Nasdaq-specific band wording accordingly.
- Label as stated assumptions beside the table: Tier 1 assumes regular hours plus a 4 a.m. to 8 p.m. ET extended window (the window varies by broker); the band reference price is the lesser (lower band) or greater (upper band) of the official closing price and the last round-lot sale as of 7:30 p.m. ET; the minimum band width is $3.00 for securities priced $1.00 or more ($1.00 below $1.00, per the NYSE Arca FAQ).
- Worked band examples (include both, with the reference rule): with a $100 reference, bands are $80.00 to $120.00; with a $250 reference, $200.00 to $300.00 (official close and 7:30 p.m. last sale equal). Plus: with a $100 official close and a $96 last sale at 7:30 p.m., the lower band is 20% below $96 = $76.80 and the upper band is 20% above $100 = $120.00.
- Schwab count (CR1-F5): give the figure from Schwab's extended-hours product page checked 2026-12-07 ("all S&P 500, Nasdaq 100 and Dow 30 stocks plus over 600 ETFs", "over 1,300 stocks and ETFs"), and note Schwab's Learn article says "more than 800". Keep "select securities" framing for all brokers.
- Fidelity (CR1-F7): "Yahoo Finance reports Fidelity plans to start with 22/5 by summer 2027 before moving to 23/5; check Fidelity's own page" (link the Fidelity URL). One sentence only that Yahoo Finance also lists other exchanges and brokers planning Dec 6 starts (no names).
- Broker table: exact columns broker | overnight window (ET) | order types | route. Cells carry values, never "check the site". Add the check date 2026-12-07 in the caption or a note. State plainly that Robinhood, Schwab and Webull use off-exchange systems (Yahoo) and that as of Dec 2 none had said customers could trade on the new exchange sessions; Interactive Brokers plans access to the new 23/5 trading (Yahoo).
- Output the `reviewerNote` object {"label":"Publisher's Take","note":"<2 sentences, >= 18 words, no em-dashes>"} and a `takeaway` object. Title Case headings. FAQ must include the questions: What is 23-hour trading?; Can you trade stocks overnight?; How can you trade overnight stocks?; Is overnight trading a good idea?; Why is overnight trading risky?

## CLOSED FACT LIST (anything not here or in the packet, you do not know)
SOURCE N1 (NYSE Arca extended-hours FAQ v5.0, Nov 2026, https://www.nyse.com/publicdocs/nyse/NYSE_Extended_Hours_Trading_FAQ.pdf): Beginning Sunday, December 6, 2026, NYSE Arca operates nearly continuously, 23 hours a day from 9:00 PM through 8:00 PM, five days a week; trading week begins 9:00 PM Sunday and ends 8:00 PM Friday; a 1-hour pause 8:00 PM to 9:00 PM Monday through Thursday. Four sessions: Overnight 9:00 PM to 4:00 AM (continuous trading, no auction; new), Early 4:00 AM to 9:30 AM (opens with the Early Open Auction), Core 9:30 AM to 4:00 PM, Late 4:00 PM to 8:00 PM. The first Overnight Session began 9:00 PM Sunday Dec 6, 2026 and trades carry a trade date of Monday Dec 7. Only US broker-dealers that are members of NYSE Arca (ETP Holders) can trade during extended hours; other firms need a relationship with a member. All NMS securities are eligible (US exchange-listed common stocks, ADRs, ETPs), except securities under a regulatory or corporate-action halt. NYSE, NYSE American, NYSE National and NYSE Texas keep their current hours. Market Orders, Pegged Orders, Market-on-Open Orders and Directed Orders, among others, are not permitted in the Overnight or Early Sessions; Market and Pegged Orders with an Overnight designation are rejected; all other order types and modifiers in Rule 7.31-E are eligible in the sessions for which they are designated. Overnight Price Bands (SEC approved an LULD Plan amendment in August 2026) apply 9:00 PM to 4:00 AM: lower band 20% below the lesser of the official closing price or the last round lot sale as of 7:30 PM; upper band 20% above the greater of the two; minimum band width $1.00 for securities with an official closing price below $1.00 and $3.00 for securities priced at $1.00 or more; leveraged ETPs multiply the minimum. NYSE Arca rejects buy (sell) orders priced or able to trade above (below) the upper (lower) band; orders priced at the band stay eligible. No automatic trading pauses in the Overnight Session; the listing exchange may declare a regulatory halt, and a security halted overnight will not resume until the session ends. Trades 9:00 PM to midnight carry the next calendar day's trade date; midnight to 4:00 AM carry the same day's; trades settle one business day after the clearing date (T+1). Members must disclose before accepting customer orders the risks: lower liquidity, higher volatility, changing prices, an exaggerated effect from news announcements and wider spreads. Overnight trades use the 'T' sale condition and are not last-sale eligible. Holidays: Christmas Day (Friday Dec 25, 2026): Late Session through 5:00 PM Thursday Dec 24, overnight resumes 9:00 PM Sunday Dec 27; New Year's Day (Friday Jan 1, 2027): Late Session through 8:00 PM Thursday Dec 31, overnight resumes 9:00 PM Sunday Jan 3; Martin Luther King Jr. Day (Monday Jan 18, 2027): Late Session through 8:00 PM Friday Jan 15, no Overnight Session Sunday Jan 17, overnight at 9:00 PM Monday Jan 18.
SOURCE N2 (Nasdaq 23/5 hub https://www.nasdaq.com/23-5-trading, re-fetched 2026-12-07 17:01 UTC): "On December 6, 2026, Nasdaq extended to 23 hours of trading, 5 days a week." New trading session 9 p.m. to 4:00 a.m. ET together with existing extended hours 4 a.m. to 9:30 a.m. ET and 4 p.m. to 8 p.m. ET; trading commences 9 p.m. ET Sunday and concludes 8 p.m. ET Friday with a 1-hour industry-wide pause 8 p.m. to 9 p.m. ET daily; 9:30 a.m. to 4:00 p.m. ET regular hours with the Opening and Closing Crosses continue to set prices. Holidays: if a holiday falls between Monday and Thursday, trading commences at 9 p.m. ET on the holiday evening (if Monday is a holiday, trading begins Monday 9 p.m. and continues until 8 p.m. Tuesday). Trades from 9 p.m. to midnight are reported with the next calendar day's trade date. Nasdaq Texas and PSX keep their schedules.
SOURCE N3 (Nasdaq global trading hours FAQ https://www.nasdaq.com/docs/nasdaq-global-trading-hours-faqs, written before launch, worded "subject to SEC approval"): new hours 9 p.m. to 3:55 a.m.; all orders entered during the new hours still outstanding at 3:55 a.m. are cancelled and can be re-entered at 4 a.m.; all limit orders accepted except peg orders and orders directed to the opening and closing crosses; After Hours, On Open and On Close time-in-force not accepted; proposed bands: 20% beyond the lesser or greater of the adjusted official closing price and the adjusted last round lot sale before 7:30 p.m., minimum $3.00 from the reference price, or $1.00 for stocks with an official closing price under $1.00.
SOURCE Y1 (Yahoo Finance, Mon Dec 7, 2026, https://finance.yahoo.com/personal-finance/investing/article/235-stock-trading-arrives-dec-6-what-changes-for-investors-130000643.html): "23-hour stock trading has begun." Nasdaq and several other US exchanges moved to 23/5 beginning Sunday Dec 6 at 9 p.m. ET; brokers decide whether to offer the overnight session and which stocks trade in it. Nasdaq ends overnight trading at 3:55 a.m. ET, five minutes before premarket. Robinhood, Schwab, Webull and Public already offer 24/5 trading for some stocks and ETFs through off-exchange trading systems; as of Dec 2 none had announced whether customers could trade on the exchanges during the new overnight sessions. Interactive Brokers plans to offer access to the new 23/5 trading on Dec 6; Fidelity plans to start with 22/5 by summer 2027 before moving to 23/5. Nasdaq, NYSE Arca and another exchange will not execute market orders overnight. SEC staff found foreign accounts made up a larger share of overnight trading than regular hours; in August 2026, trades between 8 p.m. and 4 a.m. ET were 0.9% of US exchange-listed share volume on an average trading day, and the 10 most active stocks made up 43% of that overnight volume versus about 10% in regular hours. Overnight trades do not count toward a stock's high, low or closing price for the regular session. Example: a trade at 7 p.m. Monday is a Monday trade settling Tuesday; at 10 p.m. Monday it is a Tuesday trade settling Wednesday. Risks named: wider spread, fewer shares at the quoted price (partial fills), price moves after news.
SOURCE R1 (Robinhood 24 Hour Market https://robinhood.com/us/en/support/articles/24hour-market/): select stocks and ETFs 24 hours a day, 5 days a week, available Sunday 8 PM ET through Friday 8 PM ET; Robinhood uses Alternative Trading Systems (ATS) to execute overnight orders; ATS price bands use the market price before 8 PM ET (example: $10 at 7:30 PM gives $8 low and $12 high); whole-share limit orders only for assets on the 24 Hour Market list.
SOURCE S1 (Schwab Learn story https://www.schwab.com/learn/story/ins-and-outs-245-trading): 24/5 trading from 8 p.m. ET Sunday through 8 p.m. ET Friday on thinkorswim with five minutes of downtime before and after the regular session; more than 800 of the most popular stocks and ETFs; Schwab recommends limit orders for trades outside regular market hours; a broker may cancel unfilled after-hours orders before regular hours; limited liquidity gives no assurance an order executes. SOURCE S2 (https://www.schwab.com/stocks/extended-hours-trading, checked 2026-12-07): 24/5 trading of all S&P 500, Nasdaq 100 and Dow 30 stocks plus over 600 ETFs, over 1,300 stocks and ETFs, on any thinkorswim platform.
SOURCE W1 (Webull help https://www.webull.com/help/faq/10988-All-about-24-5-trading): overnight session 8:00 PM to 4:00 AM ET, Sunday through Thursday, 24 hours a day 5 days a week for select securities; executions and quotes come from overnight alternative trading systems outside traditional exchanges; only LIMIT orders; only day orders, cancelled automatically at 4:00 AM ET if unfilled; options and bonds are not tradeable overnight; overnight trades placed 8:00 PM to 11:59:59 PM ET carry the next business day's trade date (example: a buy at 9:00 PM Tuesday and a sell Wednesday 10:00 AM counts as a day trade).
SOURCE I1 (Interactive Brokers https://www.interactivebrokers.com/en/trading/us-overnight-trading.php): US stock trading runs 24 hours a day, 5 days a week, from Sunday 6:00 PM ET to Friday 8:00 PM ET; page states that starting Dec 6, 2026 US stock exchanges trade Sunday 9:00 PM ET to Friday 8:00 PM ET with a pause 8:00 PM to 9:00 PM ET Monday to Thursday; the page names IBKR ATS.
SOURCE F1: Fidelity page https://www.fidelity.com/viewpoints/active-investor/extended-hours-trading could not be read by our fetch (403); only the Yahoo Finance report of Fidelity's 22/5 plan is used.
MODEL (our internal modeling, hours_output.json): regular session 32.5 hours a week (5 x 6.5). Tier 1, no overnight access (regular plus 4 a.m. to 8 p.m. extended only): 80 hours, 2.46 times regular. Tier 2, ATS-based 24/5 (Sunday 8 p.m. to Friday 8 p.m. ET): 120 hours, 3.69 times. Tier 3, exchange 23/5 (Sunday 9 p.m. to Friday 8 p.m. ET minus four 1-hour pauses): 115 hours, 3.54 times. Counterexample: a buyer who needs a guaranteed fill (market order) or trades a thin small-cap after an after-hours earnings release should skip overnight.
LIMITS: we did not test any broker or exchange route. Which brokers route to the new exchange sessions is not confirmed in the sources; do not claim any broker does except what Y1 says about Interactive Brokers' plans. No claim about spreads, fill rates or volume beyond Y1's SEC figures.
