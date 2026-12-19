model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: dispute

No approach can meet the task's criteria and the plan's constraints together, so the blocking finding at `/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/retries/T14/review-2.md:7` (a test file was changed that the plan's list of allowed files does not name) cannot be cleared by any implementation.

1. **The launch prompt file must change.** Task 14 says to edit line 24 of `launch-prompt.md` (`/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/TASK-WF-designSpec-20261217-230952.md:186`). Its first criterion needs that file to hold the new sentence exactly once (same plan file, line 195).

2. **A test pins the whole file by its hash.** `tests/skills/test_issue_protocol.py` stores a sha256 fingerprint of the entire launch prompt (`attempt-2.diff:43-50`). Any one-character change breaks a sha256 match, and the old fingerprint `084214b0...` is the one taken before the edit (`attempt-2.diff:47`). So that test fails unless the fingerprint in `test_issue_protocol.py` is updated, and the final gate requires the full test run to exit 0 (plan line 403). Attempt 2 updated the fingerprint, and all 2052 tests in the task's test files and that pin file pass (`extras-2.log:2`).

3. **The plan forbids changing that test file.** Plan line 28 says: "Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate." That list (plan lines 364-398) does not include `tests/skills/test_issue_protocol.py`. Plan line 404 repeats that every changed path must be on the list. The plan cannot be edited during the run because its hash is pinned.

4. **Every way around it is worse.**
   - Leaving the fingerprint alone fails the gate's test run (plan line 403).
   - Keeping the old sentence in the launch prompt fails the first criterion (plan line 195).
   - Overriding the fingerprint from a file that is on the list, such as `tests/skills/test_launch_prompt_handoff.py`, would quietly switch off a guard that issue 1083's owner decision put there. It also depends on the order pytest loads files, so a reviewer would block it.

The reviewer reached the same conclusion: "This is a plan-list defect, not a defect in the code" (`review-2.md:7`). The fix it proposes is a change to the plan's list, which this task cannot make.

**What unblocks it:** the owner or the run's controller has to accept adding `tests/skills/test_issue_protocol.py` to the allowed list. That change is already written up in `/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/allowed-list-differences.md:5`. Attempt 2's code should then be kept as it is.

I did not run the test suite myself. The pass count comes from `extras-2.log:2`. I also did not check whether any later task changes `test_issue_protocol.py` for another reason.
