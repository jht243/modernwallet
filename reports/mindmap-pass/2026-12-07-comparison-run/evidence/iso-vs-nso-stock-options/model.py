"""Deterministic ISO vs NSO model. Inputs in output.json. Run: python3 model.py > output.json"""
import json
UNITS, STRIKE, FMV_EX, SALE = 1000, 10.0, 40.0, 55.0
spread = (FMV_EX - STRIKE) * UNITS            # 30,000
total_gain = (SALE - STRIKE) * UNITS          # 45,000 (sale at 55)
out = {"assumptions": {"units": UNITS, "strike_usd": STRIKE, "fmv_at_exercise_usd": FMV_EX, "later_sale_price_usd": SALE,
       "ordinary_rates_pct": [22, 24],
       "note": "Illustrative. Ordinary income taxed at 22% or 24% for comparison only; capital gains tax not computed; AMT adjustment shown but AMT tax not computed; federal only."}}
def ord_tax(x): return {"at_22pct_usd": round(x * 0.22, 2), "at_24pct_usd": round(x * 0.24, 2)}
out["spread_at_exercise_usd"] = spread
out["scenario_nso_exercise_then_sell"] = {"wage_income_at_exercise_usd": spread, "ordinary_tax_on_that_income": ord_tax(spread),
    "later_capital_gain_usd": (SALE - FMV_EX) * UNITS, "basis_after_wages_usd": FMV_EX}
out["scenario_iso_qualifying_sale"] = {"regular_tax_income_at_exercise_usd": 0, "ordinary_income_usd": 0,
    "capital_gain_usd": total_gain, "ordinary_tax": ord_tax(0), "amt_adjustment_at_exercise_usd": spread,
    "holding_rule": "sell after the later of 1 year from transfer to you or 2 years from grant"}
out["scenario_iso_disqualifying_sale"] = {"ordinary_income_usd": spread, "ordinary_tax_on_that_income": ord_tax(spread),
    "capital_gain_usd": total_gain - spread}
out["ordinary_income_avoided_by_qualifying_iso_usd"] = spread
out["ordinary_tax_avoided_by_qualifying_iso"] = ord_tax(spread)
print(json.dumps(out, indent=2))
