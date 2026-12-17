# Summary: #881 [FEATURE] /sc:worktrees also handles finished worktrees with no merged pull request, and generated .superclaude files

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/881
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex (script, command file, tests and an outside repo), plus open decision 1 on who may pass `--as`; hands off to `/sc:design`

## What the issue asks for

Make `/sc:worktrees` able to save and remove finished or abandoned worktrees that have no merged pull request, but only when a person states the reason with `--as <label>` on `archive` and `retire` (with `--apply`). It must save uncommitted edits as a patch and unpushed commits as a bundle, and refuse when anything would be lost. It must also save ignored `.superclaude/` files with `.dev/`, stop counting the uv cache and `.superclaude/.gitignore` as local state, and ignore an unreadable process entry outside the worktree. All four gaps still exist on `origin/integration`. Open decision 1: whether a coordinator may pass `--as` (today the coordinator route allows no other flag).

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `scripts/worktree_cleanup.py` | Main change: `archive_worktree` (line 2274, merged check 2290), rule 2 (1688), `_rule5` (1731), `classify_status` and `BUILD_OUTPUT_*` (73-93, 953), `scan_processes` (1177-1189), `_rule6` (1755), removal (2592-2642) |
| `src/superclaude/commands/worktrees.md` | Document `--as`; coordinator wording and "no other flag" boundary (line 79) |
| `tests/commands/test_worktrees_command.py` | Pins the coordinator boundary (line 116); changes only if option (b) is chosen |
| `tests/worktree_cleanup/` | New cases next to `test_archive.py`, `test_rules.py`, `test_removal.py`, `test_pipeline.py` |
| `docs/designs/issue-closeout-coordinator-route.md` (D4, line 69) | Coordinator route from issue 771 (PRs 978, 987, 1012); `src/superclaude/core/WORKER-CONTRACT.md` also changes under option (b) |
| `scripts/worktree_cleanup_PROVENANCE.md` | Only if adapted Apache-2.0 text changes |
| `IronbellyOrg/run-evidence` (outside repo) | Retire `tools/archive-workspace.sh`, update `README.md` |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

## Requirements and decisions the plan must carry (accumulated through three plan reviews)

Requirements taken from the issue body (GitHub issue 881, "Proposed Solution" and "Acceptance Criteria"), which the summary above leaves out:

- Odd files: a symlink is saved as a symlink and listed in `saved-paths.txt`; a saved folder that is itself a git repository is stored as `.git-embedded` so git keeps its files.
- Acceptance: "Symlinks, nested git folders and local-only commits are saved and verified, each with a test that fails if its rule is removed."
- Acceptance: `archive` and `retire` refuse whenever something would be lost: a commit on no remote branch without a bundle, a patch that does not match the live edits, an open issue, a running process inside, or a possible secret.
- Acceptance: no `--force`, no `git branch -D`, no `rm`, no push to a source repo and no remote branch delete appears in any command the script runs; no output names an agent or a model.
- The reason is written into the saved folder's name and `MANIFEST.md`, for example `2026-10-28_abandoned_fix-ccsession-typed-input`; labels are `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` and `landed-pr<N>`; the 7-day idle wait, the open-issue rule and the evidence repo layout stay as they are.

Design decisions already settled by the reviews (the plan keeps them):

- Option (a): `--as` is typed by a person only; the coordinator route and `src/superclaude/core/WORKER-CONTRACT.md` stay unchanged. `--as` exists on `archive` and `retire` only; `prune` and `list` never take it. Every usage error exits 64 (an `ArgumentParser.error` override).
- Process scan: an unreadable own-user entry is ignored only when its command name is in a small named set (`chrome-sandbox`) AND its command line, read at scan time from the `proc_root` argument, is readable and does not name the worktree; an unreadable command line keeps the worktree.
- Under a reason the save always runs for patch and bundle (the "nothing to save" return, the `if _has_dev_files` guard of `remove_worktree` and the save-state gate of `assess` are skipped; an earlier saved folder is reused only when it also holds the current patch and bundle digests).
- Patches: raw bytes with `--no-ext-diff --no-textconv`; one working-tree patch and one staged patch; each verified with `git apply --check --reverse` (`--cached` for the staged one); an empty patch is an explicit outcome (no file, `none` in the manifest, no apply check); restore only when the live bytes equal the verified saved copy read back from the evidence repo; if the removal is then refused, re-apply the saved patches and end `failed` with the patch path.
- Remote refs: `git fetch --prune origin` runs only with `--apply` (dry runs write nothing and run no fetch), fails closed, and the local-only commit count uses `--not --remotes`.
- The `archive` verb under a reason passes `reason` to `archive_worktree` only with `--apply`, and refuses a running process inside the worktree.
- Rules under a reason: pull request N for `closed-pr<N>` and `landed-pr<N>` is looked up in `assess` (rules stay pure) and must belong to the worktree's branch; `detached` lifts only rule 1's detached-HEAD keep; a rule-3 keep is a plain keep (never exit 69); rule 6 (nested checkout) stays, so `retire --as` still keeps a worktree with a nested checkout and only `archive --as` reaches `.git-embedded`.
- With no pull request the folder name, the manifest and the evidence commit message do not read `pr.author`, `pr.merged_at` or `pr.number`; the subject keeps the `archive(` prefix a later run checks for; the folder name is `<repo>/<owner>/<YYYY-MM-DD>_<label>_<branch-words>` with the owner from the worktree's origin.
- The branch is removed by `git branch -d` only: a branch with a local-only commit is kept as "not fully merged" while the bundle holds the commit.
- The change in `IronbellyOrg/run-evidence` cannot be made in this pull request; the plan prepares the handover text (its script prints `archive <worktree> --as <label> --apply`) and records the follow-up as an owner decision.
- Constraint wording: "no `rm`" means no `rm` program; the `orca worktree rm` removal verb is allowed and the check reuses `forbidden()` from `tests/worktree_cleanup/test_safety.py`.
- The patch and bundle are split at `ARCHIVE_PART_BYTES` like the archive; `tests/worktree_cleanup/test_pipeline.py` gets one new case.

## Revision 4: open blockers of the third plan review and the fixes the new plan must carry

The previous plan (package TASK-WF-regenerateSource-20261203-121217) was repaired in two surgical cycles and still carries six open blocking findings (report `.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-121217/artifacts/rereview-cycle2.md`, later archived with the package). The lesson of the three reviews is that every extra scan shape added more edge cases; the new plan therefore replaces the several text-history scans with ONE rule: scan the objects that will be published, and write nothing before every scan has passed.

The scanning rule (fixes F2, F3, F4, F5, F6 and N2):

- Local-only commits (Task that saves the bundle): list the objects the bundle will carry with the read shape `git rev-list --objects HEAD --not --remotes` and read their raw content with the read shape `git cat-file --batch` (object ids on standard input); scan every object's raw bytes with `SECRET_CONTENT_RES` and every listed path name with `SECRET_NAME_RE`. This covers binary files, merge commits, deleted files and renamed paths, which `git log -p` does not print. Refuse above a stated output size cap with a clear reason.
- Nested git folders (the `.git-embedded` save): scan every object of the nested object store, reachable or not, with the read shape `git cat-file --batch-all-objects --batch` run in the nested folder, and the path names with `git rev-list --objects --all --reflog --indexed-objects` run in the nested folder; scan every file under the nested `.git` except `objects/` (config, hooks, logs, packed refs) with `first_secret`. This replaces `git log -p`, `git fsck` and any `-C` use: the nested shapes run with the nested folder as the working folder of the runner call, so the existing generic leading `-C` handling is untouched.
- The tracked-change scan (patches): scan only the added lines of each patch (lines starting with `+`, not `+++`) with `SECRET_CONTENT_RES`, so an edit near an existing token-shaped fixture is not refused for text it did not add; and run `first_secret` (name and raw bytes) on every path of the changed list that is a regular file, with `SECRET_NAME_RE` also applied to deleted and renamed-away paths; a symlink is scanned by its link text, a directory (a submodule pointer) is skipped for raw bytes but its name is checked.

Blocking findings to fix (id, defect, required fix):

- F1 (nested shapes and the saved list): the nested shapes were bound to the list filled by `register_saved`, which is called only after a verified save in `remove_worktree` and never by the `archive` verb, so every save of a nested repository failed. Fix: a separate registry `register_nested(folders)` on the runner, filled after `check_save_paths` and before the scans; the nested shapes are accepted only when the runner call's working folder is in that registry; `register_saved` and the `git clean` and `git restore` checks do not use it.
- F2 (a token staged in a nested repository's index): fixed by the all-objects scan above (a staged blob is an object in the store).
- F3 (binary files and merge commits in local-only commits): fixed by the object scan above.
- N2 (a staged-only change to a secret-named file): the changed-path list is the union of `git diff --name-only -z --no-renames HEAD` and `git diff --name-only -z --no-renames --cached HEAD` (both exact read shapes); `first_secret` and the name check run on the union.
- R3-QA-01 (write order): every read and scan runs first and writes nothing; only after all pass is anything written into the partial folder (the patches, then `tracked-paths.txt`, then the bundle), so a refusal leaves the partial folder empty.
- R3-QA-02 (an empty path list is not an empty change): the restore and the rollback re-apply are skipped only when both saved patches are empty; the path list is the union above.

Medium findings of the same review the new plan must not repeat: the process check of the `archive` branch is the same test as `_rule6` (refuse when `processes_inside` is non-empty and the worktree has no live Orca terminal, or when the scan failed; `archive` closes no terminal); the secret scan covers added lines only (above); the fixture that expects the branch to be removed sets an upstream on the branch; a changed path that is a directory must not crash `first_secret`.
