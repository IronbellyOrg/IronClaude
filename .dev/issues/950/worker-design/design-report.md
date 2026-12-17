# Design: worker Stop guard (issue 950), architecture specification

| Field | Value |
|---|---|
| Command | `/sc:design .dev/issues/950/worker-spec/merged-requirements.md --type architecture --format spec --unattended --report-dir .dev/issues/950/worker-design` |
| Target | `.dev/issues/950/worker-spec/merged-requirements.md` (the requirements spec, status partial) |
| Date | 2026-11-30 |
| Status | Complete as a design; not approved (unattended run). Items still open or gated are in sections 11 and 12 |

Grounding: index_state: fresh, checked_at 2026-11-30T20:43:10Z, access: mcp, tools used: `codegraph_status`, `codegraph_files`, `codegraph_node` (symbolsOnly), `codegraph_callers`, `codegraph_impact`. Every `file:line` below was confirmed by reading that range; a graph row alone is never a citation.

Sections: 1 Scope and rules of this run; 2 Existing structure (verified); 3 Architecture; 4 Interfaces; 5 Data model; 6 Decision logic and scenarios; 7 Packaging, installer and tests; 8 Failure modes; 9 Work packages; 10 Traceability; 11 Decisions carried to the owner; 12 Verification status.

Naming note: labels K1 to K11 are components of this design, E1 to E8 and B1 and B2 are the allow rules and block causes of the requirements spec, W0 to W7 are work packages, INV-nnn are items of the invariant probe in `.dev/issues/950/worker-spec/nested/adversarial-1/adversarial/invariant-probe.md`.

## 1. Scope and rules of this run

- **What is designed:** the structure of a `Stop` hook script that blocks a dispatched Orca worker from ending a turn without `worker_done`, or with an abandoned `ask`; its installer and packaging; its tests; and the boundary of a second, coordinator-side work item. Every rule it implements comes from the requirements spec (`merged-requirements.md`); this report adds components, interfaces, data layouts, ordering, failure handling, work packages and traceability.
- **What is not produced:** no implementation code (this command forbids it under `--unattended`), no change to existing architecture, no commit, push, install or GitHub write. The only config snippet is the `hooks.json` registration entry in section 7, which is data, not code.
- **Consent:** under `--unattended` consent is never assumed. Nothing here is approved; every owner decision stays open in section 11 with a design default.
- **Plan approval line in the brief:** the brief carries a `Plan approval:` line (WC-17). That rule applies to the issue pipeline's Plan stage, whose plan files are hashed with `superclaude issue-pipeline plan-hash`. This command writes a design report, not a plan, so there is no plan file to hash and no approval ask was made. The coordinator decides whether this design needs an approval gate.
- **Inputs read:** the requirements spec; `src/superclaude/hooks/hooks.json`; `src/superclaude/cli/install_hooks.py`; `src/superclaude/cli/eval/hook_adapter.py`; `Makefile` (verify-sync); `tests/cli/test_install_hooks.py`; `tests/cli/test_verify_sync_hooks.py`; `tests/hooks/test_launch_level_guard*.py`; `src/superclaude/hooks/scripts/launch-level-guard.sh`; the worker contract (source copy); Orca CLI help for `ask`, `dispatch-show`, `worker-list`.

## 2. Existing structure (verified by Read)

| Area | Fact | Where |
|---|---|---|
| Registrations | `hooks.json` has `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `SubagentStart`, `SubagentStop`; no `Stop`. The launch guard is registered under `UserPromptSubmit` and `PreToolUse` with timeout 5 | `src/superclaude/hooks/hooks.json:3,44,84,136,159,179`; guard timeout `:119-122` |
| Script list | `_FRESHNESS_SCRIPTS` lists every script copied to `~/.claude/hooks/`; `make verify-sync` fails when `src/superclaude/hooks/scripts/*.sh` and `*.js` differ from it | `src/superclaude/cli/install_hooks.py:42`; `Makefile:307-326` |
| Merge | `_merge_settings` loops over every event key of the source `hooks.json`, creates the event list when absent, and treats a registration as framework-owned only by its command string (`_owns_registration`, `_owns_command`), never by matcher; an owned registration is skipped unless `--force` | `install_hooks.py:303`, `:386-424`, `:128-144` |
| Callers of the installer | `install` (`src/superclaude/cli/main.py:46`) and `update` (`main.py:356`); importers: `doctor.py`, `main.py`, `install_user_setup.py` | codegraph, 3 files |
| Eval HOME | `deploy_hooks_to` runs the same installer into a per-eval HOME, so a new framework hook is also deployed into every eval HOME | `src/superclaude/cli/eval/hook_adapter.py:59,183` |
| Fail-open style | Sibling hooks exit 0 on anything they cannot judge; the launch guard is the only one that fails closed, and only for bound sessions | comments in `install_hooks.py` script list; `launch-level-guard.sh:4-9` |
| User-level Stop hook | One Orca command hook with timeout 10 sits under `Stop` in `~/.claude/settings.json`; it must keep running | `~/.claude/settings.json:99-105` |
| Tests that touch `Stop` | `:999` asserts `settings["hooks"]["Stop"] == [user_stop]` against the real `hooks.json` (breaks once `Stop` is registered); `:217` and `:1184` assert only the user entry at index 0 | `tests/cli/test_install_hooks.py:217,999,1184` |
| Test harness | Hook tests feed JSON to the script through helper `_run(payload, tmp_path, script, with_jq)` in `tests/hooks/test_launch_level_guard.py:132`; verify-sync tests mutate real files in place and must not run under xdist | `tests/hooks/test_launch_level_guard.py:132`; `tests/cli/test_verify_sync_hooks.py:1-30` |

Reuse decisions: the new hook reuses the guard's numbered-part layout and its session-id pattern idea (`launch-level-guard.sh` `ll_valid_sid`); it does NOT read or write the launch-level store (`~/.claude/state/launch-level/`).

## 3. Architecture

### 3.1 Components

| ID | Component | Responsibility | Reads | Writes |
|---|---|---|---|---|
| K1 | Entry and envelope | Parse stdin, own the 4 s deadline, convert every internal failure into allow (empty stdout, exit 0) | stdin | none |
| K2 | Mode resolver | Return `off`, `log` or `enforce` plus `mode_source` | mode file, env `SUPERCLAUDE_WORKER_STOP_GUARD` | none |
| K3 | Cheap filters | `stop_hook_active`, `agent_id`, mode `off`, missing `ORCA_TERMINAL_HANDLE` | payload, env | none |
| K4 | Identity resolver | Produce `{task_id, dispatch_id, generation}` or `unknown` | transcript (preamble windows), Orca client | none |
| K5 | Orca client | Two bounded calls: `dispatch-show`, `worker-list` | Orca CLI | none |
| K6 | Delivery resolver | Produce `done_receipt`, `ask_state`, `fenced_seen`, `interrupt_seen`, `handoff_written` | Orca row, transcript tail | none |
| K7 | Exception table | Ordered allow rules E1 to E8 | resolver facts, state | none |
| K8 | Block-cause evaluator | B1 and B2, combined into one reason | delivery facts | none |
| K9 | State store | Per-dispatch lock, counter, event key | state dir | state dir |
| K10 | Decision log | One JSON line per event key | all facts | `decisions.jsonl` |
| K11 | Block emitter | The single JSON block on stdout | decision | stdout |

### 3.2 Control flow (order is part of the design)

Cheap checks run first so that the common non-worker Stop costs no process spawn:

1. K1 starts the deadline; malformed input means allow.
2. K3: `stop_hook_active` true: allow (E1), no write.
3. K3: `agent_id` present: allow (E2), no write.
4. K2: mode `off`: allow (E3), no Orca call, no write.
5. K3: `ORCA_TERMINAL_HANDLE` empty: allow, **zero writes**. This protects person sessions outside Orca and every eval HOME.
6. K4 and K5: identity. Any miss: allow (E4) and log `identity_unknown:<source>` (the only logged path before identity is verified).
7. K6: delivery facts; K7 evaluates E5 (settled), E6 (fenced), E7 (S6), E8 (cap).
8. K8: if no allow matched, collect B1 and B2.
9. K9: in `enforce` only, reserve a block under the lock; on any reservation failure allow.
10. K10 logs the decision; K11 emits the block only in `enforce`.

Fail-open envelope: K1 is the only place that decides "internal failure"; every component returns `unknown` with a closed reason code instead of raising.

### 3.3 Extension seams

A new identity source is one resolver returning the K4 result type, added to the "all present sources agree" list. A new exception is one K7 row. A new block cause is one K8 row. K2, K9, K10 and K11 do not change. The unmerged issue 949 nonce binding, a future Orca env var, or a worker marker would each be a K4 source.

## 4. Interfaces

### 4.1 Hook I/O (K1 and K11)

| Direction | Contract |
|---|---|
| stdin | One JSON object. Read only `session_id`, `transcript_path`, `stop_hook_active`, `agent_id` (optional), `hook_event_name`. Ignore `last_assistant_message` and unknown fields. Missing or non-boolean `stop_hook_active` is uncertainty: allow |
| stdout, allow, log mode, error | Empty |
| stdout, block | `{"decision":"block","reason":"<text>"}` |
| exit code | 0 on every path; never 2 together with JSON; no `additionalContext` |
| Orca messages | None: no `send`, `ask`, `check`, heartbeat or `status` from the hook |

### 4.2 Result type shared by every resolver

Each resolver returns `value` (`yes`, `no` or a typed payload) or `unknown`, plus a closed `reason_code`. `unknown` is never converted into `no`. The decision core treats any `unknown` that an allow rule or a block cause depends on as allow.

Closed reason codes (new names, labelled NEW): `ok`, `payload_malformed`, `handle_absent`, `preamble_absent`, `preamble_ambiguous`, `orca_exit_nonzero`, `orca_timeout`, `orca_json_bad`, `orca_row_mismatch`, `transcript_unreadable`, `transcript_incomplete`, `generation_changed`, `lock_contended`, `state_corrupt`, `cap_reached`, `mode_invalid`, `deadline`, `log_failed`.

### 4.3 Orca client (K5)

| Call | Arguments | Fields used | Bound |
|---|---|---|---|
| Row by task | `orca orchestration dispatch-show --task <task_id> --from <handle> --json` | `dispatch.status`, `dispatch.assignee_handle`, `dispatch.id`, `dispatch.consumer_generation`, `dispatch.completed_at`, `dispatch.capability_revoked_at`, `dispatch.task_id` | 3 s, stdout at most 64 KiB, no retry |
| Row by handle (fallback) | `orca orchestration worker-list --limit 20 --json`, pages by `page.nextCursor`, at most 3 | `workers[].agentTerminalHandle`, `.dispatchId`, `.taskId`, `.dispatchStatus` | 3 s per call, stdout at most 256 KiB, no retry |

Rules: success is exit 0 with `ok: true`; any other outcome is `orca_*` and the caller allows. The hook never calls `check` (it consumes mail) or `task-list` (refused for a worker). It never filters `worker-list` by `--terminal-state active`: a worker a person typed into reports `retained`. The resume command shown to a worker is `orca orchestration ask --resume <message_id>` (Orca CLI help for `ask`). All field names are observed from a worker shell on 2026-11-30; a hook shell is not observed (GATED, section 12).

### 4.4 Transcript reader (K4 and K6)

| Operation | Window | Output |
|---|---|---|
| Preamble candidates | Tail 256 KiB, then head 64 KiB | Latest candidate `{task_id, dispatch_id, entry_ref}` from real user-message entries only; tool results, compaction summaries and quoted text excluded; none or unreadable: `preamble_absent` |
| Delivery facts | Tail 256 KiB, latest turn only | `done_receipt` (a `worker_done` tool call with a matching successful result), `ask_state` (`none`, `pending:<message_id>`, `answered`), `fenced_seen`, `interrupt_seen` and `handoff_written` within the last 16 entries, `last_entry_ref` |

The entry shapes and field names of the transcript are UNVERIFIED; work package W0 captures fixtures before any parser is written. `message_id` is accepted only when it matches a strict ID pattern (letters, digits, underscore, hyphen) taken from a tool result, never from free text, and is placed into the reason only after that check.

### 4.5 State store (K9)

| Operation | Input | Outcome |
|---|---|---|
| `open` | dispatch ID | State directory created with 0700 (files 0600), symlinks and foreign owners rejected: `ok`, or `state_corrupt` |
| `reserve` | dispatch ID, event key, cause set | Under the lock: `reserved` (blocks+1 persisted with fsync before output), `capped` (already 2), `duplicate` (event key seen), `contended`, `corrupt`. Only `reserved` lets K11 print |
| `release` | none | None exists: an uncertain emission is never refunded |

### 4.6 Block reason templates (K11)

Two sentences, no ids by default. B1: the Orca task is still open; continue the `Command:` chain, or send `worker_done` per WC-5, or ask the coordinator through the preamble's `ask`; if `worker_done` was already sent, reply with one line and stop, never send it twice. B2: the ask `<message_id>` is still pending; resume it with `orca orchestration ask --resume <message_id>` and do not ask again. Both causes in one Stop event: one reason joining both. Handoff hint only when this turn's prompt is the S6 interrupt. The reason is composed from templates and the validated ID only; transcript text is never quoted.

## 5. Data model

All paths are under `~/.claude/state/worker-stop/` (NEW). The existing launch-level store is not touched.

| Path | Type | Content | Written by | Retention |
|---|---|---|---|---|
| `mode` | file, one word | `off`, `log` or `enforce` | owner or maintainer only | permanent |
| `decisions.jsonl` | append-only log | One row per event key (schema below) | K10 | rotates at 1 MiB, one prior file kept |
| `dispatch/<dispatch_id>/state.json` | file | `version`, `task_id`, `dispatch_id`, `first_generation`, `blocks` (0 to 2), `last_event_key`, `ask_ids_blocked` (list) | K9 | removed after 14 days, at most 20 per run |
| `dispatch/<dispatch_id>/events.jsonl` | log | event keys seen | K9 | with the directory |
| `dispatch/<dispatch_id>/lock/` | directory | created atomically; holds a timestamp | K9 | removed on exit; a lock older than 10 s is removed once by atomic rename |

`decisions.jsonl` row fields: `version`, `time`, `session_id`, `task_id`, `dispatch_id`, `mode`, `mode_source`, `mode_file_mtime`, signals as `yes`/`no`/`unknown` (identity, settled, fenced, pending_ask, interrupt), `decision` (`allow`, `would-block`, `block`), `reason_code`, `blocks`, `elapsed_ms`, `orca_exit`, `ask_message_id`, `env_session_id`, `payload_session_id`. No transcript text, tokens or report contents.

Event key: hash of the dispatch ID and `last_entry_ref`; a repeated key neither logs nor blocks again. Keys are per dispatch, so a re-engaged worker (new dispatch ID) gets a fresh cap of 2 and a fresh directory; a generation change on the same dispatch only allows and logs `generation_changed`.

Mode file semantics (design of requirement R-11): the account-wide `mode` value `off` always wins; otherwise env, then the file's other values, then `log`; an invalid or unreadable value is `log`. In `off` the hook performs no Orca call and no write.

## 6. Decision logic and scenarios

### 6.1 Allow rules (K7, first match wins) and block causes (K8)

| # | Allow rule | Facts it needs | Cost |
|---|---|---|---|
| E1 | `stop_hook_active` true | payload | none |
| E2 | `agent_id` present (defensive; Stop does not carry it) | payload | none |
| E3 | mode `off` | mode file, env | one file read |
| E4 | identity unknown or not a worker (person, coordinator, eval sessions) | handle, preamble, Orca row | up to 2 Orca calls, only after the cheap filters |
| E5 | settled: receipted `worker_done`, or Orca row terminal or `completed_at` set | delivery facts | transcript tail |
| E6 | fenced: `fenced_seen` or `capability_revoked_at` set, or generation changed | delivery facts | none extra |
| E7 | S6: typed coordinator interrupt AND a later handoff write naming the same Task ID and Dispatch ID, within the last 16 entries | transcript | none extra |
| E8 | cap: 2 blocks already reserved for this dispatch | state | state read |

| # | Block cause | Condition when no E-rule matched |
|---|---|---|
| B1 | worker stopped without report | no receipted `worker_done` and `ask_state` is `none` or `answered` |
| B2 | abandoned ask | `ask_state` is `pending:<message_id>` and that ID is not yet in `ask_ids_blocked` |

An ask whose command is still running produces no Stop event, so it never reaches this table. This replaces the earlier "pending ask is permitted" rule (coordinator addendum, issue 468 case).

### 6.2 Scenarios the design must satisfy

| # | Scenario | Path through the flow | Result |
|---|---|---|---|
| 1 | Person session in an Orca terminal | handle set; no preamble (or Orca row has no matching assignee) | E4, logged `identity_unknown`, allow |
| 2 | Person session outside Orca, eval HOME | handle empty | allow, zero writes |
| 3 | Coordinator session | handle set; no dispatch preamble | E4 allow |
| 4 | Worker stops mid-chain, no report | identity verified, no receipt, no ask | B1: log mode logs `would-block`; enforce blocks once |
| 5 | Issue 468 case: ask timed out, worker printed a summary and stopped | identity verified, `pending:<id>` | B2: block with the resume command, once per ID |
| 6 | Worker sent `worker_done` | receipt or Orca row terminal | E5 allow |
| 7 | Coordinator fenced the worker (`consumer_fenced`) | `fenced_seen` or revoked | E6 allow |
| 8 | Coordinator asked for a handoff, worker wrote it and stopped | interrupt and later handoff naming both IDs | E7 allow |
| 9 | Re-engaged worker (new dispatch) | latest preamble names the new dispatch; Orca row matches | fresh directory, fresh cap of 2 |
| 10 | Worker already blocked twice | E8 | allow, `cap_reached` logged |
| 11 | Block just issued, worker continues, then stops again in the same chain | E1 | allow, not counted |
| 12 | Lagging transcript: `worker_done` sent but not yet in the tail | no receipt, Orca row may still say dispatched | B1 fires; the reason text tells the worker not to send it twice; GATED on the Stop-time capture |
| 13 | Orca CLI missing, slow or malformed | K5 returns `orca_*` | allow |
| 14 | Owner writes `off` | K2 | E3 allow, no Orca call |

### 6.3 Timing budget

hooks.json timeout 5 s; K1 deadline 4 s covering parse, Orca, lock, fsync and log; each Orca call at most 3 s; no retries. A person-session Stop with no handle costs one process start and one stdin parse. Measured from a worker shell on 2026-11-30: `dispatch-show` about 200 ms and 1.5 KB, `worker-list --limit 20` about 230 ms and 55 KB. A hook shell is unmeasured (P1 logs `elapsed_ms`).

## 7. Packaging, installer and tests

### 7.1 Files

| File | Change |
|---|---|
| `src/superclaude/hooks/scripts/worker-stop-guard.sh` (NEW) | The hook; executable bit set by the installer after copy (`install_hooks.py` module docstring) |
| `src/superclaude/hooks/hooks.json` | New top-level event `Stop` with one registration: type `command`, command `~/.claude/hooks/worker-stop-guard.sh`, timeout 5. The other events are unchanged |
| `src/superclaude/cli/install_hooks.py` | Add `"worker-stop-guard.sh"` and a comment to `_FRESHNESS_SCRIPTS` (`:42`); no merge-code change |
| `tests/cli/test_install_hooks.py` | Rewrite the assertion at `:999`; recheck `:217` and `:1184`; add coexistence, idempotence and `--force` tests with an Orca-shaped user `Stop` hook |
| `tests/cli/test_verify_sync_hooks.py` | Add a case that the new script is listed (V3-style) and that dropping it from the list is reported |
| `tests/hooks/test_worker_stop_guard.py` (NEW) | Behaviour table below |
| `.claude/hooks/worker-stop-guard.sh` | Produced by `make sync-dev` only; never staged |

### 7.2 Why the merge needs no code change

`_merge_settings` creates `hooks.Stop` when absent (`:389`) and treats a registration as framework-owned only when a command equals a managed command (`_owns_command`, `:128-134`). The user-level Orca Stop hook has a different command, so it is kept, and a second install finds the framework entry already owned and skips it (`:422-424`). Two consequences to test: the existing `Stop` list stays first; an Orca-shaped hook and ours coexist after two installs and after `--force`.

### 7.3 Blast radius (codegraph impact plus reads)

Registering a new event changes what `install_hooks` writes for every caller: `install` and `update` in `main.py`, and `deploy_hooks_to` for each eval HOME (`hook_adapter.py:183`). The hook is a no-op without `ORCA_TERMINAL_HANDLE` and writes nothing then, so eval HOMEs are unaffected. Tests reviewed: `tests/cli/test_install_hooks.py:999` fails by construction (real `hooks.json`, whole `Stop` list); `:1176-1227` compare per event against `_real_source_hooks()`, so they keep passing; `:161` and `:572` assert the event key set but run against the `fake_source_hooks` fixture, so they are unaffected; `tests/cli/eval/test_hook_adapter.py:113-121` only asserts that freshness scripts were deployed. The other test files that import the installer (`test_install_retired_mcp.py`, `test_eval_context.py`, `test_home_isolation_extend.py`, `test_expect_primitives.py`, `test_symlink_attacks.py`, `test_expect_jsonl.py`) were not read: UNVERIFIED, run the whole `tests/cli` and `tests/hooks` folders in W5.

### 7.4 Behaviour tests for the hook (`test_worker_stop_guard.py`)

The harness feeds one JSON payload on stdin and a fake `orca` executable on PATH, as `_run` does for the launch guard; transcripts are fixtures captured in W0.

| Group | Cases |
|---|---|
| Cheap filters | `stop_hook_active`; `agent_id`; mode `off` makes no Orca call; no handle writes nothing (assert an empty state directory) |
| Identity | latest preamble wins; first-entry-only fails; pasted preamble fails against the Orca row; two preambles; none; fallback through `worker-list`; assignee mismatch |
| Delivery | receipt present; send without receipt; failed send; ask pending; ask answered; `consumer_fenced` in the tail; revoked row; generation changed |
| Exceptions | S6 with both conditions; interrupt without file; file without interrupt |
| Blocks | B1; B2 with resume command and strict ID pattern; both causes in one reason; one block per ask ID |
| State | cap of 2; fresh dispatch fresh cap; log mode never reserves; reserve-before-emit with a crash between; lock contention; stale lock removal; corrupt state allows; 14-day cleanup bound |
| Mode | env `enforce` with file `off`; invalid file value; env invalid |
| Robustness | no `jq`; Orca timeout, nonzero exit, bad JSON; huge transcript; unreadable transcript; deadline exceeded; malformed stdin; output is empty or exactly one JSON object with exit 0 |
| Isolation | the script never touches `~/.claude/state/launch-level/` |

## 8. Failure modes

| Failure | Component | Handling | Residual risk |
|---|---|---|---|
| Orca CLI absent from the hook's PATH | K5 | `orca_exit_nonzero`, allow, logged | Enforce never fires; GATED on P2 `orca_exit=0` |
| Transcript format drift | K4, K6 | `preamble_absent`, allow; unknown rate watched in the log | Silent loss of coverage |
| Transcript lags at Stop | K6 | B1 may fire although `worker_done` was sent; message says never send twice; Orca row is checked first | One extra turn (GATED capture) |
| Lock holder killed at the 5 s timeout | K9 | Stale lock removed once after 10 s; otherwise allow | One missed block |
| Crash after reservation, before output | K9, K11 | Slot spent, no refund | One lost reminder |
| Worker writes `off` to the mode file | K2 | Behavioural ban; mode source and mtime logged | Not a security boundary |
| Coordinator-ordered stop that is not `consumer_fenced` | K7 | Cap bounds the cost to 2 blocks | ACCEPTED (INV-017) |
| Turn never reaches Stop (crash, kill, Ctrl-C, API error, `/exit`) | outside the hook | Coordinator sweep (S3, S6, S8, S9, S12) | ACCEPTED (INV-018) |
| After the cap the worker stops again | K7 | Hook sends nothing | ACCEPTED (INV-019); owner question 4 |
| Parallel user-level Orca Stop hook | harness | No dependency on its order or output | Check in P2 |

## 9. Work packages (order and exit checks; no code here)

| WP | Content | Depends on | Exit check |
|---|---|---|---|
| W1 | Skeleton in log mode only: K1, K2, K3, K10, the `hooks.json` entry, `_FRESHNESS_SCRIPTS` entry, rewritten `:999` test, registration tests. The script records, for sessions with a handle, the facts the later packages need: payload field names, whether `orca` is on PATH, which `ORCA_*` and `CLAUDE_CODE_*` variables exist, elapsed time. It cannot block | none | `make verify-sync` clean; `tests/cli` and `tests/hooks` pass; a no-handle Stop writes nothing |
| W0 | Capture fixtures from W1's log and from one live worker run: preamble wording, transcript entry shapes (user message, tool call, tool result, compaction summary, queued interrupt), Stop-time transcript completeness (is the final `worker_done` call and result already in the file when Stop fires?) | W1 | Fixture files in `tests/hooks/fixtures/` (path to be confirmed against the existing folder); answers to INV-007, INV-009, INV-013 recorded |
| W2 | Identity (K4, K5) with all identity tests | W0 | Scenarios 1, 2, 3, 9, 13 pass; hook-shell `orca_exit=0` observed |
| W3 | Delivery (K6) and exception rules E5 to E7 | W0, W2 | Scenarios 6, 7, 8, 12 pass |
| W4 | State store, cap, block causes, emitter (K8, K9, K11); enforce path behind mode | W2, W3 | Scenarios 4, 5, 10, 11, 14 pass; reserve-before-emit crash test passes |
| W5 | Full installer and verify-sync test set; run all of `tests/cli` and `tests/hooks`; `make sync-dev`, `make verify-sync`; nothing under `.claude/` staged | W1 to W4 | Whole folders pass |
| W6 | P2 live matrix (requirements section "Phases and promotion gate"): positive control, negative controls, ask timeout and resume, S6, coordinator sweep during a block, parallel Orca Stop hook | W5 | Log shows the controls; owner sets the window |
| W7 | Second work item (outside the hook), its own plan, see 9.1 | owner go | Separate plan approved |

W1 is first on purpose: the live facts the design could not observe (hook-shell PATH, environment, transcript completeness) only appear once a hook runs, and a log-only hook with no blocking path is safe to ship.

### 9.1 Second work item: answer delivery to an idle worker (design boundary only)

| Part | Design | Open |
|---|---|---|
| Post-reply check | After each reply the coordinator reads the worker's screen within 60 s and classifies it | Which coordinator step owns the 60 s timer: UNVERIFIED |
| Idle classifier | Idle only when there is no spinner and no `esc to interrupt`; an empty `❯` row alone is not idle; grey suggestion text, placeholder and typed text all read as `❯ <text>`; a dialog shows its own text. Never type into a busy, S11 or S4 session (issue 942 captures D1 to D8) | Whether a screen read can ever prove idle for a non-empty `❯` row |
| Nudge | Type the answer once (the L2 nudge) instead of waiting for the 5-minute A3 step | Contract wording change |
| Sweep flag | `/sc:sweep` flags a worker that is idle while an ask of it has an unacknowledged answer | Which script computes the report: UNVERIFIED (`src/superclaude/skills/sc-sweep-protocol/` holds only `SKILL.md`) |
| Files | `src/superclaude/core/WORKER-CONTRACT.md` ("Answers and acks" A1 to A4, the S5 row), the sweep protocol, coordinator guidance | Needs the owner's go; contract edits are not part of the hook |

## 10. Traceability

| Requirement (acceptance row) | Components | Tests |
|---|---|---|
| 1 Blocked once with a short reason; ask only protected while running | K7, K8, K11, 6.1 B1 and B2 | Blocks, Exceptions groups |
| 2 Person, subagent, settled, fenced, handoff allowed | K3, K4, K7 E2, E4 to E7 | Cheap filters, Identity, Exceptions |
| 3 `stop_hook_active`, one block per chain, persisted cap | K3 E1, K9, E8 | State group |
| 4 Additive idempotent install beside the Orca hook | `hooks.json`, `_FRESHNESS_SCRIPTS`, `_merge_settings` | `test_install_hooks.py` additions and `:999` rewrite |
| 5 Log first, kill switch, live verification | K2, K10, W1, W6 | Mode group, P2 matrix |
| 6 Timed-out ask blocked once with the resume command | K6, K8 B2, K9 `ask_ids_blocked` | Blocks group, scenario 5 |
| 7 Reply to an idle worker followed by a screen check | Second work item (9.1) | Not met by the hook; separate plan |

## 11. Decisions carried to the owner (design default in bold)

| # | Question | Design default | What a different answer changes in this design |
|---|---|---|---|
| 1 | Who flips to `enforce`, and over what window | **Owner or named maintainer, window set by the owner** | A script flip needs a flip procedure and a verifier for the "never written by a worker" rule (K2, section 5) |
| 2 | Worker-written marker or unchanged contract | **Unchanged contract** | A marker adds one K4 resolver and one K6 source; identity and delivery become certain for marked workers |
| 3 | Companion `StopFailure` hook | **No** | A second script, a second `hooks.json` event and an installer entry |
| 4 | Cap-reached signal visible to the coordinator | **No (log only)** | The no-send rule changes: one new sender and one new Orca message type |
| 5 | Exception for a coordinator-ordered stop that is not fenced | **No (cap of 2 bounds it)** | One more E-row and a marker the coordinator writes |
| 6 | File `off` beats env `enforce` | **Yes** | The K2 order flips, and a file `off` stops being a reliable kill switch for a session started with `enforce` |

## 12. Verification status

| Class | Items |
|---|---|
| Verified by Read (file:line above) | hooks.json events and guard timeout; `_FRESHNESS_SCRIPTS`, ownership functions, merge loop; verify-sync check; `hook_adapter.deploy_hooks_to` and its import; the `:999`, `:217`, `:1184`, `:161`, `:572`, `:1227` assertions; `_run` harness; the Orca CLI help for `ask`, `dispatch-show`, `worker-list`; the user-level Orca Stop hook entry |
| EVIDENCE (observed 2026-11-30 from a worker shell) | `dispatch-show` and `worker-list` field names, status `dispatched`, generation 1, latency, sizes, `retained` terminal state |
| GATED (enforce stays blocked) | Orca calls and environment inside a hook subprocess; transcript completeness at Stop time; transcript entry shapes; a live positive control and four negative controls; coexistence with the Orca Stop hook and parallel Stop hooks |
| UNVERIFIED | Whether Orca updates `status` or `completed_at` at `worker_done`; the exact preamble wording; whether Stop fires on an API-error halt (likely `StopFailure`); the sweep report's source file; the unread installer-importing test files listed in 7.3; whether `~/.claude/WORKER-CONTRACT.md` (359 lines, installed) and the source copy (375 lines) differ in any rule this design cites (they differ in S12 and API-error continuation, which this design only names) |
| Design additions beyond the requirements spec | No-handle path writes nothing; closed reason codes; cheap-filter order; eval-HOME blast radius; W1 log-only skeleton first; strict ID pattern before an ID enters a reason; per-dispatch directory keyed by dispatch ID |
