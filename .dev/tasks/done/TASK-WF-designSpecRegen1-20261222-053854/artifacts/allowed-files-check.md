# Allowed-files check (recorded after the last edit)

## Reconciled list (design section 8)

- `src/superclaude/cli/review/findings_v2.py`
- `src/superclaude/cli/review/findings.py`
- `tests/review/test_review_findings_v2.py`, `tests/review/test_review_cluster.py`, `tests/review/test_review_verify_citations.py`, `tests/review/test_review_manifest.py`
- the plan package under `.dev/tasks/` (it holds only summary and failure lines of full test runs)
- the brainstorm folder `.dev/brainstorms/20261222-034317-decide-engine-module/`

Never staged: anything under `.dev/issues/`, anything under `.claude/`, any new fixture file.

## `git status --porcelain` after the last edit

```
 M src/superclaude/cli/review/findings.py
 M src/superclaude/cli/review/findings_v2.py
 M tests/review/test_review_cluster.py
 M tests/review/test_review_findings_v2.py
 M tests/review/test_review_manifest.py
 M tests/review/test_review_verify_citations.py
?? .dev/brainstorms/20261222-034317-decide-engine-module/
?? .dev/decisions/
?? .dev/issues/1041/
?? .dev/reflect/pre-TASK-WF-designSpec-20261222-044656-20261222045300/
?? .dev/reflect/rereview-TASK-WF-designSpecRegen1-20261222-053854-1/
?? .dev/tasks/archive/TASK-WF-designSpec-20261222-044656/
?? .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/
```

## Comparison with the reconciled list

- On the list: the six tracked files, the brainstorm folder, and the two package folders under `.dev/tasks/` (the new plan package and the archived first plan package, both under the plan package rule).
- Not on the list, and never staged by the submission steps: `.dev/issues/1041/` (the launch prompt forbids it), `.dev/decisions/` (a ledger folder that the session's hooks created, not written by this work), and the two review run folders under `.dev/reflect/` (local run records; the two reports are kept inside the plan package under `./artifacts/reflect-reports/`).
- Nothing under `.claude/` appears. `make sync-dev` writes only the ignored `.claude/` copy and changes no tracked file.

## Against the issue's old allowed-file list

The old list (`findings_v2.py`, `verify_cmd.py`, one new shared module, four test files with scope notes) predates the move of the citation checker into `findings.py`. The same staged output shows `src/superclaude/cli/review/findings.py`, which the old list does not name, and `verify_cmd.py` is not changed. Against the old list the same output therefore does not pass; it passes only against the reconciled list above.

## The staged check

The literal check of REQ-1041005 is `git diff --cached --name-only`. It must list a non-empty set, and the submission steps run it on the staged set before each commit and compare it with the reconciled list. At this point nothing is staged (staging belongs to the submission steps), so no staged output is recorded here and none is claimed.
