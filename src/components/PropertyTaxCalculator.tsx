import { useMemo, useState } from "react";
import { computePropertyTax, type PtInput, type RateUnit } from "../lib/property-tax";
import { fmtUSD, fmtPct } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// Property tax island (keyword-gap pass 2026-12-06). Logic and sources: src/lib/property-tax.ts. No rates are stored.
interface Props { initialData?: Partial<PtInput>; heading?: string; subheading?: string }
const DEFAULTS: PtInput = { marketValue: 300000, assessmentRatioPct: 100, exemptions: 50000, rate: 1.1, unit: "percent", annualIncreasePct: 0 };
export default function PropertyTaxCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<PtInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computePropertyTax(v), [v]);
  const set = (p: Partial<PtInput>) => setV((s) => ({ ...s, ...p }));
  return (
    <div style={S.wrap}>
      {(heading || subheading) && (<div style={S.head}>{heading && <div style={S.heading}>{heading}</div>}{subheading && <div style={S.subheading}>{subheading}</div>}</div>)}
      <div style={S.grid}>
        <div style={S.inputs}>
          <Field label="Market value of the home"><MoneyInput value={v.marketValue} onChange={(x) => set({ marketValue: x })} /></Field>
          <div style={S.twoCol}>
            <Field label="Assessment ratio"><PctInput value={v.assessmentRatioPct} onChange={(x) => set({ assessmentRatioPct: Math.min(100, x) })} label="Assessment ratio" /></Field>
            <Field label="Exemptions (dollars)"><MoneyInput value={v.exemptions} onChange={(x) => set({ exemptions: x })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Tax rate"><NumInput value={v.rate} onChange={(x) => set({ rate: x })} /></Field>
            <Field label="Rate unit">
              <select style={S.input} value={v.unit} onChange={(e) => set({ unit: e.target.value as RateUnit })} aria-label="Rate unit">
                <option value="percent">Percent of value</option><option value="mills">Mills</option><option value="perThousand">Dollars per $1,000</option>
              </select>
            </Field>
          </div>
          <Field label="Expected yearly increase in your bill"><PctInput value={v.annualIncreasePct} onChange={(x) => set({ annualIncreasePct: Math.min(30, x) })} label="Yearly increase" /></Field>
          <p style={S.hint}>Every number here is a placeholder. Copy the assessment ratio, exemptions and rate from your tax bill or your county assessor. This site stores no rates.</p>
        </div>
        <div style={S.results} aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}><span style={S.bigLabel}>Check your entries</span><span style={S.bigSub}>Enter a market value above $0, a ratio from 1% to 100%, and a rate up to 10% or up to 100 mills.</span></div>
          ) : (
            <>
              <div style={S.bigStat}><span style={S.bigLabel}>Estimated annual property tax</span><span style={S.bigValue}>{fmtUSD(r.annualBill, { cents: true })}</span><span style={S.bigSub}>{fmtUSD(r.monthlyEscrow, { cents: true })} a month for escrow</span></div>
              <div style={S.statRow}><Stat label="Assessed value" value={fmtUSD(r.assessedValue)} /><Stat label="Taxable value" value={fmtUSD(r.taxableValue)} /></div>
              <div style={S.statRow}><Stat label="Rate as a percent" value={fmtPct(r.effectiveRatePct, 3)} /><Stat label="Bill as a share of market value" value={fmtPct(r.effectiveRateOnMarketPct, 2)} /></div>
              {v.annualIncreasePct !== 0 && (<div style={S.aprBox}><span style={S.aprLabel}>Five-year projection</span><span style={S.aprNote}>{r.projection.map((p) => `Year ${p.year}: ${fmtUSD(p.bill)}`).join(" · ")}</span></div>)}
              <div style={S.disclaimer}>Taxable value is market value x assessment ratio, less exemptions. Caps, credits, special districts and reassessment can change your bill, so your tax bill controls.</div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
