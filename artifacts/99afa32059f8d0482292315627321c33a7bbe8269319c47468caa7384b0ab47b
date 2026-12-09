import { useMemo, useState } from "react";
import { computeNetWorth, type NetWorthInput } from "../lib/net-worth";
import { useDraft } from "./calc-ui";
import { fmtUSD, fmtPct } from "../lib/format";
import ToolPicks, { book } from "./ToolPicks";

// WealthCheck island: a balance sheet that adds up assets and subtracts liabilities, with an
// optional age benchmark from the Federal Reserve SCF (median by age).
// Fully standalone — no external host coupling.

interface Props {
  initialData?: Partial<NetWorthInput> & { liquidFocus?: boolean };
  heading?: string;
  subheading?: string;
}

const DEFAULTS: NetWorthInput = {
  cash: 15000, investments: 40000, retirement: 120000, realEstate: 350000, vehicles: 25000, otherAssets: 0,
  mortgage: 250000, autoLoans: 18000, studentLoans: 22000, creditCards: 6000, otherDebt: 0, age: 40,
};

const PRIMARY = "#0E7C66";
const NEGATIVE = "#C0392B";

const ASSETS = [
  { key: "cash", label: "Cash & savings" },
  { key: "investments", label: "Investments (taxable)" },
  { key: "retirement", label: "Retirement accounts" },
  { key: "realEstate", label: "Real estate (market value)" },
  { key: "vehicles", label: "Vehicles" },
  { key: "otherAssets", label: "Other assets" },
] as const;

const LIABILITIES = [
  { key: "mortgage", label: "Mortgage" },
  { key: "autoLoans", label: "Auto loans" },
  { key: "studentLoans", label: "Student loans" },
  { key: "creditCards", label: "Credit cards" },
  { key: "otherDebt", label: "Other debt" },
] as const;

export default function NetWorthCalculator({ initialData, heading, subheading }: Props) {
  // liquidFocus (liquid net worth page): liquid net worth leads, total net worth moves to the stat row, and a
  // line spells out what counts as liquid. Both figures always stay on screen.
  const { liquidFocus, ...preset } = initialData ?? {};
  const [v, setV] = useState<NetWorthInput>({ ...DEFAULTS, ...preset });
  const r = useMemo(() => computeNetWorth(v), [v]);
  const set = (p: Partial<NetWorthInput>) => setV((s) => ({ ...s, ...p }));
  const positive = (r.netWorth ?? 0) >= 0;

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
          <div style={S.groupTitle}>Assets (what you own)</div>
          <div style={S.gridFields}>
            {ASSETS.map((f) => (
              <Field key={f.key} label={f.label}>
                <Money v={(v[f.key as keyof NetWorthInput] as number) ?? 0} on={(x) => set({ [f.key]: x } as Partial<NetWorthInput>)} />
              </Field>
            ))}
          </div>
          <div style={{ ...S.groupTitle, marginTop: 8 }}>Liabilities (what you owe)</div>
          <div style={S.gridFields}>
            {LIABILITIES.map((f) => (
              <Field key={f.key} label={f.label}>
                <Money v={(v[f.key as keyof NetWorthInput] as number) ?? 0} on={(x) => set({ [f.key]: x } as Partial<NetWorthInput>)} />
              </Field>
            ))}
          </div>
          <Field label="Your age (for the benchmark)">
            <Plain v={v.age ?? 0} on={(x) => set({ age: x })} />
          </Field>
        </div>

        <div style={S.results} className="mw-out">
          {liquidFocus ? (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Liquid net worth</span>
                <span style={{ ...S.bigValue, color: (r.liquidNetWorth ?? 0) >= 0 ? PRIMARY : NEGATIVE }}>{fmtUSD(r.liquidNetWorth)}</span>
                <span style={S.bigSub}>
                  Cash + taxable investments ({fmtUSD(r.liquidAssets)}) minus all debts ({fmtUSD(r.totalLiabilities)}). Retirement accounts, real estate, vehicles and other assets are not counted.
                </span>
              </div>
              {(v.mortgage ?? 0) > 0 && r.liquidAssets != null && r.totalLiabilities != null && (
                <div style={S.exMortgage}>
                  <span style={S.statLabel}>Excluding the mortgage (secured by your home, which isn't counted here)</span>
                  <span style={S.statValue}>{fmtUSD(r.liquidAssets - (r.totalLiabilities - (v.mortgage ?? 0)))}</span>
                  <span style={S.exNote}>The headline subtracts the {fmtUSD(v.mortgage)} mortgage but leaves out the home it's borrowed against, which is why a homeowner's liquid net worth is often negative.</span>
                </div>
              )}
              <div style={S.statRow}>
                <Stat label="Net worth (everything)" value={fmtUSD(r.netWorth)} />
                <Stat label="Debt-to-asset" value={fmtPct(r.debtToAssetPct, 1)} />
              </div>
            </>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Net worth</span>
                <span style={{ ...S.bigValue, color: positive ? PRIMARY : NEGATIVE }}>{fmtUSD(r.netWorth)}</span>
                <span style={S.bigSub}>{fmtUSD(r.totalAssets)} in assets minus {fmtUSD(r.totalLiabilities)} in debt</span>
              </div>
              <div style={S.statRow}>
                <Stat label="Liquid net worth" value={fmtUSD(r.liquidNetWorth)} />
                <Stat label="Debt-to-asset" value={fmtPct(r.debtToAssetPct, 1)} />
              </div>
              <p style={S.statNote} data-testid="net-worth-stat-note">
                Liquid net worth is cash plus investments minus all your debts, so retirement accounts, your home, vehicles and other assets are not counted. Debt-to-asset is your total debts divided by your total assets.
                {(r.netWorth ?? 0) < 0 && " A negative net worth means your debts are larger than what you own today, and it changes as you pay down debt and build assets."}{" "}
                See the <a href="/net-worth/liquid-net-worth-calculator/">liquid net worth calculator</a> for the liquid figure on its own.
              </p>
            </>
          )}

          {r.medianNetWorthForAge != null && (
            <div style={r.aboveMedian ? S.goodNote : S.warnNote}>
              <strong>Age {v.age} ({r.ageBracket}):</strong> the U.S. median net worth in this bracket
              is <strong>{fmtUSD(r.medianNetWorthForAge)}</strong>. You are{" "}
              <strong>{r.aboveMedian ? "above" : "below"}</strong> the median by{" "}
              <strong>{fmtUSD(Math.abs(r.vsMedian ?? 0))}</strong>.
              <div style={S.benchSrc}>Source: Federal Reserve, 2022 Survey of Consumer Finances (median by age of household head).</div>
            </div>
          )}

          {r.assetBreakdown.length > 0 && (
            <div>
              <div style={S.bdTitle}>Assets breakdown</div>
              {r.assetBreakdown.map((b) => (
                <div key={b.key} style={S.bdRow}>
                  <span>{b.label}</span><span style={S.bdAmt}>{fmtUSD(b.amount)} <span style={S.bdPct}>({fmtPct(b.pct, 0)})</span></span>
                </div>
              ))}
            </div>
          )}
          {r.liabilityBreakdown.length > 0 && (
            <div>
              <div style={S.bdTitle}>Liabilities breakdown</div>
              {r.liabilityBreakdown.map((b) => (
                <div key={b.key} style={S.bdRow}>
                  <span>{b.label}</span><span style={S.bdAmt}>{fmtUSD(b.amount)} <span style={S.bdPct}>({fmtPct(b.pct, 0)})</span></span>
                </div>
              ))}
            </div>
          )}
          {r.totalAssets != null && r.totalAssets > 0 && (
            <ToolPicks
              tool="net-worth"
              heading="Further reading on building your net worth"
              picks={(liquidFocus ? (r.liquidNetWorth ?? 0) < 0 : (r.netWorth ?? 0) < 0) || (r.medianNetWorthForAge != null && !r.aboveMedian)
                ? [
                    book("totalMoneyMakeover", "A plan for clearing the debts that pull the number down."),
                    book("millionaireNextDoor", "Research on the habits of households that build net worth."),
                    book("ymoyl", "How spending choices turn into the savings that grow it."),
                  ]
                : [
                    book("millionaireNextDoor", "Research on households like yours and how they kept building."),
                    book("bogleheads", "Putting the liquid money to work for the long term."),
                    book("littleBook", "The low-cost index approach in one short read."),
                  ]}
            />
          )}
        </div>
      </div>
    </div>
  );
}

function Field({ label, children }: { label: string; children: React.ReactNode }) {
  return <label style={S.field}><span style={S.label}>{label}</span>{children}</label>;
}
function Money({ v, on }: { v: number; on: (n: number) => void }) {
  const d = useDraft(v, on, (v) => v.toLocaleString("en-US"));
  return (
    <div style={S.suffixWrap}>
      <span style={S.prefix}>$</span>
      <input style={{ ...S.input, paddingLeft: 22 }} inputMode="numeric"
        value={d.text} placeholder="0"
        onChange={(e) => d.onChange(e.target.value)} onBlur={d.onBlur} />
    </div>
  );
}
function Plain({ v, on }: { v: number; on: (n: number) => void }) {
  const d = useDraft(v, on);
  return <input style={S.input} inputMode="numeric" value={d.text} placeholder="0" onChange={(e) => d.onChange(e.target.value)} onBlur={d.onBlur} />;
}
function Stat({ label, value }: { label: string; value: string }) {
  return <div style={S.stat}><span style={S.statLabel}>{label}</span><span style={S.statValue}>{value}</span></div>;
}

const S: Record<string, React.CSSProperties> = {
  wrap: { fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif", color: "#1A1A1A" },
  head: { marginBottom: 16 },
  heading: { fontSize: "1.2rem", fontWeight: 700 },
  subheading: { fontSize: "0.95rem", color: "#555", marginTop: 2 },
  grid: { display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(260px, 1fr))", gap: 24 },
  inputs: { display: "flex", flexDirection: "column", gap: 10 },
  groupTitle: { fontSize: "0.78rem", fontWeight: 700, color: "#2A6A58", textTransform: "uppercase", letterSpacing: "0.04em" },
  gridFields: { display: "grid", gridTemplateColumns: "1fr 1fr", gap: 10 },
  field: { display: "flex", flexDirection: "column", gap: 5 },
  label: { fontSize: "0.8rem", fontWeight: 600, color: "#444" },
  input: { width: "100%", padding: "9px 12px", fontSize: "1rem", border: "1px solid #D0DAD6", borderRadius: 8, background: "#fff", boxSizing: "border-box", color: "#1A1A1A" },
  suffixWrap: { position: "relative", display: "flex", alignItems: "center" },
  prefix: { position: "absolute", left: 11, color: "#888", fontSize: "0.95rem", pointerEvents: "none" },
  results: { background: "linear-gradient(180deg,#F4FAF8 0%,#FFFFFF 100%)", border: "1px solid #D8EEE6", borderRadius: 14, padding: 18, display: "flex", flexDirection: "column", gap: 12, alignSelf: "start" },
  bigStat: { display: "flex", flexDirection: "column", gap: 2, paddingBottom: 10, borderBottom: "1px solid #E6F0EC" },
  bigLabel: { fontSize: "0.8rem", fontWeight: 600, color: "#2A6A58", textTransform: "uppercase", letterSpacing: "0.04em" },
  bigValue: { fontSize: "2rem", fontWeight: 800, letterSpacing: "-0.02em" },
  bigSub: { fontSize: "0.82rem", color: "#777" },
  statRow: { display: "grid", gridTemplateColumns: "1fr 1fr", gap: 12 },
  stat: { display: "flex", flexDirection: "column", gap: 1 },
  statLabel: { fontSize: "0.78rem", color: "#666" },
  statValue: { fontSize: "1.12rem", fontWeight: 700, fontVariantNumeric: "tabular-nums" },
  goodNote: { fontSize: "0.88rem", color: "#1f5d3f", background: "#E8F6EF", border: "1px solid #C5E6D6", borderRadius: 8, padding: "10px 12px", lineHeight: 1.5 },
  warnNote: { fontSize: "0.88rem", color: "#7a5b1e", background: "#FBF4E4", border: "1px solid #F0DEB4", borderRadius: 8, padding: "10px 12px", lineHeight: 1.5 },
  exMortgage: { display: "flex", flexDirection: "column", gap: 2, padding: "8px 10px", background: "#F1F8F5", border: "1px solid #DCECE6", borderRadius: 8 },
  statNote: { fontSize: "0.82rem", color: "#555", lineHeight: 1.5, margin: 0 },
  exNote: { fontSize: "0.76rem", color: "#666", marginTop: 2 },
  benchSrc: { fontSize: "0.74rem", color: "#888", marginTop: 6 },
  bdTitle: { fontSize: "0.78rem", fontWeight: 700, color: "#2A6A58", textTransform: "uppercase", letterSpacing: "0.04em", marginBottom: 6 },
  bdRow: { display: "flex", justifyContent: "space-between", fontSize: "0.88rem", padding: "4px 0", borderBottom: "1px dashed #EAEFED" },
  bdAmt: { fontVariantNumeric: "tabular-nums", fontWeight: 600 },
  bdPct: { color: "#888", fontWeight: 400 },
};
