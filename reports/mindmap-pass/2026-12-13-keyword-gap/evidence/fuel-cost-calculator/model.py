#!/usr/bin/env python3
"""Fuel cost model (A1). Same formula as src/lib/fuel-cost.ts: gallons = miles / mpg; cost = gallons x price.
Example inputs are labeled examples, not market claims. Deterministic; no randomness."""
import json, sys, os

def cost(miles_per_trip, trips, mpg, price, tank=0):
    gal_trip = miles_per_trip / mpg
    miles_m = miles_per_trip * trips
    gal_m = miles_m / mpg
    monthly = gal_m * price
    return {
        "milesPerTrip": miles_per_trip, "tripsPerMonth": trips, "mpg": mpg, "pricePerGallon": price,
        "gallonsPerTrip": round(gal_trip, 2), "costPerTrip": round(gal_trip * price, 2),
        "milesPerMonth": miles_m, "gallonsPerMonth": round(gal_m, 2),
        "monthly": round(monthly, 2), "annual": round(monthly * 12, 2),
        "costPerMile": round(price / mpg, 4),
        "fillUpsPerMonth": round(gal_m / tank, 2) if tank else None,
    }

MPG, PRICE, TRIPS = 28, 3.50, 22
out = {
    "units": "USD per trip, per month, per year; gallons; miles",
    "assumptions": {"mpg": MPG, "pricePerGallon": PRICE, "tripsPerMonth": TRIPS, "tankGallons": 13,
                    "note": "Reader-adjustable examples. The EIA weekly price page was saved as context only; no price here is asserted as a current market price."},
    "default": cost(30, TRIPS, MPG, PRICE, 13),
    "scenarios": {
        "short commute (10 miles round trip)": cost(10, TRIPS, MPG, PRICE),
        "average commute (30 miles round trip)": cost(30, TRIPS, MPG, PRICE),
        "long commute (80 miles round trip)": cost(80, TRIPS, MPG, PRICE),
    },
    "sensitivity": {
        "long commute at 20 mpg": cost(80, TRIPS, 20, PRICE),
        "long commute at 40 mpg": cost(80, TRIPS, 40, PRICE),
        "long commute at $3.00": cost(80, TRIPS, MPG, 3.00),
        "long commute at $4.50": cost(80, TRIPS, MPG, 4.50),
    },
    "counterexample": "For a plug-in hybrid or an electric vehicle the miles run on electricity, so miles divided by mpg overstates fuel cost; skip this tool for those miles.",
}
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json")
json.dump(out, open(path, "w"), indent=2)
print(json.dumps(out["default"]), file=sys.stderr)
