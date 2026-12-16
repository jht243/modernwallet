import { useMemo, useState } from "react";
import { BLS_CPI_12MO_PCT, PAY_PERIODS, computeRaise, type RaiseInput } from "../lib/raise";
import { fmtUSD, fmtPct } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// Raise island. New salary after a percent or dollar raise, the gain per paycheck, a projection for repeated yearly
// raises, and the real (inflation-adjusted) change. The default inflation rate is the BLS CPI-U 12-month change
// ending November 2026. All figures are gross pay before tax.

interface Props {
  initialData?: Partial<RaiseInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: RaiseInput = {
  basis: "annual",
  pay: 60000,
  hoursPerWeek: 40,
  kind: "percent",
  amount: 3,
  direction: "up",
  periodsPerYear: 26,
  years: 5,
  inflationPct: BLS_CPI_12MO_PCT,
};

export default function RaiseCalculator({ initialData, heading, subheading }: Props) {
  const [input, setInput] = useState<RaiseInput>({ ...DEFAULTS, ...initialData });
  const result = useMemo(() => computeRaise(input), [input]);
  const set = (patch: Partial<RaiseInput>) => setInput((s) => ({ ...s, ...patch }));
  const real = result.realChangePct;
  const beats = real >= 0;
  const hourly = input.basis === "hourly";

  return (
    <div style={S.wrap} data-tool="raise-calculator">
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs}>
          <div style={S.twoCol}>
            <Field label="Pay is entered as">
              <select style={S.input} value={input.basis} onChange={(e) => set({ basis: e.target.value as RaiseInput["basis"], pay: e.target.value === "hourly" ? 25 : 60000 })}>
                <option value="annual">Annual salary</option>
                <option value="hourly">Hourly wage</option>
              </select>
            </Field>
            <Field label={hourly ? "Hourly wage" : "Annual salary"}>
              <MoneyInput value={input.pay} onChange={(v) => set({ pay: v })} />
            </Field>
          </div>
          {hourly && (
            <Field label="Hours per week">
              <NumInput value={input.hoursPerWeek} onChange={(v) => set({ hoursPerWeek: v })} />
            </Field>
          )}
          <div style={S.twoCol}>
            <Field label="Raise type">
              <select style={S.input} value={input.kind} onChange={(e) => set({ kind: e.target.value as RaiseInput["kind"], amount: e.target.value === "percent" ? 3 : hourly ? 1 : 2000 })}>
                <option value="percent">Percent</option>
                <option value="dollar">{hourly ? "Dollars per hour" : "Dollars per year"}</option>
              </select>
            </Field>
            <Field label="Direction">
              <select style={S.input} value={input.direction} onChange={(e) => set({ direction: e.target.value as RaiseInput["direction"] })}>
                <option value="up">Raise</option>
                <option value="down">Pay cut</option>
              </select>
            </Field>
          </div>
          <Field label={input.kind === "percent" ? "Raise percent" : hourly ? "Raise in dollars per hour" : "Raise in dollars per year"}>
            {input.kind === "percent" ? (
              <PctInput value={input.amount} onChange={(v) => set({ amount: v })} label="Raise percent" />
            ) : (
              <MoneyInput value={input.amount} onChange={(v) => set({ amount: v })} />
            )}
          </Field>
          <div style={S.twoCol}>
            <Field label="Pay periods per year">
              <select style={S.input} value={input.periodsPerYear} onChange={(e) => set({ periodsPerYear: Number(e.target.value) })}>
                {PAY_PERIODS.map((p) => (
                  <option key={p.id} value={p.id}>{p.label}</option>
                ))}
              </select>
            </Field>
            <Field label="Years of the same raise">
              <NumInput value={input.years} onChange={(v) => set({ years: v })} />
            </Field>
          </div>
          <Field label="Inflation rate to compare against">
            <PctInput value={input.inflationPct} onChange={(v) => set({ inflationPct: v })} label="Inflation rate" />
          </Field>
          <p style={S.hint}>
            The inflation default is the Bureau of Labor Statistics consumer price index change over the 12 months ending November 2026. Replace it with the rate your own costs are rising at.
          </p>
        </div>

        <div style={S.results} aria-live="polite">
          <div style={S.bigStat}>
            <span style={S.bigLabel}>New annual pay</span>
            <span style={S.bigValue}>{fmtUSD(result.newAnnual, { cents: true })}</span>
            <span style={S.bigSub}>
              {fmtUSD(result.currentAnnual)} to {fmtUSD(result.newAnnual)}, a {fmtPct(result.raisePct)} change{result.newHourly != null ? `, or ${fmtUSD(result.newHourly, { cents: true })} an hour` : ""}
            </span>
          </div>
          <div style={S.statRow}>
            <Stat label="Gain per year (gross)" value={fmtUSD(result.annualGain, { cents: true })} />
            <Stat label="Gain per paycheck (gross)" value={fmtUSD(result.perPaycheckGain, { cents: true })} />
          </div>
          <div style={{ ...S.aprBox, ...(beats ? S.aprOk : S.aprWarn) }}>
            <span style={S.aprLabel}>Real change after {fmtPct(input.inflationPct, 1)} inflation</span>
            <span style={S.aprValue}>{fmtPct(real)}</span>
            <span style={S.aprNote}>
              {beats
                ? "Your pay grows faster than prices at that inflation rate."
                : "Prices rise faster than your pay at that inflation rate, so this change lowers what your pay buys."}
            </span>
          </div>
          <div style={S.disclaimer}>
            Estimate only. Gross pay before tax and benefits. A promotion that changes hours, overtime or tax withholding is not modeled. Use the paycheck calculator for take-home pay.
          </div>
        </div>
      </div>

      {result.valid && result.projection.length > 1 && (
        <details style={{ marginTop: 16 }}>
          <summary style={{ cursor: "pointer", fontWeight: 600, fontSize: "0.9rem" }}>Pay after each yearly raise</summary>
          <div style={{ overflowX: "auto", marginTop: 8 }}>
            <table style={{ width: "100%", borderCollapse: "collapse", fontSize: "0.85rem", fontVariantNumeric: "tabular-nums" }}>
              <thead>
                <tr>
                  {["After raise number", "Annual pay", "In today's dollars"].map((h) => (
                    <th key={h} scope="col" style={{ textAlign: "right", padding: "6px 8px", borderBottom: "1px solid #D8EEE6" }}>{h}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {result.projection.map((r) => (
                  <tr key={r.year}>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{r.year}</td>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{fmtUSD(r.annualPay)}</td>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{fmtUSD(r.realAnnualPay)}</td>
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
