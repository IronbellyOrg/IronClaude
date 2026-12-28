# Task

Keep silently recorded rows when an older event is accepted

In `src/superclaude/cli/coord_watch/pending.py` (`_accept` with `carry=True`), a row in both the slot's snapshot and the live baseline that the slot's changes do not name takes the live baseline record, but an unmarked snapshot record (no hold or join) is never replaced by a held or joined one (B1); every other row keeps the existing rule.

Covers: REQ-1699003

Constraints:
- Add no new sweep class.
- Edit under `src/` only, never `.claude/`.

Acceptance criteria:
- A test in `tests/coord_watch/test_pending.py` reproduces the loss first: a silent worker, an unsent event about another row, the worker replies and is recorded without a wake, the older event is accepted, the worker goes silent again and is announced again. If it cannot be reproduced, no code changes and the closing note says why.
