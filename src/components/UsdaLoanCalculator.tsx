import { useMemo, useState } from "react";
import { computeUsda, MAX_RATE_PCT, MAX_TERM_YEARS, STATUTORY_ANNUAL_CAP_PCT, STATUTORY_UPFRONT_CAP_PCT, type UsdaInput } from "../lib/usda-loan";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// USDA guaranteed loan island (keyword-gap pass 2026-12-06). Logic, fee sources and approximation: src/lib/usda-loan.ts.

interface Props {
  initialData?: Partial<UsdaInput>;
  heading?: string;
  subheading?: string;
  mortgageMode?: boolean;
}

const DEFAULTS: UsdaInput = { price: 250000, downPayment: 0, ratePct: 6.5, termYears: 30, upfrontFeePct: 1, annualFeePct: 0.35, addUpfrontToLoan: false, annualPropertyTax: 3000, annualInsurance: 1200 };

export default function UsdaLoanCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<UsdaInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computeUsda(v), [v]);
  const set = (p: Partial<UsdaInput>) => setV((s) => ({ ...s, ...p }));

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
          <div style={S.twoCol}>
            <Field label="Home price"><MoneyInput value={v.price} onChange={(x) => set({ price: x })} /></Field>
            <Field label="Down payment"><MoneyInput value={v.downPayment} onChange={(x) => set({ downPayment: x })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Interest rate"><PctInput value={v.ratePct} onChange={(x) => set({ ratePct: Math.min(MAX_RATE_PCT, x) })} label="Interest rate" /></Field>
            <Field label="Term in years"><NumInput value={v.termYears} onChange={(x) => set({ termYears: Math.min(MAX_TERM_YEARS, Math.round(x)) })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Upfront guarantee fee"><PctInput value={v.upfrontFeePct} onChange={(x) => set({ upfrontFeePct: x })} label="Upfront fee" /></Field>
            <Field label="Annual fee"><PctInput value={v.annualFeePct} onChange={(x) => set({ annualFeePct: x })} label="Annual fee" /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Property tax per year"><MoneyInput value={v.annualPropertyTax} onChange={(x) => set({ annualPropertyTax: x })} /></Field>
            <Field label="Insurance per year"><MoneyInput value={v.annualInsurance} onChange={(x) => set({ annualInsurance: x })} /></Field>
          </div>
          <label style={{ display: "flex", gap: 8, alignItems: "center", fontSize: "0.9rem" }}>
            <input type="checkbox" checked={v.addUpfrontToLoan} onChange={(e) => set({ addUpfrontToLoan: e.target.checked })} />
            Scenario: my lender adds the upfront fee to the loan
          </label>
          <p style={S.hint}>
            The 1.00% and 0.35% fees are USDA's fiscal year 2027 figures and the other numbers are placeholders. Replace the rate, taxes and insurance with your own quotes. Fees can change each fiscal year.
          </p>
        </div>

        <div style={S.results} aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}>
              <span style={S.bigLabel}>Check your entries</span>
              <span style={S.bigSub}>Enter a price above the down payment, a rate up to {MAX_RATE_PCT}% and a term from 1 to {MAX_TERM_YEARS} years.</span>
            </div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Monthly payment, first year</span>
                <span style={S.bigValue}>{fmtUSD(r.firstYearPayment, { cents: true })}</span>
                <span style={S.bigSub}>Principal and interest, annual fee, taxes and insurance. The annual fee falls each year as the balance does.</span>
              </div>
              <div style={S.statRow}>
                <Stat label="Principal and interest" value={fmtUSD(r.principalAndInterest, { cents: true })} />
                <Stat label="Annual fee, first year (monthly)" value={fmtUSD(r.firstYearMonthlyFee, { cents: true })} />
              </div>
              <div style={S.statRow}>
                <Stat label="Upfront fee" value={fmtUSD(r.upfrontFee, { cents: true })} />
                <Stat label="Loan amount" value={fmtUSD(r.loanAmount, { cents: true })} />
              </div>
              <div style={S.statRow}>
                <Stat label="Payment in the last year" value={fmtUSD(r.lastYearPayment, { cents: true })} />
                <Stat label="Annual fees over the loan" value={fmtUSD(r.totalAnnualFees)} />
              </div>
              {(r.upfrontOverCap || r.annualOverCap) && (
                <div style={{ ...S.aprBox, ...S.aprWarn }} role="note">
                  <span style={S.aprLabel}>Above the federal cap</span>
                  <span style={S.aprNote}>
                    7 CFR 3555.107 caps the upfront fee at {STATUTORY_UPFRONT_CAP_PCT}% and the annual fee at {STATUTORY_ANNUAL_CAP_PCT}% of the average scheduled balance. Check the fee your lender quotes.
                  </span>
                </div>
              )}
              <div style={S.disclaimer}>
                Our annual fee uses the average of the 12 scheduled monthly balances in each loan year, an approximation of the average annual scheduled unpaid principal balance in 7 CFR 3555.107(h). Eligibility and your lender's quote decide your actual payment.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
