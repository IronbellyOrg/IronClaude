# Tier 1 card: pre-execution review of the part 08 plan

Paths are relative to the worktree root /home/coder/workspaces/worktrees/IronClaude/issue-1766. PKG = .dev/tasks/to-do/TASK-WF-part08PlanSource-20261227-092649.

## Coverage (requirements of PKG/source.md to plan tasks)

| Id | Requirement (source.md line) | Covered by |
|----|------------------------------|------------|
| R1 | warning on its own line with the undo step and full path (13) | Task 1 body and criterion 1 |
| R2 | no warning when the key is not added or the write failed (14) | Task 1 criteria 2 and 3 |
| R3 | default unchanged (15) | Constraints |
| R4 | guide row note (16) | Task 2 |
| R5 | changelog entry (17) | Task 2 |
| R6 | failing-first tests, temporary HOME (21) | Task 1 body, Constraints |
| R7 | limits: nothing installed, no full run, changed-file tests, lint, verify-sync, no new issue, pull request wording (25) | Constraints; Task 2 criterion 3 |

7 of 7 covered.

## Code checks

- src/superclaude/cli/install_user_setup.py:238-302: apply_settings_defaults collects `added`, returns early on a failed write (lines 284-290) and builds the message after it, so a warning appended there is absent on failure.
- src/superclaude/cli/install_user_setup.py:705: the one product caller; line 710 joins the messages.
- src/superclaude/cli/main.py:249-250 and 435-436: install and update print that message whether or not the step succeeded, so the warning reaches the person.
- tests/cli/test_install_user_setup.py: the exact-equality assertions on the settings message (lines 110, 280-283, 308-311, 369-371, 417-419, 549-552) all expect "already present", so adding a warning on the adding run changes none of them.

## Findings

None blocking. No unmapped plan work: every task traces to a source line.
