#!/usr/bin/env python3
"""Independent rule model for /social-security-payment-schedule-calculator/ (2027). Rules: 20 CFR 404.1807(b)(2),(c)(1)-(c)(6);
20 CFR 416.502; Federal holidays by statutory date, 5 U.S.C. 6103(a). Not SSA's published PDF schedule."""
import json, os, datetime as dt, calendar

def nth_weekday(y, m, wd, n):
    days = [d for d in range(1, calendar.monthrange(y, m)[1] + 1) if dt.date(y, m, d).weekday() == wd]
    return dt.date(y, m, days[n - 1])

def last_weekday(y, m, wd):
    days = [d for d in range(1, calendar.monthrange(y, m)[1] + 1) if dt.date(y, m, d).weekday() == wd]
    return dt.date(y, m, days[-1])

def holidays(y):
    return {dt.date(y,1,1): "New Year's Day", nth_weekday(y,1,0,3): "MLK Birthday", nth_weekday(y,2,0,3): "Washington's Birthday",
            last_weekday(y,5,0): "Memorial Day", dt.date(y,6,19): "Juneteenth", dt.date(y,7,4): "Independence Day",
            nth_weekday(y,9,0,1): "Labor Day", nth_weekday(y,10,0,2): "Columbus Day", dt.date(y,11,11): "Veterans Day",
            nth_weekday(y,11,3,4): "Thanksgiving", dt.date(y,12,25): "Christmas Day"}

def prev_business(d):
    while d.weekday() >= 5 or d in holidays(d.year):
        d -= dt.timedelta(days=1)
    return d

def schedule(kind, y, ordinal=None):
    out = []
    for m in range(1, 13):
        sched = nth_weekday(y, m, 2, ordinal) if kind == "wednesday" else dt.date(y, m, 3 if kind == "third" else 1)
        pay = prev_business(sched)
        out.append({"month": m, "scheduled": sched.isoformat(), "paid": pay.isoformat(), "weekday": pay.strftime("%A"), "moved": pay != sched})
    return out

Y = 2027
res = {
    "method": "Wednesday group by insured birth day (1-10 = 2nd, 11-20 = 3rd, 21-31 = 4th Wednesday); 3rd-of-month group; SSI on the 1st. Any date on a Saturday, Sunday or 5 USC 6103(a) holiday moves to the first preceding day that is not one.",
    "units": "calendar dates (ISO 8601), 2027",
    "holidays2027": sorted(d.isoformat() for d in holidays(Y)),
    "wednesday2nd": schedule("wednesday", Y, 2), "wednesday3rd": schedule("wednesday", Y, 3), "wednesday4th": schedule("wednesday", Y, 4),
    "third": schedule("third", Y), "ssi": schedule("ssi", Y),
    "movedDates2027": {k: [r for r in v if r["moved"]] for k, v in {"third": schedule("third", Y), "ssi": schedule("ssi", Y)}.items()},
}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f:
    json.dump(res, f, indent=1)
print(json.dumps(res["movedDates2027"], indent=1))
