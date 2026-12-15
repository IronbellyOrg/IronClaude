# S2: derive

Read when `derive` is next. `derive --run <run folder>`. It needs a complete read generation (`refs/read.md`), else `E-CLK-STATE-INVALID`.

## The wanted items

- The plan's shape is checked first (`E-CLK-PLAN-SHAPE`), before `desired.json` is written: the feature items are the features that hold a story; there is one task item for each feature and person pair; the issues of the task items equal the plan's stories; each issue is on one task. A person who has a task and no `people` entry in the team file is `E-CLK-CONFIG-INVALID` naming that key path.
- Each item carries its name, status, priority, tags, department, due date and assignee, its stories and its recovery line (the "Sync reference" line). The item key is `["feature", <feature id>]` or `["task", <feature id>, <person id>]`.
- An item whose kind of write (create or update) the team file's `writes` switches off is not planned.
- `derive` does not decide create against unchanged. `preview` does, after the text exists (`refs/preview.md`).

## The reconcile, read side

`derive` looks at each item of every iteration under the state root whose last event shows a create that was sent and not settled, against the snapshot of `refs/read.md`. A held `writer.lock` is `E-CLK-RUN-LOCKED`.

- Exactly one task carries the item's recovery line: it is adopted and read back by id.
- Two or more carry it: `E-CLK-AMBIGUOUS` (below).
- None carries it: the item stays `unknown`. Part 4 of the preview says so.

The reconcile can append events to an iteration's journal and rebuild its mapping.

## The unmapped-match finding

A listed task is an unmapped match when its id is in no journal or mapping, no item's `duplicates` and no imported receipt, and it either carries a recovery line with this team's slug or has the exact planned name of a create row under its planned parent. It is a finding in part 4 of the preview (`E-CLK-UNMAPPED-MATCH`, a finding here), never a stop of `derive`. While any finding is open, `no_push` is `true` and the preview gives no push code. The person settles a match by adding the receipt that made it to `receipt_imports` and starting a new run; the `adopt` answer cannot be recorded in this version.

## E-CLK-AMBIGUOUS

- In a `--plan-run` start it is a finding in part 4 of the preview, with no push code.
- In a run that continues with `--resume` it is a wait: `derive` stops with `ITERCLICK derive wait code=E-CLK-AMBIGUOUS items=<n>` and the block's `escalations` name the tasks that carry one recovery line. Those sentences say to answer with `adopt`. This version cannot record that answer. The person settles the tasks in ClickUp by hand and then resumes with `--refresh`, so that a new read is taken (the block's `next` is the resume command without that flag: add it). Say that, and do not send an `adopt` line.

## Other stops

- `E-CLK-STATE-INVALID`: the state root is unusable, an iteration's journal or mapping cannot be read, this run's own `facts.json` has no iteration with an end date, a run file, an imported receipt, `rulings.tsv` or a live generation cannot be read or has a shape the skill does not know.
- `E-CLK-PREVIOUS-MISSING`: the previous iteration has no `mapping.json`.
- `E-CLK-PLAN-SHAPE`: the plan lists a feature twice, gives one person two tasks in one feature, puts a story on more than one wanted task, names a feature or a person the plan lacks, or its feature items or issues do not match its stories (iterclick.py `_check_plan`).
- `E-CLK-CONFIG-INVALID`: a person with a task in the plan has no `people` entry in the run's copy of the team file, or that copy breaks any other rule (the stop names the key path); `E-CLK-CONFIG-MISSING` when the copy is gone.
- `E-CLK-RUN-LOCKED`: a held `writer.lock` (`run.lock` is taken by the first verb of the invocation and `derive` reuses it). A run folder with no state file is `E-CLK-RUN-NOT-FOUND`.
- `E-CLK-WORKER-STALLED`: the run was blocked by `texts --check`; start a new run (the block's `next` is the start command).
- `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`: a read-back by id fails other than as not found or refused.

## What derive writes

`desired.json` (the items, the reconcile results, the findings and `no_push`), `rollover.json` (`refs/rollover.md`) and `handmade.json` (`refs/handmade.md`).

`ITERCLICK derive ok features=<n> tasks=<n> issues=<n> findings=<n> no_push=<true|false> stories=<n> old_items=<n> handmade=<n>`

`issues` is the number of the plan's stories.
