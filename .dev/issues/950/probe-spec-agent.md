# Issue 950: the one-disposable-worker probe, written out for the owner (2026-12-08)

Status: a description only. Nothing here has been run. Written on request of COORD-IronClaude while the owner decision is pending. Anything marked UNVERIFIED I have not checked.

## What the probe must answer

(a) Does `dispatchStatus` in `orca orchestration worker-list` leave `dispatched` right after the worker sends `worker_done`? (b) What does the row show for a fenced worker (`consumer_fenced`)? (c) Does the hook, run by Claude Code as a subprocess, get `orca` on its PATH and `orca_exit=0`?

(c) needs the hook registered and installed. (a) and (b) need only a worker and read-only Orca calls, so they do not need the install.

## Option A: no change under ~/.claude (answers a and b; c only in part)

Commands, all read-only except the worker start:
1. Coordinator starts one throwaway worker whose task is "send worker_done at once": `orca orchestration worker-start --spec "<task text>" --worktree new-top-level --agent claude --json` (flags from `worker-start --help`; the exact task text and repo selector are the coordinator's to choose).
2. While it runs and after it reports: `orca orchestration worker-list --limit 20 --json` and `orca orchestration worker-show --dispatch <dispatch_id> --json`, once before `worker_done` and once after. Compare `dispatchStatus`.
3. For (b): the coordinator fences that worker (the way it already does for a fenced dispatch) and repeats the two reads. UNVERIFIED which coordinator command fences it.
4. For (c) in part: from inside the worker's own shell, `printf '{"stop_hook_active":false,"session_id":"probe"}' | HOME=$(mktemp -d) bash <path to worker-stop-guard.sh in the repo>` with `ORCA_TERMINAL_HANDLE` set, then read `<tmp HOME>/.claude/state/worker-stop/decisions.jsonl` for `orca_exit`. This proves a shell can reach `orca`; it does not prove a hook subprocess can. UNVERIFIED whether `orca` works with a temporary HOME.

What it changes on the host: one new Orca worktree and one agent session (token cost, the owner's standing approval for live runs applies), one Orca task and dispatch record, and a temporary directory under /tmp. Nothing under ~/.claude. Cleanup: close the worker terminal, `orca worktree rm`, delete the temporary directory.

## Option B: install the hook (answers c fully)

Same as A, plus the coordinator or the owner installs the hook for the real Claude Code run. I verified in `src/superclaude/cli/install_hooks.py` that the installer copies every framework hook script into `~/.claude/hooks/` and merges every framework registration into `~/.claude/settings.json` (an atomic write with a backup file `settings.json.bak.<time>` beside it), not only this one hook. So the host change is larger than one script: any other framework hook out of date on this host is refreshed too. The user's own Orca Stop hook is kept (additive merge; tested in `tests/cli/test_install_hooks.py`). Undo: restore the backup of `settings.json` and delete `~/.claude/hooks/worker-stop-guard.sh` and `~/.claude/state/worker-stop/`. The exact command that runs the installer alone is UNVERIFIED; `superclaude install` and `superclaude update` both call `install_hooks()` (`src/superclaude/cli/main.py:219`, `:412`) and do more than hooks.

After the install the hook is in log mode, which prints nothing and never blocks; it writes one JSON line per Stop in sessions with an Orca terminal handle, under `~/.claude/state/worker-stop/`, 0600, rotated at 1 MiB.

## My recommendation

Run Option A first. It needs no change to ~/.claude and settles (a) and (b), which decide whether the block path can avoid reading transcripts. Do Option B only if the owner wants the log window to start anyway, since that log is what the owner said enforcement waits for.
