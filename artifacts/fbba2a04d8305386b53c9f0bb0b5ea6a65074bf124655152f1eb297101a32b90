import { useMemo, useState } from "react";
import { compareOffers, type OfferInput } from "../lib/mortgage-offers";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, S } from "./calc-ui";

// Mortgage offer comparison island (keyword-gap pass 2026-12-06). Logic and sources: src/lib/mortgage-offers.ts.
interface Props { initialData?: { offers?: OfferInput[]; horizonYears?: number }; heading?: string; subheading?: string }
const DEFAULT_OFFERS: OfferInput[] = [
  { label: "Offer A", amount: 300000, ratePct: 6.5, termYears: 30, pointsPct: 0, otherFees: 3000, lenderCredit: 0 },
  { label: "Offer B", amount: 300000, ratePct: 6, termYears: 30, pointsPct: 1, otherFees: 3000, lenderCredit: 0 },
  { label: "Offer C", amount: 300000, ratePct: 6.75, termYears: 30, pointsPct: 0, otherFees: 3000, lenderCredit: 2000 },
];
const T: Record<string, React.CSSProperties> = {
  wrap: { overflow: "auto", border: "1px solid #E0EBE7", borderRadius: 8, background: "#fff" },
  table: { width: "100%", borderCollapse: "collapse", fontSize: "0.85rem", fontVariantNumeric: "tabular-nums" },
  th: { background: "#F4FAF8", textAlign: "left", padding: "6px 8px", fontWeight: 600, color: "#2A6A58", borderBottom: "1px solid #D8EEE6" },
  td: { padding: "6px 8px", borderBottom: "1px solid #F0F4F2" },
  best: { background: "#EAF7F1", fontWeight: 700 },
};
export default function MortgageOffersCalculator({ initialData, heading, subheading }: Props) {
  const [offers, setOffers] = useState<OfferInput[]>(initialData?.offers ?? DEFAULT_OFFERS);
  const [horizon, setHorizon] = useState<number>(initialData?.horizonYears ?? 5);
  const [count, setCount] = useState<number>(3);
  const res = useMemo(() => compareOffers(offers.slice(0, count), horizon), [offers, horizon, count]);
  const upd = (i: number, p: Partial<OfferInput>) => setOffers((o) => o.map((x, k) => (k === i ? { ...x, ...p } : x)));
  return (
    <div style={S.wrap}>
      {(heading || subheading) && (<div style={S.head}>{heading && <div style={S.heading}>{heading}</div>}{subheading && <div style={S.subheading}>{subheading}</div>}</div>)}
      <div style={S.twoCol}>
        <Field label="Years you expect to keep the loan"><NumInput value={horizon} onChange={(x) => setHorizon(Math.min(50, x))} /></Field>
        <Field label="Number of offers">
          <select style={S.input} value={count} onChange={(e) => setCount(Number(e.target.value))} aria-label="Number of offers"><option value={2}>2</option><option value={3}>3</option></select>
        </Field>
      </div>
      <div style={{ ...S.grid, marginTop: 14 }}>
        {offers.slice(0, count).map((o, i) => (
          <div key={i} style={S.inputs}>
            <div style={S.label}>{o.label}</div>
            <Field label="Loan amount"><MoneyInput value={o.amount} onChange={(x) => upd(i, { amount: x })} /></Field>
            <div style={S.twoCol}>
              <Field label="Rate"><PctInput value={o.ratePct} onChange={(x) => upd(i, { ratePct: x })} label={`${o.label} rate`} /></Field>
              <Field label="Term (years)"><NumInput value={o.termYears} onChange={(x) => upd(i, { termYears: Math.round(x) })} /></Field>
            </div>
            <div style={S.twoCol}>
              <Field label="Points"><PctInput value={o.pointsPct} onChange={(x) => upd(i, { pointsPct: x })} label={`${o.label} points`} /></Field>
              <Field label="Other upfront fees"><MoneyInput value={o.otherFees} onChange={(x) => upd(i, { otherFees: x })} /></Field>
            </div>
            <Field label="Lender credit"><MoneyInput value={o.lenderCredit} onChange={(x) => upd(i, { lenderCredit: x })} /></Field>
          </div>
        ))}
      </div>
      <p style={S.hint}>Copy each rate, point and fee from the Loan Estimate. The figures above are placeholders, not offers. One point is 1% of the loan amount.</p>
      <div style={{ ...S.results, marginTop: 10 }} aria-live="polite">
        {res == null ? (
          <div style={S.bigStat}><span style={S.bigLabel}>Check your entries</span><span style={S.bigSub}>Each offer needs a loan amount, a rate up to 30%, a whole-year term up to 50, and points up to 10%.</span></div>
        ) : (
          <>
            <div style={S.bigStat}>
              <span style={S.bigLabel}>Lowest cost over {horizon} {horizon === 1 ? "year" : "years"}</span>
              <span style={S.bigValue}>{res.offers[res.bestIndex].label}</span>
              <span style={S.bigSub}>{fmtUSD(res.offers[res.bestIndex].costAtHorizon, { cents: true })} in upfront cost plus interest paid</span>
            </div>
            <div style={T.wrap} tabIndex={0} aria-label="Offer comparison">
              <table style={T.table}>
                <caption style={{ position: "absolute", left: -9999 }}>Mortgage offers compared at your holding period</caption>
                <thead><tr><th style={T.th} scope="col">Offer</th><th style={T.th} scope="col">Monthly payment</th><th style={T.th} scope="col">Upfront cost</th><th style={T.th} scope="col">Interest paid</th><th style={T.th} scope="col">Total cost</th></tr></thead>
                <tbody>
                  {res.offers.map((r, i) => (
                    <tr key={i} style={i === res.bestIndex ? T.best : undefined}>
                      <td style={T.td}>{r.label}</td><td style={T.td}>{fmtUSD(r.payment, { cents: true })}</td><td style={T.td}>{fmtUSD(r.upfront, { cents: true })}</td><td style={T.td}>{fmtUSD(r.interestPaid)}</td><td style={T.td}>{fmtUSD(r.costAtHorizon)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <ul style={{ margin: "8px 0 0", paddingLeft: 18, fontSize: "0.85rem" }}>
              {res.breakEven.map((b, k) => (
                <li key={k}>{res.offers[b.a].label} vs {res.offers[b.b].label}: {b.month == null ? "no break-even." : b.month === 0 ? "no extra upfront cost to recover." : `break-even at month ${b.month}.`} {b.note}</li>
              ))}
            </ul>
            <div style={S.disclaimer}>Total cost is upfront cost plus interest paid during the months you keep the loan. Principal you repay is equity, not cost. Taxes, insurance and mortgage insurance are not included. Your Loan Estimate and lender decide the real figures.</div>
          </>
        )}
      </div>
    </div>
  );
}
