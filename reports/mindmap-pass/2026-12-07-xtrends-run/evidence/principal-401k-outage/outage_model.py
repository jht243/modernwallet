#!/usr/bin/env python3
"""Modeled exposure during a recordkeeper access outage. Illustrative inputs, no tests, no advice."""
import json
BALANCES=[25000,100000,250000]
MOVE=0.05           # assumed one-week market move, +/-5% (illustrative assumption, labeled as such)
SALARIES=[60000,100000,150000]
DEFERRAL=0.06       # assumed 6% deferral
PAYS=26
ASSUMED_RETURN=0.07 # assumed annual return for foregone-earnings estimate
DELAY_DAYS=30
LOAN=20000
out={"assumptions":{"weekly_move":MOVE,"deferral":DEFERRAL,"pay_periods":PAYS,"annual_return":ASSUMED_RETURN,"delay_days":DELAY_DAYS,"loan_need":LOAN},"scenarios":[]}
# Scenario A: locked out of trading/viewing for a week, balance stays invested
A=[{"balance":b,"swing_dollars":round(b*MOVE,2)} for b in BALANCES]
out["scenarios"].append({"id":"A","name":"Can't view or change a 401(k) for one week; money stays invested","rows":A,"action_needed":"none unless you planned a trade or withdrawal this week"})
# Scenario B: one paycheck's deferral deposited 30 days late
B=[]
for s in SALARIES:
    per=s*DEFERRAL/PAYS
    lost=per*ASSUMED_RETURN*DELAY_DAYS/365
    B.append({"salary":s,"deferral_per_paycheck":round(per,2),"foregone_earnings_if_30_days_late":round(lost,2)})
out["scenarios"].append({"id":"B","name":"One paycheck's deferral lands 30 days late","rows":B,"note":"foregone earnings are cents-to-dollars; the real question is whether the deposit and any employer match are credited at all"})
# Scenario C: deadline-bound cash need
C={"loan_need":LOAN,"fraction_of_100k_balance":LOAN/100000,"days_until_deadline_examples":[30,10,3],"rule":"A $20,000 need is blocked entirely if the plan cannot process the loan before the deadline; this is the case to escalate first"}
out["scenarios"].append({"id":"C","name":"Time-bound cash need (loan, hardship, rollover)","rows":[C]})
out["counterexample"]="Walk away from escalating if you only need to look at a balance and are in a diversified or target-date fund: the exposure is market risk you already carry, not outage risk."
print(json.dumps(out,indent=2))
