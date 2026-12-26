review: 3 of 4

## In plain words

Background: this is the third review of the joined plan for parts 05 and 06 of issue 1674 (the finding follow-ups experiment). It checks the repair of the six blocking findings of the second review.
What each answer does: No answer needed. The review loop repairs the one new blocking finding and runs its last review.
Risks: all six old problems are fixed, but the repaired copy of the plan was placed without the file that describes the saved session records, which Task 1 is built from.

## Step 1: evidence

This is the coordinator's `diff -w` output (`.dev/reflect/rereview-planSource0506-20261226194300/diff-w.txt`), with long lines shortened. The number in each line is the file line.

```
BEFORE (baseline)
< 6:   slug: TASK-WF-planSource0506-20261226-182451
< 28:  ...has nothing to apply to in this plan. Tasks 2, 5 and 8 each hold the check of their own file....
< 84:  ...or when no part of the path `out_dir` is named `local`.
< 98:  ...for an `out_dir` with no part named `local`; in both cases no file is written.
< 132: ...and the sentence of the second part in the second part....
< 168: ...Every value is turned into text and stripped; `real`...
< 171: ...from the one entry of `reply["checks"]`: `check_answer` in lower case...
< 179: ...gives an empty `check_quote`. The list of rating rows passed to the test is equal before and after the call.
< 221: ...is counted by `incomplete` alone.
< 223: ...A finding with no answer row or with `final_answer` `unanswered` is unanswered...
< 234: ...a kept finding with no answer row counts as unanswered.
< 256: ...can be lower than the filed count.
< 258: ...(the `kept` ids of `cases`, as in `score.incomplete`), the answers per `final_answer`...
< 267: ...the age groups and the not assessed findings of the made-up `cases` are printed.

AFTER (candidate)
> 6:   slug: TASK-WF-planSource0506-20261226-193908
> 28:  ...so part 07 must pass a folder below that one (review 2, Q1)....
> 84:  ...or when no part of `os.path.normpath(out_dir)` is named `local` (review 2, Q1).
> 98:  ...and for the `out_dir` `x/local/../out` (review 2, Q1); in every case no file is written.
> 126: - Sentence of the second part (review 2, Q3): Answer `no` only when the code shows that what the concern describes cannot happen (through the trigger, when one is given), `yes` when it can, and `cannot tell` otherwise.
> 133: ...and the two sentences of the second part in the second part (review 2, Q3)....
> 169: ...(a JSON `null` or `false`, and a missing key, give empty text) (review 2, Q4)...
> 172: ...Every value of the entry is turned into text the same way, and a missing key is empty text (review 2, Q4)....
> 180: ...and a reason of spaces, or of `null`, gives an empty `check_reason`; a `null` `path` gives an empty `check_quote` and raises nothing (review 2, Q4)....
> 222: ...and so is a row whose `answer` is `unanswered` and that the serious rule raised to `needs a decision`...
> 224: ...A finding with no answer row or with `answer` `unanswered` (review 2, Q2) is unanswered...
> 235: ...a row with `answer` `unanswered` and `final_answer` `needs a decision` counts as unanswered (review 2, Q2).
> 257: ...the share of answer rows of the scored stages whose `final_answer` is `needs a decision`, with both numbers...
> 259: ...with the sentence that findings per package are the kept findings of the cases file, answered or not (review 2, Q5)...
> 268: ...answered or not, is printed (review 2, Q5). The share of `needs a decision` rows is printed with its numerator and denominator...
```

## The six earlier blocking findings

All six are **resolved**.

- **Q1 (reply folder guard let `x/local/../out` through): resolved.** Line 84 now checks the tidied path, line 98 tests that exact folder, and line 28 states that the guard goes by folder name.
- **Q2 (a serious finding with no answer dropped out of the "incomplete" count): resolved.** Line 224 counts by `answer`, line 235 tests it, and line 222 explains why the baseline count differs. This matches the existing code, where only the serious rule can turn an unanswered row into `needs a decision` (`drafts.py:53-55`, `answer.py:193-213`).
- **Q3 (the check prompt never said what `yes` and `no` answer): resolved.** Line 126 gives the sentence and line 133 tests it. It uses none of the words that line 135 forbids.
- **Q4 (a blank or `null` reason could clear a serious mark): resolved.** Lines 169 and 172 make these empty text, and line 180 tests spaces, `null` reason and `null` path.
- **Q5 (the result did not say what "findings per package" means): resolved.** Line 259 orders the sentence and line 268 checks it.
- **Q6 (the share of answers sent for a decision was not printed): resolved.** Line 257 orders the share and the second number, and line 268 checks both, including the case with no answer rows.

## New findings

### Blocking

**F1. Blocking (Missing), origin=unchanged: the placed package does not hold the session record file that the plan points to.**
- Line 35 says "the layout of a session record is the one recorded in `./artifacts/codegraph-grounding.md`, read from the two real records named there". Line 44 cites the same file.
- The changed line this depends on is line 6, `slug: TASK-WF-planSource0506-20261226-193908`. The repair moved the plan into a new package folder, so `./artifacts/` now means that folder.
- That folder holds only `old-plan.md`, `plan.diff`, `prior-findings.md` and `revision-log.md`. The file exists only in the two archived packages. The script that places a repaired package writes those four files and does not copy this one (`remediate.py`, function `place`, lines 1181-1194).
- **Affected action:** Task 1 (reading a saved session record). Its bullets do not say where the message id, the token block and the content list sit in a line. The missing file does (under `message`). The made-up test records would pin a guess, and they can pass while the reader fails on real records.
- The order requires that "The plan names the record it read" (`source.md` line 44). The candidate names no record; the names are only in the missing file.
- Test sentence: an implementer who follows the text as written finds no file at that path and builds the record reader without the layout and record names it is said to come from. That is wrong because the order requires the layout to come from a real saved record that the plan names.
- **Fix:** on lines 35 and 44, use `.dev/tasks/archive/TASK-WF-planSource0506-20261226-182451/artifacts/codegraph-grounding.md`. Copying the file into this package would be lost at the next repair, which makes another new folder.

## Follow-up candidates

**F2. Medium, origin=unchanged: the test evidence command still names the old package.**
- Line 49 passes `--owner TASK-WF-planSource0506-20261226-182451`. It depends on the changed line 6, whose id ends in `193908`.
- The owner name picks the folder where the raw test output is kept (`.dev/evidence/<owner>/`), so it would be filed under an archived package. No acceptance check fails and nothing is lost.
- **Fix:** write the owner as "the id in the `slug` line above", so another new package does not make it stale again.
- The repair agent's log (`artifacts/revision-log.md`, line 34) noticed this and left it.

Notes: none.

## What I covered

- **Read:** the supplied diff, the candidate, the second review report, `source.md`, both work orders, requirements lines 100-139 and 270-459, `answer.py`, `drafts.py`, the experiment's `.gitignore`, the package placing code, the evidence capture code and the archived session record file.
- **Not done:** no commands, tests or codegraph. I did not reopen `schema.py`, `issues.py`, `notes.py` or `prompts/answer.md`. I did not read the baseline in full. I did not recheck the 14 Medium findings of the second review.
- **Self-check:** I searched for the quoted clauses (by their key words) in the candidate for the AFTER lines and in the baseline for the BEFORE lines. All were found on the expected side.

verdict: FAIL

## Findings block

```findings-v1
{"prior": "Q1", "status": "resolved"}
{"prior": "Q2", "status": "resolved"}
{"prior": "Q3", "status": "resolved"}
{"prior": "Q4", "status": "resolved"}
{"prior": "Q5", "status": "resolved"}
{"prior": "Q6", "status": "resolved"}
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "the layout of a session record is the one recorded in `./artifacts/codegraph-grounding.md`", "anchor2": "slug: TASK-WF-planSource0506-20261226-193908", "refs": [".dev/tasks/to-do/TASK-WF-planSource0506-20261226-193908/source.md:44", ".dev/tasks/archive/TASK-WF-planSource0506-20261226-182451/artifacts/codegraph-grounding.md:42-51"], "claim": "The new package lacks the file that holds the session record layout and the names of the records read, so Task 1 would be built and tested on a guessed layout, and the plan no longer names the record it read as the order requires."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-planSource0506-20261226-182451 -- <the test command>", "anchor2": "slug: TASK-WF-planSource0506-20261226-193908", "refs": [".dev/tasks/to-do/TASK-WF-planSource0506-20261226-193908/artifacts/revision-log.md:34"], "claim": "The evidence command still names the archived package as owner, so raw test output would be filed under the wrong package name."}
```
