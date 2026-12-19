# Diff Analysis: spec Comparison (issue 950 worker Stop hook)

## Metadata

- Generated: 2026-11-30T20:12:00Z
- Variants compared: 3 (A = architect, 116 lines; B = analyzer, 100 lines; C = backend, 92 lines; blind labels, input order)
- Total differences found: 29 (structural 3, content 13, contradictions 5, unique 12 (not counted in the debate denominator), shared assumptions 3 promoted)
- Debate denominator (S + C + X + A) = 24
- Categories: structural (3), content (13), contradictions (5), unique (12), shared assumptions (3)

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity |
|---|---|---|---|---|---|
| S-001 | Organizing model | Three layers (resolvers, ordered exception table E1-E9, decision core) | Signal tables I1-I4 and D1-D3 with false-positive and false-negative columns | Backend contract: input/output fields, state layout, lock, logs | Medium |
| S-002 | Citation style | Inline `file:line` and evidence-file line numbers | Inline `file:line`, opening "Evidence read" list | Bracket tags [A] to [I] resolved in a list at the end; few line numbers | Low |
| S-003 | Acceptance mapping and open questions | Table; 4 open questions | List; 5 open questions | Numbered list; 1 paragraph of open questions | Low |

## Content Differences

| # | Topic | Variant A approach | Variant B approach | Variant C approach | Severity |
|---|---|---|---|---|---|
| C-001 | Identity sources | Env handle + first user entry preamble + `dispatch-show` row; all must agree | Four signals: no `agent_id`; env handle AND `CLAUDE_CODE_SESSION_ID` equals payload `session_id`; preamble; `dispatch-show` | Valid payload without `agent_id`; one preamble in a real user event; handle + `dispatch-show` with matching dispatch and active generation | Medium |
| C-002 | Delivery-state sources | Orca row plus transcript tail (done_sent, ask_state, fenced_seen); the more permissive answer wins | D1 Orca row, D2 transcript `worker_done` tool call, D3 transcript ask; any yes allows | Structured tool invocation plus matching result; a send without a successful receipt is unknown (allow) | Medium |
| C-003 | Block counter storage | `<sid>.count` plain file plus per-ask marker file | `<sid>.count` plain file | `sha256(session)/state.json` plus lock directory, atomic replace with fsync, event-key idempotency | Medium |
| C-004 | Mode resolution and kill switch | Env `SC_WORKER_STOP_GUARD`, then mode file, default `log` | Env `SUPERCLAUDE_WORKER_STOP_GUARD`, then mode file, a `disabled` file forces off, default `log` | Mode file only, no env var; absent means log-only | Medium |
| C-005 | Timeouts | hooks.json 5 s; Orca call `timeout 3`; worst case about 3.5 s | hooks.json 6 s; Orca call `timeout 3` | hooks.json 3 s; Orca call 1 s wall, 2 s total, transcript scan cap 4 MiB | Medium |
| C-006 | Installer and test edits | Names `_FRESHNESS_SCRIPTS`; finds that `tests/cli/test_install_hooks.py:999` breaks; new `tests/hooks/test_worker_stop_guard.py` | Names `_SCRIPTS` (wrong); extends tests; new hook test file | Names `_FRESHNESS_SCRIPTS`; extends tests; new hook test file | Medium |
| C-007 | Block message | Two sentences; separate wording for a timed-out ask | Three lines; mentions writing a handoff file first | One sentence; no ids | Low |
| C-008 | Hook I/O contract | Prints decision JSON, exit 0; input fields partly named | Same; fields partly named | Exact input fields read, ignores `last_assistant_message`, never mixes JSON with exit 2 | Medium |
| C-009 | Log contents | Facts from each resolver, verdict, elapsed ms; rotate at 1 MiB | Each signal yes/no/unknown, Orca call duration | Fixed field list; no transcript text, tokens or report contents; rotate keeping one prior file | Low |
| C-010 | Promotion to enforce | Phases P1 log, P2 live Orca run, P3 owner switches | Zero would-block lines on person, coordinator and settled sessions over an owner-set window, plus live check | Owner approval after live tests of normal, omitted completion, timeout, S6, coordinator and person sessions | Medium |
| C-011 | Contract change | None; optional worker marker later | None for v1; optional marker later (asked as owner question) | None; marker only as a separately designed NEW WC-18 | Low |
| C-012 | Who flips the mode, worker self-disable | Open question; nothing mechanical prevents a worker writing `off` | Spec forbids it by text (WC-9 reasoning) | Hook never flips; owner or maintainer only | Medium |
| C-013 | Preamble spoof hardening | Only the first user entry, 256 KiB bound | First user entry, 64 KiB head and 256 KiB tail bounds; I4 defeats a pasted preamble | Only an actual user-message event; ignore quoted examples, assistant text, tool output; more than one candidate means unknown | Medium |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact |
|---|---|---|---|---|---|
| X-001 | Timed-out ask (coordinator evidence 1) | Block once per message ID with a "resume that same ID" reason | Block once with a resume reason | Allow silently; record the message ID once for the coordinator | High |
| X-002 | S6 handoff detection | Typed interrupt text AND a handoff file written in that turn | Interrupt text OR a handoff file newer than the last user entry | Interrupt text AND a handoff file naming the same Task and Dispatch IDs | Medium |
| X-003 | Invalid or unreadable mode value | Counts as `log` | Not stated | Counts as `off` | Medium |
| X-004 | Name of the installer script list | `_FRESHNESS_SCRIPTS` (`install_hooks.py:42`, verified) | `_SCRIPTS` (verified wrong; the seed brief and enrichment repeat the same slip) | `_FRESHNESS_SCRIPTS` | Low |
| X-005 | Session block cap | 3 per session | 2 per session | 1 per session, lifetime | Medium |

Evidence: X-001 A "Ask timeout and resume", B "Delivery state D3", C "Exceptions". X-002 A E8, B "S6 handoff", C S6 bullet. X-003 A "Log-only rollout", C "Log-only rollout". X-004 `src/superclaude/cli/install_hooks.py:42` and `:269`.

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | A | Ordered exception table plus resolver layer, so a new identity source or exception is one function and one row; version line | High |
| U-002 | A | Finds that `tests/cli/test_install_hooks.py:999` asserts `settings["hooks"]["Stop"] == [user_stop]` against the real hooks.json and breaks once `Stop` is registered (verified); `:1184` still holds | High |
| U-003 | A | Test that the script never touches `~/.claude/state/launch-level/` | Medium |
| U-004 | A | Names the S3 idle-sweep interaction and the S4/Autocompact false-block risks | Medium |
| U-005 | B | Per-signal false-positive and false-negative analysis with the action on doubt | High |
| U-006 | B | Requires `CLAUDE_CODE_SESSION_ID` to equal the payload `session_id` | Medium |
| U-007 | B | Says the preamble regex must be copied from a live dispatch before implementation | Medium |
| U-008 | B | Promotion rule: zero would-block lines on non-worker and settled sessions | Medium |
| U-009 | C | Lock directory, fsync atomic replace, reserve-before-emit counter, event-key idempotency, crash behavior | High |
| U-010 | C | Never mix JSON block with exit 2 or `additionalContext`; read only named fields | Medium |
| U-011 | C | Multiple candidate dispatches mean unknown; consumer generation must be consistent | Medium |
| U-012 | C | Log excludes transcript text and tokens; ask message ID recorded for coordinator inspection | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|---|---|---|---|---|---|
| A-001 | `orca` is on the hook subprocess PATH and `dispatch-show --task <id> --from <own handle>` works from a hook, inside its time budget. (A worker's own shell was observed to run it successfully; the hook shell is not observed.) | All three use the call | UNSTATED | High: if false, identity is always unknown and enforce never fires | Promoted |
| A-002 | The current dispatch preamble is the first user entry of the transcript. The preamble text itself says a coordinator re-engages a settled worker "with a fresh preamble + TASK block ... as new input", so a re-engaged worker's current preamble is NOT the first entry | A and B read the first entry; C uses "one" preamble and treats several as unknown | CONTRADICTED | High: a re-engaged worker is never guarded (A, B) or becomes unknown (C) | Promoted |
| A-003 | `transcript_path` is readable and already holds the final tool calls and results of the turn when Stop fires, in a stable JSONL shape | All three scan the transcript | UNSTATED | High: a lagging file gives a false "no worker_done" and a false block | Promoted |

STATED (not promoted): the hook's block actually continues an unattended worker (none run live; all three gate enforce on a live check); `jq` may be missing, so allow; the Orca call may fail, so allow.

## Summary

- Total structural differences: 3
- Total content differences: 13
- Total contradictions: 5
- Total unique contributions: 12
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 3 listed, CONTRADICTED: 1)
- Highest-severity items: X-001, A-001, A-002, A-003, U-001, U-002, U-005, U-009
