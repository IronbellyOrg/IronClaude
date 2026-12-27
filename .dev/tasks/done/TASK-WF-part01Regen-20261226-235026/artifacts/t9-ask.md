---
ask_format: 1
---

# Issue 1442, part 01, Task 9: delete old log files, or leave them

## In plain words

Background: the second half of this work, the command `superclaude dev-archive clean`, deletes old log files after writing a summary of each. Its dry run changed nothing and found only three files it would delete, because most old logs are now inside the packed `.zip` files, under `.dev/tasks/` (never cleaned), or named by another record.
What each answer does: "leave" for a class runs nothing for it, and Task 10 only records the answers. "delete" for a class deletes exactly the files of that class on the list, after writing a summary row for each.
Risks: deleting the `jsonl-streams` file would break the coordinator's own condition that the items with a secret hit stay as they are. Deleting the two `run-logs` files removes 162 bytes and adds more than that as summary rows.

## The three listed files

| Class | File | Bytes |
|---|---|---|
| `jsonl-streams` | `.dev/archive/worktree-reports-20261126/issue-597/.dev/issues/597/captured-run/t34b/glm_5.3-p5-r3.jsonl` | 1068528 |
| `run-logs` | `.dev/issues/1385/artifacts/t11-tests-2.log` | 81 |
| `run-logs` | `.dev/issues/1385/artifacts/t5-tests-2.log` | 81 |

List file: `.dev/evidence/dev-archive/clean.list`, sha256 `84eebfa7cf0675c51faa23fa30ca9874be6523ee544315c362f8fe1c07644d38`.
Summaries: `.dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t9-clean-dry-run.md` and `.dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t9-reference-search.md`.

DECISION NEEDED: For each of the two classes of log files, delete the listed files or leave them?
Category: high-stakes
Context: The clean-up dry run listed one 1 MB `.jsonl` file inside an item with a secret hit and two 81-byte `.log` files under `.dev/issues/`; nothing was changed. The summaries are `t9-clean-dry-run.md` and `t9-reference-search.md` in this package's artifacts folder, and the list file is `.dev/evidence/dev-archive/clean.list`, sha256 `84eebfa7cf0675c51faa23fa30ca9874be6523ee544315c362f8fe1c07644d38`.
Options:
- leave both: Task 10 deletes nothing, records the two answers, and the work goes to the final checks.
- delete run-logs only: Task 10 deletes the two 81-byte files, adds a summary file in their folder, and leaves both changes unstaged for the coordinator.
- delete both: also deletes the 1,068,528-byte file, which changes one of the five items the condition of 2026-12-27 01:38 UTC says to leave alone.
Recommend: leave both (Agent triage): the run-logs deletion saves nothing, and the only sizeable file is one that must stay as it is.
Risk: a delete removes tracked files from the working tree; they stay in the history and their summary row names the commit.
Evidence: /home/coder/workspaces/worktrees/IronClaude/issue-1442/.dev/tasks/to-do/TASK-WF-part01Regen-20261226-235026/artifacts/t9-clean-dry-run.md
Complexity: quick
