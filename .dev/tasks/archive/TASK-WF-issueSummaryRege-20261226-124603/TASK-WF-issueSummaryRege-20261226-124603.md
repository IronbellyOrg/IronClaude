---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummaryRege-20261226-124603
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Close the six secret forms the handoff text cleaner misses (issue 1930)

Source: ./source.md
Goal: `redact_text` in `src/superclaude/cli/review/handoff/safety.py` removes the value in the six reported assignment forms and their variations, keeps every placeholder and every removal it has today, and every caller is shown to behave correctly with the wider matching.

## Constraints

- The cleaner must refuse at least everything it refuses today: no existing pattern is removed, narrowed or reordered. Every test that passes in the full run on unchanged code (Task 1) passes in the full run after the change (Task 4).
- The fix is one added pattern, named `secret_assignment`, inside `src/superclaude/cli/review/handoff/safety.py`, appended last to `_PATTERNS` with the placeholder check switched on (third tuple value `True`); `EXTRA_PATTERNS` keeps its six entries. The shared list `_SECRET_PATTERNS` in `src/superclaude/cli/audit/credential_scanner.py` is not edited, because the audit command and the closeout shell copy (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`) read it with a different placeholder rule; neither file, nor its plugin copy, changes in this plan.
- The pattern text of Task 2 is not a draft [M4]: the plan review ran it in memory on 2026-12-26 with random values (the six forms, the variations, the texts that must stay, the short-value rule, the marker forms, the limits and over-removals named below, the guard test's files, timing on lines of 200,000 characters, and the related test folders). The section "Trial run" of `./artifacts/codegraph-grounding.md` records an earlier pattern text and does not describe this one. Task 2 repeats the trial with the final code and records it in `./artifacts/t2-trial.md`. A task that finds the pattern must differ from the text of Task 2 records the difference and the reason in its evidence file.
- Decision, prefixed names: the pattern has no word-start rule. A keyword counts wherever a name ends in it, so `DB_PASSWORD`, `GITHUB_TOKEN`, `accessToken` and `clientSecret` are all prefixed names and lose their values.
- Decision, names end at the keyword: the name must end in `password`, `passwd`, `passphrase`, `pwd`, `secret`, `secret_key`, `secret_access_key`, `token`, `api_key` or `apikey` (a `-` may stand in place of each `_`). No other word may follow the keyword, so `token_count = 12345678`, `max_tokens=4096` and `the tokenizer = fast` are not matched.
- Decision, the short-value rule [M1, M3]: a quoted value counts from 8 characters after either separator, in double or in single quotes; it is closed by the same quote character on the same line, and the other quote character may stand inside it. An unquoted value runs to the next white space, quote or backtick, as today's password rule reads it, so a bracket, a comma, `&`, `!` and other signs are part of the value. After `=` it counts from 8 characters. After `:` it counts only when it has 8 or more characters, holds no further `:`, is not directly followed by `:`, and either holds a digit or is 20 or more characters long, because `name: word` is ordinary prose (`the token: authentication is checked first` stays) and a file reference or a time (`token: src/auth.py:42`, `token: 12:30:45`) is not a secret. Tests pin both sides of this rule.
- Known limits [M2, M3], values that stay in the text; each is pinned by a test so that a later change is seen, and for the names `password`, `passwd` and `pwd` today's password rule still removes the first three: (a) an unquoted secret of 8 to 19 characters with no digit after a colon; (b) after a colon, an unquoted value that holds a colon or is directly followed by one; (c) an unquoted value in the form of a call, a name directly followed by `(`, which is the price of keeping `token = get_token()`; (d) a quoted value that holds an escaped or doubled quote of its own kind within its first 7 characters; (e) a value under 8 characters.
- Decision, the marker [M6]: the cleaner's markers `[REDACTED]` and `[REDACTED: unscannable]` never count as a value. A quoted value made only of markers and spaces is not matched by the pattern, and an unquoted value that starts with `[REDACTED` is not matched. In code, a `secret_assignment` match whose value holds a marker counts only when 8 or more characters are left once the markers and all white space are taken out of the value; so a marker with a short word beside it, such as a scheme word before it, is not a hit, and a real value written before or after a marker is. A value that holds no marker always counts. A reply that keeps a marker after one of these names is not refused by the new pattern.
- Decision, a placeholder with a sign after it [G1]: an unquoted value that starts with a placeholder is not a `secret_assignment` hit when nothing follows the placeholder, or when what follows starts with a sign (any character other than a letter, a digit or `_`) and holds no run of 8 letters or digits. So `export API_KEY=${API_KEY};`, `{token=${GH_TOKEN}}`, a placeholder before a `\n` escape in raw JSON text and a placeholder before `&page=2` stay unchanged as they do today. A placeholder directly followed by a letter, a digit or `_`, or followed by a sign and then a run of 8 or more letters or digits, is still removed, because a real value may be written after a placeholder. Limit, stated for the approver: a value written after a placeholder and a sign that holds no run of 8 letters or digits (for example groups of 4 characters with `-` between them) stays. The rule touches only the new pattern: whatever today's cleaner removes (for example `password=${DB_PASSWORD};` and `pwd=changeme,` under today's password rule) is still removed.
- Decision, raw JSON text: in the pattern a backslash may stand before each quote, so a quoted name or value inside a JSON string is matched in the raw text. This one rule covers the reply check (`src/superclaude/cli/review/handoff_cmd.py:1349-1350`) and the other raw-text sites (`src/superclaude/cli/review/handoff_cmd.py:577-580`, `src/superclaude/cli/review/handoff/intake.py:378-381`, and files other than `.jsonl` in `src/superclaude/cli/review/handoff/eval/runner.py:299-301`) without a change to any caller. Decoding the strings of a reply before the scan is not added: it would repair only one site, and the escapes it would add (such as `\u0022`) hide a value from every existing pattern as well, which this issue does not report; the final publish check reads the decoded text.
- Decision, JSON records: the key word list `KEY_DENY_WORDS` gains `passphrase`, `passwd`, `pwd`, `apikey` and `api-key`, so `scan_json_line` removes the value under such a key. Its only caller is `src/superclaude/cli/review/handoff/intake.py:393`, which shows text and decides nothing. The test is a substring test, so a key `PWD` of an environment listing loses its value too; the module accepts over-removal (`src/superclaude/cli/review/handoff/safety.py:39-40`).
- Decision, the evaluation runner's stream scan (`src/superclaude/cli/review/handoff/eval/runner.py:284-308`) stays as it is: it reads each key and each string of a `.jsonl` file apart and does not use the key word list. Using the list there would quarantine every stream file, because usage fields such as `input_tokens` hold the word `token`. A value under a JSON key in a stream file is therefore found only when the value matches a pattern by itself, as today; Task 3 records this.
- Accepted over-removal [M2, M3]: after `=`, an unquoted run of 8 or more characters is removed even when it is an identifier or a path (`token=auth_token,`, an argument such as `api_key=settings.API_KEY`, a default such as `token=DEFAULT_TOKEN`, a file reference after `token=`), as today's rule already does for `password=`; a closing bracket or a comma directly after the value goes with it. After `:`, a word of 8 or more characters that holds a digit, or any run of 20 or more characters, is removed (an issue reference, a file path with a digit in it, a row of 20 `*`). A single-quoted value may run across double quotes on one line, so raw JSON text that holds a name, a separator and an opening apostrophe can be cut up to a later apostrophe. Tests pin one example of each. The briefs are updated in Task 4 so that a model does not write such text.
- Frozen evaluation files: `safety.py` and the three briefs are in the frozen file list (`src/superclaude/cli/review/handoff/eval/freeze.py:38-57`). After this plan their hashes differ from the tracked record `.dev/handoff-eval/studies/handoff-1402-20261224e/freeze.json`, so any further run of that study needs a new freeze, and the policy hash (`src/superclaude/cli/review/handoff/policy.py:66-70`) changes, which ends reuse of runs made with the old cleaner. This plan runs no study and does not edit the record.
- No saved handoff is read or rescanned, and no dependency or outside secret scanner is added.
- Test files never hold a complete secret literal, and no line of a `tests/review/test_review_handoff_*` file may match a cleaner pattern in its raw text, because `tests/review/test_review_handoff_no_secret_files.py` reads those files. New tests therefore build each text at test time: a form is written as a template with the 3-character placeholder `{v}` (for example `'api_key = "{v}"'`) and filled with `.format(v=...)`, and every value comes from the file's `rand` helper. A string that ends in a name and a separator and is joined to a value with `+` (such as `"password=" + rand(12)`) is not used when another quote follows on the same source line: the trial run showed the quoted shape matches such a line, while the template form `"password={v}"` does not. The guard test applies the raw pattern only, without the marker rule and the skip rule of the code, so a source line that holds a name, a separator and 8 or more value characters fails it even when the cleaner would leave that text alone. In every test text of a removal, an over-removal, a limit or a marker with other words beside it, the whole value part is therefore the `{v}` placeholder, filled at test time; inside quotes the whole quoted content is the placeholder (for example `'Client(api_key={v})'.format(v="settings." + "API_KEY")` and `'token: "{v}"'.format(v="Bearer " + REDACTION_MARKER)`) [M2].
- No `src/superclaude/...` path is written into a skill, brief or command file.
- `.dev/tasks/` is always staged; evidence summaries go under `./artifacts/` and are written with `superclaude evidence capture`.

## Phase 1: Tests that show the gap

## Task 1: Record the starting state and add failing tests for the six forms, their variations and both sides of each rule

Covers: REQ-1930002, REQ-1930003

Before any edit, run `make test` and `make lint` on the unchanged checkout and save the two summaries; they are the starting state the end of the plan is compared with.

Then edit `tests/review/test_review_handoff_safety.py` and one fixture line of `tests/review/test_review_handoff_intake.py`. Product code is not changed in this task, so the new removal tests are expected to fail when the task ends; Task 2 makes them pass.

Fixture line (outside the allowed-files guide of the source; reason: the guard test reads this file and the new quoted shape would match the line): in `test_key_deny_list_runs_on_records_before_projection` (`tests/review/test_review_handoff_intake.py:389`), build the 19-character value in a variable on its own line and use the variable in the record and in the assertion, so that no line holds the name `token`, a colon and a quoted value of 8 or more characters.

Add these tests to `tests/review/test_review_handoff_safety.py`:

- The six reported forms, one parametrized case each, as templates filled with `rand(40)`: `api_key = "{v}"`, `"api_key": "{v}"`, `AWS_SECRET_ACCESS_KEY={v}`, `secret={v}`, `passphrase={v}`, `token: "{v}"`. Each asserts the value is absent from `redact_text(...).text`, `REDACTION_MARKER` is present and `hits == {"secret_assignment": 1}`.
- Variations, generated in loops: the names `password`, `passwd`, `pwd`, `token`, `api-key`, `apikey`; a prefix (none, `DB_`, `GITHUB_`, with the name in upper case when prefixed); the name bare and in double quotes; the separator `=` and `:`; no space and one space on each side of it; the value bare, in double quotes and in single quotes. The value is `rand(11)` plus one digit; for a bare value after `:` a second case uses 20 letters with no digit. Each case asserts the value is absent from the result text.
- Joined prefixes: `accessToken='{v}'`, `clientSecret: "{v}"` and `apiKey={v}` with `rand(40)`; the value is absent.
- The short-value rule after a colon, for each of `token`, `api-key`, `apikey`, `api_key`, `secret` and `passphrase`: 12 letters with no digit come back unchanged with no hits; 11 letters plus one digit are removed; 20 letters are removed.
- Quote characters [M1]: a double-quoted value with an apostrophe as its third character, a double-quoted value with an apostrophe in its middle, and a single-quoted value that holds a double quote, each for `passphrase` with `=` and `secret` with `:`. No part of the generated value is left in the result text, and `hits == {"secret_assignment": 1}`. One more case: a double-quoted and a single-quoted passphrase of four generated words of 5 letters with spaces between them is removed whole.
- What stands next to an unquoted value [M2], each after `secret=` and, where a colon allows it, after `token: `: the value directly followed by `)`, by `}`, by `]`, by a backtick; the value followed by `)`, `,` or a backslash and four more letters; the value wrapped in backticks; the name wrapped in backticks; the name in bold with the colon inside and with the colon outside the bold marks; the value followed by nine `&name=value` pairs. The generated value is absent from the result text, and so are the four letters.
- Signs after a colon [M3]: a value of 6 letters, `!`, 5 letters and a digit, and the same with `&`, after `secret: ` and after `passphrase: `; the value is absent.
- Markers [M6]: these come back unchanged with no hits: a quoted marker with one space before it, two markers in one pair of quotes, a quoted marker with the word `Bearer` before it, the same with a full stop after it, a quoted `[REDACTED: unscannable]`, `secret=[REDACTED: unscannable]`, and the raw JSON text (`json.dumps`) of an object whose value is a marker with `Bearer` before it. A generated value of 14 characters written before a marker, and one written after it, inside the same quotes, gives one `secret_assignment` hit and the value is absent.
- Known limits [M2, M3]: one text for each of the limits (b), (c) and (d) of the Constraints, with a generated value, comes back unchanged with no hits (limit (a) is pinned by the short-value bullet above). The value of the call-form text starts with a letter, since a name cannot start with a digit.
- Accepted over-removal [M2, M3]: one text for each example of the Constraints gives one `secret_assignment` hit.
- A text cut in part today [M4]: `token=` followed by 24 letters, `!` and two more letters gives one `generic_token` hit and one `secret_assignment` hit, and no letter of the value is left.
- A `CASES` entry `"secret_assignment"` built from `secret=` plus `rand(40)`, so `test_cases_cover_every_pattern` and `test_every_pattern_redacts_and_reports_no_matched_text` cover the new name. `len(EXTRA_PATTERNS) == 6` stays as it is.
- Placeholder cases appended to the parameter list of `test_proven_placeholder_values_are_exempt`: `secret=${APP_SECRET}`, `passphrase=changeme`, `api_key = "${API_KEY}"`, `token: "<YOUR_TOKEN>"`. Each must come back unchanged with no hits. [G1] These sixteen also come back unchanged with no hits (with the two bare texts `secret=${APP_SECRET}` and `passphrase=changeme` above, eighteen placeholder texts): `export API_KEY=${API_KEY};`, `Set API_KEY=<YOUR_API_KEY>.`, `secret=${APP_SECRET},`, `(api_key=${API_KEY})`, `token=process.env.API_TOKEN;`, `[token=${GH_TOKEN}]`, `passphrase=changeme.`, `secret=xxxxxxxxxxxx,`, `api_key=your_key)`, `{token=${GH_TOKEN}}`, `?api_key=${API_KEY}&page=2`, `Set API_KEY=<YOUR_API_KEY>?`, `secret: ${APP_SECRET}}`, `token=${GH_TOKEN}:`, and the raw JSON text (`json.dumps`) of two strings: the one made of `export API_KEY=${API_KEY}`, a line break and `make test`, and `run "export API_KEY=${API_KEY}"`.
  - [G1] Removal side, nine texts, each with a generated value of 12 letters and digits written `<value>` here; the value is absent from the result: `secret=<value>,`; `secret=${APP_SECRET}<value>,`; `secret=changeme<value>.`; `secret=changeme!<value>`; `token=${GH_TOKEN}&x=<value>`; `secret=xxx<value>`; `secret=${A}/<value>`; `token: <YOUR_TOKEN>-<value>`; each of these eight gives one `secret_assignment` hit and is among the failing tests of this task; and `api_key=your_key_<value>`, which today's API key rule already removes (one `generic_api_key` hit, no `secret_assignment` hit) and which passes already.
  - [G1] Today's password rule is unchanged: `password=${DB_PASSWORD};`, `pwd=changeme,` and `password=${DB_PASSWORD}}` each give one `generic_password` hit and no `secret_assignment` hit, before and after the change (they pass already).
  - [G1] Test source lines: a text whose raw source line would match a cleaner pattern in the guard test is built at test time from a `{v}` template in which the whole value part is the placeholder `{v}`: every text above that holds no `${` (the texts with `<YOUR_API_KEY>`, `<YOUR_TOKEN>`, `process.env`, `changeme`, `xxx` and `your_key`, with or without a generated value). The `${...}` texts may be written as they are, since the guard test skips a match that holds `${`. Every generated value is made up at test time by the file's `rand` helper; no real secret appears in a test, the plan or the evidence.
- One parametrized test of texts that must come back unchanged with no hits: `the token: authentication is checked first`, `secret: nobody knows it`, `max_tokens=4096`, `"input_tokens": 12345678`, `the tokenizer = fast`, `token = get_token()`, `password policy: rotate every quarter`, `a passphrase is a longer password`, `token_count = 12345678`, `token == expected_value_1`, `- api token: (observed) [L5]`, `token: [REDACTED]`, `secret=[REDACTED]`, `token: "[REDACTED]"`, `{"api_key":"[REDACTED]"}`, `token: src/auth.py:42`, `token: 12:30:45`, `see the token: https://auth.example.com/docs/v2 for details`, `token = os.environ.get(NAME1234)`, a backticked `get_token()` after `token=`, `Token::new(something1)`, `token := abcdefgh1`, `**Token:** see the notes` (the texts from `token: src/auth.py:42` on: [M2, M3]).
- Texts matched today keep today's result, each written as a template: `password={v}` and `DB_PASSWORD={v}` filled with `rand(12)` give `hits == {"generic_password": 1}`; `api_key={v}` filled with `rand(24)` gives `{"generic_api_key": 1}`; `token={v}` filled with `rand(24)` gives `{"generic_token": 1}`; each result text holds exactly one `REDACTION_MARKER`.
- Raw JSON text: `json.dumps({"note": ...})` of the filled template `api_key = "{v}"` is cleaned as plain text by `redact_text` and the value is absent; the same with `token: "[REDACTED]"` as the note comes back unchanged with no hits.
- Key words: the parameter list of `test_json_key_deny_list_replaces_the_whole_value` (`tests/review/test_review_handoff_safety.py:238`) gains `passphrase`, `passwd`, `PWD`, `apikey` and `api-key`.
- Long lines [M4]: one test takes the compiled `secret_assignment` pattern out of `safety._PATTERNS` and runs `finditer` to the end on lines of 200,000 characters: `a.` repeated; `token: ` followed by letters and a closing `!`; `token: "` followed by backslash-letter pairs; `token=` repeated and closed by `(`; `pwd=` repeated and closed by `(`; `token:` repeated and closed by `(`; `token='` repeated; a `secret=` assignment of 9 characters and `&`, repeated and closed by `)`. Each finishes in under 5 seconds (the plan review measured 0.03 seconds or less). A second test calls `redact_text` on a 200,000-character line made of a `secret=` assignment of 8 letters and a space, repeated (about 12,500 matches), and finishes in under 5 seconds (measured 0.45 seconds). The whole cleaner is not timed on a long line without white space: today's `url_credentials` pattern alone takes 17 to 34 seconds there, which is older than this plan and not part of it.

Acceptance criteria:
- `./artifacts/t1-baseline-test.md` holds the summary of `make test` and `./artifacts/t1-baseline-lint.md` the summary of `make lint`, both run before the first edit of this plan and written with `superclaude evidence capture`; each names every failure it shows, or states there is none.
- `uv run pytest tests/review/test_review_handoff_safety.py` run on the unchanged `safety.py` fails, and each of the six reported-form cases is among the failures; the summary is saved as `./artifacts/t1-red.md` with `superclaude evidence capture --kind pytest`.
- In that run every test that existed in the file before this task still passes, except `test_cases_cover_every_pattern`, the `secret_assignment` case of `test_every_pattern_redacts_and_reports_no_matched_text` and the five new key parameters, which fail only because the pattern and the key words do not exist yet. The long-line test fails for the same reason.
- In that run the unchanged-text cases, the placeholder cases that expect no hit [F2], the marker cases that expect no hit [F1], the known-limit cases [M2, M6] and the "keeps today's result" cases pass already, which shows they pin present behaviour.
- `uv run pytest tests/review/test_review_handoff_intake.py tests/review/test_review_handoff_no_secret_files.py` passes.
- `git diff --stat` shows only the two test files changed.

## Phase 2: The cleaner fix

## Task 2: Add the `secret_assignment` pattern, the value-group read, the skip rule and the key words

Depends on: Task 1

Covers: REQ-1930001, REQ-1930003, REQ-1930005

Edit only `src/superclaude/cli/review/handoff/safety.py`.

Append `("secret_assignment", <pattern>, True)` to `_PATTERNS` after the existing entries. The pattern is compiled with `re.IGNORECASE` from this text (four capture groups (double-quoted value, single-quoted value, unquoted value after `=`, unquoted value after `:`)) [M1]:

```text
(?:pass(?:word|wd|phrase)|pwd|secret(?:(?:[_-]access)?[_-]key)?|token|api[_-]?key)(?:\\?["'`]|\*\*)?[ \t]*(?:[=:][ \t]*(?:\*\*[ \t]*)?\\?"(?!(?:\[REDACTED(?:: unscannable)?\]|[ \t])+\\?")((?:[^"\n\\]|\\[^"\n]){8,})(?=\\?")|[=:][ \t]*(?:\*\*[ \t]*)?\\?'(?!(?:\[REDACTED(?:: unscannable)?\]|[ \t])+\\?')((?:[^'\n\\]|\\[^'\n]){8,})(?=\\?')|=[ \t]*(?:\*\*[ \t]*)?`?(?![=>~]|\[REDACTED)(?![A-Za-z_][\w.]*\()([^\s"'`]{8,})|:[ \t]*(?:\*\*[ \t]*)?`?(?![=>~]|\[REDACTED)(?![A-Za-z_][\w.]*\()(?![^\s"'`:]*:)(?=[^\s"'`:]{0,18}[0-9]|[^\s"'`:]{20})([^\s"'`:]{8,}))
```

What each part does:

- Name [M2]: one keyword; then, optionally, the closing quote or backtick of a quoted name (a backslash may stand before a quote) or the `**` that closes a bold name. Nothing is required before the keyword, so a prefix of any kind is allowed and stays in the text (`DB_[REDACTED]`, as today's password rule leaves it).
- Separator [M2]: `=` or `:` with optional spaces or tabs on both sides, on one line; a `**` may follow it, as in a bold label.
- Quoted value (groups 1 and 2) [M1, M6], either separator: one shape per quote character. An opening quote, 8 or more characters with no line break, and a closing quote of the same kind on the same line; the other quote character may stand inside the value; a backslash may stand before each quote. A quoted value made only of markers and spaces is not matched.
- Unquoted value after `=` (group 3) [M2]: an optional opening backtick, then 8 or more characters up to the next white space, quote or backtick, as today's password rule reads a value; brackets, commas and other signs are part of the value. It is not matched when it starts with `=`, `>`, `~` or `[REDACTED`, or when it has the form of a call: a name of letters, digits, `_` and `.` directly followed by `(`, such as `get_token()`.
- Unquoted value after `:` (group 4) [M3]: the same, and it may hold no `:` and may not be directly followed by `:`; it counts only under the short-value rule of the Constraints (it holds a digit or is 20 or more characters long).

Three more edits in the same file:

- `_value_part` (line 94) reads only capture group 1 today. Make it return `match.group(match.lastindex)` when `match.lastindex` is set, so the placeholder check sees the value of whichever shape matched. For the existing one-group pattern `generic_password` the result is the same as today, and a pattern with no group keeps today's fallback.
- `_find_spans` (line 107) [M4, M6]: three tests, for a `secret_assignment` match only, in this order. First [G1], only for an unquoted value (group 3 or 4): skip the match when one of `_PLACEHOLDER_PATTERNS` matches at the start of the value (`match`, a non-empty match) and the rest of the value is empty, or starts with a character that is not a letter, a digit or `_` and holds no run of 8 letters or digits (`[A-Za-z0-9]{8}`); `_is_placeholder` and the test for every other pattern are not changed, so nothing removed today is kept. Then the marker rule, only for a value group that holds `[REDACTED]` or `[REDACTED: unscannable]`: take those markers and all white space out of the value, and skip the match when fewer than 8 characters are left; a value that holds no marker is never skipped by this rule. Third [F2], the skip rule: take the span of the value group, `match.span(match.lastindex)`; if one single span found by an earlier pattern in this call starts at or before the value's start and ends at or after the value's end, skip the match; in every other case add it. Do not compare each match with every earlier span, because one line can hold more than 10,000 matches: before the `secret_assignment` pattern runs, sort the earlier spans by start, keep the running maximum of their ends, and look up the last start at or before the value's start with `bisect`. Because the new entry is last in `_PATTERNS`, the private-key spans and every other pattern's spans are known when it runs. A text whose value lies wholly inside an earlier span keeps its hit names and its output. A text that an earlier pattern cuts only in part gains one `secret_assignment` hit and loses the rest of its value.
- `KEY_DENY_WORDS` (line 30) gains `passphrase`, `passwd`, `pwd`, `apikey` and `api-key`.

Add no dependency, no file read and no call outside this module; the only new imports are `bisect` and `itertools.accumulate` from the standard library [M4]. `scan_json_line`, `_walk`, `_cut` and `_redact` are not edited.

Acceptance criteria:
- `uv run pytest tests/review/test_review_handoff_safety.py` passes in full, including every test Task 1 added; summary saved as `./artifacts/t2-safety.md`.
- For each of the six reported forms the value is gone from `redact_text(...).text` and `hits == {"secret_assignment": 1}`.
- The unchanged-text cases, the placeholder cases (old and new) and both sides of the short-value rule behave as Task 1 states, and the long-line test passes.
- `password=` followed by a 12 character value still reports `{"generic_password": 1}` and nothing else.
- `./artifacts/t2-trial.md` records a run of the final code over the six forms, the variations, the texts that must stay, the marker forms, the known limits, the accepted over-removals and the long lines, with the number of misses and the measured times, written with `superclaude evidence capture` [M4].
- `uv run pytest tests/review tests/audit tests/skills/test_closeout_protocol.py tests/skills/test_handoff_protocol_skill.py` passes; summary saved as `./artifacts/t2-review-suite.md`. In it `tests/review/test_review_handoff_no_secret_files.py` and `tests/review/test_review_handoff_policy.py`, which read `safety._PATTERNS`, pass without an edit in this task.
- `git diff --stat` for this task shows only `src/superclaude/cli/review/handoff/safety.py`; `src/superclaude/cli/audit/credential_scanner.py`, both `settle.sh` copies and `pyproject.toml` are unchanged, and the diff adds no code that opens a saved handoff.
- If the pattern text had to differ from the text above, `./artifacts/t2-safety.md` states the difference and the reason, and the six forms, the unchanged-text cases and the long-line test still pass.

## Phase 3: Callers

## Task 3: Check every caller and add regression tests for the ones that decide on hits

Depends on: Task 2

Covers: REQ-1930004

Read each call site below and write one row per site in `./artifacts/t3-callers.md`: the function, the file and line, what it does with the result (shows the cleaned text, or decides on a hit) and the observed effect of the wider matching, with the test that shows it. Sites:

- `has_secret`, `src/superclaude/cli/review/handoff/accept.py:246`, called with the raw reply text by the reply check at `src/superclaude/cli/review/handoff_cmd.py:1349-1350` (decides: a hit fails the reply)
- `_redact`, `src/superclaude/cli/review/handoff/assemble.py:54` (shows)
- `record_reviewer`, `src/superclaude/cli/review/handoff/engine.py:314` and `_cli`, `src/superclaude/cli/review/handoff/engine.py:355` (show)
- `clean`, `src/superclaude/cli/review/handoff/facts.py:122` (shows and counts)
- `reduce`, `src/superclaude/cli/review/handoff/intake.py:381` and `:387` (show, raw line text) and, through `scan_json_line`, `:393` (shows; the widened key word list applies here)
- `_redact`, `src/superclaude/cli/review/handoff/publish.py:120` (shows) and `publish`, `src/superclaude/cli/review/handoff/publish.py:669` (decides: a hit stops the write with exit 4)
- `port_holder`, `src/superclaude/cli/review/handoff/eval/runner.py:116` (shows) and `_quarantine`, `src/superclaude/cli/review/handoff/eval/runner.py:1157` (decides: a hit moves the file); the row for `_quarantine` also states the stream-file limit of the Constraints, with `src/superclaude/cli/review/handoff/eval/runner.py:284-308` as its evidence
- `_clean`, `src/superclaude/cli/review/handoff_cmd.py:195`, `_safe`, `:209` (show) and `scan`, `:580` (prints hit counts, exit 4; raw file text)
- `_safety_rules`, `src/superclaude/cli/review/handoff/policy.py:66` (reads the pattern names, the key word list and the bytes of `safety.py`; the policy hash changes)

The file also has one closing line on the frozen evaluation files, as the Constraints state it.

Add these tests. Every value is built at test time, and every text that holds a form is built from a `{v}` template, as the Constraints require:

- `tests/review/test_review_handoff_accept.py`, next to `test_a_reply_with_a_secret_fails_the_attempt_and_leaves_no_trace` (line 394), through the `accept` command with a staged chunk reply, three cases [M5]. Each case uses its own freshly prepared run, so that none is answered `identity_conflict` or `chunk_settled`. (1) A reply whose `goal_signals` string is the filled template `token: "{v}"` with a generated value gets `accepted is False` and `code == "scan_hit"`. (2) The same reply with the marker in the same place (`token: "[REDACTED]"`) is accepted: `accepted is True` and `code == "ok"`. (3) The same reply with `Bearer` and the marker as the value, filled into the template at test time, is accepted in the same way. In the same file, on `has_secret` directly, for a plain-text reply: `token: "[REDACTED]"` and `secret=[REDACTED]` are not a hit, and each with a generated value in place of the marker is a hit.
- `tests/review/test_review_handoff_cmd.py`, next to `test_scan_counts_by_pattern_name_and_exits_4_on_a_hit` (line 334): `scan` on a file holding the filled template `api_key = "{v}"` exits 4 and reports `secret_assignment` in `hits`; `scan --redact` exits 0 with the value absent from the printed text; `scan` on a file holding the `json.dumps` text of an object with that string as a value exits 4.
- `tests/review/test_review_handoff_eval_runner.py`, next to `test_a_canary_in_an_infra_file_is_quarantined_and_marked_leak` (line 682): the same run with `passphrase=` plus a generated value in the error output is quarantined and marked `leak`. Next to `test_what_is_emptied_before_the_secret_scan` (line 704): a `stdout.jsonl` whose event text is the one string `max_tokens=4096, token_count = 12345678, the token: authentication is checked first, token: "[REDACTED]"` is not held by `_quarantine`, and the same file with the filled template `token: "{v}"` added to that string is held. The first case can fail: the string is scanned as text, and each part of it is close to a shape the pattern matches (a name with a following word, a short word after a colon, a quoted marker).
- `tests/review/test_review_handoff_publish.py`, next to `test_a_secret_in_the_final_text_is_exit_4_and_nothing_is_written` (line 269): the same check with `passphrase=` plus a generated value as the secret.
- `tests/review/test_review_handoff_intake.py`, next to `test_key_deny_list_runs_on_records_before_projection` (line 389): a record with the key `passphrase` and a generated plain value loses the value and counts one `key_deny_list`; a text-mode input line holding the filled template `secret={v}` comes out without the value and counts one `secret_assignment`.

If a caller needs a code change to stay correct, make it in that caller's file and record the file and the reason in `./artifacts/t3-callers.md`; a caller that needs none is recorded as unchanged.

Acceptance criteria:
- `./artifacts/t3-callers.md` holds one row for each site listed above, none missing, each with its observed effect and the test or reading that shows it, the stream-file limit on the `_quarantine` row, and the closing line on the frozen evaluation files.
- The tests named above exist and pass. The reply-check pair shows that a marker after a secret name is accepted and a generated value in the same place is refused, in a JSON reply and in a plain-text reply.
- `uv run pytest tests/review` passes in full, the guard test `tests/review/test_review_handoff_no_secret_files.py` included; summary saved as `./artifacts/t3-review-suite.md`.
- `tests/review/test_review_handoff_facts.py` passes without edits (its exact redaction counts are unchanged).

## Phase 4: Wording that describes the scan, and the full run

## Task 4: Bring the three brief sentences in line with the wider scan and show nothing else broke

Depends on: Task 3

Three briefs tell a model which text makes the secret scan refuse its whole reply, and name only the password forms. Append one sentence, after a single space, to the end of the line in each file, and change nothing else:

- `src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md`, line 49
- `src/superclaude/skills/sc-handoff-protocol/refs/chunk-brief.md`, line 41
- `src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md`, line 39

The sentence, the same in the three files:

```text
The same scan can refuse the reply when one of the names `password`, `passwd`, `pwd`, `passphrase`, `secret`, `secret_key`, `secret_access_key`, `token`, `api_key`, `api-key` or `apikey` (bare, in quotes, in backticks or in bold, also as the end of a longer name, and with `-` in place of `_`) is followed by `=` or `:` and a value of 8 or more characters, quoted or not: write no value there, and no identifier, file path or number either. After a name other than `password`, `passwd` and `pwd`, a `[REDACTED]` marker that stands alone, bare or in quotes, is not refused.
```

It names every keyword of the pattern, both separators and both value kinds, and the length from which a value can count. It says "can refuse" because the short-value rule, the known limits and the placeholder rule let some such values pass [M6]. The last part is limited to the other names because today's password rule, which the existing sentence of each brief describes, does refuse a marker after `password:`, `passwd:` or `pwd=`.

Then run `make sync-dev`, and the repository's own closing checks: `make test`, `make lint` and `make verify-sync`.

Acceptance criteria:
- Each of the three lines ends with the sentence above, and no other character of the three files differs (`git diff` shows one changed line per file).
- No `src/superclaude/` path appears in the edited lines.
- `uv run pytest tests/skills/test_handoff_protocol_skill.py tests/review` passes; in it `test_a_cut_credential_passes_the_secret_scan` (`tests/skills/test_handoff_protocol_skill.py:489`) shows that no brief trips the scan after the edit. Summary saved as `./artifacts/t4-briefs.md`.
- `make test` passes, or fails only in tests that `./artifacts/t1-baseline-test.md` already shows failing; no test that passed there fails. Summary saved as `./artifacts/t4-full-test.md`, which names the comparison.
- `make lint` shows no finding that `./artifacts/t1-baseline-lint.md` does not show, and `make verify-sync` passes; summaries saved as `./artifacts/t4-lint.md` and `./artifacts/t4-sync.md`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-handoff-protocol/refs/chunk-brief.md:41
