---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261226-093332
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Close the six secret forms the handoff text cleaner misses (issue 1930)

Source: ./source.md
Goal: `redact_text` in `src/superclaude/cli/review/handoff/safety.py` removes the value in the six reported assignment forms and their variations, keeps every placeholder and every removal it has today, and every caller is shown to behave correctly with the wider matching.

## Constraints

- The cleaner must refuse at least everything it refuses today: no existing pattern is removed, narrowed or reordered, and every test that passes before this plan passes after it.
- The fix is one added pattern inside `src/superclaude/cli/review/handoff/safety.py`. The shared list `_SECRET_PATTERNS` in `src/superclaude/cli/audit/credential_scanner.py` is not edited, because the audit command and the closeout shell copy (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`) read it with a different placeholder rule; neither file, nor its plugin copy, changes in this plan.
- The added pattern is named `secret_assignment`. It is added to `_PATTERNS` with the placeholder check switched on (third tuple value `True`); `EXTRA_PATTERNS` keeps its six entries.
- No saved handoff is read or rescanned, and no dependency or outside secret scanner is added.
- Test files never hold a complete secret literal: every value is built at test time from `rand(...)`, as `tests/review/test_review_handoff_safety.py` does today.
- No `src/superclaude/...` path is written into a skill, brief or command file.
- `.dev/tasks/` is always staged; evidence summaries go under `./artifacts/` and are written with `superclaude evidence capture`.

## Phase 1: Tests that show the gap

## Task 1: Add failing tests for the six forms and their variations

Covers: REQ-1930002, REQ-1930003

Edit only `tests/review/test_review_handoff_safety.py`. Product code is not changed in this task, so the new removal tests are expected to fail when the task ends; Task 2 makes them pass.

Add these tests, building every value with the file's `rand` helper (40 characters unless a case says otherwise):

- One parametrized test with one case per reported form, each asserting that the value is absent from `redact_text(...).text`, that `REDACTION_MARKER` is present and that `hits` is not empty: `api_key = "V"`, `"api_key": "V"`, `AWS_SECRET_ACCESS_KEY=V`, `secret=V`, `passphrase=V`, `token: "V"`.
- One parametrized variation test over the names `password`, `passwd`, `pwd`, `token`, `api-key`, `apikey`, crossed with: separator `=` and `:`; value bare, in double quotes and in single quotes; name bare and in double quotes; no space and one space on each side of the separator; a prefixed name (`DB_` in front, and for `token` also `GITHUB_` in front, upper case). Unquoted values after `:` use 40 characters; the other cases use 12. Each case asserts the value is absent from the result text.
- A new `CASES` entry `"secret_assignment"` built from `secret=` plus `rand(40)`, so `test_cases_cover_every_pattern` and `test_every_pattern_redacts_and_reports_no_matched_text` cover the new name. `len(EXTRA_PATTERNS) == 6` stays as it is.
- Extra placeholder cases appended to the parameter list of `test_proven_placeholder_values_are_exempt`: `secret=${APP_SECRET}`, `passphrase=changeme`, `api_key = "${API_KEY}"`, `token: "<YOUR_TOKEN>"`. Each must come back unchanged with no hits.
- One parametrized prose test whose texts must come back unchanged with no hits: `the token: authentication is checked first`, `secret: nobody knows it`, `max_tokens=4096`, `"input_tokens": 12345678`, `the tokenizer = fast`, `token = get_token()`, `password policy: rotate every quarter`, `a passphrase is a longer password`.
- One test that a text matched today keeps today's result: for `password=` plus `rand(12)` and for `DB_PASSWORD=` plus `rand(12)`, `hits` equals `{"generic_password": 1}` exactly and the text holds exactly one `REDACTION_MARKER`.

Acceptance criteria:
- `uv run pytest tests/review/test_review_handoff_safety.py` run on the unchanged `safety.py` fails, and every one of the six reported-form cases is among the failures; the summary is saved as `./artifacts/t1-red.md` with `superclaude evidence capture --kind pytest`.
- Every test that existed in the file before this task still passes in that run, except `test_cases_cover_every_pattern` and the `secret_assignment` case of `test_every_pattern_redacts_and_reports_no_matched_text`, which fail only because the pattern does not exist yet.
- The new prose cases and the new "keeps today's result" test pass already on the unchanged cleaner, which shows they pin present behaviour.
- The file still holds no complete secret literal, and `git diff --stat` shows only this test file changed.

## Phase 2: The cleaner fix

## Task 2: Add the `secret_assignment` pattern to the handoff cleaner

Depends on: Task 1

Covers: REQ-1930001, REQ-1930003, REQ-1930005

Edit only `src/superclaude/cli/review/handoff/safety.py`.

- Define one compiled, case-insensitive pattern and append `("secret_assignment", <pattern>, True)` to `_PATTERNS` after the existing entries.
- Name part: an optional opening quote; zero or more prefix words each ending in `_`, `-` or `.`; one keyword out of `password`, `passwd`, `pwd`, `passphrase`, `secret`, `token`, `api_key`, `api-key`, `apikey`; zero or more suffix words each starting with `_` or `-`; an optional closing quote. The name must not start in the middle of a word (a letter or digit directly before it stops the match), so `tokenizer` and `max_tokens` do not match and `AWS_SECRET_ACCESS_KEY` does.
- Separator: `=` or `:` with optional spaces on both sides.
- Value, one of three shapes: a quoted value of 8 or more characters with no line break (either separator); a bare value after `=` of 8 or more characters that ends at white space, a quote, a comma, a semicolon or the end of the text, and holds no bracket; a bare value after `:` of 20 or more characters out of letters, digits and `_ - . / + =`, ending the same way.
- `_value_part` (line 94) reads only capture group 1 today. Make it return the capture group that took part in the match, so the placeholder check sees the value of whichever shape matched; its result for the existing one-group pattern `generic_password` must not change.
- In `_find_spans` (line 107), skip a `secret_assignment` match when a span already collected in the same pass covers its value through its end. This keeps the hit counts and the output of every text the cleaner already handles exactly as they are, and still counts a match that reaches further than the earlier span.
- Add no import, no dependency, no file read and no call outside this module; `scan_json_line` and `_walk` are not edited (they reach the new pattern through `_redact`).

Acceptance criteria:
- `uv run pytest tests/review/test_review_handoff_safety.py` passes in full, including every test Task 1 added; summary saved as `./artifacts/t2-safety.md`.
- For each of the six reported forms the value is gone from `redact_text(...).text` and `hits["secret_assignment"]` is 1.
- The placeholder cases of `test_proven_placeholder_values_are_exempt` (old and new) come back unchanged with no hits, and the prose cases of Task 1 come back unchanged with no hits.
- `password=` plus a 12 character value still reports `{"generic_password": 1}` and nothing else.
- `uv run pytest tests/review tests/audit tests/skills/test_closeout_protocol.py` passes; summary saved as `./artifacts/t2-review-suite.md`. `tests/review/test_review_handoff_policy.py` and `tests/review/test_review_handoff_no_secret_files.py`, which read `safety._PATTERNS`, pass without edits.
- `git diff --stat` for this task shows only `src/superclaude/cli/review/handoff/safety.py`; `src/superclaude/cli/audit/credential_scanner.py`, both `settle.sh` copies and `pyproject.toml` are unchanged, and the diff adds no code that opens a saved handoff.

## Phase 3: Callers

## Task 3: Check every caller and add regression tests for the ones that decide on hits

Depends on: Task 2

Covers: REQ-1930004

Read each call site below and write one row per site in `./artifacts/t3-callers.md`: the function, the file and line, what it does with the result (shows the cleaned text, or decides on the hit count) and the observed effect of the wider matching, with the test that shows it. Sites:

- `has_secret`, `src/superclaude/cli/review/handoff/accept.py:246` (decides: a hit fails the reply)
- `_redact`, `src/superclaude/cli/review/handoff/assemble.py:54` (shows)
- `record_reviewer`, `src/superclaude/cli/review/handoff/engine.py:314` and `_cli`, `src/superclaude/cli/review/handoff/engine.py:355` (show)
- `clean`, `src/superclaude/cli/review/handoff/facts.py:122` (shows and counts)
- `reduce`, `src/superclaude/cli/review/handoff/intake.py:381`, `:387` and, through `scan_json_line`, `:393` (show)
- `_redact`, `src/superclaude/cli/review/handoff/publish.py:120` (shows) and `publish`, `src/superclaude/cli/review/handoff/publish.py:669` (decides: a hit stops the write with exit 4)
- `port_holder`, `src/superclaude/cli/review/handoff/eval/runner.py:116` (shows) and `_quarantine`, `src/superclaude/cli/review/handoff/eval/runner.py:1157` (decides: a hit moves the file)
- `_clean`, `src/superclaude/cli/review/handoff_cmd.py:195`, `_safe`, `:209` (show) and `scan`, `:580` (prints hit counts, exit 4)
- `_safety_rules`, `src/superclaude/cli/review/handoff/policy.py:66` (reads the pattern names and the bytes of `safety.py`; the policy hash changes, which ends reuse of runs made with the old cleaner)

Add these tests, values built at test time:

- `tests/review/test_review_handoff_cmd.py`: next to `test_scan_counts_by_pattern_name_and_exits_4_on_a_hit`, a test that `scan` on a file holding `api_key = "V"` exits 4 and reports `secret_assignment` in `hits`, and that `scan --redact` exits 0 with the value absent from the printed text.
- `tests/review/test_review_handoff_eval_runner.py`: next to `test_a_canary_in_an_infra_file_is_quarantined_and_marked_leak`, a test that a call file holding `token: "V"` is quarantined, and a test that a call file holding only ordinary stream fields (`"input_tokens": 12345678`, `"max_tokens": 32000`, `"stop_reason": "end_turn"`) is not quarantined.
- `tests/review/test_review_handoff_publish.py`: next to `test_a_secret_in_the_final_text_is_exit_4_and_nothing_is_written`, the same check with `passphrase=V` as the secret.
- `tests/review/test_review_handoff_accept.py`: next to `test_a_reply_with_a_secret_fails_the_attempt_and_leaves_no_trace`, the same check with `"api_key": "V"` in the reply.

If a caller needs a code change to stay correct, make it in that caller's file and record the file and the reason in `./artifacts/t3-callers.md`; a caller that needs none is recorded as unchanged.

Acceptance criteria:
- `./artifacts/t3-callers.md` holds one row for each site listed above, none missing, each with its observed effect and the test or reading that shows it.
- The four new tests named above exist and pass, and the clean stream file test shows that ordinary token-count fields do not cause a quarantine.
- `uv run pytest tests/review` passes in full; summary saved as `./artifacts/t3-review-suite.md`.
- `tests/review/test_review_handoff_facts.py` passes without edits (its exact redaction counts are unchanged).

## Phase 4: Wording that describes the scan

## Task 4: Bring the three brief sentences in line with the wider scan

Depends on: Task 2

Three briefs tell a model which text makes the secret scan refuse its whole reply, and name only the password forms. After Task 2 the scan also refuses a secret name followed by `=` or `:` and a value. Edit one sentence in each file, adding the new shapes in the file's own style and changing nothing else:

- `src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md`, line 49
- `src/superclaude/skills/sc-handoff-protocol/refs/chunk-brief.md`, line 41
- `src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md`, line 39

The added wording says, in plain words: the same refusal applies when `secret`, `passphrase`, `token`, `api_key` or `apikey` is followed by `=` and a word of 8 or more characters, or by `=` or `:` and quoted text of 8 or more characters. Then run `make sync-dev`.

Acceptance criteria:
- Each of the three lines names the new shapes, every statement in it is true of the pattern Task 2 added, and no other line of the three files differs.
- No `src/superclaude/` path appears in the edited lines.
- `uv run pytest tests/review tests/cli/reflect/test_reviewer_brief_constraints.py` passes, and `make verify-sync` passes; summary saved as `./artifacts/t4-briefs.md`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-handoff-protocol/refs/chunk-brief.md:41
