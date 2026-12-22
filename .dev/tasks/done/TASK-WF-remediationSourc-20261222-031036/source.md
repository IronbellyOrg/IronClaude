# Remediation: Troubleshoot Report, plan gate binds the publish-ok record to the fetch URL of origin (issue 1215)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/troubleshoot/bug-plan-gate-binds-publish-ok-record-20261222013146/REPORT.md

## Summary

The plan gate takes the repository identity from the download address of origin (`git remote get-url origin`, `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` line 1895), while a push goes to every push address of origin. A publish-ok record written for the download repository therefore lifts a refusal for a push to a different repository. The fix reads `git remote get-url --push --all origin`, reduces every line to owner/repo with the existing four patterns, and returns an identity only when there is at least one line, every line is a valid owner/repo and all lines are equal; otherwise it returns None and the gate fails closed. The writer (`publish_ok_record`) never reads git, so it needs wording changes only: the `--repo` help in `cli.py`, a docstring in `approval_record.py`, and line 491 of `src/superclaude/core/WORKER-CONTRACT.md`. The plugin copy of `remediate.py` must be a byte copy after the edit. The report status is partial because the git behaviour for `get-url --push --all` was read from git's manual and not run, so the first task must capture a failing run of the new test before the fix, and the last task is an independent review of the whole change.

## Files

- `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (`_origin_repository` and the two reasons in `_gate_record`, with their docstrings)
- `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (byte copy of the edited file, pinned by `tests/skills/test_workflow_remediation.py` lines 2974-2978)
- `src/superclaude/cli/issue_pipeline/cli.py` (the `--repo` help of `publish-ok`, lines 455-460, names the push destination)
- `src/superclaude/cli/issue_pipeline/approval_record.py` (docstring only, lines 488-489)
- `src/superclaude/core/WORKER-CONTRACT.md` (line 491, the caller wording for the repository argument)
- `tests/skills/test_plan_gate.py` (new tests after line 675)
- `tests/skills/test_plan_gate_record_schema.py` (new tests that the read asks git for the push URLs)
- `tests/skills/test_worker_contract.py` (one new pin on the new wording of line 491)
- `tests/issue_pipeline/test_publish_ok.py` (one new pin that the `--repo` help names the push destination)
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: its line 325 is pinned byte for byte by a key at `tests/skills/test_worker_contract.py` line 3443.

## Acceptance

- Write the new regression test first and run it against the unmodified gate; record the failing output (a different pushurl with a record for the download repository exits 0 with approved_by_record true). This is the negative witness for the pipeline hardening closure.
- In the new tests isolate git configuration with `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` set to `os.devnull`, so a developer's global insteadOf settings cannot leak in.
- A different pushurl lifts nothing for a record written for the download repository (fails before the fix, passes after the fix; this is the issue's test).
- A record written for the push repository is honoured.
- Two pushurls naming different repositories are refused, and two pushurls in https and ssh form of one repository are honoured.
- Every push URL form (https with and without .git, scp-like, ssh with and without a port, https with credentials) reduces to the same owner/repo; an unreadable pushurl among several is refused; an empty output is refused.
- A pushInsteadOf rewrite to another owner lifts nothing, and an insteadOf alias is expanded before the identity is read.
- No reason text contains a raw URL (a URL can carry a token); the substring "origin cannot be read" stays in the unreadable reason because an existing test asserts it.
- New text in `remediate.py` keeps the literal words git push, git add, git commit and gh pr out, because a write-verb scanner in `tests/skills/test_worker_contract.py` reads the skills tree.
- The plugin copy of `remediate.py` is a byte copy of the source copy, made after the last edit.
- The new wording of `WORKER-CONTRACT.md` line 491 keeps the pinned phrases of `tests/skills/test_worker_contract.py` lines 7398-7409, and a new test pins the text `get-url --push --all origin`.
- Run `uv run pytest tests/skills tests/issue_pipeline`, `make lint` and `uv run ruff format --check src/ tests/`; all pass. Save their output.
- Run the new tests after the fix and record the passing output (the positive witness).
- An independent final review consumes the full diff of the branch against origin/integration, including uncommitted work, and checks the fail-closed cases (this is the off-path review of the pipeline hardening closure).
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/troubleshoot/bug-plan-gate-binds-publish-ok-record-20261222013146/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/troubleshoot/bug-plan-gate-binds-publish-ok-record-20261222013146/audit.log
- Hypothesis card (chosen, Tier 1): /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/troubleshoot/bug-plan-gate-binds-publish-ok-record-20261222013146/tier1-hypothesis.md
- Test design card (quality-engineer): /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/troubleshoot/bug-plan-gate-binds-publish-ok-record-20261222013146/tier2-quality-engineer-hypothesis.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/troubleshoot/bug-plan-gate-binds-publish-ok-record-20261222013146/impact/impact.md
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/issues/1215/issue-summary.md

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261222-022934 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-022934/)
- Review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261222-022934-20261222023204/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
