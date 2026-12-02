---
mindmap_pass_date: 2026-12-02
source: "reports/mindmap-pass/2026-12-02-tool-usage-brief.md"
interpreted_brief: "Caller tool-usage-mindmap-auto for themodernwallet.com (55 days tracked, 5 picked tools). Add result-driven book picks (YMYL books only, Amazon tag soulcircle01-20) under the S-corp reasonable salary, 529 savings, estate planning hub and charitable donation deduction calculators. Trump account was walked with no friction; its picks already ship."
status: ready-for-approval
---

# Content approval plan

## Action chart

| Problem | Solution | Bucket | Target (file or route) | Format | Best medium | Resolved deliverable | SERP verdict | SERP evidence | Reader question | Answer | Answer placement | ID |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| s-corp-tax (14 people, 14 uses). Persona 2026-12-02: freelance consultant, laptop, $150k profit, gets net saving $5,131 and then has nowhere to learn how the election, payroll and Form 1120-S work. Verdict fit, books only (YMYL). Evidence: personas/s-corp-tax.md. lookup: /s-corp-tax/s-corp-reasonable-salary-calculator/ - existing tool route, same reader, books under the result of an existing tool; not a new page. | Render <ToolPicks tool="s-corp-tax"> (site helper, tag soulcircle01-20, rel sponsored nofollow noopener noreferrer, disclosure, data-tool-picks=s-corp-tax) under the result after the answer and before the disclaimer. Ranked types: 1 entity-choice book LLC vs S-Corp vs C-Corp Explained in 100 Pages or Less, Mike Piper (ASIN 1950967182, from amazon_pick.py); 2 small-business tax strategy Tax Savvy (Nolo, existing 1413332315); 3 annual small-business tax guide J.K. Lasser's Small Business Taxes 2027 (1394448961). Tier map: net saving > 0 -> Piper, Tax Savvy, Lasser; no saving -> Piper, Piper contractor taxes (1950967174), Tax Savvy. No price text stored. | update existing body text | /s-corp-tax/s-corp-reasonable-salary-calculator/ | tool monetize | interactive tool | interactive tool | unread | tool-monetize row backed by real usage; no SERP read needed | What should I read next now that the calculator shows my S-corp saving? [persona walkthrough 2026-12-02; usage data; no GSC access] | Two to three current books matched to the result, after the answer and any professional-advice note, never replacing a professional adviser (list). | below the result panel, after the answer | M1 |
| 529-savings-calculator (12 people, 12 uses). Persona 2026-12-02: mother, phone, $300/mo into a 529 gets $116,206 at 18 and a shortfall line when she enters a college cost, but no next step on aid. Verdict fit, books only (YMYL). Evidence: personas/529-savings-calculator.md. lookup: /529-savings-calculator/ - existing tool route, same reader, books under the result of an existing tool; not a new page. | Render <ToolPicks tool="529-savings-calculator"> under the result before the disclaimer. Ranked types: 1 financial-aid/paying-for-college guide Paying for College, 2026, Princeton Review (ASIN 0593518780, from amazon_pick.py); 2 kid money-education book Make Your Kid a Money Genius, Kobliner (1476766819, existing); 3 index-investing book The Bogleheads' Guide to Investing (1119847672, existing). Same three picks at every tier; no price text stored. | update existing body text | /529-savings-calculator/ | tool monetize | interactive tool | interactive tool | unread | tool-monetize row backed by real usage; no SERP read needed | What should I read next to pay for college now that I know my 529 balance? [persona walkthrough 2026-12-02; usage data; no GSC access] | Two to three current books matched to the result, after the answer and any professional-advice note, never replacing a professional adviser (list). | below the result panel, after the answer | M2 |
| estate-planning (10 people, 10 uses). Persona 2026-12-02: father, California, married with minor children, $850k net worth, gets 'Will + POA + healthcare directive' with cost range but no plain-English reading before meeting an attorney. Verdict fit, books only (YMYL), after the existing attorney-advice note. Evidence: personas/estate-planning.md. lookup: /estate-planning/ - existing tool route, same reader, books under the result of an existing tool; not a new page. | Render <ToolPicks tool="estate-planning"> after the estate-tax and attorney notes, picks by recommended plan (all existing Nolo ASINs already in the catalog): simple/moderate will -> Estate Planning Basics (1413333257), Plan Your Estate (1413329810), 8 Ways to Avoid Probate (1413333400); complex will / living trust -> Make Your Own Living Trust (1413330576), Plan Your Estate, 8 Ways to Avoid Probate; living-trust-with-SNT / full estate plan -> Plan Your Estate, The Executor's Guide (1413331742). No price text stored; books are not a substitute for an attorney. | update existing body text | /estate-planning/ | tool monetize | interactive tool | interactive tool | unread | tool-monetize row backed by real usage; no SERP read needed | What should I read before I meet an estate attorney now that I know which plan I need? [persona walkthrough 2026-12-02; usage data; no GSC access] | Two to three current books matched to the result, after the answer and any professional-advice note, never replacing a professional adviser (list). | below the result panel, after the answer | M3 |
| charitable-donation-tax-deduction-calculator (10 people, 10 uses). Persona 2026-12-02: retired couple gives $12,000, gets 'standard deduction wins, $440 saved' and bunching comparison, but nothing about filing it correctly. Verdict fit, books only (YMYL). Evidence: personas/charitable-donation-tax-deduction-calculator.md. lookup: /charitable-donation-tax-deduction-calculator/ - existing tool route, same reader, books under the result of an existing tool; not a new page. | Render <ToolPicks tool="charitable-donation-tax-deduction-calculator"> under the result before the disclaimer. Ranked types: 1 annual filing guide J.K. Lasser's Your Income Tax 2027 (1394461577, existing); 2 plain-English tax basics Taxes Made Simple, Mike Piper (1950967204, existing). Tier map: itemizing wins -> Lasser, Taxes Made Simple; standard deduction wins -> Taxes Made Simple, Lasser. No price text stored. | update existing body text | /charitable-donation-tax-deduction-calculator/ | tool monetize | interactive tool | interactive tool | unread | tool-monetize row backed by real usage; no SERP read needed | What should I read next to file my charitable deduction correctly? [persona walkthrough 2026-12-02; usage data; no GSC access] | Two to three current books matched to the result, after the answer and any professional-advice note, never replacing a professional adviser (list). | below the result panel, after the answer | M4 |

Walked, no friction: trump-account

## Original request and acceptance

Turn real tool usage into monetized next-step reading: add book picks under four calculators without changing any result, URL, title or data-tool root.

- **id:** REQ-1
**description:** Render a data-tool-picks book block under the result of s-corp-tax, 529-savings-calculator, estate-planning and charitable-donation-tax-deduction-calculator with 2-3 book types each, ASINs only from amazon_pick.py or the existing catalog, tag soulcircle01-20.
**acceptance:** Live result shows book picks with the Amazon Associate disclosure after computing; rel sponsored nofollow noopener noreferrer; no stored price; result unchanged.
**actionIds:** - M1
- M2
- M3
- M4

### Presentation — M1

**medium:** interactive tool
**placement:** below the result panel, after the answer
**reason:** Picks follow directly from the computed result and must not delay it.
**readerInputs:** - the calculator's own inputs
**interaction:** **decision:** reuse
**reason:** The existing calculator drives which pick tier shows; no new interaction.
**animation:** **decision:** not-useful
**reason:** Static list under the result.

### Presentation — M2

**medium:** interactive tool
**placement:** below the result panel, after the answer
**reason:** Picks follow directly from the computed result and must not delay it.
**readerInputs:** - the calculator's own inputs
**interaction:** **decision:** reuse
**reason:** The existing calculator drives which pick tier shows; no new interaction.
**animation:** **decision:** not-useful
**reason:** Static list under the result.

### Presentation — M3

**medium:** interactive tool
**placement:** below the result panel, after the answer
**reason:** Picks follow directly from the computed result and must not delay it.
**readerInputs:** - the calculator's own inputs
**interaction:** **decision:** reuse
**reason:** The existing calculator drives which pick tier shows; no new interaction.
**animation:** **decision:** not-useful
**reason:** Static list under the result.

### Presentation — M4

**medium:** interactive tool
**placement:** below the result panel, after the answer
**reason:** Picks follow directly from the computed result and must not delay it.
**readerInputs:** - the calculator's own inputs
**interaction:** **decision:** reuse
**reason:** The existing calculator drives which pick tier shows; no new interaction.
**animation:** **decision:** not-useful
**reason:** Static list under the result.

## Emerging search patterns (clusters)

- None this run: monetization-only rows backed by tracked tool usage.
