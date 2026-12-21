<!-- Produced by /sc:adversarial (merge-executor, Step 5) -->
<!-- Base variant: Variant 1 (variant-1-original.md, reviewer 1, analyzer persona), combined score 0.7917 -->
<!-- Incorporated: Variant 2 (reviewer 2), debate rounds 1 and 2, invariant probe INV-001 to INV-008 -->
<!-- Merge date: 2026-12-21 -->

## Verdict

FAIL (one blocking finding). The plan edits two test files that the source's own scope line does not allow, so it cannot run as written until that is repaired.

## What I checked

This merges two reviewer cards (reviewer 1, analyzer persona; reviewer 2, QA persona) written for the plan of issue 1153 against its source file. It also draws on two debate rounds between advocates for the two cards and on a later invariant probe that tested the agreed repairs. It adds no new claims beyond what those records contain.

## Merged findings

**Blocking** M1. The source limits the change to its listed Files, but Task 2 edits `tests/pr_submit/test_conflicts_core.py` and Task 4 edits `tests/pr_submit/test_conflict_sync_protocol.py`, and neither file is listed. The first repair idea (move those tests into listed files) was incomplete. Task 4's step 10(d) pins cannot go in `tests/pr_submit/test_static_grep.py`, which never mentions conflict-mechanical. They must go in `tests/pr_submit/test_pr_open_check.py`, which does not exist until Task 7 creates it, and Task 7 depends on Task 4. Task 2's acceptance text also still names the old test file. Repair: do not widen Files, because that changes an owner-approved line. Create `tests/pr_submit/test_pr_open_check.py` in Task 4 (Task 7 then appends to it, and its "Create" wording changes). Move Task 2's HALT_REASONS membership test to `tests/pr_submit/test_pre_pr_checks.py`, add `Depends on: Task 1` to Task 2 because both tasks edit that file's imports, and rewrite Task 2's acceptance text to name that file. Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:32`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:9-22`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:19`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:20`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:22`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:41`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:46`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:66`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:68`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:104`; `tests/pr_submit/test_pre_pr_checks.py:18`; `tests/pr_submit/test_pre_pr_checks.py:19-27`; `src/superclaude/pr_submit/conflicts.py:151`; `tests/pr_submit/test_conflicts_core.py:1305`.

**Medium** M2. The source requires "No new lint or type errors introduced", but no task and no final check in the plan runs a lint or type check. It is not blocking: the worker brief's regression gate runs the repository's test and lint commands before any commit or push, but only at level full-submit, so the backstop is partial. Repair: add one line to one task's acceptance criteria (for example Task 7's) that runs the repository's `make lint`. Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:33`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:106-110`; `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:13`; `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:37`.

**Medium** M3. No task cites REQ-1153001 or REQ-1153002, so delivery of each criterion cannot be traced, although Tasks 6 and 7 deliver both in substance. Repair: cite REQ-1153001 in the acceptance criteria of Tasks 3 and 4, cite REQ-1153002 in Tasks 6 and 7, and cite both in the Goal line. Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:26-27`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:96-97`.

**Medium** M4. Tasks 3 and 4 quote the remote read as `ls-remote origin "refs/heads/<HEAD_BRANCH>"` with no `git` in front. `test_allowed_tools_cover_every_program` takes the first word of every fenced line and allows only git, gh, uv, make and jq, so a fence line that starts with `ls-remote` turns Task 4's acceptance red. It is not blocking, because Task 4's acceptance runs that test file and the executor can add the word. Repair: write `git ls-remote origin "refs/heads/<HEAD_BRANCH>"`, which still contains the text Task 3 requires. The step 10(d) fence must hold exactly two plain command lines (the `gh pr view` line and the `git ls-remote` line), with no comment lines and none mentioning push, placed after line 176 and before line 185 of conflict-mechanical.md. Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:54`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:68`; `tests/pr_submit/test_conflict_sync_protocol.py:724-746`; `tests/pr_submit/test_conflict_sync_protocol.py:40`; `tests/pr_submit/test_conflict_sync_protocol.py:720-746`; `tests/pr_submit/test_conflict_sync_protocol.py:754-767`; `tests/pr_submit/test_conflict_sync_protocol.py:158-170`.

**Medium** M5. Task 5 edits `refs/merge-guard.md`, which sits under the folders scanned by `tests/skills/test_worker_contract.py`, but Task 5's acceptance does not run that test. The test needs one exact whole-line key for every new line that matches the write-verb pattern and rejects stale keys, so keying a single bullet is not enough. Repair: add `tests/skills/test_worker_contract.py` to Task 5's acceptance, and have Tasks 3 and 4 key every new line that matches the write-verb pattern, not one. Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:82-85`; `tests/skills/test_worker_contract.py:3234-3245`; `tests/skills/test_worker_contract.py:3299-3306`; `tests/skills/test_worker_contract.py:5229`.

**Medium** M6. The re-drive row says a Branch B re-drive of kind merge, sync or ci runs "under the full guard", and SKILL.md says the re-driven push first runs the Wave 6 pre-push head guard. Neither says such a re-drive passes the new open check, so one remediation push path named in the source is not covered. Repair: state in step 10(d), or in the re-drive row at conflict-mechanical.md lines 270-272, that a re-drive of kind merge, sync or ci runs the open check before its push, and make Task 7's consumer assertions cover it. Citations: `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:270-272`; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:327`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:26`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:104`.

**Medium** M7. Task 1 says the names empty, null, HEAD and None never give True. In `fsm.py`, `_BAD_BRANCH_NAMES` holds only the empty string, "null" and "HEAD"; Python None is rejected only because it is not a string, and the string "None" is a legal branch name that is accepted. The plan's rewrite of line 156 also has to move from three deltas to four. Repair: Task 1 must say Python None (not the string "None"), and the line-156 rewrite must list the open check as the fourth delta after head, parent and base ancestry. Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:35`; `src/superclaude/pr_submit/fsm.py:635`; `src/superclaude/pr_submit/fsm.py:656`; `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:156`.

**Note** M8. The reflect coverage matrix has no rows for source.md lines 48-50 (the blocked status with no waiver) or line 57 (other readers of the remote output are excluded). The plan carries both, so this is a traceability gap in the matrix and the planned behaviour is unaffected. Repair: add matrix rows for those two spans; no plan change. Citations: `.dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml:13-35`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:48-50`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md:57`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:23`; `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:114-116`.

**Note** M9. Task 6 says the driver reads the state through the fake gh with the json state field, but the fake `pr view` ignores `--json` and `-q` and prints the whole `view.json`, so the driver must parse JSON. The existing driver already does this, so an executor will cope. Repair: reword Task 6 so the driver parses `view.json` and takes its state field. Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:93`; `tests/pr_submit/test_set_draft_state.py:41-46`; `tests/pr_submit/test_merge_guard_scenarios.py:127-130`.

**Note** M10. Task 3 places the new SKILL.md bullet "directly after" the Wave 6 L3 only bullet and "before the Wave 6 merge guard bullet or the Wave 6b bullet that follows". The "or" leaves the position open. Repair: name one position, directly after the Wave 6 L3 only bullet (line 338) and before the Wave 6 merge guard bullet. Citations: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md:54`.

## Not adopted

- Variant 2 F1 (lint gap graded blocking): its own advocate conceded, nothing named rests on it, partial backstops exist, and its own table rates it MEDIUM.
- Widening the Files list instead of moving the tests: it changes an owner-approved line (`source.md:32`) and the repair needs no owner decision.
- Variant 2's Deviations table and adherence counts (25 units, 23 covered): the counts are unverified and the table contradicts the card's own grades.
- Treating Variant 2's identity mismatch as a plan finding: it concerns the reviewer, not the plan, and is recorded in telemetry only.

## Merged findings block

```yaml
merged_findings:
  - id: M1
    grade: blocking
    category: contradiction
    claim: "Source scope line limits the change to its listed Files, but Task 2 edits test_conflicts_core.py and Task 4 edits test_conflict_sync_protocol.py, neither listed; the first repair (move the tests) also left Task 4 and Task 2 acceptance unpassable."
    repair: "Do not widen Files. Create test_pr_open_check.py in Task 4 (Task 7 appends), move the HALT_REASONS test to test_pre_pr_checks.py with Depends on Task 1 for Task 2, and rewrite Task 2 acceptance to name that file."
    sources: [v1.F1, v2.F2, INV-001, INV-002, INV-007]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md", line_start: 32, line_end: 32}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md", line_start: 9, line_end: 22}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md", line_start: 19, line_end: 19}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md", line_start: 20, line_end: 20}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md", line_start: 22, line_end: 22}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 41, line_end: 41}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 46, line_end: 46}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 66, line_end: 66}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 68, line_end: 68}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 104, line_end: 104}
      - {path: "tests/pr_submit/test_pre_pr_checks.py", line_start: 18, line_end: 18}
      - {path: "tests/pr_submit/test_pre_pr_checks.py", line_start: 19, line_end: 27}
      - {path: "src/superclaude/pr_submit/conflicts.py", line_start: 151, line_end: 151}
      - {path: "tests/pr_submit/test_conflicts_core.py", line_start: 1305, line_end: 1305}
  - id: M2
    grade: medium
    category: missing-requirement
    claim: "Source requires no new lint or type errors, but no task or final check runs a lint or type check; the worker brief regression gate backstops it only at level full-submit."
    repair: "Add one line to one task's acceptance criteria (for example Task 7) that runs make lint."
    sources: [v1.F4, v2.F1]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md", line_start: 33, line_end: 33}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 106, line_end: 110}
      - {path: "src/superclaude/cli/issue_pipeline/templates/worker-brief.txt", line_start: 13, line_end: 13}
      - {path: "src/superclaude/cli/issue_pipeline/templates/worker-brief.txt", line_start: 37, line_end: 37}
  - id: M3
    grade: medium
    category: missing-requirement
    claim: "No task cites REQ-1153001 or REQ-1153002, so delivery per criterion cannot be traced, although Tasks 6 and 7 deliver both in substance."
    repair: "Cite REQ-1153001 in the acceptance criteria of Tasks 3 and 4, REQ-1153002 in Tasks 6 and 7, and both in the Goal line."
    sources: [v1.F3]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md", line_start: 26, line_end: 27}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 96, line_end: 97}
  - id: M4
    grade: medium
    category: unpassable-check
    claim: "Tasks 3 and 4 quote the remote read as ls-remote origin without git; a fence line starting ls-remote fails test_allowed_tools_cover_every_program, which allows only git, gh, uv, make and jq as first words."
    repair: "Write git ls-remote origin refs/heads/<HEAD_BRANCH>; the step 10(d) fence holds exactly two plain command lines (gh pr view and git ls-remote), no comments, none mentioning push, placed after line 176 and before line 185."
    sources: [v1.F2, INV-005]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 54, line_end: 54}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 68, line_end: 68}
      - {path: "tests/pr_submit/test_conflict_sync_protocol.py", line_start: 724, line_end: 746}
      - {path: "tests/pr_submit/test_conflict_sync_protocol.py", line_start: 40, line_end: 40}
      - {path: "tests/pr_submit/test_conflict_sync_protocol.py", line_start: 720, line_end: 746}
      - {path: "tests/pr_submit/test_conflict_sync_protocol.py", line_start: 754, line_end: 767}
      - {path: "tests/pr_submit/test_conflict_sync_protocol.py", line_start: 158, line_end: 170}
  - id: M5
    grade: medium
    category: unpassable-check
    claim: "Task 5 edits refs/merge-guard.md under the root scanned by test_worker_contract.py but its acceptance does not run it; that test needs an exact whole-line key for every new line matching the write-verb pattern."
    repair: "Add tests/skills/test_worker_contract.py to Task 5 acceptance, and have Tasks 3 and 4 key every new write-verb line, not one."
    sources: [INV-003]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 82, line_end: 85}
      - {path: "tests/skills/test_worker_contract.py", line_start: 3234, line_end: 3245}
      - {path: "tests/skills/test_worker_contract.py", line_start: 3299, line_end: 3306}
      - {path: "tests/skills/test_worker_contract.py", line_start: 5229, line_end: 5229}
  - id: M6
    grade: medium
    category: missing-requirement
    claim: "No text says a Branch B re-drive of kind merge, sync or ci runs the step 10(d) open check before its push; the re-drive rows and the Branch B text name only the full head guard."
    repair: "State in step 10(d) or the re-drive rows that a re-drive of kind merge, sync or ci runs the open check before its push, and make Task 7 consumer assertions cover it."
    sources: [INV-008]
    citations:
      - {path: "src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md", line_start: 270, line_end: 272}
      - {path: "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md", line_start: 327, line_end: 327}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md", line_start: 26, line_end: 26}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 104, line_end: 104}
  - id: M7
    grade: medium
    category: other
    claim: "Task 1 says names empty, null, HEAD and None never give True, but fsm.py rejects Python None only as a non-string; the string None is a legal branch name and is accepted. The line-156 rewrite must also move from three deltas to four."
    repair: "Task 1 must say Python None (not the string None), and the line-156 rewrite must list the open check as the fourth delta after head, parent and base ancestry."
    sources: [INV-006]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 35, line_end: 35}
      - {path: "src/superclaude/pr_submit/fsm.py", line_start: 635, line_end: 635}
      - {path: "src/superclaude/pr_submit/fsm.py", line_start: 656, line_end: 656}
      - {path: "src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md", line_start: 156, line_end: 156}
  - id: M8
    grade: note
    category: other
    claim: "The reflect coverage matrix has no rows for source.md lines 48-50 (blocked status, no waiver) or line 57 (other remote readers excluded); the plan carries both, so this is traceability only."
    repair: "Add matrix rows for source.md:48-50 and source.md:57; no plan change."
    sources: [v2.F3]
    citations:
      - {path: ".dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml", line_start: 13, line_end: 35}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md", line_start: 48, line_end: 50}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md", line_start: 57, line_end: 57}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 23, line_end: 23}
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 114, line_end: 116}
  - id: M9
    grade: note
    category: other
    claim: "Task 6 says the driver reads state through the fake gh with the json state field, but the fake pr view ignores --json and -q and prints the whole view.json."
    repair: "Reword Task 6 so the driver parses view.json and takes its state field."
    sources: [v1.F5]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 93, line_end: 93}
      - {path: "tests/pr_submit/test_set_draft_state.py", line_start: 41, line_end: 46}
      - {path: "tests/pr_submit/test_merge_guard_scenarios.py", line_start: 127, line_end: 130}
  - id: M10
    grade: note
    category: other
    claim: "Task 3 says to place the new SKILL.md bullet before the Wave 6 merge guard bullet or the Wave 6b bullet, which leaves the position open."
    repair: "Name one position: directly after the Wave 6 L3 only bullet (line 338) and before the Wave 6 merge guard bullet."
    sources: [tier1.F3]
    citations:
      - {path: ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md", line_start: 54, line_end: 54}
```
