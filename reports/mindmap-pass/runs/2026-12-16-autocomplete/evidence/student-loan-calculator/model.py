#!/usr/bin/env python3
"""Amortization model for /student-loan-calculator/. Independent of the TypeScript engine; used to cross-check it.
Formula: payment = P*r/(1-(1+r)^-n), r = annual rate/12. Extra payment applied to principal each month.
Rates: FSA GENERAL-26-33, Direct Loans first disbursed 2026-07-01..2027-06-30 (6.52, 8.07, 9.07)."""
import json, math, os

def pay(P, rate, n):
    r = rate/100/12
    return P/n if r == 0 else P*r/(1-(1+r)**-n)

def run(P, rate, n, extra=0.0):
    r = rate/100/12; p = pay(P, rate, n); bal = P; intr = 0.0; m = 0
    while bal > 0.005 and m < 1200:
        i = bal*r; q = min(p+extra, bal+i); bal -= (q-i); intr += i; m += 1
    return m, intr

out = {"inputs": {"balance": 30000, "years": 10, "rates": {"undergraduate": 6.52, "graduate_unsubsidized": 8.07, "plus": 9.07}, "extra_monthly": 100,
                  "source": "FSA GENERAL-26-33 posted 2026-06-04", "units": "USD and months"}, "scenarios": [], "boundaries": {}}
for name, rate in (("undergraduate", 6.52), ("graduate_unsubsidized", 8.07), ("plus", 9.07)):
    P, n = 30000, 120
    p = pay(P, rate, n); ti = p*n-P
    m, ie = run(P, rate, n, 100)
    out["scenarios"].append({"loan": name, "rate_pct": rate, "monthly_payment": round(p, 2), "total_interest": round(ti, 2), "total_cost": round(p*n, 2),
        "with_100_extra": {"months": m, "total_interest": round(ie, 2), "interest_saved": round(ti-ie, 2), "months_saved": n-m}})
# Boundaries
out["boundaries"]["zero_rate_30000_10y"] = {"payment": round(pay(30000, 0, 120), 2)}
out["boundaries"]["one_month_term_30000_at_6.52"] = {"payment": round(pay(30000, 6.52, 1), 2), "interest": round(pay(30000, 6.52, 1)-30000, 2)}
m, ie = run(1000, 6.52, 12, 5000)
out["boundaries"]["extra_above_balance_1000_at_6.52_12m_extra_5000"] = {"months": m, "interest": round(ie, 2)}
out["counterexample"] = {"case": "Income-driven plan, deferment or capitalized interest",
    "note": "The fixed-term payment is not what the borrower will pay; this model does not run those plans."}
json.dump(out, open(os.path.join(os.path.dirname(__file__), "output.json"), "w"), indent=2)
print(json.dumps(out, indent=2))
