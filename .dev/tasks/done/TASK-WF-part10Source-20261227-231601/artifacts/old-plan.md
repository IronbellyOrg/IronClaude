---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part10Source-20261227-231227
version: "1"
priority: Low
created_date: "2026-12-27"
---

# Move `session-init.sh` into the hooks scripts folder

Source: ./source.md
Goal: One folder for hook scripts and no special case for this file.

## Constraints

- The script's content, mode, installed path and registration do not change. No hook verdict changes. No check asks for less.
- Only the files named in the task change outside this package. `docs/testing/release/a6-baseline.md` changes only if `tests/skills/test_release_testing_baselines.py` fails on a count this move changed.
- No test is deleted, loosened or skipped. An existing expectation changes only where it names the old folder or the removed installer names.
- Tests start hook scripts only with temporary folders. No installed hook, no settings file and nothing under `.claude/` is edited by hand or staged.
- While building, run only the commands named here. No full test run, push or pull request is part of this plan. No GitHub issue is filed. `tests/cli/test_install_hooks.py` is not run by the worker.
- Each `superclaude evidence capture` command is run from the repository root with `--owner TASK-WF-part10Source-20261227-231227`; its `--out` value is the path, from the root, of the named file inside the `artifacts` folder of this package.
- If a retry ladder is needed, its adviser calls use the sonnet alias.

## Phase 1: Move the script

## Task 1: Move the file and remove the special cases

First add a test to `tests/unit/test_cli_install.py` that asserts `"session-init.sh"` is in `_FRESHNESS_SCRIPTS`, that `hooks/scripts/session-init.sh` is in the package and `scripts/session-init.sh` is not, and that a forced install into a temporary target writes `hooks/session-init.sh` with the source's bytes and mode 0755. Run it and see it fail.

Then: `git mv src/superclaude/scripts/session-init.sh src/superclaude/hooks/scripts/session-init.sh`. In `src/superclaude/cli/install_hooks.py` add the name to `_FRESHNESS_SCRIPTS`, remove `_LEGACY_SCRIPTS` (line 104), `_get_legacy_scripts_source`, its call, the `legacy_dir` argument of `_copy_scripts` and its loop, and correct the comment at lines 34-39. In `Makefile` remove the sync-dev block that copies the script from the old folder (lines 130-133) and the `case "$$name" in session-init.sh) continue;; esac;` line of verify-sync (line 268).

Update the users of the removed names and the old path: `tests/unit/test_cli_install.py` (move the name from the `"scripts"` list to the `"hooks"` list as `scripts/session-init.sh`, drop the `hooks-legacy-scripts` resolver row, and in `_install_hooks` drop the old assertion and the extra expected entry, which the hooks list then covers); `tests/cli/test_install_hooks.py` and `tests/cli/test_settings_write_safety.py` (write the fake script with the others and drop the replaced lookup); `tests/skills/test_release_testing_coverage.py` (lines 136 and 146); row G17 of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`; `src/superclaude/scripts/README.md`; `docs/designs/worktree-write-boundary.md` (line 61); `docs/developer-guide/technical-architecture.md` (line 70); `docs/developer-guide/session-memory.md` (line 72); `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (line 1574).

Run `make lint` and `uv run ruff format --check src/ tests/`, run `make sync-dev` and `make verify-sync` only on a fresh copy of the tracked files as changed, run `tests/cli/test_verify_sync_hooks.py` alone on that copy, and write `./artifacts/t1-pr-notes.md`: what moved and why, the outcome of finding C-1150, that no verdict changed and the verify-sync check now asks more, the reference search before and after, test results before and after, the line `Refs IronbellyOrg/IronClaude#1775 (part 10)` and no closing word with the issue number.

Acceptance criteria:
- `./artifacts/t1-red.md` (`superclaude evidence capture --kind pytest`) shows the new test failing before the move.
- `uv run pytest tests/unit/test_cli_install.py tests/cli/test_settings_write_safety.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_baselines.py tests/skills/test_release_testing_step_files.py tests/cli/eval/test_hook_adapter.py tests/hooks -q -p no:cacheprovider` exits 0, saved as `./artifacts/t1-green.md`.
- `git diff -M HEAD --stat` shows the script as a rename with no content change.
- `git grep -nE 'src/superclaude/scripts/session-init|_LEGACY_SCRIPTS|_get_legacy_scripts_source' -- . ':(exclude).dev' ':(exclude)docs/testing/v*' ':(exclude)docs/testing/master-*' ':(exclude)CHANGELOG.md'`, saved as `./artifacts/t1-search.md`, shows no line.
- On the fresh copy `make verify-sync` and `tests/cli/test_verify_sync_hooks.py` pass, and `make lint` and the format check exit 0, saved as `./artifacts/t1-checks.md`.
- `git status --short` shows changes outside `.dev/` only in the files this task names, and `./artifacts/t1-pr-notes.md` holds each item above.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:8
