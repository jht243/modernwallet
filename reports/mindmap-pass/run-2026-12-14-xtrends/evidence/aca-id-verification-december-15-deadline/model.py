"""Days-left model for the ACA Dec 15 deadline guide, as of 2026-12-14.
Deadlines come from the saved primary captures in research/sources/. No product testing."""
import json, datetime as dt, pathlib
AS_OF = dt.date(2026, 12, 14)
SCENARIOS = [
    {"scenario": "HealthCare.gov state", "deadline": "2026-12-15", "source": "healthcare-gov-dates.txt"},
    {"scenario": "Georgia or Pennsylvania", "deadline": "2026-12-22", "source": "georgia-access-press-release.txt; pennie-outage-notice.txt"},
    {"scenario": "Illinois", "deadline": "2026-12-31", "source": "get-covered-illinois-notice.txt"},
]
NEVADA = {"scenario": "Nevada (stated deadline, not confirmed as extension)", "deadline": "2026-12-31", "source": "nevada-health-link-notice.txt"}
JAN1_TO_JAN31_UNCOVERED_DAYS = 31  # Feb 1 start if Dec deadline missed (existing guide figure)
out = []
for s in SCENARIOS + [NEVADA]:
    d = dt.date.fromisoformat(s["deadline"])
    out.append({**s, "daysLeftFromAsOf": (d - AS_OF).days})
res = {"asOf": AS_OF.isoformat(), "rows": out, "uncoveredDaysIfMissed": JAN1_TO_JAN31_UNCOVERED_DAYS,
       "counterexample": "A reader in a state not listed here, or on HealthCare.gov, has 1 day; extra days elsewhere do not transfer."}
pathlib.Path(__file__).with_name("output.json").write_text(json.dumps(res, indent=2))
print(json.dumps(res))
