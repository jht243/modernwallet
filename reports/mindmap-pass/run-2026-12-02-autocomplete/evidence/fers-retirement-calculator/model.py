"""FERS basic annuity model. Constants from OPM (computation + types-of-retirement pages, checked 2026-12-02)."""
import json, os
def mra_months(by):
    if by < 1948: return 660
    if by <= 1952: return 660 + (by-1947)*2
    if by <= 1964: return 672
    if by <= 1969: return 672 + (by-1964)*2
    return 684
def fers(high3, years, age, birth, survivor, ss):
    mra=mra_months(birth); atmra=age*12>=mra
    kind="none"
    if age>=62 and years>=5: kind="62"
    elif age>=60 and years>=20: kind="60/20"
    elif atmra and years>=30: kind="mra30"
    elif atmra and years>=10: kind="mra10"
    rate=0.011 if (age>=62 and years>=20) else 0.01
    gross=rate*high3*years
    red=gross*0.05*max(0,62-age) if kind=="mra10" else 0
    surv={0:0,25:.05,50:.10}[survivor]
    ann=0 if kind=="none" else (gross-red)*(1-surv)
    supp=(ss*years/40) if (age<62 and kind in("60/20","mra30")) else 0
    return dict(rate=rate,kind=kind,gross=round(gross,2),mra_reduction=round(red,2),annuity=round(ann,2),monthly=round(ann/12,2),supplement_monthly=round(supp,2))
cases={
 "age60_30yrs_high3_90000":fers(90000,30,60,1966,0,2400),
 "age62_30yrs_high3_90000":fers(90000,30,62,1964,0,2400),
 "age62_20yrs_exact_high3_90000":fers(90000,20,62,1964,0,2400),
 "age61_30yrs_high3_90000_counterexample_1pct_not_1.1":fers(90000,30,61,1965,0,2400),
 "age62_19yrs_11mo_high3_90000":fers(90000,19+11/12,62,1964,0,2400),
 "age62_30yrs_survivor50":fers(90000,30,62,1964,50,2400),
 "age62_30yrs_survivor25":fers(90000,30,62,1964,25,2400),
 "mra10_age57_10yrs_born1970":fers(90000,10,57,1970,0,2400),
 "age55_20yrs_not_immediate":fers(90000,20,55,1970,0,2400),
}
cases["delta_30yrs_age61_vs_62"]=round(cases["age62_30yrs_high3_90000"]["annuity"]-cases["age61_30yrs_high3_90000_counterexample_1pct_not_1.1"]["annuity"],2)
here=os.path.dirname(os.path.abspath(__file__))
json.dump(cases,open(os.path.join(here,"output.json"),"w"),indent=1,sort_keys=True)
print(json.dumps(cases,indent=1,sort_keys=True))
