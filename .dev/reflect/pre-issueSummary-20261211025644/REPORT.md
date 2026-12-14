# Reflect report (UC-1, pre-execution): plan TASK-WF-issueSummary-20261211-025241

- Mode pre, tier 2, status partial (1 citation dropped by the evidence validator; convergence blocked by 2 HIGH unaddressed invariants).
- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261211-025241/source.md`. Tasklist: `.dev/tasks/to-do/TASK-WF-issueSummary-20261211-025241/TASK-WF-issueSummary-20261211-025241.md`. input_tree_sha256 82bdc79f... (7 files), no drift.
- Why tier 2: inferred requirement rows (7) outnumber parsed rows (3), so `coverage_degraded: parsed-sparse` forbids the Tier 1 stop; the blind calibration of the Tier 1 card also came back 0.51.
- Reviewers: haiku (qa lens) and opus (refactorer lens); executor class sonnet excluded; legacy rotation (gateway aliases). Merge: adversarial debate, 2 advocates, one fault-finder, merge executor. Verdict FAIL.

## Coverage

All 3 parsed requirements and all 7 inferred rows map to tasks (coverage_pct 1.0, union 1.0). Matrix: `artifacts/coverage-matrix.md`.

## Findings (merged; graded by the blocking rule)

Blocking (4):
- M-01: Task 6's "count 1 by the same whole-word search" counts note mentions (#721 is at register lines 87, 114, 115), so a correctly registered number fails the check.
- M-02: Task 5 scans outside the register and end sections, so 13 numbers cited only in the end section (824, 898, 960, 964, 969, 972, 979, 983, 984, 985, 986, 1032, 1036) are never triaged, and Task 6's rewrite of the bullet can drop #984 and #985.
- M-03: Task 8's allowed-hunk list omits the change-log lines that Tasks 3 and 4 may fix (conditional on Task 3 finding a fix there).
- M-04: The frozen-line set is never defined at line level; verdicts sit inside prose lines, claim-table rows and `decided cover:` lines.

Medium (7): Task 6 diff check names no baseline (M-05); `mk_review.py` docstring placement (M-06); cross-repository tokens excluded by the scan rule (M-07); "after the last row" lands in the wrong table (M-08); feed and log line numbers are draft line numbers (M-09); the 15 Task 11 lines are listed only in `retries/T11/review-2.md` (M-10); `gh pr view --json` has no `stateReason` (M-11).

Notes (7): M-12 to M-18 (Task 7 dependency, per-file comment wording, dated header statements, bare `#<n>` repository, constraint wording, duplicate-digit numbers, shellcheck hook).

Dropped: reviewer 2 F11 (not a defect). Full list with evidence: `adversarial/merged-verdict.yaml`.

## Grounding Gaps and degradations
- One citation dropped and replaced (M-09: `review-2.md:9` to `:10`).
- Codegraph index had unresolved references (`graph:stale-edges`); Grep and Read were used.
- Memory files and the metrics jsonl were not written (out of scope for a plan run).
- Recorded protocol deviations are listed in `return-contract.yaml` under `telemetry.deviations_from_protocol`.

## Recommendation
Repair the four blocking findings in the plan (Wave 4R, surgical route), then re-review once.
