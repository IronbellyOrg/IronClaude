# Validation Report — Pass 1 (sample group 4)

**Date**: 2026-12-25
**Findings validated**: 50 / 50 sampled (batches 31-40)
**Sample rate**: 10% (as set by the orchestrator's sampling; I did not recount the batch totals)

## Validation Results

### Finding 1: `tests/ci_support/test_quiet_run.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `pyproject.toml:107` is the `addopts` line, and the test copies `pyproject.toml` at line 34.
- **Check 2 (Content)**: PASS — the docstring and body check that a run without `-v` still names each failed test.
- **Check 3 (Classification)**: PASS — in `tests/`, matches `test_*.py`, and its input exists.
- **Check 4 (Evidence)**: PASS — specific and reproducible.
- **Overall**: CONFIRMED

### Finding 2: `tests/cli/eval/conftest.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `allowlisted_output_dir` is used at `tests/cli/eval/test_coverage_gate_integration.py:242` (also `test_eval_run.py:245`).
- **Check 2 (Content)**: PASS — the fixture is defined at line 32.
- **Check 3 (Classification)**: PASS — conftest loaded by convention and in active use.
- **Check 4 (Evidence)**: PASS — exact `path:line` given.
- **Overall**: CONFIRMED

### Finding 3: `tests/cli/eval/test_artifact_layout.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — the import of `superclaude.cli.eval.artifact_layout` is at line 26 and the module exists.
- **Check 2 (Content)**: PASS — tests the eval run folder layout.
- **Check 3 (Classification)**: PASS — live test of a live module.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 4: `tests/cli/eval/test_coverage_gate.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — imports of `commands` and `coverage` are at lines 19-21 and both modules exist.
- **Check 2 (Content)**: PASS — unit tests of the hook coverage gate.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 5: `tests/audit/test_validation.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `superclaude.cli.audit.validation` is imported at line 9 and `src/superclaude/cli/audit/validation.py` exists.
- **Check 2 (Content)**: PASS — tests the 10% stratified consistency pass.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 6: `tests/cli/eval/test_pty_lifecycle.py`
- **Original classification**: REVIEW (wiring)
- **Check 1 (Grep)**: PASS — imports sit at lines 44-55 and the `deploy_hooks ... | None = None` parameter is at line 308.
- **Check 2 (Content)**: PASS — integration test of PtyDriver plus EvalRunner.
- **Check 3 (Classification)**: PASS — REVIEW is defensible, though line 321 shows the parameter is passed on with a no-op default, so the file is live.
- **Check 4 (Evidence)**: PASS — Check 5: no DELETE, and the open wiring link is stated as "needs verification" rather than claimed.
- **Overall**: CONFIRMED

### Finding 7: `tests/cli/eval/test_runner_class.py`
- **Original classification**: REVIEW (wiring)
- **Check 1 (Grep)**: PASS — imports at lines 29-40 and `deploy_hooks` at line 194.
- **Check 2 (Content)**: PASS — tests the `EvalRunner` class.
- **Check 3 (Classification)**: PASS — REVIEW is defensible; line 208 passes the parameter on, so the file is live.
- **Check 4 (Evidence)**: PASS — Check 5: no DELETE, open link stated.
- **Overall**: CONFIRMED

### Finding 8: `tests/cli/eval/test_hard_guard_real_home.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/cli/eval/isolation.py:592` names `test_hard_guard_real_home.py`.
- **Check 2 (Content)**: PASS — tests the refusal to use the real `~/.claude/`.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — exact reference.
- **Overall**: CONFIRMED

### Finding 9: `tests/cli/eval/test_exit_codes.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/cli/eval/commands.py:570` names the test file.
- **Check 2 (Content)**: FAIL — only one of three skip guards is stale (the six names at lines 104-111 exist at `commands.py:576-1487`); the guard at line 224 is live because `_build_expects_from_spec` exists nowhere under `src/superclaude/cli/eval`, and the guard at line 391 is live because `commands.py:1408` still returns `_NullLifecycleExecutor`.
- **Check 3 (Classification)**: PASS — KEEP is correct.
- **Check 4 (Evidence)**: PASS — reference is reproducible.
- **Overall**: DISCREPANCY
- **Discrepancy type**: LAZY (the note overstates; the classification stands)

### Finding 10: `tests/cli/eval/test_describe.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `docs/eval/validation-commands.md:17` names the test file.
- **Check 2 (Content)**: PASS — tests `superclaude eval describe`, importing `commands.py` at line 29.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 11: `tests/cli/eval/test_validation_commands.py`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — the doc exists, doc line 33 names the evidence folder, my Glob of `.dev/releases/current/cliEval/evidence/T06.11/**` found 0 files, and `EVIDENCE_ROOT` appears only at its definition (line 27).
- **Check 2 (Content)**: PASS — a structure check of the doc.
- **Check 3 (Classification)**: PASS — the test still runs against an existing doc, and the missing evidence is a real open point.
- **Check 4 (Evidence)**: PASS — specific and reproducible.
- **Overall**: CONFIRMED

### Finding 12: `tests/cli/eval/test_signal_handling.py`
- **Original classification**: REVIEW (wiring)
- **Check 1 (Grep)**: PASS — `deploy_hooks` is at line 389, and the two classes are at `signal_handler.py:56` and `:136`.
- **Check 2 (Content)**: PASS — tests signal handling and cancellation.
- **Check 3 (Classification)**: PASS — REVIEW is defensible; line 403 passes the parameter on.
- **Check 4 (Evidence)**: PASS — Check 5: no DELETE, declaration cited, open link stated.
- **Overall**: CONFIRMED

### Finding 13: `tests/cli/eval/test_schema_validate.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `validate_manifest` is defined at `loader.py:298`; note that this is the thing tested, not a file that refers to the test.
- **Check 2 (Content)**: PASS — tests manifest validation.
- **Check 3 (Classification)**: PASS — live test of a live function.
- **Check 4 (Evidence)**: PASS — "referenced by" is the wrong label for a true line (note only).
- **Overall**: CONFIRMED

### Finding 14: `tests/cli/reflect/__init__.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `test_ensemble_unit.py:231` imports `tests.cli.reflect...` and `test_base_precedence.py:20` uses `from .conftest import`.
- **Check 2 (Content)**: PASS — a package marker.
- **Check 3 (Classification)**: PASS — both imports need the package.
- **Check 4 (Evidence)**: PASS — exact lines.
- **Overall**: CONFIRMED

### Finding 15: `tests/cli/reflect/test_runner_e2e.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `ReflectRunner` is at `runner.py:450` and the test imports from `conftest.py` (line 20 of the test); both are targets, not files that refer to the test.
- **Check 2 (Content)**: PASS — mocked end-to-end runner tests.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — "referenced by" is the wrong label for true lines (note only).
- **Overall**: CONFIRMED

### Finding 16: `tests/cli/test_mcp_project_config.py`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — Glob of `.mcp.json` at the repo root found 0 files.
- **Check 2 (Content)**: PASS — lines 16-17 return early when the file is absent, so the test checks nothing today.
- **Check 3 (Classification)**: PASS — a guard that is empty today is a fair REVIEW.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 17: `tests/cli/reflect/test_shadow_skill_contract.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `pyproject.toml:103-104` are `testpaths` and `python_files`, and both skill files exist.
- **Check 2 (Content)**: PASS — pins the shadow-mode text of the reflect skill.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 18: `tests/commands/test_git_command.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/commands/git.md` exists and is the `COMMAND` path at line 13.
- **Check 2 (Content)**: PASS — static tests of the command file.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 19: `tests/cli/test_install_user_setup.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `install_user_setup` is imported at line 13 and the module exists.
- **Check 2 (Content)**: PASS — tests the shared user setup.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 20: `tests/cli/test_issue_pipeline_registered.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `superclaude.cli.main` is imported at line 7 and exists.
- **Check 2 (Content)**: PASS — checks the `issue-pipeline` group is registered.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 21: `tests/complexity_facts/test_complexity_manifest_check.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `scripts/complexity_manifest_check.py` exists and is loaded by file path at lines 12-15.
- **Check 2 (Content)**: PASS — description matches.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 22: `tests/coord_watch/test_target.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `coord_watch.target` is imported at line 17 and exists.
- **Check 2 (Content)**: PASS — tests the coordinator Run lookup.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 23: `tests/core/test_how_we_work_worktree_policy.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — the guide, the plugin copy and `docs/onboarding/ironclaude-onboarding.html` all exist (lines 15-17 of the test).
- **Check 2 (Content)**: PASS — policy checks of the worktree and branch naming section.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 24: `tests/core/test_research_config.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `src/superclaude/core/RESEARCH_CONFIG.md` exists.
- **Check 2 (Content)**: PASS — drift guards for the depth profiles.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 25: `tests/commands/test_release_command.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `commands/release.md` and `skills/sc-release-protocol/SKILL.md` exist.
- **Check 2 (Content)**: PASS — static tests of the release command.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 26: `tests/engine/test_callsite_inventory.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/engine/test_callsite_static.py:25` imports from it, and `tests/paid/harness.py` exists.
- **Check 2 (Content)**: PASS — inventory of process-start sites against their policy.
- **Check 3 (Classification)**: PASS — live test and an import source.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 27: `tests/engine/test_state_record.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `superclaude.cli.engine.state` is imported at line 13 and exists.
- **Check 2 (Content)**: PASS — tests the per-module state record.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 28: `tests/docs/test_branch_protection_rulesets.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `branch_roles` is imported at line 8, four `.github/rulesets/*.json` files exist, and the guide exists.
- **Check 2 (Content)**: PASS — pins the ruleset files and their guide.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 29: `tests/estimate/test_estimator_status.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `.dev/estimation/evidence/estimator-status.md` exists, and the docstring (line 25) says the tests skip when the folder is absent.
- **Check 2 (Content)**: PASS — keeps the status document true to its sources.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 30: `tests/docs/test_watcher_runbook_unified.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — line 10 names `docs/designs/issue-watcher-setup.md`, which exists.
- **Check 2 (Content)**: PASS — pins the runbook wording and headings.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 31: `tests/evidence/test_summarize_lint.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — the `capture` fixture is defined at `tests/evidence/conftest.py:121`.
- **Check 2 (Content)**: PASS — tests the lint summary through that fixture.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 32: `tests/hooks/test_launch_level_guard_l2_tokens.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `launch-level-guard.sh` and `launch-level-pre-push.sh` both exist under `src/superclaude/hooks/scripts/`.
- **Check 2 (Content)**: PASS — tests the guard tokens that protect the pre-push hook.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — the two scripts are not named by path (note only).
- **Overall**: CONFIRMED

### Finding 33: `tests/estimate/test_rebuild.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `rebuild` is imported at line 11 and `src/superclaude/cli/estimate/rebuild.py` exists.
- **Check 2 (Content)**: PASS — tests `estimate rebuild`.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 34: `tests/hooks/test_launch_level_observations.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — the probe exists at `tests/hooks/fixtures/launch_level/ob_h1/log-only-probe.sh`, and line 453 skips items not yet observed.
- **Check 2 (Content)**: PASS — description matches the docstring.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — the probe path is shortened to `ob_h1/...` (note only).
- **Overall**: CONFIRMED

### Finding 35: `tests/estimate/test_survey.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `survey` is imported at line 8 and the module exists.
- **Check 2 (Content)**: PASS — tests the survey module.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 36: `tests/issue_pipeline/test_approval_line.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — the `check-approval` command is registered at `src/superclaude/cli/issue_pipeline/cli.py:92`.
- **Check 2 (Content)**: PASS — tests the approval line and that command.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 37: `tests/issue_pipeline/test_handoff_crash.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `handoff` is imported at line 17 and the module exists.
- **Check 2 (Content)**: PASS — a kill-during-write test of handoff records.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 38: `tests/hooks/test_worker_stop_guard_registration.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `_FRESHNESS_SCRIPTS` is at `install_hooks.py:42`, and `hooks.json` exists.
- **Check 2 (Content)**: PASS — checks the stop guard's entry in `hooks.json`.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 39: `tests/issue_pipeline/test_start_fault.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `approval_record` and `handoff` are imported at lines 24-25 and both exist.
- **Check 2 (Content)**: PASS — tests that a lost worker-start reply starts nothing twice.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 40: `tests/issue_pipeline/test_route_floor.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/issue_pipeline/test_handoff_cli.py:16` imports from it, and `route_floor.py` exists.
- **Check 2 (Content)**: PASS — tests the route floor validator.
- **Check 3 (Classification)**: PASS — live test and an import source.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 41: `tests/issue_watch/conftest.py`
- **Original classification**: REVIEW (wiring)
- **Check 1 (Grep)**: PASS — `test_generate.py:18` imports from it, and the optional callable parameters are at lines 274, 277, 519 and 704.
- **Check 2 (Content)**: PASS — shared fakes for the issue-watch tests.
- **Check 3 (Classification)**: PASS — REVIEW is defensible, though the file is plainly in use.
- **Check 4 (Evidence)**: PASS — Check 5: no DELETE, declarations cited, open link stated.
- **Overall**: CONFIRMED

### Finding 42: `tests/issue_watch/test_repo_init.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `repo_init` is imported at line 10 and exists.
- **Check 2 (Content)**: PASS — trigger label and Approved field checks.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 43: `tests/observe/test_adapter.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `observe.adapter` is imported at line 15 and exists.
- **Check 2 (Content)**: PASS — adapter tests.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 44: `tests/lifecycle/launch_superclaude.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/lifecycle/conftest.py:34` sets `LAUNCHER = HERE / "launch_superclaude.py"`.
- **Check 2 (Content)**: PASS — the `superclaude` entry shim for the lifecycle matrix.
- **Check 3 (Classification)**: PASS — actively referenced helper.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 45: `tests/issue_watch/test_auto_retry_gate.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `AUTO_RETRY_ALLOWED` is at `launch.py:135`, and `docs/designs/issue-watcher-live-test.md` exists.
- **Check 2 (Content)**: PASS — the docstring (line 7) does say the doc does not exist yet, so the stale-wording note is true.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 46: `tests/observe/test_view.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `observe.view` is imported at line 11 and exists.
- **Check 2 (Content)**: PASS — view model tests.
- **Check 3 (Classification)**: PASS — live test.
- **Check 4 (Evidence)**: PASS — specific.
- **Overall**: CONFIRMED

### Finding 47: `tests/paid/harness.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/asks/test_sentinel_pins.py:57` imports it and `docs/developer-guide/paid-tests.md:79` names it.
- **Check 2 (Content)**: PASS — mechanics of the paid real-session suite.
- **Check 3 (Classification)**: PASS — actively imported.
- **Check 4 (Evidence)**: PASS — exact lines.
- **Overall**: CONFIRMED

### Finding 48: `tests/observe/test_progress_render.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — `tests/observe/test_progress_floor.py:9` imports from it, and `observe/render.py` exists.
- **Check 2 (Content)**: PASS — tests of the progress band line builders.
- **Check 3 (Classification)**: PASS — live test and an import source.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

### Finding 49: `tests/paid/budget.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — imported at `tests/conftest.py:15` and `tests/paid/harness.py:44`.
- **Check 2 (Content)**: PASS — the cost and call caps and the two switches.
- **Check 3 (Classification)**: PASS — actively imported.
- **Check 4 (Evidence)**: PASS — exact lines.
- **Overall**: CONFIRMED

### Finding 50: `tests/paid/overlay.py`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — imported at `tests/paid/harness.py:43`.
- **Check 2 (Content)**: PASS — copies edited files into the scratch worktree.
- **Check 3 (Classification)**: PASS — actively imported.
- **Check 4 (Evidence)**: PASS — exact line.
- **Overall**: CONFIRMED

## Summary
- **Total validated**: 50
- **Confirmed accurate**: 49 (98%)
- **Discrepancies found**: 1 (2%)
- **Discrepancy breakdown**: LAZY 1 (finding 9); FALSE NEGATIVE 0; FALSE POSITIVE 0; MISCLASSIFICATION 0; INCOMPLETE 0; wiring types 0
- **Critical fails**: 0 (the sample holds no DELETE finding)

## Validation Status: PASS

## Recommendations
- **Finding 9, `tests/cli/eval/test_exit_codes.py`**: correct the note before Pass 3 so it says only the first skip guard (lines 115-123) is stale. The guards at lines 224 and 391 still fire today, and removing them would turn skipped tests into failures.
- **Findings 13 and 15**: the "referenced by" label cites the code under test, not a file that names the test. The lines are true and the KEEP stands; the label should read "target".
- **Findings 6, 7, 12, 41 (wiring REVIEW)**: each helper passes its optional callable on with a no-op default a few lines below the cited line, so all four are live and a later pass can settle them as KEEP.
- **Findings 32 and 34**: name the scripts by full path next time (`src/superclaude/hooks/scripts/launch-level-guard.sh`, `launch-level-pre-push.sh`, `tests/hooks/fixtures/launch_level/ob_h1/log-only-probe.sh`).
- **Not checked**: I did not run any test, did not read the full batch reports `.claude-audit/pass1/batch-31.md` to `batch-40.md` (the sample lines carried the findings), and for most files read only the opening 20-50 lines plus the cited lines.
