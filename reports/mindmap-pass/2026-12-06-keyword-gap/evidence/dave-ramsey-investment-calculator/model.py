#!/usr/bin/env python3
"""Independent model for /investing/dave-ramsey-investment-calculator/: $500 a month for 30 years, monthly compounding, $0 start.
12% is Ramsey Solutions' stated assumption (their page says ETFs that average 10-12% a year); 10%, 7% and 5% are hypothetical comparison scenarios.
Today's dollars divide by (1 + 3% inflation)^30; the 3% is an illustrative input."""
import json, os
def fv(rate, monthly=500, years=30, start=0):
    i = rate / 1200; n = years * 12
    return start * (1 + i) ** n + monthly * (((1 + i) ** n - 1) / i)
rows = []
for r in (12, 10, 7, 5):
    f = fv(r); rows.append({"returnPct": r, "balance": round(f, 2), "todaysDollars3PctInflation": round(f / 1.03 ** 30, 2), "contributions": 500 * 360, "growth": round(f - 180000, 2)})
res = {"method": "FV = PMT x ((1+i)^n - 1)/i with i = rate/12, n = 360; real value = FV / 1.03^30.", "units": "US dollars", "scenarios": rows,
       "ratio12to7": round(rows[0]["balance"] / rows[2]["balance"], 3), "ratio12to7Real": round(rows[0]["todaysDollars3PctInflation"] / rows[2]["todaysDollars3PctInflation"], 3),
       "shortfallIf12AssumedButEarn7": round(rows[0]["balance"] - rows[2]["balance"], 2),
       "counterexample": "If retirement is a fixed date and you save $500 a month planning on 12% ($1,747,482) but earn 7%, you end 30 years with $609,985, a shortfall of $1,137,496.57."}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f: json.dump(res, f, indent=2)
print(json.dumps(rows), res["ratio12to7"], res["shortfallIf12AssumedButEarn7"])
