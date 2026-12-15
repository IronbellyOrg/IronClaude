# Hand-made tasks (report text only)

Read at S2 when `derive` has run. `derive` lists the hand-made tasks into `handmade.json`; `preview` writes the person's run file `handmade.md` and adds the full comment of each offer to `handmade.json`. Never Read the run's `handmade.md` or `handmade.json`: give the person the path of the run's `handmade.md`, and the counts of the `preview` and `derive` lines.

## Which tasks are hand-made

A task of the search scope (`refs/read.md`) is hand-made when all of these hold:

- its id is in no mapping or journal of any iteration under the state root (the id of a task made twice counts as mapped);
- its id is in no imported receipt;
- it carries no recovery line of this team. A task that carries one is an unmapped match (`E-CLK-UNMAPPED-MATCH`, `refs/derive.md`), not a hand-made task.

## Which ones relate to the iteration

The first reason that fits, in this order:

1. `parent`: it sits under a mapped id, at any depth the listing shows.
2. `link`: its description links a story of either plan (the issue address not followed by a digit). Its name is not read. Custom field values are not in the rows of the read snapshot, so they are not read in this version.
3. `assignee`: it is open (the closed rule of `refs/read.md`) and an assignee is a person of the team file or an assignee read live on an old item of the previous iteration.

Every other hand-made task is listed by name and link under "other tasks in these lists, left alone". None is reduced to a count.

## What the run keeps

A hand-made task's row keeps the SHA-256 of its description, not the text. `handmade.md` is headed with the name of the ClickUp user whose view the run has, and the preview states that the run sees only what that user can see: a private task, or one in another list, is in no check.

## The two offered actions

Only a related task has offers: `close` and `comment`, each with an id `h-<nn>`. No other action is offered for a hand-made task.

The comment of each offer is built by `preview` and shown in full in `handmade.md`. It holds one line per story the task links that has an outcome line (`refs/rollover.md`); when none has, one fixed sentence (for `close`: the task is closed as part of the review of the previous iteration; for `comment`: it was reviewed and nothing was changed on it); then "Time logged on this task stays here."; then the line `Sync record: <iteration key> <close|comment> <task id>`.

## What this version does with them

The offers are a report: the approval-lines block of the run's `handmade.md` says approvals are not built in this version. A hand-made task that is open under an old parent keeps that parent at `leave` in the rollover review. S8 (`refs/apply.md`) would apply the offers and is not built in this version.
