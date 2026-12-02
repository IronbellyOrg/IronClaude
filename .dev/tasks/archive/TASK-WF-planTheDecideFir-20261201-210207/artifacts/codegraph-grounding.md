# Codegraph grounding for TASK-WF-planTheDecideFir-20261201-210207 (regenerated plan)

## Run state

- index_state: fresh (the one readiness check of this workflow run: `codegraph_status` at 2026-12-01T20:06:06Z, 0 added, 0 modified, 0 removed; the reflect run re-checked at 2026-12-01T20:14:52Z with the same result)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
- access: mcp
- The first-version grounding is kept in the archived package `.dev/tasks/archive/TASK-WF-planTheDecideFir-20261201-200523/artifacts/codegraph-grounding.md`; this file adds only what the review changed.

## Resolved symbols (new or corrected since the first version)

All rows were Read in the live files by the reviewers and the evidence validator of the reflect run (129 of 129 citations re-read).

- `ClaudeProcess` in `src/superclaude/cli/pipeline/process.py` (line 72): `permission_flag` defaults to `--dangerously-skip-permissions` (line 93), `reviewer_profile` defaults to false (line 102), and `build_command` appends the permission flag and `--tools default` only when `reviewer_profile` is false (lines 150 to 154). Task 23 sets `reviewer_profile=True` and an explicit per-role tool list.
- `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`: the only `REQUEST alias=` audit line (line 706) sits in the named `claude-gw-` branch (line 696); tier requests go to `_forward_tier` (line 719) with no REQUEST line. Task 22 defines ATTRIBUTED-WEAK for tier requests.
- `tests/recommend/test_routing_refresh.py`: `_POST_REFRESH_ADDITIONS` (line 37) and the assertion at line 662 (`shipped - _POST_REFRESH_ADDITIONS == active - _POST_REFRESH_REMOVALS`) over `src/superclaude/commands/`. Task 20 adds `decide`.
- `Makefile`: `lint: lint-architecture` (line 48); the check requires a matching command for each skill and the SKILL.md frontmatter keys `name`, `description`, `allowed-tools`. Task 5 no longer creates a file in the skill folder; Task 19 does.
- `src/superclaude/skills/sc-implement-protocol/SKILL.md` (lines 97 and 115): `/sc:implement` runs tasks in document order and ignores `depends-on`; the stop point of Task 3 is therefore stated in the task text and the handoff file, not left to a scheduler.
- `src/superclaude/cli/review/data/review-tiers.default.json`: line 7 lists `glm-5.4` in tier2, so agents on `claude-gw-tier2` carry `effort: low` (Task 18).

## Dependents

- `check_quote` (Task 2, new): one caller today (`verify_cmd._check`); Task 8 is the second, with `strict=True`.
- `tests/recommend/test_routing_refresh.py`: depended on by the new command file `commands/decide.md` (Task 20).

## Pre-check

- Files the plan names as existing were all found by the first-version pre-check; the files this revision adds (`tests/recommend/test_routing_refresh.py`, `Makefile`, `docs/reference/model-aliases.md`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `src/superclaude/skills/ccsession-tag/models.py`) exist in this checkout.
- Files the plan names as new do not exist yet.
- UNVERIFIED and left to the executor with a recorded artifact: the frontmatter form for "no tools" and the `claude -p` effort and empty-tools flags (Tasks 18 and 23).
