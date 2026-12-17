# Codebase context (Wave 2A, codebase scan)

Tier: `primary`. The Augment search ran cleanly but returned only task-archive diffs and unrelated hook scripts, so the facts below come from direct reads of `scripts/worktree_cleanup.py` and the tests in this worktree (HEAD 94f406cbd plus the untracked `.dev/issues/1168/`). Line numbers are from that checkout.

## Where each gap lives

| Gap | Code | Why it leaks |
|---|---|---|
| 1 | `_scan_tracked` 3019-3045, `_added_text` 2934-2949 | Scans `+` lines only; patch files `tracked-changes.patch` and `staged-changes.patch` are saved whole (context ` ` and removed `-` lines included) |
| 2 | `_scan_tracked` 3036-3041 -> `first_secret` 2425 -> `file_has_secret` 2403 | Binary working-tree path checked with token patterns only; no `_URL_CREDENTIAL_BYTES_RE`. Staged binaries use `_staged_binary_hit` 3000 -> `_object_hit` -> `_git_object_hit` 2556, which does check URL passwords |
| 3 | `scan_nested_repos` 2625-2696 | Name checks use `rev-list --objects --all --reflog --indexed-objects` and `log --all --reflog --name-only`; neither walks a commit no ref or reflog reaches. Object bytes of dangling commits are content-scanned only |
| 4 | `scan_nested_repos` 2683-2692 | `rev-list --objects` shows one name per blob id; the index is not in `log` |

## Neighbouring items 5 to 12

| Item | Code |
|---|---|
| 5 symlink in nested `.git` | `_scan_git_folder` 2712-2720: link text scanned, `SECRET_NAME_RE` applied only to regular files at 2725 |
| 6 token across 1 MiB boundary | `file_has_secret` keeps 256 bytes (2414); `_scan_stream` keeps 1024 (2454) |
| 7 crafted loose object | `_unread_git_data` 2600-2622: a loose file whose id is in `ids` counts as read |
| 8 quoted staged binary path | `_new_blob_ids` 2973-2997: a header that is not `a/<p> b/<p>` gives no entry, `_staged_binary_hit` refuses at 3009 |
| 10 paths file | `write_unshared_work` 3226 |
| 11 `.superclaude/.gitignore` | porcelain status parse near line 1277 (not re-read in this run) |

## Constraints visible in the code

- `Runner.check_allowed` (`_check_git_save`, lines 517-595) accepts a git call only when `(verb, tail)` is in `_WORKTREE_READ_TAILS` (307) or `_NESTED_READ_TAILS` (341). A nested tail runs only in a registered nested folder; any stdin on a nested `cat-file` must be object ids (`_check_object_ids`, 598).
- Tests that must list a new shape: `tests/worktree_cleanup/test_runner.py` lines 601-602 (the allowed lists), 662, 694 and `test_nested_read_shapes_only_for_a_registered_nested_folder` at 729.
- `SECRET_NAME_RE` (2316) only matches the last path component (`(^|/)(...)$`), so checking each tree-entry name on its own gives the same answer as checking the full path.
- Reasons returned name a path or patch only; `_git_object_hit` never keeps matched text.
- `_OBJECT_ID_RE` (348) already accepts 40 and 64 hex digits, so SHA-256 repositories are in scope.
- Existing test homes: `test_archive.py` (nested scans around lines 1120-1600, `wc`/`case` fixtures), `test_verbs.py` (prune spy, item 9).
