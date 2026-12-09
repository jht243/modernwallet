// Home office deduction engine: simplified vs actual-expense method, standalone (tool-usage pass 2026-12-09).
//
// Source: IRS Publication 587 (2025), Business Use of Your Home, https://www.irs.gov/publications/p587 (captured 2026-12-09, the
// edition on irs.gov that day; saved under reports/mindmap-pass/2026-12-09-tool-usage/research/sources/irs-p587.txt). Rev. Proc. 2013-13
// is cited only as Pub. 587 cites it.
//  - Simplified method: $5 x allowable area, area limited to 300 sq ft; part-year use uses the AVERAGE MONTHLY allowable area
//    (sum of each month's allowable area, max 300, divided by 12; a month of fewer than 15 days of use counts as 0). The deduction is the
//    smaller of that amount and gross income from the business use of the home minus business expenses unrelated to the home.
//    No depreciation and no actual home expenses; mortgage interest and real estate taxes stay personal (Schedule A if you itemize).
//    A carryover of disallowed actual expenses cannot be used in a simplified year.
//  - Actual-expense method: business percentage (office area / home area) x home expenses. Deduction limit: the "otherwise nondeductible"
//    expenses (insurance, utilities, repairs, rent, then depreciation LAST) are limited to gross income from the business use of the
//    home minus (a) the business part of mortgage interest and real estate taxes and (b) business expenses unrelated to the home.
//    Unallowed operating expenses and depreciation carry over to the next year you use actual expenses. Part-year use: consider only
//    expenses for the months the home was used for business.
//  - Employees using the home as an employee: no deduction (Pub. 587 Figure A).
//
// Not modeled: regular-and-exclusive-use test, daycare rules, qualified joint ventures, shared space, more than one home, depreciation
// calculation and recapture on sale, state rules, self-employment-tax and income-tax effect of the deduction.

export const SIMPLIFIED_RATE_PER_SQFT = 5;
export const SIMPLIFIED_MAX_SQFT = 300;
export const SIMPLIFIED_MAX_DEDUCTION = SIMPLIFIED_RATE_PER_SQFT * SIMPLIFIED_MAX_SQFT; // 1,500

export interface HomeOfficeInput {
  employee: boolean;
  officeSqft: number;
  homeSqft: number;
  /** Months of the year the office qualified (count a month only with 15 or more days of use), 1 to 12. */
  monthsUsed: number;
  /** Annual figures for the WHOLE home. */
  mortgageInterest: number;
  realEstateTaxes: number;
  /** Insurance, utilities, repairs and maintenance, or rent. Whole home, annual. */
  operatingExpenses: number;
  /** Depreciation allowed on the business part of the home for the months used (Form 8829 Part III). 0 if unsure or renting. */
  depreciation: number;
  /** Gross income from the business use of the home. */
  grossIncome: number;
  /** Business expenses unrelated to the home (supplies, software, equipment depreciation, advertising). */
  otherExpenses: number;
}

export interface HomeOfficeResult {
  employee: boolean;
  businessPct: number;
  /** Average monthly allowable area for the simplified method. */
  avgMonthlyArea: number;
  simplifiedBase: number;
  simplified: number;
  incomeLimit: number;
  simplifiedLimited: boolean;
  /** Business share of mortgage interest and real estate taxes (not limited by gross income). */
  actualTier1: number;
  actualOperatingBusiness: number;
  actualOperatingAllowed: number;
  actualDepreciationAllowed: number;
  actual: number;
  actualLimited: boolean;
  carryoverOperating: number;
  carryoverDepreciation: number;
  /** Deduction beyond what an itemizer already deducts on Schedule A: actual minus the tier-1 amount. */
  actualIncremental: number;
  winner: "simplified" | "actual" | "tie" | "none";
  winnerIfItemizing: "simplified" | "actual" | "tie" | "none";
  /** Larger minus smaller, for the standard-deduction comparison. */
  difference: number;
  /** Yearly mortgage interest + real estate taxes + operating expenses per home sq ft (depreciation excluded). */
  expensePerHomeSqft: number;
  /** Actual beats simplified, before the income limit and depreciation, when expensePerHomeSqft is above this. */
  breakEvenPerSqft: number;
}

export const HOME_OFFICE_DEFAULTS: HomeOfficeInput = {
  employee: false,
  officeSqft: 150,
  homeSqft: 1500,
  monthsUsed: 12,
  mortgageInterest: 12000,
  realEstateTaxes: 4000,
  operatingExpenses: 8000,
  depreciation: 0,
  grossIncome: 60000,
  otherExpenses: 10000,
};

const r2 = (n: number) => Math.round(n * 100) / 100;
const num = (n: unknown) => (typeof n === "number" && Number.isFinite(n) ? Math.max(0, n) : 0);

function pick(a: number, b: number): "simplified" | "actual" | "tie" | "none" {
  if (a <= 0 && b <= 0) return "none";
  if (Math.abs(a - b) < 0.005) return "tie";
  return a > b ? "simplified" : "actual";
}

export function computeHomeOffice(input: HomeOfficeInput): HomeOfficeResult | null {
  const home = num(input.homeSqft);
  const officeRaw = num(input.officeSqft);
  if (!(home > 0) || !(officeRaw > 0)) return null;
  const office = Math.min(officeRaw, home);
  const months = Math.min(12, Math.max(1, Math.round(num(input.monthsUsed) || 12)));
  const businessPct = office / home;

  const expensePerHomeSqft = (num(input.mortgageInterest) + num(input.realEstateTaxes) + num(input.operatingExpenses)) / home;
  const breakEvenPerSqft = (SIMPLIFIED_RATE_PER_SQFT * Math.min(office, SIMPLIFIED_MAX_SQFT)) / office;

  const base = {
    businessPct,
    expensePerHomeSqft: r2(expensePerHomeSqft),
    breakEvenPerSqft: r2(breakEvenPerSqft),
  };
  if (input.employee) {
    return {
      employee: true, ...base, avgMonthlyArea: 0, simplifiedBase: 0, simplified: 0, incomeLimit: 0, simplifiedLimited: false,
      actualTier1: 0, actualOperatingBusiness: 0, actualOperatingAllowed: 0, actualDepreciationAllowed: 0, actual: 0, actualLimited: false,
      carryoverOperating: 0, carryoverDepreciation: 0, actualIncremental: 0, winner: "none", winnerIfItemizing: "none", difference: 0,
    };
  }

  const gross = num(input.grossIncome);
  const other = num(input.otherExpenses);
  const incomeLimit = Math.max(0, gross - other);

  // Simplified: average monthly allowable area x $5, capped by the income limit.
  const avgMonthlyArea = (Math.min(office, SIMPLIFIED_MAX_SQFT) * months) / 12;
  const simplifiedBase = SIMPLIFIED_RATE_PER_SQFT * avgMonthlyArea;
  const simplified = Math.min(simplifiedBase, incomeLimit);

  // Actual: expenses only for the months used.
  const share = (months / 12) * businessPct;
  const tier1 = share * (num(input.mortgageInterest) + num(input.realEstateTaxes));
  const opBiz = share * num(input.operatingExpenses);
  const dep = num(input.depreciation);
  const room = Math.max(0, incomeLimit - tier1);
  const opAllowed = Math.min(opBiz, room);
  const depAllowed = Math.min(dep, Math.max(0, room - opAllowed));
  const actual = tier1 + opAllowed + depAllowed;
  const actualIncremental = opAllowed + depAllowed;

  return {
    employee: false,
    ...base,
    avgMonthlyArea: r2(avgMonthlyArea),
    simplifiedBase: r2(simplifiedBase),
    simplified: r2(simplified),
    incomeLimit: r2(incomeLimit),
    simplifiedLimited: simplified < simplifiedBase - 0.005,
    actualTier1: r2(tier1),
    actualOperatingBusiness: r2(opBiz),
    actualOperatingAllowed: r2(opAllowed),
    actualDepreciationAllowed: r2(depAllowed),
    actual: r2(actual),
    actualLimited: opAllowed < opBiz - 0.005 || depAllowed < dep - 0.005,
    carryoverOperating: r2(opBiz - opAllowed),
    carryoverDepreciation: r2(dep - depAllowed),
    actualIncremental: r2(actualIncremental),
    winner: pick(simplified, actual),
    winnerIfItemizing: pick(simplified, actualIncremental),
    difference: r2(Math.abs(simplified - actual)),
  };
}
