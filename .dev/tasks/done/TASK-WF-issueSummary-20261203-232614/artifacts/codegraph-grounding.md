# Codegraph grounding: TASK-WF-issueSummary-20261203-232614

Carried over from the superseded package TASK-WF-issueSummary-20261203-223214 (its copy is in `.dev/tasks/archive/TASK-WF-issueSummary-20261203-223214/artifacts/codegraph-grounding.md`). The repair changed only acceptance wording (see `plan.diff`), so the rows below still hold.

## Run state

- index_state: stale
- checked_at: 2026-12-03T22:37:01Z
- access: none (floor: Glob, Grep, Read)
- degraded: graph:stale
- Reason: `codegraph init --yes` for this worktree was still running when the check ran, so `codegraph_status` was skipped as the guide requires. No graph lookup was made; every row below comes from Grep and Read.

## Resolved symbols

| Symbol or file | Where (checked by Read) |
|---|---|
| `_skill_md`, `_section`, `_files` | `tests/skills/test_coordinator_protocol.py` lines 47, 51, 57 |
| `check_codes`, `check_text_rules` | `tests/skills/test_coordinator_protocol.py` lines 195, 229 |
| `copy` fixture, `_edit_skill` | `tests/skills/test_coordinator_protocol.py` lines 287, 294 |
| `## Waves` table, `## Stub-first output files` heading | `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` lines 53 and 72 |
| loader command line | `src/superclaude/skills/sc-coordinator-protocol/scripts/load-guide.sh` line 17 |
| coordinator `worker-start` use | `SKILL.md` line 61, `refs/start-worker.md` line 6 |
| partial command to reword | `refs/watch.md` line 6 |
| Will Not Do bullet "Interrupt a worker" | `SKILL.md` line 105 (required by `check_text_rules`, equal to the command's bullet per `check_boundaries`) |

## Dependents

| Changed item | Dependent that must keep working | Confirmed by |
|---|---|---|
| new section in `SKILL.md` | `check_boundaries` in `tests/commands/test_coordinator_command.py` (no bullet is added) | Read, line 83 |
| new section in `SKILL.md` | `check_ordering` in `tests/skills/test_coordinator_startup_contract.py` | Read, lines 50 and 157 |
| new section in `SKILL.md` | `check_file_table`, `check_wave_table`, `check_skill_md`, `check_text_rules` | Read |
| edit to `refs/watch.md` | `check_refs` (25-line cap, "Scaffolding", owning issue, template line) | Read, lines 146 to 168 |
| scanner reading the loader | `tests/skills/test_coordinator_guide_load.py` (loader is not edited) | Grep, line 81 |

## Pre-check

- Files and symbols named by the tasks exist; `make sync-dev` and `make verify-sync` exist (Makefile lines 109 and 166).
- Dependents no task names (found by the review, not yet in the plan, follow-up N3): `tests/skills/test_primitive_dual_surface_lookup.py` and `tests/skills/test_worker_contract.py` also read skill text.
- Unverified: the exact set of orchestration verbs `orca` accepts (no `orca` binary was run).
