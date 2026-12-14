"""Counts how many hard inquiries FICO scores, using only rules in the saved myFICO and CFPB pages.
Rules (all from research/sources/myfico-*.txt):
 - Credit card applications are treated as separate inquiries (myFICO's manage-inquiries page names only student, auto and mortgage loans for grouping; it does not list cards, so this is a planning assumption).
 - Same-type mortgage/auto/student applications inside the shopping window count as one inquiry: 45 days (newer FICO), any 14-day span (older FICO).
 - FICO considers only inquiries from the last 12 months (365 days used here); they stay on the report up to two years.
 - Soft inquiries (own report checks, prescreens) never count.
Per-inquiry score effect is NOT modeled: myFICO says 'less than five points' for most people (credit-checks-inquiries page)
and 'five to ten points on average' (manage-inquiries page). The simple-sum ceiling below is arithmetic on those figures, not a myFICO figure."""
import json
RATE_SHOP={"mortgage","auto","student"}
def counted(apps,score_day,window):
    live=[a for a in apps if a["kind"]!="soft" and 0<=score_day-a["day"]<=365]
    cards=[a for a in live if a["kind"] not in RATE_SHOP]
    n=len(cards)
    for t in RATE_SHOP:
        days=sorted(a["day"] for a in live if a["kind"]==t)
        start=None
        for d in days:
            if start is None or d-start>=window:
                n+=1;start=d
    return n
def row(name,apps,score_day,window):
    c=counted(apps,score_day,window)
    return dict(scenario=name,applicationsOrChecks=len(apps),hardApplications=sum(a["kind"]!="soft" for a in apps),
        inquiriesFicoCounts=c,
        simpleSumCeilingPointsAtUnder5=f"under {5*c}" if c else "0",
        simpleSumCeilingPointsAt5to10=f"{5*c} to {10*c}" if c else "0")
S=[]
S.append(row("One mortgage rate shop: five lenders in 10 days, newer FICO (45-day window)",[dict(kind="mortgage",day=d) for d in (0,2,4,7,10)],30,45))
S.append(row("Same shop scored with an older FICO (14-day span)",[dict(kind="mortgage",day=d) for d in (0,2,4,7,10)],30,14))
S.append(row("Five credit card applications in 45 days",[dict(kind="card",day=d) for d in (0,9,18,27,36)],45,45))
S.append(row("Checking your own report weekly for four weeks",[dict(kind="soft",day=d) for d in (0,7,14,21)],28,45))
roll=[]
cards=[dict(kind="card",day=d) for d in (0,30,60)]
for sd in (90,340,366,395,425):
    roll.append(dict(scoreDay=sd,inquiriesFicoCounts=counted(cards,sd,45)))
out=dict(units="count of inquiries FICO scores; points are arithmetic ceilings on sourced per-inquiry figures",scenarios=S,
  rollOffThreeCardApplicationsAtDays0_30_60=roll,
  assumptions=["365-day scoring window", "rate-shopping groups by same loan type, grouping start at earliest inquiry", "credit card applications treated as separate inquiries (not listed among grouped loan types on the myFICO manage-inquiries page)","soft inquiries never counted"],
  counterexample="myFICO names only student, auto and mortgage loans for rate-shopping grouping, so plan on five credit card applications in 45 days counting as five inquiries.")
json.dump(out,open(__file__.replace("calc.py","calc-output.json"),"w"),indent=1)
print(json.dumps(out,indent=1))
