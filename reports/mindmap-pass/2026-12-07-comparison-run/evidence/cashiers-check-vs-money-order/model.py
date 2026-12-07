"""Deterministic payment-instrument fee/cap model. USPS fees from usps.com money orders page; bank fees unsourced and not modeled."""
import json
CAP = 1000.0
def usps_fee(amount):
    if amount <= 0 or amount > CAP: return None
    return 2.65 if amount <= 500 else 3.75
def orders_needed(amount):
    import math
    return math.ceil(amount / CAP)
out = {"assumptions": {"usps_cap_per_order_usd": CAP, "usps_fee_tiers_usd": {"0.01-500.00": 2.65, "500.01-1000.00": 3.75},
       "bank_cashiers_check_fee": "bank-specific, not sourced, not modeled", "note": "Fees from usps.com/shop/money-orders.htm retrieved 2026-12-07."}}
sc = {}
for name, amt in (("rent_deposit_400", 400.0), ("security_deposit_1000", 1000.0), ("car_down_payment_8000", 8000.0)):
    n = orders_needed(amt)
    if amt <= CAP:
        total = usps_fee(amt)
    else:
        total = round(n * usps_fee(CAP), 2)
    sc[name] = {"amount_usd": amt, "single_usps_order_possible": amt <= CAP, "usps_orders_needed": n,
                "usps_total_fees_usd": total}
out["scenarios"] = sc
out["breakeven"] = {"car_down_payment_8000_usps_fees_usd": sc["car_down_payment_8000"]["usps_total_fees_usd"],
                    "note": "A bank cashier's check fee under this total would be cheaper; bank fees are bank-specific."}
out["regulation_cc_availability"] = {"usps_money_order_in_person_payee_account": "next business day",
    "cashiers_check_in_person_payee_account": "next business day", "not_in_person": "second business day",
    "source": "12 CFR 229.10(c)(1)(ii),(v) and (c)(2)"}
print(json.dumps(out, indent=2))
