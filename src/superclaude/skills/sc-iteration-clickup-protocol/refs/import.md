# S0: import receipts

Read when the team file's `receipt_imports` lists a receipt that is not imported yet. `intake` runs this step itself (its step 10), so in a normal start the session never calls it.

`import --run <run folder>` repeats the step. It reads the run's own team file copy (`config.lock.json`), so an entry added to the team file after the start is imported by a new `--plan-run` start, not by this verb. It prints `ITERCLICK import ok imported=<n> skipped=<n> unmatched=0`.

## What a receipt is

A push receipt made by hand: a JSON file with a `created` list. Each entry of `receipt_imports` gives `path`, `iteration_id`, `title`, `start`, `end`, `handoff` (the published handoff folder of that iteration) and, optionally, `default_repo` (`<owner>/<name>`) for bare issue numbers.

## How it is imported

- An id that already has an `imported` event of the receipt's file hash is skipped, so a repeat, or a run that stopped half way, writes no event twice. The import counts as recorded only when every listed id has its event.
- When an entry still has work to import, each of its tasks is read once; the live name and description digests are kept in the event.
- The journal gets one `imported` event per item and the mapping is rebuilt with origin `imported`.
- A task that reads not found or refused is journaled `missing` or `inaccessible` after its `imported` event. The import goes on.
- Items are joined by ClickUp id and issue set, never by name. A person is matched from the receipt's assignee names through the planning names and the team file's `aliases`, then checked against the live assignee ids.

## This run's own iteration

An entry whose `iteration_id` is this run's must match the wanted items: each receipt subtask holds exactly the issue set of one wanted task, with the same person; each receipt parent is the parent of such tasks that all belong to one wanted feature. Otherwise no event is written and the stop is `E-CLK-IMPORT-UNMATCHED`.

## An earlier iteration

Its items become `legacy-parent` (receipt type story) and `legacy-task` (subtask), keyed `["legacy", <ClickUp id>]`. A person no one matches stays null in the event.

## Bare issue numbers

A bare number gets a repository from `default_repo` only when the entry's handoff folder holds a story file of that number with no repository prefix. The `imported` event then records `repo_sources`, a map from each such issue (`Owner/Repo#N`) to the word `default-repo`; a number that could not be resolved is listed in the event's `unresolved_issues`.

## Stops

- `E-CLK-STATE-INVALID`: a receipt that cannot be read as JSON, lists no item, or has an item shape this skill does not know.
- `E-CLK-RUN-LOCKED`: a held `writer.lock`.
- `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`: a ClickUp read that fails other than as not found or refused. It stops the verb before any event of that receipt is written.
