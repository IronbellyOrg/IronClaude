review: 2 of 4 (companion of REPORT.md)

# Medium findings of the second review of the issue 618 plan, as a findings block

This file restates, in the findings-v1 form that `remediate.py medium-ids` reads, the five Medium findings D-2 to D-6 of `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpecRev1-20261222031129/REPORT.md` (the legacy report has no findings block). It adds no finding. Each anchor is copied exactly from the candidate plan `/home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-040127/TASK-WF-designSpecRev1-20261222-040127.md`. The one blocking finding D-1 was repaired and re-checked as resolved in `rereview-1/REPORT.md`; the 14 Note findings D-7 to D-20 are not repaired.

## Findings block

```findings-v1
{"id": "D-2", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "anchor": "taken exactly as written on line 356 of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`", "refs": ["D-2"], "claim": "Task 11 looks for the VG-4 item by line 356 after its own reformat moves that line, so the check cannot be followed literally; locate the item by its bold VG-4 marker and keep the marker in Task 8."}
{"id": "D-3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "in a temporary project that has no `.ruff-version`", "refs": ["D-3"], "claim": "The temporary project and directory locations are unstated, and under the worktree the ruff extend-exclude of .dev/ can make the format check pass without checking anything; require mktemp -d under /tmp, outside the worktree."}
{"id": "D-4", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "`uv run pytest tests/pr_submit/test_validation_gate.py tests/skills/test_worker_contract.py -v` passes", "refs": ["D-4"], "claim": "Task 8 does not run tests/pr_submit/test_static_grep.py, which bans the words git and gh in fsm.py, so a docstring that uses them first fails in Task 11."}
{"id": "D-5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`make test` is run once, alone, in the background", "refs": ["D-5"], "claim": "A background make test writes probe files and rewrites hook files while other Task 11 commands run, so those commands can fail for no real reason; start it last and run nothing else until it exits."}
{"id": "D-6", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "on a clean copy of `origin/integration`", "refs": ["D-6"], "claim": "No method is given for the clean copy; a git archive copy lacks the gitignored .claude mirrors that several tests compare, so name a method that runs make sync-dev in the copy."}
```
