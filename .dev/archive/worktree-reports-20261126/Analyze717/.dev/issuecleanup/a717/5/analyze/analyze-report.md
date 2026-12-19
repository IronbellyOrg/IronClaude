# /sc:analyze report: src/superclaude/cli/issue_watch (architecture, quick)

Codegraph: index_state=fresh, checked_at=2026-11-24T21:04:49Z; degraded: none (status read once; at quick depth the lookups were done with Grep and Read, no graph row is cited)

Scope: the watcher package for issues 821 (W13 store size bound), 822 (W14 local-disk check), 823 (W15 runbook). 6,965 lines in 15 modules. Master commit at start: f2894fc44.

## Architecture facts (each confirmed by Grep or Read)

| # | Finding | Evidence |
|---|---|---|
| A1 | The dispatch store has six entry states and no size bound or pruning of finished entries. | `src/superclaude/cli/issue_watch/record.py:34-37` (states), `record.py:370-378` (save writes whole file), `record.py:706-720` (`reset_entry` is the only remover, abandoned/unknown only); no `MiB`/1048576 hit in the package except the approvers file cap (`cycle.py:78`) and audit rotation (`audit.py:108`). |
| A2 | The in-flight count reads `pending`/`launched`/`unknown` entries; an unreadable store counts as open. | `src/superclaude/cli/issue_watch/dispatch.py:103`, `dispatch.py:223-238`. |
| A3 | The day cap counts `consumed_at` of entries plus `consumed_log`; pruning an entry must keep its time. | `record.py:699-703`, `record.py:717-720`. |
| A4 | `check-config` already refuses a `state_dir` on a network filesystem (deny-list from `/proc/self/mountinfo`). It does not look at non-persistent types such as tmpfs. | `cycle.py:49-52`, `cycle.py:149-183`, `cycle.py:293-295`; `cli.py:200-213`; tests `tests/issue_watch/test_cycle.py:396-422`, `tests/issue_watch/test_cli.py:483`. |
| A5 | Runbook `docs/designs/issue-watcher-setup.md` (713 lines) still holds the hand-step rollout (sections 7, 8, 14, 16) next to section 17, the automatic path; it lists FU-11 and FU-12 as not built. | `issue-watcher-setup.md:678-679`, `:685-699`, `:701-713`. |
| A6 | No live-test record file exists. | `docs/designs/issue-watcher-live-test.md` is absent (ls). |

## Severity-rated observations

- Medium: W13 as written ("trim finished entries") conflicts with at-most-once. A `claimed`/`failed`/`abandoned` entry is also the memory that stops a second launch for that issue; trimming one for a still-open approved issue allows a relaunch.
- Low: W14 is half built. The network half exists; only "non-persistent" is open, and its own source says it waits on per-host facts.
- Low: W15 depends on a live test (S17) that the closed rollout issue 450 replaced with automatic first-run checks, so its "after S17" gate has no clear referent.

## Recommendations
See the three findings files next to this folder: `../821/findings.md`, `../822/findings.md`, `../823/findings.md`.

No source was modified. Nothing was pushed, committed or staged.
