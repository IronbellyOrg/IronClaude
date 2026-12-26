```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.84
coverage_degraded: parsed-sparse
citation_budget_policy: full_reread
citations_total: 33
citations_revalidated: 33
citations_dropped: 1
citations_inferred: 0
evidence_validator_ran: true
finding_counts: {blocking: 3, label_high: 0, medium: 0, note: 7}
```

## In plain words

Background: this is the review of the task plan that amends the frozen analysis plan of the claim pre-check experiment (issue 1673) and freezes it again. The task plan tells an implementer which sentences of the analysis plan to change so that it says what the merged collector program does. One reviewer read the task plan against the request and against the code, and every line reference below was read again.
What each answer does: No answer needed. The verdict is FAIL with three blocking findings; the task plan is repaired on a copy and reviewed again before approval is asked.
Risks: if the task plan ran as it is, the newly frozen analysis plan would hold three wrong statements: that only titles and bodies (not comments) are shown as they read when collected, that a never-edited text always carries its creation time, and that there are 8,503 claim comments.

Short names: PLAN = `.dev/tasks/to-do/TASK-WF-amendTheFrozenPl-20261226-222300/TASK-WF-amendTheFrozenPl-20261226-222300.md` (the task plan under review). SRC = `.dev/tasks/to-do/TASK-WF-amendTheFrozenPl-20261226-222300/source.md` (the request, one line). FROZEN = `.dev/eval-workspaces/exp-claim-preflight/plan.md` (the analysis plan to amend). CODE = `.dev/eval-workspaces/exp-claim-preflight/collect.py`. TESTS = `.dev/eval-workspaces/exp-claim-preflight/test_collect.py`. T = the moment an issue was claimed. Cutoff = the end of the collection date 2026-12-25. A reference such as CODE:838 means line 838 of that file.

Verdict: **FAIL**. Finding counts: 3 blocking, 0 labelled high, 0 medium, 7 notes. Tier 1 only (`--depth quick` pins the tier; the request carries no labelled requirement ids, so `coverage_degraded: parsed-sparse` is set and overridden by the pin).

## Inferred requirements (Pass 2)

The request is one line without labelled ids. The reviewer's card (`t1-card.md` in this folder) lists 33 inferred requirements, R1 to R33, each with its quote from SRC:1 or from the coordinator's conditions at PLAN:20 and PLAN:21. Union coverage: 32 of 33. Parsed coverage: not defined.

Not fully covered: R6, "P1 text edited after the cutoff is shown as it reads when collected" (SRC:1). Task 1 covers titles and bodies but not comment words (finding F1).

## Deviations

| Id | Grade | Task | Finding | Evidence | Correction |
|---|---|---|---|---|---|
| F1 | Blocking (Decision) | Task 1 | The sentence on text edited after the cutoff names only the title and body. Comment words are also shown as they read when collected, and the label rules rest on comments. | CODE:1102-1113 (`_timeline_block` quotes the saved comment body); CODE:1166-1174 (`_pull_block` sends pull request comments through it) | Write: the title and body of an issue or of a pull request, and the words of every comment, are shown as they read when collected. Add `_timeline_block` to the functions to confirm. |
| F2 | Blocking (Decision) | Task 2 | "a text that was never edited carries the creation time" is false when the title was renamed: the value is then the rename time. | CODE:838-840 | Write: a title and body that were never changed carry the creation time. |
| F3 | Blocking (Decision) | Task 8 | "the list of claim comments held 8,503 comments": the list is every issue and pull request comment of the repository last updated since 2026-11-04 (the `since` filter of the request goes by the last update, not by the creation); the claims are picked from it afterwards. | CODE:1746-1750; CODE:1755; FROZEN:37 (definition of "claim comment") | Write: the comment list that round 1 reads (every issue and pull request comment last updated since 2026-11-04, from which the claim comments are picked) held 8,503 comments. |
| F4 | Note | Task 1 | `draw` is said to run over lines 2174 to 2209; it ends at line 2222. The statement about its stop is true. | CODE:2174; CODE:2188-2192 | "lines 2174 to 2222". |
| F5 | Note | Task 4 | "never changes the repository" is broader than the code: `round1` writes files in the experiment folder. | CODE:1884-1895 | "It never fetches, and its two git calls only read". |
| F6 | Note | Task 8 | "reads at most 20,000": a list counts as ended only when a page holds fewer than 100 items, so a full page 200 is incomplete. The date 2027-01-15 is not affected. | CODE:192; CODE:265-266 | "can read fewer than 20,000". |
| F7 | Note | Constraints | "Each of Tasks 3 to 7 changes its own lines only": Tasks 1 and 3 share the `files_state` row, Tasks 6 and 7 the Block 4 bullet. | FROZEN:317; FROZEN:335 | "changes its own sentence only". |
| F8 | Note | Task 2 | `open_pr_list` is set in `_case`, not in `derive`. | CODE:1450; CODE:1661-1662 | "Confirm the two keys in `_case` and `derive`". |
| F9 | Note | Task 8 | The status paragraph's sentence on `progress.md` must still point at the new package, and the change entry does not name the coordinator's relaying message. | FROZEN:15; SRC:1 | Keep the `progress.md` sentence directly after the new package's name; add the message id `msg_102457061986`. |
| F10 | Note | Task 9 | "the record of this task in `progress.md` names `artifacts/plan.sha256`" can only be read after the task is judged. | PLAN (Task 9, last criterion) | "Task 9's evidence cites `./artifacts/plan.sha256`, so its `progress.md` line names it". |

Checked with no finding: the line numbers and quoted wording for FROZEN lines 15, 114, 115, 130, 149, 200, 315, 317, 328, 335, 337, 382 and 397; no instructed edit touches a line that `plan_texts` copies (CODE:987-1018), section 6 or "Rules for line 5"; the date 2027-01-15 (8,503 + 20 x 570 = 19,903); no checkbox or numbered line in PLAN.

## How the review ran

One Tier 1 reviewer (a requirements analyst on the sonnet alias) wrote `t1-card.md`. A blind calibrator graded the card. The evidence validator read every cited line again. No second reviewer and no debate ran, because the depth is quick.

## Dropped citations (evidence check)

The evidence validator read 33 citations again: 19 in the Deviations table and 14 in the "Checked with no finding" sentence. One was dropped, so the status of this report is `partial`.

| Finding | Dropped citation | Why | Effect |
|---|---|---|---|
| F2 | TESTS:937-947 | Line 937 belongs to the previous test, and the check that a never-edited text gets the rename time is on line 948, outside the range. | None on the finding: CODE:838-840 supports it alone. |

The three blocking findings are supported: F1 by CODE:1102-1113 and CODE:1166-1174, F2 by CODE:838-840, F3 by CODE:1746-1750, CODE:1755 and FROZEN:37.

Weak but kept (true statements whose cited lines show only part): F4 (no cited line shows the end at line 2222), F6 (the 100 a page is on CODE:37 and the 200 pages on CODE:40), F10 (no line shows when the ledger line is written), F3 (the start date's value is on CODE:31).

Added after the check: the validator asked whether the `since` filter goes by creation or by last update. GitHub's documentation of "List issue comments for a repository" (https://docs.github.com/en/rest/issues/comments) says "Only show results that were last updated after the given time", and CODE:1748 passes `since`. The correction of F3 was reworded to "last updated since 2026-11-04" for that reason.

## Inferred-claim audit

No claim is tagged inferred. The 2027-01-15 date rests on a growth of about 570 comments a day, measured from two counts 14 hours apart.

## Recommendations

- Repair F1, F2 and F3 in the task plan (file PLAN, Tasks 1, 2 and 8); check: the repaired sentences match CODE:1102-1113, CODE:838-840 and CODE:1746-1755.
- F4 to F10 are notes and are not repaired by the review loop.

## Reviser brief

Blocking finding ids: F1, F2, F3.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "the title and body of an issue or of a pull request are shown as they read when they are collected", "refs": ["R6", "Task 1"], "claim": "The frozen plan would still not say that comment words are shown as they read when collected, although the code does that and the label rules rest on comments."}
{"id": "F2", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "a text that was never edited carries the creation time", "anchor2": "which is the later of the last edit of the text and the last title change", "refs": ["R5", "Task 2"], "claim": "A never-edited text whose title was renamed carries the rename time, so the instructed sentence is false and Task 2's own check cannot pass."}
{"id": "F3", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "the list of claim comments held 8,503 comments", "refs": ["R32", "Task 8"], "claim": "The frozen record would say there are 8,503 claim comments, while 8,503 is the count of every issue and pull request comment last updated since 2026-11-04."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "its lines 2174 to 2209", "refs": ["Task 1"], "claim": "The function ends at line 2222; the statement about it is true."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "It never fetches and never changes the repository", "refs": ["Task 4"], "claim": "The wording is broader than the code, which writes files in the experiment folder."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the collector reads at most 20,000", "refs": ["Task 8"], "claim": "A full last page counts as incomplete, so the real ceiling is 19,999; the date is unaffected."}
{"id": "F7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Each of Tasks 3 to 7 changes its own lines only", "refs": ["Constraints"], "claim": "Two pairs of tasks share a line of the frozen plan, in different sentences."}
{"id": "F8", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Confirm it in `derive`.", "refs": ["Task 2"], "claim": "The round 1 value is set in another function than the one named."}
{"id": "F9", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "First paragraph (line 15): the current fingerprint is", "refs": ["Task 8"], "claim": "The following sentence on the ledger must still point at the new package, and the relaying message id is not named."}
{"id": "F10", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the record of this task in `progress.md` names `artifacts/plan.sha256`", "refs": ["Task 9"], "claim": "The ledger line is written after the task is judged, so the criterion cannot be read at review time."}
```
