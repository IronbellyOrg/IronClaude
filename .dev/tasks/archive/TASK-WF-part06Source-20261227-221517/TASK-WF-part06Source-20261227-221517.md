---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part06Source-20261227-221517
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Remove the file-changed hook and the code that reads its output

Source: ./source.md
Goal: No shipped hook script that never runs, and no code that waits for its output. The no-read and old-read edit blocks stay as they are.

## Constraints

- The only guard behaviour that changes is the one the source names and the owner decided: the edit gate no longer blocks on a `changes.jsonl` row (`external_change`). No other verdict, message or exit status of any hook changes.
- Only the files named in the two tasks change outside this package. `docs/testing/release/a6-baseline.md` changes only if `tests/skills/test_release_testing_baselines.py` fails on a count or line that this removal moved.
- No test is deleted, loosened or skipped. An existing expectation changes only where it names the removed script, field or block.
- Tests start hook scripts only with a temporary home folder and made-up input. No installed hook, no settings file and nothing under `.claude/` is edited by hand or staged.
- `CHANGELOG.md` history, `KNOWLEDGE.md`, `docs/testing/v*`, `docs/testing/master-*` and `docs/testing/release/guides/` are not edited.
- While building, run only the test files named here, `make sync-dev`, `make verify-sync`, `make lint` and the format check. No full test run, push or pull request is part of this plan; each needs the coordinator's word. No GitHub issue is filed. `tests/cli/test_install_hooks.py` is not run by the worker.
- Each `superclaude evidence capture` command is run from the repository root with `--owner TASK-WF-part06Source-20261227-221517`; its `--out` value is the path, from the root, of the named file inside the `artifacts` folder of this package.
- If a retry ladder is needed, its adviser calls use the sonnet alias.

## Phase 1: Remove the hook and its readers

## Task 1: Delete the script, the two readers and the list entries

First add `tests/hooks/test_freshness_no_change_log.py`, which runs the two hooks with a temporary `HOME` and made-up input: with a recent Read row and a newer `changes.jsonl` row, `freshness-pre-edit.sh` exits 0; `freshness-user-prompt.sh` prints no `changed_since_last_turn` and leaves `changes.jsonl` unchanged; an edit with no Read and an edit after a Read older than 1800 seconds still exit 2 with their messages; and `freshness-file-changed.sh` is not in the hook scripts folder. Run it and see the change cases and the absence case fail.

Then, under `src/superclaude/hooks/scripts/`: delete `freshness-file-changed.sh` with `git rm`; in `freshness-pre-edit.sh` remove `CHANGES_FILE` (line 13), the external_change check (lines 104-112), the `EXT_SEEN` variable and the `external_change_seen` field of the telemetry row (lines 117-125) and the `external_change)` message case (lines 139-141); in `freshness-user-prompt.sh` remove the block that consumes `changes.jsonl` (lines 87-105), `CHANGED_FIELD`, `CHANGED_PATHS`, `CHANGED_COUNT` and their truncation and `changed_count` telemetry value (lines 206-260), keeping the RESUMED line, its truncation and the truncation telemetry row. In `src/superclaude/cli/install_hooks.py` remove the note (lines 41-47) and the list entry (line 53). Remove the script's name from `tests/cli/test_install_hooks.py:93` and `tests/unit/test_cli_install.py:126`.

Acceptance criteria:
- `./artifacts/t1-red.md` (`superclaude evidence capture --kind pytest`) shows the new tests failing before the change.
- `uv run pytest tests/hooks/test_freshness_no_change_log.py tests/hooks/test_freshness_state.py tests/hooks/test_freshness_pre_edit_create_case.py tests/hooks/test_freshness_subagent_start_policy.py tests/hooks/test_auggie_first.py tests/unit/test_cli_install.py tests/cli/eval/test_hook_adapter.py -q -p no:cacheprovider` exits 0 after the change, saved as `./artifacts/t1-green.md`.
- `git diff` of `freshness-pre-edit.sh` shows the `no_prior_read`, `create_allowed`, `read_too_old` and `recent_read` paths and their messages unchanged, and `bash -n` passes on both edited hooks, saved as `./artifacts/t1-syntax.md`.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:49

## Phase 2: Update the living references

## Task 2: Update the documents, release-test text and comments that name the removed parts

Depends on: Task 1

Remove or correct each mention of the script, the `changes.jsonl` file, the `changed_since_last_turn` field and the `external_change` reason in: `src/superclaude/core/CLAUDE.md` (line 141); `docs/user-guide/freshness-hooks.md` (lines 11, 39, 170, 183 and the Known limitations section 221-246, which keeps one short note that a change on disk is not detected by this gate); `docs/user-guide/session-management.md` (line 95); `README.md` (line 40); `docs/developer-guide/technical-architecture.md` (line 78); `docs/testing/release/G15-freshness-hooks.md` (the `covers:` line, lines 19 and 34, the reused Steps 6 to 10 and 15 which become 6 to 9 and 15 with five telemetry rows, the file-changed entry, the `changes.jsonl` size line and envelope line of the user-prompt entry, and the Step 21 sentence); row 19 of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`; the hook list of `docs/designs/sc-release-testing.md` (line 212); the table row of `docs/designs/worktree-write-boundary.md` (line 46); and the comments in `src/superclaude/cli/eval/suites/freshness_blocks_unread_edit.yaml` (line 104) and `hook_latency_drift.yaml` (line 17). Then run `make sync-dev`, `make verify-sync`, `make lint` and `uv run ruff format --check src/ tests/`, and write `./artifacts/t2-pr-notes.md`: what was removed and why, one outcome line for each of the findings C-1376, C-0231 and C-0749, the one verdict that changes, the reference search before and after, test results before and after, that a leftover installed copy of the script is never run, the line `Refs IronbellyOrg/IronClaude#1775 (part 06)` and no closing word with the issue number.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_step_files.py tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_file_tests.py -q -p no:cacheprovider` exits 0, saved as `./artifacts/t2-green.md`.
- `git grep -nIE 'freshness-file-changed|changes\.jsonl|changed_since_last_turn|external_change' -- . ':(exclude).dev' ':(exclude)CHANGELOG.md' ':(exclude)KNOWLEDGE.md' ':(exclude)docs/testing/v*' ':(exclude)docs/testing/master-*' ':(exclude)docs/testing/release/guides'`, saved as `./artifacts/t2-search.md`, shows only the new test and lines that say the thing was removed or is not detected.
- `make verify-sync`, `make lint` and the format check exit 0, saved as `./artifacts/t2-checks.md`. Where `make verify-sync` fails only on a leftover generated file under `.claude/` that is not part of this change, it is run on a fresh copy of the tracked sources instead and the file is named.
- `git status --short` shows changes outside `.dev/` only in the files the two tasks name, and `./artifacts/t2-pr-notes.md` holds each item above.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:49
