// Mortgage offer comparison engine (keyword-gap pass 2026-12-06, batch 3). Pure arithmetic on reader-entered Loan Estimate figures;
// no rates are supplied. CFPB: points are 1% of the loan amount each and lower the rate for more cash at closing; lender credits
// lower closing costs for a higher rate (https://www.consumerfinance.gov/ask-cfpb/what-are-discount-points-and-lender-credits-and-how-do-they-work-en-136/,
// captured to research/sources/cfpb-points-credits.txt). Cost at the horizon = upfront cash + interest paid in the months kept
// (principal repaid is equity, not cost). Break-even month between two offers = upfront cost difference / monthly payment difference.
export interface OfferInput { label: string; amount: number; ratePct: number; termYears: number; pointsPct: number; otherFees: number; lenderCredit: number }
export interface OfferResult {
  label: string; payment: number; upfront: number; monthsKept: number; interestPaid: number; costAtHorizon: number; balanceAtHorizon: number;
}
export interface OffersOutput { offers: OfferResult[]; bestIndex: number; breakEven: Array<{ a: number; b: number; month: number | null; note: string }>; horizonMonths: number }
export const MAX_OFFERS = 3;
const r2 = (x: number) => Math.round(x * 100) / 100;

export function computeOffer(o: OfferInput, horizonYears: number): OfferResult | null {
  const { amount, ratePct, termYears, pointsPct, otherFees, lenderCredit } = o;
  if (![amount, ratePct, termYears, pointsPct, otherFees, lenderCredit, horizonYears].every(Number.isFinite)) return null;
  if (!(amount > 0) || ratePct < 0 || ratePct > 30 || !Number.isInteger(termYears) || termYears < 1 || termYears > 50) return null;
  if (pointsPct < 0 || pointsPct > 10 || otherFees < 0 || lenderCredit < 0 || !(horizonYears > 0)) return null;
  const n = termYears * 12, i = ratePct / 1200;
  const pay = i === 0 ? amount / n : (amount * i) / (1 - Math.pow(1 + i, -n));
  const kept = Math.min(Math.round(horizonYears * 12), n);
  let bal = amount, interest = 0;
  for (let m = 0; m < kept; m++) { const it = bal * i; interest += it; bal = bal + it - pay; }
  const upfront = (amount * pointsPct) / 100 + otherFees - lenderCredit;
  return { label: o.label, payment: r2(pay), upfront: r2(upfront), monthsKept: kept, interestPaid: r2(interest), costAtHorizon: r2(upfront + interest), balanceAtHorizon: r2(Math.max(bal, 0)) };
}

export function compareOffers(offers: OfferInput[], horizonYears: number): OffersOutput | null {
  if (offers.length < 2 || offers.length > MAX_OFFERS) return null;
  const res = offers.map((o) => computeOffer(o, horizonYears));
  if (res.some((r) => r == null)) return null;
  const rs = res as OfferResult[];
  let best = 0;
  rs.forEach((r, i) => { if (r.costAtHorizon < rs[best].costAtHorizon) best = i; });
  const breakEven: OffersOutput["breakEven"] = [];
  for (let a = 0; a < rs.length; a++) for (let b = a + 1; b < rs.length; b++) {
    const hi = rs[a].upfront >= rs[b].upfront ? a : b, lo = hi === a ? b : a; // hi = pays more upfront
    const up = rs[hi].upfront - rs[lo].upfront, save = rs[lo].payment - rs[hi].payment;
    if (up <= 0 && save >= 0) breakEven.push({ a, b, month: 0, note: `${rs[hi].label} costs no more upfront and has the lower or equal payment.` });
    else if (up > 0 && save > 0) breakEven.push({ a, b, month: Math.ceil(up / save), note: `${rs[hi].label} pays back its extra upfront cost after this many months.` });
    else breakEven.push({ a, b, month: null, note: "No break-even: the offer with the higher upfront cost also has the higher or equal payment." });
  }
  return { offers: rs, bestIndex: best, breakEven, horizonMonths: rs[0].monthsKept };
}
