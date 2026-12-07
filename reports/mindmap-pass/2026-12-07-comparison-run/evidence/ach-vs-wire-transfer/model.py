"""Deterministic ACH vs wire model. Cutoffs from federalreserve.gov Fedwire page; amounts are illustrative."""
import json
from datetime import datetime, timedelta
out = {"assumptions": {"fedwire_third_party_deadline_et": "18:45", "fedwire_close_et": "19:00", "fedwire_opens_for_monday_et": "Sunday 21:00",
       "bank_fees": "bank-specific, not sourced, not modeled", "note": "Only the Federal Reserve deadline is modeled; a bank can set its own earlier deadline."}}
# Scenario 1: rent
out["rent_1800_monthly"] = {"payment_usd": 1800, "payments_per_year": 12, "annual_total_usd": 1800 * 12, "network": "ACH", "wire_instructions_needed_per_year": 12}
# Scenario 2: payroll
emps, net = 25, 2400
out["payroll_batch"] = {"employees": emps, "net_pay_each_usd": net, "batch_total_usd": emps * net, "ach_instructions": 1, "wire_instructions": emps,
                        "wire_instructions_per_year_biweekly": emps * 26, "ach_instructions_per_year_biweekly": 26}
# Scenario 3: closing wire timing
def hours(a, b): return round((b - a).total_seconds() / 3600, 2)
fri_before = datetime(2026, 12, 4, 18, 30); fri_after = datetime(2026, 12, 4, 18, 50)
deadline = datetime(2026, 12, 4, 18, 45); sunday_open = datetime(2026, 12, 6, 21, 0)
out["closing_wire_60000"] = {"amount_usd": 60000, "initiated_friday_1830_before_deadline": True, "settles_same_business_day": True,
    "initiated_friday_1850_after_deadline": True, "next_fedwire_opening": "Sunday 21:00 ET (for Monday business day)",
    "hours_from_1850_friday_to_sunday_open": hours(fri_after, sunday_open), "minutes_late_vs_deadline": 5}
out["exposure"] = {"unverified_payee_wire_exposure_usd": 60000, "note": "A wire is final and irrevocable once processed (Federal Reserve); the OCC says a wire cannot be recovered by the bank."}
out["limit_flip"] = {"example_ach_limit_usd": 25000, "payment_usd": 60000, "payments_needed_under_limit": 3, "note": "CFPB says a bank may set an ACH amount limit; the $25,000 limit is an illustrative assumption, not a published bank limit."}
print(json.dumps(out, indent=2))
