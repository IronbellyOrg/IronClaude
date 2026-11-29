# Medium and Note review gaps fixed in place (story step 6: "fix every gap the check names")

The workflow's repair rule (`refs/remediation.md`) repairs only Blocking findings and never edits a placed plan. The story file for this issue says to fix every gap the check names, and these gaps are small, so they were fixed by hand in this package after review 3 of 3 passed. No further review was run on these edits; the plan gate was run again and passed.

| Finding | Where | Change |
|---|---|---|
| M-4 | Task 5, acceptance 3 | cites `.dev/issues/879/baseline-before-tiers.txt` and requires 227 passed |
| M-5 | Task 2, acceptance 3 | `AIDEV_AI_DEFAULTS_PATH=/nonexistent/ccsession-test/defaults.sh` added to the replay environment |
| M-6 | Constraints | the plain `-n` decision is recorded and must go in the pull request body |
| N-1 | Task 5 | "three changed Python files" now "two changed test files" |
| N-2 | Task 4 | the `XDG_CACHE_HOME` reason is stated correctly |
| N-3, F5 | Task 4 | the `...` placeholders are written out; the replaced span is lines 1963 to 1975 |
| F2 | Task 6 | `--repo IronbellyOrg/IronClaude` on `gh run list` |
| F3 | Task 6 | if the record file exists, do not dispatch or post again |
| F4 | Task 4, acceptance 3 | the before-edit failing list goes to `./artifacts/t4-tag-before.log` |
| F7 | Task 6 | the comment command runs from the package folder |
| F8 | Task 6 | `Depends on: Task 5`; the pull request condition is in the body |
| F9, G1 | Task 6 | T0 is five minutes before the first dispatch; a replacement run is a rerun of the same id |

Not changed: N-4 (the off-path post-mode review stays a Constraint), F6 (lint runs on the repo's own ruff, format is pinned), the pipeline-hardening block.

## Decision recorded before the first task started (two sources disagreed)

Reflect graded the missing task for the 30 repeat runs as Blocking (M-1) and the repair added it as Task 6. Task 6 needs an open pull request, and `/sc:implement` has to finish its run before a pull request exists, so a Task 6 could never complete and the run would halt (`E-HALT-QA`) or need a user Ruling. The story file for issue 879 says the 30 runs are done once after the fix and the owner records the result. So Task 6 was changed into the plan's final section "After the pull request opens: record one batch of 30 repeat CI runs ... (owner step, not a task of this plan)". The plan still names the step, its commands and its done-when list; it is just not a task the executor must finish. This was done before any `T<id>: start` line existed, so the plan was re-pinned, not edited mid-run. The session that opens the pull request does the runs and posts the result to issue 879.
