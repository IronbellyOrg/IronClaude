# Remediation: Sweep drops every Orca Run because the worker-list reader ignores the top-level workspace field

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1614/.dev/troubleshoot/bug-sweep-drops-every-orca-20261222171640/REPORT.md

## Summary

The sweep reader `_list_row_path` in `src/superclaude/cli/sweep/probes.py` returns a worktree path only from `resource.worktreeId` or `projection.workspace.id`. Current concise Orca worker-list rows carry a top-level `workspace` string shaped `<uuid>::<absolute path>`, so the reader returns None for every row. A ledger Run that is not bound then reaches `continue  # no row, no flag, no further call` in `_orca_reads` before it counts the unreadable rows or is trusted, so the report prints `Scope: Runs none` and no source row records the loss. The fix reads the top-level `workspace` string after the two existing sources and counts the rows of a ledger Run whose listed rows all lack a path in the existing `orca worker rows` source row, without naming the Run or any path.

## Files

- `src/superclaude/cli/sweep/probes.py` — read the top-level `workspace` string in `_list_row_path` after the two nested sources and name all three sources in its docstring; in `_orca_reads`, inside `if ledger_run and not tied:` and before `continue`, add `pathless_total += len(pathless)` when the list was read, the Run has workers and every worker lacks a path
- `tests/sweep/test_probes_allowlist.py` — regression tests for the path reader: a concise row returns its path, the older resource and projection shapes still do, the order of sources is kept, a non-string or relative value gives None
- `tests/sweep/test_cli_contract.py` — regression tests through the command interface: a ledger Run of concise in-scope rows is listed in scope.runs, a ledger Run of all-pathless rows shows in the orca worker rows source row without its Run id, a ledger Run whose rows carry valid out-of-scope paths leaves no trace
- `tests/sweep/fixtures/captured-worker-list-concise.json` — sanitized worker-list page of the current concise shape
- `tests/sweep/fixtures/SOURCES.md` — record the source of the new fixture and the sanitize rules it follows

## Acceptance

- A concise worker-list row (top-level `workspace` string of the form `<id>::<absolute path>`) yields its worktree path from `_list_row_path`, and rows of the older resource and projection shapes still yield theirs
- A sweep over a ledger Run whose rows are concise and inside the project scope lists that Run in scope.runs, so line 2 of the report is not `Scope: Runs none`
- A ledger Run whose listed rows all lack a readable path adds to the `orca worker rows` source row and the report names neither that Run nor any path or id of another project
- A ledger Run whose rows carry valid paths outside the project scope still leaves no trace in the report
- The new concise-row test and the unreadable-Run test fail on the code before the change and pass after it: `uv run pytest tests/sweep -q`
- At least one new test runs the whole sweep command (`CliRunner().invoke(sweep_group, ["run", ...])`, the pattern of `tests/sweep/test_project_scope.py`) against a ledger Run of current-shape rows, and its failure on the old code is observed and recorded before the code change is made
- `make test`, `make lint` and `make verify-sync` pass, and only the files listed under Files change, fewer than 200 changed lines in all
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1614/.dev/troubleshoot/bug-sweep-drops-every-orca-20261222171640/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1614/.dev/troubleshoot/bug-sweep-drops-every-orca-20261222171640/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1614/.dev/troubleshoot/bug-sweep-drops-every-orca-20261222171640/tier1-hypothesis.md
- Issue summary: /home/coder/workspaces/worktrees/IronClaude/issue-1614/.dev/issues/1614/issue-summary.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1614/.dev/troubleshoot/bug-sweep-drops-every-orca-20261222171640/impact/impact.md

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

NOT PROVEN — failed hardening wave: HC1, HC3, HC5. This is a diagnosis-time result. The plan's regression tests carry the HC1 proof (a replay through the sweep command with a current-shape fixture, failing before the code change and passing after it). Three more modules read the same worker-list field by the old names (`src/superclaude/cli/sweep/ledger.py:76-80`, `src/superclaude/cli/coord_standing/owned.py:176-184`, `src/superclaude/cli/observe/parse.py:68-78`); issue 1614 forbids changing them, so they stay a recorded follow-up candidate for the coordinator. The evidence cards are under .dev/troubleshoot/bug-sweep-drops-every-orca-20261222171640/ (hardening-hc0.md, hardening-hc1-runtime-entrypoint.md, hardening-hc2-contract-ledger.md, hardening-hc3-unmask-sweep.md, hardening-verdict.md).

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261222-172949 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-172949/)
- Review report: .dev/reflect/pre-remediationSourc-20261222173231/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-remediationSourc-20261222-180331 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-180331/)
- Review report: .dev/reflect/pre-remediationSourc-20261222173231/re-review-2-REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
