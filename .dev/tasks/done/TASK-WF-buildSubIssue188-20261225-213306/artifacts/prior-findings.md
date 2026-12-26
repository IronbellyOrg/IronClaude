review: 3 of 4

## In plain words

Background: this is the third review of the plan for sub-issue 1887 (part 2 of 8 of the issue 1670 experiment: counters for added lines and earlier fixes). The previous review found one blocking fault: the plan dropped findings from the third attempt's fix list because of "resolved" lines written after that moment.
What each answer does: No answer needed. The fault is fixed and the verdict is PASS with one note.
Risks: the plan's five other Medium findings from the previous review were not rechecked and still await their own repair pass.

| Status | Result |
|---|---|
| DONE | Rechecked the one blocking fault (resolved) and reviewed the five changed lines. |
| NEXT | None for this review. |

Plan reviewed: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-212851/TASK-WF-buildSubIssue188-20261225-212851.md`

## Step 1: evidence block

The changed lines are copied from the coordinator's `diff -w` output. I checked the AFTER lines against the revised plan and the BEFORE lines against the earlier plan at lines 6, 104, 106, 120 and 172.

**BEFORE (baseline)**

```text
< slug: TASK-WF-buildSubIssue188-20261225-203536
< `next_fix(review: Path, repairs: list[Path], family: bool = True)` (an addition, named in the plan approval) returns the set of places that the next round of fixes names, or the word `"unknown"`. `review` is the review file whose open blocking findings are about to be sent; `repairs` are the repair files of the same round. A status line in `review` settles a finding by its id, inside this one round only:
< - a blocking finding line in `review` belongs to the next fix unless `review` also holds the status line `<id> resolved` for its id;
< - Tests show `next_fix` for the three shapes of a second round. A failed repair: the repair file holds finding `F3.1` for a place and the review holds `F3.1 open`; the place is in the result. A repair that passed: the review holds the finding line of `F2.1` and the line `F2.1 resolved`; the place is not in the result. Two open findings in one review for two places: both places are in the result. A missing review file gives `"unknown"`.
< - A test shows the repair shapes in the table. A failed repair (`review-1.md` and `repair-2-1.md` name one place, `review-2.md` holds the status line `open` for the repaired finding): same place 2, due 1. A repair that passed (the same files, but `review-2.md` holds the finding line and its `resolved` line and no other blocking finding): same place 2, due 0.
```

**AFTER (candidate)**

```text
> slug: TASK-WF-buildSubIssue188-20261225-212851
> `next_fix(review: Path, repairs: list[Path], family: bool = True)` (an addition, named in the plan approval) returns the set of places that the next round of fixes names, or the word `"unknown"`. `review` is the review file whose open blocking findings are about to be sent; `repairs` are the repair files of the same round. A status line in `review` settles a repair-file finding (M1) by its id, inside this one round only:
> - every blocking finding line in `review` belongs to the next fix, whatever status lines the file holds (finding M1: a `resolved` line may have been appended after the replayed moment);
> - Tests show `next_fix` for the three shapes of a second round. A failed repair: the repair file holds finding `F3.1` for a place and the review holds `F3.1 open`; the place is in the result. A repair that passed: the repair file holds finding `F2.1` and the review holds only the status line `F2.1 resolved`; the place is not in the result. An appended status (finding M1): the review holds the finding line of `F4.1` and then the line `F4.1 resolved`; the place is in the result. Two open findings in one review for two places: both places are in the result. A missing review file gives `"unknown"`.
> - A test shows the repair shapes in the table. A failed repair (`review-1.md` and `repair-2-1.md` name one place, `review-2.md` holds the status line `open` for the repaired finding): same place 2, due 1. A repair that passed (finding M1: the same files, but `review-2.md` holds only the `resolved` status line for the repaired finding and no blocking finding line): same place 2, due 0.
```

## Prior blocking finding

**M1 (the third attempt's fix list used information written later): resolved.**

- **Rule:** plan line 106 now puts every blocking finding line of the second review into the fix list, whatever status lines the file holds. Those later "resolved" lines, which `retry.md` line 165 describes, can no longer remove a finding.
- **Repair that passed:** plan lines 120 and 172 now test the real shape, a status line with no finding line.
- **Appended status:** plan line 120 adds a test where a finding line followed by `resolved` must still count. An implementation that keeps the old rule fails it.
- **Real example:** I traced the rule by hand on the three files in folder `T9` of package `TASK-WF-plan2Source-20261223-014047`.
  - Counting by file only, `decide_arm.py` has two earlier fixes (`review-1.md` and `repair-2-1.md`).
  - `review-2.md` lines 14 to 16 put it in the next fix despite lines 19 to 21, so the due figure is 1. That is the value the previous review said was right.
  - Counting by file and fault family, the due figure stays 0.

## Changed lines and what depends on them

I found no new blocking or Medium fault.

- **Repair-file findings:** line 104 now limits the status-line rule to these. That agrees with line 107, which takes one only when the review marks it `open`.
- **Missing fields:** line 109 returns "unknown" for any line in the fix list that lacks its file or fault family. It applies unchanged to the lines line 106 now includes.
- **Count of earlier fixes:** lines 90 and 116 say status lines add no fix, which still agrees with the change.
- **Folder name:** the new `slug` on line 6 matches the package folder.

## Findings

**F1. Note, origin=changed.** The plan cites the previous review's finding as "M1" at lines 104, 106, 120 and 172 without saying which review it means. In `source.md` line 9, "M1" is a different finding (the table covered only the drawn cases). The rule is written out in full each time, so nothing built or tested changes.

## Follow-up candidates

- F1 above.

## What I covered, and what I did not check

- **Covered:**
  - The five changed lines and the previous blocking fault.
  - The whole revised plan as context, and `source.md`.
  - `retry.md` around line 165 and the review file format in `qa.md`.
  - The three `T9` files.
- **Not checked:** I ran no commands, so the three file hashes, the completeness of the diff and the planned tests are unverified. I also did not recheck the previous review's count of 16 affected rows out of 42, or its five Medium findings.

## Verdict

verdict: PASS (with notes)

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id":"F1","severity":"MINOR","blocking":false,"category":"other","anchor":"settles a repair-file finding (M1) by its id","refs":["source.md:9"],"claim":"The label M1 does not say which review it comes from and collides with a different M1 in source.md; the stated rule and tests are unaffected."}
{"prior":"M1","status":"resolved"}
```
