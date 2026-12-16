import { useMemo, useState } from "react";
import { COMPOUNDING, apyToRate, computeEarnings, periodsPer, rateToApy, type CompoundingId } from "../lib/apy";
import { fmtUSD, fmtPct } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// APY island. Converts a stated rate and compounding frequency to the annual percentage yield (the Regulation DD
// definition on a 365-day year), converts an APY back to a nominal rate, and shows what a balance with monthly
// deposits earns over time. Tiered, promotional and variable rates are not modeled.

interface Props {
  initialData?: Partial<State>;
  heading?: string;
  subheading?: string;
}

interface State {
  mode: "rate-to-apy" | "apy-to-rate";
  ratePct: number;
  apyPct: number;
  frequency: CompoundingId;
  balance: number;
  monthlyDeposit: number;
  years: number;
}

const DEFAULTS: State = { mode: "rate-to-apy", ratePct: 4, apyPct: 4.08, frequency: "daily", balance: 10000, monthlyDeposit: 0, years: 1 };

export default function ApyCalculator({ initialData, heading, subheading }: Props) {
  const [s, setS] = useState<State>({ ...DEFAULTS, ...initialData });
  const set = (patch: Partial<State>) => setS((x) => ({ ...x, ...patch }));
  const n = periodsPer(s.frequency);
  const forward = s.mode === "rate-to-apy";
  const apy = forward ? rateToApy(s.ratePct, n) : s.apyPct;
  const rate = forward ? s.ratePct : apyToRate(s.apyPct, n);
  const earnings = useMemo(
    () => computeEarnings({ balance: s.balance, monthlyDeposit: s.monthlyDeposit, years: s.years, apyPct: apy }),
    [s.balance, s.monthlyDeposit, s.years, apy],
  );

  return (
    <div style={S.wrap} data-tool="apy-calculator">
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs}>
          <Field label="What do you know?">
            <select style={S.input} value={s.mode} onChange={(e) => set({ mode: e.target.value as State["mode"] })}>
              <option value="rate-to-apy">I know the interest rate</option>
              <option value="apy-to-rate">I know the APY</option>
            </select>
          </Field>
          {forward ? (
            <Field label="Stated interest rate">
              <PctInput value={s.ratePct} onChange={(v) => set({ ratePct: v })} label="Stated interest rate" />
            </Field>
          ) : (
            <Field label="Annual percentage yield (APY)">
              <PctInput value={s.apyPct} onChange={(v) => set({ apyPct: v })} label="APY" />
            </Field>
          )}
          <Field label="Compounding frequency">
            <select style={S.input} value={s.frequency} onChange={(e) => set({ frequency: e.target.value as CompoundingId })}>
              {COMPOUNDING.map((c) => (
                <option key={c.id} value={c.id}>{c.label}</option>
              ))}
            </select>
          </Field>
          <Field label="Starting balance">
            <MoneyInput value={s.balance} onChange={(v) => set({ balance: v })} />
          </Field>
          <div style={S.twoCol}>
            <Field label="Monthly deposit">
              <MoneyInput value={s.monthlyDeposit} onChange={(v) => set({ monthlyDeposit: v })} />
            </Field>
            <Field label="Years">
              <NumInput value={s.years} onChange={(v) => set({ years: v })} />
            </Field>
          </div>
          <p style={S.hint}>
            Enter the rate and compounding schedule from your account disclosure. The numbers above are placeholders. Earnings use the APY, so they match what a bank that follows the Regulation DD formula would report.
          </p>
        </div>

        <div style={S.results} aria-live="polite">
          <div style={S.bigStat}>
            <span style={S.bigLabel}>{forward ? "Annual percentage yield (APY)" : "Equivalent interest rate"}</span>
            <span style={S.bigValue}>{forward ? fmtPct(apy, 3) : fmtPct(rate, 3)}</span>
            <span style={S.bigSub}>
              {forward
                ? `${fmtPct(s.ratePct)} compounded ${COMPOUNDING.find((c) => c.id === s.frequency)?.label.split(" ")[0].toLowerCase()}`
                : `${fmtPct(s.apyPct)} APY, compounded ${COMPOUNDING.find((c) => c.id === s.frequency)?.label.split(" ")[0].toLowerCase()}`}
            </span>
          </div>
          <div style={S.statRow}>
            <Stat label="Interest after the period" value={fmtUSD(earnings.totalInterest, { cents: true })} />
            <Stat label="Ending balance" value={fmtUSD(earnings.endBalance, { cents: true })} />
          </div>
          <div style={S.statRow}>
            <Stat label="First year on the starting balance" value={fmtUSD(earnings.firstYearInterestOnBalance, { cents: true })} />
            <Stat label="Deposits added" value={fmtUSD(earnings.totalDeposits, { cents: true })} />
          </div>
          <div style={S.disclaimer}>
            Estimate only. Uses a 365-day year and assumes principal and interest stay on deposit. A promotional, tiered or variable rate pays less than a fixed APY once it changes. Your account disclosure is the final word.
          </div>
        </div>
      </div>

      {earnings.schedule.length > 0 && (
        <details style={{ marginTop: 16 }}>
          <summary style={{ cursor: "pointer", fontWeight: 600, fontSize: "0.9rem" }}>Year-by-year earnings</summary>
          <div style={{ overflowX: "auto", marginTop: 8 }}>
            <table style={{ width: "100%", borderCollapse: "collapse", fontSize: "0.85rem", fontVariantNumeric: "tabular-nums" }}>
              <thead>
                <tr>
                  {["Year", "Deposits", "Interest", "Ending balance"].map((h) => (
                    <th key={h} scope="col" style={{ textAlign: "right", padding: "6px 8px", borderBottom: "1px solid #D8EEE6" }}>{h}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {earnings.schedule.map((r) => (
                  <tr key={r.year}>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{r.year}</td>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{fmtUSD(r.deposits, { cents: true })}</td>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{fmtUSD(r.interest, { cents: true })}</td>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{fmtUSD(r.endBalance, { cents: true })}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </details>
      )}
    </div>
  );
}
