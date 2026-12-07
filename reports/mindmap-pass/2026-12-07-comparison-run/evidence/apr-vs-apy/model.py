"""Deterministic APR vs APY model (no randomness). Run: python3 model.py > output.json"""
import json

def apy_from_nominal(rate, n):
    return (1 + rate / n) ** n - 1

def continuous_apy(rate):
    import math
    return math.exp(rate) - 1

out = {"assumptions": {"deposit_principal_usd": 10000, "note": "Illustrative nominal rates; not current bank offers."}}

# Scenario 1: savings, 5.00% nominal
s = {}
for label, n in (("annual", 1), ("monthly", 12), ("daily_365", 365)):
    apy = apy_from_nominal(0.05, n)
    s[label] = {"apy_pct": round(apy * 100, 3), "interest_year_usd": round(10000 * apy, 2)}
out["savings_5pct_nominal"] = s

# Scenario 2: credit card, 24% APR, monthly periodic rate 2%
card_eff = apy_from_nominal(0.24, 12)
out["card_24pct_apr_monthly"] = {
    "monthly_rate_pct": 2.0,
    "effective_annual_pct": round(card_eff * 100, 2),
    "interest_on_10000_carried_12_months_usd": round(10000 * card_eff, 2),
    "interest_if_apr_taken_literally_usd": 2400.00,
}

# Scenario 3: loan 6% rate with 1% origination fee, 5-year, $10,000 amount, monthly payments.
P, r, years, fee = 10000.0, 0.06, 5, 0.01
n = years * 12
i = r / 12
pmt = P * i / (1 - (1 + i) ** -n)
net = P - P * fee  # borrower receives net of fee
# solve monthly rate j so that PV of payments at j = net (bisection)
lo, hi = 0.0, 0.05
for _ in range(200):
    mid = (lo + hi) / 2
    pv = pmt * (1 - (1 + mid) ** -n) / mid
    if pv > net:
        lo = mid
    else:
        hi = mid
j = (lo + hi) / 2
out["loan_6pct_rate_1pct_fee_5yr"] = {
    "monthly_payment_usd": round(pmt, 2),
    "fee_usd": round(P * fee, 2),
    "amount_received_usd": round(net, 2),
    "total_paid_usd": round(pmt * n, 2),
    "stated_rate_pct": 6.0,
    "apr_pct_nominal_actuarial": round(j * 12 * 100, 3),
}

# Boundary / counterexample: gap shrinks at low rates
b = {}
for rate in (0.01, 0.05, 0.10, 0.24):
    b[f"{int(rate*100)}pct"] = {"apy_monthly_pct": round(apy_from_nominal(rate, 12) * 100, 3),
                               "gap_pct_points": round((apy_from_nominal(rate, 12) - rate) * 100, 3)}
out["gap_by_rate_monthly"] = b

# Counterexample: account A 4.95% nominal compounded daily vs account B 5.00% APY? compare APY
a_apy = apy_from_nominal(0.0495, 365)
out["counterexample_compare_like_with_like"] = {
    "account_a_apr_style_rate_pct": 4.95, "account_a_compounding": "daily", "account_a_apy_pct": round(a_apy * 100, 3),
    "account_b_quoted_apy_pct": 5.00,
    "winner_by_apy": "B" if 5.00 > a_apy * 100 else "A",
    "naive_winner_if_comparing_4.95_apr_to_5.00_apy_as_same_thing": "B",
    "interest_gap_on_10000_usd": round(10000 * (0.05 - a_apy), 2),
}

# Round 2 additions
out["card_29pct_apr_monthly"] = {
    "monthly_rate_pct": round(29 / 12, 4),
    "effective_annual_pct": round(apy_from_nominal(0.29, 12) * 100, 2),
    "interest_on_10000_carried_12_months_usd": round(10000 * apy_from_nominal(0.29, 12), 2),
    "interest_if_apr_taken_literally_usd": 2900.00,
}
out["loan_fee_disclosure"] = {"origination_fee_pct": 1.0, "origination_fee_usd": 100.0, "principal_usd": 10000, "proceeds_usd": 9900.0,
                              "term_months": 60, "note_rate_pct": 6.0, "payment_usd": round(pmt, 2)}
# Fee flip: $1,000 balance, 5.00% APY with $12 monthly fee vs 4.50% APY fee-free
a_int = 1000 * 0.05; a_fee = 12 * 12
b_int = 1000 * 0.045
out["fee_flip_condition"] = {"balance_usd": 1000, "account_a_apy_pct": 5.00, "account_a_monthly_fee_usd": 12, "account_a_interest_usd": a_int,
                             "account_a_fees_usd": a_fee, "account_a_net_usd": round(a_int - a_fee, 2),
                             "account_b_apy_pct": 4.50, "account_b_fees_usd": 0, "account_b_net_usd": round(b_int, 2)}
print(json.dumps(out, indent=2))
