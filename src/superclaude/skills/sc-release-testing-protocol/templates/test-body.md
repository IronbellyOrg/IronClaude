Runner: {{RUNNER}}
Safety: {{SAFETY}}
## Feature Summary
{{CHECK}}: one regression check of the release candidate, run on one commit.
## Problem Statement
What breaks for users if this check is missing: {{COVERS}}.
## User Story
As the release owner I want this check so that the go or no-go rests on evidence.
## Proposed Solution
Run the step file `{{STEPS}}` ({{TIERS}}) where it says, in a throwaway HOME; read its hazards first.
## Acceptance Criteria
{{CRITERIA}}
## Out of Scope
Test only the commit named in the evidence line; never use the real HOME; push, merge and tag nothing; write nothing to the upstream repository.
## Components Affected (from `/sc:analyze`)
Covers: {{COVERS}}. Paths: {{PATHS}}.
## Related Issues/PRs
Parent: #{{PARENT}}. Promotion pull request: #{{PROMOTION_PR}}; no search is run.
## Priority
{{PRIORITY}}: {{PRIORITY_REASON}}
## Fix approach
Status: proposed at filing; not an approved plan. Repo: {{REPO}}. Base branch: {{STAGING}}. Allowed files: none, a row edits nothing.
Commands: run `{{STEPS}}`. Step: on a FAIL file a bug issue (the fix loop in `refs/run.md` of the skill). Drawback: one run of the row. Rollback: none, it only reads.
## Test plan
- Tests to run: {{TESTS}}
- How a reviewer verifies: [ ] the `RESULT` line is PASS and each `FINDING` follows the evidence form and rubric of `refs/run.md`.
<!-- sc:release-testing row={{ROW}} parent={{PARENT}} -->
<!-- sc:issue:create template=issue-feature-simple -->
