// APR engine (keyword-gap pass 2026-12-06). Computes the annual percentage rate of a closed-end loan with level
// monthly payments and prepaid finance charges, using the actuarial method in Regulation Z, 12 CFR Part 1026,
// Appendix J (https://www.consumerfinance.gov/rules-policy/regulations/1026/j/ ; text captured to
// reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/ecfr-1026-app-j.txt):
//   amount financed A = loan amount - prepaid finance charges
//   A = sum_{t=1..n} P / (1 + i)^t, where i is the monthly unit-period rate and P the level payment
//   APR = 12 x i  (App J (b)(1): unit-period rate times unit-periods per year)
// Assumptions: n equal monthly payments, first payment one full month after consummation, all months equal
// (App J (b)(3)(iv)), no odd first period, fixed rate, no payment-protection add-ons, no rounding tolerance applied.
// "Effective rate if repaid early" is NOT a Regulation Z figure: it is the same equation with a payoff of the
// remaining balance after h payments, shown as our own sensitivity measure.

export const MAX_TERM_MONTHS = 480;
export const MAX_NOTE_RATE_PCT = 60;

export interface AprInput {
  /** "rate": reader knows the note rate; "payment": reader knows the monthly payment and wants the implied rate. */
  mode: "rate" | "payment";
  /** Loan amount (principal on the note). */
  amount: number;
  /** Note (interest) rate, percent per year. Used when mode = "rate". */
  noteRatePct: number;
  /** Level monthly payment. Used when mode = "payment". */
  payment: number;
  termMonths: number;
  /** Prepaid finance charges (points, origination fee) deducted from the proceeds. */
  fees: number;
  /** Months the loan is actually held before payoff (1 to termMonths). */
  holdMonths: number;
}

export interface AprResult {
  amount: number;
  amountFinanced: number;
  termMonths: number;
  noteRatePct: number;
  payment: number;
  totalPayments: number;
  /** Interest over the term plus prepaid finance charges. */
  financeCharge: number;
  interestOnly: number;
  aprPct: number;
  /** APR minus note rate, percentage points. */
  gapPts: number;
  holdMonths: number;
  /** Effective annual rate if the loan is paid off after holdMonths payments (not an APR). */
  effectiveRateIfRepaidPct: number;
  /** True when fees are 0 so APR equals the note rate. */
  noFees: boolean;
}

export function levelPayment(principal: number, annualRatePct: number, n: number): number {
  const i = annualRatePct / 100 / 12;
  if (i === 0) return principal / n;
  return (principal * i) / (1 - Math.pow(1 + i, -n));
}

/** Present value of n level payments of P at monthly rate i. */
function pvAnnuity(P: number, i: number, n: number): number {
  if (i === 0) return P * n;
  return (P * (1 - Math.pow(1 + i, -n))) / i;
}

/** Monthly rate i solving pvAnnuity(P, i, n) = target by bisection. Returns null when no rate in [0, 5] solves it. */
export function solveMonthlyRate(P: number, n: number, target: number): number | null {
  if (!(P > 0) || !(target > 0) || n < 1) return null;
  if (target > P * n + 1e-9) return null; // would need a negative rate
  let lo = 0;
  let hi = 5; // 500% a month: far above any realistic closed-end loan
  if (pvAnnuity(P, hi, n) > target) return null;
  for (let k = 0; k < 200; k++) {
    const mid = (lo + hi) / 2;
    if (pvAnnuity(P, mid, n) > target) lo = mid;
    else hi = mid;
  }
  return (lo + hi) / 2;
}

function remainingBalance(principal: number, i: number, P: number, paid: number): number {
  let b = principal;
  for (let t = 0; t < paid; t++) b = b * (1 + i) - P;
  return b;
}

/** Effective monthly rate when proceeds = amountFinanced, h payments of P are made, then the note balance is paid off. */
function solveRepaidEarlyRate(amountFinanced: number, P: number, principal: number, noteI: number, h: number): number | null {
  const payoff = remainingBalance(principal, noteI, P, h);
  const f = (i: number) => (i === 0 ? P * h + payoff : (P * (1 - Math.pow(1 + i, -h))) / i + payoff / Math.pow(1 + i, h));
  if (f(0) < amountFinanced - 1e-9) return null;
  let lo = 0;
  let hi = 5;
  if (f(hi) > amountFinanced) return null;
  for (let k = 0; k < 200; k++) {
    const mid = (lo + hi) / 2;
    if (f(mid) > amountFinanced) lo = mid;
    else hi = mid;
  }
  return (lo + hi) / 2;
}

export function computeApr(input: AprInput): AprResult | null {
  const { mode, amount, noteRatePct, payment, termMonths: n, fees, holdMonths } = input;
  if (![amount, noteRatePct, payment, n, fees, holdMonths].every(Number.isFinite)) return null;
  if (!(amount > 0) || fees < 0 || fees >= amount) return null;
  if (!Number.isInteger(n) || n < 1 || n > MAX_TERM_MONTHS) return null;
  const h = Number.isInteger(holdMonths) && holdMonths >= 1 && holdMonths <= n ? holdMonths : n;
  const amountFinanced = amount - fees;

  let P: number;
  let noteI: number;
  if (mode === "rate") {
    if (noteRatePct < 0 || noteRatePct > MAX_NOTE_RATE_PCT) return null;
    P = levelPayment(amount, noteRatePct, n);
    noteI = noteRatePct / 100 / 12;
  } else {
    if (!(payment > 0)) return null;
    P = payment;
    const solved = solveMonthlyRate(P, n, amount);
    if (solved == null) return null;
    noteI = solved;
  }
  const iApr = solveMonthlyRate(P, n, amountFinanced);
  if (iApr == null) return null;
  const aprPct = iApr * 12 * 100;
  const notePct = noteI * 12 * 100;
  const totalPayments = P * n;
  const early = h === n ? iApr : solveRepaidEarlyRate(amountFinanced, P, amount, noteI, h);
  return {
    amount,
    amountFinanced,
    termMonths: n,
    noteRatePct: notePct,
    payment: P,
    totalPayments,
    financeCharge: totalPayments - amount + fees,
    interestOnly: totalPayments - amount,
    aprPct,
    gapPts: aprPct - notePct,
    holdMonths: h,
    effectiveRateIfRepaidPct: early == null ? NaN : early * 12 * 100,
    noFees: fees === 0,
  };
}
