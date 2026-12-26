---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-subIssue1864Part-20261225-210849
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Finding follow-ups experiment, part 2 of 8: issue snapshot, shortlist and quote check (sub-issue 1864)

Source: ./source.md
Goal: The folder `.dev/eval-workspaces/exp-finding-followups/` holds `issues.py` and `test_issues.py`. `issues.py` can read the issue list of `IronbellyOrg/IronClaude` once, save it as a snapshot, an index and one file per issue, give every finding the same 5 best issues on every run, check a quote against an issue, and say whether made-up findings that paraphrase an issue find it.

## Constraints

- Build only what `.dev/issues/1674/sub-issues/02-issue-snapshot-and-shortlist.md` (GitHub issue 1864) lists. That file is not part of the change. Nothing of parts 3 to 8: no answering packet, no proof check, no draft, no collector, no reader packet, no scorer, no freeze, no export, no `run.py`.
- The two new files are `.dev/eval-workspaces/exp-finding-followups/issues.py` and `.dev/eval-workspaces/exp-finding-followups/test_issues.py`. `schema.py`, `notes.py`, their tests, `cases.json` and `.gitignore` in that folder are not edited. No file under `src/`, `tests/`, `.claude/` or any installed command, skill, agent or hook changes.
- The change holds files in two places only: `.dev/eval-workspaces/exp-finding-followups/` and `.dev/tasks/`. Folders that are untracked today (`.dev/decisions/`, `.dev/reflect/`, `.dev/issues/`, the other files of the brainstorm folder) are left alone: never staged, never deleted, never moved.
- Python standard library only. `gh` is called through an injected runner whose default is `subprocess.run`, with an argument list, never through a shell string. The code holds exactly one `gh` argument list, the read-only one below, and no GitHub write.
- The real read of the issue list is NOT run in this part: the experiment takes it once, before the freeze, in part 7 (merged requirements section 2.4, "one read-only snapshot before the freeze"). Every test passes a made-up runner, so no test touches the network, GitHub or a model.
- Tests are written before the code they test, use made-up issues, and write only into a pytest temporary directory, never into `local/`.
- Issue rows are built with `schema.make_row("issue", ...)` of part 1 (fields `number, title, state, body, url`).
- The test command is `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and the lint command is `uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. `make test` and `make lint` do not cover this folder.
- Size: code, tests, prompts and plan of the whole experiment stay under 2,000 changed lines (merged requirements NFR-1). Part 1 recorded 1,047 (899 lines of code and tests plus its 148-line plan file). This part aims at no more than 260 lines for `issues.py` plus `test_issues.py`; Task 4 records the real number.
- `.dev/tasks/` is always staged. No task of this plan commits or pushes; the commit and `uv run superclaude evidence check --range origin/integration...HEAD` belong to the submit step after this plan.

## Phase 1: The one read

## Task 1: Read the issue list through one `gh` argument list and stop on a cut or failed read

Create `.dev/eval-workspaces/exp-finding-followups/test_issues.py` first, then `.dev/eval-workspaces/exp-finding-followups/issues.py`.

- Constants: `GH_ARGS = ["gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all", "--limit", "5000", "--json", "number,title,state,body,url"]` and `LIMIT = 5000`.
- `fetch(run=subprocess.run)` calls `run(GH_ARGS, capture_output=True, text=True)` once and returns the issues as `schema.make_row("issue", ...)` rows sorted by issue number, built from the five fields only.
- It raises `RuntimeError` with a message that says why, and returns nothing, when: the return code is not 0; the output is not JSON; the JSON is not a list; an element is not an object or lacks one of the five fields; the list holds `LIMIT` rows or more (the list may be cut short). An empty list is a valid reply only when the return code is 0 and the output is the JSON text `[]`.
- A made-up runner in the tests is a function that returns an object with `returncode`, `stdout` and `stderr`.

Acceptance criteria:
- With a runner that returns three issues in mixed order, `fetch` returns three rows sorted by number, each with exactly the five issue fields, and the runner received `GH_ARGS` unchanged as its first argument.
- A runner with return code 1 makes `fetch` raise `RuntimeError`; so does output that is not JSON, JSON that is an object, and a row without `body`. In none of these cases does `fetch` return an empty list.
- A reply of exactly 5,000 rows makes `fetch` raise `RuntimeError`; a reply of 4,999 rows is returned in full.
- The first test run, saved as `./artifacts/t1-red.log`, fails because `issues.py` does not exist; afterwards the test command and the lint command of the Constraints pass.

## Phase 2: Saved files

## Task 2: Write the snapshot, the index and one file per issue, and read the snapshot back

Depends on: Task 1

Extend `test_issues.py` first, then `issues.py` (both in `.dev/eval-workspaces/exp-finding-followups/`).

- `index_line(row)`: the issue number, the state and the title joined by one tab character; every run of white space in the title becomes one space, so an issue is always one line.
- `write_snapshot(rows, out_dir)`: raises `RuntimeError` and writes nothing when `out_dir` already holds `snapshot.json` (the read is taken once; a second snapshot needs the folder removed by hand). Otherwise it creates `out_dir` and writes: `snapshot.json` (the rows as one JSON list with sorted keys, ending with a newline); `index.tsv` (one `index_line` per issue, in number order); and one file `issue-<number>.md` per issue whose first three lines are `# <number>: <title>`, `state: <state>` and `url: <url>`, followed by an empty line and the body. It returns the number of issues written.
- `load_snapshot(out_dir)`: the rows of `snapshot.json`.
- `main(out_dir=None, run=subprocess.run)`: calls `fetch(run)`, then `write_snapshot` into `local/issues/` beside `issues.py` when `out_dir` is not given, and prints one line `issues=<count>`. Running the file as a script calls `main()`. Because `fetch` runs first, a failed or cut read writes no file. The script takes no arguments.

Acceptance criteria:
- For three made-up issues, `write_snapshot` returns 3; `load_snapshot` returns the same three rows; `index.tsv` has exactly three lines; the folder holds exactly three `issue-*.md` files; the number of issues in `snapshot.json` equals the number of rows the made-up runner replied with.
- A title that holds a tab and a newline still gives one index line with exactly two tab characters.
- A second `write_snapshot` into the same folder raises `RuntimeError` and leaves the first snapshot's bytes unchanged.
- `main(out_dir, run)` with a runner whose return code is 1 raises `RuntimeError` and `out_dir` does not exist afterwards; with a good runner it writes the three kinds of file and prints `issues=3`.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-finding-followups/issues.py:1
- The new tests were run once before the code and failed (saved as `./artifacts/t2-red.log`); afterwards the test command and the lint command of the Constraints pass.

## Phase 3: Matching

## Task 3: Rank the 5 best issues for a finding and check a quote against an issue

Depends on: Task 2

Extend `test_issues.py` first, then `issues.py` (both in `.dev/eval-workspaces/exp-finding-followups/`). These functions read only their arguments: no file, no git, no `gh`.

- Text of an issue: its title, a newline, its body.
- `words(text)`: the set of lower-case runs of at least 3 letters, digits or underscores.
- `shortlist(finding, issues)`: `finding` is a finding row of `schema.py`. The cited path is `finding["path"]`, or `finding["path_raw"]` when `path` is empty, without a leading `./`; the file name is the part after its last `/`. An issue names the path when the cited path is not empty and the issue text holds the cited path or the file name. The issues are sorted by three keys in this order: issues that name the path first; then more words shared between `words(finding["text"])` and `words(issue text)` first; then the lower issue number first. The first 5 are returned (fewer when there are fewer than 5 issues), each as a dictionary with `number`, `title`, `state` and `body`, where `body` is the first 500 characters of the issue body.
- `quote_ok(quote, issue)`: true only when the quote, with white space stripped from both ends, is not empty, is found word for word in the issue text, and has the minimum size: at least 20 characters that are not white space, or it equals one full line of the issue text (compared with white space stripped from both ends of the line).

Acceptance criteria:
- An issue whose body names the cited file and shares no other word ranks above an issue that shares five words with the finding and does not name the file.
- A finding with an empty `path` and an empty `path_raw` puts no issue into the names-the-path group, so its order is by shared words, then by number.
- With 8 made-up issues, two calls of `shortlist` for the same finding give the same 5 entries in the same order, also when the issue list is passed in reversed order; two issues with equal keys come out in number order.
- Each entry has exactly the keys `number`, `title`, `state` and `body`; an issue body of 700 characters gives a `body` of 500 characters.
- `quote_ok` refuses a quote that is not in the issue; refuses a quote of 19 characters that are not white space when it is less than a full line; accepts the same text extended to 20; accepts a quote of 8 characters that is one full line of the body; refuses an empty quote and a quote of spaces only.
- The new tests were run once before the code and failed (saved as `./artifacts/t3-red.log`); afterwards the test command and the lint command of the Constraints pass.

## Phase 4: Known-match check and the checks of the change

## Task 4: Add the known-match check, pin the single `gh` argument list, and check scope, size and evidence

Depends on: Task 3

Extend `test_issues.py` first, then `issues.py` (both in `.dev/eval-workspaces/exp-finding-followups/`).

- `index_hits(finding, issues)`: the numbers of the issues whose title shares at least 2 words of 5 or more characters (by `words`) with `finding["text"]`; the number and the state of the index line do not count. This is this part's fixed reading of "found through the index" in the sub-issue: the source names the index search and does not define it for a script.
- `known_match(pairs, issues)`: `pairs` is a list of `(finding, issue number)`, each a made-up finding that paraphrases that issue without naming its path. A pair is found when the number equals the `number` of an entry of `shortlist(finding, issues)` or is in `index_hits(finding, issues)`. It returns a dictionary with `checked` (number of pairs), `missing` (the `id` of each finding not found, in input order) and `passed`, which is true only when `checked` is at least 5 and `missing` is empty. Part 7 calls it before the freeze.

Acceptance criteria:
- Five made-up findings with empty `path` and `path_raw`, each paraphrasing one of at least 12 made-up issues, give `passed` true, `checked` 5 and an empty `missing`.
- When the finding of one of the five pairs is replaced by a finding whose issue stays in the list but lies outside its shortlist of 5, and the issue's title shares with that finding exactly one word of 5 or more characters and at least 2 words of 3 or 4 characters (the issue's state is `CLOSED` and its number has 5 digits, and the finding text holds the word `closed` and that number), `index_hits` does not return the issue, `passed` is false and `missing` holds that finding's `id`. A pair whose issue number is not in the list is also reported in `missing`.
- Four found pairs give `passed` false (fewer than 5).
- A pair whose issue is outside the shortlist of 5 (more than 5 issues share more words with it) and whose title shares 2 words of 5 or more characters with the finding is not in `missing` of `known_match` for that pair, and the test asserts that no shortlist entry has that number.
- A pair whose issue shares words with the finding only in its body, so that `index_hits` does not return it, is not in `missing` of `known_match` for that pair: the test also asserts that a shortlist entry has that number and that `index_hits` does not hold it.
- A test reads the source text of every `.py` file in `.dev/eval-workspaces/exp-finding-followups/` whose name does not start with `test_`: the quoted word `"gh"` appears exactly once in `issues.py` and not at all in the others, and `issues.py` holds neither the string `shell=True` nor any of the words `create`, `edit`, `comment`, `close` or `delete` as a quoted argument.
- The new tests were run once before the code and failed (saved as `./artifacts/t4-red.log`); afterwards `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q` and `uv run ruff check .dev/eval-workspaces/exp-finding-followups/` pass, and that last test output is saved as `./artifacts/t4-green.log`.
- Scope check, after the tests and the lint pass: the two allowed places are staged by name with `git add .dev/eval-workspaces/exp-finding-followups/ .dev/tasks/` (never `git add -A`, never `git add .`). The output of `git -c core.quotePath=false diff --cached --name-only` (the staged change against the branch head) is saved as the first part of `./artifacts/t4-scope.log`. The check passes only when the list holds `.dev/eval-workspaces/exp-finding-followups/issues.py` and `.dev/eval-workspaces/exp-finding-followups/test_issues.py`, every line starts with `.dev/eval-workspaces/exp-finding-followups/` or `.dev/tasks/`, the only lines under the experiment folder are those two files, and no line holds `/local/`.
- Size record, after the scope check: `./artifacts/t4-scope.log` also holds the output of `git diff --cached --numstat` and one line with the added plus removed lines of `issues.py` plus `test_issues.py`, the line count of this plan file, and the running total with part 1's 1,047. A running total above 2,000 is a blocker to report.
- Evidence check, after the size record: `uv run superclaude evidence check --staged` exits 0 and its output is saved as `./artifacts/t4-evidence.log`. Nothing is committed by this task.
