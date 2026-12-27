# Note on progress.md, task T2

The first `T2: Ruling:` line in `progress.md` (the one that cites coordinator message `msg_9190cdc3bd39`) has no effect. It records a coordinator decision, not the owner's own words, so it is not a user acceptance. It sits above the `T2: blocked` line, and the ledger is append-only, so it stays in place. The coordinator confirmed this in message `msg_e8e7026f2bc7` on 2026-12-27.

State: T2 is blocked on acceptance criterion T2.AC8 (one 8-line entry in `tests/skills/test_worker_contract.py`). Waiting for the owner's own words, relayed by the coordinator.
