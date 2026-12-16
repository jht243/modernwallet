import json, datetime as d
asof = d.date(2026,12,16)
dl = {"HealthCare.gov (CMS extension)": d.date(2026,12,22), "Georgia Access": d.date(2026,12,22), "Pennie (PA)": d.date(2026,12,22), "Get Covered Illinois": d.date(2026,12,31)}
days_left = {k:(v-asof).days for k,v in dl.items()}
gap = (d.date(2027,2,1)-d.date(2027,1,1)).days
# existing on-page calculator example: 2-person, $600 benchmark, $550 plan, credit $268.85
credit=268.85; plan=550.00
net_monthly = round(plan-credit,2)
scen = [
 {"name":"A: Current enrollee does nothing","outcome":"Auto re-enrolled Jan 1 per CMS bulletin; coverage gap days",
  "coverage_gap_days":0,"action_days_available":0},
 {"name":"B: New or changing enrollee finishes by Dec 22","outcome":"Jan 1 start","coverage_gap_days":0,"action_days_available":days_left["HealthCare.gov (CMS extension)"]},
 {"name":"C: Misses Dec 22, enrolls by Jan 31","outcome":"Feb 1 start","coverage_gap_days":gap,"action_days_available":(d.date(2027,1,31)-asof).days},
]
out={"asof":str(asof),"days_left":days_left,"jan_gap_days":gap,"scenarios":scen,
 "illustrative_monthly_premium_after_credit":net_monthly,
 "note":"modeled; dates from CMS bulletin 12/15/2026 and state notices; premium example is the on-page calculator example, illustrative only"}
json.dump(out,open("model-output.json","w"),indent=1)
print(json.dumps(out,indent=1))
