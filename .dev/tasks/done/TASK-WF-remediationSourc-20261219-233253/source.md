# Remediation source: issue 1552, hook paths in .claude/settings.json

Source: .dev/troubleshoot/bug-hook-paths-claude-settings-json-point-20261219222710/REPORT.md (status partial; reason: validator rule A5, all cards source-static and nothing executed after the change). Owner-approved design from issue 1552 (IronbellyOrg/IronClaude#1552), approved 19 Dec 2026; keep tests lean (owner instruction).

## Summary

Two hooks in the tracked `.claude/settings.json` run from `$CLAUDE_PROJECT_DIR/.claude/hooks/`, a folder that exists only after `make sync-dev`. In a fresh worktree every Write or Edit reports the workspace-write guard as not found. The /sc:recommend Phase 0 reminder is registered only by that project file, so the installer never turns it on in other projects. Fix: run the guard from its installed copy, register the recommend hook once through the installer's registration file, and remove the project entry for it.

## Files

Only these four files may change (stop and ask before leaving them; assumption: fewer than 100 changed lines):
- `.claude/settings.json`: line 10 guard command becomes `$HOME/.claude/hooks/reject-workspace-writes.sh` (matcher Write|Edit, timeout 3 and the description stay); delete the whole Skill registration (lines 15-25).
- `src/superclaude/hooks/hooks.json`: add to PreToolUse the registration with matcher `Skill`, one command hook `~/.claude/hooks/sc-recommend-phase0.sh`, timeout 3, no `description` key. Place it after the ask-format-check entry (lines 115-124) and before the launch-level-guard entry (starts line 125). Appending it last would break `tests/hooks/test_launch_level_guard_registration.py:112-118` and `tests/cli/test_install_hooks.py:957` and `:1335`.
- `src/superclaude/cli/install_hooks.py`: rewrite the comments at lines 54-65 and 69-78. Guard: registered only by this repository's project settings, reads the installed copy through `$HOME`, so it needs `superclaude install`, not `make sync-dev`. Recommend script: registered by the source hooks.json like the others. The `_FRESHNESS_SCRIPTS` list does not change (`make verify-sync` compares file names with it, `Makefile:344-363`).
- `tests/cli/test_install_hooks.py`: exactly two new tests.
  - `test_project_settings_hooks_use_installed_copies` (near line 729): read `.claude/settings.json` from the repo root (`Path(__file__).resolve().parents[2]`); assert the `$HOME/.claude/hooks/reject-workspace-writes.sh` command is present (so deleting the guard cannot pass); assert no command contains `.claude/hooks/` unless it starts with `$HOME/.claude/hooks/`; assert every script named is in `_FRESHNESS_SCRIPTS`; assert no command names `sc-recommend-phase0`. It fails before the fix.
  - `test_install_hooks_registers_sc_recommend_phase0_once` (near line 826), parametrized on force False and True: install twice with the real hooks.json into a temporary settings file (`tmp_path / ".claude" / "settings.json"`); assert exactly one entry with matcher `Skill`, command `~/.claude/hooks/sc-recommend-phase0.sh`, timeout 3; assert the installed script is a file and executable. Model: the real-install helper near line 799. It fails before the fix.

## Acceptance criteria

- REQ-1552001: The workspace-write guard runs in every IronClaude checkout with no `make sync-dev`, and the /sc:recommend Phase 0 hook runs wherever /sc:recommend runs.
- REQ-1552002: The project settings name no `$CLAUDE_PROJECT_DIR/.claude/hooks/` path; the workspace-write guard remains project-only and points to its installed copy.
- REQ-1552003: The installer registers the recommend hook under PreToolUse with matcher Skill, and the project settings no longer register it a second time.
- REQ-1552004: Installer comments and any tests pinning old paths are updated. The checks in the test plan pass.

## Verification (the regression gate)

`uv run pytest tests/cli/test_install_hooks.py -q`; `uv run pytest tests/cli/test_install_hooks.py tests/hooks tests/commands/test_routing_plugin_parity.py -q`; `uv run pytest`; `make lint`; `make verify-sync`; `git diff --cached --name-only` shows only the four allowed files plus `.dev/tasks`. Note: `make verify-sync` and tests that read `.claude/` need `make sync-dev` first in this worktree; never stage anything under `.claude/` except `.claude/settings.json`.

## Out of scope (do not change)

The plugin copy `plugins/superclaude/hooks/hooks.json` (already differs from the source; no script copy there); `src/superclaude/hooks/scripts/*` (including any change to how the recommend script emits its reminder); the Makefile; documentation passages (follow-up for the owner, not this change): `docs/developer-guide/technical-architecture.md:93-94`, `docs/user-guide/freshness-hooks.md:150-153`, `src/superclaude/commands/recommend.md:64` and `plugins/superclaude/commands/recommend.md:64` (byte-identical pair, parity test `tests/commands/test_routing_plugin_parity.py:41-47`), `docs/testing/release/G16-guard-hooks.md:59,61`.

## Known risks (carry into the plan)

- The guard now depends on the installed copy under `~/.claude/hooks/`; a contributor who never ran `superclaude install` still sees "not found".
- After the project Skill entry is removed, the reminder runs in this repository only once `superclaude install` has added the entry to `~/.claude/settings.json`.
- Not observed: that `$HOME` expands in a project-settings hook command; that plain stdout from a PreToolUse hook reaches the model (docs excerpt says no; follow-up, not this change).
- Rollback: revert the settings, hooks.json, comments and test changes together.

## References

- .dev/troubleshoot/bug-hook-paths-claude-settings-json-point-20261219222710/REPORT.md, candidate-fixes.md, doc-context.md, tier2-enrichment.md
- .dev/issues/1552/issue-summary.md, .dev/issues/1552/issue-body.md

## Pipeline Hardening

Not applicable: static registration path, no runtime boundary escape (HC0 applicable=false, REPORT.md Pipeline Hardening Closure).

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261219-224742 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261219-224742/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1552/.dev/reflect/pre-remediationSourc-20261219225528/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
