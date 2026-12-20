---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261219-233253
version: "1"
priority: Medium
created_date: "2026-12-19"
---

# Run hook scripts from their installed copies (issue 1552)

Source: ./source.md
Goal: A fresh IronClaude worktree runs the workspace-write guard from its installed copy under the user's home folder without `make sync-dev`, and the installer registers the /sc:recommend Phase 0 reminder once for every project instead of the project settings registering it.

## Constraints

- Only four files may change: `.claude/settings.json`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `tests/cli/test_install_hooks.py`. Stop and ask before leaving them. Assumption from the source: fewer than 100 changed lines.
- Out of scope: `plugins/superclaude/hooks/hooks.json`, everything under `src/superclaude/hooks/scripts/`, the `Makefile`, and the documentation passages the source lists as a follow-up for the owner.
- Under `.claude/` only `.claude/settings.json` may be changed or staged; never stage the generated copies under `.claude/hooks/`, `.claude/skills/`, `.claude/agents/`, `.claude/commands/` or `.claude/templates/`.
- Keep tests lean: exactly two new tests, no others.
- Final regression commands (run by the executor after the last task, in this order): `make sync-dev` (generates the `.claude/` copies that some tests read; none exist in a fresh worktree), `uv run pytest tests/cli/test_install_hooks.py tests/hooks tests/commands/test_routing_plugin_parity.py -q`, `uv run pytest`, `make lint`, `make verify-sync`.

## Phase 1: Installer registers the recommend hook

## Task 1: Register the recommend hook in the installer's hooks file

Covers: REQ-1552003

In `src/superclaude/hooks/hooks.json`, add one registration to the `PreToolUse` list: matcher `Skill`, a single command hook with command `~/.claude/hooks/sc-recommend-phase0.sh`, type `command`, timeout 3, and no `description` key (no neighbouring entry has one). Insert it after the ask-format-check entry (the entry whose command is `~/.claude/hooks/ask-format-check.sh pre-tool`, lines 115-124) and before the launch-level-guard entry that follows it (starts at line 125). The launch-job-identity entry must stay last and the launch-level-guard entry must stay second to last, because `tests/hooks/test_launch_level_guard_registration.py` (lines 112-118) and `tests/cli/test_install_hooks.py` (lines 957 and 1335) pin that tail order. The installer's merge (`_merge_settings` in `src/superclaude/cli/install_hooks.py`, ownership by exact command string) needs no code change: a new source entry is inserted before the first registration owned by a later source entry.

Acceptance criteria:
- `jq . src/superclaude/hooks/hooks.json` exits 0, and `jq '[.hooks.PreToolUse[] | select(.matcher == "Skill")] | length' src/superclaude/hooks/hooks.json` prints 1.
- That entry's only hook has command `~/.claude/hooks/sc-recommend-phase0.sh` and timeout 3, the entry has no `description` key, and it sits between the ask-format-check entry and the launch-level-guard entry in the `PreToolUse` array.
- The launch-job-identity registration is still the last `PreToolUse` entry and the launch-level-guard registration is still second to last.
- `uv run pytest tests/hooks/test_launch_level_guard_registration.py tests/cli/test_install_hooks.py tests/cli/eval/test_hook_adapter.py tests/unit/test_cli_install.py -q` passes with the entry in place (no existing test needs editing).
- Start state: none, reads no runtime id at start: src/superclaude/hooks/scripts/sc-recommend-phase0.sh:23

## Task 2: Rewrite the installer comments for the two project-registered scripts

Covers: REQ-1552004

In `src/superclaude/cli/install_hooks.py`, rewrite the two comment blocks inside `_FRESHNESS_SCRIPTS`: the block above `"reject-workspace-writes.sh"` (lines 54-65) and the block above `"sc-recommend-phase0.sh"` (lines 69-78). For the guard: it is registered only by this repository's project `.claude/settings.json`, which runs the installed copy at `$HOME/.claude/hooks/reject-workspace-writes.sh`, so a checkout needs `superclaude install` and not `make sync-dev`; it stays in the list because `make verify-sync` (`Makefile` lines 344-363) requires every script under `src/superclaude/hooks/scripts/` to be listed. For the recommend script: it is registered for every project by `src/superclaude/hooks/hooks.json` (PreToolUse, matcher `Skill`), like the other hooks, and is fail-open and advisory. Change comments only: the list entries (lines 65 and 78) and all code stay as they are.

Acceptance criteria:
- `grep -n 'CLAUDE_PROJECT_DIR' src/superclaude/cli/install_hooks.py` prints nothing.
- `reject-workspace-writes.sh` and `sc-recommend-phase0.sh` each still appear exactly once as list entries in `_FRESHNESS_SCRIPTS`, and `git diff` for this file shows only comment lines changed.
- The guard comment names `$HOME/.claude/hooks/reject-workspace-writes.sh` and `superclaude install`; the recommend comment says the source `hooks.json` registers it (PreToolUse, matcher `Skill`).
- `make lint` passes for the file.
- Start state: none, launch path unchanged: src/superclaude/cli/install_hooks.py:187

## Phase 2: Project settings run the installed guard

## Task 3: Point the project guard at the installed copy and drop the project recommend entry

Depends on: Task 1

Covers: REQ-1552001, REQ-1552002, REQ-1552003

In `.claude/settings.json`, change the command on line 10 from `$CLAUDE_PROJECT_DIR/.claude/hooks/reject-workspace-writes.sh` to `$HOME/.claude/hooks/reject-workspace-writes.sh`, keeping matcher `Write|Edit`, timeout 3 and the existing `description`. Delete the whole second `PreToolUse` registration (matcher `Skill`, lines 15-25, command `$CLAUDE_PROJECT_DIR/.claude/hooks/sc-recommend-phase0.sh`) so the recommend hook runs once, from the user settings the installer writes. This task depends on Task 1 so the installer registration exists before the project registration goes away. `.claude/settings.json` is the only tracked file under `.claude/`; no other `.claude/` path changes.

Acceptance criteria:
- `jq . .claude/settings.json` exits 0, `PreToolUse` holds exactly one registration with matcher `Write|Edit` and command `$HOME/.claude/hooks/reject-workspace-writes.sh`, timeout 3, and the file has no registration with matcher `Skill`.
- `grep -c 'CLAUDE_PROJECT_DIR' .claude/settings.json` prints 0, and the only `.claude/hooks/` substring left in the file is the one preceded by `$HOME/`.
- Running the file's own guard command from a worktree that has no `.claude/hooks/` folder rejects a matching path: extract it with `jq -r '.hooks.PreToolUse[0].hooks[0].command' .claude/settings.json`, then pipe `{"tool_input":{"file_path":"/tmp/x/.claude/skills/demo-workspace/a.md"}}` into `bash -c` of that string; the exit code is 2 and stderr names `.dev/eval-workspaces/demo/a.md`.
- `git status --porcelain` (which covers staged, unstaged and untracked paths) lists `.claude/settings.json`, and `git status --porcelain | grep -v -E '^.. (\.dev/|\.claude/settings\.json$|src/superclaude/hooks/hooks\.json$|src/superclaude/cli/install_hooks\.py$|tests/cli/test_install_hooks\.py$)'` prints nothing.
- Start state: none, reads no runtime id at start: src/superclaude/hooks/scripts/reject-workspace-writes.sh:20

## Phase 3: Regression tests

## Task 4: Add the project-settings test

Depends on: Task 3

Covers: REQ-1552002, REQ-1552004

In `tests/cli/test_install_hooks.py`, add `test_project_settings_hooks_use_installed_copies` near line 729 (after the existing real-`hooks.json` tests, using the same `Path(__file__).resolve().parents[2]` repo-root pattern as the test at line 693). It reads the tracked `.claude/settings.json`, collects every hook command from every event, and asserts four things: the command `$HOME/.claude/hooks/reject-workspace-writes.sh` is present (so deleting the guard cannot make the test pass); no command contains `.claude/hooks/` unless it starts with `$HOME/.claude/hooks/`; the basename of every `$HOME/.claude/hooks/<name>` command is a member of `_FRESHNESS_SCRIPTS` (import it from `superclaude.cli.install_hooks`, as the test at line 13 of `tests/hooks/test_worker_stop_guard_registration.py` does); and no command names `sc-recommend-phase0`.

Acceptance criteria:
- `uv run pytest tests/cli/test_install_hooks.py -k project_settings_hooks_use_installed_copies -q` passes after Task 3.
- Reverting only line 10 of `.claude/settings.json` to `$CLAUDE_PROJECT_DIR/.claude/hooks/reject-workspace-writes.sh` in a scratch copy of the repo makes this test fail on the presence assertion and on the prefix assertion; the test never reads `.claude/hooks/` (it needs no `make sync-dev`).
- The test adds no new import beyond `_FRESHNESS_SCRIPTS` and no fixture.

## Task 5: Add the installer registration test

Depends on: Task 1

Covers: REQ-1552003, REQ-1552004

In `tests/cli/test_install_hooks.py`, add `test_install_hooks_registers_sc_recommend_phase0_once` near line 826 (after `test_install_hooks_installs_and_registers_block_bare_python` at line 811 and its helper `_assert_block_bare_python_installed` at line 799, whose real-source install pattern it follows), parametrized on `force` with `[False, True]`. It runs `install_hooks(target_path=tmp_path / ".claude" / "settings.json", force=force)` twice against the real `src/superclaude/hooks/hooks.json` (no `fake_source_hooks` fixture), asserts `ok` both times, then reads `hooks.PreToolUse` from the written settings file and asserts that exactly one hook has command `~/.claude/hooks/sc-recommend-phase0.sh`, that its registration has matcher `Skill`, and that the hook equals `{"type": "command", "command": "~/.claude/hooks/sc-recommend-phase0.sh", "timeout": 3}`. It also asserts `tmp_path / ".claude" / "hooks" / "sc-recommend-phase0.sh"` is a file and executable (`os.access(path, os.X_OK)`; the installer chmods 0o755 at `install_hooks.py:297-300`).

Acceptance criteria:
- `uv run pytest tests/cli/test_install_hooks.py -k registers_sc_recommend_phase0_once -q` passes for both `force` values after Task 1, and the second install leaves exactly one matching entry (no duplicate, no removal).
- With the Task 1 entry removed from `src/superclaude/hooks/hooks.json` in a scratch copy of the repo, the test fails on the one-entry assertion.
- The test writes only under `tmp_path`; it never reads or writes the real `~/.claude`.
- `uv run pytest tests/cli/test_install_hooks.py -q` passes in full.
