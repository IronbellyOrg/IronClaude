# Codegraph grounding: TASK-WF-issue1616MoveThe-20261222-174322

## Run state

- index_state: fresh
- checked_at: 2026-12-22T17:43:59Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1616
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1616
- access: mcp (lookup tools listed)
- tokens: none for the check. Markdown, JSON and YAML files are not indexed, so the files this plan changes (skill refs, templates, agents, tests prose) were located with Grep, Glob and Read (the floor); `graph:empty` applies to those lookups.

## Resolved symbols

- `src/superclaude/cli/review/decide/eval/calls.py` and `freeze.py`: outlined with `codegraph_node` (`symbolsOnly`). Rows are leads only. They show an existing, much larger eval framework (freeze manifest, call rows, served-identity statuses). It is tied to the Decide study layout, so this plan reuses its rules (served-identity statuses, INVALID rows, rerun instead of rescoring), not its code.
- `tests/skills/test_issue_protocol.py`: `ISSUE_TEMPLATES` (line 100), `plan_block` (line 971), `test_plan_block_is_identical_in_each_pair_and_across_all_four` (line 985), `PLAN_SECTIONS_SENTENCE` (line 2957). Read before citing.
- `tests/skills/test_turn_end_marker.py`: `EXEMPT` dict, four allowed-files entries at lines 57 to 72. Read before citing.
- `tests/agents/test_agent_frontmatter_policy.py`: `_BODY_SHA256` (line 245), `_OWNER_YES` (line 50). `tests/skills/test_model_alias_policy.py`: `ISSUE_WORKER_PINS` (line 29), `REFUSED_EFFORTS` (line 93).

## Dependents

- Create rule and templates: `refs/create.md:99`; `templates/issue-bug-simple.md:63,80`, `issue-bug-complex.md:93,110`, `issue-feature-simple.md:45,62`, `issue-feature-complex.md:79,96` (Grep, each line read).
- Tests that pin them: `tests/skills/test_turn_end_marker.py:57-72`, `tests/skills/test_issue_protocol.py:985-990` and `:3002-3009` (Status line first, Repo line second).
- Claim: `refs/claim.md` Wave 4 (lines 60 to 95), Wave 5 (111 onward), Wave 8 handoff command (line 180). `templates/launch-prompt.md:14` tells the agent to read `issue-summary.md` first.
- Unnamed in the issue, listed here: `docs/reference/model-aliases.md:43` (Allow-list bullet), `docs/developer-guide/agent-dispositions.md` (historical audit table; not updated), `docs/user-guide/agents.md` (release-time agent counts; not updated), `tests/skills/test_issue_judge_agents.py` (model for the new agent test), `tests/skills/test_issue_estimate_claim_wiring.py` and `tests/skills/test_issue_t1_fallback.py` (claim Wave 4 pins to run after Task 11).
- Not dependents: `plugins/superclaude/agents/` has no `issue-*` copy (the policy test allows a src-only agent, as for `issue-estimator`); `plugins/superclaude/skills/` has no `sc-issue-protocol`.

## Pre-check

- Files named by the tasks exist: yes for every existing path (Glob, Grep and Read this run). New files (`refs/allowed-files.md`, `scripts/issue_allowed_files.py`, `scripts/eval_allowed_files.py`, `agents/issue-allowed-files.md`, two new test files) do not exist yet by design.
- Symbols resolve: `ISSUE_TEMPLATES`, `_BODY_SHA256`, `ISSUE_WORKER_PINS`, `REFUSED_EFFORTS`, `EXEMPT` found.
- Dependents no task names: `docs/user-guide/agents.md` and `docs/developer-guide/agent-dispositions.md` count or list agents; both read as release or audit history, so the plan leaves them. The core issue templates and `test-body.md` carry the same allowed-files wording and are named in Constraints as out of scope.
- UNVERIFIED and left to the tasks: the headless `claude -p --output-format json` field names (Task 5 records missing fields as null), whether the gateway serves each candidate model to the coordinator's user (Task 8 keeps INVALID rows), and whether a `docs/` or install test counts agent files (the full regression gate before the commit runs the whole suite; Task 11 names only the focused tests).
