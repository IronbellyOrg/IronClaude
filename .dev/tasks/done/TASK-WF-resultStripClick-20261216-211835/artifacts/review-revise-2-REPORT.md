review: 2 of 3

# Re-review of the Task 8 repair (N1 retarget sentence), `--revise` loop

Saved by the orchestrator from the reviewer's two replies (the BEFORE/AFTER quotes are shortened to the changed sentences; the full diff was `/tmp/clk-diff-5.txt`, `diff -w` of the archived plan `TASK-WF-resultStripClick-20261216-201033` against this package's plan).
Candidate: `.dev/tasks/to-do/TASK-WF-resultStripClick-20261216-211835/TASK-WF-resultStripClick-20261216-211835.md` (sha256 46a196bdcc51e9a187eec5bbc978959813f539f69a88f1dc1118a33f42429bf6)
Baseline: `.dev/tasks/archive/TASK-WF-resultStripClick-20261216-201033/TASK-WF-resultStripClick-20261216-201033.md`
Prior: `.dev/tasks/archive/TASK-WF-resultStripClick-20261216-201033/artifacts/review-3-REPORT.md`

## Evidence block (changed sentences)
- Task 8 body, line 114. BEFORE: "Retarget every kept negative that edits `refs/read.md` or `refs/derive.md` (Task 2 deletes both) to `refs/intake.md` (B1)." AFTER: "Retarget every kept test that edits `refs/read.md` or `refs/derive.md` (Task 2 deletes both), positive or negative, to `refs/intake.md` (B1, N1)."
- Task 8 second acceptance bullet, line 118. BEFORE: "(the negatives of the kept scanner and template checkers stay, those on `refs/read.md` or `refs/derive.md` retargeted to `refs/intake.md`) (F2)". AFTER: "(the negatives of the kept scanner and template checkers stay, and every kept test that edits `refs/read.md` or `refs/derive.md`, positive or negative, is retargeted to `refs/intake.md`) (F2, N1)".
- The slug line differs (form only).
Self-check: the BEFORE sentence is found once in the baseline and the AFTER sentence once in the candidate.

## Prior blocking finding
N1: resolved. The AFTER text says "every kept test ... positive or negative", so it covers the three positive tests that append to `refs/read.md` (`test_a_variable_repo_argument_passes_the_no_literal_check` 1136-1138, `test_the_word_orca_in_prose_is_not_a_command` 1155-1157, `test_a_refusal_and_a_ref_to_read_pass_the_owner_file_check` 1226-1229). The body and the acceptance bullet agree.

## Check against `tests/skills/test_iteration_clickup_protocol.py` (lines 697-1331 and a grep of every `refs` use)
Every test that edits `read.md` or `derive.md` is removed or covered by the retarget (1112, 1137, 1144, 1156, 1161, 1170, 1178, 1213, 1214, 1227-1228, 1254, and 974 whether kept or removed). The kept `refs/` edits at 1273-1276 use `refs/texts.md`, which Task 2 keeps. No kept test touches `errors`, `files`, `handmade`, `import`, `rollover`, `approve` or `apply`. The retargeted tests append to `intake.md`, which survives Tasks 2 and 3; the scanners read all `refs/*.md` through `_prose`.

No newly found defect.

## Follow-up candidates (never blocking)
- N2 Medium, origin=unchanged: three of the removed negatives do not edit SKILL.md (lines 748, 754, 795); nothing fails either way.
- N3 and N4 Note, origin=unchanged.

## Coverage
All 3 diff hunks, the prior blocker N1, Tasks 2 and 8 of the candidate (lines 39-49 and 110-119), the test file at lines 130-160 and 680-1331 plus a grep of every `refs` use. No command was run.

verdict: PASS
scoped PASS: changed lines + prior blockers

## Findings block

```findings-v1
{"prior": "N1", "status": "resolved"}
```
