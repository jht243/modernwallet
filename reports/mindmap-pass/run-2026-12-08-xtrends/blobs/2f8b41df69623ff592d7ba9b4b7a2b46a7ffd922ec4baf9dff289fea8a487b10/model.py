import json
# Modeled scenarios: hypothetical Nasdaq-100 weight for Anthropic (ASSUMPTIONS, not Nasdaq data) x a +/-25% move in ANT.
holding = 10_000
rows = []
for w in (0.005, 0.01, 0.02):
    exp = holding * w
    rows.append({"assumedWeightPct": w*100, "dollarsInANT": exp,
                 "impactIfANTdown25": -0.25*exp, "impactIfANTup25": 0.25*exp,
                 "portfolioPctDown25": -0.25*w*100})
# price context from CNBC: IPO 83, open 111.50 (Nov 19), close 121.04 (Dec 3)
ctx = {"vsIPO_pct": round((121.04/83-1)*100,1), "vsOpen_pct": round((121.04/111.50-1)*100,1)}
json.dump({"holding": holding, "scenarios": rows, "context": ctx}, open(__file__.replace("model.py","model-output.json"),"w"), indent=1)
print(json.dumps({"scenarios": rows, "context": ctx}, indent=1))
