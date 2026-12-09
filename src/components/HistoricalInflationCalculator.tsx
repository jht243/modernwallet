import { useMemo, useState } from "react";
import { computeHistorical, clampYear, HISTORICAL_DEFAULTS, type HistoricalInput } from "../lib/historical-inflation";
import { CPI_BY_YEAR, CPI_FIRST_YEAR, CPI_LAST_YEAR } from "../lib/cpi-history";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, Stat, S } from "./calc-ui";

// Historical inflation island (autocomplete pass 2026-12-09). Annual-average CPI-U 1913 to 2025; data notes in src/lib/cpi-history.ts.

interface Props { initialData?: Partial<HistoricalInput>; heading?: string; subheading?: string }
const reduce = typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;
const YEARS = Array.from({ length: CPI_LAST_YEAR - CPI_FIRST_YEAR + 1 }, (_, k) => CPI_FIRST_YEAR + k);
const selectStyle = { width: "100%", padding: "10px 12px", fontSize: 16, borderRadius: 8, border: "1px solid #cbd5d1" } as const;

export default function HistoricalInflationCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<HistoricalInput>({ ...HISTORICAL_DEFAULTS, ...initialData });
  const r = useMemo(() => computeHistorical(v), [v]);
  const set = (p: Partial<HistoricalInput>) => setV((s) => ({ ...s, ...p }));
  const s = clampYear(v.startYear), e = clampYear(v.endYear);
  const lo = Math.min(s, e), hi = Math.max(s, e);
  const spark = useMemo(() => {
    const pts = YEARS.map((y, i) => `${(i / (YEARS.length - 1)) * 300},${58 - (CPI_BY_YEAR[y] / CPI_BY_YEAR[CPI_LAST_YEAR]) * 54}`);
    return pts.join(" ");
  }, []);
  const x = (y: number) => ((y - CPI_FIRST_YEAR) / (CPI_LAST_YEAR - CPI_FIRST_YEAR)) * 300;
  return (
    <div style={S.wrap} data-tool="historical-inflation-calculator">
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs} className="mw-pin">
          <Field label="Amount in start-year dollars"><MoneyInput value={v.amount} onChange={(x2) => set({ amount: x2 })} /></Field>
          <Field label="Start year">
            <select value={s} onChange={(ev) => set({ startYear: Number(ev.target.value) })} style={selectStyle}>{YEARS.map((y) => <option key={y} value={y}>{y}</option>)}</select>
          </Field>
          <Field label="End year">
            <select value={e} onChange={(ev) => set({ endYear: Number(ev.target.value) })} style={selectStyle}>{YEARS.map((y) => <option key={y} value={y}>{y}</option>)}</select>
          </Field>
          <Field label="Optional: your salary in the start year"><MoneyInput value={v.salaryThen} onChange={(x2) => set({ salaryThen: x2 })} /></Field>
          <Field label="Optional: your salary in the end year"><MoneyInput value={v.salaryNow} onChange={(x2) => set({ salaryNow: x2 })} /></Field>
        </div>
        <div style={S.results} aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}><span style={S.bigLabel}>Enter an amount above $0</span></div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>{fmtUSD(v.amount, { cents: true })} in {s} buys what this costs in {e}</span>
                <span style={S.bigValue} data-testid="hist-equivalent">{fmtUSD(r.equivalent, { cents: true })}</span>
                <span style={S.bigSub}>CPI-U {r.startCpi} in {s} and {r.endCpi} in {e}</span>
              </div>
              <div style={S.statRow}>
                <Stat label="Cumulative change" value={`${r.cumulativePct.toFixed(1)}%`} />
                <Stat label="Average per year" value={r.annualizedPct == null ? "n/a" : `${r.annualizedPct.toFixed(2)}%`} />
              </div>
              {r.salaryNeeded != null && (
                <div style={S.statRow}>
                  <Stat label={`${fmtUSD(v.salaryThen)} in ${s} needs this in ${e}`} value={fmtUSD(r.salaryNeeded)} />
                  <Stat label="Real change in your pay" value={r.salaryRealPct == null ? "Enter end-year pay" : `${r.salaryRealPct.toFixed(1)}%`} />
                </div>
              )}
              <svg viewBox="0 0 300 62" width="100%" role="img" aria-label={`CPI-U index from ${CPI_FIRST_YEAR} to ${CPI_LAST_YEAR} with ${lo} to ${hi} highlighted`} style={{ maxWidth: "100%" }}>
                <polyline points={spark} fill="none" stroke="#9FB5AE" strokeWidth="1.5" />
                <rect x={x(lo)} y="0" width={Math.max(2, x(hi) - x(lo))} height="60" fill="#0E7C66" opacity="0.18" style={{ transition: reduce ? "none" : "all 0.4s ease" }} />
              </svg>
              <div style={S.disclaimer}>
                Annual-average CPI-U, 1913 to {CPI_LAST_YEAR}, from the <a href="https://www.minneapolisfed.org/about-us/monetary-policy/inflation-calculator/consumer-price-index-1913-" target="_blank" rel="noopener noreferrer">Minneapolis Fed</a>, which reproduces <a href="https://www.bls.gov/cpi/" target="_blank" rel="noopener noreferrer">Bureau of Labor Statistics</a> data. {CPI_LAST_YEAR} averages 11 months because October {CPI_LAST_YEAR} was not published. All-items basket for urban consumers, not your own spending. Do not use for contract escalators or taxes. Not advice.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
