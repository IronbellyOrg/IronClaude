Sub-issue 1864 (part 2 of 8 of the finding follow-ups experiment, issue 1674): build issues.py (one read-only issue list snapshot through a single gh argument list, stop at 5000 rows or on a failed read, snapshot plus index plus one file per issue under local/issues/, shortlist of 5 per finding, word-for-word quote check with the minimum size, known-match check) with test_issues.py in .dev/eval-workspaces/exp-finding-followups/, tests written first on made-up issues with no network and no model call; reuse schema.py of part 1; build exactly what the sub-issue file lists and nothing of parts 3 to 8; keep the change small: parts 2 to 8 together may add at most 953 changed lines. Runner test command: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q and uv run ruff check .dev/eval-workspaces/exp-finding-followups/ @.dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md @.dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md @.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md

## Revision 1

- Replaces package: TASK-WF-subIssue1864Part-20261225-190900 (archived under .dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-190900/)
- Review report: .dev/reflect/pre-subIssue1864-20261225191500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-subIssue1864Part-20261225-210849 (archived under .dev/tasks/archive/TASK-WF-subIssue1864Part-20261225-210849/)
- Review report: .dev/reflect/rereview-subIssue1864-20261225211200/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
