// Property tax engine (keyword-gap pass 2026-12-06, batch 4). Pure arithmetic; no rates or assessment ratios are stored.
// Formula (NY Dept. of Taxation and Finance, https://www.tax.ny.gov/pit/property/learn/proptaxcalc.htm; research/sources/ny-tax-property-calc.txt):
// taxes owed = taxable assessment x rate per thousand, where taxable assessment = assessed value less exemptions. Assessed value =
// market value x the jurisdiction's assessment ratio. The Texas Comptroller notes rates are set locally by taxing units (research/sources/tx-comptroller-property-tax.txt).
// Rate units: "percent" (1.1 = 1.1%), "mills" (1 mill = $1 per $1,000 = 0.1%), "perThousand" ($ per $1,000 of taxable value, same as mills).
export type RateUnit = "percent" | "mills" | "perThousand";
export interface PtInput { marketValue: number; assessmentRatioPct: number; exemptions: number; rate: number; unit: RateUnit; annualIncreasePct: number }
export interface PtYear { year: number; bill: number }
export interface PtResult { assessedValue: number; taxableValue: number; effectiveRatePct: number; annualBill: number; monthlyEscrow: number; effectiveRateOnMarketPct: number; projection: PtYear[] }
const r2 = (x: number) => Math.round(x * 100) / 100;
export function rateToFraction(rate: number, unit: RateUnit): number { return unit === "percent" ? rate / 100 : rate / 1000; }
export function computePropertyTax(i: PtInput): PtResult | null {
  const { marketValue, assessmentRatioPct, exemptions, rate, unit, annualIncreasePct } = i;
  if (![marketValue, assessmentRatioPct, exemptions, rate, annualIncreasePct].every(Number.isFinite)) return null;
  if (!(marketValue > 0) || assessmentRatioPct <= 0 || assessmentRatioPct > 100 || exemptions < 0 || rate < 0 || annualIncreasePct < -20 || annualIncreasePct > 30) return null;
  if (unit === "percent" && rate > 10) return null;
  if (unit !== "percent" && rate > 100) return null;
  const assessed = (marketValue * assessmentRatioPct) / 100;
  const taxable = Math.max(0, assessed - exemptions);
  const f = rateToFraction(rate, unit);
  const bill = taxable * f;
  const projection: PtYear[] = [];
  for (let y = 1; y <= 5; y++) projection.push({ year: y, bill: r2(bill * Math.pow(1 + annualIncreasePct / 100, y - 1)) });
  return { assessedValue: r2(assessed), taxableValue: r2(taxable), effectiveRatePct: r2(f * 100), annualBill: r2(bill), monthlyEscrow: r2(bill / 12), effectiveRateOnMarketPct: r2((bill / marketValue) * 100), projection };
}
