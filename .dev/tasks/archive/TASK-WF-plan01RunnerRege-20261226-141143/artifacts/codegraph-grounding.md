# Codegraph grounding: TASK-WF-plan01RunnerRege-20261226-141143

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-26T14:12:29Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1667
- access mode: MCP (`codegraph_status`), one check for this run (the regeneration of the plan)
- tokens: none for the readiness check. The lookups below were done with Grep and Read (the floor), because every symbol is a definition line already located for the first plan; no graph row is used as a citation.

## Resolved symbols

Every row was confirmed by Grep for the definition line on 2026-12-26 and, where a body is relied on, by reading it.

| Symbol | File and line | Read |
|---|---|---|
| `ClaudeProcess` | `src/superclaude/cli/pipeline/process.py:72` | lines 72 to 200 |
| `ClaudeProcess.build_command` | `src/superclaude/cli/pipeline/process.py:134` | adds `--no-session-persistence` at line 152 |
| `ClaudeProcess.build_env` | `src/superclaude/cli/pipeline/process.py:168` | starts from `os.environ.copy()` at line 178 |
| `GATEWAY_ENV_NAMES` | `src/superclaude/cli/review/decide/eval/runner_env.py:55` | lines 55 to 59: `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_API_KEY`, `ANTHROPIC_CUSTOM_HEADERS` |
| `ISOLATION_ARGS` | `src/superclaude/cli/review/decide/eval/runner_env.py:66` | definition line |
| `sha256_file`, `write_json_atomic`, `redact` | `runner_env.py:155`, `:175`, `:210` | definition lines; body of `redact` first lines |
| `settings_file`, `read_settings_env`, `resolve_upstream` | `runner_env.py:232`, `:237`, `:248` | bodies read |
| `gateway_credentials` | `runner_env.py:319` | body read (lines 319 to 323): returns only the names the parent environment lacks; the plan does not use it |
| `build_call_env` | `runner_env.py:329` | body read (lines 329 to 363): writes `settings.json` with only the proxy address; puts the `gateway` mapping into the environment |
| `open_proxy`, `start`, `stop` | `src/superclaude/cli/review/decide/eval/proxy.py:192`, `:252`, `:270` | bodies read: `open_proxy` does not register the slot, `start` does, `stop` raises for a slot that is not registered |
| the removal of `allowed-tools:` lines | `src/superclaude/cli/review/decide/eval/decide_arm.py:259` | lines 252 to 262 read |
| the interpreter folder on `PATH` | `decide_arm.py:279` | lines 276 to 281 read |
| the settings shape (`permissions` allow and deny) | `decide_arm.py:286` | lines 283 to 303 read |
| `_persisting`, `_launch` | `decide_arm.py:334`, `:349` | lines 334 to 380 read |
| the review contract (`stoprule:` mapping with `revised_copy`) | `src/superclaude/commands/spec-panel-stoprule.md:466` | line read |
| the saved copy `<report-dir>/spec/<file name>` | `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:63` | line read |
| the review's blocking rules | `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md` | lines 1 to 14 read |
| the `superclaude` entry point | `pyproject.toml:66` | `superclaude = "superclaude.cli.main:main"`; there is no `src/superclaude/__main__.py` |

Files that do not exist yet (all new): everything under `.dev/eval-workspaces/exp-autonomy-suite/`.

## Dependents

The plan changes no existing symbol, so no caller or dependent of existing code needs an update. The new code imports the symbols above and must keep working against them as they are at commit c57711dc0. `pyproject.toml:103` sets `testpaths = ["tests"]`, so `make test` does not collect the suite's own tests; they are run by path.

## Pre-check

Checked with Grep and Read (no new readiness check).

- Existing files the tasks name: `src/superclaude/cli/pipeline/process.py`, `src/superclaude/cli/review/decide/eval/runner_env.py`, `proxy.py`, `decide_arm.py`, `src/superclaude/commands/spec-panel-stoprule.md`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, `refs/rubric.md` of that skill, `pyproject.toml`: all exist.
- Existing symbols and lines the tasks name: 21 of 21 resolve at the cited lines (table above).
- New files the tasks create: all under `.dev/eval-workspaces/exp-autonomy-suite/`, none exists yet.
- Dependents of touched symbols that no task names: none, because no existing symbol is changed.
- Not checked, because this session may not start the program: that `claude` accepts `--strict-mcp-config` and `--max-budget-usd` (used nowhere else in this repository), and that the last record of a real session's output stream carries `total_cost_usd`, `num_turns` and `permission_denials`. Task 9 hands both to the coordinator's first run.

Simple plan: no (from `remediate.py complexity`).
