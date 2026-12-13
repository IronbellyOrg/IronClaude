# Codegraph grounding

## Run state

- index_state: not fresh for caller edges (codegraph_status listed "Pending resolution: 216741 references from an interrupted index run"; caller and impact edges may be missing). Token: graph:stale (floor used).
- checked_at: 2026-12-13T02:31Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/launch-role-default
- projectPath: /home/coder/workspaces/worktrees/IronClaude/launch-role-default
- access mode: MCP codegraph_status; all lookups done with Grep and Read (the floor).

## Resolved symbols

- `Config.approval_launch_account_allowed`: src/superclaude/cli/issue_watch/cycle.py:133
- `load_config` default read: cycle.py:326-328; allowed-key list: cycle.py:72; passed into the Config at cycle.py:377
- `approver_policy`: cycle.py:653-677 (passes the key as `launch_by_role`)
- `roster_report` role_opt_in branch: cycle.py:711-712
- `ApproverPolicy.launch_by_role`: src/superclaude/cli/issue_watch/predicates.py:230; `verdict`: predicates.py:282-298; `ApproverSnapshot.static`: predicates.py:261-270
- `approval_of`: predicates.py:350-407 (`approval_before_trigger` at 395-396); `implement_mover`: predicates.py:504-526

## Dependents

- Real builders of `ApproverPolicy` in src: `cycle.approver_policy` (cycle.py:669) and `ApproverSnapshot.static` (predicates.py:269). Callers of `approver_policy`: cycle.py:736, cycle.py:1226, src/superclaude/cli/issue_pipeline/cli.py:686 and :945.
- Implement re-arm: `_Cycle._rearm` (cycle.py:1527-1576) calls `predicates.implement_mover(status_events, cfg.project_id, self.snapshot)`, which calls `verdict`; the advance-marker check runs first (cycle.py:1535-1545).
- Status text only (no refusal wording): claim_status.py:111, issue_pipeline/cli.py:800.
- Tests that pin the old default or the reason `launch_account`: tests/issue_watch/test_cycle.py (1128-1132, 1183-1202, 1483-1493, 1496-1510, 1523-1537), tests/issue_watch/test_cli.py:597-611, tests/issue_pipeline/test_membership_parity.py:94-101, tests/issue_watch/test_predicates.py:1076-1125 (helper default is local and False).
- Docs: docs/designs/issue-watcher-setup.md (130, 171, 201, 255, 1021), docs/designs/issue-watcher.md (147, 162, 997, 1016), docs/designs/issue-watcher-zero-setup-coder-handoff.md (62).

## Pre-check

Files named by the tasks exist and symbols resolve (checked with Grep and Read). One correction made: `_rearm` belongs to `_Cycle`, not `Deps`. Dependents of `verdict` not named by a task: `stage_predicates.evaluate` and `claim_status.claim_status` (covered through the parity table in Task 2). No unnamed production dependent of the three defaults found.
