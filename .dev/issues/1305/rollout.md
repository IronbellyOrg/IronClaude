# Issue 1305: the 24-hour trial of the worker Stop guard, and the steps after it

Scope: this note is the procedure for the owner or a named maintainer. The build of issue 1305 does none of it. Nothing in this note was run against `~/.claude`; the only command that was run is the filter in section 1, against the fixture log described there.

What the build changes: `/home/coder/workspaces/worktrees/IronClaude/issue-950-wp/src/superclaude/hooks/scripts/worker-stop-guard.sh` is now script version 3. In the default mode (`log`) it prints nothing and every log row carries a `would_block` field (true for a stop that `enforce` would block, null otherwise). Only mode `enforce` can block, at most 2 times per dispatch.

The host copy at `~/.claude/hooks/worker-stop-guard.sh` is still version 2 (sha256 `463f1726f53ba06f4ddf2868a114ab7ad2865de4be4f3b1e581f005e3b29138f`). The trial only starts after section 4, the host update.

## 1. Read the trial window

Meaning: lists every dispatch that has `would_block` true rows since the start of the window, with its row count, the count capped at 2 (log mode has no cap, enforce would stop at 2), the session ids, a flag when more than one session id shows up for one dispatch (a headless `claude` child that inherited the terminal handle), and the time of each row.

Set `since` to the start of the window in UTC.

```bash
jq -s --arg since 2026-12-12T00:00:00Z '
  [.[] | select(.would_block == true and .time >= $since)]
  | group_by(.dispatch_id)
  | map({
      dispatch_id: .[0].dispatch_id,
      would_block_rows: length,
      counted_rows: ([length, 2] | min),
      session_ids: (map(.session_id) | unique),
      more_than_one_session: ((map(.session_id) | unique | length) > 1),
      times: map(.time)
    })' ~/.claude/state/worker-stop/decisions.jsonl*
```

Output of the filter run once against the fixture log
`/home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/tasks/to-do/TASK-WF-issueBodyRev1-20261211-190711/artifacts/trial-fixture.jsonl`
(4 rows: dispatch `ctx_aaaaaaaaaaaa` has two would-block rows from the session ids `sess-a` and `sess-b`; `ctx_bbbbbbbbbbbb` has one; one row has `would_block` null). The same output is saved next to it as `trial-fixture-output.json`.

```json
[
  {
    "dispatch_id": "ctx_aaaaaaaaaaaa",
    "would_block_rows": 2,
    "counted_rows": 2,
    "session_ids": ["sess-a", "sess-b"],
    "more_than_one_session": true,
    "times": ["2026-12-12T08:00:10Z", "2026-12-12T08:00:40Z"]
  },
  {
    "dispatch_id": "ctx_bbbbbbbbbbbb",
    "would_block_rows": 1,
    "counted_rows": 1,
    "session_ids": ["sess-d"],
    "more_than_one_session": false,
    "times": ["2026-12-12T09:10:00Z"]
  }
]
```

How to read it:

- `more_than_one_session` true: a child process spent the worker's cap. Look at that dispatch before anything else.
- A `times` entry later than the `worker_done` time of that dispatch's task: the hook would have blocked a worker that had already reported (Orca may set `completed` only at the acknowledgement). To find the `worker_done` time, read the messages (read-only) and look for the `worker_done` message of the row's `task_id`:

```bash
orca orchestration inbox --limit 200 --json
```

## 2. Switch to enforce (not part of issue 1305; needs the owner's typed go)

Meaning: from the next Stop on, a worker with an open dispatch is blocked once per continuation, at most twice per dispatch.

```bash
printf 'enforce\n' > ~/.claude/state/worker-stop/mode
```

## 3. Kill switch

Meaning: the hook does nothing at all (no log row, no Orca call), whatever the variable says.

```bash
printf 'off\n' > ~/.claude/state/worker-stop/mode
```

Deleting the mode file returns to `log` only when the variable `SUPERCLAUDE_WORKER_STOP_GUARD` is not set to `enforce`. A file that holds `off` always wins, also over the variable.

## 4. Host update (needs the owner's typed go)

Meaning: replaces the version 2 script on this host with the version 3 script from the checkout, then proves the two files are identical. Run it from the checkout root after the pull request is merged. The mode stays `log` (no mode file) until section 2.

```bash
cp src/superclaude/hooks/scripts/worker-stop-guard.sh ~/.claude/hooks/worker-stop-guard.sh
chmod 755 ~/.claude/hooks/worker-stop-guard.sh
sha256sum src/superclaude/hooks/scripts/worker-stop-guard.sh ~/.claude/hooks/worker-stop-guard.sh
```

The two sha256 values must be equal. To go back to version 2, restore the file from git history (`git show 07e1b1d4a:src/superclaude/hooks/scripts/worker-stop-guard.sh`) and check that its sha256 is the version 2 value above.
