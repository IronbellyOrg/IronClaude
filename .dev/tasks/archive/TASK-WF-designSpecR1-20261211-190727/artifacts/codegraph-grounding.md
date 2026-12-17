# Codegraph grounding: TASK-WF-designSpecR1-20261211-190727

This package regenerates `TASK-WF-designSpec-20261211-171521` (archived). The readiness check is once per run and is not repeated here: the record below is the one of the first plan, carried over unchanged.

## Run state

- index_state: fresh
- checked_at: 2026-12-11T17:23:15Z (last check of this run; earlier checks 17:05:34Z and 17:17:16Z all fresh, "Changes since index: 0")
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1047
- access: mcp (lookup tools listed)
- tokens: none (no `graph:*` degradation)
- Lookups made while writing revision 1: none new. Every line number in the plan comes from the review findings (each re-read by the review's evidence validator) or from the first plan's reads, and the plan tells the executor to re-locate each by quoted text.

## Resolved symbols

Unchanged from the first plan (`.dev/tasks/archive/TASK-WF-designSpec-20261211-171521/artifacts/codegraph-grounding.md`, section "Resolved symbols"). Added by revision 1, each confirmed by a read-only `grep` on 2026-12-11:

| Symbol | Where | Note |
|---|---|---|
| `test_fold_state_is_plain_data` | `tests/pr_submit/test_merge_guard.py:459` | must pass after the fold gains six fields (Task 1) |
| `test_a_draft_guard_unavailable_halt_reports_unavailable` | `tests/pr_submit/test_merge_guard_protocol.py:338` (assertion at `:344`, value `"released"`) | flipped in Task 1 |
| `READ_FIELDS`, `TO_FIELDS` | `tests/pr_submit/test_set_draft_state.py:167`, `:177` | whole-dict assertions at `:187`, `:220`, `:234`, `:308`; updated in Task 4 |
| `Guarded.release`, `Guarded.decide_resume`, `full_cycle` | `tests/pr_submit/test_merge_guard_scenarios.py:268`, `:320`, `:382` | `release` calls `release_decision` at `:279`; removed in Task 11, `resume_run` added in Task 5 |
| `# --- release_decision` heading | `tests/pr_submit/test_merge_guard.py:825` | replaced in Task 11 |

## Dependents

Unchanged from the first plan except for these additions found by the review (read, not graph rows):

| Symbol or text | Dependent | Task that handles it |
|---|---|---|
| `guard_status(None, "draft", 3)` returning `released` | `tests/pr_submit/test_merge_guard_scenarios.py` lines 633 and 954; `tests/pr_submit/test_merge_guard_protocol.py` line 344 and docstring lines 339 to 340 | Task 1 |
| `set-draft-state.sh` whole-line write-verb keys | `tests/skills/test_worker_contract.py` lines 3717, 3733, 3741 (line 94 of the script, key 3725, stays byte-identical) | Task 4 |
| `SKILL.md` plan-gate bullet | `tests/skills/test_worker_contract.py:2975`; `tests/pr_submit/test_pre_pr_checks.py` lines 282, 302, 303 | Task 9 |
| `SKILL.md` Wave 8 bullet fragments | `tests/pr_submit/test_conflict_sync_protocol.py:413`; `tests/pr_submit/test_static_grep.py:670`; key at `tests/skills/test_worker_contract.py:2999` | Task 9 |
| `Guarded.release`, old `decide_resume`, direct `release_decision` call, rebind-test legs at lines 971, 984 to 986, 995, 1000 | `tests/pr_submit/test_merge_guard_scenarios.py` | Task 11 |

## Pre-check

Run 2026-12-11 after the gate passed, read-only (Bash `grep`, `ls`, `test -e`); no new readiness check.

- Test names: all 62 backticked `test_*` names in the plan resolve to a `def` under `tests/`.
- Files: all 30 repo-path strings the plan puts in backticks exist, except `scripts/retrigger-review.sh` (package-relative: it exists at `src/superclaude/skills/sc-pr-submit-protocol/scripts/retrigger-review.sh`) and the pattern text `src/superclaude/...`.
- Not checked: whether issues 1153, 956 and 618 landed after 2026-12-11T19:06Z (Task 1 records it); whether the CI-fix loop is bounded in code (Task 7 records it); the current line numbers of the pinned lines named above (the tasks say to re-locate by text).
- `graph:*` notes: none.
