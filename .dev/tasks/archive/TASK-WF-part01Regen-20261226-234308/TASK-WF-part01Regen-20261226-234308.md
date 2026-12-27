---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part01Regen-20261226-234308
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Issue 1442 part 01: pack old .dev data into archives, then clean out log spam (rebuilt plan)

Source: ./source.md
Goal: A command, `superclaude dev-archive`, packs old `.dev` data into weekly `.zip` files that can still be listed, read, searched and restored one item at a time, and removes an original only after its archive copy and its index row were read back. The command is run on this repository only on the exact list a dry run showed and a recorded go named. A clean-up pass then deletes named classes of log spam, each file only when it was on the exact list of its dry run, no record names it (also no record inside an archive), and its summary was written and read back.

## Constraints

- Owner answer of 2026-12-26 22:03 UTC, quoted in `./source.md`: the work is split in two and the archive comes first, its aim is to save disk space, and a clean-up pass removes "egregious log spam or files that serve no real value other than having a paper trail and can be summarized". This plan is part 01 only. Creating a repository, adding a submodule and rewording the "always staged" rule are part 02 and are not done here.
- This plan replaces the plan of package `TASK-WF-part01-20261226-221255`, which failed its first review. The section "Revision 1" of `./source.md` lists that review's findings (M1 to M21); a `Fixes:` line in a task names the findings that task answers.
- Stop-and-ask rule: a task with a `Stop and ask:` paragraph does not start until every answer it names is recorded in `./artifacts/owner-answers.md` with the question that was asked, the answering person's words quoted, and the date. When an answer is missing, the executor changes no file, asks the coordinator once with a `DECISION NEEDED:` block that names the dry-run file, and resumes only on the reply. It never assumes an answer, and an answer for one step is not an answer for the next. A recorded "no" (do not pack, leave this class) is an answer: it completes that part of the step with nothing changed.
- Exact-list rule: a dry run that precedes a real run saves the exact list it showed as a list file (one row per item or file, with a sha256). The go names the sha256 of that list file. A real run is refused without the list file and its sha256, and acts only on rows that are unchanged since the dry run and still pass every rule at the time of the real run. Anything not on the list is never packed or deleted by that run.
- Exact-staging rule: after a real run, only the exact paths the run removed or wrote are staged. No folder is staged as a whole, and no option that stages untracked files of a folder is used. When the executor's launch rules forbid staging a path the run changed (for example a path under `.dev/issues/`), that path is left unstaged, and the task result lists those exact paths for the coordinator to stage.
- Baseline rule: a check of the form "nothing else changed" compares with a state the same task recorded before its first command: the sha256 and the line count of the output of `git status --porcelain=v1`, limited to everything outside this package's folder. The check passes when both values are the same at the end of the task. It is never a comparison with a clean checkout. The output itself is saved in the spool folder too, and a check for newly added files compares the output at the end with that saved output (N6).
- Full lists (list files, every hit of a reference search, lists of changed paths) are written to the ignored spool folder `.dev/evidence/dev-archive/` (`.gitignore:94`). They are never placed under `./artifacts/`. A file under `./artifacts/` is a Markdown summary written with `superclaude evidence capture`; it gives counts, the command, and the path and sha256 of each full list.
- The clean-up pass never deletes: anything under `.dev/tasks/`; anything under `.dev/decide/shadow/`; a file inside a frozen study, which is the whole folder that directly holds `freeze.json`, `frozen.sha256` or a folder named `frozen`, with everything below that folder; a file that a frozen record names; a file that a record names, whether the record is a tracked file or a member of an archive; a file a test or hook reads; a file git does not track (untracked or ignored); a locally modified file.
- Packing is not deleting in the sense of the line above: the archive command may pack finished packages under `.dev/tasks/done`, because every packed file stays readable and restorable. Nothing under `.dev/tasks/to-do` or `.dev/tasks/done-archive` is ever packed or removed, whatever folder is given to the command.
- The seven existing `.tgz` files in `.dev/tasks/done-archive/` are left exactly as they are (a `.zip` of the same files is about 60% larger, `docs/developer-guide/dev-archive-format.md`).
- Archive format: `.zip` with deflate, Python standard library only (`zipfile`). No new dependency.
- Archive period is the ISO week (answer of 2026-12-25 quoted in `./source.md`). Packing age has no recorded answer: the dry run of Task 5 reports 7, 14 and 30 days, and the answer for Task 6 names the age.
- Secret-hit rule: a file has a secret hit when the bytes that `superclaude.cli.evidence.secrets.sanitize` writes for it differ from the file's own bytes (compare the `sha256` field of its result with the sha256 of the file). The `redactions` field is not used, because it is `None` for a file that already holds a redaction marker (`src/superclaude/cli/evidence/secrets.py:235`). A file that holds an old marker and no new secret is therefore not a hit, and a file with a new secret is a hit whatever the count says.
- `.dev/tasks/` is always staged: this package and its `./artifacts/` are staged with this package's folder path, and what a real run changes elsewhere under `.dev/tasks/` is staged by exact path under the Exact-staging rule, which also holds for a file put back (N2). Staging is not committing.
- Outward actions (a push other than the worker's own feature branch, a merge, an install) are done by the coordinator. A governed worker's push is refused when it changes ignore rules (`L2-IGNORE-RULES`, `src/superclaude/hooks/scripts/launch-level-pre-push.sh:292`), so the result of Task 4 says that the coordinator pushes it.
- While building, run only the affected test files; `make test` and `make lint` run once before a commit.
- Retry ladder of `/sc:implement`: the two adviser calls use the sonnet alias in place of the opus alias, and line 1 of each advice file records the model. Owner, 2026-12-26, as relayed by the coordinator: "A6 -recomment sonnet".

## Phase 1: The archive command

## Task 1: Build the archive core: plan, pack with read-back and index, skip rules

Create the package `src/superclaude/cli/dev_archive/` with `__init__.py` and `core.py`, and tests in `tests/dev_archive/__init__.py` and `tests/dev_archive/test_core.py`. Standard library only, plus `superclaude.cli.evidence.secrets.sanitize` for the secret-hit rule of the Constraints.

Source folder: the folder given to the command. It is resolved to its real path first and is refused, with nothing read or written, when it is not inside `.dev/`, when it is a symbolic link, or when it is `.dev/tasks/to-do` or `.dev/tasks/done-archive`, lies inside one of them, or contains one of them (so `.dev` and `.dev/tasks` are refused). An item is a direct child folder of the source folder (for `.dev/tasks/done`, one finished package folder); a direct child that is a file is reported as "not a folder" and left alone. An item's age date is the committer date of the earliest commit that added a file at the item's current path (`git log --diff-filter=A --format=%cI -- <path>`, oldest line); a file time is never used, and an item with no such commit is never old enough. An item's digest is the sha256 of the sorted lines `<sha256 of the file> <mode> <repository-relative path>` of its tracked files. The archive folder is `.dev/tasks/done-archive/` for every source folder; members are stored under their repository-relative path.

`core.py` provides a plan function and a pack function. The plan function takes a source folder and a packing age in days and returns, without changing anything, each item with its age date, week, file count, byte count, digest and, when skipped, the reason. The week name is `<ISO year>-W<ISO week, two digits>` from `date.isocalendar()` of the age date, so 2027-01-01 gives `2026-W53`. The pack function writes parts named `<week>.zip`, `<week>-2.zip`, `<week>-3.zip` and so on. An item is never split over two parts. A part takes the next item only while the sum of the uncompressed bytes of its items stays at or under the part limit (default 95,000,000 bytes); otherwise a new part starts. A closed part larger than 100,000,000 bytes is an error: the part is deleted and nothing is removed. An existing part is never overwritten, reopened or renamed: a later run into the same week writes the next unused part number.

Order for each part, never changed: write the part under a temporary name in the archive folder; close it; reopen it and read every member back, comparing size, sha256 and the executable bit with the original; give it its final name (failing when that name exists); append one row per item to the per-week index `<week>.index.tsv` (item path, part file name, sha256 of the part, item digest, file count, bytes, age date); reopen the index and find each new row; only then, and only when the caller asked for removal, remove the originals of those items. A failure at any step stops the run with an error that names the member or the row, and no original of that part's items is removed. Existing index rows are never changed or removed; the index only grows by appended rows. An index stays under 1,000 lines (`LINE_LIMIT`, `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:17`, applies to `*.tsv` under `.dev/` by line 62) and at or under 200,000 bytes (`BYTE_LIMIT`, line 18) (N4); a week that would pass either continues in `<week>-2.index.tsv`. Archives are never written under a folder named `artifacts` or `retries` (`CAPTURE_DIRS`, same file, line 65). A temporary part left by an interrupted run is never read as an archive; a later run with writing allowed reports and deletes it.

Rerun rule: an item path that already has an index row is never packed a second time. When the row's item digest equals the item's digest now, and the named part exists with the recorded sha256, and the item's members read back equal to the originals, the item counts as already packed, and its originals are removed when the caller asked for removal (this finishes an interrupted run). In every other case the item is skipped with the reason "already indexed with other content". An item with no index row that has members under its path in a `.zip` part of the archive folder (a run stopped between naming the part and writing its rows) is not packed again: when those members are exactly its files and read back equal to the originals, the missing row is appended for that part and read back, and the item counts as already packed; otherwise it is skipped with the reason "in a part without an index row" (N5).

Skip rules, each reported with its reason and leaving the item untouched: the item holds a file git does not track, an ignored file, or a tracked file that differs from the index; the item holds a symbolic link or another entry that is not a regular file or folder; the uncompressed bytes of the item are more than the part limit ("larger than one part"); a file of the item has a secret hit (the secret-hit rule of the Constraints); the item is on the keep list. shortcut: an item larger than one part is not packed, upgrade to splitting an item when the dry run of Task 5 shows that such items hold a large share of the bytes.

Keep list: computed at run time by a function in `core.py`. It reads the tracked files under `tests/`, `scripts/` and `src/superclaude/hooks/`, and `.pre-commit-config.yaml`, and collects every string that starts with `.dev/` or with the regular-expression form `\.dev/` (the form used at `.pre-commit-config.yaml:15`, `:22`, `:23` and `:24`; the backslashes are removed and the string ends at the first character that is not a letter, a digit, `.`, `_`, `-` or `/`). An item is kept when a collected string names the item itself or a path inside it; a string that names only a parent folder of the item keeps nothing. The module also holds a constant `EXTRA_KEEP`, a list of paths or wildcard patterns, each with the file and line that needs it, for paths built from pieces and folders scanned by wildcard; an item is kept when an entry matches the item or a path inside it. This task fills it, before any dry run, from every line of those same files that writes `.dev` as a separate quoted piece, following the value to the paths it reads and the folders it scans in this repository (paths under a temporary folder do not count); Task 6 and Task 10 add what their before-and-after test runs still show is missing (N1). A scan that needs only some matching folder gets entries for just enough folders to satisfy it, not a pattern over every finished package (F1). Each kept item is reported with the file and line that requires it. With today's files the keep list contains at least `.dev/tasks/done/TASK-WF-planTheFixForIss-20261123-185337` (`tests/test_precommit_evidence_exclusions.py:13`, `.pre-commit-config.yaml:15` and `:23`), `.dev/tasks/archive/TASK-WF-planTheFixForIss-20261123-180531` (the same test, line 12, and `.pre-commit-config.yaml:22`) and `.dev/troubleshoot/bug-swarm-refactor-find-recommends-unavailable-20261123170314` (the same test, line 15, and `.pre-commit-config.yaml:24`).

Covers: P01-02, P01-03, P01-06, P01-07
Fixes: M6, M9, M14, M16, M17, M20

Acceptance criteria:
- The plan function on a fixture repository in `tmp_path` returns the items, weeks and digests and leaves every file's bytes and modification time unchanged; an item whose age date is 2027-01-01 gets the week `2026-W53`.
- One test per refused source folder (`.dev/tasks/to-do`, `.dev/tasks/done-archive`, a folder inside each, `.dev/tasks`, `.dev`, a folder outside `.dev/`, a symbolic link) shows the refusal and an unchanged tree.
- The pack function removes an item's originals only after each member was read back with matching size, sha256 and executable bit and the item's index row was found on re-reading the index; a test that damages the part between write and read-back, and a test that makes the index write fail, each show nothing removed and an error that names the member or the row.
- A test with a low part limit shows a new part started before the limit is passed, no item split over two parts, the index row naming the right part with that part's sha256, and an item larger than the limit skipped with the reason "larger than one part".
- A test whose index rows would pass 200,000 bytes before 1,000 lines shows the next rows in `<week>-2.index.tsv` (N4).
- A test that packs twice into one week shows every member and index row of the first run still readable after the second, the first part's bytes unchanged, and the first run's index rows unchanged.
- A rerun test shows an item that is already indexed with the same digest not packed again and its originals removed when removal is asked; an item indexed with another digest is skipped with the reason "already indexed with other content".
- A test stops the run after a part has its final name and before its rows are appended; the rerun writes no second part, appends the missing rows and, when removal is asked, removes the originals (N5).
- A test sets file times that disagree with the commit date and shows that the commit date decides what is old enough; an item with no adding commit is not packed.
- One test per skip rule (untracked file, ignored file, locally modified tracked file, symbolic link, secret hit, keep-list path) shows the item reported with that reason, nothing in it removed and none of its files in any part.
- Secret-hit tests: a file that holds an old redaction marker and no secret is not a hit; a file that holds an old marker and a token-shaped string is a hit; neither case raises an error.
- Keep-list tests: a literal `.dev/` path and a path written as a regular expression with `\.dev/` both keep their item; a string that names only the parent folder keeps nothing; a path listed in `EXTRA_KEEP` keeps its item.
- A wildcard pattern in `EXTRA_KEEP` keeps the items it matches, and a test over the real `EXTRA_KEEP` shows kept every folder of `RECORDED_SHADOW_RUNS` (built from pieces, `tests/review/test_review_manifest.py:175-176`) and the `pre-*` records that `scripts/reflect_verdict_replay.py:92` scans (N1).
- A test over the real keep list shows that a finished package under `.dev/tasks/done` that no test, script or hook names is not kept (F1).
- `uv run pytest tests/dev_archive/test_core.py -v` passes, and `uv run pytest tests/test_precommit_evidence_exclusions.py -v` still passes.

## Task 2: Add the exact list and exact staging to packing

Depends on: Task 1

In `src/superclaude/cli/dev_archive/core.py`, add a list-file writer, a list-file check in the pack function, and a staging function; add tests in `tests/dev_archive/test_listfile.py`.

List file for packing: a text file whose first line holds the kind `pack`, the source folder, the packing age and the commit `HEAD` names, followed by one row per item that the plan function would pack (item path, age date, week, file count, bytes, item digest). Skipped items are not in it. The plan function writes it only when the caller gives a path for it, and writes nothing else.

The pack function, when writing is allowed, requires a list file and the sha256 the caller expects for it. It refuses, with nothing written, when the file's sha256 differs, or when the source folder or the age differs from the first line. It packs only items that have a row, whose digest now equals the row's digest, and that pass every skip rule of Task 1 now. Every other item is left untouched and reported as "not on the list" or "changed since the dry run".

Staging function: after a real run it writes the list of exact paths the run removed and wrote (originals removed, parts, index files) to a file in the spool folder and stages exactly those paths with `git add --pathspec-from-file=<that file>`. A path under a folder the caller names as not to be staged is left out of the staging and reported. Untracked files that the run did not write are never staged, except the part and index that the row of an item whose originals this run removes names; those are staged too (F2).

Fixes: M4, M5

Acceptance criteria:
- The plan function with a list-file path writes that one file and changes nothing else (tree hash of the fixture before and after, the list file excepted); without a path it writes nothing.
- The pack function with writing allowed and no list file, or with a wrong sha256, or with a list of another folder or age, writes and removes nothing and reports why.
- A test adds a commit after the dry run that makes one more item old enough, and a second test changes a file of a listed item after the dry run; the real run packs neither, reports the first as "not on the list" and the second as "changed since the dry run", and packs the unchanged listed items.
- After a real run with staging in a fixture repository, `git status --porcelain=v1` shows the removed originals and the new parts and index as staged, and an untracked file placed beside a removed original before the run is still untracked.
- A path under a folder named as not to be staged stays unstaged and is in the report.
- After a rerun of a run that stopped between naming a part and writing its rows, with staging and removal, the part written by the earlier run and its index are staged (F2).
- `uv run pytest tests/dev_archive/test_listfile.py -v` passes.

## Task 3: Add the `superclaude dev-archive` command: plan (the default), pack, list, read, search, restore

Depends on: Task 2

Create `src/superclaude/cli/dev_archive/cli.py` with a click group `dev_archive_group` and register it in `src/superclaude/cli/main.py` after the last registration (`main.add_command(evidence_group, name="evidence")`, line 644) in the same form: a deferred import line with the same `noqa` comment, then `main.add_command(dev_archive_group, name="dev-archive")`. Add tests in `tests/dev_archive/test_cli.py`.

Subcommands. `plan [<folder>] [--age-days N] [--list-out <file>]` prints the plan of Task 1 as a table and a total line (items, files, bytes, per week and overall, and the skipped items with reasons); it changes nothing, except that `--list-out` writes the list file of Task 2. The folder defaults to `.dev/tasks/done` and the age to 30 days. `superclaude dev-archive` with no subcommand runs `plan` with those defaults (a click group with `invoke_without_command`). `pack <folder> [--age-days N]` prints the same as `plan` unless `--write` is given; with `--write` it requires `--list <file>` and `--list-sha256 <hex>` and writes parts; it removes originals only with `--write --remove-originals`; `--stage` stages the exact paths of Task 2 and `--no-stage-under <folder>` leaves paths under that folder unstaged. `list <archive>` prints member names. `read <archive> <member>` writes one member's bytes to standard output. `search <pattern> [<archive>...]` searches members in memory and prints archive, member and line for each match. `restore <item>` looks the item up in the per-week indexes and prints the paths it would recreate; with `--write` it recreates them with their bytes and executable bit, refusing when any target path exists and refusing a member whose name would land outside the repository root (same rule as `safe_target`, `scripts/archive_format_bench.py:113`). `list`, `read`, `search` and the lookup of `restore` also work on the seven existing `.tgz` files through `.dev/tasks/done-archive/INDEX.tsv`; for a `.tgz`, `restore --write` extracts only the members of that item. No subcommand writes or removes a file without `--write`, apart from the list file that `--list-out` names.

Covers: P01-01, P01-04, P01-05
Fixes: M11

Acceptance criteria:
- `plan <folder>`, `pack <folder>` without `--write` and `restore <item>` without `--write` each leave a fixture tree unchanged (the test compares a tree hash before and after each of the three).
- In a fixture repository, `superclaude dev-archive` with no subcommand exits 0, prints the same table as `plan .dev/tasks/done --age-days 30` and leaves the tree unchanged.
- `pack --write` without `--list` and `--list-sha256` exits with an error and changes nothing.
- `list`, `read` and `search` return one member's name, bytes and matches without unpacking the archive to disk; a test reads one member from a small and from a large archive, reports both timings, and fails when the read from the large archive takes more than ten times as long as the read from the small one.
- `restore <item> --write` recreates the item at its old path with matching sha256 and executable bit, refuses when a path exists, and refuses a member name that leaves the repository root.
- In a fixture with one `.tgz` and an `INDEX.tsv` row for it, `list`, `read` and `restore --write` find and return the package.
- `uv run pytest tests/dev_archive -v` passes and `uv run superclaude dev-archive --help` lists the six subcommands.
- Start state: none, reads no runtime id at start: src/superclaude/cli/dev_archive/cli.py:1

## Task 4: Let the archives pass the ignore rules and the large-file hook

Depends on: Task 3

In `.gitignore`, add a re-include rule for `.dev/tasks/done-archive/*.zip` after the `*.zip` line (line 150) and leave `*.zip` ignored everywhere else. In `.pre-commit-config.yaml`, add `^\.dev/tasks/done-archive/` to the `exclude` of the `check-added-large-files` hook (lines 30-31), because a weekly archive is larger than the hook's 1,000 KB limit and the hook judges files staged as newly added. Add `tests/dev_archive/test_ignore_rules.py`: it builds a throwaway git repository in `tmp_path`, copies `.gitignore` and `.pre-commit-config.yaml` into it, stages one archive larger than 1,000 KB in the archive folder and one equally large `.zip` elsewhere (added with force), and runs `pre-commit run check-added-large-files` there; it also runs the classifier of `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` on an archive path and on a per-week index path in the archive folder. Record the hook run once by hand with the exclusion removed in `./artifacts/t4-hook-run.md`.

Covers: P01-08

Acceptance criteria:
- `git check-ignore -q .dev/tasks/done-archive/2026-W01.zip` exits 1 (not ignored), while `git check-ignore -q some/other/file.zip` exits 0.
- In the throwaway repository the hook accepts the staged archive in the archive folder and refuses the equally large staged file outside it; the test fails when the exclusion is removed from the copied configuration. If the hook cannot run in the test environment the test is skipped with that reason, the task is not reported as passed, and the task result says so.
- The Evidence guard's classifier accepts an archive and a per-week index of fewer than 1,000 lines and at most 200,000 bytes (N4) in the archive folder.
- `./artifacts/t4-hook-run.md` holds the command and the summarized output of the hook on a staged archive without the exclusion.
- The task result states that the `.gitignore` change must be pushed by the coordinator.
- Start state: none, launch path unchanged: .pre-commit-config.yaml:30

## Phase 2: The first packing run on this repository

## Task 5: Produce the dry run of the first packing run

Depends on: Task 4

Record the baseline of the Constraints first. Then run `superclaude dev-archive plan <folder> --age-days <N> --list-out .dev/evidence/dev-archive/pack-<label>-<N>.list` for each of the four folders `.dev/tasks/done` (label `tasks-done`), `.dev/tasks/archive` (label `tasks-archive`), `.dev/archive` (label `dev-archive`) and `.dev/reflect` (label `reflect`), each for the packing ages 7, 14 and 30 days (twelve runs, twelve list files; for `.dev/reflect` an item is one review record folder). Write `./artifacts/t5-dry-run.md`: per folder and age the number of items, files and bytes that would be packed, the same per week, the number of parts each week would need, the count of skipped items per reason with the ten largest skipped items named, and the path and sha256 of the list file. State plainly that the sizes are the sizes of the originals and that the size of the archives is only known after packing. Record the outputs of `git ls-files | wc -l`, `git ls-files .dev | wc -l` and `du -sb .dev` as the before values in the same file. This task changes no file outside `./artifacts/` and the spool folder. Then ask the coordinator with a `DECISION NEEDED:` block that names this file and offers, per folder, the three ages (each with its list file sha256) and "do not pack".

Covers: P01-09
Fixes: M8, M15

Acceptance criteria:
- `./artifacts/t5-dry-run.md` holds, for each of the four folders and each of the three ages, the item, file and byte counts in total and per week, the parts needed, the skipped counts per reason, and the path and sha256 of the list file, each with the command that produced it.
- Each of the twelve list files exists in the spool folder and its sha256 equals the one in the summary.
- The baseline check of the Constraints passes: the two recorded values are the same before and after the runs.
- The ask sent to the coordinator names the file and, per folder, the three ages with their list sha256 and "do not pack".

## Task 6: Run the first real packing run

Depends on: Task 5

Stop and ask: for each of the four folders of Task 5, an answer must be recorded in `./artifacts/owner-answers.md` before this task starts: either a go that names the folder, the packing age and the sha256 of that folder's list file, or "do not pack".

A folder answered "do not pack" is left untouched, and that completes it. When every folder is answered "do not pack", this task is complete once `./artifacts/t6-before-after.md` records the four answers and that nothing was packed.

Before any packing, record the baseline of the Constraints (N6). Then list the test files that mention `.dev` (`git grep -l -F '.dev' -- tests`), run them, and record the count of passed and failed tests and the names of the failed ones in `./artifacts/t6-tests-before.md`. Then, for each folder with a go, run `superclaude dev-archive pack <folder> --age-days <N> --write --remove-originals --stage --list <that folder's list file> --list-sha256 <the sha256 in the go>`. Run the same test files again and record the result in `./artifacts/t6-tests-after.md`. For a test that passed before and fails after because it reads a packed item, bring the item back with `superclaude dev-archive restore <item> --write`, cancel its staged deletions with `git restore --staged -- <the restored paths>` (N2), add its path with the test's file and line to `EXTRA_KEEP` in `src/superclaude/cli/dev_archive/core.py`, and name it in the result.

Then record `git ls-files | wc -l`, `git ls-files .dev | wc -l` and `du -sb .dev` again. Write `./artifacts/t6-before-after.md` with the answers, the before values of Task 5, the after values, the parts written with their sizes, the count of items packed, the count left as "not on the list" or "changed since the dry run", and the skipped counts per reason. Pick three packed items, one per folder where possible, or every packed item when fewer than three were packed, and show for each that `superclaude dev-archive read` returns one of its files with the sha256 it had before packing (taken from `git show HEAD:<path>`), and that `restore <item>` without `--write` lists its paths. The seven `.tgz` files, `INDEX.tsv` and `README.md` of the archive folder are not changed, except for one added paragraph in `.dev/tasks/done-archive/README.md` that names the new command and the per-week indexes; that file is staged by its exact path.

Covers: P01-09, P01-10
Fixes: M4, M5, M10, M17, M19

Acceptance criteria:
- `./artifacts/owner-answers.md` holds, for each of the four folders, the question, the quoted answer and its date; for a go also the age and the list sha256. Only folders with a go were packed, with that age and that list.
- Every packed item has a row in the list file the go named; the result states the count of packed items that have no such row, which is 0.
- One part (or numbered parts) exists per week of the packed items, no part is over 100,000,000 bytes, and the packed items are no longer in the working tree, except an item brought back for a failing test (N2).
- When at least one item was packed, `./artifacts/t6-before-after.md` shows the tracked file count and the bytes on disk before and after, with the commands, the after values taken after staging. The after count is lower when the run removed more tracked files than were added, and the after bytes are lower when the bytes removed are more than the bytes added under `.dev`; otherwise the file says why that comparison does not hold (N7). When nothing was packed, the file says so and the values are recorded without that comparison.
- The read checks (three, or all packed items when fewer) return the sha256 from before packing, and `git diff --cached --stat -- .dev/tasks/done-archive/INDEX.tsv` and the seven `.tgz` files show no change.
- `git status --porcelain=v1` shows no file as newly added other than the parts, the index files and files of this package, compared with the output saved at the start of this task (N6).
- No test that passed in `./artifacts/t6-tests-before.md` fails in `./artifacts/t6-tests-after.md` at the end of the task, and `uv run pytest tests/test_precommit_evidence_exclusions.py tests/dev_archive -v` passes.
- Every item brought back for a failing test is in the working tree, and `git diff --cached --name-status -- <its folder>` shows no deletion (N2).

## Phase 3: The clean-up pass

## Task 7: Add the `clean` subcommand as a dry run: classes, keep rules, reference search, exact list

Depends on: Task 3

Create `src/superclaude/cli/dev_archive/clean.py`, add the subcommand `superclaude dev-archive clean [--class <name>] [--min-age-days N] [--shared-ref <ref>] [--not-a-record <path>]... [--list-out <file>] [--hits-out <file>]` to `src/superclaude/cli/dev_archive/cli.py`, and add tests in `tests/dev_archive/test_clean.py`. In this task the subcommand never deletes; Task 8 adds deleting.

Classes are a small table in `clean.py`, each with a name, a file-name pattern and a minimum size: `jsonl-streams` is `*.jsonl` of 1,000,000 bytes or more (raw event and transcript streams); `run-logs` is `*.log` of any size. No other class exists in this plan; a further class needs the coordinator's approval by name and a change of this table. A candidate is a regular file found under `.dev/` in the working tree that matches a class, whether git tracks it or not. The command prints, per class, the candidates that would be deleted and the candidates kept, each kept one with its reason, and totals of files and bytes for both groups.

Keep rules, checked in this order, each with its own reason text: git does not track the file (untracked or ignored); the path is under `.dev/tasks/` or `.dev/decide/shadow/`; the file is inside a frozen study (an ancestor folder directly holds `freeze.json`, `frozen.sha256` or a folder named `frozen`); a frozen record names the file (see below); the file, or a folder that holds it, is on the keep list of Task 1; the file's content differs from the blob that `HEAD` holds at that path; the file is younger than `--min-age-days` (default 7) by the commit-date rule of Task 1, applied to the file's own path; the last commit that changed the file (`git log -1 --format=%H -- <path>`) is not an ancestor of the shared ref (`--shared-ref`, default `origin/integration`, checked with `git merge-base --is-ancestor`); the file has a secret hit (the secret-hit rule of the Constraints); the reference search has a counted hit.

Search strings of a candidate: its full repository-relative path; every shorter ending of that path that still has two or more parts; and its bare file name, which is searched only where the next two paragraphs say so.

Frozen records are the tracked files named `freeze.json` or `frozen.sha256` and every tracked file under a folder named `frozen`, anywhere under `.dev/`, and every member of a `.zip` part or `.tgz` file in `.dev/tasks/done-archive/` whose member path is one of these, read as bytes whether or not it is text (N3). A frozen record names a candidate when it holds any of the candidate's search strings, the bare file name included.

Reference search: it looks for the full path and the path endings in every tracked file of the working tree other than the candidate itself (`git grep -F -I`), and in every member of every `.zip` part and every `.tgz` file in `.dev/tasks/done-archive/` as found in the working tree, committed or not, read in memory; a member that is not UTF-8 text is counted as "not text" and not searched. It looks for the bare file name in the tracked files of the candidate's own `.dev/<area>/<entry>/` folder. Each hit is recorded with the search string and the place: record file and line, or archive, member and line. A hit is "ignored", and keeps nothing, when its record is a file named `CLEANUP-SUMMARY.md` or `CLEANUP-SUMMARY-<number>.md`, or lies under a path given with `--not-a-record`; every other hit is "counted". The output names each `--not-a-record` path and gives the count of ignored hits beside the count of counted hits. `--hits-out <file>` writes every hit, counted and ignored, one row each, with no cap. `--list-out <file>` writes the list file for the clean-up: a first line with the kind `clean`, the minimum age, the shared ref, each `--not-a-record` path and the commit `HEAD` names, then one row per file that would be deleted (class, path, bytes, sha256, the last commit that changed it). Without these two options the command writes nothing.

Covers: P01-11, P01-12, P01-14
Fixes: M1, M2, M3, M7, M12, M18

Acceptance criteria:
- `clean` without `--list-out` and `--hits-out` leaves a fixture tree unchanged (tree hash before and after); with them it writes those two files and nothing else.
- One test per keep rule builds a matching file in a fixture repository and shows it listed as kept with that rule's reason and absent from the list file: an untracked file; an ignored file; a file under `.dev/tasks/`; a file under `.dev/decide/shadow/`; a file in a folder with `freeze.json`; a file in a folder with `frozen.sha256`; a file inside a folder named `frozen`; a file beside a folder named `frozen` (the layout of `.dev/eval-workspaces/shadow-model-combos`); a file in another folder whose bare name a `freeze.json` holds; a keep-list path; a locally modified file; a file that is too young; a file whose last change is not an ancestor of the shared ref; a file with a secret hit; a file named by full path in another tracked file; a file named by a two-part ending in another tracked file; a file named by bare file name in its own entry folder.
- Archive tests: a file named by full path only inside a member of a `.zip` part in the archive folder is kept, with the archive and member as the place; the same for a member of a `.tgz` file; both hold when the archive is not committed. A file named by bare file name only in a frozen record that is a member of a `.zip` part, or of a `.tgz` file, is kept with the frozen-record reason (N3).
- Ignored-hit tests: a file named only in a `CLEANUP-SUMMARY.md`, and a file named only in a file under a `--not-a-record` folder, are each listed as to be deleted, and the output and the hits file show those hits as ignored.
- The hits file of a fixture with 250 kept-by-reference files holds a row for every hit, with no cap.
- `uv run pytest tests/dev_archive/test_clean.py -v` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/dev_archive/clean.py:1

## Task 8: Add deleting to `clean`: exact list, summary before delete, exact staging

Depends on: Task 7

In `src/superclaude/cli/dev_archive/clean.py` and `src/superclaude/cli/dev_archive/cli.py`, add `--write`, `--list <file>`, `--list-sha256 <hex>`, `--stage` and `--no-stage-under <folder>` to `clean`, and add tests in `tests/dev_archive/test_clean_write.py`.

Deleting happens only with `--write`, one named `--class`, `--list` and `--list-sha256` together; any other use of `--write` is refused with nothing changed. The command refuses when the list file's sha256 differs from `--list-sha256`, or when the minimum age, the shared ref or the `--not-a-record` paths differ from the list's first line. It evaluates every keep rule of Task 7 again, now, and deletes only a file that has a row of that class in the list, whose sha256 now equals the row's, and that no keep rule keeps now. Every other file is left alone and reported as "not on the list", "changed since the dry run" or with its keep reason.

Before a file is deleted, a summary writer function appends a row to `CLEANUP-SUMMARY.md` in the file's own folder (created with a short heading when missing): path, class, bytes, sha256, line count, the last commit that changed the file (so `git show <commit>:<path>` returns it), and a mechanical summary of the content, passed through `superclaude.cli.evidence.secrets.redact`. For a `.jsonl` file the summary is the count of records per value of the first of the keys `type`, `event`, `kind` that is present (ten most common values) and the first and last timestamp found; for a `.log` file it is the count of lines per level word (DEBUG, INFO, WARNING, ERROR, CRITICAL) and the last five non-blank lines, each cut to 200 characters. The summary file is then reopened and the row is read back; only when the row is found with the same sha256 is the file removed. A summary file stays under 1,000 lines; the next rows go to `CLEANUP-SUMMARY-2.md`. With `--stage`, the command stages exactly the deleted paths and the summary files it wrote, with the staging function of Task 2; `--no-stage-under` leaves paths under that folder unstaged and reports them.

Covers: P01-12, P01-13, P01-14
Fixes: M4, M5, M13

Acceptance criteria:
- `clean --write` without `--class`, without `--list` or without `--list-sha256`, and `clean --write` with a wrong sha256 or with a list made with another minimum age, each leave a fixture tree unchanged and report why.
- A file that has a list row and that no rule keeps is deleted; its row in `CLEANUP-SUMMARY.md` holds its path, bytes, sha256, line count and commit, and `git show <commit>:<path>` in the fixture returns bytes with that sha256.
- A test commits one more matching file after the dry run, and a second test changes a listed file after the dry run; the real run deletes neither and reports the first as "not on the list" and the second as "changed since the dry run".
- A test adds, after the dry run, a tracked record that names a listed file; the real run keeps the file with the reference reason.
- Each fixture of the keep-rule tests of Task 7 is still present after `clean --write --class <name>` with a list file.
- A test makes the summary write fail (read-only folder) and a second test makes the read-back not find the row; both show the file not deleted and an error that names it.
- A direct test of the summary writer function gives it a file that holds a token-shaped string and shows that the row it writes does not contain the string.
- After a real run with `--stage` in a fixture repository, the deleted files and the summary files are staged, and an untracked file placed beside a deleted file before the run is still untracked.
- `uv run pytest tests/dev_archive/test_clean_write.py -v` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/dev_archive/clean.py:1

## Task 9: Produce the clean-up inventory, the reference search and the dry run

Depends on: Task 6, Task 8

Record the baseline of the Constraints first; it is taken after Task 6 is complete, so it already holds the staged packing or none. Then run `superclaude dev-archive clean --not-a-record <this package's artifacts folder> --list-out .dev/evidence/dev-archive/clean.list --hits-out .dev/evidence/dev-archive/clean-hits.tsv` on this repository. Write `./artifacts/t9-clean-dry-run.md`: per class its file-name pattern, the count and bytes of files that would be deleted, the count and bytes of files kept per keep reason, the twenty largest files that would be deleted with their sizes, the path and sha256 of the list file, and the before values of `git ls-files .dev | wc -l` and `du -sb .dev`. Write `./artifacts/t9-reference-search.md`: per class the exact search commands that were run and the archives that were read, the count of counted hits and of ignored hits, the count of files kept by a reference, the path, sha256 and row count of the hits file that holds every hit, and, as a sample only, the twenty largest kept-by-reference files each with one record that names it. Add a section "Other classes seen" that lists, with counts and bytes and without deleting or proposing a rule, the ten largest groups of tracked files under `.dev/` outside `.dev/tasks/` by file-name ending. This task changes no file outside `./artifacts/` and the spool folder. Then ask the coordinator, per class, with a `DECISION NEEDED:` block that names both summary files, the list file and its sha256, and offers delete or leave for each class.

Covers: P01-11, P01-14
Fixes: M3, M8, M12

Acceptance criteria:
- `./artifacts/t9-clean-dry-run.md` names each class with its pattern, the count and size to delete and the count and size kept per reason, and the path and sha256 of the list file, each with the command that produced it.
- `./artifacts/t9-reference-search.md` shows the search commands and, for each class, the counts of counted and ignored hits and the path, sha256 and row count of the hits file; the hits file exists in the spool folder with that sha256 and that row count.
- No file that the list file names is kept only because this package's own files name it: the summary states the count of ignored hits under this package's artifacts folder.
- The baseline check of the Constraints passes: the two recorded values are the same before and after the runs.
- The ask sent to the coordinator names both summary files and the list sha256 and offers, per class, delete or leave.

## Task 10: Run the real clean-up for each class that has a go

Depends on: Task 9

Stop and ask: for each class of Task 9, an answer must be recorded in `./artifacts/owner-answers.md` before that class is handled: either a go that names the class and the sha256 of the list file, or "leave".

A class answered "leave" is not run, and that completes it. When every class is answered "leave", this task is complete once `./artifacts/t10-clean-result.md` records the answers and that nothing was deleted.

Before any delete, record the baseline of the Constraints (N6). Then run the test files that mention `.dev` (the list of Task 6) and record the result in `./artifacts/t10-tests-before.md`. For each class with a go, run `superclaude dev-archive clean --class <name> --write --stage --not-a-record <this package's artifacts folder> --list .dev/evidence/dev-archive/clean.list --list-sha256 <the sha256 in the go>`, adding `--no-stage-under <folder>` for each folder the executor's launch rules forbid it to stage. Each run also writes its list of changed paths to the spool folder (the staging function of Task 2). Run the same test files again and record the result in `./artifacts/t10-tests-after.md`. For a test that passed before and fails after because it reads a deleted file, bring the file back with `git show <commit>:<path>` using the commit of its summary row, cancel its staged deletion with `git restore --staged -- <path>` (N2), add a line under its summary row that says the file was restored, add the path with the test's file and line to `EXTRA_KEEP`, and name it in the result.

Write `./artifacts/t10-clean-result.md`: the answers; per class the count and bytes of files deleted, the summary files written, the count kept per reason, the count left as "not on the list" or "changed since the dry run"; the exact paths left unstaged for the coordinator, if any; and the after values of `git ls-files .dev | wc -l` and `du -sb .dev` taken after staging. For three deleted files, or for every deleted file when fewer than three were deleted, show that `git show <commit>:<path>` with the commit from the summary row returns bytes with the recorded sha256.

Covers: P01-14
Fixes: M4, M5, M8, M10, M17, M19

Acceptance criteria:
- `./artifacts/owner-answers.md` holds, for every class, the question, the quoted answer and its date, and for a go the list sha256; no class without a go was run.
- Every deleted file has a row in the list file the go named and a row in a `CLEANUP-SUMMARY.md` of its folder; the history checks (three, or all deleted files when fewer) return the recorded sha256. When nothing was deleted, the result says so.
- The lists of changed paths of the runs hold no path under `.dev/tasks/`, none under `.dev/decide/shadow/` and none inside a frozen study; the result states those three counts, which are 0.
- `git status --porcelain=v1` shows no file as newly added other than `CLEANUP-SUMMARY` files and files of this package, compared with the state recorded at the start of this task.
- `./artifacts/t10-clean-result.md` holds the counts and bytes per class and the after values, with the commands, and names every path left for the coordinator to stage.
- No test that passed in `./artifacts/t10-tests-before.md` fails in `./artifacts/t10-tests-after.md` at the end of the task, and `uv run pytest tests/test_precommit_evidence_exclusions.py tests/dev_archive -v` passes.
- Every file brought back for a failing test is in the working tree, and `git diff --cached --name-status -- <its path>` shows no deletion (N2).

## Phase 4: Document

## Task 11: Write the usage page

Depends on: Task 8

Create `docs/developer-guide/dev-archive.md` and add it to `docs/developer-guide/documentation-index.md` next to the entry for `dev-archive-format.md` (line 37). The page shows each subcommand of `superclaude dev-archive` (`plan`, `pack`, `list`, `read`, `search`, `restore`, `clean`) with one example and says that the bare command is `plan`. It says which subcommands need `--write`, what `--remove-originals` adds, and that a real run needs the list file of its dry run and that file's sha256. It explains how to find a packed item (the per-week index, and `INDEX.tsv` for the seven older `.tgz` files) and restore it, how to get a deleted file back from history with the commit in `CLEANUP-SUMMARY.md`, the size rules (a part stays under 100 MB, an item is never split, an item larger than one part is skipped), the refused source folders, the skip and keep rules with their reason texts, what `--not-a-record` does, and two limits in plain words: the Read, Glob and Grep tools do not see inside an archive, and packing or deleting makes a checkout smaller but does not shrink the stored history of the repository. Add `tests/dev_archive/test_docs.py`, which fails when a subcommand that `superclaude dev-archive --help` lists is missing from the page.

Covers: P01-15

Acceptance criteria:
- `docs/developer-guide/dev-archive.md` documents the seven subcommands and the bare command, names the ones that need `--write` and the list file a real run needs, and holds the restore and the history recovery instructions and both limits.
- `docs/developer-guide/documentation-index.md` lists the page.
- `uv run pytest tests/dev_archive/test_docs.py -v` passes and fails when a subcommand name is removed from the page.
