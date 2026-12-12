# Codegraph grounding: TASK-WF-buildIncrementI1-20261212-050455 (regeneration of the first plan)

## Run state

- index_state: fresh (readiness check of the first plan of this run, `codegraph_status` at 2026-12-12T04:14:48Z, 0 added, 0 modified, 0 removed; the check is made once per run and is not repeated for the regeneration, as the protocol says)
- checked_at: 2026-12-12T04:14:48Z
- worktree_root / projectPath: the worktree root of this checkout (no absolute path kept in the package)
- access: mcp
- tokens: none
- Re-check note: since that check the run wrote files under `.dev/` only (plans, reflect output, regeneration source); no source file was changed, so the index rows below are still leads about unchanged code.

## Resolved symbols

Same existing files and symbols as the first plan (`_FRESHNESS_SCRIPTS` in `src/superclaude/cli/install_hooks.py` line 42; `preflight`, `declares_guard` in `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py` line 28; `ALLOWED_STATUSES` in `src/superclaude/cli/issue_watch/predicates.py` line 435; `READY_STATUS`, `STAGE_OF_STATUS`, `PIPELINE_ARGS` in `src/superclaude/cli/issue_watch/launch.py`; the review engine in `src/superclaude/cli/review/`). New in this revision, read from the engine code: `merge_cmd.py` lines 43 to 49 (`--report` required), 64 to 70 (cap used when round 1 creates the ledger), 101 to 108 (the ledger is created only by `merge` at round 1); `ledger_cmd.py` lines 36, 74, 94, 112 (revise, defer, verdict, capture only).

## Dependents

Unchanged from the first plan: `_FRESHNESS_SCRIPTS` (Makefile `verify-sync` target, `tests/cli/test_verify_sync_hooks.py`, `tests/hooks/test_worker_stop_guard_registration.py`, `tests/cli/test_install_hooks.py`); `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py`; `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py`; `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py`; `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py`; `ISSUE_WORKER_PINS` in `tests/skills/test_model_alias_policy.py`. These are leads from the graph and Grep, not call-site verified, so tasks name them as dependents.

## Pre-check

Gate passed (30 tasks in 8 phases, no checkbox or numbered line, no banned output path, every `Depends on:` names only lower tasks). Every existing repository file and symbol the tasks edit or model was confirmed present in the first plan's pre-check and nothing under `src/` or `tests/` has changed since (the run wrote only under `.dev/`). The new engine citations (`merge_cmd.py` lines 43 to 49, 64 to 70, 101 to 108; `ledger_cmd.py` lines 36 to 112) were read by two reviewers and an advocate in the first review and match. Dependents of the touched symbols that no task names: none found. Not verified by this pre-check: the design's cited line numbers inside `estimate-agent-guard.sh` and `refs/claim.md`; tasks tell the implementer to re-read them.
