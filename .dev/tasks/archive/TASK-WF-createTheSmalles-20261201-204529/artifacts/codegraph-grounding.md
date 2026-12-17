# Codegraph grounding
## Run state
index_state: fresh
checked_at: 2026-12-01T20:46:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-878
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-878
access: mcp
Changes since index0/0/0; no init/index process found. Markdown not indexed; native Read/Glob floor used. No graph token from parent lookups.
## Resolved symbols
- src/superclaude/cli/install_commands.py:_EXCLUDE_FILES line13 = {README.md}; install_commands enumerates sorted glob('*.md') excluding that set at40-43; Read verified. Production installer remains unchanged.
- Source and plugin commands agent.md are Markdown headers/body files, no Python call graph. Current first line name:sc:agent, first marker5; independently inspected. Proposed new test location tests/commands/test_frontmatter_delimiters.py follows ROOT=Path(__file__).resolve().parents[2] pattern in tests/commands/test_closeout_command.py10 and parity test15.
- Glob five spec-panel variant pattern returned none at planning time; dynamic command guard covers them whenever added. No other file repair authorized.
## Dependents
- _EXCLUDE_FILES is reused by install_commands, list_available_commands and list_installed_commands; existing codegraph node confirms dependent list, native install enumeration Read40-43. Constant/installer not changed, only imported/read by proposed regression.
- Command bytes feed installed commands/sc via installer shutil.copy2 and .claude/commands/sc via Makefile sync-dev131-136. Plugin mirror path independent; preserve full original bytes after prepended marker.
- README excluded from distributable commands; tests/commands/test_routing_plugin_parity.py41-47 checks five named mirror files, not agent. New guard does not broaden plugin schema/parser.
- Makefile verify-sync228-250 compares commands after sync; both make targets are shell-only recipes with no UV dependency installation.
## Pre-check
Schema-min command PASS: workflow-plan/1.2, package/slug/source/filename valid,2phases/2tasks, positive version/priority/date, both acceptance criteria, no checkboxes/numbered lines/template placeholders. Read-only YAML check used verified /opt/uv/tools/superclaude/bin/python via uv --offline --no-project --no-managed-python, no sync/install.
Pre-check:2tasks reviewed;0 unexpected missing paths;1 intentionally new deliverable tests/commands/test_frontmatter_delimiters.py. Existing source/plugin/install_commands/test patterns/HOW-WE-WORK/Makefile paths Read; live issue878 read through explicit fork; five named variants currently absent, handled as conditional dynamic coverage not blockers. No changed Python production symbol;0 discovered dependents omitted from task acceptance: unchanged installer selection, README exclusion, mirror bytes and command sync listed. Related installer tests target tmp_path, not real installation.
Environment negative evidence: system python lacks pytest/yaml/superclaude, pytest not on PATH. Existing installed tool interpreter /opt/uv/tools/superclaude/bin/python imports all3 without installation; exact offline commands chosen. Planning never runs product tests or make sync.
Wave4 nested reflect must inherit no-dependency-install/download/sync restriction; existing tool interpreter only, helper missing deps reported not repaired. Source/product/settings/installed/index/branch and shared diagnostic counter read-only. Coordinator stages .dev/tasks; worker performs no git add.
