import json
# Illustrative purchases (hypothetical amounts, NOT Klarna data). Category exclusions per FTC release 2026-12-15.
scen=[
 {"name":"A: $150 physical goods, paid via standard Klarna checkout","excluded_by_ftc_listed_categories":False,"amount":150},
 {"name":"B: $300 concert tickets, paid via standard Klarna checkout","excluded_by_ftc_listed_categories":True,"amount":300},
 {"name":"C: $600 flight, paid with Klarna One-Time Card","excluded_by_ftc_listed_categories":True,"amount":600},
]
for s in scen:
    s["amount_outside_listed_buyer_protection"]= s["amount"] if s["excluded_by_ftc_listed_categories"] else 0
tot=sum(s["amount_outside_listed_buyer_protection"] for s in scen)
out={"scenarios":scen,"total_outside_listed_protection":tot,"share_of_total_pct":round(100*tot/sum(s["amount"] for s in scen),1),
"note":"modeled; amounts hypothetical. Scenario A is not a guarantee of refund; FTC alleges buyer protection claims were misleading overall."}
json.dump(out,open("model-output.json","w"),indent=1); print(json.dumps(out,indent=1))
