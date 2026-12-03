#!/usr/bin/env python3
"""Effective annualized cost of splitting rent. Fee inputs are as reported by NCLC (comments dated 2026, quoting Flex and Livble pages);
simple-interest annualization: fees / deferred_amount * 365 / days_deferred. Credit-card comparator uses a stated APR assumption."""
import json, sys
def apr(fee, deferred, days): return fee / deferred * 365 / days * 100
def flex(rent, defer, days, card=False):
    f = 5.99 + 0.005 * rent + 0.03 * defer + (0.025 * rent if card else 0)
    return f
out = {"inputs": {"flex_fees": "5.99 subscription + 0.5% processing on full rent + 3% split fee on deferred portion (NCLC, 2026)",
                  "livble_fees": "$30 split on day 1, $35 day 2-3, $40 day 4+ (NCLC, 2026)", "cc_apr_assumption": 21.0, "pal_apr_ceiling": 28.0}, "cases": []}
for rent, defer, days in ((1400, 700, 27), (1400, 700, 14), (2000, 1000, 27), (840, 420, 14), (1500, 750, 14)):
    f = flex(rent, defer, days)
    out["cases"].append({"product": "Flex", "rent": rent, "deferred": defer, "days": days, "fees": round(f, 2), "apr_pct": round(apr(f, defer, days), 1),
        "credit_card_interest_same_deferral": round(defer * 0.21 * days / 365, 2), "pal_interest_max_same_deferral": round(defer * 0.28 * days / 365, 2)})
for rent, defer, days, fee in ((1500, 750, 14, 30), (1500, 750, 14, 35), (1500, 750, 14, 40), (1500, 750, 27, 30)):
    out["cases"].append({"product": "Livble", "rent": rent, "deferred": defer, "days": days, "fees": fee, "apr_pct": round(apr(fee, defer, days), 1),
        "credit_card_interest_same_deferral": round(defer * 0.21 * days / 365, 2), "pal_interest_max_same_deferral": round(defer * 0.28 * days / 365, 2)})
# Annual cost if used every month
f = flex(1400, 700, 27); out["annual_if_monthly"] = {"flex_1400_rent_split_700": round(f * 12, 2), "livble_30_fee": 360, "livble_40_fee": 480}
json.dump(out, open(sys.argv[1], "w"), indent=1)
for c in out["cases"]: print(c)
print(out["annual_if_monthly"])
