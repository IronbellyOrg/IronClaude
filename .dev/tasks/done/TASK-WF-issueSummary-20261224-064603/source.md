# Summary: #1694 Four faults in the allowed-files scripts, to fix before the next eval run

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1694
- Type: bug
- Complexity: complex
- Effort estimate: 5.08 hours
- spec-route: brainstorm: rated complex because fault 1 is a security fix (a password can stay in a saved log), although the edits themselves are small

## In plain words

Background: pull request 1693 added a list of the files a task may change, plus a script that tested which AI model builds that list best. Four faults were found in the two scripts, and all four are still there.
What each answer does:
- Three small leftovers: doing them now adds about 2 hours and edits files outside the two scripts, including shared issue templates; leaving them for the next model test keeps this work to the two scripts and their tests.
- Old "stop and ask if you leave the allowed files" wording in the shared templates (only if the leftovers are done now): removing it makes handed-over issues match the new "a guide, not a boundary" rule; keeping it means those issues still tell the worker to stop.
- Time limit for the helper that builds the list (only if the leftovers are done now): a short limit makes claims faster but some will get no list; a long limit or none keeps claims slow (about 9 minutes in the test). The issue gives no number.

Risks: editing either script breaks the lock on the finished model test, which is expected. The saved test files must not be edited, re-locked or re-scored, and any later test needs a new lock with all scored calls run again. Until fault 1 is fixed, do not run the test through a local address that holds a password.

<!-- estimate:begin -->
## Effort breakdown (worker estimate, not measured)

- p1 | code | 0.5 hours | src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py | Mask address credentials before handling local gateway addresses.
- p2 | code | 0.75 hours | src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py | Give refused answers zero points while retaining them in the answered-call count.
- p3 | code | 1 hours | src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py | Reject non-isolated practice rows when building gold lists, scoring answers, and deciding whether a call is already complete.
- p4 | tests | 1.25 hours | tests/skills/test_allowed_files_eval.py | Cover local address credential masking, refused-answer scoring and counts, and rejection of practice rows at all three entry points.
- p5 | code | 0.5 hours | src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py | Escape vertical bars when writing the allowed-files table so paths can be read back.
- p6 | code | 0.5 hours | src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py | Preserve issue-summary permissions when replacing the file; assume existing file permissions should remain unchanged.
- p7 | tests | 0.75 hours | tests/skills/test_issue_allowed_files.py | Check that a path containing a vertical bar survives writing and reading and that updating a summary preserves its permissions.
- p8 | docs | 0.5 hours | src/superclaude/core/ISSUE-STANDARD.md, src/superclaude/core/ISSUE-FULL.md, src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md | Remove the leftover allowed-files text from the three named issue templates.
- p9 | code | 0.5 hours | src/superclaude/skills/sc-issue-protocol/refs/claim.md | Add a time limit for the agent that builds the allowed-files list; assume timeout leaves the claim with an explicit list-building failure rather than an invented list.
- p10 | tests | 0.5 hours | tests/skills/test_issue_allowed_files_agent.py | Check the claim's required time limit and timeout behavior; assume the existing agent contract test is the appropriate home.
- p11 | verification | 0.5 hours |  | Run the affected checks and confirm the old evaluation lock fails as expected without changing historical results; exclude a new evaluation run.
- Total: 7.25 hours

- Estimate basis: reference class all types, complex (n=5, p50 5.08, range 4.05-6.74 h, snapshot 2026-11-30 bc5a7a4); allowance total_share 0; agent copy: project, identical to a vetted copy
- Estimate check: Total 7.25 hours is outside the class range 4.05-6.74 h (p25 to p75 of active hours at 900 s)
<!-- estimate:end -->

## What the issue asks for

Hide the user name and password in every gateway address before it stays in a saved log, including addresses on this machine. Escape the vertical bar in file names when the table is written. Give an answer that the claim check refuses no points while still counting it as answered, and refuse practice-run rows when the correct-answer list is built, when rows are scored and when a call is skipped as done. Each fix needs a test. The issue also lists three leftovers from issue 1616 (building the list at claim time instead of at filing): old wording in shared templates, a file permission side effect and a missing time limit.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py` | Faults 1, 3 and 4 (`redact_gateway`, `score_rows`, `build_gold`, `accepted`). |
| `src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py` | Fault 2 (`render_block`) and the owner-only permission leftover (`_atomic_write`). Also used by every real claim. |
| `tests/skills/test_allowed_files_eval.py` | Tests for faults 1, 3 and 4; existing tests that count practice rows will need updating. |
| `tests/skills/test_issue_allowed_files.py` | Tests for fault 2. |
| `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/artifacts/allowed-files-eval/` | Locked study records. Read only: do not edit, re-lock or re-score. |
| `src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md` | The helper's instructions, also covered by the lock. No fault needs it changed. |
| `src/superclaude/core/ISSUE-STANDARD.md`, `src/superclaude/core/ISSUE-FULL.md`, `src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md` | Leftover: old allowed-files wording. |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/agents/issue-allowed-files.md` | Leftover: time limit. The agent file's body is pinned by a hash in `tests/agents/test_agent_frontmatter_policy.py`. How a time limit would be enforced is not known yet. |
| `make sync-dev` and `make verify-sync` | Run after editing anything under `src/superclaude/`. |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

<!-- sc:issue:criteria v1 issue=1694 body_sha256=49e2b6bc59153c90f02d598f2ce26b109a36c268fc052fa6aadb56040f66cda2 items=0 items_sha256=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 -->
<!-- /sc:issue:criteria -->

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261224-062055 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261224-062055/)
- Review report: .dev/reflect/pre-issueSummary-20261224062434/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
