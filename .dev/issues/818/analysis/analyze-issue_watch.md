# Analyze (deep): paths touched by #818 (W10, permissions of launched sessions, FU-6)

Scope: `src/superclaude/cli/issue_watch/`, `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher.md`, `tests/issue_watch/`. Checked against `origin/integration` 488b1dda8 on 2026-12-01. codegraph was not used; Grep, Glob and Read only.

## Findings

1. **No code reads the session's permission mode.** The only "permission" hits in `src/superclaude/cli/issue_watch/*.py` are the collaborator query (`generate.py:12,123`) and a file-open comment (`record.py:396`). The launch builds a 12-element argv (`launch.py:144`, `launch_argv`) with no permission flag; `tests/issue_watch/test_launch.py:169-174` and `test_security_invariants.py:16` (T10) pin that. The mode is therefore whatever Orca and ccsession give the agent by default. `CCSESSION_PERMISSIONS=default` (issue 390, PR 403) starts Claude without the bypass; unset means the bypass applies (per the round 2 findings). The mode of the poll-launched session is UNVERIFIED until the live test runs.
2. **The record half has no home named in the issue.** "S17 record" belongs to the superseded unification plan. The runbook names `docs/designs/issue-watcher-live-test.md` (setup.md:619) as the record the owner commits; it does not exist. The runbook already requires "Record the mode you saw" (setup.md:585, :628), so the record half is a documented step that has not been run.
3. **The block half conflicts with built behaviour and open rules.** `defaults.py:28` `BUILTIN_APPROVER_LOGINS = ("ironbelly", "clayphi")` and `generate.py:233-247` already produce more than one approver. `cycle.validate_approvers` (`cycle.py:323`) accepts any number of ids. `cli.py:203-224` (check-config) warns only on `approver_is_launch_account`. Open #753 says every maintainer and admin must always be allowed to approve. A refusal in check-config or the cycle would reject the generated config. Only a flag (warning) fits.
4. **"Per-actor" is limited by #722.** The owner and AI helpers share one GitHub login, so a per-actor permission check cannot tell a person from an agent. A real per-actor check is blocked by that decision, not by code.
5. **The ship gate is open now.** `launch.py:48` `GOVERNED_LEVELS_ALLOWED = True` (PR #851). Governed claims can launch, so the mode record matters more than when the issue was written.
6. **Blast radius.** `validate_approvers` and the approvers file are read by the watcher cycle (`cycle.py:718`, `:948`, `:1081`) and by `issue_pipeline/stage_predicates.py`. Any approver-set rule touches both. `cli.py check-config` is the lowest-risk place for a flag.

## Options for the "block or flag" half

| Option | Fits | Cost |
|---|---|---|
| Doc-only: record the mode in the live-test record; keep the runbook sentence | R38, #753, argv pin | XS; needs the owner's live test |
| Flag: `check-config` prints `warning: multiple_approvers_before_fu6` | #753 (warns, does not refuse) | S; one test in `tests/issue_watch/test_cli.py` |
| Refuse: reject a second approver | none (breaks generated config, #753) | not recommended |
| Fold into #823 (W15) | owner precedent (#813 closed that way) | closes #818 |

## Open questions for the owner

- Is the "block or flag" half dropped (then fold the single recorded fact into #823)?
- Does the live test still run, and who records the observed mode in `docs/designs/issue-watcher-live-test.md`?
- Does the owner's 2026-11-14 acceptance of "permission checks off" (setup.md:627, first test session only) extend to the claim session and the worker?
