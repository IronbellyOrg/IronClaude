# Task 1 note: callers that run `gh auth status`

Search of `src/superclaude/skills/` for `gh auth status` on 2026-12-27.

- `sc-release-testing-protocol/scripts/preflight.sh` line 41 runs it inside a shell script. The guard judges the command that starts the script, not the lines in it. Line 11 is a comment.
- Skill steps in sc-auggie-review, sc-closeout, sc-issue (SKILL.md and refs/claim.md, refs/create.md), sc-release, sc-release-prep, sc-release-pipeline and sc-release-testing name `gh auth status` as a command on its own, with no option.
- No step found chains it with another command or adds an option outside the allowed pattern. The text around the command on the long lines was read too and is plain (one hit is the allow-list entry `Bash(gh auth status)` in sc-auggie-review).
