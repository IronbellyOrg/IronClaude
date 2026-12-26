---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-plan02NameCleanu-20261225-131042
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Session name cleanup: safe with linked folders, reports the deleted size, and the hook exports the session id

Source: ./source.md
Goal: `--prune` in `src/superclaude/skills/ccsession-tag/session_keep.py` removes nothing while a linked project folder is present and says which folder, prints after an apply the size of what it deleted, and `src/superclaude/skills/ccsession-tag/hooks/session-start.sh` writes the session id as a quoted `export` line, each proven by a test that fails on the code as it is today.

## Constraints

- Change only these files: `src/superclaude/skills/ccsession-tag/session_keep.py`, `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`, `src/superclaude/skills/ccsession-tag/README.md`, `tests/unit/test_session_keep.py` and (R1:F1) line 1569 of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. `tests/unit/test_install_ccsession.py` is shared with other work and is not touched.
- Out of scope: following linked folders; detecting a real folder that is empty because its disk is not mounted; the `classify` command and the `lists` function of the same file, which also skip linked lists.
- Every test uses a temporary home folder (under pytest's `tmp_path`) and made-up data. No test and no hand check runs the cleanup, the launcher or the hook against the real home folder or the real saved session names.
- The hook tests give the hook, and the shell that reads its output file, a fixed environment of `PATH`, `HOME` (the temporary home) and `CLAUDE_ENV_FILE` (a temporary file) only, never the inherited one.
- Nothing is installed on this machine: no `superclaude install`, and nothing under `~/.claude/` is edited. `make sync-dev` (copy into the project's `.claude/` folder) is allowed; files under `.claude/` are never staged.
- Links are never followed. For every folder tree in the tests, the set of files deleted after the change is the same as before or smaller: no existing test in `tests/unit/test_session_keep.py` is changed or removed.
- The words "could not be read" stay in the incomplete-inventory message. The word "freed" is not used for the size.
- While building, run only `tests/unit/test_session_keep.py`, plus the `prune` tests of `tests/unit/test_ccsession_tag.py` where a task says so. The full test run happens once, before the commit, and is not part of this plan's tasks.
- The plan package under `.dev/tasks` is staged with the change.

## Phase 1: Tests that show the three faults

## Task 1: Add the failing tests

In `tests/unit/test_session_keep.py`, using the existing helpers `sid`, `snapshot`, `save`, `mark`, `make`, `orca_dir`, `run`, the fixture `projects` and the constants `REPO`, `NOW`, `DAY`, add these tests. `projects` is the temporary `<home>/.claude/projects` folder; `keep` is the module under test.

- `test_a_conversation_in_a_linked_project_folder_keeps_its_name`: a real folder outside `projects` (under `tmp_path`) holds `<session>.jsonl`; `projects/<some name>` is a link to it; one recent human session made with `make` keeps the store non-empty; a name file saved with `save` for the linked session is aged 10 days with `os.utime`. `run(projects)` gives `scan_incomplete` true and `stale_names == []`; the text `keep.print_prune(result, apply=False)` prints contains "could not be read" and the link's name. After `run(projects, apply=True)` the name file exists and the linked conversation file is byte-identical.
- `test_a_folder_linked_after_the_plan_stops_the_delete`: one old agent session made with `make` (a candidate) and one aged name with no conversation (a stale name), plus one recent human session. Take the plan with `run(projects)` and assert one candidate and one stale name. Then add a link in `projects` to an empty folder under `tmp_path`. Then `keep.apply_plan(result, projects, projects.parent.parent, orca_dir(projects))`. The candidate's transcript and name file and the stale name file all still exist, and `result.deleted == 0` and `result.removed_stale == 0`.
- `test_a_dangling_project_link_makes_the_inventory_incomplete`: a link in `projects` whose target does not exist. `keep.transcripts(projects).complete` is false, `keep.copies_of(projects, sid(1)).complete` is false and `keep.has_conversation(projects, sid(1))` is true.
- `test_the_size_after_apply_counts_only_deleted_sessions`: two old agent sessions made with `make` in two different folders; the transcript of the second is rewritten larger and its modification time set back with `os.utime`, so the two candidates have different sizes. Take the plan with `run(projects)`. Hold the second one back by setting its transcript's modification time to `NOW`, then call `keep.apply_plan`. `result.deleted == 1` and `result.deleted_size` equals the first candidate's `size`; the text of `keep.print_prune(result, apply=True)` and of `keep.print_done(result)` contains `keep.human_size(<first candidate's size>)` and does not contain `keep.human_size(result.total_size)`. Second part, a fresh plan in which every candidate is held back the same way: `result.deleted_size == 0` and both texts contain "Deleted 0 agent sessions (0 B)".
- `test_the_hook_exports_the_session_id`: run `bash src/superclaude/skills/ccsession-tag/hooks/session-start.sh` (path built from the test file's location) with standard input `{"session_id": "<sid(7)>"}`, working folder `tmp_path`, and the environment `PATH`, `HOME=<tmp_path>/home`, `CLAUDE_ENV_FILE=<tmp_path>/env` only, with a 30 second timeout. Then run `bash -c '. "$CLAUDE_ENV_FILE"; python3 -c "import os; print(os.environ.get(\"CLAUDE_SESSION_ID\", \"\"))"'` with the same environment. Its output is the session id.
- `test_the_hook_quotes_the_session_id`: the same two steps with the session id `x$(touch MARK)`. The child program prints that text unchanged, and `list(tmp_path.rglob("MARK")) == []`.
- The existing test `test_lists_finds_every_topics_folder_and_skips_hidden_and_linked` (line 136) is left as it is. Add `test_a_hidden_project_link_changes_nothing` as a guard: a link named `.hidden-link` in `projects` leaves `keep.transcripts(projects).complete` true and `keep.has_conversation(projects, sid(1))` false.

Run the file once on the unfixed code and save the output to `./artifacts/t1-failing-run.log`.

Acceptance criteria:
- `uv run pytest tests/unit/test_session_keep.py -q` on the unfixed code fails exactly the six tests named in the first six bullets and passes `test_a_hidden_project_link_changes_nothing` and every test that existed before.
- `./artifacts/t1-failing-run.log` holds that run. Each failure shown is the finding's own: for the three linked-folder tests an assertion on `scan_incomplete`, `complete`, `has_conversation`, a stale name or a deleted file; for the size test a missing `deleted_size` or a wrong size; for the two hook tests an empty id or a `MARK` file. A failure caused by a broken fixture, an import error or a timeout does not count. If a test named above does not fail on the unfixed code, the log says so plainly and the test is listed as a guard, not as proof.
- No file named `MARK` is left outside pytest's temporary folders (check: none in the repository root or in `tests/`).
- The two hook tests pass an explicit environment dictionary and never copy `os.environ`.

## Phase 2: The cleanup fixes

## Task 2: Treat a linked project folder as an unread folder, and say so

Depends on: Task 1

In `src/superclaude/skills/ccsession-tag/session_keep.py`:

- `transcripts` (line 404): a non-hidden entry of the projects folder that is a link sets `found.complete = False`, records the entry's name, and is skipped as before. The hidden check stays first, so a hidden link changes nothing. A non-folder entry that is not a link is skipped as before.
- `copies_of` (line 441): a non-hidden linked entry sets `found.complete = False` and is skipped. Its one caller, `prune_one` (line 766), then keeps the session through its existing `not now_copies.complete` branch.
- `has_conversation` (line 466): a non-hidden linked entry returns true. Its three call sites in `apply_plan` (lines 860, 884, 903) then keep the stale name, marker or tab record.
- Links are not followed in any of the three.
- Give `Transcripts` (line 397) a per-instance list of the linked folder names, and `Pruned` (line 524) a field `linked_folders` that `plan` fills from the inventory next to line 631, where `scan_incomplete` is set.
- `print_prune` (lines 1002-1006): the message becomes "Some saved conversations could not be read (an unreadable or linked project folder), so nothing was called old or gone: no session, name, marker or tab record is removed." When `linked_folders` is not empty, one more line follows that names them, for example "Linked project folders: <name>, <name>".

In `src/superclaude/skills/ccsession-tag/README.md`, add one sentence to the `--prune` bullet (lines 320-326): while the projects folder holds a linked project folder, `--prune` removes nothing and names the folder, because a conversation behind the link cannot be told from one that is gone.

Acceptance criteria:
- `uv run pytest tests/unit/test_session_keep.py -q` passes the three linked-folder tests of Task 1 and `test_a_hidden_project_link_changes_nothing`; the only failures left are the size test and the two hook tests. Save the run to `./artifacts/t2-test.log`.
- The two existing tests that check "could not be read" (lines 1019 and 1066 of the test file before Task 1) pass unchanged.
- The `--prune` bullet of the README holds the new sentence, and nothing else in the README changed.
- Start state: none, launch path unchanged: src/superclaude/skills/ccsession-tag/session_keep.py:1188

## Task 3: Print the size of what was deleted

Depends on: Task 2

In `src/superclaude/skills/ccsession-tag/session_keep.py`:

- Add the field `deleted_size: int = 0` to `Pruned` (line 524), next to `deleted`.
- In `apply_plan`, raise it by the candidate's `size` beside `result.deleted += 1` (line 853).
- `print_prune` (line 997) prints `human_size(result.deleted_size)` when `apply` is true and keeps `human_size(result.total_size)` for the preview.
- `print_done` (line 1215) prints `human_size(result.deleted_size)`.
- `confirm_delete` (line 1077) is not changed: the question before deletion keeps the planned total.

Acceptance criteria:
- `uv run pytest tests/unit/test_session_keep.py -q` passes `test_the_size_after_apply_counts_only_deleted_sessions`; the only failures left are the two hook tests. Save the run to `./artifacts/t3-test.log`.
- The existing tests that check "Deleted 2 agent sessions" and "Deleted 0 agent sessions" in `tests/unit/test_session_keep.py` pass unchanged.
- The `prune` tests of `tests/unit/test_ccsession_tag.py` (`-k prune`), run with every environment variable whose name starts with `CCSESSION`, `ANTHROPIC` or `CLAUDE` unset, pass; the result is in `./artifacts/t3-test.log`.
- The word "freed" does not appear in the changed lines.
- Start state: none, launch path unchanged: src/superclaude/skills/ccsession-tag/session_keep.py:1188

## Phase 3: The hook

## Task 4: Write the session id as a quoted export line

Depends on: Task 1

In `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`, replace line 30 so the line appended to `$CLAUDE_ENV_FILE` is `export CLAUDE_SESSION_ID=<value>`, with the value written by `printf` with `%q`, for example `printf 'export CLAUDE_SESSION_ID=%q\n' "$SESSION_ID" >> "$CLAUDE_ENV_FILE" 2>/dev/null || true`. A file that cannot be written still does not fail the hook. Update the header comment at lines 6-7 if its wording no longer fits. Nothing else in the hook changes, and the installed copy under the home folder is not touched. (R1:F1) In line 1569 of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`, change `CLAUDE_SESSION_ID=<id>` to `export CLAUDE_SESSION_ID=<quoted id>`.

Acceptance criteria:
- `uv run pytest tests/unit/test_session_keep.py -q` passes every test, including `test_the_hook_exports_the_session_id` and `test_the_hook_quotes_the_session_id`. Save the run to `./artifacts/t4-test.log`.
- `bash -n src/superclaude/skills/ccsession-tag/hooks/session-start.sh` exits 0.
- `make lint` passes, then `make sync-dev` and `make verify-sync` pass; the three results are in `./artifacts/t4-test.log`.
- No file named `MARK` exists in the repository root or in `tests/`.
- Start state: SessionStart hook, fresh, no session id in the environment; id: session id from the `session_id` key of the JSON on standard input (src/superclaude/skills/ccsession-tag/hooks/session-start.sh:20); lookups: 0; expected: the env file holds one line `export CLAUDE_SESSION_ID=<quoted id>` and a shell that reads the file passes the id to a child program; evidence: ./artifacts/t4-test.log
