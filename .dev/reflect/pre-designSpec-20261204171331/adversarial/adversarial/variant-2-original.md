persona: qa
model_class: opus
model: claude-gw-tier1a[1m]

## Verdict
PASS. No Blocking finding: every requirement in the spec lands in a task, the order and dependencies match spec section 10, and every line anchor and string the plan's checks rely on exists in the current code. There are two Medium findings and two Notes.

## Findings

### F1: Task 7 does not say to skip the batch read when no old ids remain
Grade: Medium. The plan's own gate catches this; it cannot ship. If an implementer follows the text literally, a save with tracked edits but no changed binary still sends an empty id list to `cat-file --batch`. The runner refuses that, so every such save fails with "git cat-file could not be run". The existing phase-1 tests and the rewritten deletion test (`read == [["git","cat-file","--batch"]]`) fail on the first gate run. The sibling `_object_hit` already returns early in this case. The spec's "one call per save" says the same unconditionally, so the plan inherits the gap rather than creating it. Nothing named rests on it, so it is Medium, not Blocking.
Label: MEDIUM
Location: .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:122 (spec) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:100 (plan)
Evidence: spec:122 "Skips all-zero ids and deduplicates ids; one `git cat-file --batch` call per save". Plan:100 "skip all-zero ids and deduplicate, read the ids in one `_read(runner, worktree, ["cat-file", *_CAT_FILE_TAIL], stdin)` call". scripts/worktree_cleanup.py:533-536 `if not stdin: raise RefusedCommand(...)`. Lines 603-606: an empty id list raises "git cat-file input is not object ids". Lines 2897-2898: `except RefusedCommand: raise _Refuse(f"git {args[0]} could not be run")`. Lines 2957-2958: `_object_hit` has `if not ids: return None`.
Tag: Grounded
Recommended fix: In the plan, Task 7 paragraph (line 100), add "when no id remains after skipping all-zero ids, return None without a read (as `_object_hit` does at 2957-2958)". To verify, `test_an_edit_next_to_an_existing_token_fixture_is_not_refused` must still pass after Task 7.

### F2: Task 2's packed-store fixture has no skip-with-reason fallback
Grade: Medium. The spec's open items allow skipping the packed fixture with a recorded reason if it cannot run as described. Task 2 requires both the loose and packed cases to refuse and gives no fallback. Task 10 carries the same clause for the orphan-root fixture. The merged requirements list the packed behaviour as untested by any run, so an implementer whose packed case fails its precondition has no path the plan permits. This is a real gap in substance, but nothing downstream rests on it.
Label: LOW
Location: .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:338 (spec) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:47 (plan)
Evidence: spec:338 "confirm the orphan-root and packed fixtures run as described (otherwise skip with the recorded reason)". Plan:47 "(loose and packed) is refused with the exact reason above". Plan:138 (Task 10 only) "the test is skipped with the recorded reason". merged-requirements.md:505 "That `cat-file --batch-all-objects` lists unreachable trees kept only in a pack (the `commit-packed` fixture checks it)" (under UNVERIFIED).
Tag: Grounded
Recommended fix: Add a Task 2 acceptance bullet mirroring plan:138: if the `commit-packed` precondition fails on the CI git, skip that case with the recorded reason and state it in the pull request description.

### F3: The "secret absent from notes and output for nested cases" rule is not carried
Grade: Note. The plan's constraint covers only the reason text. The spec's test rule also asks nested refusals to check notes and captured output. The merged requirements make that conditional on the fixture holding secret-shaped content, and none of the plan's nested fixtures does: gap 3 uses `plain`, gap 4 reuses `hello`, item 5 links to `plain-target`. So no test outcome changes. This is a form-level traceability gap.
Label: LOW
Location: .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:270 (spec) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:23 (plan)
Evidence: spec:270 "assert the secret is absent from the reason (and from notes and output for nested cases)". Plan:23 "Every refusal reason names a path, a patch, a folder, a tree-entry part or an index part, never matched text." merged-requirements.md:334 "where the fixture holds secret-shaped content, that it is absent from `case.notes` and captured output".
Tag: Grounded
Recommended fix: Add one sentence to the plan Constraints pointing at MR section 12 (test policy) as binding on every task's tests.

### F4: Tasks trace to requirements by MR section, never by requirement id
Grade: Note. The spec ties components to R1.1 to R9.1, while the plan's tasks cite "MR section N". No mechanical requirement-to-task check is possible, but the content is carried.
Label: LOW
Location: .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/source.md:73 (spec) and .dev/tasks/to-do/TASK-WF-designSpec-20261204-170618/TASK-WF-designSpec-20261204-170618.md:20 (plan)
Evidence: spec:73 "`_hunk_lines(patch)` ... | R1.1, R1.8". Plan:20 "MR in the tasks below means `.dev/brainstorms/.../merged-requirements.md`".
Tag: Grounded
Recommended fix: Optionally add the R-ids to each task's opening line.

**What I checked and found correct (Grounded):**
- All script anchors the plan names exist in `scripts/worktree_cleanup.py`: lines 303-306, 341-347, 541-546, 2556-2582, 2625-2696, 2715-2720, 2934-2949, 2973-2997, 3009, 3019-3045, 3149, 3182, 3894-3902 (`reason` is the 8th parameter), 4655-4658, 4826 and 4833-4848.
- The strings Task 13's test asserts are in the script: `in use: the process scan failed` (1990) and `d.rule is not None and d.rule < 6` (4826).
- The docs anchors are now at docs/user-guide/commands.md:661 and :664, which the plan correctly moved from the spec's 654 and 657.
- `RULES_UNDER_AS` ends with the anchor sentence (tests/commands/test_worktrees_command.py:42).
- The test-file anchors match: test_runner.py 566-589, 600-613, 647-695 and 663-675; test_archive.py 1102, 1112, 1446, 1450, 1479, 1501, 1638-1693 and 1910.

## Coverage adjudication
- INF-001: covered by the plan Constraints. Plan:19 "Nothing else changes."; :22 "no new file deletion in production code"; :26 "One new git read shape ... no other git command or shape is added."
- INF-004: covered by Task 5. Plan:79 "Leave `_URL_CREDENTIAL_PATTERN`, `_URL_CREDENTIAL_RE` and `_URL_CREDENTIAL_BYTES_RE` (2434-2438) unchanged".
- INF-006: covered by the plan Constraints. Plan:24 "Each task lands as its own commit in task order. An extraction task is behaviour-preserving".
- INF-007: not a requirement on the plan; it is the out-of-scope list. The one residual with a code trace is carried by Task 9 (plan:122 "`# shortcut: saved .dev and .superclaude files get name and token checks only`"), and the follow-ups by plan:27.
- INF-008: covered by Task 4. Plan:68 "never changes or returns the patch bytes".
- INF-028: covered by Task 4. Plan:68 "It never raises, is linear, and never changes or returns the patch bytes."
- INF-030: covered by Task 5. Plan:79 "added lines keep the strict pattern".
- INF-040: covered by Task 3. Plan:56 "inside the existing `try` (2649-2671), add `runner.run([\"git\", \"ls-files\", ...`".
- INF-042: covered by Task 10. Plan:136 "With `log.showRoot=false`, a local orphan root commit that hides `secrets.json` ... is refused".
- INF-056: covered by Task 10 plus the one-commit-per-task rule. Plan:133 "Edit `tests/worktree_cleanup/test_runner.py`: insert `\"--root\"` after `\"-m\"`", with plan:24.
- INF-059: covered by Task 5 (plan:79 "context and removed placement for working and staged patches, the header-tail test, the cut-tail test"), Task 7 (plan:100 "deleted-working, deleted-staged and modified-working"), Task 9 (plan:122 "in-block and across the 1 MiB edge") and Task 10 (plan:133).
- INF-061: covered by Task 3, plan:61 "accepted there, refused in the worktree, in an unregistered folder, with no folder, and with an added flag", and Task 10, plan:137 "The allowlist accepts the new `log` tail".
- INF-063: mostly covered:
  - Preconditions: plan:44, :59 and :82 "each red test asserts its precondition in-test".
  - Red run on the parent commit: plan:24.
  - Reason holds no matched text: plan:23.
  - Controls: plan:60, :104, :126 and :145.
  - The notes-and-output part is a gap, graded Note (F3).
- INF-065: covered by Task 13. Plan:162 "the `--as <label>` row ... (currently line 661 ...) and the eight-rules paragraph (currently line 664 ...); find both by their text".
- INF-066: covered by Task 8. Plan:114 "The new test fails on the parent commit for `file_has_secret` ... (`./artifacts/t8-red.log`)".
- INF-067: covered by the Depends-on lines. Plan:42 "Depends on: Task 1", :54 "Depends on: Task 2", :77 "Depends on: Task 4", :98 "Depends on: Task 1, Task 5, Task 6", :120 "Depends on: Task 8".
- INF-071: mostly covered:
  - Cut length: plan:79 "Set `_HUNK_TAIL_CUT` to the length the measuring test observes".
  - Orphan-root skip: plan:138.
  - Red runs into the pull request: plan:27.
  - The packed-fixture skip is a gap, graded Medium (F2).
- INF-072: covered by the plan Constraints. Plan:22 "No `--force`, no `git branch -D`, no new file deletion"; :23 reasons; :26 shapes; :19 scope.

## Self-reported confidence
0.80

| Status | Result |
|---|---|
| DONE | Checked the plan against the spec, the merged requirements and the live code. Verdict PASS: two Medium findings (F1, F2), two Notes (F3, F4), and all 18 unmapped coverage rows adjudicated. |
| NEXT | None. |

Not checked: whether the review-1206 findings the plan says override MR were actually accepted, and the regex timing claim (the plan only records a measurement).
## Calibrated confidence (independent blind calibrator, sonnet class; replaces the self-report above)
C: 0.87 (citation 0.93, coverage 0.88, grading clarity 0.85, risk 0.75, actionability 0.92)
calibrator_diversity: full
