import json
# Inputs, all from primary sources saved under research/sources:
FLOOR=556010; CEIL=1283100; FLOOR26=541287  # HUD no. 26-103; NAHB for 2026 floor
UFMIP=0.0175  # HUD ML 2023-05 / Handbook 4000.1
TIER=726200   # HUD ML 2023-05 threshold (set to the 2023 national conforming limit; 2027 value unverified, so scenarios stay far from it)
def mip_bps(base, ltv):
    hi = base > TIER
    if ltv > .95: return 75 if hi else 55
    if ltv > .90: return 70 if hi else 50
    return 70 if hi else 50
def case(name, limit, price, down_pct=None, down=None):
    if down is None: down = round(price*down_pct,2)
    base = round(price-down,2)
    over = round(max(0, base-limit),2)
    out={"scenario":name,"limit":limit,"price":price,"down":down,"base":base,"over_limit_by":over}
    if over==0:
        ltv=base/price; bps=mip_bps(base,ltv)
        uf=round(base*UFMIP,2); total=round(base+uf,2)
        out.update(ltv_pct=round(ltv*100,2),ufmip=uf,total_loan=total,annual_mip_bps=bps,
                   monthly_mip_first_year=round(total*bps/10000/12,2),down_pct=round(down/price*100,2))
    return out
res=[]
res.append(case("A floor county, $575,000, 3.5% down",FLOOR,575000,.035))
b=case("B1 floor county, $600,000, 3.5% down",FLOOR,600000,.035); res.append(b)
res.append(case("B2 floor county, $600,000, min down to fit",FLOOR,600000,down=600000-FLOOR))
res.append(case("C1 ceiling county, $1,325,000, 3.5% down",CEIL,1325000,.035))
extra={"max_price_floor_3.5pct":round(FLOOR/0.965,2),"max_price_floor_10pct":round(FLOOR/0.90,2),
 "max_price_ceiling_3.5pct":round(CEIL/0.965,2),"floor_change_dollars":FLOOR-FLOOR26,
 "floor_change_pct":round((FLOOR/FLOOR26-1)*100,2),"floor_over_baseline_cll":round(FLOOR/855400*100,4),
 "ceiling_over_baseline_cll":round(CEIL/855400*100,4),
 "conventional_fits_B1_base_vs_cll":855400-579000}
json.dump({"results":res,"extra":extra},open("model-output.json","w"),indent=1)
for r in res: print(r)
print(extra)
