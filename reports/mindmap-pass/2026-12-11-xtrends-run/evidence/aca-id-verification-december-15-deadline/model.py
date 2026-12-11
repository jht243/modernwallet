#!/usr/bin/env python3
"""Deterministic date and one-month-gap model for the ACA Dec 15 ID-verification guide.
Inputs are sourced facts (HealthCare.gov dates page, 2026-12-11; site calculator example in
src/data/benefits-spokes.ts). Output is JSON on stdout and in output.json."""
import json, datetime as dt, pathlib
today = dt.date(2026, 12, 11)
deadline = dt.date(2026, 12, 15)
oe_end = dt.date(2027, 1, 15)
jan1 = dt.date(2027, 1, 1)
feb1 = dt.date(2027, 2, 1)
# Illustrative calculator case (benchmark $600, plan $550, credit $268.85), not a ZIP quote.
plan, credit = 550.00, 268.85
pay = round(plan - credit, 2)
out = {
  "inputs": {"today": str(today), "deadline": str(deadline), "openEnrollmentEnds": str(oe_end),
             "examplePlanPremium": plan, "exampleMonthlyCredit": credit},
  "deadlineWeekday": deadline.strftime("%A"),
  "daysFromTodayToDeadline": (deadline - today).days,
  "daysFromDeadlineToOpenEnrollmentEnd": (oe_end - deadline).days,
  "janFirstStartIfFinishedByDec15": str(jan1),
  "febFirstStartIfFinishedDec16ToJan15": str(feb1),
  "uncoveredMarketplaceDaysInJanuaryIfFebStart": (feb1 - jan1).days,
  "exampleFirstPremiumDueAfterCredit": pay,
  "exampleJanuaryPremiumNotPaidIfFebStart": pay,
  "scenarios": [
    {"id": "S1", "name": "Experian passes in the background", "extraStepsBeyondNormal": 0,
     "mustFinishEnrollingBy": str(deadline), "janFirstCoverage": True},
    {"id": "S2", "name": "Experian fails, then Persona or ID.me ID upload plus selfie (HealthSherpa path)",
     "minimumWaitBeforeRetryMinutes": 30, "mustFinishEnrollingBy": str(deadline), "janFirstCoverage": True},
    {"id": "S3", "name": "Create a HealthCare.gov account and apply yourself with an ID upload",
     "mustFinishEnrollingBy": str(deadline), "janFirstCoverage": True},
  ],
  "counterexample": {
    "rule": "If enrollment cannot be finished by Dec 15, a finished verification does not buy January coverage; the start becomes Feb 1.",
    "uncoveredDays": (feb1 - jan1).days,
    "notAPremiumLoss": "The January premium is not owed under a Feb 1 start; the exposure is 31 days without Marketplace coverage."
  }
}
p = pathlib.Path(__file__).with_name("output.json")
p.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
print(json.dumps(out, indent=2, sort_keys=True))
