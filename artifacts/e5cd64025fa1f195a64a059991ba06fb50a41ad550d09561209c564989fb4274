import { useMemo, useState } from "react";
import { computeFers, mraLabel, type FersInput, type SurvivorElection } from "../lib/fers";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, Stat, S } from "./calc-ui";

// FERS pension island. Inputs: high-3 salary, service, retirement age, birth year, survivor election and
// a Social Security estimate for the supplement. Output: annual and monthly basic annuity, the multiplier
// (1% or 1.1%), reductions and the supplement. Bars compare the result with waiting until 62. Bars use no
// motion, so reduced-motion readers see the same static values.

interface Props {
  initialData?: Partial<FersInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: FersInput = {
  high3: 90000,
  serviceYears: 30,
  serviceMonths: 0,
  retireAge: 60,
  birthYear: 1966,
  survivor: 0,
  ssEstimateAt62: 2400,
};

export default function FersRetirementCalculator({ initialData, heading, subheading }: Props) {
  const [input, setInput] = useState<FersInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computeFers(input), [input]);
  const set = (p: Partial<FersInput>) => setInput((s) => ({ ...s, ...p }));
  const max = Math.max(r.annuity, r.annuityAt62SameService, 1);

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
          <Field label="High-3 average salary (per year)"><MoneyInput value={input.high3} onChange={(v) => set({ high3: v })} /></Field>
          <div style={S.twoCol}>
            <Field label="Years of service"><NumInput value={input.serviceYears} onChange={(v) => set({ serviceYears: Math.floor(v) })} /></Field>
            <Field label="Extra months"><NumInput value={input.serviceMonths} onChange={(v) => set({ serviceMonths: Math.min(11, Math.floor(v)) })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Age at retirement"><NumInput value={input.retireAge} onChange={(v) => set({ retireAge: Math.floor(v) })} /></Field>
            <Field label="Birth year"><NumInput value={input.birthYear} onChange={(v) => set({ birthYear: Math.floor(v) })} /></Field>
          </div>
          <label style={S.field}>
            <span style={S.label}>Survivor election</span>
            <select
              style={S.input}
              value={input.survivor}
              onChange={(e) => set({ survivor: Number(e.target.value) as SurvivorElection })}
              aria-label="Survivor election"
            >
              <option value={0}>None</option>
              <option value={25}>25% survivor benefit (annuity reduced 5%)</option>
              <option value={50}>50% survivor benefit (annuity reduced 10%)</option>
            </select>
          </label>
          <Field label="Estimated Social Security at 62, full 40-year career (per month)">
            <MoneyInput value={input.ssEstimateAt62} onChange={(v) => set({ ssEstimateAt62: v })} />
          </Field>
          <p style={S.hint}>
            High-3 is your highest average basic pay over any 3 consecutive years. Your minimum retirement age (MRA) for a {input.birthYear} birth
            year is {mraLabel(input.birthYear)}. The figures start as an example, so replace them with your own.
          </p>
        </div>

        <div style={S.results}>
          <div style={S.bigStat} aria-live="polite">
            <span style={S.bigLabel}>Estimated FERS basic annuity</span>
            <span style={S.bigValue}>{r.kind === "not-immediate" ? "No immediate annuity" : `${fmtUSD(r.annuity)} a year`}</span>
            <span style={S.bigSub}>
              {r.kind === "not-immediate" ? r.kindLabel : `${fmtUSD(r.monthly)} a month at a ${(r.rate * 100).toFixed(1)}% multiplier. ${r.kindLabel}.`}
            </span>
          </div>
          <div style={S.statRow}>
            <Stat label="Before reductions" value={fmtUSD(r.grossAnnuity)} />
            <Stat label="Survivor reduction" value={r.survivorReduction ? `-${fmtUSD(r.survivorReduction)}` : "None"} />
            <Stat label="Early-age reduction" value={r.mraReduction ? `-${fmtUSD(r.mraReduction)}` : "None"} />
            <Stat label="Annuity supplement" value={r.supplementEligible ? `${fmtUSD(r.supplementMonthly)} a month` : "Not eligible"} />
          </div>
          <div style={{ ...S.aprBox, ...(r.enhanced ? S.aprOk : {}) }}>
            <span style={S.aprLabel}>{r.enhanced ? "1.1% multiplier applies" : "1% multiplier applies"}</span>
            <span style={S.aprNote}>
              {r.enhanced
                ? "You retire at 62 or older with 20 or more years of service."
                : "The 1.1% multiplier needs retirement at 62 or older with 20 or more years of service."}{" "}
              {r.supplementNote}
            </span>
          </div>
          <div>
            <div style={{ fontSize: "0.78rem", color: "#555", marginBottom: 4 }}>This retirement age versus waiting until 62 with the same service</div>
            <Bar label={`Retire at ${input.retireAge}`} value={r.annuity} max={max} color="#0E7C66" />
            <Bar label="Retire at 62" value={r.annuityAt62SameService} max={max} color="#1D4ED8" />
          </div>
          {r.warnings.map((w) => (
            <div key={w} style={{ ...S.aprBox, ...S.aprWarn }}>
              <span style={S.aprNote}>{w}</span>
            </div>
          ))}
          <div style={S.disclaimer}>
            Estimate only, based on the U.S. Office of Personnel Management (OPM) FERS rules. It does not model cost-of-living adjustments, unused sick
            leave, deposits, part-time service, disability or special-category retirements. OPM computes your official annuity.
          </div>
        </div>
      </div>
    </div>
  );
}

function Bar({ label, value, max, color }: { label: string; value: number; max: number; color: string }) {
  return (
    <div style={{ marginTop: 6 }}>
      <div style={{ fontSize: "0.78rem", color: "#555", display: "flex", justifyContent: "space-between" }}>
        <span>{label}</span>
        <span>{fmtUSD(value)} a year</span>
      </div>
      <div role="img" aria-label={`${label}: ${fmtUSD(value)} a year`} style={{ height: 14, background: "#EEF3F1", borderRadius: 6, overflow: "hidden" }}>
        <div style={{ width: `${(value / max) * 100}%`, height: "100%", background: color }} />
      </div>
    </div>
  );
}
