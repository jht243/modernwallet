import json,sys,datetime as d
# Scenario dates are SOURCED (PR Newswire Dec 16 2026; CNBC Dec 17 2026). Delivery date is Musk's statement, not Treasury's.
eff=d.date(2026,12,18); musk_tue=d.date(2026,12,22)  # Tuesday after Thu Dec 17 2026
assert d.date(2026,12,17).weekday()==3 and musk_tue.weekday()==1
claim_deadline_birth_cutoff=d.date(2026,12,31); claim_deadline_commit=d.date(2028,12,31)
o={'waiver_effective':str(eff),'musk_most_likely_tuesday':str(musk_tue),
 'days_effective_to_tuesday':(musk_tue-eff).days,
 'days_effective_to_2026_12_31':(claim_deadline_birth_cutoff-eff).days,
 'days_effective_to_claim_deadline_2028_12_31':(claim_deadline_commit-eff).days}
# Hold-rule worked examples: earlier of five years or Dec 31 of the year the child turns 17 (CNBC).
# ASSUMPTION (ours, labeled): the five years are counted from the day shares arrive; assume arrival Dec 22 2026.
ex=[]
for by in (2026,2020,2014,2012):
    five=d.date(2031,12,22); t17=d.date(by+17,12,31)
    ex.append({'birth_year':by,'five_year_mark':str(five),'dec31_year_turns_17':str(t17),'earliest_sale_date':str(min(five,t17)),'binding_rule':'five years' if five<=t17 else 'age 17 year-end'})
o['hold_examples_assuming_delivery_2026_12_22']=ex
json.dump(o,open(sys.argv[1],'w'),indent=1); print(json.dumps(o,indent=1))
