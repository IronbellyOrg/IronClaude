# Draft notes

## New material

- Inspected `origin/integration` at `9c2a1dd084782357646e6eaef0e670ba258bc324` on 2026-12-14 (`git rev-parse origin/integration`).
- The decision core rejects unknown values and holds pending or unobservable evidence (`src/superclaude/pr_submit/merge_guard.py:633`, `:647`).
- Existing decision tests cover pending and unobservable, and the protocol test pins the old wording (`tests/pr_submit/test_merge_guard.py:1347`, `tests/pr_submit/test_merge_guard_protocol.py:1208`).
- The probe records a completed marker with full head SHA and that a normal code review can start a security review automatically (`.dev/issues/1047/probe-results.md`, D7).
- Issue 1047 is closed and covers the final release condition (`related-issues.md`).
- Medium severity and High priority are inferred from the blocked release gate and the described manual workaround (`refs/create.md`, priority rules).
- The proposed allowed files, estimated 200-line limit, ordered workflow, tests, regression gates, reviewer checks, drawback and rollback are drafting additions based on the inspected protocol, core and tests and `refs/create.md`.
- Codegraph lookup tools and Augment search were unavailable; the integration revision was inspected with Git searches and reads. Graph CLI status was fresh at 2026-12-14T17:30:15Z.
- Assumption: the listed allowed files suffice to read and classify evidence while preserving the core's separation from network access.
- Assumption: a deterministic fixture can represent both receipt and marker without live GitHub access.

## Contradictions

None
