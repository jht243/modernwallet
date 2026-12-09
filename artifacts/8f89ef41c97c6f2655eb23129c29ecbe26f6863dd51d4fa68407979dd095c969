import { useMemo, useState } from "react";
import { computeHsa, hsaLimit, HSA_DEFAULTS, type HsaCoverage, type HsaInput } from "../lib/hsa";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// HSA calculator island (autocomplete pass 2026-12-09). 2026 limits, sources and the saving formula live in src/lib/hsa.ts.

interface Props { initialData?: Partial<HsaInput>; heading?: string; subheading?: string }

const selectStyle = { width: "100%", padding: "10px 12px", fontSize: 16, borderRadius: 8, border: "1px solid #cbd5d1" } as const;
const BRACKETS = [10, 12, 22, 24, 32, 35, 37];
const barTrack = { background: "#E8F0ED", borderRadius: 6, height: 14, overflow: "hidden" } as const;
const reduce = typeof window !== "undefined" && window.matchMedia?.("(prefers-reduced-motion: reduce)").matches;

export default function HsaCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<HsaInput>({ ...HSA_DEFAULTS, ...initialData });
  const r = useMemo(() => computeHsa(v), [v]);
  const set = (p: Partial<HsaInput>) => setV((s) => ({ ...s, ...p }));
  const limit = hsaLimit(v.coverage, v.age55);
  const bars = r ? [
    { label: "HSA balance, invested", value: r.balanceInvest, color: "#0E7C66" },
    { label: "Taxable account after tax, same net cost", value: r.taxableAfterTax, color: "#7A8F89" },
    { label: "Half spent on bills, half invested", value: r.balanceMix, color: "#4FA894" },
  ] : [];
  const max = Math.max(1, ...bars.map((b) => b.value));
  return (
    <div style={S.wrap} data-tool="hsa-calculator">
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs} className="mw-pin">
          <Field label="HDHP coverage type">
            <select value={v.coverage} onChange={(e) => set({ coverage: e.target.value as HsaCoverage })} style={selectStyle}>
              <option value="self">Self-only</option>
              <option value="family">Family</option>
            </select>
          </Field>
          <Field label="Age 55 or older at year end (adds $1,000)">
            <select value={v.age55 ? "yes" : "no"} onChange={(e) => set({ age55: e.target.value === "yes" })} style={selectStyle}>
              <option value="no">No</option>
              <option value="yes">Yes</option>
            </select>
          </Field>
          <Field label={`Your yearly contribution (2026 limit ${fmtUSD(limit)})`}><MoneyInput value={v.contribution} onChange={(x) => set({ contribution: x })} /></Field>
          <Field label="Federal marginal bracket">
            <select value={v.fedBracketPct} onChange={(e) => set({ fedBracketPct: Number(e.target.value) })} style={selectStyle}>
              {BRACKETS.map((b) => <option key={b} value={b}>{b}%</option>)}
            </select>
          </Field>
          <Field label="State income tax rate (enter 0 if your state does not follow federal HSA rules)"><PctInput value={v.stateRatePct} onChange={(x) => set({ stateRatePct: x })} /></Field>
          <Field label="How the money goes in">
            <select value={v.payroll ? "payroll" : "direct"} onChange={(e) => set({ payroll: e.target.value === "payroll" })} style={selectStyle}>
              <option value="payroll">Payroll deduction through my employer's cafeteria plan (saves 7.65% FICA)</option>
              <option value="direct">I deposit it myself and deduct it on my return (no FICA saving)</option>
            </select>
          </Field>
          <Field label="Expected yearly return"><PctInput value={v.returnPct} onChange={(x) => set({ returnPct: x })} /></Field>
          <Field label="Years of contributions"><NumInput value={v.years} onChange={(x) => set({ years: x })} /></Field>
        </div>
        <div style={S.results} aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}><span style={S.bigLabel}>Enter a contribution above $0</span></div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>First-year tax saving</span>
                <span style={S.bigValue} data-testid="hsa-saving">{fmtUSD(r.yearSaving)}</span>
                <span style={S.bigSub}>{(r.savingRate * 100).toFixed(1)}% of a {fmtUSD(r.contribution)} contribution</span>
              </div>
              {r.overLimit && <div style={S.disclaimer}>Your entry is above the {fmtUSD(r.limit)} limit, so the calculator uses {fmtUSD(r.limit)}.</div>}
              <div style={S.statRow}>
                <Stat label="Federal saving" value={fmtUSD(r.federalSaving)} />
                <Stat label="FICA saving" value={fmtUSD(r.ficaSaving)} />
                <Stat label="State saving" value={fmtUSD(r.stateSaving)} />
              </div>
              <div style={S.statRow}>
                <Stat label={`HSA balance after ${Math.max(0, Math.round(v.years))} years`} value={fmtUSD(r.balanceInvest)} />
                <Stat label="Total tax saved over the period" value={fmtUSD(r.totalSaving)} />
              </div>
              <div role="img" aria-label={`Balance comparison: HSA ${fmtUSD(r.balanceInvest)}, taxable account ${fmtUSD(r.taxableAfterTax)}, half spent ${fmtUSD(r.balanceMix)}`}>
                {bars.map((b) => (
                  <div key={b.label} style={{ marginTop: 8 }}>
                    <div style={{ fontSize: 13, display: "flex", justifyContent: "space-between", gap: 8 }}><span>{b.label}</span><strong>{fmtUSD(b.value)}</strong></div>
                    <div style={barTrack}><div style={{ width: `${(b.value / max) * 100}%`, height: "100%", background: b.color, transition: reduce ? "none" : "width 0.4s ease" }} /></div>
                  </div>
                ))}
              </div>
              <div style={S.disclaimer}>
                Estimate only. Uses 2026 limits from <a href="https://www.irs.gov/publications/p969" target="_blank" rel="noopener noreferrer">IRS Publication 969</a>. The FICA saving applies only to payroll deductions and the Social Security part stops above $184,500 of wages. Some states, including California, do not follow federal HSA tax treatment. The taxable comparison assumes the same net cost, the same return and a 15% tax on gains at the end. Not tax or medical advice.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
