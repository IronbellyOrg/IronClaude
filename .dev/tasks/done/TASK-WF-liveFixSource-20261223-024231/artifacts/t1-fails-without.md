# Task 1: the new tests before Task 2 (source unchanged)

Run on the working tree where `src/superclaude/cli/sweep/probes.py` still builds the show argv without `--full`.

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/sweep/test_probes_allowlist.py -k "full_show_reply or refused_full_flag" -p no:cacheprovider -q`

Result: `1 failed, 1 passed, 519 deselected`.

- Test A, `tests/sweep/test_probes_allowlist.py::test_the_running_worker_is_read_from_the_full_show_reply_of_orca_1_4_295`, FAILS at the `dispatch_started` assertion (`tests/sweep/test_probes_allowlist.py:1152`): `assert None == datetime.datetime(2026, 12, 22, 20, 20, 40, tzinfo=datetime.timezone.utc)`. The fake Orca answers the old show argv with the concise capture, which carries no dispatch window, so the observation of `ctx_ba5b603a7377` has `dispatch_started=None`.
- Test B, `tests/sweep/test_probes_allowlist.py::test_a_refused_full_flag_leaves_the_rows_unscanned_and_the_sweep_going`, PASSES before the change. It is not a fails-first test: it pins the failure path (a failed show leaves the row unscanned with a reason, Orca stays available, the later reads still run) and must also pass after Task 2.

## Secret read of the fixtures

The three fixtures `tests/sweep/fixtures/live-worker-show-concise.json`, `live-worker-show-full.json` and `live-worker-list-concise.json` were read on 2026-12-23. A case-insensitive search for `token`, `secret`, `password`, `passwd`, `api key`, `bearer`, `authorization`, `sk-`, `ghp_`, `gho_`, `xox`, `-----BEGIN` and `AKIA` found nothing. Every string value longer than 60 characters of the full show was listed and read: they are ids, worktree paths (`/home/coder/workspaces/worktrees/IronClaude/issue-1099`) and one startup sentence. `result.terminal.preview` of the full show (terminal text) was replaced by `preview removed`. The fixtures keep the capture machine's worktree path and UUIDs, as their `SOURCES.md` rows say.
