"""Deterministic RSU vs stock option model. Inputs listed in output.json. Run: python3 model.py > output.json"""
import json
UNITS = 1000          # RSUs vs options, equal unit counts
STRIKE = 40.0         # option exercise price per share (illustrative)
RATE = 0.22           # illustrative ordinary-income rate, not a prediction
out = {"assumptions": {"units": UNITS, "strike_usd": STRIKE, "ordinary_rate_pct": 22,
        "note": "Illustrative. RSU and NSO income taxed as wages at vest/exercise; federal income tax only; no withholding, FICA, state tax or AMT; options exercised when shares are valued at the stated price."}}
sc = {}
for price in (30.0, 50.0, 100.0):
    rsu_value = UNITS * price
    rsu_tax = rsu_value * RATE
    spread = max(0.0, price - STRIKE) * UNITS
    opt_tax = spread * RATE
    sc[f"price_{int(price)}"] = {
        "share_price_usd": price,
        "rsu_value_at_vest_usd": rsu_value,
        "rsu_wage_income_usd": rsu_value,
        "rsu_tax_at_22pct_usd": round(rsu_tax, 2),
        "rsu_after_tax_value_usd": round(rsu_value - rsu_tax, 2),
        "option_spread_usd": spread,
        "option_cash_to_exercise_usd": UNITS * STRIKE,
        "nso_wage_income_at_exercise_usd": spread,
        "nso_tax_at_22pct_usd": round(opt_tax, 2),
        "nso_after_tax_gain_usd": round(spread - opt_tax, 2),
    }
out["scenarios"] = sc
out["breakeven_option_multiple"] = {f"price_{int(p)}": round(p / (p - STRIKE), 2) for p in (50.0, 100.0)}
out["breakeven_note"] = "Options match RSU value at equal tax rate only when the grant has price/(price-strike) times as many units as the RSU grant."
out["hook"] = {"rsu_value_at_50_usd": 50000.0, "option_spread_at_50_usd": 10000.0}
print(json.dumps(out, indent=2))
