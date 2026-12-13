#!/usr/bin/env python3
"""Mortgage payment with a state property tax default (A2). Same formula as src/lib/mortgage-by-state.ts.
Rates: Tax Foundation 2024 ACS effective property tax rates (saved capture in research/sources). Insurance is a reader-entered
placeholder ($1,500 a year, matching the existing PITI page example), PMI and HOA are zero. Deterministic."""
import json, os

RATES = {"ohio": 1.36, "texas": 1.40, "florida": 0.78, "colorado": 0.50, "california": 0.70, "arizona": 0.48,
         "wisconsin": 1.32, "oregon": 0.81, "new-jersey": 1.88, "pennsylvania": 1.26, "new-york": 1.30,
         "illinois": 1.88, "north-carolina": 0.66, "minnesota": 1.00, "arkansas": 0.56, "indiana": 0.76,
         "kentucky": 0.74, "massachusetts": 1.00, "connecticut": 1.54}

def pi(principal, rate_pct, months):
    r = rate_pct / 100 / 12
    f = (1 + r) ** months
    return principal * r * f / (f - 1)

def pay(price, down_pct, rate_pct, years, tax_pct, ins_annual=1500, pmi=0, hoa=0):
    loan = price * (1 - down_pct / 100)
    p = pi(loan, rate_pct, years * 12)
    tax = price * tax_pct / 100 / 12
    ins = ins_annual / 12
    return {"homePrice": price, "loan": round(loan, 2), "principalAndInterest": round(p, 2),
            "propertyTaxMonthly": round(tax, 2), "insuranceMonthly": round(ins, 2),
            "total": round(p + tax + ins + pmi + hoa, 2)}

RATE, YEARS, DOWN = 6.75, 30, 20
out = {
    "units": "USD per month",
    "assumptions": {"downPaymentPct": DOWN, "interestRatePct": RATE, "termYears": YEARS, "insuranceAnnual": 1500, "pmiMonthly": 0, "hoaMonthly": 0,
                    "note": "Rate, term, insurance and down payment are reader-adjustable examples. Rates are state averages, not tax bills."},
    "stateRatesPct": RATES,
    "states": {s: {"ratePct": r, "prices": {str(p): pay(p, DOWN, RATE, YEARS, r) for p in (300000, 400000, 500000)}} for s, r in RATES.items()},
}
# counterexample: county rate that differs from the state average
out["counterexample"] = {
    "description": "Texas $400,000 home: state average 1.40% versus a county bill at 2.00% (an assumed what-if, not a published county rate).",
    "state": pay(400000, DOWN, RATE, YEARS, 1.40),
    "county": pay(400000, DOWN, RATE, YEARS, 2.00),
    "monthlyDifference": round(pay(400000, DOWN, RATE, YEARS, 2.00)["total"] - pay(400000, DOWN, RATE, YEARS, 1.40)["total"], 2),
}
# spread: highest versus lowest state at the same price
t = {s: v["prices"]["400000"]["propertyTaxMonthly"] for s, v in out["states"].items()}
out["spread400k"] = {"highest": max(t, key=t.get), "highestMonthly": max(t.values()), "lowest": min(t, key=t.get), "lowestMonthly": min(t.values()),
                     "monthlyGap": round(max(t.values()) - min(t.values()), 2)}
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json")
json.dump(out, open(path, "w"), indent=2)
