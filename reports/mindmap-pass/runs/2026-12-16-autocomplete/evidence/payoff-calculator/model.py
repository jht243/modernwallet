#!/usr/bin/env python3
"""Mortgage payoff model for /mortgage/payoff-calculator/ (A4). Assumptions are explicit and shown on the page.
Loan: $300,000, 6.5%, 30 years, level monthly P&I. Scenarios: base, +$200/month principal, one $10,000 lump sum
at the first payment, biweekly (half the monthly payment every 14 days, 26 payments a year, interest accrued at rate/26
per period; an approximation of a servicer's biweekly program). Payoff-amount example: simple daily interest, 365-day year."""
import json, os
P, RATE, N = 300000.0, 6.5, 360
def pay(P, rate, n):
    r = rate/100/12; return P*r/(1-(1+r)**-n)
M = pay(P, RATE, N)
def monthly(extra=0.0, lump=0.0):
    r = RATE/100/12; bal = P-lump; i_tot = 0.0; m = 0
    while bal > 0.005 and m < 1000:
        i = bal*r; q = min(M+extra, bal+i); bal -= q-i; i_tot += i; m += 1
    return m, i_tot
def biweekly():
    r = RATE/100/26; half = M/2; bal = P; i_tot = 0.0; k = 0
    while bal > 0.005 and k < 2000:
        i = bal*r; q = min(half, bal+i); bal -= q-i; i_tot += i; k += 1
    return k, i_tot
bm, bi = monthly()
out = {"inputs": {"balance": P, "rate_pct": RATE, "term_months": N, "units": "USD, months, years"}, "monthly_payment": round(M, 2), "scenarios": []}
def row(name, months, interest, extra_note):
    out["scenarios"].append({"scenario": name, "months": months, "years": round(months/12, 2), "months_saved": N-months if months else None,
        "total_interest": round(interest, 2), "interest_saved": round(bi-interest, 2), "note": extra_note})
row("base (scheduled)", bm, bi, "no extra")
m, i = monthly(extra=200); row("extra $200 a month", m, i, "applied to principal each month")
m, i = monthly(lump=10000); row("one $10,000 lump sum at the first payment", m, i, "applied to principal before month 1")
k, i = biweekly(); row("biweekly half payments", round(k/26*12), i, f"{k} half payments; ~{k/26:.2f} years")
# payoff amount vs statement balance: balance after 60 payments, per diem
r = RATE/100/12; bal = P
for _ in range(60): bal -= M-bal*r
per_diem = bal*RATE/100/365
out["payoff_example"] = {"principal_after_60_payments": round(bal, 2), "per_diem_interest": round(per_diem, 2),
    "days_of_interest": 20, "interest_accrued_20_days": round(per_diem*20, 2), "payoff_before_fees": round(bal+per_diem*20, 2),
    "assumption": "simple daily interest on the unpaid principal, 365-day year; fees and escrow not included"}
out["boundaries"] = {"zero_extra_equals_base": monthly(0)[0] == bm, "extra_above_balance_months": monthly(extra=400000)[0]}
out["counterexample"] = {"case": "Mortgage with a prepayment penalty, an interest-bearing recast need, or a servicer that holds extra money unapplied",
    "note": "Extra payments save the modeled interest only if applied to principal; high-rate debt or an unfunded emergency fund can beat prepaying."}
json.dump(out, open(os.path.join(os.path.dirname(__file__), "output.json"), "w"), indent=2)
print(json.dumps(out, indent=1))
