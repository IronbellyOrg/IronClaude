review: 3 of 4

# Re-review of the repaired plan for issue 1550 (CANDIDATE against BASELINE)

Roles checked from the table: CANDIDATE is `.dev/tasks/to-do/TASK-WF-issue1550Release-20261220-175338/TASK-WF-issue1550Release-20261220-175338.md`. BASELINE is `.dev/tasks/archive/TASK-WF-issue1550Release-20261220-163412/TASK-WF-issue1550Release-20261220-163412.md`. PRIOR is `.dev/reflect/pre-issue1550Release-20261220163853/REPORT.md`.

I could not run `sha256sum`, so I did not verify the hashes. I used the roles by path.

## Step 1: evidence block

BEFORE (baseline)
```text
< slug: TASK-WF-issue1550Release-20261220-163412
< - `cmd_rows` calls `tests_mode "$CANDP"`, then `select_rows` after `read_subs` and before the dry run, so a fast parent files and sets only the safety rows.
< - `/sc:release-testing --fast` (or `--tests full`) against an open parent of the other mode stops with `mode_conflict`; it is never silently ignored.
< - For an open candidate parent the mode is the parent's, read from its body in the candidate lookup (the line `<!-- sc:release-testing tests=fast -->` means fast, no line means full); when `--tests` disagrees, the pipeline stops before testing with the reason and does not run the other mode.
< - A resumed pipeline uses the open parent's mode, and a `--tests` that disagrees stops it before testing with a stated reason.
< - `make verify-sync` passes and `./artifacts/t6-size.md` holds the three added and removed counts.
```

AFTER (candidate)
```text
> slug: TASK-WF-issue1550Release-20261220-175338
> - `cmd_rows` calls `tests_mode "$CANDP"`, then `select_rows` after `read_subs` and before the dry run, so a fast parent files and sets only the safety rows. It then sets `total` again from the selected `ROWS_JSON` (F1: `file-tests.sh:501` sets it before the selection and the loops run `i < total`), so no loop reads past the selected rows.
> - `file-tests.sh open --tests full` on an open fast parent, and `file-tests.sh rows` on a fast parent holding a non-safety row, each print `REFUSE mode_conflict` and write nothing (F3).
> - `/sc:release-testing --fast` against an open full parent stops with `mode_conflict`; it is never silently ignored (F3).
> - For an open candidate parent, read the parent's mode from its body in the candidate lookup (a body line equal to `<!-- sc:release-testing tests=fast -->` once a trailing carriage return is removed, as `tests_mode` reads it (F4), means fast; no such line means full); the pipeline then compares the parent's mode with the mode it would pick (`--tests`, else the version rule above) and, on any difference, stops before testing with the reason and does not run the other mode (F5).
> - A resumed pipeline stops before testing, with a stated reason, when the open parent's mode differs from the mode it would pick (`--tests`, else the version rule) (F5).
> - The issue's regression gate passes (F2): `uv run pytest tests/skills/test_release_testing_*.py tests/commands/test_release_testing_command.py tests/release_prep/ -v`, then `uv run pytest`, `make lint` and `make verify-sync`; `./artifacts/t6-size.md` holds the three added and removed counts.
```

## Prior blocking findings, checked against the AFTER text only

- **F1 (loop count not reset after the selection): resolved.**
  - AFTER line 58 now says to set `total` again from the selected `ROWS_JSON`.
  - I read `file-tests.sh`. Line 501 sets `total` before `read_subs` (line 508). The dry run (511), the first pass (517) and the second pass (547) all loop `i < total`.
  - Setting `total` again after `select_rows` and before the dry run therefore stops the loops reading past the safety rows. This holds with the zero-row refusal (`bad_catalogue`) in Task 1, which comes before the recount.
  - The row cap at line 503 stays on the full list. The prior card allowed this (INV-011).
  - Acceptance lines 63 and 68 can now pass.
- **F2 (issue's regression gate missing): resolved.**
  - The AFTER Task 6 criterion lists the issue's gate in full: the release-testing pytest command with `tests/release_prep/`, then `uv run pytest`, `make lint` and `make verify-sync`.
  - It matches issue lines 113 and 117. I confirmed that every path in the command exists (the `tests/skills/test_release_testing_*.py` files, `tests/commands/test_release_testing_command.py`, and `tests/release_prep/`), so the check is runnable.
- **F3 (Task 2 criterion 3 could not run): resolved.**
  - Task 2 now states script-level refusals only: `open --tests full` on an open fast parent, and `rows` on a fast parent holding a non-safety row. Task 2 depends on Task 1 only, and these checks need `--tests` (Task 1) and the guard in `select_rows` (Task 1).
  - The command-level `/sc:release-testing --fast` check moved to Task 4, which depends on Tasks 2 and 3 and adds `--fast`.
  - The Task 4 skill step passes `--tests fast` to `open`, and `open` refuses a differing open parent, so the check can run.
- **F4 (carriage-return rule missing in the pipeline's mode read): resolved.** AFTER line 116 reads a body line equal to the marker once a trailing carriage return is removed, as `tests_mode` reads it (line 36).
- **F5 (an open fast parent set the mode of a minor or major release): resolved.**
  - AFTER lines 116 and 122 compare the parent's mode with the mode the pipeline would pick (`--tests`, else the version rule) and stop on any difference.
  - This matches issue line 39 and the existing "a resume needs `--tests` again" text (line 112).
  - A patch resume of a fast parent without `--tests` agrees and continues.
  - A minor or major resume of a fast parent without `--tests` stops, as the issue requires.
  - Criteria 121 and 122 are consistent with the text above them.

## Self-check (fixed-string Grep)

- The AFTER line 58 text is found once in CANDIDATE.
- The BEFORE lines for 58, 69, 115, 121 and 146 are each found in BASELINE at those line numbers (58, 69, 115, 121, 146).
- The roles are not swapped.
- AFTER is consistent with every requirement that depends on it: Task 1 line 37, Task 2 lines 57 and 69, Task 4 line 101, Task 5 lines 112 and 116, and the issue's gate at lines 113 and 117.

## Follow-up candidates (none blocking; not rechecked)

- F6 to F11 of PRIOR (Medium) are unchanged in the candidate and were outside the repair. They are the three filing tests against the issue's one combined test, `commands.md:839`, the invisible fast mode line, the reuse list and 300-line check, the `mode_conflict` error row's ways out, and the stop questions that offer waivers in fast mode. They stay for the Medium pass.
- F12 to F16 (Notes) are also unchanged.
- origin=changed, form only (Note): the repaired lines carry finding tags such as "(F1: ...)", "(F3)", "(F4)" and "(F5)". They name review findings inside plan text. This changes no behaviour and no value a reader or program uses.

## Coverage

I covered the 6 changed hunks of the diff: the slug, Task 2 line 58 and line 69, Task 4's new line 101, Task 5's lines 116 and 122, and Task 6's gate line. I also covered the five prior blocking findings. I read the candidate in full as context. I read `file-tests.sh` lines 470-562 and issue lines 100-119, and confirmed that the test paths exist.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"prior": "F4", "status": "resolved"}
{"prior": "F5", "status": "resolved"}
```

<!-- Saved verbatim by the coordinator from the reflect-reviewer reply (agent type reflect-reviewer, read-only). The task notification showed "<" and ">" as "&lt;" and "&gt;"; the saved text has the characters the reviewer wrote. -->
