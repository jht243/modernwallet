"""Deterministic credit freeze vs fraud alert model. Durations and counts come from CFPB pages saved in research/sources."""
import json
BUREAUS = 3
out = {"assumptions": {"bureaus": BUREAUS, "initial_fraud_alert_months": 12, "freeze_placement_business_days_max_phone_or_online": 1,
       "freeze_placement_business_days_max_mail": 3, "temporary_lift_hours_max_phone_or_online": 1, "temporary_lift_business_days_max_mail": 3,
       "note": "Rules from CFPB pages retrieved 2026-12-07. Fees are $0 for freezes and alerts per CFPB. Request counts are modeled from the rules."}}
def sc(name, freeze, alert, lifts_per_year=0):
    freeze_requests = BUREAUS if freeze else 0                  # freeze needs a request to each bureau
    alert_requests = 1 if alert else 0                          # alert at one bureau, which notifies the others
    lift_min = (1 if freeze else 0) * lifts_per_year             # lender checks one bureau: lift only there
    lift_max = freeze_requests * lifts_per_year                  # worst case: lift at all three bureaus every time
    base = freeze_requests + alert_requests
    return {"freeze": freeze, "fraud_alert": alert, "placement_requests": base,
            "lift_requests_per_year_min": lift_min, "lift_requests_per_year_max": lift_max,
            "total_requests_first_year_min": base + lift_min, "total_requests_first_year_max": base + lift_max,
            "cost_usd": 0, "alert_expires_after_months": 12 if alert else None}
out["scenarios"] = {
    "lost_wallet_alert_only": sc("a", False, True),
    "data_breach_freeze": sc("b", True, False),
    "mortgage_next_week_temporary_lift": sc("c", True, False, lifts_per_year=1),
    "frequent_applicant_freeze_6_lifts": sc("d", True, False, lifts_per_year=6),
    "freeze_plus_alert_after_theft": sc("e", True, True),
}
x = sc("x", True, False, 6)
out["counterexample"] = {"applications_per_year": 6, "freeze_requests_total_min": x["total_requests_first_year_min"], "freeze_requests_total_max": x["total_requests_first_year_max"],
                         "alert_requests_total": 1, "note": "Six applications per year means 3 placement requests plus 6 to 18 lift requests (9 to 21) on a freeze, depending on whether the lender checks one bureau or all three. An initial alert takes 1 request but is meant for suspected or imminent identity theft."}
print(json.dumps(out, indent=2))
