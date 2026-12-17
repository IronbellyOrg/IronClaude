---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-092429
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Let /sc:worktrees save and remove worktrees with no merged pull request, and stop three false keeps

Source: ./source.md
Goal: `scripts/worktree_cleanup.py` saves and removes a finished or abandoned worktree that has no merged pull request when a person states the reason with `--as <label>` on `archive` and `retire` (with `--apply`), refuses whenever something would be lost, saves ignored `.superclaude/` files with `.dev/`, no longer keeps a worktree for the uv cache, the generated `.superclaude/.gitignore` or an unreadable process entry outside it, and the command file documents the new flag.

## Constraints

- Open decision 1 of the source (who may pass `--as`) is unanswered. This plan builds option (a): `--as` is typed by a person only. The coordinator route (exactly `archive <worktree>` then `retire <worktree> --apply`, "never any other flag") stays unchanged, so `src/superclaude/core/WORKER-CONTRACT.md` and `docs/designs/issue-closeout-coordinator-route.md` are not edited. Option (b) would be a separate change under issue 771.
- `--as` exists on `archive` and `retire` only. `prune` and `list` never take a reason.
- The 7-day idle rule (`_rule7`), the open-issue rule (`_rule4`), IronFlow worktrees, the evidence repo's folder layout, remote branch deletion and the daily automation definition stay as they are.
- No command the script runs may contain `--force`, `git branch -D`, `rm`, a push to a source repo or a remote branch delete; every new command goes through the `Runner.check_allowed` allowlist with an exact shape. No output may name an agent or a model.
- No em dash or en dash in any new or edited file.
- Edit installed primitives under `src/superclaude/` and run `make sync-dev`; never stage anything under `.claude/`.
- Every new rule gets a test that fails when the rule is removed. Tests go in `tests/worktree_cleanup/` next to the existing files and follow their `wc` and `case` fixtures from `tests/worktree_cleanup/conftest.py`.

## Phase 1: Stop three false keeps

## Task 1: Save ignored .superclaude files and stop counting the uv cache and .superclaude/.gitignore as local state

In `scripts/worktree_cleanup.py`, change `classify_status` so an ignored (`!!`) or untracked (`??`) path whose first segment is `.superclaude` is filed exactly like a `.dev` path (the `under_dev` test becomes "first segment is `.dev` or `.superclaude`"), so `archive_worktree` saves it and `_has_dev_files`, `saved_copy_cell` and `_rule5` already treat it as saved state. Before that test, file the exact path `.superclaude/.gitignore` under `ignored_generated`, and add the pair `(".cache", "uv")` to `BUILD_OUTPUT_PATHS` so `_is_generated_copy` files `relative-home/.cache/uv/...` under `ignored_generated`. Keep the `LocalState` field names (they now also hold `.superclaude` paths; say so in the class docstring) so `archive_worktree`, `_has_dev_files` and `table_row` need no edit.

Add tests in `tests/worktree_cleanup/test_facts.py` (the `classify_status` cases near `test_classify_status_edge_cases`), `tests/worktree_cleanup/test_rules.py` (rule 5) and `tests/worktree_cleanup/test_archive.py` (save and verify).

Acceptance criteria:
- `classify_status` puts `.superclaude/memory/reflect/note.md` (ignored) in `ignored_dev`, puts `.superclaude/.gitignore` and `relative-home/.cache/uv/x` in `ignored_generated`, and puts a generic unknown ignored file in `ignored_unknown` as before.
- `_rule5` no longer returns "ignored local state" for a worktree whose only ignored files are the uv cache and `.superclaude/.gitignore`, and still returns it for any other unknown ignored file.
- `archive_worktree` saves an ignored `.superclaude/memory/reflect/*.md` file into the archive and lists it in `saved-paths.txt`, and `remove_worktree` clears it only after the save is verified.
- Existing callers still pass: `assess`, `table_row`, `saved_copy_cell` and the tests in `test_facts.py`, `test_rules.py`, `test_archive.py` and `test_removal.py`.
- Each new test fails when its rule is removed from `classify_status`.

## Task 2: Ignore an unreadable process entry that is not inside the worktree

In `scripts/worktree_cleanup.py`, change `scan_processes` so a `PermissionError` on `<proc>/<pid>/cwd` for the user's own pid no longer returns `ProcScan(False, ...)`. Record the entry in a new `ProcScan.unreadable` tuple of `(pid, command)` and read the command name from `comm` as for readable entries. Change `processes_inside` so an unreadable entry counts as inside only when its readable `<proc>/<pid>/cmdline` names the worktree's real path; otherwise it is ignored with a note in `ProcScan.notes`. Add a `# shortcut: an unreadable entry is judged by its command line only, upgrade when a stronger readable fact is found` comment at that test. A failure to list `/proc` or any other `OSError` still returns `ProcScan(False, ...)`.

Callers that must keep working: `_rule6` (the "in use" reason and the "process scan failed" reason), `remove_worktree` step 3 (the second scan and `processes_inside`), `_one_worktree` and `_assess_all` (they pass `scan_processes(proc_root)` to `assess`). Add tests in `tests/worktree_cleanup/test_facts.py` beside `test_scan_ignores_a_vanished_entry_and_another_users_entry`, and one case in `tests/worktree_cleanup/test_removal.py` for the second scan.

Acceptance criteria:
- A fake proc tree with one own-user entry whose `cwd` raises `PermissionError` and whose `cmdline` does not name the worktree gives `ProcScan.ok` true and no keep from `_rule6`.
- The same entry with a `cmdline` that names the worktree path keeps the worktree with "in use: process <pid> (<command>)".
- A failure to list the proc folder, and any non-permission `OSError`, still gives `ok` false and the "process scan failed" keep.
- `remove_worktree` treats the unreadable-outside entry the same way in its second scan and does not stop on it.
- Each new test fails when the unreadable-entry branch is removed.

## Phase 2: A stated reason replaces the merged pull request

## Task 3: Add --as to archive and retire and validate the label

Depends on: Task 1

In `parse_args` of `scripts/worktree_cleanup.py`, add `--as` (dest `reason`) to the `archive` and `retire` sub-parsers only, not to `list` or `prune`; the shared loop that adds `--apply` and `--out` stays unchanged. Add a function `parse_reason(text)` that accepts exactly `oneoff`, `abandoned`, `cancelled`, `detached`, `closed-pr<N>` and `landed-pr<N>` (N is one or more ASCII digits) and returns the label, else raises a usage error that exits 64 (`EXIT_USAGE`). Replace the stale "Not built: the patch-and-bundle save" text in the `archive` sub-parser description and in the module docstring header (the `archive` description near the top of the file) with the new behavior.

Without `--as` nothing changes: archive and retire still need the merged pull request. With `--as` on `archive` and no `--apply`, `_one_worktree` prints the table and the planned saved folder and writes nothing (a dry run, unlike plain `archive`).

Add tests in `tests/worktree_cleanup/test_verbs.py`.

Acceptance criteria:
- `archive <w> --as abandoned` and `retire <w> --as closed-pr12 --apply` parse; `prune --as abandoned` and `list --as abandoned` exit 64 with the argparse usage message; `--as nonsense` and `--as closed-pr` exit 64.
- `archive <w> --as abandoned` without `--apply` runs no save command (the command log of the `Runner` holds no `git add`, `git commit` or `git push` in the evidence clone) and prints that it was a dry run.
- Without `--as`, the existing archive and retire tests in `tests/worktree_cleanup/test_verbs.py` pass unchanged.
- Each new test fails when the label check or the dry-run guard is removed.

## Task 4: Let the rules accept a stated reason in place of a merged pull request

Depends on: Task 3

In `scripts/worktree_cleanup.py`, add an optional `reason: str | None = None` field to `RuleInputs` and thread it from `_one_worktree` through `assess` (a new keyword) into `RuleInputs`. When `reason` is set: `_rule2` returns None unless the label contradicts a GitHub fact (`closed-pr<N>` needs pull request N to exist and be closed and not merged, `landed-pr<N>` needs it merged; both look it up with the existing `find_pull_request` or `gh pr view` shape in `Runner._check_gh`, and an unreadable lookup is an unread keep like today); `_rule3` is replaced by a check that every commit of the worktree is on a remote branch or will be bundled (decided in Task 5, so here it only reads the count of commits reachable from `HEAD` and from no remote); `_rule5` accepts changed tracked files because Task 5 saves them as a patch, and still refuses untracked files outside `.dev`, unknown ignored state, a possible secret and a failed save. Rules 1, 4, 6, 7 and 8 are unchanged, so an open issue, a process inside, the idle floor, a pin or a keep file still keep the worktree. `decide` and `table_row` show the label in the reason column.

Callers and dependents that must keep working: `decide`, `table_row`, `render_json`, `_summarize` and the tests in `tests/worktree_cleanup/test_rules.py` (12 hits) and `test_pipeline.py`. Add tests in `tests/worktree_cleanup/test_rules.py`.

Acceptance criteria:
- With no `reason`, every existing rule test in `tests/worktree_cleanup/test_rules.py` passes unchanged.
- With `reason="abandoned"` and no pull request, `_rule2` returns None; with `reason="landed-pr7"` and pull request 7 closed unmerged, `_rule2` keeps with a reason naming the mismatch.
- With a reason, an open linked issue, a process inside, a pin, an idle time under the floor and an untracked file outside `.dev` each still keep the worktree.
- Each new test fails when the reason branch of its rule is removed.

## Phase 3: Save what exists nowhere else

## Task 5: Save tracked edits as a patch and local-only commits as a bundle, with allowlisted commands

Depends on: Task 4

In `scripts/worktree_cleanup.py`, extend the allowlist in `Runner._check_git` and `_GIT_READ_SHAPES` with these exact shapes and no others: `git diff --binary HEAD` (read, stdout is the patch; the existing `diff` shape allows only `--quiet`), `git rev-list --count HEAD --not --remotes` (the existing `rev-list` shape allows only `--count` and plain arguments), `git bundle create <file> HEAD --not --remotes` (the file must be inside the evidence clone's partial folder), `git bundle verify <file>`, and `git restore --staged --worktree -- <paths>` limited to paths in the registered saved list like `_check_xargs` does with `saved_paths`. Add a function `save_unshared_work(runner, facts, partial)` that writes `tracked-changes.patch` (from `git diff --binary HEAD` in the worktree, written by the script, never by shell redirection) and, when the rev-list count is above zero, `local-commits.bundle`; it returns the patch's SHA-256, the list of tracked changed paths and the bundle name. It refuses (a `saved copy failed` reason) when a changed tracked path or a patch line looks like a secret (reuse `first_secret` and `SECRET_NAME_RE`) or when the bundle does not verify.

The restore step is used by Task 8; here only the allowlist and `save_unshared_work` are built. Add tests in `tests/worktree_cleanup/test_runner.py` (each new shape accepted exactly, every variation with `--force`, `-D`, another ref or a path outside the saved list refused) and in `tests/worktree_cleanup/test_archive.py` (patch and bundle written and verified).

Acceptance criteria:
- `Runner.check_allowed` accepts each of the four new commands in its exact shape and raises `RefusedCommand` for any added flag, any other ref, a bundle path outside the evidence clone and a restore path that is not in the registered saved list.
- A worktree with one tracked edit and one commit on no remote gets a `tracked-changes.patch` whose bytes equal `git diff --binary HEAD` and a `local-commits.bundle` that `git bundle verify` accepts.
- A worktree with edits whose patch holds a token-shaped string is refused with `saved copy failed: possible secret in <file>` and the value is never printed.
- No test in the suite pushes to a network remote or runs `--force`, `git branch -D` or `rm` (`tests/worktree_cleanup/test_safety.py` still passes).
- Each new test fails when its allowlist shape or its refusal is removed.

## Task 6: Save symlinks as symlinks and nested git folders as .git-embedded

Depends on: Task 1

In `scripts/worktree_cleanup.py`, change `check_save_paths` so a symlink inside the worktree is accepted (the link itself is stored and never followed, so a target outside the worktree is not read), and a path that is a directory holding its own `.git` is accepted and listed file by file. Change `_write_archive` so `tarfile.add` stores a symlink as a symlink, change `archive_members` so it also yields symlink members (their digest is the SHA-256 of the link target text), and change the copy loop of `archive_worktree` so an untracked symlink is copied with `os.symlink` instead of `shutil.copy2`. When a saved path lies under a nested folder that holds a `.git` entry, store that entry under the name `.git-embedded` in the saved copy so git keeps its files (the evidence repo cannot hold a nested `.git`), and record the original path in `saved-paths.txt`. The digest bookkeeping (`digests_now`, `_sha256`, `_safe_sha`) must use one helper that hashes the link target for a symlink and the bytes for a file, so `remove_worktree` step 3 and the `git clean` list still match.

Dependents that must keep working: `archive_worktree`, `archive_members`, `_write_archive`, `_folder_digests`, `_count_files`, `_verify_folder`, `remove_worktree` (digest re-check) and `tests/worktree_cleanup/test_archive.py::test_only_plain_regular_files_are_saved` (this test changes: a symlink is now saved, a device or socket is still refused). Add tests in `tests/worktree_cleanup/test_archive.py` and `tests/worktree_cleanup/test_removal.py`.

Acceptance criteria:
- A symlink under `.dev/` is saved as a symlink, appears in `saved-paths.txt` and in the `files=` count, and `_verify_folder` reports it verified.
- A nested folder holding its own `.git` is saved with that entry stored as `.git-embedded` and the saved folder commits and verifies on the evidence remote without git treating it as a submodule.
- A symlink whose target text changes after the save makes the removal re-check report "changed since the terminals were closed".
- A socket or device file under `.dev/` is still refused with "is not a regular file" style text.
- Each new test fails when its rule is removed.

## Task 7: Let archive_worktree save under a stated reason with no merged pull request

Depends on: Task 5, Task 6

In `scripts/worktree_cleanup.py`, change `archive_worktree` to take an optional `reason` and make `pr` optional when a reason is set. The first guard (`pr is None or pr.state != "MERGED"` returns "no merged pull request") stays when `reason` is None and is skipped when a reason is given. With a reason, `folder_name` builds `<repo>/<author-or-owner>/<YYYY-MM-DD>_<label>_<branch-words>` (for example `2026-10-28_abandoned_fix-ccsession-typed-input`; the date is the last commit date of the worktree, the author part follows the existing convention in `folder_name`), `_manifest` takes the reason and writes `- reason: <label>` and the commit and pull request lines that apply (no pull request line when there is none), and the save includes the output of `save_unshared_work` (`tracked-changes.patch`, `local-commits.bundle`) with their SHA-256 in the manifest checksums. The existing secret check, evidence clone sync, push, `_verify_folder` and the three-folder limit apply unchanged. The new `ArchiveResult` carries the patch digest and the tracked paths for Task 8.

Dependents that must keep working: `folder_name` (tests `test_the_branch_prefix_is_dropped_only_when_it_is_the_author`, `test_a_pull_request_without_an_author_or_merge_date_is_refused`), `_manifest`, `_one_worktree` (the archive branch) and `remove_worktree`. Add tests in `tests/worktree_cleanup/test_archive.py`.

Acceptance criteria:
- `archive_worktree(..., reason="abandoned")` with `pr=None` saves, pushes to the local bare evidence remote used by the test fixtures and returns a `VERIFIED <folder> files=<n>` line; the folder name contains `abandoned` and `MANIFEST.md` contains `reason: abandoned`.
- With `reason=None` and no merged pull request the result is still `saved copy failed: no merged pull request`.
- A worktree with a commit on no remote and no bundle saved (the bundle step failing) is refused and nothing is pushed.
- The saved patch on the evidence remote equals the live edits byte for byte (compared in the test with `git diff --binary HEAD`).
- Each new test fails when the reason branch is removed.

## Phase 4: Remove under a reason

## Task 8: Wire the reason through retire and remove the worktree without --force

Depends on: Task 7

In `scripts/worktree_cleanup.py`, change `_one_worktree` and `_apply_removal` so `retire --as <label> --apply` passes `reason` to `assess` and `remove_worktree`, and `_apply_removal` no longer returns "no merged pull request to remove it under" when a reason is set. In `remove_worktree`, with a reason: step 1 saves through `archive_worktree(reason=...)`; step 3 replaces the `commits_after_pr` comparison with a re-read of `HEAD` and of the local-only commit count (a new or moved commit since the save is "changed since the terminals were closed"); after step 3 passes and before step 4, add a restore step that discards the tracked edits with the allowlisted `git restore --staged --worktree -- <paths>` only when the live `git diff --binary HEAD` bytes still equal the saved patch digest; a mismatch is a `kept` result and removes nothing. Steps 4 to 7 (`git clean` of the saved untracked list, `orca worktree rm` or `git worktree remove` without `--force`, `git branch -d` only, read-back) are unchanged. `prune` keeps calling the merged-only path.

Dependents that must keep working: `_run_verb` (the `prune` loop), `_summarize`, `RemovalResult`, `table_row` and `tests/worktree_cleanup/test_removal.py` and `tests/worktree_cleanup/test_pipeline.py`. Add tests in `tests/worktree_cleanup/test_removal.py` and `tests/worktree_cleanup/test_verbs.py`, including a test that scans the whole command log of a full reason run and asserts it holds no `--force`, no `-D`, no `rm`, no push outside the evidence clone and no remote branch delete.

Acceptance criteria:
- `retire <w> --as abandoned` without `--apply` prints the table and "dry run: nothing was removed" and runs no write command.
- `retire <w> --as abandoned --apply` on a worktree with a tracked edit, a local-only commit and an ignored `.superclaude` note ends with status `removed`, the saved folder on the evidence remote holds the patch, the bundle and the note, and the worktree is gone.
- If the live edits differ from the saved patch at the restore step, the result is `kept` and the worktree is untouched.
- An open linked issue, a process inside the worktree and a possible secret each end the run with nothing removed and a reason that names the cause.
- `prune --apply` still removes only worktrees with a merged pull request and never takes a reason.
- Each new test fails when its guard is removed.

## Phase 5: Document the flag and hand over the side tool

## Task 9: Document --as in the command file and the user guide

Depends on: Task 3

Edit `src/superclaude/commands/worktrees.md`: add `--as <label>` to the `argument-hint` and the Usage block for `archive` and `retire` only; add an Options row listing the six labels, saying the reason is typed by a person, that `archive --as` is a dry run until `--apply`, and what is refused; in the frontmatter `description` and the opening paragraph say a worktree with no merged pull request can be saved and removed with a stated reason; in Boundaries add under Will Not: "Let the coordinator or a worker pass `--as`; the coordinator route stays exactly `archive <worktree>` then `retire <worktree> --apply`". Keep the existing sentences that `tests/commands/test_worktrees_command.py` pins (the STOP sentence, `RUN_LINE`, the `--apply` boundary sentences and the coordinator yes sentences). Edit `docs/user-guide/commands.md` (the `/sc:worktrees` section and its table row) to match. Then run `make sync-dev` and `make verify-sync`.

Add tests in `tests/commands/test_worktrees_command.py`: the command file names `--as` with the six labels, says `--as` is typed by the person and is not on `prune`, and the existing coordinator tests stay unchanged and green.

Acceptance criteria:
- `src/superclaude/commands/worktrees.md` shows `--as` in the argument hint, Usage, Options and Boundaries, with no em or en dash, and `make verify-sync` passes.
- `tests/commands/test_worktrees_command.py` passes, including the unchanged coordinator tests, and a new test fails when the person-only sentence is removed.
- `docs/user-guide/commands.md` lists `--as` for `archive` and `retire` and still says only `archive` writes without `--apply`, except `archive --as` which is a dry run without it.

## Task 10: Prepare the run-evidence handover for the side tool

Depends on: Task 8

The side tool lives in the separate repository `IronbellyOrg/run-evidence` (`tools/archive-workspace.sh` and `README.md`) and cannot be changed in this pull request. Write the two replacement texts under `./artifacts/run-evidence-handover/`: `archive-workspace.sh` as a short script that only prints that `/sc:worktrees archive <worktree> --as <label>` and `/sc:worktrees retire <worktree> --as <label> --apply` replaced it and exits non-zero, and `README-paragraph.md` with the paragraph for the evidence repo's `README.md` saying the script `scripts/worktree_cleanup.py` of IronClaude owns the save. Record in the pull request body that applying these two files to `run-evidence` is the follow-up after merge, and that the 13 saved folders there stay untouched.

Acceptance criteria:
- `./artifacts/run-evidence-handover/archive-workspace.sh` and `./artifacts/run-evidence-handover/README-paragraph.md` exist, contain no em or en dash and name `/sc:worktrees` with `--as`.
- The handover script contains no `rm`, `git push` or `git branch -D` and does nothing but print and exit.
- No file in `IronbellyOrg/run-evidence` is edited by this plan.
