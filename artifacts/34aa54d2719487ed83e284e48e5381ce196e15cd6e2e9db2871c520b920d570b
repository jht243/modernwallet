import { useMemo, useState } from "react";
import { compareTerms, TERMS, type TermInput } from "../lib/term-compare";
import { fmtUSD, fmtPct } from "../lib/format";
import { Field, MoneyInput, PctInput, S } from "./calc-ui";

// Mortgage term comparison island (keyword-gap pass 2026-12-06). Logic and sources: src/lib/term-compare.ts. The rate is illustrative; edit it.
interface Props { initialData?: Partial<TermInput>; heading?: string; subheading?: string; mortgageMode?: boolean }
const DEFAULTS: TermInput = { amount: 400000, ratePct: 6.5, baseTerm: 30 };
const T: Record<string, React.CSSProperties> = {
  wrap: { overflow: "auto", border: "1px solid #E0EBE7", borderRadius: 8, background: "#fff" },
  table: { width: "100%", borderCollapse: "collapse", fontSize: "0.85rem", fontVariantNumeric: "tabular-nums" },
  th: { background: "#F4FAF8", textAlign: "left", padding: "6px 8px", fontWeight: 600, color: "#2A6A58", borderBottom: "1px solid #D8EEE6" },
  td: { padding: "6px 8px", borderBottom: "1px solid #F0F4F2" },
  base: { background: "#EAF7F1", fontWeight: 700 },
};
export default function TermCompareCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<TermInput>({ ...DEFAULTS, ...initialData });
  const rows = useMemo(() => compareTerms(v), [v]);
  const set = (p: Partial<TermInput>) => setV((s) => ({ ...s, ...p }));
  return (
    <div style={S.wrap}>
      {(heading || subheading) && (<div style={S.head}>{heading && <div style={S.heading}>{heading}</div>}{subheading && <div style={S.subheading}>{subheading}</div>}</div>)}
      <div style={S.grid}>
        <div style={S.inputs}>
          <Field label="Loan amount"><MoneyInput value={v.amount} onChange={(x) => set({ amount: x })} /></Field>
          <Field label="Interest rate (illustrative, edit it)"><PctInput value={v.ratePct} onChange={(x) => set({ ratePct: Math.min(30, x) })} label="Interest rate" /></Field>
          <Field label="Compare against this term">
            <select style={S.input} value={v.baseTerm} onChange={(e) => set({ baseTerm: Number(e.target.value) })} aria-label="Base term">
              {TERMS.map((t) => <option key={t} value={t}>{t} years</option>)}
            </select>
          </Field>
          <p style={S.hint}>The 6.5% rate is a placeholder. Real rates differ by term, so enter the rate quoted for each term if you have it by changing the amount and rate and reading one row at a time.</p>
        </div>
        <div style={S.results} aria-live="polite">
          {rows == null ? (
            <div style={S.bigStat}><span style={S.bigLabel}>Check your entries</span><span style={S.bigSub}>Enter a loan amount above $0 and a rate from 0% to 30%.</span></div>
          ) : (
            <>
              <div style={T.wrap} tabIndex={0} aria-label="Term comparison">
                <table style={T.table}>
                  <caption style={{ position: "absolute", left: -9999 }}>Payment and total interest by loan term</caption>
                  <thead><tr><th style={T.th} scope="col">Term</th><th style={T.th} scope="col">Payment</th><th style={T.th} scope="col">Total interest</th><th style={T.th} scope="col">Payment vs {v.baseTerm} yr</th><th style={T.th} scope="col">Interest vs {v.baseTerm} yr</th></tr></thead>
                  <tbody>
                    {rows.map((r) => (
                      <tr key={r.years} style={r.years === v.baseTerm ? T.base : undefined}>
                        <td style={T.td}>{r.years} years{r.exceedsQmTerm ? " *" : ""}</td><td style={T.td}>{fmtUSD(r.payment, { cents: true })}</td><td style={T.td}>{fmtUSD(r.totalInterest)}</td>
                        <td style={T.td}>{r.years === v.baseTerm ? "base" : fmtPct(r.paymentVsBasePct, 1)}</td><td style={T.td}>{r.years === v.baseTerm ? "base" : fmtPct(r.interestVsBasePct, 1)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <div style={S.disclaimer}>* A term over 30 years cannot be a qualified mortgage under 12 CFR 1026.43(e)(2)(ii), so availability and pricing depend on the lender. Principal and interest only, using the same rate for every term.</div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
