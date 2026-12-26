# Task 8: no-model check, scope check and size record

This is the record of the third attempt (the code and the tests were rebuilt after the revert of attempt 2).

## 1. No-model check (after the tests passed)

Search: the whole words `subprocess`, `gh`, `http`, `socket`, `urllib` and `requests`
(pattern `\b(subprocess|gh|http|socket|urllib|requests)\b`) in `collect.py`, `readers.py` and `score.py` of
`.dev/eval-workspaces/exp-finding-followups/`.

Result: no match in any of the three files. PASS.

Note: `score.py` names `drafts.run_scan` as the default scanner of its writer functions. That function lives in
`drafts.py` (part 4) and starts the repository's own comment scan as a local process; it starts no model and sends nothing.

## 2. Scope check (after the lint passed)

Staged by name with `git add .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/`, after the last change to the code, the tests and `codegraph.md`.
Output of `git -c core.quotePath=false diff --cached --name-only` (125 lines):

```
.dev/eval-workspaces/exp-finding-followups/collect.py
.dev/eval-workspaces/exp-finding-followups/pass-rule.json
.dev/eval-workspaces/exp-finding-followups/prompts/reader.md
.dev/eval-workspaces/exp-finding-followups/readers.py
.dev/eval-workspaces/exp-finding-followups/score.py
.dev/eval-workspaces/exp-finding-followups/test_collect.py
.dev/eval-workspaces/exp-finding-followups/test_readers.py
.dev/eval-workspaces/exp-finding-followups/test_score.py
.dev/tasks/archive/TASK-WF-planSource0506-20261226-165943/TASK-WF-planSource0506-20261226-165943.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-165943/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-planSource0506-20261226-165943/artifacts/codegraph-grounding.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-165943/return-contract.yaml
.dev/tasks/archive/TASK-WF-planSource0506-20261226-165943/source.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-182451/TASK-WF-planSource0506-20261226-182451.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-182451/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-planSource0506-20261226-182451/artifacts/codegraph-grounding.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-182451/return-contract.yaml
.dev/tasks/archive/TASK-WF-planSource0506-20261226-182451/source.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-193908/TASK-WF-planSource0506-20261226-193908.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-193908/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-planSource0506-20261226-193908/artifacts/old-plan.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-193908/artifacts/plan.diff
.dev/tasks/archive/TASK-WF-planSource0506-20261226-193908/artifacts/prior-findings.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-193908/artifacts/revision-log.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-193908/return-contract.yaml
.dev/tasks/archive/TASK-WF-planSource0506-20261226-193908/source.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-194617/TASK-WF-planSource0506-20261226-194617.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-194617/artifacts/archive-undo.txt
.dev/tasks/archive/TASK-WF-planSource0506-20261226-194617/artifacts/old-plan.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-194617/artifacts/plan.diff
.dev/tasks/archive/TASK-WF-planSource0506-20261226-194617/artifacts/prior-findings.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-194617/artifacts/revision-log.md
.dev/tasks/archive/TASK-WF-planSource0506-20261226-194617/return-contract.yaml
.dev/tasks/archive/TASK-WF-planSource0506-20261226-194617/source.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/TASK-WF-planSource0506-20261226-194909.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/codegraph.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/old-plan.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/plan.diff
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/prior-findings.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T1/notes.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T1/probe-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T1/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T1/prompt-2-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T1/q0-head
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T1/review-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T2/notes.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T2/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T2/q0-head
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T3/probe-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T3/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T3/prompt-2-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T3/q0-head
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T3/review-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T4/notes.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T4/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T4/q0-head
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T5/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T5/q0-head
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T6/notes.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T6/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T6/q0-head
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T7/notes.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T7/probe-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T7/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T7/prompt-2-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T7/q0-head
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T7/review-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/advice-3-a.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/advice-3-b.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/approach-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/artifacts-2/codegraph.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/artifacts-2/t8-evidence.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/artifacts-2/t8-green.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/artifacts-2/t8-lint.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/artifacts-2/t8-red.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/artifacts-2/t8-scope.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/attempt-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/extras-2-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/extras-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/notes.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/probe-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/prompt-1-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/prompt-2-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/q0-head
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/revert-2.done
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/revert-2.log
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/review-1.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8/review-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/retries/T8_brief-3.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/revision-log.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t1-green-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t1-green.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t1-lint-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t1-lint.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t1-red.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t2-green-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t2-green.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t2-lint-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t2-lint.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t2-red.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t3-green-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t3-green.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t3-lint-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t3-lint.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t3-red.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t4-green.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t4-lint.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t4-red.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t5-green.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t5-lint.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t5-red.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t6-green.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t6-lint.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t6-red.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t7-green-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t7-green.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t7-lint-2.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t7-lint.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t7-red.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t8-green.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t8-lint.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/artifacts/t8-red.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/progress.md
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/return-contract.yaml
.dev/tasks/to-do/TASK-WF-planSource0506-20261226-194909/source.md
```

Staged after this output was taken, by the later `git add` calls of this task, all under `.dev/tasks/`:
`artifacts/t8-scope.md`, `artifacts/t8-evidence.md` and the run's own later records of this package
(the ledger `progress.md` and files of `artifacts/retries/T8/`).

Checks:

- Lines that start with neither `.dev/eval-workspaces/exp-finding-followups/` nor `.dev/tasks/`: 0.
- Lines under the experiment folder: the seven new files (`collect.py`, `readers.py`, `prompts/reader.md`, `score.py`,
  `test_collect.py`, `test_readers.py`, `test_score.py`) and `pass-rule.json`. No other.
- Lines that hold `/local/`: 0.

Result: PASS.

## 3. Size record (after the scope check)

| File | Lines |
|---|---|
| `collect.py` | 120 |
| `readers.py` | 165 |
| `prompts/reader.md` | 30 |
| `score.py` | 345 |
| `pass-rule.json` (not counted) | 25 |
| `test_collect.py` (not counted) | 273 |
| `test_readers.py` (not counted) | 499 |
| `test_score.py` (not counted) | 677 |

Counted lines of this plan (`collect.py` + `readers.py` + `prompts/reader.md` + `score.py`): 120 + 165 + 30 + 345 = 660 (the aim is at most 660).

Running counted total: 980 + 660 = 1,640 (the limit is 2,000 code and prompt lines; owner, chat to the coordinator,
2026-12-26 08:45 UTC: "code only with cuts").
