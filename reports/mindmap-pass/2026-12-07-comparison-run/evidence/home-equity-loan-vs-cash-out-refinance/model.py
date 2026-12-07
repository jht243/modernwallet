"""Deterministic home equity loan vs cash-out refinance model. ALL rates and fees are illustrative assumptions, not offers or market rates.
Run: python3 model.py > output.json"""
import json
BAL, RATE0, YEARS_LEFT = 200000.0, 0.035, 25          # existing first mortgage: balance, rate, remaining term (assumed)
NEED = 50000.0
HEL_RATE, HEL_YEARS = 0.085, 10                       # illustrative second-loan assumption
REFI_FEE_PCT = 0.02                                   # illustrative closing cost assumption on the new loan
def pmt(p, r, n): i = r / 12; return p * i / (1 - (1 + i) ** -n)
def sched(p, r, n, months):
    """interest paid and balance after `months` payments"""
    i = r / 12; pay = pmt(p, r, n); bal = p; paid_int = 0.0
    for _ in range(min(months, n)):
        it = bal * i; paid_int += it; bal -= pay - it
    return pay, paid_int, max(bal, 0.0)
H = YEARS_LEFT * 12
out = {"assumptions": {"existing_balance_usd": BAL, "existing_rate_pct": 3.5, "existing_remaining_term_years": YEARS_LEFT, "cash_needed_usd": NEED,
       "hel_rate_pct": 8.5, "hel_term_years": HEL_YEARS, "refi_term_years": 30, "refi_closing_cost_pct": 2.0,
       "comparison_horizon_years": YEARS_LEFT,
       "note": "All rates and fees are illustrative assumptions, not offers. Horizon equals the existing mortgage's remaining term. Interest is interest paid through the horizon; balance left is principal still owed."}}
# Path A: keep first mortgage, add home equity loan
p1, i1, b1 = sched(BAL, RATE0, H, H)
p2, i2, b2 = sched(NEED, HEL_RATE, HEL_YEARS * 12, H)
out["path_a_home_equity_loan"] = {"first_mortgage_payment_usd": round(p1, 2), "home_equity_loan_payment_usd": round(p2, 2),
    "total_monthly_payment_usd": round(p1 + p2, 2), "payment_after_hel_payoff_usd": round(p1, 2),
    "interest_paid_over_horizon_usd": round(i1 + i2, 2), "balance_left_at_horizon_usd": round(b1 + b2, 2), "closing_costs_usd": 0}
def refi(rate):
    p = BAL + NEED; pay, it, b = sched(p, rate, 360, H); fee = round(p * REFI_FEE_PCT, 2)
    return {"new_loan_usd": p, "rate_pct": round(rate * 100, 3), "monthly_payment_usd": round(pay, 2),
            "interest_paid_over_horizon_usd": round(it, 2), "balance_left_at_horizon_usd": round(b, 2), "closing_costs_usd": fee,
            "interest_plus_closing_costs_usd": round(it + fee, 2)}
out["path_b_cash_out_refi_6_5"] = refi(0.065)
out["path_c_cash_out_refi_4_5"] = refi(0.045)
a = out["path_a_home_equity_loan"]["interest_paid_over_horizon_usd"]
# breakeven refi rate: interest + closing costs equal to path A interest over horizon (bisection)
lo, hi = 0.0, 0.10
for _ in range(100):
    mid = (lo + hi) / 2
    if refi(mid)["interest_plus_closing_costs_usd"] > a: hi = mid
    else: lo = mid
out["breakeven_refi_rate_pct"] = round(lo * 100, 3)
out["hook"] = {"interest_a_usd": a, "interest_b_usd": out["path_b_cash_out_refi_6_5"]["interest_paid_over_horizon_usd"],
               "interest_c_usd": out["path_c_cash_out_refi_4_5"]["interest_paid_over_horizon_usd"]}
out["payment_gap_path_c_vs_a"] = {"years_1_to_10_path_c_lower_by_usd": round(out["path_a_home_equity_loan"]["total_monthly_payment_usd"] - out["path_c_cash_out_refi_4_5"]["monthly_payment_usd"], 2),
    "years_11_to_25_path_c_higher_by_usd": round(out["path_c_cash_out_refi_4_5"]["monthly_payment_usd"] - out["path_a_home_equity_loan"]["payment_after_hel_payoff_usd"], 2),
    "extra_interest_path_c_vs_a_usd": round(out["path_c_cash_out_refi_4_5"]["interest_paid_over_horizon_usd"] - out["path_a_home_equity_loan"]["interest_paid_over_horizon_usd"], 2)}
out["balance_comparison_note"] = "Path A leaves less principal owed at year 25 because the first mortgage is paid off on schedule; refi paths still owe principal on the 30-year loan at year 25."
print(json.dumps(out, indent=2))
