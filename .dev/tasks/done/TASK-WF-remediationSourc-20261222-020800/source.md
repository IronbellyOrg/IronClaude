# Remediation: Troubleshoot Report (issue 560, eval run coverage failure labelled eval doctor)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-560/.dev/issues/560/worker-debug/troubleshoot/REPORT.md

## Summary

`eval run` and `eval doctor --check-coverage` both build their coverage-failure message in `_format_coverage_missing_roster` (src/superclaude/cli/eval/commands.py, lines 642-647), and that function writes the label "eval doctor" as a fixed string, so `eval run` prints the doctor label. A model-free run of both commands printed identical stderr and exit code 2. The fix is to pass the command name into the function and update the test and the guide, leaving the roster lines, the exit code and the gate order alone.

Impact warning (sc:impact-protocol, symbol `_format_coverage_missing_roster`): 2 production dependents, `doctor` (call line 920) and `eval_run` (call line 1828), both verified; one indirect test helper (`_no_mcp_runtime_wired`, tests/cli/eval/test_no_mcp_skip.py:438) that does not name the formatter or the message. Degraded tokens: graph:ambiguous (a second copy of the function sits in an eval fixture folder under .dev/eval-workspaces and is out of scope), graph:unresolved.

## Files

- `src/superclaude/cli/eval/commands.py` — add a required `command: str` parameter to `_format_coverage_missing_roster`, build the first line as `f"{command}: coverage gate FAILED — uncovered matcher patterns:"`, pass `"eval doctor"` at the doctor call (line 920) and `"eval run"` at the run call (line 1828)
- `tests/cli/eval/test_coverage_gate_integration.py` — make the `eval run` test (around lines 238-266) assert the first stderr line starts with `eval run: coverage gate FAILED` and that `eval doctor:` is absent, and the `eval doctor --check-coverage` test (around lines 144-163) assert the first stderr line starts with `eval doctor: coverage gate FAILED`; use the existing CliRunner fixtures so no model runs
- `docs/testing/v5.0.0/user/D15-eval-harness.md` — update line 28 (the observed-as-coded bullet), lines 445-450 (expected output block for `eval run`), line 459 (the sentence saying the message starts with `eval doctor:`) and the source cite at line 461; keep the doctor rows (line 543) unchanged

## Acceptance

- REQ-560001: An `eval run` coverage failure identifies `eval run`.
- REQ-560002: An `eval doctor --check-coverage` failure still identifies `eval doctor`.
- REQ-560003: The uncovered-pattern roster and exit 2 rejection behavior remain unchanged: the text `coverage gate FAILED` stays contiguous, `uncovered matcher patterns:` stays, roster lines stay `  - {event}: {pattern}`, exit code stays 2, the gate stays before worker dispatch, and the `coverage_missing:` artifacts stay as they are.
- REQ-560004: A regression test distinguishes both callers without launching models or weakening coverage enforcement.
- REQ-560005: Update `docs/testing/v5.0.0/user/D15-eval-harness.md:445-450`, which currently records the doctor-labelled output as expected for run; this changes the documented diagnostic label, not coverage policy.
- The tests in tests/cli/eval/test_coverage_gate.py and tests/cli/eval/test_coverage_gate_integration.py pass (34 passed before the change), and the repository's own test and lint commands from the Makefile pass.
- The change is limited to the files listed under Files.
- No new lint or type errors introduced.
- Out of scope, do not change: the other `eval doctor:` literals in commands.py (lines 499, 518, 602, 856, 876, 879, 911), src/superclaude/cli/eval/coverage.py, the corrupt settings.json header-only output, the v6.4.0 and master-51f0c9a1 testing guides, docs/testing/v5.0.0/post-release-report.md, and the fixture copy under .dev/eval-workspaces.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-560/.dev/issues/560/worker-debug/troubleshoot/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-560/.dev/issues/560/worker-debug/troubleshoot/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-560/.dev/issues/560/worker-debug/troubleshoot/tier1-hypothesis.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-560/.dev/issues/560/worker-debug/troubleshoot/impact/impact.md
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-560/.dev/issues/560/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261222-013107 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-013107/)
- Review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261222-013107-20261222013354/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261222-020120 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-020120/)
- Review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261222-013107-20261222013354/rereview-1.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
