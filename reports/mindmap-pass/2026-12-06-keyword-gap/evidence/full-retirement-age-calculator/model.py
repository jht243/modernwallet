#!/usr/bin/env python3
"""Independent FRA model for /retirement/full-retirement-age-calculator/ from 42 U.S.C. 416(l) and the day-before-birthday attainment rule
(SSA POMS GN 00302.400 / RS 00615.015). Old-age benefits only (early retirement age 62)."""
import json, os, datetime as dt

def attain(y, m, d, years, extra_months=0):
    tm = (y + years) * 12 + (m - 1) + extra_months
    yy, mm = divmod(tm, 12)
    import calendar
    day = min(d, calendar.monthrange(yy, mm + 1)[1])
    return dt.date(yy, mm + 1, day) - dt.timedelta(days=1)

def fra_months(attain62_year):
    if attain62_year < 2000: return 65 * 12
    if attain62_year <= 2004: return 65 * 12 + 2 * (attain62_year - 1999)
    if attain62_year <= 2016: return 66 * 12
    if attain62_year <= 2021: return 66 * 12 + 2 * (attain62_year - 2016)
    return 67 * 12

def run(y, m, d):
    a62 = attain(y, m, d, 62)
    tm = fra_months(a62.year)
    fy, fm = divmod(tm, 12)
    fra = attain(y, m, d, fy, fm)
    earliest = dt.date(a62.year, a62.month, 1) if a62.day == 1 else (dt.date(a62.year + (a62.month == 12), a62.month % 12 + 1, 1))
    a70 = attain(y, m, d, 70)
    months_early = (fra.year - earliest.year) * 12 + (fra.month - earliest.month)
    return {"birth": f"{y}-{m:02d}-{d:02d}", "fra": f"{fy} years {fm} months", "fraAttained": fra.isoformat(), "fraMonth": fra.strftime("%Y-%m"),
            "age62Month": earliest.strftime("%Y-%m"), "age70Month": a70.strftime("%Y-%m"), "monthsBetweenAge62MonthAndFraMonth": months_early}

table = {str(y): "%d years %d months" % divmod(fra_months(dt.date(y,6,15).replace(year=y).year + 62), 12) for y in range(1938, 1961)}
res = {
    "method": "FRA months = statute table keyed by the year the person attains age 62 (attains on the day before the 62nd birthday).",
    "units": "years and months; calendar months",
    "table": table,
    "scenarios": [run(1957, 6, 15), run(1960, 6, 15), run(1960, 1, 1)],
    "firstOfMonth": run(1962, 6, 1),
    "counterexample": "Survivor benefits: 42 U.S.C. 416(l)(2) counts early retirement age as 60 for widow's and widower's benefits, so their retirement age differs from this table. Use SSA's survivor information instead.",
}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f:
    json.dump(res, f, indent=2)
print(json.dumps(res["scenarios"], indent=1)); print(res["table"])
