# S4: preview

Read when `preview` is next. `preview --run <run folder>` makes no request to ClickUp or GitHub. Never Read the run's `preview.md`, `rollover.md` or `handmade.md`: the person reads them, and the session only relays their paths. Build each path from the run folder.

It reads `desired.json`, `rollover.json`, `handmade.json`, the read snapshot `desired.json` names and a `texts.md` whose first line is `Status: complete`. A missing or unreadable input, or a `texts.md` that is not complete, is `E-CLK-STATE-INVALID`, and no file below is written.

## What it writes

- `preview.md`: the plain-English report, with five parts (below) and one approval-lines block.
- `rollover.md`: the review of the stories, the old items with the action and full comment of each, the changes to items of this iteration and the tasks made twice; one approval-lines block (`refs/rollover.md`).
- `handmade.md`: the related hand-made tasks with their offers, then the others (`refs/handmade.md`); one approval-lines block.
- `preview.json`: one create row `p-<nn>` for each item to create, with the whole body that a later version would send.
- `changes.json`: one row `r-<nn>` for each `update-text`, `close`, `comment` and `close-duplicate` change, with what was seen on the task and the comment.
- `handmade.json`: derive's file, with the full comment added to each offer.

## The parts of preview.md

- Part 0: what the run assumes: the target list and whether it is the previous iteration's list, the dates, the state folder, whose view of ClickUp the run has, and what the "Sync reference" line is for.
- Part 1: the items to create, each with its full text; those already in ClickUp and unchanged; planned issues already closed on GitHub (the plan is stale for them); a note when no push code is offered.
- Part 2: the rollover counts and one line per change.
- Part 3: the related hand-made tasks and the offered ids.
- Part 4: the findings (for example an unmapped match, an ambiguous or lost create, a mapped item that reads missing or refused, a text edited by hand, unsettled stories, a previous iteration that is not named), then the reads still UNVERIFIED in this version. Each such read is a ClickUp read that has not been checked against live ClickUp.

## The codes

Each of the three files ends with its approval-lines block. A code is 12 lower-case hex characters, and a code appears only inside that block. The block says approvals are not built in this version. Its lines read `push: <code> (not usable yet)`, `push: no code, because a finding in part 4 is open`, or `<part>: nothing to approve`. `preview.md` holds the push, rollover and hand-made lines; `rollover.md` holds the rollover line; `handmade.md` the hand-made line. The codes are also kept in `state.json`, where the result block reads them. A code is a digest of the files it binds, so a change to one of them gives a new code.

`ITERCLICK preview ok items=<n> creates=<n> unchanged=<n> updates=<n> changes=<n> handmade=<n> findings=<n> no_push=<true|false> pending_reads=<n>`

## After preview

A `texts --check` run now would read the files of S4 as foreign changes, so a stale S3 restarts at `texts --prepare` (`refs/texts.md`), and `resume` sends it there. The next verb is `finish`.
