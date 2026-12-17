# Summary: #468 orchestration check spam

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/468
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — complex, spans the Orca producer, the worker contract and a decision ledger, and the producer is not yet identified; hands off to `/sc:design`

## What the issue asks for

Routine orchestration check notifications (heartbeat-driven "You have 1 orchestration message") should drop to at most half the current frequency, with a recorded baseline. Heartbeat-only and repeated deliveries should be coalesced without losing acknowledgments, while real questions, decisions, failures and completions stay prompt. An outstanding-decision ledger should show only unanswered user questions and clear them only on a real user answer. Routine checks should stop printing DONE/NEXT tables and empty-decision notices. Regression tests should cover batching, FIFO ack/replay, timeouts and decision delivery.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md` | Holds the coordinator wait command (line 108), the `--types`/FIFO delivery rule (line 110) and the sweep cadence (line 117); the only in-repo cadence control |
| Orca CLI `orca orchestration check` | External producer of the notification text; not in this repo; ownership unverified |
| `orca skills get orchestration` guide | Version-matched orchestration guidance; not present under `~/.claude/skills` on this host |
| Dashboard question store and collector tests | Reuse candidate for the ledger per the 2026-11-24 comment; not found by name under `src/superclaude` |
| Issues #431 (closed), #339, #409, #423 | Related liveness, orchestrator-feature and dashboard work |
| PRs #434, #933 | Added liveness rules and later edited the same contract; neither addresses notification noise |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/468/analysis/analyze-WORKER-CONTRACT.md`
- Accuracy check: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/468/accuracy-check.md`
