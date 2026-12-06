// Sales tax engine (keyword-gap pass 2026-12-06). Pure arithmetic on a reader-entered combined rate; no rate table
// is stored, so nothing here can go stale. All money math runs in integer cents (round half up).
//   add mode:    tax = price x rate, total = price + tax
//   remove mode: pre-tax = total / (1 + rate), tax = total - pre-tax
// Rounding: "receipt" taxes the whole subtotal once; "item" rounds the tax on one unit to the cent, then multiplies
// by the quantity. States and sellers differ on which they use, so both results are shown when they differ.

export const MAX_RATE_PCT = 25;
export const MAX_QUANTITY = 10000;

export interface SalesTaxInput {
  mode: "add" | "remove";
  /** add mode: price of one item before tax. remove mode: the total you paid including tax. */
  amount: number;
  statePct: number;
  /** County, city and district rates added together. */
  localPct: number;
  /** Number of identical items (add mode). */
  quantity: number;
}

export interface SalesTaxResult {
  mode: "add" | "remove";
  combinedPct: number;
  quantity: number;
  /** All values in dollars. */
  preTax: number;
  tax: number;
  total: number;
  /** add mode: tax computed on each unit then multiplied; equals `tax` when quantity is 1. */
  taxPerItemRounded: number;
  totalPerItemRounded: number;
  roundingGap: number;
}

const toCents = (x: number) => Math.round(x * 100 + 1e-9);

export function computeSalesTax(input: SalesTaxInput): SalesTaxResult | null {
  const { mode, amount, statePct, localPct, quantity } = input;
  if (![amount, statePct, localPct, quantity].every(Number.isFinite)) return null;
  if (!(amount > 0) || statePct < 0 || localPct < 0) return null;
  const combinedPct = Math.round((statePct + localPct) * 10000) / 10000;
  if (combinedPct > MAX_RATE_PCT) return null;
  const q = mode === "add" ? quantity : 1;
  if (!Number.isInteger(q) || q < 1 || q > MAX_QUANTITY) return null;
  const rate = combinedPct / 100;
  const amtC = toCents(amount);

  if (mode === "add") {
    const subtotalC = amtC * q;
    const taxC = Math.round(subtotalC * rate + 1e-9);
    const unitTaxC = Math.round(amtC * rate + 1e-9);
    const perItemTaxC = unitTaxC * q;
    return {
      mode,
      combinedPct,
      quantity: q,
      preTax: subtotalC / 100,
      tax: taxC / 100,
      total: (subtotalC + taxC) / 100,
      taxPerItemRounded: perItemTaxC / 100,
      totalPerItemRounded: (subtotalC + perItemTaxC) / 100,
      roundingGap: (perItemTaxC - taxC) / 100,
    };
  }
  const preC = Math.round(amtC / (1 + rate) + 1e-9);
  const taxC = amtC - preC;
  return {
    mode,
    combinedPct,
    quantity: 1,
    preTax: preC / 100,
    tax: taxC / 100,
    total: amtC / 100,
    taxPerItemRounded: taxC / 100,
    totalPerItemRounded: amtC / 100,
    roundingGap: 0,
  };
}
