# Tier 1 reflection card (UC-1, pre-execution)

**Spec**: .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/source.md
**Tasklist**: .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md
**Author**: orchestrator (Wave 1C inline; the Tier 2 reviewers re-audit independently)

## Coverage map (Step 1B.0 two passes, deterministic containment matching)

Pass 1 (ID_REGEX) found 0 parsed requirement IDs in the spec and in the tasklist. Pass 2 extracted 21 quote-pinned inferred rows. `parsed_count = 0`, `inferred_count = 21`, so the parse-density guard fires: `coverage_degraded: parsed-sparse`. Matching: `uv run python -I /tmp/ic1120/cov.py` over the 8 tasks plus the 6 Constraint bullets, output in artifacts/coverage-matrix.txt.

| id | source.md line | quote (verbatim, shortened to the pinned span) | match | ratio |
|---|---|---|---|---|
| INF-001 | 11 | files_merged K becomes one net call: git diff-tree -r --no-renames --name-only "${merge}~$1" "$merge" | Task 5 | 0.9231 |
| INF-002 | 12 | a new helper proves that the K newest base commits are the pull request's own rebased commits | Task 2 | 0.7273 |
| INF-003 | 12 | A failed call returns 2 (match becomes unchecked, the existing handling). An empty or unequal pair returns 1 (match stays differs). | Task 5 | 0.6000 |
| INF-004 | 13 | line 387 only (the reopen guard) changes from [[ "$at" > "$MARK_AT" ]] to [[ "$at" > "$MARK_AT" or "$at" == "$MARK_AT" ]] | Task 6 | 0.9091 |
| INF-005 | 13 | The same shorter text at line 360 (scan_marker, which keeps the latest counting marker) must NOT change. | Constraint 4 | 1.0000 |
| INF-006 | 13 | A literal >= is a bash syntax error inside [[ ]]. | Constraint 4 | 1.0000 |
| INF-007 | 17 | the file text must not contain merge-base, --is-ancestor, branch --merged, rev-list, git log or python3 | Constraint 2 | 1.0000 |
| INF-008 | 19 | byte copy of the edited source file, same mode | none | 0.5714 |
| INF-009 | 21 | docs/designs/sc-closeout.md: line 279 | Task 8 | 1.0000 |
| INF-010 | 26 | Write the four failing-first regressions before touching the scripts and run them to see them fail on the current scripts | none | 0.3636 |
| INF-011 | 26 | The third is test_truth_rebase_that_adds_then_deletes_a_file_is_same | Task 2 | 1.0000 |
| INF-012 | 26 | The fourth is an equal-timestamp reopen test | none | 0.5000 |
| INF-013 | 27 | the squash and merge_commit helpers get a way to drop a named file from the merge result | Task 1 | 0.6000 |
| INF-014 | 28 | the diff-tree count for the three-commit rebase becomes 8 | Task 4 | 1.0000 |
| INF-015 | 29 | Add an equal-second squash case that must stay differs | Task 2 | 0.6667 |
| INF-016 | 30 | Add a retry case whose identity call fails (a pull request commit that cannot be read) and expect match=unchecked. | Task 2 | 0.8667 |
| INF-017 | 31 | Keep every existing closeout test passing | none | 0.4000 |
| INF-018 | 32 | Run uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -v, then make sync-dev and make verify-sync, then make lint. | Task 7 | 0.9231 |
| INF-019 | 33 | The change is limited to the files listed under Files | none | 0.4000 |
| INF-020 | 7 | The existing rule stays: differing file sets escalate with why=merge_differs and write nothing. | none | 0.3636 |
| INF-021 | 7 | Out of scope (stated by the issue): the per-finding reconciliation of issue 674, evidence caps and evidence-policy decisions. | Constraint 1 | 1.0000 |

`coverage_pct_union = 15/21 = 0.7143`; `coverage_pct` (parsed-only) = null (parsed_total 0). The six `none` rows are wording mismatches under the 0.6 containment rule, not necessarily gaps: by reading, INF-008 is Task 7 ("byte-identical ... same executable mode"), INF-010 and INF-012 are Tasks 2, 3 and 4, INF-017 is the acceptance of Tasks 5 and 6 ("all other existing closeout tests pass" and the script-text test), INF-019 is Constraint 1 ("Scope: only the files named in the tasks"), INF-020 is Constraint 3 ("A differs result keeps escalating with why=merge_differs and writing nothing"). The Tier 2 qa reviewer is asked to confirm or refute each.

## Cross-checks done by the orchestrator (grounded)

- Task 4 call count: first try = `same_sets 1` makes 1 diff-tree call (files_held uses `git diff`); identity for 3 commits = 3 pairs x 2 = 6; `same_sets 3` = 1; total 8, matching the plan (branch-landed.sh:150-198 read at plan time; the existing test asserts `1 + 3` at tests/skills/test_closeout_protocol.py:876).
- Task 2 test 5 (`commits=100`): today `same_sets 100` fails in `files_held` (`merge~100...head` does not resolve), returns 2 and gives unchecked, so the test passes today as the plan says.
- Task 6: exactly two occurrences of the shorter text exist in settle.sh (lines 360 and 387); the plan names the longer line-387 text and forbids touching line 360 (verified in the tie-rule run, tier2-observation-tie-rule.md of the troubleshoot report).
- A literal `>=` in `[[ ]]` is a syntax error (observed in the troubleshoot run); the plan carries the valid form.

## Candidate risks (for the Tier 2 reviewers to confirm or refute)

- R1: `%at` equality between `merge~i` and `head~i` assumes GitHub's rebase merge keeps the author time and subject of each commit (only implied by GitHub docs, not observed). Failure direction is `differs` (escalate, no write).
- R2: In the test fixtures, commits created within one second can share an author time; the plan relies on distinct subjects and an explicit GIT_AUTHOR_DATE for the colliding-subject test.
- R3: Task 1 restores a dropped file with `git checkout HEAD -- path`, which fails when the path is absent from HEAD; the Task 2 setups put old.txt in the base first.
- R4: Task 2 asks for pull request numbers "that no existing test uses" and says 41 to 51 are used; 43 appears with `pr_branch(` followed by a newline, so the used set may be larger (the plan says to grep first).
- R5: Task 7 copies the scripts with `cp -p` and runs `make sync-dev`; the plugin mirror test checks byte equality and the executable bit.

## Confidence (self-reported, not used as input)

0.70.
