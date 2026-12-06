// Full retirement age engine (keyword-gap pass 2026-12-06, batch 2). Retirement-insurance (old-age) benefit FRA by birth date.
// Rule: 42 U.S.C. 416(l) (https://www.law.cornell.edu/uscode/text/42/416, captured to research/sources/usc-42-416.txt) sets the
// "retirement age" by the year a person attains early retirement age (62 for old-age benefits):
//   attains 62 in 2000-2004: 65 + 2 months for each year since 1999 (age increase factor, para (3)(A));
//   attains 62 in 2005-2016: 66; attains 62 in 2017-2021: 66 + 2 months for each year since 2016 (para (3)(B)); after 2021: 67.
// A person attains an age on the day BEFORE the birthday (SSA POMS GN 00302.400 / RS 00615.015), so a January 1 birth attains 62
// on December 31 of the prior year and takes the prior birth year's FRA; a birth on the 1st of a month attains each age on the
// last day of the prior month. Unreduced benefits are payable from the month FRA is attained (POMS RS 00615.015).
// Not covered: widow(er)'s and other survivor benefits (statute counts from age 60), disability conversion, birth before 1938.

export const MIN_BIRTH_YEAR = 1938;
export const MAX_BIRTH_YEAR = 2010;

export interface FraInput { year: number; month: number; day: number }

export interface FraResult {
  fraYears: number;
  fraMonths: number;
  /** Effective birth year used for FRA after the day-before attainment rule. */
  fraBasisYear: number;
  /** ISO date the person attains FRA (day before the FRA birthday-equivalent). */
  fraAttainedIso: string;
  /** "YYYY-MM" month in which FRA is attained (first month for unreduced benefits). */
  fraMonthIso: string;
  /** "YYYY-MM" first month a person is 62 throughout the whole month (earliest retirement benefit month). */
  age62MonthIso: string;
  /** "YYYY-MM" month in which age 70 is attained. */
  age70MonthIso: string;
  monthsEarlyAt62: number;
  usedPriorYearRule: boolean;
  usedFirstOfMonthRule: boolean;
}

const pad = (n: number) => String(n).padStart(2, "0");
const isoDate = (d: Date) => d.toISOString().slice(0, 10);
const ym = (d: Date) => `${d.getUTCFullYear()}-${pad(d.getUTCMonth() + 1)}`;

/** Date a person attains an age: the day before the n-year birthday (UTC). Feb 29 births use Feb 28 anniversaries in non-leap years. */
function attain(y: number, m: number, d: number, years: number, extraMonths = 0): Date {
  const totalMonths = (y + years) * 12 + (m - 1) + extraMonths;
  const yy = Math.floor(totalMonths / 12);
  const mm = totalMonths % 12;
  const dim = new Date(Date.UTC(yy, mm + 1, 0)).getUTCDate();
  const bday = new Date(Date.UTC(yy, mm, Math.min(d, dim)));
  return new Date(bday.getTime() - 86400000);
}

export function fraMonthsForAttainYear(attainYear62: number): number {
  if (attainYear62 < 2000) return 65 * 12;
  if (attainYear62 <= 2004) return 65 * 12 + 2 * (attainYear62 - 1999);
  if (attainYear62 <= 2016) return 66 * 12;
  if (attainYear62 <= 2021) return 66 * 12 + 2 * (attainYear62 - 2016);
  return 67 * 12;
}

export function computeFra(input: FraInput): FraResult | null {
  const { year, month, day } = input;
  if (![year, month, day].every(Number.isInteger)) return null;
  if (year < MIN_BIRTH_YEAR || year > MAX_BIRTH_YEAR || month < 1 || month > 12 || day < 1) return null;
  const dim = new Date(Date.UTC(year, month, 0)).getUTCDate();
  if (day > dim) return null;
  const a62 = attain(year, month, day, 62);
  const totalMonths = fraMonthsForAttainYear(a62.getUTCFullYear());
  const fraYears = Math.floor(totalMonths / 12);
  const fraMonths = totalMonths % 12;
  const fraAttained = attain(year, month, day, fraYears, fraMonths);
  const a70 = attain(year, month, day, 70);
  // Earliest benefit month: 62 throughout the month. Attained on the 1st (day-before rule) means whole month; otherwise next month.
  const earliest = a62.getUTCDate() === 1
    ? new Date(Date.UTC(a62.getUTCFullYear(), a62.getUTCMonth(), 1))
    : new Date(Date.UTC(a62.getUTCFullYear(), a62.getUTCMonth() + 1, 1));
  const fraMonthStart = new Date(Date.UTC(fraAttained.getUTCFullYear(), fraAttained.getUTCMonth(), 1));
  const monthsEarly = (fraMonthStart.getUTCFullYear() - earliest.getUTCFullYear()) * 12 + (fraMonthStart.getUTCMonth() - earliest.getUTCMonth());
  return {
    fraYears,
    fraMonths,
    fraBasisYear: a62.getUTCFullYear() - 62,
    fraAttainedIso: isoDate(fraAttained),
    fraMonthIso: ym(fraAttained),
    age62MonthIso: ym(earliest),
    age70MonthIso: ym(a70),
    monthsEarlyAt62: monthsEarly,
    usedPriorYearRule: month === 1 && day === 1,
    usedFirstOfMonthRule: day === 1,
  };
}
