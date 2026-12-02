import { useMemo, useState } from "react";
import { computeCountdown, type CountdownInput } from "../lib/retirement-countdown";
import { fmtNum } from "../lib/format";
import { Field, NumInput, Stat, S } from "./calc-ui";

// Retirement countdown island. Pure date arithmetic: enter a date of birth and target age, or pick a
// target date directly. The count is live; there is no animation.

interface Props {
  initialData?: Partial<CountdownInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: CountdownInput = { dob: "1975-06-15", mode: "age", targetAge: 65, targetDate: "" };

export default function RetirementCountdownCalculator({ initialData, heading, subheading }: Props) {
  const [input, setInput] = useState<CountdownInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computeCountdown(input), [input]);
  const set = (p: Partial<CountdownInput>) => setInput((s) => ({ ...s, ...p }));
  const label = r.target ? r.target.toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" }) : "";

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
          <label style={S.field}>
            <span style={S.label}>Count down to</span>
            <select style={S.input} value={input.mode} onChange={(e) => set({ mode: e.target.value as "age" | "date" })} aria-label="Count down to an age or a date">
              <option value="age">A retirement age</option>
              <option value="date">A specific date</option>
            </select>
          </label>
          {input.mode === "age" ? (
            <>
              <label style={S.field}>
                <span style={S.label}>Date of birth</span>
                <input style={S.input} type="date" value={input.dob} onChange={(e) => set({ dob: e.target.value })} aria-label="Date of birth" />
              </label>
              <Field label="Retirement age"><NumInput value={input.targetAge} onChange={(v) => set({ targetAge: v })} /></Field>
            </>
          ) : (
            <label style={S.field}>
              <span style={S.label}>Retirement date</span>
              <input style={S.input} type="date" value={input.targetDate} onChange={(e) => set({ targetDate: e.target.value })} aria-label="Retirement date" />
            </label>
          )}
          <p style={S.hint}>The example starts with a 1975 birth date and age 65. Replace both with your own.</p>
        </div>
        <div style={S.results}>
          {!r.valid && <div style={S.disclaimer}>{r.error}</div>}
          {r.valid && (
            <>
              <div style={S.bigStat} aria-live="polite">
                <span style={S.bigLabel}>Days until {label}</span>
                <span style={S.bigValue}>{r.passed ? "0 days" : `${fmtNum(r.days)} days`}</span>
                <span style={S.bigSub}>{r.passed ? "That date has already passed." : `${fmtNum(r.weeks)} weeks and ${r.extraDays} days`}</span>
              </div>
              {!r.passed && (
                <div style={S.statRow}>
                  <Stat label="Weeks" value={fmtNum(r.weeks)} />
                  <Stat label="Months" value={`${fmtNum(r.months)} and ${r.extraDaysAfterMonths} days`} />
                  <Stat label="Weekdays (Mon to Fri)" value={fmtNum(r.weekdays)} />
                  <Stat label="Calendar days" value={fmtNum(r.days)} />
                </div>
              )}
            </>
          )}
          <div style={S.disclaimer}>
            Calendar days run from today to the start of your date. Weekdays are Monday to Friday. Holidays, vacation and your employer's calendar are not
            subtracted. This is a date count, not a check of whether you are financially ready.
          </div>
        </div>
      </div>
    </div>
  );
}
