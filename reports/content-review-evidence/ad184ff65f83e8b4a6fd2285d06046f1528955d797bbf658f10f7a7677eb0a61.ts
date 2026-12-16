// Student loan engine — standalone. A fixed-term student loan has the level monthly payment
// P x r / (1 - (1 + r)^-n), with r the monthly rate (annual rate / 12) and n the number of monthly payments.
// An optional extra monthly payment is applied to principal, so the schedule is run month by month.
//
// Scope: fixed-rate loans on a set term (the federal Standard plan or a private loan). Income-driven plans,
// deferment, forbearance, capitalization and a servicer's own payment allocation are NOT modeled.

/** 2026-27 federal Direct Loan fixed rates, for loans first disbursed July 1, 2026 through June 30, 2027.
 *  Source: Federal Student Aid electronic announcement GENERAL-26-33 (posted 2026-06-04), built from the
 *  4.468% 10-year Treasury auction of May 12, 2026 plus the statutory add-on for each loan type. */
export const FSA_2026_27_RATES = {
  undergraduate: 6.52, // Direct Subsidized and Unsubsidized, undergraduate students
  graduate: 8.07, // Direct Unsubsidized, graduate and professional students
  plus: 9.07, // Direct PLUS, as FSA labels it: parents of dependent undergraduates and graduate or professional students
} as const;

export interface StudentLoanInput {
  balance: number;
  /** Annual interest rate in percent. */
  ratePct: number;
  years: number;
  /** Extra principal paid on top of the required payment each month (0 = none). */
  extraMonthly: number;
}

export interface ScheduleYear {
  year: number;
  interest: number;
  principal: number;
  endBalance: number;
}

export interface StudentLoanResult {
  /** Required number of monthly payments with no extra payment. */
  months: number;
  payment: number;
  totalInterest: number;
  totalPaid: number;
  /** With the extra payment applied. Equal to the base figures when extraMonthly is 0. */
  extraMonths: number;
  extraTotalInterest: number;
  extraTotalPaid: number;
  interestSaved: number;
  monthsSaved: number;
  /** Year-by-year schedule for the path the reader chose (with the extra payment when one is entered). */
  schedule: ScheduleYear[];
  valid: boolean;
}

const EMPTY: StudentLoanResult = {
  months: 0, payment: 0, totalInterest: 0, totalPaid: 0,
  extraMonths: 0, extraTotalInterest: 0, extraTotalPaid: 0, interestSaved: 0, monthsSaved: 0,
  schedule: [], valid: false,
};

export function monthlyPayment(balance: number, ratePct: number, months: number): number {
  if (!(balance > 0) || !(months > 0)) return 0;
  const r = ratePct / 100 / 12;
  return r === 0 ? balance / months : (balance * r) / (1 - Math.pow(1 + r, -months));
}

/** Run the loan month by month. Returns total interest, months to payoff and a yearly schedule. */
export function runSchedule(balance: number, ratePct: number, payment: number, extra: number) {
  const r = ratePct / 100 / 12;
  let bal = balance;
  let interest = 0;
  let m = 0;
  const schedule: ScheduleYear[] = [];
  let yInt = 0;
  let yPrin = 0;
  while (bal > 0.005 && m < 1200) {
    const i = bal * r;
    const pay = Math.min(payment + extra, bal + i);
    const prin = pay - i;
    // A payment that does not cover the monthly interest never pays the loan off.
    if (prin <= 0) return { months: Infinity, interest: Infinity, schedule: [] as ScheduleYear[] };
    bal -= prin;
    interest += i;
    yInt += i;
    yPrin += prin;
    m++;
    if (m % 12 === 0 || bal <= 0.005) {
      schedule.push({ year: Math.ceil(m / 12), interest: yInt, principal: yPrin, endBalance: Math.max(bal, 0) });
      yInt = 0;
      yPrin = 0;
    }
  }
  return { months: m, interest, schedule };
}

export function computeStudentLoan(input: StudentLoanInput): StudentLoanResult {
  const { balance, ratePct, years, extraMonthly } = input;
  const n = Math.round(years * 12);
  if (!(balance > 0) || !(n > 0) || ratePct < 0) return EMPTY;
  const payment = monthlyPayment(balance, ratePct, n);
  const totalPaid = payment * n;
  const totalInterest = totalPaid - balance;
  const extra = Math.max(extraMonthly, 0);
  if (extra === 0) {
    const base = runSchedule(balance, ratePct, payment, 0);
    return {
      months: n, payment, totalInterest, totalPaid,
      extraMonths: n, extraTotalInterest: totalInterest, extraTotalPaid: totalPaid,
      interestSaved: 0, monthsSaved: 0, schedule: base.schedule, valid: true,
    };
  }
  const path = runSchedule(balance, ratePct, payment, extra);
  const extraTotalInterest = path.interest;
  return {
    months: n, payment, totalInterest, totalPaid,
    extraMonths: path.months,
    extraTotalInterest,
    extraTotalPaid: balance + extraTotalInterest,
    interestSaved: totalInterest - extraTotalInterest,
    monthsSaved: n - path.months,
    schedule: path.schedule,
    valid: true,
  };
}

/** Payoff date: the month of the last payment, counting the first payment one month after `start`. */
export function payoffDate(start: Date, months: number): Date {
  const d = new Date(start.getFullYear(), start.getMonth() + months, 1);
  return d;
}

export function scheduleCsv(rows: ScheduleYear[]): string {
  const head = "Year,Interest paid,Principal paid,Ending balance";
  return [head, ...rows.map((r) => `${r.year},${r.interest.toFixed(2)},${r.principal.toFixed(2)},${r.endBalance.toFixed(2)}`)].join("\n");
}
