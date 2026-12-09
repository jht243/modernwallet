#!/usr/bin/env python3
"""HSA 3-scenario model (calculated). Mirrors src/lib/hsa.ts. Run from repo root: python3 <this file>."""
import json, pathlib
LIMIT = {"self": 4400, "family": 8750}; CATCH = 1000; FICA = 0.0765; GAINS = 0.15
def fv(c, r, n): return c * n if r == 0 else c * ((1 + r) ** n - 1) / r * (1 + r)
def run(name, cov, age55, contrib, fed, state, payroll, ret, years):
    lim = LIMIT[cov] + (CATCH if age55 else 0); c = min(contrib, lim)
    sav = c * (fed + state + (FICA if payroll else 0)); bal = fv(c, ret, years)
    net = c - sav; tg = fv(net, ret, years); gain = max(0, tg - net * years)
    return dict(name=name, coverage=cov, age55=age55, contribution=c, fedBracket=fed, stateRate=state, payroll=payroll, returnRate=ret, years=years,
                limit=lim, yearSaving=round(sav, 2), savingRate=round(sav / c, 4), totalSaving=round(sav * years, 2), hsaBalance=round(bal, 2),
                netCostPerYear=round(net, 2), taxableAfterTax=round(tg - gain * GAINS, 2), mixBalance=round(fv(c / 2, ret, years), 2),
                hsaMinusTaxable=round(bal - (tg - gain * GAINS), 2))
out = {"assumptions": {"limits2026": LIMIT, "catchUp55": CATCH, "fica": FICA, "taxableGainsRate": GAINS, "timing": "contribution at start of each year, annual compounding", "withdrawals": "none (invest scenario)"},
       "scenarios": [
         run("A self-only max, 22% bracket, payroll, no state tax", "self", False, 4400, .22, 0, True, .07, 20),
         run("B family max, 24% bracket, 5% state, payroll", "family", False, 8750, .24, .05, True, .07, 20),
         run("C self-only max, 22% bracket, direct deposit (no FICA saving)", "self", False, 4400, .22, 0, False, .07, 20)],
       "counterexamples": [
         run("D 0% return, payroll 22%: saving only if medical costs are real", "self", False, 4400, .22, 0, True, 0, 20)],
       "spendPerContribution": {"selfOnlyPer26Paychecks": round(4400 / 26, 2), "selfOnlyPer24": round(4400 / 24, 2), "familyPer26": round(8750 / 26, 2)}}
pathlib.Path(__file__).with_name("output.json").write_text(json.dumps(out, indent=2))
print(json.dumps(out["scenarios"], indent=1))
