---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan05FreshnessS-20261225-130901
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# The freshness hooks report correct facts and keep their state safe (sub-issue 1820 of issue 1775)

Source: ./source.md
Goal: The per-turn context note of the freshness hooks (hooks that remind the model to read files again and that check that an edit follows a read) states true facts, and a hostile session id or two hooks writing at once cannot damage the hooks' state files.

## Constraints

- No change may make a guard refuse less. If one seems needed, stop and ask the coordinator.
- One behaviour change is stated openly: with the session id `../../x`, today the read is recorded and the edit allowed; after this plan the edit is refused. That is more refusal. No other verdict changes.
- An unsafe id gets no shared safe name for reads. For an id such as `a/b` today's recorder writes nothing and the later edit is refused; recording such a read under a shared name would allow the edit, which is a guard refusing less.
- Change only the files a task names. A further file needs the coordinator's yes first; stop and ask, naming the file.
- No plugin file changes. The plugin copies of `freshness-subagent-stop.sh` and `auggie-flag-clear.sh` stay as they are and are recorded as differing (Task 5).
- `src/superclaude/hooks/scripts/freshness-subagent-start.sh` and `src/superclaude/hooks/hooks.json` are not changed.
- Never edit, disable, move or reinstall an installed hook, and never change a real settings file. Never run `superclaude install` on this machine.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No test is deleted, loosened or skipped. All new tests are written in Task 1, before any script changes, and their failing run is saved there. Tasks 2 to 5 add no new test expectation; if a Task 1 test turns out to be wrong, stop and ask.
- Every hook stays fail-open as today: it exits 0 on its own errors, and `freshness-pre-edit.sh` exits only 0 or 2.
- On a host without `flock` (the system tool that locks a file) the trim and the writer behave as today.
- What the lock promises: a trim never removes a line written under the lock. It does not promise that no record is ever lost; a lost line only causes one more refusal and one more Read.
- Written limits, to be repeated in the pull request text: the `litellm` entry in the settings proves that the gateway is registered, not that code search works; a registration in a project file is not read.
- While building, run only the test files a task names. `tests/cli/test_verify_sync_hooks.py` rewrites real repository files while it runs: run it alone, never in parallel with another test run.
- After Task 5 and before the commit the worker runs the full suite once with `make test` and saves the output to `./artifacts/full-run.log`. Failures in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py` are rerun alone with the session's own environment variables unset before they count.
- The worker never merges and never rebases. If the branch is behind `origin/integration`, the worker asks the coordinator after the commit and before the push; after the coordinator's update the worker runs `make sync-dev`, `make verify-sync` and `make test` again, saved to `./artifacts/full-run-after-update.log`. A failed repeated run means no push.
- Handoff to the pull request: the text holds one outcome each for findings C-0698, C-0752, C-0751, C-0869 and C-0750; the tests run with before and after results (from `./artifacts/t1-red.log` and `./artifacts/t5-acceptance.log`); every verdict that changed (the `../../x` case above); the written limits; and the two "Refs" lines for sub-issue 1820 and issue 1775. A governed worker writes this text to a file and passes the file.
- `.dev/tasks/` is staged with `git add .dev/tasks`. Nothing under the project settings folder is staged.

## Phase 1: Tests first, seen failing

## Task 1: Write the new test file for the freshness hooks and save one failing run

File: a new `tests/hooks/test_freshness_state.py`. No script is changed in this task.

The tests run the six scripts under `src/superclaude/hooks/scripts/` (`freshness-user-prompt.sh`, `freshness-session-start.sh`, `freshness-pre-edit.sh`, `freshness-post-read.sh`, `freshness-subagent-stop.sh`, `auggie-flag-clear.sh`) with `bash`, a temporary `HOME` and made-up hook input on standard input, in the way `tests/hooks/test_freshness_pre_edit_create_case.py:24-35` already does. Where a test must control the order of two processes, it puts small stand-in programs first on a test-only program search path and lets them wait on a named pipe; no test proves an order with a sleep.

Write these tests of new behaviour:

- Server test (source: "The server test accepts `auggie` or `litellm`"). With a temporary `.claude.json` whose `mcpServers` holds only `litellm`, the project folder listed in the temporary `auggie-projects.txt`, and a pending file for the session, `freshness-user-prompt.sh` prints the line `auggie_first_required=1`. With the same settings and input `source: resume`, `freshness-session-start.sh` creates `state/auggie-first-pending/<session id>.txt`. With neither `auggie` nor `litellm` registered, no reminder line appears and no pending file is created.
- Warning text. With `litellm` registered and the project not listed, and with paths short enough that the text stays under the 300-character limit of `freshness-user-prompt.sh:12`, the "project not indexed" warning names both `mcp__litellm__augment_code-augment_code_search` and `mcp__auggie__codebase-retrieval`.
- Count. In a temporary git repository with an untracked file named `a M b`, an added file named `x M y` and nothing modified, the context note of `freshness-user-prompt.sh` holds `dirty=0M/1U`. A second case with one really modified file reports `1M`.
- Memory index. For a memory file that starts with a header block (a `---` line, fields, a `---` line), the `memory_index=` value of `freshness-session-start.sh` never holds `---`. With a `description:` field it shows that value; with a description that spans lines it shows the first text line; with a header that has no description it shows the first non-blank line after the header. A memory file with no header shows its first line as today.
- Unsafe ids. For each of the ids `a/b` and `../../x`: a `freshness-post-read.sh` run for an existing file followed by a `freshness-pre-edit.sh` Edit of that file exits 2. Marker files placed outside the state folder at the places each id would reach (for `../../x`, a file `x.txt` in the temporary `.claude` folder, and its `.lock` neighbour) keep their bytes and no new file appears outside the state folder, after a run of each of the six scripts with that id; for `auggie-flag-clear.sh` the run uses a tool name its case body accepts. With an unsafe id the counters land in the files named `unknown.txt`, and neither reminder block writes a pending file or prints a reminder line.
- Lock, overlap. With more than 5000 lines in `reads.jsonl` and two sessions: a trim (`freshness-session-start.sh`, `source: startup`) is held at a set point after it has taken `reads.jsonl.lock`; a `freshness-post-read.sh` append for the second session starts; the trim is released; the appended line is in `reads.jsonl` afterwards, and so is a line of the first session written before the trim.
- Lock, timeout. While the test holds `reads.jsonl.lock`, the trim does not rewrite `reads.jsonl` (same bytes) and leaves no `reads.jsonl.*` temporary file behind. While the test holds the lock for longer than half a second, the writer still appends its line.
- No `flock`. With a program search path that holds no `flock`, the trim still shortens the file and the writer still appends.

Write these tests that must pass before and after (source: "for `a.b`, a normal id and a missing id, the verdicts are the same as before"): for the ids `a.b` and a normal id, a recorded read followed by an Edit exits 0 and an Edit with no read exits 2; for input with no session id the counters use `unknown.txt`, a read followed by an Edit exits 0, and no reminder appears.

Then run `uv run pytest tests/hooks/test_freshness_state.py -v` once, before any script change, and save the complete output as `./artifacts/t1-red.log`. Write `./artifacts/t1-red.md`: one line per failing test with its cause in today's script (file and line), and the list of tests that pass today with the reason each is expected to.

Acceptance criteria:
- `tests/hooks/test_freshness_state.py` exists and holds a test for every bullet above; `uv run ruff check tests/hooks/test_freshness_state.py` passes.
- `./artifacts/t1-red.log` shows failing tests for: the `litellm`-only reminder line and pending file; the warning text; the `0M` count; the memory index header; the `../../x` read-then-edit refusal; the marker files for `../../x`; the overlap; the timeout without rewrite or leftover file.
- `./artifacts/t1-red.md` names a cause for every failing test, and every test of the "must pass before and after" group passes in the log.
- The diff of this task holds only the new test file; no file under `src/` or `plugins/` is changed.
- Each test uses a temporary `HOME`; none reads or writes the real home folder, and none proves an order with a sleep.

## Phase 2: True facts in the context note

## Task 2: Make the reminder accept either server, fix the count and show the memory description

Depends on: Task 1

Files: `src/superclaude/hooks/scripts/freshness-user-prompt.sh`, `src/superclaude/hooks/scripts/freshness-session-start.sh`.

- Server test. At `freshness-user-prompt.sh:156` and `freshness-session-start.sh:135` the `jq` test `has("auggie")` becomes true when `mcpServers` has `auggie` or `litellm`.
- Warning text. The "project not indexed" warning at `freshness-user-prompt.sh:182` names both search tools, `mcp__litellm__augment_code-augment_code_search` and `mcp__auggie__codebase-retrieval`. The short form at line 184 and the 300-character limit stay unchanged.
- Count. The pattern at `freshness-user-prompt.sh:71` (`'^.M| M|^M '`) becomes `'^(.M|M.) '`.
- Memory index. At `freshness-session-start.sh:65-67`, in place of the first line of each memory file: when the file starts with a header block, show the value of its `description:` field (for a description that spans lines, its first text line); when the header has no description, show the first non-blank line after the header; when the file has no header, show its first line as today. The limits of 8 files and 80 characters stay.

Acceptance criteria:
- `uv run pytest tests/hooks/test_freshness_state.py -v` passes the server, warning, count and memory index tests of Task 1; output saved as `./artifacts/t2-tests.log`.
- With neither server registered, no reminder line appears and no pending file is created (the Task 1 test for it passes).
- `tests/skills/test_mcp_proxy_names.py` passes: no line of a changed script holds `mcp__auggie-mcp__`.
- No line outside the four places named above is changed in the two scripts (shown by the diff).
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:49

## Phase 3: State files that hostile or concurrent input cannot damage

## Task 3: Keep an unsafe session id away from every state file name

Depends on: Task 2

Files: `src/superclaude/hooks/scripts/freshness-user-prompt.sh`, `src/superclaude/hooks/scripts/freshness-session-start.sh`, `src/superclaude/hooks/scripts/freshness-pre-edit.sh`, `src/superclaude/hooks/scripts/freshness-post-read.sh`, `src/superclaude/hooks/scripts/freshness-subagent-stop.sh`, `src/superclaude/hooks/scripts/auggie-flag-clear.sh`.

A session id is unsafe when it is empty or holds any character outside `[A-Za-z0-9._-]`, the check `src/superclaude/hooks/scripts/freshness-subagent-start.sh:16-18` already has. A missing id stays `unknown`, as today. For an unsafe id:

- Counters use the file name `unknown`: the turn counter, the last prompt time and the background agent count in `freshness-user-prompt.sh` (lines 30, 48, 62); the three seeded counters and the last prompt time read in `freshness-session-start.sh` (lines 19-22, 77); the tool-call counter in `freshness-pre-edit.sh` (line 39); the background agent count in `freshness-subagent-stop.sh` (line 11).
- The read recorder `freshness-post-read.sh` exits 0 before any write (before the counter file at line 31 and before the append at line 53).
- The reminder blocks are skipped: `freshness-user-prompt.sh:134-192` and `freshness-session-start.sh:132-142`.
- `auggie-flag-clear.sh` exits 0 before line 24.
- The edit gate in `freshness-pre-edit.sh` (lines 64-71) still compares the raw id.

Acceptance criteria:
- `uv run pytest tests/hooks/test_freshness_state.py -v` passes every unsafe-id test of Task 1 and the whole "must pass before and after" group; output saved as `./artifacts/t3-tests.log`.
- For `a/b` and `../../x`, a read followed by an Edit of an existing file exits 2, and the marker files outside the state folder keep their bytes for each of the six scripts.
- For `a.b`, a normal id and a missing id the verdicts are the same as in `./artifacts/t1-red.log`.
- `tests/hooks/test_auggie_first.py`, `tests/hooks/test_auggie_flag_clear_mcp_prefix.py`, `tests/hooks/test_freshness_pre_edit_create_case.py` and `tests/hooks/test_freshness_subagent_start_policy.py` pass with no edit to them.
- The case body of `auggie-flag-clear.sh` (the tool name prefixes at line 23) is unchanged.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:90

## Task 4: Put the trim and the writer of reads.jsonl under one shared lock

Depends on: Task 3

Files: `src/superclaude/hooks/scripts/freshness-session-start.sh` (the trim, lines 31-54), `src/superclaude/hooks/scripts/freshness-post-read.sh` (the writer, lines 31-54).

- The trim takes `reads.jsonl.lock` before it creates its temporary file (today the file is made at line 38 and the lock is taken at lines 40-43). When it cannot get the lock it never rewrites `reads.jsonl`. It leaves no temporary file behind on any path.
- The writer releases its per-session counter lock, then waits at most half a second for `reads.jsonl.lock`, then appends its line in any case.
- On a host without `flock` both behave as today.

Acceptance criteria:
- `uv run pytest tests/hooks/test_freshness_state.py -v` passes in full, including the overlap, timeout and no-`flock` tests; output saved as `./artifacts/t4-tests.log`.
- In the overlap test the line appended during the trim is in `reads.jsonl` afterwards.
- With the lock held by the test, the trim leaves `reads.jsonl` byte-identical and no `reads.jsonl.*` temporary file exists afterwards.
- With the lock held for longer than half a second, the writer still appends, and its run ends within the test's time limit.
- The record the writer appends has the same fields as today (`ts`, `ts_unix`, `session_id`, `path`, `tool_call_idx`), and it is still written with one `printf` after the complete line is built.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:172

## Phase 4: Records and closing checks

## Task 5: Record the two newly differing plugin copies and run the closing checks

Depends on: Task 4

File: `docs/testing/release/plugin-drift.md`. No plugin file changes.

- Add the line `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` to the sorted list (after `plugins/superclaude/hooks/hooks.json`, line 47) and the line `plugins/superclaude/hooks/scripts/freshness-subagent-stop.sh` (after `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh`, line 52).
- In the sentence at line 7 the count "48 differ" becomes "50 differ". The counts line at line 78 stays unchanged.
- Run `make sync-dev`, then `make verify-sync`, then `make lint`. Save the three outputs as `./artifacts/t5-sync.log`.
- Run the acceptance set and save the output as `./artifacts/t5-acceptance.log`: `uv run pytest tests/hooks/test_freshness_state.py tests/hooks/test_auggie_first.py tests/hooks/test_auggie_flag_clear_mcp_prefix.py tests/hooks/test_freshness_pre_edit_create_case.py tests/hooks/test_freshness_subagent_start_policy.py tests/skills/test_mcp_proxy_names.py tests/skills/test_release_testing_baselines.py tests/unit/test_cli_install.py -v`. Then, alone, `uv run pytest tests/cli/test_verify_sync_hooks.py -v`, appended to the same file.

Acceptance criteria:
- `docs/testing/release/plugin-drift.md` lists 50 paths, sorted, and its sentence says 50; `tests/skills/test_release_testing_baselines.py` passes.
- `git status` shows no changed file under `plugins/`.
- `./artifacts/t5-sync.log` shows `make verify-sync` and `make lint` ending without an error.
- `./artifacts/t5-acceptance.log` shows every named test file passing with no failure and no error, and no existing test file was edited.
- The changed files of the whole plan are exactly: the six scripts named in Task 3, `tests/hooks/test_freshness_state.py` and `docs/testing/release/plugin-drift.md` (plus this package).
