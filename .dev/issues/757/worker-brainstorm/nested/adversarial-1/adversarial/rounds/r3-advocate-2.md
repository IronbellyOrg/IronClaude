# Round 3: advocate for Variant 2 (opus:analyzer), final arguments

Re-read: `WORKER-CONTRACT.md:96-140,284-292` (`WC:`), memory `coordinator-never-stop-polling.md` (`mem:`), `issue-body.md` (`issue:`).

## The 8 HIGH items

**INV-001: amend.** Re-baselining on a Run change is right. Two additions. (1) A re-baseline happens only when `current-run` was written by `coord-watch set-run` (INV-005) after the state's last tick. A state naming another Run with no newer `set-run` stays unhealthy, so `consensus:17` still catches a stale `current-run`. (2) Test: a Run switch while one decision is waiting gives `rebased` and exactly 1 send. With nothing waiting it gives 0 sends.

**INV-008: amend, and the owner decides.** A1's "or a wait whose `--types` includes `status`" is too loose. `mem:15` also uses `--timeout-ms 3600000`. Under that timeout the "unhealthy, so run `/sc:sweep` on every timeout" fallback and the INV-014 deferral run only once an hour. WC-16 wording: "The coordinator's wait is the one at line 102, with `status` in `--types` and a timeout of no more than 300000 ms." **Owner decision:** replace the command in `mem:15` with `WC:102` word for word. Run the D-2 live gate with the wait the coordinator really uses, not the contract's.

**INV-011: amend.** Accept A1's rule, but use a closed allowlist. Healthy means the outcome is in {`unchanged`, `woke`, `rebased`}, no pending event is older than one tick, the Run matches, and the age is at most 15 minutes. Any other outcome is unhealthy, including `reset` and any outcome added later. Test: a `woke` state with a stale pending event makes `status` exit 1.

**INV-014: amend.** Accept "deferred, not dropped", and close the loop. The batch is still acked, which is allowed because the notes line comes first (`WC:105`). The notes line is `deferred <event_id>`. The pass the cap next allows writes `swept <event_id>`. A timeout is empty only if every `deferred` line has a matching `swept` line. Bound: the wait is re-armed after the wake with 300000 ms, so the next timeout lands after the cap has run out. The delay is therefore at most 5 minutes, but only under the INV-008 wait. Pin both phrases in the contract text test.

**INV-027: accept as an owner decision, and narrow it.** The repo cannot edit `mem:15`, and an agent may not override an owner order on its own. The issue's symptom is that prompt (`issue:7`). The owner must choose one of two options:
- (a) Retire the CronCreate sweep. Its ListAgents, PR check and `notify_when_idle` duties then lapse, or move to a later model-free check.
- (b) Narrow the prompt to those three duties, printing nothing when nothing is new. That still costs about 6 turns an hour.

Only (a) satisfies criterion 1 as the issue states it. In the repo, WC-16 adds: "An in-session recurring prompt never runs `/sc:sweep` or prints a report while the watcher is healthy." The PR body quotes the exact edit to `mem:15` that (a) or (b) needs.

**INV-028: amend A1's cost statement.** A1 says a healthy empty timeout runs only a `status` check and the re-arm. That is wrong: `WC:111` runs "The sweep." after every wake or timeout (one `worker-list`, one `worktree ps --agent-wait`, one `stat` per contract), and the consensus keeps that unchanged. Honest residual: about 12 turns an hour at 300000 ms, each with 3+N tool calls, all printing nothing. On "tick": criterion 1 says "between two consecutive scheduled checks … on the tick" (`issue:26`), and the scheduled check is the outside task (`issue:3,11`). So "tick" can honestly be read as the watcher's tick, and that tick costs zero tokens. The PR must not claim the coordinator is free when idle. It states the residual figure. The re-arm itself is out of scope (`issue:34`, `WC:290`).

**INV-029: accept as accepted risk, and make it explicit.** `heartbeat` stays in the wait (`WC:102`) because S0-S11 depend on it (`WC:109,117-130`). `WC:108` adds a `worker-list` after three empty waits. The residual is one silent turn per heartbeat batch. **Owner follow-up:** have the watcher collect the liveness reads of "The sweep." so that pass runs only on a wake, and only then lengthen the wait.

**INV-030: accept, with one addition.** Besides A1's pinned phrases, the D-2 live check sends a `[coord-watch]` wake less than 5 minutes after a pass. It passes only if the notes show `deferred <id>`, then `swept <id>`, within 10 minutes. That covers INV-014 and INV-008 together. The model obeying the contract is still not enforced mechanically.

## Owner decisions this PR must list
1. The install path (D-1).
2. The `mem:15` wait set to `WC:102` (INV-008).
3. The CronCreate prompt retired or narrowed (INV-027). Criterion 1 is met only if it is retired.
4. Accepting about 12 silent turns an hour plus heartbeat turns (INV-028/029), or ordering the liveness follow-up.
