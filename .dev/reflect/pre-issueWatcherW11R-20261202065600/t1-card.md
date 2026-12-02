# Tier 1 reflection card (UC-1, pre-execution), regenerated plan

Spec: .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/source.md (design unchanged, lines 1-443; Revision 1 section appended at lines 445-465)
Plan: .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326/TASK-WF-issueWatcherW11R-20261202-065326.md (14 tasks, 6 phases)
Prior review: .dev/reflect/pre-issueWatcherW11R-20261202063418/merged-card.md (6 blocking, 9 Medium, 1 Note)
Coverage map: artifacts/coverage-matrix.json (parsed 6, matched 4; inferred 23; union 29, matched 25 = 0.8621; S_dev_density 0.1379; coverage_degraded parsed-sparse; one inferred row INF-024 dropped at emission because its quote did not match line 452 verbatim)

## Root cause / deviation section

1. Each prior blocking finding has a matching edit in the plan: B1 and B2 in Task 9 (`would_retry` attribute, `_commit_shadow` return, dry-run output named as `would_launch: N` plus the `retry_due` decision); B3 as a Precondition under Tasks 12 and 13 and a line in Constraints; B4 in Task 4 (migration passes damaged entries through) with a new acceptance bullet; B5 in Task 3 acceptance (entry still `claimed`, no second launch, no whole-file byte check); B6 in Task 9 acceptance (six named cases) and the new Task 14.
2. Not verified by this card: whether an early return in `_commit_shadow` when `would_retry` is set skips any other bookkeeping the same dry-run cycle needs (cycle.py:1403-1419 was read only in the first review); whether a dry run prints a `retry_due` decision line at all (the existing dry-run decision output was not read); whether `tests/issue_watch/test_security_invariants.py` exists (Task 14 says to find it and create it only if absent).
3. Tasks 7 and 13 now agree on nine audit rows; Task 9's probe case still names `retry_no_prompt` as the result of a stale prompt slot, which is a status-only reason (read from `retry_due`), not an audit row.
4. The medium finding M-12 (retained undiscovered Implement entry) is handled by a read-first instruction in Task 9, not by a decision.

## Coverage / acceptance section

- Unmapped by the matcher: R-1 and T-11 (labels not carried in the plan text; Tasks 2 and 3 implement R-1) and INF-004 (0.571, just under the 0.6 limit; Task 4 binds `launch_prompt`) and INF-021 (the B1 report attribute; Task 9).
- Every task still has Acceptance criteria with a `uv run pytest` command or a read-checkable statement.

## Structural / tech-debt section

- Task order is acyclic (Task 14 depends on Task 9; Tasks 12 and 13 on 9 and 10). The docs tasks are gated on an approval not yet recorded, so a run without it ends with two open tasks.
- Task 9 grew (dry-run attribute, stop rules, definite-no list, four extra case groups); it is the largest task and the one most likely to be split.

## Self-assessed confidence

0.70 (single-agent, in-context; to be re-graded blind).
