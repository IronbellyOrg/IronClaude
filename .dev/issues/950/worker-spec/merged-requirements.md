---
adversarial_status: partial
caution: "Partial: three HIGH invariant findings are accepted or gated limits (INV-018, INV-019, INV-020) and INV-007 keeps a hook-shell gate; the coordinator addendum (issue 468 stall) was applied after the debate and was not debated. See nested/adversarial-1/adversarial/invariant-probe.md and debate/probe-resolution.md."
convergence_score: 0.88
base_variant: "opus:architect (blind label A)"
source: nested/adversarial-1/merged-output.md
created: 2026-11-30
---

<!-- Provenance: produced by /sc:adversarial; Base: Variant A; Merge date: 2026-11-30 -->

# Worker Stop guard for issue 950: requirements specification

<!-- Source: Base (original, modified) - title and header added per Change #R-22 -->

| Field | Value |
|---|---|
| Issue | 950 (worker Stop hook) |
| Date | 2026-11-30 |
| Status | partial |
| Accepted or gated limits | INV-018 (ACCEPTED), INV-019 (ACCEPTED), INV-020 (GATED), plus the hook-shell gate of INV-007 (GATED) |
| Convergence | Three advocates agreed on the layout (resolvers, ordered exception table, one decision core) after two debate rounds; the Round 2.5 dispositions and the coordinator addendum (the issue 468 stall) were applied after the debate and are authoritative |

Labels used below: NEW (a name this spec proposes, not seen in the repo), UNVERIFIED (no file or live read behind the claim), EVIDENCE (observed on 2026-11-30 from a worker shell), GATED (enforce stays blocked until a named live check passes), ACCEPTED (a stated limit the owner can overrule). The worker contract is cited by rule id (WC-3, WC-5, WC-12, WC-14, WC-15, S3 to S12), not by line number. INV-nnn ids refer to the invariant probe and its dispositions (`debate/probe-resolution.md`).

<!-- Source: Base (original, modified) - rewritten per Change #R-21 -->
## Decision summary

Ship NEW `~/.claude/hooks/worker-stop-guard.sh`, registered under a new `Stop` key in the framework `hooks.json` (today the file has `SubagentStart` and `SubagentStop` and no `Stop` key). The script has three layers, copied from the launch guard's numbered-part layout:

1. **Resolvers** gather facts: identity, delivery state, mode. Each returns a value or `unknown`; none decides.
2. **Exception table**: an ordered list of allow rules (E1 to E8), one shell function each, each returning `allow:<code>` or nothing. A second small table lists the two block causes (B1, B2).
3. **Decision core**: `unknown` anywhere means allow; any allow rule wins; otherwise a block cause gives `would-block` in log mode or `block` in enforce mode.

| Decision | Rule |
|---|---|
| Identity | Handle plus the current preamble plus the Orca row for this handle must agree; any miss allows |
| New block cause | A pending `ask` at a Stop event is a BLOCK with the resume command (the issue 468 stall); it is no longer an allow |
| Other block cause | No `worker_done` and no coordinator-visible report (this includes a worker that reported in plain text on its screen) |
| Cap | 2 blocks per verified dispatch ID; a new verified dispatch gets a fresh allowance |
| Mode | `off`, `log`, `enforce`; default `log`; file `off` always wins; the hook never flips the mode |
| Logging | Every run appends one JSON line per event key, so log mode measures exactly what enforce would do |
| Second work item | Delivering an answer to an idle worker is a coordinator-side gap no Stop hook can close; it is specified separately and needs its own plan and the owner's go |
| Evidence status | Orca calls are observed from a worker shell (EVIDENCE); the same calls from inside a hook subprocess are GATED on phase P2 |

A new identity source or a new exception is one function plus one table row; the core never changes. The worker contract stays unchanged.

<!-- Source: Base (original, modified) - S-preamble replaced per Change #R-01; S-orca and S-env kept; session-id gate dropped per Change #R-03 -->
## Worker identity

A session counts as a dispatched top-level worker only when all sources below agree. If any source is missing, mismatched or unreadable, the hook allows the stop and logs `identity_unknown:<source>`.

- **S-env (necessary, not sufficient):** `ORCA_TERMINAL_HANDLE` is non-empty. Every Orca agent terminal has it, person-started ones included. It is free, so it runs first.
- **S-preamble (current preamble):** candidates come only from real user-message events (entry type and role; tool results and compaction summaries are excluded; the field names are UNVERIFIED, and phase P1 captures fixtures first). Search the latest 256 KiB tail first, then the first 64 KiB. Take the LATEST candidate; never fall back to an older one. The pattern is one NEW constant `WSG_PREAMBLE_RE` with a fixture test; copy the wording from a live dispatch before implementing.
- **S-orca (confirmation):** `orca orchestration dispatch-show --task <task_id> --from "$ORCA_TERMINAL_HANDLE" --json` under `timeout 3`. It agrees only when `assignee_handle` equals our handle, `status` is `dispatched`, the dispatch ID equals the preamble's, and the generation is consistent (see Delivery state). A pasted preamble fails here because the Orca row names the real assignee.
- **S-lookup (fallback when the preamble is missing or mismatched):** `orca orchestration worker-list --limit 20 --json`, at most 3 pages, newest first, matched on `agentTerminalHandle`. A match supplies the Task ID and Dispatch ID. No match means unknown, allow.

Why the latest candidate, not the first entry: the dispatch preamble re-engages a settled worker with "a fresh preamble + TASK block ... as new input", so the first entry goes stale. That text is in the Orca dispatch preamble a worker receives; the contract file does not contain it.

The payload `session_id` and the env `CLAUDE_CODE_SESSION_ID` (if set) are log diagnostics only. Session-id equality is NOT a gate: the env value inside a hook subprocess is not observed (only `ORCA_*` inheritance is evidenced, by the user-level Orca Stop hook), and the handle plus the Orca row already bind the session.

Not used: `check` (consumes mail); `task-list` (a worker gets `run_required`); the launch-level store, which covers only claim-launched sessions and carries commit and push limits. The unmerged issue 949 nonce binding, a future Orca env var or a worker marker each fit later as one more resolver under the same "all present sources agree" rule.

### Per-signal failure table

| Signal | False positive (thinks worker, is not) | False negative (misses a worker) | Action on doubt |
|---|---|---|---|
| Payload has no `agent_id` (defensive only: Stop does not carry it) | None for a top-level stop | A subagent payload that lacks it is treated as top level (UNVERIFIED live); the hook is registered only under `Stop` | Allow when `agent_id` is present |
| Env handle | Person-started Orca terminals carry it too, so it proves nothing alone | A worker with a stripped env is missed (safe) | Allow if empty |
| Task and Dispatch IDs from the latest preamble | A pasted or quoted preamble | Wording change, compacted or truncated transcript, unreadable file | Allow if no candidate, or if the IDs differ from the Orca row |
| Orca row (`dispatch-show`) | Stale row if Orca lags | CLI error, timeout, changed JSON shape | Allow on non-zero exit, timeout, bad JSON or missing field |
| `worker-list` fallback | Handle reused by a later dispatch (newest first mitigates) | Dispatch older than 3 pages | Allow on no match |

### Observed Orca facts

<!-- Source: Variant B/C, probe-resolution "New evidence" - merged per Change #R-04 -->
EVIDENCE, 2026-11-30, run from a worker shell, not from a hook shell:

- `dispatch-show` returned `status: dispatched`, `consumer_generation: 1`, and null `completed_at` and `capability_revoked_at` while the worker was live. About 200 ms, 1.5 KB.
- `worker-list` works without `--run` or `--from`. It returns `agentTerminalHandle`, `dispatchId`, `taskId`, `dispatchStatus`, `workerState` and `terminalState`, newest first. About 230 ms and 55 KB at `--limit 20`; 276 KB at `--limit 100`; 762 rows in total.
- The worker's own row showed `terminalState: retained` after a person typed into the terminal, so the hook never filters on `active`.
- `ask --resume <message_id>` is the resume form (`orca orchestration ask --help`). `--timeout-ms` defaults to 600000 with a maximum of 1800000; a timeout leaves the question pending.

GATED (INV-007): none of these calls is observed from inside a hook subprocess (PATH, environment, time budget). Enforce stays blocked until phase P2 logs `orca_exit=0` from the hook shell.

<!-- Source: Base (original, modified) - Orca row first, receipt rule, generation rule per Change #R-05; table per Change #R-02 -->
## Delivery state

The hook reads delivery state from two sources. Neither consumes anything.

- **Orca row (authoritative when readable):** the `dispatch-show` result. A terminal `status`, a set `completed_at` or a set `capability_revoked_at` means settled or fenced: allow. Whether these fields change at the moment of `worker_done` or a fence is UNVERIFIED; the log phase records the raw fields so the mapping is fixed before enforce.
- **Transcript tail (latest turn only, 256 KiB tail):** a Bash tool call whose command runs the orchestration `worker_done`, the preamble's `ask`, or a tool result containing `consumer_fenced`. It yields `done_sent`, `ask_state` (one of `none`, `pending:<message_id>`, `answered`) and `fenced_seen`.

Rules:

| Rule | Behaviour |
|---|---|
| `worker_done` receipt | A transcript `worker_done` counts as sent only when a matching tool result shows a successful receipt. A failed or ambiguous send is unknown and allows (the safe direction) |
| Generation | The first verified `consumer_generation` is stored. A different value later means re-claimed or fenced: allow and log (INV-005) |
| Transcript lag | An empty or stale tail is unknown: allow (GATED on the P2 Stop-time capture) |
| Pending ask | An `ask` with no answer, or with a timeout result and no later resume of that ID, is `pending:<message_id>`. The ID must match a strict ID pattern taken from the tool result, never from free text; no ID means unknown, allow |
| Disagreement | When sources disagree, the more permissive answer wins |
| Budgets | Each Orca call, scan and stdout cap is bounded; see "Budgets" under Installer, hooks.json and tests changes |

A pending ask matters because WC-14 lets a turn end only "while blocked in the preamble's `ask`", that is, while the command is still running. No Stop event happens then. At a Stop event a pending ask means the worker abandoned the wait, so it is a block cause (B2), not an allow.

### Per-signal failure table

| Signal | False positive (says settled or asking, is not) | False negative | Action on doubt |
|---|---|---|---|
| Orca row terminal state or `completed_at` | Orca marks completion on another event | Lag between send and row update | Re-read once; if still live, use the transcript |
| Transcript `worker_done` with a matching receipt | A quoted string in prose (not a tool call with a result) is rejected | Tool-call encoding differs (UNVERIFIED) | No receipt: unknown, continue to the next signal |
| Transcript pending ask | An ask whose reply already arrived but whose marker is old | Result wording unknown (UNVERIFIED) | Unparseable ask text or unknown ID: allow |
| `consumer_fenced` in a tool result | Quoted text | Result not in the tail | Allow if found; otherwise rely on `capability_revoked_at` |

<!-- Source: Base (original, modified) - E7 pending-ask allow deleted, block-causes table added per Change #R-06 and #R-07 -->
## Exceptions and allow-list

### Allow table

The ordered table. The first match allows the stop.

| # | Rule | Evidence |
|---|---|---|
| E1 | `stop_hook_active` is true (not counted against the cap) | Stop payload semantics; the harness caps consecutive continuations at 8 |
| E2 | Payload carries `agent_id` (subagent stop; defensive, Stop does not carry it) | Hook registered under `Stop` only, `SubagentStop` untouched |
| E3 | Mode is `off` | Kill switch |
| E4 | Identity unknown or not a worker (covers person and coordinator sessions) | Worker identity section |
| E5 | Settled: a receipted `worker_done`, or the Orca row is settled | WC-5, WC-14, S10 |
| E6 | Fenced: `fenced_seen`, or `capability_revoked_at` is set | WC-12 |
| E7 | S6 interrupt AND a later handoff write: the turn's prompt is the typed coordinator interrupt ("write your handoff file now, then end your turn") and a handoff file naming the same Task ID and Dispatch ID was written after it; both searched in the last 16 transcript entries | S6 row, WC-14 exception, WC-15 |
| E8 | Cap reached: 2 blocks already reserved for this dispatch ID | Loop control |

E7 needs both conditions: WC-15 writes a handoff file after every `Command:` line, so a handoff write alone would excuse the mid-chain stop WC-14 forbids, and the interrupt text alone proves no handoff. A miss on the 16-entry window costs one block, then `stop_hook_active` allows (ACCEPTED, INV-016).

There is no "pending ask allowed" rule. A pending ask is permitted only while its command is still running, and no Stop event happens then.

### Block causes

With identity verified and no E1 to E8 rule matching, the hook looks for these causes.

| # | Cause | Meaning |
|---|---|---|
| B1 | No `worker_done` and no coordinator-visible report | The turn ended mid-chain. This also covers a worker that reported in plain text on its screen instead of through `ask` or `worker_done` (three such workers were seen in one session, per the coordinator addendum) |
| B2 | Pending ask at a Stop event | The `ask` timed out (or was left unresumed) and the worker abandoned the wait. Facts from the issue 468 case: the ask returned after about 590 s with "ask timeout; question is still pending ... Resume waiting; do not ask again"; the worker ended its turn; the reply came 22 minutes later and sat unread for about 7 more minutes |

Rules for B2:

- The hook builds the resume command `orca orchestration ask --resume <message_id>` from the message ID alone and never quotes transcript text (injection).
- Unknown message ID: allow and log.
- One block per message ID; it counts toward the dispatch cap.
- Causes found in one Stop event are combined into one reason and one block; the cap counts blocks, not causes (INV-010).

<!-- Source: Base (original, modified) - block message reconciled per Change #R-10; I/O contract added per Change #R-09; loop control replaced per Change #R-08 -->
## Block message and loop/spam control

### Hook I/O contract

<!-- Source: Variant C, Section "Block message" - merged per Change #R-09 -->
| Aspect | Rule |
|---|---|
| Input | One JSON object on stdin. Read only `session_id`, `transcript_path`, `stop_hook_active`, `agent_id` (if present) and `hook_event_name`. Ignore `last_assistant_message` and unknown fields. Malformed input allows |
| Allow, log-only, error | Empty stdout, exit 0 |
| Block | One JSON object `{"decision":"block","reason":"..."}` on stdout, exit 0 |
| Never | JSON together with exit 2; `additionalContext`; any Orca message, heartbeat or `status` from the hook |

The hook's only writes are its own state directory and its log.

### Block message

<!-- Source: Base (original, modified) - two sentences, conditional handoff hint, per Change #R-10 -->
The reason is two sentences and carries no IDs by default.

- **Default (B1):** "The Orca task is still open: continue the `Command:` chain, or send `worker_done` per WC-5, or ask the coordinator through the preamble's `ask`. If you already sent worker_done, reply with one line and stop; never send it twice."
- **Pending-ask variant (B2):** "Your ask `<message_id>` is still pending: resume it with `orca orchestration ask --resume <message_id>`; do not ask again."
- **Handoff hint** ("write the handoff file first") is added only when this turn's prompt is the S6 interrupt.
- When B1 and B2 occur together, the reason joins both variants in one block.

### Loop and spam control

<!-- Source: Variant C, Section "Block message and loop/spam control" - merged per Change #R-08 -->
Each control is sufficient on its own for its loop:

| # | Control | Rule |
|---|---|---|
| 1 | E1 | `stop_hook_active` true always allows, so each stop chain gets at most one block; it is not counted |
| 2 | Cap | 2 blocks per verified dispatch ID (one omitted-done block plus one pending-ask block). A new verified dispatch gets a fresh allowance; a generation change alone does not |
| 3 | Per-ask marker | One block per message ID (B2) |
| 4 | Harness cap | The harness's 8-continuation cap is the outer backstop |

State lives under NEW `~/.claude/state/worker-stop/dispatch/<dispatch_id>/`, permissions 0700 for directories and 0600 for files; reject symlinks and wrong owner.

| File | Contents |
|---|---|
| `state.json` | version, task ID, dispatch ID, first generation, blocks, last event key |
| `events.jsonl` | one row per event key |
| `lock/` | lock directory |

Protocol:

1. Event key = hash of the dispatch ID plus the last transcript entry id or offset (the field is UNVERIFIED; P1 captures it). A repeated event key neither blocks nor logs again.
2. One nonblocking lock attempt by atomic directory creation. A lock older than 10 s (twice the 5 s hook budget) is removed once by atomic rename; any other contention allows.
3. Under the lock: validate state, reserve `blocks+1`, atomically replace the file with fsync, then emit the block. A crash after reservation may lose one reminder and never refunds it.
4. The counter increments only when a block is actually emitted in enforce mode. Log mode never reserves: it writes one would-block row per event key, and the promotion metric counts distinct event keys (INV-002).
5. An unreadable Orca row means unknown identity and no state change. Missing state starts at zero; corrupt state allows.
6. The hook removes state directories older than 14 days, at most 20 per run.

<!-- Source: Base (original, modified) - mode precedence per Change #R-11; log contents per Change #R-13; phases per Change #R-15 -->
## Log-only rollout and kill switch

### Mode resolution

Values: `off`, `log`, `enforce`. First hit wins:

| Order | Source | Rule |
|---|---|---|
| 1 | File `~/.claude/state/worker-stop/mode` (NEW, account-wide) holding `off` | Always wins, even over env `enforce` |
| 2 | Env `SUPERCLAUDE_WORKER_STOP_GUARD` (NEW) | Lets the owner test `enforce` on one session; it replaces the earlier name `SC_WORKER_STOP_GUARD` |
| 3 | The same file, any other valid value | `log` or `enforce` |
| 4 | Default | `log` |

- An invalid or unreadable value means `log`, never `off` and never `enforce`.
- There is no `disabled` file.
- Every log row records `mode_source` and the mode file's mtime.
- Writing `off` to the file disables the hook on the next stop without editing `settings.json`. In `off` the hook performs no Orca lookup.
- Only the owner or a maintainer flips the mode. The hook never writes the mode file, and this spec forbids a worker from writing it. This is a behavioural rule, not a security boundary: same-account permissions cannot stop a write, and the mtime does not prove authorship.

### Log contents

<!-- Source: Variant C, Section "Log-only rollout" - merged per Change #R-13 -->
NEW log `~/.claude/state/worker-stop/decisions.jsonl`, one JSON line per event key:

| Group | Fields |
|---|---|
| Identity | version, time, session ID, task ID, dispatch ID |
| Mode | mode, `mode_source`, mode-file mtime |
| Signals | each signal as `yes`, `no` or `unknown` (identity, settled, fenced, pending ask, interrupt) |
| Verdict | decision, reason code, blocks |
| Cost | elapsed ms, `orca_exit` |
| Ask | ask message ID |
| Diagnostics | env session ID, payload session ID |

The log holds no transcript text, tokens or report contents. It rotates at 1 MiB keeping one prior file. A logging failure allows.

### Phases and promotion gate

<!-- Source: Variant B/C, promotion rule and live matrix - merged per Change #R-15 -->
| Phase | Content |
|---|---|
| P1 | Ship in `log`. Capture transcript fixtures (entry shapes, preamble wording, Stop-time transcript completeness) and log elapsed ms from the hook shell before any tightening of budgets |
| P2 | Live Orca matrix, rows checked against the log (see below) |
| P3 | The owner flips to `enforce`, only after the owner sets a window in which the log shows zero would-block lines on the negative controls |

P2 matrix (GATED: enforce stays blocked until it passes):

| Group | Cases |
|---|---|
| Positive control | A seeded dispatched worker that stops early is a would-block (INV-020) |
| Negative controls | Person session; coordinator session; settled worker; fenced worker |
| Ask cases | Pending ask at Stop; ask timeout and resume |
| Contract cases | S6 interrupt; omitted `worker_done` |
| Interaction | Coexistence with the user-level Orca Stop hook; parallel Stop hooks; a coordinator idle sweep during a block (S3) |
| Hook-shell checks | `orca_exit=0` from the hook shell (INV-007); Stop-time transcript completeness capture; preamble and entry-shape fixtures |

<!-- Source: Base (original, modified) - file list kept, budgets and fixtures added per Change #R-12 and #R-14 -->
## Installer, hooks.json and tests changes

The installed path is `~/.claude/hooks/worker-stop-guard.sh`. The repo source path is named only here.

| File | Change |
|---|---|
| `src/superclaude/hooks/scripts/worker-stop-guard.sh` (NEW) | `set -u -o pipefail`, `umask 077`; never exit 1 or 2; exit 0 on every path, matching the fail-open style of its sibling hooks (see the comments near `install_hooks.py:73-87`). With no jq it allows and logs |
| `src/superclaude/hooks/hooks.json` | Add `"Stop": [{"hooks": [{"type":"command","command":"~/.claude/hooks/worker-stop-guard.sh","timeout":5}]}]`. The timeout of 5 matches the launch guard (`hooks.json:120-121`). `SubagentStart` (`:159`) and `SubagentStop` (`:179`) are unchanged |
| `src/superclaude/cli/install_hooks.py` | Append `"worker-stop-guard.sh"` with a comment to `_FRESHNESS_SCRIPTS` (`:42`, iterated at `:269`); `make verify-sync` requires every script to be listed (comment at `:63`). No merge change: `_merge_settings` (`:303`) merges any event key, so the user-level Orca Stop hook is kept |
| `tests/cli/test_install_hooks.py` | `:999` asserts `settings["hooks"]["Stop"] == [user_stop]` against the real `hooks.json` and breaks once `Stop` is registered; rewrite it to: the user hook is kept and the framework hook appears exactly once after two installs. Recheck `:217` and `:1184`, which assert only the user entry at index 0. Add an Orca-shaped user `Stop` coexistence test |
| `tests/cli/test_verify_sync_hooks.py` | The script is listed and registered |
| `tests/hooks/test_worker_stop_guard.py` (NEW, next to `tests/hooks/test_launch_level_guard*.py`) | One case per E1 to E8, per B1 and B2, the cap, the fixtures listed below |
| Sync | Run `make sync-dev` and `make verify-sync`. Stage nothing under `.claude/` |

Fixtures for the new test file: malformed settings; duplicate install; concurrency; crash after reservation; state corruption; stale lock; Orca timeout; Orca failure; no jq; invalid mode value; env `enforce` with file `off` (file wins); and a check that the script never touches `~/.claude/state/launch-level/`.

### Budgets

| Budget | Value |
|---|---|
| hooks.json timeout | 5 s |
| Internal deadline (parse, Orca, lock, fsync, log) | 4 s |
| Each Orca call | At most 3 s, no retry |
| Stdout cap | 64 KiB for `dispatch-show`; 256 KiB for `worker-list` |
| Transcript scan | 256 KiB tail; 64 KiB head (preamble search only) |

Measured 200 to 230 ms from a worker shell. The hook shell is UNMEASURED, so P1 logs elapsed ms before any tightening. Every failure of a budget allows.

<!-- Source: Base (original, modified) - rewritten as a table with likelihood and impact per Change #R-16 -->
## Risks and what could break existing agent flows

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Preamble or transcript format drift after an Orca upgrade makes identity `unknown`: the guard weakens silently but never wrongly blocks | Medium | Low (lost coverage) | Log `identity_unknown:preamble`; review the unknown rate in P1 and during enforce |
| Lagging transcript at Stop time shows no `worker_done`: false block, and the worker may send `worker_done` twice (WC-5) | Medium | Medium | Receipt rule; Orca row first; the block text says "if you already sent worker_done, reply with one line and stop"; P2 captures Stop-time completeness (GATED) |
| Worker self-disable by writing `off` to the mode file | Low | Medium | Forbidden by this spec's text; not a security boundary; mode source and mtime are logged; owner question 1 |
| S3 idle sweep, and the L1 to L4 nudges, read a blocked worker as idle | Medium | Medium | Check in the P2 matrix (coordinator sweep during a block); the cap of 2 bounds the effect |
| S6 or `Autocompact` stop: a block is spent on an exhausted context | Medium | Low | E7 (interrupt AND handoff write); cap of 2; `stop_hook_active` allows the next stop |
| Huge last transcript entry hides `worker_done`: false block | Low | Medium | Orca row is checked first; scan caps allow when incomplete |
| Lock leak after a crash | Low | Low | Stale-lock rule (10 s, one atomic rename); other contention allows |
| Parallel user-level Orca Stop hook (timeout 10) in the same turn | High | Low | No dependency on its order or output; our worst case is about 4 s inside a 5 s timeout; P2 checks coexistence |
| Hook-shell Orca access unproven (PATH, env, budget) | Medium | High (enforce would never fire, or always allow) | GATED: `orca_exit=0` from the hook shell in P2 before enforce |
| S12 API-error halt: whether a Stop event fires is UNVERIFIED (likely `StopFailure`) | Medium | Medium | Stays with the coordinator sweep; non-goal (INV-018) |
| Coordinator-ordered stop that is not `consumer_fenced` (L4, L5 recorded stop) has no machine-readable signal | Low | Low | ACCEPTED (INV-017); the cap bounds the cost to 2 blocks; owner question 5 |

<!-- Source: Variant B, Section "Risks"; debate/probe-resolution INV-017 to INV-019 - merged per Change #R-17 -->
## What this hook does not do

| Limit | Status | Statement |
|---|---|---|
| Turns that never reach Stop | ACCEPTED (INV-018) | A crash, kill, Ctrl-C, an API error (through `StopFailure`), context exhaustion and `/exit` stay with the coordinator sweep (S3, S6, S8, S9, S12). Owner question 3 asks whether a companion `StopFailure` hook is wanted |
| After the cap | ACCEPTED (INV-019) | The hook stops and sends nothing. The reason text steers the worker to `worker_done` or `ask`; cap-reached counts are logged. A cap-reached signal to the coordinator needs a sender, which this design forbids (owner question 4) |
| Enforce readiness | GATED (INV-020) | Enforce is blocked until P2 shows one positive control and the negative controls in the log |
| Coordinator-ordered stop that is not `consumer_fenced` | ACCEPTED (INV-017) | No machine-readable signal; the cap bounds the cost to 2 blocks (owner question 5) |
| "ALL workers always work through their coordinator" | Not achievable by a Stop hook | The hook narrows the clean-stop path only |
| Orca calls | Never | The hook never sends an Orca message, heartbeat or `status`; never calls `check` (it consumes mail) or `task-list` (a worker gets `run_required`); never reads the screen |

<!-- Source: coordinator addendum (issue 468 case), change 2 and acceptance (b) - merged per Change #R-19 -->
## Second work item (outside the hook)

**The gap.** A reply to an `ask` goes to the worker's inbox. An idle worker does not read its inbox, and Orca's wake is best effort. In the issue 468 case the worker stayed idle for about 7 more minutes until the coordinator typed the answer into its terminal. No Stop hook can close this gap, because the worker has already stopped.

**Requirements (coordinator side):**

| # | Requirement |
|---|---|
| 1 | After every reply, the coordinator reads the worker's screen within one minute and confirms the worker is working |
| 2 | If the worker is idle, the coordinator types the answer into the terminal (the L2 nudge). The current "Answers and acks" step fires only at 5 minutes |
| 3 | The `/sc:sweep` report flags a worker that is idle while one of its asks has an answer that is not acknowledged |

**How idle is established.** An empty `❯` row alone is not proof: a busy session shows one too. A grey suggestion, a placeholder and typed text all read as `❯ <text>` (issue 942 captures). Use the absence of the spinner and of `esc to interrupt`. Never type into a busy, S11 or S4 session.

**File targets:**

| File | Change |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | The "Answers and acks" paragraph and the S5 row |
| `src/superclaude/skills/sc-sweep-protocol/SKILL.md` | UNVERIFIED which script computes the report: find it with a search before planning |
| The coordinator guidance that applies the contract | UNVERIFIED location |

This is a contract change, so it needs its own plan and the owner's go. It is not part of the hook's code.

<!-- Source: Base (original, modified) - five rows kept (first rewritten), two rows added per Change #R-18 -->
## Acceptance-criteria mapping

| # | Criterion | Where met |
|---|---|---|
| 1 | A worker that ends a turn with no `worker_done` and no running `ask` is blocked once with a short, accurate reason. A pending `ask` is permitted only while its command is running; at a Stop event it is blocked (B2) | Decision core; B1 and B2; block message; E1 |
| 2 | Person, subagent, settled, fenced and handoff cases are allowed | E2, E4 to E7 |
| 3 | `stop_hook_active` allows; one block per chain; a persisted cap | Loop control 1 and 2; E1; E8 |
| 4 | Additive, idempotent install beside the Orca Stop hook, with tests | Installer, hooks.json and tests changes |
| 5 | Log-only, then enforce, kill switch, live verification | Log-only rollout, phases P1 to P3; mode resolution |
| 6 | A worker whose `ask` timed out and who tries to stop is blocked once, with the resume command | B2; pending-ask block message; one block per message ID |
| 7 | A reply to an idle worker is followed by a screen check and, if needed, a nudge, within one wake | Second work item (outside the hook); not met by the hook itself |

## Open questions for the owner

Each answer says what it would do.

1. **Who flips to `enforce`, and over what window?**
   - Owner or a named maintainer after an owner-set window: the P3 rule stands as written.
   - A script or the coordinator flips it: the spec must add a flip procedure, and the "never written by a worker" rule needs a verifier.
2. **A worker-written marker (a NEW WC row) or the unchanged contract?**
   - Unchanged contract: the hook works from the transcript and the Orca row, as specified.
   - NEW marker row: the contract gains a rule and the hook gains one more resolver; identity and delivery become certainties for marked workers.
3. **A companion `StopFailure` hook for turns that end on an API error?**
   - Yes: a second hook and installer entry (a separate plan).
   - No: S12 stays with the coordinator sweep.
4. **A cap-reached signal visible to the coordinator?**
   - Yes: the design must allow one sender, which it forbids today, so the no-send rule changes.
   - No: cap-reached counts stay in the log only.
5. **An exception or marker for a coordinator-ordered stop that is not `consumer_fenced` (L4, L5 recorded stop)?**
   - Yes: add an allow row E9 and a marker the coordinator writes.
   - No: the cap of 2 bounds the cost.
6. **Confirm that file `off` beats env `enforce`.**
   - Confirmed: the mode table stands as written.
   - Reversed: env would win, and a file `off` would no longer be a reliable kill switch for a session started with `enforce`.


## Owner decisions on the open questions (2026-11-30, in chat; recorded by the coordinator)

Owner's words are quoted; the effect for the design follows each one.

1. **Who flips to `enforce`, and over what window?** Owner: "I do, and after we test it here for a day in a variety of engineered tests intended ensure it maintains it's objectives after at least 35 messages". Effect: the owner alone flips to `enforce`, only after at least one day of log-only use here plus engineered tests that show the hook still meets its objectives after at least 35 messages in a session. The design must define those engineered tests (a long-session scenario set) and what "maintains its objectives" is measured by.
2. **A worker-written marker or the unchanged contract?** Owner: "Unchanged". Effect: no new contract row and no worker-written marker; identity and delivery come from the transcript and the Orca row as specified.
3. **A companion `StopFailure` hook for turns that end on an API error?** Owner: "Yes - this hook should trigger a 'retry' message to be sent to the work within 60 seconds after the final retry has expired. and then every 5 minutes after that". Effect: design a second hook for turns that end on an API error. It sends a retry message to the worker within 60 seconds after the final built-in retry has expired, then every 5 minutes after that. The design must (a) verify from the current Claude Code hooks docs what a StopFailure hook can do (UNVERIFIED here: whether it can send a message or continue the turn), (b) name a cap or end condition for the 5 minute repeats and what happens when it is reached, (c) coordinate with open issue 901 (the coordinator pokes agents stuck or halted on API errors with a retry message), which covers the same case from the coordinator side; say which one owns the retry and how they avoid double sends.
4. **A cap-reached signal visible to the coordinator?** Owner: "yes". Effect: the hook (and the StopFailure hook) may send one message to the coordinator when a cap is reached. The "no send" rule of the design changes to allow exactly one such sender; define the message, who receives it (the owning Run mailbox), and the spam control.
5. **An exception or marker for a coordinator-ordered stop that is not `consumer_fenced`?** Owner: "yes". Effect: add the allow row E9 and the marker the coordinator writes; define the marker's file, who may write it, how it is verified, and how it expires.
6. **Does a file set to `off` beat an environment value `enforce`?** Owner: "Confirmed". Effect: file `off` always wins; the mode table stands as written.

Related decision the same day (issue 942): worker sessions will have Claude Code prompt suggestions turned off by a worker-only settings file, so grey suggestion text should not appear in workers. Do not rely on it in the hook's idle test.

### Revision of answer 4 (2026-11-30, in chat; recorded by the coordinator)

Owner: "go with the lower-risk variant: the hook writes a 'cap reached' row in its own state folder, and the coordinator's sweep reads it." This replaces the earlier "yes" to a direct send for the cap-reached signal. Effect: the hook still never calls Orca and never sends a message about the cap. When the cap of 2 blocks is reached for a dispatch, the hook appends one `cap_reached` row to its own state folder (`~/.claude/state/worker-stop/dispatch/<dispatch_id>/`, dispatch id verified), once per dispatch. The coordinator's `/sc:sweep` reads those rows as one more source and shows them in its report. No contract change for the hook's sending rule (WC-7 and the launch guard stay as they are). The direct send stays a documented later step, allowed only after rollout phase P2 shows an Orca call works from inside a hook, with one message per task, and with the contract and launch-guard changes it needs; it needs the owner's go at that time. Answer 3 (the API-error companion hook that retries the worker) is unchanged by this.
