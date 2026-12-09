import { useMemo, useState } from "react";
import { computeHomeOffice, HOME_OFFICE_DEFAULTS, SIMPLIFIED_MAX_DEDUCTION, type HomeOfficeInput } from "../lib/home-office";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, Stat, S } from "./calc-ui";

// Home office deduction island (tool-usage pass 2026-12-09). Rules and sources live in src/lib/home-office.ts (IRS Publication 587).

interface Props {
  initialData?: Partial<HomeOfficeInput>;
  heading?: string;
  subheading?: string;
}

const T: Record<string, React.CSSProperties> = {
  row: { display: "flex", gap: 8 },
  btn: { flex: 1, minHeight: 40, padding: "8px 12px", fontSize: "0.95rem", border: "1px solid #D0DAD6", borderRadius: 8, background: "#fff", color: "#1A1A1A", cursor: "pointer" },
  on: { background: "#EAF7F1", borderColor: "#0E7C66", color: "#0E7C66", fontWeight: 700 },
};
const selectStyle = { width: "100%", padding: "10px 12px", fontSize: 16, borderRadius: 8, border: "1px solid #cbd5d1" } as const;
const th: React.CSSProperties = { textAlign: "right", padding: "6px 8px", fontSize: "0.78rem", color: "#555", borderBottom: "1px solid #D8EEE6" };
const td: React.CSSProperties = { textAlign: "right", padding: "6px 8px", fontSize: "0.88rem", fontVariantNumeric: "tabular-nums", borderBottom: "1px solid #EEF4F1" };
const P587 = "https://www.irs.gov/publications/p587";
const GUIDE = "/guides/home-office-deduction/";

const WIN: Record<string, string> = {
  simplified: "The simplified method gives the larger deduction.",
  actual: "The actual-expense method gives the larger deduction.",
  tie: "The two methods give the same deduction.",
  none: "Neither method gives a deduction with these numbers.",
};

const WIN_ITEMIZE: Record<string, string> = {
  simplified: "On that basis the simplified method is larger.",
  actual: "On that basis the actual-expense method is larger.",
  tie: "On that basis the two methods are equal.",
  none: "On that basis neither method adds a deduction.",
};

export default function HomeOfficeDeductionCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<HomeOfficeInput>({ ...HOME_OFFICE_DEFAULTS, ...initialData });
  const r = useMemo(() => computeHomeOffice(v), [v]);
  const set = (p: Partial<HomeOfficeInput>) => setV((s) => ({ ...s, ...p }));

  return (
    <div style={S.wrap}>
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid} className="mw-stack">
        <div style={S.inputs} className="mw-in">
          <div style={S.field}>
            <span style={S.label} id="ho-role-label">Do you work from home as a self-employed person or as an employee?</span>
            <div style={T.row} role="group" aria-labelledby="ho-role-label">
              <button type="button" aria-pressed={!v.employee} style={{ ...T.btn, ...(!v.employee ? T.on : {}) }} onClick={() => set({ employee: false })}>Self-employed</button>
              <button type="button" aria-pressed={v.employee} style={{ ...T.btn, ...(v.employee ? T.on : {}) }} onClick={() => set({ employee: true })}>Employee</button>
            </div>
          </div>
          <Field label="Office size in square feet (regular and exclusive business use)"><NumInput value={v.officeSqft} onChange={(x) => set({ officeSqft: x })} /></Field>
          <Field label="Whole home in square feet"><NumInput value={v.homeSqft} onChange={(x) => set({ homeSqft: x })} /></Field>
          <Field label="Months used for business (count a month only with 15 or more days of use)">
            <select value={Math.min(12, Math.max(1, Math.round(v.monthsUsed || 12)))} onChange={(e) => set({ monthsUsed: Number(e.target.value) })} style={selectStyle} aria-label="Months used for business">
              {Array.from({ length: 12 }, (_, i) => i + 1).map((m) => <option key={m} value={m}>{m} {m === 1 ? "month" : "months"}</option>)}
            </select>
          </Field>
          <Field label="Mortgage interest for the whole home, per year"><MoneyInput value={v.mortgageInterest} onChange={(x) => set({ mortgageInterest: x })} /></Field>
          <Field label="Real estate taxes for the whole home, per year"><MoneyInput value={v.realEstateTaxes} onChange={(x) => set({ realEstateTaxes: x })} /></Field>
          <Field label="Insurance, utilities, repairs or rent for the whole home, per year"><MoneyInput value={v.operatingExpenses} onChange={(x) => set({ operatingExpenses: x })} /></Field>
          <Field label="Depreciation on the business part of the home (0 if renting or unsure)"><MoneyInput value={v.depreciation} onChange={(x) => set({ depreciation: x })} /></Field>
          <Field label="Gross income from the business use of the home"><MoneyInput value={v.grossIncome} onChange={(x) => set({ grossIncome: x })} /></Field>
          <Field label="Other business expenses not tied to the home (supplies, software, equipment)"><MoneyInput value={v.otherExpenses} onChange={(x) => set({ otherExpenses: x })} /></Field>
        </div>

        <div style={S.results} className="mw-out" aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}><span style={S.bigLabel}>Enter an office size and a home size above 0 square feet</span></div>
          ) : r.employee ? (
            <div style={{ ...S.aprBox, ...S.aprWarn }} data-testid="ho-employee">
              <span style={S.aprLabel}>Employee</span>
              <span style={S.aprValue}>{fmtUSD(0)}</span>
              <span style={S.aprNote}>IRS Publication 587 (Figure A) gives no home office deduction when you use the part of your home as an employee. Switch to Self-employed if you run your own business.</span>
            </div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>{r.winner === "actual" ? "Actual-expense method" : r.winner === "simplified" ? "Simplified method" : "Home office deduction"}</span>
                <span style={S.bigValue} data-testid="ho-best">{fmtUSD(Math.max(r.simplified, r.actual))}</span>
                <span style={S.bigSub}>{WIN[r.winner]}{r.difference > 0 ? ` The gap is ${fmtUSD(r.difference)}.` : ""}</span>
              </div>

              <table style={{ borderCollapse: "collapse", width: "100%" }} data-testid="ho-table">
                <thead><tr><th style={{ ...th, textAlign: "left" }}>Method</th><th style={th}>Deduction</th></tr></thead>
                <tbody>
                  <tr><td style={{ ...td, textAlign: "left" }}>Simplified ($5 per square foot, up to {fmtUSD(SIMPLIFIED_MAX_DEDUCTION)})</td><td style={td} data-testid="ho-simplified">{fmtUSD(r.simplified)}</td></tr>
                  <tr><td style={{ ...td, textAlign: "left" }}>Actual expenses ({(r.businessPct * 100).toFixed(1)}% business share)</td><td style={td} data-testid="ho-actual">{fmtUSD(r.actual)}</td></tr>
                </tbody>
              </table>

              <div style={S.statRow}>
                <Stat label="Simplified: average monthly area" value={`${r.avgMonthlyArea} sq ft`} />
                <Stat label="Income limit (gross income minus other expenses)" value={fmtUSD(r.incomeLimit)} />
              </div>
              <div style={S.statRow}>
                <Stat label="Actual: mortgage interest and taxes, business share" value={fmtUSD(r.actualTier1)} />
                <Stat label="Actual: insurance, utilities, repairs or rent allowed" value={fmtUSD(r.actualOperatingAllowed)} />
              </div>
              {v.depreciation > 0 && <div style={S.statRow}><Stat label="Actual: depreciation allowed" value={fmtUSD(r.actualDepreciationAllowed)} /></div>}

              <div style={{ ...S.aprBox, ...S.aprOk }}>
                <span style={S.aprLabel}>Where the methods break even</span>
                <span style={S.aprNote} data-testid="ho-breakeven">
                  Your yearly mortgage interest, taxes and operating costs come to {fmtUSD(r.expensePerHomeSqft, { cents: true })} per square foot of home. Before the income limit and depreciation, the actual-expense method pays more when that figure is above {fmtUSD(r.breakEvenPerSqft, { cents: true })}.
                </span>
              </div>

              {r.actualTier1 > 0 && (
                <div style={S.aprBox}>
                  <span style={S.aprLabel}>If you itemize deductions</span>
                  <span style={S.aprNote} data-testid="ho-itemize">
                    Mortgage interest and real estate taxes are already deductible on Schedule A, so the new deduction from the actual-expense method is {fmtUSD(r.actualIncremental)}. {WIN_ITEMIZE[r.winnerIfItemizing]} The simplified method keeps all of your mortgage interest and taxes on Schedule A.
                  </span>
                </div>
              )}

              {(r.actualLimited || r.simplifiedLimited) && (
                <div style={{ ...S.aprBox, ...S.aprWarn }} data-testid="ho-limit">
                  <span style={S.aprNote}>
                    The income limit cuts a deduction. {r.actualLimited ? `The actual-expense method carries ${fmtUSD(r.carryoverOperating + r.carryoverDepreciation)} of unallowed expenses to the next year you use it. ` : ""}
                    {r.simplifiedLimited ? "A simplified-method amount cut by the limit is lost, because the simplified method has no carryover." : ""}
                  </span>
                </div>
              )}

              <div style={S.disclaimer}>
                Estimate only, based on <a href={P587} target="_blank" rel="noopener noreferrer">IRS Publication 587</a>. You still need a space used regularly and exclusively for business; read <a href={GUIDE}>the home office deduction rules</a> first. Depreciation, its recapture when you sell, state rules, daycare, joint ventures and the effect on your tax bill are not modeled. Not tax advice.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
