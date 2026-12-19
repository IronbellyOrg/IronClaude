# Refactoring Plan: merge of the two reflect reviewer cards

## Overview

- Base variant: reviewer-2-card (variant 2, qa lens). Selected by `base-selection.md`: combined 0.901667 against 0.780625, margin 0.121, no tiebreaker needed.
- Incorporated from reviewer-1-card (variant 1): the live-log measurement and the repair detail for F1, the merged commit-boundary repair, the test-file naming finding, and the "checked, no defect" list.
- Judge rulings used as the single authority for every disposition: `judge-rulings.md` (same folder). Debate convergence 0.818 (18 of 22 points); one HIGH invariant (INV-001) was unaddressed in debate, so the merge status is `partial`.
- Output: `../merged-verdict.yaml` (and a copy beside this file) with `merge_method: adversarial`; the merge log is `merge-log.md`.
- Paths below: `P` = `.dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/TASK-WF-designSpec-20261217-221551.md` (the plan), `S` = `.dev/tasks/to-do/TASK-WF-designSpec-20261217-221551/source.md` (the spec).

## Planned Changes

Each change names the merged finding id used in `merged-verdict.yaml`, its source, its severity, whether it blocks, and the claim, repair and citations to write (copy the claim text exactly; do not reword).

### Change 1: F1, from reviewer-2-card F1 (base) and reviewer-1-card F1, CRITICAL, blocking (Decision)

- Claim: "The slice 0 log proof cannot pass as written. Task 1 freezes the 50 most recently modified session logs, so logs that are still being written are in the set (measured on 2026-12-17: 19 of 2,386 logs over 1,000,000 bytes changed in the last 60 minutes, 6 to 9 in the last 5, including this session's own 13,993,883-byte log). Task 2 requires every selected log's SHA-256 to be unchanged after the run and Task 4 reports the proof blocked if one hash changed; Task 1's rerun check also needs an unchanged folder. Tasks 3, 4, 22, 23, 27, 29 and 30 depend on that proof. No stable-byte snapshot is defined."
- Repair: "Record per log a frozen byte boundary (length cut back to the last newline) in selection.tsv and hash only those bytes; have the extractor, the readers (80-line pieces) and the settlement read only within the boundary, with labels defined as of it; rewrite Task 1's rerun check (reproduce the same prefix hashes from the recorded selection.tsv) and its 'no file written' checks (scripts open logs read-only and write only under .dev/issues/1298/coverage/); require every settled label to cite a record inside the boundary; record in a plan artifact and in the Task 30 body that the spec's hash (source.md:288) is read as a hash of the frozen prefix. Verify: no Task 1-4 criterion depends on an unchanged ~/.claude/projects/ or on a whole-file hash of a growing log."
- Citations (role plan unless noted): P 34-34, P 41-41, P 51-51, P 69-69, P 74-74; spec S 286-288. Judge ruling basis: INV-001, INV-003, INV-005 folded in.

### Change 2: F2, from reviewer-2-card F4 (base), reviewer-1-card F4 and F8, MAJOR, blocking (Missing)

- Claim: "No task or acceptance check carries the design's commit boundaries. The design says the hook goes last and alone so one revert removes it (spec 343) and the plan repeats the promise in its Goal and Phase 8 title, but the plan cannot commit during the plan phase and the only committing step is the launch prompt's generic single commit, which has no slice list. Task 27 also edits a slice A file and possibly a slice C test after the hook tasks."
- Repair: "Add ./artifacts/commit-plan.md, named in Task 30's criteria and as the file the submit step must follow, that assigns every allowed path and .dev/tasks to exactly one commit: three code commits A, B, C with the placement of the constants freeze stated and no coverage-data commit; tests/asks/test_asks.py split by hunk between A and B; the last commit exactly the hook script, hooks.json, install_hooks.py and the two hook test files (Task 27's edit to a hook test goes there); the after-commit check `git show --name-only --format= HEAD` must list exactly that set; the revert set is defined by path and any review fix to a hook file is its own hook-only commit; commit messages avoid the banned issue words. Verify: the artifact exists and partitions all 35 or 36 allowed paths with no path in two commits except the named hunk split."
- Citations: P 15-15, P 299-299, P 335-343 (Task 27), P 406-417 (Task 30); spec S 343-345, S 349-349; launch prompt `.dev/issues/1298/launch-prompt.md` lines 19 and 26.

### Change 3: F3, from reviewer-2-card F9 (base), MAJOR, blocking (Decision); disputed finding ruled by the judge at 75 percent

- Claim: "Task 29's check says every changed path must be on the allowed list or be the task package, with no exception, and the Constraints say a path outside the list fails the gate. The listing it names (git status --short) also shows untracked paths: the working files under .dev/issues/1298/coverage/, which Tasks 1-4 must create and Tasks 27 and 30 read after the gate, and the untracked .dev/brainstorms/20261217-plain-language-ask-format/ folder that the plan never mentions. Read literally the check cannot pass, and deleting the files is not a valid workaround. The 'with any difference explained' line does not waive it."
- Repair: "Reword Task 29's criterion to: every changed or untracked path is in the list, is the task package, or lies under .dev/issues/ or .dev/brainstorms/ (working files that are never staged); add `git diff --cached --name-only` to the commands; add that the submit step reruns that listing after staging and checks it against the list plus .dev/tasks. Verify: with the current three untracked entries and the coverage working files present, the reworded criterion can pass and the staging ban is unchanged."
- Citations: P 24-24, P 28-28, P 361-361, P 403-404; spec S 347-347, S 396-396.

### Change 4: F4, from reviewer-1-card F2, MINOR, not blocking (the base card rejected it as unproven; both advocates ended at MINOR)

- Claim: "Task 20 says to add a report test and Task 23 says to add the design section 3.2 tests without naming a file. Task 20's own criterion runs tests/sweep/test_report.py, which exists but is not on the 35-path allowed list, so an executor who picks it fails the allowed-files check."
- Repair: "Name tests/sweep/test_cli_contract.py as the home of the report test (plan line 259) and tests/sweep/test_asks.py for the section 3.2 tests (plan line 293), in preference to growing the list. Verify: every test file Tasks 20 and 23 tell the executor to edit is on the list."
- Citations: P 259-259, P 293-293, P 363-397.

### Change 5: F5, from reviewer-2-card F5 (base) and reviewer-1-card F5, MINOR, not blocking

- Claim: "Task 8 attributes the helper sentence to Task 9, but Task 10 writes it; Task 8's green-run criterion names Tasks 9, 12 and 13 only, and Task 28's Depends on omits Task 10. The final gate depends on Task 10, so no final check changes."
- Repair: "Plan line 114: Task 9 becomes Task 10; plan line 121: add Task 10; plan line 347: add Task 10 to Task 28's Depends on."
- Citations: P 114-114, P 121-121, P 140-145, P 347-347, P 359-359.

### Change 6: F6, from reviewer-2-card F10 (base), downgraded to MINOR, not blocking

- Claim: "Task 30 only writes pr-body.md but says Covers REQ-1298004. The monitored submission, the owner's go and the URL check are owned by the launch prompt's submit block, outside the plan, so the defect is a coverage overclaim, not a missing task."
- Repair: "Change plan line 412 so the Covers line claims the body text only, and add: the plan stops here; the submit step runs /sc:pr-submit --monitor 3 after the owner's go and checks the URL."
- Citations: P 406-417; spec S 397-397; launch prompt lines 19, 21-29.

### Change 7: add the "checked, no defect" list from reviewer-1-card as `checked_no_defect` in the merged verdict

- Items: the 35-path allowed list count; the helper-size arithmetic (9,486 + 2 + 109 = 9,597, under 9,600); the WC-20 pins at tests/skills/test_worker_contract.py lines 334-336 and 349; tests/skills/test_launch_prompt_handoff.py lines 240-243, 273 and 277-291; WORKER-CONTRACT line 73 as the Task 14 edit site; the 11 other copies of the old sentence are not pinned by test_turn_end_marker.py; plugin copies exist only for the two closeout templates and the two files that carry the old sentence.

## Changes NOT Being Made (dropped, with the judge's reason)

| Source finding | Disposition | Reason |
|---|---|---|
| reviewer-1-card F3 (placement in issue-summary.md) | dropped | Task 9 keeps a machine-readable header first (P 127) and Task 12 requires every reader test to pass (P 165), so following the plan cannot leave the bad placement; both advocates agreed |
| reviewer-1-card F6 (launch-guard note) | dropped | unverified; no refusal trace; both advocates agreed |
| reviewer-1-card F7 (other projects' logs) | dropped | the design requires it (S 285-288); outputs are bounded (P 24, 58, 63); both advocates agreed |
| reviewer-1-card F8 (Task 27 order) | merged into F2 | its stated ground misreads S 345; its sound part (late edits to slice A and C files) is part of the F2 repair |
| reviewer-2-card F8 (matrix incomplete) | dropped as a plan finding | it criticises the review's own matrix; every contract it names has plan tasks; kept as a note for the reflect instrument (INF-003 maps to Task 21, INF-006 to Task 6, INF-013 has no test in Task 24) |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| 1 | Low (text only) | wrong repair wording would mislead the plan reviser | edit the yaml entry |
| 2 | Low | commit map left vague | edit the yaml entry |
| 3 | Low | disputed grade (75 percent judge confidence) | the disposition records the dispute |
| 4-7 | Low | none | edit the yaml entry |

## Review Status

Auto-approved. No separate analytical-agent review of this plan ran (the judge's rulings file was the review of record); the merge executor validates the output (YAML parses, ids unique, every cited line range exists).
