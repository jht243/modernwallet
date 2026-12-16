#!/usr/bin/env python3
"""APY model for /apy-calculator/. Reg DD Appendix A (12 CFR 1030): APY = 100[(1+Interest/Principal)^(365/Days)-1].
For a stated rate r compounded n times a year the equivalent form is (1+r/n)^n - 1; daily uses n = 365 (365-day year)."""
import json, os

def apy(r, n): return ((1+r/100/n)**n-1)*100
def rate(a, n): return n*((1+a/100)**(1/n)-1)*100

out = {"inputs": {"balance": 10000, "stated_rate_pct": 4.0, "units": "percent and USD", "year_basis_days": 365,
                  "source": "eCFR 12 CFR part 1030 Appendix A, retrieved 2026-12-16"}, "scenarios": [], "paa": {}, "reverse": {}, "boundaries": {}}
for name, n in (("daily", 365), ("monthly", 12), ("annual", 1)):
    a = apy(4.0, n)
    out["scenarios"].append({"compounding": name, "n": n, "apy_pct": round(a, 4), "first_year_dollars_on_10000": round(10000*a/100, 2)})
# Extra schedules for the table context
for name, n in (("quarterly", 4), ("semiannual", 2)):
    a = apy(4.0, n); out["scenarios"].append({"compounding": name, "n": n, "apy_pct": round(a, 4), "first_year_dollars_on_10000": round(10000*a/100, 2)})
# Reg DD interest form check: 365 days, $10,000, daily compounding at 4% -> interest after 365 days
p = 10000.0; bal = p
for _ in range(365): bal *= 1+0.04/365
out["reg_dd_check"] = {"interest_365_days_daily": round(bal-p, 2), "apy_from_interest_form_pct": round(((1+(bal-p)/p)**(365/365)-1)*100, 4)}
out["paa"]["5pct_apy_on_1000_first_year"] = round(1000*0.05, 2)
out["paa"]["4pct_apy_on_5000_first_year"] = round(5000*0.04, 2)
out["paa"]["5pct_rate_daily_on_1000_first_year"] = round(1000*apy(5.0, 365)/100, 2)
out["paa"]["4pct_rate_daily_on_5000_first_year"] = round(5000*apy(4.0, 365)/100, 2)
out["reverse"]["apy_4.08_daily_nominal_rate_pct"] = round(rate(4.08, 365), 4)
out["reverse"]["apy_4.00_monthly_nominal_rate_pct"] = round(rate(4.0, 12), 4)
# deposits: 10,000 start, 200/month, 4.08% APY (effective monthly), 5 years, deposit at end of month
rm = (1+0.0408)**(1/12)-1; bal = 10000.0; ti = 0.0
for _ in range(60):
    i = bal*rm; ti += i; bal += i+200
out["deposits_case"] = {"start": 10000, "monthly": 200, "apy_pct": 4.08, "years": 5, "end_balance": round(bal, 2), "interest": round(ti, 2)}
out["boundaries"]["zero_rate"] = {"apy_pct": apy(0, 365), "earnings_on_10000": 0.0}
out["boundaries"]["very_high_rate_50pct_daily"] = {"apy_pct": round(apy(50, 365), 4)}
out["boundaries"]["zero_deposits_schedule_matches_apy"] = {"first_year": round(10000*((1+0.0408)-1), 2)}
out["counterexample"] = {"case": "Promotional, tiered or variable rate", "note": "APY from today's rate overstates future earnings when the rate drops or applies only to part of the balance."}
json.dump(out, open(os.path.join(os.path.dirname(__file__), "output.json"), "w"), indent=2)
print(json.dumps(out, indent=2))
