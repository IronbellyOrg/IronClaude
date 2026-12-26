---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan01SessionRea-20261226-130259
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Session reader and per-task rows (issue 1666, part 01)

Source: ./source.md
Goal: A standard-library reader under `.dev/eval-workspaces/exp-cost-recording/` turns saved client session files and a finished package's task record into rows of tokens and time per task, proven on made-up session files with hand-counted values, with no message text in any output.

## Constraints

- Only files under `.dev/eval-workspaces/exp-cost-recording/` and `.dev/tasks/` change. No installed command, skill, agent or hook changes, nothing under `src/` changes, and no file of `.dev/eval-workspaces/exp-finding-followups/` (issue 1674) changes.
- `expcost/sessions.py` and `expcost/record.py` use the Python standard library only and import nothing from the repository.
- No paid call, no model call and no network call, in code or in tests.
- No message text is stored or printed: outputs hold field names, model names, ids, numbers and timestamps only. Test files are made up and hold a marker string where real text would be.
- Words used in every task. A "session file" is the client's saved log of one conversation, one JSON record per line, named `<session>.jsonl`. A "helper file" is a sub-agent's log named `agent-<agentId>.jsonl`, found under the folder `<session>/subagents/` at any depth. A "package" is one task folder; its "task record" is its `progress.md`, whose line grammar is in `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` (start line at line 38, complete or blocked line at line 57, retry at line 102, halt at line 103, FINAL at line 243).
- Session record shapes the reader relies on. A reply line has `type` equal to `assistant`, a `timestamp`, a `requestedModel`, and a `message` with `id`, `model` and `usage` (`input_tokens`, `output_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens`); one reply can be written over several lines with the same `message.id`. A running total is a record with `type` equal to `cost-state` and a `modelUsage` map per requested model (`inputTokens`, `outputTokens`, `cacheReadInputTokens`, `cacheCreationInputTokens`); it has no timestamp. A tool call is an item of `message.content` with `type` equal to `tool_use`, a `name` and an `input`. A sub-agent start is a tool call named `Agent` (input keys `description`, `prompt`, `subagent_type`, sometimes `name` and `model`) whose tool result carries `agentId`.
- Output field names for tokens and time follow `src/superclaude/cli/review/telemetry.py` lines 76 to 80: `tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`, `wall_s`.
- Each task writes its listed tests first and sees them fail before writing the code they test.
- The test command for this plan is `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q`. The full repository test run is not part of any task.

## Phase 1: Workspace and made-up session files

## Task 1: Create the experiment folder and the builders of made-up session files

Create `.dev/eval-workspaces/exp-cost-recording/` with: an empty package file `expcost/__init__.py`; a `conftest.py` at the experiment root that puts that root on the import path, so tests import `expcost` and `builders` by plain name (the sister experiment imports by plain name the same way, `.dev/eval-workspaces/exp-finding-followups/test_schema.py` line 4); `tests/builders.py` with small functions that write made-up session files, helper files and a task record into a folder the test gives them; and `tests/test_builders.py`.

The builders write records of the shapes listed in the Constraints: `reply(...)` for one reply line (reply id, requested model, answering model, four counts, timestamp), `total(...)` for a running-total record, `tool_call(...)` for a tool call with a name, an input and a timestamp, `agent_start(...)` for an `Agent` call plus its result line with `agentId`, `write_session(folder, name, records)` and `write_helper(folder, session_name, agent_id, records, depth)` which places `agent-<agentId>.jsonl` under `<session>/subagents/` with `depth` extra folders in between. Every text field a real file would fill with message text is filled with the constant `MARKER = "PLANTED-TEXT-1666"`.

Acceptance criteria:
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` runs `tests/test_builders.py` and passes; before the builders exist it fails on import.
- `tests/test_builders.py` shows that `write_helper` with `depth=2` creates the file two folders below `subagents/`, and that every line of every built file parses as JSON.
- `git check-ignore -v .dev/eval-workspaces/exp-cost-recording/private/x` prints the rule at `.gitignore:171`, so a later `private/` folder stays out of git without a new ignore file.
- `git status --short` lists no changed path outside `.dev/eval-workspaces/exp-cost-recording/` and `.dev/tasks/`.

## Phase 2: Session reader

## Task 2: Read replies once per reply id, with strict count rules

Depends on: Task 1

Add `expcost/sessions.py` with `replies(path)` and the error class `UsageError`, and add `tests/test_replies.py`. `replies(path)` reads one session file or helper file and returns one record per `message.id` with the keys `call_id` (the reply id), `requested_model`, `served_model` (the `message.model` value), `tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`, `first_ts` and `last_ts` (first and last `timestamp` of the reply's lines).

Rules: within one file, when the lines of one reply carry counts that stay equal or rise, the last line's counts are used. A count that falls from one line to the next, a negative count, a count that is not a whole number, a reply line with no `usage`, a line that is not valid JSON, and two lines of one reply that name different answering models each raise `UsageError` with the file name and line number; none is turned into zero. Records of other types are skipped. Add `merge_replies(lists)`: when the same reply id appears in more than one file, the copy with the highest counts is kept and the reply counts once.

Acceptance criteria:
- `tests/test_replies.py` is written first and fails before `sessions.py` exists.
- A reply spread over three lines with rising counts, plus a copy in a second file, gives exactly one record with the last line's counts after `merge_replies`.
- A falling count, a negative count and a malformed record each raise `UsageError`, in three separate tests; a reply line with no `usage` raises it too.
- An older partial copy of a reply in a second file (lower counts) raises nothing and loses to the higher copy.
- No returned record holds the marker string `PLANTED-TEXT-1666`.

## Task 3: Read running totals and timestamped tool calls

Depends on: Task 2

Add to `expcost/sessions.py` the functions `running_totals(path)` and `tool_calls(path)`, and add `tests/test_totals_calls.py`.

`running_totals(path)` returns every `cost-state` record of a session file in file order, each as a mapping with its line number, and per requested model the four counts under the names `tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`. A `cost-state` record without `modelUsage` raises `UsageError`.

`tool_calls(path)` returns the tool calls of a session file or helper file in file order, each with `ts` (the line's `timestamp`), `tool` (the call's `name`), `reply_id` (the `message.id` of the reply that made the call), `tool_use_id`, and three derived values and nothing else from the input: `record_lines`, the list of task record lines the call writes, each as `(task_id, kind)` with `kind` one of `start`, `complete`, `blocked`, `retry`, `halt`, `ruling`, `final`; `record_path`, the `progress.md` path the input names, or `None`; and `starts_client`, true when a `Bash` call's command starts another model client. A call writes record lines when its tool is `Bash`, `Edit` or `Write`, its input names a path ending in `progress.md`, and its input holds text matching the start, verdict, retry, halt, Ruling or FINAL line shapes of `refs/ledger.md` (matched by the prefix `T<id>: start sha=`, `T<id>: complete verdict=`, `T<id>: blocked verdict=`, `T<id>: retry n=`, `T<id>: halt review=`, `T<id>: Ruling:` and `FINAL: `). `starts_client` is decided by one module constant, `CLIENT_START_PATTERNS`, a short list of regular expressions for a `claude` command run with `-p` or `--print`. The command text itself is never returned.

Acceptance criteria:
- `tests/test_totals_calls.py` is written first and fails before the two functions exist.
- Two running-total records in one file come back in file order with their line numbers and the four counts per requested model.
- A `Bash` call whose command appends `T1: start sha=` to a `progress.md` path gives `record_lines == [("1", "start")]`; one call that writes `T1: complete verdict=` and `T2: start sha=` gives both entries in the order written; an `Edit` call on `progress.md` is recognised the same way.
- A `Bash` call that only reads `progress.md` gives an empty `record_lines`.
- A `Bash` call that runs `claude -p` gives `starts_client` true; a call that only mentions the word in a file path gives false.
- No returned value holds the marker string, although the built calls carry it in their inputs.

## Task 4: Find helper files at any depth and export one row per helper call

Depends on: Task 3

Add to `expcost/sessions.py` the functions `helper_files(session_path)`, `helper_links(path)`, `helper_calls(session_path)` and `as_usage_row(row)`, the error class `MissingHelper`, and add `tests/test_helpers.py`.

`helper_files(session_path)` returns every `agent-*.jsonl` under the folder `<session>/subagents/` beside the session file, at any depth, as a mapping from helper id to path. `helper_links(path)` returns, for a session file or helper file, a mapping from each `agentId` found in the tool result of an `Agent` call to that call's `tool_use_id`, timestamp and a boolean `is_review`. `is_review` is decided by one module constant, `REVIEW_PATTERN`: true when the call's `subagent_type` ends with `-reviewer`, or its `name` or `description` input matches the case-insensitive pattern `\breview`; only the boolean is kept. A returned `agentId` with no helper file raises `MissingHelper`.

`helper_calls(session_path)` returns one row per helper started by the session or by any of its helpers (nested helpers included), with the keys `call_id` (the helper id), `parent` (the helper id of the starting helper, or `None` for the main session), `requested_model` and `served_model` (of the helper's replies; when a helper's replies name more than one, the row lists them joined by a comma in sorted order), the four token sums over the helper's own replies, `first_ts`, `last_ts`, `wall_s`, `is_review` and `status` (`ok`, or `no_replies` for an empty helper file). A helper file that no returned id points to is still read and gets `parent` equal to `"unlinked"`.

`as_usage_row(row)` maps one such row to the field names of the issue 1674 usage row (`USAGE_FIELDS` in `.dev/eval-workspaces/exp-finding-followups/schema.py` line 27): `tokens_in` to `input_tokens`, `tokens_cache_read` to `cache_read_tokens`, `tokens_cache_write` to `cache_write_tokens`, `tokens_out` to `output_tokens`, the rest by the same name, and the three caller fields `stage`, `role` and `packet` as empty strings. That schema file is read, never changed.

Acceptance criteria:
- `tests/test_helpers.py` is written first and fails before the functions exist.
- A helper file two folders below `subagents/` is found; a returned `agentId` with no file raises `MissingHelper`.
- A helper started by another helper appears with `parent` equal to the starting helper's id.
- A test loads `.dev/eval-workspaces/exp-finding-followups/schema.py` by file path with `importlib.util`, and checks that the keys of `as_usage_row(row)` equal `USAGE_FIELDS` exactly and that every field other than `stage`, `role` and `packet` is filled.
- `git diff --stat origin/integration -- .dev/eval-workspaces/exp-finding-followups/` prints nothing.
- `is_review` is true for a call with `subagent_type` `reflect-reviewer` and for a `general-purpose` call whose `name` holds `review`, and false for a plain lookup call.

## Phase 3: Row builder

## Task 5: Parse the task record and match every line to exactly one tool call

Depends on: Task 3

Add `expcost/record.py` with `parse_record(progress_path)`, `match_record(record_lines, calls)`, `task_spans(matched)` and the error class `UnmatchedRecord`, and add `tests/test_boundaries.py`.

`parse_record` reads a package's `progress.md` and returns its lines in order as `(task_id, kind)` with the kinds of Task 3; lines of other shapes (the header line, `PLAN:` lines, blank lines) are skipped. `match_record` takes those lines and the tool calls of all session files and helper files of the package (from `tool_calls`, filtered to calls whose `record_path` ends with the package folder name followed by `/progress.md`) and pairs them in order per `(task_id, kind)`: the first `("1", "start")` line with the first call that writes `("1", "start")`, and so on. If any record line has no call left, or any call writes a line the record does not hold, it raises `UnmatchedRecord` naming the task id, the kind and which side was missing; the caller then leaves the package out.

`task_spans(matched)` returns, per task id, `start_ts` (the time of the call that wrote its start line) and `end_ts` (the time of the call that wrote its first `complete` line, or its last `blocked` line if it has no `complete` line), plus the list of round ends (the time of each `complete`, `blocked` or `retry` line up to `end_ts`). Lines for a task after its `end_ts` (a re-review `complete` line, a Ruling) belong to no task. The reply that makes the call writing an end line belongs to the ending task; a reply whose call writes only a start line is outside the task, so the span opens right after that reply; one call that writes an end line and the next task's start line counts once, to the ending task.

Acceptance criteria:
- `tests/test_boundaries.py` is written first and fails before `record.py` exists.
- A record with a start line that no call wrote raises `UnmatchedRecord` naming that task and `start`; a call that writes a `complete` line missing from the record raises it too.
- A task with `blocked` then `complete` ends at the `complete` call; a task with two `blocked` lines and no `complete` ends at the second.
- A second `complete` line for task 3 written after the `FINAL:` line does not move task 3's `end_ts`.
- One call that writes `T1: complete` and `T2: start` gives task 1 an `end_ts` at that call and task 2 a span that opens after that call's reply.
- A record line written by a call inside a helper file is matched like one written by the main session.

## Task 6: Build rows per task, round, review and outside work, with tokens and time

Depends on: Task 4, Task 5

Add to `expcost/record.py` the functions `rows(package_dir, session_paths)` and `write_rows(rows, out_path)`, and add `tests/test_rows.py`.

`rows` reads the package's `progress.md`, the given session files and all their helper files, merges replies with `merge_replies`, and returns a list of mappings. Row kinds: `task` (one per task id), `round` (one per round of a task, numbered from 1), `review` (one per task, summing the helpers of that task whose `is_review` is true), and one `outside` row. Each row has `kind`, `task_id` (empty for `outside`), `round` (empty unless kind is `round`), `by_model` (per answering model the four token sums under the telemetry names), the four totals over all models, `replies` (a count), `wall_s` (elapsed seconds from first to last event of the row) and `work_s` (working seconds).

Placement: a main-session reply belongs to the task whose span holds its `last_ts`, by the boundary rules of Task 5; otherwise to `outside`. A helper's replies all belong to the task whose span holds the timestamp of the `Agent` call that started it; a nested helper follows its parent; an unlinked helper is placed by its first reply time; a helper started outside every task goes to `outside`. `task` rows plus the `outside` row hold every reply exactly once; `round` and `review` rows are breakdowns of their task and are not added again.

`work_s` is the length of the union of the row's event intervals: the events are the reply timestamps of the main session and of every helper in the row, merged into one sorted list; each gap between neighbours counts in full when it is at most `IDLE_CAP_S = 300` seconds and counts as zero otherwise, so two helpers working during the same minute give one minute. This is the rule of `measure` in `src/superclaude/cli/estimate/active_time.py` (line 88), rewritten here in a few lines because this file imports nothing from the repository.

`write_rows` writes one JSON object per line, keys in a fixed order.

Acceptance criteria:
- `tests/test_rows.py` is written first and fails before `rows` exists.
- On a made-up package with two tasks, one helper per task, one review helper and one reply before the first start line, every row equals a hand-counted expected value written out in the test, per answering model and per token kind.
- The sum of the `task` rows and the `outside` row equals the sum over all merged replies, for each of the four token kinds and for `replies`.
- Two helpers whose replies cover the same 60 seconds give `work_s == 60` for their task, not 120; a gap of 301 seconds adds nothing.
- A helper started after a task's `end_ts` and before the next start line lands in the `outside` row.
- The file written by `write_rows` parses line by line and does not hold the marker string.

## Task 7: Mark packages with outside model clients as incomplete and prove the privacy and import rules

Depends on: Task 6

Extend `rows` in `expcost/record.py`: collect every tool call with `starts_client` true from the package's session files and helper files; when there is at least one, every returned row gets `incomplete: true` and one extra row of kind `client_starts` lists, per such call, its timestamp, the task id it falls in (or empty) and nothing from the command. With none, every row has `incomplete: false` and no `client_starts` row is added. Add `tests/test_incomplete_privacy.py`.

Acceptance criteria:
- `tests/test_incomplete_privacy.py` is written first and fails before the change.
- A made-up package with one `Bash` call that runs `claude -p` gives `incomplete: true` on every row and one `client_starts` row with that call's timestamp; the same package without the call gives `incomplete: false` everywhere.
- A test builds a package in which every text field holds `PLANTED-TEXT-1666`, runs `replies`, `running_totals`, `tool_calls`, `helper_links`, `helper_calls`, `rows` and `write_rows`, and finds the marker string in no return value and in no written file.
- A test parses `expcost/sessions.py` and `expcost/record.py` with `ast` and fails if either imports a module that is not in `sys.stdlib_module_names` or imports from `superclaude`.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` passes with all test files of Tasks 1 to 7, and the tests open no network connection and start no other program (checked by reading the test files: no `subprocess`, `socket`, `urllib` or `http` import in `expcost/` or `tests/`).

## Phase 4: Document and read one real package

## Task 8: Write the README and read one real finished package

Depends on: Task 7

Add `.dev/eval-workspaces/exp-cost-recording/README.md`: what the folder is for (issue 1666, part 01), the functions of `expcost/sessions.py` and `expcost/record.py` with their inputs and outputs, the counting, boundary, helper and working-time rules in plain sentences, the record shapes the reader relies on, the test command, and a section "Known limits" that names: work started as a separate model client from the shell is in no row; the review rule is a name pattern (`REVIEW_PATTERN`); the client-start rule is a pattern list (`CLIENT_START_PATTERNS`); unknown record types are skipped, while a reply the reader cannot count is an error.

Then read one real finished package with the new code, as the source asks ("the reader is written against real files"): choose the newest folder under `.dev/tasks/done/` whose session files are present under the client's projects folder for this repository, find its session files by searching those files for tool calls whose `record_path` names that package, and run `rows`. Save a Markdown summary as `./artifacts/t8-real-package.md` with `uv run superclaude evidence capture --kind command --out <this package folder>/artifacts/t8-real-package.md --owner TASK-WF-plan01SessionRea-20261226-130259 -- <the one-line python command>`; the command prints only the package name, the number of session files and helper files, the number of rows per kind, the four token totals of the task rows plus the outside row, the same four totals over all merged replies, and either `rows: ok` or the name of the error raised with its task id and kind. It prints no message text and no command text. If the first package raises `UnmatchedRecord`, `UsageError` or `MissingHelper`, the summary records that result as it is, and the next newest package is tried, up to three packages; a reader fault found this way is fixed in the task that owns the function, with a new made-up test for it, and the rule in the README is updated.

Acceptance criteria:
- `README.md` exists with the sections named above and names no function that the code does not have.
- `./artifacts/t8-real-package.md` exists, was written by `superclaude evidence capture`, and shows for at least one real package either `rows: ok` with the task rows plus the outside row equal to the merged-reply totals for all four token kinds, or the named error for each of three packages tried.
- The summary holds no message text: it contains only the items listed above.
- No session file is copied into the repository: `git status --short` lists no path outside `.dev/eval-workspaces/exp-cost-recording/` and `.dev/tasks/`.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` still passes after any fix made in this task.
