# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | Before each runner test `sys.modules["models"]` is absent or the real module (three-file run, full run, runner or jev file alone) | ADDRESSED | LOW | tests/unit/test_ccsession_tag.py:35; tests/unit/test_ccsession_tiers.py:36; .dev/issues/1104/research/run.py:581; tests/skills/test_issue_research_runner.py:35-38,1717 |
| INV-002 | sufficiency_challenge | The nine failures have no second cause left behind by the runner tests. None found by reading the code; no run with the fix exists yet; the plan's three-file run settles it | ADDRESSED | LOW | src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:209-212; repro-three-files-before.log; control-two-files-alone.log |
| INV-003 | interaction_effects | A `ruff format --check` acceptance line covers the long line wherever it is added. It does not: beside Task 2's lint line it runs before the guard test exists. It must be on Task 3 (or both) | UNADDRESSED | MEDIUM | plan lines 52, 61, 64, 67 |
| INV-004 | sufficiency_challenge | With the line wrapped the pull request passes lint and format. Holds on the current tree: 2488 files already formatted, the wrapped form shows no format diff, local and CI ruff are both 0.17.7. A later update from the integration branch was not considered | ADDRESSED | LOW | .github/workflows/test.yml:235-241; .ruff-version; scripts/ruff.sh |
| INV-005 | guard_conditions | The guard test catches the leak if it returns. In CI it may not: tests run in parallel worker processes with work stealing, so the guard can run in a process that never ran a leaking test. It is reliable only in one process in file order. Does not affect the 0-failed or format claims | UNADDRESSED | MEDIUM | .github/workflows/test.yml:122 (`-n auto --dist worksteal`); source.md Risks section |
| INV-006 | guard_conditions | The restore runs when a test fails or errors and nothing undoes it afterwards (teardown after `yield`; set up before the fixtures that load the temporary copy) | ADDRESSED | LOW | tests/skills/test_issue_research_runner.py:27,35-38,1571-1582 |
| INV-007 | guard_conditions | The guard's path comparison is reliable (resolved root, no links below it, no other `models.py` imported by bare name) | ADDRESSED | LOW | tests/skills/test_issue_research_runner.py:20; tests/unit/test_ccsession_tag.py:33-35 |
| INV-008 | collection_boundaries | Only `models` matters among the names the frozen runner leaves registered (`score`, `fetch_candidates` and others are not imported by bare name by the two session tool test files) | ADDRESSED | LOW | .dev/issues/1104/research/run.py:82-89,814-820; source.md search section |
| INV-009 | count_divergence | The plan's counts match the code (2 failed 1 passed before, 3 passed after; three files from 9 failed plus 999 passed to 1009 passed). The three-file run took 594 seconds and a foreground command is cut off at 600; the plan does not say to run it in the background | UNADDRESSED | LOW | plan line 65; repro-three-files-before.log (593.94s) |

## Summary

- **Total findings**: 9
- **ADDRESSED**: 6
- **UNADDRESSED**: 3
  - HIGH: 0
  - MEDIUM: 2 (INV-003, INV-005)
  - LOW: 1 (INV-009)
