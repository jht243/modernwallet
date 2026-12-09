#!/usr/bin/env python3
"""Historical CPI-U model (calculated) + FRED cross-check. Run from repo root. Network not needed: uses saved FRED copy."""
import json, pathlib, re, csv, collections
here = pathlib.Path(__file__).parent
src = pathlib.Path("reports/mindmap-pass/run-2026-12-09-autocomplete/research/sources/minneapolisfed-cpi.txt").read_text()
seg = src[src.index("1913 9.9"):]
cpi = {int(y): float(c) for y, c, _ in re.findall(r"(\d{4}) (\d+\.\d+)(?: (-?\d+\.\d+)%)?", seg)}
fred = collections.defaultdict(list)
for d, v in list(csv.reader(open(here / "fred-cpiaucns.csv")))[1:]:
    if v not in ("", "."): fred[int(d[:4])].append(float(v))
check = {y: {"minneapolisFed": cpi[y], "fredMeanOfMonths": round(sum(fred[y]) / len(fred[y]), 3), "months": len(fred[y])} for y in (1913, 1950, 1980, 2000, 2020, 2024, 2025)}
maxdiff = max(abs(sum(fred[y]) / len(fred[y]) - cpi[y]) for y in cpi)
def conv(a, s, e): r = cpi[e] / cpi[s]; return dict(amount=a, start=s, end=e, startCpi=cpi[s], endCpi=cpi[e], equivalent=round(a * r, 2), cumulativePct=round((r - 1) * 100, 2), annualizedPct=round((r ** (1 / (e - s)) - 1) * 100, 2))
out = {"years": [min(cpi), max(cpi)], "yearsLoaded": len(cpi), "fredCrossCheck": {"spotChecks": check, "allYearsMaxAbsDiff": round(maxdiff, 4), "note": "2025 is the mean of 11 months (October 2025 not published). 2026 excluded."},
       "scenarios": [conv(100, 1980, 2025), conv(100, 2000, 2025), conv(100, 2020, 2025)],
       "counterexample": {"annualAveragesVsMonth": "A January-to-January comparison can differ from the annual-average ratio; see FRED monthly CPIAUCNS.", "example": conv(100, 2024, 2025)},
       "salary": {"then": 50000, "start": 2000, "end": 2025, "needed": round(50000 * cpi[2025] / cpi[2000], 2)}}
(here / "output.json").write_text(json.dumps(out, indent=2)); print(json.dumps(out["scenarios"], indent=1), maxdiff)
