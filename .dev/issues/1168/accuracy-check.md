## Accuracy check for #1168

**Verdict:** current

Checked against `origin/integration` at 94f406cbd, and the pull requests merged since the issue was opened (67, list truncated: no).

All code claims were read from `origin/integration:scripts/worktree_cleanup.py` (4923 lines; the local Coordinator checkout is behind and holds an older, shorter copy, so it was not used). No commit after PR #1164 touches `scripts/worktree_cleanup.py` or `tests/worktree_cleanup/`; the last one is af242e129 (part of PR #1164). Line numbers in the issue have drifted a little (the issue says "around"), the behaviours have not changed.

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "the URL-password scan of a tracked patch looks only at the added lines, but the published `tracked-changes.patch` also holds unchanged hunk context lines" (`scripts/worktree_cleanup.py` around line 3030) | still true | `_scan_tracked` runs `_URL_CREDENTIAL_BYTES_RE.search(_added_text(patch))` for both patches (about line 3029-3032); `_added_text` at line 2934 keeps only `+` lines inside hunks. Context lines are published (`put(TRACKED_PATCH_NAME, work.working_patch)`, line 3248) unscanned for URL passwords. |
| 2 | "an unstaged binary change is checked through `first_secret()` and `file_has_secret()`, which do not use the URL-password pattern" | still true | `_scan_tracked` binary loop calls `first_secret` (line 2425), which calls `file_has_secret` (line 2403); that function uses only `_bytes_have_secret`. The URL pattern is used by `_scan_stream` (line 2447) and the nested scan only. |
| 3 | "the nested history path list (`git log --all --reflog --name-only`) does not walk dangling commits, yet their objects are archived and scanned by content" | still true | `_NESTED_PATHS_TAIL` at line 339 is `--all --reflog`; `rev-list --objects --all --reflog --indexed-objects` (line 2661) also starts from refs and the reflog. `cat-file --batch-all-objects` (line 2651) scans every object by content. Nothing lists paths from dangling commits. |
| 4 | "a path that exists only in the nested index and shares its blob with another file is not name-checked (the history list does not include the index). Fix idea: add `git ls-files -z --cached` to the nested read shapes" | still true (partly mitigated) | The nested rev-list listing now has `--indexed-objects` (af242e129), so index-only paths with a unique blob are named. But `rev-list --objects` names a blob once (comment at line 338), so an index-only path sharing a blob with another path is still not checked. `_NESTED_READ_TAILS` (line 341) has no `ls-files` shape. |
| 5 | "A symlink under a nested `.git` (outside `objects/`) whose own name is secret-shaped is not refused by name; only its link text is scanned" | still true | `_scan_git_folder` symlink branch (about lines 2704-2712) scans link text and `continue`s; `SECRET_NAME_RE.search(rel)` runs only for regular files (line 2725). |
| 6 | "A token longer than 1 KiB that straddles a 1 MiB read boundary could be missed by the nested scan and by `file_has_secret`" | still true | `_scan_stream` keeps `keep = 1024` bytes between blocks (line 2455); `file_has_secret` keeps `keep = 256` (line 2411). |
| 7 | "A crafted loose object file that repeats a packed object's id with other bytes counts as read without being read" | still true (by code reading, not by a test run) | `_unread_git_data` (line 2600) returns False for any loose path whose id is in `ids`, with no content comparison. |
| 8 | "A staged binary whose path git quotes (non-ASCII name) is refused as 'could not be matched in the staged patch'" | still true | `_new_blob_ids` skips a header without the plain `a/<path> b/<path>` shape; `_staged_binary_hit` raises `_Refuse(f"{path} could not be matched in the staged patch")` (line 3009). |
| 9 | Test gaps: sorted object-list comparison after the bundle, final HEAD comparison, prune spy reads only keyword arguments | not re-verified | Test files exist (`tests/worktree_cleanup/test_archive.py`, `test_runner.py`, `test_verbs.py`) and none changed after PR #1164; a quick grep did not find a prune spy or the comparison tests, so the issue's statement is not contradicted. Each sub-item needs a closer read by the implementer. |
| 10 | "`write_unshared_work` writes `tracked-paths.txt` only when the changed-path list is non-empty" | still true | `if work.paths: put(TRACKED_PATHS_NAME, ...)` at line 3249-3250. |
| 11 | "`.superclaude/.gitignore` is treated as not local state only when it is ignored (`!!`)" | still true | Line 1277: `if xy == "!!" and parts == (".superclaude", ".gitignore")`; docstring at line 1245-1246 describes the same exception. |
| 12 | "Documentation only: in the user guide, the shared rules block under `--as` is worded for both verbs, but for `archive --as` the idle-floor and pinning rules are never evaluated" | not confirmed | `docs/user-guide/commands.md` line 654 already says "`retire --as` keeps the idle floor and the pinning keeps" and line 657 says "For `retire --as` the other rules apply as written". Whether the "eight rules" paragraph still misleads an `archive --as` reader is a wording judgement; the implementer should re-read it. Not evidence of out_of_date. |
| 13 | "Land pull request 1164 first, or branch from it." | satisfied | PR #1164 merged 2026-12-03T17:24:10Z, five seconds after the issue was created (17:24:05Z); its commits are on `origin/integration`. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1164 | feat(worktrees): save and remove worktrees with no merged pull request (issue 881) | `scripts/worktree_cleanup.py`, `tests/worktree_cleanup/*`, `docs/user-guide/commands.md` | The source of the issue; merged right after the issue was filed. The code the issue describes is now on `origin/integration`, so the branch-from-it note is met. |
| #1178 | feat(observe): sweep latest.json with one hour of history, join, collapsible items, export fields (issue 706, stage 2) | `docs/user-guide/commands.md` | Edits other sections of the same user guide; no effect on item 12 or any code item. |
| #1202 | feat(pr-submit): raise the default Review Repair rounds to 4 and the hard cap to 6 (issue 1102) | `docs/user-guide/commands.md` | Edits other sections of the same user guide; no effect on this issue. |

The other 64 returned pull requests were not listed by scout.md as touching `scripts/worktree_cleanup.py`, `tests/worktree_cleanup/` or the worktrees section of the user guide. The scout list for #1164 was cut at 100 files, so that PR's file list is potentially incomplete, but the git history of the two code paths confirms no later change.

<!-- sc:issue:accuracy-check -->
