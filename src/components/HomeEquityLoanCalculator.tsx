import { useMemo, useState } from "react";
import { computeHomeEquityLoan, type HeInput } from "../lib/home-equity-loan";
import { fmtUSD, fmtPct } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// Home equity loan island (keyword-gap pass 2026-12-06). Logic and sources: src/lib/home-equity-loan.ts. The CLTV cap is an editable assumption.
interface Props { initialData?: Partial<HeInput>; heading?: string; subheading?: string }
const DEFAULTS: HeInput = { homeValue: 400000, mortgageBalance: 250000, maxCltvPct: 80, requested: 0, ratePct: 8, termYears: 15, closingCosts: 0 };
export default function HomeEquityLoanCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<HeInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computeHomeEquityLoan(v), [v]);
  const set = (p: Partial<HeInput>) => setV((s) => ({ ...s, ...p }));
  return (
    <div style={S.wrap}>
      {(heading || subheading) && (<div style={S.head}>{heading && <div style={S.heading}>{heading}</div>}{subheading && <div style={S.subheading}>{subheading}</div>}</div>)}
      <div style={S.grid}>
        <div style={S.inputs}>
          <div style={S.twoCol}>
            <Field label="Home value"><MoneyInput value={v.homeValue} onChange={(x) => set({ homeValue: x })} /></Field>
            <Field label="Mortgage balance"><MoneyInput value={v.mortgageBalance} onChange={(x) => set({ mortgageBalance: x })} /></Field>
          </div>
          <Field label="Lender's combined loan-to-value cap (assumption)"><PctInput value={v.maxCltvPct} onChange={(x) => set({ maxCltvPct: Math.min(100, x) })} label="CLTV cap" /></Field>
          <Field label="Amount you want to borrow (leave blank for the maximum)"><MoneyInput value={v.requested} onChange={(x) => set({ requested: x })} /></Field>
          <div style={S.twoCol}>
            <Field label="Interest rate"><PctInput value={v.ratePct} onChange={(x) => set({ ratePct: x })} label="Interest rate" /></Field>
            <Field label="Term in years"><NumInput value={v.termYears} onChange={(x) => set({ termYears: Math.round(x) })} /></Field>
          </div>
          <Field label="Closing costs"><MoneyInput value={v.closingCosts} onChange={(x) => set({ closingCosts: x })} /></Field>
          <p style={S.hint}>The 80% cap and 8% rate are placeholders. Lenders set their own caps and rates, so replace both with a quote.</p>
        </div>
        <div style={S.results} aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}><span style={S.bigLabel}>Check your entries</span><span style={S.bigSub}>Enter a home value, a balance, a cap from 1% to 100%, a rate up to 30% and a term from 1 to 40 years.</span></div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Maximum home equity loan</span>
                <span style={S.bigValue}>{fmtUSD(r.maxLoan)}</span>
                <span style={S.bigSub}>Home value x cap, minus your mortgage balance</span>
              </div>
              <div style={S.statRow}><Stat label="Loan used" value={fmtUSD(r.loan)} /><Stat label="Monthly payment" value={fmtUSD(r.payment, { cents: true })} /></div>
              <div style={S.statRow}><Stat label="Total interest" value={fmtUSD(r.totalInterest)} /><Stat label="Equity left" value={fmtUSD(r.equityLeft)} /></div>
              <div style={S.statRow}><Stat label="Combined loan-to-value after" value={fmtPct(r.cltvAfterPct, 1)} /><Stat label="Closing costs" value={fmtUSD(r.closingCosts)} /></div>
              {r.cappedByCltv && r.maxLoan > 0 && (<div style={{ ...S.aprBox, ...S.aprWarn }} role="note"><span style={S.aprLabel}>Capped</span><span style={S.aprNote}>You asked for more than the cap allows, so the loan is limited to {fmtUSD(r.maxLoan)}.</span></div>)}
              {r.maxLoan === 0 && (<div style={{ ...S.aprBox, ...S.aprWarn }} role="note"><span style={S.aprLabel}>No room under the cap</span><span style={S.aprNote}>Your mortgage balance already meets or exceeds the cap you entered.</span></div>)}
              <div style={S.disclaimer}>Fixed rate and level payments. The home secures the loan, so missed payments can put the home at risk. Lender approval, credit and appraisal decide what you can borrow.</div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
