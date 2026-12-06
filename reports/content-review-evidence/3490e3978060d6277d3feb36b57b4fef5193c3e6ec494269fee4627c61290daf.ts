// Mortgage term comparison engine (keyword-gap pass 2026-12-06, batch 4). Level payment and total interest for the same loan amount and rate
// at several terms. No rates are supplied. Qualified mortgage note: 12 CFR 1026.43(e)(2)(ii) requires a loan term that does not exceed
// 30 years for a qualified mortgage (https://www.consumerfinance.gov/rules-policy/regulations/1026/43/, research/sources/cfpb-1026-43-qm-term.txt).
export const TERMS = [15, 20, 30, 40, 50] as const;
export interface TermInput { amount: number; ratePct: number; baseTerm: number }
export interface TermRow { years: number; payment: number; totalInterest: number; totalPaid: number; paymentVsBasePct: number; interestVsBasePct: number; exceedsQmTerm: boolean }
const r2 = (x: number) => Math.round(x * 100) / 100;
export function paymentFor(amount: number, ratePct: number, years: number): number {
  const n = years * 12, i = ratePct / 1200;
  return i === 0 ? amount / n : (amount * i) / (1 - Math.pow(1 + i, -n));
}
export function compareTerms(i: TermInput): TermRow[] | null {
  const { amount, ratePct, baseTerm } = i;
  if (![amount, ratePct, baseTerm].every(Number.isFinite) || !(amount > 0) || ratePct < 0 || ratePct > 30 || !(TERMS as readonly number[]).includes(baseTerm)) return null;
  const basePay = paymentFor(amount, ratePct, baseTerm);
  const baseInt = basePay * baseTerm * 12 - amount;
  return TERMS.map((y) => {
    const p = paymentFor(amount, ratePct, y); const ti = p * y * 12 - amount;
    return { years: y, payment: r2(p), totalInterest: r2(ti), totalPaid: r2(p * y * 12), paymentVsBasePct: baseInt === 0 ? 0 : r2(((p - basePay) / basePay) * 100), interestVsBasePct: baseInt === 0 ? 0 : r2(((ti - baseInt) / baseInt) * 100), exceedsQmTerm: y > 30 };
  });
}
