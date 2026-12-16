// PMI cost and removal engine (mindmap pass 2026-12-16). Standalone, no React/DOM.
//
// Sources and conventions:
//   • CFPB, "When can I remove private mortgage insurance (PMI) from my loan?" (last reviewed Aug 28, 2026):
//       - a borrower may ask to cancel PMI on the date the balance is SCHEDULED to fall to 80% of the original value, or
//         earlier if extra payments bring the ACTUAL balance to 80% (written request, good payment history, no junior
//         lien, evidence the value has not fallen);
//       - the servicer must END PMI automatically on the date the balance is SCHEDULED (original amortization schedule)
//         to reach 78% of the original value, so extra payments do not move that date;
//       - PMI ends the month after the midpoint of the original amortization schedule regardless.
//   • "Original value" is the lower of the contract price or the appraised value at purchase (CFPB). This tool uses the
//     price entered.
//   • The premium convention is an ASSUMPTION, not a CFPB figure: annual PMI rate x ORIGINAL loan amount / 12, paid monthly
//     while the loan-to-value is above 80%. Real premiums vary by lender, credit score and loan-to-value.
// Applies to conventional loans for a single-family primary residence. FHA, VA and lender-paid mortgage insurance follow other rules.

export interface PmiInput {
  price: number;
  down: number;
  ratePct: number;
  termYears: number;
  /** Annual PMI premium as a percent of the original loan amount. */
  pmiRatePct: number;
  /** Extra principal paid every month. */
  extraMonthly: number;
}

export interface PmiBalancePoint { month: number; scheduled: number; actual: number }

export interface PmiResult {
  valid: boolean;
  loan: number;
  ltvPct: number;
  pmiApplies: boolean;
  monthlyPI: number;
  monthlyPmi: number;
  /** First month the SCHEDULED balance is at or below 80% of original value (null when none/never). */
  requestMonthScheduled: number | null;
  /** First month the ACTUAL balance (with extra payments) is at or below 80%; equals the scheduled month with no extra. */
  requestMonthWithExtra: number | null;
  /** Automatic termination month, always from the ORIGINAL schedule at 78%. */
  automaticMonth: number | null;
  /** Month after the midpoint of the original term. */
  midpointMonth: number;
  /** Month PMI ends at the latest: the earlier of the automatic month and the midpoint month. */
  lastPmiMonth: number | null;
  totalIfRequestScheduled: number;
  totalIfRequestWithExtra: number;
  totalAutomatic: number;
  /** PMI saved if the servicer grants the early request, compared with waiting for the automatic end. */
  savedIfEarlyRequest: number;
  balance80: number;
  balance78: number;
  points: PmiBalancePoint[];
}

const clean = (v: number) => (Number.isFinite(v) ? Math.max(0, v) : 0);
const r2 = (v: number) => Math.round(v * 100) / 100;

export function monthlyPI(principal: number, ratePct: number, months: number): number {
  if (months <= 0 || principal <= 0) return 0;
  const r = ratePct / 100 / 12;
  if (r === 0) return principal / months;
  const f = Math.pow(1 + r, months);
  return (principal * r * f) / (f - 1);
}

function firstMonthAtOrBelow(price: number, loan: number, ratePct: number, n: number, extra: number, pct: number): number | null {
  const r = ratePct / 100 / 12;
  const pay = monthlyPI(loan, ratePct, n);
  let bal = loan;
  for (let m = 1; m <= n; m++) {
    bal = Math.max(0, bal * (1 + r) - pay - extra);
    if (bal <= pct * price + 1e-9) return m;
  }
  return null;
}

export function computePmi(input: PmiInput): PmiResult {
  const price = clean(input.price);
  const down = Math.min(clean(input.down), price);
  const loan = price - down;
  const n = Math.round(clean(input.termYears) * 12);
  const valid = price > 0 && loan > 0 && n > 0 && input.ratePct >= 0 && input.ratePct < 40;
  const empty: PmiResult = {
    valid: false, loan: 0, ltvPct: 0, pmiApplies: false, monthlyPI: 0, monthlyPmi: 0, requestMonthScheduled: null,
    requestMonthWithExtra: null, automaticMonth: null, midpointMonth: 0, lastPmiMonth: null, totalIfRequestScheduled: 0,
    totalIfRequestWithExtra: 0, totalAutomatic: 0, savedIfEarlyRequest: 0, balance80: 0, balance78: 0, points: [],
  };
  if (!valid) return empty;

  const ltv = loan / price;
  const pmiApplies = ltv > 0.8;
  const monthlyPmi = pmiApplies ? (loan * clean(input.pmiRatePct)) / 100 / 12 : 0;
  const extra = clean(input.extraMonthly);
  const pay = monthlyPI(loan, input.ratePct, n);
  const midpointMonth = Math.floor(n / 2) + 1;

  const requestMonthScheduled = pmiApplies ? firstMonthAtOrBelow(price, loan, input.ratePct, n, 0, 0.8) : null;
  const automaticMonth = pmiApplies ? firstMonthAtOrBelow(price, loan, input.ratePct, n, 0, 0.78) : null;
  const requestMonthWithExtra = pmiApplies ? firstMonthAtOrBelow(price, loan, input.ratePct, n, extra, 0.8) : null;
  const lastPmiMonth = pmiApplies ? Math.min(automaticMonth ?? midpointMonth, midpointMonth) : null;

  const r = input.ratePct / 100 / 12;
  const points: PmiBalancePoint[] = [];
  let sched = loan;
  let actual = loan;
  const horizon = Math.min(n, Math.max((lastPmiMonth ?? 0) + 12, 24));
  for (let m = 1; m <= horizon; m++) {
    sched = Math.max(0, sched * (1 + r) - pay);
    actual = Math.max(0, actual * (1 + r) - pay - extra);
    if (m % 6 === 0 || m === lastPmiMonth) points.push({ month: m, scheduled: r2(sched), actual: r2(actual) });
  }

  const reqS = requestMonthScheduled ?? 0;
  const reqE = requestMonthWithExtra ?? 0;
  const last = lastPmiMonth ?? 0;
  return {
    valid: true,
    loan: r2(loan),
    ltvPct: r2(ltv * 100),
    pmiApplies,
    monthlyPI: r2(pay),
    monthlyPmi: r2(monthlyPmi),
    requestMonthScheduled,
    requestMonthWithExtra,
    automaticMonth,
    midpointMonth,
    lastPmiMonth,
    totalIfRequestScheduled: r2(monthlyPmi * Math.min(reqS || last, last)),
    totalIfRequestWithExtra: r2(monthlyPmi * Math.min(reqE || last, last)),
    totalAutomatic: r2(monthlyPmi * last),
    savedIfEarlyRequest: r2(monthlyPmi * Math.max(0, last - (reqE || last))),
    balance80: r2(0.8 * price),
    balance78: r2(0.78 * price),
    points,
  };
}

/** Calendar label for payment number `month` when the first payment is in `firstPayment` ("YYYY-MM"). */
export function paymentMonthLabel(firstPayment: string, month: number | null): string {
  if (!month || !/^\d{4}-\d{2}$/.test(firstPayment)) return "";
  const [y, m] = firstPayment.split("-").map(Number);
  const idx = y * 12 + (m - 1) + (month - 1);
  const yy = Math.floor(idx / 12);
  const mm = (idx % 12) + 1;
  const names = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  return `${names[mm - 1]} ${yy}`;
}
