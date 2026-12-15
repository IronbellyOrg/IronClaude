# Failing tests and the base comparison (stub, filled by Task 19; early findings recorded by Task 1)

Base for every comparison: commit `a7a834320` (the merge commit of this branch before this plan), exported with `git archive` into a new empty folder and run with `uv run pytest` started inside that folder. The copy of `superclaude` that run imports (checked with `uv run python -c "import superclaude; print(superclaude.__file__)"` inside the folder): `<export folder>/src/superclaude/__init__.py`, that is the exported copy and not this worktree.
Second reference: commit `dac38dd9c` (the branch head before the merge of `origin/integration`).

## Failures found so far

| Test | a7a834320 (base) | dac38dd9c (before the merge) | Caused by this plan |
|---|---|---|---|
| `tests/skills/iteration_plan/test_brief.py::test_at_the_cap_with_only_decision_rows_the_brief_lists_them_for_accept_findings` | fails | passes | no |
| `tests/skills/iteration_plan/test_rulings.py::test_accept_findings_takes_an_all_other_row_at_the_cap_and_the_session_then_defers_it` | fails | passes | no |

Cause: the merge of `origin/integration` brought the change of the shared review engine default cap from 3 to 4 reviews (`src/superclaude/cli/review/ledger.py` `new_ledger(doc, cap=4)`, `merge_cmd.py` `--cap` default 4; commits `c8007b17e` and `120968a13`). The two tests build a loop at its cap with the engine default and expect state `escalate` after 3 rounds; with the default 4 the state is `revise`.

## Full runs of Task 19

| Run | Log | Result |
|---|---|---|
| The named set (`tests/skills/test_worker_contract.py`, `test_turn_end_marker.py`, `test_iteration_plan_protocol.py`, `tests/commands/test_iteration_plan_command.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/iteration_plan`, `tests/hooks`, `tests/docs`, `tests/core`, `tests/recommend`) | `t19-tests-named.log` | 8999 passed, 10 skipped, 0 failed |
| All of `tests/skills` and `tests/commands` | `t19-tests-skills-commands.log` | 9516 passed, 19 skipped, 2 xfailed, 1 failed |
| `make verify-sync`, `make lint-architecture`, ruff check, ruff format check | `t19-verify-sync.log`, `t19-lint-architecture.log`, `t19-ruff-check.log`, `t19-ruff-format.log` | all pass (lint-architecture: 0 errors, 5 warnings about other commands' line counts) |

The two failures listed above (`test_brief.py` and `test_rulings.py`, caused by the engine default cap of 4) pass in both full runs: the skill's test helper and `refs/review.md` pass `--cap 3` (ledger question 1). The base run imports `/tmp/ironclaude-base.FGWxWwjq/src/superclaude/__init__.py`, the exported copy.

| Test | Fails here | Fails at `a7a834320` | Caused by this plan |
|---|---|---|---|
| `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` | yes (alone: 1 failed) | yes (alone, in the export: 1 failed) | no |

Why it fails: the test makes a temporary git repository and runs `git add .claude/settings.local.json` in it; that `git add` exits 1 in this environment before the test checks anything of the skill. The test belongs to the issue skill's worktree handling and touches no file of the iteration planning skill. The raw output of both runs is in `t19-failures-raw.log`.

No failure is left that the changes of this plan caused.
