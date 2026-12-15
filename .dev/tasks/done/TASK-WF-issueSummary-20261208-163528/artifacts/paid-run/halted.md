# Halted cases of attempt 1 (`run-1.log`)

| Case | Stop rule | What stopped it | Settled by |
|---|---|---|---|
| C5 | harness error | `orca automations runs <id>` failed ("Unknown command"): Orca takes the id as the named flag `--id`. C5 had already passed its busy-window verdict and received its relay message (266.606 s); it stopped at the run-history assertion (`tests/paid/test_terminal_asks_real.py:622`). `automation_removed` was true. | Fixed in `tests/paid/harness.py` (`Suite.net_runs`) with a free regression test; rerun in attempt 2 (`./attempt-2/`) |
| C6 | not run (skipped after the C5 halt) | the suite stops at the first harness error | attempt 2 |

Outcome of attempt 2 (`./attempt-2/run-2.log`): C5 PASSED. C6 ran to its first assertion and failed (no relay message in the coordinator mailbox within the limit); that is a finding, not a halt, so it is not rerun.

Not halted, so not rerun: C1, C2 and C3 ran to their assertions and failed (no relay message in the coordinator mailbox for C1 and C2; C3 "coverage unknown"). They are findings and are read in `results.md`. C0 and C4 passed.

No Opus model id and no cost-cap or unknown-cost stop occurred in attempt 1.
