---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildSubIssue188-20261225-213306
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Counters for the "remove first" experiment: added lines, and earlier fixes to the same place (sub-issue 1887, second plan)

Source: ./source.md
Goal: The folder `.dev/eval-workspaces/exp-subtract-first/` holds a tested `size.py` (how many lines a version added) and `counter.py` (how often the same place was already fixed), and the command `counts` of `run.py` prints both figures for the 42 usable past cases listed in `frozen/snapshot-list.tsv`.

## Constraints

- The rules come from `.dev/issues/1670/sub-issues/02-size-and-same-place-counters.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: sections 5.6 and 5.8, requirement FR-12) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: section 4, and line 184 for the line limit). Read the cited section before building a task.
- New and changed files are only these, all under `.dev/eval-workspaces/exp-subtract-first/`: `size.py`, `counter.py`, `tests/test_size.py`, `tests/test_counter.py` (new) and `run.py`, `tests/test_cases.py` (changed). No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports from this folder.
- No model call anywhere in this plan.
- Reuse, do not rewrite: `git`, `kinds`, `ROOT` and `CODE` of `.dev/eval-workspaces/exp-subtract-first/cases.py` (lines 30, 35, 19 and 20). A test file is a file under a `tests/` folder; a code file ends in one of `cases.CODE` and is not under `tests/` (the rule `cases.census` already uses).
- Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Each test named in a task is written first and seen to fail before the code that makes it pass.
- Tests never read this repository's own history or review files: they build small folders, a small throwaway repository and small review files under pytest's `tmp_path`.
- How a test shows that nothing was written: it builds a mapping from every file path under the whole `tmp_path` (the `.git` folder of a throwaway repository included) to the sha256 of the file's content, once before the call and once after, and compares the two mappings. Between the two readings the test runs nothing but the call under test.
- `counter.py` is pure (specification section 5.8, FR-12): it imports nothing that starts a process, writes no file and runs no command; it only reads the review files it is given.
- `size.py` writes no file. It starts one read-only program, the git comparison by which the specification defines the count (section 5.6: the first column of `git diff --no-renames --numstat`). The sub-issue's acceptance check 3 says "Neither function writes a file or starts a process"; for `added_lines` that sentence and the specification's definition cannot both hold word for word. This plan keeps the git comparison, and Task 1 does not start before the coordinator's answer on this point is recorded.
- The replay does not call the counter. Nothing in this plan chooses a case, gates a run or changes `frozen/cases.json`, `frozen/snapshots.json` or `frozen/snapshot-list.tsv`.
- Never invent a figure: a case whose snapshot or review is missing is printed with the word `unknown` or `missing`, never with a number.
- Line limit (design line 184): only code files count against the limit of 1,300 lines for all eight parts; test lines are reported beside them. The folder holds 329 lines of code (`cases.py` 215, `run.py` 108, `conftest.py` 6) and 330 lines of tests after part 1. This part is expected to add about 180 lines of code and about 250 lines of tests; that expectation is not a stop rule. The stop rule is in Task 4.
- No value of the two open owner decisions (the pass rule and the model seats) is written anywhere in this part.
- A limit of the counter, printed under the table of Task 4 as one sentence (second review, M5): earlier fixes are only those recorded in `review-1.md` and the second-round repair files, so an edit with no repair file is not counted, and the next fix is read from `review-2.md`, not from the third attempt's brief.

## Phase 1: Lines added between two folders

## Task 1: Write `added_lines` in `size.py` for two folders

Create `.dev/eval-workspaces/exp-subtract-first/size.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_size.py`.

Before any code: the question "acceptance check 3 of sub-issue 1887 says no process is started, but the specification defines the added-line count by a git comparison; may `added_lines` start that one read-only comparison?" is put to the coordinator with the plan approval, and the answer is saved in `./artifacts/check3-answer.md`. If the answer is anything other than "the git comparison may stay", stop here and build nothing of this task.

`added_lines(start: Path, final: Path, exclude: list[str]) -> dict` (design section 4) compares the folder `start` with the folder `final` and returns a dict with exactly these keys: `total`, `code`, `tests`, `chars` (all whole numbers) and `files` (a sorted list of paths relative to `final`, with forward slashes).

Rules (specification section 5.6):

- The line figures are the first column of `git diff --no-index --no-renames --numstat -z <start> <final>`, summed over every file that exists in `final` and was created or changed. The command is started through `cases.git` (`cases.py` line 30). Its exit code 1 only means "the folders differ"; any other failure raises `ValueError` with the command's error text.
- A file with a `-` in the first column is binary: it is left out of every figure and of `files`.
- A path is left out when it matches one of the `exclude` patterns or lies under a `.git/` folder (a restored snapshot is a repository of its own). A pattern is matched against the whole relative path; `*` stands for any characters except `/`, and `**` for any characters (second review, M3). The experiment's own run records are left out this way: the caller names them in `exclude`.
- A delivered file under `.dev/` is counted like any other file. Test files are counted.
- A file that exists only in `start` (deleted in `final`) is not in `files` and adds nothing. A file with only removed lines is in `files` and adds zero.
- `tests` is the sum over files under a `tests/` folder; `code` is the sum over files that end in one of `cases.CODE` and are not under `tests/`; `total` is the sum over all counted files, so it can be larger than `code` plus `tests`.
- `chars` is the number of characters on the added lines of the counted files, line ends not counted. It is read from the same comparison with `-U0` instead of `--numstat`, hunk by hunk: the header `@@ -a,b +c,d @@` says how many removed and added lines follow, so a line of content that itself begins with `++` is not mistaken for a file header.

Keep the part that turns comparison output into the five figures in one helper that takes the list of `(added, path)` pairs, the added text per path and `exclude`, because Task 2 feeds it from a second source.

Acceptance criteria:
- `./artifacts/check3-answer.md` exists before `size.py` does and holds the coordinator's answer word for word, with the date and the id of the coordinator's message; the answer allows the git comparison.
- `tests/test_size.py` builds two small folders under `tmp_path` and shows: a new file is counted; a delivered file under `.dev/` is counted; a binary file is not counted and not listed; a file matched by an `exclude` pattern (a run record) is not counted and not listed; a file with only removed lines is listed and adds zero; a file deleted in `final` is not listed.
- A test shows that two identical folders give `total`, `code`, `tests` and `chars` of 0 and an empty `files` list.
- A test shows `code`, `tests` and `total` apart: one added line in `pkg/a.py`, two in `tests/test_a.py` and three in `notes.md` give `code` 1, `tests` 2 and `total` 6.
- A test shows that `chars` equals the summed length of the added lines, including for an added line whose text is `++ b/x`, and that the number of added lines read from the `-U0` output equals `total`.
- A test shows that a folder holding a `.git/` folder with changed files adds nothing for those files.
- A test shows that `added_lines` writes nothing, by the content comparison over the whole `tmp_path` that the Constraints describe.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes, and the failing-first run of these tests is saved as `./artifacts/t1-red.log`, the passing run as `./artifacts/t1-green.log`.

## Phase 2: Lines added between two saved snapshots

## Task 2: Add `added_between` to `size.py` for two snapshot ids

Depends on: Task 1

The past cases are kept as snapshot ids (tree ids) in this repository, and restoring 42 cases to folders would cost about 1 GiB each. So the table of Task 4 needs the same count straight from two snapshot ids. This function is not in the design; it is an addition that the plan approval names. Add to `.dev/eval-workspaces/exp-subtract-first/size.py`:

`added_between(repo: Path, start: str, final: str, exclude: list[str]) -> dict` returns the same dict as `added_lines`, for the two tree ids `start` and `final` in the repository `repo`. It starts `git diff --no-renames --numstat -z <start> <final>` (and the `-U0` form for `chars`) through `cases.git` and hands the result to the helper of Task 1, so both functions share every counting rule. A snapshot id that `cases.kinds(repo, [start, final])` (`cases.py` line 35) does not report as `tree` raises `ValueError` naming the id. Nothing is restored, checked out or written.

A changed submodule link is one line in this comparison's output and is counted as that one line; its path appears in `files`.

Acceptance criteria:
- A test in `tests/test_size.py` builds a small throwaway repository under `tmp_path` with two trees and the same file changes as the folder test of Task 1, and shows that `added_between` returns the same `total`, `code`, `tests`, `chars` and `files` as `added_lines` returns for the two folders.
- A test shows that an `exclude` pattern leaves a file out of `added_between` in the same way as out of `added_lines`.
- A test shows that an id that is not a tree in the repository raises `ValueError` naming that id.
- A test shows that the call writes nothing, by the content comparison over the whole `tmp_path` that the Constraints describe; the throwaway repository and its `.git` folder lie inside `tmp_path`, so they are inside the compared area, and the test runs no git command of its own between the two readings.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the failing-first run is saved as `./artifacts/t2-red.log`, the passing run as `./artifacts/t2-green.log`.

## Phase 3: Earlier fixes to the same place

## Task 3: Write `same_place`, `due` and `next_fix` in `counter.py`

Create `.dev/eval-workspaces/exp-subtract-first/counter.py` and `.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py`.

Words (specification section 5.8): a "fix" is one blocking finding sent to be fixed. A "place" is a file plus a fault family. In a review file or a repair file a blocking finding is one line that begins with the finding's id (for example `F16.2`) and holds `sev=blocking`, the file as `at=<path>:<line>` (the place uses the text before the first colon, so a line number, range or comma list is dropped; an absolute path gives `"unknown"`, second review, M4) and the family as `family=<name>`, for example `F16.2 sev=blocking trigger=B4 ac=T16.AC4 at=tests/review/test_x.py:529 anchor="..." chk=n,n,n,y family=committed-roles-in-test fix=...`. A line without `sev=blocking` is never a fix: a note line, and a status line (for example `F1.1 open`), add no fix.

The one counting rule: each file passed in `reviews` stands for one round of fixes that was sent, and a place gets one earlier fix for each file in which at least one blocking finding line names it. Two blocking findings for one place in one file are one fix. Finding ids are not compared between files.

`same_place(reviews: list[Path], trees: list[str | None], family: bool = True) -> dict` (design section 4; the third argument is an addition with a default, named in the plan approval). `reviews` are the files of the fixes already sent; the caller passes every path it expects, whether the file exists or not. `trees` is the task's chain of saved snapshot ids, with `None` for one that is missing. It returns `{(file, family): count}`. With `family=False` the family part of every place is the empty text, so the result counts per file whatever the family (the file-only count of specification section 5.8), by the same counting rule.

It returns the word `"unknown"` instead of a number in these cases, and only these:

- A file in `reviews` does not exist, `reviews` is empty, or an entry of `trees` is `None`: every place found in the readable files gets `"unknown"`, and the key `("", "")` is added with `"unknown"`, so that a result is never silently empty.
- A blocking finding has no `at=` field, or its `at=` path is absolute (second review, M4): handled like a missing file.
- With `family=True`, a blocking finding has no `family=` field: the key `(file, "")` gets `"unknown"`, and so does every other place in the same file, because the finding may belong to any of them. With `family=False` a missing `family=` field changes nothing.

`due(counts: dict) -> list[tuple]` returns, sorted, the places whose count is exactly 2: the next fix to such a place would be its third. A place with a count of 3 or more has already had its third fix and is not returned; a place whose value is `"unknown"` is never returned.

`next_fix(review: Path, earlier: list[Path], family: bool = True)` (an addition, named in the plan approval) returns the set of places that the next round of fixes names, or the word `"unknown"`. `review` is the review file whose open blocking findings are about to be sent; `earlier` are the first review file and the repair files of the second round. A status line is a line that begins with a finding's id and then `open`, `regressed` or `resolved`; text may follow (second review, M2). Status lines are used by id, inside this one task only:

- every blocking finding line in `review` belongs to the next fix, whatever status lines the file holds (finding M1: a `resolved` line may have been appended after the replayed moment);
- an id that `review` marks `open` or `regressed` and gives no finding line is looked up by its exact id in `earlier`: a blocking finding line there belongs to the next fix, also when `review` holds a later `resolved` line for it, and an id with no finding line anywhere gives `"unknown"` (second review, M2).

The result is `"unknown"` when `review` does not exist, or when a line that belongs to the next fix has no `at=` field, has an absolute `at=` path (second review, M4), or (with `family=True`) has no `family=` field.

`counter.py` imports only `re` and `pathlib` (and `__future__`). It reads the given files with `Path.read_text(errors="replace")` and does nothing else outside memory.

Acceptance criteria:
- A test with small review files under `tmp_path`, each with a blocking finding for the same file and family, shows: with two files `same_place` gives 2 for the place and `due` returns it (the next fix would be the third); with one file it gives 1 and `due` returns nothing (not due on the second); with three files it gives 3 and `due` does not return the place.
- A test with three files that name three different places (one file with two families, and another file) shows a count of 1 for each and an empty `due`.
- A test shows that two blocking findings for one place inside one file count as one fix, and that a line with `sev=minor`, a note line and the status lines `F1.1 open` and `F1.1 resolved` add nothing.
- A test shows `"unknown"`: for a finding without `family=` (another place in the same file is `"unknown"` too, and a place in a different file keeps its number); for a path that does not exist; for an empty `reviews` list; and for a `None` in `trees`. In each case `due` returns nothing for the unknown places, also when one of them would have a count of 2.
- A test shows that the line number is not part of the place: `at=a.py:10`, `at=a.py:99`, `at=a.py:128-134` and `at=a.py:157,162` with the same family are one place, and an `at=` with an absolute path gives `"unknown"` (second review, M4).
- A test shows `family=False`: two files that name `a.py` with two different families give `{("a.py", ""): 2}`, and a finding without `family=` does not give `"unknown"`.
- Tests show `next_fix` for the three shapes of a second round. A failed repair: the repair file holds finding `F3.1` for a place and the review holds `F3.1 open`; the place is in the result. A repair that passed: the repair file holds finding `F2.1` and the review holds only the status line `F2.1 resolved`; the place is not in the result. An appended status (finding M1): the review holds the finding line of `F4.1` and then the line `F4.1 resolved`; the place is in the result. A status line only (second review, M2): `F5.1 regressed (see notes)` with the finding line of `F5.1` in the first review file puts its place in the result; `F6.1 open` then `F6.1 resolved` does the same; a marked id found in no file gives `"unknown"`. Two open findings in one review for two places: both places are in the result. A missing review file gives `"unknown"`.
- A test reads the source text of `counter.py` and shows it holds no `import subprocess`, no `import os`, no `open(` and no `write_text`; and a test shows that calls of `same_place`, `due` and `next_fix` write nothing, by the content comparison over the whole `tmp_path` that the Constraints describe.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the failing-first run is saved as `./artifacts/t3-red.log`, the passing run as `./artifacts/t3-green.log`.

## Phase 4: The table over the past cases

## Task 4: Add the `counts` command to `run.py` and print the table

Depends on: Task 2, Task 3

Change `.dev/eval-workspaces/exp-subtract-first/run.py`: add `counts(root: Path = cases.ROOT, frozen: Path = HERE / "frozen") -> int` and the command `counts` in `main` (line 94), next to `prepare` and `save`, which stay as they are. Add the command's tests to `.dev/eval-workspaces/exp-subtract-first/tests/test_counter.py` and extend `test_help_lists_the_commands` in `.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py` (line 327) to expect `counts` too.

Input. `counts` reads `<frozen>/snapshot-list.tsv`: tab-separated text whose first line is the header `package`, `task`, `start_tree`, `failed_tree`, `accepted_tree`, followed by one line per usable past case (42 today). `task` is a bare number; a snapshot that was never saved is the word `none`. It also reads `<frozen>/cases.json` and marks a row as drawn when `<package>/T<task>` is a key under `cases`. When either file is absent, or a line of the list does not have five fields, the command prints a clear message on the error stream, prints no table and returns 2.

The moment the counter answers for. A past case is replayed at its third attempt, which sees attempts 1 and 2 only (`cases.py` lines 214 and 215). So for each row:

- The task's review folder is `<root>/.dev/tasks/<where>/<package>/artifacts/retries/T<task>/`, where `<where>` is the first of `done`, `to-do` and `archive` under which the folder `<package>` exists. When none exists the row's counter figures are `unknown`.
- The fixes already sent at that moment are `review-1.md` (the fix sent after the first attempt) and every file in the folder named `repair-2-<digits>.md` (a repair sent during the second round), in that order. `review-1.md` is always passed to `counter.same_place`, whether it exists or not.
- The next fix, the one the third attempt receives, is `counter.next_fix(<folder>/review-2.md, [<folder>/review-1.md, <the repair-2 files>])` (second review, M2).
- Nothing else in the folder is read: not `review-3.md` or later, not `repair-3-<digits>.md` or later, and no file of another name. Those were written after the replayed moment or are not fixes. A second-round repair that passed cannot be counted twice here: a listed case has a third attempt (`cases.py` line 51), and a passed repair ends the task in attempt 2 (second review, M6).
- `trees` is the row's start, failed and accepted snapshot, each replaced by `None` when it is the word `none` or when `cases.kinds` does not report it as `tree`.

Added lines. Past cases are counted with one closed exclude list, kept as the constant `PAST` in `run.py`. These are the records the building run itself wrote, not work the task delivered:

- `.dev/tasks/*/*/progress.md` (the run's ledger);
- `.dev/tasks/*/*/artifacts/retries/**` (review, repair, prompt and attempt files, and the briefs that sit flat beside the task folders);
- `.dev/tasks/*/*/artifacts/diffs/**`, `.dev/tasks/*/*/artifacts/review-diffs/**` and `.dev/tasks/*/*/artifacts/superseded-prompts/**` (the diffs and prompts the run saved for its reviewers);
- `.dev/tasks/*/*/artifacts/codegraph.md` (the run's code lookup note);
- `.dev/decisions/**` (the decision ledger the run appends to).

The first `*` after `.dev/tasks/` is `done`, `to-do` or `archive` and the second is the package folder, so the ledger and the code lookup note are left out only directly inside a package (second review, M3).

Every other file is counted, including delivered files under `.dev/` such as files under `.dev/issues/` and the evidence files a task wrote into its package's `artifacts/` folder.

Output. One row per line of the list, in the list's order, with these columns:

- the case id `<package>/T<task>`, and `drawn` or `-`;
- "after the failed second attempt": lines added from the start snapshot to the failed snapshot, as `total` (`code`/`tests`) from `size.added_between(root, start, failed, PAST)`, or `missing` when one of the two snapshots is missing;
- "accepted version": the same from the start snapshot to the accepted snapshot, or `missing`;
- "same place": the highest count in the result of `counter.same_place`, `0` when the result is empty, or `unknown` when the result holds an `"unknown"`;
- "due": the number of places that `counter.due` returns and that the next fix names again, or `unknown` when the same-place result or the next fix is `"unknown"`;
- "past third": the number of places whose count is 3 or more, or `unknown`;
- "file only": the same-place figure and the due figure once more with `family=False`, written as `<highest>/<due>`, or `unknown`;
- "note": the reason for every `missing` or `unknown` in the row (for example `failed snapshot none`, `review-1.md missing`, `review-2.md missing`, `finding without family=`, `no review folder`), else empty.

After the rows the command prints one summary line: the number of rows; how many have a known same-place result and, of those, how many have a due figure of 1 or more; and the same two numbers for the file-only count. The limit sentence of the Constraints follows the summary line (second review, M5). The command writes no file and returns 0.

Then run the command once in this checkout and keep its output as evidence. The run only reads objects and files; it starts no model.

Acceptance criteria:
- A test in `tests/test_counter.py` builds a throwaway repository under `tmp_path` with a `frozen` folder (a list of two cases and a `cases.json` that holds the first one) and review files for the first case, and shows that `run.counts(repo, frozen)` returns 0 and that the first row holds the case id, the mark `drawn`, the expected added-line figures for both snapshots, the expected same-place count, the due figure, the past-third figure and the file-only figures; the second row holds the mark `-`.
- A test shows the exclude list at work: the accepted snapshot of the case adds lines to `.dev/tasks/to-do/<package>/progress.md`, to a file under `.dev/tasks/to-do/<package>/artifacts/retries/`, to the brief `.dev/tasks/to-do/<package>/artifacts/retries/T1_brief-3.md`, to a file two levels below `artifacts/retries/` there, and to the delivered files `.dev/issues/9/note.md` and `artifacts/evidence/progress.md` of the same package; only the lines of the two delivered files are in the printed total (second review, M3).
- A test shows that a row whose accepted snapshot is the word `none` prints `missing` for that figure and `unknown` for the counter figures, names the reason in the note column, and that the command still returns 0 and prints the other rows.
- A test shows a missing earlier review: the folder holds `review-2.md` but no `review-1.md`; the same-place figure is `unknown`, not a number, and the note names `review-1.md`. A second case of the same test has no `review-2.md`: the due figure is `unknown`.
- A test shows the repair shapes in the table. A failed repair (`review-1.md` and `repair-2-1.md` name one place, `review-2.md` holds the status line `open` for the repaired finding): same place 2, due 1. A repair that passed (finding M1: the same files, but `review-2.md` holds only the `resolved` status line for the repaired finding and no blocking finding line): same place 2, due 0.
- A test shows that files of other names and of later rounds change nothing: adding `prompt-1-1.md`, `review-3.md` and `repair-3-1.md`, each with a blocking finding line for the same place, leaves the row exactly as it was.
- A test shows that an absent `snapshot-list.tsv`, and likewise an absent `cases.json`, gives the return value 2, a message on the error stream and no table.
- A test shows that `run.counts` writes nothing, by the content comparison over the whole `tmp_path` that the Constraints describe; the throwaway repository with its `.git` folder is inside the compared area.
- `test_help_lists_the_commands` passes with `counts` in the expected set, and the existing tests of `prepare` and `save` in `tests/test_cases.py` still pass unchanged.
- `uv run python .dev/eval-workspaces/exp-subtract-first/run.py counts` is run in this checkout; its full output is saved as `./artifacts/t4-table.log` and shows one row for each of the 42 lines of `frozen/snapshot-list.tsv` plus the summary line and the limit sentence (second review, M5). A figure that prints `missing` or `unknown` is left as it is, not repaired.
- `./artifacts/t4-lines.log` holds the line counts (`wc -l`) of `cases.py`, `run.py`, `size.py`, `counter.py` and `conftest.py` (the code files) and of `tests/test_cases.py`, `tests/test_size.py` and `tests/test_counter.py` (the test files), with one total for code and one for the whole folder. The code total is compared with 1,300 in that file. If the code total is above 1,300, this task is not complete: stop and ask the coordinator how to cut, and commit nothing.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes; the failing-first run is saved as `./artifacts/t4-red.log`, the passing run as `./artifacts/t4-green.log`.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-subtract-first/run.py:94
