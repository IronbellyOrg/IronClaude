16f7fa363cf70ac054cdf4a81b3eefb66f168fdb
Review one task for spec compliance.

Task brief: 
## Task 6: Write the pull request notes, and check the ledger and the long records

Depends on: Task 5

Write `./artifacts/pr-notes.md` and `./artifacts/raw-records.md`. Source: Section 1, "Risks"; Section 2, "Standing limits for this part".

`./artifacts/pr-notes.md` holds:

- What is not proven: attach with the exact name form is checked only through recorded calls and needs one check by hand against a real tmux session; whether the real-tmux test of Task 1 ran or was skipped on the building machine.
- The stated effects: the text of a `parse_error` reviewer leaves `merged.md` but stays in its own file; old files in a reused folder are not deleted; `merge.py` is not changed; `swarm kill` typed inside the job's own tmux session can end before it writes the final state; `swarm kill` looks only in the terminal multiplexer server it is typed in (this rule was not tried), so when that server uses another socket than the job's, it is run from outside (review finding F2); a new run with fewer successful reviewers than the minimum writes no `merged.md`, so in a reused folder an older `merged.md` stays on disk (review finding F4).
- Every existing test changed, by file and test name, with the reason: `test_kill_tmux_unavailable_exits_usage` (the check it patched is deleted) and the four removed patches of `is_tmux_available` in `tests/swarm/test_kill_cmd.py`.
- The reading of the source's document line numbers (Task 5), and the follow-up list: each passage under `docs/swarm`, or in the script's companion document, that is wrong but outside the listed lines, found with `grep -n -i -E 'nested|readiness|merged\.md' docs/swarm/*.md` and read one by one. One is known at planning time: `docs/swarm/env-readiness.md` lines 134 to 135 quote the error text without its last words "(GLM slots are not used)"; this was wrong before this change and is not edited.
- The index of the failing and passing evidence files of Tasks 1 to 4.

The ledger check: list the test modules this work changed (`git diff --name-only -- tests/swarm`) and, for each, whether it carries the `imm` or `inv` marker (`grep -n -E 'pytestmark|pytest\.mark\.(imm|inv)'`). If a new test id sits in a marked module, add one keep row per id to `tests/ci_support/ledger.yaml` in the form of the existing rows (approver `COORD-IronClaude, 2026-12-26`) and raise the counts in `tests/ci_support/test_selection_check.py`. Run `make ci-check` either way.

`./artifacts/raw-records.md` lists every generated record of this work with more than 1000 lines, with its path and sha256, or says that there is none.

Acceptance criteria:
- [T6.AC1] `./artifacts/pr-notes.md` holds the five parts above, and each changed existing test is named with its reason.
- [T6.AC2] `make ci-check` passes, and `./artifacts/pr-notes.md` states whether any new test id is collected by two lanes and, if so, names the keep rows added.
- [T6.AC3] `./artifacts/raw-records.md` exists, and no file it lists is staged.

Global constraints: 
## Constraints

- Scope is part 06 of the source only (findings C-0470, C-0638, C-0468, C-1152): three separate parts, each with its own tests. One passing part does not stand in for another. No new command option, no new field in any file a run writes.
- Line numbers in this plan were read at commit `14e7011bc`. Line numbers inside Section 1 of `./source.md` are older and are leads only; Section 2 of the source holds the current ones.
- Not changed: `src/superclaude/cli/swarm/merge.py` (it has a written limit on its content and length, enforced by tests); `session_name` in `src/superclaude/cli/swarm/tmux.py` (it names new sessions and appears in messages); the "tmux available" check of launch (`src/superclaude/cli/swarm/commands.py` line 1469) and of attach (line 4280); `list_swarm_sessions`. No old file in an output folder is deleted.
- No model call and no real swarm run. The job-control test that uses a real tmux server starts only `sleep`, uses a private socket folder (the `TMUX_TMPDIR` variable) with the `TMUX` variable removed, ends its own server when done, and is skipped when the tmux program is missing. The readiness tests give the script a made-up key value and never a real one. Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first: each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-part06Source-20261226-084437 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing and the skipped cases. Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares. A skipped tmux test is not proof: when the real-tmux test of Task 1 is skipped, `./artifacts/pr-notes.md` says so.
- Only the test files a task names are run while building. `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect`, `make lint`, the format check, `make sync-dev`, `make verify-sync` and one full test run are the executor's gate before the single commit.
- No existing test is loosened. The one test that pins the old behaviour (`test_kill_tmux_unavailable_exits_usage`, `tests/swarm/test_kill_cmd.py` line 104) is changed in Task 2 and named in `./artifacts/pr-notes.md` with the reason.
- Documents: under `docs/swarm` only the passages Task 5 lists are corrected, each read at its current line number and edited only when this plan's code change makes it wrong. A passage outside that list is never edited; Task 6 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` and raised counts in `tests/ci_support/test_selection_check.py` (the line that holds `len(keep) == 219`), in the same commit. This plan adds tests only to four unmarked modules (Task 6 checks it).
- A generated record of more than 1000 lines is not committed; Task 6 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. One commit and one pull request, whose text says "Refs IronbellyOrg/IronClaude#1765 (part 06)" and uses no closing word; the text also includes from `./artifacts/pr-notes.md` the three limits that Section 2 of the source, "Standing limits for this part", names (review finding F3). No GitHub issue is created.

Start sha: 16f7fa363cf70ac054cdf4a81b3eefb66f168fdb
Diff against the start snapshot: 

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/pr-notes.md (81 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/pr-notes.md):
# Pull request notes: issue 1765, part 06

Part 06 makes three things honest: the job commands (`swarm attach`, `swarm kill` and the session lookup) reach only their own job, the merged report holds only the text of reviewers that succeeded in this run, and the readiness script gives the same verdict on the proxy variables as the command's own check.

## 1. What is not proven
... (middle left out; read the file for all of it) ...
7. `docs/swarm/README.md` line 116 ("All worker outputs merged"), `docs/swarm/user-guide.md` line 74 ("all workers' normalized output") and `docs/swarm/wizard-guide.md` line 107 ("the combined findings from all reviewers") do not say that a reviewer that did not succeed has a heading with no text.
8. The description at the top of `src/superclaude/cli/swarm/tmux.py` (line 24) and of `tests/swarm/test_attach_cmd.py` (lines 8 to 9) are out of date after this change.
9. The plan review notes F7, F8, F9, N1 and N3 were not repaired (they are notes). N1: the plan names the archived first plan folder as the owner of the captured test logs, so the logs are under `.dev/evidence/TASK-WF-part06Source-20261226-084437/`.
10. The repair tool counted 0 fix cycles from the folder chain while the true count is 1; the plan's contract keeps 1.

The other hits of `grep -n -i -E 'nested|readiness|merged\.md' docs/swarm/*.md` were read one by one and need no change: the attach and launch lines still refuse inside tmux, and the remaining lines name the readiness document or `merged.md` without saying whose text it holds.

## 5. Evidence index

Every run was started with the variable `T2ProxyKey` removed from the environment; the capture helper does that outside the recorded command, so the saved summaries do not show it. No run called a model or a real proxy.

| Task | Failing run | Passing run |
|---|---|---|
| 1 | `./artifacts/t1-fail.md` (3 failed, 1 passed) | `./artifacts/t1-pass.md` (122 passed, 2 skipped) |
| 2 | `./artifacts/t2-fail.md` (3 failed) | `./artifacts/t2-pass.md` (80 passed, 2 skipped) |
| 3 | `./artifacts/t3-fail.md` (4 failed); `./artifacts/t3-fail-first-try.md` is an earlier failing run that failed for a wrong reason (a missing import in the test file) and is kept | `./artifacts/t3-pass.md` (601 passed) |
| 4 | `./artifacts/t4-fail.md` (4 failed, 4 passed: blank credentials, missing address, white-space-only slots and the plain-Python fallback pass before the change) | `./artifacts/t4-pass.md` (21 passed) |
| 5 | none (documents) | `./artifacts/t5-pass.md` (39 passed), `./artifacts/t5-pass-after-fix.md` (60 passed, after the review fix) |
| 6 | none | `./artifacts/t6-ci-check.md` (`make ci-check`, exit 0) |

The two skipped tests in Tasks 1 and 2 are declared in `tests/swarm/test_tmux_detached.py` (lines 117 and 130). They cover the paths for a machine without tmux and are skipped here because tmux is installed on the building machine; they run only when tmux is absent.

## 6. CI selection ledger

The four changed test files (`tests/swarm/test_attach_cmd.py`, `tests/swarm/test_kill_cmd.py`, `tests/swarm/test_reduce.py`, `tests/swarm/test_t2_env_contract.py`) carry neither the `imm` nor the `inv` marker, and a collection of the four files with `-m "inv or imm"` selects no test. No new test id is collected by two lanes, so no keep row was added to `tests/ci_support/ledger.yaml` and the counts in `tests/ci_support/test_selection_check.py` are unchanged. `make ci-check` passes (`./artifacts/t6-ci-check.md`).

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/raw-records.md (12 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/raw-records.md):
# Generated records of more than 1000 lines: issue 1765, part 06

Checked on 2026-12-26 over the plan package, the two archived plan packages of this part, the three review folders of this part under `.dev/reflect/` and the captured test logs under `.dev/evidence/TASK-WF-part06Source-20261226-084437/`.

Two records have more than 1000 lines. Both stay out of the commit (the whole `.dev/reflect/` folder of this part is left untracked and unstaged):

| Path | Lines | sha256 |
|---|---|---|
| `.dev/reflect/pre-TASK-WF-part06Source-20261226085723/reviewer-briefs/reviewer-1.md` | 1826 | `9fde144a0bf140b0bc791286d78a0bbc0cbad6426fd6ddc7d50ad00e4796c5c3` |
| `.dev/reflect/pre-TASK-WF-part06Source-20261226085723/reviewer-briefs/reviewer-2.md` | 1472 | `b3e19692ab15755231f759d731c20fde2cabcb62007d4f3f4adfc47a1c2c19d9` |

No file in the plan package or in the two archived packages has more than 1000 lines. The folder `.dev/evidence/` is ignored by git.

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t6-ci-check.md (15 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t6-ci-check.md):
argv: make ci-check
exit code: 0
result: pass
complete: yes
summary: kind=command kept=8 of=8 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t6-ci-check-20261226T100800Z-d60b24b2.log sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75 bytes=396 lines=8 redactions=0
@@ raw 1-8 sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75
Checking the CI test selection...
uv run python scripts/ci_selection.py inventory > /dev/null
warning: exclusion path tests/sprint/test_property_based.py does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
uv run python scripts/ci_selection.py ledger --validate
ledger ok: 242 row(s)
uv run python scripts/ci_selection.py check --phase plan
check plan: ok
elapsed: 0.22 s

Codegraph context
index_state: fresh
checked_at: 2026-12-26T09:46:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/pr-notes.md
deleted file mode 100644
index 015549d1b..000000000
--- a/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/pr-notes.md
+++ /dev/null
@@ -1,81 +0,0 @@
-# Pull request notes: issue 1765, part 06
-
-Part 06 makes three things honest: the job commands (`swarm attach`, `swarm kill` and the session lookup) reach only their own job, the merged report holds only the text of reviewers that succeeded in this run, and the readiness script gives the same verdict on the proxy variables as the command's own check.
-
-## 1. What is not proven
-
-- `swarm attach` with the exact session name is checked only through recorded calls (`tests/swarm/test_attach_cmd.py::test_attach_passes_exact_session_name`). It needs one check by hand against a real tmux session.
-- The real-tmux test of Task 1 (`tests/swarm/test_kill_cmd.py::test_kill_real_tmux_leaves_job_with_longer_id_alone`) ran on the building machine and passed (`./artifacts/t1-pass.md` line 26). On a machine without tmux it is skipped.
-- The rule that `swarm kill` looks only in the tmux server it is typed in was not tried by any run. The help text says "This case has not been tested."
-- The readiness script was run only by the tests, with stand-ins for `uv` and `python3` and a made-up key. It was not run against a real proxy.
-
-## 2. Stated effects
-
-- The text of a reviewer whose result is `parse_error` (or `timeout` or `proxy_error`) leaves `merged.md`; its heading stays with no text. Its own output file is not touched.
-- Old files in a reused output folder are not deleted.
-- `src/superclaude/cli/swarm/merge.py` is not changed.
-- `swarm kill` typed inside the job's own tmux session can be ended together with that session before it writes the final state. The help text and `docs/swarm/command-reference.md` say so.
-- `swarm kill` looks only in the tmux server it is typed in (this rule was not tried). When that server uses another socket than the job's, the command does not find the job: it then reports success (exit 0) and, with `--output`, records the job as killed although it still runs. It is run from outside that server.
-- A new run with fewer successful reviewers than the minimum writes no `merged.md`, so in a reused folder an older `merged.md` stays on disk.
-- The readiness script now fails when the `superclaude` package cannot be imported ("could not be checked"), where it used to say "ready".
-
-## 3. Existing tests changed
-
-All in `tests/swarm/test_kill_cmd.py`. No existing test in another file was changed.
-
-| Test or helper | Change | Reason |
-|---|---|---|
-| `test_kill_tmux_unavailable_exits_usage` | patches `shutil.which` of the tmux module to return nothing, and expects the text "tmux is not installed" | the check it patched (`is_tmux_available` in `kill_cmd`) is deleted, so the refusal now comes from the missing program |
-| `test_kill_present_session_calls_tmux_kill` | patch of `is_tmux_available` removed | `kill_cmd` no longer calls it |
-| `test_kill_missing_session_is_graceful_no_op` | patch of `is_tmux_available` removed | same |
-| helper `_patch_tmux_killed`, used by `test_kill_writes_terminal_state_and_done_sentinel`, `test_kill_creates_state_when_absent`, `test_kill_writes_done_sentinel_when_no_session`, `test_kill_is_idempotent_second_invocation_no_op`, `test_kill_rejects_output_that_is_a_file`, `test_kill_creates_output_dir_when_missing` and `test_kill_done_sentinel_uses_os_replace` | patch of `is_tmux_available` removed from the helper | same |
-| `test_kill_handles_tmux_unavailable_race` | patch of `is_tmux_available` removed; description reworded | same; the description named the deleted check |
-
-New tests: `test_kill_runs_inside_tmux`, `test_kill_help_states_known_limit_and_drops_nested`, `test_kill_and_lookup_pass_exact_session_name` and `test_kill_real_tmux_leaves_job_with_longer_id_alone` in `tests/swarm/test_kill_cmd.py`; `test_attach_passes_exact_session_name` and `test_attach_inside_tmux_exits_usage` in `tests/swarm/test_attach_cmd.py`; `test_merged_file_leaves_out_text_of_worker_that_did_not_succeed` (three cases) and `test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed` in `tests/swarm/test_reduce.py`; `test_readiness_script_matches_read_env` (six cases), `test_readiness_script_fails_when_package_cannot_be_imported` and `test_readiness_script_falls_back_to_plain_python` in `tests/swarm/test_t2_env_contract.py`.
-
-## 4. Document lines and follow-ups
-
-Reading of the line numbers the part text gives (the documents moved since it was written):
-
-- Exit line of `swarm kill`: the part text lists `docs/swarm/command-reference.md` lines 248 to 249; the passage was at lines 251 to 252.
-- `merged.md` row of the artifact table: the part text lists line 267, which is now the `manifest.json` row. The `merged.md` row was at line 270 (now 272) and is the one changed. The `manifest.json` row is not changed.
-- `docs/swarm/env-readiness.md`: the part text lists lines 155 to 156; the sentence ran over lines 154 to 157.
-
-Two decisions and one deviation from the plan's wording:
-
-- Help text of `swarm kill` (coordinator decision, not an owner Ruling; COORD-IronClaude, message msg_7e7274529a72, 2026-12-26 09:44 UTC): the text adds that in the other-socket case the command exits 0 and records the job as killed, and words the plan's "this rule was not tried" as "This case has not been tested."
-- `docs/swarm/env-readiness.md`: the plan asked for "its verdict is the command's own". The task review found that false: `swarm run` also refuses a run that asks for more workers than there are usable models (`src/superclaude/cli/swarm/commands.py` lines 799 to 800), which the script does not check. The sentence now says "its verdict on these variables is the command's own" and one sentence states that limit. The header comment of the script and one test comment were narrowed the same way.
-
-Follow-ups (wrong or incomplete but outside this part; not edited):
-
-1. `swarm kill` records a job that still runs as killed when it is typed inside a tmux server on another socket. This is a behaviour gap, described in the help text and not fixed in this part.
-2. `docs/swarm/command-reference.md` (exit line of `swarm kill`) states the first known limit only; the other-socket limit is in the help text and not in the page.
-3. `docs/swarm/env-readiness.md` lines 134 to 135 quote the error text without its last words "(GLM slots are not used)". This was wrong before this change.
-4. `docs/swarm/env-readiness.md` line 36 (table row 7), lines 66 and 76 to 77, and lines 128 to 130 say that one populated model slot is enough, without saying that GLM slots are not used. Wrong before this change.
-5. The readiness script says "environment ready for swarm run" with one usable model, while a default lens run asks for 3 or 4 workers and is then refused. The script never checked the worker count; the document now says so.
-6. The script's "could not be checked" message says both ways of starting Python failed and names the package as the cause, also when `uv` or a Python program is missing and was never started. Wording only.
-7. `docs/swarm/README.md` line 116 ("All worker outputs merged"), `docs/swarm/user-guide.md` line 74 ("all workers' normalized output") and `docs/swarm/wizard-guide.md` line 107 ("the combined findings from all reviewers") do not say that a reviewer that did not succeed has a heading with no text.
-8. The description at the top of `src/superclaude/cli/swarm/tmux.py` (line 24) and of `tests/swarm/test_attach_cmd.py` (lines 8 to 9) are out of date after this change.
-9. The plan review notes F7, F8, F9, N1 and N3 were not repaired (they are notes). N1: the plan names the archived first plan folder as the owner of the captured test logs, so the logs are under `.dev/evidence/TASK-WF-part06Source-20261226-084437/`.
-10. The repair tool counted 0 fix cycles from the folder chain while the true count is 1; the plan's contract keeps 1.
-
-The other hits of `grep -n -i -E 'nested|readiness|merged\.md' docs/swarm/*.md` were read one by one and need no change: the attach and launch lines still refuse inside tmux, and the remaining lines name the readiness document or `merged.md` without saying whose text it holds.
-
-## 5. Evidence index
-
-Every run was started with the variable `T2ProxyKey` removed from the environment; the capture helper does that outside the recorded command, so the saved summaries do not show it. No run called a model or a real proxy.
-
-| Task | Failing run | Passing run |
-|---|---|---|
-| 1 | `./artifacts/t1-fail.md` (3 failed, 1 passed) | `./artifacts/t1-pass.md` (122 passed, 2 skipped) |
-| 2 | `./artifacts/t2-fail.md` (3 failed) | `./artifacts/t2-pass.md` (80 passed, 2 skipped) |
-| 3 | `./artifacts/t3-fail.md` (4 failed); `./artifacts/t3-fail-first-try.md` is an earlier failing run that failed for a wrong reason (a missing import in the test file) and is kept | `./artifacts/t3-pass.md` (601 passed) |
-| 4 | `./artifacts/t4-fail.md` (4 failed, 4 passed: blank credentials, missing address, white-space-only slots and the plain-Python fallback pass before the change) | `./artifacts/t4-pass.md` (21 passed) |
-| 5 | none (documents) | `./artifacts/t5-pass.md` (39 passed), `./artifacts/t5-pass-after-fix.md` (60 passed, after the review fix) |
-| 6 | none | `./artifacts/t6-ci-check.md` (`make ci-check`, exit 0) |
-
-The two skips in Tasks 1 and 2 are declared in `tests/swarm/test_tmux_detached.py` (lines 117 and 130) and fire only when tmux is absent or patched away.
-
-## 6. CI selection ledger
-
-The four changed test files (`tests/swarm/test_attach_cmd.py`, `tests/swarm/test_kill_cmd.py`, `tests/swarm/test_reduce.py`, `tests/swarm/test_t2_env_contract.py`) carry neither the `imm` nor the `inv` marker, and a collection of the four files with `-m "inv or imm"` selects no test. No new test id is collected by two lanes, so no keep row was added to `tests/ci_support/ledger.yaml` and the counts in `tests/ci_support/test_selection_check.py` are unchanged. `make ci-check` passes (`./artifacts/t6-ci-check.md`).
diff --git a/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/raw-records.md b/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/raw-records.md
deleted file mode 100644
index 9129b54a0..000000000
--- a/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/raw-records.md
+++ /dev/null
@@ -1,12 +0,0 @@
-# Generated records of more than 1000 lines: issue 1765, part 06
-
-Checked on 2026-12-26 over the plan package, the two archived plan packages of this part, the three review folders of this part under `.dev/reflect/` and the captured test logs under `.dev/evidence/TASK-WF-part06Source-20261226-084437/`.
-
-Two records have more than 1000 lines. Both stay out of the commit (the whole `.dev/reflect/` folder of this part is left untracked and unstaged):
-
-| Path | Lines | sha256 |
-|---|---|---|
-| `.dev/reflect/pre-TASK-WF-part06Source-20261226085723/reviewer-briefs/reviewer-1.md` | 1826 | `9fde144a0bf140b0bc791286d78a0bbc0cbad6426fd6ddc7d50ad00e4796c5c3` |
-| `.dev/reflect/pre-TASK-WF-part06Source-20261226085723/reviewer-briefs/reviewer-2.md` | 1472 | `b3e19692ab15755231f759d731c20fde2cabcb62007d4f3f4adfc47a1c2c19d9` |
-
-No file in the plan package or in the two archived packages has more than 1000 lines. The folder `.dev/evidence/` is ignored by git.
diff --git a/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t6-ci-check.md b/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t6-ci-check.md
deleted file mode 100644
index 8f2a53e6b..000000000
--- a/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t6-ci-check.md
+++ /dev/null
@@ -1,15 +0,0 @@
-argv: make ci-check
-exit code: 0
-result: pass
-complete: yes
-summary: kind=command kept=8 of=8 truncated=no
-raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t6-ci-check-20261226T100800Z-d60b24b2.log sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75 bytes=396 lines=8 redactions=0
-@@ raw 1-8 sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75
-Checking the CI test selection...
-uv run python scripts/ci_selection.py inventory > /dev/null
-warning: exclusion path tests/sprint/test_property_based.py does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
-uv run python scripts/ci_selection.py ledger --validate
-ledger ok: 242 row(s)
-uv run python scripts/ci_selection.py check --phase plan
-check plan: ok
-elapsed: 0.22 s

Earlier blocking findings of this start (empty on the first review): 
(In these lines paths are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1765, as the first reviewer wrote them.)
F1.1 sev=blocking trigger=B2 ac=T6.AC1 at=.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/pr-notes.md:77 anchor=tests/swarm/test_tmux_detached.py:117 chk=n,y,n,n family=inverted-skip-condition fix=Say the two skipped tests cover the tmux-missing paths and are skipped because tmux is installed on this machine; they run only when tmux is absent. first=A1 origin=new: The notes say the two skips "fire only when tmux is absent or patched away", which is backwards. Both skip conditions are `TMUX_PRESENT` (`tests/swarm/test_tmux_detached.py:117` and `:130-132`), so they skip when tmux is installed, as happened in `t1-pass.md:131-132`, where the real-tmux test also passed.

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the fix (locations to re-check, not evidence that a criterion is met):
family inverted-skip-condition: artifacts/pr-notes.md lines 8, 70, 71 and 77


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
