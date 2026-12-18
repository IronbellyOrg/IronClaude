<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant B (reviewer-2 card) -->
<!-- Merge date: 2026-12-17T22:54:39Z -->

# Merged review of the issue 989 workflow plan (reflect pre-review of the regenerated plan, Tier 2)

## Summary

- Plan: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md` (cited below as `plan:<line>`)
- Spec: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md` (cited as `source.md:<line>`); requirements: `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (cited as `req:<line>`)
- Reviewers: 3 (A = reviewer-1 analyzer, B = reviewer-2 qa, C = reviewer-3 refactorer); merge method: adversarial
- Convergence: 1.000 on disposition after Round 2 (20 of 20 diff points agreed; 9 of 9 probe rows agreed after Round 3)
- Counts: blocking 4 / label_high 0 / medium 9 / note 11
- Numbering: the labels M-1 to M-13 and N-1 to N-11 below belong to this review. The plan and the spec carry the labels M-1 to M-11 and N-1 to N-6 of the previous review (`.dev/reflect/pre-designSpec-20261217205647/adversarial/merged-output.md`; design section 14); a bare "design M-n" in a block below names one of those.
- Coverage record of the base card (not findings): 28 rows (INF-001, 002, 003, 007, 010, 012, 013, 016, 022, 024, 041, 043, 056, 058, 070, 072, 077, 079, 080, 081, 086, 094, 095, 107, 117, 124, 125, 131) were judged delivered by named tasks; one is a gap (INF-049, merged as M-9) and one is label-only (INF-096, merged as N-5). Seven further spec details with no coverage row are delivered by the plan.

## Merged findings

### M-1 Task 17 retire compare position and equality

- Grade: Blocking (Safety, Decision)
- Task: 17 (with Tasks 3 and 15 for the equality definition)
- Classification: Drift
- Claim: Task 17 puts the last copy and refusal before `remove_worktree`, but the source is saved, digested and cleared inside `remove_worktree` before the removal. A writer can append between the hook and the save and between the re-check and the clear, so a retire can succeed with source and mirror unequal (the falsifier of req:193 and req:414). A compare after the clear finds no source.
- Citation: `scripts/worktree_cleanup.py:4352-4379`
- Evidence: plan:244 'put one hook into `_apply_removal`, before `remove_worktree`'. In `remove_worktree` the save is step 1 ('# 1. save', script:4143-4158; the saved set is the untracked and ignored `.dev` files, script:1282-1289, 2014-2015, 3772-3781, so `.dev/decisions/<name>.jsonl` is in it), the re-check compares the live files with the save digests (`_safe_sha(...) != digests[p]`, script:4214-4221) and ends at `steps.append("checked again")` (script:4278), the clear is step 4 ('clear exactly the saved files', `git clean`, script:4352-4368) and the removal is step 5 (script:4370-4379). At script:4370 the source is already deleted, so a compare there fails on a missing source or proves nothing (Round 3 probe INV-001: ACCEPT and BLOCKING from all three advocates; the Round 2 text 'a second compare just before step 5' of A and C cannot work). Two gaps are open: hook to save (the save digests the new bytes and the re-check passes them) and re-check to clear (the clear deletes bytes that exist only in an older save). Probe INV-005 (Round 3: MEDIUM; A QUALIFY, B and C ACCEPT): the copy reads only up to the last LF (plan:217, req:412), so a source that ends in a fragment never equals its mirror byte for byte, and the retire would be refused for ever because `repair` refuses an undamaged source (plan:237). Probe INV-011 (ADDRESSED): `prune --apply` and `retire --apply` both go through `_apply_removal` (script:4962, 5094; 4843-4870), so one wiring point serves both. Round 2: BLOCKING by B and C, MEDIUM by A (raised as Medium by C).
- Fix: Task 17: (1) keep the first `retire-copy` call in `_apply_removal` before `remove_worktree` as a pre-check, because a refusal there comes before the save and before the Orca terminals are closed (script:4143-4188). (2) Add a second call inside `remove_worktree`: `_apply_removal` passes an optional `before_removal` callable (`remove_worktree` has one production caller, script:4862), which `remove_worktree` runs right after `steps.append("checked again")` (script:4278), before the restore of tracked edits (script:4280) and before the clear (script:4352-4368); it runs `retire-copy` again (copy, then compare), and a nonzero exit returns `kept` and removes nothing, the result the other re-check refusals give (script:4256-4262). (3) Keep writers out until the removal: once that `retire-copy` has exited (never while it runs, because each open of the lock file takes its own `flock`, `src/superclaude/cli/engine/state.py:45-51`), the callable takes an exclusive `fcntl.flock` on each `<worktree>/.dev/decisions/decisions.lock` without holding a source and a destination lock together, refuses (`kept`) unless each source's `digest_of` equals its save digest (`digests`, script:4158; compared at script:4218), and holds the lock through the clear and the removal (script:4352-4379); a source only grows, so a digest equal to the save digest proves that the bytes found equal to the mirror are the saved bytes. (4) Define equality as committed bytes: the mirror equals every source byte through the source's last LF, and an unterminated final fragment is not compared and stays in the verified save (req:408, 412, 414); Task 3 states that the reader does not count an unflagged unterminated final fragment as damage, and Task 15 (plan:217) carries the same definition for the compare. (5) Record the placement as a necessary deviation from design section 14.1 M-5, 'before `remove_worktree`' (source.md:336), under req:193 and req:414 (the requirements win on behavior, plan:19). (6) Acceptance (add to plan:249-250): a canned `uv` handler appends a line to the source after the first call (the recording runner answers 127 to a program with no canned reply, `tests/worktree_cleanup/conftest.py:78-88`) and the second call carries it into the mirror; an append between the re-check and the clear, a waiting writer and an attempted source recreation each give refusal before any deletion, or a final mirror and verified save that hold every byte; an exit 2 on the second call leaves the worktree, the source and the saved files untouched; a source that ends in a fragment retires with exit 0 and the fragment is in the save; a removal refused at step 5 after the clear leaves a registered worktree with no source and a mirror, which req:416 reports as `missing_source`, and the failed-removal test asserts that result. (7) State the residual in the task: the last moments between the lock check and `git worktree remove` are covered only by the lock; no plan wording can freeze a file that a writer outside the lock still writes.
- Sources: C:R3-3, A:R1-2 (partly), probe INV-001, probe INV-005, Round 3 stance tables of A, B and C, debate point C-003
<!-- Source: Variant C, R3-3 (new item, base B had no finding on the hook position), merged per Change #1; wording merged from the Round 3 stance tables of A, B and C, with probe INV-001 and INV-005 folded in -->

### M-2 Task 17 repair acceptance names the three exits as alternatives

- Grade: Blocking (Decision)
- Task: 17
- Classification: Drift
- Claim: Task 17's repair acceptance names the exits 0, 2 and 3 as alternatives, so it cannot fail; the spec requires each of exit 0, 2 and 3 to be checked.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:251`
- Evidence: plan:251 '`superclaude asks repair <source> <dir>` runs and exits 0, 2 or 3'; source.md:333 'its acceptance check runs `superclaude asks repair <source> <dir>` and checks exit 0, 2 and 3'. One observed allowed exit passes the plan line, so an implementation that always exits 0 passes. Probe INV-010 (ADDRESSED) found that the three cases match the spec and Task 16 ('A repair never runs on a source that is not damaged', plan:237) and warned that the exit-2 case must come from a refusal of `repair()`, not from a Click usage error (also exit 2). Round 2 and Round 3: BLOCKING by all three advocates, winner B (A had raised it as Medium and noted that a strict reading is Blocking).
- Fix: Task 17, plan:251 and the command sentence at plan:244: replace 'runs and exits 0, 2 or 3' with three isolated command tests. (a) Exit 0: a source with a damaged line, built as raw bytes ending in LF (M-13), is repaired; the source bytes are the valid prefix plus the `repaired` event and the evidence copy holds the original bytes. (b) Exit 2: a source that is not damaged is refused by `repair()` with the source and the evidence directory unchanged; the test gets its exit 2 from that refusal, not from a Click usage error. (c) Exit 3: an unwritable evidence directory, and separately a lock held past its timeout, each give exit 3 without acknowledging success and leave the source byte-identical. Task 17 states what each exit means for `repair` (0 repaired, 2 refused, 3 failure); 'damaged' is the reader's own definition, an unacknowledged problem (M-4).
- Sources: B:A02, A:R1-4, probe INV-010, debate points C-004, X-001
<!-- Source: Base (original, modified): Variant B, A02 kept as the base finding; the meaning of each exit taken from Variant A, R1-4; merged per Change #2, with probe INV-010 and INV-009 folded in -->

### M-3 Task 20 acceptance "no Orca call, no git call" cannot pass

- Grade: Blocking (Decision)
- Task: 20
- Classification: Drift
- Claim: Task 20's acceptance forbids any git call but the same task needs git reads for `coordinator_checkout()`, so the check cannot pass as written; the first replacement wording that was proposed ('the only git use is the read-only `worktree list`') cannot pass either.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:294`
- Evidence: plan:294 ends '(no Orca call, no git call)'; plan:287 'the command runs in the checkout `coordinator_checkout()` returns (Task 3)'; plan:57 'the Coordinator checkout is the one registered checkout on branch `Coordinator` with the same canonical origin identity as `origin_repo_name`' (sources and the checkout come from `git worktree list`), and plan:62 requires the wrong-project case. The replacement wording of A fails too: `origin_repo_name` runs `git remote get-url origin` through `subprocess.run`, not through a runner (`src/superclaude/cli/asks/relay.py:214-221`), and the explicit-root origin read is the `ASK_ROOT_GIT` shape (`src/superclaude/cli/asks/policy.py:27-30`). Round 2: BLOCKING by all three advocates, winner A. Round 3 probe INV-002: ACCEPT and BLOCKING from all three. Sub-point from probe INV-013 (LOW, folded in): the pin test `test_the_git_call_is_seen_here_and_is_the_only_one` reads every `asks/*.py` git literal (`tests/engine/test_callsite_static.py:101-111`) and the misfit check fits them against `GIT` (lines 61-62), so a `git rev-parse --show-toplevel` in `decision_commands.py` (named by req:382) would add a third literal and fail; Task 20's acceptance runs three asks test files and no `tests/engine` file (plan:292), so the first red would show at Task 21's package gate (plan:310).
- Fix: Task 20, replace the last clause of plan:294 with: 'no Orca call and no git stage, commit, push, stash or fetch; its only git calls are the three read-only shapes of Task 3's lookup: `git remote get-url origin`, `git -C <absolute checkout> remote get-url origin` and `git -C <absolute checkout> worktree list --porcelain`.' The test records argv by patching both the git runner given to `coordinator_checkout()` and `subprocess.run` as `relay.py` uses it, asserts that every recorded git argv has one of these shapes, and that no Orca argv appears. The command finds the checkout it runs in by comparing `Path.cwd().resolve()` with the path `coordinator_checkout()` returns, never with `git rev-parse --show-toplevel` (req:382 names that call, but a third git literal fails the pin test); add `tests/engine/test_callsite_static.py` to Task 20's acceptance command (plan:292).
- Sources: A:R1-1, probe INV-002, probe INV-013, Round 3 stance tables of A, B and C, debate point C-007
<!-- Source: Variant A, R1-1 (new item, base B did not raise it), merged per Change #3; the replacement wording is the Round 3 text of probe INV-002, with the INV-013 sub-point folded in -->

### M-4 Task 2 torn_tail acceptance covers first and interior lines

- Grade: Blocking (Decision)
- Task: 2
- Classification: Drift
- Claim: Task 2's acceptance requires the `torn_tail` flag for first and interior lines; the requirements allow it only for a final fragment without LF.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:48`
- Evidence: plan:48 'a torn first, interior and final line each produce the `torn_tail` flag with the right byte offset'; plan:43 limits the handling to a file that 'does not end with LF' (write LF, then a `flagged torn_tail` line naming the fragment), as does source.md:204 ('a torn final fragment'); req:404 makes a malformed terminated line damage (`asks outstanding` exit 3 `damaged_source` until repaired) and req:408 calls only a trailing fragment without LF uncommitted. Flagging a terminated first or interior line as `torn_tail` would acknowledge real damage, so the damaged-source check could stop failing without operator repair; a correct implementation cannot satisfy the acceptance line as written. The line was carried unchanged from the superseded plan (diff point A-001 was accepted as scope). Round 2: BLOCKING by all three advocates, winner B.
- Fix: Task 2, plan:48: replace the clause with two cases. (a) A final fragment without LF is followed by LF and a `flagged torn_tail` line naming the fragment's original byte offset, then the event; a one-line file's first fragment counts as a tail only when it is also the final fragment. (b) A malformed LF-terminated first or interior line gets no flag: it stays an unacknowledged reader problem and `asks outstanding` fails (exit 3 `damaged_source`) until operator repair; appends that do not depend on the fold still work.
- Sources: B:A01, debate point C-014, req:404, req:408
<!-- Source: Base (original): Variant B, A01 kept with its wording, merged per Change #4 -->

### M-5 Task 17 `retire_copy` has no owner task, and the retire surface must be built together

- Grade: Medium
- Task: 17 (with Task 15)
- Classification: Drift
- Claim: Task 17 calls `retire_copy` but no task creates it, and the four retire fixes (M-1, M-5, M-6 and the exit mapping) interlock.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244`
- Evidence: plan:244 '`retire-copy <worktree> [--annotate]` (calls `retire_copy` from `decision_store.py`, which Task 15's `copy_mirror` supports'; source.md:121 lists `retire_copy(source, coordinator) -> CopyResult`; Task 15 adds only `copy_mirror` (plan:217) and Task 16 only `repair` (plan:231). Probe INV-003 (the combined retire surface; ACCEPT by A and C, QUALIFY by B; MEDIUM by all three): `retire_copy` must pass no time reserve, or Task 15's skip gives `mirror_pending` and exit 2 for ever (plan:217; A R1-2); the hash-suffixed mirror name (plan:217) cannot be rebuilt once the source is gone, so the first call must print it; the `--annotate` call must not need the worktree path; the 'allowing exactly' sentence (plan:244) must name two shapes; and Click usage errors also exit 2, the code of 'differ'. The existing refuse list `UNLISTED` has no `uv` shape (`tests/worktree_cleanup/test_runner.py:126-141`), `Runner.check_allowed` ends in a refusal for an unlisted program (`scripts/worktree_cleanup.py:427-454`), and the recording runner answers 127 to a program with no canned reply (`tests/worktree_cleanup/conftest.py:78-88`). Round 2: MEDIUM by all three advocates, winners A and C. Round 3, B: the combined packaging is not another blocking defect.
- Fix: Task 17: create `retire_copy(source, coordinator) -> CopyResult` in `src/superclaude/cli/asks/decision_store.py` in this task and add the file to the files the task edits. It copies with no time reserve (it never returns `mirror_pending`), compares under the source lock, and maps equal, differ and failure to exits 0, 2 and 3; one acceptance line tests those three results. `retire-copy <worktree>` takes the worktree as a plain string (not `click.Path(exists=True)`) and prints `mirror: <file name>` for the mirror it used. `retire-copy <worktree> --annotate --mirror <name>` makes no copy (M-6). Replace the 'allowing exactly' sentence (plan:244): `Runner.check_allowed` (script:427-454) allows exactly these two argv shapes after `uv run --project <the script's own checkout> --no-sync superclaude asks`, with the `--mirror` name matching `[A-Za-z0-9._-]+\.jsonl` and holding no path separator; tests accept each shape and refuse an altered project path, a mirror name with a separator or traversal, and extra arguments; the recording runner needs a canned `uv` reply. The exit-2 test uses a real differing mirror, not a usage error. Add Task 7 to Task 17's `Depends on` line (plan:242), because the annotate step needs the fold.
- Sources: A:R1-2, C:R3-1, probe INV-003, probe INV-022 (ADDRESSED; supplies the Task 7 dependency), Round 3 stance tables of A, B and C, debate point C-001
<!-- Source: Variant A, R1-2, and Variant C, R3-1 (new item, base B did not raise it), merged per Change #5, with probe INV-003 and INV-022 folded in -->

### M-6 Task 17 `--annotate` runs after the removal and must read the open set from the whole fold

- Grade: Medium
- Task: 17
- Classification: Drift
- Claim: `--annotate` runs after the source file is deleted and the plan does not say how it finds the still-open asks or the mirror name; reading only the mirror counts answered asks as open.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244`
- Evidence: plan:244 '`--annotate` runs only after a confirmed removal' and 'for each still-open ask of that source'; plan:63 'a source whose mirror exists but whose source file is gone is reported as missing evidence'; req:416 reports a gone source with a mirror as `missing_source`; req:415 requires one `source_retired` 'for each still-open ask of that source'. A and C proposed to read the open asks 'from the mirror', which probe INV-004 (ACCEPT by all three; B asked for BLOCKING, A and C held MEDIUM; result MEDIUM) shows is too narrow: an ask opened in the retired worktree can already be closed by an `answered` line in `Coordinator.jsonl` (the `answer` command appends there, plan:287) and the mirror holds only its `asked` line, so a mirror-only read writes `source_retired` for answered asks. C R3-2: a removal whose read-back fails returns `failed` after the worktree is gone (script:4394-4396), so 'confirmed removal' must mean that the step `removed the worktree` was reached (script:4387), not only status `removed`. The event id is `source_retired:<ask_id>:<source name>` (req:302), so a rerun adds nothing. Round 2: MEDIUM by all three advocates, winner C.
- Fix: Task 17: '`retire-copy <worktree> --annotate --mirror <name>` runs only after a confirmed removal, meaning the result's steps include `removed the worktree` (script:4387), not only status `removed`. It copies nothing, needs no worktree path, and does not report the retired source as `missing_source`. It takes the open set from the fold of all sources (every registered worktree source, `Coordinator.jsonl` and all mirrors), keeps the asks whose `asked` line is in the named mirror, and writes one `source_retired` for each (id `source_retired:<ask_id>:<source name>`, req:302), so a rerun adds nothing; an ask already closed in `Coordinator.jsonl` gets none.' Acceptance adds one ask answered in `Coordinator.jsonl` before the retire (no annotation) beside one still-open ask (exactly one annotation), a rerun that adds nothing, and the existing 'a failed removal annotates nothing' case (plan:249).
- Sources: A:R1-3, C:R3-2, probe INV-004, Round 3 stance tables of A, B and C, debate point C-002
<!-- Source: Variant A, R1-3, and Variant C, R3-2 (new item, base B did not raise it), merged per Change #6, with probe INV-004 folded in -->

### M-7 Task 15 mirror tokens reach `reason` and `ledger_reasons` untested

- Grade: Medium
- Task: 15 (with Task 12)
- Classification: Drift
- Claim: No check shows that `mirror_pending` and `mirror_diverged` reach the module's single `reason` slot and `ledger_reasons`.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:225`
- Evidence: plan:176 lists `mirror_pending` as '(produced by Task 15)' and Task 12 tests only a relay reason and `ledger_unwritten` (plan:184); Task 15 wires the tokens into `AsksRelayModule.output` (plan:217) but its acceptance runs only `tests/asks/test_decision_rollup.py` (plan:222-225). `output` holds one `reason` slot (`src/superclaude/cli/asks/module.py:128-146`), so nothing proves that the tokens reach `ledger_reasons` or keep the stated order. Probe INV-023 (ADDRESSED) confirms that the fix does not disturb the order (Task 15 runs after Task 12 extended the fixture). Round 2: MEDIUM by all three advocates in both rounds, no unique winner.
- Fix: Task 15: extend `tests/asks/test_module_relay.py` with two cases: a tick whose mirror copy is skipped for time gives `ledger_reasons` containing `mirror_pending`, and `reason` is `mirror_pending` when the relay is healthy; a relay reason plus `mirror_diverged` keeps the relay reason in `reason` and lists `mirror_diverged` in `ledger_reasons`. Add `tests/asks tests/engine -q` to the Task 15 acceptance command (plan:222).
- Sources: A:R1-5, C:R3-5, probe INV-023, debate point C-005
<!-- Source: Variant A, R1-5, and Variant C, R3-5 (new item, base B did not raise it), merged per Change #7, with probe INV-023 -->

### M-8 Task 20 no acceptance line checks `not_coordinator_transcript` in the help and the reference doc

- Grade: Medium
- Task: 20
- Classification: Drift
- Claim: The token `not_coordinator_transcript` must be listed in the command help and in the reference document, and no acceptance line checks either.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:287`
- Evidence: source.md:339 (design M-8) 'The new token is listed in `docs/reference/decision-ledger.md` and in the command help'; plan:287 orders it ('list it in `docs/reference/decision-ledger.md` in a short section on the exit tokens of the commands, and in the command help'), but the criteria at plan:292-296 hold only the transcript pair (plan:295) and the damage cases (plan:296). Round 2: MEDIUM by all three advocates, winner A. The no-code guard extension of probe INV-008 is a separate finding (M-12).
- Fix: Task 20 acceptance: add one criterion: `superclaude asks answer --help` names `not_coordinator_transcript`; `docs/reference/decision-ledger.md` (created by Task 4) has the short section on the exit tokens naming it; a test greps both; `make lint` accepts the document and `tests/asks/test_spec_examples.py` still passes.
- Sources: A:R1-6, debate point C-008
<!-- Source: Variant A, R1-6 (new item, base B did not raise it), merged per Change #8 -->

### M-9 Task 25 the coordinator step of sending the waiting Dispatch reply is not carried

- Grade: Medium
- Task: 25 (with Task 20)
- Classification: Drift
- Claim: No task carries the coordinator-side step that sends the waiting Dispatch reply after the recording; the command cannot send it (no Orca call).
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:173`
- Evidence: source.md:173 'The coordinator then sends any Dispatch reply the worker waits for; the human answer never waits for Decide, scoring or the mirror copy (requirements 10.4)'. Task 20 forbids Orca calls in the command (plan:294) and Task 25 lists the five held contract edits without this sequence (plan:355); req:495 says the coordinator records the owner's chat words 'before it sends the Dispatch reply'. Probe INV-020 (ADDRESSED): one sentence in edit 5 keeps the patch inside the five edits of req:548-556. Round 1: UNRESOLVED; Round 2: MEDIUM by A and C, BLOCKING by B. The grade is Medium because the fix lands in the held Task 25 patch, not in code (settled; not regraded; the base card had Blocking (Missing)).
- Fix: Task 25, plan:355: add to the patch artifact, inside edit 5 (the closing table and binding rules, req:556), one sentence: after `superclaude asks answer` exits 0 the coordinator sends any Dispatch reply the worker waits for through the existing authorized route, and the human answer never waits for Decide, scoring or the mirror copy; give it a pin text as each edit has one, and list it in the artifact's edit list (plan:360). Task 20 acceptance adds one check: the recording command completes with exit 0 while Decide and the mirror copy are unavailable (no Decide or mirror call in the answer path).
- Sources: B:C13, A and C Round 2 dispositions, probe INV-020, debate points C-012, X-003
<!-- Source: Base (original, modified): Variant B, C13 (grade lowered from Blocking (Missing) to the settled Medium; fix home moved from Task 20's documentation to the held Task 25 patch), merged per Change #9, with probe INV-020 -->

### M-10 Task 2 crash between the LF write and the torn_tail flag

- Grade: Medium
- Task: 2
- Classification: Drift
- Claim: Task 2 has no case for a crash between the LF write and the flag write.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:43`
- Evidence: plan:43 'write LF first when the file does not end with LF and then a `flagged torn_tail` line ... write one UTF-8 line plus LF handling short writes, flush and fsync', and req:392 (step 3: LF first, then the `flagged torn_tail` annotation, then the event) make the LF and the flag separate writes. A crash between them leaves `<fragment>LF` with no flag, which reads as damage (req:404) and makes `asks outstanding` exit 3 `damaged_source` until a repair. The outcome fails closed (no lost or wrong answer), so this is a missing crash test, not a wrong behavior. Probe INV-006: Round 3 QUALIFY by all three (A NOTE, B and C MEDIUM; result MEDIUM). C rejected the probe's second remedy ('also flag a bad last line that ends in LF'): it would acknowledge real damage as a torn tail, the error M-4 removes.
- Fix: Task 2: write the LF, the `flagged torn_tail` line and the event as one buffer through the short-write loop, then fsync once; never flag a terminated line. State that a single write is not an atomicity guarantee: a write cut after the LF leaves a malformed terminated line that the reader reports as `damaged_source` (exit 3) and that `repair` restores. Acceptance adds: a write cut after the LF byte, and one cut inside the flag line, each leave a source for which `read_source` reports an unacknowledged problem and `repair` restores the source; a retry preserves every byte and never acknowledges a malformed terminated line without a valid flag naming its offset.
- Sources: probe INV-006, Round 3 stance tables of A, B and C
<!-- Source: Round 2.5 probe INV-006 (new item), merged per Change #10; fix text merged from A (one buffer, fsync once), B (no atomicity promise, operator repair) and C (never flag a terminated line) -->

### M-11 Task 15 first-line damage against the mirror binding after a repair

- Grade: Medium
- Task: 15 (with Task 16)
- Classification: Drift
- Claim: Task 15's first-line binding and Task 16's repair have no stated precedence, so a repaired first line can leave the damaged mirror active.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217`
- Evidence: M-4 routes a damaged first line to `repair`. plan:217 'A mirror is bound to its source by the hash of the source's first line; a reused worktree name with a different first line gets the mirror name `<worktree-name>.<first 8 hex of that hash>.jsonl`', which req:380 says is 'never treated as `mirror_diverged`'. A repaired source with a damaged first line has an empty valid prefix (plan:231 'a replacement holding the valid prefix'), so after repair and replay its first line differs: the `.diverged-` rename (req:413) is never reached, the old mirror, which still holds the bad line, is read as retired history (req:416), and `damaged_source` survives the repair. A second gap (A, C): a renamed `<name>.diverged-<UTC>.jsonl` also ends in `.jsonl` and nothing says that the fold skips it. B's caution: a blanket 'any repair overrides identity' is too broad, because a genuinely reused name may also be repaired. Probe INV-007: Round 3 ACCEPT by A and C, QUALIFY by B (A and C MEDIUM, B BLOCKING; result MEDIUM).
- Fix: Task 15, with the Task 16 acceptance: a `repaired` event in the source takes precedence over the first-line binding. The source's own old mirror is identified by the preserved original (the evidence copy that the `repaired` event names): the mirror under the plain name whose first-line hash equals the first-line hash of that evidence copy is renamed `<name>.diverged-<UTC time>.jsonl` and a fresh copy is written under the plain name; no hash-suffixed mirror is created for the repaired source; a different retired mirror of a genuinely reused worktree name keeps its own history. The fold never reads a `*.diverged-*.jsonl` file as a source or as retired history. Task 16 acceptance adds: a source with a damaged first line is repaired, copied and folded, and then `asks outstanding` no longer exits 3 for it, its questions are back and no hash-suffixed mirror exists; and a reused worktree name still gets its own hash-suffixed mirror.
- Sources: probe INV-007, Round 3 stance tables of A, B and C
<!-- Source: Round 2.5 probe INV-007 (new item), merged per Change #11; fix text merged from A and C (a `repaired` event overrides the first-line binding; the fold never reads `.diverged-` files) and B (tie it to the preserved original, keep unrelated retired histories) -->

### M-12 Task 20 the no-code answer fallback must prove that the fold is complete

- Grade: Medium
- Task: 20 (using Tasks 7, 9 and 12)
- Classification: Drift
- Claim: The no-code fallback ('the only open entry in the whole fold') can name the wrong entry when the fold is incomplete for a reason other than damage.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:287`
- Evidence: design M-6 narrowed the fallback to refuse 'when damage could hide an open entry' (source.md:337; plan:287; req:484). Damage is not the only way that the fold can miss an open entry. When the ledger append fails, the relay is still sent (plan:182) and then without a code, because plan:201 says that 'when the ledger has no `asked` line for the ask (ledger unwritten), omit the code'; the owner cannot name a code, the no-code path is used, and the only recorded open entry is another ask, so the fallback would close the named entry the owner did not mean (C: the harm is the wrong entry, not an unknown one; an ask id absent from the fold is `unmatched`). `Fold.complete` exists (plan:108). `mirror_pending` hides nothing (the fold reads registered sources directly, plan:57) and `coordinator_checkout_*` already stops the command (plan:287), so neither goes in the guard (A, C). Probe INV-008: Round 3 QUALIFY by all three (A and C MEDIUM, B BLOCKING for the no-code extension; result MEDIUM).
- Fix: Task 20: the no-code fallback applies only when the open set is proven complete: it refuses with exit 3 and appends nothing (the open set cannot be read, as design M-6 states) when `Fold.complete` is false (plan:108), when the view carries `cursor_behind`, or when a pending row of the delivery store `asks.json` has no `asked` line in the fold (this covers a relayed ask whose ledger append failed, plan:182). Acceptance adds: one recorded open ask beside one relayed ask whose `asked` line was never written gives exit 3 with nothing appended; a bound-code answer under unrelated damage still succeeds; the no-code answer succeeds again once the fold is complete. A proposed exit 2 `ambiguous` (A) is not used; this text takes exit 3 because the open set cannot be proven (B and C); a reviser who prefers exit 2 must keep one code in the task and the tests.
- Sources: probe INV-008, Round 3 stance tables of A, B and C
<!-- Source: Round 2.5 probe INV-008 (new item), merged per Change #12; fix text merged from A (pending-row check, no `mirror_pending` or `coordinator_checkout_*` in the guard), B (proven coverage, otherwise fail closed) and C (`complete` false or `cursor_behind`) -->

### M-13 Task 3 damage fixtures must be raw bytes ending in LF

- Grade: Medium
- Task: 3 (with Tasks 2, 16, 18, 19 and 20)
- Classification: Drift
- Claim: The damage tests of later tasks can build a fixture that the new append path acknowledges, so they pass without testing damage.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:62`
- Evidence: after M-4 a fragment that is written and then followed by `append` is flagged `torn_tail` and acknowledged (plan:43; req:404, 408). A test of Task 16, 18, 19 or 20 that builds damage that way sees no damage: the repair refuses 'A repair never runs on a source that is not damaged' (plan:237), the fingerprint test ('a damaged source never advances it', plan:266) never meets a damaged source, and 'An answer succeeds when unrelated lines of the ledger are damaged' (plan:296) passes with no damage at all. plan:62 already says 'a malformed terminated line is a problem that makes the reader report damage', which the old Task 2 line (plan:48) contradicted. Probe INV-009: Round 3 ACCEPT by A and C, QUALIFY by B (A NOTE, B and C MEDIUM; result MEDIUM).
- Fix: Task 3 acceptance, one sentence, applying to Tasks 2, 16, 18, 19 and 20: 'A damage fixture is written as raw bytes ending in LF directly, never through `append`, and each damage test first asserts that `read_source(...)` reports at least one unacknowledged problem; a separate fragment-then-`append` fixture proves the acknowledged `torn_tail` behavior and is never the only damage fixture of a failure or repair test.'
- Sources: probe INV-009, Round 3 stance tables of A, B and C
<!-- Source: Round 2.5 probe INV-009 (new item), merged per Change #13 -->

### N-1 Task 15 reserve constant not stated

- Grade: Note
- Task: 15
- Classification: Necessary deviation
- Claim: The task says the reserve is 'a constant stated in the task' but states no value, only a floor of 5 seconds.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217`
- Evidence: plan:217 'starts a source only when at least a named reserve is left (a constant stated in the task, no less than 5 seconds, the NFR-006 figure; M-3)'; source.md:334 allows this ('the NFR-006 figure of 5 seconds is the floor'). Round 2: NOTE by all three advocates (diff points C-006 and X-002), winner A. The executor runs tasks in document order and ignores Depends-on lines (`~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115`), so none of the notes N-1 to N-5 breaks a run.
- Fix: Task 15 names the reserve, for example `MIRROR_RESERVE_S = 10.0` in `decision_store.py` (A proposed 5.0, C 10.0; any value of at least the 5-second NFR-006 floor), and adds one acceptance line that a remaining time just under the reserve skips the source.
- Sources: A:R1-7, C:R3-4, debate points C-006, X-002
<!-- Source: Variant A, R1-7, and Variant C, R3-4 (new item), merged per Change #14 -->

### N-2 Task 14 possible import cycle between `relay.send` and `decision_ingest`

- Grade: Note
- Task: 14
- Classification: Drift
- Claim: Task 14 has `relay.send` read the code from a lookup function of `decision_ingest.py`, which may import `relay`; the plan does not say how the import cycle is avoided.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:201`
- Evidence: plan:201 'read the code from the ledger `asked` event of that ask through a small lookup function of `decision_ingest.py`'; plan:137 (`decision_ingest.py` is the module that reads the sweep payload shape `relay.own_project_asks` and `relay.own_project_keys`); `src/superclaude/cli/asks/module.py:101-103` imports `coord_watch.target` inside the function because 'a top-level import would make the two packages import each other'. Round 2: NOTE by A and C, REJECT by B (result NOTE). The one REJECT vote (B, Rounds 1 and 2) is kept here as a dissent, not as a rejection of the note.
- Fix: Task 14 puts the code lookup in `decision_store.py`, which imports nothing from `relay` (for example `asked_code(source, ask_id)`), or has `relay.send` import it inside the function with a one-line comment, as `module.py:101-103` does for `coord_watch.target`; the task states which.
- Sources: C:R3-6, debate point C-009
<!-- Source: Variant C, R3-6 (new item), merged per Change #14; the REJECT vote of advocate B is kept as a note -->

### N-3 Task 3 test list misses the misfit check at `test_callsite_static.py:61-62`

- Grade: Note
- Task: 3
- Classification: Drift
- Claim: Task 3's list of engine pin tests names lines 101 to 111 of `tests/engine/test_callsite_static.py` but not the asks branch of `misfits` (lines 61-62), which must also accept the new `-C <root> worktree list --porcelain` policy.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:57`
- Evidence: plan:57 names `tests/engine/test_callsite_static.py` ('lines 101 to 111 pin the git literals of `asks/*.py` to two calls'), `test_callsite_inventory.py` (line 38) and `test_registry_modules.py` (lines 56 to 59); `tests/engine/test_callsite_static.py:61-62` fits every `asks/*.py` git literal against `GIT` (`elif argv[0] == "git": fits = shape_ok(GIT, argv[1:])`), checked by the test at line 70, and `GIT` is `ask_module.ASK_READ_GIT` (`tests/engine/test_callsite_inventory.py:38`). Probe INV-024 (ADDRESSED): the gap is caught anyway by the `tests/engine -q` acceptance (plan:64). Round 2: NOTE by all three advocates, winner C.
- Fix: Task 3 adds that the asks branch of `misfits` (`tests/engine/test_callsite_static.py:61-62`, checked by the test at line 70) must also accept the new `-C <root> worktree list --porcelain` policy, without widening `GIT` in `tests/engine/test_callsite_inventory.py`.
- Sources: C:R3-7, probe INV-024, debate point C-010
<!-- Source: Variant C, R3-7 (new item), merged per Change #14 -->

### N-4 Task 17 is large

- Grade: Note
- Task: 17
- Classification: Drift
- Claim: Task 17 holds the retire copy, the retire refusal, `source_retired`, two Click commands, two pins, a docs table and a script hook; after the M-1, M-5 and M-6 rewrites it is larger still.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244`
- Evidence: plan:244 is one paragraph naming `decision_commands.py`, `retire-copy`, `repair`, both pins, `docs/user-guide/cli-groups.md`, the `Runner.check_allowed` entry, the `_apply_removal` hook and four existing test files; plan:253 puts the package 4 gate on this task. Round 2: NOTE by all three advocates, winner C (diff point C-011); C's mandatory split was not adopted.
- Fix: Task 17 may be split into 17a (`retire_copy`, `decision_commands.py` with `repair` and `retire-copy`, both pins, the docs table, `tests/asks`) and 17b (the script allowlist entry, both hook calls of M-1, `tests/worktree_cleanup/test_retire_copy.py`), keeping the package 4 gate (plan:253) on 17b.
- Sources: C:R3-8, debate point C-011
<!-- Source: Variant C, R3-8 (new item), merged per Change #14; the split is optional -->

### N-5 Finding labels missing from tasks

- Grade: Note
- Task: 10 / 14 / 16 / 20 / 21 / 23 / 26
- Classification: Drift
- Claim: Source section 14 says every plan task that follows from it carries the finding id in its text; several affected tasks omit the label of the previous review's notes (form only).
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/source.md:328`
- Evidence: source.md:328 'Every plan task that follows from it carries the finding id in its text'; source.md:349-351 list the Depends-on lines, the watcher-mute dependency and the dashboard read list; plan:229 (Task 16 Depends line), plan:329 (Task 23 dependency, no label) and plan:371 (Task 26 read list, no label). Round 2: NOTE by all three advocates, winner B (diff point C-013); B's card graded it Note (INF-096).
- Fix: Append the labels of the previous review's notes (design section 14.3; N-1 Depends-on lines, N-2 Task 23, N-3 Task 26): N-1 to Tasks 10, 14, 16, 20 and 21 (B listed 10, 14, 20 and 21; Task 16's Depends line at plan:229 follows from N-1 too), N-2 to Task 23 (plan:329) and N-3 to Task 26 (plan:371). Form only, no behavior change.
- Sources: B:C25, debate point C-013
<!-- Source: Base (original): Variant B, C25 kept as the base finding, merged per Change #14 -->

### N-6 Task 20 an unmatched answer next to damage

- Grade: Note
- Task: 20
- Classification: Drift
- Claim: The rule that tells exit 2 `unmatched` (no open ask has that code) from exit 3 (the damage hides the `asked` line) is not stated; the case 'exits 3 when the `asked` line cannot be read' has no way to pass.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:296`
- Evidence: plan:296 'it exits 3 and appends nothing when the `asked` line or the open set cannot be read'; plan:287; req:522 lists `unmatched` ('no open ask has that code or ask id; nothing is written') among the exit 2 tokens. A destroyed `asked` line cannot be tied to an ask id, so the named ask looks absent and the command exits 2. Probe INV-012 (LOW, UNADDRESSED; put straight into the merged output as a note).
- Fix: Task 20 states that an `unmatched` result (no open ask has the code) while unacknowledged damage exists anywhere in the ledger is exit 3, not exit 2, because a destroyed `asked` line cannot be tied to an ask id.
- Sources: probe INV-012
<!-- Source: Round 2.5 probe INV-012 (new item), merged per Change #15 -->

### N-7 Task 17 unbounded `prune --apply` hook

- Grade: Note
- Task: 17
- Classification: Drift
- Claim: The retire hook runs `uv run` once per worktree with ledger sources and nothing bounds its run time.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244`
- Evidence: a search for `timeout` in `scripts/worktree_cleanup.py` finds no match, so one hung `uv run` in the retire hook blocks the run and keeps the repo lock held (`_apply_removal` takes the lock, script:4857-4870), and the weekly automation is planned to add `--apply`. plan:244 states no timeout. Probe INV-014 (LOW, UNADDRESSED).
- Fix: Task 17 gives the hook call a stated timeout, treats expiry as a nonzero exit (refuses the removal), and tests it with a stub that hangs.
- Sources: probe INV-014
<!-- Source: Round 2.5 probe INV-014 (new item), merged per Change #15 -->

### N-8 Task 9 and Task 12 the 2,000-entry time check can pass on a single-event path

- Grade: Note
- Task: 9 / 12
- Classification: Drift
- Claim: Each `append` scans for the `event_id` and fsyncs under the lock, and `record_scan` calls it once per ask, so a first tick over 2,000 new asks makes 2,000 scans of a growing file and 2,000 fsyncs, while the 5-second test can pass on a single-event path.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:183`
- Evidence: plan:183 'The ledger work for 2,000 open entries finishes within 5 seconds in a test (NFR-006)'; plan:43 (`append` scans for the `event_id`, then 'flush and fsync'); plan:137 (`record_scan` appends for each own-project ask). Probe INV-015 (LOW, UNADDRESSED).
- Fix: Task 9 states a batch form (read the ids once, append the missing ones in one lock hold and one fsync), and Task 12's time test covers 2,000 new asks on the first tick.
- Sources: probe INV-015
<!-- Source: Round 2.5 probe INV-015 (new item), merged per Change #15 -->

### N-9 Task 19 acceptance has no damage cases

- Grade: Note
- Task: 19
- Classification: Drift
- Claim: Task 19's body names `damaged_source` and the first line `ledger damaged: <n> unreadable lines in <path>`, but its acceptance tests only four exit-3 cases, none of them the damage rule.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:279`
- Evidence: plan:274 names `damaged_source` and the first line `ledger damaged: <n> unreadable lines in <path>`; plan:279 tests 'a fold patched to raise `RuntimeError`, a lock held past its timeout, a deleted `Coordinator.jsonl` and zero Coordinator checkouts'. Probe INV-016 (LOW, UNADDRESSED).
- Fix: Task 19 acceptance adds: a damaged first line and a damaged interior line (raw bytes ending in LF, M-13) each give exit 3 `damaged_source` with `ledger damaged: <n> unreadable lines in <path>` printed first, and a flagged final fragment (M-4) does not give exit 3.
- Sources: probe INV-016
<!-- Source: Round 2.5 probe INV-016 (new item), merged per Change #15 -->

### N-10 Task 2 an fsync failure is not refused on a retry

- Grade: Note
- Task: 2
- Classification: Drift
- Claim: 'An fsync failure is not acknowledged' does not hold on a retry, because the failed write left its line, so the retry finds the `event_id` and returns `duplicate` without any fsync.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:48`
- Evidence: plan:48 'an fsync failure is not acknowledged'; plan:43 'same id and body returns `duplicate` with zero lines written'; req:393 requires the file to be synchronized before success is returned. Probe INV-017 (LOW, UNADDRESSED).
- Fix: Task 2 states that the duplicate path fsyncs before it answers (or stays refused until an fsync succeeds) and adds a retry-after-fsync-failure case.
- Sources: probe INV-017
<!-- Source: Round 2.5 probe INV-017 (new item), merged per Change #15 -->

### N-11 Task 14 the lookup has no input that locates a source

- Grade: Note
- Task: 14
- Classification: Drift
- Claim: `send` has no input that locates a source and builds the body from the delivery-store row; the code can differ from `q-` plus 6 hex when it was lengthened on collision, and `asks relay --send` has no engine context, so Task 14's lookup has nothing to read.
- Citation: `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:201`
- Evidence: plan:201 'read the code from the ledger `asked` event of that ask through a small lookup function of `decision_ingest.py`'; plan:206-208 test the body; `send` takes the time, the delivery-store path, the Run-ledger path, the sweep, the sender, the Run id and the time check (`src/superclaude/cli/asks/relay.py:424-432`) and formats the body from `store.read_store(ledger_file)["asks"][ask_id]` (relay.py:477-479); `AsksRelayModule.output` calls it at `src/superclaude/cli/asks/module.py:117-124`; the code is lengthened to 8 on collision (plan:95). Probe INV-018 (LOW, UNADDRESSED).
- Fix: Task 14 states one way: an optional `code_for` argument of `send` (ask id to code or None) passed from `AsksRelayModule.output` (module.py:117-124), with the default None leaving the CLI body unchanged; the N-2 import choice then no longer matters for `send`.
- Sources: probe INV-018
<!-- Source: Round 2.5 probe INV-018 (new item), merged per Change #15 -->

## Rejected

- S-001: form only; Variant B's split into `gaps` and `acceptance_issues` lists, its `C-delivered` row and its `omitted_spans_note` are not adopted, because the merged document needs one list of findings with one grade each; B's per-row statuses survive only as a count in the Summary (28 delivered, 1 gap, 1 label-only).
- S-002: form only; the merged document uses one classification field with the merged grade (Drift unless stated), not Variant A's Drift and Necessary deviation vocabulary or Variant B's `gap` and `delivered` status.
- A-001: accepted as scope, so no finding is created; all three cards audit the whole plan, so a defect carried unchanged from the superseded plan counts (diff points C-007 and C-014 are in M-3 and M-4).
- C-009 REJECT vote (advocate B, Rounds 1 and 2): not a rejection of the note; it is kept as a dissent in N-2 (result NOTE by A and C).
- Probe rows INV-010, INV-011, INV-019, INV-020, INV-021, INV-022, INV-023 and INV-024 (all ADDRESSED): no finding; they support M-2, M-1, M-5, M-9, M-7 and N-3 as stated in those blocks, and INV-011 (one hook in `_apply_removal` covers `retire` and `prune`, script:4843-4870) is the reason M-1 keeps the single wiring point.
- Wording and grades not used (superseded by Round 3): the Round 2 compare position 'a second compare just before step 5' or 'after the save and before the re-check' (INV-001); the Round 2 git wording 'the only git use is the read-only `worktree list`' (INV-002); B's BLOCKING for INV-004, INV-005, INV-007 and INV-008 (result MEDIUM; INV-005 is folded into M-1 as the equality definition); A's NOTE for INV-006 and INV-009 (result MEDIUM); A's exit 2 `ambiguous`, C's `ledger_unwritten` state read and the probe's `mirror_pending` and `coordinator_checkout_*` guard terms for INV-008; the probe's second remedy for INV-006 ('also flag a bad last line that ends in LF'); B's Blocking (Missing) grade and its home in Task 20's documentation for C-012 and X-003; C's mandatory split of Task 17 (kept as N-4).

## Counts

| finding_counts | Value |
|---|---|
| blocking | 4 |
| label_high | 0 |
| medium | 9 |
| note | 11 |
