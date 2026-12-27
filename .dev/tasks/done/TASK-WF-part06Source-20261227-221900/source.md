# Issue 1775, part 06: remove the file-changed hook and the code that reads its output

Refs IronbellyOrg/IronClaude#1775 (part 06). Owner decision (via /sc:decide, `.dev/decide/20261227T062024Z-1775-owner-queue/result.json`, question q20): "Remove the hook and the code that reads its output." Issue 1766 is closed. Base: origin/integration 1e5a36018. Findings C-1376, C-0231, C-0749.

## Problem

`freshness-file-changed.sh` is installed but registered nowhere (`hooks.json` has no FileChanged entry), so nothing real writes `~/.claude/state/changes.jsonl`. Two hooks still read that file.

## Required change

Delete:
- `src/superclaude/hooks/scripts/freshness-file-changed.sh`

Remove the reading code:
- `src/superclaude/hooks/scripts/freshness-pre-edit.sh`: `CHANGES_FILE` (line 13), the external_change check (lines 104-112), the `EXT_SEEN` lines (117-118) and the `external_change_seen` telemetry field (lines 123, 125), and the `external_change)` message case (lines 139-141).
- `src/superclaude/hooks/scripts/freshness-user-prompt.sh`: the block that consumes `changes.jsonl` (lines 87-105), the `changed_since_last_turn` line (221-223), `CHANGED_FIELD`, its truncation (231-248) and `changed_count` in the truncation telemetry (258-259). The RESUMED line and its truncation stay.
- `src/superclaude/cli/install_hooks.py`: the note (lines 41-47) and the list entry (line 53).

One refusal goes away: an edit of a file that has a `changes.jsonl` row newer than the last Read, within 30 minutes of that Read, is allowed instead of blocked. Only hand-written data or the unregistered script could make such a row. The `no_prior_read` and `read_too_old` blocks stay unchanged.

Update living references:
- `tests/cli/test_install_hooks.py:93` and `tests/unit/test_cli_install.py:126` (the script lists)
- `src/superclaude/core/CLAUDE.md:141` (`changed_since_last_turn=...`)
- `docs/user-guide/freshness-hooks.md` (lines 11, 39, 170, 183, 221-246)
- `docs/user-guide/session-management.md:95`
- `README.md:40`
- `docs/developer-guide/technical-architecture.md:78`
- `docs/testing/release/G15-freshness-hooks.md` (covers line, lines 19, 34, 76-87, the file-changed step 110-125, lines 166, 183, 274). It reuses steps of `docs/testing/release/guides/D09-hooks-freshness-pragmatic.md`; that 5.0.0 guide is a versioned record and is not edited, so G15 must not rely on its change-row step.
- `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` row 19
- `docs/designs/sc-release-testing.md:212` (hook list)
- `docs/designs/worktree-write-boundary.md:46` (table row)
- `src/superclaude/cli/eval/suites/freshness_blocks_unread_edit.yaml:104` and `hook_latency_drift.yaml:17` (comments)

Not edited: `CHANGELOG.md`, `KNOWLEDGE.md` (a fact about Claude Code that stays true), versioned test records under `docs/testing/v*`, `docs/testing/master-*` and `docs/testing/release/guides/`.

`docs/testing/release/plugin-drift.md`, named by the older sub-issue text, no longer exists.

## Acceptance checks

- A new test fails before the change: a hand-written `changes.jsonl` in a temporary home folder no longer affects the edit gate or the context note.
- The gate still blocks an edit with no Read and an edit after an old Read.
- The reference search is shown before and after.
- `make sync-dev`, `make verify-sync`, `make lint` and the named tests pass. Hook scripts run only with a temporary home folder. No installed hook or settings file is touched. No test is deleted or loosened; the existing expectations change only where they name the removed script or field.
- `tests/cli/test_install_hooks.py` cannot be run by the worker (the launch guard refuses its name); the coordinator or the hosted checks run it.

## Revision 1

- Replaces package: TASK-WF-part06Source-20261227-221517 (archived under .dev/tasks/archive/TASK-WF-part06Source-20261227-221517/)
- Review report: .dev/reflect/pre-part06Source-20261227/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
