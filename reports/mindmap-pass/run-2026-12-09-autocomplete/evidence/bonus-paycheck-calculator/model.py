#!/usr/bin/env python3
"""Bonus withholding 3-scenario model (calculated). Mirrors src/lib/bonus-paycheck.ts (flat method). Federal 2026 single brackets."""
import json, pathlib
TOPS = [12400, 50400, 105700, 201775, 256225, 640600]; RATES = [.10, .12, .22, .24, .32, .35, .37]; STD = 16100
SS, BASE, MED, AD, ADT = .062, 184500, .0145, .009, 200000
def tax(income):
    ti = max(0, income - STD); t = 0; prev = 0
    for r, top in zip(RATES, TOPS + [float("inf")]):
        if ti > prev: t += (min(ti, top) - prev) * r
        prev = top
    return t
def marg(income):
    ti = max(0, income - STD); prev = 0
    for r, top in zip(RATES, TOPS + [float("inf")]):
        if ti <= top: return r
    return .37
def run(name, bonus, regular):
    flat = min(bonus, 1e6) * .22 + max(0, bonus - 1e6) * .37
    ss = (min(regular + bonus, BASE) - min(regular, BASE)) * SS
    med = bonus * MED + (max(0, regular + bonus - ADT) - max(0, regular - ADT)) * AD
    liab = tax(regular + bonus) - tax(regular); wh = flat + ss + med
    return dict(name=name, bonus=bonus, regularAnnual=regular, flatFederal=round(flat, 2), socialSecurity=round(ss, 2), medicare=round(med, 2), totalWithheld=round(wh, 2),
                net=round(bonus - wh, 2), netShare=round((bonus - wh) / bonus, 4), extraTaxOnBonus=round(liab, 2), overWithheld=round(flat - liab, 2), marginalRate=marg(regular + bonus))
out = {"assumptions": {"filing": "single", "standardDeduction": STD, "flatRate": .22, "over1M": .37, "state": "excluded", "priorSupplementalWages": 0},
       "scenarios": [run("A $5,000 bonus on $60,000 pay", 5000, 60000), run("B $5,000 bonus on $150,000 pay", 5000, 150000), run("C $20,000 bonus on $100,000 pay", 20000, 100000)],
       "counterexample": run("D $10,000 bonus on $40,000 pay (lower bracket, over-withheld)", 10000, 40000), "tenThousand": run("E $10,000 bonus on $60,000 pay", 10000, 60000)}
pathlib.Path(__file__).with_name("output.json").write_text(json.dumps(out, indent=2))
for s in out["scenarios"] + [out["counterexample"], out["tenThousand"]]: print(s)
