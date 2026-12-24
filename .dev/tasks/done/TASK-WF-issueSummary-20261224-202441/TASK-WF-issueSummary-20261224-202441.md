---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-202441
version: "1"
priority: High
created_date: "2026-12-24"
---

# Make the shared secret scanner catch the passwords it misses

Source: ./source.md
Goal: The scanner reports a secret-like assignment for the five missed shapes (early comma, early semicolon, quoted name before the colon, name joined to a prefix by an underscore, quoted value with a space among its first characters), and holds back no more of our saved issues than before.

## Constraints

- Only two repository files change: `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` and `tests/skills/test_issue_post_guards.py`. Evidence files go under `./artifacts/`.
- The scope is the source summary plus the coordinator's comment quoted in `./source.md`, section "Scope added by the coordinator after this summary".
- The kind names, the two output lines of the command line, its exit codes 0, 1 and 2, and the signature `kinds_found(text) -> list[str]` stay as they are. Matched text is never printed.
- The existing `assignment` entry of `PATTERNS` stays byte for byte, so no text flagged today stops being flagged. All new detection is an added check for the same kind.
- A quiet test uses a text the existing pattern does not already flag.
- Test values are made up. No plan, evidence file, issue text or report quotes a password value, real or made up.
- Python runs through `uv`. No paid call, no call to Jev, no `superclaude install`. `make sync-dev` is allowed so that `make verify-sync` can run.

## Phase 1: Missed value shapes are caught

## Task 1: Catch early commas, early semicolons and spaced quoted values

In `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py`, add a second check for the `assignment` kind beside the existing pattern (lines 26 to 29). `kinds_found` reaches it only through the `assignment` entry of `_COMPILED`, so the existing test that empties `_COMPILED` still shows the check can fail. Write the tests in `tests/skills/test_issue_post_guards.py` first.

For each listed name followed by one of the existing joiners (colon or equals sign with any space or line end around it, or the word "is" between spaces), read the value:

- after a double or single quote, the text up to the next same mark on the same line, where a backslash makes the following character part of the text;
- after a backtick, the text up to the next backtick on the same line;
- otherwise the run of non-space characters (a run that begins with `<` reads through the next `>` on the same line), with trailing commas and semicolons removed.

A quote or backtick after the joiner closes an earlier span, and no value is read there, when the same mark is already open before the name on that line (a quoted name's own quotes do not count) and the mark is followed by a space or punctuation (M2).

A value of fewer than four characters is not reported; no other mark is removed before this length is measured. The remaining tests look at the core: the value with trailing full stops, commas, semicolons, colons, asterisks, backticks, quotes and closing brackets removed. The value is not reported when:

- the core is `null`, `none`, `true`, `false` or `string`, in any letter case;
- the core is a number with thousands separators, with or without a leading sign or currency mark, or a range of two such numbers;
- the core starts with `$(` or `${`, or is made wholly of upper-case `$NAME` variables and angle-bracket placeholders;
- the joiner is "is", the value holds white space, and no comma or semicolon is among its first three characters;
- the value holds a comma or semicolon and is a list of names: after removing outer brackets and dots from the core and splitting it at commas, semicolons and the words "and" and "or", every non-empty part (quotes, backticks and spaces removed) is a name. A name is letters and underscores, optionally joined by dots or hyphens; the words sha1, sha256, sha512, md5, base64, ipv4, ipv6, oauth2 and utf8 may stand in it as letters do, and any other digit or symbol means it is not a name.

Covers: REQ-1741001, REQ-1741002, REQ-1741003, REQ-1741005

Acceptance criteria:
- Tests report `assignment` for an early comma and for an early semicolon, each unquoted, double-quoted, single-quoted and backticked, with each of the three joiners.
- Tests report `assignment` for: a quoted value with a space among its first three characters after a colon or equals sign, in each quote mark; an early comma followed by an escaped quote; letters, a comma, then letters and digits; an early comma in a value ending in an asterisk; an early comma in a value that begins with a dollar sign and a capital letter; an early comma in a value that begins with an angle bracket and is not a whole placeholder.
- `./artifacts/t1-red.log` shows the catching tests failing on the unchanged scanner (counts and test ids only), and the same tests pass after the change.
- Tests show no flag for: comma and semicolon lists of names (unquoted, quoted, backticked, inside a code span, in brackets, bold, spaced inside quotes, with a sha256-style name); ordinary sentences with "is" followed by a comma or a short word, by a quoted phrase, or by a backticked command; grouped numbers; a quote or backtick that closes a span opened before the name, then prose (M2). The `is` rule, the list rule and the grouped-number rule each have a test that fails when it is removed (M1).
- The command line still prints `comment scan: ok` or `comment scan: secret-like text (<kinds>)`, with each kind named once, and keeps exit codes 0, 1 and 2.
- The callers keep working: `main` in the same file, `_scan_kinds` in `src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py` (line 52), and the exact output line `check_secrets` reads in `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh` (line 311). `uv run pytest tests/skills/test_issue_post_guards.py tests/skills/test_release_testing_record.py tests/skills/test_issue_create_kinds.py` passes.

## Phase 2: Missed name shapes are caught

## Task 2: Catch quoted names and underscore-joined names

Depends on: Task 1

In the added check of `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` (not in the existing pattern), also accept a name followed directly by one double or single quote (as in JSON or a Python dictionary), and a name that follows an underscore. A name may follow any character except a letter or a digit.

These two shapes are narrower than a plain name:

- only a colon or an equals sign joins them to the value, never "is";
- the value stands on the same line as the name (only spaces and tabs around the joiner);
- an unquoted value that had a trailing comma or semicolon removed, and whose core is a name once leading brackets and quotes are removed, is the start of a list and is not reported.

All value rules of Task 1 apply to them.

Covers: REQ-1741001, REQ-1741003

Acceptance criteria:
- Tests report `assignment` for a quoted name before a colon in double and single quotes, and for an underscore-joined name in lower case and upper case.
- `./artifacts/t2-red.log` shows the catching tests failing before this task's change (counts and test ids only), and the same tests pass after it.
- Tests show no flag for, each with a quoted or underscore-joined name: the name followed by "is"; a value on a later line, both as a heading followed by a sentence and as a key with a nested block; a list with spaces after its commas; a list of quoted names in brackets; a quoted list using "and"; a keyword argument followed by a comma; each of the five empty literals (M1); a command substitution, braced variable, upper-case variable and placeholder, each also inside a code span (M1). A backticked name followed by a colon and `max_tokens` with a number stay quiet too.
- One test puts an exempt value first and a real made-up value later in the same text, and reports `assignment`.
- Each of the three narrowing rules, the empty-literal exemption and the reference-form exemption has a test that fails when it is removed (M1).
- `uv run pytest tests/skills/test_issue_post_guards.py` passes, including every test of Task 1.

## Phase 3: Ordinary issues are not held back more often

## Task 3: Compare the old and new scanner over the saved issues

Depends on: Task 2

Write `./artifacts/compare.py`. It loads the old scanner from commit `f8f076baa31e8f43895010d2448eefe0220ad5f2` (`git show` of `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` into a new temporary directory) and the new scanner from the working tree. It runs both over `.dev/issues/1741/candidates.json` in three views, because the trial of issue 1728 scans all of them: each issue's title and body together, each line of that text on its own, and `index_line(record)` of `src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py`. It writes `./artifacts/t3-compare.log` itself, holding counts only, and prints issue numbers to the screen only.

Read every newly flagged place locally, including new flags of the added check inside a text the old scanner already held. A false alarm is a fault: tighten the added check for it, add a quiet test with a made-up text of the same shape, and run the comparison again. If the saved list is missing, stop and report that the comparison could not run.

Covers: REQ-1741004

Acceptance criteria:
- `./artifacts/t3-compare.log` holds, for each of the three views: the number of texts; held by the old scanner; held by the new scanner; newly held; no longer held (which is zero); texts the added check flags; and totals of verdicts (real secret-like value, false alarm) for anything newly held or newly flagged.
- The log holds no issue number, issue text or value. No false alarm remains. A real live secret, if found, goes to the coordinator, not into any file of the package.
- `uv run --no-project python <package>/artifacts/compare.py` run from the repository root reproduces the figures.

## Phase 4: The scanner says what it covers

## Task 4: Describe the new coverage and its limits in the scanner

Depends on: Task 3

Update the module docstring of `src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py` so that a reader learns what the added check covers and what it gets wrong in each direction.

Missed: a value made only of names and commas; an unquoted value beyond its first space; a name followed by a suffix; after a quoted or underscore-joined name, the word "is", a value on a later line and a letters-only value followed by a comma; a spaced value after "is"; a value starting with `$(` or `${`.

Refused although harmless: code, calls, objects and masked values assigned to a listed name; a quoted phrase after a colon or equals sign; an explanation after a quoted or underscore-joined name and a colon; a list holding a digit-bearing name outside the short list, typed names or plain numbers.

Covers: REQ-1741005

Acceptance criteria:
- The docstring states both sets of limits above, each true of the finished code, and still says the patterns are a safety net and not a proof.
- `uv run pytest tests/skills/test_issue_post_guards.py`, `make lint` and `make verify-sync` (after `make sync-dev`) pass.
