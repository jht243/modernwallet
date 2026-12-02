// FERS (Federal Employees Retirement System) basic annuity estimate, civilian non-disability retirement.
// Every constant below comes from the U.S. Office of Personnel Management (OPM), checked 2026-12-02:
//   computation: https://www.opm.gov/retirement-center/fers-information/computation/
//   types of retirement, supplement and minimum retirement age: https://www.opm.gov/retirement-center/fers-information/types-of-retirement/
// It is an estimate. OPM computes the official annuity. COLAs, sick leave credit, deposits and
// redeposits, part-time service and special-category retirements (law enforcement, firefighters,
// air traffic controllers) are NOT modeled.

export type SurvivorElection = 0 | 25 | 50;

export interface FersInput {
  /** Highest average basic pay over any 3 consecutive years of service, USD per year. */
  high3: number;
  serviceYears: number;
  serviceMonths: number;
  /** Age in whole years at separation. */
  retireAge: number;
  /** Year of birth, used for the minimum retirement age (MRA). */
  birthYear: number;
  survivor: SurvivorElection;
  /** Estimated Social Security benefit at 62 for a full 40-year career, USD per month. */
  ssEstimateAt62: number;
}

/** OPM: 1% of high-3 per year of service; 1.1% only at 62 or older with 20 or more years. */
export const BASE_RATE = 0.01;
export const ENHANCED_RATE = 0.011;
export const ENHANCED_MIN_AGE = 62;
export const ENHANCED_MIN_YEARS = 20;
/** OPM: a survivor benefit of 50% of the annuity reduces it by 10%; 25% reduces it by 5%. */
export const SURVIVOR_REDUCTION: Record<SurvivorElection, number> = { 0: 0, 25: 0.05, 50: 0.1 };
/** OPM: MRA with 10 years of service retires with 5% reduction per year under age 62. */
export const MRA10_REDUCTION_PER_YEAR = 0.05;
/** OPM supplement: Social Security estimate x FERS service / 40. */
export const SUPPLEMENT_SERVICE_DIVISOR = 40;

/** OPM minimum retirement age table by birth year, in months. */
export function mraMonths(birthYear: number): number {
  if (birthYear < 1948) return 55 * 12;
  if (birthYear <= 1952) return 55 * 12 + (birthYear - 1947) * 2;
  if (birthYear <= 1964) return 56 * 12;
  if (birthYear <= 1969) return 56 * 12 + (birthYear - 1964) * 2;
  return 57 * 12;
}
export function mraLabel(birthYear: number): string {
  const m = mraMonths(birthYear);
  const y = Math.floor(m / 12);
  const r = m % 12;
  return r ? `${y} years, ${r} months` : `${y} years`;
}

export type RetirementKind =
  | "unreduced-62"
  | "unreduced-60-20"
  | "unreduced-mra-30"
  | "mra-10-reduced"
  | "not-immediate";

export interface FersResult {
  serviceYearsTotal: number;
  rate: number;
  enhanced: boolean;
  kind: RetirementKind;
  kindLabel: string;
  mraLabel: string;
  grossAnnuity: number;
  mraReduction: number;
  survivorReduction: number;
  annuity: number;
  monthly: number;
  supplementEligible: boolean;
  supplementMonthly: number;
  supplementNote: string;
  /** Annuity if the same person waited until 62 with the same service (for the age-62 comparison). */
  annuityAt62SameService: number;
  warnings: string[];
}

export function computeFers(i: FersInput): FersResult {
  const warnings: string[] = [];
  // OPM drops any fractional part of a month from total creditable service.
  const totalMonths = Math.max(0, Math.floor(i.serviceYears) * 12 + Math.floor(i.serviceMonths));
  const years = totalMonths / 12;
  const age = i.retireAge;
  const mraM = mraMonths(i.birthYear);
  const ageM = age * 12;
  const atMra = ageM >= mraM;

  let kind: RetirementKind = "not-immediate";
  let kindLabel = "Not eligible for an immediate annuity at this age and service (a deferred annuity starts later)";
  if (age >= 62 && years >= 5) {
    kind = "unreduced-62";
    kindLabel = "Age 62 with 5 or more years: no age reduction";
  } else if (age >= 60 && years >= 20) {
    kind = "unreduced-60-20";
    kindLabel = "Age 60 with 20 or more years: no age reduction";
  } else if (atMra && years >= 30) {
    kind = "unreduced-mra-30";
    kindLabel = "Minimum retirement age with 30 or more years: no age reduction";
  } else if (atMra && years >= 10) {
    kind = "mra-10-reduced";
    kindLabel = "Minimum retirement age with 10 to 29 years: 5% reduction per year under 62";
  }

  const enhanced = age >= ENHANCED_MIN_AGE && years >= ENHANCED_MIN_YEARS;
  const rate = enhanced ? ENHANCED_RATE : BASE_RATE;
  const grossAnnuity = rate * i.high3 * years;
  const yearsUnder62 = Math.max(0, 62 - age);
  const mraReduction = kind === "mra-10-reduced" ? grossAnnuity * MRA10_REDUCTION_PER_YEAR * yearsUnder62 : 0;
  const afterMra = grossAnnuity - mraReduction;
  const survivorReduction = afterMra * SURVIVOR_REDUCTION[i.survivor];
  const annuity = kind === "not-immediate" ? 0 : afterMra - survivorReduction;

  const supplementEligible = age < 62 && (kind === "unreduced-60-20" || kind === "unreduced-mra-30");
  const supplementMonthly = supplementEligible ? (i.ssEstimateAt62 * years) / SUPPLEMENT_SERVICE_DIVISOR : 0;
  let supplementNote = "";
  if (age >= 62) supplementNote = "The supplement ends at 62, so it does not apply at this age.";
  else if (supplementEligible) supplementNote = "Payable until 62 (or earlier Social Security entitlement). OPM reduces it $1 for every $2 of earnings above the Social Security exempt amount.";
  else if (kind === "mra-10-reduced") supplementNote = "Retiring on the minimum retirement age with 10 years does not qualify for the supplement.";
  else supplementNote = "No supplement: it applies only to an immediate, age-unreduced retirement before 62.";

  const rate62 = years >= ENHANCED_MIN_YEARS ? ENHANCED_RATE : BASE_RATE;
  const annuityAt62SameService = rate62 * i.high3 * years * (1 - SURVIVOR_REDUCTION[i.survivor]);

  if (i.high3 <= 0) warnings.push("Enter a high-3 salary above zero.");
  if (totalMonths <= 0) warnings.push("Enter years or months of service.");
  if (kind === "not-immediate") warnings.push("At this age and service you would not have an immediate annuity, so no pension is shown.");

  return {
    serviceYearsTotal: years,
    rate,
    enhanced,
    kind,
    kindLabel,
    mraLabel: mraLabel(i.birthYear),
    grossAnnuity,
    mraReduction,
    survivorReduction,
    annuity,
    monthly: annuity / 12,
    supplementEligible,
    supplementMonthly,
    supplementNote,
    annuityAt62SameService,
    warnings,
  };
}
