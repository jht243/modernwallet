#!/usr/bin/env python3
"""Independent model for /property-tax-calculator/. Formula: bill = (market value x assessment ratio - exemptions) x rate (NY Tax Dept formula; rate = per $1,000 of taxable assessment).
All values and rates are illustrative reader-style inputs; no real jurisdiction's rate is stored."""
import json, os
def bill(mv, ratio, ex, rate_frac):
    taxable = max(0, mv * ratio / 100 - ex); return {"marketValue": mv, "assessmentRatioPct": ratio, "exemptions": ex, "taxable": round(taxable, 2), "rateFractionPct": round(rate_frac * 100, 4), "annualBill": round(taxable * rate_frac, 2), "monthlyEscrow": round(taxable * rate_frac / 12, 2)}
res = {"method": "taxable = market value x ratio - exemptions; bill = taxable x rate; 1 mill = $1 per $1,000 = 0.1%.", "units": "US dollars per year",
       "scenarios": [bill(300000, 100, 50000, 0.011), bill(300000, 100, 0, 0.011), bill(300000, 50, 25000, 0.022)],
       "nyExample": {"taxable": 150000, "ratePerThousand": 50, "bill": 150000 * 50 / 1000},
       "growth": [round(2750 * 1.03 ** k, 2) for k in range(5)],
       "counterexample": "If your tax bill shows a different assessed value or additional levies, the formula omits them; compare the estimate with the bill before relying on it. An appeal only makes sense if assessed value exceeds market value."}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f: json.dump(res, f, indent=2)
print([s["annualBill"] for s in res["scenarios"]], res["growth"])
