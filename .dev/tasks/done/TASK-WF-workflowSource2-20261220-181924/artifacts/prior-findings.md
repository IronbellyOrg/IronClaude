review: 3 of 4

<!-- Re-review of TASK-WF-workflowSource2-20261220-181213 by a reflect-reviewer agent (sonnet), read-only; saved verbatim by the coordinator. Baseline: .dev/tasks/archive/TASK-WF-workflowSource2-20261220-171408/TASK-WF-workflowSource2-20261220-171408.md. Prior: .dev/reflect/pre-workflowSource2-20261220171904/REPORT.md. Diff: diff-w.txt beside this file. -->

## Step 1: Evidence block

The changed lines are those of `diff-w.txt` in this folder (9 hunks: the slug line 6; line 64, Task 4, D-005; line 72, Task 4, D-001; line 87, Task 5, D-004; line 102 added, Task 6, D-006; line 137, Task 8, D-002; line 145, Task 9, D-003; line 182, Task 12, D-006; line 190, Task 12, D-007). The reviewer copied each hunk's BEFORE (baseline) and AFTER (candidate) lines verbatim; they are byte-identical to `diff-w.txt`, so they are not repeated here.

## Prior-finding table

| Prior | Status | Why (checked against the AFTER text and the repository) |
|---|---|---|
| D-001 | resolved | The AFTER text (candidate line 72) puts `live-session.sh` before `scripts/record.sh`, so the loop ends `scripts/record.sh scripts/build-template.sh`. The test asserts `files[-2:] == ["scripts/record.sh", "scripts/build-template.sh"]` (`tests/skills/test_release_testing_build_template.py:1770`). The second check there (`:1772-1777`) only needs every on-disk script to be in the loop, and it is. `docs/testing/release/G01-routing-help.md:68` is the loop the plan edits. The cited test line moved from 1762 to 1770 and is now correct. |
| D-002 | resolved | The grep is now `'\[PERSON\]\|...'`. In `docs/testing/release/G01-routing-help.md` the only plain `PERSON` outside Step 13 is `~/.claude/PERSONAS.md` on line 28, which no longer matches. Line 206 (`[PERSON]` in the heading) and line 210 (the "sandbox repository on the person" text) are both rewritten by Task 8. |
| D-003 | resolved | Task 9 now also drops "or is a person's step" from line 5 and the closing sentence of line 305. Case-insensitive grep of `G06-pr-git-closeout.md` shows `person` only on lines 5, 17, 171, 295, 297 and 305. Lines 5, 17, 171, 295 and 305 are all covered. Line 297 ("the person's GitHub login") does not match `person's step` and sits in the Step 5 body the task replaces. Task 9's grep `"PERSON\|person's step"` can pass. No test pins the dropped G06 phrases (grep of `tests/` finds `person's step` only at `test_release_testing_protocol.py:1034`, which Task 5 deletes). |
| D-004 | resolved | Task 5's delete list now includes `test_release_testing_protocol.py:1048-1051`, the assert on "A `live` row waits for the ending line of the build of the head it runs on". The two phrase pins in the loop above it (`:1043-1047`) stay. The function stays valid after the deletion. |
| D-005 | resolved | The plan keeps only `usage_error` from `common.sh` (exit 2, `USAGE_LINES`, `common.sh:71-75`). The script reads its own flags (`--shell` takes none) and prints its own `LIVE refuse` line with exit 1. This matches `parse_flags`, which stops on unlisted flags (`common.sh:92-93`) and needs a value per flag (`:106`). It also matches `refuse`, which prints `REFUSE` (`:78-80`). Every sibling script sources `common.sh` and sets `USAGE_LINES` after it (for example `run-test.sh:35`), so the pattern holds. |
| D-006 | resolved | A new Task 6 bullet runs one `check` per reused block after every `ready`, with the real HOME and never inside `run-test.sh`. Task 12 now makes `/tmp/d05` that way and checks `real.cksum` has 5 lines. `D05-routing-core-files-issue-templates.md:108` writes `real.cksum` from 5 files, so the count of 5 is right. D05 Step 5's own guard (`:97`) refuses an existing `/tmp/d05`, which the "every `ready` empties `/tmp`" premise handles. One new gap in the same bullet is F1. |
| D-007 | resolved | Task 12's acceptance now reads `LIVE idle` after each `send` except the `/exit` `send` of G01 Step 8, which ends `LIVE exited`. This fits D05 Step 8 (`D05-...md:174-175`) with a start line ending `; exit`. |

## New findings

### F1. Medium (non-blocking): the new reuse bullet runs G02 Step 3 and G04 Step 3 as two independent blocks, but both build `/tmp/d06`

- origin=changed (the added Task 6 bullet, candidate line 102)
- The bullet says "one `check` per reused block" for G02 Step 3 and G04 Step 3.
- The reused Do block begins with `[ ! -e /tmp/d06 ] || { echo "remove /tmp/d06 first"; false; }` (`docs/testing/v5.0.0/user/D06-plan-implement-review-cap.md:70`).
- `docs/testing/release/G04-troubleshoot-analyze.md:55` says the opposite: "if the G02 run left `/tmp/d06` in place, use that same fixture and do not recreate it".
- An implementer who follows the bullet literally runs both blocks after each `ready`. The second `check` prints "remove /tmp/d06 first" and ends `LIVE check exit=1`. The fixture is intact, so nothing is lost, and no plan acceptance check fails. Task 12 proves only G01, G06 and A5.
- This is not blocking: the plan keeps the shared-folder section ("G02 then G04") and the step file states the rule. It is worth one clause: "G04 Step 3 is skipped when G02 Step 3 ran in the same pass".

### F2. Note (non-blocking): "`send` twice" for G01 Steps 9 to 11 leaves the `/exit` typed at the end of Step 11 unplaced

- origin=changed (the D-007 exception names only the Step 8 `/exit`).
- `D05-...md:222` also lists `/exit` after the Step 11 request.
- If a run types it with `send`, that `send` ends `LIVE exited`, not `LIVE idle`, and the acceptance wording has no exception for it. "Send twice" plus `close` reads as leaving it out. One sentence would remove the doubt.

No blocking finding is open. The wording problems in the baseline-vs-candidate diff are limited to F1 and F2.

## Follow-up candidates (Medium and minor; none fail the review)

- F1 (above): the `/tmp/d06` clash between the G02 and G04 reuse blocks.
- F2 (above): the Step 11 `/exit`.
- origin=unchanged, carried from the prior report: D-008 (no SKIP-on-login rule for G01 Step 8), D-009 (`SKILL.md:82` still makes a live row wait for the build, with the pin at `test_release_testing_protocol.py:1344-1346` kept), D-010 (Task 12 picks "the newest staging commit that has one" and checks `head=` against "the version's commit"), D-011 (G01 Step 8's shell has no registered folder), D-012 (`close` on an already-exited terminal is unspecified, which matters now that Step 8 must end `LIVE exited` and still `LIVE closed`), D-013 (the `sessions_open` guard sees one host only) and the notes D-014 to D-017. All of these are still present in the candidate text. This review did not re-grade them.
- origin=unchanged: `.dev/issues/1479/design.md` still says the presence loop gains the script "after `scripts/build-template.sh`" (design.md:79) and lists only three pins to delete (design.md:90). The plan states it builds "exactly" that design (candidate line 15 and line 20). The plan's Task 4 and Task 5 now override the design explicitly with the review ids, so following the plan passes its checks. Prior recommendation R-002 (update design.md) is still open and is a Medium.
- Note: the plan quotes review ids (`D-001` to `D-007`) inline. The source file uses `D-001` to `D-021` for different findings, so readers may confuse the two. This is form only.

verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Coverage

- Covered: all 9 changed hunks in `diff-w.txt` (the slug line, D-005, D-001, D-004, D-006 twice, D-002, D-003 and D-007) and the seven prior blockers.
- Verified against repository files: `tests/skills/test_release_testing_build_template.py:1750-1790`, `tests/skills/test_release_testing_protocol.py:1020-1100`, `tests/skills/test_release_testing_e2e_install.py:835-870`, `docs/testing/release/G01-routing-help.md` (the `PERSON` and reuse lines and the loop at `:68`), `docs/testing/release/G06-pr-git-closeout.md` (every `person` line), `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:60-180` with the `USAGE_LINES` and `common.sh` sourcing lines of every sibling script, `D05-routing-core-files-issue-templates.md`, `D06-plan-implement-review-cap.md`, `G04-troubleshoot-analyze.md:55` and `.dev/issues/1479/design.md`.
- Not covered: the full candidate beyond the changed hunks, and every prior Medium or Note beyond a presence check. No commands were run. `scripts/run-test.sh` and `docs/testing/release/G02-plan-implement.md` were not read in full; the `NOBLOCK` behaviour for reuse entries was taken from the prior report.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "one `check` per reused block, with the workspace's real HOME and never inside `run-test.sh`", "refs": ["D-006"], "claim": "Running every reused block includes both G02 Step 3 and G04 Step 3, whose D06 Do block refuses when /tmp/d06 exists, while G04 line 55 says to reuse the fixture, so the second check ends exit=1 (no data lost, no plan check fails)."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`LIVE idle` after each `send` except the `/exit` `send` of G01 Step 8, which ends `LIVE exited` (D-007)", "refs": ["D-007"], "claim": "The exception names only the Step 8 /exit, and a typed /exit at the end of G01 Step 11 is not placed (send twice plus close implies it is left out)."}
{"prior": "D-001", "status": "resolved"}
{"prior": "D-002", "status": "resolved"}
{"prior": "D-003", "status": "resolved"}
{"prior": "D-004", "status": "resolved"}
{"prior": "D-005", "status": "resolved"}
{"prior": "D-006", "status": "resolved"}
{"prior": "D-007", "status": "resolved"}
```
