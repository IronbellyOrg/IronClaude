# Raw records kept out of git

Generated logs longer than 1000 lines are not committed. Each is listed here.

| File | Lines | sha256 | Where it is |
|---|---|---|---|
| `./artifacts/t4-gate.log` (the full check run cited by the ledger's T4 and FINAL lines) | 2479 | `dd21b99a5987fc53f5263e3f4638e96eb4560443cdd86c5480594fae3ac9014a` | In the worktree of issue 1247 at `.dev/tasks/done/TASK-WF-issueSummary-20261225-031141/artifacts/t4-gate.log`, with an identical copy at `.dev/issues/1247/regression-gate.log`. Neither is committed. |

Result lines of that log, for readers without the file: line 2001 `9 failed, 52394 passed, 93 skipped, 10 xfailed` (all 9 in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py`; they pass in `./artifacts/t4-gate-rerun.log`), line 2200 `rc_lint=0`, line 2203 `rc_format=0`, line 2443 `rc_verify=0`, line 2478 `17 passed`.

The worktree must be archived and verified before it is removed.
