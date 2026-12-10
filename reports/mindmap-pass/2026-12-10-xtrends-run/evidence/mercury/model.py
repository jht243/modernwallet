#!/usr/bin/env python3
"""Modeled payment-rail exposure for the Mercury / Choice Financial Group incident.
Inputs come only from Mercury's status page as of 2026-12-10 12:00 PM ET and TNW 2026-12-09.
The model does NOT forecast restoration time (Mercury gave none). It counts elapsed hours and
duplicate-payment exposure."""
import json, pathlib
from datetime import datetime
opened = datetime(2026, 12, 8, 10, 33)   # incident opened, ET (status page)
asof = datetime(2026, 12, 10, 12, 0)     # latest update shown, ET
hours = round((asof - opened).total_seconds() / 3600, 1)
PAY = 10000  # illustrative invoice, USD
scen = {
  "A_new_urgent_payment": {"rail": "ACH", "status_per_mercury": "unaffected", "duplicate_exposure_usd": 0, "action": "send new urgent outgoing payment by ACH"},
  "B_wire_already_submitted": {"rail": "wire (delayed)", "status_per_mercury": "domestic wires processed manually first in, first out; no confirmed restoration time", "duplicate_exposure_usd": PAY, "action": "do not resend, even by ACH; ask Support to escalate if urgent"},
  "C_check_requested_since_tuesday": {"rail": "check via Mercury.com", "status_per_mercury": "impacted; requested since Tuesday not yet mailed", "duplicate_exposure_usd": PAY, "action": "do not issue a second payment on the same invoice; watch the status page"},
}
out = {"units": "hours; USD (illustrative $10,000 invoice)", "elapsed_hours_since_incident_opened": hours, "asof": "2026-12-10 12:00 PM ET", "illustrative_invoice_usd": PAY, "scenarios": scen,
       "counterexample": "If the payee accepts only a wire, ACH does not fit; Mercury says it can process urgent wires manually through Support."}
pathlib.Path(__file__).with_name("output.json").write_text(json.dumps(out, indent=2) + "\n")
print(json.dumps(out, indent=2))
