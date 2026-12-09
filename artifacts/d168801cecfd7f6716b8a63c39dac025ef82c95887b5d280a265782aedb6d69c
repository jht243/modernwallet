import { useMemo, useState } from "react";
import { computeBonus, BONUS_DEFAULTS, type BonusInput, type BonusMethod } from "../lib/bonus-paycheck";
import { PAY_FREQUENCY_LABEL, PAYCHECK_STATUS_LABEL, type PayFrequency, type PaycheckStatus } from "../lib/paycheck";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, Stat, S } from "./calc-ui";

// Bonus paycheck island (autocomplete pass 2026-12-09). Withholding rules and sources live in src/lib/bonus-paycheck.ts.

interface Props { initialData?: Partial<BonusInput>; heading?: string; subheading?: string }
const selectStyle = { width: "100%", padding: "10px 12px", fontSize: 16, borderRadius: 8, border: "1px solid #cbd5d1" } as const;
const pct = (x: number) => `${(x * 100).toFixed(1)}%`;

export default function BonusPaycheckCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<BonusInput>({ ...BONUS_DEFAULTS, ...initialData });
  const r = useMemo(() => computeBonus(v), [v]);
  const set = (p: Partial<BonusInput>) => setV((s) => ({ ...s, ...p }));
  const c = { cents: true };
  return (
    <div style={S.wrap} data-tool="bonus-paycheck-calculator">
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs} className="mw-pin">
          <Field label="Gross bonus"><MoneyInput value={v.bonus} onChange={(x) => set({ bonus: x })} /></Field>
          <Field label="Regular pay per year (before the bonus)"><MoneyInput value={v.regularAnnual} onChange={(x) => set({ regularAnnual: x })} /></Field>
          <Field label="How often you are paid">
            <select value={v.frequency} onChange={(e) => set({ frequency: e.target.value as PayFrequency })} style={selectStyle}>
              {(Object.keys(PAY_FREQUENCY_LABEL) as PayFrequency[]).map((k) => <option key={k} value={k}>{PAY_FREQUENCY_LABEL[k]}</option>)}
            </select>
          </Field>
          <Field label="Filing status">
            <select value={v.status} onChange={(e) => set({ status: e.target.value as PaycheckStatus })} style={selectStyle}>
              {(Object.keys(PAYCHECK_STATUS_LABEL) as PaycheckStatus[]).map((k) => <option key={k} value={k}>{PAYCHECK_STATUS_LABEL[k]}</option>)}
            </select>
          </Field>
          <Field label="Withholding method your employer uses">
            <select value={v.method} onChange={(e) => set({ method: e.target.value as BonusMethod })} style={selectStyle}>
              <option value="flat">Flat 22% on a separate bonus (37% over $1 million)</option>
              <option value="aggregate">Aggregate: added to regular pay (estimate)</option>
            </select>
          </Field>
        </div>
        <div style={S.results} aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}><span style={S.bigLabel}>Enter a bonus above $0</span></div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Bonus you keep before state tax</span>
                <span style={S.bigValue} data-testid="bonus-net">{fmtUSD(r.net, c)}</span>
                <span style={S.bigSub}>{pct(r.netShare)} of {fmtUSD(v.bonus, c)}</span>
              </div>
              <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 14 }}>
                <caption style={{ textAlign: "left", fontWeight: 600, paddingBottom: 6 }}>Withheld from the bonus</caption>
                <tbody>
                  <tr><td>Federal income tax withholding</td><td style={{ textAlign: "right" }}>{fmtUSD(r.federalWithheld, c)}</td></tr>
                  <tr><td>Social Security (6.2%)</td><td style={{ textAlign: "right" }}>{fmtUSD(r.socialSecurity, c)}</td></tr>
                  <tr><td>Medicare (1.45%, plus 0.9% above $200,000)</td><td style={{ textAlign: "right" }}>{fmtUSD(r.medicare, c)}</td></tr>
                  <tr style={{ fontWeight: 700 }}><td>Total withheld</td><td style={{ textAlign: "right" }}>{fmtUSD(r.withheldTotal, c)}</td></tr>
                </tbody>
              </table>
              <div style={S.statRow}>
                <Stat label="Flat 22% method" value={fmtUSD(r.flatWithheld, c)} />
                <Stat label="Aggregate method (estimate)" value={fmtUSD(r.aggregateWithheld, c)} />
              </div>
              <div style={S.statRow}>
                <Stat label="Extra income tax the bonus really adds" value={fmtUSD(r.liabilityOnBonus, c)} />
                <Stat label={r.overWithheld >= 0 ? "Likely refund from the bonus" : "Likely extra tax owed"} value={fmtUSD(Math.abs(r.overWithheld), c)} />
              </div>
              <div style={S.disclaimer}>
                Uses <a href="https://www.irs.gov/publications/p15" target="_blank" rel="noopener noreferrer">IRS Publication 15 (2026)</a> supplemental wage rules and <a href="https://www.irs.gov/taxtopics/tc751" target="_blank" rel="noopener noreferrer">IRS Topic 751</a> payroll rates. Assumes no earlier bonus this year, the standard deduction and no state or local tax. The aggregate figure is an annualized-bracket estimate, not the IRS Publication 15-T tables. Withholding is not your final tax. Not tax advice.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
