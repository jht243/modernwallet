import { useEffect, useMemo, useState } from "react";
import { computeStudentLoan, payoffDate, scheduleCsv, FSA_2026_27_RATES, type StudentLoanInput } from "../lib/student-loan";
import { fmtUSD, fmtPct, fmtMonths } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// Student loan island. Level monthly payment on a fixed-rate loan with a set term, the interest it costs, the payoff
// date, and what an extra monthly payment saves. Federal presets are the 2026-27 Direct Loan rates for loans first
// disbursed July 1, 2026 through June 30, 2027. Income-driven plans, deferment and capitalization are not modeled.

interface Props {
  initialData?: Partial<StudentLoanInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: StudentLoanInput = { balance: 30000, ratePct: FSA_2026_27_RATES.undergraduate, years: 10, extraMonthly: 0 };

const PRESETS: { label: string; rate: number }[] = [
  { label: "Undergraduate 6.52%", rate: FSA_2026_27_RATES.undergraduate },
  { label: "Graduate unsubsidized 8.07%", rate: FSA_2026_27_RATES.graduate },
  { label: "PLUS 9.07%", rate: FSA_2026_27_RATES.plus },
];

const monthYear = (d: Date) => d.toLocaleDateString("en-US", { month: "long", year: "numeric" });

export default function StudentLoanCalculator({ initialData, heading, subheading }: Props) {
  const [input, setInput] = useState<StudentLoanInput>({ ...DEFAULTS, ...initialData });
  const [now, setNow] = useState<Date | null>(null);
  const [copied, setCopied] = useState(false);
  // The payoff date depends on today's date, so it is set after mount to keep the server and browser output identical.
  useEffect(() => setNow(new Date()), []);
  const result = useMemo(() => computeStudentLoan(input), [input]);
  const set = (patch: Partial<StudentLoanInput>) => setInput((s) => ({ ...s, ...patch }));
  const extra = input.extraMonthly > 0 && result.monthsSaved > 0;
  const finite = Number.isFinite(result.extraMonths);
  const months = extra ? result.extraMonths : result.months;

  const copyCsv = async () => {
    try {
      await navigator.clipboard.writeText(scheduleCsv(result.schedule));
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      setCopied(false);
    }
  };

  return (
    <div style={S.wrap} data-tool="student-loan-calculator">
      {(heading || subheading) && (
        <div style={S.head}>
          {heading && <div style={S.heading}>{heading}</div>}
          {subheading && <div style={S.subheading}>{subheading}</div>}
        </div>
      )}
      <div style={S.grid}>
        <div style={S.inputs}>
          <Field label="Loan balance">
            <MoneyInput value={input.balance} onChange={(v) => set({ balance: v })} />
          </Field>
          <Field label="Interest rate">
            <PctInput value={input.ratePct} onChange={(v) => set({ ratePct: v })} />
          </Field>
          <div role="group" aria-label="2026-27 federal Direct Loan rate presets" style={{ display: "flex", flexWrap: "wrap", gap: 6 }}>
            {PRESETS.map((p) => (
              <button
                key={p.rate}
                type="button"
                onClick={() => set({ ratePct: p.rate })}
                aria-pressed={input.ratePct === p.rate}
                style={{
                  padding: "6px 10px",
                  fontSize: "0.78rem",
                  borderRadius: 999,
                  border: "1px solid #BFE6D7",
                  background: input.ratePct === p.rate ? "#0E7C66" : "#fff",
                  color: input.ratePct === p.rate ? "#fff" : "#1A1A1A",
                  cursor: "pointer",
                }}
              >
                {p.label}
              </button>
            ))}
          </div>
          <p style={S.hint}>
            Presets apply only to Direct Loans first disbursed July 1, 2026 through June 30, 2027. For older loans or private loans, enter the rate on your servicer statement.
          </p>
          <Field label="Repayment term (years)">
            <NumInput value={input.years} onChange={(v) => set({ years: v })} />
          </Field>
          <Field label="Extra payment each month (optional)">
            <MoneyInput value={input.extraMonthly} onChange={(v) => set({ extraMonthly: v })} />
          </Field>
        </div>

        <div style={S.results} aria-live="polite">
          <div style={S.bigStat}>
            <span style={S.bigLabel}>Monthly payment</span>
            <span style={S.bigValue}>{fmtUSD(result.payment, { cents: true })}</span>
            <span style={S.bigSub}>
              {fmtUSD(input.balance)} at {fmtPct(input.ratePct)} over {result.months} months
            </span>
          </div>
          <div style={S.statRow}>
            <Stat label="Total interest" value={fmtUSD(result.totalInterest, { cents: true })} />
            <Stat label="Total paid" value={fmtUSD(result.totalPaid, { cents: true })} />
          </div>
          <div style={S.statRow}>
            <Stat label="Payoff in" value={finite ? fmtMonths(months) : "Never"} />
            <Stat label="Payoff date" value={now && finite ? monthYear(payoffDate(now, months)) : "Calculating"} />
          </div>
          {extra && (
            <div style={S.aprBox}>
              <span style={S.aprLabel}>With {fmtUSD(input.extraMonthly)} extra each month</span>
              <span style={S.aprValue}>{fmtUSD(result.interestSaved, { cents: true })} interest saved</span>
              <span style={S.aprNote}>
                Paid off in {fmtMonths(result.extraMonths)} instead of {fmtMonths(result.months)}, {fmtMonths(result.monthsSaved)} sooner, with total interest of {fmtUSD(result.extraTotalInterest, { cents: true })}.
              </span>
            </div>
          )}
          <div style={S.disclaimer}>
            Estimate only. Assumes a fixed rate, equal monthly payments from the first month, no capitalized interest and no fees. An income-driven plan, deferment or forbearance changes your payment, and your servicer decides how an extra payment is applied. Your servicer statement is the final word.
          </div>
        </div>
      </div>

      {result.valid && result.schedule.length > 0 && (
        <details style={{ marginTop: 16 }}>
          <summary style={{ cursor: "pointer", fontWeight: 600, fontSize: "0.9rem" }}>Year-by-year amortization schedule</summary>
          <div style={{ overflowX: "auto", marginTop: 8 }}>
            <table style={{ width: "100%", borderCollapse: "collapse", fontSize: "0.85rem", fontVariantNumeric: "tabular-nums" }}>
              <thead>
                <tr>
                  {["Year", "Interest paid", "Principal paid", "Ending balance"].map((h) => (
                    <th key={h} scope="col" style={{ textAlign: "right", padding: "6px 8px", borderBottom: "1px solid #D8EEE6" }}>{h}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {result.schedule.map((r) => (
                  <tr key={r.year}>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{r.year}</td>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{fmtUSD(r.interest, { cents: true })}</td>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{fmtUSD(r.principal, { cents: true })}</td>
                    <td style={{ textAlign: "right", padding: "5px 8px", borderBottom: "1px solid #EEF4F1" }}>{fmtUSD(r.endBalance, { cents: true })}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <button type="button" onClick={copyCsv} style={{ marginTop: 8, padding: "6px 12px", fontSize: "0.82rem", borderRadius: 8, border: "1px solid #BFE6D7", background: "#fff", cursor: "pointer" }}>
            {copied ? "Copied" : "Copy schedule as CSV"}
          </button>
        </details>
      )}
    </div>
  );
}
