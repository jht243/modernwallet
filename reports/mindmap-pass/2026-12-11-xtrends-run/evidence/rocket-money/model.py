#!/usr/bin/env python3
"""Annual-cost scenarios for the Rocket Money settlement box. Prices come only from the existing
page src/data/alternatives.json (checked November 16, 2026); nothing here re-checks a price."""
import json, pathlib
prem_plus_month = 15.00
alts = {"PocketGuard yearly": 74.99, "Monarch yearly": 99.99, "YNAB yearly": 109.00, "Copilot Money yearly": 109.00}
prem_plus_year = round(prem_plus_month * 12, 2)
out = {
  "source": "src/data/alternatives.json rows, checked November 16, 2026 (not rechecked in this run)",
  "scenarios": {
    "free_tier": {"perYear": 0.00, "includes": "subscription, bill and spend tracking; up to two custom category budgets"},
    "premium_plus": {"perMonth": prem_plus_month, "perYear": prem_plus_year,
                     "note": "Premium (cancellation tier) has no public price on the pages checked"},
    "budgeting_only_alternatives": {"perYear": alts, "lowest": min(alts.values()), "highest": max(alts.values())},
  },
  "premiumPlusMinusAlternativePerYear": {k: round(prem_plus_year - v, 2) for k, v in alts.items()},
  "breakEven": {"annualFeeToCover": prem_plus_year,
                "rule": "Premium+ pays for itself only if bills it negotiates or subscriptions it cancels save more than $180 per year."},
  "counterexample": "If the reader mainly wants a budget and can cancel subscriptions without help, a $74.99 to $109 yearly budgeting app costs $71.00 to $105.01 less per year than Premium+; if cancellation or negotiation is the reason to pay, the budgeting apps do not replace it.",
  "settlement": {"totalUsd": 27500000, "refundsUsd": 25000000, "unexplainedRemainderUsd": 2500000,
                 "note": "Source (NC DOJ) does not say what the other $2.5M covers; the page must not state it."}
}
pathlib.Path(__file__).with_name("output.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
print(json.dumps(out, indent=2, sort_keys=True))
