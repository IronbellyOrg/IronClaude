# Review card: reviewer 3 of 3 (returned by reflect-reviewer, persisted by the orchestrator)

persona: refactorer
model_class: opus
model: opus alias (ANTHROPIC_DEFAULT_OPUS_MODEL=claude-gw-tier1a[1m])
self-reported confidence: 0.85 (finding 1 traced by hand, not run)

## Findings

| # | file:line | finding | grade | evidence |
|---|---|---|---|---|
| 1 | plan:50, :54, :86, :89 | The fifth test (`cannot_read_the_commits`) goes red after the fix. It reuses the lost-file squash setup with `commits=100`; there the first identity pair (i=0) already differs (`squash (#N)` is not `pr N commit 1`). A `rebase_pairs` that checks one pair at a time returns 1 at the first unequal pair, giving `differs`, not `unchecked`, before any call runs past the root commit. Task 2 ("After Task 5 the same command passes") and Task 5 (`t5-green.log`) would fail as written. The only way out is for the executor to read all identity lines before comparing so that a failure wins; Task 5 does not say that and neither does the spec. The spec also asks for "a pull request commit that cannot be read", which this setup never reaches. Fix: say in Task 5 that every pair is read first and a failed call wins over an unequal pair, or pick a setup where the early pairs match and a later call fails | Blocking (Decision: the test 5 setup makes the plan's own Task 2 and Task 5 acceptance checks fail under the loop described at plan:86 and source.md:12) | plan:50, :86; source.md:12; test_closeout_protocol.py:636 (`squash (#{number})`), :621 (`pr {number} commit {index}`), :383-394 (the recording git cannot inject a failure) |
| 2 | plan:30, :48 | Hidden helper dependency: the fourth test needs a squash commit with a chosen subject and a chosen GIT_AUTHOR_DATE; Task 1 only adds `drop`; `Scratch.squash` has no message or date parameter and `Scratch.git` takes no env argument. Task 2 would have to extend the helper without a step or acceptance check for it | Medium: unplanned helper change inside Task 2 | test_closeout_protocol.py:626-637, :546-557; plan:30 |
| 3 | docs/designs/sc-closeout.md:77, :429 | Two design-doc statements of the reopen rule are not in Task 8: D21 (line 77) and section 7 (line 429) say a "reopened event after the note" escalates; at one-second resolution they disagree with the new "at or after" sentence | Note: outside the spec's line list | sc-closeout.md:77, :429 |
| 4 | docs/designs/sc-closeout.md:617; plan:126 | Task 8's grep check is ambiguous: test-plan row 24 (b) at line 617 says "later than the marker comment" (correct for the existing test) and a literal grep for "later than" hits it; row 24 has no entry for the new equal-second test | Note | sc-closeout.md:617 |
| 5 | docs/designs/sc-closeout.md:332 | Line 332 has two stale phrases: "later than that comment" and "A reopened time after the comment"; Task 8 quotes only the first | Note: wording | sc-closeout.md:332 |
| 6 | docs/designs/sc-closeout.md:632 | Unverified item U2 still describes the second try only as "K = number of commits" without the identity gate; Task 8 corrects lines 284 and 296 but not this row | Note: wording | sc-closeout.md:632 |
| 7 | plan:89 | Task 5's acceptance says Task 3's test passes "if Task 6 is done"; Task 6 always runs after Task 5, so the condition is never true there | Note: confusing wording; ordering is correct | plan:89, :93-95 |
| 8 | plan:40 (R4) | R4 cannot cause a failure: every test gets a fresh `Scratch(tmp_path)` and PR 41 is already used in two tests | Note | test_closeout_protocol.py:744-746, :827, :3721 |
| 9 | plan:30 (R3) | R3 holds for every planned setup: `git checkout HEAD -- path` fails only when the path is missing from HEAD; every planned drop is old.txt, which the base creates; a one-line docstring stating the precondition would help | Note | test_closeout_protocol.py:584-588; plan:42 |
| 10 | plan:110-115 (R5) | R5 is handled: `cp -p` plus the `cmp` and executable checks match the mirror test; Task 6 runs only test_closeout_protocol.py, which does not read plugins/ | Note: ordering is sound | test_closeout_command.py:135-152 |

Stale-wording search with no gap found outside the plan's named lines: src/superclaude/skills/sc-closeout-protocol/ (SKILL.md, refs/settle.md, refs/done-check.md: generic "reopened after its note", still correct); branch-landed.sh lines 30, 155, 189 (all named in Task 5); settle.sh (no comment states the strict rule beyond line 387); tests/ (the only stale count is test_closeout_protocol.py:876, which Task 4 changes); docs/user-guide/commands.md:398 (generic).

Call-count check: after the fix the rebase test records 1 + 6 + 1 = 8 diff-tree calls and the merge-commit test still records 1; both match Task 4.

## Coverage slice verdicts

INF-008 confirmed covered (Task 7, plan:110-115). INF-009 confirmed covered (Task 8, plan:123; findings 3 to 6 add stale wording outside the lines). INF-010 confirmed covered (Tasks 2, 3, 4 with red logs saved before Tasks 5 and 6; finding 1: the extra unchecked case will not go green). INF-012 confirmed covered (Task 3; fixtures at test_closeout_protocol.py:1092, :1103, :2052-2054). INF-013 confirmed covered (Task 1; finding 2: the subject and author-date support for the fourth test is missing). INF-017 confirmed covered (Task 5 `-k truth`, Task 6 full file, Task 7 two files). INF-018 confirmed covered (Tasks 7 and 8). INF-019 confirmed covered (Constraint 1, plan:19). INF-020 confirmed covered (Constraint 3, plan:21; the settle.sh line numbers it lists were not re-read). INF-021 confirmed covered (plan:19).

## Best-practice grade

3 out of 5.

## Verdict

FAIL. Finding 1 is Blocking (Decision). Fix by changing one sentence in Task 5 or Task 2: Task 5 states that `rebase_pairs` reads every merge-side and pull-request-side identity line before comparing any pair, so a failed call (return 2) wins over an unequal pair (return 1); or Task 2 gives test 5 a setup where the early pairs match and a later pull-request-side read fails. Also make Task 1 add `message=` and author-date support to `squash`. No test or git command was run; red/green results and the 8-call count are traced by hand.
