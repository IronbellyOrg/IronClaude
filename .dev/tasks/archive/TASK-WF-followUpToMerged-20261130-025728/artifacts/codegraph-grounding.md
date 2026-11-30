# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed; latest file indexed 2026-11-30T02:56:29Z)
- access: mcp
- checked_at: 2026-11-30T02:57:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891
- tokens: none

## Resolved symbols

- src/superclaude/cli/issue_watch/github.py: APPROVAL_EVENTS_QUERY (line 132), argv_approval_events (350), approval_events (1136), _graphql_read (750), _field_event (888), reread (1165)
- src/superclaude/cli/issue_watch/cycle.py: Watcher._rearm (1022), Watcher._hit (912), Watcher._reclaim, Watcher._examine, Watcher._val (877), self.approvers
- src/superclaude/cli/issue_watch/predicates.py: LabelEvent, marker_time, marker_in_window (360), advance_marker_newer
- src/superclaude/cli/issue_watch/audit.py: REASON_TABLE (implement_coordinator_move at line 88)
- tests/issue_watch/conftest.py: GhWorld.issue (608), _approval_reply (861), _advance_reply (910), the `approval_events` script registration (761)
- GraphQL type ProjectV2ItemStatusChangedEvent checked live by introspection and on issue 891: fields actor, createdAt, previousStatus, project, status, wasAutomated; a person's move has a User actor with databaseId, a project automation move has a Bot actor

## Dependents

- `_graphql_read`: callers project_items, approval_events, edits (all in github.py); the new status_events reader is a fourth caller
- `_rearm`: one caller, `_examine` (cycle.py:1068)
- `_hit`: callers `_examine` and `_reclaim`; only the `rearmed_at` comparison changes, `_reclaim` passes no `rearmed_at`
- `argv_approval_events` appears in tests/issue_watch/test_github.py (303, 337, 1672, 1745), test_security_invariants.py (86, 760, 948), test_cycle.py (2415), test_cli_e2e.py (270, 276), test_stage_status.py (561) and conftest.py (761); the new query joins the security-invariants lists and the test_github argv table, and the trace map of test_cycle.py
- `implement_coordinator_move` appears in audit.py:88, test_audit.py (87, 155), test_cycle.py and the design note line 180

## Pre-check

Filled after Wave 3 passed: every file named in Tasks 1 to 6 exists; every symbol resolves (list above); the dependents of `_graphql_read`, `_rearm` and `_hit` are named in the tasks. Not named by a task, to confirm in review: tests/issue_pipeline/test_stage_status.py (561) lists `argv_approval_events` for the stage-status read only and is untouched because `stage-status` and `claim-status` do not read Status events.
