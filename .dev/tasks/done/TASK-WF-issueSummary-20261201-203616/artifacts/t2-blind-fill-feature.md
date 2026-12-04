<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->

## Feature Summary

Add a `--dry-run` flag to the `superclaude install` command that prints which files would be copied to `~/.claude` and writes nothing. People who run the installer get a preview before it changes their home directory. The reader is asked to implement the flag.

## Problem Statement

`superclaude install` copies core files, commands, agents, skills, hooks, templates and user setup into `~/.claude` straight away, and the only preview today is `--list`, which lists framework components without installing (VERIFIED: `src/superclaude/cli/main.py`, the `--list` option on `install`, read). A person cannot see which files would be copied or overwritten before they run it. Other install paths already have a preview: `install_mcp.py` takes a `dry_run` argument (VERIFIED: `src/superclaude/cli/install_mcp.py` line 1365, read through grep), so the file installer is the one without it.

## User Story

As a person installing SuperClaude, I want `superclaude install --dry-run` to print the files it would copy to `~/.claude` and change nothing, so that I can check the effect before I let it touch my home directory.

## Proposed Solution

`superclaude install` gets a `--dry-run` flag (VERIFIED: the command is `def install(target, force, list_only)` in `src/superclaude/cli/main.py` line 46, with `--force` and `--list` options). With the flag set, each installer step (core files, commands, agents, skills, hooks, templates, user setup) reports the destination paths it would write and stops before any write, then the command prints the list and exits 0. Without the flag the behavior does not change. INFERRED: the individual installers (`install_commands`, `install_agents`, `install_core_files`, `install_all_skills`, `install_hooks`, `install_templates`, `install_user_setup`) each take a `force` argument today and would each need a `dry_run` argument, as `install_mcp_servers` already has. Assumption: the output is one path per line, with a final count line.

## Acceptance Criteria

- [ ] `superclaude install --dry-run --target <empty temp dir>` prints the files that would be copied and exits 0, then the temp dir is still empty: `ls -A <temp dir>` prints nothing.
- [ ] Running with `--dry-run` on an installed target leaves every file byte-identical: compare a `find <target> -type f -exec sha256sum {} +` listing before and after.
- [ ] The list printed by `--dry-run` matches the files a real `superclaude install --target <temp dir>` then creates.
- [ ] `superclaude install --help` documents `--dry-run`: `uv run superclaude install --help`.
- [ ] `superclaude install` without the flag behaves as before: `uv run pytest tests/cli/ -v` passes.

## Out of Scope

- `superclaude update` and `superclaude install-skill` (also in `src/superclaude/cli/main.py`) get no `--dry-run` in this issue.
- No change to `superclaude mcp`, which already has its own `--dry-run` path in `src/superclaude/cli/install_mcp.py`.
- No change to which files are installed or to the `--force` backup behavior (`src/superclaude/cli/install_keep.py`).
- Do not stage anything under `.claude/` and do not touch `.dev/issues/921/` or other sessions' worktrees.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/main.py`: the `install` click command, where the option is added and the steps are called (VERIFIED, read).
- `src/superclaude/cli/install_core.py`, `install_commands.py`, `install_agents.py`, `install_skills.py`, `install_hooks.py`, `install_templates.py`, `install_user_setup.py`: the installers the command calls (VERIFIED: function definitions found by grep; INFERRED: each writes to the target and needs a `dry_run` argument).
- `src/superclaude/cli/install_mcp.py`: existing `dry_run` pattern to copy for wording (VERIFIED, grep).
- `tests/cli/test_install_keep.py` and the other `tests/cli/test_install_*.py` files: where the new tests sit (VERIFIED: files listed by glob).
- `ccsession` install step called from `install`: INFERRED, not checked.

## Related Issues/PRs

Not known yet

## Priority

Medium: a planned feature, which is the Medium trigger "a planned feature" in the Priority rule set (refs/create.md); no documented command fails today and `--list` is a partial workaround.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Allowed files: `src/superclaude/cli/main.py`, `src/superclaude/cli/install_core.py`, `src/superclaude/cli/install_commands.py`, `src/superclaude/cli/install_agents.py`, `src/superclaude/cli/install_skills.py`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/install_templates.py`, `src/superclaude/cli/install_user_setup.py`, `tests/cli/test_install_dry_run.py` (new), `docs/reference/` page for the install command if one exists; keep the diff under 250 changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3.

Steps, in order:

- Step 1: Add a `--dry-run` click option to `install` in `src/superclaude/cli/main.py` and pass it to each installer call.
- Step 2: Add a `dry_run: bool = False` argument to each installer in `src/superclaude/cli/install_*.py`; when true, collect and return the destination paths and skip every write, copy and backup.
- Step 3: Print the collected paths one per line with a final count, and exit 0 without writing anything, including no `.bak.*` files.
- Step 4: Add tests in `tests/cli/test_install_dry_run.py` and add a line about the flag to the install docs.

Drawback: each installer gains a second code path that must be kept in step with the real copy logic, or the preview can drift from what is written. Rollback: revert the commit; the flag defaults to off, so nothing else depends on it.

## Test plan

- Tests to add or change: new `tests/cli/test_install_dry_run.py` with `test_dry_run_writes_nothing` (target dir stays empty; fails without the change because the flag does not exist), `test_dry_run_lists_files_a_real_install_creates` and `test_install_without_flag_unchanged`; no existing test needs to change.
- Regression gate: `uv run pytest tests/cli/ -v`, `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies:
  - [ ] `uv run pytest tests/cli/test_install_dry_run.py -v` passes, and `uv run superclaude install --dry-run --target "$(mktemp -d)"` prints a file list and leaves the directory empty.
  - [ ] tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files

<!-- sc:issue:create template=issue-feature-simple -->
