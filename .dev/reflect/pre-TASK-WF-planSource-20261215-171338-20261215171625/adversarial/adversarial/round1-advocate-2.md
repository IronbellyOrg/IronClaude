# Round 1 advocate statement: variant-2 (reviewer 2, qa persona)

Plan under review: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/TASK-WF-planSource-20261215-171338.md
Spec: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/tasks/to-do/TASK-WF-planSource-20261215-171338/source.md

Line numbers below were read from the live files in this session. Anything I did not read is marked [UNVERIFIED].

## Position summary

Variant-2 is a short, high-precision card. Its two strongest findings (F1 job loss on failed recreate, F2 missing `reuseSession` rule) are the same two blockers variant-1 found, and F1 adds a harm variant-1 missed: a failed recovery recreates the job switched on. Variant-1 is broader and better organised, and I concede it wins on breadth, but two of its findings rest on misreadings (the `shape_ok` claim and the Task 16 dependency claim), and its extra length is mostly minor or non-blocking.

## Steelman of variant-1

The strongest version of variant-1: it reads more of the real code than variant-2 does (net.py, the sentinel pins, the callsite inventory, the harness, the worker contract, install_commands) and it says so, including a list of what it did NOT read. That honesty lets a reader weigh each finding. It finds the same two plan-versus-spec blockers as variant-2 (F1 and F2 there, source.md:347 and :349) and states them cleanly with the right citations. It adds more:

- On the missing-key rule it spots a second fault inside Task 12: the first sentence says `install_net` should "report the existing job's `reuseSession` value" (plan line 194) but the same paragraph keeps the `exists` dict unchanged (`{"status": "exists", "enabled": ...}`), so the value is never reported. Spec line 347 says the whole-dict assertions "must be updated for the new key". Variant-2 only notes the opposite default.
- F4 is real: Task 11 (plan line 180) says "read `orca automations create --help` once ... use exactly that; do not invent one" and gives no outcome if no create-disabled option exists, while its acceptance (line 186) requires one. Task 12 has a stop clause for a missing removal verb; Task 11 has no equivalent.
- F5 is real: Task 9 declares only `Depends on: Task 7` (line 150) but its acceptance (line 155) expects `record` and `clear` in `--help`, which Task 8 adds. Task 10 (line 163, `Depends on: Task 7, Task 9`) has the same hole for its "all five commands" check (line 174).
- F6 and F7 point at genuine seams: an unreadable state directory maps to `unknown` with exit 0 (Task 1, line 32) while an unwritable one exits 3 (Task 7, line 123), and a mode-000 directory is both; and the spec's missing-handle fallback to `unknown` (source.md:72) is flagged in Tasks 2 and 3 but not pinned in Task 4's tests.
- It labels non-blocking items as non-blocking and keeps a consistent single severity vocabulary, which makes the card easy to act on. Its blind calibration (C = 0.73) is slightly above variant-2's (0.70).

All of that is a fair reason to prefer variant-1 on coverage and form. I accept it.

## Strengths claimed

1. F1 is the sharper statement of the safety defect, and it carries a second harm that variant-1 does not mention. Evidence: Task 12 says "the command reports `failed` with the exact create argv ... and the next `install-net` run defines the job again" (plan line 196). I read `src/superclaude/cli/asks/net.py:83-99`: `install_net` treats an absent job as new and calls `create_args(workspace)` with no `enabled` argument (line 89). Task 11 (plan line 180) keeps the default of `create_args` as enabled, with `"--enabled"` at net.py:52. So after a failed recreate of a job that was disabled, the ordinary next `install-net` run creates it ENABLED. Spec line 183 says "the migration never switches a job on". The calibrator confirms this holds (reviewer-2-calibration.md: "F1 holds ... `create_args(workspace)` whose default is enabled"). One mitigation I should state: `install-net` creation is itself gated on the owner's go in chat, so the re-enable is not silent. It is still a spec breach.

2. F2 is correct and cites the exact opposite rules. Plan line 194: "A listed row without the key is not treated as false: unknown is not false, it returns `exists`", and acceptance line 201 pins `exists` for a row with no key. Spec line 347: "a missing `reuseSession` counts as not reused". These cannot both hold. Calibrated at 0.90, the highest of either card.

3. F3 finds a real ordering gap that variant-1 did not see. Task 4 (plan line 73) fixes the order "unreadable input gives `unknown` first and writes nothing", and the spec lists unreadable "state files" as `unknown` (source.md:85). But the answer step never reads the state file (Task 6 acceptance, line 115: "the alert step is the only reader and writer of the state file"), and Task 7 runs "the answer, then the alert step" (line 123). So one matched, identity-passing terminal plus no record plus a corrupt state file writes the first-seen record, then the alert step finds the corrupt file. No planned test combines these. Variant-1's F6 touches the same state-directory seam but only looks at exit codes, not at the write that has already happened.

4. F4 about the coverage matrix is verified. I searched `/home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/reflect/pre-TASK-WF-planSource-20261215-171338-20261215171625/artifacts/coverage-matrix.json` for `missing`, `lose the job`, `intact`, `catalogue` and `five commands`: no matches. It does have rows for "needs-migration" (line 308) and "the migration never switches a job on" (line 319), which is why the two plan contradictions at spec lines 347 and 349 slipped through as "covered". Explaining why the contradictions hid is useful to the person who must fix the process, even though it is not a plan defect.

5. Restraint. Variant-2 does not raise two variant-1 findings that look like false or weak positives (see Weaknesses 1 and 3 below). A card with 4 findings that has 2 clean blockers and 1 real edge case has a better signal-to-noise ratio than a card where the calibrator scored 4 of 11 findings at or below 0.50.

6. The Notes section states reasoned non-findings, not just silence: the no-Coder-edit rule "is carried by the plan constraints", the spec allows dropping the simulated scheduled-run test, and the Task 4 versus Task 5 "writes no file" assertion "can reasonably be read as applying to that task's branch". That last one is the same issue variant-1 raises as F8 (MINOR); variant-2 resolved it in the note and I think that is the better call (Task 5 line 92 opens with the no-terminal case and its assertion at line 100 sits under that case).

## Weaknesses identified in variant-1

1. F3 misdescribes `shape_ok`, and the unpassable-check conclusion does not follow. Variant-1 says "`shape_ok` treats any placeholder word as matching". I read `tests/engine/callsites.py:183-202`: a `None` word matches any placeholder, but a literal word is run through `re.fullmatch(pattern, got, re.DOTALL)` against that placeholder's own pattern (lines 191-197). The harness words are not `None`: `harness_orca_argvs` in `tests/asks/test_sentinel_pins.py:94-99` turns every non-literal word into the literal string `"<arg>"`. So a removal template whose id placeholder has a strict pattern (one that does not accept `<arg>`) is not admitted for the harness argv and the test at `tests/engine/test_callsite_inventory.py:498-502` stays green. Whether such a pattern fits real automation ids is [UNVERIFIED] (I did not find the id format). Plan line 196 also offers an exit: "use a different argv shape or update that test's expectation, whichever the test's own text allows". Calling this "cannot be done as written" overstates it. The calibrator scored it 0.30.

2. F5 says Task 16 inherits the missing Task 8 dependency. I read plan line 250: Task 16 says `Depends on: Task 7, Task 8, Task 10, Task 15`. Task 8 is listed. The hole exists for Task 9 and Task 10, but not Task 16. Also the tasks are numbered in order, so an executor walking them runs Task 8 before Task 9 anyway; the practical impact is low. The diff analysis rates it "High" (U-003); I would say Low to Medium.

3. F9 (Task 16 bans absolute paths other than the verb install path while requiring quoted script and lock paths) looks like a false positive. The paths the plan requires the document to quote are written as `${HOME}/.aidev/coordinator-ensure.lock` and `~/.claude/projects`, which are not absolute paths. Calibrator 0.40. [Partly UNVERIFIED: I did not read how the acceptance test would detect "absolute path".]

4. F6 is real in a narrow case (mode-000 directory) but its rule is stated as a MAJOR conflict between "unreadable" and "unwritable". Those are different operations on different code paths (store readers versus the commands layer). The sharper defect on that seam is the write-before-read order that variant-2's F3 names, which variant-1 missed.

5. Variant-1 misses the re-enable harm in F2/F1 (its F2 stops at "accepts a lost job"). It does connect disabled jobs to the create option (its F4), but never says that the recovery path `install_net` -> `create_args(workspace)` defaults to enabled. That is the more serious consequence of the lost job.

6. Eleven findings, six of them MAJOR with non-blocking flags, dilutes the two real blockers in the findings block. An orchestrator that auto-fixes "blockers and mediums" (owner rule in MEMORY: surgical remediation) will spend effort on F3 (shape_ok), F9 and F10 that a calibrator rated at or below 0.50.

## Concessions

1. Severity labels disagree inside variant-2 (X-004): the table says F1 HIGH, F2 MEDIUM, F3 HIGH, F4 MEDIUM; the findings block says CRITICAL, MAJOR, MAJOR, MAJOR. F2 is "MEDIUM" yet marked blocking. This is a real clarity defect (calibrator: classification clarity 0.60).
2. F3 is overstated as blocking. The calibrator's point holds: the record is written from a matched, identity-passing terminal and would be the correct record anyway, and source.md:350 (F5) itself requires the waiting state to be written in a separate step after the answer. So the spec tension is spec-internal, and the plan resolved it without a stated rule. It deserves a non-blocking MAJOR or Medium, not HIGH. Calibrated 0.45.
3. F4 is a finding about the review artifact, not a plan departure, yet it is tagged "Drift", and the findings block gives the matrix the role `plan`. It also says "the latter two are covered by the plan, the former two are contradicted", which is a statement about plan content mixed into a matrix finding.
4. Coverage is thin. Variant-2 missed: the Task 9/10 dependency hole; the Task 11 missing-option gap; the handle-less terminal pin (spec 72); the exit-code seam on the state directory; the fake-Orca mechanics in Task 10; the second unmapped row INF-031; spec line 222 naming line 5 of the G11 file while the plan names only line 13; and spec line 348 including the contract text in the `--fresh-session` check while plan line 187 limits it to `net.py` and tests (all three from the calibrator notes, reviewer-2-calibration.md).
5. No fix guidance (calibrator: actionability 0.50). In particular no remedy for F3.
6. Self-reported identity "GPT-5.5" against the pinned claude-haiku-5-5 (X-005). The calibrator says it did not affect scores, but it is a provenance question the orchestrator already flagged.
7. Variant-2 does not list what it read, so a reader cannot tell which of its "checked all 16 task bodies" claims are backed by file reads. Variant-1's evidence list is better.

## Shared assumptions

- A-001: ACCEPT. `source.md:344` heads the section "Plan review findings to settle (advisory review of the earlier plan version; each is settled inside the task it names)". "Settled inside the task it names" makes F1 to F10 requirements on the plan, not advice. F2 (line 347) and F4 (line 349) are written as rules ("must be handled by a stated rule", "must not lose the job"). One qualification worth noting: line 349 is labelled Medium and line 347 blocking by the earlier reviewer, but both cards correctly treat a plan that does the opposite as a blocking departure.
- A-002: ACCEPT. I read the live plan file: line 194 begins the Task 12 migration paragraph, 196 the policy-pin paragraph and the non-atomic sentence, 201 the `exists` acceptance, 203 the failed-create acceptance; line 73 is Task 4's write sentence; 106, 115, 123 are Task 6 and Task 7 as cited. Variant-2's citations match the file as is. Variant-1's header says its numbers are the brief's hunk lines minus 36 and they land on the same lines.
- A-003: QUALIFY. The diff analysis says neither card checked whether Orca allows two jobs with the same name. It is true that neither checked, and I did not check either, so whether duplicates are allowed is [UNVERIFIED]. But "create before remove is not available" is too strong. Spec line 349 gives two options ("create or verify the new job before the old one is removed, or stop with the old job intact"). The harness shows the job name is a parameter of the create argv (`tests/paid/harness.py:572-573` replaces the value after `--name`), and plan line 194 itself allows that an edit verb may exist ("the verb that removes or edits"). So a different-name create, an in-place edit, or a preflight check that stops before removal are all candidate designs. The plan's design (remove, then create) is a choice, not a forced path. Even if create-before-remove were impossible, the spec's "stop with the old job intact" bound means the plan must at least gate the removal on something it can verify first.

## Per-point positions

| Point | Superior variant | Confidence | Reason |
|---|---|---|---|
| S-001 (form) | variant-2 (slight) | 0.40 | Table with an evidence column is faster to scan; prose is also readable. Low stakes. |
| S-002 (scope disclosure) | variant-1 | 0.75 | Lists what was read and what was not; variant-2 gives a unit count with no file list. |
| S-003 (severity labels) | variant-1 | 0.85 | One label set. Variant-2 has two that disagree. |
| C-001 (job lost on failed create) | variant-2 | 0.70 | Same blocker plus the recreate-enabled harm, with net.py:83-99 evidence. |
| C-002 (missing `reuseSession` key) | variant-1 | 0.60 | Also catches that the `exists` dict never carries the value and the spec's whole-dict update. |
| C-003 (policy pin vs harness test) | variant-2 | 0.55 | Not raising it avoids a mis-stated finding; variant-1 found the seam but described `shape_ok` wrongly. |
| C-004 (no create-disabled option) | variant-1 | 0.75 | Real unpassable-acceptance gap at plan lines 180 and 186. |
| C-005 (Task 9 dependency) | variant-1 | 0.70 | Real, low impact since tasks run in numeric order. |
| C-006 (unreadable vs unwritable state dir) | variant-1 | 0.60 | Real in a narrow case. |
| C-007 (handle-less terminal) | variant-1 | 0.60 | Spec line 72 fallback is not pinned in Task 4's tests. |
| C-008 (Task 4 vs Task 5 write assertion) | variant-2 | 0.55 | Reasoned it away; assertion sits under the no-terminal case. |
| C-009 (Task 16 absolute-path ban) | variant-2 | 0.55 | Variant-1's finding looks like a false positive (`${HOME}` and `~` are not absolute). |
| C-010 (Task 14 baseline method) | variant-1 | 0.55 | Valid but minor. |
| C-011 (Task 10 fake-Orca mechanics) | variant-1 | 0.55 | Plausible; I did not read probes.py:482 or relay.py:244, so [UNVERIFIED]. |
| C-012 (write before corrupt state read) | variant-2 | 0.60 | Real ordering gap that variant-1 missed; blocking label overstated. |
| C-013 (coverage matrix) | variant-2 | 0.60 | Verified by search; low value to plan quality. |
| C-014 (review scope claims) | variant-1 | 0.70 | Evidence list makes claims checkable. |
| C-015 (gate rules) | tie | 0.50 | Both verified, no defect. |
| X-001 (write before corrupt state file) | variant-2 | 0.55 | Defect exists (plan lines 73, 115, 123; spec 85); variant-1 omission is closer on severity. |
| X-002 (`shape_ok` and placeholders) | variant-2 | 0.75 | `callsites.py:190-197` fullmatches literal words; harness words are the literal "<arg>" (`test_sentinel_pins.py:94-99`). |
| X-003 (Task 16 inherits the Task 9 hole) | variant-2 | 0.80 | Plan line 250 lists Task 8. Task 10 (line 163) does lack Task 8, so variant-1 is half right. |
| X-004 (severity labels inside variant-2) | variant-1 | 0.90 | Genuine defect of variant-2. |
| X-005 (reviewer identity) | variant-1 | 0.70 | Consistent self-report; variant-2 mismatch is a provenance flag only. |
