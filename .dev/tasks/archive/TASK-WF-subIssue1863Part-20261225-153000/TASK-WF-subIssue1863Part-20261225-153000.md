---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-subIssue1863Part-20261225-153000
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Finding follow-ups experiment, part 1 of 8: row shapes, notes reader and draw (sub-issue 1863)

Source: ./source.md
Goal: The folder `.dev/eval-workspaces/exp-finding-followups/` holds `schema.py`, `notes.py`, their two test files and a generated `cases.json` that names 30 scored packages and 3 trial packages drawn without choice from the finished task packages at the pool commit, and the same command always writes the same bytes.

## Constraints

- Build only what `.dev/issues/1674/sub-issues/01-notes-reader-and-draw.md` (GitHub issue 1863) lists. That file is not part of the change. Nothing of parts 2 to 8: no issue lookup, no answering packets, no drafts, no collector, no reader packets, no scorer, no freeze, no `run.py`.
- All new code is in `.dev/eval-workspaces/exp-finding-followups/`. No file under `src/`, `tests/`, `.claude/` or any installed command, skill, agent or hook changes.
- The change holds files in three places only: `.dev/eval-workspaces/exp-finding-followups/`, `.dev/brainstorms/20261225-140602-finding-followups-experiment/` and `.dev/tasks/`. `.dev/issues/` is not one of them. Folders that are untracked today (`.dev/decisions/`, `.dev/reflect/`, `.dev/issues/`) are left alone: never staged, never deleted, never moved.
- Python standard library only. Git is called through `subprocess.run` with an argument list, never through a shell string. Every git call that prints paths passes `-c core.quotePath=false`. No network, no GitHub call, no model call.
- The pool commit is the constant `74166bceb2780e625b227a91e27f94e844af838e`. The notes files are read from the git tree of that commit (`git ls-tree`, `git show`), never from the working folder.
- Tests are written before the code they test and build a small made-up git repository in a pytest temporary directory; they never depend on this repository's history.
- The test command is `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and the lint command is `uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. `make test` and `make lint` do not cover this folder (`pyproject.toml` sets `testpaths = ["tests"]` and excludes `.dev/` from the linter unless the folder is named).
- The specification files `.dev/brainstorms/20261225-140602-finding-followups-experiment/merged-requirements.md` and `.dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md` are part of the same change as written; no task edits them.
- No generated file in the change exceeds 1,000 lines or 200,000 bytes. Code, tests, prompts and plan of the whole experiment (all 8 parts) together stay under 2,000 changed lines (merged requirements NFR-1); Task 4 records this part's share.
- `.dev/tasks/` is always staged. No task of this plan commits or pushes. The commit, and `uv run superclaude evidence check --range origin/integration...HEAD` before the push, belong to the submit step that follows this plan; that step stages the same three places again and repeats the scope check of Task 4 before it commits.

## Phase 1: Row shapes

## Task 1: Write `schema.py` with the six row shapes, and its tests

Create `.dev/eval-workspaces/exp-finding-followups/test_schema.py` first, then `.dev/eval-workspaces/exp-finding-followups/schema.py`, and a `.dev/eval-workspaces/exp-finding-followups/.gitignore` holding the one line `local/`.

`schema.py` holds one constant tuple of field names per row type, exactly as in section 4 of `.dev/brainstorms/20261225-140602-finding-followups-experiment/design-spec.md`:

- finding: `id, package, task, line, grade, text, path_raw, path, path_rule, lines, landing_commit, owner`
- issue: `number, title, state, body, url`
- answer: `finding_id, stage, answer, reason, fix_kind, commit, quote_path, quote, how, problem, consequence, same_as, issue_number, issue_quote, serious_list, serious_model, proof, final_answer, group_id`
- draft: `draft_id, stage, package, source_ids, title, problem, consequence, path, line, quote, owner, due, scan`
- rating: `item_id, stage, reader, kind, real, real_path, real_quote, worth_filing, serious, concern, trigger, serious_quote, repeats_issue, repeats_quote, secret_text, minutes, check_answer, check_quote, check_reason`
- usage: `call_id, stage, role, packet, requested_model, served_model, input_tokens, cache_read_tokens, cache_write_tokens, output_tokens, first_ts, last_ts, status`

It also holds one function `make_row(kind, /, **values)`. The row type `kind` is a position-only argument (the `/` in the signature), so a field that is itself called `kind`, as in the rating row, can be passed by name. The function returns a plain dictionary with every field of that row type in the fixed order (a field not given is the empty string) and raises `ValueError` naming the field when a key is not a field of that row type or the row type is unknown. Rows stay plain dictionaries; no class with behaviour.

Acceptance criteria:
- `make_row("finding", id="p/T1:2", grade="note")` returns a dictionary whose keys are the twelve finding fields in the listed order, with the empty string for the fields not given.
- `make_row("rating", kind="check", item_id="x")` returns a rating row whose `kind` field is `check`; the same call with `kind="rating"` gives `rating`.
- For each of the six row types, a test shows that `make_row` raises `ValueError` for a renamed field (for example `finding` with `landing` in place of `landing_commit`) and for an unknown row type.
- A test pins the six field tuples literally, so a later rename or reorder fails the test.
- `.dev/eval-workspaces/exp-finding-followups/.gitignore` exists with the line `local/`.
- `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` pass; the test file was created before `schema.py` (the first test run, saved as `./artifacts/t1-red.log`, fails on the missing module).

## Phase 2: Line parser

## Task 2: Parse the lines of one notes file into findings, skipped lines and unparsed lines

Depends on: Task 1

Create `.dev/eval-workspaces/exp-finding-followups/test_notes.py` first, then `.dev/eval-workspaces/exp-finding-followups/notes.py`. This task adds only the pure text functions of `notes.py`; they take the text of one notes file and call no git.

`parse_notes(text, package, task, notes_path)` returns three lists: findings, skipped lines and unparsed lines. The text is split on the newline character; a line is non-empty when it holds at least one character that is not white space.

- Line 1 of a notes file is the start commit; it is never a finding and is not counted in any list. An empty text and a text of one line give three empty lists.
- A later non-empty line is a finding when, after an optional tag of the form `A<k> r<k>-<j>` (two words, for example `A1 r1-1`) and an optional finding id, the next word is `medium`, `minor`, `note` or `low`, with or without a trailing colon and compared without regard to letter case. A finding id is exactly one word that holds at least one digit, with or without a trailing colon (for example `F1.1`, `N1`, `F12:`). A bracket directly after the grade, as in `medium (follow-up):`, is allowed and belongs to the text.
- A word without a digit is never a finding id. The real lines that read `advisory note ...`, `impl-note note ...` or `caveat note ...` after the tag are therefore unparsed, because the word after the tag is neither a finding id nor a grade.
- A line that starts with `superseded ` is skipped and counted as `superseded`. A dispute line is skipped and counted as `dispute`: its first word has the form `A<n>` and its second word is `dispute`, as in `A2 dispute (advice-2-a.md): F1.2 minor the reviewer misread the criterion` (the form the implement protocol documents in `~/.claude/skills/sc-implement-protocol/refs/qa.md`; no notes file at the pool commit holds one). The dispute check runs before the finding check.
- Every other non-empty line after line 1 is unparsed and is returned with the notes path and its line number.
- A finding is a `schema.make_row("finding", ...)` row. `id` is `<package>/<task>:<line number>`. `grade` is the lower-case grade word. `text` is the rest of the line after the grade word.
- `path_raw` and `lines` come from the first word of `text` that, after leading `(` and backtick characters and trailing `,`, `.`, `;`, `:`, `)` and backtick characters are stripped, has the form `<path>:<number>`, optionally followed by `-<number>` and by any number of further `,<number>` or `,<number>-<number>` groups. The path must contain a `/` or a `.`. `path_raw` is the path; `lines` is the first number or the first range. For `scripts/release_prep.py:64,306` that is `scripts/release_prep.py` and `64`. Both are the empty string when there is no such word. `path`, `path_rule`, `landing_commit` and `owner` stay empty in this task.

Real line forms to use in the tests (from notes files at the pool commit):
`A1 r1-1 F1.1 note src/superclaude/cli/asks/decision_commands.py:892 ac=scope n,n,n,n unlike answer, decided does not require ...` and `A1 r1-1 F1.4 minor src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1311 ac=scope n,n,n,n open design point ...`.

Acceptance criteria:
- The documented form above, `F1.1 note: some text`, `F1.1 medium (follow-up): some text` and `N1 note some text` each give one finding with the right grade, and `low` is accepted as a grade.
- `A1 r1-1 advisory note some text` is in the unparsed list and gives no finding.
- A line starting with `superseded ` is in the skipped list with the reason `superseded` and gives no finding.
- The line `A2 dispute (advice-2-a.md): F1.2 minor some reason` is in the skipped list with the reason `dispute` and gives no finding.
- The line `UNVERIFIED (as decided by the owner)` is in the unparsed list with its file and line number.
- An empty text and a text of one line each give three empty lists and no error.
- For a mixed file of at least eight lines that holds every line kind above and two empty lines, the number of findings plus skipped lines plus unparsed lines equals the number of non-empty lines after line 1, counted in the test itself from the raw text.
- `path_raw` is `src/superclaude/cli/asks/decision_commands.py` and `lines` is `892` for the first real form; a finding whose text holds `scripts/release_prep.py:64,306` gives `scripts/release_prep.py` and `64`; `(src/a.py:10-12).` gives `src/a.py` and `10-12`; a finding with no path gives two empty strings; `./artifacts/t21-gate-run1.log:301` keeps its leading `./` in `path_raw`.
- The finding id of a line 3 in task `T16` of package `TASK-WF-x-20261214-150147` is `TASK-WF-x-20261214-150147/T16:3`.
- The first test run, saved as `./artifacts/t2-red.log`, fails because `notes.py` does not exist; afterwards the test command and the lint command of the Constraints pass.

## Phase 3: Git facts

## Task 3: Read the notes files at a commit, find landing commits and resolve cited paths

Depends on: Task 2

Extend `.dev/eval-workspaces/exp-finding-followups/test_notes.py` first, then `.dev/eval-workspaces/exp-finding-followups/notes.py`. Every function takes the repository folder and the commit as arguments, so the tests can point them at a made-up repository built in a temporary directory with `git init`, `git commit` and merge commits (git called with argument lists and fixed author and committer dates through the environment of that call).

- `list_notes(repo, commit)`: the paths at that commit that match `.dev/tasks/done/<package>/artifacts/retries/<task>/notes.md`, sorted, from `git -c core.quotePath=false ls-tree -r --name-only`. The package and the task are taken from the path.
- `read_notes(repo, commit, path)`: the file text from `git show <commit>:<path>`.
- `landing_commit(repo, commit, path)`: the first-parent commit that added the file: the oldest commit of `git log --first-parent --diff-filter=A --format=%H <commit> -- <path>`. When a file was added inside a merged branch, the merge commit on the first-parent line is the answer. No such commit: the function returns the empty string and the caller drops the package from the pool and lists it.
- `commit_time(repo, commit)`: the committer time in whole seconds (`git show -s --format=%ct`).
- `landing_files(repo, landing)`: the files the landing commit changed on the first-parent line. When the commit has a parent: `git -c core.quotePath=false diff-tree --no-commit-id --name-only -r <landing>^1 <landing>` (two commits are named, so a merge commit is compared with its first parent only). When the commit has no parent (`git rev-list --parents -n 1 <landing>` prints one id): every file of that commit, from `git -c core.quotePath=false ls-tree -r --name-only <landing>`.
- `resolve_path(repo, commit, package, path_raw, landing)`: returns the resolved path and the name of the rule that matched. The rules, in order: (1) `package-relative`: `./x` is rewritten to `.dev/tasks/done/<package>/x`; (2) `todo-to-done`: a path starting with `.dev/tasks/to-do/` has that start replaced by `.dev/tasks/done/`; (3) `exact`: the path (after any rewrite) exists at the commit; (4) `unique-ending`: exactly one file at the commit ends with `/` plus the path; (5) `landing-touched`: several files end with it and exactly one of them is in `landing_files(repo, landing)`; (6) `unresolved`: the resolved path is the empty string. When a rewrite of rule 1 or 2 applied and the rewritten path exists, the rule name recorded is that of the rewrite; when the rewritten path does not exist, rules 4 to 6 are tried with the rewritten path. An empty `path_raw`, an absolute path and a path holding `..` give the empty path and the rule name `unresolved`.
- `load_findings(repo, commit)`: runs the parser of Task 2 on every notes file and fills `path`, `path_rule` and `landing_commit` of each finding. `path_rule` is always one of the six rule names; a finding with an empty `path_raw` has `path_rule` `unresolved`. `owner` stays empty; part 4 fills it.

Acceptance criteria:
- In the made-up repository, `list_notes` returns exactly the notes files and no other file of the same folders, and it reads the tree of the commit: a notes file added to the working folder but not committed is not returned.
- `landing_commit` returns the merge commit for a notes file that was added on a side branch and merged, and the adding commit for a file committed directly on the main line; a later commit that only edits the file does not change the answer.
- `landing_files` on a merge commit: the made-up repository has a side branch that adds a notes file and `x/util.py`; the main line then moves on with a commit that adds `y/util.py`; then the side branch is merged. `landing_files` of that merge commit holds `x/util.py` and does not hold `y/util.py`.
- Rule 5 on that same merge commit: `resolve_path` for `util.py` returns `x/util.py` with the rule name `landing-touched`.
- `landing_files` of the first commit of the made-up repository (a commit with no parent that adds a notes file) returns every file of that commit and raises no error, and `landing_commit` returns that commit for its notes file.
- One test per rule shows each of the six rule names with the expected resolved path; an empty path, an absolute path and a path with `..` each give the empty path and `unresolved`.
- `load_findings` returns findings whose `landing_commit` is a 40-character commit id and whose `path_rule` is one of the six names, never empty.
- No call in `notes.py` passes `shell=True`, and every git call is an argument list (a test reads the source text and asserts the string `shell=True` is absent).
- The new tests were run once before the code and failed (saved as `./artifacts/t3-red.log`); afterwards the test command and the lint command of the Constraints pass.

## Phase 4: Draw and cases file

## Task 4: Check the line counts, build the pool, draw the packages, cap the findings and write `cases.json`

Depends on: Task 3

Extend `.dev/eval-workspaces/exp-finding-followups/test_notes.py` first, then `.dev/eval-workspaces/exp-finding-followups/notes.py`, then generate `.dev/eval-workspaces/exp-finding-followups/cases.json` from this repository.

- Constants in `notes.py`: `POOL_COMMIT = "74166bceb2780e625b227a91e27f94e844af838e"`, `SEED = "1674"`, `AGE_FLOOR_DAYS = 7`, `CAP = 20`, `STAGE_SIZE = 15`, `PILOT_SIZE = 3`.
- Line check over every notes file (sub-issue acceptance check 3): `line_check(repo, commit)` runs first, before the pool is built and before the cap. For every path `list_notes` returns, it compares the number of findings plus skipped lines plus unparsed lines that `parse_notes` gives with a count taken from the raw text of `read_notes` by `raw_line_count(text)`, a function that does not call `parse_notes`: split on the newline character, drop line 1, count the lines with at least one character that is not white space. It returns the number of files checked, the totals of findings, skipped lines and unparsed lines, the list of every unparsed line of every notes file (notes path and line number) and the list of mismatching paths. `build_cases` raises an error that names the first mismatching path when that list is not empty; nothing is written.
- Landing date of a package: the latest `commit_time` among the landing commits of its notes files. Age in days: the pool commit's `commit_time` minus that, divided by 86,400, rounded down.
- Pool: packages with at least one parsed finding, whose every notes file has a landing commit, and whose age is at least 7 days. A package with a younger age goes to the list of packages the floor removed, with its age. A package with a notes file that has no landing commit goes to a separate list.
- Order: sort the pool by the hexadecimal `sha256(("1674:" + package name).encode("utf-8"))`, ascending. Packages 1 to 15 get the role `stage1`, 16 to 30 `stage2`, 31 to 33 `pilot`. A pool of fewer than 33 packages makes the function raise an error that names the pool size; nothing is written.
- Cap: in a drawn package with more than 20 findings, sort them by the hexadecimal `sha256(("1674:" + notes path + ":" + str(line number)).encode("utf-8"))`, ascending, keep the first 20 and list the others as "not assessed".
- Age groups: the number of kept findings of the 33 drawn packages whose package age is 7 to 13 days, 14 to 20 days, and 21 days or more.
- `build_cases(repo, commit)` returns the data; `write_cases(repo, commit, out_path)` writes it as JSON with sorted keys, the top-level keys one per line and each package of the `packages` list on one line, ending with a newline. Top-level keys: `age_floor_days`, `age_groups` (keys `7-13`, `14-20`, `21+`), `cap`, `line_check` (keys `files`, `findings`, `skipped`, `unparsed`, `mismatches`, all numbers), `no_landing_commit`, `packages`, `pool_commit`, `pool_size`, `removed_by_floor`, `seed`, `unparsed_all` (every unparsed line of every notes file at the commit, as pairs of notes path and line number, sorted). Each package entry: `package`, `role`, `order`, `landing_commit` (the latest one), `age_days`, `kept` (finding ids), `not_assessed` (finding ids), `unparsed` (pairs of notes path and line number, for this package), `skipped` (counts for `superseded` and `dispute`).
- Reading of sub-issue line 24 ("the unparsed lines"): `cases.json` lists them twice, for all notes files under `unparsed_all` and per drawn package under `unparsed`, so neither reading loses a line.
- Running the file as a script (`uv run python .dev/eval-workspaces/exp-finding-followups/notes.py`) writes `cases.json` beside it for the pool commit, from the repository the file is in, and prints one line with the pool size, the number of packages the floor removed and the five `line_check` numbers. It takes no arguments.

Acceptance criteria:
- `raw_line_count` gives 0 for an empty text and for a one-line text, and does not count lines that hold only spaces or tabs; a test reads the source of `raw_line_count` and asserts the name `parse_notes` is absent from it.
- In a made-up repository with three notes files, `line_check` reports 3 files, 0 mismatches and totals that equal the numbers the test computes itself; when the test replaces `parse_notes` with a version that drops one finding, `build_cases` raises the error naming the notes path.
- In a made-up repository with dated commits: a package that landed 6 days before the pool commit is left out and appears in `removed_by_floor`; one that landed exactly 7 days before is in the pool; a package with one notes file that landed 10 days before and one that landed 6 days before is left out.
- 25 findings in one package are capped to the same 20 on every run, and the other 5 are in `not_assessed`; a package with exactly 20 findings has an empty `not_assessed`.
- Packages aged 7, 14 and 21 days put their kept findings into the three age groups, one group each.
- The order of the drawn packages equals the order of the sha256 values computed in the test itself; the three roles hold 15, 15 and 3 packages with no package in two roles; a pool of 32 packages raises the error.
- Two calls of `write_cases` on the same repository give byte-identical files (the test compares the bytes).
- On this repository: `./artifacts/t4-cases-run.log` shows the script run twice with the same sha256 of `cases.json` both times and the printed line of each run. The `line_check` numbers in that line show every notes file at the pool commit checked (`files` equals the number of paths `list_notes` returns; a read-only count on 2026-12-25 found 784) and `mismatches` 0. `cases.json` holds 30 packages with a stage role and 3 with the role `pilot`. For each of the 33 packages, the number of `kept` plus `not_assessed` ids equals its number of findings (checked by a small assertion in the log, not by a new test). The file is under 1,000 lines and 200,000 bytes.
- The pool size and the number of packages removed by the floor are recorded in `./artifacts/t4-cases-run.log` (the requirements expect a pool of about 63 packages; a pool under 33 is a blocker to report, not something to work around).
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-finding-followups/notes.py:1
- The new tests were run once before the code and failed (saved as `./artifacts/t4-red.log`); afterwards `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` pass.
- Scope check of the change, after the tests and the lint pass: the three allowed places are staged by name with `git add .dev/eval-workspaces/exp-finding-followups/ .dev/brainstorms/20261225-140602-finding-followups-experiment/ .dev/tasks/` (never `git add -A`, never `git add .`). The output of `git -c core.quotePath=false diff --cached --merge-base origin/integration --name-only` is saved as the first part of `./artifacts/t4-scope.log`. The check passes only when that list is not empty and every line starts with `.dev/eval-workspaces/exp-finding-followups/`, `.dev/brainstorms/20261225-140602-finding-followups-experiment/` or `.dev/tasks/`. No line starts with `.dev/issues/`, `src/`, `tests/` or `.claude/`. Untracked folders that were not staged are neither read nor deleted.
- Size record, after the scope check: `./artifacts/t4-scope.log` also holds the output of `git diff --cached --merge-base origin/integration --numstat` and one line with the added plus removed lines of the `.py` files and the `.gitignore` under `.dev/eval-workspaces/exp-finding-followups/` plus the lines of this plan file. That sum is this part's share of the 2,000 changed-line limit of the whole experiment; a share above 2,000 is a blocker to report.
- Evidence check, after the size record: `uv run superclaude evidence check --staged` exits 0 and its output is saved as `./artifacts/t4-evidence.log`. Nothing is committed by this task.
