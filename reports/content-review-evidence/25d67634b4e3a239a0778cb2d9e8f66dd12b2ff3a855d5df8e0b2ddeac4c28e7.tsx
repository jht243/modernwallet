import { useMemo, useState } from "react";
import { computeFuelCost, type FuelInput } from "../lib/fuel-cost";
import { fmtUSD } from "../lib/format";
import { Field, MoneyInput, NumInput, Stat, S } from "./calc-ui";

// Fuel cost island (mindmap-pass 2026-12-13). Miles per trip, trips per month, miles per gallon and price per gallon
// in; cost per trip, month and year out. The starting numbers are labeled examples, not market figures.

interface Props {
  initialData?: Partial<FuelInput>;
  heading?: string;
  subheading?: string;
}

const DEFAULTS: FuelInput = { milesPerTrip: 30, tripsPerMonth: 22, mpg: 28, pricePerGallon: 3.5, tankGallons: 13 };

export default function FuelCostCalculator({ initialData, heading, subheading }: Props) {
  const [input, setInput] = useState<FuelInput>({ ...DEFAULTS, ...initialData });
  const r = useMemo(() => computeFuelCost(input), [input]);
  const set = (patch: Partial<FuelInput>) => setInput((s) => ({ ...s, ...patch }));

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
          <Field label="Miles per trip (round trip for a commute)">
            <NumInput value={input.milesPerTrip} onChange={(v) => set({ milesPerTrip: v })} />
          </Field>
          <Field label="Trips per month">
            <NumInput value={input.tripsPerMonth} onChange={(v) => set({ tripsPerMonth: v })} />
          </Field>
          <Field label="Fuel economy (miles per gallon)">
            <NumInput value={input.mpg} onChange={(v) => set({ mpg: v })} />
          </Field>
          <Field label="Price per gallon">
            <MoneyInput value={input.pricePerGallon} onChange={(v) => set({ pricePerGallon: v })} />
          </Field>
          <Field label="Fuel tank size in gallons (optional)">
            <NumInput value={input.tankGallons} onChange={(v) => set({ tankGallons: v })} />
          </Field>
          <p style={S.hint}>
            The starting numbers are examples: 30 miles a trip, 22 trips, 28 mpg and $3.50 a gallon. Replace each one with your own. Your car's mpg is on the dashboard trip computer or the window sticker, and your price is on your last receipt.
          </p>
        </div>

        <div style={S.results}>
          {r ? (
            <>
              <div style={S.bigStat}>
                <span style={S.bigLabel}>Fuel cost per month</span>
                <span style={S.bigValue}>{fmtUSD(r.monthly, { cents: true })}</span>
                <span style={S.bigSub}>
                  {r.milesPerMonth.toLocaleString("en-US")} miles a month uses {r.gallonsPerMonth.toLocaleString("en-US")} gallons
                </span>
              </div>
              <div style={S.statRow}>
                <Stat label="Cost per trip" value={fmtUSD(r.costPerTrip, { cents: true })} />
                <Stat label="Cost per year" value={fmtUSD(r.annual, { cents: true })} />
              </div>
              <div style={S.statRow}>
                <Stat label="Cost per mile" value={`${(r.costPerMile * 100).toFixed(1)}¢`} />
                <Stat label="Fill-ups per month" value={r.fillUpsPerMonth == null ? "—" : r.fillUpsPerMonth.toFixed(1)} />
              </div>
            </>
          ) : (
            <div style={S.bigStat}>
              <span style={S.bigLabel}>Enter your miles, mpg and price</span>
              <span style={S.bigSub}>Miles per gallon must be above zero.</span>
            </div>
          )}
          <div style={S.disclaimer}>
            Estimate only. Fuel cost is miles divided by miles per gallon, times your price per gallon. Real mpg changes with speed, load, weather and tire pressure, and prices change by station. This tool does not apply to electric vehicles.
          </div>
        </div>
      </div>
    </div>
  );
}
