---
mode: pre
status: partial
finding_counts: {blocking: 2, label_high: 0, medium: 4, note: 3}
---

# Pre-execution review of the plan for issue 1969

## In plain words

Background: one independent reviewer (Opus, read-only) checked the plan against its source.
What each answer does: No answer needed.
Risks: this was one reviewer only. The reflection skill's Tier 2 panel, debate merge, blind calibration and evidence-validator pass were not run, so its status is partial.

## Findings (plan lines refer to TASK-WF-issueSummary-20261227-064218)

- F1 Blocking (Decision): Task 1's allow-list addition omits `py-cpuinfo2`, which the dev extra installs through pytest-benchmark (`uv.lock:1186`); `scripts/dependency_baseline.txt:49` has only `py-cpuinfo`, so `make verify-deps` (`scripts/verify_deps.py:77-95`) and Task 1's own criterion fail. Fix: add `py-cpuinfo2` to the list and name it in the criterion.
- F2 Blocking (Decision): Task 4 does not say the two measured runs go one after the other. `tests/cli/test_verify_sync_hooks.py:86-135` rewrites and restores real source files, so overlapping runs can damage the tree and distort both times. Fix: state sequential runs with no other full run in this tree during a measurement.
- F3 Medium: `uv.lock` is ignored by git (`.gitignore:231`), so "the lock diff" has no committed base. Fix: copy the lock before `uv lock`, compare with the copy, never force-add it.
- F4 Medium: Task 2's criterion about files failing only under parallel workers needs Task 4's full run and writes `t4-runs.md`. Fix: move it to Task 4; a resulting code change means repeating the affected checks and both runs.
- F5 Medium: `PROJECT_INDEX.md:107` says `make test` runs `uv run pytest`; no task names it. Fix: add it to Task 3.
- F6 Medium: Task 2's collection comparison does not fix the environment. Fix: collect both sides after the dev extra is installed, on the same tree.
- F7 Note: a plain `git diff` hash misses untracked files.
- F8 Note: `docs/designs/issue-watcher.md:850` cites `Makefile:13-15`.
- F9 Note: `tests/ci_support/lanes.yaml:6` header names only the lint job as the serial runner.

## Verdict

FAIL (2 blocking).
