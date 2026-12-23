# Codebase context for issue 1456 (Wave 2A, quality_tier: primary)

Source: `mcp__litellm__augment_code-augment_code_search` on branch `integration`, plus Read, Grep and Bash in this worktree. No `/sc:analyze` call was made, so no nested analyze folder exists.

## Closeout write path (verified)

- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` makes every write to GitHub. `post_note` posts one comment with `gh issue comment`, reads the comments back and checks for a marker with `scan_marker`. `do_close` closes with `gh issue close --reason completed` after a state read. `write_done` posts `templates/closing-note.md` and then closes; `write_not_done` posts `templates/not-done-note.md` and leaves the issue open.
- The done marker is the HTML comment `<!-- sc:closeout pr=<PR> -->` (`DONE_MARK`, settle.sh line 851); the not-done marker adds `verdict=not_done`. Today's closing note carries the repo, PR number, merge date, merger name, commit, a one-sentence "what", the reason, the criteria checked and a link sentence. It does not list changed files or tests.
- `settle.sh` already reads the pull request record (`PRJ`, with `changedFiles` and `files`), so changed file names are available to it at closing time; `settle.sh evidence` already caps file names at 100 per pull request.
- `SKILL.md` line 50: the session writes one file only (`done-verdict.md`, in a private temporary directory outside the checkout). Line 111 onward, "Will Not Do": merge, push, commit, stage or delete a branch or a worktree. A repository data file written here would stay uncommitted.
- `grep registry|precedent` over `src/superclaude/skills/sc-closeout-protocol` finds nothing.
- `plugins/superclaude/skills/sc-closeout-protocol/` is a mirror of the skill (same `settle.sh`), so a script change also reaches the plugin copy through the repo's build step.

## Create path (verified)

- `SKILL.md` of `sc-issue-protocol` (line 118): Wave 1a is "screen every issue", one `issue-judge-t2` screen per index part at every depth; `scripts/build_shortlist.py` checks the replies, writes `shortlist.json` and judge groups of at most six issues, and "every group is judged, so every flagged issue gets a ruling".
- `scripts/merge_related_issues.py` refuses to write unless every flagged issue has exactly one ruling. `templates/related-issues.md` keeps no quote of an existing issue (PR #1578).
- So the judge cannot be skipped by a data change alone: both the scripts and the pinned tests assume every flagged issue is judged.

## Claim path (verified from the accuracy check and analysis)

- `refs/claim.md` Wave 1 already gathers merged pull requests with their files and `git log --name-only`; `data/estimate-table.json` is the versioned data file with `schema_version` "1" that claim's estimate step reads.

## Reading for the design

1. A marked comment through `settle.sh` is the one write path closeout already owns: no repository write, no commit, no change to "Will Not Do". It needs a structured block (kind, files, tests, PR, summary) added beside the existing marker, and a reader that finds closed issues by a precedent marker.
2. A repository data file needs a writer that may commit; closeout is not one.
3. Skipping the judge conflicts with the every-depth rule and the scripts that enforce it; a precedent can still save the body worker's and the claim worker's research without touching Waves 1a and 1b.
