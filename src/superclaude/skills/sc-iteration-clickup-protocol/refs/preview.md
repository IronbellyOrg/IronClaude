# S4: preview

Read when `preview` is next. `preview --run <run folder>` makes no request to ClickUp or GitHub. Never Read the run's `preview.md`, `rollover.md` or `handmade.md`: the person reads them, and the session only relays their paths. Build each path from the run folder.

It reads `desired.json`, `rollover.json`, `handmade.json`, `facts.json`, `inputs/plan-projection.json`, the read snapshot `desired.json` names, the mapping of this iteration and of the previous one (a missing `mapping.json` is not a stop: the preview goes on with no mapping, and part 0 says the previous list is not known; an unreadable one is `E-CLK-STATE-INVALID`), and a `texts.md` whose first line is `Status: complete`. A missing or unreadable input, or a `texts.md` that is not complete, is `E-CLK-STATE-INVALID`, and no file below is written. A missing or invalid `config.lock.json` gives `E-CLK-CONFIG-MISSING` or `E-CLK-CONFIG-INVALID` instead.

## Stops

- `E-CLK-STATE-INVALID` for the inputs above: no file is written. It is also raised when a machine file holds a code field or an approval line, or an owner file shows an approval line or a code outside its block (the machine files and the first-written owner files stay, so start a new run).
- `E-CLK-APPROVAL-STALE` when an owner file holds no single approval-lines block or cannot be read. By then the machine files and the owner files are written and nothing was approved, so start a new run.

## What it writes

- `preview.md`: the plain-English report, with five parts (below) and one approval-lines block.
- `rollover.md`: the review of the stories, the old items with each one's action, and the full comment of each one that gets a change, the changes to items of this iteration and the tasks made twice; one approval-lines block (`refs/rollover.md`).
- `handmade.md`: the related hand-made tasks with their offers, then the others (`refs/handmade.md`); one approval-lines block.
- `preview.json`: one create row `p-<nn>` for each item to create, with the body that a later version would send, everything except the parent, which a push adds from the mapping (the row carries `parent_key` and `requires` instead).
- `changes.json`: one row `r-<nn>` for each `update-text`, `close`, `comment` and `close-duplicate` change, with what was seen on the task and the comment (none on an `update-text` row).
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
