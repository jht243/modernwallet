#!/usr/bin/env python3
"""Modeled variable-rate cost of a Fed move. Deterministic, no randomness.
extra per year = balance * basis_points / 10000 * pass_through."""
import json, pathlib
BAL = {"savings_10000": 10000, "heloc_20000": 20000, "card_6000": 6000, "arm_300000": 300000}
SCEN_BP = [0, 25, 50]
out = {"units": "USD per year; basis points (bp); 100 bp = 1 percentage point", "formula": "balance * bp / 10000 * pass_through", "table": {}, "sensitivity": {}}
for k, b in BAL.items():
    out["table"][k] = {str(bp): round(b * bp / 10000, 2) for bp in SCEN_BP}
out["sensitivity"]["savings_half_pass_through_25bp"] = round(10000 * 25 / 10000 * 0.5, 2)
# straight-line paydown over 3 months: average balance is half, held 3 of 12 months
out["sensitivity"]["card_repaid_in_3_months_25bp"] = round(6000 * 25 / 10000 * 3 / 12 / 2, 2)
out["sensitivity"]["arm_inside_fixed_period_25bp"] = 0.0
# Fed SEP (Dec 9 2026, Table 1) medians for the federal funds rate midpoint, percent
sep = {"end_2026": 4.1, "end_2027": 4.6}
out["sep_gap_percentage_points"] = round(sep["end_2027"] - sep["end_2026"], 2)
out["sep_gap_bp"] = round(out["sep_gap_percentage_points"] * 100)
out["sep_gap_extra_usd_per_year"] = {"heloc_20000": 20000 * out["sep_gap_bp"] / 10000, "card_6000": 6000 * out["sep_gap_bp"] / 10000}
out["target_range_after_dec9"] = "4 to 4-1/4 percent"
pathlib.Path(__file__).with_name("output.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
