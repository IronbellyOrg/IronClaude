# Codegraph grounding: TASK-WF-issueSummary-20261203-223214

## Run state

- index_state: stale
- checked_at: 2026-12-03T22:37:01Z
- worktree_root: the repository root printed by `git rev-parse --show-toplevel` (the issue-787 worktree)
- projectPath: same as worktree_root
- access: none (floor: Glob, Grep, Read)
- degraded: graph:stale
- Reason: `codegraph init --yes` for this worktree was still running when the check ran (pgrep showed it; polled about 55 s, over the 60 s guide wait in effect). `codegraph_status` was skipped as the guide requires. No graph lookup was made; every row below comes from Grep and Read.

## Resolved symbols

| Symbol or file | Where (checked by Read) |
|---|---|
| `_skill_md`, `_section`, `_files` | `tests/skills/test_coordinator_protocol.py` lines 47, 51, 57 |
| `check_codes` | `tests/skills/test_coordinator_protocol.py` line 195 (reads SKILL.md plus `_files`) |
| `check_text_rules` | `tests/skills/test_coordinator_protocol.py` line 229 |
| `copy` fixture, `_edit_skill` | `tests/skills/test_coordinator_protocol.py` lines 287, 294 |
| `## Waves` table, `## Stub-first output files` heading | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` lines 53 and 72 |
| loader command line | `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` line 17 |
| coordinator `worker-start` use | `SKILL.md` line 61, `refs/start-worker.md` line 6 |
| partial command to reword | `refs/watch.md` line 6 |

## Dependents

| Changed item | Dependent that must keep working | Confirmed by |
|---|---|---|
| new section in `SKILL.md` | `check_boundaries` in `tests/commands/test_coordinator_command.py` (Will Do and Will Not Do bullets must equal the command's), so no bullet is added | Read, line 83 |
| new section in `SKILL.md` | `check_ordering` and `test_moving_the_wave_0_step_after_the_wave_table_fails_ordering` in `tests/skills/test_coordinator_startup_contract.py` (no dispatch verb before the Wave 0 heading; `text.index("## Waves")`) | Read, lines 50 and 157 |
| new section in `SKILL.md` | `check_file_table`, `check_wave_table`, `check_skill_md` (under 200 lines), `check_text_rules` in `tests/skills/test_coordinator_protocol.py` | Read |
| edit to `refs/watch.md` | `check_refs` (25-line cap, "Scaffolding", owning issue, template line) | Read, lines 146 to 168 |
| scanner reading the loader | `tests/skills/test_coordinator_guide_load.py` (asserts exactly one `orca skills get orchestration` in the loader; the loader is not edited) | Grep, line 81 |

## Pre-check

- Files named by the tasks exist: SKILL.md, `refs/watch.md`, `refs/start-worker.md`, `scripts/load-guide.sh`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_startup_contract.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/commands/test_coordinator_command.py`, `src/superclaude/core/WORKER-CONTRACT.md`.
- Symbols named by the tasks resolve (table above). `make sync-dev` and `make verify-sync` exist in the Makefile (lines 109 and 166).
- Dependents of the touched symbols that no task names: none found. `tests/skills/test_coordinator_return_contract.py` reads the same skill directory; Task 5 runs it. No plugin mirror of the coordinator skill exists under `plugins/` (Glob found none).
- Unverified: the exact set of orchestration verbs `orca` accepts (no `orca` binary was run); the plan therefore lists only the two commands the skill already names.
