import json
BAL=100000; YRS=30; GROSS=0.07
scen=[("A",0.05,0.0005),("B",0.10,0.0010),("C",0.15,0.0015)]
base=BAL*(1+GROSS)**YRS
out={"inputs":{"balance_usd":BAL,"years":YRS,"gross_return":GROSS,"basis":"fee drag only; lump sum, no contributions; fee increase range 0.05-0.15 pp and 5-15% allocation per CNBC 2026-12-08 (official estimate); gross return is an assumption"},"baseline_no_added_cost_usd":round(base)}
rows=[]
for n,a,f in scen:
    end=BAL*(1+GROSS-f)**YRS
    rows.append({"scenario":n,"private_allocation":a,"extra_fee_pp":f*100,"extra_annual_cost_year1_usd":round(BAL*f),"ending_balance_usd":round(end),"cost_of_extra_fee_30y_usd":round(base-end),"breakeven_sleeve_outperformance_pp":round(f/a*100,2)})
out["scenarios"]=rows
out["counterexample"]="Walk away if the fund's extra fee exceeds what the private sleeve can plausibly add: break-even is ~1.0 pp a year of extra net return on the sleeve versus the public assets it replaces; if the plan's disclosed fee increase is larger than the allocation x 1 pp, or you may leave within ~5 years (liquidity/lockups), the benefit disappears."
json.dump(out,open("model-output.json","w"),indent=1)
print(json.dumps(out,indent=1))
