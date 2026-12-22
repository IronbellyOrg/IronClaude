# Codegraph grounding for TASK-WF-designSpec-20261217-162800

## Run state

- index_state: fresh
- checked_at: 2026-12-17T16:29:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
- access: mcp (codegraph_status, codegraph_search, codegraph_node, codegraph_callers listed)
- status answer: 5975 files, 83446 nodes, 257258 edges, changes since index 0 added, 0 modified, 0 removed
- tokens: none (graph:empty noted below for one lookup)

## Resolved symbols

| Source names | Resolved at | How |
|---|---|---|
| `ClaudeProcess` | `src/superclaude/cli/pipeline/process.py` line 72 (class; `build_command` line 134, `build_env` line 168) | codegraph_node, then Read of lines 72 to 183 |
| `gateway_alias` | `src/superclaude/skills/ccsession-tag/models.py` line 336 | codegraph_search |
| `packaged_panel`, `sha256_json`, `validate_panel` | `src/superclaude/cli/review/panel.py` lines 430, 579, 160 (the `exactly one slot must be 'fixed'` check is line 246) | codegraph_search, Grep, Read |
| `panel validate` command (`validate_cmd`) | `src/superclaude/cli/review/panel_cmd.py` line 135 | Grep, Read |
| `append_record`, evidence keys | `src/superclaude/cli/review/telemetry.py` lines 433, 122 to 133 | Grep, Read |
| `HomeIsolation` | `src/superclaude/cli/eval/isolation.py` line 363 (`setup` line 443 needs an `EvalConfig`, `env` line 631) | codegraph_search, Grep |
| review group module list | `src/superclaude/cli/review/__init__.py` lines 19 to 38 (eleven `<name>_cmd` modules, missing module skipped) | Read |
| proxy environment variables and served-model log line | `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` lines 53 (GW_PROXY_UPSTREAM), 58 (GW_PROXY_PORT), 90 (GW_PROXY_LOGFILE), 706 (REQUEST alias line), 1071 (RESPONSE served model line) | Grep, Read |
| Decide files named by the source (`decide_cmd.py`, `decide/`, `sc-decide-protocol`, `decide.md`, `review-panel.decide-eval-*.json`) | none exists on `origin/integration` at `fb5cf075a` | codegraph_search and Glob returned nothing; the word `decide` is used only by `src/superclaude/cli/coord_standing/decide.py`, a different command group |

## Dependents

| Touched or reused symbol | Dependents found | Consequence for tasks |
|---|---|---|
| `src/superclaude/cli/review/__init__.py` module tuple (one name added) | `src/superclaude/cli/main.py` lines 606 and 608 import `review_group` and register it as `review`; `tests/review/test_review_cli.py` `test_review_help_lists_the_subcommands` (line 44) checks that `review --help` names panel, merge, ledger and telemetry | Task 1 edits only the tuple; both dependents must keep working |
| `ClaudeProcess` (reused, never edited) | about 40 dependents: `src/superclaude/cli/eval/claude_process.py`, `src/superclaude/cli/reflect/runner.py`, `src/superclaude/cli/reflect/ensemble.py`, `src/superclaude/cli/pipeline/__init__.py`, tests under `tests/pipeline/` and `tests/cli/reflect/` (caller rows are leads; call sites were not all confirmed) | No task edits `process.py`; Task 13 imports it from the LIVE layer only |
| Packaged panel templates in `src/superclaude/cli/review/data/` (four files added) | `src/superclaude/cli/review/panel.py` `packaged_panel` loads by name; tests `tests/review/test_review_panel.py`, `test_review_panel_live7.py`, `test_review_default_template.py`, `test_review_reflect_templates.py`, `test_review_panel_reflect_profile.py`, `test_review_panel_exclusion.py` load named templates; a search of those six files for `glob(`, `iterdir(`, `listdir`, `rglob` found no enumeration of the data folder | Adding four templates should not break them; Task 10 still runs the whole `tests/review` folder |
| `tests/skills/test_model_alias_policy.py` | scans `src/superclaude/commands`, skills and agents for model naming and allows tier text under `src/superclaude/cli/review/data/` | Task 3 keeps command and skill frontmatter alias-only; Task 10's template files may name tier keys |
| `/sc:decide` command and skill (new) | `make verify-sync` compares `src/superclaude/{commands,skills}` with the `.claude/` copies; `plugins/superclaude/commands` holds 23 commands against 44 in `src/superclaude/commands`, so the plugin is a partial mirror and a new command needs no plugin copy; `tests/skills/test_release_testing_baselines.py` counts only the plugin folder | Task 3 runs `make sync-dev` and `make verify-sync` |

## Pre-check

Run after the plan was written (Grep, Glob and Read; no new readiness check). 23 tasks checked.

- Files the tasks name as existing and edited or read: 20 of 20 exist (`src/superclaude/cli/review/__init__.py`, `src/superclaude/cli/main.py`, `tests/review/test_review_cli.py`, `tests/skills/test_model_alias_policy.py`, the proxy, `models.py`, `telemetry.py`, `panel.py`, `panel_cmd.py`, `eval/isolation.py`, `pipeline/process.py`, the issue 409 decision record, the six panel test files, the contract and the requirements).
- Symbols named by tasks that resolve: `REFUSED_EFFORTS` (`tests/skills/test_model_alias_policy.py` line 93), `validate_panel` line 160 and its fixed-slot check line 246, `packaged_panel` line 430, `sha256_json` line 579, `append_record` line 433, `gateway_alias` line 336, `ClaudeProcess` line 72, `HomeIsolation.setup` line 443.
- Files the tasks create do not exist yet (expected): `decide_cmd.py`, `decide/`, the four `review-panel.decide-eval-*.json`, `commands/decide.md`, `skills/sc-decide-protocol/`, `tests/review/decide/`.
- Dependents of touched symbols that no task names: none found beyond those in the Dependents table. UNVERIFIED: whether a doc or test outside `tests/review` and `tests/skills` counts the commands in `src/superclaude/commands`; Task 3 runs `make verify-sync` and the implementer should also run `uv run pytest tests/cli -q` to catch such a count.
