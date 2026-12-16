#!/usr/bin/env python3
"""Lease vs buy model for /auto-loan/lease-vs-buy-calculator/ (Mindmap 2026-12-16, rev 2 after CR-4).
Reg M 12 CFR 1013.4 (saved research/sources/reg-m-1013-4.txt) defines the DISCLOSURE terms only: adjusted capitalized cost,
residual value, depreciation and any amortized amounts (= adjusted cap cost - residual), rent charge (= total of base periodic
payments minus depreciation and amortized amounts). The payment formula below (rent charge = (adjusted cap cost + residual) x
money factor; APR equivalent = money factor x 2,400) is the standard industry lease-payment calculation, NOT Regulation M text.
Left out on purpose: opportunity cost of the cash tied up in the down payment on either side, mileage/wear/disposition charges,
insurance differences, early termination. Purchase sales tax is an input (0 in the worked example)."""
import json, os

def pmt(p, apr, n):
    r = apr / 12
    return p / n if r == 0 else p * r / (1 - (1 + r) ** -n)

def lease_vs_buy(price, cap_reduction, residual_pct, mf, term, fees_lease, lease_tax_pct,
                 down, apr, loan_term, fees_buy, buy_tax_pct, resale_pct, hold):
    resid = price * residual_pct / 100; adj_cap = price - cap_reduction
    dep = (adj_cap - resid) / term; rent = (adj_cap + resid) * mf
    pay = dep + rent; pay_tax = pay * (1 + lease_tax_pct / 100)
    lease_total = cap_reduction + fees_lease + pay_tax * term
    tax_buy = price * buy_tax_pct / 100
    loan = price + tax_buy - down
    lp = pmt(loan, apr, loan_term); r = apr / 12; bal = loan
    for _ in range(hold): bal = bal * (1 + r) - lp
    resale = price * resale_pct / 100
    cash_out = down + fees_buy + lp * hold
    buy_total = cash_out - (resale - bal)
    be_resale = ((cash_out - lease_total) + bal) / price * 100
    return {"price": price, "resale_pct": resale_pct, "lease_payment": round(pay, 2), "lease_depreciation_part": round(dep, 2),
            "lease_rent_charge": round(rent, 2), "apr_equivalent_pct": round(mf * 2400, 2), "lease_total_cost": round(lease_total, 2),
            "loan_payment": round(lp, 2), "loan_balance_at_hold_end": round(bal, 2), "assumed_resale": round(resale, 2),
            "buy_net_cost": round(buy_total, 2), "buy_minus_lease": round(buy_total - lease_total, 2),
            "break_even_resale_pct": round(be_resale, 2), "break_even_resale_dollars": round(be_resale / 100 * price, 2)}

args = dict(price=35000, cap_reduction=3000, residual_pct=60, mf=0.0025, term=36, fees_lease=1000, lease_tax_pct=0,
            down=3000, apr=0.065, loan_term=60, fees_buy=1000, buy_tax_pct=0, hold=36)
out = {"inputs": {**args, "units": "USD, months"},
       "scenarios": [lease_vs_buy(resale_pct=rp, **args) for rp in (50, 58, 66)],
       "boundary_with_6pct_purchase_tax": lease_vs_buy(resale_pct=58, **dict(args, buy_tax_pct=6)),
       "boundary_zero_money_factor": lease_vs_buy(resale_pct=58, **dict(args, mf=0.0)),
       "counterexample": {"case": "Car resells above the break-even percent, or you keep it far past the lease term",
                          "note": "Buying wins when resale is above about 59.5% of price in the worked example."}}
json.dump(out, open(os.path.join(os.path.dirname(__file__), "output.json"), "w"), indent=2)
print(json.dumps(out, indent=2))
