import { useMemo, useState } from "react";
import { computeExchange, addDays, type ExchangeInput } from "../lib/exchange-1031";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";
import CopyResultButton from "./CopyResultButton";
import ToolPicks, { book } from "./ToolPicks";

// 1031 exchange island (mindmap pass 2026-12-16). Realized gain, boot (cash plus net mortgage relief), recognized and deferred gain,
// the replacement-property basis, federal tax now versus a plain sale, and the 45-day and 180-day deadlines. Engine: src/lib/exchange-1031.ts
// (IRS Form 8824 instructions); tax priced with the rental-sale engine constants. Every scenario states its sources and uses.

interface Props {
  initialData?: Partial<ExchangeInput & { saleDate: string }>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: ExchangeInput & { saleDate: string } = {
  salePrice: 450000,
  sellingCostsPct: 6,
  purchasePrice: 250000,
  purchaseClosingCosts: 7500,
  improvements: 20000,
  depreciation: 60000,
  status: "mfj",
  otherTaxableIncome: 90000,
  replacementPrice: 500000,
  oldMortgage: 200000,
  newMortgage: 250000,
  cashTakenOut: 0,
  extraCashAdded: 27000,
  saleDate: "2027-03-01",
};

export default function Exchange1031Calculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState({ ...DEFAULTS, ...initialData });
  const set = (patch: Partial<typeof v>) => setV((s) => ({ ...s, ...patch }));
  const r = useMemo(() => computeExchange(v), [v]);
  const id45 = addDays(v.saleDate, 45);
  const id180 = addDays(v.saleDate, 180);
  const summary = r.valid
    ? `1031 exchange estimate: realized gain ${fmtUSD(r.realizedGain)}, boot ${fmtUSD(r.boot)}, recognized gain ${fmtUSD(r.recognizedGain)}, deferred gain ${fmtUSD(r.deferredGain)}. Federal tax now ${fmtUSD(r.taxNowWithExchange)} against ${fmtUSD(r.taxPlainSale)} on a plain sale, so about ${fmtUSD(r.taxDeferred)} is deferred. Replacement basis ${fmtUSD(r.replacementBasis)}. Estimate only (themodernwallet.com).`
    : "";

  return (
    <div style={S.wrap} data-tool="1031-exchange-calculator">
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs}>
          <div style={{ fontSize: "0.8rem", fontWeight: 700, color: "#2A6A58", textTransform: "uppercase", letterSpacing: "0.04em" }}>The property you sell</div>
          <div style={S.twoCol}>
            <Field label="Sale price"><MoneyInput value={v.salePrice} onChange={(x) => set({ salePrice: x })} /></Field>
            <Field label="Selling costs (%)"><PctInput value={v.sellingCostsPct} onChange={(x) => set({ sellingCostsPct: x })} label="Selling costs percent" /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Original purchase price"><MoneyInput value={v.purchasePrice} onChange={(x) => set({ purchasePrice: x })} /></Field>
            <Field label="Purchase closing costs"><MoneyInput value={v.purchaseClosingCosts} onChange={(x) => set({ purchaseClosingCosts: x })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Capital improvements"><MoneyInput value={v.improvements} onChange={(x) => set({ improvements: x })} /></Field>
            <Field label="Depreciation claimed"><MoneyInput value={v.depreciation} onChange={(x) => set({ depreciation: x })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Filing status">
              <select style={S.input} value={v.status} onChange={(e) => set({ status: e.target.value as ExchangeInput["status"] })}>
                <option value="mfj">Married filing jointly</option>
                <option value="single">Single</option>
              </select>
            </Field>
            <Field label="Other taxable income"><MoneyInput value={v.otherTaxableIncome} onChange={(x) => set({ otherTaxableIncome: x })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Mortgage paid off at sale"><MoneyInput value={v.oldMortgage} onChange={(x) => set({ oldMortgage: x })} /></Field>
            <Field label="Date you transfer the property">
              <input style={S.input} type="date" value={v.saleDate} onChange={(e) => set({ saleDate: e.target.value })} />
            </Field>
          </div>
          <div style={{ fontSize: "0.8rem", fontWeight: 700, color: "#2A6A58", textTransform: "uppercase", letterSpacing: "0.04em", marginTop: 4 }}>The replacement property</div>
          <div style={S.twoCol}>
            <Field label="Replacement price"><MoneyInput value={v.replacementPrice} onChange={(x) => set({ replacementPrice: x })} /></Field>
            <Field label="New mortgage"><MoneyInput value={v.newMortgage} onChange={(x) => set({ newMortgage: x })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Cash you take out"><MoneyInput value={v.cashTakenOut} onChange={(x) => set({ cashTakenOut: x })} /></Field>
            <Field label="Extra cash you add"><MoneyInput value={v.extraCashAdded} onChange={(x) => set({ extraCashAdded: x })} /></Field>
          </div>
          <p style={S.hint}>
            The money must balance: net sale proceeds, minus the cash you take out, plus the new mortgage and the cash you add, should equal the replacement price. The calculator tells you when it does not and shows how it treated the gap.
          </p>
        </div>

        <div style={S.results} aria-live="polite">
          {!r.valid ? (
            <p style={S.hint}>Enter a sale price and a replacement price to see what the exchange defers.</p>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Federal tax deferred (estimate)</span>
                <span style={S.bigValue}>{fmtUSD(r.taxDeferred)}</span>
                <span style={S.bigSub}>{fmtUSD(r.taxNowWithExchange)} due now with the exchange, against {fmtUSD(r.taxPlainSale)} on a plain sale. Deferred, not erased.</span>
              </div>
              <div style={S.statRow}>
                <Stat label="Realized gain" value={fmtUSD(r.realizedGain)} />
                <Stat label="Boot (cash + net mortgage relief)" value={fmtUSD(r.boot)} />
              </div>
              <div style={S.statRow}>
                <Stat label="Gain recognized now" value={fmtUSD(r.recognizedGain)} />
                <Stat label="Gain deferred" value={fmtUSD(r.deferredGain)} />
              </div>
              <div style={S.statRow}>
                <Stat label="Replacement property basis" value={fmtUSD(r.replacementBasis)} />
                <Stat label="Net sale proceeds" value={fmtUSD(r.netProceeds)} />
              </div>
              <table style={{ width: "100%", borderCollapse: "collapse", fontSize: "0.8rem", fontVariantNumeric: "tabular-nums" }} aria-label="Sources and uses of the exchange money">
                <caption style={{ textAlign: "left", fontSize: "0.75rem", color: "#666", paddingBottom: 4 }}>Sources and uses of the money</caption>
                <tbody>
                  {[
                    ["Net sale proceeds after the old mortgage", r.netProceeds],
                    ["Minus cash you take out", -Math.min(v.cashTakenOut, Math.max(0, r.netProceeds))],
                    ["Plus new mortgage", v.newMortgage],
                    ["Plus cash you add", r.cashAdded],
                  ].map(([label, amt]) => (
                    <tr key={String(label)}>
                      <td style={{ padding: "3px 6px", borderBottom: "1px solid #EEF4F1" }}>{label}</td>
                      <td style={{ padding: "3px 6px", borderBottom: "1px solid #EEF4F1", textAlign: "right" }}>{fmtUSD(Number(amt))}</td>
                    </tr>
                  ))}
                  <tr>
                    <td style={{ padding: "3px 6px", fontWeight: 700 }}>Replacement price</td>
                    <td style={{ padding: "3px 6px", textAlign: "right", fontWeight: 700 }}>{fmtUSD(v.replacementPrice)}</td>
                  </tr>
                </tbody>
              </table>
              {r.warnings.map((w) => <p key={w} style={{ ...S.hint, color: "#8a5a00" }}>{w}</p>)}
              <div style={{ ...S.aprBox, ...S.aprWarn }}>
                <span style={S.aprLabel}>Deadlines from the transfer date</span>
                <span style={{ ...S.aprNote, color: "#444" }}>
                  {id45 ? <>Identify replacement property in writing by <strong>{id45}</strong> (45 days). Receive it by <strong>{id180}</strong> (180 days) or your tax return due date with extensions, whichever is earlier.</> : "Enter a valid transfer date to see the 45-day and 180-day deadlines."}
                </span>
              </div>
              <CopyResultButton text={summary} />
              <ToolPicks
                tool="1031-exchange-calculator"
                heading="Further reading on real estate taxes"
                picks={[
                  book("hanTaxStrategies", "Tax strategies for rental owners, including how exchanges fit with depreciation."),
                  book("hanAdvancedTax", "Deeper coverage of deferral and cost segregation for investors."),
                ]}
              />
            </>
          )}
          <div style={S.disclaimer}>
            Estimate only, federal tax for 2026. It taxes recognized gain depreciation-first at the 25% ceiling and then at 0%, 15% and 20%, which is a conservative assumption. It leaves out the 3.8% Net Investment Income Tax, state tax, the alternative minimum tax, installment sales, exchange fees and related-party rules. Rules: <a href="https://www.irs.gov/instructions/i8824" target="_blank" rel="noopener noreferrer">IRS Instructions for Form 8824</a>. Confirm the plan with a CPA and a qualified intermediary before you sell.
          </div>
        </div>
      </div>
    </div>
  );
}
