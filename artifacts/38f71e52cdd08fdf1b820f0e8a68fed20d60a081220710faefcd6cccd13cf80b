// Raise engine — standalone. New pay = current pay x (1 + raise%) for a percent raise, or current pay + the
// dollar amount for a dollar raise. The real change compares the raise with an inflation rate:
//   real change = (1 + raise%) / (1 + inflation%) - 1.
// The default inflation rate is the Bureau of Labor Statistics CPI-U all-items change over the 12 months
// ending November 2026 (3.7 percent, not seasonally adjusted). All figures are gross pay before tax.

/** BLS CPI-U, all items, 12 months ending November 2026, before seasonal adjustment. */
export const BLS_CPI_12MO_PCT = 3.7;
/** BLS Employment Cost Index, wages and salaries, 12 months ending September 2026. */
export const BLS_ECI_WAGES_12MO_PCT = 3.1;

export const PAY_PERIODS = [
  { id: 52, label: "Weekly (52)" },
  { id: 26, label: "Every two weeks (26)" },
  { id: 24, label: "Twice a month (24)" },
  { id: 12, label: "Monthly (12)" },
] as const;

export interface RaiseInput {
  basis: "annual" | "hourly";
  /** Annual salary in dollars, or hourly wage in dollars. */
  pay: number;
  hoursPerWeek: number;
  kind: "percent" | "dollar";
  /** Percent or dollar amount, always entered as a positive number. */
  amount: number;
  /** "up" for a raise, "down" for a pay cut. */
  direction: "up" | "down";
  periodsPerYear: number;
  /** Number of yearly raises of the same size (1 = just one raise). */
  years: number;
  inflationPct: number;
}

export interface RaiseYear {
  year: number;
  annualPay: number;
  /** Pay in today's dollars after removing inflation for that many years. */
  realAnnualPay: number;
}

export interface RaiseResult {
  valid: boolean;
  currentAnnual: number;
  newAnnual: number;
  annualGain: number;
  perPaycheckGain: number;
  newPerPaycheck: number;
  raisePct: number;
  newHourly: number | null;
  /** Real (inflation-adjusted) change of the first raise, in percent. */
  realChangePct: number;
  /** Projection year 0 is today; year k is after k raises. */
  projection: RaiseYear[];
}

const EMPTY: RaiseResult = {
  valid: false, currentAnnual: 0, newAnnual: 0, annualGain: 0, perPaycheckGain: 0, newPerPaycheck: 0,
  raisePct: 0, newHourly: null, realChangePct: 0, projection: [],
};

export function computeRaise(input: RaiseInput): RaiseResult {
  const { basis, pay, hoursPerWeek, kind, amount, direction, periodsPerYear, years, inflationPct } = input;
  if (!(pay > 0) || !(periodsPerYear > 0) || (basis === "hourly" && !(hoursPerWeek > 0))) return EMPTY;
  const sign = direction === "down" ? -1 : 1;
  const annualFactor = basis === "hourly" ? hoursPerWeek * 52 : 1;
  const currentAnnual = pay * annualFactor;

  // Pay cannot fall below zero, so a cut of 100 percent or more leaves zero pay.
  const step = (p: number): number =>
    Math.max(0, kind === "percent" ? p * (1 + (sign * Math.max(amount, 0)) / 100) : p + sign * Math.max(amount, 0));

  const newPay = step(pay);
  const newAnnual = newPay * annualFactor;
  const annualGain = newAnnual - currentAnnual;
  const raisePct = (annualGain / currentAnnual) * 100;
  const infl = inflationPct / 100;
  const realChangePct = ((1 + raisePct / 100) / (1 + infl) - 1) * 100;

  const horizon = Math.max(1, Math.min(Math.round(years), 40));
  const projection: RaiseYear[] = [{ year: 0, annualPay: currentAnnual, realAnnualPay: currentAnnual }];
  let p = pay;
  for (let k = 1; k <= horizon; k++) {
    p = step(p);
    const annual = p * annualFactor;
    projection.push({ year: k, annualPay: annual, realAnnualPay: annual / Math.pow(1 + infl, k) });
  }

  return {
    valid: true,
    currentAnnual,
    newAnnual,
    annualGain,
    perPaycheckGain: annualGain / periodsPerYear,
    newPerPaycheck: newAnnual / periodsPerYear,
    raisePct,
    newHourly: basis === "hourly" ? newPay : null,
    realChangePct,
    projection,
  };
}
