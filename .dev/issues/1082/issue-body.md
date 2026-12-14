<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Change the coordinator so guarded workers can request a separate Claude process or headless session without starting it themselves. The coordinator starts it in the worktree and the worker monitors it.

## Problem Statement

A launch-level guard blocks workers from starting or messaging other sessions. In the issue 1007 G-Q1 live comparison, no runs started (0 of 42) after the guard refused the first headless Claude launch. The incident record quotes: "Launch-level guard: this session was started by /sc:issue --claim at level full --submit. Blocked: starting or messaging another agent or session (claude, ccsession, orca, SendMessage, /sc:issue, a remote subagent, a workflow, a remote trigger)". See the [result file in the branch of open PR #1073](https://github.com/IronbellyOrg/IronClaude/blob/refs/pull/1073/head/.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md); this is not a merged fact. The record also identifies a separate pinned-model availability problem, so delegation alone does not establish that the comparison can pass.

## User Story

As a guarded worker, I want my coordinator to start a needed separate session in the worktree, so that I can monitor its output and react without bypassing the guard.

## Proposed Solution

Determine the right coordinator-stack location for the change. Define a runtime request and handoff, and make generated tasklists tell implementing workers to request the launch directly from their coordinator, wait for confirmation and monitoring information, then monitor and react.

## Acceptance Criteria

- [ ] Determine with evidence where the change belongs among the worker contract, guard hook, coordinator skill and Orca helper, and record the decision.
- [ ] Fan out parallel agents, one per skill or command, to identify whether each starts a Claude process or headless agent and evaluate changes needed for each that does. Include the candidates listed below and any others the survey finds.
- [ ] (Feasibility confirmed 2026-12-02, see Fix approach step 4.) When a worker has a task or receives instructions to start a separate Claude process and the session guard blocks it, the worker asks its coordinator to start a new terminal or session in the worktree for that action. The coordinator starts it and instructs the original blocked worker to monitor the session and its output and react accordingly.
- [ ] When a generated tasklist would instruct an implementing agent to start a separate Claude process, it instead directs the agent to request this directly from its coordinator. The coordinator confirms the start and supplies the information needed to monitor it; the worker then sets up a monitor and reacts accordingly.
- [ ] The guard stays unchanged and workers do not start the process themselves.

## Out of Scope

No change that lets a worker start the process itself or weakens the guard. The guard stays as it is; the coordinator starts the process, not the worker.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/core/WORKER-CONTRACT.md`: coordinator questions, acknowledgements and worker fan-out boundaries.
- `src/superclaude/hooks/scripts/launch-level-guard.sh`: existing enforcement, to inspect but not change.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: existing worktree and agent launch helper.
- `src/superclaude/skills/sc-workflow-protocol/SKILL.md`: tasklist generation.
- Survey candidates, not a claim that every candidate launches a separate process: `/sc:implement` (`src/superclaude/skills/sc-implement-protocol/SKILL.md`), `/sc:reflect` (`src/superclaude/skills/sc-reflect-protocol/SKILL.md`), cli-eval (`src/superclaude/commands/cli-eval.md`), and pipeline execution (`src/superclaude/cli/pipeline/executor.py`). Inspect associated launchers in `src/superclaude/cli/reflect/runner.py` and `src/superclaude/cli/eval/claude_process.py`.
- Quick static pass used Grep and Read; Auggie and codegraph MCP lookup tools were unavailable. Codegraph: index_state=fresh, checked_at=2026-12-02T15:08:29Z; access=cli, degraded: graph:unlisted. The graph was not used for lookups.

## Related Issues/PRs

- [#394](https://github.com/IronbellyOrg/IronClaude/issues/394): established the launch-level guard; not a duplicate.
- [#950](https://github.com/IronbellyOrg/IronClaude/issues/950): worker-to-coordinator communication and guard coexistence; not a duplicate.
- [#949](https://github.com/IronbellyOrg/IronClaude/issues/949): coordinator ownership of worktree agents; not a duplicate.
- [#733](https://github.com/IronbellyOrg/IronClaude/issues/733): unattended implement workers; not a duplicate.
- [#1007](https://github.com/IronbellyOrg/IronClaude/issues/1007): live quality comparison blocked by the session launch guard as recorded in PR #1073; not a duplicate.
- [#1077](https://github.com/IronbellyOrg/IronClaude/issues/1077): unattended implement launch at pipeline level none; not a duplicate.

## Priority

High: Other work is blocked, specifically issue 1007's G-Q1 live comparison could not start its headless runs.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: `integration`.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: In the workflow, fan out parallel agents, one per candidate skill or command, including `/sc:implement`, `/sc:reflect`, cli-eval and pipeline execution. Survey additional commands and skills and follow their calls into `src/superclaude/cli/eval/`, `src/superclaude/cli/reflect/` and `src/superclaude/cli/pipeline/`; record whether each spawns Claude or a headless agent and evaluate the changes needed for each confirmed case.
- Step 2: Compare `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/hooks/scripts/launch-level-guard.sh`, the relevant coordinator skills and `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`. Decide and document with evidence where the coordinator change belongs. Keep the guard unchanged.
- Step 3: Implement the blocked-worker request, coordinator launch and confirmation, and original-worker monitoring handoff in the selected coordinator components. Update confirmed affected skills and commands as the survey requires.
- Step 4: Update `src/superclaude/skills/sc-workflow-protocol/` so generated tasklists contain the direct coordinator request, start confirmation and monitoring handoff. Confirmed on 2026-12-02 (no longer an assumption): existing coordinator messaging carries the launch and monitoring information. The coordinator of this repository started a terminal in the worktree of issue 1007 with `orca terminal create --worktree path:<worktree> --command <script>`, then typed the handoff into the guarded worker's terminal with `orca terminal send`: the new terminal's handle, the status file path, the start command, what the worker may do and when to report. The guarded worker then read the probe log with Read, tailed it with the Monitor tool, and read the other terminal with `orca terminal read`; none of these was blocked by the launch-level guard (the worker's own report, 2026-12-02 15:23 UTC). The remaining work is to make this a written rule in the worker contract, the coordinator skill and the tasklist template, not to find out whether it works.
- Step 5: Add focused tests, run the regression gate, and submit for review without merging.

## Test plan

- Tests to add or change: extend `tests/skills/test_worker_contract.py` for request, confirmation and monitor instructions; extend `tests/hooks/test_launch_level_guard_worker.py` to confirm the worker remains blocked; add tasklist-generation and affected command tests for the handoff. Assumption: existing test fixtures can simulate coordinator and worker messages without launching live sessions.
- Regression gate: run `make sync-dev`, `make verify-sync`, `make lint`, and the full suite with `uv run pytest`.
- How a reviewer verifies: inspect the survey and placement decision, run the focused tests and regression gate, and check a representative generated tasklist and a simulated blocked launch for the coordinator request, start confirmation, monitoring details, worker reaction and unchanged guard behavior.

<!-- sc:issue:create template=issue-feature-simple -->
