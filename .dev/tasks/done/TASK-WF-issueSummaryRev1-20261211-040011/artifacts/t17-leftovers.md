# T17 leftovers: current-behaviour mentions of the closeout entry step

Search run on 2026-12-11 over the tracked tree, excluding `.dev/`, `docs/testing/`, released changelog sections and the coordinator's own `report-entry` text. Patterns: `--entry-key`, `settle.sh entry`, `superclaude orchestrator report-entry`, "work report entry", `issue-open`, and every line that names closeout together with `entry`, `three items` or `all three`.

## Acceptance search

`git grep -n 'report-entry\|orchestrator report' -- src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md plugins/superclaude` prints nothing.

## The three files named by the accuracy check

| File | Result | Decision |
|---|---|---|
| `docs/user-guide/flags.md` | exists; no `--entry-key` row and no closeout text | nothing to edit |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` | exists; no closeout text | nothing to edit |
| `docs/testing/master-51f0c9a1/sysop/E10-coordinator-worker-contract-closeout.md` | absent in this checkout; `git grep` of `docs/testing` for `--entry-key` and `settle.sh entry` finds nothing | nothing to edit (a dated test record would be left in any case) |

## Remaining hits

| Where | What it is | Decision |
|---|---|---|
| `docs/designs/sc-closeout.md` lines 65, 355, 611, 636, 661 | D10, the 5.3 removal note, U1, the risk row and the 12.2 row 2, each marked dropped or superseded by issue 1088 | left: records of the owner's 2026-12-02 decision and of a past draft |
| `tests/commands/test_closeout_command.py` lines 65, 75 and `tests/skills/test_closeout_protocol.py` lines 3252 to 3268 | the tests that assert the step and its flags are gone | left: they must name the removed text to prove it is absent |
| `tests/skills/test_closeout_protocol.py` line 3257 | `settle.sh task ... --issue-open` must print `SETTLE_FAIL usage` | left: same reason |
| `src/superclaude/commands/coordinator.md` line 32, `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` line 34, `.../refs/return-contract.md` lines 3 and 5 | the coordinator's own work report entry (its `templates/entry.md`) | left: a different verb and file, owned by issue 716; the plan says not to touch it |
| `src/superclaude/core/WORKER-CONTRACT.md` lines 459, 461, 471 and `docs/designs/issue-closeout-coordinator-route.md` line 139 | "entry line" in the coordinator's run note, and "all three hold" (three release conditions) | left: unrelated English uses |
| `tests/skills/fixtures/issue_create/issue-771.json` | text of a fixture issue body that names the coordinator | left: a fixture, not closeout behaviour |
| `tests/worktree_cleanup/test_rules.py` | the rule name `issue-open` of the worktree cleanup | left: a different feature |

No hit that describes current closeout behaviour is left.

## Gate run (2026-12-11, planning base HEAD 8ba750f63)

| Command | Result |
|---|---|
| `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py` | 1574 passed |
| `make test` (first run, before `make sync-dev` and with no pinned ruff in the virtual environment) | 17 failed, 11 errors: 26 tests that read the dev mirror folder and 2 that run `python -m ruff` |
| `make sync-dev`, then `make verify-sync` | both exit 0, "All components in sync" |
| `make install` (the repo's dev setup, which puts the pinned ruff 0.15.20 into the virtual environment) | exit 0 |
| `uv run pytest tests/audit tests/cli/test_verify_sync_hooks.py tests/cli/eval/test_claude_process_adapter.py` after the sync and install | all pass (the 2 adapter tests passed after the install) |
| `uv run ruff check` (whole repo) | All checks passed |
| `make test` (second full run, after the sync and install; log `.dev/issues/1088/gate-make-test.log`) | 34737 passed, 70 skipped, 2 xfailed, 0 failed, exit 0 |
| `diff -r src/superclaude/skills/sc-closeout-protocol plugins/superclaude/skills/sc-closeout-protocol`, and `cmp` of the command file and of `HOW-WE-WORK.md` with their plugin copies | no difference |

The 28 first-run failures all came from the checkout state (no synced mirror, no pinned ruff), not from this change; none touches closeout. The branch is 46 commits behind `origin/integration` with no commit of its own; the pull request step rebases onto it, and the searches and `make test` are run again after that rebase (its result goes in the same report folder under `.dev/issues/1088/`).
