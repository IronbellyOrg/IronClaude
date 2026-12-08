---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issue950ShrunkSc-20261203-093325
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Issue 950, shrunk scope: one-source worker identity in the log-only hook, and the one-minute screen check in the worker contract

Source: ./source.md
Goal: The log-only hook `src/superclaude/hooks/scripts/worker-stop-guard.sh` logs a session as a worker (identity yes, with task and dispatch ID) only when Orca's `worker-list` shows an open dispatch for this terminal's `ORCA_TERMINAL_HANDLE`, logs unknown for every other outcome, reads no transcript, and still never blocks or prints (R-1 to R-4); and `src/superclaude/core/WORKER-CONTRACT.md` says that after every reply to a worker the coordinator reads that worker's screen within one minute and types a nudge if it is idle (R-5).

## Constraints

- Scope is exactly requirements R-1 to R-6 of `./source.md`. Files this plan may create or edit: `src/superclaude/hooks/scripts/worker-stop-guard.sh`; `src/superclaude/core/WORKER-CONTRACT.md`; `tests/skills/test_worker_contract.py`; `tests/hooks/test_worker_stop_guard.py` (three named tests only, Task 7); the new `tests/hooks/test_worker_stop_guard_identity.py`; the new folder `tests/hooks/fixtures/worker_stop/`; this package's `./artifacts/`. Nothing else is edited. `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/sweep/`, `plugins/superclaude/` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` stay byte for byte unchanged (that reference restates the ack timeline, so it will drift by one timing; the pull request note names this as a follow-up, R-6). Nothing under `.claude/` is staged: `make sync-dev` writes there and git ignores it.
- The hook stays log-only (R-4). In every mode, `enforce` included, it prints nothing on stdout, exits 0 on every path, and the `decision` of every row stays `allow`. It never sends, asks, checks, heartbeats or reads a screen through Orca. Its only Orca call is the read-only `orca orchestration worker-list` (R-1). It reads no transcript and does not read `transcript_path` (R-3): the script text must hold no `transcript_path` and no preamble pattern.
- Allow on anything uncertain (R-2): no row, a row that is not open, a missing tool, an Orca error, a timeout or unparsable output all give identity `unknown` with an `identity_reason` code and an allow. The log row's existing `reason_code` chain of W1 (`payload_malformed`, `mode_invalid`, `ok`) is never changed by the resolver; the resolver writes only `signals.identity`, `task_id`, `dispatch_id`, `orca_exit` and the one new key `identity_reason`.
- Out of scope (R-6): blocking, the enforce flip, the cap row, the StopFailure hook, the live matrix, any transcript or preamble reading, the sweep change for an idle worker with an unacknowledged answer, and every W3, W4, W8, E9 and W10 item. No live `claude -p` run is part of this plan. Never merge; this plan does not open or merge a pull request (the owner's later steps do).
- "Open dispatch" is defined once, in Task 3, from the real status values Orca reports, and used by name afterwards. The newest row for the handle decides: `worker-list` is newest first, so the first row whose `agentTerminalHandle` equals the handle is the only one examined.
- Run Python through `uv run`. Never run `tests/cli/test_verify_sync_hooks.py` under xdist. The executor does not stage `.dev/tasks`; the coordinator does.

## Phase 1: The coordinator screen-check rule is written

## Task 1: Add the one-minute screen-check step to "Answers and acks" in the worker contract

Edit `src/superclaude/core/WORKER-CONTRACT.md`, the paragraph "Answers and acks" (about lines 172 to 179; read the whole paragraph and the S5 row at line 161 first). Today A2 starts "at 5 minutes with no ack and no heartbeat showing the ask returned" with an L1 probe, and A3 types one copy "at 5 minutes, only when the probe positively shows an idle, empty prompt". Keep A2 and A3 as they are and add one new step after A1 (R-5): within one minute of every reply to a worker the coordinator reads the worker's screen (the L1 probe of `agentWait`, the transcript tail and the screen) and, only when the probe positively shows an idle, empty prompt, types ONE copy (the L2 nudge) with the same `orca terminal send --text "<copy>" --enter --wait-submit <s>` command; a worker that is working (a spinner or `esc to interrupt`, a heartbeat showing the ask returned, or an ack already received) is left alone; this typed copy counts against the one-copy-per-message-ID limit, so A3 does not type a second one (WSG-01). Keep unchanged: A1, A2 and A3 at 5 minutes, A4 at 15 minutes (L5 report), the input veto (never type into a busy, S11 or S4 session, never answer a person prompt, skip to A4 without a positive idle identification, a worker with no terminal skips the typing), at most one typed copy per message ID, the duplicate-ack rule, the `pending_ack` closing at settlement, the typed copy line, and the S5 row text. Make the one-minute rule apply to every reply (an answer sent through the mailbox reply path), and say it in plain words the coordinator can act on: who reads the screen, by when, what counts as idle, what to type.

Acceptance criteria:
- The paragraph states the new one-minute screen read and the nudge-if-idle step for every reply, and A1, A2 and A3 at 5 minutes, A4 (15 minutes), the veto line, the one-copy-per-message-ID limit and the typed-copy line are present and word for word unchanged (WSG-01).
- `grep -n "at 5 minutes" src/superclaude/core/WORKER-CONTRACT.md` shows A2 and A3 still reading "at 5 minutes" (WSG-01); no other row, rule id (WC-n) or step of the contract is edited (`git diff --stat` shows only this file for this task).
- The text names no `src/superclaude/` path (it is installed outside a checkout).

## Phase 2: The rule is pinned by the contract test

## Task 2: Pin the new one-minute step and keep the A2 and A3 pins

Depends on: Task 1

Edit `tests/skills/test_worker_contract.py`. Find the pins that hold the A2 or A3 text (start from the lines that hold `ONE copy`, about line 412, and `idle, empty prompt`, about lines 4734 and 4820; read each group first): they stay as they are, because that text is unchanged (WSG-01). Add one new pin that fails if the one-minute screen read is removed: the sentence of Task 1 that says the coordinator reads the worker's screen within one minute of a reply and types a nudge when it is idle (R-5). Do not weaken any other pin and do not touch a group unrelated to Answers and acks.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes, and a deliberately reverted Task 1 sentence makes the new pin fail (the executor checks this once by reading the pin, not by editing the contract).
- `git diff --stat` for this task shows only `tests/skills/test_worker_contract.py`.

## Phase 3: The one-source identity resolver

## Task 3: Record the real Orca answer shape and the open dispatch status as a fixture

Create `tests/hooks/fixtures/worker_stop/orca-worker-list.json` and `tests/hooks/fixtures/worker_stop/README.md`. Run the read-only call `orca orchestration worker-list --limit 100 --json` (add `--cursor <result.page.nextCursor>` for each next page until `result.page.hasMore` is false; the list holds several hundred rows) and collect the distinct values of `dispatchStatus` across all pages (also note `workerState` and `terminalState` pairs); the captured shape so far is: top level `ok`, `result`, `id`, `_meta`; `result` keys `counts`, `page`, `scope`, `warnings`, `workers`; each worker row `agentTerminalHandle`, `dispatchId`, `dispatchStatus`, `projection`, `resource`, `runId`, `taskId`, `terminalState`, `workerState`; `result.page` has `limit`, `total`, `hasMore`, `nextCursor`. The README records: the distinct `dispatchStatus` values seen and which of them mean the dispatch is still open (a live worker). If an open value does not appear in the list (no worker is running), the README says so and fixes the open value as `dispatched` (the status `dispatch-show` showed for a live worker, recorded in the requirements spec), marked UNVERIFIED for `worker-list`; if values such as `pending` or `assigned` appear, they are listed as open too, and anything that ends a dispatch (`completed`, `failed`) is closed. The fixture JSON is a small sanitized file in the same shape (3 rows: one open, one `completed`, one `failed`, plus a `page` object with `hasMore: true` and a fake cursor string), with every id replaced by a fixed fake of the same shape (`task_` and `ctx_` plus 12 lowercase hex digits, `term_` plus a fixed fake UUID), no path, name or free text from the real answer, and each row marked in the README as CAPTURED shape with synthetic values.

Acceptance criteria:
- `jq -e '.result.workers | length == 3' tests/hooks/fixtures/worker_stop/orca-worker-list.json` succeeds, and the file holds only the fixed fake ids (`grep -E 'task_|ctx_|term_'` shows nothing but those).
- The README lists the real distinct `dispatchStatus` values, names the open ones in one line, and states what could not be observed (for example no open row on the day of capture) as UNVERIFIED.
- No file under `tests/hooks/fixtures/worker_stop/` holds `/home/coder`, a user name or an email (`grep -rEn '/home/coder|@[A-Za-z0-9.-]+\.[a-z]{2,}'` prints nothing).

## Task 4: Add the worker-list resolver to the hook script

Depends on: Task 3

Edit `src/superclaude/hooks/scripts/worker-stop-guard.sh`. Change the header comment: the script is the log-only guard whose only Orca call is the read-only `worker-list` (R-1), it reads no transcript (R-3), never blocks or prints (R-4), and raise `# worker-stop-guard-version: 1` to `2`. Keep every W1 filter, the mode resolver, `wsg_append` and the log rotation unchanged. Add the resolver as a function `wsg_resolve_identity` called once, after the payload filter block (the `jq` block at about lines 103 to 121) and before the log row is built; do not change that block and do not read `transcript_path` (R-3).

The resolver runs only when `jq` exists, the payload parsed (`WSG_PAYLOAD_OK=1`) and `stop_hook_active` is `false`; otherwise it makes no call and sets `identity_reason` to `not_checked`. It needs `orca`, `timeout` and `head` on `PATH` (test with `command -v`); a missing one makes no call and gives `tool_missing`. It then calls `timeout -k 0.5 <t> orca orchestration worker-list --limit 20 --json`, adding `--cursor <result.page.nextCursor>` while `result.page.hasMore` is true, for at most 3 pages, each answer cut to 256 KiB with `head -c`, no retry. The whole script works inside a 4 s deadline measured from `WSG_T0`; each call's `timeout` value `t` is `min(2.5, 3.5 - elapsed)` seconds (the 0.5 s kill-after fits inside the 4 s) and the call is skipped with `deadline` when under 1 s remains (WSG-03; the existing elapsed-time arithmetic at about lines 129 to 135 shows how to get milliseconds). It accepts an answer only when the exit is 0, it parses with `jq`, `.ok` is `true` and `.result.workers` is an array; otherwise the first failure stops the resolver and is the reason (`orca_timeout` for exit 124 and for exit 137, which `timeout` returns after it had to send KILL (WSG-03), `orca_exit_nonzero` for any other non-zero exit, `orca_json_bad` for output that is not accepted). There is no second source and no fallback: a failure never starts another lookup.

Identity: the first row, in list order across the pages, whose `agentTerminalHandle` equals `ORCA_TERMINAL_HANDLE` is the only row examined. If its `dispatchStatus` is one of the open values recorded in `tests/hooks/fixtures/worker_stop/README.md` (Task 3; keep them in one named constant `WSG_OPEN_STATUSES` at the top of the script) and its `taskId` fully matches `^task_[0-9a-f]{12}$` and its `dispatchId` fully matches `^ctx_[0-9a-f]{12}$`, identity is `yes` with reason `open_dispatch`; a matching row with a bad id is `orca_json_bad`; a matching row with another status is `row_not_open`; no matching row after the last page is `no_row`. The value of `dispatchStatus` is only ever compared with the constant and never copied into the log.

Acceptance criteria:
- `bash -n` on the script succeeds; the script text holds no `transcript_path`, no `launch-level`, and no Orca verb other than `worker-list` after `orca orchestration` (the Task 7 test checks this).
- With mode `off`, with no `ORCA_TERMINAL_HANDLE`, with `stop_hook_active` true and with an `agent_id`, the fake `orca` is never called (its argument log stays empty).

## Task 5: Log the resolver result in the existing row and keep W1's reason chain intact

Depends on: Task 4

Edit `src/superclaude/hooks/scripts/worker-stop-guard.sh` (the row builder at about lines 205 to 253). When the resolver says yes, the row carries `signals.identity: "yes"`, `task_id` and `dispatch_id` (the two validated ids) in the keys that already exist; in every other case they stay `"unknown"` and `null`. `orca_exit` carries the exit status of the last Orca call whenever a call was made (so it is `0` on a good answer and also set on a timeout or error), and stays `null` when no call was made. Add exactly one new row key, `identity_reason`, always present in the `jq`-built row, holding one of `open_dispatch`, `row_not_open`, `no_row`, `tool_missing`, `orca_timeout`, `orca_exit_nonzero`, `orca_json_bad`, `deadline`, `not_checked`. The existing `reason_code` (`ok`, `payload_malformed`, `mode_invalid`) and every other key keep their W1 value and meaning; the printf-built row used when `jq` is missing is unchanged. Nothing from an Orca answer other than the two validated ids and the closed reason is written to the log. `decision` stays `allow`, `blocks` stays `null`, and the other signals (`settled`, `fenced`, `pending_ask`, `interrupt`) stay `unknown`.

Acceptance criteria:
- With the fake `orca` of Task 4 and the fixture's open row, one Stop writes one row with `signals.identity` `yes`, the fake ids, `identity_reason` `open_dispatch`, `orca_exit` 0, `reason_code` `ok`, `decision` `allow`, and empty stdout; with the handle that has only a closed row it writes identity `unknown`, null ids, `identity_reason` `row_not_open`, `reason_code` still `ok`.
- With a fake `orca` that exits 3, prints garbage or sleeps 30 s, the rows read `orca_exit_nonzero` (with `orca_exit` 3), `orca_json_bad` and `orca_timeout` (with `orca_exit` 124); the script ends within 5 s every time, exits 0 and prints nothing.
- A second fake `orca` ignores TERM (`trap '' TERM` then `sleep 30`): the run still ends within 5 s, exits 0, prints nothing and writes the row with `orca_timeout` and `orca_exit` 137 (WSG-03).
- Running the script by hand with a fake `orca` first on `PATH` that prints the Task 3 fixture (and a real `timeout` and `head`) with a handle equal to the fixture's open row gives a row with identity yes; with a handle that has no row, `identity_reason` `no_row`; the run reads the result from the log row, and the executor records both runs in `./artifacts/resolver-smoke.md` (commands and the two resulting reason values) (WSG-02).
- `make sync-dev` and then `make verify-sync` are clean, and `git status --short` shows no path under `.claude/` as staged.

## Phase 4: The hook tests

## Task 6: Add the identity tests

Depends on: Task 5

Create `tests/hooks/test_worker_stop_guard_identity.py`. Reuse the pattern of the helpers in `tests/hooks/test_worker_stop_guard.py` (`_run`, `_rows`, `_state`; import them or copy the pattern; the `_bin` helper there links only `cat`, `stat`, `mkdir`, `rm` and `jq`, so write a variant that also links `timeout` and `head` and writes a fake `orca` script that appends its arguments to a log file and prints canned output chosen by an environment variable), and load `tests/hooks/fixtures/worker_stop/orca-worker-list.json`. Cases, each asserting exit 0 and empty stdout: the open row for the handle gives identity yes with the fixture ids and `identity_reason` `open_dispatch`; a closed (`completed`) row and a `failed` row give `row_not_open`; a handle with no row gives `no_row`; an open row belonging to another handle is ignored; the newest row decides (an open older row behind a closed newer row of the same handle gives `row_not_open`, a closed older row behind an open newer row gives yes); the handle found on page 2 (the fake returns `hasMore: true` and a cursor first, and the test asserts the second call carried `--cursor`) and the 3-page limit (a fourth page is never requested, result `no_row`); `orca` missing, `timeout` missing and `head` missing each give `tool_missing` with no call; exit non-zero, garbage output, `ok: false`, `result.workers` missing and a row with a bad `taskId` or `dispatchId` give `orca_exit_nonzero` or `orca_json_bad` as in Task 5; a fake that sleeps 30 s gives `orca_timeout` and the whole run ends within 5 s, and so does a fake that ignores TERM (`trap '' TERM` then `sleep 30`), with `orca_exit` 137 (WSG-03); mode `off`, no handle, `stop_hook_active` true and an `agent_id` make no call; no `jq` makes no call; the same open-row case in mode `enforce` still prints nothing and writes `decision` `allow`; every call the fake saw has exactly the arguments `orchestration worker-list --limit 20 --json` (plus `--cursor <c>` on later pages) and no other verb; a payload whose `transcript_path` names a file holding a dispatch preamble changes nothing (identity comes from the Orca answer only, R-3); the script text holds no `transcript_path`; `orca_exit` is set on every row where the fake was called and `null` where it was not; the existing `reason_code` stays `ok` for an `ok` payload whatever the resolver found, and stays `payload_malformed` for a malformed payload.

Acceptance criteria:
- `uv run pytest tests/hooks/test_worker_stop_guard_identity.py -q` passes, and every case above exists as a test (the executor lists the test names against the cases in `./artifacts/test-case-map.md`).
- The tests need no network and no real Orca (the fake `orca` is the only `orca` on `PATH`).

## Task 7: Update the three W1 tests that the new row and version change

Depends on: Task 5

Edit `tests/hooks/test_worker_stop_guard.py`, exactly these three tests, after reading each: the version test (about line 103) asserts `# worker-stop-guard-version: 2`; the text test (about lines 107 to 110) keeps the `launch-level` check, drops the check that forbids the string `orca orchestration`, and instead asserts that every `orca orchestration <verb>` in the script text uses only the verb `worker-list` and that none of `send`, `ask`, `check`, `task-list`, `dispatch-show`, `heartbeat` or `status` follows `orca orchestration`, and that the text holds no `transcript_path`; the row-schema test (the `FIELDS` set and `test_row_has_every_field_and_decision_allow_with_unknown_signals`, about lines 233 to 263) adds `identity_reason` to the expected key set and asserts its value is `tool_missing` for that test's PATH (which has no `timeout` or `head`). Leave `test_orca_on_path_yes_and_no_without_running_orca` and every other W1 test unedited: with no `timeout` on that `PATH` the resolver makes no call, which that test continues to prove. A W1 test that fails for any other reason is a defect in Task 4 or Task 5 to fix there, never a test to loosen.

Acceptance criteria:
- `uv run pytest tests/hooks tests/skills/test_worker_contract.py -q` passes, and `git diff` of `tests/hooks/test_worker_stop_guard.py` touches only the three named tests.
- `uv run pytest tests/cli/test_install_hooks.py tests/cli/test_verify_sync_hooks.py -q` (no xdist) and `make lint` pass, and `git diff --stat origin/integration` lists only files named in the Constraints.
