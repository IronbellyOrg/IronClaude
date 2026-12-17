<!-- /sc:issue feature template (simple). Filled from the description and a codebase pass of scripts/worktree_cleanup.py on origin/master, 2026-11-26. -->

## Feature Summary

Teach `/sc:worktrees` to save and remove finished or abandoned worktrees (separate working copies of a repository) that have no merged pull request, only when a person states why, and to stop treating generated `.superclaude/` files, a uv cache and one unreadable browser-helper process as reasons to keep a worktree.

## Problem Statement

On 2026-11-26 I cleaned up worktrees with `/sc:worktrees` (the script `scripts/worktree_cleanup.py`, built under issue 687 and merged in pull request 711) and compared its decisions with what was actually safe. It works for a worktree whose own pull request merged. It stops in four places:

1. **No merged pull request means refused.** The save step stops unless the branch's own pull request is merged (`archive_worktree`, the check `pr.state != "MERGED"` near line 2290), and rule 2 keeps anything with "no pull request". 44 of the 62 worktrees it listed were kept for this reason. Many lose nothing when removed: read-only reference copies made for research (`cicd-ref-*`, 3), one-off sessions that filed an issue, old test-run checkouts, abandoned experiments, and a cancelled design (issue 655, closed as not planned).
2. **Generated files outside `.dev/` keep a worktree as "ignored local state".** `issue-393` was kept only because of an auto-generated `.superclaude/.gitignore`. `issue-758` was kept for that, a one-page reflection note under `.superclaude/memory/reflect/` and a uv download cache under `relative-home/.cache/uv/`. The cache and the ignore file are not work product; the note is small but worth saving.
3. **One unreadable process stops a worktree.** `iteration-3-work-files` was kept because process 468 (`chrome-sandbox`, a browser helper owned by the same user) has a working folder nobody can read, which the script reads as "the process scan failed". An unreadable entry outside the worktree should be noted and ignored, as item 4 of section 11 of the issue 687 spec says. UNVERIFIED how often this blocks a removal.
4. **The 7-day idle wait holds back work that finished hours ago.** That is by design and no change is proposed. For the dry run I set `WORKTREE_CLEANUP_IDLE_DAYS=0` because Clay asked for the cleanup now.

## User Story

As a person who works in Coder workspaces, I want `/sc:worktrees` to save and remove finished or abandoned worktrees that have no merged pull request, so that my sidebar and disk are not full of dead worktrees and nothing I need is lost.

## Proposed Solution

I removed 13 worktrees on 2026-11-26 with a side tool (`tools/archive-workspace.sh` in the evidence repo `IronbellyOrg/run-evidence`). The behaviour below is what it did, and what the script should do:

1. **Saved first, always.** Each worktree's untracked and ignored `.dev/` files, plus `.superclaude/`, are copied into the evidence repo, pushed, and checked against GitHub byte for byte. A names-only secret check runs first: a hit names the file and never prints the value.
2. **A stated reason for a worktree with no merged pull request.** `archive` and `retire` take `--as oneoff|abandoned|cancelled|detached|closed-pr<N>|landed-pr<N>`. The reason is written into the saved folder's name and `MANIFEST.md`, for example `2026-10-28_abandoned_fix-ccsession-typed-input`. Still a dry run unless `--apply` is given. It proceeds only if every commit is on GitHub or saved as a bundle and any linked issue is closed or cancelled.
3. **Edits and commits that exist nowhere else.** Uncommitted edits to tracked files are saved as `tracked-changes.patch`. They are restored (discarded) only after the patch on GitHub matches the live edits byte for byte, so the removal needs no `--force`. A commit that exists on no remote branch is saved as a git bundle. This path is only for a worktree a person names as abandoned or detached; a merged worktree with tracked edits stays kept (rule 5 and decision 2 of issue 687).
4. **Odd files.** A symlink is saved as a symlink and listed in `saved-paths.txt`. A saved folder that is itself a git repository is stored as `.git-embedded` so git keeps its files.
5. **Ignored state.** Treat ignored `.superclaude/` files as saved state, like `.dev/`. Treat `relative-home/.cache/uv/` and `.superclaude/.gitignore` as build output.
6. **Process scan.** Ignore an unreadable process entry that is not inside the worktree; one inside it still keeps the worktree.
7. **Removal as before.** Clear only the saved untracked files (`git clean -f -x --` on the exact paths in `saved-paths.txt`), then `orca worktree rm` or `git worktree remove` without `--force`, then `git branch -d` only. Close idle Orca terminals first and re-check. No remote branch is touched.
8. **Retire the side tool** when this lands (decision 6 of issue 687).

## Acceptance Criteria

- [ ] `archive` and `retire` save and remove a worktree with no merged pull request only with a stated `--as` reason and `--apply`, and refuse whenever something would be lost: a commit on no remote branch without a bundle, a patch that does not match the live edits, an open issue, a running process inside, or a possible secret.
- [ ] Ignored `.superclaude/` files are saved with `.dev/`, and the uv cache and the generated `.superclaude/.gitignore` no longer keep a worktree.
- [ ] An unreadable process entry outside the worktree no longer keeps it; one inside the worktree still does.
- [ ] Symlinks, nested git folders and local-only commits are saved and verified, each with a test that fails if its rule is removed.
- [ ] A dry run over the worktrees that existed on 2026-11-26 keeps every worktree it kept then, except the ones this issue names, and the side tool in `run-evidence` is retired.
- [ ] No `--force`, no `git branch -D`, no `rm`, no push to a source repo and no remote branch delete appears in any command the script runs; no output names an agent or a model.

## Out of Scope

The 7-day idle wait; the open-issue rule (issue 687 decisions 4 and 5); anything in IronFlow worktrees; changing the evidence repo's folder layout; deleting remote branches; the daily automation definition.

## Components Affected (from `/sc:analyze`)

All on `origin/master`, checked 2026-11-26:

- `scripts/worktree_cleanup.py`: the save step `archive_worktree` (near line 2274, the merged check near line 2290), the keep reasons for ignored state (near line 1746) and the process scan (near lines 1761 and 2574).
- `src/superclaude/commands/worktrees.md`: document `--as`.
- `scripts/worktree_cleanup_PROVENANCE.md`: only if text adapted from Jay Wedgeworth's files (Apache-2.0) changes.
- `tests/worktree_cleanup/` (has `conftest.py` and `fixtures/`): new cases.
- Outside this repo: `IronbellyOrg/run-evidence`, `tools/archive-workspace.sh` (retire) and `README.md` (say the script owns the save).

## Related Issues/PRs

- #687 (closed): the original design and its 11 decisions. Decisions 1, 2 and 3 are the rules this extends. Spec: `.dev/issues/687/SPEC-worktree-cleanup.md`.
- Pull request 711 (merged 2026-11-22): the script and command.
- Possible duplicates: the skill's search found none open.
- The side tool and 13 saved folders: https://github.com/IronbellyOrg/run-evidence/blob/main/tools/archive-workspace.sh, for example https://github.com/IronbellyOrg/run-evidence/tree/main/IronClaude/clayphi/2026-10-28_abandoned_fix-ccsession-typed-input and https://github.com/IronbellyOrg/run-evidence/tree/main/IronClaude/clayphi/2026-11-26_pr864_issue-758.
- The earlier cleanup on 2026-11-24 (38 worktrees saved and removed): see the evidence repo's `README.md` and the comments on #687.

## Priority

Medium: a planned feature (the Medium trigger of the Priority rule set in `refs/create.md`); today the worktrees are removable by hand with a side tool, so nothing is blocked and no data is at risk.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: `master`.

Commands, in order: `/sc:workflow` on this issue to get the tasklist, then `/sc:implement` on that tasklist, then `/sc:pr-submit --monitor 3`. The design is written in Proposed Solution; nothing is left to design before the workflow step.

Assumptions: `--as` applies to the `archive` and `retire` verbs only (not `prune`, which decides for every worktree and never takes a person's reason); the labels are the six listed above; the file and line references are from `origin/master` on 2026-11-26 and may have moved.

Steps, in order:

- Step 1: `scripts/worktree_cleanup.py`, `archive_worktree` and the retire path: accept `--as <reason>`, relax the merged-pull-request requirement only for that, write the reason into the folder name and `MANIFEST.md`, save a patch and a bundle, and restore edits only when the saved patch matches the live edits.
- Step 2: same file, save step: include ignored `.superclaude/` files, symlinks and nested `.git` folders (as `.git-embedded`) and list them in `saved-paths.txt`.
- Step 3: same file, keep reasons: treat `relative-home/.cache/uv/` and `.superclaude/.gitignore` as build output (near line 1746) and ignore an unreadable process entry outside the worktree (near lines 1761 and 2574).
- Step 4: `src/superclaude/commands/worktrees.md`: document `--as`, its labels and the refusals.
- Step 5: `tests/worktree_cleanup/`: add the cases below.
- Step 6: in `IronbellyOrg/run-evidence` (a separate small change after the script merges): `tools/archive-workspace.sh` becomes a pointer to the script, and `README.md` says so.
- Step 7: `make sync-dev`, the regression gate, then `/sc:pr-submit --monitor 3`.

## Test plan

- Tests to add or change: new cases in `tests/worktree_cleanup/`: a worktree with no merged pull request is refused without `--as` and saved and removed with it; each refusal (a commit on no remote branch without a bundle, a patch that does not match, an open issue, a running process inside, a possible secret); the patch restore only when it matches byte for byte; a symlink saved as a symlink and counted; a nested `.git` stored as `.git-embedded`; `.superclaude/` saved; the uv cache and generated ignore file not keeping a worktree; an unreadable process entry outside the worktree ignored and one inside still keeping it; no forbidden command (`--force`, `git branch -D`, `rm`, a push to a source repo, a remote delete) ever run. Each case must fail if its rule is removed.
- Regression gate: the full test suite, `make lint` and the sync checks that `/sc:pr-submit` runs, all green; no em or en dashes in new files.
- How a reviewer verifies: run `retire --as abandoned` without `--apply` on a throwaway worktree against a local bare repository and read the table and the planned saved folder; run it with `--apply` and read the `VERIFIED` line and that the worktree is gone and the saved folder is on the evidence remote; run `list` over the real worktrees and confirm nothing that was kept before is now removable except what this issue names.

<!-- sc:issue:create template=issue-feature-simple -->

