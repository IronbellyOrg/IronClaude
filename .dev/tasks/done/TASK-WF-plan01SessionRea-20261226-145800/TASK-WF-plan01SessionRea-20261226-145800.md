---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan01SessionRea-20261226-145800
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Session reader and per-task rows (issue 1666, part 01), second plan

Source: ./source.md
Goal: A standard-library reader under `.dev/eval-workspaces/exp-cost-recording/` turns saved client session files and a finished package's task record into rows of tokens and time per task, per round, per review and for work outside any task. It is checked against real session files before it is built, proven on made-up session files with hand-counted values, read at least one real finished package, and puts no message text in any output.

## Constraints

- Only files under `.dev/eval-workspaces/exp-cost-recording/` and `.dev/tasks/` change. No installed command, skill, agent or hook changes, nothing under `src/` changes, and no file of `.dev/eval-workspaces/exp-finding-followups/` (issue 1674) changes.
- No other part of issue 1666 starts before this part is merged; this plan holds no step that prepares a later part.
- `expcost/sessions.py`, `expcost/record.py` and `expcost/survey.py` use only the Python standard library and their own package `expcost` (N2).
- No paid call, no model call and no network call, in code or in tests.
- No message text is stored or printed. Outputs hold field names, record type names, model names, ids, numbers, timestamps and error names only. Error messages name a file name, a line number, a reply id or a task id, never text from a record. Test files are made up and hold the marker string `PLANTED-TEXT-1666` where real text would be.
- Each task writes its listed tests first and sees them fail before writing the code they test.
- The test command for this plan is `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q`. The full repository test run is not part of any task.
- Scope check used by Tasks 1 and 10: every path printed by `git status --short` either starts with `.dev/eval-workspaces/exp-cost-recording/` or `.dev/tasks/`, or is listed in the baseline file `./artifacts/t1-baseline.md` written in Task 1, or lies under `.dev/reflect/`, `.dev/issues/` or `.dev/brainstorms/` (folders the workflow commands write themselves; they are not part of this work and are not deleted).
- An evidence summary can cut middle lines of the output. When it did, read the full output from the raw copy named in its `raw:` header line (N13).
- Words. A "session file" is the client's saved log of one conversation, one JSON record per line, named `<session>.jsonl`. A "helper file" is a sub-agent's log named `agent-<helper id>.jsonl`, found under the folder `<session>/subagents/` at any depth. A "package" is one task folder; its "task record" is its `progress.md`, whose line grammar is in `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` (start line at line 38, complete or blocked line at line 57, Ruling at line 71, the three retry lines and the halt line at lines 93 to 103, FINAL at line 243).
- Known record types. One constant, `KNOWN_TYPES` in `expcost/sessions.py`, lists every value of a record's `type` field the reader accepts: `assistant`, `user`, `cost-state`, `api-request`, `api-request-blob`, `api-request-shape`, `api-request-route`, `attachment`, `system`, `last-prompt`, `custom-title`, `ai-title`, `agent-name`, `mode`, `permission-mode`, `file-history-snapshot`, `file-history-delta`, `atis-latch`, `tools-used`, `call-started`, `queue-operation`, `pr-link`, `session-owner`, `declined-call`. Every reader function raises `UsageError` (file name, line number, the type name) on a line that is not valid JSON, on a record with no `type`, and on a `type` outside this list. Of the known types only three are read: `assistant` (replies and tool calls), `user` (tool results) and `cost-state` (running totals). The others are passed over on purpose: measured on 120 session files and 300 helper files of this repository, `api-request-blob` records hold no reply id and no token counts, and their tool-call items repeat calls already present in `assistant` records.
- Reply shape. A reply line is an `assistant` record with a `timestamp`, a `requestedModel`, and a `message` with `id`, `model` and `usage` (`input_tokens`, `output_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens`); one reply is written over several lines with the same `message.id`. An `assistant` record whose `message.model` is `<synthetic>` is a notice written by the client, not a model reply; it is not counted (measured: 41 of 115088 `assistant` lines, and these are the only ones without `requestedModel`).
- Tool call and result shape. A tool call is an item of an `assistant` record's `message.content` with `type` equal to `tool_use`, an `id`, a `name` and an `input`; the record also has `cwd`, the working folder. Tool calls are taken from `assistant` records only. A tool result is an item of a `user` record's `message.content` with `type` equal to `tool_result`, a `tool_use_id` and sometimes `is_error` true; results are taken from `user` records only. A helper start is a tool call named `Agent` (input keys `description`, `prompt`, `subagent_type`, sometimes `name` and `model`); the `user` record that holds its result has a top-level `toolUseResult` mapping with `agentId`, the helper id.
- Running total shape. A `cost-state` record has a `modelUsage` map per requested model (`inputTokens`, `outputTokens`, `cacheReadInputTokens`, `cacheCreationInputTokens`) and no timestamp.
- Output field names for tokens and time follow `src/superclaude/cli/review/telemetry.py` lines 76 to 80: `tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`, `wall_s`.
- The instant rule, used wherever a reply, a helper or a record line is placed in time. The instant of a reply is its `last_ts`, the timestamp of its last line. The instant of a tool call is the instant of the reply that made it. The instant of a record line is the instant of the tool call matched to it. A span written `(a, b]` holds an instant `t` when `a < t <= b`.
- Where real session files are. Tasks 2 and 10 read saved session files under the client's projects folder `~/.claude/projects/`, in the folders whose name contains the name of this repository's main folder (`IronClaude`). They are read in place and never copied into the repository.

## Phase 1: Workspace, baseline and made-up session files

## Task 1: Create the experiment folder, the baseline listing and the builders of made-up session files

Before any file is created, save the baseline with `uv run superclaude evidence capture --kind command --out <this package folder>/artifacts/t1-baseline.md --owner TASK-WF-plan01SessionRea-20261226-134114 -- sh -c 'git rev-parse HEAD; git status --short'`. The first output line is the base commit; the rest is the list of paths that were already changed or untracked before this work.

Then create `.dev/eval-workspaces/exp-cost-recording/` with: an empty package file `expcost/__init__.py`; a `conftest.py` at the experiment root that puts that root and its `tests/` folder on the import path, so tests import `expcost` and `builders` by plain name (the sister experiment imports by plain name the same way, `.dev/eval-workspaces/exp-finding-followups/test_schema.py` line 4); `tests/builders.py`; and `tests/test_builders.py`.

`tests/builders.py` holds small functions that write made-up records of the shapes listed in the Constraints into a folder the test gives them: `reply(...)` for one reply line (reply id, requested model, answering model, four counts, timestamp, working folder, and optional tool calls each with an id, a name and an input); `result(tool_use_id, is_error=False, helper_id=None)` for a `user` record holding one tool result, with `toolUseResult.agentId` when `helper_id` is given; `total(...)` for a `cost-state` record; `request_copy(tool_calls)` for an `api-request-blob` record whose `message` repeats the given tool-call items; `other(type_name)` for a record of any other type; `write_session(folder, name, records)`; `write_helper(folder, session_name, helper_id, records, depth)`, which places `agent-<helper id>.jsonl` under `<session>/subagents/` with `depth` extra folders in between; and `write_record(package_folder, lines)` for a task record. Every text field a real file would fill with message text (reply text, tool result text, the `prompt` and `description` of a helper start, the text inside a request copy) is filled with the constant `MARKER = "PLANTED-TEXT-1666"`.

Acceptance criteria:
- `./artifacts/t1-baseline.md` exists, was written before the experiment folder, and holds a 40-character commit id followed by the `git status --short` lines.
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` runs `tests/test_builders.py` and passes; before the builders exist it fails on import.
- `tests/test_builders.py` shows that `write_helper` with `depth=2` creates the file two folders below `subagents/`, that every line of every built file parses as JSON, that `result(..., is_error=True)` writes `is_error` true, and that `request_copy` writes a record of type `api-request-blob`.
- `git check-ignore -v .dev/eval-workspaces/exp-cost-recording/private/x` prints the rule at `.gitignore:171`, so a later `private/` folder stays out of git without a new ignore file.
- The scope check of the Constraints holds.

## Phase 2: Look at real session files first

## Task 2: Survey real session files and confirm the record shapes before the reader is built

Depends on: Task 1

Add `expcost/survey.py` with `survey(paths)` and a command-line entry (`python -m expcost.survey <folder> [--limit N]`, run from the experiment root), and add `tests/test_survey.py`. `survey` reads session files and helper files line by line and returns counts only: files read; lines that are not valid JSON; records per `type`; `type` values that are not in the list of known record types of the Constraints; for `assistant` records, how many have `timestamp`, `requestedModel`, `cwd`, `message.id`, `message.usage` with all four count names, and how many have `message.model` equal to `<synthetic>`, and how many non-synthetic ones have `timestamp`, `requestedModel`, `message.id` and all four count names together (N14); how many `user` records hold a `tool_result` item and how many of those have `is_error` true; how many `user` records have `toolUseResult.agentId`, and how many of those ids have a helper file; how many `cost-state` records have `modelUsage`; and how many tool calls named `Bash`, `Edit` or `Write` name a path ending in `progress.md`, split by tool and by result (`ok`, `error`, no result). It keeps no value of any text field.

Run it on the real session files named in the Constraints ("Where real session files are"), newest 100 session files with their helper files, and save the summary with `uv run superclaude evidence capture --kind command --out <this package folder>/artifacts/t2-survey.md --owner TASK-WF-plan01SessionRea-20261226-134114 -- <the survey command>`.

What the survey decides. A `type` value the survey finds that is missing from the list in the Constraints is added to `KNOWN_TYPES` when Task 3 writes that constant, and is named in the README of Task 10 as a type added from the survey; it is passed over like the other unread types unless it holds `message.usage`, in which case the task stops as blocked and reports the type name, because a second kind of reply record changes the counting rules. If fewer than 99 of 100 non-synthetic `assistant` records have all of `timestamp`, `requestedModel`, `message.id` and the four count names, the task stops as blocked and reports the counts. If no session file is found in the named folders, the task stops as blocked with that reason; it does not pass on an empty survey.

Acceptance criteria:
- `tests/test_survey.py` is written first and fails before `survey.py` exists; on made-up files from `tests/builders.py` it checks each count named above against a hand-counted value, including one record of an unknown type and one helper id with no file.
- `./artifacts/t2-survey.md` exists, was written by `superclaude evidence capture`, and its captured output shows at least 20 real session files read, the count per record type, the list of unknown types (possibly empty) and the shape counts named above.
- The captured output of the survey holds numbers, record type names and field names only; the lines the evidence writer adds above it (the command line and its header lines) and its `@@` lines (N13) are allowed.
- No session file is copied into the repository, and the survey output does not hold the marker string when run on the made-up files.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/survey.py:1

## Phase 3: Session reader

## Task 3: Read replies once per reply id, with one list of known record types and strict count rules

Depends on: Task 2

Add `expcost/sessions.py` with the constant `KNOWN_TYPES` (the list of the Constraints plus any type Task 2 found), the error class `UsageError`, the function `records(path)` that every other reader function uses to read a file, and the functions `replies(path)` and `merge_replies(lists)`. Add `tests/test_replies.py`.

`records(path)` yields `(line_number, record)` for each line and raises `UsageError` with the file name and line number for a line that is not valid JSON, a record that is not a mapping, a record with no `type`, and a `type` that is not in `KNOWN_TYPES`. Unknown types are an error, never skipped.

`replies(path)` reads one session file or helper file and returns one mapping per `message.id` of its `assistant` records, with the keys `call_id` (the reply id), `requested_model`, `served_model` (the `message.model` value), `tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`, `first_ts` and `last_ts` (first and last `timestamp` of the reply's lines) and `file` (the file name). `assistant` records whose `message.model` is `<synthetic>` are passed over. Within one file, when the lines of one reply carry counts that stay equal or rise, the last line's counts are used. Each of these raises `UsageError` with the file name and line number, and none is turned into zero: a count that falls from one line to the next; a negative count; a count that is not a whole number; a reply line with no `usage` or with one of the four count names missing; a reply line with no `message.id`, no `timestamp` or no `requestedModel`; two lines of one reply that name different answering models or different requested models.

`merge_replies(lists)` joins the reply lists of several files. When the same reply id appears in more than one file, copy A is kept over copy B only when both name the same answering model and the same requested model and each of A's four counts is greater than or equal to B's. If the models differ, or each copy is higher on at least one count (crossed counts), it raises `UsageError` naming the reply id and both file names. Every reply id is in the result exactly once.

Acceptance criteria:
- `tests/test_replies.py` is written first and fails before `sessions.py` exists.
- A reply spread over three lines with rising counts, plus a copy in a second file, counts once: exactly one record with the last line's counts after `merge_replies`.
- A falling count, a negative count and a malformed record (a line that is not JSON) each raise `UsageError`, in three separate tests; a reply line with no `usage` raises it too.
- A record of a type outside `KNOWN_TYPES` raises `UsageError` naming the type; a file holding one record of every known type and one reply returns that one reply.
- An older partial copy of a reply in a second file (all four counts lower or equal, same models) raises nothing and loses to the higher copy; two copies with crossed counts raise `UsageError`; two copies with different answering models raise `UsageError`.
- A `<synthetic>` record without `requestedModel` raises nothing and adds no reply.
- No returned record and no error message holds the marker string `PLANTED-TEXT-1666`.

## Task 4: Read running totals, and tool calls with their results, record writes and client starts

Depends on: Task 3

Add to `expcost/sessions.py` the functions `running_totals(path)`, `tool_calls(path)` and `merge_calls(lists)`, the constants `RECORD_LINE_PATTERN` and `CLIENT_START_PATTERNS`, and add `tests/test_totals_calls.py`.

`running_totals(path)` returns every `cost-state` record of a session file in file order, each as a mapping with its line number and, per requested model, the four counts under the names `tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`. A `cost-state` record without `modelUsage` raises `UsageError`.

`tool_calls(path)` returns the tool calls of a session file or helper file in file order. Calls come from `assistant` records only; results come from `user` records only and are joined by `tool_use_id`; a `tool_use` item inside any other record type (a request copy) is never a call. Each call is a mapping with `ts` (the timestamp of the call's line), `reply_id` (the `message.id` of the reply that made it), `tool` (the `name`), `tool_use_id`, `file`, `result` (`ok`, `error` when its result has `is_error` true, `none` when the file holds no result for it), `helper_id` (the `toolUseResult.agentId` of its result record, else `None`), and three derived values: `record_path`, `record_lines` and `starts_client`. Nothing else from the input or the result is returned.

Record lines. `RECORD_LINE_PATTERN` finds task record lines in a text: `T<id>: start sha=`, `T<id>: complete verdict=`, `T<id>: blocked verdict=`, `T<id>: retry n=`, `T<id>: halt review=`, `T<id>: Ruling: ` and `FINAL: pass ` or `FINAL: issues `, where `<id>` is the id form of `refs/ledger.md` (`[0-9A-Za-z.-]+`) and the character before `T` or `FINAL` is not a letter, a digit, a dot or a hyphen. Each match gives `(task_id, kind)` with `kind` one of `start`, `complete`, `blocked`, `retry`, `halt`, `ruling`, `final` (`task_id` is empty for `final`).

Which calls write record lines, and which lines:
- `Write`: only when `input.file_path` is `progress.md` or ends with `/progress.md`. `record_lines` is every match in `input.content`, in order. The call is flagged `whole_file: true`, because a `Write` replaces the file and repeats lines written earlier; Task 6 counts only its new lines.
- `Edit`: only when `input.file_path` is `progress.md` or ends with `/progress.md`. `record_lines` is the matches of `input.new_string` minus the matches of `input.old_string`, compared as `(task_id, kind)` counts in order, so text the edit leaves unchanged writes nothing. If `old_string` holds a match that `new_string` does not hold (the edit removes or changes a record line), the call is flagged `removes_lines: true`.
- `Bash`: only when the command holds a write to the task record: a redirect `>>` or `>` whose target ends with `progress.md`, or a `tee` (with or without `-a`) one of whose arguments ends with `progress.md`. `record_lines` is every match in the command text, in order. A command that only reads the file (`cat`, `grep`, `tail`, with no such redirect or `tee`) writes nothing.
- Any other tool, and any call that fails these tests, has `record_path` `None`, `record_lines` empty.

`record_path` is the target the write names, resolved so that two packages are told apart. A target that starts with `/` is used as written. A target that starts with `$NAME/` or `${NAME}/` (quotes ignored) is resolved when the same command holds an assignment `NAME=<value>` before it whose value has no `$` and no backquote; the value replaces the variable. A relative target, also after such a replacement, is joined to the record's `cwd`, unless the command holds a `cd` before the write, in which case it is not resolved. A target that cannot be resolved gives `record_path` equal to the string `unknown`. Measured on this repository's session files: of 1487 writes through a variable, 1485 set the variable in the same command; about 300 writes use a relative path. That count shows where the variable is set, not that its value is literal, so it does not prove these targets resolve (N15).

`starts_client` is true when a `Bash` command starts another model client. `CLIENT_START_PATTERNS` is a short list of regular expressions tried on each part of the command (the command is split at `;`, `&&`, `||`, `|` and line ends): the word `claude` followed in the same part by `-p` or `--print` as a separate word; the word `codex` followed by `exec`; the word `superclaude` followed by any number of words that do not start with `-` (F1) and then `run` as a separate word (N4; the repository's own runner starts the client from Python, `src/superclaude/cli/pipeline/process.py` lines 141 to 142); and `curl` with an address that holds `/v1/messages`, `/v1/chat/completions` or `/v1/responses`. `claude --version`, `claude mcp list` and a file path that holds the word `claude` do not match. The command text itself is never returned.

`merge_calls(lists)` joins the call lists of several files and drops repeats: a `tool_use_id` that appears in more than one file counts once (the copy with a result other than `none` is kept, else the first).

Acceptance criteria:
- `tests/test_totals_calls.py` is written first and fails before the functions exist.
- Two running-total records in one file come back in file order with their line numbers and the four counts per requested model.
- A `Bash` call whose command is `PK=/x/pkg-a; echo "T1: start sha=..." >> $PK/progress.md` gives `record_lines == [("1", "start")]` and `record_path == "/x/pkg-a/progress.md"`; the same write with a relative target `pkg-a/progress.md` and `cwd` `/x` gives the same path; a target `$PK/progress.md` with no assignment in the command gives `record_path == "unknown"`.
- One call that writes `T1: complete verdict=` and `T2: start sha=` gives both entries in the order written.
- A `Bash` call `grep 'T1: start sha=' /x/pkg-a/progress.md` gives an empty `record_lines` and `record_path` `None`.
- An `Edit` call whose `old_string` holds `T1: start sha=` and whose `new_string` holds that same line plus `T1: complete verdict=` gives `record_lines == [("1", "complete")]`; an `Edit` whose `new_string` drops a record line of `old_string` has `removes_lines` true.
- A `Write` call on `progress.md` has `whole_file` true and lists every record line of its content.
- A call with an error result has `result == "error"`; a call with no result line has `result == "none"`; a file whose request copy (`api-request-blob`) repeats a tool call returns that call once; `merge_calls` returns one call for a `tool_use_id` present in two files.
- `starts_client` is true for `claude -p`, `codex exec`, `superclaude reflect run`, `superclaude review decide eval run` (N4) and a `curl` to an address holding `/v1/messages`, and false for `claude --version`, `claude mcp list`, `superclaude evidence capture --kind pytest --out X --owner Y -- uv run pytest` (F1) and a command that only names a file path holding the word `claude`.
- No returned value holds the marker string, although the built calls and results carry it.

## Task 5: Find helper files at any depth and export one row per helper call

Depends on: Task 4

Add to `expcost/sessions.py` the functions `helper_files(session_path)`, `helper_links(path)`, `helper_calls(session_path)` and `as_usage_row(row)`, the constant `REVIEW_PATTERN`, the error class `MissingHelper`, and add `tests/test_helpers.py`.

`helper_files(session_path)` returns every `agent-*.jsonl` under the folder `<session>/subagents/` beside the session file, at any depth, as a mapping from helper id to path. `helper_links(path)` returns, for a session file or helper file, a mapping from each helper id (the `helper_id` of a call named `Agent` from `tool_calls`) to that call's `tool_use_id`, `reply_id`, timestamp and a boolean `is_review`. `is_review` is decided by `REVIEW_PATTERN`: true when the call's `subagent_type` ends with `-reviewer`, or its `name` or `description` input matches the case-insensitive pattern `\breview`; only the boolean is kept.

`helper_calls(session_path)` returns one row per helper started by the session or by any of its helpers (nested helpers included), with the keys `call_id` (the helper id), `parent` (the helper id of the starting helper, or `None` for the main session), `start_reply_id` (the reply that made the start call), `requested_model` and `served_model` (of the helper's replies; when a helper's replies name more than one, the row lists them joined by a comma in sorted order), the four token sums over the helper's own replies, `first_ts`, `last_ts`, `wall_s`, `is_review` and `status` (`ok`, or `no_replies` for a helper file with no reply). A helper id with no helper file raises `MissingHelper` naming the id; it is an error, never an empty row. A helper file that no start call points to is still read and gets `parent` equal to `"unlinked"` and `start_reply_id` `None` (measured: about one helper file in nine on this machine has no start call in its session's files).

`as_usage_row(row)` maps one such row to the field names of the issue 1674 usage row (`USAGE_FIELDS` in `.dev/eval-workspaces/exp-finding-followups/schema.py` line 27): `tokens_in` to `input_tokens`, `tokens_cache_read` to `cache_read_tokens`, `tokens_cache_write` to `cache_write_tokens`, `tokens_out` to `output_tokens`, `call_id`, `requested_model`, `served_model`, `first_ts`, `last_ts` and `status` by the same name, and the three fields only the caller knows, `stage`, `role` and `packet`, as empty strings. That schema file is read, never changed.

Acceptance criteria:
- `tests/test_helpers.py` is written first and fails before the functions exist.
- A helper file two folders below `subagents/` is found; a start call whose result names a helper id with no file raises `MissingHelper`.
- A helper started by another helper appears with `parent` equal to the starting helper's id.
- A helper file with no start call appears with `parent == "unlinked"`; one with no reply has `status == "no_replies"` and four token sums of zero.
- A test loads `.dev/eval-workspaces/exp-finding-followups/schema.py` by file path with `importlib.util`, and checks that the keys of `as_usage_row(row)` equal `USAGE_FIELDS` exactly and that every field other than `stage`, `role` and `packet` is filled.
- With `<base>` the commit id on the first output line of `./artifacts/t1-baseline.md`, `git diff --stat <base> -- .dev/eval-workspaces/exp-finding-followups/` and `git status --short -- .dev/eval-workspaces/exp-finding-followups/` both print nothing.
- `is_review` is true for a call with `subagent_type` `reflect-reviewer` and for a `general-purpose` call whose `name` holds `review`, and false for a plain lookup call.

## Phase 4: Task record, matching and spans

## Task 6: Parse the task record and match every line to exactly one tool call

Depends on: Task 4

Add `expcost/record.py` with `parse_record(progress_path)`, `match_record(record_lines, calls, package_name)` and the error class `UnmatchedRecord`, and add `tests/test_matching.py`.

`parse_record` reads a package's `progress.md` and returns its lines in order as `(task_id, kind)`, using `RECORD_LINE_PATTERN` of `expcost/sessions.py` at the start of each line; lines of other shapes (the header line, `PLAN:` lines, `ARCHIVE:` lines, blank lines) are passed over.

`match_record` takes those lines, the merged tool calls of all session files and helper files given for the package (from `merge_calls`), and the package folder name. It pairs every record line with exactly one call line, or raises `UnmatchedRecord` naming the task id, the kind and which side was short; the caller then says so and does not use the package.

Which calls take part:
- A call whose `record_path` ends with `<package folder name>/progress.md` takes part.
- A call whose `record_path` is `unknown` takes part too; the exact pairing below is the safeguard, because a call for another package leaves a line over and raises the error.
- A call whose `record_path` names another task record does not take part.
- A call flagged `removes_lines` that takes part raises `UnmatchedRecord` with the reason `record line removed`; a rewritten record cannot be matched line for line. A refused `Edit` or `Write` (error result) is dropped before this rule (N9).

Sure and unsure calls. A taking-part call with `result == "ok"` is sure. An `Edit` or `Write` call with `result == "error"` wrote nothing and is dropped (the tool refuses the whole change). A `Bash` call with `result == "error"`, and any call with `result == "none"`, is unsure: a shell command can append its line and fail afterwards.

Pairing, per `(task_id, kind)`:
- Calls are put in time order. For a `whole_file` call, only its new lines count: for each `(task_id, kind)`, the number of matches in its content minus the number of lines that sure calls earlier in time already wrote to the same `record_path`, never below zero.
- Let R be the number of record lines, S the number of lines from sure calls and U the number from unsure calls. If S is greater than R, the error names the call side (a call wrote a line the record does not hold). If S plus U is less than R, the error names the record side (a record line no call wrote). Otherwise all S sure lines are used, plus the earliest R minus S unsure lines; unsure lines left over are not an error.
- The used call lines, in time order, are paired with the record lines in file order.

`match_record` returns the record lines in file order, each with its paired call (`ts`, `reply_id`, `tool_use_id`, `file`).

Acceptance criteria:
- `tests/test_matching.py` is written first and fails before `record.py` exists.
- A task record line with no matching call is reported: a record with a start line that no call wrote raises `UnmatchedRecord` naming that task, `start` and the record side; a sure call that writes a `complete` line missing from the record raises it naming the call side.
- A refused `Edit` (error result) followed by a successful `Edit` of the same line gives one pairing, with the successful call.
- A `Bash` call with an error result whose line is in the record, with no other call for that line, is paired; the same call followed by a sure call for the same line leaves the unsure one unused and raises nothing.
- A `Write` call that rewrites the file with two earlier lines and one new line contributes the new line only.
- Calls with `record_path` `unknown` are paired like others; when two packages' calls with `unknown` paths are given together, `UnmatchedRecord` is raised.
- A call whose `record_path` names another package's `progress.md` is ignored.
- A record line written by a call inside a helper file is matched like one written by the main session.
- A call flagged `removes_lines` raises `UnmatchedRecord`, unless it is a refused `Edit` (N9).

## Task 7: Compute task spans, rounds and the package window

Depends on: Task 6

Add to `expcost/record.py` the function `task_spans(matched, replies)` and the error classes `OpenTask` and `OverlappingTasks`, and add `tests/test_spans.py`. `replies` is the merged reply list; it gives the instant of each paired call through its `reply_id` (the instant rule of the Constraints). A paired call whose `reply_id` is not among the replies raises `UnmatchedRecord`.

Rules:
- Start. A task's `start` is the instant of its first start line.
- End. A task's `end` is the instant of its first `complete` line, or of its last `blocked` line if it has no `complete` line. A task with a start line and neither raises `OpenTask` naming the task; the package is then not used, because this reader takes finished packages only.
- Span. The task's span is `(start, end]`. So the reply that makes the end-writing call belongs to the ending task, the reply that writes only a start line is outside the task it starts, and one call that writes an end line and the next task's start line counts once, to the ending task.
- Rounds. A round ends at each `complete` or `blocked` line of the task whose instant is at or before `end`. Round k is the span from the end of round k minus 1 (or from `start` for round 1) to its own end. The last round ends at `end`, so the rounds split the task's span with nothing left over. The three `retry` lines of one retry, a `halt` line and a `Ruling` line are not round ends.
- Empty span (N12). When one reply writes a task's start line and its end line, `start` equals `end`, the span holds nothing and the one round has zero length; this is not an error.
- Later lines. Lines for a task after its `end` (a re-review `complete` line, a Ruling, a `complete` after the `FINAL:` line) change no span; the work around them is outside every task. A Ruling line before the task's first `complete` line lies inside the span and changes nothing.
- Overlap. If `start_a <= start_b < end_a` for two tasks a and b, `OverlappingTasks` is raised naming both; the package is not used (N1).
- Window. The package window is `(first, last]`, where `first` is the earliest task start and `last` is the latest instant of any matched record line.

`task_spans` returns the tasks in start order, each with `start`, `end` and its list of round ends, plus the window.

Acceptance criteria:
- `tests/test_spans.py` is written first and fails before `task_spans` exists.
- A task with `blocked` then `complete` ends at the `complete` call's reply; a task with two `blocked` lines and no `complete` ends at the second.
- A task with `blocked`, the three retry lines of one retry, then `complete` has exactly two rounds.
- A second `complete` line for task 3 written after the `FINAL:` line does not move task 3's `end`; it moves the window's `last`.
- One call that writes `T1: complete` and `T2: start` gives task 1 an `end` at that reply's `last_ts` and task 2 a `start` at the same instant, and that reply's instant lies in task 1's span and not in task 2's.
- A reply whose tool call writes the end line and whose last line comes two seconds after the call still lies in the ending task's span.
- A task with a start line and no verdict line raises `OpenTask`; a start line inside another task's span and before its `end` raises `OverlappingTasks` (N1).
- A `blocked` line, then a Ruling line, then a `complete` line give one task whose end is the `complete` line and which has two rounds.

## Phase 5: Row builder

## Task 8: Build rows per task, round, review and outside work, with tokens and time

Depends on: Task 5, Task 7

Add to `expcost/record.py` the functions `rows(package_dir, session_paths)` and `write_rows(rows, out_path)`, the constant `IDLE_CAP_S = 300`, and add `tests/test_rows.py`.

`rows` reads the package's `progress.md`, the given session files and all their helper files (through `helper_files`), merges replies with `merge_replies` and calls with `merge_calls`, runs `match_record` and `task_spans`, and returns a list of mappings. Any error of Tasks 3 to 7 passes through unchanged. `rows` raises `MissingHelper` when a start call in a given session or its helper files names a helper id with no file (N7).

Placement, by the instant rule of the Constraints:
- A main-session reply belongs to the task whose span holds its instant; if none does and the package window holds it, to `outside`; otherwise to `other`.
- A helper that writes no record line of this package is placed whole: all its replies go where the instant of the reply that made its start call (`start_reply_id`) falls, by the rule of the line above. A helper belongs to the task that started it. A nested helper follows the helper that started it.
- A helper that writes at least one matched record line of this package is treated like the main session: each of its replies is placed by its own instant.
- An unlinked helper (no start call) is placed whole by the instant of its first reply. A helper with no replies adds nothing to any row.
- Inside a task, a reply or a whole helper goes to the round whose span holds the same instant that placed it in the task.

Row kinds:
- `task`: one per task id.
- `round`: one per round of a task, numbered from 1; a breakdown of its task.
- `review`: one per review. One review is one helper start call whose `is_review` is true and whose starting helper is not itself part of a review; the row sums that helper and every helper it started. The row has `task_id` (empty when the review was placed outside every task, as a final review after the last task is), and `review`, its number in start order over the whole package, from 1. A `review` row is a breakdown and is not added again. Only a review whose start call's instant lies in the package window gets a row, and the numbers are given after that filter. The window ends at the latest matched record line, so a final review counts only when a record line, such as the `FINAL:` line, follows it (N5).
- `outside`: one row, the package's work outside any task (between tasks, re-reviews, a final review).
- `other`: one row, work in the given session files before the first task start or after the last record line. It is not the package's work; it is kept so that nothing read is dropped.
- `totals_check`: one row per session file that has a `cost-state` record. Per requested model it gives the four counts of the file's last running total, the four sums of the replies read from that session file alone, the four sums including its helper files, and `match`, one of `main`, `main_plus_helpers` or `none`. A `none` is reported and is not an error, because what the client includes in its running total is not documented.

Each `task`, `round`, `review`, `outside` and `other` row has `kind`, `task_id`, `round`, `review` (empty when they do not apply), `by_model` (per answering model the four token sums under the telemetry names), the four totals over all models, `replies` (a count), `wall_s` (elapsed seconds) and `work_s` (working seconds). The `task` rows, the `outside` row and the `other` row together hold every merged reply exactly once; the `task` rows plus the `outside` row are the whole package.

`wall_s` (N6): for a `task` or `round` row, the end of its span minus its start. A `review`, `outside` or `other` row has no single span, so it is the seconds from the first to the last event of the row (events as for `work_s` below), and 0 with fewer than two events. `work_s` is not capped by `wall_s` and can be larger, for example when a helper placed whole has replies after its task's end.

`work_s`: the events of a row are the first and last timestamps of every reply in it, main session and helpers together, sorted into one list. Each gap between neighbours adds the smaller of the gap and `IDLE_CAP_S` seconds. Parallel work is counted once, because overlapping helpers share one list. This is the rule of `measure` in `src/superclaude/cli/estimate/active_time.py` (line 98: the sum of `min(gap, cap)`), written again here in a few lines because this file imports nothing from the repository outside `expcost` (N2).

`write_rows` writes one JSON object per line, keys in a fixed order.

Acceptance criteria:
- `tests/test_rows.py` is written first and fails before `rows` exists.
- On a made-up package with two tasks, a task with two rounds, one helper per task, two review helpers in one task, one review helper started after the last task ends with a `FINAL:` record line after it, one review helper started before the first start line (N5), one reply between the tasks and one reply before the first start line, every row equals a hand-counted expected value written out in the test, per answering model and per token kind.
- Task rows plus the outside row add up to the whole package: the sum of the `task` rows and the `outside` row equals the hand-counted sum of the replies inside the window, and adding the `other` row equals the hand-counted sum of all replies written by the builders, for each of the four token kinds and for `replies`.
- The two reviews in one task give two `review` rows with that task's id; the review started after the last task gives a `review` row with an empty `task_id`, and its tokens are in the `outside` row; the review helper started before the first start line has no `review` row (N5).
- The reply before the first start line is in the `other` row, not in `outside`.
- Two helpers working during the same minute give one minute of working time: two helpers whose replies cover the same 60 seconds give `work_s == 60` for their task, not 120. A row whose only two events are 301 seconds apart has `work_s == 300`.
- A task whose start-writing reply is at second 0 and whose only reply is the completion reply at second 60 has `wall_s == 60` (N6).
- A task whose start and `complete` lines are written by one reply gives a `task` row with `replies` 0, zero tokens and `wall_s` 0 (N12).
- A helper started before task 1's start line that writes task 1's start and end lines has its replies placed one by one, so its replies inside the span are in task 1's row.
- A helper started after a task's `end` and before the next start line lands in the `outside` row.
- A start call that names a helper id with no file makes `rows` raise `MissingHelper` (N7).
- A `totals_check` row shows `match == "main"` when the last running total equals the session file's own reply sums, and `none` when it equals neither sum.
- The file written by `write_rows` parses line by line and does not hold the marker string.

## Task 9: Mark packages with outside model clients as incomplete and prove the privacy and import rules

Depends on: Task 8

Extend `rows` in `expcost/record.py`: collect every merged tool call with `starts_client` true from the package's session files and helper files whose instant lies in the package window, and every such call, whenever made, of a helper placed whole in a task or in `outside` (N11). When there is at least one, every returned row gets `incomplete: true`, because that work appears in no total, and one extra row of kind `client_starts` lists, per such call, its timestamp, the task id whose span holds its instant (or empty) and nothing from the command. With none, every row has `incomplete: false` and no `client_starts` row is added. Add `tests/test_incomplete_privacy.py`.

Acceptance criteria:
- `tests/test_incomplete_privacy.py` is written first and fails before the change.
- A shell call that starts a model client marks the rows incomplete: a made-up package with one `Bash` call that runs `claude -p` gives `incomplete: true` on every row and one `client_starts` row with that call's timestamp; the same package without the call gives `incomplete: false` everywhere. The same holds for a `Bash` call that runs `superclaude reflect run`. A helper started inside a task that runs `claude -p` after the last record line also gives `incomplete: true` (N11).
- A test builds a package in which every text field holds `PLANTED-TEXT-1666`, including tool result text and the text inside `api-request-blob` records, runs `survey`, `replies`, `running_totals`, `tool_calls`, `helper_links`, `helper_calls`, `rows` and `write_rows`, raises one `UsageError` and one `UnmatchedRecord` on purpose, and finds the marker string in no return value, in no error message and in no written file.
- A test parses `expcost/sessions.py`, `expcost/record.py` and `expcost/survey.py` with `ast` and fails if any of them imports a module that is neither in `sys.stdlib_module_names` nor part of the `expcost` package (N2).
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` passes with all test files of Tasks 1 to 9, with no network and no model call: a test reads the files under `expcost/` and `tests/` and fails on any import of `subprocess`, `socket`, `urllib`, `http` or `requests`.

## Phase 6: Document and read one real package

## Task 10: Write the README and read at least one real finished package

Depends on: Task 9

Add `expcost/realcheck.py` (standard library and `expcost` only (N2), covered by the import test of Task 9 once added to its list) with a command-line entry `python -m expcost.realcheck <tasks done folder> <projects folder> [--max 10]`, add `tests/test_realcheck.py`, and add `.dev/eval-workspaces/exp-cost-recording/README.md`.

`realcheck` takes the package folders under `.dev/tasks/done/` whose name carries a timestamp, newest first by that timestamp. For each it finds the session files to read (N3): the candidates are the session files, in the projects folders named in the Constraints ("Where real session files are"), in which the package folder name occurs. A candidate is selected only when `tool_calls` on it or on one of its helper files returns a call whose `record_path` ends with `<package folder name>/progress.md`. Only selected sessions, with their helper files, are given to `rows`, so a call with an `unknown` path is admitted only from them. A `UsageError` while a candidate is read for this choice is not raised: that file gives no call, and a left-out session with such an error is counted, and its error name and file name are printed (F2). Client starts in left-out sessions are not looked at. A package with no selected session is counted as `no session files` and passed. For each other package it runs `rows` and prints one line: the package name, the number of session files and helper files, and either `rows: ok` with the number of rows per kind, the four token totals of the `task` rows plus the `outside` row, the four totals of the `other` row, the four totals over all merged replies, the `match` values of the `totals_check` rows and the `incomplete` value, or the name of the error raised with its task id and kind. It stops after the first `rows: ok`, or after `--max` packages were tried. Its last line gives the counts: packages tried, `rows: ok`, rejected per error name, and `no session files`, then sessions left out and how many of those had a read error (N3). It prints no message text and no command text.

Run it with `uv run superclaude evidence capture --kind command --out <this package folder>/artifacts/t10-real-package.md --owner TASK-WF-plan01SessionRea-20261226-134114 -- <the realcheck command>`.

Outcomes. The task needs at least one real package with `rows: ok` whose `task` plus `outside` plus `other` totals equal the totals over all merged replies. When a package is rejected because of a fault in the reader (a real record shape or a real way of writing the task record that the rules of this plan get wrong), the fault is fixed in the file that owns the function, with a new made-up test for it, the rule is updated in the README, and the command is run again. On a rejection, look first at the path rule of Task 4: an `unknown` path from a real write that rule gets wrong is a reader fault (N15). A package rejected for a reason the rules intend (a rewritten record, an open task, an `unknown` path shared by two packages, a missing helper file) stays rejected and counts in the last line. If no session file is found at all, or ten packages are tried and none gives `rows: ok`, the task ends blocked and reports the counts of the last line; it is not marked complete on errors alone.

`README.md` holds: what the folder is for (issue 1666, part 01); the functions of `expcost/sessions.py`, `expcost/record.py`, `expcost/survey.py` and `expcost/realcheck.py` with their inputs and outputs; the list of known record types and which three are read; the counting, copy, matching, sure and unsure call, span, round, review, window and working-time rules in plain sentences; the test command; what the survey of Task 2 found (counts only); and a section "Known limits" that names: work started as a separate model client from a program other than the shell (a script that starts a client itself) is in no row and is not detected; the client-start rule is a pattern list (`CLIENT_START_PATTERNS`) that can also mark a harmless command that merely quotes such a command, which errs on the side of `incomplete`; a `superclaude` command with an option before `run` is not detected (G1); the review rule is a name pattern (`REVIEW_PATTERN`), each reviewer helper is one review row, and a review done by the main session with no helper has no row; the name pattern also counts a fix helper described as "fix review findings" as a review (N10); work of another package done in the same session between this package's first start and last record line is counted in this package's `outside` row; a session that worked on a task and wrote no record line through a resolved path is left out, so its work is in no row (N3); a running total that matches neither sum is reported, not explained; a shell command that both searches for and writes a record line in one call is counted by every match in its text and so can reject its package; a record line whose task id is built from a shell variable (such as `T$N: start sha=`) is not found and so rejects its package (N8).

Acceptance criteria:
- `tests/test_realcheck.py` is written first and fails before `realcheck.py` exists; on made-up folders it shows one package with `rows: ok`, one rejected with a named error, one with `no session files`, and the last line's counts. A concurrent session that only mentions the package name, with a reply inside a task's time and a record of an unknown type, is left out and counted, and the package's totals do not change (N3). That session's error name and file name are printed (F2). A second such session with no unknown record is left out too, and the totals still do not change (F3).
- `README.md` exists with the sections named above, names no function that the code does not have, and its list of known record types equals `KNOWN_TYPES` (a test compares them).
- `./artifacts/t10-real-package.md` exists, was written by `superclaude evidence capture`, and its captured output shows at least one real package with `rows: ok`, with the `task` plus `outside` plus `other` totals equal to the merged-reply totals for all four token kinds, and the last line with the number of packages rejected.
- The captured output of `realcheck` holds only the items listed above; the lines the evidence writer adds above it (the command line and its header lines) and its `@@` lines (N13) are allowed. It holds no message text.
- No session file is copied into the repository, and the scope check of the Constraints holds.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-cost-recording/expcost/realcheck.py:1
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` still passes after any fix made in this task.
