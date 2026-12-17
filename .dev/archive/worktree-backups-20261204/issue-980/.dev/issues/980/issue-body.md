<!-- /sc:issue bug template (simple). -->

## Bug Summary

Questions and approval prompts in worker terminals without an active Orca Dispatch can remain invisible to the coordinator and owner. Even a question seen on screen can be wrongly treated as already answered rather than relayed.

## Environment (OS, version)

- OS: Linux 6.8.0-151-generic, observed session.
- Version: Not known yet.

## Current Behavior

On 2026-12-01, coordinator COORD-IronClaude (run `run_194a4f5c4a71`) read issue 949's recommendation asking whether to commit the merge after tests, but treated it as covered by the owner's PR grant instead of asking the owner. Tasks typed into terminals after a handoff or an ended Dispatch lack a live Dispatch; inbox and wait see Orca messages, not screen-only asks.

1. #942: a pasted task's plan approval ask failed with `dispatch_inactive`; no retry or `worker_done` followed. The A/B/C decision on a plan with one open finding sat on screen about two hours before the coordinator read it.
2. #949: after repair approval, `worker_done` and escalation failed with no active dispatch; the Dispatch had already settled. The implement refusal `E-MANAGED-REVIEW-FAIL` and three options reached the coordinator only through a screen read.
3. #949 at 05:27: `/sc:pr-submit` stopped at an interactive “Push merge?” selection with Yes, No, type, and chat choices; the coordinator relayed it only after the owner asked about a missed ask.
4. #468: answers sent by `orca orchestration reply` were unread by an idle worker; the coordinator typed the answer into the terminal. An ask also times out after about 590 seconds, and a turn can end with replies unread.
5. #942: grey suggestions, the startup placeholder and typed input all appear as plain `❯ <text>` on a screen read. Suggestions such as “merge the pull request” and “(a) clear the FAIL lines and rebind the hash” must not be mistaken for asks or answers.
6. `worker-start --terminal` returned `start_unknown` for terminal-reuse starts although workers ran; adoption rows remained uncertain and no Dispatch was bound.

Workaround, not a fix: a coordinator-side screen watcher runs as a Monitor for 30 minutes, checks four hard-coded terminals every 60 seconds, and reports previously unseen “My recommendation”, “RECOMMENDED ACTION”, or “Yes:/No:” text. It does not cover interactive selections and never repeats a reported line.

## Expected Behavior

Every real ask from these terminals reaches the coordinator or is seen and relayed by it to the owner, including interactive selections. The coordinator must not answer for the owner by assumption or treat a grey suggestion as an ask or answer. Owner approvals, go decisions and rulings are given in chat or the dashboard; the coordinator continues polling.

## Steps to Reproduce

1. After a handoff or an ended Dispatch, type a new task into an existing worker terminal without an active Dispatch.
2. Have the worker ask for a plan decision using Orca, or stop at a terminal-only interactive selection; observe the inbox and coordinator handling.
3. Separately leave only a grey suggestion at the prompt and check that it is not relayed as a real question.

## Impact Assessment (Severity, Blast Radius)

- Severity: high — owner decisions and worker progress can be blocked for hours, and a coordinator may assume an approval.
- Blast Radius: workers given terminal-typed tasks, their coordinator and the owner; terminal prompts can also be missed.

## Error Messages

```text
dispatch_inactive
no active dispatch
E-MANAGED-REVIEW-FAIL
start_unknown
```

## Codebase Context (from `/sc:analyze`)

- `src/superclaude/core/WORKER-CONTRACT.md:11` defines a worker run by a Task and Dispatch preamble; `:70` WC-14 permits a turn to end after completion, while blocked in ask, on fencing, or for the S6 handoff exception.
- `src/superclaude/core/WORKER-CONTRACT.md:106-117` handles the inbox batch, then schedules a sweep after wakes or timeouts; `:128-130` distinguishes S3 idle, S4 interactive person prompt and S5 open ask. `:138-144` specifies the answer acknowledgement and bounded idle-terminal fallback.
- `src/superclaude/cli/sweep/probes.py:1114-1123` reads Orca worker and task lists and worker-show; `:763-783` reads worker contracts, and `:819-867` reads transcript tails. Classification uses blocked contracts and agent-wait evidence (`src/superclaude/cli/sweep/classify.py:168-186`, `:231`).
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:48-61` launches an agent in a worktree using `orca agent launch`, distinct from the supervised `worker-start` path. The contract reserves an adoption row before `worker-start` and marks an unready start uncertain (`src/superclaude/core/WORKER-CONTRACT.md:303-304`).
- #950's existing issue draft describes a worker-scoped Stop hook and fail-open identity safeguards (`.dev/issues/950/issue-body.md:15-32`); its owner grant names a `cap_reached` row that triggers one probe (`.dev/issues/950/owner-grant.md:2`). The requested `.dev/issues/950/worker-design/` directory was unavailable in this checkout, so its detailed design could not be inspected.
- Quick static pass only: Codegraph index_state=fresh, checked_at=2026-12-01T05:38:18Z; degraded: graph:unlisted (MCP lookup tools unavailable; used Glob, Grep and Read). Auggie unavailable. No live test was run.

## Related Issues

- #950 — worker Stop hook and its proposed `cap_reached` probe.
- #942 — grey autocomplete suggestions mistaken for user text.
- #788 — worker start records, Dispatch binding and uncertain outcomes.
- #793 — coordinator playbook for unsticking workers and answering questions.
- #781 — contact agents as a coordinator question interface.
- #409 — orchestration management dashboard.
- #716 — coordinator release umbrella.
- #770 — watcher-to-coordinator claim and result handoff.
- #772 — watcher stage flow and transitions.
- #468 — orchestration check noise; also the observed unread-reply case.
- #757 — external coordinator sweep and wake on change.
- #791 — worker check-in template and hourly status pass.
- #800 — worker settlement and terminal release or retention.

## Priority

High: other work is blocked — unseen owner decisions have stalled workers for hours, despite the limited screen-watcher workaround.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:brainstorm` with the real paid test suite in its brief, `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Spawn a sub-agent to brainstorm how terminal-only asks reach the coordinator or are relayed to the owner, including the real paid test suite. Compare without choosing in advance: start every worker as an Orca Dispatch; create a Dispatch for each typed task; a coordinator-loop screen watcher for an idle worker plus a recommendation or interactive selection; a worker-side relay file read by the sweep; and #950's `cap_reached` row and sweep read. Inspect the #950 worker design in its actual location when available. Post the completed brainstorm output to this issue.
- Step 2: Plan the selected approach against the worker contract, sweep, issue launch and supervised worker-start paths; implement it and its tests after the appropriate approval, then submit to the named repo and base.
- Assumption: the brainstorm will select and document a measurable delivery time limit before implementation; no design is preselected here.

## Test plan

- Tests to add or change: build a real, paid end-to-end suite with a worker without a Dispatch asking a question, a worker stopped at an interactive selection, and a worker showing only a grey suggestion. Verify the coordinator shows the owner each real ask within the stated time and never presents the suggestion as an ask; include the selected mechanism's focused regression tests.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync` must pass.
- How a reviewer verifies: run the paid suite with real worker and coordinator sessions and inspect timing and owner-visible evidence for all three cases, then run the regression gate. Assumption: the brainstorm specifies the delivery time bound and test setup; live paid runs require the appropriate authorization and resources.

<!-- sc:issue:create template=issue-bug-simple -->
