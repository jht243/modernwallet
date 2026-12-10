# Approved Page Assignment: `/alternatives/mercury/` (`mercury`)
- **Action ID:** `A2` (update existing body text)
- **Active Mindmap Track:** `guide`
- **Title:** Update existing body text in /alternatives/mercury/: add a dated 'Payment Delays at Choice Financial Group Accounts' section (as of Dec 10, 8:57 AM ET, per Mercury status) with what Mercury says is affected, its do-not-resubmit / use-ACH guidance, a modeled 3-scenario table for choosing a payment rail, walk-away line, a link to the live status page, a FAQ, and a registered Publisher's Take; keep existing fee/plan facts untouched; bump updated/dateModified.
- **Page Type / Format / Medium:** guide | article section + modeled scenario table | text + comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** Are Mercury wires and checks delayed right now, and what should I do for urgent payments? [verb-only - no PAA read; scout spike evidence; semrush 'mercury bank outage' 30/mo]
- **Working Answer (Col 11):** Per Mercury's status page as of 8:57 AM ET Dec 10, wires and checks are delayed only for accounts held at Choice Financial Group; ACH is unaffected, so use ACH for new urgent outgoing payments, do not resend a delayed wire or check, and ask Support to push an urgent wire. Shape: list with a decision table (which rail, when to wait).
- **Answer Placement (Col 12):** section 1: 'Mercury Payment Delays for Choice Financial Group Accounts (Updated December 10)'

## Demand & Differentiation Context
- **Problem / Gap:** lookup: /alternatives/mercury/ - reader wants alternatives/fee comparison (different goal from a live outage question); page updated Nov 18 has no reliability section (verified by reading alternatives.json). Mercury status page (Dec 10 08:57 AM) shows an active partial outage for Choice Financial Group accounts since Dec 8; TNW Dec 9 corroborates. Demand: 'mercury bank outage' 30/mo KD 0 (semrush), 'mercury wire delay' ~20 est autocomplete NOT measured; fresh-trend rule, low volume does not veto. Commits naming topic: none.
- **Keyword Evidence:** "No live SERP read; Mercury status page and TNW are the primary/secondary sources found; reader intent evidence is the scout's complaint spike (unverified, not published)."
- **Why New Page / Angle:** Update existing body text in /alternatives/mercury/: add a dated 'Payment Delays at Choice Financial Group Accounts' section (as of Dec 10, 8:57 AM ET, per Mercury status) with what Mercury says is affected, its do-not-resubmit / use-ACH guidance, a modeled 3-scenario table for choosing a payment rail, walk-away line, a link to the live status page, a FAQ, and a registered Publisher's Take; keep existing fee/plan facts untouched; bump updated/dateModified.
- **Intent-Based Our Takeaway:** ""

## Eligible Internal & Testing Evidence Pool for Page Type `alternatives-evaluation` (Unranked — Choose Best Option or Combine Multiple)
All options below are on equal footing with NO rigid priority. Choose whichever option — or combination of multiple options — makes this specific page strongest. Only omit internal proof if there is a genuine, specific reason (such as a medical/legal domain exclusion or zero applicable records/numbers), and state that reason explicitly.
- **`live_free_tier_or_workflow_probe` (Live Free-Tier, Public Sandbox, CLI/API, or Official Registry Probe):** Use when a product offers a free tier, public web workspace, CLI/API endpoint, or public technical catalog you can inspect/verify directly to report concrete workflow steps, free-tier ceilings, and observed friction (without claiming full page-wide `(Tested 2026)` unless `tested_eligibility` and full item runs pass).
- **`client_and_operator_experience` (Client / Operator / Fleet Implementation Experience):** Think wide and deep across our full anonymized client and founder catalog (over 50 small business founders across medical practices, law firms, finance, hospitality, construction, HOA, retail, and tech; plus over 7 small medical practices / 10+ years working with doctors). Surface real operational, cash-flow, bandwidth, or career/age-stage tradeoffs across business types (always anonymous, never inventing survey percentages or clinical/investment advice, and staying within stated `limits`).
- **`practical_workload_and_unit_translation` (Practical Real-World Workload & Human-Unit Translation (PDFs, Meetings, Workdays)):** Use whenever a tier publishes speeds, credits, token rates, seat/invoice caps, or regulatory windows: translate raw vendor numbers into tangible human work units (such as 10-page PDFs, 30-minute meetings, hours or 8-hour workdays saved per month, or deliverables per credit tier) with explicit conversion assumptions.
- **`internal_scenario_and_spec_modeling` (Internal Cost, Plan-Cap, Token, or Spec Scenario Modeling):** Use when vendors/products publish prices, caps, API token rates, or comparable numeric specs/timelines where multi-scenario break-even or deployment math clarifies the choice.
- **`interactive_tool_or_calculator` (Interactive Calculator / Decision Widget):** Use when reader-adjustable seats, usage volume, or parameters materially flip the recommendation.

## Phase 3b / Body-Edit Legacy 5-Signal Backfill Requirement (Mandatory on Non-Exempt Existing Pages)
- Because this row refreshes/enriches an existing non-exempt page (`body` edit in `search-gap`, `autocomplete`, `page-1-2`, or `mindmap-pass`), inspect the existing live page before splicing: if the existing page currently lacks ANY of the 5 quality signals — (1) a Paragraph-1 concrete numeric hook WITH unit (`P1_CONCRETE_NUMBER_RE`), (2) a top-half (`<= 40%` offset) `180–240w` (`>= 160w`) 3-scenario internal cost/workload/spec/advisory comparison model + structured `table`, (3) an explicit `walk away if` / `skip ... when` counterexample, (4) a contextual link to any matched site calculator, or (5) a wired 2-sentence (`>= 18` words) *Publisher's Take* in the site's reviewer-notes store on non-medical sites (`/alternatives/mercury/` currently LACKS a registered Publisher's Take — you MUST register one via `mindmap-tracks.py register-reviewer-note` in this edit!) — you **MUST additively backfill every missing 5-Signal element in this same edit** while preserving the existing `<title>`, `<h1>`, `slug`, and existing verified copy (and bumping `updatedDate` / `dateModified`).

## Generate Fresh Page-Specific Reviewer Note (Required — Jonathan Teplitsky)
- **Label:** `Publisher's Take` · **Angle:** Harvard Business School MBA, Amazon/Uber Operating Leader & Licensed Florida Real Estate Agent (#3440355)
- **Verified Career Lines (use ONLY these facts; never invent anecdotes, never cite Dapper Labs, and never restate vendor sticker prices—name a post-month-1 friction point or, on news/claim-ledger pages, which unverified claim or missing price/spec readers should wait on before acting; numbers are optional):**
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
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/alternatives/mercury/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/budget/50-30-20-budget-calculator",
    "title": "50/30/20 Budget Calculator",
    "placementInstruction": "Link and call out `/budget/50-30-20-budget-calculator` (50/30/20 Budget Calculator) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/estate-planning/prenup-cost-calculator",
    "title": "Prenup Cost Calculator: Attorney Fees by State",
    "placementInstruction": "Link and call out `/estate-planning/prenup-cost-calculator` (Prenup Cost Calculator: Attorney Fees by State) prominently near your top-half scenario table so readers can test their own numbers."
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

## Reviewer Guardrails (Must Respect)
- CR-1: Writer guardrail: BLS capture is a summary, CNBC energy/gasoline/shelter figures are secondary-only.
- CR-2: Writer guardrail: Mercury status is live and changing; international wires were 'expected later this morning' and a 12pm ET update was due.
- CR-3: Writer guardrail: H.15 prime 7.00 / EFFR 3.89 are pre-hike; do not state a post-hike prime or card APR as fact; dot-plot headcounts must not be published.

## Verified Same-Run Analysis & First-Party Evidence Packet (`evidence.json`)
Basis is `"modeled"`: include honest visible internal calculation/modeling attribution matching `execution` output with explicit visible assumptions + counterexample (never claim hands-on product testing or `(Tested YYYY)` unless `basis` is `"measured"` with executed `runs:[{testedAt}]`).
```json
{
  "gateSchemaVersion": 1,
  "author": "mindmap-write-b1",
  "route": "/alternatives/mercury/",
  "readerQuestion": "Are Mercury wires and checks delayed right now, and what should I do for urgent payments? [verb-only - no PAA read; scout spike evidence; semrush 'mercury bank outage' 30/mo]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/approval-manifest.json",
      "sha256": "cc902a7b6f61469123f15b17a1413f640e5d611ea6eda9c120cbb12f8c38e7e2"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/chart-review.json",
      "sha256": "d11a4208a88d723f90b9a004befd52a58a69b08867c3724b336ee38f4faa8acd"
    },
    "actionId": "A2"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "New section directly after the intro, before the fee comparison table",
    "reason": "Reader in an incident needs status and the safest rail first; a finite three-case table (wire, ACH, check) answers it without inputs, and an interactive tool has no defensible math because restoration time is unknown",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "No sourced formula exists for outage duration; a static table of rails and Mercury's stated guidance answers the decision"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static table answers faster; no sequence or changing values to animate"
    }
  },
  "basis": "modeled",
  "decisionGap": "The Mercury alternatives page has no reliability information. A reader who hears about delayed Mercury wires cannot tell from the page which payment rails Mercury says are affected, what Mercury asks customers to do, or when to consider another bank.",
  "finding": "Per Mercury's status page as of 8:57 AM ET Dec 10, 2026, wires and checks are delayed for customers with accounts at Choice Financial Group; ACH is unaffected; incident opened Dec 8, 10:33 AM ET (about 46 hours earlier). Mercury says: do not send a duplicate of a delayed wire or check, even by ACH; use ACH for new urgent outgoing payments; urgent wires can be processed manually via Support; no confirmed restoration time for outgoing domestic wires; checks requested since Tuesday not yet mailed; Dec 8-9 wire drawdowns cancelled. TNW (Dec 9) reports Mercury had not named a cause. In our internal exposure modeling on an illustrative $10,000 invoice, resending a delayed payment by another rail risks a $10,000 duplicate, while a new urgent ACH carries $0 duplicate exposure.",
  "conditions": "Status is live; every status fact is stamped as of 8:57 AM ET Dec 10 and the reader is sent to status.mercury.com. Applies to accounts at Choice Financial Group only, per Mercury; the status page does not list Column N.A. accounts as affected. Payee must accept ACH.",
  "whatWouldChange": "A later Mercury status update (restoration, new restrictions), a payee that accepts only wires, or Mercury naming a cause.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-10-xtrends-run/evidence/mercury/cases.json",
    "sha256": "9a3ad0b8e82cbe93a294ae39346ac7c8fe337166392de6fb58d7728f9932f145"
  },
  "caseDecisions": "Retrieved cases.json records are Layer3Labs client/fleet records matched on generic words. None concerns business-bank outages; no client claim made. None selected.",
  "sourceArtifacts": [
    {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/brief.txt",
      "sha256": "6d1a47b5c150e50ea16bfb6569be4653349be2261e520a64fc2218d8916e6784"
    },
    {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/research/coverage-lookup.txt",
      "sha256": "5c09169d520758123e42b47da9929d97eb47fe6bf1514316c1c04b3d5c0f604f"
    },
    {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/research/keyword-volumes.json",
      "sha256": "8ebbbac9527d031b09e77b83ca288712a8af2a3c101f50f1f25700ad9ad2007e"
    },
    {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/fomc-statement.txt",
      "sha256": "06bbcfaf521058f8a8a2e9fa34766661c10d9069f67d90104b5fa21de0c69709"
    },
    {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/fomc.txt",
      "sha256": "128bcab244f07c2a9a2052d8405e7cbbdd3eac778da421295f52dbf4e99665fa"
    },
    {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/bls-cnbc-cpi.txt",
      "sha256": "0c4ff8001032fa9fc3cc5cf559808bf3f67291d877f35028b46d3f659403a159"
    },
    {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/h15.txt",
      "sha256": "7c361665a6d1f314dee7519538a82c2813e7cbd3aab6996a4327b2a40207b89d"
    },
    {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/mercury-status.txt",
      "sha256": "c06734897f67c2fa0d39e550c2fcb8bf860af55c8b3863df3f9f3b88abfecac3"
    },
    {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/tnw.txt",
      "sha256": "2d19923704c2308bb785048198d7cad81a3a21fc42b99969c9052dead09d0cbd"
    },
    {
      "path": "src/data/guides.ts",
      "sha256": "c32e0d505f2b46e938753f60a1d886e01d45efeb428533b16fcdc21051486c3c"
    },
    {
      "path": "src/data/alternatives.json",
      "sha256": "21459ef8c0349ee9d1e2e8d2f8cbf9b1e71a36b67ae75c419dde8ff7944134e0"
    },
    {
      "path": "src/data/reviewer-notes.ts",
      "sha256": "eb87ef30b31e4842e0d6eae448e2f93cf282fbba35eeab6d1bffa9fe1a220f6c"
    }
  ],
  "method": "Source-to-conclusion reading of Mercury's status page and TNW, plus deterministic arithmetic: elapsed hours between incident open (Dec 8, 10:33 AM ET) and the 8:57 AM ET Dec 10 update, and duplicate-payment exposure for an illustrative $10,000 invoice across three scenarios (new urgent payment, wire already submitted, check requested since Tuesday). No restoration-time forecast is made.",
  "units": "hours; USD (illustrative $10,000 invoice)",
  "limitations": "Illustrative invoice; Mercury gave no restoration time so none is modeled; status may have changed since 8:57 AM ET; cause is unnamed and not asserted; international wire resumption was only 'expected' and is not stated as done.",
  "counterexample": "Walk away from the ACH recommendation when the payee accepts only a wire. Then ask Mercury Support to process the wire manually, which Mercury says it can do for urgent wires.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-10-xtrends-run/evidence/mercury/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/evidence/mercury/model.py",
      "sha256": "623ae0d88944ed17ef6dff8e005119accd6b7f3315567a3d62c55602c6346a20"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-10-xtrends-run/brief.txt",
        "sha256": "6d1a47b5c150e50ea16bfb6569be4653349be2261e520a64fc2218d8916e6784"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-10-xtrends-run/evidence/mercury/output.json",
      "sha256": "f3743705d2e4169248e9a787b1ec6b6563fc596295f948c8712fb6d0b7c1a206"
    }
  },
  "sources": [
    {
      "url": "https://status.mercury.com/incidents/01M9BAQSHD563861WD2BAP8EFZ",
      "checked": "2026-12-10",
      "use": "affected rails, guidance, 8:57 AM ET update (saved mercury-status.txt)"
    },
    {
      "url": "https://thenextweb.com/news/mercury-outage-delays-payments-for-choice-accounts",
      "checked": "2026-12-10",
      "use": "Dec 9 report; cause unnamed; migration link unconfirmed (saved tnw.txt)"
    }
  ],
  "unknowns": "Cause; restoration time for wires and checks; whether international wires resumed after 8:57 AM ET.",
  "caseUses": [],
  "provenance": {
    "basis": "modeled",
    "supportingRecordIds": [
      "reports/mindmap-pass/2026-12-10-xtrends-run/evidence/mercury/output.json"
    ],
    "scopeAndLimits": "Internal exposure modeling on an illustrative invoice; incident facts are reported from Mercury's status page and TNW; no test of Mercury.",
    "publicMethod": "Section labels the table modeled, states the $10,000 assumption and as-of stamp, and links the status page.",
    "placement": "first incident section after the choose section, first paragraph and table"
  },
  "takeaway": "For a new urgent payment, use ACH per Mercury's own guidance; for a payment already submitted, do not resend and ask Support to escalate. Applies to accounts at Choice Financial Group. Walk away from ACH if the payee needs a wire. Conditions: status as of 8:57 AM ET Dec 10 may have changed; Mercury remains the fit for fee-free wires once service normalizes, an alternative matters if you cannot wait.",
  "selectedMedium": "text + comparison table in a new section",
  "testingDecision": "TESTED format off: financial services excluded by _experience.md section G; reported and modeled evidence only."
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "units": "hours; USD (illustrative $10,000 invoice)",
  "elapsed_hours_since_incident_opened": 46.4,
  "asof": "2026-12-10 08:57 AM ET",
  "illustrative_invoice_usd": 10000,
  "scenarios": {
    "A_new_urgent_payment": {
      "rail": "ACH",
      "status_per_mercury": "unaffected",
      "duplicate_exposure_usd": 0,
      "action": "send new urgent outgoing payment by ACH"
    },
    "B_wire_already_submitted": {
      "rail": "wire (delayed)",
      "status_per_mercury": "domestic wires processed manually first in, first out; no confirmed restoration time",
      "duplicate_exposure_usd": 10000,
      "action": "do not resend, even by ACH; ask Support to escalate if urgent"
    },
    "C_check_requested_since_tuesday": {
      "rail": "check via Mercury.com",
      "status_per_mercury": "impacted; requested since Tuesday not yet mailed",
      "duplicate_exposure_usd": 10000,
      "action": "do not issue a second payment on the same invoice; watch the status page"
    }
  },
  "counterexample": "If the payee accepts only a wire, ACH does not fit; Mercury says it can process urgent wires manually through Support."
}
```

## Captured Primary-Source Evidence Excerpts (Disk Cache)
### `reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/fomc-statement.txt`
```
URL: https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm
RETRIEVED_UTC: 2026-12-10T16:50Z

﻿
Federal Reserve Board - Federal Reserve issues FOMC statement
Skip to main content
An official website of the United States Government
Here's how you know
Official websites use .gov
A 
.gov
 website belongs to an official government organization in the United States.
Secure .gov websites use HTTPS
A 
lock
 (
Lock
Locked padlock icon
) or 
https://
 means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.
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
Board of Governors of the Federal Reserve System
The Federal Reserve, the central bank of the United States, provides
          the nation with a safe, flexible, and stable monetary and financial
          system.
Main Menu Toggle Button
Sections
Search Toggle Button
Search
Search Submit Button
Submit
About
the Fed
Structure of the Federal Reserve System
The Fed Explained
Board Members
Advisory Councils
Federal Reserve Banks
Federal Reserve Bank and Branch Directors
Federal Reserve Act
Currency
Board Meetings
Board Votes
Careers
Do Business with the Board
Holidays Observed - K.8
Ethics & Values
Contact
Requesting Information (FOIA)
FAQs
Economic Education
Fed Financial Statements
Financial Innovation
News
& Events
Press Releases
Speeches & Testimony
Calendar
Videos
Photo Gallery
Conferences
Monetary
Policy
Federal Open Market Committee
About the FOMC
Meeting calendars and information
Transcripts and other historical materials
FAQs
Monetary Policy Principles and Practice
Notes
Policy Implementation
Policy Normalization
Policy Tools
Reports
Monetary Policy Report
Beige Book
Federal Reserve Balance Sheet Developments
Review of Monetary Policy Strategy, Tools, and Communications
Overview
Supervision
& Regulation
Supervision
                            Community Banks
                            Regional Banks and Foreign Banks with U.S. Assets 
                            Large Banks and Large Foreign Banks
                            Global Systemically Important Banks
Financial Market
                            Utilities
Consumer
                            Compliance
                            Resources for Supervised Institutions
Reports
Federal Reserve
                            Supervision and Regulation Report
Reporting Forms
Recent Reporting Form Updates
Information Collections
                            Under Review
Financial
                            Statements
Securities Exchange Act of 1934
Applications/Structure Change
FFIEC
Municipal and
                            Government Securities
Activities Monitoring
Micro Data Reference Manual
Legal Developments
Enforcement Actions and
                            Legal Developments
Mergers, Acquisitions, and Other Applications
Process
Filing
                            Information
Board and Reserve
                            Bank Actions
Supervision and Regulation Letters
By Year
By Topic
Regulatory and Policy Resources
Federal Reserve Act
Bank Holding Company Act
Regulations
Supervision Manuals
Federal Reserve Regulatory Service
Disaster Preparedness and Recovery Resources
Banking and Data Structure
Beneficial Ownership
                            Reports
U.S. Domestically Chartered Commercial Banks
Minority Depository
                            Institutions
U.S. Offices of Foreign Entities
Financial Holding
                            Companies
Interstate
                            Branching
Securities
                            Underwriting and Dealing Subsidiaries
State Member Banks Supervised by the Federal Reserve
Financial
Stability
Financial Stability Assessments 
About Financial Stability
Types of Financial System Vulnerabilities & Risks
Monitoring Risk Across the Financial System
Proactive Monitoring of Markets & Institutions
Financial Stability & Stress Testing
Financial Stability Coordination & Actions
Responding to Financial System Emergencies
Cooperation on Financial Stability
Reports
Financia
```
### `reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/fomc.txt`
```
URL: https://www.federalreserve.gov/monetarypolicy/fomcprojtabl20261209.htm
RETRIEVED_UTC: 2026-12-10T16:50Z

﻿
The Fed - December 9, 2026: FOMC Projections materials, accessible version
Skip to main content
An official website of the United States Government
Here's how you know
Official websites use .gov
A 
.gov
 website belongs to an official government organization in the United States.
Secure .gov websites use HTTPS
A 
lock
 (
Lock
Locked padlock icon
) or 
https://
 means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.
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
Board of Governors of the Federal Reserve System
The Federal Reserve, the central bank of the United States, provides
          the nation with a safe, flexible, and stable monetary and financial
          system.
Main Menu Toggle Button
Sections
Search Toggle Button
Search
Search Submit Button
Submit
About
the Fed
Structure of the Federal Reserve System
The Fed Explained
Board Members
Advisory Councils
Federal Reserve Banks
Federal Reserve Bank and Branch Directors
Federal Reserve Act
Currency
Board Meetings
Board Votes
Careers
Do Business with the Board
Holidays Observed - K.8
Ethics & Values
Contact
Requesting Information (FOIA)
FAQs
Economic Education
Fed Financial Statements
Financial Innovation
News
& Events
Press Releases
Speeches & Testimony
Calendar
Videos
Photo Gallery
Conferences
Monetary
Policy
Federal Open Market Committee
About the FOMC
Meeting calendars and information
Transcripts and other historical materials
FAQs
Monetary Policy Principles and Practice
Notes
Policy Implementation
Policy Normalization
Policy Tools
Reports
Monetary Policy Report
Beige Book
Federal Reserve Balance Sheet Developments
Review of Monetary Policy Strategy, Tools, and Communications
Overview
Supervision
& Regulation
Supervision
                            Community Banks
                            Regional Banks and Foreign Banks with U.S. Assets 
                            Large Banks and Large Foreign Banks
                            Global Systemically Important Banks
Financial Market
                            Utilities
Consumer
                            Compliance
                            Resources for Supervised Institutions
Reports
Federal Reserve
                            Supervision and Regulation Report
Reporting Forms
Recent Reporting Form Updates
Information Collections
                            Under Review
Financial
                            Statements
Securities Exchange Act of 1934
Applications/Structure Change
FFIEC
Municipal and
                            Government Securities
Activities Monitoring
Micro Data Reference Manual
Legal Developments
Enforcement Actions and
                            Legal Developments
Mergers, Acquisitions, and Other Applications
Process
Filing
                            Information
Board and Reserve
                            Bank Actions
Supervision and Regulation Letters
By Year
By Topic
Regulatory and Policy Resources
Federal Reserve Act
Bank Holding Company Act
Regulations
Supervision Manuals
Federal Reserve Regulatory Service
Disaster Preparedness and Recovery Resources
Banking and Data Structure
Beneficial Ownership
                            Reports
U.S. Domestically Chartered Commercial Banks
Minority Depository
                            Institutions
U.S. Offices of Foreign Entities
Financial Holding
                            Companies
Interstate
                            Branching
Securities
                            Underwriting and Dealing Subsidiaries
State Member Banks Supervised by the Federal Reserve
Financial
Stability
Financial Stability Assessments 
About Financial Stability
Types of Financial System Vulnerabilities & Risks
Monitoring Risk Across the Financial System
Proactive Monitoring of Markets & Institutions
Financial Stability & Stress Testing
Financial Stability Coordination & Actions
Responding to Financial System Emergencies
Cooperation on Financial Stability
Reports
Fi
```
### `reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/bls-cnbc-cpi.txt`
```
URL: https://www.bls.gov/news.release/cpi.nr0.htm (raw page 403 to curl; read via WebFetch summary) and https://www.cnbc.com/2026/12/10/cpi-inflation-report-november-2026.html (403 to curl; WebFetch summary)
RETRIEVED_UTC: 2026-12-10T16:55Z
NOTE: WebFetch summaries, not full verbatim pages (curl blocked 403/anti-bot).
BLS: "CPI-U decreased 0.1 percent on a seasonally adjusted basis in November." "the all items index rose 3.7 percent for the 12 months ending November." "the index for all items less food and energy rose 0.2 percent in November." "the all items less food and energy index rose 2.9 percent over the year."
CNBC: CPI -0.1% m/m; 3.7% y/y; core +0.2% m/m, 2.9% y/y; energy -4.6%, gasoline -8.6%; shelter +0.4% m/m, 3.7% y/y; food +0.5%.
Axios (https://www.axios.com/2026/12/09/fed-rates-warsh-trump) returned 403; NOT used as a fact source.

```
### `reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/h15.txt`
```
URL: https://www.federalreserve.gov/releases/h15/
RETRIEVED_UTC: 2026-12-10T17:00Z


Federal Reserve Board - H.15 - Selected Interest Rates (Daily) - December 09, 2026
Skip to main content
An official website of the United States Government
Here's how you know
Official websites use .gov
A 
.gov
 website belongs to an official government organization in the United States.
Secure .gov websites use HTTPS
A 
lock
 (
Lock
Locked padlock icon
) or 
https://
 means you've safely connected to the .gov website. Share sensitive information only on official, secure websites.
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
About
the Fed
Structure of the Federal Reserve System
The Fed Explained
Board Members
Advisory Councils
Federal Reserve Banks
Federal Reserve Bank and Branch Directors
Federal Reserve Act
Currency
Board Meetings
Board Votes
Careers
Do Business with the Board
Holidays Observed - K.8
Ethics & Values
Contact
Requesting Information (FOIA)
FAQs
Economic Education
Fed Financial Statements
Financial Innovation
News
& Events
Press Releases
Speeches
Testimony
Calendar
Videos
Photo Gallery
Conferences
Monetary
Policy
Federal Open Market Committee
About the FOMC
Meeting calendars and information
Transcripts and other historical materials
FAQs
Monetary Policy Principles and Practice
Notes
Policy Implementation
Policy Normalization
Policy Tools
Reports
Monetary Policy Report
Beige Book
Federal Reserve Balance Sheet Developments
Review of Monetary Policy Strategy, Tools, and Communications
Overview
Supervision
& Regulation
Institution Supervision
Novel Activities Supervision Program
Community & Regional Financial Institutions
Large Financial Institutions
Foreign Banking Organizations
Financial Market Utilities
Consumer Compliance
State Member Banks Supervised by the Federal Reserve
Reports
Federal Reserve Supervision and Regulation Report
Reporting Forms
All Reporting Forms
Recent Updates
Information collections under review
Financial Statements
Applications/structure change
Federal Financial Institutions Examination Council (FFIEC)
Municipal & Government Securities
Supervision & Regulation Letters
By Year
By Topic
Banking Applications & Legal Developments
Application Process
Board & Reserve Bank Action
Enforcement Actions & Legal Developments
Regulatory Resources
Regulations
Manuals
Basel Regulatory Framework
Volcker Rule
Education, Training, and Assistance
Banking & Data Structure
Beneficial Ownership reports
Large Commercial Banks
U.S. Offices of Foreign Entities
Financial Holding Companies
Interstate Branching
Securities Underwriting & Dealing Subsidiaries
Minority Depository Institutions
Financial
Stability
Financial Stability Assessments 
About Financial Stability
Types of Financial System Vulnerabilities & Risks
Monitoring Risk Across the Financial System
Proactive Monitoring of Markets & Institutions
Financial Stability & Stress Testing
Financial Stability Coordination & Actions
Responding to Financial System Emergencies
Cooperation on Financial Stability
Reports
Financial Stability Report
Payment
Systems
Regulations & Statutes
Regulation CC (Availability of Funds and Collection of Checks)
Regulation II (Debit Card Interchange Fees and Routing)
Regulation HH (Financial Market Utilities)
Other Regulations and Statutes
Payment Policies
Federal Reserve's Key Policies for the Provision of Financial Services
Guidelines for Evaluating Joint Account Requests
Overnight Overdrafts
Payment System Risk
Sponsorship for Priority Telecommunication Services
Reserve Bank Payment Services & Data
Automated Clearinghouse Services
Check Services
Currency and Coin Services
Daylight Overdrafts and Fees
FedNow
®
 Service
Fedwire Funds Services
Fedwire Securities Services
Fiscal Agency Services
Master Account and Ser
```
### `reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/mercury-status.txt`
```
URL: https://status.mercury.com/incidents/01M9BAQSHD563861WD2BAP8EFZ
RETRIEVED_UTC: 2026-12-10T16:50Z


Contact us
Subscribe to updates
Contact us
Subscribe to updates
Powered by
Payment processing disrupted for customers with accounts at Choice Financial Group
Identified
·
Partial outage
We're continuing to work with our partners to restore wire and check payment processing for customers with accounts at Choice Financial Group. We know how disruptive this has been, and we're sorry.
If a wire or check you already submitted is delayed, please don’t send a duplicate, even by ACH.
 The original payment may still go through. If you received a separate notice confirming that your wire drawdown was canceled, follow the instructions in that notice.
Progress update:
🟢 ACH payments remain unaffected:
 For new, urgent outgoing payments, please send via ACH instead of wire.
🟢 Internal transfers between Personal and Business account:
 These transfers were delayed and have resumed processing as of December 9. 
🟡 Incoming wires (domestic and international):
 We have processed almost all incoming wires from December 8 and 9, with a small backlog from December 8. We are processing some wires from December 9 as well as all new incoming wires now.
🟡 Outgoing domestic wires:
 Our partners are continuing to work on restoration, so we will continue processing outgoing domestic wires manually, first in, first out, with escalated wires prioritized. We don't yet have a confirmed time for restoration. 
We are able to process urgent wires manually; please reach out to Support 
here
 if you need assistance.
🟡  Outgoing international wires:
 We’ve identified the solution and expect international wires to resume later this morning. We will post here once all delayed transfers have been completed.
🔴 Checks sent through 
Mercury.com
, deposits, and check cancellation requests:
 These remain impacted. Check payments requested since Tuesday have not yet been mailed. Check deposits and cancellation requests remain pending. Checks with a pending cancellation request will not be cleared. We’re working on a solution and will post when we have a resolution.
🔴
 Wire drawdowns:
 We have cancelled wire drawdowns scheduled for December 8 and 9 and notified all impacted customers. Please do not attempt wire drawdowns today, December 10. To get the funds moving, please 
send a domestic wire or ACH directly. 
We’ll post our next update by 12pm ET Dec. 10th, or sooner if anything changes.
Thu, Dec 10, 2026, 08:57 AM
(
2
 hours ago)
·
View all updates
Affected components
Dec 8, 2026, 10:33 AM
Now
Money Movement  
Check Deposits
Mercury Treasury
Mercury Personal
Updates
Identified
We're continuing to work with our partners to restore wire and check payment processing for customers with accounts at Choice Financial Group. We know how disruptive this has been, and we're sorry.
If a wire or check you already submitted is delayed, please don’t send a duplicate, even by ACH.
 The original payment may still go through. If you received a separate notice confirming that your wire drawdown was canceled, follow the instructions in that notice.
Progress update:
🟢 ACH payments remain unaffected:
 For new, urgent outgoing payments, please send via ACH instead of wire.
🟢 Internal transfers between Personal and Business account:
 These transfers were delayed and have resumed processing as of December 9. 
🟡 Incoming wires (domestic and international):
 We have processed almost all incoming wires from December 8 and 9, with a small backlog from December 8. We are processing some wires from December 9 as well as all new incoming wires now.
🟡 Outgoing domestic wires:
 Our partners are continuing to work on restoration, so we will continue processing outgoing domestic wires manually, first in, first out, with escalated wires prioritized. We don't yet have a confirmed time for restoration. 
We are able to process urgent wires manually; please reach out to Support 
here
 if you need assistance.
🟡  Outgoing international wires:
 We’ve identified the solution and expect international wires to resume later this morning. We will post here once all delayed transfers have been completed.
🔴 Checks sent through 
Mercury.com
, deposits, and check cancellation requests:
 These remain impacted. Check payments requested since Tuesday have not yet been mailed. Check deposits and cancellation requests remain pending. Checks with a pending cancellation request will not be cleared. We’re working on a 
```
### `reports/mindmap-pass/2026-12-10-xtrends-run/research/sources/tnw.txt`
```
URL: https://thenextweb.com/news/mercury-outage-delays-payments-for-choice-accounts
RETRIEVED_UTC: 2026-12-10T16:50Z


Mercury outage delays payments for Choice accounts
Skip to content
Toggle Navigation
News
Events
TNW Conference
All Events
Newsletters
Advertise with us
Jobs
Contact
 -->
News
News
News
News
Latest
Deep tech
Sustainability
Ecosystems
Data and security
Fintech and ecommerce
Future of work
More
Startups and technology
Investors and funding
Government and policy
Corporates and innovation
Fintech and ecommerce
Mercury outage delays payments for Choice accounts
Wires, checks, and transfers are delayed for customers whose accounts sit at partner bank Choice Financial Group.
December 9, 2026 - 10:29 am GMT
Add as a preferred source
Read more TNW news
Credit: Mercury
Startup banking platform Mercury has been unable to process payments normally for part of its customer base since Tuesday. Its 
status page
 lists an active incident disrupting incoming and outgoing payments for accounts kept at Choice Financial Group, one of its two partner banks.
By midday in Europe on Wednesday, the page counted the problem as roughly 18 hours old.
The delays reach across Treasury transfers, internal transfers between Choice accounts, and wires both domestic and international, as well as checks sent through Mercury and requests to cancel them. Mercury says it has identified the cause, which it has not named, and is telling customers not to retry transactions while it deploys a fix.
Mercury is a fintech rather than a bank, and like Britain’s 
Tide
 and the rest of its generation of business-banking platforms, it supplies the software while regulated institutions hold the money, in Mercury’s case the partner banks Column N.A. and Choice Financial Group.
Eligible deposits are FDIC-insured up to $5M through the banks’ sweep networks, the company says, and customers can see which bank holds their account on their statements.
The affected accounts sit at the bank Mercury has been winding down. The company has spent recent months moving customers from Choice to Column, with the transition window running into December, but Mercury has not said whether the disruption is connected to that migration.
For companies that run payroll and supplier payments through the platform, a day of stalled wires is more than an inconvenience. Mercury counts more than 300,000 customers, raised $200M at a $5.2bn valuation in May, and received conditional approval for a US bank charter of its own in April.
Its status history shows check deposits went down on 4 December, the same day its scheduled payment rules hit delays, and automated transfer rules stumbled on 1 December; all three were resolved.
Beyond the status page, Mercury had published nothing about the current incident at the time of writing.
Story by
Alina Maria Stan
                                    Alina Maria Stan builds connections that people actually feel. As co-founder and COO of Tekpon, she turns product intuition into real moment                                                                        
(show all)
Alina Maria Stan builds connections that people actually feel. As co-founder and COO of Tekpon, she turns product intuition into real moments of discovery, shaping how teams find and adopt SaaS every day. Since 2020, she has led Tekpon’s brand voice, media strategy, and growth plays with a clear focus on human outcomes behind every metric.
Before Tekpon, Alina followed curiosity across industries and countries. She was CEO of King Casino Bonus and led affiliate and brand strategy at Extremoo Media and Fable Media in Denmark, where she learned how to build partnerships that last. Early on, she sharpened her CRM and pricing instincts at K.H. ApS, always asking why customers choose what they choose.
Her approach is rooted in more than a decade of international experience and two master’s degrees, one in Sustainable Consumption from the Technical University of Munich and one in Consumer Affairs Management from Aarhus University.
Get the TNW newsletter
Get the most important tech news in your inbox each week.
Email address
Subscribe
Website
Thanks! Check your inbox to confirm your subscription.
By subscribing you agree to our 
Privacy Statement
.
Published 
December 9, 2026 - 10:29 am UTC
Back to top
Get more TNW on Google
Add as a preferred source
Read more TNW news
Follow on Google
@thenextweb
Story by
Alina Maria Stan
Popular articles
1
Mercury outage delays payments for Choice a
```
