"""Retirement countdown date arithmetic checks with a fixed 'today' of 2026-12-02."""
import json, os
from datetime import date, timedelta
def count(today,target):
    if target<=today: return dict(days=0,weeks=0,weekdays=0,passed=True)
    d=(target-today).days
    wk=sum(1 for k in range(d) if (today+timedelta(k)).weekday()<5)
    return dict(days=d,weeks=d//7,extra_days=d%7,weekdays=wk,passed=False)
t=date(2026,12,2)
out={
 "age65_born_1975-06-15":dict(target="2040-06-15",**count(t,date(2040,6,15))),
 "leap_day_target_2028-02-29":dict(target="2028-02-29",**count(t,date(2028,2,29))),
 "target_is_today":dict(target="2026-12-02",**count(t,t)),
 "past_date_shows_zero_not_negative":dict(target="2020-01-01",**count(t,date(2020,1,1))),
 "one_week_ahead":dict(target="2026-12-09",**count(t,date(2026,12,9))),
 "feb29_birthday_age_62_born_1968-02-29_target_rolls_to_2030-03-01":dict(target="2030-03-01",**count(t,date(2030,3,1))),
}
here=os.path.dirname(os.path.abspath(__file__))
json.dump(out,open(os.path.join(here,"output.json"),"w"),indent=1,sort_keys=True)
print(json.dumps(out,indent=1,sort_keys=True))
