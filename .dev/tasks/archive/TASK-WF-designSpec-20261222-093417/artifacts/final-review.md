review: final, outside the 4-review cap

## Step 1: evidence block

Self-check: I grepped each quoted AFTER line in the candidate and each quoted BEFORE line in the baseline. Every one was found exactly once, so the roles are not swapped.

BEFORE (baseline), < lines:
```
< slug: TASK-WF-designSpec-20261222-093052
< - `layout_problems` returns an empty list for an in-memory create-shaped body and for an in-memory core-shaped body that follows the layout contract, and every message above is produced by a body that breaks exactly that rule.
< In `tests/skills/test_issue_template_consistency.py` add T-mut, eight items, ... add an extra heading after Priority (the closing-set message); add an old bold `**Priority.**` line ... (rest of the Task 3 paragraph identical to AFTER)
< - The measured total of changed lines is recorded; if it exceeds 300, the notes say so and name the two-pull-request split for the owner to decide.
```

AFTER (candidate), > lines:
```
> slug: TASK-WF-designSpec-20261222-093417
> - `layout_problems` returns an empty list for an in-memory create-shaped body and for an in-memory core-shaped body that follows the layout contract, and every message above is produced by a body that breaks exactly that rule; the T-mut items of Task 3 show all of them except `Priority value line lacks the level phrase`, which is shown once by an in-memory call on a body without its Priority value line, outside the 28 items (F5).
> In `tests/skills/test_issue_template_consistency.py` add T-mut, eight items, ... add an extra `##` heading after Priority (the closing-set message; F4); add an old bold `**Priority.**` line ... (rest identical to BEFORE)
> - The measured total of changed lines (`git diff --shortstat origin/integration` plus the line count of every untracked file among the ten scope files; F6) is recorded; if it exceeds 300, the notes say so and name the two-pull-request split for the owner to decide.
```

## What I covered

I read the full candidate, the full spec (`source.md`), and the reader's `_classify`, `_starts_section` and `_SECTION_EQUALS` in `issue_criteria.py`. I checked the three changed hunks against the rest of the plan and the spec. I did not read the fix-map artifacts, because the brief makes them context only.

- Task 1 acceptance bullet: the seven messages are covered by the eight T-mut items except the phrase message, and the new text says exactly that; the "outside the 28 items" wording agrees with 8 + 1 + 8 + 2 + 8 + 1 = 28 in Task 3, the 19 in Task 2, and the spec's section 4 inventory; a wrong-case `## Acceptance criteria` still counts as a criteria source (`_starts_section` tests `norm.startswith("acceptance")`).
- Task 3 mutation text: still exactly eight mutations in the order of spec section 10; the only edit is the added `##` and the F4 tag; the stop rule stays at 28 collected, 5 failed and 23 passed, as spec section 8 step 1 says.
- Task 13 size bullet: now agrees with the Task 3 size line.
- No contradiction between the three hunks and the spec, the 28/5/23 counts, the Task 3 stop rule, or the eight T-mut items.

## Findings

No blocking finding. All of the following are Medium or minor, so they go under follow-up candidates.

## Follow-up candidates (non-blocking)

1. Medium, changed. The one-off phrase check in the Task 1 acceptance bullet has no home: it is "an in-memory call" outside the 28 items, with no named test, file or artifact that records it, so the phrase rule has no standing coverage and two implementers could record it differently.
2. Medium, changed. The Task 1 acceptance bullet points forward to Task 3: "the T-mut items of Task 3 show all of them" cannot be checked when Task 1 finishes. The baseline already had this forward dependence.
3. Medium, unchanged. `git diff --shortstat origin/integration` has no path filter: staged `.dev/tasks` files, or a branch behind `origin/integration`, can inflate the total past 300. Limiting the command to the ten scope files would fix both.
4. Medium, unchanged. The Constraints say the new test "is committed red before any template edit", but nothing in Task 3 says to commit it, and Task 13's F3 note says "while nothing is committed".
5. Medium, unchanged. The T6 wording differs between tasks: Task 3 says the code span form of every name; Task 9 and the spec say a `## <name>` code span.
6. Note (form only). The review tags F4, F5 and F6 now sit inside the plan text.

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "which is shown once by an in-memory call on a body without its Priority value line, outside the 28 items (F5)", "refs": ["Task 1", "Task 3"], "claim": "The phrase-rule check is a one-off call with no named test, file or artifact, so the rule has no standing coverage and implementers may record it differently.", "origin": "changed"}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the T-mut items of Task 3 show all of them except `Priority value line lacks the level phrase`", "refs": ["Task 1", "Task 3"], "claim": "A Task 1 acceptance bullet can only be verified after Task 3, so Task 1 cannot be confirmed done when it ends.", "origin": "changed"}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`git diff --shortstat origin/integration` plus the line count of every untracked file among the ten scope files; F6", "refs": ["Task 13", "Task 3"], "claim": "The unfiltered diff stat can include staged .dev files or base drift and report a total over 300 that the ten scope files do not reach.", "origin": "unchanged"}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "The new test is committed red before any template edit and stays red until Tasks 5 to 9 land", "anchor2": "the three-dot form compares commits only and is empty while nothing is committed", "refs": ["Constraints", "Task 13"], "claim": "The Constraints say the test is committed early while Task 13 assumes nothing is committed, and no task says to commit, so the intended state is ambiguous.", "origin": "unchanged"}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the text from that heading to the end of the file must contain the code span form of every name", "anchor2": "all six names (`Acceptance Criteria`, `Priority`, `Fix approach`, `Test plan`, `Who it is for`, `Pick-up note`) appear as `## <name>` code spans", "refs": ["Task 3", "Task 9"], "claim": "Task 3 says code span form of each name while Task 9 requires a `## <name>` code span, so a looser T6 could pass a doc the spec would reject.", "origin": "unchanged"}
```
