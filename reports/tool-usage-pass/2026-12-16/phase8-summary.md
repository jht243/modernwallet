# Phase 8 summary — tool-usage pass 2026-12-16 (themodernwallet.com)

Duplicate check: passed -- 3 new-page rows checked, 0 matched an existing page

- Tool fixes shipped: /mortgage/ (PMI basis note, FAQ corrected to CFPB 80%/78% rules), /budget/ (example-amounts line), /tax-resolution/ (skip-to-calculator link, this route only).
- Monetization shipped (books only, existing ToolPicks catalog): /mortgage/ (picks now render on the main page), /budget/, /stock-capital-gains-tax-calculator/ (third book).
- New tools built (cap 3): /mortgage/pmi-calculator/, /real-estate/1031-exchange-calculator/, /auto-loan/lease-vs-buy-calculator/. Modeled scenarios, labelled as internal calculation, never "tested".
- Inbound links: CROSS_LINKS for mortgage, real-estate and auto-loan, the PMI note, 1031 link in the rental sale panel, lease link in the auto-loan tool.
- Walked, no friction: real-estate, social-security-taxable-benefits-calculator, auto-loan, cancel-subscription-planner, trump-account, self-employment-tax.
- Dropped as already covered: closing-cost calculator, savings-goal calculator. Next in line: depreciation recapture calculator (spec exists).
- Link-source guides without 5-signal compliance were left unedited (CR-2).
- Audit: round 1 FAIL on 4 routes, rework, round 2 PASS on all; 10 routes PASS round 1.
- Note: ASINs reused from the existing BOOKS catalog (amazon_pick api:false this run).
- Note: page prose came from the Gemini fallback (Anthropic credit exhausted).
