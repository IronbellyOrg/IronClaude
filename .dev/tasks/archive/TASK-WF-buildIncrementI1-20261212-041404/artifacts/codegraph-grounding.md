# Codegraph grounding: TASK-WF-buildIncrementI1-20261212-041404

## Run state

- index_state: fresh (an `init` was still running at the start; the check waited about 30 s for it to end, then `codegraph_status` reported 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-12T04:14:48Z
- worktree_root / projectPath: the worktree root printed by `git rev-parse --show-toplevel` (not repeated here: no absolute path in the package)
- access: mcp (lookup tools listed)
- tokens: none

## Resolved symbols

The source is a build of a new skill, so most named files do not exist yet (checked with Grep: no `iterplan`, `iteration-plan` or `iteration_plan` outside `.dev/`). Existing files the plan edits or models, confirmed present:

- `src/superclaude/cli/install_hooks.py`: `_FRESHNESS_SCRIPTS` (line 42), used at its `_copy_scripts` loop (line 275).
- `src/superclaude/hooks/scripts/estimate-agent-guard.sh` and `src/superclaude/agents/issue-estimator.md`: the models for the new guard and agent.
- `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`: `preflight` (line 1823), `GUARD_TOOLS` (1883), `GUARD_KEYS` (1885), `GUARD_HOOKS_BLOCK` (1887), `declares_guard` (1897): the model for the worker preflight.
- `src/superclaude/cli/issue_watch/audit.py`: `REASON_TABLE` (line 28); `predicates.py`, `cycle.py`, `launch.py`: watcher constants read as text.
- `src/superclaude/cli/review/` (31 files, among them `ledger.py`, `merge_cmd.py`, `fixcheck.py`): the shared review engine the loop runs on.
- `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`: the not-done note `carryover` reads.

## Dependents

- `_FRESHNESS_SCRIPTS`: `Makefile` target `verify-sync` (lines 346 to 362), `tests/cli/test_verify_sync_hooks.py` (lines 164, 173), `tests/hooks/test_worker_stop_guard_registration.py` (line 52), `tests/cli/test_install_hooks.py` (seeded list, line 108).
- `NEVER_AS_WORKER` (`tests/skills/test_worker_contract.py` line 981; used at lines 1280 and 2049) and the expected bullet text of the same file (lines 85 to 91), against the bullet in `src/superclaude/core/WORKER-CONTRACT.md`.
- `_OTHER_COMMANDS` (`tests/core/test_how_we_work_routing_table.py` line 27, compared at line 289) and `_POST_REFRESH_ADDITIONS` (`tests/recommend/test_routing_refresh.py` line 37, used at line 662), against `src/superclaude/core/HOW-WE-WORK.md` and its byte copy under `plugins/superclaude/skills/sc-recommend/refs/`.
- `_BODY_SHA256` (`tests/agents/test_agent_frontmatter_policy.py` line 245; used at lines 300, 307, 311) and `ISSUE_WORKER_PINS` (`tests/skills/test_model_alias_policy.py` line 29; used at lines 154, 402, 481, 503 and in `tests/skills/test_issue_estimate_agent.py` line 85).
- Edge: these are leads from the graph and Grep; the caller rows were not call-site verified, so tasks name them as dependents, not as callers.

## Pre-check

Gate passed (30 tasks in 8 phases, no checkbox or numbered line, no banned output path). Every repository file a task edits or models exists (checked with test -e). Every symbol a task names resolves: `DEFAULT_TRIGGER_LABEL` (`cycle.py` line 55), `APPROVAL_FIELD_NAME` and `ALLOWED_STATUSES` (`predicates.py` lines 20 and 435), `STAGE_OF_STATUS`, `READY_STATUS` and `PIPELINE_ARGS` (`launch.py` lines 72, 81, 99), `STATUS_WORDS`, `REFUSED_STATUS_WORDS`, `LEVEL_WORDS`, `APPROVAL_FIELD_VALUE` and `BUILTIN_TRIGGER_LABEL` (`issue_prepare.py` lines 36 to 74), `RETIRED_AGENTS` (`install_retired_data.py` line 31), `REASON_TABLE` (`audit.py` line 28). Dependents of the touched symbols that no task names: none found. Not verified by this pre-check: the design's cited line numbers inside `estimate-agent-guard.sh` and `refs/claim.md`, and the exact guard-hook syntax; tasks tell the implementer to re-read them.
