Issue 1671, part 01, SECOND of three change requests: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, add the reader of a saved diff's lines (`ftd/difflines.py`), the case checker for one saved case and for the whole case list (`ftd/casecheck.py`), its command file (`check_cases.py`), a small made-up case set used by the tests, and the tests on the record formats that the first change request left open. Scope and acceptance: @.dev/issues/1671/sub-issues/01-formats-draw-checker.md ; rules: decision 4, FR-01, FR-05 to FR-09, FR-32, NFR-02, NFR-03, section 4 ("Shared formats") and deliverables 1 and 6 to 9 of section 6 of @.dev/eval-workspaces/exp-find-then-disprove/SPEC.md ; layout: sections 2 to 4 of @.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md ; existing code this piece builds on: @.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py . No model call, no network, no change outside that folder and `.dev/tasks`, fewer than 1,500 counted changed lines, no model name written into code or tests.

## In plain words

Background: the experiment (issue 1671) compares today's one-step review of a finished `/sc:implement` task with a two-step "find, then disprove" review. It needs 33 saved past task changes ("cases"). The first change request of part 01 (pull request 1905, merged into `integration` as 1569133c9 on 2026-12-25) added the five record formats. This second one adds the program that passes or refuses a saved case, and the small reader of diff lines that program needs.
What each answer does: No answer needed. The plan made from this request goes to the coordinator for approval.
Risks: the checker is the only guard that keeps a secret, an oversized case or a case that gives away its answer out of the tracked case set, so its refusals are the part that must be tested hardest.

## Scope of this plan

The coordinator ruled (messages msg_6eadf96fb83e and msg_554cd47d6761) that part 01 is delivered as three change requests, each with its own plan, review and approval: first = specification files and the five record formats (done); second = diff reader, case checker and its command (this plan); third = candidate list, seeded draw and trimming rule (own plan, written later).

- In this plan: `ftd/difflines.py`; `ftd/casecheck.py`; `check_cases.py`; the sample case set and the helper that builds it for tests; the tests of all four; the added tests on `ftd/formats.py` listed below; two README sentences; the checks of the whole change.
- Not in this plan: the candidate list, the seeded draw and the trimming rule (third change request); any real case (parts 06 to 09); the numbered-diff display `ftd/numbered_diff.py` (part 02, its own file by the design).
- "Keep it small: no extra abstraction to make the pieces independent; the second and third pieces import from the first" (coordinator, msg_6eadf96fb83e).
- The plan's Constraints must hold a group "Carried to later work" that lists, in meaning, the items of the section of that name below. It is a group of bullets inside the Constraints, not a section after the last task, because the executor reads everything after a task heading as part of that task.
- A part is named "issue 1671, part NN" everywhere in the plan. The earlier separate issue numbers for the parts no longer exist and are not written into the plan. No task tells anyone to create a GitHub issue.

## How the 1,500-line limit is counted

The limit counts code, tests, data and documents, and does not count the task records under `.dev/tasks/` (coordinator, msg_2d2d8b87df47). Estimate for this piece, an estimate and not a cap: `ftd/difflines.py` 80; `ftd/casecheck.py` 230; `check_cases.py` 45; `tests/sample.py` 90; `tests/test_difflines.py` 140; `tests/test_casecheck_case.py` 200; `tests/test_casecheck_list.py` 170; `tests/test_check_cases_command.py` 50; added format tests 50; README 4. About 1,060. Tests that share one shape are one table-driven test (pytest `parametrize`).

One task measures the real count before the commit: every file of the folder that this change adds or changes, listed exactly once whatever its state (`git ls-files --cached --others --exclude-standard -- <folder>` compared with the starting commit saved by the first task), ignored files left out. "If the measured count of a piece passes 1,500, stop and tell me before the push" (coordinator, msg_6eadf96fb83e). The pull request text gives the counted lines and the task-record lines apart.

## Rules kept from the first change request's plan

- Test-first: in every task the tests are written first and seen to fail, and the failing run is saved under the package's `artifacts/` before the code is written. A saved test run holds the command, the exit code and at most the last 15 lines of output. Tests run with `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`.
- One named task runs `make test`, `make lint` and `make verify-sync` and saves, for each, only the command, the exit code and the closing summary lines; a full log over 1,000 lines stays out of git and is listed with its sha256 in `artifacts/raw-records.md`. `make lint` does not cover `.dev/`, so the same task also runs `uv run ruff check .dev/eval-workspaces/exp-find-then-disprove` and records its exit code.
- Known state of `make test` on this checkout, to be stated in that task so the executor does not stop on it: nine named tests in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py` fail in a full run and pass alone. The owner accepted exactly these nine, in his own words as relayed by the coordinator (chat, 2026-12-25 21:43 UTC): "Accept all open work", in answer to "Do you accept the nine named session-settings test failures in the full local test run, so the work can go on?". The acceptance ends when their repair merges. When the only failures are among these nine, the task records them with that quote and goes on; any other failing test, or a lint or sync failure, is recorded by name, the executor stops and reports to the coordinator, and the check is never recorded as passing.
- Scope check: the first task saves the starting commit id and a per-file baseline (`git status --short --untracked-files=all`) with the lines under the folder, under `.dev/tasks/` and under the working folders that are never committed (`.dev/brainstorms/`, `.dev/decisions/`, `.dev/issues/1671/`, `.dev/reflect/`, `.dev/pr-monitor/`) removed; at the end every path that differs between that commit and HEAD, every staged path and every changed tracked path lies under the folder or `.dev/tasks/`, and the remainder of the baseline is unchanged.
- The search for network use looks for import statements of `socket`, `urllib`, `requests`, `http` and `subprocess` in `ftd/` and `check_cases.py`, not for the bare words. A test may start the documented command as a process (see "The command").
- Files are opened only at the edge. `difflines.py` takes text and returns data and opens no file. In `casecheck.py`, file reads sit in one small loading function per level (one case folder; the case list), and every rule is a function that takes loaded data and returns a refusal or nothing, so each rule is tested without a file. The test of the first change request that counts `open(` in `formats.py` stays true.
- The plan makes no commit, push or pull request: its last task ends with the measured counts and the saved check records. The executor reports to the coordinator before the commit (coordinator, msg_5411cab8a1f4: "report to me before the commit"); the full test run is made once, in the normal environment.
- Python runs through `uv` only. Standard library only, plus the one import of existing secret patterns named below. No model name in code or tests.

## The diff reader

`ftd/difflines.py`, a NEW file (the README says it is not the design's `ftd/numbered_diff.py`, which part 02 builds). One pure function takes the text of a unified diff and returns (a) per file path of the new side, two sets of line numbers in the new file: the lines the change added, and all lines the diff shows (added and unchanged context lines); and (b) one integer, the number of deleted lines of the whole diff, not keyed by file, so that the lines of a deleted file (new side `/dev/null`) are counted. Rules, each with a test:

- It reads the hunk headers (`@@ -a,b +c,d @@`, also without a count, also with text after the closing `@@`) and never guesses a number. It tells content lines from file headers by the line counts of the hunk header, so that a deleted line whose text starts with two hyphens and a space, or an added line whose text starts with two plus signs and a space, is read as content.
- The input is a standard Git diff with `a/` and `b/` prefixes; the key is the new-side path without `b/`. The plan defines what happens to a new-side path in any other form (refused, or kept as written) and tests it.
- The "No newline at end of file" marker line is not counted as a shown, added or deleted line.
- A hunk that is cut short (the text ends, or a line that cannot be a hunk line arrives, before the announced counts are used up) is refused with an error the checker turns into a refusal.
- An empty text, or a text with no hunk, gives an empty result and a deleted count of 0 (the checker, not the reader, refuses such a case).
- Diff lines are split at the newline character only, never with Python's `splitlines`.
- Tests: one file with one hunk (added, context and deleted lines); two hunks whose numbering restarts from each header; two files in one diff; a new file; a hunk header without a count; text after the closing `@@`; an empty text; a diff that only deletes lines; a diff that deletes a whole file (no new-side path is invented for it); a first file whose only change is one deleted line that starts with two hyphens and a space (deleted count 1); an added line that starts with two plus signs; the "No newline" marker; a cut-short hunk.

## The case checker

`ftd/casecheck.py` with `check_case` (one case folder plus its record of the case list) and `check_list` (the case list and every case folder it names). Layout, from the design: `cases/case-list.jsonl`, `cases/pilot/<id>/` and `cases/scored/<id>/`, each case folder holding exactly `task.md` and `change.diff`. The checker reads saved files only and needs no git object, starts no process and makes no network connection.

Result shape: the design says "pass, or the first refusal with its reason". The plan fixes one shape and states it: each refusal is a short stable code plus one sentence; whether the functions return the first refusal or all of them is decided in the plan, in the direction that serves a person repairing a batch of ten cases, and the command's output and exit code follow from it. Tests assert on codes only, never on sentences.

Every refusal below has its own code and its own failing-first test. Per case:

1. A changed byte: the sha256 of `task.md` or of `change.diff` differs from `task_sha256` or `diff_sha256` of the record.
2. Size, two codes: the case is over 130 lines; the case is over 24 KB. Both measure the stored bytes: `task.md`, `change.diff` and the record's exact stored line from `formats.read_records_raw` (the ruling and, for a planted case, the answer key are in that line), never a rebuilt line. The plan states how lines are counted for each of the three and tests a case one line over, one byte over, and exactly at each limit.
3. An empty diff: nothing added and nothing deleted. A clean case that only deletes lines, and one that deletes a whole file, pass this rule. A diff with no hunk is refused (own code). A cut-short hunk is refused (own code).
4. No recorded snapshot id: `start_snapshot` or `end_snapshot` is not a full commit id. The plan fixes the accepted form.
5. No acceptance criterion left after trimming. The plan must say how a criterion is recognised in `task.md` by quoting the rule from SPEC.md; if SPEC.md gives no rule a program can apply, the plan defines the smallest one, names it as a plan decision in its Constraints, and the third change request (trimming rule) is held to it.
6. No second reader's ruling: an empty `reader`, `made_by`, `date` or `verdict`; a `verdict` that does not confirm the case; a `reader` equal to `made_by` (FR-08: the reader did not make the case). The plan fixes the confirming value or values and records that as a plan decision.
7. A missing or extra file: a case folder that lacks `task.md` or `change.diff`, or holds any other file or folder.
8. Planted cases only: an accepted place whose file is not in the diff or whose lines are not all lines the diff shows; an accepted place with no line the change added (FR-06).
9. A secret: text that the existing secret patterns match. Use the repository's patterns by import and never copy them; the candidates are `superclaude.cli.audit.credential_scanner` (also used by `superclaude.cli.review.handoff.safety`) and `superclaude.cli.review.decide.eval.cases`; the plan picks one, names the line it read and says why. The scan covers every stored line of the case list including the header, and `task.md` and `change.diff` both as stored and with each line's first character removed (a diff line's marker can split a pattern). No refusal sentence quotes the matched text; it names the file and line number only. Four failing-first tests (list line, header line, `task.md`, a diff line that matches only without its marker); every test value is built at run time from parts, so that no file of this change holds text a secret scanner matches.

Per list:

10. Names: scored cases are named `c01` to `c30` and pilot cases `p1` to `p3`; a `use` of `scored` goes with a `c` name and a folder under `cases/scored/`, `pilot` and `spare-pilot` with a `p` name and `cases/pilot/`; any other identifier is refused, which also refuses an identifier that shows a case is planted (FR-09). A repeated identifier is refused.
11. A second case from the same task (same `package` and `task`). A second case from the same package with a different task is allowed (FR-01 allows it when the spares run out); the plan says where its reason is recorded and whether the checker requires that text.
12. A case named in the list with no folder, and a case folder with no record in the list.
13. A list that holds only its header.
14. Full-set rules, applied only when the full set is asked for (the batches land in several pull requests, so a partial list must pass on its own): exactly 30 scored cases, 15 planted and 15 clean; exactly one clean pilot, one planted pilot and one planted spare pilot; exactly five security or data-loss defects among the scored planted cases (FR-07), with a test for four and a test for six, and a code and sentence that do not say "too few". The plan says which parts of FR-07 a program cannot check (three kinds, two describable without the nine words) and leaves them to part 09.

The made-up case set: `tests/sample.py` builds, inside pytest's temporary folder, a small valid set (at least one planted and one clean scored case and the three pilot cases, with the fingerprints computed at build time) and each refusal test changes one thing in it. No sample case file is committed. The plan states how `tests/sample.py` is found by the tests (the existing `tests/conftest.py` puts the folder on the import path; the tests folder itself is on the path under pytest's default import mode, as `tests/test_formats_rows.py` already imports `test_formats_case_list`).

## The command

`check_cases.py` at the top of the folder: `uv run python .dev/eval-workspaces/exp-find-then-disprove/check_cases.py [--full] [<cases folder>]`, default folder `cases/` beside the script. It prints one line per refusal (code, case identifier, sentence) or one line that says how many cases passed, and exits 0 on pass, 1 on any refusal and 2 on a usage error or an unreadable list. The plan says how the script finds the `ftd` package (its own folder on the import path) and tests it: one test starts the documented command as a process on the sample set without and with `--full` and checks exit code and codes. One task runs the command once exactly as the README documents it and saves the output. With no `cases/` folder yet, the documented run in that task uses a sample set built in a temporary folder.

## Tests on the record formats left open by the first change request

Coordinator, msg_650b27ef25c7: these "become added tests in the second plan"; "If one of those tests shows the format code is wrong, fix the code in the second change request and say so in its text."

- H1: a failed repeat row whose `blocked` is false is refused (true is already tested).
- H2: a text in `changed_lines`, `criteria_removed`, `constraints_removed` and `invalid_attempt_tokens` is refused; an empty `study`, `root_hash`, `case` and `finding` of a label is refused.
- H3: a missing key that may be null is refused: `file`, `line` and `outcome` of a short finding, `file` of a full finding, `invalid_attempt_tokens` of a row.
- M10 of the full review: an empty `calls` list is accepted in a valid and in a failed row, and an empty `findings` list is accepted.
- Undefined inputs, decided here with one test each: a blank line inside a JSON Lines file is refused with its line number (the reader does this today; the test pins it); a key written twice in one line is refused, because the checker measures the stored line and a doubled key makes the line and the record disagree (a small change to the reader in `formats.py`); a case-list header that also carries case fields is refused or accepted, the plan decides and says why. An empty case list is already refused since commit 662da08d4.
- The two refusal tests that would still pass with their own check removed (a row whose `arm` is outside its values, a row whose `state` is outside its values: each is also refused by a second rule): each gets a case that only its own check refuses, shown by removing that check on a private copy and seeing the test fail; the trial's output is saved under `artifacts/`.
- From the reviews of pull request 1905 (merged as 1569133c9), each a small change with a test: a text made only of white space is refused where a non-empty text is required (`_text` in `formats.py`); the README says that `SPEC.md` is the text `DESIGN.md` calls `merged-requirements.md`. `SPEC.md` and `DESIGN.md` stay byte copies.

## Carried to later work

To the THIRD change request of part 01 (candidate list, seeded draw, trimming rule):

- The two failing-first tests about the draw and about a criterion that cites a file under `artifacts/`, and the acceptance check that the same seed gives byte-identical output.
- The question for the selection rule: a clean case with no added line can be blocked by the two-step review only through a protected finding; whether such changes are candidates at all is raised with the coordinator when that plan is written.
- The trimming rule writes `task.md` so that the criterion rule of the checker (item 5 above) recognises what is left.

To part 02 (arm A review logic): the reply reader turns a reply's "line 0" or a negative line into null ("no usable place"), because the finding format refuses a line below 1 since commit 662da08d4.

To parts 10 to 12 (runner, pilot, scored run): every failed attempt is listed among the calls of its repeat row with its own token counts (null when unknown), so the result report can give the known total and say which count is unknown; `invalid_attempt_tokens` stays one integer or null (coordinator, msg_650b27ef25c7). The runner calls `check_list` with the full-set rules at its start.

To part 09 (last case batch): the parts of FR-07 a program cannot check.

## Regeneration after the first review: what overrides the text above

The first plan made from this request (package `TASK-WF-plan1873BRequest-20261225-231240`) failed its review with 5 blocking findings (`.dev/reflect/pre-plan1873BRequest-20261225232137/REPORT.md`, findings M1 to M17). Where this section and the text above disagree, this section wins.

### One departure from the request text, to be named for the coordinator

Item 9 above asks for a secret test on "a diff line that matches only without its marker". That test cannot be built: every imported pattern is used as a search, none is tied to the start of a line, and the two that look at the character before the match accept a plus sign, a minus sign and a space (measured before the review: each of the 15 patterns still matched a built value with each of the three markers in front). The new plan keeps the scan of `task.md` and `change.diff` both as stored and with each line's first character removed, replaces the test by one that can be built (a matching value on an added diff line), tests the small function that gives the two forms of a line directly, says in its Constraints that no behaviour test can tell the two scans apart, and names this departure as one the coordinator approves with the plan (M2).

### Blocking findings the new plan must repair

- M1 (safety): the secret scan of a case-list line read only the stored JSON text, in which a quote inside a text is written with a backslash and a line break as a backslash and the letter n, so a double-quoted password inside a text field, and a key at the start of a second line of such a text, matched no pattern. The new plan scans every list line as stored (the header too; one imported pattern matches only the stored form) and also every decoded text value and every key of the record at every depth, split at line breaks. Failing-first tests: a double-quoted value inside a text field; a key at the start of a second line.
- M3: an unreadable list must give exit code 2 (the command section above). `formats.read_records_raw` raises a decoding error or an operating-system error, not `FormatError`, for a list that is not valid UTF-8, is a folder or cannot be read. The command turns these into one line on the error stream and exit code 2; one test uses a list that is not valid UTF-8 and one a list path that is a folder.
- M4: a secret refusal names the file and the line number. The code that scans a list line must know its line number in the list; one test reads the sentence of a `secret` refusal on a record and finds the list file's name and the right line number. This test and the test that the sentence holds no secret text are the named exceptions to "tests assert on codes only".
- M5 (safety): every list line is scanned whatever other fault its record has (an invalid identifier, a missing folder), by exactly one owner, so that one fault gives one `secret` refusal. A case identifier is printed only when it passed the name rule; a refusal about a record with an invalid identifier gives `-` as the case and the list line number in the sentence. No refusal sentence holds text taken from a record or a file. Tests combine a secret with an invalid identifier and with a missing folder, and one test puts a built secret value into the identifier and finds no part of it in the output.

### Medium findings the new plan must not repeat

- M6: an absent `pilot/` or `scored/` folder counts as empty; an entry with either name that is not a directory is refused as a stray entry; one test checks a set with only pilot cases and no `scored/` folder.
- M7: `tests/sample.py` run as a script must put the experiment folder on the import path itself; the rule "no path code" holds for `check_cases.py` only.
- M8: the rule that recognises acceptance criteria must end the block at a heading of any level and at any other non-blank line that is not a bullet; tests for bullets under a `###` heading and under a plain label after the criteria.
- M9: the diff reader must say what happens to a line that starts with a plus or a minus sign outside a block and is not a file header line (a stale block header), and test it.
- M10: a carried bullet for the case batches (parts 06 to 09): the automatic file fixers for trailing spaces, the end of a file and line endings (`.pre-commit-config.yaml` lines 9 to 36) do not exclude the experiment folder and can change a saved `change.diff`.
- M11: each row of the list test states its full set of expected codes, and the plan says how a row is built so that no unlisted code comes back (a changed identifier leaves a folder with no record; a copied record repeats package and task).
- M12: the removal trial runs only the one test file that holds the new test, because another test file reads `SPEC.md` and `DESIGN.md`, which the private copy does not hold.
- M13: two limits of the secret scan are stated in the Constraints as known limits, with no new pattern in this change: (a) nobody has measured how many real candidates the patterns refuse; (b) the imported patterns match neither an opaque value in quotes after an API key or token name nor a quoted field name followed by a colon and a quoted value. Limit (b) is a limit of the repository's shared patterns and is reported to the coordinator.
- M14: a symbolic link is never followed: a case folder, `pilot` or `scored` that is a link is refused, with a test.
- M15: an identifier that is not a text (a number, a list, an object) is refused by the name rule and takes no part in the comparison of repeated identifiers; the test also uses a list.
- M16: the test that scans the change's own files leaves out compiled cache folders (`__pycache__`).
- M17 (note, cheap to close): the secret scan of a readable case file runs even when the other file is missing or not valid UTF-8.

## Revision 1

- Replaces package: TASK-WF-plan1873BRequest-20261226-000459 (archived under .dev/tasks/archive/TASK-WF-plan1873BRequest-20261226-000459/)
- Review report: .dev/reflect/pre-plan1873BRequest-20261226001800/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan1873BRequest-20261226-003540 (archived under .dev/tasks/archive/TASK-WF-plan1873BRequest-20261226-003540/)
- Review report: .dev/reflect/rereview-plan1873BRequest-20261226004500/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
