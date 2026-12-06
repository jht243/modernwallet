// Home equity loan engine (keyword-gap pass 2026-12-06, batch 3). Maximum borrowing = home value x lender combined loan-to-value (CLTV)
// cap - existing mortgage balance. The cap is lender-set; the default 80% is an editable assumption, not a rule. CFPB: a home equity
// loan is a lump sum borrowed against home equity, usually a second mortgage on top of the first
// (https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-home-equity-loan-and-a-home-equity-line-of-credit-heloc-en-247/,
// research/sources/cfpb-heloc-vs-home-equity-loan.txt). Fixed rate, level payments, whole years; no rates supplied by this site.
export interface HeInput { homeValue: number; mortgageBalance: number; maxCltvPct: number; requested: number; ratePct: number; termYears: number; closingCosts: number }
export interface HeResult {
  maxLoan: number; loan: number; payment: number; totalInterest: number; totalPaid: number; equityBefore: number; equityLeft: number; cltvAfterPct: number; cappedByCltv: boolean; closingCosts: number;
}
const r2 = (x: number) => Math.round(x * 100) / 100;
export function computeHomeEquityLoan(i: HeInput): HeResult | null {
  const { homeValue, mortgageBalance, maxCltvPct, requested, ratePct, termYears, closingCosts } = i;
  if (![homeValue, mortgageBalance, maxCltvPct, requested, ratePct, termYears, closingCosts].every(Number.isFinite)) return null;
  if (!(homeValue > 0) || mortgageBalance < 0 || maxCltvPct <= 0 || maxCltvPct > 100 || requested < 0 || ratePct < 0 || ratePct > 30 || closingCosts < 0) return null;
  if (!Number.isInteger(termYears) || termYears < 1 || termYears > 40) return null;
  const maxLoan = Math.max(0, (homeValue * maxCltvPct) / 100 - mortgageBalance);
  if (maxLoan <= 0) return { maxLoan: 0, loan: 0, payment: 0, totalInterest: 0, totalPaid: 0, equityBefore: r2(homeValue - mortgageBalance), equityLeft: r2(homeValue - mortgageBalance), cltvAfterPct: r2((mortgageBalance / homeValue) * 100), cappedByCltv: true, closingCosts };
  const want = requested > 0 ? requested : maxLoan;
  const loan = Math.min(want, maxLoan);
  const n = termYears * 12, m = ratePct / 1200;
  const pay = m === 0 ? loan / n : (loan * m) / (1 - Math.pow(1 + m, -n));
  return {
    maxLoan: r2(maxLoan), loan: r2(loan), payment: r2(pay), totalInterest: r2(pay * n - loan), totalPaid: r2(pay * n),
    equityBefore: r2(homeValue - mortgageBalance), equityLeft: r2(homeValue - mortgageBalance - loan),
    cltvAfterPct: r2(((mortgageBalance + loan) / homeValue) * 100), cappedByCltv: requested > maxLoan, closingCosts,
  };
}
