---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan1873ARequest-20261225-181219
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Review experiment, sub-issue 1873, first of three change requests: specification files and record formats

Source: ./source.md
Goal: The folder `.dev/eval-workspaces/exp-find-then-disprove/` exists with the tracked specification and design and a tested reader and writer for each of the five versioned record formats, with no model call and no network use, in fewer than 1,500 counted changed lines.

## Constraints

- Scope is the first of three change requests for sub-issue 1873 (./source.md, "Scope change"): the specification files and the five record formats. The diff reader, the case checker, its command, the candidate list, the seeded draw and the trimming rule are not built here. This plan creates no `ftd/difflines.py` and no `tests/test_difflines.py`. No extra abstraction is added to make the pieces independent: the later pieces import from this one.
- Where ./source.md's last section ("Regeneration after the third review") differs from the text before it, the last section wins.
- Every delivery file is under `.dev/eval-workspaces/exp-find-then-disprove/` (below: "the folder"). Nothing under `src/`, `tests/`, `.claude/`, `docs/` or any installed command, skill, agent or hook is changed.
- Size (./source.md, "How the 1,500-line limit is counted" and "Scope change"): code, tests, data and documents count; the task records under `.dev/tasks/` do not. Estimate per file, an estimate and not a cap: SPEC.md 481 and DESIGN.md 167 (both measured); README.md 15; `ftd/__init__.py` and `tests/conftest.py` 6 together; `ftd/formats.py` 240; `tests/test_scaffold.py` 20; `tests/test_formats_case_list.py` 130; `tests/test_formats_rows.py` 210; `tests/test_formats_labels_checks.py` 80. Code and tests about 690, total about 1,350. Task 5 measures the real count. If the measured count passes 1,500, the executor stops and reports to the coordinator before anything is submitted.
- Tests that share one shape are written as one table-driven test (pytest `parametrize`), to keep the count down.
- Test-first: in every task the tests are written first and seen to fail, and the failing run is saved under `./artifacts/` before the code that makes them pass is written. A saved test run holds the command, the exit code and at most the last 15 lines of output.
- Tests make no model call and no network connection, read no version-control data and start no process. They run with `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`; the default test run does not collect this folder (`pyproject.toml:103`).
- No model name is written into any file under the folder's `ftd/` and `tests/` directories. SPEC.md and DESIGN.md are byte copies of documents that name models, and are exempt.
- Files are opened only by `formats.read_records_raw` (which `formats.read_records` calls), `formats.write_records` and the tests. Every validation function takes data and returns data.
- Python runs through `uv` only. No new dependency: this piece uses the standard library only and imports no existing project module.
- No sentence in any delivered file says that sub-issue 1874 builds on a file of this plan; the design gives that sub-issue its own `ftd/numbered_diff.py`.
- Carried to the second change request (diff reader, case checker and command); the same items are listed in `./artifacts/carried-repairs.md`, which exists beside this plan. The diff reader: the file `ftd/difflines.py` with the rules and tests of ./source.md, section "The diff reader", and the README sentence that it is a new file and not a rename of the design's `ftd/numbered_diff.py`. Findings of the third review about the reader: the input is a standard Git diff with `a/` and `b/` prefixes, the key is the new-side path without `b/`, and a new-side path in any other form is defined, with a test (M3); text after the closing `@@` of a hunk header is accepted, with a test (M4); a hunk that is cut short is refused, with a test (M10); a test that an added line starting with two plus signs is read as content (M8, reader part); diff lines are split at the newline character only (M12, reader part); the test wording "the diff's only change" means the first file's only change (M15); an empty case-list file, blank lines and a key written twice in one line are decided when the second plan is written (M14).
- Carried to the second, from the earlier reviews: the case layout of the design (`cases/case-list.jsonl`, `cases/pilot/<id>/`, `cases/scored/<id>/`); the 130-line and the 24 KB limit each with their own refusal code and failing-first test; the documented command run once as documented with its output saved, and how it finds the `ftd` package; the refusal of a case whose text matches the existing secret patterns, with the test value built at run time.
- Carried to the second, blocking findings of the second review: the secret check covers every stored line of the case list including the header, `task.md` and `change.diff` both as stored and with each line's first character removed, and a case folder holding any other file is refused, with four failing-first tests that assert on codes only and no refusal sentence quoting matched text (finding M1 of that review, Safety); exactly five security or data-loss defects among the scored planted cases, with a six-defect test and a code and sentence that do not say "too few" (M2 of that review, Decision); the empty-diff refusal fires only when nothing is added and nothing is deleted, a deletion-only clean case and a whole-file deletion pass, a diff with no hunk is refused, and a planted case still needs an added line in its places (M3 of that review, parts 3 to 5, Decision).
- Carried to the second, medium findings of the second review and earlier limits: case names checked against `use` (M5); a case folder that lacks one of its two files (M8); all refusals against the design's "first refusal" (M9); a command test with `--full` (M10); size limits measured on the stored line (M12); how `tests/sample.py` finds the package (M14); the negative tests for a wrong pilot mix and a scored count other than 30; the refusal of a list that holds only its header.
- Carried to the third (candidate list, seeded draw, trimming rule): the two failing-first tests about the draw and about a criterion that cites a file under `artifacts/`; the check that the same seed gives byte-identical output; and the question for the selection rule, raised with the coordinator when that plan is written: a clean case with no added line can be blocked by the two-step review only through a protected finding (specification lines 160 and 164).

## Phase 1: The folder and its tracked specification

## Task 1: Add SPEC.md, DESIGN.md and the test scaffold

Before creating any file, save the start state as `./artifacts/t1-start.txt` (./source.md, findings M2 and M13). It holds two things. First, the starting commit id, the output of `git rev-parse HEAD`. Second, the untracked-file remainder: the output of `git status --short --untracked-files=all`, which lists each untracked file on its own line, with every line removed whose path is under the folder, under `.dev/tasks/`, or under one of the four working folders that are already untracked and are never committed (`.dev/brainstorms/`, `.dev/decisions/`, `.dev/issues/1671/`, `.dev/reflect/`). This file is the baseline of the scope check in Task 5.

Create the folder with these files:

- `.dev/eval-workspaces/exp-find-then-disprove/SPEC.md`: a byte-for-byte copy of `.dev/brainstorms/20261225-134601-exp-find-then-disprove/merged-requirements.md`.
- `.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md`: a byte-for-byte copy of `.dev/brainstorms/20261225-134601-exp-find-then-disprove/design-spec.md`.
- `.dev/eval-workspaces/exp-find-then-disprove/ftd/__init__.py`: empty package marker ("ftd" is short for "find, then disprove").
- `.dev/eval-workspaces/exp-find-then-disprove/tests/conftest.py`: puts the folder on the import path so that `import ftd` works when the tests are run by path.
- `.dev/eval-workspaces/exp-find-then-disprove/tests/test_scaffold.py`: one test that imports `ftd`, and one that computes the sha256 of SPEC.md and of DESIGN.md and compares each with a digest written in the test, so that a silent later edit of either file fails.

Acceptance criteria:
- The sha256 of SPEC.md equals that of `.dev/brainstorms/20261225-134601-exp-find-then-disprove/merged-requirements.md` and the sha256 of DESIGN.md equals that of `design-spec.md` in the same folder; both pairs are saved in `./artifacts/t1-copies.txt`, and the two digests in `tests/test_scaffold.py` are the same values.
- `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q` passes; the failing run from before the copied files and the package existed is saved as `./artifacts/t1-red.txt` and the passing run as `./artifacts/t1-green.txt`.
- `./artifacts/t1-start.txt` exists, was written before the folder was created, and holds the starting commit id and the untracked-file remainder taken with `--untracked-files=all` (one line per file, not per folder).

## Phase 2: The record format base and the case list

## Task 2: Build the versioned record base and the case-list format

Depends on: Task 1

Create `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py` and `.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_case_list.py`. Rules come from SPEC.md, section 4 ("Shared formats", the "Case list" row), FR-05 and FR-06, and from ./source.md, "Record formats: the field lists to use" and "Medium findings the new plan must not repeat".

Every record is one JSON object on one line of a JSON Lines file and carries a `format` field. `formats.py` holds one table of known format strings with their required fields, one `FormatError`, and three functions:

- `read_records_raw(path, format)` returns, for each record of the file, the pair of the validated record and the exact text of its line without the line end.
- `read_records(path, format)` returns only the records, by calling `read_records_raw`.
- `write_records(path, format, records)` writes the validated records so that writing the same records twice gives the same bytes.

This task puts the first format into the table; Tasks 3 and 4 add the other four. The rules below are written once in `formats.py` and used by all five formats:

- Reader and writer both refuse a record whose `format` is missing or is not the known string, and both refuse a record with a missing required field; the reader names the line number in its error. The writer also refuses a `format` argument that is not in the table.
- The reader splits the file at the newline character only. It never uses a function that also breaks at other characters (Python's `splitlines`), so a text value that holds such a character stays inside its record.
- A field the format does not know is not refused, at any level of a record: at the top level and inside every object the format describes (in this task `defect`, `ruling` and each entry of `places`). The reader keeps it in the record and in the raw line. The writer writes, at each level, known keys in their fixed order and then unknown keys in sorted order.
- Every field described as true or false must be a real JSON true or false when read and when written; a string such as `"false"` or a number in its place is refused.
- Every field described as an integer must be a real integer; a true or false in its place is refused.
- Every field with a listed set of values refuses, on read and on write, a value outside the set.

The case-list format is `ftd-case-list/1`. The first record of the file is a header: `record` = `header`, `seed` (an integer). Every later record is one case with these fields: `id`; `kind` (`planted` or `clean`); `use` (`scored`, `pilot` or `spare-pilot`); `package`; `task`; `start_snapshot`; `end_snapshot`; `changed_lines`; `criteria_removed`; `constraints_removed`; `task_sha256`; `diff_sha256`; `ruling` (an object with `reader`, `made_by`, `date`, `verdict`); optional `note` (the reason for a replaced candidate or for a second case from one package). A planted case also has `defect`: an object with `kind`, `safety` (true for security or data loss, a real true or false), `original_lines`, `wrong_result` (a non-empty sentence) and `places` (a non-empty list of objects with `file`, `start`, `end`, where `start` and `end` are integers, line numbers in the new file, and `start` is not above `end`).

Acceptance criteria:
- Tests in `tests/test_formats_case_list.py` cover: a record with an unknown version string is refused by the reader; a record with no `format` is refused; the writer refuses a `format` argument that is not in the table; a case record missing a required field is refused by the writer and, when written by hand into a file, by the reader, whose error names the line number; a planted case without `defect` is refused and a clean case with `defect` is refused; a planted case with an empty `places` list is refused and one with an empty `wrong_result` is refused; a `places` entry whose `start` is above its `end` is refused; a planted case whose `defect.safety` is the string `"false"` is refused; a `kind` and a `use` outside their listed values are refused; a header whose `seed` is `true` is refused; a file whose first record is not the header is refused; write, read, write again gives byte-identical files.
- A test writes one line by hand with an extra unknown field at the top level and one inside `defect`, and shows that `read_records_raw` returns that line's exact text, that `read_records` returns the same records without the text, and that both unknown fields are still present after write, read, write.
- A test stores a case whose `note` holds the character U+2028 and reads the file back as the same number of records, with the `note` unchanged.
- The failing run is saved as `./artifacts/t2-red.txt` and the passing run as `./artifacts/t2-green.txt`.
- `formats.py` opens files only inside `read_records_raw` and `write_records`; its validation functions take and return plain data.

## Phase 3: The finding and the repeat row

## Task 3: Add the finding and repeat-row formats

Depends on: Task 2

Extend `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py` and create `.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_rows.py`. Rules come from SPEC.md, section 4 (the "Finding" and "Repeat row" rows), FR-11, FR-26, FR-35 and FR-38, and from ./source.md, "Blocking findings the new plan must repair" (M1) and "Medium findings the new plan must not repeat" (M5 to M8, M11). The four answer names are those of today's review prompt, `src/superclaude/skills/sc-implement-protocol/refs/qa.md:345` (the `chk=` line: `amiss`, `false`, `harm`, `constraint`). The general rules of Task 2 (unknown keys kept at every level, real true or false, real integers, listed sets) apply to every object named here, including `status`, `tokens`, `b_today` and each entry of `calls` and of `findings`.

Finding, format `ftd-finding/1`: `id`; `scope` (a criterion id or the word `scope`); `file`; `line`; `anchor`; `answers` (an object with exactly the keys `amiss`, `false`, `harm`, `constraint`, each a real true or false); optional `covers`; `fix`; `text`; and, only for the two-step review, `safety_tag` (a real true or false), `signals` (a list drawn from `tag`, `wordlist`, `scan`) and `disprove_outcome` (`kept`, `disproved`, `unproven`, or null for a protected finding). A finding record does not say which review produced it, so these three fields are an optional group: each is checked when present and none is required.

The place of a finding, in the long form and in the short form below: `file` is a non-empty string or null, and `line` is one integer, a two-integer list for a range whose first number is not above its second, or null. Null means the reply gave no usable place; the program never guesses a line number a reply did not give (SPEC.md, the two "boundary rules" lines on a finding with no usable place). Both keys must be present: a record without a `file` key or without a `line` key is refused.

Repeat row, format `ftd-repeat-row/1`: `study`; `root_hash`; `scored` (a real true or false); `case`; `arm` (`A` or `B`); `repeat` (the integer 1, 2 or 3); `status` (an object with `state` = `valid` or `failed`, and for `failed` also `reason` and `class` = `outside` or `own`); `outcome`; `blocked`; `place_match`; `started`; `calls` (a list, which may be empty when no call could be started); `invalid_attempt_tokens`; `findings`; and for arm `B` also `b_today` (an object with `blocked` and `place_match`).

What a row holds depends on its `status.state` (./source.md, M1), so that a failed repeat is stored without made-up values:

- When `state` is `valid`: `outcome` is exactly one of the strings `blocks`, `does not block` and `cannot-verify`, spelled as in SPEC.md FR-11; `blocked`, `place_match` and the two values of `b_today` are each a real true or false.
- When `state` is `failed`: `outcome`, `blocked`, `place_match` and the two values of `b_today` are each null. A true, a false or a string in one of them is refused.

Each entry of `calls`: `step` (`review`, `find` or `disprove`); `ask` (the integer 1 or 2); `attempt` (an integer from 1); `timed_out` (a real true or false); `requested_model` (a non-empty string); `served_model` (a non-empty string or null); `tokens` (an object with `input`, `cache_read`, `cache_write`, `output`, each an integer or null, where null means unknown and is never written as 0); `seconds` (a number or null); `reply_id` (a non-empty string or null). For `served_model` and `reply_id`, null means that no value was found; it says nothing about proof, and an empty text is refused so that it is never used in place of null. A null `reply_id` never counts as a repeated identifier; this sentence is written as a comment beside the field in `formats.py`, for the later code that compares identifiers. The format never compares a model field with any name.

Each entry of `findings` (the short form, without the finding's text): `id`; `claim_sha256`; `file`; `line`; `grade` (`blocking`, `minor` or `note`); `protected`, `find_tag` and `cites_added_line` (each a real true or false); `outcome` (the finding's disprove result: `kept`, `disproved`, `unproven`, or null when the finding was protected or the review has no disprove step; a format decision of this plan, finding M4).

Acceptance criteria:
- Tests in `tests/test_formats_rows.py` cover, for the finding: an unknown version string is refused; three answers or an unknown answer key is refused; `line` null is accepted and reads back as null; `line` as a two-integer list is accepted; `line` as a list whose first number is above its second is refused; `line` as a string is refused; a missing `line` key is refused; `file` null is accepted and reads back as null, and an empty `file` text is refused.
- Tests cover, for the call entry: one without `step`, `ask`, `attempt` or `timed_out` is refused; `timed_out` as the string `"false"` is refused; a null token counter reads back as null, not 0; `served_model` null and `reply_id` null are each accepted and read back as null; an empty text in `served_model` or in `reply_id` is refused; an empty text, a null and a missing key in `requested_model` are each refused (finding M1); `seconds` null is accepted; a row whose `calls` is an empty list is accepted; a row with two calls whose `reply_id` are both null is accepted.
- Tests cover, for the repeat row: an unknown version string is refused; an arm `A` row with `b_today` is refused and an arm `B` row without it is refused; a `failed` status without `class` is refused; a failed row with `outcome`, `blocked`, `place_match` and both `b_today` values null is accepted; a failed row whose `blocked` is `true` is refused; a row that differs from that accepted failed row only in holding a string in `outcome` is refused (finding M2); a valid row whose `blocked` is null is refused and a valid row whose `outcome` is null is refused; an outcome `does-not-block` (with hyphens) is refused and `does not block` is accepted.
- Tests cover, for the short finding: one that carries a `text` field is refused; `line` as a string is refused; `protected` as the string `"true"` is refused; an `outcome` outside its listed values is refused (finding M4).
- One table-driven test refuses one value outside the listed set for each of `arm`, `repeat`, `state`, `class`, `step`, `ask`, `grade`, `signals` and `disprove_outcome`, and refuses `true` in place of the integer in `repeat` and in `ask`.
- A test puts an unknown key inside a call entry and shows it is still present after write, read, write; write, read, write again gives byte-identical files for both formats.
- The failing run is saved as `./artifacts/t3-red.txt` and the passing run as `./artifacts/t3-green.txt`.

## Phase 4: The label and the check record

## Task 4: Add the label and check-record formats

Depends on: Task 3

Extend `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py` and create `.dev/eval-workspaces/exp-find-then-disprove/tests/test_formats_labels_checks.py`. Rules come from SPEC.md, section 4 (the "Label" and "Check record" rows) and FR-24. The general rules of Task 2 apply.

Label, format `ftd-label/1`: `study`; `root_hash`; `case`; `arm` (`A` or `B`); `repeat` (the integer 1, 2 or 3; finding M3); `finding`; `question` (`catch`, `clean-block` or `dismissed-security`); `answer` (`yes`, `no` or `unsure`); `reader`; `date`.

Check record, format `ftd-check/1`: `study`; `root_hash`; `moment` (`start`, `before-call` or `after-last-call`); `passed` (a real true or false); `first_differing_file` (a path, or null when `passed` is true).

Acceptance criteria:
- Tests in `tests/test_formats_labels_checks.py` cover: an unknown version string is refused for both formats; an `answer`, a `question` and a `moment` outside their listed values are each refused; an `arm` and a `repeat` outside their listed values and `true` in `repeat` are each refused (finding M3); a failed check record with no `first_differing_file` is refused and a passed one with a file named is refused; a check record whose `passed` is the string `"true"` is refused; write, read, write again gives byte-identical files.
- A test asserts that the table of known formats in `formats.py` holds exactly these five format strings: `ftd-case-list/1`, `ftd-finding/1`, `ftd-repeat-row/1`, `ftd-label/1`, `ftd-check/1`.
- The failing run is saved as `./artifacts/t4-red.txt` and the passing run as `./artifacts/t4-green.txt`.

## Phase 5: The README and the record of the whole change

## Task 5: Write README.md and record the size and the checks of the whole change

Depends on: Task 4

Create `.dev/eval-workspaces/exp-find-then-disprove/README.md`, at most 15 lines. It says: what the folder is (the experiment of issue 1671 and its sub-issue 1873); that SPEC.md wins over DESIGN.md; how to run the tests (`uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`); that this first change request adds `ftd/formats.py` for the five record formats; that the diff reader, the case checker and the case draw come in later change requests; and that `private/` is never tracked. The README names no model and mentions no rename.

Then record the state of the whole change under `./artifacts/`, after every other task is complete. The size and scope records measure every file whatever its state (./source.md, M2), so that a file that was already staged or committed is counted and checked like any other.

Acceptance criteria:
- `README.md` exists, has at most 15 lines and holds each of the six statements above.
- `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q` passes in full (saved as `./artifacts/t5-all-tests.txt`).
- `./artifacts/t5-no-network.txt` holds the output of a search of `ftd/` and `tests/` for import statements of `socket`, `urllib`, `requests`, `http` and `subprocess` (a line that starts, after optional spaces, with `import` or `from` followed by one of these names), and it is empty. The bare words in a comment do not count.
- `./artifacts/t5-no-model-name.txt` holds the output of a case-insensitive search of `ftd/` and `tests/` for the words `haiku`, `sonnet`, `opus`, `fable`, `glm`, `gpt`, `grok`, `qwen` and `muse`, and it is empty.
- `./artifacts/t5-size.txt` lists every file of the folder exactly once, whether it is committed, staged, changed or untracked, with ignored files left out (the paths that `git ls-files --cached --others --exclude-standard` reports for the folder, so that `__pycache__` and `.pytest_cache` are left out), each with its line count, then the total and the subtotal of code and tests beside the estimate of about 690. The total is under 1,500; if it is not, the task is not complete and the executor stops and reports to the coordinator. The file ends with the sentence that the count is taken again from the commit with `git diff --numstat origin/integration...HEAD` without `.dev/tasks` when the change is submitted, and that the pull request text gives the counted lines and the task-record lines apart.
- `./artifacts/t5-scope.txt` holds three listings and their result. The paths that differ between the starting commit id saved in `./artifacts/t1-start.txt` and HEAD (`git diff --name-only <that id> HEAD`); the staged paths (`git diff --name-only --cached`); the changed tracked paths (`git diff --name-only`). Every path of the three listings is under the folder or under `.dev/tasks/`. The file also holds the present untracked-file remainder, taken and filtered exactly as in Task 1, and it equals the remainder saved in `./artifacts/t1-start.txt`. If a path lies elsewhere or the remainders differ, the task is not complete.
- `make test`, `make lint` and `make verify-sync` are each run once after every other criterion of this plan is met, and `./artifacts/t5-repo-checks.txt` holds for each the command, the exit code and at most its last 10 lines of output, never the full log. All three exit codes are 0. If one fails, the task is not complete: when the failing test or file is one this change did not touch, the executor records the failing names in the same file, stops and reports to the coordinator, and never records the check as passing.
