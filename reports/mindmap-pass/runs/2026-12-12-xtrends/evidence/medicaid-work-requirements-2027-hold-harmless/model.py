import json,os
# Illustrative modeled member situations. Inputs: 80 hrs/month rule, $580 = 80 x $7.25 federal minimum wage (CMS fact sheet as already on page).
RULE_H=80; MW=7.25; MEMBER_H=60
short_h=RULE_H-MEMBER_H
out={
 "inputs":{"ruleHoursPerMonth":RULE_H,"federalMinimumWageUsd":MW,"incomeThresholdUsdPerMonth":RULE_H*MW,"illustrativeMemberHoursPerMonth":MEMBER_H},
 "scenarios":{
  "S1_state_elected_hold_harmless":{"shortfallHoursPerMonth":short_h,"shortfallPctOfRule":short_h/RULE_H*100,"protectedMonths":6,"protectedDays":181,"denialOrDisenrollmentSolelyForShortfall":False,"note":"Jan 1 through Jun 30, 2027"},
  "S2_state_did_not_elect":{"shortfallHoursPerMonth":short_h,"shortfallPctOfRule":short_h/RULE_H*100,"shortfallUsdAtMinWage":short_h*MW,"protectedMonths":0,"noticeResponseDays":30,"note":"Noncompliance notice then 30 calendar days to show proof (as the CMS interim rule describes it; states implement)"},
  "S3_exempt_member":{"hoursRequired":0,"example":"parent or caretaker of a child age 13 or younger","note":"must report the exemption to the state agency"}},
 "counterexample":"If your state did not elect hold harmless and you have no exemption, the six months of protection is zero, so the 20-hour gap must be closed before your next renewal or application check."
}
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"output.json"),"w"),indent=1)
print(json.dumps(out)[:200])
