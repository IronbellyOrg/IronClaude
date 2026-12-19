<!-- Provenance: produced by /sc:adversarial (Mode A, Step 5 merge) -->
<!-- Base: Variant 2 (reviewer-2 card, qa, haiku class), variant-2-original.md -->
<!-- Incorporated: Variant 1 (reviewer-1 card, analyzer, sonnet class); Variant 3 (reviewer-3 card, refactorer, opus class); debate-transcript.md; invariant-probe.md -->
<!-- Refactor plan: refactor-plan.md, Changes 1-12 applied in order -->
<!-- Merge date: 2026-12-03 -->

# Review card: unified verdict (three reviewer cards merged)

<!-- Source: Base (original, modified): header rebuilt per refactor-plan.md Change 12 -->
- Plan under review: /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md (cited as plan:N), against its source.md (cited as source.md:N). `test:N` means tests/skills/test_closeout_protocol.py:N.
- Scope: UC-1 pre-execution plan review; no implementation diff supplied.
- Reviewers merged: reviewer 1 (analyzer, sonnet class), reviewer 2 (qa, haiku class, the base), reviewer 3 (refactorer, opus class).
- Method: three reviewer cards debated; nothing run. The orchestrator verified the cited lines by reading the files. Git root-commit behaviour (a root commit prints nothing for `diff-tree` without `--root`) comes from the git 2.47.3 manual, not from a run.
- Debate record: base Variant 2; convergence 100% (16 of 16 points) after the invariant gate; B1 from all three cards with the repair from the debate (V2 and V3, Round 2); B2 from the invariant probe (INV-001, unanimous); M1 from V1 and V3 plus INV-008; M2 from V2, regraded; M3 from V3 plus INV-011; notes from V1, V2 and V3.

## Findings

<!-- Source: Base table structure; row provenance is in each id cell -->
| id | file:line it rests on | finding | grade | plan edit / evidence |
|---|---|---|---|---|
| B1 <!-- Source: Base finding 1 (modified); V1 finding 1; V3 finding 1; debate C-001, X-002, A-001, A-002, A-003; INV-002, INV-006, INV-009 --> | plan:50, :53, :54, :86, :89; source.md:12, :30; branch-landed.sh:151, :183, :189-198; test:383-395, :580-590, :621, :636 | Test 5 (lost-file squash, commits=100, expects match=unchecked) cannot pass after Task 5, and it is the only test for source.md:30. Today it passes because `same_sets 100` reads `merge~100...head` (branch-landed.sh:151, :191), which fails. After Task 5 the walk (plan:86) compares pair 0, `squash (#N)` (test:636), with `pr N commit 1` (test:621): unequal, so rebase_pairs returns 1 and match stays differs. Task 2's "After Task 5 the same command passes" (plan:54) and Task 5's t5-green.log (plan:89) fail as written. The recording git wrapper cannot inject a failed read today: it fakes only `remote get-url` (test:383-395). Rejected repairs: (a) "Task 5 reads every pair first and a failed call wins" contradicts source.md:12 and the chosen design (tier2-root-cause-analyst-hypothesis.md:39), and is unsafe: it turns a proven differs into unchecked, which under D17 (docs/designs/sc-closeout.md:73) lets the writes go ahead for a squash that lost a file. (b) "Early pairs match and a later read runs past the root" cannot work: every first-parent walk reaches the root commit "base" (test:580-590), whose `diff-tree -s` prints nothing without `--root`, so the pair is empty and the walk returns 1 before any read can fail. | Blocking (Decision) | Edit at plan:30, :50, :53, :86 (see "Blocking findings and plan edits"). Sufficiency trace (INV-009): on the three-commit rebase setup the first try gives differs (branch-landed.sh:183); ncommits 3 is above 1, so the retry runs; pair 0 is equal (cherry-pick keeps time and subject, test:654); the read of `head~1` fails through the switch, so rebase_pairs returns 2 and match=unchecked; `_expect_line` reads stdout only (test:807-813); `_check_git_calls` accepts a logged `diff-tree` with `--no-renames` (test:775-776). Named falsifier: an implementation that spells the revision other than `"${head}~${i}"` leaves the switch inert and the test reads `same`, so it fails loudly, never falsely green. The switch is set only in test 5 and setup uses real git (test:546-557), so Tasks 2-4 and the 8-call count are untouched. Fallback if the plan must keep "the fifth passes today": the same switch matching `{head}~0` on the lost-file squash setup. |
| B2 <!-- Source: invariant-probe.md INV-001; invariant-response round (unanimous ACCEPT); INV-008 --> | plan:42, :48, :53; source.md:29; test:612-637 (:621); branch-landed.sh:150-172 | source.md:29 requires the equal-subject squash case "so the identity check is shown to be load-bearing"; plan:48 claims test 4 "shows the identity check uses the author time as well as the subject". On the planned lost-file setup (plan:42), a subject-only identity check returns 1 at pair 1 (the base commit's subject against `pr N commit 0`, test:621), gives differs, and passes all five tests. The required demonstration is absent in substance. | Blocking (Missing) | Edit at plan:48 (see "Blocking findings and plan edits"); needs M1's per-call date. Subject-only trace with the fix: the base commit carries the subject `pr N commit 0`, so a subject-only script finds pairs 0 and 1 equal and runs same_sets 2: held `merge~2...head` = {old.txt, keep.txt}, merged net `diff-tree merge~2 merge` = {old.txt, keep.txt}, so it prints `same` and the test catches it. A subject-plus-time script: pair 0 time differs, so differs (the test passes). Today's script: `same`, so the red expectation at plan:53 still holds. |
| M1 <!-- Source: V1 finding 2; V3 finding 2; INV-008 --> | plan:30, :48; test:454, :535, :546-557, :626-637 | Test 4 needs a squash commit with a chosen subject and author time, but Task 1 adds only `drop`. `squash` hard-codes `squash (#{number})` and has no date parameter (test:626-637); `Scratch.git` takes no per-call env (test:546-557); `extra_env` leaks into every later call (test:454, :535, :550), so setting the date there before `pr_branch` gives every commit the same time and test 4 checks nothing. | Medium | Task 1 (plan:30) also adds `message=` and `author_date=` keyword arguments to `squash` (and per-commit dates in `commit_files` or `pr_branch` if B2's fix needs them), applied only to that call. |
| M2 <!-- Source: Base finding 2 (regraded from Blocking (Missing); V2 conceded in Round 2); V2 Round 2 CI evidence; INV-012 --> | source.md:34; coverage-matrix.txt:19-20; plan:125-128; Makefile:48-50; .github/workflows/test.yml:100-106; pyproject.toml:55, :210-218 | "No new lint or type errors" is not verified. The matrix has no row for it (coverage-matrix.txt:19-20 end at source lines 32 and 33). `make lint` is architecture lint plus `ruff check .` (Makefile:48-50); CI also runs `ruff format --check src/ tests/` (test.yml:104-106), which no task runs; mypy is a dev dependency (pyproject.toml:55) configured at :210 with untyped defs allowed (:214) and run by no make target or CI job. Medium because no decision, required behaviour or acceptance check rests on it, and CI catches a format slip at PR time. | Medium | Add to Task 8 (plan:127) `uv run ruff format --check src/ tests/` and, before and after the change, `uv run mypy tests/skills/test_closeout_protocol.py` with "no new errors". |
| M3 <!-- Source: V3 finding 5 (regraded from Note); INV-011; invariant-response round --> | docs/designs/sc-closeout.md:332; source.md:21; plan:123, :126 | Line 332's second phrase, "A `reopened` time after the comment: the item is `escalated why=reopened`", is the operative comparison rule, and source.md:21 asks line 332 to say "at or after". plan:123 names line 332 only by its first phrase, and the plan:126 grep pattern ("later than") cannot catch "after the comment", so Task 8 can pass with the rule unchanged. | Medium | plan:123 names both phrases of line 332; plan:126 greps for "later than that comment" and "time after the comment" with zero hits expected. |
| N1 <!-- Source: V3 finding 3 --> | docs/designs/sc-closeout.md:77, :429 | D21 (line 77) and line 429 say "a `reopened` event after the note": real-world wording that stays true in substance. | Note | Optional precision: "at or after". |
| N2 <!-- Source: V3 finding 4 --> | docs/designs/sc-closeout.md:617; plan:126 | Row 24 (b), "later than the marker comment", correctly describes the existing strictly-later test; it only makes a bare "later than" grep ambiguous. | Note | Optional: add a row-24 entry for the new equal-second test. |
| N3 <!-- Source: V3 finding 6 --> | docs/designs/sc-closeout.md:632 | U2 says "the second try (`K` = number of commits) gives `same`", which is stale after the identity gate. | Note | Optional wording update. |
| N4 <!-- Source: V1 finding 5 --> | plan:126 | Task 8's grep has no concrete pattern, so it cannot reliably fail. | Note | Folded into M3's edit. |
| N5 <!-- Source: Base acceptance assessment; V1 finding 3; V3 finding 7; debate C-005 --> | plan:53, :60, :70, :89, :90, :95 | plan:89 "(if Task 6 is done)" is never true at Task 5 (Task 6 follows, plan:95). The Task 2 `-k` filter (plan:53) selects neither the Task 3 test (plan:60) nor the Task 4 test (plan:70); plan:90's `-k "truth"` does pick up the Task 4 test. | Note | Wording only. |
| N6 <!-- Source: Base finding 4 --> | plan:97; source.md:13, :18, :33 | Task 6 also edits the reopen_guard comment while source.md:18 says "line 387 only"; source.md:33 limits change by file. Explanatory text only. | Note | None required. |
| N7 <!-- Source: Base finding 3 --> | coverage-matrix.txt:2-22; source.md:20, :49; plan:110-115 | Two requirement spans have no matrix row: source.md:20 (second plugin copy, delivered by Task 7, plan:110-115; traceability only) and source.md:49 (downstream stages must not turn a blocked or advisory closure green; no task carries it, no actual override established). | Note | None required. |
| N8 <!-- Source: V1 finding 4 --> | test:621, :651-655 | R1: that GitHub's rebase merge keeps `%at` and `%s` is unobserved; the failure direction is differs, which escalates and writes nothing. | Note | Not a plan defect. |
| N9 <!-- Source: V1 finding 4; V1 cross-checks; V3 findings 8, 9, 10 --> | plan:30, :40, :110-115; test:584-588, :744-746; tests/commands/test_closeout_command.py:135-152 | R2 is not a hazard (the PR commits have distinct subjects). R3 holds (old.txt is in the base, test:584-588; `git checkout HEAD -- path`). R4 cannot fail (fresh Scratch per test, test:744-746). R5 is handled (`cp -p`, `cmp`, test_closeout_command.py:135-152). | Note | None required. |
| N10 <!-- Source: INV-005 --> | plan:40; test:963 | plan:40 says the file uses PR numbers 41 to 51; test:963 also uses `add_pr(52, ...)`. Harmless (each test has its own scratch directory). | Note | Optional: say 41 to 52. |
| N11 <!-- Source: INV-007 --> | plan:86; test:807-813 | plan:86 does not say the identity call discards stderr; stdout-only assertions make it harmless. | Note | Optional wording. |

<!-- Source: refactor-plan.md Change 10 and Change 11 (confirmations); V1 cross-checks; V3 call-count check; INV-004, INV-010 -->
Confirmed, no finding:
- Task 4's count of 8 diff-tree calls: 1 first try + 6 identity reads (two per commit, three commits) + 1 net comparison (V1, V3; today's test pins 1 + 3 at test:876). An off-by-one loop fails Task 4 either way (INV-004).
- Task 6 scope: settle.sh:360 stays strict, line 387 changes, reopen_guard (settle.sh:376) has one caller.
- Task 6's `== "$MARK_AT"` with a quoted right side is a literal compare; both times use the settle.sh:379 format.

## Coverage slice verdicts

<!-- Source: Base (original, modified per refactor-plan.md Change 11) -->
All six originally unmapped rows (INF-008, 010, 012, 017, 019, 020) are substantively covered: INF-008 Task 7, INF-010 Tasks 2 and 3 before 5 and 6 (Task 4 another red check), INF-012 Tasks 3 and 6, INF-017 Tasks 5, 6 and 7, INF-019 Constraint 1, INF-020 Constraint 3 and Task 8. INF-001, 003, 004, 005, 006, 007, 009, 011, 013, 014, 018, 021: confirmed covered (INF-002 is specified principally in Task 5). INF-015 (test 4): covered in intent but not delivered, because a subject-only check passes it (B2). INF-016 (test 5): not delivered, because the planned fixture never reaches a failed identity read (B1). The real matrix-row gaps are INF-015 and INF-016 despite their automatic "covered" match.

## Acceptance-check assessment

<!-- Source: Base (original, modified per refactor-plan.md Change 11) -->
- Task 1: observable and capable of failure; it must also carry B1's wrapper guard and M1's `squash` arguments.
- Task 2: observable, but blocked by B1 (the fifth test cannot pass after Task 5) and B2 (the fourth test cannot fail for a subject-only check).
- Task 3: observable and capable of failure.
- Task 4: exact call count (8, confirmed 1 + 6 + 1) and retained range assertion.
- Task 5: capable of failure, but inherits B1 through t5-green.log (plan:89); the "(if Task 6 is done)" wording and the `-k` filter are N5.
- Task 6: capable of failure; scope confirmed (settle.sh:360, :387; reopen_guard at :376 called once).
- Task 7: capable of failure.
- Task 8: does not run the format or type check (M2), and its grep cannot catch line 332's operative phrase (M3).

## Adherence summary

<!-- Source: Base (original, modified so its counts match the merged findings) -->
Matrix units audited 21; substantively covered 19; delivery gaps 2 (INF-015, INF-016); additional spans outside the matrix 3 (source.md:20, :34, :49); findings: Blocking 2, Medium 3, Note 11; Regression findings 0.

## Best-practice grade

<!-- Source: Base (original); V1 and V3 gave the same grade -->
3 out of 5.

## Verdict

<!-- Source: Base (original, modified per refactor-plan.md Change 12) -->
FAIL

B1 and B2 are Blocking. No commands or tests were run and no files changed; runtime outcomes are traced by hand and unverified.

## Blocking findings and plan edits

<!-- Source: refactor-plan.md Changes 1 and 2 -->
**B1: Test 5 cannot pass after Task 5, so the only test for source.md:30 does not test it.**

- plan:30 (Task 1): append "Also add to GIT_WRAPPER (tests/skills/test_closeout_protocol.py:383-395) one guard after the logging line (:385) and before `exec` (:394): when `FAKE_GIT_FAIL_REV` is non-empty, the call is `diff-tree` and one argument equals `$FAKE_GIT_FAIL_REV`, exit 1."
- plan:50: replace the paragraph with "The fifth test is test_truth_retry_that_cannot_read_the_commits_is_unchecked: it builds the three-commit rebase setup of test_truth_rebase_merge_needs_the_second_try (the base moves on, then rebase_merge(number)), records commits=3, runs `scratch.run(BRANCH_LANDED, "<number>", env=scratch.env(FAKE_GIT_FAIL_REV=f"{head}~1"))` and expects match=unchecked: pair 0 is equal and the read of the pull request commit head~1 fails, so rebase_pairs returns 2." This drops "commits=100 ... runs past the root".
- plan:53: change "and the fifth passes" to "and the fifth fails with match=same".
- plan:86: add "Walk i from 0 upward. A failed call returns 2 at once; an empty or unequal pair returns 1 at once; never read further pairs to let a later failure override an unequal pair."

**B2: Test 4 cannot show that the identity check depends on the author time (source.md:29).**

- plan:48: add "Commit the base commit that changes old.txt with the subject `pr <number> commit 0`. Give the squash commit the subject `pr <number> commit 1` and an author time pinned for that call only, different from the pull request's newest commit; pin the pull request commits' times per commit too, never through a lasting `extra_env`. On this setup a subject-only identity check would print match=same, so the test fails unless the author time is compared." This edit relies on M1's `message=` and `author_date=` arguments at plan:30.
