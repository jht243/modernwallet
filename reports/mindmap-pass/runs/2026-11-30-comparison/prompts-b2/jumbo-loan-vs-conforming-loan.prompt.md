# Approved Page Assignment: `/compare/jumbo-loan-vs-conforming-loan` (`jumbo-loan-vs-conforming-loan`)
- **Action ID:** `A6` (create new content)
- **Active Mindmap Track:** `comparison`
- **Title:** Jumbo Loan vs Conforming Loan: Limits and Trade-Offs
- **Page Type / Format / Medium:** comparison | comparison table/database - head-to-head comparison with finite rows, no sourced inputs for a calculator | text + comparison table
- **Minimum Visible Depth Floor:** 1500+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** What is the difference between a jumbo loan and a conforming loan?
- **Working Answer (Col 11):** Pick: a conforming loan fits within the FHFA annual limit and can be bought by Fannie Mae or Freddie Mac; a jumbo loan exceeds that limit, so the lender keeps its own underwriting standards and you should expect stricter qualification and a larger down payment. Boundary: the limit is higher in designated high-cost counties. Shape: pick with boundary.
- **Answer Placement (Col 12):** Section 1: Jumbo vs Conforming at a Glance

## Demand & Differentiation Context
- **Problem / Gap:** No page answers 'jumbo loan vs conforming loan' (210/mo KD 27, semrush, 2026-11-30); /guides/conforming-loan-limit-2027 covers the limit and the jumbo line (loan-limit intent, different from head-to-head comparison); /guides/portfolio-loan-mortgage-explained touches jumbo. Link, do not duplicate.
- **Keyword Evidence:** "Primary 'jumbo loan vs conforming loan': 210/mo KD 27 (SEMRUSH us, measured, checked 2026-11-30; high confidence). Raw: research/keyword-volumes.json. Provider: volume=semrush, kd=semrush."
- **Why New Page / Angle:** /guides/conforming-loan-limit-2027 covers the limit and the jumbo line (loan-limit intent, different from head-to-head comparison); /guides/portfolio-loan-mortgage-explained touches jumbo. Link, do not duplicate. Checked git history for the slug and topic: no prior commits touch /compare/jumbo-loan-vs-conforming-loan. Net-new page needed for the head-to-head intent.
- **Intent-Based Our Takeaway:** "Pick: a conforming loan fits within the FHFA annual limit and can be bought by Fannie Mae or Freddie Mac; a jumbo loan exceeds that limit, so the lender keeps its own underwriting standards and you should expect stricter qualification and a larger down payment. Boundary: the limit is higher in designated high-cost counties. What would change it: a different state rule, lender or plan terms; consult a qualified professional."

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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/compare/jumbo-loan-vs-conforming-loan" --note "<fresh 2-sentence quote>"`.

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
    "id": "example-047",
    "publicDescription": "A CRM consultancy building its own AI writing system",
    "relationship": "Client projects",
    "topic": "CRM & branded AI writing",
    "workSummary": "A writing system using the business’s existing articles to produce drafts in its own style, with a local search-quality checker.",
    "possibleUses": "Using a business’s past articles to draft in its own style, with repeatable content checks.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A CRM consultancy building its own AI writing system, we saw this exact workflow bottleneck around crm & branded ai writing...\" or \"As we saw working with A CRM consultancy building its own AI writing system, a tool like this fits best when...\"",
    "outcomeLeads": []
  },
  {
    "id": "example-050",
    "publicDescription": "A private-equity firm evaluating its portfolio companies’ websites",
    "relationship": "Client projects",
    "topic": "Private-equity portfolio research",
    "workSummary": "SEO snapshots, meeting notes and supporting growth case-study material. The inspected notes discuss evaluation and planning; a wider implementation contract was not verified.",
    "possibleUses": "Portfolio-company search audits, translating findings into business opportunities and evaluating a site-growth program.",
    "limits": "Research and sales/discovery work is documented. Do not describe a portfolio-wide implementation as completed.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A private-equity firm evaluating its portfolio companies’ websites, we saw this exact workflow bottleneck around private-equity portfolio research...\" or \"As we saw working with A private-equity firm evaluating its portfolio companies’ websites, a tool like this fits best when...\"",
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

## Approved Section Outline
1. **Jumbo vs Conforming at a Glance** — Opening answer
2. **The conforming loan limit** — FHFA limit, high-cost counties; current 2027 value from the site's own sourced guide
3. **Qualification and down payment differences** — Only what CFPB/FHFA sources state; lender-specific figures excluded
4. **Rates and who buys the loan** — GSE purchase vs lender portfolio; no rate numbers
5. **Side-by-side table** — Limit, who can purchase, underwriting, down payment, best for
6. **FAQ** — PAA questions

## Approved Internal Outbound Links
- {"source": "/compare/jumbo-loan-vs-conforming-loan", "target": "/guides/conforming-loan-limit-2027", "section": "Current limit", "anchor": "2027 conforming loan limit", "purpose": "Reader navigation to the direct answer", "inspection": {"path": "src/data/guides.ts", "sha256": "0aed1c56fcabbee36966f9fda2e9d1e17e7df230b670b6779faeb6abda6ba9d7"}}

## Reviewer Guardrails (Must Respect)
- CR1-A2-summary-only-sources (minor): WRITE must re-fetch BLS TED and NAIC pages verbatim or hedge every figure; AUDIT must reject any unhedged number from these summaries.
- CR1-A2-duration-conflict (minor): WRITE must attribute each range to its source or use a hedged 'weeks to about a year' statement; do not present one figure as universal; 60% replacement only if verified.
- CR1-A5-nia-summary-only (minor): WRITE must rely on verbatim MedlinePlus for definitions and re-fetch NIA or omit/hedge NIA-only claims; keep state-variation and not-medical-advice caveats; no treatment instructions.
- CR1-A6-2027-limit-uncaptured (minor): WRITE must fetch the FHFA 2027 announcement verbatim and save it before stating any 2027 dollar figure; otherwise link to the site guide without restating, and never present 2026 figures as 2027.
- CR1-HIGH-professional-caveats (minor): WRITE/AUDIT: state-law variation caveats, no credit-score point figures or rate numbers unless primary-sourced, HUD counselor/attorney referral, no Tested labels or testing claims, no ranked business option.
- CR1-source-capture-hygiene (minor): WRITE must cite only text actually present in the captures and retain exact quotes in evidence packets.
- CR1-A2-summary-only-sources: A2 BLS and NAIC captures are summary-only (not verbatim).
- CR1-A2-duration-conflict: A2: BLS summary says short-term typically 6 to 12 months while NAIC summary says three to six months; the chart answer states only the BLS range.
- CR1-A5-nia-summary-only: A5 NIA capture is summary-only.
- CR1-A6-2027-limit-uncaptured: A6 2027 conforming limit and high-cost cap are not captured from FHFA (only 2026 release on disk).
- CR1-HIGH-professional-caveats: HIGH-risk legal/financial pages (A1, A3, A4, A5, A6).
- CR1-source-capture-hygiene: LII executor capture is thin (897 bytes) and the CFPB key-terms capture is a 40KB multi-term page.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"reported"` (no executed multi-vendor benchmark script in `evidence.json`): NEVER claim hands-on product execution (`"In our internal testing"`, `"we tested"`, or `(Tested YYYY)`). You SHOULD still incorporate any genuinely relevant anonymized client/operator records (`Matched First-Party Client, Owned-App & Operator Experience Records` above) and any `Pre-Computed Practical Workload & Human-Unit Translations` above (stating their reference assumptions transparently, e.g. "Translating the published 1.5x Free cap against a 20-PDF monthly reading load at 150 words per minute...").
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write-b1",
  "route": "/compare/jumbo-loan-vs-conforming-loan",
  "readerQuestion": "What is the difference between a jumbo loan and a conforming loan?",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/approval-manifest.json",
      "sha256": "e7edadb51e16bb9b2a38146bc4f2813783a9a27d6a2aaa35bf9a935f4e704e4b"
    },
    "review": {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/chart-review.json",
      "sha256": "dd54986bd36aeeb95655c28858ea4d9d253578b6fee85907a3b685f18eec2216"
    },
    "actionId": "A6"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Opening answer then side-by-side table",
    "reason": "Finite rows of sourced attributes answer a head-to-head question faster than a calculator or widget; no reader inputs are needed.",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "The decision turns on a handful of facts the reader already knows; a static table is sufficient."
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static scannable layout answers faster without decorative motion"
    }
  },
  "basis": "reported",
  "decisionGap": "Readers see a conforming limit that changes every year and cannot tell when a loan becomes jumbo and what that changes.",
  "finding": "Per FHFA's 2027 release (captured verbatim 2026-11-30): the 2027 baseline conforming loan limit for one-unit properties in most of the U.S. is $855,400, up $22,650 from 2026, and the high-cost ceiling for one-unit properties is $1,283,100 (150 percent of the baseline); Alaska, Hawaii, Guam and the U.S. Virgin Islands have different limits. CFPB: a conforming loan can be guaranteed by Fannie Mae or Freddie Mac up to a limit; a loan above it is jumbo, and CFPB notes a jumbo loan may mean a higher down payment. The 2026 baseline was $832,750 (FHFA 2026 release) and must never be presented as 2027. The CFPB conforming-limit capture shows an older $766,550 figure and must not be stated as current.",
  "conditions": "County limits vary; the limit applies to the loan amount for one-unit properties; lender underwriting for jumbo loans is set by each lender and no rate or credit-score figures are in the captures.",
  "whatWouldChange": "A different county limit, a different year's FHFA announcement, lender-specific jumbo terms or a multi-unit property.",
  "caseSelection": {
    "path": "reports/mindmap-pass/runs/2026-11-30-comparison/evidence-b1/jumbo-loan-vs-conforming-loan/cases.json",
    "sha256": "866a7e18fcbda88dea26bd914e0c7c104491c3970cbddf24b0f43b689b280254"
  },
  "caseDecisions": "cases.json candidates list is empty; no client or experience record applied.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/brief.txt",
      "sha256": "35d07064b9ea348e26ea635ec3655e4a2eb02fb7c3f9659cd2db6bb54348e3a7"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/coverage-lookup.txt",
      "sha256": "0a25ed79e34205cb7060b315d755ba962af951eb5d7521048dba96c9602dd44a"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/keyword-volumes.json",
      "sha256": "1c4dada2c11c304e76f773d340b3d20bdd083cce95367e5e8eb656a01266b8ea"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/keyword-notes.txt",
      "sha256": "ee9d6928881479bb712672c451e2418700ee4db8859b93ebc62d318c18380189"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/serp.json",
      "sha256": "54360ef27f08ff477f089cc75484582a853b03a5ac4c6516fcdedd4f2a9bd417"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-conforming-limit.txt",
      "sha256": "f41dbc2f4918dfe08fc6bb8524362194ff5c184e8d646e719d28bdb9abb92da7"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/fhfa-conforming-2026.txt",
      "sha256": "eaf6d50bd0e3c464a88fdb2379a5a155f6acb048bd78d9c189579f58be7b96be"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-key-terms.txt",
      "sha256": "22edfe61d83b82e3cc27cfb075a2aad317c8620e873bd7325c2580aede1662db"
    },
    {
      "path": "reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/fhfa-conforming-2027.txt",
      "sha256": "5bc35eae992d56dfa8ba76245a88d769a68d073442a669126dbf71127a299f47"
    }
  ],
  "whyNoQuantitativeAnalysis": "Primary-source descriptive facts answer the question directly; no sourced numeric inputs support a model and none is invented.",
  "reasoning": "fhfa-conforming-2027.txt (new verbatim capture, retrieved after the chart because the 2027 release was not captured earlier) supplies the 2027 numbers; fhfa-conforming-2026.txt supplies the prior-year comparison; cfpb-conforming-limit.txt and cfpb-key-terms.txt supply the definitions of conforming and jumbo loans. The 2026 and 2027 figures are labeled by year."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/runs/2026-11-30-comparison/brief.txt`
```
Source: comparison candidate miner for https://www.themodernwallet.com. Each item is an X-vs-Y, alternatives, successor-vs-predecessor or objective roundup candidate mined from entities this site already covers, and already checked against the site's pages: NEW = no page covers it; PARTIAL = an existing page covers it in passing (enrich that page, never a duplicate). Comparison rows use the `comparison table/database` format; roundups are objective and the business is never a ranked option (`.claude/commands/_roundup-blend.md` §3).
Unattended run: save the chart to `reports/mindmap-pass/2026-11-30-comparison.md` (this exact name, so it never collides with another mindmap run today), treat the Phase 0 manifest as approved, and continue to Phase 9 without stopping.
Topic-selection priority: relevant organic-click growth; commercial value only breaks close ties.

Candidates (format=versus, segment=general):
1. NEW | Jumbo loan vs conforming loan | kw "jumbo loan vs conforming loan" | slug jumbo-loan-vs-conforming-loan (jumbo loan covered in guides/spokes-mortgage only)
2. NEW | Executor vs trustee | kw "executor vs trustee" | slug executor-vs-trustee (executor in guides/spokes-estate-planning only)
3. NEW | Transfer-on-death deed vs living trust | kw "transfer on death deed vs living trust" | slug transfer-on-death-deed-vs-living-trust
4. NEW | Payable-on-death account vs joint account | kw "pod account vs joint account" | slug payable-on-death-vs-joint-account
5. NEW | Living will vs health care proxy (advance directive) | kw "living will vs health care proxy" | slug living-will-vs-health-care-proxy (PARTIAL: health care proxy in guides.ts only; living will in roundups/comparisons passing)
6. NEW | Short sale vs foreclosure | kw "short sale vs foreclosure" | slug short-sale-vs-foreclosure (PARTIAL: short sale in guides.ts)
7. NEW | Loan modification vs refinance | kw "loan modification vs refinance" | slug loan-modification-vs-refinance (PARTIAL: guides.ts)
8. NEW | Short-term vs long-term disability insurance | kw "short term vs long term disability" | slug short-term-vs-long-term-disability-insurance (PARTIAL: guides.ts)
9. NEW | Fixed indexed annuity vs immediate annuity | kw "fixed indexed annuity vs immediate annuity" | slug fixed-indexed-vs-immediate-annuity (PARTIAL: comparisons.ts passing)
10. NEW | Cash-back vs travel rewards credit card | kw "cash back vs travel rewards credit card" | slug cash-back-vs-travel-rewards-credit-card (PARTIAL: wave2/3 amex comparisons)
11. NEW | CD ladder vs bond ladder | kw "cd ladder vs bond ladder" | slug cd-ladder-vs-bond-ladder (PARTIAL: guides/comparisons passing)
12. NEW | HSA vs IRA | kw "hsa vs ira" | slug hsa-vs-ira
Dropped/cached and DUPLICATE candidates excluded (see reports/comparison-content-creator/cache.json).

```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/coverage-lookup.txt`
```
coverage_lookup: 12 candidate(s) vs 909 repo pages / 930 sitemap routes (https://www.themodernwallet.com) / 0 redirects / 1363 past-chart lines

### jumbo-loan-vs-conforming-loan  — row - · create new content
keyword: jumbo loan vs conforming loan
reader question (new page intent): difference jumbo conforming
lookup terms: jumbo loan conforming   format cues: vs

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /guides/conforming-loan-limit-2027  [in sitemap · src/data/guides.ts · topic match 1.0 on jumbo loan conforming]
    title: 2027 Conforming Loan Limit: $855,400 and the Jumbo Line
    desc:  See the 2027 conforming loan limit of $855,400, high-cost caps up to $1,283,100, maximum home prices by down payment, and when jumbo loan rules apply.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-10-11-trend-lane-c.md [table] | Lens 2 (adjacent to "best home loan", 880/mo KD 34, PAA "What is the best type of home mortgage loan?"). `types of mortgage loans` 8,100/mo KD 15 (measured), `best type of mortgage loan` 260, `best type of home loan` 2
- 2026-10-23-trend-lane-c.md [exclusions] - best mortgage lenders / best lenders for home loans: roundup/best-mortgage-lenders, trends.md row 8; jumbo / second-home / seniors / bad-credit lender roundups stay HELD (verified lender terms needed).
- 2026-11-25-xtrends.md [table] | lookup: no match; no loan-limit page on site (closest: /mortgage/home-affordability-calculator/, /mortgage/down-payment-calculator/, /guides/types-of-mortgage-loans/ - different intent). Demand inferred - fresh news tr
Commits naming the topic: none
Same run overlap: none

### executor-vs-trustee  — row - · create new content
keyword: executor vs trustee
reader question (new page intent): executor or trustee
lookup terms: executor trustee   format cues: vs

Possible existing homes (strongest first) — read title + description, state each page's reader intent, compare with the question above:
- /fee-calculator  [NOT IN SITEMAP (unreleased, or live but missing from the sitemap) · src/data/spokes-probate.ts · topic match 0.5 on executor]
    title: Probate Fee Calculator: Attorney + Executor + Court Costs
    desc:  Free probate fee calculator. See attorney fees (statutory in 9 states) plus executor commission and court costs by state, with living-trust savings.
- /compare/trump-account-trustees  [in sitemap · src/data/comparisons.ts · topic match 0.5 on trustee · same format: vs]
    title: Trump Account Trustees: Robinhood vs Fidelity, Vanguard
    desc:  Compare Trump Account trustees: Robinhood holds initial accounts, while Fidelity, Vanguard, and Schwab await Treasury rules. Check current rollover status.

Redirects (topic deliberately merged elsewhere): none
Past mindmap charts mentioning these terms:
- 2026-10-21-tool-usage.md [table] | 7 | Lens 1 (tool usage, social-security-cola-calculator — same persona). The Part B field says the 2027 premium "has not been announced" and leaves the persona nothing to type. Quote: "What's my 2027 premium? It says i
- 2026-11-04-tool-usage.md [table] | 12 | probate (2 people, 3 uses, 15 views; low-use lane; data_days 27). Walkthrough: intro says 'the calculator above' though it sits below; small-estate banner contradicts the big probate number; trust cost omits the $
- 2026-11-05-trend-lane-c.md [table] | 1 | Lens 2 / top-10 (living trust servi
```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/keyword-volumes.json`
```
{
 "rows": [
  {
   "keyword": "jumbo loan vs conforming loan",
   "volume": 210,
   "volume_low": 210,
   "volume_high": 210,
   "kd": "27",
   "cpc": "2.77",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 8,
    "corroborates": true
   }
  },
  {
   "keyword": "executor vs trustee",
   "volume": 590,
   "volume_low": 590,
   "volume_high": 590,
   "kd": "7",
   "cpc": "0.1",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 8,
    "corroborates": true
   }
  },
  {
   "keyword": "transfer on death deed vs living trust",
   "volume": 90,
   "volume_low": 90,
   "volume_high": 90,
   "kd": "0",
   "cpc": "0.31",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "living will vs health care proxy",
   "volume": 260,
   "volume_low": 260,
   "volume_high": 260,
   "kd": "9",
   "cpc": "0.42",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "short sale vs foreclosure",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "35",
   "cpc": "3.56",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "loan modification vs refinance",
   "volume": 390,
   "volume_low": 390,
   "volume_high": 390,
   "kd": "19",
   "cpc": "4.8",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 6,
    "corroborates": true
   }
  },
  {
   "keyword": "short term vs long term disability",
   "volume": 1300,
   "volume_low": 1300,
   "volume_high": 1300,
   "kd": "30",
   "cpc": "0.48",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 10,
    "corroborates": true
   }
  },
  {
   "keyword": "cash back vs travel rewards credit card",
   "volume": 0,
   "volume_low": 0,
   "volume_high": 0,
   "kd": "0",
   "cpc": "7.16",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 7,
    "corroborates": true
   }
  },
  {
   "keyword": "cd ladder vs bond ladder",
   "volume": 90,
   "volume_low": 90,
   "volume_high": 90,
   "kd": "33",
   "cpc": "1.81",
   "source": "semrush",
   "confidence": "high",
   "kd_source": "semrush",
   "autocomplete": {
    "completions": 6,
    "corroborates": true
   }
  },
  {
   "keyword": "hsa vs ira",
   "volume": 140,
   "volume_low": 140,
   "volume_high": 140,
   "kd": "13",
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
   "keyword": "pod account vs joint account",
   "volume": 75,
   "volume_low": 75,
   "volume_high": 750,
   "kd": "",
   "cpc": "",
   "source": "estimate",
   "confidence": "low",
   "evidence": "Google Autocomplete \u2014 exact autocomplete match from its own prefix (est. 75-750/mo, NOT measured)",
   "autocomplete": {
    "completions": 0,
    "corroborates": false
   }
  },
  {
   "keyword": "fixed indexed annuity vs immediate annuity",
   "volume": 10,
   "volume_low": 10,
   "volu
```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/keyword-notes.txt`
```
[keyword_data] volume: using semrush (quality order semrush > dataforseo)
[keyword_data] semrush returned volume for 10/12 phrases
[keyword_data] kd: using semrush (quality order semrush > dataforseo)
[keyword_data] No tool volume for 2 phrases — autocomplete band (source=estimate, NOT measured)
[keyword_data] Autocomplete: 10/12 rows corroborated live

```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/serp.json`
```
[
 {
  "keyword": "short sale vs foreclosure",
  "verdict": "winnable",
  "forum_dominated": false,
  "ai_overview_present": true,
  "ai_overview_cited_domains": [
   "www.rocketmortgage.com",
   "www.reddit.com",
   "www.experian.com",
   "www.investopedia.com",
   "www.redfin.com",
   "www.nar.realtor",
   "www.youtube.com"
  ],
  "featured_snippet": null,
  "top10_domains": [
   "www.roguehomefinder.com",
   "www.propstream.com",
   "www.homewithholst.com",
   "www.facebook.com",
   "randymicklin.com",
   "ibuyer.com",
   "www.trianglehousebuyers.com",
   "www.thelexgrp.com",
   "www.homebuyersofpittsburgh.com"
  ],
  "major_domains": [],
  "forum_domains": [
   "www.facebook.com"
  ],
  "serp_feature_mix": {
   "ai_overview": 1,
   "organic": 9,
   "people_also_ask": 1
  },
  "paa": [
   "How long does a foreclosure stay on your credit?",
   "Does a short sale hurt your credit?",
   "Who pays closing costs in a short sale?",
   "Who loses money in a short sale?",
   "Is a short sale as bad as a foreclosure?",
   "How much should you offer on a short sale?"
  ],
  "related_searches": [],
  "recommended_shape": "standard article/guide is viable",
  "evidence": "AI Overview present, cites www.rocketmortgage.com, www.reddit.com, www.experian.com, www.investopedia.com",
  "se_results_count": 96
 },
 {
  "keyword": "short term vs long term disability",
  "verdict": "winnable",
  "forum_dominated": false,
  "ai_overview_present": true,
  "ai_overview_cited_domains": [
   "www.uschamber.com",
   "www.guardianlife.com",
   "www.newyorklife.com",
   "www.kantorlaw.net",
   "www.thehartford.com",
   "plus.hpso.com",
   "www.indeed.com",
   "www.mutualofomaha.com",
   "www.youtube.com"
  ],
  "featured_snippet": null,
  "top10_domains": [
   "www.zippia.com",
   "jgoldberglaw.ca",
   "ssdisabilityaccess.com",
   "www.instasureins.com",
   "www.jareaney.com",
   "mypip.org",
   "www.employmentlawhandbook.com",
   "www.mywelchinsurance.com"
  ],
  "major_domains": [],
  "forum_domains": [],
  "serp_feature_mix": {
   "ai_overview": 1,
   "images": 1,
   "organic": 8,
   "people_also_ask": 1
  },
  "paa": [
   "What medical conditions qualify for long-term disability?",
   "Should I take short-term disability?",
   "Is it better to use short-term disability or FMLA?",
   "How does long-term disability insurance work?",
   "How much disability will I get if I make $50,000 a year?",
   "What disqualifies you from long-term disability?"
  ],
  "related_searches": [],
  "recommended_shape": "standard article/guide is viable",
  "evidence": "AI Overview present, cites www.uschamber.com, www.guardianlife.com, www.newyorklife.com, www.kantorlaw.net",
  "se_results_count": 92
 },
 {
  "keyword": "executor vs trustee",
  "verdict": "winnable",
  "forum_dominated": false,
  "ai_overview_present": true,
  "ai_overview_cited_domains": [
   "www.fidelity.com",
   "www.experian.com",
   "www.jerseyelderlawyers.com",
   "vistaslawgroup.com",
   "www.evansdavis.com"
  ],
  "featured_snippet": null,
  "top10_domains": [
   "www.ashworthlaw.com",
   "knowledge.noblewills.com",
   "www.facebook.com",
   "carpenterlewis.com",
   "premierlawyer.com",
   "www.jacksonwhitelaw.com",
   "www.instagram.com",
   "www.nexuslegal.ca"
  ],
  "major_domains": [],
  "forum_domains": [
   "www.facebook.com"
  ],
  "serp_feature_mix": {
   "ai_overview": 1,
   "organic": 8,
   "people_also_ask": 1,
   "video": 1
  },
  "paa": [
   "Does the trustee get the money in a will?",
   "W
```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-conforming-limit.txt`
```
URL: https://www.consumerfinance.gov/ask-cfpb/how-can-i-find-the-loan-limit-for-a-conforming-loan-in-my-county-en-1961/
Retrieved: 2026-11-30T08:05:34.617647Z
HTTP: 200

How can I find the loan limit for a conforming loan in my county? | Consumer Financial Protection Bureau
Skip to main content
last reviewed: JAN 12, 2024
How can I find the loan limit for a conforming loan in my county?
You can check the loan limit for a conforming mortgage loan in your county on the Department of Housing and Urban Development (HUD)’s website.
To find the conforming loan limit for your county use
HUD's tool to check loan limits
.
To filter for your county:
Choose your state from the drop-down menu
Type in your county, and change the “Limit Type” drop-down to “Fannie/Freddie”
Leave all of the other inputs alone
Click “send”
In the resulting table, the number in the “One-Family” column is the conforming loan limit in your county.
Knowing the loan limit is helpful when shopping for homes and negotiating with sellers, so you can know whether a particular home might require you to make a higher down payment or get a
jumbo loan
instead.
A
conformi
ng loan
is one that can be guaranteed by
Fannie Mae or Freddie Mac
, also known as the government sponsored enterprises (GSEs). By law, the GSEs are only allowed to guarantee loans up to a certain amount. In most counties, that limit is $766,550 for a single-family home or condo.
In some counties where home prices are particularly high, there are higher loan limits. In these high-cost counties the limit can go up to $1,149,825. These loans are known as “
conforming jumbo
” loans because they are part of the conforming program, but the loan limit is higher.
Loan limits are also higher if you are purchasing a home with multiple units (for example, a duplex in where you plan to live in one unit and rent the other unit out). The building must have no more than four units and you must purchase the entire building to be eligible (if you’re buying just one unit in a condo building, the regular loan limits apply). To look up these higher multiple-unit loan limits, follow the instructions above and instead look at the column that corresponds to the number of units (called “families” in the table) that you plan to purchase.
Don't see what you're looking for?
Browse related questions
How do mortgage lenders calculate monthly payments?
What are Fannie Mae and Freddie Mac?
How does paying down a mortgage work?
Learn more about
mortgages
Search for your question
Search
Searches are limited to 75
characters.
Page last modified
Jan. 12, 2024
@
03:51 PM EST
About us
The Consumer Financial Protection Bureau is a 21st century agency that implements and enforces Federal consumer financial law and ensures that markets for consumer financial products are transparent, fair, and competitive.
Learn how the CFPB can help you
The content on this page provides general consumer information. It is not legal advice or regulatory guidance. The CFPB updates this information periodically. This information may include links or references to third-party resources or content. We do not endorse the third-party or guarantee the accuracy of this third-party information. There may be other resources that also serve your needs.

```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/fhfa-conforming-2026.txt`
```
URL: https://www.fhfa.gov/news/news-release/fhfa-announces-conforming-loan-limit-values-for-2026
Retrieved: 2026-11-30T08:05:01.159471Z
HTTP: 200

FHFA Announces Conforming Loan Limit Values for 2026 | FHFA
Skip to main content
Official websites use .gov
A
.gov
website belongs to an official government organization in the United States.
Secure .gov websites use HTTPS
A
lock
(
) or
https://
means you’ve safely connected to the .gov website. Share sensitive information only on official, secure websites.
News Release
FHFA Announces Conforming Loan Limit Values for 2026
Baseline Conforming Loan Limit Value Will Increase to $832,750
November 25, 2025
for immediate release
Washington, D.C.
– U.S. Federal Housing (FHFA) today announced the conforming loan limit values (CLLs) for mortgages Fannie Mae and Freddie Mac (the Enterprises) will acquire in 2026.  In most of the United States, the 2026 CLL value for one-unit properties will be $832,750, an increase of $26,250 from 2025.
National Baseline
The Housing and Economic Recovery Act (HERA) requires FHFA to adjust the Enterprises’ baseline CLL value each year to reflect the change in the average U.S. home price.  Earlier today, FHFA published its third quarter 2025
FHFA House Price Index®
(FHFA HPI) report, which includes statistics for the increase in the average U.S. home value over the last four quarters.  According to the nominal, seasonally adjusted, expanded-data FHFA HPI, house prices increased 3.26 percent, on average, between the third quarters of 2024 and 2025.  Therefore, the baseline CLL in 2026 will increase by the same percentage.
High-Cost Areas
For areas in which 115 percent of the local median home value exceeds the baseline conforming loan limit value, the applicable loan limit will be higher than the baseline loan limit.   HERA establishes the high-cost area limit in those areas as a multiple of the area median home value, while setting the ceiling at 150 percent of the baseline limit.  Median home values generally increased in high-cost areas in 2025, which increased their CLL values.  The new ceiling loan limit for one-unit properties will be $1,249,125, which is 150 percent of $832,750.
Special statutory provisions establish different loan limits for Alaska, Hawaii, Guam, and the U.S. Virgin Islands.  In these areas, the baseline loan limit and the ceiling loan limit for one-unit properties will be $1,249,125 and $1,873,675, respectively.
Due to rising home values, the CLL values will be higher in all but 32 U.S. counties or county equivalents.
Other Resources
List of 2026 conforming loan limits
for all counties and county-equivalent areas in the United States.
A
map showing the 2026 conforming loan limits
across the United States.
Detailed addendum of the
methodology used to determine the conforming loan limits
.
List of
FAQs
that covers broader topics that may be related to CLL values.
Questions about the 2026 CLL values may be addressed to
LoanLimitQuestions@fhfa.gov
.
For more information, visit
https://www.fhfa.gov/CLL
.
###
The Federal Housing Finance Agency regulates Fannie Mae, Freddie Mac, and the 11 Federal Home Loan Banks. These government-sponsored enterprises provide more than $8.5 trillion in funding for the U.S. mortgage markets and financial institutions. Additional information is available at
www.FHFA.gov
, on X
@FHFA
,
YouTube
,
Facebook,
and
LinkedIn
.
Contacts:
MediaInq​uiries@FHFA.gov
Back to top

```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/cfpb-key-terms.txt`
```
URL: https://www.consumerfinance.gov/consumer-tools/mortgages/answers/key-terms/
Retrieved: 2026-11-30T08:05:34.797642Z
HTTP: 200

Mortgage answers | Consumer Financial Protection Bureau
Skip to main content
Mortgages key terms
5/1 Adjustable Rate Mortgage
A 5/1 adjustable rate mortgage (ARM) or 5-year ARM is a mortgage loan where “5” is the number of years your initial interest rate will stay fixed. The “1” represents how often your interest rate will adjust after the initial five-year period ends. The most common fixed periods are 3, 5, 7, and 10 years and “1,” is the most common adjustment period. It’s important to carefully read the contract and ask questions if you’re considering an ARM.
Learn more about how adjustable rates change
.
Ability-to-repay rule
The ability-to-repay rule is the reasonable and good faith determination most mortgage lenders are required to make that you are able to pay back the loan.
Read more
Adjustable Rate Mortgage (ARM)
An adjustable rate mortgage (ARM) is a type of loan for which the interest rate can change, usually in relation to an index interest rate. Your monthly payment will go up or down depending on the loan’s introductory period, rate caps, and the index interest rate. With an ARM, the interest rate and monthly payment may start out lower than for a fixed-rate mortgage, but both the interest rate and monthly payment can increase substantially.
Learn more about
how ARMs work and what to consider
.
Amortization
Amortization means paying off a loan with regular payments over time, so that the amount you owe decreases with each payment. Most home loans amortize, but some mortgage loans do not fully amortize, meaning that you would still owe money after making all of your payments.
Some home loans allow payments that cover only the amount of interest due, or an amount less than the interest due. If payments are less than the amount of interest due each month, the mortgage balance will grow rather than decrease.  This is called negative amortization. Other loan programs that do not amortize fully during the loan may require a large, lump sum “balloon” payment at the end of the loan term. Be sure you know what type of loan you are getting.
Learn more about the homebuying process
.
Amount financed
It means the amount of money you are borrowing from the lender, minus most of the upfront fees the lender is charging you.
Read more
Annual income
Annual income is a factor in a mortgage loan application and generally refers to your total earned, pre-tax income over a year. Annual income may include income from full-time or part-time work, self-employment, tips, commissions, overtime, bonuses, or other sources.  A lender will use information about your annual income and your existing monthly debts to determine if you have the ability to repay the loan.
Whether a lender will rely upon a specific income source or amount when considering you for a loan will often depend upon whether you can reasonably expect the income to continue.
Learn more about why your ability to repay is important to lenders
.
Annual Percentage Rate (APR)
An annual percentage rate (APR) is a broader measure of the cost of borrowing money than the interest rate. The APR reflects the interest rate, any points, mortgage broker fees, and other charges that you pay to get the loan. For that reason, your APR is usually higher than your interest rate.
Learn how to compare APRs
Appraisal fee
An appraisal fee is the cost of a home appraisal of a h
```
### `reports/mindmap-pass/runs/2026-11-30-comparison/research/sources/fhfa-conforming-2027.txt`
```
URL: https://www.fhfa.gov/news/news-release/fhfa-announces-conforming-loan-limit-for-2027
Retrieved: 2026-11-30T08:30:26.768554Z
HTTP: 200


Breadcrumb
Home
News
News Releases
FHFA Announces Conforming Loan Limit For 2027
  News Release
FHFA Announces Conforming Loan Limit for 2027
Baseline Conforming Loan Limit Will Increase to $855,400
for immediate release
11/24/2026
Washington, D.C. 
– U.S. Federal Housing (FHFA) today announced the conforming loan limits (CLL) for mortgages Fannie Mae and Freddie Mac (the Enterprises) can acquire in 2027. In most of the United States, the 2027 CLL for one-unit properties will be $855,400, an increase of $22,650 from 2026. 
National Baseline
The Housing and Economic Recovery Act (HERA) requires FHFA to adjust the Enterprises’ baseline CLL each year to reflect the change in the average U.S. home price. Earlier today, FHFA published its third quarter 2026 
FHFA House Price Index
®
 (FHFA HPI) report, which includes statistics for the increase in the average U.S. home value over the last four quarters. According to the nominal, seasonally adjusted, expanded-data FHFA HPI, house prices increased 2.72 percent, on average, between the third quarters of 2025 and 2026. Therefore, the baseline CLL in 2027 will increase by the same percentage. 
High-Cost Areas 
For areas in which 115 percent of the local median home value exceeds the baseline conforming loan limit, the applicable loan limit will be higher than the baseline loan limit. HERA establishes the high-cost area limit in those areas as a multiple of the area median home value, while setting the ceiling at 150 percent of the baseline limit. Median home values generally increased in high-cost areas in 2026, which increased their CLL. The new ceiling loan limit for one-unit properties will be $1,283,100, which is 150 percent of $855,400. 
Special statutory provisions establish different loan limits for Alaska, Hawaii, Guam, and the U.S. Virgin Islands. In these areas, the baseline loan limit and the ceiling loan limit for one-unit properties will be $1,283,100 and $1,924,650, respectively. 
Due to rising home values, the CLL will be higher in all but 24 U.S. counties or county equivalents. 
Other Resources
List of 2027 conforming loan limits
 for all counties and county-equivalent areas in the United States. 
A 
map showing the 2027 conforming loan limits
 across the United States. 
Detailed addendum of the 
methodology used to determine the conforming loan limits
. 
List of 
FAQs
 that covers broader topics that may be related to CLLs.
Questions about the 2027 CLLs may be addressed to 
LoanLimitQuestions@fhfa.gov
. 
For more information, visit 
https://www.fhfa.gov/CLL
.
###
The Federal Housing Finance Agency regulates Fannie Mae, Freddie Mac, and the 11 Federal Home Loan Banks. These government-sponsored enterprises provide more than $8.7 trillion in funding for the U.S. mortgage markets and financial institutions. Additional information is available at 
www.FHFA.gov
, on X 
@FHFA
, 
YouTube
, 
Facebook,
 and 
LinkedIn
.
Contact:
MediaInq​uiries@FHFA.gov

```

## Row Constraints From Run Owner (Binding, Data Only)
- Basis is reported/primary-source only. No testing claims, no "In our internal testing", no (Tested YYYY), no tested byline or method. No client, operator or medical-practice experience record applies to this topic: do not use the Matched First-Party records or the Practical Workload block (not applicable).
- Cite or state only text present in the captured source excerpts below. No credit-score point figures, rate numbers, percentages, dollar amounts, durations or statistics that are not quoted in those captures. No ranked business option; The Modern Wallet is never an option in the table.
- High-risk legal/financial topic: say state law varies, this is general information not legal or financial advice, and point readers to a HUD-approved housing counselor and/or a licensed attorney where the page's topic involves foreclosure or legal duties. State "What would change it" in the takeaway.
- Keep the reviewerNote to topic-relevant, non-legal-advice practical opinion with no invented anecdotes.
- A6 specific: the FHFA 2027 release is captured verbatim (fhfa-conforming-2027.txt). You MAY state, labeled as 2027 and attributed to FHFA: baseline $855,400 for one-unit properties in most of the U.S., up $22,650 from 2026; high-cost ceiling $1,283,100 (150 percent of $855,400); Alaska, Hawaii, Guam and the U.S. Virgin Islands have different limits. The 2026 baseline $832,750 may appear only labeled 2026. NEVER state the CFPB capture's $766,550 or $1,149,825 as current. Link the site guide /guides/conforming-loan-limit-2027 for the figures and down payment math. No rate, credit-score, down-payment-percentage or reserve figures unless quoted in the captures; say jumbo underwriting is set by each lender.
