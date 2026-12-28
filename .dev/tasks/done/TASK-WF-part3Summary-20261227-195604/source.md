# Summary: #1777 Part 3, the thirteen robustness findings

Part 3 of 4 of issue 1777 (the approved split). Parts 1 and 2 merged as PR 2036 and PR 2043. One pull request against `integration`; no follow-up issues. Scripts are under `src/superclaude/skills/sc-issue-protocol/scripts/`. The statements come from the audit report `.dev/audits/fable-consolidated/areas/15-skill-issue.md` at commit ef0a4989.

- C-0802, `estimate_lookup.py`: the summary and the result record are replaced through a temporary file with a fixed name, and a kept summary is restored by an in-place write.
- C-0803, `estimate_lookup.py` (preflight): a project copy of the estimate agent is accepted when it equals a file of the repository being worked on, and the path is split to avoid the source-path check.
- C-0804, `eval_allowed_files.py` (`select`): the model is chosen from whatever `results.json` is on disk.
- C-0805, `eval_allowed_files.py`: the proxy counts as ready when anything listens on the chosen port.
- C-0807, `issue_criteria.py` and `precedent_lookup.py`: the atomic writers leave the summary readable by its owner only.
- C-0808, `issue_criteria.py` (`append`): inside an unclosed code fence the command crashes or reports success while the block is hidden.
- C-0809, `issue_prepare.py`: the watcher config and defaults are matched to the repository with exact letter case.
- C-0810, `issue_prepare.py`: a failed read of the issue's field values is treated as no value set.
- C-0812, script runners: output that is not valid text raises instead of being reported.
- C-0814, `orca_worktree.py`: the launch report names the wrong pre-push hook version and too few protected branches.
- C-0816, `orca_worktree.py` (`enforce`): `--level` is required and never read, and the module text does not list the subcommand or three prompt options.
- C-0817, `precedent_lookup.py`: a closing reference with a null repository crashes the lookup, and every invalid derived entry is reported as `bad_merge_commit`.
- C-0818, `precedent_lookup.py`: the revert check compares the repository name with exact letter case.

Wanted: each finding fixed with a test that fails without the fix, or recorded as not a defect with the line that shows it. The pull request body has one line per finding and names the issue with `Refs`. Tests, lint and sync pass: `uv run pytest tests/skills -q -k issue`, `make lint`, `make sync-dev && make verify-sync`.

Not in this part: the findings of part 4.

## Revision 1

- Replaces package: TASK-WF-part3Summary-20261227-194815 (archived under .dev/tasks/archive/TASK-WF-part3Summary-20261227-194815/)
- Review report: .dev/reflect/pre-part3Summary-20261227195300/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part3Summary-20261227-195324 (archived under .dev/tasks/archive/TASK-WF-part3Summary-20261227-195324/)
- Review report: .dev/reflect/pre-part3Summary-20261227195300/rereview-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
