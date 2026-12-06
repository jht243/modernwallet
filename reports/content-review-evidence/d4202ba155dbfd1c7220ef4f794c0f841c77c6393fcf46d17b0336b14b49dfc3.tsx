import { useMemo, useState } from "react";
import { computeFra, MIN_BIRTH_YEAR, MAX_BIRTH_YEAR, type FraInput } from "../lib/fra";
import { Field, NumInput, Stat, S } from "./calc-ui";

// Full retirement age island (keyword-gap pass 2026-12-06). Logic and sources: src/lib/fra.ts.

interface Props {
  initialData?: Partial<FraInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: FraInput = { year: 1965, month: 6, day: 15 };
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

const fmtMonth = (s: string) => {
  const [y, m] = s.split("-").map(Number);
  return `${MONTHS[m - 1]} ${y}`;
};
const fmtLong = (s: string) => {
  const [y, m, d] = s.split("-").map(Number);
  return `${MONTHS[m - 1]} ${d}, ${y}`;
};
const fmtAge = (y: number, m: number) => (m === 0 ? `${y}` : `${y} and ${m} month${m === 1 ? "" : "s"}`);

export default function FullRetirementAgeCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<FraInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computeFra(v), [v]);
  const set = (p: Partial<FraInput>) => setV((s) => ({ ...s, ...p }));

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
          <Field label="Birth month">
            <select style={S.input} value={v.month} onChange={(e) => set({ month: Number(e.target.value) })} aria-label="Birth month">
              {MONTHS.map((m, i) => <option key={m} value={i + 1}>{m}</option>)}
            </select>
          </Field>
          <div style={S.twoCol}>
            <Field label="Birth day"><NumInput value={v.day} onChange={(x) => set({ day: Math.round(x) })} /></Field>
            <Field label="Birth year"><NumInput value={v.year} onChange={(x) => set({ year: Math.round(x) })} /></Field>
          </div>
          <p style={S.hint}>
            The sample birth date is a placeholder. This tool covers retirement benefits on your own work record, for birth years {MIN_BIRTH_YEAR} to {MAX_BIRTH_YEAR}. It does not cover survivor benefits.
          </p>
        </div>

        <div style={S.results} aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}>
              <span style={S.bigLabel}>Check your entries</span>
              <span style={S.bigSub}>Enter a real calendar date with a birth year from {MIN_BIRTH_YEAR} to {MAX_BIRTH_YEAR}.</span>
            </div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Your full retirement age</span>
                <span style={S.bigValue}>{fmtAge(r.fraYears, r.fraMonths)}</span>
                <span style={S.bigSub}>Reached on {fmtLong(r.fraAttainedIso)}; unreduced benefits can start with {fmtMonth(r.fraMonthIso)}</span>
              </div>
              <div style={S.statRow}>
                <Stat label="Earliest retirement benefit month (age 62)" value={fmtMonth(r.age62MonthIso)} />
                <Stat label="Months claimed before full retirement age" value={String(r.monthsEarlyAt62)} />
              </div>
              <div style={S.statRow}>
                <Stat label="Month you turn 70" value={fmtMonth(r.age70MonthIso)} />
                <Stat label="Basis year used" value={String(r.fraBasisYear)} />
              </div>
              {(r.usedPriorYearRule || r.usedFirstOfMonthRule) && (
                <div style={{ ...S.aprBox, ...S.aprWarn }} role="note">
                  <span style={S.aprLabel}>Birth date rule applied</span>
                  <span style={S.aprNote}>
                    {r.usedPriorYearRule
                      ? "A January 1 birth reaches each age on December 31, so the prior birth year's full retirement age applies."
                      : "A birth on the 1st of a month reaches each age on the last day of the previous month."}
                  </span>
                </div>
              )}
              <div style={S.disclaimer}>
                Based on 42 U.S.C. 416(l) and SSA's rule that you reach an age the day before your birthday. Your Social Security record and SSA's own calculators control. This is not advice on when to claim.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
