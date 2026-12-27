## In plain words

Background: part 2 of the audit work on the issue skill. It closes eight places where text or values from outside were trusted too much.
What each answer does: No answer needed.
Risks: a `pending` launch record for a full-submit worker is now refused when the command runs outside the repository of the worktree. A ClickUp reply asking for more than 60 seconds of wait now ends the run as rate limited.

Refs IronbellyOrg/IronClaude#1777

## Findings of this part

- C-0797 fixed (<commit>): an issue body can no longer write a fence line of the judge file.
- C-0798 fixed (<commit>): a ClickUp `Retry-After` over 60 seconds gives `rate_limited` without sleeping. A wait of up to 60 seconds is still waited out.
- C-0799 fixed (<commit>): the ClickUp token is not sent on to a redirect.
- C-0800 fixed (<commit>): a line of issue text that reads as a level 2 or 3 "Merged pull requests" or "Commits" heading is escaped in the estimate input.
- C-0801 fixed (<commit>): estimate block markers count only as whole lines, and not inside a closed backtick or `~~~` code block.
- C-0806 fixed (<commit>): the eval script refuses a base commit, case number or model id with unexpected characters, and no longer leaves a process behind when `tar` is missing.
- C-0813 fixed (<commit>): a symlinked source file is named and not copied into the worktree.
- C-0815 fixed (<commit>): a full-submit record is written only when the command runs inside the repository of the worktree it names.

## For the coordinator

`src/superclaude/core/WORKER-CONTRACT.md` line 501 (step H7) does not yet say that `pending --level full-submit` has to run inside the repository that the worktree belongs to. The script now refuses otherwise and says so. That file is not changed here.

Parts 3 and 4 of the audit findings stay open inside this issue.

## Known notes

- `_set_line` and `_raise_route` in `estimate_lookup.py` still match summary lines inside code blocks.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
