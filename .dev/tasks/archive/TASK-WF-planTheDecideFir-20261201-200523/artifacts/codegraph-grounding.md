# Codegraph grounding for TASK-WF-planTheDecideFir-20261201-200523

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed; 4683 files, 67654 nodes)
- checked_at: 2026-12-01T20:06:06Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
- access: mcp (lookup tools listed)
- tokens: none. A codegraph init that began at session start was running at 20:05:23Z; the run waited 36 s for it to end before the one status call (CODEGRAPH.md section 2 step 3).

## Resolved symbols

Rows below were located with codegraph and then Read or Grep-confirmed in the live file.

- `src/superclaude/cli/review/__init__.py`: `review_group` (line 15) and the optional-module loop at lines 19 to 38; a module is imported as `superclaude.cli.review.<name>` and must expose `command`. A missing module is skipped. Registered in `src/superclaude/cli/main.py` line 592 (`main.add_command(review_group, name="review")`).
- `src/superclaude/cli/review/findings_v2.py`: `LENSES = ("spec", "reflect-pre", "reflect-post")` at line 36; its only reader is `check_finding` (line 144) with the message "lens must be spec, reflect-pre or reflect-post" (line 145). No test pins the tuple: `tests/review/test_review_findings_v2.py:325` asserts only the substring "lens must be". This settles spec open item "whether any test pins LENSES" (answer: none does).
- `src/superclaude/cli/review/cluster.py:67`: `PRIMARY_ROLES` maps the three lenses to citation roles; line 133 reads it with `.get(lens, ())`, so a new `decide` lens needs no entry to stay safe.
- `src/superclaude/cli/review/verify_cmd.py`: private `_check(citation, snapshot, root, cache)` at line 42, used only by `command` (line 143) in the same file; codegraph shows no other indexed file depends on the module. Its behaviour is exercised through the CLI by `tests/review/test_review_verify_citations.py`, `tests/review/test_review_fixcheck.py:168` and `tests/review/test_review_safety_cmd.py:33`.
- `src/superclaude/cli/review/panel.py`: `resolve` (line 585), `load_tiers` (line 490), `load_panel` (line 464), `validate_panel` (line 160), `select_env` (line 505); CLI wrapper `src/superclaude/cli/review/panel_cmd.py` `resolve_cmd` (line 64). The engine only picks and records models.
- `src/superclaude/cli/review/data/review-tiers.default.json` (schema `review-tiers/1`, version 1.3.0): lists `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`, `gpt-6.1-sol`, `gpt-6.1-terra`, `gpt-6-luna`, `muse-wonder-1.0`, `muse-ember-1.0`, `glm-5.4` and `qwen4-max`, with `names`, `classes` and environments. All stage-one models of the spec are therefore in repository data now. The `gateway` environment `launch` map is `{}` (no dispatch).
- `src/superclaude/cli/pipeline/process.py`: `ClaudeProcess` (line 72) takes `model`, `prompt`, `output_file`, `error_file`, `timeout_seconds`, `env_vars`, `cwd`; used by `src/superclaude/cli/eval/claude_process.py`, `src/superclaude/cli/reflect/ensemble.py` and `src/superclaude/cli/reflect/runner.py`. This is the Route C launcher.
- `src/superclaude/cli/sweep/` (`commands.py`, `__init__.py` exposing `sweep_group` through `__getattr__`) with `src/superclaude/skills/sc-sweep-protocol/SKILL.md` and `src/superclaude/commands/sweep.md`: the closest command-plus-skill pattern.
- `src/superclaude/cli/reflect/commands.py:6`: exit codes pass 0, halted 10, degraded 11, blocked 2.
- `tests/skills/test_model_alias_policy.py`: model-line rules for agent files (alias, `inherit`, tier id, any `claude-gw-*` picker id; `REFUSED_EFFORTS = {"claude-gw-glm-5.4": {"medium"}}`), every agent file needs a `model:` line, and `claude-gw-` text may appear only under `src/superclaude/agents/`, `src/superclaude/cli/review/data/`, `src/superclaude/skills/sc-issue-protocol/` and `src/superclaude/skills/ccsession-tag/` (so not in Python modules under `src/superclaude/cli/review/decide/`). Python string constants may not be a full native id (`claude-opus-5-5` style).
- `.dev/brainstorms/20261113-orchestrator-tui-alignment/owner-questions/open-decisions.md` is present in this checkout (the spec marked it UNVERIFIED): legend at line 79, Q9 line 91, Q11 line 93, Q17 line 99, Q18 line 100, Q19 line 101.
- Absent: `src/superclaude/cli/review/decide/`, `decide_cmd.py`, `tests/skills/decide/`, `sc-decide-protocol`, `commands/decide.md`, any `decide-*` agent, `decide-roles.json`, and the exemplar and counterexample packs (no copy in git history either).

## Dependents

- `check_finding` (findings_v2.py): callers `parse_block` (findings_v2.py:215), `card_convert._convert` (card_convert.py:179) and tests in `tests/review/test_review_findings_v2.py` and `tests/review/test_review_card_convert.py`. Call sites unconfirmed beyond definition lines (`resolution: def-line`).
- `_check` (verify_cmd.py): one caller, `command` in the same file (line 143, call site read).
- `review_group` module list (`__init__.py` lines 19 to 31): adding `decide_cmd` touches only this tuple; `tests/review/test_review_cli.py` checks only that help lists panel, merge, ledger and telemetry.
- New agent files: `tests/skills/test_model_alias_policy.py` (model line, effort), `tests/unit/test_cli_install.py` (an expected-files listing that names agent files at line 62 and skill files near line 285), `tests/agents/test_codegraph_rosters.py` (a roster of agents that use codegraph tools; relevant only if a Decide agent lists codegraph tools), and `plugins/superclaude/agents/` (copies must mirror the source model line when one exists).

## Pre-check

Checked 2026-12-01 after the plan passed the gate (read-only; the plan was not edited by this step).

- Files the plan names as existing: 28 of 28 found, plus `tests/commands`, `docs/developer-guide` and the make targets `sync-dev`, `verify-sync` and `lint`.
- Files the plan names as new: none of them exists yet (`decide_cmd.py`, `citation_check.py`, the `decide/` package, `decide-roles.json`, the five agent files, the skill folder, `commands/decide.md`, `tests/skills/decide/`).
- Symbols: `LENSES` (findings_v2.py:36), `check_finding` (findings_v2.py), `_check` (verify_cmd.py:42), `PRIMARY_ROLES` (cluster.py:67), `resolve` and `load_tiers` (panel.py:585 and :490), `ClaudeProcess` (process.py:72) all resolve in the live files.
- Correction to the dependents list above: `tests/unit/test_cli_install.py` pins the file table of the historical 4.3.5 wheel, so a new agent or skill needs no row there; the plan only asks that the file keeps passing (Task 20).
- Dependents the plan does not name as tasks, to watch during execution: `src/superclaude/cli/review/card_convert.py` and `tests/review/test_review_card_convert.py` (callers of `check_finding`, covered by the Task 1 criteria through the whole `tests/review` run); `plugins/superclaude/agents/` (no copy is required).
- UNVERIFIED and left to the executor: how a Claude Code agent file expresses "no tools" (Task 18 names the check and a test).
