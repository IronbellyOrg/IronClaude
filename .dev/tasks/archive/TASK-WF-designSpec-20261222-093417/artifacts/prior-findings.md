review: 2 of 4

## Step 1: Evidence block

The changed lines below are copied from the supplied diff. The self-check passed: each quoted AFTER line was found in the candidate, and each quoted BEFORE line was found in the baseline.

BEFORE (baseline), line 21:
```
< - Layout contract (section 3 of `./source.md`): ... after `## Priority` only the template's closing headings follow, in order (create templates `Fix approach`, `Test plan`; ...
```
AFTER (candidate), line 21:
```
> - Layout contract (section 3 of `./source.md`): ... after `## Priority` only the template's closing level-2 (`##`) headings follow, in order; `###` headings and full-line bold labels are not counted (F1) (create templates `Fix approach`, `Test plan`; ...
```

BEFORE, line 34 (end of the Task 1 text):
```
< ... `headings after Priority are {found}, expected {row.closing}`.
```
AFTER, line 34:
```
> ... `headings after Priority are {found}, expected {row.closing}` (F1: `found` holds the non-wrapper level-2 `##` headings after Priority only; `###` headings and full-line bold labels are not counted, while bold labels stay in the criteria-source detection).
```

BEFORE, line 123 (Task 7 acceptance):
```
< - The new test's T-real case for `ISSUE-STANDARD.md` passes: one `## Acceptance Criteria` before one `## Priority`, and `Pick-up note` as the only non-wrapper heading after Priority.
```
AFTER, line 123:
```
> - The new test's T-real case for `ISSUE-STANDARD.md` passes: one `## Acceptance Criteria` before one `## Priority`, and `Pick-up note` as the only non-wrapper level-2 heading after Priority (F1).
```

BEFORE, line 136 (Task 8 acceptance):
```
< - The new test's T-real case for `ISSUE-FULL.md` passes (the check cuts at the body marker, so the Part 2 cards are not scanned), and `Pick-up note` is the only non-wrapper heading after `## Priority`.
```
AFTER, line 136:
```
> - The new test's T-real case for `ISSUE-FULL.md` passes (the check cuts at the body marker, so the Part 2 cards are not scanned), and `Pick-up note` is the only non-wrapper level-2 heading after `## Priority` (F1; its `###` headings and bold labels are not counted).
```

BEFORE, line 205 (Task 13 acceptance):
```
< - `git diff --name-only origin/integration...HEAD` lists only the ten scope files and paths under `.dev/`, and nothing under `.claude/`; the four create templates, ... show an empty diff.
```
AFTER, line 205:
```
> - `git diff --name-only origin/integration` (working tree against the base; F3: the three-dot form compares commits only and is empty while nothing is committed) together with `git status --short` (F3: for untracked files) lists only the ten scope files and paths under `.dev/`, and nothing under `.claude/`; the four create templates, ... show an empty diff.
```

Line 6 changes only the slug, which is not behavioral.

## Per-finding re-check

**F1: resolved.** The prior defect was that the plan dropped the spec's level-2 limit. That made the Task 7 and Task 8 acceptance text false for `ISSUE-FULL.md`, whose `## Pick-up note` section holds `###` headings and full-line bold labels.

- Line 21 now limits the closing set to level-2 headings and excludes `###` headings and bold labels.
- Line 34 tells the implementer that `found` holds only non-wrapper `##` headings after Priority. It keeps bold labels in the criteria-source detection, as the spec's rule L2 needs.
- Lines 123 and 136 now say "level-2" and name the exclusions.
- This matches `source.md:48`.
- An implementer who follows the AFTER text counts only level 2, so the FULL and STANDARD T-real cases can pass and the Task 9 "all 28 items passed" check stays reachable.
- I found no new contradiction among lines 21, 34, 123 and 136.

**F3: resolved.** The prior defect was a three-dot diff that compares commits only, and it was empty with nothing committed.

- Line 205 now uses the working tree against the base: `git diff --name-only origin/integration`.
- It adds `git status --short` for untracked files, which covers the new test file and the `.dev/` files.
- The "empty diff" checks on the out-of-scope files now run on a command that can fail.
- The `source.md:101` gate text still shows the three-dot form. The plan's form is stricter and gives the same expected list, so I count this as a note, not a contradiction (origin=unchanged; the spec is not part of the revision).

## Follow-up candidates

These are not blocking and none starts a fix pass.

1. **Medium, origin=unchanged (prior F4, still open).**
   - Line 61 (T-mut) says "add an extra heading after Priority (the closing-set message)" and names no level.
   - It depends on the changed rule at lines 21 and 34. If an implementer adds a `###` heading, the closing-set message no longer fires.
   - Then the red run shows 6 failures instead of 5, and the Task 3 stop rule at line 67 halts.
   - The text allows both readings, so this is Medium. The fix is to write "an extra `##` heading".
2. **Medium, origin=unchanged (prior F5).** No mutation breaks the Priority value line. Task 1 acceptance says every message is produced by a body that breaks exactly that rule, but none of the 8 mutations covers the phrase-line message. Adding one would change the 28 and 23 counts at lines 66-67 and `source.md:97` together.
3. **Medium, origin=unchanged (prior F6).** Line 206 gives no method for the diff-size measurement. Line 69 gives one, but it omits untracked files other than the new test file.
4. **Note, origin=unchanged.** The T-base core body, and so the red run, does not exercise the new level filter (prior F13). Until Task 8, only the FULL T-real case proves it.
5. **Note, origin=changed.** The "(F1)" and "(F3)" review tags sit inside the plan text at lines 21, 34, 123, 136 and 205. Line 21 reads awkwardly, with "(F1) (create templates ...)" back to back. This is form only.
6. **Note, origin=unchanged.** Line 146 (Task 9 prose) and `source.md:89` still say "the route's closing headings" without "level-2" (prior F14). The guard test uses code spans of `## <name>`, so no check changes.

## Coverage

I read the brief, the candidate in full, `source.md` in full and the prior report in full. I compared the five changed hunks against the prior F1 and F3 evidence. I checked the new level-2 wording against `source.md:48` and the prior repo evidence on `ISSUE-FULL.md` lines 265-301 and the bold labels. I did not re-open the repo template files, because the re-check compares each prior defect with the AFTER text only.

No blocking finding is open.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

Reviewed files:
- .dev/tasks/to-do/TASK-WF-designSpec-20261222-093052/TASK-WF-designSpec-20261222-093052.md
- .dev/tasks/archive/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md
- .dev/tasks/to-do/TASK-WF-designSpec-20261222-093052/source.md
- .dev/tasks/archive/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/REPORT.md

## Findings block

```findings-v1
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "add an extra heading after Priority (the closing-set message)", "refs": ["F1"], "claim": "The mutation names no heading level, so a `###` mutation no longer fires the closing-set message after the level-2 rule and the red run could show 6 failures.", "origin": "unchanged"}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "every message above is produced by a body that breaks exactly that rule", "refs": [], "claim": "No mutation breaks the Priority value line, so the phrase-line message is never shown to fire within the fixed 28-item count.", "origin": "unchanged"}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "The measured total of changed lines is recorded; if it exceeds 300", "refs": [], "claim": "The diff-size measurement has no stated method and can omit untracked files, so the total may read low against the 300-line limit.", "origin": "unchanged"}
{"prior": "F1", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
```
