# Coordinator-approved exception and fixes

Approved 2026-12-27 with the line carrying plan-sha256=50ce616ae6d485811c5b1dcb2e82ac0046bcbd9e37516862e9be1d0e24a8b228.

## Exception to the plan rule against deleting files and editing `.claude/`

Delete the one untracked, ignored leftover `.claude/skills/sc-cleanup-audit-protocol/templates/finding-profile.md` before the sync check. Nothing else under `.claude/` changes by hand.

Coordinator's words: "The four fixes you listed are included in the approval, the deletion too (my review confirmed the file is recoverable byte for byte from 55d4f9225f^). Record the deletion in the plan folder and the PR body as an exception to the plan rule against deleting files and editing .claude/."

## The other approved fixes

- The findings are thirteen, not nine.
- T-203 also asserts "findings" on a copy of the fixture with `comments` emptied.
- No sub-issues (with no follow-up issues).
