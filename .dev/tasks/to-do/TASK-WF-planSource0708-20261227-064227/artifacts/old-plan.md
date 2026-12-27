---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planSource0708-20261227-025559
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Finding follow-ups experiment, issue 1674, parts 07 and 08: step scripts, code export, freeze, trial on 3 packages, scored run and result (rebuilt plan)

Source: ./source.md
Goal: The folder `.dev/eval-workspaces/exp-finding-followups/` holds `freeze.py`, `steps.py`, `PLAN.md`, `trial.json`, `freeze.json` and their tests. A trial on packages 31 to 33 of `cases.json` has shown that the whole chain works on real helper replies. Everything is frozen by sha256 before the first scored call. The scored run on packages 1 to 30 has ended, and `result.md` ends in one word, PASS or FAIL, taken from `pass-rule.json`. No installed command, skill, agent or hook has changed.

## Constraints

- Build and run only what `.dev/issues/1674/sub-issues/07-plan-runner-pilot-freeze.md` and `.dev/issues/1674/sub-issues/08-scored-run-and-result.md` list, with the owner's cuts and the readings R1 to R14 of `./source.md`. Those two files are not part of the change.
- Words used in every task. A usage row is the saved row of one collected call in `local/rows/usage-<stage>.json`, with its call id, status (`valid` or a `failed:` reason), served model, tokens and seconds. The call id of a call is `<role>-<packet file name without its ending>`, for example `answer-answer-<package>` or `reader-2-reader-1-3`. A void moves the outputs of a run into `local/void-<n>/` after a frozen file changed or before a fix round of the trial.
- Stop point A: Tasks 1 to 6 make no network call and start no model. Task 7 gets no start line until a message of the coordinator's own (never an automatic reply) allows the model calls of the trial. Without it the run stops after Task 6 and the worker reports.
- Stop point B: Task 10 gets no start line until part 07 is merged and a message of the coordinator's own allows the scored run on the written projection. Between Task 9 and Task 10 the worker runs the submit steps of part 07 outside the tasks. The package stays in `.dev/tasks/to-do/` and the same `/sc:implement` command continues it.
- Owner answer on the size limit, his words in chat to the coordinator, 2026-12-26 08:45 UTC: "code only with cuts". The limit of 2,000 lines (merged requirements NFR-1) counts only code and prompt files; test files, plans (`PLAN.md` included), `trial.json`, `freeze.json` and result files do not count. Counted so far: 1,640 (`issues.py` 138, `notes.py` 306, `schema.py` 55, `answer.py` 253, `prompts/answer.md` 43, `drafts.py` 185, `collect.py` 120, `readers.py` 165, `prompts/reader.md` 30, `score.py` 345). Aims: `freeze.py` at most 180, `steps.py` at most 160, net change of the already counted files at most 20; 360 in all. Every task that changes a counted file records the counted total in its evidence. If the total looks set to pass 2,000, the work stops and the coordinator is told before anything more is built; fixes of the trial count too, and the aims leave no spare line for them. Estimated review fixes by file, none measured: about 19 to 23 counted lines in all; `steps.py` about 9 to 14 against its aim of 160, `freeze.py` about 3 to 4 against 180, the already counted files about 5 to 6 against 20, of which Task 3 uses a part that is not given. The three aims and the 360 stay. When a file comes close to its aim, the fall-back order is: first the hand-order form of the export rebuild (B2), where the hand steps delete the export and run `steps.py export` before `freeze`, `freeze` rebuilds nothing and `make_freeze` also refuses an empty export list (about 3 lines fewer in `steps.py`, 2 more in `freeze.py`); then, only with the coordinator's word, a sentence under the limits in place of the code that refuses a changed reply file (B5). A file that still looks set to pass its aim falls under the stop rule of this line: the work stops and the coordinator is told before anything more is built (M10).
- Cut d: no resume after a failed model call and no second send. A scored call that returned nothing or whose reply is rejected is recorded once as failed with its reason and counts toward the "incomplete" limits. Collecting a call again from its saved session record is no second send. In the trial, which is not scored, a new helper call is started again only as part of one of the 2 fix rounds.
- Cut f: there is no file `run.py` and no command-line parser. `steps.py` holds one plain function per step and one last line that calls the function named by the first argument. It holds no rule of its own: every decision is a call into `notes.py`, `issues.py`, `answer.py`, `drafts.py`, `collect.py`, `readers.py`, `score.py` or `freeze.py`.
- Cut g: only `result.md` and `result.json` are committed by part 08. `answers.csv`, `ratings.csv`, `usage.csv`, `drafts-worth-filing.md`, packets, drafts and raw replies stay in the git-ignored `local/` folder and are listed with their sha256 in `result.json`. Reading R14: after a void in the scored run, the fix, its test and the new `freeze.json` are committed with part 08 too and are named in the report to the coordinator.
- Model seats: answering helper `decide-seat-claude-sonnet-5-6` (Sonnet 5.6); readers `decide-seat-gpt-6-1-sol` (GPT 6.1 Sol) and `decide-seat-grok-4-7` (Grok 4.7); one seat each. No GLM model and no Opus model is called or named in a frozen file. Owner, relayed by the coordinator, 2026-12-25: "Opus 5.6 should be avoided in general with sonnet 5.6 being the go to"; 2026-12-23: "remove glm 5.4 from all testing."
- The worker session starts every helper by name with the Agent tool, one packet per call, at most 5 running at the same time. The prompt of a call is one sentence that names the packet file as the whole input. No script starts a model or an agent session, and no helper reply is typed or edited by hand: `collect.collect_call` writes each reply file from the helper's saved session record. `steps.py collect` commands are run one at a time, never two at once, because every one rewrites the usage file of its stage.
- Rows between steps are saved as JSON files below `local/rows/` (they hold reply text unmasked and never leave `local/`). A row file that does not exist reads as no rows, each file by itself. The step `score` writes the three CSV files through `score.write_rows` into `local/` and decides the verdict from the rows read back with `score.read_rows`. `result.md` and `result.json` are written only through `score._write`.
- Tests are written before the code they test and must fail first. They use made-up repositories (helpers `git` and `save` of `test_notes.py`, imported, not copied), made-up session records and made-up replies, write only into a pytest temporary directory, use no network, start no model and read no real session record.
- The change holds files in two places only: `.dev/eval-workspaces/exp-finding-followups/` and `.dev/tasks/`. No file under `src/`, `tests/` or `.claude/` changes. Folders that are untracked today (`.dev/decisions/`, `.dev/reflect/`, `.dev/issues/`, `.dev/troubleshoot/`, `.dev/pr-monitor/`, leftovers of the brainstorm folder) are left alone.
- Python standard library, plus `redact` and the scan `drafts.run_scan`. Git is called with argument lists, never through a shell string. The only `gh` call is the one in `issues.fetch`. Nothing is posted to GitHub and no GitHub issue is created. Text from a finding, an issue or a reply is never executed.
- Test command: `uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q`. Lint command: `uv run ruff check .dev/eval-workspaces/exp-finding-followups/`. Evidence of a command is written with `superclaude evidence capture` into `./artifacts/`. No task commits or pushes. `.dev/tasks/` is always staged.
- Layout below `local/` (all git-ignored): `issues/` (snapshot), `packets/answer-<package>.md`, `packets/reader-<stage>-<n>.md`, `packets/check-<stage>-<n>.md`, `replies/<call id>.json`, `rows/<kind>-<stage>.json`, `drafts/<stage>/`, `result-<n>/`, `void-<n>/`. `<stage>` is `trial`, `1` or `2`. The export is `<system temporary directory>/exp-1674-export/`, outside the checkout.
- Readings added after the second review, to be confirmed or changed at plan approval. `collect.py` is edited although `./source.md` names no edit of it, because recording a failed call, one with no record included, is the contract of `collect.collect_call` (B1). A changed reply file is refused in code, not only named as a limit, because the merged requirements say it "is refused" (B5). Part 07 says a differing served model "stops the run at the check"; this plan reads that as `verify` exiting 1 at that check, the call being collected as failed and counted toward the "incomplete" limits, and the run going on without a void (B6). The requirements also say of a differing served model "If it keeps happening, stop and report"; this plan reads "keeps happening" as a second call of a stage served by another model (F2). Listing the stage 2 packages as left out on an incomplete stage 1 is a third edit of `score.py` that `./source.md` does not name, a reading like R11 (B7). `answers.csv`, `ratings.csv` and `usage.csv` are masked but not scanned, because they never leave `local/`, although the header of `score.py` says that every file it writes is scanned (B8).

## Phase 1: Export and freeze code

## Task 1: Build the code export in `freeze.py`

New files `.dev/eval-workspaces/exp-finding-followups/freeze.py` and `test_freeze.py`. Write the tests of this task first. Function `build_export(repo, pool, findings, issues_dir, out_dir)`: it writes into `out_dir` every tracked file of the commit `pool` whose path does not start with `.dev/` or `.claude/`, read from git objects (`git ls-tree -r` and `git cat-file` or `git archive`, called with argument lists), never from the working folder; each file under `.dev/` that a finding's `path` names, alone, except a file named `notes.md` or `progress.md` or a file below a `reflect` folder or with `review` in its name; and a folder `issues/` holding the index and the one-file-per-issue files of `issues_dir` (written by `issues.write_snapshot`, `issues.py:51`). It refuses an `out_dir` that lies inside the checkout or already exists, writes into a sibling part folder and renames it at the end, and returns the sorted list of (relative path, sha256). Source: `./source.md` reading R3; merged requirements FR-23 and section 2.7.

Acceptance criteria:
- `test_freeze.py` builds a made-up repository whose `.gitignore` names `lib/` and that still tracks `src/lib/cards.py`; the export holds that file with the same bytes, holds no path below `.dev/` or `.claude/` by default, holds one cited `.dev/` file alone, and never holds a cited `notes.md`, `progress.md` or review file.
- The export holds `issues/` with the index and one file per issue of a made-up snapshot.
- A file changed only in the working folder is exported with its content at the commit; an `out_dir` inside the repository or an existing `out_dir` raises and writes nothing; a failure midway leaves no `out_dir`.
- `./artifacts/t1-red.md` shows the new tests failing before `freeze.py` exists and `./artifacts/t1-green.md` shows the test command passing; `./artifacts/t1-lint.md` shows the lint command passing. The evidence names the counted total (1,640 plus the lines of `freeze.py`).

## Task 2: Add the freeze, its check and the void rule to `freeze.py`

Depends on: Task 1

Extend `freeze.py` and `test_freeze.py`, tests first. Four functions.

`make_freeze(folder, repo, export_list, trial, helpers)` returns the content of `freeze.json`: the sha256 of every frozen file of reading R4 (`PLAN.md`, `pass-rule.json`, `prompts/answer.md`, `prompts/reader.md`, every `*.py` of the folder, `cases.json`, `trial.json`, every `local/packets/answer-*.md` of the 30 stage packages, `local/issues/snapshot.json`), the sha256 of the export list (the step `freeze` saves the list itself as `local/export-list.json`; `check` decides by this sha256 and reads the saved list only after a difference, to name the file; M1), the commit the freeze is made on with the id of its git tree without `.dev/`, and for each of the three helpers the sha256 of the definition file that is loaded (project copy `.claude/agents/<name>.md` when it exists, else `~/.claude/agents/<name>.md`), the requested model and effort read from that file, and the served model recorded in `trial.json`. It refuses, in this order: first when `trial.json` does not record every gate of "Ready to freeze when" as met (starter confirmed, the `lib/` search found its string, the known-match check passed, one compliant run per helper, every trial reply parsed, the served models are the named ones, no leak, at most 20 percent of trial answers failed their proof), naming the first gate that is not met; then when `local/rows/usage-1.json` or `local/rows/usage-2.json` exists; then when a frozen file is missing.

`check(folder, repo, export_dir, served=None)` returns the empty text or the first difference by name: a frozen file whose sha256 differs or that is missing, a tracked file outside `.dev/` that differs from the recorded tree (reading R1), an export file that is changed, added or removed, by its path (M1), a helper definition file that differs, or a served model in `served` that is not the frozen one.

`void(folder)` moves each of these that exists into the next free `local/void-<n>/` and returns its name: `local/replies/`, `local/rows/`, `local/drafts/`, `local/packets/`, `local/export-list.json` (M1), every `local/result-<n>/`, `freeze.json`, and `result.md` and `result.json` of the folder. It leaves only the issue snapshot `local/issues/` in place below `local/`.

`voids(folder)` returns, for every `local/void-<n>/` folder in order, its name and the word `scored` when it holds `rows/usage-1.json` or `rows/usage-2.json`, else the words `no scored call`.

Source: readings R1, R4, R9; FR-18, FR-19, FR-20; findings Q3, Q4, Q5, Q14 and Q17 of the first review.

Acceptance criteria:
- Changing one byte of a frozen file makes `check` name that file; a missing frozen file is named; a tracked file changed outside `.dev/` in a made-up repository is named; a changed, added or removed export file is named (one test case each); a changed helper definition file is named; a served model other than the frozen one is named.
- `make_freeze` raises with the reason for each refusal: each of the eight gates when it is not recorded as met (one test case per gate), an existing usage file of stage `1` or `2`, and a missing frozen file. With a gate not met and a frozen file missing at the same time, the gate is the reason named.
- `void` moves the kinds of output listed above into `local/void-1/` and leaves nothing below `local/packets/`, no `freeze.json`, no `result.md` and no `result.json` of the folder, and only the snapshot in place. A void with only packets present moves them and does not raise; a second void right after it makes an empty folder `local/void-2/` and does not raise.
- `voids` returns `scored` for a void folder that holds `rows/usage-1.json` and `no scored call` for one that holds only `rows/usage-trial.json` or nothing.
- No function of `freeze.py` writes `freeze.json` itself and none calls a model; the file holds no `subprocess` call with `shell=True`.
- `./artifacts/t2-red.md`, `./artifacts/t2-green.md` and `./artifacts/t2-lint.md` as in Task 1; `freeze.py` has at most 180 lines and the evidence names the counted total.

## Phase 2: Step scripts

## Task 3: Make `score.write_result` keep an earlier good result set and list voided runs

Two changes of `score.write_result` (`score.py:320`), each with its test added to `test_score.py` first.

First, the binding requirement of `./source.md` (coordinator, 2026-12-26 22:01 UTC): a failed second call into the same folder must not remove an earlier good result set. The function raises before writing anything when `out_dir` already holds `result.json`, `result.md` or `drafts-worth-filing.md`; every call therefore gets an empty folder. The existing test `test_result_files_are_all_written_or_none` (`test_score.py:650`) calls the function several times with one folder that is empty again after each failed call, and must keep passing unchanged.

Second, reading R11 of `./source.md` (a second edit of `score.py`, this plan's reading of R9, confirmed at plan approval): the function takes an optional list `voided` of (folder name, mark) pairs. When it is given, a ninth block `Voided runs` is added as the last block, in `result.md` and in `result.json`, with one line per pair and the one line `none` for an empty list; the verdict word stays the last line of `result.md`. When it is not given, the eight blocks are unchanged.

Third, a change of `score.outcome` (B7): on an incomplete stage 1, `outcome` lists the stage 2 packages as left out with the reason `stage 1 incomplete`; the expectation at `test_score.py:405` changes with it, before the code, and the one at line 412 stays empty.

Acceptance criteria:
- A new test writes a good result set, calls `write_result` again into the same folder with a scan that reports a hit, and finds the three earlier files unchanged byte for byte and an error that names the folder.
- A new test passes one voided folder marked `scored` and finds the block `Voided runs` with that folder in `result.md` and in `result.json`, and `result.md` still ends in the verdict word; with an empty list the block holds `none`.
- `test_result_files_are_all_written_or_none`, `test_result_files_of_a_complete_run` and `test_score_has_one_writer` pass unchanged.
- `./artifacts/t3-red.md`, `./artifacts/t3-green.md`, `./artifacts/t3-lint.md`; the evidence names the net change of `score.py` in lines and the counted total.

## Task 4: Build the answering half of `steps.py`

Depends on: Task 2

New files `steps.py` and `test_steps.py`, tests first. Functions, each taking the stage (`trial`, `1`, `2`) where it applies and paths with defaults in the folder. Stage `1` is packages 1 to 15 of `cases.json`, stage `2` packages 16 to 30, `trial` packages 31 to 33.

- `cases`: rebuilds the cases with `notes.build_cases` and fails when the bytes differ from `cases.json`; writes nothing.
- `snapshot`: `issues.main`; prints `skipped` when `local/issues/snapshot.json` exists.
- `export`: `freeze.build_export` with the findings of all 33 packages; prints `skipped` when the export folder exists. It does not call `freeze.check` first, so an export that was lost can be built again.
- `answer_packets(stage)`: one `answer.build_packet` per package of the stage into `local/packets/answer-<package>.md`; prints `skipped` when those packets exist.
- `collect(stage, role, packet, record)`: one `collect.collect_call` with the call id of the Constraints, the model of `pass-rule.json` for the role, reply folder `local/replies/`, and the usage row appended to `local/rows/usage-<stage>.json` as its last write. The packet path is made absolute before the call (M4). It prints `skipped` and writes nothing when that usage file already holds a row with its call id. For stage `1` or `2` it stops when `freeze.json` does not exist. When the word `none` is given as the record, `collect` passes no record path, and `collect.collect_call` (edited for this in `collect.py`) then treats the call as a record with no reply: status `failed:no record`, the four token fields hold the word `missing`, both times are empty, no reply file is written, and the row takes the same path as every failed call; a record path that does not exist stops the step and writes nothing (B1). Before the usage row it saves the record path of the call under its call id in `local/rows/records-<stage>.json`, one entry per call id, replaced when the call is collected again (B5).
- `check_answers(stage)`: per package it runs `answer.check_reply` on the reply loaded with `collect.load_reply` and the saved record path (a `valid` row with no saved record path stops the step and names the package, B5) when `usage-<stage>.json` holds exactly one row for the package's call id and its status is `valid`; on `None` when that one row has a `failed:` status; when the row is missing or there is more than one, the step stops, names the package and writes nothing. Then `drafts.apply_serious`, `drafts.join` and `drafts.write_drafts` into the stage's own folder `local/drafts/<stage>/`, and the answer rows and draft rows of the stage are saved below `local/rows/`. `check_answers 2` passes the saved stage 1 answer rows and the findings of both stages to `drafts.join` together with the stage 2 rows, gives `drafts.write_drafts` only the groups of stage 2 and saves only the rows of stage 2. It prints `skipped` when the answer rows of the stage exist.
- `void`: calls `freeze.void` and prints the folder name.

Every function except `cases`, `export` and `void` calls `freeze.check` first once `freeze.json` exists and stops with the named difference. Every function writes each output file through a part file renamed at the end. The last line of the file calls the function named by the first command-line argument with the other arguments.

Source: design-spec section 5; cut f; binding requirements 2 and 4 of `./source.md`; findings Q1, Q2, Q3, Q4 and Q15 of the first review.

Acceptance criteria:
- In `test_steps.py` a made-up repository with two packages, a made-up snapshot and made-up session records run `answer_packets`, `collect` and `check_answers` one after the other as separate calls; answer rows, draft rows and one usage row per call exist below `local/rows/` of the temporary folder, and drafts below `local/drafts/<stage>/`.
- A second call of `answer_packets` and of `check_answers` prints `skipped` and changes no file. A second `collect` of the same call prints `skipped`, and a second `collect` of a call that returned nothing adds no second usage row. A step interrupted by an injected error leaves no part file; `answer_packets` and `check_answers` then leave no output file, and `collect` leaves no usage row for that call. A `collect` with the word `none` writes a usage row with the status `failed:no record`, and one with a record path that does not exist stops and writes nothing (B1). One `collect` with a relative packet path, whose record reads only that packet, finds no leak (M4).
- With a `freeze.json` whose hash of one file is wrong, `answer_packets`, `collect` and `check_answers` stop, name the file and write nothing; `collect` for stage `1` with no `freeze.json` stops and writes nothing.
- A package whose call failed (a usage row with a `failed:` status, with or without a reply file; both are tested, one with a reply that the collector rejected for a read outside the export) gets `unanswered` rows with a reason and keeps its one failed usage row; nothing sends it again.
- A package with a reply file and no usage row makes `check_answers` stop, name it and write no row; after `collect` is run again for it the step passes. A package with two usage rows makes the step stop in the same way. One test changes one byte of a reply file and one removes the record-path entry; each makes `check_answers` stop (B5).
- A stage 2 finding that matches a stage 1 group gets that group's id, keeps that id in its saved row, is in `not_rated` of the group that `drafts.join` returns, and makes no second draft. Two `check_answers` calls for different stages never share a drafts folder.
- After `prompts/answer.md` is changed and `void` is run, `answer_packets` writes packets that hold the changed text.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-finding-followups/collect.py:82
- `./artifacts/t4-red.md`, `./artifacts/t4-green.md`, `./artifacts/t4-lint.md`; the evidence names the counted total.

## Task 5: Build the reader half of `steps.py` and the scoring step

Depends on: Task 4

Extend `steps.py` and `test_steps.py`, tests first. The step `score` relies on the two changes of Task 3 to `score.write_result`. The freeze guard and the part-file rule of Task 4 apply to every function here except `freeze` and `verify`.

- `reader_packets(stage)`: `readers.select`, `readers.sections` and `readers.packets` into `local/packets/reader-<stage>-<n>.md`, the sections and items saved below `local/rows/`, and the rows of `readers.scan_rows` appended to `local/rows/ratings-<stage>.json` before the sections are saved (B3). It gives `readers.select` the saved answer rows of every stage, as the scorer does. It prints `skipped` when the saved sections of the stage exist.
- `collect` extended to the roles `reader-1`, `reader-2` and `check`: rating rows through `readers.rating_rows`, check rows through `readers.check_row`, appended to `local/rows/ratings-<stage>.json` before the usage row. For the role `check` the model is the model that `pass-rule.json` holds for the checking reader saved by `check_packets`. A failed reader call (any `failed:` status, a rejected reply included) writes its usage row and no rating row; a failed check call still writes its check row through `readers.check_row` with `None` (B4).
- `check_packets(stage)`: `readers.check_packets` into `local/packets/check-<stage>-<n>.md`, and it saves the item id and the checking reader of every packet in `local/rows/checks-<stage>.json`, an empty list when there is no check. It prints `skipped` when that file exists.
- `freeze`: stops when `freeze.json` exists, so a second freeze always follows a `void`; otherwise it removes the export folder if there is one, calls `freeze.build_export` again and writes `freeze.json` from `freeze.make_freeze` with the list that this call returned. The first two refusals of `make_freeze` (a gate of `trial.json` that is not met, and an existing usage file of stage `1` or `2`) are checked before the export folder is removed, so a refused freeze changes nothing and still names the first gate that is not met (B2).
- `verify`: takes optional served model names, passes them to `freeze.check`, prints the result, and exits 1 on a difference or when `freeze.json` does not exist.
- `decide`: loads the saved rows of stage 1, prints `score.incomplete`, and `score.stop` only when the first is empty (M7), and exits 1 when either is not empty.
- `score`: reads the rows of stages `1` and `2`, writes `answers.csv`, `ratings.csv` and `usage.csv` into a new folder `local/result-<n>/` with `score.write_rows`, to which it passes a scan that reports no hit (the three CSV files are masked and not scanned, because they never leave `local/`; the files of `score.write_result` and the two public files are scanned as before, B8), reads them back with `score.read_rows`, calls `score.outcome` and `score.write_result` into that same new folder with the list of `freeze.voids` as `voided`. It then builds the two public texts: `result.md` as written into the new folder, and `result.json` holding that folder's `result.json` plus the sha256 of every file of `local/result-<n>/`, of the packets, drafts and reply files, written without indentation (reading R12). It first asks `score._write` with `probe=True` for both texts and replaces neither public file when one is flagged; only then it writes `result.md` and `result.json` of the experiment folder through `score._write`. A scan hit stops `score`, prints the kind of hit and never the text, and leaves an earlier `result.md` and `result.json` unchanged.

A row file that does not exist reads as no rows, each file by itself, in both stages, in `score`, `decide` and `check_packets`. Source: design-spec section 5; binding requirements 1 and 3 of `./source.md`; readings R9, R11 and R12; findings Q2 and Q4 to Q8, Q10, Q11, Q13 and Q16 of the first review.

Acceptance criteria:
- The end-to-end test of `test_steps.py` continues the made-up run of Task 4 through `reader_packets`, two reader collects per packet, `check_packets`, the check collects and `score`, each as a separate call. `result.md` of the temporary folder ends in one word that equals the verdict of `score.outcome` on the same rows, and the ratings file holds one row per reader and sent item and one check row with a non-empty answer per check.
- The made-up run holds one concern raised by each reader; each check is collected with the model of the other reader, and the reply files of the two readers and of a check have three different names. One failed reader call leaves its usage row, no rating row and no error. One blocked draft of the made-up run has its `scan` row in the ratings file; the flagged text of the blocked draft sits in the `problem` field of its answer row, the draft step and `write_result` use the real scan `drafts.run_scan`, and `score` still ends in FAIL with a `p4` count of 1 (B3, B8). One reader reply rejected for a read outside the export leaves its usage row, no rating row and no error (B4).
- Running `score` twice gives the same verdict and two folders `local/result-1/` and `local/result-2/`; a scan hit on the last public file alone, in the second run, leaves `result.md`, `result.json` and `local/result-1/` unchanged.
- With one folder `local/void-1/` that holds `rows/usage-1.json`, `result.md` and the public `result.json` list it as `scored`; with none, the block holds `none`.
- A test builds the public `result.json` for a made-up run of 30 packages and 300 calls, finds one line and at most 200,000 bytes, and passes that file through the real scan `drafts.run_scan`.
- `score` with stage 1 rows only writes a result that ends in FAIL and does not raise; `score` with answer rows and no ratings file ends in FAIL and does not raise. `score` over a usage row with the status `failed:no record` does not raise (B1).
- `score` on stage 1 rows in which more than 10 percent of the stage 1 findings are unanswered writes a result that lists every stage 2 package as left out with the reason `stage 1 incomplete` (B7).
- `decide` exits 0 on made-up stage 1 rows that are complete and do not meet the stop rule, and exits 1 and prints the reason on rows that are incomplete or meet the stop rule. On incomplete rows no stop-rule reason is printed (M7).
- No reader packet of the test holds a finding id, an item id, an answer word of the answering model or a notes file path.
- `freeze` refuses through `freeze.make_freeze` when `trial.json` is missing; `verify` exits 0 on a matching freeze, 1 with the named file on a difference, and 1 when `freeze.json` does not exist.
- A test freezes, changes a frozen file, runs `void`, finds that `verify` exits 1 and that `collect` for stage `1` stops, then runs `answer_packets`, `freeze`, and `verify` exits 0; the export frozen by the second `freeze` holds the content built after the change (B2).
- A test reads `steps.py` and `freeze.py` and finds no call that starts a model or an agent session, no network call and no `gh` call (the one in `issues.py` stays the only one of the folder).
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-finding-followups/collect.py:82
- `./artifacts/t5-red.md`, `./artifacts/t5-green.md`, `./artifacts/t5-lint.md`; `steps.py` has at most 160 lines and the counted total is at most 2,000.

## Phase 3: The experiment's plan file

## Task 6: Write `PLAN.md` and the empty `trial.json`

Depends on: Task 5

New file `PLAN.md` in the experiment folder, in plain English, opening with a section `## In plain words`. It holds:

- the method and the two arms (merged requirements 2.8), and the pass rule by reference to `pass-rule.json` with no number repeated;
- who starts the calls (the worker session, by helper name, one packet per call, at most 5 at a time) and a line `starter confirmed:` that Task 7 fills; the rules that `collect` commands are run one at a time, that `check_answers` is run only after every call of the stage has its usage row, that `reader_packets` is run only after `check_answers`, and `check_packets` only after every reader call of the stage has its usage row (M3), and that a helper call that has ended and left no session record is collected with the word `none` in place of the record path (`steps.py collect <stage> <role> <packet> none`) and is named in the report to the coordinator (B1);
- every step a session starts by hand for the trial, for stage 1 and for stage 2, in order, each with its exact `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py <step> ...` command and each helper call with the helper name and packet path; the stage 1 steps end with `steps.py decide`; the known-match check of the trial is the one hand step that is not a `steps.py` command, given as one exact `uv run python -c` line that calls `issues.known_match`; among the exact commands is `steps.py collect <stage> <role> <packet> none` (B1);
- the check of the helper records before and after every batch of calls (`steps.py verify` with the served models seen); a served model that differs is recorded by `collect` and never voids (B6); if it keeps happening, that is at a second call of a stage served by another model, stop and report to the coordinator (F2);
- the path of the code export;
- the sentence that a put-off finding already recorded in an issue gets a pointer and no draft, as this experiment's reading of "existing issues are looked up first";
- what happens after a change to a frozen file (reading R9), as one sequence for both cases, a fault in the scored run and a fix that the review of part 07 asks for before the first scored call: `steps.py void`, the fix with its test, `steps.py answer_packets 1`, `steps.py answer_packets 2`, `steps.py freeze`, `steps.py verify`, then every scored call again. The one exception (M9): when `verify` names a removed export file (the system temporary directory lost files), no frozen file changed and no helper call has run since a `verify` that exited 0 or named only a served model, delete the export folder and run `steps.py export`; `verify` must then exit 0; this is no void and no call is sent again;
- the rule that the branch takes in no newer commit of the development branch between the freeze and the last scored call;
- a section `## Limits` that names readings R1, R2, R7 and R11 to R14 of `./source.md`, cuts d, f and g, each note of the last section of `./source.md` that this plan did not take up, and these sentences: "a stage 2 finding joined to a stage 1 group is shown only by its `group_id` in `answers.csv`; the stage 1 draft does not list it"; "a void folder marked `no scored call` is a trial fix round or a review fix before the first scored call, or a scored run voided before any of its calls was collected; the report to the coordinator names that case" (M2); "a 'batch' voided by a leak is the one call that leaked, because each call gets one packet"; "one `collect` at a time is a rule for the session, not a guard in the code; a rating row lost when two run at once is named by no step and counts as not rated"; "the public `result.json` is one long line; `result.md` is the file for people"; "a scan that cannot run at the second public write, or an interruption between the two writes, can still leave `result.md` of one run beside `result.json` of another"; "the three CSV files in `local/` are masked but not scanned" (B8); "a `collect` of a reader call that is interrupted and run again can leave its rating rows twice in `ratings.csv`; no count changes, because the scorer takes one row per item and reader" (M8);
- a section `## Projection` with the words `not measured yet`.

New file `trial.json` with the eight gates of Task 2 all set to false, an empty list of calls and empty served-model names. Source: sub-issue file 07; readings R8 and R9; findings Q1, Q2, Q4, Q5, Q6, Q18 and N1 of the first review.

Acceptance criteria:
- `PLAN.md` holds every item listed above; a reader who has not seen the work can follow the hand steps in order without another file.
- Every `steps.py` command line in `PLAN.md` names a function that exists in `steps.py`, checked by a test in `test_steps.py` that reads the file; the same test finds the steps `void` and `decide` and exactly one `uv run python -c` line.
- `PLAN.md` names no Opus model and no GLM model.
- `steps.py freeze` run in a temporary copy with this `trial.json` is refused with the first gate that is not met, although packets, snapshot and export do not exist there.
- `./artifacts/t6-green.md` and `./artifacts/t6-lint.md` show the test and lint commands passing.

## Phase 4: The trial on 3 packages (model calls; only after stop point A)

## Task 7: Prove the starter, build the export and pass the two search gates

Depends on: Task 6

Run the hand steps of `PLAN.md` for the trial as far as the first helper call: `cases`, `snapshot` (the one read-only `gh issue list` of `issues.py`), `export`, `answer_packets trial`. Start one answering helper (`decide-seat-claude-sonnet-5-6`) on the packet of package 32 (`TASK-WF-designSpec-20261212-030419`, 1 finding), wait for it, and collect it with `steps.py collect`. Start the same answering helper once more on a small packet written for this purpose below `local/packets/` that asks it to find the function `fill_prompt` below a `lib/` folder from the export root with its own search tool and to report the path and line. Run the known-match line of `PLAN.md` (`issues.known_match`) on at least 5 made-up findings that paraphrase issues of the snapshot. Record in `trial.json`: each call with helper, packet name, record path, status, served model, tokens and seconds; the gates `starter confirmed`, `lib search` and `known match`. Fill the line `starter confirmed:` of `PLAN.md` with the date and the call id.

Acceptance criteria:
- `local/replies/` holds the reply file of the proving call, written by `collect.collect_call`; its usage row has status `valid`, or the fault is recorded and handled as a fix round under Task 8.
- The search call found `fill_prompt` in a file below `lib/` of the export; its record shows no read or search outside the export and its packet; the reads and searches of that record are listed in `./artifacts/t7-trial.md` (M5).
- `known_match` passed on at least 5 pairs.
- `./artifacts/t7-trial.md` lists the calls with status, served model, tokens and seconds, and the sha256 of each packet and reply file; it holds no reply text and no finding text.
- No pass-rule number changed.

## Task 8: Answer the other two trial packages, run both readers, and fix faults in at most 2 rounds

Depends on: Task 7

With the time of the first answering call written down, start the answering helper on the packets of packages 31 and 33, collect each (one `collect` at a time), and run `check_answers trial`, `reader_packets trial`. Start both reader helpers on every reader packet of the trial (at most 5 calls at a time), collect, run `check_packets trial`, start the one check per single serious mark with the other reader, and collect. No freeze exists yet, so `steps.py verify` cannot pass; in its place record the sha256 of the three helper definition files before and after each batch. Try and write down the points of reading R6: a search pattern with braces against `collect.leak`, an absolute pattern, a reader answer of `no` or `n/a` in `serious` or `secret_text`, `item` given as text, mask markers and the form of an issue number. A fault of a prompt, a parser or the reading of session records is fixed test first, in at most 2 rounds. Every fix round runs `steps.py void` first and builds the packets again; a call whose packet has the same sha256 as before is collected again from its saved session record, and a new helper call is started only for a packet whose sha256 changed. A fix round that changes `build_export` or the files it exports deletes the export, runs `steps.py export` after the fix and repeats the `lib/` search call of Task 7 on the new export before the gate `lib search` is recorded (B2). If the gates are not reached after 2 rounds, stop and report the cause. Record every call and the remaining gates in `trial.json`.

Acceptance criteria:
- Each of the three helpers has one run recorded whose reads and searches lie only in the export and its own packet; every trial reply of the last round parses; no leak is recorded; at most 20 percent of the trial answers failed their proof.
- The served model of each helper is written to `trial.json`; when its spelling differs from `pass-rule.json`, the spelling there is corrected (reading R5) and the tests pass; no pass-rule number changed, shown by a diff of `pass-rule.json` in the evidence.
- The number of fix rounds is 0, 1 or 2, each fix has a test that failed before it, and each round has its own `local/void-<n>/` folder; the counted total after the fixes is in the evidence and at most 2,000.
- `./artifacts/t8-trial.md` lists every call with role, status, served model, tokens and seconds, the outcome of each R6 point, and the sha256 of packets and replies; no reply text, no finding text.
- `./artifacts/t8-green.md` and `./artifacts/t8-lint.md` show the test and lint commands passing on the final files.

## Task 9: Write the projection, build the stage packets and freeze

Depends on: Task 8

Replace `not measured yet` in the section `## Projection` of `PLAN.md` with the measured tokens and seconds per answering call and per reader call, the measured number of items per finding, and the projected number of calls and run time of stage 1 (15 packages, 161 findings) and stage 2 (15 packages, 169 findings), with at most 5 calls at a time. Run `answer_packets 1` and `answer_packets 2`, then `steps.py freeze`, which writes `freeze.json`, then `steps.py verify`.

Acceptance criteria:
- `freeze.json` holds the sha256 of every frozen file of reading R4, of the 30 answering packets, of the issue snapshot and of the export list, the freeze commit with its tree id, and the three helper records with definition hash, requested model, effort and served model.
- `steps.py verify` exits 0; after one byte of a copy of a frozen file is changed in a temporary copy of the folder it exits 1 and names the file.
- Neither `local/rows/usage-1.json` nor `local/rows/usage-2.json` exists.
- The projected number of calls of both stages together is not above 300, the number that the size test of Task 5 uses; if it is, that test is raised and passes before the freeze, and the evidence shows it.
- With the new files staged and nothing below `local/` staged, `uv run superclaude evidence check --staged` passes, and `uv run superclaude evidence check --range origin/integration...HEAD` passes.
- `./artifacts/t9-freeze.md` holds the projection figures, the output of `verify`, and the counted total (at most 2,000).

## Phase 5: The scored run (only after stop point B)

## Task 10: Run stage 1

Depends on: Task 9

Follow the stage 1 steps of `PLAN.md`: `steps.py verify`; the 15 answering calls in batches of at most 5, with `verify` (with the served models seen) before and after each batch; `collect` for each, one at a time; `check_answers 1`; `reader_packets 1`; both readers on every packet; `collect`; `check_packets 1`; the one check per single serious mark; `collect`. Then run `steps.py decide`. A helper call that has ended and left no session record is collected with the word `none` in place of the record path (`steps.py collect <stage> <role> <packet> none`) and is named in the report to the coordinator (B1). A fault that needs a change to a frozen file is handled by the sequence of `PLAN.md` (reading R9): `void`, a test for the fault and the fix, `answer_packets 1`, `answer_packets 2`, `freeze`, `verify`, then all scored calls again.

Acceptance criteria:
- Every stage 1 package has exactly one usage row for its answering call; every reader packet has one usage row per reader; no call was sent twice.
- `steps.py verify` named no difference other than a served model before and after every batch (no changed frozen file, tracked file outside `.dev/`, export file or helper definition file); a served model that differs is no ground for a void: that call is collected as failed and is named in the evidence; a run is voided and started again under a new freeze only after a change to a frozen file, tracked file outside `.dev/`, export file or helper definition file, and each voided run is listed (B6, F1); the one exception to this line is a loss of export files that `PLAN.md` lets be rebuilt without a void (M9).
- The branch holds no commit of the development branch newer than the freeze commit.
- `./artifacts/t10-stage1.md` lists per call the role, status, served model, tokens and seconds, the sha256 of packets, replies and drafts, and the output and exit code of `steps.py decide`; no reply text, no finding text.

## Task 11: Run stage 2, or record the stop

Depends on: Task 10

When `steps.py decide` exited 0, follow the stage 2 steps of `PLAN.md` in the same way as Task 10. When it exited 1 (stage 1 incomplete, or the stop rule holds), make no stage 2 call and record the reason it printed.

Acceptance criteria:
- Either every stage 2 package and reader packet has its usage rows with no call sent twice and the `verify` criterion of Task 10 holds around every batch (B6), or no stage 2 call exists and the reason (`incomplete` or `stop rule`) is recorded.
- `./artifacts/t11-stage2.md` lists the same facts as the stage 1 evidence, or the reason for no stage 2.

## Task 12: Score and write the result

Depends on: Task 11

Run `steps.py score`, then `steps.py verify`, then `steps.py score` once more.

Acceptance criteria:
- `result.md` gives every number per package and per arm, the spread, tokens in and out, wall time, every failed or left-out run with its reason, every voided run (the block `Voided runs`, `none` when there is none), every pass line whether met or not (after an early stop all five, labelled "stage 1, 15 packages only"), the limits, and ends in one word, PASS or FAIL.
- The two `score` runs give the same verdict; `verify` exits 0 after the last scored call, so the saved hashes still match. The public `result.md` is byte for byte the `redact`-masked text of the `result.md` of the `local/result-<n>/` folder whose `result.json` the public `result.json` holds (M6).
- `result.json` lists the sha256 of `answers.csv`, `ratings.csv`, `usage.csv`, `drafts-worth-filing.md`, the packets, the drafts and the reply files; none of those files is staged.
- `git diff --name-only origin/integration...HEAD` together with the staged files lists only paths below the experiment folder and `.dev/tasks/`.
- With `result.md` and `result.json` staged and nothing below `local/` staged, `uv run superclaude evidence check --staged` passes and `uv run superclaude evidence check --range origin/integration...HEAD` passes; the output of `wc -l` and `wc -c` for these two files is in the evidence, and neither exceeds 1,000 lines or 200,000 bytes.
- The test command and the lint command pass; `./artifacts/t12-result.md` holds the verdict, the pass lines and the outputs of the checks above.
