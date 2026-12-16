# S4: preview

Read when `preview` is next. `preview --run <run folder>` makes no request to ClickUp or GitHub. Never Read the run's `preview.md`, `rollover.md` or `handmade.md`: the person reads them, and the session only relays their paths. Build each path from the run folder.

## What the person finds

- `preview.md`: the plain-English report, in five parts (below).
- `rollover.md`: the review of the stories, the old items with each one's action, and the full comment of each one that gets a change.
- `handmade.md`: the related hand-made tasks with their offers, then the others.

## The parts of preview.md

- Part 0: what the run assumes: the target list and whether it is the previous iteration's list, the dates, the state folder, whose view of ClickUp the run has, and what the "Sync reference" line is for.
- Part 1: the items to create, each with its full text; those already in ClickUp and unchanged; planned issues already closed on GitHub (the plan is stale for them); a note when no push code is offered.
- Part 2: the rollover counts and one line per change.
- Part 3: the related hand-made tasks and the offered ids.
- Part 4: the findings (for example an unmapped match, an ambiguous or lost create, a mapped item that reads missing or refused, a text edited by hand, unsettled stories, a previous iteration that is not named), then the reads still UNVERIFIED in this version. Each such read is a ClickUp read that has not been checked against live ClickUp.

Each of the three files ends with an approval-lines block. In this version it says approvals are not built, so nothing in it is passed to any verb. The next verb is `finish`.
