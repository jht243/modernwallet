#!/usr/bin/env python3
"""Independent model for /mortgage/compare-mortgage-offers-calculator/: three illustrative offers on a $300,000 30-year loan.
Cost at horizon = upfront (points + fees - credit) + interest paid in the months kept. Break-even = upfront difference / payment difference."""
import json, os
def pmt(a, r, n):
    i = r / 1200; return a * i / (1 - (1 + i) ** -n)
def run(label, r, pts, fees, cred, years, a=300000, n=360):
    p = pmt(a, r, n); i = r / 1200; b = a; it = 0
    for _ in range(years * 12):
        x = b * i; it += x; b = b + x - p
    up = a * pts / 100 + fees - cred
    return {"offer": label, "ratePct": r, "points": pts, "fees": fees, "credit": cred, "payment": round(p, 2), "upfront": round(up, 2), "horizonYears": years, "interestPaid": round(it, 2), "costAtHorizon": round(up + it, 2)}
offers = [("A", 6.5, 0, 3000, 0), ("B", 6.0, 1, 3000, 0), ("C", 6.75, 0, 3000, 2000)]
res = {"method": "Standard amortization; cost = upfront cash + interest paid over the horizon. Rates, points, fees and credits are illustrative scenario inputs, not market offers.",
       "units": "US dollars; months; years",
       "byHorizon": {str(h): [run(o[0], *o[1:], h) for o in offers] for h in (2, 5, 10)}}
pa, pb = pmt(300000, 6.5, 360), pmt(300000, 6.0, 360)
res["breakEvenAvsB"] = {"extraUpfrontB": 3000, "paymentSavingB": round(pa - pb, 2), "months": round(3000 / (pa - pb), 2), "monthRoundedUp": int(-(-3000 // (pa - pb)))}
res["counterexample"] = "If you may sell or refinance within about 31 months, paying the 1 point (Offer B) does not pay back; Offer C, with the lowest upfront cost, is cheapest at 2 years."
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f: json.dump(res, f, indent=2)
print(json.dumps(res["breakEvenAvsB"]), [(k, min(v, key=lambda x: x["costAtHorizon"])["offer"]) for k, v in res["byHorizon"].items()])
