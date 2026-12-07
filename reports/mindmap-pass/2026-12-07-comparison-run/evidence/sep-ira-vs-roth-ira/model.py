"""Deterministic SEP vs Roth model. 2026 limits from IRS pages saved in research/sources. No conversion of net profit to eligible compensation is attempted (see Publication 560)."""
import json
ROTH_LIMIT = 7500
SINGLE_PHASEOUT = (153000, 168000)
out = {"assumptions": {"sep_cap_pct_of_eligible_compensation": 25, "roth_limit_2026_usd": ROTH_LIMIT, "single_roth_phaseout_2026_usd": SINGLE_PHASEOUT,
       "note": "Eligible compensation is an input, not derived from net profit. Marginal rates 22% and 24% are illustrative. Single filer. Federal only."}}
sc = {}
for name, comp, rate, magi in (("s1", 40000, 0.22, 40000), ("s2", 80000, 0.22, 80000), ("s3", 160000, 0.24, 160000)):
    sep = 0.25 * comp
    roth_status = "full" if magi <= SINGLE_PHASEOUT[0] else ("none" if magi >= SINGLE_PHASEOUT[1] else "reduced (inside phase-out range)")
    sc[name] = {"eligible_compensation_usd": comp, "sep_max_contribution_usd": sep, "marginal_rate_pct": int(rate * 100),
                "sep_tax_saved_now_usd": round(sep * rate, 2), "roth_limit_usd": ROTH_LIMIT, "roth_eligibility_at_magi": roth_status,
                "roth_tax_saved_now_usd": 0, "roth_magi_assumed_usd": magi}
out["scenarios"] = sc
# Rate-flip counterexample, per $7,500 of pre-tax SEP money vs the same take-home cost into a Roth, before any growth
now = 0.22
cost = round(ROTH_LIMIT * (1 - now), 2)      # after-tax cost of $7,500 deductible contribution at 22%
flip = {}
for ret in (0.12, 0.22, 0.32):
    flip[f"retirement_rate_{int(ret*100)}"] = {"sep_after_tax_value_usd": round(ROTH_LIMIT * (1 - ret), 2), "roth_value_for_same_take_home_cost_usd": cost}
out["rate_flip_per_7500"] = {"deduction_rate_now_pct": 22, "take_home_cost_usd": cost, "cases": flip,
                              "note": "Same take-home cost today. Values shown before any investment growth; growth multiplies both sides equally."}
# Round 2 additions: dollar ceiling, converted self-employed example, SE tax inputs
LIMIT_415C = 72000; COMP_CAP = 360000; SEP_MIN_COMP = 800
def sep_cap(comp): return min(0.25 * min(comp, COMP_CAP), LIMIT_415C)
out["dollar_ceiling_2026"] = {"annual_limit_usd": LIMIT_415C, "compensation_cap_usd": COMP_CAP, "sep_minimum_compensation_usd": SEP_MIN_COMP,
    "rule": "lesser of 25% of compensation or $72,000 (IRS SEP contribution limits page); compensation counted is limited to $360,000 (Notice 2025-67)"}
out["high_earner_row"] = {"eligible_compensation_usd": 300000, "twenty_five_pct_usd": 0.25 * 300000, "sep_max_contribution_usd": sep_cap(300000),
    "sep_tax_saved_now_at_24pct_usd": round(sep_cap(300000) * 0.24, 2), "capped_by": "dollar ceiling"}
def self_employed(net):
    se_tax = net * 0.9235 * 0.153        # 15.3% on 92.35% of net earnings, below the 2026 social security wage base of $184,500
    comp_before = net - se_tax / 2
    c = 0.25 * comp_before / 1.25        # c = 0.25 * (comp_before - c)
    return {"net_profit_usd": net, "se_tax_usd": round(se_tax, 2), "half_se_tax_usd": round(se_tax / 2, 2),
            "eligible_compensation_usd": round(comp_before - c, 2), "sep_max_contribution_usd": round(c, 2),
            "effective_pct_of_net_profit": round(c / net * 100, 2), "naive_25pct_of_net_usd": 0.25 * net}
out["converted_self_employed_example"] = self_employed(80000)
out["converted_self_employed_example_160k"] = self_employed(160000)
print(json.dumps(out, indent=2))
