# Round 1: Advocate for Variant B

## Position summary

B alone traces the recorded failure to its mechanism and says what still blocks seeding after the fix aimed at it (L3, C-001, U-007). REQ-B01 feeds a 2026-12-15-shaped scan through the real tick, the cheapest proof before any live go. B is wrong on X-007 and X-012, lacks a REQ-1347004 row (S-006), and leaves its cause-payload requirement half in CORE. Merge: B's diagnosis and tests, C's module-selection and persistence fixes, A's step table.

## Steelman of A

A's best argument: diagnose on the host before changing anything (REQ-A01, D-1), because root, build and issue 1443 all changed since 2026-12-15. That is right and cheaper than any code. A also gets right: gate, pass check and rollback per step (U-004, S-009), REQ-1347004 kept (REQ-A09), the step-0 build check, the one-project workspace wake test (REQ-A05), and health flapping (U-005).

Critique: weaknesses 1 to 4 below; A also shares B's X-007 and X-012 errors.

## Steelman of C

C's best argument: deployment is the real work, and C alone caught both deployment traps the code settles: removing `--module sweep` also starts the ask relay (X-007, U-016), and the boot template restores the sweep-only line (X-012, U-017). C also names the inbox self-wake guard, pull-request paging failures (U-019) and the missing allowlist slot for a pull-request read (X-009).

Critique: weaknesses 5 to 8 below.

## Strengths claimed

1. **Cause chain with mechanism (L3, C-001, X-002).** RC1 (what the token means), RC2 (what makes a scan incomplete), RC4 (an empty root ends `run_mismatch` before the seed path). X-002 is settled against the seed brief; B states it most precisely.
2. **1443 never ran live with the watcher (L3, U-007).** The stage-two build was `0d1727401` (`sweep-engine-runbook.md:26`), older than the 1443 commit. B's list of what still blocks seeding matches the code: "any other reason (`outside root`, `kept copy refused: ...`, a mixed set) stays unread" (`coord_watch/observation.py:219-220`); exemptions are exact equality (`:240`, `:249-251`).
3. **Host-shaped offline seed test plus negatives (L3, U-008, U-012).** REQ-B01 proves through the real tick that the 2026-12-15 row shapes seed; `outside root` and cut-show cases stay failing. Neither A nor C has it.
4. **Inbox source rejected for a code reason (L3, X-006, U-013).** The wake lands in the inbox the watcher would read. The coordinator's own wait already lists every type, `status` included (`core/WORKER-CONTRACT.md:136`). Removing a source beats adding a filter.
5. **Liveness and status (L2, X-003, X-004, X-005).** No engine test drives the real quiet sweep; `engine status` already prints `status` and `reason_code`; a second file repeats `state.json`. The real gap is that `engine status` takes only `--root` (U-010).
6. **Stale docs fixed (L1/L3, X-008, U-011).** `sweep-engine-runbook.md:96` says the first tick "may send one capped `bootstrap` wake"; `changes.py:19-20` says it does not. B removes it and also catches `:100`.
7. **Fail-first tests (L2, S-002).** Each new test must fail before its change.

## Weaknesses identified in A and C

1. A: REQ-A02 changes the seed rule in CORE while A's own design note says it waits for the owner's ruling (X-001).
2. A: the REQ-A22 inbox peek has no self-wake guard (X-006).
3. A: REQ-A08 puts LC9 in a pull request before the restart that produces it (X-011; `runbook.md:127`, "checked at the next workspace restart").
4. A: leaves the bootstrap claim UNVERIFIED although `changes.py:19-20` settles it (X-008, C-007).
5. C: CORE REQ-C03 to C06 re-specify already-built delivery, scope growth for a deployment issue (S-005, C-013).
6. C: no `file:line` evidence; absolute worktree paths (S-003, S-012).
7. C: its liveness record repeats `state.json` (X-005).
8. C: the WC-16 direction is left open (C-008); proofs name suites, not tests (S-002).

## Concessions about B

1. **X-007, B is wrong.** The registry also holds `asks` (`engine/registry.py:13-17`), and `--module X` keeps only X and its needs (`engine/worker.py:338-343`). B's step 5 would start the ask relay, whose send check is unrun. Use `--module coord_watch`.
2. **X-012, B is wrong.** The template writes "the `--module sweep --workspace ${HOME}/workspaces` line" (`sweep-engine-runbook.md:112`). REQ-B10 checks only that a line exists, so LC9 could pass with the watcher off. The pass check must include the module selection.
3. **S-006.** B has no REQ-1347004 requirement. Adopt A's REQ-A09 with the "live target" wording (U-002).
4. **REQ-B02 placement is unresolved.** It sits in the CORE table, yet B's open question 5 asks whether it belongs there. A's read-only D-1 is the cheaper first step; REQ-B02 should be conditional on step 6 still failing.
5. **X-010.** B restates REQ-1347003 inside the spec with no owner step; an issue edit is a GitHub write that needs the owner's go.
6. **S-009.** No per-step rollback; adopt A's table.
7. **A-008.** B installs a build with 1443 and PR 1563 but does not check it holds issue 989.
8. **X-001 rationale overstated.** `changes.py:14-16` already counts a disappearance only "with the positive proof that the scan was complete", so the risk B names is narrower than B writes. The rule choice still stands.
9. **RC4 caveat.** git looks upward for a parent repository; "an empty root cannot produce `not_seeded`" holds only for a folder outside any repository (UNVERIFIED).
10. **S-001.** B's conditional ids `REQ-C0x` clash with variant C's name.

## Shared assumption responses

- **A-001 QUALIFY:** true for the record (`runbook.md:26`); today's rows are unknown until a read-only sweep or D-1 read.
- **A-002 QUALIFY:** the code path is verified; host coverage is not, with 3 of 9 ticks degraded at 81 to 92 s of 90 s (`runbook.md:25`).
- **A-003 QUALIFY:** accept the result; each rebuilt build should be checked for the fixed `--from` template (`coord_watch/policy.py:46-47`).
- **A-004 REJECT:** `registry.py:13-17` with `worker.py:338-343`; removing the flag also starts `asks`.
- **A-006 REJECT:** `runbook.md:112` writes the sweep-only line.
- **A-007 REJECT:** LC9 happens only at the next restart (`runbook.md:127`), after any earlier pull request.
- **A-008 QUALIFY:** both fixes are in this checkout (`changes.py:19-20`, `observation.py:215-220`); the host build must be checked for both before the wake go.
- **A-010 QUALIFY:** the order is right; the spec should say the in-chat prompt stays until LC4 is recorded, however long that takes.

## Which diff points each variant should win

- B: C-001, X-002, X-004, X-006, X-011, U-007, U-008, U-012, U-013, C-007
- C: X-007, X-012, X-009, C-012, C-011, U-016, U-017, U-019
- A: S-006, S-007, S-009, U-001, U-004, U-005
- MERGE: X-001 (B's rule, A's D-1 first), X-003 (B and C), X-005 (A and B), X-008 (B and C), X-010 (A and C), C-006 (A's `:7`/`:9` plus B's test), C-008 (A and B wording), C-010 (B inbox, C pull-request reads), C-013 (A and B: no re-specification in CORE)
