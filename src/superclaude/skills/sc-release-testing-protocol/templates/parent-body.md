## Feature Summary
Release candidate {{COMMIT}} (a development commit), promoted to {{STAGING}} for testing. This issue is the lock and the state of the run; its sub-issues are the test rows.
## Problem Statement
A release candidate has to be tested as a whole before a release is cut from it, and until it is tested nobody knows whether it is safe to release.
## User Story
As the release owner, I want one issue that holds the lock and the state of this test run, so that I can see in one place what was tested and what is still open.
## Proposed Solution
Run `/sc:release-testing`: it files one test issue per catalogue row, runs them, and posts the Release Candidate Record here.
## Acceptance Criteria
- [ ] Every row is PASS or has a recorded owner waiver, and no Blocking finding is open.
- [ ] The record is posted with verdict PASS and the owner's GO, and `record.sh check` prints `RECORD ok`.
## Out of Scope
Fixes of anything but Blocking findings, new features, and any change to the release itself.
## Components Affected (from `/sc:analyze`)
Every path the candidate commit changes against the last release; each test issue names the catalogue paths it covers.
## Related Issues/PRs
The sub-issues of this issue are the test rows; the promotion pull request is named in the Release Candidate Record.
## Priority
High: the release is blocked until this candidate is tested.
## Fix approach
A Blocking finding is fixed in its own pull request cut from {{STAGING}}; anything else waits for the next release.
## Test plan
- [ ] The newest comment is the record; it names the staging head and the status of every row.
{{ASSIGNEES}}
<!-- sc:release-testing candidate X={{COMMIT}} -->
<!-- sc:issue:create template=issue-feature-simple -->
