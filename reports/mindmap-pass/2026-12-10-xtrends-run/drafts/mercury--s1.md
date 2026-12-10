## Mercury Payment Delays for Choice Financial Group Accounts (Updated December 10)

As of 8:57 AM ET on December 10, 2026, [Mercury's status page](https://status.mercury.com/incidents/01M9BAQSHD563861WD2BAP8EFZ) lists outgoing wires and checks as delayed for customers with accounts at Choice Financial Group, while ACH payments remain unaffected after about 46 hours of disruption. For new urgent transactions such as a $10,000 invoice, Mercury asks customers to send payment by ACH instead of wire, while warning users never to send duplicates for pending wires or checks. Check the status page directly for newer updates, or contact Support if you need to route an urgent domestic wire manually.

Mercury's incident report details which payment rails are stalled and which functions operate normally as of 8:57 AM ET:
- Outgoing domestic wires: Mercury processes these manually on a first in, first out sequence with prioritized escalations, with no confirmed restoration time.
- Outgoing international wires: Mercury reports that it identified a solution and expects transfers to resume later this morning, though restoration is not confirmed complete.
- Checks via Mercury.com: Check disbursements requested since Tuesday have not yet been mailed, while check deposits and check cancellation requests remain impacted.
- Wire drawdowns: Scheduled drawdowns for December 8 and December 9 were cancelled, and Mercury instructs customers not to attempt wire drawdowns on December 10.
- Resumed rails: Internal transfers between Personal and Business accounts resumed processing on December 9, and almost all incoming wires from December 8 and 9 have cleared.

In our internal exposure modeling, we examined three operational scenarios on an illustrative $10,000 invoice to measure potential duplicate payout exposure across settlement rails during this Choice Financial Group outage. The modeled numbers quantify what happens if your original delayed wire or unmailed check clears alongside a replacement ACH transfer. That second transfer creates an immediate $10,000 duplicate exposure if the original payment clears.

Internal exposure modeling (modeled, illustrative $10,000 invoice), as of 8:57 AM ET on December 10
| Scenario | What Mercury says | Modeled duplicate exposure | What to do |
| :--- | :--- | :--- | :--- |
| Scenario A: New urgent $10,000 payment | ACH payments remain unaffected | $0 duplicate exposure | Send by ACH directly instead of wire |
| Scenario B: $10,000 wire already submitted and delayed | Domestic wires processed manually first in, first out; no confirmed restoration time | $10,000 if replacement payment clears alongside original wire | Do not resend by ACH; contact Support to escalate urgent wires |
| Scenario C: $10,000 check requested since Tuesday | Checks have not yet been mailed; no restoration time published | $10,000 if replacement payment clears alongside mailed check | Do not issue a second payment; monitor updates on the status page |

Walk away from the ACH route if your payee accepts only a wire transfer. In that situation, submit an escalation request through Mercury Support for a manual wire instead of routing funds over an unaccepted rail. When this recommendation flips: our guidance changes once Mercury's status page reports restoration of standard wire and check clearing. Our modeling does not forecast a restoration time because Mercury has not given one for domestic wires or paper checks.

Reporting from TNW on December 9, 2026, noted that Mercury had not named a cause for the disruption, that Choice Financial Group is the partner bank Mercury has been moving customers away from, and that Mercury has not stated whether the disruption connects to that migration.

This incident impacts customers with accounts at Choice Financial Group, while accounts at Column N.A. are not listed by Mercury as affected; your account statements show which partner bank holds your deposits. Open the status page to verify current rail availability, check which bank holds your account on your latest statement, and select your payment rail before releasing funds.