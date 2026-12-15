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
- Items are joined by ClickUp id and issue set, never by name. A person is matched from the receipt's assignee names through the planning names and the team file's `aliases`, then checked against the live assignee ids when the task could be read.

## This run's own iteration

An entry whose `iteration_id` is this run's must match the wanted items: each receipt subtask holds exactly the issue set of one wanted task, with the same person; each receipt parent is the parent of such tasks that all belong to one wanted feature. Otherwise no event is written and the stop is `E-CLK-IMPORT-UNMATCHED`.

## An earlier iteration

Its items become `legacy-parent` (receipt type story) and `legacy-task` (subtask), keyed `["legacy", <ClickUp id>]`. A person is set only when exactly one person matches; otherwise it stays null in the event.

## Bare issue numbers

A bare number gets a repository from `default_repo` only when the entry's handoff folder holds a story file of that number with no repository prefix. The `imported` event then records `repo_sources`, a map from each such issue (`Owner/Repo#N`) to the word `default-repo`; a number that could not be resolved is listed in the event's `unresolved_issues`.

## Stops

- `E-CLK-STATE-INVALID`: a receipt that cannot be read as JSON, has no `created` list, lists no item, names one ClickUp id twice, or has an item shape this skill does not know; also a run file that cannot be read, a run folder that is not under the state root, an index key for the run's iteration that differs from the run's own, or an item with no `imported` event after the write pass; among other causes, a state root that is not absolute, missing, not a folder, not writable or inside a git checkout, an unreadable `iterations.jsonl`, and an unreadable or self-contradicting journal or mapping.
- `E-CLK-RUN-LOCKED`: a held `writer.lock`.
- `E-CLK-WORKER-STALLED`: the run was blocked by `texts --check`; start a new run.
- `E-CLK-IMPORT-UNMATCHED`: a receipt item of the run's own iteration matches no wanted item (see "This run's own iteration").
- `E-CLK-RUN-NOT-FOUND`, `E-CLK-CONFIG-MISSING` or `E-CLK-CONFIG-INVALID`: the `--run` folder has no state file, or the run's copy of the team file is missing or breaks a rule.
- `E-CLK-ITERATION-KEY` (a wait): the key or the dates of a receipt entry's iteration belong to another iteration. No ruling is taken for it; correct the entry (`refs/intake.md`).
- `E-CLK-PREVIOUS-MISSING` or `E-CLK-PLAN-SHAPE`: the handoff folder of an entry whose receipt has bare issue numbers does not exist, or its `stories.json` is missing or has a shape this skill does not know; `E-CLK-PLAN-SHAPE` also when an entry's title has no letter or digit to make a key from.
- `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`: a ClickUp read that fails other than as not found or refused (a refused task read is `inaccessible` only when a read of the token's own user then works; otherwise it is `E-CLK-AUTH`). It stops the verb before any event of that receipt is written.
