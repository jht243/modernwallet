#!/usr/bin/env python3
"""Independent USDA guaranteed-loan payment model for /mortgage/usda-loan-calculator/.
Fees: FY2027 upfront 1.00%, annual 0.35% (USDA RD bulletin 2026-09-16); 7 CFR 3555.107(g),(h) caps 3.5% and 0.5%.
Annual fee approximated on the average of the 12 monthly scheduled balances in each loan year (USDA handbook method not captured)."""
import json, os

def scen(price, down, rate, years, up_pct, ann_pct, add_up, tax=0.0, ins=0.0):
    base = price - down
    up = base * up_pct / 100
    loan = base + up if add_up else base
    n = years * 12; i = rate / 1200
    pi = loan / n if i == 0 else loan * i / (1 - (1 + i) ** -n)
    bal = loan; rows = []
    for y in range(1, years + 1):
        s = 0
        for _ in range(12):
            s += bal; bal = bal * (1 + i) - pi
        avg = s / 12
        rows.append((y, avg, avg * ann_pct / 100, avg * ann_pct / 100 / 12))
    ti = (tax + ins) / 12
    return {"price": price, "down": down, "ratePct": rate, "termYears": years, "upfrontPct": up_pct, "annualPct": ann_pct, "upfrontAddedToLoan": add_up,
            "baseLoan": round(base, 2), "upfrontFee": round(up, 2), "loanAmount": round(loan, 2), "principalAndInterest": round(pi, 2),
            "year1AvgBalance": round(rows[0][1], 2), "year1AnnualFee": round(rows[0][2], 2), "year1MonthlyFee": round(rows[0][3], 2),
            "year15MonthlyFee": round(rows[14][3], 2) if years >= 15 else None,
            "lastYearMonthlyFee": round(rows[-1][3], 2), "year1Payment": round(pi + rows[0][3] + ti, 2), "lastYearPayment": round(pi + rows[-1][3] + ti, 2),
            "totalAnnualFees": round(sum(r[2] for r in rows), 2), "monthlyTaxIns": round(ti, 2)}

res = {
    "method": "P&I by standard amortization; annual fee = annual fee % x mean of the 12 monthly scheduled balances in the loan year, charged 1/12 monthly. Rate 6.5% and tax/insurance are illustrative reader-style inputs, not market data.",
    "units": "US dollars per month; percent",
    "scenarios": [
        scen(250000, 0, 6.5, 30, 1.00, 0.35, False, 3000, 1200),
        scen(250000, 0, 6.5, 30, 1.00, 0.35, True, 3000, 1200),
        scen(250000, 0, 6.5, 30, 1.00, 0.50, False, 3000, 1200),
    ],
    "firstYearFlatApproximation": round(250000 * 0.35 / 100 / 12, 2),
    "note": "Flat 0.35% of the starting $250,000 balance is $72.92 a month, the first-year approximation; the scheduled-balance method lowers it each year.",
}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f:
    json.dump(res, f, indent=2)
print(json.dumps(res, indent=1))
