review: 2 of 4

## In plain words

Background: Second review of the repaired implementation plan for issue 1678 (`adopt-create`, the command that reserves a work round, must record a person's quoted words, date and source before it opens a round above three). The three blocking findings of review 1 are resolved, and I found no new blocking finding.
What each answer does: No answer needed.
Risks: A source made only of invisible characters would be accepted (F8), and one test-evidence command still names the replaced plan's id (F9). Neither blocks.

## Step 1: evidence

BEFORE (baseline)

```text
< slug: TASK-WF-issueSummary-20261226-114853
< - After the existing branch has chosen the round number `n` (so after every refusal of today) and before the time stamp and the write: when `n > MAX_ROUNDS`, each of the three must be a `str` that is not blank after `strip()`; otherwise raise `ApprovalError("approval-missing")`. A value that is present but malformed raises `ApprovalError("bad-approval")`: a date that does not fully match `[0-9]{4}-[0-9]{2}-[0-9]{2}`, words longer than 2000 characters, a source longer than 200 characters, or a character for which `str.isprintable()` is false. Both are new refusal words of this module and write nothing.
< Change the two existing tests that open round 4 without the values: `test_round_5_is_refused_again_after_an_approved_round_4` (line 1192) passes the three values. `test_create_over_a_damaged_history_is_row_invalid_and_writes_nothing` (line 1114) stays as it is: `round=4` over a damaged history is still `row-invalid`, which shows today's refusal comes first.
< - The same call with a bad date (`2026-1-5`, `yesterday`), words of 2001 characters, a source of 201 characters, or a newline in any value raises `bad-approval` and writes nothing.
< - Rounds 1 to 3 work as before: default and explicit calls for rounds 1, 2 and 3 create rows whose key sets are exactly the legacy seven keys (round 1) and those plus `round` (rounds 2 and 3), with or without the three values passed, and every existing test of `tests/issue_pipeline/test_approval_record.py` other than the one changed above passes unchanged.
< - Add one module constant that holds the shared sentence part `the person's quoted words, their date and their source`, and build from it: the help of each new option, the `--round` help (lines 124 to 134), the `round-limit` text in `_run_record` (lines 53 to 59) and one new explanatory line printed after `refused:approval-missing` and after `refused:bad-approval`.
< - The `--round` help adds that a round above 3 also needs `--approval-words`, `--approval-date` (`YYYY-MM-DD`) and `--approval-source`, that they are stored in the adoption row and that the call is refused as `approval-missing` when one is absent or blank. It says the values are a record and that the command cannot check that the words are real.
< Change `test_the_cli_refuses_round_4_and_says_a_person_decides` (line 1210) so the `--round 4` call passes the three options; its other assertions stay.
< - The help and the refusal text say the same: one test asserts that the shared phrase `the person's quoted words, their date and their source` and the three option names appear in the `--round` help, in the `round-limit` output and in the `approval-missing` output.
< - Contract step H6, the command help and the refusal text say the same: the phrase `the person's quoted words, their date and their source`, the three option names and the word `approval-missing` are each in H6, in the `--round` help and in the refusal output, and the new test ties H6 to the constant the command uses.
```

AFTER (candidate)

```text
> slug: TASK-WF-issueSummary-20261226-124407
> - After the existing branch has chosen the round number `n` (so after every refusal of today) and before the time stamp and the write: when `n > MAX_ROUNDS`, each of the three must be a `str` that is not blank after `strip()`; otherwise raise `ApprovalError("approval-missing")`. A value that is present but malformed raises `ApprovalError("bad-approval")`: a date that does not fully match `[0-9]{4}-[0-9]{2}-[0-9]{2}`, words longer than 2000 characters, a source longer than 200 characters, or words with no visible character (none that is printable and not whitespace). Line breaks and other non-printable characters inside a value are kept as given (F3). Both are new refusal words of this module and write nothing.
> Change the two existing tests that open round 4 without the values: `test_round_5_is_refused_again_after_an_approved_round_4` (line 1192) passes the three values, and in `test_the_cli_refuses_round_4_and_says_a_person_decides` (line 1210) round 4 is opened with `ar.adopt_create(..., round=4)` and the three values instead of the command, because the command has no such options before Task 2 (F1). `test_create_over_a_damaged_history_is_row_invalid_and_writes_nothing` (line 1114) stays as it is: `round=4` over a damaged history is still `row-invalid`, which shows today's refusal comes first.
> - The same call with a bad date (`2026-1-5`, `yesterday`), words of 2001 characters, a source of 201 characters, or words with no visible character (only `\u200b`) raises `bad-approval` and writes nothing. Words holding a line break, a non-breaking space and a joined emoji inside the text are stored and read back unchanged (F3).
> - Rounds 1 to 3 work as before: default and explicit calls for rounds 1, 2 and 3 create rows whose key sets are exactly the legacy seven keys (round 1) and those plus `round` (rounds 2 and 3), with or without the three values passed, and every existing test of `tests/issue_pipeline/test_approval_record.py` other than the two changed above (F1) passes unchanged.
> - Add one module constant that holds the shared sentence part `the person's quoted words, their date and their source`, and build from it: the help of each new option, the `--round` help of `adopt-create` (F2), the `round-limit` text in `_run_record` (lines 53 to 59) and one new explanatory line printed after `refused:approval-missing` and after `refused:bad-approval`.
> - `adopt-create` gets its own `--round` option object with the same integer range; the shared `_ROUND` (lines 124 to 134) and so the `adopt-mark` help stay as they are (F2). The `--round` help of `adopt-create` adds that a round above 3 also needs `--approval-words`, `--approval-date` (`YYYY-MM-DD`) and `--approval-source`, that they are stored in the adoption row and that the call is refused as `approval-missing` when one is absent or blank. It says the values are a record and that the command cannot check that the words are real.
> Change `test_the_cli_refuses_round_4_and_says_a_person_decides` (line 1210) so round 4 is opened again by the `--round 4` call, now passing the three options (F1); its other assertions stay.
> - The help and the refusal text say the same: one test asserts that the shared phrase `the person's quoted words, their date and their source` and the three option names appear in the `--round` help string of `adopt-create` (read from the option object, not the wrapped output; F2), in the `round-limit` output and in the `approval-missing` output.
> - Contract step H6, the command help and the refusal text say the same: the phrase `the person's quoted words, their date and their source`, the three option names and the word `approval-missing` are each in H6, in the `--round` help of `adopt-create` (F2) and in the refusal output, and the new test ties H6 to the constant the command uses.
```

## Prior blocking findings

| Finding | Status | Why |
|---|---|---|
| F1: the first task could not pass its own test run | resolved | Line 48 now changes the command test in the first task: it opens round 4 through the Python function with the three values, and that result has the `result` and `round` fields the test reads (`tests/issue_pipeline/test_approval_record.py:1221`). Lines 55 and 81 agree. The other calls stay valid: line 1196 gets the values, line 1122 is still refused for the damaged history, line 1207 (round 9) is still `bad-round`, and `tests/issue_pipeline/test_discover.py:431,444` name no round. |
| F2: the shared `--round` help contradicted the `adopt-mark` help check | resolved | Lines 76, 77, 89 and 114 give `adopt-create` its own option. The shared one (`src/superclaude/cli/issue_pipeline/cli.py:124-134`) stays unchanged for `adopt-mark`, so that help names none of the three new options. The same number range keeps the round 0 test passing. |
| F3: a two-line yes was refused | resolved | Line 40 drops the printable-character rule, and line 52 stores a line break and reads it back. The zero-width space case on line 52 is consistent: `strip()` keeps that character and it is not printable, so the result is `bad-approval`. Keeping control characters adds no terminal or file risk: the row is written with ASCII escaping (`approval_record.py:265`) and printed as JSON (`cli.py:61`). |

## Findings

### F8. Medium: a source with no visible character is accepted (origin=changed)

Line 40 applies the "no visible character" refusal to the words only. A source made of just a zero-width space is not blank after `strip()`, so it is stored as the source. The rule this repair removed would have refused it. It takes an odd or deliberate input, so it does not block. Fix: apply the same refusal to the source and add that case on line 52.

### F9. Medium: the evidence command still names the replaced plan (origin=unchanged)

The changed line `slug: TASK-WF-issueSummary-20261226-124407` renamed the plan, but line 59 still passes `--owner TASK-WF-issueSummary-20261226-114853`. That value names the folder for the raw test output (`src/superclaude/cli/evidence/spool.py:132`), and the implement skill says it is the plan's own id (`src/superclaude/skills/sc-implement-protocol/refs/evidence.md:5`). Following line 59 files the output under the old plan. No acceptance check depends on it. Fix: use the new id.

### N4. Note: one help check reads wrapped text (origin=unchanged)

Line 87 looks for `approval-missing` in the printed `adopt-create --help`, whose option text is now set by changed line 77. The help library may break a line after a hyphen (not run here). The test can ask for a very wide terminal, so nothing in the plan has to change.

## Coverage

Covered: the ten changed lines, the three prior blockers, and what they touch in `cli.py` (help options and refusal printing), `approval_record.py` (row checks, write path, `adopt_create`), the reservation tests and the evidence capture command. No command or test was run, the file hashes in the brief were not recomputed, and the AFTER lines were confirmed by reading the candidate rather than by `grep`. The Medium findings and notes of review 1 were left out as instructed. I tried to send this report to team-lead as a message, but the launch-level guard blocked it, so it is returned here only.

scoped PASS: changed lines + prior blockers; 2 critical or major finding(s) deferred, demoted or withdrawn (F8 and F9, held as Medium follow-up candidates)

Follow-up candidates: F8, F9.

verdict: PASS

## Findings block

```findings-v1
{"id": "F8", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "or words with no visible character (none that is printable and not whitespace)", "refs": ["REQ-1678001"], "claim": "Medium, origin=changed: a source made only of invisible characters such as a zero-width space is not blank and is accepted and stored."}
{"id": "F9", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "--owner TASK-WF-issueSummary-20261226-114853", "refs": ["Task 1"], "claim": "Medium, origin=unchanged, broken by the changed slug line: the evidence command still names the replaced plan, so the raw test output is filed under the old id."}
{"id": "N4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`adopt-create --help` lists the three options, and its text, with whitespace collapsed", "refs": ["REQ-1678004"], "claim": "Note, origin=unchanged: a check on wrapped help output may see approval-missing split at its hyphen unless the test asks for a wide terminal."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
```
