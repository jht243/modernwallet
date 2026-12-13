import { useMemo, useState } from "react";
import { computeMortgageByState, STATE_TAX_RATES, STATE_TAX_SOURCE_LABEL, type MortgageByStateInput } from "../lib/mortgage-by-state";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// Mortgage payment with a state property tax default (mindmap-pass 2026-12-13). Principal and interest, property tax,
// insurance, PMI and HOA. The state sets the starting tax rate (Tax Foundation 2024 ACS effective rate); the reader can
// replace it with a county rate. Insurance, PMI and HOA are entered by the reader. Starting numbers are labeled examples.

interface Props {
  initialData?: Partial<MortgageByStateInput> & { stateSlug?: string };
  heading?: string;
  subheading?: string;
}

const DEFAULTS: MortgageByStateInput = {
  homePrice: 400000,
  downPayment: 80000,
  interestRatePct: 6.75,
  loanTermYears: 30,
  taxRatePct: STATE_TAX_RATES.texas.ratePct,
  insuranceAnnual: 1500,
  pmiMonthly: 0,
  hoaMonthly: 0,
};

const STATE_SLUGS = Object.keys(STATE_TAX_RATES).sort((a, b) => STATE_TAX_RATES[a].name.localeCompare(STATE_TAX_RATES[b].name));

export default function MortgageByStateCalculator({ initialData, heading, subheading }: Props) {
  const { stateSlug: initialState, ...rest } = initialData ?? {};
  const startState = initialState && STATE_TAX_RATES[initialState] ? initialState : "texas";
  const [stateSlug, setStateSlug] = useState<string>(startState);
  const [input, setInput] = useState<MortgageByStateInput>({ ...DEFAULTS, taxRatePct: STATE_TAX_RATES[startState].ratePct, ...rest });
  const r = useMemo(() => computeMortgageByState(input), [input]);
  const set = (patch: Partial<MortgageByStateInput>) => setInput((s) => ({ ...s, ...patch }));
  const st = STATE_TAX_RATES[stateSlug];
  const usingStateRate = Math.abs(input.taxRatePct - st.ratePct) < 0.0005;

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
          <Field label="State">
            <select
              style={S.input}
              value={stateSlug}
              onChange={(e) => {
                setStateSlug(e.target.value);
                set({ taxRatePct: STATE_TAX_RATES[e.target.value].ratePct });
              }}
            >
              {STATE_SLUGS.map((slug) => (
                <option key={slug} value={slug}>{STATE_TAX_RATES[slug].name}</option>
              ))}
            </select>
          </Field>
          <Field label="Home price"><MoneyInput value={input.homePrice} onChange={(v) => set({ homePrice: v })} /></Field>
          <Field label="Down payment"><MoneyInput value={input.downPayment} onChange={(v) => set({ downPayment: v })} /></Field>
          <Field label="Interest rate"><PctInput value={input.interestRatePct} onChange={(v) => set({ interestRatePct: v })} label="Interest rate" /></Field>
          <Field label="Loan term in years"><NumInput value={input.loanTermYears} onChange={(v) => set({ loanTermYears: v })} /></Field>
          <Field label={`Property tax rate (${st.name} average ${st.ratePct.toFixed(2)}%)`}>
            <PctInput value={input.taxRatePct} onChange={(v) => set({ taxRatePct: v })} label="Property tax rate" />
          </Field>
          <Field label="Homeowners insurance per year"><MoneyInput value={input.insuranceAnnual} onChange={(v) => set({ insuranceAnnual: v })} /></Field>
          <Field label="Mortgage insurance (PMI) per month"><MoneyInput value={input.pmiMonthly} onChange={(v) => set({ pmiMonthly: v })} /></Field>
          <Field label="HOA dues per month"><MoneyInput value={input.hoaMonthly} onChange={(v) => set({ hoaMonthly: v })} /></Field>
          <p style={S.hint}>
            The home price, rate and term are examples, so replace them. The {st.name} tax rate is a state average from {STATE_TAX_SOURCE_LABEL}, applied to your home price. Replace it with your county rate once you know it. Insurance, PMI and HOA are yours to enter; the $1,500 insurance figure is a placeholder, not a quote.
          </p>
        </div>

        <div style={S.results}>
          {r ? (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Monthly payment in {st.name}</span>
                <span style={S.bigValue}>{fmtUSD(r.total, { cents: true })}</span>
                <span style={S.bigSub}>
                  {fmtUSD(r.loanAmount)} loan at {input.interestRatePct}% for {input.loanTermYears} years, {r.downPct}% down
                </span>
              </div>
              <div style={S.statRow}>
                <Stat label="Principal and interest" value={fmtUSD(r.principalAndInterest, { cents: true })} />
                <Stat label={`Property tax at ${input.taxRatePct}%`} value={fmtUSD(r.propertyTaxMonthly, { cents: true })} />
              </div>
              <div style={S.statRow}>
                <Stat label="Homeowners insurance" value={fmtUSD(r.insuranceMonthly, { cents: true })} />
                <Stat label="PMI plus HOA" value={fmtUSD(r.pmiMonthly + r.hoaMonthly, { cents: true })} />
              </div>
              {r.downPct < 20 && input.pmiMonthly === 0 && (
                <div style={{ ...S.aprBox, ...S.aprWarn }}>
                  <span style={S.aprNote}>Your down payment is under 20%, so most lenders will add private mortgage insurance. Enter the monthly PMI from your lender's estimate.</span>
                </div>
              )}
              {!usingStateRate && (
                <p style={S.hint}>You replaced the {st.name} average of {st.ratePct.toFixed(2)}% with {input.taxRatePct}%.</p>
              )}
            </>
          ) : (
            <div style={S.bigStat}>
              <span style={S.bigLabel}>Enter a home price, a down payment below it, and a rate</span>
            </div>
          )}
          <div style={S.disclaimer}>
            Estimate only. The property tax line uses a state average effective rate, not your tax bill, and county, school district and assessment rules change the real number. Insurance, PMI and HOA come from what you enter. This is not a loan offer or a quote.
          </div>
        </div>
      </div>
    </div>
  );
}
