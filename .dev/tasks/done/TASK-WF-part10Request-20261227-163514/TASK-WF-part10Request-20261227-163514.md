---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part10Request-20261227-163514
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# The runner, first change: one model call (issue 1671, part 10, change 1 of 4)

Source: ./source.md
Goal: one function makes one step of one repeat through the existing supervisor and returns a call entry for every attempt, with four token counters, the reply identifier and the failure class, tested with a fake model.

## Constraints

- F is `.dev/eval-workspaces/exp-find-then-disprove/`. Only files under F and `.dev/tasks/` change. Nothing under `.claude/` or `.dev/issues/` is staged. No change under `src/`.
- Fewer than 1,500 counted changed lines, without `.dev/tasks/`. If the count reaches 1,500, stop and tell the coordinator before anything is published.
- Each task writes its tests first and saves the failing run under `./artifacts/` before it writes the code.
- No real or paid model call and no network connection, in code paths the tests run and in the tests. Tests replace the process, the proxy and the clock through `Deps`. No model name in code, tests or documents; the model is an argument with no default.
- `F/SPEC.md` wins over `F/DESIGN.md`. Existing modules under `F/ftd/` do not change. No count is computed in two places. No second retry system: only the supervisor's retries and the one further ask of FR-14.
- No follow-up issue is created. No full test run on this machine: the hosted checks are the full gate (coordinator message msg_ecaebc9d578e). The plan makes no commit, push or pull request.

Plan decisions, each for the coordinator to approve.

- P1, split: the whole part is about 3,100 counted lines, so it is four change requests in this order, each estimated with its tests and documents. Change 1 (this plan), one call, `ftd/calls.py`: about 850 (code 300, tests 500, documents 50). Change 2, the rows of both arms from a case and its calls, including what a row does with two findings of one id and saving each finding's claim and fix text under `private/`: about 800. Change 3, the pilot and scored-run commands (resume, order, forecast, freeze checks, check records, end-to-end PASS and FAIL): about 950. Change 4, the label sheet, the size report and the list of generated files over 1,000 lines with their sha256, its own pull request as the part's text says: about 650. Only change 1 is planned here.
- P2: every call uses the supervisor role `seat` (the list is `calls.ROLES` of `decide/eval/calls.py`), an `arm_kind` of `review`, so the Decide-only leak rule is not applied, and a config name `ftd-A` or `ftd-B`.
- P3: one `Unit` per step and ask, `UnitKey(arm, case, repeat, "<step>-<ask>")`, with the one model argument used both as `Unit.model` and as `Unit.launch`. Its folders and the supervisor's `models.jsonl` live under `private/<study>/`.
- P4: the token counters are read from the `usage` of the stream's `result` event: input, cache-read input, cache-write input and output. The reply identifier is the `id` of the `message` of an `assistant` event. Both are UNVERIFIED against a real stream; the pilot of change 3 stops when either is absent from its first reply.
- P5: a finished reply that lacks a counter is an outside fault (FR-35). The `capture` wrap marks it invalid and retryable, so the supervisor's two retries apply to it as to the other outside faults. A missing identifier is stored as null and does not by itself make a call invalid (FR-35 does not list it).
- P6: an identifier already seen in the study makes the later call an outside fault; the finished unit is not launched again. The caller passes the seen identifiers without those of the step being read; the step function adds those of this step's earlier attempts and asks (R2:B1).
- P7: the call time limit is the supervisor's fixed 600 seconds (`CALL_TIMEOUT_S`, `runner_env.py`). The analysis plan of part 11 states that number. A call timed out when its return code is 124 or its seconds reach 600.
- P8, classes and reasons, judged in this order, the first that holds:
  - `time_limit`, class own: the call timed out. This comes before any look at counters or proof.
  - `program_not_started`, outside: the supervisor raised `E-LAUNCH` (no `complete.json`), or a later run reads that attempt as interrupted with an empty stream and no served line.
  - `proxy_not_started`, outside: the attempt's `rules` is `PROXY`.
  - `reply_not_recorded`, outside: interrupted with a non-empty stream.
  - no finished reply, outside, by the text of the stream's `result` event and of `stderr.log`: `connection_fault` (`gateway unreachable` or `Connection error`), else `rate_limit` (429), else `gateway_error` (500, 502, 503 or 504), else `error_no_reply`. These texts are UNVERIFIED against a real program; all four are outside faults either way.
  - finished reply, outside: `other_model` (status `substituted`), `model_not_proven` (any other invalid row of `capture`, an alias line included), `missing_counter`, `repeated_id`.
  - `unparseable`, class own: two unparseable replies in a row.
- P9, proxy model list: the proxy is started with `XDG_CACHE_HOME` set to a new empty folder, so it loads the model list shipped in the repository, which the freeze covers, and not a downloaded one.
- P10: an unparseable reply is asked again once with the same prompt, as ask 2. The caller passes the reply reader; `calls.py` does not choose one.

## Phase 1: Read one saved attempt

## Task 1: Turn a saved attempt into a call entry

Create `F/ftd/calls.py` with a function that takes one attempt folder of the supervisor (`eval/attempt-<n>/` of a unit) with the step, ask and requested model as arguments, and returns a dictionary of the call entry that `_CALL` of `F/ftd/formats.py` describes: step, ask, attempt (from the folder name), timed_out, requested_model, served_model, tokens (input, cache_read, cache_write, output), seconds, reply_id. The served model comes only from `proxy.log`, read with `read_log` of `src/superclaude/cli/review/decide/eval/evidence.py`; the model name inside the stream is not proof. `timed_out` and `seconds` come from `complete.json` (P7). The counters and identifier come from the lines of `stdout.jsonl` (P4). A stopped attempt has no `complete.json` and may have only `stdout.jsonl.part`: read that file, give `timed_out` false and `seconds` null. Create `F/tests/test_calls.py`.

Acceptance criteria:
- A stream with 2 plain and 5,000 cached input tokens gives counters that add to 5,002 input.
- A stream with no usage, or with one counter absent or not a whole number of 0 or more, gives null for that counter and never 0.
- A stream with no `assistant` message identifier gives a null `reply_id`; an attempt with no stream file gives null counters and identifier.
- The served model is null when `proxy.log` has no served line, also when the stream names a model.
- An attempt without `complete.json`, with only `stdout.jsonl.part`, gives an entry with `timed_out` false, `seconds` null and what the partial stream holds.
- Each returned entry passes the `_CALL` check inside a repeat row written with `formats.write_records`.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing and passing runs.

## Phase 2: Make one step

## Task 2: Run one unit through the supervisor and return every attempt

Depends on: Task 1

In `F/ftd/calls.py` add a function that takes a `Supervisor` (`decide/eval/runner_supervisor.py`), the case, arm, repeat, step, ask, prompt, model, effort and the private study folder, builds one `Unit` (P2, P3), runs it with `run_unit`, and returns the reply, whether it is valid, the call entries of all its attempt folders and the P8 reason of the last attempt when invalid. Catch the `RunnerError` with code `E-LAUNCH` and return reason `program_not_started`; every other error goes on. Add a function that returns a `Deps` (`runner_env.py`) from a given one with two wraps: `capture` judges the time limit first and marks a timed-out call not retryable, then marks a finished reply with a missing counter invalid and retryable (P5); `proxy_start` passes the cache folder of P9 (`proxy.start` passes `env` to `open_proxy`).

Acceptance criteria:
- With a fake process that writes a stream and a fake proxy that writes one served line to its log, a call is valid, its entry has the served model, and no real process or socket is used.
- A call past the time limit, made with a stream that has no `result` line and a proxy log with no served line, has exactly one attempt, `timed_out` true and reason `time_limit`.
- A call served by another model, and a finished call whose proxy log has no served line, are invalid.
- An invalid attempt that `capture` or the wrap marks retryable is retried by the supervisor's own retries only, and every attempt is in the returned entries with its own counters, null when unknown.
- A program that does not start gives reason `program_not_started` on the first run and again when the same unit is run a second time.
- A finished unit run again returns the same entries and launches no process.
- A reply that arrived without a completion record gives reason `reply_not_recorded` and is not launched again.
- The proxy is started with an `XDG_CACHE_HOME` that is an empty folder; a model list in the user's own cache is not the one a process with that environment loads (checked with `models.py` of `src/superclaude/skills/ccsession-tag/`).
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` hold the failing and passing runs.

## Phase 3: Judge the step

## Task 3: Ask once more and give the step its class

Depends on: Task 2

In `F/ftd/calls.py` add a function that runs one step of one repeat: it calls the function of Task 2 as ask 1, rejects an identifier that was seen before (P6), applies the given reply reader (`parse_review`, `parse_find` or `parse_disprove` of `F/ftd/reply.py`, whose result has `error`), asks once more as ask 2 when the reply is unparseable (P10), and returns the parsed reply, every call entry and, on failure, the class `outside` or `own` with its reason word of P8. The words are one fixed list in `calls.py`.

Acceptance criteria:
- An unparseable first reply and a good second one give the parsed second reply and two entries, asks 1 and 2.
- Each reason word of P8 is produced by a test with the class P8 gives it, and no other word exists.
- A time limit stays `time_limit` when counters and proof are missing too; a rate limit left after the retries is class `outside`.
- A repeated identifier makes the later call class `outside`; two null identifiers are not a repeat; running a finished step again with the identifiers of the other steps does not mark its own as repeated.
- An ask 2 that returns ask 1's identifier ends as class `outside`, reason `repeated_id` (R2:B1).
- An outside fault is followed by no further ask.
- An error of the reader, or of the supervisor's lock or input checks, is not turned into a class: it stops the run.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` hold the failing and passing runs.

## Phase 4: Records

## Task 4: Describe the call layer and record the checks

Depends on: Task 3

Add to `F/README.md` the lines for `ftd/calls.py` and `tests/test_calls.py`, and to `F/LEFT-OUT-RULES.md` a section with P2 to P10 and the known limits. Add the new files to a model-name test as `F/tests/test_freeze.py` does. Save, each with `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `make verify-sync`, `uv run ruff check F`. A failure is recorded and reported. `make test` is not run: quote the coordinator's message.

Acceptance criteria:
- Each statement about the code in the new `LEFT-OUT-RULES.md` section is checked by running the code on made-up folders, clause by clause; the check script is saved under `./artifacts/` and `./artifacts/t4-doc-checks.md` holds its run.
- `ftd/calls.py` imports nothing that the purity tests of the scoring modules forbid for them to change: `F/tests/test_score_purity.py` and `F/tests/test_arm_a_purity.py` pass unchanged.
- `freeze._imported` of `F/ftd/freeze.py`, run on the real `ftd/calls.py`, lists the `src/superclaude/` files it imports (`frozen_set` refuses on the real folder until part 11 adds its plan files).
- `./artifacts/t4-all-tests.md`, `./artifacts/t4-lint.md`, `./artifacts/t4-verify-sync.md`, `./artifacts/t4-ruff.md` and `./artifacts/t4-make-test.md` hold the runs or the quoted message.
- `./artifacts/t4-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check.
- `./artifacts/t4-red.md` is the saved failing run of the changed test files.
