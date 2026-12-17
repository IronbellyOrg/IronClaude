```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.85
citations_total: 36
citations_revalidated: 36
citations_dropped: 0
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

Citation aliases used below (all paths relative to the repository root): `plan` = .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md; `source.md` = .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/source.md; `test` = tests/skills/test_closeout_protocol.py. `citation_budget_policy: full_reread` although 36 citations (15 evidence items and 21 inferred-requirement rows) exceed the 20-citation band: every citation was re-read (stricter than the sampled policy). `confidence_calibrated` is the mean of the three reviewer-card calibrations (0.80, 0.85, 0.89) and the Tier 1 calibration is 0.68.

# Pre-execution reflection report: closeout retry and reopen guard plan (issue 1120)

**Verdict: FAIL.** Two Blocking findings (B1, B2), three Medium (M1, M2, M3), eleven Notes. Both Blocking findings are defects in the plan, not in the repository scripts, and each has a concrete plan edit (see Recommendations). No command or test was run by any reviewer; every trace is by reading. Tier 2 ran because the spec carries no requirement IDs (`coverage_degraded: parsed-sparse`), not because of a confidence shortfall alone.

- Plan: `plan`. Spec: `source.md`. Output directory: .dev/reflect/pre-remediation-source-20261203083007/.
- Reviewers: 1 analyzer (sonnet class, C 0.80), 2 qa (haiku class, C 0.85), 3 refactorer (opus class, C 0.89). Calibrator class: sonnet (not disjoint, `calibrator_diversity: degraded`). `t2_model_class_diversity: full`, `t2_vendor_diversity: single`, `executor_class_resolved: false`.
- Merge: sc-adversarial-protocol, Mode A, depth standard, convergence 1.0, fallback_mode false, base variant reviewer 2. Artifacts: .dev/reflect/pre-remediation-source-20261203083007/adversarial/.
- Coverage: `coverage_pct` (parsed-only) null; `coverage_pct_union` 15/21 = 0.7143 by deterministic containment; after review, 19 of 21 rows are substantively covered and 2 are delivery gaps (INF-015, INF-016).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | files_merged K becomes one net call: git diff-tree -r --no-renames --name-only "${merge}~$1" "$merge" | source.md:11 | Task 5 (0.9231) |
| INF-002 | a new helper proves that the K newest base commits are the pull request's own rebased commits | source.md:12 | Task 2 (0.7273); also Task 5 |
| INF-003 | A failed call returns 2 (match becomes unchecked, the existing handling). An empty or unequal pair returns 1 (match stays differs). | source.md:12 | Task 5 (0.6000) |
| INF-004 | line 387 only (the reopen guard) changes from [[ "$at" > "$MARK_AT" ]] to [[ "$at" > "$MARK_AT" \|\| "$at" == "$MARK_AT" ]] | source.md:13 | Task 6 (0.9091) |
| INF-005 | The same shorter text at line 360 (scan_marker, which keeps the latest counting marker) must NOT change. | source.md:13 | Constraint 4 (1.0000) |
| INF-006 | A literal >= is a bash syntax error inside [[ ]]. | source.md:13 | Constraint 4 (1.0000) |
| INF-007 | the file text must not contain merge-base, --is-ancestor, branch --merged, rev-list, git log or python3 | source.md:17 | Constraint 2 (1.0000) |
| INF-008 | byte copy of the edited source file, same mode | source.md:19 | none by containment (0.5714); Task 7 confirmed by review |
| INF-009 | docs/designs/sc-closeout.md: line 279 | source.md:21 | Task 8 (1.0000) |
| INF-010 | Write the four failing-first regressions before touching the scripts and run them to see them fail on the current scripts | source.md:26 | none by containment (0.3636); Tasks 2, 3, 4 confirmed by review |
| INF-011 | The third is test_truth_rebase_that_adds_then_deletes_a_file_is_same | source.md:26 | Task 2 (1.0000) |
| INF-012 | The fourth is an equal-timestamp reopen test | source.md:26 | none by containment (0.5000); Task 3 confirmed by review |
| INF-013 | the squash and merge_commit helpers get a way to drop a named file from the merge result | source.md:27 | Task 1 (0.6000) |
| INF-014 | the diff-tree count for the three-commit rebase becomes 8 | source.md:28 | Task 4 (1.0000) |
| INF-015 | Add an equal-second squash case that must stay differs | source.md:29 | Task 2 (0.6667); delivery gap B2 |
| INF-016 | Add a retry case whose identity call fails (a pull request commit that cannot be read) and expect match=unchecked. | source.md:30 | Task 2 (0.8667); delivery gap B1 |
| INF-017 | Keep every existing closeout test passing | source.md:31 | none by containment (0.4000); Tasks 5 and 6 confirmed by review |
| INF-018 | Run uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v, then make sync-dev and make verify-sync, then make lint. | source.md:32 | Task 7 (0.9231) |
| INF-019 | The change is limited to the files listed under Files | source.md:33 | none by containment (0.4000); Constraint 1 confirmed by review |
| INF-020 | The existing rule stays: differing file sets escalate with why=merge_differs and write nothing. | source.md:7 | none by containment (0.3636); Constraint 3 confirmed by review |
| INF-021 | Out of scope (stated by the issue): the per-finding reconciliation of issue 674, evidence caps and evidence-policy decisions. | source.md:7 | Constraint 1 (1.0000) |

Two spans of the spec are not in the matrix: source.md:20 (second plugin copy, delivered by Task 7) and source.md:49 (downstream stages must not turn a blocked or advisory closure green; no task carries it). Both are Notes (N7).

## Findings

| id | cited at | finding | grade |
|---|---|---|---|
| B1 | plan:50, plan:54, plan:86, plan:89, source.md:30, test:621, test:636 | Test 5 (lost-file squash, commits=100, expects match=unchecked) cannot pass after Task 5: the identity walk compares pair 0, `squash (#N)` against `pr N commit 1`, they differ, and `rebase_pairs` returns 1, so match stays differs. Task 2's "After Task 5 the same command passes" and Task 5's green log fail as written, and the only test for source.md:30 does not test it. Two repairs the reviewers proposed were rejected in the debate: "read every pair first and let a failed call win" contradicts source.md:12 and would turn a proven differs into unchecked, which does not stop the writes; "early pairs match and a later read runs past the root" cannot work because every walk reaches the root commit, whose `diff-tree -s` prints nothing without `--root`. | Blocking (Decision) |
| B2 | plan:48, plan:42, source.md:29, test:621 | Test 4 cannot show that the author time is load-bearing (source.md:29): on the planned lost-file setup a subject-only identity check also returns differs, at the second pair, and passes all five tests. | Blocking (Missing) |
| M1 | plan:30, plan:48, test:636 | Test 4 needs a squash commit with a chosen subject and author time, but Task 1 adds only `drop`; `squash` hard-codes `squash (#{number})`, `Scratch.git` has no per-call environment and `extra_env` would leak the date into every later call. | Medium |
| M2 | source.md:34, plan:125, Makefile:50 | "No new lint or type errors" is not verified: `make lint` is architecture lint plus `uv run ruff check .`; CI also runs `ruff format --check`, which no task runs; mypy is configured (pyproject.toml:55, :210) and run by no make target or CI job. Regraded from Blocking (Missing) in the debate: no decision or acceptance check rests on it. | Medium |
| M3 | plan:123, plan:126, docs/designs/sc-closeout.md:332 | Line 332's second phrase, "A reopened time after the comment: the item is escalated why=reopened", is the operative comparison rule, but Task 8 names line 332 only by its first phrase and its grep pattern ("later than") cannot catch "after the comment". | Medium |
| N1 to N11 | see adversarial/merged-output.md | Wording and optional-precision notes: design lines 77, 429, 617, 632; Task 5 "(if Task 6 is done)" and the Task 2 `-k` filter; Task 6's extra comment edit; two spec spans outside the matrix; R1 (GitHub keeping author time and subject on a rebase merge) unobserved with failure direction differs; R2 to R5 refuted or handled; plan:40 range 41 to 51 should read 41 to 52; stderr discard of the identity call. | Note |

Confirmed with no finding: Task 4's count of 8 diff-tree calls (1 first try + 6 identity reads + 1 net comparison); Task 6 scope (settle.sh:360 stays strict, line 387 changes, one caller of reopen_guard at settle.sh:829); Task 6's `== "$MARK_AT"` is a literal compare.

## Evidence

1. plan:50 reads "the lost-file setup with commits=100 so that the commit chain read by the fix runs past the root commit; expect match=unchecked" (.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md:50)
2. plan:54 reads "After Task 5 the same command passes." (.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md:54)
3. plan:86 reads "returns 0 when every i from 0 to K-1 satisfies this" (.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md:86)
4. plan:89 reads "pass with the command from Task 2; save the green output to ./artifacts/t5-green.log." (.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md:89)
5. plan:48 reads "The fourth test is a colliding-subject case" (.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md:48)
6. plan:30 reads "extend the Scratch.squash and Scratch.merge_commit helpers" (.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md:30)
7. plan:126 reads "grep of docs/designs/sc-closeout.md shows no remaining sentence" (.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md:126)
8. source.md:29 reads "Add an equal-second squash case that must stay differs" (.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/source.md:29)
9. source.md:30 reads "Add a retry case whose identity call fails (a pull request commit that cannot be read) and expect match=unchecked." (.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/source.md:30)
10. source.md:34 reads "No new lint or type errors introduced" (.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/source.md:34)
11. test:621 reads `head = self.commit_files(self.seed, files, f"pr {number} commit {index}")` (tests/skills/test_closeout_protocol.py:621)
12. test:636 reads `self.git(self.seed, "commit", "-q", "-m", f"squash (#{number})")` (tests/skills/test_closeout_protocol.py:636)
13. Makefile:50 reads `uv run ruff check .` (Makefile:50)
14. pyproject.toml:210 reads `[tool.mypy]` (pyproject.toml:210)
15. branch-landed.sh:191 reads `same_sets "$ncommits"` (src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:191)

## Recommendations

### Recommendation R-001: Make test 5 reach a failed identity read (fixes B1)

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md
- **Change:** In Task 1 (plan:30) add a guard to the test git wrapper (tests/skills/test_closeout_protocol.py:383-395) that exits 1 for a `diff-tree` call whose argument equals the environment value `FAKE_GIT_FAIL_REV` when it is non-empty; in Task 2 (plan:50) replace the fifth test with the three-commit rebase setup of test_truth_rebase_merge_needs_the_second_try, commits=3, `FAKE_GIT_FAIL_REV` set to `{head}~1`, expecting match=unchecked (pair 0 equal, the read of `head~1` fails, `rebase_pairs` returns 2); at plan:53 say the fifth fails with match=same before the fix; in Task 5 (plan:86) say the walk goes i from 0 upward, a failed call returns 2 at once and an empty or unequal pair returns 1 at once, and never read further pairs to let a later failure override an unequal pair.
- **Verifier:** the plan edit is re-read by the post-repair review; after implementation `uv run pytest tests/skills/test_closeout_protocol.py -k "cannot_read_the_commits"` fails before the Task 5 change with match=same and passes after it.
- **Linked deviation(s):** none (UC-1 finding B1)
- **Priority:** P0

### Recommendation R-002: Make test 4 fail for a subject-only identity check (fixes B2)

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md
- **Change:** At plan:48 say: the base commit that changes old.txt gets the subject `pr <number> commit 0`; the squash commit gets the subject `pr <number> commit 1` and an author time pinned for that call only, different from the pull request's newest commit; the pull request commits' times are pinned per commit too, never through a lasting `extra_env`; on this setup a subject-only identity check prints match=same, so the test fails unless the author time is compared.
- **Verifier:** the post-repair review re-reads plan:48; after implementation the colliding-subject test fails before Task 5 and passes after it.
- **Linked deviation(s):** none (UC-1 finding B2)
- **Priority:** P0

### Recommendation R-003: Add squash message and author-date support to Task 1 (fixes M1)

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md
- **Change:** At plan:30 add `message=` and `author_date=` keyword arguments to the squash helper, applied to that call only, plus per-commit dates in commit_files or pr_branch if R-002 needs them.
- **Verifier:** the Task 1 acceptance runs a helper test that shows the squash commit's subject and author time; existing squash callers still pass.
- **Linked deviation(s):** none
- **Priority:** P1

### Recommendation R-004: Verify format and type checks in Task 8 (fixes M2)

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md
- **Change:** At plan:125-128 add `uv run ruff format --check src/ tests/` and `uv run mypy tests/skills/test_closeout_protocol.py` run before and after the change with "no new errors".
- **Verifier:** the Task 8 acceptance saves both outputs under ./artifacts/ and compares the mypy error counts.
- **Linked deviation(s):** none
- **Priority:** P1

### Recommendation R-005: Name both phrases of design line 332 in Task 8 (fixes M3)

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md
- **Change:** At plan:123 name both phrases of line 332 ("later than that comment" and "A reopened time after the comment"); at plan:126 grep for both phrases with zero hits expected.
- **Verifier:** the Task 8 grep returns no match after the doc edit.
- **Linked deviation(s):** none
- **Priority:** P1

## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 36` = 0.08

[INFERRED] The root-commit behaviour of git diff-tree (it prints nothing without `--root`) comes from the git manual, not from a run.
[INFERRED] That GitHub's rebase merge keeps the author time and subject of each commit is implied by its documentation and not observed.
[INFERRED] The call-count and green or red traces of Tasks 2 to 5 are by reading, not by running the tests.
