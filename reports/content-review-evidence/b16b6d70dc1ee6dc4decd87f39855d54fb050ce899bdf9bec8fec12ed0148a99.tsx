import { useMemo, useState } from "react";
import { computeLeaseVsBuy, type LeaseVsBuyInput } from "../lib/lease-vs-buy";
import { fmtUSD, fmtPct } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";
import CopyResultButton from "./CopyResultButton";

// Lease vs buy island (mindmap pass 2026-12-16). Enter the dealer's lease quote and a purchase loan; get the lease payment split
// (depreciation and rent charge), total lease cost, net cost of buying over the same hold and the break-even resale value.
// Engine: src/lib/lease-vs-buy.ts. The payment formula and the money factor x 2,400 APR equivalent are industry convention.

interface Props {
  initialData?: Partial<LeaseVsBuyInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: LeaseVsBuyInput = {
  price: 35000,
  capReduction: 3000,
  residualPct: 60,
  moneyFactor: 0.0025,
  leaseTermMonths: 36,
  leaseFees: 1000,
  leaseTaxPct: 0,
  down: 3000,
  loanAprPct: 6.5,
  loanTermMonths: 60,
  buyFees: 1000,
  buyTaxPct: 0,
  resalePct: 58,
  holdMonths: 36,
};

export default function LeaseVsBuyCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<LeaseVsBuyInput>({ ...DEFAULTS, ...initialData });
  const set = (patch: Partial<LeaseVsBuyInput>) => setV((s) => ({ ...s, ...patch }));
  const r = useMemo(() => computeLeaseVsBuy(v), [v]);
  const headline = !r.valid
    ? "Enter a price and terms"
    : r.cheaper === "tie"
      ? "Lease and buy cost about the same"
      : r.cheaper === "lease"
        ? `Leasing costs ${fmtUSD(Math.abs(r.buyMinusLease))} less`
        : `Buying costs ${fmtUSD(Math.abs(r.buyMinusLease))} less`;
  const summary = r.valid
    ? `Lease vs buy: lease total ${fmtUSD(r.leaseTotalCost)} over ${v.leaseTermMonths} months; buying nets ${fmtUSD(r.buyNetCost)} at a ${v.resalePct}% resale value over ${v.holdMonths} months. Buying wins above a resale value of about ${fmtPct(r.breakEvenResalePct, 1)} of price (${fmtUSD(r.breakEvenResaleDollars)}). Estimate only (themodernwallet.com).`
    : "";
  const maxBar = Math.max(r.leaseTotalCost, ...r.byResale.map((b) => b.buyNetCost), 1);

  return (
    <div style={S.wrap} data-tool="lease-vs-buy-calculator">
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs}>
          <div style={{ fontSize: "0.8rem", fontWeight: 700, color: "#2A6A58", textTransform: "uppercase", letterSpacing: "0.04em" }}>Lease quote</div>
          <div style={S.twoCol}>
            <Field label="Agreed vehicle price"><MoneyInput value={v.price} onChange={(x) => set({ price: x })} /></Field>
            <Field label="Cap cost reduction (down)"><MoneyInput value={v.capReduction} onChange={(x) => set({ capReduction: x })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Residual value (% of price)"><PctInput value={v.residualPct} onChange={(x) => set({ residualPct: x })} label="Residual value percent" /></Field>
            <Field label="Money factor"><NumInput value={v.moneyFactor} onChange={(x) => set({ moneyFactor: x })} /></Field>
          </div>
          <p style={S.hint}>A money factor of {v.moneyFactor} is about a {fmtPct(v.moneyFactor * 2400, 2)} APR (money factor times 2,400, an industry convention).</p>
          <div style={S.twoCol}>
            <Field label="Lease term (months)"><NumInput value={v.leaseTermMonths} onChange={(x) => set({ leaseTermMonths: x })} /></Field>
            <Field label="Lease fees"><MoneyInput value={v.leaseFees} onChange={(x) => set({ leaseFees: x })} /></Field>
          </div>
          <Field label="Sales tax on lease payments (%)"><PctInput value={v.leaseTaxPct} onChange={(x) => set({ leaseTaxPct: x })} label="Sales tax on lease payments" /></Field>
          <div style={{ fontSize: "0.8rem", fontWeight: 700, color: "#2A6A58", textTransform: "uppercase", letterSpacing: "0.04em", marginTop: 4 }}>Buying instead</div>
          <div style={S.twoCol}>
            <Field label="Down payment"><MoneyInput value={v.down} onChange={(x) => set({ down: x })} /></Field>
            <Field label="Loan APR"><PctInput value={v.loanAprPct} onChange={(x) => set({ loanAprPct: x })} label="Loan APR" /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Loan term (months)"><NumInput value={v.loanTermMonths} onChange={(x) => set({ loanTermMonths: x })} /></Field>
            <Field label="Buying fees"><MoneyInput value={v.buyFees} onChange={(x) => set({ buyFees: x })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Sales tax on the purchase (%)"><PctInput value={v.buyTaxPct} onChange={(x) => set({ buyTaxPct: x })} label="Sales tax on the purchase" /></Field>
            <Field label="Months you keep the car"><NumInput value={v.holdMonths} onChange={(x) => set({ holdMonths: x })} /></Field>
          </div>
          <Field label="Value when you sell (% of price)"><PctInput value={v.resalePct} onChange={(x) => set({ resalePct: x })} label="Resale value percent" /></Field>
          <p style={S.hint}>The resale value is your own assumption. Check recent sale prices for the same model and mileage. Sales tax is zero in the worked example so the figures match the table below.</p>
        </div>

        <div style={S.results} aria-live="polite">
          {!r.valid ? (
            <p style={S.hint}>Enter a vehicle price, a lease term and a loan term to compare the two paths.</p>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Over {v.holdMonths} months</span>
                <span style={{ ...S.bigValue, fontSize: "1.5rem" }}>{headline}</span>
                <span style={S.bigSub}>Lease total {fmtUSD(r.leaseTotalCost)} against a net {fmtUSD(r.buyNetCost)} for buying at a {fmtPct(v.resalePct, 0)} resale value.</span>
              </div>
              <div style={S.statRow}>
                <Stat label="Lease payment" value={`${fmtUSD(r.leasePayment, { cents: true })} a month`} />
                <Stat label="Loan payment" value={`${fmtUSD(r.loanPayment, { cents: true })} a month`} />
              </div>
              <div style={S.statRow}>
                <Stat label="Lease depreciation part" value={fmtUSD(r.depreciationPart, { cents: true })} />
                <Stat label="Lease rent charge" value={fmtUSD(r.rentCharge, { cents: true })} />
              </div>
              <div style={{ ...S.aprBox, ...(r.cheaper === "buy" ? S.aprOk : S.aprWarn) }}>
                <span style={S.aprLabel}>Break-even resale value</span>
                <span style={S.aprValue}>{fmtPct(r.breakEvenResalePct, 1)} of price ({fmtUSD(r.breakEvenResaleDollars)})</span>
                <span style={S.aprNote}>Buying costs less when the car sells for more than this after {v.holdMonths} months. Loan balance then: {fmtUSD(r.loanBalanceAtHold)}.</span>
              </div>
              <div role="img" aria-label="Net cost of buying at different resale values compared with the lease total" style={{ display: "flex", flexDirection: "column", gap: 4 }}>
                <div style={{ fontSize: "0.75rem", color: "#666" }}>Net cost of buying at each resale value, against the lease total.</div>
                <Bar label="Lease" value={r.leaseTotalCost} max={maxBar} color="#C77A00" />
                {r.byResale.map((b) => (
                  <Bar key={b.resalePct} label={`Buy, ${b.resalePct}%`} value={b.buyNetCost} max={maxBar} color={b.buyNetCost <= r.leaseTotalCost ? "#0E7C66" : "#9DB8B0"} />
                ))}
              </div>
              {r.warnings.map((w) => <p key={w} style={{ ...S.hint, color: "#8a5a00" }}>{w}</p>)}
              <CopyResultButton text={summary} />
            </>
          )}
          <div style={S.disclaimer}>
            Estimate only. It leaves out mileage and wear charges, disposition fees, insurance differences, early termination and the interest you could earn on the cash you put down on either side. Lease terms such as adjusted capitalized cost, residual value and rent charge are defined for disclosure in <a href="https://www.ecfr.gov/current/title-12/section-1013.4" target="_blank" rel="noopener noreferrer">Regulation M, 12 CFR 1013.4</a>. Read the full lease disclosure before you sign.
          </div>
        </div>
      </div>
    </div>
  );
}

function Bar({ label, value, max, color }: { label: string; value: number; max: number; color: string }) {
  return (
    <div style={{ display: "grid", gridTemplateColumns: "76px 1fr 72px", alignItems: "center", gap: 6, fontSize: "0.72rem", fontVariantNumeric: "tabular-nums" }}>
      <span>{label}</span>
      <div style={{ height: 10, background: "#EEF4F1", borderRadius: 5 }}>
        <div style={{ width: `${Math.max(2, Math.min(100, (Math.max(0, value) / max) * 100))}%`, height: "100%", background: color, borderRadius: 5 }} />
      </div>
      <span style={{ textAlign: "right" }}>{fmtUSD(value)}</span>
    </div>
  );
}
