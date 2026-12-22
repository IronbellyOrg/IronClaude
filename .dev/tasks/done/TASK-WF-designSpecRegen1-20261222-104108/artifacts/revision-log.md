# Revision 2 log

- old package: TASK-WF-designSpecRegen1-20261222-101948
- new package: TASK-WF-designSpecRegen1-20261222-104108
- old plan sha256: 5b8358a2528665602196bca3a31e8cf25c2f3fd132616969173bd30c7881f06f
- review report: .dev/issues/1420/worker-plan/nested/medium-register/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 15, "note": 5}
- route: medium

## Fix map

```fixmap-v1
{"id": "R1:N-06", "action": "applied", "reason": "Task 12 now says every upload step sets `overwrite: true` so a failed-job re-run can upload its name again, and Task 13's upload assertion checks it; I did not add the spec-matrix rows or the runbook re-upload case, which the finding's claim does not need."}
{"id": "R1:N-07", "action": "applied", "reason": "Chose the smaller fix (remove the unused inputs): Task 14 now declares only `strategy`, `arm` and `manifest` and says the candidate commit carries the change under test."}
{"id": "R1:N-08", "action": "applied", "reason": "Task 19 now orders one profiling run, then the `timings --from` regeneration committed before the matched baseline runs, and states the freeze runs from the first matched run to the last final run; the old regeneration phrase is deleted."}
{"id": "R1:N-09", "action": "applied", "reason": "Task 4 adds a `pytest_collectreport` hook that writes a `skipped_files` list, Task 5 registers the hook, and Task 10's job phase accepts a planned file listed there, with a unit case naming `tests/vcs/test_precommit_spike.py`."}
{"id": "R1:N-10", "action": "applied", "reason": "Task 16 builds the ci-lane command from the lane's `selection` (paths plus `-m` for swarm lanes) and refuses an empty selection; Task 1 states `approved_assignment` is empty for the per-push lanes."}
{"id": "R1:N-11", "action": "applied", "reason": "Task 10's plan phase now assigns files only for path-selected lanes and treats the marker-selected swarm legs as node-level in the job and summary phases, with a unit case for a swarm file with no marked id."}
{"id": "R1:N-12", "action": "applied", "reason": "Seeded keep rows carry the literal `pending: reviewer of this pull request`, which Task 8 validation accepts on keep rows only and `check` prints as pending, and Task 19 names who replaces it with the real approver and approval link."}
{"id": "R1:N-13", "action": "applied", "reason": "Task 1 stores every exclusion repository-relative (`tests/sprint/test_property_based.py`) and names that as the base of the missing-path warning and the inventory subtraction, and Task 2 strips the leading `tests/` to build `collect_ignore`."}
{"id": "R1:N-14", "action": "applied", "reason": "Task 10 states a lane with no marker expression (`big`, `lint-serial`) accounts for no deselected id, and the job-phase acceptance adds a rejection case for an unledgered deselection in those lanes."}
{"id": "R1:N-15", "action": "applied", "reason": "Task 14's trial step drops blank and `#` lines and fails when no path is left, the Task 14 acceptance assertion covers both, and the Task 15 header line is now a `#` line."}
{"id": "R1:N-16", "action": "applied", "reason": "Chose the smaller fix (record the choice): Task 14 says trials run without `--maxfail=3` on purpose so the record is complete and holds no `not-run` id."}
{"id": "R1:N-17", "action": "applied", "reason": "The Constraints line on `--collect-only -qq` now says every reader of that output keeps only lines containing `::`, stated once for all node-id builders."}
{"id": "R1:N-18", "action": "applied", "reason": "Task 4 says the xdist controller (xdist in use, no `config.workerinput`) writes no timing file and each worker or the single non-xdist process writes its own, and Task 6 asserts exactly one timing file per worker and no other."}
{"id": "R1:N-19", "action": "applied", "reason": "Task 6 says the generated tree's `conftest.py` loads the real Task 5 hooks with `pytest_plugins = [\"tests.conftest\"]` and the subprocess gets the repository root in `PYTHONPATH`; this load path is unverified."}
{"id": "R1:N-20", "action": "applied", "reason": "Task 17 adds one run of `uv run --python 3.10 pytest tests/ci_support -v` with its summary saved in `./artifacts/t17-test-summary.txt`, and says to note it in the evidence if uv cannot provide a 3.10 interpreter here."}
```
