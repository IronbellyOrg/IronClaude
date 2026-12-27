---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part10Request-20261227-162716
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# The runner, first change: one model call (issue 1671, part 10, change 1 of 3)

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

- P1, split: the whole part does not fit under 1,500 lines, so it is three change requests in this order. Change 1 (this plan): one call, `ftd/calls.py`. Change 2: the rows and the pilot and scored-run commands, `ftd/runner.py` (arms, resume, order, forecast, freeze checks, check records, end-to-end PASS and FAIL). Change 3: the label sheet and the size report, their own pull request as the part's text says. Only change 1 is planned here.
- P2: every call uses the supervisor role `seat` (the list is `calls.ROLES` of `decide/eval/calls.py`), an `arm_kind` of `review`, so the Decide-only leak rule is not applied, and a config name `ftd-A` or `ftd-B`.
- P3: one `Unit` per step and ask, `UnitKey(arm, case, repeat, "<step>-<ask>")`. Its folders and the supervisor's `models.jsonl` live under `private/<study>/`.
- P4: the token counters are read from the `usage` of the stream's `result` event: input, cache-read input, cache-write input and output. The reply identifier is the `id` of the `message` of an `assistant` event. Both are UNVERIFIED against a real stream; the pilot of change 2 stops when either is absent from its first reply.
- P5: a finished reply that lacks a counter is invalid, an outside fault, and is not launched again, because a reply that arrived is never launched again. A missing identifier is stored as null and does not by itself make a call invalid (FR-35 does not list it).
- P6: an identifier already seen in the study makes the later call invalid, an outside fault, not launched again. The caller passes the seen identifiers.
- P7: the call time limit is the supervisor's fixed 600 seconds (`CALL_TIMEOUT_S`, `runner_env.py`). The analysis plan of part 11 states that number.
- P8, classes: the method's own failures are a call past the time limit and a second unparseable reply in a row. Every other invalid call is an outside fault: gateway error, rate limit, connection fault, another model served, no proof of the served model, a reply that arrived with no completion record, a missing counter, a proxy or program that did not start, an error with no reply, a repeated identifier.
- P9, proxy model list: the proxy is started with `XDG_CACHE_HOME` set to a new empty folder, so it loads the model list shipped in the repository, which the freeze covers, and not a downloaded one.
- P10: an unparseable reply is asked again once with the same prompt, as ask 2. The caller passes the reply reader; `calls.py` does not choose one.

## Phase 1: Read one saved attempt

## Task 1: Turn a saved attempt into a call entry

Create `F/ftd/calls.py` with a function that reads one attempt folder of the supervisor (`complete.json`, `stdout.jsonl`) and returns a dictionary of the call entry that `_CALL` of `F/ftd/formats.py` describes: step, ask, attempt, timed_out, requested_model, served_model, tokens (input, cache_read, cache_write, output), seconds, reply_id. Use `evidence.read_stream_file` of `src/superclaude/cli/review/decide/eval/evidence.py` for what it already reads; read the four counters and the identifier from the stream's lines (P4). Create `F/tests/test_calls.py`.

Acceptance criteria:
- A stream with 2 plain and 5,000 cached input tokens gives counters that add to 5,002 input.
- A stream with no usage, or with one counter absent or not a whole number of 0 or more, gives null for that counter and never 0.
- A stream with no `assistant` message identifier gives a null `reply_id`; an attempt with no stream file gives null counters and identifier.
- Each returned entry passes the `_CALL` check inside a repeat row written with `formats.write_records`.
- `./artifacts/t1-red.md` and `./artifacts/t1-green.md` hold the failing and passing runs.

## Phase 2: Make one step

## Task 2: Run one unit through the supervisor and return every attempt

Depends on: Task 1

In `F/ftd/calls.py` add a function that takes a `Supervisor` (`decide/eval/runner_supervisor.py`), the case, arm, repeat, step, ask, prompt, model, effort and the private study folder, builds one `Unit` (P2, P3), runs it with `run_unit`, and returns the reply, whether it is valid and the call entries of all its attempts. Add a function that returns a `Deps` (`runner_env.py`) from a given one with two wraps: `capture` marks a timed-out call not retryable and marks a reply with a missing counter invalid and not retryable (P5); `proxy_start` passes the cache folder of P9 (`proxy.start` passes `env` to `open_proxy`).

Acceptance criteria:
- With a fake process that writes a stream and a fake proxy that writes one served line to its log, a call is valid, its entry has the served model, and no real process or socket is used.
- A call past the time limit has exactly one attempt and `timed_out` true (FR-35).
- A call served by another model, and a call whose proxy log has no served line, are invalid.
- A call with an infrastructure fault is retried by the supervisor's own retries only, and every attempt is in the returned entries with its own counters, null when unknown.
- A finished unit run again returns the same entries and launches no process.
- A reply that arrived without a completion record is returned as interrupted and is not launched again.
- The proxy is started with an `XDG_CACHE_HOME` that is an empty folder; a model list in the user's own cache is not the one a process with that environment loads (checked with `models.py` of `src/superclaude/skills/ccsession-tag/`).
- `./artifacts/t2-red.md` and `./artifacts/t2-green.md` hold the failing and passing runs.

## Phase 3: Judge the step

## Task 3: Give each failure its class and ask once more

Depends on: Task 2

In `F/ftd/calls.py` add a function that runs one step of one repeat: it calls the function of Task 2 as ask 1, applies the given reply reader (`parse_review`, `parse_find` or `parse_disprove` of `F/ftd/reply.py`, whose result has `error`), asks once more as ask 2 when the reply is unparseable (P10), rejects an identifier that was seen before (P6), and returns the parsed reply, every call entry and, on failure, the class `outside` or `own` with a reason word from a fixed list (P8).

Acceptance criteria:
- An unparseable first reply and a good second one give the parsed second reply and two entries, asks 1 and 2.
- Two unparseable replies in a row are class `own`; a time limit is class `own`; a rate limit left after the retries is class `outside`.
- A repeated identifier makes the later call class `outside`; two null identifiers are not a repeat.
- Each reason of P8 is produced by a test, and no other reason word exists.
- A missing counter is class `outside` and no further ask is made.
- An error of the reader or of the supervisor's lock or input checks is not turned into a class: it stops the run.
- `./artifacts/t3-red.md` and `./artifacts/t3-green.md` hold the failing and passing runs.

## Phase 4: Records

## Task 4: Describe the call layer and record the checks

Depends on: Task 3

Add to `F/README.md` the lines for `ftd/calls.py` and `tests/test_calls.py`, and to `F/LEFT-OUT-RULES.md` a section with P2 to P10 and the known limits. Add the new files to a model-name test as `F/tests/test_freeze.py` does. Save, each with `superclaude evidence capture --kind command`: `uv run pytest F -q`, `make lint`, `make verify-sync`, `uv run ruff check F`. A failure is recorded and reported. `make test` is not run: quote the coordinator's message.

Acceptance criteria:
- Each statement about the code in the new `LEFT-OUT-RULES.md` section is checked by running the code on made-up folders, clause by clause; the check script is saved under `./artifacts/` and `./artifacts/t4-doc-checks.md` holds its run.
- `ftd/calls.py` imports nothing that the purity tests of the scoring modules forbid for them to change: `F/tests/test_score_purity.py` and `F/tests/test_arm_a_purity.py` pass unchanged.
- The files `ftd/calls.py` imports from `src/superclaude/` are in the frozen set of `ftd/freeze.py` on the real folder's imports.
- `./artifacts/t4-all-tests.md`, `./artifacts/t4-lint.md`, `./artifacts/t4-verify-sync.md`, `./artifacts/t4-ruff.md` and `./artifacts/t4-make-test.md` hold the runs or the quoted message.
- `./artifacts/t4-counts.md` holds added, deleted and total counted lines (below 1,500) and the scope check.
- `./artifacts/t4-red.md` is the saved failing run of the changed test files.
