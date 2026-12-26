# Issue 1766, part 12: keep typed keys out of the re-register line, and check a program name before it is run

Source of this text: the part 12 comment on issue 1766 (https://github.com/IronbellyOrg/IronClaude/issues/1766#issuecomment-8099122570), the coordinator's orders of 2026-12-26 17:34 and 17:36 UTC, and a reading of the code at commit eb9e8aec5.

## Background

Part 05 of this issue (pull request 1939, merged) recorded two older safety gaps in the MCP server setup, `src/superclaude/cli/install_mcp.py`.

1. When an older registration is replaced, `install_mcp_server` prints that registration's command. The text comes from `_parse_mcp_get_command` (program and arguments of a stdio server) or `_http_signature` (address and headers of an http server), is held in `old_display`, and is printed by the "Re-registering" line and by its dry-run form "[DRY RUN] Would re-register". A key that someone typed into the older entry's command, arguments or headers therefore appears on the screen and in any saved install output.
2. `check_binary_available(binary_name, expected_version=None)` runs `[binary_name, "--version"]` through `_run_command` with no check of the name. One caller, `src/superclaude/cli/recommend/plugin_eval.py`, reads the name from a file (`precondition.get("binary", "")`). On Windows `_run_command` goes through `cmd /c`, which acts on characters such as `&`, `|` and `%`. Commit 3409b7b73 already closed the same gap for server names with `_SERVER_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")` in `_run_mcp_get`.

## Tasks

### Task 1: the re-register lines never print a value that could be a key

In `src/superclaude/cli/install_mcp.py`, the "Re-registering" line and the "[DRY RUN] Would re-register" line print the older registration through one small masking helper, so that no value that could be a key from the older registration's command, arguments or headers is printed.

- The program name and the package with its version (for example `npx -y tavily-mcp@0.2.22`) MUST stay readable.
- A value after a key-like name MUST be masked: `NAME=value` where NAME contains KEY, TOKEN, SECRET, PASSWORD, PASSWD, AUTH or BEARER in any letter case; the argument that follows a flag with such a name (for example `--api-key value`); a header value (the `name:` stays, the value is masked); and the user part and the query values of an address.
- A reference of the form `${NAME}` is not a key and MUST stay readable.
- The new registration text (`expected_command`) comes from the installer's own table and is printed as today.
- The comparison that decides "up to date" keeps using the unmasked text; only the printed text is masked.

AC:
- A new test in `tests/cli/test_mcp_honest_results.py` registers an older stdio entry whose arguments hold a made-up 40-character value after a key-like name; neither a real run nor a dry run prints that value, and both still print the program name and the package with its version. The test MUST fail before the change.
- The same holds for an older http entry whose header holds a made-up 40-character value: the value is not printed, the address and the header name are.
- A `${NAME}` reference in an older entry is printed unchanged.
- Made-up values only; no real key in any test, command line or record.

### Task 2: `check_binary_available` refuses an unusual program name

`check_binary_available` MUST return False, and start no program, for a name that is not a string or has any character outside letters, digits, `_`, `.` and `-`, in the same way as the server name check of commit 3409b7b73 (reuse that pattern; do not write a second one).

AC:
- A new test calls `check_binary_available` with `a&b`, `a|b`, `%X%`, a name with a space, a name with a quote and the empty name; each returns False and the stand-in runner is never called. The test MUST fail before the change.
- A test shows that every program name the installer itself passes still gets through: `npx`, `npm`, and the `binary` of every `requires_global_binary` entry of `MCP_SERVERS` (today `auggie`).
- `grep -n "shell=True" src/superclaude/cli/install_mcp.py` still prints nothing.

### Task 3: the changelog says what part 05 and part 12 changed

In `CHANGELOG.md`, in the unreleased entry of part 05 (heading "### Changed: the MCP installer reports the gateway and installed servers honestly, ... (issue 1766, part 05)"), add the lines that entry lacks:

- on Windows the hint for a missing variable names the `cmd.exe` and PowerShell forms, not `export`;
- a server name with any character outside letters, digits, `_`, `.` and `-` is never put into a command and counts as not registered;
- a dry run with the variable unset reports only what a real run would do;
- (part 12) the re-register line no longer prints a value that could be a key from the older registration;
- (part 12) a program name with any character outside letters, digits, `_`, `.` and `-` is not run and counts as not available.

AC: the five lines are in that entry; no other entry changes.

### Task 4: the affected tests pass

AC: `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q` passes, run with a temporary HOME; `make lint` and `make verify-sync` pass.

## Constraints

- Tests fail first: each new test is written and seen failing before the code change.
- Every test fakes every outside program (the stand-in `_run_command`); nothing is installed on this machine; `superclaude install`, `update`, `install --list`, `doctor` and `superclaude mcp` are never run by hand; never the real home folder.
- No key or token value in any command line, log line, test fixture or record; made-up values only.
- No `shell=True`.
- The full test run is not part of this plan: it is run only after the coordinator says so.

## Out of scope

The hint that says where to get a key; the two old test documents under `docs/testing/`; the repeated gateway health address; rewriting an up-to-date registration that holds an old typed key; a change to `_run_command`; a change to `src/superclaude/cli/recommend/plugin_eval.py` (it is covered by the check inside `check_binary_available`).

## Non-goals

No new option, no new file under `src/`, no GitHub issue, no merge.

## Revision 1

- Replaces package: TASK-WF-part12Source-20261226-173858 (archived under .dev/tasks/archive/TASK-WF-part12Source-20261226-173858/)
- Review report: .dev/tasks/archive/TASK-WF-part12Source-20261226-173858/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part12Source-20261226-180016 (archived under .dev/tasks/archive/TASK-WF-part12Source-20261226-180016/)
- Review report: .dev/tasks/archive/TASK-WF-part12Source-20261226-180016/artifacts/reflect-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
