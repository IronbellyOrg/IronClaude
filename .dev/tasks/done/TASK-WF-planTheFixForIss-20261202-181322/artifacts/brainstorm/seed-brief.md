---
topic: "Issue 980: how to build the four fixed owner decisions so every worker-terminal ask reaches the coordinator or the owner"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-02T19:40:00Z
---

# Seed Brief: issue-980-terminal-asks

## Problem Statement

A real question or approval prompt in a worker terminal that has no active Orca Dispatch can stay unseen by the coordinator and the owner, and a seen ask can be wrongly treated as answered. Four owner decisions of 2026-12-02 are fixed: (1) both channels, push where a Dispatch is bound plus polling every open session, one id per ask; (2) a marker line `DECISION NEEDED:` in the worker contract and launch prompt, pinned by a test; (3) asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; (4) a safety net that does not depend on one session's memory. The brainstorm compares only how to build them and settles five things.

## Known Context

- Source of the four decisions and the fix approach: ./source.md of the package; analysis: .dev/issues/980/analysis/analyze-sweep.md.
- The sweep (`src/superclaude/cli/sweep/`) is read-only; `ALLOWED_ORCA` in probes.py gets no new verb; `tests/sweep/test_probes_allowlist.py` and `test_readonly.py` must stay green.
- Evidence read from real data (see ./enrichment/transcript-evidence.md): a pending AskUserQuestion is the last `type: assistant` record with a `tool_use` named AskUserQuestion and no `type: user` record holding a `tool_result` with its `tool_use_id`; `api-request-blob` records carry copies and must be ignored; the answer record can come 94 minutes later. `draft` is never set on 12 of 12 live Claude terminal reads; prompt text (grey suggestion, placeholder, typed input) shows inline as `❯ <text>`, so the screen can never trigger an ask. Transcripts carry `message.model` and `usage` per assistant record and `cost-state` records with `totalCostUSD`.
- `orca automations create --name --trigger <cron|preset> --prompt --provider --workspace --precheck <command> --reuse-session|--fresh-session` exists (Orca-owned recurring job, survives any one session; `orca automations list` is empty today). `CronCreate` in Claude Code is session-only and dies with the session, so it cannot be the safety net. The contract's current pass is "after every wake or timeout, at most once every 5 minutes" and has no scheduler (WORKER-CONTRACT.md near line 324).
- PR 968 lets the coordinator start the governed work agent with `worker-start`, so a claimed session can have a Dispatch. `worker-stop-guard.sh` is log-only; S13 reads a `cap_reached` row as a hint; the issue 950 design is not on integration.
- Contract edits need the owner's go (recorded in chat).

## Constraints

- The four decisions are not re-opened.
- Sweep stays read-only; no new Orca verb in `ALLOWED_ORCA`.
- Edit only `src/superclaude/` and `tests/`; installed primitives never name a `src/superclaude/...` path.
- Paid suite: no Opus model, cap 25 USD, at most 600 calls including at most 2 retries; flipping defaults is out of scope.
- No screen read may be a trigger (grey suggestion, placeholder and typed input look like asks).

## Success Criteria

- One decision record names: the mechanism and ask id format; the delivery limit per channel; the pending-selection detection; the re-arming job and the command that creates it; the paid suite cases, budget and stop rule; each tied to one of the four decisions.
- Every build option listed in the topic is compared with one reason it is chosen or rejected.
- The record states which UNVERIFIED items are settled and where the evidence is.

## Open Questions

- Ask id format that is the same on the Dispatch channel and on the polling channel (the Dispatch message id is not in the transcript; the transcript has the assistant record uuid and tool_use id).
- Delivery limit per channel given a sweep at most every 5 minutes (prior proposal: 10 minutes after the worker's turn ends, 15 when the coordinator is mid-turn).
- Whether the re-arming job is an `orca automations` schedule running `/sc:sweep` through a precheck or prompt, or something else, and which agent runs it.
- Whether a marker-only detector is enough, or the transcript rule also catches an unmarked last-turn question (the plan fixes: marker or pending selection only).
- Paid suite cases C1 to C6 and their pass and fail evidence.

## Enrichment Context

Codebase tier: fallback_1 (Grep/Read over the prior analysis file and the contract; codegraph index fresh with leads only). Research: none (internal subject). Details in ./enrichment/transcript-evidence.md and the Known Context above.
