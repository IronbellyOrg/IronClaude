| Status | Result |
|---|---|
| DONE | Reviewed task 2 (record the freeze in every run): all five acceptance criteria are met, with two findings about test proof. |
| NEXT | None for this review. |

**Earlier blocking findings:** none were given, so there is nothing to mark.

**Acceptance criteria** (`S` = `/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite`):

- **T2.AC1, records carry the manifest hash, and a crashed run keeps its cell, fault, real-or-stand-in flag and hash: met.**
  - `T2.AC1@S/run.py:488-497` writes these into `started.json`, and `S/run.py:508` puts them in `run.json`.
  - `S/judge.py:512-513` reads them back after a crash.
  - `S/run.py:551-557` writes the hash into each baseline row.
- **T2.AC2, an automatic fixture points the manifest at a temporary folder: met.** `T2.AC2@S/conftest.py:23-28`
- **T2.AC3, another commit is refused before any work: met.** `T2.AC3@S/run.py:587-598`, tested at `S/tests/test_freeze.py:146`.
- **T2.AC4, a hand-started job with a changed frozen file exits 2 and makes no run folder: met.** `T2.AC4@S/run.py:588-589` and `S/run.py:609-611`, tested at `S/tests/test_freeze.py:146`.
- **T2.AC5, the named tests pass and the summary exists: met.** `T2.AC5@/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t2-test.md:1-8` shows 383 passed. The raw log's checksum matches, and it was written after the last source change.

**Findings**

F1.1 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:138 anchor="Tests first: each new or changed test is seen failing before the change it covers." chk=n,n,n,y family=tests-first fix=freeze a commit that can never equal the default (for example "f"*40, and capture the commit passed to run_job), then see the test fail with run.py's old commit selection: The test that says a frozen job uses the frozen commit passes without the feature. It freezes the current `HEAD` (test_freeze.py:109-112) and expects that commit (test_freeze.py:142). The old code used `origin/integration`, which was the same commit as `HEAD` when the failing run was made at 17:41:09. The branch history shows `origin/integration` did not move from `699683e3ad` until 17:42:32. That run reports 7 failed and 11 passed, and this test is not among the failures. So a later break of this behaviour goes unnoticed whenever the two commits match. The code itself (run.py:590-591) is correct.

F1.2 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/tests/test_limits.py:20 anchor="Tests first: each new or changed test is seen failing before the change it covers." chk=n,n,n,y family=tests-first fix=run the two changed test files against the start versions of run.py and judge.py and save the failing output: The expected field lists changed in `test_limits.py:20` and `test_judge_record.py:43`, but the only failing-run record for this task (`artifacts/t2-red.md`) ran `test_freeze.py` alone. I found no other task 2 failing run in the task's evidence folder. From reading the code, both would fail against the old code because the field sets are compared exactly. What is missing is the observed failure, not a code fix.

**Also checked, no finding**

- The added rule that a run with a planted contradiction never counts is in place: `run.py:494`, `judge.py:613` and `score.py:36`. The scheduler part belongs to task 3.
- No `manifest.json` or `results.jsonl` exists in the repository.
- `ruff check` passes on the suite folder.

Not checked: I did not rerun any tests, and no test covers a crashed run that has a fault (the code at `judge.py:512` does carry it). F1.1 rests on the branch history and the saved failing run, not on a run of my own.

END REVIEW
