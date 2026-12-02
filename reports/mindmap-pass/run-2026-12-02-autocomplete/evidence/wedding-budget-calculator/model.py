"""Wedding budget split model (replica of src/lib/wedding-budget.ts)."""
import json, os
cats=[("Reception venue and catering",45,1),("Photography and video",12,0),("Attire, hair and makeup",10,0),("Music and entertainment",8,0),("Flowers and decor",8,0),("Wedding rings",7,0),("Stationery, favors and gifts",5,1),("Contingency buffer",5,0)]
def run(total,guests,months,saved,cats,cut=0.2):
    s=sum(w for _,w,_ in cats)
    lines={n:round(total*w/s,2) for n,w,_ in cats}
    pg=sum(total*w/s for n,w,p in cats if p); fixed=total-pg
    ng=round(guests*(1-cut)); ct=fixed+pg*ng/guests
    return dict(weight_sum=s,lines=lines,per_guest=round(total/guests,2),per_guest_driven=round(pg,2),fixed=round(fixed,2),
      monthly=round(max(0,total-saved)/months,2),cut_guests=ng,cut_total=round(ct,2),cut_saving=round(total-ct,2),cut_per_guest=round(ct/ng,2))
out={
 "tiers_100_guests_18_months":{str(t):run(t,100,18,0,cats) for t in (15000,35000,65000)},
 "guests_150_on_35000_reception_per_guest":round(35000*0.45/150,2),
 "illustrative_reception_140_per_guest_120_vs_80_guests":[140*120,140*80,140*120-140*80],
 "illustrative_30000_over_15_months":[30000/15,1200*15],
 "default_30000_100guests_12mo":run(30000,100,12,0,cats),
 "weights_sum_120_normalized":run(30000,100,12,0,[(n,w*1.2,p) for n,w,p in cats]),
 "saved_5000_of_30000_10mo":run(30000,100,10,5000,cats),
 "counterexample_all_fixed_costs_cutting_guests_saves_nothing":run(30000,100,12,0,[(n,w,0) for n,w,p in cats]),
}
try: run(30000,0,12,0,cats)
except ZeroDivisionError: out["zero_guests_guarded_in_tool"]="per-guest figures show 'Enter guests' instead of dividing by zero"
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"output.json"),"w"),indent=1,sort_keys=True)
print(json.dumps(out,indent=1,sort_keys=True)[:2500])
