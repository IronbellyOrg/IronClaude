---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan05FreshnessS-20261225-145708
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# The freshness hooks report correct facts and keep their state safe (sub-issue 1820 of issue 1775)

Source: ./source.md
Goal: The per-turn context note of the freshness hooks (hooks that remind the model to read files again and that check that an edit follows a read) states true facts, and a hostile session id or two hooks writing at once cannot damage the hooks' state files.

## Constraints

- No change may make a guard refuse less. If one seems needed, stop and ask the coordinator.
- "Unsafe id" in this plan: a session id that is empty or holds any character outside `[A-Za-z0-9._-]`. "The four unsafe test ids" are `a/b`, `../../x`, `a b` (with a space) and the empty id. A missing id is not unsafe; it stays `unknown`, as today.
- One class of verdict changes, and it is stated openly: after this plan a Read is never recorded for an unsafe id, so a later Edit of an existing file with that id is refused. Today such an Edit is allowed whenever the recorder could store the read: for `../../x`, for ids with a space or a colon (`a b`, `a:b`), for the empty id, and, on a host without `flock` (the system tool that locks a file), also for `a/b`. Every such change is more refusal.
- An unsafe id gets no shared safe name for reads. For an id such as `a/b`, on a host with `flock`, today's recorder writes nothing and the later edit is refused; recording such a read under a shared name would allow the edit, which is a guard refusing less.
- Change only the files a task names. A further file needs the coordinator's yes first, and it is written into the sub-issue text under "Extra files" before it is changed; stop and ask, naming the file.
- No plugin file changes. The plugin copies of `freshness-subagent-stop.sh` and `auggie-flag-clear.sh` stay as they are and are recorded as differing (Task 5).
- `src/superclaude/hooks/scripts/freshness-subagent-start.sh` and `src/superclaude/hooks/hooks.json` are not changed.
- Never edit, disable, move or reinstall an installed hook, and never change a real settings file. Never run `superclaude install` on this machine.
- Tests start hook scripts only with a temporary home folder and made-up input.
- No test is deleted, loosened or skipped. All new tests are written in Task 1, before any script changes, and their failing run is saved there. Tasks 2 to 5 add no new test expectation; if a Task 1 test turns out to be wrong, stop and ask.
- Every hook stays fail-open as today: it exits 0 on its own errors, and `freshness-pre-edit.sh` exits only 0 or 2.
- On a host without `flock` the trim and the writer behave as today.
- What the lock promises: a trim never removes a line written under the lock. It does not promise that no record is ever lost; a lost line only causes one more refusal and one more Read.
- Written limits, to be repeated in the pull request text: the `litellm` entry in the settings proves that the gateway is registered, not that code search works; a registration in a project file is not read.
- While building, run only the test files a task names. `tests/cli/test_verify_sync_hooks.py` rewrites real repository files while it runs: run it alone, never in parallel with another test run.
- After Task 5 and before the commit the worker runs the full suite once with `make test` and saves the output to `./artifacts/full-run.log`. Failures in `tests/unit/test_ccsession_tag.py` and `tests/unit/test_ccsession_tiers.py` are rerun alone with the session's own environment variables unset before they count.
- The worker never merges and never rebases. If the branch is behind `origin/integration`, the worker asks the coordinator after the commit and before the push; after the coordinator's update the worker runs `make sync-dev`, `make verify-sync` and `make test` again, saved to `./artifacts/full-run-after-update.log`. A failed repeated run means no push.
- Handoff to the pull request: the text holds one outcome each for findings C-0698, C-0752, C-0751, C-0869 and C-0750; the tests run with before and after results (from `./artifacts/t1-red.log` and `./artifacts/t5-acceptance.log`); every verdict that changed (the class in the third constraint, with the examples `../../x`, `a b`, `a:b`, the empty id, and `a/b` on a host without `flock`); the written limits; one follow-up for the coordinator (`docs/testing/release/G15-freshness-hooks.md` line 195 holds the old one-tool warning text and line 285 skips its live step unless `auggie` is registered; that file is outside this plan and is not edited); and the two "Refs" lines for sub-issue 1820 and issue 1775. A governed worker writes this text to a file and passes the file.
- `.dev/tasks/` is staged with `git add .dev/tasks`. Nothing under the project settings folder is staged.

## Phase 1: Tests first, seen failing

## Task 1: Write the new test file for the freshness hooks and save one failing run

File: a new `tests/hooks/test_freshness_state.py`. No script is changed in this task.

The tests run the six scripts under `src/superclaude/hooks/scripts/` (`freshness-user-prompt.sh`, `freshness-session-start.sh`, `freshness-pre-edit.sh`, `freshness-post-read.sh`, `freshness-subagent-stop.sh`, `auggie-flag-clear.sh`) with `bash`, a temporary `HOME` and made-up hook input on standard input, in the way `tests/hooks/test_freshness_pre_edit_create_case.py:24-35` already does. Every case uses its own fresh temporary home and runs with `AUGGIE_FIRST_DISABLE` and `AUGGIE_FIRST_THRESHOLD` removed from the environment (review 2, M5). Where a test must control the order of two processes, it puts small stand-in programs first on a test-only program search path; a stand-in waits on a named pipe and then runs the real program with the same arguments. No test proves an order with a sleep.

Write these tests of new behaviour:

- Server test (source: "The server test accepts `auggie` or `litellm`"). With a temporary `.claude.json` whose `mcpServers` holds only `litellm`, the project folder listed in the temporary `auggie-projects.txt`, and a pending file for the session, `freshness-user-prompt.sh` prints the line `auggie_first_required=1`. With the same settings and input `source: resume`, `freshness-session-start.sh` creates `state/auggie-first-pending/<session id>.txt`. With neither `auggie` nor `litellm` registered, no reminder line appears and no pending file is created.
- Warning text, two cases. In both, `litellm` is registered, the project is not listed and a pending file for the session exists (that is what makes the warning appear). Long-path case: the home and project paths together are longer than 60 characters; the warning holds both `mcp__litellm__augment_code-augment_code_search` and `mcp__auggie__codebase-retrieval` and the words "dismiss state". Short-path case: a temporary home made directly under `/tmp` with a short name and a made-up project path of a few characters, so that home plus project are 30 characters or fewer; the warning holds both names and the words "re-arm warning".
- Count. In a temporary git repository with an untracked file named `a M b`, an added file named `x M y` and nothing modified, the context note of `freshness-user-prompt.sh` holds `dirty=0M/1U`. A second case, in its own temporary repository without those two files and with one really modified file, reports `1M` (review 2, M1).
- Memory index. For a memory file that starts with a header block (a `---` line, fields, a `---` line), the `memory_index=` value of `freshness-session-start.sh` never holds `---`. With a `description:` field it shows that value; with a description that spans lines it shows the first text line; with a header that has no description it shows the first non-blank line after the header. A memory file with no header shows its first line as today.
- Unsafe ids, read then edit. For each of the four unsafe test ids: a `freshness-post-read.sh` run for an existing file followed by a `freshness-pre-edit.sh` Edit of that file with the same id exits 2.
- Unsafe ids, marker files, one case per script for the id `../../x`. The marker is a file `x.txt` in the temporary `.claude` folder (the place the counter path `state/<folder>/../../x.txt` reaches) with known bytes, and its neighbour `x.txt.lock`. After a run of the script with that id the marker has the same bytes, and inside the temporary home no new file has appeared outside the state folder and the `logs` folder. Set-up per script: `freshness-user-prompt.sh`, `freshness-pre-edit.sh` (an Edit of an existing file), `freshness-post-read.sh` (a Read of an existing file) and `freshness-subagent-stop.sh` need none; the `auggie-flag-clear.sh` case first creates the folder `state/auggie-first-pending` and uses a tool name its case body accepts; the `freshness-session-start.sh` case uses `source: resume` with `auggie` registered.
- Unsafe ids, counters and reminders. For the ids `a/b` and `a b`, after a run of each of the six scripts no file or folder whose name comes from the id exists under the state folder, and the counters the script keeps are in the files named `unknown.txt`. With an unsafe id neither reminder block writes a pending file or prints a reminder line, also when a server is registered and the project is listed. The prompt script's reminder case first places a pending file named from the id (`a b.txt`), with `auggie` registered and the project listed: today the line `auggie_first_required=1` appears, after the repair it does not, and the check for files named from the id counts only files the script creates (review 2, M3).
- Lock, overlap. With more than 5000 lines in `reads.jsonl`, among them a line of a first session with a current time stamp, written before the trim, and a second session: the trim (`freshness-session-start.sh`, `source: startup`) is held by a stand-in for `mv` at the point after it has read `reads.jsonl` and before it replaces it; a `freshness-post-read.sh` append for the second session starts; the trim is released when the recorder has either reached its wait for `reads.jsonl.lock` (seen through a stand-in for `flock`) or exited, whichever comes first; the test knows the trim has ended when the standard output of the start script closes. Afterwards the appended line and the first session's line are both in `reads.jsonl`.
- Lock, timeout. Data for the trim part (review 2, M2): more than 5000 lines in `reads.jsonl`, with at least one recent record the trim keeps and at least one line the trim drops (an expired record, or a cut-off record that is not valid JSON; not a bare number or string). While the test holds `reads.jsonl.lock`, the trim does not rewrite `reads.jsonl` (same bytes) and leaves no file matching `reads.jsonl.*` other than `reads.jsonl.lock`; the test waits for the trim's end as above, with its own limit of 15 seconds, 10 above the trim's 5-second wait; in the first run this case fails on changed bytes, not on that limit (review 2, M2). While the test holds the lock for longer than half a second, the writer still appends its line; the test records how long the writer's whole run took.
- No `flock`. With a test-only program search path that holds the needed programs but no `flock`, the trim still shortens the file and the writer still appends.

Write these tests that must pass before and after (source: "for `a.b`, a normal id and a missing id, the verdicts are the same as before"). The `1M` count case, the memory file with no header and neither server registered, described above, belong to this group and are not tests of new behaviour (review 2, M1):

- For the ids `a.b` and a normal id, a recorded read followed by an Edit exits 0 and an Edit with no read exits 2. For input with no session id the counters use `unknown.txt`, a read followed by an Edit exits 0, and no reminder appears.
- Guard of the raw id in the edit check: after a recorder run for an existing file with no session id (the record is stored under `unknown`), an Edit of that file with each of the four unsafe test ids exits 2.
- Guard of the recorder's early exit: after a recorder run for an existing file with each of the four unsafe test ids, an Edit of that file with no session id exits 2, and `reads.jsonl` holds no record whose `session_id` is `unknown`.

Then run `uv run pytest tests/hooks/test_freshness_state.py -v` once, before any script change, and save the complete output as `./artifacts/t1-red.log`. Write `./artifacts/t1-red.md`: one line per failing test with its cause in today's script (file and line), and the list of tests that pass today with the reason each is expected to.

Acceptance criteria:
- `tests/hooks/test_freshness_state.py` exists and holds a test for every bullet above; `uv run ruff check tests/hooks/test_freshness_state.py` passes.
- `./artifacts/t1-red.log` shows failing tests for: the `litellm`-only reminder line and pending file; both warning cases; the `0M` count; the memory index header; the read-then-edit refusal for `../../x`, `a b` and the empty id; the marker case of each of the six scripts; the counters for `a b`; the overlap; the timeout without rewrite or leftover file.
- `./artifacts/t1-red.md` names a cause for every failing test, and every test of the "must pass before and after" group passes in the log. Each test of new behaviour is seen to fail before the fix, except these, which may pass today: the read-then-edit case for `a/b`, the counter case for `a/b`, the half-second writer case, the no-`flock` case, the flag-clearing script's part of the counter and reminder case, that case's reminder part of the prompt script for `a/b` (review 2, M3), and its reminder part of the start script for `a/b` and the empty id. The stop rule applies per case named in the line above, not per test function (each id of the read-then-edit refusal and each script of the marker case is a case of its own): a named case that passes today is a reason to stop and ask (review 2, M1).
- The diff of this task holds only the new test file; no file under `src/` or `plugins/` is changed.
- Each test uses a temporary `HOME`; none reads or writes the real home folder, and none proves an order with a sleep.

## Phase 2: True facts in the context note

## Task 2: Make the reminder accept either server, fix the count and show the memory description

Depends on: Task 1

Files: `src/superclaude/hooks/scripts/freshness-user-prompt.sh`, `src/superclaude/hooks/scripts/freshness-session-start.sh`.

- Server test. At `freshness-user-prompt.sh:156` and `freshness-session-start.sh:135` the `jq` test `has("auggie")` becomes true when `mcpServers` has `auggie` or `litellm`.
- Warning text. Both texts of the "project not indexed" warning name both search tools, `mcp__litellm__augment_code-augment_code_search` and `mcp__auggie__codebase-retrieval`: the long text at `freshness-user-prompt.sh:182` and the short text at line 184. The short text keeps the dismiss file path and the words "dismiss state"; the long text keeps the words "re-arm warning". The 300-character limit (line 12) keeps its value and its one use at line 183: it decides only which of the two texts is shown and is not applied to the short text.
- Count. The pattern at `freshness-user-prompt.sh:71` (`'^.M| M|^M '`) becomes `'^(.M|M.) '`.
- Memory index. At `freshness-session-start.sh:65-67`, in place of the first line of each memory file: when the file starts with a header block (a first line `---` and a later line `---` that closes it), show the value of its `description:` field (for a description that spans lines, its first text line); when the header has no description, show the first non-blank line after the header that is not `---`, or nothing when there is none; when the first line is `---` and no later `---` line closes the header, show the first non-blank line after the first line; when the file has no header, show its first line as today. The value shown is never `---`. The limits of 8 files and 80 characters stay.

Acceptance criteria:
- `uv run pytest tests/hooks/test_freshness_state.py -v` passes the server, warning, count and memory index tests of Task 1; output saved as `./artifacts/t2-tests.log`.
- With neither server registered, no reminder line appears and no pending file is created (the Task 1 test for it passes).
- `tests/skills/test_mcp_proxy_names.py` passes.
- No line outside the locations named above is changed in the two scripts (shown by the diff).
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:49

## Phase 3: State files that hostile or concurrent input cannot damage

## Task 3: Keep an unsafe session id away from every state file name

Depends on: Task 2

Files: `src/superclaude/hooks/scripts/freshness-user-prompt.sh`, `src/superclaude/hooks/scripts/freshness-session-start.sh`, `src/superclaude/hooks/scripts/freshness-pre-edit.sh`, `src/superclaude/hooks/scripts/freshness-post-read.sh`, `src/superclaude/hooks/scripts/freshness-subagent-stop.sh`, `src/superclaude/hooks/scripts/auggie-flag-clear.sh`.

The unsafe test is the pattern of `src/superclaude/hooks/scripts/freshness-subagent-start.sh:16-18` (`""|*[!A-Za-z0-9._-]*`). That model overwrites the id variable with `unknown`; this is right in four of the six scripts and wrong in `freshness-pre-edit.sh` and `freshness-post-read.sh`, which are described separately below. A missing id stays `unknown`, as today. For an unsafe id:

- Counters use the file name `unknown`: the turn counter, the last prompt time and the background agent count in `freshness-user-prompt.sh` (lines 30, 48, 62); the three seeded counters and the last prompt time read in `freshness-session-start.sh` (lines 19-22, 77); the background agent count in `freshness-subagent-stop.sh` (line 11).
- The reminder blocks are skipped: `freshness-user-prompt.sh:134-192` and `freshness-session-start.sh:132-142`.
- `auggie-flag-clear.sh` exits 0 before line 24.
- The read recorder `freshness-post-read.sh` exits 0 before any write (before the counter file at line 31 and before the append at line 53). It never stores an unsafe id's read under `unknown` or any other name.
- The edit check `freshness-pre-edit.sh` keeps the raw id for its lookup (lines 64-71) and for its log row; only the name of its tool-call counter file (line 39) uses `unknown`. An unsafe id therefore never matches a read stored under `unknown`.

Acceptance criteria:
- `uv run pytest tests/hooks/test_freshness_state.py -v` passes every unsafe-id test of Task 1 and the whole "must pass before and after" group; output saved as `./artifacts/t3-tests.log`.
- For each of the four unsafe test ids, a read followed by an Edit of an existing file exits 2, also when a read of that file is recorded under `unknown`; and after a recorder run with each of those ids an Edit with no session id exits 2 and `reads.jsonl` holds no record under `unknown`.
- The marker case of each of the six scripts passes: the marker keeps its bytes and, inside the temporary home, no new file appears outside the state folder and the `logs` folder.
- For `a.b`, a normal id and a missing id the verdicts are the same as in `./artifacts/t1-red.log`.
- `tests/hooks/test_auggie_first.py`, `tests/hooks/test_auggie_flag_clear_mcp_prefix.py`, `tests/hooks/test_freshness_pre_edit_create_case.py` and `tests/hooks/test_freshness_subagent_start_policy.py` pass with no edit to them.
- The case body of `auggie-flag-clear.sh` (the tool name prefixes at line 23) is unchanged.
- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:90

## Task 4: Put the trim and the writer of reads.jsonl under one shared lock

Depends on: Task 3

Files: `src/superclaude/hooks/scripts/freshness-session-start.sh` (the trim, lines 31-54), `src/superclaude/hooks/scripts/freshness-post-read.sh` (the writer, lines 31-54).

- The trim takes `reads.jsonl.lock` before it creates its temporary file (today the file is made at line 38 and the lock is taken at lines 40-43). When it cannot get the lock it never rewrites `reads.jsonl`. It leaves no temporary file behind on any path. It still replaces the file with `mv`.
- The writer releases its per-session counter lock, then waits at most half a second for `reads.jsonl.lock`, then appends its line in any case.
- On a host without `flock` both behave as today.
- Known limit, stated here and not repaired: a line the writer appends after its half-second wait ran out, while a trim still holds the lock, can be removed by that trim. The overlap test passes because the released trim finishes within the writer's wait.

Acceptance criteria:
- `uv run pytest tests/hooks/test_freshness_state.py -v` passes in full, including the overlap, timeout and no-`flock` tests; output saved as `./artifacts/t4-tests.log`.
- In the overlap test the line appended during the trim is in `reads.jsonl` afterwards.
- With the lock held by the test, the trim leaves `reads.jsonl` byte-identical and no file matching `reads.jsonl.*` other than `reads.jsonl.lock` exists afterwards.
- With the lock held for longer than half a second, the writer still appends. The time its whole run took in the timeout test is written to `./artifacts/t4-timing.md`; the recorder is registered with a limit of one second (`src/superclaude/hooks/hooks.json:173-174`), so a measured time of one second or more is a reason to stop and ask.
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
- `./artifacts/t5-sync.log` shows `make sync-dev`, `make verify-sync` and `make lint` ending without an error.
- `./artifacts/t5-acceptance.log` shows every named test file passing with no failure and no error, and no existing test file was edited.
- The changed files of the whole plan are exactly: the six scripts named in Task 3, `tests/hooks/test_freshness_state.py` and `docs/testing/release/plugin-drift.md` (plus this package).
