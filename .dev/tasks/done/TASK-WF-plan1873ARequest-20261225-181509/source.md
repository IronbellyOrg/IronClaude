Sub-issue 1873 (part 1 of 12 of issue 1671), FIRST of three change requests: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, add the specification as SPEC.md (a byte copy of `.dev/brainstorms/20261225-134601-exp-find-then-disprove/merged-requirements.md`) and the design as DESIGN.md (a byte copy of `.dev/brainstorms/20261225-134601-exp-find-then-disprove/design-spec.md`), a short README.md, the readers and writers of the five versioned record formats (case list, finding, repeat row, label, check record) and the reader of a saved diff's lines. Scope and acceptance: @.dev/issues/1671/sub-issues/01-formats-draw-checker.md ; rules: section 4 ("Shared formats"), FR-05, FR-06, FR-11, FR-24, FR-26, FR-38 and NFR-02, NFR-03 of @.dev/brainstorms/20261225-134601-exp-find-then-disprove/merged-requirements.md ; layout: sections 2 to 4 of @.dev/brainstorms/20261225-134601-exp-find-then-disprove/design-spec.md . No model call, no network, no change outside that folder and `.dev/tasks`, fewer than 1,500 counted changed lines, no model name written into code or tests.

## Scope of this plan

The coordinator ruled (message msg_6eadf96fb83e, replacing the two-part cut of msg_a933ac4fba58) that sub-issue 1873 is delivered as three change requests, each with its own plan, review and approval. This plan covers the FIRST.

- In this plan: SPEC.md, DESIGN.md and README.md; `ftd/formats.py` with the readers and writers of the five record formats; `ftd/difflines.py`, the reader of a saved unified diff; their tests; the checks of the whole change.
- Second change request (own plan, written only after this one is approved): the case checker for one saved case and for the whole case list, its command file `check_cases.py`, the sample case set used by its tests.
- Third change request (own plan): the candidate list built from the finished task ledgers, the seeded draw, the trimming rule and their tests.
- "Keep it small: no extra abstraction to make the pieces independent; the second and third pieces import from the first" (coordinator, msg_6eadf96fb83e).

The plan's Constraints must hold a group "Carried to the later change requests" that lists, in meaning, the items of the section of that name below, so that the later plans can be checked against it. It is a group of bullets inside the Constraints, not a section after the last task, because the executor reads everything after a task heading as part of that task.

## How the 1,500-line limit is counted

The coordinator ruled (message msg_2d2d8b87df47) that the limit counts code, tests, data and documents, and does not count the task records under `.dev/tasks/`. The two copied documents are 648 lines (481 and 167). Estimate for this piece, per file, which the plan must repeat as an estimate and not as a cap: README.md 20; `ftd/__init__.py` and `tests/conftest.py` 6; `ftd/formats.py` 200; `ftd/difflines.py` 60; `tests/test_scaffold.py` 25; `tests/test_formats_case_list.py` 110; `tests/test_formats_rows.py` 130; `tests/test_formats_labels_checks.py` 70; `tests/test_difflines.py` 100. Sum of code and tests about 700, total about 1,370. The plan has one task that measures the real count before the commit; "If the measured count of a piece passes 1,500, stop and tell me before the push" (coordinator, msg_6eadf96fb83e).

The measurement must not count files that are not committed: Python cache folders (`__pycache__`, `.pytest_cache`) are left out, for example by listing only what `git ls-files --others --exclude-standard` plus `git diff --name-only` report under the folder. The count is taken again from the commit with `git diff --numstat origin/integration...HEAD` without `.dev/tasks`, and the pull request text gives the counted lines and the task-record lines apart.

## Requirements kept from the two failed plans (first review B1 to B9, where they touch this piece)

- B1. One named task requires `make test`, `make lint` and `make verify-sync` to be run and shown. The saved record holds only the command, the exit code and the closing summary lines of each, never a full log. When one fails in a file this change did not touch, the executor records the failing names, stops and reports to the coordinator, and never records the check as passing.
- B2. The ban on model names applies to code and tests (`ftd/` and `tests/`) only. SPEC.md and DESIGN.md are byte copies of documents that name models and stay byte copies.
- B3. The scope check must be one that can pass in this checkout, which already holds untracked folders outside the allowed paths (`.dev/brainstorms/`, `.dev/decisions/`, `.dev/issues/1671/`, `.dev/reflect/`): a baseline of `git status --short` is saved before the folder is created and compared at the end, with the lines of the folder and of `.dev/tasks/` removed.
- B6. The size budget gives numbers and leaves room (section above).
- B9. The stored review outcome is spelled as in the specification and the design: `blocks`, `does not block`, `cannot-verify`; a row with `does-not-block` is refused.
- Test-first: in every task the tests are written first and seen to fail, and the failing run is saved under the package's `artifacts/` before the code is written. A saved test run holds the command, the exit code and at most the last 15 lines of output. Tests run with `uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q`; the default test run does not collect this folder (`pyproject.toml:103`).
- A reader, not only a writer, refuses a record with a missing required field, and names the line number.
- No sentence may say that sub-issue 1874 builds on this plan's diff reader; the design gives that sub-issue its own `ftd/numbered_diff.py`. `ftd/difflines.py` is a NEW file of this plan, not a rename of a file the design names, and the README says so.
- The task that creates `formats.py` must not claim it already provides all five formats when later tasks add four of them. A test asserts that the finished table of known formats holds exactly five format strings; the task that holds this test depends on every task that adds a format.
- Files are opened only by `formats.read_records_raw` (which `formats.read_records` calls), `formats.write_records` and the tests. `difflines.py` and every validation function take data and return data.
- A planted case record with an empty list of accepted places, or an empty wrong-result sentence, is refused. A case-list file whose first record is not the header is refused.
- SPEC.md and DESIGN.md are pinned by their sha256 in a test, so that a silent later edit fails.
- Tests make no model call and no network connection, read no version-control data and start no process. Python runs through `uv` only; no new dependency, standard library only in this piece.

## Record formats: the field lists to use

Use the field lists of the failed second plan, which both reviews found to match the specification (lines 241 to 245), with the four changes listed after them.

- Case list, `ftd-case-list/1`. First record: header with `record` = `header` and `seed` (an integer). Every later record is one case: `id`; `kind` (`planted` or `clean`); `use` (`scored`, `pilot` or `spare-pilot`); `package`; `task`; `start_snapshot`; `end_snapshot`; `changed_lines`; `criteria_removed`; `constraints_removed`; `task_sha256`; `diff_sha256`; `ruling` (object with `reader`, `made_by`, `date`, `verdict`); optional `note`. A planted case also has `defect`: object with `kind`, `safety`, `original_lines`, `wrong_result` (non-empty sentence), `places` (non-empty list of objects with `file`, `start`, `end`). A planted case without `defect` and a clean case with `defect` are refused.
- Finding, `ftd-finding/1`: `id`; `scope` (a criterion id or the word `scope`); `file`; `line`; `anchor`; `answers` (object with exactly the keys `amiss`, `false`, `harm`, `constraint`, each true or false); optional `covers`; `fix`; `text`; and, only for the two-step review, `safety_tag`, `signals` (list drawn from `tag`, `wordlist`, `scan`) and `disprove_outcome` (`kept`, `disproved`, `unproven`, or null for a protected finding).
- Repeat row, `ftd-repeat-row/1`: `study`; `root_hash`; `scored`; `case`; `arm` (`A` or `B`); `repeat` (1, 2 or 3); `status` (object with `state` = `valid` or `failed`, and for `failed` also `reason` and `class` = `outside` or `own`); `outcome` (one of `blocks`, `does not block`, `cannot-verify`, or null when failed); `blocked`; `place_match`; `started`; `calls`; `invalid_attempt_tokens`; `findings`; and for arm `B` also `b_today` (object with `blocked` and `place_match`). An arm `A` row with `b_today` is refused and an arm `B` row without it is refused.
- Each entry of `calls`: `step` (`review`, `find` or `disprove`); `ask` (1 or 2); `attempt` (integer from 1); `timed_out`; `requested_model`; `served_model`; `tokens` (object with `input`, `cache_read`, `cache_write`, `output`, each an integer or null; null means unknown and is never written as 0); `seconds`; `reply_id`. The two model fields are plain strings that the format never compares with any name.
- Each entry of `findings` in a repeat row (the short form): `id`; `claim_sha256`; `file`; `line`; `grade` (`blocking`, `minor` or `note`); `protected`; `find_tag`; `cites_added_line`; `outcome`. A short finding that carries a `text` field is refused.
- Label, `ftd-label/1`: `study`; `root_hash`; `case`; `arm`; `repeat`; `finding`; `question` (`catch`, `clean-block` or `dismissed-security`); `answer` (`yes`, `no` or `unsure`); `reader`; `date`.
- Check record, `ftd-check/1`: `study`; `root_hash`; `moment` (`start`, `before-call` or `after-last-call`); `passed`; `first_differing_file` (a path, or null when `passed` is true). A failed check record with no file and a passed one with a file are refused.
- Every record is one JSON object on one line and carries a `format` field; reader and writer refuse a missing or unknown `format`. The writer writes keys in a fixed order: write, read, write again gives byte-identical files.

Changes from the second review (findings M4, M11, M15 and the probe):

1. (M4) `line` of a finding, long or short form, is one integer, a two-integer list, or null. Null means the reply gave no usable line; the program never guesses a line number a reply did not give (specification lines 464-465). The key must be present; a missing `line` key is still refused. Tests: null is accepted and reads back as null; a missing key is refused; a string is refused.
2. (M11) Every field described as true or false must be a real JSON true or false when read and when written; a string such as `"false"` or a number is refused. This holds at least for `defect.safety`, `scored`, `timed_out`, `passed`, `safety_tag` and the four `answers`. Test: a planted case whose `defect.safety` is the string `"false"` is refused.
3. (M15) The four answer names come from today's review prompt at `src/superclaude/skills/sc-implement-protocol/refs/qa.md:345` (the `chk=` line), not lines 335-344.
4. (Probe, INV-002 and INV-009, needed by the second change request) `formats.py` also offers the stored lines of a file as they are: `read_records_raw(path, format)` returns, for each record, the pair of the validated record and the exact text of its line (without the line end); `read_records` returns only the records. The later case checker scans and measures the stored line, never a rebuilt one. A field the format does not know is not refused: the reader keeps it in the record and in the raw line, and the writer writes known keys in their fixed order and then unknown keys in sorted order. Test: a hand-written line with an extra unknown field is returned with that field's text intact in the raw line.

## The diff reader (second review, finding M3, parts that touch this file)

`ftd/difflines.py`: one pure function takes the text of a unified diff and returns (a) per file path of the new side, two sets of line numbers in the new file: the lines the change added, and all lines the diff shows (added and unchanged context lines); and (b) one integer, the number of deleted lines of the whole diff, not keyed by file, so that the lines of a deleted file (new side `/dev/null`) are counted. Rules:

- It reads the hunk headers (`@@ -a,b +c,d @@`, also without a count) and never guesses a number. It tells content lines from file headers by the line counts of the hunk header, so that a deleted line whose text starts with two hyphens and a space, or an added line whose text starts with two plus signs and a space, is not taken for a file header.
- The "No newline at end of file" marker line is not counted as a shown, added or deleted line.
- An empty text, or a text with no hunk, gives an empty result and a deleted count of 0.
- Tests: one file with one hunk (added, context and deleted lines); two hunks whose numbering restarts from each header; two files in one diff; a new file; a hunk header without a count; an empty text; a diff that only deletes lines (no added line, deleted count above 0); a diff that deletes a whole file (deleted count equals the file's lines, and no new-side path is invented for it); a diff whose only change is one deleted line that starts with two hyphens and a space (deleted count 1); a diff with the "No newline" marker.
- It imports nothing outside the standard library and opens no file. No user of it exists in this piece; the case checker of the second change request is its first user.

## Carried to the later change requests

To the SECOND (case checker and command):

- B4: the case layout of the design (`cases/case-list.jsonl`, `cases/pilot/<id>/`, `cases/scored/<id>/`). B5: the 130-line and the 24 KB limit each have their own refusal code and failing-first test. B7: the documented command is run once as documented with its output saved, and the plan says how the command finds the `ftd` package. B8: the checker refuses a case whose text matches the existing secret patterns, with the test value built at run time.
- M1 (blocking, Safety): the secret check covers every stored line of the case list including the header, `task.md` and `change.diff` both as stored and with each line's first character removed, and a case folder holding any other file is refused; four failing-first tests; tests assert on codes only and no refusal sentence quotes matched text.
- M2 (blocking, Decision): exactly five security or data-loss defects among the scored planted cases, with a six-defect test, and a code and sentence that do not say "too few".
- M3 parts 3 to 5 (blocking, Decision): the empty-diff refusal fires only when nothing is added and nothing is deleted; a deletion-only clean case and a whole-file deletion pass; a diff with no hunk is refused; a planted case still needs an added line in its places.
- M5 (case names against `use`), M8 (a case folder that lacks one of its two files), M9 (all refusals against the design's "first refusal"), M10 (a command test with `--full`), M12 (size limits measured on the stored line), M14 (how `tests/sample.py` finds the package), the negative tests for a wrong pilot mix and a scored count other than 30, and the refusal of a list that holds only its header.

To the THIRD (candidate list, seeded draw, trimming rule):

- The two failing-first tests about the draw and about a criterion that cites a file under `artifacts/`, and the acceptance check that the same seed gives byte-identical output.
- The question for the selection rule: a clean case with no added line can be blocked by the two-step review only through a protected finding (specification lines 160 and 164); whether such changes are candidates at all is raised with the coordinator when that plan is written.

## Regeneration after the third review: what overrides the text above

The plan written from the text above (package `TASK-WF-plan1873ARequest-20261225-164023`) failed its review with 2 blocking and 11 medium findings (`.dev/reflect/pre-plan1873ARequest-20261225164800/REPORT.md`, findings M1 to M15), and the plan generator's routing rule requires a new plan. This section is part of the request. Where it differs from the text above, this section wins.

### Scope change (coordinator, message msg_554cd47d6761)

"Decision: option A. The diff reader and its tests move to the second change request, beside the case checker that uses it." The three pieces of sub-issue 1873 are now: first = specification files and the five record formats; second = diff reader, case checker and its command; third = candidate list, seeded draw and trimming rule.

- This plan builds NO `ftd/difflines.py` and no `tests/test_difflines.py`. The section "The diff reader" above is not in scope here; all of it is carried to the second change request.
- The README names `ftd/formats.py` only, and says that the diff reader, the case checker and the case draw come in later change requests. It does not mention a rename.
- Size estimate, an estimate and not a cap: SPEC.md 481 and DESIGN.md 167 (measured); README.md 15; `ftd/__init__.py` and `tests/conftest.py` 6 together; `ftd/formats.py` 240; `tests/test_scaffold.py` 20; `tests/test_formats_case_list.py` 130; `tests/test_formats_rows.py` 210; `tests/test_formats_labels_checks.py` 80. Code and tests about 690, total about 1,350. Tests that share one shape are written as one table-driven test (pytest `parametrize`), to keep the count down.
- The plan folder holds a short list of the repairs carried to the second change request, as `./artifacts/carried-repairs.md`, written together with the plan; the Constraints hold the same items in meaning.

### Blocking findings the new plan must repair

- M1 (Decision). A call with no reply and a failed repeat must be storable without made-up values. `served_model` and `reply_id` of a call entry are each a non-empty string or null. Null means no value was found; it says nothing about proof. A null `reply_id` never counts as a repeated identifier. An empty text is refused, so that it is never used in place of null. `requested_model` is a non-empty string. On a repeat row, `blocked`, `place_match` and the two values of `b_today` are a real true or false when the row's status is `valid` and null when it is `failed`; `outcome` is one of the three strings when `valid` and null when `failed`. Each rule has a test.
- M2 (Decision). The size and scope checks must measure every file whatever its state. Size: list every file of the folder exactly once, whether committed, staged, changed or untracked, ignored files left out (one listing command that gives tracked and untracked files together, for example `git ls-files --cached --others --exclude-standard -- <folder>`), and count the lines of each. Scope: the first task saves the starting commit id; at the end every path that differs between that commit and HEAD, every staged path and every changed tracked path lies under the folder or `.dev/tasks/`. Do not compare with the tip of `origin/integration` and do not rely on the three-dot form inside the plan's own checks (the recount at submit time, named above, stays a closing sentence).

### Medium findings the new plan must not repeat (parts that touch this piece)

- M13. The baseline of untracked files is taken per file, not per folder: `git status --short --untracked-files=all`. Before saving and before comparing, the lines under the folder, under `.dev/tasks/` and under the four working folders that are already untracked and are never committed (`.dev/brainstorms/`, `.dev/decisions/`, `.dev/issues/1671/`, `.dev/reflect/`) are removed, because this session keeps writing its own records there. The remainder at the end must equal the remainder at the start. This replaces B3's per-folder baseline.
- M5. A finding's `file`, long or short form, is a non-empty string or null (null: the reply gave no usable place). `seconds` of a call is a number or null. `calls` may be an empty list (a repeat in which no call could be started). Tests for each.
- M6. `protected`, `find_tag` and `cites_added_line` of a short finding are real true or false values; a test refuses a string in one of them.
- M7. A value outside a listed set is refused, by reader and writer, for every field with a listed set: `kind`, `use`, `arm`, `repeat`, `state`, `class`, `outcome`, `step`, `ask`, `grade`, `signals`, `disprove_outcome`, `question`, `answer`, `moment`. One table-driven test holds one refused value per field. Where an integer is required (`seed`, `repeat`, `ask`, `attempt`, `line`, `start`, `end`, the token counters), a true or false is refused; a test shows it for `repeat` and `ask`.
- M8 (format parts). Tests: a finding whose `line` is a two-integer list is accepted; a short finding whose `line` is a string is refused; the writer refuses an unknown format string; a `line` range or a `places` entry whose start is above its end is refused.
- M9. The search for network use looks for import statements of `socket`, `urllib`, `requests`, `http` and `subprocess` (a line that starts, after optional spaces, with `import` or `from` followed by one of these names), not for the bare words, so that a harmless comment does not fail it.
- M11. Unknown keys are kept at every level of a record, not only the top level: inside `defect`, `ruling`, `status`, `tokens`, `b_today`, an entry of `places`, of `calls` and of `findings`. The writer writes, at each level, known keys in their fixed order and then unknown keys in sorted order. A test puts an unknown key inside a call entry and inside `defect` and shows both survive write, read, write.
- M12 (format part). A JSON Lines file is split at the newline character only, never with a function that also breaks at other characters (Python's `splitlines`). A test stores a record whose text value holds the character U+2028 and reads it back as one record.

### Carried to the SECOND change request, in addition to the list above

- The whole section "The diff reader" above (the file `ftd/difflines.py`, its rules and its tests), and the README sentence that it is a new file and not a rename of the design's `ftd/numbered_diff.py`.
- M3: the input is a standard Git diff with `a/` and `b/` prefixes; the key is the new-side path without `b/`; a new-side path in any other form is defined (refused or kept), with a test.
- M4: text after the closing `@@` of a hunk header is accepted, with a test.
- M10: a hunk that is cut short (the text ends, or a line that cannot be a hunk line arrives, before the announced counts are used up) is refused, with a test.
- M8 (reader part): a test that an added line starting with two plus signs is read as content.
- M12 (reader part): diff lines are split at the newline character only.
- M15 (note): the test wording "the diff's only change" means the first file's only change.
- M14 (note): an empty case-list file, blank lines and a key written twice in one line are not defined; decide them when the second plan is written.

## Revision 1

- Replaces package: TASK-WF-plan1873ARequest-20261225-172134 (archived under .dev/tasks/archive/TASK-WF-plan1873ARequest-20261225-172134/)
- Review report: .dev/reflect/pre-plan1873ARequest-20261225172700/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan1873ARequest-20261225-180620 (archived under .dev/tasks/archive/TASK-WF-plan1873ARequest-20261225-180620/)
- Review report: .dev/reflect/rereview-plan1873ARequest-20261225180620/review-3.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-plan1873ARequest-20261225-181219 (archived under .dev/tasks/archive/TASK-WF-plan1873ARequest-20261225-181219/)
- Review report: .dev/reflect/rereview-plan1873ARequest-20261225180620/review-4.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
