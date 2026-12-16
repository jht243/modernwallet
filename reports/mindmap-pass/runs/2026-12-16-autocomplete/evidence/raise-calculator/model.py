#!/usr/bin/env python3
"""Raise model for /salary-calculator/raise-calculator/. new pay = pay*(1+raise%) (percent) or pay+dollars.
Real change = (1+raise)/(1+inflation)-1. CPI-U 12 months ending Nov 2026 = 3.7% (BLS cpi.nr0); ECI wages and salaries 3.1%
for the 12 months ending Sept 2026 (BLS eci.nr0). Gross pay only."""
import json, os
CPI = 3.7; ECI = 3.1
def real(raise_pct): return ((1+raise_pct/100)/(1+CPI/100)-1)*100
out = {"inputs": {"salary": 60000, "cpi_pct": CPI, "eci_wages_pct": ECI, "pay_periods": 26, "units": "USD, percent"}, "scenarios": [], "other": {}, "boundaries": {}}
for pct in (3, 5, 10):
    new = 60000*(1+pct/100)
    out["scenarios"].append({"raise_pct": pct, "new_salary": round(new, 2), "annual_gain": round(new-60000, 2),
        "biweekly_gain": round((new-60000)/26, 2), "real_change_pct_vs_cpi": round(real(pct), 4)})
out["other"]["hourly_18_at_4pct"] = {"new_hourly": round(18*1.04, 4), "annual_gain_2080h": round(18*0.04*2080, 2)}
out["other"]["five_year_3pct_on_60000"] = [round(60000*1.03**k, 2) for k in range(0, 6)]
out["other"]["five_year_3pct_real_series_vs_cpi"] = [{"year": k, "nominal": round(60000*1.03**k, 2), "gain": round(60000*1.03**k-60000, 2), "real_today_dollars": round(60000*1.03**k/(1+CPI/100)**k, 2)} for k in range(0, 6)]
out["other"]["five_year_3pct_real_vs_cpi_year5"] = round(60000*1.03**5/(1+CPI/100)**5, 2)
out["other"]["raise_matching_cpi_pct"] = CPI
out["other"]["raise_needed_to_match_eci_pct"] = ECI
out["boundaries"]["zero_raise"] = {"new": 60000.0, "real_change_pct": round(real(0), 4)}
out["boundaries"]["pay_cut_5pct"] = {"new": 57000.0, "annual_gain": -3000.0, "real_change_pct": round(real(-5), 4)}
out["boundaries"]["dollar_raise_2000"] = {"new": 62000.0, "raise_pct": round(2000/60000*100, 4), "real_change_pct": round(real(2000/60000*100), 4)}
out["counterexample"] = {"case": "Personal costs rising faster than CPI (rent, childcare)", "note": "A raise that beats CPI can still lose to your own cost increases."}
json.dump(out, open(os.path.join(os.path.dirname(__file__), "output.json"), "w"), indent=2)
print(json.dumps(out, indent=2))
