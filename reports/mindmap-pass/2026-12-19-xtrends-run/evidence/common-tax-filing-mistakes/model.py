#!/usr/bin/env python3
"""3-scenario model: federal income tax at stake when a new 2026 deduction is
entered correctly vs. dropped. Inputs: IRS Working Families Tax Cuts page
(2026 standard deductions, 10/12/22% brackets, deduction caps and phaseout
start points). Only filers below the phaseout thresholds are modeled.
Simplifications: ordinary wage income only, standard deduction, no credits,
no QBI, no other deductions, no payroll tax. Not tax advice."""
import json

BR = {
    "single": [(12400, .10), (50400, .12), (105700, .22)],
    "mfj": [(24800, .10), (100800, .12), (211400, .22)],
}
STD = {"single": 16100, "mfj": 32200}

def tax(status, taxable):
    t, lo = 0.0, 0
    for hi, r in BR[status]:
        if taxable > lo:
            t += (min(taxable, hi) - lo) * r
        lo = hi
    assert taxable <= BR[status][-1][0], "model stays in the 10-22% brackets"
    return round(t, 2)

SC = [
    dict(id="tips", label="Single filer, tipped worker", status="single", agi=52000,
         deduction=8000, deduction_name="qualified tips", cap=25000, phaseout_start=150000),
    dict(id="overtime", label="Married couple filing jointly, overtime premium", status="mfj", agi=140000,
         deduction=10000, deduction_name="overtime premium", cap=25000, phaseout_start=300000),
    dict(id="carloan", label="Single filer, new-car loan", status="single", agi=85000,
         deduction=2400, deduction_name="car loan interest", cap=10000, phaseout_start=100000),
]
out = []
for s in SC:
    assert s["deduction"] <= s["cap"] and s["agi"] < s["phaseout_start"]
    base = s["agi"] - STD[s["status"]]
    t_without = tax(s["status"], base)
    t_with = tax(s["status"], base - s["deduction"])
    out.append(dict(s, taxable_without=base, taxable_with=base - s["deduction"],
                    tax_without=t_without, tax_with=t_with, tax_at_stake=round(t_without - t_with, 2)))
print(json.dumps({"units": "USD, federal income tax, tax year 2026", "scenarios": out}, indent=1))
