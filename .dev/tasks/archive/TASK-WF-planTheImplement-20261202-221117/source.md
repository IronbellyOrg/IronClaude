Plan the implementation of issue 1103 from the design of step 2 (@.dev/issues/1103/design/design-spec.md) and @.dev/issues/1103/issue-summary.md; include the two-project fixture test (tests/sweep/test_project_scope.py) and the unit tests of scope.py as plan tasks

## Revision 1: regeneration after the review of TASK-WF-planTheImplement-20261202-214025

The first plan was reviewed (report: .dev/reflect/pre-planTheImplement-20261202214447/REPORT.md, findings: .dev/reflect/pre-planTheImplement-20261202214447/adversarial/merged-output.md). It had 4 blocking findings. The new plan must fix all four:

- B1: the root checkout can lie outside the project folders (a root made with `git worktree add ../x`). The project folders must always include the root, so the guard, the tab filter and the worker admission keep it.
- B2: existing test data carries pathless or foreign worker rows, the captured world uses `/home/user/...` worker paths, hand-built contexts set no `bound_runs`, and the checks of the Run-family and guard tasks ran before the fixture task. The fixture migration must come first, must pass under the old code, and must name the affected tests.
- B3: a foreign ledger Run id leaked through two channels: the Run list of the context (header line and `scope.runs`) and the per-Run source rows. Both must be closed, and `collect` must hand the trusted Runs back so the command rebuilds the context.
- B4: ready Tasks may be published only for the bound Run, never for a Run that is only tied by one admitted worker.

Medium findings that counted toward the route and that the new plan must not repeat: no test for a truncated listing or for Orca unavailable; an unreadable `.git` test that depends on permission bits; the ids of the rows under the worktree folder not spelled out; the guard comparing a different path from admission; an own ledger Run with no workers being pruned without a test; the origin-call-failed note lost when a Run is pruned.
