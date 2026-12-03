---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261203-122652
version: "1"
priority: Medium
created_date: "2026-12-03"
---

# Refuse token-shaped strings in the closeout text gate (issue 802, item C21)

Source: ./source.md
Goal: `text_refused` in the closeout settle script refuses a text that holds a token-shaped string, as it already refuses a dash. It prints only a fixed reason, never the match, fails closed when the check itself cannot run, and a refused text is never posted. One table test proves a dash text and a token text are refused and a normal sentence passes, in both places a text enters the gate.

## Constraints

- Scope is `text_refused` in `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` only. No change to `complete.py`, `brief.py`, any other write path, or the worker `Secrets:` rule. No masking and no fail-open option: a refused text is not sent.
- The match is never printed, logged, serialized or copied. The new check reads the file `text_refused` already receives and adds no file, no copy and no output other than the fixed reason lines. The callers already copy their input into the `WORK` temporary directory before the check, and the exit trap of the script removes it; that stays as it is.
- The shell script stays free of `python3`, of any `src/superclaude` path and of any dash character (pinned by `test_settle_script_source_scan`), so the patterns are written into the script as `grep -E` patterns, not imported from Python. The scan test also forbids a `printf` piped into a quiet `grep` (`test_settle_script_has_no_early_exit_pipe_from_printf`), so the check uses no such pipe.
- The scanner's placeholder exclusion is not reused: a token-shaped string is refused even when its line holds a word such as a placeholder marker.
- The scanner's regular expressions are ported, not copied: a backslash inside a POSIX bracket is a literal, so hyphens go last in a class and `\s` becomes `[:space:]`.
- Test fixtures build synthetic tokens at run time by joining short pieces, so no complete token-shaped literal sits in the repository. No real credential is used.
- Keep every changed file free of em and en dashes, and keep the PR #1127 retry and reopen logic of `settle.sh` unchanged.

## Phase 1: Secret refusal in the gate

## Task 1: Add the token-shaped string refusal to text_refused

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, inside `text_refused` (definition near line 166, callers `verdict_load` near line 564 and `write_done` near line 727), add one check right after the dash check and before the closeout marker check. Hold the ports of the scanner's `_SECRET_PATTERNS` (`src/superclaude/cli/audit/credential_scanner.py`, lines 18 to 49) in one table inside the script: a quoted here-document (`<<'PATTERNS'`) read with `while IFS=' ' read -r name flag re; do ... done <<'PATTERNS'`, one line per pattern, fields `name`, `flag` (`i` or `-`) and the rest of the line as the extended regular expression, so no shell quoting can alter a pattern. The names are the scanner's: `aws_access_key`, `aws_secret_key`, `github_token` (its `{36,}` form also covers `github_classic_token`), `generic_api_key`, `generic_token`, `generic_password`, `private_key`, `slack_token`, `stripe_key`. Port rules: `\s` becomes `[[:space:]]` outside a bracket and `[:space:]` inside one (`[^[:space:]"']`), non-capturing groups become plain groups, and a class that held `\-` or `\.` is written with the hyphen last (`[A-Za-z0-9_.-]`). The three generic patterns use `-i`; the others are case sensitive.

Each pattern runs as `LC_ALL=C grep -q -E [-i] -e "$re" -- "$file"` (the same locale setting as the dash check, `-e` so a pattern that starts with hyphens is never read as an option, and `--` before the file). The grep result decides: status 0 prints `settle: the text holds a token-shaped string` to stderr and returns 0 (refused); status 1 goes on to the next pattern; any status above 1 prints `settle: the text could not be checked for token-shaped strings` to stderr and returns 0 (refused, fail closed). No `-o`, `-n` or `-H` option and no echo of any line, so the match never reaches an output. Update the doc comment above `text_refused` to list the new check, and change the message of the `verdict_refuse` call near line 565 to `the text breaks the title, name, dash or token rule`; Grep the tests and docs for the old sentence and update every hit. Keep the return contract: 0 refused, 1 accepted.

Acceptance criteria:
- `text_refused` returns 0 for a file holding a string that matches any pattern of the table, including a hyphenated `generic_token` value and the `private_key` header line, and 1 for an ordinary sentence, a path such as `src/superclaude/skills/x.md` and a 40 character commit hash.
- A stubbed `grep` that exits 2 makes `text_refused` return 0 (refused) with the could-not-be-checked reason, never 1.
- The check adds no new file and no new output: stdout is unchanged, and stderr gains only one of the two fixed reason lines, which hold no part of the matched text.
- Both callers keep working unchanged: a `done` verdict with a token-shaped string in the reason is refused as `no_verdict` with no GitHub write, and a `--what` sentence with one is replaced by the default `N files changed.` sentence.
- `settle.sh` has no `python3`, no `src/superclaude` path, no em or en dash and no `printf ... | grep -q` early-exit pipe (the existing `test_settle_script_source_scan` and `test_settle_script_has_no_early_exit_pipe_from_printf` still pass).

## Phase 2: Tests

## Task 2: Add the table test for dash, token and normal text

Depends on: Task 1

In `tests/skills/test_closeout_protocol.py`, near `test_verdict_refuses_an_agent_or_model_name_or_a_dash` (line 2065), add one parametrized table test over three rows: a text with an em dash, a text with a synthetic token, and a normal sentence. Build the token at run time from pieces (for example `"ghp_" + "a" * 36`). Each row runs in both places a text enters the gate, with the outcome that place really has. In the verdict `reason` (through `verdict_text` and `issue_with_verdict`): the dash row and the token row are refused through `_no_write_and_refused` (exit 1, `why=no_verdict`, `writes(scratch) == []`) and stderr holds the fixed reason line of the row (and may also hold the `verdict refused` line); the normal row closes as `closed_now` and posts the note. In the `--what` sentence (through `run_issue` with a valid verdict): the dash row and the token row end `closed_now` and the posted note (`comments_of(scratch)`) holds the default `N files changed.` sentence and none of the row's text; the normal row posts the sentence itself. For the token row, also assert the token text appears in neither `res.stdout` nor `res.stderr`, nor in any recorded `gh` call (`scratch.gh_calls()`). N-1: add a second test for the fail-closed branch, through the verdict path because `text_refused` cannot be called directly. Run a `done` verdict with the token sample in its `reason` and a `grep` shim in `bin_dir` (first on PATH, near line 520), or passed through the `env` argument of `Scratch.run`. The shim exits 2 only when its arguments hold `-q`, `-E` and `-e` (the new call) and otherwise runs the real `grep` by absolute path, since the script has about 14 other grep calls. Assert exit 1, `why=no_verdict`, the line `settle: the text could not be checked for token-shaped strings` on stderr, `writes(scratch) == []`, and no part of the sample in `res.stdout` or `res.stderr`; a fail-open build fails this test.

Acceptance criteria:
- The test has one row per case and fails if the token check is removed from `text_refused` (the verdict token row would close as `closed_now`, the `--what` token row would post the token).
- The dash row still passes, so the dash refusal is proven unchanged.
- The test file holds no complete token-shaped literal (no line that the scanner of `credential_scanner.py` would flag), so `detect-secrets` stays clean without a new baseline entry.

## Task 3: Add the scanner and gate agreement test

Depends on: Task 1

In `tests/skills/test_closeout_protocol.py`, add a test that keeps the shell table and the Python scanner in step, as the guard for the issue's line "use the credential scanner's existing patterns". Hold one synthetic sample per scanner pattern name, built at run time, ten in all (`github_classic_token` has its own sample although the shell table covers it with `github_token`); the `generic_token` sample holds a hyphen and the `private_key` sample is the header line. Assert that the set of sample names equals the names in `_SECRET_PATTERNS` of `src/superclaude/cli/audit/credential_scanner.py` (so a new scanner pattern fails the test until a sample and a shell entry exist), that `scan_content` reports at least one real secret for each sample, and that a verdict carrying the sample in its `reason` is refused. Add one more row: a sample whose line also holds a placeholder word (the scanner would exclude it) is still refused by the gate, proving the placeholder exclusion is not reused.

Acceptance criteria:
- Adding a pattern to `_SECRET_PATTERNS` without a sample and a shell entry makes the test fail with the missing pattern name.
- Every one of the ten samples is refused by the gate, stderr holds the fixed reason line (and on the verdict path may also hold the `verdict refused` line) and no part of the sample, and the placeholder row is refused too.
- `uv run pytest tests/skills/test_closeout_protocol.py tests/audit/test_credential_scanner.py -v` passes in full, so no existing closeout test (including the secret canary test `test_truth_never_prints_a_secret`) regresses and no existing verdict fixture is now refused by mistake.

## Phase 3: Documentation

## Task 4: Name the token refusal in the closeout refs

Depends on: Task 1

Update `src/superclaude/skills/sc-closeout-protocol/refs/settle.md` (section 6, the title, name and dash checks, and the sentence near line 83) and `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md` (line 51) so each says the script also refuses a token-shaped string, prints only a fixed reason and never the match, and that a check that cannot run also refuses. State the known limit in `refs/settle.md`: the generic password and token patterns can refuse an ordinary sentence that holds `password:` or `token:` followed by a long word, and the answer is to reword the text. Do not edit `docs/designs/sc-closeout.md` or `SKILL.md`; their no-secret rule already covers this.

Acceptance criteria:
- Both ref files mention the token refusal in plain English with no em or en dash and no `src/superclaude/` path.
- `uv run pytest tests/skills/test_closeout_protocol.py -v` still passes, including the static tests that read the ref files.

## Phase 4: Distributed copy

## Task 5: Resync the plugin mirror of the closeout skill

Depends on: Task 1, Task 4

Copy the changed files to the tracked mirror under `plugins/superclaude/skills/sc-closeout-protocol/`: `scripts/settle.sh`, `refs/settle.md` and `refs/done-check.md`, byte for byte from `src/superclaude/skills/sc-closeout-protocol/`, keeping the executable bit of `settle.sh`. Then run `make sync-dev` so the gitignored development copies under `.claude/` match the source, and run the checks. The generated `.claude/` copies are never staged.

Acceptance criteria:
- `diff -r src/superclaude/skills/sc-closeout-protocol plugins/superclaude/skills/sc-closeout-protocol` reports no difference (the two folders are identical today, so any difference is a missed copy).
- `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` is executable, and after `make sync-dev` the commands `make verify-sync` and `uv run ruff check tests/skills/test_closeout_protocol.py` pass.
- `uv run pre-commit run detect-secrets --files <each changed file>` passes; when it flags a pattern line of `settle.sh`, that line gets an allowlist pragma comment (the pattern is a regular expression, not a credential).
- `git status --short` shows no path under `.claude/` as a change to stage.
