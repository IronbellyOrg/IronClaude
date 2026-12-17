## Feature Summary

A scheduled task that runs outside the coordinator session, with no model in the loop, performs the coordinator's periodic read-only checks, compares them with the last recorded state, and wakes or pings the coordinator session only when something actually changed or a decision is outstanding for the first time.

## Problem Statement

The standing coordinator session keeps a recurring cron prompt that fires every 10 minutes; each firing runs the session's sweep and report pass even when nothing changed, printing "Nothing has changed, and nothing new needs you..." into the channel every tick. This fills the channel with noise and spends model tokens on every tick for zero information. WC-16 makes the coordinator run the sweep itself at most once every 5 minutes on every wake or wait timeout (src/superclaude/core/WORKER-CONTRACT.md:290) and states "Phase 1 adds this duty, not a scheduler", so today there is no scheduler outside the session to suppress the empty ticks.

## User Story

As the project owner, I want the periodic checks to run in a model-free scheduled task that wakes the coordinator session only when there is something to act on, so that the channel stays quiet and tokens are not spent on unchanged ticks.

## Proposed Solution

The goal: move the read-only observation duty (the collection and classification that `superclaude sweep run` already performs read-only, src/superclaude/cli/sweep/commands.py:242-288) into a scheduled task outside the coordinator session. That task compares each run's result with the last persisted state and, only on a real change or a first-time outstanding decision, wakes the coordinator session through an existing wake channel (Orca messages, `orca terminal send` as used at src/superclaude/core/WORKER-CONTRACT.md:136, or a cross-session SendMessage). Constraints:

- The scheduled task must remain read-only in effect apart from its own state file and report output (the sweep package already keeps exactly one writing function, `_publish`, src/superclaude/cli/sweep/commands.py:153-208).
- WC-16's rules stay authoritative: only Orca's stall proofs make a worker stalled; the sweep recommends nothing (src/superclaude/core/WORKER-CONTRACT.md:290).
- The coordinator's wait (`orca orchestration check --wait ... --timeout-ms 300000`, src/superclaude/core/WORKER-CONTRACT.md:102) and its re-arm behaviour must stay compatible with being woken by the outside task.
- The cron entry pattern already exists in the issue watcher (`src/superclaude/cli/issue_watch/dispatch.py`, one cron entry running a sweep with absolute paths) and can be the model for a cron-driven coordinator wake path.

The concrete design (scheduler choice, state comparison format, wake channel, and the WC-16 wording change) is to be produced by a `/sc:brainstorm --depth deep` session; this issue does not fix it.

## Acceptance Criteria

- [ ] With no changes between two consecutive scheduled checks, the coordinator session produces no per-tick report output (no "Nothing has changed..." message) and no model tokens are spent on the tick.
- [ ] When a real change occurs (worker result, new message, first-time outstanding decision), the outside task wakes the coordinator session and the coordinator handles it under the existing WC-6/WC-16 rules.
- [ ] The scheduled task itself performs only read-only checks apart from its own state and report files.
- [ ] WC-16 and "Liveness supervision" in src/superclaude/core/WORKER-CONTRACT.md are updated to describe the new division of duty.

## Out of Scope

- Changing what the sweep classifies or probes (the sweep package's read model stays as is).
- Removing the coordinator's in-session re-arm of its Orca wait (src/superclaude/core/WORKER-CONTRACT.md:290, "When a wait on Orca expires, the coordinator re-arms it").
- The issue watcher's own cron loop (separate feature, #450).

## Components Affected (from `/sc:analyze`)

- src/superclaude/core/WORKER-CONTRACT.md:96-108 ("Liveness supervision", the `--wait` call) and :288-290 (WC-16, coordinator loop, "Phase 1 adds this duty, not a scheduler").
- src/superclaude/cli/sweep/ (commands.py, probes.py, classify.py, models.py, report.py): the existing read-only sweep the scheduled task would reuse.
- src/superclaude/cli/issue_watch/dispatch.py:1-10,451 — existing cron-entry pattern (one cron entry, absolute paths, flock skip of overlapping ticks) to model the outside scheduler.
- src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:890 — existing CronCreate allowlist entry (a wake-up scheduling tool reference already allowlisted there).

## Related Issues/PRs

- #716 (coordinator follow-ups from the 655 gap list — same coordinator loop area)
- #717 (issue watcher follow-ups; separate scheduled component)
- #755 (coordinator created multiple Orca Runs; same coordinator scheduling area)
- #751 (issue watcher retry; same watcher/cron family)
- #450 (issue watcher cron roll-out; the cron pattern this feature would reuse)
- #706 (observer follow-ups: sweep source and scale tests)
- #725 (coordinator asks peer coordinator before a human; coordinator loop behaviour)

## Priority

Medium: degraded behaviour with a workaround (the coordinator still runs and the owner can read the channel past the noise) plus a planned feature (the outside scheduler WC-16 explicitly does not add yet); the trigger is the every-10-minute empty report the description names.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: master.

Commands, in order: /sc:brainstorm --depth deep (in a separate session, to propose the ideal design), then /sc:design or /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3.

Steps, in order:

- Step 1: Run `/sc:brainstorm --depth deep` in a separate session over this issue to choose the design: scheduler (cron entry vs CronCreate), state-comparison format, and the wake channel (Orca message, `orca terminal send`, cross-session SendMessage). Inputs: src/superclaude/core/WORKER-CONTRACT.md (WC-16, "Liveness supervision"), src/superclaude/cli/sweep/, src/superclaude/cli/issue_watch/dispatch.py.
- Step 2: Capture the chosen design as a spec/plan with `/sc:design` or `/sc:workflow` (the follow-on command the brainstorm handoff names), including the WC-16 wording change.
- Step 3: `/sc:implement` the plan: the outside scheduled check (state file, compare, wake call), the WC-16/"Liveness supervision" contract update in src/superclaude/core/WORKER-CONTRACT.md, and tests alongside tests/sweep/.
- Step 4: `/sc:pr-submit --monitor 3` to open the PR against master on IronbellyOrg/IronClaude.

## Test plan

Assumptions stated in the section: the outside task reuses the sweep package's collectors (src/superclaude/cli/sweep/probes.py) rather than adding new probes, and its state file lives under `.dev/` like the sweep reports (src/superclaude/cli/sweep/commands.py:101-103).

- Tests to add or change: extend tests/sweep/ (pattern of tests/sweep/test_readonly.py and test_cli_contract.py) with tests for (1) an unchanged second observation produces no wake and no coordinator-facing output, (2) a changed observation or first-time outstanding decision produces exactly one wake call, (3) the scheduled task's writes are confined to its state file and `.dev/` report output.
- Regression gate: `uv run pytest tests/sweep/` then the full `make test`, `make lint`, and `make verify-sync` (WORKER-CONTRACT.md is a synced core file).
- How a reviewer verifies: run `uv run pytest tests/sweep/ -v` and confirm the new tests pass; `make verify-sync` passes after the WORKER-CONTRACT.md edit; manually create the cron entry in a scratch checkout, let two ticks pass with no changes, and confirm the coordinator channel stays silent, then change a watched input and confirm one wake.

<!-- sc:issue:create template=issue-feature-simple -->
