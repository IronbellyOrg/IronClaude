# Batch 42 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

(none)

## Keep (verified legitimate)

All 50 files sit under `tests/`, and pytest collects them by the rule in `pyproject.toml:103-104` (`testpaths = ["tests"]`, `python_files = ["test_*.py"]`), called "pytest discovery" below. Each import target named was confirmed to exist under `src/superclaude/`.

- `tests/pr_submit/test_conflict_scripts.py` — real-git tests of the merge-conflict shell scripts (pytest discovery; target `src/superclaude/pr_submit/conflicts.py`; referenced by: tests/pr_submit/test_pr_open_check.py:17, tests/pr_submit/test_worktree_binding.py:17)
- `tests/pr_submit/test_conflict_sync_protocol.py` — text pins for the merge-conflict skill refs (pytest discovery; targets `src/superclaude/pr_submit/conflicts.py` and `src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md`)
- `tests/pr_submit/test_conflicts_core.py` — pure conflict logic tests (pytest discovery; targets `src/superclaude/pr_submit/conflicts.py`, `recovery.py`; reads `tests/pr_submit/fixtures/merge_tree_conflict.z`)
- `tests/pr_submit/test_contract_setup_diagnosis.py` — contract readiness diagnosis tests (pytest discovery; target `src/superclaude/pr_submit/contract_setup/diagnosis.py`)
- `tests/pr_submit/test_contract_setup_evidence.py` — evidence loading and candidate derivation tests (pytest discovery; targets `contract_setup/evidence.py`, `candidate.py`, `questions.py`)
- `tests/pr_submit/test_contract_setup_pr_submit_integration.py` — missing-contract halt tests (pytest discovery; targets `src/superclaude/pr_submit/detection.py`, `fsm.py`, `contract_setup/diagnosis.py`)
- `tests/pr_submit/test_contract_setup_questions.py` — setup question table tests (pytest discovery; targets `contract_setup/questions.py`, `candidate.py`, `validation.py`)
- `tests/pr_submit/test_contract_setup_validation.py` — candidate validation tests (pytest discovery; targets `contract_setup/validation.py`, `src/superclaude/pr_submit/classifier.py`)
- `tests/pr_submit/test_contract_setup_writer.py` — safe lock-writer tests (pytest discovery; target `src/superclaude/pr_submit/contract_setup/writer.py`)
- `tests/pr_submit/test_cosmos_poll.py` — poll shell adapter tests with a fake `gh` (pytest discovery; target `sc-pr-submit-protocol/scripts/`; referenced by: tests/pr_submit/test_cosmos_protocol.py:16)
- `tests/pr_submit/test_cosmos_protocol.py` — runs the gate code block of SKILL.md (pytest discovery; targets `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `classifier.py`, `severity_router.py`)
- `tests/pr_submit/test_cosmos_review.py` — Augment review lifecycle regressions (pytest discovery; target `src/superclaude/pr_submit/__init__.py`; fixture `tests/pr_submit/fixtures/cosmos-pr266.json`)
- `tests/pr_submit/test_crash_recovery.py` — crash recovery tests (pytest discovery; targets `src/superclaude/pr_submit/recovery.py`, `run_log.py`, `conflicts.py`)
- `tests/pr_submit/test_detection_contract.py` — three-state review classifier tests (pytest discovery; targets `src/superclaude/pr_submit/detection.py`, `src/superclaude/cli/reflect/commands.py:195`)
- `tests/pr_submit/test_edge_cases.py` — edge-case catalog tests (pytest discovery; targets `src/superclaude/pr_submit/fsm.py`, `classifier.py`, `run_log.py`)
- `tests/pr_submit/test_finding_verify.py` — verify-before-fix tests (pytest discovery; targets `src/superclaude/pr_submit/fsm.py`, `models.py`)
- `tests/pr_submit/test_gate_helper_coverage.py` — one test per registered gate helper (pytest discovery; parametrized by name in tests/pr_submit/conftest.py:248)
- `tests/pr_submit/test_gate_helper_differentials.py` — negative and mutation tests for gate helpers (pytest discovery; loaded by path in tests/pr_submit/conftest.py:163)
- `tests/pr_submit/test_idempotency.py` — reply-once and fix-once tests (pytest discovery; targets `src/superclaude/pr_submit/run_log.py`, `models.py`)
- `tests/pr_submit/test_late_inline_comment.py` — late inline comment regression, issue 381 (pytest discovery; fixture `tests/pr_submit/fixtures/cosmos-pr377-late-comment.json`)
- `tests/pr_submit/test_loop_guard.py` — round-limit off-by-one tests (pytest discovery; targets `src/superclaude/pr_submit/loop_guard.py`, `fsm.py`)
- `tests/pr_submit/test_marker_malformed.py` — unreadable review marker tests, issues 382 and 456 (pytest discovery; target `src/superclaude/pr_submit/reviewers.py:468`; three `cosmos-pr*-malformed*` fixtures exist)
- `tests/pr_submit/test_merge_guard.py` — pure merge-guard tests (pytest discovery; target `src/superclaude/pr_submit/merge_guard.py`; referenced by: docs/developer-guide/pr-submit-merge-guard.md:127)
- `tests/pr_submit/test_merge_guard_protocol.py` — text pins for the merge-guard ref (pytest discovery; target `sc-pr-submit-protocol/refs/merge-guard.md`; referenced by: docs/developer-guide/pr-submit-merge-guard.md:3)
- `tests/pr_submit/test_merge_guard_scenarios.py` — merge-guard scenarios over a real run log (pytest discovery; targets `merge_guard.py`, `ci.py`, `reviewers.py`; referenced by: docs/testing/release/G06-pr-git-closeout.md:387)
- `tests/pr_submit/test_monitor_arm.py` — monitor arming tests (pytest discovery; target `src/superclaude/pr_submit/fsm.py`)
- `tests/pr_submit/test_open_bot_threads.py` — unclosed bot thread tests, issue 1047 (pytest discovery; target `src/superclaude/pr_submit/reviewers.py:290`)
- `tests/pr_submit/test_planted_instruction.py` — planted-instruction safety test (pytest discovery; target `src/superclaude/pr_submit/fsm.py`; referenced by: docs/testing/release/XC-cross-cutting.md:243)
- `tests/pr_submit/test_pr_open_check.py` — open check before a fix push, issue 1153 (pytest discovery; targets `fsm.py`, `sc-pr-submit-protocol/refs/conflict-mechanical.md`)
- `tests/pr_submit/test_pre_pr_checks.py` — pre-PR repo target checks (pytest discovery; targets `src/superclaude/pr_submit/fsm.py`, `conflicts.py`; named in the project CLAUDE.md fork rule)
- `tests/pr_submit/test_rate_limit.py` — backoff arithmetic tests (pytest discovery; target `src/superclaude/pr_submit/fsm.py`)
- `tests/pr_submit/test_reply_resolve.py` — reply, resolve and terminate tests (pytest discovery; targets `src/superclaude/pr_submit/fsm.py`, `models.py`)
- `tests/pr_submit/test_review_retrigger.py` — re-review trigger tests (pytest discovery; targets `src/superclaude/pr_submit/fsm.py`, `models.py`)
- `tests/pr_submit/test_run_log.py` — run-log format tests (pytest discovery; targets `src/superclaude/pr_submit/run_log.py`, `fsm.py`, `conflicts.py`)
- `tests/pr_submit/test_set_draft_state.py` — draft-state script tests with a fake `gh` (pytest discovery; target `scripts/set-draft-state.sh`; referenced by: tests/pr_submit/test_merge_guard_scenarios.py:43)
- `tests/pr_submit/test_setup_questions_resolution.py` — syntax-tree check of question field names (pytest discovery; targets `contract_setup/questions.py`, `evidence.py`)
- `tests/pr_submit/test_severity_router.py` — severity routing tests (pytest discovery; targets `src/superclaude/pr_submit/severity_router.py`, `fsm.py`)
- `tests/pr_submit/test_silence.py` — no-reviewer-activity tests (pytest discovery; targets `src/superclaude/pr_submit/fsm.py`, `models.py`; fixture `tests/pr_submit/fixtures/silence-empty.json`)
- `tests/pr_submit/test_skill_parse.py` — command flag parsing tests (pytest discovery; target `src/superclaude/pr_submit/fsm.py`)
- `tests/pr_submit/test_static_grep.py` — repo-pin and purity scans (pytest discovery; referenced by: tests/skills/test_release_testing_baselines.py:23, docs/developer-guide/test-suite-and-ci.md:45)
- `tests/pr_submit/test_timeout.py` — timeout and backoff tests (pytest discovery; targets `src/superclaude/pr_submit/fsm.py`, `models.py`)
- `tests/pr_submit/test_troubleshoot_seed.py` — troubleshoot seeding and batching tests (pytest discovery; target `src/superclaude/pr_submit/fsm.py`)
- `tests/pr_submit/test_validated_not_verified.py` — validated-but-drifted audit test (pytest discovery; target `src/superclaude/pr_submit/fsm.py:399`; fixture `tests/pr_submit/fixtures/behavioral-drift.json`)
- `tests/pr_submit/test_validation_gate.py` — validation gate tests (pytest discovery; target `src/superclaude/pr_submit/fsm.py`; referenced by: docs/reference/complexity-consumer-inventory.md:342)
- `tests/pr_submit/test_worktree_binding.py` — `--worktree` head binding tests, issue 1366 (pytest discovery; target `src/superclaude/pr_submit/fsm.py:722`)
- `tests/pr_submit/test_worktree_protocol.py` — text pins for the `--worktree` option (pytest discovery; targets `src/superclaude/commands/pr-submit.md`, `sc-pr-submit-protocol/SKILL.md`)
- `tests/pr_submit/test_worktree_scripts.py` — conflict scripts on a linked worktree (pytest discovery; targets `probe-merge.sh`, `finish-merge.sh`, `collect-conflict-evidence.sh`)
- `tests/recommend/__init__.py` — empty package marker (loaded by convention; the folder holds 9 live `test_*.py` files)
- `tests/recommend/conftest.py` — temporary cache and events path fixtures (loaded by pytest convention for `tests/recommend/`)
- `tests/recommend/test_best_model.py` — best-model tier selection tests (pytest discovery; target `src/superclaude/cli/recommend/best_model.py:77`)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: I read the first 35-40 lines of every file (`tests/recommend/__init__.py` is empty). Import targets were checked by file listing of `src/superclaude/pr_submit/` and `src/superclaude/skills/sc-pr-submit-protocol/`, plus six spot-checked function definitions; I did not confirm every imported symbol name, and I ran no tests. Wiring check: grep for `Optional[Callable]`, `Callable | None` and `*_REGISTRY|_DISPATCH|_HANDLERS|_ROUTER|_BUILDERS` in `tests/pr_submit/*.py` and `tests/recommend/*.py` returned 0 matches, and no file is in a provider folder. Not checked: whether `tests/pr_submit/test_codex_security_review.py` (imported at tests/pr_submit/test_merge_guard_scenarios.py:41, outside this batch) exists.

## Summary

- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
