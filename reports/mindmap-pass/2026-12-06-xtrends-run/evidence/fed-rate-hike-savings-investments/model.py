import json,sys
# Scenarios for Dec 9 2026 FOMC outcome (bp). Balances are illustrative.
bal={"hysa":10000,"heloc":20000,"card":6000,"arm":300000}
out={}
for name,bp in [("hold",0),("hike25",25),("hike50",50)]:
    d=bp/10000
    out[name]={"bp":bp,"hysa_extra_interest_full_passthrough":round(bal["hysa"]*d,2),
      "heloc_extra_interest":round(bal["heloc"]*d,2),"card_extra_interest":round(bal["card"]*d,2),
      "arm_extra_interest_if_reset":round(bal["arm"]*d,2)}
# walk-away: HYSA 50% pass-through; card paid off in 3 months -> interest on avg balance
out["counterexample"]={"hysa_half_passthrough_25bp":round(bal["hysa"]*0.0025*0.5,2),
 "card_6000_paid_in_3_months_25bp_extra":round(bal["card"]*0.0025*(3/12)*0.5,2),
 "arm_fixed_period_extra":0}
json.dump({"balances":bal,"scenarios":out},sys.stdout,indent=1)
