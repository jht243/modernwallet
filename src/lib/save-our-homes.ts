// Florida Save Our Homes (SOH) assessment-cap projection and portability engine, standalone (tool-usage pass 2026-12-09).
//
// Sources (captured 2026-12-09, saved under reports/mindmap-pass/2026-12-09-tool-usage/research/sources/):
//  - Fla. Stat. 193.155 (2026 Florida Statutes), http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0193/Sections/0193.155.html
//      (1)  annual change in assessed value may not exceed the LOWER of 3% of the prior-year assessed value or the percentage
//           change in the CPI-U (U.S. city average) for the preceding calendar year as initially reported by the BLS.
//      (2)  if the capped assessed value exceeds just value, assessed value is lowered to just value.
//      (3)  change of ownership resets the assessment to just value as of Jan 1 of the following year (listed exceptions not modeled).
//      (4)  improvements are assessed at just value (not modeled).
//      (8)  portability: a person with a homestead exemption as of Jan 1 of any of the 3 immediately preceding years who
//           establishes a new homestead gets the new home assessed below just value:
//           (a) new just >= prior just: new assessed = new just - min($500,000, prior just - prior assessed)
//           (b) new just <  prior just: new assessed = new just / prior just x prior assessed, but the difference between new
//               just and new assessed is never more than $500,000.
//      History note on the page: amended by ch. 2026-239; the amendments first apply to the 2027 ad valorem tax roll.
//  - Florida Department of Revenue "Save Our Homes" table (Revised January 2026), https://floridarevenue.com/property/Documents/SaveOurHomes.pdf:
//      2026 cap 2.7% (CPI change 2.7%), 2025 2.9%, 2024 3.0% (CPI 3.4%), 2023 3.0%, 2022 3.0%, 2021 1.4%, 2020 2.3%.
//
// Not modeled: calamity/improvement rules, joint-owner and spouse-designation rules in 193.155(8)(c)-(f), exemptions, the
// non-homestead 10% cap, millage changes. The tool follows the cap rate the reader enters; it never forecasts the CPI.

/** Statutory ceiling on yearly growth of a homestead assessment (193.155(1)(a)). */
export const SOH_CAP_CEILING_PCT = 3;
/** Last published cap (Florida DOR table, 2026 row). Used only as an example assumption, never as the 2027 cap. */
export const SOH_CAP_2026_PCT = 2.7;
/** Portability limit on the reduction from just value (193.155(8)(a) and (b)). */
export const PORTABILITY_LIMIT = 500_000;
/** Projection length limits. */
export const MAX_YEARS = 30;

export interface SohInput {
  /** This year's assessed value (the capped value on the tax notice). */
  assessedValue: number;
  /** This year's just (market) value from the tax notice. */
  justValue: number;
  /** Assumed yearly growth of just value, percent. May be negative. */
  justGrowthPct: number;
  /** Assumed yearly cap, percent. Bounded 0 to 3 (the statute sets only the 3% ceiling). */
  capPct: number;
  /** Years to project, 1 to 30. */
  years: number;
  /** Total millage on the TRIM notice, mills (dollars per $1,000 of taxable value). */
  mills: number;
  /** Just value of the new homestead on Jan 1 if you move; 0 or blank means no move. */
  newJustValue: number;
}

export interface SohYear {
  year: number;
  just: number;
  assessed: number;
  gap: number;
  taxSaved: number;
}

export interface SohMove {
  /** Prior homestead values at Jan 1 of the abandonment year (the last projected year). */
  priorJust: number;
  priorAssessed: number;
  newJust: number;
  newAssessed: number;
  /** newJust - newAssessed: the part of the gap carried to the new home. */
  carried: number;
  direction: "up" | "down" | "same";
  /** True when the $500,000 limit reduced the carried amount. */
  limitBinds: boolean;
  yearlyTaxSaved: number;
}

export interface SohResult {
  rows: SohYear[];
  capUsed: number;
  capClamped: boolean;
  growthClamped: boolean;
  /** Entered assessed value was above just value, so the tool started from just value (193.155(2)). */
  assessedLoweredToJust: boolean;
  finalYear: SohYear;
  /** Tax saved by the cap in years 1 to N added together. */
  cumulativeTaxSaved: number;
  /** First year (1 to N) in which assessed value equals just value, or null. */
  catchUpYear: number | null;
  move: SohMove | null;
}

export const SOH_DEFAULTS: SohInput = {
  assessedValue: 250_000,
  justValue: 400_000,
  justGrowthPct: 6,
  capPct: SOH_CAP_2026_PCT,
  years: 5,
  mills: 17,
  newJustValue: 0,
};

const r2 = (n: number) => Math.round(n * 100) / 100;
const fin = (n: unknown, d = 0) => (typeof n === "number" && Number.isFinite(n) ? n : d);

/** Portability assessed value for a new homestead (Fla. Stat. 193.155(8)(a)-(b)). */
export function portableAssessedValue(priorJust: number, priorAssessed: number, newJust: number): { newAssessed: number; limitBinds: boolean; direction: "up" | "down" | "same" } {
  if (newJust >= priorJust) {
    const diff = Math.max(0, priorJust - priorAssessed);
    const reduction = Math.min(PORTABILITY_LIMIT, diff);
    return { newAssessed: newJust - reduction, limitBinds: diff > PORTABILITY_LIMIT, direction: newJust === priorJust ? "same" : "up" };
  }
  const prorated = (newJust / priorJust) * priorAssessed;
  if (newJust - prorated > PORTABILITY_LIMIT) return { newAssessed: newJust - PORTABILITY_LIMIT, limitBinds: true, direction: "down" };
  return { newAssessed: prorated, limitBinds: false, direction: "down" };
}

export function computeSaveOurHomes(input: SohInput): SohResult | null {
  const just0 = fin(input.justValue);
  const assessed0Raw = fin(input.assessedValue);
  if (!(just0 > 0) || !(assessed0Raw > 0)) return null;

  const rawCap = fin(input.capPct, SOH_CAP_2026_PCT);
  const capUsed = Math.min(SOH_CAP_CEILING_PCT, Math.max(0, rawCap));
  const capClamped = capUsed !== rawCap;
  const rawGrowth = fin(input.justGrowthPct);
  const growth = Math.min(30, Math.max(-30, rawGrowth));
  const growthClamped = growth !== rawGrowth;
  const years = Math.min(MAX_YEARS, Math.max(1, Math.round(fin(input.years, 5))));
  const mills = Math.max(0, fin(input.mills));

  const assessedLoweredToJust = assessed0Raw > just0;
  let assessed = Math.min(assessed0Raw, just0);
  let just = just0;
  const rows: SohYear[] = [{ year: 0, just: r2(just), assessed: r2(assessed), gap: r2(just - assessed), taxSaved: r2(((just - assessed) * mills) / 1000) }];
  let catchUpYear: number | null = null;
  let cumulativeTaxSaved = 0;
  for (let y = 1; y <= years; y++) {
    just = just0 * Math.pow(1 + growth / 100, y);
    // 193.155(1): change may not exceed the lower of 3% or CPI (the reader's cap); (2): never above just value.
    assessed = Math.min(assessed * (1 + capUsed / 100), just);
    const gap = just - assessed;
    const taxSaved = (gap * mills) / 1000;
    cumulativeTaxSaved += taxSaved;
    if (catchUpYear == null && gap <= 0.005) catchUpYear = y;
    rows.push({ year: y, just: r2(just), assessed: r2(assessed), gap: r2(gap), taxSaved: r2(taxSaved) });
  }
  const finalYear = rows[rows.length - 1];

  let move: SohMove | null = null;
  const newJust = fin(input.newJustValue);
  if (newJust > 0 && finalYear.just > 0) {
    const p = portableAssessedValue(finalYear.just, finalYear.assessed, newJust);
    const carried = newJust - p.newAssessed;
    move = {
      priorJust: finalYear.just,
      priorAssessed: finalYear.assessed,
      newJust: r2(newJust),
      newAssessed: r2(p.newAssessed),
      carried: r2(carried),
      direction: p.direction,
      limitBinds: p.limitBinds,
      yearlyTaxSaved: r2((carried * mills) / 1000),
    };
  }

  return { rows, capUsed, capClamped, growthClamped, assessedLoweredToJust, finalYear, cumulativeTaxSaved: r2(cumulativeTaxSaved), catchUpYear, move };
}
