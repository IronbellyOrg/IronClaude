# #1442 part 02: move .dev into its own private repository

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1442
- Part: 02 of 02. It starts after part 01 (the archive command, the first packing run and the clean-up pass) is merged.
- Written: 2026-12-26

## In plain words

Background: after part 01 has made `.dev` smaller, this part gives `.dev` its own GitHub repository, mounted into this repository as a submodule (a separate repository shown as a folder). The new repository starts without the old history, so it is small from its first day. Several checks in this repository stop seeing inside `.dev` once it is a submodule; they are fixed and tested first.
What each answer does:
- Which account or organisation holds the new repository: decides where it is created. The owner answered that it is private; he has not named the account.
- Go for each of three steps (create the repository, stop tracking `.dev` here, add the submodule): each yes allows that one step; a no stops the move there.
- Layout after the worktree test (keep the submodule, or another layout): asked again with the test results; "keep" opens the move, anything else needs a new plan.
- Convert the seven old `.tgz` archives to `.zip` at the move: yes makes every archive readable one file at a time but about 60% larger (89 MB becomes roughly 143 MB); no keeps them small and readable only by unpacking a package.
Risks: from reading the code (not tested), a worktree removed after the move could lose `.dev` work that was never pushed, and the plan check, the required evidence check and the sweep would stop seeing inside `.dev`. The old `.dev` history stays in this repository, which is public today; making the new repository private does not hide what is already published.

## Owner answers this part rests on

Owner, in chat, 2026-12-26 22:03 UTC, as relayed word for word by the coordinator: "B2- split into 2, or add sun issues,. Archive first and minimize disk space. I clean up pass also wouldn't hurt to eliminate and delete any egregious log spam or files that serve no real value other than having a paper trail and can be summarized. Each Dev repository is private, fully private there's no need to waste tokens or time determining what should be public or not in these .dev repos.  Yes to always staged"

Owner answers of 2026-12-17, as recorded in the issue comments: "Each .dev repo is hosted on github"; "dev history isn't important, it will still live in the main repo, or we convert the main repo to the .dev repo and create a fresh new repo for the actual code/project/everything outside of .dev"; and "Route A" (this repository stays the code repository and a new GitHub repository holds `.dev` as a submodule).

What follows from the 2026-12-26 answer:
- Every `.dev` repository is private. No step sorts content into public and private.
- The "`.dev/tasks/` is always staged" rule stays, reworded for the separate repository: records are staged inside the `.dev` repository.

## Scope, in order

1. Observe, in throwaway repositories, how git and the pre-commit hooks behave with a submodule at `.dev` (new worktrees, removal, ignore checks, merges of open branches). Nothing is assumed.
2. Worktree removal (`scripts/worktree_cleanup.py`): no unsaved `.dev` work is lost in any state, and a worktree with `.dev` can still be removed without force.
3. Plan gate (`src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`): counts and reads task packages inside the submodule.
4. Evidence guard (`src/superclaude/cli/evidence/`): a check that runs inside the `.dev` repository, with the workflow and ignore-rule templates that repository needs.
5. Sweep (`src/superclaude/cli/sweep/probes.py`): reports unsaved work inside `.dev` without running a submodule's own settings.
6. A test with Orca worktrees on a scratch copy, run by the coordinator or a person, with a written report. The layout question is asked again with that report.
7. Tests and product code that read `.dev` pass with the submodule and skip with a clear message without it.
8. The reworded "always staged" rule in `CLAUDE.md`, `src/superclaude/core/CLAUDE.md` and the installed files that repeat it, with the tests that pin it.
9. The move itself: a preflight of local files and open branches in every checkout, the new repository's content without history, a comparison of tracked and pushed files, then the three owner steps.
10. A migration script with a dry run and a guide for other projects, in the order the owner gives.

The detailed tasks, with the findings of three plan reviews worked in, are Tasks 7 to 16 of the earlier plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-051429/TASK-WF-issueSummary-20261225-051429.md`. Part 02 gets its own plan when part 01 is merged.

## Acceptance criteria (from the issue, unchanged)

- REQ-1442013: a separate git repository exists for this repository's `.dev`, listed in `.gitmodules` as a submodule at path `.dev`; `git submodule status` shows `.dev` with a commit.
- REQ-1442014: a fresh clone gets `.dev` with one documented command, and a clone that does not fetch it still builds and passes the tests that do not need `.dev`.
- REQ-1442015: the tests that read `.dev` content pass with the submodule checked out or skip with a clear message without it.
- REQ-1442016: the plan gate still counts the task packages under `.dev/tasks/` after the move.
- REQ-1442017: the staging rule in `CLAUDE.md` is replaced by wording that works with a submodule, and the tests that pin it pass.
- REQ-1442018: the behaviour with Orca worktrees is tested, not guessed.
- REQ-1442019: a documented, repeatable migration for other projects exists, with a dry run, in the order the owner decides.
- Added by the owner on 2026-12-26: the new repository is private.

## Still open

- Which GitHub account or organisation holds the new repository (recommended: IronbellyOrg).
- Which `.dev` branch workers commit to and who pushes it (recommended: a branch named like the worker's feature branch, pushed by the worker, merged by the coordinator).
- Layout, asked again after the worktree test.
- Whether the seven `.tgz` files are converted at the move.
- The order of the other projects.

## Hard limits

No step creates a repository, stops tracking `.dev`, adds a submodule, rewrites history or touches another project's repository without the owner's own go for that exact step. A go for one step is not a go for the next.


## Current facts (added 2026-12-27, after part 01 landed)

- Part 01 landed: pull request IronbellyOrg/IronClaude#1983, 2026-12-27 11:21 UTC. It added `superclaude dev-archive` (`src/superclaude/cli/dev_archive/`, usage page `docs/developer-guide/dev-archive.md`) and packed 555 old folders into weekly `.zip` parts under `.dev/tasks/done-archive/`. The command reads, writes and stages paths under `.dev` from the main repository, so it is part of what must keep working with a submodule.
- Hosting: the coordinator relayed on 2026-12-27 that the owner ordered the open questions decided by /sc:decide. Result `.dev/decide/20261227T062024Z-1442-owner-queue/result.json`: create the new repository in the IronbellyOrg organisation, private. This is a Decide result, not the owner's own words, and creating the repository still needs the owner's go for that step.
- Coordinator order for this plan, 2026-12-27: "Anything that creates a repository, deletes records or runs for real on live data comes to me first. No follow-up issues."
- Owner, chat, 2026-12-27, as relayed: "No follow up issues are to be filed anymore, medium-high issues found in the PR are to be fixed there in the pr-submit loop and then any remaining are to be left as notes and known".
