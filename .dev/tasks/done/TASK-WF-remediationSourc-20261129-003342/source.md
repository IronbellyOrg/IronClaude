# Remediation: Troubleshoot Report (issue 879, ccsession test helper and launcher)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-879/.dev/troubleshoot/bug-ccsession-test-helper-reallaunch-copies-20261128212052/REPORT.md

The complete merged fix proposal (exact code and diff text, test rows, risks, open verification items, out-of-scope notes) is /home/coder/workspaces/worktrees/IronClaude/issue-879/.dev/troubleshoot/bug-ccsession-test-helper-reallaunch-copies-20261128212052/adversarial/merged-output.md and is the technical source for every task below.

## Summary

- Two independent defects were reproduced on demand. The launcher treats every exit code 1 from the shim upstream check as a refusal, so a crash of the check (a Python traceback also exits 1) prints an empty-reason refusal, and any other nonzero exit is ignored and the launcher starts a shim.
- The test helper `_real_launch` hands the script under test the tester's whole environment, tokens included.
- The recommended fix is one launcher branch (a refusal is exit 1 with a non-empty reason; every other nonzero exit, or exit 1 with no reason, is a failed check: message, exit 1, no shim), an inline PATH-only allowed list in `_real_launch`, five names added to the `_isolated` fixture, launcher tests that run the real script against stubbed and real crashing helpers, and a CHANGELOG bullet.
- Nothing in the fix or its tests has been run. The closure of the pipeline-hardening wave is NOT PROVEN until the positive replay and an off-path review are done.
- Decisions recorded for this work (from the story file and the issue summary): both defects are fixed in one small pull request; the shim port window logic is not touched; the 30 repeat runs are done once after the fix and the result is written in the issue, and if the fix for issue 352 (pull request 908) already explains the earlier failures that is said in the pull request and the run count stays at one batch.

## Files

- `src/superclaude/skills/ccsession-tag/ccsession` — the branch at lines 1204-1208 (edit under `src/` only, then `make sync-dev`; never stage `.claude/`)
- `tests/unit/test_ccsession_tiers.py` — `_real_launch` (inline PATH-only allowed list, explicit `CCSESSION_MODELS_REFRESH`, delete the `env.pop("CC_SHIM_PORT", None)` line), five names added to the `_isolated` delete list, one new environment test that captures the `env=` passed to `subprocess.run`
- `tests/unit/test_ccsession_tag.py` — launcher test helpers and failure rows (PATH-prefixed `python3` wrapper stub rows for exit 1 empty, 2 empty, 2 with output, 127; real-helper rows `CC_SHIM_PORT=abc` and `ANTHROPIC_BASE_URL=http://[::1/cli`; genuine-refusal controls), one statement per line so ruff E702 does not fire
- `CHANGELOG.md` — one bullet under `## [Unreleased]`

## Acceptance

- The launcher prints the unchanged refusal text and exits 1 only for exit code 1 with a non-empty reason; every other nonzero exit, and exit 1 with empty output, prints `the shim upstream check failed (helper exit N...)`, exits 1, and starts no shim; the helper's stderr stays visible; `models.py` is not edited.
- `_real_launch` builds its environment from PATH plus its own explicit settings and `extra`; a token sentinel and an unrelated variable exported in the test process do not reach the launched script; no second function named `_launch_env` is defined (one already exists at tests/unit/test_ccsession_tiers.py line 391).
- The new environment test fails when `os.environ.copy()` is restored anywhere in `_real_launch`, and the rows for exit 1 empty, 2 empty, 2 with output, 127, `port=abc` and `[::1` fail on the old launcher for the stated reason and pass on the new one (red first), while the genuine-refusal control and `test_launch_refuses_a_shim_address_as_upstream` pass on both.
- `uv run pytest tests/unit/test_ccsession_tiers.py tests/unit/test_ccsession_tag.py` passes in a clean shell and again with the five shim-tuning variables exported; every `_real_launch` caller stays green with the PATH-only list (widen only by a named variable, citing the test and its reader).
- Positive witness for the pipeline-hardening wave: the real-launcher replays of the report (CC_SHIM_PORT=abc, ANTHROPIC_BASE_URL=http://[::1/cli) print the failure text and not the refusal text on the fixed launcher, and the genuine-refusal replay still prints the unchanged refusal.
- The tier test file is run before and after the change, and the 30 repeat runs are done once after the fix with the result written in the issue.
- The change is limited to the files listed under Files
- No new lint or type errors introduced (`uv run ruff check` and `make lint`); `make sync-dev` and `make verify-sync` pass

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-879/.dev/troubleshoot/bug-ccsession-test-helper-reallaunch-copies-20261128212052/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-879/.dev/troubleshoot/bug-ccsession-test-helper-reallaunch-copies-20261128212052/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-879/.dev/troubleshoot/bug-ccsession-test-helper-reallaunch-copies-20261128212052/tier2-quality-engineer-hypothesis.md
- Merged fix proposal: /home/coder/workspaces/worktrees/IronClaude/issue-879/.dev/troubleshoot/bug-ccsession-test-helper-reallaunch-copies-20261128212052/adversarial/merged-output.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-879/.dev/troubleshoot/bug-ccsession-test-helper-reallaunch-copies-20261128212052/impact/impact.md

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261128-222728 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261128-222728/)
- Review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261128-222728-20261128223057/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261129-002119 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261129-002119/)
- Review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261128-222728-20261128223057/re-review/review-2-of-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
