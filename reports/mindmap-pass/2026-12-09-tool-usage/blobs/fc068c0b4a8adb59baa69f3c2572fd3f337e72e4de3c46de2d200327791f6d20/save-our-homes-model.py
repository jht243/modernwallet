# Deterministic example used in the Save Our Homes brief (modeled, not measured). Re-run: python3 save-our-homes-model.py
import json
out={}
for cap in (0.03,0.027,0.015):
    a=250000.0
    for y in range(1,6):
        a=min(a*(1+cap),400000*1.06**y)
    j=400000*1.06**5
    out[f"cap_{cap}"]={"assessed_y5":round(a),"just_y5":round(j),"gap":round(j-a),"tax_at_17_mills":round((j-a)*0.017)}
# portability (193.155(8)): prior just 600k, assessed 300k
out["portability_up"]={"new_just":750000,"new_assessed":750000-min(500000,600000-300000)}
out["portability_down"]={"new_just":450000,"new_assessed":450000/600000*300000}
# home office
out["home_office"]={"simplified_150sqft":150*5,"regular_10pct_of_24000":150/1500*24000,"simplified_cap_300sqft":300*5}
print(json.dumps(out,indent=1))
