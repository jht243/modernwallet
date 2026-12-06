#!/usr/bin/env python3
"""Independent model for /mortgage/50-year-mortgage-calculator/: $400,000 at an illustrative 6.5% for 15/30/40/50 years, principal and interest only.
Qualified mortgage term limit: 12 CFR 1026.43(e)(2)(ii) 'loan term does not exceed 30 years'."""
import json, os
a = 400000; r = 6.5; i = r / 1200
def row(y):
    n = y * 12; p = a * i / (1 - (1 + i) ** -n); return {"years": y, "payment": round(p, 2), "totalInterest": round(p * n - a, 2), "totalPaid": round(p * n, 2)}
rows = [row(y) for y in (15, 30, 40, 50)]
b = rows[1]; f = rows[3]
res = {"method": "Level payment = L i /(1-(1+i)^-n); total interest = payment x n - L. Same rate for every term (real rates differ by term).", "units": "US dollars per month; US dollars",
       "scenarios": rows, "payment50vs30Pct": round((f["payment"] / b["payment"] - 1) * 100, 2), "interest50vs30Pct": round((f["totalInterest"] / b["totalInterest"] - 1) * 100, 2),
       "extraInterest50vs30": round(f["totalInterest"] - b["totalInterest"], 2), "monthlySaving50vs30": round(b["payment"] - f["payment"], 2),
       "counterexample": "A 50-year term saves about $273 a month against 30 years but costs about $442,743 more in interest; a lower-priced home or larger down payment cuts the payment without that cost."}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f2: json.dump(res, f2, indent=2)
print(rows, res["payment50vs30Pct"], res["interest50vs30Pct"], res["extraInterest50vs30"], res["monthlySaving50vs30"])
