#!/usr/bin/env python3
"""Home office deduction model (calculated). Mirrors src/lib/home-office.ts. Run from the repo root:
    python3 reports/mindmap-pass/2026-12-09-tool-usage/evidence/home-office-deduction-calculator/home-office-model.py
Writes home-office-model.out.json beside this file. Rules: IRS Publication 587 (2025), captured 2026-12-09
(reports/mindmap-pass/2026-12-09-tool-usage/research/sources/irs-p587.txt):
  simplified = min($5 x average monthly allowable area (each month's area capped at 300 sq ft, summed, divided by 12),
                   gross income from the business use of the home minus business expenses unrelated to the home)
  actual     = business share of mortgage interest and real estate taxes (not limited by income)
               + operating expenses (insurance, utilities, repairs, rent), then depreciation LAST, together limited to
                 gross income - unrelated business expenses - business share of mortgage interest and taxes
               expenses counted only for the months used; unallowed operating expenses and depreciation carry over
  employee   = no deduction (Pub. 587 Figure A)
"""
import json
import pathlib

RATE = 5
MAX_SQFT = 300


def run(name, office, home, months, mortgage, taxes, operating, depreciation, gross, other, employee=False):
    biz = min(office, home) / home
    per_sqft = (mortgage + taxes + operating) / home
    break_even = RATE * min(office, MAX_SQFT) / min(office, home)
    out = dict(name=name, employee=employee, officeSqft=office, homeSqft=home, monthsUsed=months, mortgageInterest=mortgage,
               realEstateTaxes=taxes, operatingExpenses=operating, depreciation=depreciation, grossIncome=gross, otherExpenses=other,
               businessPct=round(biz, 6), expensePerHomeSqft=round(per_sqft, 2), breakEvenPerSqft=round(break_even, 2))
    if employee:
        out.update(simplified=0.0, actual=0.0, actualIncremental=0.0, winner="none", winnerIfItemizing="none")
        return out
    limit = max(0.0, gross - other)
    avg_area = min(min(office, home), MAX_SQFT) * months / 12
    simp_base = RATE * avg_area
    simp = min(simp_base, limit)
    share = months / 12 * biz
    tier1 = share * (mortgage + taxes)
    op_biz = share * operating
    room = max(0.0, limit - tier1)
    op_ok = min(op_biz, room)
    dep_ok = min(depreciation, max(0.0, room - op_ok))
    actual = tier1 + op_ok + dep_ok
    incr = op_ok + dep_ok

    def pick(a, b):
        if a <= 0 and b <= 0:
            return "none"
        if abs(a - b) < 0.005:
            return "tie"
        return "simplified" if a > b else "actual"

    out.update(incomeLimit=round(limit, 2), avgMonthlyArea=round(avg_area, 2), simplifiedBase=round(simp_base, 2), simplified=round(simp, 2),
               actualTier1=round(tier1, 2), actualOperatingBusiness=round(op_biz, 2), actualOperatingAllowed=round(op_ok, 2),
               actualDepreciationAllowed=round(dep_ok, 2), actual=round(actual, 2), actualIncremental=round(incr, 2),
               carryoverOperating=round(op_biz - op_ok, 2), carryoverDepreciation=round(depreciation - dep_ok, 2),
               winner=pick(simp, actual), winnerIfItemizing=pick(simp, incr), difference=round(abs(simp - actual), 2))
    return out


# Base home: 1,500 sq ft; yearly mortgage interest $12,000, real estate taxes $4,000, insurance/utilities/repairs $8,000
# ($24,000 total = $16.00 per home sq ft); business gross income $60,000; unrelated business expenses $10,000; no depreciation.
BASE = dict(home=1500, months=12, mortgage=12000, taxes=4000, operating=8000, depreciation=0, gross=60000, other=10000)


def scen(name, office, **kw):
    a = dict(BASE)
    a.update(kw)
    return run(name, office, a["home"], a["months"], a["mortgage"], a["taxes"], a["operating"], a["depreciation"], a["gross"], a["other"],
               employee=a.get("employee", False))


out = {
    "assumptions": {
        "source": "IRS Publication 587 (2025), https://www.irs.gov/publications/p587, captured 2026-12-09",
        "simplifiedRatePerSqFt": RATE, "simplifiedMaxSqFt": MAX_SQFT, "simplifiedMaxDeduction": RATE * MAX_SQFT,
        "baseHome": BASE,
        "orderOfExpenses": "mortgage interest and real estate taxes (business share) first; operating expenses next; depreciation last",
        "partYear": "simplified uses average monthly allowable area; actual counts expenses only for months used (expenses assumed even across the year)",
    },
    "scenarios": [
        scen("S1 100 sq ft office", 100),
        scen("S2 150 sq ft office", 150),
        scen("S3 300 sq ft office", 300),
    ],
    "counterexamples": [
        scen("C1 low expenses: $6,000 total, 150 sq ft ($4.00 per home sq ft)", 150, mortgage=3000, taxes=1000, operating=2000),
        scen("C2 income limit binds: operating expenses only (renter), gross $10,500, unrelated $10,000", 150, mortgage=0, taxes=0, operating=24000, gross=10500, other=10000),
        scen("C3 part year: 150 sq ft used 7 months", 150, months=7),
        scen("C4 employee: no deduction", 150, employee=True),
    ],
}
pathlib.Path(__file__).with_name("home-office-model.out.json").write_text(json.dumps(out, indent=2))
for s in out["scenarios"] + out["counterexamples"]:
    print(s["name"], "| simplified", s["simplified"], "| actual", s["actual"], "| incremental", s["actualIncremental"], "|", s["winner"], "/", s["winnerIfItemizing"])
