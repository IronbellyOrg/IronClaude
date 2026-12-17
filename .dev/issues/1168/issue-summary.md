# Summary: #1168 [BUG] Worktree archive: close four secret-leak gaps left open in PR 1164 (issue 881 follow-up)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1168
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`; a security change in a 4900-line script, with 12 items and a test for each)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex issue (secret-leak prevention across several scan paths, in the save step of `/sc:worktrees archive` and `retire`), so it goes to `/sc:design` after a brainstorm; the issue does state a "Done when" criterion, but Complex always routes to brainstorm.

## What the issue asks for

Follow-up to PR 1164 (issue 881, `/sc:worktrees archive --as` and `retire --as`). Four gaps let a secret reach the evidence repository without being scanned: (1) a URL password on an unchanged context line of a tracked patch, (2) a URL password in an unstaged binary change, (3) a secret-named path that exists only in a dangling commit of a nested repository, (4) an index-only nested path that shares its blob with another file. Items 1 to 4 each need a fix and a test that fails without it. Items 5 to 12 (symlink name check, token across a read boundary, crafted loose object, quoted binary path, three test gaps, a missing paths file, `.superclaude/.gitignore` handling and a docs wording) are each fixed or closed with a one-line reason. Constraints: no `--force`, no `git branch -D`, no new file deletion, any new git read shape listed in the allowed-command tables and their test.

The accuracy check found the issue current at `origin/integration` 94f406cbd: PR 1164 is merged and all code claims still hold. See `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1168/accuracy-check.md`.

## Relevant files and systems (cheatsheet)

All paths are in the repo root. Line numbers are from `origin/integration` at 94f406cbd.

| Path or system | Why it matters |
|---|---|
| `scripts/worktree_cleanup.py` | The whole change lives here. Item 1: `_scan_tracked` (about line 3018) and `_added_text` (line 2934). Item 2: `file_has_secret` (line 2403), `first_secret` (line 2425), `_URL_CREDENTIAL_BYTES_RE` (line 2438). Items 3 and 4: `_NESTED_PATHS_TAIL` (line 339), `_NESTED_READ_TAILS` (line 341), `scan_nested_repos` (line 2625). Item 5: `_scan_git_folder` (line 2694). Item 6: `_scan_stream` (line 2447), `file_has_secret`. Item 7: `_unread_git_data` (line 2600). Item 8: `_new_blob_ids`, `_staged_binary_hit` (line 3009). Item 10: `write_unshared_work` (line 3226). Item 11: the porcelain status parse near line 1277. |
| `_WORKTREE_READ_TAILS` / `_NESTED_READ_TAILS` (same file, lines 307 and 341) | Positive allowlist of git commands; any new read shape (for example `ls-files -z --cached`, a commit-object listing) must be added here. |
| `tests/worktree_cleanup/test_runner.py` | Must list every new allowed git read shape (per the pick-up note). |
| `tests/worktree_cleanup/test_archive.py` | Home for the new failing-first tests for items 1 to 8, 10 and 11. |
| `tests/worktree_cleanup/test_verbs.py` | Item 9: the prune spy that reads only keyword arguments. |
| `docs/user-guide/commands.md` (line 654 and 657) | Item 12: wording of the `--as` rules for `archive` versus `retire`. |
| Task notes `.dev/tasks/done/TASK-WF-regenerateSource-20261203-145732/artifacts/retries/T1`, `T4`, `T6`, `T7`, `T9`, `T10` (`notes.md`) | Source of items 5 to 12; may no longer exist at this path. |
| PR 1164 (https://github.com/IronbellyOrg/IronClaude/pull/1164), issue 881 | Origin of the work; plan constraints of 881 apply. |
| Evidence repository (`RUN_EVIDENCE_REPO`, default `IronbellyOrg/run-evidence`) | The destination a leak would reach; why items 1 to 4 are first priority. |

Checks to run: `uv run pytest tests/worktree_cleanup tests/commands`, `ruff check`, `ruff format --check src/ tests/`.

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
