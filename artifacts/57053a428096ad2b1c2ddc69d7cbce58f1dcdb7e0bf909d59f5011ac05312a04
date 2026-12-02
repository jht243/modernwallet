// Retirement countdown: pure date arithmetic, no investment assumptions.
// Calendar days are counted from the start of today to the start of the target date.
// Weekdays are Monday to Friday; holidays, leave and employer calendars are NOT subtracted.
// A target date that has passed shows zero, never a negative number.

export interface CountdownInput {
  /** ISO date yyyy-mm-dd of birth. Used only when mode is "age". */
  dob: string;
  mode: "age" | "date";
  targetAge: number;
  /** ISO date yyyy-mm-dd. Used only when mode is "date". */
  targetDate: string;
}

export interface CountdownResult {
  valid: boolean;
  error?: string;
  target: Date | null;
  passed: boolean;
  days: number;
  weeks: number;
  extraDays: number;
  months: number;
  extraDaysAfterMonths: number;
  weekdays: number;
}

export function parseISO(s: string): Date | null {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s);
  if (!m) return null;
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  if (d.getUTCFullYear() !== +m[1] || d.getUTCMonth() !== +m[2] - 1 || d.getUTCDate() !== +m[3]) return null;
  return d;
}

export function todayUTC(now = new Date()): Date {
  return new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()));
}

const DAY = 86400000;

/** Whole months between two UTC dates (from <= to), plus leftover days. */
function monthsBetween(from: Date, to: Date): { months: number; days: number } {
  let months = (to.getUTCFullYear() - from.getUTCFullYear()) * 12 + (to.getUTCMonth() - from.getUTCMonth());
  const anchor = (n: number) => {
    const d = new Date(Date.UTC(from.getUTCFullYear(), from.getUTCMonth() + n, 1));
    const last = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 0)).getUTCDate();
    d.setUTCDate(Math.min(from.getUTCDate(), last));
    return d;
  };
  if (anchor(months) > to) months -= 1;
  months = Math.max(0, months);
  return { months, days: Math.round((to.getTime() - anchor(months).getTime()) / DAY) };
}

/** Monday to Friday days in [from, to), counting from the start of `from`. */
export function weekdaysBetween(from: Date, to: Date): number {
  const total = Math.round((to.getTime() - from.getTime()) / DAY);
  if (total <= 0) return 0;
  const full = Math.floor(total / 7);
  let count = full * 5;
  const startDow = from.getUTCDay();
  for (let k = 0; k < total % 7; k++) {
    const dow = (startDow + k) % 7;
    if (dow !== 0 && dow !== 6) count++;
  }
  return count;
}

export function computeCountdown(i: CountdownInput, today: Date = todayUTC()): CountdownResult {
  const empty = { target: null, passed: false, days: 0, weeks: 0, extraDays: 0, months: 0, extraDaysAfterMonths: 0, weekdays: 0 };
  let target: Date | null = null;
  if (i.mode === "age") {
    const dob = parseISO(i.dob);
    if (!dob) return { valid: false, error: "Enter your date of birth.", ...empty };
    if (!(i.targetAge > 0 && i.targetAge < 120)) return { valid: false, error: "Enter a target age between 1 and 119.", ...empty };
    const whole = Math.floor(i.targetAge);
    const extraMonths = Math.round((i.targetAge - whole) * 12);
    // Feb 29 birthdays reach the age on Mar 1 in non-leap years (date overflow).
    target = new Date(Date.UTC(dob.getUTCFullYear() + whole, dob.getUTCMonth() + extraMonths, dob.getUTCDate()));
  } else {
    target = parseISO(i.targetDate);
    if (!target) return { valid: false, error: "Enter a target date.", ...empty };
  }
  const passed = target.getTime() <= today.getTime();
  if (passed) return { valid: true, target, passed: true, days: 0, weeks: 0, extraDays: 0, months: 0, extraDaysAfterMonths: 0, weekdays: 0 };
  const days = Math.round((target.getTime() - today.getTime()) / DAY);
  const mb = monthsBetween(today, target);
  return {
    valid: true,
    target,
    passed: false,
    days,
    weeks: Math.floor(days / 7),
    extraDays: days % 7,
    months: mb.months,
    extraDaysAfterMonths: mb.days,
    weekdays: weekdaysBetween(today, target),
  };
}
