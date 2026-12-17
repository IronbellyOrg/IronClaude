# Refactoring Plan

## Overview
- Base variant: Variant 2 (variant-2-original.md, reviewer-2 card, qa, haiku class)
- Incorporated: Variant 1 (analyzer), Variant 3 (refactorer), debate outcomes (debate-transcript.md), invariant probe (invariant-probe.md)
- Output: merged-output.md = one unified review verdict card on the plan TASK-WF-remediationSourc-20261203-082653.md (plan:N) against source.md (source.md:N)
- Planned changes: 12
- Overall risk: Medium (findings regraded; one new Blocking finding)
- Grade rule (from the invocation): `Blocking (Decision|Missing|Safety)` only when correcting the plan would change a named decision, required behaviour or acceptance check the plan rests on, a required step is absent in substance, or following the plan would lose data or break a safety boundary; real weaknesses nothing rests on are `Medium`; wording, form or style are `Note`.
- Required form: every finding keeps its plan or source file:line; card ends with PASS or FAIL and a list of Blocking findings, each with the concrete plan edit.

## Orchestrator-verified evidence the merge may cite

- branch-landed.sh:150-172 (files_held, files_merged, same_sets), :183, :189-198 (retry); settle.sh:20-22, :376-392 (reopen_guard, line 387), :360; :799-802 (differs gate).
- tests/skills/test_closeout_protocol.py: GIT_WRAPPER :383-395 (logs at :385, `exec` at :394, fakes only `remote get-url`); `Scratch.extra_env` :454, merged at :535 and used by `Scratch.git` at :546-557 (real git, not the wrapper); `Scratch.run(env=...)` :559-576; base commit :580-590; `pr_branch` subjects `pr {number} commit {index}` :612-624 (:621); `squash` hard-codes `squash (#{number})` :626-637 (:636); `rebase_merge` :651-655; `_check_git_calls` :764-780; rebase test :862-878 (count at :876); `add_pr(52, ...)` :963.
- git 2.47.3 manual (`git help -m diff-tree`): `--root` needed to show the initial commit; `--always` needed to show a commit with an empty diff. Plan:86's call passes neither, so a root commit prints nothing. Captured: a two-parent merge prints '' (troubleshoot tier2-observation-variant.md:9).
- docs/designs/sc-closeout.md:73 (D17) and :286: `same` and `unchecked` change nothing; only `differs` stops writes. Chosen root-cause card tier2-root-cause-analyst-hypothesis.md:39: "Unequal pair ends the retry (differs); a failed call gives unchecked."
- Makefile:48-50 (`make lint` = lint-architecture + `uv run ruff check .`); .github/workflows/test.yml:100-106 (CI runs `ruff check src/ tests/` and `ruff format --check src/ tests/`); pyproject.toml:55 (mypy dev dependency), :210-218 ([tool.mypy], no `files`, `disallow_untyped_defs = false` at :214); no mypy step in .github/workflows.
- docs/designs/sc-closeout.md:77 (D21 "a `reopened` event after the note"), :332 (first phrase "a `reopened` event later than that comment"; second phrase "A `reopened` time after the comment: the item is `escalated why=reopened`"), :429 ("a `reopened` event after the note"), :617 (row 24 (b) "later than the marker comment", describes the existing strictly-later test), :632 (U2 "the second try (`K` = number of commits) gives `same`").

## Planned Changes

### Change 1: Blocking B1, test 5 cannot pass after Task 5 (base finding 1, strengthened)
- Source: base finding 1; V1 finding 1 (why it passes today); V3 finding 1 (wrapper cannot inject); debate C-001, X-002, A-001, A-002, A-003; INV-002, INV-006, INV-009.
- Target: Findings table, row B1. Grade `Blocking (Decision)`.
- Content: plan:50 test 5 (lost-file squash, commits=100, expects unchecked). Today it passes because `same_sets 100` reads `merge~100...head` (branch-landed.sh:151, :191) and fails. After Task 5 the walk (plan:86) compares pair 0 = `squash (#N)` (test:636) with `pr N commit 1` (test:621): unequal -> 1 -> `differs`. Task 2's "After Task 5 the same command passes" (plan:54) and Task 5's `t5-green.log` (plan:89) fail as written; the only test for source.md:30 does not test it. Rejected repairs, with reasons: (a) "Task 5 reads every pair first and a failed call wins" contradicts source.md:12 and the chosen design (hypothesis :39) and is unsafe: it turns a proven `differs` into `unchecked`, which under D17 (sc-closeout.md:73) lets the writes go ahead for a squash that lost a file; (b) "a setup whose early pairs match and a later read runs past the root" cannot work: every first-parent walk reaches the root commit "base" (test:580-590), whose `diff-tree -s` prints nothing without `--root`, so the pair is empty and the walk returns 1 before any read can fail.
- Plan edit (the fix): (1) In Task 1 (plan:30-34) also add to GIT_WRAPPER (test:383-395) one guard after the logging line and before `exec`: when `FAKE_GIT_FAIL_REV` is non-empty and the call is `diff-tree` and one argument equals `$FAKE_GIT_FAIL_REV`, exit 1. (2) Replace plan:50 with: test 5 builds the three-commit rebase setup of test_truth_rebase_merge_needs_the_second_try (base moves on, rebase_merge), records commits=3, runs `scratch.run(BRANCH_LANDED, "<n>", env=scratch.env(FAKE_GIT_FAIL_REV=f"{head}~1"))` and expects match=unchecked (pair 0 equal, the read of the pull request commit `head~1` fails -> 2); drop "commits=100 ... runs past the root". (3) In plan:53 change "and the fifth passes" to "and the fifth fails with match=same". (4) In plan:86 add: walk i from 0 upward; a failed call returns 2 at once; an empty or unequal pair returns 1 at once; never read further pairs to let a later failure override an unequal pair.
- Sufficiency (INV-009): passes gates first-try differs (branch-landed.sh:183), ncommits 3 > 1, pair 0 equal (cherry-pick keeps time and subject, test:654), `head~1` read fails (switch), `_expect_line` reads stdout only (test:807-813), `_check_git_calls` accepts a logged `diff-tree` with `--no-renames` (test:775-776). Falsifier named: an implementation that spells the revision other than `"${head}~${i}"` leaves the switch inert and the test reads `same` (fails loudly). Does not touch Tasks 2-4 or the 8-call count (switch set only in test 5; setup uses real git). Fallback if the plan must keep "the fifth passes today": the same switch matching `{head}~0` on the lost-file squash setup.
- Risk: Medium (modifies existing finding).

### Change 2: Blocking B2, test 4 cannot show the author time is load-bearing (new, from INV-001)
- Source: invariant-probe.md INV-001; invariant-response round (unanimous ACCEPT, Blocking (Missing)); INV-008.
- Target: Findings table, row B2. Grade `Blocking (Missing)`.
- Content: source.md:29 requires the equal-subject squash case "so the identity check is shown to be load-bearing"; plan:48 claims "This shows the identity check uses the author time as well as the subject". As planned (lost-file setup, plan:42), a subject-only identity check returns 1 at pair 1 (base commit subject vs `pr N commit 0`, test:621) and passes all five tests, so the required demonstration is absent in substance. Trace with the fix: subject-only script -> pairs 0 and 1 equal -> same_sets 2: held `merge~2...head` = {old.txt, keep.txt}, merged net `diff-tree merge~2 merge` = {old.txt, keep.txt} -> `same` (caught); subject+time script -> pair 0 time differs -> `differs`; today's script -> `same` (plan:53 red still holds).
- Plan edit: in plan:48 add: the base commit that changes old.txt is committed with the subject `pr <n> commit 0`; the squash commit gets the subject `pr <n> commit 1` and an author time pinned per call to differ from the pull request's newest commit (the pull request commits' times are pinned too, per commit, never through a lasting `extra_env`); state that on this setup a subject-only identity check would print match=same, so the test fails unless the author time is compared.
- Risk: Medium (new finding).

### Change 3: Medium M1, squash helper lacks subject and author-date support (V1 finding 2, V3 finding 2, INV-008)
- Target: Findings row M1. Content: `squash` hard-codes `squash (#{number})` and has no date parameter (test:626-637); `Scratch.git` takes no per-call env (test:546-557); `extra_env` leaks into every later call (test:454, :535, :550), so setting the date there before `pr_branch` gives every commit the same time and test 4 checks nothing. Plan edit: Task 1 (plan:30) also adds `message=` and `author_date=` keyword arguments to `squash` (and `commit_files` or `pr_branch` per-commit dates if B2's fix needs them), applied only to that call.

### Change 4: Medium M2, "No new lint or type errors" not verified (base finding 2, regraded)
- Target: Findings row M2 (replace base's Blocking (Missing) with Medium; note V2 conceded in Round 2). Content: source.md:34; matrix has no row for it (coverage-matrix.txt:19-20 end at :32, :33); `make lint` = architecture lint + `ruff check .` (Makefile:48-50); CI also runs `ruff format --check src/ tests/` (test.yml:104-106), which no task runs; mypy is a dev dependency (pyproject.toml:55) configured at :210 with untyped defs allowed (:214) and run by no make target or CI job. Why Medium: no decision, required behaviour or acceptance check rests on it; CI catches a format slip at PR time. Plan edit: add to Task 8 (plan:127) `uv run ruff format --check src/ tests/` and, before and after, `uv run mypy tests/skills/test_closeout_protocol.py` with "no new errors".

### Change 5: Medium M3, design doc line 332 second phrase (INV-011, V3 finding 5)
- Content: sc-closeout.md:332 "A `reopened` time after the comment: the item is `escalated why=reopened`" is the operative comparison rule; source.md:21 asks line 332 to say "at or after"; plan:123 names line 332 only by its first phrase and the plan:126 grep pattern ("later than") cannot catch "after the comment", so Task 8 can pass with the rule unchanged. Plan edit: plan:123 names both phrases; plan:126 greps for "later than that comment" and "time after the comment" with zero hits expected.

### Change 6: Notes on the other design-doc lines (V3 findings 3, 4, 6; V1 finding 5)
- sc-closeout.md:77 (D21) and :429 say "a `reopened` event after the note": real-world wording that stays true in substance; optional precision "at or after". Note.
- sc-closeout.md:617 (row 24 (b), "later than the marker comment") correctly describes the existing strictly-later test; it only makes a bare "later than" grep ambiguous; optionally add a row-24 entry for the new equal-second test. Note.
- sc-closeout.md:632 (U2 "`K` = number of commits") is stale after the identity gate; optional wording update. Note.
- Task 8's grep has no concrete pattern (plan:126; V1 finding 5). Note, folded into M3's edit.

### Change 7: Note, Task 5 acceptance wording and filter (base acceptance assessment, V1 finding 3, V3 finding 7)
- plan:89 "(if Task 6 is done)" is never true at Task 5 (Task 6 follows, plan:95); the Task 2 `-k` filter (plan:53) selects neither the Task 3 test (plan:60) nor the Task 4 test (plan:70); plan:90's `-k "truth"` does pick up the Task 4 test. Note.

### Change 8: Note, Task 6 comment edit beyond line 387 (base finding 4)
- Keep as Note: plan:97 also edits the reopen_guard comment while source.md:18 says "line 387 only"; source.md:33 limits by file.

### Change 9: Note, matrix extraction gaps (base finding 3)
- Keep: source.md:20 (second plugin copy, delivered by Task 7, plan:110-115) and source.md:49 (downstream must not re-green a blocked closure; no task carries it) have no matrix rows. Note.

### Change 10: Notes on risks and small facts (V1 finding 4, V3 findings 8-10, INV-005, INV-007, INV-010)
- R1: GitHub rebase preservation of `%at`/`%s` unobserved; failure direction is `differs` (escalates, writes nothing). R2 not a hazard. R3 holds (old.txt in base, test:584-588; `git checkout HEAD -- path`). R4 cannot fail (fresh Scratch per test, test:744-746). R5 handled (`cp -p`, `cmp`, test_closeout_command.py:135-152).
- plan:40 says PR numbers 41-51; test:963 also uses 52 (harmless). Note.
- plan:86 does not say the identity call discards stderr; stdout-only assertions make it harmless. Note.
- Task 6's `== "$MARK_AT"` with a quoted right side is a literal compare (settle.sh:379 format). Confirmed, no finding.

### Change 11: Coverage, acceptance assessment and confirmations
- Keep base's coverage slice and acceptance assessment, updated: INF-015 (test 4) covered in intent but not delivered (B2); INF-016 (test 5) not delivered (B1); Task 2 acceptance blocked by B1 and B2; Task 4's 8 diff-tree calls confirmed (1 + 6 + 1; V1 card:21, V3 card:25); Task 6 scope confirmed (settle.sh:360, :387, reopen_guard at :376 called once).

### Change 12: Verdict and provenance
- Verdict: FAIL. Blocking list: B1 and B2, each with its plan edit. Add a short "Debate record" line: base V2, convergence 100% after the invariant gate, sources of each finding.

## Changes NOT Being Made

| Diff point | Non-base approach | Rationale |
|-----------|-------------------|-----------|
| S-002 / X-002 | V3 option 1: Task 5 reads every pair first, a failure wins | Contradicts source.md:12 and hypothesis :39; unsafe under D17 (sc-closeout.md:73); conceded by V3 in Round 2 |
| S-002 / A-002 | V1 / V3 option 2: count past the root with matching early pairs | Root commit prints nothing without `--root` (git manual); empty pair returns 1 first; conceded by V1 and V3 |
| X-001 | V2's original Blocking (Missing) for source.md:34 | Nothing in the plan rests on a type or format check; CI catches format; V2 conceded |
| C-004 | Grading lines 77 and 429 Medium | Real-world "after the note" wording stays true in substance; only line 332's timestamp rule is operative |
| — | V1's `FAKE_GIT_FAIL_IDENTITY` (fail every `diff-tree -s`) as the primary fix | Fails the merge-side read at i=0, not "a pull request commit" (source.md:30), and a pair-0-only implementation still passes; kept as fallback only |

## Risk Summary

| Change | Risk | Impact | Rollback |
|--------|------|--------|----------|
| 1 | Medium | Changes the repair the plan executor will apply | Revert row B1 to base finding 1 |
| 2 | Medium | Adds a second Blocking item | Remove row B2 |
| 3-5 | Low | Regrades / additions | Remove rows |
| 6-11 | Low | Notes | Remove rows |
| 12 | Low | Verdict unchanged (FAIL) | n/a |

## Review Status
- Approval: auto-approved (non-interactive)
- Timestamp: 2026-12-03T09:20:00Z
