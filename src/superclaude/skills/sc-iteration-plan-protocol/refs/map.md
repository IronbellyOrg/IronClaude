# Wave 7: Work map and producer self-check

Two verbs, no worker, both pure functions of the run's files: the same inputs always give the same bytes.

1. `build map --run <run dir>`: refuses unless wave 6 ended. It writes `plan/map.json` (lanes, start lines, tasks and the write intents), `PLAN.md` (the plan record at the run root) and `overview/<person id>.md`, one per owner. Nothing is written when any of them fails. A person who no longer owns a story loses their overview file.
2. `check map --run <run dir>`: the producer self-check, run before any review. It rebuilds the map in memory and refuses a `plan/map.json` that is older than the run's files ("run `build map` again"), then runs the MAP checks over the map and the two owner-facing texts.

What the map holds:

- Lanes per owner: the connected pieces of one owner's stories over the `hard`, `partial`, `planned-order` and `merge-scope` edges, each in topological order. An edge between two owners never shares a lane; it becomes a start check "between people".
- Features and tasks: one task per person and feature that has a story of theirs, named `<feature id>-<person id>`. A `task-merge` proposal exists only for a person with more stories than `tasks.min_stories` in the config, and only into that person's largest task. A merge takes effect only with the approver's `task-merge` ruling.
- Write intents: what a later version would write to the board for each story. This version writes none of them.
- Counts that add up: stories, tasks, features and lanes, repeated in `PLAN.md` and each overview.

Owner-facing text goes through `lib/render.py`: every issue is named as repository, number and title, never as a bare number, and no wide dash is used.

MAP-2 (every story is open and on the board in this iteration, the ending one or none) honours an approver's `include` ruling for a story still on an older iteration, as select rule 3 does; a later `exclude` or `move` ruling overrules it.

A failed check prints one line per problem, each starting with its check id (`MAP-1` to `MAP-26`) and the first problem in the result line. Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`.

## Rulings that change it

Only the approver can record `feature`, `task-merge`, `assignee-remove`, `pipeline`, `release-status`, `launch` and `branch-role`. The session can record `goal`, `route`, `scope`, `note` and `start` with a cited source. `data/vocabulary.json` lists the kinds and who may record each; `ruling add` refuses a value outside its list.

## Ends when

`check map` exits 0 and `plan/map.json` exists (gate G8, producer self-check).

## Stops

`E-ITER-CYCLE` (exit 1, not a stop; also found here), `E-ITER-ROUTE-MISSING` and `E-ITER-NO-OWNER` (exit 1, not a stop), `E-ITER-RULING-INVALID`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`.
