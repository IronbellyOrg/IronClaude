# Tier 1 reflection card (UC-1, pre-execution)

- hypothesis_source: inline-fallback (orchestrator wrote the card; the optional requirements-analyst and root-cause-analyst agents were not spawned)
- spec: `.dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/source.md`
- tasklist: `.dev/tasks/to-do/TASK-WF-runuseSource-20261201-215551/TASK-WF-runuseSource-20261201-215551.md`
- coverage (union, mechanical containment, see `artifacts/coverage-matrix.json`): 24 of 31 rows matched, `coverage_pct_union` 0.7742, `coverage_pct` null (zero labeled IDs), `coverage_degraded: parsed-sparse`, `S_dev_density` 0.2258
- S_scope 6 tasks, S_domains 2 (docs and tests; no code or config file is changed)

## Root-cause and deviation findings (analyzer slice)

- C-01 [claim] Task 1 says "Step 0 prove isolation; then the eight steps of the source" (plan line 33 region). The source lists eight steps in total and step 1 IS the isolation proof (`source.md:37-44`), so the plan counts nine and invites a duplicated or misnumbered Steps section. Wording defect.
- C-02 [claim] Task 3's `_check_procedure` requires every line that contains `orca ` and a verb from `{run-create, run-use, worker-start, send, reply, serve}` to also contain `env -i`. `send` and `serve` are ordinary English words, so a prose sentence such as "workers send messages through orca" or a heading line would fail the check on a correct document. The check is brittle (false failures), and the plan gives no way to distinguish command lines from prose, for example by limiting it to fenced code blocks.
- C-03 [claim] The plan inherits from the source the premise that a second runtime selected only by `ORCA_USER_DATA_PATH` can run beside the live runtime (`source.md:17,27`). The source itself marks this UNVERIFIED. The plan makes Step 0 prove it and keeps an `INCONCLUSIVE` exit, which is correct, but no task states what the procedure does when the scrubbed `orca` CLI finds no runtime and tries to launch the desktop app. Whether `orca` auto-launches an app on a plain call is UNVERIFIED.
- C-04 [claim] Task 1's acceptance criteria ask for a literal `d5218d1b-e81d-43a0-ac24-d8d966aedc74` in the procedure. That id is the live runtime's id on 2026-12-01 and may change after an Orca restart. A guard that compares against a stale literal can pass a live runtime that has a new id. The guard also checks that the data path is under the temporary directory, which is the stronger test, but Task 3 pins only the literal.

## Coverage and acceptance findings (qa slice)

- C-05 [claim] Seven union rows do not reach the 0.6 containment threshold: INF-005 (mktemp workspace), INF-015 (`--ack` step), INF-019 (queued messages lost), INF-021 (fenced caller sees), INF-023 (verdict values), INF-026 (suite must not start Orca), INF-029 (no hook, no sweep change). Reading the plan by hand: INF-005, INF-015, INF-019, INF-021 and INF-023 are present in Task 1 and Task 2 in different words; INF-026 and INF-029 are in `## Constraints` and in acceptance criteria of Tasks 3 to 5, which the matcher does not read as one task. No source requirement was found that is absent from the plan.
- C-06 [claim] Task 2 criteria do not say what the file must hold in the `Date:` and `Orca version:` fields when the verdict is `NOT RUN`; Task 4 requires them only for `PASS` or `FAIL`. Consistent. No gap.
- C-07 [claim] Task 4 requires the `Live runtime id:` and `Disposable runtime id:` to differ for `PASS` or `FAIL`; it does not require the same check for `INCONCLUSIVE`, which the source allows when isolation fails. Not a gap.

## Structural findings (refactorer slice)

- C-08 [claim] The new test file lives in `tests/skills/` while the documents it checks live in `docs/developer-guide/`. The repo already keeps docs checks in `tests/docs/` (`tests/docs/test_release_procedure.py`). The plan follows the style of `tests/skills/test_worker_contract.py` because the contract link check reads the contract; a split between two files is possible but the plan does not weigh it.
- C-09 [claim] Task 6 adds the links to two index files. The plan names `tests/org_rulesets/test_page.py` (reads `documentation-index.md`) as a dependent, correctly.
- C-10 [claim] Task 1's Observations bullet is hard to read: "a number written as a word-free token, for example `Observation O1`". An implementer cannot tell the exact heading text the Task 3 check will look for.

## Verdict (Tier 1)

Plan covers the source. Open items: C-01, C-02, C-03, C-04, C-10. Escalation to Tier 2 is forced by `--tier 2`.
