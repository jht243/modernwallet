import { useMemo, useState } from "react";
import { computeApr, MAX_NOTE_RATE_PCT, MAX_TERM_MONTHS, type AprInput } from "../lib/apr";
import { fmtUSD, fmtPct } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// APR calculator island (keyword-gap pass 2026-12-06). Logic and method notes: src/lib/apr.ts.

interface Props {
  initialData?: Partial<AprInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: AprInput = { mode: "rate", amount: 10000, noteRatePct: 6, payment: 304.22, termMonths: 36, fees: 300, holdMonths: 36 };

export default function AprCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<AprInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computeApr(v), [v]);
  const set = (p: Partial<AprInput>) => setV((s) => ({ ...s, ...p }));
  const earlyDiffers = r != null && r.holdMonths < r.termMonths && Number.isFinite(r.effectiveRateIfRepaidPct);

  return (
    <div style={S.wrap}>
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs}>
          <Field label="What do you know?">
            <select style={S.input} value={v.mode} onChange={(e) => set({ mode: e.target.value as AprInput["mode"] })} aria-label="Known value">
              <option value="rate">I know the interest rate</option>
              <option value="payment">I know the monthly payment</option>
            </select>
          </Field>
          <Field label="Loan amount (on the note)"><MoneyInput value={v.amount} onChange={(x) => set({ amount: x })} /></Field>
          {v.mode === "rate" ? (
            <Field label="Interest rate (note rate)"><PctInput value={v.noteRatePct} onChange={(x) => set({ noteRatePct: Math.min(MAX_NOTE_RATE_PCT, x) })} label="Interest rate" /></Field>
          ) : (
            <Field label="Monthly payment"><MoneyInput value={v.payment} onChange={(x) => set({ payment: x })} /></Field>
          )}
          <div style={S.twoCol}>
            <Field label="Term in months"><NumInput value={v.termMonths} onChange={(x) => set({ termMonths: Math.min(MAX_TERM_MONTHS, Math.round(x)) })} /></Field>
            <Field label="Prepaid fees and points"><MoneyInput value={v.fees} onChange={(x) => set({ fees: x })} /></Field>
          </div>
          <Field label="Months you expect to keep the loan"><NumInput value={v.holdMonths} onChange={(x) => set({ holdMonths: Math.round(x) })} /></Field>
          <p style={S.hint}>
            Fees here are charges you pay up front that reduce the cash you receive, such as an origination fee or discount points. The figures above are placeholders; copy yours from the loan offer. Set the months you expect to keep the loan equal to the term to match the standard APR.
          </p>
        </div>

        <div style={S.results} aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}>
              <span style={S.bigLabel}>Check your entries</span>
              <span style={S.bigSub}>Enter a loan amount, a term from 1 to {MAX_TERM_MONTHS} months, fees below the loan amount, and a rate up to {MAX_NOTE_RATE_PCT}% or a payment large enough to repay the loan.</span>
            </div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Annual percentage rate (APR)</span>
                <span style={S.bigValue}>{fmtPct(r.aprPct, 2)}</span>
                <span style={S.bigSub}>
                  {r.noFees ? "No prepaid fees, so APR equals the interest rate" : `${fmtPct(r.gapPts, 2)} points above the ${fmtPct(r.noteRatePct, 2)} interest rate`}
                </span>
              </div>
              <div style={S.statRow}>
                <Stat label="Monthly payment" value={fmtUSD(r.payment, { cents: true })} />
                <Stat label="Amount financed" value={fmtUSD(r.amountFinanced, { cents: true })} />
              </div>
              <div style={S.statRow}>
                <Stat label="Total finance charge" value={fmtUSD(r.financeCharge, { cents: true })} />
                <Stat label="Interest rate" value={fmtPct(r.noteRatePct, 3)} />
              </div>
              {earlyDiffers && (
                <div style={{ ...S.aprBox, ...S.aprWarn }} role="note">
                  <span style={S.aprLabel}>If you repay after {r.holdMonths} months</span>
                  <span style={S.aprValue}>{fmtPct(r.effectiveRateIfRepaidPct, 2)}</span>
                  <span style={S.aprNote}>Effective yearly cost when the fees are spread over {r.holdMonths} payments plus the payoff. This is our own comparison figure, not a disclosed APR.</span>
                </div>
              )}
              <div style={S.disclaimer}>
                Uses the actuarial method in Regulation Z, Appendix J: equal monthly payments, a first payment one month after funding and no odd first period. Your lender's disclosed APR controls and may differ slightly.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
