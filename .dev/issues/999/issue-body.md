## Bug Summary

A claim session that stops on a closed STOP such as `E-BLOCKED` is recorded by the issue watcher as a real launch: it consumes one of the six daily-cap slots (`consumed_at` in `dispatch.json`) and the entry stays in state `unknown` with `last_reason` `launch_unknown` (exit 7), even though nothing was claimed. Found 2026-12-01 on issue #774; the owner said to file it.

## Environment (OS, version)

- OS: Linux 6.8.0-151-generic (watcher host `36b14c5406a3`)
- Version: `src/superclaude/cli/issue_watch/` as of the Coordinator checkout at commit e20e8cce6 (integration tip close to `d50de8e6e`)

## Current Behavior

On 2026-12-01 at 05:21 UTC the watcher launched `/sc:issue --claim 774 --pipeline full --submit --stage plan`. The claim session stopped with `E-BLOCKED: Issue #774 is blocked by open issue #772; not claimed.` and claimed nothing. The watcher:

- wrote the entry as `pending` with `launches` 1 and `consumed_at` 2026-12-01T05:21:12Z *before* the launch call (`record.mark_pending`, `src/superclaude/cli/issue_watch/record.py:538-568`, called from `cycle.py:1184`);
- the Orca launch command finished non-zero, so `outcome_of` mapped it to an `unknown` outcome with detail `exit_nonzero` (`src/superclaude/cli/issue_watch/launch.py:380-403`), and the cycle recorded `mark_unknown` → state `unknown`, `last_reason` `launch_unknown`, exit 7 (`src/superclaude/cli/issue_watch/cycle.py:1200-1204`);
- that `consumed_at` counts toward `day_cap_count` (`record.py:699-703`), so a claim that never claimed anything used one of the `DAY_CAP = 6` slots (`cycle.py:36`);
- a manual `reset 774 --forfeit-guarantee` moves `consumed_at` into `consumed_log` but deliberately leaves the day-cap count unchanged (`record.reset_entry`, `record.py:706-720`), so even the reset does not give the slot back;
- the watcher performs no read of the issue's open "blocked by" list before launch (grep of `src/superclaude/cli/issue_watch/github.py` finds no `blocked` handling), so a blocked issue is launched in the first place.

Verified read-only in the live store: `~/.local/state/superclaude/issue-watch/IronClaude/dispatch.json` entry 774 (`consumed_at` 2026-12-01T05:21:12Z, state `unknown`, `last_reason` `launch_unknown`, `operation_id` null, `launch_cwd` the Coordinator worktree) and the audit lines of 2026-12-01T05:21:13Z (`launch_unknown` decision line for issue 774 and the cycle line `exit=7 reason=launch_unknown`). Later cycles keep skipping 774 with `already_dispatched`.

## Expected Behavior

- The watcher checks the issue's open "blocked by" list before launching, so a blocked issue is not launched at all (the claim-side rule already exists: `src/superclaude/skills/sc-issue-protocol/refs/claim.md` step 5 runs `gh api repos/<R>/issues/<N>/dependencies/blocked_by` and stops `E-BLOCKED`).
- A claim that stops on such a closed STOP does not consume a day-cap slot and does not sit in state `unknown` with `launch_unknown`.
- The entry is retried or skipped with a clear reason (for example `blocked`) once the blocker closes.

## Steps to Reproduce

1. Approve an issue (here #774) that is blocked by a still-open issue (here #772) and carries the `issue-watch:trigger` label.
2. Let the watcher run a cycle; it launches the claim prompt.
3. The claim session stops `E-BLOCKED` and claims nothing.
4. `jq '.entries["<N>"]' ~/.local/state/superclaude/issue-watch/IronClaude/dispatch.json` shows `consumed_at` set, state `unknown`, `last_reason` `launch_unknown`, and the day-cap count has grown by one.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium — one of six daily launch slots is wasted and the entry looks like an unknown launch needing operator attention, but the state is recoverable by a person today.
- Blast Radius: every watcher launch of a blocked issue (any `--pipeline`), and the coordinator status/audit surface that reports `launch_unknown` and `already_dispatched` afterwards.

## Error Messages

```text
E-BLOCKED: Issue #774 is blocked by open issue #772; not claimed.
IronClaude: ran launch_unknown exit=7 attempted=774
```

## Codebase Context (from `/sc:analyze`)

- `src/superclaude/cli/issue_watch/cycle.py:36` — `DAY_CAP = 6`; `cycle.py:924-933` `_day_cap_reached` uses `record.day_cap_count`; `cycle.py:1184-1207` `_launch`: `mark_pending` (sets `consumed_at`) is saved durably *before* `launcher.launch`, and a non-zero Orca exit becomes `mark_unknown` + condition `launch_unknown` (exit 7).
- `src/superclaude/cli/issue_watch/record.py:538-568` `mark_pending` sets `launches=1`, `consumed_at`, `pending_at`; `record.py:599-617` `mark_unknown` (`last_reason` `launch_unknown`); `record.py:699-703` `day_cap_count` counts every `consumed_at`/`consumed_log` time in the last 24 h; `record.py:706-720` `reset_entry` moves `consumed_at` to `consumed_log` and keeps the cap count unchanged; entry states `claimed/unknown/abandoned/...` at `record.py:34-37`.
- `src/superclaude/cli/issue_watch/launch.py:380-403` `outcome_of`: any non-zero returncode is an `unknown` outcome (`exit_nonzero`) — the watcher cannot distinguish an E-BLOCKED claim from any other non-zero launch exit.
- `src/superclaude/cli/issue_watch/github.py` — no `blocked_by` read exists anywhere in the package.
- `src/superclaude/cli/issue_watch/cli.py:308-368` — the `reset` command (`reset ISSUE --forfeit-guarantee`, `reset --rate-limit`) and its `reset_refused` mapping.
- Tests: `tests/issue_watch/test_cycle.py`, `test_record.py`, `test_github.py`, `test_cli.py` cover the launch path, the day cap and the reset command.
- Live evidence: `~/.local/state/superclaude/issue-watch/IronClaude/dispatch.json` entry 774 and the 2026-12-01T05:21:13Z audit lines, as quoted under Current Behavior.

## Related Issues

- #772 — the stage-flow feature issue that was the open blocker of #774 in this incident.
- #774 — the claim the watcher launched and recorded as `launch_unknown` (the incident's victim, not this bug's cause).
- #751 — the watcher never retries a failed first run; the retry-after-blocker behaviour wanted here overlaps it (closed).
- The open issue proposing to raise the daily cap to 50 — related capacity relief; the scout search did not resolve its number.
- #848 — `/sc:issue --claim` stops while a "blocked by" issue is open: the claim-side half of this behaviour (closed); the watcher-side pre-launch check is still missing.
- #819 — one retry of an unknown launch outcome via Orca's operation id; a blocked claim is not truly unknown, so it needs its own reason, not that retry.
- #816 / #820 — alerting and service-level review of the watcher; a `blocked` reason feeds both.
- #985, #918 — other `launch_unknown`/stuck-launch accounting defects around claims that stop early; this issue is a sibling of those, not a duplicate.

## Priority

Medium: degraded behaviour with a workaround — a wasted cap slot and an entry stuck `launch_unknown` that a person can clear today with `reset --forfeit-guarantee` (Priority rule set, refs/create.md, "Degraded behaviour with a workaround").

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow` (plan this fix), then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Add a pre-launch blocked check in `src/superclaude/cli/issue_watch/github.py`: a read of `gh api repos/<R>/issues/<N>/dependencies/blocked_by` filtered to open blockers (mirror the query of `src/superclaude/skills/sc-issue-protocol/refs/claim.md` step 5), called from `_examine` in `cycle.py` right before the ship-gate check that precedes `_launch` (around `cycle.py:1029-1037`). An open blocker ends the candidate with a new skip reason `blocked` (no store write, so no `consumed_at` and no cap slot); an unreadable endpoint skips the check silently, as the claim-side rule does.
- Step 2: Register the `blocked` reason in the audit reason table (`src/superclaude/cli/issue_watch/audit.py`) with exit 0 (a skip, like `already_dispatched`), and record it in `considered` so the candidate is re-examined on later cycles; when the blocker closes, the existing eligibility path launches it again — that satisfies "retried ... once the blocker closes".
- Step 3: Make a blocked-stopped claim not cost a slot even when it already launched: in `record.py`, add a transition that moves an `unknown` entry whose launch actually stopped on a blocked STOP to `abandoned`/`blocked` *without* keeping `consumed_at` in the day-cap count (the watcher only sees a non-zero Orca exit, so this needs a bounded signal — see Assumption below), and let `reset_entry` (record.py:706-720) drop `consumed_at` instead of moving it to `consumed_log` when `last_reason` is the blocked reason, so the manual reset refunds the slot for entry 774 as it exists today.
- Step 4: Clear the live state once shipped: the operator runs `superclaude issue-watch reset 774 --forfeit-guarantee`, which after Step 3 no longer keeps the slot; the idle claim session in the Coordinator worktree is closed by hand.

Assumption: the watcher cannot read the claim session's internal STOP code (the Orca launch reply only gives exit status), so the reliable mechanism is the pre-launch blocked-by check of Step 1, and Step 3's in-flight case is handled through the new reason on the next cycle rather than by parsing the session output.

## Test plan

- Tests to add or change: in `tests/issue_watch/test_cycle.py`, a candidate with an open blocked-by issue ends `blocked` with no store entry, no `consumed_at`, and `day_cap_used` unchanged; a closed blocker launches as today. In `tests/issue_watch/test_github.py`, the blocked-by read (open, closed, endpoint-failure shapes). In `tests/issue_watch/test_record.py`, the new transition and a `reset_entry` on a blocked entry that removes `consumed_at` from the cap count (a stopped E-BLOCKED claim does not consume a slot and is not `launch_unknown`). In `tests/issue_watch/test_cli.py`, the `reset` path for such an entry.
- Regression gate: `uv run pytest tests/issue_watch/ -v`, then the full `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies: run the new tests, then `uv run pytest` and `make lint` are green; optionally re-run a dry-run cycle (`--dry-run`) against a store seeded with a blocked candidate and confirm the decision line reads `blocked` and `day_cap_used` does not grow.

<!-- sc:issue:create template=issue-bug-simple -->
