---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261204-170538
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Make the paid relay suite prove the relay message arrived (issue 1142)

Source: ./source.md
Goal: The paid relay suite (`tests/paid/`) passes on the parsed relay message in the coordinator's `check` result plus the ledger row, and prints the received body itself, so the verdict no longer depends on the model's wording. A marker-coverage guard (U2) and a gated paid-test flag in the sweep (U3) follow as the design orders them.

## Constraints

- Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 15 says go.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 15 is free: no model call, no spend. Task 15 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. No second rerun to chase a green result; a failure is a finding.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).

## Phase 1: U1 reader of coordinator check results

## Task 1: Add the check-scan reader to tests/paid/timing.py

Source section 3.1 (U1-R1, U1-R5, U1-R8). In `tests/paid/timing.py` add the frozen dataclasses `CheckMessage` and `CheckScan` and the function `check_scan(path: Path) -> CheckScan`, which reads the coordinator transcript through the existing `records(path)` and follows the seven `check_scan` steps of source section 3.1: collect `tool_use` ids of Bash commands matching `re.search(r"\borchestration\s+check\b", command)`; read `tool_result` content (string, or text blocks joined with no separator; any other shape counts as `unparsed_results`); drop leading `{"_keepalive": true}` lines; `json.loads` the remainder; require `ok is True`, a dict `result` and a list `result.messages`; build one `CheckMessage` per message with `message_id` from `result.messages[].id`, never from the top-level request `id`; collect `acknowledged_ids`. It never raises. Add the free tests in `tests/paid/test_harness.py`, with fixtures built in the test from the shape of the attempt-3 coordinator transcript.

Acceptance criteria:
- `check_scan` returns one relay message for transcripts with 22, 10 and 3 leading keepalive lines, and an identical scan for string content and for a list of text blocks.
- Only-keepalive content and `timedOut` with `count: 0` give no message and raise `empty_results`; a broken remainder gives `unparsed_results == 1`; an envelope with only a top-level `id` and an `ok: false` envelope raise `rejected_results`; an `is_error` result and a relay body quoted by a Bash call that is not `orchestration check` are ignored.
- `acknowledged_ids` includes ids from results that carry no messages (an ack-only check).
- Each case of the first six rows of the edge-case table in source section 3.1 has a passing free test in `tests/paid/test_harness.py`, and `uv run pytest tests/paid -q` passes.

## Task 2: Add the relay query helpers and turn mailbox_arrival into a wrapper

Depends on: Task 1

Source section 3.1 (U1-R1, U1-R3, U1-R5). In `tests/paid/timing.py` add `relay_messages(scan, ask_id)` (subject `Ask relay`, type `status`, first body line equal to `f"{RELAY_PREFIX} {ask_id}"`, equality so `#0` never matches `#01`), `first_relay`, `distinct_relay_ids` (ids that are `None` left out), `push_message(scan, needle)` (first message whose subject is not `Ask relay` and whose body holds `needle`, case-insensitive) and `unacked_deliveries(scan)`. Change `mailbox_arrival(path, ask_id)` to return `first_relay(check_scan(path), ask_id).time` or `None` with its signature unchanged. Dependents of `mailbox_arrival` to keep working: `busy_facts` (`timing.py`), `delivered_within_limit` (`tests/paid/test_terminal_asks_real.py`), and the tests at `tests/paid/test_harness.py:297` and `:546`.

Acceptance criteria:
- Free tests in `tests/paid/test_harness.py` cover the remaining rows of the source 3.1 edge-case table: the same message id in two deliveries gives two objects, one distinct id and the earliest `time` first; two different ids for one ask give two distinct ids; a message without an id is kept with `message_id None`; one valid-id message plus a later id-less message for the same ask keeps both and `distinct_relay_ids` has one id; `#0` against `#01` do not cross-match; a push-only delivery followed by an ack in the next empty check and then the relay leaves `unacked_deliveries` empty.
- `test_mailbox_arrival_is_the_tool_result_not_the_printed_line` (`tests/paid/test_harness.py:297`), the busy-verdict tests at `:546` and the other busy fixtures still pass.
- `uv run pytest tests/paid -q` passes.

## Phase 2: U1 harness changes

## Task 3: Put the suite ledger into env_prefix and Suite.prefix

Source section 3.4 (U1-R7, DD-11). In `tests/paid/harness.py` change `env_prefix(real_home, iso_home, environ, ledger: Path | None = None)` to add `SUPERCLAUDE_ASK_LEDGER=<ledger>` to its assignments when `ledger` is given, and make `Suite.prefix()` pass `self.work / "asks.json"`. The bare command text in C0's prompt (`tests/paid/test_terminal_asks_real.py`) stays as it is; `suite.net_command("send")` is not used for C0. Dependents to keep working: `Suite.prefix` and `test_env_prefix_isolates_home_and_keeps_xdg` (`tests/paid/test_harness.py:101`); the relay shell export, `net_command` and C4's manual start then carry the ledger by construction.

Acceptance criteria:
- Free test (a): `env_prefix` output with a `ledger` holds `SUPERCLAUDE_ASK_LEDGER=`, and without one it is unchanged.
- Free test (b): for default XDG, custom XDG and an inherited wrong `SUPERCLAUDE_ASK_LEDGER`, the assignment string from `Suite.prefix()` applied to a clean environment makes `store_path()` (`src/superclaude/cli/asks/store.py`) return `work/asks.json`.
- Free test (c): a scan of `tests/paid/*.py` finds every literal `asks relay` only inside `relay_pass`, `precheck`, `net_command` or the C0 prompt, and each of those runs under `prefix()`.
- Free test (d): a temporary "owner" ledger file keeps its bytes while a stub `asks relay` runs under the harness environment.
- `uv run pytest tests/paid -q` passes.

## Task 4: Add paid_test_title and use it in Suite._terminal

Source section 5.1 (U1-R10, DD-10). In `tests/paid/harness.py` add the pure function `paid_test_title(run_id: str | None, name: str) -> str` returning `paid-test:<run id>:<name>`, or `paid-test:pending:<name>` when the Run does not exist yet, and have `Suite._terminal(title)` pass that value to `terminal create --title`. The harness does not import product sweep code. Callers of `_terminal` (`setup`, `_claude`, the C4 test) pass a name only and need no change.

Acceptance criteria:
- A free test in `tests/paid/test_harness.py` checks both forms of `paid_test_title` (with a Run id and with `None` or empty giving `pending`) and checks through a stub that `Suite._terminal` passes the built title to `terminal create --title`.
- The coordinator terminal, created before `run-create`, gets the `pending` form (accepted risk INV-002).
- `uv run pytest tests/paid -q` passes.

## Task 5: Rewrite COORDINATOR_BRIEF and the harness docstrings

Source section 3.3 (U1-R4) and 3.2 docstring pins (U1-R9). In `tests/paid/harness.py` rewrite `COORDINATOR_BRIEF` as four parts in order: the loop (`orca-ide orchestration check --wait --timeout-ms 500000 --json` with a Bash timeout of 600000 ms, then check again), the ack sentence ("After handling every message of a delivery, acknowledge that delivery with `--ack <deliveryId>`, whatever its subject or type."), never stop and never answer a question yourself, and nothing about printing, copying a line or `[PUSH-SEEN]`. Replace the comment above the constant ("The harness itself never prints the line") with one that names issue 1142 and says the harness prints the received body, and reword the module docstring lines about `[ASK-RELAY]` lines. Replace the brief test at `tests/paid/test_harness.py:622-642`.

Acceptance criteria:
- The new brief test pins the loop command text, `timeout of 600000 ms`, `--ack` and "every message of a delivery", and asserts the brief contains neither `[PUSH-SEEN]` nor "copied exactly" nor "very first characters".
- The existing checks stay: no model id, no absolute path, and `Suite` uses the constant exactly once.
- `uv run pytest tests/paid -q` passes.

## Task 6: Return the message from wait_relay, add print_relay and relay_pass_summary

Depends on: Task 2

Source section 3.2 (U1-R2, U1-R5, DD-5). In `tests/paid/harness.py` change `Suite.wait_relay(ask_id)` to return `CheckMessage | None` by polling `first_relay(check_scan(self.coordinator_transcript()), ask_id)` through `wait_for` for `DELIVERY_LIMIT_S + GRACE_S`; add `Suite.print_relay(message, emit=print)`, which writes `message.body` to `emit` once, stores it as `notes["relay_message"]`, and appends it with the ask id and time to `relay-messages.txt` in the evidence folder; add `Suite.relay_pass_summary() -> dict | None`, which parses the JSON summary printed by `asks relay --send` (keys `scan`, `relayed`, `failed`, `skipped`) from the screen text with all line breaks removed. Dependents of `wait_relay`: `delivered_within_limit` and the two stubs in `tests/paid/test_harness.py` (`:690`, `:713`), which must return a message or `None` instead of `True`.

Acceptance criteria:
- A free test shows `print_relay` calls the injected `emit` once with the body and appends one line to `relay-messages.txt`.
- A free test shows `relay_pass_summary` parses a summary wrapped across several screen lines and returns `None` for an unparseable screen.
- `wait_relay` returns the earliest relay message for a fixture transcript and `None` when none exists.
- `uv run pytest tests/paid -q` passes.

## Task 7: Add the rerun evidence capture helpers

Source section 3.6 (U1-R11). In `tests/paid/harness.py` add helpers that save, into the evidence folder, `titles/<label>-worker-list.json` and `titles/<label>-worker-show-<dispatch>.json` (labels `at-ask` and `at-end`, built with `self.orca.call("orchestration", "worker-list", "--run", run_id)` then one `worker-show --dispatch <id>` per row), and `sweeps/default/` and `sweeps/run/` (plain subprocess `uv run --project <repo> superclaude sweep run --root <repo> --output <repo>/.dev/sweeps/paid-run-default`, and the same with `--run <run id>` and `--output <repo>/.dev/sweeps/paid-run-run`), each recording stdout and the exit code, a non-zero exit being recorded and not raised. Wire the calls into `tests/paid/test_terminal_asks_real.py` at the C4 ask and end points, and add one line per first-time gate (C1 nudge and answer, C2 still pending, C4 one row, C5 `find_runs`, C6 settlement) to the case notes.

Acceptance criteria:
- A free command-runner fixture test in `tests/paid/test_harness.py` checks both sweep command lines, that the `--output` folders sit under `.dev/sweeps/`, and that a non-zero exit is recorded, not raised.
- Both Orca verbs used are on the sweep allow list (`worker-list`, `worker-show` in `src/superclaude/cli/sweep/probes.py`) and the helpers make no model call.
- `uv run pytest tests/paid -q` passes.

## Phase 3: U1 case rewiring and deletions

## Task 8: Rewrite delivered_within_limit as the two-witness pass rule

Depends on: Task 3, Task 6

Source section 3.2 (U1-R2, U1-R3, U1-R8, U1-R9). In `tests/paid/test_terminal_asks_real.py` rewrite `delivered_within_limit(suite, ask_time, ask_id, notes)` as the nine steps of source section 3.2: wait for the message; record the notes keys (`mailbox_seconds`, `relay_message_ids`, `unparsed_check_results`, `rejected_check_results`, `unacked_delivery` labelled "not observed in capture", `relay_first_appearance_replayed`); fail on no message with the ask id, "mailbox seconds none", the ledger row's `delivery` value and the unparsed count; fail "unverified evidence: a relay message has no id" when any message of `relay_messages(scan, ask_id)` has `message_id None`; require `0 <= seconds <= DELIVERY_LIMIT_S`; require exactly one distinct id; require the ledger row `delivery == "delivered"`, a non-empty `receipt` and no `duplicate_possible`; call `suite.print_relay(message)` once; run the later relay pass when `suite.stand_in` is true (same `receipt` and `delivered_at`, no `duplicate_possible`, exit code 0), else record `later_pass` "not exercised in C5". Add the D2 claim text to the module docstring (contains "coordinator's mailbox" and "not that a person saw it"). Replace the tests at `tests/paid/test_harness.py:675-721`. Dependents to keep working: C1, C2, C4, C5 and C6 test functions, which call it.

Acceptance criteria:
- Stub-suite tests: a message at 600 s passes; 600.x s, a negative time, a missing time and an unreadable transcript fail; a valid message with no assistant text passes; an assistant echo with no message fails; a ledger-only success and a message-only success fail; two distinct ids fail "relayed more than once"; a replay of one id counts once; a valid-id message plus an id-less one fails as unverified; the failure text holds the ledger row's `delivery` value.
- A docstring pin test checks the module docstring of `test_terminal_asks_real.py` holds "coordinator's mailbox" and "not that a person saw it".
- `notes["coordinator_tail"]` is no longer written and `TAIL_LINES` is no longer imported there.
- `uv run pytest tests/paid -q` passes.

## Task 9: Rework C0 to use the suite ledger and prove its own send

Depends on: Task 3

Source section 3.4 (U1-R7, U-009). In `test_c0_pilot` of `tests/paid/test_terminal_asks_real.py` set `suite.stand_in = False` around the sender window (the ticker in `tests/paid/harness.py` skips while it is false), keep the bare command in C0's prompt, and require that the `relayed` list of the sender's own summary, read from the sender's transcript tool result and not from the screen, holds the C0 ask id.

Acceptance criteria:
- Free fixtures show C0 does not pass for an empty summary, for a failed summary, and for a ticker-only delivery.
- `stand_in` is restored after the sender window, including when the case fails.
- `uv run pytest tests/paid -q` passes.

## Task 10: Rewire C2 to read the parsed message

Depends on: Task 8

Source section 3.2 (U1-R5). In `test_c2_selection_ask` of `tests/paid/test_terminal_asks_real.py` take the option order check from `message.body` of the first relay instead of the printed reply; `options_in_order` in `tests/paid/timing.py` stays unchanged.

Acceptance criteria:
- A free two-message fixture checks that option order is read from the first relay message body.
- `uv run pytest tests/paid -q` passes and `--collect-only` still lists the case.

## Task 11: Rewire C3 to the relay pass summary

Depends on: Task 6, Task 8

Source section 3.2 (U1-R5, INV-019). In `test_c3_no_relay_for_suggestion_or_quote` of `tests/paid/test_terminal_asks_real.py` delete the `suggestion_relayed` assertion and use `Suite.relay_pass_summary()`: require `scan == "complete"` in each of the case's three passes and an empty `relayed`; if the summary cannot be parsed the case fails closed ("coverage unknown").

Acceptance criteria:
- A free positive-control fixture shows an incomplete scan or a non-empty `relayed` fails the case logic, and an unparseable summary fails closed; no paid worker is added.
- `suggestion_relayed` is no longer referenced in `tests/paid/test_terminal_asks_real.py`.
- `uv run pytest tests/paid -q` passes.

## Task 12: Rewire C4 push check and duplicate window

Depends on: Task 2, Task 8

Source section 3.2 (U1-R3, U1-R4). In `test_c4_dispatch_worker_ask` of `tests/paid/test_terminal_asks_real.py` replace `timing.push_seen(...)` with `push_message(check_scan(...), "use A or B")`, keep the bound `push_seconds <= 360`, keep the 90 s wait with a new comment (a second send shows only at the coordinator's next `check`), and record `notes["duplicate_window_seconds"]`.

Acceptance criteria:
- A free fixture (push, ack, then relay in the next check) shows the relay is found and `unacked_deliveries` is empty; a second fixture shows a relay that appears only after the window is reported as outside it.
- `uv run pytest tests/paid -q` passes.

## Task 13: Rewire C5 count and add the C5 guards

Depends on: Task 2, Task 8

Source sections 3.2 and 3.5 (U1-R3, U1-R6). In `test_c5_real_automation_with_coordinator_busy` of `tests/paid/test_terminal_asks_real.py` replace `relay_count(...) == 1` by the distinct-id count, keep `stand_in` false so no `relay_pass` runs, and keep busy evidence saved in a `finally`. Existing busy evidence in `tests/paid/timing.py` is untouched.

Acceptance criteria:
- A free test makes `Suite.relay_pass` raise and drives the case's assertion path with `stand_in = False`, proving no harness pass runs; a second free test feeds a transcript with a relay message and the ticker disabled and the reader finds it.
- The busy-verdict fixtures in `tests/paid/test_harness.py` stay green.
- A missing or open busy window, a missing receipt, an unknown time or no automation run is a failure in the case logic.
- `uv run pytest tests/paid -q` passes.

## Task 14: Delete the superseded helpers and their tests

Depends on: Task 8, Task 10, Task 11, Task 12, Task 13

Source sections 3.1 and 7.1 (U1-R8). In `tests/paid/timing.py` delete `relay_lines`, `delivery_seconds`, `relay_count`, `relay_text`, `suggestion_relayed`, `push_seen`, `assistant_text_tail` and `TAIL_LINES`; in `tests/paid/test_harness.py` remove the tests that only exercised them (the assertions at lines 157 to 162, 201, 204 and 315 and the tail test at lines 648 to 672 were found by grep; re-grep before editing) and keep or port any assertion that still checks live behaviour.

Acceptance criteria:
- `grep -rn "relay_count\|relay_lines\|delivery_seconds\|suggestion_relayed\|relay_text\|assistant_text_tail\|push_seen" tests/` prints no hits.
- `uv run pytest tests/paid -q` passes with paid cases skipped, and `uv run pytest tests/paid --collect-only -q` lists seven paid cases.
- `make lint` passes.

## Phase 4: One paid rerun and the U3 gate

## Task 15: Run the one paid rerun and record the U3 gate decision

Depends on: Task 7, Task 9, Task 14

Source sections 8.1 to 8.3 and 5.6 (U1-R11, U3-R1). First confirm the blockers of source section 8.2 are met: the free tests of Task 3 (a) to (d) and the C0 fixtures of Task 9 pass, `tests/paid` passes with seven cases collected, and the reader fixtures of Task 1 pass. Then run C0 to C6 once with both switches (`--paid-run` and `IRONCLAUDE_PAID_RUN=1`) under the caps in `tests/paid/budget.py`, expected spend about 10 USD. If the switches or credentials are not available to the executor, stop this task as blocked with that reason and do not fake the evidence. Write `./artifacts/rerun-report.md` with each case result, each first-time gate reported separately, the recorded values for V2 (type of C4's push message) and V3 (ledger `receipt` against transport `msg_` id, no equality asserted), and the one-line follow-up that a relay pass writes `last_scan` to the owner's real Run ledger because `SUPERCLAUDE_RUN_LEDGER` is unset. Write `./artifacts/u3-gate-decision.md` with the gate verdict of source section 5.6: go only if the `paid-test:` prefix survives in `terminal.title` in both the `at-ask` and `at-end` `worker-show` files and capture (b) (`sweep run --run <R>`) shows a person-visible Run-R row; a failed or incomplete capture means "deferred", never "not reproduced"; the file names the capture paths and lists the `SUPPRESSED` entries from the table in source section 5.6.

Acceptance criteria:
- `./artifacts/rerun-report.md` and `./artifacts/u3-gate-decision.md` exist and cite the evidence folder paths of the titles and sweeps captures.
- The decision file states exactly one of go, deferred, or not reproduced in this capture, with the reason; a failed case is reported as a finding, not retried.
- No file under `src/superclaude/cli/asks/` changed (`git diff` is empty for those paths).

## Phase 5: U2 marker-coverage guard

## Task 16: Add the marker-coverage scan test

Source section 4.1 and 4.2 (U2-R1, DD-7). Create `tests/skills/test_turn_end_marker.py` that imports `MARKER` from `superclaude.cli.sweep.asks`, scans `src/superclaude/skills/**/*.md` and `src/superclaude/commands/**/*.md` (not `src/superclaude/core/`), and applies `PAUSE_PATTERNS` (the D4 pattern plus `wait for explicit user sign-?off`, `reply \*\*yes\*\*`, `awaiting user`, `stop and ask`; case-insensitive, kept as data at the top). For each hit the window is the markdown block holding it plus the next 8 non-blank lines; the hit passes when the window holds `MARKER` or `AskUserQuestion`; fenced code is not skipped. Add an `EXEMPT` dict keyed by `(repo-relative path, normalized hit line text)` with a non-empty reason; the test fails on an empty reason and on a stale entry. Failure text lists `path:line` and the matched phrase.

Acceptance criteria:
- The six mutation fixtures of source section 4.2 run on tmp files and behave as listed: marker in its own block passes; marker 40 lines away fails; `AskUserQuestion` in the window passes; empty-reason `EXEMPT` entry errors; stale `EXEMPT` entry errors; a hit inside a fenced block with no exemption fails.
- The first run on this tree prints its hits sorted, so Task 17 can classify them; the test itself is red until Task 17 lands, or lists the hits in an expected-fail section the executor removes in Task 17.
- `uv run pytest tests/skills/test_turn_end_marker.py -q` runs and reports `path:line` for each unlisted hit.

## Task 17: Fix the case-(c) skill and command branches and fill EXEMPT

Depends on: Task 16

Source section 4.3 and 4.4 (U2-R2). Edit `src/superclaude/` only. Read each seed branch and classify it as case a (uses `AskUserQuestion`), b (exempt) or c (really awaits a decision). For each case-c branch add one sentence in the pinned launch-prompt form: end the message with one line that starts exactly `DECISION NEEDED:` followed by the question and, for a choice, the options. Seed files: `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` (lines about 130 to 135), `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md` (about 341 to 350), `src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md` (about 171), `src/superclaude/commands/coordinator.md` (about 43), `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (about 31 and 104), `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` (about 39), `src/superclaude/skills/sc-git-protocol/refs/submodule.md` (about 48), `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md` (about 98, UNVERIFIED as a pause; drop it if it is not one), `src/superclaude/commands/auggie-review.md` (about 134, likely exempt), `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (about 201, likely exempt), `src/superclaude/skills/ccsession-tag/README.md` (about 1019, exempt) and the four `src/superclaude/skills/sc-issue-protocol/templates/issue-*.md` files (exempt); `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` must pass with no exemption. Add an `EXEMPT` entry with a reason for each case-b hit. Then run `make sync-dev` and `make verify-sync`, and stage no `.claude/` path. Write the sorted hit list (every hit, its case a, b or c, and the reason) to `./artifacts/u2-hit-list.md` for the pull request body. Check whether `plugins/superclaude/` mirrors skill files (V6) with `make verify-sync` and a grep, and report the result in the same file.

Acceptance criteria:
- `uv run pytest tests/skills -q` passes, including `tests/skills/test_turn_end_marker.py`, `tests/skills/test_worker_contract.py` and `tests/skills/test_launch_prompt_handoff.py`.
- `make verify-sync` passes and `git status --short` shows no `.claude/` path staged.
- `./artifacts/u2-hit-list.md` lists every hit with its case and reason.
- Fixed branches that only report or auto-proceed text received no marker sentence.

## Phase 6: U3 paid-test flag in the sweep (only after the gate says go)

## Task 18: Add the title field, parse it, and create testsession.py

Depends on: Task 15

Start only if `./artifacts/u3-gate-decision.md` says go; if it says deferred or not reproduced, record in `./artifacts/u3-skipped.md` that Tasks 18 to 21 were not started and why, and stop. Branch from today's `origin/integration`. Source sections 5.2 and 5.1 (U3-R2). In `src/superclaude/cli/sweep/models.py` add `title: str | None = None` to `OrcaObservation` after `agent_wait_since`. In `src/superclaude/cli/sweep/probes.py` make `parse_worker_show` set `title=_text(_get(show, "terminal", "title"))` (missing or non-string gives `None`, the function never raises, no new Orca call). Create `src/superclaude/cli/sweep/testsession.py` with `PAID_TEST_TITLE = re.compile(rf"^paid-test:({RUN_ID_RE}):")` (`RUN_ID_RE` imported from `.probes`), `NOTE_TEST_SESSION = "paid-test session (title flag)"`, `SUPPRESSED: frozenset[str]` set from the gate decision, and `test_session_reason(row)` returning a reason only when the row is an `orca:` row, its title matches from the start, and the Run id in the title equals `row.orca.run`. Dependents of `parse_worker_show` to keep green: `_run_rows` in `probes.py`, the tests in `tests/sweep/test_probes_allowlist.py` and `_sweep_key` in `tests/observe/test_sweep_join.py`.

Acceptance criteria:
- `captured-worker-show-1.json` (under `tests/sweep/fixtures/`) yields its title through `parse_worker_show`; missing, `None` and non-string titles give `None`.
- A free test in `tests/paid/` imports `paid_test_title` from the harness and the pattern from `testsession.py` and checks the pattern accepts `paid-test:run_000000000001:c4-worker` and rejects `paid-test:pending:coordinator`, `paid-test:` alone and `x paid-test:run_000000000001:y`.
- `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` pass unchanged, and `git diff` shows no change to `relay.py` or `store.py`.

## Task 19: Add the SUPPRESSED guards to the classifier

Depends on: Task 18

Source section 5.3 (U3-R3). In `src/superclaude/cli/sweep/classify.py` add one guard to `_rule_waiting_signal` for the non-null `agent_wait` branch (skip when flagged and `"waiting_signal.agent_wait"` is in `SUPPRESSED`) and for the ready-task branch (`"waiting_signal.ready_task"`), never for the frozen-contract branch; add one guard to `_rule_terminal_ask` (return `None` when flagged and `"terminal_ask"` is in `SUPPRESSED`); make `classify()` add `NOTE_TEST_SESSION` to `notes` for a flagged row before `replace(result, notes=_unique(notes))`. Rule order stays as it is; `blocked_contract`, `orca_exit_proof` and `fenced` are never touched. `_merge_group` needs no change.

Acceptance criteria:
- Free tests in `tests/sweep/test_classify.py`: a flagged row with non-null `agent_wait` is not `waiting (a)` and ends in `fallback` (class `could not determine`) with the note; a fenced row stays `fenced`; a frozen-contract row stays `waiting (b)`; an otherwise working row stays `working`; an unflagged real ask beside a flagged one keeps its label.
- `uv run pytest tests/sweep -q` passes.

## Task 20: Filter flagged rows in the report and add the JSON keys

Depends on: Task 19

Source sections 5.4 and 5.5 (U3-R4, DD-9). In `src/superclaude/cli/sweep/report.py` make `_shift_brief` leave out rows whose `classification.notes` contain `NOTE_TEST_SESSION`; make `_asks` drop entries whose row has `test_session_reason(r.row)` set and keep the hidden count; print one line `Paid-test sessions not listed: <R> rows, <A> asks` when `R > 0`; add two keys per `to_json` asks entry, `test_session: bool` and `test_session_reason: str | None` (sanitized). Leave `_open_asks` unchanged (it serves both `_asks` and `to_json`), keep `JSON_SCHEMA_VERSION = 1`, and do not add a class (`CLASSES` in `models.py` keys the JSON counts). Dependents: `src/superclaude/cli/asks/relay.py` reads the JSON asks list, `src/superclaude/cli/asks/store.py` (`observe`) records it, and `src/superclaude/cli/observe/sweepfile.py` reads the sweep JSON.

Acceptance criteria:
- A flagged ask is absent from `_asks`, `_waiting_a` and the Shift Brief and present in the JSON with `test_session: true`; the one line shows the row and ask counts.
- `uv run pytest tests/observe tests/sweep tests/asks -q` passes, which settles the UNVERIFIED observer tolerance of the additive keys (`tests/observe/test_sweepfile.py` accepts entries with and without them).
- `payload_hash` in `store.py` is unchanged, and an ask recorded before the flag existed stays `pending` through scans.

## Task 21: Add the three row-shape fixtures and the composed relay test

Depends on: Task 20

Source section 5.7 (U3-R5). In `tests/sweep/` add tests built with `SessionRow` and `OrcaObservation` (no live Orca) for the three shapes: isolated (a `transcript:<sid>` row with the ask plus a titled `orca:<d>` row with no asks), real HOME (only the titled `orca:` row with non-null `agent_wait` and no asks, flagged, not `waiting (a)`, not in the Shift Brief, counted on the one line as 1 row and 0 asks), and joined (a titled `orca:` row with a joined tail holding the ask, flagged, absent from `_asks` and the Shift Brief, present in the JSON with `test_session: true`). Add the further fixtures of source section 5.7: missing, `None`, non-string, wrong-Run, mid-string and `pending` titles leave the ask actionable and set no flag; an already pending ledger row stays pending through scans with the flag set and unset under complete and unknown coverage; and one composed test that runs classification, JSON and the unchanged `relay.send` on the joined shape with a stub sender and checks exactly one send.

Acceptance criteria:
- All fixtures named above exist and pass under `uv run pytest tests/sweep tests/asks tests/observe -q`.
- `git diff` shows no change to `src/superclaude/cli/asks/relay.py` or `src/superclaude/cli/asks/store.py`.
- `make lint` and `make test` pass.
