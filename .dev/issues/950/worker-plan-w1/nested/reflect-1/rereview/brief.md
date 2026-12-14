# Re-review brief (review 2 of 3)

Candidate (revised plan): .dev/tasks/to-do/TASK-WF-planWorkPackageW-20261201-051229/TASK-WF-planWorkPackageW-20261201-051229.md
Baseline (plan before the revision): .dev/tasks/archive/TASK-WF-planWorkPackageW-20261201-045225/TASK-WF-planWorkPackageW-20261201-045225.md
Prior report: .dev/issues/950/worker-plan-w1/nested/reflect-1/REPORT.md and merged card .dev/issues/950/worker-plan-w1/nested/reflect-1/nested/adversarial-1/merged-card.md
Candidate sha256: ee463e1ac7379ea101b40d85c81a35afa30534e6b9cae88c5842f32fd9099be0
Baseline sha256: 9a27bea56e088a8783d925c061fcffa69602afc56d414ebfd96f241093fe1177

Prior blocking findings (copied from REPORT.md): B1 (fixture lacks the new script), B2 (file-off check says state dir absent), B3 (env_session_id vs no-env-value rule).

## diff -w BASELINE CANDIDATE (run by the coordinator)
```diff
6c6
< slug: TASK-WF-planWorkPackageW-20261201-045225
---
> slug: TASK-WF-planWorkPackageW-20261201-051229
23c23
< - The log holds names only: payload field names and the names of `ORCA_*` and `CLAUDE_CODE_*` environment variables, never their values, and no transcript text, token or report content (requirements line 243).
---
> - The log holds names only: payload field names and the names of `ORCA_*` and `CLAUDE_CODE_*` environment variables, never their values, with one exception (B3): the validated value of `CLAUDE_CODE_SESSION_ID` in `env_session_id`; and no transcript text, token or report content (requirements line 243).
41c41
< - Run with a temporary `HOME`, `jq` present and empty `ORCA_TERMINAL_HANDLE`: exit 0, empty stdout, and `$HOME/.claude/state` does not exist afterwards. The same for `ORCA_TERMINAL_HANDLE=term_x` with `stop_hook_active` true, with `agent_id` set, and with a mode file holding `off` while `SUPERCLAUDE_WORKER_STOP_GUARD=enforce`.
---
> - Run with a temporary `HOME`, `jq` present and empty `ORCA_TERMINAL_HANDLE`: exit 0, empty stdout, and `$HOME/.claude/state` does not exist afterwards. The same for `ORCA_TERMINAL_HANDLE=term_x` with `stop_hook_active` true and with `agent_id` set. With a mode file holding `off` while `SUPERCLAUDE_WORKER_STOP_GUARD=enforce` (B2): exit 0, empty stdout, no `decisions.jsonl` exists afterwards, nothing new was created under `$HOME/.claude/state`, and the mode file is unchanged.
59c59
< - No payload value other than `session_id` and `hook_event_name` and no environment variable value appears anywhere in the log: a test run with `transcript_path` set to a marker string and `ORCA_AGENT_HOOK_TOKEN` set to a marker string finds neither marker in the log.
---
> - No payload value other than `session_id` and `hook_event_name`, and no environment variable value other than the validated `CLAUDE_CODE_SESSION_ID` value in `env_session_id` (B3), appears anywhere in the log: a test run with `transcript_path` set to a marker string and `ORCA_AGENT_HOOK_TOKEN` set to a marker string finds neither marker in the log.
72c72
< In `tests/cli/test_install_hooks.py`, function `test_launch_identity_real_install_preserves_policies_and_is_idempotent` (line 961): the assertion at line 999, `settings["hooks"]["Stop"] == [user_stop]`, fails once `Stop` is registered. Replace it with three assertions: the first entry of `settings["hooks"]["Stop"]` equals `user_stop`; exactly one registration of that list has the command `~/.claude/hooks/worker-stop-guard.sh`; the list has length 2. The loop already runs twice for `force` false and true and compares the second settings with the first, so idempotence stays pinned.
---
> In `tests/cli/test_install_hooks.py`, function `test_launch_identity_real_install_preserves_policies_and_is_idempotent` (line 961): the assertion at line 999, `settings["hooks"]["Stop"] == [user_stop]`, fails once `Stop` is registered. Replace it with three assertions: the first entry of `settings["hooks"]["Stop"]` equals `user_stop`; exactly one registration of that list has the command `~/.claude/hooks/worker-stop-guard.sh`; the list has length 2. The loop already runs twice for `force` false and true and compares the second settings with the first, so idempotence stays pinned. (B1) The fixture `fake_source_hooks` (lines 89 to 108) writes 18 stub scripts and has none for the new script, so `_copy_scripts` would report "source missing" and `install_hooks` would return False for the 16 tests that take it: add `"worker-stop-guard.sh"` to its list of stub names right after `"run-ledger-record.sh"`. This fixture edit and the line 999 assertion are the only edits to existing test code in the file.
78c78
< - The tests that touch `Stop` or iterate real source events keep passing without edit: `test_case_3_unrelated_events_preserved` (line 188; asserts only index 0 of the user entry against the fake source), `test_launch_level_guard_real_install_registers_both_events_and_is_idempotent` (line 1145; asserts `hooks["Stop"][0] == user_stop` at line 1184 and `reg in hooks[event]` for every real event at line 1189), and `tests/cli/eval/test_hook_adapter.py`, whose SHA256 test at line 129 compares the deployed `hooks.json` with the source file.
---
> - The tests that touch `Stop`, iterate real source events or use `fake_source_hooks` keep passing with their bodies unedited (B1: the fixture list gains the one name): `test_case_3_unrelated_events_preserved` (line 188; asserts only index 0 of the user entry against the fake source), `test_launch_level_guard_real_install_registers_both_events_and_is_idempotent` (line 1145; asserts `hooks["Stop"][0] == user_stop` at line 1184 and `reg in hooks[event]` for every real event at line 1189), and `tests/cli/eval/test_hook_adapter.py`, whose SHA256 test at line 129 compares the deployed `hooks.json` with the source file.
```
