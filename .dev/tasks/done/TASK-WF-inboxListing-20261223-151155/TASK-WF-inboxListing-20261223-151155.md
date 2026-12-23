---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-inboxListing-20261223-151155
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Make the watcher's inbox source work from cron

Source: ./source.md
Goal: The engine tick reads the unread mail of the coordinator Run without a terminal, marks nothing read, and the watcher announces each such message once.

## Constraints

- Two source files change: `src/superclaude/cli/sweep/inbox_source.py` and `src/superclaude/cli/engine/allowlist.py`. No change to `coord_watch`, `probes.py`, the send, or which message types are announced.
- The names `inbox_peek_argv`, `inbox_peek`, `check_inbox_peek` and `ORCA_INBOX_PEEK` stay. "Peek" in them means a read that marks nothing read.
- No task calls Orca, installs or edits a cron line, sends a message or writes to GitHub. Tests use fakes only.
- Never stage or commit `.claude/` contents.

## Phase 1: Read the mailbox through the listing command

## Task 1: Replace the peek with the listing command and keep unread rows only

Why: `orchestration check` needs a calling terminal, so under cron the source is always unscanned. `orchestration inbox --terminal run:<run>` works without one (./source.md, sections "Cause" and "Probe").

In `src/superclaude/cli/engine/allowlist.py` (lines 86 to 100): add `INBOX_ROW_LIMIT = 200`, the one place the row limit is written. `ORCA_INBOX_PEEK` gets exactly one template, `orchestration inbox --terminal <mailbox> --limit str(INBOX_ROW_LIMIT) --json`, with the placeholder `<mailbox>` matching `run:` followed by `RUN_ID`. Keep `--ack` in the refused tokens. Every other argv is rejected, `check` in every form included, and so are a listing with no `--terminal`, with `--run`, with `--full`, or with another limit. Rewrite the comment above the policy to match.

In `src/superclaude/cli/sweep/inbox_source.py`:

- `inbox_peek_argv(run)` returns that argv as one list literal, building the mailbox as `f"run:{run}"` and the limit as `str(INBOX_ROW_LIMIT)`.
- `parse(text)` reads `{"ok": true, "result": {"messages": [...]}}`. The reply holds no `runId`, so the Run check and the `run` parameter go; the mailbox is pinned by the argv. The sender is the field `from`. Each row must hold a boolean `handled`; a row without one makes the reply malformed, so the source reads unscanned. Rows with `handled` true are left out, and so are the senders in `EXCLUDED_SENDERS`.
- Rewrite the module docstring: the command, why `check` cannot be used from cron, and a code comment in this form: `shortcut: only the newest 200 rows are read, so an unread message pushed past them between two scans is missed; page or raise the limit if that happens`.

In `tests/sweep/test_inbox_source.py`: the fake mailbox answers the listing with rows holding exactly `body`, `from`, `handled`, `id`, `subject`, `to`, `type` (the shape read on the host), newest first; a `check` still consumes in the fake, so a consuming read would show. Adjust the command, failure and integration tests to the new reply, and add:

- handled rows are left out, and a row with no `handled`, or a non-boolean one, is unscanned;
- a message announced once gives no further change on later ticks while it stays unread, and none after it turns `handled`. Build the accepted state from the event's snapshot (`dataclasses.replace(result.state(), baseline=result.snapshot)`), since `state()` alone holds only silent bookkeeping.

In `tests/engine/test_allowlist_inbox.py`: the one good argv and the rejected table follow the policy above (the old peek moves to the rejected table).

In `tests/engine/test_callsite_static.py`: `inbox_argv` passes `INBOX_ROW_LIMIT` to `tokens`, as `gh_argv` does for its limit at line 176. The shape assertions at line 269 and the three mutations at line 284 become: `check` instead of `inbox`, `--run` instead of `--terminal`, and the limit removed. The assertion at line 344 checks the literal through `inbox_argv`, because `argv_literals` resolves only a file's own constants and the limit is imported.

Callers that must keep working: `probes.inbox_peek` (`src/superclaude/cli/sweep/probes.py`, unchanged, checks the argv before it starts a process), `inbox_source.read` as called by `src/superclaude/cli/sweep/module.py`, and the module allowlist there, which splices `ORCA_INBOX_PEEK.templates`.

Acceptance criteria:
- `uv run pytest tests/sweep tests/engine tests/coord_watch -q` passes; tests of the new behaviour fail against the old source, and `./artifacts/t1-red-green.md` records both runs and names the refusal and failure guards that already pass there (F1).
- Only `orchestration inbox --terminal run:<run> --limit 200 --json` passes `check_inbox_peek`, shown by the good argv and the rejected table.
- Only rows with `handled` false become inbox rows, and no read consumes a message.
- A message announced once gives no second change while unread or after it is read, shown by the named test.
- `make lint` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/sweep/module.py:289

## Phase 2: Record it

## Task 2: Add the dated line to the runbook's inbox row

Depends on: Task 1

In `docs/developer-guide/sweep-engine-runbook.md`, append to the `Inbox source` row of the results table (keep every word that is there, it is the dated record; no new row and no pipe character inside the cell). The added text says, with the date it is written:

- cause, read on the host on 2026-12-23: `check` needs a calling terminal, and the listing works without one;
- reported by the coordinator on 2026-12-23, not observed by the writer: `msg_71f98dd21b95` was listed `handled=false` twice and `handled=true` after `check` read it;
- the code now reads `orchestration inbox --terminal run:<run> --limit 200 --json` and keeps unread rows;
- a `read` result for this source from the engine tick on the host is not recorded yet.

Acceptance criteria:
- The `Inbox source` row holds the four statements with their read or reported marks, and its earlier text is unchanged.
- `uv run pytest tests/engine/test_runbook.py -q` passes.
