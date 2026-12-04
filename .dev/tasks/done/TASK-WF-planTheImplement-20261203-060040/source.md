Plan the implementation of issue 1103 from the design of step 2 (@.dev/issues/1103/design/design-spec.md) and @.dev/issues/1103/issue-summary.md; include the two-project fixture test (tests/sweep/test_project_scope.py) and the unit tests of scope.py as plan tasks

## Revision 1: regeneration after the review of TASK-WF-planTheImplement-20261202-214025

(Kept from the first regeneration.) The first plan had 4 blocking findings: B1 the project folders must always include the root; B2 the fixture migration must come first, pass under the old code and name the affected tests; B3 `collect` must hand the trusted Runs back so the command rebuilds the context and no foreign Run id leaks through the header, `scope.runs` or source rows; B4 ready Tasks only for the bound Run.

## Revision 2: regeneration after the review of TASK-WF-planTheImplement-20261202-221117

Report: .dev/reflect/pre-planTheImplement-20261202221309/REPORT.md. Findings: .dev/reflect/pre-planTheImplement-20261202221309/adversarial/merged-output.md. The plan of Revision 1 had 5 blocking findings. The new plan must fix all five, with the fixes chosen there:

- B1: the scope guard removes the bound Run's workerless ready-Task observations, because they carry the Task id as `dispatch`. Record those ids when the rows are created and let the guard keep them; add a test.
- B2: a worker admitted by its list row can show another project's `terminal.worktreePath` in its `worker-show` answer, and the report prints it. Keep the worker by admitted dispatch id but replace a path outside the scope with the admitted list-row path (never blank it); test the exact disagreement.
- B3: tests broken by the Run rules of the Run-gating and command tasks have no owner (seven ranges in `tests/sweep/test_cli_contract.py`, `tests/sweep/test_probes_allowlist.py:1017-1029`, the `_ctx` default Run, `_rows`, hand-built rows, `tests/sweep/test_readonly.py:456-459`, the shared `_world`). A task after the gating tasks must own them and name the assertions allowed to change.
- B4: the call-set assertion `tests/sweep/test_readonly.py:454` cannot hold for a `--run` Run with no workers; drive it through a bound Run and state the new exact call set.
- B5: an untied `--run` Run loses the "Run not confirmed" note (`classify.py` `_origin_unknown`). Chosen fix: no `task-list` call and no `classify.py` change; write the same unscanned `task-list` source rows the failure path writes today.

Medium findings that counted toward the route and must not be repeated: ledger Run whose `worker-list` fails loses its note and flag; ledger Runs never bound (docs); hidden ready Tasks give no coverage row; empty-id ledger entries reach `worker-list` (documented exception); `--run` never shows ready Tasks (docs). Notes: the bound Run's ready Tasks are published without an ownership check (documented limit); `_origin_unknown` is defined at `classify.py:697`; a reference row with neither `repoId` nor `repo` counts as no reference row.

## Revision 3

- Replaces package: TASK-WF-planTheImplement-20261203-054843 (archived under .dev/tasks/archive/TASK-WF-planTheImplement-20261203-054843/)
- Review report: .dev/reflect/pre-planTheImplement-20261203055048/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 4

- Replaces package: TASK-WF-planTheImplement-20261203-055733 (archived under .dev/tasks/archive/TASK-WF-planTheImplement-20261203-055733/)
- Review report: .dev/reflect/pre-planTheImplement-20261203055048/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
