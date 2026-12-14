- Base branch changed from `master` to `integration`, and the "origin/master" line references re-dated to `origin/integration` 2026-12-03 | CLAUDE.md git workflow (PRs open against integration); on origin/integration scripts/worktree_cleanup.py still has `archive_worktree` at line 2274, `pr.state != "MERGED"` at 2290, "ignored local state" at 1746, "process scan failed" at 1761 and 2574 (all verified by git grep)
- Line references refreshed: all five still match, so only the branch name and date changed | scripts/worktree_cleanup.py lines 1746, 1761, 2274, 2290, 2574 on origin/integration
- Updated-after-review block added at the top | relevance review /tmp/fu/relevance/881.md
- Proposed Solution item 1: added that the saved folder and push go only to the evidence repo and that the push runs only after the person's yes | docs/designs/issue-closeout-coordinator-route.md section D4 step 2 (archive pushes to the evidence repository, an outward action) and step 3; PR 987, PR 1012
- Proposed Solution item 2: added that the `--as` reason comes from the person, never the coordinator or a worker, and pointed to the new open decision | src/superclaude/commands/worktrees.md (archive and retire --apply only after the person's yes in chat); design section D4 step 4 ("never any other flag")
- New heading "Open decisions for the owner" with decision 1 (who gives `--as`, options a and b) | design D4 step 4 on origin/integration; tests/commands/test_worktrees_command.py lines 154-167 pin the coordinator boundary
- Components Affected: added `tests/commands/test_worktrees_command.py` and the coordinator-wording consistency note for `src/superclaude/commands/worktrees.md` | tests/commands/test_worktrees_command.py (test_the_coordinator_may_run_it_only_after_the_persons_yes, line 154)
- Related Issues/PRs: "Possible duplicates: none found" replaced by a line naming #771 as related with what to coordinate; added PRs 978, 987, 1012 (all MERGED) | gh: 771 OPEN, 978/987/1012 MERGED
- Related Issues/PRs: stated that `.dev/issues/687/SPEC-worktree-cleanup.md` is not in the repository and the decisions are on issue 687 | `git show origin/integration:.dev/issues/687/SPEC-worktree-cleanup.md` fails (path does not exist); issue 687 is CLOSED
- Fix approach: steps 4 and 5 and the "nothing left to design" sentence adjusted for open decision 1 | same evidence as above
- Everything else (summary, problem statement, user story, acceptance criteria, out of scope, priority, test plan, template markers) kept word for word.

not applied:
- "Check the saved-folder contents of the 13 saved folders and the side tool in run-evidence" (review's unverified list): the repo IronbellyOrg/run-evidence is outside this repository, so I did not verify it and left those references as the owner wrote them.
- "Refresh the unverified line references other than 1746": checked and they all still match, so nothing to refresh; no new numbers added.
- "Update WORKER-CONTRACT.md, test_worktrees_command.py rules" as a flat requirement: applied only as the consequence of option (b) in the open decision, because the review said it depends on the owner's choice (src/superclaude/core/WORKER-CONTRACT.md exists on origin/integration).
- Whether the unreadable-process case still blocks removals (problem item 3): left as UNVERIFIED as the owner wrote it; not verifiable without a live run.

open decisions:
- Who gives the `--as` reason: (a) person-typed only, the coordinator route stays as merged, or (b) amend the coordinator route (design D4, worktrees.md, WORKER-CONTRACT.md, rule tests, under issue 771) so the coordinator may pass `--as <reason>` when the person names it in chat for that exact worktree.

title: keep
