# Review 6-1 of Task 27 (fresh subagent, rebuilt publish step)

F5.1, F5.2 resolved. AC1 to AC5 met (as changed by ruling q-9027a7).

- F6.1 blocking (secret): the plain-text check lets zero bytes through, so a token in two-byte text passes the scan.
- F6.2 blocking (publish): push and fetch addresses are checked from the invoking folder, not the issue folder that pushes.
- F6.3 blocking (ordered rule): the never-rebase text does not cover the caller's own checkout.
- F6.4 blocking: a quoted development value or a linked results folder aborts the whole cleanup run.
- F6.5 wording: the worker-contract test comment calls the new push a read. Fixed under the standing leave for wording.
- F6.6 note: user guide still says eight rules and lacks `--no-pr`.

F6.1 to F6.4 were reproduced by the session in a throwaway copy (5 new tests fail on the script as it is; with the fixes 53 pass). Not applied to the repository: the third round under the standing leave is used up, and two of them touch the secret scan and the push check.
