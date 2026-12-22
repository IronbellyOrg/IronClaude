# Adversarial Debate Transcript

## Metadata
- Depth: deep
- Rounds completed: 1 (parallel statements), 2 (sequential rebuttals), 2.5 (invariant probe), 3 (final arguments, run because the probe blocked convergence)
- Convergence achieved: 100% of diff points with a majority winner (53 of 53; 40 unanimous) after Round 2; probe gate cleared after Round 3 (see Convergence Assessment)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (A architect, B analyzer, C backend; identities hidden from the debate, blind mode)
- Diff points: 53 voted (structural 12, content 19, contradictions 12, shared assumptions 10); unique contributions (24) are not voted
- Source files: `debate/round1-*.md`, `debate/round2-*.md`, `debate/round3-*.md`, `invariant-probe.md`, `debate/consensus.tsv`
- Note: advocates B and C ran Round 1 after A had finished; B and C were told not to read A's statement, so Round 1 stayed independent.

## Round 1: Advocate Statements

### Variant A Advocate


#### Position summary
A is the best merge base: it keeps the engine's shape (one send template, `state.json` as the one attempt record, one file and allowlist per new source), diagnoses before changing the seed rule, and gives each live step a gate, pass check and rollback. It loses four live-mechanics points the code settles (X-007, X-012, X-006, X-011) and two wording points (X-003, X-008); those come from C and B.

#### Steelman of B
Strongest point: the cause chain (RC6, U-007). Build `0d1727401` predates the issue 1443 commit `33a53d918`, so the fix aimed at the recorded cause never ran live with the watcher on; REQ-B01 tests a host-shaped scan through the real `run_tick` (U-008). B is also right on inbox self-wake (X-006, U-013), the stand-in test (X-003), stale `runbook.md:96` (X-008), and the completeness guard, which `changes.py:14-17` backs ("only with the positive proof that the scan was complete"). Its per-project `engine status --workspace` (U-010) names the real liveness gap.

#### Steelman of C
C alone catches the two errors that would break the cutover. Lifting `--module sweep` also starts the ask relay (X-007, U-016): `registry.py:13-17` registers `asks`, `worker.py:339-343` keeps only the named module and its needs, and `asks/module.py:5-8` runs the relay's send work. The Coder template restores the sweep-only line (X-012; `runbook.md:112`: "the `--module sweep --workspace ${HOME}/workspaces` line"). C is also right that `Allowlist` has only `orca` and `git` slots (`contract.py:30-36`, X-009), and it guards the inbox source against its own wakes.

#### Strengths claimed
1. **Diagnose before code (U-001, C-004, L3).** D-1 reads the newest `latest.json` and runs no tick. Root, build and issue 1443 have all changed since 2026-12-15, and `runbook.md:26` leaves the stable-unread rule to the owner. B's open question 5 concedes "the smaller option is to diagnose by hand".
2. **One truth for liveness (C-003, X-005, L3).** REQ-A20 shows facts `state.json` already holds; no second file with its own write failures. X-005 is settled for A and B; per X-004 it is a small text-view change.
3. **Extension scaffolding (C-010, L2).** Each new source gets its own file, allowlist and test (FU-3, `sweep-engine.md:166`), and the wake keeps one send template (`policy.py:25-57`), so "what may this tick touch" stays auditable.
4. **Step table (U-004, S-007, S-009, L2).** Every step, including step 0's build check, has gate, pass check and rollback; B has no rollback column, C only some.
5. **Traceability (S-006, L1).** REQ-A09 keeps REQ-1347004 checked; B drops it, C marks it UNVERIFIED.
6. **Workspace boundary (U-003, C-017, L3).** REQ-A05 pins one wake, only to the project with a `COORD-<RepoName>` Run.
7. **Contract direction (C-008, L2).** A removes the decision clause, since `changes.py:19-23` makes `asks outstanding --if-changed` "the only change-only decision display"; REQ-A23 refuses unmuting without an owner ruling. C only says "reconcile".
8. **Stale "since" text (U-006, C-019, L1).** Guide `:7` and `:9` claim stage two runs on the host tick; the host is back on stage one.

#### Weaknesses identified in B and C
1. **B, X-007 and X-012 (L3).** Step 5 removes `--module sweep` naming no module; REQ-B10 passes LC9 on "the engine line survives". Same two errors as A.
2. **B, CORE scope (S-005, L2).** REQ-B02 adds payload code before anyone knows it is needed.
3. **B, X-010 (L2).** B restates REQ-1347003 in the spec with no owner approval; changing an issue criterion is a GitHub write needing the owner's go.
4. **B, S-006 (L2).** REQ-1347004 is missing.
5. **C, re-specifying built behaviour (S-005, C-013, L2).** REQ-C03 to C06 restate wake format, event ids and retries that `pending.py` already implements (C's design decision 1 says so): a prose second source of truth that will drift, inside a CORE C calls "verification and deployment".
6. **C, liveness file (X-005, L3).** REQ-C12 repeats `state.json`.
7. **C, proof quality (S-002, S-003, S-012, L1).** No file:line cites; proofs name suites, not tests; commands embed this worktree's absolute path.
8. **C, C-008 (L2).** WC-16 direction left undecided.

#### Concessions about A
1. **X-007 (L3).** Step 4 also turns on the unchecked ask relay; it should use `--module coord_watch`. "Not a gate here" is wrong.
2. **X-012 (L3).** LC9's "Line present after boot" passes on a sweep-only line (`runbook.md:112`); it must check module selection, and LC8 waits for it.
3. **X-006 (L3).** REQ-A22's peek has no self-wake guard; the wake lands in that inbox. Adopt B's no-source option or C's exclusion.
4. **X-011 (L3).** LC9 cannot sit in the contract PR; `runbook.md:127` checks it "at the next workspace restart", as A's step 8 says.
5. **X-003 (L2).** `test_quiet_tick.py:3-8`: the sweep "is a stand-in". REQ-A03 stays, now clearly needed.
6. **X-008 (L3).** `runbook.md:96` is stale against `changes.py:19-23`; A should remove it, not mark it UNVERIFIED.
7. **X-001.** REQ-A02 sits in CORE yet waits on an owner ruling; it belongs in a ruling-only branch.
8. **X-009 (L2).** A pull-request tuple has no slot in `Allowlist` (`contract.py:30-36`).
9. **U-002.** REQ-A09's grep fails: the chain map says 757 was "replaced by #1347".

#### Shared assumption responses
- **A-001: QUALIFY.** The record covers 2026-12-15 only. Today's set of unread rows is unknown, which is exactly why D-1 exists.
- **A-002: QUALIFY.** The code path is right. Complete coverage is not guaranteed on a host that used 81 to 92 s of a 90 s budget (`runbook.md:25`).
- **A-003: QUALIFY.** Accept the result, but pin `--from coord-watch` with a test so that rebuilt builds keep it. Whether that pinning test exists is unverified.
- **A-004: REJECT.** The code contradicts it (`worker.py:339-343`, `registry.py:13-17`).
- **A-006: REJECT.** The template writes the sweep-only line (`runbook.md:112`).
- **A-007: REJECT.** LC9 happens only after a restart (`runbook.md:127`), so it gets its own later record.
- **A-008: REJECT** as an unchecked assumption. Step 0 must confirm that the build holds issues 989 and 1443, not only that it lists `--workspace`.
- **A-010: QUALIFY.** The order is right. Add a bounded wait and keep the in-chat prompt running until LC4 passes.

#### Which diff points each variant should win
- **A:** S-006, S-007, S-009, C-003, X-005, C-008, C-013, U-001, U-003, U-004, U-006, X-010.
- **B:** X-003, X-004, X-008, X-011, U-007, U-008, U-010, U-011, U-013.
- **C:** X-006 (exclusion rule, if the inbox is kept), X-007, X-009, X-012, U-016, U-017, U-019.
- **MERGE:** C-001 (A's D-1 plus B's RC6), C-004 and X-001 (diagnose first, keep the completeness guard, A02 only on the owner's ruling), C-002 (A03 plus B's degraded case), C-005, C-010, C-016, S-005.

### Variant B Advocate


#### Position summary

B alone traces the recorded failure to its mechanism and says what still blocks seeding after the fix aimed at it (L3, C-001, U-007). REQ-B01 feeds a 2026-12-15-shaped scan through the real tick, the cheapest proof before any live go. B is wrong on X-007 and X-012, lacks a REQ-1347004 row (S-006), and leaves its cause-payload requirement half in CORE. Merge: B's diagnosis and tests, C's module-selection and persistence fixes, A's step table.

#### Steelman of A

A's best argument: diagnose on the host before changing anything (REQ-A01, D-1), because root, build and issue 1443 all changed since 2026-12-15. That is right and cheaper than any code. A also gets right: gate, pass check and rollback per step (U-004, S-009), REQ-1347004 kept (REQ-A09), the step-0 build check, the one-project workspace wake test (REQ-A05), and health flapping (U-005).

Critique: weaknesses 1 to 4 below; A also shares B's X-007 and X-012 errors.

#### Steelman of C

C's best argument: deployment is the real work, and C alone caught both deployment traps the code settles: removing `--module sweep` also starts the ask relay (X-007, U-016), and the boot template restores the sweep-only line (X-012, U-017). C also names the inbox self-wake guard, pull-request paging failures (U-019) and the missing allowlist slot for a pull-request read (X-009).

Critique: weaknesses 5 to 8 below.

#### Strengths claimed

1. **Cause chain with mechanism (L3, C-001, X-002).** RC1 (what the token means), RC2 (what makes a scan incomplete), RC4 (an empty root ends `run_mismatch` before the seed path). X-002 is settled against the seed brief; B states it most precisely.
2. **1443 never ran live with the watcher (L3, U-007).** The stage-two build was `0d1727401` (`sweep-engine-runbook.md:26`), older than the 1443 commit. B's list of what still blocks seeding matches the code: "any other reason (`outside root`, `kept copy refused: ...`, a mixed set) stays unread" (`coord_watch/observation.py:219-220`); exemptions are exact equality (`:240`, `:249-251`).
3. **Host-shaped offline seed test plus negatives (L3, U-008, U-012).** REQ-B01 proves through the real tick that the 2026-12-15 row shapes seed; `outside root` and cut-show cases stay failing. Neither A nor C has it.
4. **Inbox source rejected for a code reason (L3, X-006, U-013).** The wake lands in the inbox the watcher would read. The coordinator's own wait already lists every type, `status` included (`core/WORKER-CONTRACT.md:136`). Removing a source beats adding a filter.
5. **Liveness and status (L2, X-003, X-004, X-005).** No engine test drives the real quiet sweep; `engine status` already prints `status` and `reason_code`; a second file repeats `state.json`. The real gap is that `engine status` takes only `--root` (U-010).
6. **Stale docs fixed (L1/L3, X-008, U-011).** `sweep-engine-runbook.md:96` says the first tick "may send one capped `bootstrap` wake"; `changes.py:19-20` says it does not. B removes it and also catches `:100`.
7. **Fail-first tests (L2, S-002).** Each new test must fail before its change.

#### Weaknesses identified in A and C

1. A: REQ-A02 changes the seed rule in CORE while A's own design note says it waits for the owner's ruling (X-001).
2. A: the REQ-A22 inbox peek has no self-wake guard (X-006).
3. A: REQ-A08 puts LC9 in a pull request before the restart that produces it (X-011; `runbook.md:127`, "checked at the next workspace restart").
4. A: leaves the bootstrap claim UNVERIFIED although `changes.py:19-20` settles it (X-008, C-007).
5. C: CORE REQ-C03 to C06 re-specify already-built delivery, scope growth for a deployment issue (S-005, C-013).
6. C: no `file:line` evidence; absolute worktree paths (S-003, S-012).
7. C: its liveness record repeats `state.json` (X-005).
8. C: the WC-16 direction is left open (C-008); proofs name suites, not tests (S-002).

#### Concessions about B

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

#### Shared assumption responses

- **A-001 QUALIFY:** true for the record (`runbook.md:26`); today's rows are unknown until a read-only sweep or D-1 read.
- **A-002 QUALIFY:** the code path is verified; host coverage is not, with 3 of 9 ticks degraded at 81 to 92 s of 90 s (`runbook.md:25`).
- **A-003 QUALIFY:** accept the result; each rebuilt build should be checked for the fixed `--from` template (`coord_watch/policy.py:46-47`).
- **A-004 REJECT:** `registry.py:13-17` with `worker.py:338-343`; removing the flag also starts `asks`.
- **A-006 REJECT:** `runbook.md:112` writes the sweep-only line.
- **A-007 REJECT:** LC9 happens only at the next restart (`runbook.md:127`), after any earlier pull request.
- **A-008 QUALIFY:** both fixes are in this checkout (`changes.py:19-20`, `observation.py:215-220`); the host build must be checked for both before the wake go.
- **A-010 QUALIFY:** the order is right; the spec should say the in-chat prompt stays until LC4 is recorded, however long that takes.

#### Which diff points each variant should win

- B: C-001, X-002, X-004, X-006, X-011, U-007, U-008, U-012, U-013, C-007
- C: X-007, X-012, X-009, C-012, C-011, U-016, U-017, U-019
- A: S-006, S-007, S-009, U-001, U-004, U-005
- MERGE: X-001 (B's rule, A's D-1 first), X-003 (B and C), X-005 (A and B), X-008 (B and C), X-010 (A and C), C-006 (A's `:7`/`:9` plus B's test), C-008 (A and B wording), C-010 (B inbox, C pull-request reads), C-013 (A and B: no re-specification in CORE)

### Variant C Advocate


#### Position summary

C should supply the deployment safeguards and failure-handling rules, not the final document shape. Its strongest contribution is preventing a successful-looking cutover that enables an unrelated sender or loses waking after restart. The owner's decisions on wider scope, enabling wakes and retiring the chat prompt remain open.

#### Steelman of A

A's strongest argument is operational clarity. Section 4 pairs each step with permission, proof and rollback. Its requirement table makes completion easier to judge than C's paragraphs (requirement form, S-002; step layout, S-007). Section 2 also preserves the chain-map acceptance box that B omits (traceability, S-006). Keep A's read-only diagnosis before changing seeding (diagnosis, U-001).

#### Steelman of B

B's strongest argument is that present code, historical results and current host uncertainty must stay separate. Section 1.1 distinguishes the unread-worker problem from the later wrong-folder problem. Its host-shaped integration test and retained rejection cases are stronger evidence than C's suite-wide promises (seed tests, U-008 and U-012). Section 3 correctly rejects duplicate health storage and warns that an inbox watcher can observe its own wakes.

#### Strengths claimed
1. **State mechanics (L3): isolate permission to send.** C section 4 distinguishes watcher-only selection from enabling every module (sender activation, C-012/X-007/U-016). The registry includes the question relay, and that relay sends questions: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/registry.py:13-17; /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/asks/module.py:14-16. Selection keeps only a module and its dependencies, and the watcher depends on the sweep: /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/worker.py:368-380; /home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/module.py:145-157.
2. **State mechanics (L3): preserve actual waking after restart.** C section 4 demands preservation of the approved module choice, not merely presence of a cron entry (restart safety, X-012/U-017).
3. **Structure and data integrity (L2/L3): keep source boundaries explicit.** C's conditional read requirement treats unfinished page sequences as unknown coverage, never deletion, and excludes watcher-generated inbox messages (source safety, C-010/X-006/U-019). These are necessary acceptance conditions if wider scope is approved, not approval to build it.
4. **Delivery integrity (L3): keep saved delivery promises.** C's delivery requirements specify saving before sending, retaining identity on retry and resuming received-but-unhandled work (delivery safeguards, C-013/U-020). Keep these as regression checks, not a new delivery system.

#### Weaknesses identified in A and B
1. **Both confuse cron presence with wake persistence.** A section 4 and B section 4 remove module selection, enabling the separate relay described above. Their restart checks can also pass with waking disabled: the proposed boot writer explicitly restores sweep-only selection, not the watcher (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/docs/developer-guide/sweep-engine-runbook.md:112). C wins these operational boundaries (activation and persistence, X-007/X-012).
2. **A leaves a settled first-seed claim unresolved.** Its section 7 treats bootstrap behavior as uncertain, but ordinary seeding explicitly reports nothing (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/changes.py:176-180). Remove the stale promise rather than preserving doubt (silent seeding, X-008).
3. **B drops explicit chain-map proof.** Its requirement list omits that acceptance box. Merge A's checked requirement with C's traceability commitment (coverage, S-006).
4. **Both leave the new command boundary underspecified.** Their conditional source plans do not address the engine policy's lack of a pull-request command slot. Its allowed-command record exposes only Orca and git (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/contract.py:30-36). C identifies this structural gap without granting broad command rights (read boundary, X-009/U-018).

#### Concessions about C
C loses on evidence presentation (L1, S-003) and testable requirement structure (L2, S-002): no line citations, prose and weak suite-wide proofs. Its delivery requirements repeat built behavior: saving before sending already exists (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/pending.py:422-432).

Accept the quiet-test and health settlements (X-003/X-004/X-005): engine quiet tests use a stand-in, and the existing record already contains attempt times (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/state.py:93-103), exported in status JSON (/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/cli.py:159-161). Drop C's duplicate liveness file. Keeping complete-scan seeding preserves current behavior, not a solution to every permanently unread row; any relaxation remains an owner choice (seed guard, X-001).

One dependency lookup beyond file end returned no evidence; the corrected end-of-file read confirmed the dependency.

#### Shared assumption responses
- Historical unread-worker cause (A-001): QUALIFY. The dated record does not establish today's rows.
- Quiet-scan health (A-002): QUALIFY. Success requires complete coverage and a successful latest-report write.
- Historical send proof (A-003): QUALIFY. Preserve it, but verify the deployed send arguments still match.
- Removing module selection (A-004): REJECT. It also enables the question relay.
- Restart persistence (A-006): REJECT. The proposed boot line restores sweep-only behavior.
- One pull request for every result (A-007): QUALIFY. Restart evidence can follow later; do not fabricate it.
- Installed fixes (A-008): QUALIFY. Check the deployed build for both decision muting and unread-row exemptions.
- Handled wake before prompt retirement (A-010): QUALIFY. Keep that order and the fallback prompt while awaiting a real change.

#### Which diff points you think each variant should win
- Requirement tables, rollback layout and chain-map proof: A (S-002, S-006, S-007).
- Historical diagnosis and host-shaped tests: B (C-001, U-007, U-008).
- Existing health reporting: B (X-004, X-005).
- Sender isolation, command boundary and restart safety: C (X-007, X-009, X-012).
- Inbox scope, seed policy, quiet integration proof and later restart evidence: MERGE (X-001, X-003, X-006, X-011).
- Delivery regression checks and partial-page safety: C (U-019, U-020).

## Round 2: Rebuttals

### Variant A Rebuttal


#### 1. Rebuttals of criticisms raised against A

Most criticisms hold. I counter only where a criticism goes beyond its evidence.

1. **The module flag (X-007; raised by B and C). Holds.** The registry lists `sweep`, `asks` and `coord_watch` (`engine/registry.py:13-17`). With no `--module` flag, all three run, so A's step 4 would also start the ask relay (the module that sends questions on). The fix is to run `--module coord_watch`, which brings in only the sweep it needs (`coord_watch/module.py:157`).
2. **The boot template (X-012; raised by C). Holds.** The template writes the sweep-only line (`runbook.md:112`, cited in the diff). A's LC9 check, "Line present after boot", would pass even though the watcher is off. The pass check must match the module selection, and LC8 (retiring the in-chat prompt) must wait for it.
3. **The inbox self-wake (X-006; raised by B and C). Holds.** The wake goes `--to run:<id>` (diff, `policy.py:44-47`), so A's REQ-A22 peek would read A's own wakes back. I now prefer B's answer, no inbox source at all, over C's filter, because the coordinator's own wait already wakes on inbox messages (U-013).
4. **LC9 inside the pull request (X-011; raised by B). Holds, but it is narrower than B makes it.** This is a wording error in REQ-A08, not a design error. A's own step 8 already puts LC9 "at the next restart", which agrees with `runbook.md:127`. The fix is to remove LC9 from REQ-A08's same-pull-request list.
5. **The bootstrap claim (X-008; raised by B and C). Holds for the documents; partly countered for the host.** The code mutes the decision bootstrap (`changes.py:19-23`, `:176-181`), so `runbook.md:96` should be deleted, not marked UNVERIFIED. A's doubt was really about the host: the recorded build `0d1727401` predates issue 989 (A-008). That doubt belongs in a step-0 build check, not in the documents. C's "ordinary first seeding sends nothing" is true of this checkout only.
6. **REQ-A02 in CORE while waiting on a ruling (X-001; raised by B). Holds.** It moves to a branch that runs only after the owner rules (`runbook.md:26`).
7. **The command boundary (X-009; raised by C). Holds at the engine level.** The `Allowlist` type has only Orca and git slots (diff, `contract.py:30-36`). `coord_watch/module.py:151-156` fills exactly those two. "Its own allowlist tuple" was therefore not buildable as written.
8. **Not checking issue 989 (A-008; raised by B). Holds.** Step 0 must check that the build contains issue 989, issue 1443 and PR 1563, not only that it accepts `--workspace`.

#### 2. Updated assessment of B and C

**B moved toward A on order, and A moves toward B on substance.** B now says A's read-only diagnosis (D-1) is "the cheaper first step". It says REQ-B02 (naming the cause of a `not_seeded` tick) should run only if step 6 still fails, and it concedes that its X-001 reason is narrower than it wrote. In return, I now think B's cause chain (RC1 to RC7) and its host-shaped test (REQ-B01) should supply the root-cause content of C-001. A's D-1 decides only the order of work (C-004). In Round 1 I voted C-001 as a merge; it is B's point. B's case against an inbox source is also stronger than either filter.

**C is better as a supplier of guards than I credited.** C conceded that its delivery requirements repeat built behaviour (C's own cite, `pending.py:422-432`) and dropped its liveness file. That removes my two main objections to C (C-013, X-005). What remains of C is right and is needed: watcher-only selection (X-007), keeping the module choice at boot (X-012), page failures counting as unknown coverage (U-019) and the command-slot gap (X-009). C's proof quality (S-002, S-003) has not changed. Its line cites in Round 1 use absolute worktree paths, which repeats S-012.

#### 3. New evidence

1. **A-003 is already pinned by a test, so the doubt in my Round 1 is resolved.** `tests/coord_watch/test_send.py:93-94` asserts `argv[-3:-1] == ["--from", "coord-watch"] and argv.count("--from") == 1`, with the comment "Orca refuses a send from cron without --from (X-006, 2026-12-14)". Lines `:98-101` pin `WATCH_FROM == "coord-watch"` to the policy. Any build made from this tree keeps the send argument that passed the 2026-12-14 check. Only the build on the host itself still needs the step-0 check.
2. **The watcher-only form is valid and costs less per project.** `coord_watch/module.py:145-157` declares `needs=("sweep",)` and `timeout_s=60.0`, with the comment "100 (sweep) + 60 + 30 overhead = 190 s of the 240 s tick". `registry.validate` requires every needed module to come earlier in the registry (`registry.py:47-60`). So `--module coord_watch` is a set the engine accepts and that does not include `asks`. On a workspace line each project also pays `PROJECT_OVERHEAD_S = 35.0` (`engine/workspace.py:53`). The health-flapping risk A raised (U-005) therefore still holds for the watcher-only line. It is smaller than the 205 s cost without the flag.
3. **B's point about the status command (U-010) is confirmed.** `engine status` declares only `--root`, which defaults to the current folder (`engine/cli.py:173-183`). `tick` accepts `--workspace` (`cli.py:96-108`). A's REQ-A20 text-view change therefore needs B's per-project rows, or a workspace line has no one-command health view.
4. **Negative evidence.** I did not find a `gh` slot in the sweep's own policy: a search for `gh|orca|git` in `sweep/*polic*` files returned no match. Where the sweep's probe policy lives is unresolved. X-009 stays firm at the engine level only.

#### 4. What the merged specification takes from each variant

**From A:**
- The id scheme with a clean prefix (S-001).
- The requirement table naming a test and a command (S-002, with B's fail-first rule).
- REQ-A09, which keeps REQ-1347004 as a checked requirement. Its grep must look for "live target" (S-006, U-002).
- The step table, with gate, pass check and rollback for steps 0 to 8 (S-007, S-009, U-004).
- The named invariants I1 to I5 (S-008).
- D-1, the read-only host diagnosis, as the first live step (U-001).
- REQ-A03, the real quiet-tick test (X-003).
- REQ-A05, the one-project wake test (C-017).
- REQ-A20, showing `state.json` facts in the text view (C-003, X-005).
- The WC-16 removal that names `asks outstanding --if-changed` (C-008).
- REQ-A23, which never unmutes decisions without an owner ruling (C-009).
- The fixes to the guide's `:7` and `:9` (C-019).
- The rule that a GitHub write about REQ-1347003 happens only after the owner's go (X-010).
- REQ-A02 becomes a branch that runs only after the owner rules; it is not in CORE (X-001).
- REQ-A22 is dropped.

**From B:**
- The root-cause chain RC1 to RC7 with confidence levels, kept in its own section (C-001, S-004, U-007).
- REQ-B01, the host-shaped seed test through `run_tick`, with the negative cases kept (U-008, U-012).
- Keeping the complete-scan seed rule unless the owner rules otherwise (X-001).
- No inbox source (X-006, U-013).
- Per-project rows in `engine status` (U-010).
- Removing `runbook.md:96` and correcting `:100` (X-008, U-011).
- The pin in `test_runbook.py` that keeps the guide and the runbook in agreement (C-006, U-015).
- REQ-B02, only if step 6 still shows `not_seeded`.
- The new ids must not clash with C's names.

**From C:**
- `--module coord_watch` as the only form of `go wake` (X-007, C-012, U-016).
- The boot writer must keep the module selection, and the LC9 pass check must compare the whole line (X-012, C-011, U-017).
- LC9 is recorded at the next restart the owner authorizes, and no one restarts for this spec (X-011).
- A separate checked runner for pull-request reads, where a page failure means the coverage is unknown (X-009, U-018, U-019).
- REQ-C03 to C06 survive only as regression pins (U-020), never as requirement text (C-013).
- Never reset durable state to turn health green (U-024).
- The question to the owner about crediting PR 1358 (U-021).

#### 5. Positions

```positions
POS | S-001 | A | Clean prefix; B's conditional ids clash with variant C
POS | S-002 | MERGE | A's table naming test and command plus B's fail-first
POS | S-003 | B | file:line cites plus confidence per cause point
POS | S-004 | B | Root cause deserves its own section, RC1 to RC7
POS | S-005 | A | Code change only when diagnosis demands it; no re-specification
POS | S-006 | A | REQ-A09 keeps REQ-1347004 checked, with live-target grep
POS | S-007 | A | Gate, pass check and rollback per step
POS | S-008 | MERGE | A's named invariants plus C's never-reset-state invariant
POS | S-009 | A | Rollback for every live step including step 0
POS | S-010 | MERGE | A's table plus B's runbook :96 and :100 lines
POS | S-011 | MERGE | Union of open questions, owner decisions left open
POS | S-012 | A | Real repo-relative names; no absolute worktree paths
POS | C-001 | B | B's cause chain and 1443-never-ran-live finding are strongest
POS | C-002 | MERGE | A's test, B's degraded case, C's publication-to-status case
POS | C-003 | MERGE | No file; A's state.json text view plus B's per-project rows
POS | C-004 | MERGE | A's D-1 first, B's kept guard and host-shaped test
POS | C-005 | MERGE | A's single PR and owner go, plus C's PR 1358 question
POS | C-006 | MERGE | A's :7 :9 fix plus B's runbook test pin
POS | C-007 | B | Code settles it; delete runbook :96
POS | C-008 | A | Remove the clause and name asks outstanding --if-changed
POS | C-009 | A | REQ-A23 bars unmuting decisions without owner ruling
POS | C-010 | MERGE | B's no inbox source, C's checked pull-request runner
POS | C-011 | C | Boot writer must keep module selection, not only workspace
POS | C-012 | C | Lifting the flag starts asks; use --module coord_watch
POS | C-013 | A | Built delivery stays in code; C's rules only as regression pins
POS | C-014 | MERGE | A's step table order with C's module and scope steps
POS | C-015 | MERGE | A's suite order, B's fail-first, C's edge cases
POS | C-016 | MERGE | All three risk lists are real and distinct
POS | C-017 | A | REQ-A05 tests one wake per project with a Run
POS | C-018 | MERGE | A's one sentence plus C's visible safety escalations
POS | C-019 | A | Guide :7 and :9 misstate the host since 2026-12-15
POS | X-001 | MERGE | Keep complete-scan rule now; D-1 first; A02 only on ruling
POS | X-002 | B | Empty root cannot give not_seeded on recorded ticks
POS | X-003 | B | test_quiet_tick uses a stand-in; real path untested
POS | X-004 | B | engine status already prints status and reason_code
POS | X-005 | A | No second file; show state.json facts in text view
POS | X-006 | B | No inbox source; coordinator's own wait covers inbox
POS | X-007 | C | registry holds asks; only --module coord_watch is safe
POS | X-008 | B | changes.py mutes bootstrap; delete stale runbook sentence
POS | X-009 | C | Allowlist has only orca and git slots
POS | X-010 | A | Issue restatement is a GitHub write needing owner go
POS | X-011 | C | LC9 waits for next owner-authorized restart, not a PR
POS | X-012 | C | Template restores sweep-only line; check module selection
POS | A-001 | QUALIFY | True for 2026-12-15 record; today's rows unknown until D-1
POS | A-002 | QUALIFY | Code path verified; host coverage near budget unverified
POS | A-003 | ACCEPT | test_send.py:93-94 pins --from coord-watch; step 0 checks host
POS | A-004 | REJECT | No flag also runs asks per registry.py:13-17
POS | A-005 | ACCEPT | One COORD Run per project, as module and runbook state
POS | A-006 | REJECT | Template writes sweep-only line, runbook.md:112
POS | A-007 | REJECT | LC9 happens only at next restart, runbook.md:127
POS | A-008 | QUALIFY | Precondition checked at step 0: 989, 1443, 1563 in build
POS | A-009 | QUALIFY | Watcher-only line about 195 s per project; 25-worktree time unmeasured
POS | A-010 | QUALIFY | Order right; keep in-chat prompt until LC4 and LC9 pass
```

### Variant B Rebuttal


#### 1. Rebuttals of criticisms raised against B

1. **Lifting the module flag starts the ask relay (X-007; A and C). Holds.** `_with_needs` keeps only the named module and its needs (`engine/worker.py:368-381`); `coord_watch` needs only `sweep` (`coord_watch/module.py:157`). B's step 5 must read `--module coord_watch`.
2. **Boot template restores the sweep-only line (X-012; C). Holds.** REQ-B10 ("the engine line survives") would pass with the watcher off. The pass check compares the whole line, module selection included.
3. **REQ-1347004 missing (S-006; A and C). Holds.** Adopt REQ-A09 with the "live target" grep (U-002).
4. **REQ-B02 in CORE before it is known to be needed (S-005; A). Holds on placement, not on substance.** The gap is real: the watcher payload today is only `outcome` and `event_id` (`coord_watch/module.py:135-139`), and the existing not-seeded test asserts only the reason token (`tests/coord_watch/test_module.py:338-346`). So if the host still shows `not_seeded` after step 6, nobody can see why without a hand-run sweep. REQ-B02 moves to a branch triggered by step 6.
5. **Restating REQ-1347003 inside the spec (X-010; A). Holds.** It is a GitHub edit and needs the owner's go.
6. **No rollback column (S-009) and no issue 989 check (A-008). Hold.**
7. **Id clash and placeholders (S-001, S-012). Hold.** Repo-relative real paths are clearer than `<pkg>`.
8. **"An empty root cannot produce `not_seeded`" was unproven (X-002 caveat). Countered, with one limit.** The lookup runs `git -C <root> remote get-url origin` and any non-zero exit becomes `unreadable` (`coord_watch/target.py:48`, `:61-62`, `:70-72`), which `process` turns into `run_mismatch` (`module.py:106-108`). I ran `git -C /home/coder/workspaces rev-parse --show-toplevel` and `remote get-url origin` read-only: both exit 128, "not a git repository (or any parent up to mount point /home)". The limit: I did not confirm this machine is the cron host.
9. **A criticism nobody raised, against myself: REQ-B01 and the negative cases are mostly already built.** `test_a_live_shaped_first_scan_seeds_and_sends_nothing` feeds settled rows with 14 worktree-gone contract sources and asserts a seed (`tests/coord_watch/test_module.py:395-417`); the `outside root` negative exists (`:433-437`); and `tests/engine/test_quiet_tick.py:317-339` already drives `not_seeded` then seed through the real tick with a stand-in sweep. REQ-B01's only new coverage is the live shape through `run_tick`, so U-008 drops from High to Low and U-012 is already met. It also breaks B's own fail-first rule: a pin of merged 1443 code cannot fail first. The rule must apply only to tests of new behaviour.

#### 2. Updated assessment of A and C

**A** conceded all four live-mechanics errors (X-006, X-007, X-011, X-012) without hedging, and its new claims check out (section 3). I now rate A higher as the merge base: its step table with rollback and its D-1 read-only diagnosis are the right frame, and A-003 is settled by the test A found. My remaining objection is narrow: REQ-A20's health view and REQ-A05's one-wake test both assume a project without a coordinator Run is simply quiet. It is not; it is reported unhealthy (section 3, item 1).

**C** dropped its liveness file and agreed its delivery rules repeat built code (its own cite, `pending.py:422-432`). What is left of C is decisive and small: watcher-only module selection, keeping that selection at boot, and treating a partial pull-request page as unknown coverage. C's proofs still name suites, not tests, and its round-1 cites use absolute worktree paths.

#### 3. New evidence

1. **On a workspace line, every project without a coordinator Run shows the watcher unhealthy forever (new; bears on C-003, C-017, U-010, U-014, A-005).** The chain: a missing Run returns `ok=True` with `reason=run_mismatch` (`coord_watch/module.py:116-127`); the worker turns any reason into `degraded` (`engine/worker.py:166-167`); `finish_attempt` moves `last_complete_scan_at` only on `success` (`engine/state.py:259-269`); and `_health` reports a missing stamp as "no complete scan yet" (`engine/cli.py:137-139`). So once the line is `--workspace ... --module coord_watch`, every checkout that is not a coordinator's project reads `coord_watch ... UNHEALTHY` in `engine status`. Neither A nor C says this; B named it only as a risk with an open question. The merged spec must decide it before LC3: either the status view (A's REQ-A20, B's per-project rows) shows `run_mismatch` as "no coordinator here, expected", or the watcher runs only where a Run exists. Otherwise the health check the owner reads after `go wake` is red by design and hides real faults. This is a design choice, not an owner decision among the three.
2. **Tested A's round-2 claims. All four hold.** `tests/coord_watch/test_send.py:93-94` asserts `--from coord-watch` once, and `:98-101` pins `WATCH_FROM`; `coord_watch/module.py:150` carries the comment "100 (sweep) + 60 + 30 overhead = 190 s of the 240 s tick" and `:157` `needs=("sweep",)`; `engine status` declares only `--root` (`engine/cli.py:173-183`). A's "about 195 s per project" in its A-009 vote I did not verify.
3. **The empty-root path ends `run_mismatch` on this machine** (section 1, item 8).
4. **Existing coverage of 1443** (section 1, item 9): the live-shaped seed and the `outside root` negative exist at module level.
5. **The degraded-tick half of REQ-B03 is already pinned at engine level for the watcher** (`tests/engine/test_quiet_tick.py:330`: `last_complete_scan_at is None` after incomplete ticks). What stays untested is the real quiet sweep through `run_tick` (X-003), since that file's sweep is a stand-in.

#### 4. What the merged specification takes from each variant

**From A (the base):** id scheme (S-001); requirement table naming a test and a command (S-002); REQ-A09 with the "live target" grep (S-006); step table with gate, pass check and rollback for steps 0 to 8 (S-007, S-009); invariants I1 to I5 (S-008); D-1 read-only diagnosis first (U-001, C-004); REQ-A03 real quiet-sweep tick (X-003); REQ-A05 one-wake test, extended to assert what `engine status` shows for the other projects (C-017); REQ-A20 text view (X-005); WC-16 removal naming `asks outstanding --if-changed` (C-008); REQ-A23 (C-009); guide `:7`, `:9` fixes (C-019); step 0 checks 989, 1443 and PR 1563 in the host build (A-008); REQ-1347003 edits only after the owner's go (X-010). REQ-A02 moves to an owner-ruling branch; REQ-A22 is dropped.

**From B:** cause chain RC1 to RC7 in its own section (C-001, S-004, U-007), citing the existing 1443 tests instead of asking for new ones; complete-scan seed rule kept (X-001); no inbox source (X-006, U-013); per-project `engine status` rows (U-010) with `run_mismatch` shown as expected; delete `runbook.md:96`, correct `:100` (X-008, U-011); runbook agreement pin in `tests/engine/test_runbook.py` (C-006, U-015); fail-first only for tests of new behaviour; REQ-B01 reduced to one engine-level case; REQ-B02 only if step 6 still shows `not_seeded`; the question of which projects should run the watcher (U-014), now with section 3 evidence.

**From C:** `--module coord_watch` as the only form of `go wake` (X-007, C-012); the boot writer keeps the module selection and LC9 compares the whole line (X-012, C-011); LC9 at the next owner-authorized restart (X-011); separate checked runner for pull-request reads, partial pages mean unknown coverage (X-009, U-018, U-019); delivery rules only as regression pins (C-013, U-020); never reset state to turn health green (U-024); the PR 1358 question (U-021); safety escalations stay visible under the no-change rule (C-018).

The owner's three open decisions (field-report scope, `go wake`, retiring the in-chat prompt) stay open.

#### 5. Positions

```positions
POS | S-001 | A | Clean prefix; B's conditional ids clash with variant C
POS | S-002 | MERGE | A's table plus fail-first for new behaviour only
POS | S-003 | B | file:line cites plus confidence per cause point
POS | S-004 | B | Root cause belongs in its own section
POS | S-005 | A | Code change only when diagnosis demands it
POS | S-006 | A | REQ-A09 keeps REQ-1347004, grep on live target
POS | S-007 | A | Gate, pass check and rollback per step
POS | S-008 | MERGE | A's invariants plus C's never-reset-state rule
POS | S-009 | A | Rollback for every live step including step 0
POS | S-010 | MERGE | A's guide lines plus B's runbook :96 and :100
POS | S-011 | MERGE | Union of open questions; owner decisions stay open
POS | S-012 | A | Real repo-relative names, no placeholders or absolute paths
POS | C-001 | B | Cause chain with 1443-never-ran-live finding is strongest
POS | C-002 | MERGE | A03 real quiet sweep plus C's publication case
POS | C-003 | MERGE | A's text view plus B's per-project rows, run_mismatch marked
POS | C-004 | MERGE | A's D-1 first, B's kept guard, existing 1443 tests
POS | C-005 | MERGE | A's owner-go comment plus C's PR 1358 question
POS | C-006 | MERGE | A's :7 :9 fix plus B's runbook test pin
POS | C-007 | B | changes.py mutes bootstrap; delete runbook :96
POS | C-008 | A | Remove clause and name asks outstanding --if-changed
POS | C-009 | A | REQ-A23 bars unmuting decisions without owner ruling
POS | C-010 | MERGE | B's no inbox source, C's checked pull-request runner
POS | C-011 | C | Boot writer must keep module selection
POS | C-012 | C | No flag starts asks; use --module coord_watch
POS | C-013 | A | Built delivery stays in code; C's rules as pins only
POS | C-014 | MERGE | A's step table with C's module and scope steps
POS | C-015 | MERGE | A's suite order, scoped fail-first, C's edge cases
POS | C-016 | MERGE | All three risk lists are real and distinct
POS | C-017 | MERGE | A05 test plus status view for projects without a Run
POS | C-018 | MERGE | One sentence plus C's visible safety escalations
POS | C-019 | A | Guide :7 and :9 misstate the host today
POS | X-001 | MERGE | Keep complete-scan rule; D-1 first; A02 only on ruling
POS | X-002 | B | git fails outside a repo, giving run_mismatch not not_seeded
POS | X-003 | B | Stand-in sweep; real quiet path through run_tick untested
POS | X-004 | B | engine status already prints status and reason_code
POS | X-005 | A | No second file; show state.json facts in text view
POS | X-006 | B | No inbox source; coordinator's own wait covers inbox
POS | X-007 | C | registry holds asks; only --module coord_watch is safe
POS | X-008 | B | Mute and test settle it; delete stale sentence
POS | X-009 | C | Allowlist has only orca and git slots
POS | X-010 | A | Issue restatement is a GitHub write needing owner go
POS | X-011 | C | LC9 waits for next owner-authorized restart
POS | X-012 | C | Template restores sweep-only line; compare whole line
POS | A-001 | QUALIFY | True for 2026-12-15 record; today's rows unknown until D-1
POS | A-002 | QUALIFY | Code path verified; host coverage near budget unverified
POS | A-003 | QUALIFY | test_send.py pins argv in tree; host build checked at step 0
POS | A-004 | REJECT | No flag also runs asks per registry and _with_needs
POS | A-005 | QUALIFY | True where a Run exists; elsewhere run_mismatch reads unhealthy
POS | A-006 | REJECT | Template writes sweep-only line, runbook.md:112
POS | A-007 | REJECT | LC9 happens only at next restart, runbook.md:127
POS | A-008 | QUALIFY | Step 0 confirms 989, 1443 and PR 1563 in build
POS | A-009 | QUALIFY | Budget holds in code; workspace scan time unmeasured
POS | A-010 | QUALIFY | Order right; keep in-chat prompt until LC4 and LC9 pass
```

### Variant C Rebuttal


#### Rebuttals
1. **Repeating built delivery behavior: holds.** Keep C's delivery rules as regression checks, not another delivery specification (delivery integrity, C-013; scope, S-005). Saving before sending already exists in [the delivery implementation](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/pending.py#L422-L432).
2. **Duplicate liveness storage: the technical criticism holds; omission no longer does.** My Round 1 concession must change. The owner said, "Decision 1: yes, everything belongs in this issue"; the [scope record](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/owner-answers.md#L7-L27) explicitly includes a liveness file. Keep it as a derived view, not independent health truth (liveness, C-003/X-005).
3. **Weak proofs, prose requirements and checkout-specific commands: hold.** C names suites rather than individual checks and embeds this checkout in commands ([original requirements and checks](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/adversarial/adversarial/blind/variant-C.md#L17-L75)). Adopt A's table and portable acceptance commands, with B's evidence grading (proof quality, S-002/S-003/S-012).
4. **Leaving contract wording undecided: holds.** Remove the obsolete decision-wake promise. The [detector's documented rule](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/changes.py#L19-L23) names one change-only decision display (contract correction, C-008). Wider question observation must not silently restore a duplicate relay.
5. **C's safeguards are useful but its seed policy needs no fix: countered.** Both rebuttals retain C's sender isolation, restart selection and incomplete-page guards. However, all three variants now need a planned seed-block fix and test, not another wait for permission (first baseline, C-004/X-001).

#### Updated assessment
A remains the best document frame, not the unchanged technical answer. B's separation of historical cause from current evidence improves the diagnosis. Its [existing-test concession](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/adversarial/adversarial/debate/round2-B.md#L25-L33) is right: [the seed fixture](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/tests/coord_watch/test_module.py#L382-L437) already exercises removed contracts and rejects an outside-project row. It contains 13 worker rows and 14 contract-source entries, not 14 worker rows. Existing coverage is useful, but is not an exact reproduction of every reported host row.

Both rebuttals now need three reversals: no more waiting for the scope answer, no omission of the inbox or liveness file, and no leaving the seed fix optional. B's closing claim that the decisions remain open conflicts with [the new planning input](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/owner-answers.md#L14-L29). Reported sending and retirement are not verified completion evidence.

#### New evidence
**B's health finding passes an executable check.** Using UV with dependency updates and network access disabled, I loaded the actual state-completion and health functions into memory, without importing the application. Assertions passed: a degraded target-mismatch attempt records completion time, leaves complete-scan time absent, and displays unhealthy. This checks [completion behavior](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/state.py#L250-L278) against [health interpretation](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/cli.py#L134-L145), not the full engine or host.

**B's proposed remedy is unsafe if applied to every target mismatch.** A new source-structure assertion passed: [the target-selection branch](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/module.py#L96-L127) gives missing, ambiguous and unreadable targets the same reason. Its detailed explanation is in the output, but [the saved attempt record](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/state.py#L89-L105) has neither that detail nor the output payload. Therefore a status-only rule cannot safely mark every mismatch as expected. Distinguish proven absence from lookup failure before displaying "not applicable"; ambiguity and unreadable evidence remain faults (project health, C-003/C-017).

#### Final merged specification
- **Document frame:** take A's requirement tables, rollback columns and chain-map proof; B's cause section and evidence levels; C's durable-state protection. Promote every formerly conditional requirement to required scope, not optional follow-up (structure, S-001-S-011).
- **First baseline:** take A's diagnosis and fix intent, B's realistic inputs and rejection cases, C's refusal to invent evidence. Require a failing reproduction of the remaining old-finished-worker block, then a narrow fix and engine-level proof. Two unchanged unread observations alone cannot prove a worker finished. Preserve blocking for active unread workers, outside-project evidence and source gaps. [Existing exemptions](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/observation.py#L208-L261) are narrow, not a reason to omit the requested fix (seeding, C-004/X-001).
- **Liveness:** retain C's required atomic file, derived from existing attempt records. Add A's readable timestamps and B's per-project view. Test quiet, degraded, interrupted, stale and failed-file-write cases; never advance complete-scan health because the liveness file was written (health, C-003/X-004/X-005).
- **Sources:** retain inbox and open-pull-request observation from C, with A's separate source files. Take B's feedback-loop warning, not its removal of an approved source. Require Run-pinned non-consuming reads, exclusion of watcher wakes, stable identities and complete paging. Failed pages cannot prove deletion. Pull-request commands need an explicitly checked boundary because [the current command contract](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/contract.py#L29-L36) has only Orca and git slots (source safety, C-010/X-006/X-009).
- **Questions and silence:** require question observation, reconcile it explicitly with the existing decision-display mute, and prevent duplicate alerts. Take A's pinned contract sentence and C's exception: no routine no-change chat, but genuinely new questions and safety escalations remain visible. Persistent unanswered questions must not generate repeated unchanged chatter (question behavior, C-008/C-009; silence, C-018).
- **Cutover:** keep C's watcher-only module selection and restart check of scope plus selection. Verify reported activation and retirement rather than repeating them. A delivered message alone does not prove handling. Record handled-wake and prompt-retirement evidence; defer restart evidence until a real authorized restart. Workspace-cron implementation belongs to the other worker, while this spec retains its acceptance dependency. No host mutation is authorized by this debate (deployment, C-011/C-012/C-014/X-011/X-012).
- **Proof and documents:** merge A's quiet real-sweep and project-isolation tests, B's degraded and document-agreement checks, and C's publication-failure, delivery-replay and partial-source cases. Fail-first applies to changed behavior, not existing regression pins. Correct bootstrap wording: [ordinary seeding is silent](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/changes.py#L173-L206). Reconcile historical host claims with verified new evidence, never replace them with unchecked relay claims (tests and records, C-002/C-005-C-007/C-013/C-015-C-019).

I did not inspect the host or run the full suites. Host activation, handling, retirement and persistence remain unverified here.

#### Positions
```positions
POS | S-001 | A | Use one clear requirement prefix without variant collisions
POS | S-002 | MERGE | Named proofs; fail-first only for changed behavior
POS | S-003 | B | Direct citations and explicit confidence separate evidence from inference
POS | S-004 | B | Give the cause chain its own section
POS | S-005 | MERGE | Widened scope and seed fix are required, delivery remains regression-only
POS | S-006 | A | Keep explicit chain-map acceptance with meaningful target checks
POS | S-007 | A | Gate, pass check and rollback belong together
POS | S-008 | MERGE | Named invariants plus durable-state protection
POS | S-009 | A | Every live step needs a safe rollback
POS | S-010 | MERGE | Combine exact document corrections and agreement checks
POS | S-011 | MERGE | Close answered questions; retain unresolved implementation and host facts
POS | S-012 | A | Portable acceptance commands, real names, no placeholders
POS | C-001 | MERGE | B supplies historical mechanism; new host claims need verification
POS | C-002 | MERGE | Real quiet sweep, degraded attempts and publication failures
POS | C-003 | MERGE | Required derived liveness file plus readable per-project status
POS | C-004 | MERGE | Diagnose then fix retired-worker blocking, with a failing reproduction
POS | C-005 | MERGE | Substantive contract correction; clarify historical acceptance without unauthorized issue edits
POS | C-006 | MERGE | Correct contradictions and pin agreement with a test
POS | C-007 | B | Delete the obsolete ordinary-seed bootstrap promise
POS | C-008 | A | Remove obsolete decision-wake clause and name existing display
POS | C-009 | MERGE | Required question observation must reconcile, not silently reverse, muting
POS | C-010 | C | Required inbox and pull-request sources need narrow reads
POS | C-011 | C | Verify scope and module selection across boot
POS | C-012 | C | Select watcher dependencies without enabling the question sender
POS | C-013 | MERGE | Keep delivery regression pins, not duplicate implementation requirements
POS | C-014 | MERGE | Verify reported completed steps; coordinate external workspace-cron dependency
POS | C-015 | MERGE | Targeted new tests plus existing regression and failure cases
POS | C-016 | MERGE | Keep project, budget, feedback-loop and incomplete-source risks
POS | C-017 | MERGE | Test isolation; distinguish expected absence from failed target discovery
POS | C-018 | MERGE | Silence routine repeats; preserve genuinely actionable questions and escalations
POS | C-019 | MERGE | Preserve dated history; verify reported current state before rewriting
POS | X-001 | MERGE | Fix retired-worker blocking without treating stable unreadness as completeness
POS | X-002 | MERGE | Recorded cause was unread workers; folder failures require precise boundaries
POS | X-003 | B | Existing engine test substitutes the sweep; add real-path proof
POS | X-004 | B | Existing record exposes attempts; text timestamps still need improvement
POS | X-005 | MERGE | Owner requires file; derive it from authoritative attempt records
POS | X-006 | C | Include approved inbox source with non-consuming reads and self-wake exclusion
POS | X-007 | C | Removing selection includes unrelated question sender
POS | X-008 | B | Ordinary seed is silent; correct obsolete documentation
POS | X-009 | C | Pull-request reads need an explicit checked command boundary
POS | X-010 | MERGE | Scope approval does not itself authorize rewriting issue acceptance
POS | X-011 | C | Restart evidence belongs to the next authorized restart
POS | X-012 | C | Presence alone fails; preserve watcher selection and scope
POS | A-001 | QUALIFY | Historical cause stands; current rows and reported recovery remain unverified
POS | A-002 | QUALIFY | Quiet success needs complete coverage and successful latest publication
POS | A-003 | QUALIFY | Sender arguments are pinned locally; deployed build still needs verification
POS | A-004 | REJECT | Removing selection also enables the question sender
POS | A-005 | QUALIFY | Require unique project target; classify absence separately from lookup failure
POS | A-006 | REJECT | Workspace template alone does not prove watcher persistence
POS | A-007 | REJECT | Later restart evidence cannot be promised in earlier cutover work
POS | A-008 | QUALIFY | Verify deployed muting and exemption fixes, not merely command availability
POS | A-009 | QUALIFY | Budget constants do not prove complete scans under real load
POS | A-010 | QUALIFY | Retirement reported done; verify handling and fallback instead of repeating gates
```

## Round 2.5: Invariant Probe

Full table: `invariant-probe.md` (29 findings; 21 UNADDRESSED: 9 HIGH, 12 MEDIUM). Nine HIGH rows blocked convergence: INV-001, 016, 020, 021, 022, 023, 024, 026, 028.

## Round 3: Final Arguments

### Variant A Final Position


#### 1. Probe claims I tested against the code

1. **INV-016 holds.** `send_wake` puts the whole payload into one `--payload` argument (`coord_watch/send.py:54-55`), the payload holds every change (`pending.py:132-140`), an `OSError` becomes `UNCERTAIN` (`send.py:64-65`), and a stored slot is resent first, unchanged, on every tick (`pending.py:347-349`).
2. **INV-001 holds.** Under `--root` the worker copies the caller's environment (`engine/worker.py:397`), so a hand tick keeps its Orca identity and binds to one Run; with no identity the sweep falls back to ledger Runs minus those idle over 7 days (`sweep/commands.py:586-601`). `observe` only checks that `scope.runs` is a list of strings (`observation.py:307-309`).
3. **INV-023 holds, and is worse than stated.** `MODULES` holds `sweep`, `asks`, `coord_watch` (`engine/registry.py:13-17`), and `--module` filters only when given (`engine/cli.py:101-113`). The ask relay's own header says its automation was retired by issue 1399, yet a bare tick still runs it and sends each unrelayed ask (`asks/module.py:1`, `:14-16`).
4. **New evidence on INV-021.** The repo's existing observer forbids `--peek` and `inbox` in every Orca call it makes (`observe/adapter.py:34-49`). An inbox source therefore has no checked, non-consuming read today.
5. **NR-1 has a built precedent.** A new row first seen in a terminal ask is stored silently and announced later (`coord_watch/changes.py:286-291`). The class names are fixed in `sweep/models.py:117-126` ("waiting on a person", "stalled (proved)", "finished", "could not determine", and others).

#### 2. Resolutions

**INV-001 (hand tick and cron tick scan different Run sets): FIX.** One scope source for every tick: the `--root` worker drops `ORCA_AGENT_SESSION_ID` and `ORCA_TERMINAL_HANDLE`, as the workspace path already does. Re-seeding is not needed: the 100+ row wake already moved the baseline to the ledger scope, and C's never-reset-state rule stands.

**INV-016 (one huge argument can wedge the watcher): FIX.** Cap the wire payload; keep the full list in state. Uncapped, one large burst becomes a permanent `send_uncertain`.

**INV-020 (new sources against the seed guard): FIX.** Pull-request and inbox read failures must not block the first baseline. Only the worker list and ask transcripts block it, as today (`observation.py:315-318`). A source first read after the seed is absorbed silently, so its open items are not announced as new.

**INV-021 (inbox feedback loop; consensus row against the owner): FIX.** The owner put the inbox in scope (`owner-answers.md:14`). I withdraw my X-006 vote for B; the consensus row is void. The inbox source is add-only: an acknowledgement that removes a message is never a change, and messages sent from `coord-watch` or `ask-relay` are excluded. Because `observe/adapter.py:34-49` bans `inbox` and `--peek`, the plan must name a non-consuming read and add it to a checked command boundary. If none exists, the inbox source is recorded as blocked. It is never built on a consuming read.

**INV-022 (the watcher cannot report its own failure): FIX for the case it can reach, the rest moves to INV-028.** When the Run is known and the watcher stays `not_seeded` for three ticks (`HEALTH_LIMIT`, `changes.py:46`), it sends one self-fault notice per fault episode, outside the pending slot. `run_mismatch`, a refused send and a stopped cron cannot send at all, so those are INV-028's job.

**INV-023 (live line runs the ask relay): FIX.** The first live step reads the installed line. If it lacks `--module coord_watch`, it is replaced with the watcher-only form (X-007), and every ask-relay send already made is listed from the tick log and the asks module record. This applies consensus row X-007 to a host fact; decision (b) stands.

**INV-024 (reboot drops the hand line, prompt already retired): ACCEPT-RISK.** The owner retired the prompt and gave the boot line to Coder issue 725. Both answers stand. Until 725 ships, a reboot silences the watcher. Recorded: the runbook's LC9 row says the hand line dies at boot. Mitigation: INV-028's start-up read, because a reboot is exactly when the coordinator session restarts.

**INV-026 (the seed fix may not be what decides the cron line): FIX.** Acceptance must prove the cron line seeds, not only a unit test. The exemption must name a predicate: a settled row proved ended by this tick's complete Run worker list. Two unchanged unread observations are not proof (C). Budget gaps and active unread workers still block.

**INV-028 (nobody reads the liveness file): FIX.** Name one reader. The contract text this plan writes (decision (c)) makes the coordinator run `engine status --json` once whenever its session starts or resumes, and report any unhealthy module to the owner. A start-up read is not a recurring prompt, so the retired prompt stays retired. A cron stop between restarts is a recorded residual risk.

**NR-1 (start-up noise): FIX.** Reuse the terminal-ask deferral. A new row classed "could not determine" is held out of the baseline with its first-seen time. Grace period: 600 s. That is two 300 s watcher cycles, so the third look decides, and it matches `HEALTH_STALE_S`. The held row wakes as `new_row` when it becomes "waiting on a person", "finished" or "stalled (proved)", or when an ask appears. It also wakes when it is still "could not determine" at 600 s, so a real change is never lost. If it reaches any other class (for example "working"), it joins the baseline silently, so later changes wake as they do today. The first seed stays silent. NR-1 covers new rows only; narrowing wakes for existing rows would exceed the note.

#### 3. Final position

**I concede:**
- X-006 to C, because of the owner's scope answer. I add C's exclusion of watcher-sent messages and require the add-only rule above.
- X-005 to C's derived liveness view, because the owner asked for a liveness file. It is written from `state.json`, never as a second source of health truth, and INV-028 names its reader.
- X-001 to C: the seed fix is CORE, not an owner-ruling branch. REQ-A02's branch is gone.
- A-010: my "keep the in-chat prompt until LC4 and LC9 pass" is overtaken by decision (c). INV-024 records the gap instead.

**I still disagree with:**
- B, where it treats `run_mismatch` as "expected" in status. C is right that missing, ambiguous and unreadable targets share one reason. The marker must wait for a schema field that records proven absence (INV-008).
- C, where its liveness file would move the health stamp. Only a complete scan moves it.
- Both, on leaving the host build check out of step 0. Step 0 must also check issues 989 and 1443 and PR 1563, and, from INV-023, the module set of the installed line.

**Owner questions left open, not decided here:** crediting PR 1358; whether any project besides the coordinator's should run the watcher.

#### 4. Resolutions block

```resolutions
RES | INV-001 | FIX | Every engine tick, --root included, drops ORCA_AGENT_SESSION_ID and ORCA_TERMINAL_HANDLE before the worker starts, so hand and cron ticks scan the same ledger Run set; D-1 records the host baseline's scope.runs. | proof: tests/engine/test_worker.py::test_root_tick_drops_orca_identity
RES | INV-016 | FIX | The wire payload carries at most 50 changes plus a count of the rest; the full list stays in watch.json; a burst of 5000 new rows yields a payload under 32 KiB and a send that is accepted. | proof: tests/coord_watch/test_pending.py::test_large_burst_payload_is_bounded
RES | INV-020 | FIX | Pull-request or inbox read failure never blocks the first seed; only worker-list and ask-transcript gaps do. A source first read after the seed joins the baseline silently. A failed page never yields row_gone. | proof: tests/coord_watch/test_changes.py::test_late_source_seeds_silently and ::test_source_failure_does_not_block_seed
RES | INV-021 | FIX | Inbox source is add-only: acknowledgement removal is never a change; messages from coord-watch or ask-relay are excluded; read must be non-consuming and in a checked command boundary, else the inbox source is recorded blocked. | proof: tests/coord_watch/test_changes.py::test_inbox_ack_is_not_a_change and ::test_own_wake_excluded
RES | INV-022 | FIX | With a known Run, three consecutive not_seeded ticks send one self-fault notice per episode outside the pending slot; run_mismatch, refused sends and stopped cron are covered by INV-028. | proof: tests/coord_watch/test_module.py::test_not_seeded_three_ticks_sends_one_notice
RES | INV-023 | FIX | First live step reads the installed engine line; a line without --module coord_watch is replaced by the watcher-only form, and every ask-relay send already made is listed from the tick log and asks record. | proof: crontab -l shows exactly one engine line containing --module coord_watch; engine status shows no asks attempt after the change
RES | INV-024 | ACCEPT-RISK | Owner retired the prompt and gave the boot line to Coder 725; until it ships a reboot silences the watcher. Runbook LC9 records this; the INV-028 start-up read is the mitigation. | proof: runbook LC9 row text pinned by tests/engine/test_runbook.py
RES | INV-026 | FIX | Seed exemption covers a settled row proved ended by this tick's complete Run worker list; budget gaps and active unread rows still block; acceptance needs a cron-origin tick in the cron log recording coord_watch seeded or quiet. | proof: tests/engine/test_quiet_tick.py::test_host_shape_seeds_through_run_tick plus cron log line
RES | INV-028 | FIX | The contract text requires the coordinator, at each session start or resume, to run engine status --json once and report any unhealthy module to the owner; a cron stop between restarts is a recorded residual risk. | proof: tests/engine/test_runbook.py pins the contract sentence
RES | NR-1 | FIX | A new row classed could not determine is held silently for 600 s; it wakes on becoming waiting on a person, finished or stalled (proved), on an ask, or at 600 s; other classes join baseline silently. | proof: tests/coord_watch/test_changes.py grace, 599/600 s boundary and per-class cases
```

### Variant B Final Position


#### 1. Claims I tested against the code

1. **INV-016 holds, and the probe's detail is slightly off.** The whole change list rides in one `--payload` argument (`coord_watch/send.py:54-55`), and an `OSError` becomes `UNCERTAIN` (`send.py:64-65`). After a failed resend the slot is not kept identical: it is rebuilt as a superseding event from this tick's changes plus the kept obligations (`pending.py:363-404`). Obligations are de-duplicated by kind and row (`pending.py:213-224`), so the payload never shrinks. A payload too big once stays too big.
2. **The body already hides safety changes today.** Changes are sorted by `KIND_ORDER`, which puts `new_row` before `class_changed`, `row_gone` and `watch_degraded` (`changes.py:48-57`, `:128-131`), and the body shows the first 20 lines only (`pending.py:122-131`). In a 100-row burst like the host's first wake, a row turning "waiting on a person" lands in "and N more". A's cap of "the first 50 changes" would cut it from the payload too.
3. **A's INV-022 fix has nowhere to count.** `not_seeded` returns before any state is written; the code says "the counters cannot live in a file that does not exist" (`pending.py:467-472`). `HEALTH_LIMIT` (`changes.py:46`) counts unusable observations, not `not_seeded` ticks. The engine record does keep a consecutive `failure_count` and `reason_code` (`engine/state.py:89-105`, `:270-274`).
4. **A's INV-001 "D-1 records the baseline's scope.runs" cannot be read.** The watcher state stores `epoch`, `seq`, `run`, `root` and `window`, no Run set (`coord_watch/state.py:35-39`). The identity drop is right: the workspace path drops `ORCA_IDENTITY` (`engine/workspace.py:141-142`); `--root` does not (`engine/worker.py:397`).
5. **INV-023 holds, with more side effects than A lists.** Besides sends, the ask relay appends `asked` events to the decision ledger and copies sources into the Coordinator folder (`asks/module.py:18-21`).
6. **INV-021.** The `inbox` and `--peek` ban is the observer's (`observe/adapter.py:34-49`); the watcher's allowlist is one send plus `run-list` and a git read (`coord_watch/policy.py:31-76`). Neither has a non-consuming inbox read.

#### 2. Resolutions, item by item

**INV-001: AMEND.** Keep the identity drop for `--root`, reusing `ORCA_IDENTITY`. Replace "records scope.runs" with something that can be checked: D-1 lists the baseline row ids that are missing from a cron-origin `latest.json`. A non-empty list is reported to the owner and is never fixed by resetting state.

**INV-016: AMEND.** Cap the payload, but fill it by priority, not by sort order. Every change that is not `new_row` or `bootstrap` goes in first, then new rows up to 50 in total, then a count of the rest. The body uses the same order. Apply the cap in `build_event`, so superseding events stay capped as well.

**INV-020: AGREE.** Stated risk: a pull request opened while its source was down is taken in silently.

**INV-021: AGREE.** I withdraw X-006 (owner scope). Add-only stops an acknowledgement looking like a change; "recorded blocked" is the honest fallback.

**INV-022: AMEND.** Same behaviour, with storage named. The count of consecutive `not_seeded` ticks and the fact that a notice was sent are kept outside `watch.json`, which stays absent. Use the engine record's `failure_count` with `reason_code` `not_seeded`, or a small file beside it. A notice that is not accepted is retried on the next tick until it is accepted, then never sent again in that episode. The test runs through `run_tick`, not the module alone.

**INV-023: AMEND.** Replace the line as A says. The listing must also cover decision-ledger `asked` events and mirror copies, not only sends. The runbook's stage-two form (`runbook.md:88-92`, per the probe) must carry `--module coord_watch`, pinned by `tests/engine/test_runbook.py`, so a copied runbook line cannot restart the relay. Removing `asks` from `MODULES` is the root fix but belongs to issue 1399; I name it as an option only.

**INV-024: AGREE.** Both owner answers stand. The gap is real and recorded.

**INV-026: AMEND.** A's live acceptance cannot happen. The host is already seeded (`owner-answers.md:17`), and C's never-reset rule forbids clearing it, so no cron tick on this host will ever log "seeded". The proof that the fix works must therefore be offline:
- an engine test with the host's 14 rows and their real reasons, run through `run_tick` on a fresh state folder;
- a dry seed: the new build runs `detect` on a copy of the host's cron-origin `latest.json` in a temporary folder, without touching live state.

The live check is only that cron-origin ticks end `success`, not `not_seeded` or `run_mismatch`. An exempted settled row is stored as read with its result unknown, never as `cleaned`, so a contract that becomes readable later still raises `result_changed`.

**INV-028: AGREE.** The start-up read catches a stopped cron, because `engine status` already marks a stamp older than 600 s unhealthy (`engine/cli.py:140-144`).

**NR-1: AMEND.** I keep A's 600 s grace period. The sweep runs at most every 300 s (`coord_watch/module.py:149`), so 600 s means two further scans see the row before a decision. The 240 s hysteresis floor (`changes.py:42-44`) gives only one. Amendments:

1. **Scope.** The note's first sentence also covers a worker the coordinator just started. So a new row wakes at once only if its class is "waiting on a person", "finished" or "stalled (proved)", or it carries an ask. A row classed "could not determine" is held. Any other class ("working", "idle", "fenced", "person session (active)") joins the baseline silently at once.
2. **Stuck row.** A held row that is still "could not determine" when `observed_at` minus its first `observed_at` reaches 600 s or more wakes as `new_row`, even if it is unread. This is the "stuck row" of the note. The existing `stuck_partial` token is only a reason code (`module.py:19-23`) and wakes nobody.
3. **Time.** The clock is observation time, never wall time, because the detector reads no clock (`changes.py:3-7`).
4. **Bookkeeping.** The hold marker joins `_BOOKKEEPING` (`pending.py:228`), so it is never compared as a field. A held row that vanishes is dropped like `entered_in_ask` (`changes.py:337-339`). Stated risk: a worker that starts and ends inside 600 s without a done report never wakes.
5. **Unchanged.** The first seed stays silent, and existing rows are unchanged.

#### 3. Final position

**I concede:**
- X-006 to C, by the owner's answer.
- `run_mismatch` shown as "expected": A and C are right that missing, ambiguous and unreadable Runs share one reason (`module.py:24-25`). The marker waits for INV-008's schema field.
- Step 0 checks issues 989 and 1443 and PR 1563 in the host build, plus (INV-023) the installed module set. I already took A-008 in round 2, so A's "both" does not apply to me.

**I still dispute:**
- A on INV-016 ordering, INV-022 storage, INV-026's live proof and NR-1's scope, as above.
- C, if it keeps a liveness file that moves the health stamp. Only a complete scan moves it (`engine/state.py:253-269`).

```resolutions
RES | INV-001 | FIX | --root ticks drop ORCA_IDENTITY like workspace ticks; D-1 lists watch.json baseline row ids absent from a cron-origin latest.json and reports a non-empty list, never resetting state. | proof: tests/engine/test_worker.py::test_root_tick_drops_orca_identity plus D-1 record
RES | INV-016 | FIX | build_event caps the payload at 50 changes plus a remainder count, every kind other than new_row and bootstrap first; body uses the same order; superseding events stay capped. | proof: tests/coord_watch/test_pending.py::test_large_burst_keeps_class_change_in_payload_and_body
RES | INV-020 | FIX | Pull-request or inbox read failure never blocks the first seed; only worker-list and ask-transcript gaps do. A source first read after the seed joins the baseline silently. A failed page never yields row_gone. | proof: tests/coord_watch/test_changes.py::test_late_source_seeds_silently and ::test_source_failure_does_not_block_seed
RES | INV-021 | FIX | Inbox source is add-only: acknowledgement removal is never a change; messages from coord-watch or ask-relay are excluded; read must be non-consuming and in a checked command boundary, else the inbox source is recorded blocked. | proof: tests/coord_watch/test_changes.py::test_inbox_ack_is_not_a_change and ::test_own_wake_excluded
RES | INV-022 | FIX | With a known Run, three consecutive not_seeded ticks, counted outside watch.json, send one self-fault notice per episode outside the pending slot, retried until accepted; run_mismatch, refused sends and stopped cron go to INV-028. | proof: tests/engine/test_quiet_tick.py::test_not_seeded_three_ticks_sends_one_notice
RES | INV-023 | FIX | First live step reads the installed line; a line without --module coord_watch is replaced; ask-relay sends, ledger asked events and mirror copies already made are listed; runbook stage-two form carries --module coord_watch. | proof: crontab -l check plus tests/engine/test_runbook.py pin
RES | INV-024 | ACCEPT-RISK | Owner retired the prompt and gave the boot line to Coder 725; until it ships a reboot silences the watcher. Runbook LC9 records this; the INV-028 start-up read is the mitigation. | proof: runbook LC9 row text pinned by tests/engine/test_runbook.py
RES | INV-026 | FIX | Settled rows proved ended by a complete worker list are exempt, stored read with unknown result, not cleaned; proof is offline (host-shape run_tick test, dry seed on copied latest.json); live check is cron ticks ending success. | proof: tests/engine/test_quiet_tick.py::test_host_shape_seeds_through_run_tick plus dry-seed record
RES | INV-028 | FIX | The contract text requires the coordinator, at each session start or resume, to run engine status --json once and report any unhealthy module to the owner; a cron stop between restarts is a recorded residual risk. | proof: tests/engine/test_runbook.py pins the contract sentence
RES | NR-1 | FIX | New rows wake at once only if waiting on a person, finished, stalled (proved) or asking; could-not-determine rows wake at 600 s observation time if unchanged; other classes join baseline silently. | proof: tests/coord_watch/test_changes.py per-class, 599/600 s boundary, vanish-in-grace cases
```

```agreement
AGR | INV-001 | AMEND
AGR | INV-016 | AMEND
AGR | INV-020 | AGREE
AGR | INV-021 | AGREE
AGR | INV-022 | AMEND
AGR | INV-023 | AMEND
AGR | INV-024 | AGREE
AGR | INV-026 | AMEND
AGR | INV-028 | AGREE
AGR | NR-1 | AMEND
```

### Variant C Final Position


#### Evidence checked
Two isolated checks of the real source passed, with the send transport replaced and no host changes:

- Both advocates correctly identify the oversized-send path. The [sender, which builds the command arguments](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/send.py#L43-L65), put all changes in one argument and returned uncertainty after an injected launch error.
- The second advocate correctly identifies hidden urgent changes. The [event builder, which prepares the message](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/pending.py#L121-L153), retained 101 changes but hid the last, a waiting-on-person change, behind “and 81 more.” A separate case showed one change alone exceeding 200,000 serialized bytes. Fifty changes is not a size limit.

These are function checks, not suite or host acceptance results. Proposed proof names below are checks to add, not claimed existing tests.

#### Resolutions and reasons
The first advocate gets the operational minimum right: consistent scope, bounded messages, and a named health reader. The second improves priority, persistent fault counting and safe offline proof. I accept those strengths, with these decisions:

1. **Same scan scope (INV-001): accept the second advocate.** Remove inherited session identity and compare saved row identities with a verified cron-origin scan. Different Run sets are not themselves corruption because Runs legitimately change. Never erase the delivered baseline to hide a mismatch.
2. **Oversized messages (INV-016): amend both.** Bound serialized bytes, not just item count. Keep urgent changes first, count omissions by kind, and retain the complete event on disk under its event identity. Acceptance must not discard the only full record. Test one oversized value as well as thousands of rows, including replacement and retry.
3. **Unavailable added sources (INV-020): accept both.** Each source needs its own initialized marker and completeness result. The first complete read joins silently. Explicit risk: items arriving during that source's initial outage are absorbed without notification. Partial pages must not initialize a source or prove disappearance.
4. **Inbox feedback (INV-021): accept both.** Stable message identities, non-consuming reads and excluding own sends prevent acknowledgement loops. A blocked inbox source is reported as blocked, not complete. No consuming-read workaround is acceptable.
5. **Self-fault notices (INV-022): amend both.** The [first-baseline branch, which exits without saving watcher state](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/pending.py#L451-L472), confirms the second advocate's storage objection. Persist the fault episode and notice before sending, retry its unchanged identity after uncertainty, and end the episode only after recovery. Delivery failure still needs the independent reader.
6. **Unwanted question relay (INV-023): accept the second advocate.** Check the installed selection and record sends, ledger writes and copied sources. Do not delete those records or restart that sender by copying an unsafe runbook command.
7. **Reboot gap (INV-024): accept the stated risk, not a claim of uninterrupted coverage.** The [owner's relayed answers, which fix scope and retirement](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/owner-answers.md#L7-L29), say “Decision 1: yes, everything belongs in this issue”, “D2: Yes, include it, issue 725 on Coder should be done as soon as possible”, and “D3: Yes, retire it”. Those answers stay closed; reported host completion remains unverified. Boot persistence belongs to the other worker.
8. **Seed-fix sufficiency (INV-026): amend the second advocate narrowly.** Preserve the [existing unread safeguards, which reject incomplete and outside-project evidence](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/observation.py#L208-L259). Ended lifecycle alone must not waive unrelated failures. Offline engine replay and a copied cron scan prove fresh seeding without clearing live state; actual cron success proves the launch path separately.
9. **Unread health display (INV-028): amend both.** The [status reader, which defaults to the current folder and enumerates every registered module](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/cli.py#L148-L183), must be pointed at the deployed root and state home. Check the selected watcher and its dependencies, not the retired sender. Treat failed reads as faults. Startup-only reading still leaves an explicitly accepted gap between sessions.
10. **Startup noise (NR-1): amend both.** The [coordinator's request, which limits useful wakes](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/coordinator-notes.md#L9-L15), also covers workers that first appear as working. Keep their ordinary transitions silent until an actionable event, rather than silently adding them and later announcing idle. Use 600 seconds of distinct observation time while unknown, approximately two further scheduled looks. Persist the timer across restarts; an ask or done report bypasses startup suppression even while unread. An unanswered row crossing the boundary wakes once, not every tick. Existing pre-cutover rows retain their rules; first seeding remains silent.

#### Final position
I concede priority ordering, offline seed proof and startup health reading. I retain durable-state protection, required inbox observation and derived liveness reporting. Writing that view never advances complete-scan health. I still dispute count-only limits, notices without durable retry identities, broad unread exemptions, wrong-root health reads and delayed startup chatter. I did not inspect the host or run full suites; deployment and reboot coverage remain unproved.

```resolutions
RES | INV-001 | FIX | --root ticks drop ORCA_IDENTITY like workspace ticks; D-1 lists watch.json baseline row ids absent from a cron-origin latest.json and reports a non-empty list, never resetting state. | proof: tests/engine/test_worker.py::test_root_tick_drops_orca_identity plus D-1 record
RES | INV-016 | FIX | Persist full events by identity before sending; retain them after acceptance. Bound every wire argument to 32 KiB with urgent-first previews, at most 50 changes, per-kind omission counts and a full-event reference. Apply limits to replacement events and retries. | proof: test_wire_byte_bounds_and_priority; test_overflow_remains_readable_after_acceptance
RES | INV-020 | FIX | Pull-request or inbox read failure never blocks the first seed; only worker-list and ask-transcript gaps do. A source first read after the seed joins the baseline silently. A failed page never yields row_gone. | proof: tests/coord_watch/test_changes.py::test_late_source_seeds_silently and ::test_source_failure_does_not_block_seed
RES | INV-021 | FIX | Inbox source is add-only: acknowledgement removal is never a change; messages from coord-watch or ask-relay are excluded; read must be non-consuming and in a checked command boundary, else the inbox source is recorded blocked. | proof: tests/coord_watch/test_changes.py::test_inbox_ack_is_not_a_change and ::test_own_wake_excluded
RES | INV-022 | FIX | Three consecutive not_seeded ticks with a known Run trigger one fault notice per episode. Persist count, episode, notice identity and acceptance outside watch.json before sending; retry unchanged until accepted, across restarts. Recovery closes the episode; delivery failure falls to startup health reading. | proof: test_not_seeded_notice_replay_across_restart through run_tick, including uncertain-send and recovery cases
RES | INV-023 | FIX | First live step reads the installed line; a line without --module coord_watch is replaced; ask-relay sends, ledger asked events and mirror copies already made are listed; runbook stage-two form carries --module coord_watch. | proof: crontab -l check plus tests/engine/test_runbook.py pin
RES | INV-024 | ACCEPT-RISK | Owner retired the prompt and gave the boot line to Coder 725; until it ships a reboot silences the watcher. Runbook LC9 records this; the INV-028 start-up read is the mitigation. | proof: runbook LC9 row text pinned by tests/engine/test_runbook.py
RES | INV-026 | FIX | Only settled workers proved ended by a complete worker list may waive missing-retired-contract unreadness; preserve outside-root, cut-show, transcript and budget blockers. Store unknown result, never cleaned. Prove engine replay and copied cron-snapshot seeding; verify live cron success without resetting state. | proof: test_host_shape_seeds_through_run_tick; test_retired_exemption_preserves_blockers; dry-seed and cron-origin success records
RES | INV-028 | FIX | At each start or resume, the coordinator reads engine status for the recorded deployed root and state home; reports unreadable status or unhealthy watcher/dependencies, excluding retired modules. Contract names this reader; cron stops between reads remain an accepted risk. | proof: test_startup_health_uses_deployed_scope; test_startup_health_read_failure; contract-text check
RES | NR-1 | FIX | Newly introduced rows stay silent except waiting-on-person, asks, done reports, finished class or proved stalls; unknown for 600 s of distinct observation time wakes once. Persist timers across restarts; seed silently, discard vanished unannounced rows, and preserve pre-cutover rules. | proof: test_startup_actionable_transitions; test_unknown_599_600_and_restart; test_working_then_idle_silent; test_unread_ask_and_done; test_grace_vanish_and_quiet_seed
```

```agreement
AGR | INV-001 | AGREE
AGR | INV-016 | AMEND
AGR | INV-020 | AGREE
AGR | INV-021 | AGREE
AGR | INV-022 | AMEND
AGR | INV-023 | AGREE
AGR | INV-024 | AGREE
AGR | INV-026 | AMEND
AGR | INV-028 | AMEND
AGR | NR-1 | AMEND
```

## Scoring Matrix

| Diff Point | Winner | Confidence | Votes (A, B, C) |
|---|---|---|---|
| A-001 | QUALIFY | 90% | A=QUALIFY, B=QUALIFY, C=QUALIFY |
| A-002 | QUALIFY | 90% | A=QUALIFY, B=QUALIFY, C=QUALIFY |
| A-003 | QUALIFY | 70% | A=ACCEPT, B=QUALIFY, C=QUALIFY |
| A-004 | REJECT | 90% | A=REJECT, B=REJECT, C=REJECT |
| A-005 | QUALIFY | 70% | A=ACCEPT, B=QUALIFY, C=QUALIFY |
| A-006 | REJECT | 90% | A=REJECT, B=REJECT, C=REJECT |
| A-007 | REJECT | 90% | A=REJECT, B=REJECT, C=REJECT |
| A-008 | QUALIFY | 90% | A=QUALIFY, B=QUALIFY, C=QUALIFY |
| A-009 | QUALIFY | 90% | A=QUALIFY, B=QUALIFY, C=QUALIFY |
| A-010 | QUALIFY | 90% | A=QUALIFY, B=QUALIFY, C=QUALIFY |
| C-001 | B | 70% | A=B, B=B, C=MERGE |
| C-002 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| C-003 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| C-004 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| C-005 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| C-006 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| C-007 | B | 90% | A=B, B=B, C=B |
| C-008 | A | 90% | A=A, B=A, C=A |
| C-009 | A | 70% | A=A, B=A, C=MERGE |
| C-010 | MERGE | 70% | A=MERGE, B=MERGE, C=C |
| C-011 | C | 90% | A=C, B=C, C=C |
| C-012 | C | 90% | A=C, B=C, C=C |
| C-013 | A | 70% | A=A, B=A, C=MERGE |
| C-014 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| C-015 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| C-016 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| C-017 | MERGE | 70% | A=A, B=MERGE, C=MERGE |
| C-018 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| C-019 | A | 70% | A=A, B=A, C=MERGE |
| S-001 | A | 90% | A=A, B=A, C=A |
| S-002 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| S-003 | B | 90% | A=B, B=B, C=B |
| S-004 | B | 90% | A=B, B=B, C=B |
| S-005 | A | 70% | A=A, B=A, C=MERGE |
| S-006 | A | 90% | A=A, B=A, C=A |
| S-007 | A | 90% | A=A, B=A, C=A |
| S-008 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| S-009 | A | 90% | A=A, B=A, C=A |
| S-010 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| S-011 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| S-012 | A | 90% | A=A, B=A, C=A |
| X-001 | MERGE | 90% | A=MERGE, B=MERGE, C=MERGE |
| X-002 | B | 70% | A=B, B=B, C=MERGE |
| X-003 | B | 90% | A=B, B=B, C=B |
| X-004 | B | 90% | A=B, B=B, C=B |
| X-005 | A | 70% | A=A, B=A, C=MERGE |
| X-006 | B | 70% | A=B, B=B, C=C |
| X-007 | C | 90% | A=C, B=C, C=C |
| X-008 | B | 90% | A=B, B=B, C=B |
| X-009 | C | 90% | A=C, B=C, C=C |
| X-010 | A | 70% | A=A, B=A, C=MERGE |
| X-011 | C | 90% | A=C, B=C, C=C |
| X-012 | C | 90% | A=C, B=C, C=C |

## Convergence Assessment

- Round 2 positions: 53 of 53 diff points have a majority winner (at least 2 of 3 advocates); 40 are unanimous; 16 points resolved to MERGE. Alignment 100%, threshold 75%.
- Taxonomy coverage: L1, L2 and L3 points were all voted (diff-analysis tags L1 12, L2 20, L3 35 plus 10 shared assumptions); no forced round was needed.
- Invariant probe gate (Round 2.5): 9 HIGH UNADDRESSED rows blocked convergence at first (INV-001, 016, 020, 021, 022, 023, 024, 026, 028), plus 12 MEDIUM rows (warnings, they do not block).
- Round 3 outcome: all three advocates agree on the type of each resolution: FIX for INV-001, 016, 020, 021, 022, 023, 026, 028 and for the coordinator's NR-1 (noise), ACCEPT-RISK for INV-024 (a reboot silences a hand-installed watcher line until Coder issue 725 ships). The text of each fix is the last advocate's line in `debate/final-resolutions.txt`, which carries the details A and B raised. No probe row was rejected.
- Gate after Round 3: 0 HIGH rows remain unresolved; 1 HIGH row (INV-024) is an accepted, recorded risk. Status: CONVERGED (with INV-024 recorded as accepted risk, reported in the return contract).
- Points still open (owner or host facts, not decidable by code): whether the host build holds the issue 989 and 1443 fixes (A-008); whether Orca offers a non-consuming inbox read (blocks the inbox source if not, INV-021); the coordinator's start-up health read (INV-028) is a one-time read at session start, not a recurring prompt (A's argument; if the owner reads it as bringing the retired prompt back, that is an owner question); the hand-tick scope difference of INV-001 is a hypothesis.
- Unresolved conflicts: none among diff points.
