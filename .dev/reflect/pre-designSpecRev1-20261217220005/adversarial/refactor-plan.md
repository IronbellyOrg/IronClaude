# Refactoring Plan

Shorthand used below: plan = `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md` (cited `plan:<line>`); spec = `source.md` in the same folder (`source.md:<line>`); req = `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (`req:<line>`); script = `scripts/worktree_cleanup.py`. Every line cited here was re-read while this plan was written.

## Overview
- Base variant: Variant B (reviewer-2 card, qa persona; file `variant-2-original.md`), selected in `base-selection.md` (combined score 0.8872 against 0.8329 for A and 0.8087 for C; margin 5.43 points, no tiebreaker). Caveat carried from the selection: B's lead comes from the coverage proxy; A leads on the qualitative layer, and B's card holds only four findings (C13, C25, A01, A02).
- Incorporated variants: A (reviewer-1 card, `variant-1-original.md`) and C (reviewer-3 card, `variant-3-original.md`), plus the Round 2 dispositions (`rounds/convergence-round-2.md`), the Round 2.5 invariant probe (`invariant-probe.md`) and the Round 3 stance tables of all three advocates (`rounds/round-3-advocate-A.md`, `-B.md`, `-C.md`; `rounds/convergence-round-3.md`, 9 of 9 agreed).
- Changes planned: 16 (13 merged findings M-1 to M-13, one group of the five diff-point notes N-1 to N-5, one group of the six LOW probe notes N-6 to N-11, one record of rejected and form-only points). Merged items: 4 blocking, 9 medium, 11 notes (INV-013 is folded into M-3, so the LOW probe rows give 6 notes, not 7).
- Overall risk: Low. The merged output is a findings list with fixes and changes no code. The two Medium-risk changes are #1 (the one text for the retire compare is a merge of three different wordings and the largest rewrite of Task 17) and #12 (the no-code guard merges an exit-2 and an exit-3 proposal).
- Output contract: ONE document `merged_output.md` in the style of `.dev/reflect/pre-designSpec-20261217205647/adversarial/merged-output.md`: a `## Summary` (plan, spec, reviewers, convergence 1.000, counts), `## Merged findings` with one `### M-n <title>` block per finding holding the lines Grade, Task, Classification, Claim, Citation, Evidence, Fix, Sources (and a `<!-- Source: ... -->` comment), then one `### N-n <title>` block per note in the same form, then `## Rejected` and `## Counts: blocking 4 / label_high 0 / medium 9 / note 11`. Grades are settled by the debate and are not changed here. The merged-finding fields are given under each change below so the merge executor can copy them.

## Planned Changes

### Change #1: Add finding M-1, retire compare position and equality
- Merged finding: M-1. Grade: Blocking (Safety, Decision). Task: 17 (with Tasks 3 and 15 for the equality definition). Classification: Drift. Citation: `scripts/worktree_cleanup.py:4352-4379`.
- Source: Variant C R3-3 (diff point C-003, raised there as Medium) with Round 2 (BLOCKING by B and C, MEDIUM by A) and Round 3 probe rows INV-001 and INV-005; wording merged from the Round 3 stance tables of A, B and C.
- Target in base: new item (base B has no finding on the hook position; its card never read the script).
- Rationale: Round 2 settled C-003 BLOCKING (`convergence-round-2.md`). Round 3 (INV-001, ACCEPT by all three, BLOCKING by all three) showed the Round 2 text ("a second compare just before step 5", A's and C's own Round 2 wording) cannot work: `remove_worktree` saves the untracked and ignored `.dev` files (script:4143-4158; a `.dev/decisions/<name>.jsonl` source is one of them, script:1282-1289, 2014-2015, 3772-3781), re-checks them against the save digests (script:4214-4221), clears exactly the saved files with `git clean` (script:4352-4368) and only then removes the worktree (script:4370-4379). At script:4370 the source is already deleted, so a compare there fails on a missing source or proves nothing. Two gaps are open: hook to save (the save digests the new bytes and the re-check passes them) and re-check to clear (the clear deletes bytes that exist only in an older save). INV-005 (MEDIUM; A QUALIFY, B and C ACCEPT): the copy reads only up to the last LF (plan:217, req:412), so a source ending in a fragment never equals its mirror byte for byte and the retire would be refused for ever (`repair` refuses an undamaged source, plan:237).
- Integration approach: insert (new `### M-1` block; its Fix replaces what the Round 2 text said)
- Claim text: Task 17 puts the last copy and refusal before `remove_worktree` (plan:244), but the source is saved, digested and cleared inside `remove_worktree` before the removal; a writer can append between the hook and the save and between the re-check and the clear, so a retire can succeed with source and mirror unequal (the falsifier of req:193 and req:414). A compare after the clear finds no source.
- Fix text (Task 17; add the Task 3 and Task 15 sentences named in item 4):
  1. Keep the first `retire-copy` call in `_apply_removal` before `remove_worktree` as a pre-check (a refusal there comes before the save and before the Orca terminals are closed, script:4143-4188).
  2. Add a second call inside `remove_worktree`: `_apply_removal` passes it an optional `before_removal` callable (`remove_worktree` has one production caller, script:4862), which `remove_worktree` runs right after `steps.append("checked again")` (script:4278), before the restore of tracked edits (script:4280) and before the clear (script:4352-4368). It runs `retire-copy` again (copy, then compare); a nonzero exit returns `kept` and removes nothing (the same result the other re-check refusals give, script:4256-4262).
  3. Keep writers out until the removal: once that `retire-copy` has exited (never while it runs, because each open of the lock file takes its own `flock`, engine/state.py:45-51), the callable takes an exclusive `fcntl.flock` on each `<worktree>/.dev/decisions/decisions.lock` (the file `locked()` uses) without holding a source and a destination lock together, refuses (`kept`) unless each source's `digest_of` equals its save digest (`digests`, script:4158; compared at script:4218), and holds the lock through the clear and the removal (script:4352-4379). A source only grows, so a digest equal to the save digest proves the bytes found equal to the mirror are the saved bytes.
  4. Define equality as committed bytes: the mirror equals every source byte through the source's last LF; an unterminated final fragment is not compared and stays in the verified save (req:408, 412, 414). Task 3 states that the reader does not count an unflagged unterminated final fragment as damage (it is uncommitted, req:408); Task 15 (plan:217) carries the same definition for the compare.
  5. Record the placement as a necessary deviation from design section 14.1 M-5, "before `remove_worktree`" (source.md:336), under req:193 and req:414 (the requirements win on behavior, plan:19).
  6. Acceptance (add to plan:249-250): a canned `uv` handler appends a line to the source after the first call (the recording runner answers 127 to a program with no canned reply, tests/worktree_cleanup/conftest.py:78-88), and the second call carries it into the mirror; an append between the re-check and the clear, a waiting writer and an attempted source recreation each give refusal before any deletion, or a final mirror and verified save that hold every byte; an exit 2 on the second call leaves the worktree, the source and the saved files untouched; a source that ends in a fragment retires with exit 0 and the fragment is in the save; a removal refused at step 5 after the clear leaves a registered worktree with no source and a mirror, which req:416 reports as `missing_source`, and the failed-removal test asserts that result.
  7. State the residual in the task: the last moments between the lock check and `git worktree remove` are covered only by the lock; no plan wording can freeze a file that a writer outside the lock still writes.
- Sources: C:R3-3, A:R1-2 (partly), probe INV-001, probe INV-005, Round 3 stance tables of A, B and C, debate point C-003
- Risk: Medium. This is the largest rewrite and it changes the `remove_worktree` signature in a 5,000-line script; a wrong order loses data. Rollback: edit the finding text; no code is touched by the review.

### Change #2: Add finding M-2, repair exit acceptance (C-004 and X-001 as one finding)
- Merged finding: M-2. Grade: Blocking (Decision). Task: 17. Classification: Drift. Citation: plan:251 against source.md:333.
- Source: Variant B A02 (kept as the base finding) and Variant A R1-4 (diff points C-004 and X-001; BLOCKING by all three in Round 2, B first; A had raised it as Medium and noted a strict reading is Blocking), plus probe INV-010 (ADDRESSED) and INV-009.
- Target in base: base B `acceptance_issues` A02, modify (grade and wording kept; the meaning of each exit taken from A).
- Rationale: Round 2 and Round 3: BLOCKING, winner B (BBB). plan:251 says `superclaude asks repair <source> <dir>` "runs and exits 0, 2 or 3"; source.md:333 says the check "checks exit 0, 2 and 3". One observed allowed exit passes the plan line, so an implementation that always exits 0 passes. Probe INV-010 found the three cases match the spec and Task 16 (a repair never runs on a source that is not damaged, plan:237) and warned that the exit-2 case must come from a refusal of `repair()`, not from a Click usage error (also exit 2).
- Integration approach: modify (replace the clause at plan:251)
- Claim text: Task 17's repair acceptance names the three exits as alternatives, so it cannot fail; the spec requires each of exit 0, 2 and 3 to be checked.
- Fix text (Task 17, plan:251 and the command sentence at plan:244): replace "runs and exits 0, 2 or 3" with three isolated command tests. (a) Exit 0: a source with a damaged line, built as raw bytes ending in LF (M-13), is repaired; the source bytes are the valid prefix plus the `repaired` event and the evidence copy holds the original bytes. (b) Exit 2: a source that is not damaged is refused by `repair()` with the source and the evidence directory unchanged; the test gets its exit 2 from that refusal, not from a Click usage error. (c) Exit 3: an unwritable evidence directory, and separately a lock held past its timeout, each give exit 3 without acknowledging success and leave the source byte-identical. Task 17 states what each exit means for `repair` (0 repaired, 2 refused, 3 failure); "damaged" is the reader's own definition, an unacknowledged problem (M-4).
- Sources: B:A02, A:R1-4, probe INV-010, debate points C-004, X-001
- Risk: Low

### Change #3: Add finding M-3, Task 20 acceptance "no Orca call, no git call" cannot pass (INV-013 folded in)
- Merged finding: M-3. Grade: Blocking (Decision). Task: 20. Classification: Drift. Citation: plan:294.
- Source: Variant A R1-1 (diff point C-007; BLOCKING by all three in Round 2, winner A), probe INV-002 (the agreed replacement wording is itself false) and probe INV-013 (sub-point).
- Target in base: new item (base B did not raise it).
- Rationale: plan:294 ends "(no Orca call, no git call)" while Task 20 requires `coordinator_checkout()` (plan:287), which runs `git worktree list` and must match the candidate's canonical origin identity (plan:57; the wrong-project case at plan:62). A's own Round 2 replacement ("the only git use is the read-only `worktree list`") fails too: `origin_repo_name` runs `git remote get-url origin` through `subprocess.run`, not through a runner (relay.py:214-221), and the explicit-root origin read is the `ASK_ROOT_GIT` shape (policy.py:27-30). Round 3 INV-002: ACCEPT and BLOCKING from all three. INV-013 (LOW): the pin test `test_the_git_call_is_seen_here_and_is_the_only_one` reads every `asks/*.py` git literal (tests/engine/test_callsite_static.py:101-111) and the misfit check at lines 61-62 fits them against `GIT`, so a `git rev-parse --show-toplevel` in `decision_commands.py` (named by req:382) would add a third literal and fail; Task 20's acceptance runs no `tests/engine` file (plan:292), so the first red would show at Task 21's package gate (plan:310).
- Integration approach: insert
- Claim text: Task 20's acceptance forbids any git call but the same task needs git reads for `coordinator_checkout()`; the check cannot pass as written, and the first replacement wording that was proposed cannot pass either.
- Fix text (Task 20, replace the last clause of plan:294): "no Orca call and no git stage, commit, push, stash or fetch; its only git calls are the three read-only shapes of Task 3's lookup: `git remote get-url origin`, `git -C <absolute checkout> remote get-url origin` and `git -C <absolute checkout> worktree list --porcelain`." The test records argv by patching both the git runner given to `coordinator_checkout()` and `subprocess.run` as `relay.py` uses it, asserts that every recorded git argv has one of these shapes, and that no Orca argv appears. Sub-point (INV-013): the command finds the checkout it runs in by comparing `Path.cwd().resolve()` with the path `coordinator_checkout()` returns, never with `git rev-parse --show-toplevel` (req:382 names that call, but a third git literal fails the pin test); add `tests/engine/test_callsite_static.py` to Task 20's acceptance command (plan:292).
- Sources: A:R1-1, probe INV-002, probe INV-013, Round 3 stance tables of A, B and C, debate point C-007
- Risk: Low

### Change #4: Add finding M-4, Task 2 torn_tail acceptance covers first and interior lines
- Merged finding: M-4. Grade: Blocking (Decision). Task: 2. Classification: Drift. Citation: plan:48.
- Source: Variant B A01 (diff point C-014; BLOCKING by all three in Round 2, winner B).
- Target in base: base B `acceptance_issues` A01, keep (wording kept).
- Rationale: plan:48 requires "a torn first, interior and final line each produce the `torn_tail` flag". The task body limits the handling to a final fragment (plan:43), as does the spec (source.md:204); the requirements distinguish a malformed terminated line (damage, exit 3 until repair) from a trailing fragment without LF (uncommitted, flagged) (req:404, 408). Flagging a terminated first or interior line as `torn_tail` would acknowledge real damage, so the damaged-source check could stop failing without operator repair; a correct implementation cannot satisfy the acceptance line as written. The line was carried unchanged from the superseded plan (A-001 accepted as in scope).
- Integration approach: replace (the clause at plan:48)
- Claim text: Task 2's acceptance requires the `torn_tail` flag for first and interior lines; the requirements allow it only for a final fragment without LF.
- Fix text (Task 2, plan:48): replace the clause with two cases. (a) A final fragment without LF is followed by LF and a `flagged torn_tail` line naming the fragment's original byte offset, then the event; a one-line file's first fragment counts as a tail only when it is also the final fragment. (b) A malformed LF-terminated first or interior line gets no flag: it stays an unacknowledged reader problem and `asks outstanding` fails (exit 3 `damaged_source`) until operator repair; appends that do not depend on the fold still work.
- Sources: B:A01, debate point C-014, req:404, req:408
- Risk: Low

### Change #5: Add finding M-5, `retire_copy` has no owner task, with the combined retire surface
- Merged finding: M-5. Grade: Medium. Task: 17 (with Task 15). Classification: Drift. Citation: plan:244.
- Source: Variant A R1-2 and Variant C R3-1 (diff point C-001; MEDIUM by all three, winners A and C), plus probe INV-003 (the combined retire surface; ACCEPT by A and C, QUALIFY by B; MEDIUM by all three).
- Target in base: new item (base B did not raise it).
- Rationale: plan:244 says `retire-copy` "calls `retire_copy` from `decision_store.py`"; the spec lists `retire_copy(source, coordinator) -> CopyResult` (source.md:121), but Task 15 adds only `copy_mirror` (plan:217) and Task 16 only `repair` (plan:231). INV-003: the four retire fixes only work together. `retire_copy` must pass no time reserve, or Task 15's skip gives `mirror_pending` and exit 2 for ever (A R1-2); the hash-suffixed mirror name (plan:217) cannot be rebuilt once the source is gone, so the first call must print it; the `--annotate` call must not need the worktree path; the exact-allowlist sentence (plan:244) must name two shapes; and Click usage errors also exit 2 ("differ"). Round 3 B: do not count the combined packaging as another blocking defect.
- Integration approach: insert
- Claim text: Task 17 calls `retire_copy` but no task creates it, and the fixes for the retire command interlock.
- Fix text (Task 17): create `retire_copy(source, coordinator) -> CopyResult` in `src/superclaude/cli/asks/decision_store.py` in this task and add the file to the files the task edits. It copies with no time reserve (it never returns `mirror_pending`), compares under the source lock, and maps equal, differ and failure to exits 0, 2 and 3; one acceptance line tests those three results. `retire-copy <worktree>` takes the worktree as a plain string (not `click.Path(exists=True)`) and prints `mirror: <file name>` for the mirror it used. `retire-copy <worktree> --annotate --mirror <name>` makes no copy (M-6). Replace the "allowing exactly" sentence (plan:244): `Runner.check_allowed` (script:427-454) allows exactly these two argv shapes after `uv run --project <the script's own checkout> --no-sync superclaude asks`, with the `--mirror` name matching `[A-Za-z0-9._-]+\.jsonl` and holding no path separator; tests accept each shape and refuse an altered project path, a mirror name with a separator or traversal, and extra arguments (the refuse list `UNLISTED` has no `uv` shape, tests/worktree_cleanup/test_runner.py:126-141); the recording runner needs a canned `uv` reply (tests/worktree_cleanup/conftest.py:78-88). The exit-2 test uses a real differing mirror, not a usage error. Add Task 7 to Task 17's `Depends on` line (plan:242), because the annotate step needs the fold.
- Sources: A:R1-2, C:R3-1, probe INV-003, probe INV-022 (ADDRESSED; supplies the Task 7 dependency), Round 3 stance tables of A, B and C, debate point C-001
- Risk: Low

### Change #6: Add finding M-6, `--annotate` after the removal, open set from the whole fold
- Merged finding: M-6. Grade: Medium. Task: 17. Classification: Drift. Citation: plan:244.
- Source: Variant A R1-3 and Variant C R3-2 (diff point C-002; MEDIUM by all three, winner C), plus probe INV-004 (ACCEPT by all three; B asked for BLOCKING, A and C held MEDIUM, Round 3 result MEDIUM).
- Target in base: new item (base B did not raise it).
- Rationale: plan:244 says `--annotate` "runs only after a confirmed removal", when the worktree source is gone; Task 3 reads a gone source with a mirror as missing evidence (plan:63; req:416). A and C proposed reading the open asks "from the mirror", which INV-004 shows is too narrow: an ask opened in the retired worktree can already be closed by an `answered` line in `Coordinator.jsonl` (the `answer` command appends there, plan:287), and the mirror holds only its `asked` line, so a mirror-only read writes `source_retired` for answered asks and breaks "once per still-open ask" (req:415). C R3-2: a removal whose read-back fails returns `failed` after the worktree is gone (script:4394-4396), so "confirmed removal" must mean the step `removed the worktree` was reached (script:4387), not only status `removed`.
- Integration approach: insert
- Claim text: `--annotate` runs after the source file is deleted and the plan does not say how it finds the still-open asks or the mirror name; reading only the mirror counts answered asks as open.
- Fix text (Task 17): "`retire-copy <worktree> --annotate --mirror <name>` runs only after a confirmed removal, meaning the result's steps include `removed the worktree` (script:4387), not only status `removed`. It copies nothing, needs no worktree path, and does not report the retired source as `missing_source`. It takes the open set from the fold of all sources (every registered worktree source, `Coordinator.jsonl` and all mirrors), keeps the asks whose `asked` line is in the named mirror, and writes one `source_retired` for each (id `source_retired:<ask_id>:<source name>`, req:302), so a rerun adds nothing; an ask already closed in `Coordinator.jsonl` gets none." Acceptance adds one ask answered in `Coordinator.jsonl` before the retire (no annotation) beside one still-open ask (exactly one annotation), a rerun that adds nothing, and the existing "a failed removal annotates nothing" case (plan:249).
- Sources: A:R1-3, C:R3-2, probe INV-004, Round 3 stance tables of A, B and C, debate point C-002
- Risk: Low

### Change #7: Add finding M-7, mirror tokens reach `reason` and `ledger_reasons` untested
- Merged finding: M-7. Grade: Medium. Task: 15 (with Task 12). Classification: Drift. Citation: plan:225.
- Source: Variant A R1-5 and Variant C R3-5 (diff point C-005; MEDIUM by all three in both rounds, no unique winner).
- Target in base: new item (base B did not raise it).
- Rationale: Task 12 lists `mirror_pending` and `mirror_diverged` as "produced by Task 15" (plan:176) and tests only a relay reason and `ledger_unwritten` (plan:184); Task 15 wires them into `AsksRelayModule.output` but its acceptance runs only `tests/asks/test_decision_rollup.py` (plan:222-225). `output` holds one `reason` slot (module.py:128-146), so no check proves the tokens reach `ledger_reasons` or keep the stated order. Probe INV-023 (ADDRESSED) confirms the fix does not disturb the order (Task 15 runs after Task 12 extended the fixture).
- Integration approach: insert
- Claim text: No check shows that `mirror_pending` and `mirror_diverged` reach the module's single `reason` slot and `ledger_reasons`.
- Fix text (Task 15): extend `tests/asks/test_module_relay.py` with two cases: a tick whose mirror copy is skipped for time gives `ledger_reasons` containing `mirror_pending`, and `reason` is `mirror_pending` when the relay is healthy; a relay reason plus `mirror_diverged` keeps the relay reason in `reason` and lists `mirror_diverged` in `ledger_reasons`. Add `tests/asks tests/engine -q` to the Task 15 acceptance command (plan:222).
- Sources: A:R1-5, C:R3-5, probe INV-023, debate point C-005
- Risk: Low

### Change #8: Add finding M-8, no acceptance line checks `not_coordinator_transcript` in the help and the reference doc
- Merged finding: M-8. Grade: Medium. Task: 20. Classification: Drift. Citation: plan:287.
- Source: Variant A R1-6 (diff point C-008; MEDIUM by all three, winner A). The Round 3 extension of INV-008 (no-code guard) is a separate finding (M-12).
- Target in base: new item (base B did not raise it).
- Rationale: source.md:339 (M-8) requires the token to be listed in `docs/reference/decision-ledger.md` and in the command help; plan:287 orders it, but the criteria at plan:292-296 hold only the transcript pair and the damage cases.
- Integration approach: insert
- Claim text: The token `not_coordinator_transcript` must be listed in the help and the reference doc, and no acceptance line checks either.
- Fix text (Task 20 acceptance): add one criterion: `superclaude asks answer --help` names `not_coordinator_transcript`; `docs/reference/decision-ledger.md` (created by Task 4) has the short section on the exit tokens naming it; a test greps both; `make lint` accepts the document and `tests/asks/test_spec_examples.py` still passes.
- Sources: A:R1-6, debate point C-008
- Risk: Low

### Change #9: Add finding M-9, the coordinator step of sending the waiting Dispatch reply is not carried
- Merged finding: M-9. Grade: Medium. Task: 25 (with Task 20). Classification: Drift. Citation: source.md:173.
- Source: Variant B C13 (diff points C-012 and X-003; Round 1 UNRESOLVED, Round 2 MEDIUM by A and C and BLOCKING by B). The grade is Medium because the fix lands in the held Task 25 patch, not in code (settled; not regraded).
- Target in base: base B `gaps` C13, modify (grade lowered from Blocking (Missing) to the settled Medium; home moved from Task 20's documentation to the held patch).
- Rationale: source.md:173 says "The coordinator then sends any Dispatch reply the worker waits for; the human answer never waits for Decide, scoring or the mirror copy". Task 20 forbids Orca calls in the command (plan:294) and Task 25 lists the five held contract edits without this sequence (plan:355). req:495 says the coordinator records the owner's chat words "before it sends the Dispatch reply". Probe INV-020 (ADDRESSED): one sentence in edit 5 keeps the patch inside the five edits of req:548-556.
- Integration approach: modify
- Claim text: No task carries the coordinator-side step that sends the waiting Dispatch reply after the recording; the command cannot send it (no Orca call).
- Fix text (Task 25, plan:355): add to the patch artifact, inside edit 5 (the closing table and binding rules, req:556), one sentence: after `superclaude asks answer` exits 0 the coordinator sends any Dispatch reply the worker waits for through the existing authorized route, and the human answer never waits for Decide, scoring or the mirror copy; give it a pin text as each edit has one, and list it in the artifact's edit list (plan:360). Task 20 acceptance adds one check: the recording command completes with exit 0 while Decide and the mirror copy are unavailable (no Decide or mirror call in the answer path).
- Sources: B:C13, A and C Round 2 dispositions, probe INV-020, debate points C-012, X-003
- Risk: Low

### Change #10: Add finding M-10, crash between the LF write and the torn_tail flag
- Merged finding: M-10. Grade: Medium. Task: 2. Classification: Drift. Citation: plan:43.
- Source: Probe INV-006 (Round 3: QUALIFY by all three; A NOTE, B and C MEDIUM; result MEDIUM). Fix text merged from A (one buffer, fsync once), B (no atomicity promise, operator repair) and C (never flag a terminated line).
- Target in base: new item (base B did not raise it).
- Rationale: under plan:43 and req:392 the LF and the `flagged torn_tail` line are separate writes; a crash between them leaves `<fragment>LF` with no flag, which reads as damage (req:404) and makes `asks outstanding` exit 3 `damaged_source` until a repair. The outcome fails closed (no lost or wrong answer), so this is a missing crash test, not a wrong behavior. C rejected the probe's second remedy ("also flag a bad last line that ends in LF"): it would acknowledge real damage as a torn tail, the error M-4 removes.
- Integration approach: insert
- Claim text: Task 2 has no case for a crash between the LF write and the flag write.
- Fix text (Task 2): write the LF, the `flagged torn_tail` line and the event as one buffer through the short-write loop, then fsync once; never flag a terminated line. State that a single write is not an atomicity guarantee: a write cut after the LF leaves a malformed terminated line that the reader reports as `damaged_source` (exit 3) and that `repair` restores. Acceptance adds: a write cut after the LF byte, and one cut inside the flag line, each leave a source for which `read_source` reports an unacknowledged problem and `repair` restores the source; a retry preserves every byte and never acknowledges a malformed terminated line without a valid flag naming its offset.
- Sources: probe INV-006, Round 3 stance tables of A, B and C
- Risk: Low

### Change #11: Add finding M-11, first-line damage against the mirror binding after a repair
- Merged finding: M-11. Grade: Medium. Task: 15 (with Task 16). Classification: Drift. Citation: plan:217.
- Source: Probe INV-007 (Round 3: ACCEPT by A and C, QUALIFY by B; A and C MEDIUM, B BLOCKING; result MEDIUM). Fix text merged from A and C (a `repaired` event overrides the first-line binding; the fold never reads `.diverged-` files) and B (tie it to the preserved original, keep unrelated retired histories).
- Target in base: new item (base B did not raise it).
- Rationale: M-4 routes a damaged first line to `repair`. A mirror is bound to its source by the hash of the source's first line, and a different first line gets a new hash-suffixed mirror and is "never treated as `mirror_diverged`" (plan:217; req:380, 413). A repaired source with a damaged first line has an empty valid prefix (plan:231), so after repair and replay its first line differs: the `.diverged-` rename is never reached, the old mirror (still holding the bad line) is read as retired history (req:416), and `damaged_source` survives the repair. A second gap (A, C): a renamed `<name>.diverged-<UTC>.jsonl` also ends in `.jsonl` and nothing says the fold skips it. B's caution: a blanket "any repair overrides identity" is too broad, because a genuinely reused name may also be repaired.
- Integration approach: insert
- Claim text: Task 15's first-line binding and Task 16's repair have no stated precedence, so a repaired first line can leave the damaged mirror active.
- Fix text (Task 15, with the Task 16 acceptance): a `repaired` event in the source takes precedence over the first-line binding. The source's own old mirror is identified by the preserved original (the evidence copy that the `repaired` event names): the mirror under the plain name whose first-line hash equals the first-line hash of that evidence copy is renamed `<name>.diverged-<UTC time>.jsonl` and a fresh copy is written under the plain name; no hash-suffixed mirror is created for the repaired source; a different retired mirror of a genuinely reused worktree name keeps its own history. The fold never reads a `*.diverged-*.jsonl` file as a source or as retired history. Task 16 acceptance adds: a source with a damaged first line is repaired, copied and folded, and then `asks outstanding` no longer exits 3 for it, its questions are back and no hash-suffixed mirror exists; and a reused worktree name still gets its own hash-suffixed mirror.
- Sources: probe INV-007, Round 3 stance tables of A, B and C
- Risk: Low

### Change #12: Add finding M-12, the no-code answer fallback must prove the fold is complete
- Merged finding: M-12. Grade: Medium. Task: 20 (using Tasks 7, 9 and 12). Classification: Drift. Citation: plan:287.
- Source: Probe INV-008 (Round 3: QUALIFY by all three; A and C MEDIUM, B BLOCKING for the no-code extension; result MEDIUM). Fix text merged from A (pending-row check, no `mirror_pending` or `coordinator_checkout_*` in the guard), B (proven coverage, otherwise fail closed) and C (`complete` false or `cursor_behind`).
- Target in base: new item (base B did not raise it).
- Rationale: M-6 narrowed the fallback to refuse "when damage could hide an open entry" (source.md:337). Damage is not the only way the fold can miss an open entry. When the ledger append fails, the relay is still sent (plan:182) and then without a code (plan:201), so the owner cannot name a code and the no-code path is used while the only recorded open entry is another ask: the fallback would close the named entry the owner did not mean (C: the harm is the wrong entry, not an unknown one; an ask id absent from the fold is `unmatched`). `mirror_pending` hides nothing (the fold reads registered sources directly, plan:57) and `coordinator_checkout_*` already stops the command (plan:287), so neither goes in the guard (A, C).
- Integration approach: insert
- Claim text: The no-code fallback ("the only open entry in the whole fold") can name the wrong entry when the fold is incomplete for a reason other than damage.
- Fix text (Task 20): the no-code fallback applies only when the open set is proven complete: it refuses with exit 3 and appends nothing (the open set cannot be read, as M-6 states) when `Fold.complete` is false (plan:108), when the view carries `cursor_behind`, or when a pending row of the delivery store `asks.json` has no `asked` line in the fold (this covers a relayed ask whose ledger append failed, plan:182). Acceptance adds: one recorded open ask beside one relayed ask whose `asked` line was never written gives exit 3 with nothing appended; a bound-code answer under unrelated damage still succeeds; the no-code answer succeeds again once the fold is complete.
- Sources: probe INV-008, Round 3 stance tables of A, B and C
- Risk: Medium. A proposed exit 2 `ambiguous`, B and C exit 3; this text takes exit 3 because the open set cannot be proven, the M-6 rule. A reviser who prefers exit 2 must keep one code in the task and the tests.

### Change #13: Add finding M-13, damage fixtures must be raw bytes ending in LF
- Merged finding: M-13. Grade: Medium. Task: 3 (with Tasks 2, 16, 18, 19 and 20). Classification: Drift. Citation: plan:62.
- Source: Probe INV-009 (Round 3: ACCEPT by A and C, QUALIFY by B; A NOTE, B and C MEDIUM; result MEDIUM).
- Target in base: new item (base B did not raise it).
- Rationale: after M-4 a fragment written and then followed by `append` is flagged `torn_tail` and acknowledged (plan:43; req:404, 408). A test of Task 16, 18, 19 or 20 that builds damage that way sees no damage: the repair refuses "not damaged" (plan:237), the "damaged source never advances" fingerprint test (plan:266) never meets a damaged source, and the "answer succeeds when unrelated lines are damaged" case (plan:296) passes with no damage at all. Task 3 already says a malformed terminated line is a problem that makes the reader report damage (plan:62), which the old Task 2 line contradicted.
- Integration approach: insert
- Claim text: The damage tests of later tasks can build a fixture that the new append path acknowledges, so they pass without testing damage.
- Fix text (Task 3 acceptance, one sentence, applying to Tasks 2, 16, 18, 19 and 20): "A damage fixture is written as raw bytes ending in LF directly, never through `append`, and each damage test first asserts that `read_source(...)` reports at least one unacknowledged problem; a separate fragment-then-`append` fixture proves the acknowledged `torn_tail` behavior and is never the only damage fixture of a failure or repair test."
- Sources: probe INV-009, Round 3 stance tables of A, B and C
- Risk: Low

### Change #14: Add the five diff-point notes N-1 to N-5
- Merged findings: N-1 to N-5, each Grade: Note, Classification: Drift (N-1: Necessary deviation as A graded it). Tasks 15, 14, 3, 17, and 10 / 14 / 16 / 20 / 21 / 23 / 26 as named below.
- Source: C-006 and X-002 (A R1-7, C R3-4; NOTE by all three in Round 2, winner A), C-009 (C R3-6; NOTE, vote NOTE, REJECT, NOTE), C-010 (C R3-7; NOTE by all three), C-011 (C R3-8; NOTE by all three), C-013 (B C25; NOTE by all three, winner B).
- Target in base: base B `gaps` C25 (becomes N-5); the others are new items.
- Rationale: Round 2 convergence 1.000 (`convergence-round-2.md`). The executor runs tasks in document order and ignores Depends-on lines (`~/.claude/skills/sc-implement-protocol/SKILL.md:89, 97, 115`), so none of these breaks a run.
- Integration approach: insert (five `### N-n` blocks)
- Fix text:
  - N-1 reserve constant not stated (C-006 / X-002; plan:217; source.md:334): Task 15 names the reserve, for example `MIRROR_RESERVE_S = 10.0` in `decision_store.py` (A proposed 5.0, C 10.0; any value of at least the 5-second NFR-006 floor), and adds one acceptance line that a remaining time just under the reserve skips the source.
  - N-2 possible import cycle `relay.send` and `decision_ingest` (C-009; plan:201 and plan:137; module.py:101-103): Task 14 puts the code lookup in `decision_store.py`, which imports nothing from `relay` (for example `asked_code(source, ask_id)`), or has `relay.send` import it inside the function with a one-line comment, as `module.py:101-103` does for `coord_watch.target`; the task states which. The one REJECT vote (B) on this point is kept in the note text.
  - N-3 Task 3 test list misses `test_callsite_static.py:61-62` (C-010; plan:57): Task 3 adds that the asks branch of `misfits` (tests/engine/test_callsite_static.py:61-62, checked by the test at line 70) must also accept the new `-C <root> worktree list --porcelain` policy, without widening `GIT` in `tests/engine/test_callsite_inventory.py`; the `tests/engine -q` acceptance (plan:64) catches it anyway (probe INV-024, ADDRESSED).
  - N-4 Task 17 is large (C-011; plan:244): optional split into 17a (`retire_copy`, `decision_commands.py` with `repair` and `retire-copy`, both pins, the docs table, `tests/asks`) and 17b (the script allowlist entry, both hook calls of M-1, `tests/worktree_cleanup/test_retire_copy.py`), keeping the package 4 gate (plan:253) on 17b; after the M-1, M-5 and M-6 rewrites the task is larger still.
  - N-5 finding labels missing from tasks (C-013; source.md:328, 349-351): append the labels N-1 to Tasks 10, 14, 16, 20 and 21 (B listed 10, 14, 20 and 21; Task 16's Depends line at plan:229 follows from N-1 too), N-2 to Task 23 (plan:329) and N-3 to Task 26 (plan:371); form only, no behavior change.
- Sources: A:R1-7, C:R3-4, C:R3-6, C:R3-7, C:R3-8, B:C25, debate points C-006, X-002, C-009, C-010, C-011, C-013
- Risk: Low

### Change #15: Add the six LOW probe notes N-6 to N-11
- Merged findings: N-6 (INV-012), N-7 (INV-014), N-8 (INV-015), N-9 (INV-016), N-10 (INV-017), N-11 (INV-018). Each Grade: Note, Classification: Drift. INV-013 is not here: it is folded into M-3 (Change #3), so the LOW rows give 6 notes and the final note count is 11 (N-1 to N-11).
- Source: `invariant-probe.md` rows INV-012, INV-014, INV-015, INV-016, INV-017, INV-018 (all LOW, UNADDRESSED; the probe sent them straight into the merged output as notes).
- Target in base: new items.
- Rationale: none was put to a vote (the probe ruled that the seven LOW rows go in as notes, `invariant-probe.md`, Summary).
- Integration approach: insert (six `### N-n` blocks)
- Fix text:
  - N-6 (INV-012, `answer` unmatched against damage; plan:287, 296): Task 20 states that an `unmatched` result (no open ask has the code) while unacknowledged damage exists anywhere in the ledger is exit 3, not exit 2, because a destroyed `asked` line cannot be tied to an ask id; without it the case "exits 3 when the `asked` line cannot be read" (plan:296) has no way to pass.
  - N-7 (INV-014, unbounded `prune --apply`; plan:244): the script has no subprocess timeout (a search for `timeout` in `scripts/worktree_cleanup.py` finds no match), so one hung `uv run` in the retire hook blocks the run and keeps the repo lock held, and the weekly automation is planned to add `--apply`. Task 17 gives the hook call a stated timeout, treats expiry as a nonzero exit (refuses the removal), and tests it with a stub that hangs.
  - N-8 (INV-015, 2,000-entry time check; plan:43, 137, 183): each `append` scans for the `event_id` and fsyncs under the lock, and `record_scan` calls it once per ask, so a first tick over 2,000 new asks makes 2,000 scans of a growing file and 2,000 fsyncs while the 5-second test of plan:183 can pass on a single-event path. Task 9 states a batch form (read the ids once, append the missing ones in one lock hold and one fsync), and Task 12's time test covers 2,000 new asks on the first tick.
  - N-9 (INV-016, Task 19 damage cases; plan:274, 279): Task 19 acceptance adds: a damaged first line and a damaged interior line (raw bytes ending in LF, M-13) each give exit 3 `damaged_source` with `ledger damaged: <n> unreadable lines in <path>` printed first, and a flagged final fragment (M-4) does not give exit 3; the four exit-3 cases of plan:279 do not cover the damage rule.
  - N-10 (INV-017, fsync failure on retry; plan:43, 48): "an fsync failure is not acknowledged" does not hold on a retry, because the failed write left its line, so the retry finds the `event_id` and returns `duplicate` without any fsync. Task 2 states that the duplicate path fsyncs before it answers (or stays refused until an fsync succeeds) and adds a retry-after-fsync-failure case.
  - N-11 (INV-018, Task 14 lookup inputs; plan:201, 206-208; relay.py:424-432, 477-479; module.py:117-124): `send` has no input that locates a source (its arguments are the time, the delivery-store path, the Run-ledger path, the sweep, the sender, the Run id and the time check) and builds the body from the delivery-store row; the code can differ from `q-` plus 6 hex when it was lengthened on collision (plan:95), so the lookup needs the registered sources or a code map, and `asks relay --send` has no engine context. Task 14 states one way: an optional `code_for` argument of `send` (ask id to code or None) passed from `AsksRelayModule.output` (module.py:117-124), with the default None leaving the CLI body unchanged; the N-2 import choice then no longer matters for `send`.
- Sources: probe INV-012, INV-014, INV-015, INV-016, INV-017, INV-018
- Risk: Low

### Change #16: Record the rejected and form-only points in `## Rejected`
- Source: diff points S-001, S-002, A-001 and the REJECT vote on C-009; probe rows INV-010, INV-011, INV-019 to INV-024 (ADDRESSED).
- Target in base: base B carries none of these as findings (its card form differs); `## Rejected` and the Summary note are new.
- Rationale: S-001 (card organization) and S-002 (classification vocabulary) are card form, not findings (NOTE by all three in Round 2). A-001 (a defect carried unchanged from the superseded plan is in scope) was accepted as scope: all three cards audit the whole plan, so C-007 and C-014 count (NOTE by all three); it creates no finding. The REJECT vote on C-009 (advocate B, Rounds 1 and 2) is kept as a note on N-2, not as a rejection of the note (NOTE by A and C, result NOTE). The ADDRESSED probe rows (INV-010, INV-011, INV-019, INV-020, INV-021, INV-022, INV-023, INV-024) produce no finding; they support M-2, M-5, M-7, M-9 and N-3 as stated above, and INV-011 (one hook in `_apply_removal` covers `retire` and `prune`, script:4843-4870) is the reason M-1 keeps the single wiring point.
- Integration approach: append (a `## Rejected` list and one line in the Summary; the merged card uses one grade vocabulary: Blocking (Safety, Decision / Decision / Missing), Medium, Note)
- Fix text: none (no plan edit). Also keep B's count of 28 coverage rows judged delivered (and the seven spec details delivered without a row) as one line in the Summary, not as findings.
- Risk: Low

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach stays or why it was not used |
|---|---|---|
| S-001 | A's `deviations` plus `fixes_checked`, C's `deviations` only | The merged output needs one list of findings with one grade each; B's per-row `delivered` statuses are kept only as a count (28 delivered, 1 gap, 1 label-only). Not a finding. |
| S-002 | A's Drift / Necessary deviation vocabulary | One classification field with the merged grade is used (Drift unless stated). Not a finding. |
| A-001 | none (accepted as scope) | All three cards audit the whole plan; carried-over defects (C-007, C-014) count toward the blocking total. No finding created. |
| C-012 / X-003 grade | B's Blocking (Missing) | Round 2 settled MEDIUM (A, C) and the work lands in the held Task 25 patch, so M-9 stays Medium; B's check "the recording command completes while Decide and mirroring are unavailable" is kept. |
| C-012 fix home | B's "coordinator caller instructions in Task 20's documentation work" | The sequence is coordinator behavior in the held contract patch (A, C; INV-020); Task 20 forbids Orca calls in the command (M-3). |
| C-003 fix place | A's and C's Round 2 text "a second compare just before step 5" or "after the save and before the re-check" | INV-001 (Round 3, all three ACCEPT): too late or too early; the compare belongs after the re-check (script:4278) and before the clear (script:4352). |
| C-007 fix wording | A's Round 2 text "the only git use is the read-only `worktree list`" | INV-002 (Round 3, all three ACCEPT): the origin reads also run git; the three exact shapes replace it. |
| INV-004, INV-005, INV-007, INV-008 grade | B's BLOCKING | Round 3 result MEDIUM for each (A and C held MEDIUM); M-6, M-11, M-12 keep MEDIUM. INV-005 is folded into M-1 (Blocking) as part of the equality definition, which does not change the grade of the other rows. |
| INV-006, INV-009 grade | A's NOTE | Round 3 result MEDIUM (B and C); M-10 and M-13 are Medium. |
| INV-008 guard exit | A's exit 2 `ambiguous`; C's `ledger_unwritten` state read; the probe's `mirror_pending` and `coordinator_checkout_*` guard terms | Exit 3 (the M-6 rule); the delivery-store pending-row check covers `ledger_unwritten` without reading engine state; the two other tokens hide nothing (A, C). |
| INV-006 remedy | the probe's "also flag a bad last line that ends in LF" | C: it would acknowledge real damage as a torn tail, the error M-4 removes. |
| C-011 | C's mandatory split into 17a and 17b | Kept as a Note (N-4); Round 2 NOTE by all three. |
| INV-013 | a separate note | Folded into M-3 as a sub-point (the pin-test run and the checkout lookup are part of the git wording). |
| Base B card form | `gaps` and `acceptance_issues` lists, `C-delivered` row, `omitted_spans_note` | The base finding texts for A01, A02, C13 and C25 are kept (as M-4, M-2, M-9, N-5); the card structure is not. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|---|---|---|---|
| 1 | Medium | A reviser applies a compare position that loses saved bytes, or changes `remove_worktree` wrongly | Edit the M-1 text; no code is touched by the review |
| 12 | Medium | Exit 2 against exit 3 for the no-code guard is chosen inconsistently across Task 20 and its tests | Pick one code in the task and the tests |
| 2 to 11, 13 | Low | Text of a findings list | Revert the finding block |
| 14, 15 | Low | Notes only; no behavior change | Drop the note |
| 16 | Low | Rejected list only | Revert the file |

## Review Status
- Approval: auto-approved (non-interactive run)
- Approved by: auto
- Approval timestamp: 2026-12-17T22:50:24Z
