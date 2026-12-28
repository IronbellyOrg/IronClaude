---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part4Source-20261227-231900
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Say when a `reflect run` flag has no effect

Source: ./source.md
Goal: a user who sets a `reflect run` flag that has no effect (`--depth`, `--promote`, `--no-promote`, `--reachability`, `--no-reachability`, `--max-fix-iterations`, `--tmux` when no window opens, `--tier2-fallback` with the stub transport) is told so plainly; nothing else about the run changes.

## Constraints

- No change to behaviour, exit codes, written files or the arguments of the run started inside a window.
- A flag the user did not type prints nothing.
- Edit skills and commands under `src/superclaude/`, then `make sync-dev`; never stage `.claude/`.
- Leave unchanged: pinned text (the "Moved from CLAUDE.md" section of `docs/developer-guide/technical-architecture.md`, the contract code block of section 9.1 of the reflect skill) and dated records (`docs/releases/`, `docs/testing/v*/`, `docs/testing/master-*/`).
- The guide keeps its `Default:` statements and its list of every flag, which `tests/cli/reflect/test_docs_cli_parity.py` reads.

## Phase 1: Notes and help

## Task 1: Print a note for each flag the user set that has no effect

In `src/superclaude/cli/reflect/commands.py`, in `run`, next to the `--fix` warning, print one line to stderr for each of these four flags only when click reports that the user gave it on the command line (`ParameterSource.COMMANDLINE`), whatever its value: `--depth` (both values run the same review), `--promote` or `--no-promote` (this route never promotes the task), `--reachability` or `--no-reachability` (this route runs no reachability check), `--max-fix-iterations` (nothing is fixed). Each line names the flag as typed and says it has no effect. The window run passes these flags on even when the user did not type them, so it must print none of the four notes: have `_INNER_BOOT` set an environment variable that marks the window run, and have `run` pop it and skip the four notes; the forwarded argument list stays as it is, and the outer run has already printed the notes. Two more cases, found by the plan review, get a note in the same way: `--tmux` typed when no window opens (tmux missing, already inside it, or a preview), printed where `run` decides not to open one; and `--tier2-fallback` typed together with `--transport stub`, which forces the fallback off. The `--fix` warning is unchanged. Drop `--depth deep` from the example in the `reflect` group help. Rewrite the help of `--depth`, `--promote/--no-promote` and `--reachability/--no-reachability` to say each has no effect and why; `--max-fix-iterations` already says so.

Acceptance criteria:
- Tests in `tests/cli/reflect/test_cli_smoke.py`, failing without the change, that read `result.stderr`: for each of the six flag spellings, `run <task> --dry-run <flag>` prints a note naming it, and exits with the same code as without it.
- Tests see the `--tmux` note when `_is_tmux_available` is faked false and no note when a window opens, and see the `--tier2-fallback` note with `--transport stub`, and none with the default transport or with `--transport stub` alone.
- A test runs `run <task> --dry-run` with no flag and sees none of the notes.
- A test with `_is_tmux_available` faked true and `_launch_tmux` stubbed sees the `--depth` note in the outer run.
- A test runs `_INNER_BOOT` for real, as a subprocess in a temporary repository, with `reflect run <task> --base HEAD --dry-run` and the flags the window run always passes, and sees the preview on stdout and none of the new notes on stderr.
- A test runs `run --help` and sees "no effect" in the help of each of `--depth`, `--promote` and `--reachability`, checked option by option.
- Two existing tests read only standard output, so that the new notes neither break them nor make them unable to fail: the exact preview comparison in `tests/cli/reflect/test_preview_matches_process.py` and the `--no-reachability` check in `tests/cli/reflect/test_promote_plumbing.py` use `result.stdout`.
- `uv run pytest tests/cli/reflect -q` passes, with the existing tests of the forwarded argument list unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/reflect/commands.py:343

## Phase 2: Documents

## Task 2: Correct every current document that presents these flags as working

Depends on: Task 1

Say that the four flags have no effect on `reflect run`, that it never promotes the task, and take them out of example commands:
- `docs/guides/reflect-cli-tools-guide.md` (also mention the two extra cases in the `--tmux` and `--tier2-fallback` option entries): the note at the top, the "what PR #159 added" list, the state machine, the four option entries, the examples, section 6 on the two gate sites (including why generators pass `--no-promote`) and the cheat sheet.
- `docs/user-guide/commands.md` (the `reflect run` flag tables and examples) and `docs/user-guide/flags.md` (the CLI wrapper paragraph).
- `docs/getting-started/upgrading.md`: the row saying `reflect run` promotes by default.
- `README.md`: the sentence describing the gate as "audit, verdict, promote".
- `docs/testing/release/guides/D12-reflect.md`: the route summary, the help excerpt and its sentence about the stated defaults, and the steps that pass these flags, whose expected output gains the notes.
- `CHANGELOG.md`: an entry under `[Unreleased]`.

Acceptance criteria:
- `git grep -n -i -E 'promot|reachab|--depth|max-fix' -- README.md docs/guides/reflect-cli-tools-guide.md docs/user-guide/commands.md docs/user-guide/flags.md docs/getting-started/upgrading.md docs/testing/release/guides/D12-reflect.md` is read hit by hit: no line says or implies that one of the four flags changes a `reflect run`, or that `reflect run` promotes. A remaining hit says there is no effect, sits under a note that says so, is about the `/sc:reflect` skill or another command, shows an invalid value being rejected, or is a test-guide step that expects the note.
- `CHANGELOG.md` has the entry, and the implementer's report saves this line for the pull request: C-0451, fixed: every `reflect run` flag without effect now says so.
- `uv run pytest tests/cli/reflect tests/review -q -k reflect`, `make lint` and `make sync-dev && make verify-sync` pass, with their output saved under `./artifacts/`.
- Start state: none, launch path unchanged: src/superclaude/cli/reflect/commands.py:545
