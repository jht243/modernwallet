// Social Security payment-date engine (keyword-gap pass 2026-12-06). Rule-based; it does not read SSA's published
// schedule, so SSA's own schedule prevails if it ever differs.
// Sources (verbatim captures in reports/mindmap-pass/2026-12-06-keyword-gap/research/sources/):
//  - 20 CFR 404.1807 (Title II monthly payment day): insured person born 1st-10th paid on the 2nd Wednesday, 11th-20th
//    on the 3rd Wednesday, after the 20th on the 4th Wednesday (b)(2); applications filed before May 1, 1997, SSI or
//    deemed SSI income, residence abroad (applications after April 30, 1997) and state-paid Part B premiums are paid on
//    the 3rd (c)(1)-(c)(4); if the day is a Saturday, Sunday or Federal legal holiday, payment is made on the first
//    preceding day that is not one (c)(6).
//  - 20 CFR 416.502 (SSI): paid on the 1st; if that is a Saturday, Sunday or legal holiday, on the first preceding day
//    that is not one. SSA POMS GN 02401.035 confirms the same for the check date.
//  - 5 U.S.C. 6103(a): Federal legal public holidays, computed below by rule (not observed days: a holiday on a
//    Saturday or Sunday is already skipped by the weekend rule, and we use the statutory date only).
// Not covered: individual benefit amounts, SSA's 2027 PDF schedule, one-off early payments or payment problems.

export type PaymentGroup = "wednesday" | "third" | "ssi";

export const GROUP_LABELS: Record<PaymentGroup, string> = {
  wednesday: "Retirement, disability or survivor benefits, application filed after April 30, 1997 (Wednesday schedule)",
  third: "Benefits paid on the 3rd (filed before May 1, 1997, also on SSI, living abroad, or state pays Part B premium)",
  ssi: "SSI only (paid on the 1st)",
};

export interface PaymentInput {
  group: PaymentGroup;
  /** Day of the month the insured worker was born (1 to 31). Used only for the Wednesday schedule. */
  birthDay: number;
  year: number;
}

export interface PaymentRow {
  /** 1-12: the calendar month the payment belongs to. */
  month: number;
  monthName: string;
  /** ISO date the money is paid. May fall in the prior year (e.g. a January 1 or 3 date moved earlier). */
  isoDate: string;
  weekday: string;
  /** The date the rule first lands on, before any weekend/holiday move. */
  scheduledIso: string;
  shifted: boolean;
  /** Why it moved: "weekend" or the holiday name. */
  shiftReason: string;
}

export interface PaymentResult {
  group: PaymentGroup;
  year: number;
  birthDay: number;
  /** Which Wednesday of the month (2, 3 or 4) for the Wednesday schedule, else null. */
  wednesdayOrdinal: 2 | 3 | 4 | null;
  rows: PaymentRow[];
}

export const MIN_YEAR = 2026;
export const MAX_YEAR = 2030;
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const WEEKDAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];

// All calendar math in UTC so the viewer's time zone never changes a date.
const utc = (y: number, m0: number, d: number) => new Date(Date.UTC(y, m0, d));
const iso = (dt: Date) => dt.toISOString().slice(0, 10);

function nthWeekday(y: number, m0: number, weekday: number, n: number): Date {
  const first = utc(y, m0, 1).getUTCDay();
  return utc(y, m0, 1 + ((weekday - first + 7) % 7) + (n - 1) * 7);
}
function lastWeekday(y: number, m0: number, weekday: number): Date {
  const last = utc(y, m0 + 1, 0);
  return utc(y, m0, last.getUTCDate() - ((last.getUTCDay() - weekday + 7) % 7));
}

/** Federal legal public holidays under 5 U.S.C. 6103(a) for a year, by statutory date. Juneteenth applies from 2021. */
export function federalHolidays(y: number): Map<string, string> {
  const h = new Map<string, string>();
  h.set(iso(utc(y, 0, 1)), "New Year's Day");
  h.set(iso(nthWeekday(y, 0, 1, 3)), "Birthday of Martin Luther King, Jr.");
  h.set(iso(nthWeekday(y, 1, 1, 3)), "Washington's Birthday");
  h.set(iso(lastWeekday(y, 4, 1)), "Memorial Day");
  h.set(iso(utc(y, 5, 19)), "Juneteenth National Independence Day");
  h.set(iso(utc(y, 6, 4)), "Independence Day");
  h.set(iso(nthWeekday(y, 8, 1, 1)), "Labor Day");
  h.set(iso(nthWeekday(y, 9, 1, 2)), "Columbus Day");
  h.set(iso(utc(y, 10, 11)), "Veterans Day");
  h.set(iso(nthWeekday(y, 10, 4, 4)), "Thanksgiving Day");
  h.set(iso(utc(y, 11, 25)), "Christmas Day");
  return h;
}

function holidayName(d: Date): string | null {
  return federalHolidays(d.getUTCFullYear()).get(iso(d)) ?? null;
}

/** First day on or before `d` that is not a Saturday, Sunday or Federal legal holiday, with the reason `d` moved. */
export function moveToBusinessDay(d: Date): { date: Date; reason: string } {
  let cur = d;
  let reason = "";
  while (true) {
    const wd = cur.getUTCDay();
    const hol = holidayName(cur);
    if (wd === 0 || wd === 6 || hol) {
      if (!reason) reason = hol ?? "weekend";
      cur = utc(cur.getUTCFullYear(), cur.getUTCMonth(), cur.getUTCDate() - 1);
    } else break;
  }
  return { date: cur, reason };
}

export function wednesdayOrdinalFor(birthDay: number): 2 | 3 | 4 {
  if (birthDay <= 10) return 2;
  if (birthDay <= 20) return 3;
  return 4;
}

export function computePaymentDates(input: PaymentInput): PaymentResult | null {
  const { group, birthDay, year } = input;
  if (!["wednesday", "third", "ssi"].includes(group)) return null;
  if (!Number.isInteger(year) || year < MIN_YEAR || year > MAX_YEAR) return null;
  if (group === "wednesday" && (!Number.isInteger(birthDay) || birthDay < 1 || birthDay > 31)) return null;
  const ord = group === "wednesday" ? wednesdayOrdinalFor(birthDay) : null;
  const rows: PaymentRow[] = [];
  for (let m = 0; m < 12; m++) {
    const scheduled = group === "wednesday" ? nthWeekday(year, m, 3, ord as number) : utc(year, m, group === "third" ? 3 : 1);
    const { date, reason } = moveToBusinessDay(scheduled);
    rows.push({
      month: m + 1,
      monthName: MONTHS[m],
      isoDate: iso(date),
      weekday: WEEKDAYS[date.getUTCDay()],
      scheduledIso: iso(scheduled),
      shifted: iso(date) !== iso(scheduled),
      shiftReason: reason,
    });
  }
  return { group, year, birthDay, wednesdayOrdinal: ord, rows };
}
