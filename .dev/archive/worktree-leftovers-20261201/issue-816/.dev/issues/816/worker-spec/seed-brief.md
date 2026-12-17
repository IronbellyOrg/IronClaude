---
topic: "issue 816 @.dev/issues/816/issue-summary.md"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: design
created: 2026-12-01T08:20:00+00:00
---

# Seed Brief: issue-816 issue watcher W8 alert after three bad cycles (FU-4)

## Problem Statement

The issue watcher (`superclaude issue-watch`, package `src/superclaude/cli/issue_watch/`) runs one cycle per cron tick and writes one line per cycle to an audit log. Its `status` command does not read that log (`status_report` accepts the audit object "for the fixed signature and not read"). So three bad cycles in a row, ending in exit 3, 4, 5, 6 or 7, raise no alert. Issue 816 (W8, also called FU-4) asks that `status` read the audit log, exit non-zero after three such cycles in a row, and let a good cycle clear the state. The issue also carries W9 to W15 (conditional GitHub reads, permission mode of launched sessions, one retry of an unknown launch, a seven-day review of the SLO numbers, a size bound for `dispatch.json`, a local-disk allow-list for `state_dir`, a runbook rewrite) and the merged-in W6 (#814): a shadow-run acceptance check that also needs an audit-log reader. The alert sink for W8 was never chosen. Most of W9 to W15 wait on a trigger or on live tests.

## Known Context

- `cli.py` `status` (lines 179-197) already exits 1 when `healthy` is false (no cycle completed within `HEALTH_AGE_S`). That exit is the one the FU-4 alert is meant to reuse.
- `audit.py` `REASON_TABLE` (26-104) gives every reason a kind and an exit code. `AuditLog` writes the log and rotates it (`ROTATE_BYTES` 5 MiB, 4 rotations). Rotation can cut the window of the last three cycles.
- `cycle.py` `slo_numbers` (1497) and `SloNumbers` (1477) are pure and tested but have no production caller (W12).
- W6, W8 and W12 all need one bounded, tolerant audit-log reader. Build it once, first.
- Exit codes 75, 1 and 2 are not defined as bad or as clearing; this has to be decided.
- Accuracy check verdict is out_of_date: nothing in W8 to W15 is built, but line numbers moved. PR #946 changed `audit.py`, `cycle.py` and `github.py`; re-read before editing. W14 is partly built: a deny-list of network file systems exists (`cycle.py:51`), the open work is an allow-list (FU-12).
- Tests live in `tests/issue_watch/` (`test_cli.py`, `test_slo_helper.py`, `test_cycle.py`, `test_audit.py`).
- Runbook FU-4 section is `docs/designs/issue-watcher-setup.md:558`; the FU list is at 672-680. Design FU table is `docs/designs/issue-watcher.md:863-871`; owner question Q2 is at 873.
- The issue summary's complexity is complex, effort 40 hours, spec-route brainstorm.

## Constraints

- Reuse the exit-1 path of `status`; add no new daemon or scheduler.
- The reader must be bounded and tolerant: skip a torn or unknown line, read the rotated file when the current one has fewer than three cycle lines, never read the whole log into memory unbounded.
- A launch retry (W11) must never create a second session (FR-21).
- Items gated on a live test or on a trigger (W9, W10, W11, W15, part of W14) cannot be fully designed or accepted now.
- No outward action by this worker; the output is requirements and a design, not code.
- Use UV for all Python work in later stages.

## Success Criteria

- `issue-watch status` exits non-zero after three cycles in a row that end with exit 3, 4, 5, 6 or 7, and exits clean after a later good cycle.
- The consecutive-bad-cycle rule is defined for every exit code, including 0, 1, 2 and 75, and for a log cut by rotation.
- One shared audit-log reader serves W6, W8 and W12.
- W6 acceptance check exists and uses the corrected wording (no 24-hour shadow run, "named reason" defined, both audit logs and the cron log with its `.1` file read).
- The alert sink decision is recorded with an owner-answerable question, with a default that needs no new infrastructure.
- Each of W9 to W15 is marked build now, build later with its trigger, or needs live test, so the work can be split into issues.

## Open Questions

- Alert sink: only the `status` exit code (cron mail or a monitor that polls `status`), or also a file marker, a GitHub comment or a Slack post? The owner has not answered Q2.
- Do exits 1, 2 and 75 reset the counter, count as bad, or leave it unchanged?
- Is a cycle that did no work (no repos due) a cycle for the three-in-a-row rule?
- What window does "three in a row" cover when the log rotated mid-run?
- Should W8 and the W6 acceptance check ship as one change or as two? Should W9 to W15 be split into separate issues?
- Is W12 (a `status` field for SLO numbers) in scope here or a follow-up?

## Enrichment Context

Source: codebase (quality_tier primary; research-light and research-deep skipped: no external library is named). Full file: `enrichment/codebase-context.md`.

- `status_report(store, audit, now)` reads only `dispatch.json` and `DISABLED`; its `audit` argument is unused and tests pass None. Design 10.2 and the exit table (`issue-watcher.md:121`) say `status` reads nothing else, takes no lock and changes no mtime (FR-021). W8 must amend that text in the same change.
- One cycle line carries ONE exit, chosen by `resolve_exit` precedence 2, 6, 7, 5, 3, 4 (75 only alone). A cycle with a 3 and a 7 condition logs 7. The rule counts cycle-kind lines only.
- Cycles written to stderr only (crash, exit 2 before state_dir is known, exit 6 state_dir_unwritable) never reach `audit.jsonl`; the rule cannot see them. Exit 6 from an unreadable store already makes `status` itself exit 6.
- Exit 1 (`cycle_crashed`), 2 (config) and 75 (`lock_held`) are outside the issue's named set {3,4,5,6,7} and need an explicit rule. Exit 0 includes `cycle_complete`, `disabled` and `not_enabled`.
- Rotation: at 5 MiB the current file becomes `.1`; the exit-75 path never rotates. A reader that needs three cycle lines may need `.1`.
- `slo_numbers(lines, doc, now)` takes an iterable of audit line dicts, oldest first; the shared reader should yield that shape.
- Line numbers in the issue have drifted: `status_report` is now at `cycle.py:1562`, not 1400-1473.
