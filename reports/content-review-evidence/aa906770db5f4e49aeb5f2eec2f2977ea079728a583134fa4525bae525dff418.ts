// Bonus withholding engine (autocomplete pass 2026-12-09).
// Sources: IRS Publication 15 (2026) section 7 (supplemental wages: flat 22%, 37% on supplemental wages over $1 million in the calendar year;
// aggregate method adds the bonus to regular pay and withholds on the total), IRS Topic no. 751 (Social Security 6.2% to $184,500, Medicare 1.45%,
// extra 0.9% withheld above $200,000). The aggregate method here is an annualized-bracket estimate, not the Pub. 15-T tables.
import { computeBrackets, STANDARD_DEDUCTION } from "./tax-bracket";
import { PAY_FREQUENCY_PERIODS, SS_RATE, SS_WAGE_BASE, MEDICARE_RATE, ADDL_MEDICARE_RATE, ADDL_MEDICARE_WITHHOLDING_THRESHOLD, type PayFrequency, type PaycheckStatus } from "./paycheck";

export type BonusMethod = "flat" | "aggregate";
export const FLAT_RATE = 0.22;
export const FLAT_RATE_OVER_MILLION = 0.37;
export const MILLION = 1_000_000;

export interface BonusInput {
  bonus: number;
  regularAnnual: number;
  frequency: PayFrequency;
  status: PaycheckStatus;
  method: BonusMethod;
}
export const BONUS_DEFAULTS: BonusInput = { bonus: 5000, regularAnnual: 60000, frequency: "biweekly", status: "single", method: "flat" };

export interface BonusResult {
  federalWithheld: number;
  flatWithheld: number;
  aggregateWithheld: number;
  socialSecurity: number;
  medicare: number;
  withheldTotal: number;
  net: number;
  netShare: number;
  /** Extra federal income tax the bonus actually adds to the annual bill (standard deduction, annual-liability estimate). */
  liabilityOnBonus: number;
  /** Positive: withholding exceeds the extra tax (refund at filing). Negative: you may owe more. */
  overWithheld: number;
  marginalBracket: number;
}
function annualTax(income: number, status: PaycheckStatus): number {
  const r = computeBrackets({ income, status, useStandard: true, itemized: 0 });
  return r ? r.tax : 0;
}
export function flatWithholding(bonus: number): number {
  return Math.min(bonus, MILLION) * FLAT_RATE + Math.max(0, bonus - MILLION) * FLAT_RATE_OVER_MILLION;
}
export function computeBonus(i: BonusInput): BonusResult | null {
  if (!(i.bonus > 0)) return null;
  const regular = Math.max(0, i.regularAnnual);
  const periods = PAY_FREQUENCY_PERIODS[i.frequency];
  const flatWithheld = flatWithholding(i.bonus);
  // Aggregate: annualize (regular period pay + bonus), tax it, subtract the regular period's annualized tax.
  const perPeriod = regular / periods;
  const aggregateWithheld = Math.max(0, annualTax((perPeriod + i.bonus) * periods, i.status) - annualTax(perPeriod * periods, i.status)) / periods;
  const federalWithheld = i.method === "flat" ? flatWithheld : aggregateWithheld;
  const ssBefore = Math.min(regular, SS_WAGE_BASE) * SS_RATE;
  const ssAfter = Math.min(regular + i.bonus, SS_WAGE_BASE) * SS_RATE;
  const socialSecurity = ssAfter - ssBefore;
  const medicare = i.bonus * MEDICARE_RATE + (Math.max(0, regular + i.bonus - ADDL_MEDICARE_WITHHOLDING_THRESHOLD) - Math.max(0, regular - ADDL_MEDICARE_WITHHOLDING_THRESHOLD)) * ADDL_MEDICARE_RATE;
  const withheldTotal = federalWithheld + socialSecurity + medicare;
  const liabilityOnBonus = annualTax(regular + i.bonus, i.status) - annualTax(regular, i.status);
  const taxable = Math.max(0, regular + i.bonus - STANDARD_DEDUCTION[i.status]);
  const mb = computeBrackets({ income: regular + i.bonus, status: i.status, useStandard: true, itemized: 0 });
  return {
    federalWithheld, flatWithheld, aggregateWithheld, socialSecurity, medicare, withheldTotal,
    net: i.bonus - withheldTotal,
    netShare: (i.bonus - withheldTotal) / i.bonus,
    liabilityOnBonus,
    overWithheld: federalWithheld - liabilityOnBonus,
    marginalBracket: taxable > 0 && mb ? mb.marginalRate : 0,
  };
}
