---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-191452
version: "1"
priority: High
created_date: "2026-12-24"
---

# Make the shared secret scanner catch the passwords it misses

Source: ./source.md
Goal: The scanner reports a secret-like assignment for the six missed shapes (early comma, early semicolon, quoted name before the colon, name joined to a prefix by an underscore, quoted value with a space among its first characters, each plain or quoted as the shape allows), and holds back no more of our saved issues than before.

## Constraints

- Only two repository files change: `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` and `tests/skills/test_issue_post_guards.py`. Evidence files go under `./artifacts/`.
- Scope added after the source snapshot was written. The coordinator's comment of 2026-12-24 on issue 1741 reads: "Scope (coordinator, 2026-12-24): three more misses of the same scanner, found by the accuracy check with made-up values, belong to this issue: a quoted name before the colon, as in JSON; a name joined to a prefix by an underscore; a quoted value with a space among its first characters. Each gets a test that fails before the change. The check against ordinary text stays: run the old and new scanner over the saved list of our issues and compare the numbers held back, so that normal issues are not refused more often." This replaces the source paragraph that lists those three as a follow-up.
- The kind names, the two output lines of the command line, its exit codes 0, 1 and 2, and the signature `kinds_found(text) -> list[str]` stay as they are. Matched text is never printed.
- The existing `assignment` entry of `PATTERNS` stays byte for byte, so no text flagged today stops being flagged. All new detection is an added check for the same kind.
- Test values are made up. No plan, evidence file, issue text or report quotes a password value, real or made up.
- Python runs through `uv`. No paid call, no call to Jev, no `superclaude install`. `make sync-dev` is allowed so that `make verify-sync` can run.

## Phase 1: Missed value shapes are caught

## Task 1: Catch early commas, early semicolons and spaced quoted values

In `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py`, add a second check for the `assignment` kind beside the existing pattern (lines 26 to 29). It looks at every place where one of the existing names is followed by one of the existing joiners (colon, equals sign, the word "is") and reads the value that follows:

- a value that opens with a double quote, single quote or backtick and is closed by the same mark on the same line is the text between the marks;
- any other value is the run of non-space characters, with trailing commas and semicolons removed.

The value is reported when it has at least four characters, unless it is a list of names. A list of names holds a comma or semicolon and every non-empty part of it (after removing outer brackets, dots and spaces) is made only of letters and underscores, optionally joined by dots or hyphens. A digit or any other symbol in a part means it is not a list.

`kinds_found` reaches this check only through the `assignment` entry of `_COMPILED`, so the existing test that empties `_COMPILED` still shows the check can fail. Write the tests in `tests/skills/test_issue_post_guards.py` first and see the catching ones fail on the unchanged scanner.

Covers: REQ-1741001, REQ-1741002, REQ-1741003, REQ-1741005

Acceptance criteria:
- Tests report `assignment` for an early comma and for an early semicolon, each in plain, double-quoted, single-quoted and backticked form, with each of the three joiners represented.
- Tests report `assignment` for a quoted value with a space among its first three characters, in each of the three quote marks.
- `./artifacts/t1-red.log` shows the catching tests failing on the unchanged scanner (counts and test ids only), and the same tests pass after the change.
- Tests show no flag for comma-joined and semicolon-joined lists of field names (plain, quoted, backticked, with and without spaces inside quotes) and for ordinary sentences that use a listed name followed by "is" or a colon.
- The command line still prints `comment scan: ok` or `comment scan: secret-like text (<kinds>)`, with each kind named once, and keeps exit codes 0, 1 and 2.
- The callers keep working: `main` in the same file, `_scan_kinds` in `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py` (line 52), and the exact output line `check_secrets` reads in `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` (line 311). `uv run pytest tests/skills/test_issue_post_guards.py tests/skills/test_release_testing_record.py tests/skills/test_issue_create_kinds.py` passes.

## Phase 2: Missed name shapes are caught

## Task 2: Catch quoted names and underscore-joined names

Depends on: Task 1

In the added check of `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` (not in the existing pattern), accept one double or single quote directly after the name (as in JSON or a Python dictionary), and accept a name that follows an underscore (any preceding character except a letter or a digit).

A value that only points somewhere else is not reported by the added check: one that starts a shell command substitution (dollar and opening parenthesis), a braced variable, an upper-case variable name after a dollar sign, or a placeholder in angle brackets. Text the existing pattern already flags stays flagged.

Covers: REQ-1741001, REQ-1741003

Acceptance criteria:
- Tests report `assignment` for a quoted name before a colon in double and single quotes, and for an underscore-joined name in lower case and upper case.
- `./artifacts/t2-red.log` shows the catching tests failing before this task's change (counts and test ids only), and the same tests pass after it.
- Tests show no flag for: an underscore-joined or quoted name whose value is a command substitution, a braced variable, an upper-case variable or an angle-bracket placeholder; a backticked name followed by a colon; a plural name such as `max_tokens` with a number.
- Each reference exemption has a test that fails when that exemption is removed.
- `uv run pytest tests/skills/test_issue_post_guards.py` passes, including every test of Task 1.

## Phase 3: Ordinary issues are not held back more often

## Task 3: Compare the old and new scanner over the saved issues

Depends on: Task 2

Write `./artifacts/compare.py`. It loads the old scanner from commit `f8f076baa31e8f43895010d2448eefe0220ad5f2` (`git show` of `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` into a new temporary directory) and the new scanner from the working tree, and runs both over `.dev/issues/1741/candidates.json` (title and body of each saved issue, and also each line on its own, because the trial script of issue 1728 holds back single lines). It prints only counts and issue numbers.

Read every newly held issue and line locally. A false alarm is a fault: tighten the added check for it, add a quiet test in `tests/skills/test_issue_post_guards.py` with a made-up text of the same shape, and run the comparison again. If the saved list is missing, stop and report that the comparison could not run.

Covers: REQ-1741004

Acceptance criteria:
- `./artifacts/t3-compare.log` holds: the number of saved issues; held by the old scanner; held by the new scanner; newly held; no longer held (which is zero); the same five figures for lines.
- For each newly held issue or line the log gives the issue number and a verdict in a few words (real secret-like value or false alarm), with no issue text and no value. No false alarm remains. If one holds what looks like a real live secret, the log records only that one was found, with no issue number, because this package is pushed; the number goes to the coordinator instead.
- `uv run --no-project python <package>/artifacts/compare.py` run from the repository root reproduces the figures.

## Phase 4: The scanner says what it covers

## Task 4: Describe the new coverage and its limits in the scanner

Depends on: Task 3

Update the module docstring of `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` so that a reader learns what the added check covers and what it still cannot see.

Covers: REQ-1741005

Acceptance criteria:
- The docstring names the quoted-name, underscore-joined and quoted-value forms, and states these limits: a value made only of name-like parts and commas reads as a list of names; an unquoted value ends at the first space; a name followed by a suffix is not matched.
- Every limit the docstring states is true of the finished code, and the docstring still says the patterns are a safety net and not a proof.
- `uv run pytest tests/skills/test_issue_post_guards.py`, `make lint` and `make verify-sync` (after `make sync-dev`) pass.
