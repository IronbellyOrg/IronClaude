review: final, outside the 3-review cap

(Final review after the one Medium pass. Reviewer: reflect-reviewer, read-only. Candidate `.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-140128/...md` sha256 6c697d24..., baseline `.dev/tasks/archive/TASK-WF-designPlanFixes-20261218-135627/...md`; the `diff -w` output is in `diff-w.txt` beside this file.)

verdict: PASS. Scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn.
finding_counts: {blocking: 0, label_high: 0, medium: 0, note: 5}

Covered by the reviewer: the install test passes at Task 3 (folder list, usage run, whole-folder copy), the Task 3 reword keeps the a6-baseline numbers, the Task 4 tool list makes the hidden-timeout test passable, the worker-contract bullets in Tasks 3, 7 and 9 are passable.

Follow-up candidates (Notes, none repaired): F1 line 40 may be line 41 once the new row is added; F2 install test function name still says three scripts; F3 common.sh lines 2 and 3 still count scripts; F4 the PATH tool list reads as closed; F5 Task 3 does not repeat the audited-verb rule for the script header.

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the helpers the three scripts share", "refs": ["SKILL.md:40"], "claim": "The common.sh row may sit on line 41 after the new row is added; the quoted text still identifies it."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "test_the_installed_skill_folder_holds_common_sh_next_to_the_three_scripts", "refs": ["tests/skills/test_release_testing_e2e_install.py:817-820"], "claim": "Stale function name and docstring wording only."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the flags of the three scripts", "refs": ["scripts/common.sh:2-3"], "claim": "Comment counts in common.sh lines 2 and 3 stay stale; no test checks them."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`bash`, `jq`, `sed`, `awk`, `tr`, `cut`, `dirname`, `date`, `sleep`", "refs": ["tests/skills/release_testing_fakes.py:430-437"], "claim": "The list reads as closed; a missing tool shows up as a failing test the implementer fixes."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`uv run pytest tests/skills/test_worker_contract.py -q` passes (R2:F1).", "refs": ["tests/skills/test_worker_contract.py:3242-3245"], "claim": "Task 3 does not repeat that the script header must hold no audited write verb."}
```
