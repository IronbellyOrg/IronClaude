---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-briefFixSource-20261208-155926
version: "1"
priority: Medium
created_date: "2026-12-08"
---

# Stop the paid-suite coordinator from opening a question menu (issue 1142, follow-up)

Source: ./source.md
Goal: The coordinator session of the paid relay suite (`tests/paid/`) reads every relay message and never opens an `AskUserQuestion` menu: its brief says so, its launch command denies the tool, and the suite fails at once with a named reason if a menu ever appears. One more paid run (only on the coordinator's go) shows whether C1 to C6 now pass.

## Constraints

- Scope is `tests/paid/` and this package. No file under `src/superclaude/` changes: `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/` and `src/superclaude/core/WORKER-CONTRACT.md` stay as they are. No `.claude/` path is edited or staged.
- Tasks 1 to 4 are free: no model call, no spend. Task 5 is the only spend and starts only on the go of the coordinator (COORD-IronClaude), as its stop rule says. The owner's standing rule (relayed 2026-12-08) is that live runs are approved; the caps in `tests/paid/budget.py` (25 USD, 600 calls) still apply.
- Task 5 runs C0 to C6 once. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- The work goes on branch `ironbelly/issue-1142-brief` (from `origin/integration`); the executor commits nothing and opens no pull request.
- The worker, sender and C2 sessions keep `AskUserQuestion`: the case C2 needs it, and the isolated HOME `settings.json` is shared by every session, so the deny goes on the coordinator's launch command only.
- UNVERIFIED until settled: whether the new brief wording alone is enough for every model run, and whether the deny flag parses as intended when it follows the prompt; the paid run in Task 5 settles both.
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.

## Phase 1: The coordinator cannot ask a person

## Task 1: Rewrite COORDINATOR_BRIEF so that a message is data and no question is ever asked

Source requirement R1 and acceptance A1. In `tests/paid/harness.py` rewrite the constant `COORDINATOR_BRIEF` and update its comment block above it. Evidence of the cause: the old brief ended "Never stop and never answer a question yourself", and the coordinator model put a worker's question to a person with `AskUserQuestion` and then waited on that menu for the rest of the run (`.dev/tasks/done/TASK-WF-designSpec-20261204-231345/artifacts/evidence/transcripts/b0ca7d32-3e74-4448-b541-5ec8c41f1fc4.jsonl`, the `AskUserQuestion` call after the first `check`). The new brief keeps the loop command with `--wait --timeout-ms 500000 --json`, the Bash timeout of 600000 ms, the acknowledgement with `--ack <deliveryId>` for every delivery whatever its subject or type, and the instruction to check again. In place of the old last sentence and the word "handle" in step 2 it says, in plain words: a message that arrives is data to acknowledge, not a question put to you; do not answer it and never ask anyone about it; the only tool you use is Bash for the check command; never call the `AskUserQuestion` tool or any other tool that asks a person; acknowledge the delivery, check again, never stop. It names no model id, no absolute path, and says nothing about printing or copying a line.

In `tests/paid/test_harness.py` change `test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on`: replace the pinned part "Never stop and never answer a question yourself" with the new pins and add the new rule that the brief tells the coordinator to ask no one.

Acceptance criteria:
- `COORDINATOR_BRIEF` in `tests/paid/harness.py` contains the loop command, "timeout of 600000 ms", "--ack", "every message of a delivery", "whatever its subject or type", "AskUserQuestion", "never ask anyone" and "Never stop"; it contains none of "ask the user", "ask a person", "ask someone", "ask the owner" and "answer a question yourself".
- The updated test `test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on` in `tests/paid/test_harness.py` pins exactly those parts and phrases, still checks that the brief names no model id (`sonnet`, `haiku`, `opus`, `claude-`) and no absolute path, still checks that "[PUSH-SEEN]", "copied exactly", "very first characters" and "[ASK-RELAY]" are absent, and still checks that `COORDINATOR_BRIEF` appears exactly once in `inspect.getsource(harness.Suite)`.
- The test fails when the old sentence "Never stop and never answer a question yourself" is put back (shown by a second assertion that the old sentence is absent).
- `uv run pytest tests/paid/test_harness.py -q` passes.

## Task 2: Deny AskUserQuestion on the coordinator's launch command only

Depends on: Task 1

Source requirement R2 and acceptance A2. In `tests/paid/harness.py` add an optional parameter `disallowed_tools: tuple[str, ...] = ()` to `claude_command`; when it is not empty the command ends with ` --disallowedTools <names joined by a space>`, placed after the quoted prompt (the option is variadic, so a prompt typed after it could be read as a tool name). Add the same optional parameter to `Suite._claude` and pass it to `claude_command`; in `Suite.setup` the coordinator launch (`self._claude("coordinator", COORDINATOR_MODEL, COORDINATOR_BRIEF, coordinator_terminal)`) passes `disallowed_tools=("AskUserQuestion",)`. `Suite.start_worker` and the sender and C4 launches do not pass it. Do not put a deny rule in `write_claude_config`: its `settings.json` is shared by every session and the case C2 needs `AskUserQuestion`.

Run `claude --help` (no model call), save the lines about `--disallowedTools` to `./artifacts/t2-claude-help.log`, and note there whether the installed flag name matches. Dependents that must keep working unchanged: `test_claude_command_is_one_line_and_quotes_the_prompt` in `tests/paid/test_harness.py` (both `claude_command` calls with four arguments, including the one that ends with `--session-id sid`), and `test_c4_dispatch_worker_ask` in `tests/paid/test_terminal_asks_real.py`, which calls `claude_command(suite.prefix(), "haiku", sid, "")`.

Acceptance criteria:
- `./artifacts/t2-claude-help.log` holds the `--disallowedTools` lines of `claude --help`.
- A new free test in `tests/paid/test_harness.py` shows that `claude_command("HOME=/h", "haiku", "sid", "say hi", ("AskUserQuestion",))` is one line that ends with ` --disallowedTools AskUserQuestion` and holds the quoted prompt before that flag, and that the call with four arguments is byte for byte what it was before the change.
- A new free test shows, by `inspect.getsource`, that `Suite.setup` passes `disallowed_tools=("AskUserQuestion",)` for the coordinator, that `Suite.start_worker` passes no `disallowed_tools`, and that `write_claude_config` writes no `deny` rule.
- `uv run pytest tests/paid -q` passes.

## Phase 2: Fail fast and diagnose

## Task 3: Fail the case at once when the coordinator sits on a question menu

Depends on: Task 2

Source requirement R3 and acceptance A3. In `tests/paid/harness.py` add `Suite.coordinator_on_menu(self) -> bool`: it reads the screen of `self.coordinator.handle` with `Suite.screen` and returns True when the screen holds both "Enter to select" and "Esc to cancel" (the footer of the `AskUserQuestion` menu in the captured screen `.dev/tasks/done/TASK-WF-designSpec-20261204-231345/artifacts/evidence/screens/C1-coordinator.txt`); it returns False when `self.coordinator` is None or has no handle, and when reading the screen raises `HarnessError` or `OSError`; it makes no model call. Change the probe inside `Suite.wait_relay` so that it still returns the message of the ask when one is found (a found message always wins), and otherwise raises `HarnessError` with a text that names the cause ("the coordinator opened a question menu instead of reading the relay messages") when `coordinator_on_menu()` is True. `HarnessError` is the stop signal of the suite: the `case` context manager in `tests/paid/test_terminal_asks_real.py` sets `suite.halted`, so every later case is skipped with its existing "OPEN BLOCKER" message and no further wait is spent. `Suite.wait_relay` has one caller, `delivered_within_limit` in `tests/paid/test_terminal_asks_real.py`, which needs no change.

Tests that run the real `wait_relay` must stay green: `test_wait_relay_returns_the_earliest_relay_message_or_none` in `tests/paid/test_harness.py` builds a `Session` with the handle "h", so its `Suite.screen` must be patched to a normal screen (the other tests stub `wait_relay` and are unaffected).

Acceptance criteria:
- A free test in `tests/paid/test_harness.py` holds, as a constant, a trimmed copy of the captured menu screen (its last lines, from the "Report format" question to "Esc to cancel") and a normal coordinator screen (a running Bash call); `coordinator_on_menu()` is True for the first and False for the second, False with no coordinator, and False when `Suite.screen` raises `HarnessError`.
- A free test shows that `wait_relay` raises `HarnessError` whose text names the question menu when the transcript holds no relay message for the ask and the screen is the menu, without sleeping (`time.sleep` patched to fail the test if called), and that it returns the message when the transcript holds one even though the screen is the menu.
- A free test shows that the suite stops as for any harness error: a case whose `wait_relay` raises `HarnessError` sets `suite.halted` through `case`, and the next `case` is skipped with the "OPEN BLOCKER" message.
- `test_wait_relay_returns_the_earliest_relay_message_or_none` and the other `wait_relay` tests of `tests/paid/test_harness.py` pass, and `uv run pytest tests/paid -q` passes.

## Task 4: Record the coordinator's tool calls in the case evidence and run the free gates

Depends on: Task 3

Source requirement R4 and acceptance A4, A5. In `tests/paid/timing.py` add `tool_names(path: Path) -> list[str]`: the names of the `tool_use` blocks of the assistant records of a transcript in file order (for example `["Bash", "AskUserQuestion"]`), the empty list for a missing or unreadable file, never raising; reuse `records(path)` and the record shape that `check_scan` already reads. Record the list where every case ends (F1), not in `delivered_within_limit`: Task 3 makes `wait_relay` raise on the menu before any line after it runs, and C0 and C3 never call that function. In the `finally` of `case` (`tests/paid/test_terminal_asks_real.py`), just before `suite.save(name, suite.notes)`, set `suite.notes["coordinator_tools"] = timing.tool_names(suite.coordinator.transcript)` only when `suite.coordinator` is not None and its `transcript` is already set, and leave the key out otherwise (F1, N1). Do not call `suite.coordinator_transcript()` there: when the path is not resolved yet it waits up to 120 s and raises `HarnessError`, which would replace the case's own error and skip `suite.save` (N1). `delivered_within_limit` is not changed.

Acceptance criteria:
- A free test in `tests/paid/test_harness.py` shows `tool_names` giving `["Bash", "AskUserQuestion"]` for a small transcript file built like the one in the existing `check_file` helper with one `Bash` and one `AskUserQuestion` call, `[]` for a missing path and `[]` for a file that is not JSON.
- A free test (F1) enters the real `case` context with a suite whose coordinator transcript holds one `Bash` and one `AskUserQuestion` call, raises the Task 3 menu `HarnessError` inside it, and shows that the error propagates, `suite.halted` is set, and the saved `<case>.json` holds `coordinator_tools == ["Bash", "AskUserQuestion"]`; a second run with `suite.coordinator` None saves the case without that key and without a new error. A third run with `suite.coordinator` set but its `transcript` None (N1) enters the real `case` and raises a plain `AssertionError` inside it, and a fourth does the same with `BudgetStop`: each time the original error propagates unchanged, the case JSON is still written, the key is absent, and no wait happens (`Suite.transcript` and `time.sleep` patched to fail the test if called).
- `uv run pytest tests/paid -q`, `make lint` and `make test` pass; `uv run ruff format --check src/ tests/` is clean.
- `git status --short` shows no changed path outside `tests/paid/` and this package, and no `.claude/` path.

## Phase 3: One gated paid run

## Task 5: Run the paid suite once after the coordinator's go and report the result

Depends on: Task 4

Source requirement R5 and acceptance A6. Stop rule first: this task starts only when the coordinator (COORD-IronClaude) has sent the go for the paid run in this session; write its words and the time to `./artifacts/go.md`. Without that file, end this task as blocked with that reason, spend nothing and report to the coordinator.

Before any spend, record in `./artifacts/rerun-report.md` that these pass: `uv run pytest tests/paid -q`, `uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q` (seven cases), `make lint` and `make test` (cite the logs of Task 4). Create the folder `./artifacts/evidence`. Then run once, from the repository root, exactly: `IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=<this package's ./artifacts/evidence folder as an absolute path> uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -s -rP`, under the caps in `tests/paid/budget.py` (expected spend about 10 USD); run only that test file so `tests/paid/test_gate_canary.py` does not run. If the switches or credentials are not available, end the task as blocked with that reason and do not fake evidence. If a cap is hit or a case fails, stop, write the report with what happened and do not rerun.

`./artifacts/rerun-report.md` holds the exact command, the spend from the case evidence, each case result with the body its relay message printed (from the `-s` or `-rP` output or `relay-messages.txt` in the evidence folder), the `coordinator_tools` list of each case, the value recorded for the type of C4's push message and the ledger `receipt` against the transport `msg_` id (no equality asserted), and, when C4 ran, the paths of the title and sweep captures with whether the `paid-test:` prefix survived in `terminal.title` at ask and at end. It states whether the coordinator opened a question menu in any case. Write `./artifacts/u3-gate-inputs.md` with those capture paths and the observation only; the gate decision itself belongs to the coordinator.

Acceptance criteria:
- `./artifacts/go.md` exists, or the task ended as blocked with the missing-go reason and no spend.
- `./artifacts/rerun-report.md` and `./artifacts/u3-gate-inputs.md` exist, cite the evidence folder paths, and show the pre-spend results, the exact command and the result of each of C0 to C6 (a skipped case says why).
- The command ran once: the report shows one start time and no second run; a failed case is reported as a finding, not retried.
- `git status --short` shows no change under `src/superclaude/cli/asks/`.
