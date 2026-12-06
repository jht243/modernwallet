#!/usr/bin/env python3
"""Independent model for /home-equity-loan-calculator/: $400,000 home, $250,000 mortgage balance, 15-year fixed loan at an illustrative 8%.
Maximum loan = value x CLTV cap - balance. CLTV caps are lender-set; 70/80/85% are scenario assumptions."""
import json, os
def scen(cap, value=400000, bal=250000, rate=8.0, years=15):
    mx = max(0, value * cap / 100 - bal); n = years * 12; i = rate / 1200
    p = mx * i / (1 - (1 + i) ** -n) if mx else 0
    return {"cltvCapPct": cap, "maxLoan": round(mx, 2), "payment": round(p, 2), "totalInterest": round(p * n - mx, 2), "equityLeft": round(value - bal - mx, 2), "cltvAfterPct": round((bal + mx) / value * 100, 2)}
res = {"method": "max = value x cap - balance; level fixed payment; total interest = payment x months - loan.", "units": "US dollars; percent",
       "scenarios": [scen(70), scen(80), scen(85)],
       "counterexample": "At a 70% cap the same home supports only $30,000; and a $330,000 balance leaves no room under an 80% cap, so the maximum is $0."}
res["noRoomExample"] = scen(80, bal=330000)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f: json.dump(res, f, indent=2)
print(json.dumps(res["scenarios"]), res["noRoomExample"])
