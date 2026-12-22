---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261222-034024
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Make the reflect --print-command preview describe the route that really runs

Source: ./source.md
Goal: `superclaude reflect run <tasklist> --print-command` and `--dry-run` print the plan of the route that a real run takes (the reviewer brief and the conditional scorer argv and stdin on the default Tier-2 route) without launching anything, and a model-free regression compares that preview with the argv and stdin that the production `ClaudeProcess` really hands to `subprocess.Popen` and with the prompt the reviewer transport really receives.

## Constraints

- Production edits are confined to `src/superclaude/cli/reflect/runner.py`; `src/superclaude/cli/reflect/ensemble.py`, `fallback.py`, `models.py`, `contract.py`, `commands.py` and `src/superclaude/cli/pipeline/process.py` are not edited.
- Outside the plan's own `./artifacts/` folder, the whole change touches only these five files: `src/superclaude/cli/reflect/runner.py`, `tests/cli/reflect/test_preview_matches_process.py`, `tests/cli/reflect/test_promote_plumbing.py`, `docs/guides/reflect-cli-tools-guide.md` and `docs/testing/release/G03-review-reflect.md`; every other file is read as evidence and not changed.
- The preview never constructs `ClaudeProcess`, never creates the output directory, never calls `_child_env()`, `create_review_snapshot`, a transport factory or `run_tier2_ensemble`, and reads no environment variable (FR-12).
- The routing rule stays exactly as before: the ensemble route is taken only when the depth is `standard` or `deep` and `ClaudeProcess` is the genuine production primitive `_ProductionClaudeProcess`; the global `ClaudeProcess` is read at call time.
- `ReflectRunner._build_prompt()` and `ReflectRunner._claude_argv_preview()` stay byte-identical; code in `runner.py` must not contain the substrings `subagent`, `Task(`, `import anthropic`, `from anthropic` or `Popen(`, must not import `subprocess`, and must keep containing `ClaudeProcess`, `_apply_remediation` and `/sc:implement ` (`tests/cli/reflect/test_no_nesting_guard.py`).
- The tests fake the process boundary only by replacing the name `subprocess` inside `superclaude.cli.pipeline.process` with a `types.SimpleNamespace`; they never patch `process_mod.subprocess.Popen` (that is the shared standard-library module that `src/superclaude/cli/reflect/config.py` also uses for git) and never replace the production `ClaudeProcess` in the regression.
- Out of scope, never fixed here: `--tmux --print-command` is forwarded to the tmux launcher before the runner and its inner command drops both no-launch flags (`src/superclaude/cli/reflect/commands.py:431-432` and `:514-558`); the missing-credential exit code (issue 564); the stub-transport scorer launch (issue 565). The historical release records `docs/testing/v5.0.0/user/D12-reflect.md`, `docs/testing/v6.4.0/user/D09-reflect.md` and `docs/testing/master-51f0c9a1/user/D09-reflect.md` are not edited.
- The independent review of the implemented diff is owned by the session that runs this plan: after `/sc:implement` finishes it runs `/sc:reflect --mode post` on the diff with `./artifacts/t1-unfixed-fail.log` and `./artifacts/t3-regression-pass.log` as runtime proof and saves the verdict in `./artifacts/hc5-review.md`; `pipeline_hardening_verdict` stays `blocked` until that file shows a verdict.

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

NOT PROVEN — failed hardening wave: HC1 (the positive witness is pending: the fix and its regression do not exist yet; the negative witness is captured in the probe) and HC5 (the required independent review of the implemented diff has not happened). HC1 clears inside this plan: Task 1 records the new regression failing on the unfixed code and Task 3 records it passing after the fix. HC5 does not clear inside `/sc:implement`: after it finishes, the session that ran this plan runs `/sc:reflect --mode post` on the implementation diff with `./artifacts/t1-unfixed-fail.log` and `./artifacts/t3-regression-pass.log` as runtime proof and saves the report path and verdict in `./artifacts/hc5-review.md`; until that file shows a verdict, `pipeline_hardening_verdict` stays `blocked`.

## Phase 1: Regression first

## Task 1: Write the model-free regression `tests/cli/reflect/test_preview_matches_process.py` and record that it fails on the unfixed code

Create `tests/cli/reflect/test_preview_matches_process.py` following the section "Acceptance" of `./source.md` (the bullets about the fake process boundary, anti-vacuity guards, fixtures, preview arm, real arm, legacy route, no-credentials, unreadable and large tasklists, options line and route predicate). Adapt the working probe at `.dev/troubleshoot/bug-reflect-print-command-preview-shows-20261222012330/probe/test_probe_real_route.py` (it already fakes the process boundary as required, with the production `ClaudeProcess` in place). The module imports `superclaude.cli.pipeline.process as process_mod`, `superclaude.cli.reflect.runner as runner_mod`, `reflect_group` from `superclaude.cli.reflect.commands`, `resolve_config` from `superclaude.cli.reflect.config` and `StubTransport` from `superclaude.cli.swarm.transports.stub`, and uses the existing fixtures `temp_tasklist`, `patch_git`, `patch_runner_env` and `cli_runner` from `tests/cli/reflect/conftest.py`. The test docstring states that the real arm pins the stub transport launching one scorer, the behaviour issue 565 reports. The test code must not import `subprocess` in a way that patches the shared module, and it must not run any model: the stub transport and the fake `Popen` are the only channels.

Then run the module once on the UNFIXED code (before any edit to `src/`) with `uv run pytest tests/cli/reflect/test_preview_matches_process.py -q -p no:cacheprovider` and keep the output.

Acceptance criteria:
- `tests/cli/reflect/test_preview_matches_process.py` exists, is collected by pytest, and contains: the preview-arm test parametrized over depth `standard` and `deep`, reviewer counts 1, 2 and 3 and the flags `--print-command` and `--dry-run`; the real-arm comparison of scorer argv, scorer stdin and reviewer brief against the preview; the legacy-route test with a patched `runner.ClaudeProcess`; the no-credentials test with the default `openai_compat` transport; the unreadable-tasklist and 300 KB-tasklist tests; the options-line test; and the `_uses_ensemble_route()` truth table.
- Every test that installs the fake asserts `runner_mod.ClaudeProcess is runner_mod._ProductionClaudeProcess`, `process_mod.subprocess.Popen is FakePopen` and `subprocess.Popen is not FakePopen`; `FakePopen.wait()` sets `returncode = 0`; the real arm records the expected number of fake calls so a vacuous pass is impossible.
- The failing run on the unfixed code is saved to `./artifacts/t1-unfixed-fail.log`, whose first line is the command and which shows the preview-arm and real-arm tests FAILING because the preview prints `/sc:reflect --mode post` and no `[1/2] REVIEWERS` or `[2/2] SCORER` section (and the route-predicate test failing because `_uses_ensemble_route` does not exist yet); a log in which those tests pass or are not collected fails this task.
- No file under `src/` is changed by this task; `git status` lists only the new test file under `tests/cli/reflect/` as a source change.
- Before any edit is saved, `uv run --extra dev mypy src/superclaude/cli/reflect/runner.py tests/cli/reflect/test_promote_plumbing.py` is run and its output saved to `./artifacts/t1-mypy-baseline.log`: the first line is the command and the log ends with mypy's own result line (`Success: no issues found` or `Found N errors`); a spawn error fails this task.

## Phase 2: One route decision and the route-aware preview in runner.py

## Task 2: Add `_TIER2_DEPTHS` and `ReflectRunner._uses_ensemble_route()` and use it in `_audit_once`

Depends on: Task 1

In `src/superclaude/cli/reflect/runner.py` add the module-level constant `_TIER2_DEPTHS = frozenset({"standard", "deep"})` and the method `ReflectRunner._uses_ensemble_route(self) -> bool` returning `self.config.depth in _TIER2_DEPTHS and ClaudeProcess is _ProductionClaudeProcess`, reading the global `ClaudeProcess` at call time (never bound at import or in `__init__`). In `_audit_once` (currently `runner.py:511`) write `expected_tier = 2 if config.depth in _TIER2_DEPTHS else 1` (the value `derive_verdict` still needs, `runner.py:574`) and replace the inline test `if expected_tier == 2 and ClaudeProcess is _ProductionClaudeProcess:` (currently `runner.py:538`) with `if self._uses_ensemble_route():`. Do not change the body of either branch, `_build_prompt()` or `_claude_argv_preview()`. The existing direct callers of `_audit_once()` are `ReflectRunner.run` at `runner.py:746` and the tests `test_i11_production_audit_once_routes_tier2_to_ensemble` and `test_i11b_tier1_audit_once_does_not_call_ensemble` in `tests/cli/reflect/test_ensemble_stub_integration.py`.

Acceptance criteria:
- `src/superclaude/cli/reflect/runner.py` contains `_TIER2_DEPTHS`, `_uses_ensemble_route` and exactly one use of the predicate `ClaudeProcess is _ProductionClaudeProcess` (inside `_uses_ensemble_route`); `_audit_once` calls `self._uses_ensemble_route()` and still computes `expected_tier` for `derive_verdict`.
- `uv run pytest tests/cli/reflect -q -p no:cacheprovider --deselect tests/cli/reflect/test_preview_matches_process.py` passes, including `test_ensemble_stub_integration.py::test_i11_production_audit_once_routes_tier2_to_ensemble`, `test_ensemble_stub_integration.py::test_i11b_tier1_audit_once_does_not_call_ensemble`, `test_no_nesting_guard.py` and `test_cli_smoke.py`, so the launch behaviour of every route is unchanged.
- The route-predicate truth-table test of the new module (depth `standard`, `deep` and `quick` against the production class and a patched class) passes.
- Start state: none, launch path unchanged: src/superclaude/cli/reflect/runner.py:542

## Task 3: Add `ReflectRunner._preview_text()` and print it from `run()` instead of the Tier-1 prompt

Depends on: Task 2

In `src/superclaude/cli/reflect/runner.py` add `ReflectRunner._preview_text(self) -> str` exactly as the sections "Design details the plan must carry" and "Files" of `./source.md` describe. On the legacy route (`not self._uses_ensemble_route()`) it returns `self._claude_argv_preview() + "\n" + self._build_prompt()`. On the ensemble route it returns, built only from `build_worker_prompt(config)`, `build_adversarial_prompt(symbolic_paths, config.output_dir / ADVERSARIAL_SUBRUN_DIR)`, `self._claude_argv_preview()` and the config: the line `Tier 2 ensemble route (preview only: nothing is launched and no output directory is created)`; the line `depth=<...> transport=<...> reviewers=<...> fallback=<off | on (ladder <a> -> <b>)> isolate_reviewers=<on | off>`; the line `Set but carried by no reviewer or scorer prompt on this route: ...` only when a frontmatter spec, an executor model, `--no-reachability` or `--fix` is set (worded so that `--spec` and `--executor-model` are not presented as `run` options and without any claim about what `--fix` does later); the section `[1/2] REVIEWERS - sent through the transport (not through claude); the same brief goes to every reviewer slot and to every fallback reviewer` with the brief between the markers `--- reviewer brief ---` and `--- end reviewer brief ---`; and the section `[2/2] SCORER (conditional: runs only when at least 2 reviewers succeed; with reviewers=1 that needs fallback reviewers to succeed after a primary failure)` with the lines `argv: ...` and `stdin: ...` and a note that reviewer paths are symbolic. `symbolic_paths` is `f"{config.output_dir / SWARM_SUBRUN_DIR}/{REFLECT_REVIEW_LENS}-{i:02d}-<model>.final.md"` for `i in range(max(config.reviewers, 2))`. Extend the existing `from .ensemble import run_tier2_ensemble` import with `ADVERSARIAL_SUBRUN_DIR`, `SWARM_SUBRUN_DIR`, `REFLECT_REVIEW_LENS`, `build_worker_prompt` and `build_adversarial_prompt` (all already defined in `src/superclaude/cli/reflect/ensemble.py`). In `run()` delete the eager `prompt = self._build_prompt()` (currently `runner.py:645`) and replace the two prints at the print gate (currently `runner.py:650-651`) with `print(self._preview_text())`; the gate stays after `preflight(config)` and before `_child_env()`. No label or comment in the new code may contain the substrings listed in the Constraints.

Acceptance criteria:
- `uv run pytest tests/cli/reflect/test_preview_matches_process.py -q -p no:cacheprovider` passes in full (all parametrized preview-arm and real-arm cases, the legacy-route test, the no-credentials test, the unreadable and large tasklist tests and the options-line test), and its output is saved to `./artifacts/t3-regression-pass.log`, whose first line is the command; this is the positive witness paired with `./artifacts/t1-unfixed-fail.log`.
- On the ensemble route the preview output contains neither `/sc:reflect` nor `--no-promote`, shows the argv only inside the scorer section, and equals the real process input: the scorer argv equals the `argv:` line, the scorer stdin equals the `stdin:` line except for the two reviewer path lists (compared by parent directory, basename pattern and index sequence), and the reviewer prompt equals the text between the two brief markers.
- `uv run pytest tests/cli/reflect -q -p no:cacheprovider` fails at most in the tests that Task 4 edits (`test_default_promote_is_on_regression_guard` is expected to fail until then) and nowhere else; `test_no_nesting_guard.py`, `test_cli_smoke.py`, `test_ensemble_unit.py`, `test_ensemble_stub_integration.py` and the fallback tests pass.
- `src/superclaude/cli/reflect/runner.py` does not import `subprocess`, still contains `ClaudeProcess`, `_apply_remediation` and `/sc:implement `, and the preview path creates no output directory (the preview-arm test asserts the directory does not exist).
- Start state: none, launch path unchanged: src/superclaude/cli/reflect/runner.py:542

## Phase 3: Pinned tests that only passed because of the bug

## Task 4: Make the three `test_promote_plumbing.py` preview tests pin the legacy route

Depends on: Task 3

In `tests/cli/reflect/test_promote_plumbing.py` wrap the `cli_runner.invoke(...)` call of each of `test_default_promote_is_on_regression_guard`, `test_cli_default_print_command_omits_no_reachability` and `test_cli_no_reachability_print_command_emits_it` in `with patch("superclaude.cli.reflect.runner.ClaudeProcess") as mock_cls:` and add `mock_cls.assert_not_called()` after it; add a top-level `from unittest.mock import patch` and remove the local `from unittest.mock import patch`-style import that already sits inside a test further down the module; update the three docstrings to say they pin the legacy route (the route taken when the process class is replaced). The assertions themselves stay unchanged: the first still expects `/sc:reflect --mode post` and no `--no-promote`, the second no `--no-reachability`, the third `--no-reachability` present. `tests/cli/reflect/test_cli_smoke.py` already patches `runner.ClaudeProcess` at its preview tests and stays unchanged.

Acceptance criteria:
- `tests/cli/reflect/test_promote_plumbing.py` imports `patch` once at the top of the module and the three named tests use `patch("superclaude.cli.reflect.runner.ClaudeProcess")` and assert it is not called; their original assertions are unchanged.
- `uv run pytest tests/cli/reflect -q -p no:cacheprovider` passes with no failure, and the output is saved to `./artifacts/t4-reflect-suite.log` (first line: the command).
- `make lint` (the repository lint command named in the Makefile) reports no new error in the changed files.
- The same mypy command as the Task 1 baseline plus `tests/cli/reflect/test_preview_matches_process.py` is saved to `./artifacts/t4-mypy.log` (first line: the command; it ends with mypy's own result line); after removing line numbers and the summary line, no normalised error line occurs more often in it than in `./artifacts/t1-mypy-baseline.log` (counts compared per line) and no error names the new test module.

## Phase 4: Documentation

## Task 5: Update `docs/guides/reflect-cli-tools-guide.md` to describe the route-aware preview

Depends on: Task 3

In `docs/guides/reflect-cli-tools-guide.md` reword the `--dry-run` and `--print-command` bullets (currently lines 164-167), the example comment at line 241 ("Preview the composed claude argv + prompt without launching anything"), the sentence at lines 486-488 only if it states the old behaviour, and the cheat-sheet comment at lines 510-511 so that they say the preview shows the plan of the route that would run: for `--depth standard|deep`, which is every CLI run, the Tier-2 reviewer brief and the conditional scorer argv and stdin with symbolic reviewer paths; the Tier-1 `/sc:reflect --mode post` prompt appears only on the legacy route used when the process class is replaced in tests. Reword lines 135-136 ("Callers force Tier 2 with `--depth deep`"), which contradicts lines 87-91 because `standard` is already Tier 2. Keep the strings ``Default: `standard` `` and ``Default: `2` `` that `tests/cli/reflect/test_docs_cli_parity.py` requires and add no new bullet that starts with ``- `--``.

Acceptance criteria:
- None of the guide lines named above still says that the preview prints "the composed `claude` argv + prompt" without naming the route, and lines 135-136 no longer imply that `standard` is not Tier 2.
- `uv run pytest tests/cli/reflect/test_docs_cli_parity.py -q -p no:cacheprovider` passes.
- Only `docs/guides/reflect-cli-tools-guide.md` is changed by this task.

## Task 6: Update the release test `docs/testing/release/G03-review-reflect.md` for the new preview output

Depends on: Task 3

In `docs/testing/release/G03-review-reflect.md` update the `reflect run ... --dry-run --base HEAD` step (line 129) and its expected result (lines 133 to 135), which currently say the first printed line starts with `claude ` and the second starts `/sc:reflect --mode post --diff HEAD --tasklist `. After Task 3 the printed preview starts with the line `Tier 2 ensemble route (preview only: nothing is launched and no output directory is created)`, then the `depth=... transport=... reviewers=...` line, then the `[1/2] REVIEWERS` section with the reviewer brief and the `[2/2] SCORER` section; adjust the command's line selection (the existing `cut -c1-70`) so that the documented output stays short, and rewrite the expected result to describe what the command now prints, keeping the last sentence that `ls -A` shows `.git`, `TASK.md` and `app.txt` only because a dry run launches nothing and writes nothing. Run the step's commands in a scratch directory (`mktemp -d`) to capture the real output, with `<repository root>/.venv/bin` first on `PATH` so that `superclaude` is this checkout's copy and not another installed one.

Acceptance criteria:
- The documented expected result matches the output of running the updated step 129 in a scratch directory, saved to `./artifacts/t6-g03-dryrun.log` (first line: the exact command run; second line: the output of `command -v superclaude`, which must be `<repository root>/.venv/bin/superclaude`), whose first printed preview line starts with `Tier 2 ensemble route`, including `dry-run exit=0` and an `ls -A` listing of `.git`, `TASK.md` and `app.txt` only.
- `uv run pytest tests/skills/test_release_testing_step_files.py -q -p no:cacheprovider` passes (it pins only G03 Step 6, so the edit must not touch that step).
- The repository test command named in the Makefile (`make test`) passes, or every failure that remains is shown to fail identically on a clean copy of `origin/integration`.
- Only `docs/testing/release/G03-review-reflect.md` is changed by this task.
