#!/usr/bin/env python3
"""Annual cost of access to Claude Personal Finance, by scenario.

Inputs are USD list prices from https://claude.com/pricing (checked 2026-12-04):
Pro $20/month billed monthly, $200 up front billed annually; Max $100/month; Ultra $200/month.
Personal Finance itself is not priced separately (support.claude.com article 18185620 lists
it as a beta on Pro, Max and Ultra). A reader already on one of those plans pays $0 extra.
Usage:  model.py OUTPUT_JSON
"""
import json, sys

PRICES = {
    "pro_monthly": 20.0,   # USD per month, billed monthly
    "pro_annual_upfront": 200.0,  # USD per year, billed annually ($17/month shown on pricing page)
    "max_monthly": 100.0,
    "ultra_monthly": 200.0,
}
MONTHS = 12

def r(x):
    return round(x, 2)

scenarios = [
    {"id": "already-subscribed", "label": "Already pays for Pro, Max or Ultra", "annual_cost_of_access": 0.0,
     "note": "Marginal cost is $0; the decision rests on privacy, not price."},
    {"id": "new-pro-monthly", "label": "New Pro subscriber, billed monthly",
     "annual_cost_of_access": PRICES["pro_monthly"] * MONTHS},
    {"id": "new-pro-annual", "label": "New Pro subscriber, billed annually",
     "annual_cost_of_access": PRICES["pro_annual_upfront"]},
    {"id": "new-max", "label": "New Max subscriber, billed monthly",
     "annual_cost_of_access": PRICES["max_monthly"] * MONTHS},
    {"id": "new-ultra", "label": "New Ultra subscriber, billed monthly",
     "annual_cost_of_access": PRICES["ultra_monthly"] * MONTHS},
    {"id": "free-manual-budget", "label": "Free manual budget (no subscription)", "annual_cost_of_access": 0.0,
     "note": "Zero-based budget calculator on this site; reader enters figures by hand."},
]
for s in scenarios:
    s["annual_cost_of_access"] = r(s["annual_cost_of_access"])
    s["monthly_equivalent"] = r(s["annual_cost_of_access"] / MONTHS)

out = {
    "inputs": PRICES,
    "months": MONTHS,
    "scenarios": scenarios,
    "derived": {
        "pro_annual_saving_vs_monthly": r(PRICES["pro_monthly"] * MONTHS - PRICES["pro_annual_upfront"]),
        "max_extra_over_pro_monthly_per_year": r((PRICES["max_monthly"] - PRICES["pro_monthly"]) * MONTHS),
        "ultra_extra_over_pro_monthly_per_year": r((PRICES["ultra_monthly"] - PRICES["pro_monthly"]) * MONTHS),
    },
    "counterexample": "A reader already on Pro, Max or Ultra has $0 marginal cost, so price never argues against connecting; the walk-away reasons are privacy tolerance, a non-US bank, or casual sharing of chat links and artifacts.",
}
with open(sys.argv[1], "w") as f:
    json.dump(out, f, indent=2, sort_keys=True)
    f.write("\n")
