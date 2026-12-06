import { useMemo, useState } from "react";
import { computePaymentDates, GROUP_LABELS, MIN_YEAR, MAX_YEAR, type PaymentGroup, type PaymentInput } from "../lib/ss-payment-dates";
import { NumInput, Field, S } from "./calc-ui";

// Social Security payment date island (keyword-gap pass 2026-12-06). Logic and sources: src/lib/ss-payment-dates.ts.

interface Props {
  initialData?: Partial<PaymentInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: PaymentInput = { group: "wednesday", birthDay: 15, year: 2027 };

const fmtLong = (isoDate: string) => {
  const [y, m, d] = isoDate.split("-").map(Number);
  const dt = new Date(Date.UTC(y, m - 1, d));
  return dt.toLocaleDateString("en-US", { weekday: "short", month: "short", day: "numeric", year: "numeric", timeZone: "UTC" });
};

const T: Record<string, React.CSSProperties> = {
  tableWrap: { border: "1px solid #E0EBE7", borderRadius: 8, background: "#fff", overflow: "auto" },
  table: { width: "100%", borderCollapse: "collapse", fontSize: "0.85rem", fontVariantNumeric: "tabular-nums" },
  th: { background: "#F4FAF8", textAlign: "left", padding: "6px 8px", fontWeight: 600, color: "#2A6A58", borderBottom: "1px solid #D8EEE6" },
  td: { padding: "6px 8px", borderBottom: "1px solid #F0F4F2" },
  moved: { background: "#FBF4E4" },
};

export default function SocialSecurityPaymentDateCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<PaymentInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computePaymentDates(v), [v]);
  const set = (p: Partial<PaymentInput>) => setV((s) => ({ ...s, ...p }));
  const years: number[] = [];
  for (let y = MIN_YEAR; y <= MAX_YEAR; y++) years.push(y);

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
          <Field label="Which payment do you receive?">
            <select style={S.input} value={v.group} onChange={(e) => set({ group: e.target.value as PaymentGroup })} aria-label="Payment group">
              {(Object.keys(GROUP_LABELS) as PaymentGroup[]).map((g) => (
                <option key={g} value={g}>{GROUP_LABELS[g]}</option>
              ))}
            </select>
          </Field>
          {v.group === "wednesday" && (
            <Field label="Day of the month the worker was born (1 to 31)">
              <NumInput value={v.birthDay} onChange={(x) => set({ birthDay: Math.round(x) })} />
            </Field>
          )}
          <Field label="Year">
            <select style={S.input} value={v.year} onChange={(e) => set({ year: Number(e.target.value) })} aria-label="Year">
              {years.map((y) => <option key={y} value={y}>{y}</option>)}
            </select>
          </Field>
          <p style={S.hint}>
            For benefits paid on a worker's record, use the worker's birth day, not your own. The sample entries are placeholders. Your award letter and your my Social Security account show the day SSA assigned to you.
          </p>
        </div>

        <div style={S.results} aria-live="polite">
          {r == null ? (
            <div style={S.bigStat}>
              <span style={S.bigLabel}>Check your entries</span>
              <span style={S.bigSub}>Enter a birth day from 1 to 31 for the Wednesday schedule and pick a year from {MIN_YEAR} to {MAX_YEAR}.</span>
            </div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>{r.group === "wednesday" ? `Paid on the ${r.wednesdayOrdinal === 2 ? "second" : r.wednesdayOrdinal === 3 ? "third" : "fourth"} Wednesday` : r.group === "third" ? "Paid on the 3rd of the month" : "Paid on the 1st of the month"}</span>
                <span style={{ ...S.bigValue, fontSize: "1.4rem" }}>{fmtLong(r.rows[0].isoDate)}</span>
                <span style={S.bigSub}>Payment date for January {r.year}</span>
              </div>
              <div style={T.tableWrap} tabIndex={0} aria-label={`Payment dates for ${r.year}`}>
                <table style={T.table}>
                  <caption style={{ position: "absolute", left: -9999 }}>Payment dates for {r.year}</caption>
                  <thead>
                    <tr>
                      <th style={T.th} scope="col">Month</th>
                      <th style={T.th} scope="col">Payment date</th>
                      <th style={T.th} scope="col">Note</th>
                    </tr>
                  </thead>
                  <tbody>
                    {r.rows.map((row) => (
                      <tr key={row.month} style={row.shifted ? T.moved : undefined}>
                        <td style={T.td}>{row.monthName}</td>
                        <td style={T.td}>{fmtLong(row.isoDate)}</td>
                        <td style={T.td}>{row.shifted ? `Moved earlier from ${fmtLong(row.scheduledIso)} (${row.shiftReason === "weekend" ? "weekend" : row.shiftReason})` : ""}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
              <div style={S.disclaimer}>
                Dates follow 20 CFR 404.1807 and 20 CFR 416.502 with Federal holidays from 5 U.S.C. 6103. Social Security's own published schedule controls if it differs. This tool does not show benefit amounts or eligibility.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
