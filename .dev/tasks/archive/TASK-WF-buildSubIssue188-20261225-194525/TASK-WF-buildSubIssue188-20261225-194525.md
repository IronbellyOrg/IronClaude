---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildSubIssue188-20261225-194525
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Counters for the "remove first" experiment: added lines, and earlier fixes to the same place (sub-issue 1887)

Source: ./source.md
Goal: The folder `.dev/eval-workspaces/exp-subtract-first/` holds a tested `size.py` (how many lines a version added) and `counter.py` (how often the same place was already fixed), and the command `counts` of `run.py` prints both figures for the past cases listed in `frozen/cases.json`.

## Constraints

- The rules come from `.dev/issues/1670/sub-issues/02-size-and-same-place-counters.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: sections 5.6 and 5.8, requirement FR-12, deliverable 2 in section 11) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: section 4). Read the cited section before building a task.
- New and changed files are only these, all under `.dev/eval-workspaces/exp-subtract-first/`: `size.py`, `counter.py`, `tests/test_size.py`, `tests/test_counter.py` (new) and `run.py`, `tests/test_cases.py` (changed). No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports from this folder and this repository's package.
- No model call anywhere in this plan.
- Reuse, do not rewrite: `git`, `kinds`, `ROOT`, `CODE` and `ROLES` of `.dev/eval-workspaces/exp-subtract-first/cases.py` (lines 30, 35, 19, 20 and 21). The rule for what is a test file and what is a code file is the one `cases.census` already uses (`cases.py` lines 71 and 72): a test file is under `tests/`; a code file ends in one of `cases.CODE` and is not under `tests/`.
- Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Each test named in a task is written first and seen to fail before the code that makes it pass.
- Tests never read this repository's own history or review files: they build small folders, a small throwaway repository and small review files under pytest's `tmp_path`.
- `counter.py` is pure (specification section 5.8, FR-12): it imports nothing that starts a process, writes no file and runs no command; it only reads the review files it is given. `size.py` writes no file; it starts only the read-only comparison command that the specification names (section 5.6: the first column of `git diff --no-renames --numstat`). This is how the plan reads the sub-issue's acceptance check "Neither function writes a file or starts a process": it holds in full for `same_place` and `due`, and for `added_lines` it means no file is written and nothing but that read-only comparison is started.
- The replay does not call the counter. Nothing in this plan chooses a case, gates a run or changes `frozen/cases.json`, `frozen/snapshots.json` or `frozen/snapshot-list.tsv`.
- Never invent a figure: a case whose snapshot or review is missing is printed with the word `unknown` or `missing`, never with a number.
- Keep the code small. The experiment folder holds 329 lines of code and 330 lines of tests after part 1, against the specification's limit of 1,300 for all eight parts (NFR-1). This part aims at no more than 120 lines of code and 130 lines of tests, and Task 4 records the real counts.
- No value of the two open owner decisions (the pass rule and the model seats) is written anywhere in this part.

## Phase 1: Lines added between two folders

## Task 1: Write `added_lines` in `size.py` for two folders

Create `.dev/eval-workspaces/exp-subtract-first/size.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_size.py`.

`added_lines(start: Path, final: Path, exclude: list[str]) -> dict` (design section 4) compares the folder `start` with the folder `final` and returns a dict with exactly these keys: `total`, `code`, `tests`, `chars` (all whole numbers) and `files` (a sorted list of paths relative to `final`, with forward slashes).

Rules (specification section 5.6):

- The line figures are the first column of `git diff --no-index --no-renames --numstat -z <start> <final>`, summed over every file that exists in `final` and was created or changed. The command is started through `cases.git` (`cases.py` line 30). Its exit code 1 only means "the folders differ"; any other failure raises `ValueError` with the command's error text.
- A file with a `-` in the first column is binary: it is left out of every figure and of `files`.
- A path is left out when it matches one of the `exclude` patterns (`fnmatch` against the relative path) or lies under a `.git/` folder (a restored snapshot is a repository of its own). The experiment's own run records are left out this way: the caller names them in `exclude`.
- A delivered file under `.dev/` is counted like any other file. Test files are counted.
- A file that exists only in `start` (deleted in `final`) is not in `files` and adds nothing. A file with only removed lines is in `files` and adds zero.
- `tests` is the sum over files under `tests/`; `code` is the sum over files that end in one of `cases.CODE` and are not under `tests/`; `total` is the sum over all counted files, so it can be larger than `code` plus `tests`.
- `chars` is the number of characters on the added lines of the counted files, line ends not counted. It is read from the same comparison with `-U0` instead of `--numstat`, hunk by hunk: the header `@@ -a,b +c,d @@` says how many removed and added lines follow, so a line of content that itself begins with `++` is not mistaken for a file header.

Keep the part that turns comparison output into the five figures in one helper that takes the list of `(added, path)` pairs, the added text per path and `exclude`, because Task 2 feeds it from a second source.

Acceptance criteria:
- `tests/test_size.py` builds two small folders under `tmp_path` and shows: a new file is counted; a delivered file under `.dev/` is counted; a binary file is not counted and not listed; a file matched by an `exclude` pattern (a run record) is not counted and not listed; a file with only removed lines is listed and adds zero; a file deleted in `final` is not listed.
- A test shows that two identical folders give `total`, `code`, `tests` and `chars` of 0 and an empty `files` list.
- A test shows `code`, `tests` and `total` apart: one added line in `pkg/a.py`, two in `tests/test_a.py` and three in `notes.md` give `code` 1, `tests` 2 and `total` 6.
- A test shows that `chars` equals the summed length of the added lines, including for an added line whose text is `++ b/x`, and that the number of added lines read from the `-U0` output equals `total`.
- A test shows that a folder holding a `.git/` folder with changed files adds nothing for those files.
- `added_lines` writes no file: a test compares the listing of `tmp_path` before and after the call.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes, and the failing-first run of these tests is saved as `./artifacts/t1-red.log`, the passing run as `./artifacts/t1-green.log`.

## Phase 2: Lines added between two saved snapshots

## Task 2: Add `added_between` to `size.py` for two snapshot ids

Depends on: Task 1

The past cases are kept as snapshot ids (tree ids) in this repository, and restoring 22 cases to folders would cost about 1 GiB each. So the table of Task 4 needs the same count straight from two snapshot ids. Add to `.dev/eval-workspaces/exp-subtract-first/size.py`:

`added_between(repo: Path, start: str, final: str, exclude: list[str]) -> dict` returns the same dict as `added_lines`, for the two tree ids `start` and `final` in the repository `repo`. It starts `git diff --no-renames --numstat -z <start> <final>` (and the `-U0` form for `chars`) through `cases.git` and hands the result to the helper of Task 1, so both functions share every counting rule. A snapshot id that `cases.kinds(repo, [start, final])` (`cases.py` line 35) does not report as `tree` raises `ValueError` naming the id. Nothing is restored, checked out or written.

A changed submodule link is one line in this comparison's output and is counted as that one line; its path appears in `files`.

Acceptance criteria:
- A test in `tests/test_size.py` builds a small throwaway repository under `tmp_path` with two trees and the same file changes as the folder test of Task 1, and shows that `added_between` returns the same `total`, `code`, `tests`, `chars` and `files` as `added_lines` returns for the two folders.
- A test shows that an id that is not a tree in the repository raises `ValueError` naming that id.
- A test shows that the call leaves the throwaway repository unchanged: the output of `git status --porcelain` and the list of refs are equal before and after.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the failing-first run is saved as `./artifacts/t2-red.log`, the passing run as `./artifacts/t2-green.log`.

## Phase 3: Earlier fixes to the same place

## Task 3: Write `same_place` and `due` in `counter.py`

Create `.dev/eval-workspaces/exp-subtract-first/counter.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py`.

Words (specification section 5.8): a "fix" is one blocking finding sent to be fixed. A "place" is a file plus a fault family. In a review file a blocking finding is one line that holds `sev=blocking`, the file as `at=<path>:<line>` (the place uses the path without the line number) and the family as `family=<name>`, for example `F16.2 sev=blocking trigger=B4 ac=T16.AC4 at=tests/review/test_x.py:529 anchor="..." chk=n,n,n,y family=committed-roles-in-test fix=...`. Lines without `sev=blocking` are not fixes.

`same_place(reviews: list[Path], trees: list[str | None]) -> dict` (design section 4). `reviews` are the task's review files in the order the fixes were sent (the caller orders them: `review-1.md`, then a `repair-2-*.md` file if there is one, then `review-2.md`, and so on). `trees` is the task's chain of saved snapshot ids, with `None` for one that is missing. It returns `{(file, family): count}`, where `count` is the number of fixes already sent for that place: one per review file in which at least one blocking finding names the place.

It returns the word `"unknown"` instead of a number in these cases, and only these:

- A review file in `reviews` does not exist, `reviews` is empty, or an entry of `trees` is `None`: every place found in the readable files gets `"unknown"`, and the key `("", "")` is added with `"unknown"`, so that a result is never silently empty.
- A blocking finding has no `family=` field: the key `(file, "")` gets `"unknown"`, and so does every other place in the same file, because the finding may belong to any of them.
- A blocking finding has no `at=` field: handled like a missing review file.

`due(counts: dict) -> list[tuple]` returns, sorted, the places whose count is 2 or more: the next fix to such a place would be its third or a later one. A place whose value is `"unknown"` is never returned.

`counter.py` imports only `re` and `pathlib` (and `__future__`). It reads the given files with `Path.read_text(errors="replace")` and does nothing else outside memory.

Acceptance criteria:
- A test with three small review files under `tmp_path`, each with a blocking finding for the same file and family, shows: after the first two files `same_place` gives 2 for the place and `due` returns it (the next fix would be the third); after the first file alone it gives 1 and `due` returns nothing (not due on the second).
- A test with three review files that name three different places (same file with two families, and another file) shows a count of 1 for each and an empty `due`.
- A test shows that two blocking findings for one place inside one review file count as one fix, and that a line with `sev=minor` is not counted.
- A test shows `"unknown"`: for a finding without `family=` (its file's places are all `"unknown"`); for a review path that does not exist; for an empty `reviews` list; and for a `None` in `trees`. In each case `due` returns nothing, also when another place would have a count of 2.
- A test shows that the line number is not part of the place: `at=a.py:10` and `at=a.py:99` with the same family are one place.
- A test reads the source text of `counter.py` and shows it holds no `import subprocess`, no `import os`, no `open(` in write mode and no `write_text`; and a test shows the listing of `tmp_path` is the same before and after a call.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the failing-first run is saved as `./artifacts/t3-red.log`, the passing run as `./artifacts/t3-green.log`.

## Phase 4: The table over the past cases

## Task 4: Add the `counts` command to `run.py` and print the table

Depends on: Task 2, Task 3

Change `.dev/eval-workspaces/exp-subtract-first/run.py`: add `counts(root: Path = cases.ROOT, frozen: Path = HERE / "frozen") -> int` and the command `counts` in `main` (line 94), next to `prepare` and `save`, which stay as they are. Add the command's test to `.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py` and extend `test_help_lists_the_commands` in `.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py` (line 327) to expect `counts` too.

`counts` reads `frozen/cases.json` and, for every case under its key `cases` (22 today), in the file's order, prints one row. The columns:

- the case id;
- lines added by the failed third attempt and by the accepted version, each as `total` (`code`/`tests`) from `size.added_between(root, start, failed, [])` and `size.added_between(root, start, accepted, [])`; a snapshot that is not in the repository prints `missing` for that figure;
- the same-place result from `counter.same_place`: the highest count over all places, or `unknown`;
- `due` followed by the number of places `counter.due` returns, or `-` when none;
- the file-only count, for information (specification section 5.8): the highest number of review files that hold a blocking finding for one file, whatever the family, or `unknown` when the same-place result holds an `"unknown"`.

The review files of a case are the files named `review-<n>.md` and `repair-<n>-<j>.md` in `<root>/.dev/tasks/done/<package>/artifacts/retries/T<task>/` (or the same path under `.dev/tasks/to-do/`), ordered by `<n>`, and for the same `<n>` the `repair-` files before the `review-` file: `review-1.md`, `repair-2-1.md`, `review-2.md`, `repair-3-1.md`, `review-3.md`. Files with other names in that folder are not read. The chain of snapshots passed as `trees` is the case's `start`, `failed` and `accepted` ids, each replaced by `None` when `cases.kinds` does not report it as `tree`.

After the rows the command prints one summary line: the number of cases, how many have a known same-place result, and how many of those have at least one due place. It writes no file and returns 0; it returns 2 with a clear message on the error stream when `frozen/cases.json` is absent.

Then run the command once in this checkout and keep its output as evidence. The run only reads objects and files; it starts no model.

Acceptance criteria:
- A test in `tests/test_counter.py` builds a throwaway repository under `tmp_path` with one case (three trees, a `frozen/cases.json`, and review files in the case's retries folder) and shows that `run.counts(repo, frozen)` returns 0 and that the printed row holds the case id, the expected added-line figures for the failed and the accepted snapshot, the expected same-place count, the due figure and the file-only count.
- A test shows that a case whose accepted snapshot id is not in the repository prints `missing` for that figure and `unknown` for the same-place result, and that the command still returns 0 and prints the other cases.
- A test shows the order of the review files: with `review-1.md`, `repair-2-1.md` and `review-2.md` naming one place, the row shows a count of 3 and that place as due; a file named `prompt-1-1.md` with a blocking finding line in the same folder changes nothing.
- A test shows that `run.counts` writes nothing: the listing of the throwaway `frozen` folder is the same before and after.
- `test_help_lists_the_commands` passes with `counts` in the expected set, and the existing tests of `prepare` and `save` in `tests/test_cases.py` still pass unchanged.
- `uv run python .dev/eval-workspaces/exp-subtract-first/run.py counts` is run in this checkout; its full output is saved as `./artifacts/t4-table.log` and shows one row for each of the 22 cases of `frozen/cases.json` plus the summary line. A figure that prints `missing` or `unknown` is left as it is and named in `./artifacts/t4-table.log`'s last lines, not repaired.
- `./artifacts/t4-lines.log` holds the line counts (`wc -l`) of `size.py`, `counter.py`, `run.py`, `cases.py`, `tests/test_size.py`, `tests/test_counter.py` and `tests/test_cases.py`, with the totals for code and for tests, so the limit of 1,300 lines (NFR-1) can be followed.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the failing-first run is saved as `./artifacts/t4-red.log`, the passing run as `./artifacts/t4-green.log`.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-subtract-first/run.py:1
