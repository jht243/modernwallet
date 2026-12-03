#!/usr/bin/env python3
"""Stylized sequence-of-returns model. No historical data: every return is an explicit assumption.
Compares 90/10, 60/40 and 50/50 (stand-in for a near-retirement target-date fund) for a retiree
withdrawing 4% of the starting balance, raised 2.5%/yr, over 30 years, annual rebalancing."""
import json, sys
STOCK_MEAN_GEO = 0.07   # assumed long-run compound stock return
BOND = 0.03             # assumed constant short-term government bond return
YEARS = 30
EARLY = [-0.20, -0.10, 0.00]
def late_rate():
    # constant return for the remaining 27 years so 30-year compound stock return equals 7%
    prod = 1.0
    for r in EARLY: prod *= 1 + r
    return ((1 + STOCK_MEAN_GEO) ** YEARS / prod) ** (1 / (YEARS - len(EARLY))) - 1
def stock_path(order):
    g = late_rate(); p = EARLY + [g] * (YEARS - len(EARLY))
    return p if order == "bad-first" else p[::-1] if order == "bad-last" else [STOCK_MEAN_GEO] * YEARS
def run(eq, order, withdraw_pct, infl=0.025, start=1_000_000.0):
    bal = start; w0 = start * withdraw_pct; sp = stock_path(order); depleted = None
    for y in range(YEARS):
        w = w0 * (1 + infl) ** y
        bal -= w
        if bal <= 0: depleted = y + 1; bal = 0.0; break
        bal *= eq * (1 + sp[y]) + (1 - eq) * (1 + BOND)
    return {"end_balance": round(bal, 2), "depleted_in_year": depleted}
out = {"assumptions": {"stock_geo_30yr": STOCK_MEAN_GEO, "bond": BOND, "years": YEARS, "early_returns": EARLY,
        "late_constant_stock_return": round(late_rate(), 6), "inflation_adjust": 0.025, "start": 1_000_000, "rebalance": "annual"}, "results": {}}
for wp in (0.0, 0.04, 0.05):
    for name, eq in (("90/10", .9), ("60/40", .6), ("50/50", .5)):
        for order in ("bad-first", "bad-last", "flat"):
            out["results"][f"w{int(wp*100)}|{name}|{order}"] = run(eq, order, wp)
def after3(eq, wp=0.04):
    bal=1_000_000.0; w0=bal*wp; sp=stock_path("bad-first")
    for y in range(3):
        bal-=w0*(1.025)**y; bal*=eq*(1+sp[y])+(1-eq)*(1+BOND)
    return round(bal,2)
out["balance_after_year3_bad_first_4pct"]={n:after3(e) for n,e in (("90/10",.9),("60/40",.6),("50/50",.5))}
# Sensitivity (added in rework round 1): same model with a 5% 30-year stock return, bad years first, 4% withdrawals
def sens(geo):
    global STOCK_MEAN_GEO
    old = STOCK_MEAN_GEO; STOCK_MEAN_GEO = geo
    r = {n: run(e, "bad-first", 0.04) for n, e in (("90/10", .9), ("60/40", .6), ("50/50", .5))}
    STOCK_MEAN_GEO = old
    return r
out["sensitivity_stock_5pct_bad_first_4pct"] = sens(0.05)
json.dump(out, open(sys.argv[1], "w"), indent=1)
for k, v in out["results"].items(): print(k, v)
