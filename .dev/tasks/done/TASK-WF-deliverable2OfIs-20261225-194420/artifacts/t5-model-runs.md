# Model runs of the codegraph evaluation (Task 5, FR-2.4)

Model runs: not run.

Reason, from section 6 of the evaluation record (`./artifacts/codegraph-evaluation.md`, line 86 onward): the callers query found no true caller that both the impact list and `git grep` missed, in either case. The closest caller is `invoice_lines` (returned but rejected by the call-line check): `git grep` missed it, but the impact list found it. FR-2.4 allows model runs "only if the callers query shows a true caller that the other two sources miss", and that did not happen. The trigger line itself is in `./artifacts/t2-callers-comparison.md`, section 6.

What follows from that:

- No agent was started for a run, on any model. No GLM model was used. No copy of the repository was built for a run.
- No size was sent to the coordinator and no go was asked for, because there was nothing to approve.
- No run was rejected for a read or search under `.dev/` of this checkout, because there was no run.
- The adoption table of the evaluation record needed no change in this task. Its callers row was written as `no-build` with the false-findings cell "not measured, no model run" in Task 4, and it holds no `pending model runs` row.
- The two copies of the record are still byte-identical: `cmp ./artifacts/codegraph-evaluation.md .dev/issues/1793/codegraph-evaluation.md` prints nothing and ends with exit 0.
- No test file was added or changed by this task, and no run is wired into the test suite.
- No run record was generated, so nothing over 1000 lines exists to be kept outside the package.
