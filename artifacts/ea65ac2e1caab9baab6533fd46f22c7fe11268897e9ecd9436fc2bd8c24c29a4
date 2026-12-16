// 1031 like-kind exchange engine (mindmap pass 2026-12-16). Standalone, no React/DOM.
//
// Sources and conventions:
//   • IRS Instructions for Form 8824: gain is recognized only to the extent of cash and other (non-like-kind) property
//     received ("boot"); boot also includes net liabilities relieved (liabilities the other party assumed, minus liabilities
//     you assumed and cash you paid). The replacement property must be identified within 45 days of the transfer and received
//     within 180 days or the due date of the return (with extensions), whichever is earlier.
//   • Basis of the replacement property = adjusted basis given up + liabilities assumed + cash paid - liabilities relieved
//     - cash received + gain recognized (Form 8824 line 25 logic).
//   • Tax is priced with the site's rental-sale engine constants (src/lib/rental-sale-tax.ts): the depreciation part at the 25%
//     unrecaptured section 1250 ceiling, the rest across the 2026 0/15/20% bands.
// ASSUMPTION (not specified in the IRS instructions): recognized gain is taxed depreciation-first, a conservative order.
// Left out: NIIT, state tax, AMT, installment sales, related-party and personal-use rules, exchange fees, replacement closing costs.

import { LTCG_TOPS_2026, RECAPTURE_MAX_RATE, type SaleFilingStatus } from "./rental-sale-tax";

export interface ExchangeInput {
  salePrice: number;
  sellingCostsPct: number;
  purchasePrice: number;
  purchaseClosingCosts: number;
  improvements: number;
  depreciation: number;
  status: SaleFilingStatus;
  otherTaxableIncome: number;
  replacementPrice: number;
  oldMortgage: number;
  newMortgage: number;
  /** Cash you take out of the sale proceeds instead of reinvesting. */
  cashTakenOut: number;
  /** Cash you add at closing beyond the sale proceeds and new mortgage. */
  extraCashAdded: number;
}

export interface ExchangeResult {
  valid: boolean;
  amountRealized: number;
  adjustedBasis: number;
  realizedGain: number;
  netProceeds: number;
  /** Replacement price minus all sources; positive = short, negative = unspent cash. */
  fundingGap: number;
  /** Cash added at closing after covering any shortfall. */
  cashAdded: number;
  cashReceived: number;
  netMortgageRelief: number;
  boot: number;
  recognizedGain: number;
  deferredGain: number;
  replacementBasis: number;
  taxPlainSale: number;
  taxNowWithExchange: number;
  taxDeferred: number;
  warnings: string[];
}

const clean = (v: number) => (Number.isFinite(v) ? Math.max(0, v) : 0);
const r2 = (v: number) => Math.round(v * 100) / 100;

/** Federal tax on a gain, depreciation part first at 25%, remainder across the 0/15/20% bands. */
export function taxOnGain(gain: number, depreciation: number, otherIncome: number, status: SaleFilingStatus): number {
  const g = Math.max(0, gain);
  const rec = Math.min(clean(depreciation), g);
  const rem = g - rec;
  const [top0, top15] = LTCG_TOPS_2026[status];
  const start = clean(otherIncome) + rec;
  const end = start + rem;
  const slice = (lo: number, hi: number) => Math.max(0, Math.min(end, hi) - Math.max(start, lo));
  return r2(rec * RECAPTURE_MAX_RATE + slice(0, top0) * 0 + slice(top0, top15) * 0.15 + slice(top15, Infinity) * 0.2);
}

export function computeExchange(i: ExchangeInput): ExchangeResult {
  const sale = clean(i.salePrice);
  const repl = clean(i.replacementPrice);
  const empty: ExchangeResult = {
    valid: false, amountRealized: 0, adjustedBasis: 0, realizedGain: 0, netProceeds: 0, fundingGap: 0, cashAdded: 0, cashReceived: 0,
    netMortgageRelief: 0, boot: 0, recognizedGain: 0, deferredGain: 0, replacementBasis: 0, taxPlainSale: 0, taxNowWithExchange: 0,
    taxDeferred: 0, warnings: [],
  };
  if (sale <= 0 || repl <= 0) return empty;

  const warnings: string[] = [];
  const amountRealized = sale * (1 - Math.min(100, clean(i.sellingCostsPct)) / 100);
  const depr = clean(i.depreciation);
  const adjustedBasis = clean(i.purchasePrice) + clean(i.purchaseClosingCosts) + clean(i.improvements) - depr;
  const realizedGain = amountRealized - adjustedBasis;
  const oldMtg = clean(i.oldMortgage);
  const newMtg = clean(i.newMortgage);
  const cashOut = clean(i.cashTakenOut);
  const netProceeds = amountRealized - oldMtg;
  if (netProceeds < 0) warnings.push("The old mortgage is larger than the sale proceeds, so the sale would not cover the payoff.");
  if (cashOut > Math.max(0, netProceeds)) warnings.push("Cash taken out is larger than the net sale proceeds.");

  const sources = netProceeds - cashOut + newMtg + clean(i.extraCashAdded);
  const gap = repl - sources;
  const cashAdded = clean(i.extraCashAdded) + Math.max(0, gap);
  const unspent = Math.max(0, -gap);
  if (gap > 0.5) warnings.push(`The replacement price is $${Math.round(gap).toLocaleString("en-US")} more than the net proceeds, new mortgage and cash you added. The calculator treats that gap as extra cash you add at closing.`);
  if (unspent > 0.5) warnings.push(`$${Math.round(unspent).toLocaleString("en-US")} of the sale proceeds is not used to buy the replacement. The calculator treats it as cash received, which is taxable boot.`);

  const cashReceived = cashOut + unspent;
  const netMortgageRelief = Math.max(0, oldMtg - newMtg - cashAdded);
  const boot = cashReceived + netMortgageRelief;
  const recognizedGain = Math.max(0, Math.min(realizedGain, boot));
  const deferredGain = Math.max(0, realizedGain) - recognizedGain;
  const replacementBasis = adjustedBasis + newMtg + cashAdded - oldMtg - cashReceived + recognizedGain;
  const status = i.status;
  const taxPlainSale = taxOnGain(realizedGain, depr, i.otherTaxableIncome, status);
  const taxNowWithExchange = taxOnGain(recognizedGain, depr, i.otherTaxableIncome, status);
  if (realizedGain <= 0) warnings.push("There is no gain on this sale after selling costs and depreciation, so an exchange defers no tax.");
  return {
    valid: true,
    amountRealized: r2(amountRealized),
    adjustedBasis: r2(adjustedBasis),
    realizedGain: r2(realizedGain),
    netProceeds: r2(netProceeds),
    fundingGap: r2(gap),
    cashAdded: r2(cashAdded),
    cashReceived: r2(cashReceived),
    netMortgageRelief: r2(netMortgageRelief),
    boot: r2(boot),
    recognizedGain: r2(recognizedGain),
    deferredGain: r2(deferredGain),
    replacementBasis: r2(replacementBasis),
    taxPlainSale,
    taxNowWithExchange,
    taxDeferred: r2(taxPlainSale - taxNowWithExchange),
    warnings,
  };
}

/** Add `days` to an ISO date ("YYYY-MM-DD") and return an ISO date, or "" when the date is invalid. */
export function addDays(iso: string, days: number): string {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(iso)) return "";
  const d = new Date(`${iso}T00:00:00Z`);
  if (Number.isNaN(d.getTime())) return "";
  d.setUTCDate(d.getUTCDate() + days);
  return d.toISOString().slice(0, 10);
}
