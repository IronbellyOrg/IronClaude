# Codegraph grounding: TASK-WF-issue1616MoveThe-20261222-184439

Regenerated plan (route regenerate) of TASK-WF-issue1616MoveThe-20261222-174322; the readiness check of that run is reused, not repeated.

## Run state

- index_state: fresh
- checked_at: 2026-12-22T17:43:59Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1616
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1616
- access: mcp (lookup tools listed)
- tokens: none for the check. Markdown, JSON and YAML files are not indexed, so the files this plan changes (skill refs, templates, agents, test prose) were located with Grep, Glob and Read (the floor); `graph:empty` applies to those lookups.

## Resolved symbols

- `src/superclaude/cli/review/decide/eval/calls.py` and `freeze.py`: outlined with `codegraph_node` (`symbolsOnly`). Rows are leads only. They show an existing, much larger eval framework; this plan reuses its rules (served-identity statuses, INVALID rows, rerun instead of rescoring), not its code.
- `tests/skills/test_issue_protocol.py`: `SPAWN_RULE` (line 41), `ISSUE_TEMPLATES` (line 100), `test_every_named_path_exists_and_every_file_is_named` (line 150), `test_spawn_rule_text_present` (line 163), `test_all_five_refs_exist` (line 227), `test_st5_orca_script_is_named_in_the_files_table_and_exists` (line 250, assertion at 254), `test_st5_launch_prompt_template_is_in_the_files_table_and_exists` (line 294, assertion at 298), `plan_block` (line 971), `test_plan_block_is_identical_in_each_pair_and_across_all_four` (line 985). Read before citing.
- `tests/skills/test_turn_end_marker.py`: `EXEMPT` dict, four allowed-files entries at lines 57 to 72.
- `tests/agents/test_agent_frontmatter_policy.py`: `_BODY_SHA256` (line 245). `tests/skills/test_model_alias_policy.py`: `ISSUE_WORKER_PINS` (line 29), `REFUSED_EFFORTS` (line 93), `_gateway_id_allowed` (a native Claude id fails).
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`: `LOGFILE` (lines 90 to 94), the `REQUEST alias=` audit line (lines 696 and 706, only for ids starting `claude-gw-`).

## Dependents

- Create rule and templates: `refs/create.md:99`; `templates/issue-bug-simple.md:63,80`, `issue-bug-complex.md:93,110`, `issue-feature-simple.md:45,62`, `issue-feature-complex.md:79,96`.
- Tests that pin them: `tests/skills/test_turn_end_marker.py:57-72`, `tests/skills/test_issue_protocol.py:985-990` and `:3002-3009`.
- Claim: `refs/claim.md` Wave 4 (lines 60 to 95), Wave 5 (111 onward), Wave 8 handoff command (line 180). `templates/launch-prompt.md:14` tells the agent to read `issue-summary.md` first.
- Skill index and rules: `SKILL.md` files table (lines 28 to 61), workers table (72 to 77), general worker rules (79 to 85), Wave 4 line (106); `refs/tiers.md` table (11 to 16) and pin-test paragraph (63).
- Pin and policy docs: `docs/reference/model-aliases.md:43` (Allow-list bullet), `pyproject.toml:180-189` (frozen scorers excluded from ruff format), `.pre-commit-config.yaml` (formatter hooks near line 129).
- Not dependents: `plugins/superclaude/agents/` has no `issue-*` copy; `plugins/superclaude/skills/` has no `sc-issue-protocol`.

## Pre-check

- Files named by the tasks exist: yes for every existing path. New files (`refs/allowed-files.md`, `scripts/issue_allowed_files.py`, `scripts/eval_allowed_files.py`, `agents/issue-allowed-files.md`, `tests/skills/test_issue_allowed_files.py`, `tests/skills/test_allowed_files_eval.py`, `tests/skills/test_issue_allowed_files_agent.py`) do not exist yet by design.
- Symbols resolve: `SPAWN_RULE`, `ISSUE_TEMPLATES`, `_BODY_SHA256`, `ISSUE_WORKER_PINS`, `REFUSED_EFFORTS`, `EXEMPT`, `LOGFILE` found.
- Dependents no task names: `docs/user-guide/agents.md` and `docs/developer-guide/agent-dispositions.md` (release and audit history, left alone). The core issue templates and `test-body.md` are named in Constraints as out of scope.
- UNVERIFIED and left to Task 6 (the probe): the headless `claude -p --output-format json` field names, the tool-limiting flag, whether `claude -p` reaches the proxy, and how many proxy lines one tool-using call writes; also whether the gold request through `claude-gw-tier1a` is served by Opus.
