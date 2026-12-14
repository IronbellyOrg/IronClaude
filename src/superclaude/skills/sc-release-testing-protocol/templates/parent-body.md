## Feature Summary
Release candidate {{COMMIT}} (a development commit), promoted to {{STAGING}} for testing. This issue is the lock and the state of the run; its sub-issues are the test rows.
## Problem Statement
## User Story
## Proposed Solution
Run `/sc:release-testing`: it files one test issue per catalogue row, runs them, and posts the Release Candidate Record here.
## Acceptance Criteria
- [ ] Every row is PASS or has a recorded owner waiver, and no Blocking finding is open.
- [ ] The record is posted with verdict PASS and the owner's GO, and `record.sh check` prints `RECORD ok`.
## Out of Scope
## Components Affected (from `/sc:analyze`)
## Related Issues/PRs
## Priority
High: the release is blocked until this candidate is tested.
## Fix approach
## Test plan
- [ ] The newest comment is the record; it names the staging head and the status of every row.
{{ASSIGNEES}}
<!-- sc:release-testing candidate X={{COMMIT}} -->
<!-- sc:issue:create template=issue-feature-simple -->
