// HSA tax-saving and balance engine (autocomplete pass 2026-12-09).
// Sources: IRS Publication 969 (2025 edition on irs.gov; its tip gives the 2026 limits): 2026 HSA limit $4,400 self-only, $8,750 family,
// +$1,000 at age 55 or older; HDHP minimum deductible $1,700 / $3,400. IRS Publication 15 (2026): HSA contributions made through a section 125
// cafeteria plan are not subject to employment (FICA) taxes; direct deposits you deduct on your own return are not.
// Saving = contribution x (federal marginal rate + state rate + 7.65% FICA when payroll-deducted). The 7.65% is 6.2% Social Security + 1.45% Medicare;
// the Social Security part stops above the wage base, so high earners over $184,500 save only 1.45% there (not modeled; disclosed on the page).
// Balance assumes the full contribution is made at the start of each year and compounds annually. Taxable comparison: the same out-of-pocket cost invested
// in a taxable account, with a 15% federal long-term gains tax on the gain at the end (assumption).
export type HsaCoverage = "self" | "family";
export const HSA_LIMIT_2026: Record<HsaCoverage, number> = { self: 4400, family: 8750 };
export const HSA_CATCH_UP = 1000;
export const FICA_RATE = 0.0765;
export const TAXABLE_GAINS_RATE = 0.15;

export interface HsaInput {
  coverage: HsaCoverage;
  age55: boolean;
  contribution: number;
  fedBracketPct: number;
  stateRatePct: number;
  payroll: boolean;
  returnPct: number;
  years: number;
}
export const HSA_DEFAULTS: HsaInput = { coverage: "self", age55: false, contribution: 4400, fedBracketPct: 22, stateRatePct: 0, payroll: true, returnPct: 7, years: 20 };

export function hsaLimit(coverage: HsaCoverage, age55: boolean): number {
  return HSA_LIMIT_2026[coverage] + (age55 ? HSA_CATCH_UP : 0);
}
export interface HsaResult {
  limit: number;
  contribution: number;
  overLimit: boolean;
  savingRate: number;
  yearSaving: number;
  federalSaving: number;
  ficaSaving: number;
  stateSaving: number;
  /** HSA balance after `years` when nothing is withdrawn. */
  balanceInvest: number;
  /** Total tax saved over the period (flat contribution each year). */
  totalSaving: number;
  /** Out-of-pocket cost per year after the first-year saving. */
  netCostPerYear: number;
  /** Taxable-account balance after tax if the same net cost were invested instead. */
  taxableAfterTax: number;
  /** Mix: half spent on medical costs each year, half left to grow. */
  balanceMix: number;
}
export function fvStartOfYear(c: number, r: number, n: number): number {
  if (n <= 0) return 0;
  if (r === 0) return c * n;
  return c * ((Math.pow(1 + r, n) - 1) / r) * (1 + r);
}
export function computeHsa(i: HsaInput): HsaResult | null {
  if (!(i.contribution > 0)) return null;
  const limit = hsaLimit(i.coverage, i.age55);
  const c = Math.min(i.contribution, limit);
  const r = Math.max(0, i.returnPct) / 100;
  const n = Math.max(0, Math.round(i.years));
  const fed = c * (i.fedBracketPct / 100);
  const state = c * (i.stateRatePct / 100);
  const fica = i.payroll ? c * FICA_RATE : 0;
  const yearSaving = fed + state + fica;
  const balanceInvest = fvStartOfYear(c, r, n);
  const netCost = c - yearSaving;
  const taxableGross = fvStartOfYear(netCost, r, n);
  const taxableGain = Math.max(0, taxableGross - netCost * n);
  return {
    limit,
    contribution: c,
    overLimit: i.contribution > limit,
    savingRate: c > 0 ? yearSaving / c : 0,
    yearSaving,
    federalSaving: fed,
    ficaSaving: fica,
    stateSaving: state,
    balanceInvest,
    totalSaving: yearSaving * n,
    netCostPerYear: netCost,
    taxableAfterTax: taxableGross - taxableGain * TAXABLE_GAINS_RATE,
    balanceMix: fvStartOfYear(c / 2, r, n),
  };
}
