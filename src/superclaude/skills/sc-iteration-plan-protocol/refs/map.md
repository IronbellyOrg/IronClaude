# Wave 7: Work map and producer self-check

Two verbs, no worker, both pure functions of the run's files: the same inputs always give the same bytes.

1. `build map --run <run dir>`: refuses unless wave 6 ended. It writes `plan/map.json` (lanes, start lines, tasks and the write intents), `PLAN.md` (the plan record at the run root) and `overview/<person id>.md`, one per owner. Nothing is written when any of them fails. A person who no longer owns a story loses their overview file.
2. `check map --run <run dir>`: the producer self-check, run before any review. It rebuilds the map in memory and refuses a `plan/map.json` that is older than the run's files ("run `build map` again"), then runs the MAP checks over the map and the two owner-facing texts.

What the map holds:

- Lanes per owner: the connected pieces of one owner's stories over the `hard`, `partial`, `planned-order` and `merge-scope` edges, each in topological order. An edge between two owners never shares a lane; it becomes a start check "between people".
- Features and tasks: one task per person and feature that has a story of theirs, named `<feature id>-<person id>`. A `task-merge` proposal exists only for a person with more stories than `tasks.min_stories` in the config, and only into that person's largest task. A merge takes effect only with the approver's `task-merge` ruling.
- Story order in a lane: a story comes after its prerequisites; among stories that are free to go first, the order is the card's priority proposal (Urgent, High, Medium, Low), then its kind (gap-closer, enhancement, bug-fix, docs, test, chore, decision), then the story that unblocks the most others, then the board's Complexity (Simple, Medium, Complex), then the size, then the key. Two stories joined by a merge-scope link are ordered by that same key unless that would close a cycle. Lanes are listed by their best story.
- Write intents: only the assignee changes the plan needs. An `assignee-add` for a story whose owner is not assigned yet, and an `assignee-remove` only for a login the approver's `assignee-remove` ruling names; every other login that is assigned stays and becomes a start check. Each intent says whether the writer account lacks write access to the repository and who could make the write instead. The other board writes are planned at wave 10, not here.
- Counts that add up: stories, tasks, features and lanes, repeated in `PLAN.md` and each overview.

Owner-facing text goes through `lib/render.py`: every issue is named as repository, number and title, never as a bare number, and no wide dash is used.

MAP-2 (every story is open and on the board in this iteration, the ending one or none) honours an approver's `include` ruling for a story still on an older iteration, as select rule 3 does; a later `exclude` or `move` ruling overrules it.

A failed check prints one line per problem, each starting with its check id (`MAP-1` to `MAP-26`) and the first problem in the result line. Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`.

## The 26 checks

| MAP check | What it checks |
|---|---|
| `MAP-1` | The selected issues, the stories of the map and the assignment rows are the same set. |
| `MAP-2` | Every story is open. Its board iteration is empty, the plan's iteration or the ending one; an issue the approver's include ruling put in is exempt. |
| `MAP-3` | Sections 1 and 5 of `PLAN.md` equal what `plan/map.json` rebuilds (story, link, start line, lane, gate). |
| `MAP-4` | Two stories of one owner joined by a lane edge (hard, partial or planned-order) sit in one lane, the prerequisite first. |
| `MAP-5` | A story that starts now is first in its lane and waits for nothing (no earlier story, no other person, no outside item, no world state, no assignee check); a story that waits for a world state names who settles it. |
| `MAP-6` | The start line of a story makes only its owner the actor; the people named in a between-people check and the writer of an assignee check are the exceptions. |
| `MAP-7` | A story that changed owner during the run no longer shows the earlier owner's name on its row, except inside a between-people mention. |
| `MAP-8` | Every dependency and every overlap between planned stories still shows in `PLAN.md`. |
| `MAP-9` | The gate of a story in the map is its card's gate, a gate other than none shows in section 11 of `PLAN.md`, and no gate sits on a selected issue that is outside the map. |
| `MAP-10` | A recommended answer to an open question never decides a gate and never says to start now against the story's start line. |
| `MAP-11` | A between-people start check names the real owner of the story it waits for. |
| `MAP-12` | Every planned `assignee-remove` has an approved `assignee-remove` ruling; the owner of each story is assigned or planned to be; every other assigned login stays only with a ruled removal or a start check. |
| `MAP-13` | The owner of each story is active, has write access to its repository and has every capability the card needs. |
| `MAP-14` | A story given to someone other than its area owner got there by a person ruling or by picked-up work, or the area owner is not a candidate. |
| `MAP-15` | `apply links` is repeat-safe: a second run changes no file (skipped when the check has no run folder). |
| `MAP-16` | Each overview's story count, lane counts (and how many start now), size counts and table rows match the map, and every owner has an overview. |
| `MAP-17` | Every story has a repository and a number to link, and no note is cut off with an ellipsis (a text the build shortened on purpose is exempt). |
| `MAP-18` | No dash wider than a hyphen appears in `PLAN.md` or an overview. |
| `MAP-19` | The owner-facing texts pass the render rules of `lib/render.py` (every issue named as repository, number and title). |
| `MAP-20` | Every time in the texts is followed by its zone label, and the label is the configured zone. |
| `MAP-21` | No duration (minutes, hours, days, weeks or months) is used as a reason (selection, assignment, rulings, cards, answers). |
| `MAP-22` | No branch name appears in a story's text; the generated branch-role lines are the one allowed place. |
| `MAP-23` | Every ruling has a known kind, a reason, a source and a known person (or the session) as author; a ruling kind only the approver may record carries the approver's quoted words. |
| `MAP-24` | Each lane holds stories of its one owner. |
| `MAP-25` | The tasks are consistent: ids are unique, a merged task is named by one host and is not also a task, each person and feature with stories has a task or a host that merged it, every story sits in its own person's task, each merge in the record matches the host's list and has a task-merge ruling. |
| `MAP-26` | The themes are consistent: each theme appears once, in a configured feature or in other, with a reason from the closed list; a theme listed in the config stays in its feature unless a feature ruling moved it; the reason none belongs to other only; every story's feature is its theme's feature. |

## Rulings that change it

Only the approver can record `feature`, `task-merge`, `assignee-remove`, `pipeline`, `release-status`, `launch` and `branch-role`. The session can record `goal`, `route`, `scope`, `note` and `start` with a cited source. `data/vocabulary.json` lists the kinds and who may record each; `ruling add` refuses a value outside its list.

## Ends when

`check map` exits 0 and `plan/map.json` exists (gate G8, producer self-check).

## Stops

`E-ITER-CYCLE` (exit 1, not a stop; also found here), `E-ITER-ROUTE-MISSING` and `E-ITER-NO-OWNER` (exit 1, not a stop), `E-ITER-RULING-INVALID`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`.
