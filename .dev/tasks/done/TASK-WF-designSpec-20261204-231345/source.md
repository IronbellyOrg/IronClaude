# Component design spec: issue 1142, the paid relay suite proves the relay message arrived

Status: complete design, ready for `/sc:implement` on U1 (written stub-first, section by section, then checked: no section is left empty).

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1142 (relay harness prints the `[ASK-RELAY]` line itself, follow-up of 1118)
- Source requirements: `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/merged-requirements.md` (ids U1-R1 to U3-R5, D1 to D5, F-1 to F-6, V1 to V7, INV-nnn)
- Design type: component. Format: spec. Written: 2026-12-04.
- Boundary: this is a design, not code. It gives signatures, data shapes, step lists and tables. It changes no existing architecture and writes no implementation (that is `/sc:implement`).

Grounding: index_state: fresh (checked_at 2026-12-04T10:23:01Z, worktree_root and projectPath `/home/coder/workspaces/worktrees/IronClaude/issue-1142`). Codegraph tools used: `codegraph_status`; `codegraph_node` with `symbolsOnly` on `tests/paid/timing.py` and `src/superclaude/cli/sweep/models.py`; `codegraph_callers` for `relay_count`, `mailbox_arrival`, `push_seen`, `assistant_text_tail`, `relay_text`, `_terminal`, `_open_asks`, `parse_worker_show`; `codegraph_search` for `parse_worker_show` and `_rule_terminal_ask`; `codegraph_impact` for `OrcaObservation` (depth 1). Every `file:line` below was read with Read before it was cited. No `graph:*` token.

What the design found that the requirements did not state (each is settled in the section named):

1. A flagged row that falls through to `fallback` lands in the class `could not determine`, and the Shift Brief lists every row of that class (`report.py:708-714`). The requirements promised the row would leave the Shift Brief. Section 5.4 fixes this without a new class.
2. `_open_asks` feeds both the human ask table and the JSON `asks` list (call sites `report.py:363` in `_asks` and `report.py:997` in `to_json`). The filter must sit in `_asks`, not in `_open_asks` (section 5.5).
3. `OrcaObservation` is a frozen dataclass with defaults and `_merge_group` copies it field by field with `fields()` (`classify.py:605-618`), so a new field needs no merge code (section 5.2).
4. The fixture title `issue-504-... · Claude Code` (`tests/sweep/fixtures/captured-worker-show-1.json:169`) shows a ccsession label followed by a Claude Code suffix. The harness starts plain `claude` under an Orca terminal title (`harness.py:170-174`, `:314-321`), so Claude Code may overwrite the `--title` text. This is V1 and it is the main risk of U3 (section 5.1).

## 1. Scope, inputs and design decisions

### 1.1 What is designed

Three units, one per landable pull request, in the order the requirements fix:

| Unit | Area | What the design covers |
|---|---|---|
| U1 | `tests/paid/` only | one reader of coordinator `check` results; the pass rule; the brief; harness hygiene; rerun evidence |
| U2 | `tests/skills/` plus skill text | one scan guard with an `EXEMPT` map and branch-level mutation checks |
| U3 | `src/superclaude/cli/sweep/` | a Run-bound title field, one flag function, classifier suppression, report filtering (gated on U1's rerun) |

`relay.py`, `store.py`, `commands.py` and `WORKER-CONTRACT.md` are not changed (requirements D1, D2, section 9). Terms (S14, WC-20, Dispatch row, Run, `check`, delivery, ledger, stand-in case, flag) are defined in requirements section 1; they keep those meanings here.

### 1.2 Design decisions (DD) that the requirements left open

| Id | Decision | Why | Where used |
|---|---|---|---|
| DD-1 | The reader lives in `tests/paid/timing.py`, next to the transcript helpers. | `timing.py` already holds `records`, `_text`, `mailbox_arrival` and imports `parse_time` from the sweep probes (`timing.py:16`); codegraph shows three importers (`harness.py`, `test_harness.py`, `test_terminal_asks_real.py`). | 3.1 |
| DD-2 | The reader returns one immutable `CheckScan` (messages plus diagnostics), not a bare list. | The diagnostics (`unparsed_results`, acknowledged ids) must travel with the messages, and no module-level state is allowed. | 3.1 |
| DD-3 | A result counts only if its `tool_use_id` joins a Bash call whose command matches `re.search(r"\borchestration\s+check\b", command)` and its envelope validates. | The same unanchored form `bash_ask` already uses for `orchestration ask` (`timing.py:176`). `_runs_command` (`timing.py:205-213`) anchors at the start of a command or after `&&` or `;` and is not reused: the model writes `check --ack X --wait` and other prefixes (F-5), and the envelope check is the second filter. | 3.1 |
| DD-4 | A message's arrival time is the `timestamp` of the first `tool_result` record in which its id appears, parsed with `parse_time`. | It is what `mailbox_arrival` does today (`timing.py:185-202`). A replay never moves it later. | 3.1, 3.2 |
| DD-5 | "The harness prints the line" has two parts: a durable record (the case `notes["relay_message"]` and a file `relay-messages.txt` in the evidence folder) and a console line through an injected `emit` callable that defaults to `print`. | pytest hides stdout of a passing test unless run with `-s`, so the console line alone is not a record. | 3.2 |
| DD-6 | The later relay pass compares a before and after snapshot of the ledger row. | `relay_pass()` returns `(exit code, screen)` (`harness.py:407-411`) and proves nothing about the ledger by itself. | 3.2 |
| DD-7 | The U2 adjacency rule is: the marker instruction sits in the same markdown block (paragraph, list item or table row) as the pause phrase, or within the next 8 non-blank lines, whichever reaches further. | A file-wide check lets a marker elsewhere cover a broken branch (INV mutation fixture). 8 lines is a starting value tuned on the seed list in 4.3, not a measured one. | 4.2 |
| DD-8 | The U3 flag logic lives in a new module `src/superclaude/cli/sweep/testsession.py` that imports only `re`, `.models` and `RUN_ID_RE` from `.probes`. | `classify.py` imports only `.models` and `report.py` imports only `.models` (checked); `probes.py` imports neither, so no import cycle arises (`ledger.py:25` already imports `RUN_ID_RE` from `.probes`). | 5.2 |
| DD-9 | A flagged row keeps its class (`could not determine` when nothing else matches) and gets a note; the Shift Brief and the person-facing ask table leave it out. No new class is added. | `CLASSES` keys the JSON `summary.counts` (`report.py:1000`); a new class would change a schema that `observe` reads. | 5.4 |
| DD-10 | The harness builds the title with its own f-string; the sweep owns the matching pattern; a free test imports both and checks they agree. | The harness must not import product sweep code (it would couple U1 to U3). | 5.1 |

## 2. Component map and data flow

### 2.1 Components

```text
 U1  tests/paid/                                   (no product code)
 +-----------------------------------------------------------------------------+
 | harness.py: Suite                                                           |
 |   setup() ---- _terminal(name) --title paid-test:<run id>:<name>   (U1-R10) |
 |   relay_pass() / precheck() / net_command(verb)  ---> asks relay  (suite ledger, U1-R7)
 |   wait_relay(ask_id) --polls--> timing.check_scan(coordinator transcript)   |
 |   print_relay(message, emit)  ---> notes + relay-messages.txt + console     |
 |   capture_titles() / capture_sweeps()                                (U1-R11)|
 | timing.py                                                                   |
 |   CheckMessage, CheckScan, check_scan(path)                         (U1-R1) |
 |   relay_messages(scan, ask_id), first_relay(...), push_message(...)         |
 |   mailbox_arrival(path, ask_id)  = thin wrapper on check_scan               |
 |   (deleted: relay_lines, delivery_seconds, relay_count, relay_text,         |
 |    suggestion_relayed, push_seen, assistant_text_tail, TAIL_LINES)          |
 | test_terminal_asks_real.py                                                  |
 |   delivered_within_limit(...)  = pass rule (U1-R2, U1-R3)                   |
 +-----------------------------------------------------------------------------+

 U2  tests/skills/test_turn_end_marker.py  --scans-->  src/superclaude/{skills,commands}/**/*.md

 U3  src/superclaude/cli/sweep/                                  (after the gate)
 +-----------------------------------------------------------------------------+
 | probes.parse_worker_show --reads--> worker-show terminal.title              |
 |        |                                                                    |
 |        v   OrcaObservation.title                                            |
 | testsession.test_session_reason(row) -> reason | None                       |
 |        |                                                                    |
 |        +--> classify._rule_waiting_signal, _rule_terminal_ask  (suppress)   |
 |        +--> report._asks, _shift_brief            (leave flagged rows out)  |
 |        +--> report.to_json asks[] gains test_session, test_session_reason   |
 +-----------------------------------------------------------------------------+
        relay.py and store.py read asks[] unchanged (the flagged row stays in it)
```

### 2.2 Data flow of one relayed ask (U1)

```text
 worker terminal          harness ticker / automation        Run mailbox        coordinator (model)         harness (test)
        |  marker line            |                              |                      |                          |
        |------------------------>| asks relay --send --run R    |                      |                          |
        |                         |-- status "Ask relay" ------->|                      |                          |
        |                         |   ledger: delivered + receipt|                      |                          |
        |                         |                              |<-- check --wait -----|                          |
        |                         |                              |-- delivery D(msgs) ->|  tool_result in transcript
        |                         |                              |<-- check --ack D ----|                          |
        |                                                                                |<-- reads transcript ----|
        |                                                                                  check_scan -> CheckMessage
        |                                                                                  pass = message + ledger row
        |                                                                                  print_relay(message)
```

The harness reads the coordinator's transcript file only. It never reads the Run mailbox (a second reader would share the replay and the ack, requirements section 9).

### 2.3 What stays untouched

`src/superclaude/cli/asks/relay.py` (`own_project_asks` at `:87-115`, `send` at `:209-245`), `src/superclaude/cli/asks/store.py` (`observe` at `:85-147`), `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/sweep/asks.py` (the detector), and every probe on the allow list (`probes.py:57-82`). Checks that prove it: `git diff` shows no change to those files on the `--run` path, and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` pass unchanged.

## 3. U1: the suite counts delivery by the parsed relay message

Covers U1-R1 to U1-R11. Files: `tests/paid/timing.py`, `harness.py`, `test_terminal_asks_real.py`, `test_harness.py`. No product code.

### 3.1 The check-result reader (U1-R1, U1-R5, U1-R8)

Interfaces (all in `tests/paid/timing.py`; signatures only):

| Name | Signature | Contract |
|---|---|---|
| `CheckMessage` | frozen dataclass: `time: datetime`, `tool_use_id: str`, `delivery_id: str \| None`, `acknowledged: str \| None`, `message_id: str \| None`, `subject: str`, `type: str`, `body: str`, `replayed: bool \| None`, `run_id: str \| None` | One message as it appears in one tool result. The same message in two deliveries gives two objects with the same `message_id`. |
| `CheckScan` | frozen dataclass: `messages: tuple[CheckMessage, ...]`, `results_seen: int`, `empty_results: int`, `unparsed_results: int`, `rejected_results: int`, `acknowledged_ids: frozenset[str]` | The messages plus the diagnostics (DD-2). Never raises. |
| `check_scan` | `(path: Path) -> CheckScan` | Reads the coordinator transcript through the existing `records(path)` (`timing.py:21-30`, which already skips malformed lines). |
| `relay_messages` | `(scan: CheckScan, ask_id: str) -> tuple[CheckMessage, ...]` | Messages with `subject == "Ask relay"`, `type == "status"` and a first body line equal to `f"{RELAY_PREFIX} {ask_id}"` (equality, so `#0` never matches `#01`). |
| `first_relay` | `(scan, ask_id) -> CheckMessage \| None` | The relay message with the earliest `time`. |
| `distinct_relay_ids` | `(scan, ask_id) -> frozenset[str]` | Message ids of `relay_messages`, ids that are `None` left out. A `None` id is never ignored: step 4 of `delivered_within_limit` fails when any message of `relay_messages` has one. |
| `push_message` | `(scan, needle: str) -> CheckMessage \| None` | First message whose `subject != "Ask relay"` and whose body holds `needle` (case-insensitive). Replaces `push_seen` (`timing.py:148-156`). |
| `unacked_deliveries` | `(scan) -> tuple[str, ...]` | Delivery ids that carried messages and never appear in `acknowledged_ids`. Labelled "not observed in capture" wherever it is printed. |
| `mailbox_arrival` | `(path, ask_id) -> datetime \| None` (unchanged signature) | `first_relay(check_scan(path), ask_id).time` or `None`. Its callers (codegraph): `busy_facts` (`timing.py:353`), `delivered_within_limit`, and one test, so C5's busy verdict keeps working. |

`check_scan` steps:

1. Pass 1 over assistant records: collect the `id` of every Bash `tool_use` block whose `input.command` matches `re.search(r"\borchestration\s+check\b", command)` (DD-3).
2. Pass 2 over user records: for each `tool_result` block with `tool_use_id` in that set and without `is_error: true`, read the content. A string is used as is. A list gives the `text` of its `{"type": "text"}` blocks joined in order with no added separator. Any other shape counts as `unparsed_results`.
3. Drop leading lines that decode (one `json.loads` per line) to an object whose `_keepalive` is `true`. If nothing remains, count `empty_results` and go on.
4. `json.loads` the remainder. A failure counts as `unparsed_results` (never silently skipped, never a pass).
5. Require a dict with `ok is True`, a dict `result`, and a list `result.messages`; otherwise count `rejected_results`. The top-level `id` (a request id, F-5) is never read as a message id.
6. For each message dict build a `CheckMessage`: `message_id` from `result.messages[].id` (a non-empty string, else `None`), `subject`, `type` and `body` as strings (else the message is skipped and counted in `rejected_results`), `delivery_id` from `result.deliveryId`, `acknowledged` from `result.acknowledged`, `replayed` from `result.replayed`, `time` from the record `timestamp` through `parse_time` (a record with no time yields no message, so no pass).
7. `acknowledged_ids` collects every non-empty `result.acknowledged`, including from results with no messages (an ack-only or timed-out `check`, F-5).

Edge cases and the required free fixtures (each fixture is cut from the attempt-3 coordinator transcript or built from its shape):

| Case | Expected result |
|---|---|
| 22, 10 and 3 leading keepalive lines (10:53:29, 11:04:31, 11:15:18) | one relay message each |
| content as a string, and as a list of text blocks | identical scan |
| only keepalive lines, or `timedOut` with `count: 0` | no message, `empty_results` rises |
| broken remainder | no message, `unparsed_results` is 1 |
| envelope with only a top-level `id` | no message, `rejected_results` rises |
| `is_error` result ("The user doesn't want to proceed") | ignored |
| `ok: false` | rejected |
| relay body quoted by a Bash call that is not `orchestration check` | ignored (not in the tool-use set) |
| the same message id in two deliveries | two `CheckMessage` objects, one distinct id, first `time` is the earliest |
| two different ids for one ask | `len(distinct_relay_ids) == 2` |
| message without an id | kept with `message_id None`; the pass rule reports "unverified" |
| one message with a valid id and a later message without an id, same ask | both kept; `distinct_relay_ids` has one id, and the pass rule still fails with "unverified" (step 4 checks every message) |
| `#0` against `#01` ask ids | no cross-match |
| a delivery with a push only, then an ack in the next empty check, then the relay | `unacked_deliveries` is empty |

### 3.2 The pass rule and the printed line (U1-R2, U1-R3, U1-R9)

`Suite.wait_relay(ask_id)` (`harness.py:526-533`) changes its return type from `bool` to `CheckMessage | None`. It polls `first_relay(check_scan(self.coordinator_transcript()), ask_id)` through the existing `wait_for` for `DELIVERY_LIMIT_S + GRACE_S` (600 + 120 s, `harness.py:50-53`). Its one production caller is `delivered_within_limit`; the stubs in `test_harness.py` that return `True` must return a message or `None`.

`delivered_within_limit(suite, ask_time, ask_id, notes)` (`test_terminal_asks_real.py:108-137`), as steps:

1. `message = suite.wait_relay(ask_id)`; `scan = check_scan(...)` once for the diagnostics.
2. Record in `notes`: `mailbox_seconds` (`None` when no message), `relay_message_ids`, `unparsed_check_results`, `rejected_check_results`, `unacked_delivery` (the list, with the label "not observed in capture"), `relay_first_appearance_replayed`.
3. No message: fail with the ask id, "mailbox seconds none", the ledger row's `delivery` value and the unparsed count. The coordinator text tail is gone (U1-R8).
4. Any message of `relay_messages(scan, ask_id)` (not only the earliest) with `message_id None`: fail with "unverified evidence: a relay message has no id". A valid-id message next to an id-less one therefore fails, because `distinct_relay_ids` leaves `None` out and would count one id.
5. `seconds = (message.time - ask_time).total_seconds()`; require `0 <= seconds <= DELIVERY_LIMIT_S`. A negative value, 600.x, a missing time and an unreadable transcript all fail. Record `delivery_seconds` and `limit_seconds` as today.
6. Require `len(distinct_relay_ids(scan, ask_id)) == 1`.
7. Read the ledger row (`ledger(suite)[ask_id]`, `test_terminal_asks_real.py:100-101`) and require `delivery == "delivered"`, a non-empty `receipt`, and no `duplicate_possible`. Both witnesses are needed: a message without the row fails, and a row without the message fails.
8. `suite.print_relay(message)` once (below).
9. Later pass. When `suite.stand_in` is true (C1, C2, C4, C6): snapshot `(receipt, delivered_at)`, call `suite.relay_pass()`, require exit code 0, re-read the row and require the same `receipt` and `delivered_at` and no `duplicate_possible`. When `suite.stand_in` is false (C5 sets it false for its whole body): record `notes["later_pass"] = "not exercised in C5"`.

`Suite.print_relay(message, emit=print)` (new): writes `message.body` to `emit` once, stores it as `notes["relay_message"]`, and appends it with the ask id and time to `relay-messages.txt` in the evidence folder (DD-5). `emit` is a parameter so a test can capture it and so the test module can route it to pytest's terminal reporter later without changing the interface. Printing happens only after both witnesses passed, so a failed case never prints a line that the suite did not accept.

Cases that read the parsed message instead of the printed reply:

- C2: the option order check (`test_terminal_asks_real.py:253-255`) takes `message.body` of the first relay; `options_in_order` (`timing.py:81-88`) stays unchanged.
- C3: the `suggestion_relayed` assertion (`:285`) is deleted. A new helper `Suite.relay_pass_summary() -> dict | None` parses the JSON summary that `asks relay --send` prints (keys `scan`, `relayed`, `failed`, `skipped`, `relay.py:217-244`) from the screen text with all line breaks removed, because the terminal wraps long lines. C3 requires `scan == "complete"` in each of its three passes and an empty `relayed`. If the summary cannot be parsed, the case fails closed ("coverage unknown"), it never passes. The positive control is a free fixture and adds no paid worker (INV-019).
- C4: `timing.push_seen(...)` (`test_terminal_asks_real.py:344-349`) is replaced by `push_message(check_scan(...), "use A or B")`; the bound `push_seconds <= 360` stays. The 90 s wait (`:357-359`) stays with a new comment (a second send shows only at the coordinator's next `check`); the claim is bounded to that window and `notes["duplicate_window_seconds"]` records it.
- C5: `relay_count(...) == 1` (`:436-438`) becomes the distinct-id count. No `relay_pass` runs (`stand_in` false). Existing busy evidence (`timing.py:306-386`) is untouched.
- C6: `delivered_within_limit` runs once per ask with its own `notes` entry (`notes.setdefault(ask_id, {})`, `:477-478`), so the two asks keep separate ids and times.

Notes schema after the change (additions in bold are new keys):

| Key | Set by | Value |
|---|---|---|
| `mailbox_seconds` | step 2 | float or `None` |
| **`relay_message`** | step 8 | the printed body |
| **`relay_message_ids`** | step 2 | sorted list of distinct ids |
| **`unparsed_check_results`, `rejected_check_results`** | step 2 | integers |
| **`unacked_delivery`** | step 2 | list of delivery ids, "not observed in capture" |
| **`relay_first_appearance_replayed`** | step 2 | bool or `None` |
| **`later_pass`** | step 9 | `"checked"` or `"not exercised in C5"` |
| **`duplicate_window_seconds`** | C4 | the wait that the "once" claim covers |
| `coordinator_tail` | removed | gone with `assistant_text_tail` |

Docstring pins (U1-R9): the module docstring of `test_terminal_asks_real.py` carries the D2 text; a free test checks that it contains "coordinator's mailbox" and "not that a person saw it". The `harness.py` module docstring (`:12-13`, "whose brief prints every `Ask relay` message ... as `[ASK-RELAY]` lines") is reworded because it no longer matches.

### 3.3 The coordinator brief (U1-R4)

`COORDINATOR_BRIEF` (`harness.py:73-87`) is rewritten as these four parts, in this order (the exact wording is the implementer's; the pins below fix the parts):

1. Loop: run `orca-ide orchestration check --wait --timeout-ms 500000 --json` with a Bash timeout of 600000 ms, then check again.
2. Ack: "After handling every message of a delivery, acknowledge that delivery with `--ack <deliveryId>`, whatever its subject or type."
3. Never stop and never answer a question yourself.
4. Nothing about printing, copying a line or `[PUSH-SEEN]`.

Pins (replacing the test at `test_harness.py:622-642`): the brief contains the loop command text, `timeout of 600000 ms`, `--ack` and "every message of a delivery"; it contains neither `[PUSH-SEEN]` nor "copied exactly" nor "very first characters"; it keeps the existing checks (no model id, no absolute path) and `Suite` still uses the constant exactly once. The comment above the constant (`harness.py:70-72`, "The harness itself never prints the line") is replaced by one that names issue 1142 and says the harness prints the received body.

The ack matters: in the attempt-3 run the push for C4 arrived alone, and the relay appeared only in the check after the push delivery was acknowledged. Without the type-independent ack sentence a replayed push delivery would hide the relay (INV-006).

### 3.4 Harness hygiene: one ledger for every session (U1-R7, a blocker)

Finding: the C0 sender is started by `_claude(...)` with `claude_command(self.prefix(), ...)` (`harness.py:325-346`, `:170-174`), and `prefix()` is `env_prefix(Path.home(), self.iso_home, dict(os.environ))` (`harness.py:252-253`), which sets `HOME` and the four XDG folders only (`harness.py:156-167`). The bare command in C0's prompt (`test_terminal_asks_real.py:169-174`) therefore resolves the ledger through `store_path` to `$XDG_STATE_HOME/superclaude/asks.json`, the owner's file (`store.py:36-42`).

Why the obvious fix does not fit: replacing the prompt text with `suite.net_command("send")` (`harness.py:430-436`) puts `HOME=... SUPERCLAUDE_ASK_LEDGER=...` assignments in front of `uv run`, but the suite's Claude settings allow only `Bash(uv run --project:*)` (`harness.py:185-189`). A permission rule written for the plain `uv run --project` prefix is unlikely to match a command that starts with an assignment (UNVERIFIED: how Claude Code matches such a command), and C0 fails on any permission prompt (`test_terminal_asks_real.py:188-190`).

Design (DD-11): put the ledger into the one place every session inherits it.

- `env_prefix(real_home, iso_home, environ, ledger: Path | None = None)` (`harness.py:156-167`, pure and unit tested) adds `SUPERCLAUDE_ASK_LEDGER=<ledger>` to its assignments when `ledger` is given.
- `Suite.prefix()` passes `self.work / "asks.json"`. Every `claude_command(self.prefix(), ...)` session, the relay shell export (`harness.py:306-309`), `net_command` (`harness.py:430-436`) and C4's manual start (`test_terminal_asks_real.py:301-306`) now carry the suite ledger by construction. The bare command text in C0's prompt stays as it is.
- C0 additionally (U-009): set `suite.stand_in = False` around the sender window (the ticker skips while it is false, `harness.py:419-422`), then require that the `relayed` list of the sender's own summary holds the C0 ask id. The summary is read from the sender's transcript tool result (the case already reads that file, `test_terminal_asks_real.py:176-181`), not from the screen.

Free tests: (a) `env_prefix` output holds `SUPERCLAUDE_ASK_LEDGER=`; (b) for each of default XDG, custom XDG and an inherited wrong `SUPERCLAUDE_ASK_LEDGER`, the assignment string from `Suite.prefix()` applied to a clean environment makes `store_path()` return `work/asks.json`; (c) a scan of `tests/paid/*.py` finds every literal `asks relay` only inside `relay_pass`, `precheck`, `net_command` or the C0 prompt, and each of those runs under `prefix()`; (d) a temporary "owner" ledger file keeps its bytes while a stub `asks relay` runs under the harness environment; (e) C0 fixtures for an empty summary, a failed summary and a ticker-only delivery do not pass. Paid reruns do not start until (a) to (e) pass.

Still open and out of scope (requirements section 9): a relay pass writes `last_scan` to the owner's real Run ledger because `SUPERCLAUDE_RUN_LEDGER` is unset. It is recorded as a one-line follow-up, not fixed here.

### 3.5 C5 guards (U1-R6)

C5 is the only case where the real automation sends. Guards: a free test makes `Suite.relay_pass` raise and drives the case's assertion path with `stand_in = False`, proving no harness pass runs; a second free test feeds a transcript with a relay message and a ticker disabled, proving the reader finds it with no help from the harness; the busy-verdict fixtures (`timing.py:306-350`) stay green; busy evidence is saved in a `finally` as today (`test_terminal_asks_real.py:442-452`). A missing or open busy window, a missing receipt, an unknown time or no automation run is a failure, never a pass.

### 3.6 Rerun evidence (U1-R11)

During the one paid rerun the harness also saves, into the evidence folder:

| Evidence | How | Used for |
|---|---|---|
| `titles/<label>-worker-list.json`, `titles/<label>-worker-show-<dispatch>.json`, with `label` `at-ask` and `at-end` | `self.orca.call("orchestration", "worker-list", "--run", run_id)` then one `worker-show --dispatch <id>` per row (`Orca.call` adds `--json` and requires `ok`, `harness.py:135-153`; both verbs are read-only and on the sweep allow list, `probes.py:59`, `:74`) | V1 (does the `paid-test:` prefix survive in `terminal.title`) and INV-022 (stable between the two moments) |
| `sweeps/default/` | `uv run --project <repo> superclaude sweep run --root <repo> --output <repo>/.dev/sweeps/paid-run-default`, run as a plain subprocess under the real HOME while C4's worker waits | what a person's default sweep shows (capture (a)) |
| `sweeps/run/` | the same with `--run <run id>` and `--output <repo>/.dev/sweeps/paid-run-run` | the upper bound (capture (b)) |
| one line per first-time gate | the case notes | INV-020: C1 nudge and answer, C2 still pending, C4 one row, C5 `find_runs`, C6 settlement |

Facts that shape the captures (`commands.py:338-454`, read): `sweep run` takes `--run` (repeatable), `--window`, `--root` and `--output`; `--output` must be `<root>/.dev/sweeps/` or below. With no `--run` it binds the Run of the current terminal, and when none is bound it reads the Run ledger (`ledger.ledger_path(None)`), so a harness subprocess with no bound terminal will see only Runs that the owner's ledger lists, probably not the throwaway Run. That is a real answer to "would a person's default sweep see Run R" and the gate reads it that way: capture (a) failing to bind is "deferred", not "not reproduced" (U3-R1). An `--output` folder below `.dev/sweeps/` does not touch `latest.json` or trim history (`commands.py:441-451`); both captures print their JSON on stdout, which the harness stores next to the report folder. The commands write local report files but read remote state only, so they are read-only on Orca but not zero-write; the evidence folder names them as such.

Free test: a command-runner fixture checks both command lines, the `--output` folders and that a non-zero exit is recorded, not raised.

## 4. U2: the marker-coverage guard

Covers U2-R1 and U2-R2. Files: new `tests/skills/test_turn_end_marker.py`; skill and command text under `src/superclaude/` (never `.claude/`). The harness title line (U1-R10) is a U1 change and is designed in section 5.1.

### 4.1 What the guard checks

A skill or command that ends a main-session turn on a person must end that message with one line that starts `DECISION NEEDED:` (WC-20, `WORKER-CONTRACT.md:67`); the sweep detects that line, an `AskUserQuestion` with no result, and a Bash `orchestration ask` (`sweep/asks.py`, module docstring and `MARKER` at `:31`). A skill that pauses in plain prose is invisible to the sweep, which is the gap of the issue comment.

The guard reuses the product constant, `from superclaude.cli.sweep.asks import MARKER`, so the test and the detector cannot drift apart.

### 4.2 Test structure

| Part | Design |
|---|---|
| Scan roots | `src/superclaude/skills/**/*.md` and `src/superclaude/commands/**/*.md`. Core docs (`src/superclaude/core/`) are outside the roots: they define the contract and are not turn-ending instructions. |
| `PAUSE_PATTERNS` | A tuple of compiled, case-insensitive patterns kept as data at the top of the test. Starting set (tuned in 4.3): the D4 pattern `wait (for\|on) (the )?(user\|approval\|confirmation\|response\|person\|owner)\|until the (user\|owner\|person) (approves\|confirms\|answers)\|approve the plan`, plus `wait for explicit user sign-?off`, `reply \*\*yes\*\*`, `awaiting user` and `stop and ask`. |
| Case (a) shortcut | A pause whose window holds `AskUserQuestion` passes: the sweep already detects it as a `selection` ask. |
| Adjacency (DD-7) | For each hit, the window is the markdown block that holds it (paragraph, list item or table row, continued by indented lines) plus the next 8 non-blank lines. The hit passes when the window holds `MARKER` or the case-(a) token. A marker elsewhere in the file does not count. Fenced code is not skipped: a pause text inside a template is exempted by name, not ignored by form. |
| `EXEMPT` | A dict keyed by `(repo-relative path, normalized hit line text)` with a non-empty reason string (a line number would break on every edit). A test fails on an empty reason and on a stale entry (an exemption that no longer matches any hit), so the map cannot become a dumping ground. |
| Failure text | `path:line` of each unlisted hit and the matched phrase. |

Mutation fixtures (tmp files, no repo files touched):

1. Pause with the marker instruction in its own block: passes.
2. The same file with the instruction removed from that block while a second marker sentence sits 40 lines away: fails. This is the case a file-wide check misses.
3. A pause that uses `AskUserQuestion` in the window: passes (case a).
4. An `EXEMPT` entry with an empty reason: the test errors.
5. A stale `EXEMPT` entry: the test errors.
6. A hit inside a fenced block with no exemption: fails.

### 4.3 Pattern tuning and the seed list (measured on this worktree on 2026-12-04)

Re-running the D4 pattern alone over the two scan roots matches 6 lines in 5 files. A wide union of phrases (`wait(ing)? (for|on) ...`, `await(ing) ...`, `stop and (wait|ask)`, `reply **yes**`, `sign-?off`) matches 26 lines in 21 files, about half of them noise (the four `sc-issue-protocol/templates/issue-*.md` files, `sc-reflect-protocol` definitions, `hardening-output-contract.md` sign-off text, `ccsession-tag/README.md:1019`). The starting `PAUSE_PATTERNS` set is therefore the D4 pattern plus four narrow additions, not the wide union. The first run of the test lists its hits and the implementer sorts them; the expected size is a dozen lines (UNVERIFIED until run).

Seed list, with what the grep line showed. The case is the implementer's call after reading each branch (U2-R2); the list is not a verdict.

| Hit | Looks like | Note |
|---|---|---|
| `skills/sc-brainstorm-protocol/SKILL.md:135` ("Wait for user response if `--interactive`") and the batch lines `:130-135` | case (c): a question batch that ends a turn | named in the requirements as a confirmed site |
| `skills/sc-auggie-review-protocol/SKILL.md:350` ("Phase D ... Wait for explicit user sign-off") and `:341-350` | case (c): remediation offer and sign-off | confirmed site; also `commands/auggie-review.md:134` (a diagram comment, likely exempt) |
| `commands/coordinator.md:43`, `skills/sc-coordinator-protocol/SKILL.md:31` and `:104` ("wait for the person's typed go") | a coordinator waits for a person; the coordinator is itself a person-run session | likely exempt with a reason, or case (c): read the branch |
| `skills/sc-issue-protocol/templates/launch-prompt.md:35` | already compliant (carries the marker, `:24`, `:35`) | must pass with no exemption |
| `skills/sc-issue-protocol/refs/claim.md:201` | a status line text, not a pause | likely exempt |
| `skills/sc-troubleshoot-protocol/refs/report-template.md:171` ("awaiting user accept: Reply **yes**") | case (c) | |
| `skills/sc-cli-eval-protocol/SKILL.md:39` ("STOP and ask if neither is present") | a usage stop | read the branch |
| `skills/sc-git-protocol/refs/submodule.md:48` | a stop-and-ask on a submodule state | read the branch |
| `skills/sc-implement-protocol/refs/commit-step.md:98` | UNVERIFIED: the requirements list it, but the grep line shows no wait phrase | read around the line, drop it if it is not a pause |
| `skills/ccsession-tag/README.md:1019`; the four `sc-issue-protocol/templates/issue-*.md` files | text for a person-facing prompt or an issue body | exempt with a reason |

### 4.4 Fixing the files (U2-R2)

Edit `src/superclaude/` only. For each case-(c) branch add one sentence in the pinned form the launch prompt already uses (`launch-prompt.md:24`, `:35`): end the message with one line that starts exactly `DECISION NEEDED:` followed by the question and, for a choice, the options. Fix only branches that really await a decision; auto-proceed text and finished reports get none. Then `make sync-dev` and `make verify-sync`; stage no `.claude/` path. The `plugins/superclaude/` mirror holds at least `agents` and `commands` (listed with `ls`); whether it mirrors skill files was not read (V6): `make verify-sync` and a grep of the mirror settle it during U2. The pull request body carries the sorted list (every hit, its case a, b or c, and the reason).

Free tests that must stay green: `tests/skills/test_worker_contract.py` and `tests/skills/test_launch_prompt_handoff.py`. No paid case exercises skill text, so U2 has no rerun.

## 5. U3: the paid-test flag in the sweep (gated)

Covers U3-R1 to U3-R5 and U1-R10. Files: `src/superclaude/cli/sweep/models.py`, `probes.py`, `classify.py`, `report.py`, new `testsession.py`, tests under `tests/sweep/` and one test under `tests/paid/`. `relay.py` and `store.py` have no diff. U3 does not start until the gate in 5.6 passes.

### 5.1 The harness title (U1-R10, ships in U1) and the matching pattern (DD-10)

Harness: a small pure function `paid_test_title(run_id: str | None, name: str) -> str` in `tests/paid/harness.py` returns `paid-test:<run id>:<name>`, or `paid-test:pending:<name>` when the Run does not exist yet. `Suite._terminal(title)` (`harness.py:314-321`) passes that value to `terminal create --title`. The Run id is `self.run_id`, an empty string until `run-create` (`harness.py:231`, set at `:300`), so the coordinator terminal, created first (`:292`), gets `pending` and never matches a Run (INV-002, accepted). Callers of `_terminal` (codegraph): `setup`, `_claude` and the C4 test; all pass a name only, so no caller changes.

Sweep: `PAID_TEST_TITLE = re.compile(rf"^paid-test:({RUN_ID_RE}):")` in `testsession.py`, with `RUN_ID_RE` imported from `.probes` (`probes.py:54`, `r"run_[0-9a-f]{12}"`). The two sides are separate on purpose: the harness does not import product sweep code. A free test imports both, builds titles with `paid_test_title` and checks the pattern accepts `paid-test:run_000000000001:c4-worker` and rejects `paid-test:pending:coordinator`, `paid-test:` alone and `x paid-test:run_000000000001:y`.

Main risk (V1, gate): the harness starts plain `claude` in a terminal created with `--title` (`harness.py:170-174`, `:314-321`). The only captured title, `issue-504-1111-193642-2121 · Claude Code` (`captured-worker-show-1.json:169`), is a ccsession label plus a Claude Code suffix, which suggests Claude Code, or ccsession, rewrites the terminal title after launch. If the prefix does not survive, U3 matches nothing and fails open; the gate (5.6) tests exactly this before any U3 code is written.

### 5.2 Data model

| Change | Where | Detail |
|---|---|---|
| New field | `OrcaObservation` (`models.py:142-170`) | `title: str \| None = None`, appended after `agent_wait_since`. The class is frozen with defaults for everything after `run`, so the 17 callers of `parse_worker_show` and the test fixtures that build observations by name need no edit (codegraph impact, depth 1). `_merge_group` (`classify.py:605-618`) loops over `fields(OrcaObservation)` and falls back to each field's default when rows disagree, so it needs no change. |
| Parse | `parse_worker_show` (`probes.py:560-606`) | `title=_text(_get(show, "terminal", "title"))`. The list row has no `terminal`, so the title comes from the show only. The function never raises (its docstring), and a missing or non-string title gives `None`. No new Orca call: `worker-show --dispatch <d> --json` is already on the allow list (`probes.py:74`). |
| New module | `src/superclaude/cli/sweep/testsession.py` (DD-8) | `PAID_TEST_TITLE`, `NOTE_TEST_SESSION = "paid-test session (title flag)"`, `SUPPRESSED: frozenset[str]` (5.6), and `test_session_reason(row: SessionRow) -> str \| None`. |

`test_session_reason(row)` returns a reason string only when all of these hold, else `None` (fail open):

1. `row.orca is not None` and `row.row_id` starts with `orca:` (the Dispatch row id is built as `f"orca:{o.dispatch}"`, `classify.py:1002`);
2. `row.orca.title` is a `str` and `PAID_TEST_TITLE` matches it from the start;
3. the Run id in the title equals `row.orca.run`.

A person-started session is never an `orca:` row, a title typed by a person cannot match a Run it does not belong to, a lookalike (`x paid-test:...`) does not match from the start, and a title carrying another Run's id is not flagged. The function is pure, takes no I/O and is the single definition used by the classifier and the report.

### 5.3 Classifier (U3-R3)

Rule order stays as it is (`classify.py:432-443`): `blocked_contract`, `orca_exit_proof`, `fenced`, `waiting_signal`, `terminal_ask`, `working`, `finished`, `idle`, `person_active`, `fallback`. The first three are never touched. Two rules gain one guard each, driven by `SUPPRESSED`:

| Rule | Branch | Guard |
|---|---|---|
| `_rule_waiting_signal` (`classify.py:290-312`) | non-null `agent_wait` (branch a, `:292-300`) | skip when flagged and `"waiting_signal.agent_wait"` is in `SUPPRESSED` |
| same | frozen contract (`:301-308`) | never suppressed |
| same | `orca.status == "ready"` (`:309-311`) | skip when flagged and `"waiting_signal.ready_task"` is in `SUPPRESSED` |
| `_rule_terminal_ask` (`classify.py:315-335`) | any row with open asks | return `None` when flagged and `"terminal_ask"` is in `SUPPRESSED` |

`classify()` (`classify.py:457-479`) adds `NOTE_TEST_SESSION` to `notes` for a flagged row, before `replace(result, notes=_unique(notes))` at `:476`. A suppressed row continues down the order. For the real-HOME shape (a live Dispatch row, `agent_wait` non-null) no later rule matches: `working` needs `agent_wait` present and `None` (`:344-351`), `finished` needs a settled outcome and contract (`:359-379`), `idle` and `person_active` need `person_started` (`:382-414`), so the row ends in `fallback`, class `could not determine` (`:417-429`). That is correct, honest and unchanged in the counts. Section 5.4 deals with where it is shown.

### 5.4 The Shift Brief and counts (DD-9)

Finding: `_shift_brief` (`report.py:708-723`) collects every row whose `waiting_kind` is `a` or `b` or whose class is `could not determine`. A suppressed paid-test row ends in `fallback`, which is `could not determine`, so without a change it still appears in the Shift Brief. Requirement U3-R4 promised it would not.

Design: `_shift_brief` leaves out rows whose `classification.notes` contain `NOTE_TEST_SESSION`. The summary counts (`classify.py:1085-1096`, `report.py:1000`) keep counting the row in its class, so `visible` and `total` do not change and no class is added (`CLASSES`, `models.py:99-108`, keys the JSON counts). The report prints the one line (5.5) so the omission is visible. Rejected alternative: a ninth class `test session` would change the JSON `summary.counts` keys that `observe` reads.

### 5.5 Report and JSON (U3-R4)

| Place | Change |
|---|---|
| `_open_asks` (`report.py:323-341`) | none. It serves `_asks` (call at `:363`) and `to_json` (call at `:997`), so filtering here would also drop the row from the JSON the relay reads. |
| `_asks` (`report.py:357-407`) | `items` becomes the `_open_asks` list without the entries whose row has `test_session_reason(r.row)` set. The hidden count is kept for the line below. |
| the one line | `Paid-test sessions not listed: <R> rows, <A> asks`, printed when `R > 0`. It covers rows with no asks (the real-HOME shape) as well as asks. This is a small widening of the requirement's wording `Asks from paid-test sessions not listed: N` (DD-12): U3-R5 shape 2 needs a row with no asks to be counted on the same line. |
| `to_json` asks entries (`report.py:970-998`) | two additive keys per entry: `test_session: bool` and `test_session_reason: str \| None` (sanitized). The entry is still emitted, so `relay.py` still reads it (`relay.py:108-114`) and the ledger still sees it (`store.observe`, `store.py:85-147`). |
| `_waiting_a` (`report.py:410-417`), the waiting tables, the session labels | no code: they follow `waiting_kind`, which suppression already cleared. A free test proves it (5.7). |

Compatibility to prove, not assume: (1) the sweep JSON stays v1 (`JSON_SCHEMA_VERSION = 1`, `models.py:20`) with additive keys; the observer reader `observe/sweepfile.py` and its fixtures (`tests/observe/test_sweepfile.py:612` shows an asks entry without the new keys) must accept entries with and without them (UNVERIFIED until `uv run pytest tests/observe tests/sweep tests/asks -q` passes); (2) `payload_hash` covers only `kind`, `question` and `options` (`store.py:60-67`), so adding keys never quarantines a recorded ask; (3) an ask recorded before the flag existed and still present stays `pending` (`store.observe` closes only absent rows, `store.py:135-145`).

Known limit, accepted (AR-U3-1): the flagged ask stays in the JSON by design (requirements D3). If a person's own automation sweep ever saw a flagged joined row, its relay would still send that ask. Harness transcripts live under an isolated `HOME`, which a real sweep never reads (`probes.py:2066-2069`, per the requirements), so this is expected not to occur; capture (b) of the gate would show it.

### 5.6 The gate and what it decides (U3-R1)

U3 starts only if, read from the U1 rerun's captures (3.6): the prefix survives in `terminal.title` in the `at-ask` and the `at-end` `worker-show` files, AND capture (b) (`sweep run --run <R>`) shows a person-visible Run-R row. A failed or incomplete capture means deferred, not "not reproduced"; a complete capture with no actionable row allows only "not reproduced in this capture". The decision, with the capture paths, is written in the issue before U3 code is opened for review.

What capture (b) shows sets `SUPPRESSED` (it is data, one constant, not three code paths):

| Capture (b) shows for a Run-R row | `SUPPRESSED` contains |
|---|---|
| a `waiting (a)` row from a non-null `agent_wait` | `waiting_signal.agent_wait` |
| a `waiting (b)` row from a ready Task | `waiting_signal.ready_task` |
| an ask on a joined `orca:` row (`terminal_ask`) | `terminal_ask` |
| none of the above | nothing; U3 closes as deferred, no code |

### 5.7 Fixtures (U3-R5)

Three row shapes, built in tests with `SessionRow` and `OrcaObservation` (no live Orca):

| Shape | Rows | Expected |
|---|---|---|
| 1. Isolated (the suite's own sweep) | `transcript:<sid>` with `orca=None` and the ask, plus `orca:<d>` titled `paid-test:<R>:c4-worker` with `asks=()` (`classify.py:1006`, `:1018-1036`) | the transcript row is `terminal_ask`; nothing is flagged; `relay.send` with a stub sender sends once |
| 2. Real HOME | only the `orca:` row, titled, `agent_wait` non-null, no asks | flagged; not `waiting (a)`; not in the Shift Brief; counted on the one line (1 row, 0 asks) |
| 3. Joined | `orca:` row titled, with a joined tail holding the ask (`classify.py:1006`) | flagged; ask absent from `_asks` and the Shift Brief; present in the JSON with `test_session: true`; `relay.send` with a stub sender sends once |

Further fixtures: missing, `None`, non-string, wrong-Run, mid-string and `pending` titles leave the ask actionable and set no flag; a row with fenced evidence stays `fenced`; a row with a frozen contract stays `waiting (b)`; an otherwise working row stays `working`; an unflagged real ask beside a flagged one keeps its label and count; an already pending ledger row stays pending through scans with the flag set and unset under complete and unknown coverage; a composed test runs classification, JSON and the unchanged relay on shape 3 with a stub sender and checks one send. `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` pass unchanged, and `git diff` shows no change to `relay.py` or `store.py`.

## 6. Failure modes and error handling

Rule for every row: a failure is loud and named, and never turns into a pass.

| Where | Failure | Behaviour | Evidence kept |
|---|---|---|---|
| Reader | transcript file missing or unreadable | `check_scan` returns an empty scan (it never raises); the case fails with "no relay message". Missing coordinator transcript stays the harness error it is today (`harness.py:373-381`), which stops the suite. | `mailbox_seconds: None` |
| Reader | envelope shape changes (no `result.messages`, `ok` false) | counted in `rejected_check_results`; the case fails | the counters in `notes` |
| Reader | keepalive lines in a new form, or broken JSON | counted in `unparsed_check_results`; the case fails | the counters |
| Reader | message without an id | kept with `message_id None`; fails as "unverified evidence" | `relay_message_ids` empty |
| Pass rule | message after 600 s but inside the grace time | fails and reports the measured seconds (`GRACE_S` exists to measure, not to extend) | `delivery_seconds` |
| Pass rule | message present, ledger row not `delivered` or no receipt | fails; the failure text holds the row's `delivery` value | the row |
| Pass rule | row `delivered`, no message | fails "no relay message" with the row | the row |
| Pass rule | two distinct ids for one ask | fails "relayed more than once" | `relay_message_ids` |
| Pass rule | later pass changes `receipt` or `delivered_at`, sets `duplicate_possible`, or exits non-zero | fails | before and after snapshot |
| Brief | the model never polls | no arrival; the ledger row shows the message was sent, so "model stopped polling" reads differently from "not sent" | row, `mailbox_seconds None` |
| Brief | the model never acks a delivery | the delivery replays; the same id counts once; if it hides the relay the case fails with a named `unacked_delivery` ("not observed in capture", not proof) | `unacked_delivery` |
| C3 | the screen summary cannot be parsed (the terminal wraps long lines) | fails closed as "coverage unknown" | the raw screen text |
| C0 | sender summary empty, failed, or sent by the ticker | fails | the transcript tool result |
| Env | any harness session without the suite ledger | blocked by the free tests in 3.4 before a paid run starts | test output |
| Evidence | a capture command exits non-zero or a Run is not bound | recorded as `failed` with stderr; the gate reads it as deferred | `sweeps/*/exit` |
| U2 | a skill gains a pause with no marker | the scan test fails with `path:line` | test output |
| U2 | an `EXEMPT` entry is empty or stale | the test errors | test output |
| U3 | title missing, `None`, non-string, wrong Run, mid-string, `pending` | no flag; the ask stays visible and relayed | fixtures |
| U3 | a reader of the JSON that ignores `test_session` | shows a test ask, a visible error; it cannot close or hide a pending ask | the observer fixtures |
| U3 | `worker-show` missing for a row | `title None`; no flag | fixture |
| U3 | gate fails (prefix lost, or no person-visible Run-R row) | U3 writes no code; U1 and U2 land alone | the decision note in the issue |
| Cost | a paid run | `EXPECTED_USD` per case is unchanged (`harness.py:60-68`); the new captures make no model call | `costs` in the case evidence |

## 7. Test plan and traceability

### 7.1 Commands (all free; the paid cases skip without both switches)

| Unit | Command | Must show |
|---|---|---|
| U1 | `uv run pytest tests/paid -q` | all pass; paid cases skipped |
| U1 | `uv run pytest tests/paid --collect-only -q` | seven paid cases listed |
| U1 | `grep -rn "relay_count\|relay_lines\|delivery_seconds\|suggestion_relayed\|relay_text\|assistant_text_tail\|push_seen" tests/` | no hits. Codegraph callers of the deleted helpers, all inside `tests/paid/`: `relay_count` 6, `relay_lines` 3 (the other helpers in `timing.py`), `delivery_seconds` 2, `suggestion_relayed` 2, `relay_text` 3, `assistant_text_tail` 2, `push_seen` 2. `wait_relay` has one production caller, `delivered_within_limit`, and two test stubs (`test_harness.py:690`, `:713`). A graph list is a lead; the grep is the proof (an empty graph result never proves absence). |
| U2 | `uv run pytest tests/skills -q` and `make verify-sync` | pass; no `.claude/` path staged |
| U3 | `uv run pytest tests/sweep tests/asks tests/observe -q` | pass, with `test_probes_allowlist.py` and `test_readonly.py` unchanged |
| all | `make lint` and `make test` | pass |

### 7.2 Traceability: requirement, design, file, proving test

| Requirement | Design section | Files | Proving free test (new unless noted) |
|---|---|---|---|
| U1-R1 reader | 3.1 | `timing.py` | keepalive 22/10/3 fixtures; string and text-block forms; top-level id only; `is_error`; `ok: false`; quoted body in a non-check call |
| U1-R2 pass rule | 3.2 | `harness.py`, `test_terminal_asks_real.py` | stub-suite: 600 s passes, 600.x and negative fail; message without echo passes; echo without message fails; ledger-only and message-only fail (replaces `test_harness.py:675-721`) |
| U1-R3 once, later pass | 3.2 | same | two ids fail; replay counts once; stand-in later pass unchanged; C5 "not exercised"; late second-check fixture reported as outside the window |
| U1-R4 brief, push | 3.2, 3.3 | `harness.py`, `test_terminal_asks_real.py` | brief pin (replaces `test_harness.py:622-642`); push, ack, relay fixture; `unacked_deliveries` pair |
| U1-R5 C2, C3 | 3.2 | `test_terminal_asks_real.py`, `timing.py` | two-message option order; free positive control; `suggestion_relayed` gone |
| U1-R6 C5 | 3.5 | `test_terminal_asks_real.py` | raising `relay_pass` stub; ticker-disabled observer |
| U1-R7 ledger | 3.4 | `harness.py`, `test_terminal_asks_real.py` | `env_prefix` ledger; `store_path` under default, custom and wrong-override environments; scan of `asks relay` sites; owner-file bytes; C0 fixtures |
| U1-R8 deletions | 3.1, 3.2 | `timing.py`, `test_harness.py` | the grep in 7.1; collect-only |
| U1-R9 claim | 3.2 | docstrings | docstring phrase pin |
| U1-R10 title | 5.1 | `harness.py` | `paid_test_title` and `Suite._terminal` stub: both forms |
| U1-R11 evidence | 3.6 | `harness.py`, `test_terminal_asks_real.py` | command-runner fixture for both captures and the title files |
| U2-R1 scan | 4.2 | `tests/skills/test_turn_end_marker.py` | the six mutation fixtures |
| U2-R2 fixes | 4.4 | skill and command text | scan green; `make verify-sync`; contract and launch-prompt tests |
| U3-R1 gate | 5.6 | none | a recorded decision, not a test |
| U3-R2 title field | 5.2 | `models.py`, `probes.py`, `testsession.py` | `captured-worker-show-1.json` yields its title; pattern accepts and rejects the listed titles; allow-list and read-only tests unchanged; no diff in `relay.py`, `store.py` |
| U3-R3 classifier | 5.3 | `classify.py` | flagged `agent_wait` not `waiting (a)`; fenced stays fenced; frozen stays `waiting (b)`; working stays working; neighbour keeps its label |
| U3-R4 projections | 5.4, 5.5 | `report.py` | flagged ask absent from `_asks`, `_waiting_a` and Shift Brief, present in JSON with `test_session: true`; the one line |
| U3-R5 shapes, fail open | 5.7 | `tests/sweep/` | the three shapes; fail-open titles; pending row stays pending; composed classify, JSON, relay with a stub sender |

### 7.3 Per-case guards (from the requirements table, section 6, unchanged in content)

C0 is guarded by the ledger tests and own-ask-id fixtures; C1 by no-echo pass and echo-only fail; C2 by the two-message fixture; C3 by complete coverage plus the free positive control; C4 by the push, ack, relay fixture and the isolated shape; C5 by the raising stub and the busy-verdict fixtures; C6 by two asks with two ids. Which gates have never run live (C1 nudge and answer, C2 still pending, C4 one row, C5 `find_runs`, C6 settlement) is reported by the rerun, not claimed by this design.

## 8. Delivery plan, gates and open items

### 8.1 Order of work

1. U1, in this order inside the pull request: the reader and its fixtures (3.1); the pass rule and the rewiring of C2 to C6 with the deletions (3.2); the brief and its pin (3.3); the ledger in `env_prefix` and the C0 changes (3.4); the title function (5.1); the capture helpers (3.6); the docstring pins. All free tests in 7.1 pass, including 3.4 (a) to (e), before any spend.
2. One paid rerun of C0 to C6. Expected spend about 10 USD (`EXPECTED_USD` sums to 10.0, `harness.py:60-68`), under the caps in `tests/paid/budget.py`. It also saves the title and sweep captures and reports each first-time gate separately. No rerun to chase a green result; a failure is a finding.
3. U2 any time (independent of U1 and U3), no paid run.
4. U3 only after the rerun and the gate (5.6), starting from today's `origin/integration` because PR 1151 and PR 1178 changed the sweep files; free tests only.

Each unit is one pull request, opened with `/sc:pr-submit --monitor 3` (the repository rule); this design stage opens none.

### 8.2 Blockers before the paid rerun

- 3.4 tests (a) to (e) green (the owner's real ledger must not be reachable from any harness session).
- `tests/paid` green and `--collect-only` listing seven cases.
- The relay-message reader fixtures cut from the attempt-3 transcript (3.1) green.

### 8.3 What the design leaves UNVERIFIED, and what settles each

| Item | Settled by |
|---|---|
| V1: the `--title` text survives into `worker-show` `terminal.title` for the life of the ask | the `at-ask` and `at-end` captures (3.6); the gate (5.6) |
| V2: the `type` of C4's push message | the message the rerun records (3.3) |
| V3: the ledger `receipt` equals the transport `msg_` id | the rerun records both values and asserts no equality |
| V4: where the issue comment's fake paid-test asks were seen | capture (b); if they came from the C5 automation's real-HOME sessions, U3 does not cover them |
| V5: the dashboard reader of the sweep JSON | reading that code (not in this repository); until then the additive keys are the only change |
| V6: whether `plugins/superclaude/` mirrors skill files | `make verify-sync` and a grep during U2 |
| V7: whether an unscoped sweep lists another Run's Dispatch rows | capture (a) |
| DD-11 side: whether Claude Code's permission rule `Bash(uv run --project:*)` matches a command that starts with environment assignments | not needed by the chosen design (the ledger is in the session environment, so the command text stays plain); noted so nobody switches C0 to `net_command` without checking |
| The wrapped terminal summary in C3 (`relay_pass_summary`) | the first rerun; the case fails closed if it cannot parse |
| Observer tolerance of the additive asks keys | `uv run pytest tests/observe -q` in U3 |
| Pattern tuning of U2 (4.3) | the test's first run on this tree |
| DD-7's 8-line window | the seed list in 4.3; change the number if the first run shows false passes or noise |

### 8.4 Accepted risks (reopening conditions are in requirements section 8)

INV-002 (the coordinator terminal title cannot hold the Run id), INV-017 (an interrupt may delay a claimed delivery), INV-022 (title stability), A-005 (the C5 automation's real-HOME sessions are untitled), V5, the Run-ledger `last_scan` write, and AR-U3-1 (a flagged joined ask stays in the JSON, so a person's own relay would still send it if its sweep saw the row).

### 8.5 Decisions that are not the implementer's to change without asking

The retained-row shape (relay and store untouched), the claim wording in D2 (no contract change), the Run-bound title, one paid rerun, and the order U1, then the gate, then U3. Everything marked DD in section 1.2 may be changed with a reason in the pull request.

### 8.6 Next step

`/sc:implement` on U1 first, using the requirements file and this design together (the requirements fix what, this file fixes how). This stage ends here: no code, no commit and no pull request were made by the design.


---

## Revision 1: defects of the previous plan this plan must fix and must not repeat

The first plan built from this design (package `TASK-WF-designSpec-20261204-170538`) was reviewed by `/sc:reflect --mode pre` (report `.dev/reflect/pre-designSpec-20261204171135/REPORT.md`) and failed with 5 blocking, 19 medium and 6 note findings. This section lists them so the regenerated plan fixes the blocking ones and does not repeat the medium ones. It adds no requirement to the design above; every item restates how the plan must carry out the design. Task numbers below are the previous plan's.

### Must fix (blocking)

- R1-1 (previous Task 14). The acceptance grep listed `delivery_seconds`, but section 3.2 keeps `delivery_seconds` as a notes key and `tests/paid/test_terminal_asks_real.py` writes it, so a correct rewrite could never pass. The regenerated check must match only definitions and calls of the removed helpers (a name followed by an opening parenthesis, plus `TAIL_LINES` and any import of a removed name), never the notes key.
- R1-2 (previous Task 15). The full free gate of section 7.1, `make lint` and `make test`, must pass before any spend, and must also be required when U3 is deferred. The regenerated paid-rerun task lists both before the run, and the last task of U2 lists both.
- R1-3 (previous Task 9). The ticker thread starts at setup and relays on a timer while `stand_in` is true, so C0 must set `suite.stand_in = False` before its marker worker and its ask exist (not only "around the sender window"), restore it in a `finally`, and have a free test showing the ticker relays nothing for the whole case while the flag is false.
- R1-4 (previous Task 7). The title captures call `Orca.call`, which raises `HarnessError`, and the case wrapper turns that into a halted suite that skips C5 and C6. Section 6 requires a failed capture to be recorded as `failed` with its stderr or message and read by the gate as deferred. The captures must catch `HarnessError`, write `failed` plus the message into the capture file, keep stderr for the sweep captures, and have a free fixture for both.
- R1-5 (previous Task 15 and the phase order). The executor re-runs a task whose acceptance is not met (attempts A3 to A5 start from the pre-task snapshot), and a halted task stops every later task. The one-run cap must therefore be written into the paid-rerun task: write the artifacts as they are, report the result, never run C0 to C6 a second time, treat any unmet bullet as a finding for the coordinator. U2 is independent (section 8.1), so its tasks come before the paid rerun, and each U3 task begins with a stop rule that ends it as complete by decision when the gate decision file is missing, does not say go, or leaves `SUPPRESSED` empty.

### Must not repeat (medium and note)

- Fixtures that the new reader cannot parse: the older tests `test_mailbox_arrival_is_the_tool_result_not_the_printed_line` and every test built on the `busy_transcript` helper (`test_busy_when_the_relay_was_sent_inside_the_sleep_and_read_after_it` and the other `test_*busy*` tests) have no `orchestration check` tool use and no `ok`, `result`, `messages` envelope. The plan must port them to the check-envelope shape.
- A pass rule with no proof that a failed case never prints; that the stand-in later pass leaves `receipt` and `delivered_at` unchanged; that C5 records `later_pass` "not exercised in C5"; that two asks with two ids in C6 stay separate; that a lone message without an id fails as unverified. Each needs a named free fixture.
- A C3 change with no positive control: one free transcript holding a suggestion, a quote and a real `DECISION NEEDED:` marker line must yield exactly one ask, the marker one, through `detect_asks` in `src/superclaude/cli/sweep/asks.py`, and none for the suggestion or the quote.
- No fixture where an unacknowledged delivery stays in `unacked_deliveries`; no free fixture for the title-capture files and the first-time-gate note lines.
- The marker scan test left red until the skill fixes land, or placed in an "expected-fail section". The regenerated plan lists each first-run hit in `EXEMPT` with the reason "pending the skill fix of the next task" and the next task removes those entries as it fixes the branches.
- The paid rerun task not depending on the title task (`paid_test_title`) and the brief task; no rule for an absent gate decision file.
- U3 branching from `origin/integration` while its test imports `paid_test_title` from U1: U1 must be merged first. No unit named its branch: each unit is its own branch and pull request from `origin/integration`, and U2's text must not land on the U1 branch.
- `test_session_reason` is public and pytest collects `test_*` functions: the module must set `test_session_reason.__test__ = False`, and tests call it as a module attribute.
- `Suite.relay_pass_summary()` must use the last summary on the screen; tests of U3 must patch `SUPPRESSED` so each guard is exercised; the paid run needs an exact command (one test file, `IRONCLAUDE_PAID_EVIDENCE` set to a durable folder, `-s -rP`, the spend variables `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` when an earlier attempt spent), and the count of seven paid cases is checked with `--collect-only` on `tests/paid/test_terminal_asks_real.py` only (`tests/paid/test_gate_canary.py` also carries the `paid_real` mark).
- Tests to replace are named, never given by line number, because earlier tasks move the lines. The literal `asks relay` scan must build the literal in code and skip comments and docstrings, and the tests that drive the case bodies must patch `time.sleep`.
- `-s` or `-rP` so a passing case does not hide `print_relay` output; skipped U3 tasks need a status the ledger can show (a `u3-skipped.md` note and a stop that counts as done by decision).
- Notes: `print_relay` writes case-level notes, so in C6 `notes["relay_message"]` holds the last body while `relay-messages.txt` holds both; `net_command` must not set `SUPERCLAUDE_ASK_LEDGER` twice after the ledger moves into `env_prefix`.

## Revision 2

- Replaces package: TASK-WF-designSpec-20261204-180528 (archived under .dev/tasks/archive/TASK-WF-designSpec-20261204-180528/)
- Review report: .dev/reflect/pre-designSpec-20261204180815/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
