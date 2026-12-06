import { useMemo, useState } from "react";
import { computeSalesTax, MAX_RATE_PCT, MAX_QUANTITY, type SalesTaxInput } from "../lib/sales-tax";
import { fmtUSD, fmtPct } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// Sales tax calculator island (keyword-gap pass 2026-12-06). Logic: src/lib/sales-tax.ts. No rates are stored.

interface Props {
  initialData?: Partial<SalesTaxInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: SalesTaxInput = { mode: "add", amount: 50, statePct: 7, localPct: 0, quantity: 1 };

export default function SalesTaxCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<SalesTaxInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computeSalesTax(v), [v]);
  const set = (p: Partial<SalesTaxInput>) => setV((s) => ({ ...s, ...p }));
  const add = v.mode === "add";

  return (
    <div style={S.wrap}>
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs}>
          <Field label="What do you want to find?">
            <select style={S.input} value={v.mode} onChange={(e) => set({ mode: e.target.value as SalesTaxInput["mode"] })} aria-label="Calculation mode">
              <option value="add">Add tax to a price (find the total)</option>
              <option value="remove">Remove tax from a total (find the pre-tax price)</option>
            </select>
          </Field>
          <Field label={add ? "Price of one item before tax" : "Total paid, tax included"}><MoneyInput value={v.amount} onChange={(x) => set({ amount: x })} /></Field>
          <div style={S.twoCol}>
            <Field label="State rate"><PctInput value={v.statePct} onChange={(x) => set({ statePct: Math.min(MAX_RATE_PCT, x) })} label="State rate" /></Field>
            <Field label="Local rate (county, city, district)"><PctInput value={v.localPct} onChange={(x) => set({ localPct: Math.min(MAX_RATE_PCT, x) })} label="Local rate" /></Field>
          </div>
          {add && <Field label="Quantity"><NumInput value={v.quantity} onChange={(x) => set({ quantity: Math.min(MAX_QUANTITY, Math.round(x)) })} /></Field>}
          <p style={S.hint}>
            The 7% state rate is a placeholder for illustration. Enter your own combined rate from your receipt or your state revenue department. Rates are not stored here.
          </p>
        </div>

        <div style={S.results} aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}>
              <span style={S.bigLabel}>Check your entries</span>
              <span style={S.bigSub}>Enter an amount above $0, a combined rate up to {MAX_RATE_PCT}% and, in add mode, a whole quantity from 1 to {MAX_QUANTITY}.</span>
            </div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>{add ? "Total with tax" : "Price before tax"}</span>
                <span style={S.bigValue}>{fmtUSD(add ? r.total : r.preTax, { cents: true })}</span>
                <span style={S.bigSub}>At a combined rate of {fmtPct(r.combinedPct, 3)}</span>
              </div>
              <div style={S.statRow}>
                <Stat label="Sales tax" value={fmtUSD(r.tax, { cents: true })} />
                <Stat label={add ? "Subtotal before tax" : "Total paid"} value={fmtUSD(add ? r.preTax : r.total, { cents: true })} />
              </div>
              {add && r.quantity > 1 && r.roundingGap !== 0 && (
                <div style={{ ...S.aprBox, ...S.aprWarn }} role="note">
                  <span style={S.aprLabel}>Rounding differs</span>
                  <span style={S.aprNote}>Taxing the whole subtotal gives {fmtUSD(r.tax, { cents: true })} of tax. Rounding the tax on one item first gives {fmtUSD(r.taxPerItemRounded, { cents: true })}. Your receipt follows your seller's method.</span>
                </div>
              )}
              <div style={S.disclaimer}>
                Applies one rate to the whole amount. Exempt items, rate caps, tax holidays and special local taxes can change what you owe, so check your receipt or your state revenue department.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
