# Wave 7: Work map and producer self-check

Two verbs, no worker, both pure functions of the run's files: the same inputs always give the same bytes.

1. `build map --run <run dir>`: refuses unless wave 6 ended. It writes `plan/map.json` (lanes, start lines, tasks and the write intents), `PLAN.md` (the plan record at the run root) and `overview/<person id>.md`, one per owner. Nothing is written when any of them fails. A person who no longer owns a story loses their overview file.
2. `check map --run <run dir>`: the producer self-check, run before any review. It refuses with exit 1 when `plan/map.json` or `PLAN.md` is missing. It rebuilds the map in memory and refuses a `plan/map.json` that is older than the run's files ("run `build map` again"), then runs the MAP checks over the map and the two owner-facing texts.

What the map holds:

- Lanes per owner: the connected pieces of one owner's stories over the `hard`, `partial`, `planned-order` and `merge-scope` edges, each in topological order. An edge between two owners never shares a lane; it becomes a start check "between people".
- Features and tasks: one task per person and feature that has a story of theirs, named `<feature id>-<person id>`. A `task-merge` proposal exists for a task that holds fewer stories than `tasks.min_stories` in the config (none when it is 0 or unset), and only into that person's largest task (ties go to the feature listed first in the config). The task id must also be unique: the build refuses a task id that two different pairs of feature and person would share. A merge takes effect only with the approver's `task-merge` ruling.
- Story order in a lane: a story comes after its prerequisites; among stories that are free to go first, the order is the card's priority proposal (Urgent, High, Medium, Low), then its kind (gap-closer, enhancement, bug-fix, docs, test, chore, decision), then the story with the most direct dependents (`hard`, `partial` or `planned-order` edges, any owner), then the board's Complexity (Simple, Medium, Complex), then the size (smallest first), then the key. Two stories joined by a merge-scope link are ordered by that same key unless that would close a cycle. Lanes are listed by their best story.
- Write intents: only the assignee changes the plan needs. An `assignee-add` for a story whose owner is not assigned yet, and an `assignee-remove` only for a login the approver's `assignee-remove` ruling names; every other login that is assigned stays and becomes a start check. Each intent says whether the writer account lacks write access to the repository and who could make the write instead. The other board writes are planned at wave 10, not here.
- Start lines: a story starts now only when nothing blocks it. Blocking is the story before it in its lane, a `hard` or `planned-order` prerequisite that is not planned (an outside item), a prerequisite of another owner (a start check "between people"), a world state, or another assigned login. Edges to a closed story are ignored, a `completion` or `conditional` edge only adds a note, and for a merge-scope pair across two owners only the later story waits.
- Also in `plan/map.json`: each theme with its feature, reason and proposed owner, the owners each story has had in earlier builds (the previous `plan/map.json` is an input of the build), the task-merge proposals and merges, and a `problems` list.
- Counts: `plan/map.json` holds the counts of stories, tasks, features and lanes, and per owner the stories and the lanes that start now, and the stories by size over all owners. Each overview repeats its owner's story count, size counts and lane counts. `PLAN.md` has no count block.

Owner-facing text goes through `lib/render.py`: every issue and pull request is named as repository, number and title, never as a bare number (a bare number fails `build map` and MAP-19), and no wide dash is used.

MAP-2 (every story is open and on the board in this iteration, the ending one or none) honours an approver's `include` ruling for a story still on an older iteration, as select rule 3 does; a later `exclude` or `move` ruling overrules it.

A failed MAP check prints one result line with the number of problems and the first one, which starts with its check id (`MAP-1` to `MAP-26`); every problem, one per line with its check id, is in the `errors` list of that call's receipt file in the run's `receipts/` folder. Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`.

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
| `MAP-8` | For each dependency between two planned stories, the dependent story is named in section 4 or 5 of `PLAN.md`; for each overlap between two planned stories, both issues are named in section 7. |
| `MAP-9` | The gate of a story in the map is its card's gate, a gate other than none shows in section 11 of `PLAN.md`, and no gate sits on a selected issue that is outside the map. |
| `MAP-10` | A recommended answer to an open question never decides a gate and never says to start now against the story's start line. |
| `MAP-11` | A between-people start check names the real owner of the story it waits for. |
| `MAP-12` | Every planned `assignee-remove` has an approved `assignee-remove` ruling; the owner of each story is assigned or planned to be; every other assigned login stays only with a ruled removal or a start check. |
| `MAP-13` | The owner of each story is active, has write access to its repository, has every capability the card needs and, for a person on a light load, the story fits the light profile (the owner must pass the candidate test of `assign`, except that the `shared-scope` exclusion of the light profile is not tested here). |
| `MAP-14` | A story given to someone other than its area owner got there by a person ruling or by picked-up work, or the area owner is not a candidate (tested as in MAP-13, without the light profile's `shared-scope` exclusion). |
| `MAP-15` | The link slices have no problems and an `apply links` dry run changes no file (it passes when the run has no link slices, and is skipped when the check has no run folder). |
| `MAP-16` | Each overview's story count, lane counts (and how many start now), size counts and table rows match the map, and every owner has an overview. |
| `MAP-17` | Every story has a repository and a number to link, and no note is cut off with an ellipsis (a text the build shortened on purpose is exempt). |
| `MAP-18` | No dash wider than a hyphen appears in `PLAN.md` or an overview. |
| `MAP-19` | The owner-facing texts pass the render rules of `lib/render.py` (every issue named as repository, number and title). |
| `MAP-20` | Every time in the texts is followed by its zone label, and the label is the configured zone. |
| `MAP-21` | No number with a time unit (minutes, hours, days, weeks, months, or h, d, w after a number) is used as a reason (selection, assignment, rulings, cards, answers). |
| `MAP-22` | No branch name of 3 or more characters that the run knows (the role branches of the repositories in the facts and the branches in `ongoing.tsv`) appears in `PLAN.md` or an overview; the generated branch-role lines of `PLAN.md` are the one allowed place. |
| `MAP-23` | Every ruling in force has a known kind, a reason, a source and a known person (or the session) as author; a ruling kind only the approver may record is recorded by the approver and its source carries the approver's quoted words. |
| `MAP-24` | Each lane holds stories of its one owner. |
| `MAP-25` | The tasks are consistent: ids are unique and each id is `<feature id>-<person id>`; each task's person has a story in the plan; a merged task is named by one host, is not also a task and ends with its host's person (no merge across people); each person and feature with stories has a task or a host that merged it; every story sits in its own person's task or in the host that merged it, and the stories of the tasks are the stories of the plan, with every story's task one of the plan's tasks; each merge in the record matches the host's list and has a task-merge ruling. |
| `MAP-26` | The themes are consistent: each theme appears once, in a configured feature or in `other`, with a reason from the closed list; a theme listed in the config stays in its listed feature with the reason `listed`, unless a `feature` ruling moved it; a theme in `other` has the reason `none` or `approver-choice`, and the reason `none` belongs to `other` only; every story's feature is its theme's feature. |

## Rulings that change it

Only the approver can record `feature`, `task-merge`, `assignee-remove`, `pipeline`, `release-status`, `launch` and `branch-role`. The session can record `goal`, `route`, `scope`, `note` and `start` with a cited source. `data/vocabulary.json` lists the kinds and who may record each; `ruling add` refuses a value outside its list. A `task-merge` ruling names the small task and the host proposed by the last `build map`, with the reason `small-task`; a `feature` ruling needs the reason `approver-choice`; an `assignee-remove` ruling names a login assigned on the issue; a session `dependency` ruling adds a hard edge that lanes and start lines use.

## Ends when

`check map` exits 0 and `plan/map.json` exists (gate G8, producer self-check).

## Stops

`E-ITER-RULING-INVALID` (from `ruling add`), `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`. A cycle among one owner's stories makes `build map` fail with exit 1 and the message `<person>: a cycle among <keys>`, with no error code; no code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER`.
