#!/usr/bin/env python3
"""FDIC standard maximum deposit insurance amount = $250,000 per depositor, per insured bank, per ownership category (FDIC, fetched 2026-12-03)."""
import json, sys
L = 250_000
def single(b): return min(b, L)
def joint(b, owners=2): return min(b, L * owners)   # simplified: equal shares
cases = []
def add(name, insured, total, category=""): cases.append({"case": name, "category": category, "assumption": "joint accounts: co-owners hold equal shares and each is a separate owner at the same bank", "total": total, "insured": insured, "uninsured": total - insured})
add("One single-owner account, $400,000", single(400_000), 400_000, "Single accounts")
add("Checking $180,000 + savings $120,000, both single-owner, same bank (combined $300,000)", single(300_000), 300_000, "Single accounts")
add("Joint account of two equal owners, $500,000", joint(500_000), 500_000, "Joint accounts")
add("Joint account of two owners, $600,000", joint(600_000), 600_000, "Joint accounts")
add("Single $250,000 + joint (2 owners) $500,000 + IRA $250,000 at one bank", single(250_000) + joint(500_000) + 250_000, 1_000_000, "Single accounts, Joint accounts and Certain Retirement Accounts")
add("$400,000 split across two different insured banks (single-owner, $200,000 each)", single(200_000) * 2, 400_000, "Single accounts, at two different banks")
json.dump({"limit": L, "cases": cases}, open(sys.argv[1], "w"), indent=1)
for c in cases: print(c)
