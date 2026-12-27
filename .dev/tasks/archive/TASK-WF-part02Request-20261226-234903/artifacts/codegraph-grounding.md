# Codegraph grounding (issue 1671, part 02)

## Run state

- index_state: fresh
- checked_at: 2026-12-26T23:49:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- access: mcp (`codegraph_status`: 7,147 files indexed, 0 added, 0 modified, 0 removed since the index)
- Note: the experiment folder lies under `.dev/`; whether the index holds its files was not relied on. Every file the plan names was Read in full, and its users were found with Grep.

## Resolved symbols

| Name in the source | Where it is (Read) |
|---|---|
| `difflines.read_diff`, `DiffError`, `Lines` | `.dev/eval-workspaces/exp-find-then-disprove/ftd/difflines.py:13-84` |
| `formats._FINDING`, `_PLACE_OF_FINDING`, `_line`, `_ANSWERS`, `validate` | `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:69-81`, `:190-209`, `:342-349` |
| `formats._CALL` (`requested_model`, `served_model`) | `.dev/eval-workspaces/exp-find-then-disprove/ftd/formats.py:250-264` |
| `trim.trim` (the layout of `task.md`) | `.dev/eval-workspaces/exp-find-then-disprove/ftd/trim.py:49-93` |
| `casecheck.has_criterion` | `.dev/eval-workspaces/exp-find-then-disprove/ftd/casecheck.py:100` |
| the live reviewer prompt | `src/superclaude/skills/sc-implement-protocol/refs/qa.md:322-351` (fences on 321 and 352) |
| the live grading rules | `src/superclaude/skills/sc-implement-protocol/refs/qa.md:35-93`, `:104-130`, `:162-172` |

## Dependents

- `difflines.read_diff` is called by `ftd/casecheck.py:81` and by `tests/test_candidates.py:158` and `:192`; `tests/test_difflines.py` tests it. Task 1 moves its line walk into one shared function; these callers and tests must keep working unchanged.
- `tests/test_candidates.py:238` lists files that must not import `subprocess`; `ftd/difflines.py` is among them.
- `ftd/formats.py` is not changed by this plan.

## Pre-check

Done with Grep and Read on 2026-12-26 (no new readiness check).

- Task 1: `ftd/difflines.py` exists (84 lines; `read_diff` at 40-84); `ftd/numbered_diff.py` and `tests/test_numbered_diff.py` do not exist yet. Dependents of `read_diff`: `ftd/casecheck.py:81`, `tests/test_candidates.py:158` and `:192`, `tests/test_difflines.py`; all are named in the task.
- Task 2: `prompts/`, `ftd/arm_a_prompt.py` and `tests/test_arm_a_prompt.py` do not exist yet; the live file exists and its lines 321 and 352 are fences; `ftd/trim.py:83-91` writes the layout the task names.
- Task 3: `ftd/reply.py` and `tests/test_reply.py` do not exist yet; `formats.validate` is at `ftd/formats.py:342-349` and the finding format at `:190-209`.
- Task 4: `ftd/grade.py` and `tests/test_grade.py` do not exist yet.
- Task 5: `README.md` exists (32 lines) and holds the sentence about part 02; `LEFT-OUT-RULES.md` and `tests/test_arm_a_purity.py` do not exist yet; every line range of the live file the task names was Read.
- Dependents no task names: none found.
- Count: 5 tasks checked, 0 missing files among those that must exist, 0 unnamed dependents.
