# Codegraph grounding

## Run state

- index_state: not fresh (a `codegraph.js init/index` process, pid 1449984, was running at 2026-12-01T08:30Z)
- checked_at: 2026-12-01T08:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1013
- access: Grep, Glob, Read
- token: graph:stale (floor used; no codegraph lookup was made)

## Resolved symbols

- `DAY_CAP` at `src/superclaude/cli/issue_watch/cycle.py:36` (only definition)
- `_day_cap_reached` at `src/superclaude/cli/issue_watch/cycle.py:943`
- `DAY_CAP_WINDOW` at `src/superclaude/cli/issue_watch/record.py:478`; `day_cap_count` at `record.py:734`
- tests: `_day_cap_entries` `tests/issue_watch/test_cycle.py:3141`; dry-run test `:4391`; `test_acceptance_property` `:4638`; rearm tests `:5546`, `:5560`; `test_fifty_cycles` bound `:4626`
- `tests/issue_watch/test_record.py`: comment `:1596`, test name `:1632`

## Dependents

- Grep of `DAY_CAP` in `tests/` finds no test that imports the constant by name; cap-bound tests seed entries through `_day_cap_entries`, so they depend on the value 6 implicitly (Tasks 2 to 4).
- `test_cli.py`, `test_audit.py`, `test_slo_helper.py` mention `day_cap` only as a reason string or a count of 2; they do not depend on the ceiling.
- Docs with a cap number: technical reference `:1742`; `issue-watcher.md` `:380,507,794,823`; setup `:215,234,366,443`; status-pipelines `:149`. Line 507 of `issue-watcher.md` is not in the source summary's list; Task 7 covers it.

## Pre-check

Every file the nine tasks name exists; every symbol resolves at the lines above; one dependent (`issue-watcher.md:507`) is covered by a task although the source summary omits it.
