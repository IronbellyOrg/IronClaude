# Codegraph grounding for TASK-WF-design-20261212-054814

## Run state

- index_state: fresh (`codegraph_status` read at 2026-12-12T05:51:10Z: 5566 files, 0 added, 0 modified, 0 removed since the last index)
- checked_at: 2026-12-12T05:51:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-packaging
- projectPath: /home/coder/workspaces/worktrees/IronClaude/release-packaging
- access mode: MCP
- tokens: none. Use of the graph: status only. Every file and symbol the plan names is a Markdown file, a test constant, or a script that does not exist yet, so each one was located with Grep and read with Read (the design's own method), not taken from the graph.

## Resolved symbols

- `NEVER_AS_WORKER` tuple: `tests/skills/test_worker_contract.py:981-993` (11 entries, `/sc:pr-submit` sits before `/sc:sweep`)
- `RULE_PHRASES["never-as-worker"]` sentence: `tests/skills/test_worker_contract.py:86-92` (lines 89-90 hold the pinned list text); a second row `full-submit-exception-never-as-worker` at lines 100-105 uses the same `**Never-as-worker list**` marker
- `_check_never_as_worker`: `tests/skills/test_worker_contract.py:1277-1283` (the list must be one line)
- `test_contract_states_rule`: `tests/skills/test_worker_contract.py:1420`
- `test_never_as_worker_check_fails_when_command_removed` (parametrised over `NEVER_AS_WORKER`): `tests/skills/test_worker_contract.py:2049-2058`
- `test_both_commands_stay_on_the_never_as_worker_list`: `tests/skills/test_worker_contract.py:5715-5722` (closeout and worktrees only)
- write-verb audit: `AUDIT_ROOTS` at `tests/skills/test_worker_contract.py:2825-2829` (skills, commands, agents folders only), `WRITE_VERB_RE` at 2833-2836, `_check_all_classified` at 2890-2897, `WRITE_VERB_CLASSIFICATION` at 2926 (key: repo-relative path, verbs, stripped line; value: category and reason; closeout reason constant at 2904-2907)
- never-as-worker list sentence: `src/superclaude/core/WORKER-CONTRACT.md:24` (line starts `- **Never-as-worker list**:`)
- developer guide mirror: `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:991`
- Other-commands row of closeout: `src/superclaude/core/HOW-WE-WORK.md:297`; markers `<!-- other-commands:v1 -->` and `<!-- /other-commands -->` in the same file (the table closes at about line 309)
- `_OTHER_COMMANDS`: `tests/core/test_how_we_work_routing_table.py:27` (set), asserted equal to the table members at line 289
- `_POST_REFRESH_ADDITIONS`: `tests/recommend/test_routing_refresh.py:37`, asserted at line 662
- command count line: `docs/user-guide/commands.md:11` ("`master` ships 38 commands"); closeout index row at line 107; closeout section at line 391
- flags table pattern: `docs/user-guide/flags.md:251` (closeout flags)
- changelog unreleased section: `CHANGELOG.md:5`
- precedents: `scripts/staging_parity.py` (fixed last line `PARITY_OK` or `PARITY_FAIL`, docstring lines 13-14), `tests/commands/test_closeout_command.py` (test names at lines 48 to 159: frontmatter, options, STOP rules before Activation, line cap, Activation, no Unattended section, no source tree path, boundaries equal to the skill)
- generator-constraint workflow filter: `.github/workflows/contract3-generator-constraint-lint.yml:26-29` selects `**/gates.py`, `**/structural_checkers.py` and `**/*_validator.py` only

## Dependents

- A new name in the never-as-worker list reaches: `WORKER-CONTRACT.md:24`, the developer guide line 991, `NEVER_AS_WORKER`, the `RULE_PHRASES` sentence (must change in the same task as line 24), `_check_never_as_worker`, the parametrised removal test at line 2049 (it iterates the tuple, so the new entry is covered with no new test), and the full-submit exception row (same marker line, not a sentence match).
- A new command file under `src/superclaude/commands/` and a new skill folder under `src/superclaude/skills/` reach: the write-verb audit (only for lines holding `git add`, `git commit`, `git push`, `gh pr`, `gh api`), `make lint-architecture` (name and size checks), the installer (glob, no edit), `tests/skills/test_model_alias_policy.py` (no `model:` key), and the routing tests of the Other-commands table.
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is a byte copy of `src/superclaude/core/HOW-WE-WORK.md` (`tests/commands/test_routing_plugin_parity.py`), so the two change together.

## Pre-check

Run 2026-12-12 with Glob, Grep and Read (no new readiness check). All existing files the 15 tasks name resolve: `tests/merged_pr_log/test_merged_pr_log.py` (importlib loader at its lines 23 to 30), `tests/skills/test_closeout_protocol.py`, `tests/commands/test_closeout_command.py`, `tests/skills/test_model_alias_policy.py`, `tests/commands/test_routing_plugin_parity.py`, `src/superclaude/skills/sc-closeout-protocol/SKILL.md`, `src/superclaude/commands/closeout.md`, `scripts/staging_parity.py`, `scripts/gen_retired_install_data.py`, `src/superclaude/cli/install_retired_data.py` (`SOURCE_TAGS` tuple at line 11), `src/superclaude/__init__.py` (`__version__ = "6.1.0"` at line 8), `docs/developer-guide/release-procedure.md`, `.github/branch-roles.conf` (roles development, staging, release), and the Makefile targets `lint`, `lint-architecture`, `sync-dev`, `verify-sync`. The six new paths (`scripts/release_prep.py`, `tests/release_prep/`, the command, the skill folder and the two test files) do not exist yet, as planned. Dependents of the touched symbols that no task names: `tests/skills/test_worker_contract.py:5715` (`test_both_commands_stay_on_the_never_as_worker_list`) reads the same list line but checks only closeout and worktrees, so it needs no edit; `src/superclaude/core/CLAUDE.md` mirrors the level table only and is not touched. Count: 15 tasks, 0 unresolved paths, 0 unnamed dependents that break.
