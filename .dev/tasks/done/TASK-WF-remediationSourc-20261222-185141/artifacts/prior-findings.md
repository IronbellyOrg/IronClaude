review: final, outside the 4-review cap

## Observations

1. The repair added three pieces, as the diff file says. The `diff -w` output (`.dev/reflect/pre-remediationSourc-20261222180455/final-review-diff.txt`, lines 1-12) shows a new slug, a baseline step appended to Task 2's body, and one "No new mypy errors" bullet each in Task 3 and Task 5. No other hunk was found. The revision log (`.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-184734/artifacts/revision-log.md:13-16`) says the same.

2. The new check cannot run as written. The plan uses `uv run mypy src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` in three places: Task 2 body (plan line 40), Task 3 acceptance (plan line 61) and Task 5 acceptance (plan line 91). `mypy>=1.0` is listed only under `[project.optional-dependencies] dev` (`pyproject.toml:45-51`); the base `dependencies` list (lines 34-43) does not include it and neither does the `test` extra. The coordinator's check: `uv run mypy` fails with "Failed to spawn" in this checkout and `uv run --extra dev mypy` works.

3. Nothing in the repo installs mypy as a side effect. The `Makefile` `lint` target runs `$(RUFF) check .` only (`Makefile:63-65`); the Makefile and the CI and pre-commit files searched have no `mypy` match. `make install` uses `uv pip install -e ".[dev]"` (`Makefile:8`), but the plan never requires it before these steps.

4. As written, the baseline log would hold only the spawn error. The later "no error absent from the baseline" comparisons in Tasks 3 and 5 would then fail to run or pass vacuously, because the same spawn error appears in both runs. No type check would happen, so the source requirement "No new lint or type errors introduced." (`source.md:21`) is still not verified. Task 5's lint gate covers ruff only.

5. The placement and timing of the baseline are otherwise sound. Task 2 only edits the test file, so the script is still unfixed when the baseline is taken; Task 5's wording "saved before Task 3" matches that. The fix is mechanical: use `uv run --extra dev mypy ...` in all three places.

## Remaining and rejected Medium findings and Notes (not re-graded)

- M-2, M-3, M-4: not re-opened; Notes from the original report, recorded.
- Form-only Note: the baseline step sits inside Task 2's body, whose title is "Add the adjacency and two-block tests"; Task 2's acceptance criteria (plan lines 42-45) do not mention `./artifacts/t3-mypy-baseline.log`. Tasks 3 and 5 consume it, so the log is not lost.

## Findings block

```findings-v2
{"id":"F-1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): the R1:M-1 repair uses `uv run mypy`, but mypy is only in the optional dev extra, so the command fails to spawn here. The baseline step (Task 2) and the no-new-mypy-errors criteria (Task 3, Task 5) cannot run, and the source's type-error requirement stays unchecked. Use `uv run --extra dev mypy`.","refs":["R1:M-1"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261222-184734/TASK-WF-remediationSourc-20261222-184734.md","line_start":40,"line_end":40,"quote":"run `uv run mypy src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` and save the output to `./artifacts/t3-mypy-baseline.log`"},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261222-184734/TASK-WF-remediationSourc-20261222-184734.md","line_start":61,"line_end":61},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261222-184734/TASK-WF-remediationSourc-20261222-184734.md","line_start":91,"line_end":91},{"role":"spec","path":"pyproject.toml","line_start":45,"line_end":51,"quote":"\"mypy>=1.0\","},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261222-184734/source.md","line_start":21,"line_end":21,"quote":"No new lint or type errors introduced."}]}
{"id":"F-2","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: the baseline-log step sits in Task 2's body, whose title and acceptance criteria do not mention it; only Tasks 3 and 5 consume the log. Placement and labeling only.","refs":["R1:M-1"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-remediationSourc-20261222-184734/TASK-WF-remediationSourc-20261222-184734.md","line_start":36,"line_end":45}]}
```

reviewer_model_self_report: claude-gw-tier1b[1m]

Skipped by the reviewer: REPORT.md was not read, so the M-2, M-3 and M-4 wording is unchecked; it relied on the coordinator's runtime facts about `uv run mypy`. Risk named by the reviewer: a session that already ran `make install` with the dev extra would find `uv run mypy` working; this checkout does not, and the plan does not require it.
