# S5: approve (not built in this version)

Increment C-2 builds the push approval line and the `adopt` and `recreate` rulings. Increment C-3 builds the rollover and hand-made approval lines and the `handled`, `decided`, `keep` and `reassign` rulings.

What the session does now:

- An approval line, or a ruling other than the iteration-key ruling, in a message is answered with this sentence: "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." The session runs no verb for it.
- The iteration-key ruling given for the step 5 wait of `intake` is answered by running `intake` again (`refs/intake.md`).
- The codes in the approval-lines blocks of the preview files say "not usable yet". Pass none of them to any verb.
- No verb of this version takes an approval line.

Code of this step, not built in this version: `E-CLK-APPROVAL-REFUSED`. In this version `intake` raises it for a refused iteration-key ruling (`refs/intake.md`).
