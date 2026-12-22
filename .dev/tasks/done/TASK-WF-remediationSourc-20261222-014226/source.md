# Remediation: Troubleshoot Report (eval run leaves run and homes folders after rejecting an invalid selection)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-561/.dev/troubleshoot/bug-eval-run-creates-run-homes-20261222011926/REPORT.md (GitHub issue IronbellyOrg/IronClaude#561).

## Summary

In the eval run command, both folder-creation calls (the per-run folder and its homes child) run before the suite is looked up, loaded and before the requested eval ids are checked. Each of those three checks can exit with code 2 and leaves the folders behind. Suite lookup and loading write nothing, so the checks can run first. The fix postpones folder creation until the selection checks pass. It does not delete folders after a failure. Confidence is 0.93 and the diagnosis stopped at Tier 1.

Impact warning: eval_run has 0 production callers and 1 test dependent in the index (tests/cli/eval/test_no_mcp_skip.py), so the change is contained. Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-561/.dev/troubleshoot/bug-eval-run-creates-run-homes-20261222011926/impact/impact.md

## Files

- src/superclaude/cli/eval/commands.py
- tests/cli/eval/test_eval_run.py

## Proposed change

Keep the scratch-root validation block (resolve_scratch_root and compose_run_dir, no writes) first in eval_run, so a scratch-root violation still wins. Move the suite resolution, suite load and eval-id filtering block so that it runs directly after that validation block and before any mkdir. After it, create the run folder, extend the runtime allowlist with the run folder and the homes path, create the homes folder, then run the hook-coverage gate unchanged. Update the H5a ordering comments to match. Do not touch resolve_scratch_root, compose_run_dir, coverage_gate or the exit-code constants.

## Acceptance

- An unknown suite name exits with code 2 (SuiteNotFound) and creates no per-run folder and no homes folder under the output root passed with the output-dir flag.
- An unknown eval id exits with code 2 (EvalNotFound) and creates no per-run folder and no homes folder under the output root.
- A suite that fails to load exits with code 2 (SuiteLoaderError) and creates no per-run folder, if a model-free broken manifest fixture is cheap to build.
- A valid run (real suite, eval E1, no-pty) still exits 0 and writes its summary files under the run folder.
- An output directory outside the scratch-root allowlist still exits with the scratch-root violation code and writes nothing.
- The hook-coverage gate behavior is unchanged.
- The tests are model-free and run no live model call.
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-561/.dev/troubleshoot/bug-eval-run-creates-run-homes-20261222011926/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-561/.dev/troubleshoot/bug-eval-run-creates-run-homes-20261222011926/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-561/.dev/troubleshoot/bug-eval-run-creates-run-homes-20261222011926/tier1-hypothesis.md
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-561/.dev/issues/561/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261222-012141 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-012141/)
- Review report: .dev/reflect/pre-remediationSourc-20261222012303/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
