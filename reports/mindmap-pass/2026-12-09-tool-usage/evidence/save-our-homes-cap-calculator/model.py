#!/usr/bin/env python3
"""Save Our Homes cap model (modeled). Mirrors src/lib/save-our-homes.ts and reproduces the brief's
research/save-our-homes-model.py numbers. Run from the repo root:
    python3 reports/mindmap-pass/2026-12-09-tool-usage/evidence/save-our-homes-cap-calculator/model.py
Writes output.json beside this file.
Rules (Fla. Stat. 193.155, 2026 Florida Statutes, captured 2026-12-09; Florida DOR Save Our Homes table, revised January 2026):
  (1) yearly assessed-value change may not exceed the LOWER of 3% of the prior-year assessed value or the CPI-U change for the preceding calendar year
  (2) assessed value is lowered to just value when the capped value would exceed it
  (3) a change of ownership resets the assessment to just value as of Jan 1 of the following year
  (8) portability: (a) new just >= prior just: new assessed = new just - min(500,000, prior just - prior assessed)
                   (b) new just <  prior just: new assessed = new just / prior just x prior assessed; difference from just value capped at 500,000
"""
import json
import pathlib

LIMIT = 500_000
EXAMPLE = dict(assessed=250_000.0, just=400_000.0, growth=0.06, years=5, mills=17.0)


def project(assessed, just, growth, cap, years, mills):
    a, rows = min(assessed, just), []
    rows.append(dict(year=0, just=round(just, 2), assessed=round(a, 2), gap=round(just - a, 2), taxSaved=round((just - a) * mills / 1000, 2)))
    cum = 0.0
    for y in range(1, years + 1):
        j = just * (1 + growth) ** y
        a = min(a * (1 + cap), j)
        cum += (j - a) * mills / 1000
        rows.append(dict(year=y, just=round(j, 2), assessed=round(a, 2), gap=round(j - a, 2), taxSaved=round((j - a) * mills / 1000, 2)))
    return rows, round(cum, 2)


def portable(prior_just, prior_assessed, new_just):
    if new_just >= prior_just:
        diff = max(0.0, prior_just - prior_assessed)
        return new_just - min(LIMIT, diff), diff > LIMIT
    pro = new_just / prior_just * prior_assessed
    if new_just - pro > LIMIT:
        return new_just - LIMIT, True
    return pro, False


out = {"assumptions": {
    "sources": ["Fla. Stat. 193.155 (2026), http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0193/Sections/0193.155.html",
                "Florida DOR Save Our Homes table (revised January 2026), https://floridarevenue.com/property/Documents/SaveOurHomes.pdf"],
    "example": EXAMPLE, "capCeilingPct": 3.0, "dor2026CapPct": 2.7, "portabilityLimit": LIMIT,
    "notModeled": "exemptions, improvements, calamity rules, joint-owner and spouse rules, millage changes, the 2027 cap (unknown until calendar-2026 CPI is reported)"},
    "scenarios": [], "counterexamples": [], "portability": []}

for name, cap in (("3.0% cap (statutory maximum)", 0.03), ("2.7% cap (2026 DOR table)", 0.027), ("1.5% cap (illustrative low CPI)", 0.015)):
    rows, cum = project(EXAMPLE["assessed"], EXAMPLE["just"], EXAMPLE["growth"], cap, EXAMPLE["years"], EXAMPLE["mills"])
    fin = rows[-1]
    out["scenarios"].append(dict(name=name, capPct=cap * 100, rows=rows, finalAssessed=fin["assessed"], finalJust=fin["just"], finalGap=fin["gap"],
                                 finalTaxSaved=fin["taxSaved"], cumulativeTaxSaved=cum))

# Counterexamples: the cap stops mattering
rows, cum = project(250_000.0, 300_000.0, 0.0, 0.03, 10, 17.0)
catch = next((r["year"] for r in rows if r["year"] > 0 and r["gap"] <= 0.005), None)
out["counterexamples"].append(dict(name="Flat market: just value stays $300,000, assessed $250,000, 3% cap", catchUpYear=catch, rows=rows))
rows, cum = project(300_000.0, 200_000.0, 0.0, 0.03, 3, 10.0)
out["counterexamples"].append(dict(name="Assessed above just value is lowered to just value (193.155(2))", rows=rows))
out["counterexamples"].append(dict(name="Sale or other change of ownership resets assessment to just value (193.155(3)); no portability: new assessed = new just",
                                   exampleNewJust=750_000, newAssessedWithoutPortability=750_000))

for name, pj, pa, nj in (("Move up: prior just 600,000 / assessed 300,000 to a 750,000 home", 600_000, 300_000, 750_000),
                          ("Move down: prior just 600,000 / assessed 300,000 to a 450,000 home", 600_000, 300_000, 450_000),
                          ("Limit binds going up: prior just 2,000,000 / assessed 500,000 to a 2,500,000 home", 2_000_000, 500_000, 2_500_000),
                          ("Limit binds going down: prior just 4,000,000 / assessed 500,000 to a 3,900,000 home", 4_000_000, 500_000, 3_900_000)):
    na, binds = portable(pj, pa, nj)
    out["portability"].append(dict(name=name, priorJust=pj, priorAssessed=pa, newJust=nj, newAssessed=round(na, 2), carried=round(nj - na, 2), limitBinds=binds))

# Tie to the end of year 5 of the 2.7% scenario: moving to a 750,000 home
fin = out["scenarios"][1]
na, binds = portable(fin["finalJust"], fin["finalAssessed"], 750_000)
out["portability"].append(dict(name="After year 5 at 2.7%: move to a 750,000 home", priorJust=fin["finalJust"], priorAssessed=fin["finalAssessed"], newJust=750_000,
                               newAssessed=round(na, 2), carried=round(750_000 - na, 2), limitBinds=binds, yearlyTaxAt17Mills=round((750_000 - na) * 17 / 1000, 2)))

pathlib.Path(__file__).with_name("output.json").write_text(json.dumps(out, indent=2))
for s in out["scenarios"]:
    print(s["name"], "| assessed", s["finalAssessed"], "| just", s["finalJust"], "| gap", s["finalGap"], "| tax saved yr5", s["finalTaxSaved"], "| 5yr total", s["cumulativeTaxSaved"])
for p in out["portability"]:
    print(p["name"], "->", p["newAssessed"], "carried", p["carried"], "binds" if p["limitBinds"] else "")
print("catch-up year (flat market):", out["counterexamples"][0]["catchUpYear"])
