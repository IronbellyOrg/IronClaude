# Summary: #891 [FEATURE] Add Implement Status to the trigger and claim pipeline and move issues through the pipeline

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/891
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex is always brainstorm: the work spans watcher, claim, coordinator and completion code, and the multi-step status transitions and the user-directed continuation need design choices first.

## What the issue asks for

Add Implement as a Project Status the issue watcher reacts to. An issue moved to Implement from Backlog, Ready or In Review, and approved, assigned and labelled, should run `/sc:implement` on its existing tasklist. The pipelines (Research, Spec, Plan, Implement, Full, Full + Submit, Worktree) should move the Status step by step and end in In Review. When a user moves a worktree issue out of In Review, the coordinator should instruct the worktree agent to continue. An in-session go-ahead from the user should update the Status to match. Approval, assignment, label safeguards and coordinator-only Project writes stay.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/cli/issue_watch/predicates.py` | `ALLOWED_STATUSES` (line 300) lists the four accepted Statuses |
| `src/superclaude/cli/issue_watch/launch.py` | `PROMPT_PATTERN` (line 33), `STAGE_OF_STATUS` (line 40) and the governed-level gate `GOVERNED_LEVELS_ALLOWED = False` (line 48) |
| `src/superclaude/commands/issue.md` | `--stage` and `--pipeline` flags (lines 43 to 45), only four stages |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | Next-steps rules (line 80) that forbid `/sc:implement`, and the plan boundary (line 82) |
| `src/superclaude/core/WORKER-CONTRACT.md` | Coordinator "Issue pipeline duties" (lines 294 to 303): approval mirroring and completion |
| `src/superclaude/cli/issue_pipeline/complete.py` | `END_STATUS` (line 55) sends every stage straight to In review; `complete()` at line 346 |
| `docs/designs/issue-watcher-status-pipelines.md` | Design of the pipelines; section 9 covers the completion update |
| `tests/issue_watch/test_predicates.py`, `test_launch.py`, `test_cycle.py`, `tests/issue_pipeline/test_complete.py` | Existing regression surfaces to extend |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

## Revision 1 (regenerate after a review of the first plan)

The first plan for this source was reviewed and graded FAIL with ten blocking findings. The new plan must fix each of them, and must not repeat the four medium findings. Each finding was checked against the code by a second reader; line numbers are as read on 2026-11-26.

Blocking findings to fix:

- B1. A re-armed Implement run never launches: `cycle._examine` (`src/superclaude/cli/issue_watch/cycle.py:1009-1010`, also `:972`) calls `_hit(markers, None, approval.approved_at)`, and the first run's own claim marker is newer than `approved_at` (`predicates.marker_in_window`, `predicates.py:339-344`), so the entry returns to `claimed`. The re-arm needs a floor for that check and a test where the first run's marker is present.
- B2. The re-arm names no target state: `record.mark_pending` (`record.py:545-546`) accepts only no entry or `failed`, and a `failed` entry waits out a 10 minute backoff (`cycle.py:997-998`, `record.py:437`). The target state must be named, with a test of two consecutive cycles.
- B3. The re-arm must not let repeated runs exceed the day cap: `record.py:561` overwrites `consumed_at`; `day_cap_count` (`record.py:699-703`) counts `consumed_at` plus `consumed_log`; `reset_entry` (`record.py:706-720`) shows the preserving rule; `DAY_CAP` is `cycle.py:36`.
- B4. The coordinator's own move from In review to Implement must not be taken by the watcher as a person's move and start a second run.
- B5. A re-armed Implement claim on an issue whose worktree already has a launch record launches no agent: `orca_worktree.py:1751-1764` returns `already_launched` before any launch. One owner must be named for Implement on an existing launched worktree.
- B6. At launch level worktree the guard refuses `/sc:implement` for a fresh session (`src/superclaude/hooks/scripts/launch-level-guard.sh:807`, `IMPL:W`); release needs a first-line `/sc:implement` prompt in an already bound session (`:351-354`). The release path must be specified and tested with a real guard session.
- B7. The Plan block of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (line 45) forbids `/sc:implement` for that stage, which contradicts a Full chain that runs Plan and then Implement; the block must be level-aware.
- B8. `result.md` is written last (`launch-prompt.md:54`), so the Implement step of a Full chain cannot find its tasklist through it; an in-chain handoff is needed.
- B9. The tasklist locator must work for an issue that comes from Backlog or Ready, and for a second Implement, not only after a plan stage wrote `result.md`.
- B10. `stage-status` returns `no-plan-reply` when there is no coordinator plan reply (`src/superclaude/cli/issue_pipeline/stage_predicates.py:262-264`, `:276-279`), so it cannot confirm claim-time approval for the coordinator's safeguard read.

Medium findings the new plan must not repeat:

- Two stage changes between coordinator wakes can leave the Status at Spec with the stage file at Implement and no allowed move.
- A second run of one stage under one approval posts no result comment (`complete.py:130-132`, `_marker_present`).
- The Status record of the watcher is not written for issues skipped before the Project read (`cycle.py:999-1021`), and the extra Project read per claimed entry has no stated call budget.
- The store `SCHEMA_VERSION` (`record.py:31`) also versions `dry-run.json` (`record.py:820`, `:856`); the config version at `cycle.py:54` must stay 1; `tests/issue_watch/test_audit.py:217-221` pins the reason count at 60.
