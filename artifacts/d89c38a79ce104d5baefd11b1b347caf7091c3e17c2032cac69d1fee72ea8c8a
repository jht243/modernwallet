// Lease vs buy engine (mindmap pass 2026-12-16). Standalone, no React/DOM.
//
// Sources and conventions:
//   • Regulation M, 12 CFR 1013.4, defines the lease DISCLOSURE terms only: adjusted capitalized cost, residual value,
//     "depreciation and any amortized amounts" (adjusted capitalized cost minus residual value) and the rent charge (the total of
//     base periodic payments minus depreciation and any amortized amounts).
//   • The payment formula is the standard lease-payment calculation, NOT Regulation M text: rent charge = (adjusted capitalized
//     cost + residual value) x money factor per month; money factor x 2,400 is the APR equivalent (an industry convention).
//   • The loan is a standard fully amortizing loan; net cost of buying = cash paid out over the hold minus the equity left at the end
//     (assumed resale value minus the loan balance).
// Left out on purpose: opportunity cost of the cash tied up in the down payment on either side, mileage and wear charges,
// disposition fees, insurance differences, early termination, and state tax rules beyond the sales tax percentages entered.

export interface LeaseVsBuyInput {
  price: number;
  capReduction: number;
  residualPct: number;
  moneyFactor: number;
  leaseTermMonths: number;
  leaseFees: number;
  leaseTaxPct: number;
  down: number;
  loanAprPct: number;
  loanTermMonths: number;
  buyFees: number;
  buyTaxPct: number;
  resalePct: number;
  holdMonths: number;
}

export interface LeaseVsBuyResult {
  valid: boolean;
  warnings: string[];
  adjustedCapCost: number;
  residualValue: number;
  depreciationPart: number;
  rentCharge: number;
  leasePayment: number;
  leasePaymentWithTax: number;
  aprEquivalentPct: number;
  leaseTotalCost: number;
  loanAmount: number;
  loanPayment: number;
  loanBalanceAtHold: number;
  assumedResale: number;
  buyCashOut: number;
  buyNetCost: number;
  buyMinusLease: number;
  breakEvenResalePct: number;
  breakEvenResaleDollars: number;
  /** Net cost of buying at several resale percentages, for the bar chart. */
  byResale: { resalePct: number; buyNetCost: number }[];
  cheaper: "lease" | "buy" | "tie";
}

const clean = (v: number) => (Number.isFinite(v) ? Math.max(0, v) : 0);
const r2 = (v: number) => Math.round(v * 100) / 100;

export function loanPayment(principal: number, aprPct: number, months: number): number {
  if (months <= 0 || principal <= 0) return 0;
  const r = aprPct / 100 / 12;
  if (r === 0) return principal / months;
  return (principal * r) / (1 - Math.pow(1 + r, -months));
}

export function computeLeaseVsBuy(i: LeaseVsBuyInput): LeaseVsBuyResult {
  const price = clean(i.price);
  const term = Math.round(clean(i.leaseTermMonths));
  const loanTerm = Math.round(clean(i.loanTermMonths));
  const hold = Math.min(Math.round(clean(i.holdMonths)), loanTerm);
  const warnings: string[] = [];
  const empty: LeaseVsBuyResult = {
    valid: false, warnings, adjustedCapCost: 0, residualValue: 0, depreciationPart: 0, rentCharge: 0, leasePayment: 0,
    leasePaymentWithTax: 0, aprEquivalentPct: 0, leaseTotalCost: 0, loanAmount: 0, loanPayment: 0, loanBalanceAtHold: 0,
    assumedResale: 0, buyCashOut: 0, buyNetCost: 0, buyMinusLease: 0, breakEvenResalePct: 0, breakEvenResaleDollars: 0,
    byResale: [], cheaper: "tie",
  };
  if (price <= 0 || term <= 0 || loanTerm <= 0 || hold <= 0) return empty;
  if (clean(i.holdMonths) > loanTerm) warnings.push("The hold period is longer than the loan term, so the calculator uses the loan term.");
  if (hold !== term) warnings.push("The lease term and the hold period differ. The lease total covers the lease term only, so compare costs over the same number of months.");
  const residualPct = Math.min(100, clean(i.residualPct));
  const capReduction = Math.min(clean(i.capReduction), price);
  const adjCap = price - capReduction;
  const residual = (price * residualPct) / 100;
  if (residual > adjCap) warnings.push("The residual value is higher than the adjusted capitalized cost, so the lease depreciation part is zero.");
  const depreciation = Math.max(0, adjCap - residual) / term;
  const rent = (adjCap + residual) * Math.min(0.05, clean(i.moneyFactor));
  const payment = depreciation + rent;
  const paymentTax = payment * (1 + clean(i.leaseTaxPct) / 100);
  const leaseTotal = capReduction + clean(i.leaseFees) + paymentTax * term;

  const tax = (price * clean(i.buyTaxPct)) / 100;
  const down = Math.min(clean(i.down), price + tax);
  const loan = price + tax - down;
  const pay = loanPayment(loan, i.loanAprPct, loanTerm);
  const r = i.loanAprPct / 100 / 12;
  let bal = loan;
  for (let m = 0; m < hold; m++) bal = Math.max(0, bal * (1 + r) - pay);
  const cashOut = down + clean(i.buyFees) + pay * hold;
  const buyNet = (resalePct: number) => cashOut - ((price * resalePct) / 100 - bal);
  const resalePct = Math.min(150, clean(i.resalePct));
  const net = buyNet(resalePct);
  const beResale = ((cashOut - leaseTotal + bal) / price) * 100;
  const diff = net - leaseTotal;
  const byResale = [40, 50, 60, 70, 80].map((p) => ({ resalePct: p, buyNetCost: r2(buyNet(p)) }));
  return {
    valid: true,
    warnings,
    adjustedCapCost: r2(adjCap),
    residualValue: r2(residual),
    depreciationPart: r2(depreciation),
    rentCharge: r2(rent),
    leasePayment: r2(payment),
    leasePaymentWithTax: r2(paymentTax),
    aprEquivalentPct: r2(clean(i.moneyFactor) * 2400),
    leaseTotalCost: r2(leaseTotal),
    loanAmount: r2(loan),
    loanPayment: r2(pay),
    loanBalanceAtHold: r2(bal),
    assumedResale: r2((price * resalePct) / 100),
    buyCashOut: r2(cashOut),
    buyNetCost: r2(net),
    buyMinusLease: r2(diff),
    breakEvenResalePct: r2(beResale),
    breakEvenResaleDollars: r2((beResale / 100) * price),
    byResale,
    cheaper: Math.abs(diff) < 1 ? "tie" : diff < 0 ? "buy" : "lease",
  };
}
