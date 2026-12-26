---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part12Source-20261226-180016
version: "1"
priority: High
created_date: "2026-12-26"
---

# Issue 1766, part 12: keep typed keys out of the re-register line, and check a program name before it is run

Source: ./source.md
Goal: The MCP server setup (`src/superclaude/cli/install_mcp.py`) no longer prints a value that could be a key when it replaces an older registration, `check_binary_available` runs no program for an unusual name, and the changelog says so.

## Constraints

- Tests fail first: each new test is written and seen failing before the code change it covers.
- Every test fakes every outside program through the stand-in for `_run_command`; nothing is installed on this machine; `superclaude install`, `update`, `install --list`, `doctor` and `superclaude mcp` are never run by hand; every test run uses a temporary HOME, never the real home folder.
- No key or token value in any command line, log line, test fixture or record; made-up values only.
- No `shell=True` anywhere in `src/superclaude/cli/install_mcp.py`.
- The full test run is not part of this plan; only the test files and selections named in the tasks are run.
- Out of scope: the hint that says where to get a key; the two old test documents under `docs/testing/`; the repeated gateway health address; rewriting an up-to-date registration that holds an old typed key; any change to `_run_command`; any change to `src/superclaude/cli/recommend/plugin_eval.py`.
- Non-goals: no new option, no new file under `src/`, no GitHub issue, no merge.

## Phase 1: The two safety changes

## Task 1: Mask values that could be a key in the two re-register lines

File: `src/superclaude/cli/install_mcp.py`, function `install_mcp_server`, the block at lines 1263 to 1274 that sets `old_display` and prints "Re-registering {server_name}: {old_display} → {expected_command}" and "[DRY RUN] Would re-register {server_name} ({old_display} → {expected_command})". Today `old_display` is the text of `_parse_mcp_get_command` (program and arguments of a stdio server) or of `_http_signature` (address and headers of an http server), so a key typed into the older entry is printed. Source section: "Task 1".

Add one small private helper in the same file that returns the display text of an older registration with every value that could be a key replaced by `***`, and use it for `old_display` in both lines. The helper compares the older registration with the new one (`expected_command`, which comes from the installer's own table) and shows a part of the older registration only when a rule below says that it stays; every other part is printed as `***`, whatever it looks like. Rules of the helper:

- the first word of a stdio command (the program) stays when it equals the first word of the new registration, or when it is made only of letters, digits, `_`, `.` and `-` and is at most 20 characters long;
- any other word stays when the new registration holds the same word;
- a word stays when it differs from a word of the new registration only in the version after the last `@`, and that version starts with a digit, is made only of letters, digits, `.`, `+` and `-` and is at most 20 characters long (so `npx -y tavily-mcp@0.2.19` stays readable when the new registration holds `tavily-mcp@0.2.22`);
- a word that is exactly a reference `${NAME}`, alone or after `=` (for example `--api-key=${NAME}`), stays when NAME is made only of letters, digits and `_` and any text before the `=` only of letters, digits, `_` and `-`;
- for an http registration the address stays when it equals the address of the new registration, otherwise only its scheme, host and port stay; every header keeps its name, and its value stays only when it equals the value in the new registration or is a `${NAME}` reference, alone or after `Bearer `;
- known limit, which the helper's docstring states: a key of at most 20 characters typed in place of the program name, or in place of the version of a package the installer knows, is still shown.

`expected_command` is printed as today. The comparison at lines 1248 to 1251 that decides "Already installed and up to date" keeps using the unmasked text of `_parse_mcp_get_command` and `_http_signature`; those two functions keep their return values.

Tests go in `tests/cli/test_mcp_honest_results.py`, using its existing `keyed` fixture and `install` helper (the stand-in `_run_command`), written and seen failing first.

Acceptance criteria:
- A new test gives an older stdio entry of a keyed server (variable set to a made-up value) whose arguments hold a made-up 40-character value after a key-like name, in both the `NAME=value` form and the flag-then-value form, and a second made-up 40-character value as a plain argument with no name in front of it; the older entry holds the package of the installer's table with another version. The output of a real run and of a dry run contains neither made-up value, and both contain the program name and the package with its version of the older entry. The test fails on the code before the change.
- A new test gives an older http entry (the `litellm` server) whose header holds a made-up 40-character value; the output of a real run and of a dry run does not contain the value and does contain the address and the header name. The test fails on the code before the change.
- A test shows that an older entry holding a `${NAME}` reference has that reference printed unchanged.
- The existing tests of `tests/cli/test_mcp_honest_results.py`, `tests/cli/test_install_mcp_cli.py` and `tests/cli/test_install_mcp_registry.py` pass, which shows that an up-to-date registration is still reported as up to date and a changed one is still replaced.
- No real key is in any test; the made-up values appear in no file outside the test file.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:331

## Task 2: `check_binary_available` runs no program for an unusual name

File: `src/superclaude/cli/install_mcp.py`, function `check_binary_available` (line 176). It runs `[binary_name, "--version"]` through `_run_command`, which on Windows goes through `cmd /c`. Source section: "Task 2".

At the start of the function, return False without calling `_run_command` when `binary_name` is not a string or does not fully match the existing pattern `_SERVER_NAME` (line 609, `[A-Za-z0-9][A-Za-z0-9_.-]*`, added by commit 3409b7b73 for `_run_mcp_get`). Reuse that one pattern (it may be renamed or moved above the function, with its one other user `_run_mcp_get` updated in the same edit); do not write a second pattern. Update the docstring to say so.

Callers that must keep working (each passes a plain name): `ensure_global_binary` at lines 229 and 246 (the `binary` of a `requires_global_binary` entry, today only `auggie`), `check_prerequisites` at lines 578 (`npx`), 583 (the same `auggie` entry) and 585 (`npm`), and `check_precondition` in `src/superclaude/cli/recommend/plugin_eval.py` line 51, which reads the name from a file and is the reason for the check; that file is not edited.

Tests go in `tests/cli/test_mcp_honest_results.py`, written and seen failing first.

Acceptance criteria:
- A new test calls `check_binary_available` with `a&b`, `a|b`, `%X%`, a name with a space, a name with a double quote and the empty name, with `_run_command` replaced by a stand-in that records calls; each call returns False and the stand-in is never called. The test fails on the code before the change.
- A new test shows that `npx`, `npm` and the `binary` of every `requires_global_binary` entry of `MCP_SERVERS` reach the stand-in runner and return True when it reports exit code 0.
- `grep -n "shell=True" src/superclaude/cli/install_mcp.py` prints nothing.
- `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q` passes with a temporary HOME, and `tests/recommend` passes; `make lint` and `make verify-sync` pass. This run is made after Task 1 and Task 2 are both in place.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:331

## Phase 2: The record

## Task 3: Add the missing lines to the part 05 changelog entry

Depends on: Task 2

File: `CHANGELOG.md`, the unreleased entry whose heading starts "### Changed: the MCP installer reports the gateway and installed servers honestly" and ends "(issue 1766, part 05)" (lines 7 to 15). Source section: "Task 3". Add five bullets to that entry, in plain words:

- on Windows the hint for a variable that is not set names the `cmd.exe` and PowerShell forms, not `export`;
- a server name with any character outside letters, digits, `_`, `.` and `-` is never put into a command and counts as not registered;
- a dry run with the variable not set reports only what a real run would do;
- (part 12) when an older registration is replaced, the line that names it no longer prints a value that could be a key from that registration's command, arguments or headers; the program and its version are still shown;
- (part 12) a program name with any character outside letters, digits, `_`, `.` and `-` is not run and counts as not available.

Acceptance criteria:
- The five bullets are in that entry of `CHANGELOG.md`, and the two part 12 bullets match what Task 1 and Task 2 built.
- `git diff -- CHANGELOG.md` shows added lines inside that entry only; no other entry changes.
