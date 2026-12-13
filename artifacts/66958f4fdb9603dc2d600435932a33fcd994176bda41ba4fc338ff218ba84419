// Fuel cost engine (mindmap-pass 2026-12-13, action A1). Pure arithmetic on the reader's own inputs; no fuel price,
// fuel economy or distance is stored as a market claim. Formula: gallons = miles / mpg; cost = gallons x price per gallon.
// Context only: the EIA weekly Gasoline and Diesel Fuel Update (https://www.eia.gov/petroleum/gasdiesel/) lists regional
// retail prices, which the reader should use to choose their own price per gallon.
export interface FuelInput {
  /** Miles driven per trip (round trip when it is a commute). */
  milesPerTrip: number;
  /** Trips per month. */
  tripsPerMonth: number;
  /** Fuel economy, miles per gallon. */
  mpg: number;
  /** Price paid per gallon, dollars. */
  pricePerGallon: number;
  /** Fuel tank size in gallons (optional, 0 hides fill-up counts). */
  tankGallons: number;
}

export interface FuelResult {
  gallonsPerTrip: number;
  costPerTrip: number;
  milesPerMonth: number;
  gallonsPerMonth: number;
  monthly: number;
  annual: number;
  costPerMile: number;
  /** Tank fill-ups per month, or null when no tank size was given. */
  fillUpsPerMonth: number | null;
}

const r2 = (x: number) => Math.round(x * 100) / 100;
const r4 = (x: number) => Math.round(x * 10000) / 10000;

export function computeFuelCost(i: FuelInput): FuelResult | null {
  const { milesPerTrip, tripsPerMonth, mpg, pricePerGallon, tankGallons } = i;
  if (![milesPerTrip, tripsPerMonth, mpg, pricePerGallon, tankGallons].every(Number.isFinite)) return null;
  if (milesPerTrip < 0 || tripsPerMonth < 0 || tankGallons < 0 || !(mpg > 0) || pricePerGallon < 0) return null;
  const gallonsPerTrip = milesPerTrip / mpg;
  const milesPerMonth = milesPerTrip * tripsPerMonth;
  const gallonsPerMonth = milesPerMonth / mpg;
  const monthly = gallonsPerMonth * pricePerGallon;
  return {
    gallonsPerTrip: r2(gallonsPerTrip),
    costPerTrip: r2(gallonsPerTrip * pricePerGallon),
    milesPerMonth,
    gallonsPerMonth: r2(gallonsPerMonth),
    monthly: r2(monthly),
    annual: r2(monthly * 12),
    costPerMile: r4(pricePerGallon / mpg),
    fillUpsPerMonth: tankGallons > 0 ? r2(gallonsPerMonth / tankGallons) : null,
  };
}
