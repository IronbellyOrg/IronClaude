# Owner step: apply the CLAUDE.md patch together with its test pin

Written 2026-12-16 for issue 1416, next to the patch `claudemd-promote.patch` in this folder. This file holds the complete instruction. Nothing in it has been done: `CLAUDE.md` and the test file below are unchanged, and the change belongs to the owner of issue 769, who must say yes first.

## What the patch does

`claudemd-promote.patch` changes one sentence of `CLAUDE.md`, the exception sentence at line 152: it lists five temporary-checkout cases instead of four. The fifth is the temporary checkout of the promotion bookmark in `/sc:release-testing`, removed after the promotion.

## Why the patch alone turns a test red

`tests/core/test_project_claude_md_absolute_rules.py` pins two things the patch changes. Applying only the patch fails both tests:

- `test_rule_section_is_unchanged` for the section `### Parallel Development with Git Worktrees`: the test compares the sha256 of that whole section with `_SECTION_SHA256`.
- `test_claude_md_does_not_grow`: the file may not be bigger than `_MAX_CLAUDE_MD_BYTES`.

## The steps, all in the same step

Do these in one owner-approved change (same step). If any of them is left out, the test suite turns red.

1. Apply the patch: `git apply .dev/tasks/done/TASK-WF-review-20261215-052458/artifacts/claudemd-promote.patch` (before the package was archived the path started with `.dev/tasks/to-do/`).
2. In `tests/core/test_project_claude_md_absolute_rules.py`, change the worktree entry of `_SECTION_SHA256` (line 40) from the old hash to the new hash:
   - old: `c2d2576872fcd877220616c7209d0c117d32ced673556ad6f8cb58432570f207`
   - new: `3daf2eb224c7f2a51a86fb4b84aa0bb830cf3f55447012244f6376c3b317a47b`
3. In the same test file, raise `_MAX_CLAUDE_MD_BYTES` (line 90, now 18563) to at least 18664. The patched `CLAUDE.md` is 18664 bytes; today's file is 18560 bytes. The test text says raising the ceiling needs the issue 769 owner's yes, so this is part of the same owner decision.
4. Run `uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q`; it should pass.

## How the numbers were found

On 2026-12-16 the worktree section of a private copy of `CLAUDE.md` was hashed with the test file's own section rule. The old hash equals the pin that is in the test file today. The patch was applied to the copy only, and the section was hashed again to get the new hash. The commands and their output are in `.dev/tasks/done/TASK-WF-issueSummaryRev-20261216-185922/artifacts/t6-hashes.log` (under `.dev/tasks/to-do/` until that package is archived).

## The two pull-request body copies stay as they are

`pr-body-text.md` (line 33) and `pr-body-scripts.md` (line 23) in this folder are copies of the text of the pull request body that was merged. That posted text cannot change, so the copies are historical and are left unchanged. They name the patch but say nothing about the pin or the size ceiling; this file is the complete same-step instruction.
