"""Deterministic simple vs compound interest model. Run: python3 model.py > output.json"""
import json
P = 10000.0
out = {"assumptions": {"principal_usd": P, "rate_pct": 5.0, "years": 10, "note": "Illustrative nominal rate, not an offer. Compounded values use (1 + r/n)^(n*t)."}}
def comp(p, r, n, t): return p * (1 + r / n) ** (n * t)
sc = {}
for label, n in (("annual", 1), ("monthly", 12)):
    sc[label] = {"ending_balance_usd": round(comp(P, 0.05, n, 10), 2), "interest_usd": round(comp(P, 0.05, n, 10) - P, 2)}
sc["simple"] = {"ending_balance_usd": P + P * 0.05 * 10, "interest_usd": P * 0.05 * 10}
out["saver_5pct_10yr"] = sc
out["compounding_edge_usd"] = {"annual_vs_simple": round(sc["annual"]["interest_usd"] - sc["simple"]["interest_usd"], 2), "monthly_vs_simple": round(sc["monthly"]["interest_usd"] - sc["simple"]["interest_usd"], 2)}
out["horizon_30yr_5pct"] = {"simple_interest_usd": P * 0.05 * 30, "annual_compound_interest_usd": round(comp(P, 0.05, 1, 30) - P, 2)}
out["borrower_card_24pct_12mo"] = {"simple_on_principal_usd": P * 0.24, "monthly_compounding_interest_usd": round(comp(P, 0.24, 12, 1) - P, 2),
    "extra_cost_usd": round(comp(P, 0.24, 12, 1) - P - P * 0.24, 2)}
out["short_horizon_counterexample"] = {"one_year_5pct_simple_usd": P * 0.05, "one_year_5pct_annual_compound_usd": round(comp(P, 0.05, 1, 1) - P, 2),
    "difference_usd": round(comp(P, 0.05, 1, 1) - P - P * 0.05, 2), "note": "With annual compounding the two methods are equal for the first year."}
out["faq_figures"] = {"8pct_10000_1yr_annual_usd": round(comp(P, 0.08, 1, 1) - P, 2), "8pct_10000_2yr_annual_usd": round(comp(P, 0.08, 1, 2) - P, 2),
    "5000_2yr_12pct_annual_compound_interest_usd": round(comp(5000, 0.12, 1, 2) - 5000, 2), "5000_2yr_12pct_simple_interest_usd": 5000 * 0.12 * 2,
    "5000_2yr_9pct_simple_usd": 5000 * 0.09 * 2, "5000_2yr_9pct_compound_usd": round(comp(5000, 0.09, 1, 2) - 5000, 2),
    "5000_2yr_9pct_difference_usd": round(comp(5000, 0.09, 1, 2) - 5000 - 5000 * 0.09 * 2, 2)}
print(json.dumps(out, indent=2))
