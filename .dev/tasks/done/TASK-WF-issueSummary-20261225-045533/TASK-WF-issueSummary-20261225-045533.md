---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261225-045533
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Keep a worktree when a committed record names a file its save leaves out

Source: ./source.md
Goal: `scripts/worktree_cleanup.py` keeps a worktree, and names the file and the record, when a committed file under `.dev/tasks/` holds the SHA-256 of a file the save leaves out; a left-out file that no record names is deleted at removal as today.

## Constraints

- This is code that deletes files. No task runs a real removal or a real save outside a test's temporary folder, and never against a real worktree of this machine. Every run of `retire`, `prune` or `archive` happens inside pytest on the throwaway repositories of `tests/worktree_cleanup/conftest.py`.
- Never run `superclaude install`. While building, run only the affected test files (`uv run pytest tests/worktree_cleanup/<file> -q`); the full suite is run once by the session before its commit, not by a task.
- Edit `src/superclaude/` for the command page, then `make sync-dev`; never stage anything under `.claude/`.
- Design decisions, fixed here so every task uses the same ones:
  - Checksum: the plain SHA-256 of the file's bytes, as `_sha256` makes it (`scripts/worktree_cleanup.py:2816-2821`). `digest_of` (`:2824-2835`) adds a type label first, so its value never equals a checksum written in a record and is never searched for.
  - Empty files: a left-out file of 0 bytes is never hashed and never a match (22 committed files hold the checksum of an empty file). A symlink is never hashed either: its target is a file of its own.
  - Already saved: a left-out file whose bytes equal a file the same save kept (its `digest_of` value is among the values of `ArchiveResult.digests`) is not a match. This is what makes the workaround "copy it into `.dev/evidence/`" end the keep.
  - Which records count: tracked files under `.dev/tasks` in the worktree's `HEAD`, and in `refs/remotes/origin/<development>` when `.github/branch-roles.conf` names a development role (`_development_branch`, `:2548-2565`). No fetch is made. An unreadable role file, a missing branch or a failed search keeps the worktree (fail closed).
  - Speed: one `git grep` per 1000 checksums with all of them joined into one pattern on standard input, each in lower case and in upper case (F1). Measured in this checkout (637 MB of records, two branches) with `-a` and no `-i`: 4.6 s for 150 checksums, 4.7 s for 1000, and 6.1 s for 1000 in both cases. `-i` is not used: with it, 150 checksums took 84.8 s (F1). A save that leaves no non-empty regular file out reads nothing and starts no search.
  - Change after the check: the check records size, modification time (ns) and inode of every left-out path; the removal compares them again before it clears anything, and a path that differs is hashed and searched again (M1): the worktree is kept only when its new contents are named by a record, it cannot be read, the search fails or it changes again during hashing. Known limit: a rewrite that restores all three is not seen.
  - `--skip`: a file a person left out with `--skip` is checked like every other left-out file and keeps the worktree (the issue's wording; Decide recommended it on 2026-12-25). Owner's confirmation pending: the choice is one module constant, and changing its shipped value needs the owner's answer, never an executor's own choice.
  - The saved copy's MANIFEST keeps listing the left-out files as it does today; it is not changed.

## Phase 1: Permit the record search

## Task 1: Add the one permitted `git grep` shape to the Runner

In `scripts/worktree_cleanup.py`, extend `Runner._check_git_save` (`:638` onward) so that exactly this command is accepted, and nothing else with the verb `grep` (`-a` searches every record as text, M4; no `-i`, which is far too slow, F1): `git grep -a -z -o -E --no-line-number --no-column --no-color -f - HEAD [refs/remotes/origin/<branch>] -- .dev/tasks` (the three `--no-` flags keep a user's git settings out of the output, M2). The optional ref must match `_ORIGIN_REF_RE` (`:428`). The folder must be a registered worktree (`need_worktree`), and standard input must be one line of 64-character hex values joined by `|` and ended by a newline, each entirely lower case or entirely upper case, at most 2000 of them (1000 checksums in both forms, F1). Add a module constant for the fixed head of the tail next to `_WORKTREE_READ_TAILS` (`:385-399`).

Add tests to `tests/worktree_cleanup/test_runner.py`, following the refusal tests already there.

Acceptance criteria:
- `Runner.check_allowed` accepts the command with `HEAD` alone and with `HEAD` plus one `refs/remotes/origin/...` ref, in a registered worktree, with valid input.
- It raises `RefusedCommand` for: an unregistered folder; no input; input holding any character outside the checksum line shape (a space, a value that mixes upper and lower case, a 63-character value, a second line, a regular-expression character); more than 2000 values (F1); any other option, ref, path or order of the tail; a second remote ref.
- `uv run pytest tests/worktree_cleanup/test_runner.py -q` passes.

## Phase 2: Build the check

## Task 2: Add the function that finds left-out files named by committed records

Depends on: Task 1

Covers: REQ-1740004, REQ-1740005

In `scripts/worktree_cleanup.py`, next to `dropped_path_ok` (`:3138-3163`), add a frozen dataclass (for example `RecordCheck`) and a function (for example `check_left_out_records(runner, worktree, left_out, saved_digests)`) that follow the design decisions in Constraints:

- For each path of `left_out`: `lstat` it and record (size, modification time in ns, inode) in `seen`. Skip a symlink and a 0-byte file. Hash a regular file with the plain SHA-256, opened without following a link, and `lstat` it again afterwards; an `OSError`, or a signature that differs before and after, puts the path in `unread`.
- With no checksum, return without starting any process.
- Read the development role with `_development_branch(worktree)`; `None` gives a `problem` text. Register the worktree (`runner.register_worktree`) and run the Task 1 command once per 1000 checksums, each written in lower case and in upper case on the input line (F1). Exit code 1 means no match; 0 means matches, parsed from the `<ref>:<path>` NUL `<checksum>` lines, each checksum lower-cased before it is looked up (M4); anything else, an `OutputTooLarge` or a `RefusedCommand` gives a `problem` text. So does exit code 0 with a line that does not parse or with a checksum that was not asked for (M7).
- Drop a match whose file has the `digest_of` value of a kept file (`saved_digests.values()`); a file that cannot be read for this goes to `unread`.
- Return `named` (sorted pairs of left-out path and `<ref>:<record path>`, one record per file is enough), `unread` (sorted paths), `problem` (text or "") and `seen`.

The docstring states the cost as the Constraints section gives it: one read of each non-empty regular left-out file, one search per 1000 checksums with the measured times, nothing at all when no such file is left out.

Add `tests/worktree_cleanup/test_record_names.py`, using the throwaway repository fixtures of `tests/worktree_cleanup/conftest.py` and a real `Runner`: every file lives under pytest's `tmp_path`.

Acceptance criteria:
- A left-out file whose plain SHA-256 is written in a committed file under `.dev/tasks/` of `HEAD` is returned in `named` with that record's path; the same when the record is only on the development branch named in `.github/branch-roles.conf`.
- Not named: a file no record names; a 0-byte file when a record holds the empty-file checksum; a symlink; a file whose checksum appears only in an untracked record or only in a tracked file outside `.dev/tasks/`; a file whose `digest_of` value is in `saved_digests`; a file whose record holds its `digest_of` value and not its plain checksum.
- A record that writes the checksum in upper case, and a record that a repository-local attribute (`.git/info/attributes`) marks as binary, each still name their file (M4).
- A file that cannot be read (mode 000, skipped when the test runs as root) is in `unread`, never silently passed; a file whose size changes between the two `lstat` calls (monkeypatched hash) is in `unread`.
- A development role that cannot be read, a development branch that does not exist and a search that exits with an error each give a non-empty `problem`.
- With no left-out file, or only empty files and symlinks, `runner.commands` gains no command.
- 1001 distinct checksums start two searches (a spy counts them) and a match in the second batch is found.
- With `grep.lineNumber=true` set in the test repository's own config, a left-out file that a record names is still in `named` (M2).
- `uv run pytest tests/worktree_cleanup/test_record_names.py -q` passes.

## Phase 3: Use the check in removal and in the save-only action

## Task 3: Keep the worktree in `remove_worktree` when the check names a file

Depends on: Task 2

Covers: REQ-1740001, REQ-1740002, REQ-1740003, REQ-1740005

In `remove_worktree` (`scripts/worktree_cleanup.py:4893` onward), right after the save succeeded (`:4959-4960`) and before `runner.register_saved` and `runner.register_dropped` (`:4961-4962`), run the Task 2 function on `saved.dropped` with `saved.digests`:

- `problem` or `unread`: return `RemovalResult("failed", ...)` with the steps so far and `verified`; the reason says the left-out files could not be checked against the committed records and names the problem or the first unread files.
- `named`: log every pair through `say` (one line each: the file, then the record), and return `RemovalResult("kept", ...)` whose reason names the first file and its record, the count of further ones, and how to go on: copy the file into `.dev/evidence/` (always saved) or delete it, then run again.
- Otherwise go on as today.

In the re-check (step 3, `:5005-5074`), next to `changed` (`:5026-5033`) compare the current `lstat` signature of every dropped path with `seen` and run the Task 2 function again on the paths that differ or can no longer be read (M1). If it returns `named`, `unread` or `problem`, log any named pairs through `say` and make the existing `RemovalResult("kept", "changed since the terminals were closed", ...)` return; otherwise go on as today (M1). Update the `remove_worktree` docstring and the comment on `ArchiveResult.dropped` (`:2804-2806`, "never read or scanned" no longer holds for the removal).

`_apply_removal` (`:5778-5831`) is the only caller and passes the status and reason on unchanged; `retire` and `prune` both reach this code through it.

Add tests to `tests/worktree_cleanup/test_safety.py`, next to `test_clean_paths_are_saved_or_dropped_and_never_other` (`:355-378`), with the same `World` set-up and `SAVE_MAX_FILES` lowered by `monkeypatch`.

Acceptance criteria:
- A worktree with a left-out file whose checksum is in a committed `.dev/tasks/` record: `retire --apply` leaves the worktree and the file in place, starts no `xargs ... git clean`, no `orca terminal close` and no `orca worktree rm` or `git worktree remove`, and its output names both the file and the record.
- The same worktree after the file is copied into `.dev/evidence/<owner>/` is removed.
- A worktree whose left-out files are named by no record is removed and its left-out files cleared, exactly as `test_clean_paths_are_saved_or_dropped_and_never_other` shows today; that test still passes unchanged.
- A left-out file that cannot be read stops the removal with status `failed` and the worktree in place.
- A left-out file rewritten while the terminals close, to contents a committed record names, ends in `kept` with nothing cleared; the existing `test_retire_clears_saved_and_dropped_files_and_only_a_saved_edit_keeps_it` (`tests/worktree_cleanup/test_save_limit.py:769-815`), where the new contents are named by no record, passes unchanged (M1).
- `uv run pytest tests/worktree_cleanup/test_safety.py tests/worktree_cleanup/test_removal.py tests/worktree_cleanup/test_save_limit.py tests/worktree_cleanup/test_verbs.py -q` passes.
- Start state: none, reads no runtime id at start: scripts/worktree_cleanup.py:4955

## Task 4: Report named files in the save-only `archive` action

Depends on: Task 2

In `_one_worktree` (`scripts/worktree_cleanup.py:6030-6048`), after a successful save and before `print(saved.verified)`, run the Task 2 function on `saved.dropped` with `saved.digests`. The action deletes nothing, so it still exits 0: it prints one line per named file (the file and the record) and one line saying that `retire` will keep this worktree until each file is copied into `.dev/evidence/` or deleted; for a `problem` or `unread` it prints one line saying the left-out files could not be checked. The lines go to standard output before the `VERIFIED` line.

Add the test to `tests/worktree_cleanup/test_verbs.py`, next to the existing `archive` tests.

Acceptance criteria:
- `archive --apply` on a worktree with a named left-out file exits 0, prints the file and the record, and leaves every file of the worktree in place.
- `archive --apply` on a worktree where the check names no file and returns no `problem` and no `unread` prints exactly what it prints today (M3).
- `archive --apply` on a worktree where the check returns a `problem` (monkeypatched) exits 0 and prints the line saying the left-out files could not be checked (M3).
- `uv run pytest tests/worktree_cleanup/test_verbs.py tests/worktree_cleanup/test_archive.py -q` passes.
- Start state: none, reads no runtime id at start: scripts/worktree_cleanup.py:6036

## Task 5: Make the `--skip` rule one setting, shipped as "a skipped file is still protected"

Depends on: Task 3

Owner's confirmation pending. The question "when a person leaves a file out with `--skip` and a committed record names it, is the worktree still kept?" was sent to the coordinator on 2026-12-25; Decide recommended keeping it, and the owner has not confirmed. This task ships that recommendation behind one constant and both behaviours tested, so the owner's answer changes one value. Stop and ask (a `DECISION NEEDED:` message) before shipping any other value than the one below.

In `scripts/worktree_cleanup.py`, add a module constant near `SAVE_MAX_FILES` (`:79-83`), for example `SKIP_OVERRIDES_RECORD_CHECK = False`, with a one-line comment that it is not a command option. In `remove_worktree`, when it is `True`, a named file that matches the run's skip list (`skip_matches(path, normalize_skips(skip))`) is only logged (file and record) and no longer keeps the worktree; when it is `False` (shipped) nothing differs from Task 3.

Acceptance criteria:
- With the shipped value, `retire --apply --as <label> --skip <path>` on a worktree whose skipped file is named by a committed record keeps the worktree and names the file and the record.
- With the constant monkeypatched to `True`, the same run removes the worktree and its log names the file and the record; a named file that was not skipped still keeps the worktree.
- No new command-line option exists: the argument parser's options are unchanged.
- `uv run pytest tests/worktree_cleanup/test_safety.py tests/worktree_cleanup/test_save_limit.py -q` passes.
- Start state: none, reads no runtime id at start: scripts/worktree_cleanup.py:4955

## Phase 4: Document the exception

## Task 6: State the exception in the command page, the user guide and the `--skip` help

Depends on: Task 5

Covers: REQ-1740004

Edit `src/superclaude/commands/worktrees.md` line 17 (the sentence ending "what does not fit is not saved, is listed in the saved copy's manifest and is deleted at retire") and line 44 (the `--skip` row, "deleted at retire"); `docs/user-guide/commands.md` lines 951, 956 and 963 (the same three statements); and the `--skip` help text in `scripts/worktree_cleanup.py` (near `:5406`, "it is deleted at retire"). Each place says: a left-out file is deleted at retire unless a committed file under `.dev/tasks/` holds its SHA-256, in which case the worktree is kept and the run names the file and the record; an empty file and a file whose contents are also in the saved copy do not count; copy the file into `.dev/evidence/` or delete it, then run again; this holds for a `--skip` path too (owner's confirmation pending is said in the pull request, not in the docs). The user guide also gives the cost in one or two sentences: each non-empty left-out file is read once and the records are searched once per 1000 checksums (a few seconds in this repository), and nothing is read when no file is left out. It also says that a checksum a record writes in mixed upper and lower case is not matched (F1).

Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- The five doc places and the help text carry the exception; no place still says without condition that a left-out or skipped file is deleted at retire.
- `make verify-sync` passes; nothing under `.claude/` is staged.
- `grep -rn 'src/superclaude' src/superclaude/commands/worktrees.md` shows no new hit.
- Any test that pins these sentences (search `tests/` for "deleted at retire" and "left out of the save") still passes: `uv run pytest tests/worktree_cleanup -q -k "help or doc or usage"` and the test files named by that search.
- Start state: none, launch path unchanged: src/superclaude/commands/worktrees.md:44
