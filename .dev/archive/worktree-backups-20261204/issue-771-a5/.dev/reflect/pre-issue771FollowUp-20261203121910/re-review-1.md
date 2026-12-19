# Re-review 1 of the regenerated plan (reflect-reviewer, opus class)

Candidate: .dev/tasks/to-do/TASK-WF-issue771FollowUp-20261203-124730/TASK-WF-issue771FollowUp-20261203-124730.md
Baseline: .dev/tasks/archive/TASK-WF-issue771FollowUp-20261203-121409/TASK-WF-issue771FollowUp-20261203-121409.md

Verdict: FAIL

## Prior Blocking findings

M1 resolved, M2 resolved, M3 resolved (see N4), M4 resolved for the forms it names (see N2), M5 resolved, M6 resolved, M7 resolved.

## New findings

N1. Blocking (Missing), Task 3. The plan's list of tests to migrate leaves out several existing tests, so `uv run pytest tests/hooks` (the Task 3 acceptance) fails as written.
- The full-submit binding the plan changes is not private to "the grid test". It is the shared `LEVEL_FILES["FS"]` (tests/hooks/test_launch_level_guard.py:779-784), which about 30 tests use, and tests/hooks/test_launch_level_guard_l2_tokens.py:17,35 imports it.
- Once that binding records branch `feature`, several rows that expect a push to be allowed at full-submit get `LL-PUSH-BRANCH`: five `PUSH_ACCEPT` rows (tests/hooks/test_launch_level_guard.py:2621-2635, used at :2695): `3f2a9c1e:feature/x`, `feature/main:feature/main`, `fix-394.v2`, `release_1.2`, `refs/heads/heads/main`; three `CORPUS16` rows: `OK-18` (:4056), `EDGE-slashes` (:4144), `REG-prot-twice` (:4169).
- Fix: name these rows in Task 3 and set their full-submit expectation to `LL-PUSH-BRANCH` by hand; state that changing `LEVEL_FILES["FS"]` reaches every test that uses it.

N2. Blocking (Safety), Task 3. Forced staging can still get through when `git` is not the first word of the command, which breaks the plan's own goal "in any spelling or position" (plan line 15).
- Task 3 puts the off-position check in the whole-text scan (plan line 63). That text has no command boundaries: `;`, `&`, `|` and quotes all become spaces (launch-level-guard.sh:434). A loose pattern denies the implement snippet `git add -A && ... rm -f "$idx"` at full-submit, which `CORPUS16` row `OK-22` (tests/hooks/test_launch_level_guard.py:4065-4070) expects allowed at every level; a tight pattern misses `find . -name .env -exec git add {} -f +`, because git accepts options after paths.
- Separately, `git stage -f .env` is git's other name for `git add -f`. It is denied only when `git` is the first word (`stage` falls to `UNKNOWN` at launch-level-guard.sh:727-731); in any other position the subcommand table is skipped (:715).
- Fix: detect this in the per-segment loop, before the `continue` at :715, where the subcommand is already known for every git word. Treat `add` and `stage` alike and scan that segment's words after the subcommand. Add acceptance rows: deny `find . -exec git stage -f .env \;` and `find . -name .env -exec git add {} -f +`, and keep `OK-22` allowed at full-submit.

## Follow-up candidates (Medium and Note, not to be repaired)

N3 Medium (Constraints: the bare `full-submit` record is not listed as valid), N4 Medium (a "non-empty prefix of --force" rule includes `-` and `--` and would deny `git add -- path`), N5 Medium (design doc line 36 and the technical reference still say the guard requires version 3), N6 Note (bash `read` drops NUL bytes), N7 Note (FORCEADD position in the class loop list), N8 Note (tests/skills/test_issue_orca_worktree.py:1470,1488 expects the bare full-submit record for a --submit launch).

finding_counts: blocking=2 medium=3 note=3

Reviser brief: N1, N2
