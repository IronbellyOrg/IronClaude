# Variant 1 (architect): worker Stop guard for issue 950

Persona: architect. Bias: one small script whose decision core never changes when a new identity source or a new exception is added.

## Decision summary

Ship NEW `~/.claude/hooks/worker-stop-guard.sh`, registered under a new `Stop` key in `src/superclaude/hooks/hooks.json` (today no `Stop` key exists; the file ends with `SubagentStop`, `hooks.json:179-190`). The script has three layers, copied from the launch guard's numbered-part layout (`launch-level-guard.sh:8-9`):

1. **Resolvers** gather facts: identity, delivery state, mode. Each returns a value or `unknown`; none decides.
2. **Exception table**: an ordered list of allow rules, one shell function each, each returning `allow:<code>` or nothing.
3. **Decision core**: `unknown` anywhere means allow; any allow rule wins; otherwise the verdict is `would-block` in log mode or `block` in enforce mode.

Every run appends one JSON line to a NEW log, so log-only measures exactly what enforce would do. A new identity source or exception is one function plus one table row; the core never changes.

## Worker identity

A session counts as a dispatched top-level worker only when all three sources agree. If any source is missing, the hook allows the stop and logs `identity_unknown:<source>`.

- **S-env (necessary, not sufficient):** `ORCA_TERMINAL_HANDLE` is non-empty. Every Orca agent terminal has it, person-started ones included (`codebase-context.md:15`). It is free, so it runs first.
- **S-preamble:** the first user entry in `transcript_path` carries the Orca preamble with Task ID and Dispatch ID, the contract's own definition (`WORKER-CONTRACT.md:11`). Read bounded to that entry and 256 KiB (NEW constant); only the first entry, because a coordinator's later prompts can quote brief text. The exact wording is UNVERIFIED, so the pattern is one NEW constant `WSG_PREAMBLE_RE` with a fixture test.
- **S-orca (confirmation):** `orca orchestration dispatch-show --task <task_id> --from "$ORCA_TERMINAL_HANDLE" --json` (`codebase-context.md:16`) under `timeout 3`; agrees only when `assignee_handle` equals our handle. Whether a worker's handle may run it is UNVERIFIED; log-only answers that, and a failure means allow.

Not used: `check` (consumes mail, `codebase-context.md:17`); `task-list` (`run_required`, seed brief line 23); the launch-level store, which covers only claim-launched sessions (`launch-level-guard.sh:5-7`) and carries commit and push limits (brief item 3c). The unmerged issue 949 nonce binding, a future Orca env var or a worker marker each fit as one more resolver under the same "all present sources agree" rule.

## Delivery state

The hook reads delivery state from two sources. Neither one consumes anything.

- **Orca row (authoritative when readable):** the same `dispatch-show` result. If `status` is not `dispatched`, or `completed_at` or `capability_revoked_at` is set, the hook allows with `settled` or `fenced`. Whether these fields change after `worker_done` or a fence is UNVERIFIED (`codebase-context.md:28`). The log phase records the raw fields so the mapping can be fixed before enforce.
- **Transcript tail (current turn only, at most 512 KiB, NEW constant):** the hook looks for a Bash tool call whose command runs the orchestration `worker_done`, the preamble's `ask` (open, answered or timed out), or `check`, and for a tool result containing `consumer_fenced`. It records three facts: `done_sent`, `ask_state` (one of `none`, `open`, `timed_out:<message_id>`, `answered`) and `fenced_seen`.

When the sources disagree, the more permissive answer wins. The contract stays unchanged; a WC-18-style worker marker is a future resolver, not a requirement.

## Exceptions and allow-list

The exception table, in order. The first match allows the stop:

| # | Rule | Evidence |
|---|---|---|
| E1 | `stop_hook_active` is true | Claude Code payload (`accuracy-check.md:24`) |
| E2 | Payload carries `agent_id` (subagent stop) | `accuracy-check.md:25`; the hook is not registered under `SubagentStop` either |
| E3 | Mode is `off` | Kill switch |
| E4 | Identity unknown or not a worker (covers person and coordinator sessions) | Identity section; brief item 4 |
| E5 | Settled: `done_sent`, or the Orca row is settled | WC-14 (`WORKER-CONTRACT.md:70`), S10 (`:135`) |
| E6 | `consumer_fenced`: `fenced_seen`, or `capability_revoked_at` is set | WC-12 (`:68`) |
| E7 | Pending ask: `ask_state=open` | WC-14 (`:70`), S5 (`:130`) |
| E8 | S6 handoff: the turn's user prompt is the typed coordinator interrupt and the turn wrote a file under `handoff/` | S6 row (`:131`), WC-15 (`:71`) |
| E9 | Session block cap reached | Loop control |

E8 needs both conditions: WC-15 writes a handoff file after every `Command:` line (`:71`), so a handoff write alone would excuse the mid-chain stop WC-14 forbids. The interrupt pattern ("write your handoff file now", `:131`) is one constant.

**Ask timeout and resume.** `ask_state=timed_out:<id>` blocks once per message ID, telling the worker to resume that same ID through the preamble's `ask` (WC-3, `:64`; brief item 1). A second stop on that ID is allowed and logged.

## Block message and loop/spam control

Enforce mode prints `{"decision":"block","reason":"..."}` on stdout and exits 0. The reason is at most two sentences:

> Orca worker turn ended without `worker_done` and with no open `ask`. Continue the next `Command:` line, or send `worker_done` per WC-5, or ask the coordinator through the preamble's `ask`.

Timed-out ask variant: "Your ask `<id>` timed out; resume that same message ID with the preamble's `ask`, do not create a new one."

Loop controls, each sufficient on its own:

1. E1: `stop_hook_active` always allows, so each stop chain gets at most one block.
2. NEW per-session counter `$HOME/.claude/state/worker-stop/<sid>.count`, with `sid` checked by the same pattern as `ll_valid_sid` (`launch-level-guard.sh:32-34`). The cap is 3 blocks per session (NEW constant). After that, E9 allows and logs `cap_reached`.
3. NEW per-ask-ID marker so each timed-out ask is blocked only once.
4. Claude Code's 8-continuation cap is the outer backstop (`accuracy-check.md:25`).

The hook sends no Orca message, no heartbeat and no `status`. Its only writes are its own state directory and its log.

## Log-only rollout and kill switch

The mode is resolved in this order, and the first hit wins:

1. NEW env var `SC_WORKER_STOP_GUARD`: `off`, `log` or `enforce`.
2. NEW file `$HOME/.claude/state/worker-stop/mode`, holding one word.
3. Default `log`.

Writing `off` to the file disables the hook on the next stop without editing `settings.json`. An invalid value counts as `log`, never `enforce`. The NEW log `$HOME/.claude/state/worker-stop/decisions.jsonl` records time, session id, resolver facts, verdict and elapsed ms, rotated at 1 MiB.

Phases: (P1) ship in `log`; (P2) live Orca run (one worker through settled, open ask, ask timeout, S6 and early stop, plus one person session), log rows checked against the table; (P3) the owner switches to `enforce`. The hook never writes the mode file.

## Installer, hooks.json and tests changes

- `src/superclaude/hooks/scripts/worker-stop-guard.sh` (NEW): `set -u -o pipefail`, `umask 077`, never exit 1 or 2. It exits 0 on every path, matching the fail-open style of its sibling hooks (`install_hooks.py:82-88`). With no jq it allows and logs.
- `src/superclaude/hooks/hooks.json`: add `"Stop": [{"hooks": [{"type":"command","command":"~/.claude/hooks/worker-stop-guard.sh","timeout":5}]}]`. The timeout of 5 matches the launch guard (`hooks.json:120-121`). No change to `SubagentStop`.
- `src/superclaude/cli/install_hooks.py`: append `"worker-stop-guard.sh"` with a comment to `_FRESHNESS_SCRIPTS` (`:42`; the brief's `_SCRIPTS` is this list), which `verify-sync` requires (`:62-64`). No merge change: `_merge_settings` merges any event key and owns registrations by command (`:386-411`), so the Orca Stop hook is kept.
- `tests/cli/test_install_hooks.py`: `:999` asserts `settings["hooks"]["Stop"] == [user_stop]` against the real `hooks.json` (`:969`); it breaks and must assert the user hook kept plus ours exactly once after two installs. Recheck `:1184`. Add an Orca-shaped user Stop hook coexistence test.
- `tests/cli/test_verify_sync_hooks.py`: the script is listed and registered.
- `tests/hooks/test_worker_stop_guard.py` (NEW, next to `tests/hooks/test_launch_level_guard*.py`): one case per E1 to E9, the timed-out ask, the cap, no jq, a stubbed `orca` failing or timing out, an invalid mode value, and a check that the script never touches `~/.claude/state/launch-level/`.
- Run `make sync-dev` and `make verify-sync`. Nothing under `.claude/` is staged.

## Risks and what could break existing agent flows

- **False block on a stop the table misses** (an S4 person prompt, `WORKER-CONTRACT.md:129`, or an `Autocompact` loop). Mitigated by log-only first, the cap and E1.
- **Preamble drift** after an Orca upgrade makes identity `unknown`: the guard weakens silently but never wrongly blocks; the log shows `identity_unknown:preamble`.
- **Parallel Orca Stop hook** (timeout 10): no dependency; our worst case is about 3.5 s.
- **Worker self-disable** by writing `off` to the mode file: nothing mechanical prevents it (owner question 1).
- **S3 sweep**: blocking changes what the coordinator's idle sweep sees (`:128`); check in P2.

## Acceptance-criteria mapping

| Criterion (seed brief success criteria) | Where met |
|---|---|
| Blocked once with a short reason | Decision core, block message, E1 |
| Person, subagent, settled, fenced, handoff, pending-ask allowed | E2, E4 to E8 |
| `stop_hook_active` allows; one block per chain; persisted cap | Loop control 1 and 2 |
| Additive, idempotent install beside the Orca Stop hook, with tests | Installer and tests section |
| Log-only, then enforce, kill switch, live verification | Rollout P1 to P3 |

## Open questions for the owner

1. Who may switch to `enforce`, and is a word in the mode file acceptable as the switch? Should the hook ignore a mode file that the guarded session itself wrote?
2. Is a block once per timed-out ask ID the right answer to brief item 1, or should a timed-out ask be allowed silently and left to the coordinator's A2 to A4 timeline (`WORKER-CONTRACT.md:141-143`)?
3. Are a session cap of 3 and a single `dispatch-show` call per stop acceptable?
4. Should a later issue add a worker-written marker (in the style of WC-18) or an Orca-side env var as a fourth identity source? This design runs without either.
