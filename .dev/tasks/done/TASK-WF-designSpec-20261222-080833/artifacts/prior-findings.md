review: 3 of 4

# Reflect Reviewer: Deviation Findings (re-review 1 of the plan for issue 1454)

**Reviewer persona**: independent re-reviewer, Wave 4R of `/sc:workflow`, read-only
**Candidate**: `/home/coder/workspaces/worktrees/IronClaude/issue-1454/.dev/tasks/to-do/TASK-WF-designSpec-20261222-075325/TASK-WF-designSpec-20261222-075325.md` (sha256 46604b13c5a7dcdea2b417f95ce70d74143198855b713f074045b0e9fa8e7e21)
**Baseline**: `/home/coder/workspaces/worktrees/IronClaude/issue-1454/.dev/tasks/archive/TASK-WF-designSpec-20261222-070259/TASK-WF-designSpec-20261222-070259.md` (sha256 c6d3dd59f337d2c7eb42779fa6e1223026c47247dfc10866741a8a0a41568758)
**Prior report**: `/home/coder/workspaces/worktrees/IronClaude/issue-1454/.dev/reflect/pre-designSpec-20261222070931/REPORT.md` (sha256 03393e20c7e53df4f6c5200fc1bbf6ec60e565a7a564b18b042f8e473272fa70)
**Timestamp**: 2026-12-22
**Total deviations**: 4 Medium, 1 Note, 0 Blocking

## Step 1: evidence block

Source: `/home/coder/workspaces/worktrees/IronClaude/issue-1454/.dev/reflect/pre-designSpec-20261222070931/re-review-1/diff-w.txt`. The front-matter slug line (plan line 6) differs by design and is ignored. The plan has 8 changed hunks. The texts file has 1.

**BEFORE (baseline), plan**

```
< - The grade of the target, from two sources. Line source: the target's findings-v1 line in the card of the review before (`_structured`, lines 1323-1341), its `blocking` flag and its `category`. Row source: the report row that names the id (a line of the review before, outside its findings block, that holds `P` as a whole token, `_whole_token` at line 1192), graded by the first of `Blocking (Safety)`, `Blocking (Decision)`, `Blocking (Missing)`, `Medium:` or `Note:` found on that line. When either source says Safety (the line's category is `safety` or `data-loss`, or the row grade is `Blocking (Safety)`) refuse with `regraded prior P: its target is Safety or data-loss`; this holds even when the other source says otherwise, because the shared prompt lets a reviewer pick any category for a finding graded `Blocking (Safety):` (`document_review_loop_prompts.md:61`).
< - `regraded prior P: the grade of its target is unreadable` when neither source shows a blocking grade ("unknown is not no"). A first-review report in the legacy reflect format has no finding ids and no findings block, so the row lookup finds nothing there and the prior is refused: the rule is reachable only after a report that holds a findings block or rows that name the id.
< - `regraded prior P: its target is not a blocker of the review before` when the line shows `blocking` false and the row does not say `Blocking`.
< - Accept the target when at least one source shows `Blocking (Decision)` or `Blocking (Missing)` (or a blocking line) and neither source says Safety or contradicts it. Use `_structured`, `_kind_in` and `_whole_token` (lines 1323-1350, 1192).
< (plan line 191) ... and the one brief line "Simple plan: yes" or "Simple plan: no" in the re-review brief paragraph, and the same line in the final-review bullet (line 102), written only from `REM complexity`. ...
< (plan line 193) ... `test_remediation_ref_has_simple_plan_brief_line_and_regraded_sentence` (the Repeat links bullet holds the regraded sentence; the re-review brief paragraph holds the "Simple plan:" line) and ...
< - The four new tests pass and fail on the unchanged files (the sentences are absent at lines 99 and 102).
< - `git status --short` lists changes only under `src/`, `plugins/`, `tests/` and `.dev/`; the byte-equality checks of every plugin twin and of the three template copies pass.
```

**AFTER (candidate), plan**

```
> - The grade of the target, from two sources. Line source: ... Row source: the report row that names the id (finding 1: a table line of the review before, outside its findings block, whose first cell is exactly `P`; a line that only holds `P` as a whole token, as "at cycle 3" does for id `3`, is not a row), graded by the first of `Blocking (Safety)`, `Blocking (Decision)`, `Blocking (Missing)`, `Medium:` or `Note:` found on that line. When either source says Safety (the line's category is `safety` or `data-loss`, or the grade of any qualifying row is `Blocking (Safety)`) refuse with `regraded prior P: its target is Safety or data-loss`; this holds even when the other source says otherwise, ... (`document_review_loop_prompts.md:61`).
> - `regraded prior P: the grade of its target is unreadable` when no table row names `P`, when two table rows do and neither says Safety, or when the row shows no blocking grade; a blocking line alone, whatever its category, never accepts (finding 1; "unknown is not no"). A first-review report in the legacy reflect format has no finding ids and no findings block, so the row lookup finds nothing there and the prior is refused: the rule is reachable only after a report with a table row whose first cell is the id.
> - `regraded prior P: its target is not a blocker of the review before` when the line shows `blocking` false (finding 1: the line is read first).
> - Accept the target only when exactly one table row names `P` and shows `Blocking (Decision)` or `Blocking (Missing)`, and the line, when there is one, is blocking and not `safety` or `data-loss` (finding 1). Use `_structured`, `_kind_in` and `_whole_token` (lines 1323-1350, 1192).
> (plan line 130) test list: `test_regraded_check_refuses_safety_row_with_other_category_line` now says "a table row whose first cell is the id, holds `Blocking (Safety):`"; `test_regraded_check_refuses_unreadable_grade` adds "a blocking `category: other` line that no table row names, and two table rows for one id".
> (plan line 134) "... or unreadable target (a blocking line that no table row names is unreadable; finding 1) ..."
> (plan line 191) ... "Simple plan: yes" or "Simple plan: no" in the bullet of section 4 that starts "The reviewer is read-only and runs no commands" (line 98, the bullet that describes the reviewer's brief; finding 2), and the same line in the final-review bullet (line 102) ...
> (plan line 193) ... (the Repeat links bullet holds the regraded sentence; that line-98 bullet, taken as that one bullet, holds "Simple plan: no" and "written by the coordinator only from the output of `REM complexity --package <dir>`", which the regraded sentence does not hold; finding 2) ...
> - The four new tests pass and fail on the unchanged files (the sentences are absent at lines 99 and 102); the brief-line test also fails when only the regraded sentence is present (finding 2).
> - `git status --short` lists changes only under `src/`, `plugins/`, `tests/`, `.dev/` and `docs/memory/reflect/` (the reflect memory file, untracked before any task runs; finding 3); the byte-equality checks of every plugin twin and of the three template copies pass.
```

**Texts file (`artifacts/required-texts.md`), T-R5 line 40.** BEFORE: "Also add to the re-review brief paragraph of section 4 one line: "Simple plan: yes" or "Simple plan: no", written by the coordinator only from the output of `REM complexity --package <dir>`. ..." AFTER: "Also add to the bullet of section 4 that starts "The reviewer is read-only and runs no commands" (line 98, the one that describes the reviewer's brief; finding 2) one sentence: the brief carries one line, "Simple plan: yes" or "Simple plan: no", written by the coordinator only from the output of `REM complexity --package <dir>`. ..."

**Self-check** (Grep, since the reviewer cannot run commands):
- Five distinctive AFTER fragments each matched once in the candidate (count 5): "a blocking line alone, whatever its category, never accepts", "Accept the target only when exactly one table row", "that line-98 bullet, taken as that one bullet", "(the reflect memory file, untracked before any task runs; finding 3)" and "the brief-line test also fails when only the regraded sentence is present".
- Four distinctive BEFORE fragments each matched once in the baseline (count 4): "Accept the target when at least one source shows", "in the re-review brief paragraph, and the same line", the old Task 14 status line, and "the report row that names the id (a line of the review before".
- Roles are confirmed. The `<` lines are the baseline and the `>` lines are the candidate.

The reviewer also read the live source for each claim the revision rests on: `remediation.md:98` does start "The reviewer is read-only and runs no commands"; `_whole_token` at `remediate.py:1192` matches any whole token on a line; `_card` at `tests/skills/test_workflow_remediation.py:2985` builds a report with no table rows.

## Prior blocking findings

| Prior id | Status | Why |
|---|---|---|
| 1 (Task 5 grade lookup accepts a blocking line with no naming row; row match undefined) | resolved | The row is now defined as a table line whose first cell is exactly `P`, and a whole-token mention (the "at cycle 3" case) is excluded. The accept rule at plan:125 no longer takes "a blocking line" alone. Plan:122 says a blocking line that no table row names is unreadable, whatever its category. Two qualifying rows are refused unless one says Safety, and any qualifying Safety row refuses. Plan:130 and :134 add the matching tests and acceptance wording. A blocking `category: other` line can no longer carry a `Blocking (Safety):` finding into a regrade. |
| 2 (Task 8 "Simple plan:" line has no named bullet; the test can pass without it) | resolved | The line now goes into the bullet that starts "The reviewer is read-only and runs no commands" (`remediation.md:98`, confirmed on disk). The test pins "Simple plan: no" and the "written by the coordinator only from the output of `REM complexity --package <dir>`" phrase inside that one bullet. The regraded sentence of T-R5 (texts file line 38) holds neither, and the acceptance bullet says the test fails when only the regraded sentence is present. The texts file changed with the plan. |
| 3 (Task 14 `git status --short` check fails against the untracked reflect memory file) | resolved | The allowed paths now include `docs/memory/reflect/` and name the reflect memory file as untracked before any task runs. `docs/memory/reflect/deviation-patterns-issue-1454.md` is untracked in this worktree (git status at session start). The check can now pass. The staging line at plan:301 is unaffected. |

## Deviations

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|----------|----------|---------------|----------------------|----------|
| R1 | Drift | Task 5, plan:122, :124 (origin=changed) | Medium: the revision made the unreadable bullet cover "when the row shows no blocking grade". That overlaps the disagree bullet, "when one source says blocking and the other says `Medium:` or `Note:`". A blocking line plus a row graded `Medium:` fits both, and the two bullets prescribe different messages. Before the revision the unreadable bullet applied only when neither source showed a blocking grade, so the two were disjoint. Both outcomes are a refusal with `E-REMEDIATE-REPEAT`. No listed test asserts the disagree message, and the acceptance bullet at plan:134 does not name it. So no named check breaks, but an implementer picks one message and a later test can assert the other. Fix: say that unreadable means no row, two rows, or a row with no grade token, and that a row graded `Medium:` or `Note:` with a blocking line is "sources disagree". | plan:122, :124; baseline plan:122 | MEDIUM |
| R2 | Drift | Task 5, plan:122 (origin=changed) | Medium: the same bullet still says a legacy-format first-review report "has no finding ids ... so the row lookup finds nothing there and the prior is refused". Its closing clause now says the rule is reachable after "a table row whose first cell is the id". A legacy reflect report numbers its rows, and the first cell is that number (the prior report's Deviations table has `1` to `17` in its first cell, REPORT.md:85-103). The reflect convention here is that ids are row numbers, so a legacy report can give a first-cell match and the prior is then accepted, not refused. The two sentences predict different outcomes for the same report. No listed test builds a legacy report, so no check breaks. Fix: drop the "finds nothing" claim, or say that only a report whose rows carry the id in the first cell is readable. | plan:122; REPORT.md:85-103 | MEDIUM |
| R3 | Drift | Task 5 and Task 6 tests, plan:125, :130, :151 (origin=changed dependency) | Medium: the accept rule at plan:125 now needs a table row, but the tests that must see an acceptance do not say so. `test_regraded_check_accepts_a_paired_simple_regrade` and Task 6's `test_route_accepts_regraded_at_cycles_1_to_3_and_b0` are told to build their reviews with `_card`, `_with_reviews` and `_chain`. The existing `_card` writes only "# Review", "Verdict: FAIL" and a findings block, with no table row (`tests/skills/test_workflow_remediation.py:2985-2988`). Built as described, both accept tests get "grade unreadable" and fail until the implementer works out that a row is missing. The plan only says a row exists in the safety-row test and the row-prefix test. Fix: state that the review text of every accept fixture carries a table row whose first cell is the id and whose text holds `Blocking (Decision):`. | plan:125, :130, :151; test_workflow_remediation.py:2985-2988, :3476-3483 | MEDIUM |
| R4 | Drift | Task 5, plan:121, :125, :130 (origin=changed) | Medium: plan:125 keeps "Use `_structured`, `_kind_in` and `_whole_token`", but the row is now a first-cell match, not a whole-token match. `_whole_token` matches any whole token on a line (`remediate.py:1192-1199`). No listed test places a decoy line that holds the id as a whole token and carries a grade (for example another finding's row ending "at cycle 3"). An implementation that scans lines with `_whole_token` passes every listed test and still lets a decoy line supply the grade, which is the second half of the old defect. The stated rule is correct as written, so a careful implementer gets it right. Fix: add one test with a decoy whole-token line carrying `Blocking (Decision)` next to a real row, and say `_whole_token` is used on the first cell only. | plan:121, :125, :130; remediate.py:1192-1199 | MEDIUM |
| R5 | Drift | Plan body, plan:121-125, :134, :191, :193, :196, :306 (origin=changed) | Note: the repair tags its additions "finding 1", "finding 2" and "finding 3". Those numbers are row numbers of a review report that the implementer never reads, so in the plan they say nothing. Form only. Fix: replace each tag with its reason, or drop it. | plan:121, :306 | LOW |

## Adherence summary

- Prior blocking findings re-checked: 3. Resolved: 3. Open: 0. Regressed: 0.
- Changed hunks reviewed: 9 (8 in the plan, 1 in the texts file). No new Blocking finding. No Safety finding.
- Authorized expansion: 0 | Necessary deviation: 0 | Drift: 5 (4 Medium, 1 Note) | Regression: 0

## Notes

- Task 5's test list names no case for "a blocking line, a row graded `Medium:`" (R1) or for a legacy numbered report (R2). Either could be added with R3 and R4.
- The other 14 rows of the prior report (Medium and Note) were not repaired in this pass and were not re-reviewed, as the brief says.
- No command and no repository test was run. Statements about existing tests and helpers come from reading `tests/skills/test_workflow_remediation.py` and `remediate.py` on disk.
- Not checked: whether a real Tier 2 reflect report keeps the finding id in a table's first cell outside the numbered-row case. The new rule fails safe on that, since it refuses.

Verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id": "R1", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "or when the row shows no blocking grade", "anchor2": "when one source says blocking and the other says `Medium:` or `Note:`", "refs": ["Task 5"], "claim": "A blocking line plus a Medium row fits both the unreadable bullet and the sources-disagree bullet, which prescribe different messages for the same refusal."}
{"id": "R2", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "so the row lookup finds nothing there and the prior is refused", "anchor2": "the rule is reachable only after a report with a table row whose first cell is the id", "refs": ["Task 5"], "claim": "A legacy reflect report numbers its rows, so its first cell can match the id and the prior is accepted, not refused as the first sentence says."}
{"id": "R3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Accept the target only when exactly one table row names `P`", "refs": ["Task 5", "Task 6"], "claim": "The accept tests are told to use existing helpers that write no table row, so as described they would be refused as unreadable until the implementer adds a row."}
{"id": "R4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Use `_structured`, `_kind_in` and `_whole_token` (lines 1323-1350, 1192)", "refs": ["Task 5"], "claim": "No test places a whole-token decoy line, so an implementation that scans lines with the whole-token helper passes every listed test while the old defect stays."}
{"id": "R5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "untracked before any task runs; finding 3", "refs": ["Task 14"], "claim": "The plan body carries review row numbers as tags that mean nothing to the implementer."}
{"prior": "1", "status": "resolved"}
{"prior": "2", "status": "resolved"}
{"prior": "3", "status": "resolved"}
```
