import { useMemo, useState } from "react";
import { computeInvestment } from "../lib/investment";
import { fmtUSD, fmtPct } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, S } from "./calc-ui";

// Return-scenario island (keyword-gap pass 2026-12-06): one monthly saving plan run at 12%, 10%, 7% and a custom return, nominal and in
// today's dollars. Uses the site's compound engine (src/lib/investment.ts, monthly compounding). Returns are hypothetical, not forecasts.
interface P { monthly: number; years: number; startBalance: number; customPct: number; inflationPct: number }
interface Props { initialData?: Partial<P>; heading?: string; subheading?: string }
const DEFAULTS: P = { monthly: 500, years: 30, startBalance: 0, customPct: 5, inflationPct: 3 };
const T: Record<string, React.CSSProperties> = {
  wrap: { overflow: "auto", border: "1px solid #E0EBE7", borderRadius: 8, background: "#fff" },
  table: { width: "100%", borderCollapse: "collapse", fontSize: "0.85rem", fontVariantNumeric: "tabular-nums" },
  th: { background: "#F4FAF8", textAlign: "left", padding: "6px 8px", fontWeight: 600, color: "#2A6A58", borderBottom: "1px solid #D8EEE6" },
  td: { padding: "6px 8px", borderBottom: "1px solid #F0F4F2" },
};
export default function ReturnScenarioCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<P>({ ...DEFAULTS, ...initialData });
  const set = (p: Partial<P>) => setV((s) => ({ ...s, ...p }));
  const rows = useMemo(() => {
    if (!(v.years >= 1 && v.years <= 60) || v.monthly < 0 || v.startBalance < 0 || v.inflationPct < 0 || v.inflationPct > 20) return null;
    const rates = [12, 10, 7, v.customPct];
    const deflator = Math.pow(1 + v.inflationPct / 100, v.years);
    return rates.map((rate, i) => {
      const r = computeInvestment({ currentBalance: v.startBalance, monthlyContribution: v.monthly, annualReturnPct: rate, years: v.years });
      const fv = r.futureValue ?? 0;
      return { label: i === 3 ? `Custom ${rate}%` : `${rate}%`, rate, fv, real: fv / deflator, contributions: r.totalContributions ?? 0 };
    });
  }, [v]);
  const base = rows ? rows[2].fv : 0;
  return (
    <div style={S.wrap}>
      {(heading || subheading) && (<div style={S.head}>{heading && <div style={S.heading}>{heading}</div>}{subheading && <div style={S.subheading}>{subheading}</div>}</div>)}
      <div style={S.grid}>
        <div style={S.inputs}>
          <div style={S.twoCol}>
            <Field label="Monthly amount"><MoneyInput value={v.monthly} onChange={(x) => set({ monthly: x })} /></Field>
            <Field label="Years"><NumInput value={v.years} onChange={(x) => set({ years: Math.min(60, Math.round(x)) })} /></Field>
          </div>
          <Field label="Starting balance"><MoneyInput value={v.startBalance} onChange={(x) => set({ startBalance: x })} /></Field>
          <div style={S.twoCol}>
            <Field label="Your own return"><PctInput value={v.customPct} onChange={(x) => set({ customPct: Math.min(30, x) })} label="Custom return" /></Field>
            <Field label="Inflation for today's dollars"><PctInput value={v.inflationPct} onChange={(x) => set({ inflationPct: Math.min(20, x) })} label="Inflation" /></Field>
          </div>
          <p style={S.hint}>The 12%, 10% and 7% rows are hypothetical scenarios, not forecasts or advice. The 3% inflation figure is a placeholder you can change.</p>
        </div>
        <div style={S.results} aria-live="polite">
          {rows == null ? (
            <div style={S.bigStat}><span style={S.bigLabel}>Check your entries</span><span style={S.bigSub}>Enter years from 1 to 60 and inflation up to 20%.</span></div>
          ) : (
            <>
              <div style={S.bigStat}><span style={S.bigLabel}>At 12% versus 7%</span><span style={S.bigValue}>{base > 0 ? `${(rows[0].fv / base).toFixed(2)}x` : "n/a"}</span><span style={S.bigSub}>{fmtUSD(rows[0].fv)} versus {fmtUSD(rows[2].fv)} after {v.years} years, before inflation</span></div>
              <div style={T.wrap} tabIndex={0} aria-label="Return scenarios">
                <table style={T.table}>
                  <caption style={{ position: "absolute", left: -9999 }}>Balance after {v.years} years by assumed return</caption>
                  <thead><tr><th style={T.th} scope="col">Return</th><th style={T.th} scope="col">Balance</th><th style={T.th} scope="col">In today's dollars</th><th style={T.th} scope="col">You contribute</th></tr></thead>
                  <tbody>{rows.map((r) => (<tr key={r.label}><td style={T.td}>{r.label}</td><td style={T.td}>{fmtUSD(r.fv)}</td><td style={T.td}>{fmtUSD(r.real)}</td><td style={T.td}>{fmtUSD(r.contributions)}</td></tr>))}</tbody>
                </table>
              </div>
              <div style={S.disclaimer}>Monthly compounding, steady contributions, no taxes or fees. Today's dollars divide the balance by (1 + inflation) for each year. Investments can lose value and no return is guaranteed.</div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
