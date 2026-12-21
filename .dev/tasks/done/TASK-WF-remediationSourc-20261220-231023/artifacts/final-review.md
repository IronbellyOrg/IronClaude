review: final, outside the 4-review cap

## Verdict

PASS. No blocking defect. One Medium and two Notes, listed as follow-up candidates (reviewer: reflect-reviewer, read-only; saved by the workflow run).

## Findings

1. Medium: the Task 1 code block breaks the format check the repair added to Task 6. The line `own |= {_project_key(str(p)) for p in scope.worktree_folder.iterdir() if p.is_dir()}` is 84 characters at column 0 and about 96 at the 12-space indent it has inside the function; the limit is 88 (pyproject.toml:176). `ruff format --check` (candidate line 121) would fail if the block is pasted as written; running `ruff format` fixes it. Fix: show the wrapped form, or tell the implementer to run `uv run ruff format` on both files before the closing checks.
2. Note: the "fails against the old code" method in Tasks 3 and 4 is underspecified. Running before Task 1 conflicts with the Depends-on order (Task 3 depends on Task 2, which depends on Task 1); a scratch copy outside the package breaks relative imports (relay.py:34) and pytest imports the installed module; the `make lint` fallback names a type check the Makefile does not have (mypy is a dev dependency only, pyproject.toml:55).
3. Note: the F7 repair is applied unevenly. The "newly scanned asks" reading is in the Task 1 body only, not its acceptance; the docstring instruction does not say which docstring holds the limit; "(unchanged by this change)" reads as docstring text.

## What was covered

Every changed hunk of the supplied diff, the full candidate, source.md, the fix map and the earlier review report (context only); relay.py 20-250, scope.py in full, test_asks.py 1-130 and 1880-1930. Nothing was run, so every pass or fail is read from the code.

## Follow-up candidates

Findings 1 (Medium), 2 (Note), 3 (Note). Nothing is blocking.

## Findings block

```findings-v1
{"id":"FR1","severity":"MAJOR","blocking":false,"category":"contradiction","anchor":"own |= {_project_key(str(p)) for p in scope.worktree_folder.iterdir() if p.is_dir()}","refs":["R1:F3"],"claim":"The Task 1 code block, at the 12-space indent it has inside the function, is about 96 characters against the 88 limit, so pasting it verbatim fails the Task 6 ruff format --check line the repair added; the fix is to show the wrapped form or say to run ruff format."}
{"id":"FR2","severity":"MINOR","blocking":false,"category":"other","anchor":"run it before applying Task 1, or against a scratch copy of","refs":["R1:F4","R1:F2"],"claim":"Running the new tests before Task 1 conflicts with the Depends-on order, and the scratch-copy method does not say how pytest or mypy loads a copy outside the package (relative imports, uncommitted Task 1 edit); the make lint fallback names a type check the Makefile does not have."}
{"id":"FR3","severity":"MINOR","blocking":false,"category":"other","anchor":"for rows already stored the outcome reads as 'for newly scanned asks'","refs":["R1:F7"],"claim":"The newly-scanned-asks reading is in the Task 1 body only, not its acceptance as the fix map says; the docstring instruction does not say which docstring holds the limit, and the phrase 'unchanged by this change' reads as docstring text."}
```
