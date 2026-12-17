# Task 7: documentation change and the WORKER-CONTRACT.md search

## Change made

`docs/user-guide/commands.md`, the size-limits line of the `/sc:sweep` section (line 667): the words "4 MiB of a transcript tail" are gone. The line now says: a transcript up to 4 MiB is read whole; a larger one is read back from its end in 1 MiB chunks to the last person's reply, at most 32 MiB per file; a file that reaches that cap without a person's reply is listed in `unknown_rows` and as an unscanned ask source (a `claude project ... scan cap` row), so the scan is not reported as complete. The values are the ones the code holds (`TRANSCRIPT_TAIL`, `TRANSCRIPT_CHUNK`, `TRANSCRIPT_SCAN_CAP` in `src/superclaude/cli/sweep/probes.py`).

Check: `grep -c "4 MiB of a transcript tail" docs/user-guide/commands.md` prints `0`.

## WORKER-CONTRACT.md search

Commands and results (`src/superclaude/core/WORKER-CONTRACT.md`):

1. `grep -n -i -E "256 KiB|4 MiB|MiB of a transcript|transcript tail" src/superclaude/core/WORKER-CONTRACT.md`: matches only the phrase "transcript tail" (lines 139, 174, 181 and 182: the sweep's probe list, S14 and the A1b/A2 steps). No line names a size.
2. `grep -n -i -E "[0-9]+ ?(KiB|MiB|KB|MB)|window" src/superclaude/core/WORKER-CONTRACT.md`: the matches (lines 48, 139, 157, 164, 219, 301) are about a worker's declared heartbeat window or an unrelated word; none states a transcript window size or a cut-tail size.

Result: S14 names no size and says nothing that the backward read makes untrue, so `WORKER-CONTRACT.md` stays unchanged.

## Design documents

`docs/designs/orchestrator-mode.md` and `docs/designs/orchestrator-mode-review-3.md` stay unchanged: they are dated design records that already say 256 KiB (the window before issue 1142), not user documentation of the current limits. The other `docs/designs/` files that contain "256 KiB" (`issue-watcher.md`, `issue-watcher-setup.md`, `orchestrator-mode-review-2.md`) are not about the transcript read (the watcher ones are about the audit log) and are not touched.

## Gates

Output in `./t7-gates.log` (pytest of `tests/sweep tests/asks tests/paid`, `make lint`, `uv run ruff format --check src/ tests/`) and in the `make test` entry below.

`.claude/`: `git status --short .claude` prints nothing (checked after `make test`).

## `make test`

Command: `make test` (started 2026-12-11T17:36Z, took 35 min 18 s; full output in `/tmp/ic-maketest.log`, not kept in the package because it is about 35,700 lines).

Result: `1 failed, 35305 passed, 71 skipped, 2 xfailed`. The one failure is `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero`, the failure the plan allows when the cause is a stale gitignored `.claude/` copy. Cause, from the failing assertion text: `make verify-sync` reports `DIFFERS` for many skills that this task did not touch (for example `ccsession-tag`, `sc-adversarial-protocol`, `sc-closeout-protocol`: files under `src/superclaude/skills/...` and `.claude/skills/...` differ, and `src/superclaude/skills/sc-adversarial-protocol/scripts` exists only in `src/`). This task changes nothing under `src/superclaude/skills`, `commands`, `agents`, `hooks` or `templates` (only `src/superclaude/cli/sweep/`). It is repaired by `make sync-dev`, which copies `src/` into the gitignored `.claude/` and stages nothing. `make sync-dev` was not run: the plan's gate accepts the named failure, and running it would rewrite gitignored files this task does not own.
