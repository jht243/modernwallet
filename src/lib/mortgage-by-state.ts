// Mortgage payment with a state property tax default (mindmap-pass 2026-12-13, action A2). Pure arithmetic.
//
// State effective property tax rates: Tax Foundation, "Property Taxes by State and County, 2026" (Table 2, 2024 American
// Community Survey owner-occupied housing data), https://taxfoundation.org/data/all/state/property-taxes-by-state-county/.
// Saved capture: reports/mindmap-pass/2026-12-13-keyword-gap/research/sources/tax-foundation-property-taxes-by-state.txt.
// The rate is annual property tax divided by home value, a state average. It is a starting default, not a tax bill: county,
// school district and assessment rules change the real number. Only these 19 states are carried; no other rate is stored.
// Insurance, PMI and HOA are never defaulted from market data; the reader enters them.
import { monthlyPayment } from "./auto-loan";

export interface StateTaxRate {
  name: string;
  usps: string;
  /** Effective property tax rate, percent of home value per year (Tax Foundation, 2024 ACS). */
  ratePct: number;
}

export const STATE_TAX_SOURCE_LABEL = "Tax Foundation, Property Taxes by State and County, 2026 (2024 American Community Survey)";
export const STATE_TAX_SOURCE_URL = "https://taxfoundation.org/data/all/state/property-taxes-by-state-county/";

/** The 19 states with a verified rate. Keys match src/data/states.ts slugs. */
export const STATE_TAX_RATES: Record<string, StateTaxRate> = {
  ohio: { name: "Ohio", usps: "OH", ratePct: 1.36 },
  texas: { name: "Texas", usps: "TX", ratePct: 1.4 },
  florida: { name: "Florida", usps: "FL", ratePct: 0.78 },
  colorado: { name: "Colorado", usps: "CO", ratePct: 0.5 },
  california: { name: "California", usps: "CA", ratePct: 0.7 },
  arizona: { name: "Arizona", usps: "AZ", ratePct: 0.48 },
  wisconsin: { name: "Wisconsin", usps: "WI", ratePct: 1.32 },
  oregon: { name: "Oregon", usps: "OR", ratePct: 0.81 },
  "new-jersey": { name: "New Jersey", usps: "NJ", ratePct: 1.88 },
  pennsylvania: { name: "Pennsylvania", usps: "PA", ratePct: 1.26 },
  "new-york": { name: "New York", usps: "NY", ratePct: 1.3 },
  illinois: { name: "Illinois", usps: "IL", ratePct: 1.88 },
  "north-carolina": { name: "North Carolina", usps: "NC", ratePct: 0.66 },
  minnesota: { name: "Minnesota", usps: "MN", ratePct: 1.0 },
  arkansas: { name: "Arkansas", usps: "AR", ratePct: 0.56 },
  indiana: { name: "Indiana", usps: "IN", ratePct: 0.76 },
  kentucky: { name: "Kentucky", usps: "KY", ratePct: 0.74 },
  massachusetts: { name: "Massachusetts", usps: "MA", ratePct: 1.0 },
  connecticut: { name: "Connecticut", usps: "CT", ratePct: 1.54 },
};

export interface MortgageByStateInput {
  homePrice: number;
  downPayment: number;
  interestRatePct: number;
  loanTermYears: number;
  /** Property tax rate used, percent of home value per year. Starts at the state default; the reader may enter a county rate. */
  taxRatePct: number;
  /** Homeowners insurance, dollars per year (reader-entered). */
  insuranceAnnual: number;
  /** Private mortgage insurance, dollars per month (reader-entered). */
  pmiMonthly: number;
  /** HOA dues, dollars per month (reader-entered). */
  hoaMonthly: number;
}

export interface MortgageByStateResult {
  loanAmount: number;
  principalAndInterest: number;
  propertyTaxMonthly: number;
  insuranceMonthly: number;
  pmiMonthly: number;
  hoaMonthly: number;
  total: number;
  /** Share of the home price put down, percent. */
  downPct: number;
}

const r2 = (x: number) => Math.round(x * 100) / 100;

export function computeMortgageByState(i: MortgageByStateInput): MortgageByStateResult | null {
  const { homePrice, downPayment, interestRatePct, loanTermYears, taxRatePct, insuranceAnnual, pmiMonthly, hoaMonthly } = i;
  const nums = [homePrice, downPayment, interestRatePct, loanTermYears, taxRatePct, insuranceAnnual, pmiMonthly, hoaMonthly];
  if (!nums.every(Number.isFinite)) return null;
  if (!(homePrice > 0) || downPayment < 0 || downPayment >= homePrice) return null;
  if (interestRatePct < 0 || interestRatePct > 30 || !(loanTermYears > 0) || loanTermYears > 40) return null;
  if (taxRatePct < 0 || taxRatePct > 10 || insuranceAnnual < 0 || pmiMonthly < 0 || hoaMonthly < 0) return null;
  const loanAmount = homePrice - downPayment;
  const pi = monthlyPayment(loanAmount, interestRatePct, Math.round(loanTermYears * 12));
  const tax = (homePrice * taxRatePct) / 100 / 12;
  const ins = insuranceAnnual / 12;
  return {
    loanAmount: r2(loanAmount),
    principalAndInterest: r2(pi),
    propertyTaxMonthly: r2(tax),
    insuranceMonthly: r2(ins),
    pmiMonthly: r2(pmiMonthly),
    hoaMonthly: r2(hoaMonthly),
    total: r2(pi + tax + ins + pmiMonthly + hoaMonthly),
    downPct: r2((downPayment / homePrice) * 100),
  };
}
