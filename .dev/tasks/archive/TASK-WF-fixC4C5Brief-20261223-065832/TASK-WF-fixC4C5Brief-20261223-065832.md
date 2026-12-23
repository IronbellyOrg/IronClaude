---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-fixC4C5Brief-20261223-065832
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Keep a worker's question open until it is really answered, and let the paid test read what the coordinator read

Source: ./source.md
Goal: On the texts captured in the second paid run, the sweep keeps the C4 worker's question open until a real reply, and the paid test reads the question message and the relay message, with free tests for each. No paid run.

## Constraints

- No paid run: no test is run with `--paid-run` or `IRONCLAUDE_PAID_RUN=1`, and no model session is started.
- The pass rule stays: the received relay message plus the ledger record.
- `MACHINE_PREFIXES` in `src/superclaude/cli/sweep/asks.py` is unchanged (issue 1628 decided that the background-task notice is not added there).
- A selection ask and a marker ask are settled exactly as today.
- The pull request says `Refs IronbellyOrg/IronClaude#1332`, never a closing word. No merge.

## Phase 1: Product

## Task 1: Settle a Bash ask only on a real answer

In `src/superclaude/cli/sweep/asks.py`, `_dispatch_all` (near line 350) counts a Bash `orchestration ask` as answered on any result of that command that is not an error and does not match `_PENDING_RESULT`. Orca's ask returns at once, and a worker may run it in the background, so both a send receipt and Claude Code's background notice close the question today.

Write one function in that file that, for the records of one transcript, gives for each Bash ask the uuid of the record that answered it, and use it in `_dispatch_all` and in `_settled_by` of `src/superclaude/cli/asks/decision_ingest.py` (near line 924, dispatch asks only). Its rules:

- The ask command's own result answers it, as today, except when it is an error, matches `_PENDING_RESULT`, is a send receipt (a line `Question msg_<id> sent.`, or `"pending":true` with or without a space), or, for a command without `--wait`, starts with `Command running in background` or `Command was moved to the background`.
- Otherwise a later result of a Bash `orchestration check` command without `--all` and `--peek` answers it when it holds a reply with the subject `Re: Question`. Skip leading JSON lines with `_keepalive` true; if the rest parses as JSON, read each of `result.messages` and its `subject`; otherwise a message runs from its `msg_` line to the next, and its subject is a line holding only `Re: Question` after trimming. Judge each reply on its own (F1). A reply whose text holds `Decide it yourself and say what you chose` is Orca's own notice and does not count. One reply answers the latest still-open ask that came before it. Do not apply `_PENDING_RESULT` to the reply text.

Update the module's opening description (lines 9 to 20) to say the same.

Add free tests to `tests/sweep/test_asks.py` with these captured texts: the background notice `Command running in background with ID: bfdjzbixq. Output is being written to: /tmp/x.output.`; the receipt `Question msg_1cebaa22ba17 sent.` followed by `Next: End your turn; Orca wakes you with the answer.`; the compact JSON receipt with `"pending":true`; a plain check result `msg_1 status from run:run_1`, `  Re: Question`, `  Use A.`; and the same with Orca's give-up text. Add JSON check results (F1), built like the captured question result (a keep-alive line, then compact JSON): a real reply, a give-up reply, and both together.

Acceptance criteria:
- After the background notice or either receipt the ask is still listed; after a later real reply, plain or JSON, it is gone, also beside a give-up notice; after the give-up notice alone it is still listed (F1). Each new test fails on the unchanged code; that output is saved in `./artifacts/t1-before.log`.
- An `--all` or `--peek` check result and a reply that comes before the ask do not settle it. With two open asks one reply settles the later one only.
- A `--wait` ask with a background notice, and a plain answer as the command's own result, settle it as today.
- A reply that mentions a timeout settles the ask.
- `_settled_by` returns the reply record's uuid for a dispatch ask answered by a later reply, checked by a test in `tests/asks/test_decision_cursor.py`.
- `tests/sweep`, `tests/asks` and `tests/paid` pass unchanged apart from the added tests; `detect_asks` callers in `src/superclaude/cli/sweep/probes.py` and `src/superclaude/cli/asks/decision_ingest.py` keep their signatures.

## Task 2: A background-task notice does not split one question into two

Depends on: Task 1

In `detect_asks` of `src/superclaude/cli/sweep/asks.py`, `is_copy` drops a marker line that repeats a Bash ask unless a person's reply lies between the two records. Claude Code records a finished background command as a user record starting `<task-notification>`, which `_is_human_reply` takes for a person. Once Task 1 keeps the Bash ask open, a worker that also writes an ask block after that notice would be relayed twice. In `is_copy` only, do not count such a record as a person's reply.

Acceptance criteria:
- A test in `tests/sweep/test_asks.py` with a Bash ask, a `<task-notification>` user record and a marker line with the same question lists one ask; it lists two on the unchanged code.
- A person's reply between the two still gives two asks.
- `MACHINE_PREFIXES` and `_is_human_reply` are unchanged.

## Phase 2: Paid test harness

## Task 3: Read the question message and the plain-text check result

In `tests/paid/timing.py`, `check_scan` (near line 221) rejects a message without a `subject` and counts any result that is not JSON as unreadable. Accept a missing `subject` as empty for a message of type `question` only. Read the plain layout: the first line is `msg_<hex> <type> from <sender>`; the lines after a header that start with two spaces belong to it, with the two spaces removed; the first is the subject and the rest the body, except that a `question` message has no subject line; a later header starts the next message; other unindented lines after a message are ignored. A result whose first line is not a header stays unreadable. Such a message has no delivery id and no run id.

Add free tests to `tests/paid/test_harness.py` with the captured texts: the question `{"id": "msg_1cebaa22ba17", "type": "question", "from": "ctx_1", "body": "DECISION NEEDED: use A or B?"}` in a JSON check result, and the plain relay result `msg_666d76fa35dc status from ask-relay`, `  Ask relay`, `  [ASK-RELAY] <ask id>`, `  Kind: marker`.

Acceptance criteria:
- `push_message(scan, "use A or B")` finds the question, and `first_relay(scan, <ask id>)` finds the plain relay with its message id. Both tests fail on the unchanged code; saved in `./artifacts/t3-before.log`.
- A status message without a `subject` is still rejected; other non-JSON text is still counted as unreadable.
- The existing `check_scan` tests pass unchanged, and `delivered_within_limit`, `busy_facts` and `mailbox_arrival` need no change.

## Task 4: Keep the coordinator's wait in the foreground

In `tests/paid/harness.py`, the coordinator is launched at line 427 through `_claude` with `env_prefix` shared by every session. For the coordinator session only, add `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` to the assignments in front of its `claude` command. Say in a comment that Claude Code otherwise moves a waiting command to the background when a message arrives, and that this effect of the variable is not yet proven.

Acceptance criteria:
- A free test in `tests/paid/test_harness.py` shows the coordinator's launch command holds the assignment and a worker's does not.
- `tests/paid/test_harness.py` line 141 (`self._claude("coordinator"` in the source) still holds, and `start_worker` keeps its signature.

## Phase 3: Third run

## Task 5: Write what the third paid run covers and how it is started

Depends on: Task 4

Write `./artifacts/third-run.md`: the owner's go is needed for everything in it. First one short model session that shows whether a waiting command stays in the foreground when a message arrives with the variable of Task 4 set; if it does not, the full run is not started. Then the whole suite once, with the two commands of `.dev/tasks/done/TASK-WF-harnessFixBrief-20261223-034129/artifacts/rerun-command.md` changed only in the evidence folder and log name (`issue-1332-paid-run-3`). List what never ran live: C4's relay and ledger part, C5 after this change, all of C6. State the earlier estimate of 26.31 USD after C5 and that C6 is not measured.

Acceptance criteria:
- `./artifacts/third-run.md` holds the check command, the run command with `IRONCLAUDE_PAID_CAP_USD=60` and `IRONCLAUDE_PAID_CAP_CALLS=1440`, the short session's pass and fail meaning, and the list above.
- The reviewer finds the only differences from the earlier commands to be the run number.
- `uv run pytest tests/sweep tests/asks tests/paid -q -p no:cacheprovider` passes with the paid cases skipped; the output is saved in `./artifacts/t5-free-tests.log` and no skipped case is called live proof.
