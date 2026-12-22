# Round 1: Advocate for Variant A

## Position summary
A is the best merge base: it keeps the engine's shape (one send template, `state.json` as the one attempt record, one file and allowlist per new source), diagnoses before changing the seed rule, and gives each live step a gate, pass check and rollback. It loses four live-mechanics points the code settles (X-007, X-012, X-006, X-011) and two wording points (X-003, X-008); those come from C and B.

## Steelman of B
Strongest point: the cause chain (RC6, U-007). Build `0d1727401` predates the issue 1443 commit `33a53d918`, so the fix aimed at the recorded cause never ran live with the watcher on; REQ-B01 tests a host-shaped scan through the real `run_tick` (U-008). B is also right on inbox self-wake (X-006, U-013), the stand-in test (X-003), stale `runbook.md:96` (X-008), and the completeness guard, which `changes.py:14-17` backs ("only with the positive proof that the scan was complete"). Its per-project `engine status --workspace` (U-010) names the real liveness gap.

## Steelman of C
C alone catches the two errors that would break the cutover. Lifting `--module sweep` also starts the ask relay (X-007, U-016): `registry.py:13-17` registers `asks`, `worker.py:339-343` keeps only the named module and its needs, and `asks/module.py:5-8` runs the relay's send work. The Coder template restores the sweep-only line (X-012; `runbook.md:112`: "the `--module sweep --workspace ${HOME}/workspaces` line"). C is also right that `Allowlist` has only `orca` and `git` slots (`contract.py:30-36`, X-009), and it guards the inbox source against its own wakes.

## Strengths claimed
1. **Diagnose before code (U-001, C-004, L3).** D-1 reads the newest `latest.json` and runs no tick. Root, build and issue 1443 have all changed since 2026-12-15, and `runbook.md:26` leaves the stable-unread rule to the owner. B's open question 5 concedes "the smaller option is to diagnose by hand".
2. **One truth for liveness (C-003, X-005, L3).** REQ-A20 shows facts `state.json` already holds; no second file with its own write failures. X-005 is settled for A and B; per X-004 it is a small text-view change.
3. **Extension scaffolding (C-010, L2).** Each new source gets its own file, allowlist and test (FU-3, `sweep-engine.md:166`), and the wake keeps one send template (`policy.py:25-57`), so "what may this tick touch" stays auditable.
4. **Step table (U-004, S-007, S-009, L2).** Every step, including step 0's build check, has gate, pass check and rollback; B has no rollback column, C only some.
5. **Traceability (S-006, L1).** REQ-A09 keeps REQ-1347004 checked; B drops it, C marks it UNVERIFIED.
6. **Workspace boundary (U-003, C-017, L3).** REQ-A05 pins one wake, only to the project with a `COORD-<RepoName>` Run.
7. **Contract direction (C-008, L2).** A removes the decision clause, since `changes.py:19-23` makes `asks outstanding --if-changed` "the only change-only decision display"; REQ-A23 refuses unmuting without an owner ruling. C only says "reconcile".
8. **Stale "since" text (U-006, C-019, L1).** Guide `:7` and `:9` claim stage two runs on the host tick; the host is back on stage one.

## Weaknesses identified in B and C
1. **B, X-007 and X-012 (L3).** Step 5 removes `--module sweep` naming no module; REQ-B10 passes LC9 on "the engine line survives". Same two errors as A.
2. **B, CORE scope (S-005, L2).** REQ-B02 adds payload code before anyone knows it is needed.
3. **B, X-010 (L2).** B restates REQ-1347003 in the spec with no owner approval; changing an issue criterion is a GitHub write needing the owner's go.
4. **B, S-006 (L2).** REQ-1347004 is missing.
5. **C, re-specifying built behaviour (S-005, C-013, L2).** REQ-C03 to C06 restate wake format, event ids and retries that `pending.py` already implements (C's design decision 1 says so): a prose second source of truth that will drift, inside a CORE C calls "verification and deployment".
6. **C, liveness file (X-005, L3).** REQ-C12 repeats `state.json`.
7. **C, proof quality (S-002, S-003, S-012, L1).** No file:line cites; proofs name suites, not tests; commands embed this worktree's absolute path.
8. **C, C-008 (L2).** WC-16 direction left undecided.

## Concessions about A
1. **X-007 (L3).** Step 4 also turns on the unchecked ask relay; it should use `--module coord_watch`. "Not a gate here" is wrong.
2. **X-012 (L3).** LC9's "Line present after boot" passes on a sweep-only line (`runbook.md:112`); it must check module selection, and LC8 waits for it.
3. **X-006 (L3).** REQ-A22's peek has no self-wake guard; the wake lands in that inbox. Adopt B's no-source option or C's exclusion.
4. **X-011 (L3).** LC9 cannot sit in the contract PR; `runbook.md:127` checks it "at the next workspace restart", as A's step 8 says.
5. **X-003 (L2).** `test_quiet_tick.py:3-8`: the sweep "is a stand-in". REQ-A03 stays, now clearly needed.
6. **X-008 (L3).** `runbook.md:96` is stale against `changes.py:19-23`; A should remove it, not mark it UNVERIFIED.
7. **X-001.** REQ-A02 sits in CORE yet waits on an owner ruling; it belongs in a ruling-only branch.
8. **X-009 (L2).** A pull-request tuple has no slot in `Allowlist` (`contract.py:30-36`).
9. **U-002.** REQ-A09's grep fails: the chain map says 757 was "replaced by #1347".

## Shared assumption responses
- **A-001: QUALIFY.** The record covers 2026-12-15 only. Today's set of unread rows is unknown, which is exactly why D-1 exists.
- **A-002: QUALIFY.** The code path is right. Complete coverage is not guaranteed on a host that used 81 to 92 s of a 90 s budget (`runbook.md:25`).
- **A-003: QUALIFY.** Accept the result, but pin `--from coord-watch` with a test so that rebuilt builds keep it. Whether that pinning test exists is unverified.
- **A-004: REJECT.** The code contradicts it (`worker.py:339-343`, `registry.py:13-17`).
- **A-006: REJECT.** The template writes the sweep-only line (`runbook.md:112`).
- **A-007: REJECT.** LC9 happens only after a restart (`runbook.md:127`), so it gets its own later record.
- **A-008: REJECT** as an unchecked assumption. Step 0 must confirm that the build holds issues 989 and 1443, not only that it lists `--workspace`.
- **A-010: QUALIFY.** The order is right. Add a bounded wait and keep the in-chat prompt running until LC4 passes.

## Which diff points each variant should win
- **A:** S-006, S-007, S-009, C-003, X-005, C-008, C-013, U-001, U-003, U-004, U-006, X-010.
- **B:** X-003, X-004, X-008, X-011, U-007, U-008, U-010, U-011, U-013.
- **C:** X-006 (exclusion rule, if the inbox is kept), X-007, X-009, X-012, U-016, U-017, U-019.
- **MERGE:** C-001 (A's D-1 plus B's RC6), C-004 and X-001 (diagnose first, keep the completeness guard, A02 only on the owner's ruling), C-002 (A03 plus B's degraded case), C-005, C-010, C-016, S-005.
