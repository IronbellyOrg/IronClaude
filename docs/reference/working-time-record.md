# Working-time record

`superclaude estimate record-time <N>` saves how long issue `<N>` was worked on. The record is private: it stays on this computer, outside every checkout, and nothing is posted to GitHub or ClickUp. It reads session timestamps (never their text) and the issue's public dates.

## The command

```text
superclaude estimate record-time <N> [--limits 300,900]
```

Run it in a checkout of the repository. Closeout runs it once for the issue it settled; run it by hand for an issue whose closeout did not record. It takes one issue number: no list, range or `all`. `--limits` gives idle limits in seconds for the printed totals; no limit is built in and none is saved.

It prints `RECORD <status> issue=<N> [cause=…] [windows=…] [coverage=…]`, then with `--limits` one `LIMIT` line per limit: active and waiting seconds, the number of gaps over the limit, the coverage and `usable=yes|no`.

| Status | Meaning | Exit |
|---|---|---|
| `saved`, `replaced` | written; `replaced` had proof that the new evidence holds the old | 0 |
| `already_saved` | the same evidence is stored already | 0 |
| `kept` | the stored record holds more evidence | 0 |
| `conflict` | records that cannot be reconciled are stored side by side; no total is given | 0 |
| `none` | nothing saved: `cause=issue_open` or `cause=no_evidence` | 0 |
| `failed` | `cause=no_origin`, `read_failed`, `unreadable_session_file`, `state_root_relative`, `state_root_in_checkout`, `store_unwritable`, `store_locked`, `store_damaged` or `store_newer_schema` | 1 |

Every `state_root_…` and `store_…` failure also prints its reason on the error stream, so you can find the file or folder concerned.

Closeout can also print `cause=no_issue` or `cause=read_failed` with `issue=unknown`, and `cause=no_line` when the command returned no line.

## Where it is stored

`<state folder>/superclaude/worktime/<owner>/<repo>/<N>.json`, with a `<N>.lock` file beside it. The state folder is `$XDG_STATE_HOME`, or `~/.local/state` when it is unset. The command refuses a relative `XDG_STATE_HOME` and a folder inside a Git repository: point `XDG_STATE_HOME` somewhere else. A `store_damaged` or `store_newer_schema` run leaves the file unchanged.

## Stored fields

- File: `schema_version`, `issue`, `state` (`ok` or `conflict`), `records`.
- Record: `content_key`, `host_scope` (always `this_host`), `coverage`, `closed_at`, `follow_up_left_out`, `windows`.
- Window: `start` and `end` (public dates), `end_kind` (`merge` or `close`), `method`, `seen_at`, `coverage` (`observed`, `partial` or `unavailable`), `head_s` and `tail_s` (seconds from the start to the first event and from the last event to the end), `gaps` (length and kind: `cross` between sessions, `reply` waiting for the person, `same` otherwise), `cut` (time spent on another issue), `evidence` (short fingerprints of the intervals read).

No session id, folder, branch name or text is stored.

## Reading a record

`read_record` in `superclaude.cli.estimate.record_time` applies the caller's idle limits. The caller passes the issue's current closing time. A record is usable only when its coverage is `complete` and no blocking reason applies.

| Reason | Meaning |
|---|---|
| `no_record`, `damaged`, `schema_unknown` | there is nothing to read |
| `conflict` | the file holds records that disagree |
| `no_start` | the issue has no public start |
| `evidence_may_be_deleted` | first read 30 days or more after the work began |
| `edge_not_seen` | the first or last event is further from the window's edge than the smallest limit |
| `follow_up_left_out` | linked work is known to be outside the measured windows |
| `method_changed`, `issue_changed`, `currency_not_checked` | the record is stale, or no closing time was given |
| `hosts_not_reconciled` | copies from two computers cannot be compared; their records are never added |
| `other_store_has_no_record`, `other_store_is_older` | do not block; the second can refer to either copy |

## What it does not cover or detect

- Work on other computers or accounts, or under a different `XDG_STATE_HOME`. `complete` means both ends were seen on this computer.
- Session files already deleted. Claude Code deletes them after 30 days by default; a shorter local setting is not detected.
- A later merge when the command did not run again.
- A later pull request that repeats a commit of an earlier linked one is treated as a release merge and adds nothing, even if it also holds new work.
- A checkout whose folder names one issue and whose branch names another counts for the folder's issue.
- One unreadable timestamp in any scanned session file, of any project, stops the recording.

## Resolving a conflict

A conflict means no total can be trusted. A later run clears it when it can prove every window of every stored record, for example after missing session files are restored. It does not clear when a follow-up found later overlaps a wider saved window. In that case, or when files are gone for good, delete `<N>.json` and run the command again while the session files still exist. Deleting can lose the only trace of work whose session files are gone.
