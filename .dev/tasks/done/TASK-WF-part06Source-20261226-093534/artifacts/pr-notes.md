# Pull request notes: issue 1765, part 06

Part 06 makes three things honest: the job commands (`swarm attach`, `swarm kill` and the session lookup) reach only their own job, the merged report holds only the text of reviewers that succeeded in this run, and the readiness script gives the same verdict on the proxy variables as the command's own check.

## 1. What is not proven

- `swarm attach` with the exact session name is checked only through recorded calls (`tests/swarm/test_attach_cmd.py::test_attach_passes_exact_session_name`). It needs one check by hand against a real tmux session.
- The real-tmux test of Task 1 (`tests/swarm/test_kill_cmd.py::test_kill_real_tmux_leaves_job_with_longer_id_alone`) ran on the building machine and passed (`./artifacts/t1-pass.md` line 26). On a machine without tmux it is skipped.
- The rule that `swarm kill` looks only in the tmux server it is typed in was not tried by any run. The help text says "This case has not been tested."
- The readiness script was run only by the tests, with stand-ins for `uv` and `python3` and a made-up key. It was not run against a real proxy.

## 2. Stated effects

- The text of a reviewer whose result is `parse_error` (or `timeout` or `proxy_error`) leaves `merged.md`; its heading stays with no text. Its own output file is not touched.
- Old files in a reused output folder are not deleted.
- `src/superclaude/cli/swarm/merge.py` is not changed.
- `swarm kill` typed inside the job's own tmux session can be ended together with that session before it writes the final state. The help text and `docs/swarm/command-reference.md` say so.
- `swarm kill` looks only in the tmux server it is typed in (this rule was not tried). When that server uses another socket than the job's, the command does not find the job: it then reports success (exit 0) and, with `--output`, records the job as killed although it still runs. It is run from outside that server.
- A new run with fewer successful reviewers than the minimum writes no `merged.md`, so in a reused folder an older `merged.md` stays on disk.
- The readiness script now fails when the `superclaude` package cannot be imported ("could not be checked"), where it used to say "ready".

## 3. Existing tests changed

All in `tests/swarm/test_kill_cmd.py`. No existing test in another file was changed.

| Test or helper | Change | Reason |
|---|---|---|
| `test_kill_tmux_unavailable_exits_usage` | patches `shutil.which` of the tmux module to return nothing, and expects the text "tmux is not installed" | the check it patched (`is_tmux_available` in `kill_cmd`) is deleted, so the refusal now comes from the missing program |
| `test_kill_present_session_calls_tmux_kill` | patch of `is_tmux_available` removed | `kill_cmd` no longer calls it |
| `test_kill_missing_session_is_graceful_no_op` | patch of `is_tmux_available` removed | same |
| helper `_patch_tmux_killed`, used by `test_kill_writes_terminal_state_and_done_sentinel`, `test_kill_creates_state_when_absent`, `test_kill_writes_done_sentinel_when_no_session`, `test_kill_is_idempotent_second_invocation_no_op`, `test_kill_rejects_output_that_is_a_file`, `test_kill_creates_output_dir_when_missing` and `test_kill_done_sentinel_uses_os_replace` | patch of `is_tmux_available` removed from the helper | same |
| `test_kill_handles_tmux_unavailable_race` | patch of `is_tmux_available` removed; description reworded | same; the description named the deleted check |

New tests: `test_kill_runs_inside_tmux`, `test_kill_help_states_known_limit_and_drops_nested`, `test_kill_and_lookup_pass_exact_session_name` and `test_kill_real_tmux_leaves_job_with_longer_id_alone` in `tests/swarm/test_kill_cmd.py`; `test_attach_passes_exact_session_name` and `test_attach_inside_tmux_exits_usage` in `tests/swarm/test_attach_cmd.py`; `test_merged_file_leaves_out_text_of_worker_that_did_not_succeed` (three cases) and `test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed` in `tests/swarm/test_reduce.py`; `test_readiness_script_matches_read_env` (six cases), `test_readiness_script_fails_when_package_cannot_be_imported` and `test_readiness_script_falls_back_to_plain_python` in `tests/swarm/test_t2_env_contract.py`.

## 4. Document lines and follow-ups

Reading of the line numbers the part text gives (the documents moved since it was written):

- Exit line of `swarm kill`: the part text lists `docs/swarm/command-reference.md` lines 248 to 249; the passage was at lines 251 to 252.
- `merged.md` row of the artifact table: the part text lists line 267, which is now the `manifest.json` row. The `merged.md` row was at line 270 (now 272) and is the one changed. The `manifest.json` row is not changed.
- `docs/swarm/env-readiness.md`: the part text lists lines 155 to 156; the sentence ran over lines 154 to 157.

Two decisions and one deviation from the plan's wording:

- Help text of `swarm kill` (coordinator decision, not an owner Ruling; COORD-IronClaude, message msg_7e7274529a72, 2026-12-26 09:44 UTC): the text adds that in the other-socket case the command exits 0 and records the job as killed, and words the plan's "this rule was not tried" as "This case has not been tested."
- `docs/swarm/env-readiness.md`: the plan asked for "its verdict is the command's own". The task review found that false: `swarm run` also refuses a run that asks for more workers than there are usable models (`src/superclaude/cli/swarm/commands.py` lines 799 to 800), which the script does not check. The sentence now says "its verdict on these variables is the command's own" and one sentence states that limit. The header comment of the script and one test comment were narrowed the same way.

Follow-ups (wrong or incomplete but outside this part; not edited):

1. `swarm kill` records a job that still runs as killed when it is typed inside a tmux server on another socket. This is a behaviour gap, described in the help text and not fixed in this part.
2. `docs/swarm/command-reference.md` (exit line of `swarm kill`) states the first known limit only; the other-socket limit is in the help text and not in the page.
3. `docs/swarm/env-readiness.md` lines 134 to 135 quote the error text without its last words "(GLM slots are not used)". This was wrong before this change.
4. `docs/swarm/env-readiness.md` line 36 (table row 7), lines 66 and 76 to 77, and lines 128 to 130 say that one populated model slot is enough, without saying that GLM slots are not used. Wrong before this change.
5. The readiness script says "environment ready for swarm run" with one usable model, while a default lens run asks for 3 or 4 workers and is then refused. The script never checked the worker count; the document now says so.
6. The script's "could not be checked" message says both ways of starting Python failed and names the package as the cause, also when `uv` or a Python program is missing and was never started. Wording only.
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
