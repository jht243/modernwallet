import json, os
# Revision 2 (WRITE stage, 2026-12-05) of model.py after chart-review finding F1.
# Dropped the monthly-MIP dollar column: no saved primary source states the balance on which
# annual MIP is assessed. Only sourced quantities remain: base loan, limit test, UFMIP (1.75% of
# the Base Loan Amount, HUD ML 2023-05), financed total, and the annual MIP RATE (bps) from the
# ML 2023-05 table for terms over 15 years. Assumptions: 30-year fixed, appraised value = price,
# credit score 580+, one-unit principal residence, purchase.
FLOOR=556010; CEIL=1283100; FLOOR26=541287   # HUD no. 26-103; NAHB for 2026 floor
UFMIP=0.0175
TIER=726200   # ML 2023-05 threshold (2023 value). Scenarios avoid it: A and B2 are below, C is far above any plausible 2027 value.
def mip_bps(base, ltv):
    hi = base > TIER
    if ltv > .95: return 75 if hi else 55
    if ltv > .90: return 70 if hi else 50
    return 70 if hi else 50
def case(name, limit, price, down_pct=None, down=None):
    if down is None: down = round(price*down_pct,2)
    base = round(price-down,2)
    over = round(max(0, base-limit),2)
    out={"scenario":name,"limit":limit,"price":price,"down":down,"down_pct":round(down/price*100,2),"base":base,"over_limit_by":over}
    if over==0:
        ltv=base/price
        uf=round(base*UFMIP,2)
        out.update(ltv_pct=round(ltv*100,2),ufmip=uf,total_loan_with_financed_ufmip=round(base+uf,2),annual_mip_bps=mip_bps(base,ltv))
    return out
res=[case("A floor county, $575,000, 3.5% down",FLOOR,575000,.035),
     case("B1 floor county, $600,000, 3.5% down",FLOOR,600000,.035),
     case("B2 floor county, $600,000, minimum down to fit",FLOOR,600000,down=600000-FLOOR),
     case("C ceiling county, $1,325,000, 3.5% down",CEIL,1325000,.035)]
extra={"max_price_floor_3.5pct":round(FLOOR/0.965,2),"max_price_floor_10pct":round(FLOOR/0.90,2),
 "max_price_ceiling_3.5pct":round(CEIL/0.965,2),"floor_change_dollars":FLOOR-FLOOR26,
 "floor_change_pct":round((FLOOR/FLOOR26-1)*100,2),"floor_over_baseline_cll":round(FLOOR/855400*100,4),
 "ceiling_over_baseline_cll":round(CEIL/855400*100,4),
 "extra_cash_B1_to_B2":round(res[2]["down"]-res[1]["down"],2)}
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"model-output-v2.json")
json.dump({"results":res,"extra":extra},open(out,"w"),indent=1)
for r in res: print(r)
print(extra)
