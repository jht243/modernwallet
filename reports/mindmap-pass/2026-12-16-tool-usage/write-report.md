# WRITE report, tool-usage 2026-12-16 (run b0659b47)
Actions: A1-A6 tool fixes/monetize (additive, no math change), A7 /mortgage/pmi-calculator/, A8 /real-estate/1031-exchange-calculator/, A9 /auto-loan/lease-vs-buy-calculator/, L1-L3 links.
Guardrails: CR-1 fixed (automatic PMI end uses the original schedule; extra payments move only the early request). CR-3 fixed (scenarios balance, calculator warns on gaps). CR-4 fixed (Reg M cited only for disclosure terms; payment formula labelled industry convention; opportunity cost and purchase sales tax listed as omitted). CR-2: 5-Signal check run on link sources; failing pages not edited (placements dropped, see below).
Evidence: evidence/<slug>/{model.py,output.json,evidence.json}; drafts/*.json + .meta.json (Gemini fallback, Anthropic credit exhausted).
Dropped placements (CR-2): down-payment spoke FAQ, PMI-order guide, land-sale guide, lease-buyout guide, how-to-buy-a-car guide (all fail 5-Signal). Inbound links shipped: CROSS_LINKS (mortgage, real-estate, auto-loan), A1 PMI note, RentalSaleTaxPanel note, AutoLoanCalculator note.
Manifest: rebind-mechanical re-hashed two persona sources (manifest sha changed); re-seal AUDIT handoff.
ASINs: amazon_pick.py returned api:false (no Creators API), so existing BOOKS catalog ASINs were reused, not re-resolved.

Round-1 AUDIT rework: MG-1, PMI-1/2/3, X1031-1/2, LVB-1/2/3 applied in place (calculators.ts FAQ, spokes-tool-usage-1216.ts, reviewer-notes.ts; alias notes removed). Recaptured to audit/preview-snapshot-r2.json.
