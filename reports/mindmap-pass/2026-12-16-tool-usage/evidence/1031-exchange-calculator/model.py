#!/usr/bin/env python3
"""1031 exchange model for /real-estate/1031-exchange-calculator/ (Mindmap 2026-12-16, rev 2 after CR-3).
Sources: IRS Instructions for Form 8824 (saved research/sources/irs-8824-instr.txt): gain is recognized to the extent of
cash and other (non-like-kind) property received; boot also includes net liabilities relieved (liabilities the other party
assumed minus liabilities you assumed and cash you paid). Sale tax uses the site's engine conventions (src/lib/rental-sale-tax.ts):
depreciation part at the 25% unrecaptured section 1250 ceiling, remainder in the 0/15/20% bands (2026 MFJ tops 98,900 / 613,700).
ASSUMPTION (not specified by the IRS instructions): recognized gain is taxed depreciation-first (conservative).
Every scenario balances: net proceeds - cash taken out + new mortgage + extra cash added = replacement price."""
import json, os

TOPS = {"mfj": (98900, 613700), "single": (49450, 545500)}

def tax_on_gain(gain, depr, other, status="mfj"):
    g = max(0.0, gain); rec = min(depr, g); rem = g - rec
    t0, t15 = TOPS[status]; start = other + rec; end = start + rem
    sl = lambda lo, hi: max(0.0, min(end, hi) - max(start, lo))
    return round(rec * 0.25 + sl(t0, t15) * 0.15 + sl(t15, 1e18) * 0.20, 2)

def exchange(sale, sell_pct, cost, closing, improv, depr, other, repl, old_mtg, new_mtg, cash_out, cash_in_entered, status="mfj"):
    ar = sale * (1 - sell_pct / 100); adj = cost + closing + improv - depr
    realized = ar - adj
    net_proceeds = ar - old_mtg
    sources = net_proceeds - cash_out + new_mtg + cash_in_entered
    gap = repl - sources                      # >0: uses exceed sources (extra cash needed); <0: unspent cash
    cash_in = cash_in_entered + max(0.0, gap)
    unspent = max(0.0, -gap)
    cash_received = cash_out + unspent
    net_relief = max(0.0, old_mtg - new_mtg - cash_in)
    boot = cash_received + net_relief
    recognized = max(0.0, min(realized, boot))
    deferred = max(0.0, realized) - recognized
    new_basis = adj + new_mtg + cash_in - old_mtg - cash_received + recognized
    plain = tax_on_gain(realized, depr, other, status); now = tax_on_gain(recognized, depr, other, status)
    return {
        "sale_price": sale, "selling_cost_pct": sell_pct, "amount_realized": round(ar, 2), "adjusted_basis": round(adj, 2),
        "realized_gain": round(realized, 2),
        "sources_and_uses": {"net_proceeds_after_old_mortgage": round(net_proceeds, 2), "cash_taken_out": cash_out,
                             "new_mortgage": new_mtg, "extra_cash_added": round(cash_in, 2), "replacement_price": repl,
                             "balances": abs(net_proceeds - cash_out + new_mtg + cash_in - repl) < 0.01},
        "cash_received": round(cash_received, 2), "net_mortgage_relief": round(net_relief, 2), "boot": round(boot, 2),
        "recognized_gain": round(recognized, 2), "deferred_gain": round(deferred, 2), "replacement_basis": round(new_basis, 2),
        "tax_plain_sale": plain, "tax_now_with_exchange": now, "tax_deferred": round(plain - now, 2),
    }

base = dict(sale=450000, sell_pct=6, cost=250000, closing=7500, improv=20000, depr=60000, other=90000)
scen = [
    ("A: full deferral. Buy $500,000, new mortgage $250,000, add $27,000 cash", dict(base, repl=500000, old_mtg=200000, new_mtg=250000, cash_out=0, cash_in_entered=27000)),
    ("B: cash boot. Buy $450,000, new mortgage $277,000, take $50,000 cash out", dict(base, repl=450000, old_mtg=200000, new_mtg=277000, cash_out=50000, cash_in_entered=0)),
    ("C: mortgage relief. Buy $380,000, new mortgage $100,000, add $57,000 cash", dict(base, repl=380000, old_mtg=200000, new_mtg=100000, cash_out=0, cash_in_entered=57000)),
]
out = {"inputs": {**base, "filing_status": "mfj", "old_mortgage": 200000, "units": "USD"},
       "scenarios": [{"name": n, **exchange(**p)} for n, p in scen]}
# Boundaries: unspent cash counts as cash received; shortfall is added as cash.
out["boundary_unspent_cash"] = exchange(**dict(base, repl=400000, old_mtg=200000, new_mtg=200000, cash_out=0, cash_in_entered=0))
out["boundary_no_gain"] = exchange(**dict(base, sale=200000, repl=200000, old_mtg=0, new_mtg=0, cash_out=0, cash_in_entered=0))
out["counterexample"] = {"case": "Gain is small, the replacement cannot be identified within 45 days, or the replacement is sold soon",
                         "note": "Deferred gain is carried into a lower replacement basis, so the tax comes due when the replacement is sold."}
json.dump(out, open(os.path.join(os.path.dirname(__file__), "output.json"), "w"), indent=2)
print(json.dumps(out, indent=2))
