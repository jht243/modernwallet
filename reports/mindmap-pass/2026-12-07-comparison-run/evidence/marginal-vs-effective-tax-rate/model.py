"""Deterministic marginal vs effective rate model, 2026 single brackets (Rev. Proc. 2025-32 Table 3)."""
import json
BR = [(12400, .10), (50400, .12), (105700, .22), (201775, .24), (256225, .32), (640600, .35), (float("inf"), .37)]

def tax(ti):
    t, lo = 0.0, 0.0
    for hi, r in BR:
        if ti > lo:
            t += (min(ti, hi) - lo) * r
        lo = hi
    return t

def marginal(ti):
    lo = 0
    for hi, r in BR:
        if ti <= hi:
            return r
    return BR[-1][1]

out = {"assumptions": {"filer": "single", "tax_year": 2026, "scope": "federal ordinary income tax on taxable income only; excludes FICA, state tax, credits, capital gains"}}
sc = {}
for ti in (40000, 100000, 250000):
    t = tax(ti)
    sc[str(ti)] = {"tax_usd": round(t, 2), "effective_pct": round(t / ti * 100, 2), "marginal_pct": round(marginal(ti) * 100, 1),
                   "tax_on_next_1000_usd": round(tax(ti + 1000) - t, 2)}
out["scenarios"] = sc
# threshold: $1 over bracket line does not re-tax earlier income
t_a, t_b = tax(105700), tax(105701)
out["threshold_check"] = {"tax_at_105700_usd": round(t_a, 2), "tax_at_105701_usd": round(t_b, 2), "increase_usd": round(t_b - t_a, 2)}
# counterexample: using marginal as whole-bill estimate at 100k
out["counterexample"] = {"naive_22pct_times_100000_usd": 22000.0, "actual_tax_usd": round(tax(100000), 2), "overstatement_usd": round(22000 - tax(100000), 2)}

# Round 2 additions
MFJ = [(24800, .10), (100800, .12), (211400, .22), (403550, .24), (512450, .32), (768700, .35), (float("inf"), .37)]
def tax_mfj(ti):
    t, lo = 0.0, 0.0
    for hi, r in MFJ:
        if ti > lo:
            t += (min(ti, hi) - lo) * r
        lo = hi
    return t
ti = 200000
out["mfj_row"] = {"taxable_income_usd": ti, "tax_usd": round(tax_mfj(ti), 2), "effective_pct": round(tax_mfj(ti) / ti * 100, 2),
                  "marginal_pct": 22.0, "tax_on_next_1000_usd": round(tax_mfj(ti + 1000) - tax_mfj(ti), 2)}
eff = round(tax(100000) / 100000 * 100, 2)
out["pretax_contribution_5000"] = {"taxable_income_usd": 100000, "contribution_usd": 5000,
    "tax_saved_actual_usd": round(tax(100000) - tax(95000), 2),
    "estimate_using_effective_rate_usd": round(5000 * eff / 100, 2), "effective_rate_used_pct": eff,
    "understatement_usd": round((tax(100000) - tax(95000)) - round(5000 * eff / 100, 2), 2)}
out["avoid_22pct_bracket"] = {"taxable_income_usd": 60000, "deduction_usd": 9600, "taxable_after_usd": 50400,
    "tax_before_usd": round(tax(60000), 2), "tax_after_usd": round(tax(50400), 2), "tax_saved_usd": round(tax(60000) - tax(50400), 2)}
out["phaseout_note"] = {"adoption_credit_magi_start_usd": 265080, "adoption_credit_magi_end_usd": 305080}
print(json.dumps(out, indent=2))
