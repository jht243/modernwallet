# Approved Page Assignment: `/guides/tax-filing-deadline-2027/` (`tax-filing-deadline-2027`)
- **Action ID:** `A5` (create new content)
- **Active Mindmap Track:** `guide`
- **Title:** Tax Filing Deadline 2027: Dates for 2026 Returns
- **Page Type / Format / Medium:** guide | article | text + comparison table
- **Minimum Visible Depth Floor:** 1800+ words (substantive, zero filler; never leave raw Markdown `| col |` pipe-table rows inside JSON string `paragraphs[]` arrays — use structured `table` fields where supported)

## Mandatory Reader Question & Opening Answer Contract (Cols 10–12)
- **Reader Question (Col 10):** When is the tax filing deadline for my 2026 return, and what if I need more time? [PAA unread - no DataForSEO key; ac 48 question completions, when/how/is pattern: how to extend tax filing deadline, is tax filing deadline extended]
- **Working Answer (Col 11):** Individual 2026 returns are due Thursday, April 15, 2027 (the IRS rule is April 15, moved to the next business day if it falls on a weekend or legal holiday); Form 4868 extends filing to Friday, October 15, 2027 but not payment. Shape: figure.
- **Answer Placement (Col 12):** section 1: "Tax Filing Deadline for 2026 Returns"

## Demand & Differentiation Context
- **Problem / Gap:** Direct-intent calculator gap (lookup: /guides/2027-tax-brackets-projected matches only on tax 2027 (reader goal: projected brackets)). Cluster evidence: Primary: tax filing deadline 110,000 (KD 57); when is tax day 27,100 (KD 41); tax dates for refund 8,100 (KD 45); refund from tax return 22,200 (KD 66). Intake cached 2026-11-15.
- **Keyword Evidence:** "Primary: tax filing deadline 110,000 (KD 57); when is tax day 27,100 (KD 41); tax dates for refund 8,100 (KD 45); refund from tax return 22,200 (KD 66). Intake cached 2026-11-15. Provider: SEMRUSH-first/DataForSEO gap engine cache (21d old) as supplied; not re-pulled per brief. Autocomplete questions run free 2026-12-06 (research/ac/)."
- **Why New Page / Angle:** lookup: /guides/2027-tax-brackets-projected matches only on tax 2027 (reader goal: projected brackets). No guide covers deadlines (title grep found none). Past charts: none. No commits touch the route.
- **Intent-Based Our Takeaway:** "Mark April 15, 2027 for filing and paying; an extension buys time to file only. Walk away from extending only to avoid owing: interest and penalties still accrue on unpaid tax."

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
  - Director of Community Growth, Horizen Labs (2018-2024): grew 1M+ users through referral/retention loops and analytics
  - Former U.S. Army Captain (Military Intelligence, 35D, 2009-2020): Horn of Africa political/economic/threat intelligence; trained 50+ Ugandan and 20+ Tanzanian military officers for Somalia and DRC deployments
  - Intelligence Analyst, U.S. Department of Homeland Security (2011-2012): evidence-based conflict analysis supporting FBI/DHS agents, federal agencies, and U.S. courts
- **Voice Rules (enforced by automated lint; concrete numbers NOT required):**
  - Write exactly 2 crisp sentences (roughly 30-55 words total) tailored specifically to THIS new page's topic, rules, pricing thresholds, or operational tradeoffs.
  - Use Jonathan's blunt, practical practitioner voice with natural contractions (don't, it's, you're, that's) and concrete specifics from this page's verified SOURCE facts.
  - NEVER use em-dashes, en-dashes, spaced hyphens, 'not X, but Y' closers, or banned AI words (leverage, robust, seamless, crucial, pivotal, landscape, game-changer, unlock, delve, comprehensive, streamline, holistic).
  - NEVER copy a sample quote verbatim. Sample quotes are style and tone references only.
- **Style Reference Only (NEVER copy verbatim):**
  - "Once your self-employed profit grows past side-hustle territory, picking between a Solo 401(k) and a SEP IRA can swing your annual tax-advantaged contribution room by tens of thousands of dollars. Run both numbers against your actual net business income before year-end deadlines lock you out."
  - "Parents hesitate to fund 529 plans because they worry about locking money up if their kid skips college or gets a scholarship. With the newer Roth IRA rollover rules and beneficiary-transfer options, unused balances have far more flexibility than most families realize, so check the holding-period rules before paying a penalty."
- **Publish Registration:** Include `"reviewerNote": {"label": "Publisher's Take", "note": "<fresh 2-sentence plain-English quote; numbers optional>"}` AND run `python3 .claude/tools/mindmap-tracks.py register-reviewer-note --route "/guides/tax-filing-deadline-2027/" --note "<fresh 2-sentence quote>"`.

## Matched Live Site Calculators & Verified User Telemetry (Link Prominently in Top Half)
```json
[
  {
    "route": "/freelance-rate/1099-vs-w2-calculator",
    "title": "1099 vs W-2: What Contract Rate Matches a Salary?",
    "placementInstruction": "Link and call out `/freelance-rate/1099-vs-w2-calculator` (1099 vs W-2: What Contract Rate Matches a Salary?) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/freelance-rate/day-rate-calculator",
    "title": "Day Rate Calculator: What to Charge Per Day",
    "placementInstruction": "Link and call out `/freelance-rate/day-rate-calculator` (Day Rate Calculator: What to Charge Per Day) prominently near your top-half scenario table so readers can test their own numbers."
  },
  {
    "route": "/probate/cost-vs-trust-calculator",
    "title": "Probate vs Living Trust: What It Actually Costs to Skip Probate",
    "placementInstruction": "Link and call out `/probate/cost-vs-trust-calculator` (Probate vs Living Trust: What It Actually Costs to Skip Probate) prominently near your top-half scenario table so readers can test their own numbers."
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
    "id": "example-039",
    "publicDescription": "A wellness business selling courses and consultations",
    "relationship": "Client projects",
    "topic": "Email marketing & website integration",
    "workSummary": "A Wix-to-Mailchimp project with a dated work log covering signup forms, redirects, email sequences, campaign scheduling and contact-status reconciliation.",
    "possibleUses": "Form-to-email reliability, consent-state mismatches, recovery workflows and keeping welcome sequences aligned with purchases.",
    "limits": "The records describe the build. Claims about time saved, revenue, adoption or deployment need their own supporting record.",
    "suggestedFraming": "Natural compliant framing (keep anonymous, no invented metrics): \"Working with A wellness business selling courses and consultations, we saw this exact workflow bottleneck around email marketing & website integration...\" or \"As we saw working with A wellness business selling courses and consultations, a tool like this fits best when...\"",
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
1. **Tax Filing Deadline for 2026 Returns** — Direct answer plus the date table (file, pay, extension, estimated payments)
2. **Key Dates Table** — Return, extension, quarterly estimated payment dates for 2027 derived from IRS rules
3. **What Happens If You Miss the Deadline** — Failure-to-file and failure-to-pay penalties from IRS (WRITE to capture exact figures)
4. **When the Date Moves** — Weekend, holiday, disaster and military relief per IRS
5. **Refund Timing** — What IRS says about refund timing and where to check
6. **FAQs** — PAA

## Approved Internal Outbound Links
- {"source": "/guides/tax-filing-deadline-2027/", "target": "/guides/2026-tax-brackets/", "section": "Brackets for the return", "anchor": "2026 tax brackets", "purpose": "Reader continues to the related existing page", "inspection": {"path": "src/data/guides.ts", "sha256": "b3ad31b853817525a0c8c40ae439302d1d6ec43836a4b96a2ede9cb9c335cf65"}}
- {"source": "/guides/tax-filing-deadline-2027/", "target": "/tax-bracket-calculator/", "section": "Estimate what you owe", "anchor": "tax bracket calculator", "purpose": "Reader continues to the related existing page", "inspection": {"path": "src/data/calculators.ts", "sha256": "8484ec0069e3c2360dd647d02e7252eb788c5a05c65d128cd20d26741a352979"}}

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
  "author": "mindmap-write-b2",
  "route": "/guides/tax-filing-deadline-2027/",
  "readerQuestion": "When is the tax filing deadline for my 2026 return, and what if I need more time? [PAA unread - no DataForSEO key; ac 48 question completions, when/how/is pattern: how to extend tax filing deadline, is tax filing deadline extended]",
  "approvedPlan": {
    "manifest": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/approval-manifest.json",
      "sha256": "cc9842849aa1d0ce7328848db9814002943ceae33a5c4faa1daf5234ad28d5f7"
    },
    "review": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/chart-review.json",
      "sha256": "17e15adb46828564bb43d903ab72d846625bdfe37417129cdf8ad44ff1155c3d"
    },
    "actionId": "A5"
  },
  "presentation": {
    "medium": "text + comparison table",
    "placement": "Page top after the opening answer",
    "reason": "Dates are finite and fixed; a table answers faster than inputs",
    "readerInputs": [],
    "interaction": {
      "decision": "not-useful",
      "reason": "Dates are finite and fixed; a table answers faster than inputs"
    },
    "animation": {
      "decision": "not-useful",
      "reason": "Static result cards answer faster; no sequence needs motion."
    }
  },
  "basis": "calculated",
  "decisionGap": "Readers need the 2026-return deadline, what an extension does and does not cover, and what lateness would cost in dollars, in one place with the 2027 dates labeled as derived.",
  "finding": "Applying the IRS rule (day 15 of the fourth month, moved to the next business day if it falls on a weekend or legal holiday), the 2026 individual return is due Thursday, April 15, 2027, and the Form 4868 extended date is Friday, October 15, 2027. On a $5,000 unpaid balance, filing and paying by April 15 costs $0 in penalties, extending and paying by April 15 costs $0, filing and paying on the October 15 extended date costs $150 in failure-to-pay penalty (6 months at 0.5%), and filing and paying on July 15, 2027 with no extension costs $750 ($675 failure to file plus $75 failure to pay), before interest.",
  "conditions": "Dates are derived from the IRS rule, not announced for 2027; the IRS page captured on 2026-12-06 lists the 2025 return date of April 15, 2026. Penalty arithmetic uses IRS rates (5% and 0.5% per month, 25% maximums) and excludes interest.",
  "whatWouldChange": "An IRS announcement of different 2027 dates, a disaster or combat-zone relief, an approved payment plan (0.25% monthly failure-to-pay rate while on the plan for timely filers), reasonable-cause relief, or a refund due instead of a balance.",
  "caseSelection": {
    "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/tax-filing-deadline-2027/cases.json",
    "sha256": "956733e0148dc0d61ba664d96f459f26aac5f8f5203e2e3d350c9807fd25e218"
  },
  "caseDecisions": "Retrieved records in cases.json were reviewed. None is a client observation about this calculation or a tested outcome, so no named or anonymized client case is used; the editorial 'we' is limited to the internal calculation described in provenance.",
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
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-when-to-file.txt",
      "sha256": "3591d89467be782e5d073edd1c130a0c61198efba9f1a4af2453749dc8ebb1e4"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-2027-dates-note.txt",
      "sha256": "6485365d00a2ed7b6a416212a703cd0ae9abf99a5dcb2565c1390c75cf087ce7"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-ftf-penalty.txt",
      "sha256": "1e8462deace52c84b36db5f671d53872bf65fff21577b0d110febd937a4c3fa2"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-ftp-penalty.txt",
      "sha256": "d21366c28f4f59fb304bda530cd0110fabf946d02957ed16040787abbc5500e1"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-form-4868.txt",
      "sha256": "627e28cc135804a16ecfac8974bcff1d7c91971c93604297a65e0677af813846"
    },
    {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-refunds.txt",
      "sha256": "41798c2accb4047414440d1ea1ab7c767dedf2f90bbf47fd913ffe36442a76b8"
    }
  ],
  "method": "Python model (model.py) derives the April and October dates with the IRS next-business-day rule and computes failure-to-file and failure-to-pay penalties on a $5,000 balance for four filing and payment scenarios using the IRS monthly rates, with the failure-to-file rate reduced by the failure-to-pay rate in overlapping months.",
  "units": "calendar dates; US dollars; months",
  "limitations": "Interest is not modeled. No state deadlines, no estimated-tax dates, no disaster-relief dates are asserted. The minimum failure-to-file penalty ($525 for returns due after 12/31/2025) applies only to returns more than 60 days late and was not triggered in these scenarios.",
  "counterexample": "Extending only to avoid paying fails: an extension of time to file is not an extension of time to pay, so the unpaid balance still accrues the 0.5% monthly penalty and interest after April 15, 2027. If you expect a refund, no balance exists and the extension carries no penalty.",
  "execution": {
    "command": [
      "python3",
      "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/tax-filing-deadline-2027/model.py"
    ],
    "code": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/tax-filing-deadline-2027/model.py",
      "sha256": "7a526a8beff720ba6946f2f0f7a757a05f7536400f943e1d0278359e34c6891c"
    },
    "inputs": [
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/brief.md",
        "sha256": "013adf3fd252856e3da6e036a4685814cb42767592c0be250284beafa09a0ee4"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-when-to-file.txt",
        "sha256": "3591d89467be782e5d073edd1c130a0c61198efba9f1a4af2453749dc8ebb1e4"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-2027-dates-note.txt",
        "sha256": "6485365d00a2ed7b6a416212a703cd0ae9abf99a5dcb2565c1390c75cf087ce7"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-ftf-penalty.txt",
        "sha256": "1e8462deace52c84b36db5f671d53872bf65fff21577b0d110febd937a4c3fa2"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-ftp-penalty.txt",
        "sha256": "d21366c28f4f59fb304bda530cd0110fabf946d02957ed16040787abbc5500e1"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-form-4868.txt",
        "sha256": "627e28cc135804a16ecfac8974bcff1d7c91971c93604297a65e0677af813846"
      },
      {
        "path": "reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-refunds.txt",
        "sha256": "41798c2accb4047414440d1ea1ab7c767dedf2f90bbf47fd913ffe36442a76b8"
      }
    ],
    "output": {
      "path": "reports/mindmap-pass/2026-12-06-keyword-gap/evidence/tax-filing-deadline-2027/output.json",
      "sha256": "61ab6e42a3079d1dc4ca23f7260f1c9fc8c7249a38e98fa390c3bada5d2316d9"
    }
  },
  "provenance": {
    "basis": "calculated",
    "supportingRecordIds": [],
    "scopeAndLimits": "Calculated from IRS rules and penalty rates captured 2026-12-06; the 2027 dates are derived and labeled as such. No product test or client observation is claimed.",
    "publicMethod": "In our internal calculation we derived the 2027 due dates from the IRS rule and modeled four filing and payment scenarios on a $5,000 balance using the IRS failure-to-file and failure-to-pay rates. Readers can reproduce each row with the rates shown in the table.",
    "placement": "Top half, in the opening answer section, then repeated in Our Takeaway"
  }
}
```

## Executed Scenario Model Output (`output.json` — Cite Exact Figures)
Cite exact figures from `output.json` below.
```json
{
  "method": "Dates derived from the IRS rule; penalties from IRS failure-to-file and failure-to-pay pages. Interest not modeled.",
  "units": "calendar dates; US dollars on a $5,000 unpaid balance",
  "derived": {
    "filingDue": "2027-04-15",
    "filingDueWeekday": "Thursday",
    "extendedDue": "2027-10-15",
    "extendedWeekday": "Friday"
  },
  "scenarios": [
    {
      "scenario": "File and pay by the April deadline",
      "balanceDue": 5000,
      "fileDate": "2027-04-15",
      "payDate": "2027-04-15",
      "extended": false,
      "monthsLateToFile": 0,
      "monthsLateToPay": 0,
      "failureToFile": 0.0,
      "failureToPay": 0.0,
      "penaltiesTotal": 0.0
    },
    {
      "scenario": "Extend with Form 4868, pay by April, file by October",
      "balanceDue": 5000,
      "fileDate": "2027-10-15",
      "payDate": "2027-04-15",
      "extended": true,
      "monthsLateToFile": 0,
      "monthsLateToPay": 0,
      "failureToFile": 0.0,
      "failureToPay": 0.0,
      "penaltiesTotal": 0.0
    },
    {
      "scenario": "Extend, file and pay on the October extended date",
      "balanceDue": 5000,
      "fileDate": "2027-10-15",
      "payDate": "2027-10-15",
      "extended": true,
      "monthsLateToFile": 0,
      "monthsLateToPay": 6,
      "failureToFile": 0.0,
      "failureToPay": 150.0,
      "penaltiesTotal": 150.0
    },
    {
      "scenario": "No extension, file and pay on July 15, 2027",
      "balanceDue": 5000,
      "fileDate": "2027-07-15",
      "payDate": "2027-07-15",
      "extended": false,
      "monthsLateToFile": 3,
      "monthsLateToPay": 3,
      "failureToFile": 675.0,
      "failureToPay": 75.0,
      "penaltiesTotal": 750.0
    }
  ]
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
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-when-to-file.txt`
```
URL: https://www.irs.gov/filing/individuals/when-to-file
RETRIEVED_UTC: 2026-12-06T08:08:14Z

 When to file | Internal Revenue Service Skip to main content An official website of the United States government Here's how you know Official websites use .gov A .gov website belongs to an official government organization in the United States. Secure .gov websites use HTTPS A lock ( ) or https:// means you've safely connected to the .gov website. Share sensitive information only on official, secure websites. Search IRS tasks, forms, and answers Suggestions Information Menu Sign in Individual Business Tax Pro Access your tax information with an IRS account. Refunds Payments Tax records Create account Main navigation File Overview INFORMATION FOR… Individuals Business and self-employed Charities and nonprofits International filers Retirement Governments and tax-exempt bonds Indian Tribal Governments FILING FOR INDIVIDUALS How to file When to file Where to file Update your information POPULAR Tax record (transcript) Apply for an Employer ID Number (EIN) Amend return Identity Protection PIN (IP PIN) Pay Overview PAY BY Bank Account (Direct Pay) Payment Plan (Installment Agreement) Electronic Federal Tax Payment System (EFTPS) POPULAR Your Online Account Tax Withholding Estimator Estimated Taxes Penalties Refunds Overview About refunds Direct deposit Reduced refunds Where’s my amended return? Credits & Deductions Overview INFORMATION FOR... Individuals For you and your family Businesses & Self-Employed Standard mileage and other information POPULAR Earned Income Credit (EITC) Child Tax Credit Clean Energy and Vehicle Credits Standard Deduction Retirement Plans Forms Overview POPULAR FORMS & INSTRUCTIONS Form 1040 Individual Income Tax Return Form 1040 Instructions Instructions for Form 1040 Form W-9 Request for Taxpayer Identification Number (TIN) and Certification Form 4506-T Request for Transcript of Tax Return Form W-4 Employee's Withholding Certificate Form 941 Employer's Quarterly Federal Tax Return Form W-2 Wage and Tax Statement Form 9465 Installment Agreement Request POPULAR FOR TAX PROS Form 1040-X Amended Individual Income Tax Return Form 2848 Power of Attorney Form W-7 Apply for an ITIN Circular 230 Regulations Governing Practice before the IRS Report Fraud Overview Tax fraud and scams Identity theft Fake IRS email or message Tax return preparer misconduct Help for tax professionals Information Menu 2 Help News Tax Pros English Español 中文 (简体) 中文 (繁體) 한국어 Русский Tiếng Việt Kreyòl ayisyen Help Menu Mobile Sign in Individual Business Tax Pro Access your tax information with an IRS account. Refunds Payments Tax records Create account File Overview INFORMATION FOR… Individuals Business and self-employed Charities and nonprofits International filers Retirement Governments and tax-exempt bonds Indian Tribal Governments FILING FOR INDIVIDUALS How to file When to file Where to file Update your information POPULAR Tax record (transcript) Apply for an Employer ID Number (EIN) Amend return Identity Protection PIN (IP PIN) Pay Overview PAY BY Bank Account (Direct Pay) Payment Plan (Installment Agreement) Electronic Federal Tax Payment System (EFTPS) POPULAR Your Online Account Tax Withholding Estimator Estimated Taxes Penalties Refunds Overview About refunds Direct deposit Reduced refunds Where’s my amended return? Credits & Deductions Overview INFORMATION FOR... Individuals Businesses & Self-Employed POPULAR Earned Income Credit (EITC) Child Tax C
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-2027-dates-note.txt`
```
URL: https://www.irs.gov/filing/individuals/when-to-file (verbatim capture in irs-when-to-file.txt)
RETRIEVED_UTC: 2026-12-06T08:11:09Z
PROVENANCE: The IRS page captured lists April 15, 2026 for tax year 2025 and states the rule: if day 15 falls on a Saturday, Sunday or legal holiday the due date moves to the next business day; Form 4868 gives an automatic 6-month extension to file, not to pay. It does not state 2027 dates. 2027 dates are derived from the rule: April 15, 2027 is a Thursday; extended deadline October 15, 2027 is a Friday (derived with Python datetime on 2026-12-06T08:11:09Z). Third-party calendars agree but are not sources. WRITE must label 2027 dates as derived from the IRS rule and re-check the IRS site for an announcement.

```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-ftf-penalty.txt`
```
URL: https://www.irs.gov/payments/failure-to-file-penalty
RETRIEVED_UTC: 2026-12-06

 The failure to file penalty applies if you don't file your tax return by the due date (including extensions). How you know you owe the penalty We send you a notice or letter if you owe the failure to file penalty. Understanding your IRS notice or letter . Penalty amount The failure to file penalty amount depends on the type of tax return you file. Individuals and most business tax returns The penalty applies to individuals and businesses that fail to file forms including, but not limited to Form 1040, U.S. Individual Income Tax Return and Form 1120, U.S. Corporation Income Tax Return . The penalty doesn’t apply if you can show the failure was due to reasonable cause . How we calculate the penalty The penalty is 5% of the tax due (less any tax paid on time and available credits) for each month or partial month the return is late. The penalty accrues up to a maximum of 25%. We calculate the failure to file penalty in this way: Tax required to be shown on the return, Less any tax paid on time (example: withholding credits or estimated tax payments), Less available refundable credits, then Multiplied by 5% per month (up to 25%). If the return is more than 60 days late, the minimum penalty is the amount listed below or 100% of the underpayment, whichever is less. Forms 1040 and 1120 minimum failure to file penalty Return due date (without extension) Minimum penalty After 12/31/2025 $525.00 01/01/2025 to 12/31/2025 $510.00 01/01/2024 to 12/31/2024 $485.00 01/01/2023 to 12/31/2023 $450.00 01/01/2020 to 12/31/2022 $435.00 01/01/2018 to 12/31/2019 $210.00 01/01/2016 to 12/31/2017 $205.00 01/01/2009 to 12/31/2015 $135.00 If failure to file and failure to pay penalties both apply, the failure to file penalty is reduced by the amount of the failure to pay penalty (0.5% for each month). After 5 months the failure to file penalty will max out, but the failure to pay penalty continues. Form 1040 instructions: Late filing Form 1120 instructions: Late filing Internal Revenue Code Section 6651(a)(1): Failure to file tax return or to pay tax ​​​​ Partnership returns (Forms 1065/1066/8985) The penalty applies to partnerships that fail to file a timely or complete return: Form 1065, U.S. Return of Partnership Income Form 1066, U.S. Real Estate Mortgage Investment Conduit (REMIC) Income Tax Return Form 8985, Pass-Through —Statement Transmittal/Partnership Adjustment Tracking Report (Required under Sections 6226 and 6227) The penalty doesn’t apply if the partnership can show the failure was due to reasonable cause . How we calculate the penalty The failure to file penalty is charged for each month (or partial month) the failure continues, for up to 12 months. The penalty calculation and amount depend on the return: Form 1065 instructions: Late filing Form 1066 instructions: Late filing penalty Form 8985 instructions: Due dates The penalty for each month is calculated by multiplying the applicable base penalty rate shown below by the number of persons who were partners in the partnership at any time during the taxable year by the number of months (or partial months) the failure continues (up to 12 months). Forms 1065, 1066 and 8985 failure to file base penalty rates Return due date (without extension) Base penalty rate After 12/31/2025 $255.00 01/01/2025 to 12/31/2025 $245.00 01/01/2024 to 12/31/2024 $235.00 01/01/2023 to 12/31/2023 $220.00 01/01/2021 to 12/31/2022 $210.00 01/01/2020 to 12/31/2020 $205.00 01/01/2018 to 12/31/2019 $200.00 01/01/2010 to 12/31/2017 $195.00 Internal Revenue Code Section 6698: Failure to file partnership return Small partnership penalty relief Penalty relief for reasonable cause for filing a late or incomplete return will be presumed for certain small partnerships if certain criteria are met: The partnership must consist of 10 or fewer partners. For the purpose of this requirement, a husband and wife (or their estate) filing a joint return is considered one partner. Each partner is either an individual (excluding nonresident aliens), or the estate of a deceased partner. Each partner's items of income, deductions and credits are allocated in the same proportion as all other items of income, deductions, and credits. Each partner reported the partner’s share of partnership income on the partner’s timely filed income tax return. This relief is provided under Rev. Proc. 84-35. S corporation returns (Form 1120-S) The penalty applies 
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-ftp-penalty.txt`
```
URL: https://www.irs.gov/payments/failure-to-pay-penalty
RETRIEVED_UTC: 2026-12-06

 The failure to pay penalty applies if you don’t pay the tax when due. The penalty you must pay is a percentage of the taxes you didn’t pay. How you know you owe the penalty We send you a notice or letter if you owe the failure to pay penalty. For more information, see Understanding your IRS notice or letter . How we calculate the penalty We calculate the failure to pay penalty based on how long your overdue taxes remain unpaid. Unpaid tax is the total tax required to be shown on your return minus amounts paid through withholding, estimated tax payments and allowed refundable credits. The failure to pay penalty will not exceed 25% of your unpaid taxes. We calculate the failure to pay penalty based on if you: Fail to pay amount shown as tax on your return Fail to pay the tax you didn’t report on your return Failure to pay amount shown as tax on your return If you don’t pay the amount shown as tax you owe on your return, we calculate the failure to pay penalty in this way: The failure to pay penalty is 0.5% of the unpaid taxes for each month or part of a month the tax remains unpaid. The penalty won’t exceed 25% of your unpaid taxes. If both a failure to pay and a failure to file penalty are applied in the same month, the failure to file penalty will be reduced by the amount of the failure to pay penalty applied in that month. For example, instead of a 5% failure to file penalty for the month, we would apply a 4.5% failure to file penalty and a 0.5% failure to pay penalty. If you filed your tax return on time as an individual and you have an approved payment plan , the failure to pay penalty is reduced to 0.25% per month (or partial month) during your approved payment plan. If you don’t pay your tax in 10 days after getting a notice from us with our intent to levy, the failure to pay penalty is 1% per month or partial month. We apply full monthly charges, even if you pay your tax in full before the month ends. Failure to pay tax you didn’t report on your return If you owe tax that you didn’t report on your return or paid on time, we calculate the failure to pay penalty in this way: If we find that you owe tax you didn’t report on your return, we’ll send you a notice or letter with the amount due and a due date to pay. Due dates are generally 21 calendar days after we send the notice or 10 business days after we send the notice if the tax amount you owe is $100,000 or more. If you don’t pay your tax by the due date in the notice or letter we send to you, the failure to pay penalty is 0.5% of the tax you didn’t pay timely for each month or partial month that you don’t pay after the due date. If you filed your tax return on time as an individual and you have an approved payment plan , the failure to pay penalty is reduced to 0.25% per month (or partial month) during your approved payment plan. If you don’t pay your tax in 10 days after getting a notice from us with our intent to levy, the failure to pay penalty is 1% per month or partial month. We apply full monthly charges, even if you pay your tax in full before the month ends. Interest on a penalty We charge interest on penalties. The date from which we begin to charge interest varies by the type of penalty. Interest increases the amount you owe until you pay your balance in full. For more information about the interest we charge on penalties, see interest . Pay a penalty Send us a payment or pay your taxes in full to stop future penalties and interest from adding up. Remove or reduce a penalty We may be able to remove or reduce some penalties if you acted in good faith and can show reasonable cause for why you weren’t able to meet your tax obligations. By law we cannot remove or reduce interest unless the penalty is removed or reduced. For more information, see penalty relief . Dispute a penalty If you disagree with the amount you owe, you may dispute the penalty. Call us at the telephone number on your notice or letter or write us a letter stating why we should reconsider the penalty. Sign and send the letter along with any supporting documents to the address on your notice or letter. Have this information when you call or send your letter: The notice or letter we sent you The penalty you want us to reconsider An explanation of why you think we should remove each penalty If you didn’t receive a notice, get telephone assistance . Avoid a penalty You can avoid a penalty by filing and pa
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-form-4868.txt`
```
URL: https://www.irs.gov/forms-pubs/about-form-4868
RETRIEVED_UTC: 2026-12-06

 A U.S. citizen or resident files this form to request an automatic extension of time to file a U.S. individual income tax return. Current revision Form 4868 PDF Recent developments None at this time. Other items you may find useful All 4868 revisions Electronically file for an extension using Free File software About Form 2350, Application for Extension of Time To File U.S. Income Tax Return About Form 8892, Application for Automatic Extension of Time To File Form 709 and/or Payment of Gift/Generation-Skipping Transfer Tax About Form W-7, Application for IRS Individual Taxpayer Identification Number About Publication 54, Tax Guide for U.S. Citizens and Resident Aliens Abroad Other current products Related About Form 1040, U.S. Individual Income Tax Return About Form 1040-NR, U.S. Nonresident Alien Income Tax Return About Form 1040-NR-EZ, U.S. Income Tax Return for Certain Nonresident Aliens With No Dependents About Form 1040 (PR), Self-Employment Tax Return - Puerto Rico About Form 1040-SS, U.S. Self-Employment Tax Return (Including the Additional Child Tax Credit for Bona Fide Residents of Puerto Rico) Free File Free software or Free File Fillable Forms E-file your return for free 
```
### `reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/irs-refunds.txt`
```
URL: https://www.irs.gov/refunds
RETRIEVED_UTC: 2026-12-06

 Where’s my refund? Your refund status is available: 24 hours after you e-file a current year return 3 days after you e-file a prior-year return 4 weeks after you file a paper return Check in your account Sign in to access your: Refund status Tax records Amended return status Refund email notifications NEW About your IRS account Sign in or create account Check without signing in You’ll need this information from your tax return: Exact refund amount Social Security number or ITIN Filing status (married, single, etc.) Tax year Where to find this information Use refund tracker Other ways to check your refund status Mobile app Check your refund with the IRS app Automated hotline Refunds: 800-829-1954 Amended returns: 866-464-2050 When to expect your refund The typical time to receive your refund depends on how you filed your taxes: E-filed return - 3 weeks from the date you e-filed Mailed return - 6 or more weeks from the date we received your mailed return Refund delays can happen when a tax return needs corrections or further review. Refund help Your tax return information The exact amount of your refund, your Social Security number or ITIN, your filing status, and the tax year are all listed on your tax return. If you don’t have your tax return, you can view your transcript in your account . You can also get a transcript by mail . Delayed refund Your refund might be delayed for any of these reasons: Common mistakes - These include forgetting to sign your return or making a math error. Earned Income Credit claim - By law, refunds on tax returns that include this credit are held until mid-February to prevent fraud. Additional Child Tax Credit claim - This credit can be complicated and requires more time to review. Amended return - We must compare and review both returns. Injured spouse relief request - We must manually process your case. Reduced refund Your refund may be reduced to pay prior taxes owed. Your refund may also be reduced to pay a past due debt such as child support, federal agency nontax debt or state income tax. The Bureau of the Fiscal Service (BFS), which issues IRS refunds, will mail a notice about the debt offset. The details of the offset aren’t provided to the IRS. More about reduced refunds Unexpected refund Sometimes we make changes or corrections to your tax return which could increase your refund amount. When this happens, we’ll mail you a notice explaining the adjustment. If you believe your refund was increased accidentally or you received a refund you aren’t entitled to, then you must promptly return the erroneous refund . Lost or stolen refund check You can request a refund trace if your refund check was lost or stolen. Before you start Confirm the full processing time has passed. You should receive your refund check within 4 weeks from the date we issue it. You can confirm this date and your refund status in the refund tracker or in your online account . How to request a refund trace It depends on your filing status: Single, married filing separately or head of household Start a refund trace with the refund tracker or the IRS app . (Current year refunds only.) You can also call the automated hotline at 800-829-1954 . Have your tax return on hand. Married filing jointly Contact us at 800-829-1040 . Have your tax return on hand. Or complete and send us Form 3911, Taxpayer Statement Regarding Refund . After you request a refund trace We’ll process your request depending on the status of the refund check: If the check wasn’t cashed If the check is less than a year old - We’ll cancel it and mail a new refund check to you. You should receive the new check within 4 weeks from the date we issue it. If the check is more than a year old – We’ll mail a new refund check with a CP32 notice. You should receive the check within 4 weeks from the date we issue it. If for any reason we can’t reissue the refund, we’ll mail a CP32A notice and ask you to contact us to request a replacement refund check. If the check was cashed The Bureau of the Fiscal Service (BFS) will mail you a claim package and a copy of the cashed check. Follow the instructions to complete and return the claim package. BFS will review your claim and the signature on the canceled check to determine if the IRS can issue you a new refund check. This review can take up to 6 weeks to complete. Tax return mistakes Mistakes happen. To correct any errors, file an amended return . You can 
```


---
# WRITER ADDENDUM FOR THIS PAGE (binding; overrides any conflicting default above)
- **Register:** operator. Sentence 1 of `introText[0]` is the direct answer with a number and unit. Speak as "you". Stay with the editorial "we" for the internal calculation described below.
- **Medium and page type:** as in the assignment above. Write for a reader who can already see the calculator (calculator pages: the tool renders directly under the intro, so say "below" for it, never "above" in the intro).
- **Output mapping:** produce the `guide` JSON. `introText` = 2 short paragraphs (the answer with the number hook, then one sentence on what the reader can do next). Section 1 holds the original-analysis block: 180 to 240 words, a structured `table` of 3 scenarios, and an explicit walk-away counterexample sentence starting "Walk away from this result if". `takeaway.paragraphs` is the **Our Takeaway** (answer, evidence basis, material exception with the direction it moves the answer, next step). Add a `reviewerNote` of `{"label":"Publisher's Take","note":"<two sentences, 18+ words, no em-dashes>"}`.
- **Attribution:** the original work is internal calculation only. Use the visible attribution in `evidence.json` `provenance.publicMethod`, adapted naturally. Never write "we tested", "tested", "reviewed by a professional" or any client claim. Do not use case records.
- **Style (these failed an audit on sibling pages, avoid them):** Title Case headings; zero em-dashes; no Conclusion or Summary heading; FAQ questions in sentence case; define each acronym on first use; NEVER write steps or checks as "First, ... Second, ... Third, ... Finally, ..." paragraphs (use `bullets` with `orderedList: true` instead); never use "actually", "Furthermore", "significant", "critical", "utilize", "compound" (for adding rates), "advises"; no "still", "now", "new" implying change; link the FIRST mention of every organisation and rule (Social Security Administration, Internal Revenue Service, USDA, Regulation names) with a markdown link from the allowed list; every caveat or limitation must say which direction it moves the answer or where to go next (no dead ends); label any figure that is our own measure as "our own comparison measure, not an official figure".
- **No stale dates:** only use dates and years that appear in the closed facts.
- **Closing line:** the last sentence of `takeaway.paragraphs` is a concrete next action that carries the primary keyword.
- **Links:** only URLs from the allowed list; internal links only to the routes named below.
- **Primary keyword:** tax filing deadline 2027. **metaTitle (50 to 60 chars):** `Tax Filing Deadline 2027: Dates for 2026 Returns`  (47 characters; lengthen to 50 to 60, for example `Tax Filing Deadline 2027: Dates for 2026 Tax Returns`). H1: `Tax Filing Deadline 2027`.
- **This is a guide, no calculator is built.** Do not describe a tool. Note the DATES ARE DERIVED: say plainly that the IRS has not published 2027 dates on the page we read and that we derived them from the IRS rule, and tell the reader to recheck the IRS page.
- **CLOSED FACTS (every number you may use):** IRS When to file (page last reviewed Nov 13, 2026, calendar-year filers: file on April 15, 2026 for the prior return): if day 15 falls on a Saturday, Sunday or legal holiday the due date is delayed until the next business day; a return is on time if properly addressed, postmarked and mailed by the due date; "If you can't file by the due date of your return, you can request an automatic 6-month extension of time to file. An extension of time to file is not an extension of time to pay. You must file Form 4868 by the original due date. You should pay any owed taxes by your original due date to avoid possible penalties."; combat zone and contingency operation service: at least 180 days after leaving to file and pay; presidentially declared disaster or terroristic or military action: up to one year after the due date to file and pay depending on the deadline specified by the IRS. DERIVED (our calculation, label it derived): 2026 return due Thursday, April 15, 2027; Form 4868 extended due date Friday, October 15, 2027. IRS failure-to-file: 5% of the tax due (less tax paid on time and credits) for each month or part of a month the return is late, up to 25%; if more than 60 days late the minimum penalty for Forms 1040 and 1120 due after 12/31/2025 is $525.00 or 100% of the underpayment, whichever is less; no penalty if reasonable cause; when both penalties apply the failure-to-file penalty is reduced by the failure-to-pay penalty (0.5% a month), for example 4.5% plus 0.5%. IRS failure-to-pay: 0.5% of unpaid tax for each month or part of a month, up to 25%; reduced to 0.25% a month during an approved payment plan if you filed on time as an individual; the IRS charges interest on penalties. IRS refunds page: status available 24 hours after you e-file a current-year return, 4 weeks after you file a paper return; typical refund time 3 weeks from the date you e-filed, 6 or more weeks for a mailed return; refunds on returns that include the Earned Income Credit are held until mid-February by law; refunds may be reduced to pay past-due taxes or certain debts. IRS estimated tax page: individuals generally must make estimated payments if they expect to owe $1,000 or more when the return is filed (do not state estimated payment dates). Our scenarios on a $5,000 unpaid balance (calculated, interest excluded): file and pay by April 15, 2027 = $0 penalties; extend with Form 4868, pay $5,000 by April 15, file by October 15 = $0; extend, file and pay on October 15, 2027 = $150 failure-to-pay (6 months at 0.5%); no extension, file and pay on July 15, 2027 (3 months late) = $675 failure to file plus $75 failure to pay = $750. Anything not on this list you do not know: no state deadlines, no estimated-tax dates, no interest rate, no Emancipation Day or other local holiday claims.
- **Source links allowed:** https://www.irs.gov/filing/individuals/when-to-file ; https://www.irs.gov/forms-pubs/about-form-4868 ; https://www.irs.gov/payments/failure-to-file-penalty ; https://www.irs.gov/payments/failure-to-pay-penalty ; https://www.irs.gov/refunds ; https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes . Link "Internal Revenue Service" at its first mention to https://www.irs.gov/filing/individuals/when-to-file.
- **Internal links (real routes only):** /guides/2026-tax-brackets/ (anchor "2026 tax brackets"), /tax-bracket-calculator/ (anchor "tax bracket calculator"), /paycheck-calculator/ (anchor "paycheck calculator"). Use /tax-bracket-calculator/ as the matched calculator link near the scenario table. IGNORE unrelated pre-matched calculators above.
- **Section plan:** 1 "Tax Filing Deadline for 2026 Returns" (answer + 3-scenario table of the penalty arithmetic with the $150 and $750 rows + walk-away: extending only to avoid owing does not stop the 0.5% monthly penalty or interest), 2 "Key Dates Table" (structured table: return due, extended due, what each covers, derived label), 3 "What Happens If You Miss the Deadline" (IRS rates and the minimum, reasonable cause), 4 "When the Date Moves" (weekend/holiday rule, combat zone, disaster relief per IRS wording), 5 "Refund Timing" (IRS refunds page facts), 6 "Who This Is Not For" and "What Would Change Our Answer", then FAQs (6 to 8: when is the tax deadline for 2026 returns, how do I extend my tax filing deadline, does an extension give more time to pay, what is the penalty for filing late, what if I am owed a refund, can the deadline move).
- **Guardrails carried (F4):** 2027 dates labeled as derived from IRS rules; recheck irs.gov before relying; Form 4868 extends time to file, not to pay; no state deadlines or disaster-relief dates asserted.
