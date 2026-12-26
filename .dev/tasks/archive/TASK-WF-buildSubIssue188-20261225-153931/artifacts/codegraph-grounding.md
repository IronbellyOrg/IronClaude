# Code grounding for TASK-WF-buildSubIssue188-20261225-153931

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-25T15:44:44Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1670
- access mode: MCP tool `codegraph_status`
- graph tokens: none

## Resolved symbols

Each row was read with the Read tool at the cited lines after it was located.

| Name | Where | Used by the plan for |
|---|---|---|
| `sha256_file(path) -> str` | `src/superclaude/cli/review/decide/eval/runner_env.py:155` | hash of each archive |
| `atomic_write(path, data)` | `src/superclaude/cli/review/decide/eval/runner_env.py:159` | archive files never half-written |
| `write_json_atomic(path, obj)` | `src/superclaude/cli/review/decide/eval/runner_env.py:175` | `frozen/cases.json`, `frozen/snapshots.json` (indent 2, sorted keys, one trailing newline) |
| `seeded(seed, items) -> list[str]` | `src/superclaude/cli/review/decide/eval/runner_env.py:181` | the case draw |
| census logic (ledger lines `start sha=`, `retry n=3 step=open checkpoint=`, `complete`, `halt`, `Ruling`) | `.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py:28-105` | ported into `cases.py` as `census` |
| ignore rule `private/` | `.gitignore:171` | archives never show as files to commit |

Facts measured in this checkout on 2026-12-25 (read-only commands):

- The saved census (`.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.json`) gives 26 eligible cases under the rule of the plan's Task 1 and 22 after a cap of two per package; two packages hold more than two (3 and 5).
- All 22 capped cases are task packages (18 under `.dev/tasks/done/`, 4 under `.dev/tasks/to-do/`); none is under `.dev/implement/`.
- One snapshot tree holds 75,460 files: 75,029 normal, 418 executable, 12 symbolic links and 1 submodule link (mode 160000). Raw size 1,127 MiB; as packed objects 241 MiB. All 115 listed snapshot trees together hold 86,345 distinct file objects, 445 MiB packed.
- Of the third briefs under `.dev/tasks/`, 79 mark their steps with a line `Steps:` and 2 use another spelling (one seen: `steps:`).
- Files in a case's `artifacts/retries/T<id>/` folder include `review-1.md`, `review-2.md`, `attempt-<n>.diff` or `attempt-<n>.md`, `extras-<n>.log` (test and lint output), and the historical `advice-3-*.md`.
- `git version 2.47.3`.

## Dependents

No existing symbol or file is changed by the plan; it only calls the four `runner_env.py` functions above. No dependent needs an update.

## Pre-check

Checked 2026-12-25 with Read, Grep and shell `test -f` (no new readiness check):

- Files the tasks name that must already exist: all six exist (`.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md`, the specification, the design, `enrichment/case-census.py`, `adversarial/adversarial/build_scoring_record.py`, `runner_env.py`).
- Symbols the tasks reuse: `seeded`, `sha256_file`, `atomic_write`, `write_json_atomic` resolve at the cited lines.
- Files the tasks create do not exist yet: the folder `.dev/eval-workspaces/exp-subtract-first/` is absent.
- Dependents of touched symbols that no task names: none (no existing symbol is changed).
- Result: 7 tasks checked, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
