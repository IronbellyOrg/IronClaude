# Cost recording experiment: the session reader

## What this folder is for

Issue 1666 asks which changes to the work loops really save tokens and time. Part 01, this folder, is the reader only: it turns the client's saved session files and one finished package's task record into rows of tokens and time per task, round and review. It changes no installed command, skill, agent or hook, makes no model call and no network call, and stores no message text: outputs hold field names, record type names, model names, ids, numbers, timestamps and error names only.

Words. A session file is the client's saved log of one conversation, one JSON record per line (`<session>.jsonl`). A helper file is a sub-agent's log (`agent-<helper id>.jsonl`) under `<session>/subagents/` at any depth. A package is one task folder; its task record is its `progress.md`.

## Functions

`expcost/sessions.py` (standard library only):

- `records(path)`: yields the line number and the record of every line of a session file or helper file. Raises `UsageError` (file name, line number, type name) on a line that is not valid JSON, a record with no type and a type outside `KNOWN_TYPES`.
- `replies(path)`: one mapping per reply id, with the requested and the answering model, the four token counts, the first and last timestamp and the file name.
- `merge_replies(lists)`: joins the reply lists of several files so that every reply id is counted once.
- `running_totals(path)`: every running total of a session file in file order, with its line number and the four counts per requested model.
- `record_lines(text)`: the task record lines found in a text, as task id and kind.
- `tool_calls(path)`: the tool calls of a file, each joined to its result, with where and which record lines it writes and whether it starts a model client. Nothing else from the input or the result is returned.
- `merge_calls(lists)`: joins the call lists of several files; a call present in more than one file counts once. The copy kept is one with a result before one without, then one that found a record write (a copy of a plain `bash <script>` call from a file that lacks the earlier `Write` of that script finds none), then the one with more record lines, whatever the order of the files; copies of equal rank keep the first.
- `helper_files(session_path)`: helper id to path, for every helper file of a session.
- `helper_links(path)`: helper id to its start call (ids, timestamp, and whether it is a review).
- `helper_calls(session_path)`: one row per helper file, nested helpers included: who started it, its models, its four token sums, its first and last timestamp and its status. Raises `MissingHelper` when a start call names a helper id that has no file.
- `as_usage_row(row)`: one helper row under the field names of the issue 1674 usage row.
- `seconds_between(first, last)`: the seconds from one timestamp to another.

`expcost/record.py` (standard library and `expcost` only):

- `parse_record(progress_path)`: the lines of a task record in file order, as task id and kind.
- `match_record(record_lines, calls, package_name)`: pairs every record line with exactly one tool call, or raises `UnmatchedRecord` naming the task id, the kind and the short side.
- `task_spans(matched, replies)`: the tasks in start order, each with its start, its end and its round ends, plus the package window. Raises `OpenTask` and `OverlappingTasks`.
- `holds(start, end, instant)`: whether a span holds an instant.
- `rows(package_dir, session_paths)`: the rows of one package (kinds below). Every error above passes through unchanged.
- `write_rows(rows, out_path)`: writes one JSON object per line.

`expcost/survey.py` (standard library and `expcost` only):

- `session_paths(projects_folder, limit, name)`: the newest session files of this repository, each followed by its helper files.
- `helper_paths(session_path)`: the helper files of one session.
- `survey(paths)`: counts of record types and field shapes over the given files.

`expcost/realcheck.py` (standard library and `expcost` only):

- `packages(done_folder)`: the finished package folders whose name ends with a timestamp, newest first.
- `candidates(projects_folder, names, folder_name)`: for each package name, the session files in which that name occurs; a name found only in a helper file of a session counts for that session.
- `main(argv)`: the command line `python -m expcost.realcheck <tasks done folder> <projects folder> [--max 10] [--name IronClaude] [--limit-seconds 1800]`; `--name` is what the name of a projects folder of this repository holds. It prints one line per package it could read or had to reject, and a last line of counts. It stops after the first package that gives rows. Exit code 0: a package gave rows; 1: none did. `--limit-seconds` is the time limit of the whole check (0 switches it off): at the limit the check prints the one line `stopped: limit-seconds=<value> reached before the check ended` and ends with exit code 3 (`LIMIT_EXIT`). The limit takes effect between two Python steps, so one long file read can pass it by the time of that read.

## Known record types

`assistant`, `user`, `cost-state`, `api-request`, `api-request-blob`, `api-request-shape`, `api-request-route`, `attachment`, `system`, `last-prompt`, `custom-title`, `ai-title`, `agent-name`, `mode`, `permission-mode`, `file-history-snapshot`, `file-history-delta`, `atis-latch`, `tools-used`, `call-started`, `queue-operation`, `pr-link`, `session-owner`, `declined-call`, `fork-context-ref`

Three are read: `assistant` (replies and tool calls), `user` (tool results) and `cost-state` (running totals). The others are passed over on purpose. The last one in the list was not planned; the survey found it on real files, with no token counts. Any other type stops the reader with `UsageError`.

## Rules

Counting. A reply is written over several lines with the same reply id. Its counts are those of its last line, so each reply is counted once. A line whose model is `<synthetic>` is a notice written by the client and is not counted. A count that is missing, negative, not a whole number or lower than on an earlier line of the same reply stops the reader.

Copies. The same reply id can be in more than one file. The merged list holds it once, with the larger counts, the earliest first timestamp and the latest last timestamp of all copies; copies that name different models, or whose counts cross, stop the reader.

Instant. The instant of a reply is the timestamp of its last line. The instant of a tool call is the instant of the reply that made it. The instant of a record line is the instant of the call matched to it. A span written (a, b] holds an instant t when a < t <= b.

Record writes. A `Write` or `Edit` call writes record lines when its file is `progress.md`. A shell call writes them when the command holds a redirect or a `tee` whose target ends with `progress.md`; every record line in the command text then counts. A file the same session file wrote earlier with a `Write` call (and changed with `Edit` calls) is read as part of a later shell command that uses it, named by its full path or by its path from the working folder (with or without `./`). A command uses the file when it runs it (the file is the command word of a command part, or follows `bash`, `sh`, `zsh`, `source` or `.` there, after any `NAME=value` words and flags), or when it passes the file on with `cat` or `<` and holds a record write in the same statement (statements end at `;`, `&&`, `||`, a lone `&` and line ends; a single `|` joins), so `cat w.sh; echo ... >> progress.md` takes nothing from `w.sh`. So a line kept in a file and appended with `cat`, and a write made by a script the command runs, count for that shell call (found on real packages). A command that only names the file (`chmod`, `ls`, `grep`, a plain `cat`) gets nothing from it. The body of a heredoc that a `cat` or `tee` only stores in another file (`cat > w.sh <<'EOF'`) is not searched for a record write, unless a later part of the same command runs that file; a heredoc fed to a shell or written to the record itself is searched. The record lines of a blanked body are not counted either. The tag of a heredoc may be quoted (`'END'`, `"END"`), escaped (`\END`) or a bare word with punctuation (`END-SCRIPT`), and its closing line must be the tag alone (after leading tabs for `<<-`). A tag must be followed by a blank, a shell operator (`;`, `&`, `|`, `<`, `>`, `(`, `)`) or the line end; any other opener (such as `<<'E'OF`, where more text is glued to the quoted part) is unreadable and leads to a rejected package. When an opener cannot be read (a tag built from a variable or from mixed quoting, no closing line, two openers on one line), everything after its line is left out of the search, so its body is never counted as a write; a record line it did write then has no call and the package is rejected. A client start is still looked for in the command text only. An `Edit` counts only the lines its new text adds, and one that drops a record line is flagged.

Path of a write. A target that starts with `/` is used as written. Every `$NAME` or `${NAME}` in the target, at its start or inside it, is replaced by the value the same command assigns before the write; that value may itself name variables assigned earlier in the same command, read as they stood before that value's own assignment (`S=a; P=/x/$S; S=b` gives `/x/a`) (found on real packages: `S=<package>; P=.dev/tasks/to-do/$S`). A variable the command does not set, a value from a command substitution, or a chain deeper than five gives the path `unknown`. A relative target is joined to the working folder of the call, unless the command holds a `cd` before the write; then the path is `unknown`.

Matching. A call takes part when its path ends with `<package folder name>/progress.md` or is `unknown`. A call for another package's record does not take part. A refused `Edit` or `Write` wrote nothing and is dropped. A taking-part call that removes a record line rejects the package.

Sure and unsure calls. A call with an ok result is sure. A shell call with an error result, and any call with no result, is unsure: it may or may not have written its line. For each task id and kind, the sure lines must not be more than the record holds, and sure plus unsure lines must not be fewer; all sure lines are used, then the earliest unsure ones. A `Write` of the whole file contributes only the lines that sure calls before it had not written to the same path or to a path that stays `unknown`.

Spans. A task starts at the instant of its first start line and ends at the instant of its first complete line, or of its last blocked line when it has no complete line. Its span is (start, end]. So the reply that writes the end line is counted in the ending task, and the reply that writes only the start line is counted outside the task it starts. Not every reply that worked on a task is therefore counted inside it. A task with a start line and no verdict line, and a task that starts inside another task's span, reject the package.

Rounds. A round ends at each complete or blocked line of the task up to its end. Retry, halt and Ruling lines end no round.

Window. The package window runs from the earliest task start to the latest matched record line, as a span of the same kind.

Placement. A main-session reply goes to the task whose span holds its instant; otherwise to the `outside` row when the window holds it, otherwise to the `other` row. A helper that writes no record line of the package is placed whole, where the instant of the reply that started it falls; a nested helper follows the helper that started it. A helper that writes a matched record line is placed reply by reply, like the main session. A helper with no start call is placed whole by its first reply. When the same helper file is under several of the given session files, the copy that has a start call is used (a start call in a main session before one in a helper file), whatever the order of the session files.

Row kinds. `task` (one per task), `round` (a breakdown of its task), `review` (a breakdown: one per helper start call that counts as a review and is not inside another review, with every helper it started; only reviews started inside the window get a row), `outside` (the package's work outside any task), `other` (work in the given session files before the first task start or after the last record line; not the package's work), `totals_check` (the last running total of a session file beside the sums of its replies, with `match` equal to `main`, `main_plus_helpers` or `none`) and `client_starts` (below). The `task` rows plus the `outside` row are the whole package; with the `other` row they hold every merged reply exactly once.

Review. A helper start call counts as a review when its agent type ends with `-reviewer` or its name or description matches `REVIEW_PATTERN`.

Time. `wall_s` of a task or round is the length of its span; of the other rows it is the time from the first to the last event. `work_s` sorts the first and last timestamps of every reply of the row into one list and adds, for each gap between neighbours, the smaller of the gap and `IDLE_CAP_S` (300 seconds). Helpers working at the same time are counted once.

Incomplete. A shell call that matches `CLIENT_START_PATTERNS` starts a separate model client whose work is in no session file. When such a call lies in the window, or was made by a helper placed in a task or in `outside`, every row gets `incomplete: true` and one `client_starts` row lists the timestamp of each such call and the id of the task whose span holds the call's own instant (empty when none does). For a helper placed whole, that can differ from the task that holds the helper's tokens, which is chosen by the reply that started the helper.

## Result file

`uv run python -m expcost.result <repo root> <private folder> <test summary file> <out file>`, with this folder on `PYTHONPATH`, builds the result of issue 1666 from the two frozen studies. It scores nothing, and it writes no file when anything differs from a freeze.

## Test command

`uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q`

## What the survey found

Counts only, from the 100 newest session files of this repository and their helper files on 2026-12-26 (4514 files): no line that is not valid JSON; one record type outside the planned list, on 10 records, none with token counts; 230450 `assistant` records, of which 50 are client notices and all 230400 others have a reply id, a timestamp, a requested model and all four counts; 164065 tool results, 6739 of them errors; 4444 helper ids named by start calls, 4414 of them with a helper file; 156 running totals; writes to a task record by 1107 shell calls (72 with an error result), 125 `Edit` calls (15 refused) and 36 `Write` calls.

## Known limits

- Work started as a separate model client from a program other than the shell (a script that starts a client itself) is in no row and is not detected.
- The client-start rule is a pattern list (`CLIENT_START_PATTERNS`). It can also mark a harmless command that merely quotes such a command, which errs on the side of `incomplete`. A `superclaude` command with an option before `run` is not detected, and neither is a client started by its full path.
- The review rule is a name pattern (`REVIEW_PATTERN`). Each reviewer helper is one review row, and a review done by the main session with no helper has no row. The pattern also counts a fix helper described as "fix review findings" as a review. Reviews started by one reply are numbered in the order of their helper ids.
- The reply that writes only a task's start line, and a helper that reply starts, are counted in `outside` or `other`, not in the task.
- A task whose start and end lines are written by one reply has an empty span; when the same reply also writes another task's start line, the package is rejected as an overlap.
- Work of another package done in the same session between this package's first start and last record line is counted in this package's `outside` row.
- A session that worked on a task and wrote no record line through a resolved path is left out, so its work is in no row.
- A record line that a script builds from its arguments or variables (such as `echo "T$1: start sha=$2"`) is not found, like any line built from a shell variable, and so rejects its package. In an earlier run on 2026-12-26 the four newest real packages of that time were rejected for this reason: their sessions wrote the lines through such helper scripts. In the run of 23:09 UTC on the current code the three newest packages were rejected with `UnmatchedRecord` for a start line; which form their sessions used was not looked up for that run. A script written by a shell command instead of a `Write` call (its record line then has no call and the package is rejected), a script written in another session file, and a program that opens the record itself (a Python script) are not followed either. A written script run behind another word (`timeout 30 bash w.sh`, `sudo`, `env`, `then bash w.sh`, `bash -o pipefail w.sh`), fed to a shell (`bash < w.sh`, `cat w.sh | bash`) or named through a variable or `~` is not followed, so its record line has no call and the package is rejected. The same holds for a file passed on with `cat` or `<` when the record write stands in another statement or line (a group `{ cat f; } >> progress.md`, a loop fed at its end with `done < f`, a line continued after `|` or `\`). A script run by its path from the working folder after a `cd` to another folder in the same command is still followed.
- A heredoc that is piped to a shell while the same line also redirects output to a file (`cat <<EOF | bash > /tmp/out`) is read as a stored script, so a record write in its body is not found, its record line has no call and the package is rejected.
- A command that runs the same written script twice gets the script's record lines once, so the second copy of each line has no call and the package is rejected.
- Two characters `<<` that are not a heredoc (a shift in arithmetic such as `$((1<<2))`, or `<<` inside a quoted text) are read as an opener that cannot be read, so a record write on a later line of the same command is not found and the package is rejected.
- The check against real saved session files (`expcost/realcheck.py`) was run to its end on the current code on 2026-12-26 (23:09 UTC) with `--max 5`: it tried 4 packages and stopped at the first one that gave rows, so the fifth was never tried (`tried=4 ok=1`). 1 package was read, 3 were rejected, all with `UnmatchedRecord` for a start line (`kind=start`); `no_session_files=0`, `left_out=13`, `left_out_read_errors=0`. The running total of the one package read matches neither sum (`match=none`). The run took 316 seconds and ended with exit code 0. The check enforces its own limit of 1800 seconds (`--limit-seconds`). One run on four packages says nothing about how many real packages the reader can read.
- The earlier exit code 139 of that check did not come from `expcost`: it came from the measuring wrapper around it, whose periodic stack dump (Python's fault handler, every fixed number of seconds) crashed while the main thread was building search patterns; two runs with the wrapper crashed with the same cut-off dump, and the run without it did not crash but did not end within 40 minutes. It did not end because a search pattern was built again for every written file for every shell command; the patterns are now built once per file name. Why the fault handler's dump itself crashes was not traced into the interpreter.
- A running total that matches neither sum is reported, not explained.
- A shell command that both searches for and writes a record line in one call is counted by every match in its text and so can reject its package. One command that writes to two task records gives every line to the first target.
- A record line whose task id is built from a shell variable (such as `T$N: start sha=`) is not found and so rejects its package.
- A session that wrote several packages' records through paths that stay `unknown` rejects those packages, because the lines cannot be told apart. The rejection is not complete: a line that a sure call wrote through an `unknown` path is left out of a later whole-file `Write` of this package's record, and a sure call is used before an unsure one. When the `unknown` call belonged to another package, a line of this package can then be paired with that call without an error, and its instant is wrong.
- Timestamps are compared as text, which is correct while every timestamp has the same form, as the client writes them.
