review: 3 of 4

# Plan re-review: issue 1671 (the experiment comparing a one-step and a two-step code review), part 01, second change request

## In plain words

Background: this re-checks the revised plan for the saved-diff reader, the test-case checker and its command, after the last review found four blocking faults.
What each answer does: No answer needed.
Risks: nobody ran any code, and two small weaknesses remain that do not block.

**Verdict: PASS (with notes).** All four earlier blocking faults are fixed, and the changed lines bring no new blocking fault. Two Medium findings are listed below.

| Status | Result |
|---|---|
| DONE | Re-checked the four earlier blocking faults and the changed lines. |
| NEXT | The coordinator approves or refuses the plan, including its two stated departures from the request. |

## Step 1: evidence block

These lines are copied from the coordinator's `diff -w` output in the brief. I ran no command.

### BEFORE (baseline)

```text
< slug: TASK-WF-plan1873BRequest-20261226-000459
< - Plan decision, refusal codes. Per case: `changed-byte`, `over-lines`, `over-bytes`, `empty-diff`, `no-hunk`, `cut-short-hunk`, `diff-path`, `snapshot-id`, `no-criterion`, `ruling-missing`, `ruling-not-confirmed`, `ruling-own-case`, `missing-file`, `extra-file`, `not-utf8`, `place-outside-diff`, `place-no-added-line`, `secret`. Per list: `bad-id`, `repeated-id`, `same-task`, `second-package-no-note`, `no-folder`, `no-record`, `header-only`, also `secret` (a line of the list) and `extra-file` (a stray entry), and, only when the full set is asked for, `scored-count`, `pilot-mix`, `safety-count`.
< - Plan decision, criterion rule: SPEC.md FR-04 says "At least one acceptance criterion must remain." and gives no rule a program can apply. The smallest rule: in `task.md`, a criterion is a line that starts with `- ` followed by a character that is not a space, and that lies after the first line whose text without surrounding spaces is exactly `Acceptance criteria:` and before the first later line that is not blank, does not start with `- ` and does not start with a space, or the end of the file. The block of criteria therefore ends at a heading of any level and at a plain label such as `Constraints:`. The trimming rule of the third change request writes `task.md` in this form.
< - Plan decision, ruling: a ruling confirms a case only when its `verdict` is exactly the text `confirmed`. `reader`, `made_by`, `date` and `verdict` must each be a text with a character that is not a space. `reader` and `made_by` are compared without surrounding spaces and without regard to letter case.
< - Plan decision, second case from one package: among `scored` records, a later record with the same `package` as an earlier one and a different `task` is allowed only with a `note` that is a text with a character that is not a space (SPEC.md FR-01: "the case list records why"); without it the code is `second-package-no-note`.
< `tests/sample.py` builds a made-up valid case set in a folder it is given: `case-list.jsonl` written with `formats.write_records`, and one folder per case under `pilot/` or `scored/` holding exactly `task.md` and `change.diff`, with `task_sha256` and `diff_sha256` computed at build time. Its function takes the numbers of planted and clean scored cases (default one each) and how many scored planted cases are security or data loss, and always adds the three pilot cases (`p1` clean pilot, `p2` planted pilot, `p3` planted spare pilot). Each `task.md` holds an `Acceptance criteria:` line with one criterion; each planted case has one accepted place that lies on shown lines of its diff and holds an added line; every ruling has `verdict` `confirmed` and a `reader` different from `made_by`; every case has its own `package`. Run as a script with one folder argument it builds the full set (15 planted of which five security or data loss, 15 clean, three pilot) there; Task 5 uses that. No sample case file is committed. `tests/sample.py` puts the folder on the import path itself, with the same statement as `tests/conftest.py:6`, so that it can import `ftd` when it is run as a script; the rule of Task 5 on path code holds for `check_cases.py` only. Tests import it as `sample`: the tests folder is on the import path under pytest's default import mode, as `tests/test_formats_rows.py:5` already imports `test_formats_case_list`.
< - `ruling-missing`, `ruling-not-confirmed`, `ruling-own-case`: by the plan decision on the ruling.
< - One table-driven test in `tests/test_casecheck_case.py` changes one thing in a valid sample case and asserts the returned codes, one row per refusal: one byte of `task.md` changed and one byte of `change.diff` changed (`changed-byte`); a missing `task.md`, a missing `change.diff`, `task.md` as a folder (`missing-file`); an extra file and an extra folder (`extra-file`); invalid UTF-8 in `task.md` (`not-utf8`); a diff with no hunk (`no-hunk`); a diff whose one hunk holds context lines only (`empty-diff`); a cut-short hunk (`cut-short-hunk`); a new-side path without `b/` (`diff-path`); a `start_snapshot` of 39 characters, an `end_snapshot` with an upper-case letter and a snapshot that is a number (`snapshot-id`); a `task.md` with no line under `Acceptance criteria:` that starts with `- `, one with no such heading, one whose only bullets after the heading lie under a `### ` heading and one whose only bullets lie under a plain `Constraints:` label (`no-criterion`); an empty `reader`, an empty `made_by`, an empty `date`, a `verdict` of spaces only (`ruling-missing`); a `verdict` other than `confirmed` (`ruling-not-confirmed`); a `reader` that equals `made_by` apart from letter case and surrounding spaces (`ruling-own-case`); a place whose file is not in the diff and one whose last line is not shown (`place-outside-diff`); a place that covers only context lines (`place-no-added-line`).
< Add one loading function for the cases folder (the pairs of `formats.read_records_raw(<cases folder>/case-list.jsonl, "ftd-case-list/1")`, the entry names of the cases folder, and of `pilot/` and of `scored/` when each is a directory and not a symbolic link, with, for each entry, whether it is a directory, a regular file or a symbolic link) and `check_list(cases_folder, full=False)`. A list that cannot be read is not a refusal: `formats.FormatError`, a decoding error (a list that is not valid UTF-8) and an operating-system error (a missing list file, a list path that is a folder, a file that may not be read) are passed on to the caller. `check_list` returns the list-level refusals below, then the refusals of `check_case` for each record in list order.
< - `second-package-no-note`: by the plan decision on a second case from one package.
< - One table-driven test in `tests/test_casecheck_list.py` changes a valid sample set and asserts the full set of returned codes of each row; a row is built so that only its listed codes come back. Rows that change the identifier of one record also remove that case's folder: a scored record named `planted-01`, a scored record named `c31`, a scored record named `p1`, a pilot record named `c01`, an `id` that is a number and an `id` that is a list (`bad-id` only). A record added with the `id` of an existing case and its own `package` and `task` (`repeated-id` only); a record added with a new `id`, its own folder and the `package` and `task` of an existing case (`same-task` only); a second scored record of one package with a different task and no `note`, and one whose `note` is spaces only (`second-package-no-note` only); a record whose folder is removed (`no-folder` only); a scored case folder moved under `pilot/` (`no-folder` and `no-record`); a case folder with no record (`no-record` only); a stray file in the cases folder, a file under `scored/` and a plain file named `scored` in a set with no scored case (`extra-file` only); a case folder replaced by a symbolic link to a valid case folder outside the set (`extra-file` and `no-folder`); a list that holds only its header, with no case folder (`header-only` only).
< - A test shows that a second scored record of one package with a different task and a `note` passes.
< - A test shows that `check_list` raises `formats.FormatError` for a list with a broken line, and a decoding error for a list that is not valid UTF-8, and returns no refusal for either.
< Output and exit code: with no refusal it prints one line that gives the number of cases that passed and exits 0. Otherwise it prints one line per refusal, holding the code, the case identifier and the sentence in that order, and exits 1. A usage error, a missing cases folder and a list that cannot be read print one line on the error stream and exit 2; a list that cannot be read is any `formats.FormatError`, decoding error or operating-system error that `check_list` passes on (a broken line, a list that is not valid UTF-8, a missing list file, a list path that is a folder). The error line gives the path and the error's own text; the messages of `ftd/formats.py` name line numbers and fields of the format and quote no value and no unknown key. No traceback is printed. It starts no process and opens no network connection.
```

### AFTER (candidate)

```text
> slug: TASK-WF-plan1873BRequest-20261226-003540
> - Plan decision, refusal codes. Per case: `changed-byte`, `over-lines`, `over-bytes`, `empty-diff`, `no-hunk`, `cut-short-hunk`, `diff-path`, `snapshot-id`, `no-criterion`, `ruling-missing`, `ruling-not-confirmed`, `missing-file`, `extra-file`, `not-utf8`, `place-outside-diff`, `place-no-added-line`, `secret`. Per list: `bad-id`, `repeated-id`, `same-task`, `second-package-no-note`, `package-over-limit`, `no-folder`, `no-record`, `header-only`, also `secret` (a line of the list) and `extra-file` (a stray entry), and, only when the full set is asked for, `scored-count`, `pilot-mix`, `safety-count`.
> - Plan decision, criterion rule: SPEC.md FR-04 says "At least one acceptance criterion must remain." and gives no rule a program can apply. The smallest rule: in `task.md`, a criterion is a line that starts with `- ` followed by a character that is not a space, and that lies after the first line whose text without surrounding spaces is exactly `Acceptance criteria:` and before the first later line that is not blank and whose text without leading spaces does not start with `- `, or the end of the file. An indented bullet neither counts as a criterion nor ends the block. The block of criteria therefore ends at a heading of any level and at a label such as `Constraints:`, indented or not. The trimming rule of the third change request writes `task.md` in this form.
> - Plan decision, ruling: a ruling confirms a case only when its `verdict` is exactly the text `confirmed`. `reader`, `made_by`, `date` and `verdict` must each be a text with a character that is not a space.
> - Departure from ./source.md item 6, which the coordinator approves or refuses with this plan: a `reader` equal to `made_by` is not refused. SPEC.md FR-33 says "Each ruling and each label records who or what made it.", and `made_by` is the format's field for that (`ftd/formats.py:175`), not the maker of the case, so a reader who records their own ruling writes the same name in both. The case record has no field for who planted a case, so this checker cannot test that the reader did not plant it (SPEC.md FR-08, FR-33).
> - Plan decision, second case from one package: among `scored` records, the second record with the same `package` as an earlier one and a different `task` is allowed only with a `note` that is a text with a character that is not a space (SPEC.md FR-01: "the case list records why"); without it the code is `second-package-no-note`. A third or later `scored` record with one `package` is refused with `package-over-limit`, with or without a `note` (SPEC.md FR-01: "At most 1 scored case comes from one task package. A second case from a package is allowed only when the spares run out"). `package` values are compared by their JSON text. `pilot` and `spare-pilot` records are not counted.
> - Carried to later work, parts 06 to 09 (case batches): no program check enforces the rule of SPEC.md FR-08 and FR-33 that the reader did not plant the case, because the case record has no field for who planted it; the case batches keep that rule by hand.
> `tests/sample.py` builds a made-up valid case set in a folder it is given: `case-list.jsonl` written with `formats.write_records`, and one folder per case under `pilot/` or `scored/` holding exactly `task.md` and `change.diff`, with `task_sha256` and `diff_sha256` computed at build time. Its function takes the numbers of planted and clean scored cases (default one each) and how many scored planted cases are security or data loss, and always adds the three pilot cases (`p1` clean pilot, `p2` planted pilot, `p3` planted spare pilot). Each `task.md` holds an `Acceptance criteria:` line with one criterion; each planted case has one accepted place that lies on shown lines of its diff and holds an added line; every ruling has `verdict` `confirmed`; every case has its own `package`. Run as a script with one folder argument it builds the full set (15 planted of which five security or data loss, 15 clean, three pilot) there; Task 5 uses that. No sample case file is committed. `tests/sample.py` puts the folder on the import path itself, with the same statement as `tests/conftest.py:6`, so that it can import `ftd` when it is run as a script; the rule of Task 5 on path code holds for `check_cases.py` only. Tests import it as `sample`: the tests folder is on the import path under pytest's default import mode, as `tests/test_formats_rows.py:5` already imports `test_formats_case_list`.
> - `ruling-missing`, `ruling-not-confirmed`: by the plan decision on the ruling.
> - One table-driven test in `tests/test_casecheck_case.py` changes one thing in a valid sample case and asserts the returned codes, one row per refusal: one byte of `task.md` changed and one byte of `change.diff` changed (`changed-byte`); a missing `task.md`, a missing `change.diff`, `task.md` as a folder (`missing-file`); an extra file and an extra folder (`extra-file`); invalid UTF-8 in `task.md` (`not-utf8`); a diff with no hunk (`no-hunk`); a diff whose one hunk holds context lines only (`empty-diff`); a cut-short hunk (`cut-short-hunk`); a new-side path without `b/` (`diff-path`); a `start_snapshot` of 39 characters, an `end_snapshot` with an upper-case letter and a snapshot that is a number (`snapshot-id`); a `task.md` with no line under `Acceptance criteria:` that starts with `- `, one with no such heading, one whose only bullets after the heading lie under a `### ` heading and one whose only bullets lie under a plain `Constraints:` label and one whose only bullets lie under an indented `Constraints:` label (`no-criterion`); an empty `reader`, an empty `made_by`, an empty `date`, a `verdict` of spaces only (`ruling-missing`); a `verdict` other than `confirmed` (`ruling-not-confirmed`); a place whose file is not in the diff and one whose last line is not shown (`place-outside-diff`); a place that covers only context lines (`place-no-added-line`).
> - A test shows that a case whose ruling has a `reader` equal to its `made_by` passes.
> - A test shows that a `task.md` with an indented bullet before its top-level criterion passes.
> Add one loading function for the cases folder (the pairs of `formats.read_records_raw(<cases folder>/case-list.jsonl, "ftd-case-list/1")`, the entry names of the cases folder, and of `pilot/` and of `scored/` when each is a directory and not a symbolic link, with, for each entry, whether it is a directory, a regular file or a symbolic link) and `check_list(cases_folder, full=False)`. A list that cannot be read is not a refusal: `formats.FormatError`, a decoding error (a list that is not valid UTF-8) and an operating-system error (a missing list file, a list path that is a folder, a file that may not be read) are passed on to the caller. Before it reads the list, the loading function raises `OSError` when the cases folder or `case-list.jsonl` is a symbolic link: it is a list that cannot be read, and no case check runs. `check_list` returns the list-level refusals below, then the refusals of `check_case` for each record in list order.
> - `second-package-no-note` and `package-over-limit`: by the plan decision on a second case from one package.
> - One table-driven test in `tests/test_casecheck_list.py` changes a valid sample set and asserts the full set of returned codes of each row; a row is built so that only its listed codes come back. Rows that change the identifier of one record also remove that case's folder: a scored record named `planted-01`, a scored record named `c31`, a scored record named `p1`, a pilot record named `c01`, an `id` that is a number and an `id` that is a list (`bad-id` only). A record added with the `id` of an existing case and its own `package` and `task` (`repeated-id` only); a record added with a new `id`, its own folder and the `package` and `task` of an existing case (`same-task` only); a second scored record of one package with a different task and no `note`, and one whose `note` is spaces only (`second-package-no-note` only); a third scored record of one package, where the second and the third each have a different task and a `note` (`package-over-limit` only); a record whose folder is removed (`no-folder` only); a scored case folder moved under `pilot/` (`no-folder` and `no-record`); a case folder with no record (`no-record` only); a stray file in the cases folder, a file under `scored/` and a plain file named `scored` in a set with no scored case (`extra-file` only); a case folder replaced by a symbolic link to a valid case folder outside the set (`extra-file` and `no-folder`); a list that holds only its header, with no case folder (`header-only` only).
> - A test shows that a second scored record of one package with a different task and a `note` passes, also when a pilot record with its own task has the same package.
> - A test shows that `check_list` raises `formats.FormatError` for a list with a broken line, and a decoding error for a list that is not valid UTF-8, and returns no refusal for either. Another shows that it raises `OSError` and calls no `check_case` for a `case-list.jsonl` that is a symbolic link to a valid list, and for a cases folder that is a symbolic link to a valid set.
> Output and exit code: with no refusal it prints one line that gives the number of cases that passed and exits 0. Otherwise it prints one line per refusal, holding the code, the case identifier and the sentence in that order, and exits 1. A usage error, a missing cases folder and a list that cannot be read print one line on the error stream and exit 2; a list that cannot be read is any `formats.FormatError`, decoding error or operating-system error that `check_list` passes on (a broken line, a list that is not valid UTF-8, a missing list file, a list path that is a folder, a linked list or a linked cases folder). The error line gives the path and the error's own text; the messages of `ftd/formats.py` name line numbers and fields of the format and quote no value and no unknown key. No traceback is printed. It starts no process and opens no network connection.
```

## Earlier blocking faults

Line numbers below are in the revised plan.

**1. A ruling was refused when the reader and the ruling's author were the same name (M1): resolved.**
- The comparison and its refusal code are gone. A search of the plan finds no trace of either.
- A new test says equal names pass (line 133).
- Line 38 states the departure from the request and says the checker cannot test who planted a case. Line 49 passes that rule on to the later work that writes the cases.
- The specification sentence it quotes is at `SPEC.md:133`, and the field it names is at `ftd/formats.py:175`. The case record there has no field for who planted a case.

**2. A third case from one task package passed (M2): resolved.**
- A third or later scored case is now refused, with or without a written reason (line 42).
- Pilot cases are not counted, and package values are compared by their stored form.
- Both required tests are present (lines 168 and 171). The specification sentence is at `SPEC.md:113`.

**3. A case list that was a symbolic link (a shortcut to another file) was read through (M3): resolved.**
- The loader now stops before reading when the list or the cases folder is such a link (line 151).
- Both forms are tested (line 175), and the command reports them as an unreadable list with exit code 2 (line 186).

**4. An indented label did not end the block of acceptance criteria (M4): resolved.**
- The block now ends at the first non-blank line that is not a bullet, whether indented or not (line 36).
- An indented bullet neither counts nor ends the block. Both required tests are present (lines 131 and 134).

## Follow-up candidates

**F1. Medium, changed line: a linked cases folder typed with a trailing slash (line 151).**
- Linux treats `linked-folder/` as the target folder, so a link test on that raw text answers "not a link". Shell tab completion often adds the slash.
- Python's `Path` objects drop the slash and are safe. The plan names neither method, and its test does not try the slash.
- This goes wrong only if the builder tests the raw text.
- Fix: add the trailing-slash form to the linked-folder test.

**F2. Medium, changed line: the indented-label test can be written so it proves nothing (line 131).**
- The row does not say that the bullets under the indented label start at the left edge.
- If the test writer indents them too, the old faulty rule also passes the test.
- The rule itself (line 36) is clear, so this does not block.
- Fix: say "bullets at the left edge".

The earlier Medium finding about extra lines in a diff block (M5) was not re-checked, as the brief directs. It remains for the Medium repair pass.

## What I covered and what I did not

- **Read:** the brief, the prompt file, the prior report, the whole revised plan, `source.md` and `ftd/formats.py`. I searched `SPEC.md` for the sentences the changes depend on.
- **Reviewed:** the changed lines and the four earlier blocking faults. Unchanged text was used only as context.
- **Self-check:** I searched for one distinctive fragment of each quoted line, not the whole line. All 14 baseline and 18 candidate fragments were found at the expected lines.
- **Baseline:** I searched it but did not read it in full. The comparison relies on the coordinator's diff.
- **Not verified:** the three file checksums, since I can run no command. No code was run.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "M1", "status": "resolved"}
{"prior": "M2", "status": "resolved"}
{"prior": "M3", "status": "resolved"}
{"prior": "M4", "status": "resolved"}
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "other", "origin": "changed", "anchor": "Before it reads the list, the loading function raises `OSError` when the cases folder or `case-list.jsonl` is a symbolic link", "refs": [], "claim": "Medium: if the builder tests the raw path text for a link, a linked cases folder typed with a trailing slash is followed, and the planned test does not try that form."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "origin": "changed", "anchor": "one whose only bullets lie under an indented `Constraints:` label", "refs": [], "claim": "Medium: the test row does not say the bullets start at the left edge, and with indented bullets the old faulty criterion rule would also pass it."}
```
