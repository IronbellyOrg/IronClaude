model: claude-opus-5-5 family: claude rung: top launch: opus family-fallback: no GPT spawn path verified on this install
outcome: dispute

No approach can meet the acceptance criteria for Task 14 and the plan's allowed-files rule at the same time. The blocking finding (review-2.md:7) is correct, but the fix it asks for is to add a path to the Task 29 allowed list, which is an edit to the plan. The plan cannot be edited during this run because its hash is pinned (T14-adviser-prompt.md:24).

Why there is no way out:

1. **The template must change.** Task 14 requires changing line 24 of `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` (plan lines 186 and 192). The first acceptance criterion (T14.AC1) requires that template to hold the new sentence exactly once (plan line 195). Leaving the template alone fails T14.AC1.

2. **Changing the template forces an edit to `tests/skills/test_issue_protocol.py`.** That test file pins the launch prompt by the sha256 digest of the whole file (the `"whole-file", "file"` entry in attempt-2.diff:39-50). Any change to the template changes the digest, so the digest pin in that test file has to be updated too, or the test fails. Earlier issues 1147 and 1078 moved this same pin for the same reason (attempt-2.diff:44-46).

3. **That test file is outside the allowed list.** The Task 29 allowed list (plan lines 364-398) includes `tests/skills/test_worker_contract.py` and `tests/skills/test_launch_prompt_handoff.py` (plan lines 389-390) but not `tests/skills/test_issue_protocol.py`. Plan line 28 says "a path outside that list fails the gate", and the Task 29 criterion at plan line 404 requires every changed path to be on the list. Editing the file fails the gate.

4. **Leaving the pin alone also fails.** The Task 29 criterion at plan line 403 requires the full test run (`make test`) to exit 0, and an unchanged pin makes `test_stage_text_is_unchanged[templates/launch-prompt.md:whole-file]` fail.

5. **Workarounds are worse.** One option is to have an allowed test file change the pin table in `test_issue_protocol.py` while the tests run. That defeats a pin that exists to protect the card-moving text, and it would be its own blocking finding.

Attempt 2 itself met all three criteria by the reviewer's own marks (review-2.md:4-6), and the full test run gave 2052 passed (extras-2.log:2). The only open problem is the gap in the plan's list (review-2.md:7, "This is a plan-list defect, not a defect in the code").

Resolution needs someone with authority over the plan: either accept `tests/skills/test_issue_protocol.py` as a recorded difference in Task 29's comparison file, or reissue the plan with that path on the allowed list. Attempt 2's diff (attempt-2.diff:1-105) is already the smallest correct change and should be kept as it is.

Files:
- /home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/TASK-WF-designSpec-20261217-230952.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/retries/T14/review-2.md
- /home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/retries/T14/attempt-2.diff
- /home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/retries/T14/extras-2.log

I didn't run any tests. I didn't cite `tests/skills/test_issue_protocol.py` or `artifacts/allowed-list-differences.md` directly because both changed during the run, so I cited the diff instead.
