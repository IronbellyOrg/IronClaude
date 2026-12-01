<!-- /sc:issue bug template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). Tag each fact from the codebase pass VERIFIED (you read the line or ran the command; name it), INFERRED (reasoned from verified facts) or UNVERIFIED (not checked; never build on it); never write that something was decided unless the user's description says so. -->

## Bug Summary

`superclaude install --list` prints the core framework files but omits `ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md`, so a user cannot see that the issue templates are installed (UNVERIFIED: reported, not reproduced; see Codebase Context).

## Environment (OS, version)

- OS: Linux 6.8.0-151-generic (VERIFIED: session environment)
- Version: superclaude 6.1.0 (VERIFIED: `pyproject.toml:7`), branch `clayphi/issue-921`, read on 2026-12-01

## Current Behavior

As reported: the "Core Framework Files" block of `superclaude install --list` has no line for `ISSUE-BACKLOG.md` or `ISSUE-HANDOFF.md` (UNVERIFIED: not run; the codebase pass was read-only). The code at this checkout does not show a reason for that (see Codebase Context), so the report may come from an older installed version or a stale `~/.claude`.

## Expected Behavior

The "Core Framework Files" block lists `ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md`, each marked installed or not installed, like every other core file.

## Acceptance Criteria

- [ ] `superclaude install --list` prints a line for `ISSUE-BACKLOG.md` and a line for `ISSUE-HANDOFF.md` under "Core Framework Files", and the "Core: N available, M installed" count includes them (`uv run superclaude install --list | grep ISSUE-`)

## Steps to Reproduce

1. Install the package and run `superclaude install` so the core files are copied to `~/.claude/`.
2. Run `uv run superclaude install --list` and read the "Core Framework Files" block.
3. Look for `ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md` in that block.

Re-check: `uv run superclaude install --list | grep -c 'ISSUE-'` should print 2 when fixed; today the report says it prints 0 (UNVERIFIED: not run here; the command only reads and prints, it changes nothing).

## Impact Assessment (Severity, Blast Radius)

- Severity: low (the files are still copied by `install`; only the `--list` display is incomplete, per the report)
- Blast Radius: anyone who uses `superclaude install --list` to check what is installed; the issue-template files `~/.claude/ISSUE-BACKLOG.md` and `~/.claude/ISSUE-HANDOFF.md` that rule 10 in the global instructions and `/sc:issue` rely on look missing

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

- `src/superclaude/cli/main.py:89-101`: `--list` prints `list_core_files()` and marks each as installed when it is in `list_installed_core_files()` (VERIFIED: read).
- `src/superclaude/cli/install_core.py:165-177`: `list_core_files()` returns every `*.md` in `src/superclaude/core/` (VERIFIED: read).
- `src/superclaude/cli/install_core.py:15-30`: `KNOWN_CORE_FILES` already contains `ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md` (VERIFIED: read).
- `src/superclaude/cli/install_core.py:180-192`: `list_installed_core_files()` reports only names in `KNOWN_CORE_FILES` found in `~/.claude/` (VERIFIED: read).
- `src/superclaude/core/ISSUE-BACKLOG.md` and `src/superclaude/core/ISSUE-HANDOFF.md` both exist (VERIFIED: glob).
- `tests/cli/test_how_we_work_install.py:44-45` pins `KNOWN_CORE_FILES == frozenset(list_core_files())` (VERIFIED: read).
- INFERRED: at this checkout both names would be printed, so the omission likely comes from an older installed build (before the two files were added to the list) or from a run outside this checkout; this needs a real run to confirm.

## Root Cause (from /sc:analyze)

Not known yet. The code at `src/superclaude/cli/install_core.py:23-24` already lists both files, so the reported omission does not follow from this checkout (INFERRED); the cause in the reporter's build is unconfirmed.

## Related Issues

Not known yet

## Priority

Medium: degraded behaviour with a workaround (the files are still installed and can be seen with `ls ~/.claude`), which is the Medium trigger of the Priority rule set; it is not Low because it is not cosmetic or docs-only, and not High because no documented command fails and no work is blocked (assumption: the report concerns the display only).

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration (assumption: the repo's PR base per CLAUDE.md).

Allowed files: `src/superclaude/cli/install_core.py`, `src/superclaude/cli/main.py`, `tests/cli/test_how_we_work_install.py` (or a new test next to it); keep the diff under 30 changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: /sc:troubleshoot "superclaude install --list omits ISSUE-BACKLOG.md and ISSUE-HANDOFF.md" --scope src/superclaude/cli, then /sc:implement, then /sc:pr-submit --monitor 3.

Steps, in order:

- Step 1: reproduce with `uv run superclaude install --list | grep ISSUE-` on a fresh checkout and on the reporter's installed build; if both names print, record the reporter's version and close the report as already fixed (files: none).
- Step 2: if they do not print, find which function drops them (`list_core_files` and `list_installed_core_files` in `src/superclaude/cli/install_core.py`, the print loop in `src/superclaude/cli/main.py`) and fix that one place.
- Step 3: add the regression test described in the Test plan (files: `tests/cli/test_how_we_work_install.py`).

Drawback: if the omission only exists in an older build, the code change is empty and the work is a test only. Rollback: revert the commit; nothing outside the CLI listing is touched.

## Test plan

- Tests to add or change: first, a test that runs the `--list` command (click `CliRunner` on `install --list` with `Path.home` pointed at a temp dir after `install_core_files`) and asserts the output contains `ISSUE-BACKLOG.md` and `ISSUE-HANDOFF.md`; it must fail on any build that omits them, written before the fix (if it already passes at this checkout, keep it as the guard). Keep `test_known_core_set_matches_shipped` unchanged.
- Regression gate: `uv run pytest tests/cli/ -v`, `make lint`, `make verify-sync`
- How a reviewer verifies:
  - [ ] `uv run superclaude install --list | grep ISSUE-` prints two lines, one per file
  - [ ] tests, lint and sync pass, and `git diff --cached --name-only` lists only the allowed files

<!-- sc:issue:create template=issue-bug-simple -->
