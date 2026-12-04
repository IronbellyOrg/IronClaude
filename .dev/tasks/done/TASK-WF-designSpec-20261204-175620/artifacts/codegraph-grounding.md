# Codegraph grounding for TASK-WF-designSpec-20261204-175620

Revision note: carried over from the superseded package `TASK-WF-designSpec-20261204-170618` (now at `.dev/tasks/archive/TASK-WF-designSpec-20261204-170618/`), whose original copy keeps the full text. The plan changed in one place only (Task 7, finding F1: the empty-id-set rule and one acceptance bullet), so the sections below still describe this plan. The reflect run re-checked the line anchors on 2026-12-04 against HEAD `decb727fc` and found them unchanged; its own readiness check read `index_state: fresh` at 2026-12-04T17:20:04Z.

## Run state

- index_state: fresh
- checked_at: 2026-12-04T17:07:57Z (workflow run); 2026-12-04T17:20:04Z (reflect run)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1168
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1168
- access: mcp (lookup tools listed)
- switch: SUPERCLAUDE_CODEGRAPH_PRIMITIVES unset (not off)
- build running at check time: none
- tokens: none (no `graph:*` degradation)

## Resolved symbols

Definition lines in `scripts/worktree_cleanup.py` (re-read and unchanged): `_LOCAL_PATHS_TAIL` 303, `_WORKTREE_READ_TAILS` 307, `_CAT_FILE_TAIL` 324, `_NESTED_PATHS_TAIL` 338, `_NESTED_READ_TAILS` 341, `Runner._check_git_save` 517 (nested-tail branch 541-546), `SECRET_NAME_RE` 2316, `file_has_secret` 2403, `first_secret` 2425, `_URL_CREDENTIAL_PATTERN` and the two compiled forms 2434-2438, `_scan_stream` 2446, `_git_object_hit` 2556, `_unread_git_data` 2600, `scan_nested_repos` 2625, `_scan_git_folder` 2699, `_read` 2889 and `_Refuse` 2885, `_read_tracked` 2904, `_added_text` 2934, `_object_hit` 2952, `_new_blob_ids` 2973, `_staged_binary_hit` 3000, `_scan_tracked` 3019, `_local_objects` 3059, `_read_unshared` 3155.

The new names the tasks introduce (among them `_batch_objects`, `_hunk_lines`, `_context_has_url_password`, `_index_blob_ids`, `_old_binary_hit`, `_secret_name_part`, `_secret_tree_entry`, `_DOC_HOST_EXEMPTION`, `_URL_CONTEXT_BYTES_RE`, `_URL_CUT_TAIL_RE`, `_HUNK_TAIL_CUT`) were free (searched in `scripts/`, `tests/`, `src/`).

Test-side anchors re-read: `make_nested` 1102, `scan` 1112, `prep` 1645, `raw_git` 1638, `local_commit` 1673, `read_work` 1679, `refused` 1683 (all `tests/worktree_cleanup/test_archive.py`); `WORKTREE_READS` 566, `WORKTREE_WITH_INPUT` 591, `NESTED_READS` 600 (`test_runner.py`); `RULES_UNDER_AS` 34 (`tests/commands/test_worktrees_command.py`); docs rows at `docs/user-guide/commands.md` 661 and 664 (the design spec says 654 and 657; the tasks name them by text).

## Dependents

Call sites confirmed by Grep (the graph gives the caller's definition line only): `_git_object_hit` is called by `scan_nested_repos` (2678) and `_object_hit` (2965); `_object_hit` by `_staged_binary_hit` (3015) and `_bundle_local_commits` (3130); `file_has_secret` by `first_secret` (2428); `first_secret` by `_scan_tracked` (3038) and `archive_worktree` (3603); `_scan_stream` by `_scan_git_folder` (2725); `_added_text` by `_scan_tracked` (3029); `_new_blob_ids` by `_staged_binary_hit` (3004); `_scan_tracked` by `_read_unshared` (3159); `scan_nested_repos` by `archive_worktree` (3600); `_LOCAL_PATHS_TAIL` by the allowlist entry (318) and the `log` read (3125); `_NESTED_READ_TAILS` by `Runner._check_git_save` (541). Files that reference any changed name: `scripts/worktree_cleanup.py`, `tests/worktree_cleanup/test_archive.py`, `test_runner.py`, `test_verbs.py`, `tests/commands/test_worktrees_command.py`, `docs/user-guide/commands.md`.

## Pre-check

Advisory, from the workflow run (13 tasks checked, 0 unresolved names, 0 unnamed dependents), plus the reflect review: the evidence validator re-read about 175 citations and found none unfounded. The review report (`.dev/reflect/pre-designSpec-20261204171331/REPORT.md`) lists one Blocking finding (F1, repaired in this package), three Medium findings (F2 Task 5 length statement, F3 skip clauses for unverified fixtures, F4 a pre-existing symlink-to-binary gap outside this plan) and five Notes, none repaired here.
