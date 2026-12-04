```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.66
citations_total: 14
citations_revalidated: 4
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

# Reflect report (UC-1, pre-execution): plan TASK-WF-issueSummary-20261203-222150 against its source

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222150/TASK-WF-issueSummary-20261203-222150.md`. Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-222150/source.md`.

## What was and was not done (loud, never silent)

- Status is `partial`. The separate `sc-adversarial-protocol` merge, the per-reviewer-card blind calibration and the `evidence-validator` agent were NOT run. The merge below was made by the orchestrator from three reviewer cards that agree on the main defect, `merge_method` is therefore not `adversarial`, and `adversarial_unavailable` is `false` (the skill exists; it was skipped for cost). Treat the merge as a single orchestrator judgement.
- Citations: the orchestrator re-read the load-bearing ones itself (`cycle.py:2299-2308`, `test_cli.py:290-294`, `audit.py` hunks, plan lines). No citation was found false. The re-read is a sample (4 of 14), not a full pass.
- Reviewer cards: reviewer 1 (opus alias) and reviewer 2 (haiku alias) were each run twice because the first final messages were cut off; only the notification text was visible to the orchestrator, so the cards are reconstructed from that text and their last rows and `Self-reported confidence` lines were not seen. The reviewer for the sonnet alias was removed because the executor (the session that wrote the plan) runs as that alias.
- Tier 1 card calibrated by the `confidence-calibrator` agent: C = 0.66 (self-reported 0.80; delta -0.14).
- Codegraph index was `stale` (init still running): grounding used Read and Grep (`graph:stale`).

## Coverage

Pass 1 found 0 labeled IDs; Pass 2 inferred 7 rows (all from `source.md:11`), `coverage_pct_union` 0.5714 by the deterministic matcher; on a manual read 6 of 7 are covered and INF-007 (run the numbers and review them with the owner) is deliberately out of the plan (see M-1).

## Blocking findings (repaired by Wave 4R)

### B-1: the `evidence` word has no workable definition (Blocking (Decision)): Tasks 5, 6 and 10

Plan line 82 (Task 5) says the report takes its `evidence` word "from the same rule as `cycle_streak`". That rule (`src/superclaude/cli/issue_watch/cycle.py:2299-2308`) returns `complete` only when a streak was decided (a good cycle or three bad ones) and `short` for a full read that decided nothing. So a full five-file read gives `short`, and a budget-cut read of the fixture (three bad cycles) gives `complete`. Task 6 (plan lines 98-99) expects `complete` for a full read and `limited` for a cut one, and Task 10 (plan line 149) defines `complete` as "all five files were read". Following Task 5 as written makes the Task 6 checks fail and the Task 10 runbook false. Seen by reviewers 1, 1b, 2, 2b; verified by the orchestrator at `cycle.py:2299`. Fix: give `slo_report` its own stated rule, and use that one rule in Tasks 5, 6 and 10: `error` when `read_error` is set; else `missing` when no file was read; else `limited` when the reader reported `exhausted` (the budget cut a file before its start); else `complete` when every file of the set that exists was read from its start; there is no `short` value.

### B-2: Task 8 leaves a failing command-count assertion (Blocking (Missing)): Task 8

`tests/issue_watch/test_cli.py:290-294`: the test `test_the_group_lists_exactly_the_six_commands__df06` asserts `len(_listed(result.output)) == 6` independently of `EXPECTED_COMMANDS`. Task 8 (plan line 123) only adds `"slo"` to `EXPECTED_COMMANDS`, then requires `uv run pytest tests/issue_watch -q` to pass; after Task 7 adds the seventh verb that assertion fails. Seen by reviewer 2; verified by the orchestrator. Fix: Task 8 must also change that assertion to seven and rename the test to say seven, naming `tests/issue_watch/test_cli.py:290-294`.

## Medium findings (recorded, never repaired)

- M-1: the plan does not include the seven-day review itself (INF-007; `source.md:11`). Reviewers 2 and 2b graded this Blocking (Missing). Orchestrator grade: Medium, because the review needs the watcher to have been live for seven days (`docs/designs/issue-watcher-live-test.md` records U5, U9, U11 as NOT RUN) and cannot be executed by `/sc:implement`; the plan's Constraints state this and Task 10 delivers the procedure. This is a judgement call that overrides two reviewers: the owner may disagree.
- M-2: `window_days` sits beside all four numbers, but only the exit-0 share is limited to 7 days (`cycle.py:2362`); the wait p95 and the claimed share use every launched line read (reviewers 1 and 1b).
- M-3: the plan does not say whether the walk goes on after a missing middle file (`.3`) or a permission error (plan lines 56 and 61; reviewers 1b).
- M-4: the Task 5 key list omits `read_error`, which its acceptance and Task 8 rely on (reviewer 1b).
- M-5: `oldest_line_ts` does not say how a malformed `ts` is handled (reviewer 1b).
- M-6: Task 9 does not name design line 239 (`needs no extra verb`) or the `cycle.py` component row 236 (reviewer 1b; `docs/designs/issue-watcher.md:236,239`).
- M-7: Tasks 7 to 10 commit to a new `slo` verb before the owner decides where the reader lives, and the brainstorm-then-design route of `source.md:7` is not mapped (reviewer 2b). The plan's Constraints already limit the cost of a later switch to the CLI wrapper of Task 7.

## Notes

- N-1: Task 2 says `Depends on: Task 1` but its third bullet cites "the longer name list of Task 3"; the Task 1 method already takes the name list, so this is wording (reviewer 1b); the first card called it an order defect.
- N-2: the coverage matrix cites only `source.md:11`; lines 7 and 13-22 (the route note and the cheatsheet) are not rows (reviewer 2b).
- N-3: `audit.py:136-137` cites "design section 5.4" for the race argument, but that section holds no such argument; Task 1 rewrites the comment.

## finding_counts

`{blocking: 2, label_high: 4, medium: 7, note: 3}` (label_high: B-1, B-2, M-1, M-7 carry HIGH labels from at least one reviewer).

## Recommendation R-1 (P0)

File: the plan. Change: repair B-1 and B-2 (surgical route). Verifier: re-review of the placed plan decides each blocker `resolved`.
