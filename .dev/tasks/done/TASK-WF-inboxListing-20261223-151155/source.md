# Issue 1347: make the watcher's inbox source work from cron

## What the coordinator asked (2026-12-23, quoted)

"Please write the short plan for the inbox source fix in the two source files and three test files you named, plus the dated runbook line: exact command allowed only for run:<run>, with the row limit; unread rows only; a message seen before gives no second wake. Base it on your branch after PR 1684 merges (I tell you), get it reviewed, and show me the plan. It stays in issue 1347, as the owner said."

And: "Pull request 1684 has merged (d41e64f41). Please write the plan for the inbox fix now, have it reviewed and show it to me."

The branch is at `dd9a1c450` (`origin/integration`, which holds `d41e64f41`).

## Cause (read on the host on 2026-12-23, read-only, this agent)

- The sweep reads the coordinator mailbox with `orca orchestration check --peek --run <run> --json` (`src/superclaude/cli/sweep/inbox_source.py:47`). Under an environment with only HOME, LOGNAME, PATH and SHELL it fails with `no_active_sender_terminal`: `check` needs a calling terminal. Adding `--terminal coord-watch` or `--terminal run:<run>` fails with `stable_pane_required`.
- `orca orchestration inbox --terminal run:<run> --limit <n> --json` succeeds under the same environment. Its reply is `{"ok": true, "result": {"messages": [...]}}`: no `runId`. Each row has exactly the fields `body`, `from`, `handled`, `id`, `subject`, `to`, `type`. Rows are newest first. It returns handled mail too.
- `orca orchestration inbox --help`: "Without --terminal or --run it lists every mailbox on this Orca. --run <run_id> keeps all mail in that Run, including mail to its workers; --terminal run:<run_id> keeps only the coordinator mailbox."

## Probe (reported by the coordinator, 2026-12-23)

From an empty cron-like environment, `orca orchestration inbox --terminal run:<run> --limit 3 --json` listed `msg_71f98dd21b95` with `handled=false` twice in a row (listing leaves it unread), and `handled=true` after the coordinator's `check` read it.

## Required

- The one allowed argv is `orchestration inbox --terminal run:<run> --limit <N> --json`, with the row limit written in one place. No other mailbox, no missing `--terminal`, no `--run`, no `--full`, no other limit, and `check` is no longer allowed. The limit: 200.
- Only rows with `handled` false become inbox rows. The watcher's own wakes and ask relays stay left out.
- A message announced once gives no second wake while it stays unread, and none after it is read. The watcher's existing add-only rule does this (`src/superclaude/cli/coord_watch/changes.py:452`); a test must show it.
- A dated line in the runbook's `Inbox source` row (`docs/developer-guide/sweep-engine-runbook.md`), keeping the dated record that is there.

## Files

- Source: `src/superclaude/cli/sweep/inbox_source.py`, `src/superclaude/cli/engine/allowlist.py`
- Tests: `tests/sweep/test_inbox_source.py`, `tests/engine/test_allowlist_inbox.py`, `tests/engine/test_callsite_static.py`
- Document: `docs/developer-guide/sweep-engine-runbook.md`

## Out of scope

- Any change to the watcher (`coord_watch`), to `probes.py`, to the send, or to which message types are announced.
- Renaming `inbox_peek`, `inbox_peek_argv`, `check_inbox_peek` or `ORCA_INBOX_PEEK`: "peek" in those names keeps meaning a read that marks nothing read.
- No task calls Orca, installs or edits a cron line, sends a message or writes to GitHub. The live reading after deployment is the coordinator's.

## Acceptance

- `uv run pytest tests/sweep tests/engine tests/coord_watch -q` passes, and the new and changed tests fail before the source edit.
- `make lint` passes.

## Revision 1

- Replaces package: TASK-WF-inboxListing-20261223-150208 (archived under .dev/tasks/archive/TASK-WF-inboxListing-20261223-150208/)
- Review report: .dev/reflect/pre-inboxListing-20261223150438/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
