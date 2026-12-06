// USDA guaranteed loan payment engine (keyword-gap pass 2026-12-06, batch 2).
// Fees: FY 2027 (Oct 1, 2026 to Sep 30, 2027) upfront guarantee fee 1.00% and annual fee 0.35% for purchase and refinance, per the
// USDA Rural Development SFH Guaranteed bulletin of Sep 16, 2026 (research/sources/usda-bulletin2.txt).
// Rules: 7 CFR 3555.107(g) caps the upfront fee at 3.5% of the principal obligation and lets the lender pass its cost to the borrower;
// 3555.107(h) caps the annual fee at 0.5% of the AVERAGE ANNUAL SCHEDULED UNPAID PRINCIPAL BALANCE and lets it be passed on to the
// borrower (research/sources/cfr-7-3555-107.txt). The bulletin does not say the upfront fee may be financed, so "add to loan" is a
// reader-chosen scenario, not a claim about any lender.
// Our approximation of "average annual scheduled unpaid principal balance": for each loan year, the mean of the 12 scheduled
// balances at the start of each month in that year. USDA's handbook method was not captured, so the result is labelled approximate.
// Assumes a fixed rate, level principal-and-interest payment, no mortgage points, taxes and insurance entered by the reader.

export const MAX_TERM_YEARS = 40;
export const MAX_RATE_PCT = 20;
export const STATUTORY_UPFRONT_CAP_PCT = 3.5;
export const STATUTORY_ANNUAL_CAP_PCT = 0.5;

export interface UsdaInput {
  price: number;
  downPayment: number;
  ratePct: number;
  termYears: number;
  upfrontFeePct: number;
  annualFeePct: number;
  /** Scenario: the lender adds the upfront fee to the loan balance. */
  addUpfrontToLoan: boolean;
  annualPropertyTax: number;
  annualInsurance: number;
}

export interface UsdaYearRow { year: number; avgScheduledBalance: number; annualFee: number; monthlyFee: number }

export interface UsdaResult {
  baseLoan: number;
  upfrontFee: number;
  loanAmount: number;
  principalAndInterest: number;
  /** Monthly annual-fee charge in loan year 1 and the last loan year. */
  firstYearMonthlyFee: number;
  lastYearMonthlyFee: number;
  firstYearPayment: number;
  lastYearPayment: number;
  monthlyTaxAndInsurance: number;
  totalAnnualFees: number;
  cashDueAtClosingForFee: number;
  years: UsdaYearRow[];
  upfrontOverCap: boolean;
  annualOverCap: boolean;
}

const r2 = (x: number) => Math.round(x * 100) / 100;

export function computeUsda(input: UsdaInput): UsdaResult | null {
  const { price, downPayment, ratePct, termYears, upfrontFeePct, annualFeePct, addUpfrontToLoan, annualPropertyTax, annualInsurance } = input;
  if (![price, downPayment, ratePct, termYears, upfrontFeePct, annualFeePct, annualPropertyTax, annualInsurance].every(Number.isFinite)) return null;
  if (!(price > 0) || downPayment < 0 || downPayment >= price) return null;
  if (ratePct < 0 || ratePct > MAX_RATE_PCT || !Number.isInteger(termYears) || termYears < 1 || termYears > MAX_TERM_YEARS) return null;
  if (upfrontFeePct < 0 || upfrontFeePct > 10 || annualFeePct < 0 || annualFeePct > 5 || annualPropertyTax < 0 || annualInsurance < 0) return null;
  const baseLoan = price - downPayment;
  const upfrontFee = (baseLoan * upfrontFeePct) / 100;
  const loanAmount = addUpfrontToLoan ? baseLoan + upfrontFee : baseLoan;
  const n = termYears * 12;
  const i = ratePct / 1200;
  const pi = i === 0 ? loanAmount / n : (loanAmount * i) / (1 - Math.pow(1 + i, -n));
  // scheduled balance at the start of month k (k = 0..n-1)
  const years: UsdaYearRow[] = [];
  let bal = loanAmount;
  for (let y = 1; y <= termYears; y++) {
    let sum = 0;
    for (let m = 0; m < 12; m++) {
      sum += bal;
      bal = bal * (1 + i) - pi;
    }
    const avg = sum / 12;
    const annualFee = (avg * annualFeePct) / 100;
    years.push({ year: y, avgScheduledBalance: r2(avg), annualFee: r2(annualFee), monthlyFee: r2(annualFee / 12) });
  }
  const monthlyTaxAndInsurance = (annualPropertyTax + annualInsurance) / 12;
  const first = years[0];
  const last = years[years.length - 1];
  return {
    baseLoan,
    upfrontFee: r2(upfrontFee),
    loanAmount: r2(loanAmount),
    principalAndInterest: r2(pi),
    firstYearMonthlyFee: first.monthlyFee,
    lastYearMonthlyFee: last.monthlyFee,
    firstYearPayment: r2(pi + first.monthlyFee + monthlyTaxAndInsurance),
    lastYearPayment: r2(pi + last.monthlyFee + monthlyTaxAndInsurance),
    monthlyTaxAndInsurance: r2(monthlyTaxAndInsurance),
    totalAnnualFees: r2(years.reduce((a, y) => a + y.annualFee, 0)),
    cashDueAtClosingForFee: addUpfrontToLoan ? 0 : r2(upfrontFee),
    years,
    upfrontOverCap: upfrontFeePct > STATUTORY_UPFRONT_CAP_PCT,
    annualOverCap: annualFeePct > STATUTORY_ANNUAL_CAP_PCT,
  };
}
