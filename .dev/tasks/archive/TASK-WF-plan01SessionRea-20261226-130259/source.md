# Part 01 of issue 1666: the session reader and the per-task rows

## In plain words

Background: issue 1666 wants to know what each task of a work loop costs in tokens and time. The client program already saves a log of every conversation (a "session file"). This part builds the code that reads those logs and turns them into one row per task. It proves nothing about savings yet, and it makes no paid call.

What each answer does: Go: this part is planned, built and sent as one pull request. No go: nothing is built and every later part waits.

Risks: the session file format is not documented, so the reader is written against real files and fails loudly on anything it does not recognise.

## What it delivers

All files go under `.dev/eval-workspaces/exp-cost-recording/`. No installed command, skill, agent or hook changes.

1. A reader (`expcost/sessions.py`) that takes a session file and gives back, with no message text: one record per model reply (which model was asked, which answered, the four kinds of token counts, first and last time), every running total the client saved, the timestamped tool calls, and the helper sessions (sub-agents) found under the session at any folder depth.
2. A row builder (`expcost/record.py`) that reads a finished task folder's record (`progress.md`) and the reply records, and writes rows per task, per round, per review and for work outside any task, each with tokens per answering model, elapsed time and working time (parallel work counted once).
3. One export, `helper_calls()`, that issue 1674 part 05 (the experiment on follow-up findings) can use later for tokens, model and time. No file of issue 1674 is changed.

The rules it follows:

- A reply written over several lines counts once. Within one file, counts that stay equal or rise are fine and the last is used. A falling, negative, malformed or conflicting count is an error, never a silent zero.
- A task starts at the tool call that writes its start line to the task record. It ends at the call that writes its first "complete" line, or its last "blocked" line if it never completes. Later re-review lines for the same task are counted as work outside tasks.
- Every line of the task record must match exactly one tool call. If one does not, the reader says so and the package is not used.
- A helper belongs to the task that started it. A helper id with no file is an error.
- A shell call that starts another model client is listed, and that package's rows are marked incomplete, because that work appears in no total.

## Acceptance checks

- On made-up session files with hand-counted values, every row matches exactly.
- Task rows plus the "outside tasks" row add up to the whole package.
- The export fills every field of the issue 1674 usage row except the three that only the caller knows.
- No output contains message text (a marker string planted in the test files appears nowhere).
- `uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q` passes with no network and no model call.
- Only files under `.dev/eval-workspaces/exp-cost-recording/` and `.dev/tasks/` changed.

## Tests written first (they fail before the code exists)

- A reply spread over three lines, plus a copy in a second file, counts once.
- A falling count, a negative count and a malformed record each raise an error.
- A helper file two folders down is found; a missing helper file raises an error.
- Two helpers working during the same minute give one minute of working time.
- A second "complete" line after the final review goes to outside work.
- One call that writes an end line and the next start line counts once, to the ending task.
- A task record line with no matching call is reported.
- A shell call that starts a model client marks the rows incomplete.

## What it needs first

Nothing. It is the first part.

## May it run in parallel with another part?

No. Every other part waits for it.
