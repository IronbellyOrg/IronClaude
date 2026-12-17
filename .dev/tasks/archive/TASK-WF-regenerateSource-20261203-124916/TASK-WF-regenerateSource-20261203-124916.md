---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-regenerateSource-20261203-124916
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Let /sc:worktrees save and remove worktrees with no merged pull request, and stop three false keeps

Source: ./source.md
Goal: `scripts/worktree_cleanup.py` saves and removes a finished or abandoned worktree that has no merged pull request when a person states the reason with `--as <label>` on `archive` and `retire` (with `--apply`), saves the tracked edits as verified patches and every commit that is on no freshly fetched remote ref as a verified bundle, scans every object it is about to publish for secrets before it writes anything, refuses whenever something would be lost, saves ignored `.superclaude/` files with `.dev/`, no longer keeps a worktree for the uv cache, the generated `.superclaude/.gitignore` or an unreadable process entry that is positively outside it, and the command file documents the new flag.

## Constraints

- Open decision 1 of the source (who may pass `--as`) is unanswered. This plan builds option (a): `--as` is typed by a person only. The coordinator route (exactly `archive <worktree>` then `retire <worktree> --apply`, "never any other flag") stays unchanged, so `src/superclaude/core/WORKER-CONTRACT.md` and `docs/designs/issue-closeout-coordinator-route.md` are not edited. Option (b) would be a separate change under issue 771.
- `--as` exists on `archive` and `retire` only. `prune` and `list` never take a reason. The labels are `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` and `landed-pr<N>`.
- The 7-day idle rule (`_rule7`), the open-issue rule (`_rule4`, so an abandoned attempt whose issue is still open is kept by design), rule 6 (`holds another checkout`, so `retire --as` still keeps a worktree that holds a nested checkout and only `archive --as` reaches `.git-embedded`), IronFlow worktrees, the evidence repo's folder layout, remote branch deletion and the daily automation definition stay as they are.
- The scope of Task 6 (symlinks saved as symlinks, nested git folders stored as `.git-embedded`) and of Task 7 (local-only commits saved and verified) comes from the GitHub issue body quoted in `./source.md` under "Requirements and decisions the plan must carry", not from the summary above it.
- One scanning rule governs every save: scan the objects that will be published, and write nothing into the partial folder before every scan has passed (see Revision 4 of `./source.md`). A refusal names the file or path only and never prints the matched value.
- No command the script runs may use `--force`, `git branch -D`, the `rm` program, a push to a source repo or a remote branch delete. The removal verb `orca worktree rm` is allowed; the check that proves this reuses `forbidden()` from `tests/worktree_cleanup/test_safety.py`, which reads `rm` as the program name. Every new command goes through the `Runner.check_allowed` allowlist with an exact shape, and no new shape uses a leading `-C` (the existing generic `-C` handling stays unchanged). No output may name an agent or a model.
- No em dash or en dash in any new or edited file.
- Edit installed primitives under `src/superclaude/` and run `make sync-dev`; never stage anything under `.claude/`.
- Every new rule gets a test that fails when the rule is removed. Tests go in `tests/worktree_cleanup/` next to the existing files and use their `wc` and `case` fixtures from `tests/worktree_cleanup/conftest.py` (real git repositories in temporary folders; no test pushes to a network remote).

## Phase 1: Stop three false keeps

## Task 1: Save ignored .superclaude files and stop counting the uv cache and .superclaude/.gitignore as local state

In `scripts/worktree_cleanup.py`, change `classify_status` so an ignored (`!!`) or untracked (`??`) path whose first segment is `.superclaude` is filed exactly like a `.dev` path (the `under_dev` test becomes "first segment is `.dev` or `.superclaude`"), so `archive_worktree` saves it and `_has_dev_files`, `saved_copy_cell` and `_rule5` already treat it as saved state. Before that test, file the exact path `.superclaude/.gitignore` under `ignored_generated`, and add the pair `(".cache", "uv")` to `BUILD_OUTPUT_PATHS` so `_is_generated_copy` files `relative-home/.cache/uv/...` under `ignored_generated`. Keep the `LocalState` field names (they now also hold `.superclaude` paths; say so in the class docstring) so `archive_worktree`, `_has_dev_files` and `table_row` need no edit. In `archive_worktree` the existing `__pycache__` filter stays; also skip ignored `.superclaude` paths that sit under `node_modules` or `.venv`, because they are build output that would make the copy very large.

Add tests in `tests/worktree_cleanup/test_facts.py` (the `classify_status` cases near `test_classify_status_edge_cases`), `tests/worktree_cleanup/test_rules.py` (rule 5) and `tests/worktree_cleanup/test_archive.py` (save and verify).

Acceptance criteria:
- `classify_status` puts `.superclaude/memory/reflect/note.md` (ignored) in `ignored_dev`, puts `.superclaude/.gitignore` and `relative-home/.cache/uv/x` in `ignored_generated`, and puts a generic unknown ignored file in `ignored_unknown` as before.
- `_rule5` no longer returns "ignored local state" for a worktree whose only ignored files are the uv cache and `.superclaude/.gitignore`, and still returns it for any other unknown ignored file.
- `archive_worktree` saves an ignored `.superclaude/memory/reflect/*.md` file into the archive and lists it in `saved-paths.txt`, does not save `.superclaude/node_modules/...` or `.superclaude/.venv/...`, and `remove_worktree` clears the saved file only after the save is verified.
- Existing callers still pass: `assess`, `table_row`, `saved_copy_cell` and the tests in `test_facts.py`, `test_rules.py`, `test_archive.py` and `test_removal.py`.
- Each new test fails when its rule is removed from `classify_status` or `archive_worktree`.

## Task 2: Ignore an unreadable process entry only when it is positively outside the worktree

In `scripts/worktree_cleanup.py`, change `scan_processes` so a `PermissionError` on `<proc_root>/<pid>/cwd` for the user's own pid no longer returns `ProcScan(False, ...)` by itself. Read, at scan time and from the `proc_root` argument (so a test with a fake proc root works), the entry's `comm` and `cmdline`, and record the entry in a new `ProcScan.unreadable` tuple of `(pid, command, cmdline text or None)`. Add a module constant `OUTSIDE_HELPER_COMMANDS = frozenset({"chrome-sandbox"})` (the command the issue names). Change `processes_inside` so an unreadable entry counts as inside unless its command name is in `OUTSIDE_HELPER_COMMANDS` AND its command line was read and does not name the worktree's real path; such an ignored entry gets a note in `ProcScan.notes`. An entry whose `cmdline` cannot be read is recorded with `None`, never as an empty string, and keeps the worktree. Every other unreadable own-user entry keeps the worktree ("in use: process <pid> (<command>)"), so the rule stays fail closed. A failure to list the proc folder, and any other `OSError`, still returns `ProcScan(False, ...)`.

Callers that must keep working: `_rule6` (the "in use" reason and the "process scan failed" reason), `remove_worktree` step 3 (the second scan and `processes_inside`), `_one_worktree` and `_assess_all` (they pass `scan_processes(proc_root)` to `assess`). Add tests in `tests/worktree_cleanup/test_facts.py` beside `test_scan_ignores_a_vanished_entry_and_another_users_entry`, and one case in `tests/worktree_cleanup/test_removal.py` for the second scan.

Acceptance criteria:
- A fake proc tree with an own-user entry whose `cwd` raises `PermissionError`, whose `comm` is `chrome-sandbox` and whose `cmdline` does not name the worktree gives `ProcScan.ok` true and no keep from `_rule6`.
- The same entry with a `cmdline` that names the worktree path keeps the worktree with "in use: process <pid> (chrome-sandbox)".
- An unreadable own-user entry with any other command name (for example `bash`) keeps the worktree.
- An unreadable own-user `chrome-sandbox` entry whose `cmdline` also cannot be read keeps the worktree.
- A failure to list the proc folder, and any non-permission `OSError`, still gives `ok` false and the "process scan failed" keep.
- `remove_worktree` treats the entries the same way in its second scan and does not stop on an ignored one.
- Each new test fails when its branch is removed.

## Phase 2: The reason flag and the allowed git commands

## Task 3: Add --as to archive and retire, validate the label and map usage errors to exit 64

Depends on: Task 1

In `parse_args` of `scripts/worktree_cleanup.py`, add `--as` (dest `reason`) to the `archive` and `retire` sub-parsers only, not to `list` or `prune`; the shared loop that adds `--apply` and `--out` stays unchanged. Add a function `parse_reason(text)` that accepts exactly `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` and `landed-pr<N>` (N is one or more ASCII digits) and returns the label, else raises a usage error. Make every usage error exit with `EXIT_USAGE` (64) instead of argparse's status 2: use an `ArgumentParser` subclass whose `error` method prints the usage and the message to standard error and exits with `EXIT_USAGE`, and use it for the main parser (sub-parsers inherit the class through `add_subparsers`). Replace the stale "Not built: the patch-and-bundle save" text in the `archive` sub-parser description with the new behavior.

Without `--as` nothing changes: archive and retire still need the merged pull request. With `--as` on `archive` and no `--apply`, `_one_worktree` prints the table and the planned saved folder and writes nothing (a dry run, unlike plain `archive`).

Add tests in `tests/worktree_cleanup/test_verbs.py`, which call `main`, so they see the exit code through `SystemExit` handling that the new `error` method makes return 64.

Acceptance criteria:
- `archive <w> --as abandoned` and `retire <w> --as closed-pr12 --apply` parse; `prune --as abandoned`, `list --as abandoned`, `--as nonsense` and `--as closed-pr` each end with exit code 64 and the usage message on standard error (the test asserts the code 64, not 2).
- `archive <w> --as abandoned` without `--apply` runs no save command (the command log of the `Runner` holds no `git add`, `git commit` or `git push` in the evidence clone, and no `git fetch` in any folder) and prints that it was a dry run.
- Without `--as`, the existing archive and retire tests in `tests/worktree_cleanup/test_verbs.py` pass unchanged, and an existing usage error that returned 64 still returns 64.
- Each new test fails when the label check, the `error` override or the dry-run guard is removed.

## Task 4: Allow the new git commands with exact shapes, a nested-folder registry and working-folder rules

Depends on: Task 3

In `scripts/worktree_cleanup.py`, extend `Runner._check_git`, `_GIT_READ_SHAPES` and the working-folder checks with these exact shapes and no others; no new shape uses a leading `-C`, and the existing generic `-C <dir>` handling stays unchanged for every existing verb. Read verbs run in the worktree: `git diff --binary --no-ext-diff --no-textconv HEAD` and the same with `--cached` before `HEAD` (the existing `diff` shape allows only `--quiet`), `git diff --name-only -z --no-renames HEAD` and the same with `--cached` before `HEAD`, `git rev-list --count HEAD --not --remotes` and `git rev-list --objects HEAD --not --remotes` (the existing `rev-list` shape allows only `--count`), `git cat-file --batch` (its standard input may hold only object ids, one per line, and the check refuses any other input), `git fetch --prune origin` run in a worktree folder (today `fetch` is allowed only in the evidence clone; this one updates local remote-tracking refs only and never touches a remote), `git apply --check --reverse <patch file>` and the same with `--cached`. Read verbs for a nested repository, run with the nested folder as the working folder of the call and accepted only when that folder is in the nested registry below: `git cat-file --batch-all-objects --batch` (same input rule) and `git rev-list --objects --all --reflog --indexed-objects`. Write verbs: `git bundle create <file> HEAD --not --remotes` where `<file>` must be inside the evidence folder, `git bundle verify <file>` run in the worktree (a bundle depends on commits that exist only there), `git restore --staged --worktree -- <paths>` where every path must be in the list registered with `register_saved` (the same check `_check_xargs` does), with `GIT_LITERAL_PATHSPECS` set for it in `_env_for` like for `git clean`, and the exact rollback shapes of Task 9 `git apply <patch file>`, `git apply --reverse <patch file>`, `git apply --cached <patch file>` and `git apply --reverse --cached <patch file>`, each run in a worktree folder and limited to a patch file inside the evidence folder.

Add a second registry to `Runner`, `register_nested(folders)`, kept apart from `saved_paths`: it holds the real paths of nested folders (folders that hold their own `.git`) and is filled by Task 6 after `check_save_paths` and before any scan, so the nested read shapes work on the `archive` verb as well as on `retire`. `register_saved`, `_check_xargs` and the restore check never read it.

Add tests in `tests/worktree_cleanup/test_runner.py` (each new shape accepted exactly, and every variation with `--force`, `-D`, another ref, an added flag, an output path outside the evidence folder, a restore path outside the saved list, input that is not an object id, or the wrong working folder refused with `RefusedCommand`; the two nested shapes refused when the working folder is not in the nested registry and accepted when it is, with no call to `register_saved`) and keep `tests/worktree_cleanup/test_safety.py` green.

Acceptance criteria:
- `Runner.check_allowed` accepts each new command in its exact shape and raises `RefusedCommand` for any added flag, any other ref, a bundle path outside the evidence folder, a restore path that is not in the registered saved list, input to `cat-file` that is not an object id, and `git fetch --prune origin` or `git bundle verify` run outside a worktree or evidence folder as stated.
- Each of the four `git apply` write shapes is accepted with a patch file inside the evidence folder and refused with a patch file outside it or an added flag.
- The two nested read shapes are accepted only for a working folder registered with `register_nested`, and registering a folder there does not let `git clean` or `git restore` touch a path in it.
- `_env_for` sets `GIT_LITERAL_PATHSPECS` for `git restore` and for `git clean`, and no other new command gets a token.
- No new shape contains `--force`, `-D`, `rm` or a leading `-C`, the existing `-C` tests in `tests/worktree_cleanup/test_runner.py` and `tests/worktree_cleanup/test_git_facts.py` pass unchanged, and the test that scans every allowlist shape for forbidden words passes.
- Each new test fails when its allowlist shape, its registry check or its refusal is removed.

## Phase 3: Rules and saving what exists nowhere else

## Task 5: Let the rules accept a stated reason in place of a merged pull request

Depends on: Task 4

In `scripts/worktree_cleanup.py`, add an optional `reason: str | None = None` field and a `reason_pr: PullRequest | None = None` field to `RuleInputs`, thread `reason` from `_one_worktree` through `assess` (a new keyword) into `RuleInputs`, and do the lookup for `closed-pr<N>` and `landed-pr<N>` inside `assess` (the rules and `decide` stay pure and start no process): fetch pull request N with the existing `gh pr view N` shape of `Runner._check_gh`, require that its head branch equals this worktree's branch, and store it in `reason_pr`; an unreadable lookup is an unread keep like today. When `reason` is set: `_rule2` returns None unless the label contradicts the stored fact (`closed-pr<N>` needs pull request N closed and not merged, `landed-pr<N>` needs it merged); `_rule3` is replaced by a check that the worktree's local-only commit count (read with the Task 4 `rev-list --count HEAD --not --remotes` shape after `git fetch --prune origin`, fail closed when the fetch fails; `_one_worktree` passes `args.apply` into `assess`, and the fetch runs only with `--apply`, while a dry run reads the last fetched refs and prints that it did) is known, and every commit is either on a remote ref or will be bundled by Task 7, so a known count never keeps the worktree; `_rule1` stops keeping "detached HEAD" only for the label `detached` (the folder name then uses the worktree folder name); `_rule5` accepts changed tracked files because Task 7 saves them as patches, and still refuses untracked files outside `.dev` and `.superclaude`, unknown ignored state, a possible secret and a failed save. A rule-3 keep under a reason is a plain keep and is never classed as an unread fact (so it never ends in exit 69): change `decide` so `after_unknown` is not computed when `reason` is set. Rules 4, 6, 7 and 8 are unchanged, so an open issue, a process inside, a nested checkout, the idle floor, a pin or a keep file still keep the worktree. `decide` and `table_row` show the label in the reason column.

Callers and dependents that must keep working: `decide`, `table_row`, `render_json`, `_summarize` and the tests in `tests/worktree_cleanup/test_rules.py` and `tests/worktree_cleanup/test_pipeline.py`. Add tests in `tests/worktree_cleanup/test_rules.py`, and add one new case to `tests/worktree_cleanup/test_pipeline.py` that runs `assess` and `decide` for a worktree with a reason and no pull request.

Acceptance criteria:
- With no `reason`, every existing rule test in `tests/worktree_cleanup/test_rules.py` and `tests/worktree_cleanup/test_pipeline.py` passes unchanged.
- With `reason="abandoned"` and no pull request, `_rule2` returns None; with `reason="landed-pr7"` and pull request 7 closed unmerged, `_rule2` keeps with a reason naming the mismatch; with `closed-pr7` and pull request 7 on another branch, it keeps.
- With `reason="detached"` a detached-HEAD worktree is not kept by rule 1; with any other reason it still is.
- With a reason, an open linked issue, a process inside, a nested checkout, a pin, an idle time under the floor and an untracked file outside `.dev` each still keep the worktree, and none of them is reported as an unread fact unless a lookup really failed.
- A dry run with a reason runs no `git fetch` and says it read the last fetched refs; a run with `--apply` fetches first and a failed fetch keeps the worktree as a failed lookup.
- Each new test fails when the reason branch of its rule is removed.

## Task 6: Save symlinks as symlinks and nested git folders as .git-embedded without following links or leaking secrets

Depends on: Task 4

In `scripts/worktree_cleanup.py`, change `check_save_paths` so a symlink inside the worktree is accepted (the link itself is stored and never followed, so a target outside the worktree, a dangling link or a FIFO is never opened), and a path that is a directory holding its own `.git` is accepted and listed file by file. Introduce one helper `digest_of(path)` that returns the SHA-256 of the link target text for a symlink and of the bytes for a file, and use it in place of `_sha256` and `_safe_sha` wherever a saved path is hashed (`archive_worktree`, `remove_worktree` step 3). Change `first_secret` and `file_has_secret` so a symlink is scanned by its link text only, never by opening it, and a path that is a directory (a submodule pointer, a nested folder) is skipped for raw bytes without raising (its name is still checked with `SECRET_NAME_RE`). Change `_write_archive` so `tarfile.add` stores a symlink as a symlink, change `archive_members` so it also yields symlink members (digest of the link text), and change the copy loop of `archive_worktree` so an untracked symlink is copied with `os.symlink` instead of `shutil.copy2`.

When a saved path lies under a nested folder that holds a `.git` entry, store that entry under the name `.git-embedded` in the saved copy so git keeps its files (the evidence repo cannot hold a nested `.git`) and record the original path in `saved-paths.txt`. Before anything is written, after `check_save_paths`: call `Runner.register_nested` with the nested folders (Task 4), then scan the nested repository in the original nested folder by the one scanning rule: read every object of its object store, reachable or not, with `git cat-file --batch-all-objects --batch` run with the nested folder as the working folder, and scan each object's raw bytes with `SECRET_CONTENT_RES`; list its path names with `git rev-list --objects --all --reflog --indexed-objects` run the same way and check each with `SECRET_NAME_RE`; and run `first_secret` on every file under the nested `.git` except `objects/` (config, hooks, logs, packed refs), so a credential in a remote URL in `config` refuses the save. This covers other branches, the stash, the reflog, unreachable objects and staged blobs, because all of them are objects in the store. Any hit refuses the save with the file or path name only.

Dependents that must keep working: `archive_worktree`, `archive_members`, `_write_archive`, `_folder_digests`, `_count_files`, `_verify_folder`, `remove_worktree` (digest re-check) and `tests/worktree_cleanup/test_archive.py::test_only_plain_regular_files_are_saved` (this test changes: a symlink is now saved, a device or socket is still refused). Add tests in `tests/worktree_cleanup/test_archive.py` and `tests/worktree_cleanup/test_removal.py`.

Acceptance criteria:
- A symlink under `.dev/` (to a file, to a path outside the worktree and a dangling one) is saved as a symlink, appears in `saved-paths.txt` and in the `files=` count, and `_verify_folder` reports it verified; no test opens the link target.
- A nested folder holding its own `.git` is saved by `archive <w> --as abandoned --apply` (the archive verb, with no earlier `register_saved`) with that entry stored as `.git-embedded`, and the saved folder commits and verifies on the evidence remote without git treating it as a submodule.
- A nested repository whose `config` holds a remote URL with a credential is refused with the file name only.
- A nested repository is refused, with the name only, when a token-shaped string sits only on a branch that is not checked out, only in its stash made with plain `git stash`, only in an unreachable blob, only in a blob staged in its index, or only in a deleted file of an old commit.
- A nested repository whose history holds a secret-named file (for example `.env`) is refused by name.
- A changed path that is a directory (a submodule pointer) does not make `first_secret` raise.
- A symlink whose target text changes after the save makes the removal re-check report "changed since the terminals were closed".
- A socket or device file under `.dev/` is still refused with an "is not a regular file" style reason.
- Each new test fails when its rule is removed.

## Task 7: Save tracked edits as verified patches and local-only commits as a scanned, verified bundle

Depends on: Task 5, Task 6

In `scripts/worktree_cleanup.py`, add a function `save_unshared_work(runner, facts, partial)` that runs inside `archive_worktree` for a reason run. Add a bytes-returning way to run an allowlisted command (a `binary` option on `Runner.run`, or a `Result.stdout_bytes` field) so a patch is never decoded as text. It works in two phases, and phase 1 writes nothing.

Phase 1, read and scan, before the first write into the partial folder:
- Run `git fetch --prune origin` in the worktree (only on a run with `--apply`, which is the only run that reaches this function) and refuse (`saved copy failed: remote refs could not be refreshed`) when it fails.
- Read the working-tree patch (`git diff --binary --no-ext-diff --no-textconv HEAD`) and the staged patch (the same with `--cached` before `HEAD`) as raw bytes, and the changed-path list as the union of `git diff --name-only -z --no-renames HEAD` and `git diff --name-only -z --no-renames --cached HEAD`, so old and new paths of renames, deleted paths and staged-only paths are all in it.
- Scan only the added lines of each patch (lines starting with `+` but not `+++`) with `SECRET_CONTENT_RES`, so an edit next to an existing token-shaped fixture is not refused for text it did not add; a hit refuses with `saved copy failed: possible secret in <patch name>`.
- Check every path of the union with `SECRET_NAME_RE` (deleted and renamed-away paths included), and run `first_secret` on each path of the union that still exists as a regular file or a symlink (a directory is skipped for raw bytes, Task 6); a hit refuses with the path only.
- Verify each non-empty patch with `git apply --check --reverse` (and `--cached` for the staged one), which proves it matches the live edits. An empty patch (no tracked edit, or no staged change) is an explicit outcome: record `none` for it, write no file for it and skip `git apply --check` for it.
- When `git rev-list --count HEAD --not --remotes` is above zero, list the objects the bundle will carry with `git rev-list --objects HEAD --not --remotes`, read their raw content with `git cat-file --batch` (the object ids on standard input), scan each object's raw bytes with `SECRET_CONTENT_RES` and each listed path name with `SECRET_NAME_RE`, and refuse on a hit with the path or object name only (this covers binary files, merge commits and deleted files, which `git log -p` does not print); refuse above a stated output size cap with a clear reason.

Phase 2, write, only when phase 1 passed: write `tracked-changes.patch` and `tracked-changes-staged.patch` (each only when non-empty) as raw bytes written by the script (never shell redirection), then `tracked-paths.txt` (the union list), then `local-commits.bundle` with `git bundle create` verified with `git bundle verify`. Split each of the patch and bundle files into numbered parts at `ARCHIVE_PART_BYTES` like the archive (a test lowers the constant) so GitHub's file limit is never hit. Return the SHA-256 of each file and the union path list for Task 9.

Dependents that must keep working: `archive_worktree`, `first_secret`, `file_has_secret`, `_write_archive`, `_PartWriter` and the tests in `tests/worktree_cleanup/test_archive.py`. Add tests in `tests/worktree_cleanup/test_archive.py` using real temporary repositories (a test that needs a branch removed sets an upstream on it).

Acceptance criteria:
- A worktree with one tracked edit, one staged-only change and one commit on no remote gets `tracked-changes.patch` and `tracked-changes-staged.patch` whose bytes equal the raw git output, and a `local-commits.bundle` that `git bundle verify` accepts; a non-UTF-8 text file with an edit round-trips byte for byte through the patch.
- A worktree with only local-only commits gets no patch file and `none` for both patches; a worktree with only unstaged edits gets no staged patch file and `none` for it; a worktree with only a staged change whose working file equals `HEAD` gets a staged patch and `none` for the working-tree patch; the save passes in all three cases.
- A tracked edit and, separately, a staged-only change whose added line holds a token-shaped string are each refused before anything is written into the partial folder, in a worktree with no local-only commit, and the value is never printed.
- A tracked edit that changes only a line next to an existing token-shaped fixture is not refused.
- An edited tracked `.env` with no local commit, a staged-only change to a tracked `.env` whose working file equals `HEAD`, a deleted tracked `.env`, and a token inside a tracked binary file are each refused before anything is written into the partial folder, with the name only.
- A token inside a binary file committed locally and unchanged since, a token typed into the conflict resolution of a local-only merge commit, and a secret-named file added in a local-only commit are each refused before anything is written into the partial folder, with the name only.
- A refusal at any step of phase 1 leaves the partial folder with no file in it (the test lists the folder).
- A repository with `diff.external` and a textconv filter configured still gets a patch that `git apply --check --reverse` accepts.
- A commit on a branch whose remote-tracking ref is stale (deleted on the remote, ref still local) is bundled after the fetch and refused when the fetch fails.
- With `ARCHIVE_PART_BYTES` lowered, a large bundle is saved in parts that join back.
- Each new test fails when its step is removed.

## Task 8: Let archive_worktree save under a stated reason with no merged pull request

Depends on: Task 7

In `scripts/worktree_cleanup.py`, change `archive_worktree` to take an optional `reason` and make `pr` optional when a reason is set. The first guard (`pr is None or pr.state != "MERGED"` returns "no merged pull request") stays when `reason` is None and is skipped when a reason is given. With a reason: the early return "nothing to save" (no untracked or ignored `.dev` or `.superclaude` file) is skipped so `save_unshared_work` of Task 7 always runs; the early return that reuses an earlier saved folder is taken only when that folder also holds the current patch and bundle digests (extend `_folder_digests` to count them); `folder_name` builds `<repo>/<owner>/<YYYY-MM-DD>_<label>_<branch-words>` where the date is the last commit date of the worktree, the owner part is the worktree's `origin` owner (`facts.origin.owner`) and the branch words come from the worktree's branch, or from the worktree folder name for the label `detached` (for example `2026-10-28_abandoned_fix-ccsession-typed-input`); `_manifest` takes the reason and writes `- reason: <label>`, a line per patch with `none` for an empty one, and leaves out the pull request lines when there is no pull request; the evidence commit message is built without `pr.merged_at` and `pr.number` and keeps the `ARCHIVE_SUBJECT_PREFIX` subject prefix that `_publish_pending_commits` checks for. The existing secret check, evidence clone sync, push, `_verify_folder` and the three-folder limit apply unchanged. `ArchiveResult` carries the patch digests, the bundle digest and the union path list for Task 9.

In `_one_worktree`, the `archive` branch passes `reason` to `archive_worktree` only when `--apply` is given; without `--apply` it stays the dry run of Task 3. Under a reason, before the lock, that branch also keeps the `ProcScan` it passes to `assess` and applies the same process test as `_rule6`: it refuses with "in use: process <pid> (<command>)" when `processes_inside` is non-empty and the worktree has no live Orca terminal, or when the scan failed (`archive` closes no terminal, so an open terminal tolerates a process inside exactly as in rule 6); it does not apply rule 6's nested-checkout keep.

Dependents that must keep working: `folder_name` (tests `test_the_branch_prefix_is_dropped_only_when_it_is_the_author`, `test_a_pull_request_without_an_author_or_merge_date_is_refused`), `_manifest`, `_publish_pending_commits`, `_one_worktree` (the archive branch) and `remove_worktree`. Add tests in `tests/worktree_cleanup/test_archive.py` and `tests/worktree_cleanup/test_verbs.py`.

Acceptance criteria:
- `archive_worktree(..., reason="abandoned")` with `pr=None` saves, pushes to the local bare evidence remote used by the test fixtures and returns a `VERIFIED <folder> files=<n>` line; the folder name contains `abandoned` and `MANIFEST.md` contains `reason: abandoned` and no pull request line.
- A worktree with only tracked edits and local commits (no `.dev` or `.superclaude` file) still gets its patch and bundle saved.
- A second run for a worktree whose earlier saved folder holds the files but not the current patch writes a new `-r2` folder with the patch and bundle.
- With `reason=None` and no merged pull request the result is still `saved copy failed: no merged pull request`.
- The saved patch read back from the evidence remote equals the live edits byte for byte (compared in the test with the raw `git diff` output), and a later run does not treat the commit made by this one as foreign.
- `archive <w> --as abandoned --apply`, run through `main`, exits 0, prints the `VERIFIED` line and leaves the folder on the evidence remote.
- `archive <w> --as abandoned --apply` with a process whose working folder is inside the worktree (fake proc root) and no live Orca terminal exits non-zero and saves nothing; with a live Orca terminal it saves; a nested checkout alone does not stop it.
- Each new test fails when the reason branch is removed.

## Phase 4: Remove under a reason

## Task 9: Wire the reason through retire and remove the worktree without --force

Depends on: Task 8

In `scripts/worktree_cleanup.py`, change `_one_worktree` and `_apply_removal` so `retire --as <label> --apply` passes `reason` to `assess` and `remove_worktree`, and `_apply_removal` no longer returns "no merged pull request to remove it under" when a reason is set. In `remove_worktree`, with a reason: step 1 always runs the save through `archive_worktree(reason=...)` (the `if _has_dev_files` guard is skipped); step 3 replaces the `commits_after_pr` comparison with a re-read of `HEAD`, the changed-path union list and the local-only commit count (a new or moved commit, or a path changed since the save, is "changed since the terminals were closed"); after step 3 passes and before step 4, add a restore step: register the paths of the saved `tracked-paths.txt` (the union list) with `runner.register_saved`, and only when the live raw `git diff --binary --no-ext-diff --no-textconv HEAD` and `--cached` bytes still equal the verified saved copy read back from the evidence repo, run the allowlisted `git restore --staged --worktree -- <paths>` (old and new paths of renames included). Skip this step and the re-apply below only when both saved patches are empty (no tracked edit and no staged change), not merely when the working-tree path list is empty; a mismatch is a `kept` result and removes nothing. Steps 4 to 7 (`git clean` of the saved untracked list, `orca worktree rm` or `git worktree remove` without `--force`, `git branch -d` only, read-back) are unchanged. If the removal in step 5 is refused after the restore, re-apply the saved patches with the allowlisted `git apply` (the staged one with `--cached`), then end `failed` with the saved patch path printed, because the saved patch would otherwise be the only copy. `prune` keeps calling the merged-only path and never takes a reason.

Dependents that must keep working: `_run_verb` (the `prune` loop), `_summarize`, `RemovalResult`, `table_row`, and the tests in `tests/worktree_cleanup/test_removal.py` and `tests/worktree_cleanup/test_pipeline.py`. Add tests in `tests/worktree_cleanup/test_removal.py` and `tests/worktree_cleanup/test_verbs.py`, including a test that scans the whole command log of a full reason run and asserts it holds no `--force`, no `-D`, no `rm` program, no push outside the evidence clone and no remote branch delete (using `forbidden()` from `tests/worktree_cleanup/test_safety.py`).

Acceptance criteria:
- `retire <w> --as abandoned` without `--apply` prints the table and "dry run: nothing was removed" and runs no write command and no `git fetch`.
- `retire <w> --as abandoned --apply` on a worktree with a tracked edit, a staged-only change, a renamed file, a local-only commit and an ignored `.superclaude` note ends with status `removed`, the saved folder on the evidence remote holds both patches, the bundle and the note, the worktree is gone and the branch is kept as "not fully merged" (`git branch -d` refuses it) while the bundle holds the local-only commit.
- The same run on a worktree with no local-only commit whose branch has an upstream also removes the branch.
- `retire <w> --as abandoned --apply` on a clean worktree whose only change is a local-only commit ends `removed`, runs no restore, and the Orca terminals are not left closed by a failed restore.
- `retire <w> --as abandoned --apply` on a worktree whose only tracked change is staged while its working file equals `HEAD` runs the restore, leaves the index clean and ends `removed`.
- `retire <w> --as abandoned --apply` on a worktree with only tracked edits and local commits (no `.dev` or `.superclaude` file) also ends `removed` with the patch and bundle saved.
- If the live edits differ from the saved copy at the restore step, the result is `kept` and the worktree is untouched; if the removal is refused after the restore, the edits are re-applied from the saved patches and the result is `failed` with the patch path.
- An open linked issue, a process inside the worktree, a nested checkout and a possible secret each end the run with nothing removed and a reason that names the cause.
- `prune --apply` still removes only worktrees with a merged pull request and never takes a reason.
- Each new test fails when its guard is removed.

## Phase 5: Document the flag and hand over the side tool

## Task 10: Document --as in the command file and the user guide

Depends on: Task 3

Edit `src/superclaude/commands/worktrees.md`: add `--as <label>` to the `argument-hint` and the Usage block for `archive` and `retire` only; add an Options row listing the six labels, saying the reason is typed by a person, that `archive --as` is a dry run until `--apply`, what is refused, and that a worktree holding a nested checkout is saved by `archive --as` but still kept by `retire --as`; in the frontmatter `description` and the opening paragraph say a worktree with no merged pull request can be saved and removed with a stated reason; in Boundaries add under Will Not: "Let the coordinator or a worker pass `--as`; the coordinator route stays exactly `archive <worktree>` then `retire <worktree> --apply`". Keep the existing sentences that `tests/commands/test_worktrees_command.py` pins (the STOP sentence, `RUN_LINE`, the `--apply` boundary sentences and the coordinator yes sentences). Edit `docs/user-guide/commands.md` (the `/sc:worktrees` section and its table row) to match. Then run `make sync-dev` and `make verify-sync`.

Add tests in `tests/commands/test_worktrees_command.py`: the command file names `--as` with the six labels, says `--as` is typed by the person and is not on `prune`, and the existing coordinator tests stay unchanged and green.

Acceptance criteria:
- `src/superclaude/commands/worktrees.md` shows `--as` in the argument hint, Usage, Options and Boundaries, with no em or en dash, and `make verify-sync` passes.
- `tests/commands/test_worktrees_command.py` passes, including the unchanged coordinator tests, and a new test fails when the person-only sentence is removed.
- `docs/user-guide/commands.md` lists `--as` for `archive` and `retire` and still says only `archive` writes without `--apply`, except `archive --as` which is a dry run without it.

## Task 11: Prepare the run-evidence handover for the side tool

Depends on: Task 9

The side tool lives in the separate repository `IronbellyOrg/run-evidence` (`tools/archive-workspace.sh` and `README.md`) and cannot be changed in this pull request; that is a scope choice for the owner to confirm, and the follow-up is an owner decision. Write the two replacement texts under `./artifacts/run-evidence-handover/` (package-relative, inside this task package): `archive-workspace.sh` as a short script that only prints that `/sc:worktrees archive <worktree> --as <label> --apply` and `/sc:worktrees retire <worktree> --as <label> --apply` replaced it and exits non-zero, and `README-paragraph.md` with the paragraph for the evidence repo's `README.md` saying the script `scripts/worktree_cleanup.py` of IronClaude owns the save. Record in the pull request body that applying these two files to `run-evidence` is the follow-up after merge, that the owner decides when, and that the 13 saved folders there stay untouched.

Add one test in `tests/commands/test_worktrees_command.py` that reads the handover script from its package path when it exists and asserts that it prints the `archive <worktree> --as <label> --apply` form, exits non-zero and contains no `rm` program, `git push` or `git branch -D`.

Acceptance criteria:
- `./artifacts/run-evidence-handover/archive-workspace.sh` and `./artifacts/run-evidence-handover/README-paragraph.md` exist inside this package, contain no em or en dash and name `/sc:worktrees` with `--as`.
- The handover script prints the `archive <worktree> --as <label> --apply` form, not the form without `--apply`.
- The handover script contains no `rm` program, `git push` or `git branch -D` and does nothing but print and exit non-zero, and the new test fails when it prints the form without `--apply`.
- No file in `IronbellyOrg/run-evidence` is edited by this plan.
