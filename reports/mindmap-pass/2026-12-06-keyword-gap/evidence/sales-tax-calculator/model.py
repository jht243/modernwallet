#!/usr/bin/env python3
"""Independent sales-tax model for /sales-tax-calculator/. Pure decimal arithmetic on explicit scenario inputs."""
import json, os
from decimal import Decimal as D, ROUND_HALF_UP

def c(x): return x.quantize(D("0.01"), rounding=ROUND_HALF_UP)

def add(price, rate_pct, qty=1):
    price = D(str(price)); r = D(str(rate_pct)) / 100
    sub = price * qty; tax = c(sub * r); unit = c(price * r) * qty
    return {"pricePerItem": str(price), "ratePct": str(rate_pct), "quantity": qty, "preTax": str(c(sub)), "tax": str(tax), "total": str(c(sub) + tax), "taxIfRoundedPerItem": str(unit)}

def remove(total, rate_pct):
    total = D(str(total)); r = D(str(rate_pct)) / 100
    pre = c(total / (1 + r))
    return {"totalPaid": str(total), "ratePct": str(rate_pct), "preTax": str(pre), "tax": str(total - pre)}

res = {
    "method": "add: tax = round(price x rate, cents), total = price + tax. remove: pre-tax = round(total / (1 + rate), cents), tax = total - pre-tax. Rate is the reader's combined state+local rate; no rates stored.",
    "units": "US dollars; percent",
    "sameItemThreeRates": [add(200, 4), add(200, 7), add(200, 10)],
    "reverse": [remove(107, 7), remove(10, 8.875)],
    "stackedRate": [add(19.99, 8.875)],
    "roundingCase": [add(0.99, 8.25, 3)],
    "exemptCounterexample": {"note": "A $200 purchase of an item exempt in the buyer's state owes $0 tax, so a calculator that applies the combined rate overstates the total by the tax shown above (e.g. $14.00 at 7%).", "overstatementAt7Pct": str(c(D("200") * D("0.07")))},
}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f:
    json.dump(res, f, indent=2)
print(json.dumps(res, indent=1))
