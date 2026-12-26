# The start snapshot command the worker's launch guard refused

Refused on 2026-12-26 at the start of the build of part 08 (issue 1775). The guard's reason: an add command whose options the guard cannot read. The worker did not respell it and used the fallback the build rules allow (the commit id of HEAD as the start value), which is why the retry ladder could not run for Task 2.

The command comes from the build rules (step Q0 of `~/.claude/skills/sc-implement-protocol/SKILL.md`). It writes nothing to the worker's index or working files: it builds a tree object of the whole working folder through a private index file and pins it with a ref.

## When to run it

It has to run at the moment a task starts, after the task before it is complete, because the tree it prints is that task's starting point. Task 2 already has its start line, so the command is needed twice more: once when Task 3 starts and once when Task 4 starts. The worker sends a one-line note each time.

## For Task 3 (run in /home/coder/workspaces/worktrees/IronClaude/issue-1775)

```bash
cd /home/coder/workspaces/worktrees/IronClaude/issue-1775
idx=$(mktemp); GIT_INDEX_FILE="$idx" git read-tree HEAD && GIT_INDEX_FILE="$idx" git add -A && start=$(GIT_INDEX_FILE="$idx" git write-tree); rm -f "$idx"; echo "$start"
git update-ref "refs/superclaude/implement/TASK-WF-plan08JobIdentit-20261226-005536/T3" "$start"
git rev-parse HEAD
```

## For Task 4

The same three commands, with `T4` in place of `T3` in the ref name.

## What the worker needs back

The 40 characters printed by `echo "$start"` (the tree) and the 40 characters printed by `git rev-parse HEAD`. The worker writes the first into the task's start line in `progress.md` and the second into `artifacts/retries/T<n>/q0-head`.

## What else the retry ladder would need

If the ladder runs for Task 3 or Task 4, its later steps use the same private-index snapshot and `git update-ref` again (checkpoint and revert, `~/.claude/skills/sc-implement-protocol/refs/retry.md`). The worker's guard will probably refuse those too; the worker then sends each exact command the same way.
