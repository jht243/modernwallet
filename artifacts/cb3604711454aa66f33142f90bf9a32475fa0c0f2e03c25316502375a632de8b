// Historical inflation engine (autocomplete pass 2026-12-09). Equivalent amount = amount x (CPI of end year / CPI of start year),
// using annual-average CPI-U from ./cpi-history. Annual averages only: not month-specific, not a contract escalator.
import { CPI_BY_YEAR, CPI_FIRST_YEAR, CPI_LAST_YEAR } from "./cpi-history";

export interface HistoricalInput {
  amount: number;
  startYear: number;
  endYear: number;
  /** Optional salary in the start year and in the end year. */
  salaryThen: number;
  salaryNow: number;
}
export interface HistoricalResult {
  ratio: number;
  equivalent: number;
  cumulativePct: number;
  annualizedPct: number | null;
  startCpi: number;
  endCpi: number;
  /** Salary the start-year pay would need to be to hold the same buying power in the end year. */
  salaryNeeded: number | null;
  /** Real change of the end-year salary versus the start-year salary, in percent. */
  salaryRealPct: number | null;
}
export const HISTORICAL_DEFAULTS: HistoricalInput = { amount: 100, startYear: 2000, endYear: 2025, salaryThen: 0, salaryNow: 0 };

export function clampYear(y: number): number {
  const n = Math.round(Number.isFinite(y) ? y : CPI_LAST_YEAR);
  return Math.min(CPI_LAST_YEAR, Math.max(CPI_FIRST_YEAR, n));
}

export function computeHistorical(i: HistoricalInput): HistoricalResult | null {
  const s = CPI_BY_YEAR[clampYear(i.startYear)];
  const e = CPI_BY_YEAR[clampYear(i.endYear)];
  if (!(i.amount > 0) || !s || !e) return null;
  const ratio = e / s;
  const span = Math.abs(clampYear(i.endYear) - clampYear(i.startYear));
  const salaryNeeded = i.salaryThen > 0 ? i.salaryThen * ratio : null;
  return {
    ratio,
    equivalent: i.amount * ratio,
    cumulativePct: (ratio - 1) * 100,
    annualizedPct: span > 0 ? (Math.pow(ratio, 1 / span) - 1) * 100 : null,
    startCpi: s,
    endCpi: e,
    salaryNeeded,
    salaryRealPct: salaryNeeded && i.salaryNow > 0 ? (i.salaryNow / salaryNeeded - 1) * 100 : null,
  };
}
