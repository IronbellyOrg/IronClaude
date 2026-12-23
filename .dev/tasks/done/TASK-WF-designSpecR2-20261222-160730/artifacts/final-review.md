review: final, outside the 4-review cap

## Evidence block

Copied from /tmp/final-diff.txt. `<` is BEFORE and `>` is AFTER.

Hunk 1 (line 6, slug):
```
BEFORE: < slug: TASK-WF-designSpecR2-20261222-155330
AFTER:  > slug: TASK-WF-designSpecR2-20261222-160730
```

Hunk 2 (line 24, Constraints bullet):
```
BEFORE: < - Every template and text edit is located by its quoted whole-line text; line numbers in this plan are hints. If the quoted text is not found exactly once, stop and re-read the file. No existing assertion is deleted or loosened; the only change to an existing test is the insertion-only edit of expected output lists that Task 17 names (F1). All Python commands use `uv run`.
AFTER:  > - Every template and text edit is located by its quoted whole-line text; line numbers in this plan are hints. If the quoted text is not found exactly once, stop and re-read the file. No existing assertion is deleted or loosened; the only changes to existing tests are the insertion-only edit of expected output lists that Task 17 names (F1) and the pin changes that Tasks 7, 13 and 19 name. All Python commands use `uv run`.
```

Hunk 3 (line 68, Task 3 acceptance bullet 3):
```
BEFORE: < - `./artifacts/t3-red-run.txt` holds only the summary line and the `FAILED` lines, never the full output.
AFTER:  > - `./artifacts/t3-red-run.txt` holds only the summary line, the `FAILED` lines, the exit-status line, the in-memory check line and the size line, never the full output.
```

## Check results

**Check 1: the new Constraints sentence.**
- Tasks 7, 13 and 19 each name the existing-test changes they make.
  - Task 7 changes the `PLAN_SECTIONS` comment, the four template heading lists, `plan_section_problems`, the slice in `test_plan_section_check_fails_when_a_body_is_emptied` and `plan_block`.
  - Task 13 changes the `_COMMON` list, one test name, the two "Priority, the plan and ..." strings, the Standard tuple and the Full 20,000-character check.
  - Task 19 changes the "Write any issue field other than Complexity" pins in `tests/skills/test_issue_protocol.py` and `tests/commands/test_issue_command.py`. It also edits the `WRITE_VERB_CLASSIFICATION` keys in `tests/skills/test_worker_contract.py`.
- Other tasks touch existing test files, and none of them is covered word for word by the sentence.
  - Task 4 adds `SHAPES` rows to `tests/skills/test_issue_criteria.py`. It changes no existing entry, and Scope names it as "new `SHAPES` rows only".
  - Task 17 extends the `World` fake and adds `PRIORITY_FIELD` to the allowed set in `check_mutations`. Task 17 states both explicitly.
  - Task 19's classification keys are data entries, not "pins".
- Each of these is stated in its own task and in Scope, and none contradicts a task text. An implementer following the tasks as written builds the right thing, so this is not blocking.
- The sentence is looser than the plan's real set of edits, so I record it as a Note.

**Check 2: Task 3 bullets 2 to 4 and the body.**
- Bullet 3 now lists the five line kinds that bullets 2 and 4 and the body ask for: the summary line, the `FAILED` lines, the exit-status line, the in-memory check line and the size line.
- Bullet 2's "exit status 1" goes in the exit-status line, and the "names the nine failing ids" part is met by the `FAILED` lines.
- Bullet 4's size line is the same line bullet 3 allows. The body's "one line" for the in-memory check also fits.
- One gap remains. Bullet 2 asks the file to record "28 items collected", and no listed line carries that count. The summary line says "9 failed, 19 passed", which adds up to 28, and the exit-status line can carry it. Nothing is unpassable, so I record it as a Note.
- The body still says "save only its summary line and its `FAILED` lines" for the run itself. The exit-status and size lines come from the bullets, not the body. This is a wording gap only.

**Check 3: the slug.** The slug `TASK-WF-designSpecR2-20261222-160730` equals the package directory name and the file name. It matches.

## Findings

1. **F1:N1, Note, origin=changed.** The Constraints sentence lists "the only changes to existing tests", but it omits three edits that other tasks name:
   - Task 4's `SHAPES` rows.
   - Task 17's `World` fake extension and the `check_mutations` allowed-set edit.
   - Task 19's `WRITE_VERB_CLASSIFICATION` keys, which are not "pins".
   - Each is allowed by its own task text and by Scope, so no implementer is blocked.
2. **F1:N2, Note, origin=changed.** Task 3 bullet 2 requires "28 items collected" in `./artifacts/t3-red-run.txt`. Bullet 3's "holds only" list has no line for that count. The summary line plus the exit-status line can carry it, so the bullet is passable.

## Follow-up candidates

- **Medium:** none.
- **Minor:**
  - Reword the Constraints sentence to say that the `World` fake and `SHAPES` additions are insertions and that the classification keys are data entries.
  - Let the exit-status line carry "28 items collected" in Task 3, or add that count to the bullet 3 list.

## Coverage

Read the three diff hunks. Read the candidate plan in full, including Tasks 3, 4, 7, 13, 17 and 19, and the Scope, Constraints and size-gate text around the changed lines. Not read: the baseline file (the supplied diff covers it), `source.md` and the existing test files.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"id":"F1:N1","severity":"MINOR","blocking":false,"category":"consistency","anchor":"the only changes to existing tests are the insertion-only edit of expected output lists that Task 17 names (F1) and the pin changes that Tasks 7, 13 and 19 name","refs":["Task 4","Task 17","Task 19","Scope"],"claim":"Note: origin=changed. The sentence is narrower than the plan's real test edits: Task 4 SHAPES rows, Task 17 World fake and check_mutations allowed-set edit, and Task 19 classification keys (data, not pins). Each is allowed by its own task text and by Scope, so no implementer is blocked."}
{"id":"F1:N2","severity":"MINOR","blocking":false,"category":"consistency","anchor":"holds only the summary line, the `FAILED` lines, the exit-status line, the in-memory check line and the size line, never the full output.","refs":["Task 3 bullet 2","Task 3 body"],"claim":"Note: origin=changed. Bullet 2 requires '28 items collected' recorded in the file, but no line kind in bullet 3 carries that count. The summary line gives 9 failed and 19 passed, and the exit-status line can carry the count, so the bullet is passable."}
```

I ran no commands. I did not open `source.md` or the existing test files, so the "existing test" edit claims rest on the plan text alone.