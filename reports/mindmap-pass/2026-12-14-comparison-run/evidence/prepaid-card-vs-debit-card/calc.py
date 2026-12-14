"""Applies the Regulation E 1005.6(b) liability tiers (saved cfpb-reg-e-1005-6-liability.txt) and the 1005.18(e)(3)
verification carve-out (saved cfpb-reg-e-1005-18-prepaid.txt) to one stolen-card case.
Case: card stolen, owner learns of it on day 0. Thief takes $400 inside two business days and $600 after that, before notice. Total unauthorized = $1,000.
Tier 1: notice within two business days -> liability <= lesser of $50 or unauthorized transfers before notice.
Tier 2: notice later -> liability <= lesser of $500 or ($50 or amount within two days, whichever is less) + later transfers the institution shows would not have occurred with timely notice.
Tier 3: unauthorized transfers on a statement not reported within 60 days -> unlimited for transfers after the 60 days (not triggered here).
Unverified prepaid (non-payroll, non-government-benefit): provider not required to apply the limits (1005.18(e)(3)(i)); exposure up to the full amount unless the provider's own terms are better. No fee figures are modeled."""
import json
within,after=400,600
tot=within+after
def tier1(): return min(50,within)
def tier2(): return min(500,min(50,within)+after)
S=[dict(scenario="Verified prepaid card, reported within two business days",unauthorizedTotal=tot,maxLiability=tier1(),basis="1005.6(b)(1) via verified account"),
   dict(scenario="Debit card on a checking account, reported on business day 5",unauthorizedTotal=tot,maxLiability=tier2(),basis="1005.6(b)(2)"),
   dict(scenario="Unverified prepaid card, reported within two business days",unauthorizedTotal=tot,maxLiability=tot,basis="1005.18(e)(3)(i): federal limits not required; provider terms decide; full amount shown as ceiling")]
out=dict(units="USD, federal rule only",scenarios=S,
 assumptions=["thief takes $400 inside two business days and $600 after, before notice","financial institution can show later transfers would not have occurred with timely notice","no payroll or government benefit card","no provider voluntary zero-liability policy modeled"],
 counterexample="An unverified prepaid account may carry no federal liability cap, so a reader holding a large balance on one should skip it or verify first.")
json.dump(out,open(__file__.replace("calc.py","calc-output.json"),"w"),indent=1)
print(json.dumps(out,indent=1))
