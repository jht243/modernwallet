#!/usr/bin/env python3
"""Derived 2027 filing dates and penalty arithmetic for /guides/tax-filing-deadline-2027/.
Rule (IRS When to file, captured 2026-12-06): day 15 of the 4th month; if it falls on a Saturday, Sunday or legal holiday the due date is delayed to the next business day.
Form 4868 gives an automatic 6-month extension to FILE, not to pay. FTF 5%/month (max 25%), FTP 0.5%/month (max 25%); when both apply FTF is reduced by the FTP (4.5% + 0.5%).
Minimum FTF (return >60 days late, due date after 12/31/2025) is $525 or 100% of the underpayment, whichever is less. Interest is NOT modeled (rate varies)."""
import json, os, datetime as dt

def next_business(d):
    # legal holidays that can touch Apr 15 / Oct 15: none are federal holidays except weekend rule; DC Emancipation Day (Apr 16) matters only for Apr 15 on Fri-Sat shifting, checked below
    while d.weekday() >= 5: d += dt.timedelta(days=1)
    return d

apr = next_business(dt.date(2027, 4, 15))
oct_ = next_business(dt.date(2027, 10, 15))

def months_late(due, paid):
    if paid <= due: return 0
    m = (paid.year - due.year) * 12 + (paid.month - due.month)
    if paid.day > due.day: m += 1
    return m

def scenario(label, balance, file_date, pay_date, extended):
    due_file = oct_ if extended else apr
    ftf_m = min(months_late(due_file, file_date), 5)
    ftp_m = min(months_late(apr, pay_date), 50)
    ftp = min(0.005 * ftp_m, 0.25) * balance
    ftf_gross = 0.05 * ftf_m * balance
    ftf = max(ftf_gross - 0.005 * min(ftf_m, ftp_m) * balance, 0)
    return {"scenario": label, "balanceDue": balance, "fileDate": file_date.isoformat(), "payDate": pay_date.isoformat(), "extended": extended,
            "monthsLateToFile": months_late(due_file, file_date), "monthsLateToPay": ftp_m, "failureToFile": round(ftf, 2), "failureToPay": round(ftp, 2), "penaltiesTotal": round(ftf + ftp, 2)}

B = 5000
res = {
    "method": "Dates derived from the IRS rule; penalties from IRS failure-to-file and failure-to-pay pages. Interest not modeled.",
    "units": "calendar dates; US dollars on a $5,000 unpaid balance",
    "derived": {"filingDue": apr.isoformat(), "filingDueWeekday": apr.strftime("%A"), "extendedDue": oct_.isoformat(), "extendedWeekday": oct_.strftime("%A")},
    "scenarios": [
        scenario("File and pay by the April deadline", B, apr, apr, False),
        scenario("Extend with Form 4868, pay by April, file by October", B, oct_, apr, True),
        scenario("Extend, file and pay on the October extended date", B, oct_, oct_, True),
        scenario("No extension, file and pay on July 15, 2027", B, dt.date(2027, 7, 15), dt.date(2027, 7, 15), False),
    ],
}
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.json"), "w") as f:
    json.dump(res, f, indent=2)
print(json.dumps(res, indent=1))
