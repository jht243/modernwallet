#!/usr/bin/env python3
"""PMI model for /mortgage/pmi-calculator/ (Mindmap 2026-12-16, rev 2 after CR-1).
Source: CFPB 'When can I remove PMI' (saved research/sources/cfpb-pmi-remove.txt).
 - Borrower request: allowed when the principal balance is SCHEDULED to reach 80% of original value; ahead of schedule
   only if extra payments bring the ACTUAL balance to 80% (written request, good history, no junior lien, value evidence).
 - Automatic termination: the date the balance is SCHEDULED (original amortization schedule) to reach 78%.
 - Final termination: the month after the midpoint of the original amortization schedule.
PMI premium convention (site tool): annual PMI rate x ORIGINAL loan amount / 12, paid monthly; assumption, not a CFPB figure."""
import json, os

def pmt(p, rate, n):
    r = rate / 12
    return p / n if r == 0 else p * r / (1 - (1 + r) ** -n)

def first_month_at_or_below(price, loan, rate, n, extra, pct):
    r = rate / 12; pay = pmt(loan, rate, n); bal = loan
    for m in range(1, n + 1):
        bal = max(0.0, bal * (1 + r) - pay - extra)
        if bal <= pct * price + 1e-9:
            return m
    return None

def pmi_case(price, down, rate, term_yrs, pmi_rate, extra=0.0):
    loan = price - down; n = term_yrs * 12
    ltv = loan / price
    monthly = loan * pmi_rate / 12 if ltv > 0.80 else 0.0
    req_sched = first_month_at_or_below(price, loan, rate, n, 0.0, 0.80)       # scheduled (original schedule)
    auto = first_month_at_or_below(price, loan, rate, n, 0.0, 0.78)            # ALWAYS the original schedule
    req_actual = first_month_at_or_below(price, loan, rate, n, extra, 0.80)    # request ahead of schedule, if servicer grants
    mid = n // 2 + 1                                                           # month after the midpoint
    end_auto = min(auto, mid)
    return {
        "price": price, "down": down, "loan": loan, "ltv_pct": round(ltv * 100, 2), "rate_pct": rate * 100, "term_years": term_yrs,
        "pmi_rate_pct": pmi_rate * 100, "monthly_pmi": round(monthly, 2), "monthly_pi": round(pmt(loan, rate, n), 2),
        "extra_per_month": extra,
        "request_month_scheduled_80pct": req_sched,
        "request_month_with_extra_80pct": req_actual,
        "automatic_end_month_78pct_original_schedule": auto,
        "midpoint_backstop_month": mid,
        "pmi_total_if_request_at_scheduled_80pct": round(monthly * req_sched, 2),
        "pmi_total_if_request_granted_early_with_extra": round(monthly * req_actual, 2),
        "pmi_total_automatic_worst_case": round(monthly * end_auto, 2),
        "pmi_saved_if_early_request_granted": round(monthly * (end_auto - req_actual), 2),
    }

scen = [
    ("A: 0.6% PMI, no extra payment", pmi_case(425000, 60000, 0.0675, 30, 0.006, 0)),
    ("B: 1.0% PMI, no extra payment", pmi_case(425000, 60000, 0.0675, 30, 0.010, 0)),
    ("C: 0.6% PMI, $200 extra a month", pmi_case(425000, 60000, 0.0675, 30, 0.006, 200)),
]
out = {
    "inputs": {"price": 425000, "down": 60000, "rate_pct": 6.75, "term_years": 30, "units": "USD, months"},
    "scenarios": [{"name": n, **c} for n, c in scen],
    "boundary_20pct_down": pmi_case(425000, 85000, 0.0675, 30, 0.006, 0),
    "boundary_15yr_term": pmi_case(425000, 60000, 0.0675, 15, 0.006, 0),
    "paa_300k_loan_at_0_5_pct": round(300000 * 0.005 / 12, 2),
    "paa_500k_loan_at_0_5_pct": round(500000 * 0.005 / 12, 2),
    "counterexample": {
        "case": "20% down: no PMI to remove; FHA/VA/lender-paid PMI follow other rules; a servicer can refuse an early request without value evidence",
        "note": "With $200 extra the automatic end stays at the original-schedule month 84; only a granted early request moves the end to month 44.",
    },
    "cfpb_cross_check": "Automatic termination uses the original schedule (CFPB: 'scheduled to reach 78 percent'); extra payments do not move it.",
}
json.dump(out, open(os.path.join(os.path.dirname(__file__), "output.json"), "w"), indent=2)
print(json.dumps(out, indent=2))
