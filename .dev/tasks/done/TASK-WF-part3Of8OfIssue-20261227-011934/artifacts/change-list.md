# Change list: the frozen plan and the collector, before the first real collection

## In plain words

Background: Issue 1673 tests a read-only script that says whether an issue is worth starting. Its analysis plan (`plan.md`) is frozen by a fingerprint. Before any real data is collected, the plan now says how the 30 "presumed good" claims that are read as a check are picked, and the collector has one new command, `check-sample`, that does the picking. Nothing was collected, no model was called, nothing was written to GitHub.
What each answer does: Approve: the new fingerprint becomes the frozen one, and after your word the three changed files and this task package go into one commit; the collection tasks can then start. Reject: nothing is committed, the plan and the collector stay as they are in the working folder, and I change what you name and send a new list.
Risks: The pick rests on the shuffle of this Python's `random` module (a comment in `collect.py` says so); a later Python that changed that shuffle would give another order, so the pick should be printed once and saved when the cases exist. A claim that sits on a pull request may be read wrongly by the blockers query; that question is in the message that carries this list and is not verified.

## The order this change answers

The coordinator's order, word for word from `./source.md`:

"Its plan comes first and must hold the seeded rule for picking the 30 presumed-good claims, frozen before any real collection, and a fresh count of the comment list (limit 20,000, date 2027-01-15)."

The first half is done by this change. The fresh count of the comment list is a GitHub read; it is Task 6 and has not run.

## Fingerprints of plan.md

| | sha256 | Where it is kept |
|---|---|---|
| Before this change | `4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164` | `.dev/tasks/done/TASK-WF-amendTheFrozenPl-20261226-223033/artifacts/plan.sha256` |
| After this change | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` | `./artifacts/plan.sha256` of this package |

The check of the new fingerprint (failing on a copy with one character changed, passing on the plan) is in `./artifacts/t3-checks.md`.

## The three changed places of plan.md

File: `.dev/eval-workspaces/exp-claim-preflight/plan.md`. The full diff is in `./artifacts/t2-plan.diff.md`. Four lines added, two removed.

### 1. Status of this plan, first paragraph (line 15)

Old wording:

> The current fingerprint of this plan is the single line of `artifacts/plan.sha256` in the task package `TASK-WF-amendTheFrozenPl-20261226-223033` under `.dev/tasks/`, the package that made the latest change to this plan (the entry of 2026-12-26 below). The last task record of that package's `progress.md` cites that file. The plan was first written from the task package `TASK-WF-subIssue1855Part-20261225-155530`, and that package's `artifacts/plan.sha256` keeps the earlier fingerprint.

New wording:

> The current fingerprint of this plan is the single line of `artifacts/plan.sha256` in the task package `TASK-WF-part3Of8OfIssue-20261227-011934` under `.dev/tasks/`, the package that made the latest change to this plan (the entry of 2026-12-27 below). The record of Task 3 in that package's `progress.md` cites that file. The task package `TASK-WF-amendTheFrozenPl-20261226-223033` keeps the fingerprint before this change in its `artifacts/plan.sha256`. The plan was first written from the task package `TASK-WF-subIssue1855Part-20261225-155530`, and that package's `artifacts/plan.sha256` keeps the fingerprint from before the 2026-12-26 change.

The rest of the paragraph is unchanged.

### 2. Plan changes, one new entry (lines 43 and 44)

Old wording: no entry for 2026-12-27.

New wording:

> - 2026-12-27, one change, made before any real data was collected. Reason: the coordinator's order for the task plan of part 03 (the first real collection), in these words: "Its plan comes first and must hold the seeded rule for picking the 30 presumed-good claims, frozen before any real collection, and a fresh count of the comment list (limit 20,000, date 2027-01-15)." The fingerprint before this change was sha256 `4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164`; the fingerprint file named in the first paragraph of this section holds the hash of this changed text. No pass number and no pass line changed. `collect.py` changed by one added command, `check-sample`, which reads no GitHub data. The one part:
>   1. Part 2.6, the paragraph on presumed-good claims: it now gives the rule for picking the 30 claims and names the collector command that carries it out. Reason: the check of 30 claims had no rule and no program that picks them.

### 3. Part 2.6, the paragraph that starts "To save labelling" (line 148)

Old wording (one sentence):

> The collector has no command that picks these 30 claims; its `draw` command stops with an error when a presumed-good claim carries a wasted label while any claim is still unread.

New wording (in its place):

> The 30 claims are picked by the collector's command `check-sample` from the saved seed (section 4, 1673). The candidates (every claim of the groups "presumed good" and "to be read") are sorted by T and then by issue number, and the seed sets their random order, which is the same order the draw uses. The first 30 presumed-good claims in that order are the check; with 30 or fewer presumed-good claims all are read. The pick uses no label and nothing that happened after the collection. The collector's `draw` command stops with an error when a presumed-good claim carries a wasted label while any claim is still unread.

The sentences before and after it in that paragraph are unchanged.

## The added command of collect.py

File: `.dev/eval-workspaces/exp-claim-preflight/collect.py` (30 lines added, none removed).

- Command: `check-sample`, with `--seed` (default 1673) and the same folder options as the other commands. It reads `cases.jsonl` in the `--out` folder, prints `presumed-good claims to read as a check: <count>` and then one issue number per line. It writes no file, reads no GitHub data and calls no model. It stops with an error when there is no `cases.jsonl`.
- New constant `CHECK_SAMPLE_CLAIMS = 30`, new functions `check_sample_of(cases, seed)` and `check_sample(seed, out)`. The order comes from the existing function `seeded_order`, which the `draw` command also uses; that function was not changed.

Its tests, in `.dev/eval-workspaces/exp-claim-preflight/test_collect.py` (80 lines added, none removed):

- `test_check_sample_takes_the_first_30_presumed_good_claims_of_the_seeded_order`
- `test_check_sample_ignores_the_line_order_and_follows_the_seed`
- `test_check_sample_command_prints_the_count_and_the_numbers`
- `test_check_sample_command_stops_when_there_is_no_cases_file`

The four tests failed before the command existed (`./artifacts/t1-test-1.md`: 4 failed) and the whole file passes now (`./artifacts/t3-test-1.md`: 347 passed).

## sha256 of the two program files

The "before" values are those recorded in `./artifacts/t1-test.md` before the first edit of Task 1. The "after" values equal the files as they are now (`./artifacts/t3-checks.md`, last section).

| File | Before Task 1 | After Task 1 |
|---|---|---|
| `collect.py` | `82b078e462904077efa8e3041465b3a4d073d7f8c80399398cf3f8f664afc1b4` | `f363a9693dc03870aa3b826a5ab517ac437051b4dd87e012b65d6e234fecedfb` |
| `test_collect.py` | `ac7412685a2f5e62f2402c6bba6afab3e51053fb8e58fd7008f077da798ce104` | `18cbb269e9ce5ddf97e4d107d49ffa3a2bcc736958d5e0ad9860567cf4e608b7` |

## What was left out

- The fresh count of the comment list (limit 20,000, date 2027-01-15): a GitHub read, Task 6, not run. The figure of 8,503 comments in `plan.md` is unchanged.
- No real collection, no draw, no label, no model call, no GitHub read or write, no commit.
- The pick is not saved to a file: `check-sample` only prints it.
- The sentence of the 2026-12-26 entry "No rule for picking the 30 claims was added." stays as written; it is the record of that earlier change.
- `ruff format --check` would reformat `collect.py` and `test_collect.py`; that was already so at the last commit and was not touched. `ruff check` passes.
- Nothing under `src/` or `.claude/` changed.
