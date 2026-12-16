# T1 reflection card (UC-1, pre-execution) for plan TASK-WF-planSource-20261215-162652

Spec: .dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md
Author: orchestrator (inline Tier 1 pass; root-cause-analyst and requirements-analyst agents not spawned, Tier 2 is forced by structure, see Routing)

## Coverage summary (Step 1B.0, deterministic; matrix at artifacts/coverage-matrix.json)

- Parsed requirements: 5 (REQ-1399001 to REQ-1399005), all matched by exact `Covers:` lines. `coverage_pct` = 1.0.
- Inferred requirements (Pass 2, quote-pinned): 34. `coverage_pct_union` = 0.8718, `S_dev_density` (union) = 0.1282.
- Unmapped inferred rows: INF-002 (L3 stays undecided, source.md:8), INF-003 (`.claude/` copies never staged, source.md:9), INF-004 (no Coder-repo task, source.md:3) are carried by plan Constraints (tasklist lines 19-25), not by a task, which is intended. INF-012 ("Never launch; log every run", source.md:109) has no task text about logging (the logging is the Coder script's). INF-031 (contract test of output and exit codes, source.md:203) is covered in substance by Task 7 acceptance (tasklist:121-127) but the wording differs.
- Weak containment matches worth a human look: INF-035 (first-seen risk, source.md:327) matched Task 8 by word overlap but is really carried by Task 14 prose; INF-016 (failed launch keeps marker) matched Task 14 and is also pinned by Task 8 and Task 6 acceptance.
- `S_scope` = 14 tasks, `S_domains` = 3 (code under `src/`, tests under `tests/`, docs under `docs/developer-guide/`).

## Routing

- `coverage_degraded: parsed-sparse` (34 inferred > 5 parsed) is a table-wide pre-filter: no Tier 1 stop may fire. Independently, `S_domains` = 3 triggers §5.3 rule 4 and `S_scope` 14 exceeds the T1 ceiling. Decision: Tier 2.

## Findings (grounded; each cites a line that was Read)

- F1. Task 9 acceptance asks `coordinator-standing --help` to list `owned`, which exists only after Task 10 (phase 4), and says "Task 10 extends it", but Task 10's acceptance has no `--help` check. Task 9 depends on Task 7 only (tasklist:144, :149; Task 10 acceptance at tasklist:163-167). An implementer executing in order cannot satisfy line 149 at Task 9 and nothing later verifies it.
- F2. Task 12 asks `install_net` to "report the existing job's `reuseSession` value" and to "keep `exists`" (tasklist:186) while requiring the existing tests to pass (tasklist:193). Those tests compare the whole returned dict: `tests/asks/test_asks.py:563-566` expects `{"status": "exists", "enabled": True}` and `:596` expects `{"status": "exists", "enabled": False}`; the fake rows there carry no `reuseSession` key (`tests/asks/test_asks.py:552`). Adding a key to the `exists` result breaks them, and the plan defines no behaviour for a listed job that has no `reuseSession` key at all (is a missing key false, so `needs-migration`?). The field name `reuseSession` itself is unverified (source.md:208 says the verbs are unverified).
- F3. Task 8 and Task 7 use two different default lock stories: Task 7 says `decide` and `begin-create` must not take `${HOME}/.aidev/coordinator-ensure.lock` (cron already holds it), while `decide` still writes the record and the state file; a person running `decide` by hand while the cron holds nothing is unguarded. Source.md:169 only requires the lock for person-run commands, so this matches the spec; noted as a risk, not a defect.
- F4. `owned` (Task 10) needs the Orca worktree list and `worker-list`; the plan builds a new `Policy` but does not say how `tests/engine/test_callsite_inventory.py` (FILES list at :55-57 scans only `asks/`, `sweep/ledger.py`, `engine/orca.py`, `coord_watch/`) will see the new call sites. The new package is outside every scan, so the policy is enforced only by its own test (tasklist:167). Acceptable, but not stated.
- F5. Task 13 adds `RULE_PHRASES` entries; `tests/skills/test_worker_contract.py` parametrizes every rule through `test_rule_check_fails_when_rule_removed` and the `must_becomes_may` mutation tests (:1812-1832), so wording must contain a MUST-style phrase the mutation tests can flip. The task tells the implementer to "use the rule wording the other checks accept" (tasklist, Task 13), which is correct but vague.
- F6. Task 4 and Task 5 split one decision function into two tasks that edit the same function in `decide.py`; Task 5 is sequenced after Task 4 and the shared evaluation order is stated in both, so they stand alone adequately.
- F7. The plan has no task that records the "script's title test is case-sensitive and misses `COORD-Ironclaude-2`" follow-up for the Coder side (source.md:196); Task 14 lists the fixtures but not that follow-up. Minor.

## Recommendations (each names a target)

- Fix F1 by moving the `owned` listing check to Task 10's acceptance or dropping it from Task 9 (tasklist:149).
- Fix F2 by stating that `reuseSession` is added to the `install_net` result only when the listed row carries that key and is false (status `needs-migration`), leaving the `exists` dict byte-equal to today's, and by saying what a missing key means (tasklist:186-193).
- F7: add the case-sensitivity follow-up to Task 14's list (tasklist, Task 14 body).

## Self-assessed confidence (not used; the calibrator re-grades)

- Not stated; the blind calibrator supplies `C`.
