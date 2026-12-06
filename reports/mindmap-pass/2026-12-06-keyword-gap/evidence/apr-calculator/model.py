#!/usr/bin/env python3
"""Independent APR model for /apr-calculator/ (Regulation Z Appendix J actuarial method, monthly unit-period).
Inputs are the explicit scenario table below; no network. Writes output.json beside this file."""
import json, os

def pmt(a, r_pct, n):
    i = r_pct / 1200.0
    return a / n if i == 0 else a * i / (1 - (1 + i) ** -n)

def pv(P, i, n):
    return P * n if i == 0 else P * (1 - (1 + i) ** -n) / i

def solve(f, target, hi=5.0):
    lo = 0.0
    for _ in range(300):
        mid = (lo + hi) / 2
        if f(mid) > target: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def scenario(amount, rate, n, fees, hold=None):
    P = pmt(amount, rate, n)
    fin = amount - fees
    apr = solve(lambda i: pv(P, i, n), fin) * 1200
    out = {"amount": amount, "noteRatePct": rate, "termMonths": n, "fees": fees,
           "payment": round(P, 2), "amountFinanced": fin, "aprPct": round(apr, 4),
           "aprMinusRatePts": round(apr - rate, 4),
           "totalInterest": round(P * n - amount, 2), "financeCharge": round(P * n - amount + fees, 2)}
    if hold:
        i = rate / 1200.0
        b = amount
        for _ in range(hold): b = b * (1 + i) - P
        eff = solve(lambda j: pv(P, j, hold) + b / (1 + j) ** hold, fin) * 1200
        out["holdMonths"] = hold
        out["payoffBalance"] = round(b, 2)
        out["effectiveRateIfRepaidPct"] = round(eff, 4)
    return out

res = {
    "method": "APR = 12 x monthly rate i solving amountFinanced = sum P/(1+i)^t over n level payments (12 CFR 1026 App J (b)(1), (b)(8)); effective-rate-if-repaid-early is our own sensitivity measure, not an APR.",
    "units": "percent per year; US dollars",
    "scenarios": [
        scenario(10000, 6, 36, 0),
        scenario(10000, 6, 36, 300),
        scenario(10000, 6, 36, 600),
    ],
    "earlyRepayCounterexample": [scenario(10000, 6, 36, 300, 12), scenario(10000, 6, 36, 300, 24)],
    "termMismatch": [scenario(10000, 6, 36, 300), scenario(10000, 6, 60, 300)],
}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f:
    json.dump(res, f, indent=2)
print(json.dumps(res, indent=2))
