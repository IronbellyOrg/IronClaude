FINAL: issues

There is one issue, about how task 1's evidence was recorded. All 14 acceptance criteria are met and I found no product defect. The launch guard blocked my `SendMessage` to you, so this reply is the return; I did not try another way.

**Issue: a plan constraint is still violated at the end state**

- Line 23 of the plan says every `superclaude evidence capture` command runs with `--owner TASK-WF-part04Source-20261227-073112`.
- Line 6 of `t1-red.md`, `t1-green.md`, `t1-diff.md` and `t1-lint.md` (all in `PKG/artifacts/`) shows the current package id (ending 080509) instead. `t1-red.md` and `t1-green.md` are cited on task 1's complete line.
- The severity model counts a breach of a quoted plan constraint as blocking. Task 2's review graded the same breach that way (`retries/T2/review-1.md`), and it was recaptured. `retries/T2/probe-1.md` left the task 1 files as they were.
- No result or product file changes: the named id is an older, archived package.
- To clear it, either capture the four summaries again from their existing raw logs under the named owner, or record the owner's acceptance (a Ruling).
- The older task 2 summaries (`t2-green-first.md`, `t2-green-second.md`, the three `t2-speed` files) and the saved review prompts carry the same id, so a recapture or Ruling should name them too.

**Acceptance criteria** (`artifacts/` means the package's folder; other paths are from the checkout root)

| Criterion | Result | Evidence |
|---|---|---|
| T1.AC1 new tests fail first | met | `artifacts/t1-red.md:998` (205 failed, 49 passed; the late-match case exits 0, so the script was unchanged) |
| T1.AC2 guard tests pass | met | `artifacts/t1-green.md:8` (4917 passed); `tests/hooks/test_launch_level_guard.py:3197-3300` |
| T1.AC3 push verdicts unchanged | met | the only removed guard-test lines are version pins (same file, `:291`, `:5064-5065`) |
| T1.AC4 `curl` cases still refused as before | met | same file, `:3182` and `:4715` (the plan's line 4614 moved) |
| T1.AC5 callers of the status check read | met | `artifacts/t1-note.md`; `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh:41`; my search found no chained or optioned form |
| T1.AC6 guard change in place | met | `src/superclaude/hooks/scripts/launch-level-guard.sh:825` |
| T2.AC1 copies equal, version 9 | met | line 10 of both guard scripts; `diff -q` prints nothing |
| T2.AC2 eight test files pass | met, with a note | `artifacts/t2-green.md:8` (5763 passed, seven files); the eighth only as the coordinator's reported line in `artifacts/t2-note.md` |
| T2.AC3 no stale "version 8" | met | every remaining mention is history |
| T2.AC4 design and tests agree | met | `docs/designs/sc-issue-launch-level-hook.md:174` |
| T2.AC5 claim script pins 9 | met | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022` |
| T3.AC1 four checks exit 0 | met | `artifacts/t3-checks.md` |
| T3.AC2 pull request notes | met | `artifacts/t3-pr-notes.md`; its test counts match the named files |
| T3.AC3 only allowed files changed | met | `artifacts/t3-status.md`; my own status run shows the same ten files |

**Saved prompts:** pass. All five raw copies differ from the reviewer template only in the slot lines (plus the code-graph block inside the diff slot), and their hashes match the file names.

**Constraints**

- **Held:**
  - Only the listed files changed.
  - The guard refuses no less, since both changes only add refusals. I timed the untested backslash-continuation replacement on 64,000 characters at 0.03 s.
  - No test was deleted or loosened.
  - Nothing under `.claude/` shows as changed, and nothing is committed.
  - No retry ladder ran.
- **Violated:** the evidence owner (the issue above).

**Notes (not blocking)**

- Line 36 of the design still says "versions 6 to 8 are at the end".
- The design says "a pipe into head", but only `head`, `head -n N` and `head -N` pass.
- `t2-green-first.md` records a speed-test failure. It is not cited, and the later run passed.

I ran no tests, lint or sync, did not hash the raw test logs, and did not verify the coordinator's messages about the eighth test file.
