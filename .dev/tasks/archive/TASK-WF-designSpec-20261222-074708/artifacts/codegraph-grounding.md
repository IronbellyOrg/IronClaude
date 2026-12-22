# Codegraph grounding: TASK-WF-designSpec-20261222-074708

This package replaces `TASK-WF-designSpec-20261222-065747` (regeneration after the first review). The readiness check of this run was made once, for the first package, and is not repeated.

## Run state

- index_state: fresh
- checked_at: 2026-12-22T06:59:39Z (re-confirmed fresh by the reflect run at about 07:05Z: 0 added, 0 modified, 0 removed)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1453
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1453
- access: mcp (the lookup tools are listed; `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` is unset; no init or index running)
- degraded tokens: none

## Resolved symbols

Rows are leads; every file range a task names was Read in the design step of this issue or by the first review.

- `preflight` (function) `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:1823`, signature `(root: str, home: str | None = None, jq: str = "") -> dict`; inner helper `skip` at `:1850`.
- `cmd_preflight` (function) same file `:1944`; `build_parser` `:1958`; `declares_guard` `:1897`.
- `World` (class) `tests/skills/test_issue_estimate_preflight.py:34`; its `run` method `:70` (always passes `--root str(self.root)`); fixture `world` `:93`; `BAD_COPIES` `:150`; `test_preflight_writes_nothing` `:259`; the two guard-hook tests `:241` and `:253`.
- Wiring test helpers `_script` `tests/skills/test_issue_estimate_claim_wiring.py:327`, `_claim` `:342`, `_step_b` `:357`, `_step_d` `:375`, `_apply` `:401`, `_wave` `:45`; end-to-end test `:469`; failure-rule test `:599`.
- Write-verb registry `tests/skills/test_worker_contract.py`: regex `:3245-3248`, check `:3302-3309`, the key of `refs/create.md` line 115 at `:4723-4726`, tests `test_every_write_verb_hit_is_classified` and `test_classification_table_has_no_stale_entries` at `:5244-5253` (found by the first review; Read).

## Dependents

- `preflight` has exactly one caller, `cmd_preflight` (`estimate_lookup.py:1944`, call at `:1945`, call site Read). Impact depth 2 reaches `cmd_preflight` and `build_parser` only.
- No test calls `preflight` in process; every test runs the script as a subprocess through `World.run`.
- The tests that read the changed reference files are `tests/skills/test_issue_estimate_claim_wiring.py`, `tests/skills/test_issue_protocol.py` (7 files in `refs/`, hash pins of claim Wave 5 steps 1, 2, 4 and 5), `tests/skills/test_issue_worker_agents.py` and `tests/skills/test_worker_contract.py` (pins `refs/create.md` line 115 whole; not edited, but it fails if that line changes). The first review also named these readers of `claim.md` or `create.md` that the closing task must run through `make test`: `test_issue_create_kinds.py`, `test_issue_create_question_scenarios.py`, `test_issue_estimate_constants.py`, `test_issue_t1_fallback.py`, `test_issue_orca_worktree.py`, `test_issue_handoff_agreement.py`, `test_issue_judge_agents.py`, `test_turn_end_marker.py`, `tests/issue_pipeline/test_brief.py`, `tests/issue_watch/test_marker_contract.py`, `tests/commands/test_issue_command.py`.

## Pre-check

Run after the Wave 3 gate (read-only; no new readiness check): see the section appended after the gate.
