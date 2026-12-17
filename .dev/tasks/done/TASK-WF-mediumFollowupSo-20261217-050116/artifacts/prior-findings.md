review: 2 of 3

# Re-review of TASK-WF-mediumFollowupSo-20261217-045822 (reflect-reviewer, read-only)

Verdict: PASS. F1 and F2 are resolved. One new Medium finding (F11), no new blocking finding.

## What was covered

The diff (three hunks: the slug line, the Task 3 Rules bullet, the Task 4 third acceptance bullet); the prior report; `_find_run` at iterclick.py lines 2953 to 2974; SKILL.md line 42; design page lines 1170 to 1176. F3 to F10 were not rechecked.

## Prior blocking findings

F1: resolved. The new Task 3 bullet keeps the folder form `<state root>/<key>/runs/<run id>` and a clause to glob `<state root>/*/runs/<run id>` when no `key=` was printed (as after `--resume`). That matches `_find_run`, which finds the run with `state_root.glob(f"*/runs/{args.run_id}")` (iterclick.py line 2962).

F2: resolved. The new check expects 13 changed places (three whole rows removed, ten lines shortened in place). The count matches the Part E list; rows 1172, 1174 and 1175 are the three whole rows. The primary method, `git diff --word-diff`, can hold on a correct edit.

## New findings

F11. Medium. Task 4's third acceptance bullet offers a second method, "or a count of its changed hunks", that cannot give 13. Git merges adjacent changed lines into one hunk; rows 1174 and 1175 are adjacent, so a hunk count is at most 12. The word-diff method in the same bullet still works, so nothing named rests on the hunk alternative. Fix: drop the hunk-count alternative, or say to count changed rows and lines, not hunks.

Form note (no finding): the plan text carries the tags "(F1)" and "(F2)" inside the instructions.

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"id": "F11", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "or a count of its changed hunks, shows 13 changed places in all", "claim": "A hunk count cannot give 13 because adjacent changed rows 1174 and 1175 merge into one hunk, so the alternative method in the check cannot match the stated number."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the third part, the clause with `test_inv001_fresh_state_root.py`", "claim": "Design line 508 ends with a sentence that lists the cases of the deleted test name and line 1000 says each is pinned by a test, so both describe a test that is no longer named."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "delete the section \"## The parts of preview.md\"", "claim": "Deleting the parts section leaves SKILL.md line 96 saying E-CLK-AMBIGUOUS is a finding in part 4 of the preview with no ref that defines the parts."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the staged paths are the files named in this plan plus `.dev/tasks`", "claim": "Task 5 acceptance names staged paths but no task stages anything, so the always-staged rule for .dev/tasks has no step and the criterion is unmet or vacuous."}
```
