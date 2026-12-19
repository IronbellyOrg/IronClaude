# Analyze: issue watcher (W6 + W8 to W15, issue 816)

- Command: `/sc:analyze --depth deep` (done by hand with Grep and Read; codegraph was not used)
- Scope: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/`, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher.md`, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-setup.md`
- Base: `origin/integration` at 2eba2d81fabbfcc8e437470500e4b21cbb446237

## Structure

- `cli.py` (518 lines): `once`, `status` (lines 179-197), `check-config` (200+), `reset`, sweep.
- `cycle.py` (1544 lines): `validate_setup` (state_dir network check at 51, 208, 295), `status_report` (1400-1473), `SloNumbers` and `slo_numbers` (1477-1544).
- `audit.py` (406 lines): `REASON_TABLE` (26-104) maps each reason to a kind and exit code; `AuditLog` writer with rotation (`ROTATE_BYTES` 5 MiB, 4 rotations).
- `record.py`: store document and `reset_entry` (706). `launch.py`: `retry_argv` (168-181). `dispatch.py`: sweep over repos.

## Findings per item

| Item | State today | What must change | Risk |
|---|---|---|---|
| W6 (merged from #814) | Not built; no audit-log reader exists | New reader of both audit logs and the cron log with its `.1` rotation; define "named reason"; drop the 24-hour shadow-run wording | Medium: log formats and rotation naming are the contract |
| W8 | `status` ignores `audit` (`cycle.py:1416-1422`); exit 1 already means unhealthy (`cli.py:197`) | Reuse the W6 reader; count trailing consecutive cycle lines with exit in {3,4,5,6,7}; a good cycle (exit 0) resets; alert sink still undecided | Medium: exit 75 and 1 and 2 must be defined as neither bad nor reset; rotated logs can cut the window |
| W9 | No ETag code | Conditional reads in `github.py`; needs live numbers first | Low priority; deferred by its own trigger |
| W10 | Not built | Record observed permission mode in the live-test record; refuse or flag a second approver in `check-config` | Needs a live Orca session |
| W11 | `retry_argv` only printed by `status_report` | Run one retry via `--retry-launch`; `launch.py:75` key paths still UNVERIFIED | High: must never create a second session (FR-21) |
| W12 | `slo_numbers` pure and tested, no production caller | Add a caller (a `status` field or a command), then a dated review entry | Low |
| W13 | No pruning | Prune finished entries above 1 MiB without dropping entries that count toward the in-flight cap | Medium |
| W14 | A deny-list of network types exists (`cycle.py:51`) | Replace by an allow-list of local types (FU-12), waits on per-host facts | Low; the issue text overstates the gap |
| W15 | Runbook partly edited by #851 | Rewrite after the live tests with captured steps | Low, but gated on live tests |

## Cross-cutting

- W6, W8 and W12 share one need: a bounded, tolerant audit-log reader. Build it once, first.
- PR #946 changed `audit.py`, `cycle.py` and `github.py`; re-read them before editing.
- Tests live in `tests/issue_watch/` (`test_cli.py`, `test_slo_helper.py`, `test_cycle.py`, `test_audit.py`).
- Several items (W9, W10, W11, W13, W14, W15) wait on a trigger or a live test; they should not be scheduled as one block.

## Not checked

- The local plan files under `.dev/brainstorms/20261120-pr686-unify/` and `.dev/implement/reference-our-research-a-3463b8ef/`, and the TECHREF line numbers quoted in the issue.
