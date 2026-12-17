# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Run by an independent fault-finder Task agent (not an advocate), read-only, after Round 2. Input: the 16/16 emerging consensus (test 5 Blocking (Decision) with the `FAKE_GIT_FAIL_REV={head}~1` rebase-setup repair; type/format gap Medium; squash helper gap Medium; design-doc lines Note), the Round 1 and Round 2 transcripts, diff-analysis.md. All six categories probed; sufficiency_challenge was mandatory because the consensus claims "this repair greens test 5". No branch-trace.md exists, so sufficiency evidence is an inline source enumeration.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Test 4 shows the identity check depends on the author time (plan:48 "This shows the identity check uses the author time as well as the subject"; source.md:29 "so the identity check is shown to be load-bearing") | UNADDRESSED | HIGH | Lost-file setup with 2 commits (plan:42, :48). A script that compares subjects only: pair 0 equal (squash takes the newest PR subject), pair 1 compares the base commit that changed old.txt with `pr N commit 0` (test:621): subjects differ -> 1 -> `differs`. So a subject-only script passes tests 1-5 (test 1 fails pair 0 on subject; test 2 empty two-parent line, F2; test 3 all equal; test 5 the failing read). Repair: give the base commit the subject `pr N commit 0` and the same pinned GIT_AUTHOR_DATE as the PR's first commit, so only pair 0's time differs (then a subject-only script reaches same_sets 2 and prints `same`). Orchestrator re-traced against test:612-637 and branch-landed.sh:150-172: confirmed. |
| INV-002 | guard_conditions | The wrapper switch fires only on the script's identity read of `{head}~1` | ADDRESSED | LOW | Setup calls bypass the wrapper (`Scratch.git` runs real git, test:546-550); today's script never names `${head}~` (branch-landed.sh:151, :159); `headRefOid` is the test's own head (test:689); plan:86 spells `"${head}~${i}"`; a different spelling fails loudly with `same`. Refinement: guard with `[ -n "${FAKE_GIT_FAIL_REV:-}" ]`, after the logging line (test:385) and before `exec` (test:394). |
| INV-003 | state_variables | Pair 0 is equal in the 3-commit rebase setup, so the loop reaches i=1 | ADDRESSED | LOW | `rebase_merge` cherry-picks (test:651-655), keeping author time and message; each picked commit has a non-empty diff so `diff-tree -s` prints a line (F1/F2 bite only on root and merge commits); today's script gives `same` on this setup (test:862-873), so "fails today with match=same" holds. |
| INV-004 | count_divergence | Task 4's count of 8 is unaffected and an off-by-one loop is caught | ADDRESSED | LOW | Switch set only in test 5 via `scratch.env`/`run(env=...)` (test:503, :570); count 1 + 6 + 1; a 0..K-2 loop records 6 calls, a 1..K loop reads `merge~3` = "base moves on" (test:867) and gives `differs`; Task 4 (plan:70-74) fails either way. |
| INV-005 | count_divergence | plan:40 says the file uses PR numbers 41 to 51 | UNADDRESSED | LOW | test:963 also uses `add_pr(52, ...)`; harmless, each test has its own scratch dir (test:744-746). Note. |
| INV-006 | collection_boundaries | Failing at i=1 is enough to test the loop | ADDRESSED | LOW | A pair-0-only script moves to `same_sets 3` and prints `same` (fails test 5); a read-every-pair script still gives `unchecked` because other pairs are equal. A failure at i=K-1 is not tested (acceptable). |
| INV-007 | interaction_effects | stderr and the clean-output checks do not interfere | ADDRESSED | LOW | `_expect_line` reads stdout only (test:807-813, :421-424); the switch prints nothing; `_check_git_calls` sees a logged `diff-tree` with `--no-renames` (test:775-776); `"log"` is matched as a whole argument (test:761, :769), so `--format=%at %s` passes. plan:86 does not say the identity call discards stderr (Note). |
| INV-008 | interaction_effects | Setting GIT_AUTHOR_DATE through `extra_env` for test 4 only touches the squash | UNADDRESSED | MEDIUM | `extra_env` is merged into every later `Scratch.git` call and script run (test:535, :550); set before `pr_branch`, the PR commits and the squash share the time and test 4 checks nothing. The plan must say when the date is set, or add a date argument. Part of the Medium helper gap. |
| INV-009 | sufficiency_challenge | The repair alone greens test 5 and keeps Tasks 2-4 green | ADDRESSED (two conditions) | MEDIUM | Conditions: (1) the wrapper change must be assigned to a task (Task 1 or Task 2) so test 5 can fail first per the revised plan:53; (2) the test keeps the name `cannot_read_the_commits` so the plan:53 filter selects it. Gates enumerated: first try on the rebase setup gives differs (branch-landed.sh:183; consistent with test:876), retry runs (ncommits=3 > 1), pair 0 equal (INV-003), head~1 read fails (INV-002) -> 2 -> unchecked (plan:86), `_expect_line` stdout only (INV-007). Downstream falsifier named: an implementation that spells the revision other than `"${head}~${i}"` makes the switch inert and the test reads `same` (fails loudly, not falsely green). |
| INV-010 | state_variables | The same-second rule is safe for MARK_AT | ADDRESSED | LOW | Quoted right-hand side (plan:97) makes `==` a literal compare; both times are `YYYY-MM-DDTHH:MM:SSZ` (settle.sh:379; test:2054); line 360 unchanged. |
| INV-011 | guard_conditions | Line 332's second phrase is only a wording Note | UNADDRESSED | MEDIUM | "A `reopened` time after the comment: the item is `escalated why=reopened`" (sc-closeout.md:332) is the operative comparison rule; source.md:21 asks line 332 to say "at or after"; plan:123 names line 332 by its first phrase and the plan:126 grep pattern ("later than") cannot catch "after the comment", so Task 8 can pass with the operative rule unchanged. Doc only, no test rests on it: Medium. Line 77 borderline; others Note. |
| INV-012 | sufficiency_challenge | The type/format gap is Medium | ADDRESSED | LOW | CI runs `ruff format --check src/ tests/` (.github/workflows/test.yml:104-106); `make lint` runs only `ruff check .` (Makefile:50); nothing runs mypy (pyproject.toml:210, :214); CI catches a format slip at PR time and no task rests on it: Medium is right. |

## Summary

- **Total findings**: 12
- **ADDRESSED**: 8 (INV-002, 003, 004, 006, 007, 009 with two conditions, 010, 012)
- **UNADDRESSED**: 4
  - HIGH: 1 (INV-001)
  - MEDIUM: 2 (INV-008, INV-011)
  - LOW: 1 (INV-005)

## Gate result

CONVERGENCE BLOCKED: 1 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001
Action taken: INV-001 was put to all three advocates in a targeted invariant-response round (see debate-transcript.md, "Invariant response round"), and the orchestrator re-traced it against the real files.

WARNING: 2 MEDIUM-severity UNADDRESSED invariant(s) detected
Items: INV-008, INV-011
These do not block convergence; both are carried into the merged card (INV-008 into the helper finding, INV-011 as a regraded design-doc finding).
