# Summary: #1777 Part 2, the eight input-check findings

Part 2 of 4 of issue 1777 (the approved split). Part 1 merged as PR 2036. One pull request against `integration`; no follow-up issues. Scripts are under `src/superclaude/skills/sc-issue-protocol/scripts/`. The statements come from the audit report `.dev/audits/fable-consolidated/areas/15-skill-issue.md` at commit ef0a4989.

- C-0797, `build_shortlist.py` (`group_text`): an issue body can hold a `========` fence line and move its own text outside the data block of the judge file.
- C-0798, `clickup_claim.py` (`_retry_after`): the wait after HTTP 429 has no upper limit.
- C-0799, `clickup_claim.py` (`request`): the ClickUp token follows a redirect to another address.
- C-0800, `estimate_filter.py` (`build_input`): issue text can add its own "Merged pull requests" or "Commits" section to the estimate input.
- C-0801, `estimate_lookup.py` (`_place_block`): the estimate block markers are counted anywhere in the summary, also inside quoted text or code.
- C-0806, `eval_allowed_files.py`: the base commit of a case reaches `git archive` unchecked; the picker id and case number go into file names unchecked; a missing `tar` leaves the `git archive` process behind.
- C-0813, `orca_worktree.py` (the copy into the worktree): a symlinked source file is followed.
- C-0815, `orca_worktree.py` (`cmd_pending`): the full-submit record reads its branch from any folder the caller names.

Wanted: each finding fixed with a test that fails without the fix, or recorded as not a defect with the line that shows it. The pull request body has one line per finding and names the issue with `Refs`. Tests, lint and sync pass: `uv run pytest tests/skills -q -k issue`, `make lint`, `make sync-dev && make verify-sync`.

Not in this part: the findings of parts 3 and 4.

## Revision 1

- Replaces package: TASK-WF-part2Summary-20261227-182419 (archived under .dev/tasks/archive/TASK-WF-part2Summary-20261227-182419/)
- Review report: .dev/reflect/pre-part2Summary-20261227182642/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part2Summary-20261227-182844 (archived under .dev/tasks/archive/TASK-WF-part2Summary-20261227-182844/)
- Review report: .dev/reflect/pre-part2Summary-20261227182642/rereview-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
