import { useMemo, useState } from "react";
import { computePmi, paymentMonthLabel, type PmiInput } from "../lib/pmi";
import { fmtUSD, fmtMonths } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";
import CopyResultButton from "./CopyResultButton";

// PMI calculator island (mindmap pass 2026-12-16). Monthly PMI on a conventional loan, the month you can ask to cancel (balance
// scheduled at 80% of original value), the month PMI ends automatically (balance scheduled at 78%, ORIGINAL schedule), and the midpoint
// backstop. Extra payments can only move the early-request month, and only if the servicer grants it. Engine: src/lib/pmi.ts (CFPB rules).

interface Props {
  initialData?: Partial<PmiInput & { firstPayment: string }>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: PmiInput & { firstPayment: string } = {
  price: 425000,
  down: 60000,
  ratePct: 6.75,
  termYears: 30,
  pmiRatePct: 0.6,
  extraMonthly: 0,
  firstPayment: "2027-01",
};

export default function PmiCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState({ ...DEFAULTS, ...initialData });
  const set = (patch: Partial<typeof v>) => setV((s) => ({ ...s, ...patch }));
  const r = useMemo(() => computePmi(v), [v]);
  const hasExtra = v.extraMonthly > 0;
  const date = (m: number | null) => paymentMonthLabel(v.firstPayment, m);

  const summary = r.valid && r.pmiApplies
    ? `PMI estimate: ${fmtUSD(r.monthlyPmi, { cents: true })} a month on a ${fmtUSD(r.loan)} loan (${r.ltvPct}% loan-to-value). You can ask to cancel after ${r.requestMonthScheduled} payments; PMI ends automatically after ${r.lastPmiMonth} payments. Total PMI paid: ${fmtUSD(r.totalIfRequestScheduled)} if you cancel on request, ${fmtUSD(r.totalAutomatic)} if it ends automatically. Estimate only (themodernwallet.com).`
    : "";

  return (
    <div style={S.wrap} data-tool="pmi-calculator">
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
            <Field label="Down payment"><MoneyInput value={v.down} onChange={(x) => set({ down: x })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Loan interest rate"><PctInput value={v.ratePct} onChange={(x) => set({ ratePct: x })} label="Loan interest rate" /></Field>
            <Field label="Loan term (years)"><NumInput value={v.termYears} onChange={(x) => set({ termYears: x })} /></Field>
          </div>
          <div style={S.twoCol}>
            <Field label="Annual PMI rate"><PctInput value={v.pmiRatePct} onChange={(x) => set({ pmiRatePct: x })} label="Annual PMI rate" /></Field>
            <Field label="Extra principal each month"><MoneyInput value={v.extraMonthly} onChange={(x) => set({ extraMonthly: x })} /></Field>
          </div>
          <Field label="First payment month">
            <input style={S.input} type="month" value={v.firstPayment} onChange={(e) => set({ firstPayment: e.target.value })} />
          </Field>
          <p style={S.hint}>
            The default PMI rate of 0.6% a year of the loan is an assumption. Your rate depends on your lender, credit score and loan-to-value, and a range of 0.3% to 1.5% is common. Your loan estimate and PMI disclosure show the real figure.
          </p>
        </div>

        <div style={S.results} aria-live="polite">
          {!r.valid ? (
            <p style={S.hint}>Enter a home price, a down payment smaller than the price, a rate and a term to see your PMI.</p>
          ) : !r.pmiApplies ? (
            <div style={{ ...S.aprBox, ...S.aprOk }}>
              <span style={S.aprLabel}>No PMI on this loan</span>
              <span style={S.aprValue}>{r.ltvPct}% loan-to-value</span>
              <span style={S.aprNote}>A conventional loan at 80% loan-to-value or lower does not need PMI. With 20% down on {fmtUSD(v.price)} the loan is {fmtUSD(r.loan)}.</span>
            </div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Monthly PMI</span>
                <span style={S.bigValue}>{fmtUSD(r.monthlyPmi, { cents: true })}</span>
                <span style={S.bigSub}>{r.ltvPct}% loan-to-value on a {fmtUSD(r.loan)} loan, so PMI applies. Principal and interest are {fmtUSD(r.monthlyPI, { cents: true })} a month.</span>
              </div>
              <div style={S.statRow}>
                <Stat label="You can ask to cancel after" value={`${fmtMonths(r.requestMonthScheduled)}${date(r.requestMonthScheduled) ? ` (${date(r.requestMonthScheduled)})` : ""}`} />
                <Stat label="PMI ends automatically after" value={`${fmtMonths(r.lastPmiMonth)}${date(r.lastPmiMonth) ? ` (${date(r.lastPmiMonth)})` : ""}`} />
              </div>
              <div style={S.statRow}>
                <Stat label="Total PMI if you cancel on request" value={fmtUSD(r.totalIfRequestScheduled)} />
                <Stat label="Total PMI if it ends automatically" value={fmtUSD(r.totalAutomatic)} />
              </div>
              <p style={S.hint}>
                Cancel on request when the scheduled balance reaches {fmtUSD(r.balance80)} (80% of {fmtUSD(v.price)}). Automatic end when the scheduled balance reaches {fmtUSD(r.balance78)} (78%). PMI also ends the month after the halfway point of the loan, payment {r.midpointMonth}.
              </p>
              {hasExtra && r.requestMonthWithExtra != null && (
                <div style={{ ...S.aprBox, ...S.aprWarn }}>
                  <span style={S.aprLabel}>With {fmtUSD(v.extraMonthly)} extra a month</span>
                  <span style={{ ...S.aprValue, fontSize: "1.2rem" }}>You could ask to cancel after {fmtMonths(r.requestMonthWithExtra)}</span>
                  <span style={S.aprNote}>
                    That early request saves {fmtUSD(r.savedIfEarlyRequest)} of PMI only if your servicer grants it. It needs a written request, a good payment history, no second mortgage and proof the home has not lost value. The automatic end stays at payment {r.lastPmiMonth}, because the law uses the original schedule.
                  </span>
                </div>
              )}
              <div aria-label="Loan balance against the 80% and 78% lines" role="img" style={{ marginTop: 4 }}>
                <BalanceBars r={r} price={v.price} />
              </div>
              <CopyResultButton text={summary} />
            </>
          )}
          <div style={S.disclaimer}>
            Estimate for a conventional loan on a single-family primary home. FHA, VA and lender-paid mortgage insurance follow other rules. The original value is the lower of the price or the appraised value at purchase. Your servicer's PMI disclosure form states your actual dates. Source: <a href="https://www.consumerfinance.gov/ask-cfpb/when-can-i-remove-private-mortgage-insurance-pmi-from-my-loan-en-202/" target="_blank" rel="noopener noreferrer">CFPB, When can I remove PMI?</a>
          </div>
        </div>
      </div>
    </div>
  );
}

function BalanceBars({ r, price }: { r: ReturnType<typeof computePmi>; price: number }) {
  const rows = r.points.slice(0, 12);
  if (rows.length === 0) return null;
  const max = Math.max(...rows.map((p) => p.scheduled), r.loan) || 1;
  const line80 = (r.balance80 / max) * 100;
  const line78 = (r.balance78 / max) * 100;
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: 4 }}>
      <div style={{ fontSize: "0.75rem", color: "#666" }}>Scheduled balance every six payments. The marks show 80% and 78% of {fmtUSD(price)}.</div>
      {rows.map((p) => (
        <div key={p.month} style={{ display: "grid", gridTemplateColumns: "56px 1fr 76px", alignItems: "center", gap: 6, fontSize: "0.72rem", fontVariantNumeric: "tabular-nums" }}>
          <span>Pmt {p.month}</span>
          <div style={{ position: "relative", height: 10, background: "#EEF4F1", borderRadius: 5 }}>
            <div style={{ width: `${Math.min(100, (p.scheduled / max) * 100)}%`, height: "100%", background: p.scheduled <= r.balance78 ? "#0E7C66" : p.scheduled <= r.balance80 ? "#5BAE98" : "#9DB8B0", borderRadius: 5 }} />
            <div style={{ position: "absolute", top: -2, bottom: -2, left: `${line80}%`, width: 2, background: "#C77A00" }} />
            <div style={{ position: "absolute", top: -2, bottom: -2, left: `${line78}%`, width: 2, background: "#B3261E" }} />
          </div>
          <span style={{ textAlign: "right" }}>{fmtUSD(p.scheduled)}</span>
        </div>
      ))}
    </div>
  );
}
