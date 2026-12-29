# Task

Name the --as route in the changed-tracked-files refusal

Edit scripts/worktree_cleanup.py _rule5 (lines 2185 to 2206). When there is no reason (not i.reason), append "; --as <label> saves them as a patch" to the changed-tracked-files refusal produced at lines 2189 to 2190 (the text is the same for list, archive, retire and prune, which cannot pass --as; that cost is accepted). The words must avoid the list in tests/worktree_cleanup/test_safety.py lines 28 to 31.

Constraints:
- All production code changes are in scripts/worktree_cleanup.py. The script is standalone: it imports only the standard library and never imports from src/superclaude.
- Fail closed everywhere: a value that cannot be read or checked keeps the worktree or refuses the save, as the script's module docstring says.

Acceptance criteria:
- test_changed_tracked_files_message_names_as asserts _rule5 returns "2 changed tracked files; --as <label> saves them as a patch" with no reason and decide(...).unread is False.
