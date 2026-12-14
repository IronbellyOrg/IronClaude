# E3 observation: the ledger names only Q, tied (not asserted)

Observation for issue 1272, recorded on HEAD in one run. It is not a defect claim of this issue.

- World: the terminal is bound to P (run_0123456789ab); the sweep child's own run-current call then fails (exit 3);
  the Run ledger holds only Q (run_ffffffffffff) with a worker inside the project; one open ask of the checkout.
- `asks relay --send`: exit 0, scan `complete`, relayed ['ask1:s-own:rec:u-own#0'], failed [].
- Sends: 1; targets: ['run:run_ffffffffffff'].
- Sweep scope runs seen by the child: ['run_ffffffffffff'].
- Reading: the lost binding fell back to the ledger Run (Q), which is not the Run the terminal was bound to (P).
- Trail: asks/commands.py:55 and :100 (no Run passed once a Run is bound), relay.py:51 (the child inherits no Run),
  sweep/commands.py:553-566 (ledger fallback), relay.py:135-139 and :367-381 (single_run, send), store.py:128-129 (the ledger row takes the scan's Run).
