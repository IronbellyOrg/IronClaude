# Codegraph grounding (issue 1671, part 02)

## Run state

- index_state: fresh
- checked_at: 2026-12-26T23:49:10Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671
- access: mcp (`codegraph_status`: 7,147 files indexed, 0 added, 0 modified, 0 removed since the index)
- Note: one readiness check per run; this package is the regeneration of `TASK-WF-part02Request-20261226-234903` in the same run, so the check of 2026-12-26 stands and was not repeated.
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

Done with a script and Read on 2026-12-27 for the regenerated plan (no new readiness check).

- The 9 files of the folder the plan builds on exist: `ftd/difflines.py`, `ftd/formats.py`, `ftd/trim.py`, `ftd/casecheck.py`, `README.md`, `SPEC.md`, `tests/test_difflines.py`, `tests/test_candidates.py`, `tests/test_casecheck_case.py`.
- The 11 files the plan creates do not exist yet: `ftd/numbered_diff.py`, `ftd/arm_a_prompt.py`, `ftd/reply.py`, `ftd/grade.py`, `prompts/arm_a.txt`, `LEFT-OUT-RULES.md`, `tests/test_numbered_diff.py`, `tests/test_arm_a_prompt.py`, `tests/test_reply.py`, `tests/test_grade.py`, `tests/test_arm_a_purity.py`.
- Lines 321 and 352 of the live file are each three backticks.
- `SPEC.md` has 481 lines; lines 3 and 96 name the model families the model-name test of Task 5 lists, and line 463 holds the sentence plan decision 12 reads.
- Dependents of `difflines.read_diff` are unchanged from the first plan's check: `ftd/casecheck.py:81`, `tests/test_candidates.py:158` and `:192`, `tests/test_difflines.py`; all are named in Task 1.
- Dependents no task names: none found.
- Count: 5 tasks checked, 0 missing files among those that must exist, 0 unnamed dependents.
