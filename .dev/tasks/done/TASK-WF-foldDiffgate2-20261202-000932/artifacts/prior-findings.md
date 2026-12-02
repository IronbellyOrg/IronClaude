review: 2 of 3
verdict: FAIL

Re-review of `.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000149/` (candidate) against the archived plan `.dev/tasks/archive/TASK-WF-foldDiffgate2-20261201-230039/` (baseline). Reviewer: opus (reflect-reviewer, fresh context). Text below is the reviewer's return, unchanged except that its findings-v1 block was cut off in transit after the NF-2 line and is restated from the two tables. The evidence block (BEFORE and AFTER lines) arrived as a separate message and is reproduced by the coordinator's own diff in `brief.md`.

**Evidence:** The reviewer sent the BEFORE and AFTER lines word for word in a separate message. Grep found every BEFORE line in the baseline (lines 6, 26, 96, 101, 127, 129, 132, 133, 146, 147, 154) and every AFTER line in the candidate (lines 6, 26, 96, 101, 127, 129, 132, 133, 146, 147, 151, 156, 157). The old id appears in the candidate only at line 146. Below, `plan` = `.dev/tasks/to-do/TASK-WF-foldDiffgate2-20261202-000149/TASK-WF-foldDiffgate2-20261202-000149.md`.

| prior | status | evidence |
|---|---|---|
| MF-1 | resolved | The probe now loads the test's own `_unattended_section_sha256` and `UNATTENDED_SECTION_SHA256` and asserts that the base text matches the pin. It then deletes six lines one at a time, checks each by its content and asserts the hash no longer matches. The acceptance names all of these steps (plan:96, :101). The count it states is wrong: see NF-1. |
| MF-2 | resolved | Every failing check is now replayed on the base, with a rule per check type (pytest, `make: ***`, awk exit 1). The block lists `PRE-EXISTING: <node id or check command>`, and a passing or pre-existing result is accepted (plan:127-133). |
| MF-3 | resolved | The hand-off now covers the commit and push, `/sc:pr-submit --monitor 3 --base integration`, `Refs #877` or `Fixes #877`, never merging, and a body that quotes `retirements.md` and the `BASE:` block. This matches source.md:36 and :40 (plan:151). Its acceptance command is broken: see NF-2. |

| id | grade | claim | file:line |
|---|---|---|---|
| NF-1 | Blocking (Decision) | Assertion (b) says the section has "exactly six" non-blank lines without `--unattended`. By plan:92's own definition the section starts with the heading `## Unattended mode` at line 453, which is non-blank and has no flag, so the count is seven. Assertion (b) therefore fails even on a correct test, and the step fails. Affected action: Task 3's mutation step and its acceptance. Fix: say "non-blank lines after the heading", or say seven and add line 453 to the deletions. | plan:92, :96; `src/superclaude/commands/spec-panel.md:453-464` |
| NF-2 | Blocking (Decision) | Task 6's acceptance runs `gh pr view --repo IronbellyOrg/IronClaude --json ...` without naming a pull request. gh rejects that form: "argument required when using the --repo flag", exit 1. That error comes from a run recorded in the cited report, not from the reviewer. Also, no task opens the pull request, so this check cannot run inside Task 6. Affected action: Task 6's acceptance (the MF-3 check). Fix: name `clayphi/issue-877-diffgate` in the command and move the check into the owner's hand-off. | plan:151, :157; `.dev/codegraph-migration/decisions/P2-review/review-report.md:43` |
| NF-3 | Note | The Python call reads `MB` from its environment, but no step exports `MB`. If it is missing, the step fails with a clear error. | plan:96 |
| NF-4 | Note | Line 133 opens with "Every pytest failure" but now also gives the rules for the `make` and awk checks. | plan:133 |

**Checked.** The reviewer read the whole candidate, the merged verdict and source.md, plus `spec-panel.md:450-467`, `test_review_loop_extension.py:1-50` and the `--base` option in `pr-submit.md` (lines 8 and 51). Each new shell step reads and guards `MB` (plan:96, :127). The allow-list pattern matches both superseded packages under `archive/`. The old id remains only at plan:146. The new helper names do not contradict the Task 3 test description (plan:87-92). The hand-off adds no numbered or checkbox line, and the tasks are still numbered 1 to 6. It ran no commands.

```findings-v1
{"prior": "MF-1", "status": "resolved"}
{"prior": "MF-2", "status": "resolved"}
{"prior": "MF-3", "status": "resolved"}
{"id": "NF-1", "grade": "Blocking (Decision)", "claim": "assertion (b) says six non-flag lines; heading 453 makes seven, so the step fails on a correct test", "cite": "plan:96"}
{"id": "NF-2", "grade": "Blocking (Decision)", "claim": "gh pr view --repo without a PR argument exits 1, and no task opens the pull request so Task 6 cannot run the check", "cite": "plan:157"}
{"id": "NF-3", "grade": "Note", "claim": "MB is read from the environment but never exported", "cite": "plan:96"}
{"id": "NF-4", "grade": "Note", "claim": "line 133 says every pytest failure but now also covers make and awk checks", "cite": "plan:133"}
```
