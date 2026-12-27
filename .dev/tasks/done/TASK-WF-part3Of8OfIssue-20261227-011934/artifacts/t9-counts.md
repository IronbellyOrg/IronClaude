# Task 9: the counts of round 1, the failed reads and the generated files

## In plain words

Background: round 1 ran twice. The first run left 33 of 380 claims unreadable because of a collector fault; after the repair the second run leaves none.
What each answer does: No answer needed.
Risks: the pick of 30 claims from the first run is void; 37 reader files changed and have no fingerprint line until they are read again.

**State of this task: complete on the values of the last run.** No line of `cases.jsonl` carries a read flag, so no decision was needed for the last run.

## The six counts

`collect.py check-counts`, run locally after the second run. Exit code 0. Printed:

```
claim comments: 389
first claims: 380
unreadable: 0
too young: 131
presumed good: 176
to be read: 73
```

The four groups add up to the first claims: 0 + 131 + 176 + 73 = 380.

## The failed reads

| Flag | unreadable | too young | presumed good | to be read | All groups |
|---|---|---|---|---|---|
| `issue` | 0 | 0 | 0 | 0 | 0 |
| `timeline` | 0 | 0 | 0 | 0 | 0 |
| `blockers` | 0 | 0 | 0 | 0 | 0 |
| `pr_list` | 0 | 0 | 0 | 0 | 0 |

Lines with a non-empty `read_failed`: 0 of 380. No claim is in the group "unreadable". No decision was needed.

## The pick of the check sample

`collect.py check-sample`, exit code 0, count line `presumed-good claims to read as a check: 30`. The 30 numbers, in the order printed:

599, 788, 879, 441, 610, 755, 757, 597, 773, 1269, 917, 394, 1094, 998, 881, 1004, 725, 361, 826, 792, 764, 719, 1321, 774, 1374, 1272, 440, 922, 1010, 1188.

The pick of the first run is void. No reader case file of these claims was opened and no label was written.

## The generated files

Rule of section 4 of `plan.md`: a file may enter git with at most 1000 lines and at most 200000 bytes.

| File | Lines | Bytes | sha256 | Git |
|---|---|---|---|---|
| `cases.jsonl` | 380 | 388985 | `11dc21f05d351653ac9179ca99fdd4596de13d661a6f01532e46e1825bc827cd` | stays out (too many bytes) |
| `prs.jsonl` | 598 | 296595 | `14cf8ea96648538918e0fc2f315a9c41e9125cd06f67a8fb889939829ffd7acd` | stays out (too many bytes) |
| `raw.sha256` | 5371 | 516894 | `2f70cc1046708b6080c7bee630362b6dcd1781d9eb665a94c336337aa6fef258` | stays out (too many lines and bytes) |
| `reader-cases.sha256` | 343 | 31059 | `b6972d8453bbbe0519f1b99a5b79442a4fc98ab703b6898fc2ceeac3eda6fefa` | may enter git by the size rule |

None of the four is staged; `raw/` is ignored by git. `reader-cases.sha256` is not staged: whether it enters a commit is the coordinator's word.

## Reruns

Round 1 was run again once, on 2026-12-27 from 05:08:35Z to 05:30:59Z, exit code 0, after the collector repair (its own plan and package: `.dev/tasks/done/TASK-WF-issue1673Part03C-20261227-042706/artifacts`). Copy made before it: `/home/coder/.local/state/exp-backups/1673-round1/` (holds `raw/`, `cases.jsonl`, `prs.jsonl`, `raw.sha256` and `reader-cases.sha256` of the first run; made by the coordinator, never written by the worker).

## The first run of round 1

### In plain words

Background: Round 1 of the collection for issue 1673 ran once (2026-12-27, 02:43 to 03:06 UTC, exit code 0). This file counts what it saved. All commands here read local files only; no GitHub read was made.
What each answer does: The coordinator decides how to go on. A plan change with a collector repair, then round 1 again: the 33 claims below become readable; this needs its own plan, task package, fingerprint and freeze. A plain rerun of round 1: by the facts below it would give the same 33 flags, because the reads did not fail. No repair: this task stays not complete and part 4 cannot start.
Risks: The 33 claims are not a random loss. They are exactly the claims whose issue ever had a "blocked by" link, so leaving them out would remove every case with a blocker from the experiment.

**State of this task: not complete.** 33 lines of `cases.jsonl` carry a read flag, none of them is covered by the approval for claims on a pull request, and the coordinator has not decided yet.

### The six counts

Command, run in `/home/coder/workspaces/worktrees/IronClaude/issue-1673` at 03:13 UTC: `uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py check-counts`. Exit code 0. Printed:

```
claim comments: 389
first claims: 380
unreadable: 33
too young: 122
presumed good: 154
to be read: 71
```

The four groups add up to the first claims: 33 + 122 + 154 + 71 = 380.

### The failed reads

Counted from `cases.jsonl` with `/tmp/ic1673/p6/t9-count.py` (a local read). Each cell is the number of lines whose `read_failed` holds that flag.

| Flag | unreadable | too young | presumed good | to be read | All groups |
|---|---|---|---|---|---|
| `issue` | 0 | 0 | 0 | 0 | 0 |
| `timeline` | 33 | 0 | 0 | 0 | 33 |
| `blockers` | 33 | 0 | 0 | 0 | 33 |
| `pr_list` | 0 | 0 | 0 | 0 | 0 |

Lines with a non-empty `read_failed`: 33 of 380. Each of the 33 carries both `timeline` and `blockers`. No line carries a flag outside these four names.

### The claims of the group "unreadable"

All 33 have the same reason, `read_failed` = `timeline`, `blockers`, and all have `is_pull_request` false:

339, 590, 611, 695, 753, 757, 773, 774, 792, 799, 917, 998, 1000, 1001, 1002, 1003, 1004, 1006, 1007, 1009, 1010, 1011, 1041, 1077, 1188, 1402, 1469, 1470, 1471, 1472, 1476, 1479, 1554.

### The approval for claims on a pull request does not apply

`./artifacts/approval-freeze.md` records the coordinator's approval that "a blockers flag on a line whose is_pull_request is true" is counted and listed and needs no rerun. In `cases.jsonl` all 380 lines have `is_pull_request` false, so no flag falls under that approval: 0 claim numbers to list. The same approval says: "Any other flag, and a blockers flag on a line whose is_pull_request is false or empty, follows the rule of Task 9 as written and comes to me." All 33 flags come to the coordinator.

### What the saved files show about the 33 flags

Read locally, no GitHub call:

- The reads did not fail. For each of the 33 claims the three saved end records (`raw/issue-<N>/end.json`, `raw/issue-<N>-timeline/end.json`, `raw/issue-<N>-blockers/end.json`) say `state: complete`, `reason: ok`. All 2328 end records of round 1 under `raw/` say the same.
- The flag is set when the collector reads the saved timeline. Replaying its own function `claim_state` on the 33 saved timelines (`/tmp/ic1673/p6/t9-why.py`) stops 33 times with the same missing field: `blocker`, asked for by `_event` for an event of kind `blocked_by_added` or `blocked_by_removed`. The `blockers` flag follows from the `timeline` flag in the same function (`_case`).
- The cause is a key name. The collector takes the number of the blocking issue from the key `blocking_issue` of the event (`collect.py` lines 388 and 389). The saved timelines hold 57 events of these two kinds (45 added, 12 removed), on exactly these 33 issues. None of the 57 has a key `blocking_issue`. All 57 name the blocking issue under the key `blocked_by`, an object with a whole number in `number` and an object in `repository`.
- So the 33 unreadable claims are exactly the claims whose issue timeline holds a "blocked by" link event, and a rerun of the same collector on the same data would set the same flags.

This is a fault of the collector, not of a read. By the rule of this task the worker reports it and stops; the collector is not changed inside this task.

### The coordinator's decision

Message `msg_bbd2d36dafdc` from the coordinator, read 2026-12-27 03:56 UTC, word for word:

> [coordinator] Issue 1673 part 03: decision on the 33 unreadable claims: REPAIR. The task is still yours. (Coordinator decision: the plan itself says a flag a rerun cannot remove is a collector fault and the way on is a new plan change on my word, then round 1 again. No model call and no reader label exists yet, so no scored result is affected.)
>
> Conditions:
> 1. New plan change: its own entry in plan.md, its own task package, new fingerprint and freeze. Narrow: collect.py reads the blocking issue from `blocked_by` (number and its repository object) on blocked_by_added and blocked_by_removed events, and the made-up replies in test_collect.py take the real shape. A test fails before the change and passes after it. Nothing else changes.
> 2. An event whose shape is neither form stays flagged unreadable; never guess a value.
> 3. Before writing the change, check the same key assumption for the other event types the collector reads, against the saved replies (local only), and say what you checked.
> 4. I am copying raw/, cases.jsonl, prs.jsonl, raw.sha256 and reader-cases.sha256 to /home/coder/.local/state/exp-backups/1673-round1/ now. Do not write under that folder.
> 5. Send me the reviewed plan change for approval. After it is applied and frozen, send me the exact round 1 command line (collection date 2026-12-25); I run it. No GitHub read by you.
> 6. The check sample of 30 is picked again after the new round 1.

So no plain rerun is made. This task stays not complete in this package: the flags are a collector fault, and the way on is the new plan change with its own task package, then round 1 again.

### The pick of the check sample

Command, run at 03:13 UTC: `uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py check-sample`. Exit code 0. Count line:

```
presumed-good claims to read as a check: 30
```

The 30 picked issue numbers, in the order printed:

1267, 438, 900, 997, 881, 1321, 818, 361, 1154, 326, 375, 879, 1384, 393, 949, 922, 1271, 801, 719, 1444, 764, 1446, 1105, 820, 785, 441, 1399, 761, 1443, 770.

No reader case file of these claims was opened and no label was written. After a collector repair and a new round 1 the groups may change, and then this pick is made again.

### The generated files

Sizes read at 03:13 UTC. Rule of section 4 of `plan.md`: a file may enter git with at most 1000 lines and at most 200000 bytes.

| File | Lines | Bytes | sha256 | Git |
|---|---|---|---|---|
| `cases.jsonl` | 380 | 389123 | `58e393eab79087c95df470c0d4bc99b89919762c57cf3759a74db703af0ccc2f` | stays out (too many bytes) |
| `prs.jsonl` | 592 | 291359 | `0663adde1d63ddee9f76068e08f6526ef0239aea8db8b3929276c3b5ae790fab` | stays out (too many bytes) |
| `raw.sha256` | 5199 | 499968 | `74a3c9d732502f4ee356d8baf92f50697d144fea4caf4799503b7462d0194875` | stays out (too many lines and bytes) |
| `reader-cases.sha256` | 380 | 34413 | `d6176e4d7da1a5ab3e92ac6b858cc59c0e8c04bb5cc78f117e3a6c4835c119f5` | may enter git by the size rule |

None of the four is staged. `git status --short --ignored` on the experiment folder shows `raw/` as ignored (`!!`) and the four files as untracked (`??`). `reader-cases.sha256` is not staged either: whether it enters a commit is the coordinator's word.

### Reruns

Round 1 ran once. No rerun was made, so no copy was needed and none exists.
