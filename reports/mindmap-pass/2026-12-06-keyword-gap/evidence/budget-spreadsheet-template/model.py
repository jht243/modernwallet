#!/usr/bin/env python3
"""Verification model for /templates/budget-spreadsheet-template/: loads public/downloads/budget-spreadsheet-template.csv, fills sample numbers,
evaluates the SUM / subtraction formulas with a tiny evaluator and checks the totals; also computes 50/30/20 starting splits (arithmetic on take-home pay)."""
import csv, json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../.."))
path = os.path.join(ROOT, "public/downloads/budget-spreadsheet-template.csv")
rows = list(csv.reader(open(path, encoding="utf-8")))
grid = {}
for ri, row in enumerate(rows, 1):
    for ci, v in enumerate(row):
        grid[(ci, ri)] = v
col = lambda c: "ABCD".index(c)
# sample planned/actual numbers by row
sample = {3: (4000, 4000), 4: (0, 0), 8: (1400, 1400), 9: (250, 260), 10: (150, 150), 11: (200, 200), 12: (300, 300),
          16: (500, 520), 17: (200, 260), 18: (250, 240), 19: (100, 90), 20: (150, 180), 24: (300, 300), 25: (400, 400), 26: (200, 200)}
for r, (p, a) in sample.items(): grid[(1, r)] = str(p); grid[(2, r)] = str(a)
def val(c, r):
    v = grid.get((c, r), "")
    if v == "": return 0.0
    if v.startswith("="): return ev(v[1:])
    return float(v)
def ev(expr):
    m = re.fullmatch(r"SUM\(([A-D])(\d+):([A-D])(\d+)\)", expr)
    if m: return sum(val(col(m[1]), r) for r in range(int(m[2]), int(m[4]) + 1))
    toks = re.findall(r"[A-D]\d+|[+-]", expr); total = 0.0; sign = 1
    for t in toks:
        if t in "+-": sign = 1 if t == "+" else -1
        else: total += sign * val(col(t[0]), int(t[1:]))
    return total
out = {}
for name, r in (("totalIncome", 5), ("totalFixed", 13), ("totalVariable", 21), ("totalGoals", 27), ("totalSpendingAndSaving", 29), ("leftToAssign", 30)):
    out[name] = {"planned": val(1, r), "actual": val(2, r)}
exp = {"totalIncome": (4000, 4000), "totalFixed": (2300, 2310), "totalVariable": (1200, 1290), "totalGoals": (900, 900), "totalSpendingAndSaving": (4400, 4500), "leftToAssign": (-400, -500)}
for k, (p, a) in exp.items(): assert (out[k]["planned"], out[k]["actual"]) == (p, a), (k, out[k])
assert val(3, 13) == -10 and val(3, 29) == -100
split = [{"takeHome": t, "needs50": t * 0.5, "wants30": t * 0.3, "savings20": t * 0.2} for t in (3000, 4000, 5000)]
res = {"method": "Loads the shipped CSV, fills sample values, evaluates its formulas independently and asserts the totals; 50/30/20 is arithmetic on take-home pay (a common rule of thumb, not a standard).",
       "units": "US dollars per month", "formulaCheck": out, "formulaCheckPassed": True, "csvRows": len(rows), "splits": split,
       "counterexample": "If your income varies, a split of an average month overstates what you can commit; budget from your lowest recent month instead."}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f: json.dump(res, f, indent=2)
print(out, split)
