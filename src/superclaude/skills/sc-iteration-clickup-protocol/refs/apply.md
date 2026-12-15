# S6 to S8: apply (not built in this version)

Increment C-2 builds S6 (create the approved items). Increment C-3 builds S7 (the approved rollover changes) and S8 (the named hand-made actions).

What the session does now:

- The driver has no `apply` verb. After `preview` a run goes to `finish` (`refs/return-contract.md`).
- A message that asks to create, close, comment on or change anything in ClickUp is answered with "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." and no verb is run for it.

Codes of these steps, not built in this version: `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`, `E-CLK-WRITE-UNKNOWN`, `E-CLK-WRITE-FAILED` and `E-CLK-DRIFT`. `E-CLK-UNMAPPED-MATCH` is a finding of S2 in this version (`refs/derive.md`); the data file lists S6 for it too.
