# Codegraph grounding: TASK-WF-designSpec-20261211-171521

## Run state

- index_state: fresh
- checked_at: 2026-12-11T17:17:16Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1047
- projectPath passed on every call: /home/coder/workspaces/worktrees/IronClaude/issue-1047
- access: mcp (lookup tools listed)
- tokens: none (no `graph:*` degradation); `codegraph_files` was not used (area overview not needed, the source names its files)
- Status answer: 5296 files, 74500 nodes, "Changes since index: 0 added, 0 modified, 0 removed"

## Resolved symbols

Resolved with `codegraph_node {file, symbolsOnly:true}` for `src/superclaude/pr_submit/merge_guard.py`, then each definition range was read with Read (lines below are from that Read, not from the graph row).

| Symbol | Where (Read) | Note |
|---|---|---|
| `REQUESTED`, `SETTLED` | `merge_guard.py:31-32` | event names, equal to `EventType` values (a test pins this) |
| `_CYCLE_KINDS`, `_MIN_ORDINAL` | `merge_guard.py:41-42` | `("fix", "ci")` and 3 |
| `Phase`, `GuardAction`, `GuardRead`, `GuardDecision` | `merge_guard.py:59`, `:69`, `:87`, `:100` | `GuardAction` gets one new member |
| `fix_cycle_id`, `next_cycle_number` | `merge_guard.py:118`, `:131` | unchanged; `fix_cycle_id` cannot mint `run` |
| `_new_record`, `fold_draft_guard`, `_fold_requested`, `_fold_settled` | `merge_guard.py:159`, `:174`, `:203`, `:229` | the fold gains six fields |
| `pending_requests`, `held_cycle_published` | `merge_guard.py:289`, `:309` | unchanged |
| `guard_status`, `classify_toggles`, `_inert` | `merge_guard.py:339`, `:370`, `:404` | `guard_status` changes for `None` |
| `engage_decision` | `merge_guard.py:414-455` | rows 6 and 7 change, row 6a added |
| `release_decision` | `merge_guard.py:458-497` | removed |
| `_reconcile`, `resume_decision` | `merge_guard.py:500`, `:528` | new `created_draft` case; rows 3a, 3b; row 4 calls the checkpoint |
| `__all__` | `merge_guard.py:585-605` | updated |
| `RunLog.rebuild_state` | `src/superclaude/pr_submit/run_log.py:168-360` | `rereview_requested` count fold at `:251-257`; guard fold call at `:359` |
| `pending_retriggers`, `retrigger_phrase` | `src/superclaude/pr_submit/reviewers.py:443`, `:63` | reused for the initial triggers |
| `RoundCounter`, `should_halt` | `src/superclaude/pr_submit/loop_guard.py:40`, `:23` | unchanged |
| `classify_checks` | `src/superclaude/pr_submit/ci.py:25` | unchanged; used for the CI proof |
| `is_conflict_cycle`, `CONFLICT_CYCLE_PREFIXES` | `src/superclaude/pr_submit/conflicts.py:1266`, `:46` | `run` is not a conflict prefix |

## Dependents

Caller rows give the caller's definition line (`resolution: def-line`); a row becomes a named call site only where the Read below confirms it.

| Symbol | Dependents found (shown/total) | Resolution |
|---|---|---|
| `release_decision` | 5/5: `tests/pr_submit/test_merge_guard.py:828`, `tests/pr_submit/test_merge_guard_scenarios.py:268`, `merge_guard.py:528` (inside `resume_decision`), `src/superclaude/pr_submit/__init__.py` (import), `.dev/issues/1102/evidence/run2/helper-guard.py:62` (scratch file, accepted breakage) | def-line; the `resume_decision` call site was read at `merge_guard.py:563` |
| `resume_decision` | 5/5: `tests/pr_submit/test_merge_guard.py:940`, `:1122`, `tests/pr_submit/test_merge_guard_protocol.py:271`, `tests/pr_submit/test_merge_guard_scenarios.py:320`, `__init__.py` (import) | def-line |
| `engage_decision` | 6/6: `tests/pr_submit/test_merge_guard.py:720`, `:1257`, `tests/pr_submit/test_merge_guard_protocol.py:299`, `tests/pr_submit/test_merge_guard_scenarios.py:194`, `.dev/issues/1102/evidence/run2/helper-guard.py:56`, `__init__.py` (import) | def-line |
| `guard_status` | 10/10: tests in `test_merge_guard.py` (`:439`, `:501`, `:505`), `test_merge_guard_protocol.py:338`, `test_merge_guard_scenarios.py` (`:300`, `:394`, `:606`, `:930`), `helper-guard.py:1`, `__init__.py` (import) | def-line |
| `fold_draft_guard` | 20/20: 15 tests and helpers in `tests/pr_submit/test_merge_guard*.py`, `run_log.py` `rebuild_state` (call site read at `run_log.py:359`), `__init__.py` | call-site-verified for `rebuild_state` |
| `held_cycle_published` | 4/4: `test_merge_guard.py:543`, `:1243`, `test_merge_guard_scenarios.py:311`, `__init__.py` | def-line |
| `pending_retriggers` | 5/5: `tests/pr_submit/test_codex_reviews.py:464`, `__init__.py`, two scratch scripts under `.dev/` | def-line |

Prose dependents (not graph-indexed; Markdown is not indexed): `SKILL.md:241`, `:266`, `:270`, `:298-315`; `refs/merge-guard.md` whole file; `refs/review-retrigger.md:101`; `refs/loop-guard.md:40`, `:127`; `refs/state-machine.md:189`; `src/superclaude/commands/pr-submit.md:83-94`; `docs/user-guide/commands.md:517`; `docs/user-guide/flags.md:184`. Read during the design run: `SKILL.md:236-335`, all of `refs/merge-guard.md`, `refs/review-retrigger.md:90-110`, `refs/state-machine.md:138-198`, `src/superclaude/commands/pr-submit.md:76-99`, the `docs/user-guide/flags.md:184` row. Not read: `refs/loop-guard.md:40` and `:127` and the long `docs/user-guide/commands.md:517` line (both cited from the merged requirements; the tasks say to re-locate and read before editing).

## Pre-check

Run 2026-12-11 after the gate passed, read-only (Bash `test -f` and `grep`, plus one Read of `tests/pr_submit/test_static_grep.py:1-110`); no new readiness check.

- Files named by the tasks: all 21 checked exist (source modules, helper script, SKILL.md and five refs, the command file, two user guides, six test files).
- Test names the tasks tell the executor to rewrite or replace: the six in `test_merge_guard.py` and the protocol file, all 14 scenario tests and every protocol-pin test named in Tasks 8 to 10 resolve by `def` name. `fake_gh` (line 30), `class Guarded` (line 43), `ready_calls` (line 358) and `full_cycle` (line 382) exist in `tests/pr_submit/test_merge_guard_scenarios.py`.
- Dependents no task named at first, now handled: `tests/pr_submit/test_static_grep.py` (puts `merge_guard.py`, `refs/state-machine.md` and `refs/loop-guard.md` in a zero `gh` and `git` token set; added to the plan Constraints and to Task 10) and `tests/pr_submit/test_skill_parse.py` (tests the `--merge-guard` default and choices only; no change needed).
- Dependents named by no task and accepted: the scratch files `.dev/issues/1102/evidence/run2/helper-guard.py` and `helper-retrigger.py` (call `release_decision` and `engage_decision` with old signatures) and `.dev/tasks/done/TASK-WF-implementTheDesi-20261031-182028/artifacts/t9-check.py`.
- Not checked: `refs/loop-guard.md` lines 40 and 127, `docs/user-guide/commands.md:517` content; whether issues 1153, 956 and 618 landed; whether the CI-fix loop is bounded in code (Task 7 tests a CI-fix path and the implementer reads `fsm.py` and `ci.py` for it).
- `graph:*` notes: none.
