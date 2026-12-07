#!/usr/bin/env python3
"""Weekly tradable hours by broker access tier, and overnight price-band examples. Modeled from published schedules."""
import json
def hrs(a,b): return b-a
# Week measured from Sunday 00:00 as hour 0.
regular=5*6.5
extended_standard=5*16            # 4:00 a.m.-8:00 p.m. ET Mon-Fri (NYSE Arca Early+Core+Late)
exchange_23_5=(4*24+20)-(21)      # Sun 21:00 -> Fri 20:00 = 4d23h =119h ; hours measured below
span=(5*24+20)-(0*24+21)          # Fri 20:00 minus Sun 21:00
pauses=4*1                        # 8-9 p.m. pause Mon-Thu
exchange=span-pauses
ats_24_5=(5*24+20)-(0*24+20)      # Sun 20:00 -> Fri 20:00 (Robinhood 24 Hour Market window)
tiers=[
 {"id":"1","tier":"No overnight access (regular + 4a-8p extended only)","weekly_hours":extended_standard},
 {"id":"2","tier":"ATS-based 24/5 (Sun 8pm-Fri 8pm ET, Robinhood/Schwab style)","weekly_hours":ats_24_5},
 {"id":"3","tier":"Exchange 23/5 (NYSE Arca/Nasdaq, Sun 9pm-Fri 8pm minus 4 one-hour pauses)","weekly_hours":exchange},
]
for t in tiers: t["multiple_of_regular_session"]=round(t["weekly_hours"]/regular,2)
bands=[]
for ref in (100.0,250.0):
    bands.append({"reference_price":ref,"lower":round(ref*0.8,2),"upper":round(ref*1.2,2),"min_width_floor_dollars":3.0})
out={"regular_session_hours":regular,"tiers":tiers,"price_band_examples":bands,
 "counterexample":"A buyer who needs a guaranteed fill (market order) or trades a thin small-cap after an after-hours earnings release should skip overnight: market orders are rejected and a limit may never fill."}
print(json.dumps(out,indent=2))
