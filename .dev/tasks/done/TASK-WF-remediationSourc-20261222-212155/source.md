# Remediation: Troubleshoot Report (launch-level guard refuses orca skills get and orca skills list)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/troubleshoot/bug-launch-level-guard-blocks-orca-skills-20261222200225/REPORT.md

## Summary

The guard hook src/superclaude/hooks/scripts/launch-level-guard.sh refuses `orca skills get <name>` and `orca skills list` at every launch level (W, WA, F, FS), for bare `orca` and for an absolute path to the shim alike. The Orca verb-pair list at lines 624-625 has no `skills` pair, so both fall to the default arm at line 632, which adds the ESCAPE class, and line 967 denies it. A `bash -x` trace of the real hook shows line 632 is the only line that adds the class for these commands. The fix is to add the two pairs `'skills get'` and `'skills list'` to the existing read-only arm (end line 625 with `... | 'orchestration worker-show' | 'skills get' | 'skills list')`), so the glob rule at lines 626-627 applies to them unchanged. The pairs `skills install`, `skills update`, `skills share` and `skills installed` keep their pair, are not on the list and stay ESCAPE. The CLI help shows neither `get` nor `list` has an option that writes (options: help, json, pairing-code, environment, topic, full, reference, references); both read bundled content locally.

## Files

- src/superclaude/hooks/scripts/launch-level-guard.sh: add the two pairs at line 625; change nothing else in this file and leave the version stamp at 6
- plugins/superclaude/hooks/scripts/launch-level-guard.sh: the same edit, so the two files stay byte-identical
- tests/hooks/test_launch_level_guard.py: add rows to the lists NONE_BASH (allowed) and ESCAPE_BASH (refused); these lists are run at all four levels by _oracle_params
- tests/hooks/test_launch_level_guard_worker.py: add one allowed group and one refused group for a bound worker next to the existing Orca rows (lines 283-321)

## Acceptance

- REQ-1636001: `orca skills get <name>` and `orca skills list` (bare `orca` or an absolute path to the orca shim) are allowed for a bound worker at every launch level; `skills install`, `skills update`, `skills share` and `skills installed` with extra words stay ESCAPE.
- REQ-1636002: tests in the launch-level guard test file cover each allowed and refused form, including the glob rule (LL_GLOB).
- REQ-1636003: the plugin mirror of the hook is updated; `make verify-sync` and the hook tests pass.
- Allowed rows to add: `orca skills get orchestration`, `orca skills list`, `orca skills list --json`, `orca skills get orchestration --reference recovery-and-cleanup`, `orca skills get orchestration --full`, and the first two by the absolute shim path `/home/coder/.config/orca/linux-orca-cli-shim/orca`.
- Refused rows to add: `orca skills install x`, `orca skills update x`, `orca skills share x`, `orca skills installed foo`, `orca skills get *`, `orca skills list *`, `orca skills get orchestratio[n]`, `orca --json skills get x`, `orca skills`.
- The existing test `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` in tests/hooks/test_launch_level_guard.py and the mirror byte-equality test in tests/hooks/test_launch_level_guard_l2_tokens.py keep passing without edits.
- The deny message text is unchanged (tests compare it byte for byte).
- The change is limited to the files listed under Files.
- No new lint or type errors introduced.

## Constraints from the diagnosis

- Do not bump the version stamp `# launch-level-guard-version: 6`: the issue does not ask for it and a bump stops every claim on every machine until `superclaude install --force` runs. It is recorded in the report as a follow-up for the owner.
- Run the new tests through the real hook (the repo's `_run` helper), never through a helper that replaces the hook, and confirm the new allowed rows are refused before the edit and allowed after it.
- Edit under src/superclaude and the plugin mirror only; never stage anything under `.claude/`.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/troubleshoot/bug-launch-level-guard-blocks-orca-skills-20261222200225/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/troubleshoot/bug-launch-level-guard-blocks-orca-skills-20261222200225/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/troubleshoot/bug-launch-level-guard-blocks-orca-skills-20261222200225/tier1-hypothesis.md
- Trace of the failing run: /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/troubleshoot/bug-launch-level-guard-blocks-orca-skills-20261222200225/artifacts/xtrace-1636.txt
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-1636/.dev/issues/1636/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261222-202535 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-202535/)
- Review report: .dev/reflect/pre-remediationSourc-20261222202847/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
