import { useMemo, useState } from "react";
import { computeSaveOurHomes, SOH_CAP_2026_PCT, SOH_CAP_CEILING_PCT, SOH_DEFAULTS, type SohInput } from "../lib/save-our-homes";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, PctInput, Stat, S } from "./calc-ui";

// Save Our Homes cap island (tool-usage pass 2026-12-09). Statute, DOR table and the portability formula live in src/lib/save-our-homes.ts.

interface Props {
  initialData?: Partial<SohInput>;
  heading?: string;
  subheading?: string;
}

type CapChoice = "dor" | "max" | "custom";
const selectStyle = { width: "100%", padding: "10px 12px", fontSize: 16, borderRadius: 8, border: "1px solid #cbd5d1" } as const;
const barTrack = { background: "#E8F0ED", borderRadius: 6, height: 14, overflow: "hidden" } as const;
const th: React.CSSProperties = { textAlign: "right", padding: "6px 8px", fontSize: "0.78rem", color: "#555", borderBottom: "1px solid #D8EEE6", whiteSpace: "nowrap" };
const td: React.CSSProperties = { textAlign: "right", padding: "6px 8px", fontSize: "0.86rem", fontVariantNumeric: "tabular-nums", borderBottom: "1px solid #EEF4F1", whiteSpace: "nowrap" };
const LOCAL_OFFICIALS = "https://floridarevenue.com/property/Pages/LocalOfficials.aspx";

export default function SaveOurHomesCalculator({ initialData, heading, subheading }: Props) {
  const [v, setV] = useState<SohInput>({ ...SOH_DEFAULTS, ...initialData });
  const [capChoice, setCapChoice] = useState<CapChoice>("dor");
  const r = useMemo(() => computeSaveOurHomes(v), [v]);
  const set = (p: Partial<SohInput>) => setV((s) => ({ ...s, ...p }));
  const onCapChoice = (c: CapChoice) => {
    setCapChoice(c);
    if (c === "dor") set({ capPct: SOH_CAP_2026_PCT });
    if (c === "max") set({ capPct: SOH_CAP_CEILING_PCT });
  };

  const f = r?.finalYear;
  const max = f ? Math.max(1, f.just, f.assessed) : 1;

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
          <Field label="Assessed value this year (the capped value on your tax notice)"><MoneyInput value={v.assessedValue} onChange={(x) => set({ assessedValue: x })} /></Field>
          <Field label="Just (market) value this year, from the same notice"><MoneyInput value={v.justValue} onChange={(x) => set({ justValue: x })} /></Field>
          <Field label="Assumed yearly growth in just value"><PctInput value={v.justGrowthPct} onChange={(x) => set({ justGrowthPct: x })} label="Yearly growth in just value" /></Field>
          <Field label="Yearly cap on assessed value">
            <select value={capChoice} onChange={(e) => onCapChoice(e.target.value as CapChoice)} style={selectStyle} aria-label="Yearly cap on assessed value">
              <option value="dor">2.7% (the 2026 cap in the Florida DOR table)</option>
              <option value="max">3.0% (the statutory maximum)</option>
              <option value="custom">Custom cap (0% to 3%)</option>
            </select>
          </Field>
          {capChoice === "custom" && (
            <Field label="Custom yearly cap (the statute allows no more than 3%)"><PctInput value={v.capPct} onChange={(x) => set({ capPct: x })} label="Custom yearly cap" /></Field>
          )}
          <p style={S.hint}>
            The cap is the lower of 3% or the prior calendar year's change in the Consumer Price Index (CPI). The 2027 cap is not known until that CPI figure is reported, so 2.7% is an example, not a forecast.
          </p>
          <Field label="Years to project (1 to 30)"><NumInput value={v.years} onChange={(x) => set({ years: x })} /></Field>
          <Field label="Total millage from your tax notice (mills, school levies included)"><NumInput value={v.mills} onChange={(x) => set({ mills: x })} /></Field>
          <Field label="If you move: just value of the new home (0 means not moving)"><MoneyInput value={v.newJustValue} onChange={(x) => set({ newJustValue: x })} /></Field>
        </div>

        <div style={S.results} className="mw-out" aria-live="polite">
          {r == null || !f ? (
            <div style={S.bigStat}><span style={S.bigLabel}>Enter an assessed value and a just value above $0</span></div>
          ) : (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Tax the cap saves in year {f.year}</span>
                <span style={S.bigValue} data-testid="soh-tax-saved">{fmtUSD(f.taxSaved)}</span>
                <span style={S.bigSub}>assessed {fmtUSD(f.assessed)} against just value {fmtUSD(f.just)}, at {v.mills} mills</span>
              </div>
              <div style={S.statRow}>
                <Stat label={`Assessed value, year ${f.year}`} value={fmtUSD(f.assessed)} />
                <Stat label={`Just value, year ${f.year}`} value={fmtUSD(f.just)} />
              </div>
              <div style={S.statRow}>
                <Stat label="Gap the cap holds back" value={fmtUSD(f.gap)} />
                <Stat label={`Tax saved over years 1 to ${f.year}`} value={fmtUSD(r.cumulativeTaxSaved)} />
              </div>
              <div role="img" aria-label={`Year ${f.year}: assessed value ${fmtUSD(f.assessed)}, just value ${fmtUSD(f.just)}`}>
                <div style={{ fontSize: 13, display: "flex", justifyContent: "space-between", gap: 8 }}><span>Assessed value</span><strong>{fmtUSD(f.assessed)}</strong></div>
                <div style={barTrack}><div style={{ width: `${(f.assessed / max) * 100}%`, height: "100%", background: "#0E7C66" }} /></div>
                <div style={{ fontSize: 13, display: "flex", justifyContent: "space-between", gap: 8, marginTop: 8 }}><span>Just value</span><strong>{fmtUSD(f.just)}</strong></div>
                <div style={barTrack}><div style={{ width: `${(f.just / max) * 100}%`, height: "100%", background: "#7A8F89" }} /></div>
              </div>

              {r.capClamped && (
                <div style={{ ...S.aprBox, ...S.aprWarn }}><span style={S.aprNote}>The statute allows at most a 3% yearly increase and no negative cap, so the calculator used {r.capUsed}%.</span></div>
              )}
              {r.growthClamped && (
                <div style={{ ...S.aprBox, ...S.aprWarn }}><span style={S.aprNote}>Yearly just-value growth is limited to between -30% and 30% in this projection.</span></div>
              )}
              {r.assessedLoweredToJust && (
                <div style={{ ...S.aprBox, ...S.aprWarn }}><span style={S.aprNote}>Assessed value cannot be above just value, so the projection starts from the just value (Fla. Stat. 193.155(2)).</span></div>
              )}
              {r.catchUpYear != null && (
                <div style={{ ...S.aprBox, ...S.aprWarn }}>
                  <span style={S.aprNote}>In year {r.catchUpYear} the capped value reaches just value, so the cap saves nothing from then on unless just value rises faster than the cap again.</span>
                </div>
              )}

              <div style={{ overflowX: "auto" }} tabIndex={0} role="region" aria-label="Year-by-year assessed value">
                <table style={{ borderCollapse: "collapse", width: "100%" }} data-testid="soh-table">
                  <thead>
                    <tr><th style={{ ...th, textAlign: "left" }}>Year</th><th style={th}>Just value</th><th style={th}>Assessed value</th><th style={th}>Gap</th><th style={th}>Tax saved</th></tr>
                  </thead>
                  <tbody>
                    {r.rows.map((row) => (
                      <tr key={row.year}>
                        <td style={{ ...td, textAlign: "left" }}>{row.year === 0 ? "Now" : row.year}</td>
                        <td style={td}>{fmtUSD(row.just)}</td>
                        <td style={td}>{fmtUSD(row.assessed)}</td>
                        <td style={td}>{fmtUSD(row.gap)}</td>
                        <td style={td}>{fmtUSD(row.taxSaved)}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>

              {r.move ? (
                <div style={{ ...S.aprBox, ...S.aprOk }} data-testid="soh-move">
                  <span style={S.aprLabel}>If you move to a {fmtUSD(r.move.newJust)} home after year {f.year}</span>
                  <span style={S.aprValue}>{fmtUSD(r.move.newAssessed)}</span>
                  <span style={S.aprNote}>
                    First-year assessed value of the new home if you qualify for portability, instead of {fmtUSD(r.move.newJust)} without it. The new home keeps {fmtUSD(r.move.carried)} of the gap, worth about {fmtUSD(r.move.yearlyTaxSaved)} a year in tax at {v.mills} mills.
                    {r.move.limitBinds && " The $500,000 limit reduced the amount carried."}
                    {r.move.direction === "down" && " A cheaper home carries the gap pro rata."}
                  </span>
                </div>
              ) : (
                <p style={S.hint}>Selling resets the assessment to just value as of the next January 1. Enter a new home's just value to see what portability could carry over.</p>
              )}

              <div style={S.disclaimer}>
                Estimate only, modeled from <a href="http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0193/Sections/0193.155.html" target="_blank" rel="noopener noreferrer">Fla. Stat. 193.155</a> and the <a href="https://floridarevenue.com/property/Documents/SaveOurHomes.pdf" target="_blank" rel="noopener noreferrer">Florida Department of Revenue Save Our Homes table</a>. Portability needs a homestead exemption in any of the 3 immediately preceding years and an application to your <a href={LOCAL_OFFICIALS} target="_blank" rel="noopener noreferrer">county property appraiser</a>. Exemptions, improvements, joint-owner and spouse rules, and changes in millage are not modeled. Not tax advice.
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
