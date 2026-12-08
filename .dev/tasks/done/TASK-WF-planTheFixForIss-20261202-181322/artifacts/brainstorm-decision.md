# Issue 980: brainstorm decision record (Task 1)

Written 2026-12-02. Full reasoning and the debate are in `./brainstorm/merged-requirements.md` (the single source of the detail below; this record states the settled values and cites its sections). Debate: 3 variants (opus architect, sonnet analyzer, haiku backend), convergence 94.3 percent, status partial because two HIGH invariant findings stay open (section 7). Return contract: `./brainstorm/return-contract.yaml`. Not posted to issue 980 (the coordinator owns issue writes; the owner has not asked).

Each item below is tied to one of the four fixed owner decisions of 2026-12-02: D1 both channels with one id per ask; D2 the `DECISION NEEDED:` marker pinned by a test; D3 asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; D4 a safety net that does not depend on one session's memory.

## 1. Chosen mechanism (D1, D2, D4)

Polling of every open session's transcript is the floor; a Dispatch push is the second channel where a Dispatch is bound. Options compared (merged-requirements.md section 1.1):

| Option | Verdict |
|---|---|
| Transcript-marker polling of every open session | Chosen (floor). The sweep already reads each tail; no new Orca verb. |
| Worker-side relay file | Rejected. The worker that forgets the marker forgets the file. |
| Hook writer on the issue 950 `cap_reached` row | Rejected as trigger. Log-only hook; never sees a session with no terminal handle; `cap_reached` is not in the sweep. |
| Coordinator-loop screen watcher | Rejected. `draft` is absent and prompt text shows as `❯ <text>` (12 of 12 reads). |
| Start every worker as a Dispatch | Used for claimed sessions only (D3); person-started sessions are never messaged. |

## 2. Ask id format (D1)

Ids come from the transcript, so no worker has to remember one (merged-requirements.md section 1.3):

- Selection or Bash `orca orchestration ask`: `ask1:<session_id>:tu:<tool_use.id>`.
- Marker line: `ask1:<session_id>:rec:<assistant record uuid>#<n>`.
- The two channels share no field by construction (the Orca message id is not in the transcript at ask time). They are joined: Dispatch `question` to `worker-show` handle to tab map to session id to the pending Bash `tool_use` whose text equals the message body. A failed join gives `ask1:dispatch:<message_id>` marked `unjoined`, later aliased to the canonical id. An optional `[ask_id=...]` in the marker line is an alias only.
- Poll suppression (contract S5) applies only while a durable delivery receipt exists (INV-001).

## 3. Delivery limit per channel (D1, D3)

- Acceptance limit 10 minutes on both channels, measured from the marker record time (marker) or the `tool_use` time (selection, Bash ask). Push target with an idle coordinator is 5 to 6 minutes (logged, not a gate). Degraded bound 15 minutes. Poll arithmetic 5 + 2 + 3 = 10, zero margin; the 3 is UNVERIFIED. If the pilot measures automation start plus send above 3 minutes, the limits become 15 and 20, declared before C1 starts. Claimed sessions bound through `worker-start` get the push target; an unconfirmed bind uses the poll limit.
- "Delivered" means an owner-visible `[ASK-RELAY] <id>` line containing the question. The owner-visible surface is UNVERIFIED (section 7).

## 4. Pending-selection detection (D2)

Read only `type: assistant` and `type: user` records that carry a uuid. A pending selection is an assistant `tool_use` named `AskUserQuestion` with no user `tool_result` for its `tool_use_id`. `api-request-blob` copies are ignored. No age cutoff (a real answer came 94 minutes later); re-report every 15 minutes. Options are relayed in array order. Tail rule: the 256 KiB tail first, then up to 8 backward 256 KiB chunks inside the 90 s sweep budget; exhaustion gives "ask coverage unknown", never "no ask". Marker rule and settlement (a later non-`tool_result`, non-injected user record; wording "reply observed; no longer pending; never approved"): merged-requirements.md sections 1.4 and 3.

## 5. Safety-net route (D4, decision M2)

An Orca automation, which survives every session: `orca automations create --name ironclaude-ask-net --trigger "*/5 * * * *" --provider claude --workspace <observer workspace selector> --fresh-session --extra-agent-args="--model sonnet" --precheck "<precheck command>" --precheck-timeout 120 --prompt "<relay prompt>" --enabled --json` (merged-requirements.md section 4.2). CronCreate and Monitor die with their session; an external runner is not built. Precheck exit contract: exit 0 on an unrelayed ask, unknown coverage, scan failure or lock contention; non-zero only on a complete empty scan (INV-004). The relay verb is `orca orchestration send --to run:<id> --type escalation`. The job is created once, only after the owner's go in chat, by the file or command named in section 8. A lapse shows as a stale last-scan time on a worktree card comment and in the sweep report footer (Task 11).

## 6. Paid suite design (D1 to D4)

Cases C0 (pilot: real model ids behind the gateway alias, precheck PATH and cwd, automation start plus send time, send permission, counters) and C1 to C6 (no-Dispatch marker ask incl. injected-nudge check; pending selection with 3 options in order; grey-suggestion stand-in and quoted marker wording; Dispatch control incl. lost-push; coordinator mid-turn with the real automation; two simultaneous asks incl. crash and concurrency fixtures). Pass and fail per case: merged-requirements.md section 5.2. Budget: 490 planned calls of 600 (including at most 2 retries), 25 USD absolute cap with a 22 USD admission ceiling, no Opus, Haiku workers, Sonnet for the selection worker, coordinator and automation agent. Stop rules: any model id containing "opus", an unresolved model id, unknown cost, two failed cases, 540 calls reached. Acceptance needs C1 to C6 all passing. Note: this record adds a pilot C0 to the plan's six cases; Task 13 lists six tests and must add or fold in C0 (section 8).

## 7. UNVERIFIED items of the prior brainstorm: what is settled

Evidence file: `./brainstorm/enrichment/transcript-evidence.md`.

| Prior UNVERIFIED item | Result | Evidence |
|---|---|---|
| Transcript record shape for a pending AskUserQuestion | Settled | `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-ci-self-hosted-runners/db98a45a-f9ef-4f8d-ae2e-d87f7412d1c9.jsonl` lines 2604 to 2609; evidence file section 1 |
| Grey suggestions in the `draft` field of `orca terminal read` | Settled: `draft` was absent in 12 of 12 live Claude terminal reads; prompt text shows inline as `❯ <text>`. A true grey suggestion was not captured (typed text stands in for it in C3) | evidence file section 2 |
| Transcripts carry cost fields | Settled: `cost-state` records carry `totalCostUSD` and `hasUnknownModelCost`; assistant records carry `message.model` and `usage` | `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-dashboard-bmad/e3f1170a-ed57-41a9-8879-1e928e5b6859.jsonl`; evidence file section 3 |

Still open (HIGH, from the debate): INV-002 (a fresh unattended automation session may not be allowed to run the send; shown only by pilot C0) and INV-003 (six gates from the ask to the owner; gate 6, an alarm that fires with a dead coordinator, has no verified surface). Residual UNVERIFIED list: merged-requirements.md section 6.

## 8. Differences between this record and the plan's later tasks (need an owner ruling)

1. The chosen safety net needs two pieces the plan does not task: a relay command with its ask ledger (`superclaude asks relay`, a new `cli/asks/` package, a sidecar lock) and an installer (`superclaude asks install-net`). Tasks 5 to 11 only edit the sweep, the contract, the launch prompt and report footer. Without them the automation has no precheck or relay to run.
2. Task 11's second acceptance line tests a "re-create step after an expiry of the scheduled job". An Orca automation recurs by itself and does not expire; the real failure mode is a deleted or disabled job. The test should instead cover the idempotent installer re-creating a missing job (needs item 1) and the stale-scan line.
3. Task 13 lists six cases; this record adds the pilot C0.
4. The delivery limit differs from the plan's prior proposal (10 minutes, 15 mid-turn) only in that mid-turn no longer waits on the coordinator: 10 on both channels, 15 degraded.

## 9. Owner go (required before Task 2 and every later task)

GIVEN. The owner typed in chat to the coordinator on 2026-12-02 at about 20:50 UTC; the coordinator relayed it, and the relay channel counts. Quoted words: "980 Decision: Go with A". The relayed text of option A: edit `src/superclaude/core/WORKER-CONTRACT.md` with the 10-minute delivery limit (15 when degraded), add two tasks for the relay command with its ask ledger and the installer, and add the pilot case C0; continue with Task 2 and the later tasks; live model runs that are part of the plan stay approved.

- Go to edit `src/superclaude/core/WORKER-CONTRACT.md`: GIVEN (2026-12-02)
- Delivery limit (10 minutes acceptance, 15 degraded, both channels): GIVEN (2026-12-02)
- Scope ruling on section 8 items 1 to 3: GIVEN as option A (2026-12-02): add the relay command with its ask ledger and the installer, and add pilot case C0.

### How the added work is carried (the plan file is hash-pinned)

The plan file cannot change after the first `T1: start` line (`E-PLAN-CHANGED`), so the two added tasks are carried as named parts of existing tasks and keep their own acceptance criteria:

- Part A (relay command): new `src/superclaude/cli/asks/` package with `superclaude asks relay --check|--send`, the ask ledger (`$XDG_STATE_HOME/superclaude/asks.jsonl`, ask-specific sidecar lock, delivery states `open|relaying|delivered|uncertain`, resolution states `pending|reply_observed|cancelled|closed_unanswered`) and the precheck exit contract of merged-requirements.md section 4.3. Done with Task 11, tested in `tests/asks/`.
- Part B (installer): `superclaude asks install-net`, idempotent, creates the Orca automation of section 4.2 only on the owner's go in chat; tested with a fake `orca` runner. Done with Task 11.
- Task 11's "simulated expiry" test is met by the installer re-creating a deleted or disabled job plus the stale-scan line (an Orca automation does not expire).
- Pilot C0 is added to Task 13's suite as a seventh test that runs first; the six-test collect-only line of Task 13 reads seven tests in this run.

## Amendment 2026-12-03 (live paid run)
The relay message type is `status` with the subject `Ask relay`, not `escalation`: Orca refuses `escalation` from a sender that is no active Dispatch (`sender_not_assignee`, seen in the paid run, `artifacts/paid-run-1/`). The contract (WORKER-CONTRACT.md, S14 and the per-type rule) and `superclaude asks relay` follow this amendment.
