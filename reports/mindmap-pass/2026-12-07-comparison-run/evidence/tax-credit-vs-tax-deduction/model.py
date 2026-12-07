"""Deterministic credit vs deduction model, 2026 single-filer brackets (Rev. Proc. 2025-32 Table 3)."""
import json
BR = [(12400, .10), (50400, .12), (105700, .22), (201775, .24), (256225, .32), (640600, .35), (float("inf"), .37)]

def tax(ti):
    t, lo = 0.0, 0.0
    for hi, r in BR:
        if ti > lo:
            t += (min(ti, hi) - lo) * r
        lo = hi
    return t

out = {"assumptions": {"filer": "single", "tax_year": 2026, "amount_usd": 1000,
                       "deduction_treated_as_reducing_taxable_income_when_itemized_or_above_the_line": True}}
cases = {}
for ti_after, label in ((30000, "12pct_bracket"), (80000, "22pct_bracket"), (150000, "24pct_bracket")):
    # taxable income BEFORE the $1,000 deduction = ti_after + 1000
    base = tax(ti_after + 1000)
    ded = tax(ti_after)
    cases[label] = {"taxable_income_before_usd": ti_after + 1000,
                    "tax_before_usd": round(base, 2),
                    "saved_by_1000_deduction_usd": round(base - ded, 2),
                    "saved_by_1000_credit_usd": 1000 if base >= 1000 else round(base, 2),
                    "credit_minus_deduction_usd": round(1000 - (base - ded), 2)}
out["scenarios"] = cases
out["nonrefundable_cap"] = {"tax_owed_usd": 400, "credit_usd": 1000, "saved_if_nonrefundable_usd": 400, "saved_if_fully_refundable_usd": 1000}
out["standard_deduction_counterexample"] = {
    "standard_deduction_single_2026_usd": 16100,
    "itemized_total_usd": 12000, "extra_charity_usd": 1000,
    "itemized_after_extra_usd": 13000, "benefit_of_itemizing_usd": 0,
    "note": "itemized total stays below standard deduction, so a $1,000 itemized deduction saves $0"}
out["breakeven_rate_for_equal_savings_pct"] = 100.0

# Round 2 additions
MFJ = [(24800, .10), (100800, .12), (211400, .22), (403550, .24), (512450, .32), (768700, .35), (float("inf"), .37)]
def tax_mfj(ti):
    t, lo = 0.0, 0.0
    for hi, r in MFJ:
        if ti > lo:
            t += (min(ti, hi) - lo) * r
        lo = hi
    return t
ti = 151000
out["mfj_row"] = {"taxable_income_before_usd": ti, "tax_before_usd": round(tax_mfj(ti), 2),
                  "saved_by_1000_deduction_usd": round(tax_mfj(ti) - tax_mfj(ti - 1000), 2),
                  "same_income_single_saved_usd": round(tax(ti) - tax(ti - 1000), 2),
                  "saved_by_1000_credit_usd": 1000}
out["above_the_line_vs_itemized"] = {
    "standard_deduction_single_2026_usd": 16100, "itemized_total_usd": 12000,
    "extra_itemized_usd": 1000, "extra_itemized_saves_usd": 0,
    "above_the_line_ira_or_hsa_usd": 1000, "taxable_income_before_usd": 31000,
    "above_the_line_saves_at_12pct_usd": round(tax(31000) - tax(30000), 2),
    "above_the_line_saves_at_22pct_usd": round(tax(81000) - tax(80000), 2)}
out["partly_refundable_credit"] = {
    "credit_max_usd": 17670, "refundable_portion_usd": 5120, "tax_owed_usd": 3000,
    "nonrefundable_portion_usd": 17670 - 5120,
    "benefit_modeled_usd": 3000 + 5120,
    "note": "nonrefundable portion offsets tax owed only; any leftover credit is not modeled"}
out["phaseouts"] = {"adoption_credit_magi_start_usd": 265080, "adoption_credit_magi_end_usd": 305080,
                    "senior_deduction_usd": 6000, "senior_deduction_phaseout_start_single_usd": 75000,
                    "senior_deduction_phaseout_start_joint_usd": 150000,
                    "senior_deduction_saves_at_12pct_usd": 720, "senior_deduction_saves_at_22pct_usd": 1320}
out["four_thousand_deduction"] = {"saves_12pct_usd": 480, "saves_22pct_usd": 880, "saves_24pct_usd": 960}
print(json.dumps(out, indent=2))
