---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-part01RemainderS-20261226-231404
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# The last places that name only `orca` also name `orca-ide` (issue 1775, part 01 remainder)

Source: ./source.md
Goal: The worker brief template, the text of the worktree hook (header and both first lines of its refusal text), the user guide and the design document name the second program name `orca-ide` beside `orca`; the stop guard's limit comment names the slow-pages case; and one stop guard test asserts that the second program was asked. No condition of any guard changes and no refusal verdict changes.

## Constraints

- No change may make a guard refuse less. In `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` only comment lines of the header (lines 1 to 61) and lines of the refusal heredoc (lines 351 to 357) change; line 349 (`[ "$WORD" = "orca" ] || exit 0`) and the scanner (lines 74 to 340) stay byte for byte. In `src/superclaude/hooks/scripts/worker-stop-guard.sh` only the comment block at lines 146 to 153 changes; its version line stays 4.
- Only these files change: `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`, `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` (byte copy only), `src/superclaude/hooks/scripts/worker-stop-guard.sh`, `docs/user-guide/freshness-hooks.md`, `docs/designs/sc-issue-launch-level-hook.md`, `tests/issue_pipeline/test_brief.py`, `tests/hooks/test_require_orca_worktree_agent.py`, `tests/hooks/test_worker_stop_guard_identity.py`.
- No test is deleted, loosened or skipped. The one existing expected value that changes is the text constant `BLOCK_MESSAGE` at `tests/hooks/test_require_orca_worktree_agent.py:32-39`. No entry of the `BLOCKED` and `ALLOWED` tables of that file changes.
- Tests start hook scripts only with a temporary home folder and made-up input. No installed hook and no real settings file is touched; nothing under `.claude/` is staged; no installed primitive gains a `src/superclaude/` path.
- Each test of new text is run and seen to fail before the text changes, except the one added assert named in Task 1 as passing at once.
- While building, run only the named test files. No full test run, commit, push or pull request is part of this plan; each needs the coordinator's word.
- The launch guard of the building session refuses every shell command that holds the name of the test file under `tests/cli/` that pins the plugin copy. That test is not run by the builder; byte equality is shown with `cmp` and the test is named for the coordinator.
- Each `superclaude evidence capture` command is run from the repository root with `--owner TASK-WF-part01RemainderS-20261226-230048`; its `--out` value is the path, from the root, of the named file inside the `artifacts` folder of this package (the folder that holds this plan).

## Phase 1: Tests that fail today

## Task 1: Change and add the text tests before any text changes

Change three test files only.

- `tests/hooks/test_require_orca_worktree_agent.py`, `BLOCK_MESSAGE` (lines 32 to 39): the first line becomes ORCA WORKTREE BLOCK: every Orca worktree gets an agent, and this command runs `orca worktree create` (or `orca-ide worktree create`) without `--agent`. The second line becomes Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name). The other three lines of the constant stay as they are. The constant is compared with `==` in `test_blocked`, `test_blocked_second_name` and `test_first_name_create_before_a_second_name_call_stays_blocked`.
- `tests/issue_pipeline/test_brief.py`: one new test, placed after `test_the_report_line_documents_one_completion_call` (lines 567 to 580) and with the same two parametrize lines, builds a brief with `brief.build(452, stage, None, NONCE, level)`, takes its one line that starts with `Report:` and asserts that it holds the text `none of the words orca, orca-ide, tmux,`. No existing test of the file changes.
- `tests/hooks/test_worker_stop_guard_identity.py`: `test_script_states_the_limit_of_asking_orca_first` (line 778) gains one more assert, that one comment line of the script holds the words `answers its pages slowly`; and `test_neither_showing_an_open_task_keeps_the_result_of_orca` (lines 621 to 627) gains the last line `assert calls[IDE] == [ARGS_FIRST]`.

Acceptance criteria:
- Run before any other file changes, `uv run pytest tests/hooks/test_require_orca_worktree_agent.py tests/issue_pipeline/test_brief.py tests/hooks/test_worker_stop_guard_identity.py -q -p no:cacheprovider` fails in exactly these places: every test of the worktree hook file that compares with `BLOCK_MESSAGE`, every case of the new brief test, and `test_script_states_the_limit_of_asking_orca_first`. Every other test passes, including `test_neither_showing_an_open_task_keeps_the_result_of_orca` with its new assert. The summary is saved as `./artifacts/t1-red.md` with `superclaude evidence capture --kind pytest`.
- `./artifacts/t1-red-note.md` lists by name which tests failed and which changed or new tests passed, and says that the added assert on the second program passes at once because the behaviour exists since part 02.
- The diff of `tests/hooks/test_require_orca_worktree_agent.py` touches only lines inside `BLOCK_MESSAGE`; the diff of `tests/issue_pipeline/test_brief.py` is additions only; the diff of `tests/hooks/test_worker_stop_guard_identity.py` against the state before this task is two added lines (or the smallest wrap of them the formatter needs).

## Phase 2: The texts name both program names

## Task 2: Change the template, the worktree hook text with its plugin copy, and the stop guard comment

Depends on: Task 1

- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` line 53: the list `orca, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline` becomes `orca, orca-ide, tmux, screen, ccsession, install_hooks, git, gh or issue-pipeline`. Nothing else on the line changes. The template is read by `src/superclaude/cli/issue_pipeline/brief.py:41`.
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`: lines 352 and 353 of the refusal heredoc become the two lines given in Task 1. Header line 4 says `orca worktree create` or `orca-ide worktree create`; line 30 says the command word is `orca` or `orca-ide` (or a path ending in either); lines 35 to 37 say that the not-blocked examples hold for both names. Nothing outside the header comment and the heredoc changes.
- `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` is replaced by a byte copy of the changed script (it stays executable).
- `src/superclaude/hooks/scripts/worker-stop-guard.sh`, the `shortcut:` comment (lines 150 to 153): after the words about an `orca` that ignores the stop signal it also names an `orca` that answers its pages slowly as a case that leaves no call for `orca-ide`. The words `answers its pages slowly` stand on one comment line, and the line that holds `shortcut:` still holds `orca-ide`.

Acceptance criteria:
- `uv run pytest tests/hooks/test_require_orca_worktree_agent.py tests/hooks/test_require_orca_worktree_agent_governed.py tests/issue_pipeline/test_brief.py tests/hooks/test_worker_stop_guard_identity.py tests/hooks/test_worker_stop_guard.py -q -p no:cacheprovider` passes; the summary is saved as `./artifacts/t2-green.md` with `superclaude evidence capture --kind pytest`.
- `cmp src/superclaude/hooks/scripts/require-orca-worktree-agent.sh plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` exits 0 and both files are executable; `bash -n` exits 0 on the worktree hook and on the stop guard. The results are written into `./artifacts/t2-note.md`, which also names the test `test_require_orca_worktree_agent_script_is_packaged_listed_and_mirrored` as the one the coordinator runs.
- The diff of the worktree hook, saved as `./artifacts/t2-hook-diff.md`, shows changed lines only at old-side line numbers up to 61 and from 351 to 357, and line 349 unchanged; the diff of the stop guard against the state before this task shows changes only inside old-side lines 146 to 153, and line 10 still reads `# worker-stop-guard-version: 4`.
- The diff of `worker-brief.txt` is one changed line (line 53), and the only difference in it is the added word `orca-ide, `.
- Start state: none, launch path unchanged: src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:349

## Phase 3: Documents, checks and notes

## Task 3: Correct the two documents, run the checks and write the pull request notes

Depends on: Task 2

- `docs/user-guide/freshness-hooks.md` lines 54 and 55: the hook blocks `orca worktree create` or `orca-ide worktree create` without `--agent`. Line 97 and the lines of that entry that follow: the stop guard script version is 4, and the entry says that the guard asks the program found as `orca` first and, when that is absent or shows no open task, as `orca-ide`.
- `docs/designs/sc-issue-launch-level-hook.md` line 178, rule Escape: the program word is written as `orca` or `orca-ide` (the guard's own case is `orca | orca-ide)` at `src/superclaude/hooks/scripts/launch-level-guard.sh:610`). No other sentence of the rule changes. The tests that read this document read only section 9, section 13 and the `| LL-TAMPER |` row.
- Write `./artifacts/t3-pr-notes.md` in plain words: what changed in each of the nine files; the tests with the result before (from `./artifacts/t1-red.md`) and after (from `./artifacts/t2-green.md`), with counts; the one changed expected text (`BLOCK_MESSAGE`) and the statement that no refusal verdict changed; that the worktree hook has no version line and the stop guard stays at version 4; that the plugin copy is a byte copy and which test the coordinator runs for it; that a machine gets the new scripts only when its hooks are installed again, which is a person's step; the line `Refs IronbellyOrg/IronClaude#1775 (parts 01 and 02)` and that no closing word is used with the issue number; that line 97 of the user guide was a follow-up of part 02 fixed here on the coordinator's rule; and the follow-up list of the source section "Not changed, listed as follow-up".

Acceptance criteria:
- `make sync-dev`, `make verify-sync` and `make lint` exit 0, and `uv run ruff format --check src/ tests/` reports no file to change; the results are saved as `./artifacts/t3-checks.md`.
- A search of `src/` and `plugins/` for the old sentence "this command runs `orca worktree create` without" finds no line; a search of `docs/user-guide/freshness-hooks.md` for "script version 3" finds no line. Both results are written into `./artifacts/t3-checks.md`.
- `./artifacts/t3-pr-notes.md` exists and holds each item named above; every count in it equals the count in the evidence file it names.
- `git status --short` shows changes outside `.dev/` only in the nine files of the Constraints and, while part 02 is not yet recorded, in `tests/hooks/test_worker_stop_guard.py`; the output is saved as `./artifacts/t3-status.md`.
