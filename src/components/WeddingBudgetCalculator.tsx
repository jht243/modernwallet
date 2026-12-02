import { useMemo, useState } from "react";
import { computeWedding, DEFAULT_CATEGORIES, type WeddingCategory, type WeddingInput } from "../lib/wedding-budget";
import { fmtUSD, fmtNum } from "../lib/format";
import { Field, MoneyInput, NumInput, Stat, S } from "./calc-ui";

// Wedding budget island. The reader enters a total, guest count, months to the wedding and any savings
// so far, then edits the category weights. Bars show each category's share and rescale as weights move
// (no animation, so reduced-motion readers see the same static bars). The starting weights are planning
// placeholders, not industry averages.

interface Props {
  initialData?: Partial<WeddingInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: WeddingInput = { total: 30000, guests: 100, monthsToWedding: 12, alreadySaved: 0, categories: DEFAULT_CATEGORIES };

export default function WeddingBudgetCalculator({ initialData, heading, subheading }: Props) {
  const [input, setInput] = useState<WeddingInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computeWedding(input), [input]);
  const set = (p: Partial<WeddingInput>) => setInput((s) => ({ ...s, ...p }));
  const setCat = (idx: number, p: Partial<WeddingCategory>) =>
    set({ categories: input.categories.map((c, j) => (j === idx ? { ...c, ...p } : c)) });
  const maxAmt = Math.max(...r.lines.map((l) => l.amount), 1);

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
          <Field label="Total wedding budget"><MoneyInput value={input.total} onChange={(v) => set({ total: v })} /></Field>
          <div style={S.twoCol}>
            <Field label="Guests"><NumInput value={input.guests} onChange={(v) => set({ guests: Math.floor(v) })} /></Field>
            <Field label="Months until the wedding"><NumInput value={input.monthsToWedding} onChange={(v) => set({ monthsToWedding: Math.floor(v) })} /></Field>
          </div>
          <Field label="Already saved for the wedding"><MoneyInput value={input.alreadySaved} onChange={(v) => set({ alreadySaved: v })} /></Field>
          <div style={S.label}>Category weights (edit any of them)</div>
          {input.categories.map((c, i) => (
            <div key={i} style={{ display: "grid", gridTemplateColumns: "1fr 70px", gap: 8, alignItems: "end" }}>
              <label style={S.field}>
                <span style={{ ...S.label, fontWeight: 500 }}>{c.name}{c.perGuest ? " (grows with guests)" : ""}</span>
              </label>
              <NumInput value={c.weight} onChange={(v) => setCat(i, { weight: v })} />
            </div>
          ))}
          <p style={S.hint}>
            The starting weights are planning placeholders, not industry averages. They add up to {fmtNum(r.weightSum, 0)}
            {r.normalized ? ", so each line is scaled to a share of 100%." : "."} Change them to match the quotes you have.
          </p>
        </div>

        <div style={S.results}>
          <div style={S.bigStat} aria-live="polite">
            <span style={S.bigLabel}>Cost per guest</span>
            <span style={S.bigValue}>{input.guests > 0 ? fmtUSD(r.perGuestCost) : "Enter guests"}</span>
            <span style={S.bigSub}>{fmtUSD(input.total)} across {fmtNum(input.guests)} guests</span>
          </div>
          <div style={S.statRow}>
            <Stat label="Still to save" value={fmtUSD(r.stillToSave)} />
            <Stat label="Save per month" value={r.monthlySavings == null ? "Set a month count" : fmtUSD(r.monthlySavings)} />
          </div>
          <div>
            {r.lines.map((l) => (
              <div key={l.name} style={{ marginTop: 6 }}>
                <div style={{ fontSize: "0.78rem", color: "#555", display: "flex", justifyContent: "space-between", gap: 8 }}>
                  <span>{l.name} ({(l.pct * 100).toFixed(1)}%)</span>
                  <span>{fmtUSD(l.amount)}</span>
                </div>
                <div role="img" aria-label={`${l.name}: ${fmtUSD(l.amount)}, ${(l.pct * 100).toFixed(1)} percent`} style={{ height: 10, background: "#EEF3F1", borderRadius: 5, overflow: "hidden" }}>
                  <div style={{ width: `${(l.amount / maxAmt) * 100}%`, height: "100%", background: l.perGuest ? "#C2410C" : "#0E7C66" }} />
                </div>
              </div>
            ))}
            <div style={{ fontSize: "0.72rem", color: "#777", marginTop: 6 }}>Orange bars grow or shrink with guest count; green bars stay the same.</div>
          </div>
          {r.guestCut.guests > 0 && input.guests > 0 && (
            <div style={{ ...S.aprBox, ...S.aprOk }}>
              <span style={S.aprLabel}>If you cut guests by 20%</span>
              <span style={S.aprNote}>
                {fmtNum(r.guestCut.guests)} guests lowers the total to {fmtUSD(r.guestCut.total)}, a saving of {fmtUSD(r.guestCut.savings)}, because only the orange
                categories shrink. Cost per guest becomes {fmtUSD(r.guestCut.perGuestCost)}.
              </span>
            </div>
          )}
          {r.warnings.map((w) => (
            <div key={w} style={{ ...S.aprBox, ...S.aprWarn }}><span style={S.aprNote}>{w}</span></div>
          ))}
          <div style={S.disclaimer}>
            Planning estimate from the numbers you enter. It does not know vendor prices in your area, taxes, tips or fees, and the starting weights are not averages.
          </div>
        </div>
      </div>
    </div>
  );
}
