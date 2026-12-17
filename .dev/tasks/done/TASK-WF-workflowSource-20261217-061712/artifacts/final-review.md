FINAL: pass

Fresh reviewer (reflect-reviewer subagent, read-only) verdict for the managed archive gate. The reviewer had no Write tool, so the orchestrator saved its returned text here. State digest at review: 0d7491e489b8acdccd2662baf34eee300794466de9d9654000d23763663e2216 (unchanged when re-run after the review).

## AC table

| AC | Result | Evidence |
|---|---|---|
| T1.AC1 | met | artifacts/t1-fail-first.log:38-45 (7 FAILED); tests/skills/test_release_protocol.py:2376-2487 |
| T1.AC2 | met | assert_open_only_wrote_its_own_checkout in all 6 new tests (test_release_protocol.py:2414, 2425, 2440, 2460, 2473, 2487); helper at :2032-2045 rejects --force and -f |
| T1.AC3 | met | pinned tests intact (:2299, :2490, :2517); suite passes at artifacts/t6-final-checks.log:4 |
| T2.AC1 | met | t6-final-checks.log:4 (311 passed); tests at :2376-2487 |
| T2.AC2 | met | only worktree remove (release.sh:617), prune (:664), add (:737) and list; no --force or -f |
| T2.AC3 | met | release.sh:638-641 comment names own older leftover checkouts and folder=<holder> |
| T3.AC1 | met | t3-fail-first.log:12-17; test at test_release_protocol.py:4432-4451 |
| T3.AC2 | met | only a test added; wave 5 test at :4424-4429 intact |
| T4.AC1 | met | SKILL.md:38 and :155; t6-final-checks.log:4 |
| T4.AC2 | met | wave 5 header SKILL.md:38 unchanged; result block and Return contract (:116-144) untouched |
| T5.AC1 | met | t5-fail-first.log:10-16; test at test_release_protocol.py:4454-4474 |
| T5.AC2 | met | only a test added |
| T6.AC1 | met | SKILL.md:23, 46, 76, 82, 99; t6-final-checks.log:4 |
| T6.AC2 | met | DONE row (SKILL.md:23) has no "outside `TAGGED`"; command release.md has no gh issue close or comment; result block untouched |
| T6.AC3 | met | t6-final-checks.log:4 (311 passed), :7 (lint passed), :12 (verify-sync in sync) |

## Constraints at the end state

All held: three files only, no `.claude/` hand edits; fail-first logs saved; new tests read only tracked files; worktree_remove unforced; existing pins pass; small local SKILL.md edits, result block and Return contract untouched; the DONE go fix touches five places (23, 46, 76, 82, 99) with the T6 attempt-1 extra edit at line 15 gone; no em or en dashes; no hardcoded src/superclaude/ path added to an installed primitive. Staging could not be checked by the reviewer (no git); the orchestrator checked it separately.

## Saved prompts

All T1 to T6 attempt-1 prompts and the T6 attempt-2 prompt match the reviewer template outside the filled slots. T6 attempt-1 handling is right (review-1.md F1.1, probe-1-1.md, prompt-2-1.md re-check).

## Clause at SKILL.md:82 ("the GitHub release when it is missing")

True. release.sh never reads or creates a GitHub release; in DONE, `release.sh tag` only prints already_final (release.sh:921-925). The DONE row (SKILL.md:23) already says wave 4's typed `gh release create` line comes first when the release is missing; the go prompt already lists "create the GitHub release" (SKILL.md:65).

## Substantive fix (skeptic read)

cmd_open (release.sh:683-731): FOLDER_PREFIX in one variable (:621), used at :683 and in own_leftover (:626). A holder is own only if its name starts with the prefix and its parent equals dirname of the folder (the resolved temp root). The first loop stops at any foreign holder with folder=<holder> before anything is removed. The second loop removes each own leftover with the unforced worktree_remove; a dirty one stops checkout_failed, a caller inside it stops inside_checkout. merge_back_done removes this version's own folder before returning. It never removes a checkout it does not own and never forces. The 7 new or changed tests fail on the old code (t1-fail-first.log).

## Findings (all notes; chk=n,n,n,n each, so none block)

- F1 at=src/superclaude/skills/sc-release-protocol/SKILL.md:46 chk=n,n,n,n: the DONE go sentence is the third sentence of wave 6 and reads "is closed" instead of "is already closed". It is still ahead of the first `gh issue comment <parent>` and `gh issue close`, which is what the T5 test and the plan check.
- F2 at=src/superclaude/skills/sc-release-protocol/scripts/release.sh:639 chk=n,n,n,n: comment says "wanted branch" where "head branch" is meant. Wording only.
- F3 at=src/superclaude/skills/sc-release-protocol/SKILL.md:46 chk=n,n,n,n: wave 6 says "nothing left to ask" when the parent is closed and no row issue is open; if the GitHub release were also missing, line 82 would put its creation under the go. Needs the release deleted after a fully completed run, not a real flow, and the plan's own sentence is worded this way.

No defect that blocks remains. The reviewer did not re-run anything; it took the 311 total from t6-final-checks.log at face value.
