# Related issues

<!-- Returned as text by the judging agent in create Wave 1b and saved by the orchestrator, which checks it with validate_related_issues.py. One row per judged candidate. -->

## Rulings

| Issue | Kind | Why | Evidence in the new description | Evidence in the existing issue |
|---|---|---|---|---|
| #716 | Related | Same coordinator merge gate. The existing issue requests shared readiness checks, not replacing typed branch names with roles. | "`src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md`" | "Make `merge-gate` read PR readiness through the existing `superclaude.pr_submit` core instead of new GitHub-reading code." |
| #992 | Related | Same reflect configuration area. Review-panel unification does not request changing the default base to read branch roles; it lists that configuration as reference material. | "`src/superclaude/cli/reflect/config.py`" | "`src/superclaude/cli/reflect/config.py` (default base branch)" |
| #1388 | Related | Tracks the review finding and the need for a linked follow-up. It explicitly leaves the reflect default and coordinator wording to separate branch-name replacement work, so this implementation is not a duplicate or shared repair. | "stop typing branch names in installed text" | "The reflect default and coordinator merge-gate text belong in the separate branch-name replacement disposition" |
| #769 | Related | Closed. Shares the project instructions, but requests startup-context trimming with rules preserved, not branch-role replacements. | "`CLAUDE.md`" | "Trim the project `CLAUDE.md` in two stages with every rule untouched" |
| #1150 | None | Requests a design for checking required protocol steps and preventing unauthorized destructive actions. It does not request branch-role defaults, branch-name replacements or the proposed regression test. | | |
| #1385 | Related | Flags stale release guidance in the same project instructions, but explicitly excludes that file from its repair. The new issue changes branch naming, not release recovery or publication behavior. | "`CLAUDE.md`" | "since `CLAUDE.md` is outside this repair's allowed files" |
| #1386 | Related | Both concern branch selection. The post-release repair preserves the live default-branch source while fixing tag and baseline checks; it does not request role-based defaults or typed-name removal. | "fix the one code default that names the wrong base branch" | "preserve the live default-branch source and honest unverified ancestry" |

## Recommendation

<!-- For an Overlap, state whether to post with the overlap stated or comment on the existing issue instead. -->

None

## Dependencies

<!-- One line per Blocked by or Blocks pair, with the direction written out. -->

None

## Unjudged

<!-- Shortlisted candidates beyond the judging budget, one unjudged: #<M> line each. -->

None
