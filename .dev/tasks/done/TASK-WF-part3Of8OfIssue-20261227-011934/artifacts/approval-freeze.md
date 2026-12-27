# Task 4: the coordinator's approval and the commit that freezes the plan

## In plain words

Background: Before any real data is collected, the coordinator had to approve the changed analysis plan, the changed collector and the plan's new fingerprint, and one commit had to hold them. Both happened on 2026-12-27. This file is the record.
What each answer does: No answer needed.
Risks: The approval message gave three clock times (02:08, 02:09 and 02:12 UTC) that the coordinator later corrected; the right times are 02:04 to 02:05 UTC (see "Correction of the times" at the end of this file). The quotes below keep the message's own words, so they still show the wrong times. The order of events is: message read, then commit at 02:05:57 UTC.

## The approval

Message id: `msg_f86f0deae428`, a status message from the coordinator's terminal `term_c4933f4a-86ed-4d42-aae2-bd9709accf25`, subject "1673 part 03 Task 4: approved, you commit, (c) approved". It answers the worker's message `msg_321f578db876`. Time, in the message's own words: "These are coordinator decisions of 2026-12-27 02:12 UTC, not owner rulings." The worker read it with `orca orchestration check` at about 02:05 UTC by this machine's clock.

The approving sentences, word for word:

> 1. Approved: the amended plan, the collector and the fingerprint. The frozen fingerprint of plan.md is sha256 8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1. I read the change list in full and the diff of collect.py, and I recomputed the three hashes on disk at 02:08 UTC: plan.md 8f28df8c..., collect.py f363a9693dc0..., test_collect.py 18cbb269e9ce..., all equal to your message. From now on plan.md, collect.py and test_collect.py do not change in this part; a needed change is a new plan change on my word.

The word on the commit, word for word:

> 2. The commit: you make it, one commit on ironbelly/issue-1673-p03 with plan.md, collect.py, test_collect.py and the package (.dev/tasks staged), and a message that gives the date 2026-12-27 and the reason of the plan change. Nothing under .claude/, .dev/issues/, .dev/reflect/, .dev/decisions/ or docs/memory/reflect/ goes in. Send me the full commit id. If your guard refuses the commit, send me the exact refusal text and change nothing; I make it. No push.

## The approved fingerprint

| What | sha256 |
|---|---|
| Named in the approval | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` |
| The line in `./artifacts/plan.sha256` | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` |
| `sha256sum` of `.dev/eval-workspaces/exp-claim-preflight/plan.md` at 02:06:24 UTC, after the commit | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` |

The three values are equal. `sha256sum -c` on `./artifacts/plan.sha256` at the repository root, run just before the commit, said `OK`.

## The commit

- Full id: `61270085f03ecd53b2fa25e345103fb23864603f`
- Date: 2026-12-27T02:05:57Z (this machine's clock)
- Made by: the worker of issue 1673, in this session, on the coordinator's word; git author and committer `coder <coder@coder.local>`
- Branch: `ironbelly/issue-1673-p03`. Not pushed.
- Size: 49 files (the three files of the experiment folder and 46 files under `.dev/tasks/`), 2689 lines added, 2 removed.

The dated reason, quoted from its message:

> Plan change of 2026-12-27, made before any real data was collected.
> Reason: the coordinator's order for the task plan of part 03, "Its plan
> comes first and must hold the seeded rule for picking the 30
> presumed-good claims, frozen before any real collection, and a fresh
> count of the comment list (limit 20,000, date 2027-01-15)."

The files as stored in that commit, read locally with `git show 61270085f03ecd53b2fa25e345103fb23864603f:.dev/eval-workspaces/exp-claim-preflight/<file> | sha256sum` (no network):

| File in the commit | sha256 | Compared with | Equal |
|---|---|---|---|
| `plan.md` | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` | the line in `./artifacts/plan.sha256` | yes |
| `collect.py` | `f363a9693dc03870aa3b826a5ab517ac437051b4dd87e012b65d6e234fecedfb` | the "after" value of `collect.py` in `./artifacts/change-list.md` | yes |
| `test_collect.py` | `18cbb269e9ce5ddf97e4d107d49ffa3a2bcc736958d5e0ad9860567cf4e608b7` | the "after" value of `test_collect.py` in `./artifacts/change-list.md` | yes |

## The decision on claims that sit on a pull request

Word for word from the same message (`msg_f86f0deae428`):

> 3. Claims that sit on a pull request: (a) is done and the risk is confirmed, so (c) is approved. I ran your read myself at 02:09 UTC, exactly as you wrote it, for number 1952. GitHub answered: data.repository.issue is null, with one error of type NOT_FOUND, "Could not resolve to an Issue with the number of 1952." So the blockers read fails on every run for a number that is a pull request. Approval for claims on a pull request: Task 9 counts and lists a blockers flag on a line whose is_pull_request is true, with its claim numbers; such a flag needs no rerun decision and does not leave Task 9 incomplete. Any other flag, and a blockers flag on a line whose is_pull_request is false or empty, follows the rule of Task 9 as written and comes to me. The collector is not changed for this.

The read was run by the coordinator, not by the worker.

## The record of Task 3 in progress.md

Read, not written: line 8 of `./progress.md` is the executor's record `T3: complete verdict=compliant ...`, and its evidence starts with `T3.AC1@./artifacts/plan.sha256:1`. The record names the fingerprint file. The worker wrote no line into `./progress.md` by hand.

## The raw folder

`.dev/eval-workspaces/exp-claim-preflight/raw/` does not exist (`ls` says "No such file or directory", checked at 02:06 UTC after the commit). No file of real claim data exists.

## What comes after

From the same message: "After the commit: send me the exact command lines of Task 6 once more with the commit id. Every GitHub read of Tasks 6, 7, 8 and 10 is mine, and nothing after Task 4 starts before the commit exists." This file itself is not in the commit above; it enters a later commit.

## Correction of the times

Added on 2026-12-27 at 02:16 UTC, after Task 4 was recorded, on the coordinator's order in message `msg_48bcbbaecd82` (subject "1673 part 03: time correction to the approval"). The correction, word for word:

> My approval message gave three clock times that I had not read from the clock. The right times, read from the machine clock: the decisions are of 2026-12-27 02:05 UTC, and the hash recomputation and my run of the read for number 1952 were between 02:04 and 02:05 UTC. Nothing else in that message changes. Use these times in ./artifacts/approval-freeze.md, and quote this correction with it.

The times to use:

| What | Time in the approval message (wrong) | Right time |
|---|---|---|
| The coordinator's decisions | 2026-12-27 02:12 UTC | 2026-12-27 02:05 UTC |
| The coordinator's recomputation of the three hashes | 02:08 UTC | between 02:04 and 02:05 UTC |
| The coordinator's read for number 1952 | 02:09 UTC | between 02:04 and 02:05 UTC |

With the right times there is no clock difference to explain: the decisions (02:05 UTC) come before the commit (02:05:57 UTC). In a later message (`msg_0e229a69a058`) the coordinator wrote: "Use this machine's clock. Your commit time 02:05:57Z stands." and, on the commit: "checked by me. Parent e6395fc463 (integration), 49 files (plan.md, collect.py, test_collect.py of the experiment folder and 46 under .dev/tasks), 0 forbidden paths, plan.md and collect.py as stored have the approved hashes 8f28df8c... and f363a969...."
