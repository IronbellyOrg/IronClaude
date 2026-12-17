# Tier 1 reflection card (UC-1, pre-execution)

- spec: `.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md` (401 lines, the architecture design for issue 816)
- tasklist: `.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md` (7 tasks in 5 phases)
- hypothesis_source: inline orchestrator card (no `requirements-analyst` sub-agent was spawned)
- codegraph run state: index_state=fresh checked_at=2026-12-01T11:56:13Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-816

## Coverage map (deterministic, `artifacts/coverage-matrix.json`)

- Pass 1 (regex `R-|REQ-|SPEC-|T-` ids, fenced code skipped) found 1 id: `R-1`, cited at `source.md:108` and `source.md:397` as "requirements R-1" (the requirements document's risk row "cycles the rule cannot see"). It has no exact match in the tasklist, so `coverage_pct` = 0.0 (0 of 1). It is a cross-reference to another document's risk row, not a requirement this design defines.
- Pass 2 (inference) emitted 38 rows `INF-001` to `INF-038`, each with a verbatim quote that the script verified against its cited line of `source.md`; 0 rows were dropped at emission.
- `inferred_count` (38) is greater than `parsed_count` (1), so the Step 1B.2b guard sets `coverage_degraded: parsed-sparse`. That flag is a table-wide pre-filter: no Tier-1 stop may fire.
- Union coverage: 35 of 39 rows matched by containment (threshold 0.6), `coverage_pct_union` = 0.8974, `S_dev_density` = 0.1026.
- Unmapped by the matcher: `R-1`, `INF-002`, `INF-009`, `INF-030`. My reading of each, checked against the plan text:
  - `INF-002` (`source.md:22`, the three reducers): covered by Task 2 (`classify_cycle`, `cycle_streak`, plan line 51) and Task 5 (`shadow_acceptance`, plan line 97). Matcher miss, not a gap.
  - `INF-009` (`source.md:131`, never join `.1` to a current file not read from its start): covered in Task 1 (plan line 33, "only when the current file was read from its start ... and budget remains"). Matcher miss, not a gap.
  - `INF-030` (`source.md:296`, the three exit-6 tests stay unchanged): covered in Task 3 acceptance (plan lines 69 to 74, the three `test_status_exits_6_*` tests). Matcher miss, not a gap.
  - `R-1`: the unseen-cycles list is in Task 7 (plan line 124). Covered in substance.
- One matcher false positive: `INF-018` (`source.md:199`, rewrite the `status_report` docstring) matched Task 1 at ratio 0.6; the real owner is Task 3 (plan line 67, "Rewrite the docstring of `status_report`"). Coverage is real but the mapped task is wrong.

## Structural signals

- `S_scope` = 7 tasks. `S_domains` = 3 (code under `src/`, tests under `tests/`, docs under `docs/`), which is a §5.3 rule-4 escalation on its own. `S_dev_density` = 0.1026 (above 0.10, not above 0.20).
- Routing: `coverage_degraded: parsed-sparse` forbids a Tier-1 stop; rule 4 (`S_domains >= 3`) also escalates. Tier 2 is required.

## Findings (Tier 1 view; every claim cites a file and line)

- **Grounded, Note:** every file the plan names exists, and every existing test and symbol it names resolves (pre-check in `.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/artifacts/codegraph-grounding.md`, section "Pre-check"; `tests/issue_watch/test_cli.py` defines `run_readonly`, `NOT_ROOT`, `LockHolder`, `holder`).
- **Grounded, Medium (weak):** the plan's Tasks 2, 4 and 7 cite `.dev/issues/816/worker-spec/merged-requirements.md` (plan lines 21, 56, 86 and 124; Task 2 at line 56, Task 4 at line 86, Task 7 at line 124, and the Constraints bullet at line 21) for the edge-case rows E1 to E28 and FR numbers. That file is under `.dev/issues/`, which git shows as untracked (`git status` at session start: `?? .dev/issues/816/`). An executor in a different checkout, or after the folder is cleaned, cannot read it. In this worktree it exists.
- **Grounded, Note:** Task 4 carries 7 acceptance bullets and Task 1 about 11 sentences of behaviour (plan lines 33 to 43, 80 to 89). Both are large for "one implementable change" but each stays one reviewable unit.
- **[INFERRED] Note:** the containment matcher can mis-assign a requirement to a neighbouring task (see `INF-018`), so `coverage_pct_union` is an upper bound on mapped-to-the-right-task coverage.
- **Grounded, no gap found:** the plan keeps the owner answers of 2026-12-01 (OQ-I1 document only, OQ-I2 runbook loop, all other interim defaults) in its Constraints (plan lines 21 and 22); no task builds `recent_run_cycles_ago` (`source.md:276`).

## Self-reported confidence

0.78. I did not run the plan, did not re-run the design's review, and the containment matcher is a heuristic.

## Recommendation (T1)

Escalate to Tier 2 as the rubric requires; have the reviewers audit (a) the three matcher misses against the plan text, (b) the dependency on the untracked requirements file, (c) whether Tasks 6 and 7 name every sentence the change makes false.
